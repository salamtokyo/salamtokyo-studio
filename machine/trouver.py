"""Étapes 1 à 3 du reel + Learn : bilan de nos Reels, leçons, recherche de ce qui marche ailleurs,
accroches, stratégie de la semaine (avec remakes du gagnant), puis 7 scripts écrits et relus.
Sortie : machine/semaine.json (la file d'attente) + episodes/<id>.json + machine/lecons.md + résumé du run."""
import datetime as dt, glob, json, os, pathlib, statistics, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'studio'))
from llm import chat, chat_json
import write_stall
CFG = json.loads((ROOT / 'machine/config.json').read_text())
SEM = ROOT / 'machine/semaine.json'
LECONS = ROOT / 'machine/lecons.md'
RES = []  # lignes du résumé lisible

def resume(t):
    RES.append(t); print(t)

def apify(comptes, n):
    tok = os.environ.get('APIFY_TOKEN')
    if not tok:
        return None
    req = urllib.request.Request(
        'https://api.apify.com/v2/acts/apify~instagram-reel-scraper/run-sync-get-dataset-items',
        data=json.dumps({"username": comptes, "resultsLimit": n}).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + tok})
    try:
        items = json.load(urllib.request.urlopen(req, timeout=600))
    except Exception as e:
        resume(f"- Apify indisponible : {e}"); return None
    out = []
    for it in items:
        if not isinstance(it, dict) or it.get('error'):
            continue
        out.append({"compte": it.get('ownerUsername'), "url": it.get('url'), "date": (it.get('timestamp') or '')[:10],
                    "vues": it.get('videoPlayCount') or it.get('videoViewCount') or 0,
                    "likes": it.get('likesCount') or 0, "commentaires": it.get('commentsCount') or 0,
                    "duree": it.get('videoDuration'), "legende": (it.get('caption') or '')[:400]})
    return out

def recherche_web():
    """Secours sans Apify : Gemini avec recherche Google (gratuit) sur les sujets qui marchent en ce moment."""
    key = os.environ.get('GEMINI_API_KEY')
    if not key:
        return ''
    q = ("Cherche sur le web ce qui fait des vues en ce moment dans les Reels/TikTok de voyage au Japon pour musulmans "
         "(halal à Tokyo, prière, ramadan au Japon, sakura, konbini). Donne 10 sujets concrets qui ont fait beaucoup de vues "
         "ces 60 derniers jours, avec l'accroche utilisée et pourquoi ça marche. Sois factuel, pas d'invention.")
    body = {"contents": [{"parts": [{"text": q}]}], "tools": [{"google_search": {}}]}
    for m in ('gemini-flash-latest', 'gemini-2.5-flash'):
        try:
            req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}',
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=180))
            return ''.join(p.get('text', '') for p in r['candidates'][0]['content']['parts'])
        except Exception as e:
            last = e
    resume(f"- Recherche web indisponible : {last}"); return ''

def bilan(nous):
    """Learn : score de chaque Reel (vues + commentaires, car « HALAL » en commentaire = intention d'achat), gagnant, leçons."""
    if not nous:
        resume("- Bilan : pas de chiffres sur nos Reels (ajoute APIFY_TOKEN pour l'activer)."); return None, ''
    for r in nous:
        r['score'] = r['vues'] + 50 * r['commentaires']
    nous.sort(key=lambda r: -r['score'])
    med = statistics.median([r['score'] for r in nous]) or 1
    gagnant = nous[0] if nous[0]['score'] >= 2 * med else None
    resume(f"- Nos {len(nous)} derniers Reels : médiane {int(statistics.median([r['vues'] for r in nous]))} vues. "
           f"Meilleur : {nous[0]['vues']} vues, {nous[0]['commentaires']} commentaires ({nous[0]['url']})."
           + (" → remake prévu." if gagnant else ""))
    anciennes = LECONS.read_text() if LECONS.exists() else ''
    lecon = chat("Tu es l'analyste d'un compte Instagram. Compare nos meilleurs et nos moins bons Reels et écris 3 leçons "
                 "courtes et concrètes (une par ligne, commençant par « - »), en français, sur ce qui fait venir des vues ET "
                 "des commentaires HALAL (intention d'achat du guide). Ne répète pas une leçon déjà écrite.",
                 "Leçons déjà écrites :\n" + anciennes[-3000:] + "\n\nNos Reels (du meilleur au moins bon) :\n"
                 + json.dumps([{k: r[k] for k in ('vues', 'commentaires', 'date', 'legende')} for r in nous], ensure_ascii=False),
                 temperature=0.3)
    lignes = [l for l in lecon.splitlines() if l.strip().startswith('-')][:3]
    if lignes:
        txt = anciennes.rstrip() + f"\n\n## {dt.date.today():%d/%m/%Y}\n" + "\n".join(lignes) + "\n"
        # on garde les 12 dernières semaines
        blocs = txt.split('\n## ')
        LECONS.write_text(blocs[0].rstrip() + '\n' + ''.join('\n## ' + b for b in blocs[1:][-12:]))
        resume("- Leçons de la semaine :\n" + "\n".join(lignes))
    return gagnant, LECONS.read_text() if LECONS.exists() else ''

def prochain_jour():
    days = []
    for f in glob.glob(str(ROOT / 'episodes/*.json')):
        try:
            d = json.load(open(f)).get('day')
            if isinstance(d, int) and d < 200: days.append(d)
        except Exception:
            pass
    return max(days + [10]) + 1

def main():
    file = json.loads(SEM.read_text()) if SEM.exists() else {"videos": []}
    nous = apify([CFG['notre_compte']], 20)
    gagnant, lecons = bilan(nous)
    eux = apify(CFG['comptes_a_etudier'], CFG['reels_par_compte']) or []
    eux = sorted([r for r in eux if r['vues']], key=lambda r: -r['vues'])[:25]
    web = '' if eux else recherche_web()
    resume(f"- Recherche : {len(eux)} Reels qui marchent chez les autres" + (" (Apify)" if eux else " ; secours : recherche web Gemini"))
    deja = [v['idee'] for v in file['videos']][-40:]
    n = CFG['videos_par_semaine']
    lundi = dt.date.today() + dt.timedelta(days=(7 - dt.date.today().weekday()) % 7 or 7)
    sys_strat = ("Tu es le stratège du compte Instagram/TikTok « Salam Tokyo » (guide payant pour voyageurs musulmans à Tokyo, "
                 "le spectateur commente HALAL pour recevoir la Halal Card gratuite, puis reçoit le lien du guide). "
                 "Objectif : des vues ET des commentaires HALAL. Format imposé : « stand du shotengai » (Yusuf et Amira devant un "
                 "stand ; aliments possibles : taiyaki, senbei, dango, onigiri ; marchand obaachan ou vendor ; carte phrase ou halal). "
                 f"Propose exactement {n} épisodes. Chaque idée tient en une phrase et contient un risque halal vrai et précis, un "
                 "PRIS UNIQUEMENT dans cette liste de risques vérifiés (n'en invente pas, n'exagère pas : « parfois » / « peut », jamais « souvent ») : "
                 + " | ".join(f"{k} : {v}" for k, v in write_stall.FOODS.items()) + ". Rien de débattu entre savants (ex. cochenille). Un "
                 "moment réel du quotidien japonais, et une accroche de 3 lignes forte dès la 1re seconde. Varie les aliments, "
                 "les marchands, les cartes, les accroches. Pas de doublon avec les idées déjà faites. "
                 + ("Le gagnant ci-dessous a beaucoup mieux marché que les autres : 2 des épisodes sont des REMAKES de son sujet "
                    "avec une accroche différente. " if gagnant else "")
                 + "Réponds UNIQUEMENT en JSON : {\"episodes\":[{\"idee\":\"...\",\"accroche\":\"3 lignes EN ANGLAIS séparées par /\","
                 "\"pourquoi\":\"en une phrase, ce qui doit faire des vues et des commentaires\",\"remake\":true|false}]}")
    entree = ("Leçons de nos Reels :\n" + lecons[-3000:] + "\n\nGagnant à refaire :\n" + json.dumps(gagnant, ensure_ascii=False)
              + "\n\nCe qui marche chez les autres (vues, légende) :\n"
              + json.dumps([{k: r[k] for k in ('compte', 'vues', 'commentaires', 'legende')} for r in eux], ensure_ascii=False)
              + ("\n\nRecherche web :\n" + web[:6000] if web else '')
              + "\n\nIdées déjà faites (à ne pas refaire) :\n" + "\n".join(deja)
              + f"\n\nPériode de publication : semaine du {lundi:%d/%m/%Y}. Le ramadan 2027 commence vers le 08/02 ; la saison des cerisiers fin mars.")
    plan = chat_json(sys_strat, entree, temperature=0.9)['episodes'][:n]
    jour = prochain_jour()
    stamp = f"{dt.date.today():%y%m%d}"
    for i, e in enumerate(plan):
        eid = f"m{stamp}{i + 1}"
        date = lundi + dt.timedelta(days=i)
        v = {"id": eid, "day": jour + i, "date": f"{date:%Y-%m-%d}", "idee": e['idee'], "accroche": e.get('accroche', ''),
             "pourquoi": e.get('pourquoi', ''), "remake": bool(e.get('remake')), "statut": "idee"}
        try:
            write_stall.main(e['idee'], eid, jour + i)
            v['statut'] = 'script'
        except Exception as err:
            v['erreur'] = f"script : {err}"[:300]
        file['videos'].append(v)
        resume(f"- {date:%a %d/%m} · {eid} · {v['statut']} · {e['idee']}")
    file['maj'] = dt.datetime.utcnow().isoformat(timespec='seconds') + 'Z'
    SEM.write_text(json.dumps(file, ensure_ascii=False, indent=1))
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s:
        open(s, 'a').write("# Semaine préparée\n\n" + "\n".join(RES) + "\n\nLes vidéos se fabriquent ensuite toutes seules (3 par jour). "
                           "Tu valides sur salamtokyo.com/salamtokyo-studio/machine/\n")

if __name__ == '__main__':
    main()
