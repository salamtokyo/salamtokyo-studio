"""Voix de secours Chatterbox (gratuit, licence MIT, 23 langues dont l'arabe), sur la machine GitHub, sans carte graphique.
Imite les voix de référence de voix_ref/ (personnages inventés). Chaque prise est réécoutée : une phrase incomplète est refaite."""
import os, sys, json, time, numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
LANGUES = 'ar da de el en es fi fr he hi it ja ko ms nl no pl pt ru sv sw tr zh'.split()
EXPR = {'laugh': .8, 'surprised': .75, 'worried': .65, 'jealous': .65, 'stern': .6, 'delight': .75, 'happy': .6, 'neutral': .4}
_M = None
def modele():
    global _M
    if _M is None:
        import torch; from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        torch.set_num_threads(os.cpu_count())
        for k in range(5):
            try: _M = ChatterboxMultilingualTTS.from_pretrained(device='cpu'); break
            except (AttributeError, ImportError, TypeError): raise           # erreur de programme : inutile d'attendre
            except Exception as e:
                print('modèle de voix : nouvel essai', type(e).__name__, str(e)[:200], flush=True); time.sleep(30 * (k + 1))
        if _M is None: raise RuntimeError('modèle Chatterbox indisponible')
    return _M
_VOIX = None
REGLAGES = {True: [(.5, .75), (.5, .6), (.35, .8)], False: [(.2, .55), (.5, .6), (0., .7), (.3, .75), (0., .85)]}   # (guidage, température) essayés tour à tour : langue de la voix de référence, ou autre langue (guidage faible = moins d'accent)
def dire(texte, langue, ref, jeu='neutral', essai=0, reglage=None):
    """Renvoie le son (24 kHz)."""
    global _VOIX
    import torch; m = modele(); f = f'{ICI}/voix_ref/{ref}.wav'; meme = langue == {'yusuf': 'en', 'amira': 'en'}.get(ref, 'ja'); x = min(EXPR.get(jeu, .5), .8 if meme else .5)
    if _VOIX != ref: m.prepare_conditionals(f, exaggeration=x); _VOIX = ref
    R = REGLAGES[meme]; g, t = reglage or R[essai % len(R)]
    torch.manual_seed(11 + essai); w = m.generate(texte, language_id=langue, exaggeration=x, cfg_weight=g, temperature=t)
    return np.asarray(w[0], float)
def secours(ep, d):
    """Même rôle que voix.secours : écrit <d>/voix/<n>.wav pour chaque réplique."""
    import soundfile as sf, voix
    refs = json.load(open(ICI + '/voix_ref/textes.json'))
    for i, r in sorted(enumerate(ep['repliques']), key=lambda k: k[1]['qui']):
        q = r['qui']; a = voix.REF.get(q, q); a = a if a in refs else 'vendeur'; l = r['langue'] if r['langue'] in LANGUES else 'en'; best = None; seuil = voix.SEUIL.get(l, .82)
        for k in range(5):
            y = dire(r['texte'], l, a, r.get('jeu'), k); c = voix.bonne(y, dict(r, langue=l))
            if best is None or c > best[0]: best = (c, y)
            if c >= seuil: break
        if best[0] < min(.5, seuil): raise RuntimeError(f'phrase impossible à dire : {r["texte"]}')
        sf.write(f'{d}/voix/{i}.wav', voix.finit(best[1], q), 24000); print(f'chatterbox {q:9}{best[0]:.2f}  {r["texte"]}', flush=True)
if __name__ == '__main__':                            # essai des réglages d'accent : python voix_chatter.py <dossier>
    import soundfile as sf, voix
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); R = []; t0 = time.time(); modele(); print(f'modèle prêt en {time.time()-t0:.0f} s', flush=True)
    T = [('yusuf', 'fr', "Attends Amira ! Ça sent tellement bon, j'en prends deux tout de suite."), ('yusuf', 'fr', "Tu es sûre ? Il y a de l'alcool dans un gâteau ?"), ('yusuf', 'ar', 'هل أنتِ متأكدة؟ هل يوجد كحول في هذه الكعكة؟'), ('yusuf', 'en', "Day eleven. Look at these golden fish! Everyone is eating them, I need one right now.")]
    for v, l, t in T:
        for g, h in (REGLAGES[False] if l != 'en' else REGLAGES[True][:1]):
            a = time.time(); y = dire(t, l, v, 'surprised', 0, (g, h)); u = time.time() - a; c = voix.bonne(y, dict(texte=t, langue=l))
            sf.write(f'{d}/{v}_{l}_{len(R)}.wav', y, 24000); R.append(dict(voix=v, langue=l, guidage=g, temperature=h, note=round(c, 2), brut=round(voix.compris(y, t, l), 2), duree=round(len(y) / 24000, 1), calcul=round(u))); print(R[-1], flush=True)
    json.dump(R, open(d + '/resultats.json', 'w'), ensure_ascii=False, indent=1)
