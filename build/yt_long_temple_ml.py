"""CalcSouq Malayalam long video: "Temple: Deepinder Goyal's brain wearable, explained" (1920x1080, ~15.7 min).
Look: hyper-real stills (teal/gold grade, slow camera) plus code-drawn explainers on a dark lab backdrop: a gold pebble sensor,
head cross-sections with light paths, a timeline, correlation bars, spec cards, funding count-ups, a checklist and a
subscribe / Instagram end card. No real people are drawn. Burnt-in English subtitles, chapter headers, lower-third cards.
Usage: python3 yt_long_temple_ml.py S01 S02 ... | --frame S08 20 out.png | --srt-en out.srt | --srt-ml out.srt | --timeline
"""
import sys, os, json, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp, mix
from yt_long_rates import wrap
from PIL import Image, ImageDraw, ImageFont
import numpy as np
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/long/2026-12-08-temple-wearable-deepinder-goyal-malayalam")
IMG = os.path.join(HERE, "reel_assets/2026-12-08-temple")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
ORDER = list(SC.keys())
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
PAD = 1.1
END_HOLD = 20.0   # end card hold after the last line (YouTube end-screen elements, max 20 s)
CLEAN = os.environ.get("HG_CLEAN") == "1"
GOLD = (245, 195, 60); WHITE = (255, 255, 255); RED = (232, 72, 64); AMBER = (245, 160, 40); GREEN = (60, 200, 130)
TEAL = (40, 190, 200); INKD = (8, 14, 20); SOFT = (205, 215, 220); SKIN = (214, 160, 128); BONE = (226, 214, 190); BRAIN = (232, 150, 170)
IRED = (255, 70, 70); BLUE = (90, 150, 255); PURPLE = (170, 110, 255); YTRED = (230, 33, 23)
SWITCH = {"S01": 3, "S02": 2, "S03": 1, "S05": 3, "S07": 1, "S09": 3, "S10": 2, "S12": 1, "S14": 1}
_MF = {}
def MF(s):
    if s not in _MF: _MF[s] = ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), int(s), layout_engine=ImageFont.Layout.RAQM)
    return _MF[s]
def L(s): return AUDIO[s] + (END_HOLD if s == ORDER[-1] else PAD)
STARTS = json.load(open(os.path.join(FOLDER, "starts.json"))) if os.path.exists(os.path.join(FOLDER, "starts.json")) else {}
def ts(s, k):
    if s in STARTS: return STARTS[s][k] if k < len(STARTS[s]) else AUDIO[s]
    lens = [len(m) + 1 for m, *_ in SC[s]["s"]]; return AUDIO[s] * sum(lens[:k]) / sum(lens)
def t_end(s, k): return ts(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s)
def at(s, t, k, d=.3, dur=.6): return ease(seg(t, ts(s, k) + d, ts(s, k) + d + dur))
def live(s, t, k0, k1=None, d=.2):
    """fade in at sentence k0, fade out at sentence k1 (if given)"""
    q = at(s, t, k0, d, .6)
    if k1 is not None and k1 < len(SC[s]["s"]): q *= 1 - at(s, t, k1, 0, .5)
    return q
def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ---- stills with slow camera ----------------------------------------------------------------
_IM = {}
def img(k):
    if k not in _IM:
        im = Image.open(os.path.join(IMG, k + ".png")).convert("RGB"); tw, th = int(W * 1.22), int(H * 1.22)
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
def vignette():
    global _VG
    if _VG is None:
        yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
        dx = (xx - W / 8) / (W / 8); dy = (yy - H / 8) / (H / 8); r = dx * dx * .55 + dy * dy * .8
        a = np.clip((r - .35) * 190, 0, 200)
        bot = H // 4 - 70; a = np.where(yy > bot, np.maximum(a, 215 * np.clip((yy - bot) / 70, 0, 1) ** 1.3), a)
        a = np.where(yy < 45, np.maximum(a, 160 * np.clip(1 - yy / 45, 0, 1) ** 1.5), a)
        _VG = Image.fromarray(a.astype(np.uint8), "L").resize((W, H), Image.BILINEAR)
    return _VG
def grade(im):
    im = Image.blend(im, Image.new("RGB", (W, H), (10, 40, 48)), .10)
    im.paste((0, 0, 0), (0, 0), vignette()); return im

# ---- drawn backdrop ---------------------------------------------------------------------------
_BG = None
def backdrop_base():
    global _BG
    if _BG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * .55) / W) ** 2 + ((yy - H * .45) / H) ** 2)
        base = np.zeros((H, W, 3), np.float32)
        base[..., 0] = 8 + 22 * np.exp(-r * 3.2); base[..., 1] = 12 + 30 * np.exp(-r * 3.0); base[..., 2] = 20 + 46 * np.exp(-r * 2.6)
        glow_ = np.exp(-(((xx - W * .85) / (W * .35)) ** 2 + ((yy - H * .15) / (H * .4)) ** 2))
        base[..., 0] += 34 * glow_; base[..., 1] += 22 * glow_; base[..., 2] += 4 * glow_
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
        d = ImageDraw.Draw(im, "RGBA")
        for x in range(0, W, 80): d.line((x, 0, x, H), fill=(120, 200, 220, 8))
        for y in range(0, H, 80): d.line((0, y, W, y), fill=(120, 200, 220, 8))
        _BG = im
    return _BG
_R = random.Random(11); DUST = [(_R.random(), _R.random(), .4 + _R.random(), _R.random() * 6.28) for _ in range(70)]
def backdrop(t):
    im = backdrop_base().copy(); d = ImageDraw.Draw(im, "RGBA")
    for x, y, z, ph in DUST:
        cx = (x * W + t * 14 * z) % W; cy = (y * H + 18 * math.sin(t * .4 + ph)) % H; r = 1.2 + 2.2 * z
        a = int(60 + 80 * (.5 + .5 * math.sin(t * 1.3 + ph)))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 220, 235, a))
    return im

# ---- sprites --------------------------------------------------------------------------------
_GL = {}
def glow(col, r):
    key = (col, int(r))
    if key not in _GL:
        n = int(r) * 2; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) - r
        a = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 2.2 * 255
        arr = np.zeros((n, n, 4), np.uint8); arr[..., :3] = col; arr[..., 3] = a.astype(np.uint8)
        _GL[key] = Image.fromarray(arr, "RGBA")
    return _GL[key]
def put(lay, spr, x, y, alpha=1.0):
    if alpha <= .01: return
    if alpha < .99:
        spr = spr.copy(); a = spr.getchannel("A").point(lambda v: int(v * alpha)); spr.putalpha(a)
    lay.alpha_composite(spr, (int(x - spr.width / 2), int(y - spr.height / 2)))
_PB = {}
def pebble(rx, ry, col=GOLD):
    """shaded gold pebble (the generic sensor), cached sprite"""
    key = (int(rx), int(ry), col)
    if key not in _PB:
        w, h = int(rx * 2 + 4), int(ry * 2 + 4); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        u = (xx - w / 2) / rx; v = (yy - h / 2) / ry; rr = np.sqrt(u * u + v * v)
        hl = np.clip(1 - np.sqrt((u + .35) ** 2 + (v + .45) ** 2) / .7, 0, 1)
        shade = np.clip(1.08 - .5 * rr ** 2 - .18 * v, 0, 1)
        arr = np.zeros((h, w, 4), np.float32)
        for i in range(3): arr[..., i] = col[i] * shade + 255 * hl ** 2 * .8
        arr[..., 3] = np.clip((1 - rr) * min(rx, ry) * 1.5, 0, 1) * 255
        _PB[key] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    return _PB[key]
def sensor(lay, x, y, s=1.0, a=1.0, col=GOLD):
    put(lay, glow(col, 120 * s), x, y, a * .45); put(lay, pebble(70 * s, 48 * s, col), x, y, a)

def label(d, x, y, txt, f, col=WHITE, a=255, anchor="mm", stroke=3):
    d.text((x, y), txt, font=f, fill=col + (a,), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, int(a * .7)))
def pill(d, x, y, txt, f, col, a, fg=INKD, pad=22):
    w = d.textlength(txt, font=f); h = f.size + 22
    d.rounded_rectangle((x - w / 2 - pad, y - h / 2, x + w / 2 + pad, y + h / 2), h // 2, fill=col + (a,))
    d.text((x, y), txt, font=f, fill=fg + (a,), anchor="mm")
def panel(d, box, p, outline=GOLD):
    d.rounded_rectangle(box, 30, fill=(6, 12, 18, int(222 * p)), outline=outline + (int(110 * p),), width=2)
def bar(d, x, y, w, h, frac, col, a):
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=(255, 255, 255, int(a * .10)))
    if frac > 0: d.rounded_rectangle((x, y, x + max(h, w * min(frac, 1)), y + h), h // 2, fill=col + (a,))
def arrow(d, x1, y1, x2, y2, p, col, a, w=8, head=22):
    if p <= 0: return
    x, y = lerp(x1, x2, p), lerp(y1, y2, p); d.line([(x1, y1), (x, y)], fill=col + (a,), width=w)
    ang = math.atan2(y2 - y1, x2 - x1)
    d.polygon([(x + head * math.cos(ang), y + head * math.sin(ang)), (x + head * math.cos(ang + 2.5), y + head * math.sin(ang + 2.5)),
               (x + head * math.cos(ang - 2.5), y + head * math.sin(ang - 2.5))], fill=col + (a,))
def box(d, x, y, w, h, a, col=GOLD, fill=(8, 16, 24)):
    d.rounded_rectangle((x, y, x + w, y + h), 24, fill=fill + (int(a * .92),), outline=col + (int(a * .75),), width=3)
def check(d, x, y, ok, a, s=1.0):
    col = GREEN if ok else RED
    d.ellipse((x - 26 * s, y - 26 * s, x + 26 * s, y + 26 * s), fill=col + (a,))
    if ok: d.line([(x - 12 * s, y), (x - 3 * s, y + 10 * s), (x + 14 * s, y - 10 * s)], fill=WHITE + (a,), width=int(6 * s))
    else:
        d.line([(x - 10 * s, y - 10 * s), (x + 10 * s, y + 10 * s)], fill=WHITE + (a,), width=int(6 * s))
        d.line([(x - 10 * s, y + 10 * s), (x + 10 * s, y - 10 * s)], fill=WHITE + (a,), width=int(6 * s))

# ---- generic head profile (side view, facing right), anonymous --------------------------------
def head(d, cx, cy, s, a, col=(40, 70, 90), line=(120, 200, 220), brain=False, temple=True):
    P = [(-.55, .95), (-.62, .4), (-.66, -.15), (-.55, -.65), (-.25, -.95), (.15, -1.0), (.45, -.82), (.6, -.5), (.62, -.25),
         (.7, -.05), (.78, .1), (.68, .2), (.7, .3), (.64, .42), (.6, .55), (.45, .62), (.3, .66), (.22, .95)]
    pts = [(cx + x * s, cy + y * s) for x, y in P]
    d.polygon(pts, fill=col + (int(a * .85),), outline=line + (a,))
    d.line(pts + [pts[0]], fill=line + (a,), width=4)
    if brain:
        d.ellipse((cx - .5 * s, cy - .86 * s, cx + .42 * s, cy - .02 * s), fill=BRAIN + (int(a * .35),), outline=BRAIN + (int(a * .8),), width=3)
        for i in range(5):
            yy = cy - .75 * s + i * .14 * s
            d.arc((cx - .42 * s, yy - .06 * s, cx + .3 * s, yy + .12 * s), 200, 340, fill=BRAIN + (int(a * .6),), width=2)
    return (cx + .44 * s, cy - .3 * s)  # temple point

# =============================== per-chapter graphics =============================================
def fx_hook(lay, d, s, t, a, p):
    if t < ts(s, 3) - .4:  # over the first stills: small date pill, then the device name
        q = live(s, t, 0, 2);
        if q > 0: pill(d, W - 360, 300, "3 JAN 2026 · PODCAST", F("k", 34), GOLD, int(a * q))
        q2 = live(s, t, 2, 3)
        if q2 > 0: label(d, W - 360, 300, "TEMPLE", F("k", 110), GOLD, int(a * q2))
        return
    cx, cy = W - 470, 400
    q3 = live(s, t, 3, None)
    sensor(lay, cx, cy - 40, 1.25, q3 * (.6 + .4 * math.sin(t * 1.5) ** 2)); d = ImageDraw.Draw(lay)
    label(d, cx, cy + 90, "₹85,000", F("k", 96), GOLD, int(a * q3))
    q4 = live(s, t, 4)
    if q4 > 0: pill(d, cx, cy + 200, "Doctors: 'fancy toy'", F("k", 36), RED, int(a * q4), fg=WHITE)
    q5 = live(s, t, 5)
    if q5 > 0:
        label(d, 560, 420, "FUTURE", F("k", 110), GREEN, int(a * q5)); label(d, 560, 530, "or", F("b", 50), SOFT, int(a * q5))
        label(d, 560, 640, "HYPE?", F("k", 110), RED, int(a * q5))

def fx_bio(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: pill(d, W - 420, 260, "CO-FOUNDER · ZOMATO", F("k", 34), GOLD, int(a * q))
        return
    rows = [(1, "Eternal", "Zomato + Blinkit · CEO", GOLD), (2, "Jan 2026", "Steps down as CEO", AMBER),
            (4, "Oct 2025", "Continue Research · $25M", TEAL), (4, "2025", "LAT Aerospace", TEAL), (5, "2026", "Temple", GOLD)]
    x0, y0 = 760, 240
    d.line((x0, y0, x0, y0 + 4 * 120), fill=SOFT + (int(a * .4),), width=4)
    for j, (k, when, what, col) in enumerate(rows):
        q = at(s, t, k, .2 + .5 * (j == 3), .6); aa = int(a * q)
        if aa <= 4: continue
        y = y0 + j * 120; d.ellipse((x0 - 16, y - 16, x0 + 16, y + 16), fill=col + (aa,))
        d.text((x0 + 50, y - 18), when, font=F("b", 28), fill=col + (aa,), anchor="lm")
        d.text((x0 + 50, y + 22), what, font=F("k", 40), fill=WHITE + (aa,), anchor="lm")
    q = at(s, t, 5, .4)
    if q > 0: sensor(lay, x0 + 760, y0 + 480, .7, q)

def fx_gravity(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: pill(d, W - 520, 260, "GRAVITY AGEING HYPOTHESIS", F("k", 34), GOLD, int(a * q))
        return
    tilt = at(s, t, 3, .3, 1.4) * (1 - at(s, t, 4, 0, .8))
    cx, cy = W / 2 + 260, 470
    # body silhouette: head + torso + legs, rotates when tilted
    lay2 = layer(); d2 = ImageDraw.Draw(lay2); A = a
    d2.ellipse((cx - 55, cy - 330, cx + 55, cy - 220), fill=(60, 90, 110, A), outline=(120, 200, 220, A), width=4)
    d2.rounded_rectangle((cx - 80, cy - 210, cx + 80, cy + 60), 40, fill=(50, 80, 100, A), outline=(120, 200, 220, A), width=4)
    d2.rounded_rectangle((cx - 70, cy + 60, cx - 10, cy + 330), 26, fill=(50, 80, 100, A), outline=(120, 200, 220, A), width=4)
    d2.rounded_rectangle((cx + 10, cy + 60, cx + 70, cy + 330), 26, fill=(50, 80, 100, A), outline=(120, 200, 220, A), width=4)
    d2.ellipse((cx - 45, cy - 310, cx + 45, cy - 240), fill=BRAIN + (int(A * .5),))
    hb = 1 + .12 * max(0, math.sin(t * 7)) ** 8
    d2.ellipse((cx - 28 * hb, cy - 150 - 22 * hb, cx + 28 * hb, cy - 150 + 22 * hb), fill=RED + (A,))
    up = seg(t, ts(s, 2), ts(s, 2) + 3)
    if up > 0:
        for i in range(3):
            u = (t * .6 + i / 3) % 1; y = lerp(cy - 170, cy - 240, u)
            d2.ellipse((cx - 8, y - 8, cx + 8, y + 8), fill=IRED + (int(A * up * (1 - u)),))
    if tilt > .01: lay2 = lay2.rotate(180 * tilt, center=(cx, cy), resample=Image.BICUBIC)
    lay.alpha_composite(lay2); d = ImageDraw.Draw(lay)
    g = at(s, t, 1, .2)
    for i, x in enumerate((cx - 260, cx + 260)):
        y = 320 + 40 * ((t * .8 + i * .5) % 1)
        arrow(d, x, y, x, y + 180, g, AMBER, int(a * g * .9), w=10)
    if g > 0: label(d, cx - 260, 570, "g", F("k", 54), AMBER, int(a * g))
    q2 = live(s, t, 2, 3)
    if q2 > 0: pill(d, 560, 420, "Heart pumps blood UP", F("k", 38), RED, int(a * q2), fg=WHITE)
    q3 = live(s, t, 3, 4)
    if q3 > 0: pill(d, 560, 420, "Idea: tilt upside down", F("k", 38), GOLD, int(a * q3))
    q4 = live(s, t, 4, 5)
    if q4 > 0:
        d.rounded_rectangle((310, 340, 810, 500), 20, outline=RED + (int(a * q4),), width=8)
        label(d, 560, 420, "NO EVIDENCE", F("k", 66), RED, int(a * q4))
    q5 = live(s, t, 5)
    if q5 > 0:
        pill(d, 560, 380, "Re-framed:", F("b", 34), SOFT, int(a * q5))
        pill(d, 560, 470, "a TESTABLE question", F("k", 42), GREEN, int(a * q5))

TL = [("Nov 2025", "Gravity theory", "S03"), ("Dec 2025", "Explains Temple", "S04"), ("3 Jan 2026", "Podcast goes viral", "S04"),
      ("9 Jan", "'Wait for science'", "S04"), ("Feb 2026", "$54M raised", None), ("1 Nov 2026", "Pre-orders", None),
      ("Nov 2026", "AI companion", None), ("Early 2027", "Delivery", None)]
def fx_timeline(lay, d, s, t, a, p):
    x0, x1, y = 140, W - 140, 470
    d.line((x0, y, x1, y), fill=SOFT + (int(a * .35),), width=5)
    keys = {0: 1, 1: 1, 2: 3, 3: 4}
    for j, (when, what, sc) in enumerate(TL):
        x = x0 + (x1 - x0) * j / (len(TL) - 1)
        if j in keys:
            k = keys[j]; q = at(s, t, k, .2 + (.3 if j == 0 else 0)); aa = int(a * q); hi = j == 2
        else:
            q = at(s, t, 4, .6 + .25 * j); aa = int(a * q * .45); hi = False
        if aa <= 4: continue
        col = GOLD if j in keys else SOFT
        r = 22 if hi else 15
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (aa,))
        up = j % 2 == 0; yy = y - 80 if up else y + 80
        d.text((x, yy - 22), when, font=F("b", 26), fill=col + (aa,), anchor="mm")
        d.text((x, yy + 16), what, font=F("k", 28 if not hi else 32), fill=WHITE + (aa,), anchor="mm")
    q = live(s, t, 0, 1)
    if q > 0:
        sensor(lay, W / 2, 760, .9, q); d = ImageDraw.Draw(lay)
        label(d, W / 2, 860, "on his right temple", F("k", 40), GOLD, int(a * q))
    q2 = live(s, t, 2, 3)
    if q2 > 0: label(d, W / 2, 230, "≈ 1 year of self-testing", F("k", 50), TEAL, int(a * q2))

def fx_name(lay, d, s, t, a, p):
    cx, cy = W / 2 + 330, 520
    q = live(s, t, 0)
    if q <= 0: return
    tp = head(d, cx, cy, 330, int(a * q), brain=at(s, t, 3, .4) > .5)
    q0 = live(s, t, 0, 1)
    if q0 > 0: label(d, 520, 420, "Temple = ക്ഷേത്രം ?", MF(76), GOLD, int(a * q0))
    q1 = at(s, t, 1, .2)
    if q1 > 0:
        r = 34 + 10 * math.sin(t * 4); d.ellipse((tp[0] - r, tp[1] - r, tp[0] + r, tp[1] + r), outline=GOLD + (int(a * q1),), width=6)
        if at(s, t, 2, .1) <= 0: label(d, 520, 420, "Temple = ചെന്നി", MF(80), GOLD, int(a * q1 * (1 - at(s, t, 3, 0, .5))))
    q2 = at(s, t, 2, .2)
    if q2 > 0:
        sensor(lay, tp[0], tp[1], .55, q2); d = ImageDraw.Draw(lay)
        if at(s, t, 3, 0) <= 0: label(d, 520, 420, "worn here", F("k", 70), GOLD, int(a * q2))
    for i, txt in enumerate(("Thin skin", "No hair", "Thinner skull")):
        qq = at(s, t, 3, .3 + i * .9)
        if qq > 0: pill(d, 470, 330 + i * 110, txt, F("k", 40), TEAL, int(a * qq))

def fx_quotes(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        cards = [(0, 1, "Dr Suvrankar Datta · AIIMS Delhi", "'zero scientific standing'"), (1, 2, "Dr Datta", "'don't waste your money'"),
                 (2, 3, "Dr Cyriac Abby Philips · Liver Doc", "questions the evidence")]
        for k0, k1, who, what in cards:
            q = live(s, t, k0, k1)
            if q <= 0: continue
            aa = int(a * q); x0, y0 = W - 880, 230 + 20 * (1 - q)
            box(d, x0, y0, 820, 220, aa, RED)
            d.text((x0 + 40, y0 + 60), who, font=F("b", 30), fill=SOFT + (aa,), anchor="lm")
            d.text((x0 + 40, y0 + 140), what, font=F("k", 50), fill=WHITE + (aa,), anchor="lm")
        return
    layers_diagram(lay, d, s, t, a, light=False)
    q4 = live(s, t, 4)
    if q4 > 0:
        aa = int(a * q4); box(d, 120, 240, 760, 220, aa, GREEN)
        d.text((160, 300), "Deepinder Goyal", font=F("b", 30), fill=SOFT + (aa,), anchor="lm")
        d.text((160, 380), "'Fitness tracker,", font=F("k", 46), fill=WHITE + (aa,), anchor="lm")
        d.text((160, 432), " not a medical device'", font=F("k", 40), fill=WHITE + (aa,), anchor="lm")

def layers_diagram(lay, d, s, t, a, light=True, rays=0.0, deep=0.0, artery=0.0):
    """cross-section at the temple: sensor on top, skin, artery, skull, brain"""
    x0, x1 = W / 2 + 40, W - 120; y = 250
    rows = [("SENSOR", 70, None), ("Skin", 70, SKIN), ("Scalp artery", 60, (180, 40, 50)), ("Skull", 90, BONE), ("Brain", 190, BRAIN)]
    q = at(s, t, SWITCH.get(s, 0), 0, .8) if s in SWITCH else 1
    aa = int(a * q)
    if aa <= 4: return
    yy = y
    for name, h, col in rows:
        if col:
            d.rectangle((x0, yy, x1, yy + h), fill=col + (int(aa * (.55 if name != "Scalp artery" else .35 + .5 * artery)),))
            d.text((x0 + 20, yy + h / 2), name, font=F("b", 28), fill=WHITE + (aa,), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0, int(aa * .6)))
        yy += h
    sensor(lay, (x0 + x1) / 2, y + 30, .75, q); d = ImageDraw.Draw(lay)
    if artery > 0:
        for i in range(4):
            u = (t * .7 + i / 4) % 1; xx = lerp(x0, x1, u)
            put(lay, glow(IRED, 30), xx, y + 70 + 70 + 30, artery * (.4 + .6 * math.sin(t * 6) ** 2))
        d = ImageDraw.Draw(lay)
    cxs = (x0 + x1) / 2
    for j, (col, depth, frac) in enumerate(((GREEN, 175, rays), (IRED, 330, deep), (PURPLE, 410, deep))):
        if frac <= 0: continue
        off = (j - 1) * 70; xa, ya = cxs - 60 + off, y + 60; xb, yb = cxs + off, y + 60 + depth * min(1, frac * 2)
        d.line((xa, ya, xb, yb), fill=col + (int(aa * .9),), width=7)
        if frac > .5:
            u = (frac - .5) * 2; d.line((xb, yb, lerp(xb, xb + 60, u), lerp(yb, ya, u)), fill=col + (int(aa * .6),), width=5)
    if not light:
        q3 = live(s, t, 3, 4)
        if q3 > 0: label(d, 500, 380, "Can light read the", F("k", 48), WHITE, int(a * q3)); label(d, 500, 450, "BRAIN through this?", F("k", 54), GOLD, int(a * q3))

def fx_brain(lay, d, s, t, a, p):
    q = live(s, t, 0, 2)
    if q > 0:
        aa = int(a * q); x0 = 820
        for j, (lab, v, col) in enumerate((("Body weight", 2, SOFT), ("Oxygen used", 20, GOLD))):
            qq = at(s, t, 0, .4 + j * 1.6, 1.2); y = 330 + j * 170
            d.text((x0, y), lab, font=F("b", 34), fill=SOFT + (int(aa * qq),), anchor="lm")
            bar(d, x0, y + 34, 700, 46, v / 25 * qq, col, int(aa * qq))
            d.text((x0 + 740, y + 57), f"~{v * qq:.0f}%", font=F("k", 54), fill=col + (int(aa * qq),), anchor="lm")
        head(d, 470, 470, 240, aa, brain=True)
    q2 = live(s, t, 2, 3)
    if q2 > 0:
        aa = int(a * q2)
        for i, (nm, sub) in enumerate((("MRI", "big · costly"), ("Transcranial Doppler", "ultrasound · clinic"))):
            x = W / 2 - 420 + i * 840; box(d, x - 360, 300, 720, 280, aa, TEAL)
            d.text((x, 400), nm, font=F("k", 56), fill=WHITE + (aa,), anchor="mm"); d.text((x, 480), sub, font=F("b", 34), fill=SOFT + (aa,), anchor="mm")
        label(d, W / 2, 660, "Hospital only · not portable", F("k", 44), AMBER, aa)
    q3 = live(s, t, 3)
    if q3 > 0:
        items = [("Exercise", True), ("Cold exposure", True), ("Meditation", True), ("Sitting for long", False)]
        label(d, W / 2, 250, "TEMPLE'S CLAIM", F("k", 44), GOLD, int(a * q3))
        for i, (txt, upw) in enumerate(items):
            qq = at(s, t, 3, .3 + i * .6); aa = int(a * qq); x = 300 + i * 340
            if aa <= 4: continue
            box(d, x, 330, 300, 280, aa, GREEN if upw else RED)
            arrow(d, x + 150, 520 if upw else 400, x + 150, 400 if upw else 520, 1, GREEN if upw else RED, aa, w=16, head=34)
            d.text((x + 150, 575), txt, font=F("k", 30), fill=WHITE + (aa,), anchor="mm")
        q4 = at(s, t, 4, .3)
        if q4 > 0: label(d, W / 2, 690, "All day · at home?", F("k", 54), GOLD, int(a * q4))

def fx_autoreg(lay, d, s, t, a, p):
    gx0, gx1, gy0, gy1 = 760, 1760, 250, 650
    q = live(s, t, 0, 3)
    if q > 0:
        aa = int(a * q)
        d.line((gx0, gy1, gx1, gy1), fill=SOFT + (aa,), width=3); d.line((gx0, gy0, gx0, gy1), fill=SOFT + (aa,), width=3)
        d.text(((gx0 + gx1) / 2, gy1 + 40), "blood pressure →", font=F("b", 30), fill=SOFT + (aa,), anchor="mm")
        d.text((gx0 - 20, gy0 - 30), "brain blood flow", font=F("b", 30), fill=SOFT + (aa,), anchor="lm")
        u = seg(t, ts(s, 1) + .2, ts(s, 1) + 3.5); pts = []
        for i in range(int(200 * u) + 1):
            x = i / 200
            y = .15 + .6 * (x / .25) if x < .25 else (.75 if x < .75 else .75 + .7 * (x - .75))
            pts.append((gx0 + (gx1 - gx0) * x, gy1 - (gy1 - gy0) * y * .8))
        if len(pts) > 1: d.line(pts, fill=GOLD + (aa,), width=7)
        if u > .6:
            d.rectangle((gx0 + (gx1 - gx0) * .25, gy0, gx0 + (gx1 - gx0) * .75, gy1), fill=(60, 200, 130, int(aa * .10)))
            label(d, (gx0 + gx1) / 2, gy0 + 40, "kept steady", F("k", 44), GREEN, aa)
        q2 = live(s, t, 2, 3)
        if q2 > 0:
            dip = seg(t, ts(s, 2) + 1, ts(s, 2) + 4); yv = .75 - .35 * math.sin(math.pi * dip)
            x = gx0 + (gx1 - gx0) * .5; y = gy1 - (gy1 - gy0) * yv * .8
            put(lay, glow(RED, 40), x, y, q2); d = ImageDraw.Draw(lay)
            pill(d, x, gy1 + 110, "Stand up fast → brief dip → back in seconds", F("k", 32), RED, int(a * q2), fg=WHITE)
        head(d, 430, 460, 200, aa, brain=True)
    q3 = live(s, t, 3, 4)
    if q3 > 0:
        aa = int(a * q3); d.line((gx0, gy1, gx1, gy1), fill=SOFT + (aa,), width=3); d.line((gx0, gy0, gx0, gy1), fill=SOFT + (aa,), width=3)
        u = seg(t, ts(s, 3) + .3, ts(s, 3) + 3); xe = gx0 + (gx1 - gx0) * u
        d.line((gx0, gy0 + 40, xe, gy0 + 40 + 200 * u), fill=AMBER + (aa,), width=7)
        d.text(((gx0 + gx1) / 2, gy1 + 40), "age →", font=F("b", 30), fill=SOFT + (aa,), anchor="mm")
        label(d, 440, 440, "tends to fall", F("k", 54), AMBER, aa); label(d, 440, 510, "with age", F("k", 54), AMBER, aa)
        label(d, (gx0 + gx1) / 2, gy1 + 100, "illustration · trend from studies, not exact values", F("s", 26), SOFT, aa)
    q4 = live(s, t, 4)
    if q4 > 0:
        for i, txt in enumerate(("Gravity?", "Vessel ageing?", "Both?")):
            qq = at(s, t, 4, .3 + i * .8); x = 420 + i * 540
            if qq > 0: box(d, x - 230, 330, 460, 200, int(a * qq), AMBER); label(d, x, 430, txt, F("k", 50), WHITE, int(a * qq))
        q5 = at(s, t, 5, .3)
        if q5 > 0: pill(d, W / 2, 650, "A QUESTION, NOT AN ANSWER", F("k", 46), GOLD, int(a * q5))

def fx_ppg(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3: return
    rays = at(s, t, 2, .2, 2.0); deep = at(s, t, 3, .4, 2.0); art = at(s, t, 4, .6, 1.0)
    layers_diagram(lay, d, s, t, a, True, rays, deep, art); d = ImageDraw.Draw(lay)
    q1 = live(s, t, 1, 2)
    if q1 > 0: label(d, 480, 400, "PPG", F("k", 130), GREEN, int(a * q1)); label(d, 480, 500, "photoplethysmography", F("b", 34), SOFT, int(a * q1))
    q2 = live(s, t, 2, 3)
    if q2 > 0: pill(d, 480, 420, "More blood → less light back", F("k", 36), GREEN, int(a * q2))
    q3 = live(s, t, 3, 4)
    if q3 > 0: pill(d, 480, 380, "Red & infrared", F("k", 40), IRED, int(a * q3), fg=WHITE); label(d, 480, 470, "reach deeper", F("k", 50), WHITE, int(a * q3))
    q4 = live(s, t, 4, 5)
    if q4 > 0: label(d, 480, 380, "Superficial temporal artery", F("k", 36), IRED, int(a * q4)); label(d, 480, 450, "feeds face & scalp", F("k", 46), WHITE, int(a * q4))
    q5 = live(s, t, 5)
    if q5 > 0:
        label(d, 480, 400, "BRAIN", F("k", 90), BRAIN, int(a * q5)); label(d, 480, 490, "or SCALP?", F("k", 80), IRED, int(a * q5))

def fx_corr(lay, d, s, t, a, p):
    q0 = live(s, t, 0, 3)
    if q0 > 0:
        aa = int(a * q0)
        pill(d, W / 2, 250, "COMPANY STUDY · 60 PEOPLE", F("k", 40), GOLD, aa)
        q1 = at(s, t, 1, .3)
        if q1 > 0:
            for i, (nm, sub) in enumerate((("Temple", "sensor on the temple"), ("TD-NIRS", "lab method · separates brain & scalp"))):
                x = W / 2 - 400 + i * 800; box(d, x - 340, 340, 680, 200, int(aa * q1), TEAL)
                d.text((x, 410), nm, font=F("k", 54), fill=WHITE + (int(aa * q1),), anchor="mm"); d.text((x, 480), sub, font=F("b", 28), fill=SOFT + (int(aa * q1),), anchor="mm")
            label(d, W / 2, 440, "vs", F("k", 44), GOLD, int(aa * q1))
        q2 = at(s, t, 2, .2)
        if q2 > 0:
            for i, txt in enumerate(("Head-down tilt", "Stand → squat", "Stand → lie down")):
                qq = at(s, t, 2, .2 + i * .7); pill(d, W / 2 - 520 + i * 520, 650, txt, F("k", 34), SOFT, int(aa * qq))
    q3 = live(s, t, 3)
    if q3 > 0:
        aa = int(a * q3); x0, x1 = 560, 1700; y0 = 260
        d.text((x0, y0 - 10), "Correlation  (1.0 = perfect match)", font=F("b", 30), fill=SOFT + (aa,), anchor="lm")
        for v in (0, .5, 1):
            x = lerp(x0, x1, v); d.line((x, y0 + 30, x, y0 + 430), fill=SOFT + (int(aa * .25),), width=2)
            d.text((x, y0 + 460), f"{v:.1f}", font=F("b", 26), fill=SOFT + (aa,), anchor="mm")
        rows = [(3, "With brain (all tests)", .84, .91, GOLD), (4, "Tilt · with brain", .91, .91, GREEN), (4, "Tilt · with scalp", .49, .49, IRED)]
        for j, (k, lab, lo, hi, col) in enumerate(rows):
            qq = at(s, t, k, .4 + (1.2 if j == 2 else 0), 1.2); ab = int(aa * min(1, qq * 3))
            if ab <= 4: continue
            y = y0 + 70 + j * 130
            d.text((x0 - 30, y + 20), lab, font=F("b", 30), fill=SOFT + (ab,), anchor="rm")
            bar(d, x0, y, x1 - x0, 44, hi * qq, col, ab)
            txt = f"{lo:.2f}–{hi:.2f}" if lo != hi else f"{hi:.2f}"
            d.text((x0 + (x1 - x0) * hi * qq + 20, y + 22), txt, font=F("k", 40), fill=col + (ab,), anchor="lm")
        q5 = live(s, t, 5, 6)
        if q5 > 0: pill(d, W / 2, 720, "Guided by Prof David Boas · Temple's adviser", F("k", 32), TEAL, int(a * q5))
        q6 = live(s, t, 6)
        if q6 > 0: pill(d, W / 2, 720, "Company study · a PROXY, not direct flow", F("k", 34), RED, int(a * q6), fg=WHITE)

def fx_spec(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0, 2)
        if q > 0:
            for i, txt in enumerate(("No screen", "No buttons", "No strap · 'Grips'")):
                qq = at(s, t, i // 2 if i < 2 else 1, .4 + (i % 2) * .8); pill(d, W - 380, 260 + i * 100, txt, F("k", 36), GOLD, int(a * q * qq))
        q2 = live(s, t, 2)
        if q2 > 0:
            cols = [GOLD, (235, 170, 150), (60, 64, 72), (70, 170, 120), (40, 80, 200), (150, 80, 220)]
            names = ["True Gold", "Rose Gold", "Dark Mirror", "Real Jade*", "Deep Blue*", "Purple Funk*"]
            for i, c in enumerate(cols):
                qq = at(s, t, 2, .2 + i * .4); x = W - 760 + (i % 3) * 240; y = 300 + (i // 3) * 210
                put(lay, pebble(70, 48, c), x, y, qq); dd = ImageDraw.Draw(lay)
                dd.text((x, y + 80), names[i], font=F("b", 26), fill=WHITE + (int(a * qq),), anchor="mm")
            ImageDraw.Draw(lay).text((W - 520, 660), "* limited edition", font=F("s", 24), fill=SOFT + (int(a * q2),), anchor="mm")
        return
    q3 = live(s, t, 3, 4)
    if q3 > 0:
        aa = int(a * q3)
        for i, (nm, sub, col) in enumerate((("BrainFlow", "relative index", TEAL), ("Entropy", "1 – 250 · strain", GOLD))):
            x = W / 2 - 420 + i * 840; box(d, x - 360, 260, 720, 330, aa, col)
            d.text((x, 340), nm, font=F("k", 58), fill=WHITE + (aa,), anchor="mm"); d.text((x, 410), sub, font=F("b", 32), fill=SOFT + (aa,), anchor="mm")
            if i == 1:
                u = seg(t, ts(s, 3) + 1, ts(s, 3) + 4); d.arc((x - 120, 440, x + 120, 680), 180, 180 + 180 * u * .6, fill=col + (aa,), width=22)
                d.text((x, 545), f"{int(1 + 149 * u)}", font=F("k", 50), fill=col + (aa,), anchor="mm")
            else:
                pts = [(x - 260 + i2 * 13, 520 - 40 * math.sin(i2 * .35 + t * 3)) for i2 in range(41)]; d.line(pts, fill=col + (aa,), width=6)
    q4 = live(s, t, 4, 5)
    if q4 > 0:
        aa = int(a * q4)
        for i, (txt, ok) in enumerate((("Running", True), ("Swimming", True), ("Shower", True), ("Scuba diving", False))):
            qq = at(s, t, 4, .2 + i * .5); y = 280 + i * 95; check(d, W / 2 - 300, y, ok, int(aa * qq))
            d.text((W / 2 - 250, y), txt, font=F("k", 44), fill=WHITE + (int(aa * qq),), anchor="lm")
        pill(d, W / 2, 700, "Charging pod: up to 25 days (app listing)", F("k", 32), TEAL, int(aa * at(s, t, 4, 2.4)))
    q5 = live(s, t, 5, 6)
    if q5 > 0:
        sensor(lay, W / 2, 330, 1.1, q5); d = ImageDraw.Draw(lay)
        label(d, W / 2, 500, "₹85,000", F("k", 130), GOLD, int(a * q5)); label(d, W / 2, 610, "≈ $1,000 · lifetime software · no subscription", F("b", 36), SOFT, int(a * q5))
    q6 = live(s, t, 6)
    if q6 > 0:
        aa = int(a * q6)
        for i, (when, what) in enumerate((("1 Nov 2026", "Pre-orders open"), ("Made by hand", "to order"), ("Early 2027", "Delivery"))):
            qq = at(s, t, 6, .2 + i * .7); x = W / 2 - 560 + i * 560
            box(d, x - 240, 330, 480, 220, int(aa * qq), GOLD)
            d.text((x, 400), when, font=F("k", 44), fill=GOLD + (int(aa * qq),), anchor="mm"); d.text((x, 470), what, font=F("b", 34), fill=WHITE + (int(aa * qq),), anchor="mm")
            if i < 2: arrow(d, x + 250, 440, x + 310, 440, qq, SOFT, int(aa * qq), w=6)

def fx_voice(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: pill(d, W - 400, 260, "NOV 2026 · AI COMPANION", F("k", 34), GOLD, int(a * q))
        q1 = live(s, t, 1)
        if q1 > 0:
            for i, txt in enumerate(("No screen", "No camera", "No microphone")):
                qq = at(s, t, 1, .3 + i * 1.0); check(d, W - 560, 370 + i * 100, False, int(a * q1 * qq))
                d.text((W - 510, 370 + i * 100), txt, font=F("k", 44), fill=WHITE + (int(a * q1 * qq),), anchor="lm")
        return
    cx, cy = 560, 520
    q2 = live(s, t, 2)
    if q2 <= 0: return
    tp = head(d, cx, cy, 300, int(a * q2))
    sensor(lay, tp[0], tp[1], .5, q2); d = ImageDraw.Draw(lay)
    mx, my = cx + .62 * 300, cy + .42 * 300
    for i in range(4):  # vibrations travel from the jaw to the sensor
        u = (t * .8 + i / 4) % 1; r = 20 + 150 * u
        d.arc((mx - r, my - r, mx + r, my + r), 200, 300, fill=GOLD + (int(a * q2 * (1 - u)),), width=5)
    q2b = live(s, t, 2, 3)
    if q2b > 0: pill(d, 1300, 420, "Skull vibrations → words", F("k", 40), GOLD, int(a * q2b))
    q3 = live(s, t, 3, 4)
    if q3 > 0:
        aa = int(a * q3)
        for i in range(2):
            x = 1150 + i * 380; y = 380; d.rounded_rectangle((x, y, x + 300, y + 120), 40, fill=(40, 60, 70, aa))
            d.text((x + 150, y + 60), "blah blah", font=F("b", 34), fill=SOFT + (aa,), anchor="mm")
            d.line((x - 10, y - 10, x + 310, y + 130), fill=RED + (aa,), width=8)
        pill(d, 1340, 600, "'ROOMDEAF' · only your voice", F("k", 38), GOLD, aa)
    q4 = live(s, t, 4, 5)
    if q4 > 0:
        aa = int(a * q4)
        for i, txt in enumerate(("Double tap → listens", "Birthdays · medicines", "Meals · workouts", "Messages without phone")):
            qq = at(s, t, 4, .2 + i * .9); pill(d, 1330, 300 + i * 105, txt, F("k", 36), TEAL, int(aa * qq))
    q5 = live(s, t, 5, 6)
    if q5 > 0:
        aa = int(a * q5)
        d.text((1330, 270), "NOW", font=F("k", 34), fill=GREEN + (aa,), anchor="mm")
        for i, txt in enumerate(("Heart rate", "HRV", "Sleep", "VO2 max")): pill(d, 1080 + (i % 2) * 500, 340 + (i // 2) * 90, txt, F("k", 34), GREEN, aa)
        d.text((1330, 540), "IN DEVELOPMENT", font=F("k", 34), fill=AMBER + (aa,), anchor="mm")
        for i, txt in enumerate(("Chewing", "Snoring", "Jaw clenching", "Body temp")):
            qq = at(s, t, 5, 1.2 + i * .4); pill(d, 1080 + (i % 2) * 500, 610 + (i // 2) * 90, txt, F("k", 30), AMBER, int(aa * qq))
    q6 = live(s, t, 6)
    if q6 > 0:
        aa = int(a * q6); x, y = 1330, 380
        d.rounded_rectangle((x - 80, y - 20, x + 80, y + 120), 20, fill=GOLD + (aa,)); d.arc((x - 55, y - 110, x + 55, y + 10), 180, 360, fill=GOLD + (aa,), width=20)
        label(d, x, y + 200, "End-to-end encrypted (claim)", F("k", 38), WHITE, aa)
        pill(d, x, y + 290, "Not independently verified", F("k", 34), RED, aa, fg=WHITE)

def fx_funding(lay, d, s, t, a, p):
    q0 = live(s, t, 0, 2)
    if q0 > 0:
        u = seg(t, ts(s, 0) + .3, ts(s, 0) + 3)
        label(d, W / 2, 380, f"${54 * ease(u):.0f} MILLION", F("k", 130), GOLD, int(a * q0))
        label(d, W / 2, 500, "Feb 2026 · ≈ ₹450 crore", F("k", 46), WHITE, int(a * q0))
        q1 = at(s, t, 1, .2)
        if q1 > 0: pill(d, W / 2, 640, "Valuation ≈ $190M · round led by Goyal", F("k", 38), TEAL, int(a * q0 * q1))
    q2 = live(s, t, 2, 3)
    if q2 > 0:
        label(d, W / 2, 260, "FUNDS", F("k", 44), GOLD, int(a * q2))
        for i, txt in enumerate(("Steadview Capital", "Peak XV", "InfoEdge Ventures", "Dharana Capital")):
            qq = at(s, t, 2, .2 + i * .5); box(d, 200 + (i % 2) * 800, 330 + (i // 2) * 170, 720, 130, int(a * q2 * qq))
            label(d, 560 + (i % 2) * 800, 395 + (i // 2) * 170, txt, F("k", 46), WHITE, int(a * q2 * qq))
    q3 = live(s, t, 3, 4)
    if q3 > 0:
        label(d, W / 2, 260, "FOUNDERS WHO INVESTED", F("k", 44), GOLD, int(a * q3))
        for i, (nm, co) in enumerate((("Vijay Shekhar Sharma", "Paytm"), ("Kunal Shah", "CRED"), ("Nithin Kamath", "Zerodha"), ("Nikhil Kamath", "Zerodha"))):
            qq = at(s, t, 3, .2 + i * .6); x = 200 + (i % 2) * 800; y = 330 + (i // 2) * 170; aa = int(a * q3 * qq)
            box(d, x, y, 720, 130, aa, TEAL); d.text((x + 40, y + 48), nm, font=F("k", 40), fill=WHITE + (aa,), anchor="lm")
            d.text((x + 40, y + 96), co, font=F("b", 28), fill=SOFT + (aa,), anchor="lm")
    q4 = live(s, t, 4, 5)
    if q4 > 0:
        label(d, W / 2, 380, "30+ employees", F("k", 110), TEAL, int(a * q4)); label(d, W / 2, 490, "invested at the same valuation", F("k", 44), WHITE, int(a * q4))
        pill(d, W / 2, 620, "Hiring: brain-computer interface · neuroscience", F("k", 34), GOLD, int(a * q4))
    q5 = live(s, t, 5)
    if q5 > 0:
        label(d, W / 2, 420, "A BIG BET", F("k", 120), GOLD, int(a * q5)); pill(d, W / 2, 560, "Not investment advice", F("k", 38), RED, int(a * q5), fg=WHITE)

def fx_compare(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0:
            for i, txt in enumerate(("Whoop", "Oura", "Garmin", "Apple Watch")):
                qq = at(s, t, 0, .3 + i * .5); pill(d, W - 360, 280 + i * 95, txt, F("k", 38), SOFT, int(a * q * qq))
        return
    q1 = live(s, t, 1, 3)
    if q1 > 0:
        aa = int(a * q1)
        for i, (where, who, col) in enumerate((("WRIST", "Whoop · Garmin · Apple Watch", SOFT), ("FINGER", "Oura", SOFT), ("TEMPLE", "closest to the brain", GOLD))):
            qq = at(s, t, 1, .2 + i * .8); x = 340 + i * 620; ab = int(aa * qq)
            box(d, x - 270, 280, 540, 330, ab, col)
            d.text((x, 370), where, font=F("k", 64), fill=col + (ab,), anchor="mm"); d.text((x, 450), who, font=F("b", 28), fill=WHITE + (ab,), anchor="mm")
            if i == 2: sensor(lay, x, 540, .5, qq); d = ImageDraw.Draw(lay)
        q2 = at(s, t, 2, .3)
        if q2 > 0: pill(d, W / 2, 700, "₹85,000 · far above typical wearables", F("k", 36), AMBER, int(a * q2))
    q3 = live(s, t, 3, 4)
    if q3 > 0:
        aa = int(a * q3); label(d, W / 2, 250, "A LESSON · HUMANE AI PIN", F("k", 48), GOLD, aa)
        for i, (yr, txt, col) in enumerate((("2024", "Launched · screenless AI", TEAL), ("2024", "Poor reviews", AMBER), ("2025", "Bought by HP · discontinued", RED))):
            qq = at(s, t, 3, .4 + i * 1.3); x = 360 + i * 600; ab = int(aa * qq)
            box(d, x - 270, 330, 540, 220, ab, col); d.text((x, 395), yr, font=F("k", 50), fill=col + (ab,), anchor="mm")
            d.text((x, 470), txt, font=F("b", 32), fill=WHITE + (ab,), anchor="mm")
    q4 = live(s, t, 4)
    if q4 > 0:
        label(d, W / 2, 400, "OpenAI device", F("k", 100), WHITE, int(a * q4)); pill(d, W / 2, 530, "reported for 2027 · screenless AI companion", F("k", 38), TEAL, int(a * q4))

def fx_claims(lay, d, s, t, a, p):
    cards = [(1, "Dr Cyriac Philips · Dr Sanjeev Bagai", "No peer-reviewed proof", RED), (1, "", "No clear medical clearance", RED),
             (2, "Dr Jason Philip", "Signal may be mostly scalp", RED), (3, "Company", "Wellness device · more research coming", GREEN)]
    q0 = live(s, t, 0, 1)
    if q0 > 0: label(d, W / 2, 400, "ROUND TWO", F("k", 130), RED, int(a * q0)); label(d, W / 2, 520, "pre-orders → criticism returns", F("k", 44), WHITE, int(a * q0))
    if t >= ts(s, 1):
        for j, (k, who, what, col) in enumerate(cards):
            q = at(s, t, k, .2 + (.9 if j == 1 else 0)) * (1 - at(s, t, 4, 0, .5)); aa = int(a * q)
            if aa <= 4: continue
            x = 160 + (j % 2) * 820; y = 250 + (j // 2) * 240
            box(d, x, y, 780, 200, aa, col)
            if who: d.text((x + 40, y + 55), who, font=F("b", 28), fill=SOFT + (aa,), anchor="lm")
            d.text((x + 40, y + 130), what, font=F("k", 40), fill=WHITE + (aa,), anchor="lm")
    q4 = live(s, t, 4)
    if q4 > 0:
        label(d, W / 2 - 330, 420, "WELLNESS", F("k", 90), GREEN, int(a * q4)); label(d, W / 2, 420, "≠", F("k", 110), WHITE, int(a * q4))
        label(d, W / 2 + 330, 420, "MEDICAL", F("k", 90), RED, int(a * q4))
        pill(d, W / 2, 580, "Don't use a wellness gadget to diagnose or treat", F("k", 36), GOLD, int(a * q4))

def fx_law(lay, d, s, t, a, p):
    q = live(s, t, 0)
    if q <= 0: return
    q0 = live(s, t, 0, 1)
    if q0 > 0: label(d, W / 2, 420, "WHY 'WELLNESS'?", F("k", 110), GOLD, int(a * q0)); label(d, W / 2, 530, "the law behind the word", F("k", 44), WHITE, int(a * q0))
    cols = [(1, "MEDICAL DEVICE", RED, ["Claims to diagnose / treat", "India: CDSCO · US: FDA", "Clinical evidence + approval", "Can take years"]),
            (3, "WELLNESS DEVICE", GREEN, ["Sleep · fitness · general health", "Lighter rules", "Most fitness bands", "Temple says it's here"])]
    for i, (k, title, col, items) in enumerate(cols):
        q1 = at(s, t, k, .1); aa = int(a * q1)
        if aa <= 4: continue
        x = 150 + i * 840; box(d, x, 230, 780, 480, aa, col)
        d.text((x + 390, 290), title, font=F("k", 48), fill=col + (aa,), anchor="mm")
        for j, it in enumerate(items):
            kk = k + (1 if (i == 0 and j >= 2) else 0) if i == 0 else (k if j < 3 else 4)
            qq = at(s, t, kk, .3 + (j % 2) * .6); d.text((x + 50, 380 + j * 80), "• " + it, font=F("b", 36), fill=WHITE + (int(aa * qq),), anchor="lm")
    q5 = at(s, t, 4, 2.0)
    if q5 > 0: pill(d, W / 2, 200, "Doctors' worry: numbers read as medical advice", F("k", 34), AMBER, int(a * q5))

def fx_checklist(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: label(d, W - 420, 350, "BUY", F("k", 110), GREEN, int(a * q)); label(d, W - 420, 450, "or WAIT?", F("k", 80), AMBER, int(a * q))
        return
    qs = ["Independent, peer-reviewed studies?", "Will I act on the numbers?", "Where does my data go?",
          "₹85,000 vs a check-up, shoes, a gym?", "Version 1 · can I wait?"]
    x0, y0 = 620, 240
    for i, txt in enumerate(qs):
        q = at(s, t, i + 1, .1); aa = int(a * q)
        if aa <= 4: continue
        y = y0 + i * 100; hi = t < t_end(s, i + 1)
        d.rounded_rectangle((x0, y - 40, x0 + 1180, y + 40), 22, fill=((30, 50, 60) if hi else (10, 18, 26)) + (int(aa * .92),),
                            outline=(GOLD if hi else SOFT) + (int(aa * .7),), width=3)
        d.ellipse((x0 + 20, y - 26, x0 + 72, y + 26), fill=GOLD + (aa,)); d.text((x0 + 46, y), str(i + 1), font=F("k", 32), fill=INKD + (aa,), anchor="mm")
        d.text((x0 + 100, y), txt, font=F("k", 38), fill=WHITE + (aa,), anchor="lm")
    q6 = live(s, t, 6)
    if q6 > 0:
        aa = int(a * q6); box(d, 120, 260, 440, 400, aa, RED)
        d.text((340, 360), "Health", font=F("k", 52), fill=WHITE + (aa,), anchor="mm"); d.text((340, 430), "problem?", font=F("k", 52), fill=WHITE + (aa,), anchor="mm")
        d.text((340, 540), "See a doctor", font=F("k", 44), fill=GOLD + (aa,), anchor="mm"); d.text((340, 595), "first", font=F("k", 44), fill=GOLD + (aa,), anchor="mm")

def fx_recap(lay, d, s, t, a, p):
    x0, y0 = 70, 220; panel(d, (x0, y0, x0 + 1060, y0 + 520), p)
    tags = [(k, tg) for k, (m, e, mv, tg) in enumerate(SC[s]["s"]) if tg]
    for j, (k, tg) in enumerate(tags):
        q = ease(seg(t, ts(s, k) + .2, ts(s, k) + .7))
        if q <= .02: continue
        y = y0 + 70 + j * 92; aa = int(a * q)
        d.ellipse((x0 + 40, y - 30, x0 + 100, y + 30), fill=GOLD + (aa,))
        d.text((x0 + 70, y), str(j + 1), font=F("k", 34), fill=INKD + (aa,), anchor="mm")
        d.text((x0 + 130, y), tg, font=F("k", 38), fill=WHITE + (aa,), anchor="lm")

def bell(d, x, y, s, a, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * c - py * sn, y + px * sn + py * c)
    body = [R(-38 * s, 30 * s), R(-30 * s, -10 * s), R(-22 * s, -36 * s), R(0, -46 * s), R(22 * s, -36 * s), R(30 * s, -10 * s), R(38 * s, 30 * s)]
    d.polygon(body, fill=WHITE + (a,)); d.rounded_rectangle((x - 46 * s, y + 26 * s, x + 46 * s, y + 38 * s), 6, fill=WHITE + (a,))
    d.ellipse((x - 10 * s + 18 * sn, y + 38 * s, x + 10 * s + 18 * sn, y + 58 * s), fill=WHITE + (a,))
def fx_outro(lay, d, s, t, a, p):
    """left half: like/share, subscribe + bell, Instagram @calcsouq; right half kept calm for YouTube end-screen tiles"""
    cx = 560
    q0 = live(s, t, 0)
    if q0 > 0:
        for i, txt in enumerate(("LIKE", "SHARE")):
            qq = at(s, t, 0, .2 + i * 1.2); pill(d, cx - 160 + i * 320, 250, txt, F("k", 44), GOLD, int(a * q0 * qq))
    q1 = at(s, t, 1, .1)
    if q1 > 0:
        b = back(seg(t, ts(s, 1) + .1, ts(s, 1) + .7)); pulse = 1 + .04 * math.sin(t * 5)
        bw, bh = 560 * b * pulse, 130 * b * pulse; y = 430
        d.rounded_rectangle((cx - bw / 2, y - bh / 2, cx + bw / 2, y + bh / 2), int(34 * b), fill=YTRED + (a,))
        if b > .8: d.text((cx - 50, y), "SUBSCRIBE", font=F("k", 60), fill=WHITE + (a,), anchor="mm")
        if b > .8:
            ring = seg(t, ts(s, 1) + 2, ts(s, 1) + 4); ang = .5 * math.sin(t * 14) * (1 - ring) if ring < 1 else .1 * math.sin(t * 3)
            bell(d, cx + 205, y, .9, a, ang)
        label(d, cx, y + 110, "സബ്സ്ക്രൈബ് ചെയ്യൂ · ബെൽ അമർത്തൂ", MF(44), WHITE, int(a * min(1, q1 * 2)))
    q2 = at(s, t, 2, .1)
    if q2 > 0:
        aa = int(a * q2); y = 690
        d.rounded_rectangle((cx - 330, y - 70, cx + 330, y + 70), 36, fill=(25, 25, 32, int(aa * .95)), outline=(225, 70, 140, aa), width=4)
        d.text((cx, y - 22), "Instagram", font=F("b", 34), fill=(240, 120, 170, aa), anchor="mm")
        d.text((cx, y + 26), "@calcsouq", font=F("k", 52), fill=WHITE + (aa,), anchor="mm")
    q3 = at(s, t, 3, .4)
    if q3 > 0:
        d.text((cx, 850), "calcsouq.com", font=F("k", 40), fill=GOLD + (int(a * q3),), anchor="mm")
        x0, y0 = 1180, 300
        d.rounded_rectangle((x0, y0, x0 + 620, y0 + 350), 24, outline=SOFT + (int(a * q3 * .35),), width=3)
        d.text((x0 + 310, y0 + 175), "next video →", font=F("b", 36), fill=SOFT + (int(a * q3 * .6),), anchor="mm")

FX = {"hook": fx_hook, "bio": fx_bio, "gravity": fx_gravity, "timeline": fx_timeline, "name": fx_name, "quotes": fx_quotes,
      "brain": fx_brain, "autoreg": fx_autoreg, "ppg": fx_ppg, "corr": fx_corr, "spec": fx_spec, "voice": fx_voice,
      "funding": fx_funding, "compare": fx_compare, "claims": fx_claims, "law": fx_law, "checklist": fx_checklist,
      "recap": fx_recap, "outro": fx_outro}

# ---- chapter header, cards, subtitles --------------------------------------------------------------
def chapter(im, s, t):
    if SC[s]["fx"] == "outro": return
    i = ORDER.index(s) + 1; ml, en = SC[s]["head"]
    p = min(ease(seg(t, .15, .9)), 1 - ease(seg(t, 6.5, 7.2)))
    if p <= .02: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * p); x = 70 - 40 * (1 - p)
    d.text((x, 70), f"CHAPTER {i:02d}", font=F("b", 24), fill=GOLD + (a,), anchor="lm")
    d.text((x, 122), ml, font=MF(58), fill=WHITE + (a,), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0, int(a * .6)))
    d.text((x, 176), en.upper(), font=F("s", 22), fill=SOFT + (a,), anchor="lm")
    ln = max(d.textlength(ml, font=MF(58)), 260) * ease(seg(t, .4, 1.4))
    d.rectangle((x, 200, x + ln, 204), fill=GOLD + (a,))
    im.paste(lay, (0, 0), lay)

REDW = ("No ", "not ", "Not ", "zero", "Don't", "fancy", "proxy", "scalp", "Critics", "Doctors", "Lesson", "≠", "worry", "pending", "Cause?")
def card(im, s, t):
    if SC[s].get("fx") in ("recap", "outro"): return
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"]):
        if not tg: continue
        t0 = ts(s, k) + .25; t1 = t_end(s, k) + .3
        p = min(back(seg(t, t0, t0 + .5)), 1 - ease(seg(t, t1, t1 + .35)))
        if p <= .02: continue
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * min(p, 1))
        f = MF(50) if any('\u0d00' <= c <= '\u0d7f' for c in tg) else F("k", 44); tw = d.textlength(tg, font=f)
        acc = RED if any(x in tg for x in REDW) else GOLD
        x0 = 70 - 120 * (1 - min(p, 1)); y0 = 760
        d.rounded_rectangle((x0, y0, x0 + tw + 80, y0 + 88), 22, fill=(6, 12, 18, int(225 * min(p, 1))))
        d.rounded_rectangle((x0, y0, x0 + 12, y0 + 88), 6, fill=acc + (a,))
        d.text((x0 + 44, y0 + 44), tg, font=f, fill=WHITE + (a,), anchor="lm")
        im.paste(lay, (0, 0), lay)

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

def background(s, t):
    i = ORDER.index(s); dur = L(s); bg = SC[s]["bg"]; mvA, mvB = MOVES[i % 4], MOVES[(i + 2) % 4]
    if bg == ["proc"]: return backdrop(t)
    if len(bg) == 1: return grade(cam(bg[0], seg(t, 0, dur), mvA))
    mid = ts(s, SWITCH[s]) if s in SWITCH else dur * .5
    A = grade(cam(bg[0], seg(t, 0, mid + .9), mvA)); pq = seg(t, mid - .7, mid + .3)
    if pq <= 0: return A
    B = backdrop(t) if bg[1] == "proc" else grade(cam(bg[1], seg(t, mid - .7, dur), mvB))
    return Image.blend(A, B, ease(pq)) if pq < 1 else B

def frame(s, t):
    i = ORDER.index(s); dur = L(s)
    im = background(s, t)
    if i == 0 and t < .8: im = Image.blend(Image.new("RGB", (W, H)), im, ease(t / .8))
    if t > dur - .35 and i < len(ORDER) - 1: im = Image.blend(im, Image.new("RGB", (W, H)), ease(seg(t, dur - .35, dur)) * .7)
    if i > 0 and t < .35: im = Image.blend(Image.new("RGB", (W, H)), im, .3 + .7 * ease(t / .35))
    im = im.convert("RGB")
    if not CLEAN: chapter(im, s, t)
    fx = SC[s].get("fx")
    if fx in FX:
        endfade = 1 if fx == "outro" else 1 - ease(seg(t, L(s) - .5, L(s)))
        p = ease(seg(t, .6, 1.3)) * endfade
        if p > .02:
            lay = layer(); d = ImageDraw.Draw(lay); FX[fx](lay, d, s, t, int(255 * p), p); im.paste(lay, (0, 0), lay)
    if CLEAN: return im
    card(im, s, t); subtitle(im, s, t)
    d = ImageDraw.Draw(im); d.text((W - 60, 1062), "CalcSouq", font=F("b", 22), fill=(220, 220, 225), anchor="rm")
    return im

def render(s, out_dir="/tmp/yttp"):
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

def write_srt(path, lang):
    def stamp(x): h, r = divmod(x, 3600); m, sec = divmod(r, 60); return f"{int(h):02}:{int(m):02}:{int(sec):02},{int(round((sec % 1) * 1000)) % 1000:03}"
    st, _ = timeline(); n, out = 1, []
    for s in ORDER:
        rows = SC[s]["s"]
        for k, (m, e, mv, tg) in enumerate(rows):
            t0 = ts(s, k); t1 = ts(s, k + 1) if k + 1 < len(rows) else AUDIO[s] + .3
            out.append(f"{n}\n{stamp(st[s] + t0)} --> {stamp(st[s] + t1)}\n{e if lang == 'en' else m}\n"); n += 1
    open(path, "w").write("\n".join(out)); print(path, n - 1)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--frame": frame(a[1], float(a[2])).save(a[3])
    elif a and a[0] in ("--srt-en", "--srt-ml"): write_srt(a[1], a[0][-2:])
    elif a and a[0] == "--timeline": print(json.dumps(timeline(), indent=1))
    else:
        for s in a: render(s)
