"""Télécharge un pack GRATUIT (prix libre, 0 €) depuis itch.io, comme le bouton « No thanks, just take me to the downloads ».
Usage : python machine/itch_telecharger.py <page du pack> <dossier de sortie>
Aucun paiement, aucun compte : seulement les fichiers gratuits."""
import sys, re, json, os, requests, traceback
page, out = sys.argv[1].rstrip('/'), sys.argv[2]; os.makedirs(out, exist_ok=True)
S = requests.Session(); S.headers['User-Agent'] = 'Mozilla/5.0 (X11; Linux x86_64) salamtokyo-studio'
def csrf(html): return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
def err(m): print(f'::error::{m}'.replace('\n', ' ')[:900]); sys.exit(1)
try:
  pass
except Exception: pass
try:
    h = S.get(page + '/purchase').text
    q = S.post(page + '/download_url', data={'csrf_token': csrf(h)}); print(f'::warning::download_url {q.status_code} ' + q.text[:300].replace(chr(10), ' ')); r = q.json(); dl = r['url']; print('page de téléchargement obtenue')
    h = S.get(dl).text; tok = csrf(h)
    for uid, nom in re.findall(r'data-upload_id="(\d+)".*?class="name"[^>]*>([^<]+)<', h, re.S):
        if 'Source' in nom: print('ignoré (payant) :', nom); continue
        raw = re.search(r'/download/([^/?"]+)', dl).group(1); key = __import__('urllib.parse').parse.unquote(raw); j = {}
        essais = [(f'{page}/file/{uid}?source=game_download&key={raw}', {}), (f'{page}/file/{uid}', {'source': 'game_download'}),
                  (f'{page}/file/{uid}', {'source': 'game_download', 'key': key}), (f'{page}/file/{uid}?key={raw}', {}),
                  (f'https://itch.io/api/1/x/download/{raw}/{uid}', {})]
        for n, (u, pr) in enumerate(essais):
            q = S.post(u, params=pr, data={'csrf_token': tok}, headers={'X-Requested-With': 'XMLHttpRequest', 'Referer': dl})
            print(f'::warning::essai {n} {q.status_code} ' + q.text[:160].replace(chr(10), ' '))
            try: j = q.json()
            except Exception: j = {}
            if j.get('url'): break
        f = os.path.join(out, nom.strip().replace(' ', '_').replace('[', '').replace(']', ''))
        with S.get(j['url'], stream=True) as z, open(f, 'wb') as o:
            for b in z.iter_content(1 << 20): o.write(b)
        print('téléchargé :', f, os.path.getsize(f) // 1048576, 'Mo')
except Exception as e:
    err(f'{type(e).__name__}: {e} | ' + traceback.format_exc()[-500:])
