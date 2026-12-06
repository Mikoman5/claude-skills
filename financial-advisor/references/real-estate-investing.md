# Real estate investing: buy vs rent maths, rental analysis (NOI, cap rate, cash-on-cash, DSCR, 1% rule), leverage risk, house hacking, BRRRR, flipping rules, REITs, mortgage stress tests and down payments, transfer taxes, foreign buyer rules, first-home programs, landlord rules

Last checked: December 2026. Covers owning a home and investing in property in Canada (Quebec where it differs), the US and the UK. Mortgage and insurance rules come from the Department of Finance Canada, OSFI, CMHC and the FCAC; US limits from FHFA and HUD; UK rules from HMRC, gov.uk and the Bank of England. Tax treatment is summarised only; detail lives in `investment-tax.md`, filing goes to the `accountant` skill, leases and disputes to `legal-advisor`.

## How to answer a property question

1. Find the goal: a home to live in, an income property, or "real estate exposure" (REITs may do).
2. Run the numbers in this file with the person's own figures. Never quote a mortgage rate, rent or price from memory: ask, or tell Claude to look up today's rates, and label any rate you use as "illustrative".
3. Check the cushion: emergency fund still intact after closing, payment survives a rate 2 points higher, a vacant month, and a $10,000 repair.
4. Say plainly when the numbers don't work. A negative cash-flow rental is a bet on price growth, not an income investment.

## Buy vs rent

"Rent is throwing money away" is a myth. Owning also has costs you never get back. Compare the **unrecoverable costs** of each:

| Owner's unrecoverable cost | Typical size (rough guide, adjust locally) |
|---|---|
| Property tax | about 0.5% to 1.5% of value a year |
| Maintenance and repairs | about 1% to 2% a year (older homes higher) |
| Cost of capital | mortgage interest, plus the return the down payment could have earned elsewhere, minus expected home price growth |
| Insurance, condo fees | actual amounts |
| Buying and selling costs | transfer tax, legal, inspection; agent commission on sale (often 3% to 6% in North America, lower in the UK) |

**The 5% rule** (a heuristic popularised by Ben Felix of PWL Capital): yearly unrecoverable cost of owning is roughly 5% of the home's value (about 1% tax, 1% maintenance, 3% cost of capital). Divide by 12 and compare with the rent for a similar home.

Worked example: a $600,000 home. 5% of $600,000 = $30,000 a year = $2,500 a month. If a similar place rents for $2,100, renting and investing the difference is likely to come out ahead; if it rents for $3,000, owning probably wins. Change the 3% when rates or expected returns are very different, and the 1% tax where property tax is far higher (parts of the US) or lower.

Owning tends to win when you stay long (often 7+ years, so transaction costs spread out), rents are high relative to prices, you'd otherwise not invest the difference, or you value stability and control. Renting tends to win when you may move within 5 years, price-to-rent ratios are high, or buying would empty your emergency fund.

What the evidence says: Jordà, Knoll, Kuvshinov, Schularick and Taylor ("The Rate of Return on Everything, 1870 to 2015", Quarterly Journal of Economics, 2019) found that across 16 rich countries housing's long-run total return was similar to equities, but most of it came from rent, not price gains. An owner "earns" that rent by not paying it. Robert Shiller's long-run US index shows real (after-inflation) home prices rose little for most of the 20th century. Myth to bust, "my house made 300%": compare it with what the down payment, the extra monthly cost over renting and every repair would have earned in a broad index fund.

## Rental property analysis: the metrics

| Metric | Formula | What it tells you | Rough benchmark |
|---|---|---|---|
| Gross rent | monthly rent × 12 | top line | |
| NOI (net operating income) | gross rent, minus vacancy, minus operating costs (tax, insurance, repairs, capital reserve, management, utilities you pay). Excludes mortgage payments | what the property earns as if bought for cash | |
| Cap rate | NOI ÷ price | unlevered yield; compare properties and with bond yields | if cap rate is below your mortgage rate, leverage hurts cash flow |
| Cash flow | NOI minus annual mortgage payments (principal and interest) | money in your pocket | should be positive after reserves |
| Cash-on-cash return | annual cash flow ÷ total cash invested (down payment + closing costs + initial repairs) | yield on your own money | compare with what a bond or index fund would pay |
| DSCR (debt service coverage ratio) | NOI ÷ annual debt payments | can the rent pay the loan? | lenders on investment loans often want 1.2 or more; below 1.0 means you top it up each month |
| 1% rule | monthly rent ÷ price ≥ 1% | quick screen only | |
| 50% rule | operating costs ≈ 50% of gross rent, before mortgage | sanity check on expense guesses | |

**Limits of the 1% rule.** It was born when rates and prices were lower. In expensive cities (Toronto, Vancouver, Montreal, London, coastal US) almost nothing meets it, and in cheap markets properties that meet it may come with high vacancy, crime, repairs or slow price growth. It ignores taxes, condition and interest rate. Use it to discard listings, never to buy.

**Expenses beginners underestimate:** vacancy (at least 3% to 5%), maintenance (8% to 10% of rent), a capital reserve for roof, furnace and windows, management (8% to 10% of rent, or your own time), rising insurance, condo special assessments.

### Worked example 1: Canadian duplex that doesn't cash-flow

Price $500,000, 20% down ($100,000), closing costs $15,000, total cash in $115,000. Mortgage $400,000 at an illustrative 5% fixed, 25-year amortization, Canadian semi-annual compounding (see `financial-math.md`).

| Line | Annual |
|---|---|
| Gross rent ($3,000 a month for both units) | $36,000 |
| Vacancy 3% | minus $1,080 |
| Property tax | minus $4,500 |
| Insurance | minus $1,800 |
| Maintenance (8% of rent) | minus $2,880 |
| Capital reserve | minus $1,800 |
| Utilities paid by owner | minus $1,200 |
| **NOI** | **$22,740** |
| Mortgage payments ($2,326.42 a month) | minus $27,917 |
| **Cash flow** | **minus $5,177** |

Cap rate = 22,740 ÷ 500,000 = 4.55%. DSCR = 22,740 ÷ 27,917 = 0.81. Cash-on-cash = minus 5,177 ÷ 115,000 = minus 4.5%. 1% rule: 3,000 ÷ 500,000 = 0.6%.

Year-one principal repaid is about $8,309: equity grows, but costs $5,177 out of pocket. A DSCR of 1.2 on this NOI allows a loan of about $271,500, so a price near $339,000 at 80% loan-to-value. Verdict: at $500,000 it's a bet on price and rent growth, not an income property, which is common in big Canadian cities.

### Worked example 2: US single-family rental that does

Price US$200,000, 25% down ($50,000), closing costs $6,000, cash in $56,000. Loan $150,000 at an illustrative 7%, 30 years, monthly payment $997.95.

| Line | Annual |
|---|---|
| Gross rent ($2,100 a month) | $25,200 |
| Vacancy 5% | minus $1,260 |
| Property tax | minus $3,000 |
| Insurance | minus $1,500 |
| Maintenance 8% | minus $2,016 |
| Capital reserve | minus $1,500 |
| Management 8% | minus $2,016 |
| **NOI** | **$13,908** |
| Debt service | minus $11,975 |
| **Cash flow** | **$1,933** |

Cap rate 6.95%, DSCR 1.16, cash-on-cash 3.5%, 1% rule 1.05%. Add year-one principal repaid (about $1,524) and an illustrative, unrealised 3% price rise ($6,000) and the total is about $9,456, or 16.9% on $56,000; without the price rise, about 6.2%. Most of the headline return is the leveraged price bet, and selling costs roughly 6% to 8% of the price.

## Leverage risk

Leverage multiplies both directions. Equity change for a given price change:

| Price change | 20% down (5× leverage) | 5% down (20× leverage) |
|---|---|---|
| +10% | equity +50% | equity +200% |
| minus 10% | equity minus 50% | equity minus 200% (you owe more than the home is worth) |
| minus 20% | equity wiped out | deeply negative |

Real risks: US home prices fell about 27% nationally from the 2006 peak to the 2012 low (S&P CoreLogic Case-Shiller US National Index, nominal), and far more in some cities; Toronto-area prices fell sharply in 2017 and again from the 2022 peak. **Payment shock:** Canadian terms are usually 5 years, UK fixes 2 or 5, so rates reset several times; test the payment at today's rate plus 2 to 3 points. **Concentration:** one asset in one city, often the same economy as your job. **Illiquidity:** you can't sell a bathroom when you need cash.

Rules: never borrow the down payment unless income can service it; keep 6 months of mortgage and expenses in cash for a rental.

## House hacking

Live in one unit (or room) and rent the rest. It is the most realistic first property investment because owner-occupied loans need smaller down payments and get better rates.

| Region | Owner-occupied rules |
|---|---|
| Canada | Insured mortgages on owner-occupied 1 to 4 unit homes. CMHC minimum down is the normal tiered minimum for 1 to 2 units, and 10% for 3 to 4 units. Part of the rent can count toward qualifying (lender rules vary). |
| US | FHA allows 3.5% down on 1 to 4 units if you live in one; Fannie Mae allows 5% down on owner-occupied 2 to 4 unit homes; VA allows 0% for eligible veterans. Rental income from other units can partly count. |
| UK | Taking a lodger in your home: Rent a Room relief makes up to £7,500 a year of lodger income tax-free (half each if shared). Tell your lender and insurer. Converting to separate flats needs consent and often a buy-to-let mortgage. |

Worked example (Canada): first-time buyer, duplex at $700,000. Minimum down = 5% of $500,000 + 10% of $200,000 = $45,000. Loan $655,000 is 93.6% of the price, so the CMHC premium is 4.00%, plus 0.20% for a 30-year amortization = 4.20% ($27,510) added to the loan: $682,510. At an illustrative 4.5% over 30 years the payment is about $3,441 a month. Rent the other unit at $1,800 and the owner's net housing cost is about $1,641 before tax, insurance and upkeep. Provincial sales tax on the premium (Ontario, Manitoba, Quebec) is paid in cash at closing.

Tax note: in Canada, renting part of your home keeps the principal residence exemption only if there's no structural change and you claim no capital cost allowance (CCA, tax depreciation); a separate unit is treated as a rental. In the US the rented unit is a rental for tax.

## BRRRR (buy, rehab, rent, refinance, repeat)

Buy a run-down property below value, renovate, rent it, refinance at the new value to pull your cash out, repeat.

Worked example: buy for $300,000 with $75,000 down plus $10,000 closing, renovate for $40,000 (total cash $125,000). New appraisal $400,000. Refinance at 75%: $300,000 loan, which repays the original $225,000 loan and returns $75,000. Cash still tied up: $50,000. Now check the property still cash-flows on the bigger loan.

Limits: Canadian federally regulated lenders cap refinances at 80% loan-to-value; US cash-out refinances on investment property are usually lower (often 70% to 75%); appraisals come in short; renovations overrun (add 15% to 20%); rates may rise before the refinance; highly leveraged portfolios fail together in a downturn. It suits people with trade skills and cash reserves.

## Flipping and how flips are taxed

| Region | Rule |
|---|---|
| Canada, federal | **Residential property flipping rule** (in force January 1, 2023): profit on a housing unit in Canada (including a rental, or a right to buy one) owned less than 365 consecutive days is **fully taxable business income**. No 50% capital gains inclusion, no principal residence exemption, and losses are deemed nil. Exempt if the sale is due to a life event: death of you or a related person; a related person joining your household (or you joining theirs); marriage or common-law breakdown (at least 90 days apart); a threat to personal safety; serious illness or disability; involuntary job loss of you or your spouse; an eligible relocation for work, business or full-time post-secondary study; insolvency; destruction or expropriation. Revenu Québec applies the same rule. |
| Canada, other | Holding 365 days or more doesn't make it a capital gain: someone who buys to resell can still be taxed on business income. Assignment sales of new homes are subject to GST/HST. **BC home flipping tax** (since January 1, 2025): a provincial tax of up to 20% of the profit on BC homes sold within 730 days, tapering to zero from day 366 to day 730. |
| US | Held a year or less: short-term gain taxed as ordinary income. Frequent flippers can be classed as dealers: ordinary income plus self-employment tax, and no 1031 exchange. |
| UK | Buying to resell can be a trade: income tax and National Insurance on profit, not capital gains tax. The 5% SDLT surcharge applies if you own another home. Many mortgage lenders won't lend on a home the seller has owned under 6 months. |

Flip maths: profit = sale price minus purchase, renovation, monthly holding costs, buying and selling costs, and tax. A common screen: pay at most 70% of the after-repair value minus repairs. Worked example (Canada): buy $400,000, sell $460,000 in 10 months, all costs $20,000, profit $40,000. Under the flipping rule all $40,000 is taxable income; if it had been a capital gain, $20,000 would have been taxable. At a 45% marginal rate that is $18,000 of tax instead of $9,000.

## REITs (real estate investment trusts)

A REIT owns income property and pays out most of its income. Buying a REIT ETF gives diversified property exposure for a few hundred dollars, daily liquidity, professional management and no tenant calls.

| Region | How distributions are taxed | Where to hold |
|---|---|---|
| Canada | Mix of income, capital gains and return of capital (ROC, which lowers your cost base). See T3 slip. | TFSA or RRSP usually best; non-registered needs ACB tracking |
| US | Mostly ordinary (non-qualified) dividends; the Section 199A 20% deduction applies to qualified REIT dividends | IRA or 401(k) usually best |
| UK | Property income distributions (PIDs) are taxed as property income, usually paid with basic-rate tax withheld | ISA or SIPP |

REITs trade like stocks in the short run (they fell further than the broad market in 2008 to 2009) and are rate-sensitive. A broad all-world index fund already holds some, so most people don't need a separate allocation.

## Mortgage rules by region

### Canada

| Rule | Detail |
|---|---|
| Minimum down payment | 5% of the first $500,000; 10% of the part from $500,000 to $1.5 million; 20% if $1.5 million or more |
| Mortgage default insurance | required below 20% down; premium added to the loan |
| Insured price cap | under $1.5 million (raised from $1 million on December 15, 2024) |
| Maximum amortization | 25 years if insured; 30 years insured for first-time buyers (any home) and anyone buying a newly built home (since December 15, 2024); uninsured loans commonly up to 30 years |
| Stress test (minimum qualifying rate) | qualify at the greater of your contract rate + 2% or 5.25%, for insured and uninsured mortgages; OSFI has kept this level |
| Switching at renewal | a straight switch to another lender at renewal (same amount and amortization) no longer requires re-passing the stress test (since November 21, 2024) |
| Debt ratios (CMHC, insured) | GDS (housing costs ÷ gross income) up to 39%; TDS (all debts) up to 44% |
| Refinance and HELOC | refinance up to 80% of value; the revolving HELOC part up to 65% (federally regulated lenders) |
| OSFI loan-to-income limits | since 2025, each federally regulated lender caps the share of its new uninsured loans above 4.5 times income |

CMHC premiums (25-year amortization; +0.20% for 30-year insured): 4.00% at 90.01% to 95% loan-to-value, 3.10% at 85.01% to 90%, 2.80% at 80.01% to 85%.

Minimum down payment examples: $400,000 home: $20,000 (5%). $750,000: $25,000 + $25,000 = $50,000 (6.7%). $1,200,000: $25,000 + $70,000 = $95,000 (7.9%). $1,600,000: $320,000 (20%).

Stress test worked example: a $500,000 mortgage at a 5% contract rate over 25 years costs $2,908 a month, but you must qualify at 7%: $3,502 a month. With $350 a month property tax and $100 heat, GDS = $3,952 ÷ monthly income ≤ 39%, so you need gross income of about $121,600 a year.

Budget 2026 (tabled November 5, 2026) proposed, among other things, letting lenders insure 20%-down "insurable" mortgages on homes up to $1.5 million with 30-year amortizations for first-time buyers and new builds. These are proposals; check whether they have taken effect.

### United States

| Rule | Detail |
|---|---|
| Stress test | none like Canada's. Lenders must verify ability to repay; debt-to-income (DTI) is usually capped around 43% to 50% depending on the program; adjustable loans are qualified at a higher rate |
| Conventional | as little as 3% down for eligible first-time buyers (Fannie Mae HomeReady, Freddie Mac Home Possible, 97% loan programs); private mortgage insurance (PMI) below 20% down. PMI can be cancelled on request at 80% of original value and ends automatically at 78% (Homeowners Protection Act) |
| FHA | 3.5% down with a credit score of 580+, 10% with 500 to 579; mortgage insurance premium for the life of the loan if under 10% down (11 years if 10% or more) |
| VA | 0% down for eligible veterans and service members; funding fee instead of PMI |
| USDA | 0% down in eligible rural areas, income limits apply |
| Conforming loan limit (Fannie Mae and Freddie Mac), 2026 | $832,750 for one unit in most areas; up to $1,249,125 in high-cost areas. 2027: $855,400. Bigger loans are "jumbo", usually needing 10% to 20% down and stricter checks |

### United Kingdom

| Rule | Detail |
|---|---|
| Minimum deposit | 5% (95% loan-to-value mortgages exist; better rates at 60%, 75%, 85% and 90% LTV). A government guarantee scheme backs lenders' 91% to 95% loans |
| Affordability | lenders must check affordability under FCA rules, including a stress on future rates; most cap loans at about 4.5 times income; the Bank of England limits each lender's share of new loans at 4.5 times income or more to 15% |
| Typical loan | 2 or 5-year fix, then the lender's standard variable rate; early repayment charges inside the fix |
| Buy-to-let | usually 25% deposit; rent must cover typically 125% to 145% of the interest at a stressed rate. Example: a £200,000 interest-only loan stressed at 5.5% needs rent of about £1,146 a month at 125% cover, or £1,329 at 145% |

## Transfer taxes and closing costs

| Region | Tax on buying |
|---|---|
| Quebec | "Welcome tax" (droits de mutation immobilière), set by brackets indexed each year; Montreal and some cities add higher top brackets. Paid to the municipality a few months after closing. No province-wide first-buyer exemption (some municipalities offer programs). Notary fees on top |
| Ontario | provincial land transfer tax, plus Toronto's municipal tax; first-time buyer refunds (up to $4,000 provincial) |
| BC | property transfer tax; first-time buyer and newly built home exemptions |
| Alberta, Saskatchewan | small land title registration fees instead of a transfer tax |
| US | varies by state and county (some have none); closing costs are often quoted at 2% to 5% of the loan |
| England and Northern Ireland | SDLT: 0% to £125,000; 2% to £250,000; 5% to £925,000; 10% to £1.5 million; 12% above. First-time buyers: 0% to £300,000, 5% from £300,001 to £500,000, no relief above £500,000. +5% on every band for additional homes; +2% for non-UK residents |
| Scotland, Wales | LBTT and LTT, separate rates |

SDLT worked examples: £295,000 first home: £0 (would be £4,750 for a mover). £450,000 first home: 5% of £150,000 = £7,500 (mover £12,500). £600,000 first home: no relief, £20,000.

## Foreign buyer rules in 2026

| Region | Rule |
|---|---|
| Canada, federal | Prohibition on the Purchase of Residential Property by Non-Canadians Act: in force since January 1, 2023, extended to **January 1, 2027**. Covers residential property of up to 3 dwelling units in census metropolitan areas and census agglomerations; exceptions include permanent residents, refugees and some work-permit holders; fines up to $10,000. **Budget 2026 (November 5, 2026) proposed extending it to January 1, 2029 while exempting newly built homes.** That needs legislation: check the Department of Finance or Justice Laws for the current end date before advising anyone. |
| Canada, provinces | Ontario non-resident speculation tax 25% province-wide; BC additional property transfer tax 20% in specified areas, plus BC's speculation and vacancy tax |
| US | No federal ban. Several states restrict purchases by people or entities linked to "foreign adversary" countries. A buyer from a foreign seller usually must withhold 15% of the gross price under FIRPTA |
| UK | No ban. 2% SDLT surcharge for non-residents in England and Northern Ireland; overseas companies owning UK land must register their owners on the Register of Overseas Entities |

## First-home programs

| Region | Program | Key numbers (check year) |
|---|---|---|
| Canada | FHSA | $8,000 a year, $40,000 lifetime; deductible going in, tax-free out for a qualifying first home (details in `accounts-canada.md`) |
| Canada | RRSP Home Buyers' Plan | withdraw up to $60,000 per person; repay over 15 years |
| Canada | First-time home buyers' tax credit | federal $10,000 amount (worth $1,500); Quebec has its own credit |
| Canada | First-time home buyers' GST/HST rebate | law since March 12, 2026: up to $50,000 (full GST) on a new home up to $1 million, phased out to zero at $1.5 million (a $1.25 million home gets $25,000). Check CRA for eligible agreement dates |
| UK | Lifetime ISA | open at 18 to 39; £4,000 a year, 25% bonus (up to £1,000 a year); first home up to £450,000; otherwise a 25% withdrawal charge before 60. From October 29, 2026, buyers above the cap pay a reduced 20% charge |
| UK | First Time Buyer ISA | announced to replace the LISA for new savers from April 2029: £4,000 a year, 25% bonus, £450,000 cap, open from 18, home purchase only. Existing LISAs continue |
| US | State housing finance agencies | down payment assistance grants or second loans, often income-limited |
| US | IRA first-home withdrawal | up to $10,000 lifetime without the 10% early-withdrawal penalty (income tax still due on traditional IRA money) |

Order for a Canadian first-time buyer: FHSA first (deduction plus tax-free withdrawal), then the HBP if more is needed, then TFSA. The FHSA and HBP can be combined for the same home.

## Landlord rules vary: know them before buying

| Region | Key points |
|---|---|
| Quebec | The Tribunal administratif du logement (TAL) rules on rents and evictions. Leases renew automatically; a tenant can refuse a proposed increase within a month, and the landlord must then apply to the TAL or keep the rent. A June 2024 law paused evictions for subdivision, enlargement or change of use for 3 years. A new building's 5-year exemption from TAL rent fixing protects the landlord only if the lease states the maximum rent for those years. |
| Ontario | Landlord and Tenant Board; units first occupied before November 15, 2018 are capped at the yearly rent guideline. |
| US | State and city law: rent control in a few places, security-deposit caps; the federal Fair Housing Act bans discrimination. |
| UK (England) | Renters' Rights Act: from May 1, 2026 section 21 "no-fault" evictions ended and tenancies became periodic; rent can rise once a year and be challenged at tribunal. |

Self-managing is a part-time job, and a bad tenant can cost a year of rent.

## Tax on rental income, in brief

- **Canada**: net rent at your marginal rate; CCA is optional, recaptured on sale, and can't create a rental loss; sale gains are capital gains unless the flipping rule or business treatment applies.
- **US**: residential depreciation over 27.5 years, recaptured at up to 25%; 1031 exchanges defer gains (45 days to identify, 180 to close); home sale exclusion $250,000 single, $500,000 married (lived in 2 of the last 5 years).
- **UK**: mortgage interest gives only a 20% tax credit (section 24); residential CGT at 18% or 24%, reported and paid within 60 days; Making Tax Digital from April 2026 for landlords with qualifying income over £50,000.

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| Using the 1% rule or "rent covers mortgage" as the analysis | Full NOI with vacancy, repairs, reserve and management; then DSCR and cash-on-cash |
| Counting appreciation as income | Treat it as a bonus; the deal should stand on cash flow or the person should accept it's a price bet |
| Stretching to the maximum approval | Banks approve what you can repay, not what leaves room to save; aim for housing at or below about 30% of gross income |
| Buying a rental before retirement accounts are funded | Usually fill TFSA, RRSP, FHSA, 401(k) match, ISA first; property is a concentrated, leveraged, illiquid add-on |

## Sources

- Financial Consumer Agency of Canada, down payment page: https://www.canada.ca/en/financial-consumer-agency/services/mortgages/down-payment.html
- OSFI, minimum qualifying rate for uninsured mortgages: https://www.osfi-bsif.gc.ca/en/news/osfi-maintains-minimum-qualifying-rate-uninsured-mortgages
- CRA, residential property flipping rule: https://www.canada.ca/cra-property-flipping
- Department of Finance Canada, Budget 2026 and foreign buyer ban announcements: https://www.canada.ca/en/department-finance.html
- CRA, first-time home buyers' GST/HST rebate: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/gst-hst-rebates/first-time-home-buyers-gst-hst-rebate.html
- BC home flipping tax: https://www2.gov.bc.ca/gov/content/taxes/income-taxes/bc-home-flipping-tax
- FHFA, conforming loan limits for 2026: https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-values-for-2026
- gov.uk, SDLT residential rates: https://www.gov.uk/stamp-duty-land-tax/residential-property-rates
- gov.uk, Lifetime ISA: https://www.gov.uk/lifetime-isa
- HM Treasury, First Time Buyer ISA consultation response (October 2026): https://www.gov.uk/government/consultations/first-time-buyer-isa-consultation
- gov.uk, Renters' Rights Act: https://www.gov.uk/government/news/when-will-the-renters-right-act-come-into-force
- Jordà, Knoll, Kuvshinov, Schularick and Taylor, "The Rate of Return on Everything, 1870 to 2015", Quarterly Journal of Economics (2019)
