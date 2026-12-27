"""« Oui » d'Abdelmadjid → programme la vidéo dans Buffer (Instagram Reel, TikTok, YouTube Short) à 19 h, heure de Paris.
python machine/publier.py <id> oui|non   (lancé uniquement par son bouton sur la page de validation)."""
import datetime as dt, json, os, pathlib, sys, time, urllib.request, urllib.error
from zoneinfo import ZoneInfo
ROOT = pathlib.Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / 'machine/config.json').read_text())
B = CFG['buffer']; KEY = os.environ.get('BUFFER_API_KEY', '')

def call(url, payload, extra=None):
    h = {"Content-Type": "application/json", "Authorization": "Bearer " + KEY, **(extra or {})}
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=h)
    try:
        return json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{url} → {e.code} {e.read().decode()[:500]}")

def gql(q, var):
    r = call('https://api.buffer.com', {"query": q, "variables": var})
    if r.get('errors'):
        raise RuntimeError(json.dumps(r['errors'])[:800])
    return r['data']

def asset(eid):
    r = call('https://uploads.buffer.com/uploads/url',
             {"url": CFG['lien_video'].format(id=eid), "metadata": {"filename": f"{eid}.mp4", "organizationId": B['organisation']}},
             {"Prefer": "wait=30"})
    aid, st, wait = r['id'], r.get('status', 'ready'), 5
    while st == 'processing':
        time.sleep(wait); wait = min(wait * 2, 60)
        d = gql("query($i:AssetsInput!){assets(input:$i){edges{node{id status}}}}",
                {"i": {"organizationId": B['organisation'], "ids": [aid]}})
        st = d['assets']['edges'][0]['node']['status']
    if st != 'ready':
        raise RuntimeError(f"asset {aid} : {st}")
    return aid

CREATE = """mutation($input: CreatePostInput!){ createPost(input:$input){
  ... on PostActionSuccess { post { id dueAt } }
  ... on MutationError { message } } }"""

def main(eid, decision):
    sem = json.loads((ROOT / 'machine/semaine.json').read_text())
    v = next(x for x in sem['videos'] if x['id'] == eid)
    decf = ROOT / f'machine/decisions/{eid}.json'; decf.parent.mkdir(exist_ok=True)
    if decf.exists() and json.loads(decf.read_text()).get('statut') == 'programme':
        print('déjà programmé'); return
    if decision != 'oui':
        decf.write_text(json.dumps({"statut": "refuse"})); print('refusé'); return
    if not KEY:
        sys.exit("::error::Ajoute le secret BUFFER_API_KEY (Settings → Secrets and variables → Actions)")
    leg = json.loads((ROOT / f'machine/legendes/{eid}.json').read_text())
    tz = ZoneInfo(CFG['fuseau']); h, m = map(int, (v.get('heure') or CFG['heure_publication']).split(':'))   # 12:30 ou 19:00 (2 vidéos par jour depuis le 27/12)
    when = dt.datetime.combine(dt.date.fromisoformat(v['date']), dt.time(h, m), tz)
    now = dt.datetime.now(tz)
    if when < now + dt.timedelta(minutes=15):  # heure passée le jour même : dès que possible (15 min), sinon le lendemain à la même heure
        when = now + dt.timedelta(minutes=15) if when.date() == now.date() and now.hour < 23 else dt.datetime.combine(now.date() + dt.timedelta(days=1), dt.time(h, m), tz)
    due = when.astimezone(dt.timezone.utc).isoformat().replace('+00:00', 'Z')
    aid = asset(eid)
    posts = {}
    for net, meta, text in (
            ('instagram', {"instagram": {"type": "reel", "shouldShareToFeed": True}}, leg['instagram']),
            ('tiktok', {"tiktok": {"title": leg['tiktok_titre']}}, leg['instagram']),
            ('youtube', {"youtube": {"title": leg['youtube_titre'], "categoryId": "19"}}, leg['instagram'])):
        quand = due
        for essai in range(4):                     # YouTube : 1 vidéo par jour sur Buffer gratuit → on décale au lendemain, même heure
            r = gql(CREATE, {"input": {"channelId": B[net], "text": text, "schedulingType": "automatic", "mode": "customScheduled",
                                       "dueAt": quand, "assets": [{"video": {"id": aid}}], "metadata": meta}})['createPost']
            if 'post' in r or 'in a day' not in (r.get('message') or ''): break
            quand = (dt.datetime.fromisoformat(quand.replace('Z', '+00:00')) + dt.timedelta(days=1)).isoformat().replace('+00:00', 'Z')
        if quand != due: print(f'{net} décalé au {quand} (limite par jour)')
        if 'post' not in r:
            raise RuntimeError(f"{net} : {r.get('message')}")
        posts[net] = r['post']['id']
        print(net, r['post'])
    decf.write_text(json.dumps({"statut": "programme", "programme_le": due, "buffer": posts}, indent=1))
    hf = ROOT / 'machine/historique.json'; h = json.loads(hf.read_text()) if hf.exists() else {"videos": []}
    h['videos'] = [x for x in h['videos'] if x.get('id') != eid] + [dict(id=eid, date=when.date().isoformat(), titre=v.get('titre') or v.get('idee'),
        **{k: v.get(k) for k in ('decor', 'intro', 'format', 'style', 'scenario', 'cadrage', 'offre')}, publie=True, buffer=posts, mesures={})]
    hf.write_text(json.dumps(h, ensure_ascii=False, indent=1))
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s:
        open(s, 'a').write(f"## {eid} programmé\n\n{when:%A %d/%m à %H:%M} (Paris) sur Instagram, TikTok et YouTube.\n")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
