"""Florida: same street, same house, two tax bills. Two faces, one date, then two slices of the same house value."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"), str(H)]
from shorts import make
from mathcheck import N
assert [f"{N[x]:,.0f}" for x in ("dan28", "new28", "gap_mo")] == ["4,385", "7,066", "223"]


def plan(k, st, T, bg, tx, js, body):
    def stack(s, e, dim=0):
        i = f"st{len(body)}"
        body.append(f'''<div class="clip" id="{i}" data-start="{s:.2f}" data-duration="{e-s:.2f}"><div style="position:absolute;left:0;top:0;width:1080px;height:960px;overflow:hidden"><div class="pic" id="{i}a" style="background-image:url(assets/dan.jpg);background-position:96% 50%"></div></div>
<div style="position:absolute;left:0;top:960px;width:1080px;height:960px;overflow:hidden;border-top:8px solid #fff"><div class="pic" id="{i}b" style="background-image:url(assets/millers.jpg);background-position:92% 50%"></div></div>
<div class="full" style="background:linear-gradient(rgba(4,11,28,.4),rgba(4,11,28,0) 14%,rgba(4,11,28,0) 70%,rgba(4,11,28,.8) 86%,rgba(4,11,28,.9))"></div><div class="full" style="background:rgba(4,11,28,{dim})"></div></div>''')
        for h, z in (("a", (1.0, 1.08)), ("b", (1.08, 1.0))): js.append(f"tl.fromTo('#{i}{h}',{{scale:{z[0]}}},{{scale:{z[1]},duration:{e-s:.2f},ease:'none'}},{s:.2f});")

    # 1. two bills (first frame is also the cover)
    a = st("s2"); stack(0, a)
    tx(0, a, 200, 80, '<div style="text-align:left;padding-left:44px"><span class="sign" style="line-height:.95">FLORIDA<br><span style="font-size:44px;letter-spacing:0">PROPERTY TAX</span></span></div>'); u = tx(0, a, 640, 235, "$4,385", "f o g")
    tx(0, a, 893, 92, '<div class="wb">SAME $400K HOUSE</div>'); v = tx(0, a, 1288, 200, "$7,066", "f o r")
    for i, w in ((u, k("s1", "fortyfour")), (v, k("s1", "seventyone"))):   # each bill jumps when it is said
        js.append(f"tl.to('#{i}',{{scale:1.16,duration:.16,ease:'power2.out'}},{w:.2f});tl.to('#{i}',{{scale:1,duration:.3,ease:'power2.in'}},{w+.2:.2f});")

    # 2. the date that splits them
    b = st("s3"); bg(a, b, "fence", (1.0, 1.1), .3, "fence")
    d = k("s2", "december"); tx(a, d, 330, 170, '<span class="y">WHY?</span>', "f", "ding")
    body.append(f'<div class="clip" id="cal" data-start="{d:.2f}" data-duration="{b-d:.2f}"><div id="calb" style="position:absolute;left:330px;top:190px;width:420px;height:420px;background:#fff;border-radius:32px;overflow:hidden;text-align:center;font-family:Montserrat;font-weight:900;color:#0A1F44;box-shadow:0 26px 80px #000"><div style="background:#D7263D;color:#fff;font-size:60px;padding:18px 0 20px">DEC 2026</div><div style="font-size:240px;line-height:1.15;letter-spacing:-.05em">31</div></div></div>')
    js.append(f"tl.fromTo('#calb',{{opacity:0,scale:1.5,rotate:-8}},{{opacity:1,scale:1,rotate:-3,duration:.28,ease:'power4.in'}},{d:.2f});")
    tx(k("s2", "dan"), b, 1275, 58, '<span class="g">HE WAS HERE</span>', "l", "tick", "pop"); tx(k("s2", "moved"), b, 1355, 58, '<span class="r">THEY CAME LATER</span>', "l", "tick", "pop")

    # 3. the same house value, two different slices
    c = st("s4"); bg(b, c, "street", (1.0, 1.1), .55)
    tx(b + .05, c, 215, 66, "TAX BREAK IN 2028", "l", "tick", "pop")
    W = 920
    for n, (w, cut, name, col, y) in enumerate(((k("s3", "two"), 250, "DAN", "#5BE3A6", 380), (k("s3", "newcomers"), 50, "NEWCOMER", "#FF6B73", 860))):
        i = f"sl{n}"; s0 = b + .1 if n == 0 else w - .1
        body.append(f'''<div class="clip" id="{i}" data-start="{s0:.2f}" data-duration="{c-s0:.2f}"><div style="position:absolute;left:80px;top:{y}px;width:{W}px"><div class="f" style="font-size:76px;color:{col}">{name}</div>
<div style="position:relative;margin-top:24px;width:{W}px;height:130px;border-radius:24px;background:#fff;overflow:hidden"><div id="{i}w" style="position:absolute;left:0;top:0;height:130px;width:0;background:{col}"></div></div>
<div class="f" id="{i}t" style="margin-top:22px;font-size:150px;color:{col}">${cut},000</div></div></div>''')
        t = w if n == 0 else k("s3", "fifty", 2)
        js.append(f"grow('#{i}w',{t:.2f},{W*cut/400:.0f},.8);tl.fromTo('#{i}t',{{opacity:0,scale:1.4,transformOrigin:'0 50%'}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},{t:.2f});")
    tx(k("s3", "wait"), c, 1310, 66, '<span class="red">WAIT UNTIL YEAR 5</span>', "l", "thud")

    # 4. what that means every month
    e = st("s5"); bg(c, e, "fence", (1.1, 1.0), .3, "fence")
    tx(c + .05, e, 250, 250, '<span class="r">$223</span>'); tx(k("s4", "month"), e, 500, 80, "MORE. EVERY MONTH.", "l", "tick", "pop"); tx(k("s4", "same"), e, 1285, 84, "SAME HOUSE", "f y", "thud")

    # 5. the question
    stack(e, T); tx(k("s5", "fair"), T, 893, 92, '<div class="wb">IS THAT FAIR?</div>', "f", "ding", "pop")
    tx(k("s5", "yes"), T, 640, 220, "YES", "f o g"); tx(k("s5", "no"), T, 1280, 200, "NO", "f o r")


make(H, "short", plan, "Example: $400,000 homestead in Tampa, 2028, at final 2026 tax rates, before fees. Amendment 3 (CS/HJR 1-F). Estimates, for education only. AI images and voice.")
