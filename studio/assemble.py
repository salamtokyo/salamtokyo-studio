"""Montage final sans Claude : images/clips des plans + voix + sous-titres (anglais grand, japonais petit, sans romaji)
+ ambiance shotengai baissée sous les voix + Halal Card en grand + carte de fin -> out/<id>.mp4"""
import json, sys, pathlib, subprocess, wave
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import ambiance
ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H, FPS = 1080, 1920, 30
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FONT_B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
import os as _os
if not _os.path.exists(FONT): FONT = FONT.replace('Bold', 'Regular')
if not _os.path.exists(FONT_B): FONT_B = FONT
NAME = {'YUSUF': ('YUSUF', (120, 200, 150)), 'AMIRA': ('AMIRA', (240, 150, 185)), 'VENDOR': ('SELLER', (255, 200, 120)),
        'WOMAN': ('WOMAN', (170, 200, 255)), 'MAN': ('SALARYMAN', (170, 200, 255)), 'OBAACHAN': ('OBAACHAN', (255, 190, 160)), 'STUDENT': ('STUDENT', (170, 220, 255))}
GAP, LEAD, TAIL, END = .35, .5, .6, 3.0

def font(sz, black=False): return ImageFont.truetype(FONT_B if black else FONT, sz, index=0)  # index 0 = japonais
def wrap(d, text, f, maxw):
    words = list(text) if not ' ' in text else text.split(' '); sep = '' if not ' ' in text else ' '
    lines, cur = [], ''
    for w_ in words:
        t = (cur + sep + w_) if cur else w_
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur] if cur else lines

def subtitle(L):
    """Panneau RGBA en haut : nom, anglais grand ; japonais petit (jamais de romaji)."""
    img = Image.new('RGBA', (W, 700)); d = ImageDraw.Draw(img)
    fn, fe, fj = font(30), font(58, True), font(36)
    en = wrap(d, L['en'], fe, W - 200); ja = wrap(d, L.get('ja', ''), fj, W - 200) if L.get('ja') else []
    h = 60 + len(en) * 72 + (16 + len(ja) * 48 if ja else 0) + 30
    d.rounded_rectangle((60, 0, W - 60, h), 36, fill=(25, 22, 20, 215))
    name, col = NAME.get(L['speaker'], (L['speaker'], (255, 255, 255)))
    d.text((W / 2, 22), name, font=fn, fill=col, anchor='mt'); y = 62
    for t in en: d.text((W / 2, y), t, font=fe, fill='white', anchor='mt'); y += 72
    y += 16
    for t in ja: d.text((W / 2, y), t, font=fj, fill=(225, 220, 210), anchor='mt'); y += 48
    return np.array(img.crop((0, 0, W, h + 4)))

def over(frame, rgba, x, y, alpha=1.0):
    h, w = rgba.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = (s[..., 3:4].astype(np.float32) / 255) * alpha
    roi = frame[y0:y1, x0:x1]; roi[:] = (roi * (1 - a) + s[..., 2::-1] * a).astype(np.uint8)

def visual_source(eid, sid, chars):
    clip = ROOT / f'work/{eid}/clips/{sid}.mp4'
    if clip.exists():
        cap = cv2.VideoCapture(str(clip)); fr = []
        while True:
            ok, f = cap.read()
            if not ok: break
            fr.append(cv2.resize(f, (W, H)))
        return fr
    kf = ROOT / f'work/{eid}/keyframes/{sid}.png'
    if kf.exists(): return [cv2.resize(cv2.imread(str(kf)), (W, H))]
    # Pas encore d'image IA : maquette avec les personnages de référence sur le décor
    bg = Image.open(ROOT / 'assets/placeholder_bg.jpg').convert('RGB').resize((W, H))
    cs = [c for c in chars if (ROOT / f'refs/{c.lower()}.png').exists()][:3]
    for i, c in enumerate(cs):
        r = Image.open(ROOT / f'refs/{c.lower()}.png').convert('RGB'); m = Image.fromarray((np.array(r).min(2) < 245).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1))
        r = r.resize((560, 840)); m = m.resize((560, 840)); x = int(W / 2 - 280 + (i - (len(cs) - 1) / 2) * 360)
        bg.paste(r, (x, H - 900), m)
    return [cv2.cvtColor(np.array(bg), cv2.COLOR_RGB2BGR)]

def main(eid):
    ep = json.loads((ROOT / f'episodes/{eid}.json').read_text()); vd = ROOT / f'work/{eid}/voice'
    voices = [sf.read(vd / f'L{i:02d}.wav')[0].astype(np.float32) for i in range(len(ep['lines']))]
    t, starts = LEAD, []
    for i, L in enumerate(ep['lines']):
        if i and L['shot'] != ep['lines'][i - 1]['shot']: t += .25
        starts.append(t); t += len(voices[i]) / 24000 + GAP
    story_end = t + TAIL; DUR = story_end + END; N = int(DUR * FPS)
    shots = {s['id']: s for s in ep['shots']}; order = []
    for i, L in enumerate(ep['lines']):
        if not order or order[-1][0] != L['shot']: order.append([L['shot'], starts[i] - (LEAD if i == 0 else .12)])
    order = [(s, st, (order[k + 1][1] if k + 1 < len(order) else story_end)) for k, (s, st) in enumerate(order)]
    src = {s: visual_source(eid, s, shots[s].get('chars', [])) for s, _, _ in order}
    subs = [subtitle(L) for L in ep['lines']]
    card = Image.open(ROOT / 'refs/halalcard.png').convert('RGBA'); cw = 760; card = np.array(card.resize((cw, int(card.height * cw / card.width))))
    wm = Image.new('RGBA', (360, 70)); ImageDraw.Draw(wm).text((350, 35), 'Salam Tokyo', font=font(40, True), fill=(30, 30, 30, 230), anchor='rm'); wm = np.array(wm)
    endc = Image.new('RGBA', (W, 600)); d = ImageDraw.Draw(endc)
    d.rounded_rectangle((90, 0, W - 90, 560), 48, fill=(250, 246, 238, 240))
    d.text((W / 2, 110), 'The Muslim Traveler\'s Guide', font=font(46, True), fill=(40, 90, 70), anchor='mm')
    d.text((W / 2, 230), 'Salam Tokyo', font=font(100, True), fill=(30, 30, 30), anchor='mm')
    d.text((W / 2, 360), 'Halal food · Prayer · Phrases', font=font(40), fill=(80, 80, 80), anchor='mm')
    d.text((W / 2, 470), 'salamtokyo.com', font=font(56, True), fill=(200, 90, 130), anchor='mm'); endc = np.array(endc)
    cards = [starts[i] for i, L in enumerate(ep['lines']) if L.get('card')]
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', str(ROOT / f'work/{eid}/video.mp4')], stdin=subprocess.PIPE)
    last = None
    for n in range(N):
        tt = n / FPS
        if tt < story_end:
            s, st, en = next(o for o in order if o[1] <= tt < o[2] or o is order[-1])
            fr = src[s]; k = int((tt - st) * FPS)
            if len(fr) > 1: P = 2 * len(fr) - 2; k = k % P; f = fr[k if k < len(fr) else P - k].copy()  # aller-retour si le plan dure plus que le clip
            else:  # image fixe : léger travelling avant
                z = 1 + .06 * (tt - st) / max(.1, en - st); M = cv2.getRotationMatrix2D((W / 2, H * .6), 0, z); f = cv2.warpAffine(fr[0], M, (W, H))
            if tt - st < .2 and s != order[0][0]: f = cv2.blur(f, (int(60 * (1 - (tt - st) / .2)) + 1, 1))  # transition « whip »
            last = f
        else:
            f = cv2.GaussianBlur(last, (0, 0), 18); a = min(1, (tt - story_end) / .4); over(f, endc, 0, 600, a)
        for i, L in enumerate(ep['lines']):
            a0, a1 = starts[i] - .1, starts[i] + len(voices[i]) / 24000 + GAP * .8
            if a0 <= tt < a1 and tt < story_end: over(f, subs[i], 0, 150, min(1, (tt - a0) / .15, (a1 - tt) / .15))
        for c0 in cards:
            if c0 <= tt < c0 + 2.6:
                k = (tt - c0); sc = min(1, k / .25) * (1 + .06 * np.sin(min(k / .25, 1) * np.pi)); fade = min(1, (c0 + 2.6 - tt) / .3)
                cc = cv2.resize(card, None, fx=max(.05, sc), fy=max(.05, sc)); over(f, cc, W // 2 - cc.shape[1] // 2, 560, fade)
        over(f, wm, W - 380, 40)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    # Son : voix + ambiance du shotengai, baissée (60 %) quand quelqu'un parle
    SR = 48000; mix = np.zeros(int(DUR * SR), np.float32); talk = np.zeros_like(mix)
    for i, v in enumerate(voices):
        v48 = np.interp(np.arange(int(len(v) * 2)) / 2, np.arange(len(v)), v).astype(np.float32); a = int(starts[i] * SR)
        mix[a:a + len(v48)] += v48[:len(mix) - a] * .75; talk[a:a + len(v48)] = 1
    k = int(.25 * SR); talk = np.convolve(talk, np.ones(k) / k, 'same')
    bed = ambiance.bed(DUR, level=.035); bed *= (1 - .6 * talk); fade = np.minimum(1, (DUR - np.arange(len(bed)) / SR) / 1.5); mix += bed * fade
    sf.write(ROOT / f'work/{eid}/audio.wav', np.clip(mix, -1, 1), SR)
    out = ROOT / f'out/{eid}.mp4'; out.parent.mkdir(exist_ok=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(ROOT / f'work/{eid}/video.mp4'), '-i', str(ROOT / f'work/{eid}/audio.wav'),
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(out)], check=True)
    print(out, round(DUR, 1), 's')
if __name__ == '__main__': main(sys.argv[1])
