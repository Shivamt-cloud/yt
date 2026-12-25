"""Why a new Texas home can cost $889 more a month in year two (long, 1920x1080).
Writes part0..part3 (rendered side by side) and long/audio.json. All numbers come from mathcheck.py."""
import sys, pathlib, json, shutil, re
H = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in H.parents if (p / "tools").is_dir()) / "tools"
sys.path[:0] = [str(TOOLS), str(H)]
from common import load, captions, page
from mathcheck import N
R = H / "long"; sc, T = load(R / "assets/vo/timings.json"); S = {s["id"]: s for s in sc}
order = [s["id"] for s in sc]
d = lambda v: f"${round(v):,}"
assert [d(N[k]) for k in ("pi","ins","y1m","pay1","y2","y2m","gap","gapm","pay2","pay3","up","hs_save","mudgap")] == \
  ["$2,446","$291","$151","$2,887","$7,139","$595","$5,332","$444","$3,776","$3,332","$889","$1,898","$440"]
BREAK = ["hook", "cap", "letter", "homestead"]
edges = [0] + [round((S[b]["start"] - .12) * 30) / 30 for b in BREAK[1:]] + [round(T * 30) / 30]

CSS = """#grid,.stripe{display:none}#root{background:#050C1C}.full{position:absolute;inset:0}.ab{position:absolute}
.pic{position:absolute;inset:-2%;background-size:cover;background-position:center}
.big{font-family:Montserrat;font-weight:900;letter-spacing:-.035em;line-height:.95;white-space:nowrap;text-shadow:0 8px 34px rgba(0,0,0,.65)}
.lab{font-family:Montserrat;font-weight:800;font-size:46px;line-height:1.15;text-shadow:0 4px 18px rgba(0,0,0,.8)}
.y{color:#FFC857}.r{color:#FF6B73}.g{color:#5BE3A6}
.bar3{position:absolute;left:0;bottom:190px;background:#fff;color:#0A1F44;font-family:Montserrat;font-weight:900;font-size:78px;letter-spacing:-.02em;padding:20px 54px 22px 96px;border-right:16px solid #D7263D;box-shadow:0 14px 50px rgba(0,0,0,.45);white-space:nowrap}
.panel{position:absolute;background:rgba(6,15,36,.88);border-radius:26px;padding:40px 52px;box-shadow:0 20px 70px rgba(0,0,0,.5)}
.row{display:flex;justify-content:space-between;align-items:center;font-family:Montserrat;font-weight:800;font-size:46px;padding:17px 0;border-bottom:2px solid rgba(255,255,255,.14)}
.row:last-child{border:0}.row b{font-size:60px;font-weight:900}
.src{position:absolute;right:48px;bottom:26px;font-size:23px;color:rgba(255,255,255,.72);text-shadow:0 2px 6px #000}
.cap{text-shadow:0 3px 14px #000,0 0 5px #000;color:rgba(255,255,255,.92)!important}
.paper{position:absolute;background:#FBFAF5;color:#15233F;border-radius:6px;padding:52px 62px;box-shadow:0 30px 90px rgba(0,0,0,.6);font-family:Inter}
.paper .row{border-color:#D9DCE2;font-size:38px;font-family:Inter;font-weight:600}.paper .row b{font-size:46px;font-family:Montserrat}
.cal{position:absolute;width:420px;height:440px;background:#fff;border-radius:30px;overflow:hidden;text-align:center;color:#0A1F44;font-family:Montserrat;font-weight:900;box-shadow:0 26px 80px rgba(0,0,0,.55)}
.cal i{display:block;background:#D7263D;color:#fff;font-style:normal;font-size:66px;padding:20px 0}.cal b{display:block;font-size:250px;line-height:1.12;letter-spacing:-.05em}"""
SH = {"L": "linear-gradient(90deg,rgba(4,11,28,.86),rgba(4,11,28,.5) 44%,rgba(4,11,28,0) 72%)",
      "R": "linear-gradient(270deg,rgba(4,11,28,.86),rgba(4,11,28,.5) 44%,rgba(4,11,28,0) 72%)",
      "D": "rgba(4,11,28,.66)", "N": "linear-gradient(rgba(4,11,28,0) 60%,rgba(4,11,28,.5))"}
fx = []


class Part:
    def __init__(s, i): s.i, s.a, s.b, s.body, s.js, s.n = i, edges[i], edges[i + 1], [], [], 0
    def t(s, x): return round(x - s.a, 3)
    def new(s): s.n += 1; return f"e{s.n}"

    def shot(s, a, b, img, shade="N", zoom=(1.0, 1.09), x=(0, 0), inner="", snd=True):
        """A full-screen picture with a slow camera move. Fades in over the previous one."""
        i = s.new(); a0, b0 = s.t(a), min(s.t(b) + .4, s.b - s.a)
        s.body.append(f'<div class="clip" id="{i}" data-start="{max(a0,0)}" data-duration="{b0-max(a0,0):.3f}"><div class="pic" id="{i}p" style="background-image:url(assets/img/{img}.jpg)"></div>{inner}<div class="full" style="background:{SH[shade]}"></div><div class="full" style="background:linear-gradient(rgba(4,11,28,0) 76%,rgba(4,11,28,.72))"></div></div>')
        s.js.append(f"tl.fromTo('#{i}p',{{scale:{zoom[0]},x:{x[0]}}},{{scale:{zoom[1]},x:{x[1]},duration:{b0-max(a0,0):.2f},ease:'none'}},{max(a0,0)});")
        if a0 > .2:
            s.js.append(f"tl.fromTo('#{i}',{{opacity:0}},{{opacity:1,duration:.35}},{a0});")
            if snd: fx.append(("whoosh", a - .1))
        return i

    def add(s, a, b, html, how="up", snd=None):
        """An overlay that lives from a to b."""
        i = s.new(); a0, b0 = max(0, s.t(a)), min(s.t(b), s.b - s.a)
        s.body.append(f'<div class="clip" id="{i}c" data-start="{a0}" data-duration="{b0-a0:.3f}"><div id="{i}" class="full">{html}</div></div>')
        fr = {"up": "{opacity:0,y:46}", "left": "{opacity:0,x:-160}", "slam": "{opacity:0,scale:1.35}", "none": "{opacity:1}"}[how]
        s.js.append(f"tl.fromTo('#{i}',{fr},{{opacity:1,x:0,y:0,scale:1,duration:{.28 if how=='slam' else .45},ease:'{'power4.in' if how=='slam' else 'power3.out'}'}},{a0});")
        if b0 < s.b - s.a - .1: s.js.append(f"tl.to('#{i}',{{opacity:0,duration:.25}},{b0-.27:.3f});")
        if snd: fx.append((snd, a + (.24 if how == "slam" else 0)))
        return i

    def show(s, sel, a, snd="tick"):
        s.js.append(f"tl.fromTo('{sel}',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.4,ease:'power3.out'}},{s.t(a)});")
        if snd: fx.append((snd, a))
    def count(s, sel, u, v, a, dur=.9): s.js.append(f"count('{sel}',{u},{v},{s.t(a)},{dur});")


P = [Part(i) for i in range(4)]
st = lambda i: S[i]["start"]
end = lambda i: st(order[order.index(i) + 1]) if i != order[-1] else T
def k(i, w, n=1):
    """Start of the nth word that is exactly w (punctuation ignored)."""
    c = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    return [x["abs"] for x in S[i]["words"] if c(x["w"]) == c(w)][n - 1]
at = lambda x, y, size, txt, cls="big", w="": f'<div class="ab {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;{w}">{txt}</div>'
bar = lambda txt: f'<div class="bar3">{txt}</div>'
src = lambda txt: f'<div class="src">{txt}</div>'
cal = lambda x, y, yr: f'<div class="cal" style="left:{x}px;top:{y}px"><i>JAN {yr}</i><b>1</b></div>'


def rows(p, box, items, cls="panel"):
    """items: (label, value, time)"""
    ids = [p.new() for _ in items]
    h = f'<div class="{cls}" style="{box[2]}">{box[3] if len(box) > 3 else ""}' + "".join(f'<div class="row" id="{i}"><span>{l}</span><b>{v}</b></div>' for i, (l, v, _) in zip(ids, items)) + "</div>"
    p.add(box[0], box[1], h, "up")
    for i, (_, _, w) in zip(ids, items): p.show("#" + i, w)
    return ids


# ---------- PART 0: the easy first year, and the dirt ----------
p = P[0]
a, b = k("hook", "eight"), k("hook", "price")
p.shot(0, a - .1, "house", "L", (1.12, 1.0)); p.shot(a - .1, b, "sink", "L", (1.0, 1.12)); 
p.add(.02, a - .1, at(96, 230, 60, "NEAR KATY, TEXAS", "lab", "color:#FFC857") + at(90, 300, 190, "$400,000") + at(96, 500, 60, "BRAND NEW HOUSE", "lab"), "none")
p.add(a, b, at(90, 250, 300, "+$889", "big y") + at(96, 555, 74, "A MONTH, IN YEAR TWO", "lab"), "slam", "thud")
p.shot(b, end("hook"), "street", "L", (1.0, 1.1), (0, -30))
ids = [p.new() for _ in range(3)]
p.add(b, end("hook"), "".join(f'<div class="ab lab" id="{i}" style="left:96px;top:{250+n*140}px;font-size:70px">{x}</div>' for n, (i, x) in enumerate(zip(ids, ("PRICE: <span class='g'>SAME</span>", "MORTGAGE RATE: <span class='g'>SAME</span>", "HOUSE: <span class='y'>ONE YEAR OLDER</span>")))), "none")
for i, w in zip(ids, (b, k("hook", "mortgage"), k("hook", "house", 2))): p.show("#" + i, w)
c1, c2, c3 = k("promise", "calendar"), k("promise", "tax"), k("promise", "one")
p.shot(st("promise"), c1 - .2, "desk", "N", (1.08, 1.0)); p.shot(c1 - .2, c3 - .2, "dirt", "L", (1.0, 1.08)); p.shot(c3 - .2, k("promise", "By"), "letter", "L", (1.0, 1.12)); p.shot(k("promise", "By"), end("promise"), "buyers", "N", (1.0, 1.1))
for w, e, x in ((c1, c2, "1. A DATE"), (c2, c3, "2. A TAX"), (c3, k("promise", "By"), "3. A LETTER")): p.add(w, e, bar(x), "left", "tick")
q = k("buyers", "They")
p.shot(st("buyers"), q, "buyers", "N", (1.1, 1.0)); p.add(st("buyers") + .5, q, bar("A WORKED EXAMPLE"), "left")
p.shot(q, end("buyers"), "house", "L", (1.0, 1.1))
p.add(k("buyers", "four"), end("buyers"), at(90, 240, 210, "$400,000") + at(96, 470, 54, "NEW TEXAS HOME", "lab"), "up", "thud")
p.add(k("buyers", "ten"), end("buyers"), at(90, 590, 110, "10% DOWN", "big y"), "up", "tick")
p.add(k("buyers", "little"), end("buyers"), src("Average new Texas home, November 2026: $416,072 (HomesUSA.com)"), "up")
p.shot(st("loan"), end("loan"), "desk", "L", (1.0, 1.1), (0, -20))
p.add(k("loan", "three"), end("loan"), at(96, 210, 56, "LOAN: $360,000", "lab"), "up", "tick"); p.add(k("loan", "seven"), end("loan"), at(96, 290, 56, "RATE: 7.21%", "lab", "color:#FFC857") + src("Freddie Mac 30-year average, December 24, 2026"), "up", "tick")
p.add(k("loan", "two"), end("loan"), at(90, 390, 230, "$2,446") + at(96, 630, 50, "A MONTH, LOCKED FOR 30 YEARS", "lab"), "slam", "thud")
# escrow bucket
BUCKET = lambda i: f'''<svg class="ab" style="left:1080px;top:130px" width="680" height="720" viewBox="0 0 680 720"><defs><clipPath id="{i}cp"><path d="M90 130 L590 130 L530 660 L150 660 Z"/></clipPath></defs>
<path d="M110 130 C130 -30 550 -30 570 130" fill="none" stroke="#C9D4E6" stroke-width="14"/><path d="M90 130 L590 130 L530 660 L150 660 Z" fill="rgba(200,215,240,.16)" stroke="#E7EEFA" stroke-width="12" stroke-linejoin="round"/>
<g clip-path="url(#{i}cp)"><rect id="{i}w" x="60" y="700" width="560" height="600" fill="#FFC857"/></g><text x="340" y="420" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="66" fill="#fff" stroke="#0A1F44" stroke-width="10" paint-order="stroke">ESCROW</text></svg>'''
p.shot(st("escrow"), end("escrow"), "older", "D", (1.05, 1.12))
p.add(k("escrow", "bucket"), end("escrow"), BUCKET("bk"), "up", "whoosh")
p.js.append(f"tl.fromTo('#bkw',{{attr:{{y:680}}}},{{attr:{{y:250}},duration:3.2,ease:'power1.inOut'}},{p.t(k('escrow','fill'))});tl.to('#bkw',{{attr:{{y:560}},duration:.9,ease:'power2.in'}},{p.t(k('escrow','pays'))});")
rows(p, (st("escrow") + .6, end("escrow"), "left:96px;top:250px;width:820px", '<div class="lab y" style="font-size:40px;padding-bottom:14px">YOUR PAYMENT ALSO COVERS</div>'), [("Property tax", "+", k("escrow", "property")), ("Home insurance", "+", k("escrow", "insurance"))])
p.shot(st("yearone"), end("yearone"), "buyers", "R", (1.0, 1.1))
y = end("yearone")
rows(p, (st("yearone") + .3, y, "right:90px;top:130px;width:850px", '<div class="lab y" style="font-size:46px;padding-bottom:10px">YEAR ONE</div>'),
     [("Loan", "$2,446", st("yearone") + .5), ("Insurance*", "$291", k("yearone", "ninetyone")), ("Property tax", '<span class="g">$151</span>', k("yearone", "fiftyone")), ("A MONTH", '<span class="y" style="font-size:88px">$2,887</span>', k("yearone", "two", 2))])
p.add(k("yearone", "state"), y, src("*Texas average, 2025, preliminary (Texas Department of Insurance)"), "up")
z = k("question", "Because")
p.shot(st("question"), z, "house", "L", (1.0, 1.08)); p.add(k("question", "tax"), z, at(90, 280, 290, "$151", "big g") + at(96, 580, 62, "WHY SO LOW?", "lab"), "slam", "thud")
p.shot(z, end("question"), "dirt", "N", (1.0, 1.12)); p.add(k("question", "dirt"), end("question"), at(0, 330, 260, "IT'S FOR THE DIRT", "big y", "width:1920px;text-align:center;font-size:170px"), "slam", "thud")
p.shot(st("january"), end("january"), "dirt", "L", (1.12, 1.0)); p.add(k("january", "January"), end("january"), cal(150, 220, "2025"), "slam", "thud")
ids = [p.new() for _ in range(3)]
p.add(k("january", "walls"), end("january"), "".join(f'<div class="ab lab" id="{i}" style="left:660px;top:{270+n*115}px;font-size:72px">{x}</div>' for n, (i, x) in enumerate(zip(ids, ("NO WALLS", "NO ROOF", "<span class='y'>JUST STAKES</span>")))), "none")
for i, w in zip(ids, ("walls", "roof", "stakes")): p.show("#" + i, k("january", w))
# the lot becomes a house, but the bill does not notice
w1, w2 = k("dirt", "builder"), k("dirt", "tax")
p.shot(st("dirt"), end("dirt"), "dirt", "N", (1.02, 1.02)); i = p.new()
p.body.append(f'<div class="clip" id="{i}" data-start="{p.t(w1)}" data-duration="{end("dirt")-w1:.3f}"><div class="pic" style="transform:scale(1.02);background-image:url(assets/img/house.jpg)"></div><div class="full" style="background:{SH["L"]}"></div></div>')
p.js.append(f"tl.fromTo('#{i}',{{clipPath:'inset(100% 0 0 0)'}},{{clipPath:'inset(0% 0 0 0)',duration:2.4,ease:'power1.inOut'}},{p.t(w1)});"); fx.append(("whoosh", w1))
p.add(k("dirt", "eighty"), w2, at(96, 180, 50, "TAXED VALUE", "lab") + at(90, 240, 190, "$80,000", "big y"), "up", "tick")
p.add(w2, end("dirt"), '<div class="paper" style="left:110px;top:170px;width:800px;transform:rotate(-2deg)"><div style="font-family:Montserrat;font-weight:900;font-size:50px">PROPERTY TAX BILL</div><div style="font-size:28px;color:#6B7488;margin:6px 0 24px">Example</div><div class="row"><span>House</span><b>$0</b></div><div class="row"><span>Land</span><b style="color:#D7263D">$80,000</b></div></div>', "slam", "thud")
v = k("nextjan", "four")
p.shot(st("nextjan"), v - .3, "street", "R", (1.1, 1.0)); p.add(k("nextjan", "January"), v - .3, cal(1330, 220, "2026"), "slam", "thud")
p.shot(v - .3, end("nextjan"), "house", "L", (1.0, 1.1)); i = p.new()
p.add(v - .3, end("nextjan"), at(96, 200, 54, "TAXED VALUE", "lab") + f'<div class="ab big y" id="{i}" style="left:90px;top:270px;font-size:240px">$80,000</div>' , "up"); p.count("#" + i, 80000, 400000, v, 1.2); fx.append(("ding", v + 1.1))
p.add(k("nextjan", "Nobody"), end("nextjan"), at(96, 560, 58, "TAX RATE: <span class='g'>NO CHANGE</span>", "lab"), "up", "tick")

# ---------- PART 1: the bill, opened ----------
p = P[1]
q = k("cap", "only"); p.shot(st("cap") - .12, end("cap"), "older", "D", (1.0, 1.1))
p.add(k("cap", "ten"), end("cap"), at(96, 190, 230, "10% CAP", "big g"), "slam", "thud")
ids = [p.new() for _ in range(3)]
p.add(q, end("cap"), "".join(f'<div class="ab lab" id="{i}" style="left:96px;top:{470+n*110}px;font-size:56px">{x}</div>' for n, (i, x) in enumerate(zip(ids, ("Starts the year AFTER your homestead exemption", "New construction is added on top", "<span class='r'>So it won't stop the first big jump</span>")))) + src("Texas Comptroller"), "none")
for i, w in zip(ids, (q, k("cap", "value"), k("cap", "So"))): p.show("#" + i, w)
p.shot(st("billintro"), end("billintro"), "street", "L", (1.0, 1.12)); 
p.add(st("billintro") + .3, end("billintro"), at(96, 200, 56, "ONE HOUSE. MANY TAX COLLECTORS.", "lab"), "up")
ids = [p.new() for _ in range(3)]; p.add(k("billintro", "several"), end("billintro"), "".join(f'<div class="ab big" id="{i}" style="left:90px;top:{320+n*150}px;font-size:120px">{x}</div>' for n, (i, x) in enumerate(zip(ids, ("1. SCHOOLS", "2. COUNTY", "<span class='y'>3. ???</span>")))), "none")
for i, w in zip(ids, (k("billintro", "several"), k("billintro", "collectors"), k("billintro", "third"))): p.show("#" + i, w)


def collector(p, sid, n, name, rate, img, w_rate, w_amt, amt, extra="", source="", shade="L"):
    p.shot(st(sid), end(sid), img, shade, (1.0, 1.1))
    p.add(st(sid) + .15, end(sid), at(96, 170, 62, f"{n}. {name}", "lab", "color:#FFC857"), "up")
    p.add(w_rate, end(sid), at(90, 260, 170, rate) + at(96, 440, 44, "PER $100 OF VALUE", "lab") + (src(source) if source else ""), "up", "tick")
    if extra: p.add(extra[0], end(sid), at(96, 540, 50, extra[1], "lab", "color:#5BE3A6"), "up", "tick")
    p.add(w_amt, end(sid), at(90, 630, 150, amt, "big") , "slam", "thud")


collector(p, "school", 1, "SCHOOLS (KATY ISD)", "$1.12", "model", k("school", "one"), k("school", "two"), "$2,904 <span style='font-size:60px'>A YEAR</span>", (k("school", "forty"), "-$140,000 with the homestead exemption"), "Rate $1.1171 for 2026-27 (Katy ISD, via My Neighborhood News). Exemption: Texas Comptroller")
collector(p, "county", 2, "COUNTY + DRAINAGE", "42&cent;", "older", k("county", "fortytwo"), k("county", "roughly"), "$1,334 <span style='font-size:60px'>A YEAR</span>", (k("county", "twenty"), "-20% homestead discount"), "Fort Bend County, 2026: $0.407 + $0.010")
m1, m2 = k("mud", "stands"), k("mud", "borrow")
p.shot(st("mud"), end("mud"), "pipes", "L", (1.0, 1.16), (0, -40)); p.add(k("mud", "MUD"), end("mud"), at(90, 170, 260, "3. MUD", "big y"), "slam", "thud"); p.add(m1, end("mud"), at(96, 440, 54, "MUNICIPAL UTILITY DISTRICT", "lab") + src("Texas Commission on Environmental Quality, GI-043"), "up")
ids = [p.new() for _ in range(3)]; p.add(k("mud", "water"), end("mud"), "".join(f'<div class="ab lab" id="{i}" style="left:96px;top:{550+n*82}px;font-size:50px">{x}</div>' for n, (i, x) in enumerate(zip(ids, ("Builds water lines, sewers, drainage", "Borrows the money with bonds", "<span class='y'>Homeowners pay it back in property tax</span>")))), "none")
for i, w in zip(ids, (k("mud", "water"), m2, k("mud", "homeowners"))): p.show("#" + i, w)
p.shot(st("mudcost"), end("mudcost"), "pipes", "D", (1.16, 1.02)); p.add(k("mudcost", "nearly"), k("mudcost", "On"), at(96, 220, 60, "FORT BEND COUNTY", "lab") + at(90, 300, 210, "195 DISTRICTS", "big") + src("187 with a 2026 rate; median $0.725 (Fort Bend County list, via CrowdfundedWealth)"), "up", "tick")
p.add(k("mudcost", "seventytwo"), k("mudcost", "On"), at(96, 560, 64, "MIDDLE RATE: 72.5&cent; PER $100", "lab", "color:#FFC857"), "up", "tick")
w0 = k("mudcost", "On"); g = [p.new() for _ in range(4)]
p.add(w0, end("mudcost"), at(96, 170, 56, "ON A $400,000 HOUSE, A YEAR", "lab") + "".join(f'<div class="ab lab" style="left:96px;top:{320+n*210}px;font-size:56px">{nm}</div><div class="ab" id="{g[n]}" style="left:460px;top:{290+n*210}px;height:120px;width:0;border-radius:14px;background:{c}"></div><div class="ab big" id="{g[n+2]}" style="left:1500px;top:{300+n*210}px;font-size:100px">{v}</div>' for n, (nm, c, v) in enumerate((("MUD", "#FFC857", "$2,900"), ("SCHOOLS", "#5B8DEF", "$2,904")))), "up")
for n, w in enumerate((k("mudcost", "two", 2), k("mudcost", "schools"))): p.js.append(f"grow('#{g[n]}',{p.t(w)},1000,.9);"); p.show("#" + g[n + 2], w + .5, "thud")
# same house, two districts
e = end("mudrange"); q = k("mudrange", "Put")
p.shot(st("mudrange"), q, "street", "D", (1.0, 1.08))
p.add(k("mudrange", "One"), q, at(150, 300, 260, "18&cent;", "big g") + at(156, 580, 48, "ONE KATY-AREA DISTRICT", "lab"), "slam", "thud"); p.add(k("mudrange", "highest"), q, at(1020, 300, 260, "$1.50", "big r") + at(1026, 580, 48, "HIGHEST IN THE COUNTY", "lab"), "slam", "thud")
half = lambda left, col, pay: f'<div class="ab" style="left:{left}px;top:0;width:960px;height:1080px;overflow:hidden"><div class="ab" style="left:-480px;top:0;width:1920px;height:1080px;background:url(assets/img/house.jpg) center/cover"></div><div class="full" style="background:linear-gradient(rgba(4,11,28,.62),rgba(4,11,28,.05) 45%,rgba(4,11,28,.7))"></div><div class="ab big {col}" style="left:0;width:960px;text-align:center;top:110px;font-size:190px">{pay}</div><div class="ab lab" style="left:0;width:960px;text-align:center;top:310px;font-size:46px">MUD TAX A MONTH</div></div>'
p.add(q, e, half(0, "g", "$60") + half(960, "r", "$500") + '<div class="ab" style="left:955px;top:0;width:10px;height:1080px;background:#fff"></div>', "up", "whoosh")
p.add(k("mudrange", "gap"), e, '<div class="ab" style="left:0;width:1920px;text-align:center;top:560px"><span class="big" style="display:inline-block;background:#D7263D;padding:26px 60px 32px;font-size:130px;border-radius:20px">$440 A MONTH APART</span></div>', "slam", "thud")
p.shot(st("total"), end("total"), "desk", "D", (1.0, 1.08)); i1, i2 = p.new(), p.new()
p.add(st("total") + .3, k("total", "monthly"), at(96, 220, 60, "YEAR TWO TAX BILL", "lab") + f'<div class="ab big y" id="{i1}" style="left:90px;top:300px;font-size:300px">$0</div>', "up"); p.count("#" + i1, 1807, 7139, k("total", "seven"), 1.4); fx.append(("thud", k("total", "seven")))
p.add(k("total", "In"), k("total", "monthly"), at(96, 640, 70, "YEAR ONE: $1,807", "lab", "color:#5BE3A6"), "up", "tick")
p.add(k("total", "monthly"), end("total"), at(96, 200, 56, "PROPERTY TAX, A MONTH", "lab") + at(90, 330, 250, "$151", "big g") + at(700, 360, 170, "&rarr;"), "up"); p.add(k("total", "five"), end("total"), at(980, 330, 250, "$595", "big y"), "slam", "thud")

# ---------- PART 2: the letter ----------
p = P[2]
q = k("letter", "Your"); p.shot(st("letter") - .12, q, "letter", "N", (1.0, 1.2)); p.add(k("letter", "escrow"), q, bar("ESCROW ANALYSIS"), "left", "tick")
p.shot(q, end("letter"), "night", "D", (1.0, 1.1)); p.add(q, end("letter"), BUCKET("bl"), "up")
p.js.append(f"tl.fromTo('#blw',{{attr:{{y:300}}}},{{attr:{{y:628}},duration:1.6,ease:'power2.in'}},{p.t(k('letter','almost'))-.9:.2f});")
rows(p, (k("letter", "lender", 2) - .2, end("letter"), "left:96px;top:200px;width:880px"), [("Collected", "$1,807", k("letter", "eighteen")), ("Bill", "$7,139", k("letter", "seven")), ("SHORT BY", '<span class="r" style="font-size:96px">$5,332</span>', k("letter", "five"))])
p.shot(st("double"), end("double"), "night", "L", (1.1, 1.0)); a1, a2 = k("double", "four"), k("double", "four", 2)
p.add(st("double") + .3, a1, at(90, 330, 200, "IT HITS TWICE", "big"), "slam", "thud")
p.add(a1, end("double"), at(90, 190, 190, "+$444", "big y") + at(96, 385, 50, "THE REAL TAX BILL, FROM NOW ON", "lab"), "slam", "thud")
p.add(a2, end("double"), at(90, 510, 190, "+$444", "big r") + at(96, 705, 50, "PAYING BACK LAST YEAR, 12 MONTHS", "lab"), "slam", "thud")
p.shot(st("shock"), k("shock", "After"), "sink", "L", (1.0, 1.14)); i = p.new()
p.add(st("shock"), k("shock", "Thats"), at(96, 230, 56, "FULL PAYMENT, A MONTH", "lab") + f'<div class="ab big" id="{i}" style="left:90px;top:310px;font-size:290px">$2,887</div>', "up"); p.count("#" + i, 2887, 3776, k("shock", "three"), 1.3); fx.append(("thud", k("shock", "three")))
p.add(k("shock", "Thats"), k("shock", "After"), at(90, 250, 330, "+$889", "big y") + at(96, 580, 70, "EVERY MONTH, FOR A YEAR", "lab"), "slam", "thud")
# year chart
p.shot(k("shock", "After"), end("shock"), "house", "D", (1.0, 1.06), snd=False); g = [p.new() for _ in range(3)]; B0 = 820
vals = (("YEAR 1", 2887, "#5BE3A6"), ("YEAR 2", 3776, "#FF6B73"), ("YEAR 3", 3332, "#FFC857"))
p.add(k("shock", "After"), end("shock"), "".join(f'<div class="ab" id="{g[n]}" style="left:{230+n*520}px;top:{B0-v*.155:.0f}px;width:420px;height:{v*.155:.0f}px;background:{c};border-radius:14px 14px 0 0;color:#0A1F44;text-align:center;font-family:Montserrat;font-weight:900"><div style="font-size:92px;padding-top:26px;letter-spacing:-.03em">${v:,}</div><div style="font-size:44px">{nm}</div></div>' for n, (nm, v, c) in enumerate(vals)) + src("Example, monthly. Same tax rate and insurance kept in year 3"), "none")
for n in range(3): p.js.append(f"tl.fromTo('#{g[n]}',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.6,ease:'power3.out'}},{p.t(k('shock','After'))+.1+n*.45:.2f});")
q = k("fair", "danger"); p.shot(st("fair"), q, "model", "L", (1.0, 1.1)); p.add(k("fair", "Some"), q, at(90, 230, 130, "NOT EVERYONE", "big g") + at(96, 390, 54, "Some lenders count the finished<br>house from day one", "lab"), "up", "tick"); p.add(k("fair", "Federal"), q, src("12 CFR 1024.17(c)(7)"), "up")
p.shot(q, end("fair"), "house", "N", (1.0, 1.12)); p.add(q + .4, end("fair"), bar("TOO GOOD = ASK WHY"), "left", "tick")
# insurance line
YR = [1987, 2124, 2374, 2795, 3291, 3489]; X = lambda n: 330 + n * 250; Y = lambda v: 760 - (v - 1500) * .24
p.shot(st("insurance"), end("insurance"), "hail", "D", (1.0, 1.1)); i = p.new(); L = 1400
p.add(st("insurance") + .2, end("insurance"), at(96, 120, 54, "AVERAGE TEXAS HOME INSURANCE, A YEAR", "lab") + f'<svg class="ab" style="left:0;top:0" width="1920" height="1080"><path d="M300 762H1640" stroke="rgba(255,255,255,.4)" stroke-width="3"/><path id="{i}" d="M{" L".join(f"{X(n)} {Y(v):.0f}" for n, v in enumerate(YR))}" fill="none" stroke="#FFC857" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" />' + "".join(f'<text x="{X(n)}" y="812" text-anchor="middle" fill="#DCE5F4" font-family="Montserrat" font-weight="800" font-size="34">{2020+n}</text>' for n in range(6)) + "</svg>" + src("Texas Department of Insurance; 2025 is preliminary"), "up")
p.js.append(f"tl.fromTo('#{i}',{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{k('insurance','three')-k('insurance','one'):.2f},ease:'power1.inOut'}},{p.t(k('insurance','one'))});")
p.add(k("insurance", "one"), end("insurance"), at(240, 530, 76, "$1,987", "big"), "up", "tick"); p.add(k("insurance", "three"), end("insurance"), at(1440, 170, 96, "$3,489", "big y"), "up", "tick"); p.add(k("insurance", "up"), end("insurance"), at(560, 250, 190, "UP ~75%", "big r"), "slam", "thud")
p.shot(st("hail"), k("hail", "And", 2), "hail", "N", (1.1, 1.25)); p.shot(k("hail", "And", 2), end("hail"), "letter", "N", (1.05, 1.18)); p.add(k("hail", "one"), end("hail"), bar("ONE LETTER. TWO INCREASES."), "left", "thud")

# ---------- PART 3: what to do ----------
p = P[3]
p.shot(st("homestead") - .12, end("homestead"), "desk", "D", (1.0, 1.1)); p.add(k("homestead", "homestead"), k("homestead", "On"), at(96, 210, 150, "HOMESTEAD EXEMPTION", "big") + at(96, 400, 64, "NOT AUTOMATIC. YOU HAVE TO APPLY.", "lab", "color:#FFC857") + src("Apply with your county appraisal district. Free"), "up", "tick")
p.add(k("homestead", "one", 3), end("homestead"), at(96, 200, 60, "FORGETTING TO FILE COSTS ABOUT", "lab") + at(90, 290, 300, "$1,900", "big r") + at(96, 600, 60, "A YEAR ON OUR EXAMPLE HOUSE", "lab"), "slam", "thud")


def tip(p, a, b, n, big, small, img, z=(1.0, 1.1)):
    p.shot(a, b, img, "L", z); p.add(a + .1, b, f'<div class="ab big" style="left:90px;top:200px;width:190px;height:190px;border-radius:50%;background:#D7263D;text-align:center;font-size:130px;line-height:180px">{n}</div>' + at(96, 440, 88, big, "big") + at(96, 640, 48, small, "lab", "color:#FFC857"), "left", "ding")


o = k("spot", "One"); p.shot(st("spot"), o, "buyers", "N", (1.0, 1.08)); p.add(k("spot", "Four"), o, bar("4 QUESTIONS BEFORE YOU SIGN"), "left", "tick")
tip(p, o, end("spot"), 1, "LAND, OR THE<br>FINISHED HOUSE?", "Get the answer in writing", "dirt")
o = k("spot2", "Three"); tip(p, st("spot2"), o, 2, "FULL TAX RATE &times;<br>HOUSE PRICE", "Every district listed. Not the lot price", "model"); tip(p, o, end("spot2"), 3, "IS IT IN A MUD?", "The seller must give you a written notice", "pipes"); p.add(k("spot2", "Texas"), end("spot2"), src("Texas Water Code 49.452"), "up")
tip(p, st("spot3"), end("spot3"), 4, "SAVE THE<br>DIFFERENCE", "In our example: $444 a month", "night")
q = k("older", "But"); p.shot(st("older"), q, "buyers", "N", (1.1, 1.0)); p.add(k("older", "No"), k("older", "builders"), bar("NEW CAN STILL BE A GOOD BUY"), "left", "tick")
p.shot(q, end("older"), "older", "L", (1.0, 1.1), (0, -30)); p.add(k("older", "only"), end("older"), at(90, 270, 120, "COMPARE THE FULL<br>PAYMENT IN", "big") + at(90, 540, 230, "YEAR TWO", "big y"), "slam", "thud")
q = k("close", "If"); p.shot(st("close"), q, "sink", "L", (1.0, 1.1)); p.add(st("close") + .1, q, at(90, 260, 110, "THE HOUSE WAS<br>NEVER CHEAP.", "big"), "up"); p.add(k("close", "first"), q, at(90, 530, 130, "THE FIRST YEAR WAS.", "big y"), "slam", "thud")
p.shot(q, T, "street", "D", (1.0, 1.1)); p.add(k("close", "tell"), T, at(96, 300, 76, "YOUR CITY +<br>YOUR YEAR TWO<br>CHANGE?", "big y") + at(96, 550, 46, "Tell us in the comments", "lab") + '<div class="ab" style="left:1010px;top:300px;width:800px;height:450px;border:6px solid rgba(255,255,255,.85);border-radius:22px;background:rgba(4,11,28,.5)"></div>' + at(1010, 220, 50, "WATCH NEXT", "lab"), "up", "ding")

# ---------- write ----------
for p in P:
    mine = [s for s in sc if p.a <= s["start"] < p.b]; loc = json.loads(json.dumps(mine))
    for s in loc:
        s["start"] = p.t(s["start"])
        for w in s["words"]: w["abs"] = max(0, p.t(w["abs"])); w["absend"] = p.t(w["absend"])
    h, j = captions(loc, 7, 948, 50, 44)
    tail = '<div class="brand" style="right:48px;top:36px;font-size:24px;color:#fff;text-shadow:0 2px 8px #000">The American <b style="color:#FF8A96">Property</b> Report</div>'
    html = "\n".join(p.body) + h + tail; ids = re.findall(r'\bid="([^"]+)"', html); assert len(ids) == len(set(ids)), "duplicate id"
    D = H / f"part{p.i}"; D.mkdir(exist_ok=True)
    for f in ("hyperframes.json", "package.json", "meta.json"): shutil.copy(R / f, D / f)
    shutil.copytree(R / "assets/img", D / "assets/img", dirs_exist_ok=True)
    (D / "index.html").write_text(page(1920, 1080, round(p.b - p.a, 3), html, "\n".join(p.js) + "\n" + j, CSS))
json.dump({"T": T, "vo": [[s["file"], s["start"]] for s in sc], "fx": [[n, round(max(0, w), 2)] for n, w in fx]}, open(R / "audio.json", "w"))
print("ok", T, edges, len(fx)); print({i: round(st(i), 1) for i in order})
