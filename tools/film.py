"""Scene engine for long videos: full-screen pictures with camera moves, timed overlays, captions, parts."""
import json, re, shutil
from common import load, captions, page

CSS = """#grid,.stripe{display:none}#root{background:#050C1C}.full{position:absolute;inset:0}.ab{position:absolute}
.pic{position:absolute;inset:-2%;background-size:cover;background-position:center}
.big{font-family:Montserrat;font-weight:900;letter-spacing:-.035em;line-height:.95;white-space:nowrap;text-shadow:0 8px 34px rgba(0,0,0,.65)}
.lab{font-family:Montserrat;font-weight:800;font-size:46px;line-height:1.15;text-shadow:0 4px 18px rgba(0,0,0,.8)}
.y{color:#FFC857}.r{color:#FF6B73}.g{color:#5BE3A6}
.bar3{position:absolute;left:0;bottom:190px;background:#fff;color:#0A1F44;font-family:Montserrat;font-weight:900;font-size:78px;letter-spacing:-.02em;padding:20px 54px 22px 96px;border-right:16px solid #D7263D;box-shadow:0 14px 50px rgba(0,0,0,.45);white-space:nowrap}
.panel{position:absolute;background:rgba(6,15,36,.88);border-radius:26px;padding:40px 52px;box-shadow:0 20px 70px rgba(0,0,0,.5)}
.row{display:flex;justify-content:space-between;align-items:center;font-family:Montserrat;font-weight:800;font-size:46px;padding:17px 0;border-bottom:2px solid rgba(255,255,255,.14)}
.row:last-child{border:0}.row b{font-size:60px;font-weight:900}
.src{position:absolute;right:48px;bottom:26px;font-size:23px;color:rgba(255,255,255,.72);text-shadow:0 2px 6px #000}
.cap{text-shadow:0 3px 14px #000,0 0 5px #000;color:rgba(255,255,255,.92)!important}
.paper{position:absolute;background:#FBFAF5;color:#15233F;border-radius:6px;padding:52px 62px;box-shadow:0 30px 90px rgba(0,0,0,.6);font-family:Inter}
.paper .row{border-color:#D9DCE2;font-size:38px;font-family:Inter;font-weight:600}.paper .row b{font-size:46px;font-family:Montserrat}
.cal{position:absolute;width:420px;height:440px;background:#fff;border-radius:30px;overflow:hidden;text-align:center;color:#0A1F44;font-family:Montserrat;font-weight:900;box-shadow:0 26px 80px rgba(0,0,0,.55)}
.cal i{display:block;background:#D7263D;color:#fff;font-style:normal;font-size:66px;padding:20px 0}.cal b{display:block;font-size:250px;line-height:1.12;letter-spacing:-.05em}"""
SH = {"L": "linear-gradient(90deg,rgba(4,11,28,.86),rgba(4,11,28,.5) 44%,rgba(4,11,28,0) 72%)",
      "R": "linear-gradient(270deg,rgba(4,11,28,.86),rgba(4,11,28,.5) 44%,rgba(4,11,28,0) 72%)",
      "D": "rgba(4,11,28,.66)", "N": "linear-gradient(rgba(4,11,28,0) 60%,rgba(4,11,28,.5))"}


class Part:
    def __init__(s, film, i): s.film, s.i, s.a, s.b, s.body, s.js, s.n = film, i, film.edges[i], film.edges[i + 1], [], [], 0
    def t(s, x): return round(x - s.a, 3)
    def new(s): s.n += 1; return f"e{s.n}"

    def shot(s, a, b, img, shade="N", zoom=(1.0, 1.09), x=(0, 0), inner="", snd=True):
        """A full-screen picture with a slow camera move. Fades in over the previous one."""
        i = s.new(); a0, b0 = s.t(a), min(s.t(b) + .4, s.b - s.a)
        s.body.append(f'<div class="clip" id="{i}" data-start="{max(a0,0)}" data-duration="{b0-max(a0,0):.3f}"><div class="pic" id="{i}p" style="background-image:url(assets/img/{img}.jpg)"></div>{inner}<div class="full" style="background:{SH[shade]}"></div><div class="full" style="background:linear-gradient(rgba(4,11,28,0) 76%,rgba(4,11,28,.72))"></div></div>')
        s.js.append(f"tl.fromTo('#{i}p',{{scale:{zoom[0]},x:{x[0]}}},{{scale:{zoom[1]},x:{x[1]},duration:{b0-max(a0,0):.2f},ease:'none'}},{max(a0,0)});")
        if a0 > .2:
            s.js.append(f"tl.fromTo('#{i}',{{opacity:0}},{{opacity:1,duration:.35}},{a0});")
            if snd: s.film.fx.append(("whoosh", a - .1))
        return i

    def add(s, a, b, html, how="up", snd=None):
        """An overlay that lives from a to b."""
        i = s.new(); a0, b0 = max(0, s.t(a)), min(s.t(b), s.b - s.a)
        s.body.append(f'<div class="clip" id="{i}c" data-start="{a0}" data-duration="{b0-a0:.3f}"><div id="{i}" class="full">{html}</div></div>')
        fr = {"up": "{opacity:0,y:46}", "left": "{opacity:0,x:-160}", "slam": "{opacity:0,scale:1.35}", "none": "{opacity:1}"}[how]
        s.js.append(f"tl.fromTo('#{i}',{fr},{{opacity:1,x:0,y:0,scale:1,duration:{.28 if how=='slam' else .45},ease:'{'power4.in' if how=='slam' else 'power3.out'}'}},{a0});")
        if b0 < s.b - s.a - .1: s.js.append(f"tl.to('#{i}',{{opacity:0,duration:.25}},{b0-.27:.3f});")
        if snd: s.film.fx.append((snd, a + (.24 if how == "slam" else 0)))
        return i

    def show(s, sel, a, snd="tick"):
        s.js.append(f"tl.fromTo('{sel}',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.4,ease:'power3.out'}},{s.t(a)});")
        if snd: s.film.fx.append((snd, a))
    def count(s, sel, u, v, a, dur=.9): s.js.append(f"count('{sel}',{u},{v},{s.t(a)},{dur});")



    def rows(p, a, b, style, items, head="", cls="panel"):
        """A panel of label/value lines. items: (label, value, time)"""
        ids = [p.new() for _ in items]
        p.add(a, b, f'<div class="{cls}" style="{style}">{head}' + "".join(f'<div class="row" id="{i}"><span>{l}</span><b>{v}</b></div>' for i, (l, v, _) in zip(ids, items)) + "</div>", "up")
        for i, (_, _, w) in zip(ids, items): p.show("#" + i, w)
        return ids

    def lines(p, b, items, x=96, y=470, step=110, size=56, start=None):
        """Lines of text that appear one by one. items: (text, time)"""
        ids = [p.new() for _ in items]
        p.add(start if start is not None else items[0][1], b, "".join(f'<div class="ab lab" id="{i}" style="left:{x}px;top:{y+n*step}px;font-size:{size}px">{t}</div>' for n, (i, (t, _)) in enumerate(zip(ids, items))), "none")
        for i, (_, w) in zip(ids, items): p.show("#" + i, w)


class Film:
    """Long video split into parts that render side by side. Usage: see videos/07-florida-condo/build_long.py"""
    def __init__(f, home, breaks):
        f.H, f.R, f.fx = home, home / "long", []
        f.sc, f.T = load(f.R / "assets/vo/timings.json"); f.S = {s["id"]: s for s in f.sc}; f.order = [s["id"] for s in f.sc]
        f.edges = [0] + [round((f.st(b) - .12) * 30) / 30 for b in breaks] + [round(f.T * 30) / 30]
        f.parts = [Part(f, i) for i in range(len(breaks) + 1)]
    def st(f, i): return f.S[i]["start"]
    def end(f, i): return f.T if i == f.order[-1] else f.st(f.order[f.order.index(i) + 1])
    def k(f, i, w, n=1):
        """Start of the nth word that is exactly w (punctuation ignored)."""
        c = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
        hits = [x["abs"] for x in f.S[i]["words"] if c(x["w"]) == c(w)]
        assert len(hits) >= n, f"word {w!r} #{n} not in {i}"
        return hits[n - 1]

    def write(f, css=""):
        for p in f.parts:
            loc = json.loads(json.dumps([s for s in f.sc if p.a <= s["start"] < p.b]))
            for s in loc:
                s["start"] = p.t(s["start"])
                for w in s["words"]: w["abs"] = max(0, p.t(w["abs"])); w["absend"] = p.t(w["absend"])
            h, j = captions(loc, 7, 948, 50, 44)
            tail = '<div class="brand" style="right:48px;top:36px;font-size:24px;color:#fff;text-shadow:0 2px 8px #000">The American <b style="color:#FF8A96">Property</b> Report</div>'
            html = "\n".join(p.body) + h + tail; ids = re.findall(r'\bid="([^"]+)"', html); assert len(ids) == len(set(ids)), "duplicate id"
            D = f.H / f"part{p.i}"; D.mkdir(exist_ok=True)
            for n in ("hyperframes.json", "package.json", "meta.json"): shutil.copy(f.R / n, D / n)
            shutil.copytree(f.R / "assets/img", D / "assets/img", dirs_exist_ok=True)
            (D / "index.html").write_text(page(1920, 1080, round(p.b - p.a, 3), html, "\n".join(p.js) + "\n" + j, CSS + css))
        json.dump({"T": f.T, "vo": [[s["file"], s["start"]] for s in f.sc], "fx": [[n, round(max(0, w), 2)] for n, w in f.fx]}, open(f.R / "audio.json", "w"))
        print("ok", f.T, f.edges, len(f.fx)); print({i: round(f.st(i), 1) for i in f.order})


at = lambda x, y, size, txt, cls="big", w="": f'<div class="ab {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;{w}">{txt}</div>'
bar = lambda txt: f'<div class="bar3">{txt}</div>'
src = lambda txt: f'<div class="src">{txt}</div>'
