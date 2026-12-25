"""YouTube Shorts, 25 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_25.py <n> out_silent.mp4      (n = 1 oil +49% in 2026, 2 Kerala gold +₹1,000 in 3 days (Christmas), 3 Bitcoin back at $50,000; 4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_25.py <n> --frame <t> out.png
Facts (checked 25 Dec 2026, two sources each) are in build/youtube/2026-12-25-pack.md.
"""
import sys, os, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, en, big, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel, pchart, btc, pump)
from yt_shorts_2026_12_17 import head
from yt_shorts_2026_12_18 import goldbar
from yt_shorts_2026_12_22 import arrow
from yt_shorts_2026_12_24 import tree
from yt_shorts_2026_11_23 import GREY, coin3d

UP = (20, 150, 85)

def droplet(img, cx, cy, s, label=""):
    """Shaded oil drop (generic) with an optional label inside."""
    if s <= .03: return
    w, h = int(220 * s), int(300 * s); lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = w / 2
    d.polygon([(w / 2, 0), (w * .06, h - r * 1.05), (w * .94, h - r * 1.05)], fill=(30, 30, 38, 255)); d.ellipse([0, h - 2 * r, w - 1, h - 1], fill=(30, 30, 38, 255))
    for k in range(10):  # soft highlight
        a = 90 - 8 * k; d.ellipse([w * .22 + k, h - r * 1.55 + k, w * .42 - k, h - r * 1.05 - k], fill=(200, 205, 230, max(0, a)))
    shadow(img, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(r), 16, 90, (0, 10))
    img.paste(lay, (int(cx - w / 2), int(cy - h / 2)), lay)
    if label and s > .5: ImageDraw.Draw(img).text((cx, cy + h * .2), label, font=F("k", int(56 * s)), fill=GOLD, anchor="mm")

# ---------------- Short 1: Brent crude +49% in 2026 ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:ding,12.0:swoosh,12.8:tick*6,14.0:hit,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
BRENT = [(0, 60.85), (292, 109.55), (349, 83.17), (356, 93.90), (358, 90.80)]
def short1(t):
    img = scene_bg(t, "night", 2511)
    if t < 6.0:
        ml(img, "ഈ വർഷം എണ്ണ വില", 320, t, -1, 100, WHITE); ml(img, "എത്ര കൂടി?", 445, t, -1, 116, GOLD)
        big(img, f"+{count(0, 49, t, -1.0, 2.4):.0f}%", 650, t, -1, 270, CORAL)
        en(img, "Brent crude in 2026: 1 Jan → 24 Dec", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "$60.85 → $90.80 a barrel", t, 3.0, GOLD, INK, 56, 46)
        barrel(img, W / 2 - 40, 1290, .95 * back(seg(t, -.8, .1))); arrow(img, 860, 1210, .8 * back(seg(t, 2.4, 2.9)), True, CORAL); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്തുകൊണ്ട് ഇത്ര കൂടി?", "Why oil rose so much")
        mcard(img, 660, "ഇറാൻ യുദ്ധം, ടാങ്കർ ആക്രമണം", "War since late Feb; attacks on tankers", t, 6.6, CORAL)
        mcard(img, 890, "ഒക്ടോബറിൽ $110 വരെ എത്തി", "Peak close: $109.55 on 19 Oct", t, 8.8, GOLD, "$110", INK)
        pchart(img, t, 7.2, BRENT, CORAL, "1 Jan", "24 Dec")
    elif t < 17.0:
        head(img, t, 12.0, "നിങ്ങൾക്ക് എന്ത്?", "Crude in ONE litre, in rupees")
        money_panel(img, t, "1 litre of crude (at ₹92.9 a dollar)", 36, 53, "+₹17.5 a litre this year", RED)
        en(img, "1 barrel = 159 litres · before refining and tax", 1110, t, 14.0, 46, WHITE, "s")
        barrel(img, W / 2, 1330 + 10 * math.sin(t * 2), .75 * back(seg(t, 12.2, 12.9)))
    elif t < END:
        head(img, t, 17.0, "പെട്രോൾ വിലയോ?", "And petrol in Kerala?")
        mcard(img, 660, "പെട്രോൾ വിലയിൽ മാറ്റമില്ല", "Thiruvananthapuram, 15–25 Dec", t, 17.3, GOLD, "₹115", INK)
        mcard(img, 890, "ചരക്ക്, വിമാന യാത്ര ചെലവ്", "Oil costs feed into freight and air fares", t, 17.8, CORAL)
        pump(img, W / 2, 1290, .62 * back(seg(t, 17.1, 17.8)), "115.49")
    else: img = end_card(img, t, END)
    src(img, "Sources: Reuters (via BusinessDay), ThisDay, Goodreturns, BankBazaar, PTI · 24–25 Dec 2026", t); return img

# ---------------- Short 2: Kerala gold +₹1,000 in 3 days, up on Christmas ----------------
S2_CUES = "0:boom,0.2:coin*10,2.4:hit,3.0:pop,6.0:whoosh,6.4:tick*8,9.0:pop,12.0:swoosh,12.8:coin*6,14.0:ding,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
GOLD3 = [(0, 92320), (1, 92480), (2, 93120), (3, 93320)]
def short2(t, ig=False):
    img = scene_bg(t, "mint", 2522)
    if t < 6.0:
        ml(img, "ക്രിസ്മസിനും സ്വർണം കയറി!", 320, t, -1, 96, WHITE); ml(img, "3 ദിവസം കൊണ്ട് എത്ര?", 445, t, -1, 108, GOLD)
        big(img, "+₹" + inr(count(0, 1000, t, -1.0, 2.4)), 650, t, -1, 250, GOLD)
        en(img, "Kerala 22K, one pavan: 22 Dec → 25 Dec", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Today ₹93,320 (+₹200)", t, 3.0, GOLD, INK, 58, 46)
        goldbar(img, W / 2, 1300 - 30 * ease(seg(t, 2.4, 3.0)), .95 * back(seg(t, -.8, .1))); arrow(img, 880, 1180, .7 * back(seg(t, 2.4, 2.9)), True, LGREEN)
        img = shake(img, t, 2.4, 10, .35)
    elif t < 12.0:
        head(img, t, 6.0, "തുടർച്ചയായ 3-ാം ദിവസം", "Third rise in a row")
        pill(img, W / 2, 640, "22 Dec ₹92,320 → 25 Dec ₹93,320", t, 6.4, (255, 255, 255), INK, 50, 44)
        pill(img, W / 2, 780, "World gold $3,637 an ounce (+0.9%)", t, 9.0, GOLD, INK, 50, 44)
        pchart(img, t, 6.4, GOLD3, GOLD, "22 Dec", "25 Dec")
    elif t < 17.0:
        head(img, t, 12.0, "ഒരു പവൻ ആഭരണം വാങ്ങിയാൽ?", "1 pavan jewellery bill today")
        money_panel(img, t, "Gold + 10% making + 3% GST", 93320, 105732, "Making ₹9,332 · GST ₹3,080", (160, 105, 0))
        en(img, "Making charge differs by shop and design", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3): goldbar(img, 300 + k * 240, 1330 + 8 * math.sin(t * 2 + k), .5 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)))
    elif t < END:
        head(img, t, 17.0, "എന്നാലും ഓർക്കുക", "Still far below the record")
        mcard(img, 660, "ജനുവരി 29 റെക്കോർഡ്", "29 Jan record: ₹1,31,160", t, 17.3, LGREEN, "−₹37,840", UP)
        mcard(img, 890, "ഒരു ഗ്രാം ഇന്ന്", "22K, one gram, 25 Dec", t, 17.8, GOLD, "₹11,665", INK)
        tree(img, W / 2, 1270, .8 * back(seg(t, 17.1, 17.8)), t)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Reporter Live, Sathyam Online, Malayalampress, Kerala Kaumudi · 25 Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "ഈ ക്രിസ്മസിന് സ്വർണം വാങ്ങിയോ?", 450, t, t0, 80, WHITE); ml(img, "കമന്റ് ചെയ്യൂ, ഷെയർ ചെയ്യൂ", 575, t, t0 + .1, 84, GOLD)
    en(img, "Bought gold this Christmas? Comment below", 700, t, t0 + .2, 48, WHITE); pill(img, W / 2, 830, "Share with someone buying gold", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .6 * back(seg(t, t0 + .2, t0 + .8))); return img

# ---------------- Short 3: Bitcoin back at $50,000 on Christmas ----------------
S3_CUES = "0:boom,0.2:coin*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:ding,12.0:swoosh,12.8:tick*6,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t):
    img = scene_bg(t, "berry", 2533)
    if t < 6.0:
        ml(img, "ക്രിസ്മസ് ദിനം ബിറ്റ്കോയിൻ", 320, t, -1, 96, WHITE); ml(img, "എവിടെ എത്തി?", 445, t, -1, 116, GOLD)
        big(img, "$" + f"{round(count(45395, 50000, t, -1.0, 2.4)):,}", 650, t, -1, 230, LGREEN)
        en(img, "Bitcoin back at $50,000 on 25 Dec", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "+10% since 22 Dec ($45,395)", t, 3.0, GOLD, INK, 56, 46)
        btc(img, W / 2, 1280 + 14 * math.sin(t * 2), 200 * back(seg(t, -.8, .1)), 8 * math.sin(t * 1.3), .80 + .2 * math.cos(t * 1.6)); img = shake(img, t, 2.4, 10, .35)
    elif t < 12.0:
        head(img, t, 6.0, "എന്തുകൊണ്ട് കയറി?", "Why it jumped")
        mcard(img, 660, "ഓപ്ഷൻ കരാറുകൾ തീർന്നു", "$9–10 billion in options expired", t, 6.6, GOLD)
        mcard(img, 890, "24 മണിക്കൂറിൽ കയറ്റം", "Up about 4% in 24 hours", t, 8.4, LGREEN, "+4%", UP)
        arrow(img, W / 2, 1300, .8 * back(seg(t, 8.4, 9.0)), True, LGREEN)
    elif t < 17.0:
        head(img, t, 12.0, "റെക്കോർഡിൽ നിന്ന് എത്ര താഴെ?", "Record: $126,080 on 6 Oct 2025")
        money_panel(img, t, "$1,000 bought at the record is now", 1000, 397, "−60% from the record", RED, fmt=lambda v: "$" + f"{round(v):,}")
        en(img, "Back to the record needs about +152%", 1110, t, 14.0, 50, WHITE, "s")
        btc(img, W / 2, 1320, 120 * back(seg(t, 12.2, 12.9)), 8 * math.sin(t * 1.3), .85 + .15 * math.cos(t * 1.6))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾ അറിയേണ്ടത്", "What it means for you")
        mcard(img, 660, "ദിവസങ്ങളിൽ 10% മാറ്റം", "10% moves in days, up or down", t, 17.3, GOLD, "±10%", INK)
        mcard(img, 890, "ETF-കളിൽ നിന്ന് പണം പോയി", "Net outflow, US ETFs, 2026", t, 17.8, CORAL, "~$8B", RED)
        for k in range(3):
            r = 62 * back(seg(t, 17.2 + .15 * k, 17.8 + .15 * k))
            if r > 4: btc(img, 360 + k * 180, 1320 + 14 * math.sin(t * 2.5 + k), r, 0, .9)
    else: img = end_card(img, t, END)
    src(img, "Sources: FX Leaders, CoinGecko, crypto.news, investingLive · 22–25 Dec 2026 · education only", t); return img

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
