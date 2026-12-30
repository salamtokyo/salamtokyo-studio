"""Salam Tokyo cast in the ORIGINAL flat style (rig.py) + fluid parametric faces + IK arms + held items."""
import sys, math, re
pass
from rig import yusuf_rig, amira_rig
def lerp(a, b, t): return a + (b - a) * t
# ---------------------------------------------------------------- expressions (parametric, interpolable)
BASE = dict(open=1.0, lookx=0.0, looky=0.0, happy=0.0, wide=0.0, brow=0.0, tilt=0.0, smile=0.5, mouth=0.0, blush=.35, wink=0.0, sweat=0.0, chew=0.0)
EX = {
 'neutral': dict(smile=.2), 'happy': dict(smile=1, brow=.2), 'talk': dict(smile=.5, mouth=.45),
 'grin': dict(smile=1, mouth=.75, brow=.3, blush=.6), 'laugh': dict(happy=1, smile=1, mouth=.9, brow=.5, blush=.8),
 'jealous': dict(open=.55, lookx=.9, brow=-.3, tilt=-1, smile=-.7, blush=0), 'longing': dict(open=1.15, lookx=.8, looky=-.3, brow=.6, tilt=.9, smile=-.3, mouth=.2, blush=.5),
 'skeptic': dict(open=.6, lookx=-.5, brow=.1, tilt=-.6, smile=-.2, wink=.4, blush=0), 'surprised': dict(wide=1, brow=1, smile=0, mouth=.8, blush=.2),
 'worried': dict(brow=.4, tilt=1, smile=-.6, sweat=1, blush=0), 'smug': dict(wink=1, brow=.2, tilt=-.3, smile=.9, blush=.5),
 'reading': dict(open=.75, looky=.9, brow=.3, tilt=.3, smile=0), 'delight': dict(happy=1, smile=1, mouth=.6, brow=.6, blush=1),
 'eating': dict(happy=1, smile=.7, chew=1, brow=.3, blush=1), 'friendly': dict(smile=1, mouth=.4, brow=.35, blush=.5),
 'stern': dict(brow=-.2, tilt=-.8, smile=-.1, blush=0),
 'sniff': dict(open=.12, brow=.45, tilt=.5, smile=-.35, mouth=0, blush=0),
}
def ex(name, **kw): e = dict(BASE); e.update(EX[name]); e.update(kw); return e
def mix(a, b, t): return {k: lerp(a[k], b[k], t) for k in a}
# face geometry per character (in the 200x400 rig box)
GEO = {'y': dict(cx=100, ex=15, ey=92, by=78, my=110, w=11, ink='#1E1A17', lip='#6B3A28', ch=(74, 126, 104)),
       'a': dict(cx=100, ex=11, ey=97, by=83, my=112, w=9, ink='#3A2A22', lip='#7A3B2E', ch=(80, 120, 107), bw=2.8, bl=5.5, bo=2.5),
       'g': dict(cx=100, ex=15, ey=94, by=80, my=112, w=11, ink='#1E1A17', lip='#7A3B2E', ch=(75, 125, 106))}
def face(geo, e, browc=None, turn=0.0):
    g = dict(GEO[geo]); g['cx'] = g['cx'] + turn * 13; g['ex'] = g['ex'] * (1 - .22 * abs(turn)); g['ch'] = (g['ch'][0] + turn * 13, g['ch'][1] + turn * 13, g['ch'][2])
    cx, ink, lip = g['cx'], g['ink'], g['lip']; bc = browc or ink
    s = ''
    if e['blush'] > .02: s += ''.join(f'<circle cx="{x}" cy="{g["ch"][2]}" r="6.5" fill="#E07A5F" fill-opacity="{.45*e["blush"]:.2f}"/>' for x in g['ch'][:2])
    for side in (-1, 1):
        x = cx + side * g['ex']; y = g['ey']
        lx, ly = e['lookx'] * 2.6, e['looky'] * 2.2
        happy = e['happy'] if not (side == 1 and e['wink'] > .5) else 1
        if happy > .5:
            s += f'<path d="M{x-6},{y+1} q6,-7 12,0" stroke="{ink}" stroke-width="3.8" fill="none" stroke-linecap="round"/>'
        elif e['wide'] > .5:
            s += f'<circle cx="{x}" cy="{y-1}" r="7" fill="#fff" stroke="{ink}" stroke-width="2"/><circle cx="{x+lx*.8:.1f}" cy="{y-1+ly*.8:.1f}" r="2.8" fill="{ink}"/>'
        else:
            op = e['open'] * (1 - .35 * (e['wink'] if side == 1 else 0))
            ry = max(.6, 4.6 * min(op, 1.2))
            s += f'<ellipse cx="{x+lx:.1f}" cy="{y+ly:.1f}" rx="4.5" ry="{ry:.2f}" fill="{ink}"/>'
            if op > .6: s += f'<circle cx="{x+lx+1.4:.1f}" cy="{y+ly-1.6:.1f}" r="1.2" fill="#fff" fill-opacity=".85"/>'
            if op < .8: s += f'<path d="M{x-6},{y-ry+.5:.1f} L{x+6},{y-ry+.5:.1f}" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
        # brow
        base = g['by'] - e['brow'] * 6 - (2 if e['wide'] > .5 else 0)
        inner = base - e['tilt'] * 5 * 1; outer = base + e['tilt'] * 2
        bl, bo, bw = g.get('bl', 8), g.get('bo', 0), g.get('bw', 4)
        bx = x + side * bo; xi, xo = bx - side * bl, bx + side * bl
        s += f'<path d="M{xi:.1f},{inner:.1f} Q{bx:.1f},{base - 3.5:.1f} {xo:.1f},{outer:.1f}" stroke="{bc}" stroke-width="{bw}" stroke-linecap="round" fill="none"/>'
    # mouth
    my, w = g['my'], g['w'] * (1 + .15 * e['smile'])
    sm, op = e['smile'], e['mouth'] + (.25 * (0.5 + 0.5 * math.sin(e['chew'] * 0)) if e['chew'] > .5 else 0)
    if op < .08:
        cy = my - sm * 3
        s += f'<path d="M{cx-w:.1f},{cy:.1f} Q{cx},{my + sm * 8:.1f} {cx+w:.1f},{cy:.1f}" stroke="{lip}" stroke-width="3.5" stroke-linecap="round" fill="none"/>'
    elif e['wide'] > .5 and sm < .3:
        s += f'<ellipse cx="{cx}" cy="{my+3}" rx="{6+2*op:.1f}" ry="{5+6*op:.1f}" fill="{lip}"/><ellipse cx="{cx}" cy="{my+3+4*op:.1f}" rx="4" ry="{1.5+1.5*op:.1f}" fill="#E07A7A"/>'
    else:
        top = my - sm * 2.5; b = my + 2 + op * 9 + max(sm, 0) * 2; ctl = 2 * b - top
        mid = f'mth{int(cx)}{int(my)}{int(op*100)}{int(sm*100)}'
        path = f'M{cx-w:.1f},{top:.1f} Q{cx},{top - 1 + (1 - sm) * 2:.1f} {cx+w:.1f},{top:.1f} Q{cx},{ctl:.1f} {cx-w:.1f},{top:.1f}Z'
        s += f'<clipPath id="{mid}"><path d="{path}"/></clipPath><path d="{path}" fill="{lip}"/><g clip-path="url(#{mid})">'
        if sm > .6: s += f'<rect x="{cx-w}" y="{top-2:.1f}" width="{2*w}" height="{2.2+op*1.5:.1f}" fill="#fff"/>'
        if op > .3: s += f'<ellipse cx="{cx}" cy="{b+1:.1f}" rx="{w*.6:.1f}" ry="{2+op*3:.1f}" fill="#E07A7A"/>'
        s += '</g>'
    if e['sweat'] > .5: s += f'<path d="M{cx+38},{g["ey"]-22} q5,9 0,13 q-5,-4 0,-13z" fill="#9AD4F5"/>'
    return s
# ---------------------------------------------------------------- bodies
def strip_faces(svg, p):
    return re.sub(rf'<g id="{p}F-[a-z]+" opacity="0">.*?</g>(?=<g id="{p}F-|</g></g>$)', '', svg, flags=re.S)
def generic(p, back=False, skin='#E6B896', hair='#1E1A17', top='#5A7DB5', pants='#2B2F3A', shoe='#2A2420', hairstyle='short', extra='', apron=None, apron_txt='', headband=None, glasses=False, tie=None, inner=None, gray=False):
    def arm(side, sx):
        return (f'<g id="{p}Arm{side}"><rect x="{sx-11}" y="146" width="22" height="58" rx="11" fill="{top}"/>'
                f'<g id="{p}Fore{side}"><rect x="{sx-11}" y="192" width="22" height="54" rx="11" fill="{top}"/>'
                f'<rect x="{sx-11}" y="234" width="22" height="10" rx="5" fill="#000" fill-opacity="0.15"/><g id="{p}Hold{side}"></g>'
                f'<circle cx="{sx}" cy="252" r="11" fill="{skin}"/></g></g>')
    HS = {
     'short': f'<path d="M60 86 C56 50 80 38 100 38 C122 38 146 50 140 86 C136 70 124 62 100 62 C78 62 64 70 60 86 Z" fill="{hair}"/>',
     'side': f'<path d="M60 88 C54 46 84 34 106 36 C134 38 148 56 140 86 C130 66 112 56 86 64 C72 68 64 76 60 88 Z" fill="{hair}"/><path d="M86 64 C96 50 116 46 132 58" stroke="{hair}" stroke-width="6" fill="none"/>',
     'bob': f'<path d="M56 124 C48 70 62 44 100 42 C138 44 152 70 144 124 L132 124 C134 98 128 82 118 74 C102 80 84 80 70 74 C66 88 66 106 68 124 Z" fill="{hair}"/>',
     'pony': f'<path d="M60 86 C56 50 80 38 100 38 C122 38 146 50 140 86 C136 70 124 62 100 62 C78 62 64 70 60 86 Z" fill="{hair}"/><path d="M134 60 Q170 70 154 126 Q146 96 132 82 Z" fill="{hair}"/>',
     'bun': f'<path d="M62 92 C58 60 80 50 100 50 C120 50 142 60 138 92 C134 76 122 68 100 68 C78 68 66 76 62 92 Z" fill="{hair}"/><circle cx="100" cy="44" r="16" fill="{hair}"/>',
     'bald': f'<path d="M60 92 C58 80 62 74 66 72 L68 92 Z M140 92 C142 80 138 74 134 72 L132 92 Z" fill="{hair}"/>',
    }
    body = f'<rect x="62" y="136" width="76" height="126" rx="26" fill="{top}"/>'
    if inner: body += f'<path d="M88 136 L100 170 L112 136 Z" fill="{inner}"/>'
    if tie: body += f'<path d="M100 150 l-6 8 l4 50 l2 6 l2 -6 l4 -50z" fill="{tie}"/>'
    if apron: body += f'<path d="M70 168 L130 168 L136 268 L64 268 Z" fill="{apron}"/><path d="M76 168 L84 140 M124 168 L116 140" stroke="{apron}" stroke-width="5"/><text x="100" y="214" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="15" fill="#F4F1EA">{apron_txt}</text>'
    body += extra
    head = (f'<g id="{p}Head"><rect x="88" y="116" width="24" height="26" rx="8" fill="{skin}"/>'
            f'<circle cx="60" cy="94" r="8" fill="{skin}"/><circle cx="140" cy="94" r="8" fill="{skin}"/><circle cx="100" cy="92" r="40" fill="{skin}"/>'
            + '<g id="FEAT">' + HS[hairstyle]
            + (f'<path d="M62 84 q-3 10 0 18 M138 84 q3 10 0 18" stroke="#BDB8B0" stroke-width="5" fill="none"/>' if gray else '')
            + (f'<path d="M58 70 Q100 52 142 70 L142 80 Q100 62 58 80 Z" fill="{headband}"/><path d="M140 72 l14 -8 l-2 14z" fill="{headband}"/>' if headband else '')
            + ('' if not back else f'<circle cx="100" cy="90" r="41" fill="{hair}"/><path d="M66 112 Q100 128 134 112 L134 104 Q100 118 66 104Z" fill="{hair}"/>')
            + ('<g id="FACE"></g>' if not back else '')
            + (f'<g fill="none" stroke="#1E1A17" stroke-width="2.6"><circle cx="85" cy="94" r="10"/><circle cx="115" cy="94" r="10"/><path d="M95 93 h10"/></g>' if glasses else '') + '</g>'
            + '</g>')
    return (f'<ellipse cx="100" cy="388" rx="62" ry="8" fill="#000" fill-opacity="0.12"/>'
            f'<rect x="69" y="252" width="30" height="116" rx="8" fill="{pants}"/><rect x="101" y="252" width="30" height="116" rx="8" fill="{pants}"/>'
            f'<rect x="58" y="360" width="44" height="20" rx="10" fill="{shoe}"/><rect x="98" y="360" width="44" height="20" rx="10" fill="{shoe}"/>'
            f'<g id="{p}Up">{body}{arm("L", 51)}{arm("R", 149)}{head}</g>')
def yusuf(p='y'):
    s = strip_faces(yusuf_rig(p), p)
    s = re.sub(rf'<g id="{p}Item">.*?</g></g></g>', f'<g id="{p}HoldR"></g>', s, count=1, flags=re.S) if f'<g id="{p}Item">' in s else s
    s = s.replace(f'<circle cx="51" cy="252" r="11"', f'<g id="{p}HoldL"></g><circle cx="51" cy="252" r="11"')
    return s[:-8] + '<g id="FACE"></g>' + s[-8:]
def amira(p='a'):
    s = strip_faces(amira_rig(p), p)
    i = s.index(f'<g id="{p}Item">'); j = s.index('</g></g>', i) + 8
    s = s[:i] + f'<g id="{p}HoldL"></g>' + s[j:]
    s = s.replace('<circle cx="148" cy="266" r="10"', f'<g id="{p}HoldR"></g><circle cx="148" cy="266" r="10"')
    return s[:-8] + '<g id="FACE"></g>' + s[-8:]
PIV = {'y': dict(up=(100, 262), head=(100, 128), armL=(51, 150), foreL=(51, 198), armR=(149, 150), foreR=(149, 198), handL=(51, 252), handR=(149, 252)),
       'a': dict(up=(100, 262), head=(100, 132), armL=(52, 160), foreL=(52, 210), armR=(148, 160), foreR=(148, 210), handL=(52, 266), handR=(148, 266))}
# ---------------------------------------------------------------- posing
def _grab(svg, gid):
    a = svg.index(f'<g id="{gid}"'); depth, i = 0, a
    while True:
        o = svg.find('<g', i); c = svg.find('</g>', i)
        if o != -1 and o < c: depth += 1; i = o + 2
        else:
            depth -= 1; i = c + 4
            if depth == 0: return svg[:a] + svg[i:], svg[a:i]
def pose(svg, p, kind, e, up=0, head=0, armL=(8, 0), armR=(-8, 0), holdL='', holdR='', browc=None, front=None, armR_front=False, armL_front=False, turn=0.0, legs=(0, 0), souffle=0.0):
    pv = PIV['a' if kind == 'a' else 'y']
    if abs(legs[0]) > .2 or abs(legs[1]) > .2:     # jambes : chaque jambe (avec sa chaussure) tourne autour de la hanche
        i = svg.index(f'<g id="{p}Up"'); low = svg[:i]; m = re.match(r'<ellipse[^>]*/>', low); sh = m.group(0) if m else ''; low = low[len(sh):]
        cl = f'<clipPath id="{p}jl"><rect x="-60" y="180" width="160" height="300"/></clipPath><clipPath id="{p}jr"><rect x="100" y="180" width="160" height="300"/></clipPath>'
        svg = sh + cl + f'<g transform="rotate({legs[0]:.1f} 84 256)"><g clip-path="url(#{p}jl)">{low}</g></g><g transform="rotate({legs[1]:.1f} 116 256)"><g clip-path="url(#{p}jr)">{low}</g></g>' + svg[i:]
    rot = lambda gid, a, c: svg.replace(f'<g id="{p}{gid}">', f'<g id="{p}{gid}" transform="rotate({a:.2f} {c[0]} {c[1]})">', 1)
    for gid, a, c in (('Up', up, pv['up']), ('Head', head, pv['head']), ('ArmL', armL[0], pv['armL']), ('ForeL', armL[1], pv['foreL']), ('ArmR', armR[0], pv['armR']), ('ForeR', armR[1], pv['foreR'])):
        svg = rot(gid, a, c)
    for side, arm in (('L', armL), ('R', armR)):         # raccourci : l'avant-bras vient vers la caméra
        k = arm[2] if len(arm) > 2 else 1.0
        if k < .995:
            c = pv['fore' + side]; h = pv['hand' + side]
            svg = svg.replace(f'<g id="{p}Fore{side}" transform="rotate(', f'<g id="{p}Fore{side}" transform="translate({c[0]} {c[1]}) rotate(', 1)
            i = svg.index(f'<g id="{p}Fore{side}" transform="'); j = svg.index('"', i + len(f'<g id="{p}Fore{side}" transform="'))
            t0 = svg[i + len(f'<g id="{p}Fore{side}" transform="'):j]   # translate(c) rotate(a cx cy)
            ang = float(re.search(r'rotate\(([-\d.]+)', t0).group(1))
            svg = svg[:i] + f'<g id="{p}Fore{side}" transform="rotate({ang:.2f} {c[0]} {c[1]}) translate({c[0]} {c[1]}) scale(1 {k:.3f}) translate({-c[0]} {-c[1]})"' + svg[j + 1:]
            inv = f'translate({h[0]} {h[1]}) scale(1 {1 / k:.3f}) translate({-h[0]} {-h[1]})'
            hold = holdL if side == 'L' else holdR
            if side == 'L': holdL = f'<g transform="{inv}">{hold}</g>' if hold else ''
            else: holdR = f'<g transform="{inv}">{hold}</g>' if hold else ''
            svg = re.sub(rf'<circle cx="{h[0]}" cy="{h[1]}" r="(\d+)"', lambda m_: f'<circle transform="{inv}" cx="{h[0]}" cy="{h[1]}" r="{m_[1]}"', svg, count=1)
    if abs(souffle) > 1e-4:     # respiration : le haut du corps gonfle un peu depuis les hanches
        cx, cy = pv['up']; svg = svg.replace(f'<g id="{p}Up" transform="', f'<g id="{p}Up" transform="translate({cx} {cy}) scale({1 + souffle * .5:.4f} {1 + souffle:.4f}) translate({-cx} {-cy}) ', 1)
    svg = svg.replace(f'<g id="{p}HoldL"></g>', holdL).replace(f'<g id="{p}HoldR"></g>', holdR)
    if armL_front:
        svg, g = _grab(svg, f'{p}ArmL'); k = svg.rindex('</g>'); svg = svg[:k] + g + svg[k:]
    if armR_front:
        svg, g = _grab(svg, f'{p}ArmR'); k = svg.rindex('</g>'); svg = svg[:k] + g + svg[k:]
    feat = '<g id="FEAT">' in svg
    svg = svg.replace('<g id="FEAT">', f'<g id="FEAT" transform="translate({turn*9:.1f} 0)">', 1)
    svg = svg.replace('<g id="FACE"></g>', face('a' if kind == 'a' else ('y' if kind == 'y' else 'g'), e, browc, 0.0 if feat else turn))
    return svg
def ik(sh, tgt, L1=48, L2=54, prefer_low=True):
    """Bras humain (30/12, v2). Le coude pend naturellement le long du corps ; quand la main vient devant la poitrine ou le visage,
    l'avant-bras vient vers la caméra, donc il paraît plus court (raccourci) au lieu de faire sortir le coude en « aile de poulet ».
    Renvoie (rotation épaule, rotation coude, raccourci de l'avant-bras 0.45..1)."""
    dehors = 1 if sh[0] > 100 else -1                     # côté extérieur du corps
    dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]
    phi = math.degrees(math.atan2(-dx, dy))               # même convention que les rotations SVG du rig
    pend = max(-28, min(28, phi * .3)) - dehors * 10      # coude qui pend, un peu écarté du corps
    def coude(t1): return sh[0] - L1 * math.sin(math.radians(t1)), sh[1] + L1 * math.cos(math.radians(t1))
    best = None
    for k in range(-1800, 1801, 5):                       # angle d'épaule le plus proche du « coude qui pend » qui permet d'atteindre la main
        t1 = pend + k / 10
        ex, ey = coude(t1); dd = math.hypot(tgt[0] - ex, tgt[1] - ey)
        if .45 * L2 <= dd <= L2 + .01 and ey > sh[1] - L1 * .55:
            best = t1; break
        if k > 0: continue
    if best is None:                                      # cible trop loin : bras tendu vers elle
        t1 = phi; ex, ey = coude(t1); f = math.degrees(math.atan2(-(tgt[0] - ex), tgt[1] - ey)); return t1, f - t1, 1.0
    # recherche symétrique (on alterne +/-) pour trouver l'angle faisable le plus proche
    cands = []
    for k in range(0, 1801, 5):
        for sg in ((1,) if k == 0 else (1, -1)):
            t1 = pend + sg * k / 10; ex, ey = coude(t1); dd = math.hypot(tgt[0] - ex, tgt[1] - ey)
            if .45 * L2 <= dd <= L2 + .01 and ey > sh[1] - L1 * .55: cands.append(t1)
        if cands: break
    t1 = cands[0]; ex, ey = coude(t1); dd = math.hypot(tgt[0] - ex, tgt[1] - ey)
    f = math.degrees(math.atan2(-(tgt[0] - ex), tgt[1] - ey)); r = f - t1
    r = (r + 180) % 360 - 180
    return t1, r, min(1.0, dd / L2)
def arm_to(kind, side, world_target, X, Y, S, up=0):
    """Target given in screen coords for a character whose feet-centre is at (X,Y) scale S (rig units 200x400, feet at y=388)."""
    pv = PIV['a' if kind == 'a' else 'y']
    tx = (world_target[0] - X) / S + 100; ty = (world_target[1] - Y) / S + 388
    sh = pv['armL'] if side == 'L' else pv['armR']
    L1 = pv['foreL'][1] - pv['armL'][1]; L2 = pv['handL'][1] - pv['foreL'][1]
    return ik(sh, (tx, ty), L1, L2)
def place(svg, X, Y, S, flip=False, turn=0.0, sq=0.0):
    # sq > 0 : le perso s'étire (élan, sursaut) ; sq < 0 : il s'écrase (atterrissage) — les pieds restent au sol
    sx = S * (1 - .1 * abs(turn)) * (-1 if flip else 1) * (1 - .6 * sq); sy = S * (1 + sq)
    return f'<g transform="translate({X - 100*sx:.1f} {Y - 388*sy:.1f}) scale({sx:.3f} {sy:.4f})">{svg}</g>'
# ---------------------------------------------------------------- held items (drawn under the hand circle)
def held(item_svg, hx, hy, rot=0, s=1.0, dx=0, dy=0):
    return f'<g transform="translate({hx+dx} {hy+dy}) rotate({rot}) scale({s})">{item_svg}</g>'
CARD = ('<g transform="translate(-6 -62)"><rect x="0" y="0" width="42" height="64" rx="5" fill="#FBF6EE" stroke="#2F6B4F" stroke-width="2"/>'
        '<rect x="4" y="4" width="34" height="10" rx="2" fill="#2F6B4F"/><text x="21" y="12" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="5.4" fill="#fff">HALAL CARD</text>'
        '<text x="21" y="26" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="7" fill="#1F2A24">ハラールカード</text>'
        + ''.join(f'<rect x="6" y="{31+k*5}" width="{30-(k%2)*6}" height="2" rx="1" fill="#8A847C"/>' for k in range(3))
        + '<rect x="6" y="48" width="30" height="4" rx="2" fill="#C8372D"/><rect x="6" y="54" width="30" height="4" rx="2" fill="#2F6B4F"/></g>')
