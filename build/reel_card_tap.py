"""Simple animated explainer reel (1080x1920): "How a card tap works" (Malayalam). Paulson picked this topic 12 Dec 2026.
Original script and drawings (inspired by a trending English explainer on the subject; no footage reused).
Usage: python3 reel_card_tap.py C1 C2 ... | --frame C3 6 out.png | --sheet out.jpg | --segments | --gaps
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explainer_kit as K
from explainer_kit import A, pop, fade, card, pill, arrow, along, check, cross, INK, SOFT, GOLD, GOLD2, RED, BLUE, GREEN, WHITE, GREY, TEAL, ORANGE
from reel_fx import seg, ease, back, lerp
K.setup("youtube/reels/2026-12-13-card-tap", pad=1.8)
COPPER = (205, 120, 60); CARD1 = (40, 70, 150); CARD2 = (70, 120, 210); DARK = (36, 40, 52)

# ------------------------------------------------------------------ drawing helpers ---------------------------------------
def bank_card(d, cx, cy, w, a=255, ang=0, coil=0.0, chip_glow=0.0, plastic=1.0, back_side=False):
    """A generic bank card (no brand). coil: 0..1 how much of the copper antenna is drawn; plastic: 0..1 opacity."""
    h = w * .63; x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rect(x0 + 8, y0 + 12, x1 + 8, y1 + 12, fill=A((0, 0, 0), a * .12), r=w * .06)
    if plastic < 1: d.rect(x0, y0, x1, y1, fill=A((235, 240, 248), a * (1 - plastic) * .9), r=w * .06, outline=A(GREY, a * (1 - plastic)), width=3)
    if plastic > 0:
        d.rect(x0, y0, x1, y1, fill=A(CARD1, a * plastic), r=w * .06)
        d.rect(x0, y0 + h * .55, x1, y1, fill=A(CARD2, a * plastic * .55), r=w * .06)
        if back_side:
            d.rect(x0, y0 + h * .14, x1, y0 + h * .32, fill=A((10, 10, 14), a * plastic))
        else:
            for i in range(4): d.rect(x0 + w * (.08 + i * .2), y0 + h * .72, x0 + w * (.23 + i * .2), y0 + h * .8, fill=A(WHITE, a * plastic * .7), r=4)
            for i in range(3): d.arc(x1 - w * .14, y0 + h * .3, w * (.03 + i * .03), w * (.03 + i * .03), -50, 50, A(WHITE, a * plastic * .8), max(2, w * .012))
    if coil > 0:  # copper antenna: rectangular spiral near the edge, drawn progressively
        pts = []
        for i in range(4):
            m = w * (.05 + i * .035)
            pts += [(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m + w * .035, y1 - m)]
        n = len(pts) - 1; f = coil * n; done = [pts[0]]
        for j in range(n):
            if f >= j + 1: done.append(pts[j + 1])
            elif f > j: q = f - j; done.append((lerp(pts[j][0], pts[j + 1][0], q), lerp(pts[j][1], pts[j + 1][1], q))); break
        if len(done) > 1: d.line(done, A(COPPER, a), max(3, w * .012))
    if not back_side:
        chx, chy = x0 + w * .2, y0 + h * .42
        if chip_glow > 0: d.ell(chx, chy, w * .16 * chip_glow + 4, w * .16 * chip_glow + 4, fill=A(GOLD2, 110 * chip_glow * a / 255))
        d.rect(chx - w * .07, chy - w * .055, chx + w * .07, chy + w * .055, fill=A(GOLD, a), r=6)
        d.line([(chx - w * .07, chy), (chx + w * .07, chy)], A((180, 130, 30), a), 2); d.line([(chx, chy - w * .055), (chx, chy + w * .055)], A((180, 130, 30), a), 2)
    return (x0 + w * .2, y0 + h * .42)

def terminal(d, cx, cy, s=1.0, a=255, screen=None, scol=GREEN):
    d.rect(cx - 95 * s + 6, cy - 150 * s + 10, cx + 95 * s + 6, cy + 150 * s + 10, fill=A((0, 0, 0), a * .12), r=30 * s)
    d.rect(cx - 95 * s, cy - 150 * s, cx + 95 * s, cy + 150 * s, fill=A(DARK, a), r=30 * s)
    d.rect(cx - 72 * s, cy - 128 * s, cx + 72 * s, cy - 40 * s, fill=A((210, 236, 222) if screen else (90, 110, 120), a), r=12 * s)
    if screen == "OK": check(d, cx, cy - 84 * s, .8 * s, GREEN, a)
    elif screen: d.text(cx, cy - 84 * s, screen, 34 * s, A(scol, a), ml=False, kind="b")
    for r in range(3):
        for c in range(3): d.rect(cx - 62 * s + c * 46 * s, cy - 18 * s + r * 44 * s, cx - 30 * s + c * 46 * s, cy + 12 * s + r * 44 * s, fill=A((90, 96, 112), a), r=8 * s)

def waves_from(d, x, y, t, a=255, n=4, rmax=260, col=BLUE):
    for i in range(n):
        f = ((t * .7) + i / n) % 1; r = 40 + f * rmax
        d.arc(x, y, r, r, -40, 40, A(col, a * (1 - f)), 8)

def bank(d, cx, cy, label, a=255, col=BLUE, hl=0.0):
    if hl > 0: d.ell(cx, cy, 120, 120, fill=A(GOLD2, 90 * hl))
    d.poly([(cx - 90, cy - 30), (cx, cy - 90), (cx + 90, cy - 30)], fill=A(col, a))
    for i in range(4): d.rect(cx - 72 + i * 44, cy - 22, cx - 50 + i * 44, cy + 40, fill=A(col, a))
    d.rect(cx - 95, cy + 44, cx + 95, cy + 62, fill=A(col, a), r=6)
    d.text(cx, cy + 108, label, 38, A(INK, a))

def phone(d, cx, cy, s=1.0, a=255, txt=None):
    d.rect(cx - 80 * s, cy - 150 * s, cx + 80 * s, cy + 150 * s, fill=A(DARK, a), r=26 * s)
    d.rect(cx - 68 * s, cy - 128 * s, cx + 68 * s, cy + 128 * s, fill=A((236, 242, 250), a), r=16 * s)
    if txt: d.text(cx, cy, txt, 40 * s, A(INK, a), ml=False, kind="b")

def code_str(seed):
    r = random.Random(seed); ch = "0123456789ABCDEF"
    return "".join(r.choice(ch) for _ in range(4)) + "-" + "".join(r.choice(ch) for _ in range(4))

# ------------------------------------------------------------------ scenes ---------------------------------------------
def dg_hook(d, s, t, k, u):
    t1, t2 = K.ts(s, 1), K.ts(s, 2)
    if k == 0:
        terminal(d, 760, 380, 1.1, screen="450.00" if t < 1.6 else "OK", scol=INK if t < 1.6 else GREEN)
        f = ease(seg(t, .3, 1.4)); cx = lerp(150, 495, f); cy = lerp(560, 300, f)
        bank_card(d, cx, cy, 300, ang=0)
        if t > 1.5:
            q = pop(t, 1.5); waves_from(d, 865, 270, t, 255 * min(q, 1), n=3, rmax=85, col=GREEN)
            pill(d, 300, 640, "പൈസ പോയി!", 50, GREEN, a=255 * min(q, 1))
    elif k == 1:
        bank_card(d, 500, 330, 560, plastic=.35)
        tt = t - t1
        q1 = pop(tt, .2); q2 = pop(tt, 1.4)
        if q1 > .02:  # battery icon crossed
            x, y = 330, 330; d.rect(x - 70, y - 40, x + 60, y + 40, outline=A(INK, 255 * min(q1, 1)), width=8, r=10); d.rect(x + 60, y - 16, x + 76, y + 16, fill=A(INK, 255 * min(q1, 1)), r=4)
            d.rect(x - 58, y - 28, x - 20, y + 28, fill=A(GREEN, 255 * min(q1, 1)), r=6); cross(d, x, y, 1.6 * min(q1, 1.1))
            d.text(x, y + 110, "ബാറ്ററി ഇല്ല", 44, A(RED, 255 * min(q1, 1)))
        if q2 > .02:  # plug crossed
            x, y = 670, 330; a = 255 * min(q2, 1)
            d.rect(x - 40, y - 30, x + 40, y + 40, fill=A(INK, a), r=12); d.rect(x - 26, y - 70, x - 12, y - 30, fill=A(INK, a)); d.rect(x + 12, y - 70, x + 26, y - 30, fill=A(INK, a))
            d.line([(x, y + 40), (x, y + 70), (x + 60, y + 90)], A(INK, a), 10); cross(d, x, y, 1.6 * min(q2, 1.1))
            d.text(x, y + 110, "വയറും ഇല്ല", 44, A(RED, a))
    else:
        tt = t - t2; bank_card(d, 500, 300, 460)
        q = pop(tt, .1); sc = min(q, 1.1) * (1 + .06 * math.sin(tt * 6))
        if q > .02: d.text(500, 300, "?", 260 * sc, A(RED, 255), ml=False, kind="b", stroke=8, sfill=WHITE)
        d.text(500, 620, "പിന്നെ എങ്ങനെ?", 60, A(INK, 255 * min(fade(tt, .4), 1)))

def dg_inside(d, s, t, k, u):
    t1 = K.ts(s, 1)
    pl = 1 - ease(seg(t, .4, 2.2)); coil = ease(seg(t, 1.6, 5.0))
    glow = pop(t, t1 + .2) if k >= 1 else 0
    cpt = bank_card(d, 500, 330, 700, coil=coil, plastic=pl, chip_glow=min(glow, 1) * (.7 + .3 * math.sin(t * 5)))
    if t < 2.4:  # dissolving drops
        for i in range(10):
            r = random.Random(i); x = 170 + r.random() * 660; y0 = 120 + r.random() * 100
            yy = y0 + ((t * 160 + i * 47) % 380); d.ell(x, yy, 9, 13, fill=A((120, 190, 240), 200 * (1 - seg(t, 1.8, 2.4))))
    if coil > .6: pill(d, 790, 650, "ആന്റിന = ചെമ്പ് കമ്പി", 38, COPPER, a=255 * min(fade(t, 3.6), 1))
    if k >= 1:
        q = pop(t, t1 + .2); x, y = cpt
        d.ell(x - 10, y - 200, 110 * min(q, 1), 110 * min(q, 1), fill=A(WHITE, 240), outline=A(GOLD, 255), width=6)
        if q > .3:
            d.rect(x - 70, y - 245, x + 50, y - 155, fill=A(GOLD, 255), r=10)
            for i in range(4): d.line([(x - 60 + i * 30, y - 245), (x - 60 + i * 30, y - 155)], A((170, 120, 20), 255), 3)
        d.line([(x - 10, y - 90), (x, y - 20)], A(GOLD, 255 * min(q, 1)), 6)
        pill(d, 225, 650, "ചിപ്പ് = കുഞ്ഞു കമ്പ്യൂട്ടർ", 38, INK, a=255 * min(q, 1))

def dg_power(d, s, t, k, u):
    t1, t2 = K.ts(s, 1), K.ts(s, 2)
    terminal(d, 190, 360, 1.05)
    waves_from(d, 285, 300, t, 255, n=5, rmax=520 if k == 0 else 300)
    if k == 0:
        bank_card(d, 790, 380, 300, coil=1, plastic=.25)
        pill(d, 600, 640, "അദൃശ്യ കാന്തിക തരംഗം", 44, BLUE, a=255 * min(fade(t, .6), 1))
    else:
        f = ease(seg(t, t1, t1 + 1.6)); cx = lerp(790, 520, f)
        on = seg(t, t1 + 1.4, t1 + 1.9)
        cpt = bank_card(d, cx, 360, 300, coil=1, plastic=.25, chip_glow=on * (.7 + .3 * math.sin(t * 6)))
        if on > 0:  # current running around the coil
            w = 300; h = w * .63; x0, y0, x1, y1 = cx - w / 2 + 15, 360 - h / 2 + 15, cx + w / 2 - 15, 360 + h / 2 - 15
            K.flow_dots(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], t, n=10, speed=.5, r=8, col=(255, 200, 40))
            pill(d, cx + 40, 160, "കറന്റ്! ചിപ്പ് ഉണർന്നു", 42, ORANGE, a=255 * on)
        if k == 1 and t > t1 + 4:  # wireless charger comparison
            q = pop(t, t1 + 4.5); a = 255 * min(q, 1)
            d.ell(910, 600, 70, 22, fill=A(GREY, a)); phone(d, 910, 540, .42, a)
            d.text(640, 600, "വയർലെസ് ചാർജർ പോലെ", 36, A(INK, a))
        if k == 2:
            q = fade(t, t2 + .2); a = 255 * q
            d.line([(285, 560), (cx - 150, 560)], A(RED, a), 8); d.line([(285, 540), (285, 580)], A(RED, a), 8); d.line([(cx - 150, 540), (cx - 150, 580)], A(RED, a), 8)
            pill(d, 600, 650, "കുറച്ച് സെ.മീ. മാത്രം", 46, RED, a=a)

def dg_code(d, s, t, k, u):
    t1 = K.ts(s, 1)
    if k == 0:
        terminal(d, 180, 330, .95)
        period = 1.6; n = int(max(0, t - .6) // period); ph = (max(0, t - .6) % period) / period
        cx = 400 - 120 * math.sin(math.pi * min(ph * 2, 1)) if t > .6 else 420
        bank_card(d, cx, 300, 220, chip_glow=1 if ph < .5 and t > .6 else 0)
        for i in range(min(n + 1, 4)):
            q = pop(t, .6 + i * period + .5)
            if q <= .02: continue
            y = 120 + i * 130; a = 255 * min(q, 1)
            d.rect(560, y - 50, 960, y + 50, fill=A(WHITE, a), r=24, outline=A(GOLD, a), width=4)
            d.text(620, y, f"#{i + 1}", 36, A(SOFT, a), ml=False, kind="b"); d.text(790, y, code_str(i * 7 + 3), 44, A(INK, a), ml=False, kind="b")
        pill(d, 360, 650, "ഓരോ ടാപ്പിനും പുതിയ കോഡ്", 44, GOLD, fg=INK, a=255 * min(fade(t, 1.2), 1))
    else:
        tt = t - t1; c = code_str(3)
        d.rect(250, 120, 750, 240, fill=A(WHITE, 255), r=30, outline=A(GOLD, 255), width=5); d.text(500, 180, c, 64, INK, ml=False, kind="b")
        q = pop(tt, .6)  # thief copies it
        if q > .02:
            a = 255 * min(q, 1); x, y = 230, 470
            d.ell(x, y - 70, 48, 48, fill=A(DARK, a)); d.rect(x - 60, y - 20, x + 60, y + 110, fill=A(DARK, a), r=30); d.rect(x - 52, y - 86, x + 52, y - 62, fill=A((240, 240, 240), a), r=10)
            arrow(d, (360, 250), (300, 380), DARK, 10, a)
            d.rect(380, 400, 760, 500, fill=A((245, 245, 245), a), r=24); d.text(570, 450, c, 52, A(SOFT, a), ml=False, kind="b")
        q2 = pop(tt, 2.6)
        if q2 > .02:
            a = 255 * min(q2, 1); d.line([(390, 410), (750, 490)], A(RED, a), 12); d.line([(750, 410), (390, 490)], A(RED, a), 12)
            pill(d, 690, 610, "ഒറ്റത്തവണ മാത്രം!", 48, RED, a=a)

def dg_journey(d, s, t, k, u):
    t1, t2 = K.ts(s, 1), K.ts(s, 2)
    P = [(150, 130), (520, 130), (860, 300), (560, 470)]
    names = ["കട", "കടയുടെ ബാങ്ക്", "നെറ്റ്‌വർക്ക്", "നിങ്ങളുടെ ബാങ്ക്"]
    nodes = [P[0], P[1], P[2], P[3]]
    w0 = [K.sstart(s, 0) + x for x in (.2, 2.4, 4.4, 7.2)]
    path = [P[0], P[1], P[2], P[3]]
    for i in range(3):
        if t > w0[i + 1] - .3: d.line([nodes[i], nodes[i + 1]], A((200, 208, 222), 255), 10)
    for i, (x, y) in enumerate(nodes):
        q = pop(t, w0[i]); a = 255 * min(q, 1)
        if q <= .02: continue
        hl = 1 if (k >= 1 and i == 3) else 0
        if i == 0: terminal(d, x, y - 10, .5, a)
        elif i == 2:
            d.ell(x, y - 20, 70, 70, fill=A(TEAL, a))
            for j in range(6): ang = j * math.pi / 3 + t; d.line([(x, y - 20), (x + math.cos(ang) * 60, y - 20 + math.sin(ang) * 60)], A(WHITE, a), 5)
            d.text(x, y + 78, names[i], 36, A(INK, a))
            d.text(x, y + 120, "VISA / Mastercard", 26, A(SOFT, a), ml=False, kind="b")
        else: bank(d, x, y - 20, "", a, col=BLUE if i == 1 else GREEN, hl=hl)
        if i != 2: d.text(x, y + (105 if i == 0 else 78), names[i], 36, A(INK, a))
    if k == 0:  # code travels shop -> your bank
        f = seg(t, 1.0, w0[3] + .6)
        if 0 < f < 1:
            x, y = along(path, ease(f)); d.rect(x - 60, y - 26, x + 60, y + 26, fill=A(GOLD, 255), r=14); d.text(x, y, "കോഡ്", 30, INK)
    if k >= 1:
        tt = t - t1; x, y = 520, 520
        for j, (lbl, t0) in enumerate((("കോഡ് ശരി", .6), ("പൈസ / ലിമിറ്റ്", 2.2))):
            q = pop(tt, t0)
            if q > .02: d.rect(30, 505 + j * 74, 360, 567 + j * 74, fill=A(WHITE, 255), r=20); check(d, 72, 536 + j * 74, .7 * min(q, 1.1)); d.text(215, 538 + j * 74, lbl, 34, INK)
        q = pop(tt, 3.6)
        if q > .02 and k == 1: pill(d, 560, 300, "ഓക്കേ!", 54, GREEN, a=255 * min(q, 1))
        if k == 1 or k == 2:  # approval travels back
            f = seg(t, t1 + 4.0, t2 + 1.0 if k == 2 else t1 + 6.5)
            if 0 < f < 1:
                bx, by = along(path[::-1], ease(f)); d.ell(bx, by, 30, 30, fill=A(GREEN, 255)); check(d, bx, by, .45, WHITE)
    if k == 2:
        tt = t - t2; v = K.counter(tt, .2, 1.8, 0, 1.5); a = 255 * min(fade(tt, .1), 1)
        d.ell(170, 330, 70, 70, fill=A(WHITE, a), outline=A(INK, a), width=8); d.line([(170, 330), (170 + 50 * math.sin(v * 4), 330 - 50 * math.cos(v * 4))], A(RED, a), 8)
        d.text(400, 330, f"{v:.1f} സെക്കൻഡ്", 40, A(RED, a))

def dg_stripe(d, s, t, k, u):
    t1 = K.ts(s, 1)
    if k == 0:
        a = 255
        bank_card(d, 260, 230, 380, back_side=True)
        d.text(260, 360, "1234 5678 · എപ്പോഴും ഒന്ന്", 30, SOFT)
        q = pop(t, 2.2)
        if q > .02:
            arrow(d, (260, 420), (260, 520), RED, 10, 255 * min(q, 1)); bank_card(d, 260, 600, 260, back_side=True, a=200 * min(q, 1))
            d.text(260, 690, "എളുപ്പം കോപ്പി", 38, A(RED, 255 * min(q, 1)))
        q2 = pop(t, max(4.2, K.sstart(s, 0) + 5.5))
        if q2 > .02:
            a2 = 255 * min(q2, 1); bank_card(d, 740, 230, 380, a=a2, chip_glow=.8)
            n = int(t * 1.2); d.rect(570, 400, 910, 480, fill=A(WHITE, a2), r=20, outline=A(GOLD, a2), width=4)
            d.text(740, 440, code_str(n + 11), 44, A(INK, a2), ml=False, kind="b"); d.text(740, 540, "ഓരോ തവണയും മാറും", 38, A(GREEN, a2))
            check(d, 740, 630, 1.0 * min(q2, 1.1))
    else:
        tt = t - t1; phone(d, 330, 360, 1.25); d.text(330, 320, "OTP", 44, INK, ml=False, kind="b"); d.text(330, 390, "482913", 44, BLUE, ml=False, kind="b")
        q = pop(tt, .5); a = 255 * min(q, 1)
        if q > .02:
            d.rect(560, 230, 900, 380, fill=A(WHITE, a), r=40, outline=A(RED, a), width=6); d.poly([(600, 370), (570, 440), (650, 375)], fill=A(RED, a))
            d.text(730, 305, "OTP?", 64, A(INK, a), ml=False, kind="b"); cross(d, 730, 305, 2.2 * min(q, 1.1))
        pill(d, 660, 610, "ആരോടും പറയരുത്!", 52, RED, a=255 * min(fade(tt, 1.0), 1))

K.DG.update(hook=dg_hook, inside=dg_inside, power=dg_power, code=dg_code, journey=dg_journey, stripe=dg_stripe)

def cover_art(d): bank_card(d, 540, 840, 420, chip_glow=1)
if __name__ == "__main__": K.main(sys.argv[1:], cover_art)
