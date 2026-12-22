"""Idée en une phrase -> episodes/<id>.json. IA gratuites : Gemini (clé du dépôt), sinon modèles gratuits d'OpenCode, sinon Gemma sur la machine."""
import json, os, re, sys, time, subprocess, urllib.request, pathlib
from controle import *
ICI = pathlib.Path(__file__).resolve().parent; EPI = ICI.parent / 'episodes'; S = lambda **k: dict(type='string', **k); LS = dict(type='array', items=S())
CLES = ['qui', 'texte', 'en', 'fr', 'ar', 'jeu', 'action']
SCHEMA = dict(type='object', additionalProperties=False, required=['lieu', 'plat', 'accroche', 'carte', 'repliques', 'legende', 'hashtags'], properties=dict(
    lieu=S(enum=list(DECORS)), plat=S(enum=list(PLATS)), accroche=S(), carte=dict(type='object', additionalProperties=False, required=['type', 'jp', 'jp2', 'en', 'en2'], properties=dict(type=S(enum=['halal', 'phrase']), jp=LS, jp2=LS, en=S(), en2=S())),
    repliques=dict(type='array', items=dict(type='object', additionalProperties=False, required=CLES, properties=dict(qui=S(enum=list(PERSOS)), texte=S(), en=S(), fr=S(), ar=S(), jeu=S(enum=JEUX), action=S(enum=ACTIONS)))), legende=S(), hashtags=LS))
REG = {}
def consigne():
    d = REG['duree']; n = {30: '6 à 8', 45: '9 à 11', 60: '12 à 15'}[d]
    vus = [json.loads(f.read_text()) for f in sorted(EPI.glob('*.json'), key=lambda f: f.stat().st_mtime)[-8:]]
    deja = '\n'.join('- ' + str(e.get('accroche') or e.get('cover')) + ' : ' + str((e.get('repliques') or [{}, {}])[1].get('texte', '')) for e in vus if e.get('repliques'))
    return f"""Tu écris des Reels « Salam Tokyo » d'environ {d} secondes.
{(ICI.parent / 'studio/rules.md').read_text()}
{(ICI / 'regles.md').read_text()}
## Lieux
{chr(10).join(f"- {k} : {v['description']} Plats possibles : {', '.join(v['plats'])}." for k, v in DECORS.items())}
## Plats et risques vrais
{chr(10).join(f'- {k} : {v[2]}' for k, v in PLATS.items())}
## Format
- Personnages : yusuf et amira parlent anglais simple (yusuf peut dire UNE réplique entière en japonais pour commander). vendeur ou obaachan (un seul des deux, derrière le comptoir), femme et homme (clients) parlent japonais.
- La première réplique est en japonais (client ou marchand). La deuxième est de Yusuf{f" et commence par « Day {REG['jour']}. »" if REG.get('jour') else ''}. La dernière est d'Amira. L'invitation à commenter HALAL est ajoutée automatiquement après : ne l'écris pas.
- "texte" : ce qui est dit. Réplique japonaise : "en" = traduction anglaise, fr et ar vides. Réplique anglaise : "fr" et "ar" = traductions fidèles et naturelles, en vide.
- "jeu" : {', '.join(JEUX)}.
- "action" : "carte" sur la réplique d'amira « どうぞ。 » (elle tend la carte, le marchand répond juste après) ; "service" quand le marchand donne le plat ; "mange" quand yusuf goûte, réplique qui commence par « Bismillah… ». Dans cet ordre, une fois chacune au plus. Sinon "rien".
- "carte" : type "phrase" avec une question précise (jp : 1 à 4 lignes de 13 caractères maximum ; jp2 : la raison, 2 ou 3 lignes ; en, en2 : traductions), ou type "halal" (listes et textes vides).
- "accroche" : « TITRE ANGLAIS EN MAJUSCULES|petit sous-titre anglais », 20 puis 28 caractères maximum.
- LONGUEUR : {n} répliques, 22 mots maximum en anglais, 48 caractères maximum en japonais.
- "legende" : une question courte en anglais qui donne envie de répondre. "hashtags" : 2 à 4.
## Déjà faits, à ne pas répéter
{deja or '- rien'}
## Exemple du niveau attendu (ne le recopie pas)
{(ICI / 'exemple.json').read_text()}
Réponds uniquement avec le JSON."""
RELIT = ("Relis comme trois personnes à la fois. 1) Japonais natif : chaque phrase est exacte, naturelle, au bon niveau de politesse ; la carte est correcte. 2) Expert halal prudent : chaque fait est vrai, rien n'est promis halal, la réponse du marchand est plausible pour ce plat. "
         "3) Auteur comique : remplace les répliques molles par un détail précis, une vraie mauvaise foi de Yusuf, une chute d'Amira. Garde la structure, les actions et les longueurs. Renvoie le JSON complet, sans commentaire.")
def lit_json(t): i = t.find('{'); return json.JSONDecoder().raw_decode(t[i:])[0]
def appel(url, cle, modele, msgs, delai):
    if url == 'opencode':
        import tempfile; t = '\n\n'.join(('' if m['role'] == 'system' else 'DEMANDE : ' if m['role'] == 'user' else 'TA VERSION PRÉCÉDENTE : ') + m['content'] for m in msgs)
        r = subprocess.run(['opencode', 'run', '-m', modele, t + "\n\nN'utilise aucun outil. Réponds uniquement avec l'objet JSON complet."], cwd=tempfile.mkdtemp(), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=delai, env={k: v for k, v in os.environ.items() if k != 'GEMINI_API_KEY'})
        o = re.sub(r'\x1b\[[0-9;]*m', '', r.stdout)
        if '{' not in o: raise RuntimeError((o + r.stderr)[-160:].replace('\n', ' '))
        return lit_json(o)
    b = dict(model=modele, messages=msgs, temperature=.9, response_format=dict(type='json_schema', json_schema=dict(name='episode', schema=SCHEMA, strict=True)))
    if not cle: b.update(max_tokens=3800, chat_template_kwargs=dict(enable_thinking=False))
    q = urllib.request.Request(url + '/chat/completions', json.dumps(b).encode(), {'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + cle} if cle else {})})
    return lit_json(json.load(urllib.request.urlopen(q, timeout=delai))['choices'][0]['message']['content'])
def fournisseurs():
    import shutil; k = os.environ.get('GEMINI_API_KEY')
    if k:
        for m in ('gemini-flash-latest', 'gemini-3-flash-preview'): yield m, 'https://generativelanguage.googleapis.com/v1beta/openai', k, 240
    if shutil.which('opencode') and not os.environ.get('LLAMA'):
        for m in ('big-pickle', 'deepseek-v4.1-flash-free', 'glm-5.3-flash-free', 'mimo-v2.6-flash-free'): yield 'opencode/' + m, 'opencode', '', 300
    if os.environ.get('LLAMA'):
        p = subprocess.Popen([os.environ['LLAMA'], '-m', os.environ['MODELE_LLM'], '--port', '8099', '-c', '14000', '-t', str(os.cpu_count()), '-np', '1', '--jinja'], stdout=open('/tmp/llama.log', 'w'), stderr=subprocess.STDOUT)
        for _ in range(180):
            try: urllib.request.urlopen('http://127.0.0.1:8099/health', timeout=3); break
            except Exception:
                if p.poll() is not None: return
                time.sleep(2)
        yield 'gemma-4 (local)', 'http://127.0.0.1:8099/v1', '', 2400
def range_(ep): return {**{k: ep.get(k) for k in SCHEMA['required']}, 'repliques': [{k: str(r.get(k) or ('rien' if k == 'action' else 'talk' if k == 'jeu' else '')) for k in CLES} for r in ep.get('repliques') or []], 'duree': REG['duree'], **({'jour': REG['jour']} if REG.get('jour') else {})}
def reglages(r):
    REG['duree'] = r.get('duree') if r.get('duree') in DUREES else 45
    REG['jour'] = r['jour'] if isinstance(r.get('jour'), int) and 0 < r['jour'] < 1000 else None
    for k, l in (('lieu', DECORS), ('plat', PLATS), ('marchand', MARCHANDS)): REG[k] = r[k] if r.get(k) in l else None
def verif(ep):
    e = verifie(ep)
    for k in ('lieu', 'plat'):
        if REG.get(k) and ep.get(k) != REG[k]: e.append(f'{k} imposé : {REG[k]}')
    if REG.get('jour') and not re.match(rf"Day {REG['jour']}\b", (ep['repliques'] + [{}, {}])[1].get('texte', '')): e.append(f"la deuxième réplique est de Yusuf et commence par « Day {REG['jour']}. »")
    if REG.get('marchand') and not any(r['qui'] == REG['marchand'] for r in ep['repliques']): e.append('marchand imposé : ' + REG['marchand'])
    return e
def main(idee, nom):
    r = json.loads(os.environ.get('REGLAGES') or '{}'); reglages(r)
    if REG['lieu'] and REG['plat'] and REG['plat'] not in DECORS[REG['lieu']]['plats']: REG['plat'] = None
    if isinstance(r.get('script'), dict):                       # script relu et corrigé dans l'appli
        best, m = range_(r['script']), 'toi'; e = verifie(best)
        e = [x for x in e if 'durée estimée' not in x]
        if e: raise SystemExit('::error::Script à corriger : ' + ' ; '.join(e))
    else:
        best = None
        for m, url, cle, delai in fournisseurs():
            sys_ = dict(role='system', content=consigne()); dem = dict(role='user', content='Idée : ' + idee[:600] + ''.join(f'\n{k.capitalize()} imposé : {REG[k]}.' for k in ('lieu', 'plat', 'marchand') if REG.get(k)))
            for passe in (1, 2):
                if passe == 2 and not best: break
                msgs = [sys_, dem] + ([dict(role='assistant', content=json.dumps(best, ensure_ascii=False)), dict(role='user', content=RELIT)] if passe == 2 else [])
                for essai in range(4 if passe == 1 else 2):
                    try: ep = range_(appel(url, cle, m, msgs, delai)); e = verif(ep)
                    except Exception as x: print(m, 'indisponible :', type(x).__name__, str(x)[:160], flush=True); break
                    print(m, 'passe', passe, 'essai', essai + 1, e or 'conforme', flush=True)
                    if not e: best = ep; break
                    msgs = [sys_, dem, dict(role='assistant', content=json.dumps(ep, ensure_ascii=False)), dict(role='user', content='Corrige ces points et renvoie tout le JSON : ' + ' ; '.join(e))]
            if best: break
        if not best and not os.environ.get('LLAMA'): print("Aucun modèle rapide n'a réussi, on passe à l'IA locale."); sys.exit(3)
        if not best: raise SystemExit("::error::L'IA n'a pas réussi à écrire un scénario conforme. Relance avec une idée formulée autrement.")
    ep = dict(id=nom, idee=idee, ecrit_par=m, **best); (EPI / f'{nom}.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1)); print(json.dumps(ep, ensure_ascii=False, indent=1))
    if s := os.environ.get('GITHUB_STEP_SUMMARY'): open(s, 'a').write(f'## {nom}\n_Écrit par {m}_\n\n' + ''.join(f"- **{x['qui']}** : {x['texte']} {x['en']}\n" for x in ep['repliques']))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
