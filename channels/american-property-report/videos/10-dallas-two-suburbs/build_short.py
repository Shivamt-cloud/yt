"""Dallas: two suburbs, same $400K house. The receipt picture carries the hook; the suburb names stay hidden until said."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
from shorts import make
from mathcheck import plano, desoto, gap, mo, loan
assert [f"{x:,.0f}" for x in (plano, desoto, mo)] == ["4,921", "7,631", "226"] and round(gap, -2) == 2700 and round(loan, -3) == 33000


def plan(k, st, T, bg, tx, js, body):
    def half(a, b, x, y, size, txt, cls="f o", slam=True):   # text centred on one half of the screen
        i = f"h{len(body)}"
        body.append(f'<div class="clip" id="{i}c" data-start="{a:.2f}" data-duration="{b-a:.2f}"><div class="ab {cls}" id="{i}" style="left:{x}px;width:540px;top:{y}px;font-size:{size}px">{txt}</div></div>')
        if a > .1: js.append(f"tl.fromTo('#{i}',{{opacity:0,scale:{1.5 if slam else .9}}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},{a:.2f});")
        return i
    sign = lambda t: f'<span class="sign">{t}</span>'

    # 1. two doors, two receipts; names appear when they are said (first frame is also the cover)
    a = st("s3"); bg(0, a, "twin", (1.0, 1.07), .0)
    tx(0, a, 185, 82, sign("DALLAS, TEXAS"))
    pl, de = k("s2", "plano"), k("s2", "desoto"); sv = k("s1", "twentyseven")
    half(0, pl, 0, 350, 96, '<span class="y">?</span>'); half(0, de, 540, 350, 96, '<span class="y">?</span>')
    half(pl, a, 0, 345, 78, sign("PLANO"), "f"); half(de, a, 540, 345, 78, sign("DESOTO"), "f")
    l = half(0, a, 0, 925, 148, '<span class="g">$4,921</span>'); r = half(0, a, 540, 925, 148, '<span class="r">$7,631</span>')
    tx(0, sv, 1130, 84, '<div class="wb" style="padding:22px 0 26px;line-height:1.02">SAME $400K HOUSE<br><span style="font-size:58px;color:#D7263D;letter-spacing:0">PROPERTY TAX BILL</span></div>')
    tx(sv, a, 1135, 88, '<span class="red">+$2,700 TAX A YEAR</span>')
    for i, w in ((l, k("s2", "fortynine")), (r, k("s2", "seventysix"))):
        js.append(f"tl.to('#{i}',{{scale:1.18,duration:.16,ease:'power2.out'}},{w:.2f});tl.to('#{i}',{{scale:1,duration:.3,ease:'power2.in'}},{w+.25:.2f});")

    # 2. what the city tax skips: red covers the part of the house that is taxed
    b = st("s4"); c = k("s3", "And"); bg(a, b, "house", (1.05, 1.12), .55)
    tx(k("s3", "city"), c, 205, 66, "CITY TAX COVERS&hellip;", "l", "tick", "pop")
    for n, (w0, w1, name, cut, y, lab) in enumerate(((k("s3", "plano's"), k("s3", "twenty"), "PLANO", 80, 330, "80%"), (k("s3", "desoto's"), k("s3", "zero"), "DESOTO", 100, 900, "100%"))):
        i = f"bd{n}"
        body.append(f'''<div class="clip" id="{i}" data-start="{w0:.2f}" data-duration="{c-w0:.2f}"><div id="{i}b" style="position:absolute;left:50px;top:{y}px;width:980px;height:510px;border:8px solid #fff;border-radius:30px;overflow:hidden;box-shadow:0 20px 60px #000;background:url(assets/house.jpg) 50% 47%/cover">
<div id="{i}w" style="position:absolute;left:0;top:0;height:510px;width:0;background:rgba(215,38,61,.72);border-right:6px solid #fff"></div>
<div class="f" style="position:absolute;left:28px;top:22px;font-size:58px">{sign(name)}</div><div class="f o" id="{i}t" style="position:absolute;left:36px;bottom:28px;font-size:170px">{lab}</div>
{'<div class="f o g" id="skip" style="position:absolute;right:10px;top:200px;width:180px;text-align:center;font-size:50px;line-height:1.05">20%<br>OFF</div>' if n == 0 else ''}</div></div>''')
        js.append(f"tl.fromTo('#{i}b',{{opacity:0,y:60}},{{opacity:1,y:0,duration:.28,ease:'power3.out'}},{w0:.2f});grow('#{i}w',{w1-.1:.2f},{round(964*cut/100)},.55);tl.fromTo('#{i}t',{{opacity:0,scale:1.4,transformOrigin:'0 100%'}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},{w1+.1:.2f});")
    js.append(f"tl.fromTo('#skip',{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},{k('s3','percent'):.2f});")
    tx(c, b, 260, 70, "2026 TAX RATES", "f y", "tick", "pop"); tx(c, b, 340, 40, "PER $100 OF VALUE", "l", "tick", "pop")
    half(c, b, 0, 440, 70, sign("PLANO"), "f"); half(c, b, 540, 440, 70, sign("DESOTO"), "f")
    for w, y, nm, p, d in ((k("s3", "city", 3), 620, "CITY", "44&cent;", "68&cent;"), (k("s3", "school"), 960, "SCHOOL", "$1.03", "$1.21")):
        tx(w, b, y, 62, nm, "l", "tick", "pop"); half(w, b, 0, y + 80, 170, f'<span class="g">{p}</span>'); half(w, b, 540, y + 80, 170, f'<span class="r">{d}</span>')

    # 3. what the gap is worth
    e = st("s5"); m = k("s4", "at"); bg(b, e, "cash", (1.0, 1.08), .0)
    tx(b + .05, m, 190, 230, '<span class="r">$226</span>', "f o"); tx(k("s4", "month"), m, 425, 72, "MORE A MONTH", "f o", "tick", "pop")
    tx(m, e, 185, 54, "LIKE BORROWING", "f o", "tick", "pop"); tx(k("s4", "thirtythree"), e, 245, 170, '<span class="y">$33,000</span>', "f o", "ding"); tx(k("s4", "more"), e, 415, 62, "MORE", "f o", "tick", "pop")

    # 4. the pick: names sit on the road signs, inside the moving picture
    body.append(f'''<div class="clip" id="fk" data-start="{e:.2f}" data-duration="{T-e:.2f}"><div class="pic" id="fkp" style="background-image:url(assets/fork.jpg)">
<div class="f" style="position:absolute;left:71px;width:447px;top:305px;text-align:center;font-size:90px;text-shadow:none">PLANO</div><div class="f" style="position:absolute;left:562px;width:447px;top:305px;text-align:center;font-size:90px;text-shadow:none">DESOTO</div></div>
<div class="full" style="background:linear-gradient(rgba(4,11,28,.3),transparent 12%,transparent 66%,rgba(4,11,28,.75))"></div></div>''')
    js.append(f"tl.fromTo('#fkp',{{scale:1}},{{scale:1.05,transformOrigin:'50% 22%',duration:{T-e:.2f},ease:'none'}},{e:.2f});tl.fromTo('#fk',{{opacity:0}},{{opacity:1,duration:.2}},{e:.2f});")
    half(k("s5", "less"), T, 540, 520, 62, '<span class="wb" style="display:block;margin:0 24px;border-radius:0 0 22px 22px;padding:14px 0 20px">LOWER PRICE</span>', "f")
    half(k("s5", "tax"), T, 0, 520, 62, '<span class="wb" style="display:block;margin:0 24px;border-radius:0 0 22px 22px;padding:14px 0 20px">LOWER TAX</span>', "f")
    tx(k("s5", "which"), T, 1240, 130, '<span class="red">YOU PICK</span>', "f", "ding", "pop")


make(H, "short", plan, "Example: $400,000 home you live in, 2026 rates, Plano ISD and DeSoto ISD. 30-year loan, 7.21%. Education only. AI images and voice.")
