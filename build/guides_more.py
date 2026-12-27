# Second half of the shorter guides: worked examples, tables and sources. Merged into ARTICLES by build.py.
# Figures are computed here so the text and the maths cannot drift apart. Changeable facts checked 27 Dec 2026.
MORE = {}

def table(head, rows):
    th = "".join(f'<th{" class=n" if i else ""}>{h}</th>' for i, h in enumerate(head)).replace("class=n", 'class="n"')
    tr = "".join("<tr>" + "".join(f'<td{" class=\"n\"" if i else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="scroll"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def M(slug, body, faqs=(), sources=()):
    MORE[slug] = dict(body=body, faqs=list(faqs), sources=list(sources))

def src(s):
    return '<div class="sources"><b>Sources</b><ul>' + "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in s) + "</ul></div>"

C = 2.47105  # cents per are

M("are-to-cent-conversion", f"""
<h2>Reading an area written as 0.04.05</h2>
<p>Village records often write the extent as three groups of figures: <strong>hectares, ares and square metres</strong>. The dots are separators, not decimal points, which is where most mistakes start.</p>
{table(["Written in the record", "Meaning", "Ares", "Cents"], [
 ["0.04.05", "4 ares 5 m²", "4.05", f"{4.05*C:.2f}"], ["0.02.50", "2 ares 50 m²", "2.50", f"{2.5*C:.2f}"],
 ["0.12.14", "12 ares 14 m²", "12.14", f"{12.14*C:.2f}"], ["1.25.00", "1 hectare 25 ares", "125.00", f"{125*C:.2f}"]])}
<p>To convert by hand: multiply the hectares by 100, add the ares, add the square metres divided by 100, then multiply the total by 2.471.</p>
<h2>Turning a price per cent into a price per are</h2>
<p>Multiply by the same 2.471. Land offered at ₹4 lakh per cent is about ₹{4*C:.2f} lakh per are. Going the other way, divide the per-are figure by 2.471. This helps when a fair value is listed per are and the seller quotes per cent.</p>
<h2>How much rounding matters</h2>
<p>Using 2.47 instead of 2.47105 is harmless on a house plot. On 40 ares the difference is {40*(C-2.47):.3f} cents, about {40*(C-2.47)*435.6:.0f} sq ft. On several acres, use the full figure or the converter.</p>
<h2>When the deed and the record disagree</h2>
<p>Small gaps are common because older deeds were converted from cents and rounded. A gap larger than the rounding above needs an explanation before you pay: part of the land may have been sold, given up for a road, or measured differently in a resurvey. Ask for the current survey sketch and have the boundary measured.</p>
""", [("What does 0.04.05 mean in a Kerala land record?", f"0 hectares, 4 ares and 5 square metres: 4.05 ares, or about {4.05*C:.2f} cents."),
      ("How many ares make one acre?", "About 40.47 ares.")])

plots = [(30, 40), (30, 50), (40, 60), (50, 80), (60, 100)]
M("cent-to-square-feet-kerala", f"""
<h2>From plot measurements to cents</h2>
<p>If you know the sides in feet, multiply length by width and divide by 435.6.</p>
{table(["Plot (feet)", "Square feet", "Cents"], [[f"{a} × {b}", f"{a*b:,}", f"{a*b/435.6:.2f}"] for a, b in plots])}
<p>A square plot of exactly one cent has sides of about {435.6**.5:.2f} ft, a little under 21 feet each way. That is a useful picture to keep in mind when someone describes a plot in cents.</p>
<h2>Plots that are not rectangles</h2>
<p>Split the shape into triangles. Each triangle is <strong>half × base × height</strong>, with the height measured at a right angle to the base. For a triangle with a 60 ft base and 44 ft height: 0.5 × 60 × 44 = {0.5*60*44:,.0f} sq ft, or {0.5*60*44/435.6:.2f} cents. Averaging opposite sides, a common shortcut, overstates the area of a skewed plot.</p>
<h2>Land area is not building area</h2>
<p>A 5-cent plot is 2,178 sq ft of land, but you cannot cover all of it. Local building rules set the open space on each side and the total floor area allowed, and a shared path or road widening can reduce the usable part further. Two floors of 1,000 sq ft each cover only 1,000 sq ft of ground, so compare the <em>footprint</em> with the plot, not the total built-up area.</p>
<h2>Check the unit before you compare prices</h2>
<p>₹5 lakh per cent and ₹1,150 per sq ft are almost the same price, but ₹5 lakh per are would be less than half of it. Convert every quote to one unit first.</p>
""", [("What are the sides of a 1 cent plot?", f"If it is square, about {435.6**.5:.2f} feet on each side."),
      ("Is 1,000 sq ft enough land for a house?", f"1,000 sq ft is {1000/435.6:.2f} cents. Whether you can build on it depends on road access and the local building rules, so ask the panchayat or municipality first.")])

g5, g10 = 105/30, 255/30
unp = 10000/30*21*(5-60/365)
M("gratuity-basic-or-gross-salary", f"""
<h2>Comparing two offers properly</h2>
<p>Offer A pays AED 14,000 with a basic of 7,000. Offer B pays AED 13,500 with a basic of 9,450.</p>
{table(["After", "Gratuity A", "Gratuity B", "Extra salary paid by A"], [
 ["5 years", f"AED {7000*g5:,.0f}", f"AED {9450*g5:,.0f}", f"AED {500*60:,}"], ["10 years", f"AED {7000*g10:,.0f}", f"AED {9450*g10:,.0f}", f"AED {500*120:,}"]])}
<p>B gives a larger gratuity, but A still pays more overall: the extra AED 500 a month is worth more than the gratuity gap in both cases. A higher basic is an advantage, not a reason on its own to take a lower package.</p>
<h2>A late raise counts for every year</h2>
<p>The calculation uses your <strong>last</strong> basic salary for the whole period. If your basic goes from AED 8,000 to AED 9,000 just before you complete five years, the gratuity rises from AED {8000*g5:,.0f} to AED {9000*g5:,.0f}. A raise given only as an allowance adds nothing.</p>
<h2>Unpaid leave shortens your service</h2>
<p>Days of absence without pay are left out of the service period. With AED 10,000 basic, five years minus 60 unpaid days gives about AED {unp:,.0f} instead of AED 35,000.</p>
<h2>Where to find your basic salary</h2>
<ul><li>The MOHRE contract, which lists basic pay and allowances separately.</li><li>Your payslip or salary certificate.</li><li>Any signed amendment after a raise. If the raise was only confirmed by email, ask for the contract to be updated.</li></ul>
""", [("Does unpaid leave reduce gratuity?", "Yes. Days of absence without pay are not counted in the length of service.")],
 [("UAE Government portal: end of service benefits, private sector", "https://u.ae/en/information-and-services/jobs/employment-in-the-private-sector/end-of-service-benefits-for-employees-in-the-private-sector")])

M("how-to-calculate-vat-uae", """
<h2>Discounts come off before VAT</h2>
<p>If you give 10% off a net price of AED 2,400, charge VAT on what the customer actually pays: 2,400 − 240 = 2,160. VAT is AED 108 and the total is AED 2,268. Charging VAT on the original 2,400 and then taking off the discount overstates the tax.</p>
<h2>What a registered business pays over</h2>
<p>VAT collected on sales is output tax, and VAT paid on business purchases is input tax. The return settles the difference. If you charged AED 5,000 on sales and paid AED 3,200 on allowable purchases, you owe AED 1,800. The return and payment are due within 28 days of the end of the tax period.</p>
<h2>Who has to register</h2>
<div class="scroll"><table><thead><tr><th>Taxable supplies and imports, 12 months</th><th>Registration</th></tr></thead><tbody>
<tr><td>Above AED 375,000</td><td>Mandatory for UAE-resident businesses</td></tr><tr><td>AED 187,500 to 375,000</td><td>Voluntary</td></tr><tr><td>Below AED 187,500</td><td>Not available on turnover alone; taxable expenses above the same figure can also qualify</td></tr></tbody></table></div>
<p>A business that is not registered must not add VAT to its bills. If a small supplier charges you 5%, ask for the tax registration number (TRN) on the invoice.</p>
<h2>Zero-rated is not the same as exempt</h2>
<p>Both show no VAT on the bill. With a <strong>zero-rated</strong> supply, such as a qualifying export, the seller can still reclaim VAT on related costs. With an <strong>exempt</strong> supply, such as local passenger transport or bare land, it cannot, so the cost is usually built into the price.</p>
""", [("Is VAT calculated before or after a discount?", "After. Take the discount off the net price, then charge 5% on the reduced amount."),
      ("When must a UAE business register for VAT?", "When taxable supplies and imports pass AED 375,000 over 12 months, or are expected to in the next 30 days. Voluntary registration starts at AED 187,500.")],
 [("Federal Tax Authority: VAT registration", "https://tax.gov.ae/en/services/vat.registration.aspx"), ("Ministry of Finance: VAT", "https://mof.gov.ae/en/public-finance/tax/vat/")])

i = 1200000*.065
M("nre-vs-nro-account", f"""
<h2>What the tax difference looks like</h2>
<p>Take a one-year deposit of ₹12 lakh at 6.5%. Both accounts earn ₹{i:,.0f}.</p>
{table(["", "NRE", "NRO"], [["Interest", f"₹{i:,.0f}", f"₹{i:,.0f}"], ["Tax deducted by the bank", "₹0", f"₹{i*.312:,.0f} (31.2%)"], ["Paid to you", f"₹{i:,.0f}", f"₹{i*.688:,.0f}"]])}
<p>The 31.2% is 30% tax plus 4% cess, the rate when total interest is ₹50 lakh or less; a surcharge applies above that. The deduction is not always the final tax. You may recover part of it by filing an Indian return, or have less deducted under a tax treaty by giving the bank a tax residency certificate and the treaty form.</p>
<h2>Moving money out of an NRO account</h2>
<p>You can send up to USD 1 million per financial year from NRO balances after tax, and transfers from NRO to NRE count towards that limit. Since 1 April 2026 the paperwork is <strong>Form 145</strong> and, where required, a chartered accountant's certificate in <strong>Form 146</strong>. Older articles call these Forms 15CA and 15CB.</p>
<h2>Exchange-rate risk</h2>
<p>Both accounts are held in rupees. If the rupee falls while your money is on deposit, it buys fewer dirhams when you take it back out, and tax-free interest may not cover the fall. An FCNR deposit is held in a foreign currency and avoids that risk, usually at a different interest rate.</p>
<h2>If you move back to India</h2>
<p>Tell the bank. NRE and NRO accounts are for non-residents and have to be changed to resident accounts, and the tax exemption on NRE interest depends on your non-resident status.</p>
""", [("How much tax is deducted on NRO interest?", "30% plus 4% cess, so 31.2% when total interest is ₹50 lakh or less. A tax treaty may reduce it if you give the bank the required documents."),
      ("Can I transfer money from NRO to NRE?", "Yes, after tax and within the USD 1 million per financial year limit, with Form 145 and Form 146 where required.")],
 [("ICICI Bank: TDS rates on NRO interest", "https://www.icici.bank.in/nri-banking/new-tds-guidelines")])

M("what-is-a-pip-forex", f"""
<h2>Pip value when the dollar is not the quote currency</h2>
<p>The pip is always worth a fixed amount of the <strong>second</strong> currency in the pair. Convert that into your account currency at the current rate.</p>
{table(["Pair, 1 standard lot", "One pip in quote currency", "In US dollars"], [
 ["EUR/USD", "$10", "$10.00"], ["USD/JPY at 150.00", "¥1,000", f"1,000 ÷ 150 = ${1000/150:.2f}"], ["EUR/GBP, with GBP/USD at 1.27", "£10", "10 × 1.27 = $12.70"], ["USD/CAD at 1.38", "C$10", f"10 ÷ 1.38 = ${10/1.38:.2f}"]])}
<p>The rates above are examples. For an account in dirhams, multiply the dollar figure by 3.6725: a $10 pip is AED {10*3.6725:.2f}.</p>
<h2>What the spread costs you</h2>
<p>The spread is quoted in pips, so pip value turns it into money. A 1.2-pip spread on 0.5 lots of EUR/USD costs 1.2 × $5 = $6 each time you open and close a trade. Ten trades a week is $60 before any commission, whatever the results.</p>
<h2>Reading MT5 without losing a zero</h2>
<p>On a five-digit quote such as 1.08527, the last digit is a point. MT5 shows stop distances in points in several places, so a 20-pip stop is <strong>200 points</strong>. Typing 20 where 200 was meant puts the stop two pips away, inside the normal spread and noise.</p>
<h2>Pips are not a measure of profit</h2>
<p>Fifty pips on 0.10 lots is $50 and ten pips on 1.00 lot is $100. Compare trades by money, or by the multiple of the amount risked, rather than by pips won.</p>
""", [("How many points is 20 pips on MT5?", "200 points on a five-digit forex quote, or a three-digit JPY quote.")])

M("gold-pip-value-xauusd", f"""
<h2>Lot size for a fixed amount of risk</h2>
<p>Because one lot moves $100 for every $1 in the gold price, the sum is short: <strong>lots = risk in dollars ÷ (stop in dollars × 100)</strong>. For a risk of $50:</p>
{table(["Stop distance", "Exact lots", "Rounded down", "Actual risk"], [[f"${s}", f"{50/(s*100):.3f}", f"{int(50/(s*100)*100+1e-9)/100:.2f}", f"${int(50/(s*100)*100+1e-9)/100*s*100:.0f}"] for s in (5, 10, 15, 20)])}
<p>Round down, never up. At small sizes the rounding is large: with a $15 stop, going from 0.03 to 0.04 lots raises the risk from $45 to $60.</p>
<h2>How big one lot really is</h2>
<p>At an example price of $4,000 an ounce, one lot is 100 × 4,000 = $400,000 of gold. A 1% move is $40 in price and $4,000 in profit or loss per lot. Gold can move that far in a day, which is why a lot size that feels normal on EUR/USD can be far too big here.</p>
<h2>Spread cost</h2>
<p>Gold spreads are quoted in cents or points. A 30-cent spread costs 0.30 × 100 = $30 per lot, or $3 on 0.10 lots. Spreads widen around the daily market break and major US data, so a stop placed close to the price can be hit by the spread alone.</p>
<h2>Check your own broker's contract</h2>
<p>Most accounts use 100 oz per lot, but some mini or cent accounts use 10 oz or 1 oz under a similar symbol name. Open the symbol specification and look for <em>Contract size</em> before copying a lot size from a video or signal group.</p>
""", [("How much margin does gold need?", "It depends on your leverage: position value divided by leverage. At an example price of $4,000 and 1:100, one lot needs about $4,000. Brokers often set lower leverage for gold than for currency pairs."),])

M("lot-size-explained", f"""
<h2>The same risk at different stop distances</h2>
<p>A $5,000 account risking $50 on EUR/USD, where one lot is $10 a pip:</p>
{table(["Stop", "Lots", "Loss if stopped"], [[f"{s} pips", f"{50/(s*10):.2f}", "$50"] for s in (10, 20, 25, 50, 100)])}
<p>The loss is the same every time. A wider stop does not mean more risk as long as the lot size shrinks with it. Trading a fixed 0.10 lots on every setup does the opposite: the risk changes with each stop and you stop noticing it.</p>
<h2>What you control with one lot</h2>
<p>One standard lot of EUR/USD at 1.0850 is a position of $108,500. Leverage of 1:100 means you deposit about $1,085 to hold it, but profit and loss are worked out on the full $108,500. A 1% move against you is $1,085, the whole deposit.</p>
<h2>Rounding and minimum sizes</h2>
<p>Most MT5 accounts trade in steps of 0.01 lots. If the formula gives 0.037, use 0.03. If it gives less than 0.01, the trade is too large for the account at that stop: use a tighter stop only if the chart supports it, or skip the trade.</p>
<h2>Units, lots and cent accounts</h2>
<p>Some platforms ask for <strong>units</strong> instead of lots, so 0.25 lots is entered as 25,000. On cent accounts one lot usually means 1,000 units rather than 100,000, and balances are shown in cents. Check the first trade's pip value on the smallest size before relying on any table, including this one.</p>
""", [("Is it better to trade 1 lot or 10 mini lots?", "The exposure is the same. Ten smaller positions let you close part of the trade, but check whether commission is charged per lot or per order.")])

M("1-percent-risk-rule", f"""
<h2>Why losses are harder to recover than they look</h2>
<p>After a loss, you are earning the money back on a smaller account, so the gain you need is always larger than the loss.</p>
{table(["Drawdown", "Gain needed to recover"], [[f"{d}%", f"{100*d/(100-d):.0f}%"] for d in (5, 10, 20, 30, 50, 70)])}
<p>Up to about 10% the two figures are close. Beyond 30% they pull apart quickly, and this is the real argument for small risk: it keeps you in the part of the table where recovery is realistic.</p>
<h2>How likely is a losing streak?</h2>
<p>With a 50% win rate, the chance that any five given trades all lose is 0.5⁵, about 3%. Over 200 trades there are many places for such a run to start, so you should expect at least one. At a 40% win rate the chance for a given set of five rises to 0.6⁵, about {100*.6**5:.0f}%.</p>
<h2>Several trades can be one bet</h2>
<p>Long EUR/USD, long GBP/USD and long gold are all largely bets against the dollar. Risking 1% on each can behave like a single 3% trade when US data surprises. Add up the risk on related positions and cap the total as well.</p>
<h2>1% of what?</h2>
<p>Use current equity or the balance at the start of the week, and stay consistent. Recalculating as the account falls makes each loss slightly smaller, which is why ten 1% losses cost {100*(1-.99**10):.1f}% and not 10%. What defeats the rule is recalculating upwards after a loss to win it back.</p>
<h2>Limits of the rule</h2>
<p>A stop loss is not a guaranteed price. If the market gaps over a weekend, the loss can be larger than planned. The rule also cannot rescue a method that loses on average; it only makes the losses slower and easier to study.</p>
""", [("How much gain do I need to recover a 50% loss?", "100%. If $1,000 falls to $500, it has to double to get back to $1,000.")])

def so(bal, lots, lev, lvl=.5):
    m = 108500*lots/lev; return m, bal-m*lvl, (bal-m*lvl)/(lots*10)
rows = []
for l, lev in ((1, 100), (.5, 100), (.2, 100), (1, 500)):
    m, loss, p = so(2000, l, lev); rows.append([f"{l:.2f} lots at 1:{lev}", f"${m:,.0f}", f"${loss:,.0f}", f"{p:,.0f} pips"])
M("margin-level-margin-call", f"""
<h2>How far can the price move before stop out?</h2>
<p>Stop out happens when equity falls to the stop-out percentage of used margin. So the loss you can absorb is <strong>balance − (used margin × stop-out level)</strong>. For a $2,000 balance on EUR/USD at 1.0850 with a 50% stop out:</p>
{table(["Position", "Used margin", "Loss at stop out", "Distance"], rows)}
<p>Look at the last row. Higher leverage locks up less margin, so the position survives longer, but you lose more of the account before the broker steps in. Leverage does not make a trade safer; a smaller position does.</p>
<h2>Why margin level can fall when you do nothing</h2>
<ul><li>Spreads widen at the daily rollover or before news, which reduces equity for a moment.</li><li>Swap is charged overnight, three days' worth on one day of the week.</li><li>The broker raises margin requirements before weekends, elections or major announcements.</li></ul>
<h2>Hedged positions</h2>
<p>Holding a buy and a sell of the same size stops further profit or loss, but not all brokers reduce the margin to zero, and swap still runs on both sides. A fully hedged account can still drift towards stop out.</p>
<h2>What to do as the level drops</h2>
<p>Closing part of the position helps twice: it frees margin and reduces the size of later losses. Adding a deposit only raises equity and leaves the exposure as it was. The simplest prevention is a stop loss on every trade, placed well before the stop-out distance in the table.</p>
""", [("Can I lose more than my balance?", "It is possible if the market gaps past the stop-out level. Some brokers and regulators provide negative balance protection for retail clients; check your account terms.")])

ann = 7.5*365
M("triple-swap-wednesday", f"""
<h2>Which day is triple for which market</h2>
<div class="scroll"><table><thead><tr><th>Market</th><th>Usual triple day</th><th>Reason</th></tr></thead><tbody>
<tr><td>Most forex pairs</td><td>Wednesday</td><td>Two-day settlement carries the value date over the weekend</td></tr>
<tr><td>USD/CAD</td><td>Can be Thursday</td><td>Settles one business day after the trade, not two</td></tr>
<tr><td>Index and share CFDs</td><td>Often Friday</td><td>Financing is charged for the calendar days until Monday</td></tr></tbody></table></div>
<p>Brokers choose their own convention, so the MT5 symbol specification is the final word. Look for the line that names the three-day swap day.</p>
<h2>What swap costs over a year</h2>
<p>−$7.50 a night looks small. Over 365 nights it is ${ann:,.2f} per lot, or about {ann/108500*100:.1f}% of a $108,500 EUR/USD position. For a day trader it hardly matters. For a position held for months it can be larger than the spread and commission together.</p>
<h2>Should you close before rollover?</h2>
<p>Closing and reopening costs you the spread again. If the triple charge on one lot is $22.50 and the spread costs $12, stepping aside for the rollover saves about $10.50, provided the price does not move while you are out. On a trade with a wide target the saving is rarely worth the risk of missing the move. Spreads are also at their widest around the rollover itself, so the real saving is smaller than the sum suggests.</p>
<h2>Bank holidays</h2>
<p>When a holiday in one of the two currencies delays settlement, the extra days are added to an earlier rollover, and Wednesday may be charged as four or more days. Brokers usually publish a schedule before Christmas, New Year and Easter.</p>
""", [("Is swap charged if I close before 5 pm New York time?", "No. Swap applies only to positions open at the rollover.")])

M("best-time-to-trade-forex-uae", """
<h2>Clock changes in 2027</h2>
<p>The UAE stays on the same time all year, but the US and UK change on different dates, so the overlap is an hour longer for a few weeks.</p>
<div class="scroll"><table><thead><tr><th>Period in 2027</th><th>London open (UAE)</th><th>New York open (UAE)</th><th>Overlap (UAE)</th></tr></thead><tbody>
<tr><td>Until 13 March</td><td>12:00</td><td>17:00</td><td>17:00–21:00</td></tr>
<tr><td>14 to 27 March</td><td>12:00</td><td>16:00</td><td>16:00–21:00</td></tr>
<tr><td>28 March to 30 October</td><td>11:00</td><td>16:00</td><td>16:00–20:00</td></tr>
<tr><td>31 October to 6 November</td><td>12:00</td><td>16:00</td><td>16:00–21:00</td></tr>
<tr><td>From 7 November</td><td>12:00</td><td>17:00</td><td>17:00–21:00</td></tr></tbody></table></div>
<h2>Events worth knowing in UAE time</h2>
<div class="scroll"><table><thead><tr><th>Event</th><th>Winter</th><th>Summer</th></tr></thead><tbody>
<tr><td>US jobs report and inflation data (08:30 New York)</td><td>17:30</td><td>16:30</td></tr>
<tr><td>US stock market open (09:30 New York)</td><td>18:30</td><td>17:30</td></tr>
<tr><td>London gold price auctions (10:30 and 15:00 London)</td><td>14:30 and 19:00</td><td>13:30 and 18:00</td></tr>
<tr><td>Federal Reserve decision (14:00 New York)</td><td>23:00</td><td>22:00</td></tr>
<tr><td>Daily rollover (17:00 New York)</td><td>02:00</td><td>01:00</td></tr></tbody></table></div>
<h2>Busy is not the same as better</h2>
<p>The overlap has the tightest spreads, but also the fastest moves. In the minutes around a major release, spreads widen and stops can fill at worse prices than you set. Many traders wait until the first reaction has passed.</p>
<h2>Fitting trading around a job</h2>
<p>The overlap starts around the end of a normal UAE working day, which suits people who trade in the evening. If you can only look in the morning, Tokyo hours favour JPY and AUD pairs, with smaller ranges. The trading week opens early on Monday, at 02:00 in winter and 01:00 in summer, often with a gap from Friday's close.</p>
""", [("What time does the forex market open on Monday in the UAE?", "02:00 in winter and 01:00 during US daylight saving time, which is Sunday 17:00 in New York."),
      ("Which pairs move during the Asian session?", "Mainly JPY, AUD and NZD pairs. EUR/USD and GBP/USD are usually quieter until London opens.")])

M("es-vs-mes-futures", """
<h2>Which contract fits your account?</h2>
<p>Start from the stop, not from the contract. Suppose you have $10,000, risk 1% ($100) and need an 8-point stop.</p>
<div class="scroll"><table><thead><tr><th>Contract</th><th class="n">Risk per contract</th><th class="n">Contracts within $100</th></tr></thead><tbody>
<tr><td>ES</td><td class="n">8 × $50 = $400</td><td class="n">0</td></tr><tr><td>MES</td><td class="n">8 × $5 = $40</td><td class="n">2, risking $80</td></tr></tbody></table></div>
<p>One ES would risk 4% of the account. To trade a single ES at 1% with this stop you would need $40,000.</p>
<h2>How much of the index you control</h2>
<p>Multiply the index level by the point value. At an example level of 6,500, one ES is worth 6,500 × 50 = $325,000 and one MES is worth $32,500. A 1% fall costs $3,250 or $325. The margin your broker asks for is only a deposit against that exposure.</p>
<h2>Scaling out</h2>
<p>With one ES, you are either in or out. With ten MES the exposure is identical, but you can close five at the first target and hold five. The price of that flexibility is commission: ten micro contracts almost always cost more in fees than one E-mini. Compare the round-trip fee per point of exposure at your own broker before deciding.</p>
<h2>Expiry and rolling</h2>
<p>Both contracts expire quarterly, in March, June, September and December, and settle in cash. Volume moves to the next contract in the days before expiry. If you hold through that period, close the old month and open the new one. The new contract usually trades at a different price; that gap is not a profit or a loss.</p>
<h2>Day-trading margin is not a safety limit</h2>
<p>Some brokers accept a small deposit per micro contract during the day. That tells you how many you <em>can</em> open, not how many you should. Use the risk sum above to set the number.</p>
""", [("Can I offset an ES position with MES?", "Economically, ten MES offset one ES. Whether your broker nets the margin or lets you close one against the other depends on its rules.")],
 [("CME Group: E-mini S&P 500 contract specifications", "https://www.cmegroup.com")])

M("what-is-gift-nifty", """
<h2>Contract details</h2>
<div class="scroll"><table><tbody>
<tr><td>Contract value</td><td>US$2 × GIFT Nifty level</td></tr><tr><td>Tick</td><td>0.5 index point, worth US$1</td></tr>
<tr><td>Expiry</td><td>Last Tuesday of the contract month</td></tr><tr><td>Settlement</td><td>Cash, in US dollars</td></tr></tbody></table></div>
<p>At an example level of 25,000, one contract is worth $50,000 and a 100-point move is $200. Specifications are revised by circular, so check NSE IX before trading.</p>
<h2>Estimating the opening gap</h2>
<p>Comparing GIFT Nifty directly with yesterday's Nifty close mixes a futures price with an index level. Remove the usual futures premium first:</p>
<p><strong>Likely gap ≈ GIFT Nifty now − Nifty previous close − normal futures premium</strong></p>
<p>Say Nifty closed at 25,000, futures were trading 60 points above it at the close, and GIFT Nifty now shows 25,120. The headline difference is 120 points, but the likely gap is about 60. The premium shrinks as expiry approaches, so the adjustment is largest early in the contract.</p>
<h2>When the signal is weak</h2>
<ul><li><strong>Results and company news:</strong> a large announcement in one heavyweight share may not be fully reflected overnight.</li>
<li><strong>Late moves:</strong> GIFT Nifty at 07:00 IST can look very different by 09:00 as trading in Asia develops.</li>
<li><strong>After the open:</strong> the gap tells you where trading may start, not which way it goes next. An opening gap can reverse within minutes.</li>
<li><strong>Expiry week:</strong> make sure you are looking at the same month in both markets.</li></ul>
<h2>GIFT Nifty and Nifty futures compared</h2>
<p>Domestic Nifty futures trade on NSE in rupees with a lot size set in units of the index, during Indian market hours. GIFT Nifty trades for almost 21 hours a day in dollars, under the IFSCA, the regulator for GIFT City. Because one is in dollars, a change in the rupee affects the two differently.</p>
""", [("What is one point of GIFT Nifty worth?", "US$2 per contract, so the 0.5-point tick is US$1."),
      ("Does GIFT Nifty always predict the Nifty open?", "No. It is a good guide to the direction of the opening gap, but the size often differs and news before 09:15 IST can change it.")],
 [("NSE International Exchange (NSE IX)", "https://www.nseix.com")])

M("kerala-land-registration-cost", """
<h2>When fair value is higher than the price</h2>
<p>You agree to buy for ₹30 lakh, but the government fair value of that land is ₹35 lakh. The charges are worked out on ₹35 lakh: ₹2,80,000 stamp duty and ₹70,000 registration fee, ₹3,50,000 in total. That is 11.7% of what you are paying the seller, so check the fair value before you agree a price.</p>
<h2>Family transfers cost far less</h2>
<p>A gift deed to a close family member is charged at ₹2 per ₹1,000 of value (minimum ₹1,000) plus a 1% registration fee.</p>
<div class="scroll"><table><thead><tr><th>Land valued at ₹50 lakh</th><th class="n">Stamp duty</th><th class="n">Registration</th><th class="n">Total</th></tr></thead><tbody>
<tr><td>Sale</td><td class="n">₹4,00,000</td><td class="n">₹1,00,000</td><td class="n">₹5,00,000</td></tr>
<tr><td>Gift to close family</td><td class="n">₹10,000</td><td class="n">₹50,000</td><td class="n">₹60,000</td></tr>
<tr><td>Gift to someone else</td><td class="n">₹4,00,000</td><td class="n">₹1,00,000</td><td class="n">₹5,00,000</td></tr></tbody></table></div>
<p>The lower rate depends on the relationship named in the law, so confirm that yours is covered before preparing the deed.</p>
<h2>The order things usually happen</h2>
<ol><li>Look up the fair value by district, taluk, village and survey number.</li><li>Get the encumbrance certificate and have the title checked.</li><li>Have the deed drafted, with the area and survey number matching the land record.</li><li>Pay the stamp duty and fee, and book a slot at the sub-registrar office.</li><li>Register with both parties and witnesses present.</li><li>Apply for mutation, so that the land tax is in your name.</li></ol>
<h2>Do not understate the price</h2>
<p>Writing a lower price in the deed may look like a saving, but the duty is still charged on at least the fair value, the document can be questioned later, and your own recorded cost will be lower when you sell. A larger recorded profit can mean more tax then.</p>
<h2>Tax at the time of purchase</h2>
<p>On larger purchases, or when the seller lives abroad, the buyer may have to deduct income tax from the payment and deposit it. Ask a chartered accountant before you pay the balance, because the duty to deduct falls on the buyer.</p>
""", [("How much does it cost to gift land to a child in Kerala?", "Stamp duty of ₹2 per ₹1,000 (minimum ₹1,000) plus a 1% registration fee: about ₹60,000 on land valued at ₹50 lakh.")],
 [("Kerala Registration Department", "https://keralaregistration.gov.in"), ("ClearTax: Kerala stamp duty by deed type", "https://cleartax.in/s/stamp-duty-and-registration-charges-in-kerala")])

def eff(a, r, f): return a*r/(a+f)
M("compare-remittance-aed-to-inr", f"""
<h2>The best provider changes with the amount</h2>
<p>Take the same two quotes: A at 24.10 with an AED 22 fee, B at 24.00 with no fee.</p>
{table(["You send", "A: effective rate", "B: effective rate", "Better"], [[f"AED {a:,}", f"{eff(a,24.10,22):.3f}", "24.000", "A" if eff(a,24.10,22) > 24 else "B"] for a in (1000, 2000, 4000, 6000, 10000)])}
<p>The two are equal at AED 5,280. Below that the fee decides, and above it the exchange rate does. To find the break-even for any two quotes, multiply the fee by the no-fee rate and divide by the difference in rates: 22 × 24.00 ÷ 0.10 = 5,280.</p>
<h2>Questions to ask before you confirm</h2>
<ul><li>How many rupees will be <strong>credited</strong>, after any charge at the receiving bank?</li><li>Is the rate fixed now, or when the money is processed?</li><li>Is there an extra charge for paying by card instead of bank transfer?</li><li>When will it arrive, given weekends and bank holidays in both countries?</li></ul>
<h2>Is it worth waiting for a better rate?</h2>
<p>A move from 24.00 to 24.10 on AED 3,000 is worth ₹300. If the money has to pay an EMI on a fixed date, a late payment charge can easily cost more. Splitting one large transfer over two or three dates reduces the chance of sending everything on a bad day, but adds fees.</p>
""", [("At what amount does a fixed fee stop mattering?", "When the better rate earns back the fee. Divide the fee × the no-fee rate by the difference between the two rates.")])

M("can-nri-buy-land-in-kerala", """
<h2>What makes land "agricultural"</h2>
<p>What counts is the classification in the revenue records, not how the plot looks or what the seller calls it. A dry, levelled plot can still be recorded as paddy land or as part of a plantation. Ask for the current tax receipt and the land record for the exact survey number, and have a local advocate confirm that the land can be bought by a non-resident before you pay an advance.</p>
<h2>Budget for a purchase</h2>
<p>On a house plot at ₹40 lakh, where that is also above the fair value, allow ₹3,20,000 for stamp duty and ₹80,000 for registration. Add the document writer, title check, power of attorney costs and travel. Keep the bank advice for every payment: you will need to show how the purchase was funded if you later sell and want to send the money abroad.</p>
<h2>Writing a safe power of attorney</h2>
<ul><li>Name the exact property, with survey number and extent.</li><li>List the acts allowed, for example signing the deed and applying for mutation. Leave out the power to sell unless you intend it.</li><li>Set an end date.</li><li>Pay the seller from your own account rather than through your representative.</li></ul>
<h2>A sensible order</h2>
<ol><li>Classification and title check.</li><li>Agreement with a small advance and a refund clause if the title fails.</li><li>Boundary measurement.</li><li>Balance payment by bank transfer and registration.</li><li>Mutation and the first land tax receipt in your name.</li></ol>
""", [("Can an NRI convert paddy land and build on it?", "Do not rely on this. NRIs cannot purchase agricultural land, and Kerala restricts changing the use of paddy land and wetland. Take legal advice on the specific survey number first.")],
 [("Reserve Bank of India: FAQs on immovable property in India", "https://rbi.org.in/Scripts/FAQView.aspx?Id=117")])

r24 = 500
M("22k-vs-24k-gold", f"""
<h2>The same 10 grams at each karat</h2>
<p>With an example 24K rate of AED {r24} a gram:</p>
{table(["Karat", "Pure gold in 10 g", "Gold value"], [[k, f"{10*p:.2f} g", f"AED {10*p*r24:,.0f}"] for k, p in (("24K", .999), ("22K", .916), ("21K", .875), ("18K", .75))])}
<p>Two chains of the same weight can therefore differ by a quarter in gold value. Always ask for weight <em>and</em> karat, and ask whether the weight includes stones.</p>
<h2>What you get back when you sell</h2>
<p>A buyer pays for the pure gold content, usually less a deduction for melting or margin. The making charge is gone. If you paid AED 4,580 for the gold in a 22K piece plus 12% making, the gold rate has to rise by more than 12%, before tax and the buyer's deduction, just to break even. Coins and bars start with a much smaller gap.</p>
<h2>Bringing jewellery between the Gulf and India</h2>
<p>21K is standard in Gulf designs but less common in India, where jewellers work mainly in 22K and 18K. An Indian jeweller may still buy 21K, but tests it first and may offer a lower price. Keep the original invoice, which shows weight and karat.</p>
""", [("How much pure gold is in 10 grams of 22K?", "9.16 grams.")])

g = 20*460
M("gold-making-charges-explained", f"""
<h2>Percentage or per gram: a worked bill</h2>
<p>A 20 g 22K chain at an example rate of AED 460 a gram has AED {g:,} of gold.</p>
{table(["", "Making at 12%", "Making at AED 25 per gram"], [["Gold", f"AED {g:,}", f"AED {g:,}"], ["Making", f"AED {g*.12:,.0f}", "AED 500"], ["VAT 5%", f"AED {(g*1.12)*.05:,.2f}", f"AED {(g+500)*.05:,.2f}"], ["Total", f"AED {g*1.12*1.05:,.2f}", f"AED {(g+500)*1.05:,.2f}"]])}
<p>The difference is AED {g*1.12*1.05-(g+500)*1.05:,.2f} for the same chain. To compare quotes, turn both into one unit: AED 25 a gram on a 460 rate is {25/460*100:.1f}%.</p>
<p>A percentage charge also rises with the gold price, although the work involved is the same. When gold is expensive, a per-gram charge is often the better deal.</p>
<h2>Charges that hide elsewhere on the bill</h2>
<ul><li><strong>Wastage:</strong> a second percentage on top of making. Add the two together before comparing shops.</li><li><strong>Stones weighed as gold:</strong> ask for the net gold weight.</li><li><strong>"Zero making" offers:</strong> check whether the gold rate used is above the day's published rate.</li></ul>
<h2>What to say at the counter</h2>
<p>Ask three things: the rate per gram being used today, the net gold weight, and the making charge as a number. With those you can rebuild the bill yourself in under a minute, and a shop that knows you can do so has less room to pad it.</p>
""", [("What is a fair making charge?", "It depends on the design. Convert each quote to a percentage of the gold value and compare similar pieces in two or three shops.")])

M("gratuity-after-resignation-uae", """
<h2>Example: resigning after three and a half years</h2>
<p>With a basic salary of AED 8,000, the daily rate is 8,000 ÷ 30 = AED 266.67. Three and a half years earns 21 × 3.5 = 73.5 days, or AED 19,600. The figure is the same if the employer ends the contract instead. Under the old rules, resigning from an unlimited contract at this point would have paid two thirds of it.</p>
<h2>What else belongs in the final payment</h2>
<ul><li>Salary up to the last working day.</li><li>Unused annual leave.</li><li>Pay in place of notice, if the employer releases you early.</li><li>The return ticket, if your contract provides one and you are not joining another employer.</li></ul>
<p>If you leave without serving notice, the pay for those days can be deducted, which often surprises people more than the gratuity itself.</p>
""", [("Is gratuity payable if I resign before one year?", "No. You need at least one year of continuous service.")],
 [("UAE Government portal: end of service benefits, private sector", "https://u.ae/en/information-and-services/jobs/employment-in-the-private-sector/end-of-service-benefits-for-employees-in-the-private-sector")])
