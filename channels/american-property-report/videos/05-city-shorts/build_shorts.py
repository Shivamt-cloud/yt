"""City Shorts (1080x1920): one per city from "The Hidden Bill", each with its own story and its own visual.
Usage: python3 build_shorts.py [city ids]   -> shorts/<id>/index.html
Every Short: map flies to the state with a road sign (city + state) -> the city's own story -> a question."""
import sys, pathlib, subprocess, re, math
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"
sys.path[:0] = [str(TOOLS), str(HERE.parent / "04-hidden-bill-8-cities")]
from common import load, kw, captions, page, GAP
import art
sys.path.insert(0, str(HERE))
from numbers_2026 import D, OLDV, pi, HOME35, RATE, RATE_OLD, usd, DOWN, FLAT

ST = art.states()
CSS = """
#root{background:#071634}.full{position:absolute;inset:0}.ab{position:absolute}
.c{position:absolute;left:40px;right:40px;text-align:center}
.sh{text-shadow:0 5px 22px rgba(4,8,28,.9)}
.sign{position:absolute;left:90px;width:900px;top:190px;transform-origin:50% 0;background:#0B6B45;border:9px solid #fff;border-radius:34px;box-shadow:0 0 0 9px #0B6B45,0 26px 60px rgba(0,0,0,.55);color:#fff;font-family:Montserrat;text-align:center;white-space:nowrap;padding:20px 10px 26px}
.sign .n{font-weight:900;line-height:1.06;letter-spacing:-.02em}.sign .s{font-weight:800;font-size:66px;line-height:1.15;letter-spacing:.1em;text-transform:uppercase;color:#FFE08A}
.paper{background:#fff;color:#0A1F44;border-radius:34px;box-shadow:0 22px 60px rgba(0,0,0,.5);font-family:Montserrat;font-weight:800}
.big{font-family:Montserrat;font-weight:900;line-height:1.05;letter-spacing:-.02em}
.note{position:absolute;left:40px;right:40px;top:1850px;text-align:center;font-size:25px;font-weight:600;color:#C9D6EA;text-shadow:0 2px 8px #000}
.cap{text-shadow:0 4px 16px rgba(5,10,35,.95),0 0 4px rgba(5,10,35,.9);color:rgba(255,255,255,.85)!important}
.tag{white-space:nowrap}.chip{position:absolute;width:430px;height:92px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:800;font-size:36px;background:#17386F;border:3px solid rgba(255,255,255,.3)}
"""
JS = """
function count2(sel,from,to,t,dur,fmt){fmt=fmt||usd;const el=$(sel);const o={v:from};tl.to(o,{v:to,duration:dur,ease:'power2.out',onUpdate:()=>{if(tl.time()>=t)el.textContent=fmt(o.v)}},t);}
function fly(sel,a,b,t,dur){const el=$(sel);const o={k:0};const put=()=>{const z=Math.exp(Math.log(a[2])*(1-o.k)+Math.log(b[2])*o.k);const q=Math.abs(b[2]-a[2])<1e-6?o.k:(1/a[2]-1/z)/(1/a[2]-1/b[2]);const x=a[0]+(b[0]-a[0])*q,y=a[1]+(b[1]-a[1])*q;const cy=a[3]+(b[3]-a[3])*o.k;el.setAttribute('transform',`translate(540,${cy}) scale(${z}) translate(${-x},${-y})`)};put();tl.to(o,{k:1,duration:dur,ease:'power2.inOut',onUpdate:put},t);}
"""
COL = dict(red="#D7263D", hot="#FF5468", green="#3DDC97", gold="#FFC857", ice="#8FE3FF", blue="#2B59C3", amber="#FFB238", navy="#0A1F44")


class Short:
    def __init__(s, k, ver=""):
        s.k, s.d, s.root, s.ver = k, D[k], HERE / "shorts" / (k + ver), ver
        s.scenes, s.T = load(s.root / "assets/vo/timings.json")
        s.S = {x["id"]: x for x in s.scenes}; s.body, s.js, s.sfx = [], [], []
        subprocess.run([sys.executable, str(TOOLS / "sfx.py"), str(s.root / "assets/sfx"), str(s.T)], check=True)

    def kw(s, sid, word, n=1): return kw(s.S[sid], word, n)
    def t(s, sid): return s.S[sid]["start"]
    def e(s, sid): return s.S[sid]["start"] + s.S[sid]["duration"] + GAP
    def add(s, j): s.js.append(j)
    def fx(s, n, t): s.sfx.append((n, t))

    def clip(s, cid, t, e, inner, out=True):
        s.body.append(f'<div class="clip" id="{cid}" data-start="{t:.2f}" data-duration="{e - t:.2f}">{inner}</div>')
        if out: s.add(f"tl.to('#{cid}',{{opacity:0,duration:.2}},{e - .2:.2f});")

    def scene(s, sid, inner, to=None, frm=None):
        s.clip("sc_" + sid, s.t(sid) if frm is None else frm, s.e(to or sid), inner)

    def pop(s, sel, t): s.add(f"pop('{sel}',{t:.2f});")
    def slam(s, sel, t):
        s.add(f"tl.fromTo('{sel}',{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{t:.2f});"); s.fx("thud", t + .26)
    def count(s, sel, a, b, t, d=.7, fmt=None): s.add(f"count2('{sel}',{a},{b},{t:.2f},{d}{',' + fmt if fmt else ''});")
    def to(s, sel, props, t, d=.4, ease="power2.out"): s.add(f"tl.to('{sel}',{{{props},duration:{d},ease:'{ease}'}},{t:.2f});")
    def ft(s, sel, a, b, t, d=.5, ease="power2.out"): s.add(f"tl.fromTo('{sel}',{{{a}}},{{{b},duration:{d},ease:'{ease}'}},{t:.2f});")
    def dim(s, t, o): s.to("#dim", f"opacity:{o}", t, .35)

    # ---------- shared: city backdrop, map opening with the road sign, closing question
    def backdrop(s):
        d = s.d; a, j = art.ART[s.k]("ct", 0, s.T)
        s.body.append(f'<div class="clip" id="city" data-start="0" data-duration="{s.T}"><svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g transform="translate(-810,50) scale(1.5)">{a}</g></svg><div class="full" style="background:linear-gradient(rgba(7,22,52,0) 76%,#071634 90%)"></div><div class="full" id="dim" style="background:linear-gradient(rgba(6,12,42,.85),rgba(6,12,42,.8) 72%,rgba(6,12,42,.55));opacity:0"></div></div>')
        s.add(j)

    def start(s, dim=.62):
        s.backdrop(); d = s.d
        x, y = d["xy"]; paths = "".join(f'<path d="{p}" fill="{"#D7263D" if n == d["full"] else "#24529C"}" stroke="{"#fff" if n == d["full"] else "#0A1F44"}" stroke-width="{.9 if n == d["full"] else .8}"/>' for n, p in sorted(ST.items(), key=lambda q: q[0] == d["full"]))
        s.mapend = 2.0
        s.body.append(f"""<div class="clip" id="map" data-start="0" data-duration="{s.mapend + .4:.2f}"><div class="full" style="background:radial-gradient(circle at 50% 55%,#1B4A9A,#071634 70%)"></div>
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="cam">{paths}<g transform="translate({x:.1f},{y:.1f})"><circle id="ring" r="6" fill="none" stroke="#FFC857" stroke-width="1.6"/><g id="pin"><path d="M0,0 C-11,-15 -9,-29 0,-29 C9,-29 11,-15 0,0 Z" fill="#FFC857" stroke="#0A1F44" stroke-width="1.2"/><circle cy="-19" r="4" fill="#0A1F44"/></g></g></g></svg></div>""")
        s.add(f"fly('#cam',[{(x + 487) / 2:.1f},{(y + 305) / 2:.1f},1.9,1130],[{x:.1f},{y:.1f},5,1130],0,1.5);tl.fromTo('#ring',{{scale:.5,opacity:1,svgOrigin:'0 0'}},{{scale:4,opacity:0,duration:.8,repeat:2}},.2);tl.fromTo('#pin',{{y:-60}},{{y:0,duration:.45,ease:'bounce.out'}},.1);tl.to('#map',{{opacity:0,duration:.35}},{s.mapend:.2f});")
        fs = {"okc": 102, "lv": 140}.get(s.k, 150)
        s.signhtml = f'<div class="n" style="font-size:{fs}px">{d["city"]}</div><div class="s" style="font-size:{50 if s.k == "clt" else 66}px">{d["full"]}</div>'
        s.body.append(f'<div class="clip" id="sgc" data-start="0" data-duration="{s.T}"><div class="sign" id="sign">{s.signhtml}</div></div>')
        s.add(f"tl.fromTo('#sign',{{scale:.9,y:120}},{{scale:1,y:120,duration:.35,ease:'back.out(2.5)'}},0);tl.to('#sign',{{scale:.56,y:0,duration:.5,ease:'power3.inOut'}},{s.mapend - .25:.2f});")
        s.sfx += [("thud", .4), ("whoosh", s.mapend - .3)]
        s.dim(s.mapend, dim)

    def ask(s, big, small, btn="Comment below ▼"):
        t = s.t("s5"); others = [k for k in D if k != s.k]
        s.clip("sc_s5", t, s.T, f"""<div class="c big sh" id="q0" style="top:450px;font-size:104px">{big}</div>
<div class="c" id="q1" style="top:{705 + 110 * max(0, big.count("<br>") - 1)}px"><span class="tag" style="font-size:54px;padding:16px 40px;border-radius:20px">{btn}</span></div>
<div class="c big sh" id="q2" style="top:950px;font-size:46px;color:{COL['gold']}">{small}</div>
{''.join(f'<div class="chip" id="cp{i}" style="left:{(90 if i % 2 == 0 else 560) if i < 6 else 325}px;top:{1030 + i // 2 * 106}px">{D[k]["city"]}, {D[k]["st"]}</div>' for i, k in enumerate(others))}""", False)
        s.pop("#q0", t + .05); s.pop("#q1", t + .9); s.pop("#q2", t + .5)
        s.ft("#q1 .tag", "y:0", "y:12,yoyo:true,repeat:5", t + 1.5, .32, "sine.inOut")
        for i in range(7): s.pop(f"#cp{i}", t + .6 + i * .09); s.fx("tick", t + .62 + i * .09)

    def save(s):
        for x in s.scenes: s.body.append(f'<audio id="vo_{x["id"]}" src="assets/vo/{x["file"]}" data-start="{x["start"]}" data-duration="{x["duration"]}" data-volume="1"></audio>')
        s.body.append(f'<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{s.T}" data-volume="1"></audio>')
        for i, (n, t) in enumerate(s.sfx): s.body.append(f'<audio id="fx{i}" src="assets/sfx/{n}.wav" data-start="{max(0, t):.2f}" data-duration="1.2" data-volume="1"></audio>')
        cs = [dict(x, words=x['words'][1:]) if x['id'] == 's1' and not s.ver else x for x in s.scenes]      # the road sign already shows the city name
        h, j = captions(cs, 3, 1500, 76, 23); s.body.append(h); s.add(j)
        s.body.append('<div class="brand sh" style="left:0;right:0;text-align:center;top:118px;font-size:30px;color:#fff">The American <b style="color:#FF8A96">Property</b> Report</div>')
        s.body.append(f'<div class="note">{NOTE[s.k]}</div>')
        html = "\n".join(s.body); ids = re.findall(r'\bid="([^"]+)"', html); dup = {i for i in ids if ids.count(i) > 1}
        assert not dup, (s.k, dup)
        (s.root / "index.html").write_text(page(1080, 1920, s.T, html, JS + "\n".join(s.js), CSS)); print(s.k, s.T, "s")


NOTE = dict(lv="Estimates. 20% down, 30 years. Rates: Dec 18, 2025 and Dec 17, 2026", phx="Estimates. 20% down, 30 years at 7.15% (Dec 17, 2026)", clt="Estimates. 30 years at 7.15% (Dec 17, 2026). Income: Census 2024",
            den="Estimates. Insurance for $300K of dwelling cover", aus="Estimates. 20% down, 30 years at 7.15% (Dec 17, 2026)", chi="Zillow city home values, Nov 2025 to Nov 2026. Loan: 20% down",
            hou="Estimates. Homestead exemption applied. $300K dwelling cover", okc="Estimates. 20% down, 30 years at 7.15% (Dec 17, 2026)")


def hut(x, y, k, wall="#F4F6FB", roof="#D7263D", gid=""):
    """a small house, base centre at x,y"""
    return f'<g transform="translate({x},{y}) scale({k})"{f" id={chr(34)}{gid}{chr(34)}" if gid else ""}><rect x="82" y="-262" width="38" height="90" fill="#7A4A3A"/><polygon points="0,-280 190,-150 -190,-150" fill="{roof}"/><rect x="-150" y="-152" width="300" height="152" fill="{wall}"/><rect x="-32" y="-96" width="64" height="96" fill="#2B59C3"/><circle cx="18" cy="-46" r="5" fill="#FFC857"/><rect x="-122" y="-112" width="62" height="56" fill="#FFC857"/><rect x="60" y="-112" width="62" height="56" fill="#FFC857"/><path d="M-91,-112 V-56 M-122,-84 H-60 M91,-112 V-56 M60,-84 H122" stroke="#fff" stroke-width="5"/></g>'


svg = lambda inner: f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible">{inner}</svg>'
T = lambda x, y, size, txt, fill="#fff", anchor="middle", extra="": f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Montserrat" font-weight="900" font-size="{size}" fill="{fill}" {extra}>{txt}</text>'


# ===================================================== v2 opening: the cinematic cover picture, live from the first frame
DIM2 = dict(lv=.35, okc=.15)
HOOK = dict(hou=("$683", "A MONTH", "PAID OFF?!", ("paid", "six")), lv=("$12K", "CHEAPER", "YOU PAY MORE", ("cheaper", "more")), okc=("$42", "OF EVERY $100", "GONE!", ("forty", "never")))


# v3: city vs city (sign, states, number, line, stamp, words to hit on, size of the number)
VS = dict(okc=("OKLAHOMA CITY vs LAS VEGAS", "Oklahoma vs Nevada", "HALF", "THE PRICE", "+$482 HIDDEN BILL", ("half", "four"), 300),
          lv=("LAS VEGAS vs AUSTIN", "Nevada vs Texas", "$0", "INCOME TAX", "4X PROPERTY TAX", ("zero", "four"), 350))


def cine(s, dim):
    """City, state, number and twist are all readable in frame 0; the picture pushes in and the words hit with the voice."""
    import shutil
    v3 = s.ver == "-v3"
    shutil.copy(HERE / "covers-v2" / (s.k + "-vs" if v3 else s.k) / "assets/bg.png", s.root / "assets/bg.png")
    s.backdrop(); d = s.d; e = s.t("s2"); num, sub, stamp, (w1, w2) = VS[s.k][2:6] if v3 else HOOK[s.k]
    fit = lambda txt, top, wide: min(top, round(wide / (len(txt) * .76)))
    sh = "-webkit-text-stroke:{}px #060B1E;paint-order:stroke fill;filter:drop-shadow(0 14px 22px rgba(0,0,0,.75))"
    up = (-150 if v3 else -215) if s.k == "okc" else 0      # lift the picture so the stamp does not cover the house (ground below is mirrored)
    s.clip("hook", 0, e, f'''<div class="full" style="overflow:hidden;background:#020818"><div class="full" id="hbg">{"".join(f'<div class="ab" style="background:url(assets/bg.png) center/cover;left:0;top:{y}px;width:1080px;height:1920px;transform:scaleY({f});filter:saturate(1.2) contrast(1.08)"></div>' for y, f in ((up + 1919, -1), (up, 1)))}</div><div class="full" style="background:linear-gradient(rgba(2,8,24,.82),rgba(2,8,24,.5) 34%,rgba(2,8,24,0) 48%,rgba(2,8,24,0) 68%,rgba(2,8,24,.72))"></div><div class="full" id="hfl" style="background:#DCEBFF;opacity:0"></div></div>
<div class="c big" id="h1" style="left:0;right:0;top:470px;font-size:{VS[s.k][6] if v3 else 350}px;letter-spacing:-.045em;color:#FFD21F;{sh.format(26)}">{num}</div>
<div class="c big" id="h2" style="left:0;right:0;top:815px;white-space:nowrap;font-size:{fit(sub, 120, 960)}px;color:#fff;{sh.format(18)}">{sub}</div>
<div class="c" id="h3" style="top:1265px"><span class="big" style="display:inline-block;transform:rotate(-6deg);background:#E01630;border:11px solid #fff;border-radius:26px;padding:18px 42px;font-size:{fit(stamp, 124, 830)}px;color:#fff;white-space:nowrap;box-shadow:0 24px 60px rgba(0,0,0,.75)">{stamp}</span></div>''')
    fs = {"okc": 102, "lv": 140}.get(s.k, 150)
    s.signhtml = f'<div class="n" style="font-size:{fs}px">{d["city"]}</div><div class="s">{d["full"]}</div>'
    if v3: s.signhtml = f'<div class="n" style="font-size:{fit(VS[s.k][0], 96, 1010)}px;padding:8px 0">{VS[s.k][0]}</div><div class="s" style="font-size:56px">{VS[s.k][1]}</div>'
    s.body.append(f'<div class="clip" id="sgc" data-start="0" data-duration="{s.T}"><div class="sign" id="sign">{s.signhtml}</div></div>')
    a, b = s.kw("s1", w1), s.kw("s1", w2)
    s.add(f"gsap.set('#dim',{{opacity:{dim}}});gsap.set('#sign',{{scale:{1 if v3 else .8}}});tl.to('#sign',{{scale:{.7 if v3 else .56},duration:.4,ease:'power3.inOut'}},{e - .3:.2f});")
    s.add(f"tl.fromTo('#hbg',{{scale:1.02,transformOrigin:'50% 68%'}},{{scale:1.24,duration:{e:.2f},ease:'none'}},0);tl.fromTo('#h1',{{scale:1.16}},{{scale:1,duration:.3,ease:'power3.out'}},0);")
    for sel, w in (("#h1", a if s.k != "hou" else b), ("#h3", b if s.k != "hou" else a)):
        s.add(f"tl.to('{sel}',{{scale:1.15,duration:.13,yoyo:true,repeat:3}},{w:.2f});"); s.fx("thud", w)
    for f in (.0, a, b): s.add(f"tl.fromTo('#hfl',{{opacity:.4}},{{opacity:0,duration:.35,immediateRender:false}},{max(.04, f):.2f});")
    s.add(f"tl.to('#hbg',{{x:14,duration:.05,yoyo:true,repeat:7}},{b:.2f});"); s.fx("whoosh", 0)


# ===================================================== Las Vegas: the slot machine
def slot(s, a, b, stops, spin, hw, line, p0, p1):
    """the machine: price down, rate up, payment up. Runs from scene a to scene b"""
    reels = [("▼", "$12,004", COL["green"], "PRICE"), ("▲", "7.15%", COL["hot"], "RATE"), ("▲", f"+${p1 - p0}", COL["hot"], "LOAN / MO")]
    deco = ["7", "★", "$", "♦", "♣", "7", "★", "♥", "$", "♦"]; cols = ["#D7263D", "#FFB238", "#1FA36A", "#2B59C3"]
    g = ""
    for i, (ar, val, c, lab) in enumerate(reels):
        x = 145 + i * 245
        strip = f'<rect x="{x}" y="620" width="225" height="300" fill="#fff"/>' + f'<polygon points="{x + 52},{690 if ar == "▼" else 790} {x + 172},{690 if ar == "▼" else 790} {x + 112},{790 if ar == "▼" else 690}" fill="{c}"/>' + T(x + 112, 876, 48, val, "#0A1F44")
        strip += "".join(f'<rect x="{x}" y="{620 - 300 * (n + 1)}" width="225" height="300" fill="#fff"/>' + T(x + 112, 620 - 300 * (n + 1) + 205, 170, deco[(n + i * 3) % 10], cols[(n + i) % 4]) for n in range(14))
        g += f'<defs><clipPath id="cl{i}"><rect x="{x}" y="620" width="225" height="300" rx="16"/></clipPath></defs><g clip-path="url(#cl{i})"><g id="rl{i}">{strip}</g></g><rect x="{x}" y="620" width="225" height="300" rx="16" fill="none" stroke="#FFC857" stroke-width="9"/>' + T(x + 112, 982, 34, lab, "#FFE7A3")
    bulbs = "".join(f'<circle class="bb" cx="{130 + i * 38}" cy="492" r="10" fill="#FFE7A3"/>' for i in range(21))
    mach = f'''<g id="mach"><g id="lev"><rect x="925" y="640" width="20" height="170" rx="10" fill="#DCE3F0"/><circle cx="935" cy="630" r="40" fill="#FF5468"/></g><rect x="885" y="780" width="70" height="60" rx="14" fill="#B8871F"/>
<path d="M85,1190 V560 Q85,440 205,440 H775 Q895,440 895,560 V1190 Z" fill="#B3122B" stroke="#FFC857" stroke-width="12"/>{bulbs}{T(490, 588, 64, "PRICE vs PAYMENT", "#FFC857")}{g}
<rect x="60" y="1180" width="860" height="66" rx="20" fill="#7A0A1C" stroke="#FFC857" stroke-width="8"/><rect x="250" y="1035" width="480" height="100" rx="18" fill="#3A0510"/></g>'''
    s.clip("slot", s.t(a), s.e(b), svg(mach) + f'<div class="ab big" id="tray" style="left:250px;width:480px;top:1048px;text-align:center;font-size:56px;color:#FFE7A3">SPIN</div><div class="ab big" id="tray2" style="left:250px;width:480px;top:1050px;text-align:center;font-size:54px;color:#FF8A96">YOU PAY MORE</div><div class="c" id="hw" style="top:1225px"><span class="tag" style="font-size:60px;padding:18px 34px;border-radius:22px;background:{COL["gold"]};color:#3A0510;box-shadow:0 20px 50px rgba(0,0,0,.6)">{line}</span></div>')
    s.fx("whoosh", s.t(a))
    s.ft("#mach", "y:900", "y:0", s.t(a), .5, "back.out(1.2)"); s.ft("#lev", "rotation:0,svgOrigin:'935 810'", "rotation:165,yoyo:true,repeat:1", spin, .3)
    for i, st in enumerate(stops):
        s.add(f"tl.fromTo('#rl{i}',{{y:4200}},{{y:0,duration:{st - spin:.2f},ease:'power2.out'}},{spin + .1:.2f});"); s.fx("thud", st + .05)
        for q in range(int((st - spin) / .22)): s.fx("tick", spin + .1 + q * .22) if i == 2 else None
    s.ft(".bb", "opacity:.2", f"opacity:1,yoyo:true,repeat:{int((s.e(b) - s.t(a)) / .25)},stagger:.02", s.t(a), .25)
    s.ft("#tray", "opacity:1", "opacity:0", spin, .2)
    s.ft("#tray2", "opacity:0", "opacity:1,yoyo:true,repeat:6", stops[2] + .3, .3); s.slam("#hw", hw)


def lv(s):
    d = s.d; old = OLDV["lv"]; p0, p1 = round(pi(old * .8, RATE_OLD)), d["loan"]
    if s.ver == "-v3": return lv_vs(s, p0, p1)
    if s.ver: cine(s, DIM2["lv"])
    else:
        s.start(.35)
        s.scene("s1", f'<div class="c big sh" id="a1" style="top:460px;font-size:88px">Homes got</div><div class="c big sh" id="a2" style="top:560px;font-size:220px;color:{COL["green"]}">$12,004</div><div class="c big sh" id="a3" style="top:800px;font-size:88px">cheaper</div><div class="c" id="a4" style="top:960px"><span class="tag" style="background:{COL["gold"]};color:#3A0A50;font-size:96px;padding:16px 44px;border-radius:24px">Jackpot?</span></div>', frm=s.mapend)
        s.pop("#a1", s.mapend + .1); s.slam("#a2", s.kw("s1", "twelve") - .2); s.pop("#a3", s.kw("s1", "cheaper")); s.slam("#a4", s.kw("s1", "jackpot") - .1)
    slot(s, "s2", "s3", [s.kw("s2", "down"), s.kw("s2", "seven"), s.kw("s2", "forty") - .5], s.kw("s2", "spin"), s.kw("s3", "house"), "The house always wins", p0, p1)
    s.scene("s4", f"""<div class="ab paper" id="card" style="left:220px;top:420px;width:640px;height:800px;border:10px solid {COL['gold']};text-align:center"><div style="position:absolute;left:34px;top:18px;font-size:90px;color:{COL['red']}">♥</div><div style="position:absolute;right:34px;bottom:18px;font-size:90px;color:{COL['red']};transform:rotate(180deg)">♥</div>
<div style="margin-top:120px;font-size:50px">Tax + insurance</div><div class="big" style="font-size:210px;color:#1FA36A">$294</div><div style="font-size:50px">a month</div>
<div style="margin:56px 56px 0;height:96px;border-radius:20px;background:{COL['blue']};position:relative;overflow:hidden"><div id="sl" style="position:absolute;right:0;top:0;bottom:0;width:0;background:{COL['red']}"></div><span style="position:absolute;left:24px;top:22px;color:#fff;font-size:40px">Loan 88%</span></div><div id="pc" style="text-align:right;margin:10px 140px 0 56px;font-size:46px;color:{COL['red']}">only 12%</div></div>
<div class="c" id="sm" style="top:1260px"><span class="tag" style="background:#1FA36A;font-size:58px;padding:14px 36px;border-radius:18px">Smallest of 8 cities</span></div>""")
    s.ft("#card", "rotationY:180,scale:.6,opacity:0", "rotationY:0,scale:1,opacity:1", s.t("s4") + .1, .6, "back.out(1.3)"); s.ft("#sl", "width:'0%'", "width:'12%'", s.kw("s4", "ninety"), .5); s.pop("#pc", s.kw("s4", "ninety") + .3)
    s.slam("#sm", s.kw("s4", "smallest") - .1); s.fx("ding", s.kw("s4", "lucky"))
    s.ask("Which city<br>is the worst?", "8 cities ranked in the full video:", "Full video: link below ▼")


def lv_vs(s, p0, p1):
    """Las Vegas vs Austin: no income tax in either, four times the property tax in one."""
    a, b = D["lv"], D["aus"]; cine(s, .88)
    unit = a["tax"] / 4; nb = round(b["tax"] / unit); w0, w1 = s.kw("s2", "hundred"), s.kw("s2", "six", 2)      # one casino chip = a quarter of the Vegas bill
    chip = lambda gid, x, y, c: f'<g class="{gid}"><ellipse cx="{x}" cy="{y + 30}" rx="150" ry="44" fill="#060B1E" opacity=".55"/><path d="M{x - 150},{y} v26 a150,44 0 0 0 300,0 v-26 Z" fill="{c}"/>' + "".join(f'<path d="M{x + q},{y + 30 + h} v26" stroke="#fff" stroke-width="26"/>' for q, h in ((-95, 4), (0, 14), (95, 4))) + f'<ellipse cx="{x}" cy="{y}" rx="150" ry="44" fill="{c}" stroke="#fff" stroke-width="6"/><ellipse cx="{x}" cy="{y}" rx="88" ry="25" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="20 12"/></g>'
    st = lambda gid, x, n, c: "".join(chip(gid, x, 1260 - i * 34, c) for i in range(n))
    s.scene("s2", svg(st("ca", 290, 4, "#1FA36A") + st("cb", 790, nb, COL["red"])) + f'<div class="c big sh" style="top:425px;font-size:66px">Property tax a month</div><div class="ab big sh" id="y0" style="left:50px;width:480px;top:{1260 - 4 * 34 - 190}px;text-align:center;font-size:140px;color:{COL["green"]}">${a["tax"]}</div><div class="ab big sh" id="y1" style="left:550px;width:480px;top:{1260 - nb * 34 - 190}px;text-align:center;font-size:150px;color:#FF8A96">${b["tax"]}</div><div class="ab big sh" style="left:50px;width:480px;top:1350px;text-align:center;font-size:56px">Las Vegas, NV</div><div class="ab big sh" style="left:550px;width:480px;top:1350px;text-align:center;font-size:56px">Austin, TX</div>')
    for g, w, n, y in (("ca", w0, 4, "#y0"), ("cb", w1 - .5, nb, "#y1")):
        s.add(f"tl.fromTo('.{g}',{{y:-500,opacity:0}},{{y:0,opacity:1,duration:.28,stagger:.07,ease:'power2.in'}},{w - .2:.2f});"); s.pop(y, w + .15 + n * .05)
        for i in range(n): s.fx("tick", w + .05 + i * .07)
        s.fx("thud", w + n * .07 + .05)
    # why: visitors share the state's bill, and the home-tax bill has a speed limit
    ca, sh, ow, up, th = s.kw("s3", "casinos"), s.kw("s3", "shoppers"), s.kw("s3", "tax"), s.kw("s3", "up"), s.kw("s3", "three")
    card = lambda gid, x, icon, t1, t2: f'<div class="ab paper" id="{gid}" style="left:{x}px;top:540px;width:430px;height:270px;text-align:center"><svg width="150" height="130" viewBox="0 0 150 130" style="margin-top:22px">{icon}</svg><div class="big" style="font-size:54px">{t1}</div><div style="font-size:36px;color:#1FA36A">{t2}</div></div>'
    dice = '<rect x="10" y="20" width="84" height="84" rx="16" fill="#D7263D" transform="rotate(-10 52 62)"/><g fill="#fff"><circle cx="32" cy="46" r="8"/><circle cx="54" cy="62" r="8"/><circle cx="74" cy="80" r="8"/></g><rect x="78" y="44" width="62" height="62" rx="12" fill="#0A1F44" transform="rotate(12 109 75)"/><g fill="#fff"><circle cx="98" cy="64" r="6"/><circle cx="120" cy="86" r="6"/></g>'
    bag = '<path d="M28,44 H122 L132,124 H18 Z" fill="#FFB238"/><path d="M52,58 V36 a23,23 0 0 1 46,0 V58" fill="none" stroke="#0A1F44" stroke-width="9"/>' + T(75, 108, 46, "$", "#0A1F44")
    yrs = "".join(f'<g class="bar"><rect x="{170 + i * 190}" y="{1240 - 110 - i * 12}" width="150" height="{110 + i * 12}" rx="12" fill="#3DDC97"/>' + T(245 + i * 190, 1205, 42, f"Yr {i + 1}", "#0A1F44") + "</g>" for i in range(4))
    s.scene("s3", f'<div class="c big sh" style="top:425px;font-size:72px">How Nevada does it</div>' + card("k0", 90, dice, "Casinos", "pay in") + card("k1", 560, bag, "Shoppers", "pay in") + f'<div class="c big sh" id="cp" style="top:865px;font-size:58px">Tax bill on your own home</div><div class="c" id="cq" style="top:960px"><span class="tag" style="background:#1FA36A;font-size:64px;padding:12px 34px;border-radius:20px">Max +3% a year</span></div>' + svg(yrs + '<rect x="130" y="1240" width="820" height="10" rx="5" fill="#fff"/>') + '<div class="c sh" id="cr" style="top:1275px;font-size:34px;font-weight:700">Only for the home you live in. Claim it with the county.</div>')
    s.pop("#k0", ca - .1); s.pop("#k1", sh - .1); s.pop("#cp", ow); s.slam("#cq", th - .15); s.pop("#cr", th + .5); s.fx("ding", ca); s.fx("ding", sh)
    s.add(f"tl.fromTo('.bar',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.3,stagger:.22,ease:'back.out(1.5)'}},{up - .9:.2f});")
    slot(s, "s4", "s4", [s.kw("s4", "twelve"), s.kw("s4", "still"), s.kw("s4", "forty") - .4], s.kw("s4", "free"), s.kw("s4", "blame"), "Blame mortgage rates", p0, p1)
    s.ask("<span style='color:#FFC857'>Las Vegas</span> or<br><span style='color:#FF8A96'>Austin?</span>", "8 cities ranked in the full video:", "Vote below ▼")


# ===================================================== Phoenix: the thermometer
def phx(s):
    d, c = D["phx"], D["chi"]; s.start(.5); m = s.mapend
    col = lambda i, x, k, col_: f'<div class="ab" id="hc{i}" style="left:{x}px;top:400px;width:460px;height:810px"><svg class="full" width="460" height="810">{hut(230, 420, .95, roof=col_)}</svg><div class="ab big sh" style="left:0;right:0;top:20px;text-align:center;font-size:62px">{D[k]["city"]}, {D[k]["st"]}</div><div class="ab big sh" style="left:0;right:0;top:450px;text-align:center;font-size:92px">{usd(D[k]["v"])}</div><div class="ab paper big" id="hp{i}" style="left:20px;right:20px;top:585px;padding:22px 0;text-align:center;font-size:96px;color:{COL["red"]}">{usd(D[k]["tot"])}<div style="font-size:40px;color:#0A1F44">per month</div></div></div>'
    s.scene("s1", col(0, 60, "phx", "#E0703A") + col(1, 560, "chi", "#2B59C3") + f'<div class="c" id="x1" style="top:1215px"><span class="tag" style="background:{COL["hot"]};font-size:56px;padding:14px 34px;border-radius:18px">$61,000 more</span></div><div class="c" id="x2" style="top:1330px"><span class="tag" style="background:#1FA36A;font-size:56px;padding:14px 34px;border-radius:18px">but $12 less a month</span></div>', frm=m)
    s.pop("#hc0", m + .1); s.pop("#hc1", s.kw("s1", "chicago") - .1); s.slam("#x1", s.kw("s1", "more") - .2); s.pop("#hp0", s.kw("s1", "monthly")); s.pop("#hp1", s.kw("s1", "monthly") + .25); s.slam("#x2", s.kw("s1", "twelve") - .1)
    t = s.t("s2"); e = s.e("s2"); hot, cold = s.kw("s2", "burning"), s.kw("s2", "ice")
    th = lambda i, x, f: f'<g><rect x="{x - 62}" y="520" width="124" height="560" rx="62" fill="#fff"/><circle cx="{x}" cy="1120" r="112" fill="#fff"/><rect x="{x - 36}" y="546" width="72" height="560" rx="36" fill="#DCE6F4"/><clipPath id="tc{i}"><rect x="{x - 36}" y="546" width="72" height="620" rx="36"/></clipPath><g clip-path="url(#tc{i})"><rect id="tm{i}" x="{x - 36}" y="546" width="72" height="620" fill="{f}"/></g><circle cx="{x}" cy="1120" r="84" fill="{f}"/>' + "".join(f'<rect x="{x + 74}" y="{580 + q * 56}" width="{44 if q % 2 == 0 else 26}" height="8" rx="4" fill="#fff"/>' for q in range(9)) + "</g>"
    flake = lambda x, y, r: f'<g class="fl" transform="translate({x},{y})">' + "".join(f'<path transform="rotate({a})" d="M0,0 V-{r} M0,-{r * .6:.0f} L-{r * .25:.0f},-{r * .85:.0f} M0,-{r * .6:.0f} L{r * .25:.0f},-{r * .85:.0f}" stroke="#DDF6FF" stroke-width="7" stroke-linecap="round" fill="none"/>' for a in range(0, 360, 60)) + "</g>"
    s.clip("sc_s2", t, e, svg(th(0, 290, "#FF3B2F") + th(1, 770, "#2FB6F0") + flake(930, 700, 60) + flake(610, 640, 46) + flake(950, 960, 44)) + f'<div class="ab big sh" style="left:40px;width:500px;top:395px;text-align:center;font-size:72px;color:#FF9A6B">Summer</div><div class="ab big sh" style="left:520px;width:520px;top:395px;text-align:center;font-size:64px;color:{COL["ice"]}">Property tax</div><div class="ab big sh" id="th0" style="left:40px;width:500px;top:1265px;text-align:center;font-size:110px;color:#FF6B4A">HOT</div><div class="ab big sh" id="th1" style="left:520px;width:520px;top:1280px;text-align:center;white-space:nowrap;font-size:88px;color:{COL["ice"]}">ICE COLD</div>')
    s.ft("#tm0", "y:480", "y:0", hot - .2, 1); s.ft("#tm1", "y:60", "y:500", cold - .2, .9); s.slam("#th0", hot); s.slam("#th1", cold + .05); s.ft(".fl", "opacity:0", "opacity:1,stagger:.1", cold, .3); s.fx("whoosh", t)
    a, b = s.kw("s3", "hundred"), s.kw("s3", "four")
    H = 620; h0 = round(H * d["tax"] / c["tax"])
    s.scene("s3", svg(f'<rect id="b0" x="130" y="{1290 - h0}" width="340" height="{h0}" rx="18" fill="#4CC7F4"/><rect id="b1" x="610" y="{1290 - H}" width="340" height="{H}" rx="18" fill="#FF5468"/><rect x="80" y="1290" width="920" height="10" rx="5" fill="#fff"/>') + f'<div class="c big sh" style="top:400px;font-size:72px">Property tax a month</div><div class="ab big sh" id="v0" style="left:70px;width:460px;top:{1290 - h0 - 150}px;text-align:center;font-size:130px;color:{COL["ice"]}">${d["tax"]}</div><div class="ab big sh" id="v1" style="left:550px;width:460px;top:{1290 - H - 150}px;text-align:center;font-size:130px;color:#FF8A96">${c["tax"]}</div><div class="ab big sh" style="left:70px;width:460px;top:1318px;text-align:center;font-size:60px">Phoenix</div><div class="ab big sh" style="left:550px;width:460px;top:1318px;text-align:center;font-size:60px">Chicago</div>')
    for i, w in ((0, a), (1, b)): s.ft(f"#b{i}", "scaleY:0,transformOrigin:'50% 100%'", "scaleY:1", w - .2, .6, "back.out(1.2)"); s.pop(f"#v{i}", w + .1); s.fx("thud", w)
    st, cm = s.kw("s4", "stop"), s.kw("s4", "compare")
    s.scene("s4", f'<div class="c big sh" style="top:420px;font-size:86px">Pricier house,<br><span style="color:{COL["green"]}">smaller payment</span></div><div class="ab paper" id="r0" style="left:90px;width:900px;top:690px;height:230px;font-size:76px;line-height:230px;padding-left:230px">By price<svg class="ab" style="left:56px;top:50px" width="130" height="130"><circle cx="65" cy="65" r="62" fill="{COL["red"]}"/><path d="M40,40 L90,90 M90,40 L40,90" stroke="#fff" stroke-width="16" stroke-linecap="round"/></svg></div><div class="ab paper" id="r1" style="left:90px;width:900px;top:970px;height:230px;font-size:64px;line-height:1.1;padding:44px 0 0 230px">By the full<br>monthly payment<svg class="ab" style="left:56px;top:50px" width="130" height="130"><circle cx="65" cy="65" r="62" fill="#1FA36A"/><path d="M36,68 L58,90 L96,44" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
    s.slam("#r0", st); s.slam("#r1", cm); s.to("#r0", "opacity:.45", cm, .3)
    s.ask("Property tax:<br><span style='color:#FF8A5A'>hot</span> or <span style='color:#8FE3FF'>cold?</span>", "Not on the list? Tell me your city!", "Comment below ▼")


# ===================================================== Charlotte: the salary you need
def clt(s):
    d = s.d; INC = 86416; need = d["inc"]; s.start(.5); m = s.mapend
    s.scene("s1", f'<div class="c big sh" id="a1" style="top:470px;font-size:92px">Salary you need<br>to buy here?</div><div class="ab paper" id="chk" style="left:80px;width:920px;top:740px;height:420px"><div style="position:absolute;left:44px;top:34px;font-size:44px">PAYCHECK</div><div style="position:absolute;right:44px;top:34px;font-size:44px;color:#6A7A99">per year</div><div class="big" id="rnd" style="position:absolute;left:0;right:0;top:120px;text-align:center;font-size:190px;color:#1FA36A">$??,???</div><svg class="ab" style="left:44px;bottom:36px" width="420" height="80"><path d="M0,44 q30,-40 50,0 t60,-8 t60,6 t70,-12 t90,8" stroke="#2B59C3" stroke-width="6" fill="none"/></svg></div>', frm=m)
    s.pop("#a1", m + .1); s.pop("#chk", s.kw("s1", "earn") - .1)
    s.add(f"{{const el=$('#rnd');const o={{v:0}};tl.to(o,{{v:40,duration:{s.kw('s1', 'guess') - s.kw('s1', 'earn'):.2f},ease:'none',onUpdate:()=>{{const n=Math.floor(o.v);el.textContent=n>=40?'$???,???':'$'+(50+(n*37)%110)+','+String(100+(n*373)%900)}}}},{s.kw('s1', 'earn'):.2f});}}")
    for q in range(12): s.fx("tick", s.kw("s1", "earn") + q * .2)
    s.scene("s2", svg(hut(540, 830, 1.55, roof="#2B59C3", gid="hh")) + f'<div class="c big sh" id="b1" style="top:860px;font-size:170px">{usd(d["v"])}</div><div class="c paper big" id="b2" style="left:130px;right:130px;top:1080px;padding:22px 0 26px;font-size:150px;color:{COL["red"]}">{usd(d["tot"])}<div style="font-size:42px;color:#0A1F44">full payment a month, 20% down</div></div>')
    s.ft("#hh", "opacity:0", "opacity:1", s.t("s2"), .3); s.pop("#b1", s.kw("s2", "three") - .1); s.slam("#b2", s.kw("s2", "twenty", 2) - .2)
    # two stacks of cash on one scale
    Y0 = 1300; px = lambda v: round(v / 1000 * 6.6); hn, hi = px(need), px(INC)
    def stack(gid, x, h, n, c1, c2): return f'<g id="{gid}">' + "".join(f'<g class="{gid}b" transform="translate({x + (i * 37 % 9) - 4},{Y0 - (i + 1) * h / n:.1f})"><rect width="330" height="{h / n - 4:.1f}" rx="7" fill="{c1}"/><rect x="132" width="66" height="{h / n - 4:.1f}" fill="{c2}"/></g>' for i in range(n)) + "</g>"
    tn, ti, gap = s.kw("s3", "hundred"), s.kw("s4", "eighty"), s.kw("s4", "eighteen")
    s.clip("stk", s.t("s3"), s.e("s4"), svg(stack("sn", 130, hn, 26, "#1FA36A", "#FFE08A") + stack("si", 590, hi, 22, "#4C7BD9", "#FFE08A") + f'<rect x="70" y="{Y0}" width="920" height="10" rx="5" fill="#fff"/><g id="gp"><rect x="590" y="{Y0 - hn}" width="330" height="{hn - hi - 6}" rx="10" fill="rgba(215,38,61,.35)" stroke="#FF5468" stroke-width="8" stroke-dasharray="20 14"/></g>')
           + f'<div class="c big sh" id="r28" style="top:385px;font-size:60px">Payment under <span style="color:{COL["gold"]}">28%</span> of income</div><div class="ab big sh" id="ln" style="left:60px;width:470px;top:{Y0 - hn - 140}px;text-align:center;font-size:120px;color:{COL["green"]}">$104K</div><div class="ab big sh" id="li" style="left:570px;width:380px;top:{Y0 - hi + 30}px;text-align:center;font-size:112px">$86K</div><div class="ab big" id="lg" style="left:540px;width:430px;top:{Y0 - hn - 130}px;text-align:center;font-size:72px"><span class="tag" style="font-size:54px;padding:12px 26px">$18K short</span></div><div class="ab big sh" id="tn" style="left:60px;width:470px;top:1325px;text-align:center;font-size:52px">You need</div><div class="ab big sh" id="tt" style="left:530px;width:470px;top:1325px;text-align:center;white-space:nowrap;font-size:48px">Typical household</div>')
    s.pop("#r28", s.kw("s3", "twenty") - .1); s.pop("#tn", s.kw("s3", "need")); s.ft(".snb", "opacity:0", "opacity:1,stagger:.03", tn - .5, .12); s.slam("#ln", tn + .2)
    s.pop("#tt", s.kw("s4", "household")); s.ft(".sib", "opacity:0", "opacity:1,stagger:.03", ti - .5, .12); s.slam("#li", ti); s.ft("#gp", "opacity:0", "opacity:1", gap - .2, .3); s.slam("#lg", gap)
    for q in range(8): s.fx("tick", tn - .5 + q * .1); s.fx("tick", ti - .5 + q * .09)
    s.ask("Could you buy<br>in your city?", "Not on the list? Tell me your city!")


# ===================================================== Denver: hail on the roof
def den(s):
    d = s.d; s.start(.12); m = s.mapend
    house = f'''<g id="dh"><rect x="690" y="880" width="80" height="170" fill="#7A4A3A"/><polygon points="540,820 960,1110 120,1110" fill="#B3122B"/><polygon points="540,820 960,1110 880,1110 540,872" fill="#8F0E22"/>{"".join(f'<path class="dent" d="M{x},{y} l14,-20 l10,18 l20,-6 l-10,22 l16,16 l-24,0 l-6,20 l-14,-18 l-20,4 l12,-18 Z" fill="#2A0710"/>' for x, y in ((420, 990), (600, 960), (300, 1060), (740, 1060), (520, 1070), (640, 1050)))}<rect x="190" y="1108" width="700" height="292" fill="#F4F6FB"/><rect x="470" y="1200" width="140" height="200" fill="#2B59C3"/><rect x="255" y="1180" width="140" height="120" fill="#FFC857"/><rect x="685" y="1180" width="140" height="120" fill="#FFC857"/><path d="M325,1180 V1300 M255,1240 H395 M755,1180 V1300 M685,1240 H825" stroke="#fff" stroke-width="9"/></g>'''
    balls = "".join(f'<circle class="bl" id="bl{i}" r="{18 + i % 3 * 7}" fill="#F4FAFF" stroke="#9DBFE4" stroke-width="5"/>' for i in range(12))
    hits = [(435, 980), (615, 950), (315, 1050), (755, 1050), (535, 1060), (655, 1040)]
    s.clip("dhc", m, s.e("s2"), svg(house + balls))
    s.add("tl.set('.dent',{opacity:0},0);tl.set('.bl',{x:-200,y:-200},0);")
    t0 = s.kw("s1", "ice") - .3; step = (s.e("s2") - t0 - .6) / 12
    for i in range(12):
        x, y = hits[i % 6]; tt = t0 + i * step
        s.add(f"tl.fromTo('#bl{i}',{{x:{x + 60},y:300,opacity:1}},{{x:{x},y:{y},duration:.4,ease:'power2.in'}},{tt:.2f});tl.to('#bl{i}',{{x:{x + (140 if i % 2 else -160)},y:{y - 130},duration:.22,ease:'power2.out'}},{tt + .4:.2f});tl.to('#bl{i}',{{y:1400,opacity:0,duration:.35,ease:'power2.in'}},{tt + .62:.2f});")
        if i < 6: s.add(f"tl.set('.dent:nth-of-type({i + 1})',{{}},0);tl.to(document.querySelectorAll('.dent')[{i}],{{opacity:1,duration:.05}},{tt + .4:.2f});")
        s.fx("thud" if i % 2 == 0 else "tick", tt + .4)
    s.scene("s1", f'<div class="c big sh" id="a1" style="top:440px;font-size:150px">LOOK UP</div><div class="c big sh" id="a2" style="top:620px;font-size:68px;color:{COL["ice"]}">It\'s in your house payment</div>', frm=m)
    s.slam("#a1", max(m, s.kw("s1", "look") - .1)); s.pop("#a2", s.kw("s1", "hiding"))
    s.scene("s2", f'<div class="c big sh" id="b1" style="top:410px;font-size:68px">Home insurance</div><div class="c big sh" id="b2" style="top:490px;font-size:240px;color:{COL["gold"]}">${d["ins"]}</div><div class="c big sh" id="b3" style="top:740px;font-size:56px">a month</div>')
    s.pop("#b1", s.kw("s2", "insurance")); s.slam("#b2", s.kw("s2", "three") - .2); s.pop("#b3", s.kw("s2", "month"))
    s.dim(s.t("s3") - .2, 1); L = D["lv"]
    rows = [("Denver insurance", d["ins"], COL["gold"], "three_", s.t("s3") + .1), ("Denver property tax", d["tax"], "#4C7BD9", "", s.kw("s3", "property")), ("Las Vegas insurance", L["ins"], "#FF5FA8", "", s.kw("s3", "vegas") - .2)]
    s.scene("s3", "".join(f'<div class="ab big sh" id="n{i}" style="left:80px;top:{440 + i * 290}px;font-size:58px">{n}</div><div class="ab" id="w{i}" style="left:80px;top:{520 + i * 290}px;height:140px;width:{round(v / d["ins"] * 900)}px;border-radius:20px;background:{c};overflow:hidden"></div><div class="ab big" id="z{i}" style="left:{110}px;top:{540 + i * 290}px;font-size:92px;color:{"#0A1F44" if i != 1 else "#fff"}">${v}</div>' for i, (n, v, c, _, t) in enumerate(rows)) + f'<div class="ab" id="x3" style="right:60px;top:1110px"><span class="tag" style="font-size:66px;padding:14px 30px;border-radius:20px">{d["ins"] / L["ins"]:.1f}x more</span></div>'.replace("x more", "x"))
    for i, (*_, t) in enumerate(rows): s.pop(f"#n{i}", t); s.ft(f"#w{i}", "scaleX:0,transformOrigin:'0 50%'", "scaleX:1", t + .1, .55); s.pop(f"#z{i}", t + .3); s.fx("whoosh", t)
    s.slam("#x3", s.kw("s3", "vegas") + .5)
    q1, q2 = s.kw("s4", "how"), s.kw("s4", "how", 2)
    s.scene("s4", f'<div class="ab paper" id="cb" style="left:90px;width:900px;top:430px;height:820px"><div class="ab" style="left:320px;top:-34px;width:260px;height:80px;border-radius:20px;background:#8894AB"></div><div class="c" style="top:90px;font-size:62px">Before you offer, ask:</div><div class="ab" id="o1" style="left:60px;right:40px;top:230px"><span class="big" style="position:absolute;left:0;top:0;font-size:150px;color:{COL["red"]}">1</span><div style="margin-left:140px;font-size:80px;line-height:1.08">How old is<br>the roof?</div></div><div class="ab" id="o2" style="left:60px;right:40px;top:500px"><span class="big" style="position:absolute;left:0;top:0;font-size:150px;color:{COL["red"]}">2</span><div style="margin-left:140px;font-size:72px;line-height:1.08;white-space:nowrap">How big is the<br>hail deductible?</div></div></div>')
    s.ft("#cb", "y:900", "y:0", s.t("s4"), .5, "back.out(1.1)"); s.slam("#o1", q1 - .15); s.slam("#o2", q2 - .15); s.fx("whoosh", s.t("s4"))
    s.ask("What's your<br>insurance bill?", "Not on the list? Tell me your city!")


# ===================================================== Austin vs Denver: the tax trade
def stateshape(name, x, y, w, fill, gid):
    p = ST[name]; n = [tuple(map(float, q.split(","))) for q in re.findall(r"-?[\d.]+,-?[\d.]+", p)]
    x0, x1 = min(a for a, _ in n), max(a for a, _ in n); y0, y1 = min(b for _, b in n), max(b for _, b in n); k = w / max(x1 - x0, y1 - y0)
    return f'<g id="{gid}"><g transform="translate({x},{y}) scale({k:.3f}) translate({-(x0 + x1) / 2:.1f},{-(y0 + y1) / 2:.1f})"><path d="{p}" fill="{fill}" stroke="#fff" stroke-width="{7 / k:.2f}" stroke-linejoin="round"/></g></g>'


def aus(s):
    a, b = D["aus"], D["den"]; s.start(.62); m = s.mapend
    half = lambda i, k, x: f'<div class="ab big sh" style="left:{x}px;width:500px;top:{705}px;text-align:center;font-size:64px">{D[k]["city"]}, {D[k]["st"]}</div><div class="ab big sh" id="p{i}" style="left:{x}px;width:500px;top:800px;text-align:center;font-size:88px;color:{COL["green"] if i == 0 else "#fff"}">{usd(D[k]["v"])}</div><div class="ab paper big" id="m{i}" style="left:{x + 30}px;width:440px;top:945px;padding:20px 0 24px;text-align:center;font-size:98px;color:{COL["red"] if i == 0 else "#1FA36A"}">{usd(D[k]["tot"])}<div style="font-size:38px;color:#0A1F44">per month</div></div>'
    s.scene("s1", svg(stateshape("Texas", 290, 560, 270, COL["red"], "tx") + stateshape("Colorado", 790, 560, 270, COL["blue"], "co")) + half(0, "aus", 40) + half(1, "den", 540) + f'<div class="c" id="d1" style="top:1160px"><span class="tag" style="background:#1FA36A;font-size:54px;padding:12px 32px;border-radius:18px">$26,000 cheaper</span></div><div class="c" id="d2" style="top:1280px"><span class="tag" style="font-size:54px;padding:12px 32px;border-radius:18px">+$160 a month</span></div>', frm=m)
    s.ft("#tx", "scale:.3,opacity:0,svgOrigin:'290 560'", "scale:1,opacity:1", m + .1, .4, "back.out(2)"); s.ft("#co", "scale:.3,opacity:0,svgOrigin:'790 560'", "scale:1,opacity:1", m + .3, .4, "back.out(2)")
    s.slam("#d1", s.kw("s1", "cheaper") - .4); s.pop("#p0", s.kw("s1", "home") - .3); s.pop("#p1", s.kw("s1", "home")); s.pop("#m0", s.kw("s1", "payment")); s.pop("#m1", s.kw("s1", "payment") + .2); s.slam("#d2", s.kw("s1", "sixty") - .2)
    # balance: income tax empties, property tax gets heavy
    inc, pt = s.kw("s2", "income"), s.kw("s2", "property")
    pan = lambda gid, x, lab, c, r, txt: f'<g id="{gid}"><path d="M{x},640 L{x - 170},980 M{x},640 L{x + 170},980" stroke="#fff" stroke-width="7"/><path d="M{x - 200},980 H{x + 200} Q{x},1120 {x - 200},980 Z" fill="#FFC857"/><g id="{gid}w"><rect x="{x - r}" y="{980 - r * 1.3:.0f}" width="{2 * r}" height="{r * 1.3:.0f}" rx="22" fill="{c}"/>{T(x, 980 - r * .5, round(r * .52), txt)}</g></g>'
    s.scene("s2", svg(f'<rect x="528" y="610" width="24" height="720" rx="12" fill="#fff"/><rect x="440" y="1315" width="200" height="34" rx="17" fill="#fff"/><g id="beam"><rect x="250" y="628" width="580" height="24" rx="12" fill="#fff"/></g><circle cx="540" cy="640" r="34" fill="#FFC857"/>' + pan("pl", 260, "", "#4C7BD9", 120, "$0") + pan("pr", 820, "", COL["red"], 170, "TAX")) + f'<div class="c big sh" style="top:400px;font-size:74px">The Texas trade</div><div class="ab big sh" id="t1" style="left:20px;width:480px;top:1160px;text-align:center;font-size:52px;color:#9FC0FF">State<br>income tax</div><div class="ab big sh" id="t2" style="left:600px;width:460px;top:1240px;text-align:center;font-size:52px;color:#FF9AA6">Property tax</div>')
    s.ft("#plw", "opacity:0", "opacity:1", inc - .3, .3); s.pop("#t1", inc); s.pop("#t2", pt)
    s.ft("#prw", "y:-700,opacity:0", "y:0,opacity:1", pt - .4, .45, "bounce.out"); s.fx("thud", pt - .05)
    s.to("#beam", "rotation:12,svgOrigin:'540 640'", pt, .7, "elastic.out(1,.5)"); s.to("#pl", "y:-58", pt, .7, "elastic.out(1,.5)"); s.to("#pr", "y:58", pt, .7, "elastic.out(1,.5)")
    w0, w1 = s.kw("s3", "six"), s.kw("s3", "two"); H = 620; h1 = round(H * b["tax"] / a["tax"])
    tow = lambda gid, x, h, c, c2: f'<g id="{gid}"><rect x="{x}" y="{1300 - h}" width="320" height="{h}" rx="10" fill="{c}"/><rect x="{x + 230}" y="{1300 - h}" width="90" height="{h}" fill="{c2}" opacity=".5"/>' + "".join(f'<rect x="{xx}" y="{yy}" width="34" height="38" rx="4" fill="#FFE7A3" opacity=".75"/>' for yy in range(1300 - h + 26, 1250, 62) for xx in range(x + 24, x + 290, 60)) + "</g>"
    s.clip("tw", s.t("s3"), s.e("s3"), svg(tow("u0", 130, H, COL["red"], "#4A0A18") + tow("u1", 620, h1, COL["blue"], "#0A1F44") + '<rect x="70" y="1300" width="930" height="10" rx="5" fill="#fff"/>') + f'<div class="c big sh" style="top:390px;font-size:66px">Property tax a month</div><div class="ab big sh" id="y0" style="left:50px;width:480px;top:{1300 - H - 150}px;text-align:center;font-size:140px;color:#FF8A96">${a["tax"]}</div><div class="ab big sh" id="y1" style="left:540px;width:480px;top:{1300 - h1 - 150}px;text-align:center;font-size:140px;color:#9FC0FF">${b["tax"]}</div><div class="ab big sh" style="left:50px;width:480px;top:1325px;text-align:center;font-size:58px">Austin, TX</div><div class="ab big sh" style="left:540px;width:480px;top:1325px;text-align:center;font-size:58px">Denver, CO</div>')
    for i, w in ((0, w0), (1, w1)): s.ft(f"#u{i}", "scaleY:0,transformOrigin:'50% 100%'", "scaleY:1", w - .3, .6, "back.out(1.2)"); s.pop(f"#y{i}", w); s.fx("thud", w)
    ten, ff = s.kw("s4", "ten"), s.kw("s4", "fifty")
    s.scene("s4", f'<div class="c big sh" style="top:430px;font-size:88px">10 years of<br>property tax</div><div class="c big sh" id="g1" style="top:690px;font-size:240px;color:{COL["gold"]}">$0</div><div class="c big sh" id="g2" style="top:970px;font-size:64px">more in Austin</div>' + "".join(f'<div class="ab" id="yr{i}" style="left:{100 + i % 5 * 180}px;top:{1100 + i // 5 * 130}px;width:160px;height:110px;border-radius:18px;background:{COL["red"]};font-family:Montserrat;font-weight:900;font-size:44px;line-height:110px;text-align:center">Yr {i + 1}</div>' for i in range(10)))
    s.count("#g1", 0, 54000, s.t("s4") + .2, ff + .5 - s.t("s4"), "v=>'$'+(Math.round(v/1000))+'K'"); s.pop("#g2", ff)
    for i in range(10): tt = s.t("s4") + .2 + i * (ff - s.t("s4")) / 10; s.add(f"tl.fromTo('#yr{i}',{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.25}},{tt:.2f});"); s.fx("tick", tt)
    s.fx("ding", ff + .3)
    s.ask("<span style='color:#FF8A96'>Texas</span> or<br><span style='color:#9FC0FF'>Colorado?</span>", "8 cities ranked in the full video:", "Vote below ▼")


# ===================================================== Chicago: the race to the top
def chi(s):
    d = s.d; s.start(.78); m = s.mapend; down = DOWN
    t35, t21, oth = s.kw("s1", "thirty"), s.kw("s1", "twenty"), s.kw("s1", "way")
    ordr = sorted(HOME35, key=lambda r: r[2] / r[1])            # worst first
    cells = "".join(f'<div class="ab" style="left:{85 + i % 5 * 184}px;top:{470 + i // 5 * 118}px;width:172px;height:106px;border-radius:16px;background:#24529C"><div class="full {"dn" if c in DOWN else ""}" id="cc{i}" style="border-radius:16px;background:{"#B3122B" if c in DOWN else ("#1FA36A" if c == "Chicago" else "#24529C")};{"opacity:0" if c in DOWN or c == "Chicago" else ""}"></div><div class="full" style="font-family:Montserrat;font-weight:800;font-size:{22 if len(c) > 10 else 26}px;padding-top:16px;text-align:center;color:#fff">{c}<div style="font-size:36px;font-weight:900">{"▼" if c in DOWN else "=" if c in FLAT else "▲"}</div></div></div>' for i, (c, o, n) in enumerate(ordr))
    s.scene("s1", f'<div class="c big sh" id="a1" style="top:385px;font-size:62px">35 big cities. <span style="color:#FF8A96" id="a21">{len(down)} down.</span></div>' + cells, frm=m)
    s.pop("#a1", m + .1); s.ft("#a21", "opacity:0", "opacity:1", t21, .2); s.add(f"tl.to('.dn',{{opacity:1,duration:.15,stagger:.05}},{t21 - .9:.2f});"); ci = [c for c, *_ in ordr].index("Chicago"); s.add(f"tl.to('#cc{ci}',{{opacity:1,duration:.2}},{oth - .2:.2f});")
    for q in range(10): s.fx("tick", t21 - .9 + q * .1)
    s.fx("ding", oth - .1)
    pick = [next(r for r in ordr if r[0] == c) for c in ("Chicago", "New York", "Milwaukee", "Phoenix", "Austin", "Las Vegas", "Seattle", "Detroit")]
    t = s.t("s2"); bars = ""
    for i, (c, o, n) in enumerate(pick):
        p = (n / o - 1) * 100; w = round(abs(p) * 66); y = 520 + i * 104; x = 500 if p >= 0 else 500 - w
        col_ = COL["gold"] if i == 0 else ("#3DDC97" if p >= 0 else "#E0475C")
        bars += f'<rect class="rb" x="{x}" y="{y}" width="{w}" height="80" rx="12" fill="{col_}" style="transform-origin:500px 0"/>' + T(480 if p >= 0 else 520, y + 54, 42, c, "#fff", "end" if p >= 0 else "start") + (T(500 + w - 16 if w > 180 else 500 + w + 16, y + 56, 46, f"+{p:.1f}%", "#0A1F44" if w > 180 else "#fff", "end" if w > 180 else "start") if p >= 0 else T(x - 12 if w < 300 else x + 16, y + 56, 46 if w < 300 else 46, f"−{abs(p):.1f}%", "#fff", "end" if w < 300 else "start"))
    s.scene("s2", f'<div class="c big sh" style="top:395px;font-size:66px">Home values, one year</div>' + svg(f'<rect x="497" y="505" width="6" height="850" fill="#fff" opacity=".6"/>{bars}'))
    s.add(f"tl.fromTo('.rb',{{scaleX:0}},{{scaleX:1,duration:.6,stagger:.08,ease:'power3.out'}},{t:.2f});"); s.fx("whoosh", t); s.fx("ding", s.kw("s2", "six"))
    s.add(f"tl.fromTo('.rb:first-of-type',{{opacity:1}},{{opacity:1,duration:.1}},{t});")
    # elevator
    o = round(pi(OLDV["chi"] * .8, RATE_OLD)); n = d["loan"]; t2 = s.kw("s3", "jumped"); tt = s.kw("s3", "two")
    sh = '<rect x="300" y="430" width="480" height="930" rx="20" fill="#0E2348" stroke="#8FA6CC" stroke-width="10"/>' + "".join(f'<rect x="300" y="{y}" width="480" height="8" fill="#8FA6CC" opacity=".5"/>' for y in range(615, 1300, 186)) + '<path d="M540,430 V1360" stroke="#8FA6CC" stroke-width="6" opacity=".5"/>'
    s.scene("s3", svg(sh + '<clipPath id="shf"><rect x="300" y="430" width="480" height="930" rx="20"/></clipPath><g clip-path="url(#shf)"><g id="el"><path d="M540,-600 V1050" stroke="#DCE3F0" stroke-width="10"/><rect x="330" y="1050" width="420" height="300" rx="18" fill="#FFC857"/><rect x="352" y="1072" width="376" height="256" rx="10" fill="#fff"/></g></g>') + f'<div class="ab big" id="ev" style="left:352px;width:376px;top:1125px;text-align:center;font-size:104px;color:{COL["red"]}">{usd(o)}</div><div class="ab big" id="ev2" style="left:352px;width:376px;top:1250px;text-align:center;font-size:34px;color:#0A1F44">loan a month</div><div class="c" id="e2" style="top:1040px"><span class="tag" style="font-size:96px;padding:16px 46px;border-radius:24px;box-shadow:0 18px 50px rgba(0,0,0,.6)">+${n - o} a month</span></div>')
    s.fx("whoosh", t2 - .2)
    for q in ("#el", "#ev", "#ev2"): s.to(q, "y:-560", t2 - .1, 1.1, "power2.inOut")
    s.count("#ev", o, n, t2 - .1, 1.1); s.slam("#e2", tt - .1)
    rows = [("den", s.kw("s4", "denver")), ("phx", s.kw("s4", "phoenix")), ("clt", s.kw("s4", "charlotte")), ("chi", s.kw("s4", "three"))]; tax = s.kw("s4", "watch")
    s.scene("s4", '<div class="c big sh" style="top:390px;font-size:70px">Typical home value</div>' + "".join(f'<div class="ab" id="k{i}" style="left:80px;top:{500 + i * 165}px;width:{round(D[k]["v"] / D["den"]["v"] * 920)}px;height:140px;border-radius:22px;background:{COL["gold"] if k == "chi" else "#24529C"};color:{"#0A1F44" if k == "chi" else "#fff"};font-family:Montserrat"><span style="position:absolute;left:30px;top:20px;font-weight:800;font-size:38px">{D[k]["city"]}</span><span style="position:absolute;left:30px;top:60px;font-weight:900;font-size:62px">{usd(D[k]["v"])}</span></div>' for i, (k, _) in enumerate(rows)) + f'<div class="c" id="tx4" style="top:1190px"><span class="tag" style="font-size:54px;padding:18px 34px;border-radius:22px">+ ${d["tax"]}/mo property tax</span></div>')
    for i, (k, w) in enumerate(rows): s.ft(f"#k{i}", "x:-1100", "x:0", w - .25, .45, "power3.out"); s.fx("tick", w)
    s.slam("#tx4", tax)
    s.ask("Still a<br>bargain?", "8 cities ranked in the full video:", "Yes or no? ▼")


# ===================================================== Houston: paid off, but never free
def hou(s):
    d = s.d; yr = d["hid"] * 12
    if s.ver: cine(s, .95)
    else: hou_open(s)
    hou_rest(s, yr)


def hou_open(s):
    s.start(.45); m = s.mapend
    conf = "".join(f'<rect class="cf" x="{(i * 137) % 1080}" y="-60" width="{16 + i % 3 * 6}" height="28" rx="4" fill="{["#FFC857", "#3DDC97", "#FF5468", "#8FE3FF"][i % 4]}" transform="rotate({i * 40} {(i * 137) % 1080} -46)"/>' for i in range(44))
    po, fr = s.kw("s1", "paid"), s.kw("s1", "free"); nq = s.t("s2")
    s.scene("s1", svg(hut(540, 1330, 1.35)) + f'<div class="ab paper" id="mg" style="left:170px;width:740px;top:400px;height:500px;transform:rotate(-2deg)"><div class="c" style="top:40px;font-size:68px">MORTGAGE</div>' + "".join(f'<div class="ab" style="left:60px;top:{150 + i * 56}px;width:{[620, 560, 600, 420][i]}px;height:18px;border-radius:9px;background:#CBD5E6"></div>' for i in range(4)) + f'</div><div class="c" id="stp" style="top:560px"><span class="big" style="display:inline-block;transform:rotate(-11deg);border:14px solid #1FA36A;border-radius:26px;padding:10px 40px;font-size:130px;color:#1FA36A;background:rgba(255,255,255,.92)">PAID OFF!</span></div>' + svg(conf), frm=m)
    s.pop("#mg", m + .05); s.slam("#stp", po); s.add(f"tl.fromTo('.cf',{{y:0}},{{y:2100,duration:2.2,stagger:.04,ease:'power1.in'}},{po + .2:.2f});"); s.fx("ding", fr)
    s.dim(nq - .1, .95)


def hou_rest(s, yr):
    d = s.d
    six = s.kw("s2", "no" if s.ver else "six"); ev = s.kw("s2", "every"); n = 12; ms = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    s.scene("s2", f'<div class="c big sh" id="b0" style="top:{420 if s.ver else 400}px;font-size:{76 if s.ver else 100}px;color:#FF8A96">{"NO MORTGAGE. STILL:" if s.ver else "NOT QUITE"}</div><div class="c big sh" id="b1" style="top:530px;font-size:250px;color:{COL["gold"]}">${d["hid"]}</div><div class="c big sh" id="b2" style="top:810px;font-size:49px">every month, for as long as you own it</div>' + "".join(f'<div class="ab paper" id="mo{i}" style="left:{85 + i % 4 * 232}px;top:{960 + i // 4 * 150}px;width:212px;height:132px;border-radius:18px;overflow:hidden;text-align:center"><div style="background:{COL["red"]};color:#fff;font-size:30px;line-height:44px">{ms[i]}</div><div style="font-weight:900;font-size:54px;line-height:84px">${d["hid"]}</div></div>' for i in range(12)))
    s.slam("#b0", s.t("s2")); s.slam("#b1", six - .1); s.pop("#b2", ev)
    for i in range(12): tt = ev + i * .16; s.add(f"tl.fromTo('#mo{i}',{{opacity:0,rotationX:-90}},{{opacity:1,rotationX:0,duration:.22}},{tt:.2f});"); s.fx("tick", tt)
    a, b, f = s.kw("s3", "three"), s.kw("s3", "three", 2), s.kw("s3", "flood")
    k = 1.0; h1, h2 = round(d["tax"] * k), round(d["ins"] * k); y2 = 1180 - h1 - h2
    s.scene("s3", f'<div class="ab" id="f1" style="left:80px;width:920px;top:{1190 - h1}px;height:{h1}px;border-radius:24px;background:{COL["red"]}"><div class="ab big" style="left:50px;top:40px;font-size:62px">Property<br>tax</div><div class="ab big" style="right:50px;top:{h1 // 2 - 84}px;font-size:160px">${d["tax"]}</div></div><div class="ab" id="f2" style="left:80px;width:920px;top:{y2}px;height:{h2}px;border-radius:24px;background:{COL["amber"]};color:#0A1F44"><div class="ab big" style="left:50px;top:50px;font-size:62px">Home<br>insurance</div><div class="ab big" style="left:50px;bottom:40px;font-size:40px">hurricane country</div><div class="ab big" style="right:50px;top:{h2 // 2 - 84}px;font-size:160px">${d["ins"]}</div></div><div class="c" id="fl" style="top:1225px"><span class="tag" style="background:#1B6FB5;border:5px solid #fff;font-size:48px;padding:16px 32px;border-radius:20px">+ flood insurance is extra</span></div><svg class="ab" id="wv" style="left:0;top:1350px" width="1080" height="560"><path d="M-200,40 {"".join("q40,-36 80,0 t80,0 " for _ in range(10))} V560 H-200 Z" fill="#1B6FB5" opacity=".75"/></svg>')
    s.ft("#f1", "y:-900,opacity:0", "y:0,opacity:1", a - .3, .45, "bounce.out"); s.ft("#f2", "y:-900,opacity:0", "y:0,opacity:1", b - .3, .45, "bounce.out"); s.fx("thud", a); s.fx("thud", b)
    s.slam("#fl", f - .1); s.ft("#wv", "y:600", "y:0", f - .2, .8); s.ft("#wv path", "x:0", "x:160", f - .2, 4, "none")
    e8, fi = s.kw("s4", "eighty"), s.kw("s4", "file")
    s.scene("s4", f'<div class="c big sh" id="g0" style="top:400px;font-size:70px">On a house you own:</div><div class="c big sh" id="g1" style="top:490px;font-size:220px;color:{COL["gold"]}">$0</div><div class="c big sh" style="top:725px;font-size:62px">a year</div><div class="ab paper" id="g3" style="left:80px;width:920px;top:850px;height:440px"><div class="ab" style="left:0;right:0;top:0;height:110px;border-radius:34px 34px 0 0;background:#1FA36A;color:#fff;text-align:center;font-size:58px;line-height:110px">Free fix in Texas</div><div class="c" style="top:150px;font-size:74px;line-height:1.1">File your homestead<br>exemption</div><div class="c" style="top:345px;font-size:46px;color:#1FA36A">✓ free &nbsp; ✓ cuts your tax</div></div>')
    s.count("#g1", 0, round(yr, -2), e8 - .1, .8); s.ft("#g3", "y:900", "y:0", fi - .4, .5, "back.out(1.1)"); s.fx("whoosh", fi - .4); s.fx("ding", s.kw("s4", "free"))
    s.ask("What's your<br>hidden bill?", "Not on the list? Tell me your city!")


# ===================================================== Oklahoma City: the tornado takes your $100
def okc(s):
    d = s.d; ins, tax = round(d["ins"] / d["tot"] * 100), round(d["tax"] / d["tot"] * 100)
    if s.ver: cine(s, DIM2["okc"])
    else:
        s.start(.15); m = s.mapend
        tor = "".join(f'<ellipse class="tv" id="tv{i}" cx="540" cy="{470 + i * 37}" rx="{max(26, 330 - i * 13.5):.0f}" ry="{max(14, 54 - i * 1.6):.0f}" fill="{["#39484A", "#566968", "#2C393C"][i % 3]}" opacity=".95"/>' for i in range(24))
        u = s.kw("s1", "until")
        s.scene("s1", svg(hut(540, 1380, 1.4, gid="oh")) + f'<div class="c big sh" id="a1" style="top:470px;font-size:72px">A typical home</div><div class="c big sh" id="a2" style="top:560px;font-size:210px;color:{COL["green"]}">{usd(d["v"])}</div><div class="c" id="a3" style="top:810px"><span class="tag" style="background:#1FA36A;font-size:74px;padding:14px 40px;border-radius:20px">A steal?</span></div>' + svg(f'<g id="tor">{tor}</g>'), frm=m)
        s.pop("#a1", m + .1); s.slam("#a2", s.kw("s1", "two") - .1); s.slam("#a3", s.kw("s1", "steal") - .1)
        s.ft("#tor", "x:-1100", "x:0", u - .1, 1.1); s.fx("whoosh", u); s.fx("whoosh", u + .5); hit = u + .9
        s.add(f"tl.to('#oh',{{rotation:540,y:-900,scale:.2,transformOrigin:'50% 50%',duration:1.3,ease:'power1.in'}},{hit:.2f});tl.to(['#a1','#a2','#a3'],{{rotation:-30,x:700,y:-400,opacity:0,duration:.8,stagger:.1,ease:'power2.in'}},{hit - .2:.2f});")
        for i in range(24): s.add(f"tl.fromTo('#tv{i}',{{x:{-14 - i * 1.3:.0f}}},{{x:{14 + i * 1.3:.0f},duration:.3,yoyo:true,repeat:14,ease:'sine.inOut'}},{u - .1 + i * .03:.2f});")
    # the $100 note in three strips (our own plain design)
    X, W, Y, H = 60, 960, 560, 400; w1, w2, w3 = W * (100 - ins - tax) / 100, W * ins / 100, W * tax / 100
    note = lambda: f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="26" fill="#BFE3C8"/><rect x="{X + 22}" y="{Y + 22}" width="{W - 44}" height="{H - 44}" rx="16" fill="none" stroke="#2B7A4B" stroke-width="8"/><circle cx="{X + W / 2}" cy="{Y + H / 2}" r="130" fill="#8CCB9C"/>' + T(X + W / 2, Y + H / 2 + 52, 150, "$100", "#14522E") + T(X + 110, Y + 110, 64, "100", "#14522E") + T(X + W - 110, Y + H - 62, 64, "100", "#14522E")
    cuts = [(X, w1), (X + w1, w2), (X + w1 + w2, w3)]
    strips = "".join(f'<g id="st{i}"><clipPath id="sk{i}"><rect x="{x:.1f}" y="{Y}" width="{w:.1f}" height="{H}"/></clipPath><g clip-path="url(#sk{i})">{note()}<rect class="tint" x="{x:.1f}" y="{Y}" width="{w:.1f}" height="{H}" fill="{c}" opacity="0" id="ti{i}"/></g></g>' for i, ((x, w), c) in enumerate(zip(cuts, (COL["blue"], COL["amber"], COL["red"]))))
    ft, th, tw = s.kw("s2", "forty"), s.t("s3"), s.kw("s3", "twelve")
    s.dim(s.t("s2") - .1, .9)
    lab = lambda i, x, w, v, n, c, fs: f'<div class="ab big sh" id="la{i}" style="left:{x}px;width:{w}px;top:1040px;text-align:center;font-size:{fs}px;color:{c}">${v}<div style="font-size:42px;color:#fff">{n}</div></div>'
    s.clip("bill", s.t("s2"), s.e("s3"), svg(strips) + f'<div class="c big sh" style="top:410px;font-size:70px">Every $100 you pay</div>' + lab(0, 60, 540, 100 - ins - tax, "your loan", "#9FC0FF", 130) + lab(1, 610, 250, ins, "insurance", COL["amber"], 108) + lab(2, 850, 210, tax, "tax", "#FF8A96", 108) + f'<div class="c" id="b42" style="top:1235px"><span class="tag" style="font-size:72px;padding:16px 38px;border-radius:22px">$42 never touches the loan</span></div>'.replace("font-size:72px", "font-size:52px"))
    s.ft("#st0", "y:-500", "y:0", s.t("s2"), .4, "back.out(1.3)"); s.ft("#st1", "y:-500", "y:0", s.t("s2"), .4, "back.out(1.3)"); s.ft("#st2", "y:-500", "y:0", s.t("s2"), .4, "back.out(1.3)"); s.fx("whoosh", s.t("s2"))
    s.slam("#b42", ft - .1); s.to("#st1", "x:12,y:30,rotation:3,transformOrigin:'0% 0%'", ft, .4, "back.out(2)"); s.to("#st2", "x:20,y:-26,rotation:-4,transformOrigin:'0% 100%'", ft, .4, "back.out(2)")
    for i, w in ((0, s.kw("s2", "loan")), (1, th), (2, tw)): s.to(f"#ti{i}", "opacity:.55", w, .3); s.pop(f"#la{i}", w); s.fx("tick", w)
    if s.ver == "-v3":
        s.clip("lvb", s.kw("s2", "vegas"), s.e("s2"), f'<div class="c" id="lv12" style="top:1365px"><span class="tag" style="background:#1FA36A;font-size:52px;padding:14px 34px;border-radius:22px">Las Vegas: only ${D["lv"]["pct"]}</span></div>'); s.slam("#lv12", s.kw("s2", "twelve") - .15)
        pw = s.kw("s4", "full"); s.clip("pay", pw - .1, s.kw("s4", "quote") - .15, f'<div class="c" id="pf" style="top:1250px"><div class="paper" style="margin:0 60px;padding:16px 0 20px;font-size:40px">Full payment a month<div class="big" style="font-size:52px;white-space:nowrap"><span style="color:#1FA36A">{usd(d["tot"])}</span> OKC &nbsp;vs&nbsp; <span style="color:{COL["red"]}">{usd(D["lv"]["tot"])}</span> Vegas</div></div></div>'); s.pop("#pf", pw)
    l, half, q = s.kw("s4", "five"), s.kw("s4", "half"), s.kw("s4", "quote"); HH = 560; hi = round(HH * d["ins"] / d["loan"])
    s.scene("s4", svg(f'<rect id="j0" x="130" y="{1130 - HH}" width="340" height="{HH}" rx="18" fill="{COL["blue"]}"/><rect id="j1" x="610" y="{1130 - hi}" width="340" height="{hi}" rx="18" fill="{COL["amber"]}"/><path id="hl" d="M110,{1130 - HH / 2} H970" stroke="#fff" stroke-width="7" stroke-dasharray="22 16"/><rect x="80" y="1130" width="920" height="10" rx="5" fill="#fff"/>')
            + f'<div class="ab big sh" id="i0" style="left:80px;width:440px;top:{1130 - HH + 30}px;text-align:center;font-size:104px">{usd(d["loan"])}</div><div class="ab big sh" id="i1" style="left:560px;width:440px;top:{1130 - hi - 190}px;text-align:center;font-size:150px;color:{COL["amber"]}">${d["ins"]}</div><div class="ab big sh" style="left:80px;width:440px;top:1155px;text-align:center;font-size:54px">Loan</div><div class="ab big sh" style="left:560px;width:440px;top:1155px;text-align:center;font-size:54px">Insurance</div><div class="c big sh" style="top:410px;font-size:70px">A month in Oklahoma City</div><div class="c" id="qt" style="top:1270px"><span class="tag" style="background:#1FA36A;font-size:60px;padding:16px 38px;border-radius:22px">Get the quote first ✓</span></div>')
    s.ft("#j0", "scaleY:0,transformOrigin:'50% 100%'", "scaleY:1", s.t("s4") + .1, .5); s.pop("#i0", s.t("s4") + .3); s.ft("#j1", "scaleY:0,transformOrigin:'50% 100%'", "scaleY:1", l - .3, .6, "back.out(1.2)"); s.slam("#i1", l - .1); s.ft("#hl", "opacity:0", "opacity:1", half - .1, .3); s.slam("#qt", q - .1)
    if s.ver == "-v3": return s.ask("<span style='color:#FFC857'>Oklahoma</span> or<br><span style='color:#9FC0FF'>Nevada?</span>", "8 cities ranked in the full video:", "Vote below ▼")
    s.ask("Can your city<br>beat that?", "Not on the list? Tell me your city!")


CITY = dict(lv=lv, phx=phx, clt=clt, den=den, aus=aus, chi=chi, hou=hou, okc=okc)
if __name__ == "__main__":
    for a in sys.argv[1:] or CITY:          # "hou-v2" builds the new-opening version
        k, _, v = a.partition("-"); s = Short(k, v and "-" + v); CITY[k](s); s.save()
