"""Simple animated explainer reel (1080x1920): "Temple device, explained simply" (Malayalam).
An original 2D host character (talking mouth synced to the narration's word timings, blinks, gestures, the gold
Temple pebble on his own head) explains with simple animated drawings, one idea at a time, in everyday words.
Captions appear in his speech bubble in short chunks. Narration and music are mixed in the ElevenLabs composition.
Usage: python3 reel_temple_simple.py T1 T2 ... | --frame T4 6 out.png | --cover out.jpg
"""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import F, seg, ease, back, lerp
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/reels/2026-12-12-temple-simple")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
WORDS = json.load(open(os.path.join(FOLDER, "words.json")))  # scene -> [[start, end], ...] one per spoken word
ORDER = list(SC.keys())
PAD = 1.8  # breathing room after each scene so the animation can finish (Paulson: proper pacing)
TOTAL = 120.0  # matches the 120 s music bed, so the composition ends with the video
INK = (24, 32, 52); SOFT = (92, 104, 126); GOLD = (232, 176, 40); GOLD2 = (255, 214, 102); RED = (226, 64, 64); BLUE = (52, 120, 220)
TEAL = (30, 150, 160); SKIN = (194, 136, 96); SKIN2 = (170, 112, 76); HAIR = (28, 24, 26); PINK = (244, 150, 170); GREEN = (40, 170, 100)
CREAM = (250, 246, 238)
_MF = {}
def MF(s):
    s = int(s)
    if s not in _MF: _MF[s] = ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), s, layout_engine=ImageFont.Layout.RAQM)
    return _MF[s]
def L(s):
    if s == ORDER[-1]: return TOTAL - sum(round((AUDIO[x] + PAD) * FPS) / FPS for x in ORDER[:-1])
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
    def pie(self, cx, cy, r, a0, a1, fill):
        self.d.pieslice(self._b(cx - r, cy - r, cx + r, cy + r), a0, a1, fill=fill)
    def text(self, x, y, s, size, fill, anchor="mm", ml=True, kind="k", stroke=0, sfill=None):
        f = MF(size * self.S) if ml else F(kind, int(size * self.S))
        self.d.text((x * self.S, y * self.S), s, font=f, fill=fill, anchor=anchor, stroke_width=int(stroke * self.S), stroke_fill=sfill)
    def tlen(self, s, size, ml=True, kind="k"):
        f = MF(size * self.S) if ml else F(kind, int(size * self.S)); return self.d.textlength(s, font=f) / self.S

def A(c, a): return c + (max(0, min(255, int(a))),)

# ---------------------------------------------------------------- host character -----------------------------------
CW, CH = 560, 800
SH_L, SH_R = (150, 505), (410, 505)
POSES = {  # (left hand target, right hand target) in sprite coords; left = viewer's left
 "rest": ((118, 720), (442, 720)), "point_self": ((112, 262), (442, 720)), "point_head": ((112, 262), (442, 720)),
 "explain": ((96, 585), (466, 585)), "point_up": ((118, 720), (520, 330)), "torch": ((118, 720), (520, 330)),
 "think": ((300, 640), (330, 420)), "shrug": ((70, 470), (490, 470)), "wave": ((118, 720), (505, 300)),
 "surprise": ((110, 430), (450, 430)),
}
def ik(S, T, a=128, b=124, out=-1):
    dx, dy = T[0] - S[0], T[1] - S[1]; d = max(min(math.hypot(dx, dy), a + b - 2), 20)
    base = math.atan2(dy, dx); c = (a * a + d * d - b * b) / (2 * a * d); c = max(-1, min(1, c))
    ang = base + out * math.acos(c); E = (S[0] + a * math.cos(ang), S[1] + a * math.sin(ang))
    Tn = (S[0] + d * math.cos(base), S[1] + d * math.sin(base)); return E, Tn

def host_sprite(t, pose_a, pose_b, mix, talk, blink, brow, glow, mouthO=0.0, pebble=True):
    im = Image.new("RGBA", (CW * 2, CH * 2), (0, 0, 0, 0)); d = D2(im)
    bob = math.sin(t * 2.1) * 4; hy = 300 + bob; nod = math.sin(t * 9.0) * 3 * talk
    pa, pb = POSES[pose_a], POSES[pose_b]
    LH = (lerp(pa[0][0], pb[0][0], mix), lerp(pa[0][1], pb[0][1], mix)); RH = (lerp(pa[1][0], pb[1][0], mix), lerp(pa[1][1], pb[1][1], mix))
    if pose_b == "wave" and mix > .5: RH = (RH[0] + math.sin(t * 9) * 26, RH[1])
    if pose_b in ("explain", "shrug"): LH = (LH[0], LH[1] + math.sin(t * 3) * 8); RH = (RH[0], RH[1] - math.sin(t * 3) * 8)
    # body
    d.rect(118, 470 + bob * .5, 442, 860, fill=TEAL, r=90)
    d.poly([(240, 470 + bob * .5), (280, 540 + bob * .5), (320, 470 + bob * .5)], fill=(240, 246, 248))
    d.rect(250, 400 + bob, 310, 480 + bob * .5, fill=SKIN2, r=20)
    # arms (drawn behind hands, in front of body)
    def arm(Sh, T, out):
        S = (Sh[0], Sh[1] + bob * .5); E, Tn = ik(S, T, out=out)
        d.line([S, E], TEAL, 52); d.line([E, Tn], SKIN, 38); d.ell(Tn[0], Tn[1], 27, 27, fill=SKIN)
        return Tn
    arms_front = []
    for Sh, T, out in ((SH_L, LH, 1), (SH_R, RH, -1)):
        if T[1] < 470: arms_front.append((Sh, T, out))  # raised hands go in front of the face
        else: arm(Sh, T, out)
    # head
    d.ell(160, hy + 10 + nod, 26, 36, fill=SKIN2); d.ell(400, hy + 10 + nod, 26, 36, fill=SKIN2)
    d.ell(280, hy + nod, 122, 140, fill=SKIN)
    d.d.chord(d._b(152, hy - 150 + nod, 408, hy + 40 + nod), 180, 360, fill=HAIR)
    for i, x in enumerate((180, 225, 270, 315, 360)): d.ell(x, hy - 88 + nod + (i % 2) * 6, 34, 26, fill=HAIR)
    d.rect(152, hy - 60 + nod, 172, hy + 10 + nod, fill=HAIR, r=8); d.rect(388, hy - 60 + nod, 408, hy + 10 + nod, fill=HAIR, r=8)
    # eyes
    ey = hy + 2 + nod; open_ = max(.08, 1 - blink)
    for ex in (235, 325):
        d.ell(ex, ey, 24, 21 * open_, fill=(255, 255, 255))
        if open_ > .3: d.ell(ex + 3, ey + 2, 11, 11 * min(1, open_ * 1.2), fill=(20, 20, 26)); d.ell(ex + 7, ey - 3, 4, 4, fill=(255, 255, 255))
    by = ey - 40 - brow * 14
    d.line([(212, by + 4), (256, by - 4)], HAIR, 9); d.line([(304, by - 4), (348, by + 4)], HAIR, 9)
    # nose, moustache, mouth
    d.line([(282, ey + 18), (272, ey + 52), (290, ey + 56)], SKIN2, 7)
    my = ey + 92
    if mouthO > .05:
        r = 14 + 10 * mouthO; d.ell(280, my + 4, r * .8, r, fill=(110, 30, 40))
    elif talk > .05:
        o = 6 + 30 * talk; d.ell(280, my + o * .35, 34, o * .6 + 4, fill=(110, 30, 40)); d.ell(280, my + o * .55 + 4, 20, o * .25 + 2, fill=(222, 92, 100))
    else: d.arc(280, my - 8, 34, 20, 20, 160, (110, 30, 40), 7)
    d.poly([(236, my - 20), (280, my - 30), (324, my - 20), (316, my - 8), (280, my - 16), (244, my - 8)], fill=HAIR)
    # the Temple pebble on his right temple (viewer's left), with a soft glow when it matters
    px, py = 176, hy - 36 + nod
    if not pebble:
        for Sh, T, out in arms_front: arm(Sh, T, out)
        return im.resize((CW, CH), Image.LANCZOS)
    if glow > .02:
        for r, a in ((46, 45), (36, 80)): d.ell(px, py, r, r * .8, fill=A(GOLD2, a * glow))
    d.ell(px, py, 25, 18, fill=(176, 126, 20)); d.ell(px - 2, py - 2, 22, 15, fill=GOLD); d.ell(px - 8, py - 7, 7, 4, fill=(255, 240, 190))
    for Sh, T, out in arms_front: arm(Sh, T, out)
    return im.resize((CW, CH), Image.LANCZOS)

def talk_amount(s, t):
    for a, b in WORDS[s]:
        if a - .02 <= t <= b + .02:
            q = (t - a) / max(b - a, .05); return .35 + .65 * abs(math.sin(q * math.pi * max(1, round((b - a) * 6))))
    return 0.0
def blink_amount(t):
    p = (t + .7) % 3.4
    return max(0, 1 - abs(p - .08) / .08) if p < .16 else 0.0

POSE_BY_SENT = {"T1": ["point_self", "surprise"], "T2": ["explain", "point_head"], "T3": ["explain", "point_up", "point_up"],
                "T4": ["torch", "explain", "point_self"], "T5": ["point_self", "point_up", "think"], "T6": ["point_up", "think"],
                "T7": ["shrug", "explain", "think"], "T8": ["shrug", "wave"]}
def host(s, t):
    k = sent_at(s, t); poses = POSE_BY_SENT[s]; pb = poses[min(k, len(poses) - 1)]
    pa = poses[k - 1] if k > 0 else ("rest" if s == "T1" else POSE_BY_SENT[ORDER[ORDER.index(s) - 1]][-1])
    mix = ease(seg(t, sstart(s, k) - .1, sstart(s, k) + .45))
    brow = .9 if pb in ("surprise",) else (.6 if s == "T5" and k == 0 else (.4 if pb == "shrug" else 0))
    glow = 1.0 if s in ("T1", "T2") or (s == "T4" and k == 2) or (s == "T5" and k == 0) else .25
    mo = .8 if (s == "T1" and k == 1 and t < sstart(s, 1) + .6) else 0
    return host_sprite(t + ORDER.index(s) * 7.3, pa, pb, mix, talk_amount(s, t), blink_amount(t), brow, glow * (.75 + .25 * math.sin(t * 4)), mo)

# ---------------------------------------------------------------- diagrams (panel 1000x720 at x=40,y=250) -----------------
PX, PY, PW, PH = 40, 250, 1000, 720
def pebble(d, x, y, r, t, glow=1):
    for rr, a in ((r * 2.4, 34), (r * 1.8, 60), (r * 1.35, 90)): d.ell(x, y, rr, rr * .8, fill=A(GOLD2, a * glow))
    d.ell(x, y + r * .08, r, r * .72, fill=(170, 120, 20)); d.ell(x - r * .05, y - r * .05, r * .93, r * .64, fill=GOLD)
    hx = x - r * .35 + math.sin(t * 1.6) * r * .25; d.ell(hx, y - r * .3, r * .3, r * .15, fill=(255, 244, 200))
def card(d, x0, y0, x1, y1, a=255, fill=(255, 255, 255)): d.rect(x0 + 6, y0 + 10, x1 + 6, y1 + 10, fill=A((0, 0, 0), a * .08), r=34); d.rect(x0, y0, x1, y1, fill=A(fill, a), r=34)
def pop(t, t0, dur=.45): return back(seg(t, t0, t0 + dur))
def head_profile(d, cx, cy, s=1.0, a=255, skin=SKIN):
    d.ell(cx, cy, 190 * s, 210 * s, fill=A(skin, a)); d.poly([(cx + 170 * s, cy - 20 * s), (cx + 235 * s, cy + 40 * s), (cx + 172 * s, cy + 70 * s)], fill=A(skin, a))
    d.d.chord(d._b(cx - 200 * s, cy - 225 * s, cx + 195 * s, cy + 40 * s), 190, 345, fill=A(HAIR, a))
    d.ell(cx - 20 * s, cy + 20 * s, 34 * s, 50 * s, fill=A(SKIN2, a))  # ear
    d.ell(cx + 120 * s, cy - 20 * s, 16 * s, 12 * s, fill=A((255, 255, 255), a)); d.ell(cx + 126 * s, cy - 18 * s, 7 * s, 7 * s, fill=A((20, 20, 26), a))

def dg_hook(d, s, t, k, u):
    if k == 0:
        q = pop(t, .2); pebble(d, 500, 330, 150 * q, t)
        d.text(500, 610, "?", 150, A(RED, 255 * ease(seg(t, .9, 1.3))), ml=False) if q > .9 else None
    else:
        t1 = t - sstart(s, 1); pebble(d, 500, 300, 150, t)
        q = pop(t1, .3); sw = math.sin(t * 2.4) * 5 * q
        if q > .02:
            d.line([(560, 360), (660, 440 + sw)], (150, 150, 160), 6)
            d.rect(600, 430 + sw, 920, 540 + sw, fill=A(RED, 255 * min(q, 1)), r=26); d.text(760, 486 + sw, "₹85,000", 64 * min(q, 1.1), (255, 255, 255), ml=False)
        q2 = pop(t1, 2.6)
        if q2 > .02: d.text(500, 640, "TEMPLE", 96 * min(q2, 1.1), A(INK, 255 * min(q2, 1)), ml=False)

def dg_name(d, s, t, k, u):
    if k == 0:
        q = pop(t, .2); card(d, 120, 160, 880, 560, 255 * min(q, 1))
        if q > .5:
            # simple office building icon
            d.rect(200, 250, 360, 470, fill=(120, 150, 190), r=10)
            for i in range(3):
                for j in range(4): d.rect(220 + i * 46, 270 + j * 48, 250 + i * 46, 300 + j * 48, fill=(235, 242, 250), r=4)
            d.text(620, 300, "സൊമാറ്റോ സ്ഥാപകൻ", 46, INK); d.text(620, 370, "ദീപീന്ദർ ഗോയൽ", 54, BLUE); d.text(620, 440, "ന്റെ കമ്പനി", 46, INK)
    else:
        t1 = t - sstart(s, 1); head_profile(d, 470, 380, 1.15)
        ex, ey = 470 + 138, 380 - 23; ax, ay = 470 - 23, 380 + 23  # eye, ear
        tx, ty = 470 + 70, 380 - 50
        r = 46 + 8 * math.sin(t * 5); q = ease(seg(t1, 1.2, 1.8))
        d.ell(tx, ty, r, r, outline=A(GOLD, 255 * q), width=8)
        if q > .3: pebble(d, tx, ty, 34, t)
        for (x, y, lab, dx) in ((ex, ey, "കണ്ണ്", 150), (ax, ay, "ചെവി", -190)):
            qq = ease(seg(t1, .2, .7)); d.line([(x, y), (x + dx * .75, y + 140)], A(SOFT, 255 * qq), 5); d.text(x + dx, y + 175, lab, 46, A(INK, 255 * qq))
        q3 = pop(t1, 2.4)
        if q3 > .02:
            d.rect(260, 610, 740, 700, fill=A(GOLD, 255 * min(q3, 1)), r=30); d.text(500, 656, "ചെന്നി = Temple", 52, INK)

def body_outline(d, cx, top, a=255):
    d.ell(cx, top + 110, 105, 115, fill=A((235, 214, 196), a)); d.rect(cx - 150, top + 230, cx + 150, top + 620, fill=A((235, 214, 196), a), r=110)
def blood_path(cx, top):
    return [(cx + 30, top + 380), (cx + 40, top + 300), (cx + 20, top + 230), (cx + 10, top + 170), (cx, top + 110)]
def along(pts, f):
    seglen = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(seglen); x = f * tot
    for i, l in enumerate(seglen):
        if x <= l: q = x / l; return (lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q))
        x -= l
    return pts[-1]
def dg_blood(d, s, t, k, u):
    cx, top = 330, 40; body_outline(d, cx, top)
    beat = .5 + .5 * math.sin(t * 2 * math.pi * 1.2); hr = 46 + 10 * beat
    # brain
    for (dx, dy, r) in ((-40, -10, 46), (10, -30, 50), (50, 0, 42), (0, 25, 44), (-30, 30, 36)): d.ell(cx + dx, top + 100 + dy, r, r * .85, fill=PINK)
    pts = blood_path(cx, top); d.line(pts, (200, 60, 70), 18)
    for i in range(7):
        f = ((t * .45) + i / 7) % 1; x, y = along(pts, f); d.ell(x, y, 13, 13, fill=(232, 40, 50))
    # heart
    hx, hy = cx + 30, top + 400
    d.ell(hx - hr * .45, hy - hr * .2, hr * .55, hr * .55, fill=RED); d.ell(hx + hr * .45, hy - hr * .2, hr * .55, hr * .55, fill=RED)
    d.poly([(hx - hr * .98, hy - hr * .05), (hx + hr * .98, hy - hr * .05), (hx, hy + hr * .95)], fill=RED)
    if k == 0:
        q = pop(t, .4); card(d, 560, 170, 960, 450, 255 * min(q, 1))
        if q > .5: d.text(760, 250, "തലച്ചോറിലേക്കുള്ള", 40, INK); d.text(760, 320, "രക്തയോട്ടം", 60, RED); d.text(760, 395, "അളക്കാൻ", 40, INK)
    elif k == 1:
        t1 = t - sstart(s, 1)
        for i, (lab, frac, col, y, t0) in enumerate((("ഭാരം", .02, SOFT, 190, .3), ("ഓക്സിജൻ", .20, BLUE, 470, 4.6))):
            q = ease(seg(t1, t0, t0 + .8))
            if q <= .02: continue
            card(d, 560, y - 120, 960, y + 120, 255 * q)
            d.ell(670, y, 80, 80, fill=A((225, 230, 238), 255 * q)); d.pie(670, y, 80, -90, -90 + 360 * frac * q, A(col, 255 * q))
            d.text(850, y - 30, lab, 44, A(INK, 255 * q)); d.text(850, y + 40, f"{int(frac * 100)}%", 70, A(col, 255 * q), ml=False)
    else:
        q = pop(t - sstart(s, 2), .4)
        if q > .02:
            card(d, 560, 330, 960, 520, 255 * min(q, 1)); d.text(760, 400, "ഹൃദയം = പമ്പ്", 52, RED); d.text(760, 465, "രക്തം മുകളിലേക്ക്", 40, INK)
            d.line([(520, 560), (520, 160)], A(RED, 200), 10); d.poly([(490, 180), (550, 180), (520, 120)], fill=A(RED, 220))

def dg_torch(d, s, t, k, u):
    if k == 0:
        # phone with torch, finger on top glowing red
        d.rect(330, 300, 670, 700, fill=(40, 46, 60), r=50); d.rect(350, 320, 650, 690, fill=(60, 68, 86), r=38)
        d.ell(500, 380, 34, 34, fill=(255, 255, 230))
        q = ease(seg(t, 1.0, 2.0)); fy = lerp(120, 300, q)
        glowc = .55 + .45 * math.sin(t * 2 * math.pi * 1.2)
        if q > .95:
            for r, a in ((150, 50), (110, 90), (80, 130)): d.ell(500, fy + 20, r, r * .9, fill=A((255, 70, 60), a * glowc))
        d.rect(430, fy - 260, 570, fy + 40, fill=SKIN, r=70); d.ell(500, fy + 10, 58, 40, fill=(214, 156, 116))
        if q > .95: d.rect(430, fy - 120, 570, fy + 40, fill=A((255, 80, 70), 120 * glowc), r=60)
    elif k == 1:
        t1 = t - sstart(s, 1)
        # skin cross-section with vessels: light goes in, some absorbed, some bounces back
        d.rect(60, 120, 940, 260, fill=(240, 200, 170), r=20); d.rect(60, 260, 940, 640, fill=(232, 176, 150), r=20)
        for i, (x, y) in enumerate(((240, 420), (520, 360), (770, 470))): r = 40 + 6 * math.sin(t * 7.5 + i); d.ell(x, y, r, r * .8, fill=(196, 40, 50))
        d.text(160, 90, "തൊലി", 40, SOFT); d.text(820, 680, "രക്തക്കുഴൽ", 40, RED)
        for j in range(4):
            f = ((t1 * .55) + j / 4) % 1; sx = 280 + j * 120
            if f < .5: x, y = sx, lerp(40, 470, f * 2); a = 255
            else: x, y = sx + (f - .5) * 160, lerp(470, 40, (f - .5) * 2); a = 255 * (1 - (j % 2) * .7)
            d.ell(x, y, 15, 15, fill=A((255, 236, 120), a)); d.ell(x, y, 26, 26, fill=A((255, 236, 120), a * .3))
    else:
        t1 = t - sstart(s, 2)
        d.rect(60, 330, 620, 680, fill=(232, 176, 150), r=20); d.rect(60, 330, 620, 400, fill=(240, 200, 170), r=20)
        pebble(d, 340, 300, 70, t)
        for j in range(3):
            f = ((t1 * .6) + j / 3) % 1
            y = lerp(330, 560, f * 2) if f < .5 else lerp(560, 330, (f - .5) * 2); x = 300 + (f > .5) * 80
            d.ell(x, y, 13, 13, fill=(255, 236, 120))
        # pulse waveform
        card(d, 650, 140, 970, 420)
        pts = []
        for i in range(60):
            x = 670 + i * 4.9; ph = (i / 60 * 3 - t1 * 1.2) % 1
            yv = 300 - (math.exp(-((ph - .25) ** 2) / .004) * 90 + math.exp(-((ph - .55) ** 2) / .01) * 30)
            pts.append((x, yv))
        d.line(pts, RED, 7); d.text(810, 380, "സിഗ്നൽ", 38, SOFT)
        q = ease(seg(t1, 3.5, 4.2))
        if q > .02:
            d.rect(700, 470, 920, 640, fill=A((40, 46, 60), 255 * q), r=40); d.ell(810, 555, 30, 30, fill=A((60, 220, 120), 255 * q))
            d.text(810, 680, "സ്മാർട്ട് വാച്ച്", 38, A(INK, 255 * q))

def dg_twopipes(d, s, t, k, u):
    # side cross-section: outside | skin | shallow artery | skull | brain
    d.rect(160, 80, 250, 680, fill=(240, 200, 170)); d.rect(330, 80, 470, 680, fill=(226, 222, 210)); d.rect(470, 80, 960, 680, fill=(250, 196, 206))
    d.rect(250, 80, 330, 680, fill=(236, 186, 160))
    hl = k == 0; pulse = .5 + .5 * math.sin(t * 7.5)
    d.rect(262, 80, 312, 680, fill=(220, 40, 50) if not hl else (230 + int(20 * pulse), 40, 50))
    for i in range(7):
        y = ((t * 120) + i * 90) % 600 + 80; d.ell(287, y, 10, 10, fill=(255, 120, 120))
    for (x, y, r) in ((600, 200, 70), (760, 330, 80), (640, 500, 74), (850, 560, 60)): d.ell(x, y, r, r * .8, fill=(240, 160, 180))
    pebble(d, 120, 380, 60, t)
    for j in range(3):
        f = ((t * .5) + j / 3) % 1; x = lerp(170, 560, f); a = 255 * (1 - max(0, (x - 330) / 230) * .8)
        d.ell(x, 380 + j * 18 - 18, 12, 12, fill=A((255, 236, 120), a))
    labs = [(205, "തൊലി", SOFT, .2)]
    q0 = ease(seg(t, .4, .9)); d.rect(150, 650, 560, 712, fill=A((255, 255, 255), 235 * q0), r=24); d.text(355, 681, "മുഖത്തേക്കുള്ള കുഴൽ", 36, A(RED, 255 * q0))
    d.line([(287, 650), (287, 600)], A(RED, 255 * q0), 5)
    if k >= 1: labs.append((400, "തലയോട്ടി", INK, sstart(s, 1) + .3))
    if k >= 1: labs.append((720, "തലച്ചോറ്", (190, 60, 100), sstart(s, 1) + .9))
    for x, lab, col, t0 in labs:
        q = ease(seg(t, t0, t0 + .5))
        d.text(x, 40, lab, 40, A(col, 255 * q))
    if k == 1:
        q = ease(seg(t, sstart(s, 1), sstart(s, 1) + .5)); d.rect(330, 80, 470, 640, outline=A(INK, 255 * q), width=8)
    if k == 2:
        t2 = t - sstart(s, 2); q = pop(t2, .3)
        if q > .02:
            d.text(720, 380, "?", 200 * min(q, 1.1), A(RED, 255 * min(q, 1)), ml=False)
            d.rect(520, 560, 950, 640, fill=A((255, 255, 255), 240 * min(q, 1)), r=30); d.text(735, 600, "തലച്ചോറോ? തൊലിയോ?", 42, A(INK, 255 * min(q, 1)))

def person(d, x, y, s, col, a):
    d.ell(x, y - 18 * s, 10 * s, 10 * s, fill=A(col, a)); d.rect(x - 11 * s, y - 6 * s, x + 11 * s, y + 22 * s, fill=A(col, a), r=8 * s)
def dg_study(d, s, t, k, u):
    if k == 0:
        t0 = 0.2; dur = sstart(s, 1) - sstart(s, 0)
        ph1 = seg(t, t0, t0 + dur * .3)
        if t < t0 + dur * .55:
            card(d, 100, 100, 900, 660)
            for i in range(60):
                q = ease(seg(ph1, i / 70, i / 70 + .15)); x = 190 + (i % 10) * 70; y = 220 + (i // 10) * 62
                person(d, x, y, 1.1, BLUE, 255 * q)
            d.text(500, 625, "60 പേർ", 52, INK)
            q2 = ease(seg(t, t0 + dur * .3, t0 + dur * .38))
            if q2 > .02:  # head-down tilt test
                d.rect(100, 100, 900, 660, fill=A((255, 255, 255), 240 * q2), r=34)
                ang = math.radians(-14); cx, cy = 500, 380
                def R(px, py): return (cx + (px - cx) * math.cos(ang) - (py - cy) * math.sin(ang), cy + (px - cx) * math.sin(ang) + (py - cy) * math.cos(ang))
                d.poly([R(230, 400), R(770, 400), R(770, 430), R(230, 430)], fill=A((150, 160, 180), 255 * q2))
                hx, hy = R(270, 360); d.ell(hx, hy, 34, 34, fill=A(SKIN, 255 * q2))
                d.poly([R(310, 345), R(720, 345), R(720, 395), R(310, 395)], fill=A(TEAL, 255 * q2))
                d.text(500, 600, "തല താഴ്ത്തി കിടത്തുന്ന ടെസ്റ്റ്", 44, A(INK, 255 * q2))
        else:
            tb = t - (t0 + dur * .55); card(d, 100, 100, 900, 660)
            d.text(500, 160, "ടെമ്പിൾ സിഗ്നൽ എത്ര ഒത്തുപോയി?", 42, INK)
            for i, (lab, v, col) in enumerate((("തലച്ചോറുമായി", .91, GREEN), ("തൊലിയുമായി", .49, RED))):
                y = 280 + i * 170; q = ease(seg(tb, .3 + i * .9, 1.4 + i * .9))
                d.text(130, y, lab, 44, INK, anchor="lm"); d.rect(130, y + 40, 780, y + 100, fill=(232, 236, 242), r=30)
                if q > .02: d.rect(130, y + 40, 130 + 650 * v * q, y + 100, fill=col, r=30)
                d.text(860, y + 70, f"{v * q:.2f}", 52, col, ml=False)
            d.text(500, 620, "1 = പൂർണ്ണമായി ഒത്തുപോകും", 38, SOFT)
    else:
        t1 = t - sstart(s, 1); card(d, 100, 100, 900, 660)
        d.text(500, 220, "0.91 vs 0.49", 64, INK, ml=False)
        q = pop(t1, .3)
        if q > .02:
            d.rect(150, 320, 850, 440, outline=A(RED, 255 * min(q, 1)), width=10, r=24)
            d.text(500, 382, "കമ്പനിയുടെ സ്വന്തം പഠനം", 44 * min(q, 1.08), A(RED, 255 * min(q, 1)))
        q2 = ease(seg(t1, 3.0, 3.6))
        if q2 > .02:
            d.ell(420, 545, 52, 52, outline=A(BLUE, 255 * q2), width=12); d.line([(458, 585), (520, 640)], A(BLUE, 255 * q2), 16)
            d.text(680, 545, "പുറത്തുള്ളവരുടെ", 38, A(INK, 255 * q2)); d.text(680, 595, "പരിശോധന ബാക്കി", 38, A(INK, 255 * q2))

def dg_verdict(d, s, t, k, u):
    if k == 0:
        for i, (lab, ok, col) in enumerate((("ആശുപത്രി ഉപകരണം", False, RED), ("ഫിറ്റ്നസ് ഗാഡ്ജറ്റ്", True, GREEN))):
            q = pop(t, .3 + i * 1.2); y = 200 + i * 300
            if q <= .02: continue
            card(d, 120, y - 110, 880, y + 110, 255 * min(q, 1))
            if i == 0:
                d.rect(180, y - 60, 300, y + 60, fill=(235, 240, 248), r=16); d.rect(228, y - 44, 252, y + 44, fill=RED); d.rect(196, y - 12, 284, y + 12, fill=RED)
            else:
                d.rect(180, y - 10, 300, y + 10, fill=(80, 90, 110)); d.rect(180, y - 40, 204, y + 40, fill=(80, 90, 110), r=6); d.rect(276, y - 40, 300, y + 40, fill=(80, 90, 110), r=6)
            d.text(530, y, lab, 44, INK)
            cx = 820
            if ok: d.line([(cx - 34, y), (cx - 8, y + 28), (cx + 36, y - 30)], col, 14)
            else: d.line([(cx - 30, y - 30), (cx + 30, y + 30)], col, 14); d.line([(cx + 30, y - 30), (cx - 30, y + 30)], col, 14)
    elif k == 1:
        t1 = t - sstart(s, 1); q = pop(t1, .2)
        sw = math.sin(t * 2.4) * 4
        if q > .02: d.rect(170, 180 + sw, 560, 330 + sw, fill=A(RED, 255 * min(q, 1)), r=30); d.text(365, 255 + sw, "₹85,000", 80 * min(q, 1.1), (255, 255, 255), ml=False)
        q2 = pop(t1, 2.0)
        if q2 > .02:
            card(d, 600, 160, 880, 460, 255 * min(q2, 1)); d.rect(600, 160, 880, 240, fill=A(RED, 255 * min(q2, 1)), r=34); d.rect(600, 200, 880, 240, fill=A(RED, 255 * min(q2, 1)))
            d.text(740, 340, "2027", 80 * min(q2, 1.1), A(INK, 255 * min(q2, 1)), ml=False); d.text(740, 420, "ഡെലിവറി", 36, A(SOFT, 255 * min(q2, 1)))
    else:
        t2 = t - sstart(s, 2); q = pop(t2, .2)
        cx, cy = 500, 330; f = (t2 * .25) % 1
        if q > .02:
            d.poly([(cx - 110, cy - 170), (cx + 110, cy - 170), (cx, cy)], fill=A((200, 220, 240), 255)); d.poly([(cx - 110, cy + 170), (cx + 110, cy + 170), (cx, cy)], fill=A((200, 220, 240), 255))
            d.poly([(cx - 110 * (1 - f), cy - 170 * (1 - f)), (cx + 110 * (1 - f), cy - 170 * (1 - f)), (cx, cy)], fill=GOLD)
            d.poly([(cx - 110 * f, cy + 170 - 170 * f), (cx + 110 * f, cy + 170 - 170 * f), (cx + 110, cy + 170), (cx - 110, cy + 170)], fill=GOLD)
            d.rect(cx - 140, cy - 190, cx + 140, cy - 165, fill=(120, 90, 60), r=8); d.rect(cx - 140, cy + 165, cx + 140, cy + 190, fill=(120, 90, 60), r=8)
            d.rect(160, 570, 840, 680, fill=A((255, 255, 255), 240), r=34); d.text(500, 625, "സ്വതന്ത്ര തെളിവ് വരട്ടെ", 48, INK)

def dg_end(d, s, t, k, u):
    if k == 0:
        for i, (lab, col) in enumerate((("വാങ്ങും", GREEN), ("കാത്തിരിക്കും", BLUE))):
            q = pop(t, .3 + i * .5); y = 240 + i * 230
            if q <= .02: continue
            w = 330 * min(q, 1.05); d.rect(500 - w, y - 85, 500 + w, y + 85, fill=col, r=50); d.text(500, y, lab, 66 * min(q, 1.05), (255, 255, 255))
        q3 = ease(seg(t, 2.2, 2.8))
        if q3 > .02: d.text(500, 650, "കമന്റിൽ പറയൂ", 50, A(INK, 255 * q3))
    else:
        t1 = t - sstart(s, 1)
        for i, (big, small, col, t0) in enumerate((("FOLLOW", "Instagram · @calcsouq", (176, 46, 156), .2), ("SUBSCRIBE", "YouTube · CalcSouq", (220, 30, 30), 1.6))):
            q = pop(t1, t0); y = 230 + i * 250
            if q <= .02: continue
            w = 340 * min(q, 1.05); d.rect(500 - w, y - 95, 500 + w, y + 95, fill=col, r=50)
            if q > .85: d.text(500, y - 18, big, 66, (255, 255, 255), ml=False); d.text(500, y + 48, small, 34, (255, 235, 245), ml=False, kind="b")

DG = {"hook": dg_hook, "name": dg_name, "blood": dg_blood, "torch": dg_torch, "twopipes": dg_twopipes, "study": dg_study, "verdict": dg_verdict, "end": dg_end}

# ---------------------------------------------------------------- captions, layout --------------------------------------
def chunks(s):
    """Split each sentence into short caption chunks (<= ~48 chars), each with its start time from the word timings."""
    out, wi = [], 0
    for sent in SC[s]["s"]:
        words = sent.split(); cur = []; cstart = wi
        for j, w in enumerate(words):
            cur.append(w); end_here = w.endswith((".", "?", ",")) and len(" ".join(cur)) > 18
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
    cs = _CH[s]; cur = None
    for i, (txt, st) in enumerate(cs):
        if t >= st - .08: cur = (i, txt, st)
    if cur is None: return
    i, txt, st = cur; p = back(seg(t, st - .08, st + .22))
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = D2(lay)
    x0, y0, x1 = 430, 1040, 950; f = 48
    words = txt.split(); lines, cur_l = [], ""
    for w in words:
        tt = (cur_l + " " + w).strip()
        if d.tlen(tt, f) <= (x1 - x0 - 60) or not cur_l: cur_l = tt
        else: lines.append(cur_l); cur_l = w
    if cur_l: lines.append(cur_l)
    lh = 66; y1 = y0 + 50 + lh * len(lines); sc = .9 + .1 * min(p, 1.1)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    def S(x, y): return (cx + (x - cx) * sc, cy + (y - cy) * sc)
    a0, a1 = S(x0, y0), S(x1, y1)
    d.rect(a0[0] + 6, a0[1] + 10, a1[0] + 6, a1[1] + 10, fill=(0, 0, 0, 28), r=40)
    d.poly([S(x0 + 30, y1 - 70), S(x0 - 70, y1 + 10), S(x0 + 80, y1 - 20)], fill=(255, 255, 255))
    d.rect(a0[0], a0[1], a1[0], a1[1], fill=(255, 255, 255), r=40, outline=(220, 226, 236), width=3)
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
    d.text((60, 122), "CalcSouq · ലളിതമായി", font=MF(30), fill=SOFT, anchor="lm"); d.text((W - 60, 122), "@calcsouq", font=F("b", 28), fill=SOFT, anchor="rm")

def frame(s, t):
    im = background(); headline(im, s, t)
    k, u, _ = sprog(s, t)
    pan = Image.new("RGBA", (PW * 2, PH * 2), (0, 0, 0, 0)); DG[SC[s]["d"]](D2(pan), s, t, k, u)
    pan = pan.resize((PW, PH), Image.LANCZOS)
    fade = ease(seg(t, 0, .35)) * (1 - ease(seg(t, L(s) - .3, L(s)))) if s != ORDER[-1] else ease(seg(t, 0, .35))
    if fade < 1: pan.putalpha(pan.getchannel("A").point(lambda v: int(v * fade)))
    im.paste(pan, (PX, PY), pan)
    hs = host(s, t); i = ORDER.index(s)
    hx, hy = -20, 1060
    if s == "T1": q = back(seg(t, 0, .6)); hy = int(1060 + (1 - min(q, 1)) * 500)
    hs2 = hs.resize((int(CW * .86), int(CH * .86)), Image.LANCZOS); im.paste(hs2, (hx, hy), hs2)
    bubble(im, s, t)
    return im

def render(s, out_dir="/tmp/ts"):
    os.makedirs(out_dir, exist_ok=True); out = f"{out_dir}/{s}.mp4"; tmp = f"{out_dir}/{s}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = round(L(s) * FPS)
    for i in range(n): p.stdin.write(frame(s, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, n / FPS, flush=True)

def cover(path):
    """Clickable cover: shocked host with the glowing pebble, big hook line. Key content inside the centre 4:5 crop."""
    im = background(); d = ImageDraw.Draw(im)
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); dd = D2(lay)
    dd.rect(70, 300, 1010, 560, fill=(226, 46, 46), r=50)
    dd.text(540, 380, "₹85,000-ന്റെ", 92, (255, 255, 255), stroke=0)
    dd.text(540, 490, "കല്ലോ?!", 104, GOLD2)
    dd.text(540, 640, "ചെന്നിയിൽ ഒട്ടിക്കുന്ന ഗാഡ്ജറ്റ്", 52, INK)
    dd.rect(250, 700, 830, 790, fill=INK, r=40); dd.text(540, 746, "ലളിതമായി മനസ്സിലാക്കാം", 44, (255, 255, 255))
    for (x, y, r) in ((180, 900, 18), (900, 980, 22), (860, 860, 14), (230, 1120, 12)):
        dd.poly([(x, y - r * 2), (x + r * .5, y - r * .5), (x + r * 2, y), (x + r * .5, y + r * .5), (x, y + r * 2), (x - r * .5, y + r * .5), (x - r * 2, y), (x - r * .5, y - r * .5)], fill=GOLD)
    dd.text(880, 1180, "?", 150, RED, ml=False)
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay)
    hs = host_sprite(1.3, "surprise", "point_self", 1.0, 0, 0, 1.0, 1.0, mouthO=.9)
    big = hs.resize((int(CW * 1.25), int(CH * 1.25)), Image.LANCZOS); im.paste(big, (int(W / 2 - CW * 1.25 / 2), 820), big)
    # arrow to the pebble
    ar = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); ad = D2(ar)
    px, py = W / 2 - CW * 1.25 / 2 + 176 * 1.25, 820 + 264 * 1.25
    ad.line([(px - 230, py - 170), (px - 120, py - 60)], RED, 16); ad.poly([(px - 70, py - 10), (px - 150, py - 40), (px - 100, py - 100)], fill=RED)
    ar = ar.resize((W, H), Image.LANCZOS); im.paste(ar, (0, 0), ar)
    im.save(path, quality=92); print(path)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--frame": frame(a[1], float(a[2])).save(a[3])
    elif a and a[0] == "--cover": cover(a[1])
    else:
        for s in a: render(s)
