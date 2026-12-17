"""Sample kids Short (1080x1920): 'Let's Count Balloons!'"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import json, pathlib, re, subprocess, sys

ROOT = HERE
GAP = 0.7
sc = json.load(open(ROOT / "assets/vo/timings.json"))
t = 0.6
for s in sc:
    s["start"] = round(t, 2)
    for w in s["words"]:
        w["abs"] = round(t + w["start"], 2)
    t += s["duration"] + GAP
S = {s["id"]: s for s in sc}
FINALE = S["bye"]["start"]
TOTAL = round(S["bye"]["start"] + S["bye"]["duration"] + 3.0, 2)


def kw(s, tok, n=1):
    k = 0
    for w in s["words"]:
        if tok.lower() in re.sub(r"[^\w]", "", w["w"].lower()):
            k += 1
            if k == n:
                return w["abs"]
    raise KeyError(tok)


BALLOONS = [("RED", "#FF4D5E", 150, 840), ("YELLOW", "#FFC93C", 345, 760), ("GREEN", "#3DCB7A", 540, 840),
            ("BLUE", "#3D8BFF", 735, 760), ("PURPLE", "#A66CFF", 930, 840)]
NUMS = ["1", "2", "3", "4", "5"]


def balloon(i, color):
    return f"""<svg width="190" height="420" viewBox="0 0 190 420" style="overflow:visible">
 <path d="M95,250 C80,290 110,320 92,360 C80,385 100,400 95,420" stroke="#ffffff" stroke-width="4" fill="none" opacity=".9"/>
 <polygon points="85,250 105,250 95,236" fill="{color}"/>
 <ellipse cx="95" cy="125" rx="88" ry="112" fill="{color}"/>
 <ellipse cx="62" cy="78" rx="18" ry="30" fill="#ffffff" opacity=".45" transform="rotate(-25 62 78)"/>
 <g id="eyes{i}"><ellipse cx="68" cy="120" rx="10" ry="14" fill="#2B2B4A"/><ellipse cx="122" cy="120" rx="10" ry="14" fill="#2B2B4A"/>
 <circle cx="71" cy="115" r="4" fill="#fff"/><circle cx="125" cy="115" r="4" fill="#fff"/></g>
 <circle cx="52" cy="150" r="11" fill="#FF8FA3" opacity=".7"/><circle cx="138" cy="150" r="11" fill="#FF8FA3" opacity=".7"/>
 <path d="M72,155 Q95,180 118,155" stroke="#2B2B4A" stroke-width="7" fill="none" stroke-linecap="round"/>
</svg>"""


def cloud(cid, x, y, s):
    return (f'<div id="{cid}" style="position:absolute;left:{x}px;top:{y}px;width:{260*s}px;height:{110*s}px">'
            f'<div style="position:absolute;left:0;bottom:0;width:100%;height:55%;background:#fff;border-radius:999px"></div>'
            f'<div style="position:absolute;left:18%;bottom:20%;width:42%;height:80%;background:#fff;border-radius:50%"></div>'
            f'<div style="position:absolute;left:45%;bottom:15%;width:38%;height:95%;background:#fff;border-radius:50%"></div></div>')


title = "Let's Count Balloons!"
tcolors = ["#FF4D5E", "#FF8A3D", "#FFC93C", "#3DCB7A", "#3D8BFF", "#A66CFF"]
letters, i = "", 0
for wi, word in enumerate(["Let's", "Count", "Balloons!"]):
    letters += '<span style="white-space:nowrap;margin:0 .15em">'
    for ch in word:
        letters += f'<span class="tl" id="tl{i}" style="color:{tcolors[i % 6]}">{ch}</span>'; i += 1
    letters += '</span>' + ("<br>" if wi == 1 else "")
title = "LetsCountBalloons!"

body, js = [], []
add = js.append

# Sky scene (whole video)
body.append(f"""
<div class="clip" data-start="0" data-duration="{TOTAL}">
 <div id="sun" style="position:absolute;left:770px;top:150px;width:240px;height:240px">
  <svg width="240" height="240" viewBox="0 0 240 240" style="overflow:visible">
   <g id="rays">{''.join(f'<rect x="114" y="-30" width="12" height="50" rx="6" fill="#FFD23F" transform="rotate({a} 120 120)"/>' for a in range(0, 360, 30))}</g>
   <circle cx="120" cy="120" r="95" fill="#FFD23F"/>
   <g id="sunEyes"><ellipse cx="88" cy="110" rx="9" ry="12" fill="#5A3E00"/><ellipse cx="152" cy="110" rx="9" ry="12" fill="#5A3E00"/></g>
   <circle cx="70" cy="140" r="12" fill="#FF9F43" opacity=".6"/><circle cx="170" cy="140" r="12" fill="#FF9F43" opacity=".6"/>
   <path d="M90,145 Q120,172 150,145" stroke="#5A3E00" stroke-width="7" fill="none" stroke-linecap="round"/></svg></div>
 {cloud('cl1', 60, 230, 1.0)}{cloud('cl2', 520, 470, .7)}{cloud('cl3', 120, 560, .55)}
 <div style="position:absolute;left:-200px;top:1520px;width:900px;height:600px;background:#6BD66B;border-radius:50%"></div>
 <div style="position:absolute;left:400px;top:1580px;width:1000px;height:600px;background:#54C454;border-radius:50%"></div>
 {''.join(f'<div class="fl" id="fl{i}" style="left:{x}px;top:{y}px"><i style="background:{c}"></i></div>' for i, (x, y, c) in enumerate([(120,1640,'#FF8FA3'),(300,1700,'#FFC93C'),(520,1660,'#fff'),(760,1720,'#FF8FA3'),(930,1650,'#A66CFF')]))}
</div>""")
add(f"tl.fromTo('#rays',{{rotation:0,svgOrigin:'120 120'}},{{rotation:360,duration:{TOTAL},ease:'none'}},0);")
add(f"tl.fromTo('#sun',{{y:0}},{{y:-14,duration:1.2,yoyo:true,repeat:{int(TOTAL/1.2)},ease:'sine.inOut'}},0);")
for k in range(int(TOTAL // 4)):
    add(f"tl.to('#sunEyes',{{scaleY:.1,svgOrigin:'120 110',duration:.08,yoyo:true,repeat:1}},{2.5 + k * 4});")
for cid, d in (("cl1", 160), ("cl2", -120), ("cl3", 200)):
    add(f"tl.fromTo('#{cid}',{{x:0}},{{x:{d},duration:{TOTAL},ease:'none'}},0);")
for i in range(5):
    add(f"tl.fromTo('#fl{i}',{{rotation:-8}},{{rotation:8,duration:.9,yoyo:true,repeat:{int(TOTAL/.9)},ease:'sine.inOut'}},{i*.2});")

# Title (intro)
intro = S["intro"]
body.append(f'<div class="clip" id="title" data-start="0" data-duration="{S["b1"]["start"]}"><div style="position:absolute;left:40px;right:40px;top:760px;text-align:center;font-size:150px;line-height:1.1">{letters}</div></div>')
for i in range(len(title)):
    add(f"tl.fromTo('#tl{i}',{{y:-500,opacity:0}},{{y:0,opacity:1,duration:.6,ease:'bounce.out'}},{0.2 + i * .06:.2f});")
add(f"tl.to('.tl',{{y:-24,duration:.25,yoyo:true,repeat:1,stagger:.05}},{kw(intro,'ready'):.2f});")
add(f"tl.to('#title',{{opacity:0,scale:.8,duration:.35}},{S['b1']['start'] - .4:.2f});")

# Balloons, one per scene
pops = []
for i, (name, color, x, y) in enumerate(BALLOONS):
    s = S[f"b{i+1}"]
    body.append(f'<div class="clip" id="bw{i}" data-start="{s["start"]}" data-duration="{round(TOTAL - s["start"], 2)}" style="inset:auto;left:{x - 95}px;top:{y}px;width:190px;height:420px"><div id="bb{i}">{balloon(i, color)}</div></div>')
    add(f"tl.fromTo('#bw{i}',{{y:1300}},{{y:0,duration:1.1,ease:'back.out(1.3)'}},{s['start']:.2f});")
    add(f"tl.fromTo('#bb{i}',{{rotation:-5,transformOrigin:'50% 100%'}},{{rotation:5,y:-18,duration:1.3,yoyo:true,repeat:{int((FINALE - s['start'])/1.3)},ease:'sine.inOut'}},{s['start'] + 1.1:.2f});")
    pops.append(("boing.wav", s["start"] + .05))
    # Big number + colour word
    body.append(f"""<div class="clip" id="n{i}" data-start="{s['start']}" data-duration="{s['duration'] + GAP}">
 <div id="nn{i}" class="big" style="position:absolute;left:0;right:0;top:330px;text-align:center;font-size:330px;color:{color}">{NUMS[i]}</div>
 <div id="nw{i}" class="word" style="position:absolute;left:0;right:0;top:640px;text-align:center;font-size:110px;color:{color}">{name}</div></div>""")
    add(f"tl.fromTo('#nn{i}',{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.6,ease:'elastic.out(1,.5)'}},{kw(s, ['one','two','three','four','five'][i]) - .1:.2f});")
    add(f"tl.fromTo('#nw{i}',{{scale:0}},{{scale:1,duration:.45,ease:'back.out(2.5)'}},{kw(s, name.lower()):.2f});")
    add(f"tl.to('#n{i}',{{opacity:0,y:-40,duration:.3}},{s['start'] + s['duration'] + GAP - .3:.2f});")

# Count them all: small numbers above each balloon + pulse
c = S["count"]
for i, (name, color, x, y) in enumerate(BALLOONS):
    tt = kw(c, ["one", "two", "three", "four", "five"][i])
    body.append(f'<div class="clip" id="cn{i}" data-start="{c["start"]}" data-duration="{round(FINALE - c["start"], 2)}" style="inset:auto;left:{x - 60}px;top:{y - 150}px;width:120px;height:120px">'
                f'<div id="cnn{i}" class="big" style="width:120px;height:120px;border-radius:50%;background:#fff;color:{color};font-size:90px;text-align:center;line-height:126px;box-shadow:0 8px 0 rgba(0,0,0,.08)">{NUMS[i]}</div></div>')
    add(f"tl.fromTo('#cnn{i}',{{scale:0}},{{scale:1,duration:.4,ease:'back.out(3)'}},{tt - .05:.2f});")
    add(f"tl.fromTo('#bb{i} svg',{{scale:1,transformOrigin:'50% 30%'}},{{scale:1.15,duration:.18,yoyo:true,repeat:1}},{tt - .05:.2f});")
    pops.append(("pop.wav", tt - .02))
body.append(f'<div class="clip" id="lc" data-start="{c["start"]}" data-duration="{c["duration"] + GAP}"><div class="word" style="position:absolute;left:0;right:0;top:400px;text-align:center;font-size:96px;color:#FF4D5E">Count with me!</div></div>')
add(f"tl.fromTo('#lc',{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:'back.out(2)'}},{c['start']:.2f});")

# Finale: YAY + balloons fly away + confetti
b = S["bye"]
body.append(f'<div class="clip" id="yay" data-start="{b["start"]}" data-duration="{round(TOTAL - b["start"], 2)}"><div id="yayt" class="big" style="position:absolute;left:0;right:0;top:330px;text-align:center;font-size:250px;color:#FF4D5E;text-shadow:0 12px 0 #FFC93C">YAY!</div>'
            f'<div id="byet" class="word" style="position:absolute;left:0;right:0;top:640px;text-align:center;font-size:100px;color:#3D8BFF">Bye bye!</div></div>')
add(f"tl.fromTo('#yayt',{{scale:0,rotation:-15}},{{scale:1,rotation:0,duration:.7,ease:'elastic.out(1,.4)'}},{b['start']:.2f});")
add(f"tl.fromTo('#byet',{{scale:0}},{{scale:1,duration:.5,ease:'back.out(2.5)'}},{kw(b,'bye'):.2f});")
pops.append(("sparkle.wav", b["start"]))
for i in range(5):
    add(f"tl.to('#cn{i}',{{opacity:0,duration:.3}},{kw(b,'bye') - .3:.2f});")
    add(f"tl.to('#bw{i}',{{y:-1500,x:{(-60, 40, -20, 60, -40)[i]},duration:3,ease:'power1.in'}},{kw(b,'bye') + i * .18:.2f});")
conf = []
for k in range(40):
    col = tcolors[k % 6]
    x = (k * 97) % 1060
    conf.append(f'<div id="cf{k}" style="position:absolute;left:{x}px;top:-60px;width:{18 + k % 3 * 8}px;height:{12 + k % 2 * 10}px;background:{col};border-radius:{50 if k % 3 == 0 else 4}%"></div>')
    add(f"tl.fromTo('#cf{k}',{{y:{-(k * 53) % 500},rotation:0}},{{y:2100,rotation:{360 + k * 40},duration:{3 + k % 5 * .4},ease:'none'}},{b['start'] + (k % 8) * .12:.2f});")
body.append(f'<div class="clip" data-start="{b["start"]}" data-duration="{round(TOTAL - b["start"], 2)}">{"".join(conf)}</div>')

# Audio: voice, music, effects
for s in sc:
    body.append(f'<audio id="vo_{s['id']}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}"></audio>')
body.append(f'<audio id="music" src="assets/sfx/music.wav" data-start="0" data-duration="{TOTAL}"></audio>')
for k, (f, tt) in enumerate(pops):
    body.append(f'<audio id="sfx{k}" src="assets/sfx/{f}" data-start="{round(tt, 2)}" data-duration="1.6"></audio>')

html = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#8FD8FF}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Fredoka',sans-serif;font-weight:700;background:linear-gradient(#7CCBFF 0%,#BDE6FF 55%,#E9F8FF 100%)}}
.clip{{position:absolute;inset:0}}
.tl{{display:inline-block;text-shadow:0 8px 0 rgba(0,0,0,.12)}}
.big{{font-weight:700;text-shadow:0 12px 0 rgba(255,255,255,.9),0 16px 24px rgba(0,0,0,.12)}}
.word{{font-weight:700;letter-spacing:.04em;text-shadow:0 8px 0 rgba(255,255,255,.9)}}
.fl{{position:absolute;width:40px;height:40px}}
.fl i{{position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 10px rgba(255,255,255,.6)}}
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
print("wrote", ROOT / "index.html", "duration", TOTAL)
for s in sc:
    print(f"{s['id']:6s} {s['start']:6.2f}")
