"""YouTube Shorts, 26 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_26.py <n> out_silent.mp4      (n = 1 belated ITR: 5 days left, 2 RBI fraud refund up to ₹25,000 from 1 Jan, 3 US chip bill vs China's 91% rare earths; 4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_26.py <n> --frame <t> out.png
Facts (checked 26 Dec 2026, two sources each) are in build/youtube/2026-12-26-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, en, big, inr, end_card, money_panel, DUR, END, CORAL, LGREEN, vgrad)
from yt_shorts_2026_12_17 import head, car
from yt_shorts_2026_12_18 import aichip
from yt_shorts_2026_12_20 import sms_phone
from yt_shorts_2026_12_21 import vault
from yt_shorts_2026_12_22 import arrow
from yt_shorts_2026_11_23 import GREY, coin3d

UP = (20, 150, 85)

# ---------------- props ----------------
def calpage(img, cx, cy, s, day="31", month="DEC", tear=0.0):
    """Shaded desk-calendar page; tear>0 lifts the page off (countdown feel)."""
    if s < .05: return
    w, h = int(360 * s), int(400 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(40 * s), 22, 130, (0, 14))
    body = vgrad(w, h, (255, 255, 255), (222, 226, 236)); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(40 * s), fill=255)
    img.paste(body, (x0, y0), m); d = ImageDraw.Draw(img)
    top = vgrad(w, int(110 * s), (240, 70, 70), (180, 30, 40)); tm = Image.new("L", top.size, 0); ImageDraw.Draw(tm).rounded_rectangle([0, 0, w - 1, int(110 * s) + 40], int(40 * s), fill=255)
    img.paste(top, (x0, y0), tm); d = ImageDraw.Draw(img)
    for dx in (-.28, .28): d.rounded_rectangle([cx + dx * w - 12 * s, y0 - 26 * s, cx + dx * w + 12 * s, y0 + 30 * s], int(10 * s), fill=(60, 64, 76))
    d.text((cx, y0 + 56 * s), month, font=F("k", 64 * s), fill=WHITE, anchor="mm")
    d.text((cx, y0 + 252 * s), day, font=F("k", 190 * s), fill=INK, anchor="mm")
    if tear > 0:
        q = ease(tear); ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        yy = y0 + 110 * s - q * 260 * s
        od.rounded_rectangle([x0 + q * 120 * s, yy, x0 + w + q * 120 * s, yy + h - 110 * s], int(30 * s), fill=(250, 250, 252, int(255 * (1 - q))))
        img.paste(ov, (0, 0), ov)

def taxdoc(img, cx, cy, s, stamp=0.0, txt="ITR"):
    """Paper return with lines and a stamp that slams in."""
    if s < .05: return
    w, h = int(300 * s), int(380 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(24 * s), 20, 120, (0, 12))
    img.paste(vgrad(w, h, (255, 255, 255), (230, 233, 240)), (x0, y0)); d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x0 + w, y0 + int(70 * s)], fill=(40, 60, 110)); d.text((cx, y0 + 35 * s), txt, font=F("k", 44 * s), fill=WHITE, anchor="mm")
    for i in range(6): d.rounded_rectangle([x0 + 34 * s, y0 + (110 + i * 40) * s, x0 + w - (34 + 50 * (i % 2)) * s, y0 + (124 + i * 40) * s], int(6 * s), fill=(206, 210, 220))
    if stamp > 0:
        r = back(stamp); lay = Image.new("RGBA", (int(260 * s), int(110 * s)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([4, 4, lay.width - 5, lay.height - 5], int(16 * s), outline=(220, 40, 40, 235), width=max(3, int(9 * s)))
        ld.text((lay.width / 2, lay.height / 2), "LATE FEE", font=F("k", 46 * s), fill=(220, 40, 40, 235), anchor="mm")
        lay = lay.rotate(-14, Image.BICUBIC, expand=True); k = max(.05, 1.6 - .6 * r); lay = lay.resize((max(2, int(lay.width * k)), max(2, int(lay.height * k))), Image.LANCZOS)
        img.paste(lay, (int(cx - lay.width / 2), int(cy + 40 * s - lay.height / 2)), lay)

@functools.lru_cache(None)
def _magnet():
    """Horseshoe magnet: shaded red body, silver poles (drawn at 3x)."""
    S = 3; n = 400 * S; im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m)
    md.arc([60 * S, 40 * S, 340 * S, 320 * S], 180, 360, fill=255, width=90 * S)
    md.rectangle([60 * S, 180 * S, 150 * S, 300 * S], fill=255); md.rectangle([250 * S, 180 * S, 340 * S, 300 * S], fill=255)
    im.paste(vgrad(n, n, (255, 110, 100), (150, 20, 30), True), (0, 0), m)
    hl = Image.new("L", im.size, 0); ImageDraw.Draw(hl).arc([84 * S, 64 * S, 316 * S, 296 * S], 200, 340, fill=110, width=14 * S); im.paste((255, 220, 215), (0, 0), hl.filter(ImageFilter.GaussianBlur(6 * S)))
    for x in (60, 250):
        p = Image.new("L", im.size, 0); ImageDraw.Draw(p).rectangle([x * S, 300 * S, (x + 90) * S, 370 * S], fill=255)
        im.paste(vgrad(n, n, (245, 247, 252), (130, 136, 150), True), (0, 0), p)
    return im.resize((400, 400), Image.LANCZOS)

def magnet(img, cx, cy, s, rot=0.0, sparks=0.0, t=0.0):
    if s < .05: return
    k = int(400 * s); shadow(img, (cx - 150 * s, cy + 170 * s, cx + 150 * s, cy + 200 * s), 18, 18, 130, (0, 8))
    p = _magnet().rotate(rot, Image.BICUBIC).resize((k, k), Image.LANCZOS); img.paste(p, (int(cx - k / 2), int(cy - k / 2)), p)
    if sparks > 0:  # field lines under the poles
        d = ImageDraw.Draw(img)
        for j in range(3):
            r = (60 + 50 * j + 30 * ((t * 1.5) % 1)) * s; a = int(200 * sparks * (1 - j / 3))
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).arc([cx - r, cy + 150 * s - r * .6, cx + r, cy + 150 * s + r * .6], 20, 160, fill=(150, 200, 255, a), width=max(2, int(6 * s)))
            img.paste(ov, (0, 0), ov)

def ore(img, cx, cy, s, t=0.0, label="91%"):
    """Pile of shaded mineral nuggets with a label badge (generic, no flags)."""
    if s < .05: return
    shadow(img, (cx - 230 * s, cy + 60 * s, cx + 230 * s, cy + 100 * s), 30, 20, 140, (0, 6)); d = ImageDraw.Draw(img)
    for i, (dx, dy, r) in enumerate([(-150, 40, 70), (-50, 50, 80), (60, 45, 75), (160, 50, 62), (-100, -30, 68), (10, -40, 78), (115, -25, 64), (-30, -105, 66)]):
        x, y, rr = cx + dx * s, cy + dy * s, r * s
        g = vgrad(int(2 * rr), int(2 * rr), (200, 206, 222), (70, 76, 96)); m = Image.new("L", g.size, 0)
        pts = [(rr + rr * .95 * math.cos(a + i), rr + rr * .85 * math.sin(a + i)) for a in [k * math.pi / 3.5 for k in range(7)]]
        ImageDraw.Draw(m).polygon(pts, fill=255); img.paste(g, (int(x - rr), int(y - rr)), m)
        tw = .5 + .5 * math.sin(t * 3 + i * 1.7)
        if tw > .8: d.ellipse([x - 6 * s, y - rr * .4 - 6 * s, x + 6 * s, y - rr * .4 + 6 * s], fill=(255, 255, 255))
    if label: pill(img, cx, cy - 210 * s, label, 99, 0, GOLD, INK, int(64 * s), int(46 * s))

# ---------------- Short 1: belated ITR, 5 days left ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:hit,12.0:swoosh,12.8:coin*6,14.0:fail,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 2611)
    if t < 6.0:
        ml(img, "ഇൻകം ടാക്സ് റിട്ടേൺ ഫയൽ ചെയ്തില്ലേ?", 320, t, -1, 92, WHITE); ml(img, "ഇനി എത്ര ദിവസം?", 445, t, -1, 112, GOLD)
        big(img, f"{round(count(30, 5, t, -1.0, 2.4))} DAYS", 650, t, -1, 250, CORAL)
        en(img, "Belated ITR: last date 31 Dec 2026", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "FY 2025-26 (AY 2026-27)", t, 3.0, GOLD, INK, 56, 46)
        calpage(img, W / 2, 1300, .95 * back(seg(t, -.8, .1)), "31", "DEC", seg(t, .2, 1.0) * 0); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇപ്പോൾ ഫയൽ ചെയ്താൽ", "File now: late fee")
        mcard(img, 660, "വരുമാനം ₹5 ലക്ഷം വരെ", "Income up to ₹5 lakh", t, 6.6, GOLD, "₹1,000", RED)
        mcard(img, 890, "₹5 ലക്ഷത്തിന് മുകളിൽ", "Income above ₹5 lakh", t, 8.8, CORAL, "₹5,000", RED)
        taxdoc(img, W / 2, 1290, .85 * back(seg(t, 6.2, 6.9)), seg(t, 8.8, 9.3))
    elif t < 17.0:
        head(img, t, 12.0, "31-ന് ശേഷം റീഫണ്ട്?", "After 31 Dec: only ITR-U")
        money_panel(img, t, "Example: TDS refund on FD interest", 30000, 0, "ITR-U: no refund, +25% or more tax", RED)
        en(img, "Updated return (ITR-U) cannot claim a refund", 1110, t, 14.0, 46, WHITE, "s")
        for k in range(3):
            r = 60 * back(seg(t, 12.2 + .15 * k, 12.8 + .15 * k))
            if r > 4: coin3d(img, 360 + k * 180, 1330 + 14 * math.sin(t * 2.5 + k), r)
    elif t < END:
        head(img, t, 17.0, "ഫയൽ ചെയ്തവരും ശ്രദ്ധിക്കൂ", "Already filed? Revise by 31 Dec")
        mcard(img, 660, "തിരുത്താൻ 31 വരെ ഫീസില്ല", "Revised return: free until 31 Dec", t, 17.3, LGREEN, "₹0", UP)
        mcard(img, 890, "ജനുവരി 1 മുതൽ ഫീസ്", "1 Jan – 31 Mar 2027", t, 17.8, CORAL, "₹1k–5k", RED)
        calpage(img, W / 2, 1300, .62 * back(seg(t, 17.1, 17.8)), "31", "DEC")
    else: img = end_card(img, t, END)
    src(img, "Sources: Income Tax Dept FAQ, Outlook Money, marketcalls, Bharat Samachar · Dec 2026 · education only", t); return img

# ---------------- Short 2: RBI fraud refund up to ₹25,000 from 1 Jan ----------------
S2_CUES = "0:boom,0.2:coin*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:ding,12.0:swoosh,12.8:coin*6,14.0:ding,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short2(t, ig=False):
    img = scene_bg(t, "sky", 2622)
    if t < 6.0:
        ml(img, "ഓൺലൈൻ തട്ടിപ്പിൽ പണം പോയാൽ", 320, t, -1, 94, WHITE); ml(img, "ബാങ്ക് തിരികെ തരും?", 445, t, -1, 110, GOLD)
        big(img, "₹" + inr(count(0, 25000, t, -1.0, 2.4)), 650, t, -1, 250, LGREEN)
        en(img, "New RBI rule for frauds from 1 Jan 2027", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "85% of the loss, up to ₹25,000", t, 3.0, GOLD, INK, 56, 46)
        vault(img, W / 2, 1300, .72 * back(seg(t, -.8, .1)), t * 25, seg(t, 2.4, 2.9), "₹", UP); img = shake(img, t, 2.4, 10, .35)
    elif t < 12.0:
        head(img, t, 6.0, "ആർക്കൊക്കെ കിട്ടും?", "Who can claim it")
        mcard(img, 660, "നഷ്ടം ₹50,000 വരെ മാത്രം", "Total loss up to ₹50,000", t, 6.6, GOLD, "≤₹50k", INK)
        mcard(img, 890, "5 ദിവസത്തിനകം പരാതി", "Report to bank + 1930 within", t, 8.8, CORAL, "5 days", RED)
        sms_phone(img, W / 2, 1330, .55 * back(seg(t, 6.2, 6.9)), t)
    elif t < 17.0:
        head(img, t, 12.0, "₹20,000 പോയാൽ എത്ര കിട്ടും?", "Example: you lose ₹20,000")
        money_panel(img, t, "85% of ₹20,000 comes back", 0, 17000, "Once in a lifetime · bank pays in 5 days", UP)
        en(img, "Lose ₹40,000? Cap applies: ₹25,000", 1110, t, 14.0, 48, WHITE, "s")
        for k in range(3):
            r = 60 * back(seg(t, 12.2 + .15 * k, 12.8 + .15 * k))
            if r > 4: coin3d(img, 360 + k * 180, 1330 + 14 * math.sin(t * 2.5 + k), r)
    elif t < END:
        head(img, t, 17.0, "ജനുവരി 1 മുതൽ കൂടി", "Also from 1 Jan")
        mcard(img, 660, "ലോൺ റിക്കവറി കോൾ", "Recovery calls only", t, 17.3, GOLD, "8am–7pm", INK)
        mcard(img, 890, "ബാങ്ക് SMS നിർബന്ധം", "Instant SMS required above", t, 17.8, LGREEN, "₹500", UP)
        vault(img, W / 2, 1290, .5 * back(seg(t, 17.1, 17.8)), t * 20, seg(t, 17.6, 18.1), "✓", UP)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: RBI directions (24 Jun 2026) via Bharat Samachar, Adda247, Business Today · education only", t); return img

def ig_end(img, t, t0):
    ml(img, "വീട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ", 450, t, t0, 80, WHITE); ml(img, "1930 ഓർത്തുവെക്കൂ", 575, t, t0 + .1, 88, GOLD)
    en(img, "Send this to your family · cyber helpline 1930", 700, t, t0 + .2, 46, WHITE); pill(img, W / 2, 830, "Comment: ever got a fraud call?", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    vault(img, W / 2, 1330, .45 * back(seg(t, t0 + .2, t0 + .8)), t * 20); return img

# ---------------- Short 3: US chip bill vs China's 91% of refined rare earths ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.8:hit,11.0:riser,12.0:swoosh,12.8:tick*8,14.0:hit,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t):
    img = scene_bg(t, "berry", 2633)
    if t < 6.0:
        ml(img, "നിങ്ങളുടെ ഫോണിലെ കാന്തം", 320, t, -1, 100, WHITE); ml(img, "എവിടെ നിന്ന് വരുന്നു?", 445, t, -1, 108, GOLD)
        big(img, f"{round(count(0, 91, t, -1.0, 2.4))}%", 650, t, -1, 280, CORAL)
        en(img, "of refined rare earths are made in China", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Magnets: 94% (IEA, 2024)", t, 3.0, GOLD, INK, 56, 46)
        magnet(img, W / 2, 1290 + 10 * math.sin(t * 2), .9 * back(seg(t, -.8, .1)), 6 * math.sin(t * 1.4), seg(t, 2.4, 3.0), t); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇപ്പോൾ എന്ത് സംഭവിച്ചു?", "US–China chip fight")
        mcard(img, 660, "AI ചിപ്പ് കയറ്റുമതി നിയന്ത്രണം", "US bill passed; Trump says he'll sign", t, 6.6, GOLD)
        mcard(img, 890, "ചൈന: തിരിച്ചടിക്കും", "China weighs a rare-earth halt", t, 8.8, CORAL, "!", RED)
        aichip(img, 330, 1300, .7 * back(seg(t, 6.2, 6.9))); ore(img, 760, 1330, .62 * back(seg(t, 8.8, 9.4)), t, "")
    elif t < 17.0:
        head(img, t, 12.0, "എത്ര വലിയ റിസ്ക്?", "If China's curbs ran in full")
        money_panel(img, t, "Output outside China at risk, a year (IEA)", 0, 6.5, "Cars alone: over $3 trillion", RED, fmt=lambda v: f"${v:.1f} trillion")
        en(img, "IEA estimate, July 2026 · not a certainty", 1110, t, 14.0, 46, WHITE, "s")
        car(img, W / 2, 1330, .55 * back(seg(t, 12.2, 12.9)), -t * 200)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ഫോൺ, EV, കാർ, ഇയർഫോൺ", "Rare-earth magnets are inside", t, 17.3, GOLD)
        mcard(img, 890, "വിതരണം നിന്നാൽ വില കൂടാം", "Shortages could lift prices", t, 17.8, CORAL, "₹↑", RED)
        magnet(img, W / 2, 1300, .5 * back(seg(t, 17.1, 17.8)), 0, 1, t)
    else: img = end_card(img, t, END)
    src(img, "Sources: IEA, Al Jazeera, Benzinga, Reuters (via OilPrice, StockAnalysis) · 23–26 Dec 2026", t); return img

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
