"""Make the cover: the finished forest from the video (daylight, all ten friends, fox on the stump) plus the title.
Run after build.py. Writes cover/index.html, then: hyperframes snapshot --at 101.9 --no-end"""
import pathlib, shutil
HERE = pathlib.Path(__file__).resolve().parent
C = HERE / "cover"; C.mkdir(exist_ok=True)
for f in ("hyperframes.json", "meta.json", "package.json"):
    shutil.copy(HERE / "song" / f, C / f)
h = "\n".join(l for l in (HERE / "song/index.html").read_text().splitlines() if not l.startswith("<audio"))
cols = ["#FF4D5E", "#FF8A3D", "#FFC93C", "#3DCB7A", "#3D8BFF", "#A66CFF"]
word = lambda w, o: "".join(f'<span style="color:{cols[(i + o) % 6]}">{c}</span>' for i, c in enumerate(w))
css = """<style>.clip:not(#scene){display:none!important}#gold,#warm{opacity:0!important}#Lsun svg{transform:none!important}
#fox{transform:translate(390px,610px) scale(1.5)!important;z-index:70!important}#world,#Lfar,#Lmid{transform:none!important}
#scene [id^=al],#scene [id^=bf]{display:none}
#ct{position:absolute;left:0;right:0;top:120px;text-align:center;font-size:205px;line-height:.98;z-index:99;
text-shadow:0 10px 0 #fff,6px 0 0 #fff,-6px 0 0 #fff,0 -6px 0 #fff,0 22px 26px rgba(0,0,0,.25)}
#cb{position:absolute;left:150px;width:780px;top:1085px;background:#FF5C8A;color:#fff;border-radius:60px;font-size:62px;line-height:1;padding:24px 0 28px;text-align:center;z-index:99;box-shadow:0 10px 0 #C73A66}</style></head>"""
h = h.replace("</head>", css, 1).replace('<div class="clip" id="lab_bear"', f'<div id="ct">{word("Forest", 0)}<br>{word("Friends!", 3)}</div><div id="cb">Song + Fun Facts!</div>\n<div class="clip" id="lab_bear"', 1)
(C / "index.html").write_text(h)
