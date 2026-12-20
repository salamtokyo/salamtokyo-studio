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
def stride(svg, f):
    if f == 0:
        svg = svg.replace('<rect x="69" y="252" width="30" height="116"', '<rect x="69" y="252" width="30" height="106"').replace('<rect x="58" y="360" width="44"', '<rect x="58" y="350" width="44"')
    else:
        svg = svg.replace('<rect x="101" y="252" width="30" height="116"', '<rect x="101" y="252" width="30" height="106"').replace('<rect x="98" y="360" width="44"', '<rect x="98" y="350" width="44"')
    return svg
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 276, 'height': 600}, device_scale_factor=2)
        async def shot(svg, path):
            await pg.set_content(f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg width="276" height="600" viewBox="14 15 172 375">{svg}</svg></body></html>')
            await pg.wait_for_timeout(30); await pg.screenshot(path=path, omit_background=True)
        for k in range(16):
            st = styles[k % 8]; top = tops[k % 10]
            kw = dict(skin=R.choice(skins), hair=('#B9B4AE' if st == 'bun' else R.choice(hairs)), top=top, pants=R.choice(['#2E3A55', '#4C5D8C', '#3A3A3A', '#6B5A48', '#2E4A3A']),
                      shoe=R.choice(['#FFFFFF', '#2A2420', '#5A3A2A']), hairstyle=st, glasses=(k % 6 == 3), tie=('#B3392F' if top == '#3A3F4C' else None), inner=('#FFFFFF' if top == '#3A3F4C' else None))
            front = generic('w', **kw); backv = generic('w', back=True, **kw)
            turn = R.choice([-.7, -.5, .5, .7]); look = (1 if turn > 0 else -1)
            for f in (0, 1):
                e = ex(exs[k % 8], lookx=look * .9, looky=R.choice([0, .4]))
                s = pose(front, 'w', 'g', e, up=(-2 if f else 2), head=turn * 6, armL=((14, -8) if f else (-10, 6)), armR=((-10, 6) if f else (14, -8)), turn=turn)
                await shot(stride(s, f), f'/home/claude/three/extra{k}_{f}.png')
                sb = pose(backv, 'w', 'g', e, up=(-2 if f else 2), armL=((14, -8) if f else (-10, 6)), armR=((-10, 6) if f else (14, -8)))
                await shot(stride(sb, f), f'/home/claude/three/extrab{k}_{f}.png')
        await b.close()
asyncio.run(main())
