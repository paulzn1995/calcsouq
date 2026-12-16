"""Every worked number in this video. Run: python3 calc.py"""
import math
P, N = 3_000_000, 240
def emi(p, r, n): i = r/1200; return p*i/(1-(1+i)**-n)
def months(p, r, e): i = r/1200; return -math.log(1-p*i/e)/math.log(1+i)
def simulate(p, r, e, lump=0, extra=0, lump_at=0, annual=0):
    """month-by-month; returns (months, total interest)"""
    i = r/1200; bal = p; tot = 0; m = 0
    if lump_at == 0: bal -= lump
    while bal > 0.005:
        m += 1; it = bal*i; tot += it; bal = bal + it - min(e+extra, bal+it)
        if m == lump_at and lump_at: bal = max(0, bal-lump)
        if annual and m % 12 == 0: bal = max(0, bal-annual)
    return m, tot
if __name__ == "__main__":
    for r in (7.75, 8.0, 8.5): print("EMI", r, round(emi(P, r, N)))
    E = emi(P, 8.5, N); E0 = emi(P, 8.0, N)
    print("Dec hike per month", round(E-E0), "EMI same -> months", round(months(P, 8.5, E0), 1))
    base = simulate(P, 8.5, E); print("base interest", base[0], round(base[1]))
    print("first EMI interest", round(P*.085/12), "principal", round(E-P*.085/12))
    for L in (100_000, 200_000, 500_000):
        a = simulate(P, 8.5, E, lump=L); print("lump", L, a[0], base[0]-a[0], "saved", round(base[1]-a[1]))
    e2 = emi(P-500_000, 8.5, N); b = simulate(P-500_000, 8.5, e2)
    print("5L, lower EMI", round(e2), round(E-e2), "saved", round(base[1]-b[1]))
    late = simulate(P, 8.5, E, lump=500_000, lump_at=120); print("5L after 10y", late[0], base[0]-late[0], "saved", round(base[1]-late[1]))
    for x in (1000, 2000, 5000):
        c = simulate(P, 8.5, E, extra=x); print("extra", x, c[0], base[0]-c[0], "saved", round(base[1]-c[1]))
    # FD comparison: one year on 5 lakh
    for fd in (6.6, 7.0, 7.5, 7.75):
        g = 500_000*((1+fd/400)**4-1); print("FD 1y", fd, round(g), [(t, round(g*(1-t/100*1.04)), round(fd*(1-t/100*1.04), 2)) for t in (0, 5, 20, 30)])
    print("loan 1y on 5L", round(500_000*((1+.085/12)**12-1)))
    # fair 20-year comparison: A prepay, then bank the EMI after the loan ends; B keep the FD rolling for 20 years
    n = simulate(P, 8.5, E, lump=500_000)[0]
    for fd in (6.6, 7.0, 7.5, 7.75, 8.5):
        for t in (0, 20):
            net = fd*(1-t/100*1.04); mq = (1+net/400)**(1/3)-1
            A = sum(E*(1+mq)**(N-m) for m in range(n+1, N+1)); B = 500_000*(1+net/400)**(N/3)
            print("20y", fd, t, "prepay", round(A), "fd", round(B), "diff", round(A-B))
