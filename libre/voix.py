"""Voix. D'abord Gemini (les voix habituelles de Yusuf et Amira) ; si le quota gratuit est épuisé, Qwen3-TTS sur la machine GitHub (voix de secours, voix_ref/).
Usage : python voix.py gemini|secours episodes/x.json work/x   (gemini : code 3 si indisponible)"""
import sys, os, json, re, time, difflib, itertools, numpy as np, soundfile as sf
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI + '/../engine/gem'); import vox
from persos import VOIX_GEMINI
SR = 24000; VITESSE = {'yusuf': 1.14, 'amira': 1.1}
JEU = {'neutral': 'calm', 'happy': 'happy', 'talk': 'natural', 'grin': 'playful', 'laugh': 'laughing', 'jealous': 'jealous', 'longing': 'dreamy, wanting it badly', 'skeptic': 'skeptical', 'surprised': 'surprised', 'worried': 'worried', 'smug': 'teasing', 'delight': 'delighted', 'friendly': 'warm', 'stern': 'serious'}
QUI = {'yusuf': 'a young man, a funny, stubborn traveler who doubts everything', 'amira': 'a young woman, calm, kind and confident', 'obaachan': 'a cheerful, gentle Japanese grandmother running a small shop', 'vendeur': 'an energetic, friendly Japanese shopkeeper', 'femme': 'a lively young Japanese woman', 'homme': 'a relaxed Japanese office worker'}
REF = {}; NOMS_L = {'fr': 'French', 'en': 'English', 'ja': 'Japanese', 'es': 'Spanish', 'de': 'German', 'it': 'Italian', 'pt': 'Portuguese', 'ko': 'Korean', 'zh': 'Chinese', 'ru': 'Russian'}
_W = None; net = lambda t: re.sub(r'\W+', '', t.lower())
def compris(y, attendu, langue):
    """Réécoute : part du texte vraiment entendu, de 0 à 1 (le japonais est comparé en lecture approximative)."""
    global _W
    from scipy.signal import resample_poly
    if _W is None:
        from faster_whisper import WhisperModel
        _W = WhisperModel('small', device='cpu', compute_type='int8')
    z = np.concatenate([np.zeros(4000), resample_poly(y, 2, 3), np.zeros(4000)]).astype('float32')
    return difflib.SequenceMatcher(None, net(' '.join(s.text for s in _W.transcribe(z, language=langue, condition_on_previous_text=False)[0])), net(attendu)).ratio()
def fin_dite(y, attendu, langue):
    """Vrai si la fin de la phrase est bien dite : 3 des 4 derniers mots sont entendus dans la fin de la prise."""
    if langue not in ('en', 'fr', 'es', 'de', 'it', 'pt'): return True
    from scipy.signal import resample_poly
    mots = lambda t: [m for m in re.sub(r"[^\w' ]", ' ', t.lower()).split() if m]
    a = mots(attendu)[-4:]; h = mots(' '.join(s.text for s in _W.transcribe(np.concatenate([resample_poly(y, 2, 3), np.zeros(8000)]).astype('float32'), language=langue, condition_on_previous_text=False)[0]))[-7:]
    return sum(any(difflib.SequenceMatcher(None, x, z).ratio() > .7 for z in h) for x in a) >= max(1, len(a) - 1)
def bonne(y, r):
    """Note d'une prise. Sous le seuil, il manque une partie du texte : on ne la garde jamais."""
    c = compris(y, r['texte'], r['langue']); return c if fin_dite(y, r['texte'], r['langue']) else min(c, .5)
SEUIL = {'ja': .4, 'zh': .4, 'ko': .5, 'ar': .55, 'ur': .4, 'hi': .4, 'ms': .6}
def finit(y, q):
    y = vox.prep(np.asarray(y, float), VITESSE.get(q, 1.02), .14 if q in VITESSE else .3, .11 if q in VITESSE else .2, 0)
    a = np.abs(y); v = np.where(np.convolve(a, np.ones(480) / 480, 'same') > a.max() * .02)[0]; y = y[max(0, v[0] - 500):v[-1] + 1800] if len(v) else y
    return np.tanh(y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * .1 * 1.1) / 1.1
def coupe(y, lignes):
    """Découpe une prise en répliques : choisit les silences qui donnent des durées proportionnelles aux textes."""
    segs = vox.segments(y, .3); n = len(lignes)
    if len(segs) < n: return None
    if len(segs) == n: return segs
    poids = np.array([sum(2.2 if ord(c) > 0x2E80 else 1. if c.isalpha() else .4 for c in t) + 4 for t in lignes]); att = poids / poids.sum() * (segs[-1][1] - segs[0][0]); m = len(segs)
    C = {(0, 0): (0., None)}                          # programmation dynamique : (répliques placées, silences utilisés) -> meilleur coût
    for i in range(1, n + 1):
        for z in range(i, m - (n - i) + 1):
            best = None
            for x in range(i - 1, z):
                if (i - 1, x) not in C: continue
                d = segs[z - 1][1] - segs[x][0]; e = C[(i - 1, x)][0] + ((d - att[i - 1]) / att[i - 1]) ** 2 - (.15 * (segs[x][0] - segs[x - 1][1]) if x else 0)
                if best is None or e < best[0]: best = (e, x)
            if best: C[(i, z)] = best
    p = []; z = m
    for i in range(n, 0, -1): x = C[(i, z)][1]; p.append((segs[x][0], segs[z - 1][1])); z = x
    return p[::-1]
T0 = time.time(); EPUISES = set()
def dis(texte, voix, f):
    """Un appel Gemini. Quota du jour épuisé : modèle suivant (mêmes voix). Quota par minute : on patiente. Au-delà de 7 minutes en tout : voix de secours."""
    import base64, urllib.request, urllib.error, wave
    c = json.dumps(dict(contents=[dict(parts=[dict(text=texte)])], generationConfig=dict(responseModalities=['AUDIO'], speechConfig=dict(voiceConfig=dict(prebuiltVoiceConfig=dict(voiceName=voix)))))).encode()
    for m in ('gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts'):
        for k in range(4):
            if m in EPUISES or time.time() - T0 > 420: break
            q = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', c, {'Content-Type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']})
            try: o = base64.b64decode(json.load(urllib.request.urlopen(q, timeout=100))['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            except urllib.error.HTTPError as e:
                t = e.read().decode(); r = re.search(r'"retryDelay": *"(\d+)', t); jour = 'PerDay' in t; print(f'{m} : HTTP {e.code}', re.findall(r'"quotaId": *"([^"]+)', t), flush=True)
                if e.code == 429 and jour or e.code in (400, 403, 404): EPUISES.add(m); break
                time.sleep(min(65, int(r[1]) + 2 if r else 15)); continue
            except Exception as e: print(f'{m} : {type(e).__name__}', flush=True); time.sleep(4); continue
            with wave.open(f, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(o)
            return
    raise RuntimeError('quota ou service Gemini')
def gemini(ep, d):
    par = {}
    for i, r in enumerate(ep['repliques']): par.setdefault(r['qui'], []).append((i, r))
    for q, l in [(q, l[k:k + 9]) for q, l in par.items() for k in range(0, len(l), 9)]:
        def prise(l, f):
            tete = f"Read these lines as {QUI.get(q, 'a friendly Japanese person')}, natural and expressive, out loud at a normal speaking volume (never whispering), at a relaxed conversational pace, with a clear two-second pause between lines. Words in square brackets are acting directions: never read them aloud.\n\n"
            dis(tete + '\n\n'.join(f"[{r.get('ton') or JEU.get(r.get('jeu'), 'natural')}] {r['texte']}" for _, r in l), VOIX_GEMINI.get(q, 'Puck'), f); return vox.load(f)
        y = prise(l, f'{d}/voix/prise_{q}.wav'); s = coupe(y, [r['texte'] for _, r in l]) or [None] * len(l)
        for (i, r), k in zip(l, s):
            seuil = SEUIL.get(r['langue'], .82); z = y[max(0, int((k[0] - .05) * SR)):int((k[1] + .15) * SR)] if k else None; c = bonne(z, r) if z is not None else 0
            for essai in range(3):                       # phrase incomplète ou mal dite : on la redemande seule
                if c >= seuil: break
                print(f'{q:9}{c:.2f}  à refaire : {r["texte"]}', flush=True); z2 = prise([(i, r)], f'{d}/voix/seule_{i}.wav'); c2 = bonne(z2, r)
                if c2 > c: z, c = z2, c2
            if c < seuil: raise RuntimeError(f'phrase jamais dite en entier : {r["texte"]}')
            sf.write(f'{d}/voix/{i}.wav', finit(z, q), SR); print(f'{q:9}{c:.2f}  {r["texte"]}', flush=True)
def telecharge(nom='Qwen/Qwen3-TTS-12Hz-1.7B-Base'):
    if os.environ.get('TTS_MODELE'): return os.environ['TTS_MODELE']
    from huggingface_hub import snapshot_download
    for k in range(7):
        try: return snapshot_download(nom, local_files_only=(k == 0))
        except Exception as e: print('modèle de voix : nouvel essai', type(e).__name__, flush=True); time.sleep(45 * k)
    raise SystemExit('Impossible de télécharger les voix de secours.')
def secours(ep, d):
    if os.environ.get('MOTEUR_VOIX') == 'chatterbox': import voix_chatter; return voix_chatter.secours(ep, d)
    import torch; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); refs = json.load(open(ICI + '/voix_ref/textes.json')); bf = any(x in open('/proc/cpuinfo').read() for x in ('amx_bf16', 'avx512_bf16'))
    m = Qwen3TTSModel.from_pretrained(telecharge(), device_map='cpu', dtype=torch.bfloat16 if bf else torch.float32); P = {}
    for i, r in enumerate(ep['repliques']):
        q, t = r['qui'], r['texte']; ja = r['langue'] == 'ja'; best = None
        a = REF.get(q, q); a = a if a in refs else 'vendeur'
        if q not in P: P[q] = m.create_voice_clone_prompt(ref_audio=f'{ICI}/voix_ref/{a}.wav', ref_text=refs[a][1])
        att = len(net(t)) / 6.6 + .4 if ja else len(t.split()) / 2.7 + .4
        for k in range(4):
            torch.manual_seed(11 + i * 7 + k); w, sr = m.generate_voice_clone(text=t, language=NOMS_L.get(r['langue'], 'Auto'), voice_clone_prompt=P[q], temperature=.85, max_new_tokens=int(12.5 * (2.5 + att * 2)))
            y = np.asarray(w[0], float); c = bonne(y, r) - .5 * abs(np.log(len(y) / sr / att))
            if best is None or c > best[0]: best = (c, y)
            if c > (.45 if ja else .75): break
        sf.write(f'{d}/voix/{i}.wav', finit(best[1], q), SR); print(f'{q:9}{best[0]:.2f}  {t}', flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'telecharger': telecharge(); sys.exit()
    ep = json.load(open(sys.argv[2])); d = sys.argv[3]; os.makedirs(d + '/voix', exist_ok=True)
    from controle import verifie; verifie(ep)          # remplit « langue »
    if sys.argv[1] == 'secours': secours(ep, d)
    else:
        if not os.environ.get('GEMINI_API_KEY'): print('Pas de clé Gemini.'); sys.exit(3)
        try: gemini(ep, d)
        except Exception as e: print('Gemini indisponible :', re.sub(r'key=\S+', '', str(e))[:300]); sys.exit(3)
