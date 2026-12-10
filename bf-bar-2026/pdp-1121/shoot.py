"""Competitor + our PDP flow, Nov 21. python -I shoot.py [names] -> shots/<name>-<w>.jpg + flow.json"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright
OUT = pathlib.Path(__file__).with_name('shots'); OUT.mkdir(exist_ok=True)
PAGES = {
 'takomo-lumo-b1': 'https://takomogolf.com/products/lumo-b1-putter',
 'takomo-ignis-driver': 'https://takomogolf.com/products/ignis-d2-driver',
 'takomo-skyforger-wedge': 'https://takomogolf.com/products/skyforger-002-wedges',
 'lab-mezz2': 'https://labgolf.com/products/mezz2i-stock-putter',
 'evnroll-z2s': 'https://www.evnroll.com/products/zero-z2s-blade-putter',
 'sub70-859-driver': 'https://www.golfsub70.com/sub-70-859-driver.html',
 'stix-wedge': 'https://stix.golf/products/compete-56-wedge',
 'lucky-blade': 'https://www.luckygolf.com/products/signature-gold-putters',
 'lucky-mallet': 'https://www.luckygolf.com/products/limited-edition-mallet-putter',
 'lucky-carver': 'https://www.luckygolf.com/products/lucky-golf-lgw02-gold',
 'lucky-stryker': 'https://www.luckygolf.com/products/lucky-striker-hybrid-limited-edition',
 'lucky-blade-black': 'https://www.luckygolf.com/products/eclipse-blade-black',
 'lucky-mallet-black': 'https://www.luckygolf.com/products/eclipse-mallet-black',
}
PV = '?preview_theme_id=172324749589'
for k in [k for k in PAGES if k.startswith('lucky-')]: PAGES['after-' + k[6:]] = 'https://lucky-wedges.myshopify.com/products/' + PAGES[k].rsplit('/',1)[1] + PV
import os
SIZES = [(390, 844)] if os.environ.get('PHONE') else [(390, 844), (1440, 900)]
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
    flow = json.loads((OUT/'flow.json').read_text()) if (OUT/'flow.json').exists() else {}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', headless=False, args=['--window-position=-3000,0','--disable-blink-features=AutomationControlled'])
        for w, h in SIZES:
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=w < 768, has_touch=w < 768, ignore_https_errors=True)
            for n in names:
                page = await ctx.new_page()
                try:
                    await page.goto(PAGES[n], wait_until='domcontentloaded', timeout=60000); await calm(page)
                    await scroll_all(page); await calm(page)
                    f = await page.evaluate(FLOW_JS)
                    flow[f'{n}-{w}'] = {'url': page.url, 'title': await page.title(), 'blocks': f, 'height': await page.evaluate('document.body.scrollHeight')}
                    await page.screenshot(path=str(OUT/f'{n}-{w}.jpg'), full_page=True, type='jpeg', quality=55)
                    print('ok', n, w, len(f), flush=True)
                except Exception as e: print('ERR', n, w, str(e)[:160], flush=True)
                await page.close()
            await ctx.close()
        await b.close()
    (OUT/'flow.json').write_text(json.dumps(flow, indent=1))
asyncio.run(main())
