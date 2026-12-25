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


def raw(n, h):
    (H / f"thumb-{n}/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{h}</div>', "", CSS))


# c: the condo is the bait on a mousetrap
raw("c", '''<div class="full" style="background:url(assets/trap.jpg) center/cover;filter:saturate(1.15) contrast(1.05)"></div>
<div class="full" style="background:linear-gradient(90deg,rgba(0,60,170,.45),transparent 48%)"></div>
<div class="t" style="left:60px;top:70px;font-size:142px;color:#fff;paint-order:stroke fill;-webkit-text-stroke:22px #060B1E">FLORIDA</div>
<div class="t num" style="left:48px;top:235px;font-size:216px">CHEAP?</div>
<div class="t tag" style="left:60px;top:540px;font-size:150px">OR BAIT?</div>''')
# d: the bait on the left, the owners' faces on the right
raw("d", '''<div class="full" style="background:url(assets/trap.jpg);background-size:1920px;background-position:-660px 0;filter:saturate(1.15)"></div>
<div class="full" style="clip-path:polygon(53% 0,100% 0,100% 100%,45% 100%);background:#fff"></div>
<div class="full" style="clip-path:polygon(54% 0,100% 0,100% 100%,46% 100%);background:url(assets/couple.jpg);background-size:2208px;background-position:-200px -70px;filter:brightness(1.55) saturate(1.2) contrast(1.05)"></div>
<div class="t sign" style="left:50px;top:50px;font-size:78px">FLORIDA CONDO</div>
<div class="t num" style="left:36px;top:800px;font-size:250px">$134,000</div>
<div class="t tag" style="left:1290px;top:850px;font-size:120px">BILL?!</div>''')
