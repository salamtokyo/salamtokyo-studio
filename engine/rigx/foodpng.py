import asyncio, sys
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from food import *
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 320, 'height': 200})
        await pg.set_content(f'<html><body style="margin:0;background:transparent"><svg width="320" height="200" viewBox="-55 -34 110 68"><defs>{defs()}</defs>{taiyaki()}</svg></body></html>'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/three/taiyaki.png', omit_background=True); await b.close()
asyncio.run(main())
