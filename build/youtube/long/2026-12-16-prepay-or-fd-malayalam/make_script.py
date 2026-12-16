"""Writes scenes.json + script.md. Run: python3 make_script.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","₹5 ലക്ഷം: ലോണോ FD-യോ?","₹5 lakh: the loan or an FD?","₹5,00,000 in 3D gold numerals in the first 3 s, slow push-in. Two doors: house (loan) / safe (FD).",[
("നിങ്ങളുടെ കൈയിൽ അഞ്ച് ലക്ഷം രൂപയുണ്ട്. വീടിന്റെ ലോണും ബാക്കിയുണ്ട്.","You have five lakh rupees in hand, and a home loan still running."),
("ആ പണം ലോണിലേക്ക് അടയ്ക്കണോ, അതോ ബാങ്കിൽ എഫ് ഡി ഇടണോ?","Should that money go into the loan, or into a fixed deposit?"),
("ഒരേ അഞ്ച് ലക്ഷം. പക്ഷേ നമ്മുടെ ഉദാഹരണത്തിൽ, ഇരുപത് വർഷം കഴിയുമ്പോൾ രണ്ട് വഴികൾ തമ്മിലുള്ള വ്യത്യാസം ആറര ലക്ഷത്തിലധികം രൂപ.","The same five lakh. Yet in our example, after twenty years, the two paths end more than six and a half lakh rupees apart."),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, ഏത് വഴിയാണ് ലാഭമെന്നും, ലാഭം നോക്കാതെ എഫ് ഡി തന്നെ വേണ്ടത് എപ്പോഴാണെന്നും നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know which path pays more, and when you need the FD anyway."),
]),
("S2","എന്തുകൊണ്ട് ഇപ്പോൾ?","Why now? The repo rate is 6%","Staircase of three shaded steps: 5.25% → 5.50% (7 Oct) → 6.00% (4 Dec). EMI chip +₹941.",[
("ഈ ചോദ്യം ഇപ്പോൾ പ്രധാനമാകാൻ ഒരു കാരണമുണ്ട്.","There is a reason this question matters now."),
("രണ്ടായിരത്തി ഇരുപത്തിയാറ് ഡിസംബർ നാലിന്, റിസർവ് ബാങ്ക് റിപ്പോ നിരക്ക് അര ശതമാനം കൂട്ടി ആറ് ശതമാനമാക്കി.","On the fourth of December 2026, the Reserve Bank raised the repo rate by half a percent, to six percent."),
("ഒക്ടോബറിൽ കാൽ ശതമാനം കൂട്ടിയതിന് പിന്നാലെയാണിത്.","That came after a quarter-point rise in October."),
("പിന്നാലെ പല ബാങ്കുകളും ലോൺ നിരക്കും കൂട്ടി. കാനറ ബാങ്കിന്റെ റിപ്പോ ലിങ്ക്ഡ് നിരക്ക് എട്ടേകാലിൽ നിന്ന് എട്ടേമുക്കാൽ ശതമാനമായി.","Many banks then raised loan rates. Canara Bank's repo-linked rate went from eight and a quarter to eight and three quarters percent."),
("മുപ്പത് ലക്ഷം രൂപ, ഇരുപത് വർഷം ബാക്കിയുള്ള ലോണിൽ, പലിശ എട്ടിൽ നിന്ന് എട്ടരയായാൽ, മാസം തൊള്ളായിരത്തി നാൽപ്പത്തിയൊന്ന് രൂപ കൂടും.","On a thirty lakh loan with twenty years left, going from eight to eight and a half percent adds nine hundred and forty-one rupees a month."),
]),
("S3","EMI എങ്ങോട്ടാണ് പോകുന്നത്?","Where does your EMI go?","A ₹26,035 coin stack splits: red pile ₹21,250 interest, small green pile ₹4,785 loan.",[
("ആദ്യം ഒരു രഹസ്യം. നിങ്ങൾ അടയ്ക്കുന്ന ഇ എം ഐ എങ്ങോട്ടാണ് പോകുന്നത്?","First, a secret. Where does the EMI you pay actually go?"),
("മുപ്പത് ലക്ഷം രൂപ, എട്ടര ശതമാനം പലിശ, ഇരുപത് വർഷം. ഇ എം ഐ ഇരുപത്തിയാറായിരത്തി മുപ്പത്തിയഞ്ച് രൂപ.","Thirty lakh rupees, eight and a half percent, twenty years. The EMI is twenty-six thousand and thirty-five rupees."),
("ആദ്യ മാസം അതിൽ ഇരുപത്തിയൊന്നായിരത്തി ഇരുനൂറ്റി അമ്പത് രൂപയും പലിശയാണ്.","In the first month, twenty-one thousand two hundred and fifty of that is interest."),
("ലോൺ കുറയുന്നത് വെറും നാലായിരത്തി എഴുനൂറ്റി എൺപത്തിയഞ്ച് രൂപ മാത്രം.","The loan itself shrinks by only four thousand seven hundred and eighty-five rupees."),
("ഇങ്ങനെ ഇരുപത് വർഷം അടച്ചാൽ മൊത്തം പലിശ മുപ്പത്തിരണ്ട് ലക്ഷത്തി നാൽപ്പത്തിയെട്ടായിരം രൂപ. എടുത്ത ലോണിനേക്കാൾ കൂടുതൽ.","Pay like this for twenty years and the total interest is thirty-two lakh forty-eight thousand rupees. That is more than the loan itself."),
]),
("S4","വഴി 1: ₹5 ലക്ഷം ലോണിലേക്ക്","Path 1: ₹5 lakh into the loan","Loan block (3D slab) loses a chunk; 20-year road shortens, 6.5 years fade out. Reveal: ₹15.43 lakh.",[
("ഇനി ആദ്യത്തെ വഴി. അഞ്ച് ലക്ഷം രൂപ ഇന്ന് തന്നെ ലോണിലേക്ക് അടയ്ക്കുന്നു. ഇ എം ഐ പഴയതുപോലെ തുടരുന്നു.","Now the first path. You pay five lakh into the loan today, and keep the same EMI."),
("ഈ അഞ്ച് ലക്ഷം നേരെ പോകുന്നത് ലോണിന്റെ മുതലിലേക്കാണ്. അതിന് ഇനി ഒരിക്കലും പലിശ കൊടുക്കേണ്ട.","All five lakh goes straight to the principal. You never pay interest on it again."),
("ഇരുപത് വർഷത്തെ ലോൺ പതിമൂന്നര വർഷം കൊണ്ട് തീരും. ആറര വർഷം നേരത്തെ.","The twenty-year loan ends in thirteen and a half years. Six and a half years early."),
("പലിശയിൽ ലാഭം ഏകദേശം പതിനഞ്ച് ലക്ഷത്തി നാൽപ്പത്തിമൂവായിരം രൂപ.","The interest saved is about fifteen lakh forty-three thousand rupees."),
("അമ്പതാം വയസ്സിൽ ലോൺ തീരേണ്ടിയിരുന്ന ഒരാൾക്ക്, നാൽപ്പത്തിമൂന്നര വയസ്സിൽ തീരും.","Someone due to finish at fifty would finish at forty-three and a half."),
]),
("S5","ബാങ്കിനോട് പറയേണ്ട ഒരു വാചകം","One sentence to tell your bank","Split screen: SAME EMI −6.5 years / ₹15.43 lakh vs LOWER EMI −₹4,339 a month / ₹5.41 lakh.",[
("പക്ഷേ ഇവിടെ ഒരു കാര്യം ശ്രദ്ധിക്കണം. മുൻകൂർ അടച്ചാൽ രണ്ട് കാര്യങ്ങളിൽ ഒന്ന് സംഭവിക്കും.","But be careful here. When you prepay, one of two things can happen."),
("ഒന്ന്, ഇ എം ഐ അതേപടി, ലോൺ നേരത്തെ തീരും. രണ്ട്, കാലാവധി അതേപടി, ഇ എം ഐ കുറയും.","One, the EMI stays and the loan ends early. Two, the term stays and the EMI falls."),
("രണ്ടാമത്തെ വഴിയിൽ ഇ എം ഐ മാസം നാലായിരത്തി മുന്നൂറ്റി മുപ്പത്തിയൊമ്പത് രൂപ കുറയും. കേൾക്കാൻ സുഖമുണ്ട്.","On the second, the EMI falls by four thousand three hundred and thirty-nine rupees a month. That sounds nice."),
("പക്ഷേ പലിശയിലെ ലാഭം പതിനഞ്ച് ലക്ഷത്തിന് പകരം അഞ്ച് ലക്ഷത്തി നാൽപ്പത്തിയൊന്നായിരം മാത്രം.","But the interest saved is only five lakh forty-one thousand, instead of fifteen lakh."),
("മാസച്ചെലവ് താങ്ങാൻ ബുദ്ധിമുട്ടുണ്ടെങ്കിൽ ഇ എം ഐ കുറയ്ക്കാം. അല്ലെങ്കിൽ ബാങ്കിൽ എഴുതിക്കൊടുക്കുക: ഇ എം ഐ മാറ്റേണ്ട, കാലാവധി കുറച്ചാൽ മതി.","If the monthly budget is tight, lowering the EMI can help. If not, tell the bank in writing: keep my EMI, cut my term."),
]),
("S6","വഴി 2: ₹5 ലക്ഷം FD-യിൽ","Path 2: ₹5 lakh in an FD","Safe opens; two glass jars fill: FD earns ₹33,826, loan charges ₹44,195. Gap ₹10,369.",[
("ഇനി രണ്ടാമത്തെ വഴി. അതേ അഞ്ച് ലക്ഷം എഫ് ഡിയിൽ ഇടുന്നു.","Now the second path. The same five lakh goes into a fixed deposit."),
("റിപ്പോ കൂടിയ ശേഷം ചില ബാങ്കുകൾ എഫ് ഡി പലിശയും കൂട്ടി. കാനറ ബാങ്കിൽ ഒരു വർഷത്തേക്ക് ആറ് ദശാംശം ആറ് ശതമാനമായി.","After the repo rise, some banks raised FD rates too. Canara Bank's one-year rate went to six point six percent."),
("ആറ് ദശാംശം ആറ് ശതമാനത്തിൽ, അഞ്ച് ലക്ഷത്തിന് ഒരു വർഷം കിട്ടുന്നത് മുപ്പത്തിമൂവായിരത്തി എണ്ണൂറ്റി ഇരുപത്തിയാറ് രൂപ.","At six point six percent, five lakh earns thirty-three thousand eight hundred and twenty-six rupees in a year."),
("പക്ഷേ അതേ അഞ്ച് ലക്ഷത്തിന്, നിങ്ങളുടെ ലോൺ ഒരു വർഷം ഈടാക്കുന്നത് നാൽപ്പത്തിനാലായിരത്തി നൂറ്റി തൊണ്ണൂറ്റിയഞ്ച് രൂപ.","But on that same five lakh, your loan charges you forty-four thousand one hundred and ninety-five rupees a year."),
("ഒരു കൈയിൽ പലിശ വാങ്ങുന്നു. മറ്റേ കൈയിൽ അതിനേക്കാൾ കൂടുതൽ കൊടുക്കുന്നു. വർഷം പതിനായിരത്തിലധികം രൂപയുടെ നഷ്ടം.","One hand collects interest. The other pays out more. That is a loss of over ten thousand rupees a year."),
("ഇതിൽ അത്ഭുതമില്ല. ബാങ്ക് നമ്മളിൽ നിന്ന് കുറഞ്ഞ പലിശയ്ക്ക് പണം വാങ്ങി, കൂടിയ പലിശയ്ക്ക് ലോൺ കൊടുക്കുന്നു. ആ വ്യത്യാസമാണ് ബാങ്കിന്റെ വരുമാനം.","No surprise there. A bank takes our money at a low rate and lends it at a higher one. The gap is how the bank earns."),
]),
("S7","നികുതി മറക്കരുത്","Don't forget the tax","FD jar leaks: 6.60% → 5.23% after 20% tax + cess. Old-regime note as a second card.",[
("ഇനി പലരും മറക്കുന്ന ഒരു കാര്യം: നികുതി.","Now something many people forget: tax."),
("എഫ് ഡി പലിശ നിങ്ങളുടെ വരുമാനമായി കണക്കാക്കും. ഇരുപത് ശതമാനം സ്ലാബിലുള്ള ഒരാൾക്ക്, ആറ് ദശാംശം ആറ് ശതമാനം, സെസ്സും കഴിഞ്ഞ് ഏകദേശം അഞ്ചേകാൽ ശതമാനമാകും.","FD interest counts as your income. For someone in the twenty percent slab, six point six percent becomes about five and a quarter after tax and cess."),
("എന്നാൽ ലോണിൽ ലാഭിക്കുന്ന പലിശയ്ക്ക് നികുതിയില്ല. കാരണം അത് വരുമാനമല്ല, ഒഴിവാക്കിയ ചെലവാണ്.","But there is no tax on loan interest you save, because it is not income. It is a cost you avoided."),
("ഒരു മറുവശമുണ്ട്. പഴയ നികുതി രീതി തിരഞ്ഞെടുത്തവർക്ക്, സ്വന്തമായി താമസിക്കുന്ന വീടിന്റെ ലോൺ പലിശയിൽ വർഷം രണ്ട് ലക്ഷം വരെ കിഴിവുണ്ട്.","There is another side. Under the old tax regime, people get a deduction of up to two lakh a year on interest for the home they live in."),
("അവർക്ക് ലോണിന്റെ യഥാർത്ഥ ചെലവ് കുറവാകാം. പുതിയ രീതിയിൽ ഈ കിഴിവില്ല.","For them, the loan's real cost can be lower. The new regime does not give this deduction."),
]),
("S8","20 വർഷത്തെ മത്സരം","A fair 20-year race","Two 3D bars grow year by year on a perspective floor: ₹25.24 lakh vs ₹18.52 lakh. Gap chip ₹6.73 lakh.",[
("ഇനി ന്യായമായ ഒരു മത്സരം നടത്താം. രണ്ട് കൂട്ടുകാർ. രണ്ടുപേർക്കും ഒരേ ലോൺ, ഒരേ അഞ്ച് ലക്ഷം.","Now let's run a fair race. Two friends, the same loan, the same five lakh."),
("ഒന്നാമൻ ലോണിലേക്ക് അടച്ചു. പതിമൂന്നര വർഷം കഴിഞ്ഞ് ലോൺ തീർന്നപ്പോൾ, പഴയ ഇ എം ഐ തുക മാസം തോറും ബാങ്കിൽ നിക്ഷേപിച്ചു.","The first paid down the loan. When it ended after thirteen and a half years, he saved the old EMI amount in the bank every month."),
("രണ്ടാമൻ അഞ്ച് ലക്ഷം എഫ് ഡിയിൽ ഇട്ടു, ഓരോ തവണയും പുതുക്കി. ലോൺ ഇരുപത് വർഷം മുഴുവൻ അടച്ചു.","The second put five lakh in an FD and kept renewing it. He paid the loan for the full twenty years."),
("ഇരുപത് വർഷം കഴിഞ്ഞപ്പോൾ രണ്ടുപേർക്കും ലോൺ ഇല്ല. ഒന്നാമന്റെ കൈയിൽ ഇരുപത്തിയഞ്ച് ലക്ഷത്തി ഇരുപത്തിനാലായിരം രൂപ. രണ്ടാമന്റെ കൈയിൽ പതിനെട്ട് ലക്ഷത്തി അമ്പത്തിരണ്ടായിരം.","After twenty years neither has a loan. The first has twenty-five lakh twenty-four thousand rupees. The second has eighteen lakh fifty-two thousand."),
("നിക്ഷേപത്തിന് ആറ് ദശാംശം ആറ് ശതമാനവും ലോണിന് എട്ടര ശതമാനവും മാറാതെ നിൽക്കുമെന്ന് കരുതി, നികുതി കൂട്ടാതെയുള്ള കണക്കാണിത്. യഥാർത്ഥ നിരക്കുകൾ മാറും.","This assumes six point six percent on savings and eight and a half on the loan throughout, before tax. Real rates will change."),
]),
("S9","FD ജയിക്കുന്നത് എപ്പോൾ?","When does the FD win?","Balance scale: loan 8.5% vs FD rate slider moving 6.6 → 7.75 → 8.5 (level). ₹5 lakh insurance shield.",[
("അപ്പോൾ എഫ് ഡി ഒരിക്കലും ജയിക്കില്ലേ? ജയിക്കാം.","So can the FD never win? It can."),
("നിയമം ലളിതമാണ്. നികുതി കഴിഞ്ഞ് കിട്ടുന്ന പലിശ, ലോൺ പലിശയേക്കാൾ കൂടുതലാണെങ്കിൽ എഫ് ഡി ലാഭം.","The rule is simple. If what you earn after tax beats your loan rate, the FD wins."),
("ഫെഡറൽ ബാങ്ക് മുതിർന്ന പൗരന്മാർക്ക് ഏഴേമുക്കാൽ ശതമാനം വരെ നൽകുന്നു. എന്നാലും എട്ടര ശതമാനം ലോണിനേക്കാൾ താഴെ.","Federal Bank pays senior citizens up to seven and three quarters percent. That is still below an eight and a half percent loan."),
("ചില സ്മോൾ ഫിനാൻസ് ബാങ്കുകൾ മുതിർന്നവർക്ക് എട്ടര ശതമാനമോ അതിലധികമോ നൽകുന്നുണ്ട്. അവിടെ, നികുതിയില്ലാത്തവർക്ക് രണ്ട് വഴിയും ഏകദേശം തുല്യമാകാം.","Some small finance banks pay seniors eight and a half percent or a little more. There, for someone who pays no tax, the two paths can come out about even."),
("എഫ് ഡിക്ക് ഏഴര ശതമാനം കിട്ടിയാലോ? നമ്മുടെ ഇരുപത് വർഷത്തെ മത്സരത്തിലെ വ്യത്യാസം ആറര ലക്ഷത്തിൽ നിന്ന് നാല് ലക്ഷത്തിന് താഴെയാകും. എന്നാലും മുന്നിൽ ലോൺ അടച്ചയാൾ തന്നെ.","What if the FD pays seven and a half? The gap in our twenty-year race shrinks from over six and a half lakh to under four lakh. The one who prepaid is still ahead."),
("നിങ്ങളുടെ ലോൺ പലിശ വളരെ കുറവാണെങ്കിൽ, ഉത്തരം മാറാം.","If your own loan rate is very low, the answer can change."),
("എവിടെ നിക്ഷേപിച്ചാലും ഒരു കാര്യം ഓർക്കുക: ഒരു ബാങ്കിൽ ഒരാൾക്ക് മുതലും പലിശയും ചേർത്ത് അഞ്ച് ലക്ഷം രൂപ വരെയാണ് ഇൻഷുറൻസ്.","Wherever you deposit, remember: insurance covers up to five lakh rupees per person per bank, interest included."),
]),
("S10","ആദ്യം ഈ കുട വാങ്ങൂ","First, buy this umbrella","Parallax rain over a house; a gold umbrella opens labelled 'emergency fund'. Coins go in one way only.",[
("ഇനി ഏറ്റവും പ്രധാനപ്പെട്ട മുന്നറിയിപ്പ്. ലാഭം മാത്രം നോക്കി, കൈയിലുള്ള മുഴുവൻ പണവും ലോണിൽ അടയ്ക്കരുത്.","Now the most important warning. Don't put every rupee you have into the loan just because it pays more."),
("ലോണിൽ അടച്ച പണം എളുപ്പത്തിൽ തിരിച്ചെടുക്കാൻ പറ്റില്ല. എഫ് ഡി ആണെങ്കിൽ, ചെറിയ പിഴയോടെ ആവശ്യത്തിന് എടുക്കാം.","Money paid into a loan is hard to take back. An FD can usually be broken when needed, for a small penalty."),
("നാളെ ഒരു ആശുപത്രി ചെലവ് വന്നാലോ? ജോലി പോയാലോ? അപ്പോൾ വലിയ പലിശയ്ക്ക് കടം വാങ്ങേണ്ടി വരും.","What if there is a hospital bill tomorrow? What if a job is lost? You could end up borrowing at a much higher rate."),
("അതുകൊണ്ട് പൊതുവെ പറയുന്ന രീതി ഇതാണ്: ആറ് മാസത്തെ വീട്ടുചെലവും ഇ എം ഐയും ആദ്യം മാറ്റിവെക്കുക.","So a common rule of thumb is this: first set aside six months of household costs and EMIs."),
("ഉദാഹരണത്തിന് മാസം അമ്പതിനായിരം വേണമെങ്കിൽ, മൂന്ന് ലക്ഷം എഫ് ഡിയിൽ. ബാക്കി രണ്ട് ലക്ഷം ലോണിലേക്ക്.","For example, if you need fifty thousand a month, keep three lakh in an FD, and the other two lakh can go to the loan."),
("ആ രണ്ട് ലക്ഷം മാത്രം അടച്ചാലും, ലോൺ മൂന്ന് വർഷം നേരത്തെ തീരും. പലിശയിൽ ലാഭം ഏഴര ലക്ഷത്തിലധികം. സുരക്ഷയും കിട്ടി, ലാഭവും കിട്ടി.","Even with just that two lakh, the loan ends three years early and saves over seven and a half lakh in interest. You get the safety and the saving."),
]),
("S11","വില കൂടിയ കടം ആദ്യം","The costliest debt first","Three debt blocks on a ladder sorted by rate; 14% block glows red, home loan at the bottom.",[
("ഒരു ചോദ്യം കൂടി. നിങ്ങൾക്ക് വേറെ കടമുണ്ടോ? പേഴ്സണൽ ലോണോ ക്രെഡിറ്റ് കാർഡ് കുടിശ്ശികയോ?","One more question. Do you have other debt? A personal loan, or a credit card balance?"),
("സാധാരണ ഹോം ലോണിനേക്കാൾ കൂടുതലാണ് അവയുടെ പലിശ.","Those usually cost more than a home loan."),
("ഒരു ലക്ഷം രൂപയ്ക്ക് പതിനാല് ശതമാനം പലിശയെങ്കിൽ, വർഷം പതിനാലായിരം രൂപ. എട്ടര ശതമാനമെങ്കിൽ എണ്ണായിരത്തി അഞ്ഞൂറ്.","On one lakh, fourteen percent is fourteen thousand rupees a year. Eight and a half percent is eight thousand five hundred."),
("അതുകൊണ്ട് എല്ലാ കടങ്ങളും എഴുതിവെക്കുക. പലിശ ഏറ്റവും കൂടിയത് ആദ്യം തീർക്കുക. ഹോം ലോൺ അവസാനം.","So write down all your debts. Clear the highest rate first. The home loan comes last."),
]),
("S12","ഇന്നോ, 10 വർഷം കഴിഞ്ഞോ?","Today, or ten years later?","Same ₹5 lakh coin dropped on a timeline at year 0 and year 10: ₹15.43 lakh vs ₹5.17 lakh. Then +₹2,000 chip.",[
("ലോൺ അടയ്ക്കാൻ തീരുമാനിച്ചാൽ, സമയം പ്രധാനമാണ്.","If you decide to prepay, timing matters."),
("അഞ്ച് ലക്ഷം ഇന്ന് അടച്ചാൽ ലാഭം പതിനഞ്ച് ലക്ഷത്തി നാൽപ്പത്തിമൂവായിരം. അതേ അഞ്ച് ലക്ഷം പത്ത് വർഷം കഴിഞ്ഞ് അടച്ചാൽ ലാഭം അഞ്ച് ലക്ഷത്തി പതിനേഴായിരം മാത്രം.","Pay five lakh today and you save fifteen lakh forty-three thousand. Pay the same five lakh ten years from now, and you save only five lakh seventeen thousand."),
("കാരണം, ലോണിന്റെ ആദ്യ വർഷങ്ങളിലാണ് പലിശ ഏറ്റവും കൂടുതൽ.","That is because interest is heaviest in the early years."),
("കൈയിൽ അഞ്ച് ലക്ഷം ഇല്ലേ? വിഷമിക്കേണ്ട. ഇ എം ഐക്കൊപ്പം മാസം രണ്ടായിരം രൂപ അധികം അടച്ചാലോ?","Don't have five lakh? Don't worry. What if you add two thousand rupees a month to your EMI?"),
("ലോൺ മൂന്ന് വർഷവും രണ്ട് മാസവും നേരത്തെ തീരും. ലാഭം ഏകദേശം ആറ് ലക്ഷത്തി പതിമൂവായിരം രൂപ.","The loan ends three years and two months early, saving about six lakh thirteen thousand rupees."),
]),
("S13","ഇപ്പോൾ ചെയ്യേണ്ട 4 കാര്യങ്ങൾ","Four things to do now","Checklist, one tick at a time (max 2 new items on screen), phone with the CalcSouq EMI calculator.",[
("ഇനി, ഇന്ന് തന്നെ ചെയ്യാവുന്ന നാല് കാര്യങ്ങൾ.","Here are four things you can do today."),
("ഒന്ന്: ബാങ്കിൽ ചോദിക്കുക. എന്റെ ഇപ്പോഴത്തെ പലിശ എത്ര? ബാക്കി തുക എത്ര? ഇനി എത്ര ഇ എം ഐ?","One: ask your bank. What is my rate now? How much is left? How many EMIs remain?"),
("രണ്ട്: ആറ് മാസത്തെ ചെലവിനുള്ള പണം മാറ്റിവെക്കുക.","Two: set aside six months of expenses."),
("മൂന്ന്: കൂടിയ പലിശയുള്ള കടം ആദ്യം തീർക്കുക.","Three: clear higher-interest debt first."),
("നാല്: ബാക്കി പണം ലോണിലേക്ക് അടയ്ക്കുകയാണെങ്കിൽ, കാലാവധി കുറയ്ക്കാൻ എഴുതിക്കൊടുത്ത് രസീത് വാങ്ങുക.","Four: if you put the rest into the loan, ask in writing for a shorter term and get a receipt."),
("വീടിനായി വ്യക്തികൾ എടുത്ത ഫ്ലോട്ടിംഗ് റേറ്റ് ലോണിൽ, മുൻകൂർ അടവിന് ബാങ്ക് പിഴ ഈടാക്കരുതെന്നാണ് റിസർവ് ബാങ്ക് നിയമം. ഫിക്സഡ് റേറ്റ് ലോണാണെങ്കിൽ ആദ്യം ചോദിക്കുക.","Under RBI rules, banks may not charge individuals a prepayment penalty on floating-rate home loans. If yours is fixed-rate, ask first."),
]),
("S14","അപ്പോൾ ഉത്തരം?","So, what is the answer?","Recap: the two doors from S1 return, one line per card, ₹6.73 lakh push-in.",[
("അപ്പോൾ നമ്മുടെ ചോദ്യത്തിന്റെ ഉത്തരം.","So, the answer to our question."),
("ലോൺ പലിശ എട്ടരയും എഫ് ഡി പലിശ ആറ് ദശാംശം ആറും ആണെങ്കിൽ, കണക്കിൽ ജയിക്കുന്നത് ലോൺ അടയ്ക്കുന്നതാണ്.","With the loan at eight and a half and the FD at six point six, paying down the loan wins on the numbers."),
("പക്ഷേ മനസ്സമാധാനത്തിന്, ആറ് മാസത്തെ പണം എഫ് ഡിയിൽ തന്നെ വേണം.","But for peace of mind, six months of money belongs in the FD."),
("അതായത്, ഒന്ന് മാത്രം തിരഞ്ഞെടുക്കേണ്ട. ആദ്യം സുരക്ഷ, പിന്നെ ലോൺ.","So you need not choose just one. Safety first, then the loan."),
("ഇത് പഠനത്തിന് വേണ്ടിയുള്ള വീഡിയോ ആണ്, സാമ്പത്തിക ഉപദേശമല്ല. നിങ്ങളുടെ സ്വന്തം കണക്ക് കാൽക്സൂക്ക് ഡോട്ട് കോമിലെ സൗജന്യ ഇ എം ഐ കാൽക്കുലേറ്ററിൽ നോക്കൂ.","This video is for education, not financial advice. Check your own numbers with the free EMI calculator on calcsouq.com."),
]),
("S15","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","End card per GROWTH_PLAN: SUBSCRIBE button, bell, Instagram @calcsouq, calcsouq.com; right half calm, hold 12 s or more.",[
("നിങ്ങളുടെ കൈയിൽ അഞ്ച് ലക്ഷം കിട്ടിയാൽ എന്ത് ചെയ്യും? ലോണോ, എഫ് ഡിയോ? കമന്റിൽ എഴുതൂ.","If you had five lakh, what would you do? Loan or FD? Write it in the comments."),
("ഇതുപോലെ പണത്തിന്റെ കാര്യങ്ങൾ ലളിതമായി അറിയാൻ ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","For more money topics made simple, subscribe to this channel and press the bell icon."),
("ഞങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം പേജ് കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ.","Follow our Instagram page, CalcSouq."),
("വീഡിയോ ഇഷ്ടപ്പെട്ടെങ്കിൽ, ഹോം ലോൺ ഉള്ള ഒരു കൂട്ടുകാരന് ഷെയർ ചെയ്യൂ. അടുത്ത വീഡിയോയിൽ കാണാം.","If you liked it, share it with a friend who has a home loan. See you in the next video."),
]),
]
json.dump({s[0]: [list(x) for x in s[4]] for s in S}, open(H+"/scenes.json","w"), ensure_ascii=False, indent=1)
n = {s[0]: sum(len(m) for m,_ in s[4])+len(s[4])-1 for s in S}; tot = sum(n.values())
CPS = 7312/487.84  # characters per second in the 23 Nov EMI video (same voice and model)
est = tot/CPS + .45*len(S); t = 0; ch = []
for s in S: ch.append(f"{int(t//60)}:{int(t%60):02d} {s[1]} · {s[2]}"); t += n[s[0]]/CPS + .45
md = [f"# Script: prepay the home loan or open an FD? (Malayalam)\n\n{tot} narration characters, 15 scenes, about {est/60:.1f} min of narration (estimated from the 23 Nov video's pace), plus B-roll and the end card.\nNumbers: calc.py. Sources: sources.md. Narration text with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m,e in s[4]]
md.append("""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, 4 s, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no text, no logos, no brands.
1. After S1: two heavy wooden doors side by side in a dark hall, warm gold light under one, cool blue light under the other, slow dolly in.
2. Before S4: a large stone block on a reflective dark floor, a glowing gold wedge splits a piece off, slow orbit.
3. Before S8: two glass columns filling with plain gold discs at different speeds on a reflective table, low angle, slow push-in.
4. Before S10: a tiled-roof house model in heavy rain at dusk, a large plain umbrella opens above it, slow crane up.

## To finish
1. Check credits, then re-check the repo rate, FD and loan rates in sources.md. The next RBI decision is 5 February 2027.
2. Generate one take per scene (Mahendran J, eleven_v3, ml); save the durations in audio.json.
3. Copy build/yt_long_gold_ml.py, point it at this folder, and draw the scenes as described above.
4. Music: CONTENT_STRATEGY.md (12 Dec) asks for a new track per video; the scheduled task names the stock bed 1F1uylCu8eYwoCFakNud. Stock costs no credits.
5. Create the .srt files from the real durations and replace the estimated chapters in upload.md.
6. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md","w").write("\n".join(md)); open(H+"/chapters_est.txt","w").write("\n".join(ch)); print(n, tot, est/60); print("\n".join(ch))
