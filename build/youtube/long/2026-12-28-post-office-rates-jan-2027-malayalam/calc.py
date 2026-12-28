"""All numbers in the post-office-rates video. Run: python3 calc.py > calc_output.txt
Rates Oct-Dec 2026 (sources.md): SCSS 8.2% paid quarterly; MIS 7.4% paid monthly; NSC 7.7% compounded yearly, paid at maturity;
PO TD 1y 6.9%, 5y 7.5%; PPF 7.1% compounded yearly; SSY 8.2%; KVP 7.5% (115 months).
SBI FD from 15 Dec 2026: 1-<2y 6.50% / seniors 7.00%; 5-10y 6.05% / seniors 7.05%. FDs compound quarterly (standard bank practice)."""
def fd(p, r, yrs, n=4): return p*(1+r/n)**(n*yrs)
L=100000
# 1. Retired parent, Rs 10 lakh for 5 years
P=1000000
scss_q=P*0.082/4; sbi_q=P*0.0705/4
print(f"E1 SCSS 10L: per quarter {scss_q:.0f}, per year {scss_q*4:.0f}, 5 years {scss_q*20:.0f}")
print(f"E1 SBI senior 5y 7.05% quarterly payout: per quarter {sbi_q:.0f}, per year {sbi_q*4:.0f}, 5 years {sbi_q*20:.0f}")
print(f"E1 gap per year {scss_q*4-sbi_q*4:.0f}, over 5 years {(scss_q-sbi_q)*20:.0f}")
# 2. MIS monthly income
for amt in (900000,1500000): print(f"E2 MIS {amt}: per month {amt*0.074/12:.0f}")
# 3. Rs 1 lakh for 5 years, money paid at maturity
nsc=L*1.077**5; sbi_g=fd(L,0.0605,5); sbi_s=fd(L,0.0705,5)
print(f"E3 NSC 1L 5y: {nsc:.0f} (interest {nsc-L:.0f}); SBI 5y general 6.05%: {sbi_g:.0f} (interest {sbi_g-L:.0f}); SBI senior 7.05%: {sbi_s:.0f}")
print(f"   NSC minus SBI general: {nsc-sbi_g:.0f}")
# 1-year: PO TD 6.9% (quarterly compounding) vs SBI 6.50%
po1=fd(L,0.069,1); sbi1=fd(L,0.065,1)
print(f"E3b 1 year 1L: PO TD {po1:.0f}, SBI {sbi1:.0f}, gap {po1-sbi1:.0f}")
# 4. PPF 1.5 lakh a year for 15 years at 7.1% (deposit at start of each year)
bal=0
for y in range(15): bal=(bal+150000)*1.071
print(f"E4 PPF 1.5L x 15y: invested {150000*15}, maturity {bal:.0f}, interest {bal-150000*15:.0f}")
# PPF rate sensitivity: if 7.1 -> 7.35 for whole term (illustration only)
b2=0
for y in range(15): b2=(b2+150000)*1.0735
print(f"   PPF at 7.35%: {b2:.0f} (+{b2-bal:.0f})")
# 5. Wait for 31 Dec? Cost of waiting 3 days on 10 lakh SCSS vs gain if rate +0.1 / +0.25
for d in (3,4): print(f"E5 cost of waiting {d} days on 10L at 8.2%: {P*0.082*d/365:.0f}")
for up in (0.001,0.0025): print(f"   +{up*100:.2f}% on 10L: {P*up:.0f} a year, {P*up*5:.0f} over 5 years")
# 6. DICGC: 12 lakh in one bank -> uninsured part
print("E6 12L in one bank: insured 5L, uninsured 7L; split over 3 banks -> 4L each, all insured")
# KVP doubling check at 7.5% compounded yearly
import math; print(f"KVP check: years to double at 7.5% yearly = {math.log(2)/math.log(1.075):.2f} (115 months = {115/12:.2f} y)")
print(f"KVP 1L doubles to 2L in 115 months")
# small finance bank example: 8.6% senior
print(f"SFB 8.60% on 5L 1y quarterly: {fd(500000,0.086,1)-500000:.0f} interest")
