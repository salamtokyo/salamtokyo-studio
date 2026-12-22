"""Chronologie + mixage : voix, ambiance réelle du shotengai (sons CC0 du studio), petits bruitages calculés. Aucune musique."""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI + '/../engine/video'); import shotengai; shotengai.D = ICI + '/../engine/video/amb_jp/'
from controle import verifie; from decors import DECORS
SR = 24000; FPS = 30; rng = np.random.default_rng(5); T = lambda d: np.arange(int(d * SR)) / SR
filt = lambda y, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), y)
def souffle(d=.4): n = int(d * SR); return filt(rng.standard_normal(n), 300, 2600) * np.sin(np.linspace(0, np.pi, n)) ** 2 * .2
def croc(): n = int(.5 * SR); y = np.zeros(n); [y.__setitem__(slice(k, k + 700), y[k:k + 700] + rng.standard_normal(700) * np.exp(-np.arange(700) / 110) * g) for k, g in ((0, 1), (1500, .7), (3900, .8), (6800, .6))]; return filt(y, 700, 5200) * .3
def ding(): t = T(1.2); return (np.sin(2 * np.pi * 1318 * t) + .5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 5) * .05
def ambiance(genre, d):
    b = resample_poly(shotengai.bed(d + .5, seed=24, level=.02), 1, 2)[:int(d * SR)]
    if genre == 'rue': return b
    b = sosfilt(butter(2, 700 if genre == 'konbini' else 1500, 'low', fs=SR, output='sos'), b) * .7; t = T(d)[:len(b)]
    if genre == 'konbini': b = b + sum(np.sin(2 * np.pi * f * t) * a for f, a in ((100, .0016), (200, .001))); g = ding(); b[int(.2 * SR):int(.2 * SR) + len(g)] += g[:max(0, len(b) - int(.2 * SR))]
    if genre == 'cuisine': b = b + filt(rng.standard_normal(len(b)), 2500, 8000) * .004 * (.6 + .4 * np.sin(t * 2.1)) + filt(rng.standard_normal(len(b)), 120, 420) * .006 * (np.sin(t * 23) > .2)
    return b
def bouche(tr, n):
    h = SR // FPS; v = np.array([np.sqrt(np.mean(tr[i * h:(i + 1) * h] ** 2)) if (i + 1) * h <= len(tr) else 0 for i in range(n)]); p = np.percentile(v[v > 1e-3], 88) if (v > 1e-3).any() else 1; m = np.clip(v / p, 0, 1) ** .7; m[v < p * .1] = 0; o = []; x = 0
    for a in m: x = a if a > x else x * .45 + a * .55; o.append(round(float(x), 3))
    return o
def main(epf, d):
    ep = json.load(open(epf)); verifie(ep); L = []; t = .2; V = []
    for i, r in enumerate(ep['repliques']):
        y, _ = sf.read(f'{d}/voix/{i}.wav'); a = r.get('action', 'rien'); pre = t; deb = t + {'carte': .5, 'service': .3, 'mange': 1.3}.get(a, 0); fin = deb + len(y) / SR
        L.append(dict(qui=r['qui'], texte=r['texte'], langue=r['langue'], en=r.get('en') or r['texte'], fr=r.get('fr', ''), ar=r.get('ar', ''), jeu=r.get('jeu'), action=a, pre=round(pre, 3), deb=round(deb, 3), fin=round(fin, 3))); V.append((deb, y, r['qui'])); t = fin + (2.1 if a == 'carte' else .18)
    out, _ = sf.read(ICI + '/voix_ref/fin.wav'); carte = t + .35; duree = carte + .15 + len(out) / SR + .9; n = int(duree * SR) + SR; vx = np.zeros(n); fx = np.zeros(n); P = {}
    def pose(y, a, b, g=1.): i = max(0, int(a * SR)); k = min(n - i, len(y)); b[i:i + k] += y[:k] * g
    for a, y, q in V: pose(y, a, vx); pose(y, a, P.setdefault(q, np.zeros(n)))
    fv = np.zeros(n); pose(out, carte + .15, vx); pose(out, .15, fv); fond = np.zeros(n); pose(ambiance(DECORS[ep['lieu']].get('ambiance', 'rue'), duree), 0, fond); fond[int(carte * SR):] *= .5
    for l in L:
        if l['action'] in ('carte', 'service'): pose(souffle(), l['pre'], fx)
        if l['action'] == 'mange': pose(croc(), l['pre'] + .5, fx)
    pose(souffle(), carte - .2, fx); e = np.convolve(np.abs(vx), np.ones(2400) / 2400, 'same'); duck = 1 - .5 * np.clip(e / .04, 0, 1); o = (vx + fx * duck + fond * duck * 1.4)[:int(duree * SR)]; o[-2400:] *= np.linspace(1, 0, 2400); o = np.tanh(o * 1.5); sf.write(d + '/son.wav', o * .92 / np.abs(o).max(), SR)
    F = int(duree * FPS) + 2; json.dump(dict(duree=round(duree, 3), carte=round(carte, 3), lignes=L, bouches={q: bouche(z, F) for q, z in P.items()}, outro=bouche(fv, F)[:int((len(out) / SR + .3) * FPS)]), open(d + '/chrono.json', 'w'), ensure_ascii=False); print(f'durée {duree:.1f} s')
if __name__ == '__main__': main(*sys.argv[1:3])
