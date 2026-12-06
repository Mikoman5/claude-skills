# Portfolios and funds: ETFs, mutual funds, index funds, all-in-one ETFs, robo-advisors, reading a fund (MER, TER, OCF, holdings, tracking), sample portfolios, home bias and currency, bonds, cash and GICs/CDs/T-bills, deposit insurance and investor protection

Last checked: December 2026. This file turns the principles in `investing-principles.md` into actual holdings. Protection limits come from CDIC, CIPF, the FDIC, SIPC and the FSCS; historical figures from the Dimson, Marsh and Staunton database (UBS Yearbook 2026) and Aswath Damodaran's NYU data. Fund names and tickers below are examples only, never recommendations. Never quote a current interest rate or yield as live: tell the person to check the institution's page today.

## Fund types at a glance

| Type | What it is | Typical annual cost (2026 ranges) | Good for | Watch out |
|---|---|---|---|---|
| Index ETF | Exchange-traded fund tracking an index; trades like a stock | About 0.03% to 0.25% for broad markets | Low-cost core holdings | Bid-ask spread; tempting to trade |
| All-in-one (asset allocation) ETF | One ETF holding several index ETFs at a fixed stock/bond mix, rebalanced for you | About 0.15% to 0.30% | Beginners and anyone who will not rebalance | Mix is fixed, so pick the right one |
| Index mutual fund | Mutual fund tracking an index; bought at end-of-day price | 0.05% to 1%+ depending on provider | Automatic small purchases | Bank-branch "index" funds can still be expensive |
| Active mutual fund | Manager picks holdings | Often 1% to 2.5% in Canadian retail; lower in US and UK | Rarely the best choice (see SPIVA in `investing-principles.md`) | Fees, sales charges, closet indexing |
| Target-date fund | Mix shifts from stocks to bonds as a target year nears | 0.08% to 0.75%+ | Workplace plans (401(k), group RRSP, UK default funds) | Glide path may be too cautious or too aggressive for you |
| Robo-advisor | Online service that builds and rebalances an ETF portfolio | Management fee of about 0.25% to 0.75% plus fund costs | Hands-off investors who want a little guidance | Total cost; still market risk |
| Investment trust (UK), closed-end fund (US, Canada) | Fixed pool of shares that trades on an exchange, can borrow | Varies widely | Specialists | Trades at premiums or discounts to asset value; gearing (borrowing) |
| Segregated fund (Canada), with-profits or insurance bonds (UK), variable annuity (US) | Insurance wrapper around funds | Often 2% to 3%+ | Specific estate or creditor-protection needs | Usually expensive; see `insurance-protection.md` |
| Leveraged or inverse ETF | Daily 2x or -1x of an index | 0.9% and up, plus decay | Day traders only | Loses in choppy markets; see `options-derivatives.md` |

## ETFs vs mutual funds

| | ETF | Mutual fund |
|---|---|---|
| How you buy | Through a brokerage, during market hours, at market price | From the fund company, a bank or a platform, at end-of-day net asset value (NAV) |
| Minimums | One share (many brokers allow fractions) | Often $500 to $3,000, or small automatic plans |
| Costs | Usually lower; may pay a commission and the spread | Can be higher; may include sales charges or trailing commissions |
| Tax efficiency | US ETFs are usually more tax-efficient than US mutual funds (fewer capital gains distributions) | Can distribute gains when others sell |
| Automation | Harder unless your broker supports automatic ETF purchases | Easy: fixed amounts on a schedule |

Regional notes:
- **Canada:** deferred sales charges (DSC, "back-end loads") are banned on new purchases since June 2022, and order-execution-only (discount) brokers may no longer receive trailing commissions since June 2022. Many older bank and advisor accounts still hold high-MER "A-series" funds: check the series letter.
- **US:** watch for share classes with front loads (A shares), 12b-1 marketing fees and surrender charges. For US persons living abroad, non-US funds are usually PFICs with punitive tax (see `investment-tax.md`).
- **UK/EU:** most retail funds are UCITS (an EU framework for regulated, diversified funds). UK and EU retail investors usually cannot buy US-listed ETFs because US issuers do not produce the required key information documents; Irish- or Luxembourg-domiciled UCITS ETFs fill the gap. Offshore funds held in UK taxable accounts should have HMRC "reporting fund" status, or gains may be taxed as income.

## How to read a fund

Read the official summary document first: Fund Facts or ETF Facts (Canada), the summary prospectus (US), the KID or KIID and factsheet (UK/EU).

| Item | What to look for | Red flag |
|---|---|---|
| Cost: MER (Canada), expense ratio (US), OCF or TER (UK/EU) | Under 0.25% for a broad index fund | Above 1% without a clear reason |
| Trading costs | Canada: "TER" in Fund Facts means trading expense ratio, added on top of the MER; UK/EU "TER" means total expense ratio. Same letters, different things | High turnover (over 50% a year) |
| Index tracked | Broad and well known (total market, all-world, aggregate bond) | A custom "smart" index with a short history |
| Holdings | Number of holdings, top 10 weight, sector and country mix | Top 10 holdings above 50% in a fund sold as "diversified" |
| Tracking difference | Fund return minus index return over a year; should be close to minus the fee | Lags by much more than the fee |
| Tracking error | How much that difference varies | Large for a plain index fund |
| Replication | Physical (owns the stocks) or synthetic (uses swaps, common in Europe) | Synthetic adds counterparty risk; understand it |
| Size and age | Large, established funds close less often | Tiny funds can be shut down, forcing a sale |
| Bid-ask spread (ETFs) | A few cents on big ETFs | Wide spreads; avoid trading in the first and last minutes of the day; use limit orders |
| Distribution policy | Accumulating (reinvests) or distributing (pays out) | Choose by account type and tax |
| Currency hedging | Says "hedged" in the name if it is | Hedged equity funds can cost more and track worse |
| Domicile and withholding tax | Where the fund is legally based decides foreign dividend withholding | See below |

**Foreign withholding tax, in brief.** Many countries tax dividends paid to foreigners. Canadians holding US-listed ETFs inside an RRSP or RRIF are generally exempt from US withholding under the Canada-US tax treaty; the same ETFs in a TFSA, FHSA or RESP lose about 15% of US dividends with no way to recover it. Irish-domiciled UCITS ETFs holding US stocks generally suffer 15% US withholding at the fund level under the US-Ireland treaty. Full rules are in `investment-tax.md`.

## All-in-one funds and robo-advisors

For most people the best portfolio is one fund at the right risk level, bought automatically, never touched in a panic.

| Option | What you do | What it does | Total yearly cost on $50,000 at the ranges above |
|---|---|---|---|
| All-in-one ETF | Pick the mix (for example 80/20); buy each month | Holds thousands of stocks and bonds worldwide; rebalances | About $75 to $150 |
| Robo-advisor | Answer a questionnaire; set a monthly deposit | Picks ETFs, rebalances, sometimes tax-loss harvests | About $175 to $500 including fund costs |
| Bank or adviser mutual funds at 2% | Meet an adviser | Picks funds; may give planning | About $1,000 |

Examples of the all-in-one category (not recommendations): in Canada, all-equity or growth asset allocation ETFs from the large ETF providers; in the US, a total world stock ETF plus a total bond fund, or a target-date index fund; in the UK/EU, an FTSE All-World or MSCI ACWI UCITS tracker, or a fund-of-funds such as a "LifeStrategy"-style range. Many Canadian all-in-one ETFs hold roughly a quarter to a third of their stocks in Canada on purpose (home bias, below).

## Sample portfolios by risk level

House guidance. Pick by horizon and risk capacity first, feelings second (see `investing-principles.md`). Historical columns come from US stocks and 10-year Treasuries, rebalanced yearly, calculated from Damodaran's data 1928 to 2025; a global portfolio would have shown different numbers.

| Level | Stocks / bonds | For | Historical compound return | Worst calendar year | 2008 |
|---|---|---|---|---|---|
| Cautious | 20 / 80 | Goal in 3 to 5 years, or very low tolerance | 6.0% | -17.9% (2022) | +8.8% |
| Conservative | 40 / 60 | Retirees who need stability | 7.2% | -19.1% (1931) | -2.6% |
| Balanced | 60 / 40 | Mid-career, mixed goals, early retirement | 8.3% | -27.3% (1931) | -13.9% |
| Growth | 80 / 20 | 10+ years, steady income | 9.3% | -35.6% (1931) | -25.2% |
| All equity | 100 / 0 | 15+ years, high capacity, proven nerve | 10.0% | -43.8% (1931) | -36.5% |

Peak-to-trough falls are bigger than calendar years show: plan for an all-equity portfolio to halve at some point. 2022 hurt every mix (about -18%) because stocks and bonds fell together.

### The same idea in 1 to 4 funds

| Region | One fund | Three or four funds (example 80/20 growth) |
|---|---|---|
| Canada | An all-in-one asset allocation ETF | Canadian equity index 20%, US equity index 35%, international (developed plus emerging) 25%, Canadian aggregate bond 20% |
| US | A target-date index fund or a balanced index fund | US total market 50%, international total market 30%, US total bond 20% |
| UK/EU | A global multi-asset index fund | Global all-world equity 80%, global aggregate bond hedged to GBP or EUR (or gilts / euro government bonds) 20% |

Account placement (asset location) matters as much as fund choice: see `portfolio-review.md` and the region account files.

## Home bias and currency

**Home bias** means holding far more of your own country than its share of the world market. The US is about 62% of world equity value at the start of 2026 (UBS Yearbook 2026); Canada and the UK are each a small single-digit share.

| Reason some home bias is fine | Reason too much is risky |
|---|---|
| Your spending is in your currency | Canada's market is concentrated in financials, energy and materials |
| Canada: the dividend tax credit in taxable accounts | The UK market is concentrated in a few sectors and large multinationals |
| No foreign withholding tax on domestic dividends | Your job and house already depend on your country's economy |
| | Single countries can lag for decades (Japan after 1989) |

A sensible range for Canadians and Britons: a quarter to a third of equities at home, the rest global. Americans already own most of the world market by holding the US; adding 20% to 40% international is standard diversification. The UBS Yearbook 2026 found that, with currency hedged, investors in most of 32 markets were better off investing globally than domestically over 1974 to 2025.

**Currency.** Foreign assets go up and down with exchange rates. The Yearbook estimates currency added about 6 percentage points of risk on average, proportionally more for bonds than for equities.
- **Bonds:** hedge foreign bonds to your currency, or hold home-country bonds. Bonds are there to be stable.
- **Equities:** hedging is optional; long-term investors often leave it unhedged, as currency moves partly cancel out over time and hedged funds can cost more.
- **Big near-term spending in another currency** (US$ tuition, a euro house): match the currency.

## Bonds

A bond is a loan. You get interest (the coupon) and your money back at maturity, unless the borrower defaults.

| Term | Meaning |
|---|---|
| Yield to maturity (YTM) | The annual return if you buy now, hold to maturity and nothing defaults. The best single guide to a bond fund's future return |
| Duration | Sensitivity to interest rates, in years. Price change is roughly minus duration times the rate change |
| Credit rating | Investment grade is BBB- (S&P) or Baa3 (Moody's) and above; below that is high yield ("junk") |
| Credit spread | Extra yield over a government bond; widens in recessions, when prices of riskier bonds fall |

**Duration in practice.** If rates rise 1 percentage point, a fund with duration 2 falls about 2%, duration 7 about 7%, duration 17 (long bonds) about 17%. If rates rise 2 points: 4%, 14% and 34%. In 2022 the 10-year US Treasury lost 17.8% (Damodaran data), the worst year in his series since 1928. Higher yields after a fall mean higher future returns: a fund held for about its duration has historically recovered most of the damage, though not guaranteed.

Rule: hold bond funds whose duration is no longer than your time horizon. Money for next year belongs in cash or very short bonds, not a 7-year-duration fund.

| Bond type | Region | Notes |
|---|---|---|
| Government | Canada (federal, provincial), US Treasuries, UK gilts, euro government bonds | Highest credit quality in their own currency. US Treasury interest is free of state income tax. UK gilt capital gains are free of capital gains tax, which makes low-coupon gilts tax-efficient in taxable accounts |
| Inflation-linked | US TIPS and I bonds; UK index-linked gilts; Canada's Real Return Bonds (no new issues since the federal government stopped in 2022) | Protect against inflation; long ones are still rate-sensitive (UK index-linked gilts fell sharply in 2022) |
| Municipal | US | Interest usually free of federal tax; compare after-tax yield |
| Corporate investment grade | All | More yield, some default risk |
| High yield | All | Behaves partly like stocks; falls in recessions |
| Bond funds vs individual bonds | All | A fund never matures and keeps a steady duration; a ladder of individual bonds or GICs/CDs matures on known dates. Same rate risk economically; the ladder just makes it visible |

## Cash and near-cash

For emergency funds and money needed within 2 years. Compare rates on the day; never quote one from memory.

| Product | Region | Insured or backed by | Notes |
|---|---|---|---|
| High-interest savings account (HISA) | All | CDIC, FDIC, FSCS, EU schemes (if a bank or credit union deposit) | Watch teaser rates that drop after a few months |
| GIC (Canada), CD (US), fixed-rate bond or fixed-term deposit (UK/EU) | All | Deposit insurance, within limits | Locked for a term; cashable or redeemable versions pay less. A ladder (1 to 5 years, a rung maturing each year) smooths rate risk |
| Treasury bills | Canada, US, UK | The government | US T-bill interest is free of state tax |
| Money market funds | All | Not deposit-insured; brokerage protection covers custody failure only | Very low risk, but not a deposit |
| Cash ISA (UK) | UK | FSCS | Interest tax-free; see `accounts-uk-eu.md` for limits |
| NS&I products, including Premium Bonds (UK) | UK | 100% backed by HM Treasury, no cap | Premium Bonds pay prizes instead of interest; the "rate" is an average and most holders earn less than it |
| US savings bonds (I bonds, EE bonds) | US | The US government | I bonds have a $10,000 per person yearly electronic purchase limit and must be held 12 months |

## Deposit insurance and investor protection

Deposit insurance pays if a bank fails. Investor protection pays if a brokerage fails and client assets are missing. **Neither covers market losses, bad advice or crypto.**

| Region | Scheme | Covers | Limit |
|---|---|---|---|
| Canada | CDIC | Deposits at member banks and trust companies, in Canadian or foreign currency, including GICs | C$100,000 per depositor per member institution in each of 9 categories: own name, joint, RRSP, RRIF, TFSA, RDSP, RESP, FHSA, trust deposits. Budget 2026 (5 November 2026) proposes C$250,000, but it is not law until Bill C-43 passes |
| Quebec | AMF deposit insurance | Deposits at Quebec-chartered institutions such as Desjardins caisses | C$100,000, with categories similar to CDIC's |
| Canada (other provinces) | Provincial credit union guarantors | Credit union deposits | Varies by province; some provinces guarantee all deposits |
| Canada | CIPF | Cash and securities at a CIRO member firm that becomes insolvent | C$1 million per client for general accounts combined (cash, margin, TFSA, FHSA), C$1 million for retirement accounts combined (RRSP, RRIF, LIF), C$1 million for education accounts (RESP) |
| US | FDIC (banks), NCUA (credit unions) | Checking, savings, money market deposit accounts, CDs | US$250,000 per depositor, per insured bank, for each ownership category (single, joint, certain retirement accounts, trust, and others) |
| US | SIPC | Cash and securities at a failed member brokerage | US$500,000 per customer, of which up to US$250,000 cash |
| UK | FSCS deposits | Banks, building societies, credit unions | £120,000 per person per authorised firm (from 1 December 2025; it was £85,000). Joint accounts: £120,000 each. Temporary high balances (house sale, inheritance) up to £1.4 million for 6 months |
| UK | FSCS investments | Failed investment firms (custody failures, some bad-advice claims) | £85,000 per person per firm (firms failing after 1 April 2019) |
| EU | National deposit guarantee schemes | Bank deposits | €100,000 per depositor per bank (EU-wide minimum) |
| EU | National investor compensation schemes | Failed investment firms | At least €20,000 per investor |

What is NOT covered:
- CDIC: mutual funds, stocks, bonds, ETFs, crypto (including stablecoins).
- FDIC: stocks, bonds, mutual funds, annuities, life insurance, crypto, municipal securities, safe deposit box contents.
- CIPF: losses from falling prices, unsuitable investments or issuer default; securities you hold directly; mutual funds held at the fund company; crypto assets.
- SIPC: market losses, bad advice, commodity futures (with narrow exceptions), foreign exchange trades, unregistered investment contracts, and crypto that is not a registered security.

Rules Claude should apply:
1. **Limits are per institution (per banking licence), not per brand.** Two brands owned by one bank may share one limit. Check the scheme's list.
2. **Fintech apps are not banks.** If the app fails, deposit insurance only helps once the money reaches an insured bank and records are clear. When Synapse, a US fintech middleman, went bankrupt in 2024, customers of several apps had money frozen for months even though their partner banks did not fail.
3. **Spread big balances** across institutions or categories to stay inside limits; in Canada the separate CDIC categories (TFSA, RRSP, FHSA) each get C$100,000.
4. **Crypto platforms are not covered** by any of these schemes (see `crypto.md`).
5. **"Guaranteed" products from unregistered sellers** are a scam signal (see `advisors-fees-fraud.md`).

## Common mistakes and the fix

| Mistake | Fix |
|---|---|
| Owning a 2% MER fund because the bank suggested it | Compare with an all-in-one ETF at about 0.2%; check for sales charges before switching |
| Five global funds that overlap 80% | One all-world fund or a 3-fund mix |
| Long bond fund for money needed next year | Cash, GIC/CD ladder or T-bills |
| Buying a hedged equity fund and an unhedged one "to be safe" | Decide once: bonds hedged, equities usually unhedged |
| US ETFs in a TFSA for dividends | Hold US-listed ETFs in an RRSP; consider Canadian-listed versions in a TFSA (see `investment-tax.md`) |
| Over £120,000 (UK), US$250,000 (US) or C$100,000 per CDIC category (Canada) at one bank | Split across institutions or ownership categories |
| Trusting a fintech "FDIC-insured" badge | Confirm which bank holds the money and how records are kept |

## Sources

- CDIC, What's covered: https://www.cdic.ca/your-coverage/
- CIPF, About CIPF coverage: https://www.cipf.ca/cipf-coverage/about-cipf-coverage
- FDIC, Understanding deposit insurance: https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance
- SIPC, What SIPC protects: https://www.sipc.org/for-investors/what-sipc-protects
- FSCS, What we cover: https://www.fscs.org.uk/what-we-cover/
- UBS Global Investment Returns Yearbook 2026, public summary edition: https://www.ubs.com/global/en/investment-bank/insights-and-data/articles/global-investment-returns-yearbook-2026.html
- Aswath Damodaran, Historical Returns on Stocks, Bonds and Bills (updated January 2026): https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
- Canadian Securities Administrators, Fund Facts and ETF Facts guidance: https://www.securities-administrators.ca/
