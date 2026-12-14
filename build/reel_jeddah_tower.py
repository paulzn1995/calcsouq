"""Simple animated explainer reel (1080x1920): "Jeddah Tower: how does a 1 km tower stand?" (Malayalam).
Paulson picked this topic 14 Dec 2026 (option 1). Original script and drawings (inspired by a trending English explainer
on the tower; no footage reused). Generic drawn towers only, no logos.
Usage: python3 reel_jeddah_tower.py R1 R2 ... | --frame R3 6 out.png | --sheet out.jpg | --segments | --gaps | --overlay out.png
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, arrow, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE, WATER
from reel_fx import seg, ease, back, lerp
K.setup("youtube/reels/2026-12-14-jeddah-tower", pad=1.8)
GLASS = (110, 160, 205); GLASS2 = (70, 120, 170); CONC = (170, 172, 178); CONC2 = (130, 134, 142)
SOIL = (176, 128, 84); SOIL2 = (120, 82, 50); SAND = (236, 206, 150); SEA = (40, 120, 190); SKY = (214, 232, 248)
PALM = (60, 150, 80); TRUNK = (130, 90, 55)

from PIL import Image as _I
_kpill = K.pill
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    if a <= 3: return
    if a >= 252: return _kpill(d, x, y, txt, size, bg, fg, 255, ml)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); _kpill(K.D2(lay), x, y, txt, size, bg, fg, 255, ml)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a / 255))); base.alpha_composite(lay)
def wt(s, i):
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][0]
def we(s, i):
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][1]

# ------------------------------------------------------------------ geometry helpers ------------------------------------
def clip_below(poly, ycut):
    """Keep the part of a polygon with y >= ycut (Sutherland-Hodgman against one horizontal line)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        pin, qin = p[1] >= ycut, q[1] >= ycut
        if pin: out.append(p)
        if pin != qin:
            f = (ycut - p[1]) / (q[1] - p[1]); out.append((lerp(p[0], q[0], f), ycut))
    return out

def tower_polys(cx, base, h, wb):
    """Three-winged tapering tower seen from the side: centre wing tallest, side wings stop lower (like a palm frond)."""
    top = base - h
    left = [(cx - wb / 2, base), (cx - wb * .10, base - h * .80), (cx - wb * .03, base - h * .80), (cx + wb * .02, base)]
    right = [(cx - wb * .02, base), (cx + wb * .04, base - h * .90), (cx + wb * .11, base - h * .90), (cx + wb / 2, base)]
    centre = [(cx - wb * .24, base), (cx - wb * .03, top + h * .05), (cx, top), (cx + wb * .03, top + h * .05), (cx + wb * .24, base)]
    return left, right, centre

def tower(d, cx, base, h, wb, a=255, built=1.0, ghost=True, sway=0.0):
    """Draw the tower. built < 1 shows the unfinished part as a dashed ghost outline; sway shears the top sideways."""
    def sh(poly): return [(x + sway * (base - y) / max(h, 1), y) for x, y in poly]
    polys = [sh(p) for p in tower_polys(cx, base, h, wb)]
    ycut = base - h * built
    if ghost and built < 1:
        for p in polys:
            n = len(p)
            for i in range(n - 1):
                (x0, y0), (x1, y1) = p[i], p[i + 1]; L = math.dist(p[i], p[i + 1]); k = int(L / 22)
                for j in range(0, k, 2):
                    f0, f1 = j / k, min((j + 1) / k, 1)
                    d.line([(lerp(x0, x1, f0), lerp(y0, y1, f0)), (lerp(x0, x1, f1), lerp(y0, y1, f1))], A(GREY, a * .8), 3)
    cols = (GLASS2, GLASS, (150, 196, 232))
    for p, col in zip(polys, cols):
        q = clip_below(p, ycut) if built < 1 else p
        if len(q) >= 3: d.poly(q, fill=A(col, a))
    # floor bands on the built part
    for i in range(1, 40):
        y = base - i * h / 40
        if y < ycut: break
        xs = [x for p in polys for x, yy in clip_below(p, y - .5) if abs(yy - y) < 1]
        if len(xs) >= 2: d.line([(min(xs) + 3, y), (max(xs) - 3, y)], A((235, 244, 252), a * .35), 2)
    if built < 1:  # concrete core sticking out on top while building
        d.rect(cx - wb * .07 + sway * h * built / max(h, 1), ycut - 14, cx + wb * .07 + sway * h * built / max(h, 1), ycut + 4, fill=A(CONC, a))
    return ycut

def crane(d, x, y, s=1.0, ang=0.0, a=255, col=ORANGE):
    d.line([(x, y), (x, y - 70 * s)], A(col, a), 6 * s)
    j = 90 * s * math.cos(ang); d.line([(x - j * .45, y - 70 * s), (x + j, y - 70 * s)], A(col, a), 5 * s)
    d.line([(x + j * .8, y - 70 * s), (x + j * .8, y - 40 * s)], A(INK, a), 2 * s); d.rect(x + j * .8 - 5 * s, y - 40 * s, x + j * .8 + 5 * s, y - 32 * s, fill=A(INK, a))

def burj(d, cx, base, h, w=110, a=255, col=(150, 170, 190)):
    """Generic stepped desert skyscraper with a spire (no logo, simple shape)."""
    steps = [(1.0, .00), (.82, .22), (.64, .42), (.48, .58), (.32, .72), (.18, .82)]
    for i, (ww, y0) in enumerate(steps):
        y1 = steps[i + 1][1] if i + 1 < len(steps) else .90
        d.rect(cx - w * ww / 2, base - h * y1, cx + w * ww / 2, base - h * y0, fill=A(tuple(max(0, c - i * 8) for c in col), a))
    d.line([(cx, base - h * .90), (cx, base - h)], A(col, a), 4)

def ruler(d, x, base, px_per_m, marks, a=255):
    d.line([(x, base), (x, base - px_per_m * max(marks))], A(SOFT, a), 3)
    for m in marks:
        y = base - m * px_per_m; d.line([(x - 10, y), (x + 10, y)], A(SOFT, a), 3)
        d.text(x - 18, y, f"{m}", 28, A(SOFT, a), anchor="rm", ml=False, kind="b")

def city(d, x0, x1, base, a=255, seed=4):
    rnd = random.Random(seed); x = x0
    while x < x1:
        w = rnd.uniform(26, 50); h = rnd.uniform(24, 80); c = rnd.choice(((232, 220, 196), (214, 206, 190), (246, 238, 220)))
        d.rect(x, base - h, x + w, base, fill=A(c, a))
        for wy in range(int(base - h + 10), int(base - 8), 16): d.rect(x + 6, wy, x + w - 6, wy + 5, fill=A((150, 170, 190), a * .6))
        x += w + 4

def swirl(d, x, y, r, ang, col=BLUE, a=255, w=6):
    for i in range(3):
        rr = r * (1 - i * .3); d.arc(x, y, rr, rr, math.degrees(ang) + i * 50, math.degrees(ang) + i * 50 + 250, A(col, a), w)

def palm(d, x, y, s=1.0, a=255):
    d.line([(x, y), (x + 10 * s, y - 60 * s), (x + 4 * s, y - 120 * s)], A(TRUNK, a), 12 * s)
    tx, ty = x + 4 * s, y - 120 * s
    for k in range(7):
        an = math.radians(-170 + k * 27); ex, ey = tx + math.cos(an) * 80 * s, ty + math.sin(an) * 50 * s + 30 * s
        mx, my = (tx + ex) / 2, min(ty, ey) - 18 * s
        d.line([(tx, ty), (mx, my), (ex, ey)], A(PALM, a), 10 * s)

def ytop(d, x, y, r, a=255, ang=-90, col=GLASS2, n=3):
    """Top view of the three-wing plan."""
    for i in range(n):
        an = math.radians(ang + i * 120); ex, ey = x + math.cos(an) * r, y + math.sin(an) * r
        px, py = math.cos(an + math.pi / 2) * r * .22, math.sin(an + math.pi / 2) * r * .22
        d.poly([(x + px, y + py), (ex + px * .5, ey + py * .5), (ex - px * .5, ey - py * .5), (x - px, y - py)], fill=A(col, a))
        d.ell(ex, ey, r * .11, r * .11, fill=A(col, a))
    if n: d.ell(x, y, r * .26, r * .26, fill=A(col, a))

def lock(d, x, y, s=1.0, a=255, col=INK):
    d.arc(x, y - 34 * s, 28 * s, 34 * s, 180, 360, A(col, a), 10 * s)
    d.line([(x - 28 * s, y - 34 * s), (x - 28 * s, y - 14 * s)], A(col, a), 10 * s); d.line([(x + 28 * s, y - 34 * s), (x + 28 * s, y - 14 * s)], A(col, a), 10 * s)
    d.rect(x - 44 * s, y - 16 * s, x + 44 * s, y + 50 * s, fill=A(GOLD, a), r=12 * s); d.ell(x, y + 14 * s, 9 * s, 9 * s, fill=A(INK, a))

# ------------------------------------------------------------------ scenes ---------------------------------------------
def dg_hook(d, s, t, k, u):
    a = 255 * fade(t, .05)
    d.rect(0, 0, 1000, 600, fill=A(SKY, a), r=30)
    d.rect(0, 560, 1000, 720, fill=A(SEA, a), r=30)
    for i in range(3): K.waves(d, 20, 980, 600 + i * 34, t + i, (150, 200, 240), 6, a)
    d.rect(0, 540, 1000, 572, fill=A(SAND, a))
    city(d, 20, 980, 545, a)
    g = ease(seg(t, wt(s, 3), we(s, 8) + .3)); h = 500 * g
    sway = math.sin(t * 2.4) * 10 * ease(seg(t, K.ts(s, 1), K.ts(s, 1) + .8)) if k >= 1 else 0
    if h > 4:
        tower(d, 520, 545, 500, 110, 255, built=g, ghost=False, sway=sway)
        if g < 1: crane(d, 520, 545 - h - 6, .8, t * 1.4)
    q = pop(t, wt(s, 0))
    if q > .02: pill(d, 200, 470, "ജിദ്ദ", 48, INK, a=255 * min(q, 1))
    q = pop(t, wt(s, 1))
    if q > .02: pill(d, 200, 660, "ചെങ്കടൽ", 44, WHITE, fg=SEA, a=255 * min(q, 1))
    q = pop(t, wt(s, 4))
    if q > .02:
        al = 255 * min(q, 1); x = 700; top = 545 - 500 * max(g, .02)
        d.line([(x, 545), (x, top)], A(RED, al), 6); d.line([(x - 18, top), (x + 18, top)], A(RED, al), 6); d.line([(x - 18, 545), (x + 18, 545)], A(RED, al), 6)
        pill(d, 820, (545 + top) / 2, "1 കി.മീ", 50, RED, a=al)
    if k >= 1:
        q = pop(t, wt(s, 12))
        if q > .02:
            pill(d, 500, 70, "എങ്ങനെ വീഴാതെ?", 54, INK, a=255 * min(q, 1))
            d.text(330 + math.sin(t * 5) * 4, 250, "?", 120, A(RED, 255 * min(q, 1)), ml=False, kind="b")

def dg_compare(d, s, t, k, u):
    base, ppm = 660, .55   # 1000 m = 550 px
    d.rect(0, base, 1000, base + 14, fill=A(SAND, 255 * fade(t, .05)), r=6)
    ruler(d, 90, base, ppm, (0, 250, 500, 750, 1000), 255 * fade(t, .1))
    gb = ease(seg(t, wt(s, 1), we(s, 5) + .2)); hb = 828 * ppm * gb
    if gb > 0:
        burj(d, 290, base, hb, 120)
        q = pop(t, wt(s, 2))
        if q > .02: pill(d, 290, base - hb - 60, f"{int(828 * gb)} മീ", 46, (120, 140, 160), a=255 * min(q, 1))
        if t > wt(s, 0): d.text(290, base + 40, "ബുർജ് ഖലീഫ", 40, A(INK, 255 * fade(t, wt(s, 0))))
    gj = ease(seg(t, wt(s, 7), we(s, 10) + .2)); hj = 1000 * ppm * gj
    if gj > 0:
        tower(d, 600, base, max(hj, 2), 150, 255, sway=0)
        txt = "1,000+ മീ" if gj >= 1 else f"{int(1000 * gj)} മീ"
        pill(d, 600, base - hj - 60, txt, 50, RED, a=255 * fade(t, wt(s, 7)))
        d.text(600, base + 40, "ജിദ്ദ ടവർ", 40, A(INK, 255 * fade(t, wt(s, 7))))
    if gj >= 1:  # difference marker
        f = fade(t, we(s, 10) + .1); yb = base - 828 * ppm
        for x in range(360, 680, 24): d.line([(x, yb), (x + 12, yb)], A(SOFT, 255 * f), 3)
    q = pop(t, wt(s, 11))
    if q > .02: pill(d, 860, 560, "167 നില", 50, INK, a=255 * min(q, 1))
    if k >= 2:
        q = pop(t, wt(s, 14))
        if q > .02:
            lock(d, 860, 220, 1.1 * min(q, 1.05), 255)
            pill(d, 815, 370, "ഉയരം രഹസ്യം!", 36, GOLD, fg=INK, a=255 * fade(t, wt(s, 20) - .3))
            d.text(600 + math.sin(t * 4) * 3, base - 1000 * ppm - 120, "?", 70, A(RED, 255 * min(q, 1)), ml=False, kind="b")

def dg_roots(d, s, t, k, u):
    gy = 230; a = 255 * fade(t, .05)
    d.rect(0, 0, 1000, gy, fill=A(SKY, a), r=30)
    for i in range(10):  # soil layers
        y0 = gy + i * 49; c = tuple(int(lerp(SOIL[j], SOIL2[j], i / 9)) for j in range(3)); d.rect(0, y0, 1000, y0 + 50, fill=A(c, a))
    rnd = random.Random(7)
    for i in range(60): d.ell(rnd.uniform(10, 990), rnd.uniform(gy + 20, 710), 5, 4, fill=A((90, 60, 36), a * .5))
    if k == 0:
        g = ease(seg(t, wt(s, 5) - .2, we(s, 9)))
        x = 500; d.rect(x - 16, gy - 170, x + 16, gy, fill=A(TRUNK, 255)); d.ell(x, gy - 210, 150, 90, fill=A(PALM, 255)); d.ell(x - 90, gy - 160, 80, 60, fill=A(PALM, 255)); d.ell(x + 90, gy - 160, 80, 60, fill=A(PALM, 255))
        rnd = random.Random(2)
        for j in range(7):
            ang = math.radians(rnd.uniform(40, 140)); L = rnd.uniform(160, 380) * g
            p0 = (x + (j - 3) * 6, gy); p1 = (p0[0] + math.cos(ang) * L * .5, gy + math.sin(ang) * L * .5); p2 = (p0[0] + math.cos(ang) * L, gy + math.sin(ang) * L * 1.1)
            if L > 4: d.line([p0, p1, p2], A(TRUNK, 255), 12 * (1 - .5 * g) + 4)
        q = pop(t, wt(s, 6))
        if q > .02: pill(d, 500, 650, "വേരുകൾ", 50, INK, a=255 * min(q, 1))
        q = pop(t, wt(s, 0))
        if q > .02: pill(d, 800, 110, "മണ്ണിനടിയിൽ", 44, INK, a=255 * min(q, 1))
    else:
        tower(d, 430, gy, 900, 300, 255)
        n_show = 18; deep = 640
        g = seg(t, wt(s, 10), we(s, 16))
        for i in range(n_show):
            f = ease(seg(g, i / n_show * .6, i / n_show * .6 + .4)); x = 290 + i * 16.5
            if f > 0: d.rect(x - 6, gy + 6, x + 6, gy + 6 + (deep - gy) * f, fill=A((205, 205, 210), 255), r=4)
        n = int(270 * ease(seg(t, wt(s, 10), we(s, 13) + .4)))
        if t > wt(s, 10): pill(d, 140, 330, f"{n} തൂണുകൾ", 40, INK, a=255 * fade(t, wt(s, 10)))
        q = pop(t, wt(s, 14))
        if q > .02:
            al = 255 * min(q, 1); x = 640
            d.line([(x, gy + 6), (x, deep)], A(GOLD2, al), 6); d.line([(x - 16, deep), (x + 16, deep)], A(GOLD2, al), 6)
            pill(d, 640, deep + 40, "100+ മീറ്റർ", 40, GOLD, fg=INK, a=al)
        q = pop(t, wt(s, 18))
        if q > .02:  # a 30-storey block, upside down, for scale
            al = 255 * min(q, 1); h = (deep - gy - 6) * ease(min(q, 1))
            d.rect(780, gy + 6, 900, gy + 6 + h, fill=A((246, 238, 220), al), r=6, outline=A(INK, al), width=3)
            for i in range(1, 30):
                y = gy + 6 + i * (deep - gy - 6) / 30
                if y < gy + 6 + h: d.line([(786, y), (894, y)], A(SOFT, al * .6), 2)
            pill(d, 840, 380, "30 നില", 38, INK, a=al)
        if k >= 2:
            f = ease(seg(t, wt(s, 22) - .1, wt(s, 24) + .2))
            if f > 0:
                y0 = lerp(-60, gy - 4, f); d.rect(270, y0, 590, y0 + 34, fill=A(CONC, 255), r=6); d.line([(270, y0 + 34), (590, y0 + 34)], A(CONC2, 255), 4)
            q = pop(t, wt(s, 25))
            if q > .02: pill(d, 140, 150, "5 മീ കനം", 40, GOLD, fg=INK, a=255 * min(q, 1))
            q = pop(t, wt(s, 28))
            if q > .02: pill(d, 215, 660, "കോൺക്രീറ്റ് മെത്ത", 42, INK, a=255 * min(q, 1))

def dg_wind(d, s, t, k, u):
    if k == 0:
        base = 680; a = 255 * fade(t, .05)
        d.rect(0, base, 1000, base + 16, fill=A(SAND, a), r=6)
        tower(d, 640, base, 640, 140, a, sway=math.sin(t * 3) * 6)
        q = pop(t, wt(s, 3))
        if q > .02:
            al = 255 * min(q, 1); arrow(d, (860, 420), (860, 520), (140, 150, 165), 12, al); d.text(860, 380, "ഭാരം", 40, A(SOFT, al))
        f = fade(t, wt(s, 5) - .2)
        if f > 0:
            for i in range(7):
                y = 110 + i * 70; ph = ((t * .9 + i * .37) % 1)
                x0 = lerp(-160, 380, ph); d.line([(x0, y), (x0 + 160, y)], A(BLUE, 255 * f * (1 - ph * .4)), 7)
            arrow(d, (60, 330), (470, 330), BLUE, 22, 255 * f)
            pill(d, 230, 240, "കാറ്റ്", 52, BLUE, a=255 * f)
        q = pop(t, wt(s, 5))
        if q > .02: pill(d, 230, 440, "ശത്രു!", 52, RED, a=255 * min(q, 1))
    else:
        d.text(500, 40, "മുകളിൽ നിന്ന് നോക്കുമ്പോൾ", 38, A(SOFT, 255 * fade(t, K.ts(s, 1))))
        amp = 45 * ease(seg(t, wt(s, 17), wt(s, 18) + .4)); by = 350 + math.sin(t * 4.2) * amp
        f = fade(t, wt(s, 10) - .2)
        for i in range(9):  # wind streaks from the left
            y = 140 + i * 50; ph = ((t * .8 + i * .29) % 1); x0 = lerp(-120, 200, ph)
            d.line([(x0, y), (x0 + 110, y)], A(BLUE, 255 * f * (1 - ph * .5)), 6)
        d.rect(250, by - 80, 410, by + 80, fill=A(CONC2, 255), r=10)
        q = pop(t, wt(s, 7))
        if q > .02: pill(d, 330, 600, "പരന്ന കെട്ടിടം", 40, INK, a=255 * min(q, 1))
        if t > wt(s, 12):  # vortices shed alternately above and below, drifting right
            for i in range(8):
                t0 = wt(s, 12) + i * .55; g = seg(t, t0, t0 + 3.2)
                if 0 < g < 1:
                    up = i % 2 == 0; x = lerp(440, 980, g); y = by + (-70 if up else 70) * (1 - g * .2)
                    swirl(d, x, y, 34 + 20 * g, t * (6 if up else -6), BLUE, 255 * (1 - g * .6), 6)
            q = pop(t, wt(s, 13))
            if q > .02: pill(d, 730, 600, "ചുഴികൾ", 46, BLUE, a=255 * min(q, 1))
        if amp > 2:
            arrow(d, (180, 350), (180, 240), RED, 10, 255 * min(amp / 30, 1)); arrow(d, (180, 350), (180, 460), RED, 10, 255 * min(amp / 30, 1))
        q = pop(t, wt(s, 20))
        if q > .02: pill(d, 330, 100, "ആട്ടം!", 54, RED, a=255 * min(q, 1))

def dg_shape(d, s, t, k, u):
    if k == 0:
        n = sum(1 for i in range(3) if t > wt(s, 3) + i * .35)
        d.text(500, 40, "മുകളിൽ നിന്ന് നോക്കുമ്പോൾ", 38, A(SOFT, 255 * fade(t, .1)))
        ytop(d, 360, 380, 230, 255 * fade(t, .1), ang=-90 + t * 6, n=n)
        for i in range(n):
            an = math.radians(-90 + t * 6 + i * 120); x, y = 360 + math.cos(an) * 290, 380 + math.sin(an) * 290
            d.ell(x, y, 34, 34, fill=A(GOLD, 255)); d.text(x, y + 2, str(i + 1), 40, A(INK, 255), ml=False, kind="b")
        q = pop(t, wt(s, 4))
        if q > .02: pill(d, 360, 670, "മൂന്ന് ചിറകുകൾ", 46, INK, a=255 * min(q, 1))
        q = pop(t, wt(s, 5))
        if q > .02:
            palm(d, 810, 600, 1.6 * min(q, 1.05), 255); pill(d, 810, 670, "ഈന്തപ്പന ഓല", 40, PALM, a=255 * min(q, 1))
    elif k == 1:
        base = 680; d.rect(0, base, 1000, base + 16, fill=A(SAND, 255), r=6)
        tower(d, 380, base, 620, 220, 255)
        q = pop(t, wt(s, 11))
        if q > .02:
            al = 255 * min(q, 1); arrow(d, (170, 640), (300, 120), GOLD, 8, al); arrow(d, (590, 640), (460, 120), GOLD, 8, al)
            pill(d, 380, 40, "നേർത്ത് വരുന്നു", 40, GOLD, fg=INK, a=al)
        for j, (fr, r) in enumerate(((.15, 70), (.62, 50), (.86, 30))):
            q = pop(t, wt(s, 13) + j * .45)
            if q <= .02: continue
            y = base - 620 * fr; al = 255 * min(q, 1)
            for x in range(470, 720, 20): d.line([(x, y), (x + 10, y)], A(SOFT, al), 3)
            ytop(d, 800, y, r * min(q, 1.05), al)
        if t > wt(s, 17):  # wind breaks into small swirls that don't line up
            f = fade(t, wt(s, 17)); rnd = random.Random(5)
            for i in range(6):
                y = 140 + i * 85; ph = ((t * .8 + i * .31) % 1); x0 = lerp(-120, 150, ph)
                d.line([(x0, y), (x0 + 100, y)], A(BLUE, 255 * f * (1 - ph * .5)), 6)
            for i in range(10):
                x = 500 + rnd.uniform(0, 170); y = rnd.uniform(130, 620); swirl(d, x + math.sin(t * 2 + i) * 8, y, rnd.uniform(10, 22), t * rnd.choice((-5, 5)), BLUE, 150 * f, 4)
            q = pop(t, wt(s, 18))
            if q > .02: pill(d, 830, 650, "കാറ്റ് ചിതറും", 40, BLUE, a=255 * min(q, 1))
    else:
        base = 680; d.rect(0, base, 1000, base + 16, fill=A(SAND, 255), r=6)
        tower(d, 300, base, 620, 220, 255)
        q = pop(t, wt(s, 21) - .2)
        if q > .02:
            al = 255 * min(q, 1); burj(d, 680, base, 520 * min(q, 1), 120, al)
            ytop(d, 870, 200, 70, al, col=(120, 140, 160))
        q = pop(t, wt(s, 24))
        if q > .02:
            check(d, 870, 340, 1.4 * min(q, 1.1)); pill(d, 680, 70, "ഇതേ ട്രിക്ക്!", 52, GREEN, a=255 * min(q, 1))

def dg_progress(d, s, t, k, u):
    base, ppm = 680, .56; full = 1000 * ppm
    d.rect(0, base, 1000, base + 14, fill=A(SAND, 255), r=6)
    ruler(d, 90, base, ppm, (0, 250, 500, 1000), 255 * fade(t, .05))
    if k == 0: m = 250
    elif k == 1: m = lerp(250, 500, ease(seg(t, wt(s, 10), we(s, 15))))
    else: m = 500 + 25 * ease(seg(t, wt(s, 19), we(s, 22)))
    stopped = k == 0 and t > wt(s, 6)
    ycut = tower(d, 300, base, full, 200, 255, built=m / 1000)
    crane(d, 300, ycut - 14, 1.0, 0 if stopped else t * 1.3, col=(150, 150, 150) if stopped else ORANGE)
    # info card
    card(d, 540, 60, 960, 470)
    if k == 0: yr = "2018"
    elif k == 1: yr = "2025" if t < we(s, 15) + .3 else "2026"
    else: yr = "2026"
    q = pop(t, wt(s, 0) if k == 0 else (wt(s, 8) if k == 1 else K.ts(s, 2)))
    d.text(750, 150, yr, 84, A(INK, 255 * min(max(q, .2), 1)), ml=False, kind="b")
    d.text(750, 270, f"{int(m)} മീ", 70, A(RED, 255), ml=False if False else True)
    floors = 63 if k == 0 else int(lerp(63, 125, (m - 250) / 250)) if k == 1 else 125 + int(5 * ease(seg(t, wt(s, 19), we(s, 22))))
    d.text(750, 380, f"{floors} നിലകൾ", 50, A(SOFT, 255))
    if stopped:
        q = pop(t, wt(s, 6)); pill(d, 750, 560, "പണി നിന്നു", 50, RED, a=255 * min(q, 1))
    if k == 1:
        q = pop(t, wt(s, 10)); pill(d, 750, 560, "വീണ്ടും തുടങ്ങി", 50, GREEN, a=255 * min(q, 1))
    if k == 2:
        q = pop(t, wt(s, 19))
        if q > .02: pill(d, 750, 560, "+5 നില / മാസം", 50, GOLD, fg=INK, a=255 * min(q, 1))
        q = pop(t, wt(s, 25))
        if q > .02:
            al = 255 * min(q, 1); fx, fy = 300, base - full - 6
            d.line([(fx, fy), (fx, fy - 70)], A(INK, al), 5); d.poly([(fx, fy - 70), (fx + 90, fy - 52), (fx, fy - 34)], fill=A(GOLD, al))
            pill(d, 470, fy - 50, "ലക്ഷ്യം 2028", 40, INK, a=al)

K.DG.update(hook=dg_hook, compare=dg_compare, roots=dg_roots, wind=dg_wind, shape=dg_shape, progress=dg_progress)

# ------------------------------------------------------------------ cover overlay (photo is composited elsewhere) ---------
def overlay(path, src_w=1376, src_h=768, focus=(.5, .5), ring=(.5, .5), ring_r=120, zoom=1.0):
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
    if sys.argv[1:2] == ["--overlay"]:
        a = sys.argv[3:]; kw = {}
        if a: kw = dict(src_w=int(a[0]), src_h=int(a[1]), focus=(float(a[2]), float(a[3])), ring=(float(a[4]), float(a[5])), ring_r=int(a[6]))
        overlay(sys.argv[2], **kw)
    else: K.main(sys.argv[1:])
