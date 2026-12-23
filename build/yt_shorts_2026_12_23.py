"""YouTube Shorts, 23 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_23.py <n> out_silent.mp4      (n = 1 ₹1 lakh scorecard of 2026, 2 oil −$3.3 in a day, 3 Maruti 35,000 cars; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_23.py <n> --frame <t> out.png
Facts (checked 23 Dec 2026, two sources each) are in build/youtube/2026-12-23-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, en, big, MF, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel, btc)
from yt_shorts_2026_12_17 import head, car
from yt_shorts_2026_12_18 import tanker, goldbar
from yt_shorts_2026_12_22 import sbar, arrow
from yt_shorts_2026_11_23 import GREY

UP = (20, 150, 85)

# ---------------- props ----------------
def hbars(img, t, t0, rows, y0=640, gap=150, vmax=110000):
    """Ranking rows: rows = [(label, value_in_rupees, colour)]; bar length true to value, value text at the bar end."""
    d = ImageDraw.Draw(img); x0, wmax = 300, 450
    for i, (lab, v, c) in enumerate(rows):
        q = ease(seg(t, t0 + .25 * i, t0 + .25 * i + .8))
        if q <= .02: continue
        y = y0 + i * gap; ww = max(10, int(wmax * v / vmax * q))
        shadow(img, (x0, y - 40, x0 + ww, y + 40), 20, 14, 90, (0, 6))
        b = vgrad(ww, 80, tuple(min(255, k + 50) for k in c), tuple(max(0, k - 50) for k in c)); img.paste(b, (x0, y - 40)); d = ImageDraw.Draw(img)
        d.text((x0 - 26, y), lab, font=F("b", 48), fill=WHITE, anchor="rm")
        d.text((x0 + ww + 18, y), "₹" + inr(v * q), font=F("k", 50), fill=WHITE, anchor="lm")
    if seg(t, t0, t0 + .3) > 0:
        xl = x0 + int(wmax * 100000 / vmax); d.line([(xl, y0 - 70), (xl, y0 + gap * (len(rows) - 1) + 60)], fill=(255, 255, 255), width=3)
        d.text((xl, y0 - 92), "₹1 lakh", font=F("s", 40), fill=GREY, anchor="mm")

def car_queue(img, t, t0, cx, cy, n=4, s=.3):
    for k in range(n):
        p = back(seg(t, t0 + .15 * k, t0 + .15 * k + .6))
        if p > .05: car(img, cx + (k - (n - 1) / 2) * 820 * s * 1.05, cy, s * p, t * 30)

# ---------------- Short 1: ₹1 lakh put in on 1 Jan 2026, where is it now? ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:fail,3.0:pop,6.0:whoosh,6.6:pop,8.4:fail,12.0:swoosh,12.8:tick*6,14.0:hit,17.0:riser,17.6:pop,18.4:ding,21.0:success"
ROWS = [("FD 6.5%*", 106500, (60, 200, 120)), ("Sensex", 97350, (120, 160, 240)), ("Gold", 93500, (245, 195, 0)),
        ("Silver", 61760, (200, 208, 222)), ("Bitcoin", 52000, (245, 140, 40))]
def short1(t, ig=False):
    img = scene_bg(t, "night", 2311)
    if t < 6.0:
        ml(img, "ബിറ്റ്കോയിനിൽ ₹1 ലക്ഷം ഇട്ടിരുന്നെങ്കിൽ", 320, t, -1, 92, WHITE); ml(img, "ഇന്ന് എത്ര?", 445, t, -1, 108, GOLD)
        big(img, "₹" + inr(count(100000, 52000, t, -1.0, 2.4)), 650, t, -1, 230, CORAL)
        en(img, "₹1 lakh in Bitcoin on 1 Jan 2026 (US$ terms)", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "Down about 48% this year", t, 3.0, GOLD, INK, 56, 46)
        btc(img, W / 2, 1300 + 70 * ease(seg(t, 2.4, 3.0)), 150 * back(seg(t, -.8, 0)), -20 * ease(seg(t, 2.4, 3.0))); arrow(img, 870, 1180, .8 * back(seg(t, 2.4, 2.9))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "സ്വർണവും വെള്ളിയും?", "₹1 lakh at the start of 2026, now")
        mcard(img, 660, "സ്വർണം: −6.5%", "Pavan ₹99,640 → ₹93,160", t, 6.6, GOLD, "₹93,500", RED)
        mcard(img, 890, "വെള്ളി: −38%", "Per kg ₹2.40L → ₹1.48L", t, 8.4, RED, "₹61,760", RED)
        goldbar(img, 330, 1300, .75 * back(seg(t, 6.3, 7.0))); sbar(img, 760, 1300 + 40 * ease(seg(t, 8.4, 9.0)), .75 * back(seg(t, 8.0, 8.7)), -10 * ease(seg(t, 8.4, 9.0)))
    elif t < 17.0:
        head(img, t, 12.0, "ഓഹരി വിപണിയോ?", "Sensex: 31 Dec 2025 → 23 Dec 2026")
        money_panel(img, t, "Sensex 85,221 → 82,965 (−2.6%)", 100000, 97350, "₹1 lakh is now ₹97,350", RED)
        en(img, "Shares fell less than gold and silver", 1110, t, 14.0, 50, WHITE, "s")
        arrow(img, W / 2, 1330, .7 * back(seg(t, 12.2, 12.9)), False, RED)
    elif t < END:
        ml(img, "ജയിച്ചത് സാധാരണ FD!", 330, t, 17.0, 104, LGREEN); en(img, "₹1 lakh at the start of 2026, value now", 450, t, 17.2, 52, GOLD)
        hbars(img, t, 17.6, ROWS)
        if t > 18.4: en(img, "*FD at an example 6.5% a year, before tax", 1420, t, 18.4, 44, WHITE, "s")
        if seg(t, 18.4, 19) > 0: confetti(img, t, 18.4, 7, 40)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Upstox, HDFC Sky, Kerala Kaumudi, Asianet, 5paisa, Business Today, FinanceFeeds, Fortune", t); return img

def ig_end(img, t, t0):
    ml(img, "2026-ൽ നിങ്ങളുടെ പണം എവിടെ?", 450, t, t0, 86, WHITE); ml(img, "കമന്റ് ചെയ്യൂ, ഷെയർ ചെയ്യൂ", 575, t, t0 + .1, 84, GOLD)
    en(img, "Where did your money go in 2026? Comment", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "FD, gold, shares or crypto?", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .6 * back(seg(t, t0 + .2, t0 + .8))); return img

# ---------------- Short 2: one sentence, oil −$3.3 in a day ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,12.0:swoosh,12.8:tick*6,14.0:fail,17.0:whoosh,17.4:ding,17.8:pop,21.0:success"
def short2(t):
    img = scene_bg(t, "mint", 2322)
    if t < 6.0:
        ml(img, "ഒറ്റ വാചകം, എണ്ണ വില താഴേക്ക്!", 320, t, -1, 92, WHITE); ml(img, "എത്ര കുറഞ്ഞു?", 445, t, -1, 112, GOLD)
        big(img, f"${count(93.90, 90.60, t, -1.0, 2.4):.2f}", 650, t, -1, 250, WHITE)
        en(img, "Brent crude a barrel: 22 Dec close → 23 Dec", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "About −$3.3 in hours", t, 3.0, GOLD, INK, 58, 46)
        barrel(img, 300, 1300, .8 * back(seg(t, -.8, 0))); tanker(img, 720, 1330, .5 * back(seg(t, -.6, .2)), t)
        arrow(img, 930, 1150, .7 * back(seg(t, 2.4, 2.9))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ആദ്യം ഒരാഴ്ച കയറ്റം", "Brent rose five days in a row")
        mcard(img, 660, "ഡിസംബർ 15", "15 Dec close", t, 6.6, GOLD, "$83.17", INK)
        mcard(img, 890, "ഡിസംബർ 22", "22 Dec: ships hit in Gulf", t, 8.4, RED, "$93.90", RED)
        tanker(img, W / 2, 1330, .62 * back(seg(t, 6.2, 6.9)), t, seg(t, 8.4, 8.9))
    elif t < 17.0:
        head(img, t, 12.0, "ഇന്ന് എന്ത് മാറി?", "23 Dec: the US said 'no immediate plan' on Iran")
        money_panel(img, t, "Brent, US$ a barrel, 23 Dec", 93.90, 90.60, "About −3.6% in a day", UP, lambda v: f"${v:.2f}")
        en(img, "US crude stocks also rose; the dollar is strong", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3): barrel(img, 300 + k * 240, 1330 + 10 * math.sin(t * 2 + k), .5 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഓഹരി വിപണി കയറി", "Sensex, 23 Dec", t, 17.3, LGREEN, "+134", UP)
        mcard(img, 890, "ഒരാഴ്ച മുമ്പത്തേക്കാൾ ഇപ്പോഴും", "Still above the 15 Dec level", t, 17.8, RED, "+$7.4", RED)
        barrel(img, W / 2, 1330, .62 * back(seg(t, 17.1, 17.8)))
    else: img = end_card(img, t, END)
    src(img, "Sources: HDFC Sky, Global Oil Shock (Reuters data), BOE Report, ByteWire, The Indian Wire · 23 Dec 2026", t); return img

# ---------------- Short 3: Maruti may make up to 35,000 fewer cars ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:fail,8.4:pop,12.0:swoosh,12.8:tick*6,14.0:hit,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short3(t):
    img = scene_bg(t, "berry", 2333)
    if t < 6.0:
        ml(img, "കാർ ബുക്ക് ചെയ്ത് കാത്തിരിക്കുന്നോ?", 320, t, -1, 90, WHITE); ml(img, "എത്ര കാറുകൾ കുറയും?", 445, t, -1, 110, GOLD)
        big(img, inr(count(0, 35000, t, -1.0, 2.4)), 650, t, -1, 250, CORAL)
        en(img, "Fewer Maruti cars by March 2027 (at most)", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "After a fire at a parts supplier", t, 3.0, GOLD, INK, 54, 44)
        car(img, W / 2 + 500 * (1 - ease(seg(t, -.8, .4))), 1310, .9, t * 220 * (1 - ease(seg(t, 2.0, 2.6)))); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്ത് സംഭവിച്ചു?", "What happened")
        mcard(img, 660, "ഡിസംബർ 12: പാർട്സ് ഫാക്ടറിയിൽ തീ", "Fire at a plastic-parts supplier, Manesar", t, 6.6, RED)
        mcard(img, 890, "ഹരിയാന പ്ലാന്റുകളെ ബാധിക്കും", "Haryana plants hit; Gujarat is not", t, 8.4, GOLD)
        car(img, W / 2, 1310, .75 * back(seg(t, 6.2, 6.9)))
        if t > 6.6:
            d = ImageDraw.Draw(img); r = 46 * back(seg(t, 6.6, 7.1)); bx, by = W / 2 + 230, 1150
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=(230, 40, 40), outline=WHITE, width=5)
            if r > 12: d.text((bx, by + 2), "!", font=F("k", r * 1.2), fill=WHITE, anchor="mm")
    elif t < 17.0:
        head(img, t, 12.0, "ഇപ്പോൾ തന്നെ നീണ്ട ക്യൂ", "Maruti bookings already waiting")
        money_panel(img, t, "Pending bookings, end of November", 0, 225000, "+ up to 35,000 cars short", RED, lambda v: inr(v))
        en(img, "35,000 is about 1.5% of last year's 23.4 lakh cars", 1110, t, 14.0, 46, WHITE, "s")
        car_queue(img, t, 12.2, W / 2, 1340, 4, .27)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ബുക്ക് ചെയ്തവർക്ക് കാത്തിരിപ്പ് കൂടാം", "Some deliveries may take longer", t, 17.3, GOLD)
        mcard(img, 890, "മാരുതി ഓഹരി ഇന്ന്", "Maruti share on 23 Dec", t, 17.8, RED, "−2%", RED)
        car(img, W / 2, 1320, .62 * back(seg(t, 17.1, 17.8)))
    else: img = end_card(img, t, END)
    src(img, "Sources: Maruti filing 22 Dec via Angel One, Particle, SMM, Lapaas Voice · 23 Dec 2026", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short1(t, True), S1_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
