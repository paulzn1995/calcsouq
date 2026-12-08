"""YouTube Short, 8 Dec 2026: Temple, Deepinder Goyal's ₹85,000 head wearable (Malayalam + English, text + music, no narration).
1080x1920, 33 s, reading pace (every line >= 3 s, at most 2 new items at once, end card 4 s). Text kept between y 250 and 1540.
Look: cinematic stills from the long video (vertical crop, slow push-in, dark grade) with a gold glow on the device.
Facts: build/youtube/long/2026-12-08-temple-wearable-deepinder-goyal-malayalam/sources.md
Render:  python3 build/yt_short_temple_2026_12_08.py out_silent.mp4      |  --frame <t> out.png   |  --ig out_silent.mp4 (Instagram end)
"""
import sys, os, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from PIL import ImageEnhance
from yt_shorts_2026_11_23 import ml, en, big, card, panel, GREY
from yt_shorts_2026_12_08 import end_card, src

DUR = 33.0
END = 29.0
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "reel_assets/2026-12-08-temple")
TEAL = (40, 190, 200); AMBER = (245, 160, 40)
_PH = {}
def photo(key, t, t0, t1, fx=.5, z0=1.0, z1=1.12):
    """vertical crop of a still around x-fraction fx, slow push-in, dark grade"""
    if key not in _PH:
        im = Image.open(os.path.join(IMG, key + ".png")).convert("RGB"); s = H * 1.15 / im.height
        _PH[key] = im.resize((int(im.width * s), int(H * 1.15)), Image.LANCZOS)
    im = _PH[key]; p = ease(seg(t, t0, t1)) * .6 + seg(t, t0, t1) * .4; z = lerp(z0, z1, p)
    vw, vh = W / z * 1.0, H / z * 1.0; cx = min(max(im.width * fx, vw / 2), im.width - vw / 2); cy = im.height / 2
    out = im.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.BILINEAR)
    out = ImageEnhance.Brightness(out).enhance(.78)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(0, H, 6):  # top and bottom darkening for text
        a = int(205 * max(0, 1 - y / 760) ** 1.4 + 170 * max(0, (y - 1080) / 840) ** 1.3)
        d.rectangle([0, y, W, y + 6], fill=(4, 10, 16, min(a, 230)))
    out.paste(ov, (0, 0), ov); return out

def gold_ring(img, cx, cy, t, r=90):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pulse = .5 + .5 * math.sin(t * 3)
    d.ellipse([cx - r * 2, cy - r * 2, cx + r * 2, cy + r * 2], fill=(245, 195, 60, int(60 + 50 * pulse)))
    img.paste(lay.filter(ImageFilter.GaussianBlur(50)), (0, 0), lay.filter(ImageFilter.GaussianBlur(50)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rr = r + 14 * pulse; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(245, 195, 60, 255), width=8)
    img.paste(lay, (0, 0), lay)

def pebble_draw(img, cx, cy, rx=62, ry=42):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(14, 0, -1):
        f = i / 14; col = (int(140 + 115 * (1 - f)), int(100 + 110 * (1 - f)), int(20 + 60 * (1 - f)))
        d.ellipse([cx - rx * f - (1 - f) * 18, cy - ry * f - (1 - f) * 14, cx + rx * f - (1 - f) * 18, cy + ry * f - (1 - f) * 14], fill=col + (255,))
    img.paste(lay, (0, 0), lay)

def bars(img, t, t0):
    """company study: correlation with brain vs scalp in the tilt test"""
    if not panel(img, (110, 640, 970, 1180), t, t0): return
    d = ImageDraw.Draw(img)
    d.text((W / 2, 715), "Tilt test · correlation", font=F("k", 50), fill=INK, anchor="mm")
    for j, (nm, v, col) in enumerate((("Brain", .91, GREEN), ("Scalp", .49, RED))):
        y = 830 + j * 170; g = ease(seg(t, t0 + .6 + j * 1.2, t0 + 1.6 + j * 1.2))
        d.text((170, y), nm, font=F("k", 52), fill=INK, anchor="lm")
        d.rounded_rectangle([370, y - 34, 910, y + 34], 34, fill=(230, 232, 238))
        if g > 0: d.rounded_rectangle([370, y - 34, 370 + max(68, 540 * v * g), y + 34], 34, fill=col)
        if g > .9: d.text((370 + 540 * v - 20, y), f"{v:.2f}", font=F("k", 46), fill=WHITE, anchor="rm")
    d.text((W / 2, 1130), "1 = perfect match", font=F("b", 38), fill=(110, 112, 122), anchor="mm")

CUES = "0:boom,0.3:hit,2.4:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.6:pop,13.8:tick*6,18.0:whoosh,18.6:pop,20.6:pop,24.0:swoosh,24.6:pop,26.2:pop,29.0:success"
def frame(t, ig=False):
    if t < 6.0:
        img = photo("S01A", t, 0, 6.4, .47, 1.0, 1.10)
        k = lerp(1.0, 1.10, ease(seg(t, 0, 6.4)) * .6 + seg(t, 0, 6.4) * .4); sc = H * 1.15 / 571
        cx = W / 2 + (480 * sc - 1024 * sc * .47) * k; cy = H / 2 + (232 * sc - 571 * sc / 2) * k
        if t > .4: gold_ring(img, cx, cy, t, 95)
        ml(img, "തലയിൽ ഒട്ടിക്കുന്ന", 300, t, -1, 96, WHITE)
        ml(img, "₹85,000-ന്റെ ഉപകരണം!", 420, t, -.8, 96, GOLD)
        en(img, "Zomato founder Deepinder Goyal's 'Temple'", 1290, t, 1.2, 46, WHITE)
        if t > 2.4: pill(img, W / 2, 1420, "What does it really do?", t, 2.4, GOLD, INK, 50, 44)
    elif t < 12.0:
        img = photo("S07A", t, 6.0, 12.4, .5, 1.04, 1.14)
        ml(img, "ഇത് എന്ത് അളക്കും?", 320, t, 6.0, 100, WHITE)
        en(img, "Claim: blood flow to your brain", 440, t, 6.2, 54, GOLD)
        card(img, 1150, "BrainFlow · HR · HRV · sleep", 1, t, 6.6, GOLD)
        card(img, 1350, "Voice AI with no microphone", 2, t, 8.4, GOLD)
    elif t < 18.0:
        img = photo("S09A", t, 12.0, 18.4, .5, 1.0, 1.08)
        ml(img, "തെളിവ് ഉണ്ടോ?", 320, t, 12.0, 104, WHITE)
        en(img, "The company's study: 60 people", 440, t, 12.2, 54, GOLD)
        bars(img, t, 12.6)
        if t > 15.0: pill(img, W / 2, 1360, "Goyal & Boas among its authors", t, 15.0, AMBER, INK, 46, 40)
    elif t < 24.0:
        img = photo("S05A", t, 18.0, 24.4, .5, 1.02, 1.12)
        ml(img, "ഡോക്ടർമാർ പറയുന്നത്", 320, t, 18.0, 96, WHITE)
        en(img, "What doctors say", 440, t, 18.2, 54, GOLD)
        card(img, 1150, "No independent proof yet", 1, t, 18.6, RED)
        card(img, 1350, "Wellness device, not medical", 2, t, 20.6, RED)
    elif t < END:
        img = photo("S14A", t, 24.0, 29.4, .5, 1.0, 1.1)
        ml(img, "വാങ്ങണോ, കാത്തിരിക്കണോ?", 320, t, 24.0, 92, WHITE)
        en(img, "Buy now or wait?", 440, t, 24.2, 54, GOLD)
        card(img, 1150, "₹85,000 once · no subscription", 1, t, 24.6, GOLD)
        card(img, 1350, "Pre-order · ships early 2027", 2, t, 26.2, GOLD)
    else:
        img = photo("S01B", t, END, DUR + .4, .5, 1.0, 1.06)
        ov = Image.new("RGBA", (W, H), (4, 10, 16, 150)); img.paste(ov, (0, 0), ov)
        if ig:
            ml(img, "നിങ്ങൾ ധരിക്കുമോ?", 450, t, END, 96, WHITE)
            en(img, "Would you wear it? Comment below", 580, t, END + .2, 50, GOLD)
            ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 760, t, END + .5, 70, WHITE)
            ml(img, "മുഴുവൻ വീഡിയോ YouTube-ൽ", 890, t, END + .8, 66, GREY)
        else:
            ml(img, "മുഴുവൻ വീഡിയോ ചാനലിൽ", 450, t, END, 92, WHITE)
            ml(img, "ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 575, t, END + .2, 86, GOLD)
            pill(img, W / 2, 720, "SUBSCRIBE", t, END + .5, (230, 33, 23), WHITE, 62, 60)
            ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 870, t, END + .8, 70, WHITE)
            en(img, "Full 15-min Malayalam explainer on our channel", 990, t, END + 1.0, 46, GREY, "s")
            if t > END + 1.2: ImageDraw.Draw(img).text((W / 2, 1110), "calcsouq.com", font=F("k", 64), fill=GOLD, anchor="mm")
        if t > END + .3: gold_ring(img, W / 2, 1330, t, 70); pebble_draw(img, W / 2, 1330)
    src(img, "Sources: Temple preprint (Sept 2026), Business Today, Deccan Herald, TechCrunch", t)
    return img

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--frame": frame(float(a[1])).convert("RGB").save(a[2]); sys.exit()
    ig = a[0] == "--ig"; out = a[-1]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS, ig).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
