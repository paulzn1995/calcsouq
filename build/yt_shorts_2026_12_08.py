"""YouTube Shorts, 8 Dec 2026: world money news + newest long-video teaser (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s).
All text kept between y 250 and 1540 (Instagram/YouTube overlays).
Render:  python3 build/yt_shorts_2026_12_08.py <n> out_silent.mp4      (n = 1, 2, 3; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_08.py <n> --frame <t> out.png
End card follows build/youtube/GROWTH_PLAN.md "## Ending (every video)" (subscribe + Instagram @calcsouq follow).
Facts (checked 8 Dec 2026, two sources each) are in build/youtube/2026-12-08-pack.md.
"""
import sys, os, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_11_23 import ml, en, big, card, panel, chart, gold_bar3d, coin3d, GREY
from yt_shorts_2026_11_24 import inr

DUR = 25.0
END = 21.0
LGREEN = (90, 220, 130)
SILVER = (205, 212, 222)

def src(img, txt, t):
    if t >= END: return
    d = ImageDraw.Draw(img); size = 36; f = F("s", size)
    while d.textlength(txt, font=f) > W - 80: size -= 1; f = F("s", size)
    d.text((W / 2, 1505), txt, font=f, fill=(170, 172, 185), anchor="mm")

def money_panel(img, t, label, v0, v1, reveal, rcol, fmt=lambda v: "₹" + inr(v)):
    """Beat 3: white panel with a count-up (12.8–14.0) and a reveal line (14.0 → 17.0)."""
    if panel(img, (140, 580, 940, 1040), t, 12.6):
        d = ImageDraw.Draw(img)
        v = count(v0, v1, t, 12.8, 14.0)
        lf = F("b", 48)
        while d.textlength(label, font=lf) > 740: lf = F("b", lf.size - 2)
        d.text((540, 680), label, font=lf, fill=(90, 95, 105), anchor="mm")
        vt = fmt(v); vf = F("k", 140)
        while d.textlength(vt, font=vf) > 740: vf = F("k", vf.size - 4)
        d.text((540, 820), vt, font=vf, fill=INK, anchor="mm")
        if t > 14.0:
            rf = F("k", 58)
            while d.textlength(reveal, font=rf) > 760: rf = F("k", rf.size - 2)
            d.text((540, 960), reveal, font=rf, fill=rcol, anchor="mm")

# ---------------- props (shaded, code-drawn) ----------------
def house3d(img, cx, cy, s, glow=0.0):
    if s < 0.05: return
    shadow(img, (cx - 210 * s, cy + 120 * s, cx + 210 * s, cy + 160 * s), 20, 20, 120, (0, 8)); d = ImageDraw.Draw(img)
    d.polygon([(cx + 150 * s, cy - 40 * s), (cx + 220 * s, cy - 10 * s), (cx + 220 * s, cy + 150 * s), (cx + 150 * s, cy + 140 * s)], fill=(170, 178, 196))
    d.rectangle([cx - 150 * s, cy - 40 * s, cx + 150 * s, cy + 140 * s], fill=(236, 238, 244))
    d.polygon([(cx - 185 * s, cy - 30 * s), (cx, cy - 175 * s), (cx + 185 * s, cy - 30 * s)], fill=(214, 80, 60))
    d.polygon([(cx, cy - 175 * s), (cx + 185 * s, cy - 30 * s), (cx + 250 * s, cy - 5 * s), (cx + 70 * s, cy - 150 * s)], fill=(160, 52, 40))
    d.rounded_rectangle([cx - 40 * s, cy + 30 * s, cx + 40 * s, cy + 140 * s], int(8 * s) + 1, fill=(120, 80, 50))
    win = mix((90, 140, 200), GOLD, glow)
    for wx in (-105, 65):
        d.rectangle([cx + (wx) * s, cy - 10 * s, cx + (wx + 45) * s, cy + 35 * s], fill=win, outline=WHITE, width=max(2, int(4 * s)))
    if s > .5: d.text((cx, cy - 75 * s), "₹", font=F("k", 70 * s), fill=WHITE, anchor="mm")

def droplet(img, cx, cy, r):
    if r < 3: return
    shadow(img, (cx - r, cy + r * .5, cx + r, cy + r * .9), 10, 10, 90, (0, 4)); d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r * .75, cx + r, cy + r * .75], fill=(150, 158, 170))
    d.ellipse([cx - r * .9, cy - r * .72, cx + r * .8, cy + r * .5], fill=SILVER)
    d.ellipse([cx - r * .55, cy - r * .5, cx - r * .05, cy - r * .2], fill=WHITE)

def atom(img, cx, cy, s, t, n_p, col):
    if s < 0.05: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(3):
        a = t * 0.9 + k * math.pi / 3
        pts = []
        for i in range(41):
            u = 2 * math.pi * i / 40
            x, y = 190 * s * math.cos(u), 70 * s * math.sin(u)
            pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
        od.line(pts, fill=col + (150,), width=max(2, int(5 * s)))
        u = t * 3 + k * 2.1; x, y = 190 * s * math.cos(u), 70 * s * math.sin(u)
        ex, ey = cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)
        od.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s], fill=WHITE + (255,))
    img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
    d.ellipse([cx - 62 * s, cy - 62 * s, cx + 62 * s, cy + 62 * s], fill=mix(col, INK, .25))
    d.ellipse([cx - 56 * s, cy - 58 * s, cx + 50 * s, cy + 46 * s], fill=col)
    d.text((cx, cy), str(n_p), font=F("k", 56 * s), fill=INK, anchor="mm")

def ev_car(img, cx, cy, s):
    """Generic electric car silhouette (no brand)."""
    if s < 0.05: return
    shadow(img, (cx - 230 * s, cy + 60 * s, cx + 230 * s, cy + 95 * s), 20, 18, 120, (0, 6)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - 240 * s, cy - 20 * s, cx + 240 * s, cy + 70 * s], int(40 * s), fill=(220, 50, 60))
    d.polygon([(cx - 140 * s, cy - 20 * s), (cx - 70 * s, cy - 95 * s), (cx + 90 * s, cy - 95 * s), (cx + 170 * s, cy - 20 * s)], fill=(200, 40, 50))
    d.polygon([(cx - 115 * s, cy - 25 * s), (cx - 60 * s, cy - 82 * s), (cx + 10 * s, cy - 82 * s), (cx + 10 * s, cy - 25 * s)], fill=(150, 190, 230))
    d.polygon([(cx + 25 * s, cy - 25 * s), (cx + 25 * s, cy - 82 * s), (cx + 85 * s, cy - 82 * s), (cx + 145 * s, cy - 25 * s)], fill=(150, 190, 230))
    for wx in (-140, 140):
        d.ellipse([cx + (wx - 55) * s, cy + 15 * s, cx + (wx + 55) * s, cy + 125 * s], fill=(30, 30, 36))
        d.ellipse([cx + (wx - 25) * s, cy + 45 * s, cx + (wx + 25) * s, cy + 95 * s], fill=(170, 175, 185))
    d.line([(cx - 200 * s, cy + 5 * s), (cx + 200 * s, cy + 5 * s)], fill=(255, 140, 140), width=max(2, int(5 * s)))

# ---------------- end cards (GROWTH_PLAN "Ending", 8 Dec) ----------------
def end_card(img, t, t0, first="കൂടുതൽ അറിയാൻ", en_line="Subscribe for daily world money news"):
    if t < t0: return img
    ml(img, first, 450, t, t0, 92, WHITE)
    ml(img, "ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 575, t, t0 + .2, 86, GOLD)
    pill(img, W / 2, 720, "SUBSCRIBE  🔔".replace("  🔔", ""), t, t0 + .5, (230, 33, 23), WHITE, 62, 60)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 870, t, t0 + .8, 70, WHITE)
    en(img, en_line, 990, t, t0 + 1.0, 48, GREY, "s")
    if t > t0 + 1.2:
        d = ImageDraw.Draw(img); d.text((W / 2, 1110), "calcsouq.com", font=F("k", 64), fill=GOLD, anchor="mm")
    for k in range(3):
        if t > t0 + .3 + .2 * k: coin3d(img, 360 + k * 180, 1330 + 18 * math.sin(t * 2.5 + k), 64)
    return img

def ig_end(img, t, t0):
    """Instagram copy: share/comment prompt + follow line instead of the YouTube subscribe card."""
    ml(img, "ലോൺ ഉള്ളവർക്ക്", 450, t, t0, 92, WHITE)
    ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .2, 86, GOLD)
    en(img, "Send this to someone with a home loan", 700, t, t0 + .5, 48, WHITE)
    pill(img, W / 2, 830, "EMI up or tenure up? Comment", t, t0 + .8, GOLD, INK, 50, 50)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + 1.0, 70, WHITE)
    ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + 1.2, 62, GREY)
    if t > t0 + 1.2: house3d(img, W / 2, 1330, .7, 1.0)
    return img

# ---------------- Short 1: 9 banks +0.50% → home-loan EMI ----------------
S1_CUES = "0:boom,0.2:tick*8,2.4:hit,6.0:whoosh,6.6:pop,8.2:pop,12.0:swoosh,12.8:tick*8,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short1(t):
    img = scene_bg(t, "sky", 811)
    if t < 6.0:
        ml(img, "ഹോം ലോൺ EMI", 320, t, -1, 104, WHITE)
        ml(img, "എത്ര കൂടി?", 440, t, -1, 116, GOLD)
        v = count(0, 952, t, 0.0, 2.2)
        big(img, "+₹" + inr(v), 640, t, -1, 230, (255, 120, 110))
        en(img, "More EMI every month · ₹30 lakh, 20 years", 800, t, -1, 50, WHITE)
        if t > 3.0: pill(img, W / 2, 920, "Rate 8.35% → 8.85% (+0.50%)", t, 3.0, GOLD, INK, 50, 44)
        house3d(img, W / 2, 1250, 1.0 * back(seg(t, -.2, .5)), 0)
        if t > 2.4: img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        ml(img, "എന്ത് സംഭവിച്ചു?", 330, t, 6.0, 100, WHITE)
        en(img, "What happened", 450, t, 6.2, 54, GOLD)
        card(img, 680, "RBI repo rate, 4 Dec", 1, t, 6.6, GOLD, "6.00%", RED)
        card(img, 880, "Bank loan rates", 2, t, 8.2, RED, "+0.50%", RED)
        en(img, "PNB, ICICI, BoB, Union + 5 more banks", 1060, t, 8.2, 46, GREY, "s")
        chart(img, 140, 1150, 800, 300, ease(seg(t, 6.6, 10.0)), [.15, .15, .2, .2, .45, .45, .8, .8], (255, 120, 110))
    elif t < 17.0:
        ml(img, "20 വർഷത്തിൽ എത്ര?", 330, t, 12.0, 100, WHITE)
        en(img, "Extra paid over the full loan", 450, t, 12.2, 54, GOLD)
        money_panel(img, t, "EMI ₹25,751 → ₹26,703 · 240 months", 0, 228590, "≈ ₹2.3 lakh more", RED, lambda v: "+₹" + inr(v))
        en(img, "If the rate stays at 8.85% for 20 years", 1110, t, 14.0, 46, GREY, "s")
        for k in range(3): coin3d(img, 300 + k * 240, 1300 + 25 * math.sin(t * 2 + k), 66)
        if t > 14.0: img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        ml(img, "ഇനി എന്ത്?", 330, t, 17.0, 110, WHITE)
        en(img, "What it means for you", 460, t, 17.1, 56, GOLD)
        card(img, 680, "Bank may raise EMI or add months", 1, t, 17.4, GOLD)
        card(img, 880, "Check your new rate in the app", 2, t, 17.8, GOLD)
        en(img, "Education only · not financial advice", 1080, t, 18.2, 46, GREY, "s")
        house3d(img, W / 2, 1320, .8 * back(seg(t, 17.2, 17.9)), .6)
    else:
        img = end_card(img, t, END)
    src(img, "Sources: RBI (4 Dec), Business Standard, ETV Bharat · bank rates 4–5 Dec 2026", t)
    return img

# ---------------- Short 2: Tesla–SpaceX deal off, Tesla −10.4% ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:fail,6.0:whoosh,6.6:hit,8.2:pop,12.0:swoosh,12.8:tick*8,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short2(t):
    img = scene_bg(t, "berry", 822)
    if t < 6.0:
        ml(img, "ഏറ്റവും വലിയ ഡീൽ", 320, t, -1, 100, WHITE)
        ml(img, "എന്തിന് പൊളിഞ്ഞു?", 440, t, -1, 108, GOLD)
        v = count(0, 3.4, t, 0.0, 2.2)
        big(img, f"${v:.1f} trillion", 640, t, -1, 170, ORANGE)
        en(img, "Tesla + SpaceX merger called off · 7 Dec", 800, t, -1, 50, WHITE)
        if t > 3.0: pill(img, W / 2, 920, "Would have been the biggest merger ever", t, 3.0, GOLD, INK, 46, 40)
        ev_car(img, W / 2, 1260, 1.0 * back(seg(t, -.2, .5)))
        if t > 2.4: img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        ml(img, "ഒറ്റ ദിവസം കൊണ്ട്", 330, t, 6.0, 100, WHITE)
        en(img, "Wall Street, Monday 7 Dec", 450, t, 6.2, 54, GOLD)
        card(img, 680, "Tesla share price", 1, t, 6.6, RED, "−10.4%", RED)
        card(img, 880, "Nasdaq Composite", 2, t, 8.2, RED, "−1.5%", RED)
        en(img, "Tesla: $410.65 → $368.08 a share", 1060, t, 8.2, 46, GREY, "s")
        chart(img, 140, 1150, 800, 300, ease(seg(t, 6.6, 10.0)), [.7, .8, .85, .9, .88, .3, .25], RED)
    elif t < 17.0:
        ml(img, "₹1 ലക്ഷം Tesla-യിൽ?", 330, t, 12.0, 100, WHITE)
        en(img, "₹1 lakh in Tesla shares ($ terms)", 450, t, 12.2, 54, GOLD)
        money_panel(img, t, "Value Friday → Monday", 100000, 89634, "−₹10,366 in one day", RED)
        for k in range(3): coin3d(img, 300 + k * 240, 1250 + 25 * math.sin(t * 2 + k), 62, "$")
        if t > 14.0: img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        ml(img, "എന്തുകൊണ്ട്?", 330, t, 17.0, 110, WHITE)
        en(img, "Why the talks ended", 460, t, 17.1, 56, GOLD)
        card(img, 680, "No agreement on the price", 1, t, 17.4, GOLD)
        card(img, 880, "SpaceX $1.8T · Tesla $1.6T (Fri)", 2, t, 17.8, GOLD)
        en(img, "Education only · not investment advice", 1080, t, 18.2, 46, GREY, "s")
        ev_car(img, W / 2, 1320, .8 * back(seg(t, 17.2, 17.9)))
    else:
        img = end_card(img, t, END)
    src(img, "Sources: Motley Fool, Electrek, Al Jazeera, Saxo · 7–8 Dec 2026", t)
    return img

# ---------------- Short 3: teaser, mercury → gold (long video 7 Dec) ----------------
S3_CUES = "0:boom,0.3:sparkle,2.4:hit,6.0:whoosh,6.6:pop,8.2:ding,12.0:swoosh,12.8:tick*8,14.0:fail,17.0:whoosh,17.4:pop,17.8:pop,21.0:success"
def short3(t):
    img = scene_bg(t, "night", 833)
    if t < 6.0:
        ml(img, "മെർക്കുറി", 320, t, -1, 108, WHITE)
        ml(img, "സ്വർണമാക്കാമോ?", 440, t, -1, 116, GOLD)
        v = count(80, 79, t, 0.6, 2.2)
        big(img, f"80 → {v:.0f}", 640, t, -1, 220, GOLD)
        en(img, "Protons: mercury has 80, gold has 79", 800, t, -1, 50, WHITE)
        if t > 3.0: pill(img, W / 2, 920, "Just one proton apart", t, 3.0, GOLD, INK, 52, 44)
        atom(img, 300, 1250, .9 * back(seg(t, -.2, .5)), t, 80, SILVER)
        atom(img, 780, 1250, .9 * back(seg(t, .6, 1.3)), t, 79, GOLD)
        if t > 2.4: img = punch(img, t, 2.4, .06)
    elif t < 12.0:
        ml(img, "ഫ്യൂഷൻ കമ്പനിയുടെ അവകാശവാദം", 330, t, 6.0, 86, WHITE)
        en(img, "A fusion startup's claim", 450, t, 6.2, 54, GOLD)
        card(img, 680, "Marathon Fusion, Oct 2026", 1, t, 6.6, GOLD)
        card(img, 880, "Paper: gold per GW a year", 2, t, 8.2, GOLD, "~2 t", (200, 140, 0))
        en(img, "Preprint · not independently verified", 1060, t, 8.2, 46, GREY, "s")
        for k in range(4): droplet(img, 220 + k * 120, 1290 + 15 * math.sin(t * 2 + k), 40)
        gold_bar3d(img, 800, 1290, .9 * back(seg(t, 8.2, 8.9)))
    elif t < 17.0:
        ml(img, "പക്ഷേ ഒരു കുരുക്ക്", 330, t, 12.0, 100, WHITE)
        en(img, "The catch", 450, t, 12.2, 54, GOLD)
        money_panel(img, t, "New gold is radioactive at first", 0, 18, "Store it ~14–18 years", RED, lambda v: f"{v:.0f} years")
        for k in range(3): gold_bar3d(img, 300 + k * 240, 1250 + 20 * math.sin(t * 2 + k), .7)
        if t > 14.0: img = shake(img, t, 14.0, 8, .35)
    elif t < END:
        ml(img, "സ്വർണവില ഇടിയുമോ?", 330, t, 17.0, 104, WHITE)
        en(img, "Will gold prices crash?", 460, t, 17.1, 56, GOLD)
        card(img, 680, "All mercury, per year", 1, t, 17.4, GOLD, "~600 t", INK)
        card(img, 880, "Mines dig every year", 2, t, 17.8, GOLD, "~3,000 t", INK)
        en(img, "Not any time soon · full story in the video", 1080, t, 18.2, 46, GREY, "s")
        for k in range(3): gold_bar3d(img, W / 2 + (k - 1) * 300, 1330 + (k % 2) * 50, .75 * back(seg(t, 17.2 + .2 * k, 17.8 + .2 * k)))
    else:
        img = end_card(img, t, END, "മുഴുവൻ വീഡിയോ ചാനലിൽ", "Full Malayalam explainer on our channel")
    src(img, "Sources: arXiv 2507.13461 (Marathon Fusion), Max Planck IPP, Gadget Review", t)
    return img

def short1_ig(t):
    if t < END: return short1(t)
    return ig_end(scene_bg(t, "sky", 811), t, END)

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (short1_ig, S1_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame":
        fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
