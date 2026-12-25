"""Vérifie, sans rien écrire ni publier, que les clés Buffer et Apify répondent."""
import json, os, urllib.request
ok = True
def get(url, data=None, h=None):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers={"Content-Type": "application/json", **(h or {})})
    return json.load(urllib.request.urlopen(req, timeout=60))
try:
    r = get('https://api.buffer.com', {"query": "query{ account { organizations { id name } } }"}, {"Authorization": "Bearer " + os.environ.get('BUFFER_API_KEY', '')})
    print("Buffer :", "erreur " + json.dumps(r['errors'])[:300] if r.get('errors') else "OK " + json.dumps(r['data'])[:200])
    ok &= not r.get('errors')
except Exception as e:
    print("Buffer : erreur", e); ok = False
try:
    r = get('https://api.apify.com/v2/users/me', h={"Authorization": "Bearer " + os.environ.get('APIFY_TOKEN', '')})
    print("Apify : OK, crédit mensuel", r['data'].get('plan', {}).get('monthlyUsageCreditsUsd'))
except Exception as e:
    print("Apify : erreur", e); ok = False
raise SystemExit(0 if ok else 1)
