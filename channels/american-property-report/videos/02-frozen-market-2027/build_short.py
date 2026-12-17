"""Video 2 Short (1080x1920): the frozen house in 23 seconds."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib
from common import load, kw, captions, page, GAP
import house

ROOT = HERE / "short"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}
a, b, c, d = S["s1"], S["s2"], S["s3"], S["s4"]

CSS = """
.c{position:absolute;left:60px;right:60px;text-align:center}
.stamp{position:absolute;font-family:Montserrat;font-weight:900;color:#8FD3FF;border:14px solid #8FD3FF;border-radius:28px;padding:6px 40px;letter-spacing:.06em;transform:rotate(-12deg)}
.row{display:flex;justify-content:space-between;align-items:center;padding:20px 34px;margin-bottom:16px;font-size:46px;font-weight:600}
"""
body, js = [], []
add = js.extend


def scene(sid, inner):
    s = S[sid]
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(s["duration"] + GAP, 3)}">{inner}</div>')
    js.append(f"tl.to('#sc_{sid}',{{opacity:0,duration:.25}},{s['start'] + s['duration'] + GAP - .25:.3f});")


H = "h"
body.append(f'<div class="clip" id="stage" data-start="0" data-duration="{TOTAL}" style="inset:auto;left:150px;top:230px;width:780px;height:616px">{house.svg(H, 780, 616)}</div>')
bjs, _ = house.build(H, 0.1, step=.12)
add([bjs, house.freeze(H, kw(a, "frozen") - .6), house.lock(H, kw(b, "owners") - .3),
     house.crack(H, [kw(c, "ice"), kw(c, "ice") + .5, kw(c, "ice") + 1.0]),
     house.sign(H, kw(c, "homes"), kw(c, "cut")), house.melt(H, d["start"])])
snow_html, snow_js = house.snow(30, 1080, 1920, kw(a, "frozen") - .6, d["start"] + 1.5, "snow")
body.append(snow_html); add([snow_js])

scene("s1", f"""
<div class="c h" id="a_h" style="top:960px;font-size:84px;line-height:1.05">Home sales:<br>lowest since <span style="color:var(--red)">2010</span></div>
<div class="stamp" id="a_f" style="left:250px;top:470px;font-size:130px">FROZEN</div>
""")
add([f"pop('#a_h',0.15);", f"tl.fromTo('#a_f',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.35,ease:'power4.in'}},{kw(a,'frozen')});"])

scene("s2", f"""
<div class="c" id="b_1" style="top:950px"><span class="money" style="font-size:150px">49%</span><div style="font-size:46px;font-weight:600">of mortgages are <span style="color:var(--green)">below 4%</span></div></div>
<div class="c" id="b_2" style="top:1230px;font-size:56px;font-weight:600">Today's rate: <span class="money" style="font-size:72px;color:var(--red)">7.2%</span></div>
""")
add([f"pop('#b_1',{kw(b,'half')});pop('#b_2',{kw(b,'today')});"])

rows = [("More homes for sale", kw(c, "homes")), ("Longer on the market", kw(c, "longer")), ("4 in 10 listings: price cut", kw(c, "ten"))]
rh = "".join(f'<div class="row card" id="c_{i}"><span>{t}</span><span class="money" style="color:var(--green)">✓</span></div>' for i, (t, _) in enumerate(rows))
scene("s3", f"""<div class="c" style="top:930px;text-align:left">{rh}</div>""")
add(["".join(f"pop('#c_{i}',{t});" for i, (_, t) in enumerate(rows))])

scene("s4", f"""
<div class="c h" id="d_1" style="top:950px;font-size:96px;line-height:1.05"><span style="color:var(--gold)">2027:</span><br>patient buyers<br><span style="color:var(--green)">win</span></div>
<div class="c" style="top:1300px"><span class="tag" id="d_2" style="display:inline-block;font-size:50px;padding:16px 40px">Follow for more</span></div>
""")
add([f"pop('#d_1',{d['start']+.1});pop('#d_2',{kw(d,'follow')});"])

for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
cap_html, cap_js = captions(scenes, 3, 1440, 70)
body.append(cap_html); add([cap_js])
body.append('<div class="brand" style="left:0;right:0;text-align:center;top:130px;font-size:30px">The American <b>Property</b> Report</div>')

(ROOT / "index.html").write_text(page(1080, 1920, TOTAL, "\n".join(body), "\n".join(js), CSS))
print("wrote", ROOT / "index.html", "duration", TOTAL)
for s in scenes:
    print(f"{s['id']:4s} {s['start']:6.2f}")
