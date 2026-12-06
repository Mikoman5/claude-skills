# Portfolio review: reviewing a shared portfolio or statement (screenshot, CSV, PDF), extracting holdings, looking through funds, allocation, overlap, concentration, fees, currency, asset location, cash drag, presenting findings (verdict, table, three changes), reading brokerage statements and tax slips (T5, T3, T5008, RL slips, 1099-B, 1099-DIV, 1099-INT, 1099-DA, UK consolidated tax certificate)

Last checked: December 2026. A working method for Claude when someone shares their holdings, for Canada (Quebec slips included), the US and the UK. Slip formats come from the CRA, Revenu Québec, the IRS and HMRC. Fund data (holdings, regions, fees) change: look up each fund's current fact sheet rather than relying on memory. Tax treatment lives in `investment-tax.md`; filing goes to the `accountant` skill.

## Before you start

- **Privacy**: ask the person to hide account numbers, SIN/SSN/National Insurance number and address before sharing. You never need them, or a password. If they appear, don't repeat them.
- **Scope questions** (ask only what's missing): goal and time horizon for this money; age; region; other accounts not shown (workplace pension, spouse's accounts, property); emergency fund outside this portfolio; any planned withdrawal in the next 3 years; whether the account is registered or taxable.
- **Stance**: give a clear view with reasons. The decision is theirs; returns aren't promised; complex or large situations point to a fee-only fiduciary.

## Step 1: Extract the holdings into one table

| Account (type) | Holding (name, ticker, exchange) | Units | Price | Market value | Currency | Book value / cost | Asset class | Fund fee (MER/TER/OCF) |
|---|---|---|---|---|---|---|---|---|

How to read each format:
- **Screenshot**: read every row, including cash and pending trades. If the image is cut off, ask for the rest rather than guessing.
- **PDF statement**: holdings are usually under "Portfolio" or "Holdings", grouped by account. The first page often shows a total; use it to check your sum.
- **CSV export**: column names vary by broker (Symbol, Description, Quantity, Market Value, Book Cost). Watch for separate rows per currency, per lot, or per account, and for negative cash (a margin loan).

Ticker suffixes: `.TO` or `:TSX` Toronto, `.NE` Cboe Canada, `.V` TSX Venture, `.L` or `LSE:` London, no suffix usually US. The same name can trade in several places in different currencies (a US-dollar and a Canadian-dollar line of one company): don't double count.

Data checks before analysis:
1. Your total matches the statement total (within rounding).
2. Currency handled: convert everything to one home currency at a stated rate and date; say which.
3. Cash lines included; a negative cash balance is borrowed money.
4. Options, short positions, leveraged or inverse ETFs flagged separately.
5. Unknown tickers: look them up; never guess what a fund holds from its name.

## Step 2: Look through funds

An all-in-one or regional fund holds many stocks across countries. Split each fund by its own fact sheet (asset class, region, sector, top 10 holdings), then add up.

### Worked example

A 30-year-old in Canada, all in C$, long horizon. The global fund's split below is hypothetical; take real splits from fact sheets.

| Holding | Value | What it holds |
|---|---|---|
| Global all-in-one equity ETF | $40,000 | 45% US, 25% Canada, 25% international developed, 5% emerging |
| S&P 500 ETF | $30,000 | 100% US large caps |
| Nasdaq-100 ETF | $15,000 | 100% US, technology-heavy |
| Canadian bank stock | $10,000 | single stock |
| Employer's shares (Canadian company) | $25,000 | single stock |
| High-interest savings ETF and cash | $20,000 | cash |
| **Total** | **$140,000** | |

Look-through result:

| Exposure | Dollars | % of total | % of stocks |
|---|---|---|---|
| US stocks | $63,000 | 45.0% | 52.5% |
| Canadian stocks | $45,000 | 32.1% | 37.5% |
| International developed | $10,000 | 7.1% | 8.3% |
| Emerging markets | $2,000 | 1.4% | 1.7% |
| Cash | $20,000 | 14.3% | |
| Single stocks (bank + employer) | $35,000 | 25.0% | |
| Employer stock alone | $25,000 | 17.9% | |

US = 45% × 40,000 + 30,000 + 15,000 = $63,000. Canada = 25% × 40,000 + 10,000 + 25,000 = $45,000.

## Step 3: Allocation against a sensible target

Compare the look-through with a target that fits the goal, horizon and risk capacity (how to choose one is in `investing-principles.md` and sample portfolios in `portfolios-funds.md`).

| Check | Flag when |
|---|---|
| Stocks vs bonds vs cash | Money needed within 3 to 5 years is in stocks; or long-horizon money sits mostly in cash |
| Home bias | Home-country stocks far above the country's share of world markets. Canada and the UK are each only a few percent of world stock market value, the US around 60%. Some home bias is reasonable (currency, dividend tax credit in Canada); 30% to 40% in Canada is a choice to make knowingly |
| Region gaps | Little or no international or emerging-market exposure |
| Sector tilt | One sector far above its weight in a world index (tech via several US growth funds, banks and energy in Canada, miners in the UK) |
| Single stocks | Any one stock above about 10% of investable assets |
| Employer stock | Above about 10%: the person's salary, bonus and investments then depend on one company |
| Speculative assets | Crypto, options, leveraged ETFs above the "money you can afford to lose" share they chose deliberately |

## Step 4: Overlap

Overlap between two funds = the sum, across every stock they both hold, of the smaller of the two weights. Funds with high overlap add fees and complexity without adding diversification.

Common duplicates:
- A global or all-in-one fund plus a US fund (the US is already the largest part of the global fund).
- An S&P 500 fund plus a total US market fund (near duplicates).
- An S&P 500 fund plus a Nasdaq-100 fund plus a tech fund: the same handful of very large companies three times.
- Several "dividend" funds holding the same banks, utilities and telecoms.
- Two or three all-in-one funds at different risk levels.

How to estimate fast: compare the top 10 holdings and their weights from each fact sheet; if the same names make up a large part of both, say so and quantify the combined weight of the biggest names across the whole portfolio. In the example, the Nasdaq-100 fund mostly repeats the largest names in the S&P 500 fund, adding a tech tilt rather than diversification.

## Step 5: Fees, in dollars

Weighted fund fee = sum of (holding value × its MER/TER/OCF) ÷ total.

Example (hypothetical fees: all-in-one 0.24%, S&P 500 ETF 0.09%, Nasdaq-100 ETF 0.20%, savings ETF 0.10%; stocks have none): 96 + 27 + 30 + 20 = **$173 a year, 0.12%**. That's low.

Other costs to find on statements: adviser or account fees (often a percentage a year), trailing commissions inside mutual funds, trading commissions, currency conversion (banks often charge 1% to 2.5% of the amount), and annual registered account fees. In Canada, the annual charges report and, from 2026, total cost reporting show fund costs in dollars too. Flag any mutual fund near 2% where a similar index fund costs a tenth of that, and any old deferred-sales-charge holdings still inside a redemption schedule (check the remaining fee before selling).

Show the long-run cost: see the fee table in `advisors-fees-fraud.md` (on $300,000 over 25 years at 6%, 2.2% vs 0.25% a year is a $451,578 difference).

## Step 6: Currency

| Region | Points |
|---|---|
| Canada | Foreign stocks bring US-dollar and other currency exposure; for equities that's normal and diversifying. Converting C$ to US$ at a bank's retail rate costs a lot on large amounts: compare the broker's FX fee, a US-dollar account, or journaling an interlisted security between its Canadian and US lines (often called Norbert's gambit). Hedged funds remove currency moves at a small cost; most useful for bonds |
| US | International stocks unhedged are standard; hedging matters more for foreign bonds |
| UK and EU | Global equity funds are mostly in foreign currencies; hedged share classes exist. Bonds are usually best held in home currency or hedged |

Spending currency matters: someone retiring in Canada needs mostly Canadian-dollar assets for bonds and near-term spending.

## Step 7: Asset location across accounts

Put each asset in the account where it's taxed least, after deciding the overall allocation. Treat all accounts as one portfolio.

| Region | Guidance (subject to the person's own facts) |
|---|---|
| Canada | **RRSP/RRIF**: US-listed US stock ETFs (the Canada-US tax treaty exempts RRSPs from the 15% US dividend withholding when the US ETF is held directly); bonds and interest-paying assets. **TFSA**: highest expected growth; Canadian stocks (no withholding); US dividends lose 15% permanently in a TFSA. **Non-registered**: Canadian dividend stocks (dividend tax credit), low-turnover broad equity ETFs; avoid bonds and high-interest products where possible; foreign withholding tax is creditable here. **FHSA**: match to the purchase date (cash or bonds if buying soon) |
| US | **Traditional 401(k)/IRA**: bonds, REITs, high-yield; **Roth**: highest expected growth; **taxable**: broad index stock funds (qualified dividends, low turnover), municipal bonds for high brackets, international funds (to claim the foreign tax credit); **HSA**: invest for the long term if medical costs can be paid from cash |
| UK | Fill the ISA and pension first; in a general account use the capital gains and dividend allowances each year (amounts in `investment-tax.md`) and move money into the ISA each April ("bed and ISA"); keep bonds and interest in the ISA or SIPP; offshore funds should have UK reporting status, or gains are taxed as income |

Two cautions: location is worth less than getting the allocation and fees right, so don't contort a portfolio for it; and a Canadian-listed ETF that holds a US-listed ETF loses one layer of withholding tax even in an RRSP.

## Step 8: Cash drag and the other checks

| Check | Why it matters |
|---|---|
| **Uninvested cash in registered accounts** | A TFSA, RRSP, ISA or IRA deposit that was never invested is one of the most common and costly mistakes. Check for a large cash line |
| Cash beyond near-term needs | In the example, $20,000 (14%) in cash for a 30-year horizon. At an illustrative 4-point gap between expected stock returns and cash, that's about $800 a year of expected return given up, compounding. Fine if it's the emergency fund or a down payment; then label it as such |
| Margin debt | Interest cost and forced-sale risk; flag any negative cash |
| Leveraged and inverse ETFs held for months | Built for daily use; decay over time (see `financial-math.md`) |
| Tiny positions under about 1% | Clutter; usually consolidate unless a deliberate starter position |
| Losers in taxable accounts | Possible tax-loss harvesting; watch superficial loss (Canada), wash sale (US) or bed-and-breakfasting (UK) rules, including buys in other accounts and by a spouse (`investment-tax.md`) |
| Contribution room | Over-contributing a TFSA, or an RRSP beyond its $2,000 buffer, costs 1% a month on the excess in Canada; check CRA My Account |
| Beneficiaries and successor holders | See `estate-family.md` |
| Speculation share | Crypto, single growth stocks, options: is it a share they chose and could lose? |

## Step 9: Present the findings

Keep it short and ranked. Template:

1. **One-line verdict.** "Solid core, but too concentrated in your employer and in a few big US tech names, with more cash than a 30-year plan needs."
2. **Snapshot table**: allocation by asset class and region, top concentrations, yearly cost in dollars.
3. **What's working** (one or two lines; people need to know what to keep).
4. **Three changes, in order of impact**, each with the why and the how:
   - Change 1: the biggest risk reduction or cost saving.
   - Change 2.
   - Change 3.
5. **To check or decide**: tax consequences of selling in taxable accounts, questions only they can answer.
6. One line that it's analysis, not a guarantee, and when to see a fiduciary or accountant.

Example output for the worked portfolio:

> **Verdict:** Low fees and a good global core, but 18% in your employer's shares and overlapping US funds make it riskier than it looks, and 14% is idle cash.
>
> | | Now | Suggested direction |
> |---|---|---|
> | Stocks / cash | 86% / 14% | about 95% / 5% unless the cash is your emergency fund |
> | Employer stock | 17.9% | under 10% |
> | Fund overlap | S&P 500 + Nasdaq-100 + global fund | global fund (+ S&P 500 if you want a US tilt) |
> | Yearly fund cost | $173 (0.12%) | similar |
>
> 1. Trim employer shares below 10% (sell vested shares first in a registered account if held there; in a taxable account, spread sales over tax years if gains are large). Your job already depends on this company.
> 2. Fold the Nasdaq-100 position into the global or S&P 500 fund: it mostly repeats the largest US holdings.
> 3. Invest the cash beyond your emergency fund on a set schedule, or label it for its purpose.

## Reading a brokerage statement

| Field | Meaning and traps |
|---|---|
| Market value | Price × units at statement date |
| Book value, book cost, cost basis | What you paid, adjusted. In Canada, broker book value is not always your tax ACB (adjusted cost base): return of capital, transfers between brokers, superficial losses and reinvested distributions can make it wrong. Keep your own ACB records for taxable accounts |
| Unrealised gain or loss | Market value minus book value; no tax until sold (in taxable accounts) |
| Realised gain or loss | From sales this period |
| Cash balance | Negative = margin loan |
| Trade date vs settlement date | Settlement is now usually the next business day (T+1) in Canada and the US. Canada generally uses the settlement date to decide which tax year a sale falls in (year-end tax-loss sales must settle by December 31); the US uses the trade date |
| Income section | Dividends, interest, distributions; reinvested amounts still count as income in taxable accounts |
| Fees section | Account, adviser, trading, FX fees |
| Contributions | Year-to-date deposits to registered accounts; useful for room checks |
| Performance | **Time-weighted** return measures the investments (fund managers report this); **money-weighted** (personal rate of return, XIRR) measures your experience including timing of deposits. Canadian annual performance reports use money-weighted |

## Tax slips: what each shows

### Canada (federal) and Quebec equivalents

| Slip | Quebec | Shows | Notes |
|---|---|---|---|
| T5 | RL-3 | interest, dividends (eligible and other), foreign income from a broker or bank | eligible dividends are shown as the actual and the grossed-up "taxable" amount; the credit is calculated on the taxable amount |
| T3 | RL-16 | income from mutual fund trusts and most Canadian ETFs: capital gains distributions (box 21), dividends, foreign income and foreign tax paid, other income | **box 42 return of capital reduces your ACB**; T3s arrive late (often March) |
| T5008 | RL-18 | proceeds of securities sold (box 21) and sometimes cost (box 20) | cost may be blank or wrong; report gains using your own ACB, on Schedule 3 |
| T5013 | RL-15 | partnership income (some limited partnerships, flow-through shares) | |
| T4RSP, T4RIF | RL-2 | registered plan withdrawals and RRIF income | withholding tax already deducted may not cover the full tax |
| T4FHSA | | FHSA contributions, withdrawals and transfers | |
| NR4 | | income paid to non-residents | |

Registered accounts (TFSA, RRSP, FHSA, RESP) don't produce T5 or T3 slips for income earned inside them.

### United States

| Form | Shows | Notes |
|---|---|---|
| 1099-B | proceeds (box 1d), cost basis (1e), wash sale loss disallowed (1g); short vs long-term; "covered" (basis reported to the IRS) vs "noncovered" | flows to Form 8949 and Schedule D; check noncovered lots yourself |
| 1099-DIV | total ordinary dividends (1a), qualified dividends (1b), capital gain distributions (2a), nondividend distributions or return of capital (3), Section 199A dividends from REITs (5), foreign tax paid (7) | foreign tax paid can be a credit or deduction |
| 1099-INT | interest (box 1), US Treasury interest (box 3, exempt from state tax) | |
| 1099-DA | digital asset sales through brokers: gross proceeds for sales from January 1, 2025; cost basis only for "covered" assets acquired from January 1, 2026 | new; reconcile with your own records, since older coins have no reported basis |
| 1099-R | retirement account distributions, with codes for early or rollover | |
| 5498 | IRA contributions and rollovers (arrives by end of May) | no action usually; proof of contributions |
| Composite 1099 | brokers combine B, DIV, INT, MISC in one document; corrected versions often follow in March | wait for final versions before filing if you have funds that reclassify income |

### United Kingdom

| Document | Shows | Notes |
|---|---|---|
| Consolidated tax certificate (CTC) | for a general investment account: dividends, interest, and often a realised gains summary; excess reportable income from offshore reporting funds; equalisation | ISAs and pensions need no reporting; use the CTC and your own records for Self Assessment if your gains or income go over the reporting thresholds in `investment-tax.md` |
| Contract notes | each buy and sell, with costs | keep them: they support capital gains calculations (share-pooling rules) |
| Pension statement | value, contributions, charges, projections | check the annual charge in pounds |

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| Reviewing one account in isolation | Ask for all accounts, including workplace pensions and a spouse's, and review them as one portfolio |
| Judging diversification by the number of funds | Look through: five funds can hold the same 10 stocks |
| Trusting broker book value for tax | Keep your own ACB or cost basis records |
| Recommending sales without the tax cost | Check gains in taxable accounts; sell inside registered accounts first where possible |
| Ten changes at once | Three ranked changes people will actually make |
| Quoting a fund's holdings from memory | Look up the current fact sheet |

## Sources

- CRA, information slips (T5, T3, T5008) and guides: https://www.canada.ca/en/revenue-agency.html
- Revenu Québec, RL slips: https://www.revenuquebec.ca
- CSA and CIRO, annual charges, performance and total cost reporting: https://www.securities-administrators.ca
- IRS, About Form 1099-B, 1099-DIV, 1099-INT and 1099-DA: https://www.irs.gov/forms-instructions
- HMRC, capital gains tax on shares and reporting: https://www.gov.uk/tax-sell-shares
- HMRC, offshore funds and reporting fund status: https://www.gov.uk/government/publications/offshore-funds-list-of-reporting-funds
