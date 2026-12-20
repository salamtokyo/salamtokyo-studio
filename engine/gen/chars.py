"""Original characters for Salam Tokyo: Yusuf & Amira. Flat vector, 200x400 unit box each."""

def yusuf(top="#3E7D5E", pants="#2B2F3A", bag="#E8A0B4", shoe="#F4F1EA", expr="happy", holding=None):
    skin = "#B07A55"
    hair = "#1E1A17"
    if expr == "confused":
        brows = ('<path d="M77 75 Q85 68 93 75" stroke="%s" stroke-width="4" stroke-linecap="round" fill="none"></path>'
                 '<path d="M107 83 Q115 81 123 79" stroke="%s" stroke-width="4" stroke-linecap="round" fill="none"></path>') % (hair, hair)
        mouth = '<ellipse cx="100" cy="112" rx="5" ry="6.5" fill="#F3E9E2"></ellipse>'
        eyes = ('<circle cx="85" cy="92" r="5" fill="%s"></circle><circle cx="115" cy="93" r="4" fill="%s"></circle>') % (hair, hair)
    else:
        brows = ('<path d="M77 80 Q85 76 93 80" stroke="%s" stroke-width="4" stroke-linecap="round" fill="none"></path>'
                 '<path d="M107 80 Q115 76 123 80" stroke="%s" stroke-width="4" stroke-linecap="round" fill="none"></path>') % (hair, hair)
        mouth = '<path d="M89 108 Q100 117 111 108" stroke="#F3E9E2" stroke-width="3.5" stroke-linecap="round" fill="none"></path>'
        eyes = ('<circle cx="85" cy="92" r="4.5" fill="%s"></circle><circle cx="115" cy="92" r="4.5" fill="%s"></circle>') % (hair, hair)
    hold = ""
    if holding == "chips":
        hold = ('<g transform="translate(132 196) rotate(-12)">'
                '<rect x="0" y="0" width="54" height="70" rx="8" fill="#F2C14E"></rect>'
                '<rect x="0" y="0" width="54" height="12" rx="6" fill="#D9932B"></rect>'
                '<circle cx="27" cy="40" r="17" fill="#FFFFFF"></circle>'
                '<text x="27" y="48" text-anchor="middle" font-size="22" font-weight="700" fill="#C8372D" font-family="sans-serif">豚</text>'
                '</g>')
    return (
        '<g>'
        '<ellipse cx="100" cy="388" rx="62" ry="8" fill="#000000" fill-opacity="0.12"></ellipse>'
        f'<rect x="72" y="255" width="24" height="120" rx="10" fill="{pants}"></rect>'
        f'<rect x="104" y="255" width="24" height="120" rx="10" fill="{pants}"></rect>'
        f'<rect x="62" y="366" width="38" height="17" rx="8" fill="{shoe}"></rect>'
        f'<rect x="100" y="366" width="38" height="17" rx="8" fill="{shoe}"></rect>'
        f'<rect x="48" y="150" width="104" height="100" rx="22" fill="{bag}"></rect>'
        f'<rect x="58" y="136" width="84" height="132" rx="32" fill="{top}"></rect>'
        '<rect x="76" y="215" width="48" height="26" rx="10" fill="#000000" fill-opacity="0.12"></rect>'
        f'<rect x="68" y="142" width="8" height="78" rx="4" fill="{bag}"></rect>'
        f'<rect x="124" y="142" width="8" height="78" rx="4" fill="{bag}"></rect>'
        f'<rect x="40" y="148" width="22" height="100" rx="11" fill="{top}"></rect>'
        f'<rect x="138" y="148" width="22" height="100" rx="11" fill="{top}"></rect>'
        f'<circle cx="51" cy="252" r="11" fill="{skin}"></circle>'
        f'<circle cx="149" cy="252" r="11" fill="{skin}"></circle>'
        f'<rect x="88" y="116" width="24" height="26" rx="8" fill="{skin}"></rect>'
        f'<circle cx="60" cy="94" r="8" fill="{skin}"></circle>'
        f'<circle cx="140" cy="94" r="8" fill="{skin}"></circle>'
        f'<circle cx="100" cy="90" r="40" fill="{skin}"></circle>'
        f'<path d="M62 94 C62 128 82 138 100 138 C118 138 138 128 138 94 C131 110 118 117 100 117 C82 117 69 110 62 94 Z" fill="{hair}"></path>'
        f'<path d="M58 90 C54 52 80 40 100 40 C124 40 148 52 142 90 C134 72 118 64 100 66 C82 64 66 72 58 90 Z" fill="{hair}"></path>'
        '<circle cx="74" cy="103" r="6" fill="#E07A5F" fill-opacity="0.35"></circle>'
        '<circle cx="126" cy="103" r="6" fill="#E07A5F" fill-opacity="0.35"></circle>'
        + eyes + brows + mouth + hold +
        '</g>'
    )


def amira(hijab="#E8A0B4", coat="#F4E3D7", pants="#3A3A48", tote="#2F6B4F", shoe="#F4F1EA", expr="happy", holding=None):
    skin = "#D9A27E"
    dark = "#3A2A22"
    if expr == "aha":
        mouth = '<path d="M91 110 Q100 123 109 110 Z" fill="#7A3B2E"></path>'
        brows = ('<path d="M82 82 Q89 78 96 82" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>'
                 '<path d="M104 82 Q111 78 118 82" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>') % (dark, dark)
    elif expr == "confused":
        mouth = '<path d="M93 114 Q100 110 107 114" stroke="#7A3B2E" stroke-width="3" stroke-linecap="round" fill="none"></path>'
        brows = ('<path d="M82 82 Q89 79 96 84" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>'
                 '<path d="M104 84 Q111 79 118 82" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>') % (dark, dark)
    else:
        mouth = '<path d="M92 111 Q100 118 108 111" stroke="#7A3B2E" stroke-width="3" stroke-linecap="round" fill="none"></path>'
        brows = ('<path d="M82 85 Q89 82 96 85" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>'
                 '<path d="M104 85 Q111 82 118 85" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"></path>') % (dark, dark)
    hold = ""
    if holding == "phone":
        hold = ('<g transform="translate(30 206) rotate(-8)">'
                '<rect x="0" y="0" width="30" height="52" rx="6" fill="#1E1A17"></rect>'
                '<rect x="3" y="5" width="24" height="40" rx="3" fill="#BFE7FF"></rect>'
                '<text x="15" y="31" text-anchor="middle" font-size="14" font-weight="700" fill="#C8372D" font-family="sans-serif">豚</text>'
                '</g>')
    return (
        '<g>'
        '<ellipse cx="100" cy="388" rx="58" ry="8" fill="#000000" fill-opacity="0.12"></ellipse>'
        f'<rect x="80" y="296" width="18" height="80" rx="9" fill="{pants}"></rect>'
        f'<rect x="102" y="296" width="18" height="80" rx="9" fill="{pants}"></rect>'
        f'<rect x="70" y="366" width="32" height="17" rx="8" fill="{shoe}"></rect>'
        f'<rect x="98" y="366" width="32" height="17" rx="8" fill="{shoe}"></rect>'
        f'<path d="M62 150 Q100 138 138 150 L154 312 Q100 324 46 312 Z" fill="{coat}"></path>'
        '<line x1="100" y1="170" x2="100" y2="316" stroke="#000000" stroke-opacity="0.15" stroke-width="3"></line>'
        f'<path d="M160 238 Q172 206 184 238" stroke="{tote}" stroke-width="4" fill="none"></path>'
        f'<rect x="152" y="236" width="40" height="46" rx="8" fill="{tote}"></rect>'
        f'<rect x="42" y="158" width="20" height="106" rx="10" fill="{coat}"></rect>'
        f'<rect x="138" y="158" width="20" height="106" rx="10" fill="{coat}"></rect>'
        f'<circle cx="52" cy="266" r="10" fill="{skin}"></circle>'
        f'<circle cx="148" cy="266" r="10" fill="{skin}"></circle>'
        f'<path d="M56 98 C50 38 150 38 144 98 L152 170 Q100 190 48 170 Z" fill="{hijab}"></path>'
        f'<ellipse cx="100" cy="98" rx="31" ry="36" fill="{skin}"></ellipse>'
        '<ellipse cx="100" cy="98" rx="32" ry="37" fill="none" stroke="#000000" stroke-opacity="0.10" stroke-width="4"></ellipse>'
        f'<circle cx="89" cy="97" r="4.3" fill="{dark}"></circle>'
        f'<circle cx="111" cy="97" r="4.3" fill="{dark}"></circle>'
        '<circle cx="80" cy="107" r="5.5" fill="#E07A5F" fill-opacity="0.35"></circle>'
        '<circle cx="120" cy="107" r="5.5" fill="#E07A5F" fill-opacity="0.35"></circle>'
        + brows + mouth + hold +
        '</g>'
    )


def skyline(color, tower):
    """Generic city skyline with a lattice tower (not a logo)."""
    b = []
    xs = [(0, 120, 60), (55, 160, 50), (100, 95, 45), (300, 140, 55), (350, 110, 40), (385, 170, 50)]
    for x, h, w in xs:
        b.append(f'<rect x="{x}" y="{240-h}" width="{w}" height="{h}" fill="{color}"></rect>')
    t = (f'<path d="M210 240 L232 240 L224 120 L221 40 L219 120 Z" fill="{tower}"></path>'
         f'<rect x="200" y="170" width="42" height="8" fill="{tower}"></rect>'
         f'<rect x="208" y="112" width="26" height="7" fill="{tower}"></rect>'
         f'<path d="M188 240 L210 160 L216 160 L200 240 Z" fill="{tower}"></path>'
         f'<path d="M254 240 L232 160 L226 160 L242 240 Z" fill="{tower}"></path>')
    return '<g>' + ''.join(b) + t + '</g>'
