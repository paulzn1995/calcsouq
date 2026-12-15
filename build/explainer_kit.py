"""CalcSouq explainer kit: reusable pieces for simple, character-led Malayalam explainer reels (1080x1920).

What it gives an episode script:
  * the CalcSouq host: original 2D character, mouth synced to the narration's word timings, blinks, gestures (POSES)
  * D2: a 2x-supersampled drawing wrapper (smooth shapes), plus helpers: card, pop, arrow, pill, along, icons
  * speech-bubble captions in short chunks, headline + progress bar, light background, built-in end scene ("end")
  * render / segment joining / narration gaps for the ElevenLabs composition, and a click-bait cover template

An episode script (see build/explainers/PLAYBOOK.md and build/reel_temple_simple.py for a full example):
    import sys, explainer_kit as K
    K.setup("youtube/reels/<date>-<slug>")           # folder with scenes.json, audio.json, words.json
    def dg_locks(d, s, t, k, u): ...                  # one function per diagram name used in scenes.json
    K.DG.update(locks=dg_locks)
    def cover_art(d): ...                             # middle band of the cover (y 680-1000)
    K.main(sys.argv[1:], cover_art)
CLI: python3 reel_<slug>.py R1 R2 ... | --frame R3 5 out.png | --cover out.jpg | --segments | --gaps
scenes.json: {"R1": {"head": "...", "d": "diagram name", "poses": ["explain", ...], "s": ["sentence", ...]}, ...,
              "_cover": {"l1": "...", "l2": "...", "sub": "..."}}  (the last scene should use d = "end")
"""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
INK = (24, 32, 52); SOFT = (92, 104, 126); GOLD = (232, 176, 40); GOLD2 = (255, 214, 102); RED = (226, 64, 64); BLUE = (52, 120, 220)
TEAL = (30, 150, 160); SKIN = (194, 136, 96); SKIN2 = (170, 112, 76); HAIR = (28, 24, 26); GREEN = (40, 170, 100); WATER = (70, 150, 220)
GREY = (150, 160, 175); WHITE = (255, 255, 255); ORANGE = (240, 140, 40)
FOLDER = None; SC = {}; AUDIO = {}; WORDS = {}; ORDER = []; COVER = {}
PAD = 1.6          # breathing room after each scene (seconds)
TOTAL = None       # set to the music length to make the video end exactly with a music bed; None = no music

def setup(folder, pad=1.6, total=None):
    global FOLDER, SC, AUDIO, WORDS, ORDER, COVER, PAD, TOTAL, _CH
    FOLDER = folder if os.path.isabs(folder) else os.path.join(HERE, folder)
    raw = json.load(open(os.path.join(FOLDER, "scenes.json"))); COVER = raw.pop("_cover", {})
    SC = raw; ORDER = list(SC.keys()); PAD = pad; TOTAL = total; _CH = {}
    if os.path.exists(os.path.join(FOLDER, "audio.json")): AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
    if os.path.exists(os.path.join(FOLDER, "words.json")): WORDS = json.load(open(os.path.join(FOLDER, "words.json")))

_MF = {}
def MF(s):
    s = int(s)
    if s not in _MF: _MF[s] = ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), s, layout_engine=ImageFont.Layout.RAQM)
    return _MF[s]
def A(c, a): return c + (max(0, min(255, int(a))),)
def L(s):
    if TOTAL and s == ORDER[-1]: return TOTAL - sum(round((AUDIO[x] + PAD) * FPS) / FPS for x in ORDER[:-1])
    return AUDIO[s] + PAD
def sstart(s, k):
    rows = SC[s]["s"]
    if k >= len(rows): return AUDIO[s]
    i = sum(len(r.split()) for r in rows[:k]); return WORDS[s][i][0] if i < len(WORDS[s]) else AUDIO[s]
def sent_at(s, t):
    for k in range(len(SC[s]["s"]) - 1, -1, -1):
        if t >= sstart(s, k) - .05: return k
    return 0
def sprog(s, t):
    k = sent_at(s, t); t0 = sstart(s, k); t1 = sstart(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s)
    return k, seg(t, t0, t1), t - t0
def ts(s, k): return sstart(s, k)  # time when sentence k of scene s starts

class D2:
    """ImageDraw wrapper that draws at 2x for smooth edges; coordinates are given at 1x."""
    def __init__(self, img, S=2): self.d = ImageDraw.Draw(img); self.S = S
    def _b(self, x0, y0, x1, y1): S = self.S; return (x0 * S, y0 * S, x1 * S, y1 * S)
    def ell(self, cx, cy, rx, ry, fill=None, outline=None, width=0):
        self.d.ellipse(self._b(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=outline, width=int(width * self.S))
    def rect(self, x0, y0, x1, y1, fill=None, r=0, outline=None, width=0):
        if r: self.d.rounded_rectangle(self._b(x0, y0, x1, y1), int(r * self.S), fill=fill, outline=outline, width=int(width * self.S))
        else: self.d.rectangle(self._b(x0, y0, x1, y1), fill=fill, outline=outline, width=int(width * self.S))
    def line(self, pts, fill, width, joint="curve"):
        self.d.line([(x * self.S, y * self.S) for x, y in pts], fill=fill, width=int(width * self.S), joint=joint)
        r = width / 2
        for x, y in (pts[0], pts[-1]): self.ell(x, y, r, r, fill=fill)
    def poly(self, pts, fill=None, outline=None, width=0):
        self.d.polygon([(x * self.S, y * self.S) for x, y in pts], fill=fill, outline=outline, width=int(width * self.S))
    def arc(self, cx, cy, rx, ry, a0, a1, fill, width):
        self.d.arc(self._b(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill, width=int(width * self.S))
    def pie(self, cx, cy, r, a0, a1, fill): self.d.pieslice(self._b(cx - r, cy - r, cx + r, cy + r), a0, a1, fill=fill)
    def chord(self, x0, y0, x1, y1, a0, a1, fill): self.d.chord(self._b(x0, y0, x1, y1), a0, a1, fill=fill)
    def text(self, x, y, s, size, fill, anchor="mm", ml=True, kind="k", stroke=0, sfill=None):
        f = MF(size * self.S) if ml else F(kind, int(size * self.S))
        self.d.text((x * self.S, y * self.S), s, font=f, fill=fill, anchor=anchor, stroke_width=int(stroke * self.S), stroke_fill=sfill)
    def tlen(self, s, size, ml=True, kind="k"):
        f = MF(size * self.S) if ml else F(kind, int(size * self.S)); return self.d.textlength(s, font=f) / self.S

# ---------------------------------------------------------------- helpers for diagrams ------------------------------
def pop(t, t0, dur=.45): return back(seg(t, t0, t0 + dur))
def fade(t, t0, dur=.5): return ease(seg(t, t0, t0 + dur))
def card(d, x0, y0, x1, y1, a=255, fill=WHITE):
    d.rect(x0 + 6, y0 + 10, x1 + 6, y1 + 10, fill=A((0, 0, 0), a * .08), r=34); d.rect(x0, y0, x1, y1, fill=A(fill, a), r=34)
def pill(d, x, y, txt, size=44, bg=INK, fg=WHITE, a=255, ml=True):
    w = d.tlen(txt, size, ml) + 60; d.rect(x - w / 2, y - size * .95, x + w / 2, y + size * .95, fill=A(bg, a), r=size); d.text(x, y + (3 if ml else 0), txt, size, A(fg, a), ml=ml)
def arrow(d, p0, p1, col=RED, w=12, a=255, head=None):
    head = head or w * 3.2; ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    q = (p1[0] - math.cos(ang) * head * .8, p1[1] - math.sin(ang) * head * .8); d.line([p0, q], A(col, a), w)
    l = (p1[0] - math.cos(ang - .45) * head, p1[1] - math.sin(ang - .45) * head); r = (p1[0] - math.cos(ang + .45) * head, p1[1] - math.sin(ang + .45) * head)
    d.poly([p1, l, r], fill=A(col, a))
def along(pts, f):
    seglen = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(seglen); x = f * tot
    for i, l in enumerate(seglen):
        if x <= l: q = x / l; return (lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q))
        x -= l
    return pts[-1]
def flow_dots(d, pts, t, n=8, speed=.4, r=11, col=RED):
    for i in range(n): x, y = along(pts, ((t * speed) + i / n) % 1); d.ell(x, y, r, r, fill=col)
def counter(t, t0, t1, v0, v1): return lerp(v0, v1, ease(seg(t, t0, t1)))
def person(d, x, y, s=1.0, col=BLUE, a=255):
    d.ell(x, y - 18 * s, 10 * s, 10 * s, fill=A(col, a)); d.rect(x - 11 * s, y - 6 * s, x + 11 * s, y + 22 * s, fill=A(col, a), r=8 * s)
def check(d, x, y, s=1.0, col=GREEN, a=255): d.line([(x - 34 * s, y), (x - 8 * s, y + 28 * s), (x + 36 * s, y - 30 * s)], A(col, a), 14 * s)
def cross(d, x, y, s=1.0, col=RED, a=255):
    d.line([(x - 30 * s, y - 30 * s), (x + 30 * s, y + 30 * s)], A(col, a), 14 * s); d.line([(x + 30 * s, y - 30 * s), (x - 30 * s, y + 30 * s)], A(col, a), 14 * s)
def gear(d, x, y, r, ang, col=GREY):
    for i in range(8):
        a = ang + i * math.pi / 4; d.ell(x + math.cos(a) * r, y + math.sin(a) * r, r * .28, r * .28, fill=col)
    d.ell(x, y, r * .95, r * .95, fill=col); d.ell(x, y, r * .35, r * .35, fill=(240, 244, 248))
def waves(d, x0, x1, y, t, col=WATER, amp=8, a=255):
    pts = [(x, y + math.sin(x / 40 + t * 3) * amp) for x in range(int(x0), int(x1) + 1, 12)]; d.line(pts, A(col, a), 6)
def star(d, x, y, r, col=GOLD):
    d.poly([(x, y - r * 2), (x + r * .5, y - r * .5), (x + r * 2, y), (x + r * .5, y + r * .5), (x, y + r * 2), (x - r * .5, y + r * .5), (x - r * 2, y), (x - r * .5, y - r * .5)], fill=col)
def wrap_text(d, txt, size, maxw, ml=True):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        tt = (cur + " " + w).strip()
        if d.tlen(tt, size, ml) <= maxw or not cur: cur = tt
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------------------------------------------------------------- host character -----------------------------------
CW, CH = 560, 800
SH_L, SH_R = (150, 505), (410, 505)
POSES = {  # (left hand target, right hand target) in sprite coords; left = viewer's left
 "rest": ((118, 720), (442, 720)), "point_self": ((112, 262), (442, 720)), "explain": ((96, 585), (466, 585)),
 "point_up": ((118, 720), (520, 330)), "point_left": ((40, 380), (442, 720)), "think": ((300, 640), (330, 420)),
 "shrug": ((70, 470), (490, 470)), "wave": ((118, 720), (505, 300)), "surprise": ((110, 430), (450, 430)),
 "count": ((118, 720), (470, 360)), "both_up": ((70, 300), (490, 300)),
}
def ik(S, T, a=128, b=124, out=-1):
    dx, dy = T[0] - S[0], T[1] - S[1]; d = max(min(math.hypot(dx, dy), a + b - 2), 20)
    base = math.atan2(dy, dx); c = (a * a + d * d - b * b) / (2 * a * d); c = max(-1, min(1, c))
    ang = base + out * math.acos(c); E = (S[0] + a * math.cos(ang), S[1] + a * math.sin(ang))
    Tn = (S[0] + d * math.cos(base), S[1] + d * math.sin(base)); return E, Tn

def host_sprite(t, pose_a, pose_b, mix, talk, blink, brow, mouthO=0.0, shirt=TEAL, accessory=None):
    im = Image.new("RGBA", (CW * 2, CH * 2), (0, 0, 0, 0)); d = D2(im)
    bob = math.sin(t * 2.1) * 4; hy = 300 + bob; nod = math.sin(t * 9.0) * 3 * talk
    pa, pb = POSES[pose_a], POSES[pose_b]
    LH = (lerp(pa[0][0], pb[0][0], mix), lerp(pa[0][1], pb[0][1], mix)); RH = (lerp(pa[1][0], pb[1][0], mix), lerp(pa[1][1], pb[1][1], mix))
    if pose_b == "wave" and mix > .5: RH = (RH[0] + math.sin(t * 9) * 26, RH[1])
    if pose_b in ("explain", "shrug"): LH = (LH[0], LH[1] + math.sin(t * 3) * 8); RH = (RH[0], RH[1] - math.sin(t * 3) * 8)
    d.rect(118, 470 + bob * .5, 442, 860, fill=shirt, r=90)
    d.poly([(240, 470 + bob * .5), (280, 540 + bob * .5), (320, 470 + bob * .5)], fill=(240, 246, 248))
    d.rect(250, 400 + bob, 310, 480 + bob * .5, fill=SKIN2, r=20)
    def arm(Sh, T, out):
        S = (Sh[0], Sh[1] + bob * .5); E, Tn = ik(S, T, out=out)
        d.line([S, E], shirt, 52); d.line([E, Tn], SKIN, 38); d.ell(Tn[0], Tn[1], 27, 27, fill=SKIN)
    front = []
    for Sh, T, out in ((SH_L, LH, 1), (SH_R, RH, -1)):
        if T[1] < 470: front.append((Sh, T, out))
        else: arm(Sh, T, out)
    d.ell(160, hy + 10 + nod, 26, 36, fill=SKIN2); d.ell(400, hy + 10 + nod, 26, 36, fill=SKIN2)
    d.ell(280, hy + nod, 122, 140, fill=SKIN)
    d.chord(152, hy - 150 + nod, 408, hy + 40 + nod, 180, 360, fill=HAIR)
    for i, x in enumerate((180, 225, 270, 315, 360)): d.ell(x, hy - 88 + nod + (i % 2) * 6, 34, 26, fill=HAIR)
    d.rect(152, hy - 60 + nod, 172, hy + 10 + nod, fill=HAIR, r=8); d.rect(388, hy - 60 + nod, 408, hy + 10 + nod, fill=HAIR, r=8)
    ey = hy + 2 + nod; open_ = max(.08, 1 - blink)
    for ex in (235, 325):
        d.ell(ex, ey, 24, 21 * open_, fill=WHITE)
        if open_ > .3: d.ell(ex + 3, ey + 2, 11, 11 * min(1, open_ * 1.2), fill=(20, 20, 26)); d.ell(ex + 7, ey - 3, 4, 4, fill=WHITE)
    by = ey - 40 - brow * 14
    d.line([(212, by + 4), (256, by - 4)], HAIR, 9); d.line([(304, by - 4), (348, by + 4)], HAIR, 9)
    d.line([(282, ey + 18), (272, ey + 52), (290, ey + 56)], SKIN2, 7)
    my = ey + 92
    if mouthO > .05: r = 14 + 10 * mouthO; d.ell(280, my + 4, r * .8, r, fill=(110, 30, 40))
    elif talk > .05:
        o = 6 + 30 * talk; d.ell(280, my + o * .35, 34, o * .6 + 4, fill=(110, 30, 40)); d.ell(280, my + o * .55 + 4, 20, o * .25 + 2, fill=(222, 92, 100))
    else: d.arc(280, my - 8, 34, 20, 20, 160, (110, 30, 40), 7)
    d.poly([(236, my - 20), (280, my - 30), (324, my - 20), (316, my - 8), (280, my - 16), (244, my - 8)], fill=HAIR)
    if accessory: accessory(d, hy + nod)
    for Sh, T, out in front: arm(Sh, T, out)
    return im.resize((CW, CH), Image.LANCZOS)

def talk_amount(s, t):
    for a, b in WORDS.get(s, []):
        if a - .02 <= t <= b + .02:
            q = (t - a) / max(b - a, .05); return .35 + .65 * abs(math.sin(q * math.pi * max(1, round((b - a) * 6))))
    return 0.0
def blink_amount(t):
    p = (t + .7) % 3.4
    return max(0, 1 - abs(p - .08) / .08) if p < .16 else 0.0
def host(s, t):
    k = sent_at(s, t); poses = SC[s].get("poses") or ["explain"]; pb = poses[min(k, len(poses) - 1)]
    if k > 0: pa = poses[min(k - 1, len(poses) - 1)]
    else:
        i = ORDER.index(s); prev = SC[ORDER[i - 1]].get("poses") or ["explain"] if i else ["rest"]; pa = prev[-1]
    mix = ease(seg(t, sstart(s, k) - .1, sstart(s, k) + .45))
    brow = .9 if pb == "surprise" else (.4 if pb == "shrug" else 0)
    return host_sprite(t + ORDER.index(s) * 7.3, pa, pb, mix, talk_amount(s, t), blink_amount(t), brow)

# ---------------------------------------------------------------- built-in end scene ------------------------------
def dg_end(d, s, t, k, u):
    """Comment prompt, then FOLLOW / SUBSCRIBE / website. Use as the last scene's diagram."""
    if k == 0 and len(SC[s]["s"]) > 1:
        q = pop(t, .3); card(d, 100, 160, 900, 560, 255 * min(q, 1))
        if q > .5:
            lines = wrap_text(d, SC[s].get("ask", "നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നോ?"), 54, 720)
            for i, ln in enumerate(lines[:3]): d.text(500, 300 + i * 80 - (len(lines) - 1) * 40, ln, 54, INK)
            d.text(500, 500, "കമന്റിൽ പറയൂ", 44, BLUE)
    else:
        t1 = t - (sstart(s, 1) if len(SC[s]["s"]) > 1 else 0)
        rows = (("FOLLOW", "Instagram · @calcsouq", (176, 46, 156), .2), ("SUBSCRIBE", "YouTube · CalcSouq", (220, 30, 30), 1.2))
        for i, (big, small, col, t0) in enumerate(rows):
            q = pop(t1, t0); y = 170 + i * 220
            if q <= .02: continue
            w = 340 * min(q, 1.05); d.rect(500 - w, y - 90, 500 + w, y + 90, fill=col, r=50)
            if q > .85: d.text(500, y - 18, big, 64, WHITE, ml=False); d.text(500, y + 46, small, 32, (255, 235, 245), ml=False, kind="b")
        q = pop(t1, 2.2)
        if q > .02:
            w = 300 * min(q, 1.05); d.rect(500 - w, 560, 500 + w, 680, fill=INK, r=40)
            if q > .85: d.text(500, 620, "www.calcsouq.com", 48, GOLD2, ml=False)
DG = {"end": dg_end}

# ---------------------------------------------------------------- captions, layout --------------------------------------
PX, PY, PW, PH = 40, 250, 1000, 720
def chunks(s):
    out, wi = [], 0
    for sent in SC[s]["s"]:
        words = sent.split(); cur = []; cstart = wi
        for j, w in enumerate(words):
            cur.append(w); end_here = w.endswith((".", "?", ",", "!")) and len(" ".join(cur)) > 18
            if len(" ".join(cur)) >= 44 or end_here or j == len(words) - 1:
                out.append((" ".join(cur), WORDS[s][cstart][0] if cstart < len(WORDS[s]) else 0)); cur = []; cstart = wi + j + 1
        wi += len(words)
    merged = []
    for txt, st in out:
        if merged and len(txt) < 18 and len(merged[-1][0]) + len(txt) < 72: merged[-1] = (merged[-1][0] + " " + txt, merged[-1][1])
        else: merged.append((txt, st))
    return merged
_CH = {}
def bubble(im, s, t):
    if s not in _CH: _CH[s] = chunks(s)
    cur = None
    for i, (txt, st) in enumerate(_CH[s]):
        if t >= st - .08: cur = (i, txt, st)
    if cur is None: return
    i, txt, st = cur; p = back(seg(t, st - .08, st + .22))
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = D2(lay)
    x0, y0, x1 = 430, 1040, 950; f = 48; lines = wrap_text(d, txt, f, x1 - x0 - 60)
    lh = 66; y1 = y0 + 50 + lh * len(lines); sc = .9 + .1 * min(p, 1.1); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    def S(x, y): return (cx + (x - cx) * sc, cy + (y - cy) * sc)
    a0, a1 = S(x0, y0), S(x1, y1)
    d.rect(a0[0] + 6, a0[1] + 10, a1[0] + 6, a1[1] + 10, fill=(0, 0, 0, 28), r=40)
    d.poly([S(x0 + 30, y1 - 70), S(x0 - 70, y1 + 10), S(x0 + 80, y1 - 20)], fill=WHITE)
    d.rect(a0[0], a0[1], a1[0], a1[1], fill=WHITE, r=40, outline=(220, 226, 236), width=3)
    for j, ln in enumerate(lines): x, y = S(cx, y0 + 25 + lh * j + lh / 2 + 4); d.text(x, y, ln, f * sc, INK)
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay)

_BG = None
def background():
    global _BG
    if _BG is None:
        bg = Image.new("RGB", (W, H)); px = ImageDraw.Draw(bg)
        for y in range(H): q = y / H; px.line((0, y, W, y), fill=(int(lerp(253, 226, q)), int(lerp(248, 236, q)), int(lerp(236, 248, q))))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for (x, y, r, c) in ((120, 420, 190, (255, 220, 150, 60)), (960, 760, 240, (170, 210, 255, 60)), (200, 1500, 260, (190, 230, 210, 50))): od.ellipse((x - r, y - r, x + r, y + r), fill=c)
        ov = ov.filter(ImageFilter.GaussianBlur(60)); bg.paste(ov, (0, 0), ov); _BG = bg
    return _BG.copy()

def headline(im, s, t):
    d = ImageDraw.Draw(im); p = ease(seg(t, .05, .5)) * (1 - ease(seg(t, L(s) - .3, L(s))))
    txt = SC[s]["head"]; f = MF(64)
    while d.textlength(txt, font=f) > 980: f = MF(f.size - 4)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((W / 2, 178 - 20 * (1 - p)), txt, font=f, fill=A(INK, 255 * p), anchor="mm"); im.paste(lay, (0, 0), lay)
    tot = sum(L(x) for x in ORDER); done = sum(L(x) for x in ORDER[:ORDER.index(s)]) + t
    d.rounded_rectangle((60, 86, W - 60, 96), 5, fill=(214, 220, 230)); d.rounded_rectangle((60, 86, 60 + (W - 120) * done / tot, 96), 5, fill=GOLD)
    d.text((60, 122), "CalcSouq · ലളിതമായി", font=MF(30), fill=SOFT, anchor="lm"); d.text((W - 60, 122), "@calcsouq · calcsouq.com", font=F("b", 26), fill=SOFT, anchor="rm")

def frame(s, t):
    im = background(); headline(im, s, t); k, u, _ = sprog(s, t)
    pan = Image.new("RGBA", (PW * 2, PH * 2), (0, 0, 0, 0)); DG[SC[s]["d"]](D2(pan), s, t, k, u)
    pan = pan.resize((PW, PH), Image.LANCZOS)
    fd = ease(seg(t, 0, .35)) * ((1 - ease(seg(t, L(s) - .3, L(s)))) if s != ORDER[-1] else 1)
    if fd < 1: pan.putalpha(pan.getchannel("A").point(lambda v: int(v * fd)))
    im.paste(pan, (PX, PY), pan)
    hs = host(s, t); hy = 1060
    if s == ORDER[0]: q = back(seg(t, 0, .6)); hy = int(1060 + (1 - min(q, 1)) * 500)
    hs2 = hs.resize((int(CW * .86), int(CH * .86)), Image.LANCZOS); im.paste(hs2, (-20, hy), hs2)
    bubble(im, s, t)
    return im

def render(s, out_dir):
    os.makedirs(out_dir, exist_ok=True); out = f"{out_dir}/{s}.mp4"; tmp = f"{out_dir}/{s}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = round(L(s) * FPS)
    for i in range(n): p.stdin.write(frame(s, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, n / FPS, flush=True)

def segments(tmp, dest):
    """Join rendered scenes into two segment files (first half / second half) for the ElevenLabs composition."""
    os.makedirs(dest, exist_ok=True); half = (len(ORDER) + 1) // 2
    for name, part in (("segA", ORDER[:half]), ("segB", ORDER[half:])):
        lst = os.path.join(tmp, f"{name}.txt"); open(lst, "w").write("".join(f"file {s}.mp4\n" for s in part))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(dest, f"{name}.mp4")], check=True, cwd=tmp)
        print(name, part)

def gaps():
    """gap_before for each narration clip in the composition (clip i starts when scene i starts)."""
    out = {}
    for i, s in enumerate(ORDER):
        out[s] = 0.0 if i == 0 else round(round(L(ORDER[i - 1]) * FPS) / FPS - AUDIO[ORDER[i - 1]], 3)
    print(json.dumps(out)); return out

def cover(path, art=None):
    """Click-bait cover: red banner with the hook (l1 white, l2 gold), subline, a middle art band, the host reacting.
    Key content stays inside the centre 4:5 crop (y 285-1635) so the grid thumbnail shows it."""
    c = COVER; im = background()
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = D2(lay)
    d.rect(60, 300, 1020, 570, fill=(226, 46, 46), r=50)
    for txt, y, col in ((c.get("l1", ""), 385, WHITE), (c.get("l2", ""), 495, GOLD2)):
        size = 100
        while d.tlen(txt, size) > 900: size -= 4
        d.text(540, y, txt, size, col)
    d.text(540, 640, c.get("sub", ""), 46, INK)
    if art: art(d)
    d.rect(250, 1020, 830, 1100, fill=INK, r=40); d.text(540, 1061, "ലളിതമായി മനസ്സിലാക്കാം", 44, WHITE)
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay)
    hs = host_sprite(2.1, c.get("pose", "point_up"), c.get("pose", "point_up"), 1.0, 0, 0, 1.0, mouthO=.95)
    big = hs.resize((int(CW * 1.05), int(CH * 1.05)), Image.LANCZOS); im.paste(big, (int(W / 2 - CW * 1.05 / 2) - 60, 1090), big)
    q = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); qd = D2(q); qd.text(920, 1300, "?", 150, RED, ml=False); qd.text(140, 1330, "!", 140, RED, ml=False)
    q = q.resize((W, H), Image.LANCZOS); im.paste(q, (0, 0), q)
    im.save(path, quality=92); print(path)

def main(argv, art=None, tmp=None):
    tmp = tmp or f"/tmp/ex_{os.path.basename(FOLDER)}"
    slug = os.path.basename(FOLDER)
    if argv and argv[0] == "--frame": frame(argv[1], float(argv[2])).save(argv[3])
    elif argv and argv[0] == "--cover": cover(argv[1], art)
    elif argv and argv[0] == "--segments": segments(tmp, os.path.join(HERE, "static/media/yt", slug))
    elif argv and argv[0] == "--gaps": gaps()
    elif argv and argv[0] == "--sheet":  # quick contact sheet of 3 frames per scene for checking
        ims = []
        for s in ORDER:
            for f in (.15, .5, .85): ims.append(frame(s, L(s) * f).resize((216, 384)))
        cols = 9; sh = Image.new("RGB", (216 * cols, 384 * ((len(ims) + cols - 1) // cols)), "white")
        for i, x in enumerate(ims): sh.paste(x, ((i % cols) * 216, (i // cols) * 384))
        sh.save(argv[1], quality=85); print(argv[1])
    else:
        for s in argv: render(s, tmp)

# ---------------------------------------------------------------- realistic photo cover (Paulson, 12 Dec 2026) ----------
def photo_cover(path, img_path, l1, l2, sub, focus=(.5, .5), ring=None, ring_r=90, zoom=1.0, tag="ലളിതമായി മനസ്സിലാക്കാം", adir=(1, -1)):
    """Cover built on a realistic photo-style still (never a cartoon): blurred photo background, big square photo crop
    around `focus` (fractions of the image), optional gold ring + arrow on `ring` (fractions), red hook banner, subline.
    Key content sits in the centre 4:5 crop (y 285-1635)."""
    src = Image.open(img_path).convert("RGB")
    bg = src.resize((W // 8, int(W // 8 * src.height / src.width))).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    sc = max(W / bg.width, H / bg.height); bg = src.resize((int(src.width * sc), int(src.height * sc))).filter(ImageFilter.GaussianBlur(28))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    im = Image.blend(bg, Image.new("RGB", (W, H), (6, 8, 12)), .55)
    side = int(min(src.width, src.height) / zoom); cx, cy = focus[0] * src.width, focus[1] * src.height
    x0 = int(min(max(cx - side / 2, 0), src.width - side)); y0 = int(min(max(cy - side / 2, 0), src.height - side))
    sq = src.crop((x0, y0, x0 + side, y0 + side)).resize((1000, 1000), Image.LANCZOS)
    from PIL import ImageEnhance
    sq = ImageEnhance.Contrast(ImageEnhance.Brightness(sq).enhance(1.12)).enhance(1.08)
    m = Image.new("L", sq.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 999, 999), 46, fill=255)
    im.paste(sq, (40, 620), m)
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = D2(lay)
    d.rect(40, 620, 1040, 1620, outline=(255, 214, 102, 255), r=46, width=6)
    if ring:
        rx = 40 + (ring[0] * src.width - x0) / side * 1000; ry = 620 + (ring[1] * src.height - y0) / side * 1000
        d.ell(rx, ry, ring_r, ring_r, outline=GOLD2 + (255,), width=12)
        L_ = ring_r * 1.9 + 120; arrow(d, (rx + adir[0] * L_, ry + adir[1] * L_), (rx + adir[0] * ring_r * .95 / max(math.hypot(*adir) / 1.19, 1e-6), ry + adir[1] * ring_r * .95 / max(math.hypot(*adir) / 1.19, 1e-6)), (255, 220, 40), 18)
    d.rect(40, 280, 1040, 560, fill=(226, 46, 46), r=46)
    for txt, y, col in ((l1, 362, WHITE), (l2, 475, GOLD2)):
        size = 104
        while d.tlen(txt, size) > 920: size -= 4
        d.text(540, y, txt, size, col)
    d.text(540, 1690, sub, 50, WHITE, stroke=3, sfill=(0, 0, 0, 200))
    d.rect(250, 1745, 830, 1825, fill=GOLD2 + (255,), r=40); d.text(540, 1786, tag, 42, INK)
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay); im.save(path, quality=92); print(path)
