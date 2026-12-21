"""Voix d'un épisode du modèle « stand » : 3 prises Gemini TTS (Yusuf, Amira, marchand), découpées réplique par réplique,
puis assemblées comme EP24 (passants d'EP23 au début, « どうぞ » d'Amira, outro habituelle)."""
import sys, os, json
sys.path.insert(0, '/home/claude/gem')
import tts as TT, vox, numpy as np
SR = vox.SR
def agc(y, target=.085, maxg=4.0, win=.12):
    y = y.astype(np.float32); k = int(win * SR)
    e = np.sqrt(np.convolve(y ** 2, np.ones(k) / k, 'same')) + 1e-5
    act = e > e.max() * .06
    g = np.where(act, np.clip(target / e, .5, maxg), 1.0)
    g = np.convolve(g, np.ones(k * 2) / (k * 2), 'same')
    z = y * g
    r = np.sqrt(np.mean(z[act] ** 2)) if act.any() else 1
    z = z * (target / (r + 1e-9))
    pk = np.abs(z).max()
    if pk > .95: z *= .95 / pk
    return z
ep = json.load(open(sys.argv[1])); EID = ep['id']; D = f'/home/claude/gem/{EID}_raw/'; os.makedirs(D, exist_ok=True)
H = ("Read these lines as {}, natural and expressive, at a relaxed conversational pace, with a clear two-second pause between lines. "
     "Words in square brackets are acting directions: never read them aloud.\n\n")
import re, itertools
def weight(t):
    t = re.sub(r'\[[^\]]*\]', '', t)
    return sum(2.2 if ord(c) > 0x2E80 else (1.0 if c.isalpha() else 0.4) for c in t) + 4
def smart_split(f, texts):
    """Coupe une prise en len(texts) répliques : choisit les silences qui donnent des durées proportionnelles aux textes."""
    y = vox.load(f); segs = vox.segments(y, 0.3); n = len(texts)
    if len(segs) < n: return None
    if len(segs) == n: return segs
    gaps = list(range(1, len(segs)))          # coupure avant le segment i
    tot = segs[-1][1] - segs[0][0]; w = np.array([weight(t) for t in texts]); exp = w / w.sum() * tot
    best = None
    for cut in itertools.combinations(gaps, n - 1):
        b = [0, *cut, len(segs)]; parts_ = [(segs[b[i]][0], segs[b[i + 1] - 1][1]) for i in range(n)]
        dur = np.array([q - p for p, q in parts_]); gap_len = sum(segs[c][0] - segs[c - 1][1] for c in cut)
        err = (((dur - exp) / exp) ** 2).sum() - 0.15 * gap_len
        if best is None or err < best[0]: best = (err, parts_)
    return best[1]
ln = lambda k, lang='en': (f"[{ep[k]['dir']}] " if ep[k].get('dir') else '') + ep[k][lang]
TAKES = {
 'y': (['y1', 'y2', 'y3', 'y4', 'y5'], 'Fenrir', H.format("a young man, a funny, stubborn traveler who doubts everything")),
 'a': (['a1', 'a2'], 'Zephyr', H.format("a young woman, calm, kind and confident")),
 'v': (['v1', 'v2'], 'Gacrux' if ep.get('vendor', 'obaachan') == 'obaachan' else 'Puck',
       ('商店街の屋台の、優しくて元気なおばあちゃんの声で' if ep.get('vendor', 'obaachan') == 'obaachan' else '商店街の屋台の、元気で明るい店主の声で') + '、自然に読んでください。一行ずつ、間を二秒あけてください。\n\n'),
}
def lang(k): return 'ja' if k in ('y4', 'v1', 'v2') else 'en'
parts = {}
for w, (keys, voice, head) in TAKES.items():
    f = D + w + '.wav'
    if not os.path.exists(f): TT.tts(head + "\n\n".join(ln(k, lang(k)) for k in keys), voice, f)
    segs = smart_split(f, [ln(k, lang(k)) for k in keys])
    if segs:
        y = vox.load(f)
        for k, (a, b) in zip(keys, segs): parts[k] = y[max(0, int((a - .05) * SR)):int((b + .1) * SR)]
    else:
        for k in keys:
            g = D + k + '.wav'
            if not os.path.exists(g): TT.tts(head + ln(k, lang(k)), voice, g)
            parts[k] = vox.load(g)
L = lambda f: vox.load(f'/home/claude/gem/{f}.wav')
C1, C2, HAI, DOZO = L('t23/c1'), L('t23/c2'), L('t23/hai'), L('t23/dozo')
yv = lambda k: agc(vox.prep(parts[k], 1.14, 0.14, 0.11)); av = lambda k: agc(vox.prep(parts[k], 1.1, 0.16, 0.12))
j = lambda x, a=0, b=None: agc(vox.prep(x[int(a * SR):int(b * SR) if b else None], 1.0, 0.3, 0.2))
out = agc(L('ep21n/L10'), maxg=2.5)
seq = [[('jp', j(C1)), ('jp', j(C2)), ('jp', j(HAI, 0, 1.2)), yv('y1')], [av('a1')], [yv('y2')], [('jp', j(DOZO, 0, .8)), ('jp', j(parts['v1']))],
       [yv('y3'), ('jp', j(parts['y4']))], [('jp', j(parts['v2']))], [yv('y5')], [av('a2')]]
print('voix OK', vox.build(f'/home/claude/gem/{EID}n', seq, out)[0])
