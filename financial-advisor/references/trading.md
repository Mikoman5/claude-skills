# Trading: day, swing and position trading, who actually makes money, position sizing, stops, R multiples, expectancy, order types, margin, short selling, the pattern day trader change, costs, journals, honest backtesting, tax in brief

Last checked: December 2026. Covers active trading of stocks, ETFs and futures by individuals in Canada, the US and the UK/EU. Rules come from FINRA and the SEC (US), CIRO and the CSA (Canada), and the FCA and ESMA (UK/EU); the base rates come from peer-reviewed studies and regulators' own loss data. Options, CFDs, spread bets, leveraged ETFs and forex are in `options-derivatives.md`; crypto is in `crypto.md`.

## The answer to give first

When someone wants to trade for a living or turn a small account into a big one fast, lead with the base rates, then help them do it as safely as possible if they still want to.

- **Most day traders lose money, and almost none earn a living.** In Taiwan, less than 1% of day traders could predictably earn positive returns after fees (Barber, Lee, Liu and Odean). In Brazil, 97% of people who day traded futures for at least 300 days lost money (Chague, De-Losso and Giovannetti). In the EU, regulators found 74 to 89% of retail CFD accounts lose money.
- **Swing and position trading lose less, mainly because they trade less,** but the average active trader still trails a simple index fund.
- **If they trade anyway:** a capped "trading pot" they can afford to lose entirely, risk of about 1% of the pot per trade, a written plan, a journal, and a hard stop for the whole experiment. The core of their money stays in a diversified, low-cost portfolio.
- **Never** with the emergency fund, rent, borrowed money, or money needed within five years.

This is education, not a promise. The decision is theirs.

## Styles of trading

| Style | Holding period | Trades a year (typical) | Main risks |
|---|---|---|---|
| Scalping | Seconds to minutes | Thousands | Costs, speed disadvantage against professional firms |
| Day trading | Minutes to hours, flat by the close | Hundreds to thousands | Costs, overtrading, leverage, emotional decisions |
| Swing trading | Days to a few weeks | Dozens to a couple of hundred | Overnight gaps, earnings surprises |
| Position trading | Weeks to months | A handful to a few dozen | Concentration, being wrong for a long time |
| Investing (for contrast) | Years | Very few | Market drawdowns, behaviour |

The shorter the holding period, the more of any edge costs eat, and the more you compete with high-frequency firms and market makers who have better data, speed and costs.

## What the evidence says about who makes money

| Study or source | Market and period | Main finding |
|---|---|---|
| Barber, Lee, Liu and Odean, "The Cross-Section of Speculator Skill: Evidence from Day Trading", Journal of Financial Markets (2014) | Taiwan, all day traders, 1992 to 2006 | Less than 1% of day traders could predictably and reliably earn positive abnormal returns net of fees. The top 500 by past results earned about 37.9 basis points a day after fees the next year; the bottom group lost about 28.9. |
| Barber, Lee, Liu and Odean, "Just How Much Do Individual Investors Lose by Trading?", Review of Financial Studies (2009) | Taiwan, all investors | Individual investors' aggregate trading losses equalled about 2.2% of Taiwan's GDP. |
| Chague, De-Losso and Giovannetti, "Day Trading for a Living?" (working paper 2019, revised 2020) | Brazil, everyone who started day trading mini-index futures from 2013 to 2015 and kept going at least 300 days | 97% lost money. Only 0.4% earned more than a bank teller's starting pay (about US$54 a day); the best trader averaged about US$310 a day with huge daily swings. No evidence of learning. (The 2019 version: only 1.1% earned more than the minimum wage.) |
| ESMA product intervention decision (2018) | EU national regulators' data on CFD clients | 74 to 89% of retail CFD accounts typically lose money; average losses per client €1,600 to €29,000. Firms must now show their own percentage. |
| FCA consultation CP16/40 (2016) | UK CFD firms' client samples | About 82% of clients lost money. |
| Barber and Odean, "Trading Is Hazardous to Your Wealth", Journal of Finance (2000) | 66,465 US brokerage households, 1991 to 1996 | The 20% of households that traded most earned 11.4% a year net, against 17.9% for the market. The average household earned 16.4%. |

**Why the odds are so bad:** short-term trading is close to zero-sum before costs and negative-sum after, and the other side is often a professional. Costs are certain; edge is not. Overconfidence and survivorship bias (you only hear from winners) keep people going. Leverage turns normal swings into account-ending losses.

**Myth:** "The studies are old; tools are better now." The professionals on the other side have better tools too. The Brazil traders had cheap access and modern platforms.

**Myth:** "I just need the right course." The Brazil paper was prompted by course sellers advertising day trading as a career. Sellers earn whether students win or lose.

## Guard rails for anyone who trades anyway

1. **Core first.** Emergency fund, no high-interest debt, retirement saving automatic. See `money-foundations.md`.
2. **A separate trading pot.** A common rule of thumb: no more than 5 to 10% of investable assets, and only money whose total loss would not change their life.
3. **Risk about 1% of the pot per trade** (0.5% while learning), sized from the stop.
4. **A kill switch.** Example: "If the pot falls 25%, or after 12 months without positive expectancy after costs, I stop and put the rest in the index fund."
5. **Paper trade or trade tiny for 50 to 100 trades** before adding size.
6. **No leverage or shorting** until there is a long, honest, positive record.
7. **Every quarter, compare** the pot's after-cost, after-tax return with a broad index fund.

## Position sizing and risk per trade

The amount you can lose on a trade should be decided before the trade, by where the idea is proved wrong (the stop), not by how sure you feel.

**Formula:**

`Shares = (Account size x Risk %) / (Entry price - Stop price)`

**Worked example.** Account $20,000. Risk 1% = $200. Buy at $50, stop at $47, so the risk per share is $3. Shares = $200 / $3 = 66 shares, a position of 66 x $50 = $3,300. If the stop is hit, the loss is about $198 plus costs. If the stock gaps down overnight to $44, the loss is 66 x $6 = $396, twice the plan. Stops do not protect against gaps.

**Why 1% and not 5%: losing streaks.** Losing streaks are normal, not bad luck.

| Risk per trade | Drawdown after 10 losses in a row | After 20 losses in a row |
|---|---|---|
| 0.5% | 4.9% | 9.5% |
| 1% | 9.6% | 18.2% |
| 2% | 18.3% | 33.2% |
| 5% | 40.1% | 64.2% |

How likely are long streaks? Over 100 trades with a 50% win rate, the chance of at least one run of 6 or more losses in a row is about 55%; of 8 or more, about 17%. With a 40% win rate (normal for trend-following systems), the chance of a run of 8 or more losses is about 49%.

**Recovery maths (why big losses are so hard to undo):**

| Loss | Gain needed to get back to even |
|---|---|
| 10% | 11.1% |
| 20% | 25% |
| 33% | 50% |
| 50% | 100% |
| 75% | 300% |
| 90% | 900% |

**Portfolio heat.** Add up the risk of all open trades. Five open trades at 1% each is 5% at risk, and in a sell-off they often fall together. Many traders cap total open risk at 5 to 6% of the pot.

The Kelly criterion's "optimal" bet size assumes you know your true edge, which traders never do, so they use a fraction of it. See `financial-math.md`.

## Stop losses

- **Put the stop where the trade idea is wrong**, for example below the recent swing low for a long trade, then size the position from it. Do not pick a dollar amount and back into a stop.
- **Never widen a stop** once in the trade. Moving the stop is how a 1% loss becomes a 10% loss.
- **Mental stops fail under stress.** Use a real order when practical.
- **Stops are not guarantees.** A stop-market order can fill far below the stop in a gap; a stop-limit may not fill at all in a fast fall.
- **Trailing stops** lock in gains but trigger on noise if too tight. **Time stops** close a trade that hasn't worked within a set time.

## R multiples and expectancy

**R** is the amount you planned to risk on a trade. Making three times that is +3R; a planned stop-out is -1R. R lets you compare trades of different sizes.

**Expectancy (per trade, in R):**

`Expectancy = (Win rate x Average win in R) - (Loss rate x Average loss in R)`

**Example 1, a low win rate system that works:** 40% winners averaging +2.5R, 60% losers averaging -1R.
Expectancy = 0.40 x 2.5 - 0.60 x 1 = 1.00 - 0.60 = +0.40R per trade before costs. If costs average 0.1R per trade, net expectancy is +0.30R. At 1% risk on a $20,000 pot ($200 = 1R), 100 trades would make about 100 x 0.30 x $200 = $6,000, with large swings along the way.

**Example 2, a high win rate system that loses:** 60% winners averaging +0.8R, 40% losers averaging -1.3R.
Expectancy = 0.60 x 0.8 - 0.40 x 1.3 = 0.48 - 0.52 = -0.04R. It "wins most of the time" and still loses money. This is the profile of taking small profits quickly and letting losers run.

**Break-even win rate** for a given payoff ratio (average win divided by average loss): `1 / (1 + payoff ratio)`.

| Average win : average loss | Win rate needed just to break even (before costs) |
|---|---|
| 0.5 : 1 | 66.7% |
| 1 : 1 | 50% |
| 2 : 1 | 33.3% |
| 3 : 1 | 25% |

## Order types

| Order | What it does | Use it for | Watch out for |
|---|---|---|---|
| Market | Buys or sells now at the best available price | Very liquid stocks and ETFs in normal hours | Bad fills at the open, in thin stocks, in fast markets |
| Limit | Buys at or below, or sells at or above, your price | Default for most trades | May not fill; the price may run away |
| Stop (stop-market) | Becomes a market order when the stop price trades | Exits | Gaps and slippage |
| Stop-limit | Becomes a limit order when triggered | Controlling the worst price | May not fill in a crash, leaving you in the position |
| Trailing stop | Stop that moves with the price by a set amount or % | Protecting gains | Too tight means early exits on noise |
| Bracket / OCO (one cancels the other) | Entry with a target and a stop attached; when one fills the other cancels | Enforcing the plan | Check both legs are live |
| Time in force: Day or GTC (good till cancelled) | How long the order stays live | GTC for stops and targets | Forgotten GTC orders filling months later |
| Extended-hours orders | Trades outside the main session | Rarely needed | Thin liquidity, wide spreads; usually limit orders only |

## Technical analysis: what it is and its limits

Technical analysis (TA) reads price and volume charts to judge trend and momentum. Common tools: support and resistance (prices where buying or selling clustered before), moving averages (for example the 50 or 200-day average close), RSI (a 0 to 100 momentum gauge), MACD (the gap between two moving averages), volume and chart patterns.

**What the evidence supports:**

- **Momentum exists at the portfolio level.** Stocks that did best over the past 3 to 12 months have tended to keep outperforming for a few months (Jegadeesh and Titman, 1993), and trends across asset classes have persisted (Moskowitz, Ooi and Pedersen, 2012). These are diversified, rules-based strategies across hundreds of assets, and they crash suddenly (Daniel and Moskowitz, "Momentum Crashes", on 2009).
- **Some chart patterns carry a little information**, which is not the same as profit after costs (Lo, Mamaysky and Wang, 2000).
- **Many famous rules fail honest tests.** Sullivan, Timmermann and White (1999) showed the best of thousands of technical rules looked strong in older data but didn't hold up later once the search across many rules was accounted for.

**Use TA as a risk tool** (where is my idea wrong, where is the stop), not a forecasting machine. A pattern that "works" on hand-picked charts is not evidence.

## Trading costs

| Cost | Where it shows up | Typical notes |
|---|---|---|
| Commission | Per trade or per share | Zero at many US and some Canadian brokers for stocks; still common in the UK/EU and for options and futures |
| Bid-ask spread | Every round trip | Tiny for large ETFs, large for small caps, options and thin markets |
| Slippage | Difference between expected and actual fill | Worse with market orders, stops and news |
| Currency conversion | Buying in a foreign currency | Brokers often charge a percentage spread on each conversion; it can dwarf the commission |
| Margin interest and borrow fees | Borrowed money; short selling | Charged daily; borrow fees can be very high for hard-to-borrow stocks |
| UK stamp duty | 0.5% on purchases of most UK-listed shares | Not on ETFs domiciled abroad, not on AIM shares |
| Tax | On gains | Short-term gains are often taxed more heavily |

**Payment for order flow (PFOF)** lets US "commission-free" brokers earn by sending orders to wholesalers. It is effectively banned in the UK, and the EU's MiFIR review bans it with any national exemptions ending by 30 June 2026.

**Worked example: what a day trader must earn just to stand still.** A $25,000 account makes 4 round trips a day of $10,000 each. Spread plus slippage of 0.05% on each side costs 0.10% per round trip, so $10 per round trip, $40 a day, and about $10,000 over 250 trading days. That is 40% of the account per year to cover costs alone, before a single dollar of profit.

## Margin

Margin means borrowing from the broker against your securities.

| | US | Canada | UK/EU |
|---|---|---|---|
| Rules | Regulation T (initial) and FINRA Rule 4210 (maintenance) | CIRO minimum rates by security, price and volatility | Most retail leverage is through CFDs and spread bets under FCA/ESMA caps (individual shares 5:1, so 20% margin) |
| Initial requirement for stocks | 50% | Varies by security | See `options-derivatives.md` |
| Maintenance | At least 25% equity; brokers often 30% or more | Varies by security | CFD close-out at 50% of required margin |
| Minimum equity | $2,000 | Broker sets | Broker sets |
| Tax-advantaged accounts | No margin borrowing in IRAs | No margin in TFSAs or RRSPs | No borrowing inside an ISA or SIPP |

Brokers can always demand more than the minimums.

**Worked example: when the margin call comes.** Buy $20,000 of stock with $10,000 of your own money and a $10,000 loan. Your equity is the value minus the loan. With a 25% maintenance requirement, the call comes when (Value - $10,000) / Value = 25%, which is a value of $13,333: a fall of only 33%. With a 30% house requirement, the call comes at $14,286, a fall of 29%. A 30% fall in the stock wipes out 60% of your own money. The broker can sell your positions without asking, at the worst time.

**Rule:** margin magnifies losses exactly as much as gains, and the interest is charged whether you win or lose.

## Short selling

Short selling means borrowing shares, selling them, and hoping to buy them back cheaper later.

- **Loss is unlimited.** Short 100 shares at $20 ($2,000). If the stock goes to $60, buying back costs $6,000: a $4,000 loss, 200% of the original position.
- **Short squeezes.** When many shorts rush to buy back at once, prices can explode. GameStop went from about $19 at the end of 2020 to an intraday high of $483 on 28 January 2021 (pre-split prices).
- **You pay** the borrow fee and any dividends while short, and the lender can recall the shares.
- **Rules:** US Regulation SHO requires the broker to locate shares first. In Canada, shorting needs a margin account and isn't allowed in a TFSA or RRSP. The UK and EU require large net short positions to be reported.
- **Capped-loss alternatives:** a put or put spread (see `options-derivatives.md`). Inverse ETFs have their own decay problem.

## The pattern day trader rule and the 2026 change (US)

**The old rule (FINRA Rule 4210):** 4 or more day trades (buying and selling the same security the same day) within 5 business days in a margin account, if more than 6% of the account's trades, made you a "pattern day trader", who had to keep at least $25,000 of equity. Below that, day trading was blocked, and breaches could freeze the account for 90 days.

**What changed:**

| Item | Detail |
|---|---|
| Approval | The SEC approved FINRA's amendments to Rule 4210 on 14 April 2026 (FINRA Regulatory Notice 26-10) |
| Effective date | 4 June 2026 |
| Phase-in | Brokers that need more time can phase in implementation until 20 October 2027, so some brokers may still run the old rules until then |
| What is gone | The pattern day trader designation, the day-trade count, and the $25,000 minimum equity |
| What replaces it | An intraday margin standard. On days with trades that use intraday margin, the broker works out any "intraday margin deficit", which must be met as promptly as possible |
| Enforcement | If a customer makes a practice of not meeting deficits and fails to meet one by the close of the fifth business day, the broker must restrict new positions that add to debit or short balances for 90 days or until the deficit is met. Small deficits (the lesser of 5% of account equity or $1,000) are excepted |
| Still in place | The $2,000 minimum equity for any margin account, Regulation T, maintenance margin, and the $5 million threshold for portfolio margin |

**Cash accounts** were never subject to the rule, but you can only trade with settled money. US stocks settle T+1 (one business day) since 28 May 2024. Selling a stock bought with unsettled funds is a "good faith violation"; repeats, or free-riding under Regulation T, can restrict the account for 90 days.

**Canada:** no pattern day trader rule. CIRO margin rules apply and brokers set their own policies. Canadian trades also settle T+1 (since 27 May 2024). **UK and EU:** no pattern day trader rule. Settlement is T+2, moving to T+1 on 11 October 2027.

**The honest framing:** removing the $25,000 barrier makes it easier for small accounts to day trade. The studies above say small, frequent, leveraged trading is exactly where losses concentrate. The rule change is not a reason to start.

## How to test a strategy honestly

A backtest runs a set of rules over past data. Most backtests look better than reality.

| Pitfall | What it means | Fix |
|---|---|---|
| Look-ahead bias | Using data not available at the time (a day's close to trade that day's open) | Only data available at the decision point |
| Survivorship bias | Testing only stocks that exist today | Include delisted companies |
| Overfitting | Tuning settings until the past looks perfect | Few rules and parameters, fixed before testing |
| Data snooping | Testing many ideas and keeping the winner | Count every idea tried |
| Ignoring costs and fills | Zero spread, fills at exact highs, lows or stops | Double your cost estimate; assume worse fills |
| Small samples, one regime | 30 trades, all in a bull market | Hundreds of trades, including crashes and sideways years |

**Why sample size matters (real arithmetic).** With 50 trades and a 55% win rate, the standard error of the win rate is about 7 percentage points (square root of 0.55 x 0.45 / 50). A rough 95% range is 41 to 69%, which includes a coin flip. With 400 trades the standard error falls to about 2.5 points.

**Why multiple testing fools people.** Test 100 rules that have no real edge, and at a 5% significance level you expect about 5 to look "significant" by chance. The deflated Sharpe ratio (Bailey and López de Prado) is one method that corrects for the number of trials.

**An honest testing sequence:**

1. Write the rules and why they should work before looking at results.
2. Build on part of the data (say 70%), then test once on the untouched rest. Tweaking after that spoils the test set.
3. Walk forward: re-fit on a rolling window, test on the next period, repeat.
4. Paper trade, then trade tiny, and compare live results with the backtest.
5. Benchmark against buying and holding an index fund, after costs and tax.

## The trading journal

Record every trade, at the time, not from memory.

| Field | Why |
|---|---|
| Date, instrument, direction, setup name | Measure each setup separately |
| Entry, stop, target, size, R | Checks the sizing rule was followed |
| Exit and reason, result in $ and R, costs | Real expectancy; planned exits versus panic |
| Chart screenshot at entry | Honest review later |
| Emotional state (calm, bored, angry, chasing) | Most rule breaks follow strong emotion |
| Rule followed? Yes or no | The single most useful column |

**Weekly review:** win rate, average win and loss in R, expectancy, largest loss, maximum drawdown, results by setup, and results when rules were broken. If expectancy after costs is not positive over 100 or more trades, the honest conclusion is that there is no edge yet.

## How trading gains are taxed (brief)

Taxes are detailed in `investment-tax.md`; for filing, use the `accountant` skill or a professional.

| Region | Default treatment | When trading becomes something else | Key rules |
|---|---|---|---|
| Canada (Quebec the same in principle) | Capital gains, 50% taxable (the proposed rise in the inclusion rate was cancelled in March 2025) | The CRA can treat gains as business income, 100% taxable, judging frequency, holding periods, knowledge, time spent and borrowing | Day trading inside a TFSA can be taxed as business income of the TFSA. Superficial loss rule: 30 days before or after |
| US | Short-term gains (held 1 year or less) at ordinary rates; long-term at lower rates | "Trader tax status" (substantial, regular, continuous trading) makes expenses deductible. A Section 475(f) mark-to-market election, due by the original due date of the prior year's return, makes gains and losses ordinary and removes the wash-sale rule and loss cap | Wash-sale rule (30 days either side). Net capital losses offset $3,000 of other income a year ($1,500 married filing separately). Futures and broad-based index options (Section 1256): 60% long-term, 40% short-term |
| UK | CGT on shares at 18% or 24% (since 30 October 2024) above the annual exempt amount (£3,000 in 2025/26; see `investment-tax.md` for 2026/27) | HMRC can treat very frequent trading as a trade, rarely for individuals | Spread bet gains are generally free of CGT and stamp duty, but losses aren't deductible. CFD gains and losses fall under CGT. 30-day "bed and breakfasting" rule |
| EU | Varies by country | Varies | Check national rules |

## Common mistakes and the fix

| Mistake | Fix |
|---|---|
| Revenge trading after a loss | A daily loss limit (for example 2 to 3R); hit it and stop for the day |
| Averaging down on a losing trade | Only add to winners, and only within the risk plan |
| Moving or removing the stop | Stop order placed with the entry; never widened |
| Position size based on conviction | Size from the stop and the 1% rule, every time |
| Overtrading from boredom | A written list of setups; no setup, no trade |
| Paying for signals, courses or "funded trader" challenges | Ask for audited, long-term, after-cost results; assume marketing |
| Judging a strategy on a hot month | 100 or more trades, after costs, against an index |
| Using rent or credit card money, or hiding losses from a partner | Stop; see `money-psychology.md` |

## Sources

- FINRA, Regulatory Notice 26-10, "FINRA Adopts New Intraday Margin Standards to Replace the Day Trading Margin Requirements": https://www.finra.org/rules-guidance/notices/26-10
- Barber, Lee, Liu and Odean (2014), "The Cross-Section of Speculator Skill: Evidence from Day Trading", Journal of Financial Markets 18: https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html
- Barber, Lee, Liu and Odean (2009), "Just How Much Do Individual Investors Lose by Trading?", Review of Financial Studies: https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf
- Chague, De-Losso and Giovannetti (2020), "Day Trading for a Living?", FGV EESP working paper 525: https://ideas.repec.org/p/fgv/eesptd/525.html
- ESMA, "ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors" (2018): https://www.esma.europa.eu/node/84933
- Barber and Odean (2000), "Trading Is Hazardous to Your Wealth", Journal of Finance
- FINRA Rule 4210 (Margin Requirements): https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210
- SEC, Regulation SHO and investor bulletins on margin and short selling: https://www.investor.gov
- CIRO, margin and short selling rules: https://www.ciro.ca
- CRA, Income Tax Folio S3-F10-C1 (TFSAs, including carrying on business): https://www.canada.ca/en/revenue-agency.html
- IRS, Topic No. 429 Traders in Securities: https://www.irs.gov/taxtopics/tc429
- HMRC, Capital Gains Tax rates and allowances: https://www.gov.uk/capital-gains-tax
