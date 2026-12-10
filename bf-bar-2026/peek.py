import asyncio, sys
from playwright.async_api import async_playwright
url, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
async def m():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1)
        pg = await ctx.new_page()
        await pg.goto(url, wait_until='domcontentloaded'); await pg.wait_for_timeout(7000)
        await pg.add_style_tag(content='[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper{display:none!important}')
        for y in range(0, 30000, 900):
            await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1500)
        print(await pg.title())
        await pg.screenshot(path=out, full_page=True)
        await b.close()
asyncio.run(m())
