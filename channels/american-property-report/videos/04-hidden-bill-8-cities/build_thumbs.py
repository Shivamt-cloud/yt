"""Two long-video thumbnails for an A/B test. Run build_long.py first, then snapshot thumb-a and thumb-b at 0.5 s."""
import pathlib
import build_long as B, art
from common import page
HERE = pathlib.Path(__file__).resolve().parent
d = B.D
def sign(k, x, y, w, n, s): return f'<div class="sign" style="left:{x}px;top:{y}px;width:{w}px;padding:10px 10px 18px"><div class="n" style="font-size:{n}px">{d[k]["city"]}</div><div class="s" style="font-size:{s}px">{d[k]["full"]}</div></div>'
def half(x, a): return f'<div class="ab" style="left:{x}px;top:0;width:960px;height:1080px;overflow:hidden"><svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:-400px;top:0">{a}</svg></div>'
k_ = lambda v: f"${round(v / 1000)}K"
A = half(0, art.ART["lv"]("a", 0, 1)[0]) + half(960, art.ART["chi"]("b", 0, 1)[0]) + '<div class="ab" style="left:950px;top:0;width:20px;height:1080px;background:#fff"></div>'
A += sign("lv", 40, 44, 870, 138, 66) + sign("chi", 1010, 44, 870, 150, 66)
for x, v, c in ((0, k_(d["lv"]["v"]), "#fff"), (960, k_(d["chi"]["v"]), "#3DDC97")): A += f'<div class="ab money sh" style="left:{x}px;width:960px;top:430px;text-align:center;font-size:236px;line-height:1.1;color:{c}">{v}</div>'
A += '<div class="ab" style="left:0;right:0;top:770px;text-align:center"><span class="h" style="display:inline-block;background:#D7263D;border:12px solid #fff;border-radius:34px;padding:22px 60px 30px;font-size:168px;transform:rotate(-2deg);box-shadow:0 24px 60px rgba(0,0,0,.6)">SAME PAYMENT?!</span></div>'
o = d["okc"]
C = B.svg(art.ART["okc"]("c", 0, 1)[0]) + '<div class="full" style="background:linear-gradient(90deg,rgba(6,12,30,.55),rgba(6,12,30,0) 45%,rgba(6,12,30,.55))"></div>'
C += sign("okc", 40, 44, 1040, 128, 60)
C += f'<div class="ab money sh" style="left:50px;top:350px;font-size:240px;line-height:1.1;color:#fff">{k_(o["v"])}</div><div class="ab h sh" style="left:60px;top:650px;font-size:110px">cheap home?</div>'
C += f'<div class="ab" style="left:1130px;top:120px;width:740px;text-align:center;background:#fff;border-radius:44px;padding:30px 0 44px;box-shadow:0 26px 70px rgba(0,0,0,.6);transform:rotate(2deg)"><div class="h" style="color:#0A1F44;font-size:92px">HIDDEN BILL</div><div class="h" style="color:#D7263D;font-size:290px;line-height:.95">{o["pct"]}%</div><div class="h" style="color:#0A1F44;font-size:62px">of the payment</div></div>'
C += '<div class="ab" style="left:1130px;top:830px"><span class="tag" style="white-space:nowrap;font-size:70px;padding:18px 40px;border-radius:24px;background:#FFC857;color:#0A1F44">8 cities ranked</span></div>'
for n, b in (("thumb-a", A), ("thumb-b", C)): (HERE / n / "index.html").write_text(page(1920, 1080, 1, f'<div class="clip" data-start="0" data-duration="1">{b}</div>', "", B.CSS + ".stripe,.grid{display:none}"))
