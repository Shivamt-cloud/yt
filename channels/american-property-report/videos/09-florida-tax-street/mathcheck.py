"""Every number in the scripts comes from here. Tampa, final 2026 rates (Hillsborough County Property Appraiser), used for all years."""
SCHOOL = 6.3340
NON = 5.3608 + .0604 + 6.2076 + .5583 + .5 + .4589 + .1831 + .0722   # county, lands, city, library, transit, children, water, port
assert abs(SCHOOL + NON - 19.7353) < 1e-6
PRICE = 400_000
def bill(assessed, ex_non, ex_school=25_000): return max(0, assessed-ex_school)*SCHOOL/1000 + max(0, assessed-ex_non)*NON/1000
# Maria: bought 2012 for $150,000, first assessed Jan 2013, then the Save Our Homes caps 2014-2026 (Florida Dept. of Revenue)
CAPS = [1.5, .8, .7, 2.1, 2.1, 1.9, 2.3, 1.4, 3, 3, 3, 2.9, 2.7]
m26 = 150_000
for c in CAPS: m26 *= 1+c/100
m28 = m26*1.03**2      # the most the cap allows by 2028
N = dict(dan26=bill(PRICE, 51_411), dan27=bill(PRICE, 150_000), dan28=bill(PRICE, 250_000), new28=bill(PRICE, 50_000), rent=PRICE*(SCHOOL+NON)/1000,
         maria_val26=m26, maria_val28=m28, maria26=bill(m26, 51_411), maria28=bill(m28, 250_000))
N["dansave"] = N["dan26"]-N["dan28"]; N["dansave_mo"] = N["dansave"]/12
N["gap"] = N["new28"]-N["dan28"]; N["gap_mo"] = N["gap"]/12; N["gap4"] = N["gap"]*4
N["trap_mo"] = (N["new28"]-N["maria28"])/12; N["school_share"] = SCHOOL/(SCHOOL+NON)
mill = lambda assessed, ex: max(0, assessed-ex)/1000        # cost of one extra dollar per $1,000 on non-school tax
N["mill_dan"], N["mill_new"], N["mill_rent"], N["mill_maria"] = mill(PRICE, 250_000), mill(PRICE, 50_000), mill(PRICE, 0), mill(m28, 250_000)
if __name__ == "__main__":
    for k, v in N.items(): print(f"{k:13s}{v:12.2f}")
