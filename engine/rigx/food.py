"""Semi-realistic food (SVG gradients + procedural texture), sized ~100 units, centred at origin."""
def defs(u='f'):
    return f'''<radialGradient id="{u}tg" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#F2C27A"/><stop offset=".55" stop-color="#D98F3C"/><stop offset=".85" stop-color="#A9601F"/><stop offset="1" stop-color="#7A3E12"/></radialGradient>
<filter id="{u}bake" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="4" result="n"/>
<feDiffuseLighting in="n" surfaceScale="2.2" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>
<feComponentTransfer in="l" result="l2"><feFuncR type="linear" slope=".45" intercept=".6"/><feFuncG type="linear" slope=".45" intercept=".6"/><feFuncB type="linear" slope=".45" intercept=".6"/></feComponentTransfer>
<feComposite in="l2" in2="SourceAlpha" operator="in" result="lt"/><feBlend in="SourceGraphic" in2="lt" mode="multiply"/></filter>
<filter id="{u}crumb" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9" result="n"/>
<feDiffuseLighting in="n" surfaceScale="3" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="50"/></feDiffuseLighting>
<feComponentTransfer in="l" result="l2"><feFuncR type="linear" slope=".5" intercept=".55"/><feFuncG type="linear" slope=".5" intercept=".55"/><feFuncB type="linear" slope=".5" intercept=".55"/></feComponentTransfer>
<feComposite in="l2" in2="SourceAlpha" operator="in" result="lt"/><feBlend in="SourceGraphic" in2="lt" mode="multiply"/></filter>
<radialGradient id="{u}mg" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#E9B46A"/><stop offset=".6" stop-color="#C47F33"/><stop offset="1" stop-color="#8A4E1C"/></radialGradient>
<radialGradient id="{u}yg" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#C9783A"/><stop offset=".6" stop-color="#8E4418"/><stop offset="1" stop-color="#4E220A"/></radialGradient>
<linearGradient id="{u}glz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/></linearGradient>'''
def taiyaki(u='f'):
    body = "M-46,0 C-40,-20 -18,-30 8,-27 C20,-26 28,-22 34,-17 L50,-30 C47,-14 47,14 50,30 L34,17 C28,22 20,26 8,27 C-18,30 -40,20 -46,0Z"
    scales = ''.join(f'<path d="M{-16+k*11},{r*9-6} q7,6 0,12" stroke="#8A4A14" stroke-opacity=".5" stroke-width="2.2" fill="none"/><path d="M{-15+k*11},{r*9-5} q5,5 0,10" stroke="#FFD9A0" stroke-opacity=".45" stroke-width="1.2" fill="none"/>' for k in range(4) for r in (-1, 0, 1))
    return (f'<g><path d="{body}" fill="#5E2E0C" transform="translate(1.5 2.5)" opacity=".35"/>'
            f'<path d="{body}" fill="url(#{u}tg)" filter="url(#{u}bake)" stroke="#6E3610" stroke-width="1.6"/>'
            + '<path d="M-44,6 C-30,24 0,30 30,20 L34,17 C24,26 -8,33 -30,24 C-38,20 -44,12 -44,6Z" fill="#7A3E12" opacity=".55"/>'
            + '<path d="M-14,26 C-6,30 6,30 14,27 C8,31 -6,32 -14,26Z" fill="#4A1A14"/><path d="M-12,27 C-4,29 4,29 10,27" stroke="#7A2A22" stroke-width="1.6" fill="none"/>'
            + scales +
            f'<path d="M-30,-6 C-22,-14 -10,-16 2,-14" stroke="#FFE3B0" stroke-opacity=".7" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-32" cy="-5" r="3.6" fill="#7A3E12"/><circle cx="-32" cy="-5" r="1.6" fill="#3A1A06"/>'
            f'<path d="M-44,2 q-3,3 0,6" stroke="#6E3610" stroke-width="1.6" fill="none"/>'
            f'<path d="M36,-14 l8,-6 M36,14 l8,6 M38,-6 l9,-1 M38,6 l9,1" stroke="#8A4A18" stroke-width="1.6"/>'
            f'<path d="M8,-26 C14,-34 24,-34 26,-24" fill="#C47A2E" stroke="#6E3610" stroke-width="1.4"/></g>')
def menchi(u='f'):
    return (f'<g><ellipse cx="0" cy="-4" rx="36" ry="26" fill="url(#{u}mg)" filter="url(#{u}crumb)" stroke="#7A4214" stroke-width="1.5"/>'
            f'<path d="M-40,4 L40,4 L34,30 L-34,30Z" fill="#F7F1E4" stroke="#C9BDA6" stroke-width="1.5"/><path d="M-36,10 L36,10" stroke="#D9CDB6" stroke-width="1"/>'
            f'<path d="M-24,-20 C-14,-26 0,-28 10,-26" stroke="#FFE0A8" stroke-opacity=".6" stroke-width="3" fill="none" stroke-linecap="round"/></g>')
def yakitori(u='f'):
    pcs = ''
    for k in range(4):
        y = -14 - k * 17
        if k == 1: pcs += f'<rect x="-9" y="{y-6}" width="18" height="12" rx="4" fill="#E9E2C2" stroke="#A9A27E" stroke-width="1"/><rect x="-9" y="{y-6}" width="18" height="4" rx="2" fill="#5E8A3A"/>'
        else: pcs += f'<ellipse cx="0" cy="{y}" rx="12" ry="9" fill="url(#{u}yg)" filter="url(#{u}crumb)" stroke="#3E1A06" stroke-width="1.2"/><ellipse cx="0" cy="{y}" rx="12" ry="9" fill="url(#{u}glz)"/><path d="M-6,{y+3} q5,2 10,-1" stroke="#2A1004" stroke-width="2" fill="none" opacity=".7"/>'
    return f'<g><line x1="0" y1="22" x2="0" y2="-84" stroke="#D9C29A" stroke-width="3.5" stroke-linecap="round"/>{pcs}</g>'
