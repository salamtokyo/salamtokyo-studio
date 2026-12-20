"""Appel LLM gratuit, format OpenAI. Essaie chaque fournisseur dans l'ordre (bascule automatique).
Fournisseurs : variables LLM_BASE_URL / LLM_KEY / LLM_MODEL (ex. un fournisseur de l'annuaire Free-LLM),
puis Gemini gratuit (GEMINI_API_KEY)."""
import json, os, re, time, urllib.request
def providers():
    p = []
    if os.environ.get('LLM_BASE_URL'):
        p.append((os.environ['LLM_BASE_URL'].rstrip('/'), os.environ.get('LLM_KEY', ''), os.environ.get('LLM_MODEL', 'auto')))
    g = os.environ.get('GEMINI_API_KEY')
    if g:
        for m in ('gemini-3-flash-preview', 'gemini-flash-latest'):
            p.append(('https://generativelanguage.googleapis.com/v1beta/openai', g, m))
    return p
def chat(system, user, temperature=0.8):
    last = None
    for base, key, model in providers():
        for _ in range(2):
            try:
                body = {"model": model, "temperature": temperature,
                        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
                req = urllib.request.Request(base + '/chat/completions', data=json.dumps(body).encode(),
                                             headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
                r = json.load(urllib.request.urlopen(req, timeout=180))
                return r['choices'][0]['message']['content']
            except Exception as e:
                last = e; time.sleep(8)
    raise RuntimeError(f'aucun LLM disponible : {last}')
def chat_json(system, user, **kw):
    t = chat(system, user, **kw)
    t = re.sub(r'^```(json)?|```$', '', t.strip(), flags=re.M).strip()
    return json.loads(t[t.find('{'):t.rfind('}') + 1])
