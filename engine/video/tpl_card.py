"""Grande carte affichée à l'écran : Halal Card (fichier existant) ou Phrase Card dessinée d'après l'épisode."""
import json, os, sys, shutil
from PIL import Image, ImageDraw, ImageFont
def make(ep, out):
    if ep.get('card', 'phrase') == 'halal':
        shutil.copy('/home/claude/video/halalcard.png', out); return
    W, H = 1080, 1920; G = '#2F6B4F'; BG = '#E9F2EC'
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
    if not os.path.exists(FR): FR = FR.replace('Bold', 'Regular')
    if not os.path.exists(FB): FB = FR
    f = lambda p, s: ImageFont.truetype(p, s, index=0)
    d.ellipse((860, -160, 1240, 220), fill='#D5E6DB'); d.ellipse((-160, 1700, 200, 2060), fill='#D5E6DB')
    d.rounded_rectangle((300, 92, 780, 150), 29, fill=G); d.text((540, 121), 'SHOW THIS TO THE STAFF', font=f(FB, 30), fill='white', anchor='mm')
    d.text((540, 250), 'Phrase Card', font=f(FB, 104), fill='#1F2A24', anchor='mm'); d.text((540, 350), 'フレーズカード', font=f(FR, 54), fill=G, anchor='mm')
    d.rounded_rectangle((70, 440, 1010, 1130), 40, fill='white')
    q = ep['card_jp'][:5]; r = ep.get('card_jp2', ['イスラム教徒なので、', 'お酒や豚肉が', '食べられません。'])[:3]
    y = 520
    for t in q:
        sz = 66
        while d.textlength(t, font=f(FB, sz)) > 880 and sz > 40: sz -= 2
        d.text((540, y), t, font=f(FB, sz), fill='#1F2A24', anchor='mm'); y += 88
    y += 20
    for t in r: d.text((540, y), t, font=f(FB, 50), fill='#3B4A42', anchor='mm'); y += 70
    y = 1200
    for t in [ep.get('card_en', ''), ep.get('card_en2', "I'm Muslim, so I can't eat pork or anything with alcohol.")]:
        sz = 34
        while d.textlength(t, font=f(FR, sz)) > 940 and sz > 22: sz -= 1
        d.text((540, y), t, font=f(FR, sz), fill='#4A5550', anchor='mm'); y += 52
    for i, (jt, et, c) in enumerate([('はい、入っています', 'Yes, it does', '#C8372D'), ('いいえ、入っていません', "No, it doesn't", '#2F6B4F'), ('わかりません', 'Not sure', '#8A8F8C')]):
        y0 = 1360 + i * 150; d.rounded_rectangle((70, y0, 1010, y0 + 125), 26, fill=c)
        d.text((540, y0 + 48), jt, font=f(FB, 52), fill='white', anchor='mm'); d.text((540, y0 + 98), et, font=f(FR, 28), fill='white', anchor='mm')
    d.text((540, 1870), "From the Salam Tokyo guide · Phrase Cards", font=f(FR, 30), fill='#3B4A42', anchor='mm')
    im.save(out)
if __name__ == '__main__':
    ep = json.load(open(sys.argv[1])); make(ep, f"/home/claude/video/{ep['id']}_card.png"); print('carte OK')
