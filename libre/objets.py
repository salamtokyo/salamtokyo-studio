"""Objets tenus en main, dessinés dans le style de la série (jamais d'emoji).
Chaque objet : SVG dans le repère de la main (la main est en 0,0 ; environ 60 unités de haut).
Un emoji écrit par erreur est traduit vers l'objet dessiné ; un emoji inconnu n'affiche rien."""
import re

def billet(n=1):
    one = ('<rect x="0" y="0" width="62" height="30" rx="2.5" fill="#B8CBE0" stroke="#5E7896" stroke-width="1.6"/>'
           '<rect x="3" y="3" width="56" height="24" rx="1.5" fill="none" stroke="#7F98B5" stroke-width="1"/>'
           '<circle cx="44" cy="15" r="8" fill="#DCE6F1" stroke="#7F98B5" stroke-width="1"/>'
           '<text x="16" y="13" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="8.5" fill="#2E4A6B">1000</text>'
           '<text x="16" y="24" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="7.5" fill="#2E4A6B">千円</text>'
           '<text x="44" y="18" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="7" fill="#5E7896">日本</text>')
    s = ''.join(f'<g transform="rotate({-8 + 9 * k} 6 28) translate({3 * k} {-2 * k})">{one}</g>' for k in range(n))
    return f'<g transform="translate(-8 -24)">{s}</g>'

def telephone():
    return ('<g transform="translate(-14 -50)"><rect x="0" y="0" width="30" height="54" rx="6" fill="#1E1A17"/>'
            '<rect x="2.5" y="5" width="25" height="44" rx="2.5" fill="#2F6B4F"/>'
            '<text x="15" y="19" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="5.6" fill="#fff">SALAM</text>'
            '<text x="15" y="26" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="5.6" fill="#F2C94C">TOKYO</text>'
            '<rect x="6" y="31" width="18" height="2" rx="1" fill="#E8F1EC"/><rect x="6" y="35" width="14" height="2" rx="1" fill="#E8F1EC"/><rect x="6" y="39" width="16" height="2" rx="1" fill="#E8F1EC"/>'
            '<rect x="11" y="2" width="8" height="1.6" rx=".8" fill="#55504A"/></g>')

def hijab():
    # foulard plié qui pend de la main, motif kimono (vagues seigaiha) sur indigo, bordure rose
    vag = ''.join(f'<path d="M{x} {y} a7 7 0 0 1 14 0" fill="none" stroke="#F4E9DA" stroke-width="1.6"/><path d="M{x+3} {y} a4 4 0 0 1 8 0" fill="none" stroke="#F4E9DA" stroke-width="1.2"/>'
                  for y in range(14, 78, 8) for x in range(-28 + (4 if (y // 8) % 2 else -3), 26, 14))
    return ('<defs><clipPath id="hjclip"><path d="M-22 -4 Q0 -10 22 -4 L30 74 Q0 84 -30 74 Z"/></clipPath></defs>'
            '<path d="M-22 -4 Q0 -10 22 -4 L30 74 Q0 84 -30 74 Z" fill="#2B3A67"/>'
            f'<g clip-path="url(#hjclip)">{vag}</g>'
            '<path d="M-30 74 Q0 84 30 74 L29 66 Q0 76 -29 66 Z" fill="#E8A0B4"/>'
            '<path d="M-6 -6 Q-2 30 -10 76 M8 -6 Q12 32 6 78" stroke="#000" stroke-opacity=".16" stroke-width="3" fill="none"/>'
            '<path d="M-22 -4 Q0 -10 22 -4 L22 2 Q0 -4 -22 2 Z" fill="#E8A0B4"/>')

def valise():
    return ('<g transform="translate(0 4)"><path d="M-9 0 V-8 Q-9 -12 -5 -12 H5 Q9 -12 9 -8 V0" fill="none" stroke="#3A3F4C" stroke-width="4"/>'
            '<rect x="-24" y="0" width="48" height="62" rx="8" fill="#4A6FA5" stroke="#2E4A73" stroke-width="2"/>'
            '<path d="M-12 4 V58 M0 4 V58 M12 4 V58" stroke="#2E4A73" stroke-width="2"/>'
            '<circle cx="-16" cy="64" r="3.5" fill="#2A2420"/><circle cx="16" cy="64" r="3.5" fill="#2A2420"/></g>')

def sac():
    return ('<path d="M-10 2 Q-10 -12 0 -12 Q10 -12 10 2" fill="none" stroke="#C8372D" stroke-width="3"/>'
            '<path d="M-20 2 H20 L24 50 H-24 Z" fill="#F4E04D" stroke="#C9A92C" stroke-width="1.5"/>'
            '<text x="0" y="32" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="12" fill="#C8372D">安</text>')

def cadeau():
    return ('<g transform="translate(-20 -40)"><rect x="0" y="8" width="40" height="34" rx="3" fill="#E8A0B4"/><rect x="-2" y="0" width="44" height="10" rx="2" fill="#F2B8C8"/>'
            '<rect x="17" y="0" width="6" height="42" fill="#2F6B4F"/><path d="M20 0 Q8 -12 6 -2 Q8 2 20 0 Q32 -12 34 -2 Q32 2 20 0Z" fill="#2F6B4F"/></g>')

def ticket():
    return ('<g transform="translate(-6 -22) rotate(-6)"><rect x="0" y="0" width="52" height="24" rx="3" fill="#F6E7B8" stroke="#B9953F" stroke-width="1.4"/>'
            '<circle cx="0" cy="12" r="4" fill="#fff"/><circle cx="52" cy="12" r="4" fill="#fff"/>'
            '<text x="26" y="16" text-anchor="middle" font-family="Noto Sans CJK JP" font-weight="900" font-size="9" fill="#7A5A1E">乗車券</text></g>')

def gobelet():
    return ('<path d="M-14 -46 H14 L11 2 H-11 Z" fill="#F4F1EA" stroke="#C9C1B3" stroke-width="1.5"/><rect x="-15" y="-50" width="30" height="6" rx="2" fill="#6B4A35"/>'
            '<rect x="-12" y="-30" width="24" height="12" fill="#2F6B4F"/>')

def parapluie():
    return ('<path d="M0 6 V-70" stroke="#5B5F66" stroke-width="3"/><path d="M0 6 q0 8 -7 8" stroke="#5B5F66" stroke-width="3" fill="none"/>'
            '<path d="M-46 -64 Q0 -112 46 -64 Q34 -72 23 -64 Q12 -72 0 -64 Q-12 -72 -23 -64 Q-34 -72 -46 -64Z" fill="#E9E4D8" stroke="#BDB6A8" stroke-width="1.5"/>')

def eventail():
    return ('<path d="M0 0 L-34 -44 Q0 -64 34 -44 Z" fill="#F4E9DA" stroke="#B9953F" stroke-width="1.5"/>'
            + ''.join(f'<path d="M0 0 L{x} {-44 - (16 - abs(x) / 3) * .9:.0f}" stroke="#B9953F" stroke-width=".8"/>' for x in range(-28, 30, 8)) + '<circle r="3" fill="#7A5A1E"/>')

def umeshu():
    # verre de umeshu (vin de prune) : verre bas, liquide ambré, glaçons, une prune
    return ('<path d="M-15 -44 H15 L12 2 Q0 6 -12 2 Z" fill="#EAF2F4" fill-opacity=".55" stroke="#9FB3B8" stroke-width="1.5"/>'
            '<path d="M-13.6 -26 H13.6 L12 2 Q0 6 -12 2 Z" fill="#D9892B" fill-opacity=".85"/>'
            '<rect x="-9" y="-30" width="9" height="9" rx="1.5" fill="#F7FBFC" fill-opacity=".8" stroke="#C9D8DC" stroke-width=".8" transform="rotate(-12 -4 -25)"/>'
            '<rect x="1" y="-27" width="8" height="8" rx="1.5" fill="#F7FBFC" fill-opacity=".8" stroke="#C9D8DC" stroke-width=".8" transform="rotate(10 5 -23)"/>'
            '<circle cx="2" cy="-8" r="5" fill="#B5652A"/><path d="M-11 -40 V-4" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>')

def the():
    # verre de thé oolong glacé : liquide brun clair, glaçons
    return ('<path d="M-13 -50 H13 L11 2 Q0 6 -11 2 Z" fill="#EAF2F4" fill-opacity=".55" stroke="#9FB3B8" stroke-width="1.5"/>'
            '<path d="M-12.4 -36 H12.4 L11 2 Q0 6 -11 2 Z" fill="#B07A3E" fill-opacity=".8"/>'
            '<rect x="-8" y="-40" width="8" height="8" rx="1.5" fill="#F7FBFC" fill-opacity=".8" stroke="#C9D8DC" stroke-width=".8" transform="rotate(-10 -4 -36)"/>'
            '<rect x="1" y="-37" width="8" height="8" rx="1.5" fill="#F7FBFC" fill-opacity=".8" stroke="#C9D8DC" stroke-width=".8" transform="rotate(12 5 -33)"/>'
            '<path d="M-10 -46 V-4" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>')

def soba():
    # bol de soba chaud (年越しそば) : bol laqué rouge et noir, bouillon, nouilles, ciboule, kamaboko, vapeur
    return ('<path d="M-30 -30 H30 Q28 2 0 6 Q-28 2 -30 -30 Z" fill="#2A1A14" stroke="#14100C" stroke-width="1.5"/>'
            '<path d="M-27 -27 H27 Q25 -2 0 2 Q-25 -2 -27 -27 Z" fill="#B3262A"/>'
            '<ellipse cx="0" cy="-30" rx="30" ry="6" fill="#7A4A26"/>'
            + ''.join(f'<path d="M{x} -31 q4 -3 8 0" stroke="#C9B48A" stroke-width="2.2" fill="none"/>' for x in range(-22, 18, 7))
            + '<circle cx="-12" cy="-32" r="2.4" fill="#5FA84A"/><circle cx="-6" cy="-29" r="2" fill="#5FA84A"/>'
              '<ellipse cx="11" cy="-31" rx="6" ry="3" fill="#F6F0EA" stroke="#E07A8A" stroke-width="1.6"/>'
              '<path d="M-10 -42 q-5 -7 0 -14 M2 -44 q-5 -7 0 -14 M14 -42 q-5 -7 0 -14" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="2.4" fill="none" stroke-linecap="round"/>')

def zaru():
    # soba froides sur plateau de bambou (zaru) + petite coupelle de sel
    return ('<rect x="-34" y="-14" width="68" height="16" rx="3" fill="#C9A46A" stroke="#8C6A38" stroke-width="1.5"/>'
            + ''.join(f'<path d="M{x} -13 V1" stroke="#A9864E" stroke-width="1"/>' for x in range(-30, 34, 6))
            + '<path d="M-26 -14 Q-20 -30 -8 -26 Q0 -34 10 -26 Q22 -30 26 -14 Z" fill="#8E7A5A"/>'
            + ''.join(f'<path d="M{x} -16 q3 -8 6 0" stroke="#6E5C40" stroke-width="1.4" fill="none"/>' for x in range(-22, 22, 6))
            + '<path d="M-8 -30 l3 -3 l3 3 l3 -3" stroke="#2E4A2E" stroke-width="1.6" fill="none"/>'
              '<ellipse cx="28" cy="-20" rx="9" ry="4" fill="#F4F1EA" stroke="#B9B2A4" stroke-width="1.2"/><ellipse cx="28" cy="-21" rx="5" ry="1.8" fill="#FFFFFF"/>')

def hashi():
    # baguettes qui soulèvent des soba (les nouilles pendent), tenues à la main
    return ('<path d="M-6 4 L30 -44" stroke="#8C5A2E" stroke-width="3.2" stroke-linecap="round"/><path d="M2 6 L36 -40" stroke="#A8703C" stroke-width="3.2" stroke-linecap="round"/>'
            + ''.join(f'<path d="M{20+k*2} -30 q{-4+k} 14 {-1+k*.5} 30 q{3-k} 10 {-2} 18" stroke="#8E7A5A" stroke-width="2.4" fill="none" stroke-linecap="round"/>' for k in range(5)))

def amazake():
    # gobelet en papier d'amazake chaud : boisson blanche et épaisse, vapeur
    return ('<path d="M-16 -34 L16 -34 L12 4 L-12 4 Z" fill="#FBF7EF" stroke="#C9BFAE" stroke-width="1.6"/>'
            '<path d="M-14 -18 L14 -18 L13 -10 L-13 -10 Z" fill="#D2452A"/>'
            '<ellipse cx="0" cy="-34" rx="16" ry="4" fill="#F4EEE2" stroke="#C9BFAE" stroke-width="1.2"/>'
            '<ellipse cx="0" cy="-34" rx="12" ry="2.6" fill="#FFFFFF"/>'
            '<path d="M-6 -42 q-5 -7 0 -14 M5 -43 q-5 -7 0 -14" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="2.4" fill="none" stroke-linecap="round"/>')

OBJETS = {'billet': lambda: billet(1), 'billets': lambda: billet(3), 'telephone': telephone, 'hijab': hijab, 'valise': valise, 'sac': sac,
          'cadeau': cadeau, 'ticket': ticket, 'gobelet': gobelet, 'parapluie': parapluie, 'eventail': eventail, 'umeshu': umeshu, 'the': the, 'soba': soba, 'zaru': zaru, 'hashi': hashi, 'amazake': amazake}
EMOJIS = {'💴': 'billet', '💵': 'billet', '💶': 'billet', '💷': 'billet', '💸': 'billets', '💰': 'billets', '📱': 'telephone', '📲': 'telephone',
          '🧕': 'hijab', '🧣': 'hijab', '🧳': 'valise', '🛍': 'sac', '🛍️': 'sac', '🎁': 'cadeau', '🎫': 'ticket', '🎟': 'ticket', '🎟️': 'ticket',
          '☕': 'gobelet', '🥤': 'gobelet', '🧋': 'gobelet', '☂': 'parapluie', '☂️': 'parapluie', '🌂': 'parapluie', '🪭': 'eventail', '🍹': 'umeshu', '🍸': 'umeshu', '🍷': 'umeshu', '🥃': 'umeshu', '🍵': 'the', '🍜': 'soba', '🥢': 'zaru'}

def nom(o):
    """Nom de l'objet dessiné (ou '' s'il n'existe pas)."""
    o = (o or '').strip()
    if o in OBJETS: return o
    if o in EMOJIS: return EMOJIS[o]
    o2 = re.sub('\ufe0f', '', o)
    return EMOJIS.get(o2, '')

def svg(o):
    n = nom(o); return OBJETS[n]() if n else ''
