"""Audit: for each cart mix, read back the words on each club page (band + box under price) and in the bag.
Run: python -X utf8 -I audit.py -> audit.json + shots-audit/*.png"""
import asyncio, pathlib, json, sys
from playwright.async_api import async_playwright
THEME = 172264259861
BASE = 'https://lucky-wedges.myshopify.com'
OUT = pathlib.Path(__file__).with_name('shots-audit'); OUT.mkdir(exist_ok=True)
HIDE = '[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper,.lg-bfback,[class*="chat"],iframe[title*="chat" i]{display:none!important}'
W1, W2, W3, WB = 50066568937749, 50066569003285, 50066568904981, 50236554576149
P, S, H, BP = 49956772544789, 49956773167381, 50048056230165, 50407843496213
CARTS = [('empty', []), ('1 wedge', [W1]), ('1 putter', [P]), ('1 Stryker', [S]), ('1 hat', [H]),
         ('2 wedges', [W1, W2]), ('wedge + putter', [W1, P]), ('putter + Stryker', [P, S]), ('gold + black wedge', [W1, WB]), ('2 wedges + hat', [W1, W2, H]),
         ('3 wedges', [W1, W2, W3]), ('wedge + putter + Stryker', [W1, P, S]), ('2 putters + Stryker', [P, P, S]), ('black putter + wedge', [BP, W1]), ('2 black wedges', [WB, WB])]
PDPS = [('wedge page', '/products/lucky-golf-lgw02-gold'), ('putter page', '/products/limited-edition-mallet-putter'), ('Stryker page', '/products/lucky-striker-hybrid-limited-edition'), ('black putter page', '/products/eclipse-mallet-black')]
TXT = '''() => { const t = s => [...document.querySelectorAll(s)].filter(e => !e.hidden && e.offsetParent !== null).map(e => e.innerText.replace(/\\s*\\n\\s*/g, ' | ').trim()).filter(Boolean);
  return { band: t('[data-dealbar="top"] .dbx-t'), steps: t('[data-dealbar="top"] .dbx-cps'), btn: t('[data-dealbar="top"] .dbx-open'), mini: t('.dbx-mini') }; }'''
BAG = '''() => { const r = document.querySelector('#cd'); const t = s => [...r.querySelectorAll(s)].map(e => e.innerText.replace(/\\s*\\n\\s*/g, ' | ').trim()).filter(Boolean);
  const c = LuckyBag.cart(); return { head: t('.dbx-t'), or: t('.dbx-or'), steps: t('.dbx-cps'), cards: t('.dbx-sel-tx'), pick: t('.dbx-keep li'), ship: t('.dbx-del'), ups_h: t('.dbu-hd'), ups: t('.dbu, .dbu-alt'),
    cart_total: c.total_price, deal: (window.LG_DEAL.dealOff(c) || {}) }; }'''

async def go(page, path):
    for i in range(4):
        try:
            await page.goto(BASE + path + ('&' if '?' in path else '?') + 'preview_theme_id=%d&deal=on&pb=0' % THEME, wait_until='domcontentloaded')
            await page.add_style_tag(content=HIDE)
            await page.wait_for_function('window.LuckyBag && window.LG_DEAL', timeout=20000)
            await page.wait_for_timeout(3000); return
        except Exception as e:
            print('retry go', path, str(e)[:60], flush=True); await page.wait_for_timeout(15000)
    raise RuntimeError('never loaded ' + path)

async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2, is_mobile=True, has_touch=True)
        await ctx.add_init_script("try{localStorage.removeItem('lg_mail')}catch(e){}")
        page = await ctx.new_page()
        page.on('pageerror', lambda e: print('PAGEERROR', str(e)[:200], flush=True))
        await go(page, PDPS[0][1])
        for name, ids in CARTS:
            if sys.argv[1:] and name not in sys.argv[1:]: continue
            r = {}
            await page.evaluate('''async ids => { await fetch('/cart/clear.js', {method: 'POST'}); if (ids.length) await fetch('/cart/add.js', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({items: ids.map(id => ({id, quantity: 1}))})}); }''', ids)
            for pn, path in PDPS:
                await go(page, path)
                r[pn] = await page.evaluate(TXT)
            got = await page.evaluate('LuckyBag.cart().item_count')
            await page.evaluate('LuckyBag.open()'); await page.wait_for_timeout(2500)
            r['bag'] = await page.evaluate(BAG); r['items'] = got
            await page.screenshot(path=str(OUT / (name.replace(' ', '-').replace('+', 'and') + '.png')))
            res[name] = r; print('done', name, got, flush=True)
            json.dump(res, open(pathlib.Path(__file__).with_name('audit2.json' if sys.argv[1:] else 'audit.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        await page.evaluate("fetch('/cart/clear.js', {method: 'POST'})")
        await b.close()
asyncio.run(main())
