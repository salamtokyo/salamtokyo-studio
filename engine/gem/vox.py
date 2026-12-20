"""Voice helpers: split a multi-line TTS take on its pauses, tighten gaps, speed up, assemble episode lines."""
import numpy as np, soundfile as sf, subprocess, json, os, tempfile
SR = 24000
def load(f):
    y, sr = sf.read(f)
    if y.ndim > 1: y = y.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly
        y = resample_poly(y, SR, sr)
    return y
def env(y, hop=240):
    n = len(y) // hop
    return np.sqrt((y[:n * hop].reshape(n, hop) ** 2).mean(1))
def segments(y, minsil=0.6, thr_db=-38):
    e = env(y); hop = 240; ref = np.percentile(e, 95) + 1e-9
    voiced = 20 * np.log10(e / ref + 1e-9) > thr_db
    segs = []; i = 0; n = len(voiced)
    while i < n:
        if voiced[i]:
            j = i
            while j < n:
                if not voiced[j]:
                    k = j
                    while k < n and not voiced[k]: k += 1
                    if (k - j) * hop / SR >= minsil or k >= n: break
                    j = k
                else: j += 1
            segs.append((i * hop / SR, j * hop / SR)); i = j
        else: i += 1
    return [(round(a, 2), round(b, 2)) for a, b in segs if b - a > 0.25]
def split(f, n, lo=0.35, hi=1.6):
    """find a pause length that yields exactly n segments"""
    y = load(f)
    for ms in np.arange(hi, lo, -0.05):
        s = segments(y, ms)
        if len(s) == n: return y, s
    raise RuntimeError(f"{f}: could not split into {n}; got {[len(segments(y, m)) for m in (1.2, .9, .7, .5)]}")
def tighten(y, maxgap=0.2, keep=0.15):
    e = env(y); hop = 240; ref = np.percentile(e, 95) + 1e-9
    v = 20 * np.log10(e / ref + 1e-9) > -40
    out = []; i = 0; n = len(v)
    while i < n:
        j = i
        while j < n and v[j] == v[i]: j += 1
        chunk = y[i * hop:j * hop]
        if not v[i] and (j - i) * hop / SR > maxgap and 0 < i and j < n:
            chunk = chunk[:int(keep * SR)]
        out.append(chunk); i = j
    return np.concatenate(out) if out else y
def speed(y, f):
    if abs(f - 1) < 1e-3: return y
    a = tempfile.mktemp(suffix='.wav'); b = tempfile.mktemp(suffix='.wav'); sf.write(a, y, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', a, '-filter:a', f'atempo={f}', b], check=True)
    z, _ = sf.read(b); os.remove(a); os.remove(b); return z
def prep(y, sp=1.08, maxgap=0.2, keep=0.15, pad=0.04):
    z = speed(tighten(y, maxgap, keep), sp); p = np.zeros(int(pad * SR)); return np.concatenate([p, z, p])
def Z(s): return np.zeros(int(s * SR))
def build(d, seq, outro):
    """seq: list of lines; each line = list of arrays or ('tag', array) for inserted lines (JP etc)."""
    os.makedirs(d, exist_ok=True); D = []; W = {}
    for k, parts in enumerate(seq):
        ys = []
        for p in parts:
            if isinstance(p, tuple):
                tag, yy = p; W.setdefault(k, []).append((round(sum(len(q) for q in ys) / SR, 2), round(len(yy) / SR, 2), tag)); ys.append(yy); ys.append(Z(.2))
            else: ys.append(p)
        yy = np.concatenate(ys); yy /= max(1, np.abs(yy).max() / .95); sf.write(f'{d}/L{k}.wav', yy, SR); D.append(round(len(yy) / SR, 2))
    e = outro / max(1, np.abs(outro).max() / .95); sf.write(f'{d}/L10.wav', e, SR)
    json.dump({'D': D, 'D10': round(len(e) / SR, 2), 'W': W}, open(f'{d}/meta.json', 'w'))
    return D, round(len(e) / SR, 2), W
