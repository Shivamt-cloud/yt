"""Scene engine for Shorts: vertical or banded pictures, slam text, captions, sound effects."""
import sys, pathlib, subprocess, re
from common import load, captions, page
TOOLS = pathlib.Path(__file__).resolve().parent
CSS = """#grid,.stripe{display:none}#root{background:#050C1C}.full{position:absolute;inset:0}.ab{position:absolute;left:0;width:1080px;text-align:center}
.f{font-family:Montserrat;font-weight:900;letter-spacing:-.035em;line-height:.98;white-space:nowrap;text-shadow:0 8px 34px rgba(0,0,0,.75)}
.l{font-family:Montserrat;font-weight:800;line-height:1.15;text-shadow:0 4px 18px rgba(0,0,0,.85)}
.y{color:#FFC857}.r{color:#FF6B73}.g{color:#5BE3A6}.red{display:inline-block;background:#D7263D;color:#fff;border-radius:20px;padding:18px 44px 22px;text-shadow:none}
.pic{position:absolute;inset:0;background-size:cover;background-position:center}.band{position:absolute;left:0;top:640px;width:1080px;height:608px;overflow:hidden;box-shadow:0 0 90px #000;border-top:6px solid #fff;border-bottom:6px solid #fff}
.o{paint-order:stroke fill;-webkit-text-stroke:22px #060B1E;filter:drop-shadow(0 12px 22px rgba(0,0,0,.7));text-shadow:none}
.sign{display:inline-block;background:#0B6B45;border:8px solid #fff;border-radius:26px;padding:16px 38px 20px;color:#fff;letter-spacing:-.01em;box-shadow:0 14px 40px rgba(0,0,0,.6);text-shadow:none}
.wb{background:#fff;border-top:14px solid #D7263D;color:#0A1F44;padding:28px 0 38px;letter-spacing:-.04em;text-shadow:none}
.cap{text-shadow:0 4px 16px #000,0 0 6px #000;color:#fff!important}"""


def make(H, name, plan, tail_note):
    """Build one 1080x1920 Short. plan(k, st, T, bg, tx, js, body) adds the scenes."""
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
