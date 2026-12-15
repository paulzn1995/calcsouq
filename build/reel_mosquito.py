"""Simple animated explainer reel (1080x1920): "The world's deadliest animal: the mosquito and its six needles" (Malayalam).
Paulson picked this topic 15 Dec 2026 (option 2). Original script and drawings; no footage reused.
Usage: python3 reel_mosquito.py R1 R2 ... | --frame R3 6 out.png | --sheet out.jpg | --segments | --gaps
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, arrow, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE, WATER, SKIN, SKIN2
from reel_fx import seg, ease, back, lerp
from PIL import Image as _I
K.setup("youtube/reels/2026-12-15-mosquito", pad=1.8)
NIGHT = (26, 34, 66); NIGHT2 = (40, 52, 94); BODY = (66, 54, 52); BODY2 = (104, 88, 80); BLOOD = (206, 36, 46); VIOLET = (130, 80, 190)
PINK = (238, 178, 150); PINK2 = (222, 148, 120); LIME = (120, 200, 70); SAL = (60, 180, 150); LAMP = (255, 214, 130)

_kpill = K.pill
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    if a <= 3: return
    w = d.tlen(txt, size, ml) + 60; x = min(max(x, w / 2 + 4), 996 - w / 2)   # never cut at the panel edge
    if a >= 252: return _kpill(d, x, y, txt, size, bg, fg, 255, ml)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); _kpill(K.D2(lay), x, y, txt, size, bg, fg, 255, ml)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a / 255))); base.alpha_composite(lay)
def ppill(d, t, t0, x, y, txt, size=44, bg=INK, fg=WHITE):
    q = pop(t, t0)
    if q > .02: pill(d, x, y, txt, size * min(max(q, .5), 1.06), bg, fg, 255 * min(q, 1))
def wt(s, i):
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][0]
def we(s, i):
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][1]
def layer(d, a, fn):
    """Draw fn(d2) on its own layer and blend it with opacity a (0-1), so overlapping shapes fade as one."""
    if a <= .01: return
    if a >= .99: return fn(d)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); fn(K.D2(lay))
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a))); base.alpha_composite(lay)

# ------------------------------------------------------------------ drawings -------------------------------------------
def tube(d, pts, r0, r1, col, n=26):
    for i in range(n + 1):
        f = i / n; x, y = K.along(pts, f); r = lerp(r0, r1, f); d.ell(x, y, r, r, fill=col)

def mosquito(d, x, y, s=1.0, t=0.0, f=1, rot=0.0, belly=0.0, fly=True, male=False, sil=None):
    """Original side-view mosquito facing left (f=1) or right (f=-1). belly 0-1 = how full of blood. ~300 px wide at s=1."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + f * s * (px * ca - py * sa), y + s * (px * sa + py * ca))
    c1, c2 = (sil, sil) if sil else (BODY, BODY2); red = sil or tuple(int(lerp(BODY2[i], BLOOD[i], belly)) for i in range(3))
    # legs (three pairs, long and bent)
    for i, (hx, kx, ky, fx, fy) in enumerate(((-8, -70, -38, -104, 92), (6, 4, -46, -10, 104), (20, 84, -48, 130, 92))):
        for j in (0, 1):
            o = j * 16; w = math.sin(t * 7 + i + j) * 4 if fly else 0
            kn = P(kx + o, ky - j * 6 + w); ft = P(fx + o * 1.3 + (math.sin(t * 5 + i) * 6 if fly else 0), fy - (18 if fly else 0))
            d.line([P(hx, 14), kn, ft], c2 if j else c1, max(4.5 * s, 2))
            if not sil:
                for q in (.35, .7): m = (lerp(kn[0], ft[0], q), lerp(kn[1], ft[1], q)); d.ell(m[0], m[1], 4 * s, 4 * s, fill=(240, 236, 226))
    # abdomen
    a0, a1 = P(22, 12), P(142, 40 + 14 * belly); tube(d, [a0, a1], 20 * s, (12 + 8 * belly) * s, c1)
    tube(d, [P(44, 18), P(124, 36 + 12 * belly)], (13 + 16 * belly) * s, (9 + 13 * belly) * s, red)
    if not sil:
        for i in range(4):
            q = P(52 + i * 22, 14 + i * 5 - 10 * belly); e = P(50 + i * 22, 30 + i * 6 + 14 * belly); d.line([q, e], A(BODY, 190), 4 * s)
        if belly > .4: h = P(78, 20); d.ell(h[0], h[1], 8 * s, 5 * s, fill=(255, 150, 150))
    # wings
    flap = math.sin(t * 46) if fly else -.2
    for j, al in ((1, 110), (0, 160)):
        an = -.38 - .34 * flap * (.8 if j else 1) if fly else .12 + j * .06
        tip = (12 + math.cos(an) * 138, -14 + math.sin(an) * 138); nx, ny = -math.sin(an) * 22, math.cos(an) * 22
        mid = lambda q, w: (lerp(12, tip[0], q) + nx * w, lerp(-14, tip[1], q) + ny * w)
        poly = [P(*mid(*z)) for z in ((0, 0), (.3, -.7), (.65, -1), (.9, -.7), (1, 0), (.9, .6), (.6, .8), (.25, .5))]
        base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); D = K.D2(lay)
        D.poly(poly, fill=A(sil or (206, 222, 240), al + 40)); D.line([P(12, -14), P(*tip)], A(sil or (120, 140, 165), 200), 2.5 * s); base.alpha_composite(lay)
    # thorax, head
    for px, py, r in ((2, -2, 27), (-10, 0, 22), (12, 4, 23)): q = P(px, py); d.ell(q[0], q[1], r * s, r * s, fill=c1)
    if not sil:
        q = P(-2, -12); d.ell(q[0], q[1], 13 * s, 7 * s, fill=c2)
    h = P(-44, 14); d.ell(h[0], h[1], 18 * s, 18 * s, fill=c1)
    if not sil: e = P(-49, 10); d.ell(e[0], e[1], 10 * s, 11 * s, fill=(176, 50, 50)); e = P(-52, 6); d.ell(e[0], e[1], 3 * s, 3 * s, fill=WHITE)
    # antennae (feathery on the male) and proboscis
    for j in (0, 1):
        b, tp = P(-54, 4), P(-104, -26 + j * 20); d.line([b, tp], c2, 3 * s)
        if male:
            for q in (.3, .5, .7, .9):
                m = (lerp(b[0], tp[0], q), lerp(b[1], tp[1], q)); d.line([(m[0] - 4 * s, m[1] - 14 * s), m, (m[0] - 4 * s, m[1] + 14 * s)], c2, 2 * s)
    d.line([P(-56, 22), P(-96, 78)], c1, 5 * s)
    return P(-96, 78)

def lion(d, x, y, s=1.0):
    for i in range(14):
        an = i * math.pi * 2 / 14; d.ell(x + math.cos(an) * 84 * s, y + math.sin(an) * 84 * s, 34 * s, 34 * s, fill=(168, 92, 36))
    d.ell(x, y, 92 * s, 92 * s, fill=(168, 92, 36))
    for sx in (-1, 1): d.ell(x + sx * 56 * s, y - 58 * s, 22 * s, 22 * s, fill=(226, 160, 72)); d.ell(x + sx * 56 * s, y - 58 * s, 11 * s, 11 * s, fill=(150, 84, 40))
    d.ell(x, y, 70 * s, 72 * s, fill=(238, 178, 88)); d.ell(x, y + 32 * s, 38 * s, 28 * s, fill=(252, 226, 178))
    for sx in (-1, 1): d.ell(x + sx * 27 * s, y - 12 * s, 10 * s, 11 * s, fill=INK); d.ell(x + sx * 27 * s + 3 * s, y - 16 * s, 3 * s, 3 * s, fill=WHITE); d.line([(x + sx * 40 * s, y - 34 * s), (x + sx * 16 * s, y - 28 * s)], (150, 84, 40), 6 * s)
    d.poly([(x - 14 * s, y + 14 * s), (x + 14 * s, y + 14 * s), (x, y + 30 * s)], fill=(90, 50, 40)); d.line([(x, y + 28 * s), (x, y + 40 * s)], (90, 50, 40), 4 * s)
    d.arc(x - 13 * s, y + 38 * s, 13 * s, 9 * s, 0, 180, (90, 50, 40), 4 * s); d.arc(x + 13 * s, y + 38 * s, 13 * s, 9 * s, 0, 180, (90, 50, 40), 4 * s)

def snake(d, x, y, s=1.0, t=0.0):
    G, G2 = (70, 140, 80), (46, 100, 60)
    for i, (w, yy) in enumerate(((96, 70), (76, 42), (56, 16))): d.ell(x, y + yy * s, w * s, 26 * s, fill=G2); d.ell(x, y + (yy - 6) * s, (w - 4) * s, 22 * s, fill=G)
    sw = math.sin(t * 2.2) * 8 * s; pts = [(x + 10 * s, y + 10 * s), (x - 26 * s + sw * .3, y - 26 * s), (x + 6 * s + sw * .7, y - 62 * s), (x - 4 * s + sw, y - 92 * s)]
    tube(d, pts, 20 * s, 17 * s, G, 40)
    hx, hy = x - 4 * s + sw, y - 100 * s
    d.ell(hx, hy + 26 * s, 34 * s, 30 * s, fill=G); d.ell(hx, hy, 28 * s, 24 * s, fill=G)
    for sx in (-1, 1): d.ell(hx + sx * 12 * s, hy - 2 * s, 7 * s, 8 * s, fill=GOLD2); d.ell(hx + sx * 12 * s, hy - 2 * s, 2.6 * s, 6 * s, fill=INK)
    if math.sin(t * 5) > -.2: d.line([(hx, hy + 20 * s), (hx, hy + 42 * s)], RED, 4 * s); d.line([(hx - 8 * s, hy + 52 * s), (hx, hy + 42 * s), (hx + 8 * s, hy + 52 * s)], RED, 4 * s)

def germ(d, x, y, r, t, col=VIOLET, eyes=True):
    for i in range(9):
        an = i * math.pi * 2 / 9 + t * .8; ex, ey = x + math.cos(an) * r * 1.4, y + math.sin(an) * r * 1.4; d.line([(x, y), (ex, ey)], col, r * .16); d.ell(ex, ey, r * .17, r * .17, fill=col)
    d.ell(x, y, r, r, fill=col)
    if eyes:
        for sx in (-1, 1): d.ell(x + sx * r * .34, y - r * .1, r * .2, r * .24, fill=WHITE); d.ell(x + sx * r * .34, y - r * .06, r * .1, r * .12, fill=INK); d.line([(x + sx * r * .6, y - r * .5), (x + sx * r * .16, y - r * .34)], INK, r * .1)
        d.arc(x, y + r * .56, r * .3, r * .2, 190, 350, INK, r * .1)

def bedroom(d, t, sleeper=True, lamp=True):
    d.rect(0, 0, 1000, 720, fill=NIGHT, r=36); d.rect(0, 560, 1000, 720, fill=(52, 42, 60), r=36); d.rect(0, 560, 1000, 640, fill=(52, 42, 60))
    d.rect(70, 70, 330, 330, fill=(120, 92, 70), r=10); d.rect(86, 86, 314, 314, fill=(44, 66, 126)); d.ell(250, 150, 34, 34, fill=(250, 240, 200)); d.ell(264, 142, 30, 30, fill=(44, 66, 126))
    rnd = random.Random(3)
    for i in range(9): d.ell(rnd.uniform(100, 300), rnd.uniform(100, 300), 2.5, 2.5, fill=A(WHITE, 130 + 110 * math.sin(t * 2 + i)))
    d.line([(200, 86), (200, 314)], (120, 92, 70), 8); d.line([(86, 200), (314, 200)], (120, 92, 70), 8)
    d.rect(900, 360, 936, 640, fill=(110, 74, 52), r=8); d.rect(400, 560, 930, 620, fill=(110, 74, 52), r=8); d.rect(404, 610, 424, 670, fill=(90, 60, 44)); d.rect(910, 610, 930, 670, fill=(90, 60, 44))
    d.rect(400, 510, 905, 570, fill=(226, 230, 242), r=22)
    if sleeper: sleeper_(d, t)

def sleeper_(d, t):
    b = math.sin(t * 1.6) * 5
    d.rect(740, 466, 900, 530, fill=WHITE, r=30)
    d.ell(800, 466, 46, 42, fill=SKIN); d.chord(764, 416, 852, 508, 250, 70, K.HAIR); d.ell(838, 452, 18, 30, fill=K.HAIR)
    d.arc(780, 462, 10, 7, 10, 170, K.HAIR, 4); d.ell(756, 470, 8, 7, fill=SKIN2); d.ell(768, 488, 6, 5, fill=(110, 40, 40))
    d.chord(410, 430 - b, 780, 640, 180, 360, BLUE); d.rect(410, 526, 780, 562, fill=BLUE, r=12)
    for i in range(3): d.line([(470 + i * 90, 470 - b * .6 + abs(i - 1) * 16), (462 + i * 92, 556)], (84, 148, 236), 8)

def puff(d, x, y, r, a): 
    for dx, dy, q in ((-.5, .1, .7), (.5, .1, .7), (0, -.3, .8)): d.ell(x + dx * r, y + dy * r, r * q, r * q, fill=A((190, 206, 236), a))

# ------------------------------------------------------------------ scenes ---------------------------------------------
def dg_hook(d, s, t, k, u):
    t1 = K.ts(s, 1); g = fade(t, t1 - .15, .45)
    if g < 1:
        for i, x in enumerate((175, 500, 825)):
            q = min(pop(t, .02 + i * .16), 1.04); card(d, x - 148 * q, 190, x + 148 * q, 560)
        lion(d, 175, 370, 1.02 + .02 * math.sin(t * 3)); snake(d, 500, 390, 1.08, t)
        d.text(825, 385 + math.sin(t * 4) * 8, "?", 210 + 10 * math.sin(t * 4), RED, ml=False)
        d.text(175, 520, "സിംഹം", 42, INK); d.text(500, 520, "പാമ്പ്", 42, INK)
        for i, x in ((6, 175), (7, 500)):
            q = pop(t, wt(s, i) + .1)
            if q > .02: cross(d, x, 365, 3.4 * min(q, 1.08))
        ppill(d, t, .25, 500, 90, "ഏറ്റവും കൂടുതൽ ജീവനെടുക്കുന്നത്?", 48)
    if g > 0:
        def room(D):
            bedroom(D, t); z = ease(seg(t, wt(s, 13) - .1, wt(s, 13) + .5)); u_ = t - t1
            fx, fy = 560 - 60 * u_ + math.sin(u_ * 3.1) * 90, 250 + math.cos(u_ * 4.3) * 50
            layer(D, z, lambda E: E.rect(0, 0, 1000, 720, fill=NIGHT, r=36))
            D.ell(lerp(fx, 500, z), lerp(fy, 330, z), lerp(112, 320, z), lerp(88, 250, z), fill=LAMP)
            mosquito(D, lerp(fx, 480, z), lerp(fy, 310, z), lerp(.74, 1.9, z), t, belly=.9 * z + .1)
            if z > 0: ppill(D, t, wt(s, 13), 500, 640, "കൊതുക്!", 76, RED)
        layer(d, g, room)

def dg_deaths(d, s, t, k, u):
    g = fade(t, wt(s, 16) + .15, .35); base = 590
    if g < 1:
        d.rect(60, base, 940, base + 12, fill=GREY, r=6)
        d.text(500, 692, "ഒരു വർഷത്തെ മരണം (ഏകദേശം)", 38, SOFT)
        h1 = 66 * ease(seg(t, .2, 1.2)); d.rect(190, base - h1, 390, base, fill=GREEN, r=10)
        snake(d, 290, base - h1 - 104, .9, t); d.text(290, base + 52, "പാമ്പ്", 46, INK); ppill(d, t, wt(s, 5), 290, 232, "1 ലക്ഷം", 54, GREEN)
        g2 = ease(seg(t, wt(s, 8), wt(s, 13) + .4)); h2 = 66 * 7.3 * g2
        if g2 > 0:
            d.rect(600, base - h2, 820, base, fill=RED, r=10)
            for i in range(7):
                for j in range(3):
                    yy = base - 34 - i * 66
                    if base - h2 < yy - 26: K.person(d, 645 + j * 65, yy, 1.0, (255, 190, 190))
            d.text(710, base + 52, "കൊതുക്", 46, INK)
            ppill(d, t, wt(s, 12), 690, 66 + 4, "7 ലക്ഷത്തിലധികം!", 54, RED)
            mosquito(d, 500, 420 - 60 * g2 + math.sin(t * 3) * 14, .62, t, f=-1, belly=.8)
    if g > 0:
        def germs(D):
            card(D, 20, 20, 980, 700)
            mosquito(D, 480, 250, 1.95, t * .6, belly=.35, fly=True)
            for i, (gx, gy, c) in enumerate(((592, 278, VIOLET), (662, 302, ORANGE), (728, 326, LIME))):
                q = pop(t, wt(s, 19) + i * .22)
                if q > .02: germ(D, gx, gy + math.sin(t * 4 + i) * 5, 25 * min(q, 1.1), t + i, c, False)
            ppill(D, t, wt(s, 17), 170, 600, "കടി", 64, GREY)
            q = pop(t, wt(s, 17) + .35)
            if q > .02: cross(D, 310, 600, 1.6 * min(q, 1.1))
            for i in range(3):
                q = pop(t, wt(s, 20) + .1 + i * .15)
                if q > .02: germ(D, 520 + i * 60, 520, 24 * min(q, 1.1), t * (1 if i % 2 else -1) + i, (VIOLET, ORANGE, LIME)[i])
            ppill(D, t, wt(s, 20), 680, 620, "രോഗാണുക്കൾ!", 60, RED)
        layer(d, g, germs)

def dg_find(d, s, t, k, u):
    bedroom(d, t); t1, t2 = K.ts(s, 1), K.ts(s, 2); gx, gy = 690, 350
    warm = ease(seg(t, wt(s, 13) - .2, wt(s, 13) + .4))
    if warm > 0:
        for i in range(4): r = 62 + i * 32 + (t * 40) % 32; d.arc(800, 468, r, r, 0, 360, A(ORANGE, 220 * warm * (1 - i * .22)), 10)
    if k >= 1:
        for i in range(9):   # breath puffs drift from the mouth to the window side
            q = ((t - t1) * .28 + i / 9) % 1
            if (t - t1) * .28 + i / 9 < 1 and q > (t - t1) * .28 + .05: continue
            x = lerp(742, 190, q); y = 470 - 190 * math.sin(q * 1.9) + math.sin(q * 12 + t) * 16; puff(d, x, y, 16 + 30 * q, 190 * (1 - q * .55))
        if t < t2 + .6: ppill(d, t, wt(s, 8), 560, 120, "ശ്വാസം (CO2)", 54, (84, 110, 170))
    m0 = ease(seg(t, wt(s, 8), wt(s, 10) + .6)); m1 = ease(seg(t, wt(s, 11), wt(s, 13) + .3))
    if k == 0: mx, my = 400 + math.sin(t * 2.3) * 190, 330 + math.sin(t * 3.9) * 90
    else:
        ax, ay = 400 + math.sin(t1 * 2.3) * 190, 330 + math.sin(t1 * 3.9) * 90; mx, my = lerp(ax, 480, m0), lerp(ay, 300, m0)
        mx, my = lerp(mx, gx - 20, m1), lerp(my, gy, m1); mx += math.sin(t * 5) * 9; my += math.cos(t * 6) * 9
    f = -1 if k >= 1 else (1 if math.cos(t * 2.3) < 0 else -1)
    d.ell(mx, my, 104, 84, fill=A(LAMP, 60)); mosquito(d, mx, my, .78, t, f=f, belly=.1, sil=None)
    if k == 0:
        for i in range(3):
            q = pop(t, wt(s, 3) + i * .18)
            if q > .02: d.text(470 + i * 120, 120 + math.sin(t * 4 + i) * 10, "?", 120 * min(q, 1.1), GOLD2, ml=False)
    if k >= 2:
        ppill(d, t, wt(s, 13), 440, 90, "ചൂട്", 60, ORANGE)
        sm = fade(t, wt(s, 14) - .1)
        if sm > 0:
            for i in range(3):
                pts = [(870 + i * 34 + math.sin(j * .9 + t * 4 + i) * 10, 400 - j * 16) for j in range(11)]; d.line(pts, A(LIME, 235 * sm), 9)
        ppill(d, t, wt(s, 14), 700, 90, "മണം", 60, (84, 160, 50))

NEED = [(-96, "saw"), (-48, "spread"), (-13, "straw"), (17, "spit"), (50, "spread"), (98, "saw")]
COLS = {"saw": ORANGE, "spread": BLUE, "straw": BLOOD, "spit": SAL}
def dg_needles(d, s, t, k, u):
    cx, sk = 340, 400; act = {1: "saw", 2: "spread", 3: "straw", 4: "spit"}.get(k)
    cut = ease(seg(t, wt(s, 8), we(s, 10))); wide = ease(seg(t, wt(s, 13), we(s, 14) - .4)); deep = ease(seg(t, wt(s, 15), wt(s, 18))); sp = ease(seg(t, wt(s, 21), wt(s, 22)))
    d.rect(10, sk, 670, 712, fill=PINK, r=26); d.rect(10, sk, 670, sk + 34, fill=PINK2, r=14)                     # skin cross-section
    d.rect(10, 600, 670, 672, fill=(168, 26, 40)); d.rect(10, 608, 670, 664, fill=BLOOD)
    for i in range(9): x = 28 + ((t * 70 + i * 68) % 618); d.ell(x, 636 + math.sin(i * 2.1) * 12, 15, 10, fill=(240, 110, 110))
    gw = 26 * cut + 66 * wide
    if cut > 0: d.poly([(cx - gw, sk - 2), (cx + gw, sk - 2), (cx + gw * .45, sk + 110 * cut), (cx, sk + 60 + 130 * max(cut * .5, wide)), (cx - gw * .45, sk + 110 * cut)], fill=(150, 62, 58))
    # head
    d.ell(cx, 70, 120, 96, fill=BODY)
    for sx in (-1, 1):
        d.ell(cx + sx * 70, 70, 52, 62, fill=(176, 50, 50))
        for i in range(3):
            for j in range(3): d.ell(cx + sx * 70 + (i - 1) * 24, 70 + (j - 1) * 28, 8, 9, fill=(220, 100, 96))
    d.poly([(cx - 70, 140), (cx + 70, 140), (cx + 50, 182), (cx - 50, 182)], fill=BODY)
    for i, (ox, kind) in enumerate(NEED):
        q = pop(t, wt(s, 4) - .3 + i * .17 if k == 0 else -1)
        if q <= .02: continue
        col = COLS[kind] if (act in (None, kind)) else tuple(int(lerp(c, 205, .62)) for c in COLS[kind])
        x1 = cx + ox; tip = sk - 34
        if kind == "saw": tip = lerp(tip, sk + 62, cut) + (math.sin(t * 22 + (0 if ox < 0 else math.pi)) * 22 if act == "saw" else 0); x1 = cx + ox * lerp(1, .42, cut) * (1 + .75 * wide)
        if kind == "spread": tip = lerp(tip, sk + 70, ease(seg(t, wt(s, 11), wt(s, 13)))); x1 = cx + (math.copysign(24, ox) if k >= 2 else ox) * (1 + 1.5 * wide if k >= 2 else 1)
        if kind == "straw": tip = lerp(tip, 628, deep)
        if kind == "spit": tip = lerp(tip, 606, sp)
        y1 = lerp(182, tip, min(q, 1)); x0 = cx + ox * .42
        d.line([(x0, 178), (x1, 250), (x1, y1)], col, 13 if act == kind or act is None else 10)
        if kind == "saw":
            for j in range(5): yy = y1 - 12 - j * 18; sg = -1 if ox < 0 else 1; d.poly([(x1 + sg * 5, yy - 8), (x1 + sg * 19, yy), (x1 + sg * 5, yy + 8)], fill=col)
        elif kind == "straw" and deep > .9:
            for j in range(7): f = (t * .9 + j / 7) % 1; d.ell(x1, lerp(618, 196, f), 8, 11, fill=(255, 150, 150))
        elif kind == "spit" and sp > .9:
            for j in range(5):
                f = (t * .8 + j / 5) % 1; d.ell(x1, lerp(200, 596, f), 7, 10, fill=(190, 255, 232))
            for j in range(4): f = (t * .7 + j / 4) % 1; d.ell(x1 + f * 190, 630 + math.sin(j * 2) * 12, 13 * (1 - f * .5), 13 * (1 - f * .5), fill=A(SAL, 255 * (1 - f * .6)))
        else: d.poly([(x1 - 7, y1 - 4), (x1 + 7, y1 - 4), (x1, y1 + 16)], fill=col)
    if act == "spread" and wide > .05:
        arrow(d, (cx - 120, sk - 60), (cx - 120 - 110 * wide, sk - 60), BLUE, 14); arrow(d, (cx + 120, sk - 60), (cx + 120 + 110 * wide, sk - 60), BLUE, 14)
    if k == 0 and t < wt(s, 4): q = ease(seg(t, .1, .5)) * (1 - ease(seg(t, wt(s, 4) - .3, wt(s, 4)))); d.line([(cx, 176), (cx, 176 + 190 * q)], INK, 15)
    # running list on the right
    if k == 0:
        n = min(6, max(0, int((t - wt(s, 4) + .3) / .17) + 1)) if t > wt(s, 4) - .3 else 1
        d.text(835, 290, str(n), 260, RED, ml=False); d.text(835, 440, "സൂചി" if n == 1 else "സൂചികൾ", 64, INK)
    else:
        rows = (("2", "മുറിക്കും", "saw", 6), ("2", "അകറ്റും", "spread", 11), ("1", "കുടിക്കും", "straw", 15), ("1", "ഉമിനീർ", "spit", 21))
        for i, (n, lab, kind, w) in enumerate(rows):
            q = pop(t, wt(s, w))
            if q <= .02: continue
            on = act == kind; y = 110 + i * 160; x = 836
            d.rect(x - 150 * min(q, 1.04), y - 62, x + 150 * min(q, 1.04), y + 62, fill=COLS[kind] if on else tuple(int(lerp(c, 225, .72)) for c in COLS[kind]), r=34)
            d.text(x - 108, y, n, 78, WHITE if on else COLS[kind], ml=False); d.text(x + 32, y + 4, lab, 44, WHITE if on else INK)

def dg_saliva(d, s, t, k, u):
    t1, t2 = K.ts(s, 1), K.ts(s, 2)
    def vessel(D, y0, y1):
        D.rect(0, y0 - 18, 1000, y1 + 18, fill=(150, 24, 38), r=30); D.rect(0, y0, 1000, y1, fill=BLOOD, r=20)
    if k == 0:
        d.rect(0, 120, 1000, 720, fill=PINK, r=36); d.rect(0, 120, 1000, 160, fill=PINK2, r=20); vessel(d, 330, 600)
        d.rect(380, 0, 424, 420, fill=SAL, r=12); d.rect(394, 0, 410, 420, fill=(190, 255, 232), r=8)
        g = ease(seg(t, wt(s, 2), we(s, 4))); rnd = random.Random(5)
        for i in range(16):
            x = (t * lerp(20, 190, g) + i * 64) % 1060 - 30; y = 350 + (i * 83) % 230; d.ell(x, y, 30, 20, fill=(238, 96, 100)); d.ell(x, y, 13, 8, fill=(206, 60, 70))
        for i in range(12):  # clot breaking up
            an = rnd.uniform(0, 6.3); r0 = rnd.uniform(0, 80); r = r0 + g * 420
            if g < .98: d.ell(690 + math.cos(an) * r, 470 + math.sin(an) * r0 * (1 + g), 34 * (1 - g * .6), 30 * (1 - g * .6), fill=A((120, 14, 28), 255 * (1 - g)))
        for i in range(8): f = (t * .6 + i / 8) % 1; d.ell(402 + f * 420, 430 + math.sin(i * 1.7 + f * 3) * 80 * f, 17 * (1 - f * .4), 17 * (1 - f * .4), fill=A(SAL, 255 * (1 - f * .5)))
        ppill(d, t, wt(s, 1), 610, 60, "ഉമിനീർ", 56, SAL); ppill(d, t, wt(s, 3), 500, 662, "കട്ടപിടിക്കില്ല", 54)
    elif k == 1:
        card(d, 20, 40, 980, 700, fill=(255, 250, 240)); g = ease(seg(t, t1, t1 + .9)); sh = math.sin(t * 24) * 3 * g
        d.rect(-10 + 30, 330, 800, 560, fill=SKIN, r=100); d.ell(800, 445, 120, 108, fill=SKIN)
        for i in range(4): d.rect(850, 352 + i * 50, 965, 394 + i * 50, fill=SKIN, r=20)
        d.rect(20, 310, 170, 580, fill=TEAL, r=30)
        bx, by = 460 + sh, 356; d.ell(bx, by + 24, 130 * g, 72 * g, fill=(226, 130, 104)); d.ell(bx, by + 10, 92 * g, 60 * g, fill=(232, 92, 82)); d.ell(bx, by - 8, 9, 9, fill=(120, 20, 30))
        for i in range(6):
            an = math.radians(-160 + i * 28); r0, r1 = 120 + 10 * math.sin(t * 12 + i), 168 + 10 * math.sin(t * 12 + i)
            d.line([(bx + math.cos(an) * r0, by + math.sin(an) * r0), (bx + math.cos(an) * r1, by + math.sin(an) * r1)], A(RED, 255 * g), 9)
        ppill(d, t, wt(s, 6), 460, 130, "ചൊറിച്ചിൽ!", 66, RED)
        fx = 600 + math.sin(t * 13) * 34   # scratching hand
        q = fade(t, wt(s, 6))
        if q > 0:
            for i in range(4): d.line([(fx + 96 + i * 26, 250 - i * 8), (fx + i * 26, 330 + i * 6)], SKIN2, 27)
            d.ell(fx + 150, 214, 76, 62, fill=SKIN2); d.line([(fx + 170, 200), (940, 90)], SKIN2, 74)
    else:
        d.rect(0, 120, 1000, 720, fill=PINK, r=36); d.rect(0, 120, 1000, 160, fill=PINK2, r=20); vessel(d, 440, 640)
        for i in range(12): x = (t * 120 + i * 88) % 1060 - 30; y = 466 + (i * 71) % 150; d.ell(x, y, 26, 17, fill=(238, 96, 100))
        d.rect(250, 0, 330, 480, fill=(150, 215, 200), r=26); d.rect(264, 0, 316, 480, fill=(214, 250, 240), r=20)
        for i in range(7):
            f = ((t - t2) * .42 - i * .13)
            if f < 0: continue
            f = f % 1.15
            x, y = (290, lerp(-30, 520, f / .5)) if f < .5 else (lerp(290, 1060, (f - .5) / .65), 530 + math.sin(f * 14 + i) * 44)
            germ(d, x, y, 23 if f < .5 else 30, t + i, VIOLET if i % 2 else (90, 170, 50), f > .5)
        ppill(d, t, wt(s, 8), 560, 70, "മലേറിയ", 58, VIOLET); ppill(d, t, wt(s, 9), 840, 70, "ഡെങ്കി", 58, (90, 170, 50))
        q = pop(t, wt(s, 12))
        if q > .02: arrow(d, (480, 210), (480, 210 + 170 * min(q, 1.05)), RED, 24); pill(d, 740, 290, "ഇതേ വഴി!", 58, RED, a=255 * min(q, 1))

def egg(d, x, y, s=1.0, rot=0): tube(d, [(x - 10 * s, y), (x + 10 * s, y)], 6 * s, 6 * s, (40, 36, 44), 6)
def larva(d, x, y, s, t):
    pts = [(x + math.sin(t * 8 + j * .8) * 12 * s, y + j * 11 * s) for j in range(8)]; tube(d, pts, 7 * s, 13 * s, (150, 120, 84), 24); d.ell(pts[-1][0], pts[-1][1], 16 * s, 14 * s, fill=(120, 90, 62))
def pupa(d, x, y, s, t):
    y += math.sin(t * 4) * 4 * s; d.ell(x, y, 26 * s, 24 * s, fill=(112, 84, 60)); tube(d, [(x + 14 * s, y + 10 * s), (x + 30 * s, y + 34 * s), (x + 8 * s, y + 48 * s)], 12 * s, 5 * s, (112, 84, 60), 20); d.ell(x - 10 * s, y - 4 * s, 5 * s, 6 * s, fill=INK)

def dg_water(d, s, t, k, u):
    if k == 0:
        for i, (x, w) in enumerate(((255, 1), (745, 2))):
            q = min(pop(t, .05 + i * .15), 1.03); card(d, x - 230 * q, 30, x + 230 * q, 470)
        mosquito(d, 270, 190, 1.2, t, belly=.9); mosquito(d, 745, 190, 1.2, t + 1, male=True)
        d.text(255, 410, "പെൺകൊതുക്", 48, INK); d.text(745, 410, "ആൺകൊതുക്", 48, INK)
        q = pop(t, wt(s, 1))
        if q > .02: pill(d, 255, 340, "കടിക്കും", 44, RED, a=255 * min(q, 1))
        q = pop(t, wt(s, 2))
        if q > .02: pill(d, 745, 340, "കടിക്കില്ല", 44, GREEN, a=255 * min(q, 1))
        q = pop(t, wt(s, 4) - .1); q2 = pop(t, wt(s, 3))
        if q2 > .02:
            al = min(q2, 1); d.ell(250, 610, 44 * al, 44 * al, fill=BLOOD); d.poly([(250 - 38 * al, 588), (250 + 38 * al, 588), (250, 520)], fill=BLOOD); arrow(d, (330, 600), (330 + 190 * al, 600), INK, 14)
            for i in range(12): 
                if t > wt(s, 3) + .2 + i * .06: egg(d, 590 + (i % 4) * 54, 562 + (i // 4) * 38, 1.35)
            pill(d, 880, 600, "മുട്ട", 54, INK, a=255 * al)
    elif k == 1:
        d.rect(0, 560, 1000, 600, fill=(176, 140, 100), r=10); t1 = K.ts(s, 1)
        # flower pot in a saucer, coconut shell, bottle cap: all holding a little water
        q = min(pop(t, t1 - .1), 1.03); y = 560
        d.poly([(130, 330), (330, 330), (300, 520), (160, 520)], fill=(196, 98, 62)); d.rect(116, 312, 344, 352, fill=(212, 114, 76), r=10)
        for i in range(7): an = math.radians(-160 + i * 23); d.line([(230, 316), (230 + math.cos(an) * 120, 316 + math.sin(an) * (130 + 10 * math.sin(t * 2 + i)))], (60, 150, 80), 13)
        d.poly([(80, 510), (380, 510), (350, 560), (110, 560)], fill=(170, 80, 50)); d.ell(230, 512, 150, 18, fill=WATER); 
        d.chord(450, 420, 690, 660 - 100 + 60, 0, 180, (110, 74, 48)); d.ell(570, 520, 120, 26, fill=(246, 240, 226)); d.ell(570, 522, 100, 19, fill=WATER)
        d.rect(800, 520, 910, 560, fill=RED, r=8); d.ell(855, 522, 55, 13, fill=(250, 120, 110)); d.ell(855, 523, 45, 9, fill=WATER)
        for (x, yy, r) in ((230, 512, 110), (570, 522, 70), (855, 523, 30)): f = (t * .8) % 1; d.arc(x, yy, r * f, r * f * .14, 0, 360, A(WHITE, 230 * (1 - f)), 4)
        path = [(900, 120), (570, 400)]; g = ease(seg(t, t1, wt(s, 8))); mx, my = K.along(path, g) if g > 0 else path[0]
        mosquito(d, mx + 10, my + math.sin(t * 6) * 5, .85, t, belly=.8)
        if g >= 1:
            for i in range(10):
                if t > wt(s, 8) + i * .09: egg(d, 500 + (i % 5) * 35, 494 + (i // 5) * 17, .85)
        for i, (x, lab) in enumerate(((230, "ചെടിച്ചട്ടി"), (570, "ചിരട്ട"), (855, "അടപ്പ്"))): ppill(d, t, t1 + .35 + i * .35, x, 652, lab, 44)
        ppill(d, t, wt(s, 9), 330, 80, "ഇത്തിരി വെള്ളം മതി", 52, BLUE)
    elif k == 2:
        t2 = K.ts(s, 2); g = seg(t, t2, wt(s, 18)); day = max(1, round(10 * ease(g)))
        d.rect(0, 420, 1000, 620, fill=(170, 210, 242), r=30); K.waves(d, 14, 986, 420, t, WATER, 8)
        xs = (130, 370, 610, 850); labs = ("മുട്ട", "ലാർവ", "പ്യൂപ്പ", "കൊതുക്")
        for i, x in enumerate(xs):
            q = pop(t, lerp(t2, wt(s, 18) - .25, i / 3))
            if i < 3: f = ease(seg(g, i / 3 + .06, i / 3 + .28)); 
            if i < 3 and f > 0: arrow(d, (x + 82, 340), (x + 82 + 76 * f, 340), INK, 11)
            if q <= .02: continue
            z = min(q, 1.08)
            if i == 0:
                for j in range(9): egg(d, x - 50 + (j % 3) * 50, 402 + (j // 3) * 30, 1.2 * z)
            if i == 1: larva(d, x - 26, 446, 1.15 * z, t); larva(d, x + 34, 462, 1.0 * z, t + 1)
            if i == 2: pupa(d, x, 476, 1.4 * z, t)
            if i == 3: mosquito(d, x + 6, 330 + math.sin(t * 5) * 8, .85 * z, t, belly=.1)
            d.text(x, 668, labs[i], 46, INK)
        card(d, 330, 20, 670, 230); d.rect(330, 20, 670, 76, fill=RED, r=28); d.rect(330, 50, 670, 76, fill=RED); d.text(500, 50, "ദിവസം", 38, WHITE); 
        txt = str(day) if g < 1 else "7-10"; d.text(500, 156, txt, 112, INK, ml=False)
    else:
        t3 = K.ts(s, 3); g = ease(seg(t, wt(s, 22) - .1, wt(s, 23) + .5)); d.rect(0, 660, 1000, 700, fill=(96, 160, 90), r=12)
        # weekly calendar
        card(d, 30, 40, 530, 330); d.rect(30, 40, 530, 120, fill=RED, r=34); d.rect(30, 86, 530, 120, fill=RED); d.text(280, 84, "ആഴ്ചയിൽ 1 ദിവസം", 46, WHITE)
        for i in range(7):
            x = 76 + i * 68; q = pop(t, t3 + .1 + i * .06)
            if q > .02: d.rect(x - 28 * min(q, 1), 190, x + 28 * min(q, 1), 260, fill=(232, 236, 244) if i != 6 else GOLD2, r=12)
            if i == 6 and t > wt(s, 21): check(d, x, 226, .62)
        # bucket tipping
        an = -1.75 * g; px, py = 650, 472; ca, sa = math.cos(an), math.sin(an)
        def B(x, y): return (px + x * ca - y * sa, py + x * sa + y * ca)
        if g > .35:
            f = min((g - .35) / .4, 1); sx, sy = B(-6, -2); run = 1 - ease(seg(t, wt(s, 24) + .7, wt(s, 24) + 1.4))
            d.poly([(sx - 24 * run, sy), (sx + 18 * run, sy - 6), (sx - 20 + 12 * run, lerp(sy, 664, f)), (sx - 70 + 20 * (1 - run), lerp(sy, 664, f))], fill=A(WATER, 235 * max(run, .02)))
            d.ell(sx - 60, 668, 210 * f, 20 * f, fill=A(WATER, 220))
            for i in range(4): egg(d, sx - 150 + i * 60, 668, 1.0)
        d.poly([B(0, 0), B(210, 0), B(180, 190), B(30, 190)], fill=(60, 120, 200)); d.line([B(-6, 0), B(216, 0)], (40, 90, 160), 18)
        if g < .5: q = [B(12, 2), B(198, 2)]; d.line(q, WATER, 12)
        q = pop(t, wt(s, 22))
        mosquito(d, 800, 120, .8, t, belly=.2)
        if t > wt(s, 23): cross(d, 806, 134, 2.5 * min(pop(t, wt(s, 23)), 1.08))
        ppill(d, t, wt(s, 22), 270, 420, "വെള്ളം കളയൂ", 60, BLUE)

K.DG.update(hook=dg_hook, deaths=dg_deaths, find=dg_find, needles=dg_needles, saliva=dg_saliva, water=dg_water)
if __name__ == "__main__":
    if sys.argv[1:2] == ["--photo"]: K.photo_cover(sys.argv[3], sys.argv[2], K.COVER["l1"], K.COVER["l2"], K.COVER["sub"], focus=(.5, .5), ring=(.36, .70), ring_r=92, adir=(1, .55))
    else: K.main(sys.argv[1:])
