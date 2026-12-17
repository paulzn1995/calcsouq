"""YouTube Shorts, 17 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_17.py <n> out_silent.mp4      (n = 1 rupee 100, 2 EU cars, 3 phones; 4 = Instagram copy of 3)
Frame:   python3 build/yt_shorts_2026_12_17.py <n> --frame <t> out.png
Facts (checked 17 Dec 2026, two sources each) are in build/youtube/2026-12-17-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, pchart, mcard, vgrad, cyl, en, big, panel, MF, GREY, inr, end_card, money_panel, DUR, END, CORAL, LGREEN)
import yt_shorts_2026_12_16 as _prev

UP = (20, 150, 85)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _medal(sym, hi, mid, lo):
    S = 3; n = 400 * S; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, n - 1, n - 1], fill=255); im.paste(vgrad(n, n, hi, lo), (0, 0), m)
    for k in range(90):
        a = k * math.pi / 45; c, s = math.cos(a), math.sin(a); d.line([n / 2 + n * .47 * c, n / 2 + n * .47 * s, n / 2 + n * .497 * c, n / 2 + n * .497 * s], fill=lo, width=4 * S)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([n * .1, n * .1, n * .9, n * .9], fill=255); im.paste(vgrad(n, n, mid, hi), (0, 0), m); d = ImageDraw.Draw(im)
    d.ellipse([n * .1, n * .1, n * .9, n * .9], outline=mix(hi, WHITE, .5), width=3 * S)
    d.text((n / 2 + 5 * S, n / 2 + 6 * S), sym, font=F("k", n * .54), fill=lo, anchor="mm"); d.text((n / 2, n / 2), sym, font=F("k", n * .54), fill=(255, 253, 244), anchor="mm")
    return im.resize((400, 400), Image.LANCZOS)

DOLLAR = ("$", (150, 224, 172), (52, 150, 92), (18, 84, 48)); RUPEE = ("₹", (255, 222, 120), (226, 160, 22), (150, 92, 8))
def medal(img, cx, cy, r, kind, flat=1.0):
    if r < 4: return
    w = max(6, int(2 * r * abs(flat))); p = _medal(*kind).resize((w, int(2 * r)), Image.LANCZOS)
    shadow(img, (cx - r * .8, cy + r * .9, cx + r * .8, cy + r * 1.1), 18, 18, 110, (0, 8))
    d = ImageDraw.Draw(img); d.ellipse([cx - w / 2 + 9, cy - r + 6, cx + w / 2 + 9, cy + r + 6], fill=kind[3]); img.paste(p, (int(cx - w / 2), int(cy - r)), p)

@functools.lru_cache(None)
def _wheel():
    S = 3; n = 170 * S; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    d.ellipse([0, 0, n - 1, n - 1], fill=(20, 22, 28)); d.ellipse([n * .06] * 2 + [n * .94] * 2, outline=(54, 58, 68), width=3 * S)
    d.ellipse([n * .16] * 2 + [n * .84] * 2, fill=(70, 76, 90)); 
    for k in range(10):
        a = k * math.pi / 5; d.line([c, c, c + n * .32 * math.cos(a), c + n * .32 * math.sin(a)], fill=(222, 227, 236), width=9 * S)
    d.ellipse([n * .16] * 2 + [n * .84] * 2, outline=(232, 236, 244), width=6 * S); d.ellipse([n * .42] * 2 + [n * .58] * 2, fill=(40, 44, 54), outline=(232, 236, 244), width=3 * S)
    return im.resize((170, 170), Image.LANCZOS)

def _bez(pts, n=24):
    """Smooth closed outline: quadratic curves through midpoints of a control polygon."""
    out = []; N = len(pts)
    for i in range(N):
        p0, p1, p2 = pts[i], pts[(i + 1) % N], pts[(i + 2) % N]; a = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); b = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
        for k in range(n):
            u = k / n; out.append(tuple((1 - u) ** 2 * a[j] + 2 * u * (1 - u) * p1[j] + u * u * b[j] for j in (0, 1)))
    return out

@functools.lru_cache(None)
def _carbody():
    S = 3; w, h = 800, 290; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sc = lambda P: [(x * S, y * S) for x, y in P]
    body = _bez([(14, 250), (6, 180), (20, 140), (70, 118), (190, 100), (235, 62), (320, 14), (470, 10), (570, 40), (655, 98), (760, 112), (792, 140), (796, 200), (786, 250), (700, 258), (400, 260), (100, 258)])
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(body), fill=255)
    g = Image.new("RGB", (1, h)); g.putdata([mix((118, 170, 255), (22, 70, 180), clamp(y / 150)) if y < 150 else mix((36, 92, 212), (8, 26, 78), clamp((y - 150) / 110)) for y in range(h)])
    im.paste(g.resize((w * S, h * S)), (0, 0), m); d = ImageDraw.Draw(im)
    for q in ([(222, 108), (262, 66), (330, 32), (398, 28), (398, 110)], [(414, 28), (470, 28), (548, 52), (612, 104), (608, 110), (414, 110)]):
        gm = Image.new("L", im.size, 0); ImageDraw.Draw(gm).polygon(sc(q), fill=255); gg = Image.new("RGB", (1, h)); gg.putdata([mix((150, 185, 215), (18, 26, 42), clamp((y - 25) / 80)) for y in range(h)])
        im.paste(gg.resize((w * S, h * S)), (0, 0), gm); d = ImageDraw.Draw(im); d.line(sc(q + [q[0]]), fill=(206, 216, 232), width=3 * S, joint="curve")
    d.line(sc([(40, 150), (250, 136), (560, 136), (770, 148)]), fill=(150, 192, 255), width=4 * S, joint="curve")
    for x in (406, 236, 604): d.line(sc([(x, 116), (x - (8 if x == 236 else 0), 236)]), fill=(12, 40, 112), width=3 * S)
    for x in (340, 520): d.rounded_rectangle([x * S, 150 * S, (x + 44) * S, 160 * S], 5 * S, fill=(200, 216, 244))
    d.polygon(sc([(24, 152), (84, 144), (96, 162), (28, 176)]), fill=(255, 250, 220)); d.polygon(sc([(786, 146), (738, 146), (744, 166), (792, 170)]), fill=(230, 40, 44))
    d.rounded_rectangle([150 * S, 238 * S, 660 * S, 258 * S], 8 * S, fill=(14, 18, 30))
    for x in (170, 640): d.ellipse([(x - 96) * S, 160 * S, (x + 96) * S, 352 * S], fill=(10, 13, 22))
    return im.resize((w, h), Image.LANCZOS)

def car(img, cx, cy, s, roll=0.0):
    if s < .05: return
    w, h = int(800 * s), int(290 * s); x, y = int(cx - w / 2), int(cy - h / 2); shadow(img, (x + 30, y + h * 1.02, x + w - 20, y + h * 1.17), 26, 18, 170, (0, 6))
    b = _carbody().resize((w, h), Image.LANCZOS); img.paste(b, (x, y), b)
    r = int(170 * s); wh = _wheel().rotate(roll, Image.BICUBIC).resize((r, r), Image.LANCZOS)
    for k in (170, 640): img.paste(wh, (int(x + k * s - r / 2), int(y + 256 * s - r / 2)), wh)

@functools.lru_cache(None)
def _handset(prem):
    S = 3; w, h = 240, 480; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S - 1, h * S - 1], 40 * S, fill=255)
    im.paste(vgrad(w * S, h * S, (250, 226, 160) if prem else (200, 206, 220), (150, 104, 30) if prem else (74, 80, 96), True), (0, 0), m); d = ImageDraw.Draw(im)
    d.rounded_rectangle([7 * S, 7 * S, (w - 7) * S, (h - 7) * S], 34 * S, fill=(8, 10, 16)); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([15 * S, 15 * S, (w - 15) * S, (h - 15) * S], 27 * S, fill=255)
    im.paste(vgrad(w * S, h * S, (92, 60, 190) if prem else (24, 120, 190), (236, 120, 110) if prem else (40, 200, 170)), (0, 0), m)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).polygon([(15 * S, 15 * S), (150 * S, 15 * S), (15 * S, 300 * S)], fill=(255, 255, 255, 34)); gl.putalpha(ImageChops.multiply(gl.getchannel("A"), m)); im.alpha_composite(gl)
    d = ImageDraw.Draw(im); d.ellipse([(w / 2 - 8) * S, 28 * S, (w / 2 + 8) * S, 44 * S], fill=(6, 8, 12))
    return im.resize((w, h), Image.LANCZOS)

def handset(img, cx, cy, s, txt, prem=False, rot=0):
    if s < .05: return
    p = _handset(prem).copy(); d = ImageDraw.Draw(p); f = 60
    while d.textlength(txt, font=F("k", f)) > 196: f -= 2
    d.text((120, 240), txt, font=F("k", f), fill=WHITE, anchor="mm")
    p = p.resize((int(240 * s), int(480 * s)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    shadow(img, (cx - 110 * s, cy + 225 * s, cx + 110 * s, cy + 255 * s), 18, 18, 130, (0, 8)); img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)

@functools.lru_cache(None)
def _chip():
    S = 3; n = 340; im = Image.new("RGBA", (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(8):
        a = 66 + k * 28
        for b in ([a, 12, a + 14, 60], [a, 280, a + 14, 328], [12, a, 60, a + 14], [280, a, 328, a + 14]): d.rounded_rectangle([v * S for v in b], 3 * S, fill=(226, 190, 96))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([46 * S, 46 * S, 294 * S, 294 * S], 22 * S, fill=255); im.paste(vgrad(n * S, n * S, (70, 78, 98), (16, 19, 28)), (0, 0), m); d = ImageDraw.Draw(im)
    d.rounded_rectangle([46 * S, 46 * S, 294 * S, 294 * S], 22 * S, outline=(128, 140, 168), width=3 * S); d.ellipse([66 * S, 66 * S, 86 * S, 86 * S], fill=(140, 150, 176))
    d.text((170 * S, 158 * S), "RAM", font=F("k", 78 * S), fill=(245, 247, 252), anchor="mm"); d.text((170 * S, 224 * S), "MEMORY", font=F("b", 32 * S), fill=(226, 190, 96), anchor="mm")
    return im.resize((n, n), Image.LANCZOS)

def chip(img, cx, cy, s):
    if s < .05: return
    p = _chip().resize((int(340 * s),) * 2, Image.LANCZOS); shadow(img, (cx - 130 * s, cy + 140 * s, cx + 130 * s, cy + 175 * s), 18, 18, 130, (0, 8)); img.paste(p, (int(cx - 170 * s), int(cy - 170 * s)), p)

def head(img, t, t0, mal, eng):
    ml(img, mal, 330, t, t0, 104, WHITE); en(img, eng, 450, t, t0 + .2, 54, GOLD)

# ---------------- Short 1: could the dollar cost 100 rupees? ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.4:fail,17.8:ding,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 1711); spin = lambda k: .75 + .25 * math.cos(t * 1.6 + k)
    if t < 6.0:
        ml(img, "2027-ൽ ഒരു ഡോളറിന്", 320, t, -1, 100, WHITE); ml(img, "100 രൂപ ആകുമോ?", 445, t, -1, 118, GOLD)
        big(img, f"₹{count(95, 100, t, -1.2, 1.4):.0f}?", 655, t, -1, 290, CORAL)
        en(img, "Could $1 cost ₹100 in 2027?", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "Today, 17 Dec: ₹92.28", t, 3.0, GOLD, INK, 56, 46)
        medal(img, 330, 1260 + 12 * math.sin(t * 2), 190, DOLLAR, spin(0)); medal(img, 750, 1260 + 12 * math.sin(t * 2 + 2), 190, RUPEE, spin(2)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ആക്സിസ് ബാങ്കിന്റെ പ്രവചനം", "Axis Bank outlook, December 2026")
        mcard(img, 660, "2027 ജൂണിൽ", "Forecast for June 2027", t, 6.6, GOLD, "₹98.50", RED); mcard(img, 890, "2027 ഡിസംബറോടെ", "Could cross by December 2027", t, 8.4, RED, "₹100", RED)
        pchart(img, t, 6.8, [(0, 92.28), (195, 98.5), (379, 100)], CORAL, "Now ₹92.28", "₹100 (forecast)")
    elif t < 17.0:
        head(img, t, 12.0, "1,000 ഡോളറിന് എത്ര രൂപ?", "What $1,000 would cost you")
        money_panel(img, t, "At ₹92.28 → at ₹100", 92280, 100000, "₹7,720 more (+8.4%)", RED)
        en(img, "Fuel, phones and foreign trips feel it too", 1110, t, 14.0, 48, GREY, "s")
        for k in range(3): medal(img, 270 + k * 270, 1320 + 14 * math.sin(t * 2 + k), 108 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), DOLLAR if k % 2 == 0 else RUPEE, spin(k))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "ആർക്ക് നഷ്ടം, ആർക്ക് നേട്ടം?", "Who pays more, who gets more, at ₹100")
        mcard(img, 660, "വിദേശ പഠനം", "$50,000 fees cost", t, 17.4, RED, "+₹3.86 lakh", RED); mcard(img, 890, "നാട്ടിലേക്ക് $500", "Money sent home", t, 17.8, UP, "+₹3,860", UP)
        pill(img, W / 2, 1090, "Forecasts miss: it said ₹97 for this month", t, 17.8, GOLD, INK, 44, 36)
        medal(img, 380, 1320, 125 * back(seg(t, 17.1, 17.8)), DOLLAR, spin(0)); medal(img, 700, 1320, 125 * back(seg(t, 17.2, 17.9)), RUPEE, spin(2))
    else: img = end_card(img, t, END)
    src(img, "Sources: PTI, Free Press Journal, Business Today · Sep–Dec 2026", t); return img

# ---------------- Short 2: EU cars, duty 110% -> 10% ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:ding,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short2(t):
    img = scene_bg(t, "berry", 1722)
    if t < 6.0:
        ml(img, "യൂറോപ്യൻ കാറുകൾക്ക്", 320, t, -1, 104, WHITE); ml(img, "വില കുത്തനെ കുറയുമോ?", 445, t, -1, 108, GOLD)
        big(img, f"{count(110, 10, t, .5, 2.6):.0f}%", 655, t, -1, 290, LGREEN)
        en(img, "India's import duty: from 110% to 10%", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "But not today, not every car", t, 3.0, GOLD, INK, 54, 46)
        car(img, W / 2 + 10 * math.sin(t * 1.5), 1260, 1.08, -t * 60); img = shake(img, t, 2.6, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇന്ത്യ–EU കരാർ ഒപ്പിട്ടു", "Signed 16 Dec · for €15,000–35,000 cars")
        mcard(img, 660, "കരാറിന്റെ ആദ്യ വർഷം", "Duty in year 1 (now 110%)", t, 6.6, GOLD, "35%", UP); mcard(img, 890, "അഞ്ചാം വർഷം", "Duty from year 5", t, 8.4, UP, "10%", UP)
        pchart(img, t, 6.8, [(0, 110), (1, 35), (2, 28.75), (3, 22.5), (4, 16.25), (5, 10)], LGREEN, "Now 110%", "Year 5: 10%")
    elif t < 17.0:
        head(img, t, 12.0, "20 ലക്ഷത്തിന്റെ കാർ: നികുതി?", "Import duty on a ₹20 lakh car")
        money_panel(img, t, "Now ₹22 lakh → year 5", 2200000, 200000, "₹20 lakh less duty", UP)
        en(img, "Example price before duty · GST is extra", 1110, t, 14.0, 48, WHITE, "s"); car(img, W / 2, 1320, .85 * back(seg(t, 12.2, 12.9)), -t * 60); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "പക്ഷേ ഇത് അറിയണം", "Before you wait for one")
        mcard(img, 660, "ഉടനെ ഇല്ല, 2027 പകുതിയോടെ", "Expected to start around mid-2027", t, 17.4, GOLD); mcard(img, 890, "വില കുറഞ്ഞ കാറിന് ഇളവില്ല", "No cut under €15,000 (₹16.6 lakh)", t, 17.8, RED)
        pill(img, W / 2, 1090, "Limit in year 1: 1 lakh cars", t, 17.8, GOLD, INK, 50, 44); car(img, W / 2, 1320, .8, -t * 60)
    else: img = end_card(img, t, END)
    src(img, "Sources: PTI/The Week, Upstox, Gujarat Samachar, Deccan Chronicle", t); return img

# ---------------- Short 3: budget phones +21.9%, premium phones -5.7% ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:fail,8.4:ding,12.0:swoosh,12.8:coin*6,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t, ig=False):
    img = scene_bg(t, "sky", 1733)
    if t < 6.0:
        ml(img, "വില കുറഞ്ഞ ഫോണിന് വില കൂടി.", 320, t, -1, 104, WHITE); ml(img, "വിലയേറിയ ഫോണിനോ?", 445, t, -1, 118, GOLD)
        big(img, f"+{count(18, 21.9, t, -.6, 2.2):.1f}%", 655, t, -1, 270, CORAL)
        en(img, "Budget phones, in one year. Costly ones?", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "The opposite happened", t, 3.0, GOLD, INK, 56, 48)
        handset(img, 340, 1262, .92, "₹12K", False, 6 + 2 * math.sin(t * 2)); handset(img, 740, 1262, .92, "₹1 lakh", True, -6 + 2 * math.sin(t * 2 + 1)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഒരു വർഷം കൊണ്ട്", "India, Oct 2025 → Oct 2026")
        mcard(img, 660, "₹12,000-ൽ താഴെ", "Phones under ₹12,000", t, 6.6, RED, "+21.9%", RED); mcard(img, 890, "₹1 ലക്ഷത്തിന് മുകളിൽ", "Above ₹1 lakh", t, 8.4, UP, "−5.7%", UP)
        base = 1450; p = ease(seg(t, 6.8, 8.4)); q = ease(seg(t, 8.5, 9.6)); d = ImageDraw.Draw(img); zero = 1385
        for cx, v, r, red, txt in ((360, 21.9, p, 1, "Budget"), (720, 5.7, q, 0, "Costly")):
            hh = int(290 * v / 21.9 * r)
            if hh > 14:
                c = _prev._candle(200, hh, red); img.paste(c, (cx - 100, zero - hh if red else zero), c)
            d = ImageDraw.Draw(img)
            if r > .02: d.text((cx + 125, zero - 40 if red else zero + 40), txt, font=F("b", 48), fill=WHITE, anchor="lm")
        d.line([(190, zero), (990, zero)], fill=(225, 228, 236), width=5)
    elif t < 17.0:
        head(img, t, 12.0, "കടയിൽ സംഭവിച്ചത്", "One budget phone, mid-November")
        money_panel(img, t, "Samsung Galaxy A07 5G", 20999, 22999, "+₹2,000 in one step", RED)
        en(img, "All phones together: +16.6% in a year", 1110, t, 14.0, 50, WHITE, "s")
        for k in range(3): handset(img, 290 + k * 250, 1320 + 10 * math.sin(t * 2 + k), .62 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), "+₹", False)
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "എന്തുകൊണ്ട്?", "Why, and for how long")
        mcard(img, 660, "മെമ്മറി ചിപ്പ് AI-ക്ക് പോകുന്നു", "AI data centres buy up memory chips", t, 17.4, GOLD); mcard(img, 890, "2028 വരെ വില ഉയർന്നേക്കാം", "May stay high into early 2028", t, 17.8, RED)
        en(img, "Counterpoint Research forecast", 1060, t, 17.8, 46, WHITE, "s"); chip(img, W / 2, 1290 + 8 * math.sin(t * 2), 1.05 * back(seg(t, 17.1, 17.8)))
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Techarc/PTI, Communications Today, Counterpoint · Nov–Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "പുതിയ ഫോൺ നോക്കുന്നവർക്ക്", 450, t, t0, 92, WHITE); ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 90, GOLD)
    en(img, "Send this to someone buying a phone", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "What did your phone cost? Comment", t, t0 + .4, GOLD, INK, 48, 40)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    handset(img, W / 2, 1330, .68 * back(seg(t, t0 + .5, t0 + 1)), "₹?", False); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short3(t, True), S3_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
