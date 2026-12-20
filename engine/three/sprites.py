import sys, asyncio
sys.path.insert(0, "/home/claude/video"); sys.path.insert(0, "/home/claude/gen")
from jets import YUS, AMI, extra
from story2 import font_css
from playwright.async_api import async_playwright
OL = '<filter id="ol"><feMorphology in="SourceAlpha" operator="dilate" radius="2.6" result="d"/><feFlood flood-color="#2A2522"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
def svg(inner, w, h, vb):
    return f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg width="{w}" height="{h}" viewBox="{vb}"><defs>{OL}</defs><g filter="url(#ol)">{inner}</g></svg></body></html>'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 420, 'height': 820}, device_scale_factor=2)
        for name, inner in [("yusuf", YUS), ("amira", AMI)]:
            await pg.set_content(svg(inner, 420, 820, "-5 -5 210 410")); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{name}.png", omit_background=True)
        for k in range(16):
            for fi, wk in enumerate((.8, -.8)):
                await pg.set_viewport_size({'width': 120, 'height': 300})
                await pg.set_content(svg(extra(50, 140, 1.0, k=200 + k, facing=1 if k % 2 else -1, walk=wk, hijab=(k % 4 == 0), bag=(k % 3 == 0)), 120, 300, "0 0 100 150"))
                await pg.wait_for_timeout(80); await pg.screenshot(path=f"extra{k}_{fi}.png", omit_background=True)
        await b.close()
asyncio.run(main())
