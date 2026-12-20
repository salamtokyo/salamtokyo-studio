import asyncio, sys, random
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from rigx import *
from story2 import font_css
from playwright.async_api import async_playwright
R = random.Random(11)
tops = ['#E9A1A9', '#7FA7D9', '#E8C35A', '#9BC49A', '#C9A0DC', '#F0F0F0', '#3A3F4C', '#D97B55', '#6E8B9E', '#B5835A']
skins = ['#F0C9A6', '#E6B896', '#EBC7A6', '#DDAA84', '#F2CDB0', '#D9A882']
hairs = ['#1A1A1A', '#2A1E18', '#3A2A1E', '#5A3A28']
styles = ['short', 'bob', 'side', 'pony', 'bun', 'short', 'bob', 'side']
exs = ['talk', 'happy', 'neutral', 'grin', 'laugh', 'friendly', 'talk', 'happy']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 276, 'height': 600}, device_scale_factor=2)
        for k in range(16):
            st = styles[k % 8]; top = tops[k % 10]
            svg0 = generic('w', skin=R.choice(skins), hair=('#B9B4AE' if st == 'bun' else R.choice(hairs)), top=top, pants=R.choice(['#2E3A55', '#4C5D8C', '#3A3A3A', '#6B5A48', '#2E4A3A']),
                           shoe=R.choice(['#FFFFFF', '#2A2420', '#5A3A2A']), hairstyle=st, glasses=(k % 6 == 3), tie=('#B3392F' if top == '#3A3F4C' else None), inner=('#FFFFFF' if top == '#3A3F4C' else None))
            for f in (0, 1):
                e = ex(exs[k % 8]); 
                if exs[k % 8] == 'talk' and f: e = ex('talk', mouth=.1)
                if f: e['open'] = e['open']  # keep
                s = pose(svg0, 'w', 'g', e, up=(-2 if f else 2), head=(3 if f else -2), armL=((14, -8) if f else (-6, 6)), armR=((-14, 8) if f else (6, -6)))
                legs = f'<g transform="translate(0 {(-3 if f else 0)})">{s}</g>'
                await pg.set_content(f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg width="276" height="600" viewBox="14 15 172 375">{legs}</svg></body></html>')
                await pg.wait_for_timeout(30); await pg.screenshot(path=f'/home/claude/three/extra{k}_{f}.png', omit_background=True)
        await b.close()
asyncio.run(main())
