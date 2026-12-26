"""Facebook cover, 1640x720. Phones crop the sides and computers crop top and bottom, so all text sits in the middle."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"))
from common import page
CSS = """#grid,.stripe,.grid{display:none}.t{position:absolute;left:0;width:1640px;text-align:center;font-family:Montserrat;font-weight:900;color:#fff;white-space:nowrap;letter-spacing:-.03em;line-height:1}
.o{paint-order:stroke fill;-webkit-text-stroke:20px #060B1E;filter:drop-shadow(0 10px 20px rgba(0,0,0,.7))}"""
b = '''<div class="clip" data-start="0" data-duration="1"><div style="position:absolute;inset:0;background:url(assets/bg.jpg) center/cover"></div><div style="position:absolute;inset:0;background:rgba(4,11,28,.38)"></div>
<div class="t o" style="top:130px;font-size:122px">THE LISTING PRICE</div><div class="t o" style="top:262px;font-size:150px;color:#FFC857">IS A TRAP.</div>
<div class="t" style="top:448px;font-size:54px;letter-spacing:-.01em"><span style="display:inline-block;background:#fff;color:#0A1F44;border-top:10px solid #D7263D;padding:20px 40px 24px;border-radius:0 0 14px 14px">What U.S. homes really cost a month</span></div></div>'''
(H / "index.html").write_text(page(1640, 720, 1, b, "", CSS))
