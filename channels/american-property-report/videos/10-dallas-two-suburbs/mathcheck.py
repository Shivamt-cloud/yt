"""Every number in the script. Tax year 2026 rates per $100, homestead, under 65.
Dallas Central Appraisal District sheet (revised 12/15/2026); Collin Central Appraisal District table (2026)."""
H, RATE = 400_000, .0721   # Freddie Mac 30-year average, Dec 24, 2026
# (rate, share of value skipped, dollars skipped)
PLANO = {"city": (.4376, .20, 0), "school": (1.03275, 0, 140_000), "county": (.151414, .05, 0), "college": (.08122, .20, 0)}
DESOTO = {"city": (.684934, 0, 0), "school": (1.2125, 0, 140_000), "county": (.22465, .20, 0), "hospital": (.212, .20, 0), "college": (.106575, .20, 0)}
bill = lambda d: sum(r / 100 * (H * (1 - p) - x) for r, p, x in d.values())
plano, desoto = bill(PLANO), bill(DESOTO); gap = desoto - plano; mo = gap / 12
r = RATE / 12; loan = mo * (1 - (1 + r) ** -360) / r
if __name__ == "__main__":
    print(f"Plano {plano:,.0f}  DeSoto {desoto:,.0f}  gap {gap:,.0f}/yr {mo:,.0f}/mo  extra loan {loan:,.0f}")
    print({k: round(DESOTO[k][0] / 100 * (H * (1 - DESOTO[k][1]) - DESOTO[k][2]) - PLANO[k][0] / 100 * (H * (1 - PLANO[k][1]) - PLANO[k][2])) for k in ("city", "school")})
