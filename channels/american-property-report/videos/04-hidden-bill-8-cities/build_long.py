"""Long video (1920x1080): "The Hidden Bill". Eight U.S. cities ranked by how much of the monthly
house payment is property tax + insurance. Every chapter opens on the map with the city and state name."""
import sys, pathlib, subprocess, re
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"
sys.path.insert(0, str(TOOLS))
from common import load, kw, captions, page, GAP
import house, art

ROOT = HERE / "long"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}

# ================= numbers (sources and working: exports/UPLOAD-KIT.md)
RATE, RATE_OLD = 7.15, 6.21
pi = lambda loan, r=RATE: loan * (r / 1200) / (1 - (1 + r / 1200) ** -360)
INS = 2104 / 2628      # LendingTree city rates are for $400K dwelling cover; scaled to $300K with its own national figures
aus_tax = lambda v: (.9184 * (v - 140000) + (.579948 + .386210 + .132863) * .8 * v + .103643 * v) / 100
hou_tax = lambda v: (.8421 * (v - 140000) + (.51919 + .4175 + .05266 + .19528 + .00603 + .098802 + .004797) * .8 * v) / 100
okc_tax = lambda v: (v * .11 - 1000) * .12290
acs = lambda bill, val: (lambda v: v * bill / val)     # Census ACS 2024: median tax bill / median value
CITY = {  # id: city, state, full state, lon, lat, value (Zillow, Nov 2026), yearly tax, yearly insurance at $400K cover
    "lv": ("Las Vegas", "NV", "Nevada", -115.14, 36.17, 409479, acs(2229, 458300), 1918),
    "phx": ("Phoenix", "AZ", "Arizona", -112.07, 33.45, 397796, acs(1816, 454900), 2700),
    "clt": ("Charlotte", "NC", "North Carolina", -80.84, 35.23, 382689, acs(2975, 431900), 2071),
    "den": ("Denver", "CO", "Colorado", -104.99, 39.74, 509559, acs(3071, 636400), 5187),
    "aus": ("Austin", "TX", "Texas", -97.74, 30.27, 483245, aus_tax, 2904),
    "chi": ("Chicago", "IL", "Illinois", -87.65, 41.85, 336790, acs(5152, 341200), 3436),
    "hou": ("Houston", "TX", "Texas", -95.37, 29.76, 256081, hou_tax, 5714),
    "okc": ("Oklahoma City", "OK", "Oklahoma", -97.52, 35.47, 202191, okc_tax, 8366)}
D = {}
for k, (c, st, full, lon, lat, v, tax, ins) in CITY.items():
    l, t, i = round(pi(v * .8)), round(tax(v) / 12), round(ins * INS / 12)
    D[k] = dict(city=c, st=st, full=full, xy=art.project(lon, lat), v=v, loan=l, tax=t, ins=i, hid=t + i, tot=l + t + i, pct=round((t + i) / (l + t + i) * 100), inc=round((l + t + i) * 12 / .28, -3))
    if __name__ == "__main__": print(f"{c:14s} {v:>8,} loan {l:,} tax {t} ins {i} total {l + t + i:,} hidden {t + i} = {D[k]['pct']}%  income {D[k]['inc']:,.0f}")
order = list(CITY)
# every spoken claim, checked
assert [D[k]["pct"] for k in order] == sorted(D[k]["pct"] for k in order)
assert D["lv"]["tot"] - D["chi"]["tot"] == 34 and round((D["lv"]["v"] - D["chi"]["v"]) / 1000) == 73
assert D["lv"]["hid"] == 294 and D["lv"]["pct"] == 12 and abs(D["phx"]["tot"] - 2460) < 8 and abs(D["phx"]["tax"] - 130) < 5
assert abs(D["clt"]["inc"] - 104000) < 600 and D["chi"]["tot"] > D["clt"]["tot"] and round((D["clt"]["v"] - D["chi"]["v"]) / 1000) == 46
assert D["den"]["ins"] > D["den"]["tax"] and round((D["den"]["v"] - D["aus"]["v"]) / 1000) == 26 and abs(D["aus"]["tot"] - D["den"]["tot"] - 160) < 4
assert D["chi"]["pct"] > 25 and D["hou"]["pct"] == 33 and abs(D["hou"]["hid"] - 690) < 10 and D["okc"]["pct"] == 42 and abs(D["okc"]["ins"] - 560) < 5
assert {"chi", "hou", "okc"} == set(sorted(order, key=lambda k: D[k]["v"])[:3])
usd = lambda v: f"${v:,.0f}"
SHORT = lambda k: f"{D[k]['city']}, {D[k]['st']}"

CSS = """
.full{position:absolute;inset:0}.ab{position:absolute}
.sh{text-shadow:0 4px 18px rgba(4,8,28,.85)}
.sign{position:absolute;background:#0B6B45;border:8px solid #fff;border-radius:30px;box-shadow:0 0 0 8px #0B6B45,0 26px 60px rgba(0,0,0,.5);color:#fff;font-family:Montserrat;text-align:center;white-space:nowrap;padding:22px 60px 26px}
.sign .n{font-weight:900;font-size:150px;line-height:1.02;letter-spacing:-.02em}.sign .s{font-weight:800;font-size:66px;letter-spacing:.14em;text-transform:uppercase;color:#FFE08A}
.sign .x{position:absolute;right:30px;top:-84px;background:#0B6B45;border:7px solid #fff;border-radius:18px;padding:6px 30px;font-weight:900;font-size:48px}
.blk{position:absolute;left:1180px;width:250px;border-radius:6px;overflow:hidden;box-shadow:0 12px 30px rgba(0,0,0,.4)}
.lb{position:absolute;left:1476px;font-family:Montserrat;font-weight:800;font-size:34px;line-height:1.08;white-space:nowrap}.lb b{display:block;font-weight:900;font-size:62px;line-height:1.02;color:#fff}
.note{position:absolute;left:56px;top:1036px;font-size:21px;font-weight:600;color:#B9C7DE}
.cmp{position:absolute;left:655px;width:490px;white-space:nowrap;top:265px;background:#fff;color:#0A1F44;border-radius:26px;padding:22px 30px;font-family:Montserrat;font-weight:800;font-size:34px;box-shadow:0 20px 50px rgba(0,0,0,.45);text-align:center;line-height:1.25}
.cmp b{font-weight:900;font-size:58px}
.cap{text-shadow:0 4px 14px rgba(5,10,35,.95),0 0 4px rgba(5,10,35,.9);color:rgba(255,255,255,.8)!important}
.tile{position:absolute;width:252px;height:104px;border-radius:14px;background:#17386F;display:flex;flex-direction:column;justify-content:center;align-items:center;font-family:Montserrat;font-weight:800;font-size:25px}
.tile i{position:absolute;inset:0;border-radius:14px;display:flex;flex-direction:column;justify-content:center;align-items:center;font-style:normal}.tile b{font-size:34px;font-weight:900}
.step{position:absolute;top:300px;width:540px;height:520px;background:#fff;border-radius:34px;color:#0A1F44;text-align:center;font-family:Montserrat;box-shadow:0 24px 60px rgba(0,0,0,.45)}
"""
body, js, sfx = [], [], []
add = js.append


def clip(cid, t, e, inner, fadeout=True):
    body.append(f'<div class="clip" id="{cid}" data-start="{t:.2f}" data-duration="{e - t:.2f}">{inner}</div>')
    if fadeout: add(f"tl.to('#{cid}',{{opacity:0,duration:.25}},{e - .25:.2f});")


def slam(sel, t, big=2):
    add(f"tl.fromTo('{sel}',{{opacity:0,scale:{big}}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{t:.2f});"); sfx.append(("thud", t + .26))


def svg(inner, extra=""):
    return f'<svg class="full" width="1920" height="1080" viewBox="0 0 1920 1080" {extra}>{inner}</svg>'


def end(k): return S[k]["start"] + S[k]["duration"] + GAP


# ================= the map: one camera that travels from city to city
ST = art.states(); Z0 = 1.66
PINC = ["#3DDC97", "#3DDC97", "#8BE36B", "#FFC857", "#FFB238", "#FF8B4A", "#FF5468", "#FF2E4D"]
def mapsvg(p):
    paths = "".join(f'<path id="{p}{re.sub("[^A-Za-z]", "", n)}" d="{d}" fill="#24529C" stroke="#0A1F44" stroke-width="1"/>' for n, d in ST.items())
    pins = "".join(f'<g id="{p}pin{i}" transform="translate({D[k]["xy"][0]:.1f},{D[k]["xy"][1]:.1f})"><g class="pi"><path d="M0,0 C-13,-18 -11,-34 0,-34 C11,-34 13,-18 0,0 Z" fill="{PINC[i]}" stroke="#0A1F44" stroke-width="1.6"/><circle cy="-22" r="4.6" fill="#0A1F44"/></g></g>' for i, k in enumerate(order))
    return f'<div class="full" style="background:radial-gradient(circle at 50% 45%,#12346F,#071634 75%)"></div>' + svg(f'<g id="{p}cam">{paths}{pins}</g>')
cam = lambda x, y, z, cx=960, cy=560: f"[{x:.2f},{y:.2f},{z},{cx},{cy}]"      # map point x,y shown at screen cx,cy with zoom z
OVER = cam(487, 305, Z0)

def mapclip(p, t, e, frm, to, dur, at=None):
    clip(p, t, e, mapsvg(p)); at = t if at is None else at
    add(f"fly('#{p}cam',{frm},{to},{at:.2f},{dur});")


# ================= hook: two cities, split screen
h = S["hook"]; t0, e0 = 0, end("hook"); chi_t = kw(h, "chicago")
def half(side, k, artid):
    a, j = art.ART[k](artid, 0, e0); add(j)
    x = 0 if side == "L" else 960
    return f'<div class="ab" id="hk{side}" style="left:{x}px;top:0;width:960px;height:1080px;overflow:hidden"><svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:-400px;top:0">{a}</svg><div class="full" style="background:linear-gradient(rgba(6,12,40,.55),rgba(6,12,40,.1) 45%,rgba(6,12,40,0))"></div></div>'
def hsign(i, k, x): return f'<div class="sign" id="hs{i}" style="left:{x}px;top:56px;width:800px;padding:12px 10px 18px"><div class="n" style="font-size:{118 if k == "lv" else 124}px">{D[k]["city"]}</div><div class="s" style="font-size:54px">{D[k]["full"]}</div></div>'
same = kw(h, "exactly"); ap = kw(h, "thirty")
clip("hook", 0, e0, half("L", "lv", "ha") + half("R", "chi", "hb") + '<div class="ab" style="left:954px;top:0;width:12px;height:926px;background:#fff"></div><div class="ab h" id="vs" style="left:850px;top:420px;width:220px;height:220px;border-radius:110px;background:#D7263D;border:10px solid #fff;font-size:96px;line-height:196px;text-align:center">VS</div>' + hsign(0, "lv", 80) + hsign(1, "chi", 1040)
     + "".join(f'<div class="ab money sh" id="hp{i}" style="left:{x}px;width:960px;top:345px;text-align:center;font-size:150px;color:{c}">{usd(D[k]["v"])}</div><div class="ab" id="hm{i}" style="left:{x}px;width:960px;top:610px;text-align:center"><span class="money" style="display:inline-block;background:#fff;color:#D7263D;border-radius:30px;padding:8px 40px 14px;font-size:120px;line-height:1.1;box-shadow:0 18px 44px rgba(0,0,0,.5)">{usd(D[k]["tot"])}<span style="font-size:46px;color:#0A1F44">/month</span></span></div>' for i, (k, x, c) in enumerate((("lv", 0, "#fff"), ("chi", 960, "#3DDC97"))))
     + '<div class="ab" id="hd" style="left:0;right:0;top:525px;text-align:center"><span class="tag" style="background:#1FA36A;font-size:60px;padding:12px 36px">$73,000 cheaper</span></div>'
     + '<div class="ab" id="ha34" style="left:0;right:0;top:800px;text-align:center"><span class="tag" style="font-size:86px;padding:14px 48px;border-radius:22px;box-shadow:0 18px 50px rgba(0,0,0,.6)">Only $34 apart</span></div>')
add(f"tl.fromTo('#hs0',{{scale:.86}},{{scale:1,duration:.4,ease:'back.out(2)'}},0);tl.fromTo('#vs',{{scale:.6}},{{scale:1,duration:.5,ease:'back.out(2.5)'}},.1);tl.to('#vs',{{opacity:0,duration:.2}},{kw(h, 'home') - 1:.2f});tl.fromTo('#hs1',{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{chi_t:.2f});")
add(f"pop('#hp0',{kw(h, 'home') - .9:.2f});pop('#hp1',{kw(h, 'home'):.2f});tl.to(['#hd'],{{opacity:0,duration:.2}},{same - .2:.2f});")
slam("#hd", kw(h, "seventy") + .2); slam("#hm0", same - .1); slam("#hm1", same + .45); slam("#ha34", ap)
sfx += [("whoosh", chi_t - .25)]

# ================= why: the payment iceberg, then the map with eight pins
w = S["why"]; wt = w["start"]; ran = kw(w, "ran") - .25; we = end("why")
water = 400
ice = f'''<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B6FB5"/><stop offset="1" stop-color="#05203F"/></linearGradient><linearGradient id="dsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CC8F0"/><stop offset="1" stop-color="#E9F6FF"/></linearGradient></defs>
<rect width="1920" height="{water}" fill="url(#dsk)"/><rect y="{water}" width="1920" height="700" fill="url(#sea)"/>
<g id="ice"><polygon points="760,{water} 840,250 930,290 1010,130 1110,260 1180,{water}" fill="#fff"/><polygon points="1010,130 1110,260 1180,{water} 1040,{water}" fill="#CFE4F5"/>
<g id="ic2"><polygon points="690,{water} 1250,{water} 1330,540 1280,640 640,640 600,520" fill="#D7263D"/><polygon points="1250,{water} 1330,540 1280,640 1120,640 1150,{water}" fill="#8F1526"/></g>
<g id="ic3"><polygon points="640,652 1280,652 1190,810 1040,900 900,890 740,790" fill="#FFB238"/><polygon points="1280,652 1190,810 1040,900 1080,652" fill="#B87412"/></g></g>
<path id="wav" d="M-200,{water} {''.join(f'q40,-16 80,0 t80,0 ' for _ in range(15))} V{water + 14} H-200 Z" fill="#BFE6FF" opacity=".8"/>'''
clip("why", wt, ran + .1, svg(ice) + f'<div class="ab h" id="w1" style="left:100px;top:170px;font-size:64px;color:#0A1F44">What the listing<br>shows you</div><div class="ab h sh" id="w0" style="left:80px;top:470px;font-size:104px">The<br>HIDDEN<br>BILL</div>'
     f'<div class="ab h sh" id="w2" style="left:1370px;top:500px;font-size:72px">Property tax</div><div class="ab h sh" id="w3" style="left:1320px;top:730px;font-size:72px;color:#FFD27A">Home<br>insurance</div>')
add(f"tl.fromTo('#ice',{{y:26}},{{y:-8,duration:2,yoyo:true,repeat:4,ease:'sine.inOut'}},{wt:.2f});tl.fromTo('#wav',{{x:-60}},{{x:100,duration:{ran - wt:.2f},ease:'none'}},{wt:.2f});pop('#w1',{kw(w, 'listing'):.2f});tl.fromTo('#ic2',{{opacity:.12}},{{opacity:1,duration:.4}},{kw(w, 'property'):.2f});tl.fromTo('#ic3',{{opacity:.12}},{{opacity:1,duration:.4}},{kw(w, 'insurance'):.2f});pop('#w2',{kw(w, 'property'):.2f});pop('#w3',{kw(w, 'insurance') - .2:.2f});")
slam("#w0", kw(w, "hidden")); sfx.append(("whoosh", wt))
mapclip("mw", ran, we, OVER, cam(487, 305, Z0 * 1.06), round(we - ran, 2))
for i in range(8):
    add(f"tl.fromTo('#mwpin{i} .pi',{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'bounce.out'}},{kw(w, 'eight') + i * .13:.2f});"); sfx.append(("tick", kw(w, "eight") + .2 + i * .13))
clip("w4", ran, we, '<div class="ab h sh" id="w5" style="left:0;right:0;top:56px;text-align:center;font-size:96px">8 cities, ranked by<br><span style="color:var(--gold)">the hidden bill</span></div>')
add(f"pop('#w5',{kw(w, 'ranked') - .6:.2f});")

# ================= rates: 35 cities, values mostly down, payments all up
r = S["rates"]; rt, re_ = r["start"], end("rates")
rows = []
for ln in (HERE / "data/zillow-35-cities.txt").read_text().splitlines():
    m = re.match(r"(.+?), (\w\w)\s+now\s+([\d,]+) yr ago\s+([\d,]+)", ln)
    if m: rows.append((m[1], m[2], float(m[3].replace(",", "")), float(m[4].replace(",", ""))))
assert len(rows) == 35 and all(pi(n * .8) > pi(o * .8, RATE_OLD) for _, _, n, o in rows)
down = [i for i, (_, _, n, o) in enumerate(rows) if round((n / o - 1) * 100, 1) < 0]; assert len(down) > 20
tiles = ""
for i, (c, st, n, o) in enumerate(rows):
    x, y = 48 + i % 7 * 262, 330 + i // 7 * 116; pc = (n / o - 1) * 100; up = pi(n * .8) - pi(o * .8, RATE_OLD)
    tiles += f'<div class="tile" style="left:{x}px;top:{y}px" id="tl{i}">{c}<i class="vd" id="vd{i}" style="background:{"#1FA36A" if i in down else "#3A4F7C"}">{c}<b>{"▼" if i in down else ("▲" if round(pc, 1) > 0 else "")} {abs(pc):.1f}%</b></i><i id="vu{i}" style="background:#D7263D">{c}<b>▲ +${up:,.0f}/mo</b></i></div>'
gd, gu = kw(r, "went"), kw(r, "loan")
clip("rates", rt, re_, f'<div class="ab h" id="r0" style="left:0;right:0;top:60px;text-align:center;font-size:92px">35 big cities</div><div class="ab h" id="r1" style="left:0;right:0;top:180px;text-align:center;font-size:64px;color:var(--green)">Home values: down in {len(down)}</div><div class="ab h" id="r2" style="left:0;right:0;top:60px;text-align:center;font-size:92px">Mortgage rate <span id="rr" style="color:#FF5468">6.21%</span></div><div class="ab h" id="r3" style="left:0;right:0;top:180px;text-align:center;font-size:64px;color:#FF8A96">Loan payment: UP in all 35</div>{tiles}<div class="note" style="top:912px;left:0;right:0;text-align:center">Zillow typical home value, Nov 2025 to Nov 2026 · loan with 20% down</div>')
jm = kw(r, "jumped")
add(f"pop('#r0',{rt + .1:.2f});tl.fromTo('.tile',{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.3,stagger:.03}},{kw(r, 'checked'):.2f});tl.fromTo('.vd',{{opacity:0}},{{opacity:1,duration:.2,stagger:.03}},{gd:.2f});pop('#r1',{gd:.2f});tl.to(['#r0','#r1'],{{opacity:0,duration:.2}},{kw(r, 'mortgage') - .1:.2f});fade('#r2',{kw(r, 'mortgage'):.2f},.3);count('#rr',6.21,7.15,{jm:.2f},1.2,v=>v.toFixed(2)+'%');pop('#r3',{gu:.2f});tl.fromTo('[id^=vu]',{{opacity:0}},{{opacity:1,duration:.2,stagger:.03}},{gu:.2f});")
sfx += [("whoosh", rt), ("ding", gd), ("thud", gu + .2)] + [("tick", kw(r, "checked") + i * .15) for i in range(6)]

# ================= the eight chapters
K = .155; prev = OVER
def chapter(n, k):
    global prev
    s, d = S[k], D[k]; t, e = s["start"] - .12, end(k); num = 8 - n; name = d["city"]
    go = kw(s, "number") + .75                       # map -> city scene
    x, y = d["xy"]; z = 4.6
    mapclip(f"m{k}", t, go + .25, prev, cam(x, y, z, 960, 800), round(go - t - 1.1, 2)); prev = cam(x, y, 2.6)
    sid = re.sub("[^A-Za-z]", "", d["full"])
    add(f"tl.to('#m{k}{sid}',{{fill:'#D7263D',duration:.3}},{t + .35:.2f});tl.set('#m{k}{sid}',{{stroke:'#fff',strokeWidth:1.6}},{t + .35:.2f});")
    for i in range(8):
        if i != n: add(f"tl.set('#m{k}pin{i}',{{opacity:{.9 if i < n else 0}}},{t:.2f});")
    add(f"tl.fromTo('#m{k}pin{n} .pi',{{y:-160,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'bounce.out'}},{t + .5:.2f});")
    sfx.extend([("whoosh", t), ("thud", t + .75)])
    # scene
    a, j = art.ART[k](k, go, e); add(j)
    top = 900 - round((d["loan"] + d["hid"]) * K) - 12
    hl, ht, hi = (round(d[q] * K) for q in ("loan", "tax", "ins")); yl = 900 - hl; yt = yl - 6 - ht; yi = yt - 6 - hi
    win = "".join(f'<rect x="{xx}" y="{yy}" width="26" height="28" rx="3" fill="#FFE7A3" opacity="{.4 + (xx * 3 + yy) % 5 * .12:.2f}"/>' for yy in range(16, hl - 30, 48) for xx in range(20, 220, 46))
    ly_i = min(yi + hi / 2 - 46, yt + ht / 2 - 46 - 108); ly_t = max(yt + ht / 2 - 46, ly_i + 108); ly_l = max(yl + hl / 2 - 40, ly_t + 120)
    line = lambda yb, yl_, c: f'<path d="M1432,{yb:.0f} L1466,{yl_ + 46:.0f}" stroke="{c}" stroke-width="5"/>'
    inner = svg(a) + '<div class="full" style="background:linear-gradient(90deg,rgba(6,12,40,.72),rgba(6,12,40,.28) 32%,rgba(6,12,40,.12) 48%,rgba(6,12,40,.6) 62%,rgba(6,12,40,.78))"></div>'
    inner += f'<div class="ab sh" id="{k}pr" style="left:56px;top:268px"><div class="money" style="color:#fff;font-size:108px;line-height:1">{usd(d["v"])}</div><div style="font-weight:800;font-size:34px;margin-top:8px">typical home value</div></div>'
    inner += f'<div class="ab" style="left:20px;top:485px">{house.svg(k + "h", 525, 415)}</div>'
    inner += f'<div class="blk" id="{k}b1" style="top:{yl}px;height:{hl}px"><svg width="250" height="{hl}"><rect width="250" height="{hl}" fill="#2B59C3"/>{win}</svg></div><div class="blk" id="{k}b2" style="top:{yt}px;height:{ht}px;background:#E0304A"></div><div class="blk" id="{k}b3" style="top:{yi}px;height:{hi}px;background:#FFB238"></div>'
    inner += svg(f'<g id="{k}l1">{line(yl + hl / 2, ly_l, "#9DBBFF")}</g><g id="{k}l2">{line(yt + ht / 2, ly_t, "#FF8A96")}</g><g id="{k}l3">{line(yi + hi / 2, ly_i, "#FFD58A")}</g>')
    inner += f'<div class="lb sh" id="{k}t1" style="top:{ly_l:.0f}px;color:#B8CCFF">Loan<b>{usd(d["loan"])}</b></div><div class="lb sh" id="{k}t2" style="top:{ly_t:.0f}px;color:#FF9AA6">Property tax<b>{usd(d["tax"])}</b></div><div class="lb sh" id="{k}t3" style="top:{ly_i:.0f}px;color:#FFD58A">Insurance<b>{usd(d["ins"])}</b></div>'
    inner += f'<div class="ab sh" id="{k}tw" style="left:1180px;width:700px;top:44px;text-align:left"><span class="money" id="{k}tot" style="font-size:112px;line-height:1">{usd(d["loan"])}</span><span style="font-family:Montserrat;font-weight:800;font-size:44px"> /month</span></div><div class="ab" id="{k}pct" style="left:1180px;top:172px"><span class="tag" style="font-size:46px;padding:8px 26px;border-radius:14px;white-space:nowrap">Hidden bill: {d["pct"]}%</span></div>'
    inner += EXTRA.get(k, "")
    inner += '<div class="note">20% down, 30-year loan at 7.15% · average insurance quote for $300K dwelling cover · estimates</div>'
    clip(f"c{k}", go, e, inner); add(f"fade('#c{k}',{go:.2f},.25);")
    add(house.build(k + "h", go + .05, step=.06)[0])
    ev = EV[k](s)
    add(f"pop('#{k}pr',{go + .1:.2f});tl.fromTo('#{k}b1',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.6,ease:'back.out(1.2)'}},{ev[0]:.2f});fade('#{k}t1',{ev[0] + .3:.2f});fade('#{k}l1',{ev[0] + .3:.2f});fade('#{k}tw',{ev[0]:.2f},.3);")
    acc = d["loan"]
    steps = [("2", "tax", ev[1]), ("3", "ins", ev[2])]
    if ev[2] < ev[1]: steps = [("3", "ins", ev[2]), ("2", "tax", ev[1])]
    for q, key, tt in steps:
        add(f"tl.fromTo('#{k}b{q}',{{y:-700,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'bounce.out'}},{tt - .2:.2f});fade('#{k}t{q}',{tt:.2f});fade('#{k}l{q}',{tt:.2f});step('#{k}tot',{acc},{acc + d[key]},{tt:.2f},.5);"); acc += d[key]; sfx.append(("thud", tt))
    slam(f"#{k}pct", ev[3])
    # the road sign: big on the map, then parked top-left for the whole chapter
    w_ = {"lv": 1000, "phx": 900, "clt": 1080, "den": 820, "aus": 780, "chi": 880, "hou": 900, "okc": 1330}[k]; sc = min(.47, 560 / w_)
    body.append(f'<div class="clip" id="g{k}" data-start="{t:.2f}" data-duration="{e - t:.2f}"><div class="sign" id="s{k}" style="left:{960 - w_ / 2:.0f}px;top:130px;width:{w_}px;transform-origin:0 0"><div class="x" id="tab{k}">#{num}</div><div class="n">{name}</div><div class="s">{d["full"]}</div></div></div>')
    add(f"tl.fromTo('#s{k}',{{opacity:0,y:-420}},{{opacity:1,y:0,duration:.35,ease:'back.out(1.4)'}},{t + .05:.2f});pop('#tab{k}',{kw(s, 'number'):.2f},.3);")
    add(f"tl.to('#s{k}',{{x:{60 - (960 - w_ / 2):.0f},y:{78 - 130},scale:{sc:.3f},duration:.5,ease:'power3.inOut'}},{go - .1:.2f});tl.to('#g{k}',{{opacity:0,duration:.25}},{e - .25:.2f});")

# when each block lands: loan, tax, insurance, % stamp
g = lambda s: kw(s, "number") + 1.3
EV = {"lv": lambda s: (kw(s, "loan"), kw(s, "hidden"), kw(s, "hidden") + .7, kw(s, "twelve")),
      "phx": lambda s: (g(s) + .6, kw(s, "tax"), kw(s, "total") - .3, kw(s, "sixty")),
      "clt": lambda s: (g(s) + .6, kw(s, "full") - .4, kw(s, "full") + .5, kw(s, "month")),
      "den": lambda s: (g(s), kw(s, "taxes") + .2, kw(s, "insurance"), kw(s, "more")),
      "aus": lambda s: (g(s) + .4, kw(s, "payment") - .2, kw(s, "payment") + .6, kw(s, "property") - .5),
      "chi": lambda s: (g(s) + .6, kw(s, "and") + .1, kw(s, "payment") + .4, kw(s, "quarter")),
      "hou": lambda s: (g(s) + .4, kw(s, "taxes"), kw(s, "season"), kw(s, "third")),
      "okc": lambda s: (g(s) + .4, kw(s, "two") + .9, kw(s, "insurance"), kw(s, "fortytwo"))}
cmp_ = lambda i, inner, top=265: f'<div class="cmp" id="{i}" style="top:{top}px">{inner}</div>'
diff = lambda a, b, q: D[a][q] - D[b][q]
EXTRA = {
    "lv": cmp_("xlv", "Lowest hidden bill<br>of all 8 cities", 60),
    "phx": cmp_("xphx", f'Property tax<br><b style="color:#1FA36A">only {usd(D["phx"]["tax"])}/mo</b>', 60),
    "clt": cmp_("xclt", f'Income you need<br><b>{usd(D["clt"]["inc"])}</b>/yr<br><span style="font-size:24px;color:#5B6C8C;font-weight:700">payment = 28% of income</span>', 60),
    "den": cmp_("xden", f'Insurance <b style="color:#D98200">{usd(D["den"]["ins"])}</b><br>Property tax <b style="color:#D7263D">{usd(D["den"]["tax"])}</b>', 60),
    "aus": cmp_("xaus", f'vs. Denver, CO<br>Home: <b style="color:#1FA36A">−$26,000</b><br>Payment: <b style="color:#D7263D">+{usd(diff("aus", "den", "tot"))}</b>', 60),
    "chi": cmp_("xchi", f'vs. Charlotte, NC<br>Home: <b style="color:#1FA36A">−$46,000</b><br>Payment: <b style="color:#D7263D">+{usd(diff("chi", "clt", "tot"))}</b>', 60),
    "hou": cmp_("xhou", f'1/3 of the payment<br><b style="color:#D7263D;font-size:50px">is not the loan</b>', 60),
    "okc": cmp_("xokc", f'Insurance <b style="color:#D98200">{usd(D["okc"]["ins"])}</b><br>= half the size<br>of the loan', 60)}
XT = {"lv": "lowest", "phx": "tiny", "clt": "afford", "den": "more", "aus": "payment", "chi": "still", "hou": "third", "okc": "half"}
for n, k in enumerate(order):
    chapter(n, k); add(f"pop('#x{k}',{kw(S[k], 'number'):.2f},.3);" if False else f"pop('.cmp#x{k}',{kw(S[k], XT[k]):.2f});"); sfx.append(("ding", kw(S[k], XT[k])))

# ================= ranking chart, then the loan ends but the hidden bill doesn't
q = S["rank"]; qt, qe = q["start"], end("rank"); ht_ = kw(q, "here's", 2) - .2
bars = ""
for i, k in enumerate(reversed(order)):
    y = 190 + i * 92; wd = D[k]["pct"] / 42 * 1060; col = ["#FF2E4D", "#FF5468", "#FF8B4A"][i] if i < 3 else "#4F79D8"
    bars += f'<div class="ab h" style="left:70px;width:480px;text-align:right;top:{y + 14}px;font-size:42px">{SHORT(k)}</div><div class="ab" id="rb{i}" style="left:580px;top:{y}px;height:72px;width:{wd:.0f}px;background:{col};border-radius:12px"></div><div class="ab h" id="rp{i}" style="left:{600 + wd:.0f}px;top:{y + 8}px;font-size:54px">{D[k]["pct"]}%</div><div class="ab" id="rv{i}" style="left:600px;top:{y + 18}px;font-family:Montserrat;font-weight:800;font-size:30px">{usd(D[k]["v"])} home</div>'
clip("rank", qt, ht_ + .1, f'<div class="ab h" style="left:0;right:0;top:54px;text-align:center;font-size:74px">Hidden bill, as a share of the payment</div>{bars}')
for i in range(8):
    tt = qt + .25 + (7 - i) * .16; add(f"grow('#rb{i}',{tt:.2f},{D[order[7 - i]]['pct'] / 42 * 1060:.0f},.6);fade('#rp{i}',{tt + .4:.2f},.25);"); sfx.append(("tick", tt + .3))
ch = kw(q, "cheapest")
add(f"tl.fromTo('[id^=rv]',{{opacity:0}},{{opacity:1,duration:.3,stagger:.04}},{ch - .4:.2f});tl.fromTo(['#rb0','#rb1','#rb2'],{{filter:'brightness(1)'}},{{filter:'brightness(1.35)',duration:.25,yoyo:true,repeat:5}},{ch:.2f});")
yr = "".join(f'<div class="ab h" style="left:{180 + i * 260}px;top:770px;width:160px;white-space:nowrap;text-align:center;font-size:40px;color:#9FB3D1">Year {y}</div>' for i, y in enumerate((1, 10, 20, 30, 40, 50)))
le, nv = kw(q, "loan"), kw(q, "never")
clip("ends", ht_, qe, f'<div class="ab h" id="e1" style="left:0;right:0;top:90px;text-align:center;font-size:92px">Your loan ends.</div><div class="ab h" id="e2" style="left:0;right:0;top:90px;text-align:center;font-size:92px;color:#FF5468">The hidden bill never does.</div><div class="ab" id="lo" style="left:240px;top:290px;height:190px;width:780px;background:#2B59C3;border-radius:18px"></div><div class="ab h" id="lot" style="left:290px;top:350px;font-size:66px">Loan</div><div class="ab h" id="po" style="left:1060px;top:335px;font-size:60px;color:var(--green)">PAID OFF<br><span style="font-size:34px">the house is yours</span></div><div class="ab" id="hi" style="left:240px;top:530px;height:190px;width:1680px;background:linear-gradient(90deg,#D7263D,#FFB238);border-radius:18px 0 0 18px"></div><div class="ab h" id="hit" style="left:290px;top:590px;font-size:66px">Property tax + insurance</div>{yr}')
add(f"pop('#e1',{le - .3:.2f});grow('#lo',{ht_ + .3:.2f},780,{le + .5 - ht_ - .3:.2f});fade('#lot',{ht_ + .6:.2f});pop('#po',{kw(q, 'day'):.2f});tl.to('#e1',{{opacity:0,duration:.2}},{nv - .8:.2f});pop('#e2',{nv - .6:.2f});grow('#hi',{ht_ + .3:.2f},1680,{qe - ht_ - 1.2:.2f});fade('#hit',{ht_ + .9:.2f});")
sfx += [("whoosh", ht_), ("ding", kw(q, "day")), ("thud", nv)]

# ================= three rules
u = S["rule"]; ut, ue = u["start"], end("rule")
I = ['<rect x="110" y="30" width="220" height="250" rx="16" fill="#E7EDF8"/><rect x="140" y="70" width="160" height="16" fill="#9FB3D1"/><rect x="140" y="105" width="120" height="16" fill="#9FB3D1"/><rect x="140" y="140" width="150" height="16" fill="#9FB3D1"/><text x="220" y="245" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="70" fill="#D7263D">TAX</text>',
     '<path d="M220,20 L350,66 V160 Q345,250 220,295 Q95,250 90,160 V66 Z" fill="#FFB238"/><path d="M155,155 L203,205 L290,110" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
     '<polygon points="220,30 370,140 70,140" fill="#D7263D"/><rect x="105" y="140" width="230" height="150" fill="#E7EDF8"/><text x="220" y="238" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#0A1F44">/mo</text>']
T3 = ["Check the tax for a<br><b style='color:#D7263D'>NEW buyer</b>", "Get an insurance quote<br><b style='color:#D98200'>BEFORE you offer</b>", "Compare the<br><b style='color:#2B59C3'>FULL payment</b>"]
clip("rule", ut, ue, '<div class="ab h" id="u0" style="left:0;right:0;top:96px;text-align:center;font-size:96px">Before you love the price</div>' + "".join(f'<div class="step" id="u{i + 1}" style="left:{100 + i * 590}px"><div class="ab h" style="left:-24px;top:-34px;width:104px;height:104px;border-radius:52px;background:#FFC857;font-size:68px;line-height:100px">{i + 1}</div><svg width="440" height="310" style="margin-top:40px">{I[i]}</svg><div style="font-weight:800;font-size:38px;line-height:1.25">{T3[i].replace("<b ", "<b class=h ").replace("style=", "style=font-size:48px;" if False else "style=")}</div></div>' for i in range(3)))
add(f"pop('#u0',{ut + .2:.2f});")
for i, (wd, n_) in enumerate((("one", 1), ("two", 1), ("three", 2))): slam(f"#u{i + 1}", kw(u, wd, n_), 1.5)

# ================= call to action: the empty road sign
c = S["cta"]; ct = c["start"]
mapclip("mz", ct, TOTAL, OVER, cam(487, 305, Z0 * 1.08), round(TOTAL - ct, 2))
clip("cta", ct, TOTAL, f'<div class="sign" id="z1" style="left:360px;top:190px;width:1200px"><div class="n" style="font-size:176px">Your city?</div><div class="s">Your state?</div></div><div class="ab" id="z2" style="left:0;right:0;top:620px;text-align:center"><span class="tag" style="font-size:72px;padding:18px 50px;border-radius:22px">Comment it below ▼</span></div><div class="ab" id="z3" style="left:0;right:0;top:780px;text-align:center"><span style="display:inline-block;background:#fff;color:#0A1F44;font-family:Montserrat;font-weight:900;font-size:56px;border-radius:60px;padding:14px 50px">Subscribe to see it first</span></div>', False)
slam("#z1", kw(c, "city") - .3, 1.6); add(f"pop('#z2',{kw(c, 'comments'):.2f});pop('#z3',{kw(c, 'subscribe'):.2f});"); sfx += [("whoosh", ct), ("ding", kw(c, "subscribe"))]

# ================= audio, captions, brand
def main():
    subprocess.run([sys.executable, str(TOOLS / "sfx.py"), str(ROOT / "assets/sfx"), str(TOTAL)], check=True)
    for s in scenes: body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
    body.append(f'<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>')
    for i, (n, t) in enumerate(sfx): body.append(f'<audio id="fx{i}" src="assets/sfx/{n}.wav" data-start="{max(0, t):.2f}" data-duration="1.2" data-volume="1"></audio>')
    ch_, cj = captions(scenes, 6, 958, 48); body.append(ch_); add(cj)
    body.append('<div class="brand sh" style="right:48px;top:1030px;font-size:20px;color:#fff">The American <b style="color:#FF8A96">Property</b> Report</div>')
    STEP = "function fly(sel,a,b,t,dur){ const el=$(sel), o={v:0}; const put=()=>{ const m=a.map((n,i)=>n+(b[i]-n)*o.v); el.setAttribute('transform',`translate(${m[3]-m[0]*m[2]},${m[4]-m[1]*m[2]}) scale(${m[2]})`)}; put(); tl.to(o,{v:1,duration:dur,ease:'power2.inOut',onUpdate:put},t); }\n" \
           "function step(sel, from, to, t, dur){ const el=$(sel); const o={v:from}; tl.to(o,{v:to,duration:dur,ease:'power2.out',onUpdate:()=>{ if(tl.time()>=t) el.textContent=usd(o.v)}},t); }\n"
    (ROOT / "index.html").write_text(page(1920, 1080, TOTAL, "\n".join(body), STEP + "\n".join(js), CSS))
    print("duration", TOTAL, {s["id"]: round(s["start"], 1) for s in scenes}, "sfx", len(sfx))


if __name__ == "__main__": main()
