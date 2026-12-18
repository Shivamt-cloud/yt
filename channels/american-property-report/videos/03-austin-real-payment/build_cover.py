"""Cover for the Austin Short: the skyline and house from the video plus a big headline.
Run after build_short.py, then: hyperframes snapshot --at 33 --no-end (in thumb-short/)."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
h = "\n".join(l for l in (HERE / "short/index.html").read_text().splitlines() if not l.startswith("<audio"))
css = """<style>.clip:not(#city):not(#hs2){display:none!important}#k_cut{opacity:1!important}
.k{position:absolute;left:30px;right:30px;text-align:center;font-family:Montserrat;font-weight:900;line-height:1;letter-spacing:-.02em;text-shadow:0 8px 30px rgba(5,10,35,.8)}</style></head>"""
txt = """<div class="k" style="top:200px;font-size:200px;color:#fff">AUSTIN</div>
<div class="k" style="top:410px;font-size:112px;color:#3DDC97">$41K cheaper</div>
<div class="k" style="top:565px"><span style="display:inline-block;background:#D7263D;color:#fff;border-radius:26px;padding:22px 40px 26px;font-size:104px;transform:rotate(-2deg);text-shadow:none;box-shadow:0 18px 46px rgba(0,0,0,.45)">Payment? UP ▲</span></div>"""
i = h.index('<div class="brand sh"')
(HERE / "thumb-short/index.html").write_text((h[:i] + txt + h[i:]).replace("</head>", css, 1))
