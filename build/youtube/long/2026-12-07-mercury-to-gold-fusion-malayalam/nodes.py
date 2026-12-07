import json, re
TTS="""248V2a75m9F7KWs03kLx 2wwbkfWZ1r1VRSf3mVMG pcXQBTnRNFtbE9Z80ITh 5SCkFHdsKNxU03WtNkUA UBsNjGHNba83xqKIoqit Cd2SJOuUSroD8BfB0Pwl 0Jz57DOS81dmQjOUA1cQ JeF2AlrX9FyOYEVKfbKI OwFf4KMGbfcXB6EwQuDh mlMx4IlaGLy7tZP1V5K0 ohRRFRLeMvXBsI1rGl7t FUq14PQ8nTOjCToYVRgI CR83LrzzqzLzhggoO3Uo""".split()
IMG="""k2kKRldE3falie9Yj5Kp vhZ3rw28uE5rq07RvEJ2 M7gjWVfUADpQGoQHwxQh 4NDfaQacQHmNfy0qiS9k S2KuUhs0XpHKrxLTG7E5 v0dazhnQChNLNAovkIwO QEPryBGEhi3jx59Kvov0""".split()
SC=json.load(open("scenes.json"))
imgs=[(s+k,SC[s][k]) for s in SC for k in "AB" if k in SC[s]]
assert len(imgs)==len(IMG) and len(TTS)==len(SC)
def tts_text(s): return " ".join(m for m,*_ in SC[s]["s"])
json.dump({"img":{k:i for (k,_),i in zip(imgs,IMG)},"tts":{s:i for s,i in zip(SC,TTS)}},open("nodes.json","w"),indent=1)
json.dump([{"node_id":i,"label":"I "+k,"prompt":p} for (k,p),i in zip(imgs,IMG)]+[{"node_id":i,"label":"N "+s,"prompt":tts_text(s)} for s,i in zip(SC,TTS)],open("/tmp/upd.json","w"),ensure_ascii=False)
