"""YouTube Shorts, 20 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_20.py <n> out_silent.mp4      (n = 1 Jeddah LPG + oil $90, 2 gold vs a year ago, 3 no SMS under ₹500; 4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_20.py <n> --frame <t> out.png
Facts (checked 20 Dec 2026, two sources each) are in build/youtube/2026-12-20-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, cyl, en, big, panel, MF, GREY, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, barrel, pchart)
from yt_shorts_2026_12_17 import head
from yt_shorts_2026_12_18 import tanker, goldbar
from yt_shorts_2026_12_19 import vbars
from yt_shorts_2026_11_23 import coin3d

UP = (20, 150, 85)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _cylinder():
    """Generic domestic LPG cylinder (no brand): shaded red body, collar, valve, foot ring."""
    S = 3; w, h = 300, 520; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle([20 * S, 120 * S, 280 * S, 470 * S], 70 * S, fill=255); md.ellipse([20 * S, 100 * S, 280 * S, 260 * S], fill=255)
    im.paste(cyl(w * S, h * S, (210, 40, 36)), (0, 0), m)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([40 * S, 455 * S, 260 * S, 515 * S], 14 * S, fill=255)
    im.paste(cyl(w * S, h * S, (120, 24, 22)), (0, 0), m)
    d = ImageDraw.Draw(im)
    for x0, x1 in ((70, 110), (190, 230)):  # collar handles
        d.rounded_rectangle([x0 * S, 40 * S, x1 * S, 130 * S], 12 * S, outline=(150, 28, 24), width=12 * S)
    d.arc([70 * S, 10 * S, 230 * S, 110 * S], 180, 360, fill=(170, 32, 28), width=14 * S)
    d.rounded_rectangle([128 * S, 62 * S, 172 * S, 116 * S], 8 * S, fill=(180, 184, 196)); d.rectangle([140 * S, 46 * S, 160 * S, 64 * S], fill=(120, 124, 136))
    d.line([(24 * S, 300 * S), (276 * S, 300 * S)], fill=(150, 26, 22), width=5 * S)
    d.rounded_rectangle([70 * S, 330 * S, 230 * S, 400 * S], 14 * S, fill=(250, 248, 244))
    d.text((150 * S, 366 * S), "LPG", font=F("k", 50 * S), fill=(190, 36, 32), anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def cylinder(img, cx, cy, s, alert=0.0):
    if s < .05: return
    shadow(img, (cx - 120 * s, cy + 235 * s, cx + 120 * s, cy + 270 * s), 18, 16, 130, (0, 6))
    p = _cylinder().resize((int(300 * s), int(520 * s)), Image.LANCZOS); img.paste(p, (int(cx - 150 * s), int(cy - 260 * s)), p)
    if alert > 0:
        r = 56 * s * back(alert); bx, by = cx + 130 * s, cy - 210 * s; d = ImageDraw.Draw(img)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=GOLD, outline=WHITE, width=max(3, int(r * .12)))
        if r > 12: d.text((bx, by + 2), "?", font=F("k", r * 1.2), fill=INK, anchor="mm")

def drone(img, cx, cy, s, t):
    """Small generic quad-rotor silhouette (no damage shown)."""
    if s < .05: return
    d = ImageDraw.Draw(img, "RGBA"); y = cy + 8 * s * math.sin(t * 5)
    d.rounded_rectangle([cx - 60 * s, y - 18 * s, cx + 60 * s, y + 18 * s], 12 * s, fill=(46, 50, 62))
    for k in (-1, 1):
        d.line([(cx, y), (cx + k * 120 * s, y - 30 * s)], fill=(70, 74, 88), width=max(2, int(10 * s)))
        rx = cx + k * 120 * s; ry = y - 40 * s; spin = abs(math.sin(t * 30 + k))
        d.ellipse([rx - 70 * s * spin - 6, ry - 8 * s, rx + 70 * s * spin + 6, ry + 8 * s], fill=(200, 205, 220, 150))
    d.ellipse([cx - 10 * s, y + 6 * s, cx + 10 * s, y + 26 * s], fill=(230, 60, 50))

def sms_phone(img, cx, cy, s, t, mode="sms", strike=0.0):
    """Generic phone (no brand) showing a bank alert: mode 'sms' = text message bubble, 'mail' = email row."""
    if s < .05: return
    w, h = int(420 * s), int(760 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(60 * s), 26, 130, (0, 14)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], int(60 * s), fill=(24, 26, 32), outline=(150, 156, 170), width=max(2, int(5 * s)))
    sx0, sy0, sx1, sy1 = x0 + int(20 * s), y0 + int(64 * s), x0 + w - int(20 * s), y0 + h - int(44 * s)
    scr = vgrad(sx1 - sx0, sy1 - sy0, (236, 240, 248), (206, 214, 230)); img.paste(scr, (sx0, sy0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - 54 * s, y0 + 24 * s, cx + 54 * s, y0 + 42 * s], int(9 * s), fill=(60, 62, 70))
    d.text((sx0 + 30 * s, sy0 + 40 * s), "9:41", font=F("b", 34 * s), fill=INK, anchor="lm")
    by = sy0 + 150 * s; bw = sx1 - sx0 - 40 * s
    if mode == "sms":
        d.rounded_rectangle([sx0 + 20 * s, by, sx0 + 20 * s + bw, by + 190 * s], int(30 * s), fill=WHITE)
        d.ellipse([sx0 + 40 * s, by + 24 * s, sx0 + 96 * s, by + 80 * s], fill=(46, 184, 114)); d.text((sx0 + 68 * s, by + 52 * s), "₹", font=F("k", 36 * s), fill=WHITE, anchor="mm")
        d.text((sx0 + 112 * s, by + 52 * s), "BANK · SMS", font=F("b", 30 * s), fill=(90, 96, 110), anchor="lm")
        d.text((sx0 + 44 * s, by + 120 * s), "₹499 · UPI", font=F("k", 44 * s), fill=INK, anchor="lm")
        if strike > 0:
            q = ease(strike); d.line([(sx0 + 30 * s, by + 120 * s), (sx0 + 30 * s + bw * q, by + 120 * s)], fill=RED, width=max(3, int(10 * s)))
            r = 80 * s * back(strike); bx, bby = cx, by + 360 * s
            d.ellipse([bx - r, bby - r, bx + r, bby + r], fill=RED, outline=WHITE, width=max(3, int(8 * s)))
            if r > 20: d.text((bx, bby + 2), "NO SMS", font=F("k", 34 * s), fill=WHITE, anchor="mm")
    else:
        for k, (lab, col) in enumerate((("Email alert", (82, 140, 255)), ("In the app", (46, 184, 114)))):
            yy = by + k * 220 * s; q = back(seg(t, 12.4 + k * 1.6, 13.0 + k * 1.6))
            if q <= 0: continue
            d.rounded_rectangle([sx0 + 20 * s + (1 - q) * 60, yy, sx0 + 20 * s + bw, yy + 180 * s], int(30 * s), fill=WHITE)
            d.ellipse([sx0 + 40 * s, yy + 24 * s, sx0 + 96 * s, yy + 80 * s], fill=col); d.text((sx0 + 68 * s, yy + 52 * s), "✓", font=F("k", 34 * s), fill=WHITE, anchor="mm")
            d.text((sx0 + 112 * s, yy + 52 * s), lab, font=F("b", 30 * s), fill=(90, 96, 110), anchor="lm")
            d.text((sx0 + 44 * s, yy + 122 * s), "₹499 · UPI", font=F("k", 40 * s), fill=INK, anchor="lm")

# ---------------- Short 1: drone hits Jeddah LPG firm, 4 tankers ablaze, Brent $90 ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,11.0:riser,12.0:swoosh,12.4:tick*8,14.0:hit,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 2011)
    if t < 6.0:
        ml(img, "സൗദി ഗ്യാസ് കമ്പനിയിൽ ഡ്രോൺ!", 320, t, -1, 90, WHITE); ml(img, "എണ്ണ വില എങ്ങോട്ട്?", 445, t, -1, 110, GOLD)
        big(img, f"${count(0, 90.01, t, -1.0, 2.4):.2f}", 650, t, -1, 280, CORAL)
        en(img, "Brent crude, per barrel · Friday 18 Dec close", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "+6.2% in one week", t, 3.0, GOLD, INK, 60, 50)
        sc = back(seg(t, -.8, 0)); barrel(img, W / 2 - 230, 1300, .78 * sc); cylinder(img, W / 2 + 200, 1290, .62 * sc)
        drone(img, W / 2 + 40 + 400 * (1 - ease(seg(t, -1, 1.2))), 1080, .7, t); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്താണ് സംഭവിച്ചത്?", "What happened this weekend")
        mcard(img, 660, "ജിദ്ദയിലെ LPG കമ്പനിയിൽ ഡ്രോൺ", "Houthi drone, Saudi says · 20 Dec", t, 6.6, RED)
        mcard(img, 890, "ഹോർമുസിൽ 4 ടാങ്കറുകൾക്ക് തീ", "Iran says 4 tankers hit · Sat 19 Dec", t, 8.4, GOLD, "4", RED)
        for k, x in enumerate((300, 780)): tanker(img, x, 1300 + 30 * k, .5 * back(seg(t, 6.8 + .3 * k, 7.5 + .3 * k)), t, seg(t, 8.4 + .3 * k, 8.9 + .3 * k), "!")
    elif t < 17.0:
        head(img, t, 12.0, "ഒരാഴ്ചയിൽ എണ്ണ വില", "Brent crude, daily closes")
        big(img, "+$5.24", 690, t, 12.6, 200, CORAL); en(img, "a barrel in one week (+6.2%)", 850, t, 14.0, 52, WHITE)
        pchart(img, t, 12.4, [(0, 84.77), (3, 84.78), (4, 83.17), (5, 86.18), (6, 89.66), (7, 90.01)], CORAL, "$84.77 · 11 Dec", "$90.01 · 18 Dec")
        img = shake(img, t, 14.0, 8, .3)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഗ്യാസ് സിലിണ്ടർ: മാറ്റമില്ല", "Home LPG, Delhi · 16 Dec", t, 17.4, GOLD, "₹942", INK)
        mcard(img, 890, "തിങ്കളാഴ്ച എണ്ണ വില ശ്രദ്ധിക്കൂ", "Costlier oil can push fuel & gas prices up", t, 17.8, RED)
        cylinder(img, W / 2, 1270, .6 * back(seg(t, 17.1, 17.8)), seg(t, 17.8, 18.3))
    else: img = end_card(img, t, END)
    src(img, "Sources: Arab News, Daily Sabah, Reuters via EnergyNow, Upstox, Goodreturns · 18–20 Dec 2026", t); return img

# ---------------- Short 2: Kerala gold vs a year ago ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:coin*4,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
def short2(t, ig=False):
    img = scene_bg(t, "mint", 2022)
    if t < 6.0:
        ml(img, "കഴിഞ്ഞ വർഷം ₹1 ലക്ഷം കടന്നു", 320, t, -1, 92, WHITE); ml(img, "ഇന്ന് ഒരു പവന് എത്ര?", 445, t, -1, 110, GOLD)
        big(img, f"₹{inr(count(101600, 93480, t, -1.0, 2.4))}", 650, t, -1, 250, GOLD)
        en(img, "Kerala 22K gold, 1 pavan · Sunday 20 Dec 2026", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "₹8,120 less than a year ago", t, 3.0, GOLD, INK, 56, 46)
        sc = back(seg(t, -.8, 0)); goldbar(img, W / 2 - 170, 1330, .95 * sc, -4); goldbar(img, W / 2 + 170, 1300, .95 * sc, 5)
        img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഒരു വർഷം മുമ്പും ഇന്നും", "One pavan (8 g), 22K, Kerala")
        mcard(img, 660, "23 ഡിസംബർ 2025", "First day over ₹1 lakh", t, 6.6, GOLD, "₹1,01,600", INK)
        mcard(img, 890, "20 ഡിസംബർ 2026", "Today (Sunday)", t, 8.4, LGREEN, "₹93,480", UP)
        for k in range(3):
            r = int(80 * back(seg(t, 8.6 + .2 * k, 9.2 + .2 * k)))
            if r > 6: coin3d(img, 300 + k * 240, 1320 + 16 * math.sin(t * 2.4 + k), r)
    elif t < 17.0:
        head(img, t, 12.0, "10 പവന് എത്ര കുറവ്?", "For a 10-pavan wedding set")
        money_panel(img, t, "10 × (₹1,01,600 − ₹93,480)", 0, 81200, "Gold price only", UP, lambda v: "−₹" + inr(v))
        en(img, "GST and making charges are extra", 1110, t, 14.0, 46, WHITE, "s")
        goldbar(img, W / 2, 1340, .8 * back(seg(t, 12.2, 12.9)), 3); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "അപ്പോൾ സ്വർണം വിലകുറഞ്ഞോ?", "Cheap? Look back two years")
        pill(img, W / 2, 650, "Still +63% since 1 Jan 2025", t, 17.8, GOLD, INK, 56, 46)
        vbars(img, t, 17.3, [("1 Jan 25", 57200, "₹57,200"), ("23 Dec 25", 101600, "₹1.02 L"), ("Today", 93480, "₹93,480")], 1400, 480,
              [(200, 202, 212), (245, 195, 0), (90, 220, 130)])
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Onmanorama, Kerala Kaumudi (23 Dec 2025) · ETV Bharat, Times Kerala (19–20 Dec 2026)", t); return img

def ig_end(img, t, t0):
    ml(img, "സ്വർണം വാങ്ങാൻ നോക്കുന്നവർക്ക്", 450, t, t0, 86, WHITE); ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 90, GOLD)
    en(img, "Send this to someone buying gold", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "Buy now or wait? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    goldbar(img, W / 2, 1330, .7 * back(seg(t, t0 + .5, t0 + 1)), 3); return img

# ---------------- Short 3: no bank SMS for UPI payments up to ₹500 ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,4.0:fail,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.4:ding,14.0:ding,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t):
    img = scene_bg(t, "sky", 2033)
    if t < 6.0:
        ml(img, "ജനുവരി 1 മുതൽ", 320, t, -1, 100, WHITE); ml(img, "ഈ SMS ഇനി വരില്ല!", 445, t, -1, 112, GOLD)
        big(img, f"₹{count(0, 500, t, -1.0, 2.4):.0f}", 650, t, -1, 280, WHITE)
        en(img, "No bank SMS for UPI payments up to ₹500", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "HDFC from 1 Jan · ICICI from 7 Jan", t, 3.0, GOLD, INK, 50, 44)
        sms_phone(img, W / 2, 1255, .54 * back(seg(t, -.8, 0)), t, "sms", seg(t, 4.0, 4.7)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്താണ് മാറ്റം?", "What changes at two big banks")
        mcard(img, 660, "HDFC: ₹500 വരെ SMS ഇല്ല", "HDFC Bank: UPI ≤ ₹500", t, 6.6, RED, "1 Jan", RED)
        mcard(img, 890, "ICICI: ₹500 വരെ SMS ഇല്ല", "ICICI Bank: e-payments ≤ ₹500", t, 8.4, GOLD, "7 Jan", INK)
        pill(img, W / 2, 1100, "RBI: SMS still a must above ₹500", t, 8.4, WHITE, INK, 50, 44)
        calendar(ImageDraw.Draw(img), W / 2, 1320, 1.1 * back(seg(t, 6.8, 7.4)), "1") if t > 6.8 else None
    elif t < 17.0:
        head(img, t, 12.0, "അലർട്ട് ഇനി എവിടെ?", "Where small-payment alerts go")
        mcard(img, 660, "ഇമെയിൽ അലർട്ട് തുടരും", "Email alerts continue", t, 12.4, BLUE)
        mcard(img, 890, "ബാങ്ക് / UPI ആപ്പിൽ നോക്കൂ", "Check your bank or UPI app", t, 14.0, LGREEN)
        sms_phone(img, W / 2, 1265, .52 * back(seg(t, 12.1, 12.8)), t, "mail")
    elif t < END:
        head(img, t, 17.0, "ജനുവരി 1: മറ്റ് 2 കാര്യങ്ങൾ", "Two more things before 1 Jan")
        mcard(img, 660, "WhatsApp-ന് SIM ബൈൻഡിംഗ്", "Existing users can keep using it", t, 17.4, GOLD)
        mcard(img, 890, "ITR ഫയൽ ചെയ്തോ?", "Late ITR fee: up to ₹5,000", t, 17.8, RED, "31 Dec", RED)
        sms_phone(img, W / 2, 1265, .52 * back(seg(t, 17.1, 17.8)), t, "sms", 1.0)
    else: img = end_card(img, t, END)
    src(img, "Sources: The Daily Pioneer, IBTimes India, Udayavani (17–20 Dec 2026), CareerIndia, StudyCafe", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short2(t, True), S2_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
