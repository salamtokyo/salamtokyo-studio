"""Personnages Salam Tokyo, dessinés par le moteur d'origine (rigx.py). qui -> (dessin, genre de squelette, taille, couleur des sourcils)."""
from rigx import yusuf, amira, generic, pose, ex, mix, lerp, ik, place, face, EX, CARD
G = lambda **k: (lambda p, **t: generic(p, **{**k, **t}))
PERSOS = {
 'yusuf': (yusuf, 'y', 1.74, None), 'amira': (amira, 'a', 1.62, None),
 'vendeur': (G(skin='#E9BC98', hair='#2A1E18', top='#F4F1EA', pants='#2E2E34', hairstyle='short', apron='#2E4A7A'), 'g', 1.70, None),
 'obaachan': (G(skin='#EBC7A6', hair='#B9B4AE', top='#7B5EA7', pants='#5B5466', shoe='#3A3A48', hairstyle='bun'), 'g', 1.62, '#8E8A84'),
 'femme': (G(skin='#F0C9A6', hair='#2A1E18', top='#E9A1A9', pants='#4C5D8C', shoe='#FFFFFF', hairstyle='bob'), 'g', 1.60, None),
 'homme': (G(skin='#E6B896', hair='#1A1A1A', top='#3A3F4C', pants='#3A3F4C', hairstyle='side', inner='#FFFFFF', tie='#B3392F', glasses=True), 'g', 1.72, None),
}
NOMS = {'yusuf': 'YUSUF', 'amira': 'AMIRA', 'vendeur': 'SELLER', 'obaachan': 'OBAACHAN', 'femme': 'YOUNG WOMAN', 'homme': 'OFFICE WORKER'}
MARCHANDS = ['vendeur', 'obaachan']; CLIENTS = ['femme', 'homme']; JAPONAIS = MARCHANDS + CLIENTS
VOIX_GEMINI = {'yusuf': 'Fenrir', 'amira': 'Zephyr', 'obaachan': 'Gacrux', 'vendeur': 'Puck', 'femme': 'Leda', 'homme': 'Charon'}
