"""Animated SVG house used as the story's 'stage' (viewBox 0 0 760 600).

Every part has an id prefixed with p (e.g. 'h_roof'), so the GSAP helpers below can
build it, freeze it, lock it, crack the ice, add a sale sign and melt it."""


def svg(p, width, height):
    icicles = "".join(
        f'<polygon points="{x},{312} {x + 22},{312} {x + 11},{312 + (46 if i % 2 else 28)}" fill="#E4F6FF"/>'
        for i, x in enumerate(range(60, 580, 38)))
    flakes_on_roof = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".9"/>'
                             for x, y in [(160, 250), (260, 180), (380, 170), (470, 230), (330, 120)])
    return f"""
<svg id="{p}_svg" width="{width}" height="{height}" viewBox="0 0 760 600" style="overflow:visible">
 <defs>
  <linearGradient id="{p}_icegrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9F8FF" stop-opacity=".9"/><stop offset="1" stop-color="#8FD3FF" stop-opacity=".55"/></linearGradient>
  <radialGradient id="{p}_glow"><stop offset="0" stop-color="#FFE7A3"/><stop offset="1" stop-color="#FFC857"/></radialGradient>
 </defs>
 <g id="{p}_sun" opacity="0">
  <g id="{p}_rays">{''.join(f'<rect x="676" y="-6" width="8" height="34" rx="4" fill="#FFC857" transform="rotate({a} 680 70)"/>' for a in range(0, 360, 30))}</g>
  <circle cx="680" cy="70" r="44" fill="url(#{p}_glow)"/>
 </g>
 <rect id="{p}_ground" x="0" y="556" width="760" height="8" rx="4" fill="#9FB3D1" opacity=".55"/>
 <rect id="{p}_found" x="70" y="528" width="500" height="28" rx="4" fill="#7D8FAE"/>
 <rect id="{p}_chim" x="450" y="140" width="46" height="120" fill="#9E1B2E"/>
 <g id="{p}_walls"><rect x="110" y="300" width="420" height="228" fill="#F4F6FB"/><rect x="440" y="300" width="90" height="228" fill="#DCE3EF"/></g>
 <g id="{p}_roof"><polygon points="320,88 606,318 34,318" fill="#D7263D"/><polygon points="320,88 606,318 560,318 320,126" fill="#B51E33"/></g>
 <g id="{p}_wl"><rect x="150" y="350" width="92" height="82" rx="6" fill="#FFC857"/><rect x="194" y="350" width="5" height="82" fill="#F4F6FB"/><rect x="150" y="389" width="92" height="5" fill="#F4F6FB"/></g>
 <g id="{p}_wr"><rect x="410" y="350" width="92" height="82" rx="6" fill="#FFC857"/><rect x="454" y="350" width="5" height="82" fill="#F4F6FB"/><rect x="410" y="389" width="92" height="5" fill="#F4F6FB"/></g>
 <g id="{p}_door"><rect x="280" y="400" width="80" height="128" rx="6" fill="#2B59C3"/><circle cx="344" cy="468" r="6" fill="#FFC857"/></g>
 <g id="{p}_ice" opacity="0">
  <path d="M320,80 L616,320 L540,320 L540,532 L100,532 L100,320 L24,320 Z" fill="url(#{p}_icegrad)" stroke="#E4F6FF" stroke-width="4"/>
  <polygon points="320,80 610,318 586,318 320,104 54,318 30,318" fill="#ffffff"/>
  <g id="{p}_icicles">{icicles}</g>{flakes_on_roof}
 </g>
 <g id="{p}_cracks" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
  <polyline class="crk" points="300,110 270,170 300,210 250,290 280,340" stroke-dasharray="300" stroke-dashoffset="300"/>
  <polyline class="crk" points="520,330 470,380 500,420 440,470 470,520" stroke-dasharray="300" stroke-dashoffset="300"/>
  <polyline class="crk" points="120,330 170,370 140,420 200,470" stroke-dasharray="260" stroke-dashoffset="260"/>
 </g>
 <g id="{p}_lock" opacity="0">
  <path id="{p}_shackle" d="M302,452 v-24 a18,18 0 0 1 36,0 v24" stroke="#FFC857" stroke-width="10" fill="none"/>
  <rect x="290" y="448" width="60" height="50" rx="10" fill="#FFC857"/><circle cx="320" cy="468" r="7" fill="#0A1F44"/><rect x="317" y="470" width="6" height="14" fill="#0A1F44"/>
 </g>
 <g id="{p}_buyer" opacity="0">
  <circle cx="-40" cy="440" r="22" fill="#C9D6EA"/><rect x="-66" y="468" width="52" height="70" rx="20" fill="#C9D6EA"/>
  <rect x="-60" y="530" width="14" height="28" rx="6" fill="#C9D6EA"/><rect x="-34" y="530" width="14" height="28" rx="6" fill="#C9D6EA"/>
  <g id="{p}_bx" opacity="0"><circle cx="-40" cy="380" r="26" fill="#D7263D"/><text x="-40" y="391" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="32" fill="#fff">✕</text></g>
 </g>
 <g id="{p}_sign" opacity="0">
  <rect x="686" y="400" width="12" height="160" fill="#C9D6EA"/>
  <rect x="616" y="360" width="152" height="84" rx="8" fill="#fff" stroke="#D7263D" stroke-width="5"/>
  <text x="692" y="396" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#D7263D">FOR</text>
  <text x="692" y="428" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="26" fill="#D7263D">SALE</text>
  <g id="{p}_cut" opacity="0"><rect x="626" y="300" width="150" height="48" rx="8" fill="#FFC857" transform="rotate(-10 700 324)"/>
   <text x="700" y="334" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="24" fill="#0A1F44" transform="rotate(-10 700 324)">PRICE CUT</text></g>
 </g>
</svg>"""


def build(p, t, step=0.18):
    """GSAP lines that build the house starting at time t. Returns (js, end_time)."""
    o = lambda s: f"{{transformOrigin:'{s}'}}"
    js = [
        f"tl.fromTo('#{p}_ground',{{scaleX:0,transformOrigin:'50% 50%'}},{{scaleX:1,duration:.4,ease:'power2.out'}},{t:.2f});",
        f"tl.fromTo('#{p}_found',{{scaleX:0,transformOrigin:'50% 50%'}},{{scaleX:1,duration:.35,ease:'power2.out'}},{t + step:.2f});",
        f"tl.fromTo('#{p}_walls',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.45,ease:'back.out(1.4)'}},{t + 2 * step:.2f});",
        f"tl.fromTo('#{p}_chim',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.3}},{t + 4 * step:.2f});",
        f"tl.fromTo('#{p}_roof',{{y:-420,opacity:0}},{{y:0,opacity:1,duration:.6,ease:'bounce.out'}},{t + 4 * step:.2f});",
        f"tl.fromTo('#{p}_door',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:.3,ease:'back.out(2)'}},{t + 7 * step:.2f});",
        f"tl.fromTo('#{p}_wl',{{scale:0,transformOrigin:'50% 50%'}},{{scale:1,duration:.3,ease:'back.out(2.5)'}},{t + 8 * step:.2f});",
        f"tl.fromTo('#{p}_wr',{{scale:0,transformOrigin:'50% 50%'}},{{scale:1,duration:.3,ease:'back.out(2.5)'}},{t + 9 * step:.2f});",
    ]
    return "\n".join(js), t + 9 * step + 0.3


def freeze(p, t):
    return (f"tl.fromTo('#{p}_ice',{{opacity:0}},{{opacity:1,duration:.9,ease:'power1.inOut'}},{t:.2f});"
            f"tl.fromTo('#{p}_icicles',{{scaleY:0,transformOrigin:'50% 0%'}},{{scaleY:1,duration:.8,ease:'power2.out'}},{t + .3:.2f});"
            f"tl.to(['#{p}_wl','#{p}_wr'],{{opacity:.35,duration:.8}},{t:.2f});")


def lock(p, t):
    return (f"tl.fromTo('#{p}_lock',{{opacity:0,y:-140}},{{opacity:1,y:0,duration:.5,ease:'bounce.out'}},{t:.2f});"
            f"tl.fromTo('#{p}_shackle',{{y:-14}},{{y:0,duration:.18,ease:'power4.in'}},{t + .55:.2f});"
            f"tl.fromTo('#{p}_lock',{{rotation:0,transformOrigin:'50% 0%'}},{{rotation:6,duration:.08,yoyo:true,repeat:3}},{t + .75:.2f});")


def buyer(p, t):
    return (f"tl.fromTo('#{p}_buyer',{{opacity:0,x:-160}},{{opacity:1,x:0,duration:.8,ease:'power2.out'}},{t:.2f});"
            f"tl.to('#{p}_buyer',{{x:-14,duration:.09,yoyo:true,repeat:5}},{t + 1.0:.2f});"
            f"tl.fromTo('#{p}_bx',{{opacity:0,scale:0,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,duration:.3,ease:'back.out(3)'}},{t + 1.0:.2f});")


def crack(p, times):
    return "".join(f"tl.to('#{p}_cracks .crk:nth-child({i + 1})',{{strokeDashoffset:0,duration:.5,ease:'power2.in'}},{tt:.2f});"
                   f"tl.fromTo('#{p}_svg',{{x:0}},{{x:6,duration:.05,yoyo:true,repeat:3}},{tt + .45:.2f});"
                   for i, tt in enumerate(times))


def sign(p, t, cut_t):
    return (f"tl.fromTo('#{p}_sign',{{opacity:0,y:120}},{{opacity:1,y:0,duration:.5,ease:'back.out(1.8)'}},{t:.2f});"
            f"tl.fromTo('#{p}_cut',{{opacity:0,scale:2.2,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,duration:.3,ease:'power4.in'}},{cut_t:.2f});")


def melt(p, t):
    return (f"tl.fromTo('#{p}_sun',{{opacity:0,y:160}},{{opacity:1,y:0,duration:1,ease:'power2.out'}},{t:.2f});"
            f"tl.fromTo('#{p}_rays',{{rotation:0,transformOrigin:'680px 70px'}},{{rotation:90,duration:6,ease:'none'}},{t:.2f});"
            f"tl.to('#{p}_icicles',{{scaleY:0,duration:1.2,ease:'power1.in'}},{t + .4:.2f});"
            f"tl.to(['#{p}_ice','#{p}_cracks'],{{opacity:0,duration:1.4}},{t + .6:.2f});"
            f"tl.to(['#{p}_wl','#{p}_wr'],{{opacity:1,duration:1}},{t + .6:.2f});"
            f"tl.to('#{p}_shackle',{{y:-18,duration:.25,ease:'back.out(3)'}},{t + .5:.2f});"
            f"tl.to('#{p}_lock',{{opacity:0,y:60,duration:.5,ease:'power2.in'}},{t + 1.0:.2f});")


def snow(n, w, h, start, end, layer_id):
    """A layer of falling flakes visible between start and end (deterministic)."""
    flakes, js = [], [f"tl.fromTo('#{layer_id}',{{opacity:0}},{{opacity:1,duration:.8}},{start:.2f});",
                      f"tl.to('#{layer_id}',{{opacity:0,duration:1}},{end - 1:.2f});"]
    for i in range(n):
        x = (i * 137) % w
        size = 6 + (i * 7) % 10
        extra = (i * 211) % h          # staggered start heights above the frame
        speed = 150 + (i * 37) % 120   # px per second
        dist = h + 60 + extra
        dur = round(dist / speed, 2)
        flakes.append(f'<div id="{layer_id}_{i}" style="position:absolute;left:{x}px;top:{-30 - extra}px;width:{size}px;height:{size}px;border-radius:50%;background:#fff;opacity:{.35 + (i % 4) * .15}"></div>')
        reps = int((end - start) / dur) + 1
        js.append(f"tl.fromTo('#{layer_id}_{i}',{{y:0,x:0}},{{y:{dist},x:{40 if i % 2 else -40},duration:{dur},ease:'none',repeat:{reps}}},{start:.2f});")
    html = f'<div id="{layer_id}" class="clip" data-start="{start}" data-duration="{round(end - start, 2)}" style="pointer-events:none;opacity:0">{"".join(flakes)}</div>'
    return html, "\n".join(js)
