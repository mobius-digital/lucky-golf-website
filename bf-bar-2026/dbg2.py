import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); ctx=await b.new_context(viewport={'width':375,'height':812},is_mobile=True,has_touch=True); pg=await ctx.new_page()
        await pg.goto('https://lucky-wedges.myshopify.com/cart/clear')
        await pg.goto('https://lucky-wedges.myshopify.com/products/lucky-golf-lgw02-gold?preview_theme_id=172264259861&deal=on&pb=0')
        await pg.wait_for_timeout(6000)
        print(await pg.evaluate("""() => { const t=document.querySelector('.dbx-top'); const e=document.elementFromPoint(20,110); return [document.documentElement.dataset.deal, t && t.hidden, t && t.outerHTML.slice(0,300), e && e.outerHTML.slice(0,300), LuckyBag.cart().item_count] }"""))
        await b.close()
asyncio.run(m())
