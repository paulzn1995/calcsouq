"""Simple animated explainer reel (1080x1920): "Free airport lounge with your card: who really pays?" (Malayalam).
Paulson asked for this topic 13 Dec 2026 (option 3, second round). Original script and drawings (inspired by a trending
English explainer on the subject; no footage reused). No bank, card-network or airline logos.
Usage: python3 reel_airport_lounge.py R1 R2 ... | --frame R3 6 out.png | --sheet out.jpg | --segments | --gaps | --overlay out.png
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, arrow, along, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE, SKIN
from reel_fx import seg, ease, back, lerp
K.setup("youtube/reels/2026-12-13-airport-lounge", pad=1.8)
WALL = (246, 236, 220); WOOD = (150, 104, 70); LEATHER = (120, 78, 52); LEATHER2 = (96, 60, 40); NIGHT = (30, 44, 80)
CARDG = (214, 172, 70); CARDT = (30, 150, 160); PAPER = (252, 250, 244)

from PIL import Image as _I
_kpill = K.pill
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    if a <= 3: return
    if a >= 252: return _kpill(d, x, y, txt, size, bg, fg, 255, ml)
    base = d.d._image; lay = _I.new("RGBA", base.size, (0, 0, 0, 0)); _kpill(K.D2(lay), x, y, txt, size, bg, fg, 255, ml)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a / 255))); base.alpha_composite(lay)
def wt(s, i):
    w = K.WORDS[s]; return w[min(i, len(w) - 1)][0]

# ------------------------------------------------------------------ drawing helpers ---------------------------------------
def person_icon(d, x, y, s=1.0, a=255, col=BLUE):
    d.ell(x, y - 40 * s, 30 * s, 30 * s, fill=A(SKIN, a)); d.rect(x - 46 * s, y - 4 * s, x + 46 * s, y + 70 * s, fill=A(col, a), r=30 * s)

def pay_card(d, x, y, w=220, h=140, col=CARDG, a=255, label="", ml=False):
    d.rect(x - w / 2 + 5, y - h / 2 + 8, x + w / 2 + 5, y + h / 2 + 8, fill=A((0, 0, 0), a * .12), r=18)
    d.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=A(col, a), r=18)
    d.rect(x - w / 2 + 22, y - h / 2 + 34, x - w / 2 + 70, y - h / 2 + 70, fill=A((240, 220, 150), a), r=8)
    d.line([(x - w / 2 + 22, y + h / 2 - 30), (x + w / 2 - 60, y + h / 2 - 30)], A(WHITE, a * .7), 7)
    if label: d.text(x + w / 2 - 20, y - h / 2 + 30, label, 22, A(WHITE, a), anchor="rm", ml=ml, kind="b")

def sofa(d, x, y, s=1.0, a=255):
    d.rect(x - 80 * s, y - 70 * s, x + 80 * s, y, fill=A(LEATHER2, a), r=24 * s)
    d.rect(x - 95 * s, y - 30 * s, x + 95 * s, y + 25 * s, fill=A(LEATHER, a), r=20 * s)
    for sx in (-1, 1): d.rect(x + sx * 95 * s - 20 * s, y - 50 * s, x + sx * 95 * s + 20 * s, y + 25 * s, fill=A(LEATHER2, a), r=14 * s)

def plate(d, x, y, r=34, a=255, food=(230, 120, 60)):
    d.ell(x, y, r, r * .5, fill=A(WHITE, a), outline=A((210, 210, 214), a), width=3)
    d.ell(x, y - 4, r * .55, r * .25, fill=A(food, a))

def wifi(d, x, y, s=1.0, a=255, col=BLUE):
    for i, r in enumerate((70, 48, 26)): d.arc(x, y, r * s, r * s, 225, 315, A(col, a), 9 * s)
    d.ell(x, y - 4 * s, 8 * s, 8 * s, fill=A(col, a))

def plane(d, x, y, s=1.0, a=255, col=(240, 244, 250)):
    d.ell(x, y, 120 * s, 22 * s, fill=A(col, a))
    d.poly([(x - 20 * s, y), (x + 30 * s, y), (x - 40 * s, y + 70 * s), (x - 70 * s, y + 70 * s)], fill=A(col, a))
    d.poly([(x - 95 * s, y - 5 * s), (x - 70 * s, y - 5 * s), (x - 110 * s, y - 55 * s), (x - 125 * s, y - 55 * s)], fill=A(col, a))
    for i in range(6): d.ell(x - 40 * s + i * 22 * s, y - 6 * s, 5 * s, 5 * s, fill=A((120, 170, 220), a))

def lounge_room(d, x0, y0, x1, y1, a=255, t=0.0):
    d.rect(x0, y0, x1, y1, fill=A(WALL, a), r=30)
    wx0, wy0, wx1, wy1 = x0 + 30, y0 + 30, x1 - 30, y0 + (y1 - y0) * .45
    d.rect(wx0, wy0, wx1, wy1, fill=A(NIGHT, a), r=16)
    for i in range(1, 4): xx = lerp(wx0, wx1, i / 4); d.line([(xx, wy0), (xx, wy1)], A((80, 90, 110), a), 6)
    px = wx0 + ((t * 40) % (wx1 - wx0 + 200)) - 100
    if wx0 + 60 < px < wx1 - 60: plane(d, px, (wy0 + wy1) / 2 + 10, .45, a)
    for i in range(8): d.ell(wx0 + 30 + i * (wx1 - wx0 - 60) / 7, wy1 - 14, 4, 4, fill=A((120, 180, 255), a))
    d.rect(x0, y1 - 40, x1, y1, fill=A(WOOD, a), r=20)

def bank(d, x, y, s=1.0, a=255):
    d.poly([(x - 110 * s, y - 70 * s), (x, y - 130 * s), (x + 110 * s, y - 70 * s)], fill=A((120, 130, 150), a))
    d.rect(x - 100 * s, y - 70 * s, x + 100 * s, y + 70 * s, fill=A((236, 238, 244), a))
    for i in range(4): d.rect(x - 80 * s + i * 50 * s, y - 55 * s, x - 62 * s + i * 50 * s, y + 55 * s, fill=A((190, 196, 210), a))
    d.rect(x - 115 * s, y + 60 * s, x + 115 * s, y + 80 * s, fill=A((120, 130, 150), a))
    d.text(x, y - 92 * s, "BANK", 26 * s, A(WHITE, a), ml=False, kind="b")

def lounge_bldg(d, x, y, s=1.0, a=255, door=1.0):
    d.rect(x - 120 * s, y - 110 * s, x + 120 * s, y + 80 * s, fill=A(WALL, a), r=20 * s)
    d.rect(x - 120 * s, y - 140 * s, x + 120 * s, y - 100 * s, fill=A(WOOD, a), r=14 * s)
    d.text(x, y - 120 * s, "LOUNGE", 26 * s, A(WHITE, a), ml=False, kind="b")
    d.rect(x - 40 * s, y - 50 * s, x + 40 * s, y + 80 * s, fill=A(NIGHT if door > .5 else (60, 66, 80), a), r=8 * s)

def coin(d, x, y, r=30, a=255, sym="₹"):
    if r < 4: return
    d.ell(x, y, r, r, fill=A(GOLD, a), outline=A((200, 140, 20), a), width=4)
    d.text(x, y + 1, sym, r * 1.1, A((120, 80, 10), a), ml=False, kind="b")

def bill(d, x, y, s=1.0, a=255, t=0.0):
    w, h = 220 * s, 300 * s
    d.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2)] + [(x + w / 2 - i * w / 8, y + h / 2 - (12 * s if i % 2 else 0)) for i in range(1, 9)], fill=A(PAPER, a))
    d.text(x, y - h / 2 + 40 * s, "BILL", 40 * s, A(INK, a), ml=False, kind="b")
    for i in range(4): d.line([(x - w / 2 + 25 * s, y - h / 2 + 90 * s + i * 34 * s), (x + w / 2 - 25 * s - (i % 2) * 40 * s, y - h / 2 + 90 * s + i * 34 * s)], A(GREY, a), 6 * s)
    d.text(x, y + h / 2 - 50 * s, "₹ ???", 44 * s, A(RED, a), ml=False, kind="b")

def lock(d, x, y, s=1.0, opened=0.0, a=255, col=INK):
    lift = 30 * s * opened
    d.arc(x + 22 * s * opened, y - 40 * s - lift, 34 * s, 40 * s, 180, 360, A(col, a), 12 * s)
    d.line([(x - 34 * s + 22 * s * opened, y - 40 * s - lift), (x - 34 * s + 22 * s * opened, y - 20 * s - lift * (1 - opened))], A(col, a), 12 * s) if opened < .5 else None
    d.line([(x + 34 * s + 22 * s * opened, y - 40 * s - lift), (x + 34 * s + 22 * s * opened, y - 20 * s)], A(col, a), 12 * s)
    d.rect(x - 50 * s, y - 20 * s, x + 50 * s, y + 60 * s, fill=A(GOLD if opened > .5 else col, a), r=14 * s)
    d.ell(x, y + 15 * s, 10 * s, 10 * s, fill=A(WHITE, a))

def phone(d, x, y, s=1.0, a=255):
    d.rect(x - 110 * s, y - 210 * s, x + 110 * s, y + 210 * s, fill=A(INK, a), r=30 * s)
    d.rect(x - 95 * s, y - 180 * s, x + 95 * s, y + 180 * s, fill=A(WHITE, a), r=16 * s)

# ------------------------------------------------------------------ scenes ---------------------------------------------
def dg_hook(d, s, t, k, u):
    ra = 255 * fade(t, .1)
    lounge_room(d, 30, 30, 970, 600, ra, t)
    q = pop(t, wt(s, 4))
    if q > .02:
        a = 255 * min(q, 1); d.rect(80, 410, 420, 450, fill=A(WOOD, a), r=10)
        for i, f in enumerate(((230, 120, 60), (120, 180, 80), (240, 200, 90))): plate(d, 140 + i * 110, 400, 40, a, f)
    q = pop(t, wt(s, 5))
    if q > .02: sofa(d, 640, 520, 1.1 * min(q, 1.05), 255)
    q = pop(t, wt(s, 6))
    if q > .02: wifi(d, 860, 400, 1.0 * min(q, 1.1), 255 * min(q, 1))
    # the card at the door
    e = ease(seg(t, .2, 1.2)) * (1 - ease(seg(t, wt(s, 3), wt(s, 3) + .4)))
    if e > .02:
        pay_card(d, lerp(-100, 500, e), 640, 240, 150, a=255 * e)
        if t > wt(s, 2): pill(d, 500, 520, "✓", 60, GREEN, ml=False, a=255 * e)
    q = pop(t, wt(s, 11))
    if q > .02: pill(d, 500, 650, "ഫ്രീ?", 56, RED, a=255 * min(q, 1))
    if k >= 1:
        f = ease(seg(t, K.ts(s, 1), K.ts(s, 1) + .6)); bill(d, 790, lerp(-200, 330, f), 1.05, 255)
        q = pop(t, wt(s, 16))
        if q > .02: pill(d, 790, 560, "ആര് അടയ്ക്കും?", 44, INK, a=255 * min(q, 1))

def dg_swipe(d, s, t, k, u):
    if k == 0:
        bank(d, 170, 170, 1.0, 255 * fade(t, .1)); lounge_bldg(d, 780, 470, 1.15, 255 * fade(t, .1))
        d.rect(0, 565, 1000, 580, fill=A((210, 214, 224), 255), r=6)
        # people walking into the lounge, one after another
        n_in = 0
        for i in range(6):
            t0 = .2 + i * 1.25; f = seg(t, t0, t0 + 1.5)
            if f <= 0: continue
            if f >= 1: n_in += 1; continue
            x = lerp(60, 780, f); person_icon(d, x, 470 + math.sin(f * 30) * 4, .9)
            pay_card(d, x + 52, 480, 60, 40, a=255)
        q = pop(t, wt(s, 5))
        if q > .02:
            a = 255 * min(q, 1); card(d, 330, 330, 560, 450, a)
            d.text(445, 368, "എൻട്രി", 34, A(INK, a)); d.text(445, 420, f"{n_in}", 50, A(BLUE, a), ml=False, kind="b")
        if t > wt(s, 8):  # a coin flies from the bank to the lounge for every entry
            for i in range(6):
                t0 = wt(s, 8) + i * .7; f = seg(t, t0, t0 + 1.1)
                if 0 < f < 1: x, y = along([(240, 170), (520, 120), (760, 300)], ease(f)); coin(d, x, y, 28)
            pill(d, 500, 650, "ബാങ്ക് പണം കൊടുക്കുന്നു", 46, GOLD, fg=INK, a=255 * fade(t, wt(s, 9)))
    else:
        for i, (x, title, big, sym, wi, wb) in enumerate(((260, "ഇന്ത്യയിൽ", "~₹800", "₹", 12, 16), (740, "വിദേശത്ത്", "$25–35", "$", 18, 22))):
            q = pop(t, wt(s, wi) - .1)
            if q <= .02: continue
            a = 255 * min(q, 1); card(d, x - 220, 80, x + 220, 600, a)
            d.text(x, 160, title, 50, A(INK, a))
            coin(d, x, 290, 70 * min(q, 1.05), a, sym)
            q2 = pop(t, wt(s, wb))
            if q2 > .02: d.text(x, 440, big, 84, A(RED, 255 * min(q2, 1)), ml=False, kind="b")
            if q2 > .02: d.text(x, 530, "ഒരു വിസിറ്റിന്", 38, A(SOFT, 255 * min(q2, 1)))
        if t > wt(s, 19): pill(d, 740, 660, "Priority Pass", 34, TEAL, ml=False, a=255 * fade(t, wt(s, 19)))

def dg_business(d, s, t, k, u):
    # boarding pass
    q = pop(t, .1); a = 255 * min(q, 1)
    d.rect(40, 70, 470, 330, fill=A(WHITE, a), r=26); d.rect(40, 70, 470, 140, fill=A(GOLD, a), r=26); d.rect(40, 110, 470, 140, fill=A(GOLD, a))
    d.text(255, 108, "BUSINESS", 44, A(INK, a), ml=False, kind="b")
    for i in range(3): d.line([(80, 190 + i * 40), (330 - i * 50, 190 + i * 40)], A(GREY, a), 9)
    plane(d, 400, 240, .35, a, col=(180, 190, 210))
    q = pop(t, wt(s, 4))
    if q > .02:
        pay_card(d, 255, 470, 200, 125, col=CARDT, a=255 * min(q, 1))
        if t > wt(s, 5): cross(d, 255, 470, 1.4 * min(pop(t, wt(s, 5)), 1.1))
        if t > wt(s, 5): pill(d, 255, 610, "കാർഡ് വേണ്ട", 42, INK, a=255 * fade(t, wt(s, 5)))
    # airline plane pays the lounge
    f = ease(seg(t, wt(s, 7), wt(s, 8) + .5))
    if f > 0: plane(d, lerp(1150, 780, f), 140, .9, 255, col=(236, 240, 248)); d.text(lerp(1150, 780, f), 230, "എയർലൈൻ", 40, INK)
    q = pop(t, wt(s, 10) - .3)
    if q > .02: lounge_bldg(d, 780, 520, .95, 255 * min(q, 1))
    if t > wt(s, 11):
        for i in range(4):
            g = ((t - wt(s, 11)) * .8 + i / 4) % 1; x, y = along([(860, 280), (880, 330), (800, 390)], g); coin(d, x, y, 24, 255 * (1 - g * .3), "$")
    if k >= 1:
        q = pop(t, wt(s, 16))
        if q > .02:
            a = 255 * min(q, 1); d.rect(540, 610, 1000, 710, fill=A(RED, a), r=40)
            d.text(770, 662, "$40–60 / ഒരാൾക്ക്", 44, A(WHITE, a))

def dg_bet(d, s, t, k, u):
    if k == 0:
        used = [0, 3, 7]
        for i in range(10):
            q = pop(t, wt(s, 4) + i * .06)
            if q <= .02: continue
            x = 130 + (i % 5) * 185; y = 170 + (i // 5) * 200; a = 255 * min(q, 1)
            is_used = i in used and t > wt(s, 7) + used.index(i) * .4 if i in used else False
            gone = t > wt(s, 9) and not (i in used)
            col = (226, 244, 232) if is_used else ((255, 244, 210) if gone and t > wt(s, 13) else (236, 240, 246))
            d.rect(x - 75, y - 80, x + 75, y + 80, fill=A(col, a), r=20, outline=A((210, 216, 228), a), width=3)
            d.text(x, y - 40, f"{i + 1}", 44, A(SOFT, a), ml=False, kind="b")
            if is_used: check(d, x, y + 30, .8)
            elif t > wt(s, 13): coin(d, x, y + 30, 32 * min(pop(t, wt(s, 13) + i * .05), 1.05), 255)
        if t > wt(s, 5): d.text(500, 40, "ഒരു വർഷം 10 ഫ്രീ വിസിറ്റ്", 42, A(INK, 255 * fade(t, wt(s, 5))))
        q = pop(t, wt(s, 9))
        if q > .02: pill(d, 500, 620, "ഉപയോഗിക്കാത്തത് = ലാഭം", 46, GOLD, fg=INK, a=255 * min(q, 1))
    else:
        d.rect(60, 330, 940, 380, fill=A(WOOD, 255), r=14)
        eaten = int(2 * ease(seg(t, wt(s, 17), wt(s, 20))))
        for i in range(10):
            x = 120 + (i % 5) * 80 + (i // 5) * 420; y = 300 - (i % 5 == 4) * 0
            if i < eaten: continue
            glow = t > wt(s, 22)
            if glow: d.ell(x, y, 48, 28, fill=A(GOLD2, 120))
            plate(d, x, y, 34)
        person_icon(d, 500, 520, 1.2); d.ell(540, 470, 22, 22, fill=A(SKIN, 255))
        for i in range(eaten): plate(d, 440 + i * 40, 600 - i * 18, 30)
        q = pop(t, wt(s, 14))
        if q > .02: pill(d, 500, 120, "ബുഫെ ഹോട്ടൽ പോലെ", 48, INK, a=255 * min(q, 1))
        q = pop(t, wt(s, 24))
        if q > .02:
            a = 255 * min(q, 1); pill(d, 820, 560, "ലാഭം", 52, GREEN, a=a)
            for i in range(5): coin(d, 760 + i * 30, 660 - (i % 2) * 14, 26, a)

def dg_crowd(d, s, t, k, u):
    if k == 0:
        lounge_room(d, 30, 30, 970, 600, 255, t)
        sofa(d, 300, 520, 1.0); sofa(d, 700, 520, 1.0)
        n = int(26 * ease(seg(t, wt(s, 4), wt(s, 8) + .3))); rnd = random.Random(3)
        spots = [(rnd.uniform(90, 910), rnd.uniform(330, 560)) for _ in range(26)]
        spots.sort(key=lambda p: p[1])
        cols = [BLUE, ORANGE, TEAL, (170, 90, 170), RED, GREEN]
        for i, (x, y) in enumerate(spots[:n]): person_icon(d, x, y, .55, 255, cols[i % len(cols)])
        q = pop(t, wt(s, 8))
        if q > .02: pill(d, 500, 90, "തിരക്ക്!", 56, RED, a=255 * min(q, 1))
        q = pop(t, wt(s, 9))
        if q > .02:
            a = 255 * min(q, 1); d.rect(560, 610, 980, 710, fill=A(WHITE, a), r=40)
            pay_card(d, 640, 660, 100, 64, a=a); d.text(820, 662, "ചെലവ് ₹0", 44, A(RED, a))
    else:
        months = ("മാസം 1", "മാസം 2", "മാസം 3")
        card(d, 40, 40, 620, 680)
        tot = 0
        for i, m in enumerate(months):
            f = ease(seg(t, wt(s, 21) + i * .5, wt(s, 21) + i * .5 + .7)); tot += 20000 * f
            x = 140 + i * 180; d.rect(x - 50, 560 - 380 * f, x + 50, 560, fill=A(BLUE, 255), r=14)
            d.text(x, 610, m, 34, INK)
        d.line([(80, 180), (580, 180)], A(RED, 255), 5)
        d.text(330, 105, f"₹{int(tot):,}", 60, A(RED if tot >= 59999 else INK, 255), ml=False, kind="b")
        op = ease(seg(t, wt(s, 26), wt(s, 27) + .3))
        q = pop(t, wt(s, 17))
        if q > .02:
            lock(d, 800, 380, 1.5 * min(q, 1.05), op, 255)
            d.text(800, 130, "നിബന്ധന", 48, A(INK, 255 * min(q, 1)))
        if op >= 1: pill(d, 800, 560, "ഫ്രീ ലൗഞ്ച് കിട്ടും", 40, GREEN, a=255 * fade(t, wt(s, 27) + .3))
        if t > wt(s, 19): d.text(800, 660, "ഉദാ: ചില കാർഡുകൾ", 32, A(SOFT, 255 * fade(t, wt(s, 19))))

def dg_tip(d, s, t, k, u):
    if k == 0:
        q = pop(t, .1)
        if q > .02:
            pay_card(d, 330, 260, 440 * min(q, 1.03), 280 * min(q, 1.03), col=CARDT, label="DEBIT · PLATINUM")
            d.text(330, 460, "റുപേ പ്ലാറ്റിനം ഡെബിറ്റ്", 42, INK)
        q = pop(t, wt(s, 6))
        if q > .02:
            a = 255 * min(q, 1); d.rect(640, 120, 920, 400, fill=A(WHITE, a), r=24); d.rect(640, 120, 920, 190, fill=A(RED, a), r=24); d.rect(640, 160, 920, 190, fill=A(RED, a))
            d.text(780, 158, "ഏപ്രിൽ", 40, A(WHITE, a)); d.text(780, 290, "1", 110, A(INK, a), ml=False, kind="b"); d.text(780, 370, "2026", 32, A(SOFT, a), ml=False, kind="b")
        q = pop(t, wt(s, 9))
        if q > .02:
            cross(d, 330, 260, 2.2 * min(q, 1.1))
            pill(d, 500, 620, "ഫ്രീ ലൗഞ്ച് നിർത്തി", 50, RED, a=255 * min(q, 1))
    else:
        phone(d, 230, 360, 1.3)
        d.text(230, 170, "ബാങ്ക് ആപ്പ്", 36, INK)
        for i, lab in enumerate(("ലൗഞ്ച് നിയമം", "ചെലവ് നിബന്ധന", "ബാക്കി വിസിറ്റ്")):
            y = 260 + i * 110; q = pop(t, wt(s, 17) + i * .45)
            d.rect(120, y - 40, 340, y + 40, fill=A((240, 244, 248), 255), r=14); d.text(250, y, lab, 28, INK)
            if q > .02: check(d, 150, y, .5 * min(q, 1.1))
        q = pop(t, wt(s, 21) - .2)
        if q > .02:
            a = 255 * min(q, 1); lounge_bldg(d, 760, 420, 1.1, a, door=0)
            if t > wt(s, 22): cross(d, 760, 420, 1.0 * min(pop(t, wt(s, 22)), 1.1))
            person_icon(d, 590, 520, 1.0, a)
            if t > wt(s, 24):
                d.ell(625, 440, 10, 15, fill=A((120, 180, 240), 255)); d.ell(555, 470, 8, 6, fill=A((240, 120, 120), 200)); d.ell(625, 470, 8, 6, fill=A((240, 120, 120), 200))
                pill(d, 700, 660, "നാണം കെടും!", 48, RED, a=255 * fade(t, wt(s, 24)))

K.DG.update(hook=dg_hook, swipe=dg_swipe, business=dg_business, bet=dg_bet, crowd=dg_crowd, tip=dg_tip)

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
