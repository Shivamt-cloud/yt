"""Two thumbnails: a (neighbors at the fence, two bills) and b (the house cake)."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
from common import page
from mathcheck import N
assert [round(N[x]) for x in ("dan28", "new28")] == [4385, 7066]
CSS = """#grid,.stripe{display:none}.full{position:absolute;inset:0}.t{position:absolute;font-family:Montserrat;font-weight:900;line-height:1;white-space:nowrap;letter-spacing:-.045em}
.sign{background:#0B6B45;border:8px solid #fff;border-radius:22px;padding:14px 32px 20px;color:#fff;letter-spacing:-.02em;box-shadow:0 12px 34px rgba(0,0,0,.5)}
.num{paint-order:stroke fill;-webkit-text-stroke:28px #060B1E;filter:drop-shadow(0 14px 24px rgba(0,0,0,.7))}
.tag{background:#E0162B;border:8px solid #fff;border-radius:18px;padding:14px 34px 22px;color:#fff;transform:rotate(-3deg);box-shadow:0 14px 34px rgba(0,0,0,.5);letter-spacing:-.03em}"""


def raw(n, h): (H / f"thumb-{n}/index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1">{h}</div>', "", CSS))


raw("a", '''<div class="full" style="background:url(assets/fence.jpg) center/cover;filter:saturate(1.15) contrast(1.05) brightness(1.06)"></div>
<div class="t sign" style="left:50%;transform:translateX(-50%);top:28px;font-size:84px">FLORIDA TAX</div>
<div class="t num" style="left:30px;top:768px;font-size:245px;color:#4BE79B">$4,385</div>
<div class="t num" style="left:1010px;top:768px;font-size:245px;color:#FFD21F">$7,066</div>
<div class="t tag" style="left:640px;top:612px;font-size:92px">SAME HOUSE!</div>''')
raw("b", '''<div class="full" style="background:url(assets/cake.jpg) center/cover;filter:saturate(1.2) contrast(1.05) brightness(1.08)"></div>
<div class="full" style="background:linear-gradient(90deg,rgba(0,70,190,.55),transparent 50%)"></div>
<div class="t sign" style="left:50px;top:60px;font-size:92px">FLORIDA</div>
<div class="t num" style="left:36px;top:250px;font-size:210px;color:#FFD21F;line-height:.95">TAX CUT</div>
<div class="t tag" style="left:50px;top:560px;font-size:128px;line-height:.98">WHO GETS<br>THE SLICE?</div>''')
