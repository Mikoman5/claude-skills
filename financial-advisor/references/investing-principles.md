# Investing principles: risk and return, compounding, historical returns, diversification, asset allocation, index vs active (SPIVA), fees, rebalancing, lump sum vs DCA, sequence risk, risk tolerance vs capacity, the behaviour gap

Last checked: December 2026. This file is the evidence base behind every "how should I invest" answer. Return history comes from the Dimson, Marsh and Staunton database (UBS Global Investment Returns Yearbook 2026) and Aswath Damodaran's NYU data set; active vs passive results from S&P Dow Jones Indices' SPIVA scorecards; investor behaviour from Morningstar's Mind the Gap study; lump sum vs cost averaging from Vanguard research. All past returns are history, not a forecast.

## The rules in one screen

| Rule | Why | What Claude says |
|---|---|---|
| Money needed within about 2 years does not belong in stocks | A 30% to 50% fall can happen in any given year | Park it in insured savings, GICs, CDs, T-bills or a money market fund |
| Own the whole market, cheaply | Most active funds trail their index after fees (SPIVA) | A broad index fund or an all-in-one ETF beats most alternatives for most people |
| Costs compound like returns | 1% a year takes about a quarter of a 30-year result | Check the MER, expense ratio or OCF before anything else |
| Time in the market beats timing | Lump sum beat 3-month cost averaging about 2 times in 3 (Vanguard) | Invest when the money arrives, unless fear would make you quit |
| Your behaviour is the biggest risk | The average fund dollar earned 1.2 points a year less than its fund (Morningstar) | Pick a mix you can hold through a 35% fall, then automate it |
| Risk you can afford matters more than risk you enjoy | Capacity (job, horizon, cushion) limits tolerance | Set the stock share by horizon and capacity, then check the feeling |
| No guarantees | Every figure here is a past period | Give ranges, name the source and period, never promise a return |

## Risk and return: what you are paid for

Return is the reward for carrying a risk someone else does not want. The main ones:

| Risk | Who carries it | Rough reward historically |
|---|---|---|
| Inflation and delay (lending short-term to a government) | T-bill and savings holders | Close to inflation: US bills returned 0.5% a year after inflation, 1900 to 2025 (DMS) |
| Term (lending long) | Government bond holders | US bonds 1.6% a year real, 1900 to 2025 |
| Credit (lending to companies) | Corporate bond holders | Extra yield over government bonds, with defaults in recessions |
| Equity (owning businesses) | Shareholders | US equities 6.6% a year real, 1900 to 2025 |
| Concentration (one stock, one sector, one country) | Stock pickers | Not rewarded on average: it can be diversified away for free |

Two consequences Claude should state plainly:

- **Higher expected return always comes with a worse worst case.** Anyone offering high returns "with no risk" is either wrong or running a scam (see `advisors-fees-fraud.md`).
- **Risk you can diversify away is not paid.** Holding 5 stocks instead of 5,000 adds risk without adding expected return.

## Compounding

Compounding means returns earn returns. The engine is time, then the saving rate, then the return.

$500 a month invested at 7% a year (monthly compounding, before fees, tax and inflation):

| Years | Total put in | Ending value | Share from growth |
|---|---|---|---|
| 10 | $60,000 | $86,542 | 31% |
| 20 | $120,000 | $260,463 | 54% |
| 30 | $180,000 | $609,985 | 70% |
| 40 | $240,000 | $1,312,407 | 82% |

Starting early: $300 a month at 7% from age 25 to 65 grows to about $787,000 ($144,000 put in). Starting at 35 gives about $366,000 ($108,000 put in). Ten extra years of $300 a month roughly doubles the result.

Rule of 72: years to double = 72 / annual return. At 7%, about 10.3 years (exact answer 10.2). Formulas and more worked examples are in `financial-math.md`.

**Average return is not compound return.** +50% then -50% averages 0%, but $100 becomes $150 then $75: a 25% loss. Volatility drags compound returns below the average, which is why the arithmetic averages below are higher than the geometric (compound) ones.

## Historical returns by asset class

Always quote these with source and period. They describe one path of history, mostly from a country (the US) that turned out to be the big winner of the 20th century.

### US, 1900 to 2025 (Dimson, Marsh and Staunton, UBS Yearbook 2026)

| Asset | Nominal, per year | Real (after inflation), per year | $1 at start-1900 became (nominal) |
|---|---|---|---|
| US equities | 9.8% | 6.6% | $124,854 |
| US long government bonds | 4.6% | 1.6% | $284 |
| US Treasury bills | 3.4% | 0.5% | $69 |
| US inflation | 2.9% | n/a | $38 needed to buy what $1 did |

Other findings from the same Yearbook:
- Equities were the best-performing asset class in all 21 Yearbook countries with continuous histories since 1900.
- Developed markets returned 8.5% a year vs 6.9% for emerging markets over 1900 to 2025, but emerging markets led from 1960 (10.9% vs 9.6% a year). The long-run lead changes with the start date.
- Gold returned 1.3% a year above US inflation since 1900, and 4.7% a year real (US) in the 54 years since Bretton Woods ended. Gold returns were negative in 13 of the 28 years when inflation exceeded 3%: a weak inflation hedge year to year.
- Equities and bonds have each lost more than 70% in real terms on several occasions in some markets since 1900, yet a 60:40 equity:bond blend never fell more than 50%.
- The US is around 62% of world equity market value at the start of 2026, the highest concentration in at least 100 years.

### US, 1928 to 2025, calendar years (Damodaran data, updated January 2026)

| Asset | Arithmetic average | Compound (geometric) | Standard deviation | Worst year | Losing years |
|---|---|---|---|---|---|
| S&P 500 with dividends | 11.9% | 10.0% | 19.4% | -43.8% (1931) | 26 of 98 |
| US small caps (bottom decile) | 17.8% | 12.0% | 37.9% | -53.9% (1937) | 34 of 98 |
| 3-month T-bills | 3.4% | 3.4% | 3.0% | 0.0% | 0 |
| 10-year Treasury bond | 4.8% | 4.5% | 7.9% | -17.8% (2022) | 20 of 98 |
| Baa corporate bonds | 6.9% | 6.6% | 7.7% | -15.7% (1931) | 16 of 98 |
| US home prices (no rent) | 4.4% | 4.2% | 6.2% | -12.0% (2008) | 15 of 98 |
| Gold | 7.4% | 5.6% | 21.5% | -32.6% (1981) | 34 of 98 |

Compound figures and losing-year counts are calculated from Damodaran's annual return series. After inflation (his series to 2023, 1928 to 2023): S&P 500 about 6.6% a year, 10-year Treasuries about 1.5%, T-bills about 0.2%, with inflation averaging about 3.1%.

### How long is "long term"? S&P 500 rolling periods (Damodaran data)

| Holding period | Share of periods with a loss (nominal, 1928 to 2025) | Worst compound result | Worst after inflation (1928 to 2023) |
|---|---|---|---|
| 1 year | 27% | -43.8% | n/a |
| 5 years | 12% | -12.7% a year (1928 to 1932) | n/a |
| 10 years | 6% | -1.7% a year (1929 to 1938) | -3.8% a year (1999 to 2008) |
| 15 years | 1 period | -0.2% a year (1929 to 1943) | 5 of 82 periods lost money |
| 20 years | none | +2.4% a year (1929 to 1948) | +0.6% a year (1929 to 1948) |
| 30 years | none | +8.0% a year | +4.3% a year (1965 to 1994) |

Real-world reminders: the S&P 500 lost about 1% a year after inflation over the 16 years 1966 to 1981, and about 3.4% a year after inflation in 2000 to 2009. Japan's Nikkei 225 took 34 years (end-1989 to February 2024) to regain its price peak. "Stocks always win in the long run" is a US-history statement, not a law. Diversify across countries.

## Diversification

Diversification lowers risk without lowering expected return, because holdings do not all fall at once.

| Level | What it removes | How |
|---|---|---|
| Many stocks | Single-company blow-ups (fraud, bankruptcy) | A broad index fund holds hundreds or thousands |
| Many sectors | One industry's bust (tech 2000, banks 2008, energy 2014 to 2015) | Total-market rather than sector funds |
| Many countries | One country's lost decades (Japan after 1989) | Global or all-world funds |
| Bonds and cash | Equity crashes, forced selling at the bottom | A bond share sized to your horizon |

Limits: in a panic most risky assets fall together, and stock-bond correlation turned positive in 2022, when both lost money together (S&P 500 -18.0%, 10-year Treasury -17.8% in Damodaran's data). Diversification reduces the damage; it does not remove it.

## Asset allocation by goal and time horizon

Asset allocation (the split between stocks, bonds and cash) explains most of a diversified portfolio's ups and downs. Set it per goal, not per person: one person can have a house fund in GICs and a retirement fund in 90% stocks.

House guidance (a starting point, not a study result):

| When the money is needed | Stocks | Bonds | Cash and equivalents | Why |
|---|---|---|---|---|
| Under 2 years (emergency fund, house deposit) | 0% | 0% to 20% (short-term only) | 80% to 100% | No time to recover from a fall |
| 2 to 5 years | 0% to 40% | 40% to 80% | the rest | A bad year must not wreck the goal |
| 5 to 10 years | 40% to 70% | 30% to 60% | small | Time for one recovery, maybe |
| 10+ years (retirement, a child's long-term fund) | 60% to 100% | 0% to 40% | small | Time to recover; growth matters most |
| In retirement | 30% to 70% | 30% to 60% | 1 to 3 years of spending | Must survive sequence risk (see `retirement-fire.md`) |

Historical behaviour of US stock/bond mixes (S&P 500 and 10-year Treasury, rebalanced yearly, calculated from Damodaran data 1928 to 2025):

| Mix (stocks/bonds) | Compound return | Worst calendar year | 2008 | 2022 |
|---|---|---|---|---|
| 0/100 | 4.5% | -17.8% (2022) | +20.1% | -17.8% |
| 20/80 | 6.0% | -17.9% (2022) | +8.8% | -17.9% |
| 40/60 | 7.2% | -19.1% (1931) | -2.6% | -17.9% |
| 60/40 | 8.3% | -27.3% (1931) | -13.9% | -18.0% |
| 80/20 | 9.3% | -35.6% (1931) | -25.2% | -18.0% |
| 100/0 | 10.0% | -43.8% (1931) | -36.5% | -18.0% |

Calendar years hide the worst peak-to-trough falls: the S&P 500 price index fell about 57% from October 2007 to March 2009. Plan on the drawdown, not the annual number. Sample fund portfolios are in `portfolios-funds.md`.

## Risk tolerance vs risk capacity

- **Risk tolerance** is how much loss you can stomach without selling. It is a feeling and it changes with markets (people feel brave after rises).
- **Risk capacity** is how much loss you can afford without your life changing. It is arithmetic.

| Capacity is high when | Capacity is low when |
|---|---|
| Long horizon (10+ years) | Money needed soon |
| Stable income (tenured job, pension) | Commission, gig or business income that falls in recessions |
| Full emergency fund, no high-interest debt | Thin cushion, credit card debt |
| Big guaranteed income in retirement (DB pension, CPP/QPP, Social Security, State Pension) | Portfolio is the only income |
| Small portfolio relative to future savings | Portfolio is most of lifetime wealth |

Use the lower of the two. A test question that works: "If this portfolio fell 35% next year (from $100,000 to $65,000), would you buy more, hold, or sell?" If the honest answer is "sell", reduce the stock share now, in calm markets. Someone who sells at the bottom does worse than someone who held a milder mix all along.

## Index vs active: the SPIVA evidence

An index fund buys every stock in a market in proportion to its size. An active fund tries to pick winners. Before costs, active managers as a group own the market, so they earn the market return on average; after their higher fees, most must trail. S&P Dow Jones Indices' SPIVA scorecards measure how many do, correcting for funds that close (survivorship bias).

| Scorecard and category | Period to | Share of active funds behind their benchmark |
|---|---|---|
| SPIVA US: large-cap funds vs S&P 500 | 2025, 1 year | 79% (fourth-worst year in 25 years) |
| SPIVA US: large-cap funds | 2024, 1 year | 65% |
| SPIVA US: large-cap funds, average of annual results | 24 years to 2024 | 64% a year on average |
| SPIVA US: 15-year horizon, any category | 2024 | No category where most managers won |
| SPIVA US after-tax: all domestic equity funds | 20 years to 2024 | 94% |
| SPIVA US: large-cap funds | first half of 2026 | 67% |
| SPIVA Canada: Canadian equity vs S&P/TSX Composite | 2025: 1, 3, 5, 10 years | 93.4%, 96.3%, 95.9%, 98.8% |
| SPIVA Canada: US equity funds sold in Canada | 2025: 10 years | 97.1% |
| SPIVA Europe: all European equity funds | 2025: 1 and 10 years | 81.8% and 97.0% |

Why the long-run numbers are worse than the 1-year numbers: a manager has to beat the index after fees every year, and winners rarely repeat (S&P's Persistence Scorecards find top-quartile funds seldom stay there). Some active funds will beat the index. The problem is that nobody can reliably identify them in advance.

Where Claude can say active may be reasonable: a low-cost active fund someone already holds in a taxable account (selling triggers tax), or niches where indexing is awkward. Even then, cost is the first filter.

## Fees and their drag

Fees come off every year, whether the fund does well or badly, and the money removed stops compounding.

$100,000 invested once, 6% a year before fees, 30 years:

| Annual cost | Typical example | Ending value | Lost to fees vs 0.05% |
|---|---|---|---|
| 0.05% | Large broad index ETF | $566,277 | n/a |
| 0.20% | All-in-one index ETF | $542,713 | $23,564 |
| 1.00% | Robo-advisor plus funds, or a cheaper adviser | $432,194 | $134,083 |
| 2.00% | Many bank-branch mutual funds plus advice | $324,340 | $241,937 |

$500 a month, 6% before fees, 30 years: $483,467 at 0.2%, $416,129 at 1%, $347,025 at 2%.

Fees to look for: the fund's MER (Canada), expense ratio (US) or OCF (UK/EU); trading costs; advice or account fees; sales charges; currency conversion; platform fees (UK). An adviser who earns their fee through tax planning, behaviour coaching and a real plan can be worth 1%. An adviser who only picks funds usually is not. See `advisors-fees-fraud.md`.

## Rebalancing

Rebalancing means bringing the mix back to target after markets move it. It controls risk (without it a 60/40 portfolio drifts towards 80/20 in a long bull market) and forces "sell high, buy low".

| Method | How | Good for |
|---|---|---|
| Calendar | Once a year, on a set date | Simplicity |
| Threshold | When any part drifts 5 percentage points from target (for example stocks above 65% in a 60/40) | Fewer, better-timed trades |
| Cash-flow | Send new contributions or withdrawals to the underweight part | Avoids selling and tax |
| Automatic | All-in-one ETFs, target-date funds, robo-advisors | People who will not do it |

Rebalance inside tax-sheltered accounts first (TFSA, RRSP, 401(k), IRA, ISA, SIPP) to avoid realising gains. Do not rebalance so often that trading costs and taxes eat the benefit.

## Lump sum vs dollar-cost averaging

Dollar-cost averaging (DCA, "pound-cost averaging" in the UK) here means splitting a lump sum you already have into pieces invested over months. Investing each paycheque as it arrives is not this choice: that is simply investing money when you have it.

Vanguard, "Cost averaging: Invest now or temporarily hold your cash?" (Finlay and Zorn, February 2023):

| Finding | Number |
|---|---|
| Lump sum beat a 3-month split, global stocks (MSCI World 1976 to 2022), wealth after 1 year | 68% of the time |
| Cost averaging beat leaving it all in cash | 69% of the time |
| Still with interest earned on the waiting cash | Lump sum won 65% of the time (100% equity) |
| $100,000 in 60/40, median after 1 year | $109,360 lump sum vs $107,453 averaged (1.8% more) |
| Lump sum vs a 6-month split | Won 73.7% (US, 1979 to 2022), 69.7% (Canada, 1985 to 2022), 69.5% (UK, 1986 to 2022), 65.4% (Europe, 1998 to 2022) |
| Where averaging won | In the worst outcomes (below the 25th percentile): it limits regret |

Why: markets rise more often than they fall, so money waiting in cash usually misses gains. Claude's answer: invest the lump sum now in the mix you would hold anyway. If the person would panic and sell after a fall, a 3 to 6 month schedule set in advance (and automated) is a sound compromise, far better than waiting for a dip that may not come.

## Sequence risk

Sequence-of-returns risk: when you are withdrawing (or making large contributions), the order of returns matters, not just the average. A crash in the first years of retirement does lasting damage because you sell shares at low prices to live.

Worked example: $1,000,000, $50,000 withdrawn at the start of each year, ten years of returns that compound at 4.6% a year either way:
- Bad years first (-20%, -10%, +5%, +10%, +15%, +20%, then +8% four times): ends at about $755,000.
- Same returns, good years first: ends at about $1,021,000.

Defences (detail in `retirement-fire.md`): 1 to 3 years of spending in cash or short bonds, flexible spending rules, delaying government pensions, and lower stock exposure in the five years either side of retirement.

## The behaviour gap

Investors earn less than the funds they own because they buy after rises and sell after falls. Morningstar's Mind the Gap 2026 (Jeffrey Ptak, August 2026), US mutual funds and ETFs, 10 years to 31 December 2025:

| Group | Investor (dollar-weighted) return | Fund total return | Gap per year |
|---|---|---|---|
| All funds | 8.7% | 9.9% | 1.2 points |
| US equity funds | 12.8% | 13.3% | 0.4 points |
| Allocation (all-in-one) funds | 7.8% | 8.4% | about 0.7 points |
| International equity | 7.8% | 8.9% | 1.1 points |
| Sector equity | 9.4% | 10.6% | 1.2 points |
| Taxable bond | 1.9% | 3.0% | 1.0 points |
| ETFs vs open-end funds | | | 1.6 vs 1.2 points |
| Least volatile fifth of funds vs most volatile fifth | | | about 0.4 vs more than 2.0 points |

In dollars: the funds started the decade with about $13.6 trillion; untouched at 9.9% they would have been worth nearly $35 trillion, but ended at $29.7 trillion, with about $3.8 trillion explained by timing. The lesson: boring, diversified, automated portfolios close the gap. Exciting, volatile, frequently traded ones widen it. Treat older "investors earn half the market" claims from the DALBAR study with caution; its method has been widely criticised.

Fixes that work: automatic contributions, an all-in-one fund, a written plan (see `money-psychology.md`), checking the portfolio quarterly rather than daily, and a rule that no change is made within 48 hours of a big market move.

## Common mistakes and the fix

| Mistake | Fix |
|---|---|
| Waiting for a crash to invest | Lump sum or a fixed 3 to 6 month schedule |
| Picking last year's best fund | Last year's winners rarely repeat; buy the index |
| Owning 6 funds that all hold the same big US stocks | One global fund or a 3-fund mix; check overlap (`portfolio-review.md`) |
| Stocks for a house deposit due in 18 months | Cash, GICs, CDs, T-bills |
| Ignoring a 2% fee because "returns are good" | Compare after-fee returns with an index fund |
| Selling everything in a crash | Set the stock share at a level you can hold; rebalance into the fall |
| Treating a 10-year US bull run as a law | Use world data; plan for 10-year flat periods |
| Chasing yield (high-dividend stocks, high-yield bonds) without seeing the risk | Look at total return and drawdown, not yield |

## How Claude should answer an investing question

1. Ask (or infer) the goal, the horizon, the region and account types, the emergency fund and high-interest debt status.
2. If there is high-interest debt or no emergency fund, say so first (see `money-foundations.md`).
3. Set the stock/bond/cash split from the horizon table, then check capacity and tolerance.
4. Suggest the simplest implementation (an all-in-one fund or 2 to 3 index funds) in the right account type.
5. Show the cost and the worst historical year for that mix, with source and period.
6. Make clear these are past figures, not promises, and that big or complex situations deserve a fee-only fiduciary.

## Sources

- UBS Global Investment Returns Yearbook 2026, public summary edition (Dimson, Marsh, Staunton): https://www.ubs.com/global/en/investment-bank/insights-and-data/articles/global-investment-returns-yearbook-2026.html
- Aswath Damodaran, Historical Returns on Stocks, Bonds and Bills (updated January 2026): https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
- S&P Dow Jones Indices, SPIVA scorecards (US, Canada, Europe, Persistence, After-Tax): https://www.spglobal.com/spdji/en/research-insights/spiva/
- Wealth Professional, SPIVA Canada Year-End 2025 coverage (March 2026): https://www.wealthprofessional.ca/investments/etfs/active-managers-struggle-again-as-spiva-canada-data-shows-benchmarks-still-winning/391795
- Vanguard, Cost averaging: Invest now or temporarily hold your cash? (February 2023): https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf
- Morningstar, Mind the Gap 2026 (August 2026): https://www.morningstar.com/business/insights/research/mind-the-gap
