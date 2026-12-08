"""Parse a saved creative_get_flow_run_status result: durations -> audio.json, gens.json; word timings -> starts.json (row starts)."""
import json, sys, re, os
S = json.load(open("sessions.json")); SC = json.load(open("scenes.json"))
audio = json.load(open("audio.json")) if os.path.exists("audio.json") else {}
gens = json.load(open("gens.json")) if os.path.exists("gens.json") else {}
starts = json.load(open("starts.json")) if os.path.exists("starts.json") else {}
for f in sys.argv[1:]:
    txt = open(f).read()
    raw = json.loads(txt); d = json.loads("".join(x["text"] for x in raw)) if isinstance(raw, list) else raw
    print("all_completed", d.get("all_completed"), "fail", d.get("has_failures"))
    media = {m["generation_id"]: m for m in d.get("media", [])}
    for g in d["generations"]:
        u = g.get("content_url") or ""; m = re.search(r"content_generation/(\w+)/", u); sid = m.group(1) if m else None
        if sid not in S or g["status"] != "completed": print(sid, g.get("status")); continue
        key = S[sid]; gens[key] = {"id": g["id"], "session": sid}; audio[key] = g["duration_secs"]
        words = (media.get(g["id"]) or {}).get("words") or g.get("words")
        if words:
            ws = [w for w in words if w.get("type") == "word"]; idx = 0; st = []
            for row in SC[key]["s"]:
                st.append(ws[min(idx, len(ws) - 1)]["start"]); idx += len(row[0].split())
            if idx != len(ws): print(key, "word count", idx, "vs", len(ws))
            st[0] = 0.0; starts[key] = st
json.dump(audio, open("audio.json", "w"), indent=1); json.dump(gens, open("gens.json", "w"), indent=1); json.dump(starts, open("starts.json", "w"))
print("audio", audio, "total", round(sum(audio.values()), 1)); print("starts", starts)
