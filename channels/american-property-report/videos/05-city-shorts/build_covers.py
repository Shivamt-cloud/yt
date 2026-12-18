"""Eight Short covers in one composition: cover i is on screen from second i to i+1.
Then: cd covers && hyperframes snapshot --at 0.6,1.6,...,7.6 --no-end"""
from build_shorts import *
C = dict(lv=("LAS<br>VEGAS", 250, "$12K cheaper", COL["green"], "Payment? UP"), phx=("PHOENIX", 196, "$61K pricier", COL["hot"], "Payment? LOWER"),
         clt=("CHARLOTTE", 152, "Salary needed", COL["gold"], "$104,000?!"), den=("DENVER", 222, "Hail bill:", COL["ice"], "$346 a month"),
         aus=("AUSTIN<br><span style='font-size:.5em;color:#FFC857'>vs</span> DENVER", 190, "$26K cheaper", COL["green"], "Costs MORE a month"), chi=("CHICAGO", 198, "#1 of 35 cities", COL["gold"], "Prices UP 6%"),
         hou=("HOUSTON", 186, "House paid off?", COL["green"], "Still owe $683/mo"), okc=("OKLAHOMA<br>CITY", 158, "$202K home", COL["green"], "$42 of every $100"))
body, js = [], []
for i, (k, (n, fs, l1, c, tag)) in enumerate(C.items()):
    a, j = art.ART[k]("c" + k, i, i + 1); js.append(j); two = "<br>" in n; y = 190 + fs * (2 if two else 1) * .98
    body.append(f'<div class="clip" id="cv{k}" data-start="{i}" data-duration="1"><svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g transform="translate(-810,50) scale(1.5)">{a}</g></svg><div class="full" style="background:linear-gradient(rgba(6,12,42,.8),rgba(6,12,42,.35) 55%,rgba(6,12,42,0) 70%,rgba(7,22,52,0) 76%,#071634 92%)"></div>'
                f'{'' if k in ('lv', 'hou') else svg(hut(250, 1400, .9)) if k == 'okc' else svg(hut(540, 1400, 1.3))}<div class="c big sh" style="top:190px;font-size:{fs}px;line-height:.98;white-space:nowrap">{n}</div><div class="c big" style="top:{y + 10:.0f}px"><span style="font-size:70px;color:#FFE08A;letter-spacing:.14em" class="sh">{D[k]["full"].upper() if k != "aus" else "TEXAS vs COLORADO"}</span></div>'
                f'<div class="c big sh" style="top:{y + 110:.0f}px;font-size:118px;color:{c};white-space:nowrap">{l1}</div><div class="c" style="top:{y + 260:.0f}px"><span class="tag" style="font-size:{min(100, 1200 // len(tag))}px;padding:20px 36px 24px;border-radius:26px;transform:rotate(-2deg);box-shadow:0 18px 46px rgba(0,0,0,.5);text-transform:none">{tag}</span></div></div>')
(HERE / "covers/index.html").write_text(page(1080, 1920, 8, "\n".join(body), "\n".join(js), CSS)); print("covers ok")
