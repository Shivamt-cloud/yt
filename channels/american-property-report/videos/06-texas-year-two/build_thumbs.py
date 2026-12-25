"""Two thumbnail options for the long video: the couple (b) and the trap (c)."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
TOOLS = next(p for p in H.parents if (p / "tools").is_dir()) / "tools"; sys.path.insert(0, str(TOOLS))
from common import page
CSS = """#grid,.stripe{display:none}.full{position:absolute;inset:0}.t{position:absolute;font-family:Montserrat;font-weight:900;line-height:1;white-space:nowrap;letter-spacing:-.045em}
.sign{background:#0B6B45;border:7px solid #fff;border-radius:22px;padding:14px 30px 18px;color:#fff;letter-spacing:-.02em;box-shadow:0 12px 34px rgba(0,0,0,.6)}
.num{color:#FFD21F;paint-order:stroke fill;-webkit-text-stroke:26px #060B1E;filter:drop-shadow(0 14px 24px rgba(0,0,0,.8))}
.tag{background:#E0162B;border:8px solid #fff;border-radius:18px;padding:16px 34px 22px;color:#fff;transform:rotate(-3deg);transform-origin:left;box-shadow:0 14px 34px rgba(0,0,0,.6);letter-spacing:-.03em}"""
def make(n, img, tag, size):
    h = f'''<div class="full" style="background:url(assets/{img}.jpg) center/cover;filter:saturate(1.15) contrast(1.05) brightness(1.12)"></div>
<div class="t sign" style="left:60px;top:70px;font-size:76px">NEW TEXAS HOME</div>
<div class="t num" style="left:44px;top:330px;font-size:285px">+$889</div>
<div class="t tag" style="left:60px;top:705px;font-size:{size}px">{tag}</div>'''
    (H / f"thumb-{n}/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{h}</div>', "", CSS))
make("b", "couple", "A MONTH?!", 126)
make("c", "trap", "YEAR-2 TRAP", 104)
