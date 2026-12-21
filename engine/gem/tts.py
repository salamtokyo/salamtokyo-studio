import json, base64, urllib.request, wave, os, time
MODEL = "gemini-3.1-flash-tts-preview"
def key():
    import os
    return os.environ.get('GEMINI_API_KEY') or open('/home/claude/.gemini_key').read().strip()
def tts(text, voice, out, model=None, retries=3):
    m = model or MODEL
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for k in range(retries):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key()})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=280)); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if k == retries - 1 or e.code not in (429, 500, 503): raise RuntimeError(f"HTTP {e.code}: {msg}")
            time.sleep(20)
    pcm = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    return out
