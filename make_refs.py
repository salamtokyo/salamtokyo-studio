import asyncio, sys
sys.path.insert(0,'/home/claude/rigx'); sys.path.insert(0,'/home/claude/video')
from cast import *
from story2 import font_css
from playwright.async_api import async_playwright
jobs=[('yusuf','friendly'),('amira','friendly'),('vendor','friendly'),('woman','happy'),('salaryman','happy'),('obaachan','happy'),('student','happy')]
def svg_for(name,e):
    return f'<svg width="768" height="1152" viewBox="-30 -10 260 390"><rect x="-200" y="-200" width="800" height="800" fill="#FFFFFF"/>{char(name, ex(e), p=name[:2])}</svg>'
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":768,"height":1152})
        for n,e in jobs:
            await pg.set_content(f'<html><head><style>{font_css()}body{{margin:0}}</style></head><body>{svg_for(n,e)}</body></html>'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'/home/claude/studio/refs/{n}.png')
        await b.close()
asyncio.run(go())
