"""2-minute Malayalam Instagram reel (1080x1920): "Can a fusion reactor turn mercury into gold?" (Marathon Fusion).
Reuses the code-drawn physics animation of yt_long_hg2au_ml.py (clean mode) cropped into a vertical layout, with a
headline, a big fact chip per sentence and Malayalam + English captions timed to the narration.
Narration and music are mixed in the ElevenLabs composition; this script renders silent segments.
Usage: python3 reel_hg2au_2min.py R1 R2 ... | --frame R5 10 out.png
"""
import sys, os, json, subprocess, math
os.environ["HG_CLEAN"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_long_hg2au_ml as V
from reel_fx import F, seg, ease, back, lerp
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "youtube/reels/2026-12-12-hg2au-2min")
SC = json.load(open(os.path.join(FOLDER, "scenes.json")))
AUDIO = json.load(open(os.path.join(FOLDER, "audio.json")))
ORDER = list(SC.keys())
STARTS = json.load(open(os.path.join(FOLDER, "starts.json")))
PAD = 0.6
CX = 495  # caption/chip centre, left of the Instagram side buttons
GOLD = (245, 195, 60); WHITE = (255, 255, 255); SOFT = (205, 215, 222); RED = (236, 84, 72); TEAL = (40, 190, 200); INK = (6, 12, 18)
def MF(s): return V.MF(s)
def L(s): return AUDIO[s] + PAD
def ts(s, k):
    rows = SC[s]["s"]
    if k >= len(rows): return AUDIO[s]
    if s in STARTS: return STARTS[s][k]
    lens = [len(m) + 2 for m, e in rows]; return AUDIO[s] * sum(lens[:k]) / sum(lens)

# source crop boxes (in the 1920x1080 source frame) and which source covers which sentence
CROP = {"S01": (860, 0, 1920, 1080), "S03": (420, 170, 1700, 820), "S03X": (380, 0, 1540, 1080), "S06": (150, 40, 1770, 1040),
        "S08": (160, 160, 1880, 1060), "S09": (1180, 40, 1900, 760), "S11": (120, 90, 1800, 1070), "S12": (60, 0, 1160, 1080)}
TAGS = {
 "R1": [("2,000 വർഷത്തെ സ്വപ്നം", "ml"), ("Marathon Fusion · USA", "en"), ("Mercury → Gold ?", "en")],
 "R2": [("പ്രോട്ടോൺ എണ്ണം = മൂലകം", "ml"), ("79 = Gold · 80 = Mercury", "en"), ("80 − 1 = 79", "en")],
 "R3": [("ന്യൂട്രോൺ നക്ഷത്ര കൂട്ടിയിടി", "ml"), ("A storm of neutrons", "en"), ("ആയുധം: ന്യൂട്രോൺ", "ml")],
 "R4": [("Hydrogen + Hydrogen → Fusion", "en"), ("Helium + fast neutron", "en"), ("Neutrons → mercury layer", "en")],
 "R5": [("Hg-198 · 80 p · 118 n", "en"), ("1 neutron in → 2 out", "en"), ("proton → neutron", "en"), ("Gold-197 · 79 p ✓", "en")],
 "R6": [("~2 t gold / year (simulation)", "en"), ("Store 14–18 years", "en"), ("Hg-198 ≈ 10% · 0 fusion plants", "en")],
 "R7": [("Mines ~3,500 t vs reactor ~2 t", "en"), ("Real science · not proven yet", "en"), ("", "en")],
}
# reel sentence k -> (source scene, first source sentence, end source sentence): the animation follows the narration
MAP = {"R1": [("S01", 0, 1), ("S01", 2, 3), ("S01", 4, 5)], "R2": [("S03", 0, 1), ("S03", 1, 3), ("S03", 4, 6)],
       "R3": [("S03X", 2, 3), ("S03X", 3, 4), ("S03X", 5, 6)], "R4": [("S06", 2, 3), ("S06", 3, 4), ("S06", 4, 6)],
       "R5": [("S08", 0, 1), ("S08", 1, 3), ("S08", 3, 5), ("S08", 5, 6)], "R6": [("S09", 1, 2), ("S11", 3, 4), ("S11", 4, 5)],
       "R7": [("S12", 2, 3), ("S12", 3, 4), ("END", 0, 1)]}
def sent_at(s, t):
    n = len(SC[s]["s"])
    for k in range(n - 1, -1, -1):
        if t >= ts(s, k): return k
    return 0
def source_time(s, t):
    k = sent_at(s, t); src, a, b = MAP[s][k]
    t0 = ts(s, k); t1 = ts(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s)
    if src == "END": return src, t - t0, t0
    n = len(V.SC[src]["s"]); sa = V.ts(src, a); sb = V.ts(src, b) if b < n else V.L(src) - .6
    return src, lerp(sa, sb, seg(t, t0, t1)), t0

_BGBLUR = {}
def vertical_bg(fr):
    small = fr.resize((240, 135)).crop((52, 0, 188, 135)).resize((136, 242)).filter(ImageFilter.GaussianBlur(6))
    bg = small.resize((W, H), Image.BILINEAR)
    return Image.blend(bg, Image.new("RGB", (W, H), (4, 8, 14)), .62)

def place(im, fr, box, top=320, bottom=1170):
    x0, y0, x1, y1 = box; cr = fr.crop(box); zh = bottom - top
    sc = min(W / cr.width, zh / cr.height); cw, ch = int(cr.width * sc), int(cr.height * sc)
    cr = cr.resize((cw, ch), Image.LANCZOS); x = (W - cw) // 2; y = top + (zh - ch) // 2
    m = Image.new("L", (cw, ch), 255); md = ImageDraw.Draw(m)
    for i in range(50):
        a = int(255 * i / 50); md.line((0, i, cw, i), fill=a); md.line((0, ch - 1 - i, cw, ch - 1 - i), fill=a)
        if cw < W: md.line((i, 0, i, ch), fill=a); md.line((cw - 1 - i, 0, cw - 1 - i, ch), fill=a)
    im.paste(cr, (x, y), m)

def wrap(d, txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def headline(im, s, t):
    ml, en = SC[s]["head"]; p = min(ease(seg(t, .1, .7)), 1 - ease(seg(t, L(s) - .35, L(s))))
    if p <= .02: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * p)
    f = MF(66)
    while d.textlength(ml, font=f) > 960: f = MF(f.size - 4)
    d.text((W / 2, 196), ml, font=f, fill=WHITE + (a,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, int(a * .7)))
    d.text((W / 2, 268), en.upper(), font=F("b", 28), fill=GOLD + (a,), anchor="mm")
    ln = 140 * ease(seg(t, .3, 1.0)); d.rectangle((W / 2 - ln, 296, W / 2 + ln, 300), fill=GOLD + (a,))
    im.paste(lay, (0, 0), lay)

def chip(im, s, t):
    tags = TAGS.get(s, [])
    for k, (txt, lang) in enumerate(tags):
        if not txt: continue
        t0 = ts(s, k) + .2; t1 = (ts(s, k + 1) if k + 1 < len(SC[s]["s"]) else L(s) - .2)
        p = min(back(seg(t, t0, t0 + .45)), 1 - ease(seg(t, t1 - .25, t1)))
        if p <= .02: continue
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); q = min(p, 1); a = int(255 * q)
        f = MF(54) if lang == "ml" else F("k", 50)
        while d.textlength(txt, font=f) > 800: f = (MF if lang == "ml" else (lambda z: F("k", z)))(f.size - 3)
        tw = d.textlength(txt, font=f); cy = 1130; bw = tw + 90; sc = .85 + .15 * p
        acc = RED if any(x in txt for x in ("Store", "0 fusion", "?")) else GOLD
        x0 = CX - bw * sc / 2; x1 = CX + bw * sc / 2
        d.rounded_rectangle((x0, cy - 52 * sc, x1, cy + 52 * sc), int(30 * sc), fill=(6, 12, 18, int(232 * q)), outline=acc + (a,), width=4)
        d.text((CX, cy + (4 if lang == "ml" else 0)), txt, font=f, fill=WHITE + (a,), anchor="mm")
        im.paste(lay, (0, 0), lay)

def caption(im, s, t):
    rows = SC[s]["s"]
    for k, (m, e) in enumerate(rows):
        t0 = ts(s, k) - .05; t1 = ts(s, k + 1) - .05 if k + 1 < len(rows) else L(s)
        if not (t0 <= t < t1): continue
        p = ease(seg(t, t0, t0 + .3)); d = ImageDraw.Draw(im)
        f = MF(48); lines = wrap(d, m, f, 820)
        while len(lines) > 3 and f.size > 44: f = MF(f.size - 2); lines = wrap(d, m, f, 820)
        fe = F("s", 30); le = wrap(d, e, fe, 840)[:3]
        lh = f.size + 18; h = lh * len(lines) + 44 * len(le) + 50; y0 = 1225
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((40, y0, CX * 2 - 40, y0 + h), 26, fill=(0, 0, 0, int(165 * p)))
        im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); a = int(255 * p)
        for j, l in enumerate(lines): d.text((CX, y0 + 30 + lh * j + lh / 2), l, font=f, fill=(255, 255, 255), anchor="mm")
        for j, l in enumerate(le): d.text((CX, y0 + 34 + lh * len(lines) + 44 * j + 20), l, font=fe, fill=SOFT, anchor="mm")
        return

def progress(im, s, t):
    tot = sum(L(x) for x in ORDER); done = sum(L(x) for x in ORDER[:ORDER.index(s)]) + t
    d = ImageDraw.Draw(im); d.rectangle((60, 92, W - 60, 98), fill=(60, 66, 74)); d.rectangle((60, 92, 60 + (W - 120) * done / tot, 98), fill=GOLD)
    d.text((W - 60, 1840 - 1840 + 128), "@calcsouq", font=F("b", 26), fill=(220, 222, 228), anchor="rm")
    d.text((60, 128), "CalcSouq · Science in Malayalam", font=F("b", 26), fill=(220, 222, 228), anchor="lm")

def compare_panel(im, s, t, t0):
    """R7 sentence 0: mines vs one fusion reactor (drawn here so the number matches the narration)."""
    p = ease(seg(t, t0 + .3, t0 + 1.0))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * p)
    x0, y0, x1 = 90, 450, W - 90
    d.rounded_rectangle((x0, y0, x1, y0 + 560), 30, fill=(6, 12, 18, int(225 * p)), outline=GOLD + (a,), width=3)
    d.text((x0 + 50, y0 + 60), "GOLD PER YEAR · TONNES", font=F("b", 30), fill=GOLD + (a,), anchor="lm")
    rows = [("All gold mines worldwide", "~3,500 t", 1.0, GOLD), ("One fusion reactor (1 GW heat, simulation)", "~2 t", 2 / 3500, TEAL)]
    for i, (lab, val, frac, col) in enumerate(rows):
        y = y0 + 170 + i * 190; q = ease(seg(t, t0 + .8 + i * .9, t0 + 2.0 + i * .9))
        d.text((x0 + 50, y), lab, font=F("s", 32), fill=WHITE + (a,), anchor="lm")
        d.text((x1 - 50, y), val, font=F("k", 46), fill=col + (int(a * q),), anchor="rm")
        d.rounded_rectangle((x0 + 50, y + 44, x1 - 50, y + 84), 20, fill=(40, 46, 56, a))
        wbar = max((x1 - x0 - 100) * frac * q, 40 * q)
        if q > .02: d.rounded_rectangle((x0 + 50, y + 44, x0 + 50 + wbar, y + 84), 20, fill=col + (a,))
    d.text((W / 2, y0 + 520), "Not investment advice", font=F("s", 26), fill=SOFT + (a,), anchor="mm")
    im.paste(lay, (0, 0), lay)

def end_card(im, s, t, t0):
    p = back(seg(t, t0 + .2, t0 + .8)); q = ease(seg(t, t0 + .1, t0 + .6))
    d = ImageDraw.Draw(im, "RGBA"); d.rectangle((0, 320, W, 1190), fill=(4, 8, 14, int(242 * q)))
    if p <= 0: return
    cx = W / 2
    def btn(cy, w, h, col, txt, sub, delay):
        r = back(seg(t, t0 + delay, t0 + delay + .5))
        if r <= 0: return
        bw, bh = w * r, h * r; d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), int(36 * r), fill=col)
        if r > .85:
            d.text((cx, cy - 14), txt, font=F("k", 58), fill=WHITE, anchor="mm"); d.text((cx, cy + 40), sub, font=F("b", 30), fill=(255, 240, 240), anchor="mm")
    btn(500, 760, 170, (220, 30, 30), "SUBSCRIBE", "YouTube · CalcSouq", .2)
    btn(720, 760, 170, (176, 46, 156), "FOLLOW", "Instagram · @calcsouq", .7)
    r = ease(seg(t, t0 + 1.2, t0 + 1.8))
    if r > 0:
        d.text((cx, 900), "സ്വർണം ഇഷ്ടമുള്ള കൂട്ടുകാരന് അയക്കൂ", font=MF(48), fill=GOLD + (int(255 * r),), anchor="mm")
        d.text((cx, 970), "Send this to a friend who loves gold", font=F("s", 32), fill=SOFT + (int(255 * r),), anchor="mm")

def frame(s, t):
    src, st, c0 = source_time(s, t)
    if src == "END":
        fr = V.frame("S12", min(V.L("S12") * .62 + st * .3, V.L("S12") - .6)); box = CROP["S12"]
    else:
        fr = V.frame(src, st); box = CROP[src]
    im = vertical_bg(fr); place(im, fr, box)
    if s == "R7" and src != "END": compare_panel(im, s, t, 0.0)
    if src == "END": end_card(im, s, t, c0)
    headline(im, s, t); chip(im, s, t); caption(im, s, t); progress(im, s, t)
    i = ORDER.index(s)
    if t < .3 and i > 0: im = Image.blend(Image.new("RGB", (W, H)), im, .25 + .75 * ease(t / .3))
    if t > L(s) - .3 and i < len(ORDER) - 1: im = Image.blend(im, Image.new("RGB", (W, H)), .75 * ease(seg(t, L(s) - .3, L(s))))
    return im

def render(s, out_dir="/tmp/gr"):
    os.makedirs(out_dir, exist_ok=True); out = f"{out_dir}/{s}.mp4"; tmp = f"{out_dir}/{s}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = round(L(s) * FPS)
    for i in range(n): p.stdin.write(frame(s, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, n / FPS, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--frame": frame(a[1], float(a[2])).save(a[3])
    else:
        for s in a: render(s)
