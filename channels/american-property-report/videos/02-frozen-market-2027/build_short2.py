"""Video 2, Short #2 (1080x1920): why nobody is selling (the lock-in effect)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib
from common import load, kw, captions, page, GAP
import house

ROOT = HERE / "short2"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}
a, b, c, d, e = (S[k] for k in ("s1", "s2", "s3", "s4", "s5"))

CSS = """
.c{position:absolute;left:60px;right:60px;text-align:center}
.stamp{position:absolute;font-family:Montserrat;font-weight:900;color:#8FD3FF;border:12px solid #8FD3FF;border-radius:26px;padding:6px 34px;letter-spacing:.04em;transform:rotate(-8deg);white-space:nowrap}
.loan{position:absolute;top:920px;width:450px;height:300px;padding:26px 20px;text-align:center}
.loan .l{font-family:Montserrat;font-weight:800;font-size:34px;letter-spacing:.06em;color:var(--mute)}
.loan .r{font-family:Montserrat;font-weight:900;font-size:96px;line-height:1.1}
.loan .p{font-family:Montserrat;font-weight:900;font-size:58px}
#xcross{position:absolute;left:785px;top:560px;width:150px;text-align:center;font-family:Montserrat;font-weight:900;font-size:150px;line-height:1;color:#D7263D;text-shadow:0 0 0 #fff,0 6px 0 rgba(0,0,0,.35)}
"""
body, js = [], []
add = js.extend


def scene(sid, inner):
    s = S[sid]
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(s["duration"] + GAP, 3)}">{inner}</div>')
    js.append(f"tl.to('#sc_{sid}',{{opacity:0,duration:.25}},{s['start'] + s['duration'] + GAP - .25:.3f});")


# The house: built at the start, locked by its cheap mortgage, then frozen.
H = "h"
body.append(f'<div class="clip" id="stage" data-start="0" data-duration="{TOTAL}" style="inset:auto;left:150px;top:230px;width:780px;height:616px">{house.svg(H, 780, 616)}</div>')
bjs, _ = house.build(H, 0.1, step=.12)
add([bjs, house.lock(H, kw(a, "mortgage") - .2),
     f"tl.fromTo('#{H}_lock',{{rotation:0,transformOrigin:'50% 0%'}},{{rotation:8,duration:.08,yoyo:true,repeat:5}},{kw(d, 'owners'):.2f});",
     house.sign(H, kw(d, "fewer"), TOTAL + 10),
     house.freeze(H, kw(d, "frozen") - .2)])
body.append(f'<div class="clip" id="xc" data-start="{kw(d, "fewer")}" data-duration="{round(TOTAL - kw(d, "fewer"), 2)}"><div id="xcross">✕</div></div>')
add([f"tl.fromTo('#xcross',{{opacity:0,scale:2.5}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{kw(d, 'homes') + .3:.2f});"])
snow_html, snow_js = house.snow(30, 1080, 1920, kw(d, "frozen") - .2, TOTAL, "snow")
body.append(snow_html); add([snow_js])

scene("s1", """
<div class="c h" id="a_h" style="top:950px;font-size:104px;line-height:1.02">Why is <span style="color:var(--red)">nobody</span><br>selling?</div>
<div class="c" style="top:1225px"><span class="tag" id="a_t" style="font-size:54px;padding:14px 36px">It's the mortgage</span></div>
""")
add([f"pop('#a_h',{a['start'] + .1});pop('#a_t',{kw(a, 'mortgage')});"])

scene("s2", """
<div class="c" id="b_1" style="top:930px"><span class="money" style="font-size:170px">49%</span><div style="font-size:48px;font-weight:600">of U.S. mortgages are <span style="color:var(--green)">below 4%</span></div></div>
<div class="c" id="b_2" style="top:1240px;font-size:58px;font-weight:600">Today's rate: <span class="money" style="font-size:78px;color:var(--red)">7.2%</span></div>
""")
add([f"pop('#b_1',{kw(b, 'half')});pop('#b_2',{kw(b, 'today')});"])

scene("s3", """
<div class="loan card" id="c_l" style="left:60px"><div class="l">YOUR LOAN NOW</div><div class="r" style="color:var(--green)">3.5%</div><div class="p money" id="c_lp" style="color:#fff">$1,347<span style="font-size:32px">/mo</span></div></div>
<div class="loan card" id="c_r" style="left:570px;border-color:rgba(215,38,61,.6)"><div class="l">IF YOU MOVE</div><div class="r" style="color:var(--red)">7.2%</div><div class="p money" style="color:#fff"><span id="c_rp">$1,347</span><span style="font-size:32px">/mo</span></div></div>
<div class="c" style="top:1245px;font-size:34px;font-weight:700;color:var(--mute)">on a $300,000 loan</div>
<div class="c money" id="c_d" style="top:1235px;font-size:120px;color:var(--red)">+$689<span style="font-size:52px;color:#fff"> every month</span></div>
""")
add([f"pop('#c_l',{kw(c, 'three')});pop('#c_r',{kw(c, 'becomes')});",
     f"count('#c_rp',1347,2036,{kw(c, 'becomes') + .3},1.2);",
     f"tl.to('#sc_s3 .c:not(.money)',{{opacity:0,duration:.2}},{kw(c, 'eighty') - .2});",
     f"tl.fromTo('#c_d',{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35,ease:'power4.in'}},{kw(c, 'eighty') - .2});"])

scene("s4", """
<div class="c h" id="d_1" style="top:940px;font-size:76px;line-height:1.05">Owners stay put.<br><span style="color:var(--red)">Fewer homes</span> for sale.</div>
<div class="c" style="top:1180px"><span class="stamp" id="d_s" style="position:relative;display:inline-block;font-size:74px">LOCK-IN EFFECT</span></div>
""")
add([f"pop('#d_1',{kw(d, 'owners')});",
     f"tl.fromTo('#d_s',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.35,ease:'power4.in'}},{kw(d, 'lock') - .1});"])

scene("s5", """
<div class="c h" id="e_1" style="top:960px;font-size:96px;line-height:1.05">The market is<br><span style="color:#8FD3FF">FROZEN</span></div>
<div class="c" style="top:1250px"><span class="tag" id="e_2" style="font-size:52px;padding:16px 40px">Follow for more</span></div>
""")
add([f"pop('#e_1',{e['start'] + .05});pop('#e_2',{kw(e, 'follow')});"])

for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
cap_html, cap_js = captions(scenes, 3, 1440, 70)
body.append(cap_html); add([cap_js])
body.append('<div class="brand" style="left:0;right:0;text-align:center;top:130px;font-size:30px">The American <b>Property</b> Report</div>')

(ROOT / "index.html").write_text(page(1080, 1920, TOTAL, "\n".join(body), "\n".join(js), CSS))
print("wrote", ROOT / "index.html", "duration", TOTAL)
for s in scenes:
    print(f"{s['id']:4s} {s['start']:6.2f}")
