"""Aperçu rapide d'un épisode, sans voix : contrôle le scénario, simule les durées, rend 10 images.
Usage : python libre/apercu.py <nom>  ->  libre/work/apercu-<nom>.png"""
import sys, os, json, asyncio, glob
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); os.chdir(os.path.dirname(ICI))
import numpy as np, soundfile as sf
def main(n):
    from controle import verifie, secondes
    f = f'episodes/{n}.json'
    if not os.path.exists(f): raise SystemExit(f'ERREUR : {f} introuvable')
    ep = json.load(open(f)); e = verifie(ep)
    if e: raise SystemExit('ERREUR scénario : ' + ' ; '.join(e))
    d = f'libre/work/apercu-{n}'; os.makedirs(d + '/voix', exist_ok=True); rng = np.random.default_rng(1)
    for i, r in enumerate(ep['repliques']): k = int(24000 * secondes(r)); sf.write(f'{d}/voix/{i}.wav', rng.standard_normal(k) * .08 * np.abs(np.sin(np.arange(k) / 2600)), 24000)
    import son, carte; son.main(f, d); carte.fais(ep, d + '/carte.png'); c = json.load(open(d + '/chrono.json')); L = c['lignes']
    ts = [.4] + [(l['deb'] + l['fin']) / 2 for l in L] + [l['fin'] + .9 for l in L if l['action'] == 'carte'] + [l['pre'] + .7 for l in L if l['action'] == 'mange'] + [c['carte'] + 1.5]
    ts = sorted(ts); ts = [ts[int(i)] for i in np.linspace(0, len(ts) - 1, min(15, len(ts)))]
    for x in glob.glob(d + '/test/*'): os.remove(x)
    import rendu; asyncio.run(rendu.rendre(ep, c, d + '/test', [int(t * 30) for t in ts], d + '/carte.png'))
    import cv2; im = [cv2.resize(cv2.imread(x), (324, 576), interpolation=cv2.INTER_AREA) for x in sorted(glob.glob(d + '/test/*.jpg'))]
    if not im: raise SystemExit('ERREUR : aucune image')
    if min(x.std() for x in im) < 12: raise SystemExit('ERREUR : une image est presque vide')
    while len(im) % 5: im.append(im[0] * 0)
    cv2.imwrite(f'libre/work/apercu-{n}.png', cv2.vconcat([cv2.hconcat(im[i:i + 5]) for i in range(0, len(im), 5)])); print(f'OK {n} : {c["duree"]} s, planche dans libre/work/apercu-{n}.png')
if __name__ == '__main__': main(sys.argv[1])
