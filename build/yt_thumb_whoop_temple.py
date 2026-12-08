"""Thumbnail for 'WHOOP vs Temple' (1280x720): title on top, the two devices across the bottom with their prices."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 2560, 1440
INTER = "/usr/share/fonts/opentype/inter/"; ML = "fonts/Manjari-Bold.ttf"
def F(n, s): return ImageFont.truetype(INTER + n + ".otf", s)
def MF(s): return ImageFont.truetype(ML, s, layout_engine=ImageFont.Layout.RAQM)
src = Image.open("reel_assets/2026-12-08-whoop-vs-temple/WTDUEL.png").convert("RGB")
ph = src.crop((40, 120, 1000, 560)).resize((W, int(W * 440 / 960)), Image.LANCZOS)
ph = ImageEnhance.Brightness(ph).enhance(1.25); ph = ImageEnhance.Contrast(ph).enhance(1.15); ph = ImageEnhance.Color(ph).enhance(1.1)
img = Image.new("RGB", (W, H), (6, 12, 22)); y0 = H - ph.height + 60
mask = Image.linear_gradient("L").resize((W, ph.height)); mask = mask.point(lambda v: min(255, int(v * 2.2)))
img.paste(ph, (0, y0), mask); img = img.convert("RGBA")
def text(xy, t, f, fill, sw=10, anchor="mm", glow=None):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((xy[0] + 8, xy[1] + 14), t, font=f, fill=(0, 0, 0, 190), anchor=anchor)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, t, font=f, fill=glow + (140,), anchor=anchor); img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    ImageDraw.Draw(img).text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(6, 12, 26))
def pill(cx, cy, t, f, bg, fg=(8, 14, 20)):
    d = ImageDraw.Draw(img); w = d.textlength(t, font=f); h = f.size + 50
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((cx - w / 2 - 50 + 8, cy - h / 2 + 14, cx + w / 2 + 50 + 8, cy + h / 2 + 14), h // 2, fill=(0, 0, 0, 170))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - w / 2 - 50, cy - h / 2, cx + w / 2 + 50, cy + h / 2), h // 2, fill=bg)
    d.text((cx, cy + 4), t, font=f, fill=fg, anchor="mm")
TEAL = (46, 196, 214); GOLD = (245, 195, 0)
# title
x = W / 2; tf = F("Inter-Black", 200)
d = ImageDraw.Draw(img); wl = d.textlength("WHOOP ", font=tf); wv = d.textlength("vs ", font=F("Inter-Black", 140)); wr = d.textlength("TEMPLE", font=tf)
x0 = (W - (wl + wv + wr)) / 2
text((x0, 250), "WHOOP", tf, TEAL, anchor="lm", glow=TEAL)
text((x0 + wl, 262), "vs", F("Inter-Black", 140), (255, 255, 255), anchor="lm")
text((x0 + wl + wv, 250), "TEMPLE", tf, GOLD, anchor="lm", glow=GOLD)
text((W / 2, 480), "ഏത് വാങ്ങണം?", MF(170), (255, 255, 255))
# price tags over the devices (device centres from the crop: band ~x 0.36W, pebble ~x 0.73W)
pill(int(W * .27), 1090, "₹21,990 / yr", F("Inter-Black", 96), TEAL)
pill(int(W * .66), 1090, "₹85,000", F("Inter-Black", 96), GOLD)
ImageDraw.Draw(img).text((W - 60, H - 48), "calcsouq.com", font=F("Inter-Bold", 46), fill=(235, 238, 245), anchor="rs", stroke_width=3, stroke_fill=(0, 0, 0))
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=93); print(sys.argv[1])
