"""All numbers in the ITR 31-December video. Run: python3 calc.py > calc_output.txt
Rules (sources.md): new regime FY 2025-26 slabs 0-4L nil, 4-8L 5%, 8-12L 10%, 12-16L 15%, 16-20L 20%, 20-24L 25%, >24L 30%;
87A rebate up to Rs 60,000 when total income <= Rs 12 lakh; salary standard deduction Rs 75,000; 4% cess.
TDS on FD interest 10% with PAN; threshold Rs 1 lakh a year per bank for seniors, Rs 50,000 others (from 1 Apr 2025).
Late fee 234F: Rs 1,000 if total income <= 5 lakh, else Rs 5,000. 234A interest 1% a month or part on unpaid tax.
Revised return 1 Jan-31 Mar 2027: fee Rs 1,000 / Rs 5,000 (234I). ITR-U: extra 25%..70% of tax+interest; no refund."""
SL=[(400000,0),(800000,.05),(1200000,.10),(1600000,.15),(2000000,.20),(2400000,.25),(10**12,.30)]
def tax_new(ti):
    t=0; lo=0
    for hi,r in SL:
        if ti>lo: t+=(min(ti,hi)-lo)*r
        lo=hi
    if ti<=1200000: t=0                      # 87A rebate (max 60,000 = tax at 12 lakh)
    else: t=min(t, ti-1200000)               # marginal relief just above 12 lakh
    return round(t*1.04)
def fee(ti): return 1000 if ti<=500000 else 5000
print("check: tax at 12L =", tax_new(1200000), " at 12.75L =", tax_new(1275000), " at 13.25L =", tax_new(1325000))

# Example 1: retired mother, FD interest Rs 3,00,000 at one bank (senior threshold 1 lakh crossed)
fd=300000; tds=round(fd*0.10); ti=fd; tax=tax_new(ti)
print(f"E1 Amma: FD interest {fd}, TDS {tds}, total income {ti}, tax {tax}, refund {tds-tax}, max late fee {fee(ti)}, refund after max fee {tds-tax-fee(ti)}")
# Example 2: salaried, salary 10 lakh + FD interest 4 lakh (under 60), employer deducted nothing (taxable salary under 12 lakh)
sal=1000000; fd2=400000; tds2=round(fd2*0.10); ti2=sal-75000+fd2; tax2=tax_new(ti2); due=tax2-tds2
emp_ti=sal-75000; print(f"E2: employer view taxable {emp_ti} -> tax {tax_new(emp_ti)}")
months=5  # due date 31 Jul 2026 -> filed in Dec 2026: Aug, Sep, Oct, Nov, Dec
i234a=round(due*0.01*months)
print(f"E2 Rajesh: total income {ti2}, tax {tax2}, FD TDS {tds2}, still due {due}, 234A for {months} months {i234a}, late fee {fee(ti2)}, total by 31 Dec ~ {due+i234a+fee(ti2)} (+ any advance-tax interest)")
for p in (.25,.50,.60,.70): print(f"   ITR-U extra {p:.0%} of tax due {due}: {round(due*p)}")
# Example 3: revised return: already filed, income above 5 lakh, forgot something; fee depends on date
print("E3 revised: by 31 Dec fee 0; 1 Jan - 31 Mar 2027 fee", fee(1325000), "(income > 5 lakh) or", fee(450000), "(income <= 5 lakh), plus any extra tax")
import datetime as dt; print("days from 25 Dec to 31 Dec inclusive:", (dt.date(2026,12,31)-dt.date(2026,12,25)).days+1)
