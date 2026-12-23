"""Writes scenes.json + script.md + chapters_est.txt. Run: python3 make_script.py
Numbers come from calc.py (calc_output.txt). Facts: sources.md."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","കല്യാണത്തിന് സ്വർണം ഇപ്പോൾ വാങ്ങണോ?","Wedding gold: buy now or wait?","'₹38,840' in shaded, reflective 3D gold numerals within the first 3 s, slow push-in; under it 'ഒരു പവന് കുറവ് · less per pavan than January'. Then a stack of shaded gold bars on a dark reflective table with a parallax background of soft lights.",[
("ജനുവരിയിൽ ഒരു പവൻ സ്വർണം വാങ്ങിയതിനേക്കാൾ മുപ്പത്തെട്ടായിരത്തി എണ്ണൂറ്റി നാൽപ്പത് രൂപ കുറവാണ് ഇന്ന്.","Today one pavan of gold costs thirty-eight thousand, eight hundred and forty rupees less than in January."),
("വീട്ടിൽ കല്യാണം വരുന്നവർക്ക് ഒരു വലിയ ചോദ്യമുണ്ട്. ഇപ്പോൾ വാങ്ങണോ, അതോ ഇനിയും കുറയാൻ കാത്തിരിക്കണോ?","Families with a wedding coming up have one big question. Buy now, or wait for it to fall further?"),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, വില എന്തുകൊണ്ട് കുറഞ്ഞു, ഇനി എന്ത് സംഭവിക്കാം, പത്ത് പവന് ശരിക്കും എത്ര ബില്ല് വരും, ഇപ്പോൾ എന്ത് ചെയ്യാം എന്ന് നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know why the price fell, what could happen next, what a ten-pavan bill really comes to, and what you can do now."),
("ആരും നാളത്തെ വില കൃത്യമായി പറയില്ല. പക്ഷേ കണക്ക് നോക്കി തീരുമാനിക്കാം.","Nobody can tell you tomorrow's price exactly. But you can decide with the numbers."),
]),
("S2","ഇന്നത്തെ വില","Where the price is today","A 3D price tile tilts in with perspective: '₹92,320 · 1 പവൻ (22 Dec)', then '₹11,540 · 1 ഗ്രാം'. A small red '−₹840' tag drops in for one day.",[
("ഡിസംബർ ഇരുപത്തിരണ്ടിന് കേരളത്തിൽ ഒരു പവൻ സ്വർണത്തിന് തൊണ്ണൂറ്റി രണ്ടായിരത്തി മുന്നൂറ്റി ഇരുപത് രൂപ.","On the twenty-second of December, one pavan of gold in Kerala cost ninety-two thousand, three hundred and twenty rupees."),
("ഒരു ഗ്രാമിന് പതിനൊന്നായിരത്തി അഞ്ഞൂറ്റി നാൽപ്പത് രൂപ.","One gram cost eleven thousand, five hundred and forty rupees."),
("അന്ന് ഒറ്റ ദിവസം കൊണ്ട് പവന് എണ്ണൂറ്റി നാൽപ്പത് രൂപ കുറഞ്ഞു. പത്ത് ദിവസത്തിനിടെ കുറഞ്ഞത് രണ്ടായിരത്തി തൊള്ളായിരത്തി അറുപത് രൂപ.","That day alone it fell eight hundred and forty rupees a pavan. Over ten days it fell two thousand, nine hundred and sixty rupees."),
("ഓർക്കുക, ഇത് സ്വർണത്തിന്റെ മാത്രം വിലയാണ്. പണിക്കൂലിയും ജി എസ് ടിയും വേറെ.","Remember, this is the price of the gold alone. Making charges and GST come on top."),
]),
("S3","റെക്കോർഡിൽ നിന്ന് എത്ര താഴെ?","How far below the record?","Two shaded 3D gold bars of different heights on a reflective floor, camera slowly orbits: tall bar '₹1,31,160 · 29 Jan 2026', short bar '₹92,320 · 22 Dec'. Then a gap arrow '−29.6%'.",[
("ഈ വർഷം ജനുവരി ഇരുപത്തിയൊമ്പതിന് പവന് ഒരു ലക്ഷത്തി മുപ്പത്തൊന്നായിരത്തി നൂറ്റി അറുപത് രൂപ വരെ എത്തിയിരുന്നു. അതാണ് റെക്കോർഡ്.","On the twenty-ninth of January this year a pavan reached one lakh, thirty-one thousand, one hundred and sixty rupees. That is the record."),
("അവിടെ നിന്ന് ഇന്നത്തെ വിലയിലേക്ക് ഏകദേശം മുപ്പത് ശതമാനം ഇടിവ്.","From there to today's price is a fall of about thirty percent."),
("പക്ഷേ ഒരു കാര്യം ശ്രദ്ധിക്കണം. കഴിഞ്ഞ വർഷം ഡിസംബർ മുപ്പത്തൊന്നിന് പവൻ വില തൊണ്ണൂറ്റി ഒമ്പതിനായിരത്തി അറുനൂറ്റി നാൽപ്പത് രൂപ ആയിരുന്നു.","But notice one thing. On the thirty-first of December last year a pavan cost ninety-nine thousand, six hundred and forty rupees."),
("അതായത്, ഒരു വർഷം മുമ്പത്തെ വിലയുമായി നോക്കിയാൽ കുറവ് ഏഴായിരത്തി മുന്നൂറ്റി ഇരുപത് രൂപ മാത്രം. ഏകദേശം ഏഴ് ശതമാനം.","So compared with a year ago the fall is only seven thousand, three hundred and twenty rupees. About seven percent."),
("ജനുവരിയിലെ കുതിപ്പ് ഒരു അപവാദമായിരുന്നു. വില ഇപ്പോഴും പഴയ നിലയിൽ നിന്ന് വളരെ താഴെയല്ല.","January's spike was the exception. The price is still not far below where it was a year ago."),
]),
("S4","എന്തുകൊണ്ട് കുറഞ്ഞു?","Why did gold fall?","A generic columned building silhouette (no name, no emblem) in the back depth layer; in front a 3D see-saw: a gold bar on one side, a glowing '%' block on the other side pushes it up. Labels: 'US പലിശ 4.00–4.25%', then 'ജനുവരിയിൽ വീണ്ടും? ~85%'.",[
("പ്രധാന കാരണം അമേരിക്കയിലെ പലിശ നിരക്കാണ്.","The main reason is interest rates in America."),
("ഡിസംബർ ഒമ്പതിന് അമേരിക്കൻ കേന്ദ്ര ബാങ്ക് പലിശ നാല് മുതൽ നാലേകാൽ ശതമാനം വരെയാക്കി ഉയർത്തി.","On the ninth of December the US central bank raised its rate to four to four and a quarter percent."),
("ജനുവരി അവസാനം വീണ്ടും കൂട്ടാൻ ഏകദേശം എൺപത്തിയഞ്ച് ശതമാനം സാധ്യതയുണ്ടെന്നാണ് മാർക്കറ്റ് കണക്കാക്കുന്നത്.","Markets put the chance of another rise at the end of January at about eighty-five percent."),
("സ്വർണം പലിശ തരില്ല. ബാങ്കിലും ബോണ്ടിലും നല്ല പലിശ കിട്ടുമ്പോൾ, വലിയ നിക്ഷേപകർ സ്വർണം വിറ്റ് അങ്ങോട്ട് പോകുന്നു.","Gold pays no interest. When banks and bonds pay well, big investors sell gold and move there."),
("ഡോളർ ശക്തമായതും, അമേരിക്കൻ ബോണ്ട് പലിശ അഞ്ച് ശതമാനം കടന്നതും വിലയെ താഴ്ത്തി.","A strong dollar, and US bond yields going above five percent, also pushed the price down."),
]),
("S5","ലോക വിലയും കേരള വിലയും","World price and Kerala price","A slow 3D globe of gold dots (no country borders labelled) on the left, a Kerala price tile on the right. Two lines: 'ലോകം · World −35.5%' then 'കേരളം · Kerala −29.6%'. A simple formula strip: 'ലോക വില × ഡോളർ നിരക്ക് + തീരുവ + നികുതി'.",[
("ലോക വിപണിയിൽ ജനുവരിയിൽ ഒരു ഔൺസ് സ്വർണം അയ്യായിരത്തി അഞ്ഞൂറ് ഡോളറിന് മുകളിൽ പോയിരുന്നു.","On the world market in January an ounce of gold went above five thousand, five hundred dollars."),
("ഡിസംബർ ഇരുപത്തിരണ്ടിന് അത് മൂവായിരത്തി അറുനൂറ് ഡോളറിന് അടുത്താണ്. ഏകദേശം മുപ്പത്തിയഞ്ച് ശതമാനം താഴെ.","On the twenty-second of December it was near three thousand, six hundred dollars. About thirty-five percent lower."),
("കേരളത്തിലെ വില ലോക വിലയെയും, ഡോളറിന് എത്ര രൂപ എന്നതിനെയും, ഇറക്കുമതി തീരുവയെയും ആശ്രയിച്ചാണ്.","The Kerala price depends on the world price, on how many rupees a dollar costs, and on import duty."),
("അതുകൊണ്ട് ലോകത്ത് വില കുറഞ്ഞാലും, രൂപ ദുർബലമായാൽ ഇവിടെ അത്രയും കുറയില്ല.","So even when the world price falls, a weak rupee means it falls less here."),
]),
("S6","പത്ത് പവൻ: ജനുവരി vs ഇന്ന്","Ten pavan: January vs today","Ten shaded gold coins stack up one by one (each coin lands with a soft shadow). Two price tags with perspective: 'ജനുവരി ₹13,11,600' and 'ഇന്ന് ₹9,23,200'. Then the gap '₹3,88,400' with slow push-in.",[
("ഒരു കല്യാണത്തിന് പത്ത് പവൻ, അതായത് എൺപത് ഗ്രാം സ്വർണം വേണമെന്ന് കരുതുക.","Say a wedding needs ten pavan, that is eighty grams of gold."),
("ജനുവരിയിലെ റെക്കോർഡ് വിലയിൽ, സ്വർണത്തിന് മാത്രം പതിമൂന്ന് ലക്ഷത്തി പതിനൊന്നായിരത്തി അറുനൂറ് രൂപ.","At January's record price, the gold alone came to thirteen lakh, eleven thousand, six hundred rupees."),
("ഇന്നത്തെ വിലയിൽ, ഒമ്പത് ലക്ഷത്തി ഇരുപത്തിമൂവായിരത്തി ഇരുനൂറ് രൂപ.","At today's price, nine lakh, twenty-three thousand, two hundred rupees."),
("വ്യത്യാസം മൂന്ന് ലക്ഷത്തി എൺപത്തെട്ടായിരത്തി നാനൂറ് രൂപ. ജനുവരിയിൽ കാത്തിരുന്നവർക്ക് ഇത് ആശ്വാസമാണ്.","The difference is three lakh, eighty-eight thousand, four hundred rupees. For those who waited since January, that is a relief."),
]),
("S7","ശരിക്കുള്ള ബില്ല്","The real bill","A paper bill slides in on a dark counter with a soft shadow; lines appear two at a time: 'സ്വർണം ₹9,23,200' + 'പണിക്കൂലി 10% ₹92,320', then 'GST 3% ₹30,466' + 'ആകെ ₹10,45,986'. Small note: 'പണിക്കൂലി ഡിസൈൻ അനുസരിച്ച് മാറും'.",[
("പക്ഷേ കടയിലെ ബില്ല് ഇതിലും കൂടുതലായിരിക്കും.","But the bill at the shop will be more than this."),
("ഒരു ഉദാഹരണത്തിന് പണിക്കൂലി പത്ത് ശതമാനം എന്ന് കരുതാം. അത് തൊണ്ണൂറ്റി രണ്ടായിരത്തി മുന്നൂറ്റി ഇരുപത് രൂപ.","For an example, take a making charge of ten percent. That is ninety-two thousand, three hundred and twenty rupees."),
("ആഭരണം കടയിൽ നിന്ന് വാങ്ങുമ്പോൾ, സ്വർണവും പണിക്കൂലിയും ചേർന്ന തുകയ്ക്ക് മൂന്ന് ശതമാനം ജി എസ് ടി. അത് മുപ്പതിനായിരത്തി നാനൂറ്റി അറുപത്തിയാറ് രൂപ.","When you buy jewellery from a shop, GST is three percent on gold and making charge together. That is thirty thousand, four hundred and sixty-six rupees."),
("ആകെ ഏകദേശം പത്ത് ലക്ഷത്തി നാൽപ്പത്തിയാറായിരം രൂപ.","The total is about ten lakh, forty-six thousand rupees."),
("പണിക്കൂലി ഡിസൈൻ അനുസരിച്ച് ഒരുപാട് മാറും. അഞ്ച് ശതമാനമാണെങ്കിൽ ആകെ ഏകദേശം ഒമ്പത് ലക്ഷത്തി തൊണ്ണൂറ്റി എണ്ണായിരം. പതിനഞ്ച് ശതമാനമാണെങ്കിൽ പത്ത് ലക്ഷത്തി തൊണ്ണൂറ്റി മൂവായിരത്തിലധികം.","Making charges vary a lot by design. At five percent the total is about nine lakh, ninety-eight thousand. At fifteen percent, more than ten lakh, ninety-three thousand."),
("അതായത്, ദിവസവിലയിലെ ചെറിയ മാറ്റത്തേക്കാൾ വലുതാകാം പണിക്കൂലിയിലെ വ്യത്യാസം.","So the difference in making charge can be bigger than a small move in the daily price."),
]),
("S8","ഇനിയും കുറയുമോ?","Will it fall further?","Three 3D path lines fan out from today's price into a misty future (parallax): a flat band '±5%', a down path '−10%', an up path '+10–20%'. Small label 'World Gold Council, 10 Dec 2026'.",[
("ഇനി ഏറ്റവും വലിയ ചോദ്യം. വില ഇനിയും കുറയുമോ?","Now the biggest question. Will the price fall further?"),
("ലോക സ്വർണ കൗൺസിൽ ഡിസംബർ പത്തിന് അടുത്ത വർഷത്തേക്ക് മൂന്ന് സാധ്യതകൾ പറഞ്ഞു. ഇത് പ്രവചനമല്ല, സാധ്യതകൾ മാത്രം.","On the tenth of December the World Gold Council set out three possibilities for next year. These are not forecasts, only scenarios."),
("ഇപ്പോഴത്തെ സ്ഥിതി തുടർന്നാൽ, വില അഞ്ച് ശതമാനം കൂടിയോ കുറഞ്ഞോ ഏകദേശം ഇതേ നിലയിൽ.","If things stay as they are, the price stays about here, five percent up or down."),
("പലിശയും ഡോളറും ഉയർന്നുനിന്നാൽ, പത്ത് ശതമാനം കൂടി കുറയാം. പതിനഞ്ച് ശതമാനത്തിലധികം കുറയാൻ സാധ്യത കുറവാണെന്നും അവർ പറയുന്നു.","If rates and the dollar stay high, it could fall another ten percent. They say a fall of more than fifteen percent is unlikely."),
("സമ്പദ്‌വ്യവസ്ഥ തളർന്നാലോ ഓഹരി വിപണി ഇടിഞ്ഞാലോ, പത്ത് മുതൽ ഇരുപത് ശതമാനം വരെ കൂടാം.","If the economy weakens or share markets fall, it could rise ten to twenty percent."),
("ഇത് ഡോളറിലെ വിലയാണ്. രൂപയുടെ മാറ്റവും കേരള വിലയെ ബാധിക്കും.","These are dollar prices. Moves in the rupee will also change the Kerala price."),
]),
("S9","കാത്തിരുന്നാൽ: ലാഭമോ നഷ്ടമോ?","If you wait: gain or loss?","A 3D balance scale: left pan 'കുറഞ്ഞാൽ −10% · ലാഭം ₹92,320', right pan 'കൂടിയാൽ +20% · നഷ്ടം ₹1,84,640'. The right pan dips lower. Bars glow, slow push-in on '₹1,84,640'.",[
("ഈ സാധ്യതകൾ നമ്മുടെ പത്ത് പവനിൽ വെച്ച് നോക്കാം. സ്വർണത്തിന്റെ വില മാത്രം.","Let's put these scenarios on our ten pavan. The gold value only."),
("കാത്തിരുന്ന ശേഷം വില പത്ത് ശതമാനം കുറഞ്ഞാൽ, നിങ്ങൾക്ക് ലാഭം തൊണ്ണൂറ്റി രണ്ടായിരത്തി മുന്നൂറ്റി ഇരുപത് രൂപ.","If you wait and the price falls ten percent, you save ninety-two thousand, three hundred and twenty rupees."),
("അഞ്ച് ശതമാനം കൂടിയാൽ, നാൽപ്പത്തിയാറായിരത്തി നൂറ്റി അറുപത് രൂപ അധികം.","If it rises five percent, you pay forty-six thousand, one hundred and sixty rupees more."),
("ഇരുപത് ശതമാനം കൂടിയാൽ, ഒരു ലക്ഷത്തി എൺപത്തിനാലായിരത്തി അറുനൂറ്റി നാൽപ്പത് രൂപ അധികം.","If it rises twenty percent, you pay one lakh, eighty-four thousand, six hundred and forty rupees more."),
("അതായത്, കാത്തിരിക്കുന്നതിൽ ലാഭത്തിന്റെ സാധ്യത ചെറുതും, നഷ്ടത്തിന്റെ സാധ്യത വലുതുമാകാം. കല്യാണത്തീയതി മാറ്റാൻ പറ്റില്ലല്ലോ.","So waiting can have a small possible gain and a bigger possible loss. And the wedding date cannot move."),
]),
("S10","ഒറ്റയടിക്ക് വേണ്ട: മൂന്നായി വാങ്ങാം","Don't buy in one go: split it in three","Three gold piles appear one at a time on a 3D timeline: 'ഇന്ന്', '+1 മാസം', '+2 മാസം'. A table builds two rows at a time: '−10%: ₹9,23,200 · ₹8,77,040 · ₹8,30,880' then '+20%: ₹9,23,200 · ₹10,15,520 · ₹11,07,840'. Column heads 'ഇപ്പോൾ മുഴുവൻ · മൂന്നായി · അവസാനം മുഴുവൻ'.",[
("ഒരു വഴി, ആവശ്യമുള്ള സ്വർണം ഒറ്റ ദിവസം വാങ്ങാതെ മൂന്ന് ഭാഗമായി വാങ്ങുക. ഇന്ന് ഒന്ന്, ഒരു മാസം കഴിഞ്ഞ് ഒന്ന്, രണ്ട് മാസം കഴിഞ്ഞ് ഒന്ന്.","One way is to buy the gold you need in three parts instead of on one day. One part today, one in a month, one in two months."),
("രണ്ട് മാസം കൊണ്ട് വില പത്ത് ശതമാനം പതിയെ കുറഞ്ഞാൽ, മൂന്നായി വാങ്ങിയാൽ എട്ട് ലക്ഷത്തി എഴുപത്തേഴായിരത്തി നാൽപ്പത് രൂപ. ഇന്ന് മുഴുവൻ വാങ്ങിയാൽ ഒമ്പത് ലക്ഷത്തി ഇരുപത്തിമൂവായിരം.","If the price falls ten percent steadily over two months, buying in three parts costs eight lakh, seventy-seven thousand and forty rupees. Buying it all today costs nine lakh, twenty-three thousand."),
("വില ഇരുപത് ശതമാനം കൂടിയാൽ, മൂന്നായി വാങ്ങിയാൽ പത്ത് ലക്ഷത്തി പതിനയ്യായിരത്തി അഞ്ഞൂറ്റി ഇരുപത്. അവസാനം വരെ കാത്തിരുന്നാൽ പതിനൊന്ന് ലക്ഷത്തി ഏഴായിരത്തിലധികം.","If the price rises twenty percent, three parts cost ten lakh, fifteen thousand, five hundred and twenty. Waiting until the end costs more than eleven lakh, seven thousand."),
("മൂന്നായി വാങ്ങുന്നത് ഏറ്റവും കുറഞ്ഞ വില തരില്ല. പക്ഷേ ഏറ്റവും മോശം വിലയിൽ നിന്ന് രക്ഷിക്കും.","Buying in three parts will not give you the lowest price. But it protects you from the worst one."),
]),
("S11","തീയതികൾ ഓർക്കാം","Dates to watch","A 3D calendar flips to 'ജനുവരി 27–28' with a small building icon (generic), then a second card 'ഡിസംബർ 22: ₹92,320' as the reference line.",[
("അടുത്ത പ്രധാന ദിവസം ജനുവരി ഇരുപത്തിയേഴും ഇരുപത്തിയെട്ടും ആണ്. അന്നാണ് അമേരിക്കൻ കേന്ദ്ര ബാങ്കിന്റെ അടുത്ത പലിശ തീരുമാനം.","The next key dates are the twenty-seventh and twenty-eighth of January. That is the US central bank's next rate decision."),
("പലിശ കൂട്ടുമെന്ന് മാർക്കറ്റ് ഇതിനകം കണക്കാക്കിയിട്ടുണ്ട്. അതിനാൽ കൂട്ടിയാൽ പോലും വില വലിയ തോതിൽ കുറയണമെന്നില്ല.","Markets already expect a rise. So even if rates go up, the price need not fall much."),
("പ്രതീക്ഷിക്കാത്തത് സംഭവിച്ചാലാണ് വലിയ ചലനം. ആ ദിവസങ്ങളിൽ വാങ്ങുന്നതിന് മുമ്പ് വില ഒന്ന് നോക്കുക.","Big moves come when the unexpected happens. Around those days, check the price before you buy."),
]),
("S12","പഴയ സ്വർണം മാറ്റി വാങ്ങുന്നവർ","If you exchange old gold","Two shaded gold piles on a 3D see-saw that stays level: 'പഴയ 5 പവൻ' and 'പുതിയ 10 പവൻ'. Tags: 'ജനുവരി: ₹6,55,800 വേണം' then 'ഇന്ന്: ₹4,61,600 വേണം'.",[
("പഴയ സ്വർണം കൊടുത്ത് പുതിയത് വാങ്ങുന്നവർക്ക് കണക്ക് വേറെയാണ്.","If you trade in old gold for new, the maths is different."),
("വില കുറയുമ്പോൾ പുതിയതിന് വില കുറയും. പക്ഷേ പഴയതിനും കുറച്ചേ കിട്ടൂ.","When the price falls, new gold costs less. But your old gold also fetches less."),
("അഞ്ച് പവൻ പഴയത് കൊടുത്ത് പത്ത് പവൻ വാങ്ങിയാൽ, സ്വർണ വിലയിൽ മാത്രം ജനുവരിയിൽ ആറ് ലക്ഷത്തി അമ്പത്തയ്യായിരത്തി എണ്ണൂറ് രൂപ കൈയിൽ നിന്ന് വേണമായിരുന്നു. ഇന്ന് നാല് ലക്ഷത്തി അറുപത്തോരായിരത്തി അറുനൂറ്.","Trade in five old pavan to buy ten, and on gold value alone you needed six lakh, fifty-five thousand, eight hundred rupees from your pocket in January. Today, four lakh, sixty-one thousand, six hundred."),
("അതായത്, കുറവിന്റെ പകുതി മാത്രമേ നിങ്ങൾക്ക് കിട്ടുന്നുള്ളൂ. പഴയ സ്വർണം മാറ്റുമ്പോൾ എത്ര കുറയ്ക്കും എന്ന് കടയിൽ ആദ്യം എഴുതി വാങ്ങുക.","So you get only half of the fall. Before you exchange, ask the shop in writing how much it will deduct from your old gold."),
]),
("S13","അഡ്വാൻസ് ബുക്കിങ്: ചോദിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ","Advance booking: three questions to ask","A 3D receipt card with a lock icon floats in; three question chips appear one at a time (each held 4 s): 'വില കൂടിയാൽ?', 'വില കുറഞ്ഞാൽ?', 'റദ്ദാക്കിയാൽ പണം തിരികെ?'.",[
("ചില കടകൾ ഒരു തുക മുൻകൂർ വാങ്ങി ഇന്നത്തെ വില ഉറപ്പിക്കുന്ന ബുക്കിങ് നൽകുന്നുണ്ട്. ഓരോ കടയുടെയും നിബന്ധനകൾ വ്യത്യസ്തമാണ്.","Some shops let you pay an amount in advance to lock today's price. Every shop's terms are different."),
("മൂന്ന് കാര്യങ്ങൾ എഴുതി വാങ്ങുക. വില കൂടിയാൽ ഏത് വില? വില കുറഞ്ഞാൽ കുറഞ്ഞ വില കിട്ടുമോ? ബുക്കിങ് റദ്ദാക്കിയാൽ മുഴുവൻ പണവും തിരികെ കിട്ടുമോ?","Get three things in writing. If the price rises, which price applies? If it falls, do you get the lower one? If you cancel, is the full advance refunded?"),
("പണിക്കൂലി എത്രയെന്നും ബുക്കിങ് സമയത്ത് തന്നെ ഉറപ്പിക്കുക.","Fix the making charge at the time of booking too."),
]),
("S14","വാങ്ങുമ്പോൾ ഇത് നോക്കുക","Check this when you buy","A close-up 3D ring with a tiny engraved mark area (no real logo, just 'HUID · 6' in plain text on a tag beside it), then a phone outline with a generic 'verify' screen (no app logo). Bill checklist chips: 'തൂക്കം', 'പരിശുദ്ധി 22K', 'പണിക്കൂലി', 'GST'.",[
("ഓരോ ഹാൾമാർക്ക്ഡ് ആഭരണത്തിലും ആറ് അക്ക എച്ച് യു ഐ ഡി കോഡ് ഉണ്ടായിരിക്കണം. രണ്ടായിരത്തി ഇരുപത്തിമൂന്ന് ഏപ്രിൽ മുതൽ ഇതില്ലാതെ വിൽക്കാൻ പാടില്ല.","Every hallmarked piece must carry a six-character HUID code. Since April twenty twenty-three it cannot be sold without one."),
("ബി ഐ എസ് കെയർ ആപ്പിൽ ഈ കോഡ് നൽകിയാൽ പരിശുദ്ധിയും ആഭരണത്തിന്റെ തരവും പരിശോധിക്കാം.","Enter this code in the BIS CARE app and you can check the purity and the type of item."),
("ബില്ലിൽ തൂക്കം, പരിശുദ്ധി, പണിക്കൂലി, ജി എസ് ടി ഇവ വെവ്വേറെ എഴുതിയിട്ടുണ്ടോ എന്ന് നോക്കുക.","Check that the bill shows weight, purity, making charge and GST separately."),
]),
("S15","ഇപ്പോൾ എന്ത് ചെയ്യാം?","What to do now","A clean 3D checklist board; four items tick in two at a time with a soft gold glow: '1. എത്ര പവൻ, എത്ര ബജറ്റ്', '2. മൂന്നായി വാങ്ങാം', then '3. പണിക്കൂലി താരതമ്യം', '4. HUID + ബില്ല്'. Footer: 'calcsouq.com/ml/gold-price-calculator'.",[
("അപ്പോൾ ഇപ്പോൾ എന്ത് ചെയ്യാം?","So what can you do now?"),
("ഒന്ന്. എത്ര പവൻ വേണം, ആകെ എത്ര ബജറ്റ് എന്ന് ആദ്യം എഴുതി വെക്കുക.","One. First write down how many pavan you need and your total budget."),
("രണ്ട്. കല്യാണം രണ്ടോ മൂന്നോ മാസം അകലെയാണെങ്കിൽ, ഒറ്റയടിക്ക് വാങ്ങാതെ ഭാഗങ്ങളായി വാങ്ങുന്നത് പരിഗണിക്കാം.","Two. If the wedding is two or three months away, you can think about buying in parts instead of all at once."),
("മൂന്ന്. രണ്ടോ മൂന്നോ കടകളിൽ പണിക്കൂലി ചോദിച്ച് താരതമ്യം ചെയ്യുക. അവിടെയാണ് വലിയ ലാഭം.","Three. Ask two or three shops for their making charge and compare. That is where the big saving is."),
("നാല്. എച്ച് യു ഐ ഡിയും ബില്ലും പരിശോധിക്കുക.","Four. Check the HUID and the bill."),
("ആഭരണത്തിന്റെ ആകെ വില, പണിക്കൂലിയും ജി എസ് ടിയും ചേർത്ത്, കാൽക്സൂക്ക് ഡോട്ട് കോമിലെ സൗജന്യ ഗോൾഡ് കാൽക്കുലേറ്ററിൽ കണക്കാക്കാം.","You can work out the full jewellery price, with making charge and GST, in the free gold calculator at calcsouq dot com."),
]),
("S16","അപ്പോൾ ഉത്തരം?","So, what is the answer?","The opening '₹38,840' returns smaller at the top; below, two lines appear: 'ഇനിയും കുറയാം, കൂടാം' and 'ഭാഗങ്ങളായി, ബില്ല് നോക്കി'. Small footer: 'വിദ്യാഭ്യാസത്തിന് മാത്രം · Education only'.",[
("സ്വർണം ജനുവരിയിലേക്കാൾ വളരെ കുറവാണ്, പക്ഷേ ഒരു വർഷം മുമ്പത്തേക്കാൾ അധികം കുറഞ്ഞിട്ടില്ല.","Gold is far cheaper than in January, but not much cheaper than a year ago."),
("ഇനിയും കുറയാം, കൂടാം. ഉറപ്പ് ആർക്കും പറയാൻ പറ്റില്ല. കല്യാണം പോലെ തീയതി ഉറപ്പുള്ള ആവശ്യത്തിന്, എല്ലാം ഒരു ദിവസത്തെ വിലയിൽ വെക്കാതിരിക്കുന്നതാണ് സുരക്ഷിതം.","It can fall further or rise. Nobody can promise either. For a need with a fixed date, like a wedding, it is safer not to put everything on one day's price."),
("ഇത് വിദ്യാഭ്യാസ ആവശ്യത്തിന് മാത്രമാണ്, നിക്ഷേപ ഉപദേശമല്ല.","This is for education only, not investment advice."),
("നിങ്ങളുടെ വീട്ടിൽ കല്യാണത്തിന് സ്വർണം ഇപ്പോൾ വാങ്ങുമോ, അതോ കാത്തിരിക്കുമോ? കമന്റിൽ പറയൂ.","At your home, will you buy wedding gold now, or wait? Tell us in the comments."),
]),
("S17","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","End card held at least 12 s: big 'SUBSCRIBE ചെയ്യൂ' button, a bell, 'Instagram: @calcsouq', 'calcsouq.com'; right half calm for the end-screen video tile.",[
("ഇതുപോലെ സ്വർണം, ലോൺ, സമ്പാദ്യം എന്നിവയെക്കുറിച്ചുള്ള വ്യക്തമായ കണക്കുകൾക്ക് ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","For clear numbers like these on gold, loans and savings, subscribe to this channel and press the bell icon."),
("ഇൻസ്റ്റാഗ്രാമിൽ കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ. കല്യാണം വരുന്ന കൂട്ടുകാർക്കും ബന്ധുക്കൾക്കും ഈ വീഡിയോ ഷെയർ ചെയ്യൂ. അടുത്ത വീഡിയോയിൽ കാണാം.","Follow calcsouq on Instagram. Share this video with friends and relatives who have a wedding coming up. See you in the next video."),
]),
]
CPS = 7312/487.84   # characters per second measured on the 23 Nov Malayalam video
BROLL = {"S2":4.5,"S4":3.5,"S8":3.5,"S12":3.5}
json.dump({s[0]:s[4] for s in S}, open(H+"/scenes.json","w"), ensure_ascii=False, indent=1)
n = {s[0]:sum(len(m)+1 for m,_ in s[4]) for s in S}; tot = sum(n.values()); t=0; ch=[]
for s in S:
    b=BROLL.get(s[0],0); st = t if s[0]=="S1" else t+b
    ch.append(f"{int(st//60)}:{int(st%60):02d} {s[1]} · {s[2]}"); t += b+n[s[0]]/CPS+.7
est = t+12
md = [f"# Script: wedding gold, buy now or wait? Pavan ₹92,320, ₹38,840 below the January record (Malayalam)\n\n{tot} narration characters, {len(S)} scenes, about {tot/CPS/60:.1f} min of narration (estimated from the 23 Nov video's pace); about {est/60:.1f} min with 4 B-roll clips and a 12 s end card.\nNumbers: calc.py (output in calc_output.txt). Sources: sources.md. Narration with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\nGraphics: local 3D-style effects from the playbook in every scene (shaded reflective gold bars and coins, perspective tilt, parallax depth layers, slow push-in on key numbers). Reading pace: at most 2 new items at once, each held at least 3 s.\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m,e in s[4]]
md.append(f"""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, shortest length, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no hands, no text, no numbers, no logos, no brands, no shop names.
1. After S1 (4.5 s): gold bars sliding down and settling on a dark reflective table, warm rim light, slow push-in.
2. Before S4 (3.5 s): a generic stone building with tall columns at dusk, no flags, no signs, slow dolly up the steps.
3. Before S8 (3.5 s): a glowing 3D line chart made of light hovering over dark glass, the line wavering then branching three ways, slow orbit.
4. Before S12 (3.5 s): an old gold chain and a new gold necklace resting on the two pans of a brass balance scale on velvet, soft light sweep.

## To finish (once credits are back, 25 Dec 00:23 Dubai)
1. Check credits: narration {tot} characters + 1,000 spare + B-roll estimate. Re-check the Kerala pavan price on the day and update S1, S2, S6, S7, S9, S10, S12 by re-running calc.py with the new price if it has moved by more than ₹1,000.
2. Generate one take per scene (Mahendran J, Unkn6jPAqw7ltVslVduh, eleven_v3, ml, generations_count 1); save durations in audio.json; check one scene with eleven_scribe_v1.
3. Copy build/yt_long_gold_ml.py to build/yt_long_wedding_gold_ml.py, point it at this folder and draw the scenes as described above.
4. Music: stock bed 1F1uylCu8eYwoCFakNud (203 s) repeated to cover the length; never let it run past the video.
5. Make captions-en.srt and captions-ml.srt from real durations (shifted by B-roll) and replace the estimated chapters in upload.md.
6. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md","w").write("\n".join(md)); open(H+"/chapters_est.txt","w").write("\n".join(ch)); print(n, tot, "est min", round(est/60,2)); print("\n".join(ch))
