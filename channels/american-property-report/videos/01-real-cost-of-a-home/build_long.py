"""Build long-video/index.html (1920x1080) from the voiceover timings."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib
from common import load, kw, captions, page, GAP

ROOT = HERE / "long"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}

CSS = """
.title{position:absolute;left:120px;top:150px;font-size:92px}
.tagpos{position:absolute;left:120px;top:80px;font-size:30px;padding:10px 22px}
.tracker{position:absolute;right:90px;top:70px;width:440px;padding:22px 30px;text-align:right}
.tracker .l{font-size:22px;color:var(--mute);font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.tracker .v{font-size:64px}
.big{position:absolute;font-size:150px}
.lbl{font-size:30px;color:var(--mute);font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.chip{display:inline-block;padding:14px 26px;margin:0 14px 14px 0;font-size:34px;font-weight:600;border-radius:999px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18)}
.row{display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-bottom:2px solid rgba(255,255,255,.1);font-size:40px}
.row b{font-family:'Montserrat';font-weight:800}
.track{position:absolute;height:84px;border-radius:14px;background:rgba(255,255,255,.07)}
.blabel{position:absolute;font-size:30px;font-weight:600}
.tip{display:flex;align-items:center;gap:34px;font-size:58px;font-weight:600;margin-bottom:46px}
.tip .n{width:100px;height:100px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;font-family:'Montserrat';font-weight:900;font-size:44px;flex:none}
"""

body, js = [], []


def scene(sid, inner):
    s = S[sid]
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(s["duration"] + GAP, 3)}">{inner}</div>')
    end = s["start"] + s["duration"] + GAP
    js.append(f"tl.to('#sc_{sid}',{{opacity:0,duration:.3}},{end - 0.3:.3f});")


def tag(sid, num, title, t):
    js.append(f"pop('#{sid}_tag',{t});pop('#{sid}_title',{t + 0.15});")
    return (f'<div class="tag tagpos" id="{sid}_tag">Hidden cost #{num}</div>'
            f'<div class="h title" id="{sid}_title">{title}</div>')


def tracker(sid, before, after, t):
    js.append(f"fade('#{sid}_trk',{S[sid]['start'] + 0.2});count('#{sid}_trkv',{before},{after},{t},1.0);"
              f"tl.fromTo('#{sid}_trk',{{scale:1}},{{scale:1.08,duration:.25,yoyo:true,repeat:1}},{t});")
    return (f'<div class="card tracker" id="{sid}_trk"><div class="l">Real monthly cost</div>'
            f'<div class="money v" id="{sid}_trkv">${before:,}</div></div>')


# 1. Hook
h = S["hook"]
scene("hook", f"""
<div class="lbl" id="hk_l" style="position:absolute;left:0;right:0;top:120px;text-align:center">Typical U.S. home price</div>
<div class="money big" id="hk_p" style="left:0;right:0;top:170px;text-align:center">$0</div>
<div class="card" id="hk_q" style="position:absolute;left:260px;top:470px;width:620px;padding:40px;text-align:center">
  <div class="lbl">Payment you're quoted</div><div class="h" style="font-size:96px;margin-top:10px" id="hk_qv">$2,507<span style="font-size:44px">/mo</span></div>
  <div id="hk_strike" style="position:absolute;left:60px;top:150px;height:10px;width:0;background:var(--red);border-radius:5px;transform:rotate(-6deg)"></div></div>
<div class="card" id="hk_r" style="position:absolute;right:260px;top:470px;width:620px;padding:40px;text-align:center;border-color:var(--red);background:rgba(215,38,61,.18)">
  <div class="lbl" style="color:#fff">What it really costs</div><div class="money" style="font-size:96px;margin-top:10px">$3,518<span style="font-size:44px">/mo</span></div></div>
<div class="h" id="hk_m" style="position:absolute;left:0;right:0;top:800px;text-align:center;font-size:56px">Where does the missing <span style="color:var(--red)">$1,011</span> go?</div>
""")
js.append(f"fade('#hk_l',{kw(h,'typical')});pop('#hk_p',{kw(h,'typical')});count('#hk_p',0,409400,{kw(h,'four')},1.6);"
          f"pop('#hk_q',{kw(h,'lender')});pop('#hk_r',{kw(h,'real')});grow('#hk_strike',{kw(h,'real')},500,.4);"
          f"pop('#hk_m',{kw(h,'missing')});")

# 2. Setup
s = S["setup"]
rows = [("Home price", "$410,000", kw(s, "four")), ("Down payment (10%)", "$41,000", kw(s, "percent")),
        ("Loan amount", "$369,000", kw(s, "borrow")), ("30-year fixed rate", "7.21%", kw(s, "seven"))]
rh = "".join(f'<div class="row" id="su_r{i}"><span>{a}</span><b>{b}</b></div>' for i, (a, b, _) in enumerate(rows))
scene("setup", f"""
<div class="h title" id="su_t" style="top:90px">The example</div>
<div style="position:absolute;left:120px;top:250px;width:800px">{rh}</div>
<div class="card" id="su_pi" style="position:absolute;right:120px;top:270px;width:760px;padding:50px;text-align:center">
  <div class="lbl">Principal + interest</div>
  <div class="money" style="font-size:140px" id="su_piv">$0</div><div style="font-size:40px;color:var(--mute)">per month</div></div>
<div id="su_b" class="tag" style="position:absolute;right:120px;top:690px;width:760px;text-align:center;font-size:26px;padding:18px 10px;white-space:nowrap">The "brochure" number. Now add the rest.</div>
<div class="h" style="position:absolute;left:120px;top:880px;font-size:22px;color:var(--mute);font-family:Inter;font-weight:400" id="su_src">Sources: NAR median existing-home price, Nov 2026 ($409,400). Freddie Mac PMMS 30-yr avg, Dec 2026 (7.21%).</div>
""")
js.append(f"pop('#su_t',{s['start']+.1});fade('#su_src',{s['start']+.5});" + "".join(f"pop('#su_r{i}',{t});" for i, (_, _, t) in enumerate(rows)) +
          f"pop('#su_pi',{kw(s,'principal')});count('#su_piv',0,2507,{kw(s,'principal')+.3},1.4);pop('#su_b',{kw(s,'brochure')});")

# 3. Closing costs
c = S["closing"]
chips = [("Lender fees", kw(c, "lender")), ("Title insurance", kw(c, "title")), ("Appraisal", kw(c, "appraisal")), ("Recording fees", kw(c, "recording"))]
ch = "".join(f'<span class="chip" id="cl_c{i}">{a}</span>' for i, (a, _) in enumerate(chips))
scene("closing", tag("cl", 1, "Closing costs", c["start"] + .1) + f"""
<div style="position:absolute;left:120px;top:300px;width:1150px">{ch}</div>
<div id="cl_pct" style="position:absolute;left:120px;top:470px"><div class="lbl">Typically</div><div class="h" style="font-size:110px">2% – 5% <span style="font-size:50px;color:var(--mute)">of the price</span></div></div>
<div id="cl_amt" style="position:absolute;left:120px;top:650px"><div class="lbl">On a $410K home</div><div class="money" style="font-size:96px">$8,200 – $20,500</div></div>
<div class="card" id="cl_cash" style="position:absolute;right:100px;top:440px;width:600px;padding:40px;text-align:center;border-color:var(--red);background:rgba(215,38,61,.16)">
 <div class="lbl" style="color:#fff">Cash needed to close<br>(with 10% down)</div><div class="money" style="font-size:76px;margin-top:16px;white-space:nowrap">≈ $50K–$60K</div></div>
""")
js.append("".join(f"pop('#cl_c{i}',{t});" for i, (_, t) in enumerate(chips)) +
          f"pop('#cl_pct',{kw(c,'usually')});pop('#cl_amt',{kw(c,'eight')});pop('#cl_cash',{kw(c,'roughly')});")


def bars(prefix, items, top, maxw, maxv):
    """items: [(label, value_text, value, color, t)]"""
    html = ""
    for i, (lab, vt, v, col, t) in enumerate(items):
        y = top + i * 130
        w = int(maxw * v / maxv)
        html += (f'<div class="blabel" id="{prefix}_l{i}" style="left:120px;top:{y}px">{lab}</div>'
                 f'<div class="track" style="left:120px;top:{y + 42}px;width:{maxw}px"><div class="bar" id="{prefix}_b{i}" style="background:{col};width:{w}px"></div></div>'
                 f'<div class="money" id="{prefix}_v{i}" style="position:absolute;left:{140 + maxw}px;top:{y + 46}px;font-size:56px">{vt}</div>')
        js.append(f"fade('#{prefix}_l{i}',{t});grow('#{prefix}_b{i}',{t},{w});fade('#{prefix}_v{i}',{t + .5});")
    return html


# 4. Property tax
t = S["tax"]
scene("tax", tag("tx", 2, "Property tax", t["start"] + .1) + tracker("tax", 2507, 2814, kw(t, "another")) + f"""
<div id="tx_r" style="position:absolute;left:120px;top:290px"><div class="h" style="font-size:80px">~0.90% <span style="font-size:44px;color:var(--mute)">of value / year</span></div>
<div class="money plus" style="font-size:80px" id="tx_add">+$307/mo</div></div>
{bars("tx", [("Alabama", "0.43%", .43, "#3DDC97", kw(t, "alabama")), ("U.S. average", "0.90%", .90, "#FFC857", kw(t, "national"))], 560, 1100, 1.0)}
<div id="tx_nj" class="chip" style="position:absolute;left:120px;top:830px;border-color:var(--red)">New Jersey: home to many of the highest-tax counties</div>
<div id="tx_up" class="tag" style="position:absolute;right:90px;top:300px;font-size:32px;padding:16px 24px">Can rise every year</div>
""")
js.append(f"pop('#tx_r',{kw(t,'national')});fade('#tx_add',{kw(t,'another')});pop('#tx_nj',{kw(t,'jersey')});pop('#tx_up',{kw(t,'unlike')});")

# 5. Insurance
i_ = S["insurance"]
scene("insurance", tag("in", 3, "Homeowners insurance", i_["start"] + .1) + tracker("insurance", 2814, 3022, kw(i_, "roughly")) + f"""
<div id="in_r" style="position:absolute;left:120px;top:290px"><div class="h" style="font-size:80px">~$2,490 <span style="font-size:44px;color:var(--mute)">/ year (U.S. avg)</span></div>
<div class="money plus" style="font-size:80px" id="in_add">+$208/mo</div></div>
{bars("in", [("U.S. average", "$2,490/yr", 2490, "#FFC857", kw(i_, "national")), ("Florida", "$8,471/yr", 8471, "#D7263D", kw(i_, "florida"))], 560, 1100, 8471)}
<div id="in_up" class="tag" style="position:absolute;right:90px;top:300px;font-size:32px;padding:16px 24px">Up 5 years straight</div>
<div id="in_req" class="chip" style="position:absolute;left:120px;top:830px">Required by your lender</div>
""")
js.append(f"pop('#in_r',{kw(i_,'twenty')});fade('#in_add',{kw(i_,'roughly')});pop('#in_up',{kw(i_,'climbed')});pop('#in_req',{kw(i_,'skip')});")

# 6. PMI
p = S["pmi"]
scene("pmi", tag("pm", 4, "PMI", p["start"] + .1) + tracker("pmi", 3022, 3176, kw(p, "fifty")) + f"""
<div class="h" id="pm_sub" style="position:absolute;left:330px;top:175px;font-size:44px;color:var(--mute)">Private mortgage insurance</div>
<div class="card" id="pm_a" style="position:absolute;left:120px;top:320px;width:760px;padding:36px"><div class="lbl">Who pays it?</div><div class="h" style="font-size:60px;margin-top:8px">You, if you put down<br>less than 20%</div></div>
<div class="card" id="pm_b" style="position:absolute;left:120px;top:590px;width:760px;padding:36px;border-color:var(--red)"><div class="lbl">Who it protects</div><div class="h" style="font-size:60px;margin-top:8px">The lender. <span style="color:var(--red)">Not you.</span></div></div>
<div id="pm_c" style="position:absolute;left:1000px;top:380px"><div class="lbl">~0.5% of the loan / year</div><div class="money plus" style="font-size:110px">+$154/mo</div></div>
<div id="pm_d" class="card" style="position:absolute;left:1000px;top:620px;width:800px;padding:30px;border-color:var(--green);background:rgba(61,220,151,.12)"><div class="h" style="font-size:48px;color:var(--green)">Removable at 20% equity</div><div style="font-size:30px;color:var(--mute);margin-top:8px">Ask your lender to cancel it</div></div>
""")
js.append(f"fade('#pm_sub',{p['start']+.3});pop('#pm_a',{kw(p,'less')});pop('#pm_b',{kw(p,'protects')});pop('#pm_c',{kw(p,'typical')});pop('#pm_d',{kw(p,'good')});")

# 7. Maintenance
m = S["maintenance"]
mchips = [("Roof", kw(m, "roof")), ("Water heater", kw(m, "water")), ("A/C", kw(m, "heater") + .6), ("Surprises", kw(m, "surprise"))]
mh = "".join(f'<span class="chip" id="mt_c{i}">{a}</span>' for i, (a, _) in enumerate(mchips))
scene("maintenance", tag("mt", 5, "Maintenance", m["start"] + .1) + tracker("maintenance", 3176, 3518, kw(m, "forty")) + f"""
<div id="mt_r" style="position:absolute;left:120px;top:300px"><div class="lbl">Rule of thumb</div><div class="h" style="font-size:96px">1% – 2% <span style="font-size:44px;color:var(--mute)">of value / year</span></div></div>
<div id="mt_a" style="position:absolute;left:120px;top:500px"><div class="lbl">At 1% on a $410K home</div><div class="money plus" style="font-size:110px">+$342/mo</div></div>
<div style="position:absolute;left:120px;top:740px;width:1600px">{mh}</div>
<div id="mt_n" class="tag" style="position:absolute;right:90px;top:300px;font-size:32px;padding:16px 24px">Almost nobody budgets this</div>
""")
js.append(f"pop('#mt_n',{kw(m,'nobody')});pop('#mt_r',{kw(m,'rule')});pop('#mt_a',{kw(m,'forty')});" + "".join(f"pop('#mt_c{i}',{t});" for i, (_, t) in enumerate(mchips)))

# 8. Total
T = S["total"]
segs = [("Mortgage (P&I)", 2507, "#2B59C3", kw(T, "mortgage")), ("Property tax", 307, "#FFC857", kw(T, "taxes")),
        ("Insurance", 208, "#3DDC97", kw(T, "insurance")), ("PMI", 154, "#9B5DE5", kw(T, "fifty")),
        ("Maintenance", 342, "#D7263D", kw(T, "maintenance"))]
W, x, segh, legend = 1680, 120, "", ""
for i, (lab, v, col, tt) in enumerate(segs):
    w = round(W * v / 3518)
    segh += f'<div id="tt_s{i}" style="position:absolute;left:{x}px;top:330px;height:120px;width:{w}px;background:{col};transform-origin:left center"></div>'
    legend += f'<div id="tt_g{i}" style="position:absolute;left:{120 + i * 340}px;top:490px;font-size:30px"><span style="display:inline-block;width:22px;height:22px;border-radius:6px;background:{col};margin-right:10px"></span>{lab}<br><b class="money" style="font-size:44px">${v:,}</b></div>'
    js.append(f"tl.fromTo('#tt_s{i}',{{scaleX:0}},{{scaleX:1,duration:.6,ease:'power3.out'}},{tt});fade('#tt_g{i}',{tt});")
    x += w
scene("total", f"""
<div class="h title" id="tt_t" style="top:110px">The real monthly cost</div>
<div class="track" style="left:120px;top:330px;width:{W}px;height:120px"></div>{segh}{legend}
<div id="tt_tot" style="position:absolute;left:0;right:0;top:600px;text-align:center"><div class="money" style="font-size:150px" id="tt_v">$0</div></div>
<div id="tt_more" class="tag" style="position:absolute;left:0;right:0;margin:auto;width:1100px;top:810px;text-align:center;font-size:40px;padding:14px;white-space:nowrap">+$1,011/mo more than you were quoted</div>
""")
js.append(f"pop('#tt_t',{T['start']+.1});pop('#tt_tot',{kw(T,'about')});count('#tt_v',0,3518,{kw(T,'about')},1.5,v=>usd(v)+'/mo');pop('#tt_more',{kw(T,'more')});")

# 9. Interest
I = S["interest"]
scene("interest", f"""
<div class="h title" id="ir_t" style="top:110px">30 years at 7.2%</div>
{bars("ir", [("The house", "$410,000", 410000, "#2B59C3", kw(I, "thirty")), ("Interest alone", "$533,602", 533602, "#D7263D", kw(I, "pay"))], 340, 1150, 533602)}
<div id="ir_m" class="h" style="position:absolute;left:120px;top:690px;font-size:70px">You pay <span style="color:var(--red)">more in interest</span><br>than the house costs.</div>
""")
js.append(f"pop('#ir_t',{I['start']+.1});pop('#ir_m',{kw(I,'more')});")

# 10. Tips
P = S["tips"]
tips = [("Get quotes from at least 3 lenders", kw(P, "get")), ("Shop your insurance every year", kw(P, "shop")),
        ("Check property tax before you fall in love", kw(P, "check")), ("Aim for 20% down to skip PMI", kw(P, "aim"))]
th = "".join(f'<div class="tip" id="tp_{i}"><div class="n">{i + 1}</div>{a}</div>' for i, (a, _) in enumerate(tips))
scene("tips", f"""
<div class="h title" id="tp_t" style="top:110px">How to shrink the number</div>
<div style="position:absolute;left:120px;top:280px">{th}</div>
""")
js.append(f"pop('#tp_t',{P['start']+.1});" + "".join(f"pop('#tp_{i}',{t});" for i, (_, t) in enumerate(tips)))

# 11. Outro
O = S["outro"]
scene("outro", f"""
<div id="ou_b" style="position:absolute;left:0;right:0;top:220px;text-align:center">
 <div class="lbl" style="font-size:36px">The</div>
 <div class="h" style="font-size:120px">American<br><span style="color:var(--red)">Property</span> Report</div></div>
<div id="ou_s" class="tag" style="position:absolute;left:0;right:0;margin:auto;width:520px;top:640px;text-align:center;font-size:52px;padding:22px">Subscribe</div>
<div id="ou_q" class="h" style="position:absolute;left:0;right:0;top:790px;text-align:center;font-size:54px">What city are <span style="color:var(--gold)">you</span> buying in?</div>
""")
js.append(f"pop('#ou_b',{O['start']+.1});pop('#ou_s',{kw(O,'subscribe')});"
          f"tl.fromTo('#ou_s',{{scale:1}},{{scale:1.08,duration:.3,yoyo:true,repeat:3}},{kw(O,'subscribe')+.6});pop('#ou_q',{kw(O,'comments')});")

# Voiceover clips
for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')

cap_html, cap_js = captions(scenes, 6, 955, 46)
body.append(cap_html)
js.append(cap_js)
body.append('<div class="brand" style="left:40px;bottom:24px;font-size:20px">The American <b>Property</b> Report</div>')

(ROOT / "index.html").write_text(page(1920, 1080, TOTAL, "\n".join(body), "\n".join(js), CSS))
print("wrote", ROOT / "index.html", "duration", TOTAL)
