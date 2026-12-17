"""Build short-video/index.html (1080x1920 YouTube Short) from the voiceover timings.
Content stays inside the Shorts safe zone (top ~180px and bottom ~420px are covered by the YouTube UI)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib
from common import load, kw, captions, page, GAP

ROOT = HERE / "short"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}

CSS = """
.c{position:absolute;left:70px;right:70px;text-align:center}
.lbl{font-size:40px;color:var(--mute);font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.row{display:flex;justify-content:space-between;align-items:baseline;padding:26px 0;border-bottom:2px solid rgba(255,255,255,.12);font-size:50px}
.row b{font-family:'Montserrat';font-weight:800}
.add{display:flex;justify-content:space-between;align-items:center;padding:24px 40px;margin-bottom:22px;font-size:52px;font-weight:600}
.add .money{color:var(--green)}
"""

body, js = [], []


def scene(sid, inner):
    s = S[sid]
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(s["duration"] + GAP, 3)}">{inner}</div>')
    js.append(f"tl.to('#sc_{sid}',{{opacity:0,duration:.25}},{s['start'] + s['duration'] + GAP - 0.25:.3f});")


a = S["s1"]
scene("s1", f"""
<div class="c card" id="a_q" style="top:300px;padding:50px">
  <div class="lbl">Your lender says</div>
  <div class="h" style="font-size:150px;margin-top:10px">$2,507<span style="font-size:60px">/mo</span></div>
  <div id="a_x" style="position:absolute;left:90px;top:200px;height:14px;width:0;background:var(--red);border-radius:7px;transform:rotate(-7deg)"></div></div>
<div class="c card" id="a_r" style="top:720px;padding:50px;border-color:var(--red);background:rgba(215,38,61,.2)">
  <div class="lbl" style="color:#fff">Reality</div>
  <div class="money" style="font-size:170px;margin-top:10px">$3,518<span style="font-size:64px">/mo</span></div></div>
""")
js.append(f"pop('#a_q',0.2);pop('#a_r',{kw(a,'actually')});grow('#a_x',{kw(a,'actually')},760,.35);")

b = S["s2"]
rows = [("Home price", "$410,000", kw(b, "four")), ("Down payment", "10%", kw(b, "percent")), ("Rate (30-yr)", "7.21%", kw(b, "seven"))]
rh = "".join(f'<div class="row" id="b_r{i}"><span>{x}</span><b>{y}</b></div>' for i, (x, y, _) in enumerate(rows))
scene("s2", f"""
<div class="c" style="top:260px">{rh}</div>
<div class="c card" id="b_pi" style="top:780px;padding:50px">
  <div class="lbl">Principal + interest</div><div class="money" style="font-size:160px" id="b_v">$0</div></div>
""")
js.append("".join(f"pop('#b_r{i}',{t});" for i, (_, _, t) in enumerate(rows)) +
          f"pop('#b_pi',{kw(b,'principal')});count('#b_v',0,2507,{kw(b,'principal')+.2},1.2);")

c = S["s3"]
adds = [("Property tax", 307, kw(c, "tax")), ("Insurance", 208, kw(c, "insurance")), ("PMI", 154, kw(c, "fifty")), ("Maintenance", 342, kw(c, "maintenance"))]
run, ah = 2507, ""
for i, (lab, v, t) in enumerate(adds):
    ah += f'<div class="add card" id="c_a{i}"><span>{lab}</span><span class="money">+${v}</span></div>'
    js.append(f"pop('#c_a{i}',{t});count('#c_v',{run},{run + v},{t},.6);")
    run += v
scene("s3", f"""
<div class="c card" id="c_t" style="top:230px;padding:36px;border-color:var(--gold)">
  <div class="lbl">Real monthly cost</div><div class="money" style="font-size:140px" id="c_v">$2,507</div></div>
<div class="c" style="top:560px">{ah}</div>
""")
js.append(f"pop('#c_t',{c['start']+.1});")

d = S["s4"]
scene("s4", f"""
<div class="c" id="d_l" style="top:330px"><div class="lbl">The real number</div></div>
<div class="c money" id="d_v" style="top:400px;font-size:190px">$3,518</div>
<div class="c lbl" id="d_m" style="top:640px">per month</div>
<div class="c tag" id="d_b" style="top:780px;font-size:50px;padding:24px">+$1,011 more than quoted</div>
<div class="c" id="d_f" style="top:1010px"><div class="h" style="font-size:64px">Follow <span style="color:var(--red)">The American<br>Property Report</span></div></div>
""")
js.append(f"pop('#d_l',{d['start']+.1});pop('#d_v',{d['start']+.1});count('#d_v',0,3518,{d['start']+.1},1.2);fade('#d_m',{d['start']+.4});"
          f"pop('#d_b',{kw(d,'month')});pop('#d_f',{kw(d,'follow')});")

for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')

cap_html, cap_js = captions(scenes, 3, 1360, 72)
body.append(cap_html)
js.append(cap_js)
body.append('<div class="brand" style="left:0;right:0;text-align:center;top:120px;font-size:28px">The American <b>Property</b> Report</div>')

(ROOT / "index.html").write_text(page(1080, 1920, TOTAL, "\n".join(body), "\n".join(js), CSS))
print("wrote", ROOT / "index.html", "duration", TOTAL)
