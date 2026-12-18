"""All worked numbers for the rupee video. Run: python3 calc.py"""
NOW = 92.28      # 17 Dec 2026 close (PTI)
LOW = 96.97      # lifetime low, May 2026 (Business Today); other reports 96.90
F = 100.0        # the ₹100 question
AED_PEG = 3.6725
PAVAN = 93600    # Kerala 22K, 17 Dec 2026
BRENT = 85.0     # round figure; Brent traded $83-86 on 12-16 Dec
BBL = 158.987
FEE = 30000      # example study fee in $
SEND = 500       # example monthly money in $
def r(x): return round(x)
print("recovery from low %:", round((LOW-NOW)/LOW*100,1))
print("to 100 %:", round((F/NOW-1)*100,2))
print("each ₹1 move %:", round(1/NOW*100,2))
for rate in (LOW, NOW, F):
    print(f"$500 at {rate}: ₹{SEND*rate:,.0f}")
print("monthly gain 92.28->100:", r(SEND*(F-NOW)), " yearly:", r(SEND*(F-NOW)*12))
print("monthly loss 96.97->92.28:", r(SEND*(LOW-NOW)))
print("AED now:", round(NOW/AED_PEG,2), " AED at 100:", round(F/AED_PEG,2))
print("1000 AED now:", r(1000*NOW/AED_PEG), " at 100:", r(1000*F/AED_PEG))
print("pavan at 100 (same $ price):", r(PAVAN*F/NOW), " +", r(PAVAN*F/NOW-PAVAN))
print("pavan if rupee were still at low:", r(PAVAN*LOW/NOW), " +", r(PAVAN*LOW/NOW-PAVAN))
for rate in (NOW, F):
    print(f"crude per litre at {rate}: ₹{BRENT*rate/BBL:.2f}")
print("crude diff/litre:", round(BRENT*(F-NOW)/BBL,2))
print("Brent 118 at 96.9 per litre:", round(118*96.9/BBL,2))
for rate in (NOW, F, LOW):
    print(f"fee $30,000 at {rate}: ₹{FEE*rate:,.0f}")
print("fee diff 100:", r(FEE*(F-NOW)))
print("1000 dollars now vs 100:", r(1000*NOW), r(1000*F), r(1000*(F-NOW)))
print("Brent drop 118->83.17 %:", round((118-83.17)/118*100,1))
print("reserves 785->698.6 drop $bn:", round(785-698.6,1))
