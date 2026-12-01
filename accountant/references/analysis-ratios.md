# Financial analysis and ratios

Last checked: December 2026. The main liquidity, solvency, profitability, efficiency and
valuation ratios with formulas, DuPont analysis, common-size and trend analysis, working capital
and the cash conversion cycle, EBITDA and how it gets abused, where to find industry benchmarks,
and a worked example. Ratios point to questions; they don't answer them. "Healthy" depends on the
industry, the business model, the size and the accounting framework (`financial-statements.md`),
so compare against the same industry and the company's own history, not a universal number.

## Before you calculate

- **Use the same framework and year-end** for every company compared. IFRS 16 or ASC 842 lease
  accounting raises assets, debt and EBITDA compared with ASPE or older rules for the same
  business.
- **Average or year-end balances?** Turnover and return ratios are more accurate with the
  average of opening and closing balances. Say which you used.
- **Annualize** partial periods (a quarter's revenue x 4) before using annual formulas, and watch
  seasonality.
- **Small private companies**: owner salaries, family wages, personal expenses and shareholder
  loans distort margins and debt. Normalize them before comparing (see `valuation-finance.md`).

## Liquidity: can it pay the next 12 months?

| Ratio | Formula | Reading it |
|---|---|---|
| **Current ratio** | Current assets / current liabilities | Common comfort zone 1.2 to 2. Below 1 means current debts exceed current assets. Very high can mean idle cash or slow stock |
| **Quick (acid-test) ratio** | (Cash + short-term investments + receivables) / current liabilities | Excludes inventory and prepaids. Around 1 is often treated as comfortable; retailers run lower |
| **Cash ratio** | (Cash + short-term investments) / current liabilities | The strictest test |
| **Working capital** | Current assets - current liabilities | A dollar amount; compare to sales |
| **Operating cash flow ratio** | Cash from operations / current liabilities | Uses real cash, harder to dress up |

## Solvency and leverage: can it survive and service debt?

| Ratio | Formula | Reading it |
|---|---|---|
| **Debt to equity** | Interest-bearing debt / equity (some use total liabilities) | Say which definition. Capital-heavy and regulated industries carry more |
| **Debt ratio** | Total liabilities / total assets | Share of assets funded by creditors |
| **Interest coverage (times interest earned)** | EBIT / interest expense | Lenders often look for 3x or more; under 1.5x is tight |
| **Net debt to EBITDA** | (Debt - cash) / EBITDA | Common in loan covenants; many lenders get uneasy above about 3x to 4x for small companies, but the covenant defines it precisely |
| **Debt service coverage ratio (DSCR)** | Cash available for debt service / (principal + interest due) | Banks and commercial mortgage lenders commonly want at least about 1.2x to 1.25x; the loan agreement's own definition governs |
| **Equity multiplier** | Total assets / equity | Used in DuPont |

## Profitability

| Ratio | Formula | Reading it |
|---|---|---|
| **Gross margin** | Gross profit / revenue | Pricing power and direct cost control. Varies enormously: software often 70%+, grocery retail far lower |
| **Operating margin** | Operating profit (EBIT) / revenue | Profit from the core business before financing and tax |
| **EBITDA margin** | EBITDA / revenue | See the EBITDA section |
| **Net margin** | Net income / revenue | After everything |
| **Return on assets (ROA)** | Net income / average total assets | How hard assets work |
| **Return on equity (ROE)** | Net income / average equity | Return to owners; boosted by debt |
| **Return on invested capital (ROIC)** | NOPAT / (debt + equity - cash), where NOPAT = EBIT x (1 - tax rate) | Compare with the cost of capital: above it creates value |

## Efficiency (activity)

| Ratio | Formula | Reading it |
|---|---|---|
| **Asset turnover** | Revenue / average total assets | Revenue per dollar of assets |
| **Receivables turnover** | Revenue (credit sales if known) / average receivables | |
| **Days sales outstanding (DSO)** | Receivables / revenue x 365 | Compare with your payment terms. Net 30 terms and 55 days DSO means a collection problem |
| **Inventory turnover** | Cost of sales / average inventory | |
| **Days inventory outstanding (DIO)** | Inventory / cost of sales x 365 | Rising DIO can mean slow or obsolete stock |
| **Days payables outstanding (DPO)** | Payables / cost of sales x 365 (purchases if known) | Paying slower frees cash but can cost supplier goodwill and early-payment discounts |
| **Fixed asset turnover** | Revenue / net property, plant and equipment | |
| **Revenue per employee** | Revenue / average full-time equivalents | Good for service businesses |

## Valuation (market) ratios

Mostly for listed companies or for pricing a private business (`valuation-finance.md`).

| Ratio | Formula | Note |
|---|---|---|
| **Price to earnings (P/E)** | Share price / earnings per share | Distorted by one-off items and low earnings |
| **Enterprise value (EV)** | Market value of equity + debt + preferred shares + non-controlling interests - cash | The price of the whole business |
| **EV / EBITDA** | EV / EBITDA | The usual multiple for private company deals |
| **EV / revenue** | EV / revenue | Used when profits are negative (startups) |
| **Price to book** | Market capitalization / book equity | Relevant for banks and asset-heavy firms |
| **Dividend yield** | Dividends per share / share price | |
| **Payout ratio** | Dividends / net income | |
| **Free cash flow yield** | (Operating cash flow - capital spending) / market capitalization | |

## DuPont analysis

DuPont splits ROE into three drivers so you can see where returns come from:

**ROE = net margin x asset turnover x equity multiplier**
= (net income / revenue) x (revenue / assets) x (assets / equity)

Two companies with the same 20% ROE can be very different: one earns it with high margins, the
other by borrowing heavily. The five-step version splits net margin further into a tax burden
(net income / pre-tax income), an interest burden (pre-tax income / EBIT) and the operating
margin (EBIT / revenue).

## Common-size and trend analysis

- **Common-size (vertical)**: show every income statement line as % of revenue and every
  balance sheet line as % of total assets. Lets you compare a $2 million business with a $200
  million one, and spot costs creeping up.
- **Trend (horizontal)**: % change year over year, or index each line to a base year = 100. Look
  for lines moving out of step with revenue: receivables up 40% when sales are up 10% is a
  question.
- Use at least **3 years** where possible. One year proves little.

## Working capital and the cash conversion cycle

**Working capital** funds the gap between paying for inputs and collecting from customers. The
**cash conversion cycle (CCC)** measures that gap in days:

**CCC = DSO + DIO - DPO**

A shorter cycle needs less financing. A growing business with a long cycle can be profitable
and still run out of cash, because each extra sale ties up more money in receivables and stock.
Levers: invoice faster and enforce terms, take deposits and bill progress, use card or
pre-authorized payments, keep leaner inventory, negotiate longer supplier terms. Don't skip
early-payment discounts that are worth more than your borrowing cost: "2/10 net 30" (2% off for
paying in 10 days instead of 30) works out to roughly 37% a year.

## EBITDA and its abuses

**EBITDA** = earnings before interest, taxes, depreciation and amortization. It's popular because
it approximates operating cash before capital spending and makes companies with different debt
and tax positions easier to compare. Its weaknesses:

- **It isn't cash.** It ignores capital spending, working capital and taxes. A business that must
  replace equipment constantly has real costs that EBITDA hides.
- **"Adjusted EBITDA"** adds back "one-time" costs that recur, stock-based compensation,
  restructuring every year, owner perks, and sometimes projected savings or synergies not yet
  achieved. Ask for a reconciliation and judge each add-back.
- **Lease accounting**: under IFRS 16 (and finance leases under ASC 842) rent becomes
  depreciation and interest, so EBITDA rises with no change in the business. Compare like with
  like, or use EBITDA after rent.
- It's not defined by IFRS, US GAAP or ASPE, so each company can calculate it differently.

Rules on non-GAAP measures for public companies: in the **US**, SEC **Regulation G** and **Item
10(e) of Regulation S-K** require reconciliation to the closest GAAP measure and give the GAAP
figure equal or greater prominence. In **Canada**, **National Instrument 52-112** (Non-GAAP and
Other Financial Measures Disclosure) sets similar rules. In the **EU**, the **ESMA Guidelines on
Alternative Performance Measures** apply to listed issuers, and UK regulators expect the same.
From **2027**, **IFRS 18** brings some of these measures into the audited notes as
management-defined performance measures, reconciled to IFRS subtotals
(`financial-statements.md`).

For private deals, a **quality of earnings** review tests EBITDA and its add-backs before a
price based on a multiple of it is agreed.

## Distress signals

No single ratio predicts failure, but warning combinations include falling interest coverage,
negative operating cash flow for several periods, a current ratio under 1 and falling, rising
DSO and DIO, and covenant waivers. The **Altman Z-score** (developed for public manufacturers:
Z = 1.2 x working capital/total assets + 1.4 x retained earnings/total assets + 3.3 x EBIT/total
assets + 0.6 x market value of equity/total liabilities + 1.0 x sales/total assets) is a
screening tool; versions for private and non-manufacturing companies use different weights.
Treat any score as a prompt for questions.

## Benchmarking sources

| Where | Sources |
|---|---|
| **Canada** | **Financial Performance Data** (Innovation, Science and Economic Development Canada, formerly the SME Benchmarking Tool): free industry averages for small and medium businesses in hundreds of industries, built by Statistics Canada from tax return samples; you can enter your own figures to compare. Statistics Canada's financial and taxation statistics for enterprises. Public company filings on SEDAR+ |
| **US** | The Risk Management Association's Annual Statement Studies (used by bank lenders; paid), IRS Statistics of Income (tax return data by industry), US Census Bureau Quarterly Financial Report, public filings on SEC EDGAR |
| **UK** | Companies House filed accounts (free; small companies file limited detail), Office for National Statistics business data, trade associations |
| **EU** | The **BACH** database (harmonized aggregated company accounts from European central balance sheet data offices), Eurostat structural business statistics, national central bank balance sheet offices (for example the Banque de France and the Deutsche Bundesbank), national business registers |
| **Everywhere** | Industry associations, franchise disclosure documents, lenders' industry reports, listed competitors' annual reports, library business databases (many public and university libraries give free access) |

Check the sample: averages from a source dominated by much larger or smaller firms, or a
different region, can mislead. Medians and quartiles beat averages.

## Worked example (made-up numbers, for illustration only)

**Example Services Ltd.** is a fictional service company. Year-end balances are used for
simplicity.

| Income statement | Year 1 | Year 2 |
|---|---|---|
| Revenue | 1,000,000 | 1,200,000 |
| Cost of sales | 580,000 | 720,000 |
| **Gross profit** | 420,000 | 480,000 |
| Operating expenses (including depreciation 30,000 in Year 2) | 300,000 | 330,000 |
| **Operating profit (EBIT)** | 120,000 | 150,000 |
| Interest | 20,000 | 20,000 |
| Income tax | 20,000 | 26,000 |
| **Net income** | 80,000 | 104,000 |

| Balance sheet, end of Year 2 | | | |
|---|---|---|---|
| Cash | 60,000 | Accounts payable | 90,000 |
| Receivables (Year 1: 100,000) | 150,000 | Accrued liabilities | 30,000 |
| Inventory | 40,000 | Current portion of debt | 40,000 |
| Prepaids | 10,000 | **Current liabilities** | **160,000** |
| **Current assets** | **260,000** | Long-term debt | 200,000 |
| Equipment, net | 340,000 | Equity | 240,000 |
| **Total assets** | **600,000** | **Total liabilities and equity** | **600,000** |

Year 2 ratios:

| Ratio | Calculation | Result |
|---|---|---|
| Current ratio | 260,000 / 160,000 | 1.63 |
| Quick ratio | (60,000 + 150,000) / 160,000 | 1.31 |
| Debt to equity (interest-bearing) | (40,000 + 200,000) / 240,000 | 1.00 |
| Interest coverage | 150,000 / 20,000 | 7.5x |
| EBITDA | 150,000 + 30,000 | 180,000 (15% margin) |
| Net debt / EBITDA | (240,000 - 60,000) / 180,000 | 1.0x |
| Gross margin | 480,000 / 1,200,000 | 40.0% (Year 1: 42.0%) |
| Operating margin | 150,000 / 1,200,000 | 12.5% |
| Net margin | 104,000 / 1,200,000 | 8.7% |
| ROA | 104,000 / 600,000 | 17.3% |
| ROE | 104,000 / 240,000 | 43.3% |
| DSO | 150,000 / 1,200,000 x 365 | 45.6 days (Year 1: 36.5) |
| DIO | 40,000 / 720,000 x 365 | 20.3 days |
| DPO | 90,000 / 720,000 x 365 | 45.6 days |
| Cash conversion cycle | 45.6 + 20.3 - 45.6 | 20.3 days |

**DuPont check**: 8.67% net margin x 2.0 asset turnover (1,200,000 / 600,000) x 2.5 equity
multiplier (600,000 / 240,000) = 43.3%, matching ROE. Much of the high ROE comes from leverage
(the 2.5 multiplier) and a small equity base.

**What the analysis says**: profitable, liquid and comfortably covering interest. Two questions
to ask: (1) gross margin slipped from 42% to 40%: are prices keeping up with labour or material
costs? (2) receivables grew 50% while revenue grew 20%, pushing DSO from 36.5 to 45.6 days:
slower payers, a large overdue account, or looser terms? Bringing DSO back to 36.5 days would
free about 30,000 of cash (1,200,000 / 365 x 9.1 days).

**Illustrative valuation** (the multiple is invented for the arithmetic, not a market figure):
at 4x EBITDA, enterprise value = 720,000; minus net debt of 180,000 = equity value of 540,000.
Real multiples depend on industry, size, growth, risk and deal terms (`valuation-finance.md`).

Related files: `financial-statements.md`, `budgeting-forecasting.md`, `cost-management.md`,
`valuation-finance.md`, `data-analysis.md`.
