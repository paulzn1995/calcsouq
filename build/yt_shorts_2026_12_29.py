"""YouTube Shorts, 29 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_29.py <n> out_silent.mp4      (n = 1 two ships hit in Hormuz, Brent up only ~1% to ~$91;
         2 Kerala gold −₹960 then +₹880 to ₹93,240 a pavan (weak rupee); 3 Alibaba, Tencent, CATL each down 40%+ in 2026;
         4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_29.py <n> --frame <t> out.png
Facts (checked 29 Dec 2026, two sources each) are in build/youtube/2026-12-29-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, en, big, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, vgrad, barrel, candles)
from yt_shorts_2026_12_17 import head, medal, DOLLAR, RUPEE
from yt_shorts_2026_12_18 import aichip, goldbar
from yt_shorts_2026_12_22 import arrow, seesaw
from yt_shorts_2026_12_28 import map_pin

UP = (20, 150, 85)

# ---------------- new prop: shaded cargo ship on a gentle swell (no damage shown) ----------------
@functools.lru_cache(None)
def _ship():
    S = 3; w, h = 560 * S, 300 * S; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    hull = [(20 * S, 170 * S), (540 * S, 170 * S), (500 * S, 260 * S), (70 * S, 260 * S)]
    hm = Image.new("L", (w, h), 0); ImageDraw.Draw(hm).polygon(hull, fill=255)
    im.paste(vgrad(w, h, (70, 78, 96), (24, 28, 40)), (0, 0), hm); d = ImageDraw.Draw(im)
    d.polygon([(70 * S, 236 * S), (500 * S, 236 * S), (490 * S, 260 * S), (80 * S, 260 * S)], fill=(170, 40, 40))  # red waterline
    d.line([(22 * S, 172 * S), (538 * S, 172 * S)], fill=(200, 206, 220), width=4 * S)
    for k in range(7):  # deck tanks / containers with a top highlight
        x = 110 * S + k * 52 * S; c = [(214, 120, 60), (60, 120, 190), (200, 200, 210)][k % 3]
        d.rounded_rectangle([x, 128 * S, x + 46 * S, 170 * S], 4 * S, fill=c); d.rectangle([x, 128 * S, x + 46 * S, 134 * S], fill=mix(c, (255, 255, 255), .45))
    d.rounded_rectangle([40 * S, 70 * S, 104 * S, 170 * S], 6 * S, fill=(236, 238, 244)); d.rectangle([92 * S, 70 * S, 104 * S, 170 * S], fill=(180, 186, 200))
    for r in range(3):
        for c in range(3): d.rectangle([48 * S + c * 18 * S, 82 * S + r * 26 * S, 60 * S + c * 18 * S, 96 * S + r * 26 * S], fill=(90, 150, 210))
    d.rectangle([60 * S, 30 * S, 80 * S, 70 * S], fill=(60, 64, 80)); d.rectangle([60 * S, 30 * S, 80 * S, 40 * S], fill=(214, 80, 60))
    return im.resize((560, 300), Image.LANCZOS)

def ship(img, cx, cy, s, t):
    if s < .05: return
    p = _ship().resize((int(560 * s), int(300 * s)), Image.LANCZOS).rotate(2.2 * math.sin(t * 1.6), Image.BICUBIC, expand=True)
    bob = 8 * s * math.sin(t * 1.6)
    shadow(img, (cx - 250 * s, cy + 120 * s, cx + 250 * s, cy + 150 * s), 18, 18, 120, (0, 6))
    img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2 + bob)), p); d = ImageDraw.Draw(img)
    for k in range(4):  # swell lines
        y = cy + 118 * s + k * 16 * s; ph = t * 2 + k
        d.line([(cx - 300 * s + 30 * math.sin(ph), y), (cx + 300 * s + 30 * math.sin(ph), y)], fill=(150, 200, 240), width=max(2, int(4 * s)))

# ---------------- Short 1: two ships hit in Hormuz, oil up only ~1% ----------------
S1_CUES = "0:boom,0.2:tick*8,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:pop,12.0:swoosh,12.6:pop,14.0:ding,17.0:whoosh,17.3:pop,17.8:pop,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 2911)
    if t < 6.0:
        ml(img, "ഹോർമുസിൽ 2 കപ്പലുകൾ ആക്രമിക്കപ്പെട്ടു", 320, t, -1, 84, WHITE); ml(img, "എണ്ണ വില എത്ര കൂടി?", 445, t, -1, 112, GOLD)
        big(img, f"${count(90.15, 91.2, t, -1.0, 2.4):.2f}", 650, t, -1, 240, WHITE)
        en(img, "Brent oil, a barrel: up only about 1% on 29 Dec", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "Two ships hit off Oman, 28 Dec", t, 3.0, GOLD, INK, 54, 46)
        ship(img, 430, 1300, .95 * back(seg(t, -.8, .1)), t); barrel(img, 850, 1300, .6 * back(seg(t, 1.6, 2.3)))
        arrow(img, 850, 1120, .45 * back(seg(t, 2.2, 2.9)), True, LGREEN); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്ത് സംഭവിച്ചു?", "What happened on Monday")
        mcard(img, 660, "ഹോർമുസിൽ ഡ്രോൺ ആക്രമണം", "Two ships struck leaving the strait", t, 6.6, CORAL, "2", RED)
        mcard(img, 890, "17 ഇന്ത്യൻ ജീവനക്കാർ", "One sailor died; 16 are safe", t, 8.8, GOLD, "17", INK)
        map_pin(img, W / 2, 1310, .82 * back(seg(t, 6.2, 6.9)), t, "Strait of Hormuz · 28 Dec")
    elif t < 17.0:
        head(img, t, 12.0, "എന്നിട്ടും വില കുറച്ചേ കൂടിയുള്ളൂ", "Why oil rose only a little")
        mcard(img, 660, "\"ഇറാനുമായി ഇപ്പോൾ യുദ്ധമില്ല\"", "Trump: \"not fighting now with Iran\"", t, 12.6, LGREEN, "≈", UP)
        mcard(img, 890, "പക്ഷേ ഈ വർഷം എണ്ണ കുതിച്ചു", "Brent up nearly 50% in 2026", t, 14.0, CORAL, "+50%", RED)
        for k in range(3): barrel(img, 300 + k * 240, 1330 + 10 * math.sin(t * 2 + k), .5 * back(seg(t, 12.3 + .2 * k, 13.0 + .2 * k)))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഇന്ത്യ എണ്ണ വാങ്ങുന്നത് പുറത്തുനിന്ന്", "India buys most of its oil abroad", t, 17.3, GOLD, "$", INK)
        mcard(img, 890, "പെട്രോൾ, LPG, യാത്രാ ചെലവ്", "Oil near $90 keeps fuel costs high", t, 17.8, CORAL, "↑", RED)
        ship(img, 400, 1310, .6 * back(seg(t, 17.1, 17.8)), t); barrel(img, 790, 1310, .55 * back(seg(t, 17.2, 17.9)))
    else: img = end_card(img, t, END)
    src(img, "Sources: Reuters (Arab News), The Company Chronicle, Antigua News, AFREEQUE · 28–29 Dec 2026", t); return img

# ---------------- Short 2: Kerala gold −₹960, then +₹880 ----------------
S2_CUES = "0:boom,0.2:coin*8,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:pop,12.0:swoosh,12.8:coin*6,14.0:ding,17.0:whoosh,17.3:pop,17.8:ding,21.0:success"
def short2(t, ig=False):
    img = scene_bg(t, "berry", 2922)
    if t < 6.0:
        ml(img, "ഇന്നലെ ഇടിഞ്ഞു, ഇന്ന് കയറി!", 320, t, -1, 100, WHITE); ml(img, "സ്വർണ വില എങ്ങോട്ട്?", 445, t, -1, 104, GOLD)
        big(img, "+₹" + inr(count(0, 880, t, -1.0, 2.4)), 650, t, -1, 250, LGREEN)
        en(img, "Kerala 22K gold, one pavan, 29 Dec", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "Yesterday it fell ₹960", t, 3.0, GOLD, INK, 56, 46)
        goldbar(img, W / 2, 1300 - 26 * ease(seg(t, .6, 2.4)), .95 * back(seg(t, -.8, .1)), 5 * math.sin(t * 1.4))
        arrow(img, 860, 1180, .7 * back(seg(t, 1.6, 2.4)), True, LGREEN); img = shake(img, t, 2.4, 10, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇന്നത്തെ വില", "Kerala gold rate, 29 Dec 2026")
        mcard(img, 660, "ഒരു പവൻ ₹93,240", "22K, 8 g · +₹880 today", t, 6.6, GOLD, "+880", UP)
        mcard(img, 890, "ഒരു ഗ്രാം ₹11,655", "Per gram · +₹110 today", t, 8.8, GOLD, "+110", UP)
        goldbar(img, 380, 1320, .7 * back(seg(t, 6.2, 6.9)), -4); goldbar(img, 720, 1300, .62 * back(seg(t, 8.6, 9.3)), 6)
    elif t < 17.0:
        head(img, t, 12.0, "ലോകത്ത് താഴെ, ഇവിടെ എന്തുകൊണ്ട്?", "Why: the rupee is weak")
        mcard(img, 660, "ലോക സ്വർണ വില താഴെ", "World gold about $3,600 an ounce", t, 12.6, CORAL, "↓", RED)
        mcard(img, 890, "രൂപ ദുർബലം: $1 = ₹93.5", "Weak rupee keeps Kerala gold up", t, 14.0, GOLD, "₹↓", RED)
        seesaw(img, W / 2, 1330, .7 * back(seg(t, 12.3, 13.0)), 4 + 12 * ease(seg(t, 14.0, 15.4)), t)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "10 പവൻ: ഒറ്റ ദിവസം കൂടി", "₹9.24 lakh → ₹9.32 lakh", t, 17.3, CORAL, "+8,800", RED)
        mcard(img, 890, "റെക്കോർഡിൽ നിന്ന് ₹37,920 താഴെ", "29 Jan record: ₹1,31,160", t, 17.8, LGREEN, "↓", UP)
        goldbar(img, W / 2, 1320, .62 * back(seg(t, 17.1, 17.8)), 4 * math.sin(t * 1.4))
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Kerala9, Times Kerala, ETV Bharat, Rio Times · 28–29 Dec 2026 · gold value only, no making/GST", t); return img

def ig_end(img, t, t0):
    ml(img, "സ്വർണം വാങ്ങാൻ ഇരിക്കുന്നവർക്ക്", 450, t, t0, 76, WHITE); ml(img, "ഷെയർ ചെയ്യൂ", 575, t, t0 + .1, 92, GOLD)
    en(img, "Share with someone buying wedding gold", 700, t, t0 + .2, 46, WHITE); pill(img, W / 2, 830, "Comment: buy now or wait?", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .6 * back(seg(t, t0 + .2, t0 + .8)), 4 * math.sin(t * 1.4))
    return img

# ---------------- Short 3: China's tech giants down 40%+ in 2026 ----------------
S3_CUES = "0:boom,0.2:tick*8,2.4:fail,3.0:pop,6.0:whoosh,6.6:pop,8.8:fail,12.0:swoosh,12.6:pop,14.0:hit,17.0:whoosh,17.3:coin*5,17.8:ding,21.0:success"
def short3(t):
    img = scene_bg(t, "sky", 2933)
    if t < 6.0:
        ml(img, "ചൈനയിലെ വമ്പൻ ടെക് ഓഹരികൾ", 320, t, -1, 92, WHITE); ml(img, "ഈ വർഷം എത്ര വീണു?", 445, t, -1, 112, GOLD)
        big(img, f"−{count(0, 40, t, -1.0, 2.4):.0f}%", 650, t, -1, 250, CORAL)
        en(img, "Alibaba, Tencent, CATL: each −40%+ this year", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "Hit by US AI-chip curbs", t, 3.0, GOLD, INK, 56, 46)
        candles(img, 200, 1140, 520, 300, seg(t, -.8, 2.4)); arrow(img, 850, 1290, .8 * back(seg(t, 1.6, 2.4)), False, RED)
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എത്ര വലിയ വീഴ്ച?", "How big is the fall")
        mcard(img, 660, "ചൈന ഓഹരി സൂചിക", "MSCI China: down 20%+", t, 6.6, CORAL, "−20%", RED)
        mcard(img, 890, "AI കമ്പനി Zhipu", "About −80% from its peak", t, 8.8, CORAL, "−80%", RED)
        aichip(img, 400, 1320, .72 * back(seg(t, 6.2, 6.9))); arrow(img, 760, 1320, .7 * back(seg(t, 8.6, 9.3)), False, RED)
    elif t < 17.0:
        head(img, t, 12.0, "എന്തുകൊണ്ട്?", "Why China tech fell")
        mcard(img, 660, "US AI ചിപ്പ് നിയന്ത്രണം", "New US chip law, 1 Jan", t, 12.6, GOLD, "!", RED)
        mcard(img, 890, "ചൈനയിൽ ഡിമാൻഡ് കുറവ്", "Weak economy, investors selling", t, 14.0, CORAL, "↓", RED)
        candles(img, 220, 1150, 640, 270, seg(t, 12.4, 15.0))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "₹1 ലക്ഷം −40% ആയാൽ", "Example: ₹1,00,000 → ₹60,000", t, 17.3, CORAL, "₹60k", RED)
        mcard(img, 890, "ഒരു രാജ്യത്ത് മാത്രം വേണ്ട", "Spread money across markets", t, 17.8, LGREEN, "✓", UP)
        for k in range(3): medal(img, 300 + k * 240, 1330 + 14 * math.sin(t * 2 + k), 100 * back(seg(t, 17.1 + .15 * k, 17.8 + .15 * k)), RUPEE if k != 1 else DOLLAR, .8 + .2 * math.cos(t * 1.6 + k))
    else: img = end_card(img, t, END)
    src(img, "Sources: Benzinga (FT data), KuCoin News, Startup Fortune · 28–29 Dec 2026 · example maths", t); return img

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
