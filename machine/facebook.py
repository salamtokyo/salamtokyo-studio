"""Publie sur la Page Facebook les Reels qu'Abdelmadjid a validés (Oui) et dont l'heure Buffer est passée.
Lancé chaque soir à 19 h 05 (Paris) par machine-5-facebook. Secrets : FB_PAGE_ID, FB_PAGE_TOKEN (créés par lui chez Meta)."""
import datetime as dt, json, os, pathlib, sys, time, urllib.parse, urllib.request, urllib.error
ROOT = pathlib.Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / 'machine/config.json').read_text())
PAGE, TOKEN, V = os.environ.get('FB_PAGE_ID', ''), os.environ.get('FB_PAGE_TOKEN', ''), 'v25.0'

def post(url, data=None, headers=None):
    body = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(url, data=body, headers=headers or {}, method='POST')
    try:
        return json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{url.split('?')[0]} → {e.code} {e.read().decode()[:400]}")

def publier(eid, texte):
    g = f'https://graph.facebook.com/{V}/{PAGE}/video_reels'
    vid = post(g, {"upload_phase": "start", "access_token": TOKEN})['video_id']
    r = post(f'https://rupload.facebook.com/video-upload/{V}/{vid}', headers={
        "Authorization": "OAuth " + TOKEN, "file_url": CFG['lien_video'].format(id=eid)})
    if not r.get('success'):
        raise RuntimeError(f'envoi refusé : {r}')
    post(g, {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
             "description": texte, "access_token": TOKEN})
    return vid

def main(seul=None):
    if not (PAGE and TOKEN):
        print("::warning::Facebook pas encore branché (secrets FB_PAGE_ID et FB_PAGE_TOKEN absents)"); return
    now = dt.datetime.now(dt.timezone.utc); faits = []
    for f in sorted((ROOT / 'machine/decisions').glob('*.json')):
        d = json.loads(f.read_text()); eid = f.stem
        if seul and eid != seul: continue
        if d.get('statut') != 'programme' or d.get('facebook'): continue
        quand = dt.datetime.fromisoformat(d['programme_le'].replace('Z', '+00:00'))
        if not seul and (quand > now + dt.timedelta(minutes=10) or quand < now - dt.timedelta(days=2)): continue
        leg = json.loads((ROOT / f'machine/legendes/{eid}.json').read_text())
        try:
            d['facebook'] = publier(eid, leg['instagram']); d['facebook_le'] = now.isoformat(timespec='minutes')
            faits.append(eid); print(eid, '→ Facebook', d['facebook'])
        except Exception as e:
            print(f"::error::{eid} : {e}"); d['facebook_erreur'] = str(e)[:300]
        f.write_text(json.dumps(d, indent=1))
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s: open(s, 'a').write(f"## Facebook\n\n{', '.join(faits) or 'rien à publier'}\n")

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
