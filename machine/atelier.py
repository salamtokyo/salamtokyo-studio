"""Relie la machine à l'Atelier libre du studio (E-COMMERCE VIDEO y fabrique les décors ; la machine ne touche pas à libre/).
python machine/atelier.py lancer   → envoie à l'Atelier les vidéos « a_fabriquer » (règle anti-répétition vérifiée avant)
python machine/atelier.py finir    → pour chaque vidéo « en_fabrication » dont out/<id>.mp4 existe : contrôle + légende → « a_valider »"""
import json, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'machine'))
import variete
SEM = ROOT / 'machine/semaine.json'

def lancer(limite=2):
    import datetime as dt
    from zoneinfo import ZoneInfo
    aujourdhui = dt.datetime.now(ZoneInfo('America/Los_Angeles')).date().isoformat()   # le quota gratuit des voix repart à minuit en Californie (9 h à Paris)
    s = json.loads(SEM.read_text())
    h = [x for x in variete.historique()['videos'] if x.get('publie')]
    avant = list(h); n = sum(1 for x in s['videos'] if x.get('lance_le') == aujourdhui)   # 2 vidéos par jour (demande du 26/12)
    for v in sorted([x for x in s['videos'] if x.get('statut') not in ('refuse', 'annule')], key=lambda x: x['date']):
        if v.get('statut') == 'a_corriger' and n < limite:      # correction demandée par Abdelmadjid sur une vidéo déjà faite
            subprocess.run(['gh', 'workflow', 'run', 'atelier.yml', '-f', f"id={v['id']}", '-f', 'etape=corriger', '-f', f"message={v['correction']}",
                            '-f', f"reglages={json.dumps(dict(v['reglages'], direct=True), ensure_ascii=False)}"], check=True)
            v['statut'] = 'en_fabrication'; v['lance_le'] = aujourdhui; v['incruste'] = False; n += 1; print('correction lancée', v['id'])
        elif v.get('statut') == 'a_fabriquer' and n < limite:
            r = variete.refus(v, avant)
            if r:
                v['statut'] = 'refuse_regle'; v['refus'] = ' ; '.join(r); print('refusé', v['id'], r)
            else:
                etape = 'ecrire'
                if v.get('refaire_voix'):                      # garder le film, refaire seulement les voix habituelles
                    subprocess.run(f"git rm -q -r --ignore-unmatch projets/{v['id']}/voix out/{v['id']}.mp4", shell=True); etape = 'fabriquer'; v['refaire_voix'] = False
                cmd = ['gh', 'workflow', 'run', 'atelier.yml', '-f', f"id={v['id']}", '-f', f'etape={etape}',
                       '-f', f"message={v['message']}", '-f', f"reglages={json.dumps(v['reglages'], ensure_ascii=False)}"]
                subprocess.run(cmd, check=True); v['statut'] = 'en_fabrication'; v['lance_le'] = aujourdhui; v['incruste'] = False; n += 1; print('lancé', v['id'], etape)
        avant.append(v)
    SEM.write_text(json.dumps(s, ensure_ascii=False, indent=1))

def finir():
    s = json.loads(SEM.read_text())
    for v in s['videos']:
        if v.get('statut') == 'en_fabrication' and (ROOT / f"out/{v['id']}.mp4").exists():
            fin_studio = json.loads((ROOT / f"projets/{v['id']}/film.json").read_text()).get('fin') == 'halal'
            if not fin_studio: v['incruste'] = v['outro_faite'] = True   # depuis le 27/12 : capture et outro animée sont dans le film lui-même
            if v.get('page') and not v.get('incruste'):          # vraie page du guide ou vraie Halal Card avant la fin
                r = subprocess.run([sys.executable, str(ROOT / 'machine/incruster.py'), v['id'], v['page']])
                v['incruste'] = r.returncode == 0
            if not v.get('outro_faite') and v['id'][0] in 'xyz':     # ancien montage (films avec le carton du studio)
                r = subprocess.run([sys.executable, str(ROOT / 'machine/outro.py'), v['id']])
                v['outro_faite'] = r.returncode == 0
            SEM.write_text(json.dumps(s, ensure_ascii=False, indent=1))
            subprocess.run([sys.executable, str(ROOT / 'machine/apres.py'), v['id']], check=False)
            s = json.loads(SEM.read_text())
    SEM.write_text(json.dumps(s, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    {'lancer': lancer, 'finir': finir}[sys.argv[1]]()
