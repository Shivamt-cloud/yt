"""Why a cheap Florida condo can cost more than a house (long, 1920x1080). Theme: an elevator going down, one cost per floor.
Writes part0..part3 (rendered side by side) and long/audio.json. All numbers come from mathcheck.py."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
from film import Film, at, bar, src
from mathcheck import N
d = lambda v: f"${round(v):,}"
assert [d(N[x]) for x in ("diff", "pc", "ph", "base", "house", "line", "over", "assess")] == ["$121,185", "$1,604", "$2,262", "$1,891", "$2,844", "$953", "$21", "$500"]
assert round(N["loan950"], -4) == 140_000 and round(N["total"], -1) == 3340
F = Film(H, ["line", "law", "cash"]); P, st, end, k, fx = F.parts, F.st, F.end, F.k, F.fx
y = lambda t: f'<span class="y">{t}</span>'
r = lambda t: f'<span class="r">{t}</span>'
g = lambda t: f'<span class="g">{t}</span>'

CSS = """.door{position:absolute;top:0;width:961px;height:1080px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0 2px,rgba(0,0,0,.05) 2px 5px),linear-gradient(90deg,#5E6875,#A9B4C1 45%,#7B8693 70%,#59636F)}
.disp{position:absolute;left:660px;top:300px;width:600px;height:360px;background:#0A0D12;border:12px solid #39424E;border-radius:30px;text-align:center;font-family:Montserrat;font-weight:900;color:#FFB02E;box-shadow:0 20px 70px rgba(0,0,0,.6),inset 0 0 50px rgba(255,150,0,.18)}
.disp b{display:block;font-size:210px;line-height:1.05;letter-spacing:-.04em;padding-top:12px}.disp i{font-style:normal;font-size:50px;color:#fff}
.flo{position:absolute;left:48px;top:32px;background:#0A0D12;border:3px solid #39424E;border-radius:14px;padding:9px 24px 11px;font-family:Montserrat;font-weight:900;font-size:31px;color:#FFB02E}.flo span{color:#fff;padding-left:12px}
.vs{position:absolute;top:150px;width:800px;height:720px;border-radius:28px;background:rgba(6,15,36,.88);padding:32px 46px;box-shadow:0 20px 70px rgba(0,0,0,.5)}
.vs h3{font-family:Montserrat;font-weight:900;font-size:54px;margin-bottom:14px}"""
FLOORS = {"top": ("5", "THE PRICE"), "loan": ("4", "THE LOAN"), "fee": ("3", "THE FEE"), "reserve": ("2", "THE SAVINGS"), "basement": ("B1", "THE BILL"), "exit": ("B2", "LOCKED DOOR")}


def door(p, sid):
    """Elevator doors close, show the floor, and open on the next scene."""
    n, name = FLOORS[sid]; i = p.new(); a = st(sid) - .5
    p.body.append(f'<div class="clip" style="z-index:50" id="{i}" data-start="{p.t(a):.3f}" data-duration="1.75"><div class="door" id="{i}l" style="left:0;border-right:5px solid #2C343E"></div><div class="door" id="{i}r" style="left:959px;border-left:5px solid #2C343E"></div><div class="disp" id="{i}d"><b>&#9660; {n}</b><i>{name}</i></div></div>')
    t = p.t(a)
    p.js.append(f"tl.fromTo('#{i}l',{{x:-965}},{{x:0,duration:.32,ease:'power3.in'}},{t:.3f});tl.fromTo('#{i}r',{{x:965}},{{x:0,duration:.32,ease:'power3.in'}},{t:.3f});tl.fromTo('#{i}d',{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.15}},{t+.3:.3f});tl.to('#{i}d',{{opacity:0,duration:.15}},{t+1.2:.3f});tl.to('#{i}l',{{x:-965,duration:.42,ease:'power2.inOut'}},{t+1.25:.3f});tl.to('#{i}r',{{x:965,duration:.42,ease:'power2.inOut'}},{t+1.25:.3f});")
    fx.extend([("thud", a + .28), ("ding", a + .45)])


def floors():
    """The small floor sign in the corner."""
    keys = list(FLOORS); stop = st("turn")
    for n, s in enumerate(keys):
        a, b = st(s) + .6, (st(keys[n + 1]) if n + 1 < len(keys) else stop)
        for p in P:
            u, v = max(a, p.a), min(b, p.b)
            if v - u > .3: p.add(u, v, f'<div class="flo">&#9660; {FLOORS[s][0]}<span>{FLOORS[s][1]}</span></div>', "none")


def versus(p, a, b, left, right):
    """Condo and house cards side by side. Items: (label, value, time)"""
    for x, name, col, items in ((110, "CONDO", "y", left), (1010, "HOUSE", "g", right)):
        ids = [p.new() for _ in items]
        p.add(a, b, f'<div class="vs" style="left:{x}px"><h3 class="{col}">{name}</h3>' + "".join(f'<div class="row" id="{i}"><span>{l}</span><b>{v}</b></div>' for i, (l, v, _) in zip(ids, items)) + "</div>", "up")
        for i, (_, _, w) in zip(ids, items): p.show("#" + i, w)


# ---------- PART 0: the bargain ----------
p = P[0]
a, b, c = k("hook", "hundred"), k("hook", "listed"), k("hook", "it")
p.shot(0, a - .15, "tower", "L", (1.0, 1.1)); p.add(.02, a - .15, at(96, 250, 62, "NORTH MIAMI, FLORIDA", "lab", "color:#FFC857") + at(90, 340, 150, "ONE BUILDING.<br>ONE BILL.", "big", "line-height:1.02"), "none")
p.shot(a - .15, b, "couple", "L", (1.0, 1.12)); p.add(a, b, at(80, 285, 205, "$134,000", "big y"), "slam", "thud"); p.add(k("hook", "each"), b, at(90, 530, 130, "EACH.", "big r"), "slam", "thud")
p.shot(b, end("hook"), "room", "L", (1.12, 1.0)); p.add(k("hook", "three"), end("hook"), at(96, 210, 56, "ASKING PRICE", "lab") + at(90, 280, 180, "$350,000", "big"), "up", "tick")
i = p.new(); p.add(c, end("hook"), at(96, 510, 56, "SOLD FOR", "lab") + f'<div class="ab big r" id="{i}" style="left:90px;top:580px;font-size:230px">$350,000</div>', "up"); p.count("#" + i, 350000, 110000, k("hook", "hundred", 3) - .1, .8); fx.append(("thud", k("hook", "ten")))
q, z, e = k("promise", "because"), k("promise", "share"), k("promise", "today")
p.shot(st("promise"), k("promise", "building"), "room", "N", (1.0, 1.08)); p.shot(k("promise", "building") - .1, q, "facade", "N", (1.0, 1.1))
p.shot(q, z - .2, "room", "D", (1.1, 1.0)); p.add(k("promise", "two"), z - .2, at(0, 330, 160, "YOU BUY " + y("2 THINGS"), "big", "width:1920px;text-align:center"), "slam", "thud"); p.add(k("promise", "home"), z - .2, at(0, 560, 74, "1. THE HOME YOU SEE", "lab", "width:1920px;text-align:center"), "up", "tick")
p.shot(z - .2, e, "garage", "L", (1.0, 1.14)); p.add(z, e, at(90, 320, 110, "2. A SHARE OF<br>THE BUILDING", "big y"), "slam", "thud")
p.shot(e, end("promise"), "tower", "L", (1.12, 1.0)); p.add(k("promise", "floor"), end("promise") - .5, at(90, 330, 130, "GOING DOWN &#9660;", "big y"), "up", "ding")
# price
q = k("top", "so"); door(p, "top")
p.shot(st("top"), k("top", "the", 3), "tower", "L", (1.0, 1.08))
for w, w1, w2, im, lab, v in ((k("top", "middle"), k("top", "middle", 2) - .3, k("top", "two"), "room", "MIDDLE FLORIDA CONDO OR TOWNHOUSE", "$295,000"), (k("top", "middle", 2) - .3, q, k("top", "four"), "house", "MIDDLE FLORIDA HOUSE", "$416,185")):
    p.shot(w - .1, w1, im, "L", (1.0, 1.08)); p.add(w, w1, at(96, 250, 52, lab, "lab", "color:#FFC857"), "up"); p.add(w2, w1, at(90, 340, 250, v), "slam", "thud"); p.add(w, w1, src("Florida Realtors, November 2026 medians"), "none")
p.shot(q, end("top"), "tower", "L", (1.0, 1.1), (0, -20)); p.add(k("top", "hundred", 3), end("top"), at(90, 260, 230, "$121,000", "big g") + at(96, 500, 90, "CHEAPER?", "lab"), "slam", "thud")
q = k("tempt", "at"); w = k("tempt", "so")
p.shot(st("tempt"), q, "glass", "L", (1.0, 1.08)); p.add(k("tempt", "lower"), q, at(90, 260, 170, "PRICES DOWN", "big y") + at(96, 460, 64, "3 months in a row, year over year", "lab") + src("Florida Realtors: September -1.8%, October -3.3%, November -1.4%"), "up", "tick")
p.shot(q, w, "facade", "D", (1.0, 1.08)); gg = [p.new() for _ in range(2)]
p.add(q, w, at(96, 170, 58, "MONTHS TO SELL EVERYTHING LISTED", "lab") + "".join(f'<div class="ab lab" style="left:96px;top:{345+n*210}px;font-size:56px">{nm}</div><div class="ab" id="{gg[n]}" style="left:460px;top:{310+n*210}px;height:130px;width:0;border-radius:14px;background:{col}"></div>' for n, (nm, col) in enumerate((("CONDOS", "#FFC857"), ("HOUSES", "#5BE3A6")))) + src("Florida Realtors, November 2026: condos and townhouses 8.2, houses 4.6"), "up")
for n, (ww, v, t) in enumerate(((k("tempt", "eight"), 984, "8.2"), (k("tempt", "under"), 552, "4.6"))):
    p.js.append(f"grow('#{gg[n]}',{p.t(ww)},{v},.8);"); p.add(ww + .6, w, at(480 + v, 310 + n * 210, 120, t), "up", "thud")
p.shot(w, end("tempt"), "room", "N", (1.0, 1.1)); p.add(k("tempt", "bargain"), end("tempt") - .5, bar("BARGAIN OF THE DECADE?"), "left", "tick")
# loan
door(p, "loan"); p.shot(st("loan"), end("loan"), "desk", "D", (1.0, 1.1)); q = k("loan", "the", 3); e = end("loan")
p.add(k("loan", "worked"), k("loan", "condo") - .1, at(96, 210, 56, "WORKED EXAMPLE", "lab", "color:#FFC857") + at(90, 300, 190, "20% DOWN"), "up", "tick"); p.add(k("loan", "seven"), k("loan", "condo") - .1, at(90, 530, 190, "7.21%", "big y") + at(96, 740, 48, "30-YEAR AVERAGE RATE", "lab") + src("Freddie Mac, December 24, 2026"), "up", "tick")
p.add(k("loan", "condo"), e, at(96, 200, 56, "LOAN PAYMENT, A MONTH", "lab") + at(96, 330, 60, "CONDO", "lab", "color:#FFC857") + at(90, 400, 210, "$1,604"), "up", "thud"); p.add(k("loan", "house"), e, at(1050, 330, 60, "HOUSE", "lab", "color:#5BE3A6"), "up"); p.add(k("loan", "two"), e, at(1044, 400, 210, "$2,262"), "slam", "thud")
e = end("basics"); q = k("basics", "the", 5); w = k("basics", "tax")
p.shot(st("basics"), e, "desk", "D", (1.1, 1.0), snd=False); z = k("basics", "ahead") - .5
versus(p, st("basics") + .2, z, [("Loan", "$1,604", st("basics") + .3), ("Property tax", "$192", w), ("Insurance", "$96", k("basics", "insurance")), ("A MONTH", y("$1,891"), k("basics", "one"))],
       [("Loan", "$2,262", st("basics") + .3), ("Property tax", "$271", w + .15), ("Insurance", "$311", k("basics", "insurance") + .15), ("A MONTH", g("$2,844"), k("basics", "two"))])
p.add(w, z, src("Tax 0.78% (Tax Foundation). Condo policy: NAIC, 2023 data. House policy: Florida OIR, Sept 2026"), "up")
p.add(z, e, at(96, 220, 70, "THE CONDO IS AHEAD BY", "lab"), "up"); p.add(k("basics", "nine"), e, at(80, 330, 380, "$953", "big g") + at(96, 720, 60, "A MONTH", "lab"), "slam", "thud")
p.shot(st("remember"), end("remember"), "tower", "L", (1.0, 1.12)); p.add(k("remember", "nine"), end("remember") - .5, at(80, 260, 400, "$953", "big y"), "slam", "thud"); p.add(k("remember", "listing"), end("remember") - .5, at(96, 690, 60, "NOT ON ANY LISTING", "lab"), "up", "tick")
# fee
door(p, "fee"); q = k("fee", "in"); w = k("fee", "that")
p.shot(st("fee"), w, "glass", "L", (1.0, 1.06)); p.add(k("fee", "every"), w, at(90, 280, 150, "THE MONTHLY<br>FEE", "big y"), "up", "tick")
p.shot(w, q, "glass", "D", (1.06, 1.14), snd=False); p.lines(q, [("Building insurance", k("fee", "insures")), ("Elevator", k("fee", "elevator")), ("Pool", k("fee", "pool")), (y("Saving for a new roof?"), k("fee", "supposed"))], y=230, step=150, size=84)
p.shot(q, end("fee"), "tower", "L", (1.0, 1.1)); p.add(q, end("fee"), at(96, 220, 52, "MIDDLE FEE, MIAMI CONDO LISTINGS", "lab"), "up"); p.add(k("fee", "nine"), end("fee"), at(80, 310, 380, "$974", "big y") + at(96, 700, 60, "A MONTH", "lab") + src("4,394 listings, Sept 7, 2026 (PBP Real Estate / BeachesMLS)"), "slam", "thud")

# ---------- PART 1: the fee, the savings ----------
p = P[1]; e = end("line"); q = k("line", "the", 2)
q = k("line", "home") - .2; p.shot(st("line") - .12, q, "tower", "D", (1.1, 1.0)); w = k("line", "gone")
p.add(k("line", "nine"), q, at(96, 250, 60, "FEE", "lab") + at(90, 320, 260, "$974", "big y"), "up", "tick"); p.add(k("line", "nine", 2), q, at(1050, 250, 60, "CONDO'S LEAD", "lab") + at(1044, 320, 260, "$953", "big g"), "up", "tick"); p.add(w, q, at(0, 640, 170, "LEAD: GONE", "big r", "width:1920px;text-align:center"), "slam", "thud")
p.shot(q, e, "desk", "D", (1.0, 1.08))
p.add(q + .1, e, at(110, 200, 56, "CONDO + FEE", "lab", "color:#FFC857") + at(104, 270, 220, "$2,865") + at(1010, 200, 56, "HOUSE", "lab", "color:#5BE3A6") + at(1004, 270, 220, "$2,844") + src("Example: statewide median prices with Miami's median listing fee"), "up"); p.add(k("line", "twentyone"), e, at(0, 570, 170, "CONDO COSTS " + r("$21 MORE"), "big", "width:1920px;text-align:center;font-size:126px"), "slam", "thud")
q, w = k("fairhouse", "part"), k("fairhouse", "but")
p.shot(st("fairhouse"), q, "house", "L", (1.0, 1.1)); p.add(k("fairhouse", "roof"), q, at(90, 280, 130, "HOUSES NEED<br>ROOFS TOO", "big g"), "up", "tick")
p.shot(q, w, "facade", "L", (1.0, 1.08)); p.lines(w, [("Part of the fee is normal upkeep", q), ("Many buildings charge far less", k("fairhouse", "many"))], y=330, step=140, size=64)
p.shot(w, end("fairhouse"), "letter", "N", (1.0, 1.12)); p.add(k("fairhouse", "one"), end("fairhouse"), bar("ONE PAINFUL DIFFERENCE"), "left", "tick")
q = k("forever", "but"); p.shot(st("forever"), q, "desk", "L", (1.1, 1.0)); p.add(k("forever", "nine"), q, at(90, 220, 170, "$950 FEE", "big y"), "up", "tick"); p.add(k("forever", "another"), q, at(96, 430, 60, "= THE SAME MONTHLY BITE AS", "lab"), "up"); p.add(k("forever", "hundred", 2), q, at(90, 520, 200, "$140,000", "big") + at(96, 730, 60, "MORE MORTGAGE", "lab") + src("At 7.21% for 30 years, principal and interest"), "slam", "thud")
p.shot(q, end("forever"), "night", "D", (1.0, 1.1)); i = p.new(); w = k("forever", "off")
p.add(q, end("forever"), at(96, 200, 60, "MORTGAGE", "lab") + '<div class="ab" style="left:560px;top:205px;width:1000px;height:70px;border-radius:14px;background:linear-gradient(90deg,#5BE3A6,#2f8f68)"></div>' + at(560, 290, 40, "30 YEARS, THEN IT ENDS", "lab"), "up")
p.add(k("forever", "fee", 2), end("forever"), at(96, 470, 60, "THE FEE", "lab", "color:#FF6B73") + f'<div class="ab" id="{i}" style="left:560px;top:475px;width:0;height:70px;border-radius:14px 0 0 14px;background:linear-gradient(90deg,#FFC857,#FF6B73)"></div>', "up", "whoosh"); p.js.append(f"grow('#{i}',{p.t(k('forever','fee',2))},1400,3.2);"); p.add(k("forever", "never"), end("forever"), at(560, 580, 130, "NEVER ENDS", "big r"), "slam", "thud")
q = k("twist", "in"); w = k("twist", "buildings", 2)
p.shot(st("twist"), q, "glass", "L", (1.0, 1.1)); p.add(k("twist", "low"), q, at(90, 270, 170, "LOW FEE =", "big") + at(90, 460, 170, "GOOD?", "big g"), "up", "tick"); p.add(k("twist", "backwards"), q, at(90, 690, 90, "BACKWARDS.", "big r"), "slam", "thud")
half = lambda x, im, pos, lab, v, col: f'<div class="ab" style="left:{x}px;top:0;width:960px;height:1080px;overflow:hidden;background:url(assets/img/{im}.jpg) {pos}/cover"><div class="full" style="background:linear-gradient(rgba(4,11,28,.45),rgba(4,11,28,.1) 50%,rgba(4,11,28,.8))"></div><div class="ab lab" style="left:0;width:960px;text-align:center;top:560px;font-size:52px">{lab}</div><div class="ab big {col}" style="left:0;width:960px;text-align:center;top:640px;font-size:230px">{v}</div></div>'
p.shot(q, w, "tower", "D", (1.0, 1.06), snd=False); p.add(k("twist", "two"), end("twisttwo") - 14.0, half(0, "glass", "75% 50%", "BUILT 2005 OR LATER", "", ""), "up", "whoosh"); p.add(k("twist", "twelve"), end("twisttwo") - 14.0, half(0, "glass", "75% 50%", "BUILT 2005 OR LATER", "$1,265", "y"), "none", "thud")
p.add(w, end("twisttwo") - 14.0, half(960, "facade", "80% 50%", "BUILT BEFORE 1995", "", ""), "up", "whoosh"); p.add(k("twist", "five", 2), end("twisttwo") - 14.0, half(960, "facade", "80% 50%", "BUILT BEFORE 1995", "$550", "r") + src("Median monthly fee, Miami listings, Sept 2026 (PBP / BeachesMLS)"), "none", "thud")
w1, w2, w3 = end("twisttwo") - 14.0, k("twisttwo", "but"), k("twisttwo", "so")
p.shot(w1 - .3, w2, "glass", "N", (1.0, 1.08)); p.add(k("twisttwo", "pools"), w2, bar("MORE POOLS, GYMS, STAFF"), "left", "tick")
p.shot(w2, w3, "facade", "L", (1.0, 1.16)); p.add(k("twisttwo", "more", 4), w3, at(90, 280, 110, "MORE REPAIRS", "big r"), "up", "tick"); p.add(k("twisttwo", "less"), w3, at(90, 420, 110, "HALF THE MONEY", "big y"), "up", "thud")
p.shot(w3, end("twisttwo") - .5, "letter", "D", (1.0, 1.14)); p.add(k("twisttwo", "well"), end("twisttwo") - .5, at(96, 270, 76, "LOW FEE = " + g("WELL RUN"), "lab"), "up", "tick"); p.add(k("twisttwo", "bill"), end("twisttwo") - .5, at(96, 400, 76, "OR", "lab") + at(90, 510, 140, "A BILL NOT<br>MAILED YET", "big r"), "slam", "thud")
# savings jar
JAR = lambda i: f'''<svg class="ab" style="left:1130px;top:150px" width="600" height="720" viewBox="0 0 600 720"><defs><clipPath id="{i}cp"><rect x="70" y="120" width="460" height="560" rx="60"/></clipPath></defs><rect x="120" y="30" width="360" height="80" rx="22" fill="#C9D4E6"/><rect x="250" y="56" width="100" height="18" rx="9" fill="#0A1F44"/><rect x="70" y="120" width="460" height="560" rx="60" fill="rgba(200,215,240,.16)" stroke="#E7EEFA" stroke-width="12"/><g clip-path="url(#{i}cp)"><rect id="{i}w" x="50" y="660" width="500" height="600" fill="#FFC857"/></g><text x="300" y="430" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="62" fill="#fff" stroke="#0A1F44" stroke-width="10" paint-order="stroke">RESERVE</text></svg>'''
door(p, "reserve"); e = end("reserve"); w = k("reserve", "until"); q = k("reserve", "for", 2)
p.shot(st("reserve"), w, "glass", "D", (1.0, 1.08)); p.add(st("reserve") + .6, w, JAR("j1"), "up"); p.js.append(f"tl.fromTo('#j1w',{{attr:{{y:200}}}},{{attr:{{y:610}},duration:2.4,ease:'power1.inOut'}},{p.t(k('reserve','skip'))});")
p.lines(q, [("The roof", k("reserve", "roof")), ("The pipes", k("reserve", "pipes")), ("The concrete", k("reserve", "concrete"))], y=280, step=140, size=90)
p.add(q, w, at(96, 260, 64, "OWNERS COULD VOTE TO", "lab"), "up"); p.add(k("reserve", "skip"), w, at(90, 360, 210, "SKIP IT", "big r"), "slam", "thud"); p.add(k("reserve", "low"), w, at(96, 620, 64, "FEE STAYS LOW. EVERYONE HAPPY.", "lab", "color:#5BE3A6"), "up", "tick")
p.shot(w, e, "garage", "N", (1.0, 1.15))
# Surfside: quiet, no effects
p.shot(st("surfside"), end("surfside"), "beach", "N", (1.0, 1.07), snd=False); q = k("surfside", "only")
p.add(k("surfside", "champlain"), k("surfside", "ninetyeight") - .15, at(96, 330, 76, "Champlain Towers South", "lab") + at(96, 440, 52, "Surfside, Florida. June 24, 2021", "lab", "font-weight:600"), "up"); p.add(k("surfside", "ninetyeight"), q, at(96, 360, 84, "98 people died.", "lab"), "up")
p.add(k("surfside", "fifteen"), end("surfside"), at(96, 300, 60, "Repairs owners had been told to pay for: $15 million", "lab"), "up"); p.add(k("surfside", "eighty"), end("surfside"), at(96, 420, 60, "Each share: about $80,000 to $336,000", "lab") + src("April 2021 assessment letter, reported by CNN and NPR"), "up")

# ---------- PART 2: the law, the bill ----------
p = P[2]; e = end("law"); q = k("law", "and", 2)
p.shot(st("law") - .12, k("law", "a", 2), "facade", "L", (1.0, 1.1)); p.add(k("law", "three"), k("law", "a", 2), at(90, 280, 160, "3+ STORIES", "big y"), "slam", "thud")
w = k("law", "and", 2); p.shot(k("law", "a", 2), e, "garage", "L", (1.0, 1.16)); p.add(k("law", "a", 2), w, at(96, 170, 58, "STRUCTURAL INTEGRITY RESERVE STUDY", "lab", "color:#FFC857"), "up")
p.lines(w, [("1. Inspect the building", k("law", "inspects")), ("2. List the big items", k("law", "lists")), ("3. Work out what to save", k("law", "works"))], y=330, step=140, size=74)
p.add(w, e, at(90, 330, 170, "NO MORE<br>SKIPPING", "big r") + src("Florida Statutes 718.112(2)(f) and (g)"), "slam", "thud")
q, w = k("deadline", "but"), k("deadline", "early"); e = end("deadline")
p.shot(st("deadline"), q, "meeting", "D", (1.0, 1.08)); p.add(k("deadline", "twenty"), q, at(90, 260, 120, "END OF 2025", "big y") + at(96, 410, 60, "Most buildings", "lab"), "up", "tick"); p.add(k("deadline", "some"), q, at(96, 540, 60, "Some got extra time", "lab"), "up", "tick")
cal = '<div class="cal" style="left:1240px;top:220px"><i>DEC 2026</i><b>31</b></div>'
p.shot(q, w, "tower", "L", (1.0, 1.12)); p.add(k("deadline", "december"), w, cal + at(90, 290, 150, "FINAL DATE", "big r") + src("Florida Statutes 718.112(2)(g)"), "slam", "thud"); p.add(k("deadline", "arrived"), w, at(90, 480, 110, "IT HAS ARRIVED.", "big"), "up", "tick")
p.shot(w, e, "meeting", "D", (1.08, 1.0)); p.add(k("deadline", "third"), e, at(80, 250, 330, "ABOUT 1/3", "big y", "font-size:270px") + at(96, 560, 58, "OF ASSOCIATIONS HAD REPORTED BY FEB 2025", "lab") + src("4,096 of 11,270+, self-reported (state regulator, via Florida Politics). Newer count not available"), "slam", "thud")
# chain
e = end("domino"); q = k("domino", "and"); p.shot(st("domino"), e, "garage", "D", (1.1, 1.0)); ids = [p.new() for _ in range(3)]
p.add(st("domino"), q, "".join(f'<div class="ab" id="{i}" style="left:{100+n*600}px;top:330px;width:520px;height:300px;border-radius:28px;background:{c_};color:#0A1F44;font-family:Montserrat;font-weight:900;text-align:center;font-size:64px;line-height:1.1;padding-top:78px;box-shadow:0 20px 60px rgba(0,0,0,.5)">{t}</div>' for n, (i, t, c_) in enumerate(zip(ids, ("STUDY<br>FINDS WORK", "WORK NEEDS<br>MONEY", "SAVINGS<br>TOO SHORT"), ("#fff", "#FFC857", "#FF8A96")))), "none")
for i, ww in zip(ids, (k("domino", "study"), k("domino", "work", 2), k("domino", "savings"))): p.show("#" + i, ww, "thud")
p.lines(e - .5, [("1. Raise the fee", k("domino", "raise")), ("2. Borrow", k("domino", "borrow")), (r("3. Special assessment"), k("domino", "send"))], y=300, step=170, size=110, start=q)
door(p, "basement"); q = k("basement", "split"); e = end("basement")
p.shot(st("basement"), k("basement", "in"), "garage", "L", (1.0, 1.08)); p.add(st("basement") + .9, k("basement", "in"), at(90, 290, 150, "SPECIAL<br>ASSESSMENT", "big r"), "slam")
p.shot(k("basement", "in"), e, "tower", "L", (1.0, 1.12)); i = p.new(); p.add(k("basement", "thirty"), q, at(80, 270, 250, "$30 MILLION", "big y", "font-size:190px"), "slam", "thud"); p.add(k("basement", "roof"), q, at(96, 510, 64, "Roof and outside walls", "lab"), "up", "tick")
p.add(q, e, at(96, 220, 64, "SPLIT BETWEEN THE OWNERS", "lab") + f'<div class="ab big r" id="{i}" style="left:80px;top:320px;font-size:240px">$0</div>' + at(96, 590, 80, "EACH", "lab") + src("The Cricket Club, 2024, reported by The Wall Street Journal and others"), "up"); p.count("#" + i, 0, 134000, k("basement", "hundred"), .9); fx.append(("thud", k("basement", "hundred") + .8))
q = k("assess", "our", 2); e = end("assess"); p.shot(st("assess"), q, "letter", "L", (1.0, 1.12)); p.add(k("assess", "thirty"), q, at(90, 230, 210, "$30,000", "big y"), "up", "tick"); p.add(k("assess", "five"), q, at(96, 460, 60, "5 YEARS, NO INTEREST", "lab"), "up", "tick"); p.add(k("assess", "five", 2), q, at(90, 570, 210, "+$500", "big r") + at(720, 660, 60, "A MONTH", "lab"), "slam", "thud")
p.shot(q, e, "desk", "D", (1.0, 1.08)); gg = [p.new() for _ in range(2)]; B0 = 850
def tower(i, x, parts, w):
    yy, h = B0, ""
    for lab, v, col in parts:
        hh = v * .165; yy -= hh; h += f'<div class="ab" style="left:0;top:{yy-B0+600:.0f}px;width:520px;height:{hh:.0f}px;background:{col};color:#0A1F44;font-family:Montserrat;font-weight:900;font-size:38px;display:flex;align-items:center;justify-content:center;border-bottom:3px solid rgba(255,255,255,.6)">{lab}</div>'
    return f'<div class="ab" id="{i}" style="left:{x}px;top:{B0-600}px;width:520px;height:600px">{h}</div>'
p.add(q, e, tower(gg[0], 300, (("HOME $1,891", 1891, "#FFC857"), ("FEE $950", 950, "#FF9F5A"), ("ASSESSMENT $500", 500, "#FF6B73")), 0) + tower(gg[1], 1100, (("HOUSE $2,844", 2844, "#5BE3A6"),), 0), "none")
for i, ww in zip(gg, (k("assess", "cheap"), k("assess", "cheap") + .4)): p.js.append(f"tl.fromTo('#{i}',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.8,ease:'power3.out'}},{p.t(ww):.2f});")
p.add(k("assess", "three"), e, at(300, 165, 110, "$3,340", "big y", "width:520px;text-align:center"), "slam", "thud"); p.add(k("assess", "almost"), e, at(1100, 185, 100, "~$500 LESS", "big g", "font-size:84px;width:520px;text-align:center"), "slam", "thud")
door(p, "exit"); q = k("exit", "the"); e = end("exit"); p.shot(st("exit"), q, "garage", "N", (1.1, 1.0)); p.shot(q, e, "night", "L", (1.0, 1.08)); p.add(k("exit", "loan"), k("exit", "building"), at(90, 300, 130, "THE BANK CHECKS<br>THE BUYER", "big"), "up", "tick"); p.add(k("exit", "building"), e, at(90, 300, 130, "AND THE<br>BUILDING", "big y"), "slam", "thud")
e = end("fannie"); q = k("fannie", "it")
p.shot(st("fannie"), k("fannie", "a"), "desk", "L", (1.0, 1.08)); p.add(k("fannie", "fannie"), k("fannie", "a"), at(90, 260, 150, "FANNIE MAE", "big"), "up", "tick"); p.add(k("fannie", "january"), k("fannie", "a"), at(90, 470, 150, "JAN 4, 2027", "big y") + at(96, 650, 54, "New loan applications", "lab"), "slam", "thud")
z = k("fannie", "other") - .2
p.shot(k("fannie", "a"), z, "tower", "D", (1.0, 1.08)); p.add(k("fannie", "fifteen"), z, at(980, 330, 380, "15%", "big y") + at(990, 720, 54, "OF BUDGET INTO SAVINGS", "lab"), "slam", "thud"); p.add(q, z, at(110, 380, 300, "10%", "big", "opacity:.7") + at(120, 720, 54, "BEFORE", "lab") + at(720, 430, 190, "&rarr;"), "up", "tick")
p.shot(z, e, "garage", "L", (1.0, 1.12)); p.add(k("fannie", "recent"), e, at(96, 240, 60, "THE OTHER WAY TO PASS", "lab", "color:#FFC857") + at(90, 330, 120, "A RECENT STUDY,<br>FUNDED AT THE<br>TOP LEVEL", "big") + src("Fannie Mae condo reserve requirements, summarized by Varnum LLP, Nov 2026"), "up", "tick")

# ---------- PART 3: the way out ----------
p = P[3]; q, w = k("cash", "in"), k("cash", "thats"); e = end("cash")
p.shot(st("cash") - .12, q, "night", "D", (1.0, 1.1)); p.lines(q, [("Building fails the test", k("cash", "fails")), ("Fewer buyers", k("cash", "fewer")), (r("Lower price"), k("cash", "lower"))], y=280, step=160, size=96)
p.shot(q, w, "glass", "L", (1.0, 1.08)); p.add(k("cash", "half"), w, at(80, 250, 350, "53.9%", "big y", "font-size:300px") + at(96, 580, 58, "PAID ALL CASH, NOVEMBER", "lab") + src("Florida Realtors: 3,134 of 5,818 condo and townhouse sales"), "slam", "thud")
i = p.new(); p.shot(w, e, "room", "D", (1.1, 1.0)); p.add(w, e, f'<div class="ab big r" id="{i}" style="left:0;width:1920px;text-align:center;top:360px;font-size:300px">$350,000</div>', "up"); p.count("#" + i, 350000, 110000, k("cash", "hundred", 2), 1.0); fx.append(("thud", k("cash", "ten")))
q = k("turn", "some"); w = k("turn", "you", 2); p.shot(st("turn"), q, "tower", "L", (1.0, 1.08)); p.add(k("turn", "no"), q, at(90, 280, 380, "NO.", "big g"), "slam", "thud")
p.shot(q, w, "room", "L", (1.0, 1.08)); p.lines(w, [("Did the work", k("turn", "work")), ("Saved the money", k("turn", "saved")), ("Told the truth", k("turn", "told"))], y=280, step=140, size=88); p.add(k("turn", "bargains"), w, at(90, 720, 110, "REAL BARGAINS", "big g"), "slam", "ding")
p.shot(w, end("turn"), "tower", "L", (1.1, 1.0)); p.add(k("turn", "building"), end("turn"), at(90, 280, 130, "1. THE BUILDING", "big y"), "up", "thud"); p.add(k("turn", "apartment"), end("turn"), at(90, 450, 130, "2. THE APARTMENT", "big"), "up", "tick")


def tip(p, a, b, n, big, small, img, z=(1.0, 1.1)):
    p.shot(a, b, img, "L", z); p.add(a + .1, b, f'<div class="ab big" style="left:90px;top:180px;width:190px;height:190px;border-radius:50%;background:#D7263D;text-align:center;font-size:130px;line-height:180px">{n}</div>' + at(96, 420, 92, big, "big") + at(96, 650, 50, small, "lab", "color:#FFC857"), "left", "ding")


a = k("checkone", "one"); b = k("checkone", "two"); tip(p, st("checkone"), b, 1, "ASK FOR THE<br>RESERVE STUDY", "Should be saved vs. really saved", "garage")
tip(p, b, end("checkone"), 2, "READ 12 MONTHS<br>OF BOARD MINUTES", "Assessments get talked about first", "meeting")
b = k("checktwo", "four"); tip(p, st("checktwo"), b, 3, "ANY ASSESSMENT?<br>WHO PAYS IT?", "Get the answer in writing", "letter"); tip(p, b, end("checktwo"), 4, "WOULD THE<br>BUILDING PASS?", "Ask a lender before you offer", "desk")
z = k("sevenday", "seven", 2)
tip(p, st("sevenday"), k("sevenday", "seven"), 5, "USE YOUR<br>EXIT", "Florida resale condos", "glass")
p.shot(k("sevenday", "seven"), z, "tower", "D", (1.0, 1.08)); bx = [p.new() for _ in range(7)]
p.add(k("sevenday", "seven"), z, at(0, 200, 150, "7 DAYS TO CANCEL", "big y", "width:1920px;text-align:center") + "".join(f'<div class="ab" id="{i}" style="left:{180+n*225}px;top:450px;width:200px;height:200px;border-radius:26px;background:#fff;color:#0A1F44;text-align:center;font-family:Montserrat;font-weight:900;font-size:120px;line-height:195px">{n+1}</div>' for n, i in enumerate(bx)) + at(0, 710, 50, "Not counting weekends and legal holidays", "lab", "width:1920px;text-align:center") + src("After signing and receiving the documents. Florida Statutes 718.503(2)"), "up", "thud")
for n, i in enumerate(bx): p.show("#" + i, k("sevenday", "days") + .3 + n * .22, "tick")
p.shot(z, end("sevenday"), "room", "N", (1.0, 1.12)); p.add(k("sevenday", "sofa") - .3, end("sevenday"), bar("...CHOOSING A SOFA"), "left", "tick")
# the line
e = end("lastline"); p.shot(st("lastline"), e, "tower", "D", (1.0, 1.08)); q = k("lastline", "nine"); w = k("lastline", "find"); i = p.new()
p.add(q, w, f'<div class="ab" id="{i}" style="left:120px;top:508px;width:0;height:14px;background:#FFC857;border-radius:7px"></div>' + at(1420, 380, 130, "$953", "big y"), "none", "whoosh"); p.js.append(f"grow('#{i}',{p.t(q)},1680,.7);")
p.add(k("lastline", "above"), w, at(130, 250, 88, "FEE ABOVE: " + r("CONDO COSTS MORE"), "big"), "up", "thud"); p.add(k("lastline", "below"), w, at(130, 600, 88, "FEE BELOW: " + g("CONDO CHEAPER"), "big") + src("Our example only. Your price, rate, tax and insurance will move the line"), "up", "tick")
p.add(w, e, at(0, 400, 140, "FIND YOUR OWN LINE", "big y", "width:1920px;text-align:center"), "slam", "thud")
q, w = k("close", "if"), k("close", "and", 2); p.shot(st("close"), q, "couple", "L", (1.0, 1.1)); p.add(k("close", "great"), q, at(90, 250, 90, "CHEAP CONDO:<br>" + g("MAYBE GREAT"), "big"), "up", "tick"); p.add(k("close", "building"), q, at(90, 510, 90, "CHEAP BUILDING:<br>" + r("ALMOST NEVER"), "big"), "up", "thud")
p.shot(q, F.T, "glass", "D", (1.0, 1.1)); p.add(k("close", "tell"), F.T, at(96, 300, 76, "YOUR CITY +<br>YOUR MONTHLY<br>FEE?", "big y") + at(96, 550, 46, "Tell us in the comments", "lab"), "up", "ding"); p.add(k("close", "watch"), F.T, '<div class="ab" style="left:1010px;top:300px;width:800px;height:450px;border:6px solid rgba(255,255,255,.85);border-radius:22px;background:rgba(4,11,28,.5)"></div>' + at(1010, 220, 50, "WATCH NEXT", "lab"), "up", "tick")
floors(); F.write(CSS)
