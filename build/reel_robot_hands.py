"""Simple animated explainer reel (1080x1920): "Why robots still can't use hands like us" (Malayalam).
Paulson picked this topic 13 Dec 2026 (option 2, second round). Original script and drawings (inspired by a trending
English explainer on the subject; no footage reused).
Usage: python3 reel_robot_hands.py R1 R2 ... | --frame R3 6 out.png | --sheet out.jpg | --segments | --gaps | --overlay out.png
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, arrow, along, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE, SKIN, SKIN2
from reel_fx import seg, ease, back, lerp
K.setup("youtube/reels/2026-12-13-robot-hands", pad=1.8)
METAL = (150, 160, 178); METAL2 = (96, 106, 126); DARKM = (52, 58, 72); EGG = (252, 246, 232); EGG2 = (226, 214, 190)
YOLK = (250, 186, 30); PINK = (240, 160, 176); PINK2 = (214, 112, 136); SHIRT = (90, 140, 210)

from PIL import Image as _I
_kpill = K.pill
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    """Like K.pill, but a fading pill is blended over what is below (ImageDraw would punch a hole)."""
    if a <= 3: return
    if a >= 252: return _kpill(d, x, y, txt, size, bg, fg, 255, ml)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); _kpill(K.D2(lay), x, y, txt, size, bg, fg, 255, ml)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a / 255))); base.alpha_composite(lay)
def wt(s, i):
    """Start time of word i of scene s."""
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][0]

# ------------------------------------------------------------------ drawing helpers ---------------------------------------
def egg(d, x, y, r=70, a=255, crack=0.0, yolk=0.0, t=0.0):
    d.ell(x + 8, y + r * 1.25 + 6, r * .9, r * .18, fill=A((0, 0, 0), a * .12))
    d.ell(x, y, r, r * 1.28, fill=A(EGG, a), outline=A(EGG2, a), width=4)
    d.ell(x - r * .35, y - r * .5, r * .18, r * .3, fill=A(WHITE, a * .8))
    if crack > 0:
        pts = [(x - r * .9, y - r * .1), (x - r * .5, y + r * .12), (x - r * .25, y - r * .15), (x, y + r * .15), (x + r * .3, y - r * .1), (x + r * .55, y + r * .12), (x + r * .9, y - r * .05)]
        n = max(2, int(len(pts) * min(crack, 1))); d.line(pts[:n], A((120, 100, 80), a), 5)
    if yolk > 0:
        yy = y + r * .15 + yolk * r * 1.3
        d.line([(x + r * .05, y + r * .15), (x + r * .05, yy)], A(YOLK, a), 14); d.ell(x + r * .05, yy + 8, 13, 16, fill=A(YOLK, a))

def claw(d, x, y, gap, a=255, top=0, col=METAL):
    """Two-finger gripper hanging from the top. (x, y) = point between the finger tips; gap = half distance between fingers."""
    if y - 150 > top: d.rect(x - 14, top, x + 14, y - 150, fill=A(METAL2, a))
    d.rect(x - 70, y - 170, x + 70, y - 115, fill=A(DARKM, a), r=14)
    d.ell(x, y - 142, 16, 16, fill=A((255, 120, 60), a))
    for sgn in (-1, 1):
        fx = x + sgn * gap
        d.poly([(fx - 16, y - 120), (fx + 16, y - 120), (fx + 12 + sgn * 0, y), (fx - 12, y)], fill=A(col, a))
        d.rect(fx - 20, y - 10, fx + 20, y + 14, fill=A(DARKM, a), r=8)

FINGERS = [  # base offset from palm centre (x, y), angle (deg, 0 = straight up), phalanx lengths
    (-82, -78, -9, (70, 48, 38)), (-27, -88, -1, (80, 54, 40)), (28, -84, 7, (72, 50, 38)), (80, -68, 16, (56, 40, 32))]
THUMB = ((-100, 60), -52, (62, 52, 42))  # metacarpal start, angle, (metacarpal, proximal, distal)
def _chain(x, y, ang, lens, s):
    pts = [(x, y)]; r = math.radians(ang)
    for l in lens: x += math.sin(r) * l * s; y -= math.cos(r) * l * s; pts.append((x, y))
    return pts
def hand_geom(cx, cy, s):
    fingers = [_chain(cx + bx * s, cy + by * s, ang, lens, s) for bx, by, ang, lens in FINGERS]
    tb = _chain(cx + THUMB[0][0] * s, cy + THUMB[0][1] * s, THUMB[1], THUMB[2], s)
    return fingers, tb
def hand(d, cx, cy, s=1.0, a=255, metal=False, col=None):
    """Front view of an open right hand (palm towards the viewer). Returns (fingers, thumb) joint chains."""
    fingers, tb = hand_geom(cx, cy, s); c = col or (METAL if metal else SKIN); c2 = METAL2 if metal else SKIN2
    d.rect(cx - 70 * s, cy + 100 * s, cx + 70 * s, cy + 230 * s, fill=A(c2, a), r=40 * s)          # wrist
    d.rect(cx - 115 * s, cy - 90 * s, cx + 112 * s, cy + 150 * s, fill=A(c, a), r=70 * s)          # palm
    d.line(tb, A(c, a), 50 * s)
    for ch in fingers: d.line(ch, A(c, a), 46 * s - (6 * s if ch is fingers[3] else 0))
    if metal:
        for ch in fingers + [tb]:
            for p in ch[1:-1]: d.ell(p[0], p[1], 17 * s, 17 * s, fill=A(DARKM, a))
            d.ell(ch[-1][0], ch[-1][1], 14 * s, 14 * s, fill=A(DARKM, a))
        d.rect(cx - 80 * s, cy - 40 * s, cx + 80 * s, cy + 90 * s, outline=A(METAL2, a), r=30 * s, width=5 * s)
    return fingers, tb

def bones(d, cx, cy, s, n, a=255):
    """Draw the first n of the hand's 27 bones (8 carpals, 5 metacarpals, 14 phalanges) as white capsules."""
    fingers, tb = hand_geom(cx, cy, s); items = []
    for r in range(2):
        for c in range(4): items.append(("o", (cx - 54 * s + c * 36 * s, cy + 112 * s + r * 32 * s)))
    for ch in fingers: items.append(("l", ((ch[0][0] * .55 + cx * .45, cy + 85 * s), (ch[0][0], ch[0][1] + 6 * s))))
    items.append(("l", (tb[0], tb[1])))
    for ch in fingers:
        for j in range(3): items.append(("l", (ch[j], ch[j + 1])))
    for j in (1, 2): items.append(("l", (tb[j], tb[j + 1])))
    for kind, g in items[:n]:
        if kind == "o": d.ell(g[0], g[1], 15 * s, 12 * s, fill=A(WHITE, a), outline=A((210, 190, 170), a), width=2)
        else:
            (x0, y0), (x1, y1) = g; k = .16
            d.line([(lerp(x0, x1, k), lerp(y0, y1, k)), (lerp(x0, x1, 1 - k), lerp(y0, y1, 1 - k))], A(WHITE, a), 15 * s)
    return len(items)

def sensor_points(cx, cy, s, n, seed=4):
    fingers, tb = hand_geom(cx, cy, s); rnd = random.Random(seed); pts = []
    chains = fingers + [tb[1:]]
    while len(pts) < n:
        if rnd.random() < .45:
            pts.append((cx + rnd.uniform(-100, 98) * s, cy + rnd.uniform(-78, 138) * s))
        else:
            ch = rnd.choice(chains); f = rnd.random() ** .6; p = along(ch, f)  # denser towards the tips
            pts.append((p[0] + rnd.uniform(-15, 15) * s, p[1] + rnd.uniform(-10, 10) * s))
    return pts

def brain(d, x, y, r=90, a=255, glow=0.0):
    if glow > 0: d.ell(x, y, r * 1.35, r * 1.1, fill=A(GOLD2, a * .35 * glow))
    d.ell(x - r * .35, y, r * .7, r * .78, fill=A(PINK, a)); d.ell(x + r * .35, y, r * .7, r * .78, fill=A(PINK, a))
    d.ell(x, y + r * .55, r * .3, r * .28, fill=A(PINK2, a))
    for i in range(3):
        yy = y - r * .4 + i * r * .38
        d.arc(x - r * .4, yy, r * .3, r * .16, 200, 340, A(PINK2, a), 6); d.arc(x + r * .4, yy, r * .3, r * .16, 200, 340, A(PINK2, a), 6)
    d.line([(x, y - r * .7), (x, y + r * .5)], A(PINK2, a), 6)

def robot_head(d, x, y, s=1.0, a=255):
    d.line([(x, y - 60 * s), (x, y - 90 * s)], A(METAL2, a), 6 * s); d.ell(x, y - 94 * s, 10 * s, 10 * s, fill=A(RED, a))
    d.rect(x - 60 * s, y - 60 * s, x + 60 * s, y + 40 * s, fill=A(METAL, a), r=24 * s)
    for ex in (-24, 24): d.ell(x + ex * s, y - 14 * s, 13 * s, 13 * s, fill=A((80, 200, 255), a))
    d.rect(x - 28 * s, y + 12 * s, x + 28 * s, y + 22 * s, fill=A(DARKM, a), r=5 * s)

def person_icon(d, x, y, s=1.0, a=255, col=BLUE):
    d.ell(x, y - 40 * s, 30 * s, 30 * s, fill=A(SKIN, a)); d.rect(x - 46 * s, y - 4 * s, x + 46 * s, y + 70 * s, fill=A(col, a), r=30 * s)

def king(d, x, y, s=1.0, a=255, col=INK):
    d.rect(x - 40 * s, y + 40 * s, x + 40 * s, y + 60 * s, fill=A(col, a), r=6 * s)
    d.poly([(x - 28 * s, y + 42 * s), (x - 18 * s, y - 20 * s), (x + 18 * s, y - 20 * s), (x + 28 * s, y + 42 * s)], fill=A(col, a))
    d.ell(x, y - 30 * s, 22 * s, 16 * s, fill=A(col, a)); d.rect(x - 5 * s, y - 70 * s, x + 5 * s, y - 40 * s, fill=A(col, a)); d.rect(x - 15 * s, y - 62 * s, x + 15 * s, y - 52 * s, fill=A(col, a))

def camera(d, x, y, s=1.0, a=255):
    d.rect(x - 70 * s, y - 45 * s, x + 70 * s, y + 45 * s, fill=A(DARKM, a), r=16 * s); d.rect(x - 30 * s, y - 62 * s, x + 10 * s, y - 42 * s, fill=A(DARKM, a), r=6 * s)
    d.ell(x + 10 * s, y, 32 * s, 32 * s, fill=A((70, 90, 120), a)); d.ell(x + 10 * s, y, 18 * s, 18 * s, fill=A((20, 30, 50), a)); d.ell(x + 2 * s, y - 8 * s, 6 * s, 6 * s, fill=A(WHITE, a))
    d.ell(x - 50 * s, y - 28 * s, 6 * s, 6 * s, fill=A(RED, a))

def fade_all(t, t0, dur=.4): return 1 - ease(seg(t, t0, t0 + dur))

# ------------------------------------------------------------------ scenes ---------------------------------------------
def dg_hook(d, s, t, k, u):
    # AI card: poem lines appear, chess king gets a check
    q = pop(t, .2); a = 255 * min(q, 1)
    if q > .02:
        card(d, 30, 20, 480, 320, a)
        pill(d, 130, 80, "AI", 40, TEAL, ml=False, a=a)
        for i in range(4):
            e = ease(seg(t, wt(s, 3) + i * .18, wt(s, 3) + i * .18 + .4)); w = [300, 250, 320, 210][i]
            if e > 0: d.line([(80, 150 + i * 40), (80 + w * e, 150 + i * 40)], A(SOFT, a * .8), 10)
        d.text(380, 82, "കവിത", 40, A(INK, a))
    q2 = pop(t, wt(s, 5)); a2 = 255 * min(q2, 1)
    if q2 > .02:
        card(d, 520, 20, 970, 320, a2)
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0: d.rect(570 + c * 50, 80 + r * 50, 620 + c * 50, 130 + r * 50, fill=A((214, 220, 232), a2))
        king(d, 670, 160, 1.1, a2)
        if t > wt(s, 8): check(d, 860, 170, 1.1 * min(pop(t, wt(s, 8)), 1.1))
        d.text(870, 82, "ചെസ്സ്", 40, A(INK, a2))
    # robot gripper and egg
    t0 = wt(s, 9); q3 = pop(t, wt(s, 5) + .3); a3 = 255 * min(q3, 1)
    if q3 > .02:
        ex, ey = 500, 590
        down = ease(seg(t, t0, wt(s, 12)))
        squeeze = ease(seg(t, wt(s, 13), wt(s, 16)))
        gy = lerp(520, ey + 10, down); gap = lerp(110, 52, squeeze)
        crack = seg(t, wt(s, 15), wt(s, 17)); yolk = ease(seg(t, wt(s, 16), wt(s, 17) + .6))
        egg(d, ex, ey, 62, a3, crack=crack, yolk=yolk)
        claw(d, ex, gy, gap, a3, top=345)
        if crack > .5:
            for i in range(6):  # crack sparks
                an = i * 1.047 + .3; rr = 70 + 30 * crack
                d.line([(ex + math.cos(an) * rr, ey + math.sin(an) * rr * .8), (ex + math.cos(an) * (rr + 26), ey + math.sin(an) * (rr + 26) * .8)], A(GOLD, a3 * (1 - seg(t, wt(s, 17) + .5, wt(s, 17) + 1.2))), 7)
        if t > wt(s, 17): cross(d, 760, 560, 1.2 * min(pop(t, wt(s, 17)), 1.1))
    if k >= 1:
        q4 = pop(t, K.ts(s, 1))
        pill(d, 205, 665, "എന്താണ് കാരണം?", 46, RED, a=255 * min(q4, 1))

def dg_paradox(d, s, t, k, u):
    if k == 0:
        q = pop(t, .3); a = 255 * min(q, 1)
        if q > .02:
            card(d, 120, 160, 880, 520, a)
            d.text(500, 260, "മൊറാവെക്", 72, A(INK, a)); d.text(500, 370, "പാരഡോക്സ്", 72, A(BLUE, a))
            sw = math.sin(t * 2.4) * 18  # swap arrows
            arrow(d, (260 + sw, 460), (440 + sw, 460), GOLD, 10, a); arrow(d, (740 - sw, 460), (560 - sw, 460), GOLD, 10, a)
        robot_head(d, 500, 650, .6, 255 * fade(t, .3)) if t < 0 else None
        return
    # table: rows = chess/maths, picking things up; columns = us, machine
    a0 = 255
    d.text(500, 45, "മൊറാവെക് പാരഡോക്സ്", 46, A(BLUE, a0))
    card(d, 30, 90, 970, 700, a0)
    person_icon(d, 560, 170, .8); d.text(560, 268, "നമുക്ക്", 40, INK)
    robot_head(d, 820, 175, .75); d.text(820, 268, "യന്ത്രത്തിന്", 40, INK)
    d.line([(60, 300), (940, 300)], A((222, 228, 238), 255), 4); d.line([(60, 500), (940, 500)], A((222, 228, 238), 255), 4)
    # row 1
    king(d, 110, 390, .8); d.text(285, 400, "ചെസ്സ്, കണക്ക്", 38, INK)
    q = pop(t, wt(s, 7))
    if q > .02: pill(d, 560, 400, "പ്രയാസം", 40, RED, a=255 * min(q, 1))
    q = pop(t, wt(s, 11))
    if q > .02: pill(d, 820, 400, "എളുപ്പം", 40, GREEN, a=255 * min(q, 1))
    # row 2
    if t > wt(s, 12) - .3:
        a2 = 255 * fade(t, wt(s, 12) - .3)
        egg(d, 105, 600, 30, a2); d.text(290, 600, "സാധനം എടുക്കൽ", 36, A(INK, a2))
    q = pop(t, wt(s, 13))
    if q > .02: pill(d, 560, 600, "എളുപ്പം", 40, GREEN, a=255 * min(q, 1))
    q = pop(t, wt(s, 19))
    if q > .02: pill(d, 820, 600, "പ്രയാസം", 40, RED, a=255 * min(q, 1))

def dg_hand(d, s, t, k, u):
    cx, cy, sc = 300, 330, 1.15
    if k == 0:
        a = 255 * fade(t, .1)
        hand(d, cx, cy, sc, a)
        n = int(27 * ease(seg(t, wt(s, 3), wt(s, 3) + 1.6)))
        if n: bones(d, cx, cy, sc, n)
        q = pop(t, wt(s, 3))
        if q > .02:
            a1 = 255 * min(q, 1); card(d, 600, 90, 960, 300, a1)
            d.text(780, 170, f"{max(n, 1)}", 96, A(INK, a1), ml=False, kind="b"); d.text(780, 255, "എല്ലുകൾ", 44, A(INK, a1))
        q = pop(t, wt(s, 5))
        if q > .02:
            a2 = 255 * min(q, 1); card(d, 600, 360, 960, 570, a2)
            d.text(780, 440, "30+", 96, A(RED, a2), ml=False, kind="b"); d.text(780, 525, "പേശികൾ", 44, A(INK, a2))
            fingers, tb = hand_geom(cx, cy, sc)  # muscle strands pulse in the palm
            for i, ch in enumerate(fingers):
                p = .5 + .5 * math.sin(t * 5 + i)
                d.line([(cx - 40 * sc + i * 26 * sc, cy + 120 * sc), ch[0]], A(RED, a2 * (.35 + .4 * p)), 7)
    else:
        tt = t - K.ts(s, 1)
        hand(d, cx, cy, sc, 255, metal=True)
        fingers, tb = hand_geom(cx, cy, sc); joints = [p for ch in fingers + [tb] for p in ch[:-1]]
        n = int(len(joints) * ease(seg(t, wt(s, 9), wt(s, 13))))
        for i, (x, y) in enumerate(joints[:n]): K.gear(d, x, y, 15, t * 3 * (1 if i % 2 else -1), (230, 150, 50))
        q = pop(t, wt(s, 11))
        if q > .02:
            a1 = 255 * min(q, 1); card(d, 600, 90, 960, 300, a1)
            K.gear(d, 690, 195, 38, t * 2, (230, 150, 50)); d.text(850, 170, f"{max(n, 1)}", 80, A(INK, a1), ml=False, kind="b")
            d.text(850, 250, "മോട്ടോർ", 40, A(INK, a1))
        q = pop(t, wt(s, 16))
        if q > .02: pill(d, 780, 420, "ലോലം", 50, ORANGE, a=255 * min(q, 1))
        q = pop(t, wt(s, 17))
        if q > .02: pill(d, 780, 560, "വലിയ വില ₹₹₹", 46, GOLD, fg=INK, a=255 * min(q, 1))

SP = None
def dg_touch(d, s, t, k, u):
    global SP
    cx, cy, sc = 270, 330, 1.15
    if k == 0:
        if SP is None: SP = sensor_points(cx, cy, sc, 420)
        hand(d, cx, cy, sc, 255 * fade(t, .1))
        f = ease(seg(t, wt(s, 2), wt(s, 9) + .3)); n = int(len(SP) * f)
        for i, (x, y) in enumerate(SP[:n]):
            tw = .55 + .45 * math.sin(t * 6 + i * 1.7); d.ell(x, y, 5.5, 5.5, fill=A((255, 236, 120), 255 * tw)); d.ell(x, y, 2.6, 2.6, fill=A(ORANGE, 255))
        q = pop(t, wt(s, 6) - .2)
        if q > .02:
            a = 255 * min(q, 1); card(d, 560, 140, 980, 470, a)
            v = int(K.counter(t, wt(s, 6), wt(s, 9) + .4, 0, 17000)); txt = f"{v:,}"
            d.text(770, 260, txt, 100, A(RED, a), ml=False, kind="b")
            d.text(770, 380, "സ്പർശന സെൻസർ", 44, A(INK, a))
        if t > wt(s, 4): pill(d, 270, 680, "കൈയുടെ ഉൾഭാഗം", 40, INK, a=255 * fade(t, wt(s, 4)))
    else:
        tt = t - K.ts(s, 1)
        # a finger coming in from the left to touch an egg
        e = ease(seg(t, wt(s, 10) - .3, wt(s, 11) + .2)); fx = lerp(-60, 180, e)
        egg(d, 320, 430, 90)
        d.line([(-40, 500), (fx, 430)], A(SKIN, 255), 64); d.ell(fx + 4, 430, 32, 32, fill=A(SKIN, 255)); d.ell(fx + 8, 420, 15, 11, fill=A((240, 200, 170), 255))
        bx, by = 690, 150
        brain(d, bx, by, 85, 255, glow=.5 + .5 * math.sin(t * 5) if e >= 1 else 0)
        if e >= 1:
            path = [(fx + 30, 410), (420, 300), (560, 220), (bx - 70, by + 30)]
            d.line(path, A((255, 214, 102), 120), 8); K.flow_dots(d, path, t, n=6, speed=.7, r=10, col=ORANGE)
        for i, (lab, wi, col) in enumerate((("ഭാരം", 13, BLUE), ("വഴുക്കൽ", 14, TEAL), ("ബലം", 16, RED))):
            q = pop(t, wt(s, wi))
            if q > .02: pill(d, 870, 300 + i * 110, lab, 42, col, a=255 * min(q, 1))
        q = pop(t, wt(s, 20))
        if q > .02:
            a = 255 * min(q, 1); d.rect(60, 600, 940, 700, fill=A(WHITE, a), r=40)
            robot_head(d, 130, 665, .45, a); d.text(470, 652, "റോബോട്ടിന് ഈ തൊലി ഇല്ല", 40, A(RED, a))
            if t > wt(s, 24): cross(d, 870, 650, .7 * min(pop(t, wt(s, 24)), 1.1))

def dg_camera(d, s, t, k, u):
    if k == 0:
        ox, oy = 640, 520
        cam_a = 255 * fade(t, .1); camera(d, 150, 140, 1.2, cam_a)
        blocked = ease(seg(t, wt(s, 8), wt(s, 9) + .3))
        cone = [(190, 140), (ox - 120, oy - 90), (ox + 120, oy + 60)]
        d.poly(cone, fill=A((255, 214, 102), 90 * (1 - .6 * blocked)))
        d.rect(ox - 55, oy - 55, ox + 55, oy + 55, fill=A(RED, 255), r=16)  # the object
        if t > wt(s, 2) and t < wt(s, 5): pill(d, 150, 260, "ക്യാമറ", 40, INK, a=255 * fade(t, wt(s, 2)))
        down = ease(seg(t, wt(s, 5), wt(s, 6) + .2)); close = ease(seg(t, wt(s, 6) + .2, wt(s, 8)))
        claw(d, ox, lerp(330, oy + 40, down), lerp(120, 66, close), top=0)
        if blocked > .5:
            for sgn in (-1, 1):
                q = pop(t, wt(s, 9) + (.25 if sgn > 0 else 0))
                if q > .02: d.text(ox + sgn * 150, oy - 10, "?", 90, A(RED, 255 * min(q, 1)), ml=False, kind="b")
        if t > wt(s, 11): cross(d, 330, 300, 1.0 * min(pop(t, wt(s, 11)), 1.1))
        q = pop(t, wt(s, 12) - .3)
        if q > .02: pill(d, 640, 680, "തൊടുന്ന ഭാഗം കാണില്ല", 42, RED, a=255 * min(q, 1))
    else:
        # shirt buttoning with eyes closed: we can, the robot struggles
        card(d, 40, 30, 520, 700)
        d.poly([(140, 200), (280, 160), (420, 200), (440, 660), (120, 660)], fill=A(SHIRT, 255))
        d.poly([(230, 160), (280, 240), (330, 160)], fill=A(WHITE, 255))
        d.line([(280, 240), (280, 660)], A((60, 100, 170), 255), 5)
        for i in range(5): d.ell(296, 300 + i * 80, 11, 11, fill=A(WHITE, 255))
        f = ease(seg(t, wt(s, 15), wt(s, 17))); bx = lerp(380, 300, f); by = 620
        d.ell(bx, by, 22, 22, fill=A(SKIN, 255)); d.ell(bx - 30, by + 12, 22, 22, fill=A(SKIN, 255))
        # closed-eyes face
        d.ell(280, 95, 55, 55, fill=A(SKIN, 255))
        for ex in (258, 302): d.arc(ex, 92, 13, 8, 20, 160, A(INK, 255), 5)
        d.arc(280, 112, 16, 9, 20, 160, A((110, 30, 40), 255), 4)
        q = pop(t, wt(s, 18))
        if q > .02:
            a = 255 * min(q, 1); card(d, 570, 60, 970, 330, a)
            person_icon(d, 680, 200, .9, a); check(d, 860, 190, 1.2 * min(q, 1.1)); d.text(770, 295, "നമുക്ക് പറ്റും", 40, A(GREEN, a))
        q = pop(t, wt(s, 20))
        if q > .02:
            a = 255 * min(q, 1); card(d, 570, 380, 970, 650, a)
            robot_head(d, 680, 520, .9, a); cross(d, 860, 510, 1.1 * min(q, 1.1)); d.text(770, 615, "റോബോട്ടിന് പാട്", 40, A(RED, a))

def dg_learn(d, s, t, k, u):
    if k == 0:
        q = pop(t, .1); a = 255 * min(q, 1)
        card(d, 30, 40, 480, 680, a)
        person_icon(d, 255, 170, 1.1, a); d.text(255, 290, "നമ്മൾ", 46, A(INK, a))
        for i in range(2):
            qq = pop(t, wt(s, 1) + i * .5)
            if qq > .02:
                x = 170 + i * 170; d.rect(x - 60, 360, x + 60, 480, fill=A((236, 240, 246), a), r=20)
                if i == 0: cross(d, x, 420, .8 * min(qq, 1.1))
                else: check(d, x, 420, .9 * min(qq, 1.1))
        if t > wt(s, 5): pill(d, 255, 590, "1-2 തവണ", 46, GREEN, a=255 * fade(t, wt(s, 5)))
        q2 = pop(t, wt(s, 6) - .2); a2 = 255 * min(q2, 1)
        if q2 > .02:
            card(d, 520, 40, 970, 680, a2)
            robot_head(d, 745, 175, 1.1, a2); d.text(745, 290, "റോബോട്ട്", 46, A(INK, a2))
            f = ease(seg(t, wt(s, 9), wt(s, 12) + .3)); n = int(60 * f)
            for i in range(n):
                x = 570 + (i % 10) * 35; y = 350 + (i // 10) * 34
                if i == 59 and f >= 1: d.ell(x + 12, y + 12, 13, 13, fill=A(GREEN, a2))
                else: d.line([(x + 4, y + 4), (x + 20, y + 20)], A(RED, a2 * .8), 5); d.line([(x + 20, y + 4), (x + 4, y + 20)], A(RED, a2 * .8), 5)
            v = int(K.counter(t, wt(s, 9), wt(s, 12) + .3, 1, 1000))
            if f > 0: pill(d, 745, 610, f"{v:,}+ ശ്രമം" if f >= 1 else f"{v:,} ശ്രമം", 44, RED, a=a2)
    else:
        tt = t - K.ts(s, 1)
        # factory conveyor with a simple two-finger gripper picking boxes
        d.rect(30, 470, 970, 520, fill=A(DARKM, 255), r=25)
        for i in range(14):
            x = (i * 80 - tt * 120) % 1040 - 40; d.ell(x, 495, 14, 14, fill=A(METAL, 255))
        cyc = (tt % 2.6) / 2.6
        for j in range(4):
            bx = ((j * 260 + tt * 120) % 1040) - 80
            if abs(bx - 500) < 30 and .25 < cyc < .9: continue
            d.rect(bx - 45, 380, bx + 45, 468, fill=A((210, 160, 100), 255), r=10); d.line([(bx - 45, 410), (bx + 45, 410)], A((180, 130, 80), 255), 4)
        lift = math.sin(min(max((cyc - .25) / .65, 0), 1) * math.pi) * 120
        down = 1 - abs(cyc - .25) * 4 if cyc < .5 else 0
        gy = 300 + max(0, down) * 80 - lift * (cyc > .25); gap = 55 if (.2 < cyc < .9) else 95
        if .25 < cyc < .9: d.rect(455, gy + 2, 545, gy + 90, fill=A((210, 160, 100), 255), r=10)
        claw(d, 500, gy + 10, gap, top=0)
        q = pop(t, wt(s, 17) - .2)
        if q > .02: pill(d, 250, 120, "2 വിരൽ മാത്രം", 48, INK, a=255 * min(q, 1))
        q = pop(t, wt(s, 20))
        if q > .02:
            a = 255 * min(q, 1); d.rect(110, 570, 890, 700, fill=A(WHITE, a), r=40)
            for i in range(3):
                p = ((t * .9) + i / 3) % 1; d.ell(200, 635, 20 + p * 40, 20 + p * 40, outline=A(ORANGE, a * (1 - p)), width=5)
            d.ell(200, 635, 18, 18, fill=A(ORANGE, a)); d.text(540, 630, "സ്പർശനത്തിനായുള്ള ഓട്ടം", 44, A(INK, a))

K.DG.update(hook=dg_hook, paradox=dg_paradox, hand=dg_hand, touch=dg_touch, camera=dg_camera, learn=dg_learn)

# ------------------------------------------------------------------ cover overlay (photo is composited elsewhere) ---------
def overlay(path, src_w=1376, src_h=768, focus=(.5, .5), ring=(.5, .55), ring_r=120, zoom=1.0):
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
    if sys.argv[1:2] == ["--overlay"]:
        a = sys.argv[3:]; kw = {}
        if a: kw = dict(src_w=int(a[0]), src_h=int(a[1]), focus=(float(a[2]), float(a[3])), ring=(float(a[4]), float(a[5])), ring_r=int(a[6]))
        overlay(sys.argv[2], **kw)
    else: K.main(sys.argv[1:])
