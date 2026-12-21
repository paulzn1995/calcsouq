"""All worked numbers for the fraud-compensation video. Run: python3 calc.py
Rule (RBI, frauds from 1 Jan 2027): gross loss up to 50,000 -> min(85% of net loss, 25,000); net = gross - recovered."""
def pay(gross, rec=0):
    return 0 if gross > 50000 else min(round(.85*(gross-rec), 2), 25000)
print("loss where 85% reaches the cap:", round(25000/.85, 1))
for g, r in [(10000,0),(20000,0),(29412,0),(40000,0),(50000,0),(60000,0),(40000,15000)]:
    p = pay(g, r); print(f"loss {g:,} recovered {r:,} -> compensation {p:,.0f}; still lost {g-r-p:,.0f}; total back {r+p:,.0f}")
print("timing example: 30,000 taken before the report, 20,000 after -> bank bears 20,000")
print("20 payments of 499:", 20*499)
lost = {2022:48.31, 2023:201.66, 2024:764, 2025:818}
print("Kerala 2022-25 crore:", round(sum(lost.values()),2))
for t in (445.67, 455.67): print(f"2026 Jan-Oct lost {t}: total {sum(lost.values())+t:.2f}, recovered {113.83/t*100:.1f}%, per day {t/304:.2f} crore")
