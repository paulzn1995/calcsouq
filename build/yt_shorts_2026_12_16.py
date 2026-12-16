"""YouTube Shorts, 16 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Props are drawn at 3x and scaled down once (sprite cache), so edges are smooth and renders stay fast.
Render:  python3 build/yt_shorts_2026_12_16.py <n> out_silent.mp4      (n = 1 petrol, 2 bitcoin, 3 sensex; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_16.py <n> --frame <t> out.png
Facts (checked 16 Dec 2026, two sources each) are in build/youtube/2026-12-16-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_11_23 import en, big, panel, coin3d, MF, GREY
from yt_shorts_2026_11_24 import inr
import yt_shorts_2026_12_08 as _prev
from yt_shorts_2026_12_08 import end_card, money_panel, DUR, END

CORAL = (255, 120, 110); LGREEN = (90, 220, 130)

def ml(img, txt, y, t, t0, size, col):
    """Malayalam headline with a lighter stroke than before, so small sizes stay crisp."""
    p = ease(seg(t, t0, t0 + .6))
    if p <= 0: return
    f = MF(size); d0 = ImageDraw.Draw(img)
    while d0.textlength(txt, font=f) > W - 110: size -= 2; f = MF(size)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer); sw = 1
    d.text((W / 2, y + (1 - p) * 40), txt, font=f, fill=col + (int(255 * p),), anchor="mm", stroke_width=sw, stroke_fill=col + (int(255 * p),))
    img.paste(layer, (0, 0), layer)
_prev.ml = ml

def src(img, txt, t):
    if t >= END: return
    d = ImageDraw.Draw(img); size = 34; f = F("s", size)
    while d.textlength(txt, font=f) > W - 80: size -= 1; f = F("s", size)
    d.text((W / 2, 1512), txt, font=f, fill=(206, 208, 218), anchor="mm")

def pchart(img, t, t0, pts, col, left, right):
    """Line chart of real closes only: pts = [(days, value)], x is true to time; left/right label the first and last point."""
    p = ease(seg(t, t0, t0 + 3.2))
    if p <= 0: return
    x, y, w, h = 130, 1120, 820, 250; xs = [a for a, _ in pts]; vs = [b for _, b in pts]; lo, hi = min(vs), max(vs)
    P = [(x + w * (a - xs[0]) / (xs[-1] - xs[0]), y + h * (1 - (.12 + .88 * (b - lo) / (hi - lo)))) for a, b in pts]
    xe = x + w * p; line = [P[0]]
    for a, b in zip(P, P[1:]):
        if b[0] <= xe: line.append(b)
        else: line.append((xe, a[1] + (b[1] - a[1]) * (xe - a[0]) / (b[0] - a[0]))); break
    if len(line) < 2: return
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(line + [(line[-1][0], y + h), (x, y + h)], fill=255)
    g = Image.new("L", (1, H), 0); g.putdata([int(150 * clamp(1 - (k - y) / h)) if k >= y else 0 for k in range(H)])
    img.paste(col, (0, 0), ImageChops.multiply(m, g.resize((W, H)))); d = ImageDraw.Draw(img)
    d.line([(x, y + h), (x + w, y + h)], fill=(220, 222, 232), width=3); d.line(line, fill=col, width=12, joint="curve")
    for q in P:
        if q[0] <= xe + 1: d.ellipse([q[0] - 14, q[1] - 14, q[0] + 14, q[1] + 14], fill=WHITE, outline=col, width=6)
    d.text((x - 20, y + h + 42), left, font=F("s", 44), fill=WHITE, anchor="lm")
    if p > .95: d.text((x + w + 20, y + h + 42), right, font=F("s", 44), fill=WHITE, anchor="rm")

# ---------------- smooth props ----------------
def vgrad(w, h, c1, c2, horiz=False):
    n = w if horiz else h
    g = Image.new("RGB", (n, 1) if horiz else (1, n)); g.putdata([mix(c1, c2, i / max(1, n - 1)) for i in range(n)])
    return g.resize((w, h))

def cyl(w, h, c):
    """Horizontal cylinder shading for metal drums."""
    g = Image.new("RGB", (w, 1)); px = []
    for i in range(w):
        u = i / w; l = math.exp(-((u - .3) / .16) ** 2); e = abs(u - .45) * 1.25
        px.append(tuple(int(clamp(v * (1 - .75 * e) + 150 * l, 0, 255)) for v in c))
    g.putdata(px); return g.resize((w, h))

@functools.lru_cache(None)
def _pump():
    S = 3; im = Image.new("RGBA", (420 * S, 560 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = lambda *b: [v * S for v in b]
    d.line([v * S for v in (300, 150, 372, 190, 382, 330, 360, 430, 318, 420)], fill=(24, 26, 32), width=20 * S, joint="curve")
    d.rounded_rectangle(r(352, 130, 400, 235), 14 * S, fill=(40, 44, 54)); d.polygon(r(360, 140, 335, 100, 352, 92, 392, 135), fill=(150, 156, 168))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle(r(50, 40, 310, 510), 34 * S, fill=255)
    im.paste(cyl(260 * S, 470 * S, (214, 52, 46)).resize((260 * S, 470 * S)), (50 * S, 40 * S), m.crop((50 * S, 40 * S, 310 * S, 510 * S))); d = ImageDraw.Draw(im)
    d.rounded_rectangle(r(24, 500, 336, 545), 12 * S, fill=(52, 56, 68)); d.rectangle(r(24, 500, 336, 510), fill=(92, 98, 114))
    d.rounded_rectangle(r(78, 75, 282, 245), 18 * S, fill=(16, 20, 28), outline=(235, 235, 240), width=6 * S)
    d.rounded_rectangle(r(120, 320, 240, 440), 60 * S, fill=(255, 255, 255))
    d.polygon(r(180, 335, 212, 388, 148, 388), fill=(214, 52, 46)); d.ellipse(r(146, 362, 214, 428), fill=(214, 52, 46))
    return im.resize((420, 560), Image.LANCZOS)

def pump(img, cx, cy, s, txt, sub="₹ / litre"):
    if s < .05: return
    shadow(img, (cx - 170 * s, cy + 235 * s, cx + 150 * s, cy + 270 * s), 18, 18, 130, (0, 8))
    p = _pump().resize((int(420 * s), int(560 * s)), Image.LANCZOS); x, y = int(cx - 180 * s), int(cy - 280 * s)
    img.paste(p, (x, y), p); d = ImageDraw.Draw(img)
    if s > .4:
        d.text((cx, y + 138 * s), txt, font=F("k", 54 * s), fill=(120, 255, 160), anchor="mm")
        d.text((cx, y + 205 * s), sub, font=F("b", 30 * s), fill=(200, 205, 215), anchor="mm")

@functools.lru_cache(None)
def _barrel():
    S = 3; im = Image.new("RGBA", (260 * S, 340 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m)
    md.rectangle([20 * S, 40 * S, 240 * S, 300 * S], fill=255); md.ellipse([20 * S, 270 * S, 240 * S, 330 * S], fill=255)
    im.paste(cyl(260 * S, 340 * S, (44, 84, 150)), (0, 0), m); d = ImageDraw.Draw(im)
    for y in (115, 205): d.arc([17 * S, (y - 30) * S, 243 * S, (y + 30) * S], 0, 180, fill=(150, 185, 235), width=9 * S)
    d.ellipse([20 * S, 10 * S, 240 * S, 70 * S], fill=(96, 138, 205), outline=(170, 200, 240), width=5 * S)
    d.ellipse([50 * S, 22 * S, 210 * S, 58 * S], fill=(62, 100, 165)); d.ellipse([150 * S, 30 * S, 185 * S, 46 * S], fill=(20, 24, 34))
    d.ellipse([92 * S, 135 * S, 168 * S, 225 * S], fill=(16, 18, 24)); d.polygon([130 * S, 100 * S, 162 * S, 160 * S, 98 * S, 160 * S], fill=(16, 18, 24))
    return im.resize((260, 340), Image.LANCZOS)

def barrel(img, cx, cy, s):
    if s < .05: return
    shadow(img, (cx - 100 * s, cy + 130 * s, cx + 110 * s, cy + 165 * s), 18, 16, 130, (0, 6))
    p = _barrel().resize((int(260 * s), int(340 * s)), Image.LANCZOS); img.paste(p, (int(cx - 130 * s), int(cy - 170 * s)), p)

@functools.lru_cache(None)
def _btc():
    S = 3; R = 200; im = Image.new("RGBA", (2 * R * S, 2 * R * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = 2 * R * S
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, n - 1, n - 1], fill=255)
    im.paste(vgrad(n, n, (255, 196, 96), (196, 98, 8)), (0, 0), m)
    for k in range(90):
        a = k * math.pi / 45; d.line([n / 2 + n * .47 * math.cos(a), n / 2 + n * .47 * math.sin(a), n / 2 + n * .497 * math.cos(a), n / 2 + n * .497 * math.sin(a)], fill=(150, 76, 8), width=4 * S)
    m2 = Image.new("L", im.size, 0); ImageDraw.Draw(m2).ellipse([n * .1, n * .1, n * .9, n * .9], fill=255)
    im.paste(vgrad(n, n, (232, 124, 14), (255, 176, 62)), (0, 0), m2); d = ImageDraw.Draw(im)
    d.ellipse([n * .1, n * .1, n * .9, n * .9], outline=(255, 220, 150), width=3 * S)
    d.text((n / 2 + 5 * S, n / 2 + 6 * S), "₿", font=F("k", n * .56), fill=(150, 76, 8), anchor="mm"); d.text((n / 2, n / 2), "₿", font=F("k", n * .56), fill=(255, 250, 240), anchor="mm")
    return im.resize((2 * R, 2 * R), Image.LANCZOS)

def btc(img, cx, cy, r, rot=0.0, flat=1.0):
    if r < 4: return
    w = max(6, int(2 * r * abs(flat))); p = _btc().rotate(rot, Image.BICUBIC).resize((w, int(2 * r)), Image.LANCZOS)
    d = ImageDraw.Draw(img); d.ellipse([cx - w / 2 + 9, cy - r + 6, cx + w / 2 + 9, cy + r + 6], fill=(128, 62, 4))
    img.paste(p, (int(cx - w / 2), int(cy - r)), p)

@functools.lru_cache(None)
def _candle(w, h, red):
    S = 3; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S - 1, h * S - 1], 10 * S, fill=255)
    im.paste(cyl(w * S, h * S, (226, 58, 66) if red else (34, 168, 96)), (0, 0), m); return im.resize((w, h), Image.LANCZOS)

CANDLES = [(.22, .16, 0), (.15, .13, 0), (.17, .12, 1), (.12, .16, 0), (.14, .20, 1), (.30, .24, 1), (.50, .38, 1)]  # illustrative shape, no scale shown
def candles(img, x, y, w, h, p):
    n = len(CANDLES); step = w / n
    for i, (top, ht, red) in enumerate(CANDLES):
        q = back(seg(p * n, i, i + .9))
        if q <= .03: continue
        cw = int(step * .62); ch = max(8, int(h * ht * q)); cx = int(x + step * (i + .5)); cy = int(y + h * top); d = ImageDraw.Draw(img)
        d.line([(cx, cy - 26 * q), (cx, cy + ch + 26 * q)], fill=(225, 228, 236), width=6); c = _candle(cw, ch, red); img.paste(c, (cx - cw // 2, cy), c)

def mcard(img, y, mal, eng, t, t0, accent=GOLD, val=None, vcol=RED):
    """Card with a Malayalam line and its English line under it."""
    p = back(seg(t, t0, t0 + .6))
    if p <= 0: return
    x = 70 + (1 - p) * 80; r = x + 940; shadow(img, (x, y - 92, r, y + 92), 36, 16, 100, (0, 10)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y - 92, r, y + 92], 36, fill=WHITE); d.rounded_rectangle([x, y - 92, x + 16, y + 92], 8, fill=accent)
    vs = 66; room = (r - x - 80) - (d.textlength(val, font=F("k", vs)) + 30 if val else 0)
    s = 58; f = MF(s)
    while d.textlength(mal, font=f) > room and s > 44: s -= 1; f = MF(s)
    assert d.textlength(mal, font=f) <= room, mal
    d.text((x + 48, y - 34), mal, font=f, fill=INK, anchor="lm")
    s = 46; f = F("s", s)
    while d.textlength(eng, font=f) > room and s > 42: s -= 1; f = F("s", s)
    assert d.textlength(eng, font=f) <= room, eng
    d.text((x + 48, y + 42), eng, font=f, fill=(84, 90, 102), anchor="lm")
    if val: d.text((r - 36, y), val, font=F("k", vs), fill=vcol, anchor="rm")

# ---------------- Short 1: crude -24%, petrol price unchanged ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:fail,12.0:swoosh,12.8:coin*6,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short1(t, ig=False):
    img = scene_bg(t, "night", 1611)
    if t < 6.0:
        ml(img, "എണ്ണ വില ഇടിഞ്ഞു.", 320, t, -1, 104, WHITE)
        ml(img, "പെട്രോൾ എത്ര കുറഞ്ഞു?", 445, t, -1, 108, GOLD)
        big(img, f"−{count(14, 24, t, 0, 2.2):.0f}%", 655, t, -1, 290, CORAL)
        en(img, "Crude oil since October. And petrol?", 840, t, -1, 52, WHITE)
        pill(img, W / 2, 955, "Petrol price cut so far: ₹0", t, 3.0, GOLD, INK, 54, 46)
        pump(img, 330, 1245, .82, "115.49")
        for k in range(3): barrel(img, 650 + k * 130, 1335 - (k % 2) * 45 + 10 * math.sin(t * 2 + k), .78)
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        ml(img, "രണ്ട് മാസം കൊണ്ട്", 330, t, 6.0, 104, WHITE)
        en(img, "In two months", 450, t, 6.2, 56, GOLD)
        mcard(img, 660, "ക്രൂഡ് ഓയിൽ (ബാരൽ)", "19 Oct $109.55 → 15 Dec", t, 6.6, RED, "$83", RED)
        mcard(img, 890, "പെട്രോൾ, തിരുവനന്തപുരം", "Same since 9 Oct", t, 8.4, GOLD, "₹115.49", INK)
        pchart(img, t, 6.8, [(0, 109.55), (35, 89.37), (56, 84.78), (57, 83.17)], CORAL, "19 Oct", "15 Dec")
    elif t < 17.0:
        ml(img, "1 ലിറ്ററിലെ ക്രൂഡ് ഓയിൽ", 330, t, 12.0, 100, WHITE)
        en(img, "The crude oil inside 1 litre", 450, t, 12.2, 56, GOLD)
        money_panel(img, t, "19 Oct ₹63 → 15 Dec ₹48", 63, 48, "About ₹15 a litre cheaper", (20, 150, 85))
        en(img, "Before refining, freight and tax · at ₹92.11 per $", 1110, t, 14.0, 46, GREY, "s")
        for k in range(3): barrel(img, 300 + k * 240, 1315 + 14 * math.sin(t * 2 + k), .8 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        ml(img, "എന്തുകൊണ്ട് കുറയുന്നില്ല?", 330, t, 17.0, 104, WHITE)
        en(img, "Why no cut yet", 450, t, 17.0, 56, GOLD)
        mcard(img, 660, "കമ്പനികൾ പഴയ നഷ്ടം നികത്തുന്നു", "Oil firms are recovering old losses", t, 17.4, GOLD)
        mcard(img, 890, "35 ലിറ്റർ ടാങ്ക്: ഇപ്പോഴും ₹4,042", "Full tank costs the same as in October", t, 17.8, RED)
        pump(img, W / 2, 1262, .78 * back(seg(t, 17.1, 17.8)), "115.49")
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Nation Thailand, First Squawk, Goodreturns, V3Cars, PTI, Cartoq", t)
    return img

def ig_end(img, t, t0):
    ml(img, "വണ്ടിയുള്ളവർക്ക്", 450, t, t0, 96, WHITE)
    ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 90, GOLD)
    en(img, "Send this to someone who drives", 700, t, t0 + .2, 50, WHITE)
    pill(img, W / 2, 830, "Petrol price near you? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE)
    ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, GREY)
    pump(img, W / 2, 1330, .62 * back(seg(t, t0 + .5, t0 + 1.0)), "115.49")
    return img

# ---------------- Short 2: bitcoin -65% needs +187% ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:fail,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,12.0:riser,13.0:tick*8,14.2:hit,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short2(t):
    img = scene_bg(t, "berry", 1622)
    if t < 6.0:
        ml(img, "65% വീണാൽ, തിരിച്ചെത്താൻ", 320, t, -1, 96, WHITE)
        ml(img, "എത്ര % കയറണം?", 445, t, -1, 116, GOLD)
        big(img, f"−{count(38, 65, t, 0, 2.2):.0f}%", 655, t, -1, 290, CORAL)
        en(img, "Bitcoin fell 65%. What gets it back?", 840, t, -1, 52, WHITE)
        pill(img, W / 2, 955, "It is not 65%", t, 3.0, GOLD, INK, 58, 50)
        btc(img, W / 2, 1245 + 14 * math.sin(t * 2), 215, 8 * math.sin(t * 1.3), .80 + .2 * math.cos(t * 1.6))
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        ml(img, "എവിടെ നിന്ന് എവിടേക്ക്?", 330, t, 6.0, 104, WHITE)
        en(img, "From the record to today", 450, t, 6.2, 56, GOLD)
        mcard(img, 660, "റെക്കോർഡ് വില", "6 October 2025", t, 6.6, (40, 170, 100), "$126,080", (20, 150, 85))
        mcard(img, 890, "ഇപ്പോഴത്തെ വില", "16 December 2026", t, 8.4, RED, "~$44,000", RED)
        pchart(img, t, 6.8, [(0, 126080), (415, 58600), (436, 44000)], CORAL, "Oct 2025", "Dec 2026")
    elif t < 17.0:
        ml(img, "തിരിച്ചെത്താൻ വേണ്ടത്", 330, t, 12.0, 104, WHITE)
        en(img, "Rise needed to get back to the record", 450, t, 12.2, 54, GOLD)
        p = ease(seg(t, 12.6, 14.2)); base = 1390
        d = ImageDraw.Draw(img); d.line([(130, base), (950, base)], fill=(240, 225, 235), width=6)
        for cx, v, red, txt in ((300, 65, 1, "−65%"), (720, 187, 0, f"+{187 * p:.0f}%")):
            h = int(700 * v / 187 * (1 if red else p) * (back(seg(t, 12.2, 12.8)) if red else 1))
            if h > 14:
                c = _candle(230, h if not red else max(15, h), red); img.paste(c, (cx - 115, base - h), c); d = ImageDraw.Draw(img)
                d.text((cx, base - h - 70), txt, font=F("k", 100 if red else 130), fill=CORAL if red else LGREEN, anchor="mm")
        d.text((300, base + 55), "Fell", font=F("b", 52), fill=WHITE, anchor="mm"); d.text((720, base + 55), "Must rise", font=F("b", 52), fill=WHITE, anchor="mm")
        img = shake(img, t, 14.2, 10, .35)
    elif t < END:
        ml(img, "ഏത് നിക്ഷേപത്തിനും ഇതേ കണക്ക്", 330, t, 17.0, 96, WHITE)
        en(img, "The same maths for any investment", 450, t, 17.0, 54, GOLD)
        mcard(img, 660, "10% നഷ്ടം വന്നാൽ", "Lose 10%: you need", t, 17.4, GOLD, "+11%", (20, 150, 85))
        mcard(img, 890, "50% നഷ്ടം വന്നാൽ", "Lose 50%: you need", t, 17.8, RED, "+100%", (20, 150, 85))
        en(img, "Education only · not investment advice", 1060, t, 17.8, 46, GREY, "s")
        btc(img, W / 2, 1300, 165 * back(seg(t, 17.1, 17.8)), 8 * math.sin(t * 1.3), .85 + .15 * math.cos(t * 1.6))
    else: img = end_card(img, t, END)
    src(img, "Sources: CoinGecko via Macro Notebook, Motley Fool, TokenPost, CoinMarketCap", t)
    return img

# ---------------- Short 3: Sensex -923, what it means for Rs 1 lakh ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:fail,8.4:pop,12.0:swoosh,12.8:tick*8,14.0:ding,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t):
    img = scene_bg(t, "sky", 1633)
    if t < 6.0:
        ml(img, "ഒറ്റ ദിവസം പോയത്", 320, t, -1, 104, WHITE)
        ml(img, "₹4 ലക്ഷം കോടി! നിങ്ങളുടേതോ?", 445, t, -1, 100, GOLD)
        big(img, f"−₹{inr(round(count(250000, 418000, t, 0, 2.2), -3))} Cr", 650, t, -1, 200, (255, 165, 155))
        en(img, "wiped off Indian shares on 16 December", 830, t, -1, 52, WHITE)
        pill(img, W / 2, 950, "And your ₹1 lakh?", t, 3.0, GOLD, INK, 58, 50)
        candles(img, 120, 1050, 840, 430, .72 + .28 * ease(seg(t, 0, 2.2)))
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        ml(img, "വിപണിയിൽ സംഭവിച്ചത്", 330, t, 6.0, 108, WHITE)
        en(img, "Wednesday, 16 December", 450, t, 6.2, 56, GOLD)
        mcard(img, 660, "സെൻസെക്സ് 83,537", "Sensex close: down 1.09%", t, 6.6, RED, "−923", RED)
        mcard(img, 890, "സർക്കാർ ബാങ്ക് ഓഹരികൾ", "Nifty PSU Bank index", t, 8.4, RED, "−3.75%", RED)
        pchart(img, t, 6.8, [(0, 82435.99), (2, 83938.28), (22, 84459.91), (23, 83537.32)], (255, 170, 160), "23 Nov", "16 Dec")
    elif t < 17.0:
        ml(img, "നിങ്ങളുടെ ₹1 ലക്ഷം?", 330, t, 12.0, 108, WHITE)
        en(img, "₹1 lakh in a Sensex index fund", 450, t, 12.2, 56, GOLD)
        money_panel(img, t, "Value after 16 December", 100000, 98908, "−₹1,092 in one day", RED)
        en(img, "Roughly: a fund tracks the index closely", 1110, t, 14.0, 46, WHITE, "s")
        for k in range(3): coin3d(img, 300 + k * 240, 1310 + 25 * math.sin(t * 2 + k), 72)
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        ml(img, "എന്തുകൊണ്ട് വീണു?", 330, t, 17.0, 108, WHITE)
        en(img, "Why shares fell", 450, t, 17.0, 56, GOLD)
        mcard(img, 660, "വിലക്കയറ്റം കൂടി", "November inflation, India", t, 17.4, RED, "6.17%", RED)
        mcard(img, 890, "പലിശ ഇനിയും കൂടുമെന്ന പേടി", "Fear of more rate hikes; IT shares hit", t, 17.8, GOLD)
        en(img, "Education only · not investment advice", 1060, t, 17.8, 46, WHITE, "s")
        candles(img, 220, 1130, 640, 330, ease(seg(t, 17.1, 18.4)))
    else: img = end_card(img, t, END)
    src(img, "Sources: PTI, Inshorts, DSIJ, Liquide · 16 Dec 2026", t)
    return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short1(t, True), S1_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame":
        fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
