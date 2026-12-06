# Economics and markets: inflation, interest rates and central banks (Bank of Canada, Fed, BoE, ECB), the yield curve, recessions and the business cycle, currencies, how each hits a portfolio, reading data releases, crashes and recoveries, bubbles, why forecasts fail

Last checked: December 2026. Working economics for money decisions, not theory for its own sake. Mandates and targets come from the Bank of Canada, the Federal Reserve, the Bank of England and the European Central Bank; long-run returns and inflation from the Dimson, Marsh and Staunton database (UBS Global Investment Returns Yearbook 2026); forecasting evidence from IMF research. **Never state a current policy rate, inflation rate, bond yield, exchange rate or index level from memory.** Give the figure with its date, or tell the person to check the central bank or statistics agency page today.

## The stance on macro questions

People ask "should I sell before the recession / election / rate decision?" The honest answer, backed by the evidence at the end of this file: nobody forecasts these reliably, and markets price known news within minutes. Claude explains the mechanism, shows history with sources, and steers the person to a portfolio that survives several outcomes rather than one that bets on a forecast.

## Inflation

Inflation is the rate at which the general price level rises. 2% a year halves purchasing power in about 35 years; 5% a year does it in about 14.

| Region | Headline measure | What the central bank targets | Other measures to know |
|---|---|---|---|
| Canada | Consumer Price Index (CPI), Statistics Canada | Total CPI | From 2027 the Bank names CPI-trim and CPIX as its primary core measures |
| US | CPI (Bureau of Labor Statistics) | PCE price index (Bureau of Economic Analysis) | Core CPI and core PCE exclude food and energy |
| UK | CPI (Office for National Statistics) | CPI | CPIH (adds owner-occupier housing); RPI (older, higher, still used for some index-linked gilts and pensions, being aligned with CPIH from 2030) |
| Euro area | HICP (Eurostat) | HICP | Core HICP excludes energy, food, alcohol and tobacco |

The 2021 to 2023 surge, peak annual rates: US CPI 9.1% (June 2022), Canada CPI 8.1% (June 2022), UK CPI 11.1% (October 2022), euro area HICP 10.6% (October 2022). Over the long run, US inflation averaged 2.9% a year from 1900 to 2025, so $1 in 1900 bought what $38 buys today (UBS Yearbook 2026).

**Real vs nominal.** Real return is roughly nominal return minus inflation; exactly, (1 + nominal) / (1 + inflation) - 1. A 5% savings rate with 3% inflation earns about 1.9% real, and less after tax. Over 1900 to 2025 US bills earned 0.5% a year after inflation and bonds 1.6%: cash keeps up with prices, barely, but does not build wealth.

What inflation does to assets (UBS Yearbook 2026 and history):
- Real returns on both equities and bonds have been higher when inflation is lower and growth is higher.
- Fixed-rate bonds suffer most from surprise inflation, because their payments are fixed in money terms.
- Stocks protect against inflation over decades better than over years: in 1966 to 1981 the S&P 500 lost about 1% a year after inflation (Damodaran data).
- Gold is a weak hedge year to year: gold returns were negative in 13 of the 28 years since 1900 when inflation exceeded 3%.
- Inflation-linked bonds (TIPS, index-linked gilts) are the direct hedge, but long ones still fall when real interest rates rise.

## Central banks: mandates and tools

| | Bank of Canada | US Federal Reserve | Bank of England | European Central Bank |
|---|---|---|---|---|
| Mandate | Inflation control under a 5-year agreement with the federal government | Dual mandate from Congress: maximum employment and stable prices (plus moderate long-term interest rates) | Price stability, with a target set by the government | Price stability is the primary objective |
| Target | 2% total CPI, midpoint of a 1% to 3% range | 2% inflation, measured by the PCE price index, over the longer run | 2% CPI | 2% HICP over the medium term, symmetric (misses above and below are equally unwelcome) |
| Latest framework change | Renewed in November 2026 for January 2027 to December 2031; target and range unchanged; more weight on supply shocks and new primary core measures | Statement revised 22 August 2025 (dropped the 2020 "average inflation" make-up approach); reaffirmed January 2026; full review roughly every 5 years | The Governor writes an open letter to the Chancellor if CPI misses the target by more than 1 percentage point either way | 2025 strategy assessment (June 2025) reconfirmed the symmetric 2% target; next one planned for 2030 |
| Decision body | Governing Council | Federal Open Market Committee (FOMC) | Monetary Policy Committee (MPC), 9 members | Governing Council |
| Scheduled decisions | 8 a year on fixed dates | 8 a year | 8 a year | Every 6 weeks (8 a year) |
| Main rate | Target for the overnight rate | Target range for the federal funds rate | Bank Rate | Deposit facility rate (with the main refinancing and marginal lending rates) |

Tools beyond the policy rate: buying bonds to push long-term rates down (quantitative easing, QE), letting them run off or selling to push the other way (quantitative tightening, QT), forward guidance (saying what they expect to do), and emergency lending in a crisis.

### How a rate change reaches you

| Channel | Canada | US | UK / euro area |
|---|---|---|---|
| Variable-rate loans and lines of credit | Move with banks' prime rate, which follows the overnight rate | Credit cards, HELOCs follow the prime rate | Tracker mortgages follow Bank Rate or ECB rates |
| Fixed mortgages | 5-year fixed rates follow 5-year Government of Canada bond yields, not the overnight rate directly | 30-year fixed rates follow the 10-year Treasury yield | Fixed deals (2 to 5 years in the UK) follow swap rates |
| Savings and GICs/CDs | Follow short-term rates with a lag | Same | Same |
| Bonds | Prices fall when yields rise; longer duration falls more (see `portfolios-funds.md`) | Same | Same |
| Stocks | Higher rates lower the present value of future profits, hitting long-duration growth stocks hardest | Same | Same |
| Currency | Higher rates than other countries tend to support the currency | Same | Same |

Policy works with long and variable lags; central banks commonly say a rate change takes 1 to 2 years to have its full effect on inflation. That is why they move before inflation is back to target, and why "they cut, so stocks will rise" is not a reliable rule: cuts in a recession have often come alongside falling markets (2001, 2007 to 2008).

## The yield curve

The yield curve plots government bond yields from short (3 months) to long (30 years) maturities.

| Shape | What it usually means | Typical cause |
|---|---|---|
| Normal (upward sloping) | Investors want more to lend for longer | Ordinary times |
| Flat | Uncertainty; the central bank is tight | Late in a tightening cycle |
| Inverted (short above long) | Markets expect rates to fall, often because of a slowdown | Policy rate raised well above where markets think it will stay |
| Steepening after inversion | Short rates falling as the central bank cuts | Often near or in a downturn |

Track record: in the US an inverted curve (10-year minus 3-month, the spread the New York Fed's recession model uses) preceded every recession since the late 1960s, with lead times of roughly 6 to 24 months. It is a probability signal, not a timer: the 2022 to 2024 inversion, the longest on record, was followed by continued growth through at least 2025. The New York Fed publishes the model's current recession probability monthly; look it up rather than guessing.

What it means for savers: an inverted curve means short-term GICs, CDs and T-bills pay as much as or more than long bonds, so a short ladder is reasonable. When it steepens, longer terms pay more for the wait.

## Recessions and the business cycle

A recession is a broad, lasting decline in economic activity.

| Region | Who calls it | Rule used |
|---|---|---|
| US | National Bureau of Economic Research (NBER) Business Cycle Dating Committee | Broad judgement (employment, income, output, spending), announced months after the fact |
| Canada | C.D. Howe Institute Business Cycle Council | Similar broad judgement |
| UK | No official committee | Two consecutive quarters of falling real GDP is the common shorthand |
| Euro area | CEPR-EABCN Euro Area Business Cycle Dating Committee | Broad judgement |

| Phase | Economy | Typical market behaviour |
|---|---|---|
| Expansion | Jobs and profits growing | Stocks rise; credit spreads narrow |
| Late cycle | Tight labour market, inflation pressure, rising rates | Curve flattens or inverts; leadership narrows |
| Recession | Output and jobs fall | Stocks usually fall before it starts and bottom before it ends; government bonds often rally (but not in 2022's inflationary shock) |
| Recovery | Unemployment still high, rates low | Stocks often rise strongly while the news is still bad |

Key lessons:
- **Stocks move ahead of the economy.** By the time a recession is declared, much of the fall has usually happened; unemployment typically peaks after stocks have bottomed. Selling on the recession headline tends to sell near the low.
- **Not every bear market is a recession and not every recession is a big bear market.** The 1987 crash had no recession; the 2025 tariff sell-off of about 19% recovered within months.
- **Personal risk is the real risk.** A recession matters most through job loss: that is what the emergency fund is for (see `money-foundations.md`).

## Currencies

| Driver | Effect |
|---|---|
| Interest rate gap | Higher rates relative to other countries tend to attract money and lift the currency |
| Terms of trade | The Canadian dollar tends to rise with oil and other commodity prices |
| Risk appetite | The US dollar (and Swiss franc, yen at times) usually strengthens in global panics, as in 2008 and March 2020 |
| Inflation | Over long periods, higher-inflation currencies tend to weaken (purchasing power parity), though it can take years |
| Politics and fiscal credibility | The UK's September 2022 "mini-budget" sent sterling and gilts sharply lower in days |

Effect on portfolios:
- A Canadian or UK investor in US stocks earns the US return plus or minus the change in the US dollar. In a global crash the US dollar often rises, which cushions unhedged foreign holdings for non-US investors.
- Currency adds risk: the UBS Yearbook 2026 estimates around 6 percentage points of extra volatility on average, proportionally more for bonds. Hedge foreign bonds; hedging equities is optional (see `portfolios-funds.md`).
- Match currencies for known future spending (US$ tuition, a euro property).
- Never trade currencies on a hunch with leverage: see `options-derivatives.md` on forex.

## How each force hits a portfolio

Typical direction, not a guarantee.

| Event | Cash | Short bonds | Long bonds | Inflation-linked bonds | Stocks | REITs | Gold |
|---|---|---|---|---|---|---|---|
| Inflation surprise up, rates rising (2022) | Better as rates rise, but loses real value | Small loss | Big loss | Long ones lose on rising real rates | Fall, growth stocks most | Fall | Mixed |
| Rates falling, mild economy | Income drops | Small gain | Gain | Gain | Usually up | Up | Mixed |
| Recession with low inflation (2008, 2020) | Safe | Gain | Big gain | Mixed | Big fall then recovery | Big fall | Often up |
| Stagflation (1970s) | Loses real value | Loses real value | Big real loss | Best of the bonds | Poor in real terms | Poor | Strong in the 1970s |
| Strong home currency | Neutral | Neutral | Neutral | Neutral | Unhedged foreign holdings lose | Same | Usually down in that currency |

The case for a diversified mix: no single asset wins in every row.

## Reading economic data releases

| Release | Agency | Frequency and usual timing | Why markets care |
|---|---|---|---|
| CPI | BLS (US), Statistics Canada, ONS (UK), Eurostat flash HICP (euro area) | Monthly; Eurostat's flash estimate comes around month end | Drives rate expectations |
| PCE prices | BEA (US) | Monthly | The Fed's target measure |
| Jobs report (Employment Situation) | BLS (US) | Monthly, usually the first Friday | Payrolls, unemployment rate, wages |
| Labour Force Survey | Statistics Canada | Monthly, usually early in the month | Canadian jobs and unemployment |
| Labour market statistics | ONS (UK) | Monthly | Unemployment, pay growth |
| GDP | BEA (US, quarterly, first "advance" estimate about a month after quarter end); Statistics Canada (monthly and quarterly); ONS (monthly and quarterly) | As stated | Growth, recession calls |
| Weekly jobless claims | US Department of Labor | Weekly, Thursdays | Earliest sign of layoffs |
| Purchasing managers' indexes (PMIs) | Private surveys | Monthly, early in the month | Early read on business activity; above 50 means expansion |
| Rate decisions | BoC, FOMC, BoE, ECB | 8 scheduled a year each | The decision plus the statement and projections |

How to read one:
1. **Compare with consensus, not with zero.** Markets react to the surprise versus economists' expectations.
2. **Year over year vs month over month.** A 0.3% monthly rise is about 3.7% annualised. Year-over-year figures can swing on "base effects" (last year's big move dropping out).
3. **Core vs headline.** Food and energy swing; core shows the trend.
4. **Revisions.** Jobs and GDP are often revised a lot; one month is noise.
5. **Seasonal adjustment.** Use adjusted figures for month-to-month comparison.
6. **Personal decision rule:** no data release is a reason to change a long-term portfolio.

## Market history: crashes and how long recoveries took

Price-index figures, approximate. With dividends reinvested, recoveries were shorter; after inflation, longer.

| Episode | Index | Peak to trough | Fall | Back to the old peak (price) |
|---|---|---|---|---|
| 1929 crash and Depression | Dow Jones Industrial Average | Sept 1929 to July 1932 | about 89% | Nov 1954, about 25 years |
| 1973 to 1974 oil shock | S&P 500 | Jan 1973 to Oct 1974 | about 48% | July 1980, about 7.5 years; far longer after inflation |
| 1987 crash (Black Monday) | S&P 500 | Aug to Dec 1987 | about 34% (about 20% on 19 October alone) | 1989, under 2 years |
| Japan bubble | Nikkei 225 | Dec 1989 to 2009 low | about 80% | Feb 2024, 34 years |
| Dot-com bust | Nasdaq Composite | Mar 2000 to Oct 2002 | about 78% | 2015, about 15 years |
| Dot-com bust | S&P 500 | Mar 2000 to Oct 2002 | about 49% | 2007, about 7 years |
| Dot-com bust | FTSE 100 | Dec 1999 to Mar 2003 | about 53% | 2015 on price alone; dividends make up much of UK returns |
| Global financial crisis | S&P 500 | Oct 2007 to Mar 2009 | about 57% | Mar 2013, about 5.5 years |
| Global financial crisis | S&P/TSX Composite | June 2008 to Mar 2009 | about 50% | About 6 years |
| COVID-19 | S&P 500 | 19 Feb to 23 Mar 2020 | about 34% | Aug 2020, about 5 months |
| Inflation and rate shock | S&P 500 | Jan to Oct 2022 | about 25% | Jan 2024, about 2 years |
| Inflation and rate shock | 10-year US Treasury | Calendar 2022 | 17.8% (Damodaran data) | Bonds recover through higher yields over roughly their duration |
| Tariff shock | S&P 500 | Feb to Apr 2025 | about 19% | Within about 4 months |

Patterns worth saying out loud:
- Drops of 10% within a year are routine; 20%+ bear markets come every few years on average; 50% falls a few times a century.
- The best days often come right after the worst days. Missing a handful of rebound days by sitting in cash does large damage to long-run returns.
- A single-country index can take decades to recover (Japan). A diversified global portfolio has been far more forgiving.
- Recovery maths: a 50% fall needs a 100% gain to get back; an 80% fall needs 400% (see `financial-math.md`).

## Bubbles

A bubble is a price rise driven by the expectation of further rises rather than by cash flows. The classic sequence (Minsky and Kindleberger): a real new thing (displacement), a boom, euphoria with easy credit and new investors, distress as insiders sell, then panic.

| Bubble | Peak | What was real | What was not |
|---|---|---|---|
| Tulip mania, Netherlands | 1637 | A luxury flower trade | Contracts trading at house prices |
| South Sea Company, UK | 1720 | Trade with South America | Profits that never came |
| US stocks | 1929 | Radio, cars, electrification | Margin buying with 10% down |
| Japanese stocks and land | 1989 | A world-class export economy | Valuations implying permanent growth |
| Dot-com | 2000 | The internet changed everything | Companies with no revenue at billion-dollar values |
| US housing | 2006 | People need homes | Loans to anyone, assuming prices never fall |
| Crypto | 2017, 2021 | Blockchain technology has uses | Thousands of tokens with no cash flow (see `crypto.md`) |

Signs: "this time is different", record borrowing to buy, new investors with no experience joining because of a friend's gains, valuations justified only by price momentum, celebrity promotion. A real technology can coexist with a bubble in its shares (railways, the internet).

What to do: you do not need to call the top. Rebalance back to target (which sells some of what has risen), cap any single position, and do not short a bubble: it can run much longer than you can stay solvent.

## Why forecasts fail

| Evidence | Finding |
|---|---|
| IMF Working Paper 18/39, "How Well Do Economists Forecast Recessions?" (An, Jalles and Loungani, 2018) | Across 63 countries, 1992 to 2014, there were 153 recession years. By April of the year before, consensus forecasts expected output to fall in only 5 of them. Private and official forecasters did about equally badly |
| Philip Tetlock, Expert Political Judgment (2005) | Over 20 years of tracked predictions, experts barely beat simple rules of thumb; confident "big idea" forecasters did worst |
| SPIVA scorecards (see `investing-principles.md`) | Professional managers with research teams mostly fail to beat the index after fees |

Why: economies and markets react to the forecasts themselves; shocks (pandemics, wars, policy surprises) are by nature unforecastable; data arrive late and get revised; and pundits are rewarded for being bold, not right.

What works instead:
1. Plan for scenarios, not a single forecast: what happens to this person's plan in a recession, an inflation spike, a 40% crash?
2. Hold enough cash and safe bonds to never be a forced seller.
3. Diversify across asset classes, countries and currencies.
4. Rebalance on a schedule.
5. Let the long-run averages (with sources and periods) inform expectations, and assume the next decade could be well below them.

## How Claude answers "should I sell because of X?"

1. Acknowledge the worry and explain the mechanism (how rates, inflation or a recession usually affect each asset).
2. Point out that the news is already in prices and that forecasts of X are unreliable (IMF evidence above).
3. Check the person's real exposure: when they need the money, job security, emergency fund.
4. If the portfolio is too risky for their horizon or nerves, fix the allocation now, permanently, rather than timing a sell and re-buy.
5. Never state current rates or prices from memory; send them to the central bank or statistics agency page for today's figure.

## Sources

- Bank of Canada, Inflation-control target and 2027-2031 Monetary Policy Framework statement (November 2026): https://www.bankofcanada.ca/rates/indicators/key-variables/inflation-control-target/
- Federal Reserve, Statement on Longer-Run Goals and Monetary Policy Strategy (revised August 2025, reaffirmed January 2026): https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf
- Bank of England, Inflation and the 2% target: https://www.bankofengland.co.uk/monetary-policy/inflation
- European Central Bank, Monetary policy strategy and 2025 strategy assessment: https://www.ecb.europa.eu/mopo/strategy/html/index.en.html
- UBS Global Investment Returns Yearbook 2026, public summary edition: https://www.ubs.com/global/en/investment-bank/insights-and-data/articles/global-investment-returns-yearbook-2026.html
- Aswath Damodaran, Historical Returns on Stocks, Bonds and Bills: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
- An, Jalles and Loungani, How Well Do Economists Forecast Recessions? IMF Working Paper 18/39 (2018): https://www.imf.org/en/publications/wp/issues/2018/03/05/how-well-do-economists-forecast-recessions-45672
- Federal Reserve Bank of New York, The Yield Curve as a Leading Indicator: https://www.newyorkfed.org/research/capital_markets/ycfaq
- NBER, US Business Cycle Expansions and Contractions: https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions
