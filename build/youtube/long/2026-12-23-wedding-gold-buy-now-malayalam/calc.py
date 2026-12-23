"""All numbers in the wedding-gold video. Run: python3 calc.py > calc_output.txt"""
rec_pavan, rec_gram = 131160, 16395      # Kerala record, 29 Jan 2026 (Kerala Kaumudi; Onmanorama ">1.31 lakh")
now_pavan, now_gram = 92320, 11540       # 22 Dec 2026, AKGSMA via Honesty News / Malayalam TV9
yr_start = 99640                         # 31 Dec 2025 (Dhanam)
w_rec, w_now = 5594.82, 3607.56          # spot $/oz: 29 Jan record (Reuters via Onmanorama), 22 Dec (USAGOLD)
print("pavan below record:", rec_pavan-now_pavan, f"{(now_pavan/rec_pavan-1)*100:.1f}%")
print("vs 31 Dec 2025:", now_pavan-yr_start, f"{(now_pavan/yr_start-1)*100:.1f}%")
print("world fall:", f"{(w_now/w_rec-1)*100:.1f}%")
print("check pavan = 8 g:", now_gram*8, rec_gram*8)
P=10; g=8*P
metal_now, metal_rec = now_gram*g, rec_gram*g
print("10 pavan metal now/record/diff:", metal_now, metal_rec, metal_rec-metal_now)
mk=0.10; making=round(metal_now*mk); sub=metal_now+making; gst=round(sub*0.03); print("bill: metal",metal_now,"making10%",making,"subtotal",sub,"GST3%",gst,"total",sub+gst)
for mkp in (0.05,0.15):
    m=round(metal_now*mkp); print(f" making {mkp:.0%}: {m}, total {round((metal_now+m)*1.03)}")
print("WGC scenarios on 10-pavan metal:")
for s in (-0.15,-0.10,-0.05,0.05,0.10,0.20):
    print(f" {s:+.0%}: {round(metal_now*(1+s))}  diff {round(metal_now*s):+}  pavan {round(now_pavan*(1+s))}")
print("Split 3 parts (today, +1 month, +2 months), price moving in a straight line to end level:")
for end in (-0.10,0.20,0.05):
    path=[0,end/2,end]; split=sum(metal_now/3*(1+p) for p in path)
    print(f" end {end:+.0%}: all now {metal_now}, split {round(split)}, all at end {round(metal_now*(1+end))}")
# old gold exchange: 5 pavan old gold at today's price
old=5*now_pavan; print("old 5 pavan at today's rate:", old, "at record:", 5*rec_pavan)
print("net needed if exchange 5 old + buy 10 new (metal only): now", metal_now-old, "record", metal_rec-5*rec_pavan)
