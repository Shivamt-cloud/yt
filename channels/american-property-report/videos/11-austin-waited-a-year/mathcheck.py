"""Checks every spoken number, then fills the rate into script.json.
Use: python3 mathcheck.py 7.21 [--fill]     (new Freddie Mac 30-year average, Dec 31, 2026)
Prices: Unlock MLS Nov 2026, Austin metro median $382,783, down 10.5% (year-ago price is worked out from that).
U.S.: NAR Nov 2026 $409,400, Nov 2025 $410,000. Year-ago rate: Freddie Mac, Dec 31, 2025, 6.15%.
20% down, 30-year fixed, principal and interest only."""
import json, pathlib, sys
NOW, THEN, HERE = float(sys.argv[1]), 6.15, pathlib.Path(__file__).parent
pay = lambda price, r: price * .8 * (r / 1200) / (1 - (1 + r / 1200) ** -360)
new = 382_783; old = new / (1 - .105)
a, b = pay(old, THEN), pay(new, NOW); us = pay(409_400, NOW) - pay(410_000, THEN)
print(f"Austin {old:,.0f} -> {new:,}  drop {old-new:,.0f}  loan {(old-new)*.8:,.0f} less  payment {a:,.0f} -> {b:,.0f} ({b-a:+,.0f})  U.S. {us:+,.0f}/mo")
assert round((old - new) / 1000) == 45 and round((old - new) * .8 / 1000) == 36
assert abs(b - a) <= 25, "payment no longer 'almost exactly the same': rewrite s1 and s3"
assert round(a, -2) == round(b, -2) == 2100, "s3 'about twenty-one hundred' is off"
assert 200 < us < 300, "s5 'over two hundred' is off"
if "--fill" in sys.argv:
    W = "zero one two three four five six seven eight nine".split()
    whole, dec = f"{NOW:.2f}".split("."); dec = dec.rstrip("0")
    words = W[int(whole)] + (" point " + " ".join(W[int(d)] for d in dec) if dec else "") + " percent"
    s = (HERE / "script.template.json").read_text().replace("{RATE}", words.capitalize())
    json.loads(s); (HERE / "script.json").write_text(s); print("filled:", words)
