"""Shared pieces for building the HyperFrames compositions from voiceover timings."""
import json, re

GAP = 0.35  # silence between scenes, seconds

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&family=Inter:wght@400;600;800&display=block" rel="stylesheet">')

BASE_CSS = """
:root{--navy:#0A1F44;--navy2:#0F2C5C;--red:#D7263D;--white:#FFFFFF;--gold:#FFC857;--mute:#9FB3D1;--green:#3DDC97}
*{margin:0;padding:0;box-sizing:border-box}
html,body{margin:0;width:W px;height:H px;overflow:hidden;background:var(--navy)}
#root{position:relative;width:100%;height:100%;font-family:'Inter',sans-serif;color:var(--white);overflow:hidden;
  background:radial-gradient(ellipse at 30% 20%, #16397A 0%, var(--navy) 55%, #06142E 100%)}
.clip{position:absolute;inset:0}
.grid{position:absolute;inset:-200px;opacity:.10;
  background-image:linear-gradient(#ffffff 1px,transparent 1px),linear-gradient(90deg,#ffffff 1px,transparent 1px);background-size:80px 80px}
.stripe{position:absolute;left:0;right:0;top:0;height:14px;display:flex}
.stripe i{flex:1}
.brand{position:absolute;font-family:'Montserrat';font-weight:800;letter-spacing:.08em;color:var(--mute);text-transform:uppercase}
.brand b{color:var(--red)}
.h{font-family:'Montserrat';font-weight:900;letter-spacing:-.02em;line-height:1.02}
.tag{display:inline-block;background:var(--red);color:#fff;font-family:'Montserrat';font-weight:800;border-radius:10px;text-transform:uppercase;letter-spacing:.04em}
.card{background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.12);border-radius:28px}
.money{font-family:'Montserrat';font-weight:900;color:var(--gold);font-variant-numeric:tabular-nums}
.plus{color:var(--green)}
.cap{position:absolute;left:0;right:0;text-align:center;font-family:'Montserrat';font-weight:800;color:rgba(255,255,255,.55)}
.cap span{display:inline-block;margin:0 .14em}
.bar{position:absolute;left:0;top:0;bottom:0;border-radius:12px}
"""

STRIPE = '<div class="stripe"><i style="background:#D7263D"></i><i style="background:#fff"></i><i style="background:#D7263D"></i><i style="background:#fff"></i><i style="background:#2B59C3"></i></div>'

JS_HELPERS = """
const tl = gsap.timeline({ paused: true });
const $ = s => document.querySelector(s);
const usd = v => '$' + Math.round(v).toLocaleString('en-US');
function count(sel, from, to, t, dur, fmt){ fmt = fmt || usd; const el=$(sel); const o={v:from}; el.textContent=fmt(from);
  tl.to(o,{v:to,duration:dur,ease:'power2.out',onUpdate:()=>{el.textContent=fmt(o.v)}},t); }
function pop(sel, t, d){ tl.fromTo(sel,{opacity:0,y:40,scale:.96},{opacity:1,y:0,scale:1,duration:d||.5,ease:'back.out(1.6)'},t); }
function fade(sel, t, d){ tl.fromTo(sel,{opacity:0},{opacity:1,duration:d||.4,ease:'power1.out'},t); }
function grow(sel, t, w, d){ tl.fromTo(sel,{width:0},{width:w,duration:d||.8,ease:'power3.out'},t); }
"""


def load(path):
    scenes = json.load(open(path))
    t = 0.3
    for s in scenes:
        s["start"] = round(t, 3)
        for w in s["words"]:
            w["abs"] = round(t + w["start"], 3)
            w["absend"] = round(t + w["end"], 3)
        t += s["duration"] + GAP
    return scenes, round(t + 1.2, 2)


def kw(scene, token, n=1):
    """Absolute start time of the nth word in a scene that contains token."""
    k = 0
    for w in scene["words"]:
        if token.lower() in re.sub(r"[^\w']", "", w["w"].lower()):
            k += 1
            if k == n:
                return w["abs"]
    raise KeyError(f"{token!r} #{n} not in scene {scene['id']}")


def captions(scenes, max_words, top, font_px, max_chars=999):
    """Caption chunks as timed clips plus per-word highlight JS. max_chars keeps long words on one line."""
    html, js, idx = [], [], 0
    for s in scenes:
        chunk = []
        words = s["words"]
        for i, w in enumerate(words):
            chunk.append(w)
            pause = i + 1 < len(words) and words[i + 1]["abs"] - w["absend"] > 0.16
            end_sent = pause and len(chunk) >= 2
            too_long = i + 1 < len(words) and len(" ".join(c["w"] for c in chunk + [words[i + 1]])) > max_chars
            if len(chunk) >= max_words or too_long or end_sent or i == len(words) - 1:
                st = chunk[0]["abs"]
                nxt = words[i + 1]["abs"] if i + 1 < len(words) else chunk[-1]["absend"] + 0.25
                dur = round(max(nxt - st, 0.2), 3)
                spans = "".join(f'<span id="cw{idx}_{j}">{c["w"]}</span>' for j, c in enumerate(chunk))
                html.append(f'<div class="cap clip" data-start="{st}" data-duration="{dur}" '
                            f'style="top:{top}px;font-size:{font_px}px">{spans}</div>')
                for j, c in enumerate(chunk):
                    js.append(f"tl.set('#cw{idx}_{j}',{{color:'#FFC857'}},{c['abs']});")
                    js.append(f"tl.set('#cw{idx}_{j}',{{color:'#FFFFFF'}},{c['absend']});")
                idx += 1
                chunk = []
    return "\n".join(html), "\n".join(js)


def page(w, h, total, body, js, extra_css=""):
    css = BASE_CSS.replace("W px", f"{w}px").replace("H px", f"{h}px") + extra_css
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={w}, height={h}" />
{FONTS}
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{w}" data-height="{h}">
<div class="grid" id="grid"></div>
{STRIPE}
{body}
</div>
<script>
{JS_HELPERS}
tl.fromTo('#grid',{{x:0,y:0}},{{x:-80,y:-80,duration:{total},ease:'none'}},0);
{js}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
