"""City Short (1080x1920): Austin homes got $41K cheaper, but the payment went up.
Texas map -> sunset skyline on the lake -> seesaw (price down, rate up) -> the payment built as a tower."""
import sys, pathlib, subprocess, math
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"
sys.path.insert(0, str(TOOLS))
from common import load, kw, captions, page, GAP
import house

ROOT = HERE / "short"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}
a, b, c, d, e, f = (S[f"s{i}"] for i in range(1, 7))
subprocess.run([sys.executable, str(TOOLS / "sfx.py"), str(ROOT / "assets/sfx"), str(TOTAL)], check=True)

# ---- the numbers (sources in exports/UPLOAD-KIT.md)
pi = lambda loan, r: loan * (r / 1200) / (1 - (1 + r / 1200) ** -360)
NOW = 523_800; OLD = round(NOW / (1 - .073), -3)
P_OLD, P_NOW = pi(OLD * .8, 6.21), pi(NOW * .8, 7.15)
TAX = (.9184 * (NOW - 140_000) + (.579948 + .386210 + .132863) * NOW * .8 + .103643 * NOW) / 100 / 12   # homestead exemptions applied
INS = 3500 / 12
REAL = round(P_NOW) + round(TAX) + round(INS)
print(f"old {OLD:,.0f} -> {P_OLD:,.0f}/mo | now {NOW:,} -> {P_NOW:,.0f}/mo | tax {TAX:.0f} ins {INS:.0f} real {REAL:,}")
usd = lambda v: f"${v:,.0f}"

CSS = """
#root{background:#0A1F44}
.c{position:absolute;left:50px;right:50px;text-align:center}
.full{position:absolute;inset:0}
.sh{text-shadow:0 5px 22px rgba(5,10,35,.75)}
.win{fill:#FFD98A}
.pill{display:inline-block;border-radius:60px;padding:14px 38px;font-family:Montserrat;font-weight:800;font-size:46px;background:#fff;color:#0A1F44;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.blk{position:absolute;left:110px;width:430px;border-radius:10px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.4)}
.lbl{position:absolute;left:585px;width:450px;font-family:Montserrat;font-weight:800;font-size:42px;line-height:1.1;text-shadow:0 4px 16px rgba(5,10,35,.9)}
.lbl b{display:block;font-weight:900;font-size:80px;line-height:1.05}
.chip{position:absolute;width:440px;height:150px;border-radius:34px;display:flex;align-items:center;justify-content:center;gap:18px;font-family:Montserrat;font-weight:900;font-size:54px;background:#fff;color:#0A1F44;box-shadow:0 14px 34px rgba(0,0,0,.4)}
.cap{text-shadow:0 4px 16px rgba(5,10,35,.95),0 0 4px rgba(5,10,35,.9);color:rgba(255,255,255,.8)!important}
"""
body, js, sfx = [], [], []
add = js.append


def scene(sid, inner, end=None):
    s = S[sid]; stop = end or s["start"] + s["duration"] + GAP
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(stop - s["start"], 3)}">{inner}</div>')
    if sid != "s6":
        add(f"tl.to('#sc_{sid}',{{opacity:0,duration:.22}},{stop - .22:.3f});")


def slam(sel, t):
    add(f"tl.fromTo('{sel}',{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{t:.2f});")
    sfx.append(("thud", t + .26))


# ================= the city: sky, sun, three skyline layers, bridge, lake
WATER = 1395
def tower(x, w, h, col, style, seed):
    y = WATER - h
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .72:.0f}" y="{y}" width="{w * .28:.0f}" height="{h}" fill="#000" opacity=".16"/>'
    if style == "crown": out += f'<polygon points="{x},{y} {x + w * .25:.0f},{y - 62} {x + w * .5:.0f},{y - 22} {x + w * .75:.0f},{y - 62} {x + w},{y}" fill="{col}"/>'
    if style == "spire": out += f'<polygon points="{x},{y} {x + w / 2:.0f},{y - 80} {x + w},{y}" fill="{col}"/><rect x="{x + w / 2 - 3:.0f}" y="{y - 150}" width="6" height="80" fill="{col}"/>'
    if style == "slant": out += f'<polygon points="{x},{y} {x + w},{y - 70} {x + w},{y}" fill="{col}"/>'
    if style == "step": out += f'<rect x="{x + w * .2:.0f}" y="{y - 46}" width="{w * .6:.0f}" height="48" fill="{col}"/><rect x="{x + w * .38:.0f}" y="{y - 84}" width="{w * .24:.0f}" height="40" fill="{col}"/>'
    n = 0
    for wy in range(y + 20, WATER - 26, 27):
        for wx in range(x + 13, x + w - 16, 22):
            n += 1; r = (n * 7919 + seed * 104729) % 100
            if r < 52: out += f'<rect class="{"win tw" if r < 6 else "win"}" x="{wx}" y="{wy}" width="10" height="14" rx="1" opacity="{.35 + (r % 5) * .13:.2f}"/>'
    return out

far = "".join(tower(x, w, h, "#5B3F7D", st, i) for i, (x, w, h, st) in enumerate([(-60, 110, 250, ""), (70, 90, 330, "step"), (180, 120, 280, ""), (320, 84, 390, "slant"), (430, 130, 300, ""), (590, 92, 420, "spire"), (705, 120, 310, ""), (850, 90, 360, "step"), (960, 130, 270, ""), (1080, 90, 320, "")]))
mid = "".join(tower(x, w, h, "#33285E", st, i + 20) for i, (x, w, h, st) in enumerate([(-40, 130, 190, ""), (110, 104, 400, "crown"), (240, 96, 250, ""), (365, 122, 320, "step"), (640, 112, 460, "slant"), (775, 94, 270, ""), (890, 120, 370, "crown"), (1030, 120, 220, "")]))
# a domed statehouse in the middle
dome = f"""<g fill="#E8C9B8"><rect x="462" y="{WATER - 92}" width="196" height="92"/><rect x="526" y="{WATER - 138}" width="68" height="50"/><path d="M522,{WATER - 136} Q522,{WATER - 206} 560,{WATER - 212} Q598,{WATER - 206} 598,{WATER - 136} Z"/><rect x="554" y="{WATER - 244}" width="12" height="36"/></g>
<g fill="#9B6F74">{''.join(f'<rect x="{x}" y="{WATER - 74}" width="12" height="56"/>' for x in range(474, 650, 24))}</g>"""
arches = "".join(f'<path d="M{x},1462 V1424 Q{x + 75},1372 {x + 150},1424 V1462 Z" fill="#1D3E78"/>' for x in range(-70, 1160, 180))
bridge = f'<rect x="-160" y="1352" width="1400" height="104" fill="#23264F"/>{arches}<rect x="-160" y="1342" width="1400" height="16" fill="#3B3C70"/>' + "".join(f'<rect x="{x}" y="1306" width="5" height="38" fill="#3B3C70"/><circle cx="{x + 2}" cy="1304" r="8" fill="#FFE7A3"/>' for x in range(-100, 1200, 150))
lights = "".join(f'<rect class="rf" x="{(i * 139) % 1060}" y="{1478 + (i * 67) % 400}" width="{46 + (i * 31) % 90}" height="5" rx="3" fill="{["#FFC57A", "#FF8F6B", "#FFE7A3", "#C58BD9"][i % 4]}" opacity=".5"/>' for i in range(40))
BAT = '<path d="M0,0 Q-8,-13 -25,-11 Q-18,-4 -20,4 Q-10,0 -4,9 L0,5 L4,9 Q10,0 20,4 Q18,-4 25,-11 Q8,-13 0,0 Z" fill="#1A1438"/>'
bats = "".join(f'<g id="bat{i}"><g class="bw" transform="scale({.55 + (i % 4) * .2:.2f})">{BAT}</g></g>' for i in range(34))

L = lambda lid, inner: f'<svg id="{lid}" class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible;transform-origin:540px 1395px">{inner}</svg>'
body.append(f"""<div class="clip" id="city" data-start="0" data-duration="{TOTAL}">
<div class="full" style="background:linear-gradient(#1B1B55 0%,#4B2A78 24%,#A6407F 44%,#F0705F 60%,#FFC074 73%)"></div>
{L('Lsun', '<defs><radialGradient id="sg"><stop offset="0" stop-color="#FFF0B8" stop-opacity=".95"/><stop offset=".3" stop-color="#FFC66E" stop-opacity=".55"/><stop offset="1" stop-color="#FFC66E" stop-opacity="0"/></radialGradient></defs><circle cx="560" cy="1130" r="430" fill="url(#sg)"/><circle cx="560" cy="1130" r="112" fill="#FFE9A8"/>' + ''.join(f'<circle class="star" cx="{int(math.sin(i * 12.9898) * 43758.5) % 1080}" cy="{30 + int(math.sin(i * 78.233) * 24634.6) % 480}" r="{1.6 + i % 3}" fill="#fff" opacity=".7"/>' for i in range(34)))}
{L('Lfar', far)}{L('Lmid', mid + dome)}
<div class="full" id="dim" style="background:linear-gradient(rgba(10,18,60,.82),rgba(14,18,62,.74) 70%,rgba(10,18,60,.3));opacity:0"></div>
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A3F7E"/><stop offset=".3" stop-color="#2C2F73"/><stop offset="1" stop-color="#0A1F44"/></linearGradient></defs><rect x="0" y="1420" width="1080" height="500" fill="url(#wg)"/>{lights}</svg>
{L('Lbridge', bridge)}
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible">{bats}</svg>
</div>""")
add(f"tl.fromTo('.tw',{{opacity:.1}},{{opacity:1,duration:1.3,yoyo:true,repeat:{int(TOTAL / 1.3)},stagger:{{each:.13,from:'random'}},ease:'sine.inOut'}},0);".replace(",from:'random'", ""))
add(f"tl.fromTo('.rf',{{x:-16}},{{x:16,duration:1.7,yoyo:true,repeat:{int(TOTAL / 1.7)},stagger:.05,ease:'sine.inOut'}},0);")
for lid, k in (("Lfar", .35), ("Lmid", .7), ("Lbridge", 1.2)):      # slow drift, closer layers move more
    add(f"tl.fromTo('#{lid}',{{x:{34 * k:.0f},scale:{1 + .05 * k:.3f}}},{{x:{-34 * k:.0f},scale:{1 + .012 * k:.3f},duration:{TOTAL},ease:'none'}},0);")
add(f"tl.fromTo('#Lsun',{{y:-40}},{{y:90,duration:{TOTAL},ease:'none'}},0);")
def swarm(t0, n0, n1, right):
    for i in range(n0, n1):
        st = t0 + (i - n0) * .08; sgn = 1 if right else -1
        add(f"tl.fromTo('#bat{i}',{{x:{540 - sgn * 420 + (i * 37) % 120},y:1400,opacity:1}},{{x:{540 + sgn * 700},y:{480 + (i * 83) % 420},duration:{2.3 + i % 4 * .25},ease:'sine.in'}},{st:.2f});")
add("tl.set('[id^=bat]',{y:2100,opacity:0},0);")
add(f"tl.fromTo('.bw',{{scaleY:1}},{{scaleY:.35,duration:.09,yoyo:true,repeat:{int(TOTAL / .09)},transformOrigin:'50% 50%'}},0);")

# ================= s1: Texas, pin on Austin, fly in
TX = [(-103.04, 36.5), (-100, 36.5), (-100, 34.56), (-99.2, 34.3), (-98.1, 34.1), (-97.2, 33.85), (-96.5, 33.8), (-95.5, 33.9), (-94.5, 33.6), (-94.04, 33.55), (-94.04, 31.99), (-93.55, 31.2), (-93.72, 30.6), (-93.7, 30.1), (-93.84, 29.7), (-94.7, 29.35), (-95.3, 28.9),
      (-96.4, 28.35), (-97.15, 27.65), (-97.4, 27.0), (-97.15, 25.96), (-97.6, 25.88), (-98.2, 26.05), (-99.1, 26.4), (-99.5, 27.5), (-100.3, 28.3), (-100.7, 29.1), (-101.4, 29.77), (-102.3, 29.88), (-102.7, 29.7), (-103.15, 28.98), (-104.0, 29.3), (-104.5, 29.65), (-104.9, 30.6), (-106.0, 31.4), (-106.62, 31.85), (-106.62, 32.0), (-103.06, 32.0)]
PX = lambda lon, lat: (140 + (lon + 106.62) * 61, 700 + (36.5 - lat) * 70.8)
pts = " ".join("{:.0f},{:.0f}".format(*PX(*p)) for p in TX); ax, ay = PX(-97.74, 30.27)
body.append(f"""<div class="clip" id="map" data-start="0" data-duration="3.6"><div class="full" id="mapin" style="transform-origin:{ax:.0f}px {ay:.0f}px">
<div style="position:absolute;inset:-1200px;background:radial-gradient(circle at 50% 50%,#1B4A9A,#0A1F44 62%)"></div>
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible"><g id="tx"><polygon points="{pts}" fill="#071534" transform="translate(12,20)" opacity=".6"/><polygon points="{pts}" fill="#D7263D" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>
<circle id="ring" cx="{ax:.0f}" cy="{ay:.0f}" r="34" fill="none" stroke="#FFC857" stroke-width="8"/></g>
<g id="pin"><path d="M{ax:.0f},{ay:.0f} C{ax - 62:.0f},{ay - 84:.0f} {ax - 50:.0f},{ay - 158:.0f} {ax:.0f},{ay - 158:.0f} C{ax + 50:.0f},{ay - 158:.0f} {ax + 62:.0f},{ay - 84:.0f} {ax:.0f},{ay:.0f} Z" fill="#FFC857" stroke="#0A1F44" stroke-width="6"/><circle cx="{ax:.0f}" cy="{ay - 102:.0f}" r="21" fill="#0A1F44"/></g>
<text id="atx" x="{ax:.0f}" y="{ay + 66:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="62" fill="#fff">AUSTIN</text></svg></div></div>""")
why = kw(a, "so")
fly = why - .55
add("tl.fromTo('#tx',{scale:.86,transformOrigin:'50% 50%'},{scale:1,duration:.6,ease:'back.out(1.6)'},0);")
add("tl.fromTo('#pin',{y:-520},{y:0,duration:.45,ease:'bounce.out'},.1);")
add("tl.fromTo('#ring',{scale:.4,opacity:1,transformOrigin:'50% 50%'},{scale:3,opacity:0,duration:.9,repeat:2},.5);")
add(f"tl.to('#mapin',{{scale:9,duration:.75,ease:'power3.in'}},{fly:.2f});tl.to('#map',{{opacity:0,duration:.25}},{fly + .5:.2f});")
sfx += [("thud", .42), ("whoosh", fly + .15)]
body.append(f'<div class="clip" id="hook" data-start="0" data-duration="{fly + .35:.2f}"><div class="c h sh" id="h1" style="top:235px;font-size:96px">Austin homes are<br><span id="h41" style="display:inline-block;color:var(--green);font-size:210px;line-height:1.1">$41,000</span><br>cheaper</div></div>')
add(f"tl.fromTo('#h41',{{scale:.6}},{{scale:1,duration:.45,ease:'back.out(2.4)'}},{kw(a, 'forty'):.2f});tl.to('#hook',{{opacity:0,duration:.2}},{fly + .1:.2f});")
scene("s1", f'<div class="c h sh" id="a2" style="top:300px;font-size:112px;line-height:1.04">So why did the<br>payment go<br><span id="aup" style="display:inline-block;color:#FF5468;font-size:230px;line-height:1">UP?</span></div>')
add(f"pop('#a2',{why - .05:.2f});"); slam("#aup", kw(a, "up") - .25)
swarm(why, 0, 17, True)

# ================= s2: the house and its price tag
s2end = c["start"] - .02
body.append(f'<div class="clip" id="hs" data-start="{b["start"]}" data-duration="{s2end - b["start"]:.2f}"><div class="full" id="hsin"><div style="position:absolute;left:170px;top:764px">{house.svg("h", 780, 616)}</div></div></div>')
add(house.build("h", b["start"], step=.07)[0]); sfx.append(("whoosh", b["start"]))
add(f"tl.to('#hs',{{opacity:0,duration:.22}},{s2end - .22:.2f});")
now = kw(b, "now")
scene("s2", f"""<div class="c" id="b0" style="top:215px"><span class="pill" id="byr">A year ago</span><span class="pill" id="byr2" style="position:absolute;left:50%;margin-left:-105px;width:210px;top:0;background:var(--gold);opacity:0">Now</span></div>
<div class="c money sh" id="bp" style="top:325px;font-size:196px;line-height:1.1;color:#fff">{usd(OLD)}</div>
<div class="c sh" style="top:548px;font-size:44px;font-weight:800">typical (median) Austin home</div>
<div class="c" id="bd" style="top:630px"><span class="tag" style="background:#1FA36A;font-size:62px;padding:14px 36px;border-radius:18px">▼ 7.3%</span></div>""")
add(f"pop('#b0',{b['start'] + .05});pop('#bp',{kw(b, 'five') - .1:.2f});count('#bp',{OLD},{NOW},{now:.2f},.95);tl.to('#byr',{{opacity:0,duration:.15}},{now - .05:.2f});tl.to('#byr2',{{opacity:1,duration:.15}},{now:.2f});tl.to('#bp',{{color:'#3DDC97',duration:.5}},{now + .4:.2f});")
slam("#bd", now + .85)
for k in range(6): sfx.append(("tick", now + .08 + k * .13))

# ================= s3: seesaw. Price side sinks, rate side climbs, and the payment goes with the rate
jump = kw(c, "jumped"); cheap = kw(c, "cheaper"); six = kw(c, "sixty")
scene("s3", f"""<div class="c h sh" id="c0" style="top:215px;font-size:84px">Mortgage rates</div>
<div class="c money sh" id="cr" style="top:300px;font-size:190px;line-height:1.1;color:#FF5468">6.21%</div>
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible">
 <polygon points="540,1010 440,1250 640,1250" fill="#FFC857"/><rect x="390" y="1244" width="300" height="22" rx="11" fill="#FFC857"/>
 <g id="saw"><rect x="90" y="992" width="900" height="30" rx="15" fill="#fff"/>
  <g id="sawL" transform="translate(0,-10)"><polygon points="250,790 400,890 100,890" fill="#D7263D"/><rect x="130" y="888" width="240" height="114" fill="#F4F6FB"/><rect x="222" y="922" width="56" height="80" fill="#2B59C3"/><rect x="150" y="916" width="48" height="44" fill="#FFC857"/><rect x="302" y="916" width="48" height="44" fill="#FFC857"/></g>
  <g id="sawR"><circle cx="830" cy="890" r="102" fill="#FF5468" stroke="#fff" stroke-width="9"/><text x="830" y="930" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="112" fill="#fff">%</text></g></g></svg>
<div class="c" id="cL" style="left:60px;right:auto;width:380px;top:690px"><span class="pill" style="font-size:40px;padding:12px 28px;background:#1FA36A;color:#fff">Price ▼</span></div>
<div class="c" id="cR" style="left:auto;right:60px;width:380px;top:560px"><span class="pill" style="font-size:40px;padding:12px 28px;background:#FF5468;color:#fff">Rate ▲</span></div>
<div class="c" id="cp" style="top:1080px"><div class="money" style="display:inline-block;background:#fff;color:#D7263D;border-radius:40px;padding:10px 44px 18px;font-size:132px;line-height:1.1;box-shadow:0 18px 50px rgba(0,0,0,.5)">+${round(P_NOW) - round(P_OLD)}<span style="font-size:54px;color:#0A1F44">/month</span><div style="font-size:38px;color:#4A5B7C;font-family:Inter;font-weight:800">{usd(P_OLD)} → {usd(P_NOW)} · loan only, 20% down</div></div></div>""")
add(f"tl.to('#dim',{{opacity:1,duration:.4}},{c['start'] - .1:.2f});pop('#c0',{c['start'] + .05});pop('#cr',{c['start'] + .3:.2f});")
add(f"count('#cr',6.21,7.15,{kw(c, 'seven') - .1:.2f},1.1,v=>v.toFixed(2)+'%');")
add(f"tl.fromTo('#saw',{{rotation:9,svgOrigin:'540 1007'}},{{rotation:9,duration:.1}},{c['start']});tl.to('#saw',{{rotation:-9,svgOrigin:'540 1007',duration:.9,ease:'elastic.out(1,.55)'}},{kw(c, 'seven'):.2f});")
add(f"pop('#cL',{jump:.2f});pop('#cR',{kw(c, 'seven') + .2:.2f});"); sfx += [("whoosh", c["start"] - .1), ("whoosh", kw(c, "seven") - .05)]
slam("#cp", six - .25)
add(f"tl.fromTo('#sawL',{{y:0}},{{y:-26,duration:.16,yoyo:true,repeat:3}},{cheap:.2f});")

# ================= s4: the real payment, built as a tower on the skyline
px = lambda v: round(v * .2)
h1, h2, h3 = px(P_NOW), 168, 104      # tax and insurance blocks are drawn a little taller so they stay readable
y1 = WATER - 30 - h1; y2 = y1 - h2 - 8; y3 = y2 - h3 - 8
def block(i, y, h, col, dark):
    wins = "".join(f'<rect x="{x}" y="{yy}" width="34" height="38" rx="4" fill="#FFE7A3" opacity="{.45 + ((x + yy) * 7 % 5) * .12:.2f}"/>' for yy in range(22, h - 40, 62) for x in range(34, 390, 66))
    return f'<div class="blk" id="bk{i}" style="top:{y}px;height:{h}px"><svg width="430" height="{h}"><rect width="430" height="{h}" fill="{col}"/><rect x="330" width="100" height="{h}" fill="{dark}" opacity=".35"/>{wins}</svg></div>'
loan, tax, ins, real = kw(d, "loan"), kw(d, "tax"), kw(d, "insurance"), kw(d, "thirty")
scene("s4", f"""<div class="c h sh" id="d0" style="top:205px;font-size:66px">The REAL monthly payment</div>
<div class="c money sh" id="dt" style="top:276px;font-size:176px;line-height:1.1">{usd(P_NOW)}</div>
{block(1, y1, h1, "#2B59C3", "#0A1F44")}{block(2, y2, h2, "#D7263D", "#4A0A18")}{block(3, y3, h3, "#FFB238", "#7A4300")}
<div class="lbl" id="lb1" style="top:{y1 + h1 // 2 - 80}px">Loan<b>{usd(P_NOW)}</b></div>
<div class="lbl" id="lb2" style="top:{y2 + 14}px;color:#FF9AA6">+ Property tax<b style="color:#fff">{usd(TAX)}</b></div>
<div class="lbl" id="lb3" style="top:{y3 - 34}px;color:#FFD58A">+ Insurance<b style="color:#fff">{usd(INS)}</b></div>
<div class="lbl" style="top:1262px;font-family:Inter;font-weight:600;font-size:30px;line-height:1.25;color:#C9D6EA">Homestead exemption applied.<br>Insurance: city average.</div>""")
add(f"pop('#d0',{d['start'] + .05});pop('#dt',{d['start'] + .15:.2f});")
add(f"tl.fromTo('#bk1',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.5,ease:'back.out(1.3)'}},{d['start'] + .1:.2f});pop('#lb1',{loan:.2f});")
for i, t in ((2, tax), (3, ins)):
    add(f"tl.fromTo('#bk{i}',{{y:-900,opacity:0}},{{y:0,opacity:1,duration:.42,ease:'bounce.out'}},{t - .25:.2f});pop('#lb{i}',{t:.2f});"); sfx.append(("thud", t - .08))
add(f"count('#dt',{round(P_NOW)},{round(P_NOW) + round(TAX)},{tax:.2f},.55);")
add(f"tl.call(()=>{{}},[],{ins:.2f});count2('#dt',{round(P_NOW) + round(TAX)},{REAL},{ins:.2f},.6);")
add(f"tl.fromTo('#dt',{{scale:1}},{{scale:1.1,duration:.18,yoyo:true,repeat:1}},{real:.2f});"); sfx.append(("ding", real))

# ================= s5: negotiate
eight = kw(e, "eight"); neg = kw(e, "negotiate")
body.append(f'<div class="clip" id="hs2" data-start="{e["start"]}" data-duration="{f["start"] - e["start"]:.2f}"><div style="position:absolute;left:60px;top:764px">{house.svg("k", 780, 616)}</div></div>')
add(house.build("k", e["start"] - .1, step=.05)[0]); add(house.sign("k", e["start"] + .9, eight + .1))
add(f"tl.to('#dim',{{opacity:0,duration:.5}},{e['start'] - .2:.2f});tl.to('#hs2',{{opacity:0,duration:.22}},{f['start'] - .24:.2f});")
scene("s5", f"""<div class="c h sh" id="e0" style="top:225px;font-size:84px">Good news for buyers</div>
<div class="c money sh" id="e1" style="top:325px;font-size:250px;line-height:1.05;color:var(--green)">8%</div>
<div class="c h sh" id="e2" style="top:590px;font-size:70px">below list price</div>
<div class="c" id="e3" style="top:700px"><span class="tag" style="font-size:72px;padding:16px 42px;border-radius:20px">Negotiate hard</span></div>""")
add(f"pop('#e0',{e['start'] + .1});pop('#e2',{kw(e, 'below'):.2f});"); slam("#e1", eight - .25); slam("#e3", neg - .1); sfx.append(("ding", kw(e, "good")))
swarm(e["start"] + .3, 17, 34, False)

# ================= s6: which city next
chips = [("Phoenix", "AZ", 70, 560), ("Tampa", "FL", 570, 560), ("Dallas", "TX", 70, 745), ("Charlotte", "NC", 570, 745)]
PIN = '<svg width="44" height="58" viewBox="0 0 44 58"><path d="M22,58 C-4,28 2,0 22,0 C42,0 48,28 22,58 Z" fill="#D7263D"/><circle cx="22" cy="21" r="8" fill="#fff"/></svg>'
scene("s6", f"""<div class="c h sh" id="f0" style="top:240px;font-size:126px;line-height:1">Which city<br>is <span style="color:var(--gold)">next?</span></div>
{''.join(f'<div class="chip" id="ch{i}" style="left:{x}px;top:{y}px">{PIN}{n}</div>' for i, (n, st, x, y) in enumerate(chips))}
<div class="c" id="f1" style="top:960px"><span class="tag" style="font-size:60px;padding:18px 44px;border-radius:20px">Comment below ▼</span></div>""", TOTAL)
add(f"pop('#f0',{f['start'] + .05});pop('#f1',{kw(f, 'tell'):.2f});tl.fromTo('#f1',{{y:0}},{{y:16,duration:.35,yoyo:true,repeat:5,ease:'sine.inOut'}},{kw(f, 'tell') + .55:.2f});")
for i in range(4):
    add(f"tl.fromTo('#ch{i}',{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.4,ease:'back.out(2)'}},{kw(f, 'city') + .1 + i * .13:.2f});"); sfx.append(("tick", kw(f, "city") + .12 + i * .13))

# ================= audio, captions, brand
for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
body.append(f'<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>')
for i, (n, t) in enumerate(sfx):
    body.append(f'<audio id="fx{i}" src="assets/sfx/{n}.wav" data-start="{max(0, t):.2f}" data-duration="1.2" data-volume="1"></audio>')
cap_html, cap_js = captions(scenes, 3, 1490, 76)
body.append(cap_html); add(cap_js)
body.append('<div class="brand sh" style="left:0;right:0;text-align:center;top:130px;font-size:30px;color:#fff">The American <b style="color:#FF8A96">Property</b> Report</div>')

# a second counter on the same number must not overwrite it before its own start
H2 = "function count2(sel, from, to, t, dur){ const el=$(sel); const o={v:from}; tl.to(o,{v:to,duration:dur,ease:'power2.out',onUpdate:()=>{ if(tl.time()>=t) el.textContent=usd(o.v)}},t); }\n"
(ROOT / "index.html").write_text(page(1080, 1920, TOTAL, "\n".join(body), H2 + "\n".join(js), CSS))
print("duration", TOTAL, {s["id"]: s["start"] for s in scenes})
