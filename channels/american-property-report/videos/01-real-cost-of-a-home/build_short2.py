"""$410K Short, version 2: one cinematic picture (a house over a money pit) and a camera that goes under the house.
Writes short2/ (the video), thumb-short2/ (Short cover) and thumb-c/ (long video thumbnail)."""
import sys, pathlib, subprocess, re
H = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in H.parents if (p / "tools").is_dir()) / "tools"
sys.path.insert(0, str(TOOLS))
from common import load, kw, captions, page, GAP

R = H / "short2"
sc, T = load(R / "assets/vo/timings.json"); S = {s["id"]: s for s in sc}
subprocess.run([sys.executable, str(TOOLS / "sfx.py"), str(R / "assets/sfx"), str(T)], check=True)
t = lambda i: S[i]["start"]
CSS = """#grid,.stripe{display:none}#root{background:#020818}.ab{position:absolute}.full{position:absolute;inset:0}
.f{font-family:Montserrat;font-weight:900;line-height:1;text-align:center;left:0;right:0;white-space:nowrap;letter-spacing:-.03em}
.o{paint-order:stroke fill;-webkit-text-stroke:24px #060B1E;filter:drop-shadow(0 14px 22px rgba(0,0,0,.8))}
.sign{display:inline-block;background:#0B6B45;border:8px solid #fff;border-radius:26px;box-shadow:0 0 0 8px #0B6B45,0 18px 40px rgba(0,0,0,.7);padding:14px 38px 16px;color:#fff;letter-spacing:0}
.stamp{display:inline-block;background:#E01630;border:11px solid #fff;border-radius:26px;padding:18px 42px;color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.75);transform:rotate(-5deg)}
.x{position:absolute;left:-4%;width:108%;top:44%;height:20px;border-radius:10px;background:#FF2B3F;transform:rotate(-7deg);box-shadow:0 0 0 5px #060B1E}
.pic{background:url(assets/bg.png) center/cover;filter:saturate(1.2) contrast(1.08)}
.row{position:absolute;left:90px;width:900px;height:150px;border-radius:30px;background:rgba(6,11,30,.86);border:4px solid #FF7A3D;display:flex;align-items:center;justify-content:space-between;padding:0 46px;font-family:Montserrat;font-weight:900;font-size:60px;box-shadow:0 16px 40px rgba(0,0,0,.6)}
.row b{color:#FFD21F;font-size:88px}
.bill{position:absolute;width:96px;height:38px;background:url(assets/bill.png) center/100% 100%;left:0;top:0}
.cap{text-shadow:0 4px 16px rgba(5,10,35,.95),0 0 4px rgba(5,10,35,.9);color:rgba(255,255,255,.9)!important}
.note{left:40px;right:40px;top:1850px;text-align:center;font-size:25px;font-weight:600;color:#C9D6EA;text-shadow:0 2px 8px #000}"""
HOOK = '''<div class="ab f" style="top:185px"><span class="sign" style="font-size:62px">TYPICAL $410K U.S. HOME</span></div>
<div class="ab f" id="h1" style="top:345px;font-size:150px;color:#fff"><span style="position:relative;display:inline-block"><span class="o">$2,507</span><i class="x"></i></span></div>
<div class="ab f o" id="h2" style="top:500px;font-size:265px;letter-spacing:-.03em;color:#FFD21F">$3,518</div>
<div class="ab f" id="h3" style="top:1225px"><span class="stamp" style="font-size:88px">+$1,011 HIDDEN!</span></div>'''
SHADE = '<div class="full" style="background:linear-gradient(rgba(2,8,24,.7),rgba(2,8,24,.3) 38%,rgba(2,8,24,0) 46%,rgba(2,8,24,0) 72%,rgba(2,8,24,.75))"></div>'
body, js, fx = [], [], []


def clip(cid, a, b, inner, out=True):
    body.append(f'<div class="clip" id="{cid}" data-start="{a:.2f}" data-duration="{b - a:.2f}">{inner}</div>')
    if out: js.append(f"tl.to('#{cid}',{{opacity:0,duration:.2}},{b - .2:.2f});")


def cam(a, d, z, y, ease="power2.inOut"): js.append(f"tl.to('#cam',{{scale:{z},y:{y},duration:{d},ease:'{ease}'}},{a:.2f});")
def slam(sel, a): js.append(f"tl.fromTo('{sel}',{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.28,ease:'power4.in'}},{a:.2f});"); fx.append(("thud", a + .24))


# falling money: a set of bills that loop down the hole for the whole video (inside the camera, so they move with the picture)
bills = []
for i in range(16):
    x, d, off = 380 + (i * 97) % 330, 1.9 + (i * 7 % 9) * .13, (i * 37 % 100) / 100
    bills.append(f'<div class="bill" id="m{i}"></div>')
    js.append(f"(()=>{{const e=$('#m{i}');const o={{p:0}};const put=()=>{{const k=(o.p*{T / d:.3f}+{off})%1;gsap.set(e,{{x:{x}+({540 - x - 43})*k*.5+Math.sin(k*9+{i})*26,y:1150+k*k*520,rotation:{i * 47}+k*400,rotationX:{i * 31}+k*520,scale:1-.45*k,opacity:k<.08?k/.08:k>.8?(1-k)/.2:1}})}};put();tl.to(o,{{p:1,duration:{T},ease:'none',onUpdate:put}},0)}})();")
body.append(f'<div class="clip" id="stage" data-start="0" data-duration="{T}"><div class="full" id="cam"><div class="full pic"></div>{"".join(bills)}</div>{SHADE}<div class="full" id="dim" style="background:rgba(2,6,20,.5);opacity:0"></div><div class="full" id="fl" style="background:#FFE3C4;opacity:0"></div></div>')

# 1. hook: the cover, live from frame 0
clip("s1", 0, t("s2"), HOOK)
a, b, c = kw(S["s1"], "twentyfive"), kw(S["s1"], "thirtyfive"), kw(S["s1"], "extra")
js.append(f"gsap.set('#cam',{{scale:1.02}});tl.fromTo('#h2',{{scale:1.12}},{{scale:1,duration:.3,ease:'power3.out'}},0);")
cam(.01, t("s2") - .3, 1.16, 20, "none"); fx.append(("whoosh", 0))
for sel, w in (("#h1", a), ("#h2", b), ("#h3", c)):
    js.append(f"tl.to('{sel}',{{scale:1.12,duration:.13,yoyo:true,repeat:3}},{w:.2f});"); fx.append(("thud", w))
for w in (.03, b): js.append(f"tl.fromTo('#fl',{{opacity:.35}},{{opacity:0,duration:.35,immediateRender:false}},{w:.2f});")

# 2. the house and the loan
s = S["s2"]
clip("s2", t("s2"), t("s3"), '''<div class="ab f o" id="p1" style="top:190px;font-size:190px;color:#fff">$410,000</div>
<div class="ab f" id="p2" style="top:400px"><span class="sign" style="font-size:70px">10% DOWN</span></div>
<div class="ab f" id="p3" style="top:1215px"><span class="stamp" style="background:#0A1F44;transform:none;font-size:62px;line-height:1.1">LOAN ONLY<br><b style="font-size:150px;color:#FFD21F">$2,507</b></span></div>''')
cam(t("s2") - .3, 1.0, 1.4, 20); fx.append(("whoosh", t("s2") - .3))
slam("#p1", kw(s, "four")); slam("#p2", kw(s, "ten", 2)); slam("#p3", kw(s, "loan"))

# 3. go under the house: four costs fall in, the total climbs
s = S["s3"]
rows = [("PROPERTY TAX", 307, kw(s, "property")), ("INSURANCE", 208, kw(s, "insurance")), ("PMI*", 154, kw(s, "mortgage")), ("REPAIRS", 342, kw(s, "repairs"))]
assert sum(r[1] for r in rows) == 1011 and 2507 + 1011 == 3518 and 1011 * 12 == 12132
clip("s3", t("s3"), t("s4"), '<div class="ab f o" id="tot" style="top:200px;font-size:230px;color:#FFD21F">$2,507</div><div class="ab f" style="top:455px;font-size:50px;letter-spacing:.02em;color:#fff;text-shadow:0 4px 14px #000">REAL COST A MONTH</div>'
     + "".join(f'<div class="row" id="r{i}" style="top:{580 + i * 172}px"><span>{n}</span><b>+${v}</b></div>' for i, (n, v, _) in enumerate(rows)))
cam(t("s3"), 1.4, 1.5, -478); fx.append(("whoosh", t("s3")))
js.append(f"tl.to('#dim',{{opacity:1,duration:.5}},{t('s3') + .9:.2f});tl.to('#dim',{{opacity:0,duration:.4}},{t('s4') - .2:.2f});")
tot = 2507
for i, (_, v, w) in enumerate(rows):
    js.append(f"tl.fromTo('#r{i}',{{opacity:0,y:520,rotation:-5,scale:.6}},{{opacity:1,y:0,rotation:0,scale:1,duration:.45,ease:'back.out(1.5)'}},{w:.2f});(()=>{{const o={{v:{tot}}};tl.to(o,{{v:{tot + v},duration:.6,onUpdate:()=>{{if(tl.time()>={w + .4:.2f})$('#tot').textContent=usd(o.v)}}}},{w + .4:.2f})}})();")
    fx.append(("thud", w + .2)); tot += v

# 4. pull back out
s = S["s4"]
clip("s4", t("s4"), t("s5"), '''<div class="ab f o" id="e1" style="top:210px;font-size:270px;letter-spacing:-.05em;color:#FFD21F">+$1,011</div>
<div class="ab f o" id="e2" style="top:505px;font-size:104px;color:#fff">EVERY MONTH</div>
<div class="ab f" id="e3" style="top:1225px"><span class="stamp" style="font-size:104px">$12,132 A YEAR</span></div>''')
cam(t("s4") - .3, 1.0, 1.06, 0); fx.append(("whoosh", t("s4") - .3))
slam("#e1", kw(s, "one")); slam("#e2", kw(s, "every")); slam("#e3", kw(s, "twelve"))

# 5. the question
clip("s5", t("s5"), T, '''<div class="ab f o" id="q1" style="top:200px;font-size:120px;line-height:1.08;color:#fff">WHAT'S <span style="color:#FFD21F">YOUR</span><br>REAL NUMBER?</div>
<div class="ab f" id="q2" style="top:540px"><span class="sign" style="font-size:58px">COMMENT YOUR STATE ▼</span></div>''', False)
js.append(f"pop('#q1',{t('s5') + .05:.2f});pop('#q2',{kw(S['s5'], 'state') - .2:.2f});"); cam(t("s5"), T - t("s5"), 1.16, 20, "none")
fx.append(("ding", kw(S["s5"], "state")))

for x in sc: body.append(f'<audio id="vo_{x["id"]}" src="assets/vo/{x["file"]}" data-start="{x["start"]}" data-duration="{x["duration"]}" data-volume="1"></audio>')
body.append(f'<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{T}" data-volume="1"></audio>')
for i, (n, w) in enumerate(fx): body.append(f'<audio id="fx{i}" src="assets/sfx/{n}.wav" data-start="{max(0, w):.2f}" data-duration="1.2" data-volume="1"></audio>')
h, j = captions(sc, 3, 1520, 72, 23); body.append(h); js.append(j)
body.append('<div class="brand" style="left:0;right:0;text-align:center;top:118px;font-size:30px;color:#fff;text-shadow:0 2px 8px #000">The American <b style="color:#FF8A96">Property</b> Report</div>')
body.append('<div class="ab note">Estimates. 10% down, 30 years at 7.21% (Dec 3, 2026). *Mortgage insurance</div>')
html = "\n".join(body); ids = re.findall(r'\bid="([^"]+)"', html); assert len(ids) == len(set(ids))
(R / "index.html").write_text(page(1080, 1920, T, html, "\n".join(js), CSS))

(H / "thumb-short2/index.html").write_text(page(1080, 1920, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1"><div class="full pic"></div>{SHADE}{HOOK}</div>', "", CSS))
L = '''<div class="full pic"></div><div class="full" style="background:linear-gradient(90deg,rgba(2,8,24,.6),rgba(2,8,24,.3) 50%,rgba(2,8,24,0) 64%)"></div>
<div class="ab f" style="left:70px;right:auto;top:62px"><span class="sign" style="font-size:84px">$410K U.S. HOME</span></div>
<div class="ab f" style="left:80px;right:auto;top:268px;font-size:200px;color:#fff"><span style="position:relative;display:inline-block"><span class="o">$2,507</span><i class="x"></i></span></div>
<div class="ab f o" style="left:66px;right:auto;top:470px;font-size:325px;letter-spacing:-.035em;color:#FFD21F">$3,518</div>
<div class="ab f" style="left:80px;right:auto;top:850px"><span class="stamp" style="font-size:104px;transform:rotate(-3deg)">+$1,011 HIDDEN!</span></div>'''
(H / "thumb-c/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{L}</div>', "", CSS))
print("ok", T, {k: round(t(k), 2) for k in S})
