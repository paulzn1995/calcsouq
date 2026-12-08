"""CalcSouq Malayalam video: "WHOOP vs Temple" (1920x1080, ~5 min). Built on the Temple renderer's look.
Look: hyper-real stills (teal/gold grade, slow camera) plus code-drawn explainers on a dark lab backdrop: a gold pebble sensor,
head cross-sections with light paths, a timeline, correlation bars, spec cards, funding count-ups, a checklist and a
subscribe / Instagram end card. No real people are drawn. Burnt-in English subtitles, chapter headers, lower-third cards.
Usage: python3 yt_long_whoop_temple_ml.py S01 S02 ... | --frame S08 20 out.png | --srt-en out.srt | --srt-ml out.srt | --timeline
"""
import sys, os, json, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp, mix
from yt_long_rates import wrap
from PIL import Image, ImageDraw, ImageFont
import numpy as np
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/long/2026-12-08-whoop-vs-temple-malayalam")
IMG = os.path.join(HERE, "reel_assets/2026-12-08-whoop-vs-temple")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
ORDER = list(SC.keys())
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
PAD = 1.1
END_HOLD = 20.0   # end card hold after the last line (YouTube end-screen elements, max 20 s)
CLEAN = os.environ.get("HG_CLEAN") == "1"
GOLD = (245, 195, 60); WHITE = (255, 255, 255); RED = (232, 72, 64); AMBER = (245, 160, 40); GREEN = (60, 200, 130)
TEAL = (40, 190, 200); INKD = (8, 14, 20); SOFT = (205, 215, 220); SKIN = (214, 160, 128); BONE = (226, 214, 190); BRAIN = (232, 150, 170)
IRED = (255, 70, 70); BLUE = (90, 150, 255); PURPLE = (170, 110, 255); YTRED = (230, 33, 23)
SWITCH = {"W01": 1, "W02": 1, "W05": 1, "W06": 1, "W07": 1}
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
# =============================== WHOOP vs Temple graphics =============================================
STRAP = (28, 30, 34); POD = (52, 56, 62)
def band(lay, cx, cy, s=1.0, a=1.0):
    """generic screenless knit band seen from above: strap + sensor pod (no logo)"""
    d = ImageDraw.Draw(lay); A = int(255 * a)
    if A <= 4: return
    put(lay, glow(TEAL, 140 * s), cx, cy, a * .35); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((cx - 210 * s, cy - 34 * s, cx + 210 * s, cy + 34 * s), int(34 * s), fill=STRAP + (A,), outline=(70, 74, 80, A), width=2)
    for i in range(-9, 10):
        x = cx + i * 21 * s; d.line((x, cy - 28 * s, x + 8 * s, cy + 28 * s), fill=(44, 47, 52, A), width=max(1, int(3 * s)))
    d.rounded_rectangle((cx - 62 * s, cy - 46 * s, cx + 62 * s, cy + 46 * s), int(22 * s), fill=POD + (A,), outline=(110, 116, 124, A), width=3)
    d.rounded_rectangle((cx - 40 * s, cy - 26 * s, cx + 40 * s, cy + 26 * s), int(14 * s), fill=(36, 40, 46, A))

def ring(d, cx, cy, r, frac, col, a, w=18):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, int(a * .12)), width=w)
    if frac > 0: d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=col + (a,), width=w)

def side(d, x, y, title, col, a, sub=None):
    label(d, x, y, title, F("k", 64), col, a)
    if sub: label(d, x, y + 62, sub, F("b", 34), WHITE, a)

def w_hook(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: pill(d, W / 2, 250, "NO SCREEN · 24/7 TRACKING", F("k", 40), GOLD, int(a * q))
        return
    q1 = at(s, t, 1, .1); q2 = at(s, t, 2, .1)
    if q1 > 0:
        band(lay, 470, 380, 1.0, q1); d = ImageDraw.Draw(lay)
        side(d, 470, 520, "WHOOP", TEAL, int(a * q1), "wrist · from ₹21,990")
    if q2 > 0:
        sensor(lay, 1450, 380, 1.1, q2 * (.75 + .25 * math.sin(t * 1.6) ** 2)); d = ImageDraw.Draw(lay)
        side(d, 1450, 520, "TEMPLE", GOLD, int(a * q2), "head · ₹85,000")
    qv = at(s, t, 2, .6)
    if qv > 0: label(d, W / 2, 410, "VS", F("k", 140), WHITE, int(a * qv))
    q3 = at(s, t, 3, .1)
    for i, txt in enumerate(("Which is better?", "More evidence?", "3-year cost?")):
        qq = at(s, t, 3, .2 + i * 1.0)
        if qq > 0: pill(d, 520 + i * 440, 680, txt, F("k", 36), SOFT, int(a * q3 * qq))

def w_whoop(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0:
            pill(d, W - 380, 260, "WHOOP · BOSTON, USA", F("k", 36), TEAL, int(a * q), fg=WHITE)
            pill(d, W - 380, 345, "worn by many athletes", F("b", 32), SOFT, int(a * q))
        return
    q1 = at(s, t, 1, .1)
    if q1 > 0:
        aa = int(a * q1); box(d, 120, 250, 840, 320, aa, TEAL)
        d.text((170, 310), "WHOOP 5.0", font=F("k", 60), fill=WHITE + (aa,), anchor="lm")
        d.text((170, 370), "launched May 2025 · no screen", font=F("b", 32), fill=SOFT + (aa,), anchor="lm")
        fill = ease(seg(t, ts(s, 1) + .8, ts(s, 1) + 3.0))
        d.rounded_rectangle((170, 430, 730, 500), 16, outline=WHITE + (aa,), width=4); d.rectangle((732, 452, 748, 478), fill=WHITE + (aa,))
        if fill > 0: d.rounded_rectangle((180, 440, 180 + 540 * fill, 490), 10, fill=GREEN + (aa,))
        d.text((775, 465), "14+ days", font=F("k", 40), fill=GREEN + (aa,), anchor="lm") if fill > .95 else None
    q2 = at(s, t, 2, .1)
    for i, (nm, frac, col) in enumerate((("SLEEP", .86, BLUE), ("STRAIN", .55, AMBER), ("RECOVERY", .72, GREEN))):
        qq = at(s, t, 2, .3 + i * 1.2)
        if q2 * qq <= 0: continue
        cx = 1110 + i * 270; aa = int(a * q2 * qq)
        ring(d, cx, 400, 95, frac * ease(seg(t, ts(s, 2) + .3 + i * 1.2, ts(s, 2) + 1.8 + i * 1.2)), col, aa)
        d.text((cx, 400), nm, font=F("k", 28), fill=WHITE + (aa,), anchor="mm")
    q3 = at(s, t, 3, .1)
    if q3 > 0: pill(d, 500, 670, "India · Sept 2026 · on sale now", F("k", 36), GREEN, int(a * q3))
    q4 = at(s, t, 4, .1)
    if q4 > 0: pill(d, 1380, 670, "Temple · pre-order · ships early 2027", F("k", 36), AMBER, int(a * q4))

def w_where(lay, d, s, t, a, p):
    q0 = at(s, t, 0, .1)
    if q0 <= 0: return
    aa = int(a * q0); pulse = .5 + .5 * math.sin(t * 3)
    # left: forearm cross-section with band, light into skin
    lx, ly = 520, 360
    d.rounded_rectangle((lx - 330, ly - 40, lx + 330, ly + 90), 60, fill=SKIN + (int(aa * .9),))
    d.rounded_rectangle((lx - 300, ly + 10, lx + 300, ly + 60), 25, fill=(170, 40, 50, int(aa * .7)))
    d = ImageDraw.Draw(lay); band(lay, lx, ly - 70, .8, q0); d = ImageDraw.Draw(lay)
    for k in (-1, 1):
        arrow(d, lx + k * 20, ly - 30, lx + k * 70, ly + 30, 1, GREEN, int(aa * (.5 + .5 * pulse)), w=6, head=16)
        arrow(d, lx + k * 90, ly + 30, lx + k * 140, ly - 30, 1, IRED, int(aa * (.5 + .5 * (1 - pulse))), w=6, head=16)
    label(d, lx, ly + 150, "WRIST", F("k", 50), TEAL, aa)
    # right: head with sensor at the temple
    hx, hy = 1400, 335
    tp = head(d, hx, hy, 210, aa, brain=True)
    sensor(lay, tp[0] + 12, tp[1], .45, q0); d = ImageDraw.Draw(lay)
    for k in range(3):
        rr = 40 + ((t * 60 + k * 45) % 135); d.arc((tp[0] - rr, tp[1] - rr, tp[0] + rr, tp[1] + rr), 150, 230, fill=GOLD + (int(aa * (1 - rr / 175)),), width=5)
    label(d, hx + 330, hy - 160, "TEMPLE", F("k", 50), GOLD, aa)
    pill(d, W / 2, 245, "same idea · light in, light back", F("k", 34), SOFT, int(a * live(s, t, 0, 1)))
    q1 = at(s, t, 1, .1)
    if q1 > 0: label(d, lx, 600, "Heart rate · HRV · Sleep · Skin temp", F("b", 34), WHITE, int(a * q1))
    q2 = at(s, t, 2, .1)
    if q2 > 0:
        label(d, 1400, 598, "BrainFlow", F("k", 56), GOLD, int(a * q2))
        label(d, 1400, 655, "+ HR · HRV · Sleep · VO2 max", F("b", 32), WHITE, int(a * at(s, t, 2, 2.5)))
    q3 = at(s, t, 3, .1)
    if q3 > 0: pill(d, 1400, 716, "Voice AI · no mic · 'roomdeaf'", F("k", 32), GOLD, int(a * q3))
    q4 = at(s, t, 4, .1)
    if q4 > 0: pill(d, lx, 700, "Top plan (Life): ECG · no India price", F("k", 32), AMBER, int(a * q4))

def w_cost(lay, d, s, t, a, p):
    q0 = live(s, t, 0, 1)
    if q0 > 0: label(d, W / 2, 420, "HOW YOU PAY", F("k", 130), GOLD, int(a * q0))
    qa = (1 - at(s, t, 3, 0, .5))
    q1 = at(s, t, 1, .1) * qa
    if q1 > 0:
        aa = int(a * q1); box(d, 130, 250, 780, 400, aa, TEAL)
        d.text((520, 310), "WHOOP · subscription", font=F("k", 44), fill=TEAL + (aa,), anchor="mm")
        for j, (pl, pr) in enumerate((("One", "₹21,990 / year"), ("Peak", "₹28,990 / year"))):
            qq = at(s, t, 1, 2.5 + j * 2.5); ab = int(aa * qq)
            d.text((190, 420 + j * 100), pl, font=F("b", 40), fill=SOFT + (ab,), anchor="lm")
            d.text((860, 420 + j * 100), pr, font=F("k", 50), fill=WHITE + (ab,), anchor="rm")
        d.text((520, 610), "band included · renews every year", font=F("b", 28), fill=SOFT + (aa,), anchor="mm")
    q2 = at(s, t, 2, .1) * qa
    if q2 > 0:
        aa = int(a * q2); box(d, 1010, 250, 780, 400, aa, GOLD)
        d.text((1400, 310), "TEMPLE · one-time", font=F("k", 44), fill=GOLD + (aa,), anchor="mm")
        d.text((1400, 450), "₹85,000", font=F("k", 110), fill=WHITE + (aa,), anchor="mm")
        d.text((1400, 560), "lifetime software · no subscription", font=F("b", 30), fill=SOFT + (aa,), anchor="mm")
    q3 = at(s, t, 3, .1)
    if q3 > 0:
        aa = int(a * q3); x0, x1 = 560, 1700; mx = 90000
        label(d, W / 2, 245, "3 YEARS · if prices stay the same", F("k", 40), GOLD, aa)
        rows = [("WHOOP One", [21990] * 3, TEAL, "≈ ₹66,000"), ("WHOOP Peak", [28990] * 3, BLUE, "≈ ₹87,000"), ("Temple", [85000], GOLD, "₹85,000")]
        for j, (nm, parts, col, tot) in enumerate(rows):
            y = 330 + j * 120; qq = at(s, t, 3, .4 + j * 1.6); ab = int(aa * qq)
            if ab <= 4: continue
            d.text((x0 - 30, y + 30), nm, font=F("k", 40), fill=WHITE + (ab,), anchor="rm")
            d.rounded_rectangle((x0, y, x1, y + 60), 30, fill=(255, 255, 255, int(ab * .08)))
            acc = 0
            for k, v in enumerate(parts):
                g = ease(seg(t, ts(s, 3) + .5 + j * 1.6 + k * .5, ts(s, 3) + 1.0 + j * 1.6 + k * .5))
                if g <= 0: break
                w0 = (x1 - x0) * acc / mx; w1 = (x1 - x0) * (acc + v * g) / mx
                d.rounded_rectangle((x0 + w0 + 2, y + 4, x0 + w1 - 2, y + 56), 26, fill=col + (ab,))
                if len(parts) > 1 and g > .9: d.text((x0 + (w0 + w1) / 2, y + 30), f"Y{k+1}", font=F("k", 26), fill=INKD + (ab,), anchor="mm")
                acc += v
            if at(s, t, 3, 2.0 + j * 1.6) > .5: d.text((x0 + (x1 - x0) * sum(parts) / mx + 20 if sum(parts) < 80000 else x1 - 20, y - 22), tot, font=F("k", 34), fill=col + (ab,), anchor="lm" if sum(parts) < 80000 else "rm")
    q4 = at(s, t, 4, .1)
    if q4 > 0:
        pill(d, 560, 700, "WHOOP · stop after any year", F("k", 34), GREEN, int(a * q4))
        pill(d, 1380, 700, "Temple · pay it all up front", F("k", 34), AMBER, int(a * at(s, t, 4, 1.8)))

def w_evidence(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: label(d, W - 470, 330, "EVIDENCE", F("k", 100), GOLD, int(a * q)); label(d, W - 470, 430, "> PRICE", F("k", 80), WHITE, int(a * q))
        return
    q1 = at(s, t, 1, .1)
    if q1 > 0:
        aa = int(a * q1); box(d, 110, 240, 800, 390, aa, TEAL)
        d.text((510, 295), "WHOOP · outside studies", font=F("k", 42), fill=TEAL + (aa,), anchor="mm")
        for j, txt in enumerate(("Univ. of Arizona · sleep vs lab test", "Australia · heart rate vs ECG")):
            qq = at(s, t, 1, 1.5 + j * 4.0); ab = int(aa * qq)
            if ab <= 4: continue
            check(d, 175, 385 + j * 85, True, ab, .9); d.text((220, 385 + j * 85), txt, font=F("b", 34), fill=WHITE + (ab,), anchor="lm")
        q2 = at(s, t, 2, .1)
        if q2 > 0:
            ab = int(aa * q2); d.text((175, 560), "! Review: sleep stages, HRV · room to improve", font=F("b", 30), fill=AMBER + (ab,), anchor="lm")
    q3 = at(s, t, 3, .1)
    if q3 > 0:
        aa = int(a * q3); box(d, 1010, 240, 800, 390, aa, GOLD)
        d.text((1410, 295), "TEMPLE · company study", font=F("k", 42), fill=GOLD + (aa,), anchor="mm")
        for j, (ok, txt) in enumerate(((True, "1 study · 60 people"), (False, "Goyal among the authors"), (False, "Independent check · pending"))):
            qq = at(s, t, 3, .8 + j * 1.6); ab = int(aa * qq)
            if ab <= 4: continue
            check(d, 1075, 385 + j * 80, ok, ab, .9); d.text((1120, 385 + j * 80), txt, font=F("b", 34), fill=WHITE + (ab,), anchor="lm")
    q4 = at(s, t, 4, .1)
    if q4 > 0:
        pill(d, 510, 700, "Heart rate & sleep · WHOOP ahead", F("k", 34), GREEN, int(a * q4))
        pill(d, 1410, 700, "Brain blood flow · new science", F("k", 34), AMBER, int(a * at(s, t, 4, 3.0)))

def w_law(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0:
            label(d, W / 2 - 330, 420, "WELLNESS", F("k", 90), GREEN, int(a * q)); label(d, W / 2, 420, "≠", F("k", 110), WHITE, int(a * q))
            label(d, W / 2 + 330, 420, "MEDICAL", F("k", 90), RED, int(a * q))
            pill(d, W / 2, 560, "Don't use either to diagnose disease", F("k", 38), GOLD, int(a * q))
        return
    x0 = 300; d.line((x0, 290, x0 + 1320, 290), fill=SOFT + (int(a * .4),), width=4)
    ev = [(1, "JUL 2025", "FDA warning letter", "WHOOP blood pressure feature", RED), (2, "JUN 2026", "FDA closes the matter", "after WHOOP changed the feature", GREEN)]
    for j, (k, when, what, sub, col) in enumerate(ev):
        q = at(s, t, k, .2); aa = int(a * q)
        if aa <= 4: continue
        x = x0 + 200 + j * 900; d.ellipse((x - 18, 272, x + 18, 308), fill=col + (aa,))
        d.text((x, 240), when, font=F("k", 36), fill=col + (aa,), anchor="mm")
        box(d, x - 360, 340, 720, 200, aa, col)
        d.text((x, 410), what, font=F("k", 44), fill=WHITE + (aa,), anchor="mm"); d.text((x, 475), sub, font=F("b", 30), fill=SOFT + (aa,), anchor="mm")
    q3 = at(s, t, 3, .1)
    if q3 > 0: pill(d, W / 2, 650, "Temple · doctors' worry: health numbers read as medical advice", F("k", 32), AMBER, int(a * q3))

def w_verdict(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]) - .3:
        q = live(s, t, 0)
        if q > 0: label(d, W - 450, 380, "WHICH ONE?", F("k", 100), GOLD, int(a * q)); pill(d, W - 450, 490, "your call · a simple guide", F("b", 34), SOFT, int(a * q))
        return
    fade = 1 - at(s, t, 4, 0, .5)
    cards = [(1, 120, "WHOOP", TEAL, ["Sleep · training · recovery", "Buy today", "More evidence"]),
             (2, 1010, "TEMPLE", GOLD, ["Love new tech first", "Curious about brain data", "₹85,000 OK · can wait"])]
    for k, x, title, col, items in cards:
        q = at(s, t, k, .1) * fade; aa = int(a * q)
        if aa <= 4: continue
        box(d, x, 240, 790, 380, aa, col); d.text((x + 395, 300), title, font=F("k", 60), fill=col + (aa,), anchor="mm")
        if title == "WHOOP": band(lay, x + 680, 300, .32, q); d = ImageDraw.Draw(lay)
        else: sensor(lay, x + 680, 300, .32, q); d = ImageDraw.Draw(lay)
        for j, it in enumerate(items):
            qq = at(s, t, k, .8 + j * 2.0); ab = int(aa * qq)
            if ab <= 4: continue
            check(d, x + 70, 400 + j * 75, True, ab, .85); d.text((x + 115, 400 + j * 75), it, font=F("b", 36), fill=WHITE + (ab,), anchor="lm")
    q3 = at(s, t, 3, .1) * fade
    if q3 > 0: pill(d, W / 2, 690, "Neither replaces a doctor · health problem? see one first", F("k", 34), RED, int(a * q3), fg=WHITE)
    q4 = at(s, t, 4, .1)
    if q4 > 0:
        for i, (txt, col) in enumerate((("WHOOP?", TEAL), ("TEMPLE?", GOLD), ("NEITHER?", SOFT))):
            qq = at(s, t, 4, .2 + i * .7); label(d, 420 + i * 540, 400, txt, F("k", 96), col, int(a * q4 * qq))
        pill(d, W / 2, 560, "Tell us in the comments", F("k", 44), GOLD, int(a * at(s, t, 4, 2.4)))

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

FX = {"w_hook": w_hook, "w_whoop": w_whoop, "w_where": w_where, "w_cost": w_cost, "w_evidence": w_evidence,
      "w_law": w_law, "w_verdict": w_verdict, "outro": fx_outro}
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

def render(s, out_dir="/tmp/wtp"):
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
