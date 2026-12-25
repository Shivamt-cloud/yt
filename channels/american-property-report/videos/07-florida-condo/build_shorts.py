"""Two Shorts from the Florida condo story: short-a (the $134,000 bill) and short-b (which fee is scarier)."""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in H.parents if (p / "tools").is_dir()) / "tools"))
from shorts import make


def a(k, st, T, bg, tx, js, body):
    bg(0, st("a2"), "couplev", (1.0, 1.12), .1)
    tx(0, st("a2"), 215, 88, '<span class="sign">FLORIDA CONDO</span>'); tx(0, st("a2"), 385, 212, "$134,000", "f o y"); tx(0, k("a1", "each"), 632, 114, '<div class="wb">SURPRISE BILL?!</div>'); tx(k("a1", "each"), st("a2"), 632, 114, '<div class="wb">EACH OWNER!</div>')
    q = k("a2", "the"); bg(st("a2"), q, "tower", (1.0, 1.1), .3, "tower"); tx(st("a2") + .1, q, 290, 130, "NORTH<br>MIAMI", "f", "tick")
    bg(q, st("a3"), "facade", (1.0, 1.12), .3, "facade"); tx(k("a2", "roof"), st("a3"), 250, 88, "ROOF + WALLS", "l", "tick"); tx(k("a2", "thirty"), st("a3"), 380, 190, '<span class="y">$30 MILLION</span>'.replace("$30 MILLION", '<span style="font-size:146px">$30 MILLION</span>'))
    bg(st("a3"), st("a4"), "room", (1.12, 1.0), .3, "room"); tx(k("a3", "listed"), st("a4"), 220, 64, "ASKING", "l", "tick"); tx(k("a3", "three"), st("a4"), 300, 150, "$350,000", "f", "tick"); tx(k("a3", "sold"), st("a4"), 470, 64, "SOLD FOR", "l", "tick"); tx(k("a3", "hundred", 2), st("a4"), 1290, 190, '<span class="r">$110,000</span>')
    q = k("a4", "so"); bg(st("a4"), q, "garage", (1.0, 1.14), .3, "garage"); tx(k("a4", "also"), q, 290, 112, "YOU ALSO BUY<br>" + '<span class="y">THE BUILDING</span>')
    bg(q, st("a5"), "letter", (1.0, 1.14), .3, "letter"); tx(q + .1, st("a5"), 270, 84, "ASK FOR THIS PAPER:", "l", "tick"); tx(k("a4", "reserve"), st("a5"), 390, 112, '<span class="g">RESERVE<br>STUDY</span>', snd="ding")
    bg(st("a5"), T, "couplev", (1.12, 1.0), .2); tx(st("a5") + .1, T, 240, 150, "STILL BUY<br>THE VIEW?"); tx(st("a5") + .8, T, 610, 72, '<span class="red">YES OR NO? COMMENT</span>', "l", "ding")


def b(k, st, T, bg, tx, js, body):
    PIC = lambda y, im: f'<div style="position:absolute;left:0;top:{y}px;width:1080px;height:608px;background:url(assets/{im}.jpg) center/cover;border-top:6px solid #fff;border-bottom:6px solid #fff"></div>'
    def stack(s, e, hi="", lo="", tag=""):
        i = f"st{len(body)}"
        body.append(f'<div class="clip" id="{i}" data-start="{s:.2f}" data-duration="{e-s:.2f}"><div class="full" style="background:#050C1C"></div>{PIC(300,"glass")}{PIC(912,"facade")}<div class="full" style="background:linear-gradient(rgba(4,11,28,.5),rgba(4,11,28,.12) 30%,rgba(4,11,28,.12) 60%,rgba(4,11,28,.85) 82%)"></div></div>')
    stack(0, st("b3"))
    tx(0, st("b2"), 185, 68, '<span class="sign">MIAMI CONDO FEES</span>'); tx(0, st("b2"), 470, 250, "$1,265", "f o y"); tx(0, st("b2"), 1060, 250, "$550", "f o")
    tx(0, k("b1", "twelve"), 834, 94, '<div class="wb">WHICH IS SCARIER?</div>'); tx(k("b1", "twelve"), st("b2"), 830, 104, '<div class="wb">A MONTH</div>', "f", "tick", "pop")
    tx(st("b2"), st("b3"), 185, 68, '<span class="sign">MIDDLE FEE, BY AGE</span>', "f", "tick", "pop"); tx(st("b2") + .1, st("b3"), 440, 100, "BUILT 2005+", "f o", "tick", "pop"); tx(st("b2") + .1, st("b3"), 560, 220, "$1,265", "f o y", "tick", "pop")
    tx(k("b2", "low"), st("b3"), 1010, 100, "BEFORE 1995", "f o", "tick", "pop"); tx(k("b2", "low"), st("b3"), 1130, 250, "$550", "f o r")
    q = k("b3", "so"); bg(st("b3"), q, "facade", (1.0, 1.14), .3, "facade"); tx(k("b3", "more"), q, 250, 116, "MORE REPAIRS"); tx(k("b3", "less"), q, 400, 116, '<span class="y">HALF THE MONEY</span>'.replace("HALF", "&lt; HALF"), "f")
    bg(q, st("b4"), "garage", (1.0, 1.12), .3, "garage"); tx(q + .1, st("b4"), 280, 150, "WHO PAYS<br>FOR THE ROOF?".replace("FOR THE ROOF?", '<span style="font-size:118px">FOR THE ROOF?</span>'))
    q = k("b4", "low"); bg(st("b4"), q, "couplev", (1.0, 1.1), .1); tx(st("b4") + .05, q, 230, 260, '<span class="r">YOU.</span>', "f o")
    bg(q, st("b5"), "couplev", (1.1, 1.16), .3); tx(q, st("b5"), 230, 130, "LOW FEE?", "f", "tick"); tx(k("b4", "savings"), st("b5"), 380, 104, '<span class="g">CHECK THE SAVINGS</span>'.replace("CHECK THE SAVINGS", '<span style="font-size:92px">CHECK THE SAVINGS</span>'), snd="ding")
    stack(st("b5"), T); tx(st("b5") + .05, T, 400, 150, "YOUR FEE?", "f o y"); tx(k("b5", "year"), T, 1000, 130, "YEAR BUILT?", "f o"); tx(k("b5", "year") + .3, T, 830, 90, '<div class="wb">COMMENT BELOW</div>', "f", "ding")


make(H, "short-a", a, "The Cricket Club, North Miami, 2024: about $30 million, roughly $134,000 per owner (reported by The Wall Street Journal). People shown are illustrations.")
make(H, "short-b", b, "Median monthly fees on Miami condo listings by year built, Sept 7, 2026 (PBP Real Estate / BeachesMLS). Newer towers also have more amenities.")
