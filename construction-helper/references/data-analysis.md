# Analysing job numbers

Last checked: November 2026. Most construction companies have the data to find where they make
and lose money; it's sitting in invoices, timesheets and supplier bills. This file covers the
job-profit script, the numbers worth tracking and how to read them.

## The job-profit script

`scripts/job_costs.py` reads a CSV (exported from a spreadsheet, QuickBooks, Sage, Jobber,
Buildertrend or any accounting tool) with one row per job, and reports margin by job, by type,
by client and by job size, the cost mix, estimate-versus-actual and profit per labour hour.

```
python scripts/job_costs.py jobs.csv [more.csv ...] [--target-margin 20] [--json]
```

**Columns** it recognises (English or French, any order, extra columns ignored):

| Field | Examples of headers it understands | Required |
|---|---|---|
| Job | job, job #, project, projet, chantier | yes (or it uses the line number) |
| Revenue | contract amount, billed, invoiced, revenue, montant facturé, contrat | yes |
| Total cost | total cost, actual cost, coût total, coût réel | this or the cost parts |
| Cost parts | labour/labor, materials, subcontractors, equipment/rental, other; main-d'œuvre, matériaux, sous-traitants, équipement, autres | optional |
| Estimated cost | estimated cost, budget, coût estimé | optional, enables estimate vs actual |
| Client, Type | client, customer; type, job type, category, type de travaux | optional, enables groupings |
| Hours | labour hours, heures | optional, enables profit per hour |

It reads `$1,234.56`, `1 234,56 $`, `(500)` for negatives, commas or semicolons as separators.
It flags lines it skipped and totals that don't match their parts. **Revenue should be what was
billed for the job including change orders, before sales tax**; costs should be the job's direct
costs (not overhead).

If the person can't export a CSV, ask them to paste a table, or build one together: job, client,
type, billed, labour, materials, subs, other, hours. Ten to twenty finished jobs already show
patterns.

## Reading the results

Give **the three findings that matter most**, worst first, with the number, then what to do.
Typical findings and what they usually mean:

| Finding | Usually means | What to do |
|---|---|---|
| Small jobs (repairs, service calls) at low or negative margin | travel, setup, quoting time and small purchases aren't covered | a minimum charge or trip fee, a higher rate for small jobs, or stop taking them |
| One job type consistently below target | the estimating template or productivity rates for that type are wrong, or the market won't pay | rebuild the rates from actual hours; raise prices; or drop the type |
| Estimates consistently under actual cost (positive average overrun) | systematic under-estimating: missing items, optimistic hours, no contingency | compare the worst jobs line by line; add the missing lines to the template |
| Labour share of cost much higher than estimated | slow productivity, rework, poor scheduling, or hours not priced at burdened cost | check callbacks and rework; price labour at burdened cost (`pricing.md`) |
| A client with several low-margin jobs | scope creep, unbilled extras, slow decisions | change-order discipline (`contracts-clients.md`) or a different price for that client |
| Gross margin fine but the company still short of cash | overhead too high for the volume, slow collections, or underbilling | overhead ratio, DSO and WIP (`accounting-finance.md`) |
| Profit per labour hour below the burdened cost of an hour of overhead | each hour worked doesn't pay for the company | raise rates; the break-even maths in `accounting-finance.md` |

**Gross margin vs net profit.** The script shows gross margin (revenue minus direct job costs).
The company still pays overhead (office, vehicles, insurance, owner's salary, marketing) out of
that. A residential renovation company commonly needs gross margins well above its overhead
ratio to make a net profit; work out the actual break-even from their overhead
(`accounting-finance.md`), don't assume an industry number.

## The numbers worth tracking

| KPI | Formula | Why |
|---|---|---|
| Gross margin by job | (revenue − direct cost) ÷ revenue | the core health check |
| Estimate accuracy | (actual cost − estimated cost) ÷ estimated cost | shows if estimating is biased |
| Labour productivity | actual hours ÷ estimated hours, by task or job type | the biggest swing in most trades |
| Overhead ratio | overhead ÷ revenue | sets the minimum margin |
| Backlog | signed work not yet done, in dollars and in weeks of crew time | how far ahead the company is booked |
| Win rate | jobs won ÷ quotes sent (by count and by value) | low: price or follow-up; very high: probably too cheap |
| Days sales outstanding (DSO) | receivables ÷ revenue × days in the period | how fast clients pay |
| Change orders billed | change order value ÷ original contract | unbilled extras hide here |
| Callbacks and rework | number, hours and cost of return visits | quality and profit leak |
| Revenue per employee, profit per labour hour | totals ÷ headcount or hours | comparing growth and efficiency over time |

## Doing it well

- **Compare like with like**: group by job type and size; a $900 repair and a $90,000 addition
  don't belong in one average.
- **Use finished jobs** for margins. Jobs in progress need a WIP view (`accounting-finance.md`).
- **Look for the pattern, then the worst examples**, then fix the estimating template or the
  pricing, not just that one job.
- **Track monthly**: margins and DSO trending down are the early warning before cash runs out.
- **Charts that help**: margin by job type (bar), estimate vs actual by job (scatter), monthly
  revenue and gross profit (line), receivables by age (bar).
- **Don't overread small samples**: three jobs of a type is a hint, not a conclusion.
