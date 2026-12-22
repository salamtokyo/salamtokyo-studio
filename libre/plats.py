"""Plats tenus en main (SVG centré sur 0,0, environ 60 unités) et leurs vrais risques halal. Un plat = une entrée de PLATS."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine', 'rigx'))
from foods import SVG as _S
from food import defs, menchi, yakitori
def ramen(m=False):
    return ('<path d="M-46 -8 H46 Q42 30 18 36 H-18 Q-42 30 -46 -8Z" fill="#B3261E" stroke="#6E130E" stroke-width="2"/><path d="M-42 2 H42" stroke="#F2C14E" stroke-width="3"/><ellipse cy="-8" rx="46" ry="13" fill="#D9A14E" stroke="#7A130E" stroke-width="3"/>'
            + ''.join(f'<path d="M{-34+k*9} -8 q6 -8 12 0 t12 0" stroke="#F6E2A6" stroke-width="3" fill="none"/>' for k in range(5)) + ('' if m else '<ellipse cx="14" cy="-13" rx="12" ry="8" fill="#FFF8EA"/><ellipse cx="14" cy="-13" rx="6" ry="4.5" fill="#F2A13A"/>') + '<rect x="-30" y="-32" width="16" height="22" rx="2" fill="#1E2A22"/><path d="M34 -14 L58 -58 M26 -14 L48 -60" stroke="#8A5A32" stroke-width="3" stroke-linecap="round"/>')
def purin(m=False):
    return ('<path d="M-26 -22 H26 L20 30 H-20Z" fill="#F6D98A" stroke="#C79A42" stroke-width="2"/><path d="M-22 14 H22 L20 30 H-20Z" fill="#8A4A1C"/><ellipse cy="-22" rx="26" ry="6" fill="#FFF3CF" stroke="#C79A42" stroke-width="2"/>'
            + ('<path d="M-16 -24 q10 14 24 2" fill="#E2B95A"/>' if m else '') + '<rect x="-18" y="-8" width="36" height="16" rx="3" fill="#fff"/><text y="4" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="11" fill="#C8372D">プリン</text><path d="M10 -24 L28 -50" stroke="#E8E8EC" stroke-width="5" stroke-linecap="round"/>')
def melonpan(m=False):
    return ('<path d="M-36 12 Q-38 -28 0 -30 Q38 -28 36 12 Q30 22 0 22 Q-30 22 -36 12Z" fill="#EBC978" stroke="#A97A2E" stroke-width="2"/><g stroke="#C79A42" stroke-width="2.4" fill="none"><path d="M-32 -6 Q0 -18 32 -6 M-35 8 Q0 -4 35 8 M-18 -26 Q-24 0 -18 20 M0 -30 V22 M18 -26 Q24 0 18 20"/></g>'
            + ('<circle cx="-30" cy="-16" r="13" fill="#FFF6DD"/>' if m else '') + '<path d="M-40 10 H40 L34 34 H-34Z" fill="#fff" opacity=".9"/>')
def _w(f): return lambda m=False: f'<g>{f()}</g>'
PLATS = {
 'taiyaki': ('Taiyaki', _S['taiyaki'], "gâteau en forme de poisson, pâte et anko (haricots rouges). Risque : parfois du saindoux ou de l'alcool dans certaines pâtes ou garnitures."),
 'senbei': ('Senbei', _S['senbei'], "cracker de riz grillé. Risque : le glaçage sauce soja ou mirin peut contenir de l'alcool. Le shio-senbei (riz et sel) n'en a normalement pas."),
 'dango': ('Dango', _S['dango'], "boulettes de riz gluant. Risque : la sauce mitarashi contient souvent du mirin. L'anko ou le kinako sont en général sans alcool."),
 'onigiri': ('Onigiri', _S['onigiri'], "boulette de riz et nori. Risques : garnitures au porc, assaisonnement au mirin ou au saké, additifs d'origine animale. Même le saumon ou l'umeboshi demandent de lire l'étiquette."),
 'menchi': ('Menchi-katsu', _w(menchi), "steak haché pané. Risques : souvent un mélange bœuf et porc, viande non halal, friture dans du saindoux. Presque jamais halal hors boutique certifiée."),
 'yakitori': ('Yakitori', _w(yakitori), "brochette de poulet. Risques : poulet non halal, sauce tare au mirin et au saké, même grill que le porc. Jamais sûr hors boutique certifiée."),
 'ramen': ('Ramen', ramen, "nouilles en bouillon. Risques : bouillon et chashu de porc, tare au mirin ou au saké, y compris dans un bouillon annoncé au poulet. Il existe des adresses halal certifiées et des ramen végétaliens, à vérifier quand même."),
 'purin': ('Purin', purin, "flan au caramel. Risque : gélatine (ゼラチン) souvent de porc quand l'origine n'est pas écrite ; certains sont faits seulement avec œufs, lait et sucre."),
 'melonpan': ('Melon pan', melonpan, "pain sucré croustillant. Risques : shortening ou margarine d'origine inconnue, parfois saindoux (ラード), parfois liqueur (洋酒)."),
}
