import sys, asyncio, random
sys.path.insert(0, "/home/claude/video"); sys.path.insert(0, "/home/claude/gen")
from jets import extra, SKIN
from story2 import font_css
from playwright.async_api import async_playwright
OL = '<filter id="ol"><feMorphology in="SourceAlpha" operator="dilate" radius="2.6" result="d"/><feFlood flood-color="#2A2522"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
def svg(inner): return f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg width="200" height="310" viewBox="-50 -5 100 155" overflow="visible"><defs>{OL}</defs><g filter="url(#ol)">{inner}</g></svg></body></html>'
FOOD = {
 'yakitori': '<line x1="0" y1="0" x2="0" y2="-34" stroke="#D9B98A" stroke-width="2.5"/>' + ''.join(f'<ellipse cx="0" cy="{-10-k*8}" rx="5.5" ry="4.5" fill="#8C4A22"/>' for k in range(3)),
 'menchi': '<path d="M-9 2 h18 l-2 -10 h-14z" fill="#F4EBD8"/><ellipse cx="0" cy="-10" rx="10" ry="8" fill="#B8742E"/>',
 'taiyaki': '<path d="M-14 -8 q8 -10 22 -2 l8 -6 v16 l-8 -6 q-14 8 -22 -2z" fill="#D99A3E"/><circle cx="-8" cy="-9" r="1.6" fill="#5A3A1A"/>',
}
def eater(k, food, up, facing):
    sk = random.Random(300 + k).choice(SKIN)
    base = extra(0, 140, 1.0, k=300 + k, facing=facing, walk=0, hijab=False, bag=(k % 3 == 0))
    # arm from shoulder to hand
    sx, sy = 13 * facing, -88
    hx, hy = (12 * facing, -112) if up else (24 * facing, -62)
    tp = '#000'
    arm = f'<path d="M{sx} {sy} Q{sx+10*facing} {(sy+hy)/2+8} {hx} {hy}" stroke="{sk}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    item = f'<g transform="translate({hx} {hy}) rotate({-20*facing if up else 0})">{FOOD[food]}</g>'
    mouth = f'<ellipse cx="{6*facing}" cy="-106" rx="{4 if up else 3}" ry="{3.5 if up else 1.2}" fill="#7A2E2E"/>'
    return f'<g transform="translate(0 0)">{base}</g><g transform="translate(0 140)">{mouth}{arm}{item}</g>'
def vendor_pose(kind):
    base = extra(0, 140, 1.0, k=777, facing=-1, walk=0)
    band = '<g transform="translate(0 140)"><rect x="-23" y="-132" width="46" height="7" rx="3" fill="#F4F1EA"/><rect x="-16" y="-94" width="32" height="52" rx="6" fill="#2E4A7A"/>'
    sk = '#E7B48A'
    if kind == 'read':
        arms = f'<path d="M-13 -88 Q-22 -70 -14 -70" stroke="{sk}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M13 -88 Q22 -70 8 -70" stroke="{sk}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        item = '<g transform="translate(-4 -80) rotate(-8) scale(1.45)"><rect x="-12" y="-20" width="24" height="34" rx="3" fill="#FBF6EE" stroke="#2F6B4F" stroke-width="1.5"/><rect x="-9" y="-17" width="18" height="5" rx="1.5" fill="#2F6B4F"/><rect x="-8" y="2" width="16" height="3" rx="1.5" fill="#C8372D"/><rect x="-8" y="7" width="16" height="3" rx="1.5" fill="#2F6B4F"/></g>'
        face = '<ellipse cx="-6" cy="-104" rx="3" ry="1.3" fill="#7A2E2E"/>'
        return base + band + item + arms + face + '</g>'
    if kind == 'give':
        arm = f'<path d="M-13 -88 Q-30 -84 -44 -86" stroke="{sk}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        item = '<g transform="translate(-50 -90) scale(1.1)"><path d="M-14 -8 q8 -10 22 -2 l8 -6 v16 l-8 -6 q-14 8 -22 -2z" fill="#D99A3E"/><circle cx="-8" cy="-9" r="1.6" fill="#5A3A1A"/></g>'
        return base + band + arm + item + '<ellipse cx="-6" cy="-108" rx="5" ry="3.5" fill="#7A2E2E"/></g>'
def vendor(up):
    base = extra(0, 140, 1.0, k=777, facing=-1, walk=0)
    band = '<g transform="translate(0 140)"><rect x="-23" y="-132" width="46" height="7" rx="3" fill="#F4F1EA"/><rect x="-16" y="-94" width="32" height="52" rx="6" fill="#2E4A7A"/>'
    hx, hy = (-30, -120) if up else (-26, -80)
    arm = f'<path d="M-13 -88 Q-24 {(hy-88)/2} {hx} {hy}" stroke="#E7B48A" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="{hx}" cy="{hy}" r="5" fill="#E7B48A"/>'
    return base + band + arm + '<ellipse cx="-6" cy="-108" rx="4" ry="2.5" fill="#7A2E2E"/></g>'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 200, 'height': 310}, device_scale_factor=2)
        foods = ['yakitori', 'menchi', 'taiyaki', 'yakitori', 'menchi', 'taiyaki', 'yakitori', 'menchi']
        for k, f in enumerate(foods):
            for fi, up in enumerate((True, False)):
                await pg.set_content(svg(eater(k, f, up, 1 if k % 2 else -1))); await pg.wait_for_timeout(60)
                await pg.screenshot(path=f"eater{k}_{fi}.png", omit_background=True)
        for fi, up in enumerate((True, False)):
            await pg.set_content(svg(vendor(up))); await pg.wait_for_timeout(60); await pg.screenshot(path=f"vendor_{fi}.png", omit_background=True)
        for kind in ('read', 'give'):
            await pg.set_content(svg(vendor_pose(kind))); await pg.wait_for_timeout(60); await pg.screenshot(path=f"vendor_{kind}.png", omit_background=True)
        await b.close()
asyncio.run(main())
