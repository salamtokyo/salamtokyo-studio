import json, os
c = json.load(open('machine/config.json'))
v = json.load(open('machine/semaine.json'))['videos'] if os.path.exists('machine/semaine.json') else []
print(' '.join([x['id'] for x in v if x['statut'] == 'script'][:c['fabrications_par_jour']]))
