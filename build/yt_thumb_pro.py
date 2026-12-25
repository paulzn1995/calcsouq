"""Premium, realistic-style YouTube thumbnail (1280x720): dark trading-screen look, candlestick chart, glow, bold type.
No mascot, no logos, no photos of people.
Usage: python3 yt_thumb_pro.py out.jpg --big "−47%" --top "NVIDIA" --sub "IS THE AI BUBBLE BURSTING?" --trend down --start 239 --end 125 --tag "STOCK CRASH EXPLAINED"
"""
import argparse, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

I = "/usr/share/fonts/opentype/inter/"
import os
_ML = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Manjari-Bold.ttf")
def F(w, s, text=""):
    if any("\u0d00" <= ch <= "\u0d7f" for ch in text): return ImageFont.truetype(_ML, int(s * 1.05), layout_engine=ImageFont.Layout.RAQM)
    return ImageFont.truetype(I + {"k": "Inter-Black", "b": "Inter-Bold", "s": "Inter-SemiBold", "r": "Inter-Regular"}[w] + ".otf", int(s))
W, H = 2560, 1440  # draw at 2x, downscale

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--big", default="−47%"); ap.add_argument("--top", default="NVIDIA")
ap.add_argument("--sub", default="IS THE AI BUBBLE BURSTING?"); ap.add_argument("--trend", default="down"); ap.add_argument("--start", type=float, default=239)
ap.add_argument("--end", type=float, default=125); ap.add_argument("--tag", default=""); ap.add_argument("--chip", default="AI"); ap.add_argument("--seed", type=int, default=7); ap.add_argument("--prop", default="chip"); ap.add_argument("--acc", default=""); ap.add_argument("--subgap", type=int, default=150)
a = ap.parse_args()
down = a.trend == "down"; ACC = (235, 60, 60) if down else (40, 200, 120)
ACC = {"red": (235, 60, 60), "orange": (255, 140, 30), "teal": (20, 190, 180), "sky": (60, 170, 255), "lime": (150, 220, 40), "yellow": (250, 200, 30)}.get(a.acc, ACC)

# background: deep navy with vignette and screen glow
img = Image.new("RGB", (W, H), (6, 8, 14)); d = ImageDraw.Draw(img)
for y in range(H):
    p = y / H; d.line([(0, y), (W, y)], fill=(int(8 + 10 * p), int(10 + 8 * p), int(18 + 14 * p)))
glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([W * .38, -H * .2, W * 1.25, H * 1.0], fill=120)
img.paste(tuple(int(c * .55) for c in ACC), (0, 0), glow.filter(ImageFilter.GaussianBlur(260)))

# grid like a trading terminal
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(grid)
for x in range(0, W, 120): g.line([(x, 0), (x, H)], fill=(120, 140, 170, 22), width=2)
for y in range(0, H, 120): g.line([(0, y), (W, y)], fill=(120, 140, 170, 22), width=2)
img.paste(grid, (0, 0), grid)

# realistic candlestick chart on the right
rnd = random.Random(a.seed); n = 32; x0, x1, ytop, ybot = 1000, 2480, 230, 1180
lo_v, hi_v = min(a.start, a.end) * 0.9, max(a.start, a.end) * 1.06
def Y(v): return ybot - (v - lo_v) / (hi_v - lo_v) * (ybot - ytop)
price = a.start; closes = []
for i in range(n):
    target = a.start + (a.end - a.start) * (i / (n - 1)) ** 1.35
    o = price; c = target + rnd.gauss(0, (hi_v - lo_v) * 0.018)
    if i == n - 1: c = a.end
    hi = max(o, c) + abs(rnd.gauss(0, (hi_v - lo_v) * 0.012)); lo = min(o, c) - abs(rnd.gauss(0, (hi_v - lo_v) * 0.012))
    closes.append((o, hi, lo, c)); price = c
ch = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(ch); bw = (x1 - x0) / n
for i, (o, hi, lo, c) in enumerate(closes):
    x = x0 + bw * (i + .5); up = c >= o; col = (40, 200, 120, 255) if up else (235, 60, 60, 255)
    cd.line([(x, Y(hi)), (x, Y(lo))], fill=col, width=4)
    cd.rectangle([x - bw * .32, Y(max(o, c)), x + bw * .32, Y(min(o, c)) + 3], fill=col)
# moving-average line
ma = [];
for i in range(n): w = closes[max(0, i - 6):i + 1]; ma.append(sum(c for *_, c in w) / len(w))
cd.line([(x0 + bw * (i + .5), Y(v)) for i, v in enumerate(ma)], fill=(255, 200, 60, 230), width=7, joint="curve")
gl = ch.filter(ImageFilter.GaussianBlur(14)); img.paste(gl, (0, 0), gl); img.paste(ch, (0, 0), ch)
# fade chart into the left text area
fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
for x in range(W): fd.line([(x, 0), (x, H)], fill=int(255 * max(0, min(1, (x - 900) / 500)) * 0 + 255 * max(0, min(1, (1500 - x) / 600))))
shade = Image.new("RGB", (W, H), (6, 8, 14)); img = Image.composite(shade, img, fade.point(lambda v: int(v * .78))); d = ImageDraw.Draw(img)

# metallic chip with glow (bottom-right), or gold bars
cx, cy, s = 2160, 1030, 1.6
if a.prop == "gold":
    gb = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g2 = ImageDraw.Draw(gb)
    for (dx, dy) in [(-260, 80), (0, 80), (260, 80), (-130, -60), (130, -60)]:
        x, y = cx + dx - 60, cy + dy - 40; w, h, tp = 250, 110, 170
        g2.polygon([(x - w/2, y + h/2), (x + w/2, y + h/2), (x + tp/2, y - h/2), (x - tp/2, y - h/2)], fill=(232, 182, 52, 255))
        g2.polygon([(x - tp/2, y - h/2), (x + tp/2, y - h/2), (x + tp/2 - 16, y - h/2 + 22), (x - tp/2 + 16, y - h/2 + 22)], fill=(255, 222, 120, 255))
        g2.polygon([(x + tp/2, y - h/2), (x + w/2, y + h/2), (x + w/2 - 26, y + h/2), (x + tp/2 - 16, y - h/2 + 22)], fill=(170, 120, 20, 255))
    gg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gg).ellipse([cx - 520, cy - 300, cx + 400, cy + 260], fill=(255, 190, 60, 120))
    gg = gg.filter(ImageFilter.GaussianBlur(90)); img.paste(gg, (0, 0), gg); img.paste(gb, (0, 0), gb); d = ImageDraw.Draw(img)
if a.prop == "barrel":  # shaded steel oil barrels with a fire glow behind
    gg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gg).ellipse([cx - 600, cy - 420, cx + 460, cy + 260], fill=(255, 110, 30, 150))
    gg = gg.filter(ImageFilter.GaussianBlur(110)); img.paste(gg, (0, 0), gg)
    br = Image.new("RGBA", (W, H), (0, 0, 0, 0)); b2 = ImageDraw.Draw(br)
    for (dx, dy, base) in [(-390, 40, (150, 28, 28)), (-90, 60, (30, 34, 42)), (210, 30, (150, 28, 28))]:
        x0b, y0b, wb, hb = cx + dx - 150, cy + dy - 240, 260, 400
        for i in range(wb):
            f = i / wb; light = 0.35 + 0.95 * max(0, 1 - abs(f - 0.32) / 0.5) ** 1.6
            col = tuple(min(255, int(c * light + 40 * max(0, 1 - abs(f - 0.3) / 0.08))) for c in base)
            b2.line([(x0b + i, y0b + 18), (x0b + i, y0b + hb - 18)], fill=col + (255,))
        b2.ellipse([x0b, y0b, x0b + wb, y0b + 40], fill=tuple(int(c * .7) for c in base) + (255,), outline=(200, 200, 205, 255), width=4)
        for fr in (.33, .66):
            yy = y0b + hb * fr; b2.line([(x0b, yy), (x0b + wb, yy)], fill=(15, 15, 18, 200), width=10); b2.line([(x0b, yy - 6), (x0b + wb, yy - 6)], fill=(230, 230, 235, 120), width=3)
        b2.ellipse([x0b, y0b + hb - 40, x0b + wb, y0b + hb], outline=(20, 20, 24, 255), width=4)
    img.paste(br, (0, 0), br); d = ImageDraw.Draw(img)
if a.prop == "house":  # lit 3D house at dusk with a rising red arrow (home-loan topics)
    gg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gg).ellipse([cx - 640, cy - 520, cx + 420, cy + 240], fill=(255, 150, 60, 130))
    gg = gg.filter(ImageFilter.GaussianBlur(110)); img.paste(gg, (0, 0), gg)
    hs = Image.new("RGBA", (W, H), (0, 0, 0, 0)); h2 = ImageDraw.Draw(hs)
    fw, fh, sw, x0h, y0h = 420, 300, 210, cx - 420, cy - 200
    h2.polygon([(x0h, y0h), (x0h + fw, y0h), (x0h + fw, y0h + fh), (x0h, y0h + fh)], fill=(236, 226, 208, 255))
    h2.polygon([(x0h + fw, y0h), (x0h + fw + sw, y0h - sw * .35), (x0h + fw + sw, y0h + fh - sw * .35), (x0h + fw, y0h + fh)], fill=(170, 158, 140, 255))
    h2.polygon([(x0h - 40, y0h + 10), (x0h + fw / 2, y0h - 190), (x0h + fw + 40, y0h + 10)], fill=(176, 70, 48, 255))
    h2.polygon([(x0h + fw / 2, y0h - 190), (x0h + fw / 2 + sw, y0h - 190 - sw * .35), (x0h + fw + sw + 30, y0h - sw * .35 + 8), (x0h + fw + 40, y0h + 10)], fill=(120, 44, 32, 255))
    for wx in (x0h + 50, x0h + fw - 140): h2.rectangle([wx, y0h + 70, wx + 90, y0h + 160], fill=(255, 205, 110, 255), outline=(90, 80, 70, 255), width=6)
    h2.rectangle([x0h + fw / 2 - 48, y0h + fh - 150, x0h + fw / 2 + 48, y0h + fh], fill=(96, 64, 44, 255))
    img.paste(hs, (0, 0), hs)
    ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); a2 = ImageDraw.Draw(ar); ax, ay = cx + 210, cy - 40
    a2.line([(ax - 260, ay + 200), (ax + 60, ay - 300)], fill=ACC + (255,), width=46)
    a2.polygon([(ax + 130, ay - 400), (ax - 30, ay - 330), (ax + 120, ay - 240)], fill=ACC + (255,))
    agl = ar.filter(ImageFilter.GaussianBlur(24)); img.paste(agl, (0, 0), agl); img.paste(ar, (0, 0), ar); d = ImageDraw.Draw(img)
chip = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c2 = ImageDraw.Draw(chip)
if a.prop in ("gold", "barrel", "house"): cx = -9999
chip = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c2 = ImageDraw.Draw(chip)
for k in range(7):
    o = -150 + k * 50
    for (xa, ya, xb, yb) in [(cx + o, cy - 210, cx + o, cy - 160), (cx + o, cy + 160, cx + o, cy + 210), (cx - 210, cy + o, cx - 160, cy + o), (cx + 160, cy + o, cx + 210, cy + o)]:
        c2.line([(xa, ya), (xb, yb)], fill=(200, 170, 90, 255), width=14)
c2.rounded_rectangle([cx - 165, cy - 165, cx + 165, cy + 165], 26, fill=(28, 30, 36, 255), outline=(120, 125, 135, 255), width=6)
for r in range(110, 0, -4):  # brushed metal die
    t = r / 110; c2.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], 14, fill=(int(150 + 80 * (1 - t)), int(150 + 75 * (1 - t)), int(160 + 70 * (1 - t)), 255))
c2.text((cx, cy), a.chip, font=F("k", 110), fill=(20, 22, 28, 255), anchor="mm")
cg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(cg).rounded_rectangle([cx - 230, cy - 230, cx + 230, cy + 230], 60, fill=ACC + (150,))
cg = cg.filter(ImageFilter.GaussianBlur(70)); img.paste(cg, (0, 0), cg); img.paste(chip, (0, 0), chip); d = ImageDraw.Draw(img)

# typography
def stroked(xy, text, font, fill, sw=10, anchor="ls"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
if a.tag:
    f = F("k", 58, a.tag); tw = d.textlength(a.tag, font=f); d.rounded_rectangle([110, 120, 110 + tw + 70, 210], 14, fill=ACC); d.text((145, 166), a.tag, font=f, fill=(255, 255, 255), anchor="lm")
ML_TOP = any("\u0d00" <= ch <= "\u0d7f" for ch in a.top); OFF_Y = 80 if ML_TOP else 0
tsz = 230
while d.textlength(a.top, font=F("k", tsz, a.top)) > 2380 and tsz > 120: tsz -= 6
stroked((100, 430), a.top, F("k", tsz, a.top), (255, 255, 255))
size = 470
while d.textlength(a.big, font=F("k", size)) > 1250: size -= 10
# big number with glow
gtxt = Image.new("L", (W, H), 0); ImageDraw.Draw(gtxt).text((90, 430 + OFF_Y + size * 0.92), a.big, font=F("k", size), fill=255, anchor="ls")
img.paste(ACC, (0, 0), gtxt.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .8))); d = ImageDraw.Draw(img)
stroked((90, 430 + OFF_Y + size * 0.92), a.big, F("k", size), ACC, 12)
sub = a.sub; fs = 96
while d.textlength(sub, font=F("k", fs, sub)) > 1500 and fs > 50: fs -= 4
yb = 430 + OFF_Y + size * 0.92 + a.subgap
tw = d.textlength(sub, font=F("k", fs, sub)); d.rounded_rectangle([90, yb - fs - 26, 90 + tw + 60, yb + 34], 18, fill=(255, 205, 40))
d.text((120, yb + (8 if sub != sub.encode("ascii","ignore").decode() else 0)), sub, font=F("k", fs, sub), fill=(12, 12, 16), anchor="ls", stroke_width=2, stroke_fill=(12, 12, 16))
d.text((W - 70, H - 50), "calcsouq.com", font=F("b", 44), fill=(200, 205, 215), anchor="rs")
img.resize((1280, 720), Image.LANCZOS).convert("RGB").save(a.out, quality=92); print(a.out)
