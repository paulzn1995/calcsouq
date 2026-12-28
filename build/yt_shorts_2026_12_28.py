"""YouTube Shorts, 28 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_28.py <n> out_silent.mp4      (n = 1 US strike on Cuba, yet gold fell ~1% to ~$3,600;
         2 rupee's sharpest one-day fall since July, $1 = ₹93.50; 3 in 4 days a US law bans Nvidia Blackwell AI chips for China;
         4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_28.py <n> --frame <t> out.png
Facts (checked 28 Dec 2026, two sources each) are in build/youtube/2026-12-28-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, en, big, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, vgrad, barrel, btc, candles)
from yt_shorts_2026_12_17 import head, medal, DOLLAR, RUPEE
from yt_shorts_2026_12_18 import aichip, goldbar
from yt_shorts_2026_12_22 import arrow, seesaw, gauge
from yt_shorts_2026_12_26 import calpage
from yt_shorts_2026_11_23 import GREY

UP = (20, 150, 85)

# ---------------- new prop: map pin with radar ripples (abstract sea + island, no real map) ----------------
def map_pin(img, cx, cy, s, t, label=""):
    """Dark shaded sea panel with a soft island blob, a red pin and pulsing ripples."""
    if s < .05: return
    w, h = int(640 * s), int(380 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(36 * s), 24, 140, (0, 14))
    sea = vgrad(w, h, (30, 70, 120), (10, 28, 60)); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(36 * s), fill=255)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); lay.paste(sea, (0, 0)); ld = ImageDraw.Draw(lay)
    for k in range(1, 6): ld.line([(0, k * h / 6), (w, k * h / 6)], fill=(255, 255, 255, 18), width=2)
    for k in range(1, 9): ld.line([(k * w / 9, 0), (k * w / 9, h)], fill=(255, 255, 255, 18), width=2)
    isl = Image.new("L", (w, h), 0); idr = ImageDraw.Draw(isl)
    pts = [(w * .12, h * .55), (w * .3, h * .44), (w * .5, h * .42), (w * .7, h * .5), (w * .88, h * .62), (w * .7, h * .62), (w * .45, h * .58), (w * .25, h * .62)]
    idr.polygon(pts, fill=255); isl = isl.filter(ImageFilter.GaussianBlur(6 * s))
    lay.paste(vgrad(w, h, (110, 170, 110), (60, 110, 70)), (0, 0), isl)
    img.paste(lay.convert("RGB"), (x0, y0), m)
    d = ImageDraw.Draw(img); px, py = x0 + w * .3, y0 + h * .46
    for k in range(3):
        q = (t * .7 + k / 3) % 1; r = 20 * s + q * 150 * s; a = int(200 * (1 - q))
        ImageDraw.Draw(img).ellipse([px - r, py - r * .6, px + r, py + r * .6], outline=mix((255, 90, 80), (20, 50, 90), q), width=max(2, int(5 * s)))
    d = ImageDraw.Draw(img); pr = 34 * s; bob = 6 * s * math.sin(t * 3)
    d.polygon([(px - pr * .7, py - pr * 1.4 + bob), (px + pr * .7, py - pr * 1.4 + bob), (px, py + bob)], fill=(200, 40, 40))
    d.ellipse([px - pr, py - pr * 2.4 + bob, px + pr, py - pr * .4 + bob], fill=(235, 60, 55)); d.ellipse([px - pr * .4, py - pr * 1.8 + bob, px + pr * .4, py - pr * 1.0 + bob], fill=WHITE)
    if label: d.text((cx, y0 + h - 44 * s), label, font=F("b", max(30, int(44 * s))), fill=WHITE, anchor="mm")

# ---------------- new prop: padlock (shaded steel shackle, gold body) ----------------
@functools.lru_cache(None)
def _lock():
    S = 3; w, h = 260 * S, 320 * S; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(12):  # shackle with a light-to-dark steel gradient
        c = mix((235, 238, 245), (110, 116, 130), k / 11); o = k * 1.2 * S
        d.arc([50 * S + o, 10 * S + o, 210 * S - o, 190 * S - o], 180, 360, fill=c, width=6 * S)
    for x in (50 * S, 186 * S): d.rectangle([x, 100 * S, x + 24 * S, 150 * S], fill=(170, 176, 190))
    body = vgrad(w, 180 * S, (250, 210, 90), (170, 110, 20)); m = Image.new("L", body.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, 180 * S - 1], 30 * S, fill=255)
    im.paste(body, (0, 140 * S), m); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 140 * S, w - 1, 152 * S], 6 * S, fill=(255, 240, 170))
    d.ellipse([110 * S, 200 * S, 150 * S, 240 * S], fill=(60, 40, 10)); d.polygon([(122 * S, 230 * S), (138 * S, 230 * S), (144 * S, 280 * S), (116 * S, 280 * S)], fill=(60, 40, 10))
    return im.resize((260, 320), Image.LANCZOS)

def padlock(img, cx, cy, s, rot=0.0):
    if s < .05: return
    p = _lock().resize((int(260 * s), int(320 * s)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    shadow(img, (cx - 110 * s, cy + 140 * s, cx + 110 * s, cy + 170 * s), 16, 16, 130, (0, 6)); img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)

# ---------------- Short 1: US strike on Cuba, yet gold fell ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:fail,3.0:pop,6.0:whoosh,6.6:hit,8.8:pop,12.0:swoosh,12.6:pop,14.0:tick*6,17.0:whoosh,17.3:pop,17.8:ding,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 2811)
    if t < 6.0:
        ml(img, "യുദ്ധ വാർത്ത വന്നിട്ടും", 320, t, -1, 100, WHITE); ml(img, "സ്വർണം വീണു?", 445, t, -1, 120, GOLD)
        big(img, "$" + inr(count(3646, 3600, t, -1.0, 2.4)), 650, t, -1, 230, CORAL)
        en(img, "Gold per ounce: down about 1% on 28 Dec", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "After a US strike on Cuba", t, 3.0, GOLD, INK, 56, 46)
        goldbar(img, W / 2, 1290 + 30 * ease(seg(t, .5, 2.4)), .95 * back(seg(t, -.8, .1)), -6 * ease(seg(t, .5, 2.4)))
        arrow(img, 860, 1200, .7 * back(seg(t, 1.6, 2.4)), False, RED); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്ത് സംഭവിച്ചു?", "What happened on Monday")
        mcard(img, 660, "ഹവാനയിൽ അമേരിക്കൻ ആക്രമണം", "US hit military sites at Havana port", t, 6.6, CORAL, "!", RED)
        mcard(img, 890, "ബിറ്റ്കോയിനും വീണു", "Bitcoin slipped below $48,000", t, 8.8, GOLD, "−3%", RED)
        map_pin(img, 400, 1310, .82 * back(seg(t, 6.2, 6.9)), t, "Caribbean · 28 Dec")
        btc(img, 880, 1310 + 14 * math.sin(t * 2), 95 * back(seg(t, 8.6, 9.3)), 0, .8 + .2 * math.cos(t * 1.7))
    elif t < 17.0:
        head(img, t, 12.0, "സ്വർണം എന്തുകൊണ്ട് വീണു?", "Why gold fell, not rose")
        mcard(img, 660, "എല്ലാവരും ഡോളറിലേക്ക്", "Dollar near a 21-month high", t, 12.6, GOLD, "106", UP)
        mcard(img, 890, "യുഎസ് പലിശ കൂടുമോ?", "Odds of a Fed hike in January", t, 14.0, CORAL, "85%", RED)
        gauge(img, W / 2, 1380, 200 * back(seg(t, 12.3, 13.0)) + 1, .85 * ease(seg(t, 14.0, 15.4)), "Hike odds")
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "എണ്ണയ്ക്ക് വലിയ മാറ്റമില്ല", "Cuba buys more oil than it produces", t, 17.3, LGREEN, "≈", UP)
        mcard(img, 890, "കേരളത്തിലെ സ്വർണ വില?", "Follows world gold + the rupee", t, 17.8, GOLD, "₹?", INK)
        goldbar(img, 380, 1320, .6 * back(seg(t, 17.1, 17.8)), 4 * math.sin(t * 1.4)); barrel(img, 740, 1310, .55 * back(seg(t, 17.2, 17.9)))
    else: img = end_card(img, t, END)
    src(img, "Sources: Yahoo Finance, The National, BeInCrypto, Swingfolio · 28 Dec 2026 · education only", t); return img

# ---------------- Short 2: rupee's sharpest one-day fall since July ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:pop,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.3:ding,17.8:fail,21.0:success"
def short2(t, ig=False):
    img = scene_bg(t, "sunset", 2822); tilt = 4 + 12 * ease(seg(t, 1.0, 2.6))
    if t < 6.0:
        ml(img, "ഒറ്റ ദിവസം കൊണ്ട്", 320, t, -1, 104, WHITE); ml(img, "രൂപ കുത്തനെ വീണു!", 445, t, -1, 112, GOLD)
        big(img, f"₹{count(92.94, 93.50, t, -1.0, 2.4):.2f}", 650, t, -1, 250, WHITE)
        en(img, "1 US dollar in rupees, 28 Dec 2026", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "Sharpest one-day fall since July", t, 3.0, GOLD, INK, 54, 46)
        seesaw(img, W / 2, 1320, .9 * back(seg(t, -.8, 0)), tilt, t); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്തുകൊണ്ട്?", "Why the rupee fell")
        mcard(img, 660, "മാസാവസാനം ഡോളർ വാങ്ങൽ", "Oil firms, importers bought $", t, 6.6, CORAL, "$↑", RED)
        mcard(img, 890, "ലോകമെങ്ങും ഡോളർ ശക്തം", "Dollar index above 106", t, 8.8, GOLD, "106", RED)
        barrel(img, 330, 1310, .72 * back(seg(t, 6.2, 6.9)))
        medal(img, 760, 1300 + 12 * math.sin(t * 2), 120 * back(seg(t, 8.6, 9.3)), DOLLAR, .8 + .2 * math.cos(t * 1.6))
    elif t < 17.0:
        head(img, t, 12.0, "1,000 ഡോളറിന് എത്ര രൂപ?", "What $1,000 costs in rupees")
        money_panel(img, t, "Friday ₹92,940 → Monday", 92940, 93500, "About ₹560 more in one day", RED)
        en(img, "Experts watch the ₹94 level next", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3): medal(img, 270 + k * 270, 1330 + 14 * math.sin(t * 2 + k), 108 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), DOLLAR if k % 2 == 0 else RUPEE, .8 + .2 * math.cos(t * 1.6 + k))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "നാട്ടിലേക്ക് $1,000 അയച്ചാൽ", "Money sent home: vs Friday", t, 17.3, LGREEN, "+₹560", UP)
        mcard(img, 890, "ഫോൺ, എണ്ണ, വിദേശ പഠനം", "Imports and fees abroad cost more", t, 17.8, RED, "↑", RED)
        seesaw(img, W / 2, 1330, .7 * back(seg(t, 17.1, 17.8)), 16, t)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Business Standard, Business Today, Zee Business, Marketcalls · 28 Dec 2026 · example maths", t); return img

def ig_end(img, t, t0):
    ml(img, "പണം അയക്കുന്നവർക്ക് ഷെയർ ചെയ്യൂ", 450, t, t0, 76, WHITE); ml(img, "₹94 കടക്കുമോ?", 575, t, t0 + .1, 92, GOLD)
    en(img, "Share with someone who sends money home", 700, t, t0 + .2, 46, WHITE); pill(img, W / 2, 830, "Comment: will it cross ₹94?", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    for k in range(2): medal(img, 400 + k * 280, 1330 + 14 * math.sin(t * 2 + k), 100 * back(seg(t, t0 + .2 + .15 * k, t0 + .8 + .15 * k)), DOLLAR if k == 0 else RUPEE, .8 + .2 * math.cos(t * 1.6 + k))
    return img

# ---------------- Short 3: in 4 days, Nvidia's top AI chip is banned for China ----------------
S3_CUES = "0:boom,0.2:tick*4,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:fail,12.0:swoosh,12.6:hit,14.0:pop,17.0:whoosh,17.3:pop,17.8:ding,21.0:success"
def short3(t):
    img = scene_bg(t, "mint", 2833)
    if t < 6.0:
        ml(img, "4 ദിവസം കഴിഞ്ഞാൽ", 320, t, -1, 104, WHITE); ml(img, "ഈ AI ചിപ്പ് ചൈനയ്ക്കില്ല!", 445, t, -1, 100, GOLD)
        n = max(4, 8 - int(4 * ease(seg(t, -1.0, 2.4))))
        big(img, f"{n} days", 650, t, -1, 230, WHITE)
        en(img, "Nvidia Blackwell: no sales to China", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "New US law from 1 Jan 2027", t, 3.0, GOLD, INK, 54, 46)
        aichip(img, 430, 1310, .8 * back(seg(t, -.8, .1))); padlock(img, 700, 1330, .75 * back(seg(t, 1.8, 2.5)), -8 + 8 * ease(seg(t, 1.8, 2.6)))
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ട്രംപ് ഒപ്പിട്ടില്ല, എന്നിട്ടും", "Trump won't sign: it becomes law anyway")
        mcard(img, 660, "എല്ലാവരും അനുകൂലിച്ചു", "Passed Congress unanimously", t, 6.6, GOLD, "✓", UP)
        mcard(img, 890, "ചൈന തിരിച്ചടിക്കുമെന്ന്", "Beijing warns of countermeasures", t, 8.8, CORAL, "!", RED)
        calpage(img, W / 2, 1320, .75 * back(seg(t, 6.2, 6.9)), "1", "JAN")
    elif t < 17.0:
        head(img, t, 12.0, "വിപണി എങ്ങനെ കണ്ടു?", "How markets took it, 28 Dec")
        mcard(img, 660, "യുഎസ് ടെക് ഓഹരികൾ", "Nasdaq futures, pre-open", t, 12.6, CORAL, "−1.1%", RED)
        mcard(img, 890, "ചിപ്പ് കമ്പനി ഓഹരികൾ വീണു", "Chip stocks fell on the news", t, 14.0, GOLD, "↓", RED)
        candles(img, 220, 1150, 640, 270, seg(t, 12.4, 15.0))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "US ടെക് ഫണ്ട് ഉണ്ടോ?", "Nasdaq funds can swing more", t, 17.3, GOLD, "↕", INK)
        mcard(img, 890, "AI ചിപ്പ് യുദ്ധം തുടരും", "Watch China's reply after 1 Jan", t, 17.8, CORAL, "1 Jan", INK)
        aichip(img, 430, 1310, .6 * back(seg(t, 17.1, 17.8))); padlock(img, 700, 1330, .55 * back(seg(t, 17.2, 17.9)), 3 * math.sin(t * 1.5))
    else: img = end_card(img, t, END)
    src(img, "Sources: AP (Korea Times), ABC News, Outlook India, Yahoo Finance · 27–28 Dec 2026", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short2(t, True), S2_CUES)}

if __name__ == "__main__":
    fn, cues = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--cues": print(cues); sys.exit()
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
