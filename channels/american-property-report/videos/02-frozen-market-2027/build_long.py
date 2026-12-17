"""Video 2 (1920x1080): 'The Housing Market Is Frozen. Who Wins in 2027?'"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib
from common import load, kw, captions, page, GAP
import house

ROOT = HERE / "long"
scenes, TOTAL = load(ROOT / "assets/vo/timings.json")
S = {s["id"]: s for s in scenes}
end = lambda sid: round(S[sid]["start"] + S[sid]["duration"] + GAP, 3)

CSS = """
.title{position:absolute;left:120px;top:110px;font-size:80px}
.lbl{font-size:28px;color:var(--mute);font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.src{font-size:20px;color:var(--mute);font-family:Inter;font-weight:400}
.statrow{display:flex;justify-content:space-between;align-items:center;padding:22px 30px;margin-bottom:18px;font-size:38px;font-weight:600}
.statrow .money{font-size:46px}
.was{font-size:26px;color:var(--mute);font-weight:400;margin-left:12px}
.pill{display:inline-flex;flex-direction:column;align-items:center;padding:18px 34px;border-radius:24px;font-family:Montserrat;font-weight:900;font-size:64px}
.pill small{font-family:Inter;font-size:22px;font-weight:600;letter-spacing:.05em;text-transform:uppercase;opacity:.85}
.item{display:flex;align-items:center;gap:22px;font-size:38px;font-weight:600;margin-bottom:26px}
.num{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:900;font-size:34px;flex:none}
.stamp{position:absolute;font-family:Montserrat;font-weight:900;color:#8FD3FF;border:12px solid #8FD3FF;border-radius:24px;padding:6px 36px;letter-spacing:.06em;transform:rotate(-12deg)}
.fcard{position:absolute;top:330px;width:540px;height:560px;padding:40px}
.chk{width:70px;height:70px;flex:none}
"""

body, js = [], []


def scene(sid, inner, fade=True):
    s = S[sid]
    body.append(f'<div class="clip" id="sc_{sid}" data-start="{s["start"]}" data-duration="{round(s["duration"] + GAP, 3)}">{inner}</div>')
    if fade:
        js.append(f"tl.to('#sc_{sid}',{{opacity:0,duration:.3}},{end(sid) - 0.3:.3f});")


def add(*lines):
    js.extend(lines)


# ---------- The house stage (hook -> thaw) ----------
H, h, n, li, lo, th = "h", S["hook"], S["numbers"], S["lockedin"], S["lockedout"], S["thaw"]
stage_end = end("thaw")
body.append(f'<div class="clip" id="stage" data-start="0" data-duration="{stage_end}" style="inset:auto;left:1080px;top:200px;width:760px;height:600px">{house.svg(H, 760, 600)}</div>')
add(f"tl.fromTo('#stage',{{x:-500,y:40,scale:.92}},{{x:-500,y:40,scale:.92,duration:.01}},0);",
    f"tl.to('#stage',{{x:0,y:0,scale:1,duration:1.1,ease:'power3.inOut'}},{n['start']:.2f});",
    f"tl.to('#stage',{{opacity:0,duration:.3}},{stage_end - .3:.2f});")
bjs, _ = house.build(H, 0.4)
add(bjs, house.freeze(H, kw(h, "frozen")), house.lock(H, kw(li, "locked")), house.buyer(H, kw(lo, "buyers")),
    house.crack(H, [kw(th, "crack"), kw(th, "crack") + .7, kw(th, "crack") + 1.4]),
    house.sign(H, kw(th, "homes"), kw(th, "cut")), house.melt(H, kw(th, "slowly")))
snow_html, snow_js = house.snow(40, 1920, 1080, kw(h, "frozen"), kw(th, "slowly") + 1.5, "snow")
body.append(snow_html); add(snow_js)

# ---------- 1. Hook ----------
scene("hook", f"""
<div id="hk_h" class="h" style="position:absolute;left:0;right:0;top:70px;text-align:center;font-size:76px">Home sales: lowest since <span style="color:var(--red)">2010</span></div>
<div id="hk_p" class="card" style="position:absolute;left:110px;top:380px;width:380px;padding:30px;text-align:center"><div class="lbl">Prices</div><div class="money" style="font-size:72px;color:var(--green)">▼ slipping</div></div>
<div id="hk_c" class="card" style="position:absolute;right:110px;top:380px;width:380px;padding:30px;text-align:center;border-color:var(--red)"><div class="lbl">Cost to buy</div><div class="money" style="font-size:72px;color:var(--red)">still high</div></div>
<div id="hk_f" class="stamp" style="left:640px;top:410px;font-size:120px">FROZEN</div>
<div id="hk_q" class="h" style="position:absolute;left:0;right:0;top:830px;text-align:center;font-size:62px">Who wins in <span style="color:var(--gold)">2027</span>?</div>
""")
add(f"pop('#hk_h',{kw(h,'lowest')-.3});pop('#hk_p',{kw(h,'prices')});pop('#hk_c',{kw(h,'cheaper')});",
    f"tl.fromTo('#hk_f',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.35,ease:'power4.in'}},{kw(h,'frozen')+.2});",
    f"tl.to('#hk_f',{{opacity:0,duration:.3}},{kw(h,'wins')-.4});pop('#hk_q',{kw(h,'wins')-.2});")

# ---------- 2. Numbers ----------
scene("numbers", f"""
<div class="h title" id="nb_t">The numbers <span style="font-size:44px;color:var(--mute)">· Nov 2026</span></div>
<div class="lbl" id="nb_l" style="position:absolute;left:120px;top:235px">Existing-home sales (annual pace)</div>
<div id="nb_b0l" style="position:absolute;left:120px;top:290px;font-size:30px">Nov 2025</div>
<div class="track" style="position:absolute;left:300px;top:282px;width:640px;height:56px;border-radius:12px;background:rgba(255,255,255,.07)"><div class="bar" id="nb_b0" style="position:absolute;left:0;top:0;bottom:0;width:640px;background:#2B59C3;border-radius:12px"></div></div>
<div id="nb_b1l" style="position:absolute;left:120px;top:370px;font-size:30px">Nov 2026</div>
<div class="track" style="position:absolute;left:300px;top:362px;width:640px;height:56px;border-radius:12px;background:rgba(255,255,255,.07)"><div class="bar" id="nb_b1" style="position:absolute;left:0;top:0;bottom:0;width:546px;background:#D7263D;border-radius:12px"></div></div>
<div class="money" id="nb_v0" style="position:absolute;left:800px;top:286px;font-size:40px;color:#fff">4.09M</div>
<div class="money" id="nb_v1" style="position:absolute;left:700px;top:366px;font-size:40px;color:#fff">3.49M</div>
<div id="nb_tag" class="tag" style="position:absolute;left:120px;top:460px;font-size:34px;padding:14px 24px">▼ 14.7% · slowest since July 2010</div>
<div id="nb_p" class="card" style="position:absolute;left:120px;top:580px;width:820px;padding:32px 40px;display:flex;justify-content:space-between;align-items:center">
 <div><div class="lbl">Median home price</div><div class="money" style="font-size:88px" id="nb_pv">$0</div></div>
 <div style="text-align:right"><div class="money" style="font-size:52px;color:var(--green)">▼ 0.1%</div><div class="lbl">vs last year</div></div></div>
<div id="nb_2" class="chip" style="position:absolute;left:120px;top:810px;padding:12px 24px;font-size:30px;border-radius:999px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18)">2nd month in a row of yearly price declines</div>
<div class="src" style="position:absolute;left:120px;top:890px">Source: National Association of Realtors, Nov 2026 existing-home sales (released Dec 9, 2026)</div>
""")
add(f"pop('#nb_t',{n['start']+.2});fade('#nb_l',{kw(n,'pace')});",
    f"fade('#nb_b0l',{kw(n,'pace')});grow('#nb_b0',{kw(n,'pace')},640);fade('#nb_v0',{kw(n,'pace')+.6});",
    f"fade('#nb_b1l',{kw(n,'three')});grow('#nb_b1',{kw(n,'three')},546);fade('#nb_v1',{kw(n,'three')+.6});",
    f"pop('#nb_tag',{kw(n,'fifteen')});pop('#nb_p',{kw(n,'median')});count('#nb_pv',0,409400,{kw(n,'median')+.2},1.4);",
    f"pop('#nb_2',{kw(n,'second')});")

# ---------- 3. Locked-in ----------
scene("lockedin", f"""
<div class="h title" id="li_t">The <span style="color:var(--gold)">locked-in</span> homeowner</div>
<div id="li_49" style="position:absolute;left:120px;top:240px;display:flex;align-items:baseline;gap:24px">
 <div class="money" style="font-size:150px" id="li_49v">0%</div><div style="font-size:40px;font-weight:600;line-height:1.2">of U.S. mortgages<br>are <span style="color:var(--gold)">below 4%</span></div></div>
<div class="src" id="li_src" style="position:absolute;left:120px;top:450px">Realtor.com analysis of FHFA data, Q2 2026</div>
<div id="li_r" style="position:absolute;left:120px;top:500px;display:flex;align-items:center;gap:30px">
 <div class="pill" id="li_a" style="background:rgba(61,220,151,.15);border:3px solid var(--green);color:var(--green)"><small>Their loan</small>3.5%</div>
 <div class="h" id="li_ar" style="font-size:70px">→</div>
 <div class="pill" id="li_b" style="background:rgba(215,38,61,.18);border:3px solid var(--red);color:#fff"><small>Rate today</small>7.2%</div></div>
<div id="li_c" class="card" style="position:absolute;left:120px;top:690px;width:820px;padding:26px 36px;display:flex;align-items:center;justify-content:space-between">
 <div><div class="lbl">Moving costs them</div><div class="money" style="font-size:80px;color:var(--red)">+$689/mo</div></div><div class="lbl" style="text-align:right">on a<br>$300K loan</div></div>
<div id="li_s" class="tag" style="position:absolute;left:120px;top:870px;font-size:30px;padding:10px 22px">So they stay put → fewer homes for sale</div>
""")
add(f"pop('#li_t',{kw(li,'meet')});pop('#li_49',{kw(li,'half')});count('#li_49v',0,49,{kw(li,'half')},1.2,v=>Math.round(v)+'%');fade('#li_src',{kw(li,'half')+.5});",
    f"pop('#li_a',{kw(li,'four')});pop('#li_b',{kw(li,'today')});fade('#li_ar',{kw(li,'today')});",
    f"pop('#li_c',{kw(li,'six')});pop('#li_s',{kw(li,'stay')});")

# ---------- 4. Locked-out ----------
g_angle = lambda v: (v - 80) / 50 * 180 - 90
scene("lockedout", f"""
<div class="h title" id="lo_t">The <span style="color:var(--red)">locked-out</span> buyer</div>
<div id="lo_rate" class="card" style="position:absolute;left:120px;top:250px;width:390px;padding:28px;text-align:center"><div class="lbl">Mortgage rate</div><div class="money" style="font-size:80px">7%+</div></div>
<div id="lo_price" class="card" style="position:absolute;left:550px;top:250px;width:390px;padding:28px;text-align:center"><div class="lbl">Prices</div><div class="money" style="font-size:50px;line-height:1.6;white-space:nowrap">near record</div></div>
<div id="lo_g" class="card" style="position:absolute;left:120px;top:450px;width:820px;height:300px;padding:24px 36px">
 <div class="lbl">NAR housing affordability index</div>
 <svg width="300" height="170" viewBox="0 0 300 170" style="position:absolute;left:40px;top:90px">
  <path d="M20,150 A130,130 0 0 1 280,150" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="26"/>
  <path d="M20,150 A130,130 0 0 1 150,20" fill="none" stroke="#D7263D" stroke-width="26"/>
  <path d="M150,20 A130,130 0 0 1 280,150" fill="none" stroke="#3DDC97" stroke-width="26"/>
  <g id="lo_needle"><rect x="146" y="40" width="8" height="112" rx="4" fill="#fff"/></g>
  <circle cx="150" cy="150" r="14" fill="#fff"/></svg>
 <div style="position:absolute;left:400px;top:110px"><div class="money" style="font-size:110px" id="lo_gv">109.1</div><div class="lbl">was 109.1 a year ago</div></div></div>
<div id="lo_eq" class="h" style="position:absolute;left:120px;top:800px;font-size:46px">Fewer sellers + priced-out buyers = <span style="color:#8FD3FF">FROZEN</span></div>
""")
add(f"pop('#lo_t',{lo['start']+.2});pop('#lo_rate',{kw(lo,'rates')});pop('#lo_price',{kw(lo,'prices')});",
    f"pop('#lo_g',{kw(lo,'national')});count('#lo_gv',109.1,104.3,{kw(lo,'dropped')},1.4,v=>v.toFixed(1));",
    f"tl.set('#lo_needle',{{svgOrigin:'150 150',rotation:{g_angle(109.1):.1f}}},0);tl.to('#lo_needle',{{rotation:{g_angle(104.3):.1f},duration:1.4,ease:'elastic.out(1,.5)'}},{kw(lo,'dropped')});",
    f"pop('#lo_eq',{kw(lo,'fewer')});")

# ---------- 5. Thaw ----------
rows = [("Homes for sale", "+4.2%", "vs last year", kw(th, "four")), ("Days on market", "39", "was 36", kw(th, "thirty")),
        ("Months of supply", "5.2", "was 4.2", kw(th, "supply")), ("Listings with a price cut", "~42%", "Altos, Dec 2026", kw(th, "ten"))]
rh = "".join(f'<div class="statrow card" id="th_r{i}"><span>{a}</span><span><span class="money">{b}</span><span class="was">{c}</span></span></div>' for i, (a, b, c, _) in enumerate(rows))
scene("thaw", f"""
<div class="h title" id="th_t">The ice is <span style="color:#8FD3FF">cracking</span></div>
<div style="position:absolute;left:120px;top:250px;width:860px">{rh}</div>
<div id="th_s" class="tag" style="position:absolute;left:120px;top:770px;font-size:36px;padding:14px 26px;background:var(--green);color:#0A1F44">Power is slowly shifting to buyers</div>
<div class="src" style="position:absolute;left:120px;top:880px">Sources: NAR (Nov 2026), Altos Research weekly report (Dec 7, 2026)</div>
""")
add(f"pop('#th_t',{kw(th,'crack')-.5});" + "".join(f"pop('#th_r{i}',{t});" for i, (_, _, _, t) in enumerate(rows)),
    f"pop('#th_s',{kw(th,'slowly')});")

# ---------- 6. Forecast ----------
f_ = S["forecast"]
rate_x = lambda r: 40 + (r - 6.0) / 1.5 * 380
marks = [("Goldman Sachs", 6.4, kw(f_, "goldman")), ("Realtor.com", 6.9, kw(f_, "realtor")), ("Fannie Mae", 7.2, kw(f_, "fannie"))]
mh = "".join(f'<div id="fc_m{i}" style="position:absolute;left:{rate_x(r) - 11}px;top:229px;width:22px;height:22px;border-radius:50%;background:{c};border:4px solid #0A1F44"></div>'
             f'<div id="fc_ml{i}" style="position:absolute;left:40px;top:{300 + i * 76}px;width:460px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600">'
             f'<span><span style="display:inline-block;width:18px;height:18px;border-radius:50%;background:{c};margin-right:12px"></span>{lab}</span><b class="money" style="font-size:40px">{r}%</b></div>'
             for i, ((lab, r, _), c) in enumerate(zip(marks, ["#3DDC97", "#FFC857", "#D7263D"])))
scene("forecast", f"""
<div id="fc_y" style="position:absolute;left:120px;top:90px;height:110px;width:420px;overflow:hidden">
 <div id="fc_y0" class="h" style="position:absolute;top:0;font-size:100px;color:var(--mute)">2026</div>
 <div id="fc_y1" class="h" style="position:absolute;top:0;font-size:100px;color:var(--gold)">2027</div></div>
<div id="fc_tt" class="h" style="position:absolute;left:440px;top:112px;font-size:64px">forecast</div>
<div id="fc_nc" class="tag" style="position:absolute;right:120px;top:120px;font-size:40px;padding:14px 26px">No crash. No boom.</div>
<div class="card fcard" id="fc_c0" style="left:120px">
 <div class="lbl">Mortgage rates</div>
 <div style="position:absolute;left:40px;top:150px;width:460px;font-size:22px;color:var(--mute);display:flex;justify-content:space-between"><span>6.0%</span><span>7.5%</span></div>
 <div style="position:absolute;left:40px;top:236px;width:420px;height:10px;border-radius:5px;background:rgba(255,255,255,.15)"></div>
 <div id="fc_rng" style="position:absolute;left:{rate_x(6.4)}px;top:233px;width:{rate_x(7.2) - rate_x(6.4)}px;height:16px;border-radius:8px;background:var(--gold);opacity:.5"></div>{mh}</div>
<div class="card fcard" id="fc_c1" style="left:690px">
 <div class="lbl">Home prices</div>
 <div class="money" style="font-size:72px;margin-top:20px;line-height:1.1">+0.6%<br><span style="font-size:48px;color:#fff">to</span> +1.3%</div>
 <svg width="460" height="180" viewBox="0 0 460 180" style="position:absolute;left:40px;top:300px">
  <line x1="0" y1="150" x2="460" y2="150" stroke="rgba(255,255,255,.15)" stroke-width="3"/>
  <path id="fc_line" d="M0,110 C80,104 140,112 210,100 S340,98 460,92" fill="none" stroke="#3DDC97" stroke-width="8" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/></svg>
 <div class="tag" id="fc_flat" style="position:absolute;left:40px;bottom:40px;font-size:30px;padding:10px 20px;background:rgba(255,255,255,.1)">≈ basically flat</div></div>
<div class="card fcard" id="fc_c2" style="left:1260px">
 <div class="lbl">Home sales</div>
 <div class="h" style="font-size:66px;margin-top:20px;line-height:1.05">Fewest<br>since <span style="color:var(--red)">1995</span></div>
 <div class="money" style="font-size:64px;margin-top:40px">3.89M</div><div class="lbl">Realtor.com, full-year 2027</div></div>
<div class="src" style="position:absolute;left:120px;top:910px">Forecasts as reported Dec 2026 (Axios, Realtor.com, Fannie Mae, Goldman Sachs, Zillow). Forecasts can be wrong.</div>
""")
add(f"tl.fromTo('#fc_y0',{{y:0}},{{y:-120,duration:.5,ease:'power3.in'}},{f_['start']+.6});",
    f"tl.fromTo('#fc_y1',{{y:120}},{{y:0,duration:.6,ease:'back.out(1.6)'}},{f_['start']+.9});fade('#fc_tt',{f_['start']+1.2});",
    f"pop('#fc_nc',{kw(f_,'crash')});pop('#fc_c0',{kw(f_,'mortgage')});",
    "".join(f"tl.fromTo('#fc_m{i}',{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.4,ease:'bounce.out'}},{t});pop('#fc_ml{i}',{t});" for i, (_, _, t) in enumerate(marks)),
    f"fade('#fc_rng',{kw(f_,'fannie')+.4});",
    f"pop('#fc_c1',{kw(f_,'prices')});tl.to('#fc_line',{{strokeDashoffset:0,duration:1.4,ease:'power2.out'}},{kw(f_,'flat')});pop('#fc_flat',{kw(f_,'flat')+.4});",
    f"pop('#fc_c2',{kw(f_,'fewest')});")

# ---------- 7. Winners & losers ----------
w = S["winners"]
wins = [("Patient buyers with steady income", kw(w, "patient")), ("Cash buyers · 30% of sales", kw(w, "cash")),
        ("First-time buyers · 31% share", kw(w, "first"))]
loss = [("Sellers expecting 2021 prices", kw(w, "sellers")), ("Anyone waiting for 3% rates", kw(w, "waiting"))]
wh = "".join(f'<div class="item" id="wn_{i}"><div class="num" style="background:var(--green);color:#0A1F44">{i + 1}</div>{a}</div>' for i, (a, _) in enumerate(wins))
lh = "".join(f'<div class="item" id="ls_{i}"><div class="num" style="background:var(--red)">✕</div>{a}</div>' for i, (a, _) in enumerate(loss))
scene("winners", f"""
<div class="h" id="wn_t" style="position:absolute;left:120px;top:90px;font-size:56px;color:var(--green)">WINNERS</div>
<div style="position:absolute;left:120px;top:180px;width:880px">{wh}</div>
<div class="h" id="ls_t" style="position:absolute;left:1090px;top:90px;font-size:56px;color:var(--red)">LOSERS</div>
<div style="position:absolute;left:1090px;top:180px;width:760px">{lh}</div>
<div id="ss" style="position:absolute;left:0;top:0;width:1920px;height:1080px">
 <div style="position:absolute;left:910px;top:800px;width:0;height:0;border-left:50px solid transparent;border-right:50px solid transparent;border-bottom:80px solid #9FB3D1"></div>
 <div id="ss_p" style="position:absolute;left:460px;top:776px;width:1000px;height:24px;border-radius:12px;background:#C9D6EA">
  <div style="position:absolute;left:20px;bottom:24px;width:260px;padding:16px 0;text-align:center;border-radius:16px;background:var(--green);color:#0A1F44;font-family:Montserrat;font-weight:900;font-size:40px">BUYERS</div>
  <div style="position:absolute;right:20px;bottom:24px;width:260px;padding:16px 0;text-align:center;border-radius:16px;background:var(--red);font-family:Montserrat;font-weight:900;font-size:40px">SELLERS</div></div></div>
""")
add(f"tl.fromTo('#ss_p',{{rotation:9,transformOrigin:'50% 50%'}},{{rotation:-10,duration:1.4,ease:'elastic.out(1,.45)'}},{kw(w,'wins')});",
    f"fade('#ss',{w['start']});pop('#wn_t',{kw(w,'winner')});" + "".join(f"pop('#wn_{i}',{t});" for i, (_, t) in enumerate(wins)),
    f"pop('#ls_t',{kw(w,'losers')});" + "".join(f"pop('#ls_{i}',{t});" for i, (_, t) in enumerate(loss)))

# ---------- 8. Playbook ----------
pb = S["playbook"]
CHECK = '<svg class="chk" viewBox="0 0 58 58"><circle cx="29" cy="29" r="27" fill="{bg}"/><path id="{id}" d="M16,30 L26,40 L43,20" fill="none" stroke="#0A1F44" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="44" stroke-dashoffset="44"/></svg>'
buy = [("Get pre-approved first", kw(pb, "pre")), ("Negotiate price + ask for closing-cost help", kw(pb, "negotiate")),
       ("Refinance later? Maybe. Don't count on it.", kw(pb, "refinance"))]
sell = [("Price it right from day one", kw(pb, "day")), ("Overpriced homes sit, then get cut", kw(pb, "overpriced"))]
bh = "".join(f'<div class="item" id="pb_b{i}" style="font-size:42px;margin-bottom:40px;line-height:1.2">{CHECK.format(bg="#3DDC97", id=f"pb_bc{i}")}{a}</div>' for i, (a, _) in enumerate(buy))
sh = "".join(f'<div class="item" id="pb_s{i}" style="font-size:42px;margin-bottom:40px;line-height:1.2">{CHECK.format(bg="#FFC857", id=f"pb_sc{i}")}{a}</div>' for i, (a, _) in enumerate(sell))
scene("playbook", f"""
<div class="h title" id="pb_t" style="top:90px">Your <span style="color:var(--gold)">2027</span> playbook</div>
<div class="card" id="pb_bc" style="position:absolute;left:120px;top:250px;width:820px;height:600px;padding:40px">
 <div class="tag" style="font-size:34px;padding:10px 24px;background:var(--green);color:#0A1F44;margin-bottom:34px">IF YOU'RE BUYING</div>{bh}</div>
<div class="card" id="pb_sc" style="position:absolute;left:980px;top:250px;width:820px;height:600px;padding:40px">
 <div class="tag" style="font-size:34px;padding:10px 24px;background:var(--gold);color:#0A1F44;margin-bottom:34px">IF YOU'RE SELLING</div>{sh}</div>
""")
add(f"pop('#pb_t',{pb['start']+.2});pop('#pb_bc',{kw(pb,'buying')});pop('#pb_sc',{kw(pb,'selling')});",
    "".join(f"pop('#pb_b{i}',{t});tl.to('#pb_bc{i}',{{strokeDashoffset:0,duration:.35}},{t + .3});" for i, (_, t) in enumerate(buy)),
    "".join(f"pop('#pb_s{i}',{t});tl.to('#pb_sc{i}',{{strokeDashoffset:0,duration:.35}},{t + .3});" for i, (_, t) in enumerate(sell)))

# ---------- 9. Outro ----------
o = S["outro"]
scene("outro", f"""
<div style="position:absolute;left:150px;top:200px">{house.svg('h2', 600, 474)}</div>
<div id="ou_b" style="position:absolute;left:880px;top:200px">
 <div class="lbl" style="font-size:32px">The</div>
 <div class="h" style="font-size:100px">American<br><span style="color:var(--red)">Property</span> Report</div></div>
<div id="ou_s" class="tag" style="position:absolute;left:880px;top:500px;font-size:48px;padding:18px 44px">Subscribe</div>
<div id="ou_q" class="h" style="position:absolute;left:150px;top:740px;font-size:52px">In 2027, are you…</div>
<div style="position:absolute;left:820px;top:730px;display:flex;gap:24px">
 <div class="pill" id="ou_0" style="font-size:44px;background:var(--green);color:#0A1F44">Buying?</div>
 <div class="pill" id="ou_1" style="font-size:44px;background:var(--gold);color:#0A1F44">Selling?</div>
 <div class="pill" id="ou_2" style="font-size:44px;background:rgba(255,255,255,.12)">Waiting?</div></div>
""", fade=False)
b2, _ = house.build("h2", o["start"] + .2, step=.12)
add(b2, f"tl.fromTo('#h2_sun',{{opacity:0,y:120}},{{opacity:1,y:0,duration:1}},{o['start'] + 1.2});",
    f"tl.fromTo('#h2_rays',{{rotation:0,transformOrigin:'680px 70px'}},{{rotation:120,duration:14,ease:'none'}},{o['start']});",
    f"pop('#ou_b',{o['start'] + .4});pop('#ou_s',{kw(o,'subscribe')});tl.fromTo('#ou_s',{{scale:1}},{{scale:1.08,duration:.3,yoyo:true,repeat:3}},{kw(o,'subscribe') + .5});",
    f"pop('#ou_q',{kw(o,'comments')});pop('#ou_0',{kw(o,'buying')});pop('#ou_1',{kw(o,'selling')});pop('#ou_2',{kw(o,'waiting')});")

# ---------- Audio + captions ----------
for s in scenes:
    body.append(f'<audio id="vo_{s["id"]}" src="assets/vo/{s["file"]}" data-start="{s["start"]}" data-duration="{s["duration"]}" data-volume="1"></audio>')
cap_html, cap_js = captions(scenes, 6, 955, 46)
body.append(cap_html); add(cap_js)
body.append('<div class="brand" style="left:40px;bottom:24px;font-size:20px">The American <b>Property</b> Report</div>')

(ROOT / "index.html").write_text(page(1920, 1080, TOTAL, "\n".join(body), "\n".join(js), CSS))
print("wrote", ROOT / "index.html", "duration", TOTAL)
for s in scenes:
    print(f"{s['id']:10s} {s['start']:7.2f}")
