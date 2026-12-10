"""Competitor + our PDP flow, Nov 21. python -I shoot.py [names] -> shots/<name>-<w>.jpg + flow.json"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright
OUT = pathlib.Path(__file__).with_name(__import__('os').environ.get('OUTDIR','shots2')); OUT.mkdir(exist_ok=True)
PV = '?preview_theme_id=172324749589'
L = 'https://lucky-wedges.myshopify.com/'
PAGES = {
 'lk-blade': L+'products/signature-gold-putters'+PV, 'tk-blade': 'https://takomogolf.com/products/lumo-b1-putter', 's70-blade': 'https://www.golfsub70.com/sub-70-sycamore-001c-blade-putter.html', 'x-blade': 'https://www.evnroll.com/products/zero-z2s-blade-putter',
 'lk-mallet': L+'products/limited-edition-mallet-putter'+PV, 'tk-mallet': 'https://takomogolf.com/products/lumo-m1-putter', 's70-mallet': 'https://www.golfsub70.com/sub-70-sycamore-009-mallet-putter.html', 'x-mallet': 'https://labgolf.com/products/mezz2i-stock-putter',
 'lk-carver': L+'products/lucky-golf-lgw02-gold'+PV, 'tk-carver': 'https://takomogolf.com/products/skyforger-002-wedges', 's70-carver': 'https://www.golfsub70.com/sub-70-jb-v2-forged-wedge-satin.html', 'x-carver': 'https://stix.golf/products/compete-56-wedge',
 'lk-stryker': L+'products/lucky-striker-hybrid-limited-edition'+PV, 'tk-stryker': 'https://takomogolf.com/products/ignis-d2-fairway-wood', 's70-stryker': 'https://www.golfsub70.com/sub-70-949x-hybrid.html', 'x-stryker': 'https://stix.golf/products/perform-series-2-4hybrid',
 'lk-havoc': L+'pages/havoc'+PV, 'tk-havoc': 'https://takomogolf.com/products/ignis-d2-driver', 's70-havoc': 'https://www.golfsub70.com/sub-70-859-driver.html', 'x-havoc': 'https://stix.golf/products/p02-perform-driver',
 'lk-irons': L+'pages/lgi01-irons'+PV, 'tk-irons': 'https://takomogolf.com/products/iron-101-mkii', 's70-irons': 'https://www.golfsub70.com/sub-70-699-v3-forged-satin-irons.html', 'tkp-irons': 'https://takomogolf.com/pages/original-irons',
 'lk-ironsvs': L+'pages/irons-vs-big-names'+PV, 'tk-ironsvs': 'https://takomogolf.com/pages/takomo-vs-used-clubs',
 'lk-allclubs': L+'collections/lucky-golf-clubs'+PV, 'tk-allclubs': 'https://takomogolf.com/collections/golf-clubs', 's70-allclubs': 'https://www.golfsub70.com/sub-70-golf-clubs.html',
 'lk-compare': L+'pages/compare'+PV, 's70-compare': 'https://www.golfsub70.com/productcompare.html', 'tkl-havoc': 'https://takomogolf.com/pages/lumo-putters',
 'a-blade': L+'products/signature-gold-putters'+PV, 'a-mallet': L+'products/limited-edition-mallet-putter'+PV, 'a-carver': L+'products/lucky-golf-lgw02-gold'+PV, 'a-stryker': L+'products/lucky-striker-hybrid-limited-edition'+PV,
 'a-allclubs': L+'collections/lucky-golf-clubs'+PV,
 'v-blade': 'https://www.luckygolf.com/products/signature-gold-putters', 'v-mallet': 'https://www.luckygolf.com/products/limited-edition-mallet-putter', 'v-carver': 'https://www.luckygolf.com/products/lucky-golf-lgw02-gold', 'v-stryker': 'https://www.luckygolf.com/products/lucky-striker-hybrid-limited-edition', 'v-allclubs': 'https://www.luckygolf.com/collections/lucky-golf-clubs',
 'lk-bf': L+'pages/black-friday'+PV, 'tk-bf': 'https://takomogolf.com/pages/black-friday', 'x-bf': 'https://stix.golf/pages/black-friday-golf-clubs',
}
import os
SIZES = [(1440, 900)] if os.environ.get('DESK') else ([(390, 844)] if os.environ.get('PHONE') else [(390, 844), (1440, 900)])
FLOW_JS = r"""() => {
  const vis = el => { const r = el.getBoundingClientRect(); return r.height > 40 && r.width > 200; };
  // top-level blocks: children of main, or shopify sections
  let blocks = [...document.querySelectorAll('main > *, #MainContent > *, .shopify-section')].filter(vis);
  blocks = blocks.filter(b => !blocks.some(o => o !== b && o.contains(b)));
  const y0 = window.scrollY;
  return blocks.map(b => { const r = b.getBoundingClientRect();
    const h = b.querySelector('h1,h2,h3'); const imgs = b.querySelectorAll('img').length, vids = b.querySelectorAll('video,iframe').length;
    const txt = (h ? h.innerText : b.innerText).replace(/\s+/g,' ').trim().slice(0,90);
    return {y: Math.round(r.top + y0), h: Math.round(r.height), imgs, vids, txt, id: b.id || b.className.toString().slice(0,60)}; });
}"""
async def calm(page):
    await page.wait_for_timeout(3000)
    for sel in ['button[aria-label*="Close" i]', '[aria-label*="close" i]', 'button:has-text("No thanks")', 'button:has-text("Accept")']:
        try:
            for b in (await page.query_selector_all(sel))[:4]:
                if await b.is_visible(): await b.click(timeout=800)
        except Exception: pass
    await page.keyboard.press('Escape'); await page.wait_for_timeout(500)
async def scroll_all(page):
    h = await page.evaluate('document.body.scrollHeight')
    y = 0
    while y < h and y < 30000:
        y += 700; await page.evaluate(f'window.scrollTo(0,{y})'); await page.wait_for_timeout(350)
        h = await page.evaluate('document.body.scrollHeight')
    await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(1500)
async def main():
    names = [a for a in sys.argv[1:]] or list(PAGES)
    flow = json.loads((OUT/('flow-%s.json' % os.getpid())).read_text()) if (OUT/('flow-%s.json' % os.getpid())).exists() else {}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', headless=False, args=['--window-position=-3000,0','--disable-blink-features=AutomationControlled','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding','--disable-background-timer-throttling'])
        for w, h in SIZES:
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=w < 768, has_touch=w < 768, ignore_https_errors=True)
            for n in names:
                if (OUT/f'{n}-{w}.jpg').exists() and not os.environ.get('FORCE'): continue
                page = await ctx.new_page(); page.set_default_timeout(45000)
                try:
                    await page.goto(PAGES[n], wait_until='domcontentloaded', timeout=60000); await calm(page)
                    await scroll_all(page); await calm(page)
                    f = await page.evaluate(FLOW_JS)
                    flow[f'{n}-{w}'] = {'url': page.url, 'title': await page.title(), 'blocks': f, 'height': await page.evaluate('document.body.scrollHeight')}
                    await page.evaluate("document.querySelectorAll('#preview-bar-iframe,#PBarNextFrameWrapper,iframe[id*=preview-bar]').forEach(e=>e.remove())")
                    await page.screenshot(path=str(OUT/f'{n}-{w}.jpg'), full_page=True, type='jpeg', quality=55)
                    print('ok', n, w, len(f), flush=True)
                except Exception as e: print('ERR', n, w, str(e)[:160], flush=True)
                await page.close()
            await ctx.close()
        await b.close()
    (OUT/('flow-%s.json' % os.getpid())).write_text(json.dumps(flow, indent=1))
asyncio.run(main())
