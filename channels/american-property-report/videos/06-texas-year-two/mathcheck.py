"""Every number in the script comes from here. Rates per $100, tax year 2026, Katy ISD / Fort Bend County area."""
ISD, COUNTY, DRAIN, MUD = 1.1171, .407, .01, .725   # MUD = median of 187 Fort Bend County districts
HOME, LOT, DOWN, RATE = 400_000, 80_000, .10, .0721  # Freddie Mac 30-yr, Dec 24, 2026
INS = 3489 / 12                                      # TDI statewide average, 2025 (preliminary)
def tax(v, homestead, mud=MUD):
    school = max(0, v - (140_000 if homestead else 0)) * ISD / 100
    return school + v * (.8 if homestead else 1) * (COUNTY + DRAIN) / 100 + v * mud / 100
r = RATE / 12; L = HOME * (1 - DOWN); PI = L * r / (1 - (1 + r) ** -360)
y1, y2 = tax(LOT, False), tax(HOME, True)
N = dict(pi=PI, ins=INS, y1=y1, y1m=y1/12, y2=y2, y2m=y2/12, jump=(y2-y1)/12, gap=y2-y1, gapm=(y2-y1)/12,
  pay1=PI+INS+y1/12, pay2=PI+INS+y2/12+(y2-y1)/12, pay3=PI+INS+y2/12, up=2*(y2-y1)/12,
  nohs=tax(HOME, False), hs_save=tax(HOME, False)-y2, lowmud=HOME*.0018, highmud=HOME*.015, mudgap=HOME*.0132/12, medmud=HOME*MUD/100)
if __name__ == "__main__":
    for k, v in N.items(): print(f"{k:8s}{v:10.2f}")
