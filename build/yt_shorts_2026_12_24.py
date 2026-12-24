"""YouTube Shorts, 24 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_24.py <n> out_silent.mp4      (n = 1 Sensex −786 on Christmas Eve, 2 IPO +₹2,975 a lot, 3 gold +₹800 in two days; 4 = Instagram copy of 3)
Frame:   python3 build/yt_shorts_2026_12_24.py <n> --frame <t> out.png
Facts (checked 24 Dec 2026, two sources each) are in build/youtube/2026-12-24-pack.md.
"""
import sys, os, subprocess, math, functools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, en, big, MF, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel, pchart, candles)
from yt_shorts_2026_12_17 import head
from yt_shorts_2026_12_18 import goldbar
from yt_shorts_2026_12_22 import arrow, gauge
from yt_shorts_2026_11_23 import GREY, coin3d

UP = (20, 150, 85)

# ---------------- props ----------------
def ticket(img, cx, cy, s, t, top="1 lot", mid="35 shares", glow=0.0):
    """Shaded allotment ticket with a perforated stub (generic, no company name or logo)."""
    if s <= .02: return
    w, h = int(520 * s), int(300 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(30 * s), 18, 110, (0, int(14 * s)))
    b = vgrad(w, h, (255, 236, 150), (214, 160, 20)); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(30 * s), fill=255)
    img.paste(b, (x0, y0), m); d = ImageDraw.Draw(img)
    xs = x0 + int(w * .72)
    for k in range(9): yy = y0 + int(h * (k + .5) / 9); d.ellipse([xs - 5 * s, yy - 5 * s, xs + 5 * s, yy + 5 * s], fill=(150, 105, 10))
    d.text((x0 + w * .36, cy - h * .18), top, font=F("k", 64 * s), fill=INK, anchor="mm")
    d.text((x0 + w * .36, cy + h * .2), mid, font=F("b", 46 * s), fill=(70, 55, 20), anchor="mm")
    d.text((x0 + w * .86, cy), "IPO", font=F("k", 50 * s), fill=INK, anchor="mm")
    if glow > 0: sparkles(img, cx, cy, t, 0, 5, 12, int(300 * s))

def balls(img, t, t0, cx, cy, n=8, win=0):
    """Allotment-lottery balls: one gold, the rest grey (illustrates 'many bids, few shares'; not an exact probability)."""
    for k in range(n):
        p = back(seg(t, t0 + .1 * k, t0 + .1 * k + .5))
        if p <= .02: continue
        x = cx + (k - (n - 1) / 2) * 104; y = cy + 8 * math.sin(t * 3 + k); r = 44 * p
        c1, c2 = ((255, 236, 140), (200, 140, 10)) if k == win else ((205, 210, 222), (110, 116, 132))
        b = vgrad(int(2 * r) + 1, int(2 * r) + 1, c1, c2); m = Image.new("L", b.size, 0); ImageDraw.Draw(m).ellipse([0, 0, b.size[0] - 1, b.size[1] - 1], fill=255)
        shadow(img, (x - r, y - r, x + r, y + r), int(r), 10, 80, (0, 8)); img.paste(b, (int(x - r), int(y - r)), m)
        ImageDraw.Draw(img).ellipse([x - r * .5, y - r * .6, x - r * .1, y - r * .25], fill=(255, 255, 255, 160))

def tree(img, cx, cy, s, t):
    """Simple shaded festive tree (generic)."""
    if s <= .02: return
    d = ImageDraw.Draw(img)
    for k, (wid, yy) in enumerate([(300, 120), (240, 20), (170, -80)]):
        w, h = wid * s, 150 * s; y = cy + yy * s
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
        dl.polygon([(cx - w / 2, y + h / 2), (cx + w / 2, y + h / 2), (cx, y - h / 2)], fill=(30 + 15 * k, 120 + 20 * k, 70 + 10 * k, 255)); img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img); d.rectangle([cx - 22 * s, cy + 195 * s, cx + 22 * s, cy + 250 * s], fill=(110, 70, 40))
    for k in range(6):
        a = k * 1.7; bx = cx + math.sin(a) * 90 * s * (1 - k / 8); by = cy + (150 - k * 38) * s
        on = (int(t * 3) + k) % 2; d.ellipse([bx - 12 * s, by - 12 * s, bx + 12 * s, by + 12 * s], fill=GOLD if on else CORAL)
    d.regular_polygon((cx, cy - 165 * s, 26 * s), 5, fill=GOLD)

# ---------------- Short 1: Sensex −786 on Christmas Eve ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:fail,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,12.0:swoosh,12.8:tick*6,14.0:fail,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
SENSEX = [(0, 82831.56), (1, 82965.33), (2, 82179.20)]
def short1(t):
    img = scene_bg(t, "night", 2411)
    if t < 6.0:
        ml(img, "ക്രിസ്മസ് തലേന്ന് വിപണി വീണു!", 320, t, -1, 92, WHITE); ml(img, "എത്ര പോയി?", 445, t, -1, 112, GOLD)
        big(img, "−" + inr(count(0, 786, t, -1.0, 2.4)), 650, t, -1, 250, CORAL)
        en(img, "Sensex points lost on 24 Dec 2026", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Closed at 82,179 (−0.95%)", t, 3.0, GOLD, INK, 56, 46)
        candles(img, 230, 1120, 620, 330, ease(seg(t, -.8, 1.4))); arrow(img, 900, 1200, .8 * back(seg(t, 2.4, 2.9))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്തുകൊണ്ട് വീണു?", "Why markets fell")
        mcard(img, 660, "US-ൽ പലിശ കൂടുമെന്ന പേടി", "Odds of a Jan US rate hike", t, 6.6, CORAL, "80%+", RED)
        mcard(img, 890, "എണ്ണ വില ഇപ്പോഴും ഉയരെ", "Brent crude near $90 a barrel", t, 8.4, GOLD, "$90", INK)
        gauge(img, 330, 1340, 170, .82 * ease(seg(t, 6.6, 7.8)), "Hike odds"); barrel(img, 790, 1300, .62 * back(seg(t, 8.2, 8.9)))
    elif t < 17.0:
        head(img, t, 12.0, "നിങ്ങളുടെ ₹1 ലക്ഷം?", "₹1 lakh in a Nifty 50 fund")
        money_panel(img, t, "Nifty 50 fell 0.96% to 25,280", 100000, 99040, "−₹960 in one day", RED)
        en(img, "IT and FMCG shares fell about 2%", 1110, t, 14.0, 50, WHITE, "s")
        candles(img, 280, 1190, 520, 230, ease(seg(t, 12.2, 13.6))); arrow(img, 870, 1260, .6 * back(seg(t, 14.0, 14.5)))
    elif t < END:
        head(img, t, 17.0, "SIP ഉള്ളവർക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "വില കുറഞ്ഞാൽ കൂടുതൽ യൂണിറ്റ്", "Same SIP amount buys more units", t, 17.3, LGREEN)
        mcard(img, 890, "ഒറ്റ ദിവസം, 1%-ൽ താഴെ", "One day, under 1%", t, 17.8, GOLD, "−0.95%", RED)
        for k in range(3):
            r = 62 * back(seg(t, 17.2 + .15 * k, 17.8 + .15 * k))
            if r > 4: coin3d(img, 360 + k * 180, 1320 + 14 * math.sin(t * 2.5 + k), r)
    else: img = end_card(img, t, END)
    src(img, "Sources: HDFC Sky, Business Standard, FinScans, Matrix News · 24 Dec 2026", t); return img

# ---------------- Short 2: IPO +₹2,975 a lot on listing day ----------------
S2_CUES = "0:boom,0.2:coin*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:ding,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short2(t):
    img = scene_bg(t, "berry", 2422)
    if t < 6.0:
        ml(img, "IPO കിട്ടിയവർക്ക് ബംപർ!", 320, t, -1, 96, WHITE); ml(img, "ഒറ്റ ദിവസം എത്ര?", 445, t, -1, 112, GOLD)
        big(img, "+₹" + inr(count(0, 2975, t, -1.0, 2.4)), 650, t, -1, 240, LGREEN)
        en(img, "Gain on one lot (35 shares) at listing", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Listed 20% above the IPO price", t, 3.0, GOLD, INK, 54, 46)
        ticket(img, W / 2, 1300, .95 * back(seg(t, -.8, .1)), t, glow=seg(t, 2.4, 3)); img = shake(img, t, 2.4, 10, .35)
    elif t < 12.0:
        head(img, t, 6.0, "ഏത് IPO?", "Carlsberg India listed on 24 Dec")
        mcard(img, 660, "₹3,673 കോടിയുടെ IPO", "Beer maker; all shares sold by the parent", t, 6.6, GOLD)
        mcard(img, 890, "₹425-ന്റെ ഓഹരി ₹510-ന്", "IPO ₹425, opened ₹510 (BSE)", t, 8.4, LGREEN, "+20%", UP)
        arrow(img, W / 2, 1330, .8 * back(seg(t, 8.4, 9.0)), True, LGREEN)
    elif t < 17.0:
        head(img, t, 12.0, "ഒരു ലോട്ടിന്റെ കണക്ക്", "One lot: 35 shares × ₹425")
        money_panel(img, t, "Paid ₹14,875 → at listing", 14875, 17850, "+₹2,975 at the opening price", UP)
        en(img, "The price can move after listing", 1110, t, 14.0, 50, WHITE, "s")
        ticket(img, W / 2, 1330, .7 * back(seg(t, 12.2, 12.9)), t, "₹17,850", "35 × ₹510")
    elif t < END:
        head(img, t, 17.0, "പക്ഷേ എല്ലാവർക്കും കിട്ടിയില്ല", "But most people who applied got none")
        mcard(img, 660, "ആകെ അപേക്ഷ 64.76 ഇരട്ടി", "Bids: 64.76× the shares", t, 17.3, GOLD, "64.8×", INK)
        mcard(img, 890, "ചെറുകിട നിക്ഷേപകർ: 7.84 ഇരട്ടി", "Retail bids 7.84× their quota", t, 17.8, CORAL, "7.8×", RED)
        balls(img, t, 17.4, W / 2, 1320)
    else: img = end_card(img, t, END)
    src(img, "Sources: Business Today, Groww, Free Press Journal · 24 Dec 2026", t); return img

# ---------------- Short 3: gold +₹800 a pavan in two days ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.4:tick*8,9.6:pop,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
GOLD_DEC = [(5, 96800), (10, 96200), (15, 93800), (19, 93480), (22, 92320), (23, 92480), (24, 93120)]
def short3(t, ig=False):
    img = scene_bg(t, "night", 2433)
    if t < 6.0:
        ml(img, "സ്വർണ വില വീണ്ടും കയറി!", 320, t, -1, 96, WHITE); ml(img, "2 ദിവസം കൊണ്ട് എത്ര?", 445, t, -1, 108, GOLD)
        big(img, "+₹" + inr(count(0, 800, t, -1.0, 2.4)), 650, t, -1, 250, GOLD)
        en(img, "Kerala 22K, one pavan: 22 Dec → 24 Dec", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Today ₹93,120 (+₹640)", t, 3.0, GOLD, INK, 58, 46)
        goldbar(img, W / 2, 1300 - 30 * ease(seg(t, 2.4, 3.0)), .95 * back(seg(t, -.8, .1)), 0); arrow(img, 880, 1180, .7 * back(seg(t, 2.4, 2.9)), True, LGREEN)
        img = shake(img, t, 2.4, 10, .35)
    elif t < 12.0:
        head(img, t, 6.0, "വീണ്ടും മുകളിലേക്ക്?", "Pavan price in December 2026")
        pill(img, W / 2, 640, "5 Dec: ₹96,800 (month high)", t, 6.4, (255, 255, 255), INK, 52, 44)
        pill(img, W / 2, 780, "22 Dec: ₹92,320, then up 2 days", t, 9.6, GOLD, INK, 52, 44)
        pchart(img, t, 6.4, GOLD_DEC, GOLD, "5 Dec", "24 Dec")
    elif t < 17.0:
        head(img, t, 12.0, "10 പവൻ കല്യാണ സ്വർണം?", "10 pavan, gold value only")
        money_panel(img, t, "10 pavan: 22 Dec → 24 Dec", 923200, 931200, "+₹8,000 in two days", RED)
        en(img, "Weaker rupee (near ₹93 a $) pushes gold up", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3): goldbar(img, 300 + k * 240, 1330 + 8 * math.sin(t * 2 + k), .5 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)))
    elif t < END:
        head(img, t, 17.0, "എന്നാലും ഓർക്കുക", "Still well below earlier highs")
        mcard(img, 660, "ഡിസംബർ 5-നെക്കാൾ", "5 Dec high ₹96,800", t, 17.3, GOLD, "−₹3,680", UP)
        mcard(img, 890, "ജനുവരി റെക്കോർഡ്", "29 Jan: ₹1,31,160", t, 17.8, LGREEN, "−₹38,040", UP)
        tree(img, W / 2, 1270, .8 * back(seg(t, 17.1, 17.8)), t)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: keralagold.com, The Open Press, Yenztimes, HDFC Sky · 24 Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "സ്വർണം ഇപ്പോൾ വാങ്ങണോ, കാത്തിരിക്കണോ?", 450, t, t0, 78, WHITE); ml(img, "കമന്റ് ചെയ്യൂ, ഷെയർ ചെയ്യൂ", 575, t, t0 + .1, 84, GOLD)
    en(img, "Buy gold now or wait? Comment below", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "Share with someone buying gold", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .6 * back(seg(t, t0 + .2, t0 + .8))); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short3(t, True), S3_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
