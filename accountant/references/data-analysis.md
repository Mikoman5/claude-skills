# Analysing financial data, and the finance calculator

Last checked: December 2026. How to work with exports (bank and card statements, general ledgers,
trial balances, sales reports) and the calculator script.

## The finance calculator

`scripts/fin_calc.py`, standard library only:

```
python scripts/fin_calc.py amort 500000 5 25 --canadian          # Canadian mortgage
python scripts/fin_calc.py amort 300000 6 30 --extra 200          # US-style loan, extra payment
python scripts/fin_calc.py amort 25000 7.9 5 --per-year 26        # bi-weekly car loan
python scripts/fin_calc.py npv 8 -100000 30000 35000 40000 45000
python scripts/fin_calc.py irr -100000 30000 35000 40000 45000
python scripts/fin_calc.py grow 10000 6 20 --contribution 500     # savings with monthly deposits
python scripts/fin_calc.py breakeven 120000 80 30
python scripts/fin_calc.py margin --margin 30                     # or --markup 25
```

- **Canadian fixed-rate mortgages** quote rates compounded semi-annually; use `--canadian`. Using
  monthly compounding for a Canadian mortgage overstates the payment slightly.
- Add `--schedule` to `amort` for every payment.
- `grow` is before tax, fees and inflation: say so in the answer.
- Show the inputs you used next to the result, so the person can rerun it with their own.

## Working with an export

1. **Look before you calculate**: the columns, the date range, the currency, whether amounts are
   signed or in separate debit and credit columns, and whether totals rows are mixed in.
2. **Clean**: one date format, numbers as numbers (watch `1 234,56` vs `1,234.56`), split
   combined columns, remove duplicates (an export of overlapping months doubles transactions).
3. **Check it ties**: opening balance plus transactions equals closing balance; a trial balance
   has debits equal to credits; the totals match the statements.
4. **Then analyse.**

## Useful analyses

| Question | How |
|---|---|
| Where does the money go? | group by category or payee, by month; top 10 payees; recurring charges |
| Is the business profitable, and where? | revenue and gross margin by product, client or month (`cost-management.md`) |
| Cash crunch coming? | a 13-week forecast from the last 3 to 6 months of receipts and payments (`budgeting-forecasting.md`) |
| Are the books right? | reconcile to bank, look for uncategorised or suspense balances, negative inventory, credit balances in receivables, unexplained round-number entries |
| Who owes us and for how long? | an accounts receivable aging (current, 30, 60, 90+ days) and days sales outstanding |
| What changed this year? | a side-by-side of this year and last year, with the change in amount and percent, largest first |
| Anything unusual? | duplicate payments (same amount and payee within days), payments to new payees, weekend or after-hours entries, amounts just under approval limits |

**Benford's law** (the expected frequency of first digits in many natural data sets) can flag
data worth a closer look in large sets of transactions, but it proves nothing on its own and
doesn't apply to data with built-in limits (prices, fixed fees).

## Presenting results

- Lead with the **three findings that matter**, worst first, each with the number and what to do.
- A short table, sorted by what matters (largest change, lowest margin).
- Charts that help: revenue and profit by month (line), expenses by category (bar), receivables by
  age (bar), cash balance forecast (line).
- Say what the data can't show (a cash-basis export doesn't show what's owed; a bank export
  doesn't show cash sales).

## Privacy

Bank and ledger exports contain names, account numbers and sometimes health or personal data.
Work only with what the person shared for the purpose, and suggest removing account numbers and
personal details from columns that aren't needed.
