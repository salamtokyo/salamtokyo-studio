"""Copie d'une vidéo à l'autre les voix des répliques identiques (même texte, langue, voix, jeu) : l'outro n'est enregistrée qu'une fois.
python machine/copier_voix.py <source> <cible>"""
import hashlib, json, pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
def cle(p, v): return hashlib.sha1(json.dumps([p['texte'], p['langue'], v, p.get('jeu') if p.get('jeu') in ('laugh', 'worried', 'stern', 'surprised', 'jealous') else '', int(p.get('prise') or 0)], ensure_ascii=False).encode()).hexdigest()[:14]
def cles(i):
    f = json.loads((ROOT / f'projets/{i}/film.json').read_text()); V = {c['id']: c.get('voix') for c in f['personnages']}
    return {cle(p, V.get(p['qui'])) for s in f['scenes'] for p in s['plans'] if p['texte']}
src, dst = sys.argv[1], sys.argv[2]; commun = cles(src) & cles(dst); n = 0
(ROOT / f'projets/{dst}/voix').mkdir(parents=True, exist_ok=True)
for k in commun:
    a = ROOT / f'projets/{src}/voix/{k}.mp3'
    if a.exists(): shutil.copy(a, ROOT / f'projets/{dst}/voix/{k}.mp3'); n += 1
print(f'{n} voix copiées de {src} vers {dst} ({len(commun)} répliques communes)')
