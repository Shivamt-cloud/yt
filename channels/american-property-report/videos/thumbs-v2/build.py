"""Cinematic thumbnails (1920x1080) for long videos: one AI-made picture (ElevenLabs) + a few big words.
python3 thumbs-v2/build.py  -> thumbs-v2/<name>/index.html ; then snapshot at 0.5 s.
Keep the bottom right corner clear: YouTube puts the video length there."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools")]
from common import page
CSS = """.ab{position:absolute}.f{font-family:Montserrat;font-weight:900;line-height:1;white-space:nowrap}#grid{display:none}
.o{paint-order:stroke fill;filter:drop-shadow(0 14px 22px rgba(0,0,0,.8))}
.bg{inset:0;background:url(assets/bg.png) center/cover;filter:saturate(1.2) contrast(1.08)}
.sign{display:inline-block;background:#0B6B45;border:8px solid #fff;border-radius:26px;box-shadow:0 0 0 8px #0B6B45,0 18px 40px rgba(0,0,0,.7);padding:14px 38px 16px;color:#fff;text-align:center}
.sign i{font-style:normal;display:block;color:#FFE08A;font-size:38px;letter-spacing:.2em;padding-top:6px}
.stamp{display:inline-block;background:#E01630;border:12px solid #fff;border-radius:24px;padding:16px 44px 20px;color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.75)}"""
def side(x, city, st, num, col):
    return f'''<div class="ab f" style="left:{x}px;width:960px;top:52px;text-align:center"><span class="sign" style="font-size:88px">{city}<i>{st}</i></span></div>
<div class="ab f o" style="left:{x}px;width:960px;top:262px;text-align:center;font-size:226px;letter-spacing:-.05em;color:{col};-webkit-text-stroke:24px #060B1E">{num}</div>'''
T = dict(
 cities='<div class="ab" style="inset:0;background:linear-gradient(rgba(2,8,24,.35),rgba(2,8,24,.15) 46%,rgba(2,8,24,0) 62%,rgba(2,8,24,.35))"></div>'
   + side(0, "LAS VEGAS", "NEVADA", "$409K", "#FFD21F") + side(960, "CHICAGO", "ILLINOIS", "$337K", "#6FE6FF")
   + '<div class="ab f" style="left:0;width:1920px;top:800px;text-align:center"><span class="stamp" style="font-size:150px;transform:rotate(-4deg)">SAME PAYMENT?!</span></div>',
 frozen='<div class="ab" style="inset:0;background:linear-gradient(90deg,rgba(2,8,24,.8),rgba(2,8,24,.45) 36%,rgba(2,8,24,0) 52%)"></div>'
   '<div class="ab f o" style="left:80px;top:150px;font-size:112px;color:#fff;-webkit-text-stroke:18px #060B1E">U.S. HOUSING</div>'
   '<div class="ab f o" style="left:70px;top:290px;font-size:252px;letter-spacing:-.05em;color:#FFD21F;-webkit-text-stroke:28px #060B1E">FROZEN</div>'
   '<div class="ab f" style="left:70px;top:650px"><span class="stamp" style="font-size:104px;transform:rotate(-4deg)">WHO WINS IN 2027?</span></div>')
for k, b in T.items():
    (H / k / "index.html").write_text(page(1920, 1080, 1, f'<div class="clip" id="cv" data-start="0" data-duration="1"><div class="ab bg"></div>{b}</div>', "", CSS).replace('<div class="grid" id="grid"></div>', '<div id="grid"></div>'))
