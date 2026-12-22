"""Vérifie un scénario avant fabrication. Usage : python controle.py episodes/x.json"""
import json, re, sys
from persos import PERSOS, MARCHANDS, CLIENTS, JAPONAIS
from plats import PLATS
from decors import DECORS
ACTIONS = ['rien', 'carte', 'service', 'mange']; DUREES = [30, 45, 60]
JEUX = ['neutral', 'happy', 'talk', 'grin', 'laugh', 'jealous', 'longing', 'skeptic', 'surprised', 'worried', 'smug', 'delight', 'friendly', 'stern']
JA = r'[\u3040-\u30ff\u4e00-\u9fff]'
MARQUES = r'7-?eleven|seven eleven|family ?mart|lawson|ministop|starbucks|mcdonald|ichiran|セブン|ファミリーマート|ファミマ|ローソン'
INTERDIT = r'\b(promo code|discount code|code promo|% off)\b|\b(100% halal|guaranteed halal|certified halal)\b'
def secondes(r):
    t = r.get('texte', ''); j = len(re.findall(JA, t)); return .3 + j / 6.6 + len(re.findall(r"[A-Za-z0-9']+", t)) / 2.9
def total(ep): return sum(secondes(r) + {'carte': .5 + 2.1, 'service': .3, 'mange': 1.2}.get(r.get('action'), 0) + .15 for r in ep.get('repliques', [])) + 4.2
def verifie(ep):
    e = []; R = ep.get('repliques') or []; d = ep.get('duree', 45)
    if ep.get('lieu') not in DECORS: e.append('lieu inconnu : ' + ', '.join(DECORS))
    elif ep.get('plat') not in DECORS[ep['lieu']]['plats']: e.append(f"plat : pour ce lieu, choisir {', '.join(DECORS[ep['lieu']]['plats'])}")
    if not 5 <= len(R) <= 16: e.append(f'il faut 5 à 16 répliques (ici {len(R)})')
    pos = {}
    for i, r in enumerate(R, 1):
        q, t, a = r.get('qui'), r.get('texte', '').strip(), r.get('action', 'rien'); ja = bool(re.search(JA, t)); r['langue'] = 'ja' if ja else 'en'
        if q not in PERSOS: e.append(f'réplique {i} : personnage inconnu'); continue
        if not t: e.append(f'réplique {i} : texte vide')
        if q in JAPONAIS and not ja: e.append(f'réplique {i} : {q} parle japonais')
        if ja and re.search(r'[A-Za-z]{3,}', t): e.append(f'réplique {i} : ne mélange pas japonais et anglais dans la même réplique')
        if not (r.get('en') or not ja): e.append(f'réplique {i} : il manque la traduction « en »')
        if not ja and not (r.get('fr') and r.get('ar')): e.append(f'réplique {i} : il manque « fr » ou « ar »')
        if not ja and len(re.findall(r"[\w']+", t)) > 22: e.append(f'réplique {i} trop longue (22 mots maximum)')
        if ja and len(t) > 48: e.append(f'réplique {i} trop longue (48 caractères maximum)')
        if r.get('jeu') not in JEUX: e.append(f'réplique {i} : jeu inconnu')
        if a not in ACTIONS: e.append(f'réplique {i} : action inconnue')
        elif a != 'rien':
            if a in pos: e.append(f'action {a} utilisée deux fois')
            pos[a] = i
            if {'carte': q != 'amira', 'service': q not in MARCHANDS, 'mange': q != 'yusuf'}[a]: e.append(f"action {a} : carte = amira, service = marchand, mange = yusuf")
    if len({r.get('qui') for r in R} & set(MARCHANDS)) != 1: e.append('il faut exactement un marchand : vendeur OU obaachan')
    if not {'yusuf', 'amira'} <= {r.get('qui') for r in R}: e.append('yusuf et amira doivent parler')
    if R and R[0].get('langue') != 'ja': e.append('la première réplique est en japonais (un client ou le marchand)')
    if R and R[-1].get('qui') != 'amira': e.append("la dernière réplique est d'amira")
    if [k for k in ('carte', 'service', 'mange') if k in pos] != sorted(pos, key=pos.get): e.append('ordre des actions : carte, puis service, puis mange')
    if 'carte' not in pos: e.append('amira doit montrer une carte (action carte, réplique « どうぞ。 »)')
    elif pos['carte'] < len(R) and R[pos['carte']].get('qui') not in MARCHANDS: e.append('juste après la carte, le marchand répond')
    if 'mange' in pos and 'service' not in pos: e.append('action mange : il faut un service avant')
    if 'mange' in pos and not R[pos['mange'] - 1]['texte'].lower().startswith('bismillah'): e.append('la réplique mange commence par « Bismillah »')
    c = ep.get('carte') or {}
    if c.get('type') not in ('halal', 'phrase'): e.append('carte.type : halal ou phrase')
    if c.get('type') == 'phrase' and (not 1 <= len(c.get('jp') or []) <= 4 or max(map(len, c['jp'])) > 13 or not c.get('en')): e.append('carte phrase : jp = 1 à 4 lignes de 13 caractères maximum, et en')
    tout = json.dumps(ep, ensure_ascii=False)
    if m := re.search(MARQUES, tout, re.I): e.append(f'marque interdite : {m.group(0)}')
    if m := re.search(INTERDIT, tout, re.I): e.append(f'interdit : « {m.group(0)} »')
    g = (ep.get('accroche') or '').split('|')
    if len(g) != 2 or not g[0] or len(g[0]) > 20 or len(g[1]) > 28: e.append('accroche : « TITRE EN MAJUSCULES|sous-titre », 20 puis 28 caractères maximum')
    s = total(ep)
    if d in DUREES and not d * .82 <= s <= d * 1.15: e.append(f"durée estimée {s:.0f} s, il en faut environ {d} : {'rallonge' if s < d else 'raccourcis'} le dialogue")
    return e
if __name__ == '__main__':
    ep = json.load(open(sys.argv[1])); e = verifie(ep)
    for x in e: print('::error::' + x)
    print(f'Scénario conforme, {total(ep):.0f} s estimées.' if not e else f'{len(e)} point(s) à corriger dans {sys.argv[1]}'); sys.exit(bool(e))
