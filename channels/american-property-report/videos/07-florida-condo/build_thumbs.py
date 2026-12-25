"""Two thumbnails for the long video: a (the couple and the bill) and b (price versus house)."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"))
from common import page
CSS = """#grid,.stripe{display:none}.full{position:absolute;inset:0}.t{position:absolute;font-family:Montserrat;font-weight:900;line-height:1;white-space:nowrap;letter-spacing:-.045em}
.sign{background:#0B6B45;border:7px solid #fff;border-radius:22px;padding:14px 30px 18px;color:#fff;letter-spacing:-.02em;box-shadow:0 12px 34px rgba(0,0,0,.6)}
.num{color:#FFD21F;paint-order:stroke fill;-webkit-text-stroke:26px #060B1E;filter:drop-shadow(0 14px 24px rgba(0,0,0,.8))}
.tag{background:#E0162B;border:8px solid #fff;border-radius:18px;padding:16px 34px 22px;color:#fff;transform:rotate(-3deg);transform-origin:left;box-shadow:0 14px 34px rgba(0,0,0,.6);letter-spacing:-.03em}"""


def make(n, img, sign, num, size, top, tag, ts):
    h = f'''<div class="full" style="background:url(assets/{img}.jpg) center/cover;filter:saturate(1.2) contrast(1.06) brightness(1.18)"></div>
<div class="t sign" style="left:60px;top:70px;font-size:80px">{sign}</div><div class="t num" style="left:40px;top:{top}px;font-size:{size}px">{num}</div><div class="t tag" style="left:60px;top:705px;font-size:{ts}px">{tag}</div>'''
    (H / f"thumb-{n}/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{h}</div>', "", CSS))


make("a", "couple", "FLORIDA CONDO", "$134,000", 208, 370, "EACH OWNER!", 104)
make("b", "facade", "$295K FLORIDA CONDO", "NOT CHEAP", 180, 380, "WHY?!", 150)
