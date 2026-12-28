"""Writes scenes.json + script.md + chapters_est.txt. Run: python3 make_script.py
Numbers come from calc.py (calc_output.txt). Facts: sources.md."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","പോസ്റ്റ് ഓഫീസ് പലിശ ജനുവരിയിൽ കൂടുമോ?","Will post office interest rise in January?","'8.2%' in shaded, reflective 3D gold numerals within the first 3 s, slow push-in; under it 'SCSS · മുതിർന്ന പൗരന്മാർ'. Then a 3D desk calendar with '31 DEC' circled, parallax background of soft lights.",[
("എട്ട് ദശാംശം രണ്ട് ശതമാനം. റിട്ടയർ ചെയ്ത അച്ഛനമ്മമാർക്ക് പോസ്റ്റ് ഓഫീസ് ഇന്ന് നൽകുന്ന പലിശ.","Eight point two percent. The interest the post office pays retired parents today."),
("ജനുവരി മുതൽ ഈ പലിശ കൂടുമോ, കുറയുമോ എന്ന് സർക്കാർ ഡിസംബർ മുപ്പത്തൊന്നിനകം തീരുമാനിക്കും. അതേസമയം ബാങ്കുകൾ എഫ് ഡി പലിശ കൂട്ടിക്കഴിഞ്ഞു.","By the thirty-first of December the government will decide whether this rate goes up or down from January. Meanwhile, banks have already raised FD rates."),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, ഇപ്പോഴത്തെ എല്ലാ പലിശ നിരക്കുകളും, ബാങ്ക് എഫ് ഡിയുമായുള്ള കണക്കും, ജനുവരി വരെ കാത്തിരിക്കണോ എന്ന് എങ്ങനെ ആലോചിക്കാമെന്നും നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know all of today's rates, how they compare with a bank FD in rupees, and how to think about whether to wait until January."),
]),
("S2","എന്താണ് സംഭവിച്ചത്?","What happened?","A shaded 3D timeline with perspective: '4 DEC · RBI റിപ്പോ 6%' then '15 DEC · SBI FD +0.25%'. A third marker '31 DEC · പോസ്റ്റ് ഓഫീസ് നിരക്ക്' glows. Two items on screen at once at most.",[
("ഡിസംബർ നാലിന് റിസർവ് ബാങ്ക് റിപ്പോ നിരക്ക് അഞ്ചര ശതമാനത്തിൽ നിന്ന് ആറ് ശതമാനമാക്കി കൂട്ടി.","On the fourth of December the Reserve Bank raised the repo rate from five and a half percent to six percent."),
("അതിന് പിന്നാലെ പല ബാങ്കുകളും എഫ് ഡി പലിശ കൂട്ടി. എസ് ബി ഐ ഡിസംബർ പതിനഞ്ച് മുതൽ ചില കാലാവധികളിൽ കാൽ ശതമാനം വരെ കൂട്ടി.","After that, many banks raised FD rates. From the fifteenth of December, SBI raised some terms by up to a quarter of a percent."),
("പോസ്റ്റ് ഓഫീസ് സ്കീമുകളുടെ പലിശ സർക്കാർ ഓരോ മൂന്ന് മാസത്തിലും നിശ്ചയിക്കുന്നു. ജനുവരി മുതൽ മാർച്ച് വരെയുള്ള നിരക്ക് ഈ ആഴ്ച വരും.","The government sets post office scheme rates every three months. The rates for January to March come this week."),
]),
("S3","ഇപ്പോഴത്തെ പലിശ നിരക്കുകൾ","Today's rates","A shaded 3D rate board in perspective. Rows rise two at a time, each held 4 s: SCSS 8.2% · സുകന്യ 8.2% → NSC 7.7% · 5 വർഷ TD 7.5% → KVP 7.5% · MIS 7.4% → PPF 7.1% · 1 വർഷ TD 6.9%. Gold bars of matching length grow beside each row.",[
("ഒക്ടോബർ മുതൽ ഡിസംബർ വരെയുള്ള നിരക്കുകൾ നോക്കാം. സീനിയർ സിറ്റിസൺ സേവിങ്സ് സ്കീമും സുകന്യ സമൃദ്ധിയും എട്ട് ദശാംശം രണ്ട് ശതമാനം.","Let us look at the October to December rates. The Senior Citizens' Savings Scheme and Sukanya Samriddhi pay eight point two percent."),
("നാഷണൽ സേവിങ്സ് സർട്ടിഫിക്കറ്റ് ഏഴ് ദശാംശം ഏഴ്. അഞ്ച് വർഷത്തെ ടൈം ഡെപ്പോസിറ്റും കിസാൻ വികാസ് പത്രയും ഏഴര.","National Savings Certificate, seven point seven. The five-year time deposit and Kisan Vikas Patra, seven and a half."),
("മന്ത്ലി ഇൻകം സ്കീം ഏഴ് ദശാംശം നാല്. പി പി എഫ് ഏഴ് ദശാംശം ഒന്ന്. ഒരു വർഷത്തെ ടൈം ഡെപ്പോസിറ്റ് ആറ് ദശാംശം ഒമ്പത്.","Monthly Income Scheme, seven point four. PPF, seven point one. The one-year time deposit, six point nine."),
]),
("S4","ബാങ്കിൽ എത്ര?","And at the bank?","Two shaded 3D cards side by side: 'SBI 1–2 വർഷം · 6.50% / 7.00%' then 'SBI 5–10 വർഷം · 6.05% / 7.05%'. Small label: 'സാധാരണ / മുതിർന്നവർ · general / seniors'.",[
("ഇനി ബാങ്ക്. എസ് ബി ഐയിൽ ഒന്ന് മുതൽ രണ്ട് വർഷം വരെ ആറര ശതമാനം. മുതിർന്ന പൗരന്മാർക്ക് ഏഴ് ശതമാനം.","Now the bank. At SBI, one to two years pays six and a half percent. Senior citizens get seven percent."),
("അഞ്ച് മുതൽ പത്ത് വർഷം വരെ ആറ് ദശാംശം പൂജ്യം അഞ്ച്. മുതിർന്നവർക്ക് ഏഴ് ദശാംശം പൂജ്യം അഞ്ച്.","Five to ten years pays six point zero five. Seniors get seven point zero five."),
("ചില ബാങ്കുകൾ പതിനെട്ട് മാസത്തേക്ക് മുതിർന്നവർക്ക് ഏഴേമുക്കാൽ ശതമാനം വരെ നൽകുന്നുണ്ട്.","Some banks pay seniors up to seven and three-quarter percent for eighteen months."),
("അതായത്, പലിശ കൂട്ടിയതിന് ശേഷവും, മിക്ക കാലാവധികളിലും പോസ്റ്റ് ഓഫീസ് ആണ് മുന്നിൽ.","So even after the hike, the post office is ahead for most terms."),
]),
("S5","സർക്കാർ നിരക്ക് എങ്ങനെ തീരുമാനിക്കുന്നു?","How does the government decide?","A shaded 3D balance: on one pan a glass bond certificate '10Y G-sec ≈ 7.3%', on the other a stack of gold coins 'പോസ്റ്റ് ഓഫീസ് നിരക്ക്'. Then a line: 'ഏപ്രിൽ 2024 മുതൽ മാറ്റമില്ല'.",[
("നിയമപ്രകാരം ഈ നിരക്കുകൾ സർക്കാർ ബോണ്ടുകളുടെ പലിശയുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നു. അതേ കാലാവധിയുള്ള ബോണ്ടിന്റെ പലിശയും ഒരു ചെറിയ അധിക തുകയും.","By the formula, these rates are tied to the yield on government bonds: the yield on a bond of similar term, plus a small extra margin."),
("റിസർവ് ബാങ്ക് നിരക്ക് കൂട്ടിയ ദിവസം പത്ത് വർഷത്തെ സർക്കാർ ബോണ്ടിന്റെ പലിശ ഏകദേശം ഏഴ് ദശാംശം മൂന്ന് ശതമാനമായി ഉയർന്നു.","On the day the Reserve Bank raised rates, the ten-year government bond yield rose to about seven point three percent."),
("പക്ഷേ സർക്കാർ ഈ ഫോർമുല അതേപടി പാലിക്കാറില്ല. രണ്ടായിരത്തി ഇരുപത്തിനാല് ഏപ്രിലിന് ശേഷം ഈ നിരക്കുകൾ മാറിയിട്ടില്ല. പി പി എഫ് രണ്ടായിരത്തി ഇരുപത് മുതൽ ഏഴ് ദശാംശം ഒന്നിൽ തന്നെ.","But the government does not follow this formula strictly. These rates have not changed since April twenty twenty-four. PPF has stayed at seven point one since twenty twenty."),
]),
("S6","അപ്പോൾ ജനുവരിയിൽ കൂടുമോ?","So will they rise in January?","Three shaded 3D arrows in a row, appearing two at a time: '↑ കൂടാം', '→ മാറ്റമില്ല', '↓ കുറയാൻ സാധ്യത കുറവ്'. A question mark in gold glass hovers over '31 DEC'.",[
("സത്യസന്ധമായി പറഞ്ഞാൽ, ഇത് ആർക്കും ഉറപ്പിച്ച് പറയാൻ പറ്റില്ല. സർക്കാർ പ്രഖ്യാപിക്കുന്നത് വരെ എല്ലാം ഊഹം മാത്രമാണ്.","To be honest, no one can say this for sure. Until the government announces it, everything is a guess."),
("സെപ്റ്റംബറിലെ ഒരു കണക്കനുസരിച്ച്, പല സ്കീമുകളും ഫോർമുല പറയുന്നതിനേക്കാൾ കൂടുതൽ പലിശ ഇപ്പോൾ തന്നെ നൽകുന്നുണ്ട്. ബോണ്ട് പലിശ കൂടിയതോടെ ആ വ്യത്യാസം കുറഞ്ഞു.","By one estimate in September, many schemes were already paying more than the formula suggests. With bond yields up, that gap has narrowed."),
("അതുകൊണ്ട് പലിശ കുറയാനുള്ള സാധ്യത കുറവാണ് എന്ന് പറയാം. കൂടാം, അല്ലെങ്കിൽ മാറ്റമില്ലാതെ തുടരാം. ഇതൊരു ഉറപ്പല്ല.","So a cut looks less likely. Rates may rise, or stay the same. This is not a promise."),
]),
("S7","ഉദാഹരണം 1: അച്ഛന്റെ പത്ത് ലക്ഷം","Example 1: a father's ₹10 lakh","A shaded 3D passbook opens: '₹10,00,000 · SCSS 8.2%' → stack of gold coins '₹20,500 / 3 മാസം'. Beside it a silver stack 'SBI 7.05% · ₹17,625'. Slow push-in on the gap '₹11,500 / വർഷം'.",[
("റിട്ടയർ ചെയ്ത ഒരു അച്ഛൻ പത്ത് ലക്ഷം രൂപ അഞ്ച് വർഷത്തേക്ക് വെക്കുന്നു എന്ന് കരുതുക.","Imagine a retired father puts ten lakh rupees away for five years."),
("സീനിയർ സിറ്റിസൺ സ്കീമിൽ, മൂന്ന് മാസം കൂടുമ്പോൾ ഇരുപതിനായിരത്തി അഞ്ഞൂറ് രൂപ പലിശ കിട്ടും. വർഷം എൺപത്തിരണ്ടായിരം.","In the Senior Citizens' Scheme he gets twenty thousand five hundred rupees of interest every three months. Eighty-two thousand a year."),
("എസ് ബി ഐയുടെ അഞ്ച് വർഷത്തെ സീനിയർ എഫ് ഡിയിൽ മൂന്ന് മാസത്തിന് പതിനേഴായിരത്തി അറുനൂറ്റി ഇരുപത്തഞ്ച് രൂപ.","In SBI's five-year senior FD it is seventeen thousand six hundred and twenty-five rupees every three months."),
("വ്യത്യാസം വർഷം പതിനൊന്നായിരത്തി അഞ്ഞൂറ് രൂപ. അഞ്ച് വർഷം കൊണ്ട് അൻപത്തേഴായിരത്തി അഞ്ഞൂറ് രൂപ.","The difference is eleven thousand five hundred rupees a year. Fifty-seven thousand five hundred over five years."),
]),
("S8","സീനിയർ സിറ്റിസൺ സ്കീം: നിയമങ്ങൾ","SCSS: the rules","Three shaded 3D cards, two at a time: '60 വയസ്സ് · ₹30 ലക്ഷം വരെ', '5 വർഷം + 3 വർഷം നീട്ടാം', 'പലിശ: ജനുവരി, ഏപ്രിൽ, ജൂലൈ, ഒക്ടോബർ'.",[
("അറുപത് വയസ്സ് കഴിഞ്ഞവർക്ക് ഈ സ്കീമിൽ ആകെ മുപ്പത് ലക്ഷം രൂപ വരെ നിക്ഷേപിക്കാം. കാലാവധി അഞ്ച് വർഷം. പിന്നെ മൂന്ന് വർഷം വീതം നീട്ടാം.","People over sixty can put in up to thirty lakh rupees in total. The term is five years, and it can be extended by three years at a time."),
("പലിശ ജനുവരി, ഏപ്രിൽ, ജൂലൈ, ഒക്ടോബർ മാസങ്ങളിലെ ആദ്യ പ്രവൃത്തി ദിവസം അക്കൗണ്ടിൽ വരും.","The interest comes on the first working day of January, April, July and October."),
("ഒരു വർഷത്തിനുള്ളിൽ അവസാനിപ്പിച്ചാൽ കിട്ടിയ പലിശ തിരിച്ചുപിടിക്കും. അതിന് ശേഷം നിക്ഷേപത്തിന്റെ ഒന്നര ശതമാനമോ ഒരു ശതമാനമോ കുറയ്ക്കും.","If you close it within a year, the interest already paid is taken back. After that, one and a half percent or one percent of the deposit is cut."),
]),
("S9","ഉദാഹരണം 2: മാസവരുമാനം","Example 2: a monthly income","A shaded 3D envelope slides out of a glass box each 'month': '₹9 ലക്ഷം → ₹5,550 / മാസം'. Then 'ജോയിന്റ് ₹15 ലക്ഷം → ₹9,250 / മാസം'.",[
("മാസം തോറും പലിശ വേണമെങ്കിൽ മന്ത്ലി ഇൻകം സ്കീം ഉണ്ട്. ഒറ്റയ്ക്ക് ഒമ്പത് ലക്ഷം വരെ, ജോയിന്റ് ആയി പതിനഞ്ച് ലക്ഷം വരെ.","If you want interest every month, there is the Monthly Income Scheme. Up to nine lakh alone, up to fifteen lakh jointly."),
("ഒമ്പത് ലക്ഷത്തിന് മാസം അയ്യായിരത്തി അഞ്ഞൂറ്റി അൻപത് രൂപ. പതിനഞ്ച് ലക്ഷത്തിന് ഒമ്പതിനായിരത്തി ഇരുനൂറ്റി അൻപത് രൂപ.","Nine lakh gives five thousand five hundred and fifty rupees a month. Fifteen lakh gives nine thousand two hundred and fifty."),
("ആദ്യ വർഷം പിൻവലിക്കാൻ പറ്റില്ല. മൂന്ന് വർഷത്തിനുള്ളിൽ അവസാനിപ്പിച്ചാൽ രണ്ട് ശതമാനം, അതിന് ശേഷം ഒരു ശതമാനം കുറയ്ക്കും.","You cannot withdraw in the first year. Close it within three years and two percent is cut; after that, one percent."),
]),
("S10","ഉദാഹരണം 3: ഒരു ലക്ഷം, അഞ്ച് വർഷം","Example 3: ₹1 lakh for five years","Two shaded 3D glass jars fill with gold coins side by side, with parallax: 'NSC 7.7% → ₹1,44,903' and 'SBI FD 6.05% → ₹1,35,018'. Push-in on '+₹9,886'.",[
("ഇനി ഒരു ലക്ഷം രൂപ അഞ്ച് വർഷത്തേക്ക്, പലിശ അവസാനം ഒന്നിച്ച് എടുക്കുന്ന രീതിയിൽ.","Now one lakh rupees for five years, with all the interest taken together at the end."),
("നാഷണൽ സേവിങ്സ് സർട്ടിഫിക്കറ്റിൽ അത് ഒരു ലക്ഷത്തി നാൽപ്പത്തിനാലായിരത്തി തൊള്ളായിരത്തി മൂന്ന് രൂപയാകും.","In a National Savings Certificate it becomes one lakh forty-four thousand nine hundred and three rupees."),
("എസ് ബി ഐയുടെ അഞ്ച് വർഷത്തെ സാധാരണ എഫ് ഡിയിൽ ഒരു ലക്ഷത്തി മുപ്പത്തയ്യായിരത്തി പതിനെട്ട് രൂപ. വ്യത്യാസം ഏകദേശം പതിനായിരം രൂപ.","In SBI's five-year regular FD it is one lakh thirty-five thousand and eighteen rupees. The difference is nearly ten thousand rupees."),
]),
("S11","ഒരു വർഷത്തേക്ക് മാത്രമാണെങ്കിൽ?","Only for one year?","Two small shaded 3D coin piles, almost the same height: 'പോസ്റ്റ് ഓഫീസ് 1 വർഷം ≈ ₹7,081' vs 'SBI 1 വർഷം ≈ ₹6,660'. Then a lock icon '6 മാസം പിൻവലിക്കാൻ പറ്റില്ല'.",[
("ചെറിയ കാലത്തേക്ക് വ്യത്യാസം ചെറുതാണ്. ഒരു ലക്ഷത്തിന് ഒരു വർഷം പോസ്റ്റ് ഓഫീസിൽ ഏകദേശം ഏഴായിരത്തി എൺപത്തൊന്ന് രൂപ. എസ് ബി ഐയിൽ ആറായിരത്തി അറുനൂറ്റി അറുപത്.","For a short period the gap is small. One lakh for a year earns about seven thousand and eighty-one rupees at the post office, and six thousand six hundred and sixty at SBI."),
("വ്യത്യാസം നാനൂറ്റി ഇരുപത് രൂപ മാത്രം. പോസ്റ്റ് ഓഫീസ് ടൈം ഡെപ്പോസിറ്റ് ആദ്യത്തെ ആറ് മാസം പിൻവലിക്കാൻ പറ്റില്ല. ബാങ്ക് എഫ് ഡി സാധാരണ എപ്പോൾ വേണമെങ്കിലും പൊട്ടിക്കാം.","The difference is only four hundred and twenty rupees. A post office time deposit cannot be withdrawn in the first six months. A bank FD can usually be broken at any time."),
]),
("S12","പി പി എഫും സുകന്യയും വ്യത്യസ്തമാണ്","PPF and Sukanya are different","A shaded 3D split screen: left a padlock 'നിരക്ക് ലോക്ക്: SCSS, NSC, MIS, TD, KVP'; right a floating dial 'ഓരോ 3 മാസവും മാറും: PPF, സുകന്യ'. Then a tall 3D coin tower '₹40.68 ലക്ഷം'.",[
("ഒരു പ്രധാന വ്യത്യാസം. സീനിയർ സിറ്റിസൺ സ്കീം, എൻ എസ് സി, മന്ത്ലി ഇൻകം, ടൈം ഡെപ്പോസിറ്റ്, കിസാൻ വികാസ് പത്ര എന്നിവയിൽ, ചേരുന്ന ദിവസത്തെ നിരക്ക് കാലാവധി മുഴുവൻ കിട്ടും.","One important difference. In the Senior Citizens' Scheme, NSC, Monthly Income, time deposits and Kisan Vikas Patra, the rate on the day you join stays for the whole term."),
("പക്ഷേ പി പി എഫിലും സുകന്യയിലും, ഓരോ മൂന്ന് മാസത്തെയും പുതിയ നിരക്ക് മുഴുവൻ ബാലൻസിനും ബാധകമാണ്.","But in PPF and Sukanya, each quarter's new rate applies to the whole balance."),
("ഉദാഹരണത്തിന്, പി പി എഫിൽ വർഷം ഒന്നര ലക്ഷം രൂപ പതിനഞ്ച് വർഷം ഇട്ടാൽ, ഏഴ് ദശാംശം ഒന്ന് ശതമാനത്തിൽ ഏകദേശം നാൽപ്പത് ലക്ഷത്തി അറുപത്തെട്ടായിരം രൂപയാകും. ഇതിന്റെ പലിശയ്ക്ക് ടാക്സ് ഇല്ല.","For example, one and a half lakh rupees a year in PPF for fifteen years grows to about forty lakh sixty-eight thousand rupees at seven point one percent. The interest is tax-free."),
]),
("S13","ഡിസംബർ 31 വരെ കാത്തിരിക്കണോ?","Wait until 31 December?","A shaded 3D see-saw: left pan '3 ദിവസം കാത്തിരുന്നാൽ നഷ്ടം ≈ ₹674', right pan '+0.1% കിട്ടിയാൽ ₹1,000 / വർഷം'. Below: 'കൂടാതെയും ഇരിക്കാം · may not rise'.",[
("പുതിയ പണം ഇപ്പോൾ തന്നെ ഇടണോ, ജനുവരി വരെ കാക്കണോ? ഇങ്ങനെ കണക്കാക്കി നോക്കാം. ഇത് ഉപദേശമല്ല, ഒരു ആലോചന രീതി മാത്രം.","Put new money in now, or wait for January? Here is one way to work it out. This is not advice, just a way of thinking."),
("പത്ത് ലക്ഷം രൂപ മൂന്ന് ദിവസം വൈകി ഇട്ടാൽ, എട്ട് ദശാംശം രണ്ട് ശതമാനത്തിൽ നഷ്ടം ഏകദേശം അറുനൂറ്റി എഴുപത്തിനാല് രൂപ.","Putting ten lakh rupees in three days later loses about six hundred and seventy-four rupees of interest at eight point two percent."),
("നിരക്ക് പത്തിലൊന്ന് ശതമാനം കൂടിയാൽ, വർഷം ആയിരം രൂപ അധികം. അഞ്ച് വർഷം കൊണ്ട് അയ്യായിരം. പക്ഷേ നിരക്ക് മാറാതെയും ഇരിക്കാം.","If the rate rises by a tenth of a percent, that is a thousand rupees more a year, five thousand over five years. But the rate may not change at all."),
]),
("S14","സുരക്ഷ: അഞ്ച് ലക്ഷത്തിന്റെ കണക്ക്","Safety: the ₹5 lakh rule","A shaded 3D vault: 'പോസ്റ്റ് ഓഫീസ് · കേന്ദ്ര സർക്കാർ ഗ്യാരന്റി'. Then a bank card: 'ബാങ്ക് FD · ₹5 ലക്ഷം വരെ ഇൻഷുറൻസ് (DICGC)'. Then '₹12 ലക്ഷം ഒരു ബാങ്കിൽ → ₹7 ലക്ഷം ഇൻഷുറൻസ് ഇല്ല'.",[
("പോസ്റ്റ് ഓഫീസ് നിക്ഷേപങ്ങൾക്ക് കേന്ദ്ര സർക്കാരിന്റെ പിന്തുണയുണ്ട്. ബാങ്ക് എഫ് ഡിക്ക് ഒരു ബാങ്കിൽ ഒരാൾക്ക് അഞ്ച് ലക്ഷം രൂപ വരെ, പലിശ ഉൾപ്പെടെ, ഇൻഷുറൻസ് ഉണ്ട്.","Post office deposits are backed by the central government. A bank FD is insured up to five lakh rupees per person per bank, including interest."),
("ഒരു ബാങ്കിൽ പന്ത്രണ്ട് ലക്ഷം ഇട്ടാൽ, ഏഴ് ലക്ഷത്തിന് ഇൻഷുറൻസ് ഇല്ല. മൂന്ന് ബാങ്കുകളിൽ നാല് ലക്ഷം വീതം ഇട്ടാൽ മുഴുവനും ഇൻഷുർ ചെയ്യപ്പെടും.","Put twelve lakh in one bank and seven lakh of it is not insured. Four lakh each in three banks, and all of it is insured."),
("ചില സ്മോൾ ഫിനാൻസ് ബാങ്കുകൾ മുതിർന്നവർക്ക് എട്ടര ശതമാനത്തിന് മുകളിൽ നൽകുന്നുണ്ട്. അവിടെയും ഇൻഷുറൻസ് അഞ്ച് ലക്ഷം വരെ മാത്രം.","Some small finance banks pay seniors more than eight and a half percent. There too, insurance covers only up to five lakh."),
]),
("S15","ടാക്സ് മറക്കരുത്","Do not forget tax","Two shaded 3D cards: 'പലിശക്ക് ടാക്സ്: SCSS, MIS, TD, NSC, KVP, ബാങ്ക് FD' and 'ടാക്സ് ഇല്ല: PPF, സുകന്യ'.",[
("സീനിയർ സിറ്റിസൺ സ്കീം, മന്ത്ലി ഇൻകം, ടൈം ഡെപ്പോസിറ്റ്, എൻ എസ് സി, കിസാൻ വികാസ് പത്ര, ബാങ്ക് എഫ് ഡി: ഇവയുടെ പലിശ നിങ്ങളുടെ വരുമാനത്തിൽ ചേരും.","Senior Citizens' Scheme, Monthly Income, time deposits, NSC, Kisan Vikas Patra and bank FDs: their interest is added to your income."),
("പി പി എഫിന്റെയും സുകന്യയുടെയും പലിശക്ക് ടാക്സ് ഇല്ല. അതുകൊണ്ട് ടാക്സ് കഴിഞ്ഞുള്ള തുക താരതമ്യം ചെയ്യുക.","PPF and Sukanya interest is tax-free. So compare what is left after tax."),
]),
("S16","ആർക്ക് ഏത് സ്കീം?","Which scheme suits whom?","Five shaded 3D tiles, two at a time, each held 4 s: 'മാസവരുമാനം → MIS / SCSS', 'മകളുടെ ഭാവി → സുകന്യ', 'ദീർഘകാലം, ടാക്സ് ഇല്ല → PPF', 'ഇരട്ടിയാക്കാൻ → KVP (115 മാസം)', 'പെട്ടെന്ന് ആവശ്യം → ബാങ്ക് FD'.",[
("മാസം തോറുമോ മൂന്ന് മാസം കൂടുമ്പോഴോ വരുമാനം വേണ്ടവർക്ക് മന്ത്ലി ഇൻകം സ്കീമും സീനിയർ സിറ്റിസൺ സ്കീമും.","For a monthly or quarterly income, the Monthly Income Scheme and the Senior Citizens' Scheme."),
("പത്ത് വയസ്സിൽ താഴെയുള്ള മകളുടെ ഭാവിക്ക് സുകന്യ സമൃദ്ധി. ദീർഘകാലത്തേക്ക് ടാക്സ് ഇല്ലാത്ത സമ്പാദ്യത്തിന് പി പി എഫ്.","For a daughter under ten, Sukanya Samriddhi. For long-term tax-free savings, PPF."),
("കിസാൻ വികാസ് പത്രയിൽ ഇട്ട പണം നൂറ്റിപ്പതിനഞ്ച് മാസം കൊണ്ട്, അതായത് ഒമ്പത് വർഷവും ഏഴ് മാസവും കൊണ്ട്, ഇരട്ടിയാകും.","Money in Kisan Vikas Patra doubles in one hundred and fifteen months, that is nine years and seven months."),
("പെട്ടെന്ന് ആവശ്യം വന്നേക്കാവുന്ന പണത്തിന്, എളുപ്പം പിൻവലിക്കാവുന്ന ബാങ്ക് എഫ് ഡി.","For money you may need at short notice, a bank FD that is easy to withdraw."),
]),
("S17","ഇപ്പോൾ എന്ത് ചെയ്യാം?","What to do now","Four shaded 3D checklist cards, two at a time, each held 4 s: '1. ഡിസംബർ 31-ലെ പ്രഖ്യാപനം നോക്കുക', '2. മുതിർന്നവർ: SCSS vs സീനിയർ FD', '3. എമർജൻസി പണം ബാങ്കിൽ', '4. ₹5 ലക്ഷത്തിന് മുകളിൽ: വിഭജിക്കുക'. Ends on 'calcsouq.com'.",[
("ഒന്ന്: ഡിസംബർ മുപ്പത്തൊന്നിലെ പുതിയ നിരക്ക് പ്രഖ്യാപനം നോക്കുക. ജനുവരി ഒന്ന് മുതൽ ചേരുന്നവർക്ക് ആ നിരക്ക് കിട്ടും.","One: watch for the new rates announced by the thirty-first of December. Anyone who joins from the first of January gets that rate."),
("രണ്ട്: വീട്ടിലെ മുതിർന്നവർക്ക്, സീനിയർ സിറ്റിസൺ സ്കീമും ബാങ്കിന്റെ സീനിയർ എഫ് ഡിയും രൂപയിൽ താരതമ്യം ചെയ്യുക.","Two: for the elders at home, compare the Senior Citizens' Scheme and the bank's senior FD in rupees."),
("മൂന്ന്: പെട്ടെന്ന് ആവശ്യം വരുന്ന പണം, എപ്പോൾ വേണമെങ്കിലും എടുക്കാവുന്ന ബാങ്ക് എഫ് ഡിയിൽ വെക്കുക. നാല്: അഞ്ച് ലക്ഷത്തിന് മുകളിലുള്ള തുക ബാങ്കുകളിൽ വിഭജിക്കുക.","Three: keep money you may need suddenly in a bank FD you can break any time. Four: spread amounts above five lakh across banks."),
("നിങ്ങളുടെ സ്വന്തം തുക കാൽക്സൂക്ക് ഡോട്ട് കോമിലെ സൗജന്യ കാൽക്കുലേറ്ററിൽ നോക്കാം. ഈ വീഡിയോ വിദ്യാഭ്യാസത്തിന് മാത്രമാണ്, സാമ്പത്തിക ഉപദേശമല്ല.","Try your own amount in the free calculator at calcsouq dot com. This video is for education only, not financial advice."),
]),
("S18","നിങ്ങളുടെ കാര്യം?","Your turn","A large shaded 3D speech bubble in gold glass with the question; the comment icon pulses gently.",[
("നിങ്ങളുടെ വീട്ടിൽ ആരെങ്കിലും പോസ്റ്റ് ഓഫീസ് സ്കീമിൽ പണം ഇട്ടിട്ടുണ്ടോ? ഏത് സ്കീം? കമന്റിൽ എഴുതൂ.","Has anyone at your home put money in a post office scheme? Which one? Write in the comments."),
("ജനുവരിയിലെ പുതിയ നിരക്ക് വന്നാൽ, ഞങ്ങൾ ഷോർട്ട്സിൽ അറിയിക്കാം.","When the new January rates come, we will tell you in a Short."),
]),
("S19","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","End card held at least 12 s: big 'SUBSCRIBE ചെയ്യൂ' button, a bell, 'Instagram: @calcsouq', 'calcsouq.com'; right half kept calm for the end-screen video tile.",[
("ഇതുപോലെ പണത്തെക്കുറിച്ചുള്ള വ്യക്തമായ വിവരങ്ങൾക്കും പുതിയ അപ്ഡേറ്റുകൾക്കും ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","For clear money information and new updates like this, subscribe to the channel and press the bell icon."),
("ഞങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം പേജ് കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ. വീഡിയോ ഇഷ്ടപ്പെട്ടെങ്കിൽ ലൈക്ക് ചെയ്ത് വീട്ടിലെ മുതിർന്നവർക്ക് ഷെയർ ചെയ്യൂ. അടുത്ത വീഡിയോയിൽ കാണാം.","Follow our Instagram page, CalcSouq. If you liked the video, like it and share it with the elders at home. See you in the next video."),
]),
]
sc = {s[0]: [[m, e] for m, e in s[4]] for s in S}
json.dump(sc, open(H+"/scenes.json", "w"), ensure_ascii=False, indent=1)
n = {s[0]: sum(len(m) for m, e in s[4]) for s in S}; tot = sum(n.values())
CPS = 7312/487.84   # Malayalam characters per second of narration (same pace as the 23 and 25 Dec packs)
BROLL = {"S2": 4.5, "S7": 3.5, "S12": 3.5, "S17": 3.5}
t = 0; ch = []
for s in S:
    t += BROLL.get(s[0], 0); m, sec = divmod(int(t), 60); ch.append(f"{m}:{sec:02d} {s[1]} · {s[2]}")
    t += sum((len(x)+1)/CPS for x, e in s[4]) + 0.7
est = t + 12
md = [f"# Script: Post office interest from January 2027: will it rise? SCSS 8.2% vs bank FD after the RBI hike (Malayalam)\n",
      f"{tot} narration characters, {len(S)} scenes, about {t/60:.1f} min with 4 B-roll clips (estimated pace); about {est/60:.1f} min with a 12 s end card.\nNumbers: calc.py (output in calc_output.txt). Sources: sources.md. Narration with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\nGraphics: local 3D-style effects from the playbook in every scene (shaded reflective gold coins and bars, perspective tilt, parallax depth layers, slow push-in on key numbers). Reading pace: at most 2 new items at once, each held at least 3 s.\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m, e in s[4]]
md.append(f"""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, shortest length, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no hands, no text, no numbers, no logos, no brands, no signs.
1. After S1 (4.5 s): a desk calendar on a dark wooden desk, its pages slowly turning, warm lamp light, slow push-in.
2. Before S7 (3.5 s): an old red cylindrical letter box on a quiet rainy street at dusk, warm streetlight reflections, slow dolly (no writing on it).
3. Before S12 (3.5 s): gold coins slowly stacking into towers on dark reflective glass, soft rim light, slow orbit.
4. Before S17 (3.5 s): a heavy round steel vault door slowly closing in a dim vault, slow dolly.

## To finish (once credits are back)
1. **First check the rates announced for January–March 2027** (Ministry of Finance notice, due by 31 Dec 2026). If any rate changed, update calc.py, S1, S3, S5, S6, S7–S13, S16 and the thumbnail before generating. If rates are unchanged, change S1/S2/S6 wording from "will decide" to "has kept them unchanged", and S13 becomes "the rate is now known".
2. Check credits: narration {tot} characters + 1,000 spare + B-roll estimate.
3. Generate one take per scene (Mahendran J, Unkn6jPAqw7ltVslVduh, eleven_v3, ml, generations_count 1); save durations in audio.json; check one scene with eleven_scribe_v1.
4. Copy build/yt_long_gold_ml.py to build/yt_long_post_office_ml.py, point it at this folder and draw the scenes as described above.
5. Music: stock bed 1F1uylCu8eYwoCFakNud (203 s) repeated to cover the length; never let it run past the video.
6. Make captions-en.srt and captions-ml.srt from real durations (shifted by B-roll) and replace the estimated chapters in upload.md.
7. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md", "w").write("\n".join(md)); open(H+"/chapters_est.txt", "w").write("\n".join(ch)); print(n, tot, "est min", round(est/60, 2)); print("\n".join(ch))
