"""Florida Amendment 3 (long, 1920x1080). Theme: four identical houses on one street; knock on each door to see its tax bill.
Writes part0..part3 (rendered side by side) and long/audio.json. All numbers come from mathcheck.py."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
import film
from film import Film, at, bar, src
from mathcheck import N
d = lambda v: f"${round(v):,}"
assert [d(N[x]) for x in ("dan26", "dan27", "dan28", "new28", "rent", "maria26", "maria28")] == ["$7,047", "$5,726", "$4,385", "$7,066", "$7,894", "$3,034", "$1,163"]
assert [d(N[x]) for x in ("dansave_mo", "gap_mo", "trap_mo", "gap4")] == ["$222", "$223", "$492", "$10,721"] and round(N["maria_val26"], -3) == 197_000 and .30 < N["school_share"] < .34
film.SH["L"] = "linear-gradient(90deg,rgba(4,11,28,.74),rgba(4,11,28,.42) 42%,rgba(4,11,28,0) 66%)"   # brighter than usual
BR = ["newone", "rentone", "options"]
F = Film(H, BR); st, end, k, fx = F.st, F.end, F.k, F.fx
P = lambda sid: F.parts[sum(F.order.index(sid) >= F.order.index(b) for b in BR)]
y = lambda t: f'<span class="y">{t}</span>'
r = lambda t: f'<span class="r">{t}</span>'
g = lambda t: f'<span class="g">{t}</span>'
SRC = "Example: $400,000 house, Tampa, final 2026 tax rates, before fees"

CSS = """.dr{position:absolute;inset:0;transform-origin:0 50%;box-shadow:inset 0 0 140px rgba(0,0,0,.45)}
.dr .p{position:absolute;border-radius:14px;box-shadow:inset 8px 8px 22px rgba(0,0,0,.35),inset -6px -6px 16px rgba(255,255,255,.22)}
.dr .n{position:absolute;left:0;width:1920px;top:270px;text-align:center;font-family:Montserrat;font-weight:900;font-size:480px;line-height:1;color:#F6CF6B;text-shadow:0 10px 0 #9A7420,0 26px 50px rgba(0,0,0,.6)}
.dr .k{position:absolute;right:440px;top:470px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF0B8,#D9A93A 45%,#7E5C14);box-shadow:0 14px 30px rgba(0,0,0,.5)}
.tg{position:absolute;width:440px;text-align:center;font-family:Montserrat;font-weight:900;border-radius:22px;padding:14px 0 18px;background:#fff;color:#0A1F44;box-shadow:0 16px 44px rgba(0,0,0,.45);letter-spacing:-.03em;line-height:1.05}
.tg i{display:block;font-style:normal;font-size:34px;letter-spacing:0;opacity:.75;margin-bottom:4px}
.no{position:absolute;width:120px;height:120px;border-radius:50%;background:#D7263D;border:7px solid #fff;color:#fff;text-align:center;font-family:Montserrat;font-weight:900;font-size:66px;line-height:100px;box-shadow:0 12px 34px rgba(0,0,0,.5)}
.sg{display:inline-block;background:#0B6B45;border:8px solid #fff;border-radius:24px;padding:14px 38px 18px;color:#fff;font-family:Montserrat;font-weight:900;box-shadow:0 14px 40px rgba(0,0,0,.5)}
.who{position:absolute;left:48px;top:32px;background:#0B6B45;border:4px solid #fff;border-radius:14px;padding:8px 24px 10px;font-family:Montserrat;font-weight:900;font-size:32px;color:#fff}
.cen{left:0;width:1920px;text-align:center}"""
X = [221, 720, 1205, 1692]                     # middle of each house in street.jpg
COL = ["#1D5FB4", "#B3202C", "#DE9A12", "#5F6B7A"]
sign = lambda x, yy, t, z=70: f'<div class="ab" style="left:{x}px;top:{yy}px;font-size:{z}px"><span class="sg">{t}</span></div>'
mid = lambda yy, z, t, c="big": f'<div class="ab {c} cen" style="top:{yy}px;font-size:{z}px">{t}</div>'


def tag(p, n, a, b, head, txt, col="#0A1F44", size=78, top=170, snd="tick"):
    """A price card floating over house n (0 to 3)."""
    p.add(a, b, f'<div class="tg" style="left:{min(max(X[n]-220,24),1456)}px;top:{top}px;font-size:{size}px;border-top:14px solid {COL[n]};color:{col}"><i>{head}</i>{txt}</div>', "up", snd)


def nums(p, a, b, on=None, step=.12):
    for n in range(4): p.add(a + n * step, b, f'<div class="no" style="left:{X[n]-60}px;top:395px;background:{COL[n]}{";transform:scale(1.35)" if n == on else ""}">{n+1}</div>', "up", "tick" if n == 0 or step > .2 else None)


def knock(sid, n, opens):
    """The front door fills the screen, two knocks, then it swings open on the person."""
    p = P(sid); a = max(st(sid) - .5, p.a); i = p.new(); o = opens - .1
    pan = "".join(f'<div class="p" style="left:{x}px;top:{t}px;width:{w}px;height:{h}px"></div>' for x, t, w, h in ((90, 60, 830, 130), (1000, 60, 830, 130), (90, 860, 830, 160), (1000, 860, 830, 160), (90, 240, 300, 570), (1530, 240, 300, 570)))
    p.body.append(f'<div class="clip" style="z-index:50;perspective:2200px" id="{i}" data-start="{p.t(a):.3f}" data-duration="{o+.75-a:.3f}"><div class="dr" id="{i}d" style="background:linear-gradient(100deg,{COL[n]},{COL[n]} 60%,rgba(0,0,0,.35) 130%),{COL[n]}">{pan}<div class="n">{n+1}</div><div class="k"></div></div></div>')
    if a > p.a: p.js.append(f"tl.fromTo('#{i}d',{{opacity:0}},{{opacity:1,duration:.18}},{p.t(a):.3f});")
    for q in (.35, .62):
        p.js.append(f"tl.to('#{i}d',{{x:7,duration:.05,yoyo:true,repeat:1}},{p.t(a+q):.3f});"); fx.append(("thud", a + q))
    p.js.append(f"tl.to('#{i}d',{{rotateY:-104,duration:.7,ease:'power2.in'}},{p.t(o):.3f});"); fx.append(("whoosh", o))


def who(sid1, sid2, n, name):
    for s in F.order[F.order.index(sid1):F.order.index(sid2) + 1]:
        p = P(s); p.add(st(s) + (2.2 if s == sid1 else 0), end(s), f'<div class="who" style="background:{COL[n]}">DOOR {n+1} &middot; {name}</div>', "none"); p.body[-1] = p.body[-1].replace('class="clip"', 'class="clip" style="z-index:20"', 1)


def bars(p, b, items, full, x=560, top=230, step=190, h=120, lab=52):
    """Horizontal bars drawn to one scale. items: (label, value text, value, colour, time)"""
    for n, (l, t, v, c, w) in enumerate(items):
        i, yy, W = p.new(), top + n * step, v / full * 1000
        p.add(w, b, f'<div class="ab lab" style="left:96px;top:{yy+30}px;font-size:{lab}px">{l}</div><div class="ab" id="{i}" style="left:{x}px;top:{yy}px;height:{h}px;width:0;border-radius:16px;background:{c}"></div>', "none", "tick")
        p.js.append(f"grow('#{i}',{p.t(w)},{max(W,8):.0f},.7);"); p.add(w + .45, b, at(x + max(W, 8) + 28, yy + 12, 96, t), "up", "thud")


def cal(p, a, b, x, m, dd):
    p.add(a, b, f'<div class="cal" style="left:{x}px;top:230px"><i>{m}</i><b>{dd}</b></div>', "slam", "thud")


# ---------- the street ----------
s, e = "hook", end("hook"); p = P(s); four, one, an = k(s, "four", 2), k(s, "one", 2), k(s, "another")
p.shot(0, e, "street", "N", (1.0, 1.0)); p.add(.02, four - .1, '<div class="ab cen" style="top:110px;font-size:104px"><span class="sg">TAMPA, FLORIDA</span></div>', "none")
T4 = [k(s, "houses"), k(s, "same"), k(s, "same", 2), k(s, "same", 3), four]
for n in range(4): p.add(T4[n], T4[n + 1], mid(800, 92, ("4 HOUSES. 1 STREET.", "SAME SIZE", "SAME AGE", "SAME VALUE")[n]), "up", "tick")
for n in range(4): tag(p, n, four + n * .15, one - .1, "VALUE", "$400,000", size=80, snd="thud" if n == 0 else None)
p.add(one, e, mid(90, 60, "PROPERTY TAX IN 2028", "lab"), "up"); tag(p, 2, k(s, "less"), e, "ONE OWNER", "UNDER<br>$1,200", "#0B8A57", 92, 180, "ding"); tag(p, 3, an, e, "ANOTHER", "ALMOST<br>$7,900", "#D7263D", 92, 180, "thud")
s, e = "promise", end("promise"); so, sy = k(s, "so"), k(s, "stay")
p.shot(st(s), so, "fence", "N", (1.0, 1.1)); p.add(k(s, "nobody"), k(s, "its"), bar("NOBODY CHEATED"), "left", "tick"); p.add(k(s, "one"), so, bar("ONE SINGLE DAY"), "left", "thud")
p.shot(so, sy, "street", "N", (1.0, 1.0)); nums(p, k(s, "knocking"), sy, None, .25)
p.shot(sy, e, "buyers2", "L", (1.0, 1.1)); p.add(k(s, "listing"), e, at(96, 250, 62, "TAX BILL ON THE LISTING", "lab"), "up", "tick"); p.add(k(s, "almost"), e, at(90, 350, 104, "WRONG BY ALMOST", "big") + at(84, 480, 240, "$500", "big y") + at(96, 740, 62, "A MONTH", "lab"), "slam", "thud")
# the law
s, e = "vote", end("vote"); q = k(s, "january")
p.shot(st(s), e, "vote", "L", (1.0, 1.12)); p.add(k(s, "amendment"), q, at(96, 180, 58, "NOVEMBER 3, 2026", "lab", "color:#FFC857") + at(90, 260, 130, "AMENDMENT 3"), "up", "thud")
i = p.new(); w = k(s, "sixty"); p.add(w, q, at(96, 470, 54, "NEEDED 60% TO PASS", "lab") + f'<div class="ab" style="left:96px;top:560px;width:900px;height:90px;border-radius:18px;background:rgba(255,255,255,.28)"></div><div class="ab" id="{i}" style="left:96px;top:560px;width:0;height:90px;border-radius:18px;background:#5BE3A6"></div><div class="ab" style="left:{96+540}px;top:540px;width:8px;height:130px;background:#FF6B73"></div>', "up", "tick")
p.js.append(f"grow('#{i}',{p.t(k(s,'sixtytwo'))-.3:.2f},{900*.62:.0f},.7);"); p.add(k(s, "sixtytwo"), q, at(90, 690, 150, "62% YES", "big g"), "slam", "ding")
p.add(q, e, at(96, 300, 60, "IN FORCE SINCE", "lab") + at(84, 390, 190, "JAN 1, 2027", "big y") + src("Florida Division of Elections; CS/HJR 1-F (2026)"), "slam", "thud")
s, e = "slice", end("slice"); h, o = k(s, "homestead"), k(s, "you")
p.shot(st(s), e, "cake", "L", (1.0, 1.12)); p.add(k(s, "value"), h, at(96, 270, 62, "THE COUNTY PUTS A", "lab") + at(90, 360, 140, "VALUE ON<br>YOUR HOME", "big y"), "up", "tick")
p.add(h, o, at(96, 240, 62, "HOMESTEAD EXEMPTION", "lab", "color:#FFC857"), "up", "tick"); p.add(k(s, "slice"), o, at(90, 340, 150, "= A SLICE<br>OFF THE<br>VALUE", "big g"), "slam", "thud")
p.add(o, e, at(96, 260, 62, "ONLY FOR THE HOME YOU", "lab") + at(90, 360, 180, "OWN AND<br>LIVE IN", "big y"), "up", "tick")
s, e = "sizes", end("sizes"); p.shot(st(s), e, "cake", "D", (1.12, 1.0), snd=False); p.add(st(s), e, at(96, 120, 60, "HOW BIG IS THE SLICE?", "lab", "color:#FFC857"), "up")
bars(p, e, [("2026", "$51,411", 51411, "#9FB3D1", k(s, "fiftyone")), ("2027", "$150,000", 150000, "#FFC857", k(s, "hundred") - .3), ("2028", "$250,000", 250000, "#5BE3A6", k(s, "two"))], 330000, 330, 260, 200, 130, 70)
p.add(k(s, "two"), e, src("CS/HJR 1-F. Non-school taxes only"), "none")
s, e = "school", end("school"); t3, no = k(s, "and"), k(s, "so")
p.shot(st(s), t3, "mail", "L", (1.0, 1.1)); p.add(k(s, "small"), k(s, "for"), at(90, 260, 110, "THE BIG SLICE<br>SKIPS " + r("SCHOOL<br>TAXES"), "big"), "up", "tick")
p.add(k(s, "for"), t3, at(96, 250, 60, "SLICE FOR SCHOOL TAXES", "lab") + at(84, 350, 230, "$25,000", "big r") + at(96, 610, 60, "NO CHANGE", "lab"), "slam", "thud")
p.shot(t3, no, "table", "D", (1.0, 1.08)); i = p.new(); p.add(t3, no, at(96, 250, 62, "TAMPA'S TOTAL TAX RATE", "lab") + '<div class="ab" style="left:96px;top:380px;width:1728px;height:190px;border-radius:24px;background:#5BE3A6"></div>' + f'<div class="ab" id="{i}" style="left:96px;top:380px;width:0;height:190px;border-radius:24px 0 0 24px;background:#FF6B73"></div>' + at(800, 430, 80, "EVERYTHING ELSE", "big", "color:#0A1F44;text-shadow:none") + src("Hillsborough County Property Appraiser, 2026 final millage: 6.3340 of 19.7353"), "up")
p.js.append(f"grow('#{i}',{p.t(k(s,'third'))-.5:.2f},{1728*N['school_share']:.0f},.8);"); p.add(k(s, "third"), no, at(130, 430, 80, "SCHOOLS", "big", "text-shadow:none") + at(96, 610, 76, "ABOUT 1/3", "big r"), "up", "thud")
p.shot(no, e, "street", "D", (1.0, 1.0)); p.add(k(s, "not", 2), e, mid(330, 150, "SMALLER. " + r("NOT ZERO.")), "slam", "thud")
s, e = "ground", end("ground"); w, o = k(s, "im"), k(s, "okay")
p.shot(st(s), o, "table", "L", (1.0, 1.1)); p.add(k(s, "worked"), w, at(90, 280, 130, "AN EXAMPLE.<br>" + y("NOT A QUOTE."), "big"), "slam", "thud"); p.lines(o, [("Tampa's final 2026 tax rates", w), ("Used for every year", k(s, "all")), (y("Future rates: unknown"), k(s, "nobody"))], y=280, step=130, size=66)
p.shot(o, e, "street", "N", (1.0, 1.0)); nums(p, o, e, 0, .08)

# ---------- door 1: Dan ----------
s, e = "danone", end("danone"); q = k(s, "under"); p.shot(st(s), e, "dan", "L", (1.0, 1.1), snd=False); knock(s, 0, k(s, "dan")); who("danone", "dantwo", 0, "DAN")
p.add(k(s, "lived"), k(s, "just"), at(90, 300, 130, "FLORIDA<br>RESIDENT", "big g"), "up", "tick"); p.add(k(s, "just"), q, at(96, 280, 62, "JUST BOUGHT FOR", "lab") + at(84, 370, 200, "$400,000", "big y"), "slam", "thud")
p.add(q, e, at(96, 280, 62, "TAX UNDER THE OLD RULES", "lab"), "up"); p.add(k(s, "seven"), e, at(84, 370, 230, "$7,050", "big r") + at(96, 630, 62, "A YEAR", "lab") + src(SRC), "slam", "thud")
s, e = "dantwo", end("dantwo"); q = k(s, "thats"); p.shot(st(s), q, "dan", "D", (1.1, 1.0), snd=False)
bars(p, q, [("2026", "$7,047", 7047, "#FF6B73", st(s) + .3), ("2027", "$5,726", 5726, "#FFC857", k(s, "fiftyseven")), ("2028", "$4,385", 4385, "#5BE3A6", k(s, "four"))], 7600, 330, 240, 200, 130, 70); p.add(st(s) + .3, q, src(SRC), "none")
p.shot(q, e, "dan", "L", (1.0, 1.12), snd=False); p.add(k(s, "two"), e, at(80, 270, 360, "$222", "big g") + at(96, 650, 66, "A MONTH LESS THAN 2026", "lab"), "slam", "ding")

# ---------- door 2: the Millers ----------
s, e = "newone", end("newone"); p = P(s); p.shot(st(s) - .12, k(s, "but"), "millers", "L", (1.0, 1.1), snd=False); knock(s, 1, k(s, "meet")); who("newone", "rule", 1, "THE MILLERS")
p.lines(k(s, "but"), [("SAME HOUSE", k(s, "same")), ("SAME PRICE", k(s, "same", 2)), ("SAME STREET", k(s, "same", 3))], y=290, step=140, size=92)
p.shot(k(s, "but"), e, "truck", "L", (1.0, 1.12)); p.add(k(s, "new"), e, at(96, 280, 62, "MOVED FROM NEW JERSEY", "lab"), "up", "tick"); p.add(k(s, "spring"), e, at(84, 370, 190, "SPRING<br>2027", "big y"), "slam", "thud")
s, e = "rule", end("rule"); q, f5 = k(s, "if"), k(s, "the", 4)
p.shot(st(s), q, "truck", "D", (1.1, 1.0)); p.add(k(s, "where"), q, at(96, 330, 100, "WHERE WAS YOUR<br>PERMANENT HOME?", "big", "line-height:1.15"), "up", "tick"); cal(p, k(s, "december"), q, 1300, "DEC 2026", "31")
p.shot(q, f5, "fence", "D", (1.0, 1.08))
p.add(q, f5, f'<div class="panel" style="left:110px;top:240px;width:800px;height:440px"></div><div class="panel" style="left:1010px;top:240px;width:800px;height:440px"></div>' + at(160, 285, 74, "FLORIDA", "big g") + at(1060, 285, 74, "NOT FLORIDA", "big r"), "up")
p.add(k(s, "big"), f5, at(155, 400, 150, "$250,000", "big g") + at(160, 570, 48, "slice in 2028", "lab"), "slam", "thud"); p.add(k(s, "fifty"), f5, at(1055, 400, 150, "$50,000", "big r") + at(1060, 570, 48, "slice to start", "lab"), "slam", "thud")
p.shot(f5, e, "millers", "D", (1.0, 1.08)); ids = [p.new() for _ in range(5)]
p.add(f5, e, at(96, 200, 62, "THE NEWCOMER'S WAIT", "lab", "color:#FFC857") + "".join(f'<div class="ab" id="{i}" style="left:{96+n*350}px;top:{(560 if n<4 else 330)}px;width:320px;height:{170 if n<4 else 400}px;border-radius:22px;background:{"#FF6B73" if n<4 else "#5BE3A6"};color:#0A1F44;font-family:Montserrat;font-weight:900;text-align:center;font-size:54px;padding-top:{50 if n<4 else 150}px">YEAR {n+1}</div>' for n, i in enumerate(ids)), "none")
for n, i in enumerate(ids): p.show("#" + i, min(f5 + .15 + n * .3, k(s, "fifth")) if n < 4 else k(s, "fifth"), "tick" if n < 4 else "ding")
p.add(k(s, "fifth"), e, src("CS/HJR 1-F, section 6. Small slice is adjusted for inflation from 2028"), "none")
s, e = "gap", end("gap"); q, w = k(s, "same"), k(s, "over"); p.shot(st(s), e, "fence", "D", (1.0, 1.06))
half = lambda x, im, pos, lab, v, c: f'<div class="ab" style="left:{x}px;top:0;width:960px;height:1080px;overflow:hidden;background:url(assets/img/{im}.jpg) {pos}/cover"><div class="full" style="background:linear-gradient(rgba(4,11,28,.35),rgba(4,11,28,0) 40%,rgba(4,11,28,.85))"></div><div class="ab lab" style="left:0;width:960px;text-align:center;top:575px;font-size:56px">{lab}</div><div class="ab big {c}" style="left:0;width:960px;text-align:center;top:650px;font-size:230px">{v}</div></div>'
p.add(k(s, "dan"), q, half(0, "dan", "92% 50%", "DAN, 2028", "$4,385", "g"), "none", "thud"); p.add(k(s, "millers"), q, half(960, "millers", "92% 50%", "THE MILLERS, 2028", "$7,066", "r") + src(SRC), "none", "thud")
p.shot(q, e, "fence", "N", (1.0, 1.1), snd=False); p.add(k(s, "two"), w, bar("$223 A MONTH APART"), "left", "thud"); p.add(k(s, "ten"), e, bar("OVER $10,000 IN 4 YEARS"), "left", "thud")
s, e = "court", end("court"); q = k(s, "so"); p.shot(st(s), e, "court", "L", (1.0, 1.1)); p.add(k(s, "applies"), q, at(96, 270, 62, "THE WAITING RULE APPLIES", "lab") + at(90, 370, 100, "ONLY AS FAR AS<br>THE CONSTITUTION<br>ALLOWS", "big y", "line-height:1.1"), "up", "tick")
p.add(k(s, "eye"), e, at(90, 290, 130, "WATCH THE<br>COURTS", "big"), "up", "tick"); p.add(k(s, "dont"), e, at(90, 620, 90, "DON'T BUDGET ON IT", "big r"), "slam", "thud")

# ---------- door 3: Maria ----------
s, e = "mariaone", end("mariaone"); q = k(s, "and"); w = k(s, "once"); p.shot(st(s), e, "maria", "L", (1.0, 1.1), snd=False); knock(s, 2, k(s, "this")); who("mariaone", "mariathree", 2, "MARIA")
p.add(k(s, "bought"), q, at(96, 280, 62, "BOUGHT IN 2012 FOR", "lab"), "up", "tick"); p.add(k(s, "hundred"), q, at(84, 370, 210, "$150,000", "big y"), "slam", "thud")
p.add(k(s, "save"), w, at(90, 300, 150, "SAVE OUR<br>HOMES", "big g"), "slam", "ding"); p.add(w, e, at(96, 270, 62, "TAXED VALUE CAN ONLY RISE", "lab"), "up"); p.add(k(s, "three", 2), e, at(84, 360, 330, "3%", "big y") + at(96, 710, 62, "A YEAR AT MOST", "lab") + src("Or inflation, if lower. Florida Statutes 193.155"), "slam", "thud")
s, e = "mariatwo", end("mariatwo"); q = k(s, "now"); p.shot(st(s), e, "maria", "D", (1.1, 1.0), snd=False)
bars(p, q, [("MARKET SAYS", "$400,000", 400000, "#9FB3D1", k(s, "four")), ("COUNTY SAYS", "$197,000", 197000, "#FFC857", k(s, "ninetyseven") - .5)], 480000, 560, 290, 220, 140, 56); p.add(k(s, "ninetyseven"), q, src("$150,000 in 2013, raised by each year's official cap to 2026 (Florida Dept. of Revenue)"), "none")
i = p.new(); p.add(q, e, at(96, 200, 60, "THE COUNTY'S VALUE", "lab") + at(96, 480, 60, "THE NEW SLICE", "lab", "color:#5BE3A6") + f'<div class="ab" style="left:96px;top:280px;width:{1000*197/250:.0f}px;height:140px;border-radius:18px;background:#FFC857"></div><div class="ab" id="{i}" style="left:96px;top:560px;width:0;height:140px;border-radius:18px;background:#5BE3A6"></div>' + at(930, 295, 96, "$197,000"), "up")
p.js.append(f"grow('#{i}',{p.t(k(s,'two'))},1000,.8);"); p.add(k(s, "two") + .5, e, at(1130, 580, 96, "$250,000", "big g"), "up", "thud"); p.add(k(s, "nothing"), e, mid(750, 130, "NOTHING LEFT TO TAX*") + src("*Except for school taxes"), "slam", "ding")
s, e = "mariathree", end("mariathree"); q = k(s, "all"); w = k(s, "before"); p.shot(st(s), e, "maria", "L", (1.0, 1.12), snd=False)
p.add(k(s, "everything"), q, at(96, 260, 60, "EVERYTHING EXCEPT SCHOOLS", "lab"), "up", "tick"); p.add(k(s, "zero"), q, at(80, 350, 380, "$0", "big g"), "slam", "ding")
p.add(k(s, "less"), w, at(96, 260, 60, "SCHOOL PART, WHOLE YEAR", "lab") + at(90, 350, 100, "UNDER", "big") + at(84, 460, 260, "$1,200", "big g") + src(SRC), "slam", "thud"); p.add(w, e, at(96, 260, 60, "BEFORE THE VOTE", "lab") + at(84, 350, 250, "$3,034", "big r") + at(96, 630, 60, "2026 BILL", "lab"), "up", "tick")

# ---------- door 4: the rental ----------
s, e = "rentone", end("rentone"); p = P(s); p.shot(st(s) - .12, e, "rental", "L", (1.0, 1.1), snd=False); knock(s, 3, k(s, "the")); who("rentone", "renttwo", 3, "THE RENTAL")
q = k(s, "so"); w = k(s, "the", 2); p.add(k(s, "rental"), q, at(90, 300, 130, "OWNER LIVES<br>SOMEWHERE<br>ELSE", "big"), "up", "tick"); p.add(k(s, "no"), w, at(84, 300, 220, "NO SLICE", "big r", "font-size:190px") + at(96, 520, 62, "NOT BEFORE. NOT NOW.", "lab"), "slam", "thud"); p.add(k(s, "seven"), e, at(96, 270, 62, "THE TAX", "lab") + at(84, 360, 250, "$7,894", "big r") + at(96, 640, 62, "A YEAR", "lab") + src(SRC), "slam", "thud")
s, e = "renttwo", end("renttwo"); q, w = k(s, "but"), k(s, "and"); p.shot(st(s), w, "rental", "L", (1.1, 1.0), snd=False)
p.add(k(s, "taxed"), q, at(96, 230, 60, "TAXED VALUE CAN RISE", "lab"), "up"); p.add(k(s, "five"), q, at(84, 310, 250, "5% A YEAR", "big y", "font-size:170px"), "slam", "thud"); p.add(k(s, "ten"), q, at(96, 510, 70, "WAS 10%", "lab", "color:#C9D6EA") + at(96, 620, 50, "(not for school taxes)", "lab") + src("CS/HJR 1-F: non-homestead assessment cap"), "up", "tick")
p.add(k(s, "slower"), w, at(90, 300, 150, "SLOWER IS<br>" + r("NOT LOWER"), "big"), "slam", "thud"); p.shot(w, e, "mail", "L", (1.0, 1.1)); p.add(k(s, "tenant"), e, at(96, 280, 62, "RENTING?", "lab", "color:#FFC857") + at(90, 370, 120, "NOBODY HAS TO<br>PASS IT ON", "big"), "up", "thud")
# the whole street
s, e = "board", end("board"); q = k(s, "the", 5); p.shot(st(s), e, "street", "N", (1.0, 1.0)); p.add(st(s) + .2, q, mid(70, 58, "PROPERTY TAX IN 2028", "lab"), "up")
for n, w, h, t, c in ((2, "maria", "MARIA", "$1,163", "#0B8A57"), (0, "dan", "DAN", "$4,385", "#0B8A57"), (1, "millers", "THE MILLERS", "$7,066", "#D7263D"), (3, "rental", "THE RENTAL", "$7,894", "#D7263D")): tag(p, n, k(s, w), e, h, t, c, 100, 180, "thud")
p.add(st(s) + .2, q, src(SRC), "none"); p.add(k(s, "bill"), k(s, "its"), bar("NOT ABOUT THE HOUSE"), "left", "tick"); p.add(k(s, "its"), e, bar("WHO YOU ARE + WHEN YOU ARRIVED"), "left", "thud")
# the trap
s, e = "trapone", end("trapone"); p.shot(st(s), e, "buyers2", "L", (1.0, 1.12)); w = k(s, "and", 2)
p.add(k(s, "listing"), w, f'<div class="paper" style="left:96px;top:210px;width:800px"><div style="font-family:Montserrat;font-weight:900;font-size:58px;margin-bottom:20px">FOR SALE, TAMPA</div><div class="row"><span>Price</span><b>$400,000</b></div><div class="row"><span>Seller\'s last tax bill</span><b style="color:#0B8A57">$1,163</b></div></div>', "up", "tick"); p.add(k(s, "wow"), e, at(90, 300, 180, "WOW.<br>" + g("CHEAP!"), "big"), "slam", "ding")
s, e = "traptwo", end("traptwo"); q, w = k(s, "so"), k(s, "thats"); p.shot(st(s), q, "maria", "L", (1.0, 1.08)); p.add(k(s, "doesnt"), k(s, "after"), at(90, 280, 120, "HER LOW VALUE<br>" + r("STAYS BEHIND"), "big"), "slam", "thud")
p.add(k(s, "resets"), q, at(96, 270, 60, "AFTER A SALE, THE VALUE", "lab") + at(90, 360, 130, "RESETS TO<br>MARKET PRICE", "big y") + at(96, 650, 60, "THE NEXT JANUARY 1", "lab"), "slam", "thud")
p.shot(q, w, "buyers2", "D", (1.0, 1.08)); p.rows(q, w, "left:260px;top:210px;width:1400px", [("What the listing showed", g("$1,163"), q + .1), ("You, if you're a Florida resident", y("$4,385"), k(s, "resident")), ("You, if you're new to Florida", r("$7,066"), k(s, "new"))]); p.add(q, w, src("By Dec 31, 2026. " + SRC), "none")
p.shot(w, e, "buyers2", "L", (1.08, 1.0), snd=False); p.add(k(s, "almost"), e, at(96, 230, 62, "SURPRISE FOR A NEWCOMER", "lab") + at(90, 330, 96, "ALMOST") + at(80, 430, 330, "$500", "big r") + at(96, 770, 62, "A MONTH MORE", "lab"), "slam", "thud")
# the hole
s, e = "hole", end("hole"); q = k(s, "that"); p.shot(st(s), e, "city", "L", (1.0, 1.12)); p.add(k(s, "where"), k(s, "state"), at(90, 300, 150, "WHO PAYS<br>FOR THIS?", "big y"), "up", "tick")
p.add(k(s, "local"), q, at(96, 190, 58, "LOCAL GOVERNMENTS LOSE ABOUT", "lab"), "up"); p.add(k(s, "five"), q, at(84, 270, 170, "$5 BILLION", "big y") + at(96, 450, 52, "first year (2027-28)", "lab"), "slam", "thud"); p.add(k(s, "nine"), q, at(84, 540, 170, "$9 BILLION", "big r") + at(96, 720, 52, "second year, almost", "lab") + src("Florida House final bill analysis, CS/HJR 1-F: $4.95B and $8.78B"), "slam", "thud")
p.lines(e, [("Police", k(s, "police")), ("Fire crews", k(s, "fire")), ("Roads", k(s, "roads"))], y=300, step=140, size=100)

# ---------- what happens next ----------
s, e = "options", end("options"); p = P(s); q = k(s, "nobody"); p.shot(st(s) - .3, e, "city", "D", (1.1, 1.0), snd=False)
p.lines(q, [("1. Spend less", k(s, "spend")), ("2. Find money elsewhere", k(s, "look")), (r("3. Raise the tax rate"), k(s, "raise"))], y=260, step=170, size=100); p.add(q, e, mid(330, 150, "NOBODY KNOWS YET"), "slam", "thud"); p.add(k(s, "feel"), e, mid(560, 80, "BUT WE CAN SEE WHO WOULD FEEL IT", "lab"), "up", "tick")
s, e = "mill", end("mill"); q = k(s, "the", 4); p.shot(st(s), e, "street", "D", (1.0, 1.0)); p.add(st(s) + .3, e, at(96, 110, 58, "IF THE NON-SCHOOL RATE ROSE BY $1 PER $1,000", "lab", "color:#FFC857") + src(SRC + ", 2028"), "up")
bars(p, e, [("MARIA", "$0", 0, "#5BE3A6", k(s, "maria")), ("DAN", "+$150 A YEAR", 150, "#5BE3A6", k(s, "dan")), ("THE MILLERS", "+$350 A YEAR", 350, "#FF6B73", k(s, "millers")), ("THE RENTAL", "+$400 A YEAR", 400, "#FF6B73", k(s, "rental"))], 720, 560, 220, 165, 115, 54)
s, e = "when", end("when"); q, w = k(s, "and"), k(s, "so", 2); p.shot(st(s), q, "mail", "L", (1.0, 1.1)); p.add(k(s, "not"), k(s, "first"), at(84, 310, 170, "NOT IN<br>JANUARY", "big r"), "slam", "thud"); p.add(k(s, "first"), q, at(96, 300, 62, "FIRST BILLS WITH THE NEW SLICE", "lab"), "up"); p.add(k(s, "november"), q, at(84, 390, 190, "NOVEMBER<br>2027", "big y"), "slam", "ding")
p.shot(q, w, "table", "L", (1.0, 1.1)); p.add(k(s, "lender"), w, at(96, 270, 62, "LENDER PAYS IT FOR YOU?", "lab") + at(90, 360, 110, "PAYMENT MOVES<br>AFTER THEIR<br>" + y("ESCROW REVIEW"), "big"), "up", "tick")
p.shot(w, e, "boat", "L", (1.0, 1.14)); p.add(k(s, "dont"), e, at(90, 280, 170, "DON'T BUY<br>THE BOAT<br>" + y("YET"), "big"), "slam", "ding")
s, e = "fees", end("fees"); q = k(s, "they"); p.shot(st(s), e, "mail", "D", (1.0, 1.1)); p.add(k(s, "ignore"), e, at(96, 170, 62, "NO EXEMPTION HELPS WITH THESE", "lab", "color:#FF6B73"), "up", "tick"); p.lines(e, [("Trash pickup", k(s, "trash")), ("Stormwater", k(s, "stormwater")), ("Community development district (CDD) fee", k(s, "community"))], y=320, step=150, size=70)
# checklist
s, e = "checkone", end("checkone"); q = k(s, "already"); p.shot(st(s), e, "table", "L", (1.0, 1.1)); p.add(st(s), k(s, "one"), at(90, 330, 190, "CHECKLIST", "big y", "font-size:160px"), "up", "ding")
p.lines(q, [(y("1. For the 2027 exemption"), k(s, "one")), ("Own it and live there: Jan 1", k(s, "own")), ("File with the county: by March 1", k(s, "file"))], y=250, step=140, size=62); p.lines(e, [("Already have it?", q), (y("Ask your county anyway"), k(s, "ask")), ("At least one was awaiting<br>state instructions", k(s, "least"))], y=270, step=130, size=66); p.add(k(s, "least"), e, src("Leon County Property Appraiser, December 2026"), "none")
s, e = "checktwo", end("checktwo"); q = k(s, "three"); p.shot(st(s), q, "table", "L", (1.1, 1.0), snd=False); p.lines(q, [(y("2. Keep proof you lived here"), k(s, "two")), ("Driver's license", k(s, "drivers")), ("Voter registration", k(s, "voter")), ("Utility bills", k(s, "utility"))], y=230, step=125, size=64)
p.shot(q, e, "buyers2", "L", (1.0, 1.08)); p.lines(e, [(y("3. Buying?"), q), ("Ignore the seller's bill", k(s, "ignore")), ("Get the county tax rate", k(s, "ask")), ("Use the price you pay", k(s, "price"))], y=230, step=125, size=68)
s, e = "checkthree", end("checkthree"); q = k(s, "and"); p.shot(st(s), q, "truck", "L", (1.0, 1.08)); p.lines(q, [(y("4. Moving inside Florida?"), k(s, "four")), ("Ask about portability", k(s, "portability")), ("Take some of the low value along", k(s, "take"))], y=270, step=140, size=58)
p.shot(q, e, "table", "L", (1.0, 1.08)); p.lines(e, [(y("5. After the November bill"), k(s, "five")), ("Call your lender", k(s, "call")), ("Ask for an escrow review", k(s, "review"))], y=270, step=140, size=66)
# verdict
s, e = "verdict", end("verdict"); p.shot(st(s), e, "street", "N", (1.0, 1.0)); p.add(st(s) + .2, e, mid(66, 70, "DID FLORIDA CUT PROPERTY TAX?", "lab"), "up", "tick")
for n, w, h, t, c in ((2, "maria", "MARIA", "MASSIVELY", "#0B8A57"), (0, "dan", "DAN", "YES", "#0B8A57"), (1, "millers", "THE MILLERS", "NOT YET", "#C77700"), (3, "renting", "THE RENTERS", "NO", "#D7263D")): tag(p, n, k(s, w), e, h, t, c, 70, 190, "thud")
p.add(k(s, "one"), e, bar("1 STREET. 1 LAW. 4 ANSWERS."), "left", "ding")
s, e = "close", F.T; q = k(s, "and", 2); p.shot(st(s), q, "street", "N", (1.0, 1.0), snd=False); p.add(st(s) + .1, q, mid(130, 130, "WHICH DOOR ARE YOU?"), "slam", "thud"); nums(p, k(s, "one"), q, None, .3); p.add(k(s, "city"), q, bar("COMMENT: DOOR + CITY"), "left", "tick")
p.shot(q, e, "tower", "L", (1.0, 1.12)); p.add(k(s, "cheap"), e, at(96, 270, 62, "WATCH NEXT", "lab", "color:#FFC857") + at(90, 360, 130, "THE CHEAP<br>FLORIDA CONDO<br>" + r("PROBLEM"), "big"), "up", "ding")
p.add(q, e, src("AI-generated images and voice. For education only, not tax or legal advice."), "none")
F.write(CSS)
