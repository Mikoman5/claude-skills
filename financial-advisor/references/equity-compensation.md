# Equity compensation: the instruments (options, RSUs, restricted stock, ESPPs), vesting and exercise windows, strike price and 409A, the 83(b) election, US tax (ISO, NSO, RSU, ESPP, AMT, QSBS), Canadian stock options (CCPC rules, 50% deduction, $200,000 vesting limit, Quebec), UK EMI, CSOP, SAYE and SIP, cap tables and dilution, valuing an offer, concentration risk, when to sell, tax events at a glance

Last checked: December 2026. How employee equity works and is taxed in the US, Canada (Quebec where it differs) and the UK, with brief EU notes. Tax rules come from the IRS, the CRA, Revenu Québec and HMRC; market data from Carta. This is education, not tax advice: large exercises and sales deserve a tax professional, or the `accountant` skill if available.

## Ask these first

1. Public or private company? In Canada, is the employer a Canadian-controlled private corporation (CCPC)?
2. Which instrument (options, RSUs, restricted stock, ESPP), how many, and at what strike price?
3. Vesting schedule, cliff, and acceleration on a sale.
4. How long you can exercise after leaving (the post-termination exercise window).
5. Fully diluted share count, the latest preferred share price, and the latest fair market value of common (the 409A value in the US).
6. Where you are tax resident, now and when you expect to exercise and sell.

## The instruments

| Instrument | What you get | You pay | Typical at |
|---|---|---|---|
| Stock option | The right to buy shares at a fixed strike price for a set period (often 10 years) | Strike x shares, when you exercise | Startups and private companies |
| RSU (restricted stock unit) | A promise of shares (or cash) when they vest | Nothing; tax is due at vest or delivery | Public and late-stage private companies |
| Restricted stock | Actual shares now, subject to vesting and buy-back | Usually a low price, sometimes nothing | Founders, very early employees |
| ESPP (employee stock purchase plan) | Buy employer shares through payroll, often at a discount | Payroll deductions | Public companies |
| SAR or phantom shares | Cash (or shares) equal to the rise in share value | Nothing | Private companies avoiding real dilution |
| Profits interests (US LLCs), growth shares (UK) | A share of value created after the grant | Little or nothing | Specific company structures |

## Vesting and exercise windows

- **Standard startup schedule:** four years with a one-year cliff: nothing vests for 12 months, then 25% vests, then monthly after that.
- **Refresh grants** top up equity for existing staff; ask whether the company gives them.
- **Acceleration:** single-trigger (vests on a sale) is rare; double-trigger (vests if the company is sold and you are let go) is more common for executives.
- **Post-termination exercise window:** often 90 days after leaving. Leave and fail to exercise, and vested options are lost. Some companies extend the window to years. In the US, an ISO exercised more than three months after leaving employment is taxed as an NSO.
- **Repurchase and leaver rules:** private companies may be able to buy back shares on departure; UK schemes often define good and bad leavers with different outcomes. Read the plan and the grant letter, not just the offer letter.

## Strike price and 409A

US private companies set the option strike at the fair market value of common stock, normally backed by an independent "409A valuation". A strike below fair value can trigger section 409A penalties for the employee (an extra 20% tax plus interest). The 409A value is usually well below the price investors paid for preferred shares, because preferred stock gets its money back first on a sale (the liquidation preference). That gap makes options look cheap; it doesn't make them worth the preferred price.

In Canada, a strike at or above fair market value at grant is one of the conditions for the 50% deduction (below). In the UK, EMI options are normally granted at a market value agreed in advance with HMRC's Shares and Assets Valuation team.

## The 83(b) election (US)

If you receive restricted stock, or early-exercise unvested options, an 83(b) election tells the IRS to tax you now on the spread (value minus price paid) instead of as the shares vest. It must be filed within 30 days of the transfer, with no extensions. The IRS has an optional Form 15620 for it; send it by a trackable method and keep proof.

Worked example: early-exercise 100,000 shares at $0.10 when fair value is $0.10. Cost $10,000.

| Path | Tax |
|---|---|
| File 83(b) | $0 income now (spread is zero). Future growth is capital gain; the holding period (and any QSBS clock) starts now |
| No 83(b), shares vest 25,000 at a time | When the first 25,000 vest at a fair value of $2.00: ordinary income of 25,000 x ($2.00 - $0.10) = $47,500, with no shares sold to pay the tax. More at each vest |

The risk: you pay the $10,000 (and any tax on a positive spread) and the company may fail. File 83(b) when the spread is zero or small and you can afford to lose the money spent.

## US tax by instrument

| Instrument | At grant | At vest | At exercise or purchase | At sale |
|---|---|---|---|---|
| NSO (non-qualified option) | None if strike is at fair value | None | Ordinary income on the spread, taxed as wages for employees (withholding, Social Security, Medicare) | Capital gain or loss from the value at exercise; long-term if held over a year |
| ISO (incentive stock option) | None | None | No regular income tax; the spread counts for the alternative minimum tax (AMT) | Qualifying disposition (2 years from grant and 1 year from exercise): all gain is long-term capital gain. Sold earlier: ordinary income on the lesser of the exercise spread or the actual gain, the rest capital gain |
| RSU | None | Ordinary income on the shares' value at vest or delivery; withholding | n/a | Capital gain or loss from the value at vest |
| ESPP (section 423 plan) | None | n/a | No tax at purchase | Qualifying disposition (2 years from the offering date and 1 year from purchase): ordinary income is the smaller of the actual gain or the discount measured at the offering date; the rest long-term gain. Earlier sale: ordinary income on the purchase-date discount, the rest capital gain |

Rules that bite:

- **ISO $100,000 limit:** ISOs that first become exercisable in one year above $100,000 (measured at grant-date value) are treated as NSOs. ISOs are only for employees.
- **ESPP limits:** discount up to 15%, often with a "lookback" to the lower of the offering-date or purchase-date price; purchases are capped at $25,000 of stock a calendar year, measured at the offering-date price.
- **RSU under-withholding:** employers usually withhold federal tax on RSU income at the 22% supplemental rate (37% above $1 million of supplemental wages). If your bracket is 32% to 37%, you will owe more at filing. Set money aside or adjust withholding.
- **AMT on ISOs:** exercising and holding ISOs adds the spread to AMT income. For 2026 the AMT exemption is $90,100 (single) and $140,200 (married filing jointly), phasing out from $500,000 and $1,000,000 of AMT income; the One Big Beautiful Bill Act made the higher exemptions permanent. Example: exercising 10,000 ISOs at a $2 strike when fair value is $20 adds $180,000 to AMT income; at AMT rates of 26% to 28%, that can mean a tax bill of tens of thousands of dollars on shares you may not be able to sell. AMT paid can create a credit for later years. Model it before exercising.
- **State tax** varies; for example California taxes ISO spreads under its own AMT and does not follow the federal QSBS exclusion.

**QSBS (section 1202).** Gain on original-issue stock of a qualifying C-corporation can be partly or fully excluded from federal tax. Options don't qualify until exercised; the holding period starts at exercise (or at receipt of restricted stock).

| Stock issued | Holding period and exclusion | Cap per company | Company size test |
|---|---|---|---|
| After 4 July 2025 | 50% after 3 years, 75% after 4, 100% after 5 | Greater of $15M (indexed for inflation after 2026) or 10 times basis | Gross assets up to $75M when issued |
| Before that (acquired after 27 Sept 2010) | 100% after 5 years | Greater of $10M or 10 times basis | Gross assets up to $50M |

## Canada

**The benefit.** When you exercise, the employment benefit is the fair market value of the shares minus the strike price. It is employment income.

| Point | Employer is not a CCPC (public or foreign-controlled) | Employer is a CCPC (at the time of grant) |
|---|---|---|
| When the benefit is taxed | Year you exercise (the employer withholds) | Year you sell the shares |
| 50% deduction | If the strike was at least fair value at grant, the shares are ordinary common shares and you deal at arm's length (paragraph 110(1)(d)) | Same test, or hold the shares at least 2 years after exercise (paragraph 110(1)(d.1)) |
| $200,000 annual vesting limit | Applies to options granted on or after 1 July 2021 by non-CCPC employers whose group has consolidated revenue over $500 million: options on more than $200,000 of shares (valued at grant) vesting in one calendar year are "non-qualified", fully taxable, and the employer may deduct them instead | Does not apply |

Other points:

- **Capital gains on the growth after exercise:** half is taxable. The proposed rise to a two-thirds inclusion rate, and the matching cut of the option deduction to one third, were cancelled on 21 March 2025. Your cost base is the fair value at exercise.
- **Quebec:** the Quebec deduction is generally 25% of the benefit, not 50% (50% in some cases, for example options in certain qualifying innovative SMEs). Quebec residents pay more provincial tax on options than other Canadians; see Revenu Québec, line 297.
- **The falling-price trap:** the benefit is fixed at exercise. If the shares later fall, you still owe tax on the benefit, and the drop is a capital loss that generally offsets only capital gains (sometimes an allowable business investment loss for CCPC shares). Don't exercise and hold more than you can afford to see fall.
- **Donating option shares:** giving eligible listed shares to a registered charity within 30 days of exercise can remove the remaining taxable half of the benefit, on top of the donation credit.
- **CCPC shares and the lifetime capital gains exemption:** shares of a qualified small business corporation held at least 24 months may qualify for the exemption ($1.25M since 25 June 2024).
- **RSUs:** taxed as employment income when the shares are delivered (usually at vest). Plans are normally built to settle within three years after the end of the year the work was done, to stay outside the salary deferral arrangement rules.
- **ESPPs:** no special Canadian regime. Employer matching and any discount are taxable employment income. A Canadian working for a US company's plan deals with both countries' rules.

## UK

| Scheme | Who it suits | Key limits | Tax |
|---|---|---|---|
| EMI (Enterprise Management Incentives) | Smaller independent trading companies | From 6 April 2026: company may have up to £6M of unexercised EMI options (was £3M), gross assets up to £120M (was £30M), fewer than 500 full-time-equivalent employees (was 250), options can run up to 15 years (was 10). Individual limit unchanged at £250,000 over three years. Some exclusions apply (specified companies, certain Northern Ireland companies, excluded trades) | No income tax or National Insurance on exercise if the strike was at least market value at grant. Gain on sale taxed as capital gain; Business Asset Disposal Relief can apply if the option was granted at least 2 years before the sale, with no 5% shareholding needed |
| CSOP (Company Share Option Plan) | Larger companies | Options over up to £60,000 of shares per employee (value at grant) | No income tax on exercise between 3 and 10 years after grant (or earlier for good leavers); capital gains tax on sale |
| SAYE (Sharesave) | All-employee plans | Save £5 to £500 a month for 3 or 5 years; options at up to a 20% discount | No income tax on the discount or growth at exercise; capital gains tax on sale. Shares can go into an ISA within 90 days of exercise |
| SIP (Share Incentive Plan) | All-employee plans | Free shares up to £3,600 a year; partnership shares up to £1,800 a year (or 10% of salary if less); up to 2 matching shares per partnership share | Free of income tax and National Insurance if kept in the plan 5 years |
| Unapproved options and RSUs | Any company | None | Income tax on the spread at exercise (options) or the value at vest (RSUs), plus National Insurance through payroll if the shares are readily convertible into cash |

Points that bite:

- **EMI notification:** options granted from 6 April 2024 must be notified to HMRC by 6 July after the end of the tax year of grant. Late or invalid notification loses the tax advantages. The 2025 Budget announced that the notification requirement will be removed from April 2027; until then, keep notifying.
- **EMI disqualifying events** (for example leaving the job): you generally have 90 days to exercise and keep the full relief.
- **Capital gains tax:** 18% (basic rate band) and 24% (higher), with a £3,000 annual exempt amount. Business Asset Disposal Relief is 14% for 2025/26 and 18% from 6 April 2026, up to a £1M lifetime limit.

**EU in one line:** several member states have their own startup option regimes (for example France's BSPCE), and tax timing differs widely; check the local rules or a local adviser.

## Cap tables and dilution

Your ownership = your shares (or options) / fully diluted shares. Fully diluted means all issued shares plus every option, warrant, convertible note and SAFE as if converted, plus the unissued option pool.

Ask the company for: fully diluted share count, the latest preferred price per share, the latest common fair value (409A), total liquidation preferences outstanding, and months of cash left. A company that won't give the share count is asking you to value equity blind.

Dilution: each funding round sells new shares. Carta's December 2025 medians for US software rounds: about 19.5% at seed, 18% at Series A, 14% at Series B. Your percentage falls each round; the value of your stake rises only if the company's value rises faster.

## How to value an offer

**Worked example, private startup.** 20,000 options at a $1.00 strike; 20,000,000 fully diluted shares: you own 0.10%. Expect further dilution of about 40% before any exit: 0.06%.

Illustrative outcomes over 5 to 8 years (the probabilities are assumptions for teaching, not data; Carta's graduation rates and Hall and Woodward's finding that about three quarters of venture-backed founders got nothing at exit suggest most outcomes sit in the first row):

| Outcome | Probability | Value per common share at exit | Your payout (value - $1.00 strike) x 20,000 | Probability x payout |
|---|---|---|---|---|
| Fails, or sells for less than the investors' preferences | 60% | $0 | $0 | $0 |
| Modest sale | 25% | $1.50 | $10,000 | $2,500 |
| Good exit | 12% | $9.00 | $160,000 | $19,200 |
| Big exit | 3% | $30.00 | $580,000 | $17,400 |
| **Expected value** | | | | **$39,100** |

What this shows:

- The expected value is about $39,100 before tax over four years of vesting, roughly $9,800 a year, but in 85% of outcomes the payout is $10,000 or less.
- A competing job paying $25,000 a year more in cash is worth $100,000 over four years, with certainty.
- Equity is worth taking when you believe in the company and can live on the cash pay. Don't trade away pay you need for a lottery-like payoff.

**Worked example, public company RSUs.** A $200,000 grant vesting over four years is about $50,000 a year at today's price. If the share price falls 40%, it is $30,000 a year. Value RSUs at the current price, then stress-test a fall.

Planning rule many people use: budget your life on cash pay only and treat private-company equity as a bonus that may be zero.

## Concentration risk

Holding a lot of your employer's stock doubles your risk: the same event can take your job and your savings. Enron employees whose 401(k)s were heavily in company stock lost both when the company collapsed in 2001. More broadly, Bessembinder (2018) found that most US stocks since 1926 underperformed one-month Treasury bills over their lifetimes.

A common planner guideline is to keep any single stock under about 10% of net worth (a rule of thumb, not a law). Ways down:

- Sell RSUs at vest by default (see below).
- A written, staged selling plan (for example a fixed share each quarter), or a Rule 10b5-1 trading plan if you are an insider at a US public company.
- Give appreciated shares to charity instead of cash (tax rules per region).
- For very large positions, exchange funds and hedging with options exist; they are complex, costly and need a fiduciary adviser.

## When to sell

**RSUs: the bonus test.** If your employer paid this amount as a cash bonus, would you use it to buy the employer's stock? If not, sell at vest. Selling right away adds little or no tax, because your cost base is the value at vest.

**ESPPs:** selling immediately locks in the discount. Paying $85 for a share worth $100 is a 17.6% return on the cash you put in (100 / 85 = 1.176), more with a lookback, earned over a short offering period. Holding for a qualifying disposition saves some tax but adds market risk.

**ISOs and Canadian CCPC options:** holding for better tax treatment (a qualifying disposition, the CCPC two-year rule, QSBS or the lifetime capital gains exemption) can be worth a lot, but only if you can afford the risk while you wait.

**Don't let tax decide alone.** A share worth $100 with a $50 cost base, sold today at a 20% capital gains rate, costs $10 a share in tax. A 10% fall in the price costs the same $10. Taxes are certain and visible; the risk of holding is larger and easy to ignore.

**Insiders:** trade only in open windows, never on non-public information, and follow the company's pre-clearance rules. See `ceo-playbook.md` for 10b5-1 plans and insider reporting.

## Tax events at a glance

| Instrument | US | Canada | UK |
|---|---|---|---|
| Options | NSO: income at exercise. ISO: AMT at exercise, capital gain at qualifying sale | Benefit at exercise (non-CCPC) or sale (CCPC); 50% deduction if conditions met (Quebec 25% generally) | EMI and CSOP: usually capital gain only. Unapproved: income tax at exercise |
| RSUs | Income at vest or delivery | Income at delivery | Income tax (and NI if readily convertible) at vest |
| ESPP | Taxed at sale; part ordinary income | Employer match and discount taxed as employment income | SAYE and SIP: tax-advantaged within the rules |
| Growth after the taxable event | Capital gain | Capital gain, 50% inclusion | Capital gain, 18% or 24% (BADR 18% from April 2026 if eligible) |

## Common mistakes and fixes

| Mistake | Fix |
|---|---|
| Letting vested options expire after leaving | Diary the exercise deadline on the day you resign |
| Missing the 30-day 83(b) deadline | File the day you early-exercise; keep proof |
| Exercising ISOs without modelling AMT | Run the numbers with a tax professional first |
| Under-withheld RSU tax | Set aside the gap between 22% and your real bracket |
| Most of net worth in the employer | Staged selling plan to get under about 10% |
| Valuing options at the preferred price | Use fully diluted ownership, preferences and realistic odds |
| Quebec residents assuming the 50% deduction | Plan with the 25% Quebec deduction unless an exception applies |

## Sources

- IRS, Topic 427 Stock options: https://www.irs.gov/taxtopics/tc427
- IRS, Publication 525 Taxable and Nontaxable Income: https://www.irs.gov/publications/p525
- IRS, Form 15620 Section 83(b) Election: https://www.irs.gov/forms-pubs/about-form-15620
- IRS, tax inflation adjustments for 2026 (Rev. Proc. 2025-32): https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill
- Internal Revenue Code sections 83, 409A, 421 to 424 and 1202; One Big Beautiful Bill Act (2025), section 1202 changes
- CRA, Employee security (stock) options: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/benefits-allowances/security-options.html
- Revenu Québec, line 297 (deductions for security options): https://www.revenuquebec.ca/
- HMRC, ETASSUM50500 EMI: Finance Act 2026 limits and exercise period changes: https://www.gov.uk/hmrc-internal-manuals/employee-tax-advantaged-share-scheme-user-manual/etassum50500
- GOV.UK, Tax and Employee Share Schemes (EMI, CSOP, SAYE, SIP): https://www.gov.uk/tax-employee-share-schemes
- GOV.UK, Business Asset Disposal Relief: https://www.gov.uk/business-asset-disposal-relief
- Carta data on dilution: https://carta.com/data/
- Bessembinder (2018), "Do Stocks Outperform Treasury Bills?", Journal of Financial Economics
- Hall and Woodward (2010), "The Burden of the Nondiversifiable Risk of Entrepreneurship", American Economic Review
