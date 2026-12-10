# Full-page phone screenshots (390px wide, iPhone) of our preview and Takomo, lazy images forced, chat widgets hidden.
import sys, asyncio
from playwright.async_api import async_playwright
OUT = sys.argv[1]
PAGES = {
 'ours': 'https://luckygolf.com/pages/cyber-week?preview_theme_id=172461752597',
 'takomo': 'https://takomogolf.com/pages/cyber-monday',
}
HIDE = "[class*=gorgias],iframe,[id*=chat],.lg-bfback,[class*=klaviyo],[class*=popup],[id*=attentive]{display:none!important}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        for name, url in PAGES.items():
            ctx = await b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True,
                user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
            pg = await ctx.new_page()
            await pg.goto(url, wait_until='load', timeout=90000); await pg.wait_for_timeout(3000)
            await pg.add_style_tag(content=HIDE)
            h = await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, h, 400):
                await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(250)
            await pg.evaluate('document.querySelectorAll("img[loading=lazy]").forEach(i=>i.loading="eager")')
            await pg.wait_for_timeout(1500); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True)
            print(name, h, await pg.evaluate('(window.Shopify&&Shopify.theme&&Shopify.theme.id)||""'))
            await ctx.close()
        await b.close()
asyncio.run(main())
