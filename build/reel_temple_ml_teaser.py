"""Instagram teaser + story for the Malayalam video 'Temple: the ₹85,000 brain-blood-flow wearable' (1080x1920, 23 s), built from the video's stills."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reels_2026_11_24_emotion as E
from reels_2026_11_24_emotion import cam, grade, line, mark, W, H, FPS, seg, eio
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
E.SRC = os.path.join(HERE, "reel_assets/2026-12-08-temple")
_F = E.F
def F2(w, s):
    if w == "ml": return ImageFont.truetype(os.path.join(HERE, "fonts/Manjari-Bold.ttf"), int(s), layout_engine=ImageFont.Layout.RAQM)
    return _F(w, s)
E.F = F2
GOLD = (255, 214, 102); RED = (255, 110, 110); GREEN = (124, 242, 156)
SH = [("S01A", 0, 6), ("S07A", 5.4, 11.5), ("S09A", 10.9, 16.5), ("S14A", 15.9, 23.5)]
def frame(t):
    cur = max(i for i, s in enumerate(SH) if t >= s[1])
    def shot(i):
        k, a, b = SH[i]; return cam(k, seg(t, a, b), 1.0, 1.18, .55, .5, .5, .45)
    im = shot(cur)
    if cur > 0:
        p = seg(t, SH[cur][1], SH[cur][1] + 1.0)
        if p < 1: im = Image.blend(shot(cur - 1), im, eio(p))
    im = grade(im, .78, .7)
    line(im, "തലയിൽ ₹85,000-ന്റെ ഉപകരണം!", 300, t, -0.7, 64, GOLD, t1=5.2, font="ml")
    line(im, "Zomato founder's 'Temple'", 500, t, 0.6, 66, t1=5.2)
    line(im, "Claim: it tracks", 320, t, 5.9, 66, t1=10.7)
    line(im, "blood flow to your brain", 430, t, 6.9, 68, GOLD, t1=10.7)
    line(im, "Company study, 60 people:", 320, t, 11.4, 62, t1=15.7)
    line(im, "brain 0.91 vs scalp 0.49", 430, t, 12.4, 68, GREEN, t1=15.7)
    line(im, "Doctors still doubt it.", 320, t, 16.4, 68, RED)
    line(im, "Buy or wait?", 410, t, 16.9, 76)
    line(im, "Full video on YouTube · Malayalam", 1410, t, 17.6, 50, font="b")
    line(im, "youtube.com/@calcsouq · link in bio", 1490, t, 18.2, 44, (220, 220, 230), font="b")
    line(im, "ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ · @calcsouq ഫോളോ ചെയ്യൂ", 1580, t, 18.8, 42, GOLD, font="ml")
    mark(im); return im
def story():
    im = grade(cam("S01B", .4, 1.0, 1.18, .55, .5, .5, .45), .8, .78); T = 99
    line(im, "തലച്ചോറിലെ രക്തം അളക്കുമോ?", 300, T, 0, 78, GOLD, font="ml")
    line(im, "Inside Deepinder Goyal's ₹85,000 Temple", 450, T, 0, 58)
    line(im, "New Malayalam video on YouTube", 1380, T, 0, 52, font="b")
    line(im, "youtube.com/@calcsouq · link in bio", 1460, T, 0, 44, (220, 220, 230), font="b")
    mark(im); return im
if __name__ == "__main__":
    if sys.argv[1] == "--frame": frame(float(sys.argv[2])).convert("RGB").save(sys.argv[3]); sys.exit()
    if sys.argv[1] == "--story": story().convert("RGB").save(sys.argv[2], quality=92); sys.exit()
    out = sys.argv[1]; tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(23 * FPS)): p.stdin.write(frame(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out)
