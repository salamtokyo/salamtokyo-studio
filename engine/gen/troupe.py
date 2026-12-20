"""Salam Tokyo — recurring cast (12/12): Obaachan, Kenji, Tanaka-san.
Same flat style as Yusuf & Amira (logo v4 / chars.py): 200x400 unit box, no outlines, big round head,
dot eyes, thick arched brows, rosy cheeks. Each figure has groups <p>Up (upper body, pivot 100 252),
<p>Head (pivot 100 130), <p>ArmL / <p>ArmR (pivots 51 150 / 149 150) and expression groups <p>F-<name>."""

SHADOW = '<ellipse cx="100" cy="388" rx="58" ry="8" fill="#000" fill-opacity=".12"/>'

def _face(p, faces, default):
    return "".join(f'<g id="{p}F-{k}" opacity="{1 if k == default else 0}">{v}</g>' for k, v in faces.items())

def obaachan(p="o", expr="smile", bow=0):
    skin, hair, ink, lip = "#EBC7A6", "#B9B4AE", "#3A2A22", "#8A4A3A"
    card, apron, skirt, bag = "#7B5EA7", "#EFE7D6", "#5B5466", "#E8913A"
    faces = {
        "smile": (f'<path d="M80 98 q6 -6 12 0 M108 98 q6 -6 12 0" stroke="{ink}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                  f'<path d="M90 114 Q100 122 110 114" stroke="{lip}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'),
        "ara": (f'<circle cx="86" cy="98" r="4.5" fill="{ink}"/><circle cx="114" cy="98" r="4.5" fill="{ink}"/>'
                f'<ellipse cx="100" cy="117" rx="6" ry="5" fill="{lip}"/>'
                f'<path d="M76 86 Q86 80 94 86 M106 86 Q114 80 124 86" stroke="{hair}" stroke-width="4" fill="none" stroke-linecap="round"/>'),
        "wink": (f'<path d="M80 98 q6 -6 12 0" stroke="{ink}" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="114" cy="98" r="4.5" fill="{ink}"/>'
                 f'<path d="M88 112 Q100 126 112 112 Z" fill="{lip}"/>'),
    }
    legs = (f'<rect x="72" y="300" width="56" height="64" rx="14" fill="{skirt}"/>'
            '<rect x="70" y="358" width="30" height="16" rx="8" fill="#3A3A48"/><rect x="100" y="358" width="30" height="16" rx="8" fill="#3A3A48"/>')
    body = (f'<path d="M62 186 Q62 160 90 158 L110 158 Q138 160 138 186 L142 306 L58 306 Z" fill="{card}"/>'
            f'<path d="M78 176 L122 176 L126 300 L74 300 Z" fill="{apron}"/>'
            f'<g fill="{card}" fill-opacity=".22">' + "".join(f'<circle cx="{84+(k%4)*12}" cy="{196+(k//4)*16}" r="2.2"/>' for k in range(24)) + '</g>'
            f'<rect x="76" y="168" width="48" height="10" rx="5" fill="{apron}"/>'
            '<circle cx="100" cy="196" r="3" fill="#FFF" fill-opacity=".8"/><circle cx="100" cy="214" r="3" fill="#FFF" fill-opacity=".8"/>')
    arm_l = (f'<g id="{p}ArmL"><rect x="44" y="164" width="22" height="92" rx="11" fill="{card}"/><circle cx="55" cy="258" r="10" fill="{skin}"/>'
             f'<g transform="translate(36 252)"><path d="M6 8 Q18 -4 30 8 L34 40 Q18 50 2 40 Z" fill="{bag}"/><path d="M8 8 Q18 -14 28 8" stroke="{bag}" stroke-width="5" fill="none"/>'
             '<path d="M10 22 h20 M10 30 h20" stroke="#FFF" stroke-opacity=".35" stroke-width="2"/></g></g>')
    arm_r = f'<g id="{p}ArmR"><rect x="134" y="164" width="22" height="92" rx="11" fill="{card}"/><circle cx="145" cy="258" r="10" fill="{skin}"/></g>'
    head = (f'<g id="{p}Head"><rect x="90" y="136" width="20" height="24" rx="8" fill="{skin}"/>'
            f'<circle cx="62" cy="104" r="7" fill="{skin}"/><circle cx="138" cy="104" r="7" fill="{skin}"/>'
            f'<circle cx="100" cy="102" r="38" fill="{skin}"/>'
            f'<path d="M62 100 C58 66 80 56 100 56 C120 56 142 66 138 100 C134 84 122 76 100 76 C78 76 66 84 62 100 Z" fill="{hair}"/>'
            f'<circle cx="100" cy="50" r="17" fill="{hair}"/><rect x="84" y="56" width="32" height="6" rx="3" fill="#9A3D5A"/>'
            '<circle cx="76" cy="112" r="7" fill="#E58F72" fill-opacity=".45"/><circle cx="124" cy="112" r="7" fill="#E58F72" fill-opacity=".45"/>'
            '<path d="M84 124 q4 3 8 0" stroke="#000" stroke-opacity=".08" stroke-width="2" fill="none"/>'
            + _face(p, faces, expr) + '</g>')
    up = f'<g id="{p}Up" transform="rotate({bow} 100 300)">{arm_l}{body}{arm_r}{head}</g>'
    return f'<g>{SHADOW}{legs}{up}</g>'

def kenji(p="k", expr="smile", bow=0):
    skin, hair, ink, lip = "#E6B896", "#1E1A17", "#1E1A17", "#7A3B2E"
    stripe_a, stripe_b, pants = "#E8574A", "#FBF1E6", "#2B2F3A"
    faces = {
        "smile": (f'<circle cx="85" cy="92" r="4.5" fill="{ink}"/><circle cx="115" cy="92" r="4.5" fill="{ink}"/>'
                  f'<path d="M86 106 Q100 122 114 106 Z" fill="{lip}"/><path d="M92 108 h16" stroke="#FFF" stroke-width="3"/>'),
        "bow": (f'<path d="M79 93 q6 5 12 0 M109 93 q6 5 12 0" stroke="{ink}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path d="M88 108 Q100 118 112 108" stroke="{lip}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'),
        "lost": (f'<circle cx="85" cy="92" r="4.5" fill="{ink}"/><circle cx="115" cy="93" r="3.5" fill="{ink}"/>'
                 f'<path d="M90 110 Q96 106 102 110 Q108 114 112 110" stroke="{lip}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'),
    }
    stripes = "".join(f'<rect x="{62+k*12}" y="138" width="6" height="130" fill="{stripe_a}"/>' for k in range(7))
    legs = (f'<rect x="69" y="252" width="30" height="116" rx="8" fill="{pants}"/><rect x="101" y="252" width="30" height="116" rx="8" fill="{pants}"/>'
            '<rect x="60" y="360" width="42" height="18" rx="9" fill="#2A2420"/><rect x="98" y="360" width="42" height="18" rx="9" fill="#2A2420"/>')
    body = (f'<rect x="60" y="136" width="80" height="132" rx="24" fill="{stripe_b}"/>'
            f'<clipPath id="{p}clip"><rect x="60" y="136" width="80" height="132" rx="24"/></clipPath><g clip-path="url(#{p}clip)">{stripes}</g>'
            '<path d="M88 136 L100 154 L112 136 Z" fill="#FFF"/>'
            '<rect x="108" y="172" width="24" height="14" rx="3" fill="#FFF"/><rect x="111" y="177" width="18" height="3" rx="1.5" fill="#B9C2BB"/>')
    arm_l = f'<g id="{p}ArmL"><rect x="40" y="146" width="22" height="100" rx="11" fill="{stripe_b}"/><rect x="40" y="146" width="22" height="34" rx="11" fill="{stripe_a}" fill-opacity=".9"/><circle cx="51" cy="250" r="11" fill="{skin}"/></g>'
    arm_r = f'<g id="{p}ArmR"><rect x="138" y="146" width="22" height="100" rx="11" fill="{stripe_b}"/><rect x="138" y="146" width="22" height="34" rx="11" fill="{stripe_a}" fill-opacity=".9"/><circle cx="149" cy="250" r="11" fill="{skin}"/></g>'
    head = (f'<g id="{p}Head"><rect x="88" y="116" width="24" height="26" rx="8" fill="{skin}"/>'
            f'<circle cx="60" cy="94" r="8" fill="{skin}"/><circle cx="140" cy="94" r="8" fill="{skin}"/><circle cx="100" cy="92" r="40" fill="{skin}"/>'
            f'<path d="M60 88 C56 50 84 38 104 40 C128 42 146 56 140 86 C130 70 116 64 96 66 C80 68 66 76 60 88 Z" fill="{hair}"/>'
            f'<path d="M96 66 C112 58 132 64 140 80 C128 70 112 68 96 66 Z" fill="#3A322C"/>'
            f'<path d="M78 80 Q85 76 92 80 M108 80 Q115 76 122 80" stroke="{hair}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<circle cx="74" cy="104" r="6" fill="#E07A5F" fill-opacity=".35"/><circle cx="126" cy="104" r="6" fill="#E07A5F" fill-opacity=".35"/>'
            + _face(p, faces, expr) + '</g>')
    up = f'<g id="{p}Up" transform="rotate({bow} 100 252)">{arm_l}{body}{arm_r}{head}</g>'
    return f'<g>{SHADOW}{legs}{up}</g>'

def tanaka(p="t", expr="judge", bow=0):
    skin, hair, ink, lip = "#E3B790", "#1E1A17", "#1E1A17", "#7A3B2E"
    suit, shirt, tie = "#6E7378", "#FFFFFF", "#2F3E5C"
    faces = {
        "judge": (f'<path d="M78 92 h14 M108 92 h14" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/>'
                  f'<path d="M77 82 L93 85 M107 85 L123 82" stroke="{hair}" stroke-width="4" stroke-linecap="round"/>'
                  f'<path d="M92 112 h16" stroke="{lip}" stroke-width="3.5" stroke-linecap="round"/>'),
        "brow": (f'<path d="M78 93 h14" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/><circle cx="115" cy="92" r="4.5" fill="{ink}"/>'
                 f'<path d="M77 84 L93 86 M107 78 Q115 72 123 78" stroke="{hair}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                 f'<path d="M92 112 Q100 110 108 113" stroke="{lip}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'),
        "sigh": (f'<path d="M79 94 q6 4 12 0 M109 94 q6 4 12 0" stroke="{ink}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                 f'<path d="M77 82 L93 86 M107 86 L123 82" stroke="{hair}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="100" cy="113" rx="4" ry="3" fill="{lip}"/>'
                 '<g fill="#BFD0DA" fill-opacity=".85"><circle cx="122" cy="122" r="7"/><circle cx="134" cy="126" r="9"/><circle cx="148" cy="124" r="6"/></g>'),
    }
    legs = (f'<rect x="69" y="252" width="30" height="116" rx="8" fill="{suit}"/><rect x="101" y="252" width="30" height="116" rx="8" fill="{suit}"/>'
            '<rect x="60" y="360" width="42" height="18" rx="9" fill="#1E1A17"/><rect x="98" y="360" width="42" height="18" rx="9" fill="#1E1A17"/>')
    body = (f'<rect x="62" y="136" width="76" height="132" rx="24" fill="{suit}"/>'
            f'<path d="M86 136 L100 136 L114 136 L108 200 L92 200 Z" fill="{shirt}"/>'
            f'<path d="M96 142 L104 142 L106 196 L100 204 L94 196 Z" fill="{tie}"/>'
            f'<path d="M86 136 L98 178 L80 168 Z M114 136 L102 178 L120 168 Z" fill="#5E6368"/>'
            '<circle cx="100" cy="226" r="3.5" fill="#4B5055"/>')
    arm_l = f'<g id="{p}ArmL"><rect x="40" y="146" width="22" height="100" rx="11" fill="{suit}"/><circle cx="51" cy="250" r="11" fill="{skin}"/></g>'
    arm_r = (f'<g id="{p}ArmR"><rect x="138" y="146" width="22" height="100" rx="11" fill="{suit}"/><circle cx="149" cy="250" r="11" fill="{skin}"/>'
             '<g transform="translate(128 254)"><rect x="0" y="0" width="56" height="40" rx="6" fill="#4A3426"/><rect x="18" y="-8" width="20" height="10" rx="4" fill="none" stroke="#4A3426" stroke-width="4"/>'
             '<rect x="0" y="14" width="56" height="4" fill="#000" fill-opacity=".2"/></g></g>')
    head = (f'<g id="{p}Head"><rect x="88" y="116" width="24" height="26" rx="8" fill="{skin}"/>'
            f'<circle cx="60" cy="94" r="8" fill="{skin}"/><circle cx="140" cy="94" r="8" fill="{skin}"/><circle cx="100" cy="92" r="40" fill="{skin}"/>'
            f'<path d="M60 86 C58 54 80 44 100 44 C124 44 144 56 140 86 C138 72 130 64 120 62 L74 62 C68 66 62 74 60 86 Z" fill="{hair}"/>'
            f'<path d="M74 62 L112 62 L108 52 Z" fill="#3A322C"/>'
            '<rect x="74" y="84" width="22" height="16" rx="4" fill="none" stroke="#2B2F3A" stroke-width="3"/><rect x="104" y="84" width="22" height="16" rx="4" fill="none" stroke="#2B2F3A" stroke-width="3"/><path d="M96 90 h8" stroke="#2B2F3A" stroke-width="3"/>'
            '<circle cx="74" cy="106" r="6" fill="#E07A5F" fill-opacity=".22"/><circle cx="126" cy="106" r="6" fill="#E07A5F" fill-opacity=".22"/>'
            + _face(p, faces, expr) + '</g>')
    up = f'<g id="{p}Up" transform="rotate({bow} 100 252)">{arm_l}{body}{arm_r}{head}</g>'
    return f'<g>{SHADOW}{legs}{up}</g>'
