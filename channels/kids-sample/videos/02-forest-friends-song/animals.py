"""Ten original cartoon forest animals as SVG (viewBox 0 0 300 300, feet near y=290).
Parts that move have ids: <name>_tail, <name>_wingl/_wingr, <name>_eyes, <name>_nose."""
import math

DK = "#2B2B4A"


def eyes(n, pts, r=10):
    e = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.3:.0f}" fill="{DK}"/><circle cx="{x + 3}" cy="{y - 5}" r="{r * .38:.1f}" fill="#fff"/>' for x, y in pts)
    return f'<g id="{n}_eyes">{e}</g>'


def cheeks(pts, r=12):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FF8FA3" opacity=".6"/>' for x, y in pts)


def smile(x1, y, x2, depth=14, w=6):
    return f'<path d="M{x1},{y} Q{(x1 + x2) / 2},{y + depth} {x2},{y}" stroke="{DK}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def bear():
    B, L = "#A0673E", "#E3B98C"
    return f"""<ellipse cx="150" cy="245" rx="85" ry="52" fill="{B}"/><ellipse cx="150" cy="252" rx="50" ry="34" fill="{L}"/>
<circle cx="82" cy="68" r="30" fill="{B}"/><circle cx="82" cy="68" r="15" fill="{L}"/><circle cx="218" cy="68" r="30" fill="{B}"/><circle cx="218" cy="68" r="15" fill="{L}"/>
<circle cx="150" cy="135" r="85" fill="{B}"/><ellipse cx="150" cy="168" rx="42" ry="31" fill="{L}"/><ellipse cx="150" cy="153" rx="15" ry="10" fill="#3B2414"/>
{eyes('bear', [(115, 118), (185, 118)])}{cheeks([(98, 158), (202, 158)])}{smile(136, 174, 164, 12, 5)}"""


def owl():
    B, D, L, O = "#9C6B4E", "#7A5038", "#EFE0CC", "#FF9F1C"
    marks = "".join(f'<path d="M{x - 8},{y} Q{x},{y + 8} {x + 8},{y}" stroke="{D}" stroke-width="3" fill="none"/>' for x, y in [(130, 200), (170, 200), (150, 222), (130, 244), (170, 244)])
    return f"""<polygon points="78,78 92,22 122,62" fill="{D}"/><polygon points="222,78 208,22 178,62" fill="{D}"/>
<g id="owl_wingl"><ellipse cx="62" cy="185" rx="30" ry="70" fill="{D}"/></g><g id="owl_wingr"><ellipse cx="238" cy="185" rx="30" ry="70" fill="{D}"/></g>
<ellipse cx="150" cy="168" rx="95" ry="118" fill="{B}"/><ellipse cx="150" cy="215" rx="58" ry="66" fill="{L}"/>{marks}
<circle cx="112" cy="125" r="38" fill="#fff"/><circle cx="188" cy="125" r="38" fill="#fff"/>
{eyes('owl', [(114, 128), (186, 128)], 15)}<polygon points="138,150 162,150 150,174" fill="{O}"/>
<ellipse cx="125" cy="286" rx="16" ry="8" fill="{O}"/><ellipse cx="175" cy="286" rx="16" ry="8" fill="{O}"/>"""


def frog():
    G, D, L = "#5CC85C", "#45A845", "#C9F3B5"
    return f"""<ellipse cx="68" cy="284" rx="36" ry="12" fill="{D}"/><ellipse cx="232" cy="284" rx="36" ry="12" fill="{D}"/>
<ellipse cx="150" cy="228" rx="105" ry="62" fill="{G}"/><ellipse cx="150" cy="242" rx="64" ry="38" fill="{L}"/>
<ellipse cx="150" cy="165" rx="102" ry="62" fill="{G}"/>
<circle cx="95" cy="108" r="36" fill="{G}"/><circle cx="205" cy="108" r="36" fill="{G}"/><circle cx="95" cy="105" r="25" fill="#fff"/><circle cx="205" cy="105" r="25" fill="#fff"/>
{eyes('frog', [(97, 108), (203, 108)], 11)}{cheeks([(78, 182), (222, 182)], 14)}{smile(98, 178, 202, 34, 7)}"""


def fox():
    O, W, D = "#FF8C42", "#FFF3E6", "#3B2414"
    return f"""<g id="fox_tail"><ellipse cx="238" cy="205" rx="40" ry="88" fill="{O}" transform="rotate(35 238 205)"/>
<ellipse cx="275" cy="140" rx="22" ry="30" fill="{W}" transform="rotate(35 275 140)"/></g>
<ellipse cx="150" cy="245" rx="70" ry="52" fill="{O}"/><ellipse cx="150" cy="250" rx="36" ry="38" fill="{W}"/>
<polygon points="82,38 72,128 138,96" fill="{O}"/><polygon points="88,62 82,116 124,96" fill="{D}"/>
<polygon points="218,38 228,128 162,96" fill="{O}"/><polygon points="212,62 218,116 176,96" fill="{D}"/>
<ellipse cx="150" cy="140" rx="88" ry="70" fill="{O}"/><ellipse cx="114" cy="168" rx="42" ry="30" fill="{W}"/><ellipse cx="186" cy="168" rx="42" ry="30" fill="{W}"/>
<ellipse cx="150" cy="160" rx="13" ry="9" fill="{D}"/>{eyes('fox', [(116, 128), (184, 128)])}{smile(138, 178, 162, 10, 5)}"""


def rabbit():
    W, P, G = "#FAFAFA", "#FFB3C6", "#E3E3E8"
    return f"""<ellipse cx="118" cy="62" rx="21" ry="62" fill="{W}"/><ellipse cx="118" cy="66" rx="9" ry="44" fill="{P}"/>
<ellipse cx="182" cy="62" rx="21" ry="62" fill="{W}"/><ellipse cx="182" cy="66" rx="9" ry="44" fill="{P}"/>
<circle cx="218" cy="258" r="20" fill="{W}"/><ellipse cx="150" cy="245" rx="70" ry="50" fill="{W}"/><ellipse cx="150" cy="255" rx="40" ry="30" fill="{G}"/>
<circle cx="150" cy="158" r="70" fill="{W}"/>{eyes('rabbit', [(124, 148), (176, 148)])}{cheeks([(108, 178), (192, 178)])}
<ellipse cx="150" cy="172" rx="10" ry="7" fill="#FF7A9A"/><rect x="142" y="186" width="16" height="13" rx="3" fill="#fff" stroke="#C8C8D0" stroke-width="2"/>
{smile(136, 182, 164, 8, 4)}<ellipse cx="122" cy="288" rx="20" ry="8" fill="{G}"/><ellipse cx="178" cy="288" rx="20" ry="8" fill="{G}"/>"""


def deer():
    B, L, D = "#C68B59", "#F2D7B6", "#5A3A22"
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in [(118, 222, 7), (150, 214, 6), (182, 226, 7), (205, 240, 5)])
    return f"""<path d="M118,80 L100,28 M104,44 L80,34 M182,80 L200,28 M196,44 L220,34" stroke="{D}" stroke-width="9" stroke-linecap="round" fill="none"/>
<rect x="112" y="252" width="16" height="44" rx="7" fill="{B}"/><rect x="172" y="252" width="16" height="44" rx="7" fill="{B}"/>
<ellipse cx="150" cy="236" rx="75" ry="44" fill="{B}"/>{spots}
<ellipse cx="82" cy="100" rx="34" ry="15" fill="{B}" transform="rotate(-25 82 100)"/><ellipse cx="218" cy="100" rx="34" ry="15" fill="{B}" transform="rotate(25 218 100)"/>
<ellipse cx="150" cy="140" rx="62" ry="72" fill="{B}"/><ellipse cx="150" cy="182" rx="35" ry="26" fill="{L}"/><ellipse cx="150" cy="172" rx="12" ry="8" fill="{D}"/>
{eyes('deer', [(124, 132), (176, 132)])}{cheeks([(110, 165), (190, 165)], 10)}{smile(140, 190, 160, 8, 4)}"""


def squirrel():
    B, T, L = "#C0703A", "#D98A4E", "#F2C28B"
    return f"""<g id="squirrel_tail"><path d="M195,280 C305,250 305,85 222,62 C168,50 176,124 214,132 C252,142 240,222 186,244 Z" fill="{T}"/></g>
<ellipse cx="140" cy="236" rx="62" ry="56" fill="{B}"/><ellipse cx="140" cy="248" rx="32" ry="38" fill="{L}"/>
<polygon points="92,78 102,36 124,74" fill="{B}"/><polygon points="156,74 178,36 188,78" fill="{B}"/>
<circle cx="140" cy="126" r="60" fill="{B}"/><ellipse cx="140" cy="148" rx="34" ry="24" fill="{L}"/>
{eyes('squirrel', [(118, 118), (162, 118)])}<ellipse cx="140" cy="140" rx="9" ry="7" fill="#3B2414"/>{cheeks([(104, 148), (176, 148)], 10)}
<ellipse cx="140" cy="210" rx="17" ry="20" fill="#A0522D"/><ellipse cx="140" cy="194" rx="19" ry="9" fill="#6D4C41"/>
<ellipse cx="118" cy="212" rx="12" ry="9" fill="{B}"/><ellipse cx="162" cy="212" rx="12" ry="9" fill="{B}"/>"""


def wolf():
    G, L, D = "#8E9AAF", "#E6EAF0", "#3A4150"
    return f"""<g id="wolf_tail"><ellipse cx="236" cy="228" rx="30" ry="70" fill="{G}" transform="rotate(40 236 228)"/>
<ellipse cx="270" cy="185" rx="16" ry="22" fill="{L}" transform="rotate(40 270 185)"/></g>
<ellipse cx="150" cy="245" rx="72" ry="50" fill="{G}"/><ellipse cx="150" cy="250" rx="38" ry="36" fill="{L}"/>
<polygon points="88,36 78,124 136,94" fill="{G}"/><polygon points="94,60 88,112 124,94" fill="{D}"/>
<polygon points="212,36 222,124 164,94" fill="{G}"/><polygon points="206,60 212,112 176,94" fill="{D}"/>
<ellipse cx="150" cy="140" rx="86" ry="68" fill="{G}"/><ellipse cx="150" cy="172" rx="46" ry="32" fill="{L}"/>
<ellipse cx="150" cy="157" rx="14" ry="10" fill="{D}"/>{eyes('wolf', [(116, 126), (184, 126)])}{cheeks([(98, 160), (202, 160)], 10)}{smile(136, 180, 164, 10, 5)}"""


def bird():
    B, D, L, O = "#4FA3FF", "#3584E0", "#CFE8FF", "#FF9F1C"
    return f"""<path d="M150,100 C140,78 152,70 158,80 C164,68 176,78 164,96" fill="{D}"/>
<line x1="135" y1="245" x2="132" y2="288" stroke="{O}" stroke-width="7" stroke-linecap="round"/><line x1="165" y1="245" x2="168" y2="288" stroke="{O}" stroke-width="7" stroke-linecap="round"/>
<g id="bird_wingl"><ellipse cx="78" cy="180" rx="28" ry="48" fill="{D}" transform="rotate(20 78 180)"/></g>
<g id="bird_wingr"><ellipse cx="222" cy="180" rx="28" ry="48" fill="{D}" transform="rotate(-20 222 180)"/></g>
<circle cx="150" cy="172" r="78" fill="{B}"/><ellipse cx="150" cy="205" rx="48" ry="40" fill="{L}"/>
{eyes('bird', [(124, 152), (176, 152)])}{cheeks([(106, 178), (194, 178)], 10)}<polygon points="138,176 162,176 150,196" fill="{O}"/>"""


def hedgehog():
    S, C, D = "#6D4C41", "#F3D9B1", "#3B2414"
    spikes = []
    cx, cy, rx, ry = 150, 205, 112, 84
    for a in range(-175, -4, 15):
        r = math.radians(a)
        tip = (cx + (rx + 38) * math.cos(r), cy + (ry + 38) * math.sin(r))
        b1 = (cx + rx * math.cos(r - .16), cy + ry * math.sin(r - .16))
        b2 = (cx + rx * math.cos(r + .16), cy + ry * math.sin(r + .16))
        spikes.append(f'<polygon points="{tip[0]:.0f},{tip[1]:.0f} {b1[0]:.0f},{b1[1]:.0f} {b2[0]:.0f},{b2[1]:.0f}" fill="{S}"/>')
    return f"""{''.join(spikes)}<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{S}"/>
<ellipse cx="110" cy="286" rx="22" ry="9" fill="{D}"/><ellipse cx="190" cy="286" rx="22" ry="9" fill="{D}"/>
<ellipse cx="150" cy="226" rx="72" ry="62" fill="{C}"/><circle cx="96" cy="178" r="15" fill="{C}"/><circle cx="204" cy="178" r="15" fill="{C}"/>
{eyes('hedgehog', [(126, 210), (174, 210)])}{cheeks([(108, 238), (192, 238)], 11)}
<g id="hedgehog_nose"><ellipse cx="150" cy="236" rx="13" ry="10" fill="{D}"/></g>{smile(140, 252, 160, 8, 4)}"""


ALL = {"bear": bear, "owl": owl, "frog": frog, "fox": fox, "rabbit": rabbit, "deer": deer,
       "squirrel": squirrel, "wolf": wolf, "bird": bird, "hedgehog": hedgehog}


def svg(name, size=300):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 300 300" style="overflow:visible">{ALL[name]()}</svg>'
