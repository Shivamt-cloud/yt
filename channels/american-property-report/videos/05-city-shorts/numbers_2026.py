"""Numbers for the eight city Shorts. Same inputs and method as ../04-hidden-bill-8-cities (working: its UPLOAD-KIT.md).
Every figure spoken in script.json is asserted at the bottom."""
import pathlib, re, sys
V4 = pathlib.Path(__file__).resolve().parent.parent / "04-hidden-bill-8-cities"
sys.path.insert(0, str(V4)); import art
RATE, RATE_OLD = 7.15, 6.21
pi = lambda loan, r=RATE: loan * (r / 1200) / (1 - (1 + r / 1200) ** -360)
usd = lambda v: f"${v:,.0f}"
src = (V4 / "build_long.py").read_text()                      # one source of truth: reuse its CITY table and tax formulas
ns = {"art": art}; exec(src[src.index("RATE, RATE_OLD"):src.index("order = list(CITY)")].replace('if __name__ == "__main__"', "if False"), ns)
D = ns["D"]
HOME35 = [(m[1], int(m[3].replace(",", "")), int(m[2].replace(",", ""))) for m in re.finditer(r"^(.+?), [A-Z]{2}\s+now\s+([\d,]+) yr ago\s+([\d,]+)", (V4 / "data/zillow-35-cities.txt").read_text(), re.M)]
DOWN = [c for c, o, n in HOME35 if round((n / o - 1) * 100, 1) < 0]; FLAT = [c for c, o, n in HOME35 if round((n / o - 1) * 100, 1) == 0]      # under 0.05% counts as flat
OLDV = {k: next(o for c, o, n in HOME35 if c == D[k]["city"]) for k in D}

g = lambda k, f: D[k][f]
loan_up = lambda k: g(k, "loan") - round(pi(OLDV[k] * .8, RATE_OLD))
assert len(HOME35) == 35 and all(next(n for c, o, n in HOME35 if c == D[k]["city"]) == D[k]["v"] for k in D)
assert OLDV["lv"] - g("lv", "v") == 12004 and loan_up("lv") == 146 and g("lv", "hid") == 294 and g("lv", "pct") == min(D[k]["pct"] for k in D) == 12
assert round((g("phx", "v") - g("chi", "v")) / 1000) == 61 and g("chi", "tot") - g("phx", "tot") == 12 and g("phx", "tax") == 132 and g("chi", "tax") == 424
assert round(g("clt", "v") / 1000) == 383 and g("clt", "inc") == 104000 and round((g("clt", "inc") - 86416) / 1000) == 18 and round(g("clt", "tot"), -2) == 2400
assert g("den", "ins") == 346 and g("den", "ins") > g("den", "tax") and 2.6 < g("den", "ins") / g("lv", "ins") < 3
assert round((g("den", "v") - g("aus", "v")) / 1000) == 26 and abs(g("aus", "tot") - g("den", "tot") - 160) < 2 and abs(g("aus", "tax") - 660) < 10 and g("den", "tax") == 205 and round((g("aus", "tax") - g("den", "tax")) * .12) == 54
assert len(DOWN) == 21 and len(FLAT) == 3 and max(HOME35, key=lambda r: r[2] / r[1])[0] == "Chicago" and loan_up("chi") == 262 and round(g("chi", "v") / 1000) == 337 and g("chi", "v") < min(g(k, "v") for k in ("clt", "phx", "den"))
assert g("hou", "hid") == 683 and round(g("hou", "hid") * 12, -2) == 8200 and abs(g("hou", "tax") - 300) < 5 and abs(g("hou", "ins") - 380) < 5
assert round(g("okc", "ins") / g("okc", "tot") * 100) == 30 and round(g("okc", "tax") / g("okc", "tot") * 100) == 12 and abs(g("okc", "ins") - 560) < 5 and .49 < g("okc", "ins") / g("okc", "loan") < .53
# v3, city vs city
assert .48 < g("okc", "v") / g("lv", "v") < .51 and g("okc", "hid") - g("lv", "hid") == 482 and g("okc", "pct") == 42 and g("okc", "tot") < g("lv", "tot")
assert 3.9 < g("aus", "tax") / g("lv", "tax") < 4.1 and g("lv", "tax") == 166 and g("aus", "tax") == 658
if __name__ == "__main__":
    for k in D: print(k, {f: D[k][f] for f in ("v", "loan", "tax", "ins", "hid", "tot", "pct", "inc")}, "loan change", loan_up(k))
