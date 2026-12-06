# Business building: base rates, picking a business, validating an idea, unit economics (CAC, LTV, payback, gross and contribution margin), pricing, first 10 customers, legal structure in brief, funding by region (bootstrapping, BDC, Futurpreneur, SBA 7(a), Start Up Loans, angels, VC), cash-flow survival, hiring, systems, buying a business, selling and exit multiples

Last checked: December 2026. A working playbook for starting, buying, running and selling a small or growing business in Canada (Quebec where it differs), the US and the UK/EU. Programme terms come from the SBA, Futurpreneur, BDC and GOV.UK; survival data from the BLS, ISED and the ONS; small-business sale data from BizBuySell. Tax and legal structure belong to the `accountant` and `legal-advisor` skills if available.

## Base rates before you start

| Region | Share of new businesses still open after 5 years | Source |
|---|---|---|
| US (private establishments) | about 50 to 51% | BLS Business Employment Dynamics |
| Canada (employer businesses, 1 to 99 employees) | 67.4% (47.5% after 10 years) | ISED Key Small Business Statistics 2024 |
| UK (all registered businesses born in 2019) | 38.4% | ONS Business demography 2024 |

Survival is not the same as a good living: Hamilton (2000, Journal of Political Economy) found most US entrepreneurs earned less than they would have as employees, with a median gap of about 35% after 10 years. Collections of startup post-mortems (for example CB Insights') keep putting the same two causes at the top: running out of cash and building something nobody needed. Most of this file is about avoiding those two. Full base rates are in `zero-to-million.md`.

## Picking a business

| Type | Start-up cash | Gross margin | Time to first revenue | Scales by | Main risk | How it's valued on sale |
|---|---|---|---|---|---|---|
| Skilled service (trades, bookkeeping, consulting, agencies) | Low | Medium to high | Days to weeks | Hiring and training people | Owner becomes the bottleneck | Multiple of seller's discretionary earnings (SDE) |
| Local physical business (restaurant, retail, gym) | High (fit-out, lease, inventory) | Low to medium | Months | More locations | Fixed costs and long leases | SDE or EBITDA multiple |
| Physical product (e-commerce, manufacturing) | Medium to high (inventory) | Medium | Weeks to months | Channels and ad spend | Cash tied up in stock, ad costs | SDE or EBITDA multiple |
| Software (SaaS, apps) | Low cash, high time | High | Months to years | Distribution | Building what nobody buys | Revenue or EBITDA multiple, depends on growth |
| Franchise | Medium to high (fees plus fit-out) | Set by the system | Months | More units | Fees, rules, the franchisor's health | Multiple, subject to franchisor approval |

Four filters for picking:

1. **People already pay for it.** Existing competitors are evidence of demand, not a reason to stop.
2. **You have an edge.** A skill, a licence, an audience, a relationship, a cost advantage.
3. **The margin allows mistakes.** Gross margin under about 30% leaves little room for errors and marketing.
4. **It can eventually run without you.** That is what makes it sellable; a job you own is worth much less than a business.

Myth: "you need a new idea." Most profitable small businesses are ordinary businesses run better than the local competition.

## Validating an idea

Validate with behaviour (money, time, commitment), not opinions.

| Step | What you do | Pass signal |
|---|---|---|
| 1. Problem interviews | 15 to 30 conversations with people who have the problem. Ask what they did last time, what it cost, what they use now. Avoid "would you buy...?" | People describe the pain unprompted and already spend money or time on it |
| 2. Offer test | A one-page offer with a real price | People ask how to buy |
| 3. Pre-sale or deposit | Ask for payment before building, or a refundable deposit | Real money from people who aren't friends |
| 4. Concierge version | Deliver the result by hand, behind the scenes | Customers come back or refer others |
| 5. Small paid test | Spend a small, fixed budget on one channel | Cost to win a customer is below what a customer is worth (see below) |

Write kill criteria before you start: "If I can't get five paying customers in 60 days, I stop or change the offer." The principles behind step 1 are set out well in Rob Fitzpatrick's book The Mom Test.

## Unit economics

| Term | Meaning | Formula |
|---|---|---|
| Gross margin | What's left after direct costs of delivering the product | (Revenue - cost of goods sold) / revenue |
| Contribution margin | What each sale contributes after all variable costs (direct costs, payment fees, commissions, shipping) | (Price - all variable costs) / price |
| CAC (customer acquisition cost) | Sales and marketing spend to win one customer | Sales and marketing spend / new customers in the period |
| LTV (lifetime value) | Gross profit a customer brings over their life | Monthly revenue per customer x gross margin / monthly churn (for subscriptions) |
| LTV:CAC | Payoff on acquisition spend | LTV / CAC |
| CAC payback | Months of gross profit to earn back CAC | CAC / (monthly revenue per customer x gross margin) |
| Churn | Share of customers or revenue lost each month | Lost / starting count |
| Break-even | Volume where contribution covers fixed costs | Fixed costs / contribution per unit |

Rules of thumb (not laws): LTV:CAC of 3 or more, and CAC payback under about 12 months for subscription businesses selling to small firms. Bigger enterprise contracts tolerate longer paybacks.

**Worked example, software subscription.** Price $100 a month, gross margin 80%, monthly churn 3%, CAC $1,200.

- LTV = $100 x 0.80 / 0.03 = $2,666.67
- LTV:CAC = 2.22 (below 3: growing faster burns cash)
- Payback = $1,200 / $80 = 15 months
- Cut churn to 2%: LTV = $4,000, LTV:CAC = 3.33. Retention often beats more marketing.

**Worked example, home service visit.** Price $250; technician labour $90; parts $30; card fees 3% ($7.50).

- Contribution per visit = $250 - $90 - $30 - $7.50 = $122.50 (49%)
- Marketing cost per new customer $150; average customer books 3 visits a year for 2 years: 6 x $122.50 = $735 contribution, so LTV:CAC = 4.9
- Fixed costs (rent, admin, vehicles, owner's base pay) $15,000 a month: break-even = $15,000 / $122.50 = 122.4, so 123 visits a month

Common mistake: computing LTV on revenue instead of gross profit, or ignoring churn. Either can make a losing business look like a winner.

## Pricing

Methods: cost-plus (cost plus a mark-up, simple but leaves money on the table), competitor-based (fine for commodities), value-based (priced from the customer's gain, best when the result is measurable).

The price-volume maths most owners never run:

| Gross margin | Cut price 10%: extra volume needed to keep the same gross profit | Raise price 10%: volume you can lose and still keep the same gross profit |
|---|---|---|
| 30% | +50% | 25% |
| 50% | +25% | 16.7% |

Check: at 30% margin, a $100 sale makes $30. At $90 it makes $20, so you need 1.5 times the sales. At $110 it makes $40, so 75% of the sales gives the same $30 per original sale.

Tactics that work for small firms: good-better-best tiers, a minimum job size, annual prepayment for a discount (improves cash), yearly price reviews with notice, and charging for rush or after-hours work. Competing on price is a game the biggest player wins.

## The first 10 customers

1. **Warm network.** List 100 people who could buy or refer. Tell them exactly what you do and who it's for.
2. **Direct outreach.** Short, specific messages to people with the problem.
3. **Where buyers already gather.** Industry groups, trade associations, local business groups, online communities (give help before pitching).
4. **Partners.** Businesses that serve the same customers without competing (an accountant for a bookkeeper, a realtor for a home inspector).
5. **Local search.** For local services, a complete Google Business Profile and genuine reviews.

Outreach script: "Hi [name], I help [type of customer] with [specific problem], usually [result] in [time]. I'm taking on three new clients this month at [price or "an introductory rate"]. Would a 15-minute call next week be useful?"

Track the funnel weekly: conversations, proposals, wins, and why you lost. After ten customers, ask each one why they bought and where they heard of you; that answer is your marketing plan.

## Legal structure in brief

| Region | Common forms | Key points |
|---|---|---|
| Canada | Sole proprietorship, partnership, corporation (federal or provincial) | A Canadian-controlled private corporation (CCPC) can get the small business deduction (federal rate 9% on the first $500,000 of active business income). Quebec: register with the Registraire des entreprises; the Quebec small business rate generally needs 5,500 paid hours in the year for the full benefit, reduced gradually between 5,500 and 5,000 hours and lost below 5,000 (unless in the primary or manufacturing sectors), so a one-person company may pay Quebec's general rate. Quebec announced a lower small business rate in 2026; check Revenu Québec for the current figure. |
| US | Sole proprietorship, LLC, S-corporation election, C-corporation | LLCs and S-corps pass income through to owners. C-corporations pay 21% federal corporate tax, and their shares may qualify for the section 1202 small business stock exclusion on sale. Most venture investors want a Delaware C-corporation. |
| UK | Sole trader, partnership, LLP, limited company | Corporation tax is 19% on profits up to £50,000 and 25% above £250,000, with marginal relief between. Companies register at Companies House. |

Incorporate when the tax saving, liability protection or investor requirement outweighs the extra accounting cost. Personal guarantees on leases and loans pierce the liability shield in practice. Ask the `accountant` skill or a professional before choosing.

## Funding: the ladder

Climb only as high as you need. Each rung up costs more in control or risk.

| Rung | Cost | Fits |
|---|---|---|
| Customer money (deposits, prepayment, annual plans) | Free | Services, pre-sales |
| Personal savings | Your safety net | Keep 6 to 12 months of personal expenses separate |
| Friends and family | Relationships | Put it in writing; only money they can lose |
| Bank loan or line of credit | Interest plus a personal guarantee | Businesses with cash flow or assets |
| Government-backed loans | Interest; easier approval | See region table |
| Grants and tax credits | Paperwork | R&D, hiring, exports (for example SR&ED in Canada, SBIR in the US, R&D relief in the UK) |
| Angels | Equity (often 10 to 25% of the company early on) | High-growth ideas |
| Venture capital | Equity, board seats, pressure for a large exit | Very large markets only |

Government-backed programmes:

| Region | Programme | Key terms (check current terms before applying) |
|---|---|---|
| Canada | Futurpreneur | Ages 18 to 39, Canadian citizens or permanent residents; start-up loan up to $75,000, plus possible BDC financing up to $50,000 (conditions apply); up to two years of one-on-one mentorship |
| Canada | BDC (Business Development Bank of Canada) | Federal Crown corporation: term loans, working capital, acquisition and transition financing, advisory services, venture capital |
| Canada | Canada Small Business Financing Program | Government partly guarantees loans made by banks and credit unions for equipment, property and leasehold improvements |
| Quebec | For example Investissement Québec and local regional funds | Loans and guarantees, often alongside a bank |
| US | SBA 7(a) | Up to $5 million through approved lenders; SBA guarantee generally 85% for loans up to $150,000 and 75% above; terms up to 10 years for working capital, equipment and acquisitions, 25 years for real estate; minimum 10% equity injection for start-ups and complete changes of ownership under SOP 50 10 8; SOP 50 10 8.1 (effective 1 October 2026) tightened citizenship and residency rules, so confirm eligibility with a lender |
| US | SBA 504; SBA Microloans | 504 for real estate and major equipment; Microloans up to $50,000 through nonprofit intermediaries |
| UK | Start Up Loans (British Business Bank) | £500 to £25,000 per person, fixed 7.5% a year, 1 to 5 years, up to 12 months of free mentoring; UK resident aged 18 or over, business trading under 5 years |
| UK | SEIS and EIS (for investors) | Investors get income tax relief (50% under SEIS, 30% under EIS) for buying new shares in qualifying companies; ask HMRC for advance assurance |
| EU | National promotional banks (for example Bpifrance, KfW) and EU-backed guarantees through local banks | Varies by country |

## What venture capital expects

- **A market big enough for a fund-returning outcome.** A VC fund needs a few investments to return the whole fund; a company that can only become a nice $20M business is a poor fit, however good it is.
- **Fast growth.** Software investors often cite tripling revenue two years running, then doubling (a rule of thumb, not a requirement).
- **Ownership.** Each priced round commonly sells around a fifth of the company; Carta's December 2025 medians for software rounds were 19.5% at seed and 18% at Series A.
- **Control terms.** Board seats, liquidation preferences, protective provisions. See `ceo-playbook.md`.
- **Time.** 7 to 10 years to an exit is normal, and most companies don't make it: only about 13 to 17% of 2022 seed companies raised a Series A within two years (Carta).

If the business is a good, profitable small company, that is a success. It just isn't a venture business, and taking VC money pushes it toward a swing-for-the-fences outcome that usually ends at zero.

## Cash-flow survival

Profit is an opinion; cash is a fact. Profitable businesses die when cash runs out between paying costs and getting paid.

**The cash conversion cycle:** days to collect from customers + days inventory sits - days you take to pay suppliers. Example: on $100,000 a month of sales (about $3,333 a day), customers paying in 45 days ties up about $150,000. Collecting in 30 days instead frees about $50,000.

**A 13-week cash forecast**, updated weekly: opening cash, expected receipts by week, payroll, rent, suppliers, tax remittances, loan payments, closing cash. Anything below a safety floor (for example one month of fixed costs) is a red flag for action now.

Levers, in the order to pull them: invoice the same day and require deposits; shorten payment terms and charge late fees; cut slow-moving inventory; negotiate supplier terms; arrange a line of credit before you need it (banks lend to businesses that don't look desperate); cut or defer discretionary spending.

Money that isn't yours: sales tax collected (GST/HST and QST, US state sales tax, UK VAT) and payroll deductions withheld from staff. Keep them in a separate account. Unpaid source deductions can make directors personally liable in Canada and the UK, and unpaid trust fund taxes can do the same for responsible people in the US.

## Hiring

Hire when you are turning down work, or when an hour of your time earns much more than the hire costs. The first hires usually take repeatable work off the owner (delivery, admin, scheduling) so the owner can sell and manage.

| Point | Canada | US | UK |
|---|---|---|---|
| Employer payroll costs on top of wages | CPP (QPP in Quebec), EI (employer pays 1.4 times the employee premium), Quebec also QPIP, the Health Services Fund and CNESST | Social Security and Medicare 7.65% up to the wage base, federal and state unemployment, workers' compensation | Employer National Insurance 15% above £5,000 a year per employee (since April 2025); Employment Allowance of up to £10,500 for eligible employers (since April 2025); auto-enrolment pension contributions |
| Contractor vs employee | Decided by the real relationship; Revenu Québec has its own test | IRS common-law test; some states are stricter | Employment status tests; IR35 for contractors working through their own company |

Hiring well: write a scorecard (the outcomes the role must deliver in its first year), use the same structured questions for every candidate, include a paid work sample, check references by asking about specific results. Structured interviews predict job performance better than unstructured chats in decades of research (see `ceo-playbook.md`). Agree a 90-day plan on day one.

## Systems

A business you can sell runs on systems, not the owner's memory.

- **Written procedures** for anything done more than twice a month (checklists beat manuals).
- **One customer system** (a CRM) holding every lead, quote and job.
- **Monthly bookkeeping close** within 10 to 15 days of month end; a profit and loss statement, balance sheet and cash flow you actually read.
- **A one-page weekly dashboard**: cash, sales, pipeline, gross margin, customer complaints, and the one number that drives your model.
- **Owner-independence test**: could you take four weeks off without revenue dropping? If not, that's the next system to build. It's also the biggest driver of sale price.

## Buying an existing business

Buying skips the riskiest years: the customers, staff and cash flow already exist. You pay for that with a purchase price and usually debt.

**What small businesses sold for.** BizBuySell's 2025 year in review (US small businesses sold through its marketplace and brokers): median sale price $350,000, median cash flow $158,950, average cash-flow multiple 2.61, average revenue multiple 0.69, and businesses sold for about 94% of asking price. Those are small, owner-operated businesses; larger companies with professional management sell for higher multiples.

**Due diligence checklist:**

- Three years of tax returns matched to the profit and loss statements and bank deposits.
- Add-backs (owner perks added back to profit): each one evidenced; be sceptical of large ones.
- Customer concentration: any customer over 10 to 15% of revenue is a risk.
- Owner dependence: who holds the relationships and the know-how?
- Lease terms and assignment, licences and permits, key staff retention, pending claims.
- Working capital the business needs to run, and whether it's included in the price.

**Worked example (US, SBA-financed).** Seller's discretionary earnings $200,000; price 2.6 times SDE = $520,000.

| Item | Amount |
|---|---|
| Buyer equity (10% injection) | $52,000 |
| SBA 7(a) loan | $468,000 |
| Payment at an assumed 10% over 10 years | $6,185 a month, $74,216 a year |
| SDE less a market salary for the buyer ($80,000) and equipment replacement ($10,000) | $110,000 |
| Debt service coverage ratio (cash available / debt payments) | 1.48 |

Lenders commonly look for coverage of at least about 1.25. A seller note (the seller lending part of the price) on full standby for the whole loan term can count toward up to half of the required equity injection under SOP 50 10 8. In Canada, the same deal is usually a bank or BDC loan plus a vendor take-back (seller financing); in the UK, bank debt plus deferred consideration or vendor loan notes.

**Search funds.** A searcher raises money from investors to find, buy and run one business. Stanford GSB's 2024 study of 681 US and Canadian search funds found an aggregate pre-tax IRR of 35.1% and a 4.5 times return on invested capital for investors. Historically only a bit over half of searchers acquire a company, and aggregate returns are pulled up by a few big winners. The searcher's personal outcome is a salary plus an equity share that vests over time.

## Selling a business and exit multiples

What drives the multiple a buyer will pay:

| Raises the multiple | Lowers it |
|---|---|
| Recurring or contracted revenue | One-off project revenue |
| Growth, documented pipeline | Flat or falling sales |
| Runs without the owner | Owner holds all relationships |
| Diversified customers | One customer over 20% of revenue |
| Clean, accountant-prepared books | Cash sales, mixed personal expenses |
| Larger size (more buyers, cheaper financing) | Very small (buyers must use SBA or seller financing) |

Prepare 1 to 3 years ahead: clean books, owner out of daily operations, contracts in writing, leases extended, staff incentives to stay through a sale.

Deal terms matter as much as the headline price: cash at closing vs seller financing, earn-outs (payment tied to future results; often disputed), non-compete and transition period, and whether it's an asset sale or a share sale (taxed very differently).

Tax on a sale, in one line each (details from the `accountant` skill):

- **Canada:** selling shares of a qualified small business corporation can use the lifetime capital gains exemption, $1.25M per person since 25 June 2024, if the holding-period and asset tests are met. Capital gains inclusion stays at 50% (the proposed increase was cancelled in March 2025).
- **US:** C-corporation stock can qualify for the section 1202 exclusion (rules changed for stock issued after 4 July 2025; see `equity-compensation.md`). Installment sales can spread the tax.
- **UK:** Business Asset Disposal Relief taxes qualifying gains at 14% for 2025/26 and 18% from 6 April 2026, up to a £1M lifetime limit, generally needing at least a 5% shareholding and two years as an officer or employee.

## Sources

- BLS Business Employment Dynamics, establishment survival: https://www.bls.gov/bdm/us_age_naics_00_table7.txt
- ISED, Key Small Business Statistics 2024: https://ised-isde.canada.ca/site/sme-research-statistics/en/key-small-business-statistics/key-small-business-statistics-2024
- ONS, Business demography, UK: 2024: https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/bulletins/businessdemography/2024
- Futurpreneur, Get started: https://www.futurpreneur.ca/en/get-started/
- BDC: https://www.bdc.ca/
- SBA, 7(a) loans: https://www.sba.gov/funding-programs/loans/7a-loans
- SBA, Standard Operating Procedure 50 10 8 and 50 10 8.1 (lender and development company loan programs), published on sba.gov
- GOV.UK, Start Up Loans: https://www.gov.uk/start-up-loans
- GOV.UK, Corporation Tax rates: https://www.gov.uk/corporation-tax-rates
- GOV.UK, Business Asset Disposal Relief: https://www.gov.uk/business-asset-disposal-relief
- CRA, Lifetime capital gains exemption: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-25400-capital-gains-deduction.html
- BizBuySell Insight Report and 2025 year in review: https://www.bizbuysell.com/insight-report/
- Stanford GSB, search fund research: https://www.gsb.stanford.edu/experience/about/centers-institutes/ces/research/search-funds
- Carta data (dilution and graduation rates): https://carta.com/data/
- Hamilton (2000), "Does Entrepreneurship Pay?", Journal of Political Economy
