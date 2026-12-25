"""Las Vegas vs Chicago: a savings bar that the hidden bill eats. Pictures come from the 8-city long video's thumbnail."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"))
from shorts import make
import mathcheck  # stops the build if a number is wrong


def plan(k, st, T, bg, tx, js, body):
    def stack(s, e, dim=0):
        i = f"st{len(body)}"
        body.append(f'''<div class="clip" id="{i}" data-start="{s:.2f}" data-duration="{e-s:.2f}"><div style="position:absolute;left:0;top:0;width:1080px;height:960px;overflow:hidden"><div class="pic" id="{i}a" style="background-image:url(assets/lv.jpg)"></div></div>
<div style="position:absolute;left:0;top:960px;width:1080px;height:960px;overflow:hidden;border-top:8px solid #fff"><div class="pic" id="{i}b" style="background-image:url(assets/chi.jpg)"></div></div>
<div class="full" style="background:linear-gradient(rgba(4,11,28,.5),rgba(4,11,28,.1) 22%,rgba(4,11,28,.1) 68%,rgba(4,11,28,.8) 82%,rgba(4,11,28,.9))"></div><div class="full" style="background:rgba(4,11,28,{dim})"></div></div>''')
        for h, z in (("a", (1.0, 1.1)), ("b", (1.1, 1.0))): js.append(f"tl.fromTo('#{i}{h}',{{scale:{z[0]}}},{{scale:{z[1]},duration:{e-s:.2f},ease:'none'}},{s:.2f});")

    # 1. the guess (this frame is also the cover)
    stack(0, st("a2"))
    tx(0, st("a2"), 215, 76, '<span class="sign">LAS VEGAS, NV</span>'); tx(0, st("a2"), 385, 250, "$409K", "f o y")
    tx(0, st("a2"), 1130, 76, '<span class="sign">CHICAGO, IL</span>'); tx(0, st("a2"), 1262, 200, "$337K", "f o")
    g = k("a1", "guess"); tx(0, g, 865, 108, '<div class="wb">SAME BILL?!</div>'); tx(g, st("a2"), 865, 108, '<div class="wb">GUESS WHO PAYS LESS</div>'.replace("GUESS WHO PAYS LESS", '<span style="font-size:86px">WHO PAYS LESS?</span>'), "f", "tick", "pop")

    # 2 and 3. the savings bar fills, then the hidden bill eats it
    a, b, W = st("a2"), st("a4"), 960
    bg(a, b, "split", (1.0, 1.08), .3, "split")
    w1, w2 = k("a2", "three"), k("a3", "three")
    tx(a + .1, k("a3", "now"), 240, 58, "CHICAGO SAVES ON THE LOAN", "l", "tick", "pop"); tx(w1, k("a3", "now"), 320, 190, '<span class="g">$393</span>', "f", "ding")
    tx(k("a3", "now"), b, 240, 54, "BUT PAYS MORE TAX + INSURANCE", "l", "tick", "pop"); tx(w2, b, 320, 190, '<span class="r">$359</span>')
    end = 34 / 393 * W
    body.append(f'''<div class="clip" id="bar" data-start="{w1:.2f}" data-duration="{b-w1:.2f}"><div style="position:absolute;left:60px;top:1300px;width:{W}px;height:110px;border-radius:24px;background:#D7263D;overflow:hidden;border:6px solid #fff;box-sizing:border-box" id="barbox"><div id="fill" style="position:absolute;left:0;top:0;height:110px;width:{W}px;background:#5BE3A6"></div></div></div>''')
    js.append(f"tl.fromTo('#barbox',{{scaleX:0,transformOrigin:'0 50%'}},{{scaleX:1,duration:.6,ease:'power3.out'}},{w1:.2f});tl.to('#fill',{{width:{end:.0f},duration:1.5,ease:'power2.inOut'}},{w2:.2f});")
    x = k("a3", "there"); tx(x, b, 535, 74, '<span class="y">ONLY $34 LEFT</span>', "f", "ding")

    # 4. the score
    stack(b, st("a5"))
    tx(b, st("a5"), 215, 76, '<span class="sign">LAS VEGAS, NV</span>', "f", "tick", "pop"); tx(k("a4", "twentyfive"), st("a5"), 385, 250, "$2,507", "f o y")
    tx(k("a4", "chicago"), st("a5"), 1130, 76, '<span class="sign">CHICAGO, IL</span>', "f", "tick", "pop"); tx(k("a4", "twentyfour"), st("a5"), 1262, 205, "$2,473", "f o")
    tx(k("a4", "just"), st("a5"), 865, 108, '<div class="wb">$34 APART</div>')

    # 5. the twist: after the loan
    p = k("a5", "so"); stack(st("a5"), T)
    tx(st("a5") + .1, p, 865, 108, '<div class="wb">LOAN PAID OFF</div>', "f", "tick", "pop")
    tx(k("a5", "las"), T, 215, 76, '<span class="sign">STILL PAYS</span>', "f", "tick", "pop"); tx(k("a5", "two"), T, 385, 250, '$294', "f o g")
    tx(k("a5", "chicago"), T, 1130, 76, '<span class="sign">STILL PAYS</span>', "f", "tick", "pop"); tx(k("a5", "six"), T, 1262, 205, "$653", "f o r")
    tx(p, T, 865, 108, '<div class="wb">PICK ONE!</div>', "f", "ding", "pop")


make(H, "short", plan, "Typical home: Zillow, Nov 2026. 20% down, 30 years at 7.15% (Freddie Mac, Dec 17, 2026). Average tax and insurance. Estimates, for education only.")
