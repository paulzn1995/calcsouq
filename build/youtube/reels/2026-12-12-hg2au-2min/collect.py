import json, sys, re, os
S = json.load(open("sessions.json"))
audio = json.load(open("audio.json")) if os.path.exists("audio.json") else {}
gens = json.load(open("gens.json")) if os.path.exists("gens.json") else {}
for f in sys.argv[1:]:
    txt = open(f).read()
    try:
        raw = json.loads(txt); d = json.loads("".join(x["text"] for x in raw)) if isinstance(raw, list) else raw
    except Exception as e:
        print("parse", e, txt[:300]); continue
    print("all_completed", d.get("all_completed"), "fail", d.get("has_failures"))
    for g in d["generations"]:
        u = g.get("content_url") or ""; m = re.search(r"content_generation/(\w+)/", u)
        sid = g.get("session_id") or (m.group(1) if m else None)
        if sid not in S or g["status"] != "completed": print(sid, g.get("status")); continue
        kind, key = S[sid]; gens[key] = {"id": g["id"], "url": u}
        if kind == "tts": audio[key] = g["duration_secs"]
json.dump(audio, open("audio.json", "w"), indent=1); json.dump(gens, open("gens.json", "w"), indent=1)
print("audio", len(audio), sum(audio.values()), "gens", len(gens))
