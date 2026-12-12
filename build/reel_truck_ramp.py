"""Simple animated explainer reel (1080x1920): "Runaway truck ramps" (Malayalam). Paulson picked this topic 12 Dec 2026.
Original script and drawings (inspired by a trending English explainer on the subject; no footage reused).
Usage: python3 reel_truck_ramp.py R1 R2 ... | --frame R3 6 out.png | --sheet out.jpg | --segments | --gaps | --overlay out.png
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, pill, arrow, along, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE
from reel_fx import seg, ease, back, lerp
K.setup("youtube/reels/2026-12-13-truck-ramp", pad=1.8)
ROAD = (70, 76, 90); GRAVEL = (196, 170, 128); GRAVEL2 = (160, 132, 92); CAB = (226, 64, 64); BOX = (240, 244, 250); DARK = (36, 40, 52)
SKY = (226, 238, 250); HILL = (150, 196, 150)

# ------------------------------------------------------------------ drawing helpers ---------------------------------------
from PIL import Image as _I
_kpill = K.pill
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    """Like K.pill, but a fading pill is blended over what is below (ImageDraw would replace the pixels and punch a hole)."""
    if a <= 3: return
    if a >= 252: return _kpill(d, x, y, txt, size, bg, fg, 255, ml)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); _kpill(K.D2(lay), x, y, txt, size, bg, fg, 255, ml)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a / 255))); base.alpha_composite(lay)
def lorry(d, x, y, s=1.0, ang=0.0, a=255, sink=0.0, spin=0.0, smoke=0.0, t=0.0, face=1):
    """Generic lorry (no brand). (x, y) = ground point under the middle; ang in radians (positive = nose down when face=1);
    sink: how far the wheels are buried (0..1 of wheel radius*1.4). face=1 drives right, -1 drives left."""
    ca, sa = math.cos(ang), math.sin(ang)
    def Q(px, py):  # local coords: px forward, py down (screen); rotated by ang around the ground point
        px *= face * s; py *= s
        rx = px * ca - py * sa * face
        ry = px * sa * face + py * ca
        return (x + rx, y + ry)
    dy = sink * 34
    def rect(x0, y0, x1, y1, col):
        d.poly([Q(x0, y0 + dy), Q(x1, y0 + dy), Q(x1, y1 + dy), Q(x0, y1 + dy)], fill=A(col, a))
    # shadow
    d.poly([Q(-150, 2), Q(150, 2), Q(150, 10), Q(-150, 10)], fill=A((0, 0, 0), a * .12))
    rect(-150, -150, 60, -40, BOX)                       # cargo box
    d.line([Q(-150, -150 + dy), Q(60, -150 + dy), Q(60, -40 + dy), Q(-150, -40 + dy), Q(-150, -150 + dy)], A((190, 198, 212), a), 4 * s)
    rect(66, -118, 150, -40, CAB)                        # cab
    d.poly([Q(100, -112 + dy), Q(140, -112 + dy), Q(148, -76 + dy), Q(100, -76 + dy)], fill=A((180, 220, 245), a))  # window
    rect(-150, -42, 150, -30, DARK)                      # chassis
    for wx in (-105, -60, 110):                          # wheels
        cx, cy = Q(wx, -24 + dy)
        d.ell(cx, cy, 26 * s, 26 * s, fill=A((30, 30, 36), a)); d.ell(cx, cy, 11 * s, 11 * s, fill=A((170, 176, 188), a))
        for i in range(3):
            an = spin + i * 2.094; d.line([(cx, cy), (cx + math.cos(an) * 10 * s, cy + math.sin(an) * 10 * s)], A((90, 96, 108), a), 3 * s)
    if smoke > 0:
        for i in range(6):
            f = ((t * .9) + i / 6) % 1; cx, cy = Q(-80 + i * 30, -30 + dy)
            d.ell(cx - f * 60 * face, cy - f * 90, (12 + f * 30) * s, (12 + f * 30) * s, fill=A((150, 150, 158), a * smoke * (1 - f) * .7))

def gravel_dots(d, x0, y0, x1, y1, seed=1, a=255, n=None, r0=7, r1=12, round_=True):
    rnd = random.Random(seed); n = n or int((x1 - x0) * (y1 - y0) / 260)
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); r = rnd.uniform(r0, r1); c = GRAVEL if rnd.random() > .4 else GRAVEL2
        if round_: d.ell(x, y, r, r * .85, fill=A(c, a))
        else:
            k = rnd.randint(3, 5); ph = rnd.random() * 6
            d.poly([(x + math.cos(ph + j * 6.283 / k) * r * rnd.uniform(.8, 1.3), y + math.sin(ph + j * 6.283 / k) * r * rnd.uniform(.8, 1.3)) for j in range(k)], fill=A(c, a))

def speed_lines(d, x, y, t, a=255, n=4, face=1):
    for i in range(n):
        f = ((t * 2.2) + i / n) % 1; yy = y - 40 - i * 30
        d.line([(x - face * (60 + f * 120), yy), (x - face * (140 + f * 120), yy)], A(SOFT, a * (1 - f)), 6)

def thermo(d, x, y, v, a=255):
    """Thermometer, v 0..1."""
    d.rect(x - 18, y - 160, x + 18, y + 20, fill=A(WHITE, a), r=18, outline=A(INK, a), width=4)
    col = (int(lerp(240, 226, v)), int(lerp(170, 50, v)), int(lerp(40, 40, v)))
    d.rect(x - 9, y - 10 - 140 * v, x + 9, y + 10, fill=A(col, a), r=9); d.ell(x, y + 34, 30, 30, fill=A(col, a), outline=A(INK, a), width=4)

def wheel_disc(d, x, y, r, heat, clamp, a=255, spin=0.0):
    col = (int(lerp(150, 240, heat)), int(lerp(156, 80, heat)), int(lerp(168, 40, heat)))
    if heat > .4: d.ell(x, y, r * 1.25, r * 1.25, fill=A((255, 120, 40), a * .35 * (heat - .4) / .6))
    d.ell(x, y, r, r, fill=A(col, a), outline=A(INK, a), width=5); d.ell(x, y, r * .3, r * .3, fill=A((90, 96, 108), a))
    for i in range(6):
        an = spin + i * 1.047; d.ell(x + math.cos(an) * r * .62, y + math.sin(an) * r * .62, r * .07, r * .07, fill=A((90, 96, 108), a))
    g = 22 * (1 - clamp)  # brake caliper pads above the disc
    d.rect(x - 50, y - r - 52 - g, x + 50, y - r - 14 - g, fill=A(DARK, a), r=10)
    d.rect(x - 40, y - r - 16 - g, x + 40, y - r + 2 - g * .3, fill=A(ORANGE, a), r=6)

def meter(d, x, y, v, label, a=255, col=GREEN):
    d.rect(x - 160, y - 24, x + 160, y + 24, fill=A((226, 230, 238), a), r=24)
    d.rect(x - 160, y - 24, x - 160 + 320 * max(.06, v), y + 24, fill=A(col, a), r=24)
    d.text(x, y - 60, label, 40, A(INK, a))

def bike(d, x, y, s=1.0, a=255, sink=0.0):
    dy = sink * 20 * s
    for wx in (-50, 50): d.ell(x + wx * s, y - 30 * s + dy, 30 * s, 30 * s, outline=A(INK, a), width=6 * s)
    d.line([(x - 50 * s, y - 30 * s + dy), (x - 10 * s, y - 80 * s + dy), (x + 30 * s, y - 80 * s + dy), (x + 50 * s, y - 30 * s + dy)], A(BLUE, a), 7 * s)
    d.line([(x - 10 * s, y - 80 * s + dy), (x, y - 30 * s + dy), (x - 50 * s, y - 30 * s + dy)], A(BLUE, a), 7 * s)
    d.line([(x + 30 * s, y - 80 * s + dy), (x + 24 * s, y - 104 * s + dy)], A(INK, a), 6 * s)

def tow(d, x, y, s=1.0, a=255, face=-1):
    d.poly([(x - 90 * s * face, y - 10 * s), (x + 60 * s * face, y - 10 * s), (x + 60 * s * face, y - 80 * s), (x - 30 * s * face, y - 80 * s), (x - 50 * s * face, y - 50 * s), (x - 90 * s * face, y - 50 * s)], fill=A(ORANGE, a))
    d.rect(min(x + 10 * s * face, x + 50 * s * face), y - 72 * s, max(x + 10 * s * face, x + 50 * s * face), y - 46 * s, fill=A((180, 220, 245), a), r=6)
    for wx in (-60, 30): d.ell(x + wx * s * face, y - 8 * s, 20 * s, 20 * s, fill=A((30, 30, 36), a))
    d.line([(x - 90 * s * face, y - 50 * s), (x - 130 * s * face, y - 110 * s)], A(DARK, a), 8 * s)

# ------------------------------------------------------------------ scenes ---------------------------------------------
def slope_y(x): return 150 + (x - 0) * .42   # downhill road surface (left high, right low)

def dg_hook(d, s, t, k, u):
    t1 = K.ts(s, 1)
    d.poly([(0, 720), (0, slope_y(0)), (1000, slope_y(1000)), (1000, 720)], fill=A((214, 222, 232), 255))
    d.line([(0, slope_y(0)), (1000, slope_y(1000))], A(ROAD, 255), 28)
    for i in range(8):  # moving lane marks
        x = (i * 140 - t * 260) % 1120 - 60; d.line([(x, slope_y(x) - 1), (x + 50, slope_y(x + 50) - 1)], A(WHITE, 255), 5)
    ang = math.atan(.42)
    if k == 0:
        f = ease(seg(t, .1, 3.2)); x = lerp(160, 520, f); y = slope_y(x) - 14
        lorry(d, x, y, .9, ang, spin=t * 9, smoke=seg(t, 1.6, 2.6), t=t)
        speed_lines(d, x - 60, y, t)
        q = pop(t, 1.9)
        if q > .02:
            a = 255 * min(q, 1); d.ell(820, 150, 92, 92, fill=A(RED, a)); d.ell(820, 150, 76, 76, fill=A(WHITE, a))
            d.text(820, 150, "!", 110, A(RED, a), ml=False, kind="b"); pill(d, 820, 300, "ബ്രേക്ക് പോയി!", 46, RED, a=a)
        if t > 3.6: d.text(300, 640, "ഇനി എന്ത്?", 60, A(INK, 255 * fade(t, 3.6)))
    else:
        tt = t - t1
        # escape lane branching up to the right side, with gravel
        e = ease(seg(tt, 0, 1.2))
        bx0, by0 = 430, slope_y(430)
        lane = [(bx0, by0), (bx0 + 520 * e, by0 - 190 * e)]
        d.line(lane, A(GRAVEL2, 255), 60)
        d.line(lane, A(GRAVEL, 255), 46)
        if e > .9: gravel_dots(d, 470, by0 - 170, 940, by0 - 10, seed=3, a=255 * fade(tt, 1.1), n=60, r0=4, r1=7)
        f = ease(seg(tt, 1.0, 3.6))
        if f < .35: x = lerp(250, bx0, f / .35); y = slope_y(x) - 14; an = ang
        else:
            g = (f - .35) / .65; x = bx0 + 420 * ease(g) * (1 - .25 * g); y = by0 - 14 - (x - bx0) * 190 / 520; an = -math.atan(190 / 520)
        lorry(d, x, y, .9, an, spin=t * 9 * (1 - f), sink=max(0, (f - .45) * 1.2), smoke=.6 * (1 - f), t=t)
        pill(d, 300, 640, "ചരൽ വഴി = രക്ഷ", 50, GREEN, a=255 * fade(tt, 1.4))

def dg_heat(d, s, t, k, u):
    t1 = K.ts(s, 1)
    heat = ease(seg(t, 1.0, t1 + .5)); clamp = .5 + .5 * math.sin(t * 2.2) ** 2 if k == 0 else 1
    wheel_disc(d, 300, 400, 170, heat, clamp, spin=t * (4 if k == 0 else 3))
    thermo(d, 620, 420, heat)
    q = pop(t, .3)
    if q > .02 and k == 0:
        a = 255 * min(q, 1)
        d.rect(700, 120, 980, 210, fill=A(WHITE, a), r=30); d.text(840, 166, "വേഗം", 44, A(BLUE, a))
        arrow(d, (840, 220), (840, 300), ORANGE, 12, a)
        d.rect(700, 310, 980, 400, fill=A(WHITE, a), r=30); d.text(840, 356, "ചൂട്", 44, A(RED, a))
    if heat > .55:
        for i in range(5):  # heat shimmer
            f = ((t * .8) + i / 5) % 1; x = 220 + i * 40
            d.line([(x, 200 - f * 120), (x + 10, 180 - f * 120), (x, 160 - f * 120)], A((255, 120, 40), 200 * (1 - f)), 5)
    if k >= 1:
        tt = t - t1; g = 1 - .82 * ease(seg(tt, .2, 2.6))
        meter(d, 840, 560, g, "പിടുത്തം", col=GREEN if g > .5 else RED)
        q2 = pop(tt, 3.0)
        if q2 > .02: pill(d, 500, 670, "ചവിട്ടിയാലും നിൽക്കില്ല!", 46, RED, a=255 * min(q2, 1))
    elif t > 4.0: pill(d, 300, 670, "ചുട്ടുപഴുത്ത ബ്രേക്ക്", 44, ORANGE, a=255 * fade(t, 4.0))

def dg_ramp(d, s, t, k, u):
    t1, t2 = K.ts(s, 1), K.ts(s, 2)
    gy = 330  # ground level
    if k < 2:
        d.rect(0, gy, 1000, 720, fill=A((214, 222, 232), 255))
        d.rect(0, gy - 6, 300, gy + 22, fill=A(ROAD, 255))                     # road
        bed = ease(seg(t, .5, 2.2)); d.rect(300, gy, 300 + 680 * bed, gy + 230, fill=A((232, 214, 176), 255))
        if bed > .1: gravel_dots(d, 305, gy + 6, 300 + 680 * bed - 6, gy + 224, seed=7, n=int(240 * bed))
        q = pop(t, K.sstart(s, 0) + 3.2)
        if q > .02:  # depth ruler
            a = 255 * min(q, 1); d.line([(960, gy), (960, gy + 230)], A(RED, a), 8); d.line([(940, gy), (980, gy)], A(RED, a), 8); d.line([(940, gy + 230), (980, gy + 230)], A(RED, a), 8)
            pill(d, 690, gy + 300, "ഏകദേശം 1 മീറ്റർ ആഴം", 42, RED, a=a)
        if k == 0: pill(d, 640, 120, "എസ്കേപ്പ് റാമ്പ്", 52, INK, a=255 * fade(t, .4))
        if k == 1:
            tt = t - t1; f = ease(seg(tt, .2, 4.0), ) if False else 1 - (1 - seg(tt, .2, 4.2)) ** 2.2
            x = lerp(120, 700, f); sink = max(0, min(1.6, (x - 330) / 200))
            lorry(d, x, gy - 4, .95, 0, spin=t * 10 * (1 - f), sink=sink)
            if x > 330:  # gravel spray
                for i in range(10):
                    r = random.Random(i + int(t * 6)); gx = x + 140 + r.uniform(-20, 30); gyy = gy - r.uniform(10, 80) * (1 - f)
                    d.ell(gx, gyy, 7, 6, fill=A(GRAVEL2, 230 * (1 - f)))
            v = int(80 * (1 - f)); d.rect(40, 40, 330, 160, fill=A(WHITE, 255), r=30)
            d.text(185, 104, f"{v} km/h", 56, RED if v > 5 else GREEN, ml=False, kind="b")
            if f > .97: pill(d, 640, 120, "നിന്നു!", 56, GREEN, a=255 * fade(tt, 4.2))
    else:  # bicycle on beach sand comparison
        tt = t - t2
        d.rect(0, 420, 1000, 720, fill=A((240, 222, 170), 255))
        waves = [(x, 380 + math.sin(x / 50 + t * 2) * 10) for x in range(0, 1001, 20)]
        d.poly(waves + [(1000, 300), (0, 300)], fill=A((120, 190, 230), 255)); d.rect(0, 0, 1000, 300, fill=A(SKY, 255))
        rnd = random.Random(5)
        for _ in range(120): d.ell(rnd.uniform(0, 1000), rnd.uniform(430, 720), 3, 2, fill=A((210, 186, 130), 255))
        f = ease(seg(tt, .3, 2.6)); bike(d, lerp(250, 520, f), 520, 1.6, sink=min(1, f * 1.4))
        d.ell(780, 120, 60, 60, fill=A(GOLD2, 255))
        pill(d, 500, 650, "പൂഴിമണലിൽ സൈക്കിൾ!", 48, BLUE, a=255 * fade(tt, .6))

def dg_stones(d, s, t, k, u):
    t1 = K.ts(s, 1)
    for i, (x, ok) in enumerate(((260, False), (740, True))):
        q = pop(t, 1.2 + i * 1.8); a = 255 * min(q, 1)
        if q <= .02: continue
        card(d, x - 220, 60, x + 220, 520, a)
        if k == 0 or True:
            # stone pile
            if k >= 1:  # wheel test
                tt = t - t1 - (0 if not ok else 2.6); sink = 0 if not ok else ease(seg(tt, .3, 2.0))
                yb = 470 - (0 if not ok else 0)
                gravel_dots(d, x - 200, 300, x + 200, 500, seed=11 + i, a=a, n=120, r0=10, r1=15, round_=ok)
                wy = 260 + sink * 120; jig = math.sin(t * 20) * 3 * (sink > 0 and sink < 1)
                d.ell(x + jig, wy, 70, 70, fill=A((30, 30, 36), a)); d.ell(x + jig, wy, 28, 28, fill=A((170, 176, 188), a))
                arrow(d, (x, 175), (x, max(wy - 80, 200)), DARK, 10, a)
                if not ok and tt > .6: d.text(x, 560, "ഉറച്ചു, താഴില്ല", 40, A(RED, a))
                if ok and tt > 1.6: d.text(x, 560, "മുങ്ങിപ്പോകും", 40, A(GREEN, a))
            else:
                gravel_dots(d, x - 200, 230, x + 200, 500, seed=11 + i, a=a, n=170, r0=11, r1=17, round_=ok)
        d.text(x - 30, 132, "ഉരുളൻ കല്ല്" if ok else "മെറ്റൽ", 50, A(INK, a))
        if ok: check(d, x + 175, 132, .7 * min(q, 1.1))
        else: cross(d, x + 175, 132, .7 * min(q, 1.1))
    if k == 0 and t > 4.6: pill(d, 500, 650, "ഗോലി പോലെ ഉരുളും", 48, GOLD, fg=INK, a=255 * fade(t, 4.6))

def dg_wall(d, s, t, k, u):
    t1 = K.ts(s, 1)
    gy = 360
    if k == 0:
        d.rect(0, gy, 1000, 720, fill=A((214, 222, 232), 255)); d.rect(0, gy - 6, 1000, gy + 22, fill=A(ROAD, 255))
        d.rect(820, gy - 230, 900, gy, fill=A((150, 110, 90), 255))
        for r in range(6):
            for c in range(2): d.rect(822 + c * 40 + (r % 2) * 20 - 10, gy - 228 + r * 38, 858 + c * 40 + (r % 2) * 20 - 10, gy - 194 + r * 38, outline=A((110, 80, 66), 255), width=3)
        f = seg(t, .2, 1.3); x = lerp(150, 660, f ** 1.4)
        lorry(d, x, gy - 4, .95, -.06 if f >= 1 and t < 1.6 else 0, spin=t * 12 * (1 - (f >= 1)))
        if f >= 1:
            q = pop(t, 1.3); a = 255 * max(0, 1 - seg(t, 1.6, 2.8))
            for i in range(10):
                an = i * .628; d.line([(800, gy - 120), (800 + math.cos(an) * 120 * q, gy - 120 + math.sin(an) * 120 * q)], A(GOLD, a), 10)
            pill(d, 500, 120, "ഒറ്റനിമിഷം കൊണ്ട് നിൽക്കും", 46, RED, a=255 * fade(t, 1.6))
            if t > 3.4: cross(d, 500, 560, 1.4 * min(pop(t, 3.4), 1.1))
    else:
        tt = t - t1
        d.rect(0, gy, 1000, 720, fill=A((214, 222, 232), 255)); d.rect(0, gy - 6, 260, gy + 22, fill=A(ROAD, 255))
        d.rect(260, gy, 1000, gy + 200, fill=A((232, 214, 176), 255)); gravel_dots(d, 265, gy + 6, 995, gy + 194, seed=9, n=200)
        # speed graphs: wall vs gravel
        gx0, gy0 = 60, 60; d.rect(gx0, gy0, gx0 + 380, gy0 + 200, fill=A(WHITE, 255), r=24)
        d.line([(gx0 + 30, gy0 + 40), (gx0 + 120, gy0 + 40), (gx0 + 128, gy0 + 170)], A(RED, 255), 7)
        e = ease(seg(tt, .3, 3.0)); pts = [(gx0 + 30 + i * 3.3, gy0 + 40 + 130 * (i / 100) ** .8) for i in range(int(100 * e) + 1)]
        if len(pts) > 1: d.line(pts, A(GREEN, 255), 7)
        d.text(gx0 + 300, gy0 + 60, "മതിൽ", 32, RED); d.text(gx0 + 300, gy0 + 130, "ചരൽ", 32, GREEN)
        x = lerp(380, 640, ease(seg(tt, 0, 2.6)))
        if tt > 4.2: x = lerp(640, 470, ease(seg(tt, 4.6, 7.0)))
        lorry(d, x, gy - 4, .95, 0, sink=1.3 if tt < 4.6 else 1.3 * (1 - seg(tt, 4.6, 7.0)) + .1)
        q = pop(tt, 3.6)
        if q > .02:
            a = 255 * min(q, 1); tx = lerp(1100, 330, ease(seg(tt, 3.6, 4.6))) - (640 - x) * (tt > 4.6)
            tow(d, tx, gy - 4, 1.2, a)
            d.line([(tx + 130 * 1.2 * -1 * -1 - 260, gy - 135), (x - 140, gy - 70)], A(INK, a), 5) if False else d.line([(tx + 156, gy - 136), (x - 135, gy - 58)], A(INK, a), 5)
            pill(d, 700, 640, "റിക്കവറി വണ്ടി വലിച്ചെടുക്കും", 42, ORANGE, a=255 * fade(tt, 4.4))

def dg_tip(d, s, t, k, u):
    t1 = K.ts(s, 1)
    if k == 0:
        # a ghat road: zig-zag hairpins with an escape lane sign
        d.rect(0, 0, 1000, 720, fill=A((206, 228, 206), 255))
        pts = [(120, 80), (860, 160), (160, 300), (860, 420), (200, 600)]
        e = ease(seg(t, .2, 2.2)); d.line([along(pts, i / 60 * e) for i in range(61)], A(ROAD, 255), 34)
        q = pop(t, 2.0)
        if q > .02:
            a = 255 * min(q, 1); d.line([(860, 420), (980, 330)], A(GRAVEL2, a), 40); d.line([(860, 420), (980, 330)], A(GRAVEL, a), 28)
            d.rect(640, 240, 940, 320, fill=A((20, 120, 70), a), r=12); d.text(790, 280, "ESCAPE RAMP", 34, A(WHITE, a), ml=False, kind="b")
        q2 = pop(t, 3.6)
        if q2 > .02:
            a = 255 * min(q2, 1); x, y = 300, 470
            d.ell(x, y - 60, 46, 46, fill=A(RED, a)); d.poly([(x - 40, y - 40), (x + 40, y - 40), (x, y + 20)], fill=A(RED, a)); d.ell(x, y - 60, 18, 18, fill=A(WHITE, a))
            pill(d, 300, 640, "പൂനെ · കട്രജ് ഇറക്കം", 44, INK, a=a)
        if t > 5.2: pill(d, 720, 640, "NHAI നിർദ്ദേശം", 40, BLUE, a=255 * fade(t, 5.2), ml=True)
    else:
        tt = t - t1
        # gear knob: N crossed, low gear ticked
        card(d, 60, 60, 520, 620)
        d.text(290, 120, "ഗിയർ", 48, INK)
        for i, (lab, x, y) in enumerate((("1", 170, 230), ("2", 170, 470), ("3", 290, 230), ("4", 290, 470), ("N", 410, 350))):
            d.ell(x, y, 44, 44, fill=A((226, 230, 238), 255)); d.text(x, y, lab, 44, INK, ml=False, kind="b")
        d.line([(170, 230), (170, 470)], A(GREY, 255), 8); d.line([(290, 230), (290, 470)], A(GREY, 255), 8); d.line([(170, 350), (410, 350)], A(GREY, 255), 8)
        q = pop(tt, .3)
        if q > .02: cross(d, 410, 350, 1.0 * min(q, 1.1)); d.text(410, 430, "ന്യൂട്രൽ", 34, A(RED, 255 * min(q, 1)))
        q2 = pop(tt, 2.2)
        if q2 > .02:
            a = 255 * min(q2, 1); f = ease(seg(tt, 2.2, 3.0)); kx, ky = lerp(410, 170, f), lerp(350, 470, f)
            d.ell(kx, ky, 54, 54, fill=A(INK, a)); d.ell(kx - 14, ky - 14, 14, 14, fill=A((110, 118, 136), a))
            if f >= 1: d.ell(170, 470, 70, 70, outline=A(GREEN, a), width=8)
        q3 = pop(tt, 3.4)
        if q3 > .02:
            a = 255 * min(q3, 1)
            gx, gy = 760, 300; K.gear(d, gx, gy, 90, t * 1.5, (120, 128, 146)); K.gear(d, gx + 120, gy + 110, 60, -t * 2.2, (150, 158, 176))
            pill(d, 760, 520, "എഞ്ചിൻ ബ്രേക്ക്", 42, GREEN, a=a)
            pill(d, 760, 620, "ചെറിയ ഗിയർ", 42, INK, a=a)

K.DG.update(hook=dg_hook, heat=dg_heat, ramp=dg_ramp, stones=dg_stones, wall=dg_wall, tip=dg_tip)

# ------------------------------------------------------------------ cover overlay (photo is composited elsewhere) ---------
def overlay(path, src_w=1376, src_h=768, focus=(.55, .5), ring=(.5, .78), ring_r=110, zoom=1.0):
    """Everything K.photo_cover draws on top of the photo, as a transparent PNG (same geometry), so the photo part can be
    composited where the still lives (the ElevenLabs sandbox) when the still can't be downloaded here."""
    from PIL import Image
    c = K.COVER; W, H = K.W, K.H
    side = int(min(src_w, src_h) / zoom); cx, cy = focus[0] * src_w, focus[1] * src_h
    x0 = int(min(max(cx - side / 2, 0), src_w - side)); y0 = int(min(max(cy - side / 2, 0), src_h - side))
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = K.D2(lay)
    d.rect(40, 620, 1040, 1620, outline=(255, 214, 102, 255), r=46, width=6)
    if ring:
        rx = 40 + (ring[0] * src_w - x0) / side * 1000; ry = 620 + (ring[1] * src_h - y0) / side * 1000
        d.ell(rx, ry, ring_r, ring_r, outline=GOLD2 + (255,), width=12)
        ax, ay = rx + ring_r * 1.9, ry - ring_r * 1.9; arrow(d, (ax + 120, ay - 120), (rx + ring_r * .8, ry - ring_r * .8), (255, 220, 40), 18)
    d.rect(40, 280, 1040, 560, fill=(226, 46, 46), r=46)
    for txt, y, col in ((c["l1"], 362, WHITE), (c["l2"], 475, GOLD2)):
        size = 104
        while d.tlen(txt, size) > 920: size -= 4
        d.text(540, y, txt, size, col)
    d.text(540, 1690, c["sub"], 50, WHITE, stroke=3, sfill=(0, 0, 0, 200))
    d.rect(250, 1745, 830, 1825, fill=GOLD2 + (255,), r=40); d.text(540, 1786, "ലളിതമായി മനസ്സിലാക്കാം", 42, INK)
    lay = lay.resize((W, H), Image.LANCZOS); lay.save(path); print(path, (x0, y0, side))

if __name__ == "__main__":
    if sys.argv[1:2] == ["--overlay"]: overlay(sys.argv[2])
    else: K.main(sys.argv[1:])
