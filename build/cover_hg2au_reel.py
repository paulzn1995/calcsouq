"""Click-bait cover for the 12 Dec 2026 mercury-to-gold reel, in the same style as the Temple cover (host character)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_temple_simple as R
from PIL import Image
W, H = R.W, R.H
def droplet(d, x, y, r):
    d.ell(x + 8, y + r * .85, r * 1.05, r * .25, fill=(0, 0, 0, 40))
    d.ell(x, y, r, r * .9, fill=(150, 160, 175)); d.ell(x - r * .12, y - r * .1, r * .85, r * .72, fill=(200, 208, 220))
    d.ell(x - r * .35, y - r * .35, r * .28, r * .18, fill=(255, 255, 255))
def gold_bar(d, x, y, s):
    for rr, a in ((s * 2.2, 40), (s * 1.6, 70)): d.ell(x, y, rr, rr * .7, fill=R.A(R.GOLD2, a))
    d.poly([(x - s * 1.1, y + s * .45), (x + s * 1.1, y + s * .45), (x + s * .8, y - s * .35), (x - s * .8, y - s * .35)], fill=(196, 140, 24))
    d.poly([(x - s * .8, y - s * .35), (x + s * .8, y - s * .35), (x + s * .62, y - s * .6), (x - s * .62, y - s * .6)], fill=R.GOLD2)
    d.poly([(x - s * .7, y - s * .2), (x - s * .4, y - s * .2), (x - s * .55, y + s * .3), (x - s * .85, y + s * .3)], fill=(232, 182, 60))
def star(d, x, y, r, col):
    d.poly([(x, y - r * 2), (x + r * .5, y - r * .5), (x + r * 2, y), (x + r * .5, y + r * .5), (x, y + r * 2), (x - r * .5, y + r * .5), (x - r * 2, y), (x - r * .5, y - r * .5)], fill=col)
def main(path):
    im = R.background(); lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = R.D2(lay)
    d.rect(60, 300, 1020, 570, fill=(226, 46, 46), r=50)
    d.text(540, 385, "മെർക്കുറി", 96, (255, 255, 255))
    d.text(540, 495, "സ്വർണമാകും?!", 100, R.GOLD2)
    d.text(540, 640, "ഫ്യൂഷൻ റിയാക്ടറിലെ ആധുനിക ആൽക്കെമി", 46, R.INK)
    # mercury -> gold, centre band
    droplet(d, 230, 830, 95)
    gold_bar(d, 850, 840, 125)
    d.line([(360, 830), (600, 830)], R.RED, 18); d.poly([(660, 830), (590, 785), (590, 875)], fill=R.RED)
    d.text(230, 965, "Hg 80", 44, R.SOFT, ml=False); d.text(850, 965, "Au 79", 44, (176, 120, 10), ml=False)
    for (x, y, r) in ((720, 690, 16), (980, 720, 20), (960, 960, 12), (120, 700, 14)): star(d, x, y, r, R.GOLD)
    d.rect(250, 1020, 830, 1100, fill=R.INK, r=40); d.text(540, 1061, "ലളിതമായി മനസ്സിലാക്കാം", 44, (255, 255, 255))
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay)
    hs = R.host_sprite(2.1, "point_up", "point_up", 1.0, 0, 0, 1.0, 0, mouthO=.95, pebble=False)
    big = hs.resize((int(R.CW * 1.05), int(R.CH * 1.05)), Image.LANCZOS); im.paste(big, (int(W / 2 - R.CW * 1.05 / 2) - 60, 1090), big)
    q = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); qd = R.D2(q); qd.text(920, 1300, "?", 150, R.RED, ml=False); qd.text(140, 1330, "!", 140, R.RED, ml=False)
    q = q.resize((W, H), Image.LANCZOS); im.paste(q, (0, 0), q)
    im.save(path, quality=92); print(path)
if __name__ == "__main__": main(sys.argv[1])
