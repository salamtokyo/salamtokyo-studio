"""Catalogue du studio (décors, styles, formats d'image : lus dans libre/, jamais modifiés ici),
listes d'intros, de formats et de scénarios de la machine, et règle anti-répétition.
python machine/variete.py  → affiche le catalogue et vérifie semaine.json contre l'historique."""
import glob, json, os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
HIST = ROOT / 'machine/historique.json'

def catalogue():
    """Décors fabriqués par le studio (E-COMMERCE VIDEO en ajoute dans libre/decors/), styles et cadrages."""
    decors = {}
    for f in sorted(glob.glob(str(ROOT / 'libre/decors/*.json'))):
        try: d = json.load(open(f)); decors[pathlib.Path(f).stem] = d.get('nom') or pathlib.Path(f).stem
        except Exception: pass
    src = (ROOT / 'libre/film.py').read_text()
    styles = dict(re.findall(r"'(\w+)': '([^']+)'", re.search(r'STYLES = \{(.*?)\}\n', src).group(1)))
    cadrages = re.findall(r"'(\w+)': \(\d+, \d+\)", re.search(r'FORMATS = \{(.*?)\}\n', src).group(1))
    return {"decors": decors, "styles": styles, "cadrages": cadrages}

INTROS = {
    "gaffe": "la gaffe de Yusuf se voit dès la 1re image, titre par-dessus, compris sans le son (recette du 26/12)",
    "faux_depart": "Yusuf, sûr de lui, annonce que c'est facile, et ça rate dès la 2e seconde",
    "question_camera": "Amira regarde la caméra et pose une question directe au spectateur",
    "fin_dabord": "on montre d'abord la fin (le moment drôle ou réussi), puis « 30 secondes plus tôt… »",
    "mot_japonais": "un seul kanji ou mot japonais en très grand, avec sa lecture, puis la scène",
    "chiffre_choc": "un chiffre ou une phrase-choc en gros à l'écran, puis la scène",
    "texte_seul": "un carton texte seul (« Don't do this in Tokyo ») une seconde, puis la scène",
    "avant_apres": "écran coupé en deux : ce que tout le monde fait / ce qu'on fait nous",
    "silence_reaction": "une seconde de silence et d'ambiance, puis la réaction exagérée de Yusuf",
    # Déjà utilisées sur le compte, à ne pas reprendre tant qu'elles sont dans l'historique récent :
    "ami_type": "« That one friend who… »",
    "day_x": "couverture « Day X in Tokyo » + titre",
    "passant_japonais": "un passant japonais parle d'abord, puis la couverture « Day X in Tokyo… »",
}
FORMATS = {"sketch": "petite histoire dialoguée", "liste": "3 choses, numérotées à l'écran", "tuto": "pas à pas, Amira explique",
           "pov": "« POV: … », vu par le spectateur", "mini_doc": "voix off d'Amira sur des plans du lieu"}
SCENARIOS = ["priere", "transport", "quartier", "hotel", "erreur", "budget", "culture", "drole", "ramadan", "cerisiers", "nourriture"]
FENETRE = {"decor": 3, "intro": 3, "scenario": 3}   # on refuse ce qui reprend une des 3 dernières vidéos

def historique():
    return json.loads(HIST.read_text()) if HIST.exists() else {"videos": []}

def refus(v, avant):
    """Raisons de refuser la vidéo v, au vu des vidéos publiées ou prévues juste avant (liste du plus ancien au plus récent)."""
    r = []
    if v.get('decor') == 'shotengai': return ["shotengai mis de côté (décision du 25/12)"]
    meme_jour = [x for x in avant if x.get('id') != v.get('id') and x.get('date') and x.get('date') == v.get('date') and x.get('scenario') and x.get('scenario') == v.get('scenario')]
    if meme_jour: r.append(f"thème « {v['scenario']} » déjà publié le même jour ({meme_jour[0].get('id')}) — règle du 27/12")
    if v.get('exception'): return r                    # recette imposée par Abdelmadjid : on ne bloque que le shotengai et le même thème le même jour
    for champ, n in FENETRE.items():
        recents = [x.get(champ) for x in avant[-n:]]
        if v.get(champ) and v.get(champ) in recents:
            r.append(f"{champ} « {v[champ]} » déjà dans les {n} dernières vidéos")
    return r

def verifier(sem=None):
    h = [x for x in historique()['videos'] if x.get('publie')]
    sem = sem or json.loads((ROOT / 'machine/semaine.json').read_text())
    suite = sorted([v for v in sem['videos'] if v.get('statut') not in ('refuse', 'annule', 'remplace', 'refuse_regle')], key=lambda v: v.get('date') or '9999')
    avant, ok = list(h), True
    for v in suite:
        r = refus(v, avant)
        if r: ok = False; print('REFUS', v['id'], v['date'], ' ; '.join(r))
        avant.append(v)
    return ok

if __name__ == '__main__':
    print(json.dumps(catalogue(), ensure_ascii=False, indent=1))
    print('semaine conforme' if verifier() else 'semaine NON conforme')
