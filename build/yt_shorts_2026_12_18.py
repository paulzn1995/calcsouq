"""YouTube Shorts, 18 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_18.py <n> out_silent.mp4      (n = 1 tankers/oil, 2 Nasdaq $1.5T, 3 gold; 4 = Instagram copy of 3)
Frame:   python3 build/yt_shorts_2026_12_18.py <n> --frame <t> out.png
Facts (checked 18 Dec 2026, two sources each) are in build/youtube/2026-12-18-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, pchart, mcard, vgrad, cyl, en, big, panel, MF, GREY, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel, _candle)
from yt_shorts_2026_12_17 import head, medal, DOLLAR, RUPEE

UP = (20, 150, 85)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _tanker():
    """Side view of a crude tanker: long low hull, deck pipes, white bridge at the stern."""
    S = 3; w, h = 820, 260; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sc = lambda P: [(x * S, y * S) for x, y in P]
    hull = [(10, 150), (790, 150), (812, 132), (770, 236), (60, 236), (24, 196)]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(hull), fill=255)
    g = Image.new("RGB", (1, h)); g.putdata([(30, 34, 44) if y < 196 else mix((150, 34, 34), (90, 16, 20), clamp((y - 196) / 40)) for y in range(h)])
    im.paste(g.resize((w * S, h * S)), (0, 0), m); d = ImageDraw.Draw(im)
    d.line(sc([(16, 152), (800, 152)]), fill=(120, 128, 146), width=4 * S); d.line(sc([(30, 196), (786, 196)]), fill=(210, 214, 224), width=3 * S)
    for x in range(200, 700, 70): d.rounded_rectangle([x * S, 128 * S, (x + 44) * S, 150 * S], 6 * S, fill=(176, 64, 52))
    d.line(sc([(190, 138), (720, 138)]), fill=(214, 186, 120), width=5 * S)
    for x in (300, 470, 640): d.line(sc([(x, 150), (x, 108)]), fill=(150, 156, 170), width=5 * S); d.line(sc([(x - 30, 108), (x + 30, 108)]), fill=(150, 156, 170), width=4 * S)
    bm = Image.new("L", im.size, 0); ImageDraw.Draw(bm).polygon(sc([(46, 150), (46, 70), (64, 40), (160, 40), (166, 150)]), fill=255)
    im.paste(vgrad(w * S, h * S, (250, 251, 254), (178, 186, 200)), (0, 0), bm); d = ImageDraw.Draw(im)
    for r, y in enumerate((60, 86, 112)):
        for x in range(64, 150, 22): d.rectangle([x * S, y * S, (x + 13) * S, (y + 10) * S], fill=(40, 70, 110) if r == 0 else (90, 110, 140))
    d.rectangle([92 * S, 6 * S, 122 * S, 40 * S], fill=(40, 44, 56)); d.rectangle([92 * S, 14 * S, 122 * S, 22 * S], fill=(214, 186, 120))
    d.line(sc([(10, 236), (812, 236)]), fill=(0, 0, 0, 0), width=1)
    return im.resize((w, h), Image.LANCZOS)

def tanker(img, cx, cy, s, t=0.0, alert=0.0, n=None):
    """Tanker bobbing on a strip of sea; alert>0 draws a red warning badge above it (no fire, no damage)."""
    if s < .03: return
    w, h = int(820 * s), int(260 * s); bob = 6 * s * math.sin(t * 2.2 + cx * .01); x, y = int(cx - w / 2), int(cy - h / 2 + bob)
    p = _tanker().resize((w, h), Image.LANCZOS).rotate(1.5 * math.sin(t * 1.7 + cx * .02), Image.BICUBIC); img.paste(p, (x, y), p)
    d = ImageDraw.Draw(img, "RGBA"); wy = cy + h * .36
    d.rectangle([cx - w * .56, wy, cx + w * .56, wy + 26 * s + 8], fill=(20, 60, 120, 200))
    for k in range(9):
        xx = cx - w * .56 + k * w * .14 + (t * 60 * s) % (w * .14); d.arc([xx - 30 * s, wy - 10 * s, xx + 30 * s, wy + 14 * s], 200, 340, fill=(160, 200, 250, 220), width=max(2, int(5 * s)))
    if alert > 0:
        r = (36 + 26 * s) * back(alert); bx, by = cx + w * .22, y - r * .9
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(230, 40, 40), outline=WHITE, width=max(3, int(r * .12)))
        if r > 12: d.text((bx, by + 2), n if n else "!", font=F("k", r * 1.15), fill=WHITE, anchor="mm")

@functools.lru_cache(None)
def _bar3d():
    """Shaded 999.9 gold bar (trapezoid ingot) at 3x."""
    S = 3; w, h = 380, 200; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sc = lambda P: [(x * S, y * S) for x, y in P]
    front = [(20, 190), (360, 190), (320, 80), (60, 80)]; top = [(60, 80), (320, 80), (290, 20), (90, 20)]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(front), fill=255); im.paste(vgrad(w * S, h * S, (255, 214, 96), (176, 112, 14)), (0, 0), m)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(top), fill=255); im.paste(vgrad(w * S, h * S, (255, 246, 196), (240, 188, 70), True), (0, 0), m)
    d = ImageDraw.Draw(im); d.line(sc(front + [front[0]]), fill=(140, 90, 10), width=3 * S, joint="curve"); d.line(sc([(60, 80), (320, 80)]), fill=(255, 250, 220), width=3 * S)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).polygon(sc([(70, 84), (130, 84), (90, 186), (40, 186)]), fill=(255, 255, 255, 60)); im.alpha_composite(gl)
    d = ImageDraw.Draw(im); d.text((190 * S, 140 * S), "999.9", font=F("k", 46 * S), fill=(150, 96, 10), anchor="mm"); d.text((190 * S, 136 * S), "999.9", font=F("k", 46 * S), fill=(255, 236, 170), anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def goldbar(img, cx, cy, s, rot=0.0):
    if s < .05: return
    p = _bar3d().resize((int(380 * s), int(200 * s)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    shadow(img, (cx - 160 * s, cy + 80 * s, cx + 160 * s, cy + 110 * s), 18, 16, 130, (0, 6)); img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)

@functools.lru_cache(None)
def _aichip():
    S = 3; n = 340; im = Image.new("RGBA", (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(8):
        a = 66 + k * 28
        for b in ([a, 12, a + 14, 60], [a, 280, a + 14, 328], [12, a, 60, a + 14], [280, a, 328, a + 14]): d.rounded_rectangle([v * S for v in b], 3 * S, fill=(226, 190, 96))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([46 * S, 46 * S, 294 * S, 294 * S], 22 * S, fill=255); im.paste(vgrad(n * S, n * S, (40, 120, 70), (10, 40, 24)), (0, 0), m); d = ImageDraw.Draw(im)
    d.rounded_rectangle([46 * S, 46 * S, 294 * S, 294 * S], 22 * S, outline=(140, 230, 170), width=3 * S); d.ellipse([66 * S, 66 * S, 86 * S, 86 * S], fill=(140, 230, 170))
    d.text((170 * S, 162 * S), "AI", font=F("k", 120 * S), fill=(245, 252, 246), anchor="mm"); d.text((170 * S, 236 * S), "CHIP", font=F("b", 34 * S), fill=(226, 190, 96), anchor="mm")
    return im.resize((n, n), Image.LANCZOS)

def aichip(img, cx, cy, s):
    if s < .05: return
    p = _aichip().resize((int(340 * s),) * 2, Image.LANCZOS); shadow(img, (cx - 130 * s, cy + 140 * s, cx + 130 * s, cy + 175 * s), 18, 18, 130, (0, 8)); img.paste(p, (int(cx - 170 * s), int(cy - 170 * s)), p)

def bars(img, t, t0, items, zero=1400, scale=34):
    """Green bars for real one-day % gains: items = [(label, pct)]."""
    d = ImageDraw.Draw(img); n = len(items); step = 820 / n
    for i, (lab, v) in enumerate(items):
        q = ease(seg(t, t0 + .35 * i, t0 + .35 * i + 1.0))
        if q <= .02: continue
        cx = int(130 + step * (i + .5)); hh = max(10, int(v * scale * q)); c = _candle(150, hh, 0); img.paste(c, (cx - 75, zero - hh), c); d = ImageDraw.Draw(img)
        d.text((cx, zero - hh - 40), f"+{v * q:.2f}%", font=F("k", 50), fill=LGREEN, anchor="mm"); d.text((cx, zero + 44), lab, font=F("b", 44), fill=WHITE, anchor="mm")
    if ease(seg(t, t0, t0 + .4)) > 0: d.line([(150, zero), (930, zero)], fill=(225, 228, 236), width=5)

# ---------------- Short 1: 8 tankers in 24 hours, oil up ----------------
S1_CUES = "0:boom,0.2:tick*8,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 1811)
    if t < 6.0:
        ml(img, "24 മണിക്കൂറിൽ 8 ടാങ്കറുകൾ", 320, t, -1, 100, WHITE); ml(img, "എണ്ണ വില എത്ര കൂടി?", 445, t, -1, 112, GOLD)
        k = int(count(0, 8, t, -.9, 2.4) + .001); big(img, f"{k}", 650, t, -1, 300, CORAL)
        en(img, "8 oil tankers hit in 24 hours. Oil price?", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Most in one day since the war began", t, 3.0, GOLD, INK, 50, 44)
        for i in range(8):
            cx = 180 + (i % 4) * 240; cy = 1150 + (i // 4) * 190; a = seg(t, -.9 + i * .41, -.5 + i * .41)
            tanker(img, cx, cy, .26, t, a, str(i + 1))
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എണ്ണ വില കുതിച്ചു", "Crude oil after the attacks")
        mcard(img, 660, "17 ഡിസംബർ, ഒറ്റ ദിവസം", "Oil on 17 Dec alone", t, 6.6, RED, "+4%", RED); mcard(img, 890, "ഈ ആഴ്ച ആകെ", "Brent this week: more than 5%", t, 8.4, RED, "+5%", RED)
        for i in range(3): barrel(img, 300 + i * 240, 1260 + 10 * math.sin(t * 2 + i), .72 * back(seg(t, 6.8 + .25 * i, 7.4 + .25 * i)))
        pill(img, W / 2, 1450, "Brent ≈ $89 a barrel (18 Dec)", t, 8.4, WHITE, INK, 46, 38)
    elif t < 17.0:
        head(img, t, 12.0, "ഒരു ബാരൽ എണ്ണ രൂപയിൽ", "One barrel of Brent, in rupees")
        money_panel(img, t, "$89.13 × ₹92.35 (18 Dec)", 0, 8231, "Rupee fell 3 days in a row too", RED)
        en(img, "India buys most of its oil abroad, in dollars", 1110, t, 14.0, 46, GREY, "s")
        for i in range(3): barrel(img, 300 + i * 240, 1320 + 10 * math.sin(t * 2 + i), .6 * back(seg(t, 12.2 + .15 * i, 12.9 + .15 * i)))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "പെട്രോൾ ₹115.49, കുറവില്ല", "Thiruvananthapuram petrol, 18 Dec", t, 17.4, GOLD); mcard(img, 890, "എണ്ണ കൂടിയാൽ ഇളവ് അകലും", "If oil stays high, a cut gets harder", t, 17.8, RED)
        pill(img, W / 2, 1090, "Hormuz oil still flowing, traders say", t, 17.8, GOLD, INK, 46, 38)
        tanker(img, W / 2, 1320, .9 * back(seg(t, 17.1, 17.8)), t)
    else: img = end_card(img, t, END)
    src(img, "Sources: Al Jazeera, The National, HDFC Sky, PTI, Business Recorder · 17–18 Dec 2026", t); return img

# ---------------- Short 2: US tech +$1.5 trillion in one day ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:ding,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short2(t):
    img = scene_bg(t, "mint", 1822)
    if t < 6.0:
        ml(img, "ഒറ്റ ദിവസം കൊണ്ട്", 320, t, -1, 104, WHITE); ml(img, "എത്ര ലക്ഷം കോടി കൂടി?", 445, t, -1, 110, GOLD)
        big(img, f"${count(0, 1.5, t, -1.0, 2.4):.1f}T", 650, t, -1, 290, LGREEN)
        en(img, "US tech shares gained $1.5 trillion in a day", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "≈ ₹138 lakh crore", t, 3.0, GOLD, INK, 60, 50)
        aichip(img, W / 2, 1260 + 12 * math.sin(t * 2), .95 * back(seg(t, -.6, .2))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "17 ഡിസംബർ, അമേരിക്ക", "Thursday 17 Dec, Wall Street")
        mcard(img, 660, "നാസ്ഡാക് ഒറ്റ ദിവസം", "Nasdaq Composite", t, 6.6, UP, "+4.14%", UP); mcard(img, 890, "എൻവിഡിയ ഓഹരി", "Nvidia, the AI chip maker", t, 8.4, UP, "+11.9%", UP)
        bars(img, t, 6.9, [("S&P 500", 3.19), ("Nasdaq", 4.14), ("Chip stocks", 8.65)], 1400, 30)
    elif t < 17.0:
        head(img, t, 12.0, "₹1 ലക്ഷം US ഫണ്ടിൽ ഉണ്ടെങ്കിൽ?", "₹1 lakh in a US tech fund")
        money_panel(img, t, "If it moved like the Nasdaq (+4.14%)", 100000, 104140, "+₹4,140 in one day", UP)
        en(img, "Before rupee–dollar moves and fund costs", 1110, t, 14.0, 46, GREY, "s")
        for k in range(3): medal(img, 270 + k * 270, 1320 + 14 * math.sin(t * 2 + k), 100 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), DOLLAR if k % 2 == 0 else RUPEE, .75 + .25 * math.cos(t * 1.6 + k))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "എന്തുകൊണ്ട്? ഒപ്പം ഒരു മുന്നറിയിപ്പ്", "Why it jumped, and a warning")
        mcard(img, 660, "ചിപ്പ് വിവാദത്തിൽ ആശ്വാസം", "US: chips 'unlikely' went straight to China", t, 17.4, GOLD); mcard(img, 890, "നവംബർ 20-ന്", "Same index on 20 Nov", t, 17.8, RED, "−5.28%", RED)
        pill(img, W / 2, 1090, "One day is not a trend", t, 17.8, GOLD, INK, 52, 44)
        aichip(img, W / 2, 1320, .75 * back(seg(t, 17.1, 17.8)))
    else: img = end_card(img, t, END)
    src(img, "Sources: NBC News, TradingKey, Archynewsy, Business Standard · 17 Dec 2026", t); return img

# ---------------- Short 3: Kerala gold ₹93,400, 10 pavan ₹34,000 cheaper than 5 Dec ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t, ig=False):
    img = scene_bg(t, "berry", 1833)
    if t < 6.0:
        ml(img, "സ്വർണവില വീണ്ടും താഴേക്ക്", 320, t, -1, 100, WHITE); ml(img, "10 പവന് എത്ര കുറഞ്ഞു?", 445, t, -1, 112, GOLD)
        big(img, f"₹{inr(count(0, 34000, t, -1.0, 2.4))}", 650, t, -1, 250, LGREEN)
        en(img, "10 pavan now costs ₹34,000 less than on 5 Dec", 840, t, -1, 48, WHITE); pill(img, W / 2, 955, "Today, 18 Dec: ₹93,400 a pavan", t, 3.0, GOLD, INK, 52, 44)
        for k in range(3): goldbar(img, W / 2 + (k - 1) * 320, 1250 + (k % 2) * 70 + 10 * math.sin(t * 2 + k), .85 * back(seg(t, -.8 + .2 * k, -.2 + .2 * k)), (k - 1) * -4)
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഡിസംബറിലെ സ്വർണവില", "Kerala 22K gold, per pavan (8 g)")
        mcard(img, 660, "ഡിസംബർ 5-ന്", "December high (5–6 Dec)", t, 6.6, GOLD, "₹96,800", RED); mcard(img, 890, "ഇന്ന്, ഡിസംബർ 18", "Today", t, 8.4, UP, "₹93,400", UP)
        pchart(img, t, 6.8, [(2, 91920), (5, 96800), (10, 96200), (11, 93280), (15, 93800), (17, 93600), (18, 93400)], GOLD, "2 Dec ₹91,920", "18 Dec ₹93,400")
    elif t < 17.0:
        head(img, t, 12.0, "10 പവൻ വാങ്ങുന്നവർക്ക്", "Buying 10 pavan for a wedding?")
        money_panel(img, t, "10 pavan: 5 Dec → 18 Dec", 968000, 934000, "₹34,000 less", UP)
        en(img, "Gold price only · GST and making charges extra", 1110, t, 14.0, 46, WHITE, "s")
        for k in range(3): goldbar(img, 270 + k * 270, 1330 + 10 * math.sin(t * 2 + k), .55 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "ഇനിയും കുറയുമോ?", "Will it fall further?")
        mcard(img, 660, "ഡോളർ ശക്തം, US പലിശ കൂടുന്നു", "Strong dollar, more US rate hikes ahead", t, 17.4, GOLD); mcard(img, 890, "നവംബറിൽ ലോക സ്വർണം", "Worst month since 2013", t, 17.8, RED, "−16%", RED)
        pill(img, W / 2, 1090, "No one can promise the bottom", t, 17.8, GOLD, INK, 50, 44)
        goldbar(img, W / 2, 1320, .95 * back(seg(t, 17.1, 17.8)))
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Asianet News, Malayalam Oneindia, Kerala Kaumudi · Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "സ്വർണം വാങ്ങാൻ നോക്കുന്നവർക്ക്", 450, t, t0, 88, WHITE); ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 90, GOLD)
    en(img, "Send this to someone buying gold", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "Buy now or wait? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .8 * back(seg(t, t0 + .5, t0 + 1))); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short3(t, True), S3_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
