"""Le réalisateur IA : une demande libre -> film complet, puis corrections par discussion.
Usage : python libre/realisateur.py ecrire|corriger|noter <id>   (MESSAGE et REGLAGES dans l'environnement)"""
import sys, os, json, re, time
import ecrire as X; from scenario import *; import film as M; from plats import PLATS
S = lambda d='': dict(type='string', **({'description': d} if d else {})); L = lambda t: dict(type='array', items=t); N = dict(type='number')
def O(**k): return dict(type='object', properties=k, required=list(k), additionalProperties=False)
PERSO = O(id=S(), nom=S(), modele=S(), change=dict(type='boolean'), voix=S(), taille=N, peau=S(), cheveux=S(), coupe=S(), hijab=S(), barbe=S(), couvre=S(), couvre_couleur=S(), lunettes=dict(type='boolean'), haut=S(), interieur=S(), bas=S(), robe=dict(type='boolean'), tablier=S(), cravate=S(), sac=S())
PLAN = O(qui=S(), texte=S(), langue=S(), trad=L(O(langue=S(), texte=S())), jeu=S(), geste=S(), objet=S(), vers=S(), autres=S(), cadrage=S(), effet=S(), son=S(), ecran=S(), duree=N, pause=N, prise=dict(type='integer'))
FILM = O(titre=S(), accroche=S(), style=S(), intro=S(), camera=S(), format=S(), style_texte=S(), sous_titres=L(S()), original=dict(type='boolean'), couleur_fond=S(), voix_narration=S(), personnages=L(PERSO), scenes=L(O(lieu=S(), moment=S(), particules=S(), ambiance=S(), acteurs=L(O(id=S(), place=S(), jeu=S(), assis=dict(type='boolean'))), plans=L(PLAN))), carte=O(type=S(), jp=L(S()), jp2=L(S()), en=S(), en2=S()), fin=S(), legende=S(), hashtags=L(S()))
SORTIE = O(reponse=S('Réponse courte en français à Abdelmadjid : ce que tu as fait, ce que tu as interprété'), a_construire=L(O(type=S('decor, personnage ou effet'), id=S(), description=S())), film=FILM)
def guide(i, f=None):
    D = M.decors(i); b = lambda d: '\n'.join(f'- {k} : {v}' for k, v in d.items())
    return f"""Tu es le réalisateur d'un studio de vidéos courtes. Abdelmadjid te décrit librement ce qu'il veut, comme à un collègue. Tu en fais un film complet au format JSON, fabriqué ensuite automatiquement en images et en voix.

# Règle n°1 : sa demande commande
Fais exactement ce qu'il décrit : thème, déroulé, personnages, lieux, langue, style, durée, répliques qu'il a écrites (garde-les mot pour mot). N'impose aucune structure, aucun sujet, aucune morale. Aucun rapport obligatoire avec la nourriture, le halal ou une carte. Ce qu'il n'a pas précisé, choisis-le toi-même, avec audace et des détails concrets. S'il demande quelque chose que le studio n'a pas (lieu, créature, machine, effet), mets-le dans "a_construire" avec une description visuelle précise et utilise son identifiant dans le film : un développeur le construira. Ne refuse pas, n'édulcore pas.
Dans "reponse", dis en 1 à 3 phrases simples ce que tu as fait, et signale honnêtement ce qui sera approximatif.

# Écrire bien
- Accroche dans les 2 premières secondes. Chaque plan apporte une information, un gag ou une émotion. Une chute. Un dialogue qui ne fait qu'expliquer est ennuyeux : trouve la situation, le malentendu, le détail drôle.
- Dialogue parlé, phrases courtes (moins de 22 mots par plan ; coupe une longue réplique en plusieurs plans). Chaque langue doit être exacte et naturelle, surtout le japonais (toujours en kanji et kana, jamais en rōmaji) et l'arabe (en écriture arabe). Écris les nombres comme on les dit.
- Varie les cadrages, les gestes et les jeux. Des plans sans parole sont possibles (texte vide, "duree" en secondes).
- Durée : si elle est libre, prends le temps que l'histoire demande, même plusieurs minutes. Repère : une phrase de 10 mots dure environ 4 secondes.

# Univers disponible (facultatif)
Série « Salam Tokyo » : Yusuf (jeune voyageur gourmand, drôle, de mauvaise foi) et Amira (calme, maligne, hijab rose), amis musulmans à Tokyo. Jamais de couple, jamais de moquerie de la religion, du Japon ou des Japonais. Utilise-les s'il parle d'eux, de la série ou de Tokyo sans autre précision ; sinon invente les personnages.

# Lieux existants
{b({k: v['description'] for k, v in D.items()})}
Pour tout autre lieu : identifiant court en minuscules, et une entrée "decor" dans a_construire (au moins 10 éléments visuels précis).

# Personnages
- modele : yusuf, amira, vendeur, obaachan, femme, homme (prêts : laisse leurs champs d'apparence vides, sauf s'il demande un changement ; deux inconnus ne doivent pas se ressembler, utilise humain pour les différencier), chat, renard, robot, ou humain avec apparence libre. Couleurs en #RRGGBB, chaîne vide si inutile.
- change : true seulement s'il demande explicitement de changer l'apparence d'un modèle prêt (sinon Yusuf et Amira gardent toujours leur look de la série).
- coupe : court, cote, bob, long, queue, chignon, pics, chauve. hijab : couleur. barbe : couleur. couvre : kufi, casquette, bonnet. taille en mètres (enfant 1.1, 0 si inutile).
- voix : {', '.join(VOIX)}.
- Une créature ou un objet vivant qui n'existe pas : modele humain, et une entrée "personnage" dans a_construire avec le même id.

# Scènes et plans
- acteurs : id + place (gauche, centre, droite, comptoir, fond1, fond2). 1 à 4 personnes visibles, c'est le mieux. "comptoir" est derrière le comptoir quand il y en a un.
- moment : jour, matin, soir, nuit, gris ou vide. particules : pluie, neige, petales, confettis, coeurs ou vide. ambiance (son) : rue, konbini (intérieur calme), cuisine, aucune, ou vide.
- qui : id du personnage qui parle ou agit ; vide = voix off (narration).
- langue : code de la réplique ({', '.join(LANGUES)}). trad : traductions dans chaque langue de sous_titres différente de la réplique.
- jeu : {', '.join(M.JEUX)}. autres : jeu de ceux qui écoutent.
- geste : {', '.join(g for g in M.GESTES if g)}. "entre" et "sort" font entrer ou sortir le personnage.
- objet : un objet dessiné (billet, billets, telephone, hijab, valise, sac, cadeau, ticket, gobelet, parapluie, eventail ; jamais d'emoji), un plat dessiné ({', '.join(PLATS)}), ou "carte" pour la carte à montrer. Visible avec montre, donne, tient, mange, boit, telephone, photo. vers : à qui il parle ou donne.
- cadrage : {', '.join(c for c in M.CADRAGES if c)} ; vide = automatique. effet : secousse, flash, souvenir (sépia), noir. son : {', '.join(x for x in M.SONS if x)}.
- ecran : gros texte à l'image (« 3 HOURS LATER »), rare et court.
- prise : 0 ; ajoute 1 pour faire réenregistrer la voix d'une réplique.

# Réglages du film
- style : {'; '.join(f'{k} ({v})' for k, v in M.STYLES.items())}.
- intro (la première seconde, varie-la d'une vidéo à l'autre) : {'; '.join(f'{k} ({v[2]})' for k, v in M.intros.INTROS.items())}. Il faut une accroche pour qu'elle s'affiche.
- camera (rythme des cadrages) : {'; '.join(f'{k} ({v[2]})' for k, v in M.intros.CAMERAS.items())}. Laisse cadrage vide pour suivre ce rythme.
- format : vertical (9:16), portrait (4:5), carre, horizontal (16:9).
- style_texte : boite (sous-titres de la série), mots (gros mots qui s'allument), aucun. sous_titres : uniquement les langues qu'il demande ; sans précision, l'anglais si on ne parle pas anglais, sinon français. 3 au maximum, la première en grand. original : true pour afficher aussi le texte japonais en petit sous la traduction ; false s'il veut une seule langue (« en anglais seulement »).
- accroche : « TITRE|sous-titre » affiché au début, ou vide. fin : "halal" (carton « Comment HALAL » de la série), un court texte à afficher, ou vide. Par défaut vide, sauf s'il parle de la série ou du guide.
- carte : type "phrase" avec jp (1 à 4 lignes de 13 caractères), jp2, en, en2 ; type "halal" ; ou type vide.
- couleur_fond : couleur du lieu "studio".

# Seules limites
Pas de vraie personne connue, pas de marque ni de logo réel, pas de paroles de chanson ni d'œuvre protégée, pas de personnage d'une licence existante (propose un équivalent original et dis-le). Jamais de promesse « garanti halal ». Un fait halal ou religieux doit être exact et prudent. Pas de contenu sexuel, haineux, ni qui met quelqu'un en danger.
Réponds uniquement avec le JSON demandé."""
def appelle(sys_, msgs, i, impose):
    """Essaie les IA gratuites l'une après l'autre, avec réparation au lieu de refus."""
    X.SCHEMA = SORTIE
    for m, url, cle, delai in X.fournisseurs():
        M_ = [dict(role='system', content=sys_ + ('' if url != 'opencode' else '\n\nFormat exact attendu (schéma JSON) :\n' + json.dumps(SORTIE, ensure_ascii=False)))] + msgs
        for essai in range(3):
            try: r = X.appel(url, cle, m, M_, delai)
            except Exception as e: print(m, 'indisponible :', type(e).__name__, str(e)[:200], flush=True); break
            f = dict(r.get('film') or {}, id=i, **impose); f, manque = repare(f); lieux = {net(a.get('id')) for a in r.get('a_construire') or []}
            for l in {s['lieu'] for s in f['scenes']} - set(M.decors(i)) - lieux: r.setdefault('a_construire', []).append(dict(type='decor', id=l, description=l))
            dur = [x for x in manque if 'existe pas encore' not in x]; v = impose.get('_duree'); s = duree(f) if f['scenes'] else 0
            if v and not v * .8 <= s <= v * 1.25 and essai < 2: dur.append(f"durée estimée {s:.0f} s, il demande {v} s : {'rallonge' if s < v else 'raccourcis'} le dialogue")
            print(m, 'essai', essai + 1, dur or 'conforme', f'{s:.0f} s', flush=True)
            if not dur: f.pop('_duree', None); return m, r, f
            M_ += [dict(role='assistant', content=json.dumps(r, ensure_ascii=False)), dict(role='user', content='Corrige et renvoie tout le JSON : ' + ' ; '.join(dur))]
    sys.exit(3) if not os.environ.get('LLAMA') else sys.exit("::error::Les IA gratuites n'ont pas répondu. Relance dans quelques minutes.")
def impose(r):
    k = {}
    if r.get('style') in M.STYLES: k['style'] = r['style']
    if r.get('intro') in M.intros.INTROS: k['intro'] = r['intro']
    if r.get('camera') in M.intros.CAMERAS: k['camera'] = r['camera']
    if r.get('format') in M.FORMATS: k['format'] = r['format']
    if r.get('texte') in ('boite', 'mots', 'aucun'): k['style_texte'] = r['texte']
    if isinstance(r.get('sous_titres'), list): k['sous_titres'] = r['sous_titres']
    if r.get('fin') in ('halal', ''): k['fin'] = r['fin']
    if isinstance(r.get('duree'), (int, float)) and 5 <= r['duree'] <= 1200: k['_duree'] = r['duree']
    return k
def sauve(f): os.makedirs(M.dossier(f['id']), exist_ok=True); json.dump(f, open(M.dossier(f['id']) + '/film.json', 'w'), ensure_ascii=False, indent=1)
def charge(i):
    if os.path.exists(M.dossier(i) + '/film.json'): return M.lit(i)
    for d in ('out', 'episodes'):
        p = f'{M.RACINE}/{d}/{i}.json'
        if os.path.exists(p):
            e = json.load(open(p))
            if e.get('repliques'): return depuis_episode(e)
    sys.exit('::error::Projet introuvable : ' + i)
def main(etape, i):
    msg = (os.environ.get('MESSAGE') or '').strip(); r = json.loads(os.environ.get('REGLAGES') or '{}'); k = impose(r); t = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    if etape == 'noter':                               # texte retouché à la main dans l'appli : aucune IA
        f = charge(i); g = r.get('film')
        if isinstance(g, dict): f = {**f, **{x: g[x] for x in g if x in FILM['properties']}}
        f['id'] = i; f, m = repare(f); m = [x for x in m if 'existe pas encore' not in x]
        if m: sys.exit('::error::' + ' ; '.join(m))
        sauve(f); return
    if etape == 'ecrire':
        libre = not re.fullmatch(r'[a-z]\d{7}', i)            # demande écrite à la main : l'IA suit ce qu'il décrit. Vidéo de la machine : intro et caméra imposées, toutes différentes
        for c in ('intro', 'camera'):
            if c not in k and (not libre or r.get(c) == 'auto'): k[c] = M.intros.auto(i, c)
        evite = '' if 'intro' in k else 'Intros déjà vues dans les dernières vidéos, à éviter : ' + ', '.join(dict.fromkeys(M.intros.recents(i, 'intro'))) + '.'
        lg = r.get('langue'); plus = [f"Langue parlée : {LANGUES[lg]}." if lg in LANGUES else '', f"Durée voulue : environ {k['_duree']} secondes." if '_duree' in k else 'Durée libre.', f"Lieu voulu : {r['lieu']}." if r.get('lieu') in M.decors() else '', f"Numéro du jour de la série : {r['jour']}." if r.get('jour') else ''] + [f'{n} imposé : {k[c]}.' for n, c in (('Style', 'style'), ('Intro', 'intro'), ('Caméra', 'camera'), ('Format', 'format')) if c in k]
        m, s, f = appelle(guide(i), [dict(role='user', content=f'Sa demande :\n"""\n{msg[:12000]}\n"""\n' + ' '.join(x for x in plus + [evite] if x))], i, k); f['prompt'] = msg
        if f.get('intro') == 'titre' and r.get('intro') != 'titre' and f.get('accroche'): f['intro'] = M.intros.auto(i, 'intro')
        f['jour'] = r.get('jour') if isinstance(r.get('jour'), int) else None; D = [dict(de='toi', texte=msg, t=t)]
    else:
        a = charge(i); D = a.get('discussion') or ([dict(de='toi', texte=a.get('prompt', ''), t=t)] if a.get('prompt') else []); nu = {x: a.get(x) for x in FILM['properties'] if a.get(x) not in (None, '', [], {})}
        hist = '\n'.join(('Lui : ' if d['de'] == 'toi' else 'Toi : ') + d['texte'] for d in D[-12:])
        m, s, f = appelle(guide(i), [dict(role='user', content=f'Film actuel :\n{json.dumps(nu, ensure_ascii=False)}\n\nÉchanges précédents :\n{hist}\n\nIl te demande maintenant :\n"""\n{msg[:12000]}\n"""\nChange ce qu\'il demande et seulement ça : garde tout le reste identique, mot pour mot. S\'il se plaint d\'une voix (coupée, mal dite), augmente "prise" de 1 sur les répliques concernées. Renvoie le film complet.')], i, k); f = {**{x: a[x] for x in ('prompt', 'jour') if x in a}, **f}; D = D + [dict(de='toi', texte=msg, t=t)]
    f['discussion'] = D + [dict(de='studio', texte=str(s.get('reponse') or 'C\'est fait.')[:900], t=t)]; f['ecrit_par'] = m
    ac = [x for x in s.get('a_construire') or [] if x.get('id')]
    ac = [dict(x, id=net(x['id'])) for x in ac if not (x.get('type') == 'decor' and net(x['id']) in M.decors(i) and etape == 'ecrire')]
    f['a_construire'] = ac; sauve(f); print(json.dumps(f, ensure_ascii=False, indent=1)[:6000])
    if o := os.environ.get('GITHUB_OUTPUT'): open(o, 'a').write(f"code={'oui' if ac else 'non'}\n")
    if o := os.environ.get('GITHUB_STEP_SUMMARY'): open(o, 'a').write(f"## {f.get('titre')}\n_{m}_\n\n{s.get('reponse')}\n\n" + '\n'.join(f"- **{p.get('qui') or 'voix off'}** : {p.get('texte')}" for c in f['scenes'] for p in c['plans']))
if __name__ == '__main__': main(sys.argv[1], net(sys.argv[2]))
