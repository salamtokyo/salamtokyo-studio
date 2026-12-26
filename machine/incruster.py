"""Incruste la vraie page du guide (machine/guide/pNN.png) ou la vraie Halal Card (machine/guide/halalcard.png)
pendant les ~3 secondes qui précèdent le carton de fin « Comment HALAL ». Ne touche qu'à out/<id>.mp4.
python machine/incruster.py <id> <page>   (page = p15, p17, p22, p25, p42 ou halalcard)"""
import json, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H = 1080, 1920

def duree(mp4):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4]))

def debut_fin(mp4, d):
    """Repère le passage au carton de fin : la plus forte coupure d'image dans les 9 dernières secondes."""
    a = max(0, d - 9)
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.2f}', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'gray', '-vf', 'scale=108:192', '-'],
                       capture_output=True).stdout
    f = np.frombuffer(b, np.uint8).reshape(-1, 192, 108).astype(np.int16)
    if len(f) < 10: return d - 4
    diff = [np.abs(f[i] - f[i - 1]).mean() for i in range(1, len(f))]
    t = a + (int(np.argmax(diff)) + 1) / 30
    return t if d - 8 <= t <= d - 1.5 else d - 4

def calque(page, dest):
    img = Image.open(ROOT / f'machine/guide/{page}.png').convert('RGBA')
    fond = Image.new('RGBA', (W, H), (20, 26, 22, 185))
    if page == 'halalcard':
        img = img.resize((int(img.width * 1380 / img.height), 1380)); titre = 'THE HALAL CARD'
    else:
        img = img.resize((860, int(img.height * 860 / img.width))); titre = f'SALAM TOKYO GUIDE · PAGE {int(page[1:])}'
    x, y = (W - img.width) // 2, (H - img.height) // 2 + 170
    cadre = Image.new('RGBA', (img.width + 24, img.height + 24), (255, 255, 255, 255))
    fond.alpha_composite(cadre, (x - 12, y - 12)); fond.alpha_composite(img, (x, y))
    dr = ImageDraw.Draw(fond)
    try: fnt = ImageFont.truetype(str(ROOT / 'libre/fonts/Fredoka-700.woff2'), 54)
    except Exception: fnt = ImageFont.load_default()
    tw = dr.textlength(titre, font=fnt); dr.text(((W - tw) / 2, y - 100), titre, font=fnt, fill=(251, 246, 238, 255))
    fond.save(dest)

def main(eid, page):
    mp4 = str(ROOT / f'out/{eid}.mp4'); d = duree(mp4); t1 = debut_fin(mp4, d); t0 = max(0.5, t1 - 3.0)
    ov = f'/tmp/calque_{eid}.png'; calque(page, ov); tmp = f'/tmp/inc_{eid}.mp4'
    fc = (f"[1:v]format=rgba,fade=t=in:st={t0:.2f}:d=0.25:alpha=1,fade=t=out:st={t1 - 0.2:.2f}:d=0.2:alpha=1[o];"
          f"[0:v][o]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})',format=yuv420p[v]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-loop', '1', '-t', f'{d:.2f}', '-i', ov, '-filter_complex', fc,
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-c:a', 'copy',
                    '-movflags', '+faststart', tmp], check=True)
    pathlib.Path(tmp).replace(mp4)
    print(eid, page, f'incrusté de {t0:.1f} s à {t1:.1f} s (durée {d:.1f} s)')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
