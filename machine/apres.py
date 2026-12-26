"""Après la fabrication : contrôle des images (Gemini regarde 6 images de la vidéo) puis légende + titres.
python machine/apres.py <id>  → machine/legendes/<id>.json, statut « a_valider » (ou « a_revoir ») dans semaine.json."""
import base64, json, os, pathlib, subprocess, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'studio'))
from llm import chat_json

def images(mp4):
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4]).strip())
    out = []
    for t in (0.5, d * .2, d * .4, d * .6, d * .8, d - 1.5):
        jpg = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(t, 0):.2f}', '-i', mp4, '-frames:v', '1', '-vf', 'scale=540:-2',
                              '-f', 'image2', '-c:v', 'mjpeg', '-q:v', '4', '-'], capture_output=True).stdout
        out.append((t, base64.b64encode(jpg).decode()))
    return d, out

def controle(mp4, ep):
    key = os.environ.get('GEMINI_API_KEY')
    d, imgs = images(mp4)
    q = ("Tu contrôles un Reel vertical avant publication. Voici 6 images (début → fin) et le scénario. Vérifie : texte lisible et "
         "pas coupé ; le japonais affiché est du vrai japonais correct ; personnages entiers, pas déformés ; pas d'écran noir ou "
         "figé ; la 1re image montre une accroche ; la fin montre la Halal Card ou l'appel vers le guide ; aucun vrai logo, "
         "aucune vraie personne, aucun code promo. Réponds UNIQUEMENT en JSON : {\"ok\":true|false,\"problemes\":[\"...\"]}\n\n"
         "Scénario : " + json.dumps({k: ep.get(k) for k in ('cover', 'card_jp', 'card_en')}, ensure_ascii=False))
    content = [{"type": "text", "text": q}] + [{"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + b}} for _, b in imgs]
    body = {"model": "gemini-flash-latest", "temperature": 0.1, "messages": [{"role": "user", "content": content}]}
    try:
        req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/openai/chat/completions', data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
        t = json.load(urllib.request.urlopen(req, timeout=180))['choices'][0]['message']['content']
        r = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception as e:
        r = {"ok": None, "problemes": [f"contrôle automatique indisponible ({e})"]}
    if d < 15 or d > 90:
        r['ok'] = False; r.setdefault('problemes', []).append(f"durée anormale : {d:.0f} s")
    r['duree'] = round(d)
    return r

def legende(ep, v):
    return chat_json(
        "Tu écris la légende d'un Reel « Salam Tokyo » (Instagram, TikTok, YouTube Shorts), en anglais simple. Légende Instagram : "
        "1re ligne = l'accroche, 2-3 lignes sur le moment et le risque halal, puis exactement ces 3 lignes :\n"
        "📩 Send this to the friend you're going to Tokyo with.\n"
        "💬 Comment HALAL and I'll DM you the free Halal Card.\n"
        "➕ Follow to travel Tokyo with us, one day at a time.\n"
        "Aucune mention du site ni de « link in bio » (règle du 26/12 : fin « Comment HALAL » seulement). "
        "puis 6 à 8 hashtags (#halaltokyo #muslimtravel #tokyotravel …). Jamais de prix ni de code promo. "
        "Titre YouTube ≤ 90 caractères avec #shorts ; titre TikTok ≤ 90 caractères. "
        "Réponds UNIQUEMENT en JSON : {\"instagram\":\"...\",\"youtube_titre\":\"...\",\"tiktok_titre\":\"...\"}",
        json.dumps({"day": ep.get('day'), "cover": ep.get('cover'), "idee": v.get('idee'), "accroche": v.get('accroche'),
                    "dialogues": {k: ep[k].get('en') for k in ('y1', 'a1', 'v1', 'a2') if k in ep} or [(q, tr or t) for q, t, tr in ep.get('script', [])][:12],
                    "regle": "parle de nourriture seulement en termes simples (porc, alcool), sans détail d'ingrédient"}, ensure_ascii=False),
        temperature=0.6)

def main(eid):
    sem = json.loads((ROOT / 'machine/semaine.json').read_text())
    v = next(x for x in sem['videos'] if x['id'] == eid)
    epf = ROOT / f'episodes/{eid}.json'
    if epf.exists(): ep = json.loads(epf.read_text())
    else:                                              # vidéo de l'Atelier : on lit le film rangé dans out/
        fp = ROOT / f'projets/{eid}/film.json'
        o = json.loads((fp if fp.exists() else ROOT / f'out/{eid}.json').read_text())
        lignes = [[p.get('qui'), p.get('texte'), (p.get('trad') or {}).get('en', '')] for c in o.get('scenes') or [] for p in c.get('plans') or [] if p.get('texte')]
        ep = {"cover": [v.get('titre') or o.get('titre', '')], "day": None, "script": lignes, "card_jp": None, "card_en": None}
    mp4 = str(ROOT / f'out/{eid}.mp4')
    c = controle(mp4, ep)
    leg = legende(ep, v)
    (ROOT / 'machine/legendes').mkdir(exist_ok=True)
    (ROOT / f'machine/legendes/{eid}.json').write_text(json.dumps(leg, ensure_ascii=False, indent=1))
    v['controle'] = c
    v['statut'] = 'a_valider' if c.get('ok') is not False else 'a_revoir'
    (ROOT / 'machine/semaine.json').write_text(json.dumps(sem, ensure_ascii=False, indent=1))
    print(eid, v['statut'], c)

if __name__ == '__main__':
    main(sys.argv[1])
