"""Original landmark-style scenes for eight cities (1920x1080, ground at y=900), plus the US map.
Each scene returns (svg, js). Buildings are generic; nothing copies a real building or sign."""
import json, math, pathlib
G = 900
HERE = pathlib.Path(__file__).resolve().parent


def sky(p, *stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1">{s}</linearGradient></defs><rect x="-100" y="-60" width="2120" height="1200" fill="url(#{p}sky)"/>'


def tower(x, w, h, col, style="", seed=1, lit="#FFD98A", pct=48):
    y = G - h
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .72:.0f}" y="{y}" width="{w * .28:.0f}" height="{h}" fill="#000" opacity=".15"/>'
    if style == "crown": o += f'<polygon points="{x},{y} {x + w * .25:.0f},{y - 50} {x + w * .5:.0f},{y - 16} {x + w * .75:.0f},{y - 50} {x + w},{y}" fill="{col}"/>'
    if style == "spire": o += f'<polygon points="{x},{y} {x + w / 2:.0f},{y - 70} {x + w},{y}" fill="{col}"/><rect x="{x + w / 2 - 3:.0f}" y="{y - 140}" width="6" height="80" fill="{col}"/>'
    if style == "slant": o += f'<polygon points="{x},{y} {x + w},{y - 60} {x + w},{y}" fill="{col}"/>'
    if style == "step": o += f'<rect x="{x + w * .2:.0f}" y="{y - 40}" width="{w * .6:.0f}" height="42" fill="{col}"/>'
    if style == "dome": o += f'<path d="M{x},{y} Q{x + w / 2:.0f},{y - w * .9:.0f} {x + w},{y} Z" fill="{col}"/>'
    if style == "mast": o += f'<rect x="{x + w * .25:.0f}" y="{y - 120}" width="7" height="120" fill="{col}"/><rect x="{x + w * .68:.0f}" y="{y - 120}" width="7" height="120" fill="{col}"/>'
    n = 0
    for wy in range(int(y) + 18, G - 24, 26):
        for wx in range(int(x) + 12, int(x + w) - 14, 21):
            n += 1; r = (n * 7919 + seed * 104729) % 100
            if r < pct: o += f'<rect x="{wx}" y="{wy}" width="10" height="13" fill="{lit}" opacity="{.35 + r % 5 * .13:.2f}"/>'
    return o


def row(specs, col, seed=0, **k):
    return "".join(tower(x, w, h, col, st, i + seed, **k) for i, (x, w, h, st) in enumerate(specs))


def ground(c1, c2="#0A1630"):
    return f'<rect x="-100" y="{G}" width="2120" height="26" fill="{c1}"/><rect x="-100" y="{G + 24}" width="2120" height="220" fill="{c2}"/>'


BACK = [(-40, 130, 210, ""), (120, 100, 280, "step"), (250, 130, 230, ""), (420, 90, 320, "slant"), (560, 120, 250, ""), (1120, 110, 300, "step"), (1260, 130, 240, ""), (1420, 100, 330, ""), (1560, 130, 260, "slant"), (1720, 100, 310, ""), (1840, 130, 230, "")]


def lv(p, t, e):
    s = sky(p, (0, "#14093B"), (.45, "#4A1570"), (.85, "#E0407C"))
    s += '<polygon points="-50,900 180,700 420,800 700,650 980,790 1260,680 1600,800 1980,690 1980,900" fill="#2B1150"/>'
    s += row(BACK, "#35165E", 3, lit="#FF8AD8")
    cx, cy, R = 880, 560, 215
    sp = "".join(f'<line x1="{cx}" y1="{cy}" x2="{cx + R * math.cos(a):.1f}" y2="{cy + R * math.sin(a):.1f}" stroke="#7DE8FF" stroke-width="4"/><circle cx="{cx + R * math.cos(a):.1f}" cy="{cy + R * math.sin(a):.1f}" r="17" fill="{["#FFC857", "#FF4F8B", "#3DDC97"][i % 3]}"/>' for i, a in ((i, i * math.pi / 9) for i in range(18)))
    s += f'<polygon points="{cx - 12},{cy} {cx + 12},{cy} {cx + 110},{G} {cx + 78},{G}" fill="#7B4BC0"/><polygon points="{cx - 12},{cy} {cx + 12},{cy} {cx - 78},{G} {cx - 110},{G}" fill="#7B4BC0"/><g id="{p}wh"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#FF4F8B" stroke-width="11"/><circle cx="{cx}" cy="{cy}" r="{R - 34}" fill="none" stroke="#7DE8FF" stroke-width="4"/>{sp}</g><circle cx="{cx}" cy="{cy}" r="22" fill="#FFC857"/>'
    s += "".join(f'<g transform="translate({x},{G})"><rect x="-6" y="-{h}" width="12" height="{h}" fill="#1A0B38"/>' + "".join(f'<path d="M0,-{h} Q{dx * .6},{-h - 46} {dx},{-h + dy}" stroke="#2FA86F" stroke-width="13" fill="none" stroke-linecap="round"/>' for dx, dy in ((-74, 16), (-50, 42), (50, 42), (74, 16), (-30, -30), (30, -30))) + "</g>" for x, h in ((640, 150), (1085, 180)))
    s += "".join(f'<circle class="{p}bl" cx="{x}" cy="{G - 8}" r="7" fill="{["#FFC857", "#FF4F8B", "#7DE8FF"][i % 3]}"/>' for i, x in enumerate(range(10, 1920, 44)))
    s += ground("#50207A")
    return s, f"tl.fromTo('#{p}wh',{{rotation:0,svgOrigin:'{cx} {cy}'}},{{rotation:{(e - t) * 14:.0f},duration:{e - t:.2f},ease:'none'}},{t:.2f});tl.fromTo('.{p}bl',{{opacity:.25}},{{opacity:1,duration:.4,yoyo:true,repeat:{int((e - t) / .4)},stagger:{{each:.05,repeat:{int((e - t) / .4)},yoyo:true}}}},{t:.2f});"


def phx(p, t, e):
    s = sky(p, (0, "#2B4C9B"), (.4, "#F08A4B"), (.85, "#FFD27A"))
    s += f'<circle id="{p}halo" cx="900" cy="420" r="210" fill="#FFF1B0" opacity=".35"/><circle cx="900" cy="420" r="130" fill="#FFF1B0"/>'
    s += '<path d="M-50,900 V720 H120 L160,610 H420 L470,730 H640 L700,900 Z" fill="#B24A36"/><path d="M160,610 H420 L432,640 H148 Z" fill="#D7674A"/><path d="M1080,900 L1150,740 H1280 L1330,600 H1640 L1690,700 H1980 V900 Z" fill="#A04030"/><path d="M1330,600 H1640 L1655,632 H1318 Z" fill="#C95A41"/>'
    s += row([(700, 80, 170, ""), (790, 94, 250, "step"), (900, 74, 200, ""), (985, 88, 280, "slant")], "#7A3550", 4)
    def cac(x, k): return f'<g transform="translate({x},{G}) scale({k})"><path d="M0,0 V-230 M0,-90 H-58 V-160 M0,-120 H58 V-196" stroke="#1F6B4A" stroke-width="38" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-6,-10 V-224" stroke="#3B9A6C" stroke-width="5"/></g>'
    s += cac(640, .95) + cac(1115, .7) + cac(590, .5) + ground("#D98A4E", "#2A1522")
    return s, f"tl.fromTo('#{p}halo',{{scale:.85,transformOrigin:'50% 50%'}},{{scale:1.2,duration:1.5,yoyo:true,repeat:{int((e - t) / 1.5)},ease:'sine.inOut'}},{t:.2f});"


def clt(p, t, e):
    s = sky(p, (0, "#1C3F8F"), (.5, "#5FA0E0"), (.9, "#FFE0B0"))
    cl = lambda x, y, k: f'<g transform="translate({x},{y}) scale({k})" fill="#fff" opacity=".85"><circle r="40"/><circle cx="48" cy="-18" r="52"/><circle cx="104" r="40"/><rect x="-40" width="184" height="40" rx="20"/></g>'
    s += f'<g id="{p}cl">{cl(560, 330, 1)}{cl(900, 190, .7)}{cl(1250, 360, .9)}</g>'
    s += row(BACK, "#6C9BD2", 5, lit="#E8F4FF") + row([(690, 96, 330, "step"), (800, 118, 480, "crown"), (930, 92, 360, "slant"), (1036, 78, 270, "dome")], "#1F4F94", 8, lit="#FFE7A3")
    s += "".join(f'<rect x="{x - 5}" y="{G - 50}" width="10" height="50" fill="#5A3A22"/><circle cx="{x}" cy="{G - 78}" r="{38 + i % 3 * 8}" fill="{["#1E7A4C", "#2B9460", "#176640"][i % 3]}"/>' for i, x in enumerate(range(20, 1940, 74)))
    return s + ground("#2B9460"), f"tl.fromTo('#{p}cl',{{x:-60}},{{x:120,duration:{e - t:.2f},ease:'none'}},{t:.2f});"


def den(p, t, e):
    s = sky(p, (0, "#26324F"), (.5, "#5B6E93"), (.9, "#B9C6DA"))
    s += "".join(f'<polygon points="{x - w},{G} {x},{G - h} {x + w},{G}" fill="{c}"/><polygon points="{x - w * .3:.0f},{G - h * .7:.0f} {x},{G - h} {x + w * .3:.0f},{G - h * .7:.0f} {x + w * .12:.0f},{G - h * .62:.0f} {x},{G - h * .72:.0f} {x - w * .14:.0f},{G - h * .6:.0f}" fill="#F4F8FF"/>' for x, w, h, c in ((150, 380, 420, "#44577C"), (1650, 420, 450, "#44577C"), (560, 380, 520, "#3A4B6E"), (1250, 400, 500, "#3A4B6E"), (900, 400, 610, "#2F3F60")))
    s += row([(660, 88, 230, "step"), (760, 100, 320, "spire"), (872, 84, 260, "dome"), (968, 104, 300, "slant")], "#1C2947", 6)
    s += '<g fill="#1B2338">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="190" ry="64"/>' for x, y in ((60, 20), (360, -6), (660, 24), (960, 0), (1260, 24), (1560, -4), (1860, 22))) + '</g>'
    hail = "".join(f'<circle class="{p}h" cx="{(i * 263) % 1920}" cy="0" r="{7 + i % 4 * 2}" fill="#F1F8FF" stroke="#A9C4E6" stroke-width="2"/>' for i in range(60))
    j = "".join(f"tl.fromTo('#{p}hail circle:nth-child({i + 1})',{{y:-60}},{{y:960,duration:.62,ease:'power1.in',repeat:{int((e - t) / .62) - 1}}},{t + (i * 37 % 60) * .0105:.3f});" for i in range(60))
    return s + ground("#4C6B52") + f'<g id="{p}hail">{hail}</g>', j


def aus(p, t, e):
    s = sky(p, (0, "#1B1B55"), (.4, "#A6407F"), (.85, "#FFC074"))
    s += '<circle cx="900" cy="600" r="90" fill="#FFE9A8"/>' + row(BACK, "#5B3F7D", 1) + row([(640, 90, 330, "crown"), (740, 84, 250, ""), (985, 100, 400, "slant"), (1095, 84, 270, "step")], "#33285E", 9)
    s += f'<g fill="#E8C9B8"><rect x="834" y="{G - 90}" width="140" height="90"/><path d="M864,{G - 88} Q864,{G - 176} 904,{G - 180} Q944,{G - 176} 944,{G - 88} Z"/><rect x="899" y="{G - 212}" width="10" height="36"/></g>'
    s += "".join(f'<g id="{p}bat{i}"><path transform="scale({.6 + i % 3 * .25:.2f})" d="M0,0 Q-8,-13 -25,-11 Q-18,-4 -20,4 Q-10,0 -4,9 L0,5 L4,9 Q10,0 20,4 Q18,-4 25,-11 Q8,-13 0,0 Z" fill="#1A1438"/></g>' for i in range(22))
    j = "".join(f"tl.fromTo('#{p}bat{i}',{{x:{520 + i * 23 % 120},y:920}},{{x:{1150 + i * 47 % 700},y:{200 + i * 83 % 360},duration:{3 + i % 4 * .4},repeat:{int((e - t) / 4.4)},ease:'sine.in'}},{t + i * .12:.2f});" for i in range(22))
    return s + ground("#3B3C70", "#1B1E4C"), j


def chi(p, t, e):
    s = sky(p, (0, "#0B1E3F"), (.5, "#2C5C8F"), (.9, "#F2B27A"))
    s += row(BACK, "#23466F", 2) + row([(640, 96, 380, "slant"), (750, 130, 610, "mast"), (894, 90, 420, "step"), (995, 108, 520, "spire"), (1112, 80, 330, "")], "#10223F", 7)
    s += f'<rect x="-100" y="{G - 72}" width="2120" height="12" fill="#5C4030"/>' + "".join(f'<rect x="{x}" y="{G - 62}" width="10" height="62" fill="#5C4030"/>' for x in range(0, 1920, 110))
    car = "".join(f'<g transform="translate({i * 210},0)"><rect y="{G - 134}" width="200" height="60" rx="8" fill="#C9D3E0"/><rect y="{G - 92}" width="200" height="8" fill="#D7263D"/>' + "".join(f'<rect x="{14 + k * 46}" y="{G - 124}" width="32" height="24" rx="3" fill="#FFE7A3"/>' for k in range(4)) + '</g>' for i in range(4))
    return s + f'<g id="{p}tr">{car}</g>' + ground("#3E5670"), f"tl.fromTo('#{p}tr',{{x:-900}},{{x:2000,duration:5.5,ease:'none',repeat:{int((e - t) / 5.5)}}},{t:.2f});"


def hou(p, t, e):
    s = sky(p, (0, "#16243A"), (.5, "#3E5F74"), (.9, "#8FB0A8"))
    arms = "".join(f'<path d="M0,0 Q{150 * math.cos(a):.0f},{150 * math.sin(a):.0f} {270 * math.cos(a + .9):.0f},{270 * math.sin(a + .9):.0f}" stroke="#DDEBF0" stroke-width="{54 - i % 2 * 16}" fill="none" stroke-linecap="round" opacity="{.5 - i % 2 * .15}"/>' for i, a in enumerate(k * math.pi / 3 for k in range(6)))
    s += f'<g transform="translate(900,330)"><g id="{p}hc">{arms}<circle r="70" fill="#DDEBF0" opacity=".6"/><circle r="26" fill="#2A4256"/></g></g>'
    s += row(BACK, "#2C475C", 11) + row([(640, 100, 330, "step"), (750, 110, 440, "slant"), (1060, 110, 390, "crown")], "#152B3E", 12)
    s += f'<g transform="translate(950,{G})"><path d="M-34,0 V-250 Q-34,-340 0,-385 Q34,-340 34,-250 V0 Z" fill="#F4F6FB"/><path d="M-34,-250 Q-34,-340 0,-385 Q34,-340 34,-250 Z" fill="#D7263D"/><circle cy="-210" r="16" fill="#2B59C3"/><polygon points="-34,-80 -74,0 -34,0" fill="#D7263D"/><polygon points="34,-80 74,0 34,0" fill="#D7263D"/></g>'
    rain = "".join(f'<line x1="{i * 53 % 2100}" y1="0" x2="{i * 53 % 2100 - 26}" y2="80" stroke="#CFE6F2" stroke-width="3" opacity=".45"/>' for i in range(50))
    j = f"tl.fromTo('#{p}hc',{{rotation:0,svgOrigin:'0 0'}},{{rotation:{-(e - t) * 55:.0f},duration:{e - t:.2f},ease:'none'}},{t:.2f});"
    j += "".join(f"tl.fromTo('#{p}rn line:nth-child({i + 1})',{{x:150,y:-100}},{{x:-150,y:960,duration:.5,ease:'none',repeat:{int((e - t) / .5) - 1}}},{t + i * 37 % 50 * .01:.3f});" for i in range(50))
    return s + ground("#35584C") + f'<g id="{p}rn">{rain}</g>', j


def okc(p, t, e):
    s = sky(p, (0, "#1E2A2E"), (.5, "#4F6A58"), (.9, "#D9C77E"))
    s += '<g fill="#161F24">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="230" ry="84"/>' for x, y in ((40, 40), (380, 10), (700, 60), (960, 74), (1240, 50), (1560, 10), (1880, 40))) + '</g>'
    s += row([(1130, 84, 220, ""), (1226, 96, 340, "slant"), (1334, 80, 240, "step"), (560, 80, 180, ""), (470, 74, 230, "step")], "#22332F", 13)
    fun = "".join(f'<ellipse class="{p}f" id="{p}f{i}" cx="880" cy="{110 + i * 33}" rx="{max(22, 250 - i * 10.2):.0f}" ry="{max(12, 44 - i * 1.3):.0f}" fill="{["#39484A", "#4C5D5C", "#2C393C"][i % 3]}" opacity=".93"/>' for i in range(24))
    deb = "".join(f'<rect id="{p}d{i}" x="870" y="{600 + i * 41 % 260}" width="{12 + i % 3 * 8}" height="10" fill="#8A6A3C"/>' for i in range(12))
    s += f'<g id="{p}tw">{fun}<ellipse cx="880" cy="{G - 6}" rx="120" ry="26" fill="#6B5B3A" opacity=".8"/>{deb}</g>'
    s += "".join(f'<path d="M{x},{G} q{6 if i % 2 else -6},-34 {12 if i % 2 else -8},-{44 + i % 4 * 10}" stroke="#D9B856" stroke-width="5" fill="none"/>' for i, x in enumerate(range(0, 1920, 17)))
    n = lambda d: int((e - t) / d)
    j = "".join(f"tl.fromTo('#{p}f{i}',{{x:{-10 - i * 1.6:.1f}}},{{x:{10 + i * 1.6:.1f},duration:.42,yoyo:true,repeat:{n(.42)},ease:'sine.inOut'}},{t + i * .045:.3f});" for i in range(24))
    j += "".join(f"tl.fromTo('#{p}d{i}',{{x:{-150 - i * 6},rotation:0}},{{x:{150 + i * 6},rotation:360,duration:{.5 + i % 3 * .12:.2f},yoyo:true,repeat:{n(.5 + i % 3 * .12)},ease:'sine.inOut'}},{t + i * .07:.2f});" for i in range(12))
    j += f"tl.fromTo('#{p}tw',{{x:-60}},{{x:90,duration:{e - t:.2f},ease:'none'}},{t:.2f});"
    return s + ground("#A98F3D", "#1C1A10"), j


ART = dict(lv=lv, phx=phx, clt=clt, den=den, aus=aus, chi=chi, hou=hou, okc=okc)


# ---------------- map (us-atlas, from public-domain Census boundaries; already projected 975x610)
def states():
    d = json.loads((HERE / "data/us-states-albers.json").read_text())
    (sx, sy), (tx, ty) = d["transform"]["scale"], d["transform"]["translate"]
    arcs = []
    for a in d["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    out = {}
    for g in d["objects"]["states"]["geometries"]:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]; path = ""
        for poly in polys:
            for ring in poly:
                pts = []
                for i in ring: pts += (arcs[i] if i >= 0 else arcs[~i][::-1])[1 if pts else 0:]
                path += "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
        out[g["properties"]["name"]] = path
    return out


def project(lon, lat):
    """d3.geoAlbersUsa, lower 48, scale 1300, translate (487.5, 305)."""
    r = math.radians; a, b = r(29.5), r(45.5); n = (math.sin(a) + math.sin(b)) / 2
    c = math.cos(a) ** 2 + 2 * n * math.sin(a); rho = lambda ph: math.sqrt(c - 2 * n * math.sin(ph)) / n
    def raw(l, ph): return rho(ph) * math.sin(n * l), rho(0) - rho(ph) * math.cos(n * l)
    x, y = raw(r(lon + 96), r(lat)); x0, y0 = raw(r(-.6), r(38.7))
    return 487.5 + 1300 * (x - x0), 305 - 1300 * (y - y0)
