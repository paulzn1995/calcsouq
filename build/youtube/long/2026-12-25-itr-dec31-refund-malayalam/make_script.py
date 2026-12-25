"""Writes scenes.json + script.md + chapters_est.txt. Run: python3 make_script.py
Numbers come from calc.py (calc_output.txt). Facts: sources.md."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
S = [
("S1","റിട്ടേൺ ഫയൽ ചെയ്തില്ലേ? റീഫണ്ട് പോകുമോ?","Return not filed? Will you lose the refund?","'₹30,000' in shaded, reflective 3D gold numerals within the first 3 s, slow push-in; under it 'ബാങ്ക് പിടിച്ച TDS · tax the bank kept'. Then a 3D desk calendar with '31 DEC' circled, parallax background of soft lights.",[
("ബാങ്ക് പിടിച്ചുവെച്ച മുപ്പതിനായിരം രൂപ. അത് തിരികെ കിട്ടാൻ ഡിസംബർ മുപ്പത്തൊന്ന് വരെ മാത്രമാണ് സമയം.","Thirty thousand rupees kept back by the bank. You have only until the thirty-first of December to get it back."),
("ജൂലൈയിൽ ഇൻകം ടാക്സ് റിട്ടേൺ ഫയൽ ചെയ്യാൻ മറന്നുപോയ ഒരുപാട് കുടുംബങ്ങളുണ്ട്. അവർക്ക് ഇത് അവസാനത്തെ അവസരമാണ്.","Many families forgot to file their income tax return in July. For them, this is the last chance."),
("ഈ വീഡിയോ കഴിയുമ്പോൾ, ഡിസംബർ മുപ്പത്തൊന്ന് കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും, എത്ര പിഴ വരും, റീഫണ്ട് എങ്ങനെ രക്ഷിക്കാം, ഇപ്പോൾ എന്ത് ചെയ്യണം എന്ന് നിങ്ങൾക്ക് മനസ്സിലാകും.","By the end of this video you will know what happens after the thirty-first of December, how much the fee is, how to save your refund and what to do now."),
]),
("S2","ബിലേറ്റഡ് റിട്ടേൺ എന്താണ്?","What is a belated return?","A 3D timeline bar slides in with perspective: '31 JUL 2026 · സാധാരണ അവസാന തീയതി' then '31 DEC 2026 · ബിലേറ്റഡ് റിട്ടേൺ'. A gold marker moves along it.",[
("രണ്ടായിരത്തി ഇരുപത്തഞ്ച്, ഇരുപത്താറ് സാമ്പത്തിക വർഷത്തെ വരുമാനത്തിന്റെ റിട്ടേൺ, ശമ്പളക്കാർക്ക് സാധാരണ ജൂലൈ മുപ്പത്തൊന്നിനകം നൽകണമായിരുന്നു.","For income of the financial year twenty twenty-five to twenty-six, salaried people normally had to file by the thirty-first of July."),
("അത് കഴിഞ്ഞ് നൽകുന്നതിനെയാണ് ബിലേറ്റഡ് റിട്ടേൺ, അതായത് വൈകിയ റിട്ടേൺ, എന്ന് പറയുന്നത്.","A return filed after that is called a belated return, which simply means a late return."),
("പോർട്ടലിൽ ഇതിനെ അസസ്മെന്റ് വർഷം രണ്ടായിരത്തി ഇരുപത്താറ്, ഇരുപത്തേഴ് എന്നാണ് കാണിക്കുക. പേര് കണ്ട് ആശയക്കുഴപ്പം വേണ്ട.","On the portal this shows as assessment year twenty twenty-six to twenty-seven. Do not let the name confuse you."),
("ഈ വർഷം അതിനുള്ള അവസാന തീയതി ഡിസംബർ മുപ്പത്തൊന്നാണ്. അതിന് ശേഷം സാധാരണ റിട്ടേൺ ഫയൽ ചെയ്യാൻ പറ്റില്ല.","This year the last date for it is the thirty-first of December. After that, an ordinary return can no longer be filed."),
]),
("S3","ഇത് ആർക്കൊക്കെ ബാധകം?","Who should care?","Three shaded 3D cards drop in one at a time (two on screen at once at most): 'FD പലിശയിൽ TDS', 'ശമ്പളത്തിൽ TDS', 'വാടക / ഓഹരി / ഭൂമി വിൽപന'.",[
("ബാങ്ക് എഫ് ഡി പലിശയിൽ നിന്ന് ടി ഡി എസ് പിടിച്ചവർ. ശമ്പളത്തിൽ നിന്ന് കൂടുതൽ ടാക്സ് പോയവർ.","People whose bank deducted TDS from FD interest. People who had too much tax taken from their salary."),
("വാടക, എഫ് ഡി പലിശ, ഓഹരി അല്ലെങ്കിൽ ഭൂമി വിറ്റ ലാഭം പോലെ മറ്റ് വരുമാനം ഉള്ളവർ.","People with other income, such as rent, FD interest, or a gain from selling shares or land."),
("ഇവരിൽ ചിലർക്ക് പണം തിരികെ കിട്ടാനുണ്ട്. ചിലർക്ക് ടാക്സ് അടയ്ക്കാനുണ്ട്. രണ്ട് കൂട്ടർക്കും ഡിസംബർ മുപ്പത്തൊന്ന് പ്രധാനമാണ്.","Some of them have money to get back. Some have tax to pay. For both, the thirty-first of December matters."),
]),
("S4","ഉദാഹരണം 1: അമ്മയുടെ എഫ് ഡി","Example 1: a retired mother's FD","A shaded 3D bank passbook opens: 'FD പലിശ ₹3,00,000', then a gold coin stack is split: '10% TDS = ₹30,000'. Next: 'ടാക്സ് ₹0 → റീഫണ്ട് ₹30,000' with a slow push-in.",[
("റിട്ടയർ ചെയ്ത ഒരു അമ്മയെ എടുക്കാം. ഒരു ബാങ്കിലെ എഫ് ഡിയിൽ നിന്ന് വർഷം മൂന്ന് ലക്ഷം രൂപ പലിശ. വേറെ വരുമാനമില്ല.","Take a retired mother. Three lakh rupees of interest in a year from FDs at one bank. No other income."),
("മുതിർന്ന പൗരന്മാർക്ക് ഒരു ബാങ്കിൽ നിന്നുള്ള പലിശ ഒരു ലക്ഷം രൂപ കടന്നാൽ, ബാങ്ക് പത്ത് ശതമാനം ടി ഡി എസ് പിടിക്കും. ഇവിടെ അത് മുപ്പതിനായിരം രൂപ.","For senior citizens, once interest from one bank crosses one lakh rupees, the bank deducts ten percent TDS. Here that is thirty thousand rupees."),
("പക്ഷേ പുതിയ ടാക്സ് രീതിയിൽ നാല് ലക്ഷം രൂപ വരെ വരുമാനത്തിന് ടാക്സ് ഇല്ല. അപ്പോൾ അമ്മയുടെ ടാക്സ് പൂജ്യം.","But under the new tax regime there is no tax on income up to four lakh rupees. So her tax is zero."),
("റിട്ടേൺ ഫയൽ ചെയ്താൽ ആ മുപ്പതിനായിരം രൂപ മുഴുവൻ റീഫണ്ടായി തിരികെ കിട്ടാം. വൈകിയതിനുള്ള ഫീസ്, ഉണ്ടെങ്കിൽ, പരമാവധി ആയിരം രൂപ മാത്രം.","If she files a return, the full thirty thousand rupees can come back as a refund. The late fee, if any, is at most one thousand rupees."),
]),
("S5","ഡിസംബർ 31 കഴിഞ്ഞാൽ റീഫണ്ട്?","After 31 December, the refund?","A shaded 3D vault door slowly closes on a stack of gold coins labelled '₹30,000'. Two cards: 'ITR-U: റീഫണ്ട് ഇല്ല', 'Condonation: ഉറപ്പില്ല'.",[
("ഡിസംബർ മുപ്പത്തൊന്ന് കഴിഞ്ഞാൽ ബാക്കിയുള്ള വഴി അപ്ഡേറ്റഡ് റിട്ടേൺ, അതായത് ഐ ടി ആർ യു, ആണ്.","After the thirty-first of December, the way left is the updated return, called ITR-U."),
("പക്ഷേ ഐ ടി ആർ യു വഴി റീഫണ്ട് ചോദിക്കാൻ പറ്റില്ല. അത് കൂടുതൽ ടാക്സ് അടയ്ക്കാനുള്ള വഴിയാണ്.","But you cannot claim a refund through ITR-U. It is a route for paying more tax."),
("പിന്നെയുള്ളത്, വൈകിയ റിട്ടേൺ സ്വീകരിക്കണമെന്ന് ടാക്സ് വകുപ്പിനോട് പ്രത്യേക അപേക്ഷ നൽകലാണ്. അത് സമയമെടുക്കും, അനുവദിക്കുമെന്ന് ഉറപ്പുമില്ല.","What remains is a special request asking the tax department to accept a late return. It takes time, and approval is not guaranteed."),
("അതുകൊണ്ട്, റീഫണ്ട് കിട്ടാനുള്ളവർ ഡിസംബർ മുപ്പത്തൊന്നിന് മുമ്പ് ഫയൽ ചെയ്യുന്നതാണ് ഏറ്റവും എളുപ്പമുള്ള വഴി.","So for anyone due a refund, filing before the thirty-first of December is by far the easiest way."),
]),
("S6","വൈകിയതിനുള്ള ഫീസ്","The late fee","Two shaded 3D price tags swing in with perspective: '₹1,000 · വരുമാനം ₹5 ലക്ഷം വരെ' and '₹5,000 · ₹5 ലക്ഷത്തിന് മുകളിൽ'.",[
("ഇപ്പോൾ ബിലേറ്റഡ് റിട്ടേൺ നൽകുമ്പോൾ ഒരു ലേറ്റ് ഫീസ് ഉണ്ട്.","When you file a belated return now, there is a late fee."),
("ആകെ വരുമാനം അഞ്ച് ലക്ഷം രൂപ വരെയാണെങ്കിൽ ആയിരം രൂപ. അതിന് മുകളിലാണെങ്കിൽ അയ്യായിരം രൂപ.","If total income is up to five lakh rupees, it is one thousand rupees. Above that, it is five thousand rupees."),
("അടയ്ക്കാനുള്ള ടാക്സ് ഉണ്ടെങ്കിൽ, ഓരോ മാസത്തിനും ഒരു ശതമാനം പലിശ കൂടി വരും.","If there is tax still to pay, interest of one percent for each month is added too."),
]),
("S7","ഉദാഹരണം 2: ശമ്പളവും എഫ് ഡി പലിശയും","Example 2: salary plus FD interest","A 3D ledger card builds line by line (two lines at a time): 'ശമ്പളം ₹10,00,000', 'FD പലിശ ₹4,00,000', then 'ആകെ ടാക്സ് ₹81,900', 'ബാങ്ക് പിടിച്ചത് ₹40,000', and a glowing total 'ഇനി അടയ്ക്കാൻ ₹41,900'.",[
("ഇനി രാജേഷിനെ നോക്കാം. പത്ത് ലക്ഷം രൂപ ശമ്പളം. കൂടാതെ എഫ് ഡിയിൽ നിന്ന് നാല് ലക്ഷം രൂപ പലിശ.","Now look at Rajesh. A salary of ten lakh rupees. On top of that, four lakh rupees of interest from FDs."),
("ശമ്പളം മാത്രം നോക്കിയാൽ ടാക്സ് ഇല്ലാത്തതുകൊണ്ട്, കമ്പനി ടി ഡി എസ് പിടിച്ചില്ല. ബാങ്ക് പലിശയിൽ നിന്ന് നാൽപ്പതിനായിരം രൂപ പിടിച്ചു.","Since the salary alone has no tax, his employer deducted no TDS. The bank deducted forty thousand rupees from the interest."),
("രണ്ടും ചേർത്താൽ, എഴുപത്തയ്യായിരം രൂപ സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ കഴിഞ്ഞ്, ടാക്സ് എൺപത്തൊന്നായിരത്തി തൊള്ളായിരം രൂപ.","Put together, after the seventy-five thousand rupee standard deduction, the tax is eighty-one thousand, nine hundred rupees."),
("ബാങ്ക് പിടിച്ചത് കുറച്ചാൽ, ഇനിയും അടയ്ക്കാനുള്ളത് നാൽപ്പത്തൊന്നായിരത്തി തൊള്ളായിരം രൂപ.","Take away what the bank kept, and forty-one thousand, nine hundred rupees is still to pay."),
]),
("S8","ഇപ്പോൾ അടച്ചാൽ, പിന്നെ അടച്ചാൽ","Pay now or pay later","Two shaded 3D gold bars side by side on a reflective floor, camera slowly orbits: left 'ഇപ്പോൾ · ~₹49,000', right 'ITR-U · + ₹10,475 മുതൽ'. Then a small chip '25% → 70%'.",[
("ഡിസംബർ മുപ്പത്തൊന്നിനകം ഫയൽ ചെയ്താൽ: ബാക്കി ടാക്സ്, ഏകദേശം രണ്ടായിരത്തി നൂറ് രൂപ പലിശ, അയ്യായിരം രൂപ ഫീസ്. ആകെ ഏകദേശം നാൽപ്പത്തൊമ്പതിനായിരം രൂപ.","If he files by the thirty-first of December: the remaining tax, about two thousand, one hundred rupees of interest and a five thousand rupee fee. About forty-nine thousand rupees in all."),
("അഡ്വാൻസ് ടാക്സ് അടയ്ക്കാത്തതിന് കുറച്ച് പലിശ കൂടി വരാം.","A little more interest can be added for not paying advance tax."),
("ഫയൽ ചെയ്യാതിരുന്നാൽ, പിന്നീട് ഐ ടി ആർ യു വഴി അടയ്ക്കുമ്പോൾ, ടാക്സിന്റെയും പലിശയുടെയും മേൽ ഇരുപത്തഞ്ച് ശതമാനം മുതൽ എഴുപത് ശതമാനം വരെ അധിക ടാക്സ് വരും.","If he does not file, and pays later through ITR-U, there is an additional tax of twenty-five to seventy percent on the tax and interest."),
("ഏറ്റവും കുറഞ്ഞ ഇരുപത്തഞ്ച് ശതമാനം ആണെങ്കിൽ പോലും, പതിനായിരത്തി നാനൂറ്റി എഴുപത്തഞ്ച് രൂപയിൽ കൂടുതൽ അധികം. വൈകുംതോറും അത് കൂടും.","Even at the lowest rate, twenty-five percent, that is more than ten thousand, four hundred and seventy-five rupees extra. The later it is, the more it grows."),
]),
("S9","വൈകിയ റിട്ടേണിന്റെ രണ്ട് പരിമിതികൾ","Two limits of a late return","Two shaded 3D padlocks drop in one after another: 'പഴയ ടാക്സ് രീതി ഇല്ല' and 'നഷ്ടം അടുത്ത വർഷത്തേക്ക് ഇല്ല (വീട് ഒഴികെ)'.",[
("ഒന്ന്: വൈകിയ റിട്ടേണിൽ പഴയ ടാക്സ് രീതി തിരഞ്ഞെടുക്കാൻ പറ്റില്ല. പുതിയ രീതിയിൽ തന്നെ കണക്കാക്കണം.","One: in a late return you cannot choose the old tax regime. It has to be worked out under the new regime."),
("അതുകൊണ്ട് എൺപത് സി പോലുള്ള പഴയ ഇളവുകൾ കണക്കാക്കിയിരുന്നവർ ഇത് ശ്രദ്ധിക്കണം.","So people who counted on old deductions such as section eighty C should note this."),
("രണ്ട്: ഓഹരിയിലോ ബിസിനസിലോ ഉണ്ടായ നഷ്ടം അടുത്ത വർഷങ്ങളിലേക്ക് കൊണ്ടുപോകാൻ പറ്റില്ല. വീടിന്റെ നഷ്ടം മാത്രം ഒഴിവ്.","Two: losses from shares or business cannot be carried forward to later years. Only a house property loss is an exception."),
]),
("S10","ഫയൽ ചെയ്തവർക്കും ഒരു തീയതി","A date for those who already filed","A 3D calendar flips from '31 DEC · ഫീസ് ₹0' to '1 JAN – 31 MAR · ഫീസ് ₹1,000 / ₹5,000'. A gold pencil corrects a line on a return form (no real form, no logos).",[
("റിട്ടേൺ ഫയൽ ചെയ്തവരും കേൾക്കണം. എന്തെങ്കിലും വിട്ടുപോയെങ്കിൽ റിവൈസ്ഡ് റിട്ടേൺ നൽകി തിരുത്താം.","Those who have already filed should listen too. If something was missed, you can correct it with a revised return."),
("ഈ വർഷത്തെ ബജറ്റ് തിരുത്താനുള്ള സമയം മാർച്ച് മുപ്പത്തൊന്ന് വരെ നീട്ടി. പക്ഷേ ഡിസംബർ മുപ്പത്തൊന്ന് വരെ മാത്രമാണ് ഫീസില്ലാതെ.","This year's budget extended the time to revise until the thirty-first of March. But it is free only until the thirty-first of December."),
("ജനുവരി ഒന്ന് മുതൽ തിരുത്തിയാൽ, വരുമാനം അഞ്ച് ലക്ഷം വരെ ആയിരം രൂപ, അതിന് മുകളിൽ അയ്യായിരം രൂപ ഫീസ്. ടാക്സ് കൂടുതലുണ്ടെങ്കിൽ അതും.","Revise from the first of January, and the fee is one thousand rupees for income up to five lakh, or five thousand above that. Plus any extra tax."),
]),
("S11","ആദ്യം ഇത് നോക്കുക: AIS","Check this first: AIS","A shaded 3D tablet tilts in showing simple generic rows (no portal logo): 'FD പലിശ', 'TDS', 'ശമ്പളം', 'ഓഹരി വിൽപന'. A gold tick appears beside each row, one at a time.",[
("ഇൻകം ടാക്സ് പോർട്ടലിൽ എ ഐ എസ്, അതായത് ആനുവൽ ഇൻഫർമേഷൻ സ്റ്റേറ്റ്മെന്റ്, ഉണ്ട്.","The income tax portal has the AIS, the Annual Information Statement."),
("ബാങ്ക് പലിശ, പിടിച്ച ടി ഡി എസ്, ഓഹരി വിൽപന പോലെ ടാക്സ് വകുപ്പിന് അറിയാവുന്ന കാര്യങ്ങൾ അതിൽ കാണാം.","It shows what the tax department already knows, such as bank interest, TDS deducted and share sales."),
("ഒപ്പം കമ്പനി തരുന്ന ഫോം പതിനാറും ബാങ്കിന്റെ പലിശ സർട്ടിഫിക്കറ്റും കയ്യിൽ വെക്കുക.","Also keep the Form 16 from your employer and the bank's interest certificate at hand."),
("ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അത് നോക്കി, നിങ്ങളുടെ കണക്കുമായി ഒത്തുനോക്കുക. പൊരുത്തക്കേട് ഉണ്ടെങ്കിൽ നോട്ടീസ് വരാം.","Look at it before you file and match it with your own figures. A mismatch can bring a notice."),
]),
("S12","ഫയൽ ചെയ്യാനുള്ള വഴി","How to file","Four shaded 3D step tiles appear two at a time with a gold path joining them: '1 PAN വെച്ച് ലോഗിൻ', '2 AY 2026-27 · 139(4)', '3 ടാക്സ് ഉണ്ടെങ്കിൽ ആദ്യം അടയ്ക്കുക', '4 30 ദിവസത്തിനകം e-verify'.",[
("പാൻ നമ്പർ വെച്ച് ഇൻകം ടാക്സ് പോർട്ടലിൽ ലോഗിൻ ചെയ്യുക. അസസ്മെന്റ് വർഷം രണ്ടായിരത്തി ഇരുപത്താറ്, ഇരുപത്തേഴ് തിരഞ്ഞെടുക്കുക.","Log in to the income tax portal with your PAN. Choose assessment year twenty twenty-six to twenty-seven."),
("ഫയൽ ചെയ്യുന്ന വിഭാഗം ബിലേറ്റഡ്, സെക്ഷൻ നൂറ്റിമുപ്പത്തൊമ്പത് നാല്. ടാക്സും ഫീസും അടയ്ക്കാനുണ്ടെങ്കിൽ ആദ്യം അത് അടയ്ക്കുക.","Choose the filing type belated, section one thirty-nine four. If tax and fee are due, pay them first."),
("ഫയൽ ചെയ്തിട്ട് മുപ്പത് ദിവസത്തിനകം ഇ വെരിഫൈ ചെയ്യണം. ആധാർ ഒ ടി പി മതി. ചെയ്തില്ലെങ്കിൽ റിട്ടേൺ സാധുവാകില്ല.","After filing, you must e-verify within thirty days. An Aadhaar OTP is enough. Without it, the return is not valid."),
("സംശയമുണ്ടെങ്കിൽ ഒരു ടാക്സ് പ്രൊഫഷണലിന്റെ സഹായം തേടുക. പക്ഷേ അവസാന ദിവസത്തേക്ക് മാറ്റിവെക്കരുത്.","If in doubt, take help from a tax professional. But do not leave it to the last day."),
]),
("S13","മൂന്ന് സംശയങ്ങൾ","Three common doubts","Three shaded 3D question cards flip over one at a time (two on screen at most): 'ടാക്സ് ഇല്ല, ഫയൽ ചെയ്യണോ?', 'റീഫണ്ട് ഏത് അക്കൗണ്ടിൽ?', 'ഡിസംബർ 31 മിസ്സായാൽ?'.",[
("ആദ്യ സംശയം: ടാക്സ് ഇല്ലെങ്കിൽ ഫയൽ ചെയ്യണോ? പിടിച്ച ടി ഡി എസ് തിരികെ വേണമെങ്കിൽ റിട്ടേൺ ഫയൽ ചെയ്തേ പറ്റൂ. അതില്ലാതെ റീഫണ്ട് വരില്ല.","First doubt: if there is no tax, do I need to file? If you want the TDS back, you must file a return. Without it, no refund comes."),
("രണ്ടാമത്: റീഫണ്ട് ഏത് അക്കൗണ്ടിൽ വരും? പോർട്ടലിൽ പ്രീ വാലിഡേറ്റ് ചെയ്ത, പാനുമായി ബന്ധിപ്പിച്ച ബാങ്ക് അക്കൗണ്ടിലേക്ക് മാത്രം. ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അത് ഉറപ്പാക്കുക.","Second: which account does the refund go to? Only to a bank account that is pre-validated on the portal and linked to your PAN. Make sure of that before you file."),
("മൂന്നാമത്: ഡിസംബർ മുപ്പത്തൊന്ന് മിസ്സായാൽ എല്ലാം തീർന്നോ? ടാക്സ് അടയ്ക്കാനുള്ളവർക്ക് നാല് വർഷം വരെ ഐ ടി ആർ യു നൽകാം. പക്ഷേ നമ്മൾ കണ്ടതുപോലെ, അത് കൂടുതൽ ചെലവേറിയതാണ്, റീഫണ്ടും കിട്ടില്ല.","Third: if I miss the thirty-first of December, is it all over? Those who owe tax can file ITR-U for up to four years. But as we saw, it costs more, and no refund comes through it."),
]),
("S14","ജനുവരി 1 മുതൽ മറ്റ് രണ്ട് മാറ്റങ്ങൾ","Two more changes from 1 January","Two 3D phone mock-ups (generic, no logos): one with an SMS bubble crossed softly 'SMS ≤ ₹500 · ബാങ്കിന് തീരുമാനിക്കാം', one with a SIM card glowing 'പുതിയ അക്കൗണ്ട്: SIM ഫോണിൽ വേണം'.",[
("ജനുവരി ഒന്ന് മുതൽ അഞ്ഞൂറ് രൂപയോ അതിൽ കുറവോ ഉള്ള ഇടപാടുകൾക്ക് എസ് എം എസ് അയക്കണോ എന്ന് ബാങ്കുകൾക്ക് തീരുമാനിക്കാം. അതിന് മുകളിൽ എസ് എം എസ് നിർബന്ധം.","From the first of January, banks can decide whether to send an SMS for transactions of five hundred rupees or less. Above that, an SMS is still required."),
("മെസേജിങ് ആപ്പുകളിൽ പുതിയ അക്കൗണ്ട് തുടങ്ങാൻ, രജിസ്റ്റർ ചെയ്ത സിം ആ ഫോണിൽ ഉണ്ടാകണം. നിലവിലുള്ള അക്കൗണ്ടുകൾ പെട്ടെന്ന് നിൽക്കില്ല.","To open a new account on messaging apps, the registered SIM must be in that phone. Existing accounts will not stop suddenly."),
("ഇതിനൊപ്പം ആർ ബി ഐയുടെ തട്ടിപ്പ് നഷ്ടപരിഹാര നിയമവും വരുന്നുണ്ട്. അതിനെക്കുറിച്ച് ഞങ്ങൾ വേറെ ഒരു വീഡിയോ ചെയ്യുന്നുണ്ട്.","The RBI's fraud compensation rule also arrives with these. We are making a separate video on that."),
]),
("S15","അടുത്ത വർഷം ഇത് ആവർത്തിക്കാതിരിക്കാൻ","So it does not happen next year","A shaded 3D form card '15H / 15G' slides onto a bank counter (generic), then a calendar card '31 JUL' with a gold bell.",[
("ടാക്സ് വരാത്ത മുതിർന്ന പൗരന്മാർക്ക്, വർഷത്തിന്റെ തുടക്കത്തിൽ ബാങ്കിൽ ഫോം പതിനഞ്ച് എച്ച് നൽകി ടി ഡി എസ് ഒഴിവാക്കാം. അറുപത് വയസ്സിൽ താഴെയുള്ളവർക്ക് ഫോം പതിനഞ്ച് ജി.","Senior citizens with no tax to pay can give the bank Form 15H at the start of the year to avoid TDS. Those under sixty use Form 15G."),
("പക്ഷേ ആകെ വരുമാനത്തിന് ടാക്സ് വരുമെങ്കിൽ ഈ ഫോം നൽകരുത്.","But do not give this form if your total income will be taxable."),
("ഏറ്റവും നല്ലത്, ജൂലൈ മുപ്പത്തൊന്നിന് മുമ്പ് തന്നെ റിട്ടേൺ ഫയൽ ചെയ്യുന്നതാണ്. അപ്പോൾ ഫീസുമില്ല, ഈ പരിമിതികളുമില്ല.","Best of all, file the return before the thirty-first of July. Then there is no fee and none of these limits."),
]),
("S16","ഇപ്പോൾ എന്ത് ചെയ്യാം?","What to do now","A 3D checklist on a dark glass card; four items tick in two at a time: 'AIS നോക്കുക', 'ടാക്സ് / റീഫണ്ട് കണക്കാക്കുക', '31 DEC-ന് മുമ്പ് ഫയൽ ചെയ്യുക', '30 ദിവസത്തിനകം e-verify'.",[
("ഒന്ന്: ഇന്ന് തന്നെ എ ഐ എസ് നോക്കുക. രണ്ട്: റീഫണ്ടാണോ ടാക്സാണോ എന്ന് കണക്കാക്കുക.","One: look at your AIS today. Two: work out whether you are due a refund or owe tax."),
("മൂന്ന്: ഡിസംബർ മുപ്പത്തൊന്നിന് മുമ്പ് ഫയൽ ചെയ്യുക. അവസാന ദിവസങ്ങളിൽ പോർട്ടൽ തിരക്കാകാം. നാല്: മുപ്പത് ദിവസത്തിനകം ഇ വെരിഫൈ ചെയ്യുക.","Three: file before the thirty-first of December. The portal can get busy in the last days. Four: e-verify within thirty days."),
("വീട്ടിലെ മുതിർന്നവരുടെ എഫ് ഡി ടി ഡി എസ് കൂടി ഒന്ന് നോക്കിക്കോളൂ. ഈ വീഡിയോ വിദ്യാഭ്യാസത്തിന് മാത്രമാണ്, ടാക്സ് ഉപദേശമല്ല.","Also check the FD TDS of the elders at home. This video is for education only, not tax advice."),
]),
("S17","നിങ്ങളുടെ കാര്യം?","Your turn","A large shaded 3D speech bubble in gold glass with the question; the comment icon pulses gently.",[
("നിങ്ങളുടെ വീട്ടിൽ ആർക്കെങ്കിലും ടി ഡി എസ് റീഫണ്ട് കിട്ടാനുണ്ടോ? ഈ വർഷം റിട്ടേൺ ഫയൽ ചെയ്തോ? കമന്റിൽ എഴുതൂ.","Is anyone at your home due a TDS refund? Did you file a return this year? Write in the comments."),
("ഈ വീഡിയോ ആ കുടുംബാംഗത്തിന് ഷെയർ ചെയ്യാൻ മറക്കരുത്. ഡിസംബർ മുപ്പത്തൊന്നിന് മുമ്പ് അവർക്ക് ഉപകാരപ്പെടും.","Do not forget to share this video with that family member. It will help them before the thirty-first of December."),
]),
("S18","SUBSCRIBE ചെയ്യൂ","Subscribe and follow","End card held at least 12 s: big 'SUBSCRIBE ചെയ്യൂ' button, a bell, 'Instagram: @calcsouq', 'calcsouq.com'; right half kept calm for the end-screen video tile.",[
("ഇതുപോലെ പണവുമായി ബന്ധപ്പെട്ട വ്യക്തമായ വിവരങ്ങൾക്ക് ഈ ചാനൽ സബ്സ്ക്രൈബ് ചെയ്യൂ, ബെൽ ഐക്കൺ അമർത്തൂ.","For clear information about money like this, subscribe to the channel and press the bell icon."),
("ഞങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം പേജ് കാൽക്സൂക്ക് ഫോളോ ചെയ്യൂ. വീഡിയോ ഇഷ്ടപ്പെട്ടെങ്കിൽ ലൈക്ക് ചെയ്ത് കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ. അടുത്ത വീഡിയോയിൽ കാണാം.","Follow our Instagram page, CalcSouq. If you liked the video, like it and share it with friends. See you in the next video."),
]),
]
sc = {s[0]: [[m, e] for m, e in s[4]] for s in S}
json.dump(sc, open(H+"/scenes.json", "w"), ensure_ascii=False, indent=1)
n = {s[0]: sum(len(m) for m, e in s[4]) for s in S}; tot = sum(n.values())
CPS = 7312/487.84   # Malayalam characters per second of narration (23 Nov video pace, same as the 23 Dec pack)
BROLL = {"S2": 4.5, "S5": 3.5, "S9": 3.5, "S14": 3.5}
t = 0; ch = []
for s in S:
    t += BROLL.get(s[0], 0); m, sec = divmod(int(t), 60); ch.append(f"{m}:{sec:02d} {s[1]} · {s[2]}")
    t += sum((len(x)+1)/CPS for x, e in s[4]) + 0.7
est = t + 12
md = [f"# Script: ITR not filed? Belated return last date 31 December 2026, refund, ₹5,000 fee, revised return (Malayalam)\n",
      f"{tot} narration characters, {len(S)} scenes, about {t/60:.1f} min with 4 B-roll clips (estimated pace); about {est/60:.1f} min with a 12 s end card.\nNumbers: calc.py (output in calc_output.txt). Sources: sources.md. Narration with English subtitles: scenes.json (same format as build/yt_long_gold_ml.py).\nGraphics: local 3D-style effects from the playbook in every scene (shaded reflective gold coins and bars, perspective tilt, parallax depth layers, slow push-in on key numbers). Reading pace: at most 2 new items at once, each held at least 3 s.\n"]
for s in S:
    md.append(f"\n## {s[0]} · {s[1]} · {s[2]} ({n[s[0]]} characters)\nOn screen: {s[3]}\n"); md += [f"- {m}\n  - {e}" for m, e in s[4]]
md.append(f"""
## 3D B-roll (not generated; 4 clips, 16:9, 1080p, shortest length, no audio)
Add to every prompt: photoreal 3D render, slow camera move, no people, no faces, no hands, no text, no numbers, no logos, no brands.
1. After S1 (4.5 s): a desk calendar page on a dark wooden desk, pages slowly turning to the last page of the year, warm lamp light, slow push-in.
2. Before S5 (3.5 s): a heavy round steel vault door slowly closing in a dim bank vault, gold coins on a shelf inside, slow dolly.
3. Before S9 (3.5 s): two brass padlocks resting on a stack of paper files on dark glass, soft light sweep.
4. Before S14 (3.5 s): a modern smartphone lying on a dark table, screen glowing softly with abstract shapes only, a SIM card beside it, slow orbit.

## To finish (only if credits arrive before 31 Dec; after that the video is out of date)
1. Check credits: narration {tot} characters + 1,000 spare + B-roll estimate.
2. Generate one take per scene (Mahendran J, Unkn6jPAqw7ltVslVduh, eleven_v3, ml, generations_count 1); save durations in audio.json; check one scene with eleven_scribe_v1.
3. Copy build/yt_long_gold_ml.py to build/yt_long_itr_dec31_ml.py, point it at this folder and draw the scenes as described above.
4. Music: stock bed 1F1uylCu8eYwoCFakNud (203 s) repeated to cover the length; never let it run past the video.
5. Make captions-en.srt and captions-ml.srt from real durations (shifted by B-roll) and replace the estimated chapters in upload.md.
6. Make and queue the Instagram teaser only once the video is ready.
""")
open(H+"/script.md", "w").write("\n".join(md)); open(H+"/chapters_est.txt", "w").write("\n".join(ch)); print(n, tot, "est min", round(est/60, 2)); print("\n".join(ch))
