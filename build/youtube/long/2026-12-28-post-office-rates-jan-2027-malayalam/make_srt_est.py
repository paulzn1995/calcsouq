"""DRAFT captions from estimated timings (no narration exists yet). Regenerate from real durations once the video is made."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); sc = json.load(open(H+"/scenes.json"))
CPS = 7312/487.84; BROLL = {"S2":4.5, "S7":3.5, "S12":3.5, "S17":3.5}
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}".replace(",1000",",999")
t=0; en=[]; ml=[]; i=1
for k, lines in sc.items():
    t += BROLL.get(k,0)
    for m,e in lines:
        d=(len(m)+1)/CPS
        en.append(f"{i}\n{ts(t)} --> {ts(t+d-0.05)}\n{e}\n"); ml.append(f"{i}\n{ts(t)} --> {ts(t+d-0.05)}\n{m}\n"); i+=1; t+=d
    t += .7
open(H+"/captions-en.srt","w").write("\n".join(en)); open(H+"/captions-ml.srt","w").write("\n".join(ml)); print(i-1, round(t,1))
