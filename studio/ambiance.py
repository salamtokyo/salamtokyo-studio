"""Japanese shotengai ambience bed from CC0 Freesound field recordings (LAION-640k re-upload on Hugging Face).
Beds: 315875 Tokyo - Ameyoko (manuke, CC0), 315880 Tokyo - Mall 1 (manuke, CC0), 13648 foodmarket 2 (Heigh-hoo, CC0)
Calls: 396990 vegetable shop owner shouting specials (macdaddyno1, CC0), 315893 Tokyo - Female Spruiker (manuke, CC0),
       364897 Shinjuku street promoter (RutgerMuller, CC0)."""
import numpy as np, soundfile as sf, random
SR = 48000; import pathlib; D = str(pathlib.Path(__file__).resolve().parents[1] / 'assets/amb') + '/'
def load(n): y, sr = sf.read(D + f'{n}.ogg'); return y.astype(np.float32)
def rms(y): return float(np.sqrt(np.mean(y ** 2)) + 1e-9)
def loop_to(y, n, xf=SR):
    out = np.zeros(n, np.float32); pos = 0; fade = np.linspace(0, 1, xf, dtype=np.float32)
    while pos < n:
        seg = y.copy(); L = min(len(seg), n - pos)
        if pos > 0: seg[:xf] *= fade; out[pos:pos + xf] *= fade[::-1][:min(xf, n - pos)] if False else 1
        out[pos:pos + L] += seg[:L]; pos += len(seg) - xf
    return out
def bed(dur, seed=3, level=.05):
    n = int(dur * SR); R = random.Random(seed)
    layers = []
    for name, g, off in ((315875, 1.0, 4.0), (315880, .7, 12.0), (13648, .5, 0.0)):
        y = load(name); y = y[int(off * SR):] if len(y) > off * SR + SR * 5 else y
        y = y / rms(y); layers.append(loop_to(y, n) * g)
    b = sum(layers)
    # vendor calls: placed every ~4-7 s, varied gain, some far, some nearer
    calls = [load(396990), load(315893), load(364897)]
    t = R.uniform(.5, 2.0)
    while t < dur - 1:
        c = R.choice(calls); st = R.uniform(0, max(0, len(c) / SR - 4)); L = int(R.uniform(2.5, 4.5) * SR)
        seg = c[int(st * SR):int(st * SR) + L].copy(); seg = seg / rms(seg) * R.uniform(.45, .9)
        env = np.ones(len(seg), np.float32); f = min(len(seg) // 4, int(.3 * SR)); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
        i = int(t * SR); b[i:i + len(seg)] += (seg * env)[:max(0, n - i)]
        t += R.uniform(3.5, 6.5)
    # gentle sizzle from the taiyaki griddle (filtered noise)
    rng = np.random.default_rng(seed); s = rng.standard_normal(n).astype(np.float32)
    s = np.diff(np.concatenate([[0], s])) * (0.6 + 0.4 * np.abs(np.sin(np.arange(n) / SR * 3.1)))
    b += s / rms(s) * .12
    return (b / rms(b) * level).astype(np.float32)
if __name__ == '__main__':
    import sys
    y = bed(float(sys.argv[1])); sf.write(sys.argv[2], y, SR); print('ok', rms(y))
