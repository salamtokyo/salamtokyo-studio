"""Posed Yusuf / Amira / vendor sprites for 3D interaction shots."""
import sys, asyncio, json
sys.path.insert(0, "/home/claude/video"); sys.path.insert(0, "/home/claude/gen")
from rig import yusuf_rig, amira_rig
from story2 import font_css, rig_with_items, BOOK, PIV, FACES
from playwright.async_api import async_playwright
OL = '<filter id="ol"><feMorphology in="SourceAlpha" operator="dilate" radius="3" result="d"/><feFlood flood-color="#2A2522"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
CARD = '<g transform="translate({x} {y}) rotate({r})"><rect x="-4" y="-44" width="34" height="56" rx="4" fill="#FBF6EE" stroke="#2F6B4F" stroke-width="2"/><rect x="0" y="-40" width="26" height="8" rx="2" fill="#2F6B4F"/><text x="13" y="-22" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="7" fill="#1F2A24">ハラール</text><rect x="2" y="-14" width="22" height="4" rx="2" fill="#C8372D"/><rect x="2" y="-8" width="22" height="4" rx="2" fill="#2F6B4F"/></g>'
TAI = '<g transform="translate({x} {y}) rotate({r}) scale(1.4)"><path d="M-14 -8 q8 -10 22 -2 l8 -6 v16 l-8 -6 q-14 8 -22 -2z" fill="#D99A3E" stroke="#2A2522" stroke-width="2"/><circle cx="-8" cy="-9" r="1.6" fill="#5A3A1A"/></g>'
def hold(svg, p, side, hand, item):
    key = f'<circle cx="{hand[0]}" cy="{hand[1]}"'
    i = svg.index(key, svg.index(f'id="{p}Fore{side}"'))
    return svg[:i] + item + svg[i:]
def page(rigsvg, p, pose, face):
    return f'''<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body>
<svg width="600" height="615" viewBox="-100 -10 400 410"><defs>{OL}</defs><g filter="url(#ol)">{rigsvg}</g></svg>
<script>{{const P={json.dumps(pose)}, pv={json.dumps(PIV[p])}, F={json.dumps(FACES[p])};
const r=(id,deg,c)=>{{const e=document.getElementById('{p}'+id); if(e) e.setAttribute('transform',`rotate(${{deg}} ${{c[0]}} ${{c[1]}})`);}};
r('Up',P[0],pv.up); r('Head',P[1],pv.head); r('ArmL',P[2],pv.armL); r('ForeL',P[3],pv.foreL); r('ArmR',P[4],pv.armR); r('ForeR',P[5],pv.foreR);
for(const f of F){{const e=document.getElementById('{p}F-'+f); if(e) e.setAttribute('opacity', f==='{face}'?1:0);}}}}</script></body></html>'''
JOBS = {
 'amira_give': ('a', lambda: hold(rig_with_items(amira_rig, 'a', BOOK, 'L'), 'a', 'R', (148, 266), CARD.format(x=146, y=250, r=125)), [0, 4, 8, 0, -100, -25], 'smug'),
 'amira_idle': ('a', lambda: rig_with_items(amira_rig, 'a', BOOK, 'L'), [0, 3, 8, 0, -8, 0], 'happy'),
 'yusuf_reach': ('y', lambda: rig_with_items(yusuf_rig, 'y', '', 'R'), [0, 2, 8, 0, -95, -10], 'happy'),
 'yusuf_look': ('y', lambda: rig_with_items(yusuf_rig, 'y', '', 'R'), [0, 6, 8, 0, -30, -120], 'confused'),
 'yusuf_take': ('y', lambda: hold(rig_with_items(yusuf_rig, 'y', '', 'R'), 'y', 'R', (149, 252), TAI.format(x=152, y=262, r=105)), [0, 2, 8, 0, -95, -10], 'shock'),
}
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 600, 'height': 615}, device_scale_factor=2)
        for name, (p, mk, pose, face) in JOBS.items():
            await pg.set_content(page(mk(), p, pose, face)); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f"{name}.png", omit_background=True)
        await b.close()
asyncio.run(main())
