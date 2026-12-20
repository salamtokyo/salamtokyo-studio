import asyncio, sys, math, os
import numpy as np, cv2
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from cast import *
from food import defs as fdefs, taiyaki, menchi, yakitori
from story2 import font_css
from playwright.async_api import async_playwright
FPS, DUR = 30, 9.0
def E(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def seg(t, a, b): return E((t - a) / (b - a))
def blink(t, ph): return .05 if (t + ph) % 3.3 < .11 else 1.0
def flap(t): return .15 + .55 * abs(math.sin(t * 12.5)) * (.65 + .35 * math.sin(t * 4.1))
def back(u):
    u = max(0., min(1., u)); c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def bseg(t, a, b): return back((t - a) / (b - a))
def nz(t, ph, f=1.0): return math.sin(t * 1.3 * f + ph) * .6 + math.sin(t * 2.9 * f + ph * 1.7) * .3 + math.sin(t * .7 * f + ph * .3) * .5
def lerp2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
VX, VY, VS = 780, 1500, 2.3
H = (628, 1112)                    # card hand-off point (Amira's hand)
CARD_TOP = (H[0] + 30, 958)
GRID = (640, 1062); H2 = (615, 1085)
def held_rot(svg_item, hx, hy, total, s=1.0): return f'<g transform="translate({hx} {hy}) rotate({-total:.1f}) scale({s})">{svg_item}</g>'
def frame(t):
    # ---------------- positions (Amira steps aside, Yusuf steps in)
    sw = seg(t, 4.9, 5.8)
    AX, AY, AS = lerp(430, 180, sw), 1960, 2.6
    YX, YY, YS = lerp(150, 420, sw), lerp(1990, 1900, sw), 2.6
    a_bob = -10 * math.sin(math.pi * sw) * abs(math.sin(sw * math.pi * 3)); y_bob = -10 * math.sin(math.pi * sw) * abs(math.sin(sw * math.pi * 3 + 1))
    # ---------------- Amira: lift card (0.2-1.3), release at 1.95, lower arm (2.0-2.8)
    a_rest = (AX + 48 * AS + 6, AY - 130 * AS)
    antic = (a_rest[0] - 10, a_rest[1] + 18)
    tgt = lerp2(a_rest, antic, seg(t, .15, .35)); tgt = lerp2(tgt, H, bseg(t, .35, 1.25)); tgt = lerp2(tgt, a_rest, seg(t, 2.0, 2.8))
    reach_a = seg(t, .35, 1.1) - seg(t, 2.0, 2.7)
    aR = arm_to('a', 'R', tgt, AX, AY, AS); has_card_a = t < 1.95
    ea = mix(ex('friendly', lookx=.8, looky=-.5), ex('smug', lookx=.8, looky=-.5, wink=0), seg(t, .5, 1.0))
    if 4.9 < t < 6.0: ea['lookx'] = -.8 if t < 5.6 else .8
    if t > 2.6: ea = mix(ea, ex('laugh'), seg(t, 6.9, 7.3))
    ea['open'] *= blink(t, .4)
    holdRa = held_rot(CARD, 148, 266, aR[0] + aR[1]) if has_card_a else ''
    amira_svg = place(char('amira', ea, armL=(6 + 3 * nz(t, 1), -4), armR=aR, holdR=holdRa, head=5 * seg(t, .45, 1.3) - 5 * seg(t, 2.3, 3.0) + 2 * nz(t, 2.2, .7), up=5 * reach_a + 1.3 * nz(t, .3, .6) - 4 * math.sin(math.pi * sw), turn=.5 - 1.0 * seg(t, 4.95, 5.2) + 1.0 * seg(t, 5.7, 6.0)), AX + 6 * nz(t, 5, .4), AY + a_bob, AS, turn=.5)
    # ---------------- vendor
    VXt = VX - 80 * seg(t, 5.0, 5.6) + 80 * seg(t, 7.0, 7.6)
    vL_rest = (VX - 49 * VS - 10, VY - 130 * VS); vR_rest = (VXt + 49 * VS + 10, VY - 130 * VS)
    read_L, read_R = (VX - 40, VY - 300 * VS + 200), (VX + 40, VY - 300 * VS + 200)
    p = lerp2(vL_rest, CARD_TOP, seg(t, 1.2, 1.9)); p = lerp2(p, read_L, seg(t, 2.0, 2.7)); p = lerp2(p, vL_rest, seg(t, 4.5, 5.0))
    q = lerp2(vR_rest, read_R, seg(t, 2.2, 2.8)); q = (q[0] + 18 * math.sin(t * 5) * seg(t, 3.0, 3.3) * (1 - seg(t, 4.2, 4.5)), q[1] - 30 * seg(t, 3.0, 3.3) * (1 - seg(t, 4.2, 4.5))); q = lerp2(q, GRID, seg(t, 5.0, 5.6)); q = lerp2(q, H2, seg(t, 5.7, 6.4)); q = lerp2(q, vR_rest, seg(t, 7.0, 7.6))
    vL = arm_to('g', 'L', p, VX, VY, VS); vR = arm_to('g', 'R', q, VXt, VY, VS)
    has_card_v = 1.95 <= t < 4.8; has_tai_v = 5.55 <= t < 6.75
    ev = ex('friendly', lookx=-.9, looky=.5)
    ev = mix(ev, ex('reading'), seg(t, 2.1, 2.6)); ev = mix(ev, ex('grin', lookx=-.8, looky=.3), seg(t, 4.4, 4.9))
    if 1.3 < t < 3.4 or 6.0 < t < 6.8: ev['mouth'] = max(ev['mouth'], flap(t))
    ev['open'] *= blink(t, 1.6)
    hl = held_rot(CARD, 51, 252, vL[0] + vL[1], .95) if has_card_v else ''
    hr = held_rot(f'<g transform="translate(-14 0) scale(.5)">{taiyaki()}</g>', 149, 252, vR[0] + vR[1]) if has_tai_v else ''
    talking_v = (1.3 < t < 3.4 or 6.0 < t < 6.8)
    nod = 3 * math.sin(t * 7) if talking_v else 0
    lean_v = -5 * seg(t, 1.2, 1.8) + 5 * seg(t, 2.0, 2.5) - 6 * seg(t, 5.6, 6.3) + 6 * seg(t, 6.9, 7.5)
    vendor_svg = place(char('vendor', ev, armL=vL, armR=vR, holdL=hl, holdR=hr, armL_front=(2.2 < t < 4.7), head=7 * seg(t, 2.15, 2.7) - 7 * seg(t, 4.4, 4.9) + nod - 3 * seg(t, 1.1, 1.5) + 3 * seg(t, 2.0, 2.3) + 1.5 * nz(t, 4, .8), up=lean_v + 1.2 * nz(t, 1.1, .5), turn=-.45), VXt + 5 * nz(t, 3, .3), VY, VS, turn=-.45)
    # ---------------- Yusuf: skeptical -> surprised (3.3) -> reach (6.0) -> take (6.75) -> eat (7.2-)
    ey = ex('skeptic', lookx=.9, looky=-.4); ey = mix(ey, ex('surprised', lookx=.9, looky=-.3), seg(t, 3.2, 3.6)); ey = mix(ey, ex('longing', lookx=.9, looky=-.3), seg(t, 5.6, 6.0))
    ey = mix(ey, ex('delight'), seg(t, 6.8, 7.1)); ey = mix(ey, ex('eating'), seg(t, 7.6, 7.8))
    if t > 7.8: ey['mouth'] = .15 + .2 * abs(math.sin(t * 9))
    ey['open'] *= blink(t, 2.2)
    up_arms = bseg(t, 3.25, 3.6) - seg(t, 4.6, 5.0)
    jump = -26 * math.sin(math.pi * max(0, min(1, (t - 3.25) / .35))) if 3.25 < t < 3.6 else 0
    yL = (lerp(8, 150, up_arms), lerp(0, 20, up_arms))
    y_rest = (YX + 49 * YS + 6, YY - 130 * YS)
    yt = lerp2(y_rest, (H2[0] - 6, H2[1] + 8), seg(t, 5.9, 6.6))
    mouth_pt = (YX + 2, YY - 278 * YS)
    yt = lerp2(yt, (YX + 70, YY - 230 * YS), seg(t, 6.85, 7.25)); yt = lerp2(yt, mouth_pt, seg(t, 7.35, 7.7)); yt = lerp2(yt, (YX + 60, YY - 225 * YS), seg(t, 8.0, 8.4))
    yR = arm_to('y', 'R', yt, YX, YY, YS)
    if up_arms > .01 and t < 5.0: yR = (lerp(yR[0], -150, up_arms), lerp(yR[1], -20, up_arms))
    has_tai_y = t >= 6.75
    bite = t > 7.7
    tai = taiyaki() if not bite else f'<g>{taiyaki()}<circle cx="-46" cy="-2" r="14" fill="#F3E2C6"/><circle cx="-46" cy="-2" r="11" fill="#5A1E18" opacity=".85"/></g>'
    hy_ = held_rot(f'<g transform="translate(14 0) scale(.5)">{tai}</g>', 149, 252, yR[0] + yR[1]) if has_tai_y else ''
    reach_y = seg(t, 5.9, 6.5) - seg(t, 6.8, 7.2)
    yusuf_svg = place(char('yusuf', ey, turn=.45, armL=(yL[0] + 3 * nz(t, 7), yL[1]), armR=yR, holdR=hy_, armR_front=(7.2 < t < 8.3), head=-4 * up_arms + 3 * seg(t, 7.3, 7.7) + 2 * nz(t, 6.1, .8) + (2 * math.sin(t * 9) if t > 7.8 else 0), up=6 * reach_y + 1.2 * nz(t, 2.5, .6) + 4 * math.sin(math.pi * sw)), YX + 5 * nz(t, 8, .35), YY + y_bob + jump, YS, turn=.45)
    # ---------------- extras eating in the back
    def eater(name, X, Y, S, item, ph, turn, talk_on):
        cyc = (t + ph) % 3.6
        u = seg(cyc, 0, .45) - seg(cyc, 1.1, 1.6)
        chest, mouth = (130, 214), (112 + turn * 12, 118)
        tgt = (lerp(chest[0], mouth[0], u), lerp(chest[1], mouth[1], u))
        arm = ik((149, 150), tgt, 48, 54)
        talking = talk_on(t) and u < .1
        e = ex('talk' if talking else 'happy', lookx=(1 if turn > 0 else -1) * .9)
        e = mix(e, ex('eating', lookx=(1 if turn > 0 else -1) * .6), min(1, u * 1.4)); e['open'] *= blink(t, ph)
        if talking: e['mouth'] = flap(t + ph)
        if .45 < cyc < 1.9: e['mouth'] = .12 + .18 * abs(math.sin(t * 9))
        armL = (6 + (20 * math.sin(t * 4 + ph) if talking else 3 * nz(t, ph)), -10 - (30 if talking else 0))
        it = held_rot(item, 149, 252, arm[0] + arm[1], .42)
        return place(char(name, e, armR=arm, armL=armL, holdR=it, head=-3 * u + (3 * math.sin(t * 6) if talking else 0) + 2 * nz(t, ph + 1), up=1.2 * nz(t, ph, .5), armR_front=u > .4, turn=turn), X, Y, S, turn=turn)
    back = eater('salaryman', 70, 1270, 1.15, yakitori(), 0, .7, lambda tt: (tt % 4.4) < 2.0) + eater('woman', 245, 1285, 1.15, menchi(), 1.8, -.7, lambda tt: (tt % 4.4) >= 2.2) + vendor_svg
    front = yusuf_svg + amira_svg
    if 1.62 < t < 2.0:   # vendor's fingers on top of the card while it changes hands
        front += f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{11*VS:.1f}" fill="#E9BC98"/><ellipse cx="{p[0]-10:.1f}" cy="{p[1]+14:.1f}" rx="{5*VS:.1f}" ry="{8*VS:.1f}" fill="#E9BC98"/>'
    return f'<defs>{fdefs()}</defs>' + back, f'<defs>{fdefs()}</defs>' + front
async def main():
    os.makedirs('/tmp/mot3', exist_ok=True)
    bg = cv2.imread('/tmp/bgB_0.png'); hc = cv2.imread('/home/claude/video/halalcard.png', cv2.IMREAD_UNCHANGED)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg id="s" width="1080" height="1920"></svg></body></html>')
        def over(dst, src, x=0, y=0):
            h, w = src.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
            if x1 <= x0 or y1 <= y0: return dst
            s = src[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[:, :, 3:4].astype(np.float32) / 255
            dst[y0:y1, x0:x1] = (s[:, :, :3] * a + dst[y0:y1, x0:x1] * (1 - a)).astype(np.uint8); return dst
        for i in range(int(FPS * DUR)):
            t = i / FPS; back, front = frame(t); L = []
            for svg in (back, front):
                await pg.evaluate("h => document.getElementById('s').innerHTML = h", svg)
                L.append(cv2.imdecode(np.frombuffer(await pg.screenshot(omit_background=True, type='png'), np.uint8), cv2.IMREAD_UNCHANGED))
            bgi = cv2.imread(f'/tmp/bgf/b{min(i, 299):04d}.jpg'); out = bgi.copy(); over(out, L[0]); out[1078:, 330:990] = bgi[1078:, 330:990]; over(out, L[1])
            # big Halal Card when it changes hands
            k = min(seg(t, 1.85, 2.15), 1 - seg(t, 3.5, 3.8))
            if k > .01:
                sc = .42 * (0.7 + .3 * k) ; card = cv2.resize(hc, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
                if card.shape[2] == 3: card = np.dstack([card, np.full(card.shape[:2], 255, np.uint8)])
                card = card.copy(); card[:, :, 3] = (card[:, :, 3].astype(np.float32) * k).astype(np.uint8)
                dim = (out.astype(np.float32) * (1 - .35 * k)).astype(np.uint8); out = dim
                over(out, card, 540 - card.shape[1] // 2, 330 + int(40 * (1 - k)))
            cv2.imwrite(f'/tmp/mot3/f{i:04d}.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 90])
        await b.close()
asyncio.run(main())
