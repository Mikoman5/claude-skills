# Financial math: compound interest, rule of 72, real vs nominal, CAGR vs average return, volatility drag, present value, NPV and IRR, loan and annuity payments, Canadian semi-annual mortgage compounding, effective annual rates, expected value, Sharpe ratio, drawdown recovery, Kelly criterion

Last checked: December 2026. Formulas are standard finance; every worked example below was recomputed in Python. Rates used in examples are illustrative, not today's market rates: look those up live. Notation: r = rate per period (as a decimal), n = number of periods, PV = present value, FV = future value, PMT = payment per period.

## Compound interest and future value

| Use | Formula |
|---|---|
| Lump sum | FV = PV × (1 + r)^n |
| Regular deposits at period end | FV = PMT × ((1 + r)^n - 1) ÷ r |
| Rate per period from an annual rate compounded m times | r = annual rate ÷ m, n = years × m |

Worked examples:
- $10,000 at 7% a year for 30 years: 10,000 × 1.07^30 = **$76,122.55**.
- $500 a month at 7% a year (r = 0.07 ÷ 12, n = 360): **$609,985.50**, of which only $180,000 is deposits. Most of the end value is growth on growth, and most of it arrives in the last decade: start early.

## Rule of 72

Years to double ≈ 72 ÷ annual rate (in percent). Exact: ln(2) ÷ ln(1 + r).

| Rate | Rule of 72 | Exact |
|---|---|---|
| 3% | 24.0 years | 23.4 |
| 6% | 12.0 | 11.9 |
| 8% | 9.0 | 9.0 |
| 12% | 6.0 | 6.1 |

Works for costs too: 3% inflation halves purchasing power in about 24 years; a 2% yearly fee leaves you with roughly half of what you'd otherwise have after about 35 years (0.98^35 = 0.49).

## Real vs nominal returns

Real return = (1 + nominal) ÷ (1 + inflation) - 1. The shortcut "nominal minus inflation" is close for small numbers.

Example: 7% nominal with 3% inflation: 1.07 ÷ 1.03 - 1 = **3.88%** real (the shortcut says 4%). Use real returns for long-range plans so the answer is in today's dollars. A savings account paying less than inflation loses purchasing power even though the balance grows.

## CAGR vs average return

CAGR (compound annual growth rate) = (ending value ÷ starting value)^(1/years) - 1. It's the rate that actually happened to your money. The arithmetic average of yearly returns is always equal to or higher than CAGR, and the gap grows with volatility.

| Example | Arithmetic average | CAGR | Result |
|---|---|---|---|
| +50%, then -50% | 0% | -13.4% | $100 becomes $75 |
| +25%, -15%, +10%, +30%, -20% | 6.0% | 3.98% | $10,000 becomes $12,155 |
| $10,000 to $25,000 in 8 years | | 12.14% | |

When a fund or "guru" quotes an average return, ask for the CAGR (or the dollar result).

## Volatility drag

Approximation: geometric (compound) return ≈ arithmetic return - (volatility² ÷ 2).

Example: an arithmetic average of 8% with 20% yearly volatility compounds at roughly 8% - (0.20² ÷ 2) = 8% - 2% = **6%**. Lower volatility at the same average return means more money.

Leveraged ETFs show it daily. Index +10% then -10%: 1.10 × 0.90 = 0.99, down 1%. A 2× daily fund: 1.20 × 0.80 = 0.96, down 4%. Over choppy months a 2× fund can lose money even when the index ends flat.

## Present value

PV = FV ÷ (1 + r)^n. Discounting answers "what is a future amount worth today?"

Example: $100,000 needed in 20 years, at 5%: 100,000 ÷ 1.05^20 = **$37,688.95** invested today would get there.

## NPV and IRR

NPV (net present value) = sum of each cash flow ÷ (1 + r)^t, with the initial outlay negative at t = 0. Positive NPV at your required return means the project beats that return.
IRR (internal rate of return) is the rate that makes NPV = 0; it's solved by trial (spreadsheet `=IRR()`, `=XIRR()` for uneven dates).

Example: pay $10,000 now, receive $3,000 a year for 5 years.
- NPV at 8% = -10,000 + 3,000 × (1 - 1.08^-5) ÷ 0.08 = **+$1,978.13**, so it beats 8%.
- IRR = **15.24%**.

Limits: IRR assumes interim cash is reinvested at the IRR, can give multiple answers when cash flows switch sign more than once, and ignores scale (a 50% IRR on $1,000 is less useful than 15% on $1 million). Use NPV to choose between projects, IRR to communicate. Use XIRR for a personal portfolio with deposits on different dates; that's your money-weighted return.

## Loan and annuity payments

PMT = PV × r ÷ (1 - (1 + r)^-n)

| Example | Inputs | Payment | Total interest |
|---|---|---|---|
| Car loan | $30,000, 6% a year, 60 months (r = 0.005) | **$579.98** a month | $4,799.04 |
| Retirement income from a lump sum (annuity-certain) | $1,000,000 at 4%, 30 yearly payments | **$57,830.10** a year | |

The same formula drives mortgages, student loans and how much a pot can pay out over a set number of years. To find the remaining balance after k payments: balance = PV × (1 + r)^k - PMT × ((1 + r)^k - 1) ÷ r.

## Canadian mortgages: semi-annual compounding

The Interest Act requires a blended-payment mortgage to state its rate calculated yearly or half-yearly, not in advance. Lenders use half-yearly, so Canadian fixed-rate mortgage rates compound semi-annually, while payments are usually monthly. Convert first:

Monthly rate = (1 + annual rate ÷ 2)^(1/6) - 1

Worked example: $500,000 at 5% fixed, 25-year amortization (300 payments).

| Method | Periodic rate | Monthly payment | Total interest over 25 years | Effective annual rate |
|---|---|---|---|---|
| Canadian (semi-annual compounding) | (1.025)^(1/6) - 1 = 0.41239% | **$2,908.02** | $372,407 | 5.0625% |
| US-style (monthly compounding) | 0.05 ÷ 12 = 0.41667% | $2,922.95 | $376,885 | 5.1162% |

Same quoted rate, slightly lower cost in Canada. Variable-rate mortgages in Canada usually compound monthly; check the contract.

Amortization matters more than compounding: the same $500,000 at 5% over **30 years** costs $2,668.45 a month (about $240 less) but **$460,643** in total interest, about $88,000 more than over 25 years.

Stress test check: the qualifying payment at 7% (5% + 2) on the same loan over 25 years is **$3,502.08** a month. See `real-estate-investing.md` for income needed.

## Effective annual rate (EAR)

EAR = (1 + annual rate ÷ m)^m - 1, with m compounding periods a year.

Example: a credit card at 19.99% compounded daily: (1 + 0.1999 ÷ 365)^365 - 1 = **22.12%**; compounded monthly: 21.93%. Compare loans and savings products on EAR (called APY in the US, AER in the UK).

## Expected value

EV = sum of (probability × outcome). If EV is negative, repeating the bet loses money on average, however good one win feels.

| Example | Calculation | EV |
|---|---|---|
| $100 ticket, 1% chance of $5,000 | 0.01 × 5,000 - 100 | **-$50** per ticket |
| Trading system: 40% winners averaging 2R, 60% losers of 1R (R = amount risked) | 0.4 × 2 - 0.6 × 1 | **+0.2R** per trade, before costs |

Expectancy per trade must exceed commissions, spreads, slippage and taxes. A system that's +0.2R on paper can be negative after costs. See `trading.md`.

## Sharpe ratio

Sharpe = (portfolio return - risk-free rate) ÷ standard deviation of returns.

Example: 9% return, 4% risk-free (illustrative), 15% volatility: (9 - 4) ÷ 15 = **0.33**. Higher means more return per unit of risk. Compare only over the same period; Sharpe treats upside and downside volatility alike and hides tail risk (strategies that sell options look great until the crash). Sortino uses only downside volatility.

## Drawdowns and recovery

Gain needed to recover a loss L: L ÷ (1 - L).

| Drawdown | Gain needed to get back | Years to recover at 7% a year |
|---|---|---|
| -10% | +11.1% | 1.6 |
| -20% | +25.0% | 3.3 |
| -30% | +42.9% | 5.3 |
| -50% | +100% | 10.2 |
| -80% | +400% | 23.8 |
| -90% | +900% | 34.0 |

Max drawdown is the largest fall from a peak to a later low. Big losses are disproportionately hard to repair, which is why position sizing and avoiding leverage matter more than finding winners. The S&P 500 fell about 49% from 2000 to 2002 and about 57% from 2007 to 2009; single stocks and coins regularly fall 80% to 90%.

## Kelly criterion

For a bet that wins b times the stake with probability p and loses the stake with probability q = 1 - p, the fraction of capital that maximises long-run growth is:

f* = p - q ÷ b

Expected log growth per bet: g(f) = p × ln(1 + b × f) + q × ln(1 - f).

| Case | Kelly fraction | Growth per bet at full Kelly | at half Kelly | at double Kelly |
|---|---|---|---|---|
| p = 0.55, even money (b = 1) | 10% | 0.501% | 0.375% (75% of full) | -0.014% (losing) |
| p = 0.60, b = 1 | 20% | 2.01% | 1.50% (75% of full) | -0.24% (losing) |
| p = 0.40, b = 2 | 10% | 0.97% | | |

Why traders use a fraction (often a quarter to half Kelly):
- Half Kelly keeps about three-quarters of the growth with about half the volatility and far smaller drawdowns.
- Over-betting is worse than under-betting: at twice Kelly, growth is zero or negative even with a real edge.
- You never know p and b exactly. Estimates from a backtest are usually too optimistic, and betting full Kelly on an overestimated edge is over-betting.
- Real outcomes aren't two-valued; fat tails and correlated bets (several positions that fall together) shrink the safe fraction further.

If the edge is zero or negative, Kelly says bet nothing. That's the answer for most retail day trading and options buying (see `trading.md`, `options-derivatives.md`).

## Quick reference

| Need | Formula |
|---|---|
| Future value | PV × (1 + r)^n |
| Future value of deposits | PMT × ((1 + r)^n - 1) ÷ r |
| Present value | FV ÷ (1 + r)^n |
| Payment on a loan | PV × r ÷ (1 - (1 + r)^-n) |
| CAGR | (end ÷ start)^(1/years) - 1 |
| Real return | (1 + nominal) ÷ (1 + inflation) - 1 |
| Canadian fixed mortgage monthly rate | (1 + rate ÷ 2)^(1/6) - 1 |
| EAR | (1 + rate ÷ m)^m - 1 |
| Gain to recover a loss | L ÷ (1 - L) |
| Kelly fraction | p - q ÷ b |
| Spreadsheet | `FV`, `PV`, `PMT`, `NPER`, `RATE`, `NPV`, `IRR`, `XIRR`, `EFFECT` |

## Sources

- Interest Act (Canada), section 6 on mortgage interest statements: https://laws-lois.justice.gc.ca/eng/acts/i-15/
- Financial Consumer Agency of Canada, mortgage calculator and amortization: https://www.canada.ca/en/financial-consumer-agency/services/mortgages.html
- Kelly, J. L., "A New Interpretation of Information Rate", Bell System Technical Journal (1956)
- Sharpe, W. F., "The Sharpe Ratio", Journal of Portfolio Management (1994)
