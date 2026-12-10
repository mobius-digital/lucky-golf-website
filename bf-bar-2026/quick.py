import asyncio, sys
from playwright.async_api import async_playwright
B='https://lucky-wedges.myshopify.com'; Q='preview_theme_id=172264259861&deal=on&pb=0'
OUT='C:/Users/wetzl/AppData/Local/Temp/claude/681320393214a162/5b4f2244-a50f-423d-87d6-01bfadfa6c78/scratchpad/q-'
HIDE='[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper{display:none!important}'
w=int(sys.argv[1]) if len(sys.argv)>1 else 375
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); ctx=await b.new_context(viewport={'width':w,'height':860},device_scale_factor=2,is_mobile=w<768,has_touch=w<1024); pg=await ctx.new_page()
        await pg.goto(B+'/cart/clear'); await pg.goto(B+'/discount/LUCKYMAIL')
        for v in (50066568937749,50066569003285): await pg.goto(B+'/cart/add?id=%d&quantity=1'%v); await pg.wait_for_timeout(1200)
        await pg.goto(B+'/pages/black-friday?bf_phase=live&'+Q); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(7000)
        print(await pg.title()); await pg.screenshot(path=OUT+'bf.png')
        await pg.evaluate("document.getElementById('apparel').scrollIntoView()"); await pg.wait_for_timeout(1500); await pg.screenshot(path=OUT+'app.png')
        await pg.evaluate("document.getElementById('b3-acc').scrollIntoView()"); await pg.wait_for_timeout(1500); await pg.screenshot(path=OUT+'acc.png')
        await pg.evaluate("document.getElementById('b3-shop').scrollIntoView()"); await pg.wait_for_timeout(1500); await pg.screenshot(path=OUT+'clubs.png')
        await pg.evaluate("window.scrollTo(0,0); LuckyBag.open()"); await pg.wait_for_timeout(2500); await pg.screenshot(path=OUT+'bag.png')
        await b.close()
asyncio.run(m())
