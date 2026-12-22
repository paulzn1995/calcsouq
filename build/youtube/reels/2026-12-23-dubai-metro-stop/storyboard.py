"""Writes scenes.json, audio.json, words.json for the Dubai Metro 'what if it stopped' reel.
Narration is ONE clip (eleven_v4, voice Ajay yK5OyHRDkLof80lsqkUP, 37.64 s); scene cuts sit in its pauses."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
# (scene, start, end, [(sentence shown, voice start, voice end)])
S = [
 ("R1", "മെട്രോ ഓടിയില്ലെങ്കിൽ?", "stop", ["surprise", "point_up", "shrug"], 0, 9.1, [
  ("നാളെ രാവിലെ ദുബായ് മെട്രോ ഓടിയില്ലെങ്കിലോ?", 0.05, 2.33),
  ("ഒരു ദിവസം ശരാശരി ഏഴര ലക്ഷം യാത്രകളാണ് മെട്രോയിൽ.", 2.83, 6.46),
  ("അതെല്ലാം ഒറ്റയടിക്ക് റോഡിലേക്ക്!", 6.89, 8.77)]),
 ("R2", "എല്ലാവരും ബസിൽ കയറിയാൽ?", "bus", ["think", "both_up"], 9.1, 14.9, [
  ("എല്ലാവരെയും 50 സീറ്റുള്ള ബസിൽ കയറ്റിയാലോ?", 9.29, 11.83),
  ("വേണ്ടത് 15,000 ഫുൾ ബസ് ട്രിപ്പ്!", 12.36, 14.75)]),
 ("R3", "ബസ് ക്യൂ എത്ര നീളും?", "map", ["explain", "surprise"], 14.9, 22.0, [
  ("ആ ബസുകൾ നിരത്തി നിർത്തിയാൽ 180 കിലോമീറ്റർ.", 15.08, 18.39),
  ("ദുബായിൽ നിന്ന് അബുദാബി വരെ എത്തിയാലും ക്യൂ തീരില്ല!", 18.82, 21.75)]),
 ("R4", "ട്രെയിൻ ഓടിക്കുന്നത് ആര്?", "cab", ["think", "surprise", "explain"], 22.0, 29.6, [
  ("ഇനി രസം കേൾക്കണോ?", 22.20, 23.12),
  ("ഇത്രയും പേരെ കൊണ്ടുപോകുന്ന ട്രെയിനിൽ ഡ്രൈവറില്ല!", 23.39, 26.40),
  ("എല്ലാം നിയന്ത്രിക്കുന്നത് കമ്പ്യൂട്ടറും കൺട്രോൾ റൂമും.", 26.73, 29.37)]),
 ("R5", "നിങ്ങൾ എന്ത് ചെയ്യും?", "end", ["shrug", "wave"], 29.6, 40.0, [
  ("മെട്രോ നിന്നാൽ നിങ്ങൾ എങ്ങനെ ജോലിക്ക് പോകും? കമന്റ് ചെയ്യൂ.", 29.89, 32.87),
  ("ഇതുപോലുള്ള അറിവുകൾക്ക് CalcSouq സബ്സ്ക്രൈബ് ചെയ്യൂ, ഇൻസ്റ്റയിലും ഫോളോ ചെയ്യൂ!", 33.23, 37.55)]),
]
sc, au, wo = {}, {}, {}
for n, head, dg, poses, a, b, rows in S:
    sc[n] = {"head": head, "d": dg, "poses": poses, "s": [r[0] for r in rows]}; au[n] = round(b - a, 3); wo[n] = []
    for txt, x0, x1 in rows:
        ws = txt.split(); tot = sum(len(w) + 1 for w in ws); c = 0
        for w in ws:
            wo[n].append([round(x0 - a + (x1 - x0) * c / tot, 3), round(x0 - a + (x1 - x0) * (c + len(w)) / tot, 3)]); c += len(w) + 1
sc["R5"]["ask"] = "മെട്രോ നിന്നാൽ നിങ്ങൾ എങ്ങനെ ജോലിക്ക് പോകും?"
sc["_cover"] = {"l1": "മെട്രോ നിന്നാൽ", "l2": "ദുബായ് നിൽക്കുമോ?", "sub": "7.5 ലക്ഷം യാത്രകൾ... ഒറ്റ ദിവസം!"}
for f, o in (("scenes", sc), ("audio", au), ("words", wo)): json.dump(o, open(f"{H}/{f}.json", "w"), ensure_ascii=False, indent=1)
