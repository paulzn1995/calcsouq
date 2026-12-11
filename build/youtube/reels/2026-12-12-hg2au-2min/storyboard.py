# 2-minute Malayalam Instagram reel: "Can a fusion reactor turn mercury into gold?" (Marathon Fusion). 1080x1920.
# Visuals reuse the code-drawn physics animations of yt_long_hg2au_ml.py (source scene src, window a..b as a fraction of
# that scene). Facts: see ../../long/2026-12-07-mercury-to-gold-fusion-malayalam/sources.md plus sources.md here.
import json, os
R = [
 dict(id="R1", head=("മെർക്കുറി സ്വർണമാകുമോ?", "Mercury into gold?"), src=[("S01", 0, 1)],
  s=[["രണ്ടായിരം വർഷം ആൽക്കെമിസ്റ്റുകൾ ഒരു സ്വപ്നം കണ്ടു. വിലകുറഞ്ഞ ലോഹത്തെ സ്വർണമാക്കുക.", "For 2,000 years, alchemists dreamed of turning a cheap metal into gold."],
     ["ഇപ്പോൾ അമേരിക്കയിലെ മാരത്തൺ ഫ്യൂഷൻ എന്ന കമ്പനി പറയുന്നു, ഫ്യൂഷൻ റിയാക്ടറിലെ ന്യൂട്രോണുകൾ കൊണ്ട് മെർക്കുറിയെ സ്വർണമാക്കാം.", "Now US startup Marathon Fusion says fusion-reactor neutrons can turn mercury into gold."],
     ["ഇത് എങ്ങനെ? നോക്കാം.", "How? Let's see."]]),
 dict(id="R2", head=("79 എന്ന മാന്ത്രിക സംഖ്യ", "The magic number 79"), src=[("S03", 0, 1)],
  s=[["ഒരു ലോഹം ഏതാണെന്ന് തീരുമാനിക്കുന്നത്, അതിന്റെ ന്യൂക്ലിയസിലെ പ്രോട്ടോണുകളുടെ എണ്ണമാണ്.", "What decides an element is the number of protons in its nucleus."],
     ["എഴുപത്തിയൊമ്പത് പ്രോട്ടോൺ ഉണ്ടെങ്കിൽ അത് സ്വർണം. എൺപത് ഉണ്ടെങ്കിൽ മെർക്കുറി.", "79 protons: gold. 80 protons: mercury."],
     ["രണ്ടും തമ്മിൽ വെറും ഒരു പ്രോട്ടോണിന്റെ ദൂരം. അത് മാറ്റാൻ തീ പോരാ, ആണവ ശക്തി വേണം.", "Just one proton apart. Changing it takes nuclear force, not fire."]]),
 dict(id="R3", head=("പ്രകൃതി സ്വർണം ഉണ്ടാക്കുന്ന വിധം", "How nature makes gold"), src=[("S03X", 0.12, 1)],
  s=[["പ്രകൃതിയിൽ സ്വർണം പിറക്കുന്നത് ബഹിരാകാശത്താണ്. ന്യൂട്രോൺ നക്ഷത്രങ്ങൾ കൂട്ടിയിടിക്കുമ്പോൾ പോലെ.", "In nature, gold is born in space, as when neutron stars collide."],
     ["ആ ന്യൂട്രോൺ കൊടുങ്കാറ്റിലാണ് സ്വർണം രൂപപ്പെടുന്നത്.", "That storm of neutrons forges gold."],
     ["പ്രകൃതിയുടെ ആയുധം ന്യൂട്രോൺ. മാരത്തണിന്റെ ആയുധവും അതുതന്നെ.", "Nature's tool is the neutron. So is Marathon's."]]),
 dict(id="R4", head=("ഫ്യൂഷൻ: സൂര്യന്റെ രഹസ്യം", "Fusion: the Sun's secret"), src=[("S06", 0.25, 1)],
  s=[["ഫ്യൂഷൻ റിയാക്ടറിൽ ഹൈഡ്രജൻ ആറ്റങ്ങൾ കോടിക്കണക്കിന് ഡിഗ്രി ചൂടിൽ ഒന്നായി ചേരുന്നു.", "In a fusion reactor, hydrogen atoms fuse at over 100 million degrees."],
     ["അപ്പോൾ ഒരു ഹീലിയം ആറ്റവും, ബുള്ളറ്റ് പോലെ പായുന്ന ഒരു ന്യൂട്രോണും പുറത്തുവരും.", "Out come a helium atom and a neutron that flies like a bullet."],
     ["ആ ന്യൂട്രോണുകളെ റിയാക്ടറിനെ പൊതിയുന്ന മെർക്കുറി പാളിയിലേക്ക് വിടുക. അതാണ് ആശയം.", "Send those neutrons into a mercury layer wrapped around the reactor. That's the idea."]]),
 dict(id="R5", head=("മെർക്കുറി സ്വർണമാകുന്ന നിമിഷം", "The moment mercury becomes gold"), src=[("S08", 0.1, 0.9)],
  s=[["മെർക്കുറി നൂറ്റിത്തൊണ്ണൂറ്റിയെട്ട് എന്ന ഐസോടോപ്പിൽ, എൺപത് പ്രോട്ടോണും നൂറ്റിപ്പതിനെട്ട് ന്യൂട്രോണും.", "Mercury-198 has 80 protons and 118 neutrons."],
     ["വേഗമേറിയ ന്യൂട്രോൺ ഇതിൽ ഇടിക്കുമ്പോൾ, രണ്ട് ന്യൂട്രോണുകൾ തെറിച്ചുപോകും. ബാക്കിയാവുന്നത് മെർക്കുറി നൂറ്റിത്തൊണ്ണൂറ്റിയേഴ്.", "A fast neutron hits, two neutrons fly out, and mercury-197 is left."],
     ["ഇത് സ്ഥിരതയില്ലാത്തതാണ്. ദിവസങ്ങൾക്കുള്ളിൽ ഉള്ളിലെ ഒരു പ്രോട്ടോൺ ന്യൂട്രോണായി മാറുന്നു.", "It is unstable. Within days, a proton inside turns into a neutron."],
     ["എൺപത് പ്രോട്ടോൺ എഴുപത്തിയൊമ്പതാകുന്നു. ആ നിമിഷം മെർക്കുറി, സ്ഥിരതയുള്ള ഗോൾഡ് നൂറ്റിത്തൊണ്ണൂറ്റിയേഴ് ആയി മാറുന്നു.", "80 protons become 79. In that instant, mercury becomes stable gold-197."]]),
 dict(id="R6", head=("എത്ര സ്വർണം? എന്താണ് പ്രശ്നം?", "How much gold? What's the catch?"), src=[("S09", 0.1, 0.5), ("S11", 0.1, 0.9)],
  s=[["അവരുടെ സിമുലേഷൻ പ്രകാരം, ഒരു ഗിഗാവാട്ട് താപശേഷിയുള്ള റിയാക്ടറിൽ നിന്ന് വർഷം ഏകദേശം രണ്ട് ടൺ സ്വർണം.", "Their simulation: about 2 tonnes of gold a year from a reactor with 1 gigawatt of heat."],
     ["പക്ഷേ ഒപ്പം റേഡിയോ ആക്ടീവ് സ്വർണവും ഉണ്ടാകും. വിൽക്കുന്നതിന് മുമ്പ് പതിനാല് മുതൽ പതിനെട്ട് വർഷം വരെ സൂക്ഷിക്കണം.", "But radioactive gold forms too. It must be stored for 14 to 18 years before it can be sold."],
     ["മെർക്കുറി നൂറ്റിത്തൊണ്ണൂറ്റിയെട്ട്, പ്രകൃതിയിലെ മെർക്കുറിയുടെ പത്ത് ശതമാനം മാത്രം. പിന്നെ, ഇതുവരെ ഒരു വാണിജ്യ ഫ്യൂഷൻ നിലയവും ലോകത്തില്ല.", "Mercury-198 is only about 10% of natural mercury. And no commercial fusion plant exists yet."]]),
 dict(id="R7", head=("സ്വർണവില ഇടിയുമോ?", "Will gold prices fall?"), src=[("S12", 0.1, 0.6), ("END", 0, 1)],
  s=[["ഖനികൾ വർഷം കുഴിച്ചെടുക്കുന്നത് ഏകദേശം മൂവായിരത്തി അഞ്ഞൂറ് ടൺ. അതിനാൽ സ്വർണവിലയെ ഉടൻ ബാധിക്കാൻ സാധ്യത കുറവ്.", "Mines dig about 3,500 tonnes a year, so gold prices are unlikely to be hit soon."],
     ["ശാസ്ത്രം യഥാർത്ഥമാണ്, പക്ഷേ ഇനിയും തെളിയിക്കാനുണ്ട്.", "The science is real, but still unproven."],
     ["ഇതുപോലെയുള്ള വീഡിയോകൾക്ക് കാൽക്സൂക്ക് യൂട്യൂബ് ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ഇൻസ്റ്റാഗ്രാമിൽ കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ.", "Subscribe to CalcSouq on YouTube and follow @calcsouq on Instagram."]]),
]
out = {r["id"]: r for r in R}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes.json"), "w"), ensure_ascii=False, indent=1)
for r in R:
    t = " ".join(x[0] for x in r["s"]); print(r["id"], len(t), round(len(t) / 15.7, 1), "s")
print("total", round(sum(len(" ".join(x[0] for x in r["s"])) for r in R) / 15.7, 1), "s")
