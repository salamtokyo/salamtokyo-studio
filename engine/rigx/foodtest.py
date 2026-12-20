import asyncio, sys
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from food import *
from story2 import font_css
from playwright.async_api import async_playwright
svg = f'<svg width="1200" height="420" viewBox="0 0 1200 420"><defs>{defs()}</defs><rect width="1200" height="420" fill="#F3EBDD"/>' \
      f'<g transform="translate(220 210) scale(3.2)">{taiyaki()}</g><g transform="translate(620 220) scale(3.2)">{menchi()}</g><g transform="translate(980 330) scale(3.2)">{yakitori()}</g></svg>'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 420})
        await pg.set_content(f'<html><head><style>{font_css()}body{{margin:0}}</style></head><body>{svg}</body></html>'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/food.png'); await b.close()
asyncio.run(main())
