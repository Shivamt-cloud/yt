"""Cinematic Short covers: one AI-made picture (ElevenLabs) + three big words.
python3 covers-v2/build.py  -> covers-v2/<city>/index.html ; then snapshot at 0.5 s."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools")]
from common import page
#       city, state, number, size, line under it, stamp, stamp top
C = dict(hou=("HOUSTON", "TEXAS", "$683", 370, "A MONTH", "PAID OFF?!", 1400), okc=("OKLAHOMA CITY", "OKLAHOMA", "$42", 390, "OF EVERY $100", "GONE!", 1560),
         lv=("LAS VEGAS", "NEVADA", "$12K", 370, "CHEAPER", "YOU PAY MORE", 1440), chi=("CHICAGO", "ILLINOIS", "+6%", 390, "HOME PRICES", "#1 OF 35 CITIES", 1500),
         den=("DENVER", "COLORADO", "$346", 370, "A MONTH", "HOME INSURANCE", 1460), phx=("PHOENIX", "ARIZONA", "$61K", 370, "PRICIER HOME", "SMALLER PAYMENT", 1500),
         clt=("CHARLOTTE", "NORTH CAROLINA", "$104K", 310, "SALARY NEEDED", "CAN YOU BUY?", 1520), aus=("AUSTIN vs DENVER", "TEXAS vs COLORADO", "$26K", 370, "CHEAPER", "COSTS MORE?!", 1500))
C["okc-vs"] = ("OKLAHOMA CITY vs LAS VEGAS", "OKLAHOMA vs NEVADA", "HALF", 340, "THE PRICE", "+$482 HIDDEN BILL", 1480)
C["lv-vs"] = ("LAS VEGAS vs AUSTIN", "NEVADA vs TEXAS", "$0", 390, "INCOME TAX", "4X PROPERTY TAX", 1480)
DOWN = dict(clt=345, chi=190)      # move the picture down so the house clears the words (the sky above is mirrored)
fit = lambda txt, top, wide: min(top, round(wide / (len(txt) * .76)))
CSS = """.ab{position:absolute}.f{font-family:Montserrat;font-weight:900;line-height:1;text-align:center;left:0;right:0;white-space:nowrap}
#grid{display:none}"""
for k, (n, st, num, fs, sub, stamp, sy) in C.items():
    b = f'''<div class="clip" id="cv" data-start="0" data-duration="1">
{"".join(f'<img class="ab" src="assets/bg.png" style="left:0;top:{y}px;width:1080px;height:1920px;object-fit:cover;transform:scaleY({f});filter:saturate(1.2) contrast(1.08)">' for y, f in ((DOWN.get(k, 0) - 1919, -1), (DOWN.get(k, 0), 1)))}
<div class="ab" style="inset:0;background:linear-gradient(rgba(2,8,24,.82),rgba(2,8,24,.5) 34%,rgba(2,8,24,0) 48%,rgba(2,8,24,0) 78%,rgba(2,8,24,.6))"></div>
<div class="ab f" style="top:130px"><span style="display:inline-block;background:#0B6B45;border:9px solid #fff;border-radius:30px;box-shadow:0 0 0 9px #0B6B45,0 20px 50px rgba(0,0,0,.7);padding:18px 44px 20px;color:#fff;font-size:{fit(n, 104, 830)}px">{n}<span style="display:block;font-size:50px;letter-spacing:.2em;color:#FFE08A;padding-top:8px;font-size:{50 if len(st) < 12 else 40}px">{st}</span></span></div>
<div class="ab f" style="top:395px;font-size:{fs}px;letter-spacing:-.045em;color:#FFD21F;-webkit-text-stroke:26px #060B1E;paint-order:stroke fill;filter:drop-shadow(0 16px 26px rgba(0,0,0,.75))">{num}</div>
<div class="ab f" style="top:745px;font-size:{fit(sub, 128, 960)}px;color:#fff;-webkit-text-stroke:18px #060B1E;paint-order:stroke fill;filter:drop-shadow(0 10px 18px rgba(0,0,0,.7))">{sub}</div>
<div class="ab f" style="top:{sy}px"><span style="display:inline-block;transform:rotate(-7deg);background:#E01630;border:12px solid #fff;border-radius:26px;padding:20px 46px;font-size:{fit(stamp, 132, 860)}px;color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.75)">{stamp}</span></div></div>'''
    (H / k / "index.html").write_text(page(1080, 1920, 1, b, "", CSS).replace('<div class="grid" id="grid"></div>', '<div id="grid"></div>'))
