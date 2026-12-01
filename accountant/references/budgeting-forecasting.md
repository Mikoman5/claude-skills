# Budgeting and forecasting

Last checked: December 2026. Operating budgets, zero-based vs incremental budgeting, the 13-week
cash flow forecast, rolling forecasts, driver-based models, scenarios and sensitivity, building a
3-statement model in a spreadsheet, budget vs actual variance analysis, KPI dashboards,
forecasting for startups (burn and runway) and personal budgets. These are management tools with
no legal rules attached, except where a lender, investor or insolvency rule requires a forecast;
in that case follow their template and assumptions. A forecast is an estimate: label it, date it
and write the assumptions down.

## Budget, forecast, plan: the words

| Term | What it is | Typical horizon | Changes? |
|---|---|---|---|
| **Budget** | The target the business commits to, approved before the year | 12 months, by month | Usually fixed for the year (the yardstick) |
| **Forecast** | The best current estimate of what will actually happen | Rest of year, or rolling | Updated monthly or quarterly |
| **Plan / strategic plan** | Direction and big bets | 3 to 5 years, by year | Yearly |
| **Cash flow forecast** | When cash actually comes in and goes out | 13 weeks (weekly) to 12 months (monthly) | Weekly when cash is tight |

## Operating budget: how to build one

1. **Sales budget first**: units or jobs x price, by month, by product or service line. Use last
   year's actuals, the pipeline, capacity and seasonality.
2. **Cost of sales**: direct labour hours x rate, materials per unit, subcontractors. Tie it to
   the sales volume.
3. **Headcount plan**: each role, start date, salary, payroll taxes and benefits (employer costs
   commonly add a meaningful percentage on top of wages; calculate them for your jurisdiction,
   see `payroll.md`).
4. **Operating expenses**: rent, insurance, software, marketing, professional fees, vehicles.
   Separate fixed from variable (`cost-management.md`).
5. **Capital budget**: equipment, vehicles, fit-outs, with timing and financing.
6. **Budgeted income statement**, then **budgeted balance sheet and cash flow** (see the
   3-statement model below). A profit budget without a cash budget is incomplete.
7. Review: does it meet the owner's or board's goals? If not, change actions (prices, hiring,
   spending), not just numbers.
8. **Phase** it by month using seasonality, not annual / 12.

### Incremental vs zero-based

| Approach | How it works | Strengths | Weaknesses |
|---|---|---|---|
| **Incremental** | Last year + or - a percentage | Fast, stable | Carries forward waste; "use it or lose it" spending |
| **Zero-based (ZBB)** | Every cost line starts at zero and must be justified by what it delivers | Finds waste, links spend to goals | Time-consuming; can be gamed |
| **Activity-based** | Budget the activities and their cost drivers (orders, visits, tickets) | Ties cost to workload | Needs good activity data |
| **Hybrid** | Zero-base a few discretionary areas each year (marketing, software, travel), increment the rest | Practical for small firms | |

## The 13-week cash flow forecast

The standard tool when cash is tight, for lenders, turnarounds and restructurings. Weekly
columns for 13 weeks (one quarter), built from cash receipts and payments, not from the income
statement.

| Line | Week 1 | Week 2 | ... | Week 13 | Total |
|---|---|---|---|---|---|
| **Opening cash** | | | | | |
| Collections from existing receivables (by customer, from the aged list) | | | | | |
| Collections from new sales (sales x expected days to pay) | | | | | |
| Other receipts (tax refunds, asset sales, new loans) | | | | | |
| **Total receipts** | | | | | |
| Payroll (net pay on pay dates) | | | | | |
| Payroll remittances (on the agency's due dates) | | | | | |
| Suppliers (from the aged payables and new purchases) | | | | | |
| Rent, leases, insurance, utilities | | | | | |
| Sales tax remittances (GST/HST, QST, VAT, US state sales tax) | | | | | |
| Income tax instalments | | | | | |
| Loan payments (interest and principal) | | | | | |
| Capital spending | | | | | |
| Owner draws or dividends | | | | | |
| **Total payments** | | | | | |
| **Net cash flow** | | | | | |
| **Closing cash** | | | | | |
| Available credit line (limit - drawn) | | | | | |
| **Liquidity (closing cash + available credit)** | | | | | |
| Minimum cash buffer | | | | | |

How to make it useful:

- Start from **real data**: today's bank balance, the aged receivables and payables lists, the
  payroll calendar and the agencies' due dates.
- **Collections**: use each customer's actual payment behaviour, not the terms on the invoice.
- **Roll it weekly**: drop the finished week, add week 14, and compare last week's forecast with
  actual (forecast accuracy). Big misses mean the assumptions need work.
- Flag the **lowest point**: the week liquidity is tightest, and act before it (chase
  collections, delay discretionary spending, talk to the bank early).
- **Trust funds come first**: payroll deductions withheld and sales tax collected belong to the
  government. Using them to pay suppliers can make **directors personally liable** in Canada
  (Income Tax Act s. 227.1, Excise Tax Act s. 323, and Quebec equivalents), the US (the trust
  fund recovery penalty under IRC s. 6672) and the UK (HMRC can issue personal liability notices
  and joint liability notices in some cases). If the forecast shows you can't pay them, get
  professional advice now (`tax-disputes.md`).

## Rolling forecasts

Instead of a forecast that ends in December, always look the same distance ahead: at each month-
or quarter-end, add a new period at the end (for example 12 or 18 months rolling). Benefits: no
"cliff" in the last quarter, decisions based on current information. Keep the annual budget as
the yardstick for performance, and use the rolling forecast for decisions (hiring, cash, capacity).

## Driver-based models

A **driver** is an operational number that moves the financials. Model the drivers, and the money
follows:

| Business | Example drivers |
|---|---|
| Service business (cleaning, trades) | Number of crews, jobs per crew per day, average job value, hourly wage, utilization %, cancellations % |
| Retail | Foot traffic, conversion rate, average basket, gross margin %, stock turns |
| Subscription / SaaS | New customers, churn %, average revenue per account, expansion, CAC |
| Manufacturing | Units, machine hours, scrap %, material price per unit |
| Professional services | Billable headcount, utilization %, billing rate, realization %, days to collect |

Keep 5 to 15 drivers that people can see and influence. Put all assumptions on one **inputs
sheet**, clearly coloured, and never type numbers into formulas.

## Scenarios and sensitivity

- **Scenarios**: coherent stories with several drivers changed together: **base**, **downside**
  (for example 15% fewer sales, slower collections), **upside**. A severe downside ("what if we
  lose our biggest customer?") tests survival.
- **Sensitivity analysis**: change one driver at a time and see the effect on profit and cash.
  A **tornado chart** ranks drivers by impact. A two-way **data table** (price x volume) shows
  combinations.
- **Break-even and headroom**: how far can sales fall before you lose money or breach a covenant?
  (`cost-management.md`)
- **Monte Carlo simulation**: random draws from ranges for each driver, giving a range of
  outcomes with probabilities. Useful for big decisions; overkill for most small businesses.
- Write down the **trigger points** and planned actions: "if collections fall below X for two
  weeks, we freeze hiring."

## Building a 3-statement model in a spreadsheet

A **3-statement model** links the income statement, balance sheet and cash flow statement so a
change in one assumption flows through all three, and the balance sheet balances.

**Sheet layout**: Inputs (assumptions) → Calculations (revenue build, headcount, fixed assets,
debt schedule, working capital) → Income statement → Balance sheet → Cash flow → Checks →
Dashboard.

**Steps**:

1. **Historicals**: enter 2 to 3 years of actual statements in the same layout as the forecast.
2. **Revenue**: from drivers (volume x price).
3. **Costs**: variable costs as % of revenue or per unit; fixed costs by line; headcount schedule.
4. **Fixed asset schedule**: opening net book value + capital spending - depreciation - disposals
   = closing. Depreciation goes to the income statement.
5. **Working capital schedule**: receivables = revenue x DSO / 365; inventory = cost of sales x
   DIO / 365; payables = cost of sales (or purchases) x DPO / 365; deferred revenue, accruals.
6. **Debt schedule**: opening balance + draws - repayments = closing; interest = average balance x
   rate (use opening balance to avoid a circular reference, or enable iterative calculation
   knowingly).
7. **Tax**: profit before tax x expected rate, with instalments and payable on the balance sheet.
8. **Income statement**: revenue down to net income.
9. **Cash flow (indirect)**: net income + depreciation - increase in working capital - capital
   spending + debt draws - repayments + equity raised - dividends = change in cash.
10. **Balance sheet**: cash from the cash flow statement; other lines from the schedules;
    retained earnings = opening + net income - dividends.
11. **Check row**: total assets - total liabilities - equity = 0 for every period. If not zero,
    something is missing from the cash flow (usually a balance sheet line that changed with no
    matching cash flow line).

Good practice: one formula per row across all periods, no hard-coded numbers in formulas,
inputs in one colour, a version and date on the cover, and an error-check summary.

## Variance analysis: budget vs actual

A **variance** = actual - budget. Label each **favourable (F)** or **unfavourable (U)**: more
revenue or less cost than budget is favourable.

| Line | Budget | Actual | Variance | % | F/U | Explanation and action |
|---|---|---|---|---|---|---|
| Revenue | 100,000 | 92,000 | -8,000 | -8% | U | Two crews short 6 days; hiring underway |
| Direct labour | 45,000 | 44,000 | -1,000 | -2% | F | Fewer hours worked (volume) |
| Gross profit | 55,000 | 48,000 | -7,000 | -13% | U | |

(Made-up numbers.)

Better: **flex the budget**. A **flexible budget** recalculates the budget at the actual volume,
so you can separate:

- **Volume variance**: the effect of selling more or less than planned.
- **Price / rate variance**: selling or buying at different prices.
- **Efficiency / usage variance**: using more or less input per unit.

In the table above, labour looks favourable, but at 92% of budgeted volume the flexed labour
budget is 41,400, so actual labour of 44,000 is 2,600 **unfavourable** on efficiency or rate.
Formulas for price, quantity, rate and efficiency variances are in `cost-management.md`.

Rules of thumb: investigate variances above a set threshold (for example 5% and a minimum dollar
amount); explain the cause in a sentence; assign an action and an owner; don't spend hours on
immaterial ones.

## KPI dashboards

A **KPI** (key performance indicator) is one of the few numbers that tell you whether the
business is on track. A good dashboard fits on one screen:

- **5 to 10 KPIs**, each with target, actual, trend (last 6 to 13 periods) and a traffic light.
- A mix of **leading** indicators (pipeline, bookings, quotes sent, website leads, crew
  utilization) and **lagging** ones (revenue, gross margin, net profit, cash).
- **Cash**: closing cash, weeks of runway, receivables over 60 days, DSO.
- **Profitability**: gross margin %, operating margin %, revenue per employee or crew.
- **Customers**: new customers, retention or churn, average job or order value, complaints.
- Each KPI has a definition (formula and data source) and an owner.

Avoid vanity metrics that move without changing results. See `analysis-ratios.md` for formulas
and `data-analysis.md` for building charts.

## Forecasting for startups: burn and runway

- **Gross burn** = total cash spent per month.
- **Net burn** = cash out - cash in, per month (the number that matters).
- **Runway (months)** = cash in the bank / average net burn (use the forward-looking burn, after
  planned hires, not last month's).
- Example (made-up): $600,000 in the bank, net burn $50,000 a month → 12 months of runway. If
  hires planned for month 3 raise burn to $70,000, runway falls to about 9.4 months (3 x 50,000
  = 150,000 spent, then 450,000 / 70,000 = 6.4 more months).
- **Start fundraising early**: raising commonly takes several months, so many founders begin
  with 9 to 12 months of runway left.
- Build the forecast bottom-up from drivers (hires, customers, price, churn), not top-down from
  "1% of the market".
- Track **default alive vs default dead**: on current growth and burn, does the company reach
  profitability before the cash runs out?
- Unit economics (CAC, LTV, payback) are in `cost-management.md`.
- Government support changes often: in Canada, the SR&ED tax credit (and Quebec's own R&D
  credits) and IRAP; in the US, the R&D credit and its payroll tax offset for qualified small
  businesses; in the UK, R&D relief; in the EU, national schemes and Horizon Europe grants. Check
  the current rules (`corporate-tax.md`).

## Personal budgets, briefly

| Method | How it works | Suits |
|---|---|---|
| **50/30/20** (popularized by Elizabeth Warren and Amelia Warren Tyagi) | Of after-tax income: about 50% needs (housing, food, transport, insurance, minimum debt payments), 30% wants, 20% savings and extra debt repayment | A simple starting guide. In high-cost cities "needs" often exceed 50%; adjust the split, keep the habit |
| **Zero-based** | Every dollar of income is assigned a job (spending, saving, debt) until income minus assignments = 0 | People who want control or are paying down debt |
| **Pay yourself first** | Savings and investments go out automatically on payday; spend the rest | People who dislike tracking |
| **Envelope / category caps** | Fixed amounts per category (cash envelopes or app categories) | Overspending in specific areas |

Common first steps everywhere: track 2 to 3 months of real spending, build an emergency fund
(often suggested at 3 to 6 months of essential expenses), pay down high-interest debt, and use
tax-advantaged accounts (TFSA and RRSP or FHSA in Canada, 401(k) and IRA in the US, ISAs and
pensions in the UK; see `retirement-savings.md`). If debt is unmanageable, non-profit credit
counselling exists in each country, and insolvency options (consumer proposals in Canada,
bankruptcy chapters in the US, IVAs and debt relief orders in the UK) have serious consequences:
get advice from a licensed professional (in Canada, a Licensed Insolvency Trustee) before
choosing.

Related files: `cost-management.md`, `analysis-ratios.md`, `financial-statements.md`,
`small-business.md`, `data-analysis.md`, `payroll.md`.
