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
            except Exception as e:
                print('modèle de voix : nouvel essai', type(e).__name__, str(e)[:200], flush=True); time.sleep(30 * (k + 1))
        if _M is None: raise RuntimeError('modèle Chatterbox indisponible')
    return _M
_VOIX = None
def dire(texte, langue, ref, jeu='neutral', graine=11):
    """Renvoie le son (24 kHz)."""
    global _VOIX
    import torch; m = modele(); f = f'{ICI}/voix_ref/{ref}.wav'; x = EXPR.get(jeu, .5)
    if _VOIX != ref: m.prepare_conditionals(f, exaggeration=x); _VOIX = ref
    meme = langue == {'yusuf': 'en', 'amira': 'en'}.get(ref, 'ja')
    torch.manual_seed(graine); w = m.generate(texte, language_id=langue, exaggeration=x, cfg_weight=.5 if meme else .3, temperature=.75)   # guidage plus faible dans une autre langue : moins d'accent
    return np.asarray(w[0], float)
if __name__ == '__main__':                            # essai : python voix_chatter.py <dossier>
    import soundfile as sf, voix
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); R = []
    T = {'en': "Wait, Yusuf! Some of these cakes can contain alcohol, so let's ask the lady first.", 'fr': "Attends Yusuf ! Certains gâteaux peuvent contenir de l'alcool, on demande d'abord à la dame.",
         'ar': 'انتظر يا يوسف! بعض هذه الحلويات قد تحتوي على الكحول، لنسأل السيدة أولاً.', 'ja': 'すみません、これにはお酒や豚肉が入っていますか？'}
    t0 = time.time(); modele(); print(f'modèle prêt en {time.time()-t0:.0f} s', flush=True)
    for ref in ('amira', 'yusuf', 'obaachan', 'homme'):
        for l, t in T.items():
            if ref in ('obaachan', 'homme') and l != 'ja': continue
            for g in (11, 12):
                a = time.time(); y = dire(t, l, ref, 'happy', g); u = time.time() - a; c = voix.bonne(y, dict(texte=t, langue=l)); entendu = ' '.join(s.text for s in voix._W.transcribe(__import__('scipy.signal', fromlist=['x']).resample_poly(y, 2, 3).astype('float32'), language=l)[0])
                sf.write(f'{d}/{ref}_{l}_{g}.wav', y, 24000); R.append(dict(voix=ref, langue=l, graine=g, note=round(c, 2), duree=round(len(y) / 24000, 1), calcul=round(u), entendu=entendu)); print(R[-1], flush=True)
    json.dump(R, open(d + '/resultats.json', 'w'), ensure_ascii=False, indent=1)
