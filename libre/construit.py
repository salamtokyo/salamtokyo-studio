"""Fin de construction : garde les dialogues d'origine, et remplace honnêtement ce qui n'a pas pu être construit."""
import sys, json, os; import film as M; from scenario import net
i, ok = sys.argv[1], sys.argv[2] == 'oui'; f = json.load(open('/tmp/film.json')); p = M.dossier(i); D = M.decors(i); rate = []
if not ok:
    import shutil
    for x in ('decors', 'persos'): shutil.rmtree(f'{p}/{x}', ignore_errors=True)
    if os.path.exists(p + '/effets.js'): os.remove(p + '/effets.js')
    D = M.decors(i)
for s in f['scenes']:
    if net(s['lieu']) not in D: rate.append(s['lieu']); s['lieu'] = 'studio'
f['a_construire'] = [] if ok else f['a_construire']
if rate or not ok: f['discussion'].append(dict(de='studio', texte="Je n'ai pas réussi à construire : " + ', '.join(dict.fromkeys(rate)) + ". J'ai mis un fond uni à la place. Demande-moi de réessayer, ou choisis un lieu existant." if rate else "Je n'ai pas réussi à construire l'élément spécial demandé. La vidéo utilise une version simple. Demande-moi de réessayer si tu veux.", t=''))
json.dump(f, open(p + '/film.json', 'w'), ensure_ascii=False, indent=1)
