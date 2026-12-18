"""Kids Short (1080x1920): "Forest Friends" v2. Ten animals; each sings its line, we hear the
real animal where we have a recording, then a "Did you know?" fact is acted out.
The forest is built in depth layers with a moving camera, and the day turns to golden hour."""
import sys, pathlib, json, math, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"
sys.path.insert(0, str(TOOLS)); sys.path.insert(0, str(HERE))
import animals, audio

ROOT = HERE / "song"
BPM = 120
BAR = 240 / BPM
REAL = {"owl", "frog", "fox", "squirrel", "wolf", "bird"}      # animals with a real recording
sc = json.load(open(ROOT / "assets/vo/timings.json"))
S = {s["id"]: s for s in sc}
TEXT = {d["id"]: d["text"].split() for d in json.load(open(HERE / "script.json"))["song"]}
for s in sc:
    if len(TEXT[s["id"]]) == len(s["words"]):
        for w, shown in zip(s["words"], TEXT[s["id"]]):
            w["shown"] = shown
    else:
        print("note: caption words differ for", s["id"])

# ---- timeline: 1 bar lead-in; verse 2 bars, real sound 1 bar, fact 2 bars; 2 bars to finish
t, bars = BAR, 1
soft, rest, real_at = set(), set(), {}
for s in sc:
    n = max(4 if s["id"] in ("intro", "outro") else 2, math.ceil((s["words"][-1]["end"] + .1) / BAR))
    if s["id"].endswith("_f"):
        soft |= set(range(bars, bars + n))
    s["start"] = round(t + .05, 3)
    s["slot"] = (round(t, 3), round(t + n * BAR, 3))
    for w in s["words"]:
        w["abs"] = round(s["start"] + w["start"], 3); w["absend"] = round(s["start"] + w["end"], 3)
    t += n * BAR; bars += n
    if s["id"] in REAL:
        real_at[s["id"]] = round(t, 3)
        rest.add(bars); t += BAR; bars += 1
bars += 2
TOTAL = round(bars * BAR + 1.0, 2)
audio.make_music(ROOT / "assets/sfx", BPM, bars, soft, rest)
subprocess.run([sys.executable, str(TOOLS / "kids_audio.py"), str(ROOT / "assets/fx"), "4"], check=True, capture_output=True)
(ROOT / "assets/fx/music.wav").unlink(missing_ok=True)


def kw(s, tok, n=1):
    k = 0
    for w in s["words"]:
        if tok in re.sub(r"[^\w]", "", w["w"].lower()):
            k += 1
            if k == n:
                return w["abs"]
    raise KeyError(f"{tok} #{n} in {s['id']}")


def sound_times(s, tok):
    out = []
    for n in range(1, 4):
        try: out.append(kw(s, tok, n))
        except KeyError: break
    return out


# name, label, colour, sound word, bubble, home (x, y, scale), action
ANIMALS = [
    ("bear", "BEAR", "#A0673E", "grr", "GRR!", (715, 1400, .66), "roar"),
    ("owl", "OWL", "#9C6B4E", "hoo", "HOO!", (165, 872, .44), "owl"),
    ("frog", "FROG", "#3DAA3D", "ribbit", "RIBBIT!", (150, 1640, .47), "hop"),
    ("fox", "FOX", "#FF7A21", "yip", "YIP!", (560, 1600, .58), "tail"),
    ("rabbit", "BUNNY", "#FF7A9A", "hop", "HOP!", (345, 1610, .52), "hop"),
    ("deer", "DEER", "#B8763F", "leap", "LEAP!", (440, 1385, .66), "leap"),
    ("squirrel", "SQUIRREL", "#C0703A", "munch", "MUNCH!", (935, 1370, .46), "munch"),
    ("wolf", "WOLF", "#6F7C94", "howl", "HOWL!", (185, 1400, .62), "howl"),
    ("bird", "BIRD", "#3584E0", "tweet", "TWEET!", (880, 722, .38), "flap"),
    ("hedgehog", "HEDGEHOG", "#6D4C41", "sniff", "SNIFF!", (800, 1625, .48), "sniff"),
]
SX, SY, SS = 540, 760, 1.55     # where an animal stands while it sings
EARS = {"bear": ("82 90", "218 90"), "fox": ("105 115", "195 115"), "rabbit": ("118 120", "182 120"), "deer": ("110 112", "190 112"),
        "wolf": ("107 110", "193 110"), "squirrel": ("108 78", "172 78")}
EYES_O = "transformOrigin:'50% 50%'"

js, ui, props, sfx = [], [], [], []
add = js.append
sh = animals.shade


def loop(sel, frm, to, dur, start=0.0, end=None, ease="sine.inOut"):
    n = max(1, int(((end or TOTAL) - start) / dur))
    add(f"tl.fromTo('{sel}',{{{frm}}},{{{to},duration:{dur},yoyo:true,repeat:{n},ease:'{ease}'}},{start:.2f});")


# ================= scenery, back to front. Each layer is wider than the screen so the camera can move
M = 160
def layer(lid, inner, style=""):
    return (f'<div class="layer" id="{lid}" style="{style}"><svg width="{1080 + 2 * M}" height="{1920 + 2 * M}" viewBox="{-M} {-M} {1080 + 2 * M} {1920 + 2 * M}" '
            f'style="position:absolute;left:{-M}px;top:{-M}px;overflow:visible">{inner}</svg></div>')


def pine(x, y, h, c):
    """Three stacked skirts with a lit left side."""
    out = f'<rect x="{x - h * .035:.0f}" y="{y - h * .1:.0f}" width="{h * .07:.0f}" height="{h * .16:.0f}" fill="#6B4630"/>'
    lit, dark = animals._mix(c, "#ffffff", .16), animals._mix(c, "#123a3a", .28)
    for k in range(3):
        b = y - h * .08 - k * h * .24; w = h * (.3 - k * .065); tip = b - h * .42
        out += (f'<polygon points="{x},{tip:.0f} {x - w:.0f},{b:.0f} {x},{b + h * .03:.0f}" fill="{lit}"/>'
                f'<polygon points="{x},{tip:.0f} {x + w:.0f},{b:.0f} {x},{b + h * .03:.0f}" fill="{dark}"/>')
    return out


def round_tree(tid, x, y, r, c, base):
    blobs = [(0, -.75, .95), (-.72, -.3, .68), (.72, -.34, .7), (-.35, -1.1, .6), (.4, -1.15, .58), (0, -.2, .75)]
    return (f'<path d="M{x - r * .17:.0f},{base} C{x - r * .08:.0f},{y + r * .9:.0f} {x - r * .12:.0f},{y + r * .4:.0f} {x - r * .13:.0f},{y - r * .3:.0f} L{x + r * .13:.0f},{y - r * .3:.0f} '
            f'C{x + r * .12:.0f},{y + r * .4:.0f} {x + r * .08:.0f},{y + r * .9:.0f} {x + r * .2:.0f},{base} Z" fill="url(#bark)"/>'
            f'<g id="{tid}">' + "".join(sh(f'<circle cx="{x + a * r:.0f}" cy="{y + b * r:.0f}" r="{s * r:.0f}" fill="{c}"/>') for a, b, s in blobs) + "</g>")


def grass(x, y, h, c):
    return "".join(f'<path d="M{x + dx - 5},{y} Q{x + dx},{y - h * .6:.0f} {x + dx + lean},{y - h * k:.0f} Q{x + dx + 5},{y - h * .5:.0f} {x + dx + 5},{y} Z" fill="{c}"/>'
                   for dx, lean, k in [(-14, -14, .8), (0, 3, 1), (14, 16, .75)])


far = "".join(pine(x, 1385 + (x * 37) % 50, 290 + (x * 53) % 120, "#8CC9B4") for x in range(-150, 1240, 74))
mid = "".join(pine(x, 1425 + (x * 29) % 40, 375 + (x * 41) % 170, "#4FA97C") for x in range(-150, 1240, 128))
flowers = "".join(f'<g class="flw" transform="translate({x},{y})"><rect x="-2" y="0" width="4" height="26" fill="#4E9F46"/>'
                  + sh("".join(f'<circle cx="{11 * math.cos(k * 1.257):.1f}" cy="{11 * math.sin(k * 1.257):.1f}" r="9" fill="{c}"/>' for k in range(5)) + '<circle r="7" fill="#FFD23F"/>') + "</g>"
                  for x, y, c in [(52, 1500, "#FF8FA3"), (300, 1730, "#ffffff"), (462, 1540, "#FFC93C"), (655, 1735, "#FF8FA3"), (905, 1530, "#A66CFF"),
                                  (1010, 1720, "#ffffff"), (230, 1840, "#FFC93C"), (770, 1850, "#A66CFF"), (520, 1850, "#FF8FA3")])
mush = "".join(f'<g transform="translate({x},{y}) scale({k})">' + sh('<ellipse cx="0" cy="22" rx="30" ry="6" fill="#4f9a46"/><rect x="-9" y="-4" width="18" height="27" rx="7" fill="#FFF3E0"/><path d="M-30,0 A30,26 0 0 1 30,0 Q0,9 -30,0 Z" fill="#E63946"/>')
               + '<circle cx="-11" cy="-11" r="5" fill="#fff"/><circle cx="10" cy="-15" r="4" fill="#fff"/><circle cx="2" cy="-5" r="3" fill="#fff"/></g>' for x, y, k in [(458, 1735, 1), (1000, 1570, 1.2), (40, 1790, 1.1)])
tufts = "".join(grass(x, 1420 + (x * 71) % 430, 34 + x % 18, ["#57B04E", "#69C25C", "#4AA046"][x % 3]) for x in range(-120, 1210, 47) if not 10 < x < 290)

defs = """<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="bark" x1="0" x2="1"><stop offset="0" stop-color="#A67648"/><stop offset=".45" stop-color="#80532F"/><stop offset="1" stop-color="#54331D"/></linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A5E283"/><stop offset=".35" stop-color="#77CB62"/><stop offset="1" stop-color="#419A4B"/></linearGradient>
<linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C3EBC9"/><stop offset="1" stop-color="#9AD8A0"/></linearGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".6" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="pond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B7E9FF"/><stop offset="1" stop-color="#3F9FE0"/></linearGradient>
<linearGradient id="pathg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3E3B8"/><stop offset="1" stop-color="#D3B67C"/></linearGradient>
<radialGradient id="sunglow"><stop offset="0" stop-color="#FFF6C8" stop-opacity=".95"/><stop offset=".35" stop-color="#FFE58A" stop-opacity=".45"/><stop offset="1" stop-color="#FFE58A" stop-opacity="0"/></radialGradient>
<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3B8" stop-opacity=".6"/><stop offset="1" stop-color="#FFF3B8" stop-opacity="0"/></linearGradient>
<radialGradient id="shadow"><stop offset="0" stop-color="#12351f" stop-opacity=".5"/><stop offset=".6" stop-color="#12351f" stop-opacity=".28"/><stop offset="1" stop-color="#12351f" stop-opacity="0"/></radialGradient>
</defs></svg>"""

sky = (f'<div class="full" style="background:linear-gradient(#6EC3FF,#BFE9FF 50%,#EAF9E0)"></div>'
       f'<div class="full" id="gold" style="opacity:0;background:linear-gradient(#EE8FC0,#FFAE92 36%,#FFE0A6 70%)"></div>'
       + layer("Lsun", '<circle cx="870" cy="112" r="420" fill="url(#sunglow)"/>' + sh('<circle cx="870" cy="112" r="84" fill="#FFD23F"/>')
               + '<g id="sun_eyes"><ellipse cx="844" cy="104" rx="8" ry="11" fill="#5A3E00"/><ellipse cx="896" cy="104" rx="8" ry="11" fill="#5A3E00"/></g><path d="M848,134 Q870,156 892,134" stroke="#5A3E00" stroke-width="6" fill="none" stroke-linecap="round"/>')
       + layer("Lcloud", "".join(f'<g transform="translate({x},{y}) scale({k})" opacity=".92"><ellipse cx="0" cy="22" rx="112" ry="34" fill="#fff"/><circle cx="-38" cy="4" r="42" fill="#fff"/><circle cx="24" cy="-12" r="54" fill="#fff"/><ellipse cx="6" cy="34" rx="92" ry="18" fill="#DCEFFB"/></g>'
                                 for x, y, k in [(150, 150, 1), (560, 90, .7), (1050, 470, .8), (-60, 520, .8)])))

ground = f"""<path d="M{-M},1385 Q250,1325 540,1362 T{1080 + M},1350 V{1920 + M} H{-M} Z" fill="url(#ground)"/>
<path d="M410,{1920 + M} C500,1780 610,1660 560,1362 L606,1364 C690,1660 690,1780 720,{1920 + M} Z" fill="url(#pathg)" opacity=".9"/>
<ellipse cx="146" cy="1706" rx="158" ry="52" fill="#3c8b45"/><ellipse cx="146" cy="1700" rx="150" ry="46" fill="url(#pond)"/>
<g id="ripple"><ellipse cx="146" cy="1702" rx="112" ry="30" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/></g>
<ellipse cx="95" cy="1432" rx="170" ry="26" fill="url(#shadow)"/><ellipse cx="1010" cy="1424" rx="150" ry="22" fill="url(#shadow)"/>
{round_tree('treeL', 70, 1090, 195, "#35A05C", 1440)}{round_tree('treeR', 1010, 950, 185, "#3DAE66", 1425)}
<path d="M70,960 Q170,938 268,944 L268,958 Q170,956 70,986 Z" fill="url(#bark)"/><path d="M1010,800 Q900,772 800,780 L800,793 Q900,790 1010,826 Z" fill="url(#bark)"/>
{tufts}{mush}{flowers}@@STUMP@@"""

def ledge(cx, top, rx, base):
    """A tree stump with a grassy top."""
    w = rx * .86
    roots = f'M{cx - w},{top} L{cx - w * .93:.0f},{base - 70} Q{cx - w},{base - 10} {cx - w * 1.2:.0f},{base} Q{cx},{base + 34} {cx + w * 1.2:.0f},{base} Q{cx + w},{base - 10} {cx + w * .93:.0f},{base - 70} L{cx + w},{top} Z'
    lines = "".join(f'<path d="M{cx + w * k:.0f},{top + 40} q{6 if i % 2 else -6},{(base - top) * .35:.0f} 0,{(base - top) * (.5 + .12 * (i % 3)):.0f}" stroke="#4A2C19" stroke-width="6" opacity=".35" fill="none" stroke-linecap="round"/>' for i, k in enumerate([-.75, -.5, -.22, .1, .38, .66]))
    fringe = "".join(f'<path d="M{cx + rx * math.cos(a) - 16:.0f},{top + rx * .16 * math.sin(a):.0f} q16,{46 + (i * 17) % 26} 32,0 Z" fill="#55AE4C"/>' for i, a in enumerate([.08 + k * .199 for k in range(16)]))
    return (f'<path d="{roots}" fill="url(#bark)"/>{lines}{fringe}<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{rx * .17:.0f}" fill="#6CC45C"/>'
            f'<ellipse cx="{cx}" cy="{top - 5}" rx="{rx * .94:.0f}" ry="{rx * .135:.0f}" fill="#93DB78"/>')


ground = ground.replace("@@STUMP@@", ledge(540, 985, 285, 1425))

# ---- animals live in the same layer as the ground, so they move with it
an_html = []
for i, (name, *_r) in enumerate(ANIMALS):
    ball = f'<div id="hog_ball" class="abs0" style="opacity:0;transform-origin:150px 178px"><svg width="300" height="300" viewBox="0 0 300 300" style="overflow:visible">{sh(animals.hedgehog_ball())}</svg></div>' if name == "hedgehog" else ""
    an_html.append(f'<div class="an" id="{name}"><svg class="shd" width="360" height="70" viewBox="0 0 360 70"><ellipse cx="180" cy="35" rx="170" ry="32" fill="url(#shadow)"/></svg>'
                   f'<div id="{name}_in" class="abs0"><div id="{name}_br" class="abs0">{animals.svg(name)}</div>{ball}</div></div>')

fg = "".join(grass(x, 1960, 210 + (x * 37) % 90, c) for x, c in [(-60, "#2C7B40"), (40, "#256C38"), (150, "#2F8445"), (930, "#2F8445"), (1030, "#256C38"), (1130, "#2C7B40")])
fg += "".join(f'<ellipse cx="{x}" cy="{y}" rx="120" ry="46" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in
              [(-40, -10, 35, "#2C7B40"), (70, -50, 20, "#256C38"), (1120, 0, -35, "#2C7B40"), (1010, -50, -18, "#256C38")])

for tid, o in (("treeL", "70 1180"), ("treeR", "1010 1040")):
    loop(f"#{tid}", f"rotation:-1.6,svgOrigin:'{o}'", "rotation:1.6", 2.4)
loop(".flw", "rotation:-7,transformOrigin:'50% 100%'", "rotation:7", BAR / 2)
loop("#ripple", "scale:.75,opacity:.9,transformOrigin:'50% 50%'", "scale:1.1,opacity:.2", 1.6)
add(f"tl.fromTo('#Lcloud',{{x:-60}},{{x:110,duration:{TOTAL},ease:'none'}},0);")
for tt in range(4, int(TOTAL), 7):
    add(f"tl.fromTo('#sun_eyes',{{scaleY:1,{EYES_O}}},{{scaleY:.1,duration:.08,yoyo:true,repeat:1}},{tt});")

# ---- the day: morning, then golden hour from the seventh animal on
gold0 = S["squirrel"]["slot"][0]; gold1 = S["hedgehog"]["slot"][0]
add(f"tl.to('#gold',{{opacity:1,duration:{gold1 - gold0:.2f},ease:'sine.inOut'}},{gold0});")
add(f"tl.to('#warm',{{opacity:1,duration:{gold1 - gold0:.2f},ease:'sine.inOut'}},{gold0});")
add(f"tl.to('#Lsun svg',{{y:400,duration:{gold1 - gold0 + 10:.2f},ease:'sine.inOut'}},{gold0});")

# ---- camera: slides a little to a new side for each animal, moves closer for the fact
DEPTH = {"Lfar": .25, "Lmid": .5, "world": 1.0, "Lfg": 2.1}
def camera(at, dur, x, zoom, ease="sine.inOut"):
    for lid, d in DEPTH.items():
        add(f"tl.to('#{lid}',{{x:{x * d:.1f},scale:{1 + (zoom - 1) * d:.4f},duration:{dur},ease:'{ease}'}},{at:.2f});")

for lid, d in DEPTH.items():
    add(f"tl.set('#{lid}',{{scale:{1 + .16 * d:.3f},x:0}},0);")
camera(.05, S["intro"]["slot"][1] - .6, 0, 1.0, "sine.out")
for i, (name, *_r) in enumerate(ANIMALS):
    x = 34 if i % 2 else -34
    camera(S[name]["slot"][0] + .05, 1.8, x, 1.02)
    f0, f1 = S[name + "_f"]["slot"]
    camera(f0, 1.6, x * .4, 1.085)
    camera(f1 - .75, .7, 0, 1.0)

# ================= actions on each sound word
def action(name, kind, tt):
    a = f"#{name}_in"
    return {
        "roar": f"tl.fromTo('{a}',{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{tt});",
        "owl": f"tl.fromTo('{a}',{{rotation:0}},{{rotation:12,duration:.15,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{tt});"
               f"tl.fromTo('#owl_wingl',{{rotation:0}},{{rotation:24,duration:.14,yoyo:true,repeat:1,svgOrigin:'75 130'}},{tt});"
               f"tl.fromTo('#owl_wingr',{{rotation:0}},{{rotation:-24,duration:.14,yoyo:true,repeat:1,svgOrigin:'225 130'}},{tt});",
        "hop": f"tl.fromTo('{a}',{{y:0}},{{y:-85,duration:.17,yoyo:true,repeat:1,ease:'power2.out'}},{tt});"
               f"tl.fromTo('#{name} .shd',{{scale:1}},{{scale:.65,duration:.17,yoyo:true,repeat:1}},{tt});",
        "tail": f"tl.fromTo('#fox_tail',{{rotation:0}},{{rotation:-22,duration:.13,yoyo:true,repeat:1,svgOrigin:'200 260'}},{tt});"
                f"tl.fromTo('{a}',{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:1}},{tt});",
        "leap": f"tl.fromTo('{a}',{{y:0,rotation:0}},{{y:-85,rotation:-8,duration:.2,yoyo:true,repeat:1,ease:'power2.out',transformOrigin:'50% 97%'}},{tt});"
                f"tl.fromTo('#{name} .shd',{{scale:1}},{{scale:.65,duration:.2,yoyo:true,repeat:1}},{tt});",
        "munch": f"tl.fromTo('{a}',{{scaleY:1,scaleX:1}},{{scaleY:.9,scaleX:1.06,duration:.12,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{tt});",
        "howl": f"tl.fromTo('{a}',{{rotation:0}},{{rotation:-12,duration:.3,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{tt});",
        "flap": f"tl.fromTo('#bird_wingl',{{rotation:0}},{{rotation:55,duration:.08,yoyo:true,repeat:3,svgOrigin:'95 150'}},{tt});"
                f"tl.fromTo('#bird_wingr',{{rotation:0}},{{rotation:-55,duration:.08,yoyo:true,repeat:3,svgOrigin:'205 150'}},{tt});"
                f"tl.fromTo('{a}',{{y:0}},{{y:-50,duration:.16,yoyo:true,repeat:1}},{tt});",
        "sniff": f"tl.fromTo('#hedgehog_nose',{{scale:1}},{{scale:1.5,duration:.1,yoyo:true,repeat:1,svgOrigin:'150 236'}},{tt});"
                 f"tl.fromTo('{a}',{{scaleX:1}},{{scaleX:1.06,duration:.1,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{tt});",
    }[kind]


# ================= "Did you know?" scenes, drawn around the animal (stage spans about x 310-770, y 530-990)
def prop(pid, x, y, inner, z=60, w=200, h=200):
    props.append(f'<div class="prop" id="{pid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible">{inner}</svg></div>')

def pop_in(pid, at, dur=.45):
    add(f"tl.fromTo('#{pid}',{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:{dur},ease:'back.out(2)'}},{at:.2f});")

def out(pid, at):
    add(f"tl.to('#{pid}',{{opacity:0,duration:.25}},{at:.2f});")

def closed_eyes(name, a, b):
    add(f"tl.to('#{name}_eyes',{{scaleY:.1,{EYES_O},duration:.15}},{a:.2f});tl.to('#{name}_eyes',{{scaleY:1,{EYES_O},duration:.15}},{b:.2f});")


NOTE = lambda c: f'<ellipse cx="22" cy="78" rx="20" ry="15" fill="{c}" transform="rotate(-18 22 78)"/><rect x="36" y="10" width="7" height="68" rx="3" fill="{c}"/><path d="M40,10 Q74,20 64,50 Q62,32 40,32 Z" fill="{c}"/>'
ARC = '<path d="M20,20 Q70,70 20,120 M55,0 Q125,70 55,140" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'

def side_stump(pid, cx, top, rx, at, leave):
    """A smaller stump that grows up beside the animal for the fact scene, then sinks away."""
    h = 1400 - top
    prop(pid, cx - rx, top - 40, ledge(rx, 40, rx, h + 40), z=5, w=2 * rx, h=h + 60)
    add(f"tl.fromTo('#{pid}',{{opacity:1,scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.4,ease:'back.out(1.3)',immediateRender:false}},{at:.2f});")
    add(f"tl.to('#{pid}',{{scaleY:0,opacity:0,duration:.3}},{leave:.2f});")


def fact(name):
    f = S[name + "_f"]; a, b = f["slot"]; e = b - .85      # e: props leave before the walk home
    if name == "bear":
        side_stump("st_bear", 130, 985, 112, a, e)
        prop("honey", 30, 800, sh('<ellipse cx="100" cy="186" rx="80" ry="12" fill="#4f9a46"/><path d="M34,64 Q0,130 44,184 H156 Q200,130 166,64 Z" fill="#E08A2E"/><ellipse cx="100" cy="62" rx="76" ry="20" fill="#FFC93C"/><path d="M40,66 Q44,120 62,104 Q74,82 90,112 Q104,134 118,96 Q130,78 142,98 Q158,104 160,66 Z" fill="#FFC93C"/>')
             + '<rect x="46" y="128" width="108" height="36" rx="14" fill="#FFF3E0"/><text x="100" y="156" text-anchor="middle" font-size="28" fill="#A0673E" font-family="Fredoka" font-weight="700">HONEY</text>')
        pop_in("honey", a + .1)
        for k in range(3):
            prop(f"smell{k}", 130 + k * 70, 640 + k * 22, '<path d="M10,150 C50,110 -20,80 30,40 C50,24 40,10 60,0" stroke="#FFE066" stroke-width="13" fill="none" stroke-linecap="round" opacity=".95"/>', w=80, h=160)
            add(f"tl.fromTo('#smell{k}',{{opacity:0,x:-60,y:40}},{{opacity:1,x:30,y:-20,duration:.8,repeat:1,ease:'sine.out'}},{a + .5 + k * .25:.2f});"); out(f"smell{k}", e)
        for k in range(5):
            add(f"tl.fromTo('#bear_nose',{{scale:1}},{{scale:1.5,duration:.12,yoyo:true,repeat:1,svgOrigin:'150 153'}},{a + .8 + k * .42:.2f});")
        out("honey", e)
    elif name == "owl":
        turn = kw(f, "turn"); back = kw(f, "behind")
        add(f"tl.fromTo('#owl_face',{{x:0,scaleX:1,opacity:1,transformOrigin:'50% 50%'}},{{x:66,scaleX:.1,opacity:0,duration:.45,ease:'sine.in',immediateRender:false}},{turn:.2f});")
        add(f"tl.fromTo('#owl_face',{{x:-66,scaleX:.1,opacity:0,transformOrigin:'50% 50%'}},{{x:0,scaleX:1,opacity:1,duration:.45,ease:'back.out(1.5)',immediateRender:false}},{back + .35:.2f});")
        side_stump("st_owl", 145, 1050, 100, a, e)
        prop("peek", 60, 880, animals.svg("rabbit", 170, extra=True), z=45, w=170, h=170)
        add(f"tl.fromTo('#peek',{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,ease:'back.out(2)'}},{a + .3:.2f});")
        for k, (x, y, d) in enumerate([(290, 420, 1), (640, 420, 1)]):
            prop(f"turn{k}", x, y, f'<path d="M{20 if d > 0 else 130},90 Q75,10 {130 if d > 0 else 20},70" stroke="#FFE066" stroke-width="15" fill="none" stroke-linecap="round"/><polygon points="{"146,92 104,74 142,44" if d > 0 else "4,92 46,74 8,44"}" fill="#FFE066"/>', w=150, h=100)
            pop_in(f"turn{k}", turn + k * .2); out(f"turn{k}", e)
        out("peek", e)
    elif name == "frog":
        for k in range(12):
            x = 330 + (k * 97) % 400
            prop(f"drop{k}", x, 480, sh('<path d="M20,0 C34,24 40,34 40,44 A20,20 0 0 1 0,44 C0,34 6,24 20,0 Z" fill="#4FB7FF"/>') + '<ellipse cx="12" cy="42" rx="5" ry="8" fill="#fff" opacity=".8"/>', w=40, h=64)
            tt = a + .1 + (k % 6) * .22
            add(f"tl.fromTo('#drop{k}',{{opacity:0,y:-60,scale:1}},{{opacity:1,y:{170 + (k * 53) % 130},duration:.5,repeat:2,ease:'power1.in'}},{tt + (k // 6) * .6:.2f});")
            add(f"tl.to('#drop{k}',{{opacity:0,scale:.2,duration:.2}},{tt + (k // 6) * .6 + 1.5:.2f});")
        add(f"tl.fromTo('#frog_in',{{scaleX:1,scaleY:1}},{{scaleX:1.07,scaleY:1.05,duration:.35,yoyo:true,repeat:5,transformOrigin:'50% 97%'}},{a + .6:.2f});")
        closed_eyes("frog", a + 1.0, e)
    elif name == "fox":
        tail = kw(f, "tail")
        add(f"tl.to('#fox_tail',{{opacity:0,duration:.2}},{tail:.2f});tl.fromTo('#fox_wrap',{{opacity:0,scaleX:.1,svgOrigin:'250 250'}},{{opacity:1,scaleX:1,duration:.45,ease:'back.out(1.4)'}},{tail:.2f});")
        closed_eyes("fox", kw(f, "blanket"), e)
        for k in range(3):
            prop(f"zz{k}", 720 + k * 62, 600 - k * 74, f'<text x="0" y="80" font-size="{70 + k * 18}" fill="#fff" stroke="#3D6FB8" stroke-width="5" paint-order="stroke" font-family="Fredoka" font-weight="700">z</text>', w=90, h=90)
            pop_in(f"zz{k}", kw(f, "blanket") + k * .2); out(f"zz{k}", e)
        add(f"tl.to('#fox_wrap',{{opacity:0,duration:.2}},{e:.2f});tl.to('#fox_tail',{{opacity:1,duration:.2}},{e:.2f});")
    elif name == "rabbit":
        g = kw(f, "growing")
        add(f"tl.to('#rabbit_teeth',{{scaleY:3.4,scaleX:1.35,svgOrigin:'150 186',duration:1.2,ease:'power1.inOut'}},{kw(f, 'teeth'):.2f});")
        prop("carrot", 800, 700, sh('<path d="M40,60 Q100,40 130,80 Q110,190 60,250 Q26,160 40,60 Z" fill="#FF8A3D"/><path d="M78,60 Q50,10 34,0 Q66,0 84,30 Q90,0 112,-14 Q108,24 98,58 Z" fill="#4CBF5A"/>')
             + '<path d="M56,100 h26 M100,130 h-24 M60,168 h22" stroke="#D9641E" stroke-width="6" stroke-linecap="round"/>', w=170, h=260)
        add(f"tl.fromTo('#carrot',{{opacity:0,x:200,rotation:30}},{{opacity:1,x:0,rotation:18,duration:.5,ease:'back.out(1.6)'}},{a + .2:.2f});tl.to('#carrot',{{x:-110,duration:.4}},{g:.2f});")
        for k in range(4):
            add(f"tl.fromTo('#rabbit_in',{{scaleY:1}},{{scaleY:.95,duration:.09,yoyo:true,repeat:1,transformOrigin:'50% 97%'}},{g + .35 + k * .19:.2f});")
        add(f"tl.to('#rabbit_teeth',{{scaleY:1,scaleX:1,svgOrigin:'150 186',duration:.5}},{g + .4:.2f});"); out("carrot", e)
    elif name == "deer":
        side_stump("st_deer", 915, 1010, 150, a, e)
        prop("fawn", 785, 700, re.sub(r'<path d="M118,80 L100.*?/>', "", animals.svg("deer", 260, extra=True)), z=45, w=260, h=260)
        bush = sh("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3FA257"/>' for x, y, r in [(60, 110, 62), (150, 80, 78), (245, 108, 66), (110, 140, 58), (200, 142, 60)]))
        bush += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".75"/>' for x, y, r in [(70, 90, 8), (120, 60, 7), (165, 100, 9), (215, 70, 7), (250, 110, 8), (110, 130, 7), (190, 140, 7)])
        prop("bush", 760, 835, bush, w=310, h=200)
        add(f"tl.fromTo('#bush',{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.45,ease:'back.out(1.8)',transformOrigin:'50% 100%'}},{a + .05:.2f});")
        add(f"tl.fromTo('#fawn',{{opacity:0,y:150}},{{opacity:1,y:0,duration:.45,ease:'back.out(1.6)'}},{a + .3:.2f});")
        h = kw(f, "hide")
        add(f"tl.to('#fawn',{{y:190,duration:.3,ease:'power2.in'}},{h - .05:.2f});tl.to('#fawn',{{y:30,duration:.35,ease:'back.out(2)'}},{h + .55:.2f});")
        out("fawn", e); out("bush", e)
    elif name == "squirrel":
        side_stump("st_squirrel", 925, 985, 125, a, e + .1)
        prop("mound", 815, 940, sh('<ellipse cx="110" cy="44" rx="104" ry="30" fill="#8A5A35"/>'), w=220, h=80, z=61)
        prop("acorn", 885, 560, sh('<ellipse cx="40" cy="56" rx="30" ry="38" fill="#B5652B"/><path d="M4,38 Q40,-10 76,38 Q40,52 4,38 Z" fill="#6D4C41"/><rect x="35" y="-6" width="10" height="20" rx="4" fill="#6D4C41"/>'), w=80, h=96, z=60)
        prop("sap", 795, 540, '<rect x="122" y="180" width="18" height="250" rx="8" fill="url(#bark)"/>' + sh("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4CBF5A"/>' for x, y, r in [(130, 110, 92), (60, 170, 56), (202, 170, 58), (130, 190, 62)])), w=260, h=430, z=60)
        pop_in("mound", a + .05)
        add(f"tl.fromTo('#acorn',{{opacity:0,y:-120,rotation:-20}},{{opacity:1,y:0,rotation:0,duration:.35}},{a + .15:.2f});tl.to('#acorn',{{y:370,rotation:160,duration:.45,ease:'power2.in'}},{a + .8:.2f});tl.to('#acorn',{{opacity:0,duration:.1}},{a + 1.25:.2f});")
        add(f"tl.fromTo('#sap',{{scale:0,opacity:1,transformOrigin:'50% 100%'}},{{scale:1,duration:1.1,ease:'back.out(1.5)'}},{kw(f, 'grow') - .1:.2f});")
        for p in ("mound", "sap"): out(p, e + .1)
    elif name == "wolf":
        for k, (x, y, d) in enumerate([(25, 930, 1), (845, 930, -1)]):
            side_stump(f"st_wolf{k}", x + 105, 1128, 100, a, e)
            prop(f"pup{k}", x, y, f'<g transform="{"" if d > 0 else "translate(210,0) scale(-1,1)"}">{animals.svg("wolf", 210, extra=True)}</g>', z=45, w=210, h=210)
            prop(f"arc{k}", x + (150 if d > 0 else -60), y - 120, f'<g transform="{"rotate(-40 60 70)" if d > 0 else "translate(130,0) scale(-1,1) rotate(-40 60 70)"}">{ARC}</g>', w=130, h=140)
            pop_in(f"pup{k}", a + .1 + k * .2)
            for r in range(2):
                tt = kw(f, "talk") + k * .4 + r * .9
                add(f"tl.fromTo('#arc{k}',{{opacity:0,scale:.6}},{{opacity:1,scale:1.1,duration:.35,yoyo:true,repeat:1}},{tt:.2f});")
                add(f"tl.fromTo('#pup{k}',{{rotation:0}},{{rotation:{-10 * d},duration:.35,yoyo:true,repeat:1}},{tt:.2f});")
            out(f"pup{k}", e)
        add(action("wolf", "howl", round(a + .3, 2)))
    elif name == "bird":
        prop("nest", 330, 890, sh('<path d="M10,40 Q210,0 410,40 Q380,160 210,164 Q40,160 10,40 Z" fill="#A87443"/>') + "".join(f'<path d="M{20 + k * 12},{50 + (k * 29) % 70} q90,{-18 + (k * 13) % 40} 190,{(k * 17) % 24}" stroke="{["#7A4E2D", "#C99A62", "#5F3B20"][k % 3]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(16)), w=420, h=170)
        add(f"tl.fromTo('#nest',{{opacity:0,y:120}},{{opacity:1,y:0,duration:.5,ease:'back.out(1.5)'}},{a + .05:.2f});")
        for k in range(6):
            side = -1 if k % 2 else 1
            prop(f"note{k}", 500 + side * 190, 560, NOTE(["#FF4D5E", "#FFC93C", "#3DCB7A", "#A66CFF", "#FF8A3D", "#ffffff"][k]), w=80, h=100)
            tt = a + .3 + k * .42
            add(f"tl.fromTo('#note{k}',{{opacity:0,x:0,y:60,scale:.4}},{{opacity:1,x:{side * 130},y:-70,scale:1.2,duration:.9,ease:'sine.out'}},{tt:.2f});tl.to('#note{k}',{{opacity:0,duration:.2}},{min(tt + .9, e):.2f});")
        for k in range(4):
            add(action("bird", "flap", round(a + .6 + k * .6, 2)))
        out("nest", e)
    elif name == "hedgehog":
        r = kw(f, "roll"); safe = kw(f, "safe")
        add(f"tl.to('#hedgehog_br',{{opacity:0,duration:.12}},{r:.2f});tl.fromTo('#hog_ball',{{opacity:0}},{{opacity:1,duration:.15}},{r:.2f});")
        add(f"tl.to('#hedgehog_in',{{x:-62,duration:.65,ease:'sine.inOut'}},{r + .15:.2f});tl.to('#hog_ball',{{rotation:-200,duration:.65,ease:'sine.inOut'}},{r + .15:.2f});")
        add(f"tl.to('#hedgehog_in',{{x:0,duration:.65,ease:'sine.inOut'}},{r + .85:.2f});tl.to('#hog_ball',{{rotation:0,duration:.65,ease:'sine.inOut'}},{r + .85:.2f});")
        add(f"tl.to('#hog_ball',{{opacity:0,duration:.12}},{safe + .25:.2f});tl.to('#hedgehog_br',{{opacity:1,duration:.12}},{safe + .25:.2f});")
        add(f"tl.fromTo('#hedgehog_in',{{y:0}},{{y:-40,duration:.15,yoyo:true,repeat:1}},{safe + .3:.2f});")


# ================= each animal: arrive, sing, real sound, fact, go home
outro0 = S["outro"]["slot"][0]
SPEAKER = '<svg width="64" height="64" viewBox="0 0 64 64"><path d="M6,24 H18 L34,10 V54 L18,40 H6 Z" fill="#fff"/><path d="M42,22 Q50,32 42,42 M49,14 Q63,32 49,50" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
for i, (name, label, col, tok, bub, (hx, hy, hs), kind) in enumerate(ANIMALS):
    s = S[name]; a, b = s["slot"]; end = S[name + "_f"]["slot"][1]
    fa = S[name + "_f"]["slot"][0]
    side = -1 if i % 2 == 0 else 1
    add(f"tl.fromTo('#{name}',{{x:{SX - 150 + side * 1000},y:{SY - 350},scale:{SS},rotation:{side * 25}}},"
        f"{{x:{SX - 150},y:{SY - 150},rotation:0,duration:.7,ease:'back.out(1.5)'}},{a:.2f});")
    sfx.append(("fx/boing.wav", a + .05, 1.6))
    ui.append(f'<div class="clip" id="lab_{name}" data-start="{a}" data-duration="{round(fa - a, 3)}">'
              f'<div class="lab" id="labt_{name}" style="color:{col}">{label}</div><div class="bub" id="bub_{name}"><span>{bub}</span></div></div>')
    times = sound_times(s, tok)
    add(f"tl.fromTo('#labt_{name}',{{scale:0}},{{scale:1,duration:.45,ease:'back.out(2.5)'}},{kw(s, name if name != 'rabbit' else 'bunny'):.2f});")
    add(f"tl.fromTo('#bub_{name}',{{scale:0,rotation:-15}},{{scale:1,rotation:0,duration:.35,ease:'back.out(3)'}},{times[0] - .05:.2f});")
    for tt in times:
        add(action(name, kind, round(tt - .03, 3)))
        add(f"tl.fromTo('#bub_{name} span',{{scale:1}},{{scale:1.18,duration:.1,yoyo:true,repeat:1}},{tt - .03:.2f});")
    if name in real_at:
        r = real_at[name]
        add(f"tl.to('#bub_{name}',{{opacity:0,duration:.15}},{r - .1:.2f});")
        ui.append(f'<div class="clip" id="real_{name}" data-start="{r}" data-duration="{round(fa - r, 3)}"><div class="real">{SPEAKER}<span>Real {label.lower()} sound!</span></div></div>')
        add(f"tl.fromTo('#real_{name} .real',{{scale:0}},{{scale:1,duration:.3,ease:'back.out(2)'}},{r:.2f});")
        add(f"tl.fromTo('#real_{name} svg',{{scale:1}},{{scale:1.2,duration:.15,yoyo:true,repeat:9}},{r + .3:.2f});")
        sfx.append((f"real/{name}.wav", r + .05, 3))
        for tt in {"owl": (.15, 1.2), "fox": (.1, 1.1), "frog": (.05, .65, 1.25), "wolf": (.1, .9), "bird": (.1, .75, 1.35), "squirrel": (.1, .5, .9, 1.3)}[name]:
            add(action(name, kind, round(r + .05 + tt, 2)))
    fact(name)
    sfx.append(("fx/sparkle.wav", fa, 1.6))
    add(f"tl.to('#{name}',{{x:{hx - 150},y:{hy - 150},scale:{hs},duration:.6,ease:'power2.inOut'}},{end - .6:.2f});tl.set('#{name}',{{zIndex:{10 + hy // 100}}},{end - .05:.2f});")
    sfx.append(("fx/pop.wav", end - .05, 1.6))
    # ---- signs of life: breathing, blinks and ear twitches for the whole video, offset per animal
    loop(f"#{name}_br", "scaleY:1,scaleX:1,transformOrigin:'50% 97%'", "scaleY:1.025,scaleX:.992", .9 + i * .04, a)
    if name not in ("owl",):
        pass
    tt = a + 1.1
    while tt < TOTAL - 1:
        if not fa - .2 < tt < end + .1:      # facts animate the eyes themselves
            add(f"tl.fromTo('#{name}_eyes',{{scaleY:1,{EYES_O}}},{{scaleY:.08,duration:.07,yoyo:true,repeat:1}},{tt:.2f});")
            if name in EARS:
                k = int(tt * 10) % 2
                add(f"tl.fromTo('#{name}_ear{'lr'[k]}',{{rotation:0,svgOrigin:'{EARS[name][k]}'}},{{rotation:{[-13, 13][k]},duration:.09,yoyo:true,repeat:3}},{tt + .5:.2f});")
        tt += 2.6 + (i * 7 % 5) * .35
    if end + .05 < outro0:
        loop(f"#{name}_in", "y:0", "y:-7", BAR / 4, end + .05, outro0 - BAR / 4)

# ---- captions: songs on a white card, facts on a yellow "Did you know?" card
for s in sc:
    a, b = s["slot"]; isf = s["id"].endswith("_f")
    if s["id"] in real_at: b += BAR
    spans = "".join(f'<span id="w_{s["id"]}_{j}">{w.get("shown", w["w"])}</span> ' for j, w in enumerate(s["words"]))
    tag = '<div class="dyk">Did you know?</div>' if isf else ""
    ui.append(f'<div class="clip" id="ly_{s["id"]}" data-start="{a}" data-duration="{round(b - a, 3)}"><div class="lyr{" fct" if isf else ""}">{tag}{spans}</div></div>')
    add(f"tl.fromTo('#ly_{s['id']} .lyr',{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.3}},{a:.2f});")
    for j, w in enumerate(s["words"]):
        add(f"tl.set('#w_{s['id']}_{j}',{{color:'{'#D6336C' if isf else '#FF6B2C'}'}},{w['abs']});")

# ---- title
cols = ["#FF4D5E", "#FF8A3D", "#FFC93C", "#3DCB7A", "#3D8BFF", "#A66CFF"]
letters, k = "", 0
for wi, word in enumerate("Forest Friends!".split()):
    letters += '<span style="white-space:nowrap">'
    for ch in word:
        letters += f'<span class="tl" id="tl{k}" style="color:{cols[k % 6]}">{ch}</span>'; k += 1
    letters += "</span>" + ("<br>" if wi == 0 else "")
intro = S["intro"]
ui.append(f'<div class="clip" id="title" data-start="0" data-duration="{intro["slot"][1]}"><div style="position:absolute;left:0;right:0;top:600px;text-align:center;font-size:170px;line-height:1.05">{letters}</div></div>')
for i in range(k):
    add(f"tl.fromTo('#tl{i}',{{y:-600,opacity:0}},{{y:0,opacity:1,duration:.6,ease:'bounce.out'}},{.1 + i * .06:.2f});")
for b in range(1, 4):
    add(f"tl.to('.tl',{{y:-22,duration:.18,yoyo:true,repeat:1,stagger:.03}},{intro['slot'][0] + b * BAR:.2f});")
add(f"tl.to('#title',{{opacity:0,scale:.85,duration:.35}},{intro['slot'][1] - .4:.2f});")

# ---- things in the air: butterflies, falling leaves, fireflies at golden hour
air = []
for b, (y0, c, st) in enumerate([(520, "#FF8FA3", 1), (1180, "#FFC93C", 8)]):
    air.append(f'<div id="bf{b}" style="position:absolute;left:-100px;top:{y0}px"><svg width="72" height="60" viewBox="0 0 60 50"><g class="bfw">{sh(f"""<ellipse cx="18" cy="18" rx="16" ry="14" fill="{c}"/><ellipse cx="42" cy="18" rx="16" ry="14" fill="{c}"/><ellipse cx="20" cy="36" rx="11" ry="10" fill="{c}"/><ellipse cx="40" cy="36" rx="11" ry="10" fill="{c}"/>""")}</g><rect x="28" y="10" width="4" height="34" rx="2" fill="#2B2B4A"/></svg></div>')
    add(f"tl.fromTo('#bf{b}',{{x:0}},{{x:1300,duration:17,ease:'none',repeat:{int((gold1 - st) / 17)}}},{st});")
    loop(f"#bf{b}", "y:0", "y:-70", .9)
loop(".bfw", "scaleX:1,transformOrigin:'50% 50%'", "scaleX:.35", .12)
for k in range(14):
    c = ["#E9A23B", "#D9683A", "#8FC04A", "#F0C24B"][k % 4]; d = 8 + k % 5
    air.append(f'<div id="al{k}" style="position:absolute;left:{(k * 197) % 1060}px;top:-60px;width:{20 + k % 3 * 7}px;height:{13 + k % 2 * 6}px;background:{c};border-radius:70% 0 70% 0;opacity:.85"></div>')
    add(f"tl.fromTo('#al{k}',{{y:0,x:0,rotation:0}},{{y:2060,x:{-180 + k * 31 % 260},rotation:{360 + k * 40},duration:{d},ease:'none',repeat:{int((TOTAL - k * .9) / d)}}},{k * .9:.2f});")
for k in range(20):
    air.append(f'<div class="ffy" id="ff{k}" style="left:{(k * 173 + 40) % 1040}px;top:{1040 + (k * 131) % 760}px"></div>')
    st = gold0 + 8 + (k % 7) * 1.1; d = .9 + k % 4 * .25
    add(f"tl.fromTo('#ff{k}',{{opacity:0,x:0,y:0}},{{opacity:1,x:{(k * 37) % 90 - 45},y:{-30 - (k * 23) % 70},duration:{d},yoyo:true,repeat:{int((TOTAL - st) / d)},ease:'sine.inOut'}},{st:.2f});")

# ---- outro
o = S["outro"]; oa, ob = o["slot"]
camera(oa + .1, ob - oa + 2, 0, .985)
for bar in range(int((ob - oa) / (BAR / 2)) + 3):
    for i, (name, *_r) in enumerate(ANIMALS):
        add(f"tl.fromTo('#{name}_in',{{y:0}},{{y:-60,duration:.16,yoyo:true,repeat:1,ease:'power2.out'}},{oa + bar * BAR / 2 + i * .05:.2f});")
bye_t = kw(o, "bye")
ui.append(f'<div class="clip" id="bye" data-start="{bye_t - .1:.2f}" data-duration="{round(TOTAL - bye_t + .1, 2)}"><div id="byet" class="big">Bye bye!</div></div>')
add(f"tl.fromTo('#byet',{{scale:0,rotation:-10}},{{scale:1,rotation:0,duration:.6,ease:'elastic.out(1,.45)'}},{bye_t - .1:.2f});")
sfx.append(("fx/sparkle.wav", bye_t - .1, 1.6))
conf = []
for k in range(40):
    conf.append(f'<div id="lf{k}" style="position:absolute;left:{(k * 113) % 1050}px;top:-60px;width:{22 + k % 3 * 8}px;height:{14 + k % 2 * 8}px;background:{cols[k % 6]};border-radius:60% 0 60% 0"></div>')
    add(f"tl.fromTo('#lf{k}',{{y:{-(k * 61) % 500 - 500},rotation:0}},{{y:2100,rotation:{300 + k * 37},duration:{3.5 + k % 5 * .4},ease:'none',repeat:1}},{oa + (k % 9) * .15:.2f});")
ui.append(f'<div class="clip" data-start="{oa}" data-duration="{round(TOTAL - oa, 2)}">{"".join(conf)}</div>')

# ---- audio
tags = [f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}"></audio>' for s in sc]
tags.append(f'<audio id="music" src="assets/sfx/music.wav" data-start="0" data-duration="{TOTAL}"></audio>')
for k in range(2):      # real dawn birdsong, very quiet, under everything
    tags.append(f'<audio id="amb{k}" src="assets/real/forest.wav" data-start="{k * 53}" data-duration="55"></audio>')
for k, (f, tt, d) in enumerate(sfx):
    tags.append(f'<audio id="fx{k}" src="assets/{f}" data-start="{round(tt, 2)}" data-duration="{d}"></audio>')

rays = "".join(f'<polygon class="ray" points="{900 - k * 10},-60 {x},1500 {x + w},1500 {930 - k * 10},-60" fill="url(#ray)"/>' for k, (x, w) in enumerate([(-420, 170), (-60, 200), (330, 150), (640, 210), (1010, 150)]))
loop(".ray", "opacity:.08", "opacity:.34", 3.1)

scene = (defs + "@@GRADS@@" + sky
         + layer("Lfar", f'<path d="M{-M},1250 Q160,1090 480,1200 T{1080 + M},1160 V1600 H{-M} Z" fill="url(#hill1)"/>{far}<rect x="{-M}" y="1130" width="{1080 + 2 * M}" height="330" fill="url(#mist)"/>')
         + layer("Lmid", f'{mid}<rect x="{-M}" y="1200" width="{1080 + 2 * M}" height="260" fill="url(#mist)" opacity=".7"/>')
         + layer("world", ground).replace("</svg></div>", f'</svg>{"".join(an_html)}{"".join(props)}</div>')
         + f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="mix-blend-mode:screen">{rays}</svg>'
         + "".join(air) + layer("Lfg", fg, "filter:blur(7px)")
         + '<div class="full" id="warm" style="opacity:0;background:linear-gradient(rgba(255,150,70,.20),rgba(255,120,60,.12) 60%,rgba(90,40,110,.26))"></div>'
         + '<div class="full" style="background:radial-gradient(ellipse at 50% 46%,transparent 58%,rgba(10,40,40,.28))"></div>')
scene = scene.replace("@@GRADS@@", animals.gradient_defs())
NL = chr(10)
html = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#8FD3FF}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Fredoka',sans-serif;font-weight:700}}
.clip,.full,.layer{{position:absolute;inset:0}}
.layer{{transform-origin:540px 800px}}
.abs0{{position:absolute;left:0;top:0;width:300px;height:300px}}
.an{{position:absolute;left:0;top:0;width:300px;height:300px;transform-origin:50% 50%;z-index:50}}
.shd{{position:absolute;left:-30px;top:256px;transform-origin:50% 50%}}
.prop{{position:absolute;opacity:0}}
.ffy{{position:absolute;width:14px;height:14px;border-radius:50%;background:#FFF7B0;box-shadow:0 0 16px 8px rgba(255,236,120,.75);opacity:0}}
.tl{{display:inline-block;text-shadow:0 8px 0 #fff,0 14px 20px rgba(0,0,0,.2)}}
.lyr{{position:absolute;left:60px;right:60px;top:210px;padding:26px 30px;background:rgba(255,255,255,.93);border-radius:40px;text-align:center;
  font-size:60px;line-height:1.16;color:#2B4A6B;box-shadow:0 10px 0 rgba(0,0,0,.08),0 18px 34px rgba(0,30,40,.16)}}
.fct{{background:#FFE67A;padding-top:48px;color:#4A3A12}}
.dyk{{position:absolute;left:50%;top:-38px;width:420px;margin-left:-210px;background:#FF5C8A;color:#fff;border-radius:40px;font-size:46px;line-height:1;padding:15px 0 17px;box-shadow:0 7px 0 rgba(0,0,0,.12)}}
.lab{{position:absolute;left:0;right:0;top:1020px;text-align:center;font-size:118px;letter-spacing:.04em;
  text-shadow:0 8px 0 #fff,5px 0 0 #fff,-5px 0 0 #fff,0 -5px 0 #fff,0 18px 22px rgba(0,0,0,.2)}}
.bub{{position:absolute;left:690px;top:470px;width:340px;height:170px;background:#fff;border-radius:85px;display:flex;align-items:center;justify-content:center;
  box-shadow:0 10px 0 rgba(0,0,0,.08),0 18px 30px rgba(0,30,40,.16)}}
.bub:after{{content:'';position:absolute;left:50px;bottom:-34px;border:24px solid transparent;border-top:40px solid #fff;transform:rotate(18deg)}}
.bub span{{display:inline-block;font-size:76px;color:#FF6B2C}}
.real{{position:absolute;left:190px;width:700px;top:1180px;height:104px;border-radius:52px;background:#2F6FE0;color:#fff;font-size:52px;display:flex;align-items:center;justify-content:center;gap:20px;
  box-shadow:0 9px 0 #1E4FA8,0 18px 30px rgba(0,30,40,.25)}}
.big{{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:190px;color:#FF4D5E;text-shadow:0 12px 0 #FFC93C,0 18px 26px rgba(0,0,0,.2)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div class="clip" id="scene" data-start="0" data-duration="{TOTAL}">{scene}</div>
{NL.join(ui)}
{NL.join(tags)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{NL.join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>"""
(ROOT / "index.html").write_text(html)
print("wrote index.html, duration", TOTAL, "bars", bars)
for s in sc:
    print(f"{s['id']:11s} {s['slot'][0]:6.2f}-{s['slot'][1]:6.2f}", f"words end {s['words'][-1]['absend']:.2f}", "REAL at " + str(real_at[s['id']]) if s["id"] in real_at else "")
