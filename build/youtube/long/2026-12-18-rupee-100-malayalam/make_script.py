"""Writes scenes.json + script.md + chapters_est.txt. Run: python3 make_script.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","ഡോളറിന് ₹100 ആകുമോ?","Will a dollar cost ₹100?","'₹100?' in shaded 3D gold numerals in the first 3 s, slow push-in. A rupee coin and a plain dollar coin on a see-saw, parallax background.",[
("ഒരു ഡോളർ വാങ്ങാൻ നൂറ് രൂപ കൊടുക്കേണ്ടി വരുമോ?","Will one dollar soon cost a hundred rupees?"),
("ഈ വർഷം മേയിൽ രൂപ ഡോളറിന് തൊണ്ണൂറ്റിയേഴ് രൂപയോളം വരെ ഇടിഞ്ഞു. ഇന്ന് അത് തൊണ്ണൂറ്റിരണ്ട് രൂപയ്ക്കടുത്താണ്.","In May this year the rupee fell to almost ninety-seven to the dollar. Today it is close to ninety-two."),
("എന്നിട്ടും ചില ബാങ്കുകൾ പറയുന്നു, രണ്ടായിരത്തി ഇരുപത്തിയേഴിൽ ഡോളറിന് നൂറ് രൂപ ആകാമെന്ന്.","Yet some banks say a dollar could cost a hundred rupees in 2027."),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, രൂപയെ ചലിപ്പിക്കുന്നത് എന്താണെന്നും, വിദേശത്ത് നിന്ന് വരുന്ന പണം, സ്വർണം, പെട്രോൾ, പഠന ഫീസ് എന്നിവയിൽ എന്ത് മാറുമെന്നും, ഇപ്പോൾ എന്ത് ചെയ്യാമെന്നും നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know what moves the rupee, what changes for money from abroad, gold, petrol and study fees, and what you can do now."),
]),
("S2","ഇപ്പോൾ രൂപ എവിടെ?","Where is the rupee now?","Two shaded 3D bars with perspective: '~₹97 · May 2026 (lowest)' and '₹92.28 · 17 Dec'. Green chip '+4.8%' (rupee stronger).",[
("ഡിസംബർ പതിനേഴിന് ഒരു ഡോളറിന്റെ വില തൊണ്ണൂറ്റിരണ്ട് രൂപ ഇരുപത്തിയെട്ട് പൈസയായിരുന്നു.","On the seventeenth of December, one dollar cost ninety-two rupees and twenty-eight paise."),
("മേയിൽ ഇത് തൊണ്ണൂറ്റിയേഴ് രൂപയോളമായിരുന്നു. രൂപയുടെ എക്കാലത്തെയും ഏറ്റവും താഴ്ന്ന നില.","In May it was almost ninety-seven, the weakest the rupee has ever been."),
("ഒക്ടോബറിലും രൂപ ആ നിലയ്ക്കടുത്ത് വീണ്ടും എത്തി.","In October it came close to that level again."),
("അവിടെ നിന്ന് ഇപ്പോൾ ഏകദേശം അഞ്ച് ശതമാനം തിരിച്ചുകയറി.","Since then it has climbed back by about five percent."),
("അപ്പോൾ ചോദ്യം ഇതാണ്: ഈ തിരിച്ചുവരവ് നിലനിൽക്കുമോ, അതോ രൂപ നൂറിലേക്ക് പോകുമോ?","So the question is: will this recovery last, or will the rupee slide to a hundred?"),
]),
("S3","ഡോളറിന്റെ വില ആര് തീരുമാനിക്കുന്നു?","Who decides the price of a dollar?","A brass market scale. Left pan 'ഡോളർ വാങ്ങുന്നവർ · buyers' (barrel, graduation cap, plane); right pan 'ഡോളർ കൊണ്ടുവരുന്നവർ · sellers' (ship crate, share chart, envelope). Pans tip as each group is named.",[
("ഡോളറിന്റെ വിലയും ചന്തയിലെ മീനിന്റെ വില പോലെയാണ്.","The price of a dollar works like the price of fish at the market."),
("ഡോളർ വാങ്ങാൻ ആളുകൾ കൂടുമ്പോൾ അതിന്റെ വില കൂടും. അതായത് രൂപ ദുർബലമാകും.","When more people want dollars, the price goes up, which means the rupee gets weaker."),
("എണ്ണ ഇറക്കുമതി ചെയ്യുന്ന കമ്പനികൾ, വിദേശത്ത് പഠിക്കുന്ന വിദ്യാർത്ഥികൾ, യാത്രക്കാർ: ഇവരെല്ലാം ഡോളർ വാങ്ങുന്നു.","Oil importers, students abroad and travellers all buy dollars."),
("കയറ്റുമതിക്കാർ, ഇന്ത്യൻ ഓഹരികൾ വാങ്ങുന്ന വിദേശ നിക്ഷേപകർ, വിദേശത്ത് നിന്ന് വീട്ടിലേക്ക് പണം അയയ്ക്കുന്നവർ: ഇവർ ഡോളർ കൊണ്ടുവരുന്നു.","Exporters, foreign investors buying Indian shares, and people sending money home bring dollars in."),
("ഇടയ്ക്ക് റിസർവ് ബാങ്കും ഇടപെടും, കൈയിലുള്ള ഡോളർ വിറ്റ് വലിയ ചാട്ടങ്ങൾ തടയാൻ.","And now and then the Reserve Bank steps in, selling dollars from its reserves to stop sharp swings."),
]),
("S4","എന്തുകൊണ്ട് 97 വരെ വീണു?","Why did it fall to 97?","Three numbered cards, max 2 visible: 1 oil barrel '$110+'; 2 arrows of coins leaving 'foreign investors sold'; 3 a stronger plain dollar coin 'US rates up'. Then a vault meter '$699 bn reserves'.",[
("ഈ വർഷം രൂപയെ തള്ളിയിട്ടത് പ്രധാനമായും മൂന്ന് കാര്യങ്ങളാണ്.","Three main things pushed the rupee down this year."),
("ഒന്ന്: ഹോർമുസ് കടലിടുക്ക് അടഞ്ഞതോടെ എണ്ണവില ബാരലിന് നൂറ്റിപ്പത്ത് ഡോളറിന് മുകളിലെത്തി. ഇന്ത്യ എണ്ണ വാങ്ങുന്നത് ഡോളർ കൊടുത്താണ്.","One: with the Strait of Hormuz closed, oil rose above a hundred and ten dollars a barrel, and India pays for its oil in dollars."),
("രണ്ട്: വിദേശ നിക്ഷേപകർ ഇന്ത്യൻ ഓഹരികൾ വിറ്റ് ബില്യൺ കണക്കിന് ഡോളർ പുറത്തേക്ക് കൊണ്ടുപോയി.","Two: foreign investors sold Indian shares and took billions of dollars out."),
("മൂന്ന്: അമേരിക്കയിൽ പലിശ കൂടിയതോടെ ഡോളർ തന്നെ ശക്തമായി.","Three: higher US interest rates made the dollar itself stronger."),
("റിസർവ് ബാങ്ക് ഡോളർ വിറ്റ് രൂപയെ പിടിച്ചുനിർത്താൻ ശ്രമിച്ചു. കരുതൽ ശേഖരം ആഴ്ചകളായി കുറഞ്ഞ്, ഇപ്പോൾ ഏകദേശം അറുനൂറ്റി തൊണ്ണൂറ്റിയൊമ്പത് ബില്യൺ ഡോളറാണ്.","The Reserve Bank sold dollars to hold the rupee up. Its reserves have fallen for weeks and now stand at about six hundred and ninety-nine billion dollars."),
]),
("S5","പിന്നെ എങ്ങനെ 92-ലേക്ക്?","Then how did it get back to 92?","Shaded barrel with price ticker '$110+ → ~$84'. Coin stream flowing IN, chip '$16.7 bn · Nov'. A plain document with a green tick '14 Dec: interim trade deal talks concluded' (no flags, no logos).",[
("ഒക്ടോബർ അവസാനം മുതൽ കാര്യങ്ങൾ മാറി.","From late October, things turned."),
("എണ്ണവില ബാരലിന് നൂറ്റിപ്പത്ത് ഡോളറിന് മുകളിൽ നിന്ന്, ഡിസംബർ പകുതിയോടെ എൺപത്തിനാല് ഡോളറിനടുത്തേക്ക് താണു.","Oil fell from above a hundred and ten dollars a barrel to around eighty-four by mid-December."),
("വിദേശ നിക്ഷേപകർ തിരിച്ചെത്തി. നവംബറിൽ മാത്രം അവർ പതിനാറര ബില്യൺ ഡോളറിലധികം ഇന്ത്യയിലെ ഓഹരികളിലേക്ക് കൊണ്ടുവന്നു.","Foreign investors came back. In November alone they put more than sixteen and a half billion dollars into Indian shares."),
("ഡിസംബർ പതിനാലിന് ഇന്ത്യയും അമേരിക്കയും ഒരു ഇടക്കാല വ്യാപാര കരാറിന്റെ ചർച്ചകൾ ഏറെക്കുറെ പൂർത്തിയായെന്ന് പ്രഖ്യാപിച്ചു.","On the fourteenth of December, India and the US announced they had substantially concluded talks on an interim trade deal."),
("ഡോളർ കൂടുതൽ വന്നു, കുറച്ച് പുറത്തേക്ക് പോയി. അതോടെ രൂപ ശക്തമായി.","More dollars came in and fewer went out, so the rupee got stronger."),
]),
("S6","₹100 ആകുമോ? പ്രവചനങ്ങൾ","Will it hit ₹100? The forecasts","A ladder of shaded tiles: '₹98–100 · June 2027', '₹100+ · Dec 2027' (Axis Bank Research). Then a card '₹97 by Dec 2026?' crossed out next to '₹92.28 today'.",[
("ആക്സിസ് ബാങ്കിന്റെ റിസർച്ച് ടീം പറയുന്നത്, രണ്ടായിരത്തി ഇരുപത്തിയേഴ് ജൂണോടെ ഡോളറിന് തൊണ്ണൂറ്റിയെട്ട് മുതൽ നൂറ് രൂപ വരെ ആകാമെന്നാണ്.","Axis Bank's research team says a dollar could cost ninety-eight to a hundred rupees by June 2027."),
("രണ്ടായിരത്തി ഇരുപത്തിയേഴ് ഡിസംബറോടെ നൂറ് കടന്നേക്കാമെന്നും അവർ പറയുന്നു.","And that it could pass a hundred by December 2027."),
("അവരുടെ കാരണങ്ങൾ: ഓരോ മാസവും ഇന്ത്യയിൽ നിന്ന് പുറത്തേക്ക് പോകുന്ന പണം, കുറഞ്ഞ കരുതൽ ശേഖരം വീണ്ടും നിറയ്ക്കേണ്ടത്. ഒപ്പം, അമേരിക്കൻ കേന്ദ്ര ബാങ്ക് ഡിസംബർ ഒമ്പതിന് പലിശ കൂട്ടി, അടുത്ത വർഷം രണ്ട് തവണ കൂടി കൂട്ടുമെന്ന സൂചനയും നൽകി.","Their reasons: money leaving India every month, and reserves that need rebuilding. On top of that, the US central bank raised rates on the ninth of December and signalled two more rises next year."),
("പക്ഷേ ഒരു കാര്യം ഓർക്കുക. സെപ്റ്റംബറിൽ ഇതേ ബാങ്ക് പറഞ്ഞത്, ഈ ഡിസംബറിൽ രൂപ തൊണ്ണൂറ്റിയേഴിൽ ആയിരിക്കുമെന്നാണ്. ഇന്ന് അത് തൊണ്ണൂറ്റിരണ്ടിലാണ്.","But remember: in September the same bank expected the rupee at ninety-seven this December. Today it is at ninety-two."),
("അതായത്, നൂറ് സാധ്യമാണ്, പക്ഷേ ഉറപ്പല്ല. ആർക്കും കൃത്യമായി പറയാനാകില്ല.","So a hundred is possible, but not certain. Nobody can say for sure."),
]),
("S7","വിദേശത്ത് നിന്ന് വരുന്ന പണം","Money from abroad","Envelope '$500 a month' slides in; two shaded value tiles: '₹46,140 today' and '₹50,000 at ₹100'. Chip '+₹3,860 a month'. Then a smaller red chip '−₹2,345 vs May'.",[
("ഇനി നിങ്ങളുടെ പോക്കറ്റിലേക്ക് വരാം. ആദ്യം, വിദേശത്ത് നിന്ന് വീട്ടിലേക്ക് പണം വരുന്ന കുടുംബങ്ങൾ.","Now to your pocket. First, families who receive money from abroad."),
("മാസം അഞ്ഞൂറ് ഡോളർ വരുന്നു എന്ന് കരുതുക. ഇന്നത്തെ നിരക്കിൽ അത് നാൽപ്പത്തിയാറായിരത്തി നൂറ്റി നാൽപ്പത് രൂപ.","Say five hundred dollars arrive each month. At today's rate that is forty-six thousand one hundred and forty rupees."),
("ഡോളറിന് നൂറ് രൂപ ആയാൽ, അതേ അഞ്ഞൂറ് ഡോളറിന് അമ്പതിനായിരം രൂപ കിട്ടും. മാസം മൂവായിരത്തി എണ്ണൂറ്റി അറുപത് രൂപ കൂടുതൽ.","At a hundred rupees, the same five hundred dollars brings fifty thousand. That is three thousand eight hundred and sixty rupees more a month."),
("ദിർഹം, റിയാൽ പോലുള്ള കറൻസികൾ ഡോളറുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നതിനാൽ, അവയുടെ രൂപ നിരക്കും ഏകദേശം ഇതേ ശതമാനത്തിൽ മാറും.","Currencies such as the dirham and the riyal are pegged to the dollar, so their rupee rates move by about the same percentage."),
("പക്ഷേ മറുവശവും ഉണ്ട്. മേയിൽ നിന്ന് രൂപ ശക്തമായതോടെ, ഇതേ അഞ്ഞൂറ് ഡോളറിന് ഇപ്പോൾ മാസം രണ്ടായിരത്തി മുന്നൂറ്റി നാൽപ്പത്തിയഞ്ച് രൂപ കുറവാണ് കിട്ടുന്നത്.","But there is a flip side. Since the rupee strengthened from May, the same five hundred dollars now brings two thousand three hundred and forty-five rupees less a month."),
]),
("S8","സ്വർണവില","Gold","Shaded, reflective gold bars on a dark table with perspective. Tile '1 പവൻ ₹93,600 · 17 Dec'; push-in to '≈ ₹1,01,430 at ₹100/$' (+₹7,830). Footnote 'same world price · making charges and GST extra'.",[
("സ്വർണത്തിന്റെ ലോകവില ഡോളറിലാണ്. അതുകൊണ്ട് രൂപ വീഴുമ്പോൾ, ലോകവില മാറിയില്ലെങ്കിലും ഇവിടെ സ്വർണവില കൂടും.","Gold is priced in dollars worldwide. So when the rupee falls, gold here costs more even if the world price does not move."),
("ഡിസംബർ പതിനേഴിന് കേരളത്തിൽ ഒരു പവന് തൊണ്ണൂറ്റിമൂവായിരത്തി അറുനൂറ് രൂപയായിരുന്നു.","On the seventeenth of December, one pavan cost ninety-three thousand six hundred rupees in Kerala."),
("ലോകവില ഇതേപടി നിന്ന്, ഡോളർ നൂറ് രൂപ ആയാൽ, പവന് ഏകദേശം ഒരു ലക്ഷത്തി ആയിരത്തി നാനൂറ്റി മുപ്പത് രൂപ. ഏഴായിരത്തി എണ്ണൂറിലധികം രൂപ കൂടുതൽ.","If the world price stayed the same and the dollar hit a hundred rupees, a pavan would cost about one lakh one thousand four hundred and thirty rupees, more than seven thousand eight hundred extra."),
("തിരിച്ചും കണക്ക് ഇങ്ങനെ തന്നെ. രൂപ ഇപ്പോഴും തൊണ്ണൂറ്റിയേഴിൽ ആയിരുന്നെങ്കിൽ, ഇതേ ലോകവിലയിൽ പവന് ഏകദേശം തൊണ്ണൂറ്റിയെട്ടായിരത്തി മുന്നൂറ്റി അറുപത് രൂപ ആകുമായിരുന്നു.","It works the other way too. Had the rupee still been at ninety-seven, the same world price would mean about ninety-eight thousand three hundred and sixty rupees a pavan."),
("ഇത് ഏകദേശ കണക്കാണ്. പണിക്കൂലിയും ജി എസ് ടിയും വേറെ.","This is a rough calculation. Making charges and GST come on top."),
]),
("S9","പെട്രോളും എണ്ണയും","Petrol and oil","Barrel pours into a litre bottle: '$85 a barrel = ₹49.34 a litre of crude' → '₹53.46 at ₹100/$' (+₹4.13). Then a pump sign '₹115.49 · since 9 Oct' (Thiruvananthapuram).",[
("ഇന്ത്യ ആവശ്യമുള്ള എണ്ണയുടെ വലിയ പങ്കും ഇറക്കുമതി ചെയ്യുന്നു, ഡോളർ കൊടുത്ത്.","India imports most of the oil it uses, and pays in dollars."),
("ഒരു ബാരലിൽ ഏകദേശം നൂറ്റി അമ്പത്തൊമ്പത് ലിറ്റർ. ബാരലിന് എൺപത്തിയഞ്ച് ഡോളറാണെങ്കിൽ, ഇന്നത്തെ നിരക്കിൽ ഒരു ലിറ്റർ ക്രൂഡ് ഓയിലിന് നാൽപ്പത്തിയൊമ്പത് രൂപ മുപ്പത്തിനാല് പൈസ.","A barrel holds about a hundred and fifty-nine litres. At eighty-five dollars a barrel and today's rate, one litre of crude costs forty-nine rupees thirty-four paise."),
("ഡോളർ നൂറ് രൂപ ആയാൽ, എണ്ണവില മാറിയില്ലെങ്കിലും അത് അമ്പത്തിമൂന്ന് രൂപ നാൽപ്പത്തിയാറ് പൈസ. ലിറ്ററിന് നാല് രൂപയിലധികം കൂടുതൽ.","At a hundred rupees, with the same oil price, it becomes fifty-three rupees forty-six paise: more than four rupees a litre extra."),
("തിരുവനന്തപുരത്ത് പെട്രോൾ വില ഒക്ടോബർ ഒമ്പത് മുതൽ നൂറ്റിപ്പതിനഞ്ച് രൂപ നാൽപ്പത്തിയൊമ്പത് പൈസയിൽ മാറാതെ നിൽക്കുന്നു, എണ്ണവില കുറഞ്ഞിട്ടും.","In Thiruvananthapuram, petrol has stayed at a hundred and fifteen rupees forty-nine paise since the ninth of October, even though oil got cheaper."),
("എണ്ണക്കമ്പനികൾ ആദ്യം നഷ്ടം തിരിച്ചുപിടിക്കണമെന്നാണ് സർക്കാർ പറയുന്നത്. രൂപ വീണ്ടും വീണാൽ, അവരുടെ ചെലവ് വീണ്ടും കൂടും.","The government says the oil companies must first recover their losses. If the rupee weakens again, their costs rise again."),
]),
("S10","പഠനം, യാത്ര, ഫോൺ","Study, travel, gadgets","Graduation cap on a stack of plain notes: '$30,000 fee = ₹27.68 lakh' → '₹30 lakh at ₹100/$' (+₹2.32 lakh). Then icons: plane, phone, oil tin; rule card '₹1 up = ~1% dearer'.",[
("മക്കൾ വിദേശത്ത് പഠിക്കുന്ന കുടുംബങ്ങൾക്കാണ് ഏറ്റവും വലിയ ആഘാതം.","Families with children studying abroad feel it most."),
("വർഷം മുപ്പതിനായിരം ഡോളർ ഫീസ് എന്ന് കരുതുക. ഇന്ന് അത് ഇരുപത്തിയേഴ് ലക്ഷത്തി അറുപത്തിയെട്ടായിരത്തി നാനൂറ് രൂപ.","Take a fee of thirty thousand dollars a year. Today that is twenty-seven lakh sixty-eight thousand four hundred rupees."),
("ഡോളർ നൂറ് രൂപ ആയാൽ, കൃത്യം മുപ്പത് ലക്ഷം. ഒരു വർഷം മാത്രം രണ്ട് ലക്ഷത്തി മുപ്പത്തിയൊന്നായിരത്തി അറുനൂറ് രൂപ കൂടുതൽ.","At a hundred rupees, exactly thirty lakh: two lakh thirty-one thousand six hundred rupees more in a single year."),
("വിദേശയാത്ര, ഇറക്കുമതി ചെയ്യുന്ന ഫോൺ, ലാപ്ടോപ്പ് ഭാഗങ്ങൾ, ഭക്ഷ്യ എണ്ണ: ഡോളറിൽ വില നിശ്ചയിക്കുന്ന എല്ലാറ്റിനും ഇതേ കണക്ക് ബാധകമാണ്.","Foreign trips, imported phone and laptop parts, edible oil: the same maths applies to anything priced in dollars."),
("ഒരു എളുപ്പ നിയമം ഓർക്കുക: ഡോളറിന് ഒരു രൂപ കൂടുമ്പോൾ, ഡോളറിൽ വിലയുള്ള സാധനത്തിന് ഏകദേശം ഒരു ശതമാനം വില കൂടും.","An easy rule: every one-rupee rise in the dollar makes anything priced in dollars about one percent dearer."),
]),
("S11","ആർക്കാണ് ലാഭം?","Who gains?","A see-saw: left 'gain' (spice sack, fish crate, laptop, envelope), right 'pay more' (barrel, cap, plane). Then chip 'Inflation 6.17% · Nov'.",[
("രൂപ വീഴുന്നത് എല്ലാവർക്കും നഷ്ടമല്ല.","A falling rupee is not bad for everyone."),
("സുഗന്ധവ്യഞ്ജനങ്ങൾ, കടൽ വിഭവങ്ങൾ, സോഫ്റ്റ്വെയർ എന്നിവ കയറ്റുമതി ചെയ്യുന്നവർക്ക് ഓരോ ഡോളറിനും കൂടുതൽ രൂപ കിട്ടും.","Exporters of spices, seafood and software get more rupees for every dollar."),
("വിദേശത്ത് നിന്ന് പണം കിട്ടുന്ന കുടുംബങ്ങൾക്കും നേട്ടമാണ്, നമ്മൾ കണ്ടതുപോലെ.","So do families receiving money from abroad, as we saw."),
("പക്ഷേ ഇറക്കുമതി ചെലവ് കൂടുന്നത് വിലക്കയറ്റം കൂട്ടും. നവംബറിൽ തന്നെ വിലക്കയറ്റം ആറ് ദശാംശം ഒന്ന് ഏഴ് ശതമാനമാണ്.","But dearer imports push prices up, and inflation was already six point one seven percent in November."),
("അതായത്, കൂടുതൽ രൂപ കിട്ടിയാലും, അതുകൊണ്ട് വാങ്ങാവുന്നത് കുറഞ്ഞേക്കാം.","So even when more rupees come in, they may buy less."),
]),
("S12","ഇപ്പോൾ ചെയ്യാവുന്ന 4 കാര്യങ്ങൾ","Four things to do now","Four numbered shaded cards, two at a time, each held 3 s+: 'Don't wait for the perfect rate', 'Big dollar bill? Convert in parts', 'Compare the total: rate + fees', 'No buying on a forecast'. Then calcsouq.com/percentage-calculator.",[
("അപ്പോൾ ഇപ്പോൾ എന്ത് ചെയ്യാം? ഇത് പൊതുവായ വിവരം മാത്രമാണ്, സാമ്പത്തിക ഉപദേശമല്ല. നാല് കാര്യങ്ങൾ.","So what can you do now? This is general information, not financial advice. Four things."),
("ഒന്ന്: ഏറ്റവും നല്ല നിരക്കിനായി കാത്തിരുന്ന് ഊഹക്കളി കളിക്കരുത്. വലിയ ബാങ്കുകളുടെ പ്രവചനം പോലും ഈ വർഷം തെറ്റി.","One: don't play the guessing game of waiting for the perfect rate. Even big banks' forecasts missed this year."),
("രണ്ട്: ഫീസ് പോലെ വലിയ ഡോളർ ചെലവ് വരാനുണ്ടെങ്കിൽ, പല കുടുംബങ്ങളും ഒറ്റയടിക്ക് മാറ്റാതെ കുറച്ച് മാസങ്ങളിലായി ഭാഗങ്ങളായി മാറ്റുന്നു. അപ്പോൾ മുഴുവൻ തുകയും ഒരു മോശം ദിവസത്തെ നിരക്കിൽ പെടില്ല.","Two: if a big dollar bill such as a fee is coming, many families convert it in parts over a few months instead of all at once, so the whole sum is not stuck with one bad day's rate."),
("മൂന്ന്: പണം അയയ്ക്കുമ്പോഴും സ്വീകരിക്കുമ്പോഴും, നിരക്ക് മാത്രമല്ല, ഫീസും ചേർത്ത് ആകെ എത്ര രൂപ കിട്ടുമെന്ന് രണ്ടോ മൂന്നോ ബാങ്കുകളിലും ആപ്പുകളിലും താരതമ്യം ചെയ്യുക.","Three: when sending or receiving money, compare the total rupees you end up with, rate plus fees, across two or three banks and apps."),
("നാല്: ഒരു പ്രവചനം കേട്ട് മാത്രം ഡോളറോ സ്വർണമോ വാങ്ങിക്കൂട്ടരുത്. നിങ്ങളുടെ സ്വന്തം ആവശ്യവും സമയവും നോക്കി തീരുമാനിക്കുക.","Four: don't pile into dollars or gold just because of a forecast. Decide by your own needs and timing."),
("നിങ്ങളുടെ സ്വന്തം കണക്ക് നോക്കാൻ, കാൽക് സൂക്ക് ഡോട്ട് കോമിലെ സൗജന്യ പെർസന്റേജ് കാൽക്കുലേറ്റർ ഉപയോഗിക്കാം.","To check your own numbers, use the free percentage calculator at calc souq dot com."),
]),
("S13","അപ്പോൾ ഉത്തരം?","So, what is the answer?","Recap, max 2 lines at once: '₹100: possible, not certain', 'Watch: oil · foreign money · US rates', then big '₹1 = ~1%'.",[
("അപ്പോൾ, ഡോളറിന് നൂറ് രൂപ ആകുമോ?","So, will a dollar cost a hundred rupees?"),
("ചില ബാങ്കുകൾ രണ്ടായിരത്തി ഇരുപത്തിയേഴിൽ അങ്ങനെ പ്രതീക്ഷിക്കുന്നു. പക്ഷേ ഈ വർഷം തന്നെ രൂപ തൊണ്ണൂറ്റിയേഴിൽ നിന്ന് തൊണ്ണൂറ്റിരണ്ടിലേക്ക് തിരിച്ചുവന്നു, പ്രവചനങ്ങൾ തെറ്റി.","Some banks expect it in 2027. But this very year the rupee came back from ninety-seven to ninety-two, and the forecasts missed."),
("എണ്ണവില, വിദേശ നിക്ഷേപം, അമേരിക്കയിലെ പലിശ: ഈ മൂന്നും നോക്കിയാൽ രൂപ എങ്ങോട്ടാണെന്ന് ഒരു സൂചന കിട്ടും.","Oil prices, foreign investment and US interest rates: watch these three for a clue to where the rupee is heading."),
("ഓർക്കേണ്ട ഒറ്റ കണക്ക്: ഡോളറിന് ഒരു രൂപ മാറുമ്പോൾ, ഡോളറിൽ വിലയുള്ളതിനെല്ലാം ഏകദേശം ഒരു ശതമാനം മാറ്റം.","The one number to remember: every rupee the dollar moves changes the cost of anything priced in dollars by about one percent."),
]),
("S14","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","Comment question card, then the end card held 12 s+: big 'SUBSCRIBE ചെയ്യൂ' button, bell, 'Instagram: @calcsouq', 'calcsouq.com'; right half calm for the end-screen tile.",[
("നിങ്ങളുടെ ഊഹം എന്താണ്? രണ്ടായിരത്തി ഇരുപത്തിയേഴ് അവസാനം ഡോളറിന് എത്ര രൂപ? കമന്റിൽ എഴുതൂ.","What is your guess? How many rupees to the dollar at the end of 2027? Write it in the comments."),
("ഇതുപോലെയുള്ള പണത്തിന്റെ കണക്കുകൾ ലളിതമായി അറിയാൻ ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","To get money maths like this explained simply, subscribe to this channel and tap the bell."),
("ഞങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം പേജ് കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ. വീഡിയോ ഇഷ്ടപ്പെട്ടെങ്കിൽ ലൈക്ക് ചെയ്ത്, നാട്ടിലും വിദേശത്തുമുള്ള കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.","Follow our Instagram page, calcsouq. If you liked the video, like it and share it with friends at home and abroad."),
("അടുത്ത വീഡിയോയിൽ കാണാം.","See you in the next video."),
]),
]
json.dump({s[0]: [list(x) for x in s[4]] for s in S}, open(H+"/scenes.json","w"), ensure_ascii=False, indent=1)
n = {s[0]: sum(len(m) for m,_ in s[4])+len(s[4])-1 for s in S}; tot = sum(n.values())
CPS = 7312/487.84  # characters per second in the 23 Nov EMI video (same voice and model)
BROLL = {"S2":4.5, "S4":3.5, "S7":3.5, "S12":3.5}  # B-roll placed before these scenes
est = tot/CPS + .7*len(S) + sum(BROLL.values()) + 12; t = 0; ch = []
for s in S:
    t += BROLL.get(s[0], 0)
    ch.append(f"{int(t//60)}:{int(t%60):02d} {s[1]} · {s[2]}"); t += n[s[0]]/CPS + .7
ch[0] = "0:00" + ch[0][4:]
md = [f"# Script: will a dollar cost ₹100? (Malayalam)\n\n{tot} narration characters, {len(S)} scenes, about {(tot/CPS)/60:.1f} min of narration (estimated from the 23 Nov video's pace); about {est/60:.1f} min with 4 B-roll clips and a 12 s end card.\nNumbers: calc.py (output in calc_output.txt). Sources: sources.md. Narration with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m,e in s[4]]
md.append("""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, shortest length, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no text, no numbers, no logos, no brands.
1. After S1 (4.5 s): a large plain silver coin and a copper coin balanced on a polished wooden see-saw on a dark reflective table, warm rim light, slow push-in.
2. Before S4 (3.5 s): an oil tanker ship silhouette on a calm sea at dusk, orange sky, slow drone pull-back.
3. Before S7 (3.5 s): a stack of plain paper envelopes on a wooden table beside a window with rain outside, a tiled-roof house blurred in the background, slow dolly.
4. Before S12 (3.5 s): shaded gold bars and plain coins on a dark reflective table, light sweeping across, slow orbit.

## To finish (once credits are back)
1. Check credits (narration about 8,600 characters + 1,000 spare + B-roll estimate). Re-check the rupee rate, gold, petrol and Brent in sources.md and update the numbers in calc.py and the script if they moved.
2. Generate one take per scene (Mahendran J, Unkn6jPAqw7ltVslVduh, eleven_v3, ml, generations_count 1); save durations in audio.json; check one scene with eleven_scribe_v1.
3. Copy build/yt_long_gold_ml.py to build/yt_long_rupee100_ml.py, point it at this folder, and draw the scenes as described above (3D gold bars, perspective, parallax, push-ins on key numbers).
4. Music: stock bed 1F1uylCu8eYwoCFakNud (203 s), repeated to cover the length, volume 0.8, fades.
5. Make captions-en.srt and captions-ml.srt from real durations (shifted by B-roll) and replace the estimated chapters in upload.md.
6. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md","w").write("\n".join(md)); open(H+"/chapters_est.txt","w").write("\n".join(ch)); print(n, tot, round((tot/CPS)/60,2), round(est/60,2)); print("\n".join(ch))
