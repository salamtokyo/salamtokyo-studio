"""Mini Amira façon animé : juste sa tête (un peu plus grosse), son buste et sa petite main qui montre. Pas de fond.
Chaque pose existe bouche fermée (<pose>.png) et bouche ouverte (<pose>_b.png), pour qu'elle parle.
python machine/mini.py  ->  machine/mini/*.png"""
import pathlib, sys, re
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'libre'))
import cairosvg, rigx
from PIL import Image, ImageFilter
SKIN = '#D9A27E'
DOIGT = f'<rect x="144.5" y="262" width="7" height="22" rx="3.5" fill="{SKIN}"/>'      # index tendu, dans l'axe de l'avant-bras
POSES = {  # bras droit (côté droit de l'image) : cible de la main ; gauche : repos ou cible
    'pointe_droite': dict(R=(246, 150), doigt=True),
    'pointe_haut': dict(R=(212, 70), doigt=True),
    'pointe_bas': dict(R=(222, 236), doigt=True),
    'explique': dict(R=(178, 120), doigt=True, L=(70, 214)),
    'salue': dict(R=(196, 70), doigt=False),
}

def buste(pose, ouverte):
    P = POSES[pose]; svg = rigx.amira('mz')
    aR = rigx.ik((148, 160), P['R'], 50, 56); aL = rigx.ik((52, 160), P['L'], 50, 56, True) if P.get('L') else (10, 6)
    e = rigx.ex('friendly'); e['mouth'] = .55 if ouverte else 0; e['smile'] = .9; e['lookx'] = .5 if 'droite' in pose else 0; e['looky'] = .5 if pose == 'pointe_bas' else -.3 if pose == 'pointe_haut' else 0
    o = rigx.pose(svg, 'mz', 'a', e, armR=aR, armL=aL, holdR=DOIGT if P['doigt'] else '', armR_front=True, head=-4)
    rest, head = rigx._grab(o, 'mzHead')                         # tête plus grosse (style mini / chibi)
    k = rest.rindex('</g>'); o = rest[:k] + f'<g transform="translate(100 150) scale(1.32) translate(-100 -150)">{head}</g>' + rest[k:]
    full = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 20 270 240" width="810" height="720"><defs>{""}</defs>{o}</svg>'
    im = Image.open(__import__('io').BytesIO(cairosvg.svg2png(bytestring=full.encode()))).convert('RGBA')
    # le bas du buste s'efface doucement (coupe propre, façon incrustation d'animé)
    a = im.getchannel('A'); w, h = im.size; fade = Image.linear_gradient('L').resize((w, h))
    m = Image.new('L', (w, h), 255); cut = int(h * .80)
    for y in range(cut, h): m.paste(int(255 * (1 - (y - cut) / (h - cut))), (0, y, w, y + 1))
    from PIL import ImageChops
    im.putalpha(ImageChops.multiply(a, m))
    return im.crop(im.getbbox())

if __name__ == '__main__':
    d = ROOT / 'machine/mini'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for p in POSES:
        for b in (False, True): buste(p, b).save(d / f"{p}{'_b' if b else ''}.png")
    print(sorted(x.name for x in d.glob('*.png')))
