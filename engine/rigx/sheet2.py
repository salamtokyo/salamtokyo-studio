import asyncio, sys
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from cast import *
from story2 import font_css
from playwright.async_api import async_playwright
ROWS = [('yusuf', ['jealous', 'longing', 'skeptic', 'surprised', 'delight', 'eating']), ('amira', ['friendly', 'smug', 'talk', 'laugh', 'surprised', 'worried']),
        ('vendor', ['friendly', 'talk', 'reading', 'surprised', 'grin', 'laugh']), ('woman', ['eating', 'laugh', 'talk', 'surprised', 'happy', 'longing']),
        ('salaryman', ['delight', 'eating', 'talk', 'surprised', 'stern', 'laugh']), ('obaachan', ['happy', 'talk', 'surprised', 'laugh', 'worried', 'smug'])]
def main():
    cw, chh = 170, 230; inner = ''
    for r, (name, exs) in enumerate(ROWS):
        for c, x in enumerate(exs):
            X, Y = c * cw, r * chh + 40
            inner += f'<svg x="{X}" y="{Y}" width="{cw}" height="{chh-20}" viewBox="40 20 120 140">{char(name, ex(x), p=f"{name[:2]}{c}")}</svg>'
            inner += f'<text x="{X+cw/2}" y="{Y+chh-14}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="15" fill="#2A2522">{name} · {x}</text>'
    W, H = 6 * cw, len(ROWS) * chh + 50
    svg = f'<svg width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#F3EBDD"/><text x="16" y="28" font-family="Fredoka" font-weight="700" font-size="22" fill="#2A2522">Same style, same expression system for everyone</text>{inner}</svg>'
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1.5)
            await pg.set_content(f'<html><head><style>{font_css()}body{{margin:0}}</style></head><body>{svg}</body></html>'); await pg.wait_for_timeout(400)
            await pg.screenshot(path='/home/claude/rigx/expressions_v3.png'); await b.close()
    asyncio.run(go())
main()
