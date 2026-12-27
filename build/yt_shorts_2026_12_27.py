"""YouTube Shorts, 27 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_27.py <n> out_silent.mp4      (n = 1 phones up to +₹10,000 because AI eats memory chips,
         2 foreign investors sold ₹13,800 crore in a week, Sensex −1,475; 3 will oil get cheaper in 2027? EIA $77; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_27.py <n> --frame <t> out.png
Facts (checked 27 Dec 2026, two sources each) are in build/youtube/2026-12-27-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, en, big, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, vgrad, barrel, pump, candles)
from yt_shorts_2026_12_17 import head, handset
from yt_shorts_2026_12_18 import aichip, tanker
from yt_shorts_2026_12_19 import vbars
from yt_shorts_2026_12_22 import arrow
from yt_shorts_2026_11_23 import GREY, coin3d

UP = (20, 150, 85)

# ---------------- new prop: memory (RAM) stick ----------------
@functools.lru_cache(None)
def _ram():
    """Shaded green circuit board with black memory chips and gold contacts (drawn at 3x)."""
    S = 3; w, h = 420, 120; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); m = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(m); md.rounded_rectangle([0, 0, w * S - 1, (h - 22) * S], 8 * S, fill=255); md.rectangle([10 * S, (h - 30) * S, (w - 10) * S, h * S - 1], fill=255)
    md.rectangle([196 * S, (h - 22) * S, 214 * S, h * S], fill=0)  # key notch
    im.paste(vgrad(w * S, h * S, (40, 150, 90), (10, 70, 40)), (0, 0), m); d = ImageDraw.Draw(im)
    for i in range(4):
        x = (24 + i * 98) * S; c = vgrad(80 * S, 56 * S, (60, 64, 76), (12, 14, 20)); im.paste(c, (x, 16 * S))
        d.rectangle([x + 6 * S, 20 * S, x + 30 * S, 24 * S], fill=(110, 116, 130))
    for k in range(38):
        x = (16 + k * 10.3) * S
        if 194 * S < x < 214 * S: continue
        d.rectangle([x, (h - 20) * S, x + 6 * S, (h - 3) * S], fill=(236, 190, 70))
    hl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).rectangle([0, 0, w * S, 8 * S], fill=(255, 255, 255, 50)); hl.putalpha(ImageChops.multiply(hl.getchannel("A"), m)); im.alpha_composite(hl)
    return im.resize((w, h), Image.LANCZOS)

def ram(img, cx, cy, s, rot=0.0):
    if s < .05: return
    p = _ram().resize((int(420 * s), int(120 * s)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    shadow(img, (cx - 190 * s, cy + 70 * s, cx + 190 * s, cy + 90 * s), 14, 14, 110, (0, 6)); img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)

def ram_flow(img, t, t0, cx_to=800, cy=1320):
    """Memory sticks slide from the phone side (left) into the AI chip (right) and loop."""
    if t < t0: return
    for k in range(3):
        q = ((t - t0) * .45 + k / 3) % 1
        x = 160 + q * (cx_to - 160); a = min(1, q * 5, (1 - q) * 5)
        ram(img, x, cy - 150 + 120 * k - 40 * math.sin(q * math.pi), .42 * a, -8 + 16 * q)

# ---------------- Short 1: phones up to +₹10,000 because AI eats memory chips ----------------
S1_CUES = "0:boom,0.2:coin*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:pop,12.0:swoosh,12.6:riser,14.0:hit,17.0:whoosh,17.3:pop,17.8:ding,21.0:success"
def short1(t, ig=False):
    img = scene_bg(t, "sunset", 2711)
    if t < 6.0:
        ml(img, "ഫോൺ വില കൂടുന്നു!", 320, t, -1, 104, WHITE); ml(img, "കാരണം AI?", 445, t, -1, 116, GOLD)
        big(img, "+₹" + inr(count(0, 10000, t, -1.0, 2.4)), 650, t, -1, 240, WHITE)
        en(img, "Galaxy S25 Ultra: ₹1,19,999 → ₹1,29,999", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Price hike from 1 Dec 2026", t, 3.0, GOLD, INK, 56, 46)
        handset(img, W / 2, 1300 + 10 * math.sin(t * 2), .8 * back(seg(t, -.8, .1)), "₹1.3L", True, 4 * math.sin(t * 1.3)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "മറ്റ് ഫോണുകളും കൂടി", "Other phones went up too")
        mcard(img, 660, "മോട്ടോ Edge 70 Fusion", "₹30,999 → ₹37,999", t, 6.6, GOLD, "+₹7,000", RED)
        mcard(img, 890, "ബജറ്റ് ഫോണുകളും", "Poco C81: now ₹14,499", t, 8.8, CORAL, "+₹1,000", RED)
        handset(img, 380, 1310, .62 * back(seg(t, 6.3, 7.0)), "+₹7K", False, -6); handset(img, 700, 1310, .62 * back(seg(t, 8.6, 9.3)), "+₹1K", False, 6)
    elif t < 17.0:
        head(img, t, 12.0, "എന്തുകൊണ്ട്?", "Why: AI is eating memory chips")
        mcard(img, 660, "AI ഡാറ്റാ സെന്ററുകൾ ചിപ്പ് വാങ്ങുന്നു", "AI data centres buy up memory (RAM)", t, 12.6, GOLD)
        mcard(img, 890, "രൂപ ദുർബലം, പാർട്സിന് ചെലവ്", "Weak rupee: imported parts cost more", t, 14.0, CORAL)
        aichip(img, 830, 1310, .62 * back(seg(t, 12.3, 13.0))); ram_flow(img, t, 12.6, 760, 1330)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഒരേ ഫോണിന് 8.3% കൂടുതൽ", "₹10,000 more on ₹1,19,999", t, 17.3, GOLD, "+8.3%", RED)
        mcard(img, 890, "2027-ലും കൂടാമെന്ന് വിദഗ്ധർ", "Analysts expect more rises in 2027", t, 17.8, CORAL, "↑", RED)
        ram(img, W / 2, 1310, .9 * back(seg(t, 17.1, 17.8)), 6 * math.sin(t * 1.5))
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Business Today (3 Dec), Gizbot (18 Dec), Counterpoint, IDC · Dec 2026 · education only", t); return img

def ig_end(img, t, t0):
    ml(img, "ഫോൺ വാങ്ങുന്നവർക്ക് അയച്ചു കൊടുക്കൂ", 450, t, t0, 78, WHITE); ml(img, "നിങ്ങളുടെ ഫോൺ ഏതാണ്?", 575, t, t0 + .1, 88, GOLD)
    en(img, "Send this to someone buying a phone", 700, t, t0 + .2, 48, WHITE); pill(img, W / 2, 830, "Comment: which phone do you use?", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    handset(img, W / 2, 1330, .55 * back(seg(t, t0 + .2, t0 + .8)), "?", True); return img

# ---------------- Short 2: foreign investors sold ₹13,800 crore in a week ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:fail,3.0:pop,6.0:whoosh,6.6:hit,8.8:pop,12.0:swoosh,12.6:tick*6,14.0:ding,17.0:whoosh,17.3:pop,17.8:pop,21.0:success"
def short2(t):
    img = scene_bg(t, "night", 2722)
    if t < 6.0:
        ml(img, "വിദേശികൾ ഒരാഴ്ചയിൽ", 320, t, -1, 104, WHITE); ml(img, "വിറ്റത് എത്ര?", 445, t, -1, 116, GOLD)
        big(img, "₹" + inr(count(0, 13800, t, -1.0, 2.4)) + " Cr", 650, t, -1, 220, CORAL)
        en(img, "Foreign investors sold Indian shares", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Week to 24 Dec 2026", t, 3.0, GOLD, INK, 56, 46)
        candles(img, 170, 1130, 740, 330, seg(t, -.6, 2.4)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "സെൻസെക്സ് വീണു", "Indian shares fell")
        mcard(img, 660, "സെൻസെക്സ് ഒരാഴ്ചയിൽ", "Closed at 82,179 (−1.76%)", t, 6.6, CORAL, "−1,475", RED)
        mcard(img, 890, "നിഫ്റ്റി", "Closed at 25,280 (−1.74%)", t, 8.8, GOLD, "−448", RED)
        arrow(img, W / 2, 1300 + 12 * math.sin(t * 2.4), 1.1 * back(seg(t, 6.6, 7.3)), False, RED)
    elif t < 17.0:
        head(img, t, 12.0, "അപ്പോൾ ആരാണ് വാങ്ങിയത്?", "Who bought? Indian funds")
        vbars(img, t, 12.6, [("FIIs sold", 13800, "₹13,800 Cr"), ("DIIs bought", 13400, "₹13,400 Cr")], zero=1060, maxh=360, col=[RED, UP])
        en(img, "Mutual funds, insurers: took 97% of the selling", 1250, t, 14.0, 46, WHITE, "s")
        for k in range(3):
            r = 56 * back(seg(t, 14.2 + .15 * k, 14.8 + .15 * k))
            if r > 4: coin3d(img, 360 + k * 180, 1390 + 12 * math.sin(t * 2.5 + k), r)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "₹1 ലക്ഷം ഇൻഡക്സ് ഫണ്ടിൽ", "1 week, on paper (−1.76%)", t, 17.3, CORAL, "−₹1,760", RED)
        mcard(img, 890, "അടുത്ത ആഴ്ച ശ്രദ്ധിക്കാൻ", "US Fed minutes, F&O expiry", t, 17.8, GOLD, "30 Dec", INK)
        candles(img, 220, 1150, 640, 260, 1.0)
    else: img = end_card(img, t, END)
    src(img, "Sources: Upstox, Business Standard, IndiaIPO, NewKerala · week to 24 Dec 2026 · education only", t); return img

# ---------------- Short 3: will oil get cheaper in 2027? ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:pop,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.3:ding,17.8:fail,21.0:success"
def short3(t):
    img = scene_bg(t, "mint", 2733)
    if t < 6.0:
        ml(img, "2027-ൽ എണ്ണ വില", 320, t, -1, 108, WHITE); ml(img, "കുറയുമോ?", 445, t, -1, 120, GOLD)
        big(img, f"${round(count(96, 77, t, -1.0, 2.4))}", 650, t, -1, 280, LGREEN)
        en(img, "EIA forecast: Brent, Oct–Dec 2027", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Brent on 24 Dec: $90.80", t, 3.0, GOLD, INK, 56, 46)
        for k, x in enumerate((330, 540, 750)): barrel(img, x, 1300 + 8 * math.sin(t * 2 + k), .62 * back(seg(t, -.8 + .15 * k, .1 + .15 * k)))
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്തുകൊണ്ട്?", "Why: more oil than buyers")
        mcard(img, 660, "ആവശ്യത്തിലും കൂടുതൽ എണ്ണ", "IEA: 2.5m barrels a day extra", t, 6.6, GOLD, "+2.5m", UP)
        mcard(img, 890, "ശരാശരി വില കുറയും", "EIA: 2027 average forecast", t, 8.8, LGREEN, "$85", UP)
        tanker(img, W / 2 + 60 * math.sin(t * .6), 1320, .62 * back(seg(t, 6.2, 6.9)), t)
    elif t < 17.0:
        head(img, t, 12.0, "ഇന്നത്തേക്കാൾ എത്ര കുറവ്?", "Today vs the late-2027 forecast")
        money_panel(img, t, "Brent: 24 Dec → EIA Q4 2027", 90.8, 77, "About 15% cheaper, if it holds", UP, fmt=lambda v: f"${v:.2f}")
        en(img, "A forecast, not a promise", 1110, t, 14.0, 48, WHITE, "s")
        pump(img, W / 2, 1330, .5 * back(seg(t, 12.2, 12.9)), "↓")
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഇന്ധനം, യാത്ര, വിലക്കയറ്റം", "Fuel, fares and prices could ease", t, 17.3, LGREEN, "↓", UP)
        mcard(img, 890, "യുദ്ധം വീണ്ടും വന്നാൽ?", "IEA bad case: shortage again", t, 17.8, CORAL, "!", RED)
        barrel(img, W / 2, 1310, .6 * back(seg(t, 17.1, 17.8)))
    else: img = end_card(img, t, END)
    src(img, "Sources: EIA (via Oil & Gas Journal), IEA (via OilPrice), SunStar, Nation Thailand · Dec 2026", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short1(t, True), S1_CUES)}

if __name__ == "__main__":
    fn, cues = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--cues": print(cues); sys.exit()
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
