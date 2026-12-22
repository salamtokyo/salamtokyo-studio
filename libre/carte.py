"""Carte affichée en grand : Halal Card, ou Phrase Card dessinée d'après l'épisode (même dessin que engine/video/tpl_card.py)."""
import sys, os, json, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine', 'video'); sys.path.insert(0, R)
import tpl_card
def fais(ep, out):
    c = ep.get('carte') or {}
    if c.get('type') != 'phrase': return shutil.copy(R + '/halalcard.png', out)
    tpl_card.make(dict(card='phrase', card_jp=c['jp'], card_jp2=c.get('jp2') or ['ムスリムなので、', 'お酒や豚肉が', '食べられません。'], card_en=c.get('en', ''), card_en2=c.get('en2', '')), out)
if __name__ == '__main__': fais(json.load(open(sys.argv[1])), sys.argv[2])
