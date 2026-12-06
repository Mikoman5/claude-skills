# Stock analysis: business model, moat, management, the three statements fast, key ratios, valuation (P/E, PEG, EV/EBITDA, P/FCF, DCF, reverse DCF), red flags, dividends and buybacks, where to read filings, earnings season, a one-page checklist

Last checked: December 2026. How to analyse a single company and give a clear, reasoned view without promising anything. Filing rules come from the SEC (US), the Canadian Securities Administrators and SEDAR+ (Canada), and the FCA and Companies House (UK). Claude must never state a share price, market cap or multiple from memory as if it were current: ask the person for today's figures or tell them where to look them up, and say which date any number refers to.

## Ground rules for Claude

- **Analysis, not a tip.** Give a view with reasons ("looks expensive unless growth stays above 15% for a decade"), the bull and bear case, and what would change the view. The decision is the person's.
- **Single stocks are optional.** The evidence in `investing-principles.md` says most people do best with index funds. Treat stock picking as a satellite: a common guardrail is no single stock above 5% to 10% of investable assets, and all "conviction" picks together kept to an amount the person could watch fall by half.
- **Never** help with insider trading (trading on material non-public information), pump-and-dump schemes or spreading false rumours. If someone says they "heard from a friend at the company", say plainly that trading on it may be illegal.
- Point traders to `trading.md` and options questions to `options-derivatives.md`.

## The 10-minute first look

1. **What does it sell, to whom, and how does it get paid?** One sentence. If you cannot write it, stop.
2. **Is it growing?** Revenue over 5 years, not 1 quarter.
3. **Does it make real money?** Operating margin and free cash flow, not just "adjusted" earnings.
4. **Is the balance sheet safe?** Net debt vs cash flow; when debt comes due.
5. **Is the share count rising?** Dilution quietly shrinks your slice.
6. **What does the price assume?** A reverse DCF (below) turns the price into a growth rate you can judge.
7. **What could kill it?** Competition, regulation, one big customer, technology change, fraud.

## Business model and moat

A moat is a durable advantage that lets a company earn returns on capital above its cost of capital for many years. Without one, competition pulls profits down.

| Moat source | What it looks like | Examples of the category | How to test it |
|---|---|---|---|
| Network effects | Each new user makes it more valuable for others | Payment networks, marketplaces, exchanges | Market share stable or rising; take rate holding |
| Switching costs | Leaving is painful or risky | Enterprise software, core banking systems | High retention (net revenue retention above 100%) |
| Cost advantage | Can sell cheaper and still profit | Scale retailers, low-cost producers | Margins above peers at lower prices |
| Intangibles | Brands, patents, licences, regulatory permits | Consumer brands, drug patents, railways, utilities | Pricing power: raises prices without losing volume |
| Efficient scale | A market only big enough for one or two | Pipelines, airports, niche industrial suppliers | Few competitors, high barriers to entry |

Evidence of a moat shows up in the numbers: return on invested capital (ROIC) above roughly 12% to 15% for many years, through at least one recession. A story with no numbers behind it is not a moat.

Business types and what matters most:

| Type | Key metrics |
|---|---|
| Subscription software | Revenue growth, net revenue retention, gross margin (often 70%+), free cash flow margin, stock-based compensation |
| Banks | Net interest margin, loan losses, capital ratio (CET1), efficiency ratio, deposit base |
| Insurers | Combined ratio (below 100% means underwriting profit), reserve history, float |
| Retail | Same-store sales, inventory turns, margin, rent obligations |
| Resources (oil, mining) | Cost per unit vs commodity price, reserve life, capital spending; earnings swing with prices |
| Utilities, pipelines, REITs | Regulated returns, payout vs cash flow, debt; for REITs use funds from operations (FFO) not earnings |

## Management and capital allocation

| Question | Good sign | Bad sign |
|---|---|---|
| Do they own shares with their own money? | Significant open-market buying | Only grants, regular large sales |
| How are they paid? | Long-term per-share targets (ROIC, free cash flow per share) | Pay tied to revenue size or "adjusted" earnings they define |
| What do they do with cash? | Reinvest at high returns, then buy back below value or pay dividends | Big acquisitions at high prices, empire building |
| Do they tell the truth? | Clear letters that admit mistakes; consistent metrics year to year | Changing definitions, blaming "macro" every quarter |
| Related-party dealings? | None or small and disclosed | Founders leasing property to the company, family on payroll |

Read the proxy circular (US DEF 14A, Canada management information circular, UK remuneration report in the annual report) for pay and ownership.

## The three statements fast

| Statement | Question it answers | Check first |
|---|---|---|
| Income statement | Did it earn a profit this period? | Revenue growth; gross, operating and net margins; one-off items; share count used for EPS |
| Balance sheet | What does it own and owe right now? | Cash, total debt, current assets vs current liabilities, goodwill as a share of equity |
| Cash flow statement | Did cash actually come in? | Operating cash flow vs net income; capital spending; free cash flow; buybacks, dividends, acquisitions |

Key link: **free cash flow (FCF) = operating cash flow minus capital expenditures.** Profit is an opinion (accounting choices); cash is a fact. Over several years operating cash flow should be at or above net income. If profits rise and cash does not, find out why.

## Key ratios

| Ratio | Formula | Rough guide | Trap |
|---|---|---|---|
| Gross margin | (Revenue - cost of goods) / revenue | Higher and stable suggests pricing power | Compare only within an industry |
| Operating margin | Operating income / revenue | Rising over time is good | One-off gains inflate it |
| Return on equity (ROE) | Net income / shareholders' equity | 15%+ is strong | Inflated by debt and by buybacks that shrink equity |
| ROIC | After-tax operating profit / (debt + equity - cash) | Above the cost of capital (roughly 8% to 10%) for years | Definitions vary; be consistent |
| Revenue growth | Year over year, and 5-year compound | Steady beats lumpy | Acquisitions can buy growth |
| Net debt / EBITDA | (Debt - cash) / EBITDA | Under 2x is comfortable for most; utilities run higher | EBITDA ignores capital spending and interest |
| Interest coverage | Operating income (EBIT) / interest expense | Above 5x is comfortable | Falls fast when rates rise or profits drop |
| Current ratio | Current assets / current liabilities | Above 1 | Not useful for banks |
| FCF conversion | Free cash flow / net income | Near or above 100% over time | One good year proves little |
| Share count change | Diluted shares this year vs 5 years ago | Flat or falling | Rising 3%+ a year erodes returns |
| Stock-based compensation (SBC) / revenue | | Low single digits | Software firms often run 10%+; it is a real cost |

EBITDA means earnings before interest, taxes, depreciation and amortisation. It is useful for comparing companies with different debt, but depreciation is real: machines wear out.

## Valuation

Valuation answers one question: what must go right for this price to be a good deal?

| Multiple | Formula | When useful | Trap |
|---|---|---|---|
| P/E (price / earnings) | Price per share / EPS, trailing or forward | Stable, profitable firms | Meaningless for losses; distorted by one-offs and cycles |
| Earnings yield | EPS / price (inverse of P/E) | Compare with bond yields: P/E 25 = 4% earnings yield | Earnings are not all paid out |
| PEG | P/E / expected annual EPS growth (in %) | Quick growth-adjusted check; around 1 is often called fair | Growth forecasts are often too high |
| EV/EBITDA | Enterprise value / EBITDA, where EV = market cap + debt - cash | Comparing firms with different debt | Ignores capital spending |
| EV/Sales | EV / revenue | Early-stage or loss-making growth firms | Says nothing about profit |
| P/FCF and FCF yield | Market cap / free cash flow, or the inverse | Mature cash-generating firms | Subtract stock-based compensation for an honest figure |
| P/B (price / book) | Price / book value per share | Banks, insurers | Weak for asset-light firms |
| Dividend yield | Dividend per share / price | Income stocks | High yield is often a warning (below) |

Cycle trap: cyclical companies (miners, steel, airlines, homebuilders) look cheapest on P/E at the top of the cycle, when earnings peak, and most expensive at the bottom.

Market-level valuation: the cyclically adjusted P/E (CAPE, or Shiller P/E) uses 10 years of inflation-adjusted earnings. High CAPE readings have historically been followed by lower average 10-year returns, and Bengen's withdrawal-rate work uses it (see `retirement-fire.md`), but it has no value for timing when to buy or sell.

### DCF in practice (worked example)

A discounted cash flow (DCF) values a company as the present value of all future free cash flow. Hypothetical company: free cash flow $100 million this year, growing 8% a year for 5 years, then 2.5% a year forever; discount rate 9%; net debt $200 million; 50 million shares.

| Year | Free cash flow ($M) | Present value at 9% ($M) |
|---|---|---|
| 1 | 108.0 | 99.1 |
| 2 | 116.6 | 98.2 |
| 3 | 126.0 | 97.3 |
| 4 | 136.0 | 96.4 |
| 5 | 146.9 | 95.5 |
| Total years 1 to 5 | | 486.4 |

Terminal value at year 5 = 146.9 x 1.025 / (0.09 - 0.025) = $2,317M, worth $1,505.9M today. Enterprise value = 486.4 + 1,505.9 = $1,992.3M. Equity = 1,992.3 - 200 = $1,792.3M, or **$35.85 per share**.

Lessons in the arithmetic:
- **76% of the value sits in the terminal value.** The "forever" assumptions matter more than the next 5 years.
- **Small input changes swing the answer.** Value per share:

| Discount rate \ terminal growth | 2.0% | 2.5% | 3.0% |
|---|---|---|---|
| 8% | $40.00 | $43.27 | $47.20 |
| 9% | $33.56 | $35.85 | $38.52 |
| 10% | $28.73 | $30.40 | $32.32 |

A DCF is a way to make assumptions explicit, not a machine that outputs truth. Present a range, never a single "fair value".

### Reverse DCF

Start from today's price and solve for the growth the market is assuming. Same company, discount rate 9%, terminal growth 2.5%:
- At $60 a share (enterprise value $3,200M), free cash flow must grow about **19.8% a year for 5 years** (or about 11.9% a year for 10 years). Ask: has it ever grown that fast? Can the market support it?
- At $30 a share, the price assumes only about 4.3% a year for 5 years. If the business is truly durable, that may be a margin of safety.

This is the most useful single tool for a "is it overvalued?" question: it turns an opinion about price into a testable question about growth.

## Quality and red flags

| Area | Red flag | What it can mean |
|---|---|---|
| Revenue | Receivables growing much faster than sales | Sales booked before cash is likely to arrive, or loose credit |
| Inventory | Inventory growing much faster than sales | Demand slowing; write-downs ahead |
| Cash vs profit | Net income rising, operating cash flow flat or falling, for 2+ years | Aggressive accounting |
| Capitalised costs | Expenses moved to the balance sheet (software, customer acquisition) at a rising rate | Profits flattered today |
| "Adjusted" earnings | Non-GAAP profit far above GAAP or IFRS profit, every year, with "one-off" charges that recur | Real costs hidden |
| Dilution | Share count up 3%+ a year; heavy stock-based compensation | Your ownership shrinks |
| Debt | Big maturities in the next 2 years with weak cash flow; covenant warnings | Refinancing risk, possible dilution or bankruptcy |
| Goodwill | Goodwill above half of equity after many acquisitions | Overpaid deals; future write-downs |
| Auditor | Auditor resigns or changes; qualified opinion; going-concern warning | Serious |
| Filing | Late filings, restatements, regulator inquiries | Serious |
| Governance | Dual-class shares with no sunset; related-party deals; frequent CFO turnover | Shareholders' interests come second |
| Promotion | Paid promotion, constant press releases, "next big thing" pitches for a tiny company | Possible pump-and-dump |
| Short-seller report | Detailed public allegations | Read the company's specific rebuttal, not just the denial |

Screening scores exist (for example Altman Z-score for distress, Piotroski F-score for financial strength, Beneish M-score for earnings manipulation). Use them to flag companies for a closer look, never as a verdict.

## Dividends and buybacks

Both return cash to owners. Neither creates value by itself: what matters is whether the cash would have earned more inside the business.

| Check | How | Warning level |
|---|---|---|
| Payout ratio (earnings) | Dividends / net income | Above about 80% (except REITs, utilities, pipelines, which pay from cash flow) |
| Payout ratio (cash) | Dividends / free cash flow | Above 100%: the dividend is paid with debt or savings |
| Dividend history | Raised or held through 2008 to 2009 and 2020? | Cut in every downturn |
| Yield vs peers | Compare with similar companies | Yield far above peers is often the market predicting a cut (a "yield trap") |
| Net buybacks | Shares repurchased minus shares issued to staff | "Buybacks" that only offset dilution return nothing |
| Buyback price | Did they buy heavily at peaks and stop at lows? | Poor capital allocation |

Myths to bust:
- **"Dividends are free money."** On the ex-dividend date the share price drops by about the dividend. Total return (price change plus dividends) is what counts.
- **"Living off dividends means never touching capital."** Selling a few shares and receiving a dividend are economically similar; tax treatment differs by region (see `investment-tax.md`).
- **"High yield equals safe income."** Many of the highest yields are about to be cut.

Tax note: the US has charged a 1% excise tax on net share repurchases by public companies since 2023. Dividend taxation by region is in `investment-tax.md`.

## Where to read filings

| Region | Where | Main documents |
|---|---|---|
| US | SEC EDGAR (sec.gov/edgar), free, with full-text search | 10-K annual report (60, 75 or 90 days after year end depending on company size), 10-Q quarterly (40 or 45 days), 8-K material events (generally within 4 business days), DEF 14A proxy (pay, board), Form 4 insider trades (within 2 business days), 13F institutional holdings (45 days after quarter end), Schedule 13D/13G (5%+ holders), S-1 for IPOs |
| Canada | SEDAR+ (sedarplus.ca); insider trades on SEDI (sedi.ca) | Annual financial statements and MD&A (management's discussion and analysis) within 90 days of year end (120 for venture issuers), interim reports within 45 days (60 for venture), annual information form (AIF), management information circular; insider reports within 5 calendar days |
| UK | Company's investor site and the London Stock Exchange's regulatory news (RNS); Companies House (find-and-update.company-information.service.gov.uk) for every UK company | Annual report within 4 months of year end for listed companies, half-year report within 3 months; Companies House accounts due within 6 months (public) or 9 months (private); director dealings announced within days |
| EU | Company sites and each country's officially appointed mechanism; annual reports in ESEF digital format | Same 4-month annual and 3-month half-year rules under the Transparency Directive |

Reading order for a 10-K or annual report: business description, risk factors (skim for anything specific rather than boilerplate), MD&A, the three statements, then the notes on revenue recognition, debt maturities, leases, segment results and stock-based compensation. Read the auditor's report for any qualification or going-concern language.

## Earnings season

Most large companies report within about 6 weeks after each quarter ends; US big banks usually go first.

| Item | What it tells you |
|---|---|
| Revenue and EPS vs consensus estimates | How the market will react in the first minutes; little about long-term value |
| Guidance (management's forecast) | Often moves the price more than the results |
| Margins and free cash flow | The quality of the quarter |
| Segment results | Where growth really comes from |
| Conference call Q&A | What analysts are worried about; how candid management is |
| Share count and buybacks | Dilution |

A stock can fall on "good" results if expectations were higher. Trading around earnings is close to a coin flip with large moves (see `options-derivatives.md` on implied volatility). For long-term owners, an earnings report is a check on the thesis, not a trading signal.

## The one-page stock checklist

Fill in one line each. If more than two answers are "don't know", the analysis is not finished.

| # | Question | Answer |
|---|---|---|
| 1 | What it sells, to whom, how it gets paid | |
| 2 | Moat source and the numbers that prove it (ROIC over 5+ years) | |
| 3 | Revenue growth, 5-year compound | |
| 4 | Operating margin trend | |
| 5 | Free cash flow vs net income, 5 years | |
| 6 | Net debt / EBITDA; next big debt maturity | |
| 7 | Share count change over 5 years; SBC as % of revenue | |
| 8 | Management ownership, pay structure, capital allocation record | |
| 9 | Valuation: P/E, EV/EBITDA, FCF yield vs its own history and peers (with the date of the price used) | |
| 10 | Reverse DCF: growth implied by today's price | |
| 11 | Bull case in two sentences | |
| 12 | Bear case in two sentences | |
| 13 | What would prove the thesis wrong (write it before buying) | |
| 14 | Position size, and what share of the portfolio | |
| 15 | Red flags checked (table above) | |

## How Claude should present a stock view

1. One-line verdict with the condition attached ("A strong business priced for strong growth; attractive only if you believe 12%+ annual cash flow growth for a decade").
2. A short table: business quality, balance sheet, valuation, management, key risk.
3. The bull case, the bear case, and the reverse-DCF assumption.
4. The date of any price or multiple used, and a reminder to check live data.
5. Fit: how much of the portfolio, if any, and whether a broad index fund already gives the person this stock.
6. A clear note that this is analysis, not a recommendation, and that past results do not predict returns.

## Sources

- SEC, EDGAR full-text search and company filings: https://www.sec.gov/edgar/search/
- SEC, Form 10-K general instructions (filing deadlines): https://www.sec.gov/files/form10-k.pdf
- SEC Office of Investor Education, Beginners' Guide to Financial Statements: https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements
- SEDAR+, Canadian public company filings: https://www.sedarplus.ca/
- SEDI, Canadian insider reports: https://www.sedi.ca/
- Companies House, search company accounts and filings: https://find-and-update.company-information.service.gov.uk/
- FCA Handbook, Disclosure Guidance and Transparency Rules (DTR 4, periodic financial reporting): https://www.handbook.fca.org.uk/handbook/DTR/4/
