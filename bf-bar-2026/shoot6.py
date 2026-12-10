"""Screenshots of the Black Friday deal bar on the v7.5 preview theme.
Run: python -I shoot.py  -> shots/<width>-<page>-<n>clubs.png
Uses a throwaway test cart (cleared at the end). Nothing is bought. Forces the deal on with ?deal=on (preview themes only)."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

THEME = 172264259861
BASE = 'https://lucky-wedges.myshopify.com'
OUT = pathlib.Path(__file__).with_name('shots-v6'); OUT.mkdir(exist_ok=True)
WEDGES = [50066568937749, 50066569003285, 50066568904981]  # Carver 02 Gold RH 52 K, 56 K, 50 K
SIZES = [(375, 812), (768, 1024), (1280, 900)]
HIDE = '[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper,.lg-bfback,[class*="chat"],iframe[title*="chat" i]{display:none!important}'
only = sys.argv[1:]

async def set_cart(page, n, path):
    """Set the test cart by page loads (fetch() calls get bot-checked in headless), then reload the page."""
    for i in range(4):
        try:
            await page.goto(BASE + '/cart/clear', wait_until='domcontentloaded')
            await page.goto(BASE + '/discount/LUCKYMAIL', wait_until='domcontentloaded')  # live now, same $50 / $100 as Black Friday
            for vid in WEDGES[:n]:
                await page.goto(BASE + '/cart/add?id=%d&quantity=1' % vid, wait_until='domcontentloaded')
                await page.wait_for_timeout(1500)
            # keep LUCKYMAIL on the cart for the real $50 / $100, but not as a postcard visitor (no free gifts in the shots)
            await page.context.clear_cookies(name='discount_code')
            await go(page, path)
            got = await page.evaluate("LuckyBag.cart().item_count")
            if got == n: return
            print('cart has', got, 'wanted', n, flush=True)
        except Exception as e:
            print('retry cart', n, str(e)[:80], flush=True)
        await page.wait_for_timeout(15000)
    raise RuntimeError('cart never set')

async def shot(page, name):
    await page.wait_for_timeout(700)
    await page.screenshot(path=str(OUT / (name + '.png')))
    print('saved', name)

async def go(page, path):
    sep = '&' if '?' in path else '?'
    for i in range(4):
        try:
            await page.goto(BASE + path + sep + 'preview_theme_id=%d&deal=on&pb=0' % THEME, wait_until='domcontentloaded')
            await page.add_style_tag(content=HIDE)
            await page.wait_for_function('window.LuckyBag && window.LG_DEAL', timeout=20000)
            await page.wait_for_timeout(3500)
            return
        except Exception as e:
            print('retry go', path, page.url, (await page.title())[:60], str(e)[:60], flush=True)
            await page.wait_for_timeout(15000)
    raise RuntimeError('page never loaded: ' + path)

async def center(page, sel, nudge=0):
    await page.evaluate('([s, d]) => { const e = document.querySelector(s); if (e) { e.scrollIntoView({block: "center"}); window.scrollBy(0, d); } }', [sel, nudge])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        for w, h in SIZES:
            if only and str(w) not in only: continue
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=w < 768, has_touch=w < 1024)
            await ctx.add_init_script("try{localStorage.removeItem('lg_mail')}catch(e){}")
            page = await ctx.new_page()
            page.on('pageerror', lambda e: print('PAGEERROR', str(e)[:200], flush=True))
            await go(page, '/products/lucky-golf-lgw02-gold')
            for n in range(3):
                await set_cart(page, n, '/products/lucky-golf-lgw02-gold')
                await page.evaluate('window.scrollTo(0, 0)')
                await shot(page, '%d-club-page-%dclubs' % (w, n))
                if n < 2:
                    await center(page, '[data-dealbar="mini"]', 80)
                    await shot(page, '%d-club-price-%dclubs' % (w, n))
                if n == 0:
                    await page.evaluate('window.scrollTo(0, 0)')
                    await page.click('.dbx-strip [data-dbx-how]', timeout=5000); await page.wait_for_timeout(900)
                    await shot(page, '%d-how' % w)
                    await page.keyboard.press('Escape')
                    continue
                await page.evaluate('LuckyBag.open()'); await page.wait_for_timeout(2200)
                await shot(page, '%d-bag-%dclubs' % (w, n))
                if n == 1:
                    await page.click('[data-dbx-paid]', timeout=5000); await page.wait_for_timeout(900)
                    await shot(page, '%d-sheet-1clubs' % w)
                    await page.click('[data-dbx-loft="56K"]', timeout=5000); await page.wait_for_timeout(500)
                    await shot(page, '%d-sheet-1clubs-b' % w)
                    await page.click('[data-dbx-close]', timeout=5000)
                if n == 2:
                    await page.click('[data-dbx-pick="Gold"]', timeout=5000); await page.wait_for_timeout(900)
                    await page.click('[data-dbx-loft="60K"]', timeout=5000); await page.wait_for_timeout(500)
                    await shot(page, '%d-sheet-2clubs' % w)
                    await page.click('[data-dbx-add]', timeout=5000); await page.wait_for_timeout(5000)
                    await shot(page, '%d-bag-3free' % w)
                    print('cart', await page.evaluate("JSON.stringify(LuckyBag.cart().items.map(l=>[l.variant_title,l.original_line_price,l.final_line_price,l.properties]))"), await page.evaluate("LuckyBag.cart().total_price"), flush=True)
                    await page.evaluate("document.querySelector('.cd-body').scrollTo(0, 9999)"); await page.wait_for_timeout(500)
                    await shot(page, '%d-bag-3free-b' % w)
                await page.evaluate('LuckyBag.close()')
            await set_cart(page, 1, '/pages/black-friday?bf_phase=live')
            await page.evaluate('window.scrollTo(0, 0)')
            await shot(page, '%d-bf-top-1clubs' % w)
            await center(page, '.dbx-top', 200)
            await shot(page, '%d-bf-page-1clubs' % w)
            await center(page, '.tk-shop-deal', 0)
            await shot(page, '%d-bf-shop' % w)
            await center(page, '.tk-tiers', 0)
            await shot(page, '%d-bf-tiers' % w)
            await go(page, '/pages/early-access?ea=early')
            await center(page, '.dbx-top', 160)
            await shot(page, '%d-early-access-1clubs' % w)
            await page.goto(BASE + '/cart/clear')
            await ctx.close()
        await b.close()

asyncio.run(main())
