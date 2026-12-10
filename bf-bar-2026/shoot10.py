"""Full-length phone shot of the Black Friday page on preview v7.5 + a list of every image on it."""
import asyncio, pathlib, json
from playwright.async_api import async_playwright
THEME = 172264259861
BASE = 'https://lucky-wedges.myshopify.com'
HIDE = '[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper,.lg-bfback,[class*="chat"],iframe[title*="chat" i]{display:none!important}'
class S:
    @staticmethod
    async def go(page, path):
        sep = '&' if '?' in path else '?'
        for i in range(4):
            try:
                await page.goto(BASE + path + sep + 'preview_theme_id=%d&deal=on&pb=0' % THEME, wait_until='domcontentloaded')
                await page.add_style_tag(content=HIDE)
                await page.wait_for_function('window.LuckyBag && window.LG_DEAL', timeout=20000)
                await page.wait_for_timeout(3500); return
            except Exception as e:
                print('retry', str(e)[:60], flush=True); await page.wait_for_timeout(15000)
        raise RuntimeError('never loaded')
OUT = pathlib.Path(__file__).with_name('shots-v8'); OUT.mkdir(exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=1, is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        await S.go(page, '/pages/black-friday')
        h = await page.evaluate('document.documentElement.scrollHeight')
        for y in range(0, h, 700):
            await page.evaluate('y => window.scrollTo(0, y)', y); await page.wait_for_timeout(250)
        await page.evaluate('window.scrollTo(0, 0)'); await page.wait_for_timeout(800)
        imgs = await page.evaluate('''() => [...document.images].filter(i => i.getBoundingClientRect().width > 30).map(i => ({src: (i.currentSrc || i.src).split('/').pop().split('?')[0], y: Math.round(i.getBoundingClientRect().top + scrollY), w: Math.round(i.getBoundingClientRect().width), alt: i.alt}))''')
        json.dump(imgs, open(OUT / 'bf-imgs.json', 'w'), indent=0)
        await page.screenshot(path=str(OUT / 'bf-full.png'), full_page=True)
        print('saved', h, len(imgs))
        await b.close()
asyncio.run(main())
