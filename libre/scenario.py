"""Remise en forme d'un film écrit par l'IA : on répare au lieu de refuser. Seuls restent interdits : marques, vraies personnes, fausses promesses halal."""
import re, json, copy
import film as M
from plats import PLATS
VOIX = {  # voix : (Gemini, voix de secours, description)
 'jeune_homme': ('Fenrir', 'yusuf', 'a young man, funny, stubborn and expressive'), 'jeune_femme': ('Zephyr', 'amira', 'a young woman, calm, kind and confident'),
 'femme_vive': ('Leda', 'femme', 'a lively young woman'), 'homme_pose': ('Charon', 'homme', 'a relaxed man in his thirties'), 'homme_energique': ('Puck', 'vendeur', 'an energetic, friendly man'),
 'grand_mere': ('Gacrux', 'obaachan', 'a cheerful, gentle grandmother'), 'grave': ('Algenib', 'homme', 'a man with a deep, gravelly voice'), 'douce': ('Achernar', 'amira', 'a soft-spoken gentle woman'), 'aigue': ('Laomedeia', 'femme', 'a small, high-pitched cartoon character'), 'narrateur': ('Iapetus', 'homme', 'a clear documentary narrator'), 'narratrice': ('Kore', 'amira', 'a clear, confident female narrator')}
DEFAUT = {'yusuf': 'jeune_homme', 'amira': 'jeune_femme', 'vendeur': 'homme_energique', 'obaachan': 'grand_mere', 'femme': 'femme_vive', 'homme': 'homme_pose', 'chat': 'aigue', 'renard': 'homme_energique', 'robot': 'grave'}
LANGUES = {'en': 'anglais', 'fr': 'français', 'ja': 'japonais', 'ar': 'arabe', 'es': 'espagnol', 'de': 'allemand', 'it': 'italien', 'pt': 'portugais', 'ko': 'coréen', 'zh': 'chinois', 'ru': 'russe', 'tr': 'turc', 'id': 'indonésien', 'hi': 'hindi', 'ur': 'ourdou', 'ms': 'malais'}
JA = r'[\u3040-\u30ff\u4e00-\u9fff]'
MARQUES = r'7-?eleven|seven eleven|family ?mart|\blawson\b|ministop|starbucks|mcdonald|ichiran|セブンイレブン|ファミリーマート|ファミマ|ローソン'
FAUX_HALAL = r'\b(100 ?% halal|guaranteed halal|garanti halal|halal garanti)\b'
net = lambda i: re.sub(r'[^a-z0-9]', '', str(i).lower())[:24]
def secondes(t, langue='en'):
    j = len(re.findall(JA, t)); return .35 + j / 6.6 + len(re.findall(r"[^\W\d_]+['’]?\w*|\d+", re.sub(JA, '', t))) / 2.7
def duree(f): return .5 + sum(secondes(p.get('texte') or '', p.get('langue')) + .2 if p.get('texte') else min(12, max(.8, float(p.get('duree') or 2))) for s in f['scenes'] for p in s['plans']) + {'halal': 4.2, '': .5}.get(f.get('fin') or '', 2.6)
def proche(v, l, d):
    v = str(v or '').strip().lower().replace(' ', '_').replace('é', 'e'); return v if v in l else d
def repare(f):
    """Renvoie (film réparé, ce qui manque vraiment)."""
    f = copy.deepcopy(f); manque = []; f['style'] = proche(f.get('style'), M.STYLES, 'semi3d'); f['format'] = proche(f.get('format'), M.FORMATS, 'vertical'); f['style_texte'] = proche(f.get('style_texte'), ('boite', 'mots', 'aucun'), 'boite')
    f['intro'] = proche(f.get('intro'), M.intros.INTROS, 'titre'); f['camera'] = proche(f.get('camera'), M.intros.CAMERAS, 'classique'); f['id'] = net(f['id']); D = M.decors(f['id']); P = []; vus = {}
    for p in f.get('personnages') or []:
        i = net(p.get('id') or p.get('nom') or 'perso'); vus[p.get('id')] = i
        if any(x['id'] == i for x in P): continue
        m = p.get('modele') or (i if i in DEFAUT else 'humain'); m = m if m in DEFAUT or m == 'humain' else 'humain'
        q = {k: v for k, v in p.items() if v not in (None, '', False)}; q.update(id=i, modele=m, voix=p.get('voix') if p.get('voix') in VOIX else DEFAUT.get(m, 'jeune_femme' if p.get('femme') or p.get('hijab') else 'jeune_homme'))
        if m in ('yusuf', 'amira') and not p.get('change'): q = {k: v for k, v in q.items() if k in ('id', 'nom', 'modele', 'voix')}   # le look de la série ne bouge pas tout seul
        for k in ('peau', 'cheveux', 'haut', 'bas', 'hijab', 'interieur', 'cravate', 'tablier', 'sac', 'chaussures', 'couvre_couleur'):
            if k in q and not re.fullmatch(r'#[0-9a-fA-F]{6}', str(q[k])): q.pop(k)
        P.append(q)
    f['personnages'] = P; ids = {p['id'] for p in P}; S = []
    for s in f.get('scenes') or []:
        l = net(s.get('lieu')); s['lieu'] = l
        if l not in D: manque.append(f'le décor « {l} » n\'existe pas encore')
        A = []; pris = set()
        parle = [vus.get(p.get('qui'), net(p.get('qui') or '')) for p in s.get('plans') or []]
        for a in (s.get('acteurs') or []) + [dict(id=q) for q in dict.fromkeys(parle) if q]:
            i = vus.get(a.get('id'), net(a.get('id') or ''))
            if i not in ids or any(x['id'] == i for x in A): continue
            pl = a.get('place') if a.get('place') in M.PLACES and a.get('place') not in pris else next((x for x in M.PLACES if x not in pris and x != 'comptoir'), None)
            if not pl: continue
            pris.add(pl); A.append(dict(a, id=i, place=pl))
        s['acteurs'] = A; s['particules'] = proche(s.get('particules') if s.get('particules') is not None else (D.get(l) or {}).get('particules'), M.PARTICULES, ''); s['moment'] = proche(s.get('moment'), M.MOMENTS, ''); s['ambiance'] = s.get('ambiance') if s.get('ambiance') in ('rue', 'konbini', 'cuisine', 'aucune') else ''; Q = []
        for p in s.get('plans') or []:
            q = vus.get(p.get('qui'), net(p.get('qui') or '')); p['qui'] = q if q in ids else ''; p['vers'] = vus.get(p.get('vers'), net(p.get('vers') or ''))
            p['texte'] = str(p.get('texte') or '').strip(); t = p['texte']
            if t and p.get('langue') == 'ja' and not re.search(JA, t): manque.append(f'écris cette réplique japonaise en kanji et kana : « {t[:60]} »')
            if t and p.get('langue') == 'ar' and not re.search(r'[\u0600-\u06ff]', t): manque.append(f'écris cette réplique arabe en écriture arabe : « {t[:60]} »')
            p['langue'] = 'ja' if re.search(JA, t) and p.get('langue') != 'zh' else p.get('langue') if p.get('langue') in LANGUES and p.get('langue') != 'ja' else 'en'
            tr = p.get('trad') or {}; p['trad'] = {k: v for k, v in ((x.get('langue'), x.get('texte')) for x in tr) if k and v} if isinstance(tr, list) else {k: v for k, v in tr.items() if v}
            p['geste'] = proche(p.get('geste'), M.GESTES, 'parle' if t else ''); p['cadrage'] = proche(p.get('cadrage'), M.CADRAGES, ''); p['effet'] = proche(p.get('effet'), M.EFFETS, ''); p['son'] = proche(p.get('son'), M.SONS, ''); p['jeu'] = proche(p.get('jeu'), M.EX, 'friendly')
            o = str(p.get('objet') or '').strip(); p['objet'] = o if o in PLATS or o == 'carte' else o[:8] if o and not re.search(r'[A-Za-z0-9]', o) else ''
            if t or p['qui'] or p.get('ecran') or p.get('duree') or p.get('action'): Q.append(p)
        s['plans'] = Q
        if Q: S.append(s)
    f['scenes'] = S; L = [k for k in f.get('sous_titres') or [] if k in LANGUES]; f['sous_titres'] = L[:3]
    if not S: manque.append('le film est vide')
    c = f.get('carte') or {}
    if c.get('type') == 'phrase':
        c['jp'] = [x for x in c.get('jp') or [] if x][:4]; c['jp2'] = [x for x in c.get('jp2') or [] if x][:3]
        if not c['jp']: c = {}
    f['carte'] = c; tout = json.dumps({k: v for k, v in f.items() if k not in ('discussion', 'prompt')}, ensure_ascii=False)
    if m := re.search(MARQUES, tout, re.I): manque.append(f'marque à remplacer par un nom inventé : {m.group(0)}')
    if m := re.search(FAUX_HALAL, tout, re.I): manque.append(f'promesse à retirer : « {m.group(0)} »')
    return f, manque
def depuis_episode(e):
    """Un épisode du mode série devient un film libre, pour pouvoir le corriger en discutant."""
    R = e['repliques']; P = ['yusuf', 'amira'] + [q for q in dict.fromkeys(r['qui'] for r in R) if q not in ('yusuf', 'amira')]; pl = {'yusuf': 'gauche', 'amira': 'centre', 'vendeur': 'comptoir', 'obaachan': 'comptoir', 'homme': 'fond1', 'femme': 'fond2'}; m = next((q for q in P if pl[q] == 'comptoir'), 'vendeur')
    X = [dict(qui=r['qui'], texte=r['texte'], langue='ja' if re.search(JA, r['texte']) else 'en', trad={k: r.get(k) for k in ('en', 'fr', 'ar') if r.get(k)}, jeu=r.get('jeu'), geste={'carte': 'montre', 'service': 'donne', 'mange': 'mange'}.get(r.get('action'), 'parle'), objet={'carte': 'carte', 'service': e['plat'], 'mange': e['plat']}.get(r.get('action'), ''), vers={'carte': m, 'service': 'yusuf'}.get(r.get('action'), '')) for r in R]
    return dict(id=e['id'], titre=e['accroche'].split('|')[0], accroche=e['accroche'], jour=e.get('jour'), prompt=e.get('idee', ''), style='semi3d', format='vertical', style_texte='boite', sous_titres=['en', 'fr', 'ar'], personnages=[dict(id=q, nom=q.capitalize(), modele=q) for q in P], scenes=[dict(lieu=e['lieu'], acteurs=[dict(id=q, place=pl[q]) for q in P], plans=X)], carte=e.get('carte'), fin='halal', legende=e.get('legende', ''), hashtags=e.get('hashtags', []))
