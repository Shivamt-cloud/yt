"""Every number in the script comes from here."""
RATE, DOWN, TAX = .0721, .20, .0078            # Freddie Mac Dec 24, 2026; example; Tax Foundation effective rate
CONDO, HOUSE = 295_000, 416_185                # Florida Realtors medians, November 2026
INS_C, INS_H = 1146, 3736                      # NAIC condo policy (2023 data); OIR house average with wind (Sept 2026)
FEE = 974                                      # median Miami condo listing fee, Sept 7, 2026 (PBP / BeachesMLS)
r = RATE/12; f = r/(1-(1+r)**-360)
pc, ph = CONDO*(1-DOWN)*f, HOUSE*(1-DOWN)*f
tc, th = CONDO*TAX/12, HOUSE*TAX/12
base, house = pc+tc+INS_C/12, ph+th+INS_H/12
line = house-base
N = dict(factor=f, diff=HOUSE-CONDO, pc=pc, ph=ph, pgap=ph-pc, tc=tc, th=th, ic=INS_C/12, ih=INS_H/12, base=base, house=house, line=line,
 withfee=base+FEE, over=base+FEE-house, loan950=950/f, fee30=950*360, fee10=950*120, assess=30000/60, total=base+950+500, assess134=134000/60, down_c=CONDO*DOWN, down_h=HOUSE*DOWN)
if __name__ == "__main__":
    for k,v in N.items(): print(f"{k:9s}{v:14.4f}")
