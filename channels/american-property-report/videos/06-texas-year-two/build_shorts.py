"""Two Shorts from the Texas story (short-a: the year-two jump, short-b: same house, two MUDs) and the thumbnail."""
import sys, pathlib, subprocess, re
H = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in H.parents if (p / "tools").is_dir()) / "tools"; sys.path.insert(0, str(TOOLS))
from common import load, captions, page
CSS = """#grid,.stripe{display:none}#root{background:#050C1C}.full{position:absolute;inset:0}.ab{position:absolute;left:0;width:1080px;text-align:center}
.f{font-family:Montserrat;font-weight:900;letter-spacing:-.035em;line-height:.98;white-space:nowrap;text-shadow:0 8px 34px rgba(0,0,0,.75)}
.l{font-family:Montserrat;font-weight:800;line-height:1.15;text-shadow:0 4px 18px rgba(0,0,0,.85)}
.y{color:#FFC857}.r{color:#FF6B73}.g{color:#5BE3A6}.red{display:inline-block;background:#D7263D;color:#fff;border-radius:20px;padding:18px 44px 22px;text-shadow:none}
.pic{position:absolute;inset:0;background-size:cover;background-position:center}.band{position:absolute;left:0;top:640px;width:1080px;height:608px;overflow:hidden;box-shadow:0 0 90px #000;border-top:6px solid #fff;border-bottom:6px solid #fff}
.o{paint-order:stroke fill;-webkit-text-stroke:22px #060B1E;filter:drop-shadow(0 12px 22px rgba(0,0,0,.7));text-shadow:none}
.sign{display:inline-block;background:#0B6B45;border:8px solid #fff;border-radius:26px;padding:16px 38px 20px;color:#fff;letter-spacing:-.01em;box-shadow:0 14px 40px rgba(0,0,0,.6);text-shadow:none}
.wb{background:#fff;border-top:14px solid #D7263D;color:#0A1F44;padding:28px 0 38px;letter-spacing:-.04em;text-shadow:none}
.cap{text-shadow:0 4px 16px #000,0 0 6px #000;color:#fff!important}"""


def make(name, plan, tail_note):
    R = H / name; sc, T = load(R / "assets/vo/timings.json"); S = {s["id"]: s for s in sc}; T = round(T - .7, 2)
    subprocess.run([sys.executable, str(TOOLS / "sfx.py"), str(R / "assets/sfx"), str(T)], check=True)
    c = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    k = lambda i, w, n=1: [x["abs"] for x in S[i]["words"] if c(x["w"]) == c(w)][n - 1]
    st = lambda i: S[i]["start"] if i in S else T
    body, js, fx, n = [], [], [("whoosh", 0)], [0]

    def bg(a, b, img, z=(1.0, 1.12), dim=.35, band=None):
        n[0] += 1; i = f"b{n[0]}"; a = max(0, a)
        inner = f'<div class="pic" id="{i}p" style="background-image:url(assets/{img}.jpg)' + (';filter:blur(34px) brightness(.55);inset:-80px' if band else "") + f'"></div><div class="full" style="background:linear-gradient(rgba(4,11,28,{dim+.25}),rgba(4,11,28,{dim}) 35%,rgba(4,11,28,{dim*.4}) 60%,rgba(4,11,28,.75))"></div>'
        if band: inner += f'<div class="band"><div class="pic" id="{i}q" style="background-image:url(assets/{img}.jpg)"></div>' + (f'<div class="pic" id="{i}w" style="background-image:url(assets/{band}.jpg)"></div>' if band != img else "") + "</div>"
        body.append(f'<div class="clip" id="{i}" data-start="{a:.2f}" data-duration="{min(b+.3,T)-a:.2f}">{inner}</div>')
        js.append(f"tl.fromTo('#{i}{'q' if band else 'p'}',{{scale:{z[0]}}},{{scale:{z[1]},duration:{b-a+.3:.2f},ease:'none'}},{a:.2f});")
        if a > .1: js.append(f"tl.fromTo('#{i}',{{opacity:0}},{{opacity:1,duration:.22}},{a:.2f});"); fx.append(("whoosh", a - .1))
        return i

    def tx(a, b, y, size, txt, cls="f", snd="thud", how="slam"):
        n[0] += 1; i = f"x{n[0]}"
        body.append(f'<div class="clip" id="{i}c" data-start="{a:.2f}" data-duration="{b-a:.2f}"><div class="ab {cls}" id="{i}" style="top:{y}px;font-size:{size}px">{txt}</div></div>')
        if a > .1:
            js.append(f"tl.fromTo('#{i}',{{opacity:0,scale:{1.6 if how=='slam' else .9}}},{{opacity:1,scale:1,duration:.25,ease:'{'power4.in' if how=='slam' else 'power2.out'}'}},{a:.2f});"); fx.append((snd, a + .2))
        return i
    plan(k, st, T, bg, tx, js, body)
    for s in sc: body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
    body.append(f'<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{T}" data-volume="1"></audio>')
    for i, (f, w) in enumerate(fx): body.append(f'<audio id="fx{i}" src="assets/sfx/{f}.wav" data-start="{max(0,w):.2f}" data-duration="1.2" data-volume="1"></audio>')
    h, j = captions(sc, 3, 1490, 70, 22); body.append(h); js.append(j)
    body.append(f'<div class="ab l" style="top:118px;font-size:30px;letter-spacing:.06em">THE AMERICAN <span style="color:#FF8A96">PROPERTY</span> REPORT</div><div class="ab" style="top:1800px;font-size:25px;color:#C9D6EA;text-shadow:0 2px 8px #000;padding:0 60px;line-height:1.35">{tail_note}</div>')
    html = "\n".join(body); ids = re.findall(r'\bid="([^"]+)"', html); assert len(ids) == len(set(ids))
    (R / "index.html").write_text(page(1080, 1920, T, html, "\n".join(js), CSS)); print(name, T, {s: round(st(s), 1) for s in S})


def a(k, st, T, bg, tx, js, body):
    bg(0, st("a2"), "sinkv", (1.0, 1.14), .15)
    tx(0, st("a2"), 300, 88, '<span class="sign">NEW TEXAS HOME</span>'); tx(0, st("a2"), 480, 300, "+$889", "f o y"); tx(0, st("a2"), 1235, 132, '<div class="wb">A MONTH?!</div>')
    q = k("a2", "On"); bg(st("a2"), q, "house", (1.0, 1.1), .3, "house"); tx(st("a2") + .1, q, 260, 76, "YEAR 1 PROPERTY TAX", "l", "tick"); tx(k("a2", "fiftyone"), q, 370, 230, '<span class="g">$151</span>'); tx(k("a2", "why"), q, 1290, 90, "WHY SO LOW?")
    bg(q, st("a3"), "dirt", (1.0, 1.1), .3, "dirt"); tx(k("a2", "January"), st("a3"), 260, 130, "JANUARY 1"); tx(k("a2", "dirt"), st("a3"), 410, 190, '<span class="y">DIRT</span>')
    i = bg(st("a3"), st("a4"), "dirt", (1.0, 1.0), .3, "house"); js.append(f"tl.fromTo('#{i}w',{{clipPath:'inset(100% 0 0 0)'}},{{clipPath:'inset(0% 0 0 0)',duration:1.6,ease:'power1.inOut'}},{st('a3')+.3:.2f});")
    tx(st("a3") + .1, st("a4"), 260, 100, "NEXT JANUARY", "l", "tick"); tx(k("a3", "five"), st("a4"), 385, 230, '<span class="y">$595</span>')
    bg(st("a4"), st("a5"), "letter", (1.0, 1.15), .3, "letter"); tx(st("a4") + .1, st("a5"), 260, 74, "PLUS LAST YEAR'S GAP", "l", "tick"); tx(k("a4", "four"), st("a5"), 370, 230, '<span class="r">+$444</span>')
    bg(st("a5"), T, "sinkv", (1.12, 1.0), .2); tx(st("a5") + .1, T, 250, 110, "ASK BEFORE<br>YOU BUY:", "l", "tick"); tx(k("a5", "land"), T, 540, 170, '<span class="y">LAND?</span>'); tx(k("a5", "house"), T, 730, 170, '<span class="g">OR HOUSE?</span>', snd="ding")


def b(k, st, T, bg, tx, js, body):
    def split(l, r, y=640):
        return f'<div style="position:relative;height:260px"><span class="g" style="position:absolute;left:0;width:540px">{l}</span><span class="r" style="position:absolute;left:540px;width:540px">{r}</span></div>'
    bg(0, st("b2"), "streetv", (1.0, 1.08), .12)
    tx(0, st("b2"), 215, 54, "FORT BEND COUNTY, TEXAS", "l"); tx(0, st("b2"), 310, 74, '<span class="sign">SAME $400K HOUSE</span>'); tx(0, st("b2"), 530, 178, split("$60", "$500"), "f o")
    tx(0, k("b1", "One"), 1235, 132, '<div class="wb">A MONTH?!</div>'); tx(k("b1", "One"), st("b2"), 1235, 132, '<div class="wb">$440 APART!</div>')
    bg(st("b2"), st("b3"), "streetv", (1.08, 1.2), .3); tx(st("b2") + .05, st("b3"), 270, 100, '<s style="opacity:.8">SCHOOL</s>', "f", "tick", "pop"); tx(k("b2", "county"), st("b3"), 400, 100, '<s style="opacity:.8">COUNTY</s>', "f", "tick", "pop"); tx(k("b2", "MUD"), st("b3"), 550, 300, '<span class="y">MUD</span>')
    q = k("b3", "This"); bg(st("b3"), q, "pipes", (1.0, 1.18), .3, "pipes"); tx(st("b3") + .1, q, 260, 88, "THE TAX FOR THE<br>PIPES UNDER YOU", "l", "tick"); tx(k("b3", "water"), q, 1290, 84, "WATER + SEWER", "l", "tick")
    bg(q, st("b5"), "streetv", (1.0, 1.1), .12); tx(q, k("b4", "Thats"), 215, 70, "MUD TAX PER $100", "l", "tick"); tx(k("b4", "Thats"), st("b5"), 215, 70, "ON A $400K HOUSE", "l", "tick"); tx(k("b3", "eighteen"), k("b4", "Thats"), 320, 180, split("18&cent;", "")); tx(k("b3", "fifty"), k("b4", "Thats"), 320, 180, split("", "$1.50"))
    tx(k("b4", "sixty"), st("b5"), 320, 190, split("$60", "")); tx(k("b4", "five"), st("b5"), 320, 190, split("", "$500")); tx(k("b4", "five") + .1, st("b5"), 1130, 100, '<span class="red">EVERY MONTH</span>')
    bg(st("b5"), T, "streetv", (1.1, 1.0), .25); tx(st("b5") + .05, T, 280, 150, "PIPES<br>BEFORE<br>KITCHEN?"); tx(k("b5", "kitchen"), T, 1150, 76, '<span class="red">YES OR NO? COMMENT</span>', "l", "ding")


make("short-a", a, "Worked example: $400,000 house, $80,000 lot, 2026 Fort Bend County-area rates, median MUD, shortage repaid over 12 months. Not every loan works this way.")
make("short-b", b, "MUD = municipal utility district. Lowest Katy-area example vs the highest rate in Fort Bend County, Texas, 2026.")
# thumbnail: one photo, one bar
t = '''<div class="full" style="background:url(assets/sink.jpg) center/cover;filter:saturate(1.2) contrast(1.06) brightness(1.18)"></div><div style="position:absolute;left:0;right:0;bottom:0;height:270px;background:#fff;border-top:16px solid #D7263D;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:900;font-size:172px;letter-spacing:-.035em;color:#0A1F44;white-space:nowrap;padding-right:150px">THE YEAR-2 TRAP</div><div style="position:absolute;left:60px;top:56px;background:#0B6B45;border:8px solid #fff;border-radius:24px;padding:14px 40px 18px;font-family:Montserrat;font-weight:900;font-size:104px;color:#fff;letter-spacing:-.02em">NEW TEXAS HOME</div>'''
(H / "thumb-a/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{t}</div>', "", "#grid,.stripe{display:none}.full{position:absolute;inset:0}"))
