"""Writes scenes.json + script.md + chapters_est.txt. Run: python3 make_script.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","പണം പോയാൽ തിരികെ കിട്ടുമോ?","Lost money to fraud: can you get it back?","'₹25,000' in shaded 3D gold numerals in the first 3 s, slow push-in. A phone on a dark reflective table, coins sliding out of its screen; the CalcSouq host walks in and looks worried.",[
("ഒരു ഫോൺ കോൾ. ഒരു ഒ ടി പി. അക്കൗണ്ടിൽ നിന്ന് പണം പോയി.","One phone call. One OTP. And the money is gone from the account."),
("ഇതുവരെ, ഒ ടി പി പറഞ്ഞുകൊടുത്തത് നിങ്ങളാണെങ്കിൽ, അറിയിക്കുന്നതുവരെയുള്ള നഷ്ടവും നിങ്ങളുടേത് മാത്രമായിരുന്നു.","Until now, if you were the one who shared the OTP, the loss up to your report was yours alone."),
("ജനുവരി ഒന്ന് മുതൽ ഇതിൽ ഒരു മാറ്റം വരുന്നു. ചില കേസുകളിൽ ഇരുപത്തയ്യായിരം രൂപ വരെ തിരികെ കിട്ടാം.","From the first of January that changes. In some cases you can get back up to twenty-five thousand rupees."),
("പക്ഷേ അതിന് നിബന്ധനകളുണ്ട്. ഒരു ദിവസം വൈകിയാൽ പോലും അവസരം നഷ്ടപ്പെടാം.","But there are conditions, and being even one day late can cost you the chance."),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, ആർക്ക് കിട്ടും, എത്ര കിട്ടും, പണം പോയാൽ ആദ്യം എന്ത് ചെയ്യണം എന്ന് നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know who can claim, how much, and what to do first if money is taken."),
]),
("S2","കേരളത്തിൽ എത്ര പോയി?","How much has Kerala lost?","A Kerala map outline tile (drawn, no emblem) with a shaded coin stack sinking. '₹445 കോടി+ · Jan–Oct 2026', then four coins, only one lit: '25% തിരികെ · recovered'.",[
("കേരളത്തിൽ ഈ വർഷം ഒക്ടോബർ വരെ സൈബർ തട്ടിപ്പിൽ പോയത് നാനൂറ്റി നാൽപ്പത്തിയഞ്ച് കോടിയിലധികം രൂപയാണ്.","From January to October this year, cyber fraud took more than four hundred and forty-five crore rupees from people in Kerala."),
("നാൽപ്പതിനായിരത്തിലധികം പരാതികളും കിട്ടി.","More than forty thousand complaints were filed."),
("അതിൽ തിരിച്ചുപിടിച്ചത് ഏകദേശം നാലിലൊന്ന് മാത്രം.","Only about a quarter of the money was recovered."),
("അതായത് പോയ ഓരോ നൂറ് രൂപയിലും എഴുപത്തിയഞ്ചോളം രൂപ ഇനിയും തിരികെ വന്നിട്ടില്ല.","So out of every hundred rupees lost, about seventy-five have not come back."),
]),
("S3","₹500 പിഴ എന്ന് പറഞ്ഞ് ഒരു മെസേജ്","A message about a ₹500 fine","Shaded 3D phone, a generic traffic-fine message slides in (no logos, no real numbers). A hook on a line pulls the link down; the screen opens a trapdoor and coins fall. Host holds up a stop sign.",[
("ഇപ്പോൾ കേരളത്തിൽ കൂടുതൽ കേൾക്കുന്ന ഒരു തട്ടിപ്പ് നോക്കാം. ഫോണിൽ ഒരു മെസേജ് വരും: നിങ്ങളുടെ വണ്ടിക്ക് ട്രാഫിക് പിഴയുണ്ട്, ഉടനെ അടയ്ക്കണം.","Here is one scam often reported in Kerala now. A message arrives: your vehicle has a traffic fine, pay it at once."),
("അതിൽ ഒരു ലിങ്കോ ആപ്പോ ഉണ്ടാകും. തൊട്ടാൽ ഫോണിന്റെ നിയന്ത്രണം കള്ളന്റെ കൈയിലാകാം.","It carries a link or an app. Open it, and the thief may take control of your phone."),
("പിന്നെ ഒ ടി പി അവർക്ക് നേരിട്ട് വായിക്കാം. ചെറിയ തുകകളായി പണം പോകാം.","Then they can read your OTPs themselves, and the money may go in small amounts."),
("പൊലീസ് പറയുന്നത് ഇതാണ്: മെസേജിലെ ലിങ്ക് തൊടരുത്. പിഴയുണ്ടോ എന്ന് സർക്കാരിന്റെ ഔദ്യോഗിക വെബ്സൈറ്റിൽ നേരിട്ട് നോക്കുക.","The advice is simple: do not touch the link in the message. Check for fines directly on the official government website."),
]),
("S4","ആദ്യത്തെ മാറ്റം: SMS","First change: the SMS","Two shaded phones side by side with perspective: left '₹501 → SMS ✓', right '₹500 → SMS ?'. Then three plain cards, two at a time, bank names as text only (no logos).",[
("ആദ്യം എസ് എം എസിന്റെ കാര്യം. ജനുവരി ഒന്ന് മുതൽ, അഞ്ഞൂറ് രൂപയ്ക്ക് മുകളിലുള്ള ഓരോ ഡിജിറ്റൽ ഇടപാടിനും ബാങ്ക് എസ് എം എസ് അയച്ചേ പറ്റൂ.","First, the SMS. From the first of January, banks must send an SMS for every digital transaction above five hundred rupees."),
("അഞ്ഞൂറോ അതിൽ താഴെയോ ആണെങ്കിൽ, അയക്കണോ വേണ്ടയോ എന്ന് ബാങ്കിന് തീരുമാനിക്കാം.","For five hundred rupees or less, each bank decides."),
("എച്ച് ഡി എഫ് സി ബാങ്ക് ജനുവരി ഒന്ന് മുതൽ ചെറിയ യു പി ഐ ഇടപാടുകളുടെ എസ് എം എസ് നിർത്തുന്നു. ഐ സി ഐ സി ഐ ബാങ്ക് ജനുവരി ഏഴ് മുതലും.","HDFC Bank stops SMS for small UPI payments from the first of January, and ICICI Bank for small electronic payments from the seventh."),
("ഇമെയിൽ കൊടുത്തിട്ടുണ്ടെങ്കിൽ, അതിൽ അറിയിപ്പ് തുടർന്നും വരും.","If your email is registered with the bank, alerts will still come there."),
("ഒരു കണക്ക് നോക്കൂ. നാനൂറ്റി തൊണ്ണൂറ്റിയൊമ്പത് രൂപ വീതം ഇരുപത് തവണ പോയാൽ, മൊത്തം ഒമ്പതിനായിരത്തി തൊള്ളായിരത്തി എൺപത് രൂപ. ഒരു എസ് എം എസ് പോലും വരണമെന്നില്ല.","Do the sum: twenty payments of four hundred and ninety-nine rupees come to nine thousand nine hundred and eighty rupees, possibly without a single SMS."),
]),
("S5","തെറ്റ് ആരുടേത്?","Whose fault was it?","A brass market scale, then three doors: '1 ബാങ്ക്', '2 മറ്റൊരാൾ', '3 നിങ്ങൾ'. Only door 1 opens in this scene, a big green tick inside. Host points with a stick.",[
("ഇനി പ്രധാന കാര്യം. പണം പോയാൽ റിസർവ് ബാങ്കിന്റെ നിയമം ആദ്യം നോക്കുന്നത്, വീഴ്ച ആരുടേതാണ് എന്നാണ്.","Now the main part. When money is taken, the Reserve Bank's rules first ask whose failure it was."),
("മൂന്ന് വാതിലുകൾ പോലെ ചിന്തിക്കൂ. ഒന്നാമത്തെ വാതിൽ: വീഴ്ച ബാങ്കിന്റേത്.","Think of three doors. Door one: the bank failed."),
("ഉദാഹരണത്തിന്, ബാങ്കിന്റെ സിസ്റ്റം തകരാറിലായി, അല്ലെങ്കിൽ നിർബന്ധമായ അറിയിപ്പ് അയച്ചില്ല.","For example, its system broke down, or it did not send a mandatory alert."),
("അപ്പോൾ നിങ്ങൾക്ക് ഒരു രൂപ പോലും നഷ്ടം വരില്ല. മുഴുവൻ പണവും ബാങ്ക് തിരികെ തരണം, നിങ്ങൾ എപ്പോൾ അറിയിച്ചാലും.","Then you lose nothing. The bank must return the full amount, whenever you report it."),
]),
("S6","രണ്ടാമത്തെ വാതിൽ","Door two: someone else in the system","Door 2 opens on a chain of links: bank, payment app, phone network; the middle link snaps. A shaded 3D calendar with five squares filling one by one, '5 ദിവസം'.",[
("രണ്ടാമത്തെ വാതിൽ: തെറ്റ് നിങ്ങളുടേതുമല്ല, ബാങ്കിന്റേതുമല്ല. ഇടയിലുള്ള മറ്റൊരു കമ്പനിയുടേത്.","Door two: it was not your fault and not the bank's, but another company's in between."),
("പേയ്മെന്റ് ആപ്പ്, പേയ്മെന്റ് ഗേറ്റ്‌വേ, മൊബൈൽ കമ്പനി: ഇങ്ങനെ ആരുടെയെങ്കിലും ഭാഗത്തെ വീഴ്ച.","A payment app, a payment gateway or a phone company, for instance."),
("ഇവിടെയും മുഴുവൻ പണവും തിരികെ കിട്ടണം. പക്ഷേ അഞ്ച് ദിവസത്തിനുള്ളിൽ ബാങ്കിനെ അറിയിച്ചിരിക്കണം.","Here too you should get everything back, but only if you tell the bank within five days."),
("അതിന് ശേഷമാണെങ്കിൽ, എത്ര കിട്ടും എന്നത് ആ ബാങ്കിന്റെ സ്വന്തം നയം അനുസരിച്ചാണ്.","After that, what you get depends on the bank's own policy."),
]),
("S7","മൂന്നാമത്തെ വാതിൽ: OTP കൊടുത്തുപോയി","Door three: you shared the OTP","Door 3 opens on the host holding a phone with a hook and line. Speech bubble 'OTP പറയൂ'. The door that used to be bricked up now opens a crack with gold light: 'പുതിയത് · NEW'.",[
("മൂന്നാമത്തെ വാതിലാണ് മിക്കവരുടെയും പ്രശ്നം. നിങ്ങൾ പറ്റിക്കപ്പെട്ടു.","Door three is where most people stand: you were tricked."),
("ഒ ടി പിയോ പിൻ നമ്പറോ പറഞ്ഞുകൊടുത്തു, അല്ലെങ്കിൽ ആരോ അയച്ച വ്യാജ ആപ്പ് ഫോണിൽ ഇട്ടു.","You told someone an OTP or PIN, or installed a fake app that someone sent."),
("നിയമത്തിൽ ഇത് ഉപഭോക്താവിന്റെ അശ്രദ്ധയാണ്. ബാങ്കിനെ അറിയിക്കുന്നതുവരെയുള്ള നഷ്ടം നിങ്ങളുടേത്.","The rules call this customer negligence, and the loss up to the moment you report it is yours."),
("പക്ഷേ അറിയിച്ചതിന് ശേഷം പോകുന്ന പണം ബാങ്കിന്റെ ഉത്തരവാദിത്തമാണ്.","But anything taken after you report it is the bank's responsibility."),
("തെറ്റ് നിങ്ങളുടേതാണെങ്കിൽ, അത് തെളിയിക്കേണ്ടതും ബാങ്കാണ്.","And if the bank says it was your fault, the bank has to prove it."),
("ഇനിയാണ് പുതിയ കാര്യം. ഈ മൂന്നാമത്തെ വാതിലിലും ഇനി നഷ്ടപരിഹാരമുണ്ട്.","Now for what is new: there is compensation behind this third door too."),
]),
("S8","എത്ര കിട്ടും?","How much can you get?","Shaded 3D calculator. Card 1 '85%', card 2 '₹25,000', then a chip 'ഏതാണോ കുറവ് · whichever is lower'. Slow push-in on the chip.",[
("അമ്പതിനായിരം രൂപ വരെയുള്ള നഷ്ടത്തിനാണ് ഈ പദ്ധതി.","The scheme covers losses of up to fifty thousand rupees."),
("കിട്ടുന്നത് നഷ്ടത്തിന്റെ എൺപത്തിയഞ്ച് ശതമാനം, അല്ലെങ്കിൽ ഇരുപത്തയ്യായിരം രൂപ. ഇതിൽ ഏതാണോ കുറവ്, അത്.","You get eighty-five percent of the loss or twenty-five thousand rupees, whichever is lower."),
("പണത്തിന്റെ വലിയ പങ്ക് റിസർവ് ബാങ്കും ബാക്കി ബാങ്കുകളുമാണ് വഹിക്കുന്നത്.","The Reserve Bank pays the larger share and the banks pay the rest."),
("അപേക്ഷ പൂർണ്ണമായി കൊടുത്താൽ, അഞ്ച് ദിവസത്തിനുള്ളിൽ ബാങ്ക് പണം തരണം.","Once you hand in a complete application, the bank must pay within five days."),
]),
("S9","കണക്ക് നോക്കാം","Worked examples","Three rows built one at a time, each with a gold bar shrinking to the refund: '₹10,000 → ₹8,500', '₹40,000 → ₹25,000', '₹60,000 → ₹0'. Hold each 4 s.",[
("പതിനായിരം രൂപ പോയി എന്ന് കരുതൂ. അതിന്റെ എൺപത്തിയഞ്ച് ശതമാനം എണ്ണായിരത്തി അഞ്ഞൂറ് രൂപ. അത് തിരികെ കിട്ടും.","Say you lost ten thousand rupees. Eighty-five percent is eight thousand five hundred, and that is what you get."),
("നാൽപ്പതിനായിരം പോയാൽ, എൺപത്തിയഞ്ച് ശതമാനം മുപ്പത്തിനാലായിരമാണ്. പക്ഷേ പരിധി കാരണം കിട്ടുന്നത് ഇരുപത്തയ്യായിരം.","If you lost forty thousand, eighty-five percent is thirty-four thousand, but the cap brings it down to twenty-five thousand."),
("അറുപതിനായിരം പോയാലോ? ഈ പദ്ധതിയിൽ നിന്ന് ഒന്നും കിട്ടില്ല. കാരണം നഷ്ടം അമ്പതിനായിരത്തിന് മുകളിലാണ്.","And sixty thousand? Nothing from this scheme, because the loss is above fifty thousand."),
("അതുകൊണ്ട് വലിയ തുക പോയവർക്ക് പഴയ വഴി മാത്രം: പൊലീസും ബാങ്കും ചേർന്ന് പണം മരവിപ്പിച്ച് തിരിച്ചുപിടിക്കുക.","For bigger losses the only route is the old one: police and banks freezing the money and recovering it."),
]),
("S10","കുറച്ച് പണം തിരികെ കിട്ടിയാൽ?","What if some of it is recovered?","A jar of ₹40,000 in coins: ₹15,000 poured back (green), ₹21,250 added (gold), ₹3,750 left empty. Final chip '₹36,250 തിരികെ'.",[
("ചിലപ്പോൾ പൊലീസ് കുറച്ച് പണം നേരത്തെ തിരിച്ചുപിടിക്കും. അപ്പോൾ കണക്ക് മാറും.","Sometimes the police recover part of the money first, and the sum changes."),
("റിസർവ് ബാങ്ക് തന്നെ തരുന്ന ഉദാഹരണം നോക്കാം. പോയത് നാൽപ്പതിനായിരം. തിരിച്ചുപിടിച്ചത് പതിനയ്യായിരം. ബാക്കി നഷ്ടം ഇരുപത്തയ്യായിരം.","Here is the Reserve Bank's own example: forty thousand lost, fifteen thousand recovered, so twenty-five thousand is still missing."),
("അതിന്റെ എൺപത്തിയഞ്ച് ശതമാനം ഇരുപത്തിയൊന്നായിരത്തി ഇരുനൂറ്റി അമ്പത് രൂപ. അത് നഷ്ടപരിഹാരം.","Eighty-five percent of that is twenty-one thousand two hundred and fifty rupees. That is the compensation."),
("അപ്പോൾ മൊത്തം തിരികെ വന്നത് മുപ്പത്തിയാറായിരത്തി ഇരുനൂറ്റി അമ്പത്. സ്വന്തം നഷ്ടം മൂവായിരത്തി എഴുനൂറ്റി അമ്പത് മാത്രം.","In total thirty-six thousand two hundred and fifty comes back, and the final loss is three thousand seven hundred and fifty."),
]),
("S11","ബാങ്ക് എത്ര ദിവസം എടുക്കും?","How long can the bank take?","A shaded 3D desk calendar flips fast to '45 ദിവസം', then '60 ദിവസം · വിദേശം'. A plain credit card (no brand) with a grey 'താൽക്കാലികം · temporary' credit chip.",[
("പരാതി കൊടുത്താൽ ഉടനെ ബാങ്ക് ഒരു പരാതി നമ്പർ തരണം.","When you complain, the bank must give you a complaint number at once."),
("തീരുമാനമെടുക്കാൻ ബാങ്കിന് പരമാവധി നാൽപ്പത്തിയഞ്ച് ദിവസം. പണം പോയത് വിദേശത്തേക്കാണെങ്കിൽ അറുപത് ദിവസം.","It has up to forty-five days to decide, or sixty if the money went abroad."),
("ക്രെഡിറ്റ് കാർഡിലാണ് തട്ടിപ്പെങ്കിൽ, അറിയിച്ച് അഞ്ച് ദിവസത്തിനുള്ളിൽ ആ തുക താൽക്കാലികമായി തിരികെ വെക്കണം. അന്വേഷണം തീരുന്നതുവരെ അതിന് പലിശ വരില്ല.","If it was credit card fraud, the amount must be put back provisionally within five days of your report, so no interest builds up on it during the inquiry."),
]),
("S12","ആർക്ക് കിട്ടില്ല?","Who does not get it?","A gate with four red stop signs, max 2 visible at once: '2026-ലെ തട്ടിപ്പ്', '5 ദിവസം കഴിഞ്ഞു', 'രണ്ടാം തവണ', '₹50,000+'. Host shakes his head.",[
("ഇനി ശ്രദ്ധിക്കൂ, ആർക്കൊക്കെ ഇത് കിട്ടില്ല എന്ന്.","Now listen carefully to who does not get it."),
("ജനുവരി ഒന്നിന് മുമ്പ് നടന്ന തട്ടിപ്പുകൾക്കില്ല. പദ്ധതി തൽക്കാലം ഒരു വർഷത്തേക്ക് മാത്രമാണ്.","Frauds before the first of January are not covered, and for now the scheme runs for one year only."),
("ഒരാൾക്ക് ജീവിതത്തിൽ ഒരിക്കൽ മാത്രം. ജോയിന്റ് അക്കൗണ്ടാണെങ്കിൽ ഒരാൾക്ക് മാത്രമേ അപേക്ഷിക്കാനാകൂ.","It is once in a lifetime per person, and on a joint account only one holder can apply."),
("അഞ്ച് ദിവസം കഴിഞ്ഞ് അറിയിച്ചാലും ഇല്ല. പരാതി സത്യമാണെന്ന് ബാങ്കിന് ബോധ്യപ്പെടുകയും വേണം.","Reports after five days do not count, and the bank must be satisfied that the complaint is genuine."),
("പേടിപ്പിച്ച് പണം അയപ്പിച്ചാൽ അതും തട്ടിപ്പായി കണക്കാക്കും. പക്ഷേ ലാഭം മോഹിച്ച് സ്വയം അയച്ച പണത്തിന്റെ കാര്യത്തിൽ തർക്കം വരാം.","Money you were frightened into sending also counts as fraud. But money you sent yourself, hoping for a profit, may be disputed."),
]),
("S13","സമയമാണ് പണം","Time is money","A shaded 3D stopwatch. Coins hop from bank tile to bank tile and fade at each hop. '2 മണിക്കൂർ' then '5 ദിവസം'.",[
("പണം പോയാൽ കള്ളൻ അത് ഒരു അക്കൗണ്ടിൽ വെച്ചിരിക്കില്ല. വേഗത്തിൽ പല ബാങ്കുകളിലേക്ക് മാറ്റും.","A thief does not leave the money in one account. It is moved through several banks quickly."),
("അതുകൊണ്ട് ആദ്യത്തെ രണ്ട് മണിക്കൂർ ഏറ്റവും പ്രധാനമാണ്. അപ്പോൾ അറിയിച്ചാൽ പണം വഴിയിൽ തടയാൻ സാധ്യത കൂടുതലാണ്.","So the first two hours matter most. Report it then, and there is a better chance of stopping the money on the way."),
("ഒരു ഉദാഹരണം. രാവിലെ മുപ്പതിനായിരം രൂപ പോയി. നിങ്ങൾ ഉടനെ ബാങ്കിനെ അറിയിച്ചു. ഉച്ചയ്ക്ക് വീണ്ടും ഇരുപതിനായിരം പോയി.","An example: thirty thousand rupees goes in the morning. You tell the bank at once. At noon another twenty thousand goes."),
("ആ ഇരുപതിനായിരം ബാങ്ക് തരണം. അറിയിച്ചില്ലായിരുന്നെങ്കിലോ? അതും നിങ്ങളുടെ നഷ്ടം.","The bank has to bear that twenty thousand. If you had not reported it, that loss would be yours too."),
]),
("S14","പണം പോയാൽ ഉടനെ ചെയ്യേണ്ടത്","If money is taken: do this at once","Four numbered shaded tiles, max 2 visible: 1 '1930' (big, push-in), 2 a bank building 'ബാങ്കിനെ അറിയിക്കൂ', 3 a folder with screenshots 'തെളിവ്', 4 a receipt 'പരാതി നമ്പർ'.",[
("ഇനി ഏറ്റവും പ്രധാനം. പണം പോയാൽ ഉടനെ ഈ നാല് കാര്യങ്ങൾ ചെയ്യൂ.","Now the most important part. If money is taken, do these four things at once."),
("ഒന്ന്: ഒന്ന് ഒമ്പത് മൂന്ന് പൂജ്യം എന്ന നമ്പറിൽ വിളിക്കൂ. അല്ലെങ്കിൽ സൈബർ ക്രൈം പോർട്ടലിൽ പരാതി കൊടുക്കൂ.","One: call one nine three zero, or file a complaint on the cybercrime portal."),
("രണ്ട്: നിങ്ങളുടെ ബാങ്കിനെയും അറിയിക്കൂ. രണ്ടും വേണം. ഒന്ന് മാത്രം ചെയ്താൽ നഷ്ടപരിഹാരം കിട്ടില്ല.","Two: tell your bank as well. You need both. With only one of them you cannot get the compensation."),
("മൂന്ന്: സ്ക്രീൻഷോട്ട്, മെസേജ്, ഫോൺ നമ്പർ, ഇടപാട് നമ്പർ. ഒന്നും ഡിലീറ്റ് ചെയ്യരുത്.","Three: keep the screenshots, messages, phone numbers and transaction numbers. Delete nothing."),
("നാല്: രണ്ടിടത്തെയും പരാതി നമ്പർ എഴുതി സൂക്ഷിക്കൂ.","Four: write down the complaint number from both."),
("പണം തിരികെ വാങ്ങിത്തരാം എന്ന് പറഞ്ഞ് പിന്നീട് വരുന്ന കോളുകളും തട്ടിപ്പാകാം. വീണ്ടും പണം കൊടുക്കരുത്.","Later calls offering to get your money back can be a scam too. Do not pay again."),
]),
("S15","ജനുവരി 1-ന് മുമ്പ് ചെയ്യാവുന്നത്","What to do before 1 January","Host ticks four boxes on a shaded clipboard, max 2 visible: phone number, email, app alerts, weekly check.",[
("ഇന്ന് തന്നെ അഞ്ച് മിനിറ്റ് മാറ്റിവെക്കൂ.","Set aside five minutes today."),
("ബാങ്കിൽ കൊടുത്ത മൊബൈൽ നമ്പർ ഇപ്പോഴും നിങ്ങളുടേതാണോ എന്ന് നോക്കൂ. ഇമെയിലും ചേർക്കൂ.","Check that the mobile number your bank has is still yours, and add your email."),
("ബാങ്ക് ആപ്പിലെ അറിയിപ്പുകൾ ഓൺ ആക്കൂ. ആഴ്ചയിൽ ഒരിക്കൽ സ്റ്റേറ്റ്മെന്റ് നോക്കൂ. അപ്പോൾ ചെറിയ തുകയും കണ്ണിൽപ്പെടും.","Switch on alerts in the bank app and look at your statement once a week, so small amounts do not slip past."),
("വീട്ടിലെ അച്ഛനമ്മമാർക്ക് ഒരു കാര്യം പറഞ്ഞുകൊടുക്കൂ: ബാങ്കോ പൊലീസോ ഒരിക്കലും ഫോണിൽ ഒ ടി പി ചോദിക്കില്ല.","And tell your parents one thing: a bank or the police will never ask for an OTP on the phone."),
("ബാങ്കിന്റെ മറുപടി തൃപ്തികരമല്ലെങ്കിലോ, സമയത്തിനുള്ളിൽ മറുപടി കിട്ടിയില്ലെങ്കിലോ, റിസർവ് ബാങ്കിന്റെ ഓംബുഡ്സ്മാന് സൗജന്യമായി പരാതി കൊടുക്കാം.","If the bank's answer does not satisfy you, or it does not reply in time, you can complain to the Reserve Bank's Ombudsman for free."),
]),
("S16","അപ്പോൾ ഉത്തരം?","So, what is the answer?","Three big recap tiles, one at a time: '85% · ₹25,000 വരെ', '5 ദിവസം', '1930 + ബാങ്ക്'. Slow push-in on the last.",[
("അപ്പോൾ ചോദ്യത്തിന്റെ ഉത്തരം: ഒ ടി പി കൊടുത്തുപോയാലും, ജനുവരി ഒന്ന് മുതൽ ചെറിയ നഷ്ടങ്ങൾക്ക് പണം കിട്ടാൻ വഴിയുണ്ട്.","So the answer: even if you shared the OTP, from the first of January there is a way to get money back on smaller losses."),
("പരമാവധി ഇരുപത്തയ്യായിരം. അഞ്ച് ദിവസത്തിനുള്ളിൽ. ജീവിതത്തിൽ ഒരിക്കൽ മാത്രം.","At most twenty-five thousand rupees, within five days, once in a lifetime."),
("ഓർക്കേണ്ടത് ഒരു നമ്പർ: ഒന്ന് ഒമ്പത് മൂന്ന് പൂജ്യം. പിന്നെ നിങ്ങളുടെ ബാങ്കും.","Remember one number: one nine three zero. And then your bank."),
("ഇത് അറിവിന് വേണ്ടി മാത്രമുള്ള വിവരമാണ്, നിയമോപദേശമല്ല.","This is for information only, not legal advice."),
]),
("S17","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","End card, hold ≥ 12 s after the narration: big 'SUBSCRIBE ചെയ്യൂ' button, bell, 'Instagram: @calcsouq', 'calcsouq.com'. Right half calm for the end-screen tile.",[
("നിങ്ങൾക്കോ വീട്ടിലെ ആർക്കെങ്കിലുമോ ഇങ്ങനെ ഒരു കോൾ വന്നിട്ടുണ്ടോ? എന്താണ് അവർ പറഞ്ഞത്? കമന്റിൽ എഴുതൂ, മറ്റുള്ളവർക്ക് അതൊരു മുന്നറിയിപ്പാകും.","Have you or anyone at home had a call like this? What did they say? Write it in the comments; it will warn others."),
("ഇതുപോലെ വ്യത്യസ്തമായ വിവരങ്ങൾക്കും പുതിയ അപ്ഡേറ്റുകൾക്കും ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","For more varied information and new updates, subscribe to this channel and press the bell icon."),
("ഇൻസ്റ്റാഗ്രാമിൽ കാൽക്സൂക്ക് പേജും ഫോളോ ചെയ്യൂ. ഈ വീഡിയോ വീട്ടിലെ മുതിർന്നവർക്ക് ഷെയർ ചെയ്യൂ. അടുത്ത വീഡിയോയിൽ കാണാം.","Follow the CalcSouq page on Instagram too, share this video with the older people at home, and see you in the next one."),
]),
]
CPS = 7312/487.84   # characters per second measured on the 23 Nov Malayalam video
BROLL = {"S2":4.5,"S5":3.5,"S8":3.5,"S13":3.5}
json.dump({s[0]:s[4] for s in S}, open(H+"/scenes.json","w"), ensure_ascii=False, indent=1)
n = {s[0]:sum(len(m)+1 for m,_ in s[4]) for s in S}; tot = sum(n.values()); t=0; ch=[]
for s in S:
    b=BROLL.get(s[0],0); st = t if s[0]=="S1" else t+b
    ch.append(f"{int(st//60)}:{int(st%60):02d} {s[1]} · {s[2]}"); t += b+n[s[0]]/CPS+.7
est = t+12
md = [f"# Script: fraud took your money, will you get it back? RBI rules from 1 January 2027 (Malayalam)\n\n{tot} narration characters, {len(S)} scenes, about {tot/CPS/60:.1f} min of narration (estimated from the 23 Nov video's pace); about {est/60:.1f} min with 4 B-roll clips and a 12 s end card.\nNumbers: calc.py (output in calc_output.txt). Sources: sources.md. Narration with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\nHost: the CalcSouq animated character explains (CONTENT_STRATEGY.md, 12 Dec).\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m,e in s[4]]
md.append(f"""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, shortest length, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no text, no numbers, no logos, no brands.
1. After S1 (4.5 s): a plain smartphone lying on a dark reflective table, gold coins sliding out of its glowing blank screen and off the table edge, slow push-in.
2. Before S5 (3.5 s): three closed wooden doors in a dim corridor, warm light under the middle one, slow dolly forward.
3. Before S8 (3.5 s): an open steel vault with gold coins and plain stacked bundles, light sweeping across, slow orbit.
4. Before S13 (3.5 s): a brass stopwatch on dark glass beside a trail of gold coins leading into shadow, slow slide.

## To finish (once credits are back, 25 Dec 00:23 Dubai)
1. Check credits: narration {tot} characters + 1,000 spare + B-roll estimate. Re-check that the start date is still 1 January 2027 and look for newer bank SMS notices.
2. Generate one take per scene (Mahendran J, Unkn6jPAqw7ltVslVduh, eleven_v3, ml, generations_count 1); save durations in audio.json; check one scene with eleven_scribe_v1. Check that "1930" is read digit by digit.
3. Copy build/yt_long_gold_ml.py to build/yt_long_fraud_ml.py, point it at this folder and draw the scenes as described above.
4. Music: Paulson said on 12 Dec not to reuse a track across videos, so make a new bed (about 900 credits for 2 min) or use none; the stock bed 1F1uylCu8eYwoCFakNud is the fallback in the task prompt.
5. Make captions-en.srt and captions-ml.srt from real durations (shifted by B-roll) and replace the estimated chapters in upload.md.
6. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md","w").write("\n".join(md)); open(H+"/chapters_est.txt","w").write("\n".join(ch)); print(n, tot, "est min", round(est/60,2)); print("\n".join(ch))
