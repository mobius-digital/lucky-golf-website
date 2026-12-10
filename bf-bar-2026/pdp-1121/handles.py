import asyncio, json, sys
from playwright.async_api import async_playwright
SITES=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', headless=False, args=['--window-position=-3000,0','--disable-blink-features=AutomationControlled'])
        ctx = await b.new_context(ignore_https_errors=True)
        for s in SITES:
            pg = await ctx.new_page()
            try:
                await pg.goto(s, wait_until='domcontentloaded', timeout=45000); await pg.wait_for_timeout(6000)
                links = await pg.evaluate("()=>[...new Set([...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>/product|putter|wedge|driver|iron|club/i.test(h)))].slice(0,80)")
                print('==',s, pg.url); print('\n'.join(links))
            except Exception as e: print('==',s,'ERR',str(e)[:200])
            await pg.close()
        await b.close()
asyncio.run(main())
