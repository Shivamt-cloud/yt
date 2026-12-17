"""Kids Short (1080x1920): "Forest Friends", an original sing-along with 10 forest animals.
Each line of the song starts on a bar of the backing track; each animal arrives, does
its sound, then moves to its home in the forest, so the forest fills up by the end."""
import sys, pathlib, json, math, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"
sys.path.insert(0, str(TOOLS)); sys.path.insert(0, str(HERE))
import animals, audio

ROOT = HERE / "song"
BPM = 112
BAR = 240 / BPM
sc = json.load(open(ROOT / "assets/vo/timings.json"))
S = {s["id"]: s for s in sc}
# show the lyrics with their punctuation (edge-tts words come without it)
TEXT = {d["id"]: d["text"].split() for d in json.load(open(HERE / "script.json"))["song"]}
for s in sc:
    if len(TEXT[s["id"]]) == len(s["words"]):
        for w, shown in zip(s["words"], TEXT[s["id"]]):
            w["shown"] = shown

# ---- timeline: 1 bar lead-in, each line rounded up to whole bars, 2 bars to finish
t, bars = BAR, 1
for s in sc:
    n = max(4 if s["id"] in ("intro", "outro") else 2, math.ceil((s["words"][-1]["end"] + .3) / BAR))
    s["start"] = round(t + .1, 3)
    s["slot"] = (round(t, 3), round(t + n * BAR, 3))
    for w in s["words"]:
        w["abs"] = round(s["start"] + w["start"], 3); w["absend"] = round(s["start"] + w["end"], 3)
    t += n * BAR; bars += n
bars += 2
TOTAL = round(bars * BAR + 1.0, 2)
audio.make_music(ROOT / "assets/sfx", BPM, bars)
subprocess.run([sys.executable, str(TOOLS / "kids_audio.py"), str(ROOT / "assets/fx"), "4"], check=True, capture_output=True)
(ROOT / "assets/fx/music.wav").unlink(missing_ok=True)   # only the effects are used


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


# name, label, colour, sound word token, bubble text, home (x, y, scale), action
ANIMALS = [
    ("bear", "BEAR", "#A0673E", "grr", "GRR!", (700, 1400, .62), "roar"),
    ("owl", "OWL", "#9C6B4E", "hoo", "HOO!", (150, 905, .42), "owl"),
    ("frog", "FROG", "#3DAA3D", "ribbit", "RIBBIT!", (150, 1620, .45), "hop"),
    ("fox", "FOX", "#FF7A21", "yip", "YIP!", (560, 1595, .55), "tail"),
    ("rabbit", "BUNNY", "#FF7A9A", "hop", "HOP!", (345, 1600, .5), "hop"),
    ("deer", "DEER", "#B8763F", "leap", "LEAP!", (440, 1385, .62), "leap"),
    ("squirrel", "SQUIRREL", "#C0703A", "munch", "MUNCH!", (955, 1110, .42), "munch"),
    ("wolf", "WOLF", "#6F7C94", "howl", "HOWL!", (175, 1400, .6), "howl"),
    ("bird", "BIRD", "#3584E0", "tweet", "TWEET!", (885, 740, .34), "flap"),
    ("hedgehog", "HEDGEHOG", "#6D4C41", "sniff", "SNIFF!", (790, 1615, .45), "sniff"),
]
STAGE = (540, 760, 1.55)   # centre x, centre y, scale while singing

body, js, sfx = [], [], []
add = js.append

# ---- forest scene (whole video)
def pine(x, y, h, c):
    return f'<polygon points="{x},{y - h} {x - h * .42:.0f},{y} {x + h * .42:.0f},{y}" fill="{c}"/>'

def round_tree(tid, x, y, r, c, trunk="#7A4E2D"):
    return (f'<g id="{tid}"><rect x="{x - r * .14:.0f}" y="{y - r * .2:.0f}" width="{r * .28:.0f}" height="{r * 1.4:.0f}" rx="8" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{y - r * .55:.0f}" r="{r}" fill="{c}"/><circle cx="{x - r * .6:.0f}" cy="{y - r * .2:.0f}" r="{r * .7:.0f}" fill="{c}"/>'
            f'<circle cx="{x + r * .6:.0f}" cy="{y - r * .25:.0f}" r="{r * .72:.0f}" fill="{c}"/></g>')

back_pines = "".join(pine(x, 1330 + (x * 37) % 60, 300 + (x * 53) % 160, "#2E8B57") for x in range(-40, 1140, 95))
mid_pines = "".join(pine(x, 1380 + (x * 29) % 40, 240 + (x * 41) % 120, "#3BA866") for x in range(10, 1100, 140))
flowers = "".join(f'<g class="flw" id="flw{i}" transform="translate({x},{y})"><circle r="11" fill="{c}"/><circle r="5" fill="#FFE066"/></g>'
                  for i, (x, y, c) in enumerate([(60, 1500, "#FF8FA3"), (300, 1680, "#fff"), (470, 1520, "#FFC93C"), (640, 1700, "#FF8FA3"),
                                                 (900, 1500, "#A66CFF"), (1010, 1690, "#fff"), (240, 1820, "#FFC93C"), (760, 1830, "#A66CFF")]))
mushrooms = "".join(f'<g transform="translate({x},{y})"><rect x="-7" y="-4" width="14" height="22" rx="5" fill="#FFF3E0"/><path d="M-24,0 A24,20 0 0 1 24,0 Z" fill="#E63946"/>'
                    f'<circle cx="-9" cy="-9" r="4" fill="#fff"/><circle cx="8" cy="-12" r="3" fill="#fff"/></g>' for x, y in [(470, 1700), (985, 1560), (40, 1760)])
body.append(f"""<div class="clip" data-start="0" data-duration="{TOTAL}">
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
 <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3FF"/><stop offset=".55" stop-color="#CDEFFF"/><stop offset="1" stop-color="#EAF9E0"/></linearGradient></defs>
 <rect width="1080" height="1920" fill="url(#sky)"/>
 <g id="sun"><g id="rays">{''.join(f'<rect x="887" y="20" width="12" height="40" rx="6" fill="#FFD23F" transform="rotate({a} 893 150)"/>' for a in range(0, 360, 30))}</g>
  <circle cx="893" cy="150" r="78" fill="#FFD23F"/><ellipse cx="868" cy="142" rx="8" ry="11" fill="#5A3E00"/><ellipse cx="918" cy="142" rx="8" ry="11" fill="#5A3E00"/>
  <path d="M872,172 Q893,192 914,172" stroke="#5A3E00" stroke-width="6" fill="none" stroke-linecap="round"/></g>
 <ellipse cx="300" cy="1320" rx="700" ry="200" fill="#9ED98B"/><ellipse cx="900" cy="1340" rx="600" ry="190" fill="#8FD17A"/>
 <g id="backpines">{back_pines}</g><g id="midpines">{mid_pines}</g>
 <rect x="0" y="1360" width="1080" height="560" fill="#7ED36B"/>
 <ellipse cx="540" cy="1360" rx="760" ry="70" fill="#7ED36B"/>
 <path d="M470,1920 C520,1760 600,1640 560,1420 L620,1420 C680,1640 640,1760 700,1920 Z" fill="#E8D3A2" opacity=".75"/>
 <ellipse cx="150" cy="1690" rx="140" ry="42" fill="#6EC6FF"/><ellipse cx="120" cy="1680" rx="60" ry="10" fill="#fff" opacity=".5"/>
 {round_tree('treeL', 95, 1100, 190, "#2F9E5B")}{round_tree('treeR', 985, 960, 175, "#36A862")}
 <rect x="120" y="925" width="150" height="16" rx="8" fill="#7A4E2D"/><rect x="830" y="760" width="140" height="16" rx="8" fill="#7A4E2D"/>
 {mushrooms}{flowers}
</svg></div>""")
add(f"tl.fromTo('#rays',{{rotation:0,svgOrigin:'893 150'}},{{rotation:120,duration:{TOTAL},ease:'none'}},0);")
for tid, o in (("treeL", "95 1300"), ("treeR", "985 1160")):
    add(f"tl.fromTo('#{tid}',{{rotation:-1.5,svgOrigin:'{o}'}},{{rotation:1.5,duration:2.2,yoyo:true,repeat:{int(TOTAL / 2.2)},ease:'sine.inOut'}},0);")
add(f"tl.fromTo('.flw',{{scale:1}},{{scale:1.2,duration:{BAR / 4:.3f},yoyo:true,repeat:{int(TOTAL / (BAR / 4))},ease:'sine.inOut',stagger:{{each:.1}}}},0);")

# butterflies drifting across
for b, (y0, col, st) in enumerate([(520, "#FF8FA3", 2), (1240, "#FFC93C", 9)]):
    body.append(f'<div class="clip" data-start="0" data-duration="{TOTAL}"><div id="bf{b}" style="position:absolute;left:-80px;top:{y0}px;width:60px;height:50px">'
                f'<svg width="60" height="50" viewBox="0 0 60 50"><g class="bfw"><ellipse cx="18" cy="18" rx="16" ry="14" fill="{col}"/><ellipse cx="42" cy="18" rx="16" ry="14" fill="{col}"/>'
                f'<ellipse cx="20" cy="36" rx="11" ry="10" fill="{col}"/><ellipse cx="40" cy="36" rx="11" ry="10" fill="{col}"/></g><rect x="28" y="10" width="4" height="34" rx="2" fill="#2B2B4A"/></svg></div></div>')
    add(f"tl.fromTo('#bf{b}',{{x:0}},{{x:1260,duration:16,ease:'none',repeat:{int(TOTAL / 16)}}},{st});")
    add(f"tl.fromTo('#bf{b}',{{y:0}},{{y:-60,duration:.9,yoyo:true,repeat:{int(TOTAL / .9)},ease:'sine.inOut'}},0);")
add(f"tl.fromTo('.bfw',{{scaleX:1,transformOrigin:'50% 50%'}},{{scaleX:.35,duration:.12,yoyo:true,repeat:{int(TOTAL / .12)}}},0);")

# ---- title during lead-in and intro
title = "Forest Friends!"
cols = ["#FF4D5E", "#FF8A3D", "#FFC93C", "#3DCB7A", "#3D8BFF", "#A66CFF"]
letters, k = "", 0
for wi, word in enumerate(title.split()):
    letters += '<span style="white-space:nowrap">'
    for ch in word:
        letters += f'<span class="tl" id="tl{k}" style="color:{cols[k % 6]}">{ch}</span>'; k += 1
    letters += "</span>" + ("<br>" if wi == 0 else "")
intro = S["intro"]
body.append(f'<div class="clip" id="title" data-start="0" data-duration="{intro["slot"][1]}"><div style="position:absolute;left:0;right:0;top:600px;text-align:center;font-size:170px;line-height:1.05">{letters}</div></div>')
for i in range(k):
    add(f"tl.fromTo('#tl{i}',{{y:-600,opacity:0}},{{y:0,opacity:1,duration:.6,ease:'bounce.out'}},{.15 + i * .07:.2f});")
for b in range(1, 5):
    add(f"tl.to('.tl',{{y:-22,duration:.18,yoyo:true,repeat:1,stagger:.03}},{intro['slot'][0] + b * BAR:.2f});")
add(f"tl.to('#title',{{opacity:0,scale:.85,duration:.35}},{intro['slot'][1] - .4:.2f});")

# ---- lyric panel with karaoke highlight
for s in sc:
    a, b = s["slot"]
    spans = "".join(f'<span id="w_{s["id"]}_{j}">{w.get("shown", w["w"])}</span> ' for j, w in enumerate(s["words"]))
    body.append(f'<div class="clip" id="ly_{s["id"]}" data-start="{a}" data-duration="{round(b - a, 3)}"><div class="lyr">{spans}</div></div>')
    add(f"tl.fromTo('#ly_{s['id']} .lyr',{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.3}},{a:.2f});")
    for j, w in enumerate(s["words"]):
        add(f"tl.set('#w_{s['id']}_{j}',{{color:'#FF6B2C'}},{w['abs']});")

# ---- animals: arrive, sing, go home
def action(name, kind, tt):
    a = f"#{name}_in"
    return {
        "roar": f"tl.fromTo('{a}',{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{tt});",
        "owl": f"tl.fromTo('{a}',{{rotation:0}},{{rotation:12,duration:.15,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{tt});"
               f"tl.fromTo('#owl_eyes',{{scaleY:1}},{{scaleY:.1,duration:.07,yoyo:true,repeat:1,transformOrigin:'50% 50%'}},{tt});",
        "hop": f"tl.fromTo('{a}',{{y:0}},{{y:-110,duration:.17,yoyo:true,repeat:1,ease:'power2.out'}},{tt});",
        "tail": f"tl.fromTo('#fox_tail',{{rotation:0}},{{rotation:-22,duration:.13,yoyo:true,repeat:1,svgOrigin:'200 260'}},{tt});"
                f"tl.fromTo('{a}',{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:1}},{tt});",
        "leap": f"tl.fromTo('{a}',{{y:0,rotation:0}},{{y:-130,rotation:-8,duration:.2,yoyo:true,repeat:1,ease:'power2.out',transformOrigin:'50% 100%'}},{tt});",
        "munch": f"tl.fromTo('{a}',{{scaleY:1,scaleX:1}},{{scaleY:.9,scaleX:1.06,duration:.12,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{tt});",
        "howl": f"tl.fromTo('{a}',{{rotation:0}},{{rotation:-12,duration:.3,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{tt});",
        "flap": f"tl.fromTo('#bird_wingl',{{rotation:0}},{{rotation:-35,duration:.08,yoyo:true,repeat:3,svgOrigin:'95 165'}},{tt});"
                f"tl.fromTo('#bird_wingr',{{rotation:0}},{{rotation:35,duration:.08,yoyo:true,repeat:3,svgOrigin:'205 165'}},{tt});"
                f"tl.fromTo('{a}',{{y:0}},{{y:-60,duration:.16,yoyo:true,repeat:1}},{tt});",
        "sniff": f"tl.fromTo('#hedgehog_nose',{{scale:1}},{{scale:1.5,duration:.1,yoyo:true,repeat:1,svgOrigin:'150 236'}},{tt});"
                 f"tl.fromTo('{a}',{{scaleX:1}},{{scaleX:1.06,duration:.1,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{tt});",
    }[kind]

sx, sy, ss = STAGE
for i, (name, label, col, tok, bub, (hx, hy, hs), kind) in enumerate(ANIMALS):
    s = S[name]; a, b = s["slot"]
    body.append(f'<div class="clip" data-start="{a}" data-duration="{round(TOTAL - a, 3)}"><div class="an" id="{name}">'
                f'<div id="{name}_in">{animals.svg(name)}</div></div></div>')
    side = -1 if i % 2 == 0 else 1
    add(f"tl.fromTo('#{name}',{{x:{sx - 150 + side * 900},y:{sy - 150 - 200},scale:{ss},rotation:{side * 25}}},"
        f"{{x:{sx - 150},y:{sy - 150},rotation:0,duration:.7,ease:'back.out(1.6)'}},{a:.2f});")
    sfx.append(("fx/boing.wav", a + .05))
    # label and sound bubble
    body.append(f'<div class="clip" id="lab_{name}" data-start="{a}" data-duration="{round(b - a, 3)}">'
                f'<div class="lab" id="labt_{name}" style="color:{col}">{label}</div>'
                f'<div class="bub" id="bub_{name}"><span>{bub}</span></div></div>')
    times = sound_times(s, tok) or [a + 1.5]
    add(f"tl.fromTo('#labt_{name}',{{scale:0}},{{scale:1,duration:.45,ease:'back.out(2.5)'}},{kw(s, name if name != 'rabbit' else 'bunny') if name != 'rabbit' else kw(s, 'bunny'):.2f});")
    add(f"tl.fromTo('#bub_{name}',{{scale:0,rotation:-15}},{{scale:1,rotation:0,duration:.35,ease:'back.out(3)'}},{times[0] - .05:.2f});")
    for tt in times:
        add(action(name, kind, round(tt - .03, 3)))
        add(f"tl.fromTo('#bub_{name} span',{{scale:1}},{{scale:1.18,duration:.1,yoyo:true,repeat:1}},{tt - .03:.2f});")
        if name == "bird":
            sfx.append(("sfx/chirp.wav", tt))
    add(f"tl.to('#lab_{name}',{{opacity:0,duration:.25}},{b - .45:.2f});")
    # go home
    add(f"tl.to('#{name}',{{x:{hx - 150},y:{hy - 150},scale:{hs},duration:.6,ease:'power2.inOut'}},{b - .6:.2f});")
    sfx.append(("fx/pop.wav", b - .05))
    # gentle idle bounce once home
    add(f"tl.fromTo('#{name}_in',{{y:0}},{{y:-8,duration:{BAR / 2:.3f},yoyo:true,repeat:{max(1, int((S['outro']['slot'][0] - b) / (BAR / 2)))},ease:'sine.inOut'}},{b + .05:.2f});")

# ---- outro: wave of hops on every bar, "Bye bye!" and leaf confetti
o = S["outro"]
oa, ob = o["slot"]
for bar in range(int((ob - oa) / BAR) + 2):
    t0 = oa + bar * BAR
    for i, (name, *_r) in enumerate(ANIMALS):
        add(f"tl.fromTo('#{name}_in',{{y:0}},{{y:-45,duration:.16,yoyo:true,repeat:1,ease:'power2.out'}},{t0 + i * .05:.2f});")
bye_t = kw(o, "bye")
body.append(f'<div class="clip" id="bye" data-start="{bye_t - .1:.2f}" data-duration="{round(TOTAL - bye_t + .1, 2)}"><div id="byet" class="big">Bye bye!</div></div>')
add(f"tl.fromTo('#byet',{{scale:0,rotation:-10}},{{scale:1,rotation:0,duration:.6,ease:'elastic.out(1,.45)'}},{bye_t - .1:.2f});")
sfx.append(("fx/sparkle.wav", bye_t - .1))
leaves = []
for k in range(36):
    col = ["#3DCB7A", "#FFC93C", "#FF8A3D", "#FF4D5E", "#A66CFF", "#3D8BFF"][k % 6]
    leaves.append(f'<div id="lf{k}" style="position:absolute;left:{(k * 113) % 1050}px;top:-60px;width:{22 + k % 3 * 8}px;height:{14 + k % 2 * 8}px;background:{col};border-radius:60% 0 60% 0"></div>')
    add(f"tl.fromTo('#lf{k}',{{y:{-(k * 61) % 500},rotation:0}},{{y:2100,rotation:{300 + k * 37},duration:{3.5 + k % 5 * .4},ease:'none'}},{oa + (k % 9) * .15:.2f});")
body.append(f'<div class="clip" data-start="{oa}" data-duration="{round(TOTAL - oa, 2)}">{"".join(leaves)}</div>')

# a few ambient bird chirps
for tt in (BAR * .5, intro["slot"][0] + BAR * 2.5, S["squirrel"]["slot"][1] - BAR * .5):
    sfx.append(("sfx/chirp.wav", tt))

# ---- audio tags
for s in sc:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}"></audio>')
body.append(f'<audio id="music" src="assets/sfx/music.wav" data-start="0" data-duration="{TOTAL}"></audio>')
for k, (f, tt) in enumerate(sfx):
    body.append(f'<audio id="fx{k}" src="assets/{f}" data-start="{round(tt, 2)}" data-duration="1.6"></audio>')

html = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#8FD3FF}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Fredoka',sans-serif;font-weight:700}}
.clip{{position:absolute;inset:0}}
.tl{{display:inline-block;text-shadow:0 8px 0 #fff,0 14px 20px rgba(0,0,0,.15)}}
.lyr{{position:absolute;left:60px;right:60px;top:250px;padding:26px 30px;background:rgba(255,255,255,.88);border-radius:40px;text-align:center;
  font-size:62px;line-height:1.18;color:#2B4A6B;box-shadow:0 10px 0 rgba(0,0,0,.06)}}
.an{{position:absolute;left:0;top:0;width:300px;height:300px;transform-origin:50% 50%}}
.lab{{position:absolute;left:0;right:0;top:1010px;text-align:center;font-size:118px;letter-spacing:.04em;text-shadow:0 8px 0 #fff}}
.bub{{position:absolute;left:690px;top:470px;width:330px;height:170px;background:#fff;border-radius:85px;display:flex;align-items:center;justify-content:center;
  box-shadow:0 10px 0 rgba(0,0,0,.08)}}
.bub:after{{content:'';position:absolute;left:50px;bottom:-34px;border:24px solid transparent;border-top:40px solid #fff;transform:rotate(18deg)}}
.bub span{{display:inline-block;font-size:76px;color:#FF6B2C}}
.big{{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:190px;color:#FF4D5E;text-shadow:0 12px 0 #FFC93C,0 18px 26px rgba(0,0,0,.15)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(body)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>"""
(ROOT / "index.html").write_text(html)
print("wrote", ROOT / "index.html", "duration", TOTAL, "bars", bars)
for s in sc:
    print(f"{s['id']:9s} slot {s['slot'][0]:6.2f}-{s['slot'][1]:6.2f}")
