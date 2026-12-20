import sys, numpy as np
sys.path.insert(0, '/home/claude/gem')
from faster_whisper import WhisperModel
import vox
from scipy.signal import resample_poly
f, size, lang = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'base'), (sys.argv[3] if len(sys.argv) > 3 else 'en')
y = vox.load(f); y16 = resample_poly(y, 2, 3).astype(np.float32)
m = WhisperModel(size, device='cpu', compute_type='int8')
segs, _ = m.transcribe(y16, language=None if lang == '-' else lang, word_timestamps=True)
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] " + " ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words))
