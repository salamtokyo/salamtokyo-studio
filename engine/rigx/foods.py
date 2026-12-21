"""Aliments du modèle d'épisode : dessin tenu en main (SVG) + texture posée sur la plaque du stand (PNG)."""
from food import taiyaki
from senbei import senbei
def dango(bitten=False):
    balls = [(0, -22), (0, 0), (0, 22)][1 if bitten else 0:]
    b = ''.join(f'<circle cx="{x+1.5}" cy="{y+2.5}" r="11" fill="#5E3A14" opacity=".25"/><circle cx="{x}" cy="{y}" r="11" fill="#F2E2C8" stroke="#B89466" stroke-width="1.5"/>'
                f'<path d="M{x-10},{y-3} C{x-4},{y-9} {x+4},{y-9} {x+10},{y-3} C{x+8},{y+6} {x-8},{y+6} {x-10},{y-3}Z" fill="#B8742C" opacity=".85"/>'
                f'<ellipse cx="{x-4}" cy="{y-5}" rx="3" ry="2" fill="#FFF4DC" opacity=".8"/>' for x, y in balls)
    return f'<g transform="rotate(-20)"><rect x="-1.6" y="-40" width="3.2" height="80" rx="1.5" fill="#D8B27A" stroke="#9A7440" stroke-width=".8"/>{b}</g>'
def onigiri(bitten=False):
    tri = "M0,-30 C8,-30 30,8 30,16 C30,26 22,28 0,28 C-22,28 -30,26 -30,16 C-30,8 -8,-30 0,-30Z"
    bite = '<circle cx="-4" cy="-30" r="13" fill="#000"/>' if bitten else ''
    m = f'<mask id="onm"><rect x="-60" y="-60" width="120" height="120" fill="#fff"/>{bite}</mask>' if bitten else ''
    return (f'<g>{m}<g{" mask=\"url(#onm)\"" if bitten else ""}><path d="{tri}" fill="#5E3A14" opacity=".2" transform="translate(1.5 2.5)"/>'
            f'<path d="{tri}" fill="#FBFAF4" stroke="#C9C2B0" stroke-width="1.6"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#E6E0D0"/>' for x, y in [(-10, -6), (6, -12), (12, 6), (-16, 10), (2, 2), (16, 14)])
            + '<rect x="-17" y="8" width="34" height="21" rx="3" fill="#1E2A22"/><path d="M-15,12 L15,12" stroke="#2E3F33" stroke-width="2"/></g></g>')
SVG = {'taiyaki': lambda bitten=False: taiyaki() if not bitten else f'<g>{taiyaki()}<circle cx="-46" cy="-2" r="14" fill="#F3E2C6"/><circle cx="-46" cy="-2" r="11" fill="#5A1E18" opacity=".85"/></g>',
       'senbei': senbei, 'dango': dango, 'onigiri': onigiri}
OFFX = {'taiyaki': -14, 'senbei': -8, 'dango': -4, 'onigiri': -6}
SIZE3D = {'taiyaki': (.22, .1375), 'senbei': (.17, .17), 'dango': (.22, .09), 'onigiri': (.15, .14)}
NAMES = {'taiyaki': 'たい焼き', 'senbei': 'せんべい', 'dango': 'だんご', 'onigiri': 'おにぎり'}
def texture(food, out):
    """PNG vu de dessus pour la plaque du décor 3D (taiyaki.png et senbei.png existent déjà)."""
    from PIL import Image, ImageDraw, ImageFilter
    W, H = (512, 210) if food == 'dango' else (256, 240)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if food == 'dango':
        d.rectangle((20, 100, 492, 110), fill=(216, 178, 122, 255))
        for k in range(3):
            x = 130 + k * 120; d.ellipse((x - 55, 50, x + 55, 160), fill=(242, 226, 200, 255), outline=(184, 148, 102, 255), width=4)
            d.chord((x - 52, 54, x + 52, 156), 180, 360, fill=(184, 116, 44, 230))
    elif food == 'onigiri':
        d.polygon([(128, 12), (240, 220), (16, 220)], fill=(251, 250, 244, 255), outline=(201, 194, 176, 255))
        d.rectangle((70, 150, 186, 228), fill=(30, 42, 34, 255))
    im.filter(ImageFilter.GaussianBlur(.8)).save(out)
