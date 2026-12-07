"""Instagram reels + stories for the Malayalam video 'Can fusion turn mercury into gold?' (1080x1920).
Uses the video's code-drawn physics animation (clean mode: no subtitles/cards) cropped to a square, and its stills.
Usage: python3 reels_hg2au.py r1|r2|r3 out.mp4 | --frame r1 6 out.png | --story s1|s2 out.jpg
"""
import sys, os, subprocess
os.environ["HG_CLEAN"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reels_2026_11_24_emotion as E
from reels_2026_11_24_emotion import cam, grade, line, mark, W, H, FPS, seg, eio
import yt_long_hg2au_ml as V
from PIL import Image, ImageFont, ImageFilter, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
E.SRC = os.path.join(HERE, "reel_assets/2026-12-07-hg2au")
_F = E.F
def F2(w, s):
    if w == "ml": return ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), int(s), layout_engine=ImageFont.Layout.RAQM)
    return _F(w, s)
E.F = F2
GOLD = (255, 214, 102); RED = (255, 110, 110); GREEN = (124, 242, 156); BLUE = (140, 215, 255); SOFTW = (220, 220, 230)

def anim(scene, tt, mode="crop", cx=None):
    fr = V.frame(scene, tt)
    if mode == "fit": sq = fr.resize((W, int(W * 1080 / 1920)), Image.LANCZOS)
    else:
        cx = cx or 1056; x0 = int(min(max(cx - 540, 0), 1920 - 1080)); sq = fr.crop((x0, 0, x0 + 1080, 1080))
    bg = fr.resize((480, 270)).crop((105, 0, 375, 270)).resize((270, 480)).filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    bg = Image.blend(bg, Image.new("RGB", (W, H), (4, 8, 14)), .55)
    y = (H - sq.height) // 2 + 40
    m = Image.new("L", sq.size, 255); md = ImageDraw.Draw(m)
    for i in range(60):  # soft top/bottom edges
        a = int(255 * i / 60); md.line((0, i, sq.width, i), fill=a); md.line((0, sq.height - 1 - i, sq.width, sq.height - 1 - i), fill=a)
    bg.paste(sq, (0, y), m); return bg

# shot: ("still", key, t0, t1) or ("anim", scene, t0, t1, src0, src1, mode, cx) or ("end", t0, t1)
REELS = {
 "r1": dict(dur=24, shots=[("still", "S01A", 0, 5.2), ("anim", "S08", 5.0, 10.6, 6.6, 12.2, "crop", 1056), ("anim", "S08", 10.4, 15.6, 42.2, 47.4, "crop", 1056),
                           ("still", "R_vault", 15.4, 20.4), ("end", 20.2, 24)],
   lines=[("സ്വർണം സ്വന്തമായി ഉണ്ടാക്കി ഒരു കമ്പനി!", 300, 0.0, 5.0, 70, GOLD, "ml"), ("A US startup says it turned mercury into gold", 520, 0.9, 5.0, 56, None, "k"),
          ("One fast neutron hits mercury-198", 250, 5.4, 10.4, 58, None, "k"), ("inside a fusion reactor", 1690, 5.9, 10.4, 46, BLUE, "b"),
          ("80 → 79 protons", 230, 10.8, 15.3, 72, GOLD, "k"), ("= stable GOLD", 330, 11.3, 15.3, 72, GOLD, "k"),
          ("സ്വർണവില ഇനി ഇടിയുമോ?", 300, 15.6, 20.2, 76, GOLD, "ml"), ("Experts: No.", 1360, 16.4, 20.2, 64, GREEN, "k"),
          ("All of Earth's mercury would make only ~1/5 of what mines dig each year", 1470, 16.9, 20.2, 46, None, "k"),
          ("Full story in Malayalam", 700, 20.4, 24, 70, GOLD, "k"), ("YouTube · link in bio", 800, 20.9, 24, 60, None, "k"),
          ("Send this to the friend who loves gold", 1020, 21.4, 24, 48, SOFTW, "b")]),
 "r2": dict(dur=22, shots=[("anim", "S03X", 0, 4.6, 0.4, 5.0, "crop", 1056), ("anim", "S03X", 4.4, 13.2, 10.8, 25.6, "crop", 1056),
                           ("anim", "S03X", 13.0, 17.6, 39.0, 43.6, "crop", 1056), ("end", 17.4, 22)],
   lines=[("നിങ്ങളുടെ സ്വർണം ഭൂമിയേക്കാൾ പഴയതാണ്!", 270, 0.0, 4.4, 66, GOLD, "ml"), ("Your gold is older than Earth", 1600, 0.6, 4.4, 58, None, "k"),
          ("Two dead stars collide", 260, 4.8, 8.8, 64, BLUE, "k"), ("A storm of neutrons", 260, 9.0, 13.0, 64, GOLD, "k"),
          ("forges gold", 360, 9.5, 13.0, 64, GOLD, "k"),
          ("Most of the universe's gold", 250, 13.3, 17.3, 58, None, "k"), ("likely comes from crashes like this", 330, 13.8, 17.3, 52, None, "k"),
          ("2017: scientists saw one happen", 620, 17.6, 22, 58, BLUE, "k"), ("Now a startup wants to make gold on Earth", 760, 18.1, 22, 52, GOLD, "k"),
          ("Full Malayalam video · YouTube · link in bio", 960, 18.6, 22, 44, None, "b"), ("Tag a friend who loves gold", 1060, 19.0, 22, 44, SOFTW, "b")]),
 "r3": dict(dur=23, shots=[("anim", "S03", 0, 5.2, 6.2, 11.4, "crop", 1000), ("anim", "S03", 5.0, 10.2, 12.8, 18.0, "crop", 1000),
                           ("anim", "S03", 10.0, 15.2, 26.4, 31.6, "crop", 1000), ("anim", "S03", 15.0, 19.6, 32.0, 36.6, "crop", 1000), ("end", 19.4, 23)],
   lines=[("സ്വർണവും മെർക്കുറിയും തമ്മിൽ", 330, 0.0, 9.8, 64, GOLD, "ml"), ("വെറും ഒരു പ്രോട്ടോൺ ദൂരം!", 430, 0.4, 9.8, 64, GOLD, "ml"),
          ("79 protons = gold. Always.", 1480, 0.9, 5.0, 56, None, "k"), ("80 protons = mercury", 1480, 5.4, 9.8, 56, None, "k"),
          ("Remove just 1 proton…", 360, 10.3, 19.2, 66, None, "k"), ("…and mercury becomes gold", 1480, 15.3, 19.2, 60, GOLD, "k"),
          ("Fire and acid can't do it.", 1480, 10.8, 14.9, 52, RED, "k"),
          ("A fusion startup says", 650, 19.6, 23, 62, None, "k"), ("it just did it", 750, 20.0, 23, 62, GOLD, "k"),
          ("Full Malayalam video · YouTube · link in bio", 960, 20.5, 23, 44, None, "b")]),
}

def still(k, p): return grade(cam(k, p, 1.0, 1.16, .5, .5, .55, .46), .78, .7)
def endbg(t):
    b = V.backdrop(t).resize((480, 270)).crop((105, 0, 375, 270)).resize((W, H), Image.BILINEAR)
    b = Image.blend(b, Image.new("RGB", (W, H), (6, 10, 16)), .2).convert("RGBA")
    nu = V.nucleus(79, 118, 12, V.GOLD); y = 1380 + 12 * __import__("math").sin(t * 1.5)
    V.put(b, V.glow(V.GOLD, 420), W / 2, y, .55); V.put(b, nu, W / 2, y, 1.0)
    return b.convert("RGB")
def shot_img(sh, t):
    if sh[0] == "still": return still(sh[1], seg(t, sh[2], sh[3]))
    if sh[0] == "end": return endbg(t)
    _, sc, a, b, s0, s1, mode, cx = sh; tt = s0 + (s1 - s0) * seg(t, a, b)
    return anim(sc, tt, mode, cx)
def frame(name, t):
    R = REELS[name]; shots = R["shots"]
    cur = max(i for i, s in enumerate(shots) if t >= s[-2 if s[0] == "end" else 2])
    im = shot_img(shots[cur], t)
    if cur > 0:
        st = shots[cur][1] if shots[cur][0] == "end" else shots[cur][2]
        p = seg(t, st, st + .5)
        if p < 1: im = Image.blend(shot_img(shots[cur - 1], t), im, eio(p))
    im = im.convert("RGB")
    for txt, y, t0, t1, size, col, font in R["lines"]:
        line(im, txt, y, t, t0, size, col or (255, 255, 255), t1=t1, font=font)
    mark(im); return im

def story(k):
    T = 99
    if k == "s1":
        im = grade(cam("R_vault", .4, 1.0, 1.18, .5, .5, .5, .45), .82, .8)
        line(im, "സ്വർണം സ്വന്തമായി", 300, T, 0, 84, GOLD, font="ml"); line(im, "ഉണ്ടാക്കി ഒരു കമ്പനി!", 410, T, 0, 84, GOLD, font="ml")
        line(im, "Will gold get cheap now?", 560, T, 0, 62)
        line(im, "New Malayalam video on YouTube", 1380, T, 0, 52, font="b"); line(im, "youtube.com/@calcsouq · link in bio", 1460, T, 0, 44, SOFTW, font="b")
    else:
        im = anim("S03X", 23.5, "crop", 1056)
        line(im, "QUIZ: Where did your gold come from?", 230, T, 0, 58, GOLD)
        line(im, "A) Volcanoes   B) Dead stars crashing", 1560, T, 0, 50)
        line(im, "Answer in our new Malayalam video", 1660, T, 0, 46, BLUE, font="b"); line(im, "YouTube · link in bio", 1740, T, 0, 44, SOFTW, font="b")
    mark(im); return im.convert("RGB")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--frame": frame(a[1], float(a[2])).save(a[3]); sys.exit()
    if a[0] == "--story": story(a[1]).save(a[2], quality=92); sys.exit()
    name, out = a[0], a[1]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(REELS[name]["dur"] * FPS)): p.stdin.write(frame(name, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
