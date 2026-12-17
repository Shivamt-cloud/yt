"""Static thumbnails for video 2 (frozen house), written as one-frame HyperFrames projects."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tools").is_dir()) / "tools"))
import sys, pathlib, json, shutil
import house

BASE = HERE
FROZEN = "#{p}_ice,#{p}_lock{{opacity:1!important}} #{p}_wl,#{p}_wr{{opacity:.35}}"
CSS = """*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{w}px;height:{h}px;overflow:hidden;background:#0A1F44}}
#root{{position:relative;width:100%;height:100%;font-family:Montserrat;font-weight:900;color:#fff;overflow:hidden;background:radial-gradient(ellipse at 65% 40%,#1F4FA8 0%,#0A1F44 55%,#050E22 100%)}}
.clip{{position:absolute;inset:0}}.stripe{{position:absolute;left:0;right:0;top:0;height:22px;display:flex}}.stripe i{{flex:1}}
.sh{{text-shadow:0 10px 0 rgba(0,0,0,.4)}}.ice{{color:#8FD3FF}}.tag{{background:#D7263D;border-radius:16px;display:inline-block}}
.brand{{letter-spacing:.06em;color:#9FB3D1}}.brand b{{color:#D7263D}}.flake{{position:absolute;border-radius:50%;background:#fff}}"""
STRIPE = '<div class="stripe"><i style="background:#D7263D"></i><i style="background:#fff"></i><i style="background:#D7263D"></i><i style="background:#fff"></i><i style="background:#2B59C3"></i></div>'


def flakes(n, w, h):
    return "".join(f'<div class="flake" style="left:{(i * 211) % w}px;top:{(i * 137) % h}px;width:{6 + i % 4 * 4}px;height:{6 + i % 4 * 4}px;opacity:{.3 + i % 3 * .2}"></div>' for i in range(n))


def write(name, w, h, inner, extra_css=""):
    d = BASE / name
    d.mkdir(exist_ok=True)
    for f in ("hyperframes.json", "meta.json", "package.json"):
        shutil.copy(BASE / "long" / f, d / f)
    (d / "index.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={w}, height={h}" />
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS.format(w=w, h=h)}{extra_css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="{w}" data-height="{h}"><div class="clip" data-start="0" data-duration="1">{STRIPE}{inner}</div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>""")


# A: frozen house + "FROZEN" + "Who wins in 2027?"
write("thumb-a", 1920, 1080, f"""{flakes(40, 1920, 1080)}
<div style="position:absolute;right:60px;top:170px">{house.svg('t', 860, 680)}</div>
<div class="sh" style="position:absolute;left:90px;top:110px;font-size:84px;line-height:1">THE HOUSING<br>MARKET IS</div>
<div class="sh ice" style="position:absolute;left:80px;top:300px;font-size:230px;line-height:1;letter-spacing:-.02em">FROZEN</div>
<div class="tag sh" style="position:absolute;left:90px;top:600px;padding:18px 40px;font-size:92px;transform:rotate(-2deg)">WHO WINS IN <span style="color:#FFC857">2027</span>?</div>
<div class="brand" style="position:absolute;left:90px;bottom:60px;font-size:34px">THE AMERICAN <b>PROPERTY</b> REPORT</div>
""", FROZEN.format(p="t"))

# B: "Lowest since 2010" + locked frozen house
write("thumb-b", 1920, 1080, f"""{flakes(40, 1920, 1080)}
<div style="position:absolute;right:50px;top:200px">{house.svg('t', 800, 632)}</div>
<div class="sh" style="position:absolute;left:90px;top:120px;font-size:96px;line-height:1">HOME SALES</div>
<div class="sh" style="position:absolute;left:90px;top:240px;font-size:96px;line-height:1">LOWEST SINCE</div>
<div class="sh" style="position:absolute;left:80px;top:350px;font-size:300px;line-height:1;color:#FFC857;letter-spacing:-.03em">2010</div>
<div class="tag sh" style="position:absolute;left:90px;top:700px;padding:16px 36px;font-size:76px">HERE'S WHY</div>
<div class="brand" style="position:absolute;right:90px;bottom:50px;font-size:34px">THE AMERICAN <b>PROPERTY</b> REPORT</div>
""", FROZEN.format(p="t"))

# Short cover
write("thumb-short", 1080, 1920, f"""{flakes(50, 1080, 1920)}
<div class="brand" style="position:absolute;left:0;right:0;text-align:center;top:150px;font-size:36px">THE AMERICAN <b>PROPERTY</b> REPORT</div>
<div style="position:absolute;left:120px;top:260px">{house.svg('t', 840, 663)}</div>
<div class="sh" style="position:absolute;left:0;right:0;text-align:center;top:980px;font-size:88px;line-height:1">THE MARKET IS</div>
<div class="sh ice" style="position:absolute;left:0;right:0;text-align:center;top:1080px;font-size:200px;line-height:1">FROZEN</div>
<div style="position:absolute;left:0;right:0;text-align:center;top:1330px"><span class="tag sh" style="padding:20px 40px;font-size:70px">WHO WINS IN <span style="color:#FFC857">2027</span>?</span></div>
""", FROZEN.format(p="t"))
print("ok")

# Short #2 cover: locked house + "Why nobody is selling" + "+$689/month"
write("thumb-short2", 1080, 1920, f"""{flakes(30, 1080, 1920)}
<div class="brand" style="position:absolute;left:0;right:0;text-align:center;top:150px;font-size:36px">THE AMERICAN <b>PROPERTY</b> REPORT</div>
<div class="sh" style="position:absolute;left:0;right:0;text-align:center;top:250px;font-size:104px;line-height:1">WHY <span style="color:#D7263D">NOBODY</span><br>IS SELLING</div>
<div style="position:absolute;left:150px;top:500px">{house.svg('t', 780, 616)}</div>
<div style="position:absolute;left:0;right:0;text-align:center;top:1180px"><span class="sh" style="font-size:210px;color:#FFC857;letter-spacing:-.03em">+$689</span></div>
<div class="sh" style="position:absolute;left:0;right:0;text-align:center;top:1420px;font-size:78px">EVERY MONTH</div>
<div style="position:absolute;left:0;right:0;text-align:center;top:1560px"><span class="tag sh" style="padding:18px 40px;font-size:62px">IF THEY MOVE</span></div>
""", "#t_lock{opacity:1!important}")
print("ok short2")
