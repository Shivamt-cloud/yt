"""Every number in the Las Vegas vs Chicago Short, checked against the 8-city table (20% down, 30 years, 7.15%)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "05-city-shorts"))
from numbers_2026 import D
l, c = D["lv"], D["chi"]
assert round((l["v"] - c["v"]) / 1000) == 73 and l["loan"] - c["loan"] == 393 and c["hid"] - l["hid"] == 359
assert (l["tot"], c["tot"]) == (2507, 2473) and l["tot"] - c["tot"] == 34 == 393 - 359 and (l["hid"], c["hid"]) == (294, 653)
if __name__ == "__main__": print("all numbers check")
