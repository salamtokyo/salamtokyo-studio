"""Machine 1 (jeudi) : mesure → règle de décision → 7 vidéos toutes différentes → envoyées à l'Atelier par Machine 2.
Règle de décision (machine/tableau.md) : on compare chaque valeur (un décor, une intro, un format, un style, un scénario)
à la médiane du compte sur ses vidéos : score = moitié vues, moitié rétention (durée moyenne regardée / durée).
- moins de 2 vidéos : « à tester » (poids 1,5 : on l'essaie en priorité) ;
- score ≥ 1,2 : « garder » (poids 2) ;
- score ≤ 0,8 après au moins 3 vidéos : « arrêter » (poids 0 pendant 4 semaines) ;
- sinon : « en test » (poids 1).
Les règles anti-répétition (variete.FENETRE) passent avant les poids."""
import datetime as dt, json, os, pathlib, random, statistics, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'machine')); sys.path.insert(0, str(ROOT / 'studio'))
import variete
from llm import chat_json
CFG = json.loads((ROOT / 'machine/config.json').read_text())
SEM = ROOT / 'machine/semaine.json'
CHAMPS = ('decor', 'intro', 'format', 'style', 'scenario')

def mesurer():
    """Met à jour vues, durée moyenne regardée et rétention des vidéos publiées, via l'API Buffer (lecture seule)."""
    key = os.environ.get('BUFFER_API_KEY'); h = variete.historique()
    if not key: return h
    q = """query($i:PostsInput!){posts(input:$i,first:100){edges{node{id dueAt metrics{type value}
           assets{... on VideoAsset{video{durationMs}}}}}}}"""
    var = {"i": {"organizationId": CFG['buffer']['organisation'], "filter": {"channelIds": [CFG['buffer']['instagram']], "status": ["sent"]}}}
    try:
        req = urllib.request.Request('https://api.buffer.com', data=json.dumps({"query": q, "variables": var}).encode(),
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
        r = json.load(urllib.request.urlopen(req, timeout=60))
        nodes = {e['node']['id']: e['node'] for e in r['data']['posts']['edges']}
    except Exception as e:
        print('mesure Buffer indisponible :', e); return h
    for v in h['videos']:
        n = nodes.get((v.get('buffer') or {}).get('instagram'))
        if not n: continue
        m = {x['type']: x['value'] for x in n.get('metrics') or []}
        dur = next((a['video']['durationMs'] / 1000 for a in n.get('assets') or [] if a.get('video')), None)
        v['mesures'] = dict(vues=m.get('views'), duree_moyenne_s=m.get('averageTimeWatched'), duree_s=dur,
                            retention=round(m['averageTimeWatched'] / dur, 2) if dur and m.get('averageTimeWatched') else None,
                            partages=m.get('shares'), enregistrements=m.get('saves'), commentaires=m.get('comments'),
                            releve=dt.date.today().isoformat() + ' (Buffer)')
    variete.HIST.write_text(json.dumps(h, ensure_ascii=False, indent=1))
    return h

def decisions(h):
    vs = [v for v in h['videos'] if (v.get('mesures') or {}).get('vues')]
    if not vs: return {}
    mv = statistics.median(v['mesures']['vues'] for v in vs) or 1
    rets = [v['mesures']['retention'] for v in vs if v['mesures'].get('retention')]; mr = statistics.median(rets) if rets else None
    def score(v):
        s = v['mesures']['vues'] / mv
        if mr and v['mesures'].get('retention'): s = 0.5 * s + 0.5 * v['mesures']['retention'] / mr
        return s
    out = {}
    for c in CHAMPS:
        groupes = {}
        for v in vs: groupes.setdefault(v.get(c), []).append(score(v))
        for val, sc in groupes.items():
            if val is None: continue
            m = statistics.median(sc); n = len(sc)
            etat = 'à tester' if n < 2 else 'garder' if m >= 1.2 else 'arrêter' if (m <= 0.8 and n >= 3) else 'en test'
            out[(c, val)] = dict(n=n, score=round(m, 2), etat=etat)
    return out

POIDS = {'à tester': 1.5, 'garder': 2, 'en test': 1, 'arrêter': 0}

def tableau(dec):
    lignes = ["# Tableau de décision (mis à jour chaque jeudi par la machine)", "",
              "Score = moitié vues, moitié rétention, comparées à la médiane du compte (1 = dans la moyenne).", "",
              "| Critère | Valeur | Vidéos | Score | Décision |", "|---|---|---|---|---|"]
    for (c, v), d in sorted(dec.items()): lignes.append(f"| {c} | {v} | {d['n']} | {d['score']} | {d['etat']} |")
    (ROOT / 'machine/tableau.md').write_text('\n'.join(lignes) + '\n')

def choisir(n, debut, dec):
    cat = variete.catalogue()
    options = {'decor': [d for d in cat['decors'] if d != 'shotengai'], 'intro': [i for i in variete.INTROS if i not in ('ami_type', 'day_x', 'passant_japonais')],
               'format': list(variete.FORMATS), 'style': list(cat['styles']), 'scenario': variete.SCENARIOS}
    h = [x for x in variete.historique()['videos'] if x.get('publie')]
    s = json.loads(SEM.read_text()); prevues = sorted([v for v in s['videos'] if v.get('statut') not in ('refuse', 'annule', 'refuse_regle')], key=lambda v: v['date'])
    avant = h + prevues; plan = []
    for k in range(n):
        v = dict(date=(debut + dt.timedelta(days=k)).isoformat())
        for c in CHAMPS:
            pris_semaine = [p[c] for p in plan]
            cand = [o for o in options[c] if o not in pris_semaine or c in ('format', 'style') and len(set(pris_semaine)) >= len(options[c])]
            cand = [o for o in cand if not variete.refus({c: o}, avant)] or cand
            if c == 'scenario' and 'nourriture' in pris_semaine: cand = [o for o in cand if o != 'nourriture']
            poids = [POIDS[dec.get((c, o), {'etat': 'à tester'})['etat']] for o in cand]
            if not any(poids): poids = [1] * len(cand)
            v[c] = random.choices(cand, weights=poids)[0]
        plan.append(v); avant.append(v)
    return plan

def ecrire(v, lecons):
    cat = variete.catalogue()
    r = chat_json(
        "Tu écris un épisode court de la série Instagram « Salam Tokyo » (Yusuf, sûr de lui ; Amira, hijab rose, rapide, taquine ; touristes musulmans à Tokyo). "
        "Réponds en JSON : {\"titre\":\"3 à 5 mots EN MAJUSCULES\",\"accroche\":\"TITRE|sous-titre en anglais\",\"idee\":\"une phrase en français\","
        "\"message\":\"la demande complète pour le studio, en français, avec toutes les répliques écrites (anglais ; japonais pour les Japonais, avec sous-titre anglais)\"}. "
        "Règles : 30 à 35 secondes ; la 1re seconde suit exactement l'intro imposée ; faits vrais et prudents seulement ; "
        "si on parle de nourriture : seulement porc et alcool, sans aucun détail d'ingrédient ; Amira ne cite le guide que pour ce qu'il contient "
        "(mosquées et salles de prière, aéroports compris ; restaurants classés certifié / tenu par des musulmans / sans porc ; les kanji des étiquettes ; transports avec une carte et une appli ; phrases à montrer) ; "
        "pas de vraie marque ni de vraie personne, pas de prix du guide ni de code promo, pas de musique ; humour jamais sur la religion, le Japon ou l'accent ; "
        "dernière réplique d'Amira : « Get yours at salamtokyo.com! ».",
        json.dumps({"decor": f"{v['decor']} ({cat['decors'].get(v['decor'])})", "intro": f"{v['intro']} : {variete.INTROS[v['intro']]}",
                    "format": f"{v['format']} : {variete.FORMATS[v['format']]}", "style": v['style'], "scenario": v['scenario'],
                    "date": v['date'], "lecons": lecons[-2000:]}, ensure_ascii=False), temperature=0.9)
    return r

def main():
    h = mesurer(); dec = decisions(h); tableau(dec)
    lecons = (ROOT / 'machine/lecons.md').read_text() if (ROOT / 'machine/lecons.md').exists() else ''
    s = json.loads(SEM.read_text())
    dernier = max([dt.date.fromisoformat(v['date']) for v in s['videos'] if v.get('statut') not in ('refuse', 'annule', 'refuse_regle')] + [dt.date.today()])
    plan = choisir(CFG['videos_par_semaine'], dernier + dt.timedelta(days=1), dec)
    stamp = dt.date.today().strftime('%y%m%d'); resume = []
    for k, v in enumerate(plan):
        try: r = ecrire(v, lecons)
        except Exception as e: resume.append(f"- {v['date']} : écriture impossible ({e})"); continue
        v.update(id=f"w{stamp}{k + 1}", titre=r.get('titre'), accroche=r.get('accroche'), idee=r.get('idee'), statut='a_fabriquer', cadrage='vertical', moteur='atelier',
                 reglages=dict(style=v['style'], format='vertical', langue='en', duree=34, direct=True, fin='halal', lieu=v['decor'], texte='boite'),
                 message=r.get('message', ''))
        s['videos'].append(v); resume.append(f"- {v['date']} · {v['titre']} · {v['decor']} / {v['intro']} / {v['format']} / {v['style']} / {v['scenario']}")
    SEM.write_text(json.dumps(s, ensure_ascii=False, indent=1))
    if o := os.environ.get('GITHUB_STEP_SUMMARY'):
        open(o, 'a').write("# Semaine planifiée\n\n" + '\n'.join(resume) + "\n\n" + (ROOT / 'machine/tableau.md').read_text())

if __name__ == '__main__':
    main()
