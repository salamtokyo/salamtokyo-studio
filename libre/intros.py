"""Intros : la première seconde de la vidéo. Chaque intro a un nom, une durée, un bruitage, et peut changer la caméra, poser un calque ou recadrer l'image.
L'accroche (« TITRE|sous-titre ») est lisible dès la première image. Aucune musique, aucun logo."""
import math, html
INTROS = {  # nom : (durée, bruitage, description)
 'titre': (1.8, '', "Titre dans une boîte, l'intro d'origine"),
 'zoom_eclair': (1.5, 'souffle', "Départ collé au visage, la caméra recule d'un coup et le titre claque en bas"),
 'geant': (1.6, 'boum', "Mots géants plein écran, un par un, puis la couleur se déchire sur la scène"),
 'tampon': (1.7, 'boum', "Page de passeport, un tampon encreur s'écrase avec le titre, la page s'envole"),
 'notification': (1.9, 'ding', "Écran de téléphone verrouillé : le titre arrive comme un message"),
 'carte_postale': (1.7, 'souffle', "La scène est une carte postale posée sur une table, puis on plonge dedans"),
 'polaroid': (1.7, 'pop', "Photo instantanée qui se développe, puis qui remplit l'écran"),
 'rideau': (1.6, 'souffle', "Rideau noren japonais qui s'ouvre au milieu, titre écrit dessus"),
 'plongeon': (1.6, 'souffle', "La caméra tombe du ciel jusqu'aux personnages"),
 'travelling': (1.5, 'souffle', "Glissade latérale rapide, le titre file dans l'autre sens"),
 'compte': (1.6, 'pop', "Compte à rebours 3, 2, 1 façon vieux film, titre dessous"),
 'objet': (1.6, 'pop', "L'objet ou le plat de la vidéo, énorme, sur des rayons colorés"),
 'tableau': (1.9, 'pop', "Tableau de gare à lettres qui tournent et affichent le titre")}
COULEURS = [('#E4432F', '#FFF3DC'), ('#F2C94C', '#1F2A24'), ('#1F6F5C', '#FFE9B8'), ('#2B3A8C', '#FFD9E2'), ('#E8A0B4', '#3A1F2B'), ('#111318', '#7DF0C2')]
E = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
sort = lambda u: 1 - (1 - max(0., min(1., u))) ** 3
def rebond(u): u = max(0., min(1., u)); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2
lerp = lambda a, b, u: a + (b - a) * u
def duree(f): n = f.get('intro') or ''; return INTROS[n][0] if n in INTROS and f.get('accroche') else 0
def camera(nom, t, c, F, i):
    """Caméra pendant l'intro : c est la caméra normale du premier plan."""
    if nom not in ('zoom_eclair', 'plongeon', 'travelling'): return c
    d = INTROS[nom][0]; A = F.acteurs(i); q = F.P[0]['qui'] if F.P[0]['qui'] in A else next(iter(A), None)
    x, y, z = F.pos(i, q) if q else (0, 0, 0); h = F.persos[q]['taille'] * .84 if q else 1.4
    if nom == 'zoom_eclair': a = [x, h + .03, z + 1.05 - .1 * min(1, t / .45), x, h + .02, z]; u = sort((t - .5) / .5); return [lerp(p, r, u) for p, r in zip(a, c)]
    if nom == 'plongeon':
        u = E(t / 1.15) ** 1.2; haut = F.D[F.scene(i)['lieu']].get('interieur'); a = [c[0], 2.75 if haut else 6.5, c[2] + (.1 if haut else 1.5), x, .35 if haut else 2.9, z - (.2 if haut else 7)]; return [lerp(p, r, u) for p, r in zip(a, c)]
    u = sort(t / 1.1); g = -1.35 if F.D[F.scene(i)['lieu']].get('interieur') else -2.6; return [c[0] + g * (1 - u), c[1], c[2] - .5 * (1 - u), c[3] + g * .55 * (1 - u), c[4], c[5]]
def cadre(nom, t, F):
    """Image de la scène réduite et posée sur un fond (carte postale, photo)."""
    if nom == 'carte_postale': u = E((t - .85) / .6); return dict(e=lerp(.74, 1.0, u), r=lerp(-7, 0, u), y=lerp(-.035, 0, u), bord=lerp(44, 0, u), fond='#B98A5E', bois=1, ombre=1) if u < 1 else None
    if nom == 'polaroid': u = E((t - 1.0) / .5); return dict(e=lerp(.72, 1.0, u), r=lerp(5, 0, u), y=lerp(-.07, 0, u), bord=lerp(38, 0, u), bas=lerp(250, 0, u), fond='#2B3A8C', ombre=1, blanc=max(0, 1 - t / .7) * .85) if u < 1 else None
def mots(t, larg):
    """Taille de police pour que le titre tienne dans la largeur donnée (px CSS), sur 3 lignes au plus."""
    m = t.split(); best = 20
    for n in (1, 2, 3):
        L = [''] * n; c = max(1, math.ceil(len(t) / n)); k = 0
        for w in m:
            if L[k] and len(L[k]) + len(w) + 1 > c + 2 and k < n - 1: k += 1
            L[k] = (L[k] + ' ' + w).strip()
        best = max(best, min(larg / (max(map(len, L)) * .6), 260 / n))
    return min(best, 120)
def calque(nom, t, F):
    """Dessin posé par-dessus la scène pendant l'intro (HTML plein écran en demi-pixels)."""
    d = INTROS[nom][0]
    if t >= d or nom == 'titre': return ''
    g = (F.f.get('accroche') or '').split('|'); e = html.escape; T_ = g[0].strip(); S = g[1].strip() if len(g) > 1 else ''; W, H = F.W / 2, F.H / 2; J = F.f.get('jour'); j = f'Day {J} in Tokyo' if J else 'Salam Tokyo'
    fond, encre = COULEURS[(sum(map(ord, F.id)) + 3) % len(COULEURS)]; fin = E((t - d + .25) / .25); P = "'Noto Sans CJK JP'"; fz = lambda l: mots(T_, l)
    div = lambda s, b='': f'<div style="position:absolute;{s}">{b}</div>'
    bas = lambda dx=0, o=1.: div(f'left:20px;right:20px;top:{H*.6:.0f}px;text-align:center;transform:translateX({dx:.1f}px);opacity:{o:.2f}', f'<div style="font:800 21px Nunito;color:#fff;text-shadow:0 0 6px #000,0 2px 0 #000">{e(j)}</div><div style="font:700 {min(74, fz(W-50)):.0f}px/1.02 Fredoka,{P};color:#FFD84D;text-shadow:0 0 8px #000a,0 4px 0 #1F2A24,3px 0 0 #1F2A24,-3px 0 0 #1F2A24,0 -3px 0 #1F2A24">{e(T_)}</div>' + (f'<div style="font:800 24px Nunito;color:#fff;margin-top:6px;text-shadow:0 0 6px #000,0 2px 0 #000">{e(S)}</div>' if S else ''))
    if nom == 'zoom_eclair': s = 1 + .35 * (1 - rebond((t - .5) / .3)) if t > .5 else 1; b = f'<div style="position:absolute;inset:0;transform:scale({s:.3f});transform-origin:50% 70%">{bas(0, 1 - fin)}</div>'
    elif nom == 'geant':
        L = [w for w in T_.split() if w] or ['TOKYO']; n = min(3, len(L)); q = max(1, math.ceil(len(L) / n)); L = [' '.join(L[k:k + q]) for k in range(0, len(L), q)]; o = E((t - 1.15) / .4); v = 1 + int(min(len(L) - 1, t / .32)); b = ''
        z = min(170, (W - 40) / (max(map(len, L)) * .62)); lignes = ''.join(f'<div style="font:700 {z:.0f}px/1 Fredoka,{P};color:{encre};visibility:{"visible" if k < v else "hidden"};transform:scale({1 + .25 * (1 - rebond((t - k * .32) / .2)) if k else 1:.3f})">{e(l)}</div>' for k, l in enumerate(L)) + (f'<div style="font:800 25px Nunito;color:{encre};margin-top:14px">{e(S)}</div>' if S else '')
        for c in (0, 1): b += div(f'left:0;top:0;width:{W}px;height:{H}px;clip-path:polygon({"0 0,100% 0,100% 42%,0 56%" if c == 0 else "0 56%,100% 42%,100% 100%,0 100%"});transform:translateY({(-1 if c == 0 else 1)*o*H*.62:.1f}px);background:{fond}', f'<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center">{lignes}</div>')
    elif nom == 'tampon':
        u = min(1, t / .16); o = E((t - 1.2) / .45); s = lerp(1.9, 1, u ** 2); sec = 7 * math.exp(-max(0, t - .16) * 9) * math.sin(t * 90)
        gu = ''.join(f'<div style="position:absolute;left:{(k*83)%int(W)-40}px;top:{(k*131)%int(H)-40}px;width:{120+k%3*50}px;height:{120+k%3*50}px;border:1.5px solid #8fb3a455;border-radius:50%"></div>' for k in range(16))
        b = div(f'inset:0;background:#EFE8D3;transform-origin:0 100%;transform:translate({sec:.1f}px,{-o*H*1.1:.1f}px) rotate({-o*16:.1f}deg)', gu + div('left:26px;right:26px;top:48px;border-bottom:2px solid #7a8f86;padding-bottom:8px;font:800 17px Nunito;letter-spacing:.18em;color:#5b6f67', 'VISAS · 査証') + div(f'left:22px;right:22px;top:{H*.3:.0f}px;text-align:center;transform:rotate(-9deg) scale({s:.3f});opacity:{.35+.65*u:.2f}', f'<div style="display:inline-block;border:7px double #B3262E;border-radius:22px;padding:18px 22px;color:#B3262E"><div style="font:900 22px {P};letter-spacing:.1em">東京 TOKYO</div><div style="font:700 {min(80, fz(W-130)):.0f}px/1.02 Fredoka,{P};margin:8px 0">{e(T_)}</div><div style="font:800 20px Nunito">{e(j)}</div></div>') + (div(f'left:30px;right:30px;top:{H*.72:.0f}px;text-align:center;font:800 27px Nunito;color:#2B3A55', e(S)) if S else ''))
    elif nom == 'notification':
        o = E((t - 1.5) / .4); a = rebond((t + .25) / .45); vib = 3 * math.sin(t * 70) * math.exp(-t * 5)
        b = div(f'inset:0;transform:translateY({-o*H*1.05:.1f}px);background:linear-gradient(170deg,#1b2350,#7a3d78 60%,#f0906a)', div(f'left:0;right:0;top:{H*.12:.0f}px;text-align:center;color:#fff', '<div style="font:800 20px Nunito">12月 · Tokyo</div><div style="font:700 104px/1 Fredoka">19:00</div>') + div(f'left:18px;right:18px;top:{H*.4:.0f}px;transform:translateX({vib:.1f}px) scale({a:.3f});background:#fffffff2;border-radius:26px;padding:18px 20px;box-shadow:0 14px 40px #0006', f'<div style="display:flex;align-items:center;font:800 17px Nunito;color:#5b6170"><div style="width:34px;height:34px;border-radius:10px;background:#E8A0B4;color:#fff;text-align:center;line-height:34px;margin-right:10px">A</div>Amira<div style="margin-left:auto">now</div></div><div style="font:700 {min(58, fz(W-90)):.0f}px/1.05 Fredoka,{P};color:#1F2A24;margin-top:10px">{e(T_)}</div>' + (f'<div style="font:800 23px/1.2 Nunito;color:#454c59;margin-top:6px">{e(S)}</div>' if S else '')))
    elif nom in ('carte_postale', 'polaroid'):
        u = E((t - (.85 if nom == 'carte_postale' else 1.0)) / .4); o = 1 - u
        if nom == 'polaroid': b = div(f'left:30px;right:30px;top:{H*.785:.0f}px;text-align:center;transform:rotate(5deg);opacity:{o:.2f}', f'<div style="font:700 {min(54, fz(W-150)):.0f}px/1.02 Fredoka,{P};color:#1F2A24">{e(T_)}</div>') + div(f'left:20px;right:20px;top:{H*.925:.0f}px;text-align:center;font:800 24px Nunito;color:#fff;opacity:{o:.2f}', e(S or j))
        else: b = div(f'left:64px;right:64px;top:{H*.13:.0f}px;text-align:center;transform:rotate(-7deg);opacity:{o:.2f}', f'<div style="font:900 24px Playfair;color:#fff;text-shadow:0 2px 6px #0009">Greetings from Tokyo</div><div style="font:700 {min(58, fz(W-200)):.0f}px/1 Fredoka,{P};color:#FFD84D;text-shadow:0 3px 0 #1F2A24,2px 0 0 #1F2A24,-2px 0 0 #1F2A24,0 -2px 0 #1F2A24">{e(T_)}</div>') + div(f'left:20px;right:20px;top:{H*.905:.0f}px;text-align:center;font:800 25px Nunito;color:#fff;opacity:{o:.2f}', e(S or j))
    elif nom == 'rideau':
        o = E((t - .75) / .7); b = ''
        cols = ('#27406B', '#fff') if fond in ('#F2C94C', '#111318') else (fond, encre)
        for c in (0, 1): b += div(f'left:0;top:0;width:{W}px;height:{H}px;clip-path:inset(0 {"50% 0 0" if c == 0 else "0 0 50%"});transform:translateX({(-1 if c == 0 else 1)*o*W*.56:.1f}px) skewX({(1 if c == 0 else -1)*o*7:.1f}deg);background:repeating-linear-gradient(90deg,{cols[0]} 0 46px,#0000002b 60px,{cols[0]} 76px),{cols[0]}', div(f'left:16px;right:16px;top:{H*.36:.0f}px;text-align:center;color:{cols[1]}', f'<div style="font:900 30px {P};letter-spacing:.5em;margin-right:-.5em">東京</div><div style="font:700 {min(92, fz(W-40)):.0f}px/1.02 Fredoka,{P};margin:12px 0">{e(T_)}</div><div style="font:800 25px Nunito">{e(S or j)}</div>'))
        b += div('left:0;right:0;top:0;height:30px;background:linear-gradient(#8a5a34,#5e3a1f)') if o < 1 else ''
    elif nom == 'plongeon': b = bas(0, 1 - fin)
    elif nom == 'travelling': b = bas((1 - sort(t / .5)) * 130 - fin * W, 1)
    elif nom == 'compte':
        n = min(2, int(t / .38)); u = (t / .38) % 1; o = E((t - 1.14) / .35); an = 360 * u
        b = div(f'inset:0;background:#E9DFC8;opacity:{1-o:.2f}', div(f'left:{W/2-H*.21:.0f}px;top:{H*.36-H*.21:.0f}px;width:{H*.42:.0f}px;height:{H*.42:.0f}px;border-radius:50%;background:conic-gradient(#cdbf9f {an:.0f}deg,transparent 0);border:6px solid #2a2620;box-sizing:border-box') + div(f'left:0;right:0;top:{H*.36-2:.0f}px;height:4px;background:#2a2620') + div(f'left:{W/2-2:.0f}px;top:0;bottom:0;width:4px;background:#2a262055') + div(f'left:0;right:0;top:{H*.36-125:.0f}px;text-align:center;font:700 230px/250px Fredoka;color:#E4432F', str(3 - n)) + div(f'left:20px;right:20px;top:{H*.64:.0f}px;text-align:center', f'<div style="font:700 {min(76, fz(W-50)):.0f}px/1.02 Fredoka,{P};color:#2a2620">{e(T_)}</div><div style="font:800 25px Nunito;color:#5d5546;margin-top:8px">{e(S or j)}</div>'))
    elif nom == 'objet':
        o = E((t - 1.15) / .4); s = 1 + .1 * math.sin(t * 9) * math.exp(-t * 2); a = t * 26
        b = div(f'inset:0;clip-path:circle({(1-o)*115:.1f}% at 50% 42%)', div(f'left:-60%;top:-20%;width:220%;height:140%;background:repeating-conic-gradient(from {a:.1f}deg at 50% 45%,{fond} 0 10deg,{encre if fond not in ("#F2C94C","#111318") else "#fff8e0"} 0 20deg)') + div(f'left:{W/2-190}px;top:{H*.4-190:.0f}px;width:380px;height:380px;border-radius:50%;background:#fffaf0;box-shadow:0 14px 40px #0005') + div(f'left:{W/2-170}px;top:{H*.4-170:.0f}px;width:340px;height:340px;transform:scale({s:.3f}) rotate({4*math.sin(t*5):.1f}deg)', F.gros_objet()) + div(f'left:18px;right:18px;top:{H*.67:.0f}px;text-align:center', f'<div style="display:inline-block;background:#1F2A24;border-radius:22px;padding:12px 24px 16px"><div style="font:700 {min(70, fz(W-90)):.0f}px/1.02 Fredoka,{P};color:#FFD84D">{e(T_)}</div><div style="font:800 24px Nunito;color:#fff;margin-top:4px">{e(S or j)}</div></div>'))
    elif nom == 'tableau':
        A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789?!'; o = E((t - 1.5) / .35); L = []; n = 9
        for w in T_.upper().split():
            if L and len(L[-1]) + len(w) + 1 <= n: L[-1] += ' ' + w
            else: L.append(w)
        n = max([n] + [len(l) for l in L]); cw = (W - 44) / n; R_ = ''
        for r, l in enumerate(L[:5]):
            R_ += '<div style="display:flex;justify-content:center;margin-bottom:9px">'
            for k, c in enumerate(l.center(n)):
                fixe = .12 + .045 * k + .1 * r; x = c if t >= fixe or t < .08 or c == ' ' or k < 3 and r == 0 else A[(int(t * 24) * 7 + k * 5 + r * 11) % len(A)]
                R_ += f'<div style="width:{cw-4:.1f}px;height:{cw*1.45:.1f}px;margin:0 2px;border-radius:5px;background:linear-gradient(#24272c 49%,#0b0c0e 49% 51%,#1b1e22 51%);color:{"#FFD84D" if t >= fixe or t < .08 else "#d8d8d2"};font:800 {cw*1.05:.0f}px/{cw*1.45:.0f}px Nunito,{P};text-align:center">{e(x)}</div>'
            R_ += '</div>'
        b = div(f'inset:0;background:#0E1013;transform:translateY({-o*H*1.02:.1f}px)', div(f'left:22px;right:22px;top:{H*.2:.0f}px;display:flex;color:#F2C94C;font:800 21px {P};border-bottom:3px solid #F2C94C;padding-bottom:8px', '<div>発車 Departures</div><div style="margin-left:auto">19:00</div>') + div(f'left:22px;right:22px;top:{H*.28:.0f}px', R_) + div(f'left:22px;right:22px;top:{H*.72:.0f}px;text-align:center;font:800 27px Nunito;color:#fff', e(S or j)))
    return f'<foreignObject x="0" y="0" width="{W}" height="{H}" transform="scale(2)"><div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:{W}px;height:{H}px;overflow:hidden">{b}</div></foreignObject>'
# Rythmes de caméra : utilisés quand un plan ne demande pas de cadrage précis. Le premier est l'ouverture.
CAMERAS = {
 'classique': ('large', ['gros', 'gros', 'moyen'], "Plan large puis visages, le rythme d'origine"),
 'dynamique': ('contre_plongee', ['gros', 'large', 'tres_gros', 'tour', 'gros', 'contre_plongee'], 'Ça change tout le temps, angles marqués'),
 'intime': ('gros', ['gros', 'tres_gros', 'moyen', 'gros'], 'Près des visages, plutôt calme'),
 'cinema': ('tour', ['moyen', 'gros', 'zoom', 'plongee', 'gros', 'large'], 'Mouvements lents et variés, comme un film'),
 'observateur': ('plongee', ['moyen', 'gros', 'large', 'gros'], "Vue d'en haut au départ, puis à deux")}

# ------------------------------------------------ choix automatique : jamais deux fois pareil de suite
def recents(i, champ, n=5):
    """Valeurs utilisées par les dernières vidéos fabriquées (out/) ou préparées (projets/)."""
    import glob, json, os, subprocess
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = []
    try: dates = {v['id']: v.get('date') or 0 for v in json.load(open(R + '/out/index.json'))['videos']}
    except Exception: dates = {}
    for f in glob.glob(R + '/projets/*/film.json'):
        k = os.path.basename(os.path.dirname(f))
        try: v = json.load(open(f)).get(champ)
        except Exception: continue
        if k != i and v and v != 'titre': L.append((dates.get(k, 0), v))
    return [v for _, v in sorted(L)][-n:]
def auto(i, champ):
    """Intro ou caméra d'une vidéo. Les vidéos de la machine (w + date + numéro) sont fabriquées en parallèle : le numéro garantit 7 intros différentes dans la semaine."""
    import re, random, datetime
    L = [x for x in INTROS if x != 'titre'] if champ == 'intro' else list(CAMERAS); m = re.fullmatch(r'[a-z](\d\d)(\d\d)(\d\d)(\d)', i)
    if m:
        try: s = datetime.date(2000 + int(m[1]), int(m[2]), int(m[3])).isocalendar()[1]; return L[(int(m[4]) * (5 if champ == 'intro' else 2) + s * 7) % len(L)]
        except ValueError: pass
    d = recents(i, champ, min(5, len(L) - 1)); return random.Random('salam' + champ + i).choice([x for x in L if x not in d] or L)
