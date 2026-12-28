# Sources (checked 28 Dec 2026)

Every fact in the script was checked against at least two current sources. Worked examples are computed in calc.py (output in calc_output.txt).

## Small savings rates for October–December 2026 (SCSS 8.2, SSY 8.2, NSC 7.7, 5-yr TD 7.5, KVP 7.5, MIS 7.4, PPF 7.1, 1-yr TD 6.9, 2-yr 7.0, 3-yr 7.1, RD 6.7, savings 4.0)
- Business Today, 30 Sep 2026 (unchanged for Q3 FY27; last change April 2024): https://www.businesstoday.in/personal-finance/story/small-savings-scheme-interest-rates-unchanged-for-q3-fy27-check-ppf-scss-ssy-rates-558892-2026-09-30
- Upstox, updated 24 Dec 2026 (next review due by 31 Dec 2026; PPF 7.1% since April 2020; KVP 115 months): https://upstox.com/news/personal-finance/investing/small-savings-schemes-6-things-ppf-nsc-scss-kvp-and-post-office-deposit-investors-should-know-going-into-2027/article-205589/
- allinonebanking.co.in, quarter-wise table (Oct–Dec 2026 column): https://allinonebanking.co.in/po_savings_int_crqtr.php
- Moneylife, 23 Dec 2026 (SCSS 8.2%, MIS 7.4%): https://www.moneylife.in/article/scss-vs-post-office-monthly-income-scheme-what-senior-citizens-should-know-before-investing/82545.html

## RBI repo rate 5.50% → 6.00% on 4 Dec 2026; 10-year G-sec yield about 7.3% that day
- Univest, 4 Dec 2026: https://univest.in/blogs/india-bond-yields-jump-10-year-7-39-percent-rbi-50-bps-rate-hike-december-2026
- Upstox, 4 Dec 2026: https://upstox.com/news/market-news/trading/bond-yields-jump-to-7-33-after-rbi-s-50-basis-point-repo-rate-hike-indian-rupee-strengthens-against-us-dollar/article-204474/
- RBI resolution and Business Standard (see the 16 Dec pack's sources.md)

## SBI FD rates from 15 Dec 2026 (1–<2 yr 6.50% / seniors 7.00%; 5–10 yr 6.05% / 7.05%; hike up to 25–30 bp)
- Upstox, 16 Dec 2026: https://upstox.com/news/personal-finance/investing/state-bank-of-india-hikes-fixed-deposit-rates-by-up-to-30-bps-check-revised-sbi-fd-interest-rates-for-general-and-senior-citizens-effective-15-december-2026/article-205028/
- Goodreturns, 15 Dec 2026 (1–2 yr 6.50/7.00 from 6.25/6.75; senior 5–10 yr 7.05%): https://www.goodreturns.in/personal-finance/sbi-fd-interest-rates-sbi-hikes-fd-rates-by-30-bps-sbi-amrit-vrishti-rates-sbi-sapta-nidhi-777-rates-1554007.html
- Note: the script says "up to a quarter of a percent" for the terms it quotes (both sources show +0.25 on 1–3 yr); headlines say up to 30 bp on some terms.

## Some banks pay seniors up to 7.75% (18 months); small finance banks above 8.5% for seniors
- Business Standard, 10 Dec 2026: https://www.business-standard.com/finance/personal-finance/7-banks-hike-fd-rates-general-investors-get-up-to-7-50-seniors-7-75-126121000718_1.html
- Upstox FD list, Dec 2026: https://upstox.com/news/personal-finance/investing/fixed-deposit-interest-rates-december-2026-6-banks-hike-fd-rates-after-rbi-s-repo-rate-increase-full-list/article-204694/
- Outlook Money (Jana SFB 8.60%, ESAF 8.50% seniors): https://www.outlookmoney.com/retirement/bank-of-maharashtra-csb-bank-axis-bank-jana-sfb-and-esaf-sfb-revise-fd-rates-seniors-can-get-up-to-860

## Formula (Shyamala Gopinath: G-sec of similar maturity + spread), not applied mechanically; schemes priced above the formula in Sept 2026 (NSC +95 bp, SCSS +70 bp at a 6.5% five-year yield)
- Business Today, 30 Sep 2026: https://www.businesstoday.in/personal-finance/investment/story/small-savings-rates-today-ppf-nsc-scss-kvp-pomis-which-schemes-are-most-mispriced-against-g-sec-yields-558816-2026-09-30
- Business Today, 30 Sep 2026 (review considers bond yields and market conditions), above
- The script draws only the qualitative conclusion ("a cut looks less likely; may rise or stay the same; not a promise").

## SCSS rules (60+, ₹30 lakh, 5 yr + 3-yr extensions, interest on first working day of Jan/Apr/Jul/Oct; early closure: interest recovered within 1 yr, then 1.5% / 1%) and MIS rules (₹9 lakh single / ₹15 lakh joint, monthly, no closure in yr 1, 2% within 3 yrs, then 1%)
- Moneylife, 23 Dec 2026 (above)
- ClearTax post office schemes (limits ₹30 lakh, ₹9/15 lakh; TD compounded quarterly): https://cleartax.in/s/post-office-saving-schemes

## Rate locks at opening (SCSS, NSC, KVP, MIS, TD) vs floats each quarter on the whole balance (PPF, SSY)
- Indian Pay Calculator, updated 11 Nov 2026: https://www.indianpaycalculator.in/govt-news/small-savings-rates-october-december-2026-lock-or-wait
- Upstox, 24 Dec 2026 (NSC, SCSS, TD lock the rate), above

## Safety: post office deposits backed by the Government of India; bank deposits insured by DICGC up to ₹5 lakh per depositor per bank, principal plus interest. PO TD cannot be closed in the first 6 months.
- Business Today, 30 Jun 2026: https://www.businesstoday.in/personal-finance/investment/story/post-office-time-deposit-vs-bank-fixed-deposit-which-offers-better-returns-safety-and-flexibility-539548-2026-06-30
- DICGC FAQs: https://dicgc.org.in/FAQs

## Tax: PPF and SSY interest tax-free; interest on SCSS, MIS, TD, NSC, KVP and bank FDs is taxable
- ClearTax post office schemes and ClearTax SSY 2026: https://cleartax.in/s/sukanya-samriddhi-yojana
- Moneylife, 23 Dec 2026 (do not assume SCSS interest is tax-free; Income-tax Act 2025 from 1 Apr 2026)

## Sukanya Samriddhi: girl child below 10, 8.2%
- ClearTax SSY 2026 (above)
- Alice Blue, SSY rules 2026: https://aliceblueonline.com/blog/sukanya-samriddhi-yojana-rules-interest

## Assumptions in the examples
- SBI FDs compound quarterly; SCSS/MIS shown as simple payouts; NSC compounds yearly; PPF deposits made at the start of each year at 7.1% for all 15 years (the real rate can change each quarter).
- "Waiting 3 days" cost = ₹10 lakh × 8.2% × 3/365.
- Tax ignored in all examples.

## Re-check before making the video
The rates announced for January–March 2027 (due by 31 Dec 2026), SBI FD rates, and the repo rate if made after 5 Feb 2027.
