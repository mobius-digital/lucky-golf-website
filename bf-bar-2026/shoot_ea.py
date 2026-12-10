"""Early access sign-up page on preview v7.5: phone shots + form test (Klaviyo call intercepted, nothing sent)."""
import asyncio, pathlib, json
from playwright.async_api import async_playwright
THEME = 172264259861
BASE = 'https://lucky-wedges.myshopify.com'
HIDE = '[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper,[class*="chat"],iframe[title*="chat" i]{display:none!important}'
OUT = pathlib.Path(__file__).with_name('shots-ea'); OUT.mkdir(exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2, is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        sent = []
        async def grab(route):
            sent.append({'url': route.request.url, 'body': route.request.post_data}); await route.fulfill(status=202, body='')
        await page.route('**/a.klaviyo.com/client/subscriptions/**', grab)
        page.on('pageerror', lambda e: print('PAGEERROR', str(e)[:200], flush=True))
        for i in range(4):
            try:
                await page.goto(BASE + '/pages/early-access?preview_theme_id=%d&ea=soon&pb=0' % THEME, wait_until='domcontentloaded')
                await page.wait_for_selector('[data-ea-form]', timeout=20000); break
            except Exception as e:
                print('retry', str(e)[:80], flush=True); await page.wait_for_timeout(15000)
        await page.add_style_tag(content=HIDE); await page.wait_for_timeout(3000)
        await page.screenshot(path=str(OUT / '1-top.png'))
        await page.screenshot(path=str(OUT / '0-full.png'), full_page=True)
        await page.fill('#ea-email', 'nope'); await page.click('[data-ea-form] button'); await page.wait_for_timeout(500)
        print('bad email msg:', await page.inner_text('[data-ea-msg]'), '| sent', len(sent))
        await page.screenshot(path=str(OUT / '2-bad.png'))
        await page.fill('#ea-email', 'test@example.com'); await page.click('[data-ea-form] button'); await page.wait_for_timeout(1500)
        print('done shown:', await page.evaluate("(() => { const d = document.querySelector('[data-ea-done]'); return !d.hidden && d.innerText; })()"), '| form hidden', await page.evaluate("document.querySelector('[data-ea-form]').hidden"))
        print(json.dumps(sent)[:900])
        await page.screenshot(path=str(OUT / '3-done.png'))
        print('overflow', await page.evaluate('document.documentElement.scrollWidth > innerWidth'))
        await b.close()
asyncio.run(main())
