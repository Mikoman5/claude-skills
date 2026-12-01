# Bookkeeping: double entry, cash vs accrual, reconciliations, month-end, retention

Last checked: December 2026. How to keep a set of books that a tax agency, a lender or an
accountant will accept: double entry, the chart of accounts, cash vs accrual and who may use
each, recording everyday transactions, reconciliations, the month-end close, accruals and
depreciation, inventory methods and how long to keep records in Canada, the US, the UK and the
EU. Tax treatment is covered in the tax files; this file is about getting the records right.
Retention periods and method rules are legal rules: confirm them with the tax agency before
destroying anything or changing method.

## Double entry in plain words

Every transaction touches at least two accounts, and the total of the **debits** (left side)
always equals the total of the **credits** (right side). In bookkeeping the two words only name
the sides, with no sense of good or bad. What they do to a balance depends on the type of account:

| Account type | What it is | A debit... | A credit... | Normal balance |
|---|---|---|---|---|
| **Asset** | What the business owns or is owed (cash, receivables, equipment) | increases it | decreases it | Debit |
| **Expense** | Costs used up to earn revenue (rent, wages, supplies) | increases it | decreases it | Debit |
| **Owner draws / dividends** | Money taken out by owners | increases it | decreases it | Debit |
| **Liability** | What the business owes (payables, loans, sales tax collected) | decreases it | increases it | Credit |
| **Equity** | The owners' stake (capital put in, retained earnings) | decreases it | increases it | Credit |
| **Revenue** | Income earned from sales or services | decreases it | increases it | Credit |

Memory aid: **DEAD CLIC**: Debits increase Expenses, Assets, Draws; Credits increase
Liabilities, Income, Capital.

The accounting equation always holds: **Assets = Liabilities + Equity**. Revenue increases
equity, expenses decrease it; at year end they are closed into retained earnings (companies) or
the owner's capital account (sole proprietors).

## Chart of accounts

The **chart of accounts** is the numbered list of every account in the books. Keep it short
enough to use and detailed enough for your tax return and your decisions. A common numbering
pattern for a small service business:

| Range | Type | Example accounts |
|---|---|---|
| 1000-1999 | Assets | 1000 Bank operating, 1010 Savings, 1100 Accounts receivable, 1200 Inventory, 1300 Prepaid expenses, 1500 Equipment, 1510 Accumulated depreciation (a negative or "contra" asset) |
| 2000-2999 | Liabilities | 2000 Accounts payable, 2100 Credit card, 2200 GST/HST payable, 2210 QST payable (Quebec), 2300 Payroll deductions payable, 2400 Accrued liabilities, 2700 Bank loan |
| 3000-3999 | Equity | 3000 Share capital or Owner capital, 3100 Owner draws, 3900 Retained earnings |
| 4000-4999 | Revenue | 4000 Service revenue, 4100 Product sales, 4900 Other income |
| 5000-5999 | Cost of sales | 5000 Materials, 5100 Subcontractors, 5200 Direct labour |
| 6000-7999 | Operating expenses | 6000 Advertising, 6100 Insurance, 6200 Rent, 6300 Vehicle, 6400 Wages, 6410 Employer payroll taxes, 6500 Professional fees, 6600 Software, 6900 Depreciation |

Tips: map expense accounts to the lines of the tax form you file (CRA form T2125 for Canadian
sole proprietors, IRS Schedule C for US sole proprietors, the SA103 boxes in the UK). Don't
create an account for one transaction. Never post to "Miscellaneous" more than a small fraction
of expenses; auditors and tax agencies read it as unexplained.

## Cash basis vs accrual basis

- **Cash basis**: record revenue when money comes in and expenses when money goes out. Simple,
  matches the bank account, but can hide unpaid bills and uncollected sales.
- **Accrual basis**: record revenue when earned and expenses when incurred, whatever the payment
  date. Shows the true profit of a period. Required by every financial reporting framework (IFRS,
  ASPE, US GAAP, FRS 102) for financial statements.

Many small businesses keep cash-basis books day to day and have the accountant make accrual
adjustments at year end. What matters for tax is which method the law lets you use:

| Place | Who may use cash basis for tax (verify) |
|---|---|
| **Canada (federal and Quebec)** | Only **farming and fishing** businesses may elect the cash method (Income Tax Act s. 28). Everyone else, including sole proprietors and corporations, reports business income on the accrual basis. Professionals' old "billed basis" for work in progress was phased out after the 2017 federal budget. GST/HST and QST become payable when invoiced or paid, whichever comes first, so sales tax is effectively accrual too |
| **US (federal)** | Individuals, S corporations and partnerships with no C corporation partner can generally use cash. **C corporations and partnerships with a C corporation partner** may use cash only if they pass the **gross receipts test** of IRC s. 448(c): average annual gross receipts for the 3 prior years at or below **$31 million (2025) / $32 million (2026)** (inflation-adjusted yearly; IRS Rev. Proc. 2025-32). Tax shelters can never use cash. Small businesses under the same test may also skip formal inventory accounting (s. 471(c)) and the uniform capitalization rules (s. 263A). States usually follow the federal method |
| **UK** | From the **2024-25 tax year**, the **cash basis is the default** for self-employed people and partnerships of individuals, with no turnover limit to enter. You opt out (tick the box on the Self Assessment return) to use accruals. **Companies and LLPs can't use it**, and some trades are excluded (gov.uk lists them). Separately, the **VAT Cash Accounting Scheme** lets businesses with VAT taxable turnover up to **£1.35 million** account for VAT when paid; you must leave above **£1.6 million** |
| **EU** | Set nationally. Companies keep accrual books under the Accounting Directive (2013/34/EU) and national GAAP. Many countries let small sole traders use simplified cash records for tax (Germany's Einnahmenüberschussrechnung for those not required to keep double-entry books; France's micro-entreprise regime). Several member states offer optional cash accounting for VAT for small businesses. Check the national tax authority |

## Recording common transactions

| Transaction | Debit | Credit |
|---|---|---|
| Cash sale of a service with sales tax (Quebec example: $100 + GST $5 + QST $9.98) | Bank 114.98 | Service revenue 100; GST payable 5; QST payable 9.98 |
| Invoice a client on credit | Accounts receivable | Revenue; sales tax payable |
| Client pays the invoice | Bank | Accounts receivable |
| Buy supplies on credit, with recoverable sales tax | Supplies expense; GST/HST (or VAT) receivable or input tax credit | Accounts payable |
| Pay the supplier | Accounts payable | Bank |
| Buy equipment with a loan | Equipment | Bank loan |
| Loan payment (part interest, part principal) | Interest expense; Bank loan | Bank |
| Payroll: gross wages $1,000, $250 withheld, net pay $750 | Wages expense 1,000 | Payroll deductions payable 250; Bank 750 |
| Employer's share of payroll taxes (CPP/QPP, EI, QPIP; FICA; employer NICs) | Employer payroll tax expense | Payroll deductions payable |
| Remit payroll deductions to the agency | Payroll deductions payable | Bank |
| Owner takes money (sole proprietor or partner) | Owner draws | Bank |
| Owner puts money in | Bank | Owner capital |
| Remit sales tax for the period | Sales tax payable | Sales tax receivable (ITCs); Bank (difference) |

Two traps: **loan principal is not an expense** (only interest is), and **owner draws are not
wages or expenses** for a sole proprietor or partnership. A corporation pays its owner by salary
(through payroll) or dividends (from retained earnings), not draws. See `payroll.md` and
`sales-tax-vat.md`.

## Bank and credit card reconciliation, step by step

A **reconciliation** proves the books match the bank's records. Do it every month for every
bank, credit card, loan and payment processor account.

1. Get the statement for the period and the ledger (book) balance for the same end date.
2. Tick off every deposit and withdrawal that appears in both.
3. List items in the books but not on the statement: **outstanding cheques** and **deposits in
   transit**. These are timing differences.
4. List items on the statement but not in the books: bank fees, interest, automatic payments,
   NSF (returned) cheques, processor fees. **Record these in the books.**
5. Adjusted bank balance = statement balance + deposits in transit - outstanding cheques.
   Adjusted book balance = book balance + items the bank recorded that you hadn't - those it
   deducted that you hadn't. The two must be equal to the cent.
6. Investigate anything that won't match. Common causes: transposed digits (a difference
   divisible by 9 often signals one), a duplicate entry, a transaction in the wrong month.
7. Follow up items outstanding more than 60 to 90 days (stale cheques, missing deposits).
8. Save the reconciliation report, sign or initial it with the date, and lock the period.

Credit cards: same steps; each charge also needs a receipt and a business purpose. **Payment
processors** (card terminals, online checkouts) pay out net of fees: record the gross sale,
the fee as an expense and the net payout to the bank, or revenue will be understated.

## Month-end close checklist

1. All sales invoiced and all bills entered for the month.
2. Bank, credit card, loan and processor accounts reconciled.
3. Accounts receivable aged; overdue accounts followed up; bad debts written off with approval.
4. Accounts payable reviewed against supplier statements.
5. Payroll recorded and deductions remitted on time (late remittances carry penalties).
6. Sales tax accounts reconciled to the returns filed.
7. Accruals and prepayments posted (below).
8. Depreciation and amortization posted.
9. Inventory counted or adjusted (at least yearly; monthly for high-value stock).
10. Intercompany and shareholder loan accounts reconciled.
11. Review the balance sheet line by line: every balance should be explainable. Then the income
    statement against last month and budget (`budgeting-forecasting.md`).
12. Lock the period in the software so no one changes closed months.

## Accruals and prepayments

Under accrual accounting, adjust at month or year end so each period carries its own revenue
and costs:

| Adjustment | Example | Entry | Reverse when |
|---|---|---|---|
| **Accrued expense** (used, not yet billed) | December electricity billed in January | Dr Utilities expense / Cr Accrued liabilities | The bill arrives |
| **Prepaid expense** (paid, not yet used) | 12-month insurance paid in January, $1,200 | Dr Prepaid insurance 1,200 / Cr Bank; then monthly Dr Insurance expense 100 / Cr Prepaid insurance | Spread over the coverage period |
| **Accrued revenue** (earned, not yet invoiced) | Work done in March, invoiced in April | Dr Accrued receivable / Cr Revenue | Invoice issued |
| **Deferred revenue** (paid in advance, not yet earned) | Client prepays a 6-month contract | Dr Bank / Cr Deferred revenue; then monthly Dr Deferred revenue / Cr Revenue | As the service is delivered |

## Depreciation entries

**Depreciation** spreads the cost of a long-lived asset over its useful life. Entry: Dr
Depreciation expense / Cr Accumulated depreciation.

- **Straight-line**: (cost - residual value) / useful life. A $12,000 van, $2,000 residual,
  5-year life: $2,000 a year.
- **Declining balance**: a fixed % of the remaining net book value each year; front-loads the
  expense.
- **Units of production**: based on use (hours, kilometres).

Book depreciation and tax depreciation are separate: Canada uses **capital cost allowance
(CCA)** classes and rates, the US uses **MACRS** plus section 179 and bonus depreciation, the UK
uses **capital allowances** (including the annual investment allowance) and ignores accounting
depreciation for tax. Keep a fixed asset register (description, date, cost, method, life,
accumulated depreciation, disposal). See `corporate-tax.md` and `small-business.md`.

## Inventory methods

| Method | How it works | Allowed under |
|---|---|---|
| **Specific identification** | Track the actual cost of each unique item | All frameworks; required for items that aren't interchangeable (cars, custom jobs) |
| **FIFO** (first in, first out) | Oldest costs go to cost of sales first; ending stock carries recent costs | All frameworks and tax systems |
| **Weighted average** | Cost of sales and stock at the average cost of units available | All frameworks and tax systems |
| **LIFO** (last in, first out) | Newest costs go to cost of sales first | **US only** (IRC s. 472, with the **LIFO conformity rule**: if you use it for tax, you must use it in financial statements to owners and lenders; elected on IRS Form 970). **Prohibited** under IFRS (IAS 2), ASPE (Section 3031), FRS 102 and IFRS for SMEs, and not accepted for tax in Canada or the UK |

Inventory is carried at the **lower of cost and net realizable value** (IFRS, ASPE, FRS 102)
or, under US GAAP, lower of cost and net realizable value for FIFO and average cost and lower of
cost or market for LIFO and the retail method. Count physical stock at least once a year,
investigate shrinkage and write off obsolete items.

**Periodic vs perpetual**: periodic systems work out cost of sales at count time (opening stock
+ purchases - closing stock); perpetual systems update stock with each sale. Most modern
software is perpetual.

## How long to keep records

| Place | Rule (verify for your situation) |
|---|---|
| **Canada (CRA)** | **6 years from the end of the last tax year the records relate to**. Filed late: 6 years from the date you filed. Longer if you object or appeal, or if the CRA asks. You can apply for permission to destroy records early. Electronic records must be kept in electronic, readable form (CRA IC05-1) |
| **Quebec (Revenu Québec)** | 6 years from the end of the last year they relate to, same structure as the CRA; covers QST and Quebec payroll. Restaurants and bars must also keep records from the mandatory sales recording module (SRM) |
| **US (IRS)** | **3 years** generally (the normal audit window). **6 years** if income was underreported by more than 25% of gross income shown. **7 years** for a claim for a worthless security or bad debt. **Employment tax records: at least 4 years** after the tax is due or paid, whichever is later. **Indefinitely** if no return or a fraudulent return was filed. Property records: until the limitation period ends for the year you dispose of the asset. States, lenders and other laws may require longer |
| **UK (HMRC)** | **Sole traders and partners**: at least **5 years after the 31 January Self Assessment deadline** for that tax year (2025-26 records: until 31 January 2032). **Companies**: gov.uk guidance says **6 years from the end of the last company financial year** they relate to (Companies Act 2006 s. 388 sets a minimum of 3 years for private and 6 years for public companies, but tax rules can require longer). Payroll records: 3 years from the end of the tax year. VAT: see the VAT notice that applies to you |
| **Germany** | Books, inventories, annual financial statements: **10 years**. Accounting vouchers (Buchungsbelege, including invoices): **8 years** since 2025 (Fourth Bureaucracy Relief Act; banks, insurers and investment firms are treated differently) |
| **France** | Commercial code: accounting books and supporting documents **10 years**. Tax right of inspection generally **6 years** |
| **Other EU states** | Typically 5 to 10 years; check the national tax authority |

Rule of thumb that satisfies most places: **keep everything 7 years after the year it
relates to, longer for assets still owned, and permanently for incorporation documents, minute
books, share registers and property deeds.** Scans are accepted by the CRA, IRS and HMRC if
they are legible, complete and backed up; keep originals if the law of your country requires it.

## Software categories

No brand recommendation here; pick by category and fit:

| Category | Suits | Watch for |
|---|---|---|
| Spreadsheet | Very small, few transactions | No audit trail, easy to break formulas |
| Cloud accounting for small business | Most small businesses: bank feeds, invoicing, sales tax, receipt capture | Bank feed rules post wrong entries if no one reviews them |
| Desktop accounting | Businesses wanting local files | Backups, version support |
| Industry or practice management with accounting | Trades, clinics, law firms, property managers | Export quality to your accountant |
| ERP (enterprise resource planning) | Larger companies, multi-entity, inventory and manufacturing | Cost and implementation time |
| Add-ons | Payroll, receipt capture, expense claims, inventory, point of sale | Duplicate entries between systems |

Must-haves: an audit trail (who changed what, when), closing-date lock, sales tax reports that
match your returns (GST/HST and QST in Canada, VAT in the UK and EU), and export to your
accountant. In the UK, **Making Tax Digital** requires compatible software: for VAT, and for
Income Tax from **6 April 2026** for sole traders and landlords with qualifying income over
**£50,000** (over £30,000 from April 2027, over £20,000 from April 2028). Several EU countries
require structured e-invoicing (Germany: all businesses must be able to receive B2B e-invoices
since 2025; France: all businesses must receive them from 1 September 2026, large and mid-size
companies issue them from that date and SMEs from 1 September 2027) and standard audit files (France's FEC, others' SAF-T).

## Common bookkeeping errors

- Mixing personal and business spending in one account. Open a separate business account.
- Recording loan principal as an expense, or owner draws as wages.
- Posting the gross processor payout as revenue, or the net payout and losing the fee.
- Recording sales tax collected as revenue (it belongs to the government: a liability).
- Claiming input tax credits or VAT without a valid invoice.
- Expensing equipment that must be capitalized, or capitalizing repairs.
- Skipping reconciliations, then finding months of errors at year end.
- Letting uncategorized or "ask my accountant" transactions pile up.
- Duplicates from bank feeds plus manual entries.
- Changing closed periods after returns are filed.
- No receipts for credit card charges; no business purpose for meals and travel.
- Not recording cash sales. **Unrecorded cash revenue is tax evasion**, with penalties and
  possible prosecution in every country covered here.

Related files: `financial-statements.md`, `payroll.md`, `sales-tax-vat.md`,
`small-business.md`, `audit-assurance.md`, `documents-photos.md`.
