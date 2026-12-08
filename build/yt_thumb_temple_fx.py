"""Extra polish for the Temple thumbnail: lift the face, make the device glow, add a scan beam into the head and an arrow from the price.
Usage: python3 yt_thumb_temple_fx.py base.jpg out.jpg"""
import sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

base, out = sys.argv[1], sys.argv[2]
S = 2; W, H = 1280 * S, 720 * S
im = Image.open(base).convert("RGB").resize((W, H), Image.LANCZOS)
CX, CY = 1012 * S, 294 * S  # device centre
GOLD = (255, 205, 40)

# 1. lift the right half (face) a little, warm key light around the device
lift = ImageEnhance.Brightness(im).enhance(1.35)
lift = ImageEnhance.Contrast(lift).enhance(1.10)
mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
md.ellipse([CX - 900, CY - 650, CX + 700, CY + 900], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(260))
im = Image.composite(lift, im, mask).convert("RGBA")

def glow_layer(draw_fn, blur):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(lay)); return lay.filter(ImageFilter.GaussianBlur(blur))

# 2. warm halo behind the device
im.alpha_composite(glow_layer(lambda d: d.ellipse([CX - 260, CY - 260, CX + 260, CY + 260], fill=GOLD + (80,)), 120))

# 3. scan beams fanning from the device into the head (towards the brain, left/up)
def beams(d, a):
    for ang, ln in [(-160, 520), (-178, 640), (164, 560), (-145, 420)]:
        r = math.radians(ang); x2, y2 = CX + ln * math.cos(r), CY + ln * math.sin(r)
        d.line([(CX, CY), (x2, y2)], fill=(120, 230, 255, a), width=10)
    for k, rr in enumerate((150, 240, 330)):
        d.arc([CX - rr, CY - rr, CX + rr, CY + rr], 140, 220, fill=(120, 230, 255, a - 30 * k), width=7)

crisp = Image.open(base).convert('RGB').resize((W, H), Image.LANCZOS)
crisp = ImageEnhance.Contrast(ImageEnhance.Brightness(crisp).enhance(1.15)).enhance(1.25).convert('RGBA')
m2 = Image.new('L', (W, H), 0); ImageDraw.Draw(m2).ellipse([CX - 62, CY - 70, CX + 62, CY + 70], fill=255)
im = Image.composite(crisp, im, m2.filter(ImageFilter.GaussianBlur(6)))
# 4. crisp ring around the device
ring = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
R = 92; rd.ellipse([CX - R, CY - R, CX + R, CY + R], outline=GOLD + (255,), width=10)
im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(ring)

# 5. curved arrow from the price to the ring
def bez(p0, p1, p2, n=60):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]
p0, p1, p2 = (1300 * 1, 860), (1560, 760), (CX - R - 40, CY + 60)
pts = bez(p0, p1, p2)
def arrow(d, col, w):
    d.line(pts, fill=col, width=w, joint="curve")
    (x1, y1), (x2, y2) = pts[-6], pts[-1]; a = math.atan2(y2 - y1, x2 - x1); L = 70
    d.polygon([(x2 + 18 * math.cos(a), y2 + 18 * math.sin(a)),
               (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)),
               (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))], fill=col)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); arrow(ImageDraw.Draw(sh), (0, 0, 0, 200), 26); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); arrow(ImageDraw.Draw(ar), GOLD + (255,), 16); im.alpha_composite(ar)

# 6. subtle overall vignette for depth
vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse([-W * .15, -H * .25, W * 1.15, H * 1.25], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(220))
dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); im = Image.composite(im, Image.blend(im, dark, .45), vig)
im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=94); print(out)
