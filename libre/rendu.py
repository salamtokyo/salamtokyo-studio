"""Images : décor 3D + personnages 2D articulés + sous-titres, image par image. Usage : python rendu.py episodes/x.json work/x [début fin | test t1,t2]"""
import base64, sys, os, json, math, asyncio, http.server, threading, functools, html, re
import numpy as np
from persos import *; from plats import PLATS, defs; from senbei import PCARD; from decors import DECORS
W, H, FPS = 1080, 1920, 30; ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI)
def E(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def seg(t, a, b): return E((t - a) / (b - a))
def rebond(t, a, b): u = max(0., min(1., (t - a) / (b - a))); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2
def L2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
def nz(t, p, f=1.): return math.sin(t * 1.3 * f + p) * .6 + math.sin(t * 2.9 * f + p * 1.7) * .3
def proj(c, p):
    pos = np.array(c[:3], float); f = np.array(c[3:6], float) - pos; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); d = np.array(p, float) - pos
    z = max(.05, d @ f); t = math.tan(math.radians(20)); return ((d @ r) / (z * t * W / H) * .5 + .5) * W, (.5 - (d @ u) / (z * t) * .5) * H, z
MAIN = {'y': ((149, 150), (149, 252), 48, 54), 'g': ((149, 150), (149, 252), 48, 54), 'a': ((148, 160), (148, 266), 50, 56)}
class Film:
    def __init__(s, ep, tl):
        s.ep, s.tl, s.L = ep, tl, tl['lignes']; s.D = DECORS[ep['lieu']]; s.P = s.D['places']; s.plat = PLATS[ep['plat']][1]; s.carte = CARD if (ep.get('carte') or {}).get('type') != 'phrase' else PCARD
        a = lambda n, k='pre': next((l[k] for l in s.L if l['action'] == n), 1e9)
        s.t_carte, s.f_carte, s.t_serv, s.t_mange = a('carte'), a('carte', 'fin'), a('service', 'deb') + .5, a('mange')
        parle = list(dict.fromkeys(l['qui'] for l in s.L)); s.marchand = next((q for q in parle if q in MARCHANDS), 'vendeur')
        s.ou = {'yusuf': 'yusuf', 'amira': 'amira', s.marchand: 'marchand', 'homme': 'client1', 'femme': 'client2'}
    def pos(s, q): return s.P[s.ou.get(q, 'client1')]
    def ligne(s, t): return max((i for i, l in enumerate(s.L) if t >= l['pre']), default=0)
    def bouche(s, q, t): m = s.tl['bouches'].get(q); i = int(t * FPS); return m[i] if m and 0 <= i < len(m) else 0.
    def cam(s, t):
        k = s.ligne(t); l = s.L[k]; u = min(1.3, (t - l['pre']) / max(.5, l['fin'] - l['pre'])); a, b = s.D['large']
        q = l['qui']; gros = k == 0 or q in CLIENTS or (l['action'] not in ('carte', 'service') and k % 3 != 0 and t > l['deb'] - .3) or l['action'] == 'mange'
        if t > s.L[-1]['pre'] and k == len(s.L) - 1: gros = False
        if not gros: return [lerp(x, y, u) for x, y in zip(a, b)]
        x, y, z = s.pos(q); h = PERSOS[q][2] * .84; d = 2.75 - .2 * u
        return [lerp(x, a[0], .18), h + .1, z + d, x, h + .13, z]
    def expr(s, q, t, parle, l):
        base = {'yusuf': 'longing' if t < s.t_serv else 'delight', 'amira': 'friendly', 'femme': 'happy', 'homme': 'happy'}.get(q, 'friendly')
        if q == s.marchand and s.f_carte + .3 < t < s.f_carte + 2.6 and not parle: base = 'reading'
        e = ex(l['jeu'] if parle and l.get('jeu') in EX else base); ph = sum(map(ord, q)) * .13
        if (t + ph) % 3.3 < .1 and e['wide'] < .5: e['open'] *= .05
        sx, me = s.pos(l['qui'])[0], s.pos(q)[0]; e['lookx'] = (.6 if me < .4 else -.6) if parle else max(-1, min(1, (sx - me) * 1.8))
        e['mouth'] = max(.02, s.bouche(q, t) * .9) if parle else 0
        return e
    def perso(s, q, t, c, l):
        fn, g, h, bc = PERSOS[q]; x, y, z = s.pos(q); X, Y, dist = proj(c, (x, y, z)); parle = l['qui'] == q and l['deb'] - .05 <= t <= l['fin'] + .1
        if dist < 1.5 and not parle: return ''       # trop près de la caméra : il masquerait celui qui parle
        if not -350 < X < W + 350: return ''
        S = (Y - proj(c, (x, y + h, z))[1]) / 352; ph = len(q) * 1.7 + ord(q[0]); e = s.expr(q, t, parle, l); m = s.bouche(q, t) if parle else 0; tour = .3 if x < .5 else -.3
        sh, mn, l1, l2 = MAIN[g]; repos = (152 + 2 * nz(t, ph), mn[1]); poitrine = (128, 205); levee = (166, 150); bou = (106, 120)
        cible, objet, devant = repos, '', False
        aL = (8 + 3 * nz(t, ph + 2), 10)
        if parle:
            k = E(min((t - l['deb'] + .05) * 4, (l['fin'] + .1 - t) * 4)); cible = L2(repos, (168 + 8 * math.sin(t * 5 + ph), 186 + 12 * math.sin(t * 6.3 + ph)), k); aL = (lerp(aL[0], 24 - 6 * math.sin(t * 5.6), k), lerp(10, 62 + 16 * math.sin(t * 6.1 + ph), k)); devant = True
        if q == 'amira' and s.t_carte < t < s.f_carte + .5: cible = L2(repos, levee, rebond(t, s.t_carte, s.t_carte + .45)); objet = s.carte; devant = True
        if q == s.marchand and s.f_carte + .5 <= t < s.t_serv - .6 and t < s.f_carte + 9: cible = L2(repos, (134, 190), seg(t, s.f_carte + .4, s.f_carte + .8)); objet = s.carte; devant = True
        if q == s.marchand and s.t_serv - .5 <= t < s.t_serv + .1: cible = L2(repos, (60, 190), seg(t, s.t_serv - .5, s.t_serv)); objet = s.item(); devant = True
        if q in ('yusuf', 'amira') and t >= s.t_serv + .1:
            croque = q == 'yusuf' and t > s.t_mange + .45; objet = s.item(croque); u = 0
            if q == 'yusuf': u = seg(t, s.t_mange, s.t_mange + .4) - seg(t, s.t_mange + .95, s.t_mange + 1.25)
            cible = L2((134, 200 + 3 * nz(t, ph)), bou, u); devant = True
            if u > .3 or (q == 'yusuf' and s.t_mange < t < s.t_mange + 1.35): e = mix(e, ex('eating'), .9); e['mouth'] = .12 + .2 * abs(math.sin(t * 10)); e['happy'] = 1
        if q in CLIENTS and parle: objet = f'<g transform="scale(.46)">{s.plat(True)}</g>'
        elif q in CLIENTS:
            cy = (t + ph) % 4; u = seg(cy, 0, .4) - seg(cy, 1, 1.4); cible = L2(poitrine, (110, 122), u); objet = f'<g transform="scale(.46)">{s.plat(True)}</g>'
            if u > .3 or .4 < cy < 2: e = mix(e, ex('eating'), .8)
        aR = ik(sh, cible, l1, l2); tot = aR[0] + aR[1]
        tenu = f'<g transform="translate({mn[0]} {mn[1]}) rotate({-tot:.1f})">{objet}</g>' if objet else ''
        kw = {}
        if q == s.marchand and s.D.get('tenue'): t_ = s.D['tenue']; kw = dict(apron=t_.get('tablier'), apron_txt=t_.get('texte', ''), headband=t_.get('bandeau'))
        svg = pose(fn(q[:2] + 'x', **kw), q[:2] + 'x', g, e, armR=aR, armL=aL, holdR=tenu, browc=bc, armR_front=devant, armL_front=parle, head=2 * nz(t, ph) + 3 * m * math.sin(t * 8), up=1.2 * nz(t, ph, .6), turn=tour)
        return place(svg, X, Y - 3 * abs(math.sin(t * 7)) * m * S, S, turn=tour)
    def item(s, croque=False): return f'<g transform="translate(0 -6) scale(.72)">{s.plat(croque)}</g>'
    def texte(s, t):
        for i, l in enumerate(s.L):
            z = min(l['fin'] + .55, s.L[i + 1]['deb'] - .04 if i + 1 < len(s.L) else 1e9)
            if l['deb'] - .1 <= t < z:
                o = min(1, (t - l['deb'] + .1) / .1); e = html.escape; nom = NOMS.get(l['qui'], l['qui'].upper()); f = 27 if len(l['en']) < 105 else 23
                if l['langue'] == 'ja': b = f'<div style="background:#fff;border:3px solid #9A3D5A;border-radius:20px;padding:10px 14px 12px"><div style="font:900 11px Nunito;letter-spacing:.14em;color:#9A3D5A">{e(nom)}</div><div style="font:800 {f-2}px/1.2 Nunito;color:#1F2A24;margin-top:3px">{e(l["en"])}</div><div style="font:700 17px/1.3 \'Noto Sans CJK JP\';color:#4E5A53;margin-top:4px">{e(l["texte"])}</div></div>'
                else: b = f'<div style="background:rgba(16,22,19,.88);border-radius:18px;padding:12px 16px"><div style="font:800 12px Nunito;letter-spacing:.12em;margin-bottom:4px;color:{"#9FD8B8" if l["qui"]=="yusuf" else "#F4B6C8"}">{e(nom)}</div><div style="font:800 {f}px/1.2 Nunito;color:#fff">{e(l["texte"])}</div><div style="font:600 14px/1.3 Nunito;color:#E8E8E8;margin-top:5px">{e(l["fr"])}</div><div dir="rtl" style="font:600 16px/1.4 PlexAr;color:#E8E8E8;margin-top:3px">{e(l["ar"])}</div></div>'
                return boite(b, 60, 300, o)
        return ''
    def fond(s, t): return ''
    def titre(s, t):
        a = 1 - seg(t, 1.5, 1.8)
        if a <= 0: return ''
        g = (s.ep.get('accroche', '') + '|').split('|'); e = html.escape; n = min(60, int(620 / max(1, len(g[0])) * 1.35)); j = f'Day {s.ep["jour"]} in Tokyo…' if s.ep.get('jour') else 'In Tokyo…'
        return boite(f'<div style="display:inline-block;background:rgba(20,28,24,.72);border-radius:26px;padding:16px 28px 20px;max-width:500px"><div style="font:800 22px Nunito;color:#fff">{e(j)}</div><div style="font:700 {n}px/1.04 Fredoka;color:#F2C94C;margin:4px 0">{e(g[0])}</div><div style="font:800 23px Nunito;color:#fff">{e(g[1])}</div></div>', 1240, 240, a)
    def fin(s, t):
        u = t - s.tl['carte']; e = ex('friendly'); e['mouth'] = s.tl['outro'][min(len(s.tl['outro']) - 1, int(u * FPS))] if u * FPS < len(s.tl['outro']) else 0; k = rebond(u, .2, .6)
        aR = ik((148, 160), (178, 175 + 4 * math.sin(t * 5)), 50, 56); a = pose(amira('fi'), 'fi', 'a', e, armR=aR, armL=(8, 4), armR_front=True, head=2 * nz(t, 1), up=nz(t, 2), turn=.2)
        return (place(a, 330, 1790, 2.75) + f'<image href="@HALAL@" x="{790-230*k:.0f}" y="{1080-409*k:.0f}" width="{460*k:.0f}" height="{818*k:.0f}" transform="rotate(4 790 1080)"/>'
          + boite('<div style="background:#fff;border:3px solid #E8A0B4;border-radius:22px;padding:14px 18px"><div style="font:800 12px Nunito;letter-spacing:.14em;color:#9A3D5A">AMIRA</div><div style="font:700 27px/1.18 Fredoka;color:#1F2A24">Want the guide? Comment HALAL.</div><div style="font:600 14px/1.35 Nunito;color:#4E5A53;margin-top:6px">Tu veux le guide ? Commente HALAL.</div><div dir="rtl" style="font:600 16px/1.4 PlexAr;color:#4E5A53">تريد الدليل؟ اكتب HALAL.</div></div>', 70, 260, 1)
          + boite('<span style="display:inline-block;background:#2F6B4F;color:#fff;font:900 19px Nunito;border-radius:999px;padding:10px 22px">Comment HALAL → free Halal Card</span>', 1700, 70, seg(u, .7, 1)))
    def image(s, t):
        if t >= s.tl['carte']: return None, '', None, svg(s.fin(t))
        c = s.cam(t); l = s.L[s.ligne(t)]; qs = sorted(s.ou, key=lambda q: s.pos(q)[2]); zc = min(p[2] for p in s.D['comptoir']) if s.D.get('comptoir') else -1e9
        derr = ''.join(s.perso(q, t, c, l) for q in qs if s.pos(q)[2] < zc); dev = ''.join(s.perso(q, t, c, l) for q in qs if s.pos(q)[2] >= zc); o = dev
        poly = [proj(c, p)[:2] for p in s.D['comptoir']] if s.D.get('comptoir') and all(proj(c, p)[2] > .2 for p in s.D['comptoir']) else None
        k = min(seg(t, s.f_carte + .1, s.f_carte + .35), 1 - seg(t, s.f_carte + 1.75, s.f_carte + 2))
        if k > .01: o += f'<rect width="{W}" height="{H}" opacity="{.35*k:.2f}"/><image href="@CARTE@" x="{540-270*(.8+.2*k):.0f}" y="{600+60*(1-k):.0f}" width="{540*(.8+.2*k):.0f}" height="{960*(.8+.2*k):.0f}" opacity="{k:.2f}"/>'
        o += f'<text x="1040" y="{1840}" text-anchor="end" font-family="Fredoka" font-weight="700" font-size="34" fill="#fff" stroke="#1F2A24" stroke-width="5" paint-order="stroke" opacity=".9">Salam Tokyo</text>'
        return c, svg(derr), poly, svg(o + s.texte(t) + s.titre(t))
def boite(b, y, h, o): return f'<foreignObject x="0" y="0" width="540" height="960" transform="scale(2)" opacity="{o:.2f}"><div xmlns="http://www.w3.org/1999/xhtml" style="position:absolute;left:{0}px;width:540px;top:{y/2 if y > 100 else y}px;padding:0 24px;box-sizing:border-box;text-align:center">{b}</div></foreignObject>'
def svg(o): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs()}</defs>{o}</svg>' if o else ''
async def rendre(ep, tl, out, images, carte):
    from playwright.async_api import async_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=RACINE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.makedirs(out, exist_ok=True); F = Film(ep, tl); err = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-accelerated-2d-canvas', '--disable-gpu-rasterization'])
        g = await b.new_page(viewport=dict(width=W, height=H)); g.on('pageerror', lambda e: (err.append(str(e)), print('ERREUR PAGE', e))); g.on('console', lambda m: print('CONSOLE', m.text[:300]) if m.type == 'error' and '404' not in m.text else None)
        await g.goto(f'http://127.0.0.1:{srv.server_port}/libre/scene.html?lieu={ep["lieu"]}&plat={ep["plat"]}&carte={os.path.relpath(os.path.abspath(carte), RACINE)}'); await g.wait_for_function('window.READY===true', timeout=300000)
        for i in images:
            u = await g.evaluate('a=>window.R(...a)', [i / FPS, *F.image(i / FPS)]); open(f'{out}/f{i:05d}.jpg', 'wb').write(base64.b64decode(u.split(',', 1)[1]))
        await b.close()
if __name__ == '__main__':
    ep = json.load(open(sys.argv[1])); d = sys.argv[2]; tl = json.load(open(f'{d}/chrono.json')); n = int(round(tl['duree'] * FPS)); test = len(sys.argv) > 3 and sys.argv[3] == 'test'
    im = [int(float(x) * FPS) for x in sys.argv[4].split(',')] if test else range(int(sys.argv[3]), min(n, int(sys.argv[4]))) if len(sys.argv) > 4 else range(n)
    asyncio.run(rendre(ep, tl, f'{d}/' + ('test' if test else 'img'), im, d + '/carte.png'))
