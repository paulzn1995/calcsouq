"""Real published/updated dates. build/page_dates.json holds {path: [content hash, published, modified]}.
A page's date moves only when the text or tool inside <main> changes, not on every rebuild."""
import datetime, hashlib, json, os, re
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_dates.json")
DATA = json.load(open(FILE)) if os.path.exists(FILE) else {}
TODAY = datetime.date.today().isoformat()

def url(p):
    return "/" + re.sub(r"index\.html$", "", p)

def digest(s):
    m = re.search(r"<main.*?</main>", s, re.S)
    t = m.group(0) if m else s
    t = re.sub(r'<(div|p) class="meta">.*?</\1>|<aside class="stall".*?</aside>|<section class="related">.*?</section>|<p class="hint">(Last u|U)pdated.*?</p>', "", t, flags=re.S)
    j = re.findall(r"<script>\n\{.*?</script>", s, re.S)  # the calculator's own code
    return hashlib.md5((t + "".join(j)).encode()).hexdigest()[:12]

def stamp(p, s):
    k, h = url(p), digest(s)
    old = DATA.get(k)
    DATA[k] = old if old and old[0] == h else [h, old[1] if old else TODAY, TODAY]
    pub, mod = DATA[k][1], datetime.date.fromisoformat(DATA[k][2])
    return re.sub(r"@@MOD:(.*?)@@", lambda m: mod.strftime(m.group(1)), s).replace("@@PUB@@", pub)

def modified(k):
    return DATA[k][2]

def save():
    json.dump(DATA, open(FILE, "w"), indent=0, sort_keys=True)
