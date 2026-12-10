import sys, asyncio
from playwright.async_api import async_playwright
OUT = sys.argv[1]
HIDE = "[class*=gorgias],iframe,[id*=chat],.lg-bfback,[class*=klaviyo],[class*=popup],[id*=attentive]{display:none!important}"
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
async def full(pg, name):
    await pg.add_style_tag(content=HIDE)
    h = await pg.evaluate('document.documentElement.scrollHeight')
    for y in range(0, h, 400):
        await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(200)
    await pg.wait_for_timeout(1200); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(600)
    await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True); print(name, h)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        mk = lambda: b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True, user_agent=UA)
        ctx = await mk(); pg = await ctx.new_page()
        await pg.goto('https://luckygolf.com/pages/cyber-week?preview_theme_id=172461752597', wait_until='load', timeout=90000); await pg.wait_for_timeout(3000)
        await full(pg, 'ours')
        await pg.evaluate("""async()=>{const add=async(h,f)=>{const p=await fetch('/products/'+h+'.js').then(r=>r.json());const v=p.variants.find(v=>v.available&&(!f||v.title.includes(f)));return {id:v.id,quantity:1}};
          const items=[await add('lucky-golf-lgw02-gold','Gold'),await add('lucky-golf-lgw02-gold','Black'),await add('signature-gold-putters'),await add('limited-edition-mallet-putter'),await add('lucky-striker-hybrid-limited-edition')];
          await fetch('/cart/clear.js',{method:'POST'});await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items})});}""")
        await pg.goto('https://luckygolf.com/cart', wait_until='load'); await pg.wait_for_timeout(3500)
        await full(pg, 'ours-cart')
        await pg.evaluate("fetch('/cart/clear.js',{method:'POST'})")
        await ctx.close()
        ctx = await mk(); pg = await ctx.new_page()
        await pg.goto('https://takomogolf.com/pages/cyber-monday', wait_until='load', timeout=90000); await pg.wait_for_timeout(3000)
        await full(pg, 'takomo')
        await ctx.close(); await b.close()
asyncio.run(main())
