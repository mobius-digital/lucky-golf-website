"""Takomo Golf screenshots for the side-by-side (Nov 18). Test cart only, emptied at the end, nothing bought.
Run: python -I shoot_takomo.py [375|768|1280]  -> shots-takomo/<w>-<page>-<state>.png
States by cart value: tiers are $777 free wedge, $888 free putter, $999 free wood/driver."""
import asyncio, pathlib, sys, json
from playwright.async_api import async_playwright

BASE = 'https://takomogolf.com'
OUT = pathlib.Path(__file__).with_name('shots-takomo'); OUT.mkdir(exist_ok=True)
IRON, FW, DRV = 45515916902597, 46141121691845, 46873639387333
STATES = [('0empty', []), ('1under', [IRON]), ('2wedge', [IRON, FW]), ('3putter', [IRON, DRV]), ('4all', [IRON, DRV, FW])]
SIZES = [(375, 812), (768, 1024), (1280, 900)]
only = [a for a in sys.argv[1:] if a.isdigit()]
PAGES = [a for a in sys.argv[1:] if not a.isdigit()]

async def set_cart(page, ids):
    """Cart by fetch from the page already open (fewer page loads = fewer Cloudflare checks)."""
    if not page.url.startswith(BASE):
        await page.goto(BASE + '/pages/black-friday', wait_until='domcontentloaded'); await page.wait_for_timeout(3000)
    n = await page.evaluate("""async (ids) => {
      await fetch('/cart/clear.js', {method: 'POST'});
      if (ids.length) await fetch('/cart/add.js', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({items: ids.map(id => ({id, quantity: 1}))})});
      return (await fetch('/cart.js').then(r => r.json())).item_count; }""", ids)
    print(' cart', n, flush=True)
    await page.wait_for_timeout(6000)

async def calm(page):
    await page.wait_for_timeout(2500)
    for sel in ['button[aria-label*="Close" i]', '[class*="klaviyo"] button[aria-label*="close" i]', '.needsclick button[aria-label*="Close" i]']:
        try:
            for b in await page.query_selector_all(sel):
                if await b.is_visible(): await b.click(timeout=800)
        except Exception: pass
    await page.keyboard.press('Escape')
    await page.wait_for_timeout(600)

async def shot(page, name, full=False):
    body = (await page.evaluate("document.body ? document.body.innerText.slice(0, 300) : ''"))
    if 'verified' in body or 'Just a moment' in (await page.title()):
        print('blocked', name, flush=True); return
    await page.screenshot(path=str(OUT / (name + '.png')), full_page=full)
    print('saved', name, flush=True)

async def open_cart(page):
    for sel in ['a[href="/cart"][aria-controls]', 'button[aria-controls*="cart" i]', '[data-cart-toggle]', 'a[href="/cart"]', '.l-header a[href*="cart"]']:
        els = await page.query_selector_all(sel)
        for e in els:
            if await e.is_visible():
                try:
                    await e.click(timeout=1500); await page.wait_for_timeout(2200); return sel
                except Exception: pass
    return None

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', headless=False, args=['--window-position=-3000,0', '--disable-blink-features=AutomationControlled'])
        for w, h in SIZES:
            if only and str(w) not in only: continue
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=w < 768, has_touch=w < 1024)
            page = await ctx.new_page()
            # BF page, top and full
            await set_cart(page, [])
            await page.goto(BASE + '/pages/black-friday', wait_until='domcontentloaded'); await calm(page)
            await shot(page, '%d-bf-page-top' % w); await shot(page, '%d-bf-page-full' % w, True)
            for key, ids in STATES:
                await set_cart(page, ids)
                await page.goto(BASE + '/products/sf-002-wedge' if False else BASE + '/products/iron-101-mkii', wait_until='domcontentloaded'); await calm(page)
                await shot(page, '%d-pdp-%s' % (w, key))
                await page.evaluate('window.scrollTo(0, 600)'); await page.wait_for_timeout(700)
                await shot(page, '%d-pdp-%s-scrolled' % (w, key))
                await page.evaluate('window.scrollTo(0, 0)'); await page.wait_for_timeout(500)
                how = await open_cart(page)
                await shot(page, '%d-cart-%s' % (w, key))
                print(' cart opened via', how, page.url, flush=True)
            await set_cart(page, [])
            await ctx.close()
        await b.close()

asyncio.run(main())
