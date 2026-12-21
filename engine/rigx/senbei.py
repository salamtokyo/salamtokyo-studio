"""Senbei (rice cracker) and the small Phrase Card held in hand — EP24."""
def senbei(bitten=False):
    bite = ('<circle cx="30" cy="-18" r="15" fill="#000"/><circle cx="40" cy="-2" r="11" fill="#000"/>' if bitten else '')
    mask = f'<mask id="sbm{int(bitten)}"><rect x="-60" y="-60" width="120" height="120" fill="#fff"/>{bite.replace("#000", "#000")}</mask>' if bitten else ''
    m = f' mask="url(#sbm1)"' if bitten else ''
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#8E5A26" opacity=".55"/>' for x, y in [(-14, -8), (6, -16), (16, 4), (-6, 12), (-22, 6), (10, 16), (20, -8), (-2, -2)])
    return (f'<g>{mask}<g{m}><circle cx="1.5" cy="2.5" r="30" fill="#5E3A14" opacity=".3"/>'
            f'<circle r="30" fill="#D9A766" stroke="#8A5A26" stroke-width="2"/><circle r="24" fill="#E4BA7E"/>'
            f'<path d="M-18,-12 C-8,-20 8,-20 16,-14" stroke="#F6DDB0" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-20 -6 L20 -10 M-21 4 L21 0 M-18 14 L18 10" stroke="#9A6430" stroke-width="2" opacity=".45"/>{dots}</g></g>')
PCARD = ('<g transform="translate(-6 -62)"><rect x="0" y="0" width="42" height="64" rx="5" fill="#FBF6EE" stroke="#2F6B4F" stroke-width="2"/>'
         '<rect x="4" y="4" width="34" height="10" rx="2" fill="#2F6B4F"/><text x="21" y="12" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="5" fill="#fff">PHRASE CARD</text>'
         '<text x="21" y="26" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="6.4" fill="#1F2A24">フレーズ</text>'
         + ''.join(f'<rect x="6" y="{31+k*5}" width="{30-(k%2)*6}" height="2" rx="1" fill="#8A847C"/>' for k in range(3))
         + '<rect x="6" y="48" width="30" height="4" rx="1.5" fill="#C8372D"/><rect x="6" y="54" width="30" height="4" rx="1.5" fill="#2F6B4F"/></g>')
