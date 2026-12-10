import sys, asyncio
from playwright.async_api import async_playwright
OUT=sys.argv[1]
HIDE="[class*=gorgias],iframe,[id*=chat],.lg-bfback,#preview-bar-iframe,[class*=preview-bar]{display:none!important}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        for name,w,h,mob in [('m',390,844,True),('t',820,1180,True),('d',1440,900,False)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1 if not mob else 2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            await pg.goto('https://luckygolf.com/pages/cyber-week?preview_theme_id=172461752597',wait_until='load',timeout=90000)
            await pg.wait_for_timeout(2500); await pg.add_style_tag(content=HIDE)
            hgt=await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0,hgt,500):
                await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(150)
            await pg.wait_for_timeout(1000); await pg.evaluate('window.scrollTo(0,0)')
            await pg.screenshot(path=f'{OUT}/v5-{name}.png',full_page=True); print(name,hgt)
            await ctx.close()
        await b.close()
asyncio.run(main())
