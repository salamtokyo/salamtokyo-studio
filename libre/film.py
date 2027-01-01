"""Moteur libre : un film (projets/<id>/film.json) -> images. N'importe quel thème, style, format, langue et durée.
Usage : python libre/film.py apercu <id> | images <id> <debut> <fin>"""
import sys, os, json, math, re, html, asyncio, http.server, threading, functools, base64, glob, hashlib
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI); sys.path.insert(0, ICI)
import numpy as np
from persos import PERSOS; from rigx import generic, amira as rig_amira, pose, ex, mix, lerp, ik, place, EX, CARD
from rig import amira_rig; from plats import PLATS, defs; from senbei import PCARD
import intros, objets
FPS = 30
FORMATS = {'vertical': (1080, 1920), 'portrait': (1080, 1350), 'carre': (1080, 1080), 'horizontal': (1920, 1080)}
STYLES = {'semi3d': 'Semi 3D : personnages dessinés dans un décor 3D (le style de la série)', '3d': '3D : personnages et décor en volume', 'anime': 'Animé : 3D dessinée, contours et grands yeux', 'argile': 'Pâte à modeler image par image', 'manga': 'Manga noir et blanc', 'pixel': 'Pixel art', 'papier': 'Papier découpé', 'aquarelle': 'Aquarelle', 'magazine': 'Magazine : page de revue, personnages découpés, grand titre'}
EN3D = ('3d', 'anime', 'argile', 'aquarelle', 'pixel')
GESTES = ['', 'parle', 'salue', 'pointe', 'montre', 'donne', 'tient', 'mange', 'boit', 'telephone', 'consulte', 'photo', 'pense', 'priere', 'bras_croises', 'victoire', 'facepalm', 'danse', 'saute', 'court', 'marche', 'entre', 'sort', 'pleure', 'rit', 'effraye', 'hausse', 'refuse', 'applaudit', 'salue_bas', 'sent', 'tend', 'porte', 'arrete', 'takbir', 'ruku', 'frissonne']
CADRAGES = ['', 'large', 'moyen', 'gros', 'tres_gros', 'plongee', 'contre_plongee', 'tour', 'zoom']
EFFETS = ['', 'secousse', 'flash', 'souvenir', 'noir']; PARTICULES = ['', 'pluie', 'neige', 'petales', 'confettis', 'coeurs']; MOMENTS = ['', 'jour', 'matin', 'soir', 'nuit', 'gris']
PLACES = ['gauche', 'centre', 'droite', 'comptoir', 'fond1', 'fond2']; JEUX = [k for k in EX if k not in ('reading', 'eating')]
SONS = ['', 'souffle', 'croc', 'ding', 'boum', 'pop', 'rebond', 'pluie', 'pas', 'train', 'telephone']
# attitude du corps par émotion : lean = buste penché vers l'avant (degrés), tete = tête baissée, bas = s'affaisse (px),
# pop = étirement au moment où l'émotion arrive, saut = petit bond de réaction (px)
ATT0 = dict(lean=0, tete=0, bas=0, pop=0, saut=0)
ATT = {'surprised': dict(lean=-7, tete=-7, bas=0, pop=.09, saut=16), 'worried': dict(lean=5, tete=9, bas=5, pop=.04, saut=0),
       'laugh': dict(lean=-4, tete=-6, bas=0, pop=.06, saut=6), 'delight': dict(lean=2, tete=-4, bas=0, pop=.07, saut=10),
       'happy': dict(lean=1, tete=-2, bas=0, pop=.04, saut=4), 'grin': dict(lean=1, tete=-3, bas=0, pop=.05, saut=5),
       'skeptic': dict(lean=-4, tete=-2, bas=0, pop=.03, saut=0), 'stern': dict(lean=3, tete=3, bas=0, pop=.03, saut=0),
       'sniff': dict(lean=7, tete=7, bas=2, pop=.02, saut=0), 'reading': dict(lean=4, tete=8, bas=0, pop=0, saut=0),
       'longing': dict(lean=3, tete=-3, bas=0, pop=.03, saut=0), 'jealous': dict(lean=-2, tete=4, bas=0, pop=.03, saut=0),
       'eating': dict(lean=3, tete=4, bas=0, pop=.03, saut=0), 'smug': dict(lean=-3, tete=-3, bas=0, pop=.03, saut=0)}
def E(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def seg(t, a, b): return E((t - a) / (b - a)) if b > a else float(t >= b)
def rebond(t, a, b): u = max(0., min(1., (t - a) / (b - a))); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2
def nz(t, p, f=1.): return math.sin(t * 1.3 * f + p) * .6 + math.sin(t * 2.9 * f + p * 1.7) * .3
def dossier(i): return os.path.join(RACINE, 'projets', i)
def lit(i): return json.load(open(dossier(i) + '/film.json'))
def decors(i=None):
    """Décors du studio, plus ceux construits pour ce projet."""
    D = {}
    for d in [ICI + '/decors'] + ([dossier(i) + '/decors'] if i else []):
        for f in sorted(glob.glob(d + '/*.json')):
            n = os.path.basename(f)[:-5]
            if os.path.exists(f[:-5] + '.js'): D[n] = {**json.load(open(f)), 'js': os.path.relpath(f[:-5] + '.js', RACINE)}
    return D
def fiche(p, style, i=None):
    """Fiche complète d'un personnage : modèle connu ou apparence libre."""
    m = p.get('modele') or 'humain'
    base = {'yusuf': dict(peau='#B07C54', cheveux='#1E1A17', coupe='court', haut='#3E7D5E', interieur='#FFFFFF', bas='#2B2F3A', sac='#E8A0B4', taille=1.74), 'amira': dict(peau='#DBA27C', hijab='#E8A0B4', haut='#F4E3D7', interieur='#FFFFFF', bas='#3A3A48', femme=True, robe=True, taille=1.62),
            'vendeur': dict(peau='#E9BC98', cheveux='#2A1E18', haut='#F4F1EA', bas='#2E2E34', coupe='court', tablier='#2E4A7A', taille=1.70), 'obaachan': dict(peau='#EBC7A6', cheveux='#B9B4AE', haut='#7B5EA7', bas='#5B5466', coupe='chignon', femme=True, taille=1.56),
            'femme': dict(peau='#F0C9A6', cheveux='#2A1E18', haut='#E9A1A9', bas='#4C5D8C', coupe='bob', taille=1.60), 'homme': dict(peau='#E6B896', cheveux='#1A1A1A', haut='#3A3F4C', bas='#3A3F4C', coupe='court', interieur='#FFFFFF', cravate='#B3392F', lunettes=True, taille=1.72)}.get(m, {})
    f = {**base, **{k: v for k, v in p.items() if v not in (None, '', False) and k not in ('id', 'nom', 'voix', 'description')}, 'modele': m}
    f['taille'] = min(2.3, max(.5, float(f.get('taille') or (.8 if m in ('chat', 'renard') else 1.7))))
    js = f'projets/{i}/persos/{p["id"]}.js'
    if i and os.path.exists(os.path.join(RACINE, js)): f['module'] = js
    return f
COUPES = {'court': 'short', 'pics': 'short', 'cote': 'side', 'bob': 'bob', 'long': 'bob', 'queue': 'pony', 'chignon': 'bun', 'chauve': 'bald'}
def svg2d(f, p):
    """Le même personnage en dessin 2D."""
    if f['modele'] in PERSOS and not f.get('module'): fn, g, h, bc = PERSOS[f['modele']]; return (lambda **t: fn(p, **t) if g == 'g' else fn(p)), g, bc
    if f.get('hijab'):
        import rigx
        def fa(**t):
            o = rigx.amira_rig; rigx.amira_rig = lambda q: amira_rig(q, hijab=f['hijab'], coat=f.get('haut', '#F4E3D7'), pants=f.get('bas', '#3A3A48'), tote=f.get('sac', '#2F6B4F'), inner=f.get('interieur', '#FFFFFF'))
            try: return rig_amira(p)
            finally: rigx.amira_rig = o
        return fa, 'a', None
    def fg(**t):
        s = generic(p, **{**dict(skin=f.get('peau', '#E6B896'), hair=f.get('cheveux', '#1E1A17'), top=f.get('haut', '#5A7DB5'), pants=f.get('bas', '#2B2F3A'), shoe=f.get('chaussures', '#F4F1EA'), hairstyle=COUPES.get(f.get('coupe'), 'short'), inner=f.get('interieur'), tie=f.get('cravate'), glasses=bool(f.get('lunettes')), apron=f.get('tablier')), **t})
        if f.get('barbe'): b = f['barbe'] if isinstance(f['barbe'], str) else f.get('cheveux', '#1E1A17'); s = s.replace('<g id="FACE"></g>', f'<path d="M61 98 Q64 136 100 137 Q136 136 139 98 Q130 108 118 104 Q100 98 82 104 Q70 108 61 98Z" fill="{b}"/><ellipse cx="100" cy="113" rx="15" ry="8" fill="{f.get("peau","#E6B896")}"/><g id="FACE"></g>')
        if f.get('couvre'):
            c = f.get('couvre_couleur', '#F4F1EA'); k = {'kufi': f'<path d="M64 72 Q100 60 136 72 L132 46 Q100 36 68 46Z" fill="{c}"/>', 'casquette': f'<path d="M60 74 Q60 42 100 42 Q140 42 140 74Z" fill="{c}"/><path d="M96 70 H154 Q158 78 148 80 H96Z" fill="{c}"/>', 'bonnet': f'<path d="M58 78 Q58 40 100 38 Q142 40 142 78 Z" fill="{c}"/><rect x="56" y="68" width="88" height="14" rx="7" fill="{c}" stroke="#0002"/>'}.get(f['couvre'], '')
            s = s.replace('<g id="FACE"></g>', '<g id="FACE"></g>' + k)
        return s
    return fg, 'g', f.get('cheveux') if f.get('cheveux', '').upper() > '#777777' else None
MAINS = {'g': ((149, 150), (149, 252), 48, 54, (51, 150)), 'y': ((149, 150), (149, 252), 48, 54, (51, 150)), 'a': ((148, 160), (148, 266), 50, 56, (52, 160))}
def bras2d(g, t):
    """Cible des mains (droite, gauche) en dessin 2D pour chaque geste."""
    s = math.sin
    return {'salue': ((176 + 10 * s(t * 11), 84), None), 'pointe': ((206, 168), None), 'montre': ((166, 150), None), 'donne': ((58, 186), None), 'tient': ((128, 204), None), 'mange': ((108, 120 + 3 * s(t * 10)), None), 'boit': ((108, 118), None), 'telephone': ((141, 100), None), 'consulte': ((126, 214), None), 'photo': ((124, 112), (76, 112)), 'pense': ((116, 132), None), 'sent': ((126, 150), None), 'tend': ((214, 132), None), 'porte': ((122, 176), None), 'arrete': ((30, 150), None), 'takbir': ((150, 96), (50, 96)), 'frissonne': ((66, 196), (134, 196)), 'ruku': ((128, 262), (72, 262)),
            'priere': ((104, 182), (96, 182)), 'bras_croises': ((82, 206), (118, 212)), 'victoire': ((178, 62), (22, 62)), 'facepalm': ((104, 88), None), 'danse': ((178, 150 - 50 * s(t * 6)), (22, 150 + 50 * s(t * 6))), 'pleure': ((114, 104), (86, 104)), 'effraye': ((142, 118), (58, 118)), 'hausse': ((196, 178), (4, 178)), 'applaudit': ((106 + 12 * abs(s(t * 12)), 184), (94 - 12 * abs(s(t * 12)), 184))}.get(g, (None, None))
class Film:
    def __init__(s, film, tl):
        s.f, s.tl, s.P = film, tl, tl['plans']; s.id = film['id']; s.style = film.get('style') or 'semi3d'; s.W, s.H = FORMATS[film.get('format') or 'vertical']; s.D = decors(s.id)
        s.persos = {p['id']: fiche(p, s.style, s.id) for p in film['personnages']}; s.nom = {p['id']: p.get('nom') or p['id'] for p in film['personnages']}; s.large = s.W > s.H; s.intro = film.get('intro') or 'titre'; s.intro_d = intros.duree(film); s.mag = s.style == 'magazine'
        s.en3d = {k for k, f in s.persos.items() if s.style in EN3D or f.get('module') or f['modele'] in ('chat', 'renard', 'robot')}
        s.dess = {k: svg2d(f, f'p{n}z') for n, (k, f) in enumerate(s.persos.items()) if k not in s.en3d}
        s.fen = {}                                   # présence : entrées et sorties
        for i, p in enumerate(s.P):
            if p['geste'] in ('entre', 'sort') and p['qui']: s.fen.setdefault((p['scene'], p['qui']), {})[p['geste']] = p
        s.svg0 = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}"><defs>{defs()}<filter id="colle" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="7" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/><feDropShadow in="b" dx="5" dy="8" stdDeviation="5" flood-opacity=".35" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        s.carte = PCARD if (film.get('carte') or {}).get('type') == 'phrase' else CARD
    def proj(s, c, p):
        pos = np.array(c[:3], float); f = np.array(c[3:6], float) - pos; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); d = np.array(p, float) - pos; z = max(.05, d @ f); t = math.tan(math.radians(20))
        return ((d @ r) / (z * t * s.W / s.H) * .5 + .5) * s.W, (.5 - (d @ u) / (z * t) * .5) * s.H, z
    def scene(s, i): return s.f['scenes'][i]
    def acteurs(s, i): return {a['id']: a for a in s.scene(i)['acteurs'] if a['id'] in s.persos}
    def pos(s, i, q):
        a = s.acteurs(i).get(q); D = s.D[s.scene(i)['lieu']]; P = D['places']; pl = (a or {}).get('place') or 'gauche'
        base = {'gauche': P['yusuf'], 'centre': P['amira'], 'comptoir': P['marchand'], 'fond1': P['client1'], 'fond2': P['client2'], 'droite': [P['amira'][0] + .62, 0, P['amira'][2] + .1]}[pl]
        x, y, z = base
        if s.large and pl != 'comptoir': m = (P['yusuf'][0] + P['amira'][0]) / 2; x = m + (x - m) * 1.45
        return x, y, z
    def lieu_place(s, i, pl, x0=None):
        D = s.D[s.scene(i)['lieu']]; P = D['places']; d = 2.6 if not s.large else 4.2
        if isinstance(pl, list) and len(pl) == 3: return tuple(float(v) for v in pl)
        if isinstance(pl, (int, float)): return (x0[0] + pl, x0[1], x0[2])
        if pl in ('hors_gauche', 'hors_droite'): return (x0[0] + (-1 if pl == 'hors_gauche' else 1) * d * 1.3, x0[1], x0[2])
        base = {'gauche': P['yusuf'], 'centre': P['amira'], 'comptoir': P['marchand'], 'fond1': P['client1'], 'fond2': P['client2'], 'droite': [P['amira'][0] + .62, 0, P['amira'][2] + .1]}.get(pl, x0)
        x, y, z = base
        if s.large and pl != 'comptoir': m = (P['yusuf'][0] + P['amira'][0]) / 2; x = m + (x - m) * 1.45
        return x, y, z
    def mouvs(s, p):
        M = [dict(m) for m in (p.get('mouvements') or []) if m.get('qui') and m.get('aller') is not None]
        if p['geste'] in ('marche', 'court') and p.get('aller') is not None and p['qui']: M.append(dict(qui=p['qui'], aller=p['aller'], allure=p['geste']))
        return M
    def trajet(s, i, q, t):
        """Où est q dans la scène i au temps t, en tenant compte de ses déplacements : (x, y, z, allure, sens)."""
        x, y, z = s.pos(i, q); A = s.acteurs(i).get(q) or {}
        if A.get('depart') is not None: x, y, z = s.lieu_place(i, A['depart'], (x, y, z))
        for p in s.P:
            if p['scene'] != i: continue
            for m in s.mouvs(p):
                if m['qui'] != q: continue
                a = p['pre'] + float(m.get('retard') or 0); b = a + float(m.get('duree') or max(.6, p['fin'] + .25 - a)); c = s.lieu_place(i, m['aller'], (x, y, z))
                if t <= a: return x, y, z, '', 0
                if t < b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u) * .25 + u * .75; return lerp(x, c[0], u), lerp(y, c[1], u), lerp(z, c[2], u), m.get('allure') or 'marche', (1 if c[0] > x else -1)
                x, y, z = c
        return x, y, z, '', 0
    def plan(s, t): return max((k for k, p in enumerate(s.P) if t >= p['pre'] - 1e-6), default=0)
    def cam(s, t, k):
        c = s.cam0(t, k); i = s.P[k]['scene']; m = s.D[s.scene(i)['lieu']].get('mur')
        if t < s.intro_d and not k: c = intros.camera(s.intro, t, c, s, i)
        if m: c[0] = max(-m, min(m, c[0]))             # décor étroit : la caméra reste entre les murs
        return c
    def gros_objet(s):
        o = next((p['objet'] for p in s.P if p['objet'] and p['objet'] != 'carte'), '') or s.D[s.scene(0)['lieu']].get('emoji', '🗼')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 120 120" width="100%" height="100%"><defs>{defs()}</defs>{PLATS[o][1](False)}</svg>' if o in PLATS else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -70 120 120" width="100%" height="100%">{objets.svg(o)}</svg>'
    def cam0(s, t, k):
        p = s.P[k]; i = p['scene']; D = s.D[s.scene(i)['lieu']]; a, b = D['large']; u = min(1.2, (t - p['pre']) / max(.5, p['fin'] - p['pre'])); A = s.acteurs(i); q = p['qui'] if p['qui'] in A else next(iter(A), None); c = p['cadrage']
        if q: x0 = s.trajet(i, q, t)[0]; A = {n: v for n, v in A.items() if abs(s.trajet(i, n, t)[0] - x0) < 2.2}      # ceux qui sont partis ne comptent plus pour le cadre
        rang = k - next(n for n, x in enumerate(s.P) if x['scene'] == i)
        if not c:
            ouv, cyc, _ = intros.CAMERAS.get(s.f.get('camera') or 'classique', intros.CAMERAS['classique'])
            c = ouv if rang == 0 else 'large' if not p['texte'] or not p['qui'] or p['geste'] in ('entre', 'sort', 'danse', 'saute', 'court', 'marche') else cyc[(rang - 1) % len(cyc)] if ouv != 'large' else ('gros' if (rang % 3) else 'moyen')
        if not q: return [lerp(x, y, u) for x, y in zip(a, b)]
        x, y, z = s.trajet(i, q, t)[:3]
        if z < -1 and c in ('moyen', 'zoom', 'plongee', 'contre_plongee', 'tour') and any(s.trajet(i, n, t)[:3][2] > -1 for n in A): c = 'gros'      # celui qui parle est derrière : on va à lui, sans les autres dans le champ
        h = s.persos[q]['taille'] * .84; bas = 0 if s.large else .1; o = [n for n in A if s.trajet(i, n, t)[:3][2] > z - .8]; H1 = max(s.persos[n]['taille'] for n in o); petit = H1 < 1.15; e1 = max(.5, min(1, s.persos[q]['taille'] / 1.5))
        if petit:                                    # animaux, objets, enfants : la caméra descend et s'approche
            X1 = [s.trajet(i, n, t)[:3][0] for n in o]; mx = sum(X1) / len(X1); bas *= e1; d1 = max((3.7 if not s.large else 3.1) * max(.42, H1 / 1.6), min(3.7, (max(X1) - min(X1) + .75) / (2 * math.tan(math.radians(20)) * s.W / s.H))); y1 = H1 * .84 + (.05 if not s.large else -.3 * d1 / 3.1) * 1.
            if c in ('moyen', 'large'): d1 *= 1 if c == 'moyen' else 1.35 - .1 * u; return [lerp(mx, a[0], .2) + .06 * u, y1 + .22, z + d1, mx, y1, z]
        if c in ('gros', 'tres_gros', 'zoom'): d = {'gros': 2.75, 'tres_gros': 1.75, 'zoom': 3.4}[c] * e1 - (.2 * u if c != 'zoom' else 1.5 * E(u)); return [lerp(x, a[0], .18), h + bas, z + d, x, h + bas + (.03 if not s.large else -.2), z]
        if c == 'moyen': o = [s.trajet(i, n, t)[:3] for n in A if s.trajet(i, n, t)[:3][2] > z - .8]; mx = sum(n[0] for n in o) / len(o); return [lerp(mx, a[0], .3) + .1 * u, 1.45, z + (3.7 if not s.large else 3.1), mx, 1.42 if not s.large else 1.08, z]
        if c == 'plongee': return [a[0], 3.1, a[2] - .6 * u, a[3], .75 if not s.large else .55, a[5] + .6]
        if c == 'contre_plongee': return [lerp(x, a[0], .3), .35, z + 2.9 - .2 * u, x, h * .98, z]
        if c == 'tour': an = -.42 + .84 * E(min(1, u)); d = a[2] - z; return [x + math.sin(an) * d * .92, 1.6, z + math.cos(an) * d * .92, x, a[4], z - .3]
        o = [lerp(x_, y_, u) for x_, y_ in zip(a, b)]
        if s.large: o[2] -= .7; o[4] -= .22      # en horizontal, on se rapproche et on laisse la place aux sous-titres
        return o
    def jeu_de(s, q, k):
        p = s.P[k]; a = s.acteurs(p['scene']).get(q)
        if a is None: return None
        au = p.get('autres'); au = au.get(q, au.get('*')) if isinstance(au, dict) else au
        if p['qui'] == q and p.get('geste') == 'sent': return 'sniff'
        if p['qui'] == q and p.get('geste') == 'rit': return 'laugh'
        return p['jeu'] if p['qui'] == q and p['jeu'] in EX else (au if p['qui'] != q and au in EX else a.get('jeu') if a.get('jeu') in EX else 'friendly')
    def bouche(s, q, t): m = s.tl['bouches'].get(q); n = int(t * FPS); return m[n] if m and 0 <= n < len(m) else 0.
    def acteur(s, q, t, k, c):
        if s.P[k].get('cache'): return ''      # 31/12 : plan sans les personnages (ce qu'ils voient)
        p = s.P[k]; i = p['scene']; a = s.acteurs(i)[q]; f = s.persos[q]; x, y, z, allure, sens = s.trajet(i, q, t); moi = p['qui'] == q; parle = moi and p['texte'] and p['deb'] - .05 <= t <= p['fin'] + .08; g = p['geste'] if (moi or p.get('tous')) else ''; marche = bool(allure)
        w = s.fen.get((i, q), {}); cote = -1 if x < (s.pos(i, 'x')[0] + .35) else 1
        if 'entre' in w:
            v = seg(t, w['entre']['pre'], w['entre']['pre'] + 1.2); x += (1 - v) * cote * (2.6 if not s.large else 4.2); marche = v < .97 and t > w['entre']['pre']
            if t < w['entre']['pre']: return None
        if 'sort' in w and t > w['sort']['fin'] - .9:
            v = seg(t, w['sort']['fin'] - .9, w['sort']['fin'] + .5); x += v * cote * (2.6 if not s.large else 4.2); marche = True
            if v >= .99: return None
        X, Y, dist = s.proj(c, (x, y, z))
        if dist < 1.35 and not moi or not -.35 * s.W < X < 1.35 * s.W: return None
        au = p.get('autres'); au = au.get(q, au.get('*')) if isinstance(au, dict) else au     # « autres » : une expression pour tous, ou une par personnage
        jeu = p['jeu'] if moi and p['jeu'] in EX else (au if not moi and au in EX else a.get('jeu') if a.get('jeu') in EX else 'friendly')
        e = ex(jeu); ph = sum(map(ord, q)) * .13; m = s.bouche(q, t) if parle else 0
        nb = math.floor((t + ph) / 2.7); dec = ((nb * 7919 + int(ph * 100)) % 97) / 97 * 2.0; u_ = (t + ph) - nb * 2.7 - dec      # clignements à intervalles irréguliers, parfois doubles
        r_ = t - p['pre']; chg = k > 0 and s.P[k - 1]['scene'] == i and s.jeu_de(q, k - 1) != s.jeu_de(q, k)
        if (0 <= u_ < .11 or (nb % 3 == 0 and .22 <= u_ < .32) or (chg and 0 <= r_ < .1)) and e['wide'] < .5: e['open'] *= .05
        if g in ('rit',): e = mix(e, ex('laugh'), .9)
        if g == 'pleure': e = mix(e, ex('worried'), 1); e['happy'] = 1
        cible = p['vers'] if moi and p.get('vers') in s.acteurs(i) else p['qui']; sx = s.trajet(i, cible, t)[0] if cible in s.acteurs(i) and cible != q else 0
        e['lookx'] = max(-1, min(1, (sx - x) * 1.8)) if cible != q else 0
        e['mouth'] = max(.02, m * .9) if parle else e['mouth'] if g in ('rit',) else 0
        obj = p['objet'] if moi and p['objet'] else ''; tenu = False
        if not obj:                                   # objet gardé en main depuis un plan précédent de la scène
            for n in range(k, -1, -1):
                o = s.P[n]
                if o['scene'] != i: break
                if o['geste'] == 'donne' and o.get('vers') == q and o['objet'] and (n < k or t > o['fin'] - .3): obj, tenu = o['objet'], True; break
                if o['qui'] == q and n < k:
                    if o['geste'] in ('tient', 'mange', 'boit', 'porte') and o['objet']: obj, tenu = o['objet'], True
                    if o['geste']: break
        elif g not in ('montre', 'donne', 'mange', 'boit', 'tient', 'telephone', 'consulte', 'photo', 'sent', 'tend', 'porte'): tenu = True
        deb = p['pre']; fin = p['fin'] + .25
        if moi and g and k > 0 and s.P[k - 1]['qui'] == q and s.P[k - 1]['geste'] == g and s.P[k - 1]['scene'] == i: deb -= 5      # même geste qu'au plan d'avant : le bras ne redescend pas
        if moi and g and k + 1 < len(s.P) and s.P[k + 1]['qui'] == q and s.P[k + 1]['geste'] == g and s.P[k + 1]['scene'] == i: fin += 5
        if q in s.en3d:
            ty = max(-.6, min(.6, (sx - x) * .5)) if cible != q else 0; ry = (.18 if x < 0 else -.18) + ty * .5
            if marche: ry = -cote * 1.1 * (1 if 'entre' in w and t < w['entre']['fin'] + 1.2 and not ('sort' in w and t > w['sort']['fin'] - .9) else -1)
            tt = math.floor(t * 12) / 12 if s.style == 'argile' else t
            return dict(id=q, etat=dict(x=x, y=y, z=z, ry=ry, ty=ty * .7, t=tt, ph=ph, geste=g if g not in ('entre', 'sort') else '', u=t - deb, v=fin - t, parle=bool(parle), bouche=m, e=e, objet=obj, tenu=tenu, marche=marche, assis=bool(a.get('assis')), chaussettes=bool(s.D[s.scene(i)['lieu']].get('sans_chaussures'))))
        fn, kind, bc = s.dess[q]; S = (Y - s.proj(c, (x, y + f['taille'], z))[1]) / 352; sh, mn, l1, l2, shL = MAINS[kind]; tour = (.3 if sx > x else -.3) if cible != q and cible in s.acteurs(i) else (.3 if x < .5 else -.3)      # 31/12 : on se tourne vers la personne à qui on parle / qu'on écoute
        if allure: tour = .38 * sens
        repos = (152 + 2 * nz(t, ph), mn[1]); L = lambda A, B, v: (lerp(A[0], B[0], v), lerp(A[1], B[1], v)); v = E(min((t - deb) * (1.5 if g == 'consulte' else 3.5), (fin - t) * 3.5)); cd, cg = bras2d(g, t); R = repos; aL = (8 + 3 * nz(t, ph + 2), 10); devant = bool(obj); gd = False
        if parle and g in ('', 'parle'): R = L(repos, (168 + 8 * math.sin(t * 5 + ph), 186 + 12 * math.sin(t * 6.3 + ph)), v); aL = ik(shL, L((49, mn[1]), (80 + 7 * math.sin(t * 5.6), 214 + 9 * math.sin(t * 6.1 + ph)), v), l1, l2, True); devant = gd = True
        if cd: R = L(repos, cd, v); devant = True
        if cg: aL = ik(shL, L((49, mn[1]), cg, v), l1, l2, True); aL = tuple(aL); gd = True
        if tenu and not cd: R = (128, 204 + 3 * nz(t, ph)); devant = True
        if g == 'consulte' and v > .6: e['looky'] = .7; e['lookx'] = .15
        if g == 'sent' and v > .4: e = mix(e, ex('sniff'), .9); e['mouth'] = 0
        if g in ('mange', 'boit') and v > .5: e = mix(e, ex('eating'), .8 if not parle else .2); e['mouth'] = max(m * .9, .12 + .15 * abs(math.sin(t * 10)))
        aR = ik(sh, R, l1, l2); jb = (0, 0)
        if marche or g in ('court', 'marche'):        # marche et course : les jambes et les bras bougent
            vite = allure == 'court' or g == 'court'; w = t * (13 if vite else 8.5) + ph; A = 34 if vite else 20; jb = (A * math.sin(w), -A * math.sin(w))
            if not cd and not (tenu and obj): aR = (aR[0] + A * .8 * math.sin(w), aR[1] - (40 if vite else 10))
            if not cg: aL = (aL[0] - A * .8 * math.sin(w), aL[1] + (40 if vite else 10))
        tot = aR[0] + aR[1]; tn = s.tenu2d(obj, tot, mn) if obj and (tenu or g in ('montre', 'donne', 'mange', 'boit', 'tient', 'telephone', 'consulte', 'photo', 'sent', 'tend', 'porte')) else ''
        kw = {}; D = s.D[s.scene(i)['lieu']]
        if a.get('place') == 'comptoir' and D.get('tenue') and kind == 'g' and f['modele'] in ('vendeur', 'obaachan'): kw = dict(apron=D['tenue'].get('tablier'), apron_txt=D['tenue'].get('texte', ''), headband=D['tenue'].get('bandeau'))
        pen = 0; saut = 0
        if g == 'danse': pen = 9 * math.sin(t * 6); saut = abs(math.sin(t * 6)) * 10
        if g == 'saute': saut = abs(math.sin((t - deb) * 7)) * 48
        if g in ('court', 'marche') or marche: vite = allure == 'court' or g == 'court'; w = t * (13 if vite else 8.5) + ph; saut = abs(math.cos(w)) * (16 if vite else 7); pen = (9 if vite else 3) * (sens or 0) + 2 * math.sin(w)
        if g == 'ruku': pen = 58 * v * (1 if tour > 0 else -1)      # 31/12 : inclinaison de la prière (dos à l'horizontale)
        if g == 'salue_bas': pen = 16 * v * (1 if tour > 0 else -1)      # 31/12 : on s'incline VERS l'autre (avant : toujours vers la droite, donc parfois en arrière et hors cadre)
        pid = f'p{list(s.persos).index(q)}z'
        hd = 2 * nz(t, ph) + 3 * m * math.sin(t * 8) + (14 * math.sin(t * 9) * v if g == 'refuse' else 0); upv = 1.2 * nz(t, ph, .6) + pen; sq = 0; dX = 0
        # ---- VIE (30/12) : attitude du corps selon l'émotion, réaction à ressort, écoute active, respiration, poids qui bascule
        fw = 1 if tour > 0 else -1; j1 = s.jeu_de(q, k) or jeu; j0 = s.jeu_de(q, k - 1) if k > 0 and s.P[k - 1]['scene'] == i else j1; j0 = j0 or j1
        A1, A0 = ATT.get(j1, ATT0), ATT.get(j0, ATT0)
        if j0 != j1 and r_ >= 0: spg = 1 - math.exp(-r_ * 6) * math.cos(r_ * 11); pop = math.exp(-r_ * 5.5) * math.sin(r_ * 16)
        else: spg, pop = 1, 0
        lean = lerp(A0['lean'], A1['lean'], spg); tete = lerp(A0['tete'], A1['tete'], spg); bas = lerp(A0['bas'], A1['bas'], spg)
        if parle: lean += 2.5; tete += 4 * m          # on se penche vers celui à qui on parle, la tête accompagne les syllabes
        elif any(o_['qui'] != q and o_['texte'] and o_['deb'] <= t <= o_['fin'] for o_ in [p]) and j1 in ('friendly', 'neutral', 'happy', 'talk'):
            tete += 3 * max(0, math.sin(t * 2.3 + ph)) ** 4      # celui qui écoute hoche la tête de temps en temps
        if j1 == 'laugh': tete -= 3 * abs(math.sin(t * 9)); sq += .02 * abs(math.sin(t * 9))
        if not (marche or g in ('court', 'marche', 'danse', 'saute')):
            upv += 1.6 * math.sin(t * .7 + ph); dX = 2.2 * math.sin(t * .7 + ph + .6)      # le poids passe d'une jambe à l'autre
        if g == 'salue_bas': dX -= fw * 34 * v
        if g == 'ruku': dX -= fw * 70 * v
        if g == 'frissonne': dX += 1.6 * math.sin(t * 47) * v; hd += 1.5 * math.sin(t * 39) * v      # 1/01 : il grelotte (bras croisés, petits tremblements)      # en s'inclinant, on recule les hanches (vrai salut japonais) : la tête reste dans le cadre
        upv += fw * max(-3.5, min(3.5, lean * .5)); hd += fw * (tete + lean * .5); sq += A1['pop'] * pop; saut += A1['saut'] * max(0, pop) + bas * -1
        if g == 'sent' and v > .4:                   # 31/12 : « sniff sniff » — deux petits coups de nez, une pause, et on recommence
            ps = (t - deb) % 1.15; pul = abs(math.sin(ps / .5 * math.pi * 2)) ** 2 if ps < .5 else 0
            hd += fw * 5 * pul; upv += fw * 1.5 * pul; sq += .018 * pul; e['open'] = min(e['open'], .12 + .1 * (1 - pul))
        else: pul = 0
        souf = (.012 + .01 * (j1 in ('worried', 'surprised'))) * math.sin(t * (2.1 + 1.2 * (j1 in ('worried', 'surprised'))) + ph)
        o = pose(fn(**kw), pid, kind, e, armR=aR, armL=aL, holdR=tn, browc=bc, armR_front=devant, armL_front=gd, head=hd, up=upv, turn=tour, legs=jb, souffle=souf)
        if g == 'sent' and v > .4 and pul > .15:       # petit « sniff! » dessiné près du nez à chaque coup
            fwx = 1 if tour > 0 else -1; o += f'<text x="{100 + fwx * 72}" y="{84 - 8 * pul:.0f}" text-anchor="middle" transform="rotate({-12 * fwx} {100 + fwx * 72} 84)" font-family="Fredoka, sans-serif" font-weight="700" font-size="{17 + 5 * pul:.0f}" fill="#FFFFFF" stroke="#2A1E18" stroke-width="4" paint-order="stroke" opacity="{min(1, pul * 1.6):.2f}">sniff!</text>' + ''.join(f'<path d="M{100 + fwx * (44 + 9 * n)} {104 + 7 * n} l{-fwx * 10 * pul:.1f} {-2 + 2 * n}" stroke="#2A1E18" stroke-width="3" stroke-linecap="round" opacity="{pul:.2f}"/>' for n in range(2))
        if g in ('takbir', 'priere', 'ruku'):          # 31/12 : tapis de prière sous les pieds — on reconnaît la prière d'un coup d'œil
            o = ('<g><path d="M14 396 L186 396 L170 368 L30 368 Z" fill="#2F6B4F" stroke="#1E4434" stroke-width="3"/>'
                 '<path d="M30 390 L170 390 L158 374 L42 374 Z" fill="none" stroke="#E8C66A" stroke-width="2.5"/>'
                 '<path d="M88 372 Q100 362 112 372" fill="none" stroke="#E8C66A" stroke-width="2.5"/></g>') + o
        if g == 'mange' and obj == 'hashi' and v > .4:   # 31/12 : on aspire les nouilles — « ズルズル » à côté de la bouche (compris sans le son)
            fwx = 1 if tour > 0 else -1; bz = abs(math.sin(t * 7)); o += f'<text x="{100 + fwx * 70}" y="{112 - 6 * bz:.0f}" text-anchor="middle" transform="rotate({-10 * fwx} {100 + fwx * 70} 112)" font-family="Noto Sans CJK JP, sans-serif" font-weight="900" font-size="{20 + 4 * bz:.0f}" fill="#FFFFFF" stroke="#2A1E18" stroke-width="4" paint-order="stroke">ズルズル</text>'
        if g == 'sent' and v > .4:                     # filets d'odeur qui montent du verre jusqu'au nez
            ph2 = (t * 1.6) % 1; o = o.replace('</svg>', ''.join(f'<path d="M{R[0] - 4 + k*6:.0f} {R[1] - 44 - ph2*6:.0f} q-6 -6 0 -12 t-2 -12" fill="none" stroke="#E0A93A" stroke-width="3" stroke-linecap="round" opacity="{.9 - ph2*.5:.2f}"/>' for k in range(3)) + '</svg>', 1) if '</svg>' in o else o + ''.join(f'<path d="M{R[0] - 4 + k*6:.0f} {R[1] - 44 - ph2*6:.0f} q-6 -6 0 -12 t-2 -12" fill="none" stroke="#E0A93A" stroke-width="3" stroke-linecap="round" opacity="{.9 - ph2*.5:.2f}"/>' for k in range(3))
        if D.get('sans_chaussures'): o = re.sub(r'<rect x="(58|98|59|97|60|96)" y="36\d" width="4\d"([^>]*?)fill="#[0-9A-Fa-f]{6}"', lambda m: f'<rect x="{67 if int(m[1]) < 80 else 101}" y="362" width="32"{m[2]}fill="#DDD6C8"', o)
        o = place(o, X + dX * S, Y - saut * S - 3 * abs(math.sin(t * 7)) * m * S, S, turn=tour, sq=sq); return dict(svg=f'<g filter="url(#colle)">{o}</g>' if s.style in ('papier', 'magazine') else o)
    def tenu2d(s, obj, tot, mn):
        o = s.carte if obj == 'carte' else f'<g transform="translate(0 -6) scale(.72)">{PLATS[obj][1](False)}</g>' if obj in PLATS else objets.svg(obj)
        return f'<g transform="translate({mn[0]} {mn[1]}) rotate({-tot:.1f})">{o}</g>'
    # ------------------------------------------------ textes
    def boite(s, b, haut, o=1., bas=None):
        w = s.W / 2; h = s.H / 2; mx = min(540, w); pos = f'bottom:{bas}px' if bas is not None else f'top:{haut}px'
        return f'<foreignObject x="0" y="0" width="{w}" height="{h}" transform="scale(2)" opacity="{o:.2f}"><div xmlns="http://www.w3.org/1999/xhtml" style="position:absolute;left:{(w-(mx if not s.large else 700))/2}px;width:{mx if not s.large else 700}px;{pos};padding:0 24px;box-sizing:border-box;text-align:center">{b}</div></foreignObject>'
    def sous_titres(s, t):
        m = s.f.get('style_texte') or 'boite'; L = s.f.get('sous_titres')
        if s.intro_d and t < s.intro_d - .3 and s.intro not in ('titre', 'zoom_eclair', 'plongeon', 'travelling'): return ''      # l'intro occupe tout l'écran
        if m == 'aucun' or not L: return ''
        T = [p for p in s.P if p['texte']]
        for n, p in enumerate(T):
            z = min(p['fin'] + .5, T[n + 1]['deb'] - .04 if n + 1 < len(T) else p['fin'] + .5)
            if not p['deb'] - .1 <= t < z: continue
            o = min(1, (t - p['deb'] + .1) / .1); tr = {**{k: v for k, v in (p.get('trad') or {}).items() if v}, p['langue']: p['texte']}; tr = {k: re.sub(r'\s+([?!:;»])', '\u00a0\\1', v) for k, v in tr.items()}; e = html.escape; l = [k for k in L if tr.get(k)] or [p['langue']]
            pr = l[0]; nom = '' if not p['qui'] else e(s.nom.get(p['qui'], '').upper()); police = lambda k: "'Noto Sans CJK JP'" if k in ('ja', 'zh', 'ko') else 'PlexAr' if k == 'ar' else 'Nunito'; sens = lambda k: ' dir="rtl"' if k == 'ar' else ''
            if m == 'mots':                           # gros mots qui s'allument, façon TikTok
                txt = tr[pr]; cjk = pr in ('ja', 'zh'); M = [txt[i:i + 1] for i in range(len(txt))] if cjk else re.sub(r'\s+([?!:;»])', '\u00a0\\1', txt).split(' '); pas = 9 if cjk else 4; G = [M[i:i + pas] for i in range(0, len(M), pas)]; tot = sum(map(len, M)) or 1; u = (t - p['deb']) / max(.1, p['fin'] - p['deb']) * tot; c = 0
                for g in G:
                    n_ = sum(map(len, g))
                    if u < c + n_ or g is G[-1]:
                        d = c; b = ''
                        for w in g: on = d <= u < d + len(w) or (w is g[-1] and u >= c + n_); b += f'<span style="color:{"#FFD84D" if on else "#fff"}">{e(w)}</span>' + ('' if cjk else ' '); d += len(w)
                        b = f'<div{sens(pr)} style="font:900 {44 if not cjk else 38}px/1.1 {"Fredoka" if pr not in ("ja","zh","ko","ar") else police(pr)};text-shadow:0 0 6px #000,0 3px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 -3px 0 #000">{b}</div>'
                        if len(l) > 1: b += ''.join(f'<div{sens(k)} style="font:800 17px/1.3 {police(k)};color:#fff;text-shadow:0 0 5px #000,0 0 5px #000;margin-top:8px">{e(tr[k])}</div>' for k in l[1:])
                        return s.boite(b, 0, o, bas=(s.H / 2) * (.07 if s.large else .2))
                    c += n_
            if s.mag:
                n0 = len(tr[pr]); f1 = 25 if n0 < 80 else 21 if n0 < 130 else 18
                b = f'<div style="background:#FBF7EE;border-left:9px solid {s.accent};padding:12px 16px 13px;text-align:left;box-shadow:0 6px 18px #0005">' + (f'<div style="font:900 12px Nunito;letter-spacing:.2em;color:{s.accent}">{nom}</div>' if nom else '') + ''.join(f'<div{sens(k)} style="font:{900 if k == pr and k not in ("ja", "ar") else 700} {f1 if k == pr else 15}px/1.22 {"Playfair" if k == pr and k not in ("ja", "ar", "zh", "ko") else police(k)};color:{"#17181A" if k == pr else "#55585E"};margin-top:4px">{e(tr[k])}</div>' for k in l) + (f'<div style="font:700 17px/1.3 {police("ja")};color:#55585E;margin-top:5px">{e(p["texte"])}</div>' if p['langue'] == 'ja' and 'ja' not in l and s.f.get('original') is not False else '') + '</div>'
                return s.boite(b, 0, o, bas=s.H / 2 * (.075 if not s.large else .05))
            clair = p['langue'] in ('ja',) and pr != 'ja'; t0 = len(tr[pr]); f0 = 27 if t0 < 80 else 23 if t0 < 130 else 19; z2 = 15
            if s.large: f0, z2 = (19 if t0 < 90 else 17), 12
            if clair: b = f'<div style="background:#fff;border:3px solid #9A3D5A;border-radius:20px;padding:10px 14px 12px">' + (f'<div style="font:900 11px Nunito;letter-spacing:.14em;color:#9A3D5A">{nom}</div>' if nom else '') + ''.join(f'<div{sens(k)} style="font:800 {f0-2 if k==pr else z2}px/1.25 {police(k)};color:{"#1F2A24" if k==pr else "#4E5A53"};margin-top:3px">{e(tr[k])}</div>' for k in l) + (f'<div style="font:700 {17 if not s.large else 13}px/1.3 {police("ja")};color:#4E5A53;margin-top:4px">{e(p["texte"])}</div>' if 'ja' not in l and s.f.get('original') is not False else '') + '</div>'
            else: b = f'<div style="background:rgba(16,22,19,.88);border-radius:18px;padding:11px 16px">' + (f'<div style="font:800 12px Nunito;letter-spacing:.12em;margin-bottom:4px;color:{"#9FD8B8" if list(s.persos).index(p["qui"])%2==0 else "#F4B6C8"}">{nom}</div>' if nom and p['qui'] in s.persos else '') + ''.join(f'<div{sens(k)} style="font:{800 if k==pr else 600} {f0 if k==pr else z2 if k!="ar" else z2+1}px/1.25 {police(k)};color:{"#fff" if k==pr else "#E8E8E8"};margin-top:{0 if k==pr else 5}px">{e(tr[k])}</div>' for k in l) + '</div>'
            return s.boite(b, 60 if s.H > 1500 else 22, o) if not s.large else s.boite(b, 0, o, bas=16)
        return ''
    def titres(s, t, k):
        o = ''; g = (s.f.get('accroche') or '').split('|'); a = 1 - seg(t, 1.5, 1.8); e = html.escape
        if g[0] and a > 0 and s.intro == 'titre' and not s.mag:
            n = min(60, int(620 / max(1, len(g[0])) * 1.35)); j = f'<div style="font:800 22px Nunito;color:#fff">Day {s.f["jour"]} in Tokyo…</div>' if s.f.get('jour') else ''
            o += s.boite(f'<div style="display:inline-block;background:rgba(20,28,24,.72);border-radius:26px;padding:16px 28px 20px;max-width:500px">{j}<div style="font:700 {n}px/1.04 Fredoka;color:#F2C94C;margin:4px 0">{e(g[0])}</div>' + (f'<div style="font:800 23px Nunito;color:#fff">{e(g[1])}</div>' if len(g) > 1 and g[1] else '') + '</div>', s.H / 2 * .645 if not s.large else 24, a)
        p = s.P[k]
        if p.get('ecran'):
            v = rebond(t, p['pre'], p['pre'] + .35) * (1 - seg(t, p['fin'] + .1, p['fin'] + .3)); x = e(p['ecran']); n = 64 if len(x) < 14 else 46 if len(x) < 30 else 34
            if v > .02: o += s.boite(f'<div style="transform:scale({max(.01, v):.2f}) rotate(-2deg);font:700 {n}px/1.08 Fredoka,\'Noto Sans CJK JP\',PlexAr;color:#FFD84D;text-shadow:0 0 8px #0008,0 4px 0 #1F2A24,3px 0 0 #1F2A24,-3px 0 0 #1F2A24,0 -3px 0 #1F2A24">{x}</div>', s.H / 2 * .68 if p.get('ecran_pos') == 'bas' else s.H / 2 * (.5 if not s.large else .3), min(1, v))      # 1/01 : ecran_pos « bas » = sous les visages
        return o
    def image(s, t):
        k = s.plan(t)
        if t >= s.tl['carte']: return s.fin(t)
        p = s.P[k]; i = p['scene']; sc = s.scene(i); D = s.D[sc['lieu']]; c = s.cam(t, k); A = sorted(s.acteurs(i), key=lambda q: s.pos(i, q)[2]); co = D.get('comptoir'); zc = min(v[2] for v in co) if co else -1e9
        q = dict(lieu=sc['lieu'], cam=c, svg0=s.svg0, scene=i, plan=k, u=t - p['pre'], moment=sc.get('moment'), interieur=bool(D.get('interieur')), particules=[sc['particules']] if sc.get('particules') else [])
        q['derriere'] = [a for n in A if s.pos(i, n)[2] < zc and (a := s.acteur(n, t, k, c))]; q['devant'] = [a for n in A if s.pos(i, n)[2] >= zc and (a := s.acteur(n, t, k, c))]
        q['poly'] = [s.proj(c, v)[:2] for v in co] if co and all(s.proj(c, v)[2] > .2 for v in co) else None
        if s.mag: q['entre'] = s.svg0 + s.manchette(t, k) + '</svg>'; q['accent'] = s.accent
        if s.intro_d and t < s.intro_d and (z := intros.cadre(s.intro, t, s)): q['cadre'] = z
        ef = p.get('effet'); u = t - p['pre']
        if ef == 'secousse': q['secousse'] = 26 * max(0, 1 - u / .7)
        if ef == 'flash': q['flash'] = max(0, 1 - u / .35)
        if ef == 'souvenir': q['souvenir'] = 1
        debut = min((x['pre'] for x in s.P if x['scene'] == i)); q['noir'] = max(0, 1 - (t - debut) / .25) * .9 if i else 0
        if ef == 'noir': q['noir'] = 1
        o = ''
        if p['objet'] == 'carte' and p['geste'] in ('montre', 'donne', 'tend'):
            z = min(seg(t, p['fin'] + .1, p['fin'] + .35), 1 - seg(t, p['fin'] + 1.75, p['fin'] + 2)); hc = s.H * .5; wc = hc * .5625
            if z > .01: o += f'<rect width="{s.W}" height="{s.H}" opacity="{.35*z:.2f}"/><image href="@CARTE@" x="{(s.W-wc*(.8+.2*z))/2:.0f}" y="{s.H*.31+60*(1-z):.0f}" width="{wc*(.8+.2*z):.0f}" height="{hc*(.8+.2*z):.0f}" opacity="{z:.2f}"/>'
        if s.f.get('signature', True) and not s.mag: o += f'<text x="{s.W-40}" y="{s.H-(80 if not s.large else 28)}" text-anchor="end" font-family="Fredoka" font-weight="700" font-size="34" fill="#fff" stroke="#1F2A24" stroke-width="5" paint-order="stroke" opacity=".9">Salam Tokyo</text>'
        q['dessus'] = s.svg0 + o + (s.pied(t, k) if s.mag else '') + s.sous_titres(t) + s.titres(t, k) + (intros.calque(s.intro, t, s) if s.intro_d and t < s.intro_d else '') + '</svg>'; return q
    @property
    def accent(s): return s.D[s.scene(0)['lieu']].get('accent') or ['#D8402F', '#1F6F5C', '#2B4C9B', '#B4552D', '#8C2F5B'][sum(map(ord, s.scene(0)['lieu'])) % 5]
    def manchette(s, t, k):
        """Design magazine : grand titre de revue, placé derrière les personnages."""
        W, H = s.W / 2, s.H / 2; e = html.escape; ouv = k == 0 or t < 2.2; D = s.D[s.scene(s.P[k]['scene'])['lieu']]; g = (s.f.get('accroche') or '').split('|')
        if s.large: b = f'<div style="position:absolute;left:34px;right:34px;top:20px;display:flex;font:900 34px Playfair;color:#fff;text-shadow:0 2px 10px #0007">Salam Tokyo<span style="margin-left:auto;font:800 15px/40px Nunito;letter-spacing:.14em">{e(D.get("nom_en") or D["nom"]).upper()}</span></div>'
        else:
            b = f'<div style="position:absolute;left:0;right:0;top:{H*.045:.0f}px;text-align:center;font:900 {W*.262:.0f}px/.86 Playfair;letter-spacing:-.045em;color:#fff;text-shadow:0 3px 18px #0006">SALAM<br/><span style="letter-spacing:-.03em">TOKYO</span></div>'
            b += f'<div style="position:absolute;left:30px;right:30px;top:{H*.318:.0f}px;display:flex;border-top:2px solid #fff;padding-top:6px;font:800 14px Nunito;letter-spacing:.13em;color:#fff;text-shadow:0 1px 5px #0008"><span>{("DAY " + str(s.f["jour"])) if s.f.get("jour") else "TOKYO GUIDE"}</span><span style="margin-left:auto">{e(D.get("nom_en") or D["nom"]).upper()}</span></div>'
        return f'<foreignObject x="0" y="0" width="{W}" height="{H}" transform="scale(2)"><div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:{W}px;height:{H}px">{b}</div></foreignObject>'
    def pied(s, t, k):
        """Design magazine : cadre de page, et titres de couverture au début."""
        W, H = s.W, s.H; e = html.escape; m = 26; o = f'<path d="M0 0H{W}V{H}H0Z M{m} {m}V{H-m}H{W-m}V{m}Z" fill="#FBF7EE"/>'; g = (s.f.get('accroche') or '').split('|'); a = 1 - seg(t, 2.1, 2.4)
        if g[0] and a > 0 and s.intro == 'titre' and not s.large: n = intros.mots(g[0], W / 2 - 110); o += s.boite(f'<div style="text-align:left"><div style="display:inline-block;background:{s.accent};color:#fff;font:900 13px Nunito;letter-spacing:.16em;padding:5px 11px">{("DAY " + str(s.f["jour"]) + " IN TOKYO") if s.f.get("jour") else "TOKYO"}</div><div style="font:900 {min(72, n * .95):.0f}px/.98 Playfair,\'Noto Sans CJK JP\';color:#fff;text-shadow:0 3px 16px #000b;margin-top:8px">{e(g[0])}</div>' + (f'<div style="font:800 22px Nunito;color:#fff;text-shadow:0 2px 8px #000b;margin-top:6px">{e(g[1])}</div>' if len(g) > 1 and g[1] else '') + '</div>', H / 2 * .7, a)
        return o
    def fin(s, t):
        u = t - s.tl['carte']; f = s.f.get('fin')
        if f != 'halal': return dict(fond='#1F2A24', dessus=s.svg0 + s.boite(f'<div style="font:700 44px/1.15 Fredoka,\'Noto Sans CJK JP\',PlexAr;color:#FBF6EE">{html.escape(f or "")}</div>', s.H / 2 * .42, seg(u, 0, .3)) + '</svg>')
        import rendu
        x = rendu.Film.__new__(rendu.Film); x.tl = s.tl; o = x.fin(t); k = s.H / 1920
        return dict(fond='#FBF6EE', dessus=s.svg0 + f'<g transform="translate({(s.W-1080*k)/2:.0f} 0) scale({k:.4f})">{o}</g></svg>')
    def page(s, d):
        """Tout ce que la page doit charger."""
        objs = {o for p in s.P for o in [p['objet']] if o}; vb = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 120 120" width="256" height="256"><defs>' + defs() + '</defs>'
        car = s.carte.replace('translate(-6 -62)', 'translate(-32 -50) scale(1.55)')
        O = {o: vb + (car if o == 'carte' else PLATS[o][1](False)) + '</svg>' if o == 'carte' or o in PLATS else vb + f'<g transform="translate(0 20)">{objets.svg(o)}</g></svg>' for o in objs}; m = f'projets/{s.id}/effets.js'
        lx = {sc['lieu'] for sc in s.f['scenes']}
        return dict(W=s.W, H=s.H, style=s.style, lieux={l: s.D[l]['js'] for l in lx}, persos3d={k: s.persos[k] for k in s.en3d}, objets=O, ecran=s.f.get('couleur_fond') or '', plat=next((o for o in objs if o in PLATS), ''), carte=os.path.relpath(os.path.abspath(d + '/carte.png'), RACINE) if os.path.exists(d + '/carte.png') else '', effets_module=m if os.path.exists(os.path.join(RACINE, m)) else '')
async def rendre(film, tl, d, out, images):
    from playwright.async_api import async_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript'}
        def log_message(s, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=RACINE)); threading.Thread(target=srv.serve_forever, daemon=True).start(); os.makedirs(out, exist_ok=True); F = Film(film, tl); err = []; nom = f'{d}/page{os.getpid()}.json'
    json.dump(F.page(d), open(nom, 'w'), ensure_ascii=False)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-accelerated-2d-canvas', '--disable-gpu-rasterization']); g = await b.new_page(viewport=dict(width=F.W, height=F.H))
        g.on('pageerror', lambda e: (err.append(str(e)), print('ERREUR PAGE', e))); g.on('console', lambda m: print('CONSOLE', m.text[:400]) if m.type == 'error' and '404' not in m.text else None)
        await g.goto(f'http://127.0.0.1:{srv.server_port}/libre/film.html?film={os.path.relpath(os.path.abspath(nom), RACINE)}')
        for _ in range(1200):
            if await g.evaluate('window.READY===true'): break
            if err: raise SystemExit('ERREUR : ' + err[0][:400])
            await asyncio.sleep(.25)
        for i in images: u = await g.evaluate('a=>window.R(...a)', [i / FPS, F.image(i / FPS)]); open(f'{out}/f{i:05d}.jpg', 'wb').write(base64.b64decode(u.split(',', 1)[1]))
        await b.close()
def travail(i): return os.path.join(ICI, 'work', 'film-' + i)
def apercu(i):
    """Images fixes de chaque moment, avec des voix simulées : dans projets/<id>/apercu/."""
    import soundfile as sf, cv2, film_son, carte; from scenario import repare, secondes
    f, manque = repare(lit(i)); d = travail(i)
    if manque: raise SystemExit('ERREUR : ' + ' ; '.join(manque))
    os.makedirs(d + '/voix', exist_ok=True); rng = np.random.default_rng(1)
    for n, p in enumerate(film_son.plans(f)):
        if p['texte']: k = int(24000 * secondes(p['texte'], p['langue'])); sf.write(f'{d}/voix/{n}.wav', rng.standard_normal(k) * .08 * np.abs(np.sin(np.arange(k) / 2600)), 24000)
    carte.fais(f, d + '/carte.png'); tl = film_son.main(f, d); P = tl['plans']
    C = [(p['deb'] + min(.8, (p['fin'] - p['deb']) * .5) if p['texte'] else (p['pre'] + p['fin']) / 2, p) for p in P]
    C[0] = (max(.5, min(C[0][0], .9)), C[0][1]); C += [(p['fin'] + 1, p) for p in P if p['objet'] == 'carte' and p['geste'] in ('montre', 'donne', 'tend')]; C.sort(key=lambda c: c[0])
    if len(C) > 14: C = [C[int(x)] for x in np.linspace(0, len(C) - 1, 14)]
    for x in glob.glob(d + '/test/*'): os.remove(x)
    n = [int(t * FPS) for t, _ in C]; asyncio.run(rendre(f, tl, d, d + '/test', n)); a = dossier(i) + '/apercu'; os.makedirs(a, exist_ok=True)
    for x in glob.glob(a + '/*.jpg'): os.remove(x)
    L = []; im = []
    for k, (q, (t, p)) in enumerate(zip(n, C)):
        m = cv2.imread(f'{d}/test/f{q:05d}.jpg'); im.append(m)
        if m.std() < 6 and p.get('effet') != 'noir': print(f'ATTENTION : image {k + 1} presque vide')
        h = 640 if m.shape[0] > m.shape[1] else 400; cv2.imwrite(f'{a}/{k:02d}.jpg', cv2.resize(m, (int(m.shape[1] * h / m.shape[0]), h), interpolation=cv2.INTER_AREA), [1, 80]); L.append(dict(f=f'{k:02d}.jpg', scene=p['scene'], texte=p['texte'] or p.get('ecran') or p.get('action') or ''))
    b = [cv2.imread(f'{a}/{k:02d}.jpg') for k in range(len(L))]; cv2.imwrite(a + '/bande.jpg', cv2.hconcat(b), [1, 78]); [os.remove(f'{a}/{k:02d}.jpg') for k in range(len(L))]
    json.dump(dict(l=b[0].shape[1], h=b[0].shape[0], images=L, duree=round(tl['duree'])), open(a + '/liste.json', 'w'), ensure_ascii=False); h = 420; w = int(im[0].shape[1] * h / im[0].shape[0]); im = [cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA) for x in im]
    while len(im) % 5: im.append(im[0] * 0)
    cv2.imwrite(f'{d}/planche.jpg', cv2.vconcat([cv2.hconcat(im[k:k + 5]) for k in range(0, len(im), 5)])); print(f'OK {i} : environ {tl["duree"]:.0f} s, planche dans {os.path.relpath(d, RACINE)}/planche.jpg')
if __name__ == '__main__':
    if sys.argv[1] == 'apercu': apercu(sys.argv[2])
    elif sys.argv[1] == 'prepare':
        import film_son, carte; from scenario import repare
        f, m = repare(lit(sys.argv[2])); d = travail(sys.argv[2]); os.makedirs(d, exist_ok=True)
        if m: raise SystemExit('::error::' + ' ; '.join(m))
        carte.fais(f, d + '/carte.png'); film_son.main(f, d); json.dump(f, open(d + '/film.json', 'w'), ensure_ascii=False)
    else: d = travail(sys.argv[2]); f = json.load(open(d + '/film.json')); tl = json.load(open(d + '/chrono.json')); n = int(round(tl['duree'] * FPS)); asyncio.run(rendre(f, tl, d, d + '/img', [k for k in range(int(sys.argv[3]), min(n, int(sys.argv[4]))) if not os.path.exists(f'{d}/img/f{k:05d}.jpg')]))
