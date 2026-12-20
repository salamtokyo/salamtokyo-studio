import sys
sys.path.insert(0, '/home/claude/rigx')
from rigx import *
CAST = {
 'yusuf': ('y', yusuf, None), 'amira': ('a', amira, None),
 'vendor': ('g', lambda p: generic(p, skin='#E9BC98', hair='#3A3A3A', top='#F4F1EA', pants='#2E2E34', hairstyle='short', apron='#2E4A7A', apron_txt='たい焼', headband='#FFFFFF', gray=True), None),
 'woman': ('g', lambda p: generic(p, skin='#F0C9A6', hair='#2A1E18', top='#E9A1A9', pants='#4C5D8C', shoe='#FFFFFF', hairstyle='bob'), None),
 'salaryman': ('g', lambda p: generic(p, skin='#E6B896', hair='#1A1A1A', top='#3A3F4C', pants='#3A3F4C', hairstyle='side', inner='#FFFFFF', tie='#B3392F', glasses=True), None),
 'obaachan': ('g', lambda p: generic(p, skin='#EBC7A6', hair='#B9B4AE', top='#7B5EA7', pants='#5B5466', shoe='#3A3A48', hairstyle='bun'), '#8E8A84'),
 'student': ('g', lambda p: generic(p, skin='#DDAA84', hair='#3A2A1E', top='#E8C35A', pants='#2E4A3A', shoe='#FFFFFF', hairstyle='pony'), None),
 'man': ('g', lambda p: generic(p, skin='#D9A882', hair='#2A1E18', top='#7FA7D9', pants='#3A3A3A', hairstyle='short'), None),
}
def char(name, e, p=None, **kw):
    kind, fn, bc = CAST[name]; p = p or name[:2]
    return pose(fn(p), p, kind, e, browc=bc, **kw)
def char_back(name, p=None, **kw):
    import inspect
    kind, fn, bc = CAST[name]; p = p or name[:2] + 'b'
    svg = fn(p).replace('<g id="FACE"></g>', '')
    return svg
CAST['yakivendor'] = ('g', lambda p: generic(p, skin='#E2B08A', hair='#2A1E18', top='#2E2E34', pants='#2E2E34', hairstyle='short', apron='#B3392F', apron_txt='焼鳥', headband='#F2C14E'), None)
