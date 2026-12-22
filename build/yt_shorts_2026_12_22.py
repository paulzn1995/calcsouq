"""YouTube Shorts, 22 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_22.py <n> out_silent.mp4      (n = 1 silver crash, 2 rupee 5th fall, 3 US rate hike odds; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_22.py <n> --frame <t> out.png
Facts (checked 22 Dec 2026, two sources each) are in build/youtube/2026-12-22-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, en, big, MF, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel)
from yt_shorts_2026_12_17 import head, medal, DOLLAR, RUPEE
from yt_shorts_2026_12_19 import vbars
from yt_shorts_2026_11_23 import GREY

UP = (20, 150, 85); SILV = (214, 222, 234)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _sbar():
    """Shaded fine-silver ingot."""
    S = 3; w, h = 380, 200; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sc = lambda P: [(x * S, y * S) for x, y in P]
    front = [(20, 190), (360, 190), (320, 80), (60, 80)]; top = [(60, 80), (320, 80), (290, 20), (90, 20)]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(front), fill=255); im.paste(vgrad(w * S, h * S, (236, 242, 250), (118, 128, 146)), (0, 0), m)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(top), fill=255); im.paste(vgrad(w * S, h * S, (255, 255, 255), (190, 200, 216), True), (0, 0), m)
    d = ImageDraw.Draw(im); d.line(sc(front + [front[0]]), fill=(96, 104, 122), width=3 * S, joint="curve"); d.line(sc([(60, 80), (320, 80)]), fill=(255, 255, 255), width=3 * S)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).polygon(sc([(70, 84), (130, 84), (90, 186), (40, 186)]), fill=(255, 255, 255, 80)); im.alpha_composite(gl)
    d = ImageDraw.Draw(im); d.text((190 * S, 142 * S), "999", font=F("k", 50 * S), fill=(100, 108, 126), anchor="mm"); d.text((190 * S, 138 * S), "999", font=F("k", 50 * S), fill=(244, 248, 255), anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def sbar(img, cx, cy, s, rot=0.0):
    if s < .05: return
    p = _sbar().resize((int(380 * s), int(200 * s)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    shadow(img, (cx - 160 * s, cy + 80 * s, cx + 160 * s, cy + 110 * s), 18, 16, 130, (0, 6)); img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)

def sstack(img, cx, cy, s, n=3, drop=0.0):
    """Pyramid of silver bars; drop>0 sinks the stack and tilts the top bar."""
    pos = [(-345, 0), (345, 0), (0, 0), (-172, -105), (172, -105), (0, -210)][:n]
    order = sorted(range(len(pos)), key=lambda k: -pos[k][1])
    for k in order:
        dx, dy = pos[k]; tilt = (8 * drop if dy < -150 else 0)
        sbar(img, cx + dx * s, cy + dy * s + 40 * drop * (1 if dy < -150 else 0), s, tilt)

def arrow(img, cx, cy, s, up=False, col=RED):
    if s < .05: return
    d = ImageDraw.Draw(img); k = -1 if up else 1
    P = [(cx - 40 * s, cy - 120 * s * k), (cx + 40 * s, cy - 120 * s * k), (cx + 40 * s, cy), (cx + 95 * s, cy), (cx, cy + 110 * s * k), (cx - 95 * s, cy), (cx - 40 * s, cy)]
    shadow(img, (cx - 90 * s, cy + 100 * s, cx + 90 * s, cy + 125 * s), 14, 12, 110, (0, 4)); d = ImageDraw.Draw(img)
    d.polygon([(x + 6, y + 8) for x, y in P], fill=tuple(max(0, c - 90) for c in col)); d.polygon(P, fill=col)

def seesaw(img, cx, cy, s, tilt, t):
    """Balance beam: dollar coin heavier on the left (tilt in degrees, + = left side down)."""
    if s < .05: return
    d = ImageDraw.Draw(img); a = math.radians(tilt); L = 380 * s
    d.polygon([(cx, cy - 10 * s), (cx - 70 * s, cy + 140 * s), (cx + 70 * s, cy + 140 * s)], fill=(120, 128, 150)); d.polygon([(cx, cy - 10 * s), (cx - 30 * s, cy + 140 * s), (cx + 70 * s, cy + 140 * s)], fill=(160, 168, 190))
    x1, y1 = cx - L * math.cos(a), cy + L * math.sin(a); x2, y2 = cx + L * math.cos(a), cy - L * math.sin(a)
    d.line([(x1, y1 + 6), (x2, y2 + 6)], fill=(70, 74, 90), width=int(26 * s)); d.line([(x1, y1), (x2, y2)], fill=(222, 226, 236), width=int(22 * s))
    d.ellipse([cx - 18 * s, cy - 18 * s, cx + 18 * s, cy + 18 * s], fill=GOLD)
    medal(img, x1, y1 - 120 * s, 120 * s, DOLLAR, .8 + .2 * math.cos(t * 1.6)); medal(img, x2, y2 - 86 * s, 84 * s, RUPEE, .8 + .2 * math.cos(t * 1.6 + 2))

@functools.lru_cache(None)
def _bank():
    """Generic central-bank building (columns, pediment); no name or emblem."""
    S = 3; w, h = 620, 440; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sc = lambda P: [(x * S, y * S) for x, y in P]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc([(20, 120), (310, 10), (600, 120)]), fill=255); im.paste(vgrad(w * S, h * S, (250, 248, 240), (178, 182, 196)), (0, 0), m)
    d.polygon(sc([(110, 112), (310, 40), (510, 112)]), fill=(206, 210, 222))
    d.rectangle(sc([(30, 120), (590, 150)]), fill=(232, 234, 242)); d.rectangle(sc([(30, 146), (590, 154)]), fill=(150, 156, 172))
    for k in range(6):
        x = 70 + k * 96; col = vgrad(52 * S, 220 * S, (255, 255, 255), (160, 166, 184), True); im.paste(col, (x * S, 160 * S))
        for g in range(3): d.line(sc([(x + 12 + g * 14, 162), (x + 12 + g * 14, 378)]), fill=(150, 156, 176), width=2 * S)
        d.rectangle(sc([(x - 8, 152), (x + 60, 164)]), fill=(236, 238, 246)); d.rectangle(sc([(x - 8, 376), (x + 60, 388)]), fill=(206, 210, 224))
    d.rectangle(sc([(10, 388), (610, 410)]), fill=(196, 200, 214)); d.rectangle(sc([(0, 410), (620, 436)]), fill=(150, 156, 172))
    return im.resize((w, h), Image.LANCZOS)

def bank(img, cx, cy, s):
    if s < .05: return
    w, h = int(620 * s), int(440 * s); shadow(img, (cx - w * .48, cy + h * .44, cx + w * .48, cy + h * .54), 22, 20, 150, (0, 8))
    b = _bank().resize((w, h), Image.LANCZOS); img.paste(b, (int(cx - w / 2), int(cy - h / 2)), b)

def gauge(img, cx, cy, r, p, label):
    """Half-dial odds meter: p = 0..1 filled."""
    d = ImageDraw.Draw(img); box = [cx - r, cy - r, cx + r, cy + r]
    d.arc(box, 180, 360, fill=(70, 74, 96), width=int(r * .2))
    if p > .005: d.arc(box, 180, 180 + 180 * p, fill=CORAL, width=int(r * .2))
    a = math.radians(180 + 180 * p); d.line([(cx, cy), (cx + r * .78 * math.cos(a), cy + r * .78 * math.sin(a))], fill=WHITE, width=10)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=GOLD); d.text((cx, cy + 60), label, font=F("b", 46), fill=WHITE, anchor="mm")

# ---------------- Short 1: silver crash, Rs 1 lakh -> Rs 37,000 ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:fail,12.0:swoosh,12.8:tick*6,14.0:hit,17.0:whoosh,17.4:fail,17.8:ding,21.0:success"
def short1(t, ig=False):
    img = scene_bg(t, "night", 2211)
    if t < 6.0:
        ml(img, "ജനുവരിയിൽ വാങ്ങിയ ₹1 ലക്ഷം വെള്ളി", 320, t, -1, 92, WHITE); ml(img, "ഇന്ന് അതിന് എത്ര വില?", 445, t, -1, 108, GOLD)
        big(img, "₹" + inr(count(100000, 37040, t, -1.0, 2.4)), 650, t, -1, 230, CORAL)
        en(img, "₹1 lakh of silver bought at January's peak, today", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "About 63% gone in 11 months", t, 3.0, GOLD, INK, 56, 46)
        sstack(img, W / 2, 1360, .8 * back(seg(t, -.8, 0)), 6, seg(t, 2.4, 3.0)); arrow(img, 930, 1150, .8 * back(seg(t, 2.4, 2.9))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "വെള്ളി വില, ഇന്ത്യയിൽ", "Silver in India (MCX), per kg")
        mcard(img, 660, "ജനുവരി 2026: റെക്കോർഡ്", "January peak: above", t, 6.6, GOLD, "₹4 lakh", UP)
        mcard(img, 890, "ഇന്ന്, ഡിസംബർ 22", "Today, 22 Dec 2026", t, 8.4, RED, "₹1.48 lakh", RED)
        vbars(img, t, 8.8, [("Jan peak", 4.0, "₹4L+"), ("22 Dec", 1.48, "₹1.48L")], 1420, 280, [(210, 218, 232), (240, 90, 80)])
    elif t < 17.0:
        head(img, t, 12.0, "ലോകവിപണിയിലും വീഴ്ച", "World price, US$ per ounce")
        money_panel(img, t, "Record close (26 Jan) → 22 Dec", 115.08, 42.26, "−36.9% vs a year ago", RED, lambda v: f"${v:.2f}")
        en(img, "Higher US interest rates pulled it down", 1110, t, 14.0, 50, WHITE, "s")
        sbar(img, W / 2, 1330 + 60 * ease(seg(t, 14.0, 14.6)), .9 * back(seg(t, 12.2, 12.9)), -12 * ease(seg(t, 14.0, 14.6))); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "ആർക്ക് എത്ര നഷ്ടം?", "Who lost how much (US$ prices)")
        mcard(img, 660, "റെക്കോർഡ് ദിനം വാങ്ങിയവർ", "Bought all on record day", t, 17.3, RED, "−62%", RED)
        mcard(img, 890, "മാസംതോറും വാങ്ങിയവർ", "Bought a bit every month", t, 17.8, LGREEN, "−32%", UP)
        sstack(img, W / 2, 1330, .62 * back(seg(t, 17.1, 17.8)), 6)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Business Today, Yahoo Finance (22 Dec), Deccan Herald, TalkMarkets · 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "വെള്ളി വാങ്ങിയ ആരെങ്കിലും ഉണ്ടോ?", 450, t, t0, 86, WHITE); ml(img, "അവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 84, GOLD)
    en(img, "Send this to someone who bought silver", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "Buy now or wait? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    sstack(img, W / 2, 1360, .62 * back(seg(t, t0 + .2, t0 + .8)), 3); return img

# ---------------- Short 2: rupee falls a 5th day in a row ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:fail,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.4:ding,17.8:fail,21.0:success"
def short2(t):
    img = scene_bg(t, "mint", 2222); tilt = 4 + 12 * ease(seg(t, 1.0, 2.6))
    if t < 6.0:
        ml(img, "ഡോളറിന് മുന്നിൽ രൂപ", 320, t, -1, 108, WHITE); ml(img, "5 ദിവസമായി താഴോട്ട്!", 445, t, -1, 110, GOLD)
        big(img, f"₹{count(92.0, 92.79, t, -1.0, 2.4):.2f}", 650, t, -1, 250, WHITE)
        en(img, "1 US dollar in rupees, 22 Dec 2026", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "5th fall in a row", t, 3.0, GOLD, INK, 58, 46)
        seesaw(img, W / 2, 1320, .9 * back(seg(t, -.8, 0)), tilt, t); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇന്ന് എന്ത് സംഭവിച്ചു?", "Markets on 22 Dec 2026")
        mcard(img, 660, "രൂപ ഇന്ന് മാത്രം താഴ്ന്നത്", "Rupee fell today by", t, 6.6, RED, "39 paise", RED)
        mcard(img, 890, "സെൻസെക്സ് താഴേക്ക്", "Sensex closed down", t, 8.4, GOLD, "−446", RED)
        barrel(img, 330, 1300, .75 * back(seg(t, 6.2, 6.9))); pill(img, 330, 1100, "Oil above $90", t, 8.8, (40, 44, 60), WHITE, 46, 34)
        seesaw(img, 760, 1330, .55 * back(seg(t, 6.3, 7.0)), 16, t)
    elif t < 17.0:
        head(img, t, 12.0, "1,000 ഡോളറിന് എത്ര രൂപ?", "What $1,000 costs in rupees")
        money_panel(img, t, "Monday ₹92,400 → today", 92400, 92790, "₹390 more in one day", RED)
        en(img, "Why: costly oil, strong dollar, funds selling", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3): medal(img, 270 + k * 270, 1330 + 14 * math.sin(t * 2 + k), 108 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), DOLLAR if k % 2 == 0 else RUPEE, .8 + .2 * math.cos(t * 1.6 + k))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "നാട്ടിലേക്ക് $1,000 അയച്ചാൽ", "Money sent home: vs Monday", t, 17.3, LGREEN, "+₹390", UP)
        mcard(img, 890, "$20,000 വിദേശ ഫീസിന്", "$20,000 fee abroad", t, 17.8, RED, "+₹7,800", RED)
        seesaw(img, W / 2, 1330, .7 * back(seg(t, 17.1, 17.8)), 16, t)
    else: img = end_card(img, t, END)
    src(img, "Sources: PTI via Upstox, HDFC Sky, NewsBytes (22 Dec 2026) · Example maths", t); return img

# ---------------- Short 3: 84% chance of another US rate hike ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:tick*6,14.0:hit,17.0:whoosh,17.4:fail,17.8:fail,21.0:success"
def short3(t):
    img = scene_bg(t, "berry", 2233)
    if t < 6.0:
        v = count(0, 84, t, -1.0, 2.4)
        ml(img, "അമേരിക്ക വീണ്ടും പലിശ കൂട്ടുമോ?", 320, t, -1, 92, WHITE); ml(img, "സാധ്യത എത്ര?", 445, t, -1, 112, GOLD)
        big(img, f"{v:.0f}%", 650, t, -1, 260, CORAL)
        en(img, "Market odds of a US rate hike on 27 Jan", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Why your rupee and gold care", t, 3.0, GOLD, INK, 56, 46)
        bank(img, W / 2, 1270, .8 * back(seg(t, -.8, 0))); arrow(img, 890, 1200, .7 * back(seg(t, 2.4, 2.9)), True, CORAL); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇതുവരെ രണ്ട് തവണ", "US Federal Reserve rate, 2026")
        mcard(img, 660, "സെപ്റ്റംബറിൽ കൂട്ടി", "September: raised to", t, 6.6, GOLD, "3.75–4%", RED)
        mcard(img, 890, "ഡിസംബർ 9-ന് വീണ്ടും", "9 December: raised to", t, 8.4, RED, "4–4.25%", RED)
        vbars(img, t, 8.8, [("Sep", 4.0, "4%"), ("Dec", 4.25, "4.25%"), ("Jan?", 4.5, "?")], 1420, 270, [(130, 140, 170), (240, 90, 80), (245, 195, 0)])
    elif t < 17.0:
        head(img, t, 12.0, "എന്തുകൊണ്ട്?", "Why: US prices still rising fast")
        money_panel(img, t, "US inflation, November 2026", 0, 3.7, "Fed's target is 2%", RED, lambda v: f"{v:.1f}%")
        en(img, "Higher US rates make the dollar stronger", 1110, t, 14.0, 50, WHITE, "s")
        gauge(img, W / 2, 1380, 170, .84 * ease(seg(t, 12.4, 13.8)), "84% hike odds")
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it can mean for you")
        mcard(img, 660, "രൂപയ്ക്ക് സമ്മർദ്ദം", "Rupee weaker: ₹92.79 a dollar", t, 17.3, RED, "↓", RED)
        mcard(img, 890, "സ്വർണം, വെള്ളി വില", "Gold, silver often fall as rates rise", t, 17.8, GOLD, "↓", RED)
        bank(img, W / 2, 1330, .62 * back(seg(t, 17.1, 17.8)))
    else: img = end_card(img, t, END)
    src(img, "Sources: CME FedWatch via Phemex, Admiral Markets · OPB, StockAnalysis (Dec 2026)", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short1(t, True), S1_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
