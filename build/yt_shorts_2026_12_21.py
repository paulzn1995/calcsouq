"""YouTube Shorts, 21 Dec 2026: top money news of the day (Malayalam + English, text + music, no narration).
1080x1920, 25 s, reading pace (every line >=3 s, at most 2 new items at once, end card 4 s). Text between y 250 and 1540.
Render:  python3 build/yt_shorts_2026_12_21.py <n> out_silent.mp4      (n = 1 bank cyber heist, 2 Christmas fares to Kerala, 3 fourteen carmakers; 4 = Instagram copy of 2)
Frame:   python3 build/yt_shorts_2026_12_21.py <n> --frame <t> out.png
Facts (checked 21 Dec 2026, two sources each) are in build/youtube/2026-12-21-pack.md.
"""
import sys, os, subprocess, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fx import *
from yt_shorts_2026_12_16 import (ml, src, mcard, vgrad, en, big, MF, inr, end_card, money_panel, DUR, END, CORAL, LGREEN)
from yt_shorts_2026_12_17 import head, car, _wheel
from yt_shorts_2026_12_19 import vbars

UP = (20, 150, 85)

# ---------------- props (drawn at 3x, scaled once) ----------------
@functools.lru_cache(None)
def _coach():
    """Generic sleeper coach, side view (no operator name)."""
    S = 3; w, h = 860, 330; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle([10 * S, 10 * S, 850 * S, 290 * S], 44 * S, fill=255); md.rectangle([10 * S, 200 * S, 850 * S, 280 * S], fill=255)
    im.paste(vgrad(w * S, h * S, (236, 70, 60), (120, 18, 26)), (0, 0), m); d = ImageDraw.Draw(im)
    d.polygon([(10 * S, 214 * S), (400 * S, 190 * S), (850 * S, 236 * S), (850 * S, 262 * S), (400 * S, 222 * S), (10 * S, 240 * S)], fill=(255, 205, 60))
    d.rounded_rectangle([60 * S, 14 * S, 800 * S, 26 * S], 6 * S, fill=(255, 150, 140))
    for row, (y0, y1) in enumerate(((44, 98), (116, 172))):
        g = vgrad(100 * S, (y1 - y0) * S, (120, 170, 215), (24, 34, 56))
        for k in range(6):
            x0 = (40 + k * 112) * S; mm = Image.new("L", g.size, 0); ImageDraw.Draw(mm).rounded_rectangle([0, 0, g.width - 1, g.height - 1], 12 * S, fill=255); im.paste(g, (x0, y0 * S), mm)
            if (k + row) % 3 == 0: d.rounded_rectangle([x0 + 10 * S, (y0 + 8) * S, x0 + 90 * S, (y1 - 8) * S], 8 * S, fill=(255, 214, 120))
    mm = Image.new("L", (126 * S, 150 * S), 0); ImageDraw.Draw(mm).rounded_rectangle([0, 0, 126 * S - 1, 150 * S - 1], 26 * S, fill=255)
    im.paste(vgrad(126 * S, 150 * S, (170, 215, 245), (30, 44, 70)), (716 * S, 40 * S), mm)
    d.rounded_rectangle([716 * S, 204 * S, 760 * S, 284 * S], 8 * S, outline=(90, 12, 18), width=4 * S)
    d.ellipse([806 * S, 226 * S, 846 * S, 256 * S], fill=(255, 246, 200)); d.rounded_rectangle([10 * S, 276 * S, 850 * S, 296 * S], 8 * S, fill=(40, 42, 52))
    for x in (190, 660): d.ellipse([(x - 74) * S, 212 * S, (x + 74) * S, 360 * S], fill=(30, 10, 14))
    return im.resize((w, h), Image.LANCZOS)

def coach(img, cx, cy, s, roll=0.0, bob=0.0):
    if s < .05: return
    w, h = int(860 * s), int(330 * s); x, y = int(cx - w / 2), int(cy - h / 2)
    shadow(img, (x + 20, y + h * 1.0, x + w - 20, y + h * 1.12), 24, 18, 170, (0, 6))
    b = _coach().resize((w, h), Image.LANCZOS); img.paste(b, (x, int(y + bob)), b)
    r = int(128 * s); wh = _wheel().rotate(roll, Image.BICUBIC).resize((r, r), Image.LANCZOS)
    for k in (190, 660): img.paste(wh, (int(x + k * s - r / 2), int(y + 286 * s - r / 2)), wh)

def road(img, t, y=1440):
    d = ImageDraw.Draw(img); d.rectangle([0, y, W, y + 26], fill=(58, 60, 74))
    for k in range(-1, 8): x = k * 180 - (t * 420) % 180; d.rectangle([x, y + 10, x + 90, y + 16], fill=(232, 220, 170))

@functools.lru_cache(None)
def _vault():
    """Steel vault door: bevelled rings, bolts."""
    S = 3; n = 560 * S; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def disc(f, a, b):
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([n * (1 - f) / 2] * 2 + [n * (1 + f) / 2] * 2, fill=255); im.paste(vgrad(n, n, a, b), (0, 0), m)
    disc(1, (150, 160, 180), (40, 46, 60)); disc(.93, (52, 58, 74), (150, 158, 176)); disc(.87, (212, 218, 230), (92, 100, 120)); disc(.6, (90, 98, 116), (206, 212, 224)); disc(.56, (196, 204, 218), (104, 112, 132))
    for k in range(12):
        a = k * math.pi / 6; x, y, r = n / 2 + n * .365 * math.cos(a), n / 2 + n * .365 * math.sin(a), n * .026
        d.ellipse([x - r + 6, y - r + 8, x + r + 6, y + r + 8], fill=(60, 66, 82)); d.ellipse([x - r, y - r, x + r, y + r], fill=(236, 240, 248), outline=(120, 128, 146), width=2 * S)
    return im.resize((560, 560), Image.LANCZOS)

@functools.lru_cache(None)
def _handle():
    S = 3; n = 300 * S; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    for k in range(5):
        a = k * 2 * math.pi / 5; x, y = c + c * .82 * math.cos(a), c + c * .82 * math.sin(a)
        d.line([c + 6, c + 8, x + 6, y + 8], fill=(120, 80, 6), width=20 * S); d.line([c, c, x, y], fill=(245, 200, 50), width=18 * S); d.ellipse([x - 20 * S, y - 20 * S, x + 20 * S, y + 20 * S], fill=(255, 226, 120), outline=(170, 118, 10), width=3 * S)
    d.ellipse([c - 42 * S] * 2 + [c + 42 * S] * 2, fill=(250, 208, 70), outline=(170, 118, 10), width=5 * S); d.ellipse([c - 18 * S] * 2 + [c + 18 * S] * 2, fill=(255, 238, 170))
    return im.resize((300, 300), Image.LANCZOS)

def vault(img, cx, cy, s, rot=0.0, badge=0.0, sym="!", bcol=RED):
    if s < .05: return
    n = int(560 * s); shadow(img, (cx - n * .42, cy + n * .44, cx + n * .42, cy + n * .52), 20, 20, 150, (0, 8))
    v = _vault().resize((n, n), Image.LANCZOS); img.paste(v, (int(cx - n / 2), int(cy - n / 2)), v)
    k = int(300 * s); h = _handle().rotate(rot, Image.BICUBIC).resize((k, k), Image.LANCZOS); img.paste(h, (int(cx - k / 2), int(cy - k / 2)), h)
    if badge > 0:
        r = 84 * s * back(badge); bx, by = cx + 220 * s, cy - 200 * s; d = ImageDraw.Draw(img)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=bcol, outline=WHITE, width=max(3, int(r * .1)))
        if r > 12: d.text((bx, by + 2), sym, font=F("k", r * 1.2), fill=WHITE, anchor="mm")

def bills(img, t, t0, cx, cy, n=7):
    """Money notes sliding out of the vault."""
    for k in range(n):
        q = seg(t, t0 + .22 * k, t0 + .22 * k + 1.5)
        if 0 < q < 1:
            side = -1 if k % 2 else 1
            note(img, cx + side * (120 + 420 * ease(q)), cy - 60 + 180 * q * q - 90 * math.sin(math.pi * q), 150, side * 25 * q)

# ---------------- Short 1: Rs 92.54 crore bank cyber heist ----------------
S1_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,12.0:swoosh,12.8:coin*6,14.0:success,17.0:whoosh,17.4:ding,18.6:pop,21.0:success"
def short1(t):
    img = scene_bg(t, "night", 2111)
    if t < 6.0:
        ml(img, "ബാങ്കിന്റെ സിസ്റ്റം തന്നെ ഹാക്ക്!", 320, t, -1, 96, WHITE); ml(img, "നിങ്ങളുടെ പണം പോകുമോ?", 445, t, -1, 108, GOLD)
        big(img, f"₹{count(0, 92.54, t, -1.0, 2.4):.2f} Cr", 650, t, -1, 230, CORAL)
        en(img, "Moved out of a bank in 4 days, police say", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Could you lose your money?", t, 3.0, GOLD, INK, 56, 46)
        bills(img, t, .4, W / 2, 1290); vault(img, W / 2, 1270, .8 * back(seg(t, -.8, 0)), -t * 70, seg(t, 2.4, 2.9)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "എന്താണ് സംഭവിച്ചത്?", "Bank of Maharashtra · 14–17 Dec 2026")
        mcard(img, 660, "ഇടപാടുകൾ", "Transfers made", t, 6.6, RED, "1,113", RED)
        mcard(img, 890, "പണം പോയ ബാങ്കുകൾ", "Sent to accounts at", t, 8.4, GOLD, "57 banks", INK)
        vault(img, W / 2, 1270, .72 * back(seg(t, 6.1, 6.8)), -t * 70, 1.0); bills(img, t, 8.4, W / 2, 1290, 9)
    elif t < 17.0:
        head(img, t, 12.0, "പണം തിരികെ കിട്ടിയോ?", "Did the account holders get it back?")
        money_panel(img, t, "Credited back to 2 big accounts", 0, 90.06, "Road scheme + cricket board", UP, lambda v: f"₹{v:.2f} Cr")
        en(img, "Police probe on · 6 people held", 1110, t, 14.0, 50, WHITE, "s")
        vault(img, W / 2, 1325, .52 * back(seg(t, 12.2, 12.9)), t * 50, seg(t, 14.0, 14.5), "✓", UP)
    elif t < END:
        head(img, t, 17.0, "നിങ്ങൾക്ക് എന്ത്?", "What it means for you")
        mcard(img, 660, "തെറ്റ് ബാങ്കിന്റേതെങ്കിൽ നഷ്ടം", "Bank at fault? Your loss (RBI)", t, 17.3, LGREEN, "₹0", UP)
        mcard(img, 890, "പണം പോയാൽ ഉടൻ വിളിക്കൂ", "Fraud? Call at once + tell bank", t, 17.8, RED, "1930", RED)
        vault(img, W / 2, 1270, .72 * back(seg(t, 17.1, 17.8)), t * 20, seg(t, 17.6, 18.1), "✓", UP)
    else: img = end_card(img, t, END)
    src(img, "Sources: Business Today, Outlook Money, Daily Jagran, News Arena (21 Dec 2026) · RBI", t); return img

# ---------------- Short 2: Christmas bus fares to Kerala ----------------
S2_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:hit,12.0:swoosh,12.8:coin*6,14.0:fail,17.0:whoosh,17.4:ding,17.8:ding,21.0:success"
def short2(t, ig=False):
    img = scene_bg(t, "sky", 2122)
    if t < 6.0:
        ml(img, "ക്രിസ്മസിന് നാട്ടിലെത്താൻ", 320, t, -1, 100, WHITE); ml(img, "ഒരു ബസ് ടിക്കറ്റിന് എത്ര?", 445, t, -1, 106, GOLD)
        big(img, f"₹{inr(count(1500, 4100, t, -1.0, 2.4))}", 650, t, -1, 240, WHITE)
        en(img, "Bengaluru → Kochi AC sleeper, up to", 840, t, -1, 52, WHITE); pill(img, W / 2, 955, "Usual: ₹1,300 – ₹1,500", t, 3.0, GOLD, INK, 56, 46)
        road(img, t); coach(img, W / 2 - 700 * (1 - ease(seg(t, -1, .2))), 1295, .98, -t * 420, 3 * math.sin(t * 14)); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ബസ് മാത്രമല്ല, വിമാനവും", "Bengaluru → Kochi fares")
        mcard(img, 660, "ബസ്: ഇരട്ടിയിലധികം", "Private AC sleeper, up to", t, 6.6, RED, "₹4,100", RED)
        mcard(img, 890, "വിമാനം: ഡിസംബർ 24", "Flight on 24 Dec, about", t, 8.4, GOLD, "₹13,600", RED)
        vbars(img, t, 8.8, [("Bus", 4100, "₹4,100"), ("Air 29 Dec", 7500, "₹7,500"), ("Air 24 Dec", 13600, "₹13,600")], 1400, 270, [(90, 220, 130), (82, 140, 255), (245, 195, 0)])
    elif t < 17.0:
        head(img, t, 12.0, "4 പേർ ബസിൽ വന്നു പോയാൽ?", "Family of 4, both ways by bus")
        money_panel(img, t, "4 people × 2 trips × ₹4,100", 12000, 32800, "Usual: ₹12,000 at ₹1,500", RED)
        en(img, "Top fare both ways · ₹20,800 extra", 1110, t, 14.0, 50, WHITE, "s")
        road(img, t); coach(img, W / 2, 1320, .74 * back(seg(t, 12.2, 12.9)), -t * 420, 3 * math.sin(t * 14)); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "ചെലവ് കുറയ്ക്കാൻ", "Two ways to pay less")
        mcard(img, 660, "സ്പെഷൽ ട്രെയിൻ നോക്കൂ", "Special trains + extra KSRTC buses", t, 17.3, LGREEN)
        mcard(img, 890, "തിരക്ക് കഴിഞ്ഞ് പറക്കൂ", "Fly 29 Dec, not 24 Dec: about", t, 17.8, GOLD, "−45%", UP)
        road(img, t); coach(img, W / 2 + 900 * eio(seg(t, 19.9, 21)), 1300, .9 * back(seg(t, 17.1, 17.7)), -t * 420, 3 * math.sin(t * 14))
    else: img = ig_end(img, t, END) if ig else end_card(img, t, END)
    src(img, "Sources: Onmanorama (17, 20 Dec) · The Hindu (20 Dec) · Deccan Herald · Dec 2026", t); return img

def ig_end(img, t, t0):
    ml(img, "നാട്ടിലേക്ക് വരുന്ന കൂട്ടുകാരന്", 450, t, t0, 88, WHITE); ml(img, "ഇത് അയച്ചു കൊടുക്കൂ", 575, t, t0 + .1, 92, GOLD)
    en(img, "Send this to a friend going home", 700, t, t0 + .2, 50, WHITE); pill(img, W / 2, 830, "Your ticket: how much? Comment", t, t0 + .4, GOLD, INK, 50, 44)
    ml(img, "Instagram @calcsouq ഫോളോ ചെയ്യൂ", 980, t, t0 + .6, 70, WHITE); ml(img, "YouTube-ൽ സബ്സ്ക്രൈബ് ചെയ്യൂ", 1090, t, t0 + .7, 64, WHITE)
    road(img, t); coach(img, W / 2, 1310, .8 * back(seg(t, t0 + .2, t0 + .8)), -t * 420, 3 * math.sin(t * 14)); return img

# ---------------- Short 3: fourteen carmakers raise prices from January ----------------
S3_CUES = "0:boom,0.2:tick*10,2.4:hit,3.0:pop,6.0:whoosh,6.6:pop,8.4:pop,12.0:swoosh,12.8:coin*6,14.0:hit,17.0:whoosh,17.4:pop,17.8:ding,21.0:success"
def short3(t):
    img = scene_bg(t, "mint", 2133)
    if t < 6.0:
        ml(img, "കാർ ഇപ്പോൾ വാങ്ങണോ?", 320, t, -1, 108, WHITE); ml(img, "ജനുവരിയിൽ എത്ര കൂടും?", 445, t, -1, 108, GOLD)
        big(img, f"+₹{inr(count(0, 50000, t, -1.0, 2.4))}", 650, t, -1, 240, WHITE)
        en(img, "If a ₹10 lakh car goes up 5%", 840, t, -1, 54, WHITE); pill(img, W / 2, 955, "14 carmakers raise prices", t, 3.0, GOLD, INK, 58, 46)
        car(img, W / 2 + 10 * math.sin(t * 1.5), 1280, 1.05, -t * 60); img = shake(img, t, 2.4, 12, .4)
    elif t < 12.0:
        head(img, t, 6.0, "ആര് എത്ര കൂട്ടുന്നു?", "Maximum hikes, from January 2027")
        mcard(img, 660, "മാരുതി, ഹ്യുണ്ടായ്", "Maruti, Hyundai: up to", t, 6.6, RED, "₹30,000", RED)
        mcard(img, 890, "മഹീന്ദ്ര, റെനോ", "Mahindra, Renault: up to", t, 8.4, GOLD, "3.5%", RED)
        vbars(img, t, 8.8, [("Kia", 2, "2%"), ("Citroën", 3, "3%"), ("Mahindra", 3.5, "3.5%"), ("MG", 5, "5%")], 1400, 270, [(90, 220, 130), (82, 140, 255), (245, 195, 0), (240, 90, 80)])
    elif t < 17.0:
        head(img, t, 12.0, "₹10 ലക്ഷത്തിന്റെ കാറിന്?", "Extra on a ₹10 lakh car")
        money_panel(img, t, "2% hike → 5% hike", 20000, 50000, "₹20,000 to ₹50,000 extra", RED, lambda v: "+₹" + inr(v))
        en(img, "Example only · these are maximum hikes", 1110, t, 14.0, 48, WHITE, "s")
        car(img, W / 2, 1320, .85 * back(seg(t, 12.2, 12.9)), -t * 60); img = shake(img, t, 14.0, 10, .35)
    elif t < END:
        head(img, t, 17.0, "ബുക്ക് ചെയ്യും മുമ്പ്", "Before you book")
        mcard(img, 660, "ഏത് ദിവസത്തെ വില?", "Ask: booking-day or delivery-day price?", t, 17.3, GOLD)
        mcard(img, 890, "എല്ലാ മോഡലിനും ഒരുപോലെ അല്ല", "Not every model goes up the same", t, 17.8, LGREEN)
        car(img, W / 2 + 1000 * eio(seg(t, 19.9, 21)), 1280, .95 * back(seg(t, 17.1, 17.8)), -t * 90)
    else: img = end_card(img, t, END)
    src(img, "Sources: News24 (21 Dec) · Business Today (16 Dec) · Trak.in / The Telegraph (18 Dec 2026)", t); return img

SHORTS = {1: (short1, S1_CUES), 2: (short2, S2_CUES), 3: (short3, S3_CUES), 4: (lambda t: short2(t, True), S2_CUES)}

if __name__ == "__main__":
    fn, _ = SHORTS[int(sys.argv[1])]
    if sys.argv[2] == "--frame": fn(float(sys.argv[3])).convert("RGB").save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
