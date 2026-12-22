"""Dubai Metro: what if it stopped for one day? (Malayalam reel, 40 s). See build/explainers/PLAYBOOK.md."""
import sys, math, explainer_kit as K
from explainer_kit import *
K.setup("youtube/reels/2026-12-23-dubai-metro-stop", pad=0)
ts = K.ts
SKYC = (206, 224, 242); CONC = (186, 194, 206); ROAD = (72, 80, 96); SAND = (240, 222, 186); NAVY = (30, 62, 120)

def sky(d, y0=20, y1=700, a=255):
    d.rect(10, y0, 990, y1, fill=(222, 236, 250), r=40)
def towers(d, base, t):
    for x, w, h in ((60, 70, 170), (150, 55, 230), (225, 90, 140), (690, 70, 210), (780, 95, 150), (890, 60, 250)):
        d.rect(x, base - h, x + w, base, fill=SKYC, r=10)
        for i in range(int(h // 34) - 1): d.rect(x + 12, base - h + 20 + i * 34, x + w - 12, base - h + 32 + i * 34, fill=(226, 238, 250))
    d.poly([(455, base), (472, base - 200), (488, base - 200), (494, base - 330), (500, base - 200), (516, base - 200), (533, base)], fill=SKYC)
def train(d, x, y, lit=True, s=1.0):
    """3-car train, front on the right; (x, y) = front bottom."""
    glass = (150, 214, 255) if lit else (70, 80, 98); body = (246, 249, 253) if lit else (190, 197, 208)
    for i in range(3):
        x1 = x - i * 215 * s; x0 = x1 - 205 * s
        d.rect(x0, y - 92 * s, x1, y, fill=body, r=22 * s, outline=(140, 152, 172), width=3)
        d.rect(x0 + 4, y - 26 * s, x1 - 4, y - 15 * s, fill=BLUE if lit else (120, 130, 150))
        for j in range(4 if i else 3): d.rect(x0 + (16 + j * 46) * s, y - 76 * s, x0 + (50 + j * 46) * s, y - 40 * s, fill=glass, r=6)
        if i == 0:
            d.poly([(x - 46 * s, y - 80 * s), (x - 16 * s, y - 80 * s), (x - 5 * s, y - 40 * s), (x - 46 * s, y - 40 * s)], fill=glass)
            d.ell(x - 13 * s, y - 32 * s, 7 * s, 7 * s, fill=(255, 226, 110) if lit else (110, 116, 128))
def viaduct(d, y):
    d.rect(10, y, 990, y + 30, fill=CONC)
    for x in (150, 420, 690, 930): d.poly([(x - 46, y + 30), (x + 46, y + 30), (x + 22, y + 70), (x - 22, y + 70)], fill=(166, 175, 190)); d.rect(x - 22, y + 66, x + 22, 700, fill=(166, 175, 190))
def car(d, x, y, col, s=1.0):
    d.rect(x + 14 * s, y - 40 * s, x + 66 * s, y - 14 * s, fill=col, r=10 * s); d.rect(x, y - 24 * s, x + 84 * s, y, fill=col, r=9 * s)
    d.rect(x + 22 * s, y - 34 * s, x + 58 * s, y - 20 * s, fill=(214, 236, 252), r=4); d.ell(x + 18 * s, y, 9 * s, 9 * s, fill=INK); d.ell(x + 66 * s, y, 9 * s, 9 * s, fill=INK)
    d.ell(x + 3 * s, y - 14 * s, 5 * s, 5 * s, fill=RED)
def busi(d, x, y, w, col=GOLD, a=255):
    """bus icon, (x, y) = left bottom, w = width"""
    h = w * .42; d.rect(x, y - h, x + w, y, fill=A(col, a), r=w * .07)
    n = 5
    for i in range(n): d.rect(x + w * (.05 + i * .185), y - h * .84, x + w * (.05 + i * .185 + .15), y - h * .45, fill=A((214, 238, 255), a), r=w * .02)
    for q in (.22, .78): d.ell(x + w * q, y, w * .075, w * .075, fill=A(INK, a))
CARS = ((226, 64, 64), (52, 120, 220), (250, 250, 252), (240, 140, 40), (40, 170, 100), (150, 160, 175))

def dg_stop(d, s, t, k, u):
    sky(d); towers(d, 520, t)
    t1, t2 = ts(s, 1), ts(s, 2)
    if t < t2 - .1:
        viaduct(d, 440); d.rect(10, 610, 990, 700, fill=ROAD)
        for i in range(12): d.rect(30 + i * 84, 652, 74 + i * 84, 658, fill=(210, 216, 226))
        stop = 1.15; x = lerp(300, 800, ease(min(t, stop) / stop)); lit = t < stop
        shake = math.sin(t * 60) * 7 * max(0, 1 - (t - stop) / .4) if t > stop else 0
        train(d, x + shake, 438, lit)
        if t > stop and k == 0:
            q = pop(t, stop + .05); r = 74 * min(q, 1.1); d.ell(500, 180, r + 10, r + 10, fill=WHITE); d.ell(500, 180, r, r, fill=RED)
            if q > .5: d.rect(462, 168, 538, 192, fill=WHITE, r=6)
        if t >= t1 - .1:
            q = pop(t, t1 - .05); w = 430 * min(q, 1.04)
            d.rect(500 - w, 60, 500 + w, 316, fill=WHITE, r=44, outline=GOLD, width=6)
            if q > .7:
                v = int(counter(t, t1, t1 + 1.7, 0, 750000)); 
                v = v // 1000 * 1000
                ss = str(v); ss = (ss[:-5] + "," if len(ss) > 5 else "") + (ss[-5:-3] + "," + ss[-3:] if len(ss) > 3 else ss)
                d.text(500, 156, ss, 128, RED, ml=False); d.text(500, 262, "യാത്രകൾ · ഒരു ദിവസം", 48, INK)
            for i in range(26):  # waiting crowd appears on the road deck
                if t > t1 + i * .06: person(d, 50 + i * 36, 640 + (i % 3) * 14, 1.25, CARS[i % 6] if i % 6 != 2 else TEAL)
    else:
        # everything drops on the road
        viaduct(d, 150); train(d, 780, 148, False, .8); d.rect(10, 330, 990, 700, fill=ROAD)
        for r in range(5): 
            if r: d.rect(10, 330 + r * 74 - 2, 990, 330 + r * 74 + 2, fill=(120, 128, 144))
        n = 0
        for r in range(5):
            for c in range(9):
                t0 = t2 + ((c * 5 + r * 3) % 13) * .06; q = seg(t, t0, t0 + .35)
                if q <= 0: continue
                yy = lerp(150, 392 + r * 74, q * q); xx = 24 + c * 106 + (r % 2) * 14; n += 1
                if (r + c) % 4 == 1: busi(d, xx, yy, 98, GOLD)
                else: car(d, xx, yy, CARS[(r * 2 + c) % 6], 1.1)

def dg_bus(d, s, t, k, u):
    t1 = ts(s, 1)
    if k == 0:
        card(d, 30, 40, 970, 690)
        q = pop(t, .1); x0, y0, w = 110, 480, 780; h = 330
        d.rect(x0, y0 - h, x0 + w, y0, fill=GOLD, r=46); d.rect(x0 + 24, y0 - h + 28, x0 + w - 24, y0 - 50, fill=(236, 246, 255), r=22)
        for i in range(50):
            c, r = i % 10, i // 10; X = x0 + 68 + c * 72; Y = y0 - h + 62 + r * 47
            d.rect(X - 22, Y - 16, X + 22, Y + 18, fill=(206, 216, 230), r=8)
            if t > .35 + i * .034: person(d, X, Y + 2, .95, (BLUE, TEAL, RED, GREEN, ORANGE)[(c + r) % 5])
        for q2 in (.2, .8): d.ell(x0 + w * q2, y0, 52, 52, fill=INK); d.ell(x0 + w * q2, y0, 22, 22, fill=(200, 208, 220))
        pill(d, 500, 612, "1 ബസ് = 50 സീറ്റ്", 56, INK)
    else:
        card(d, 30, 20, 970, 700); tt = t - t1
        n = int(120 * ease(seg(tt, 0, 1.1)))
        for i in range(n): busi(d, 62 + (i % 12) * 74, 420 + (i // 12) * 30 - 30, 62, (GOLD, ORANGE, BLUE, TEAL)[(i * 7 + i // 12) % 4])
        d.rect(50, 40, 950, 350, fill=WHITE)
        v = int(counter(tt, 0, 1.2, 0, 15000)) // 100 * 100
        d.text(500, 128, f"{v:,}", 160, RED, ml=False); d.text(500, 274, "ഫുൾ ബസ് ട്രിപ്പ്", 58, INK)
        if tt > .9: d.text(500, 340, "7,50,000 ÷ 50", 34, SOFT, ml=False, kind="b")

COAST = [(860, 130), (800, 190), (735, 235), (660, 268), (590, 318), (520, 372), (440, 408), (360, 452), (270, 500)]
EXT = COAST + [(205, 545), (150, 590), (95, 640)]
def dg_map(d, s, t, k, u):
    d.rect(10, 20, 990, 700, fill=SAND, r=40)
    d.poly([(40, 24), (850, 24), (812, 80), (745, 150), (660, 190), (560, 240), (470, 300), (380, 340), (280, 390), (190, 440), (110, 500), (14, 560), (14, 60)], fill=(160, 208, 240))
    waves(d, 110, 330, 130, t, (200, 230, 250), 7); waves(d, 340, 560, 90, t + 1, (200, 230, 250), 7); waves(d, 70, 230, 330, t + 2, (200, 230, 250), 7)
    d.line(EXT, (198, 178, 140), 44)
    f_abu = 140 / 180
    pts = COAST; t1 = ts(s, 1)
    km = 140 * ease(seg(t, .3, 2.9)) if k == 0 else lerp(140, 180, ease(seg(t, t1 + .9, t1 + 2.3)))
    if k == 0: km = lerp(0, 180, ease(seg(t, .3, 2.7)))  # first sentence counts up to 180
    # road length in px: Dubai->Abu Dhabi = 140 km, tail = 40 km
    def at(kmv): return along(COAST, kmv / 140) if kmv <= 140 else along(EXT[8:], (kmv - 140) / 40)
    n = int(km / 180 * 34)
    for i in range(n, -1, -1):
        x, y = at(min(i / 34 * 180, 180)); jig = math.sin(t * 7 + i) * 2; busi(d, x - 24, y + 12 + jig, 50, (GOLD, RED, BLUE, ORANGE)[i % 4])
    for (x, y), lab, lx, ly in (((860, 130), "ദുബായ്", 850, 218), ((270, 500), "അബുദാബി", 390, 560)):
        d.ell(x, y - 46, 26, 26, fill=RED); d.poly([(x - 22, y - 34), (x + 22, y - 34), (x, y)], fill=RED); d.ell(x, y - 46, 10, 10, fill=WHITE)
        pill(d, lx, ly, lab, 40, INK)
    d.rect(590, 430, 960, 660, fill=WHITE, r=36, outline=GOLD, width=6)
    d.text(775, 520, f"{int(km)}", 120, RED, ml=False); d.text(775, 612, "കിലോമീറ്റർ", 46, INK)
    if k == 1:
        q = pop(t, t1 + 1.2)
        if q > .05:
            rr = 60 + 8 * math.sin(t * 6); d.ell(110, 632, rr * min(q, 1), rr * min(q, 1), outline=RED, width=9)
            pill(d, 345, 655, "ഇനിയും ബാക്കി!", 38, RED)

def dg_cab(d, s, t, k, u):
    t1, t2 = ts(s, 1), ts(s, 2)
    if k < 2:
        d.rect(10, 20, 990, 700, fill=(38, 50, 76), r=40)
        for i in range(7):  # tunnel lights rushing by
            z = ((t * .8 + i / 7) % 1); w = 40 + 425 * z * z; d.rect(500 - w, 330 - w * .62, 500 + w, 330 + w * .62, outline=(70, 92, 134), width=3 + 5 * z, r=30)
        # train front
        d.rect(240, 90, 760, 650, fill=(244, 248, 252), r=110); d.rect(285, 140, 715, 430, fill=(150, 214, 255), r=60)
        d.rect(240, 500, 760, 530, fill=BLUE); d.ell(320, 580, 34, 34, fill=(255, 232, 130)); d.ell(680, 580, 34, 34, fill=(255, 232, 130))
        # empty seat seen through the windscreen
        d.rect(440, 210, 560, 370, fill=(72, 88, 118), r=26); d.rect(415, 340, 585, 395, fill=(72, 88, 118), r=20)
        d.rect(285, 395, 715, 430, fill=(210, 220, 232), r=16)
        if k == 0:
            q = pop(t, .15); d.text(500, 290, "?", 190 * max(.05, min(q, 1.1)), GOLD2, ml=False)
        else:
            q = pop(t, t1 + 1.6)
            for i in range(9):
                if t > t1 + .1 + i * .13:
                    sd = -1 if i % 2 else 1; person(d, 500 + sd * (300 + (i // 2) * 42), 560 + (i % 3) * 20, 2.0, (GOLD, TEAL, ORANGE, GREEN)[i % 4])
            if q > .05:
                cross(d, 500, 290, 2.6 * min(q, 1.1), RED); pill(d, 500, 60 + 34, "ഡ്രൈവർ ഇല്ല!", 58, RED)
    else:
        tt = t - t2; card(d, 20, 20, 980, 700, fill=(28, 40, 66))
        for i in range(6):
            x0 = 70 + (i % 3) * 295; y0 = 60 + (i // 3) * 160; on = tt > i * .1
            d.rect(x0, y0, x0 + 270, y0 + 140, fill=(16, 26, 46), r=16, outline=(90, 170, 230) if on else (60, 74, 104), width=4)
            if not on: continue
            if i % 3 == 0:
                d.line([(x0 + 24, y0 + 70), (x0 + 246, y0 + 70)], (70, 100, 150), 8); fx = ((t * .35 + i * .2) % 1); d.rect(x0 + 24 + fx * 180, y0 + 56, x0 + 66 + fx * 180, y0 + 84, fill=GOLD2, r=8)
            elif i % 3 == 1:
                for j in range(6): hh = 20 + 70 * abs(math.sin(t * 1.6 + j + i)); d.rect(x0 + 28 + j * 37, y0 + 122 - hh, x0 + 52 + j * 37, y0 + 122, fill=(60, 200, 170), r=5)
            else:
                d.ell(x0 + 135, y0 + 70, 48, 48, outline=(90, 170, 230), width=5); a = t * 3; d.line([(x0 + 135, y0 + 70), (x0 + 135 + math.cos(a) * 44, y0 + 70 + math.sin(a) * 44)], (120, 240, 200), 6)
        for x in (300, 500, 700): 
            d.line([(x, 385), (x, 520)], (60, 84, 128), 6); flow_dots(d, [(x, 385), (x, 520)], t, 3, .9, 9, GOLD2)
        d.rect(40, 612, 960, 628, fill=CONC); train(d, 330 + 560 * ease(seg(tt, .2, 2.6)), 610, True, .95)
        pill(d, 500, 440, "കമ്പ്യൂട്ടർ + കൺട്രോൾ റൂം", 48, GOLD2, INK)
K.DG.update(stop=dg_stop, bus=dg_bus, map=dg_map, cab=dg_cab)
if __name__ == "__main__": K.main(sys.argv[1:])
