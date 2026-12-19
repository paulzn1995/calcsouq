"""YouTube Shorts, 19 Dec 2026: top world money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_19.py <n> out_silent.mp4      (n = 1 rooftop solar, 2 Canada $250B, 3 TikTok fine; 4 = Instagram copy of 1)
Frame:   python3 build/yt_shorts_2026_12_19.py <n> --frame <t> out.png
Facts (checked 19 Dec 2026, two sources each) are in build/youtube/2026-12-19-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, en, big, panel, MF, GREY, inr, end_card, money_panel, DUR, END, CORAL, LGREEN)
from yt_shorts_2026_12_17 import head, medal, DOLLAR, RUPEE

UP = (20, 150, 85); SUN = (255, 200, 60)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _house():
    """House with a pitched roof covered in rooftop solar panels (shaded, no brand)."""
    S = 3; w, h = 620, 470; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sc = lambda P: [(x * S, y * S) for x, y in P]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle([90 * S, 250 * S, 530 * S, 460 * S], fill=255)
    im.paste(vgrad(w * S, h * S, (250, 244, 232), (214, 200, 178)), (0, 0), m); d = ImageDraw.Draw(im)
    d.rectangle([90 * S, 250 * S, 530 * S, 460 * S], outline=(170, 150, 120), width=3 * S)
    d.rounded_rectangle([260 * S, 340 * S, 350 * S, 460 * S], 8 * S, fill=(120, 76, 40))
    for x in (140, 400):
        d.rounded_rectangle([x * S, 300 * S, (x + 80) * S, 380 * S], 6 * S, fill=(120, 170, 220), outline=(250, 250, 250), width=5 * S)
        d.line(sc([(x + 40, 300), (x + 40, 380)]), fill=(250, 250, 250), width=4 * S)
    roof = [(40, 262), (580, 262), (470, 40), (150, 40)]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(sc(roof), fill=255); im.paste(vgrad(w * S, h * S, (176, 70, 50), (120, 40, 30)), (0, 0), m)
    d = ImageDraw.Draw(im)
    # 3 x 6 panels on the roof slope (perspective: rows narrower towards the ridge)
    rows = [(232, 192, 70, 550), (186, 146, 92, 528), (140, 100, 114, 506)]
    for yb, yt, xl, xr in rows:
        n = 6; tl = xl + (yb - yt) * .5; tr = xr - (yb - yt) * .5
        for k in range(n):
            x0 = xl + (xr - xl) * k / n + 4; x1 = xl + (xr - xl) * (k + 1) / n - 4; u0 = tl + (tr - tl) * k / n + 4; u1 = tl + (tr - tl) * (k + 1) / n - 4
            P = [(x0, yb), (x1, yb), (u1, yt), (u0, yt)]
            pm = Image.new("L", im.size, 0); ImageDraw.Draw(pm).polygon(sc(P), fill=255); im.paste(vgrad(w * S, h * S, (40, 80, 150), (14, 30, 70)), (0, 0), pm)
            d = ImageDraw.Draw(im); d.polygon(sc(P), outline=(190, 205, 225), width=2 * S)
            d.line(sc([((x0 + u0) / 2, (yb + yt) / 2), ((x1 + u1) / 2, (yb + yt) / 2)]), fill=(90, 130, 190), width=S)
            d.line(sc([(u0 + 6, yt + 4), (u0 + 26, yt + 4)]), fill=(200, 225, 255), width=2 * S)
    d.line(sc([(40, 262), (580, 262)]), fill=(90, 30, 20), width=5 * S)
    return im.resize((w, h), Image.LANCZOS)

def house(img, cx, cy, s, t=0.0, sun=0.0):
    if s < .04: return
    w, h = int(620 * s), int(470 * s); shadow(img, (cx - w * .42, cy + h * .44, cx + w * .42, cy + h * .52), 20, 20, 120, (0, 6))
    if sun > 0:
        sx, sy, r = cx + w * .56, cy - h * .28, 60 * s * back(sun)
        rays(img, int(sx), int(sy), t, SUN, 60, 14)
        d = ImageDraw.Draw(img); d.ellipse([sx - r * 1.35, sy - r * 1.35, sx + r * 1.35, sy + r * 1.35], fill=(255, 220, 110))
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=SUN, outline=(255, 245, 200), width=max(2, int(6 * s)))
    p = _house().resize((w, h), Image.LANCZOS); img.paste(p, (int(cx - w / 2), int(cy - h / 2)), p)

@functools.lru_cache(None)
def _container(col):
    S = 3; w, h = 300, 130; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S - 1, h * S - 1], 6 * S, fill=255)
    hi = tuple(min(255, c + 60) for c in col); lo = tuple(max(0, c - 70) for c in col)
    im.paste(vgrad(w * S, h * S, hi, lo), (0, 0), m); d = ImageDraw.Draw(im)
    for x in range(14, 290, 18): d.line([(x * S, 12 * S), (x * S, 118 * S)], fill=lo + (255,), width=3 * S)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], 6 * S, outline=lo, width=4 * S)
    d.rectangle([240 * S, 20 * S, 248 * S, 110 * S], fill=(230, 230, 236)); d.rectangle([262 * S, 20 * S, 270 * S, 110 * S], fill=(230, 230, 236))
    return im.resize((w, h), Image.LANCZOS)

def containers(img, cx, cy, s, p=1.0):
    """Pyramid of 6 shipping containers dropping in one by one (p 0..1)."""
    if s < .05: return
    cols = [(200, 60, 50), (40, 110, 170), (230, 160, 40), (60, 150, 100), (200, 60, 50), (40, 110, 170)]
    pos = [(-1, 0), (0, 0), (1, 0), (-.5, 1), (.5, 1), (0, 2)]
    w, h = int(300 * s), int(130 * s); shadow(img, (cx - 1.6 * w, cy + h * .6, cx + 1.6 * w, cy + h * .9), 20, 18, 120, (0, 6))
    for i, ((a, b), c) in enumerate(zip(pos, cols)):
        q = ease(seg(p, i / 7, (i + 1.6) / 7))
        if q <= 0: continue
        im = _container(c).resize((w, h), Image.LANCZOS); x = int(cx + a * (w + 8 * s) - w / 2); y = int(cy - b * (h + 6 * s) - h / 2 - (1 - q) * 300 * s)
        img.paste(im, (x, y), im)

def phone_feed(img, cx, cy, s, t, scroll=True, stop=0.0):
    """Generic phone with an endless feed of video tiles scrolling up; stop>0 draws a pause badge (autoplay off)."""
    if s < .05: return
    w, h = int(380 * s), int(740 * s); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x0, y0, x0 + w, y0 + h), int(56 * s), 26, 130, (0, 14)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], int(56 * s), fill=(24, 26, 32), outline=(150, 156, 170), width=max(2, int(5 * s)))
    sx0, sy0, sx1, sy1 = x0 + int(18 * s), y0 + int(60 * s), x0 + w - int(18 * s), y0 + h - int(40 * s)
    scr = Image.new("RGB", (sx1 - sx0, sy1 - sy0), (12, 12, 16)); sd = ImageDraw.Draw(scr)
    th = int(250 * s); off = int((t * 160 * s) % th) if scroll else 0
    pal = [(255, 120, 110), (90, 160, 255), (245, 195, 0), (90, 220, 130), (190, 120, 255)]
    for k in range(-1, 5):
        yy = k * th - off; c = pal[(k + int(t * 160 * s) // th) % 5] if scroll else pal[k % 5]
        sd.rounded_rectangle([int(10 * s), yy + int(8 * s), scr.width - int(10 * s), yy + th - int(8 * s)], int(22 * s), fill=mix(c, (12, 12, 16), .35))
        cxk, cyk = scr.width // 2, yy + th // 2; r = int(34 * s)
        sd.polygon([(cxk - r * .6, cyk - r), (cxk - r * .6, cyk + r), (cxk + r, cyk)], fill=(255, 255, 255))
        sd.rounded_rectangle([int(30 * s), yy + th - int(52 * s), int(220 * s), yy + th - int(36 * s)], int(8 * s), fill=(240, 240, 245))
    img.paste(scr, (sx0, sy0)); d = ImageDraw.Draw(img); d.rounded_rectangle([cx - 50 * s, y0 + 22 * s, cx + 50 * s, y0 + 38 * s], int(8 * s), fill=(60, 62, 70))
    if stop > 0:
        r = 80 * s * back(stop); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(230, 40, 40), outline=WHITE, width=max(3, int(8 * s)))
        if r > 20: d.rectangle([cx - r * .36, cy - r * .42, cx - r * .12, cy + r * .42], fill=WHITE); d.rectangle([cx + r * .12, cy - r * .42, cx + r * .36, cy + r * .42], fill=WHITE)

def vbars(img, t, t0, items, zero=1400, maxh=260, col=GOLD):
    """Real-value bars: items = [(label, value, text)], heights in proportion to value."""
    d = ImageDraw.Draw(img); n = len(items); step = 820 / n; vmax = max(v for _, v, _ in items)
    for i, (lab, v, txt) in enumerate(items):
        q = ease(seg(t, t0 + .35 * i, t0 + .35 * i + 1.0))
        if q <= .02: continue
        cx = int(130 + step * (i + .5)); hh = max(8, int(maxh * v / vmax * q)); c = col[i] if isinstance(col, list) else col
        b = Image.new("RGBA", (150, hh)); b.paste(vgrad(150, hh, tuple(min(255, k + 50) for k in c), tuple(max(0, k - 60) for k in c), True), (0, 0))
        img.paste(b, (cx - 75, zero - hh)); d = ImageDraw.Draw(img)
        d.text((cx, zero - hh - 40), txt, font=F("k", 50), fill=WHITE, anchor="mm"); d.text((cx, zero + 44), lab, font=F("b", 44), fill=WHITE, anchor="mm")
    if ease(seg(t, t0, t0 + .4)) > 0: d.line([(130, zero), (950, zero)], fill=(225, 228, 236), width=5)

# ---------------- Short 1: rooftop solar subsidy portal closed to new applicants ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short1(t, ig=False):
    img = scene_bg(t, "sky", 1911)
    if t < 6.0:
        ml(img, "₹78,000 സോളാർ സബ്സിഡി", 320, t, -1, 100, WHITE); ml(img, "ഇനി പുതിയ അപേക്ഷ ഇല്ലേ?", 445, t, -1, 108, GOLD)
        big(img, f"₹{inr(count(0, 78000, t, -1.0, 2.4))}", 650, t, -1, 260, GOLD)
        en(img, "Rooftop solar subsidy: new sign-ups closed", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "PM Surya Ghar portal · since 10 Dec", t, 3.0, WHITE, INK, 50, 44)
        house(img, W / 2 - 60, 1290, .95 * back(seg(t, -.8, 0)), t, seg(t, -.4, .4)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്താണ് സംഭവിച്ചത്?", "What happened")
        mcard(img, 660, "ഡിസംബർ 10 രാത്രി മുതൽ", "New registrations stopped", t, 6.6, RED, "STOP", RED); mcard(img, 890, "ലക്ഷ്യം: 1 കോടി വീടുകൾ", "Close to the 1-crore cap", t, 8.4, GOLD, "90.5 L", INK)
        vbars(img, t, 6.9, [("Applied", 90.53, "90.5 L"), ("Installed", 61.99, "62.0 L"), ("Target", 100, "1 Cr")], 1400, 300, [(245, 195, 0), (90, 220, 130), (82, 140, 255)])
    elif t < 17.0:
        head(img, t, 12.0, "ഇതുവരെ കൊടുത്ത സബ്സിഡി", "Subsidy paid out so far")
        money_panel(img, t, "Up to 13 Dec 2026", 0, 39435, "61.98 lakh rooftops installed", UP, lambda v: f"₹{inr(v)} cr")
        en(img, "Up to ₹78,000 per home for a 3 kW system", 1110, t, 14.0, 46, WHITE, "s")
        house(img, W / 2, 1330, .55 * back(seg(t, 12.2, 12.9)), t, 1.0); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "നേരത്തെ അപേക്ഷിച്ചോ?", "Already applied? Watch the clock")
        mcard(img, 660, "15 ദിവസത്തിൽ വെണ്ടറെ എടുക്കൂ", "Pick a vendor within 15 days", t, 17.4, GOLD, "15 d", INK); mcard(img, 890, "45 ദിവസത്തിൽ ഇൻസ്റ്റാൾ", "Install within 45 days, or archived", t, 17.8, RED, "45 d", RED)
        pill(img, W / 2, 1090, "Next archive rounds: 20 & 30 Dec", t, 17.8, GOLD, INK, 50, 44)
        house(img, W / 2, 1330, .62 * back(seg(t, 17.1, 17.8)), t, 1.0)
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: MNRE data via Energetica India, Angel One, Business Today · 14–17 Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "സോളാർ വെക്കാൻ നോക്കുന്നവർക്ക്", 450, t, t0, 86, WHITE); ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 90, GOLD)
    en(img, "Send this to someone planning rooftop solar", 700, t, t0 + .2, 48, WHITE); pill(img, W / 2, 830, "Applied already? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    house(img, W / 2, 1330, .5 * back(seg(t, t0 + .5, t0 + 1)), t, 1.0); return img

# ---------------- Short 2: Canada pledges $250 billion over 15 years ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
def short2(t):
    img = scene_bg(t, "night", 1922); spin = lambda k: .75 + .25 * math.cos(t * 1.6 + k)
    if t < 6.0:
        ml(img, "കാനഡ ഇന്ത്യയിൽ", 320, t, -1, 104, WHITE); ml(img, "എത്ര ലക്ഷം കോടി ഇറക്കും?", 445, t, -1, 108, GOLD)
        big(img, f"${count(0, 250, t, -1.0, 2.4):.0f}B", 650, t, -1, 300, LGREEN)
        en(img, "Canada pledges $250 billion investment in India", 840, t, -1, 50, WHITE); pill(img, W / 2, 955, "≈ ₹23 lakh crore", t, 3.0, GOLD, INK, 60, 50)
        containers(img, W / 2, 1330, .9, seg(t, -1, 1.6)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "പുതിയ വ്യാപാര കരാർ", "New Canada–India trade deal (CEPA)")
        mcard(img, 660, "15 വർഷം കൊണ്ട്", "Over 15 years · Goyal, 18 Dec", t, 6.6, GOLD, "$250B", UP); mcard(img, 890, "മുമ്പത്തെ EFTA കരാർ", "EFTA deal (2025): 15 years", t, 8.4, GREY, "$100B", INK)
        vbars(img, t, 6.9, [("Canada", 250, "$250B"), ("EFTA", 100, "$100B"), ("N. Zealand", 20, "$20B")], 1400, 300, [(90, 220, 130), (82, 140, 255), (200, 202, 212)])
    elif t < 17.0:
        head(img, t, 12.0, "ഒരു വർഷം എത്ര?", "What that is per year")
        money_panel(img, t, "$250B ÷ 15 years × ₹92.38", 0, 1.54, "Every year, for 15 years", UP, lambda v: f"₹{v:.2f} lakh cr")
        en(img, "Rupee rate: 18 Dec close", 1110, t, 14.0, 46, GREY, "s")
        for k in range(3): medal(img, 270 + k * 270, 1320 + 14 * math.sin(t * 2 + k), 100 * back(seg(t, 12.2 + .15 * k, 12.9 + .15 * k)), DOLLAR if k % 2 == 0 else RUPEE, spin(k))
        img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "കച്ചവടത്തിന് തീരുവ കുറയും", "Duties cut on 95%+ of trade", t, 17.4, GOLD, "95%", UP); mcard(img, 890, "പണം വന്നില്ലെങ്കിൽ?", "Target missed? India can act (3-yr grace)", t, 17.8, RED)
        pill(img, W / 2, 1090, "A pledge, not money in hand yet", t, 17.8, GOLD, INK, 50, 44)
        containers(img, W / 2, 1360, .7, seg(t, 17.0, 18.6))
    else: img = end_card(img, t, END)
    src(img, "Sources: Business Standard, The Tribune (18 Dec), PM of Canada (12 Dec), PTI · 2026", t); return img

# ---------------- Short 3: EU fines TikTok €1.91 billion for addictive design ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:tick*8,14.0:hit,17.0:whoosh,17.4:pop,17.8:fail,21.0:success"
def short3(t):
    img = scene_bg(t, "berry", 1933)
    if t < 6.0:
        ml(img, "നിർത്താതെ സ്ക്രോൾ ചെയ്യിച്ചതിന്", 320, t, -1, 92, WHITE); ml(img, "പിഴ എത്ര?", 445, t, -1, 118, GOLD)
        big(img, f"€{count(0, 1.91, t, -1.0, 2.4):.2f}B", 650, t, -1, 280, CORAL)
        en(img, "EU fines TikTok for 'addictive design'", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "≈ $2 billion ≈ ₹18,500 crore", t, 3.0, GOLD, INK, 52, 44)
        phone_feed(img, W / 2, 1265, .58 * back(seg(t, -.8, 0)), t); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ഇതുവരെയുള്ള ഏറ്റവും വലുത്", "Record fine under the EU's Digital Services Act")
        mcard(img, 660, "TikTok, 17 ഡിസംബർ", "Endless scroll, autoplay", t, 6.6, RED, "€1.91B", RED); mcard(img, 890, "മുമ്പത്തെ റെക്കോർഡ്", "AliExpress", t, 8.4, GREY, "€0.55B", INK)
        vbars(img, t, 6.9, [("TikTok", 1.91, "€1.91B"), ("AliExpress", .55, "€0.55B")], 1400, 300, [(255, 120, 110), (200, 202, 212)])
    elif t < 17.0:
        head(img, t, 12.0, "TikTok മാറ്റേണ്ടത്", "What TikTok must change")
        mcard(img, 660, "അനന്തമായ സ്ക്രോൾ നിർത്തണം", "Disable endless scrolling", t, 12.4, RED); mcard(img, 890, "ഓട്ടോപ്ലേ ഡിഫോൾട്ട് ഓഫ്", "Autoplay off by default", t, 14.0, GOLD)
        pill(img, W / 2, 1090, "Screen-time breaks · minors off at night", t, 14.0, WHITE, INK, 46, 38)
        phone_feed(img, W / 2, 1320, .40 * back(seg(t, 12.2, 12.9)), t, scroll=t < 14.0, stop=seg(t, 14.0, 14.6))
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "ആപ്പുകൾ സമയം പിടിക്കുന്നു", "Feeds are built to keep you scrolling", t, 17.4, GOLD); mcard(img, 890, "TikTok അപ്പീൽ നൽകും", "TikTok says it will appeal", t, 17.8, RED)
        pill(img, W / 2, 1090, "Check your screen time today", t, 17.8, GOLD, INK, 52, 44)
        phone_feed(img, W / 2, 1320, .40 * back(seg(t, 17.1, 17.8)), t)
    else: img = end_card(img, t, END)
    src(img, "Sources: Al Jazeera, The Next Web, Brussels Times, CTV News · 17 Dec 2026", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short1(t, True), S1_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
