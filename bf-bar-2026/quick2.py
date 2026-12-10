import asyncio, sys
from playwright.async_api import async_playwright
B='https://lucky-wedges.myshopify.com'; Q='preview_theme_id=172264259861&deal=on&pb=0'
OUT='C:/Users/wetzl/AppData/Local/Temp/claude/681320393214a162/5b4f2244-a50f-423d-87d6-01bfadfa6c78/scratchpad/r4-'
HIDE='[id^="alia-root"],#preview-bar-iframe,#PBarNextFrameWrapper{display:none!important}'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        ctx=await b.new_context(viewport={'width':375,'height':812},device_scale_factor=2,is_mobile=True,has_touch=True); pg=await ctx.new_page()
        await pg.goto(B+'/cart/clear')
        for v in (50066568937749,50066569003285): await pg.goto(B+'/cart/add?id=%d&quantity=1'%v); await pg.wait_for_timeout(1200)
        await pg.goto(B+'/products/lucky-golf-lgw02-gold?'+Q); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(7000)
        await pg.screenshot(path=OUT+'pdp375.png')
        await pg.evaluate("LuckyBag.open()"); await pg.wait_for_timeout(3000); await pg.screenshot(path=OUT+'bag375.png')
        await pg.click('[data-dbx-pick="Gold"]'); await pg.wait_for_timeout(900); await pg.screenshot(path=OUT+'sheet375.png')
        await pg.click('[data-dbx-loft="56K"]'); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('.dbx-sheet-in').scrollTop=9999"); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+'sheet375b.png')
        ctx2=await b.new_context(viewport={'width':1280,'height':860},device_scale_factor=1); pg2=await ctx2.new_page()
        await pg2.goto(B+'/cart/clear'); await pg2.goto(B+'/cart/add?id=50066568937749&quantity=1')
        await pg2.goto(B+'/products/lucky-golf-lgw02-gold?'+Q); await pg2.add_style_tag(content=HIDE); await pg2.wait_for_timeout(7000)
        await pg2.screenshot(path=OUT+'pdp1280.png')
        await pg2.goto(B+'/cart/clear')
        await b.close()
asyncio.run(m())
