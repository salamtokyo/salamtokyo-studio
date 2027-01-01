"""Voix d'un film libre, avec mémoire : une phrase déjà enregistrée n'est jamais refaite, sauf si on le demande (prise).
Usage : python libre/voix_film.py gemini|secours|ranger <id>"""
import sys, os, json, hashlib, subprocess, shutil, re
import voix, film_son; from scenario import repare, VOIX, secondes; from film import dossier, travail, lit
def cle(p, v): return hashlib.sha1(json.dumps([p['texte'], p['langue'], v, p.get('jeu') if p.get('jeu') in ('laugh', 'worried', 'stern', 'surprised', 'jealous') else '', int(p.get('prise') or 0)] + ([p['ton']] if p.get('ton') else []), ensure_ascii=False).encode()).hexdigest()[:14]
def liste(i):
    f, m = repare(lit(i)); V = {p['id']: p['voix'] for p in f['personnages']}; V[''] = f.get('voix_narration') if f.get('voix_narration') in VOIX else 'narratrice'
    return f, [(n, p, V[p['qui']], cle(p, V[p['qui']])) for n, p in enumerate(film_son.plans(f)) if p['texte']]
def main(mode, i):
    f, L = liste(i); d = travail(i); os.makedirs(d + '/voix', exist_ok=True); C = dossier(i) + '/voix'; os.makedirs(C, exist_ok=True)
    if mode == 'ranger':                               # garde les voix (mp3 légers) avec le projet
        for n, p, v, k in L:
            if not os.path.exists(f'{C}/{k}.mp3'): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{d}/voix/{n}.wav', '-b:a', '112k', f'{C}/{k}.mp3'], check=True)
        for x in os.listdir(C):
            if x[:-4] not in {k for *_, k in L}: os.remove(f'{C}/{x}')
        return
    R = []
    for n, p, v, k in L:
        if os.path.exists(f'{C}/{k}.mp3'): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{C}/{k}.mp3', '-ar', '24000', '-ac', '1', f'{d}/voix/{n}.wav'], check=True)
        elif not os.path.exists(f'{d}/voix/{n}.wav.ok'): R.append((n, p, v))
    print(f'{len(L)} phrases, {len(R)} à enregistrer', flush=True)
    if not R: return
    if mode == 'gemini' and not os.environ.get('GEMINI_API_KEY'): sys.exit(3)
    for v, (g, ref, desc) in VOIX.items(): voix.VOIX_GEMINI[v] = g; voix.QUI[v] = desc; voix.REF[v] = ref
    voix.VITESSE.update(jeune_homme=1.14, jeune_femme=1.1)
    ep = dict(repliques=[dict(qui=v, texte=p['texte'], langue=p['langue'], jeu=p.get('jeu'), ton=p.get('ton')) for n, p, v in R]); t = d + '/prises'; shutil.rmtree(t, ignore_errors=True); os.makedirs(t + '/voix')
    if mode == 'gemini':
        import signal
        def stop(*a): raise RuntimeError('trop long')
        signal.signal(signal.SIGALRM, stop); signal.alarm(600)
    try: (voix.gemini if mode == 'gemini' else voix.secours)(ep, t)
    except Exception as e:
        if mode == 'secours': raise
        print('Gemini indisponible :', str(e)[:300])
    if mode == 'gemini': signal.alarm(0)
    fait = 0
    for k, (n, p, v) in enumerate(R):                  # ce qui a réussi est gardé, le reste ira aux voix de secours
        if os.path.exists(f'{t}/voix/{k}.wav'): shutil.move(f'{t}/voix/{k}.wav', f'{d}/voix/{n}.wav'); open(f'{d}/voix/{n}.wav.ok', 'w').close(); fait += 1
    if mode == 'gemini' and fait < len(R):             # une seule voix par personnage : si une phrase manque, tout le personnage passe aux voix de secours
        rate = {v for n, p, v in R if not os.path.exists(f'{d}/voix/{n}.wav.ok')}
        for n, p, v in R:
            if v in rate and os.path.exists(f'{d}/voix/{n}.wav.ok'): os.remove(f'{d}/voix/{n}.wav.ok')
    if fait < len(R): sys.exit(3 if mode == 'gemini' else 1)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
