import asyncio, subprocess, sys, time
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path=__import__('os').environ.get('CHROME_PATH','/usr/bin/google-chrome'))
            pg=await b.new_page(viewport={'width':1280,'height':900})
            await pg.goto('http://localhost:8766/site3/print.html',wait_until='networkidle')
            await pg.evaluate('document.fonts.ready')
            await pg.emulate_media(media='print')
            await pg.pdf(path='SENORA_Master_Plan_v3.pdf',format='A4',landscape=True,print_background=True,prefer_css_page_size=True,scale=0.87)
            # screen screenshots for check
            await pg.emulate_media(media='screen')
            await pg.goto('http://localhost:8766/site3/index.html',wait_until='networkidle')
            await pg.wait_for_timeout(1500)
            await pg.screenshot(path='shot3_desktop.png',full_page=True)
            m=await b.new_page(viewport={'width':390,'height':844})
            await m.goto('http://localhost:8766/site3/index.html',wait_until='networkidle'); await m.wait_for_timeout(1000)
            await m.screenshot(path='shot3_mobile.png',full_page=True)
            sw=await m.evaluate('document.documentElement.scrollWidth')
            print('mobile scrollWidth',sw)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
