# Options and derivatives: calls and puts from zero, the Greeks, covered calls, cash-secured puts, spreads and protective puts with payoff tables, why short-dated options usually lose, 0DTE, futures, CFDs and spread bets, leveraged and inverse ETFs, forex, approval levels

Last checked: December 2026. Covers listed options, futures, CFDs, spread bets, leveraged ETFs and retail forex for people in Canada, the US and the UK/EU. Rules come from FINRA, the SEC, the CFTC and NFA (US), CIRO and the CSA (Canada), and the FCA and ESMA (UK/EU); loss figures come from regulators and peer-reviewed or working-paper studies. Position sizing, margin basics and trading tax are in `trading.md`.

## The answer to give first

- **Derivatives are tools, and most retail use of them loses money.** EU regulators found 74 to 89% of retail CFD accounts lose money. India's market regulator SEBI found 93% of individual traders in equity futures and options lost money over the three years to March 2024. A study of US same-day (0DTE) index options found retail traders as a group lost money, most of it to transaction costs.
- **Buying short-dated, out-of-the-money options is a low-probability bet.** You must be right on direction, size and timing, and time decay works against you every day.
- **The sensible uses are narrow:** covered calls and cash-secured puts (income with capped upside), protective puts and collars (insurance, which costs money), and defined-risk spreads.
- **Never sell options with unlimited risk** (naked calls) or use leverage you can't survive.
- Never state a live option price, implied volatility or futures margin. Give the mechanics and tell Claude to look up current numbers.

## Options from zero

| Term | Meaning |
|---|---|
| Call | The right, not the obligation, to buy the underlying at a set price before or at expiry |
| Put | The right to sell the underlying at a set price |
| Premium | The price of the option. The buyer pays it; the seller (writer) receives it |
| Strike | The set price in the contract |
| Expiry | The last day the option exists |
| Contract size | US and Canadian equity options usually cover 100 shares, so a $3.00 premium costs $300 |
| In the money (ITM) | A call with strike below the share price, or a put with strike above it |
| At the money (ATM) / out of the money (OTM) | Strike at, or on the wrong side of, the share price |
| Intrinsic value | What the option would be worth if exercised now (zero if OTM) |
| Time value | Premium minus intrinsic value: the price of possibility. It falls to zero at expiry |
| American / European style | American can be exercised any time (most US and Canadian stock options); European only at expiry (many index options, such as SPX) |
| Exercise and assignment | The buyer exercises; a seller is assigned and must deliver (call) or buy (put) the shares |

**Buyers and sellers face opposite shapes of risk.**

| | Call buyer | Call seller (uncovered) | Put buyer | Put seller |
|---|---|---|---|---|
| Maximum loss | Premium paid | Unlimited | Premium paid | Strike minus premium (stock to zero) |
| Maximum gain | Unlimited | Premium received | Strike minus premium | Premium received |
| Time decay | Hurts | Helps | Hurts | Helps |

US index options such as SPX are cash-settled. At expiry, US equity options that are $0.01 or more in the money are normally exercised automatically unless you instruct otherwise, so an account can wake up owning or short shares it can't afford.

### Worked example: buying a call

Stock at $100. Buy one 3-month $105 call for $3.00 ($300). Breakeven at expiry: $105 + $3 = $108.

| Stock price at expiry | Option value | Profit or loss | Stock-only result for comparison (100 shares bought at $100) |
|---|---|---|---|
| $90 | $0 | -$300 | -$1,000 |
| $100 | $0 | -$300 | $0 |
| $105 | $0 | -$300 | +$500 |
| $108 | $300 | $0 | +$800 |
| $115 | $1,000 | +$700 | +$1,500 |
| $125 | $2,000 | +$1,700 | +$2,500 |

The call loses 100% in three of six outcomes, including when the stock rises 5%. That's the trade-off: limited loss in dollars, but a high chance of losing all of it.

### Worked example: buying a put

Stock at $100. Buy one $95 put for $2.50 ($250). Breakeven: $92.50.

| Stock at expiry | $80 | $90 | $92.50 | $95 | $100 |
|---|---|---|---|---|---|
| Profit or loss | +$1,250 | +$250 | $0 | -$250 | -$250 |

## The Greeks

The Greeks measure how an option's price responds to changes. Use them to understand risk, not to predict.

| Greek | Measures | Rule of thumb |
|---|---|---|
| Delta | Change in option price for a $1 move in the stock | ATM options have a delta of about 0.50 (calls) or -0.50 (puts). Delta is often read as a rough, market-implied chance of finishing in the money, which is an approximation, not a forecast |
| Gamma | How fast delta changes | Highest for ATM options close to expiry, which is why 0DTE prices swing wildly |
| Theta | Value lost per day from time passing | Accelerates sharply in the last weeks |
| Vega | Change in price for a 1 percentage point change in implied volatility | Highest for long-dated ATM options |
| Rho | Sensitivity to interest rates | Small for short-dated options |

**Implied volatility (IV)** is the volatility the option price assumes. It usually rises before known events like earnings and drops right after ("IV crush"), so a buyer can be right on direction and still lose.

### Worked example: how time value melts

A handy approximation for an at-the-money option: value is about 0.4 x share price x implied volatility x square root of (days to expiry / 365). Stock $100, IV 25%:

| Days to expiry | Approximate ATM option value |
|---|---|
| 90 | 0.4 x 100 x 0.25 x 0.497 = $4.97 |
| 30 | 0.4 x 100 x 0.25 x 0.287 = $2.87 |
| 7 | 0.4 x 100 x 0.25 x 0.138 = $1.38 |
| 1 | 0.4 x 100 x 0.25 x 0.052 = $0.52 |

The first 60 of the 90 days remove about 42% of the value; the last 30 days remove the other 58%, and the last week alone about 28%. Short-dated buyers are holding the fastest-melting part.

## Why buying short-dated options loses most of the time

1. **Three things must go right:** direction, size of move, and timing. Most OTM options expire worthless.
2. **Time decay is certain; the move is not.**
3. **Volatility risk premium.** Over long periods, the volatility implied by index option prices has tended to exceed the volatility that actually followed, so option buyers on average overpay and sellers are paid for bearing crash risk. The seller's edge comes with rare, very large losses.
4. **Spreads are wide** relative to the price of cheap options. Paying $0.05 of spread on a $0.50 option is 10% each way.
5. **Lottery appeal.** People overpay for small chances of huge payoffs.

**Evidence:**

| Source | Finding |
|---|---|
| Beckmeyer, Branger and Gayda, "Retail Traders Love 0DTE Options... But Should They?" (working paper, 2023), S&P 500 index options | Retail traders as a group lost more than $70 million over a little over two years; more than $50 million of that was transaction costs. Average daily retail losses were $184,000 over the full sample and $358,000 after daily expirations started in May 2022. About 75% of retail trades in S&P 500 options were 0DTE |
| SEBI study of equity futures and options traders (India, 2024) | 93% of individual traders lost money over the three financial years to March 2024 |
| ESMA (2018), CFDs | 74 to 89% of retail accounts lose money |

**Myth:** "Options are a cheap way to get rich because the loss is limited." The loss is limited per trade, but repeated near-certain small losses add up to the whole account.

## 0DTE options

0DTE (zero days to expiration) options expire the same day they are traded. On major US index products such as SPX there are expirations every weekday, so same-day options are always available.

- Gamma is extreme: a small move in the index can take the option from near zero to many times its price, or back, in minutes.
- Theta is extreme: whatever time value is left disappears by the close.
- Sellers face sudden, large losses on a fast move; buyers face near-certain decay.
- Treat 0DTE buying as gambling with a spread. If someone's trading is mostly 0DTE, check for the warning signs in `money-psychology.md`.

## Common strategies with payoff tables

### Covered call (income, capped upside)

Own 100 shares bought at $50. Sell one 1-month $55 call for $1.00 ($100).

| Stock at expiry | $40 | $45 | $50 | $55 | $60 | $70 |
|---|---|---|---|---|---|---|
| Stock only | -$1,000 | -$500 | $0 | +$500 | +$1,000 | +$2,000 |
| Covered call | -$900 | -$400 | +$100 | +$600 | +$600 | +$600 |

Breakeven is $49. The premium cushions small falls; you keep almost all the downside and give up gains above $55. Over long periods, covered-call strategies have tended to give up upside in strong markets. The "income" is not free; it is the price of selling your upside.

### Cash-secured put (getting paid to wait for a lower price)

Stock at $48. Sell one $45 put for $1.20 ($120), with $4,500 cash set aside.

| Stock at expiry | $50 | $45 | $43.80 | $40 | $30 | $0 |
|---|---|---|---|---|---|---|
| Profit or loss | +$120 | +$120 | $0 | -$380 | -$1,380 | -$4,380 |

If assigned, the effective purchase price is $43.80. The risk is close to owning the stock, with the upside capped at $120. Only sell puts on things you would be happy to own at that price, and never with borrowed money. Selling puts and covered calls in rotation is often marketed as "the wheel"; it is a stock position with capped upside, not a safe income machine.

### Bull call spread (defined risk, defined reward)

Buy a $100 call for $5, sell a $110 call for $2. Net cost $3 ($300). Maximum gain $10 - $3 = $7 ($700). Breakeven $103.

| Stock at expiry | $95 | $100 | $103 | $110 | $120 |
|---|---|---|---|---|---|
| Profit or loss | -$300 | -$300 | $0 | +$700 | +$700 |

A bear put spread is the mirror image for a fall. Spreads cut the cost and the time decay of buying options, in exchange for capping the gain.

### Protective put (insurance)

Own 100 shares at $100. Buy one 3-month $90 put for $3 ($300).

| Stock at expiry | $60 | $80 | $90 | $100 | $120 |
|---|---|---|---|---|---|
| Stock only | -$4,000 | -$2,000 | -$1,000 | $0 | +$2,000 |
| With the put | -$1,300 | -$1,300 | -$1,300 | -$300 | +$1,700 |

The worst case is -$1,300 (13%). But $3 every 3 months, if rolled, is roughly 12% a year of cost, which can wipe out a typical year's expected return. Insurance makes sense for a specific risk and period (a concentrated holding, a known event), not as a permanent habit. For a broad portfolio, holding less stock is usually cheaper protection.

### Collar

Own the shares, buy a put and sell a call to pay for it. Example: own at $100, buy a $90 put for $3, sell a $110 call for $3. Net cost zero. The result is locked between about -10% and +10% until expiry. Useful for concentrated employer stock (see `equity-compensation.md`), and may have tax consequences.

### Iron condor and other premium-selling structures

Selling an OTM put spread and an OTM call spread together profits if the price stays in a range. They win often and lose big occasionally; check expectancy as in `trading.md`, not the win rate.

### Naked (uncovered) calls

Selling calls without owning the shares has unlimited risk. Brokers reserve it for their highest approval level. Not suitable for individuals building wealth.

## Options approval levels and accounts

Brokers must approve accounts for options (in the US under FINRA Rule 2360, after you receive the options disclosure document "Characteristics and Risks of Standardized Options"). Level names vary; a typical ladder:

| Typical level | Allowed |
|---|---|
| 1 | Covered calls, protective puts |
| 2 | Buying calls and puts; cash-secured puts |
| 3 | Spreads (needs margin) |
| 4 | Uncovered (naked) selling |

| Account | What is usually allowed |
|---|---|
| US IRA | Covered calls, cash-secured puts, buying options; spreads at some brokers; no naked selling |
| Canada TFSA and RRSP | Listed options are qualified investments; many brokers allow buying options, covered calls and cash-secured puts; no margin strategies |
| UK ISA and SIPP | Options are generally not ISA-eligible; some SIPP providers allow limited strategies. UK retail mostly reaches options-like exposure through CFDs and spread bets |

## Futures

A futures contract is an exchange-traded agreement to buy or sell something (an index, oil, gold, a currency, interest rates) at a set price on a future date.

- **Margin is a performance deposit, not a down payment.** The exchange and broker set initial and maintenance margin, typically a small fraction of the contract's value.
- **Marked to market daily.** Gains and losses are settled in cash every day. If equity falls below maintenance, you must add money or be closed out.
- **Leverage example (illustrative numbers, not live prices).** A Micro E-mini S&P 500 contract is $5 times the index. With the index at 6,000, one contract controls $30,000. If margin were $2,000, a 2% fall costs $600, or 30% of the margin.
- **Contango and roll costs.** Commodity futures funds must keep selling expiring contracts and buying later ones; when later contracts cost more, that roll drains returns. In April 2020, the expiring US oil (WTI) contract settled at -$37.63 a barrel, a reminder that futures can do things spot prices can't.
- **Tax:** in the US, futures and broad-based index options are Section 1256 contracts, taxed 60% long-term and 40% short-term. Canada and the UK tax them under general rules. See `investment-tax.md`.
- **Access:** US through CFTC-regulated brokers (NFA members); Canada through CIRO dealers; UK/EU through investment firms, though most UK retail uses CFDs instead.

## CFDs and spread bets

A **CFD** (contract for difference) pays the difference in an asset's price between opening and closing, without owning it. A **spread bet** (UK and Ireland) does the same thing per point of movement and is treated as a bet for tax. Both are leveraged, both charge overnight financing on held positions, and the provider is usually your counterparty.

| Region | Status for retail |
|---|---|
| US | Not offered to retail customers. US law restricts these over-the-counter swaps to large "eligible contract participants" |
| Canada | Offered by some CIRO-regulated dealers, with leverage limited by CIRO margin rules; availability varies by province, so check the dealer and your province |
| UK | Allowed with FCA restrictions (permanent since 2019): leverage caps, margin close-out, negative balance protection, standard risk warning. Crypto derivatives (including crypto CFDs) are banned for retail since January 2021 |
| EU | Allowed under ESMA-derived national rules with the same type of caps; crypto CFDs allowed at 2:1 |

**UK and EU retail leverage caps:**

| Underlying | Maximum leverage | Minimum margin |
|---|---|---|
| Major currency pairs | 30:1 | 3.33% |
| Non-major currency pairs, gold, major indices | 20:1 | 5% |
| Commodities other than gold, non-major indices | 10:1 | 10% |
| Individual shares and other | 5:1 | 20% |
| Crypto (EU only; banned for UK retail) | 2:1 | 50% |

Other protections: the provider must close positions when your equity falls to 50% of the margin required, you can't lose more than the money in the account (negative balance protection), sign-up bonuses are banned, and every firm must show the percentage of its own retail accounts that lose money. That percentage is usually high; read it before opening an account.

**Overnight financing (assumed rate for illustration):** holding $10,000 of exposure at a financing rate of 7% a year costs about $10,000 x 7% / 365 = $1.92 a night, or about $700 a year, win or lose. CFDs suit short holding periods at best; they are a poor way to hold anything long term.

**Tax (UK):** spread betting gains are generally free of CGT and stamp duty, but losses can't be offset; CFD gains are subject to CGT and losses are allowable. Tax-free winnings don't help if, as the data says, most accounts lose.

## Leveraged and inverse ETFs and decay

These funds aim for a multiple (2x, 3x) or the inverse (-1x, -2x) of an index's **daily** return. They reset every day, so over longer periods their return can differ greatly from the multiple of the index.

**Worked example: a volatile, flat market.** The index rises 10% one day and falls 10% the next.

| Fund | Day 1 | Day 2 | Result after two days |
|---|---|---|---|
| Index (1x) | +10% | -10% | 1.10 x 0.90 = 0.99, so -1% |
| 2x | +20% | -20% | 1.20 x 0.80 = 0.96, so -4% |
| 3x | +30% | -30% | 1.30 x 0.70 = 0.91, so -9% |
| Inverse -1x | -10% | +10% | 0.90 x 1.10 = 0.99, so -1% |
| Inverse -2x | -20% | +20% | 0.80 x 1.20 = 0.96, so -4% |

**The long-run drag.** In continuous terms, a fund with daily leverage L loses roughly (L squared minus L) x volatility squared / 2 per year relative to L times the index's log return, before fees and financing. With 20% index volatility: 2x loses about (4 - 2) x 0.04 / 2 = 4% a year; 3x about (9 - 3) x 0.04 / 2 = 12% a year; -1x about (1 + 1) x 0.04 / 2 = 4% a year. In strong, steady trends a leveraged fund can beat its multiple; in choppy markets it bleeds.

**Regulators' view:** FINRA Regulatory Notice 09-31 warned that leveraged and inverse ETFs are typically unsuitable for retail investors who plan to hold them longer than one trading session. In the UK and EU these are complex products sold behind an appropriateness test.

**Rule:** if someone wants more equity exposure for decades, a leveraged ETF held for years is a bet on low volatility, not a smarter index fund.

## Forex

Retail forex is the trading of currency pairs (for example EUR/USD) with leverage.

| Term | Meaning |
|---|---|
| Pip | The smallest usual price step, 0.0001 for most pairs |
| Lot | Standard 100,000 units of the base currency; mini 10,000; micro 1,000 |
| Pip value | About $10 per pip on a standard lot of a USD-quoted pair like EUR/USD |
| Carry | Interest received or paid for holding one currency against another overnight |

| Region | Maximum retail leverage |
|---|---|
| US (CFTC and NFA rules) | 50:1 on major pairs, 20:1 on others |
| UK and EU | 30:1 on major pairs, 20:1 on others (through CFDs or rolling spot) |
| Canada | Set by CIRO margin rules through registered dealers |

**Worked example (illustrative rate).** One standard lot of EUR/USD at 1.10 is $110,000 of exposure. At 30:1, margin is about $3,667. A 1% move is $1,100, about 30% of that margin.

**Watch for:** signal groups, "managed accounts" from unregistered people, guaranteed-return FX schemes, and fee-paid "prop firm challenges", where you pay for an evaluation to trade a firm's capital; the firm earns from the fees and most participants fail the rules. Check registration (NFA BASIC, CIRO, FCA register) before sending money. See `advisors-fees-fraud.md`.

## Common mistakes and the fix

| Mistake | Fix |
|---|---|
| Buying cheap far-OTM weeklies "for a big win" | Treat as lottery money with a hard cap, or don't |
| Ignoring IV before earnings | Check IV and the implied move; a correct direction can still lose |
| Selling puts on stocks you don't want to own | Only sell puts at prices where you would buy anyway, fully cash-secured |
| Holding leveraged ETFs for years | Hold the unleveraged index; if leverage is wanted, understand the decay table above |
| Forgetting automatic exercise at expiry | Close or roll before expiry; check what you'll own Monday |
| Rolling losing positions forever | Count rolls as new trades; total the real loss |
| Using CFDs as a long-term investment | Financing costs make that a slow leak; buy the asset |
| Thinking defined risk means low risk | A spread can still lose 100% of what you put into it |

## Sources

- ESMA, "ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors" (2018): https://www.esma.europa.eu/node/84933
- FCA, CFD rules and the retail ban on crypto derivatives: https://www.fca.org.uk
- Beckmeyer, Branger and Gayda (2023), "Retail Traders Love 0DTE Options... But Should They?", SSRN working paper
- SEBI, study on profit and loss of individual traders in equity F&O (September 2024): https://www.sebi.gov.in
- FINRA Regulatory Notice 09-31, Non-Traditional ETFs: https://www.finra.org/rules-guidance/notices/09-31
- FINRA Rule 2360 (Options): https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360
- Options Clearing Corporation, "Characteristics and Risks of Standardized Options": https://www.theocc.com
- CFTC and NFA, retail forex rules: https://www.nfa.futures.org
- CME Group, Micro E-mini S&P 500 contract specifications: https://www.cmegroup.com
- CIRO, derivatives and margin rules: https://www.ciro.ca
