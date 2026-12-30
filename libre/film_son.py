"""Chronologie et mixage d'un film libre : la durée vient du contenu, jamais d'une limite."""
import json, numpy as np, soundfile as sf
import son; from son import SR, FPS, T, filt, rng, souffle, croc, ding, ambiance, bouche; from film import decors
def plans(f):
    return [dict(p, scene=i, texte=(p.get('texte') or '').strip(), geste=p.get('geste') or '', objet=p.get('objet') or '', cadrage=p.get('cadrage') or '', qui=p.get('qui') or '', langue=p.get('langue') or 'en') for i, s in enumerate(f['scenes']) for p in s['plans']]
def boum(): t = T(.9); return (np.sin(2 * np.pi * (70 - 30 * t) * t) * np.exp(-t * 5) * .5 + filt(rng.standard_normal(len(t)), 60, 400) * np.exp(-t * 9) * .4)
def pop(): t = T(.12); return np.sin(2 * np.pi * (420 + 2600 * t) * t) * np.exp(-t * 30) * .35
def boing(): t = T(.6); return np.sin(2 * np.pi * (240 + 90 * np.sin(t * 40) * np.exp(-t * 5)) * t) * np.exp(-t * 5) * .3
def pas(): y = np.zeros(int(1.4 * SR)); c = filt(rng.standard_normal(1400), 200, 1800) * np.exp(-np.arange(1400) / 260) * .5; [y.__setitem__(slice(int(k * .33 * SR), int(k * .33 * SR) + 1400), c * (1 if k % 2 else .8)) for k in range(4)]; return y
def train(): t = T(3.); b = filt(rng.standard_normal(len(t)), 80, 900) * np.sin(np.pi * t / 3) ** 2 * .5; return b * (1 + .5 * (np.sin(t * 2 * np.pi * 4) > .8))
def sonnerie(): t = T(1.1); return (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 1108 * t)) * ((t * 8 % 1) < .55) * (t < .9) * .09
def averse(): t = T(3.); return filt(rng.standard_normal(len(t)), 900, 7000) * np.sin(np.pi * t / 3) * .12
B = dict(souffle=souffle, croc=croc, ding=ding, boum=boum, pop=pop, rebond=boing, pas=pas, train=train, telephone=sonnerie, pluie=averse)
def main(f, d):
    P = plans(f); D = decors(f['id']); t = .2; V = []; L = []; sc = 0
    for n, p in enumerate(P):
        if p['scene'] != sc: t += .25; sc = p['scene']
        a = {'mange': .5, 'boit': .4, 'entre': .7, 'montre': .3, 'donne': .3, 'tend': .3}.get(p['geste'], 0); pre = t; deb = t + a
        if p['texte']: y, _ = sf.read(f'{d}/voix/{n}.wav'); fin = deb + len(y) / SR; V.append((deb, y, p['qui'] or '_'))
        else: fin = pre + min(12, max(.8, float(p.get('duree') or 2)))
        if p['geste'] == 'sort': fin = max(fin, pre + 1.1)
        L.append(dict(p, pre=round(pre, 3), deb=round(deb, 3), fin=round(fin, 3))); t = fin + (2.1 if p['objet'] == 'carte' and p['geste'] in ('montre', 'donne', 'tend') else float(p.get('pause') or .18))
    fi = f.get('fin') or ''; out = sf.read(son.ICI + '/voix_ref/fin.wav')[0] if fi == 'halal' else np.zeros(1)
    carte = t + .35 if fi else t + .5; duree = carte + (.15 + len(out) / SR + .9 if fi == 'halal' else 2.4 if fi else 0); carte = carte if fi else 1e9   # rien n'est jamais coupé : la fin attend la dernière phrase
    n = int(duree * SR) + SR; vx = np.zeros(n); fx = np.zeros(n); Q = {}
    def pose(y, a, b, g=1.): i = max(0, int(a * SR)); k = min(n - i, len(y)); b[i:i + k] += y[:k] * g
    for a, y, q in V: pose(y, a, vx); pose(y, a, Q.setdefault(q, np.zeros(n)))
    fv = np.zeros(n)
    if fi == 'halal': pose(out, carte + .15, vx); pose(out, .15, fv)
    fond = np.zeros(n); S = f['scenes']
    for i, s in enumerate(S):
        a = min(l['pre'] for l in L if l['scene'] == i); z = min([l['pre'] for l in L if l['scene'] == i + 1] or [duree]); y = ambiance({'aucune': 'konbini'}.get(s.get('ambiance'), s.get('ambiance') or D[s['lieu']].get('ambiance', 'rue')), z - a + .3); k = int(.2 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); pose(y, a, fond, 0 if s.get('ambiance') == 'aucune' else 1)
        if s.get('particules') == 'pluie': pose(np.resize(averse()[SR:2 * SR], int((z - a) * SR)), a, fond, .35)
    for l in L:
        if l.get('son') in B: pose(B[l['son']](), l['pre'], fx)
        elif l['objet'] == 'carte' or l['geste'] == 'donne': pose(souffle(), l['pre'], fx)
        if l['geste'] == 'mange' and l.get('son') != 'croc': pose(croc(), l['pre'] + .4, fx)
    import intros; b = intros.INTROS.get(f.get('intro') or '', ('', '', ''))[1]
    if b and f.get('accroche'):
        for a in {'compte': (0, .38, .76), 'tableau': (.1, .3, .5), 'zoom_eclair': (.45,), 'tampon': (.12,), 'geant': (0, .32, .64)}.get(f['intro'], (0,)): pose(B[b](), a, fx, .55)
    if fi: pose(souffle(), carte - .2, fx); fond[int(carte * SR):] *= .5
    e = np.convolve(np.abs(vx), np.ones(2400) / 2400, 'same'); duck = 1 - .5 * np.clip(e / .04, 0, 1); o = (vx + fx * duck + fond * duck * 1.4)[:int(duree * SR)]; o[-2400:] *= np.linspace(1, 0, 2400); o = np.tanh(o * 1.5); sf.write(d + '/son.wav', o * .92 / max(1e-6, np.abs(o).max()), SR)
    N = int(duree * FPS) + 2; tl = dict(duree=round(duree, 3), carte=round(carte, 3), plans=L, bouches={q: bouche(z, N) for q, z in Q.items()}, outro=bouche(fv, N)[:int((len(out) / SR + .3) * FPS)]); json.dump(tl, open(d + '/chrono.json', 'w'), ensure_ascii=False); print(f'durée {duree:.1f} s'); return tl
