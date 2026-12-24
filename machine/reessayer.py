"""Réécrit les scripts restés en « idee » (IA gratuite indisponible la veille). Lancé au début de chaque nuit."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'studio'))
import write_stall
p = ROOT / 'machine/semaine.json'
if p.exists():
    s = json.loads(p.read_text())
    for v in s['videos']:
        if v['statut'] == 'idee' and v.get('essais', 0) < 4:
            v['essais'] = v.get('essais', 0) + 1
            try:
                write_stall.main(v['idee'], v['id'], v['day']); v['statut'] = 'script'; v.pop('erreur', None)
            except Exception as e:
                v['erreur'] = f"script : {e}"[:300]
            print(v['id'], v['statut'])
    p.write_text(json.dumps(s, ensure_ascii=False, indent=1))
