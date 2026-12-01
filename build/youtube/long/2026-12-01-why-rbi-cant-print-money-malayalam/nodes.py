import json, re
IMG="""HAxZPK6ln766ttMZi8tt 9PJUXR7KI8XUhYzE27IN Zv6q72hTw0auTzDvc3Iq HxsjhSBZ15f9uZb7d3Rh ARfuyv494SMJ9k9vwxvf o48E2Lgs5nYTabakFbLf V9zpuj53Rb1ZFrSHscEz 7LrLH8CQ6zid132jGvJr 83uUHzfJ010CWNuiNcZZ R5LwNLS73urRox2ljFFQ HxKDeYFVYcu79xPA6dZb N0bPh3W9x1DxIo8rFyih ExKMlj3CGorAWIiyR6aS DAYYYRTOZaO9cocjDNlm FXTBvE4Kfr3J6uJAThxq gTRBPfoSgRQa1jAhHDcp sdf7Q7F3IMxIXiUQ4rZE mIz12dkxynXQRBQc3PXK RscN6MusBieJN0awaCG3 gpD6Jd7HMOfLvHwBWdwB NKwzFMuAurhl0vebYVVB rg2lRX0vbs6aeJ02Gwmm YnCEqs8JwjSmJ60ikHBz vespPeBJlz4QbKqjb56t zSiSzACNdBWpUQeXeQs7 V7CstWmwXoSNjgkF0AIL pJzONOWhm2UCqltJo8Mh NcocEw52qwkj7JGtAg1n IC6IhNdrAUBd8HJ8aSlz QByATi6Iq4rlZoJBX5Id HFHsEXH5dbkVEBFhVXxO V9wn8MsTwIekyZwsTTxa RerJhe21moBGXBBVQuEw""".split()
TTS="""4e5yrGyENmLIgnKW2yHh HYtGedyWhRhD2GpvluPf JS4LJfHtPeXU1PBHKVN5 S0JUy73HJ6CcryobpRQL mppejkAlxdj5p5v1XERk QZLVeQRTsLPMOFu1ECrM SfT1ruN2HLLTpN2SYV0w Q6qriarYKuiKW4rhuCy6 C2oTEs4PBZqyE1PHMlzd rLtcOKuxYa0QQs8NpPnz OAU7HGsPp9I9kFsftv11 XEscMy56jOh0pFZYqe6T qWSKtIraCLwjeSKK8KWD slfuqp7RVMeUsrV4xymF yIaBGiKXSQcafqsyVh0c njnjqaOg3So6ggSgw7hs AL38E04ROuE6y52GVTfT""".split()
SC=json.load(open("scenes.json"))
imgs=[(s+k,SC[s][k]) for s in SC for k in "AB" if k in SC[s]]
assert len(imgs)==len(IMG)==33 and len(TTS)==len(SC)==17, (len(imgs),len(IMG),len(TTS))
def tts_text(s):
    return " ".join(m for m,*_ in SC[s]["s"]).replace("CalcSouq","കാൽക്സൂക്ക്")
for s in SC:
    t=tts_text(s); bad=re.findall(r"[A-Za-z0-9₹%]+",t)
    if bad: print(s,bad)
nodes={"img":{k:i for (k,_),i in zip(imgs,IMG)},"tts":{s:i for s,i in zip(SC,TTS)}}
json.dump(nodes,open("nodes.json","w"),indent=1)
json.dump([{"node_id":i,"label":"I "+k,"prompt":p} for (k,p),i in zip(imgs,IMG)],open("/tmp/upd_img.json","w"),ensure_ascii=False)
json.dump([{"node_id":i,"label":"N "+s,"prompt":tts_text(s)} for s,i in zip(SC,TTS)],open("/tmp/upd_tts.json","w"),ensure_ascii=False)
print(sum(len(tts_text(s)) for s in SC))
