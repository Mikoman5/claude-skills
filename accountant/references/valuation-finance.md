# Valuation and finance: time value of money, investment decisions, business value, deals, financing

Last checked: December 2026. The maths of money over time (present value, NPV, IRR, payback,
discount rates and WACC), how small businesses are valued, the tax side of selling or buying one
(asset versus share sale, Canada's lifetime capital gains exemption, US QSBS, UK Business Asset
Disposal Relief), financing options, leasing versus buying, loan and mortgage amortization, and
personal finance maths. The formulas are exact; valuations are judgments. **Any real purchase,
sale or major loan needs a qualified valuator (in Canada a CBV, in the US an ASA or ABV, in the UK
a RICS or chartered valuer for property), an accountant and a lawyer** before signing.

## Time value of money

A dollar today is worth more than a dollar later because it can earn a return. Every formula below
uses **r** = rate per period (as a decimal) and **n** = number of periods.

| What | Formula | Example |
|---|---|---|
| **Future value** | FV = PV x (1 + r)^n | $10,000 at 7% a year for 10 years = **$19,672** |
| **Present value** | PV = FV / (1 + r)^n | $19,672 in 10 years at 7% is worth $10,000 today |
| **Annuity present value** (equal payments) | PV = PMT x [1 - (1 + r)^-n] / r | Basis of every loan payment |
| **Payment on a loan** | PMT = PV x r / [1 - (1 + r)^-n] | See amortization below |
| **Perpetuity** | PV = CF / r | $10,000 a year forever at 10% = $100,000 |
| **Growing perpetuity** (Gordon growth) | PV = CF1 / (r - g), with g below r | Used for DCF terminal value |
| **Effective annual rate** | EAR = (1 + i/m)^m - 1, where i is the quoted annual rate and m the compounding periods per year | 5% compounded monthly = 5.116% effective; 5% compounded semi-annually = 5.0625% |

**Match the rate to the period.** A monthly payment needs a monthly rate; an annual cash flow needs
an annual rate. Most spreadsheet errors are a period mismatch. In Excel or Google Sheets: `FV`,
`PV`, `PMT`, `RATE`, `NPER`, `NPV`, `IRR`, `XNPV` and `XIRR` (the X versions take real dates).

## Investment decisions: NPV, IRR, payback

Example used below: spend **$50,000** now on equipment that saves **$15,000** a year for 5 years.

| Method | How | Example result | Decision rule | Weakness |
|---|---|---|---|---|
| **Net present value (NPV)** | Sum of each cash flow divided by (1 + r)^t, including the cost at t = 0 | At 10%: **+$6,862**; at 8%: +$9,891; at 12%: +$4,072 | Accept if NPV is above zero | Needs a discount rate |
| **Internal rate of return (IRR)** | The rate that makes NPV = 0 | **15.2%** | Accept if IRR exceeds your required return | Can mislead with uneven or sign-changing cash flows, and when ranking projects of different size; NPV wins when they disagree |
| **Payback period** | Time to recover the cost from cash flows | 50,000 / 15,000 = **3.3 years** | Shorter is safer | Ignores the time value of money and everything after payback |
| **Discounted payback** | Payback using discounted cash flows | About 4 years at 10% | Same | Still ignores later cash |
| **Profitability index** | PV of inflows / initial cost | 56,862 / 50,000 = 1.14 | Above 1 | Same inputs as NPV |

**Use after-tax cash flows**: include the tax saved by capital cost allowance or depreciation
(`small-business.md`), sales tax you can't recover, working capital tied up, and the resale value
at the end. Run a **sensitivity check**: what if savings are 20% lower or the project lasts 3 years?

## Discount rates and WACC

The discount rate is the return you require for the risk. Three ways to set it:

1. **Opportunity cost**: what you could earn elsewhere at similar risk.
2. **Cost of equity by CAPM** (capital asset pricing model): Re = risk-free rate + beta x equity
   market risk premium. For a private small business, valuators add a **size premium** and a
   **company-specific risk premium**, which is why discount rates for owner-run firms sit well
   above those for listed companies. Risk-free rates are
   the current 10-year government bond yields (Bank of Canada, US Treasury, UK gilts): look them up
   on the valuation date.
3. **Weighted average cost of capital (WACC)** for the whole business:

   WACC = (E / V) x Re + (D / V) x Rd x (1 - Tc)

   where E = market value of equity, D = debt, V = E + D, Re = cost of equity, Rd = interest rate
   on debt, Tc = corporate tax rate (interest is deductible).

   Example: equity 60%, debt 40%, Re 15%, Rd 7%, tax 25%: WACC = 0.6 x 15% + 0.4 x 7% x 0.75 =
   **11.1%**.

Use WACC to discount cash flows to the **whole firm** (before debt payments), then subtract debt
to get equity value. Use the cost of equity to discount cash flows to **shareholders** (after debt
payments). Mixing the two is a classic error.

## Business valuation methods

| Method | How it works | Best for | Watch out for |
|---|---|---|---|
| **Asset-based** (adjusted net assets) | Fair market value of assets minus liabilities; liquidation value is the floor | Holding companies, asset-heavy firms, businesses losing money | Ignores goodwill; needs real appraisals of equipment and property |
| **Capitalized earnings / cash flow** | Sustainable (normalized) earnings divided by a capitalization rate (discount rate minus long-term growth) | Stable, mature small businesses | Normalization does all the work |
| **Earnings multiples** | Multiple x a profit measure: **SDE** (seller's discretionary earnings: profit plus one owner's pay and perks), **EBITDA** (earnings before interest, tax, depreciation and amortization), or revenue | Main street businesses (SDE), mid-sized firms (EBITDA) | Multiples from public companies don't transfer to small private firms |
| **Discounted cash flow (DCF)** | Forecast free cash flow for 5 to 10 years, add a terminal value, discount at WACC or cost of equity | Growing or changing businesses | Small changes in growth or discount rate swing the answer; terminal value is often most of it |
| **Market comparables** | Prices of similar businesses that actually sold | Common business types with data | Private deal data is thin and terms differ (seller financing, earn-outs) |

**Normalization** (adjusting reported profit to what a buyer would earn): add back owner perks and
one-time costs, replace the owner's salary with a market salary for a manager, remove non-operating
assets (excess cash, a cottage in the company), fix related-party rent to market.

**DCF terminal value example:** free cash flow of $100,000 next year after the forecast, growing 2%,
discounted at 15%: 100,000 x 1.02 / (0.15 - 0.02) = **$784,615** at the end of the forecast, which
is then discounted back to today.

### Rules of thumb by industry: use with caution

Industry rules of thumb (so many times SDE, a percentage of annual sales, so much per client or per
recurring revenue dollar) exist for accounting practices, dental and veterinary clinics, insurance
agencies, restaurants, cleaning and landscaping companies and many others. They are published in
industry guides, broker reports and deal databases (business brokers' annual surveys, transaction
databases used by valuators). Treat them as a **sanity check only**:
- They hide differences in owner dependence, customer concentration, lease terms, recurring
  revenue, staff retention and what's included (inventory, cash, debt, working capital).
- Prices quoted for small deals often include seller financing or an earn-out that lowers the real
  value.
- The same rule of thumb can be years out of date when interest rates move.

A business that depends on the owner's personal relationships is worth less, whatever the
formula says, unless the owner stays through a transition.

## Selling or buying a small business: asset sale versus share sale

| | **Asset sale** (buyer buys the assets) | **Share sale** (buyer buys the owner's shares) |
|---|---|---|
| **Seller prefers?** | Usually not: in a corporation, gains and recapture are taxed in the company, then again when cash is paid out | Usually yes: one level of tax, capital gains treatment, access to exemptions below |
| **Buyer prefers?** | Usually yes: new tax cost for depreciation (Canada: CCA on the purchase price allocation; US: step-up), and no inherited liabilities | Inherits the company's history, including tax and legal liabilities; needs due diligence and indemnities |
| **Sales tax** | Canada: GST/HST and QST may apply unless a section 167 election (substantially all assets of a business) is made; US: state sales tax on some tangible assets; UK: a transfer of a going concern (TOGC) is outside VAT if conditions are met | Generally no sales tax on shares |
| **Price allocation** | Must be agreed: inventory, equipment (recapture), buildings, land, goodwill. US: Form 8594 by both sides (IRC s.1060) | Not needed for the target's assets, but price adjustments for working capital and debt are common |

Sole proprietors and partnerships always sell assets (there are no shares). Hybrid structures, US
elections that treat a share sale as an asset sale (section 338(h)(10) and 336(e)), and
pre-sale reorganizations (Canada: purifying a company of non-active assets, safe-income dividends)
change the result: these are specialist work.

### The big seller tax breaks (verify each against your facts)

| Country | Relief | 2026 position |
|---|---|---|
| **Canada** | **Lifetime capital gains exemption (LCGE)** on qualified small business corporation (QSBC) shares, and qualified farm or fishing property | **$1,275,000** for 2026 (indexed 2.0% from $1,250,000 in 2025; CRA). Conditions include: a Canadian-controlled private corporation using **90%** or more of its assets in an active business in Canada at the sale, **50%** or more throughout the prior **24 months**, and shares not owned by anyone unrelated for 24 months. Half of a capital gain is taxable (the proposed increase in the inclusion rate was cancelled in 2025). The exempt gain can still trigger **alternative minimum tax** and affect income-tested benefits. Each family shareholder can have their own exemption if the structure was set up for it. Intergenerational transfers to children have specific rules (section 84.1, revised 2024) |
| **US** | **Qualified small business stock (QSBS)**, IRC s.1202 | For stock of a C corporation **issued after July 4, 2025** (2025 legislation): exclusion of **50%** of the gain after 3 years, **75%** after 4, **100%** after 5; per-issuer cap of **$15 million** (indexed from 2027) or 10 times basis; corporation's gross assets up to **$75 million** at issuance (indexed after 2026). Stock issued earlier keeps the old rules (generally 100% after 5 years, $10 million cap, $50 million assets). Many businesses are excluded (health, law, accounting, consulting, financial services, hospitality and others where reputation or skill is the main asset). Some states (California notably) don't follow s.1202 |
| **US** | Ordinary long-term capital gains rates on shares or goodwill; depreciation recapture on equipment is ordinary income; an **installment sale** spreads the gain | Rates in `investing-tax.md` |
| **UK** | **Business Asset Disposal Relief (BADR)** | Rate **14%** for disposals 6 April 2025 to 5 April 2026; **18% from 6 April 2026**. Lifetime limit **£1 million**, to be **cut to £500,000 for disposals from 6 April 2027** (Budget 2026, 28 October 2026). Shares: personal company (at least 5% of shares, votes and economic rights), you're an officer or employee, trading company, conditions met for **2 years** before the sale. A new targeted **Founders' Relief** was out for consultation at last check |
| **UK** | Investors' Relief; Substantial Shareholding Exemption for a company selling shares in a trading subsidiary | Check gov.uk for current limits |
| **EU** | National reliefs vary (reduced rates or allowances for retiring owners in several states, participation exemptions for corporate sellers) | Check nationally |

**Earn-outs, seller financing and non-competes** change the timing and character of the income;
model the after-tax proceeds, not the headline price.

### Buyer checklist (due diligence)

Three to five years of financial statements and tax returns (`financial-statements.md`), bank
statements to prove revenue, sales tax and payroll filings with clearances, customer concentration,
key contracts and leases (assignable?), employees and their entitlements, litigation, licences,
equipment condition, and working capital needed on day one. **Ask for tax clearance or
indemnities**: in Quebec, a buyer of a business's assets should ask the seller for a Revenu Québec
clearance certificate, or risk being liable for the seller's unpaid Quebec taxes; federally,
property moved between non-arm's length parties can carry the transferor's tax debt (Income Tax Act
s.160); in a share purchase, the company's tax history comes with it.

## Financing options

| Option | What it is | Fits |
|---|---|---|
| **Bank term loan** | Fixed repayment, often secured by assets and a personal guarantee | Equipment, acquisitions, established firms |
| **Line of credit** | Revolving, interest only on what you use | Seasonal working capital, never long-term assets |
| **Government-backed loans** | **Canada**: BDC (a Crown corporation lender), the Canada Small Business Financing Program (guaranteed loans through ordinary lenders); in Quebec also Investissement Québec. **US**: SBA **7(a)** loans up to **$5 million**, **504** loans for real estate and major equipment, **microloans** up to **$50,000**. **UK**: British Business Bank programs (Start Up Loans, guarantee schemes through lenders). **EU**: EIF-guaranteed loans through national banks | Firms banks find too small or too new |
| **Equipment financing and leasing** | The asset is the security | Vehicles, machinery, IT |
| **Seller financing / vendor take-back** | The seller lends part of the price | Small business purchases; aligns the seller with success |
| **Equity** | Sell part of the company (friends and family, angels, venture capital, crowdfunding) | High-growth firms that can't service debt |
| **Revenue-based finance, merchant cash advances, invoice factoring** | Repaid from sales or receivables | Expensive: convert fees to an annual rate before signing |

**Debt versus equity:** debt is cheaper (interest is deductible, and you keep ownership) but must
be repaid in bad months; equity is costly (you give up a share of all future value) but has no
fixed payment. Check the **debt service coverage ratio** (cash flow available / loan payments;
lenders commonly want comfortably above 1) in `analysis-ratios.md`.

**Personal guarantees** put your house behind the business. Negotiate a cap or an end date, and
never sign one without independent legal advice. In Quebec, a spouse's consent and the family
residence rules can matter.

## Leasing versus buying

Compare the **present value of the after-tax cost** of each option over the same period:
- **Buy**: price, minus the present value of tax savings from CCA or depreciation and interest,
  minus the present value of resale value, plus maintenance you'd pay either way.
- **Lease**: present value of after-tax lease payments, plus end-of-lease charges (excess
  kilometres, wear, buyout).
- Discount both at your after-tax borrowing rate.

Non-financial factors: flexibility, technology that ages fast (lease), assets you'll keep for a long
time (buy), cash preserved for growth (lease), and maintenance included or not.

**Tax limits on cars**: Canada caps deductible lease costs for passenger vehicles (**$1,100 a
month** before tax for 2026 leases) and the cost for CCA (**$39,000**, Class 10.1, 2026); the US
limits depreciation on passenger cars ("luxury auto" limits) and adds a lease inclusion amount;
the UK restricts lease rentals on higher-emission cars. Details in `small-business.md`.

**Accounting**: under **IFRS 16** and US **ASC 842**, most leases go on the balance sheet as a
right-of-use asset and a lease liability. Canadian private companies using **ASPE** still classify
leases as capital or operating (Section 3065). UK and Irish companies using **FRS 102** were moving
lessee accounting toward the IFRS 16 model for periods starting in 2026; confirm with the current
FRC text. See `financial-statements.md`.

## Loan amortization

An amortization schedule splits each payment into interest (balance x periodic rate) and principal
(payment minus interest). Early payments are mostly interest.

### Canadian mortgages compound semi-annually

By long-standing Canadian practice tied to the federal *Interest Act*, fixed-rate residential
mortgages state an annual rate **compounded semi-annually, not in advance**, while payments are
monthly (or biweekly). Convert first:

monthly rate = (1 + annual rate / 2)^(1/6) - 1

Example: **$400,000 over 25 years at 5%**:
- Canadian semi-annual compounding: monthly rate 0.41239%, payment **$2,326.42**.
- US-style monthly compounding at the same quoted 5%: payment **$2,338.36**.

Variable-rate mortgages and most other loans compound monthly; read the contract. US mortgages
compound monthly and typically run 15 or 30 years at a fixed rate; UK mortgages are usually 2 to
5-year fixes on a 25 to 35-year term. Canadian terms are typically 1 to 5 years on a 25-year
amortization (30 years in some cases), with **prepayment penalties** (often the greater of 3
months' interest or an interest rate differential for fixed rates) when you break the term.

**Extra payments** go straight to principal: modelling a lump sum or a slightly higher payment in a
spreadsheet usually shows years cut off the amortization.

## Personal finance maths

| Tool | Rule | Example |
|---|---|---|
| **Compound interest** | FV = PV x (1 + r)^n | $10,000 at 7% for 10 years = $19,672 |
| **Rule of 72** | Years to double = 72 / annual % return | At 7%: about 10.3 years (exact: 10.24) |
| **Rule of 72 for debt** | Same maths works against you | Card debt at 20% doubles in about 3.6 years |
| **Real return** | (1 + nominal) / (1 + inflation) - 1 | 7% nominal with 3% inflation = 3.9% real |
| **After-tax return** | Return x (1 - marginal tax rate) for fully taxed interest | Why registered and tax-advantaged accounts matter (`retirement-savings.md`, `investing-tax.md`) |
| **APR versus effective rate** | Use the EAR formula above; add fees to the cash flows and solve with `RATE` or `IRR` | A "fee" quoted as 3% for 30 days is about 36% a year simple, and more compounded |

**Pay off high-interest debt before investing** at an expected return lower than the debt's rate:
paying off a 20% card is a guaranteed 20% after-tax return.

See also `analysis-ratios.md`, `budgeting-forecasting.md`, `corporate-tax.md`,
`business-structures.md`, `real-estate-tax.md`, `estate-planning.md`.
