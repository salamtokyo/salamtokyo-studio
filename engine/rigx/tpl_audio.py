"""EP23 audio: voices at their line times (+ outro), Japanese shotengai bed ducked under voices, soft whooshes at cuts.
Also writes per-speaker mouth envelopes at 30 fps ({EID}_mouth.json)."""
import sys, os, json, numpy as np, soundfile as sf
EID = json.load(open(os.environ['TPL_EP']))['id']
sys.path.insert(0, '/home/claude/video'); sys.path.insert(0, '/home/claude/gem')
from shotengai import bed, SR
from scipy.signal import resample_poly
V = f'/home/claude/gem/{EID}n/'
T = json.load(open(f'/home/claude/video/{EID}ui_times.json')); M = json.load(open(V + 'meta.json'))
L, D, CTA, DUR = T['L'], M['D'], T['CTA'], T['DUR']
W = {int(k): v for k, v in M['W'].items()}
n = int(DUR * SR)
def load(f):
    y, sr = sf.read(f); y = y.mean(1) if y.ndim > 1 else y
    if sr != SR: y = resample_poly(y, SR, sr)
    return y.astype(np.float32)
def fade(y, ms=8):
    k = int(SR * ms / 1000); y = y.copy(); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y
SPK = ['yusuf', 'amira', 'yusuf', 'vendor', 'yusuf', 'vendor', 'yusuf', 'amira']
JP_SPK = {0: ['woman', 'salaryman', 'yakivendor'], 3: ['amira', 'vendor'], 4: ['yusuf'], 5: ['vendor']}
voice = np.zeros(n, np.float32); tracks = {s: np.zeros(n, np.float32) for s in ['yusuf', 'amira', 'vendor', 'woman', 'salaryman', 'yakivendor']}
for i, st in enumerate(L):
    y = fade(load(f'{V}L{i}.wav')); a = int(st * SR); b = min(n, a + len(y)); voice[a:b] += y[:b - a]
    spk = np.full(len(y), -1)  # default main speaker
    owner = [SPK[i]] * len(y)
    for k, (off, ln, tag) in enumerate(W.get(i, [])):
        s0, s1 = int(off * SR), int((off + ln) * SR)
        for j in range(s0, min(s1, len(y))): owner[j] = JP_SPK[i][k]
    owner = np.array(owner)
    for s in tracks:
        m = owner == s
        if m.any(): seg = np.where(m, y, 0); tracks[s][a:b] += seg[:b - a]
out = fade(load(V + 'L10.wav')); a = int(CTA * SR); b = min(n, a + len(out)); voice[a:b] += out[:b - a]
# bed, ducked
env = np.abs(voice); k = int(.2 * SR); env = np.convolve(env, np.ones(k) / k, 'same'); env = np.clip(env / (env.max() + 1e-9) * 4, 0, 1)
bd = bed(DUR, seed=24, level=.02) * (1 - .6 * env)
bd[int(CTA * SR):] *= .6
# whooshes at the cuts
rng = np.random.default_rng(2)
import json as _j
_T=_j.load(open(f'/home/claude/video/{EID}ui_times.json'))
for tc in (3.95, 8.25, _T['L'][3] - 0.33):
    ln = int(.45 * SR); w = rng.standard_normal(ln).astype(np.float32); w = np.convolve(w, np.ones(40) / 40, 'same')
    w *= np.sin(np.linspace(0, np.pi, ln)) ** 2 * .05; a = int((tc - .22) * SR); bd[a:a + ln] += w
mix = voice / (np.abs(voice).max() + 1e-9) * .85 + bd
sf.write(f'/home/claude/rigx/{EID}_audio.wav', np.clip(mix, -1, 1), SR)
# mouth envelopes (30 fps)
fps = 30; hop = SR // fps; mouth = {}
for s, tr in tracks.items():
    fr = np.sqrt(np.add.reduceat(tr[:len(tr) // hop * hop] ** 2, np.arange(0, len(tr) // hop * hop, hop)) / hop)
    p = np.percentile(fr[fr > 1e-4], 90) if (fr > 1e-4).any() else 1
    m = np.clip((fr / p) ** .7, 0, 1); m[fr < p * .08] = 0
    sm = np.zeros_like(m); v = 0
    for i, x in enumerate(m): v = x if x > v else v * .55 + x * .45; sm[i] = v
    mouth[s] = [round(float(x), 3) for x in sm]
json.dump(mouth, open(f'/home/claude/rigx/{EID}_mouth.json', 'w'))
print('ok', {s: round(float(np.mean(np.array(v) > .1)), 3) for s, v in mouth.items()})
