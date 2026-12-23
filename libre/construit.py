"""Fin de construction : garde les dialogues d'origine, et remplace honnêtement ce qui n'a pas pu être construit."""
import sys, json, os; import film as M; from scenario import net
i, ok = sys.argv[1], sys.argv[2] == 'oui'; f = json.load(open('/tmp/film.json')); p = M.dossier(i); D = M.decors(i); rate = []
if not ok:
    import shutil
    for x in ('decors', 'persos'): shutil.rmtree(f'{p}/{x}', ignore_errors=True)
    if os.path.exists(p + '/effets.js'): os.remove(p + '/effets.js')
    D = M.decors(i)
if ok:                                              # le développeur a pu changer un nom : on relie ce qu'il a construit aux noms du scénario
    import glob, difflib
    try: g = json.load(open(p + '/film.json'))
    except Exception: g = {}
    ids = [q['id'] for q in f['personnages']]; gi = [q.get('id') for q in g.get('personnages') or []]
    for js in sorted(glob.glob(p + '/persos/*.js')):
        n = os.path.basename(js)[:-3]; libres = [x for x in ids if not os.path.exists(f'{p}/persos/{x}.js') and x not in ('yusuf', 'amira')]
        if n in ids or not libres: continue
        c = ids[gi.index(n)] if n in gi and gi.index(n) < len(ids) and len(gi) == len(ids) else ''
        if c not in libres: c = max(libres, key=lambda x: difflib.SequenceMatcher(None, x, n).ratio())
        os.rename(js, f'{p}/persos/{c}.js'); print('personnage', n, '->', c)
    for s, h in zip(f['scenes'], g.get('scenes') or []):
        if net(s['lieu']) not in D and h.get('lieu') in D: s['lieu'] = h['lieu']
for s in f['scenes']:
    if net(s['lieu']) not in D: rate.append(s['lieu']); s['lieu'] = 'studio'
f['a_construire'] = [] if ok else f['a_construire']
if rate or not ok: f['discussion'].append(dict(de='studio', texte="Je n'ai pas réussi à construire : " + ', '.join(dict.fromkeys(rate)) + ". J'ai mis un fond uni à la place. Demande-moi de réessayer, ou choisis un lieu existant." if rate else "Je n'ai pas réussi à construire l'élément spécial demandé. La vidéo utilise une version simple. Demande-moi de réessayer si tu veux.", t=''))
json.dump(f, open(p + '/film.json', 'w'), ensure_ascii=False, indent=1)
