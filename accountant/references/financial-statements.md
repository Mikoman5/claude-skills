# Financial statements: frameworks, the four statements, revenue, leases, reading them fast

Last checked: December 2026. Which accounting framework applies to whom in Canada, the US, the
UK and the EU; what each statement shows; revenue recognition and lease accounting; how to read a
set of statements quickly; red flags; consolidation basics; and what IFRS 18 changes from 2027.
This is a working summary. The standards themselves (IFRS Foundation, CPA Canada Handbook, FASB
Codification, FRC) are the authority, and complex transactions need a professional accountant.
For ratios see `analysis-ratios.md`; for audits and reviews see `audit-assurance.md`.

## Frameworks: who uses which

A **framework** is the rulebook for measuring and presenting results. The auditor's or
accountant's report names it; always check which one before comparing two companies.

| Framework | Who sets it | Who uses it |
|---|---|---|
| **IFRS Accounting Standards** | IASB (IFRS Foundation) | Listed companies in the **EU** (consolidated accounts, under the IAS Regulation 1606/2002), **Canadian publicly accountable enterprises** (since 2011), **UK listed groups** (UK-adopted IFRS), and listed companies in most other countries. Foreign private issuers may file IFRS statements with the US SEC |
| **ASPE** (Accounting Standards for Private Enterprises), CPA Canada Handbook Part II | AcSB (Canada) | Most Canadian private companies. They may choose full IFRS instead (lenders or investors sometimes ask) |
| **ASNPO** (Part III) | AcSB | Canadian private not-for-profits (or they may choose Part I IFRS). Government entities use **PSAS** (Public Sector Accounting Standards). See `nonprofits-charities.md` |
| **US GAAP** (FASB Accounting Standards Codification) | FASB | All US SEC registrants (domestic) and most US private companies. Private companies get some simpler alternatives (Private Company Council). Small private entities sometimes use a **special purpose framework**: tax basis, cash basis, or the AICPA's FRF for SMEs |
| **FRS 102** (UK and Republic of Ireland) | FRC | Most UK and Irish companies not using IFRS. **Section 1A** gives small companies reduced disclosures. **FRS 101** lets qualifying subsidiaries use IFRS measurement with fewer disclosures |
| **FRS 105** | FRC | UK **micro-entities** (simplest rules, no deferred tax, limited notes) |
| **IFRS for SMEs** | IASB | Private companies in many countries outside the EU, UK and North America. **Third edition** issued February 2025, effective for periods beginning on or after **1 January 2027** (revenue section aligned with IFRS 15). Not adopted at EU level |
| **National GAAP in the EU** | Each member state, within the Accounting Directive 2013/34/EU | Individual (non-consolidated) accounts of most EU companies: HGB in Germany, the Plan comptable général in France, PGC in Spain and so on. Some states allow or require IFRS for individual accounts too |

Size matters in the UK and EU: small companies file less and may skip the audit
(`audit-assurance.md`). Company size thresholds rose in both: the UK for financial years from
**6 April 2025**, the EU (Delegated Directive 2023/2775) for years from **1 January 2024**.

## The statements

A complete set has four statements plus notes. Names vary by framework.

### Income statement (statement of profit or loss, statement of operations)

Shows performance over a period: **revenue - expenses = profit or loss**. Typical layout:

- Revenue
- Cost of sales (direct costs) → **Gross profit**
- Operating expenses (selling, general and administrative; research; depreciation)
- → **Operating profit**
- Finance income and costs (interest)
- → **Profit before tax**; income tax expense → **Net income / profit for the year**

IFRS also has **other comprehensive income (OCI)**: gains and losses that bypass profit (some
revaluations, foreign currency translation of foreign subsidiaries, some pension
remeasurements). US GAAP has similar "accumulated other comprehensive income". ASPE has no OCI.

Expenses can be shown **by nature** (materials, wages, depreciation) or **by function** (cost of
sales, selling, admin). From 2027 under US GAAP, public business entities must also disaggregate
certain expense captions in the notes (ASU 2024-03, effective for annual periods beginning after
**15 December 2026**).

### Balance sheet (statement of financial position)

A snapshot at one date: **assets = liabilities + equity**.

- **Current assets**: cash, receivables, inventory, prepaid expenses (expected to turn into cash
  or be used within 12 months or the operating cycle).
- **Non-current assets**: property, plant and equipment; right-of-use assets (leases);
  intangible assets; goodwill; long-term investments; deferred tax assets.
- **Current liabilities**: payables, accrued liabilities, the current portion of long-term debt,
  deferred revenue, taxes payable.
- **Non-current liabilities**: long-term debt, lease liabilities, deferred tax liabilities,
  provisions.
- **Equity**: share capital, retained earnings (or deficit), reserves, non-controlling interests.

### Cash flow statement

Explains why cash changed. Three sections:

| Section | Contains |
|---|---|
| **Operating** | Cash from the core business: collections from customers, payments to suppliers and staff, taxes |
| **Investing** | Buying and selling long-term assets and investments |
| **Financing** | Borrowing and repaying debt, issuing or buying back shares, dividends, lease principal |

**Direct method**: lists actual receipts and payments (cash from customers, cash paid to
suppliers). Clearer, but rarely used because it takes more work. **Indirect method**: starts from
net income and adjusts for non-cash items (add back depreciation, amortization, impairments,
losses on disposal) and working capital changes (an increase in receivables reduces cash; an
increase in payables increases it). IFRS and US GAAP both encourage the direct method; almost
everyone uses indirect.

Classification differences to know: under IAS 7 today, interest and dividends paid or received
can go in different sections by policy choice; US GAAP generally puts interest paid and received
and dividends received in operating, and dividends paid in financing. IFRS 18 narrows the IFRS
choices from 2027 (below).

### Statement of changes in equity (statement of retained earnings under ASPE)

Reconciles opening and closing equity: profit, OCI, dividends, shares issued or bought back,
corrections of prior-period errors, effects of changes in accounting policy.

### Notes

Notes are where the detail and judgment live: accounting policies, critical estimates, revenue
breakdown, debt terms and maturities, leases, commitments and contingencies, related parties,
subsequent events, going concern. **Read the notes**; most surprises are there.

## Revenue recognition

### IFRS 15 and ASC 606: the five steps

Both standards (largely converged) recognize revenue when control of goods or services passes
to the customer, in the amount the business expects to be entitled to.

1. **Identify the contract** with a customer (approved, rights and payment terms identifiable,
   commercial substance, collection probable).
2. **Identify the performance obligations**: each distinct promised good or service.
3. **Determine the transaction price**, including variable consideration (discounts, rebates,
   bonuses), constrained so a big reversal is unlikely; adjust for significant financing
   components and non-cash consideration.
4. **Allocate the price** to each performance obligation by relative standalone selling price.
5. **Recognize revenue when (or as) each obligation is satisfied**: at a point in time (control
   passes) or over time (customer receives the benefit as you perform, you build an asset the
   customer controls, or you build something with no alternative use and have an enforceable
   right to payment for work to date).

Practical examples: a cleaning subscription paid annually in advance is deferred revenue,
recognized month by month; a software licence with a year of support splits into two
obligations; a construction contract is usually recognized over time by cost-to-cost progress.

### Elsewhere

| Framework | Revenue approach |
|---|---|
| **ASPE Section 3400** | Older, simpler model: sales of goods when risks and rewards have passed, the price is measurable and collection is reasonably assured; services and long-term contracts by percentage of completion or completed contract. Not the five-step model. Guidance on upfront non-refundable fees was added and its effective date indefinitely deferred in 2024; check the current Handbook |
| **FRS 102** | From periods beginning on or after **1 January 2026** (Periodic Review 2024), revenue follows a five-step model based on IFRS 15, with simplifications |
| **IFRS for SMEs** | Third edition (from 2027) aligns its revenue section with IFRS 15 |

## Leases

A **lease** gives the right to control the use of an identified asset for a period in exchange
for payment. The big question is whether it goes on the balance sheet.

| Framework | Lessee accounting |
|---|---|
| **IFRS 16** | One model: almost every lease goes on the balance sheet as a **right-of-use asset** and a **lease liability** (present value of payments). Expense shows as depreciation plus interest, front-loaded. Optional exemptions: short-term leases (12 months or less) and low-value assets |
| **ASC 842 (US GAAP)** | Both **finance** and **operating** leases go on the balance sheet. Finance leases: depreciation plus interest (like IFRS 16). Operating leases: one straight-line lease cost in the income statement. Short-term exemption for 12 months or less. Private companies may use a risk-free discount rate |
| **ASPE Section 3065** | Classification model: a **capital lease** (substantially all risks and rewards transferred; indicators include ownership transfer, a lease term of 75% or more of economic life, or payments of 90% or more of fair value) goes on the balance sheet; **operating leases stay off** it, expensed as paid. So ASPE and IFRS balance sheets differ sharply for tenants |
| **FRS 102** | From **1 January 2026**, lessees bring most leases on balance sheet in a model based on IFRS 16, with simplifications. Lessor accounting largely unchanged |
| **FRS 105 and national EU GAAPs** | Generally older, off-balance-sheet treatment for operating leases; check the specific rules |

Why it matters: moving to on-balance-sheet lease accounting raises assets, liabilities and EBITDA
(rent becomes depreciation and interest) without changing cash. Compare companies on the same
basis, and check loan covenants defined under the old rules.

## Reading a set of statements in 10 minutes

1. **Minute 1: the report.** Who signed it and what kind: audit (opinion), review (limited
   assurance), or compilation (no assurance)? A **qualified opinion**, **adverse opinion**,
   **disclaimer**, or a **material uncertainty related to going concern** paragraph is the most
   important sentence in the document. Note the framework and year-end.
2. **Minutes 2-3: income statement.** Revenue trend over two years, gross margin, operating
   margin, one-off items. Is profit up because of sales or because of a gain?
3. **Minutes 4-5: cash flow statement.** Is operating cash flow positive and roughly in line with
   net income? Where did cash go (capital spending, debt repayment, dividends)? Where did it come
   from (operations or borrowing)?
4. **Minutes 6-7: balance sheet.** Cash vs current liabilities. Receivables and inventory growing
   faster than sales? Debt level and maturities. Equity positive?
5. **Minutes 8-10: notes.** Accounting policies (revenue especially), debt and covenants, going
   concern, related-party transactions, contingencies and lawsuits, subsequent events, changes in
   policy or estimates.

Then calculate a few ratios (`analysis-ratios.md`): current ratio, debt to equity, gross margin,
days sales outstanding, operating cash flow to net income.

## Red flags

- Profit growing while **operating cash flow** falls or stays negative.
- **Receivables** or **inventory** growing much faster than revenue.
- Large revenue booked in the **last weeks of the year**, or big credit notes just after.
- Frequent **"one-time"** charges that recur every year.
- Changes in **accounting policy, estimates** (useful lives, bad debt allowances) or **auditor**,
  especially with no clear reason; a late filing.
- Large or unusual **related-party transactions**, loans to owners or executives.
- **Capitalized costs** growing (development costs, software, "other assets").
- Heavy reliance on **non-GAAP measures** ("adjusted EBITDA") with growing adjustments.
- Debt near covenant limits, short-term debt funding long-term assets.
- **Going concern** language, qualified opinions, restatements.
- Gross margin moving in a way the business story doesn't explain.

A red flag is a reason to ask questions; on its own it proves nothing. For fraud signs see
`audit-assurance.md`.

## Consolidation basics

A parent that **controls** another entity presents **consolidated** statements: one set as if
the group were a single company.

- **Control** (IFRS 10): power over the investee, exposure to variable returns, and ability to use
  that power to affect returns. Usually more than 50% of votes, but contracts and structures can
  give control without a majority. US GAAP uses a **voting interest model** and a **variable
  interest entity (VIE) model**.
- **Process**: add line by line, **eliminate intercompany balances and transactions** (sales,
  loans, unrealized profit in inventory), recognize **goodwill** on acquisition (price paid above
  the fair value of net identifiable assets), and show **non-controlling interests** (the part
  owned by outside shareholders) in equity.
- **Significant influence** (generally 20 to 50% of votes): **equity method**: one line on the
  balance sheet, share of profit on the income statement.
- **Joint arrangements**: joint ventures (equity method) or joint operations (share of assets and
  liabilities) under IFRS 11.
- **ASPE** lets a private enterprise choose to **not consolidate** subsidiaries and use the
  equity or cost method instead (Section 1591), with disclosure. Owners of small Canadian groups
  should know which choice their statements made.
- **UK and EU**: small groups are usually exempt from preparing consolidated accounts under
  company law; check size thresholds.

## IFRS 18: what changes from 2027

**IFRS 18 Presentation and Disclosure in Financial Statements** replaces IAS 1 for annual periods
beginning on or after **1 January 2027** (issued April 2024; earlier application allowed). It
applies **retrospectively**, so a December year-end company restates 2026 comparatives. It
applies through local endorsement (EU, UK and other adopters), and covers Canadian publicly
accountable enterprises using IFRS.

What changes:

- **New income statement categories**: **operating**, **investing**, **financing**, plus income
  taxes and discontinued operations.
- **Two required subtotals**: **operating profit** and **profit before financing and income
  taxes**. Today "operating profit" is defined differently by each company; from 2027 it has one
  definition under IFRS.
- **Management-defined performance measures (MPMs)**: company-specific measures used in public
  communications (some "adjusted" profit figures) must be disclosed in one note, reconciled to the
  nearest IFRS subtotal, with the tax and non-controlling interest effect of each adjustment.
- **Aggregation and disaggregation** principles: fewer large "other" lines; expenses presented by
  nature or function, with some by-nature disclosure required if presented by function.
- **Cash flow statement**: the indirect method starts from operating profit, and for most
  companies the choice of where interest and dividends go is removed (interest and dividends
  received generally in investing, interest and dividends paid in financing).
- Measurement and recognition don't change: net income stays the same, but how it is presented
  and labelled changes.

Also from 1 January 2027: **IFRS 19** lets eligible subsidiaries without public accountability
use IFRS with reduced disclosures. In the UK, the FRC has amended FRS 102 so that companies using
adapted formats follow IFRS 18-style presentation from the same date.

Related files: `bookkeeping.md`, `analysis-ratios.md`, `audit-assurance.md`,
`valuation-finance.md`, `corporate-tax.md`.
