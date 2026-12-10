/* Run after build and local server. Browser: a dedicated headless Chrome on 9224.
   Exercises actual DOM behavior, not production APIs or a live checkout. */
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),M=require('../_src/approval-preview/model.js');
const catalogue=require('../_src/data/products.json').products;
let checks=0;
const check=(condition,message)=>{assert.ok(condition,message);checks++;};
for(const p of catalogue.filter(p=>p.family==='wedge'&&p.finishGroup==='carver-01')){
  for(const hand of ['RH','LH'])for(const count of [1,2,3]){
    const set=M.wedgeSet(p,hand,['52S','50K','56K'],count);
    check(new Set(set).size===set.length,'No repeated variant in set');
    check(set.every(l=>p.variants[hand+'|'+l]?.avail),'Every set option is available');
  }
}
check(M.matchesPolo(catalogue.find(p=>p.id==='polo-azalea'),'all','L',true)===false,'Sold-out Azalea L excluded');
check(M.validCart([{id:'polo-azalea',key:'L',qty:1},{id:'bogus',key:'',qty:1}],catalogue).length===0,'Stale/unavailable cart lines removed');
check(M.validCart([{id:'lgw01-gold',key:'RH|56K',qty:-1}],catalogue).length===0,'Invalid cart quantities rejected');
async function main(){
  const targets=await (await fetch('http://127.0.0.1:'+(process.env.LUCKY_QA_PORT||9224)+'/json')).json();const target=targets.find(t=>t.type==='page');
  const ws=new WebSocket(target.webSocketDebuggerUrl);await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;});
  let seq=0;const pending=new Map(),errors=[];
  ws.onmessage=ev=>{const msg=JSON.parse(ev.data);if(msg.id){const p=pending.get(msg.id);pending.delete(msg.id);msg.error?p.reject(new Error(JSON.stringify(msg.error))):p.resolve(msg.result);}else if(msg.method==='Runtime.exceptionThrown')errors.push(msg.params.exceptionDetails.text+': '+msg.params.exceptionDetails.exception?.description);};
  const send=(method,params={})=>new Promise((resolve,reject)=>{const id=++seq;pending.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}));});
  const evaluate=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw new Error(r.exceptionDetails.exception?.description||'Evaluation failed');return r.result.value;};
  const wait=ms=>new Promise(r=>setTimeout(r,ms));
  const navigate=async page=>{await send('Page.navigate',{url:'http://127.0.0.1:4173/approval-preview/'+page+'.html'});for(let n=0;n<80;n++){await wait(100);if(await evaluate(`document.readyState==='complete' && document.body?.dataset.page==='${page}'`))break;}await evaluate('document.fonts.ready.then(()=>true)');};
  const click=selector=>evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
  const text=selector=>evaluate(`document.querySelector(${JSON.stringify(selector)}).textContent`);
  await send('Page.enable');await send('Runtime.enable');
  const qa=path.join(root,'approval-preview/qa');fs.mkdirSync(qa,{recursive:true});const results=[];
  await navigate('index');await evaluate(`localStorage.removeItem('lucky-approval-bag')`);
  for(const width of [1440,834,390,320]){
    await send('Emulation.setDeviceMetricsOverride',{width,height:width===1440?1000:width===834?1112:844,deviceScaleFactor:1,mobile:width<=390});
    for(const page of ['index','carver','polos']){
      await navigate(page);
      // Force lazy assets to load for a full-page review, then return to top.
      await evaluate(`Promise.all([...document.images].map(img=>{img.loading='eager';return img.complete?Promise.resolve():new Promise(r=>{img.addEventListener('load',r,{once:true});img.addEventListener('error',r,{once:true});setTimeout(r,12000)})}))`);
      await evaluate('window.scrollTo(0,0)');await wait(200);
      const state=await evaluate(`({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,broken:[...document.images].filter(i=>i.getAttribute('src')&&!i.naturalWidth).map(i=>i.src),h1:document.querySelectorAll('h1').length,links:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))})`);
      check(state.scrollWidth<=width,`${page} ${width}: no horizontal page overflow`);check(state.h1===1,`${page}: one h1`);check(!state.broken.length,`${page} ${width}: images loaded: ${state.broken.join(',')}`);
      for(const link of [...new Set(state.links)]){const url=new URL(link,'http://127.0.0.1:4173/approval-preview/'+page+'.html');if(url.origin==='http://127.0.0.1:4173'){check((await fetch(url)).ok,`Working link ${link}`);}}
      const screenshot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width,height:state.height,scale:1}});fs.writeFileSync(path.join(qa,`${page}-${width}.png`),Buffer.from(screenshot.data,'base64'));
      results.push({page,width,height:state.height,overflow:false,brokenImages:0});
      if(page==='carver'&&width===390){check(await evaluate(`document.querySelector('#buy').getBoundingClientRect().top<700`),'Mobile buy controls follow gallery');}
    }
  }
  await navigate('index');
  check(await evaluate(`document.querySelectorAll('#featured-clubs .product-card').length===5`),'V1 five-club lineup retained');
  await click('[data-finder="putters"]');check(await evaluate(`document.querySelectorAll('#finder-products .product-card').length===2`),'Finder shows two putters');
  await click('[data-finder="hybrid"]');check((await text('#finder-products')).includes('Stryker'),'Finder shows hybrid');
  await click('.putter-feature [data-quick="lgp01-gold"]');check(await evaluate(`document.querySelector('#quick-add').disabled`),'Sold-out Blade cannot be added');await click('#quick [data-close]');
  await click('[data-info="ambassadors"]');check(await evaluate(`document.querySelector('#info').open`),'Ambassador program opens');await click('#info [data-close]');
  await click('[data-info="story"]');check((await text('#info-title')).includes('dress code'),'Lucky story opens');await click('#info [data-close]');
  await navigate('carver');await evaluate(`localStorage.removeItem('lucky-approval-bag')`);await navigate('carver');
  check(await evaluate(`document.querySelector('[data-loft="52S"]').disabled`),'Gold RH 52S disabled');
  await click('[data-hand="LH"]');check(!await evaluate(`document.querySelector('[data-loft="52S"]').disabled`),'Gold LH 52S available');
  await click('[data-loft="52S"]');await click('[data-set="3"]');
  check((await text('#add-wedges')).includes('$297'),'Three Gold wedges cost $297');
  await click('[data-finish="black"]');check(await evaluate(`document.querySelector('[data-hand="LH"]').disabled`),'Black left hand disabled');
  check((await text('#selection-summary')).includes('Right hand'),'Finish change reconciles hand');
  check((await text('#add-wedges')).includes('$327'),'Three Black wedges cost $327');
  check(await evaluate(`document.querySelectorAll('[data-loft$="S"]').length===0`),'Black has no S options');
  await click('#add-wedges');check(await evaluate(`document.querySelector('#cart').open`),'Add set opens bag');check((await text('#cart-total'))==='$327','Bag subtotal uses selected variants');check(await evaluate(`document.querySelectorAll('.cart-line').length===3`),'Set adds three distinct variants');
  await click('[data-qty="0"][data-delta="1"]');check((await text('#cart-total'))==='$436','Quantity updates subtotal');await click('[data-remove="0"]');check((await text('#cart-total'))==='$218','Remove updates subtotal');
  await click('#demo-checkout');check((await text('#checkout-message')).includes('No order or payment'),'Checkout is explicitly non-transactional');
  await evaluate(`document.querySelector('#demo-checkout').focus()`);
  for(let i=0;i<12;i++){
    await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});
    await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});
    check(await evaluate(`document.querySelector('#cart').contains(document.activeElement)`),'Keyboard focus stays inside open bag');
  }
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});check(!await evaluate(`document.querySelector('#cart').open`),'Escape closes bag');
  await click('#review-filter');await evaluate(`document.querySelector('#review-filter').value='1';document.querySelector('#review-filter').dispatchEvent(new Event('change'))`);check(await evaluate(`document.querySelectorAll('#product-reviews .review-card').length>0`),'Critical reviews accessible');
  await navigate('polos');check((await text('.bag-count'))==='2','Bag persists across pages');await click('[data-collar="polo-blade"]');check((await text('#product-count'))==='3 polos','Blade filter shows three polos');await click('[data-collar="all"]');
  await evaluate(`document.querySelector('#size-filter').value='L';document.querySelector('#size-filter').dispatchEvent(new Event('change'))`);check(!await evaluate(`!!document.querySelector('[data-quick="polo-azalea"]')`),'Size filter excludes unavailable sizes');
  await evaluate(`document.querySelector('#size-filter').value='all';document.querySelector('#size-filter').dispatchEvent(new Event('change'))`);await click('[data-quick="polo-azalea"]');check(await evaluate(`document.querySelector('[data-qvalue="L"]').disabled`),'Quick picker disables sold-out L');await click('[data-qvalue="M"]');await click('#quick-add');check((await text('#cart-total'))==='$285','Polo selected size added at $67');
  check(errors.length===0,'No runtime errors: '+errors.join('\n'));
  const report={checks,results,interactionTests:'passed',runtimeErrors:errors};fs.writeFileSync(path.join(qa,'report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));ws.close();
}
main().catch(e=>{console.error(e);process.exit(1);});
