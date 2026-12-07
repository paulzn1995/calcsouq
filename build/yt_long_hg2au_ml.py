"""CalcSouq Malayalam long video: "Can a fusion reactor turn mercury into gold?" (1920x1080, ~11.5 min).
Look: a few hyper-real stills (teal/gold grade, slow camera) plus code-drawn physics animation on a dark lab backdrop:
glowing atoms and nuclei, a periodic strip, isotope builder, a history timeline, D-T fusion with a tokamak, a blanket
cross-section, the step-by-step Hg-198 -> Hg-197 -> Au-197 reaction, yield bars, the October claim, four hurdles,
gold-supply bars and a recap. Burnt-in English subtitles, chapter headers, lower-third data cards.
Usage: python3 yt_long_hg2au_ml.py S01 S02 ... | --frame S08 20 out.png | --srt-en out.srt | --srt-ml out.srt | --timeline
"""
import sys, os, json, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp, mix
from yt_long_rates import wrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/long/2026-12-07-mercury-to-gold-fusion-malayalam")
IMG = os.path.join(HERE, "reel_assets/2026-12-07-hg2au")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
ORDER = list(SC.keys())
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
PAD = 0.8
CLEAN = os.environ.get("HG_CLEAN") == "1"
GOLD = (245, 195, 60); WHITE = (255, 255, 255); RED = (232, 72, 64); AMBER = (245, 160, 40); GREEN = (60, 200, 130)
TEAL = (40, 190, 200); INKD = (8, 14, 20); SOFT = (205, 215, 220); SILVER = (190, 200, 212); VIOLET = (170, 110, 255)
PROTON = (236, 84, 72); NEUTRON = (120, 150, 190)
# when a two-part background switches from still to the drawn backdrop: sentence index
SWITCH = {"S02": 2, "S06": 1, "S07": 2, "S10": 2, "S11": 1}
_MF = {}
def MF(s):
    if s not in _MF: _MF[s] = ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), int(s), layout_engine=ImageFont.Layout.RAQM)
    return _MF[s]
def L(s): return AUDIO[s] + PAD
STARTS = json.load(open(os.path.join(FOLDER, "starts.json"))) if os.path.exists(os.path.join(FOLDER, "starts.json")) else {}
def ts(s, k):
    if s in STARTS: return STARTS[s][k] if k < len(STARTS[s]) else AUDIO[s]
    lens = [len(m) + 1 for m, *_ in SC[s]["s"]]; return AUDIO[s] * sum(lens[:k]) / sum(lens)
def t_end(s, k): return ts(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s)
def at(s, t, k, d=.3, dur=.6): return ease(seg(t, ts(s, k) + d, ts(s, k) + d + dur))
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

# ---- drawn backdrop: deep lab space with drifting particles ------------------------------------
_BG = None
def backdrop_base():
    global _BG
    if _BG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * .55) / W) ** 2 + ((yy - H * .45) / H) ** 2)
        base = np.zeros((H, W, 3), np.float32)
        base[..., 0] = 6 + 22 * np.exp(-r * 3.2); base[..., 1] = 12 + 34 * np.exp(-r * 3.0); base[..., 2] = 22 + 52 * np.exp(-r * 2.6)
        glow = np.exp(-(((xx - W * .2) / (W * .35)) ** 2 + ((yy - H * .85) / (H * .4)) ** 2))
        base[..., 0] += 30 * glow; base[..., 1] += 18 * glow; base[..., 2] += 4 * glow
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
        d = ImageDraw.Draw(im, "RGBA")
        for x in range(0, W, 80): d.line((x, 0, x, H), fill=(120, 200, 220, 9))
        for y in range(0, H, 80): d.line((0, y, W, y), fill=(120, 200, 220, 9))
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

# ---- sprites: shaded spheres and soft glows -----------------------------------------------------
_SP = {}
def sphere(col, r):
    key = (col, int(r))
    if key not in _SP:
        n = int(r) * 2 + 2; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) - n / 2 + .5
        rr = np.sqrt(xx ** 2 + yy ** 2) / r
        hl = np.clip(1 - np.sqrt((xx + r * .35) ** 2 + (yy + r * .4) ** 2) / (r * .9), 0, 1)
        shade = np.clip(1.05 - .55 * rr ** 2, 0, 1)
        rgb = np.zeros((n, n, 4), np.float32)
        for i in range(3): rgb[..., i] = col[i] * shade + 255 * hl ** 2 * .75
        rgb[..., 3] = np.clip((1 - rr) * r * 1.6, 0, 1) * 255
        _SP[key] = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGBA")
    return _SP[key]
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

# ---- nucleus: packed protons and neutrons, cached as one sprite ----------------------------------
_NU = {}
def nucleus(p, n, r=11, tint=None, special=None):
    """special: index list of particles drawn in another colour (e.g. the proton that turns into a neutron)."""
    key = (p, n, r, tint, tuple(special or ()))
    if key not in _NU:
        N = p + n; rng = random.Random(p * 1000 + n); kinds = [1] * p + [0] * n; rng.shuffle(kinds)
        pts = []
        for i in range(N):
            rad = r * 1.02 * math.sqrt(i + .5); ang = i * 2.39996
            pts.append((rad * math.cos(ang), rad * math.sin(ang) * .96, rng.random()))
        R = int(r * 1.05 * math.sqrt(N) + r * 2 + 4); size = R * 2
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        order = sorted(range(N), key=lambda i: -math.hypot(pts[i][0], pts[i][1]))
        for i in order:
            x, y, z = pts[i]; col = PROTON if kinds[i] else NEUTRON
            if tint: col = mix(col, tint, .55)
            if special and i in special: col = (120, 230, 255)
            spr = sphere(col, r * (1 + .12 * z)); im.alpha_composite(spr, (int(R + x - spr.width / 2), int(R + y - spr.height / 2)))
        _NU[key] = (im, kinds)
    return _NU[key][0]
def nucleus_rad(p, n, r=11): return r * 1.05 * math.sqrt(p + n) + r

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
def particle(lay, x, y, col, r=14, a=1.0, trail=None):
    if trail:
        d = ImageDraw.Draw(lay)
        tx, ty = trail
        for j in range(14):
            u = j / 14; put(lay, glow(col, r * 1.4 * (1 - u * .6)), lerp(x, tx, u), lerp(y, ty, u), a * .35 * (1 - u))
    put(lay, glow(col, r * 3), x, y, a * .8); put(lay, sphere(col, r), x, y, a)
def tile(d, x, y, w, h, z, sym, name, col, a, hi=0.0, fg=WHITE):
    fill = mix((16, 26, 36), col, .25 + .55 * hi)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=fill + (int(a * .95),), outline=col + (a,), width=3 + int(3 * hi))
    d.text((x + 18, y + 16), str(z), font=F("b", int(h * .16)), fill=fg + (a,), anchor="la")
    d.text((x + w / 2, y + h * .52), sym, font=F("k", int(h * .38)), fill=fg + (a,), anchor="mm")
    d.text((x + w / 2, y + h * .84), name, font=F("s", int(h * .12)), fill=SOFT + (a,), anchor="mm")

# =============================== per-chapter graphics =============================================
def fx_hook(lay, d, s, t, a, p):
    # Hg tile flips into an Au tile on the right while the company claim is read
    q = at(s, t, 2, .2, .7)
    if q <= 0: return
    aa = int(a * q); x, y, w, h = W - 560, 250, 220, 260
    flip = seg(t, ts(s, 2) + 2.2, ts(s, 2) + 3.4); sx = abs(math.cos(flip * math.pi))
    hg = flip < .5
    cx = x + w / 2; ww = max(4, w * sx)
    col = SILVER if hg else GOLD
    tl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    tile(td, 0, 0, w, h, 80 if hg else 79, "Hg" if hg else "Au", "Mercury" if hg else "Gold", col, aa, hi=0 if hg else 1, fg=WHITE if hg else INKD)
    tl = tl.resize((int(ww), h)); put(lay, glow(col, 260), cx, y + h / 2, .35 * q); lay.alpha_composite(tl, (int(cx - ww / 2), y))
    d2 = ImageDraw.Draw(lay)
    label(d2, cx, y + h + 50, "80 → 79 protons" if not hg else "mercury", F("b", 32), GOLD if not hg else SOFT, aa)

def atom_draw(lay, cx, cy, t, a, scale=1.0, p=80, n=120, orbit_a=1.0, shield=0.0):
    d = ImageDraw.Draw(lay)
    for j, (rx, ry, rot, sp) in enumerate([(340, 120, 20, 1.0), (330, 110, -35, -1.3), (300, 95, 80, .8)]):
        rx *= scale; ry *= scale; pts = []
        cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        for k in range(73):
            u = k / 72 * 6.283; x, y = rx * math.cos(u), ry * math.sin(u); pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
        d.line(pts, fill=TEAL + (int(a * .45 * orbit_a),), width=3)
        u = t * sp * 1.6 + j * 2; x, y = rx * math.cos(u), ry * math.sin(u)
        ex, ey = cx + x * cr - y * sr, cy + x * sr + y * cr
        particle(lay, ex, ey, (110, 220, 255), 10 * scale, a / 255 * orbit_a)
    if shield > 0:
        for k in range(3):
            rr = 360 * scale + k * 14
            d.ellipse((cx - rr, cy - rr * .62, cx + rr, cy + rr * .62), outline=AMBER + (int(a * shield * (.6 - k * .15)),), width=6)
    nu = nucleus(p, n, max(5, int(7 * scale)))
    put(lay, glow(GOLD, nu.width * .9), cx, cy, a / 255 * .25); put(lay, nu, cx, cy, a / 255)

def fx_atom(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]): return
    cx, cy = W * .58, H * .46
    q = at(s, t, 2, .1, .8); aa = int(a * q)
    sh = at(s, t, 4, .2, .6) * (1 - at(s, t, 5, 1.5, .8))
    atom_draw(lay, cx, cy, t, aa, 1.0 + .1 * at(s, t, 3, 0, 1.5), shield=sh)
    d = ImageDraw.Draw(lay)
    if q > .5: label(d, cx, cy + 300, "NUCLEUS", F("b", 30), GOLD, aa); label(d, cx + 390, cy - 150, "electrons", F("b", 30), (110, 220, 255), aa)
    q3 = at(s, t, 3, .2, .6)
    if q3 > 0:
        a3 = int(a * q3); put(lay, sphere(PROTON, 22), 190, 420, q3); label(d, 230, 420, "proton", F("b", 34), WHITE, a3, "lm")
        put(lay, sphere(NEUTRON, 22), 190, 500, q3); label(d, 230, 500, "neutron", F("b", 34), WHITE, a3, "lm")
    if sh > 0:
        label(d, cx, cy - 330, "FIRE · ACID · CHEMISTRY", F("k", 36), AMBER, int(a * sh))
        label(d, cx, cy + 360, "can't reach the nucleus", F("b", 30), AMBER, int(a * sh))

ELEMS = [(76, "Os", "Osmium"), (77, "Ir", "Iridium"), (78, "Pt", "Platinum"), (79, "Au", "Gold"), (80, "Hg", "Mercury"),
         (81, "Tl", "Thallium"), (82, "Pb", "Lead"), (83, "Bi", "Bismuth")]
def fx_table(lay, d, s, t, a, p):
    w, h, gap = 190, 230, 22; x0 = (W - (len(ELEMS) * w + (len(ELEMS) - 1) * gap)) / 2; y0 = 300
    qa = at(s, t, 1, .2); qh = at(s, t, 2, .3); qo = at(s, t, 3, .3); qarr = at(s, t, 4, .3, 1.2); qm = at(s, t, 5, 1.0, 1.4)
    for i, (z, sym, nm) in enumerate(ELEMS):
        q = ease(seg(t, .6 + i * .12, 1.2 + i * .12)); aa = int(a * q)
        if aa <= 4: continue
        x = x0 + i * (w + gap); yb = y0 + 30 * (1 - q)
        col, hi, fg = (90, 110, 130), 0.0, WHITE
        if sym == "Au": col, hi, fg = mix((90, 110, 130), GOLD, qa), qa, (WHITE if qa < .5 else INKD)
        if sym == "Hg":
            col, hi = mix((90, 110, 130), SILVER, qh), qh * .5
            if qm > 0: col, hi, fg = mix(SILVER, GOLD, qm), .5 + .5 * qm, (WHITE if qm < .5 else INKD)
        if sym in ("Pt", "Pb"): col, hi = mix((90, 110, 130), TEAL, qo), qo * .4
        if sym in ("Au", "Hg"):
            bump = qa if sym == "Au" else qh; yb -= 26 * bump
            put(lay, glow(GOLD if sym == "Au" else SILVER, 190), x + w / 2, yb + h / 2, .3 * bump)
            d = ImageDraw.Draw(lay)
        tile(d, x, yb, w, h, z, sym if not (sym == "Hg" and qm > .5) else "Au", nm if not (sym == "Hg" and qm > .5) else "Gold!", col, aa, hi, fg)
    d = ImageDraw.Draw(lay)
    if not CLEAN: label(d, W / 2, 200, "THE NUMBER OF PROTONS DECIDES THE ELEMENT", F("k", 38), GOLD, int(a * ease(seg(t, .5, 1.3))))
    if qarr > 0:
        xa = x0 + 4 * (w + gap) + w / 2; xb = x0 + 3 * (w + gap) + w / 2; yy = y0 + h + 70
        d.arc((xb, yy - 70, xa, yy + 70), 0, 180, fill=GOLD + (int(a * qarr),), width=8)
        arrow(d, xb + 30, yy + 10, xb + 2, yy - 2, qarr, GOLD, int(a * qarr), 6, 20)
        label(d, (xa + xb) / 2, yy + 120, "remove 1 proton", F("k", 44), GOLD, int(a * qarr))

def fx_isotope(lay, d, s, t, a, p):
    d = ImageDraw.Draw(lay)
    q1 = at(s, t, 1, .2)
    if q1 > 0: pill(d, W / 2, 200, "Isotope number  =  protons  +  neutrons", F("k", 40), GOLD, int(a * q1))
    hide = at(s, t, 5, .0, .6)
    for k, (p_, n_, nm, col, cx) in enumerate([(79, 118, "GOLD-197", GOLD, W * .42), (80, 118, "MERCURY-198", SILVER, W * .74)]):
        q = at(s, t, 2 + k, .2, .9) * (1 - hide); aa = int(a * q)
        if aa <= 4: continue
        cy = 500; nu = nucleus(p_, n_, 11)
        put(lay, glow(col, nu.width * .85), cx, cy, .35 * q); put(lay, nu, cx, cy + 20 * (1 - q), q)
        label(d, cx, cy - 225, nm, F("k", 52), col, aa)
        label(d, cx, cy + 205, f"{p_} protons", F("b", 34), PROTON, aa)
        eq = at(s, t, 4, .2, .5); c2 = mix(WHITE, GREEN, eq)
        label(d, cx, cy + 250, f"{n_} neutrons", F("b", 34), c2, aa)
        if eq > 0 and k == 1: label(d, W * .58, cy + 250, "=", F("k", 60), GREEN, int(a * eq))
    if hide > 0:  # natural mercury isotopes
        ab = [(196, .15), (198, 9.97), (199, 16.87), (200, 23.10), (201, 13.18), (202, 29.86), (204, 6.87)]
        x0, y1, bw = 560, 690, 130; aa = int(a * hide)
        label(d, W / 2 + 140, 275, "NATURAL MERCURY · 7 STABLE ISOTOPES", F("k", 38), SILVER, aa)
        for i, (m, v) in enumerate(ab):
            x = x0 + i * (bw + 40); hh = 330 * v / 30 * ease(seg(t, ts(s, 5) + .3 + i * .1, ts(s, 5) + 1.3 + i * .1))
            col = GOLD if m == 198 else (90, 120, 150)
            d.rounded_rectangle((x, y1 - hh, x + bw, y1), 12, fill=col + (aa,))
            label(d, x + bw / 2, y1 + 40, f"Hg-{m}", F("b", 28), WHITE if m != 198 else GOLD, aa)
            label(d, x + bw / 2, y1 - hh - 30, f"{v:.1f}%", F("b", 28), WHITE if m != 198 else GOLD, aa)

def fx_history(lay, d, s, t, a, p):
    d = ImageDraw.Draw(lay)
    ev = [(1, "1919", "Rutherford", "nitrogen → oxygen"), (2, "1941", "Harvard", "mercury → radioactive gold"),
          (3, "1980", "Berkeley · Seaborg", "bismuth → gold"), (4, "2025", "CERN · LHC", "lead → 86 billion gold nuclei")]
    y = 470; x0, x1 = 220, W - 220
    q0 = ease(seg(t, .5, 2.0)); fade = 1 - at(s, t, 5, .2, .6)
    d.line((x0, y, x0 + (x1 - x0) * q0, y), fill=TEAL + (int(a * .8 * fade),), width=6)
    for j, (k, yr, who, what) in enumerate(ev):
        q = at(s, t, k, .2, .6) * fade; aa = int(a * q)
        if aa <= 4: continue
        x = x0 + (x1 - x0) * (j + .5) / 4
        put(lay, glow(GOLD, 70), x, y, q * .6); d = ImageDraw.Draw(lay)
        d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=GOLD + (aa,))
        label(d, x, y - 90, yr, F("k", 64), GOLD, aa)
        label(d, x, y + 70, who, F("b", 30), WHITE, aa)
        for i, ln in enumerate(wrap(d, what, F("s", 26), 340)): label(d, x, y + 115 + i * 34, ln, F("s", 26), SOFT, aa)
    q5 = at(s, t, 5, .4, .8)
    if q5 > 0:
        aa = int(a * q5 * (1 - at(s, t, 6, 1.2, .6)))
        label(d, W / 2, 330, "ALL THE GOLD CERN MADE IN 4 YEARS", F("k", 40), GOLD, aa)
        label(d, W / 2, 470, "0.000 000 000 029 g", F("k", 96), WHITE, aa)
        label(d, W / 2, 590, "29 picograms · invisible to the eye", F("b", 34), SOFT, aa)
    q6 = at(s, t, 6, .3, .7)
    if q6 > 0:
        aa = int(a * q6)
        label(d, W / 2, 420, "Gold CAN be made.", F("k", 72), WHITE, aa)
        label(d, W / 2, 530, "But in large amounts, at a profit?", F("k", 56), GOLD, aa)

def fx_fusion(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]): return
    d = ImageDraw.Draw(lay)
    tok = at(s, t, 4, .1, 1.0)
    cy = 470; cx = W * .5
    if tok > 0: cy = lerp(470, 540, tok)
    if tok < 1:  # D + T -> He + n loop
        aa = (1 - tok) * a / 255
        cyc = ((t - ts(s, 1)) % 5.0) / 5.0
        if cyc < .45:
            u = ease(cyc / .45); dx = lerp(-560, -40, u)
            for (x, nn, lab) in [(cx + dx, 1, "deuterium"), (cx - dx, 2, "tritium")]:
                nu = nucleus(1, nn, 26); put(lay, glow(TEAL, 110), x, cy, aa * .5); put(lay, nu, x, cy, aa)
                label(ImageDraw.Draw(lay), x, cy + 120, lab, F("b", 32), SOFT, int(255 * aa))
        else:
            u = (cyc - .45) / .55; fl = max(0, 1 - u * 4)
            put(lay, glow((255, 240, 200), 420), cx, cy, aa * fl)
            he = nucleus(2, 2, 26); put(lay, glow(GOLD, 120), cx - 260 * ease(u), cy + 40 * u, aa * .5); put(lay, he, cx - 260 * ease(u), cy + 40 * u, aa)
            nx = cx + 1500 * u ** 1.2; particle(lay, nx, cy - 20, (110, 220, 255), 26, aa, trail=(nx - 340, cy - 20))
            dd = ImageDraw.Draw(lay)
            label(dd, cx - 260 * ease(u), cy + 120, "helium", F("b", 32), SOFT, int(255 * aa))
            if nx < W - 120: label(dd, nx, cy - 100, "fast neutron · 14 MeV", F("k", 36), (110, 220, 255), int(255 * aa))
        label(ImageDraw.Draw(lay), W / 2, 200, "D + T  →  He + n", F("k", 56), GOLD, int(a * (1 - tok) * at(s, t, 2, .2)))
    if tok > 0:  # tokamak
        aa = tok * a / 255; d = ImageDraw.Draw(lay)
        for k in range(26):
            u = k / 26 * 6.283 + t * .5; x = cx + 520 * math.cos(u); y = cy + 150 * math.sin(u)
            put(lay, glow(VIOLET if k % 2 else (255, 120, 200), 120), x, y, aa * .45)
        d = ImageDraw.Draw(lay)
        d.ellipse((cx - 600, cy - 200, cx + 600, cy + 200), outline=SILVER + (int(200 * aa),), width=10)
        d.ellipse((cx - 420, cy - 90, cx + 420, cy + 90), outline=SILVER + (int(160 * aa),), width=8)
        for k in range(12):
            u = k / 12 * 6.283; x = cx + 610 * math.cos(u); y = cy + 205 * math.sin(u)
            d.rounded_rectangle((x - 16, y - 70, x + 16, y + 70), 10, outline=(120, 150, 170, int(160 * aa)), width=4)
        temp = 150e6 * ease(seg(t, ts(s, 4) + .3, ts(s, 4) + 3))
        label(d, cx, 260, f"{temp:,.0f} °C", F("k", 72), (255, 150, 210), int(255 * aa))
        label(d, cx, 170, "TOKAMAK · A MAGNETIC DOUGHNUT", F("k", 40), GOLD, int(255 * aa))
        q5 = at(s, t, 5, .2, .5)
        if q5 > 0:
            u = (t - ts(s, 5)) % 2.5 / 2.5; nx = cx + 600 * u; ny = cy - 200 * u
            particle(lay, nx, ny, (110, 220, 255), 22, q5, trail=(nx - 200, ny + 66))

def fx_blanket(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]): return
    d = ImageDraw.Draw(lay); q = at(s, t, 2, .1, .8); A = a * q / 255
    put(lay, glow(VIOLET, 520), 200, 540, A * .9); put(lay, glow((255, 140, 210), 300), 200, 540, A * .7)
    d = ImageDraw.Draw(lay)
    hg = at(s, t, 5, .4, 1.0)
    layers = [(520, 640, "FIRST WALL", (110, 125, 140), 2), (660, 1080, "NEUTRON MULTIPLIER", mix((90, 100, 120), GOLD, hg), 4),
              (1100, 1600, "LITHIUM · BREEDS TRITIUM", (60, 150, 120), 3)]
    for (x0, x1, nm, col, k) in layers:
        qq = at(s, t, k, .2, .6) if k > 2 else q
        aa = int(a * max(qq, .35 * q))
        d.rounded_rectangle((x0, 260, x1, 860), 24, fill=col + (int(aa * .55),), outline=col + (aa,), width=3)
        label(d, (x0 + x1) / 2, 220, nm if not (k == 4 and hg > .5) else "MERCURY-198 ?", F("k", 28), WHITE if not (k == 4 and hg > .5) else GOLD, aa)
    label(d, 200, 300, "PLASMA", F("k", 34), (255, 160, 220), int(a * q))
    # neutrons streaming in
    for i in range(6):
        u = ((t * .45 + i / 6) % 1.0); y = 330 + i * 95; x = 360 + 1200 * u
        if q > .3: particle(lay, x, y, (110, 220, 255), 12, q * min(1, (1 - u) * 4), trail=(x - 120, y))
    q4 = at(s, t, 4, .3, .6)
    if q4 > 0:
        d = ImageDraw.Draw(lay)
        label(d, 870, 560, "1 neutron in  →  2 neutrons out", F("k", 34), GOLD, int(a * q4))
    q3 = at(s, t, 3, .3, .6)
    if q3 > 0:
        bl = .6 + .4 * math.sin(t * 4)
        for (x, y) in [(1250, 420), (1420, 600), (1300, 760)]:
            put(lay, glow(GREEN, 70), x, y, q3 * bl); put(lay, nucleus(1, 2, 12), x, y, q3)
        label(ImageDraw.Draw(lay), 1350, 820, "tritium = new fuel", F("b", 32), GREEN, int(a * q3 * (1 - q4)))

def fx_reaction(lay, d, s, t, a, p):
    """Hg-198 + n -> Hg-197 + 2n ; Hg-197 --EC--> Au-197"""
    cx, cy = W * .55, 580
    k = max(i for i in range(len(SC[s]["s"])) if ts(s, i) <= t + .001)
    hit_t = ts(s, 1) + 2.2
    ec_t = ts(s, 4) + 3.0; gold_t = ts(s, 5) + .3
    # nucleus state
    if t < ec_t: p_, n_, tint = 80, (118 if t < ts(s, 2) + .6 else 117), None
    else: p_, n_, tint = 79, 118, None
    gq = ease(seg(t, gold_t, gold_t + 1.2))
    wob = 6 * math.sin(t * 9) * (1 if ts(s, 3) < t < ec_t else 0)
    nu = nucleus(p_, n_, 10, GOLD if gq > .5 else None)
    put(lay, glow(GOLD if gq > .3 else SILVER, nu.width * (.9 + .2 * gq)), cx, cy, .3 + .4 * gq)
    put(lay, nu, cx + wob, cy, a / 255)
    d = ImageDraw.Draw(lay)
    name = "MERCURY-198" if t < ts(s, 2) + .6 else ("MERCURY-197" if t < ec_t else "GOLD-197")
    col = GOLD if name == "GOLD-197" else SILVER
    label(d, cx, cy - 265, name, F("k", 60), col, a)
    label(d, cx, cy - 205, f"{p_} protons · {n_} neutrons", F("b", 34), PROTON if p_ == 80 else GOLD, a)
    # step 1: incoming neutron
    if ts(s, 1) <= t < hit_t + .2:
        u = ease(seg(t, ts(s, 1) + .3, hit_t)); x = lerp(-60, cx - 150, u)
        particle(lay, x, cy, (110, 220, 255), 22, 1, trail=(x - 260, cy))
        label(ImageDraw.Draw(lay), x, cy - 80, "14 MeV neutron", F("b", 30), (110, 220, 255), a)
    if hit_t <= t < hit_t + .6: put(lay, glow((255, 245, 210), 380), cx - 120, cy, 1 - seg(t, hit_t, hit_t + .6))
    # step 2: two neutrons fly out
    if ts(s, 2) + .4 <= t < ts(s, 6) + 4:
        u = seg(t, ts(s, 2) + .4, ts(s, 2) + 2.4)
        for ang in (-.5, .55):
            r = 160 + 520 * ease(u); x = cx + r * math.cos(ang); y = cy + r * math.sin(ang)
            if k >= 6:  # they travel on to lithium -> tritium
                v = ease(seg(t, ts(s, 6) + .3, ts(s, 6) + 2.5)); x = lerp(x, W - 200, v); y = lerp(y, 640, v)
            particle(lay, x, y, (110, 220, 255), 18, 1, trail=(x - 120 * math.cos(ang), y - 120 * math.sin(ang)))
        if u > .5 and k < 6: label(ImageDraw.Draw(lay), cx + 560, cy - 330, "2 neutrons out", F("b", 32), (110, 220, 255), a)
    q2 = at(s, t, 2, .6, .5) * (1 - at(s, t, 3, 0, .4))
    if q2 > 0: pill(ImageDraw.Draw(lay), cx, 200, "(n, 2n) reaction", F("k", 40), (110, 220, 255), int(a * q2))
    # step 3: half-life clock
    q3 = at(s, t, 3, .4, .5) * (1 - at(s, t, 5, 0, .5))
    if q3 > 0:
        d = ImageDraw.Draw(lay); ox, oy, R = 380, 520, 110; aa = int(a * q3)
        d.ellipse((ox - R, oy - R, ox + R, oy + R), outline=WHITE + (aa,), width=6)
        hours = 64 * ease(seg(t, ts(s, 3) + .5, ts(s, 3) + 4))
        d.pieslice((ox - R + 12, oy - R + 12, ox + R - 12, oy + R - 12), -90, -90 + 360 * hours / 64 * .5, fill=GOLD + (int(aa * .8),))
        label(d, ox, oy, f"{hours:.0f} h", F("k", 46), WHITE, aa)
        label(d, ox, oy + 160, "half-life", F("b", 30), SOFT, aa)
    # step 4: electron capture
    if ts(s, 4) <= t < ec_t + 1.5:
        u = seg(t, ts(s, 4) + .5, ec_t)
        ang = t * 2.2; r = lerp(330, 0, ease(u))
        ex, ey = cx + r * math.cos(ang), cy + r * .45 * math.sin(ang)
        d = ImageDraw.Draw(lay)
        d.ellipse((cx - 330, cy - 150, cx + 330, cy + 150), outline=TEAL + (int(a * .4 * (1 - u)),), width=3)
        if u < 1: particle(lay, ex, ey, (110, 220, 255), 12, 1)
        if u >= 1: put(lay, glow((120, 230, 255), 300), cx, cy, 1 - seg(t, ec_t, ec_t + 1.2))
        q4 = at(s, t, 4, .4, .5)
        label(ImageDraw.Draw(lay), cx, 200, "electron capture:  proton + electron → neutron", F("k", 36), (120, 230, 255), int(a * q4))
    if gq > 0:
        q5 = gq * (1 - at(s, t, 6, 0, .5))
        pill(ImageDraw.Draw(lay), cx, 200, "80 → 79 protons  =  GOLD", F("k", 44), GOLD, int(a * q5))
    q6 = at(s, t, 6, 1.5, .6)
    if q6 > 0:
        bl = .6 + .4 * math.sin(t * 4); put(lay, glow(GREEN, 90), W - 200, 640, q6 * bl); put(lay, nucleus(1, 2, 14), W - 200, 640, q6)
        d = ImageDraw.Draw(lay); label(d, W - 200, 730, "tritium fuel", F("b", 30), GREEN, int(a * q6))
        pill(d, cx, 200, "FUEL  +  GOLD", F("k", 46), GOLD, int(a * q6))

def RP(h, w=600): x1 = W - 60; return (x1 - w, 70, x1, 70 + h)
def fx_yield(lay, d, s, t, a, p):
    x0, y0, x1, y1 = RP(640, 640); panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 44), "HOW MUCH GOLD? · ESTIMATES", font=F("b", 22), fill=GOLD + (a,), anchor="lm")
    q0 = at(s, t, 0, .2)
    if q0 > 0:
        aa = int(a * q0)
        d.rounded_rectangle((x0 + 34, y0 + 80, x1 - 34, y0 + 170), 16, fill=(20, 40, 50, aa))
        d.text((x0 + 56, y0 + 110), "Rutkowski, Harter, Parisi · arXiv", font=F("b", 24), fill=WHITE + (aa,), anchor="lm")
        d.text((x0 + 56, y0 + 145), "July 2025 · preprint", font=F("s", 22), fill=SOFT + (aa,), anchor="lm")
    rows = [(1, "Marathon paper · 1 GW heat", 2.0), (3, "Max Planck · 1 GW electric", 5.0)]
    for j, (k, lab, v) in enumerate(rows):
        q = at(s, t, k, .3, 1.2); aa = int(a * min(1, q * 3))
        if aa <= 4: continue
        y = y0 + 230 + j * 120
        d.text((x0 + 34, y), lab, font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y), f"~{v * q:.0f} t / year", font=F("k", 32), fill=GOLD + (aa,), anchor="rm")
        bar(d, x0 + 34, y + 28, 572, 26, v / 5.5 * q, GOLD, aa)
    q2 = at(s, t, 2, .3, 1.0)
    if q2 > 0:
        aa = int(a * min(1, q2 * 2)); y = y0 + 500; bx = x0 + 34
        d.text((bx, y - 40), "Plant revenue (claim)", font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
        d.rounded_rectangle((bx, y, bx + 250, y + 44), 12, fill=TEAL + (aa,)); d.text((bx + 125, y + 22), "electricity", font=F("b", 22), fill=INKD + (aa,), anchor="mm")
        w2 = 250 * q2; d.rounded_rectangle((bx + 260, y, bx + 260 + w2, y + 44), 12, fill=GOLD + (aa,))
        if q2 > .8: d.text((bx + 385, y + 22), "+ gold", font=F("b", 22), fill=INKD + (aa,), anchor="mm")
        d.text((x1 - 34, y + 22), "× 2", font=F("k", 34), fill=GOLD + (aa,), anchor="rm")
    q5 = at(s, t, 5, .3)
    if q5 > 0: d.text((x0 + 34, y1 - 34), "Calculations only · not peer reviewed", font=F("b", 24), fill=RED + (int(a * q5),), anchor="lm")

def fx_claim(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]): return
    d = ImageDraw.Draw(lay)
    q2 = at(s, t, 2, .1, .6) * (1 - at(s, t, 3, 0, .5))
    if q2 > 0:  # illustrative gamma spectrum
        aa = int(a * q2); gx0, gx1, gy0, gy1 = 300, 1620, 280, 800
        d.line((gx0, gy1, gx1, gy1), fill=SOFT + (aa,), width=3); d.line((gx0, gy0, gx0, gy1), fill=SOFT + (aa,), width=3)
        rng = random.Random(4); pts = []
        u_max = seg(t, ts(s, 2) + .2, ts(s, 2) + 3)
        for i in range(int(400 * u_max) + 1):
            u = i / 400; y = .25 * math.exp(-u * 2.5) + .04 * rng.random()
            y += .55 * math.exp(-((u - .33) / .012) ** 2) + .3 * math.exp(-((u - .62) / .01) ** 2)
            pts.append((gx0 + (gx1 - gx0) * u, gy1 - (gy1 - gy0) * y))
        if len(pts) > 1: d.line(pts, fill=(110, 220, 255, aa), width=3)
        if u_max > .4: label(d, gx0 + (gx1 - gx0) * .33, gy1 - (gy1 - gy0) * .62 - 40, "Hg-197 fingerprint", F("k", 34), GOLD, aa)
        label(d, W / 2, 200, "GAMMA-RAY SPECTRUM", F("k", 44), WHITE, aa)
        label(d, W / 2, 860, "Illustration only · not Marathon's data", F("b", 28), SOFT, aa)
    q3 = at(s, t, 3, .1, .6) * (1 - at(s, t, 4, 0, .5))
    if q3 > 0:  # scale: 1 kW vs 1 GW
        aa = int(a * q3)
        label(d, W / 2, 220, "TEST MACHINE  vs  ONE POWER PLANT", F("k", 42), GOLD, aa)
        n = 50; side = 12; ox, oy = W / 2 - 250, 320
        for i in range(1000):
            x = ox + (i % n) * (side + 2) - 100; y = oy + (i // n) * (side + 2)
            d.rectangle((x, y, x + side, y + side), fill=(60, 90, 110, int(aa * .6)))
        d.rectangle((ox - 100, oy, ox - 100 + 3, oy + 3), fill=GOLD + (aa,))
        put(lay, glow(GOLD, 40), ox - 99, oy + 1, q3)
        d = ImageDraw.Draw(lay)
        label(d, W / 2, 620, "1 kW is one millionth of 1 GW", F("k", 52), WHITE, aa)
        label(d, W / 2, 690, "1,000 squares = 1 GW · each square = 1 MW · the gold dot is still bigger than 1 kW", F("s", 26), SOFT, aa)
    q4 = at(s, t, 4, .1, .6)
    if q4 > 0:
        aa = int(a * q4)
        items = [("Gamma-ray spectra posted", True), ("How much gold", False), ("Purity", False), ("Cost", False), ("Independent check", False)]
        label(d, W / 2, 220, "WHAT WE KNOW  ·  WHAT WE DON'T", F("k", 42), GOLD, aa)
        for i, (txt, ok) in enumerate(items):
            qi = ease(seg(t, ts(s, 4) + .3 + i * .5, ts(s, 4) + .8 + i * .5)); ai = int(aa * qi)
            y = 300 + i * 85; x = W / 2 - 330
            d.rounded_rectangle((x, y - 38, x + 660, y + 38), 20, fill=(10, 20, 28, int(ai * .9)), outline=(GREEN if ok else RED) + (ai,), width=3)
            d.text((x + 40, y), "✓" if ok else "✗", font=F("k", 40), fill=(GREEN if ok else RED) + (ai,), anchor="mm")
            d.text((x + 80, y), txt, font=F("b", 34), fill=WHITE + (ai,), anchor="lm")

def banana(d, x, y, s, a):
    d.arc((x - s, y - s, x + s, y + s), 20, 160, fill=(250, 220, 70, a), width=int(s * .45))
def fx_hurdles(lay, d, s, t, a, p):
    if t < ts(s, SWITCH[s]): return
    d = ImageDraw.Draw(lay)
    cards = [(1, "1", "No fusion power plant yet"), (2, "2", "Enrich mercury-198"), (3, "3", "Radioactive for years"), (5, "4", "Mercury: scarce and toxic")]
    cw, ch = 780, 270; xs = [W / 2 - cw - 20, W / 2 + 20]; ys = [140, 435]
    for j, (k, num, title) in enumerate(cards):
        q = at(s, t, k, .1, .6); aa = int(a * q)
        if aa <= 4: continue
        x = xs[j % 2]; y = ys[j // 2] + 20 * (1 - q)
        d.rounded_rectangle((x, y, x + cw, y + ch), 26, fill=(8, 16, 24, int(aa * .92)), outline=GOLD + (int(aa * .6),), width=2)
        d.ellipse((x + 30, y + 26, x + 96, y + 92), fill=GOLD + (aa,)); d.text((x + 63, y + 59), num, font=F("k", 38), fill=INKD + (aa,), anchor="mm")
        d.text((x + 120, y + 59), title, font=F("k", 36), fill=WHITE + (aa,), anchor="lm")
        if num == "1":
            d.text((x + 40, y + 140), "Commercial fusion plants", font=F("s", 30), fill=SOFT + (aa,), anchor="lm")
            d.text((x + 40, y + 190), "working today:", font=F("s", 30), fill=SOFT + (aa,), anchor="lm")
            d.text((x + cw - 60, y + 165), "0", font=F("k", 100), fill=RED + (aa,), anchor="rm")
        if num == "2":
            rows = [("Hg-198 in nature", 10, SILVER), ("Needed", 90, GOLD), ("Uranium for reactors", 5, TEAL)]
            for i, (lb, v, c) in enumerate(rows):
                yy = y + 130 + i * 50; qq = ease(seg(t, ts(s, k) + .5 + i * .5, ts(s, k) + 1.5 + i * .5))
                d.text((x + 40, yy), lb, font=F("s", 24), fill=SOFT + (aa,), anchor="lm")
                bar(d, x + 330, yy - 13, 330, 26, v / 100 * qq, c, aa)
                d.text((x + cw - 30, yy), f"{v}%", font=F("k", 28), fill=c + (aa,), anchor="rm")
        if num == "3":
            yy = y + 175; xa, xb = x + 50, x + cw - 50
            d.line((xa, yy, xb, yy), fill=SOFT + (aa,), width=4)
            for yr in (0, 6, 12, 18):
                xx = xa + (xb - xa) * yr / 18; d.line((xx, yy - 12, xx, yy + 12), fill=SOFT + (aa,), width=3)
                d.text((xx, yy + 40), f"{yr} y", font=F("b", 24), fill=SOFT + (aa,), anchor="mm")
            qq = ease(seg(t, ts(s, k) + .5, ts(s, k) + 3))
            x14 = xa + (xb - xa) * 14 / 18
            d.rounded_rectangle((xa, yy - 46, xa + (x14 - xa) * qq, yy - 22), 10, fill=RED + (aa,))
            if qq > .99: d.rounded_rectangle((x14, yy - 46, xb, yy - 22), 10, fill=AMBER + (aa,))
            d.text((x + 40, y + 115), "Store about 14–18 years", font=F("b", 28), fill=WHITE + (aa,), anchor="lm")
            q4 = at(s, t, 4, .3)
            if q4 > 0:
                banana(d, xb - 10, y + 105, 34, int(aa * q4))
                d.text((xb - 70, y + 115), "then ≈ a banana", font=F("b", 26), fill=(250, 220, 70, int(aa * q4)), anchor="rm")
        if num == "4":
            d.text((x + 40, y + 140), "Limited on Earth", font=F("s", 32), fill=SOFT + (aa,), anchor="lm")
            d.text((x + 40, y + 195), "Toxic · hard to handle in a reactor", font=F("s", 32), fill=SOFT + (aa,), anchor="lm")
            put(lay, sphere(SILVER, 40), x + cw - 90, y + 150, q); d = ImageDraw.Draw(lay)

def fx_supply(lay, d, s, t, a, p):
    x0, y0, x1, y1 = RP(640, 640); panel(d, (x0, y0, x1, y1), p)
    d.text((x0 + 34, y0 + 44), "GOLD PER YEAR · TONNES", font=F("b", 22), fill=GOLD + (a,), anchor="lm")
    rows = [(1, "Mines worldwide", 3000, GOLD), (2, "Max, if all crust mercury used", 600, AMBER),
            (3, "From stored waste mercury", 20, TEAL)]
    for j, (k, lab, v, col) in enumerate(rows):
        q = at(s, t, k, .3, 1.4); aa = int(a * min(1, q * 3))
        if aa <= 4: continue
        y = y0 + 120 + j * 125
        d.text((x0 + 34, y), lab, font=F("s", 25), fill=SOFT + (aa,), anchor="lm")
        d.text((x1 - 34, y), f"~{v * q:,.0f}", font=F("k", 34), fill=col + (aa,), anchor="rm")
        bar(d, x0 + 34, y + 30, 572, 30, v / 3000 * q, col, aa)
    q4 = at(s, t, 4, .3)
    if q4 > 0:
        aa = int(a * q4)
        d.rounded_rectangle((x0 + 34, y0 + 500, x1 - 34, y0 + 600), 18, fill=(20, 40, 50, aa))
        d.text(((x0 + x1) / 2, y0 + 535), "Gold won't become worthless", font=F("k", 30), fill=WHITE + (aa,), anchor="mm")
        d.text(((x0 + x1) / 2, y0 + 572), "Not investment advice", font=F("b", 22), fill=SOFT + (aa,), anchor="mm")

_SR = random.Random(5); STARS = [(_SR.random() * W, _SR.random() * H, _SR.random()) for _ in range(160)]
_GR = random.Random(9); SPARKS = [(_GR.random() * 6.283, .4 + _GR.random() * .6, _GR.random()) for _ in range(90)]
def fx_cosmic(lay, d, s, t, a, p):
    A = a / 255; d = ImageDraw.Draw(lay)
    for x, y, z in STARS:
        tw = .5 + .5 * math.sin(t * 2 + z * 20); r = .8 + 1.8 * z
        d.ellipse((x - r, y - r, x + r, y + r), fill=(230, 240, 255, int(255 * A * (.3 + .6 * tw))))
    cx, cy = W * .55, H * .45
    q0 = at(s, t, 0, .2, .6) * (1 - at(s, t, 2, 0, .5))
    if q0 > 0:
        tile(d, cx - 110, cy - 150, 220, 260, 79, "Au", "Gold", GOLD, int(a * q0), 1, INKD)
        label(d, cx, cy + 180, "79 protons · made where?", F("k", 40), GOLD, int(a * q0))
    t2 = ts(s, 2) + .4; tm = t2 + 9.0  # spiral then merge
    if t >= t2:
        if t < tm:
            u = seg(t, t2, tm); R = 380 * (1 - u) ** .8 + 18; ang = 2 + 40 * u ** 1.6
            for sgn in (1, -1):
                x = cx + sgn * R * math.cos(ang); y = cy + sgn * R * .45 * math.sin(ang)
                put(lay, glow((150, 200, 255), 170), x, y, A * .7); put(lay, sphere((210, 230, 255), 34), x, y, A)
            d = ImageDraw.Draw(lay)
            if u < .5: label(d, cx, cy + 300, "two neutron stars", F("k", 40), (180, 210, 255), int(a * min(1, u * 6)))
        else:
            u = seg(t, tm, tm + 6.0)
            put(lay, glow((255, 240, 200), int(200 + 500 * ease(u))), cx, cy, A * (1 - .6 * u))
            for ang, sp, z in SPARKS:
                r = 60 + 700 * sp * ease(u); x = cx + r * math.cos(ang); y = cy + r * .7 * math.sin(ang)
                put(lay, glow(GOLD, 22 + 18 * z), x, y, A * (1 - .5 * u))
            d = ImageDraw.Draw(lay)
            label(d, cx, 230, "KILONOVA · a storm of neutrons", F("k", 44), GOLD, int(a * min(1, u * 4) * (1 - at(s, t, 4, 0, .6))))
    q3 = at(s, t, 3, .3, .6) * (1 - at(s, t, 4, 0, .6))
    if q3 > 0:
        d = ImageDraw.Draw(lay)
        pill(d, cx, 690, "2017 · GW170817 · 130 million light years away", F("k", 36), (180, 210, 255), int(a * q3))
    q4 = at(s, t, 4, .2, .8) * (1 - at(s, t, 5, 0, .5))
    if q4 > 0:
        d = ImageDraw.Draw(lay); put(lay, glow(GOLD, 260), cx, cy, q4 * .5); d = ImageDraw.Draw(lay)
        d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline=GOLD + (int(a * q4),), width=34)
        d.ellipse((cx - 118, cy - 118, cx + 118, cy + 118), outline=(255, 235, 150, int(a * q4 * .6)), width=4)
        label(d, cx, cy + 250, "older than Earth itself", F("k", 44), GOLD, int(a * q4))
    q5 = at(s, t, 5, .2, .6)
    if q5 > 0:
        particle(lay, cx, cy, (110, 220, 255), 46, q5)
        label(ImageDraw.Draw(lay), cx, cy + 160, "NATURE'S TOOL:  THE NEUTRON", F("k", 48), (110, 220, 255), int(a * q5))

FX = {"cosmic": fx_cosmic, "hook": fx_hook, "atom": fx_atom, "table": fx_table, "isotope": fx_isotope, "history": fx_history, "fusion": fx_fusion,
      "blanket": fx_blanket, "reaction": fx_reaction, "yield": fx_yield, "claim": fx_claim, "hurdles": fx_hurdles, "supply": fx_supply}

# ---- chapter header, cards, recap, end card, subtitles --------------------------------------------
def chapter(im, s, t):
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

def card(im, s, t):
    if SC[s].get("fx") == "recap": return
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"]):
        if not tg: continue
        t0 = ts(s, k) + .25; t1 = t_end(s, k) + .3
        p = min(back(seg(t, t0, t0 + .5)), 1 - ease(seg(t, t1, t1 + .35)))
        if p <= .02: continue
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * min(p, 1))
        f = F("k", 46); tw = d.textlength(tg, font=f)
        acc = RED if any(x in tg for x in ("Not ", "No ", "unproven", "only ~10%", "toxic", "Store")) else GOLD
        x0 = 70 - 120 * (1 - min(p, 1)); y0 = 740
        d.rounded_rectangle((x0, y0, x0 + tw + 80, y0 + 92), 22, fill=(6, 12, 18, int(225 * min(p, 1))))
        d.rounded_rectangle((x0, y0, x0 + 12, y0 + 92), 6, fill=acc + (a,))
        d.text((x0 + 44, y0 + 46), tg, font=f, fill=WHITE + (a,), anchor="lm")
        im.paste(lay, (0, 0), lay)

def recap(im, s, t):
    p = ease(seg(t, .4, 1.0)) * (1 - ease(seg(t, L(s) - .5, L(s))))
    if p <= .02: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * p)
    x0, y0 = 70, 230; panel(d, (x0, y0, x0 + 1060, y0 + 500), p)
    for k, (m, e, mv, tg) in enumerate(SC[s]["s"][:5]):
        q = ease(seg(t, ts(s, k) + .2, ts(s, k) + .7))
        if q <= .02: continue
        y = y0 + 70 + k * 88; aa = int(a * q)
        d.ellipse((x0 + 40, y - 30, x0 + 100, y + 30), fill=GOLD + (aa,))
        d.text((x0 + 70, y), str(k + 1), font=F("k", 34), fill=INKD + (aa,), anchor="mm")
        d.text((x0 + 130, y), tg, font=F("k", 40), fill=WHITE + (aa,), anchor="lm")
    im.paste(lay, (0, 0), lay)
    if t >= ts(s, 5):
        q = back(seg(t, ts(s, 5), ts(s, 5) + .5)); d = ImageDraw.Draw(im)
        bw, bh = 480 * q, 112 * q; cx, cy = W - 380, 360
        if q > 0: d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], int(30 * q), fill=(230, 33, 23))
        if q > .8:
            d.text((cx, cy), "SUBSCRIBE", font=F("k", 56), fill=WHITE, anchor="mm")
            d.text((cx, cy + 110), "calcsouq.com", font=F("b", 36), fill=GOLD, anchor="mm")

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
    if bg == ["proc"]: return backdrop(t), True
    if len(bg) == 1: return grade(cam(bg[0], seg(t, 0, dur), mvA)), False
    mid = ts(s, SWITCH[s]) if s in SWITCH else dur * .5
    A = grade(cam(bg[0], seg(t, 0, mid + .9), mvA)); pq = seg(t, mid - .7, mid + .3)
    if pq <= 0: return A, False
    B = backdrop(t) if bg[1] == "proc" else grade(cam(bg[1], seg(t, mid - .7, dur), mvB))
    return (Image.blend(A, B, ease(pq)) if pq < 1 else B), bg[1] == "proc" and pq > .5

def frame(s, t):
    i = ORDER.index(s); dur = L(s)
    im, proc = background(s, t)
    if i == 0 and t < .8: im = Image.blend(Image.new("RGB", (W, H)), im, ease(t / .8))
    if t > dur - .35 and i < len(ORDER) - 1: im = Image.blend(im, Image.new("RGB", (W, H)), ease(seg(t, dur - .35, dur)) * .7)
    if i > 0 and t < .35: im = Image.blend(Image.new("RGB", (W, H)), im, .3 + .7 * ease(t / .35))
    im = im.convert("RGB")
    if not CLEAN: chapter(im, s, t)
    fx = SC[s].get("fx")
    if fx in FX:
        p = ease(seg(t, .6, 1.3)) * (1 - ease(seg(t, L(s) - .5, L(s))))
        if p > .02:
            lay = layer(); d = ImageDraw.Draw(lay); FX[fx](lay, d, s, t, int(255 * p), p); im.paste(lay, (0, 0), lay)
    if fx == "recap": recap(im, s, t)
    if CLEAN: return im
    card(im, s, t); subtitle(im, s, t)
    d = ImageDraw.Draw(im); d.text((W - 60, 1062), "CalcSouq", font=F("b", 22), fill=(220, 220, 225), anchor="rm")
    return im

def render(s, out_dir="/tmp/ythg"):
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
