"""Voix Gemini TTS (gratuit) pour chaque réplique -> work/<id>/voice/Lnn.wav (nivelées, silences coupés)."""
import base64, json, os, sys, time, urllib.request, wave, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[1]
VOICE = {'YUSUF': 'Fenrir', 'AMIRA': 'Zephyr', 'VENDOR': 'Puck', 'WOMAN': 'Leda', 'MAN': 'Charon', 'OBAACHAN': 'Aoede', 'STUDENT': 'Kore'}
STYLE = {'YUSUF': 'Say it naturally, warm and expressive, clear voice (no whisper)', 'AMIRA': 'Say it naturally, calm and friendly',
         'VENDOR': '元気で明るい東京の屋台の店主として自然に言って', 'WOMAN': '自然で明るく言って', 'MAN': '落ち着いた声で自然に言って',
         'OBAACHAN': '優しいおばあちゃんの声で言って', 'STUDENT': '明るい学生の声で言って'}
def tts(text, voice, out):
    url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent'
    body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for k in range(4):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ['GEMINI_API_KEY']})
            r = json.load(urllib.request.urlopen(req, timeout=280)); break
        except urllib.error.HTTPError as e:
            if k == 3 or e.code not in (429, 500, 503): raise
            time.sleep(30)
    pcm = np.frombuffer(base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), np.int16).astype(np.float32) / 32768
    return pcm
def clean(y, sr=24000):
    a = np.abs(y); thr = max(a.max() * .04, 1e-3); idx = np.where(a > thr)[0]
    y = y[max(0, idx[0] - int(.05 * sr)): idx[-1] + int(.12 * sr)] if len(idx) else y
    w = int(.12 * sr); env = np.sqrt(np.convolve(y ** 2, np.ones(w) / w, 'same')) + 1e-4   # niveleur : plus de débuts chuchotés
    g = np.clip(.085 / env, .5, 4.0); g = np.convolve(g, np.ones(w) / w, 'same')
    y = y * g; return np.clip(y / max(1e-3, np.abs(y).max()) * .9, -1, 1)
def main(eid):
    ep = json.loads((ROOT / f'episodes/{eid}.json').read_text()); d = ROOT / f'work/{eid}/voice'; d.mkdir(parents=True, exist_ok=True)
    for i, L in enumerate(ep['lines']):
        f = d / f'L{i:02d}.wav'
        if f.exists(): continue
        txt = L['ja'] if L.get('lang') == 'ja' else L['en']
        y = clean(tts(f"{STYLE.get(L['speaker'], 'Say naturally')}: {txt}", VOICE.get(L['speaker'], 'Puck'), str(f)))
        with wave.open(str(f), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((y * 32767).astype(np.int16).tobytes())
        print(f.name, L['speaker'], round(len(y) / 24000, 2), 's', flush=True)
if __name__ == '__main__': main(sys.argv[1])
