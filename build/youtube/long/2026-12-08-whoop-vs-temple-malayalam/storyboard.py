# Storyboard + script: "WHOOP vs Temple" (Malayalam, ~5 min, 1920x1080).
# Facts checked 8 Dec 2026 (see sources.md). Devices drawn generically: no logos, no real people.
# Each scene: head (ml, en), fx, bg (still keys; "proc" = drawn backdrop), s = [ml, en, None, tag].
import json, os
S = [
 dict(id="W01", head=("വൂപ്പ് vs ടെമ്പിൾ", "WHOOP vs Temple"), fx="w_hook", bg=["WTDUEL", "proc"],
  s=[["രണ്ട് ഉപകരണങ്ങൾ. രണ്ടിനും സ്ക്രീനില്ല. രണ്ടും നിങ്ങളുടെ ശരീരത്തെ ഇരുപത്തിനാല് മണിക്കൂറും നിരീക്ഷിക്കും.", "Two devices. Neither has a screen. Both watch your body around the clock.", None, "2 screenless wearables"],
     ["ഒന്ന് കൈത്തണ്ടയിൽ. അമേരിക്കൻ കമ്പനിയായ വൂപ്പ്. ഇന്ത്യയിൽ വില ഇരുപത്തിയൊന്നായിരത്തി തൊള്ളായിരത്തി തൊണ്ണൂറ് രൂപ മുതൽ.", "One sits on the wrist: WHOOP, from the US. In India it starts at 21,990 rupees.", None, "WHOOP · from ₹21,990"],
     ["മറ്റൊന്ന് തലയുടെ വശത്ത്. ദീപീന്ദർ ഗോയലിന്റെ ടെമ്പിൾ. വില എൺപത്തിയയ്യായിരം രൂപ.", "The other sits on the side of the head: Deepinder Goyal's Temple, at 85,000 rupees.", None, "Temple · ₹85,000"],
     ["ഏതാണ് നല്ലത്? ഏതിനാണ് കൂടുതൽ തെളിവ്? മൂന്ന് വർഷം കൊണ്ട് ഏതിനാണ് കൂടുതൽ ചെലവ്? അഞ്ച് മിനിറ്റിൽ നോക്കാം.", "Which is better? Which has more evidence? Which costs more over three years? Let's find out in five minutes.", None, None]]),
 dict(id="W02", head=("ആദ്യം വൂപ്പ്", "Meet WHOOP"), fx="w_whoop", bg=["WTWRIST", "proc"],
  s=[["ആദ്യം വൂപ്പ്. ബോസ്റ്റണിലെ കമ്പനി. ക്രിസ്റ്റ്യാനോ റൊണാൾഡോ മുതൽ വിരാട് കോഹ്ലി വരെ പല കായികതാരങ്ങളും ഇത് ധരിക്കുന്നു എന്ന് റിപ്പോർട്ടുകൾ പറയുന്നു.", "First, WHOOP. A Boston company. Reports say many athletes wear it, from Cristiano Ronaldo to Virat Kohli.", None, "WHOOP · Boston · athletes"],
     ["ഏറ്റവും പുതിയ മോഡൽ വൂപ്പ് ഫൈവ് പോയിന്റ് ഓ. രണ്ടായിരത്തി ഇരുപത്തിയഞ്ച് മേയിൽ ഇറങ്ങി. ഒറ്റ ചാർജിൽ പതിനാല് ദിവസത്തിൽ കൂടുതൽ ബാറ്ററി.", "The latest model, WHOOP 5.0, launched in May 2025, with more than 14 days of battery per charge.", None, "WHOOP 5.0 · 14+ day battery"],
     ["സ്ക്രീനില്ല. പകരം ഫോണിലെ ആപ്പിൽ മൂന്ന് പ്രധാന സ്കോറുകൾ. ഉറക്കം, ശരീരത്തിന്റെ ആയാസം, പിന്നെ റിക്കവറി. ഇന്ന് എത്ര കഠിനമായി വ്യായാമം ചെയ്യാം എന്നതിന് റിക്കവറി സ്കോർ ഒരു സൂചന തരും.", "No screen. Instead the app gives three main scores: Sleep, Strain and Recovery, which hints how hard you can train today.", None, "Sleep · Strain · Recovery"],
     ["രണ്ടായിരത്തി ഇരുപത്തിയാറ് സെപ്റ്റംബറിൽ വൂപ്പ് ഔദ്യോഗികമായി ഇന്ത്യയിലെത്തി. അതായത് ഇന്ന് തന്നെ വാങ്ങാം.", "In September 2026, WHOOP officially arrived in India. So you can buy it today.", None, "India · Sept 2026 · on sale now"],
     ["ടെമ്പിളോ? ഇപ്പോൾ പ്രീ ഓർഡർ മാത്രം. ഡെലിവറി രണ്ടായിരത്തി ഇരുപത്തിയേഴിന്റെ തുടക്കത്തിൽ.", "Temple? Pre-order only for now. Delivery in early 2027.", None, "Temple · ships early 2027"]]),
 dict(id="W03", head=("എന്ത് അളക്കുന്നു?", "What they measure"), fx="w_where", bg=["proc"],
  s=[["രണ്ടിലും ഒരേ അടിസ്ഥാന ആശയമാണ്. ചർമ്മത്തിലേക്ക് വെളിച്ചം അടിക്കുക. രക്തം തിരിച്ചയക്കുന്ന വെളിച്ചം അളക്കുക.", "Both use the same basic idea: shine light into the skin, and measure the light the blood sends back.", None, "Same idea · light into skin"],
     ["വൂപ്പ് ഇത് കൈത്തണ്ടയിൽ ചെയ്യുന്നു. ഹൃദയമിടിപ്പ്, എച്ച് ആർ വി, ഉറക്കം, ചർമ്മത്തിന്റെ താപനില.", "WHOOP does it at the wrist: heart rate, HRV, sleep and skin temperature.", None, "WHOOP · wrist · HR · HRV · sleep"],
     ["ടെമ്പിൾ ഇത് ചെന്നിയിൽ ചെയ്യുന്നു. തലച്ചോറിലെ രക്തത്തിന്റെ അളവിലെ മാറ്റം കാണിക്കുന്ന ബ്രെയിൻഫ്ലോ ആണ് അതിന്റെ പ്രത്യേകത. ഇപ്പോൾ ഹൃദയമിടിപ്പ്, എച്ച് ആർ വി, ഉറക്കം, വി ഓ ടു മാക്സ് എന്നിവയും.", "Temple does it at the temple. Its special feature is BrainFlow, a marker of change in brain blood volume. It now also tracks heart rate, HRV, sleep and VO2 max.", None, "Temple · head · BrainFlow"],
     ["ടെമ്പിളിൽ ഒരു വോയ്സ് എ ഐയും ഉണ്ട്. മൈക്ക് ഇല്ല. തലയോട്ടിയിലെ വിറയൽ വഴി നിങ്ങളുടെ ശബ്ദം മാത്രം കേൾക്കും. ഗോയൽ അതിനെ റൂംഡെഫ് എ ഐ എന്ന് വിളിക്കുന്നു.", "Temple also has a voice AI. No microphone: it hears only your voice, through vibrations in the skull. Goyal calls it roomdeaf AI.", None, "Temple · 'roomdeaf' voice AI"],
     ["വൂപ്പിന്റെ ഏറ്റവും ഉയർന്ന പ്ലാനിൽ ഇ സി ജി പോലുള്ള ഹൃദയ ഫീച്ചറുകൾ ഉണ്ട്. പക്ഷേ ആ പ്ലാനിന് ഇന്ത്യൻ വെബ്സൈറ്റിൽ വില നൽകിയിട്ടില്ല.", "WHOOP's top plan adds heart features like ECG, but that plan has no price on the Indian website.", None, "WHOOP Life · ECG · no India price"]]),
 dict(id="W04", head=("മൂന്ന് വർഷത്തെ ചെലവ്", "The 3-year cost"), fx="w_cost", bg=["proc"],
  s=[["ഇനി ഏറ്റവും വലിയ വ്യത്യാസം. പണം കൊടുക്കുന്ന രീതി.", "Now the biggest difference: how you pay.", None, None],
     ["വൂപ്പ് ഒരു വരിസംഖ്യ മോഡലാണ്. ബാൻഡ് ഒപ്പം കിട്ടും. പക്ഷേ ഓരോ വർഷവും മെമ്പർഷിപ്പ് പുതുക്കണം. ഇന്ത്യയിൽ വൺ പ്ലാൻ ഒരു വർഷത്തേക്ക് ഇരുപത്തിയൊന്നായിരത്തി തൊള്ളായിരത്തി തൊണ്ണൂറ് രൂപ. പീക്ക് പ്ലാൻ ഇരുപത്തിയെട്ടായിരത്തി തൊള്ളായിരത്തി തൊണ്ണൂറ്.", "WHOOP is a subscription. The band comes with it, but the membership renews every year. In India, One costs 21,990 rupees a year, and Peak 28,990.", None, "WHOOP · ₹21,990 / ₹28,990 a year"],
     ["ടെമ്പിൾ ഒറ്റത്തവണ എൺപത്തിയയ്യായിരം രൂപ. ആജീവനാന്ത സോഫ്റ്റ്‌വെയർ ഉൾപ്പെടെ. വരിസംഖ്യ ഇല്ല.", "Temple is a one-time 85,000 rupees, with lifetime software. No subscription.", None, "Temple · ₹85,000 once"],
     ["മൂന്ന് വർഷത്തെ കണക്ക് നോക്കൂ. വില ഇതേപോലെ തുടർന്നാൽ, വൂപ്പ് വൺ ഏകദേശം അറുപത്തിയാറായിരം രൂപ. പീക്ക് ഏകദേശം എൺപത്തിയേഴായിരം. അതായത് ടെമ്പിളിന്റെ ഏതാണ്ട് അതേ തുക.", "Look at three years. If prices stay the same, WHOOP One comes to about 66,000 rupees and Peak about 87,000, almost the same as Temple.", None, "3 years · Peak ≈ Temple"],
     ["പക്ഷേ ഒരു വ്യത്യാസം. വൂപ്പ് ഒരു വർഷം ഉപയോഗിച്ച് ഇഷ്ടമല്ലെങ്കിൽ നിർത്താം. ടെമ്പിളിന് മുഴുവൻ പണവും ആദ്യം തന്നെ കൊടുക്കണം.", "One difference: you can try WHOOP for a year and stop if you don't like it. With Temple, you pay everything up front.", None, "Try a year vs pay all up front"]]),
 dict(id="W05", head=("തെളിവ് ആർക്ക്?", "Who has the evidence?"), fx="w_evidence", bg=["S07A", "proc"],
  s=[["ഇനി ശാസ്ത്രം. വിലയേക്കാൾ പ്രധാനം തെളിവാണ്.", "Now the science. Evidence matters more than price.", None, None],
     ["വൂപ്പിന്റെ ഹൃദയമിടിപ്പും ഉറക്കവും വർഷങ്ങളായി പുറത്തുള്ള ഗവേഷകർ പരിശോധിച്ചിട്ടുണ്ട്. അരിസോണ യൂണിവേഴ്സിറ്റിയിൽ ലാബിലെ ഉറക്ക പരിശോധനയുമായി താരതമ്യം ചെയ്തു. ഓസ്ട്രേലിയയിൽ ഇ സി ജി യുമായി താരതമ്യം ചെയ്ത പഠനവും ഉണ്ട്.", "WHOOP's heart rate and sleep have been tested by outside researchers for years: against lab sleep tests at the University of Arizona, and against ECG in a study in Australia.", None, "WHOOP · independent studies"],
     ["പക്ഷേ എല്ലാം പൂർണമല്ല. ഉറക്കത്തിന്റെ ഘട്ടങ്ങളിലും എച്ച് ആർ വി യിലും ഇനിയും മെച്ചപ്പെടാനുണ്ടെന്ന് ഒരു അവലോകനം പറയുന്നു.", "But it's not perfect. One review says sleep stages and HRV still have room to improve.", None, "Not perfect · sleep stages, HRV"],
     ["ടെമ്പിളിന് ഇപ്പോൾ ഉള്ളത് കമ്പനി തന്നെ നടത്തിയ ഒരു പഠനമാണ്. അറുപത് പേർ. ഗോയലും എഴുത്തുകാരിൽ ഒരാളാണ്. സ്വതന്ത്ര പരിശോധന ഇനിയും വരണം.", "Temple so far has one company-run study: 60 people, with Goyal among the authors. Independent checks are still to come.", None, "Temple · company study · 60 people"],
     ["അതായത്, ഹൃദയമിടിപ്പും ഉറക്കവും അളക്കുന്നതിൽ ഇന്ന് വൂപ്പിന് കൂടുതൽ തെളിവുണ്ട്. തലച്ചോറിലെ രക്തയോട്ടം എന്ന ടെമ്പിളിന്റെ പ്രധാന അവകാശവാദം ഇപ്പോഴും പുതിയ ശാസ്ത്രമാണ്.", "So for heart rate and sleep, WHOOP has more evidence today. Temple's headline claim, brain blood flow, is still new science.", None, "Evidence today · WHOOP ahead"]]),
 dict(id="W06", head=("വെൽനസിന്റെ അതിർവരമ്പ്", "The wellness line"), fx="w_law", bg=["S05A", "proc"],
  s=[["രണ്ടും മെഡിക്കൽ ഉപകരണങ്ങളല്ല. വെൽനസ് ഉപകരണങ്ങളാണ്. രോഗം കണ്ടെത്താൻ ഇവ ഉപയോഗിക്കരുത്.", "Neither is a medical device. Both are wellness devices. Don't use them to diagnose disease.", None, "Both · wellness, not medical"],
     ["ഈ അതിർവരമ്പ് വൂപ്പിനും പ്രശ്നമായിട്ടുണ്ട്. രണ്ടായിരത്തി ഇരുപത്തിയഞ്ച് ജൂലൈയിൽ, രക്തസമ്മർദ ഫീച്ചറിന്റെ പേരിൽ അമേരിക്കയിലെ എഫ് ഡി എ വൂപ്പിന് മുന്നറിയിപ്പ് കത്ത് അയച്ചു.", "This line has caught WHOOP too. In July 2025, the US FDA sent WHOOP a warning letter over its blood pressure feature.", None, "Jul 2025 · FDA warning letter"],
     ["വൂപ്പ് ഫീച്ചറിൽ മാറ്റങ്ങൾ വരുത്തി. രണ്ടായിരത്തി ഇരുപത്തിയാറ് ജൂണിൽ എഫ് ഡി എ ആ നടപടി അവസാനിപ്പിച്ചു.", "WHOOP changed the feature, and in June 2026 the FDA closed the matter.", None, "Jun 2026 · FDA closes it"],
     ["ടെമ്പിളിനെ കുറിച്ചും ഡോക്ടർമാർ ഇതേ ആശങ്ക പറയുന്നു. ആരോഗ്യ സംഖ്യകൾ ആളുകൾ ചികിത്സാ നിർദേശമായി എടുക്കുമോ എന്ന്.", "Doctors raise the same worry about Temple: that people will read health numbers as medical advice.", None, "Doctors' worry · numbers as advice"]]),
 dict(id="W07", head=("ഏത് വാങ്ങണം?", "Which one?"), fx="w_verdict", bg=["S14A", "proc"],
  s=[["അപ്പോൾ ഏത് വാങ്ങണം? അത് നിങ്ങളുടെ തീരുമാനമാണ്. പക്ഷേ ഒരു ലളിതമായ ഗൈഡ് ഇതാ.", "So which should you buy? That's your call. But here's a simple guide.", None, None],
     ["ഉറക്കവും വ്യായാമവും റിക്കവറിയും ശ്രദ്ധിക്കണം, ഇന്ന് തന്നെ വാങ്ങണം, കൂടുതൽ തെളിവ് വേണം എങ്കിൽ, വൂപ്പ് ആണ് സുരക്ഷിതമായ തിരഞ്ഞെടുപ്പ്.", "If you want to track sleep, training and recovery, buy today, and want more evidence, WHOOP is the safer pick.", None, "Sleep · training · today → WHOOP"],
     ["പുതിയ സാങ്കേതികവിദ്യ ആദ്യം പരീക്ഷിക്കാൻ ഇഷ്ടമാണ്, തലച്ചോറിന്റെ ഡാറ്റയിൽ കൗതുകമുണ്ട്, എൺപത്തിയയ്യായിരം രൂപ പ്രശ്നമല്ല, കാത്തിരിക്കാനും തയ്യാറാണ് എങ്കിൽ, ടെമ്പിൾ രസകരമായേക്കാം.", "If you love trying new tech first, you're curious about brain data, 85,000 rupees isn't a worry and you can wait, Temple could be fun.", None, "Early adopter · brain data → Temple"],
     ["രണ്ടായാലും ഓർക്കുക. ഇവ ഡോക്ടർക്ക് പകരമല്ല. ആരോഗ്യ പ്രശ്നമുണ്ടെങ്കിൽ ആദ്യം ഡോക്ടറെ കാണുക.", "Either way, remember: neither replaces a doctor. If you have a health problem, see a doctor first.", None, "Not a doctor · see one first"],
     ["നിങ്ങൾ ഏത് തിരഞ്ഞെടുക്കും? വൂപ്പോ, ടെമ്പിളോ, അതോ രണ്ടുമില്ലേ? കമന്റിൽ പറയൂ.", "Which would you pick: WHOOP, Temple, or neither? Tell us in the comments.", None, "WHOOP, Temple or neither?"]]),
 dict(id="W08", head=("സബ്സ്ക്രൈബ് ചെയ്യൂ", "Subscribe & follow"), fx="outro", bg=["proc"], s=None),  # reuses the Temple video's outro (same narration)
]
HERE = os.path.dirname(os.path.abspath(__file__))
old = json.load(open(os.path.join(HERE, "../2026-12-08-temple-wearable-deepinder-goyal-malayalam/scenes.json")))
out = {}
for x in S:
    sid = x.pop("id")
    if x["s"] is None: x["s"] = old["S16"]["s"]
    out[sid] = x
json.dump(out, open(os.path.join(HERE, "scenes.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(" ".join(r[0] for r in v["s"])) for k, v in out.items() if k != "W08")
print(len(out), "scenes,", n, "Malayalam characters to voice (W08 reused)")
