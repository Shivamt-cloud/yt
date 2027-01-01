"""Austin: you waited a year. Price down $45,000, payment the same. Bright daylight, one idea, two numbers."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
from shorts import make
from mathcheck import a as then, b as now, old, new, NOW
assert [f"{x:,.0f}" for x in (then, now)] == ["2,084", "2,089"] and round(old, -3) == 428000 and round(new, -3) == 383000 and NOW == 7.25


def plan(k, st, T, bg, tx, js, body):
    def half(a, b, x, y, size, txt, cls="f o"):   # text centred on one half of the screen
        i = f"h{len(body)}"
        body.append(f'<div class="clip" id="{i}c" data-start="{a:.2f}" data-duration="{b-a:.2f}"><div class="ab {cls}" id="{i}" style="left:{x}px;width:540px;top:{y}px;font-size:{size}px">{txt}</div></div>')
        if a > .1: js.append(f"tl.fromTo('#{i}',{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},{a:.2f});")
        return i
    sign = lambda t: f'<span class="sign">{t}</span>'
    wb = lambda t: f'<div class="wb" style="padding:22px 0 30px">{t}</div>'

    # 1. hook: the whole idea is on the first frame (also the cover)
    a = st("s2"); bg(0, a, "home", (1.0, 1.08), -.1)
    tx(0, a, 185, 82, sign("AUSTIN, TEXAS"))
    tx(0, a, 332, 56, "HOME PRICE IN 1 YEAR", "l"); drop = tx(0, a, 405, 186, '<span class="g">&minus;$45,000</span>', "f o")
    pay = tx(0, a, 622, 108, wb("SAME PAYMENT?!"))
    js.append(f"tl.to('#{drop}',{{scale:1.1,duration:.16}},{k('s1','fortyfive'):.2f});tl.to('#{drop}',{{scale:1,duration:.3}},{k('s1','fortyfive')+.25:.2f});")
    js.append(f"tl.to('#{pay}',{{scale:1.07,duration:.16}},{k('s1','payment'):.2f});tl.to('#{pay}',{{scale:1,duration:.3}},{k('s1','payment')+.25:.2f});")

    # 2. price went down, rate went up: the seesaw stays level
    b = st("s4"); c = st("s3"); bg(a, b, "seesaw", (1.0, 1.06), -.1)
    tx(a + .05, c, 190, 60, sign("AVERAGE MORTGAGE RATE"))
    half(a + .3, b, 0, 750, 54, "PRICE DOWN", "l"); half(a + .5, b, 540, 750, 54, "RATE UP", "l")
    half(k("s2", "six"), c, 0, 330, 46, "LAST YEAR", "l"); half(k("s2", "six"), c, 0, 390, 146, '<span class="g">6.15%</span>')
    half(k("s2", "seven"), c, 540, 330, 46, "NOW", "l"); half(k("s2", "seven"), c, 540, 390, 146, '<span class="r">7.25%</span>')
    tx(c, b, 190, 60, sign("LOAN PAYMENT A MONTH"))
    y0, y1 = k("s3", "last"), k("s3", "now")
    half(y0, b, 0, 330, 46, "LAST YEAR", "l"); half(y0, b, 0, 390, 126, '<span class="y">$2,084</span>')
    half(y1, b, 540, 330, 46, "NOW", "l"); half(y1, b, 540, 390, 126, '<span class="y">$2,089</span>')

    # 3. one good thing, one bad thing, then the question
    e = st("s5"); d = k("s4", "downside"); bg(b, T, "couple", (1.0, 1.07), -.1)
    tx(b + .05, e, 190, 62, "THE UPSIDE", "l", "tick", "pop"); tx(k("s4", "thirtysix"), e, 262, 130, '<span class="g">BORROW $36K LESS</span>'.replace("BORROW ", "&minus;").replace(" LESS", " LOAN"), "f o", "ding")
    tx(d, e, 440, 62, "THE DOWNSIDE", "l", "tick", "pop"); tx(k("s4", "another"), e, 512, 130, '<span class="r">+1 YEAR RENT</span>', "f o")
    half(k("s5", "buy"), T, 0, 300, 74, sign("BUY<br>LAST YEAR"), "f"); half(k("s5", "wait"), T, 540, 300, 74, sign("WAIT<br>A YEAR"), "f")
    tx(k("s5", "wait"), T, 528, 96, '<span class="red">YOU PICK</span>', "f", "ding", "pop")


make(H, "short", plan, "Austin metro median, Nov 2026 vs a year before. 20% down, 30-year loan. No tax or insurance. Education only. AI images and voice.")
