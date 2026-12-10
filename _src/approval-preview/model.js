(function(root,factory){const api=factory();if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.PREVIEW_MODEL=api;})(globalThis,function(){
  function availableKeys(product,hand){return Object.keys(product.variants).filter(k=>product.variants[k].avail&&(!hand||k.split('|')[0]===hand));}
  function wedgeSet(product,hand,current,count){
    const keys=availableKeys(product,hand).map(k=>k.split('|')[1]);
    const result=[];
    for(const k of current){const candidate=keys.includes(k)?k:keys.find(x=>parseInt(x,10)===parseInt(k,10));if(candidate&&!result.includes(candidate)&&result.length<count)result.push(candidate);}
    for(const k of keys){if(result.length>=count)break;if(!result.includes(k))result.push(k);}
    return result;
  }
  function total(product,keys){return keys.reduce((sum,k)=>sum+(product.variants[k]?.avail?product.variants[k].price:0),0);}
  function matchesPolo(product,collar,size,inStock){
    if(collar!=='all'&&product.family!==collar)return false;
    if(size!=='all'&&!product.variants[size]?.avail)return false;
    return !inStock||Object.values(product.variants).some(v=>v.avail);
  }
  function validCart(lines,products){
    if(!Array.isArray(lines))return [];
    const clean=[];
    for(const line of lines){const p=products.find(p=>p.id===line.id),v=p?.variants[line.key];if(v?.avail&&Number.isInteger(line.qty)&&line.qty>0&&line.qty<=20){const existing=clean.find(l=>l.id===line.id&&l.key===line.key);if(existing)existing.qty=Math.min(20,existing.qty+line.qty);else clean.push({id:line.id,key:line.key,qty:line.qty});}}
    return clean;
  }
  return {availableKeys,wedgeSet,total,matchesPolo,validCart};
});
