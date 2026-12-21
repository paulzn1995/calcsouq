# Sources (checked 21 Dec 2026)

| Fact in the video | Sources |
|---|---|
| RBI directions of 24 June 2026 apply to electronic transactions on or after 1 Jan 2027 | [RBI, commercial banks](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13543&Mode=0), [MediaNama](https://www.medianama.com/2026/06/223-rbi-final-amendment-directions-limiting-customer-liability-digital-transactions-effect-2027/), [Moneylife](https://www.moneylife.in/article/rbi-notifies-digital-fraud-compensation-rules-gives-banks-more-time-delays-rollout/80882.html) |
| Bank at fault: zero liability whenever reported. Third party at fault: zero liability if reported within 5 calendar days, otherwise the bank's policy. Customer negligence: customer bears the loss until reporting, bank after | RBI paras 76L–76O (above), MediaNama, [CorpLawUpdates](https://www.corplawupdates.in/updates/rbi-fraudulent-ebt-customer-protection-compensation-directions) |
| The bank must prove customer liability | RBI para 76K, MediaNama |
| Compensation: gross loss up to ₹50,000; 85% of net loss or ₹25,000, whichever is lower; once in a lifetime; report to the bank AND the portal/1930 within 5 calendar days; one claimant per joint account; frauds within one year of 1 Jan 2027 | RBI paras 76T–76U, MediaNama, Moneylife, CorpLawUpdates |
| Paid within 5 calendar days of a complete application; RBI funds the largest share | MediaNama, CorpLawUpdates, Moneylife |
| RBI's own example: ₹40,000 lost, ₹15,000 recovered, ₹21,250 paid | [RBI, local area banks, illustration 1](https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13546), [Upstox](https://upstox.com/news/business-news/latest-updates/lost-money-in-online-scam-rbi-s-new-rules-promise-faster-relief-up-to-25-000-compensation/article-195978/) |
| Up to 45 days to resolve (60 cross-border); complaint number at once; credit card shadow reversal within 5 days | MediaNama, CorpLawUpdates, Upstox |
| Coerced payments count as fraudulent; how self-sent payments without clear coercion will be judged is unclear | RBI definition 4(15A), [Daily Financial](https://dailyfinancial.in/rbi-digital-fraud-rules-from-january-1-2027-how-much-compensation-can-you-claim-and-what-must-you-do-within-5-days/) |
| Until now: customer who shared credentials bears the loss until reporting | [RBI circular, July 2017](https://rbi.org.in/scripts/notificationuser.aspx?id=11040), para 7(i) |
| SMS mandatory above ₹500, optional and free at ₹500 or less, email where registered | RBI para 76D, [Business Today, 14 Dec](https://www.businesstoday.in/personal-finance/banking/story/hdfc-bank-icici-bank-canara-bank-sms-alert-rules-to-change-from-january-2027-what-customers-need-to-know-572821-2026-12-14) |
| HDFC Bank: no SMS for UPI of ₹500 or less from 1 Jan; ICICI Bank: electronic payments of ₹500 or less from 7 Jan | Business Today (above), [Sunday Guardian, 20 Dec](https://sundayguardianlive.com/trending/7-big-new-rules-coming-into-effect-from-january-01-2027-banking-upi-lpg-prices-more-check-what-will-change-338786/) |
| Kerala, Jan–Oct 2026: 40,665 complaints, about a quarter recovered (₹113.83 crore) | [Onmanorama, 3 Dec](https://www.onmanorama.com/news/kerala/2026/12/03/keralam-police-recover-cyber-crime-losses.html), [Deccan Chronicle](https://www.deccanchronicle.com/southern-states/kerala/keralas-cybercrime-recovery-rate-shows-a-steady-rise-from-9-per-cent-to-25-per-cent-2010522), [South First](https://thesouthfirst.com/keralam/keralam-a-vulnerable-target-malayalees-lost-rs-2288-crore-to-cyber-fraud-since-2022-only-rs-430-crore-recovered/) |
| Kerala loss Jan–Oct 2026: reports differ, ₹445.67 crore (Onmanorama, Deccan Chronicle) and ₹455.67 crore (South First), so the script says "more than ₹445 crore" | as above |
| First two hours matter most | Onmanorama, 3 Dec; [Moneylife on the golden hour](https://moneylife.in/article/fraud-alert-use-golden-hour-to-report-scam-and-increase-your-chances-to-get-money-back/74091.html) (title only) |
| Fake traffic-fine messages with links or apps | [Onmanorama, 28 Nov](https://www.onmanorama.com/news/kerala/2026/11/28/click-a-fake-traffic-fine-link-risk-losing-your-money.html), [ThePrint](https://theprint.in/india/keralam-police-warn-of-malicious-apk-scam-via-fake-e-challan-sms/3053993/) |
| What to do: 1930, portal, bank, keep evidence, ignore "refund" calls | [Kerala Police](https://ps.keralapolice.gov.in/malappuramcyberps-ps/notifications/WHAT-TO-DO-IF-YOU-ARE-A-VICTIM-OF-CYBER-FRAUD-3541), [Onmanorama, 14 Nov](https://www.onmanorama.com/news/kerala/2026/11/14/cyber-fraud-kochi-traffic-fine-scam.html) |
| RBI Ombudsman is free; complain after an unsatisfactory reply or no reply in time (30 days, or longer where RBI sets a longer period) | [RBI FAQ](https://www.rbi.org.in/scripts/FS_FAQs.aspx?Id=153), Daily Financial (above) |

## Worked numbers (calc.py → calc_output.txt)
- ₹10,000 → ₹8,500. ₹40,000 → 85% is ₹34,000, capped at ₹25,000. ₹60,000 → ₹0 (over ₹50,000). The cap starts at a loss of about ₹29,412.
- ₹40,000 with ₹15,000 recovered: ₹21,250 paid, ₹36,250 back in total, ₹3,750 lost.
- 20 × ₹499 = ₹9,980.

## Assumptions, not facts
- The 20 small payments and the ₹30,000 / ₹20,000 timing case are invented illustrations.

## Left out on purpose
- One Kochi victim's ₹3 lakh loss (single source). Names of banks beyond HDFC and ICICI, whose rules differ (Canara keeps SMS for debits above ₹200).

## Re-check before making the video
That the 1 January start still holds, and any newer SMS notices from banks.
