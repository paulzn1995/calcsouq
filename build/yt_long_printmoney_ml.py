"""CalcSouq Malayalam long video: "Why can't RBI just print money?" (1920x1080, ~11 min).
Look: hyper-real stills (teal/gold grade, slow camera), chapter header, lower-third data cards, burnt-in English subtitles,
and a different animated explainer graphic per chapter (counters, donut, 330-box grid, tea ticker, balance scale,
exponential bread price, doubling clock, zero-cutter, inflation band, value-decay chart, real-return bars, recap).
Usage: python3 yt_long_printmoney_ml.py S01 S02 ... | --frame S06 8 out.png | --srt-en out.srt | --srt-ml out.srt | --timeline
"""
import sys, os, json, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp
from yt_long_rates import wrap
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/long/2026-12-01-why-rbi-cant-print-money-malayalam")
IMG = os.path.join(HERE, "reel_assets/2026-12-01-printmoney")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
ORDER = list(SC.keys())
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
PAD = 0.7
GOLD = (245, 195, 60); WHITE = (255, 255, 255); RED = (232, 64, 64); AMBER = (245, 160, 40); GREEN = (60, 200, 130)
TEAL = (40, 170, 180); INKD = (8, 14, 20); SOFT = (205, 215, 220)
_MF = {}
def MF(s):
    if s not in _MF: _MF[s] = ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), int(s), layout_engine=ImageFont.Layout.RAQM)
    return _MF[s]
def L(s): return AUDIO[s] + PAD
def ts(s, k):
    lens = [len(m) + 1 for m, *_ in SC[s]["s"]]; return AUDIO[s] * sum(lens[:k]) / sum(lens)
def t_end(s, k): return ts(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s)
def inr(v):
    v = int(round(v)); s = str(v)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]; parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail
def intl(v): return f"{int(round(v)):,}"

_IM = {}
def img(k):
    if k not in _IM:
        p = os.path.join(IMG, k + ".png")
        if not os.path.exists(p): p = os.path.join(IMG, k[:-1] + "A.png")
        im = Image.open(p).convert("RGB"); tw, th = int(W * 1.22), int(H * 1.22)
        sc = max(tw / im.width, th / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        l, t = (im.width - tw) // 2, (im.height - th) // 2
        _IM[k] = im.crop((l, t, l + tw, t + th))
    return _IM[k]

MOVES = [(1.0, 1.10, .5, .5, .52, .46), (1.10, 1.0, .46, .52, .54, .5), (1.03, 1.12, .42, .55, .58, .47), (1.08, 1.01, .58, .46, .44, .54)]
def cam(k, p, mv):
    z0, z1, x0, y0, x1, y1 = mv; q = ease(p) * .5 + p * .5
    im = img(k); z = lerp(z0, z1, q)
    vw = im.width * 0.82 / z; vh = vw * H / W
    cx = lerp(x0, x1, q) * im.width; cy = lerp(y0, y1, q) * im.height
    cx = min(max(cx, vw / 2), im.width - vw / 2); cy = min(max(cy, vh / 2), im.height - vh / 2)
    return im.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.BILINEAR)

_VG = None
def grade(im):
    global _VG
    if _VG is None:
        m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
        for y in range(H // 4):
            for x in range(0, W // 4, 2):
                dx = (x - W / 8) / (W / 8); dy = (y - H / 8) / (H / 8); r = (dx * dx * .55 + dy * dy * .8)
                a = int(min(200, max(0, (r - .35) * 190)))
                if y > H // 4 - 70: a = max(a, int(215 * ((y - (H // 4 - 70)) / 70) ** 1.3))
                if y < 45: a = max(a, int(160 * (1 - y / 45) ** 1.5))
                d.line([(x, y), (x + 1, y)], fill=a)
        _VG = m.resize((W, H), Image.BILINEAR)
    im = Image.blend(im, Image.new("RGB", (W, H), (10, 40, 48)), .10)
    im.paste((0, 0, 0), (0, 0), _VG); return im

def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def vis(s, t, t0=.6): return ease(seg(t, t0, t0 + .7)) * (1 - ease(seg(t, L(s) - .5, L(s))))
def at(s, t, k, d=.3, dur=.5): return ease(seg(t, ts(s, k) + d, ts(s, k) + d + dur))
def panel(d, box, p, outline=GOLD):
    d.rounded_rectangle(box, 30, fill=(6, 12, 18, int(222 * p)), outline=outline + (int(110 * p),), width=2)
def RP(h, w=560):  # right panel box
    x1 = W - 60; return (x1 - w, 70, x1, 70 + h)

def chapter(im, s, t):
    i = ORDER.index(s) + 1; ml, en = SC[s]["head"]
    p = min(ease(seg(t, .15, .9)), 1 - ease(seg(t, 7.0, 7.7)))
    if p <= .02: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * p); x = 70 - 40 * (1 - p)
    d.text((x, 70), f"CHAPTER {i:02d}", font=F("b", 24), fill=GOLD + (a,), anchor="lm")
    d.text((x, 122), ml, font=MF(58), fill=WHITE + (a,), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0, int(a * .6)))
    d.text((x, 176), en.upper(), font=F("s", 22), fill=SOFT + (a,), anchor="lm")
    ln = max(d.textlength(ml, font=MF(58)), 260) * ease(seg(t, .4, 1.4))
    d.rectangle((x, 200, x + ln, 204), fill=GOLD + (a,))
    im.paste(lay, (0, 0), lay)

def card(im, s, t):
    if SC[s].get("fx") == "recap": return
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"]):
        if not tg: continue
        t0 = ts(s, k) + .25; t1 = t_end(s, k) + .3
        p = min(back(seg(t, t0, t0 + .5)), 1 - ease(seg(t, t1, t1 + .35)))
        if p <= .02: continue
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * min(p, 1))
        f = F("k", 50); tw = d.textlength(tg, font=f)
        acc = RED if any(x in tg for x in ("−", "lose", "Half", "silent", "Above", "79.6", "130,060", "200,000", "595", "abandoned")) else GOLD
        x0 = 70 - 120 * (1 - min(p, 1)); y0 = 736
        d.rounded_rectangle((x0, y0, x0 + tw + 80, y0 + 100), 22, fill=(6, 12, 18, int(225 * min(p, 1))))
        d.rounded_rectangle((x0, y0, x0 + 12, y0 + 100), 6, fill=acc + (a,))
        d.text((x0 + 44, y0 + 50), tg, font=f, fill=WHITE + (a,), anchor="lm")
        im.paste(lay, (0, 0), lay)

# ---- particles (coins drifting) --------------------------------------------------------------
_RNG = random.Random(7); COINS = [(_RNG.random(), _RNG.random(), .5 + _RNG.random(), _RNG.random() * 6.28) for _ in range(46)]
def coins(lay, t, p, speed=90):
    d = ImageDraw.Draw(lay)
    for x, y, sz, ph in COINS:
        cx = x * W + 30 * math.sin(t * .8 + ph); cy = (y * (H + 200) + t * speed * sz) % (H + 200) - 100
        r = 16 * sz; sq = abs(math.cos(t * 2 + ph))
        a = int(200 * p)
        d.ellipse((cx - r * sq - 1, cy - r, cx + r * sq + 1, cy + r), fill=(214, 160, 40, a), outline=(255, 222, 120, a), width=2)
        if sq > .35: d.ellipse((cx - r * sq * .55, cy - r * .55, cx + r * sq * .55, cy + r * .55), outline=(255, 235, 160, int(a * .7)), width=2)

# ---- per-chapter graphics --------------------------------------------------------------------
def fx_crore(d, s, t, a, p):
    x0, y0, x1, y1 = RP(330)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "YOUR ACCOUNT · TOMORROW", font=F("b", 21), fill=SOFT + (a,), anchor="lm")
    q = ease(seg(t, ts(s, 2) + .3, ts(s, 2) + 2.6))
    d.text((x0 + 34, y0 + 122), "₹" + inr(1e7 * q), font=F("k", 62), fill=(GREEN if q > .98 else WHITE) + (a,), anchor="lm")
    d.text((x0 + 34, y0 + 182), "+ ₹1 crore for every Indian" if q > .5 else "printed overnight", font=F("b", 24), fill=GOLD + (a,), anchor="lm")
    if t > ts(s, 4):
        q2 = ease(seg(t, ts(s, 4) + .2, ts(s, 4) + .8)); aa = int(a * q2)
        d.line((x0 + 34, y0 + 225, x1 - 34, y0 + 225), fill=(255, 255, 255, int(40 * q2)), width=2)
        d.text((x0 + 34, y0 + 278), "Evening · 1 tea =", font=F("b", 30), fill=SOFT + (aa,), anchor="lm")
        pulse = 1 + .12 * math.sin(t * 6)
        d.text((x1 - 70, y0 + 278), "₹ ?", font=F("k", int(54 * pulse)), fill=RED + (aa,), anchor="mm")

def fx_flow(d, s, t, a, p):
    steps = [(1, "RBI", "issues banknotes"), (2, "Government", "coins + ₹1 note"), (3, "4 presses", "Nashik · Dewas · Mysuru · Salboni"),
             (4, "Currency chests", "thousands across India"), (4, "Bank · ATM", "branches"), (4, "You", "your pocket")]
    x0, y0, x1, y1 = RP(600, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "THE JOURNEY OF A NOTE", font=F("b", 22), fill=GOLD + (a,), anchor="lm")
    for j, (k, h, sub) in enumerate(steps):
        extra = (j - 3) * 1.6 if j > 3 else 0
        q = at(s, t, k, .3 + extra); aa = int(a * q)
        if aa <= 5: continue
        y = y0 + 110 + j * 82
        d.ellipse((x0 + 34, y - 22, x0 + 78, y + 22), fill=(GOLD if j != 1 else TEAL) + (aa,))
        d.text((x0 + 56, y), str(j + 1), font=F("k", 24), fill=INKD + (aa,), anchor="mm")
        d.text((x0 + 100, y - 12), h, font=F("k", 32), fill=WHITE + (aa,), anchor="lm")
        d.text((x0 + 100, y + 22), sub, font=F("s", 21), fill=SOFT + (aa,), anchor="lm")
        if j >= 3 and j < 5:
            d.line((x0 + 56, y + 24, x0 + 56, y + 58), fill=GOLD + (int(aa * .7),), width=3)

def bar(d, x, y, w, h, frac, col, a):
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=(255, 255, 255, int(a * .10)))
    if frac > 0: d.rounded_rectangle((x, y, x + max(h, w * frac), y + h), h // 2, fill=col + (a,))

def fx_cost(d, s, t, a, p):
    x0, y0, x1, y1 = RP(520, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "ONE ₹500 NOTE", font=F("b", 22), fill=GOLD + (a,), anchor="lm")
    q = at(s, t, 1, .2, 1.2)
    d.text((x0 + 34, y0 + 100), "Face value", font=F("s", 26), fill=SOFT + (a,), anchor="lm")
    d.text((x1 - 34, y0 + 100), "₹500", font=F("k", 34), fill=WHITE + (a,), anchor="rm")
    bar(d, x0 + 34, y0 + 128, 532, 26, 1.0, GOLD, a)
    if q > 0:
        aa = int(a * q)
        d.text((x0 + 34, y0 + 192), "Cost to print (2016-17)", font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y0 + 192), "₹3.09", font=F("k", 34), fill=GREEN + (aa,), anchor="rm")
        bar(d, x0 + 34, y0 + 220, 532, 26, 3.09 / 500 * q, GREEN, aa)
        d.text((x0 + 34, y0 + 270), "0.6% of the face value", font=F("b", 22), fill=GREEN + (aa,), anchor="lm")
    q3 = at(s, t, 3, .2, 1.8)
    if q3 > 0:
        aa = int(a * min(1, q3 * 3))
        d.line((x0 + 34, y0 + 312, x1 - 34, y0 + 312), fill=(255, 255, 255, int(40 * min(1, q3 * 3))), width=2)
        d.text((x0 + 34, y0 + 350), "ALL BANKNOTES IN CIRCULATION", font=F("b", 20), fill=SOFT + (aa,), anchor="lm")
        d.text((x0 + 34, y0 + 418), f"₹{42.4 * q3:.1f} lakh crore", font=F("k", 54), fill=WHITE + (aa,), anchor="lm")
        d.text((x0 + 34, y0 + 476), "85.5% of the value in ₹500 notes · Jul 2026", font=F("s", 21), fill=GOLD + (aa,), anchor="lm")

def fx_split(d, s, t, a, p):
    x0, y0, x1, y1 = RP(560, 600)
    panel(d, (x0, y0, x1, y1), p)
    if t < ts(s, 4) + .2:
        d.text((x0 + 34, y0 + 42), "ALL MONEY IN INDIA · MAR 2026", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
        q = at(s, t, 1, .2, .8); cx, cy, R = x0 + 190, y0 + 300, 140
        if q > 0:
            aa = int(a * q)
            d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=TEAL + (aa,), width=56)
            d.text((cx, cy - 12), "₹314", font=F("k", 46), fill=WHITE + (aa,), anchor="mm")
            d.text((cx, cy + 30), "lakh crore", font=F("s", 22), fill=SOFT + (aa,), anchor="mm")
        q2 = at(s, t, 2, .3, 1.2)
        if q2 > 0:
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * .129 * q2, fill=GOLD + (a,), width=56)
            aa = int(a * min(1, q2 * 2))
            d.text((x0 + 370, y0 + 220), "13%", font=F("k", 60), fill=GOLD + (aa,), anchor="lm")
            d.text((x0 + 370, y0 + 266), "notes + coins", font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
        q3 = at(s, t, 3, .3, .6)
        if q3 > 0:
            aa = int(a * q3)
            d.text((x0 + 370, y0 + 350), "87%", font=F("k", 60), fill=TEAL + (aa,), anchor="lm")
            d.text((x0 + 370, y0 + 396), "numbers in banks", font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
    else:
        q = at(s, t, 4, .2, .6); aa = int(a * q)
        d.text((x0 + 34, y0 + 42), "HOW A LOAN MAKES MONEY", font=F("b", 21), fill=GOLD + (aa,), anchor="lm")
        d.rounded_rectangle((x0 + 34, y0 + 90, x1 - 34, y0 + 190), 20, fill=(20, 40, 50, aa))
        d.text((x0 + 64, y0 + 140), "Bank approves a loan", font=F("b", 30), fill=WHITE + (aa,), anchor="lm")
        q2 = at(s, t, 4, 1.6, .8); a2 = int(a * q2)
        d.line((x0 + 300, y0 + 200, x0 + 300, y0 + 250), fill=GOLD + (a2,), width=5)
        d.polygon([(x0 + 286, y0 + 246), (x0 + 314, y0 + 246), (x0 + 300, y0 + 266)], fill=GOLD + (a2,))
        d.rounded_rectangle((x0 + 34, y0 + 276, x1 - 34, y0 + 396), 20, fill=(20, 40, 50, a2))
        d.text((x0 + 64, y0 + 314), "Your account", font=F("s", 26), fill=SOFT + (a2,), anchor="lm")
        d.text((x0 + 64, y0 + 360), "+ ₹" + inr(1e6 * ease(seg(t, ts(s, 4) + 2.2, ts(s, 4) + 3.6))), font=F("k", 44), fill=GREEN + (a2,), anchor="lm")
        d.text((x1 - 64, y0 + 360), "NEW", font=F("k", 26), fill=GREEN + (a2,), anchor="rm")
        q3 = at(s, t, 5, 3.0, .6); a3 = int(a * q3)
        if a3 > 4:
            d.text((x0 + 34, y0 + 450), "Loan repaid →", font=F("b", 30), fill=SOFT + (a3,), anchor="lm")
            d.text((x1 - 34, y0 + 450), "money deleted", font=F("k", 32), fill=RED + (a3,), anchor="rm")
        d.text((x0 + 34, y0 + 515), "Example amount: ₹10 lakh", font=F("s", 20), fill=SOFT + (int(aa * .8),), anchor="lm")

def fx_gold(d, s, t, a, p):
    x0, y0, x1, y1 = RP(560, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "WHAT THE LAW ASKS RBI TO HOLD", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    q = at(s, t, 3, .2, 1.0)
    d.text((x0 + 34, y0 + 100), "Banknotes out there", font=F("s", 26), fill=SOFT + (a,), anchor="lm")
    d.text((x1 - 34, y0 + 100), "₹42,43,807 cr", font=F("k", 32), fill=WHITE + (a,), anchor="rm")
    bar(d, x0 + 34, y0 + 128, 532, 26, 1, TEAL, a)
    q2 = at(s, t, 2, .3, .6)
    if q2 > 0:
        aa = int(a * q2)
        d.text((x0 + 34, y0 + 192), "Minimum reserve (1956 rule)", font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y0 + 192), "₹200 cr", font=F("k", 32), fill=GOLD + (aa,), anchor="rm")
        bar(d, x0 + 34, y0 + 220, 532, 26, 0, GOLD, aa)
        d.rectangle((x0 + 34, y0 + 220, x0 + 36, y0 + 246), fill=GOLD + (aa,))
    if q > 0:
        aa = int(a * q)
        d.text((x0 + 34, y0 + 284), "= 0.0047% of the notes", font=F("k", 36), fill=RED + (aa,), anchor="lm")
    q3 = at(s, t, 4, .3, .6)
    if q3 > 0:
        aa = int(a * q3); gx, gy = x0 + 34, y0 + 340
        for j in range(3):  # little gold bars
            bx = gx + j * 64; by = gy + (0 if j != 1 else -14)
            d.polygon([(bx + 8, by), (bx + 52, by), (bx + 60, by + 28), (bx, by + 28)], fill=(214, 160, 40, aa), outline=(255, 225, 120, aa))
            d.line((bx + 10, by + 4, bx + 48, by + 4), fill=(255, 240, 170, aa), width=2)
        d.text((x0 + 250, y0 + 356), "RBI gold: 880.52 t", font=F("k", 32), fill=GOLD + (aa,), anchor="lm")
    q4 = at(s, t, 5, .5, .8)
    if q4 > 0:
        aa = int(a * q4)
        d.rounded_rectangle((x0 + 34, y0 + 420, x1 - 34, y0 + 520), 16, fill=(236, 224, 196, aa))
        d.text(((x0 + x1) / 2, y0 + 456), "“I PROMISE TO PAY THE BEARER…”", font=F("k", 28), fill=(60, 40, 20, aa), anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 494), "a promise backed by trust", font=F("s", 22), fill=(90, 70, 40, aa), anchor="mm")

def fx_crowd(d, s, t, a, p):
    x0, y0, x1, y1 = RP(600, 620)
    panel(d, (x0, y0, x1, y1), p)
    q0 = at(s, t, 2, .2, .6)
    d.text((x0 + 34, y0 + 42), "NEW MONEY NEEDED", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    d.text((x0 + 34, y0 + 102), "140 crore × ₹1 crore", font=F("s", 28), fill=SOFT + (a,), anchor="lm")
    if q0 > 0:
        d.text((x0 + 34, y0 + 160), f"₹{inr(14000 * ease(seg(t, ts(s, 2) + .4, ts(s, 2) + 2.4)))} lakh crore", font=F("k", 44), fill=WHITE + (int(a * q0),), anchor="lm")
    q = seg(t, ts(s, 3) + .2, ts(s, 3) + 3.2)
    if q > 0:
        cols, size, gap = 22, 20, 4; gx, gy = x0 + 34, y0 + 210
        n = int(330 * ease(q))
        for i in range(330):
            r, c = divmod(i, cols); bx, by = gx + c * (size + gap), gy + r * (size + gap)
            if i == 0: col, al = GOLD, a
            elif i < n: col, al = RED, int(a * .85)
            else: col, al = (255, 255, 255), int(a * .08)
            d.rectangle((bx, by, bx + size, by + size), fill=col + (al,))
        aa = int(a * ease(seg(t, ts(s, 3) + .2, ts(s, 3) + .8)))
        d.rectangle((x0 + 34, y1 - 52, x0 + 50, y1 - 36), fill=GOLD + (aa,))
        d.text((x0 + 60, y1 - 44), "= all cash in India today", font=F("s", 21), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y1 - 44), f"× {n}", font=F("k", 30), fill=RED + (aa,), anchor="rm")

def fx_tea(d, s, t, a, p):
    x0, y0, x1, y1 = RP(560, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "BIJU'S TEA · ONE GLASS", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    price = 15
    if t > ts(s, 2) + .4: price = lerp(15, 100, ease(seg(t, ts(s, 2) + .4, ts(s, 2) + 1.4)))
    if t > ts(s, 2) + 2.6: price = lerp(100, 500, ease(seg(t, ts(s, 2) + 2.6, ts(s, 2) + 3.6)))
    if t > ts(s, 5) + 3.5: price = 500 * (4950 / 500) ** ease(seg(t, ts(s, 5) + 3.5, ts(s, 5) + 6.0))
    sh = 6 * math.sin(t * 50) * (1 - seg(t, ts(s, 5) + 6.0, ts(s, 5) + 6.6)) if ts(s, 5) + 3.5 < t < ts(s, 5) + 6.6 else 0
    col = WHITE if price < 20 else (AMBER if price < 1000 else RED)
    d.text((x0 + 34 + sh, y0 + 120), "₹" + inr(price), font=F("k", 86), fill=col + (a,), anchor="lm")
    d.text((x0 + 34, y0 + 186), f"× {price / 15:.0f} the old price" if price > 16 else "yesterday's price", font=F("b", 26), fill=SOFT + (a,), anchor="lm")
    q = at(s, t, 1, .2, .6)
    if q > 0:
        aa = int(a * q)
        d.text((x0 + 34, y0 + 250), "Want tea: 100", font=F("b", 26), fill=WHITE + (aa,), anchor="lm")
        d.text((x1 - 34, y0 + 250), "Milk for: 40", font=F("b", 26), fill=GOLD + (aa,), anchor="rm")
        for i in range(100):
            r, c = divmod(i, 20); cx, cy = x0 + 46 + c * 26.5, y0 + 296 + r * 30
            on = i < 40
            d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(GOLD if on else (255, 255, 255)) + ((aa if on else int(aa * .18)),))
        d.text((x0 + 34, y0 + 470), "60 people bid higher to get a glass", font=F("s", 22), fill=RED + (aa,), anchor="lm")

def fx_scale(d, s, t, a, p):
    x0, y0, x1, y1 = RP(560, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "MONEY vs GOODS", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    grow = ease(seg(t, ts(s, 2) + .3, ts(s, 2) + 3.0))
    tilt = 0.20 * grow
    cx, cy = (x0 + x1) / 2, y0 + 190; arm = 210
    lx, ly = cx - arm * math.cos(tilt), cy + arm * math.sin(tilt); rx, ry = cx + arm * math.cos(tilt), cy - arm * math.sin(tilt)
    d.line((cx, cy, cx, y0 + 470), fill=(200, 160, 70, a), width=8)
    d.polygon([(cx - 70, y0 + 480), (cx + 70, y0 + 480), (cx + 40, y0 + 460), (cx - 40, y0 + 460)], fill=(200, 160, 70, a))
    d.line((lx, ly, rx, ry), fill=(230, 190, 90, a), width=8); d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=GOLD + (a,))
    for px, py in ((lx, ly), (rx, ry)):
        d.line((px, py, px - 60, py + 110), fill=(200, 170, 90, a), width=2); d.line((px, py, px + 60, py + 110), fill=(200, 170, 90, a), width=2)
        d.arc((px - 80, py + 80, px + 80, py + 140), 0, 180, fill=(230, 190, 90, a), width=6)
    n = 6 + int(18 * grow)  # coins on the left pan
    for i in range(n):
        r = i // 6; c = i % 6; ccx = lx - 50 + c * 20 + (r % 2) * 10; ccy = ly + 122 - r * 13
        d.ellipse((ccx - 13, ccy - 6, ccx + 13, ccy + 6), fill=(214, 160, 40, a), outline=(255, 225, 120, a))
    d.rounded_rectangle((rx - 34, ry + 80, rx + 4, ry + 126), 8, fill=(220, 210, 185, a)); d.text((rx - 15, ry + 103), "rice", font=F("b", 13), fill=(80, 60, 30, a), anchor="mm")
    d.rounded_rectangle((rx + 10, ry + 86, rx + 40, ry + 126), 6, fill=(190, 200, 210, a)); d.text((rx + 25, ry + 106), "milk", font=F("b", 11), fill=(40, 50, 60, a), anchor="mm")
    d.text((lx, y0 + 520), "MONEY", font=F("k", 26), fill=GOLD + (a,), anchor="mm"); d.text((rx, y0 + 520), "GOODS", font=F("k", 26), fill=SOFT + (a,), anchor="mm")
    if grow > .3:
        aa = int(a * seg(grow, .3, .7))
        d.text((x1 - 34, y0 + 42), f"PRICE × {1 + 3 * grow:.1f}", font=F("k", 28), fill=RED + (aa,), anchor="rm")

def fx_bread(d, s, t, a, p):
    x0, y0, x1, y1 = RP(500, 620)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "ONE LOAF OF BREAD · BERLIN", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    q = ease(seg(t, ts(s, 2) + .3, ts(s, 2) + 4.0))
    v = 160 * (200e9 / 160) ** q if t > ts(s, 1) else None
    if v is not None:
        f = F("k", 58 if v < 1e9 else 46)
        d.text((x0 + 34, y0 + 122), intl(v), font=f, fill=(WHITE if q < .05 else RED) + (a,), anchor="lm")
        d.text((x0 + 34, y0 + 180), "marks  ·  end 1922 → late 1923" if q > .02 else "marks  ·  end of 1922", font=F("b", 24), fill=SOFT + (a,), anchor="lm")
    q2 = at(s, t, 3, .4, .6)
    if q2 > 0:
        aa = int(a * q2)
        d.line((x0 + 34, y0 + 220, x1 - 34, y0 + 220), fill=(255, 255, 255, int(40 * q2)), width=2)
        d.text((x0 + 34, y0 + 262), "Café · coffee on the menu", font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y0 + 262), "5,000", font=F("k", 34), fill=WHITE + (aa,), anchor="rm")
        q3 = at(s, t, 3, 3.2, .6); a3 = int(a * q3)
        d.text((x0 + 34, y0 + 314), "Bill after two cups", font=F("s", 26), fill=SOFT + (a3,), anchor="lm")
        d.text((x1 - 34, y0 + 314), "14,000", font=F("k", 34), fill=RED + (a3,), anchor="rm")
    q4 = at(s, t, 5, .4, .6)
    if q4 > 0:
        aa = int(a * q4)
        d.line((x0 + 34, y0 + 356, x1 - 34, y0 + 356), fill=(255, 255, 255, int(40 * q4)), width=2)
        d.text((x0 + 34, y0 + 398), "Nov 1923 · US$1 =", font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        d.text((x0 + 34, y0 + 452), "4,200,000,000,000 marks", font=F("k", 40), fill=RED + (aa,), anchor="lm")

def fx_double(d, s, t, a, p):
    x0, y0, x1, y1 = RP(470, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "PRICES DOUBLING EVERY ~25 HOURS", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    q = seg(t, ts(s, 3) + .5, ts(s, 3) + 6.5)
    hours = 720 * q; v = 10 * 2 ** (hours / 24.7)
    cx, cy, R = x0 + 120, y0 + 200, 80
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=SOFT + (a,), width=5)
    ang = math.radians(-90 + hours * 30); d.line((cx, cy, cx + (R - 18) * math.cos(ang), cy + (R - 18) * math.sin(ang)), fill=GOLD + (a,), width=5)
    ang2 = math.radians(-90 + hours * 360 / 12 / 12); d.line((cx, cy, cx + (R - 38) * math.cos(ang2), cy + (R - 38) * math.sin(ang2)), fill=WHITE + (a,), width=7)
    d.text((cx, cy + R + 34), f"Day {hours / 24:.0f}", font=F("k", 30), fill=WHITE + (a,), anchor="mm")
    lab = "₹" + inr(v) if v < 1e7 else f"₹{v / 1e7:,.0f} crore"
    col = WHITE if v < 100 else (AMBER if v < 1e6 else RED)
    d.text((x0 + 250, y0 + 150), "a ₹10 tea", font=F("s", 26), fill=SOFT + (a,), anchor="lm")
    d.text((x0 + 250, y0 + 210), lab, font=F("k", 46 if v < 1e7 else 40), fill=col + (a,), anchor="lm")
    q2 = at(s, t, 4, .3, .6)
    if q2 > 0:
        aa = int(a * q2)
        d.line((x0 + 34, y0 + 330, x1 - 34, y0 + 330), fill=(255, 255, 255, int(40 * q2)), width=2)
        d.text((x0 + 34, y0 + 372), "Zimbabwe's biggest note", font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
        d.text((x0 + 34, y0 + 422), "Z$ 100,000,000,000,000", font=F("k", 40), fill=GOLD + (aa,), anchor="lm")

def fx_zeros(d, s, t, a, p):
    x0, y0, x1, y1 = RP(420, 620)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "VENEZUELA · CUTTING ZEROS", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    q = at(s, t, 2, .3, .6)
    if q > 0:
        aa = int(a * q)
        d.text((x0 + 34, y0 + 100), "A 2.4 kg chicken (2018)", font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        digits = "14,600,000"; cut = ease(seg(t, ts(s, 3) + .6, ts(s, 3) + 2.0))
        f = F("k", 64); x = x0 + 34; y = y0 + 176
        d.text((x, y), digits, font=f, fill=WHITE + (aa,), anchor="lm")
        if cut > 0:
            wfull = d.textlength(digits, font=f); wkeep = d.textlength("14,600,000"[:-6], font=f)
            d.line((x + wkeep + 4, y + 2, x + wkeep + 4 + (wfull - wkeep) * cut, y + 2), fill=RED + (aa,), width=8)
            if cut > .9:
                d.text((x0 + 34, y0 + 262), "→  146", font=F("k", 54), fill=GOLD + (aa,), anchor="lm")
                d.text((x0 + 230, y0 + 266), "new bolívars", font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
        q4 = at(s, t, 4, .3, .6)
        if q4 > 0:
            a4 = int(a * q4)
            d.text((x0 + 34, y0 + 340), "Same chicken. Same problem.", font=F("k", 32), fill=RED + (a4,), anchor="lm")
            d.text((x0 + 34, y0 + 382), "≈ US$2 either way", font=F("s", 24), fill=SOFT + (a4,), anchor="lm")

def fx_growth(d, s, t, a, p):
    x0, y0, x1, y1 = RP(500, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "MONEY SHOULD GROW WITH GOODS", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    gx0, gy0, gx1, gy1 = x0 + 50, y0 + 90, x1 - 40, y0 + 400
    d.line((gx0, gy1, gx1, gy1), fill=SOFT + (int(a * .5),), width=2); d.line((gx0, gy0, gx0, gy1), fill=SOFT + (int(a * .5),), width=2)
    q = seg(t, ts(s, 2) + .3, ts(s, 2) + 3.0)
    def curve(k, col, w, frac):
        pts = []
        for j in range(int(60 * frac) + 1):
            u = j / 60; pts.append((gx0 + (gx1 - gx0) * u, gy1 - (gy1 - gy0) * (k(u))))
        if len(pts) > 1: d.line(pts, fill=col, width=w)
    curve(lambda u: .25 * u + .05, GREEN + (a,), 6, q)
    curve(lambda u: .27 * u + .05, GOLD + (a,), 4, q)
    if q > .9:
        d.text((gx1, gy1 - (gy1 - gy0) * .30 - 30), "goods", font=F("b", 22), fill=GREEN + (a,), anchor="rm")
        d.text((gx1, gy1 - (gy1 - gy0) * .32 + 30), "money", font=F("b", 22), fill=GOLD + (a,), anchor="rm")
    q2 = seg(t, ts(s, 4) + .5, ts(s, 4) + 3.0)
    if q2 > 0:
        curve(lambda u: .05 + .27 * u + .75 * max(0, u - .35) ** 1.6 * 2.2, RED + (a,), 6, q2)
        if q2 > .9: d.text((gx0 + (gx1 - gx0) * .62, gy0 + 10), "money too fast → inflation", font=F("b", 22), fill=RED + (a,), anchor="mm")
    q3 = at(s, t, 1, .3, .6)
    if q3 > 0:
        d.text((x0 + 34, y0 + 452), "Notes in circulation FY26:", font=F("s", 24), fill=SOFT + (int(a * q3),), anchor="lm")
        d.text((x1 - 34, y0 + 452), "+11.9%", font=F("k", 34), fill=GOLD + (int(a * q3),), anchor="rm")

def fx_band(d, s, t, a, p):
    x0, y0, x1, y1 = RP(470, 620)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "INDIA · RETAIL INFLATION · OCT 2026", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    bx0, bx1, by = x0 + 50, x1 - 50, y0 + 190
    def X(v): return bx0 + (bx1 - bx0) * v / 10
    d.rounded_rectangle((bx0, by - 14, bx1, by + 14), 14, fill=(255, 255, 255, int(a * .12)))
    d.rounded_rectangle((X(2), by - 14, X(6), by + 14), 6, fill=GREEN + (int(a * .75),))
    for v in (0, 2, 4, 6, 8, 10):
        d.text((X(v), by + 44), f"{v}%", font=F("b", 20), fill=SOFT + (a,), anchor="mm")
    q1 = at(s, t, 1, .3, .6)
    if q1 > 0:
        d.line((X(4), by - 30, X(4), by + 22), fill=WHITE + (int(a * q1),), width=4)
        d.text((X(4), by - 44), "target 4%", font=F("b", 20), fill=WHITE + (int(a * q1),), anchor="mm")
        d.text((X(6), by - 44), "limit 6%", font=F("b", 20), fill=AMBER + (int(a * q1),), anchor="mm")
    q = ease(seg(t, .9, 2.4)); v = 6.09 * q
    d.polygon([(X(v) - 14, by - 62 + 90), (X(v) + 14, by - 62 + 90), (X(v), by - 30 + 90)], fill=RED + (a,))
    d.text((x0 + 34, y0 + 110), f"{v:.2f}%", font=F("k", 56), fill=(RED if v > 6 else WHITE) + (a,), anchor="lm")
    q2 = at(s, t, 2, .3, .6)
    if q2 > 0:
        aa = int(a * q2)
        d.rounded_rectangle((x0 + 34, y0 + 290, x0 + 290, y0 + 360), 16, fill=(20, 40, 50, aa))
        d.text((x0 + 162, y0 + 325), "Repo 5.50%", font=F("k", 30), fill=GOLD + (aa,), anchor="mm")
    q3 = at(s, t, 4, .3, .6)
    if q3 > 0:
        aa = int(a * q3)
        d.rounded_rectangle((x0 + 310, y0 + 290, x1 - 34, y0 + 360), 16, fill=(20, 40, 50, aa))
        d.text(((x0 + 310 + x1 - 34) / 2, y0 + 325), "MPC · 2–4 Dec", font=F("k", 30), fill=WHITE + (aa,), anchor="mm")
        d.text((x0 + 34, y0 + 410), "Many expect +0.25% · not certain", font=F("s", 23), fill=SOFT + (aa,), anchor="lm")

def fx_decay(d, s, t, a, p):
    x0, y0, x1, y1 = RP(520, 620)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "₹1,00,000 KEPT AS CASH · 6% INFLATION", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    gx0, gy0, gx1, gy1 = x0 + 60, y0 + 100, x1 - 50, y0 + 380
    d.line((gx0, gy1, gx1, gy1), fill=SOFT + (int(a * .5),), width=2)
    for yr in (0, 4, 8, 12): d.text((gx0 + (gx1 - gx0) * yr / 12, gy1 + 24), f"{yr}y", font=F("b", 18), fill=SOFT + (a,), anchor="mm")
    q = seg(t, ts(s, 2) + .2, ts(s, 2) + 5.0)
    yrs = 12 * q
    flat = [(gx0, gy0 + 20), (gx0 + (gx1 - gx0) * q, gy0 + 20)]
    d.line(flat, fill=SOFT + (a,), width=4)
    pts = [(gx0 + (gx1 - gx0) * (u / 120), gy0 + 20 + (gy1 - gy0 - 20) * (1 - 1.06 ** (-12 * u / 120))) for u in range(int(120 * q) + 1)]
    if len(pts) > 1: d.line(pts, fill=RED + (a,), width=6)
    val = 1e5 / 1.06 ** yrs
    d.text((x0 + 34, y0 + 440), "Count:", font=F("s", 24), fill=SOFT + (a,), anchor="lm")
    d.text((x0 + 150, y0 + 440), "₹1,00,000", font=F("k", 30), fill=WHITE + (a,), anchor="lm")
    d.text((x0 + 34, y0 + 486), "Buys:", font=F("s", 24), fill=SOFT + (a,), anchor="lm")
    d.text((x0 + 150, y0 + 486), "₹" + inr(val), font=F("k", 30), fill=(RED if q > .05 else WHITE) + (a,), anchor="lm")
    d.text((x1 - 34, y0 + 462), f"Year {yrs:.0f}", font=F("k", 34), fill=GOLD + (a,), anchor="rm")
    if yrs >= 10:
        xm = gx0 + (gx1 - gx0) * 10 / 12; ym = gy0 + 20 + (gy1 - gy0 - 20) * (1 - 1.06 ** -10)
        d.ellipse((xm - 8, ym - 8, xm + 8, ym + 8), fill=RED + (a,)); d.text((xm, ym + 30), "₹55,839", font=F("b", 20), fill=RED + (a,), anchor="mm")

def fx_real(d, s, t, a, p):
    x0, y0, x1, y1 = RP(470, 600)
    panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 42), "INTEREST − INFLATION = REAL GROWTH", font=F("b", 21), fill=GOLD + (a,), anchor="lm")
    rows = [("FD interest (example)", 7.0, GOLD, 0), ("Inflation (Oct 2026)", 6.09, RED, 0), ("Real growth", 0.86, GREEN, 1)]
    for j, (lab, v, col, k) in enumerate(rows):
        q = at(s, t, k, .3 + (1.2 if j == 1 else 0), .9); aa = int(a * min(1, q * 2))
        if aa <= 4: continue
        y = y0 + 110 + j * 110
        d.text((x0 + 34, y), lab, font=F("s", 26), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y), f"{v * q:.2f}%", font=F("k", 34), fill=col + (aa,), anchor="rm")
        bar(d, x0 + 34, y + 28, 532, 26, v / 7.5 * q, col, aa)
    q3 = at(s, t, 1, 2.0, .6)
    if q3 > 0: d.text((x0 + 34, y0 + 430), "Before tax. Illustration only.", font=F("s", 22), fill=SOFT + (int(a * q3),), anchor="lm")

def recap(im, s, t):
    p = ease(seg(t, .4, 1.0)) * (1 - ease(seg(t, L(s) - .5, L(s))))
    if p <= .02: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * p)
    x0, y0 = 70, 250; panel(d, (x0, y0, x0 + 1100, y0 + 500), p)
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"][:5]):
        q = ease(seg(t, ts(s, k) + .2, ts(s, k) + .7))
        if q <= .02: continue
        y = y0 + 70 + k * 88; aa = int(a * q)
        d.ellipse((x0 + 40, y - 30, x0 + 100, y + 30), fill=GOLD + (aa,))
        d.text((x0 + 70, y), str(k + 1), font=F("k", 34), fill=INKD + (aa,), anchor="mm")
        d.text((x0 + 130, y), tg, font=F("k", 42), fill=WHITE + (aa,), anchor="lm")
    im.paste(lay, (0, 0), lay)

def endcard(im, s, t):
    if t < ts(s, 5): return
    p = back(seg(t, ts(s, 5), ts(s, 5) + .5)); d = ImageDraw.Draw(im)
    bw, bh = 480 * p, 112 * p; cx, cy = W - 380, 360
    if p > 0: d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], int(30 * p), fill=(230, 33, 23))
    if p > .8:
        d.text((cx, cy), "SUBSCRIBE", font=F("k", 56), fill=WHITE, anchor="mm")
        d.text((cx, cy + 110), "calcsouq.com", font=F("b", 36), fill=GOLD, anchor="mm")

FX = {"crore": fx_crore, "flow": fx_flow, "cost": fx_cost, "split": fx_split, "gold": fx_gold, "crowd": fx_crowd, "tea": fx_tea,
      "scale": fx_scale, "bread": fx_bread, "double": fx_double, "zeros": fx_zeros, "growth": fx_growth, "band": fx_band,
      "decay": fx_decay, "real": fx_real}
def graphic(im, s, t):
    fx = SC[s].get("fx")
    lay = None
    if s in ("S01", "S06"):
        cp = (ease(seg(t, ts(s, 1), ts(s, 1) + 1.5)) * (1 - ease(seg(t, ts(s, 3) + 1, ts(s, 3) + 2.5)))) if s == "S01" else (ease(seg(t, ts(s, 2), ts(s, 2) + 1.5)) * (1 - ease(seg(t, ts(s, 4) + 1, ts(s, 4) + 3))))
        if cp > .02: lay = layer(); coins(lay, t, cp * .8)
    if fx in FX:
        p = vis(s, t)
        if p > .02:
            lay = lay or layer(); d = ImageDraw.Draw(lay); FX[fx](d, s, t, int(255 * p), p)
    if lay is not None: im.paste(lay, (0, 0), lay)
    if fx == "recap": recap(im, s, t); endcard(im, s, t)

def subtitle(im, s, t):
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"]):
        t0 = ts(s, k) - .05; t1 = ts(s, k + 1) - .05 if k + 1 < len(SC[s]["s"]) else AUDIO[s] + .5
        if t0 <= t < t1:
            d = ImageDraw.Draw(im); f = F("s", 40); lines = wrap(d, e, f, 1600)
            y0 = 1045 - 56 * len(lines)
            lay = layer(); ld = ImageDraw.Draw(lay)
            w = max(d.textlength(l, font=f) for l in lines) + 60
            ld.rounded_rectangle((W / 2 - w / 2, y0 - 34, W / 2 + w / 2, 1045 - 34 + 30), 16, fill=(0, 0, 0, 150))
            im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im)
            for j, l in enumerate(lines): d.text((W / 2, y0 + j * 56), l, font=f, fill=WHITE, anchor="mm")
            return

def frame(s, t):
    i = ORDER.index(s); dur = L(s); hasB = "B" in SC[s]
    mvA, mvB = MOVES[i % 4], MOVES[(i + 2) % 4]
    if hasB:
        mid = dur * .5; A = cam(s + "A", seg(t, 0, mid + .9), mvA)
        p = seg(t, mid - .7, mid + .7)
        if p > 0:
            B = cam(s + "B", seg(t, mid - .7, dur), mvB); A = Image.blend(A, B, ease(p)) if p < 1 else B
    else:
        A = cam(s + "A", seg(t, 0, dur), mvA)
    if i == 0 and t < .8: A = Image.blend(Image.new("RGB", (W, H)), A, ease(t / .8))
    if t > dur - .35 and i < len(ORDER) - 1: A = Image.blend(A, Image.new("RGB", (W, H)), ease(seg(t, dur - .35, dur)) * .7)
    if i > 0 and t < .35: A = Image.blend(Image.new("RGB", (W, H)), A, .3 + .7 * ease(t / .35))
    im = grade(A)
    chapter(im, s, t); graphic(im, s, t); card(im, s, t); subtitle(im, s, t)
    d = ImageDraw.Draw(im); d.text((W - 60, 1062), "CalcSouq", font=F("b", 22), fill=(220, 220, 225), anchor="rm")
    return im

def render(s, out_dir="/tmp/ytpm"):
    os.makedirs(out_dir, exist_ok=True); out = f"{out_dir}/{s}.mp4"; tmp = f"{out_dir}/{s}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = round(L(s) * FPS)
    for i in range(n): p.stdin.write(frame(s, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, n / FPS, flush=True)

def timeline():
    off, out = 0.0, {}
    for s in ORDER: out[s] = round(off, 3); off += round(L(s) * FPS) / FPS
    return out, off

def write_srt(path, lang, shifts=None):
    """shifts: {scene: seconds of B-roll inserted before it (cumulative)}"""
    def stamp(x): h, r = divmod(x, 3600); m, sec = divmod(r, 60); return f"{int(h):02}:{int(m):02}:{int(sec):02},{int(round((sec % 1) * 1000)) % 1000:03}"
    st, _ = timeline(); n, out = 1, []
    for s in ORDER:
        sh = (shifts or {}).get(s, 0)
        rows = SC[s]["s"]
        for k, (m, e, mv, tg) in enumerate(rows):
            t0 = ts(s, k); t1 = ts(s, k + 1) if k + 1 < len(rows) else AUDIO[s] + .3
            out.append(f"{n}\n{stamp(st[s] + sh + t0)} --> {stamp(st[s] + sh + t1)}\n{e if lang == 'en' else m}\n"); n += 1
    open(path, "w").write("\n".join(out)); print(path, n - 1)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--frame": frame(a[1], float(a[2])).save(a[3])
    elif a and a[0] in ("--srt-en", "--srt-ml"):
        sh = json.load(open(a[2])) if len(a) > 2 else None; write_srt(a[1], a[0][-2:], sh)
    elif a and a[0] == "--timeline": print(json.dumps(timeline(), indent=1))
    else:
        for s in a: render(s)
