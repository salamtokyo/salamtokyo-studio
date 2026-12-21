import os as _os, json as _json
EP = _json.load(open(_os.environ['TPL_EP'])); EID = EP['id']; FOOD = EP.get('food', 'senbei')
import asyncio, sys, math, os, json
import numpy as np, cv2
sys.path.insert(0, '/home/claude/rigx'); sys.path.insert(0, '/home/claude/video')
from cast import *
from food import defs as fdefs, taiyaki, menchi, yakitori
from senbei import PCARD
import foods as _F
from rigx import CARD as _HCARD
if EP.get('card', 'phrase') == 'halal': PCARD = _HCARD
from story2 import font_css
from playwright.async_api import async_playwright
FPS = 30
from proj import project, stand
T = json.load(open(f'/home/claude/video/{EID}ui_times.json')); L = T['L']; DUR = T['DUR']; END = T['END']
MOUTH = json.load(open(f'/home/claude/rigx/{EID}_mouth.json'))
TNOW = [0.0]; CAM = [None]
L23 = [0.4, 14.92, 18.07, 21.98, 29.88, 34.94, 38.34, 43.0]; END23 = 47.79
_W4 = T['W'].get('4', [[2.5]])[0][0]; _W0 = 0.4 + T['W']['0'][-1][0] + T['W']['0'][-1][1] + 0.2
KN = [0, _W0, L[1], L[2], L[3], L[3] + 1.08, L[4], L[4] + _W4, L[5], L[6], L[7], END]
KO = [0, 8.25, L23[1], L23[2], L23[3], L23[3] + 1.08, L23[4], L23[4] + 2.25, L23[5], L23[6], L23[7], END23]
def to23(tn):
    if tn >= END: return END23 + (tn - END)
    import bisect as _b
    k = max(0, min(len(KN) - 2, _b.bisect_right(KN, tn) - 1)); u = (tn - KN[k]) / (KN[k + 1] - KN[k]); return KO[k] + u * (KO[k + 1] - KO[k])
NUI = int(round(DUR * 30))
def mo(s, t):
    a = MOUTH[s]; i = int(TNOW[0] * FPS); return a[i] if 0 <= i < len(a) else 0.0
def W(x, z, h): return stand(CAM[0], x, z, h)
def P(x, y, z): return project(CAM[0], (x, y, z))[:2]
def E_(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def seg(t, a, b): return E_((t - a) / (b - a))
def back_(u):
    u = max(0., min(1., u)); c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def bseg(t, a, b): return back_((t - a) / (b - a))
def nz(t, ph, f=1.0): return math.sin(t * 1.3 * f + ph) * .6 + math.sin(t * 2.9 * f + ph * 1.7) * .3 + math.sin(t * .7 * f + ph * .3) * .5
def blink(t, ph): return .05 if (t + ph) % 3.3 < .11 else 1.0
def L2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
def held(item, hx, hy, total, s=1.0): return f'<g transform="translate({hx} {hy}) rotate({-total:.1f}) scale({s})">{item}</g>'
_OX = _F.OFFX[FOOD]
TAI = lambda: f'<g transform="translate({_OX} 0) scale(.5)">{_F.SVG[FOOD]()}</g>'
TAI2 = lambda: f'<g transform="translate({_OX} 6) scale(.5)">{_F.SVG[FOOD]()}</g><g transform="translate({_OX + 4} -8) scale(.5)">{_F.SVG[FOOD]()}</g>'
TAIB = lambda: f'<g transform="translate({_OX} 0) scale(.5)">{_F.SVG[FOOD](bitten=True)}</g>'
def talkify(e, s, t, base=0.0):
    m = mo(s, t)
    if m > .05: e['mouth'] = max(base, .12 + .8 * m)
    return m
def eater(name, X, Y, S, item, ph, turn, t, talk_spk=None, chatty=None):
    cyc = (t + ph) % 3.6
    u = seg(cyc, 0, .45) - seg(cyc, 1.1, 1.6)
    spoken = mo(talk_spk, t) if talk_spk else 0
    if spoken > .05: u = 0
    chest, mouth = (130, 214), (112 + turn * 12, 118)
    arm = ik((149, 150), L2(chest, mouth, u), 48, 54)
    talking = (chatty(t) if chatty else False) and u < .1
    e = ex('talk' if talking else 'happy', lookx=(1 if turn > 0 else -1) * .9)
    e = mix(e, ex('eating', lookx=(1 if turn > 0 else -1) * .6), min(1, u * 1.4)); e['open'] *= blink(t, ph)
    if talking: e['mouth'] = .15 + .5 * abs(math.sin(t * 12 + ph))
    if .45 < cyc < 1.9 and spoken < .05: e['mouth'] = .12 + .18 * abs(math.sin(t * 9))
    if spoken > .05: e['mouth'] = .12 + .8 * spoken; e['happy'] = 0; e['open'] = 1 * blink(t, ph)
    armL = (6 + (20 * math.sin(t * 4 + ph) if (talking or spoken > .05) else 3 * nz(t, ph)), -10 - (30 if (talking or spoken > .05) else 0))
    it = held(item, 149, 252, arm[0] + arm[1], .42)
    nod = 3 * math.sin(t * 7) * spoken
    return place(char(name, e, armR=arm, armL=armL, holdR=it, head=-3 * u + nod + 2 * nz(t, ph + 1), up=1.2 * nz(t, ph, .5), armR_front=u > .4, turn=turn), X, Y, S, turn=turn)

# ======================================================================== shots
def shot_A(t):  # woman eating menchi-katsu, speaks; her friend (salaryman) at the left edge listening
    X, Y, S = W(1.15, -5.0, 1.6); w = eater('woman', X, Y, S, menchi(), .9, -.45, t, talk_spk='woman')
    X2, Y2, S2 = W(0.5, -4.85, 1.72); m = eater('salaryman', X2, Y2, S2, yakitori(), 2.1, .55, t, talk_spk='salaryman')
    return '', m + w
def shot_B(t):  # salaryman orders one more yakitori; the yakitori seller answers "haai!"; the woman chews
    X, Y, S = W(-0.3, -2.9, 1.72); m = eater('salaryman', X, Y, S, yakitori(), .3, -.5, t, talk_spk='salaryman')
    X2, Y2, S2 = W(0.2, -4.4, 1.6); w = eater('woman', X2, Y2, S2, menchi(), 2.5, -.6, t, talk_spk='woman')
    vx, vy, vs = W(-2.0, -5.05, 1.66)
    ev = ex('friendly', lookx=.9, looky=.2); ev['open'] *= blink(t, .7); mv = talkify(ev, 'yakivendor', t)
    wave = seg(t, 6.6, 6.9) - seg(t, 7.9, 8.2)
    yv = place(char('yakivendor', ev, armR=(lerp(-8, -150, wave) + 10 * math.sin(t * 9) * wave, lerp(0, -30, wave)), armL=(10, 120), head=3 * mv * math.sin(t * 8) + 2 * nz(t, 3), turn=.4, up=nz(t, 1, .5)), vx, vy, vs, turn=.4)
    return yv, m + w
def shot_C(t):  # Yusuf & Amira walk in; eaters chat at the right; Amira takes out the Halal Card
    walk = 1 - .6 * seg(t, 9.6, 10.4)
    bobY = -8 * abs(math.sin(t * 5.2)) * walk; bobA = -8 * abs(math.sin(t * 5.2 + 1.3)) * walk
    cz = CAM[0][2]; YX, YY, YS = W(-0.42, cz - 3.4, 1.74); AX, AY, AS = W(0.36, cz - 3.4, 1.62)
    # Yusuf: jealous while looking at the eaters, then skeptical at the card
    ey = ex('jealous', lookx=1, looky=-.2); ey = mix(ey, ex('longing', lookx=1, looky=-.3), seg(t, 9.5, 10.2))
    ey = mix(ey, ex('worried', lookx=.6), seg(t, 11.6, 12.2)); ey = mix(ey, ex('skeptic', lookx=.9, looky=-.3), seg(t, 16.4, 16.8)); ey['open'] *= blink(t, .2)
    my = talkify(ey, 'yusuf', t)
    yarm = (8 + 4 * math.sin(t * 5.2) * walk, -6 - 4 * math.sin(t * 5.2) * walk)
    if 16.6 < t: yarm = (lerp(8, 30, seg(t, 16.8, 17.3)), lerp(-6, 140, seg(t, 16.8, 17.3)))     # hand on hip-ish skeptic gesture
    yus = place(char('yusuf', ey, turn=.35, armL=(8 - 4 * math.sin(t * 5.2) * walk, 6), armR=yarm, head=2 * nz(t, 1) + 3 * my * math.sin(t * 8) - 4 * seg(t, 9.5, 10.2), up=1.5 * math.sin(t * 5.2) * walk + nz(t, 2, .5)), YX, YY + bobY, YS, turn=.35)
    # Amira: walks, then reaches into her bag and shows the card (L1)
    ea = ex('friendly', lookx=-.6); ea = mix(ea, ex('smug', lookx=-.8, wink=0), seg(t, 13.3, 13.8)); ea['open'] *= blink(t, 1.1)
    ma = talkify(ea, 'amira', t)
    rest = (AX + 48 * AS + 6, AY - 130 * AS); bag = (AX - 30, AY - 135 * AS); show = (AX + 55, AY - 195 * AS)
    tg = L2(rest, bag, seg(t, 13.0, 13.5)); tg = L2(tg, show, bseg(t, 13.55, 14.3))
    aR = arm_to('a', 'R', tg, AX, AY, AS)
    card = t > 13.5
    hr = held(PCARD, 148, 266, aR[0] + aR[1]) if card else ''
    ami = place(char('amira', ea, turn=-.25, armL=(6 + 4 * math.sin(t * 5.2 + 1.3) * walk, 0), armR=aR, holdR=hr, armR_front=card, head=2 * nz(t, 3) + 3 * ma * math.sin(t * 8) + 4 * seg(t, 13.0, 13.5) - 4 * seg(t, 13.6, 14.2), up=1.5 * math.sin(t * 5.2 + 1.3) * walk + 3 * seg(t, 13.0, 13.5) - 3 * seg(t, 13.6, 14.2)), AX, AY + bobA, AS, turn=-.25)
    e1 = W(1.35, -2.4, 1.72); e2 = W(1.85, -2.5, 1.6)
    back = eater('salaryman', *e1, yakitori(), 0, .7, t, chatty=lambda tt: (tt % 4.4) < 2.0) + eater('woman', *e2, menchi(), 1.8, -.7, t, chatty=lambda tt: (tt % 4.4) >= 2.2)
    return back, yus + ami
def shot_D(t):
    global VX, VY, VS, H, CARD_TOP, GRID, H2
    sw = seg(t, 28.3, 29.3)
    VX, VY, VS = W(1.55, -2.0, 1.68)
    AX, AY, AS = W(lerp(0.88, 0.25, sw), lerp(-0.95, -0.55, sw), 1.62)
    YX, YY, YS = W(lerp(0.28, 0.92, sw), lerp(-0.55, -0.95, sw), 1.74)
    H = P(1.12, 1.12, -1.3); CARD_TOP = (H[0] + 30 * AS / 2.6, H[1] - 154 * AS / 2.6); GRID = P(1.18, 1.0, -1.65); H2 = P(1.05, 1.12, -1.32)
    a_bob = -10 * math.sin(math.pi * sw) * abs(math.sin(sw * math.pi * 3)); y_bob = -10 * math.sin(math.pi * sw) * abs(math.sin(sw * math.pi * 3 + 1))
    # ---------- Amira
    a_rest = (AX + 48 * AS + 6, AY - 130 * AS); antic = (a_rest[0] - 10, a_rest[1] + 18)
    tg = L2(a_rest, antic, seg(t, 20.35, 20.55)); tg = L2(tg, H, bseg(t, 20.55, 21.4)); tg = L2(tg, a_rest, seg(t, 21.85, 22.6))
    # receives a taiyaki from Yusuf (39.4-39.9), eats at 43.3
    give_pt = ((AX + YX) / 2, AY - 150 * AS)
    tg = L2(tg, give_pt, seg(t, 39.35, 39.9)); tg = L2(tg, a_rest, seg(t, 40.1, 40.7))
    mouthA = (AX + 10, AY - 280 * AS); tg = L2(tg, mouthA, seg(t, 43.1, 43.5)); tg = L2(tg, a_rest, seg(t, 44.2, 44.7))
    aR = arm_to('a', 'R', tg, AX, AY, AS)
    reach_a = seg(t, 20.55, 21.3) - seg(t, 21.85, 22.5)
    ea = ex('friendly', lookx=.8, looky=-.5); ea = mix(ea, ex('smug', lookx=.8, looky=-.5, wink=0), seg(t, 20.6, 21.1))
    ea = mix(ea, ex('happy', lookx=.8, looky=-.4), seg(t, 22.6, 23.0)); ea = mix(ea, ex('laugh'), seg(t, 27.4, 27.8) - seg(t, 28.6, 29.0))
    if 28.3 < t < 29.6: ea['lookx'] = .9
    if t > 38.8: ea = mix(ea, ex('friendly', lookx=.9), seg(t, 38.8, 39.2))
    if t > 43.4: ea = mix(ea, ex('eating'), seg(t, 43.4, 43.6) - seg(t, 44.9, 45.2))
    ea['open'] *= blink(t, .4); ma = talkify(ea, 'amira', t)
    if 43.45 < t < 44.9: ea['mouth'] = .12 + .2 * abs(math.sin(t * 9))
    a_item = ''
    if t < 21.65: a_item = PCARD
    elif t >= 39.9: a_item = TAIB() if t > 43.45 else TAI()
    holdRa = held(a_item, 148, 266, aR[0] + aR[1]) if a_item else ''
    amira = place(char('amira', ea, armL=(6 + 3 * nz(t, 1), -4), armR=aR, holdR=holdRa, armR_front=(43.0 < t < 44.8), turn=(.5 if not (28.3 < t < 29.4) else -.3) if t < 38.9 else .55,
                       head=5 * seg(t, 20.6, 21.4) - 5 * seg(t, 22.0, 22.7) + 2 * nz(t, 2.2, .7) + 3 * ma * math.sin(t * 8), up=5 * reach_a + 1.3 * nz(t, .3, .6) - 4 * math.sin(math.pi * sw)), AX + 6 * nz(t, 5, .4), AY + a_bob, AS, turn=.5)
    # ---------- vendor
    VXt = VX - 80 * seg(t, 32.2, 32.8) + 80 * seg(t, 33.9, 34.6)
    vL_rest = (VX - 49 * VS - 10, VY - 130 * VS); vR_rest = (VXt + 49 * VS + 10, VY - 130 * VS)
    read_L, read_R = (VX - 40, VY - 300 * VS + 200), (VX + 40, VY - 300 * VS + 200)
    p = L2(vL_rest, CARD_TOP, seg(t, 21.0, 21.6)); p = L2(p, read_L, seg(t, 21.7, 22.4)); p = L2(p, vL_rest, seg(t, 27.0, 27.6))
    q = L2(vR_rest, read_R, seg(t, 21.9, 22.5))
    q = (q[0] + 16 * math.sin(t * 5) * (seg(t, 23.6, 23.9) - seg(t, 26.6, 26.9)), q[1] - 28 * (seg(t, 23.6, 23.9) - seg(t, 26.6, 26.9)))
    q = L2(q, vR_rest, seg(t, 27.0, 27.6)); q = L2(q, GRID, seg(t, 30.3, 30.9)); q = L2(q, (VXt + 10, VY - 230 * VS), seg(t, 31.0, 31.7))
    q = L2(q, H2, bseg(t, 32.4, 33.1)); q = L2(q, vR_rest, seg(t, 33.6, 34.3))
    vL = arm_to('g', 'L', p, VX, VY, VS); vR = arm_to('g', 'R', q, VXt, VY, VS)
    has_card_v = 21.65 <= t < 27.6; has_tai_v = 30.95 <= t < 33.3
    ev = ex('friendly', lookx=-.9, looky=.5); ev = mix(ev, ex('reading'), seg(t, 21.9, 22.4) - seg(t, 26.8, 27.2))
    ev = mix(ev, ex('grin', lookx=-.8, looky=.3), seg(t, 27.2, 27.6)); ev = mix(ev, ex('laugh'), seg(t, 41.0, 41.4) - seg(t, 43.0, 43.5))
    if 30.3 < t < 31.2: ev['looky'] = 1
    ev['open'] *= blink(t, 1.6); mv = talkify(ev, 'vendor', t)
    nod = 3 * math.sin(t * 7) * mv
    lean_v = -5 * seg(t, 21.0, 21.6) + 5 * seg(t, 21.7, 22.2) - 6 * seg(t, 32.2, 32.9) + 6 * seg(t, 33.7, 34.4) - 4 * seg(t, 30.3, 30.8) + 4 * seg(t, 30.9, 31.4)
    hl = held(PCARD, 51, 252, vL[0] + vL[1], .95) if has_card_v else ''
    hr = held(TAI2(), 149, 252, vR[0] + vR[1]) if has_tai_v else ''
    vendor = place(char(EP.get('vendor', 'obaachan'), ev, armL=vL, armR=vR, holdL=hl, holdR=hr, armL_front=(21.9 < t < 27.3),
                        head=7 * seg(t, 21.95, 22.5) - 7 * seg(t, 26.8, 27.3) + nod - 3 * seg(t, 20.9, 21.3) + 3 * seg(t, 21.7, 22.0) + 1.5 * nz(t, 4, .8), up=lean_v + 1.2 * nz(t, 1.1, .5), turn=-.45), VXt + 5 * nz(t, 3, .3), VY, VS, turn=-.45)
    # ---------- Yusuf
    ey = ex('skeptic', lookx=.9, looky=-.4); ey = mix(ey, ex('surprised', lookx=.9, looky=-.3), seg(t, 24.95, 25.3))
    ey = mix(ey, ex('delight', lookx=.9), seg(t, 27.3, 27.6)); ey = mix(ey, ex('grin', lookx=.9, looky=-.3), seg(t, 29.4, 29.8))
    ey = mix(ey, ex('longing', lookx=.9, looky=-.3), seg(t, 32.2, 32.5)); ey = mix(ey, ex('delight', lookx=.4), seg(t, 33.3, 33.6))
    ey = mix(ey, ex('eating'), seg(t, 37.4, 37.6)); ey = mix(ey, ex('laugh', lookx=-.8), seg(t, 40.4, 40.8))
    if 39.2 < t < 40.0: ey['lookx'] = -1
    ey['open'] *= blink(t, 2.2); my = talkify(ey, 'yusuf', t)
    if 37.45 < t < 38.3 and my < .1: ey['mouth'] = .12 + .22 * abs(math.sin(t * 9))
    up_arms = bseg(t, 24.95, 25.35) - seg(t, 26.6, 27.0) + .55 * (seg(t, 27.35, 27.7) - seg(t, 28.2, 28.5))
    jump = -26 * math.sin(math.pi * max(0, min(1, (t - 24.95) / .35))) if 24.95 < t < 25.3 else 0
    yL = (lerp(8, 150, up_arms), lerp(0, 20, up_arms))
    y_rest = (YX + 49 * YS + 6, YY - 130 * YS); order = (YX + 120, YY - 300 * YS)
    hold_pt = (YX + 70, YY - 200 * YS); mouth_pt = (YX + 2, YY - 278 * YS)
    yt = L2(y_rest, order, bseg(t, 29.6, 30.2)); yt = L2(yt, y_rest, seg(t, 31.6, 32.1))
    yt = L2(yt, (H2[0] - 6, H2[1] + 8), seg(t, 32.6, 33.2)); yt = L2(yt, hold_pt, seg(t, 33.4, 34.0))
    yt = L2(yt, mouth_pt, seg(t, 37.0, 37.4)); yt = L2(yt, hold_pt, seg(t, 38.3, 38.8))
    yt = L2(yt, ((AX + YX) / 2 + 10, AY - 150 * AS), seg(t, 39.2, 39.8)); yt = L2(yt, hold_pt, seg(t, 40.0, 40.6))
    yt = L2(yt, mouth_pt, seg(t, 42.0, 42.4)); yt = L2(yt, hold_pt, seg(t, 43.0, 43.5))
    yR = arm_to('y', 'R', yt, YX, YY, YS)
    if up_arms > .01 and t < 28.6: yR = (lerp(yR[0], -150, up_arms), lerp(yR[1], -20, up_arms))
    y_item = ''
    if 33.3 <= t < 39.9: y_item = TAI2() if t < 37.45 else f'<g transform="translate(0 6)">{TAIB()}</g><g transform="translate(4 -8)">{TAI()}</g>'
    elif t >= 39.9: y_item = TAIB()
    hy_ = held(y_item, 149, 252, yR[0] + yR[1]) if y_item else ''
    reach_y = seg(t, 32.6, 33.1) - seg(t, 33.4, 33.9)
    yusuf = place(char('yusuf', ey, turn=(.45 if not (39.1 < t < 40.2) else -.2), armL=(yL[0] + 3 * nz(t, 7), yL[1]), armR=yR, holdR=hy_, armR_front=(36.9 < t < 38.6 or 41.9 < t < 43.2),
                       head=-4 * up_arms + 2 * nz(t, 6.1, .8) + 3 * my * math.sin(t * 8) + (2 * math.sin(t * 9) if (37.5 < t < 38.3 or 42.5 < t < 43.2) else 0), up=6 * reach_y + 1.2 * nz(t, 2.5, .6) + 4 * math.sin(math.pi * sw)), YX + 5 * nz(t, 8, .35), YY + y_bob + jump, YS, turn=.45)
    e1 = W(-0.45, -3.0, 1.72); e2 = W(0.02, -3.15, 1.6)
    back = eater('salaryman', *e1, yakitori(), 0, .7, t, chatty=lambda tt: (tt % 4.4) < 2.0) + eater('woman', *e2, menchi(), 1.8, -.7, t, chatty=lambda tt: (tt % 4.4) >= 2.2) + vendor
    return back, yusuf + amira
import bisect
CAMS = {0: (0, 121, [0.2, 1.5, -1.2, 1.05, 1.45, -5.2, 3.6], [0.3, 1.5, -1.8, 1.05, 1.45, -5.2, 3.0]),
        1: (116, 251, [0.9, 1.5, 0.4, -1.1, 1.3, -4.0, 4.6], [0.8, 1.5, -0.2, -1.1, 1.3, -4.0, 4.0]),
        2: (245, 653, [0.0, 1.4, 8.4, 0.2, 1.8, -10, 4.6], [0.1, 1.4, 4.8, 0.2, 1.8, -10, 4.4]),
        3: (647, 1490, [0.85, 1.45, 4.6, 1.0, 1.2, -1.5, 5.6], [0.78, 1.45, 4.2, 1.0, 1.2, -1.5, 5.2])}
def cam_for(si, i):
    a, z, c0, c1 = CAMS[si]; u = (max(a, min(z, i)) - a) / (z - a); return [x + (y - x) * u for x, y in zip(c0, c1)]
def warpD(tn):
    kn, ko = [21.65, 24.15, 27.46, 999], [20.2, 22.7, 24.9, 996.44]
    k = max(0, min(len(kn) - 2, bisect.bisect_right(kn, tn) - 1)); u = (tn - kn[k]) / (kn[k + 1] - kn[k]); return ko[k] + u * (ko[k + 1] - ko[k])
SHOTS = [(0, 3.95, shot_A, 0, lambda t: t), (3.95, 8.25, shot_B, 1, lambda t: t), (8.25, 21.65, shot_C, 2, lambda t: t - 1.48), (21.65, 999, shot_D, 3, warpD)]
MASKS = {1: [(-2.25, 0.95, -4.325), (-1.25, 0.95, -4.325), (-1.25, 0, -4.325), (-2.25, 0, -4.325)],
         3: [(0.75, 1.0, -1.225), (1.85, 1.0, -1.225), (1.85, 0, -1.225), (0.75, 0, -1.225)]}
def bg_frame(si, i):
    a, z = CAMS[si][:2]; i = max(a, min(z, i)); return cv2.imread(f'/tmp/bg_{EID}/s{si}_{i:04d}.jpg')
def over(dst, src):
    if src.shape[2] == 3: return src.copy()
    a = src[:, :, 3:4].astype(np.float32) / 255
    return (src[:, :, :3] * a + dst * (1 - a)).astype(np.uint8)
async def main(f0, f1):
    os.makedirs(f'/tmp/c_{EID}', exist_ok=True)
    hc = cv2.imread(f'/home/claude/video/{EID}_card.png', cv2.IMREAD_UNCHANGED)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(f'<html><head><style>{font_css()}html,body{{margin:0;background:transparent}}</style></head><body><svg id="s" width="1080" height="1920"></svg></body></html>')
        async def layer(svg):
            await pg.evaluate("h => document.getElementById('s').innerHTML = h", f'<defs>{fdefs()}</defs>' + svg)
            return cv2.imdecode(np.frombuffer(await pg.screenshot(omit_background=True, type='png'), np.uint8), cv2.IMREAD_UNCHANGED)
        async def render_shot(si, fn, t, i):
            CAM[0] = cam_for(si, i)
            bgi = bg_frame(si, i); back, front = fn(SHOTS[si][4](t)); out = bgi.copy()
            if back: out = over(out, await layer(back))
            if si in MASKS:
                poly = np.array([P(*q) for q in MASKS[si]], np.int32); m = np.zeros(out.shape[:2], np.uint8); cv2.fillPoly(m, [poly], 255)
                out[m > 0] = bgi[m > 0]
            if front: out = over(out, await layer(front))
            return out
        for i in range(f0, f1):
            tn = i / FPS; TNOW[0] = tn; t = to23(tn); iui = i; i = int(round(t * FPS))
            if tn > END + 1.4:  # end cards are opaque from here
                out = np.zeros((1920, 1080, 3), np.uint8)
            else:
                si = max(k for k, s in enumerate(SHOTS) if t >= s[0] - 1e-6)
                out = await render_shot(si, SHOTS[si][2], t, i)
                # whip transition: blend with the previous shot with a horizontal smear over 8 frames
                tc = SHOTS[si][0]
                if si > 0 and t - tc < 4 / FPS:
                    prev = await render_shot(si - 1, SHOTS[si - 1][2], t, i); CAM[0] = cam_for(si, i)
                    k = (t - tc) / (4 / FPS)  # 0..1
                    w1 = int(80 * (1 - k)) * 2 + 1; out = cv2.blur(out, (w1, 1))
                    pw = int(80) * 2 + 1; prev = cv2.blur(prev, (pw, 1))
                    out = cv2.addWeighted(out, .5 + .5 * k, prev, .5 - .5 * k, 0)
                nx = [s for s in SHOTS if 0 < s[0] - t <= 4 / FPS]
                if nx:
                    k = 1 - (nx[0][0] - t) / (4 / FPS); w1 = int(80 * k) * 2 + 1; out = cv2.blur(out, (w1, 1))
                # big Halal Card when it changes hands
                kk = min(seg(t, 23.05, 23.35), 1 - seg(t, 24.5, 24.8))
                if kk > .01:
                    sc = .42 * (.7 + .3 * kk); card = cv2.resize(hc, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
                    if card.shape[2] == 3: card = np.dstack([card, np.full(card.shape[:2], 255, np.uint8)])
                    card = card.copy(); card[:, :, 3] = (card[:, :, 3].astype(np.float32) * kk).astype(np.uint8)
                    out = (out.astype(np.float32) * (1 - .35 * kk)).astype(np.uint8)
                    x, y = 540 - card.shape[1] // 2, 330 + int(40 * (1 - kk)); h, w = card.shape[:2]
                    out[y:y + h, x:x + w] = over(out[y:y + h, x:x + w], card)
            ui = cv2.imread(f'/tmp/ui_{EID}/u{min(iui, NUI - 1):04d}.png', cv2.IMREAD_UNCHANGED)
            out = over(out, ui)
            cv2.imwrite(f'/tmp/c_{EID}/f{iui:04d}.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 92])
        await b.close()
if __name__ == '__main__':
    asyncio.run(main(int(sys.argv[1]), int(sys.argv[2])))
