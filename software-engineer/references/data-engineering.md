# Data engineering

Last checked: December 2026. Moving, cleaning, joining and reporting on data without losing or
corrupting it: choosing pandas, polars, DuckDB or plain SQL; analytical SQL (window functions,
CTEs, NULL traps); ETL and ELT with idempotent loads; data quality checks; the CSV and Excel import
traps that eat leading zeros and accents; deduplication and record linkage; and reports people can
trust. Code was run with pandas 3.1, polars 2.2, DuckDB 2.0 and SQLite 3.45 (window-function SQL
shown is also valid PostgreSQL). For schema design and indexes see `databases-postgres.md`; for
statistics see `math.md`.

## Pick the tool

| Need | Use | Because | Watch out for |
|---|---|---|---|
| Data already in PostgreSQL, answer a question or build a report | SQL in the database | no transfer, indexes, one source of truth | heavy analytics on the primary can slow the app; use a replica or off-hours |
| Files (CSV, Parquet, Excel) up to tens of GB on one machine, SQL-minded | DuckDB | in-process, fast, reads files directly, SQL | it's not a server for many concurrent writers |
| DataFrame work, fast, larger than comfortable for pandas | polars | multi-threaded, lazy query optimiser, strict types | API differs from pandas; 2.0 changed defaults (below) |
| Ecosystem fit (scikit-learn, plotting, notebooks, existing code) | pandas | everything integrates with it | memory use several times the file size; 3.0 changed defaults (below) |
| Repeatable transformations with tests in a warehouse | dbt (SQL models + tests) | versioned, documented, testable SQL | one more tool; overkill for a single database and a few reports |
| Scheduled pipelines with dependencies and retries | a scheduler (cron, the app's job runner, Airflow, Dagster, Prefect) | visibility and retries | start with the simplest one that alerts on failure |

### pandas 3.0 (released January 2026): what changed

- Strings default to the new `str` dtype instead of `object` (backed by PyArrow when installed,
  otherwise NumPy objects). Code that checks `dtype == object` breaks; missing values in it are
  `NaN`.
- **Copy-on-Write is always on.** Chained assignment never modifies the original and now warns
  with `ChainedAssignmentError`:

```python
d[d["a"] > 1]["b"] = 9          # does nothing to d (pandas 3)
d.loc[d["a"] > 1, "b"] = 9      # the correct form
```

  `SettingWithCopyWarning` is gone, and the defensive `.copy()` calls written to silence it can go.
- Parsed datetimes default to microsecond resolution (`datetime64[us]`), so `astype("int64")`
  gives numbers 1,000 times smaller than before.
- Offset aliases `M`, `Q`, `Y` (and `BM` and others) are removed: use `ME`, `QE`, `YE`.
  `pd.offsets.Day` is now a calendar day across DST.
- Needs Python 3.11+; `pytz` is no longer required (time zones default to `zoneinfo`).
- The pandas team recommends upgrading to 2.3 first and clearing deprecation warnings.

### polars 2.0: what changed

- `LazyFrame.collect()` now defaults to the **streaming engine, which doesn't guarantee row
  order**. Sort explicitly or pass `maintain_order` where order matters.
- Removed: `group_by(...).count()` (use `pl.len()`), `melt` (use `unpivot`), `with_row_count`
  (use `with_row_index`), `join(how="outer")` (use `"full"`).
- Casting a string column straight to `Date` or `Datetime` raises: use `str.to_date()` /
  `str.strptime()`.
- `pl.concat(how="horizontal")` requires equal heights. Readers no longer rewind file-like
  objects: `buf.seek(0)` after writing to a `BytesIO`.

```python
import polars as pl

out = (
    orders.lazy()
    .sort("customer", "day")
    .with_columns(
        pl.col("amount").cum_sum().over("customer").alias("running_total"),
        (pl.col("day") - pl.col("day").shift(1).over("customer")).dt.total_days().alias("days_since_prev"),
    )
    .collect()
)
summary = orders.group_by("customer").agg(pl.len().alias("n"), pl.col("amount").sum())
```

## SQL for analytics

### Window functions and CTEs

Window functions compute over related rows without collapsing them (unlike `GROUP BY`).

```sql
WITH ranked AS (
  SELECT customer_id, visited_on, amount,
         row_number() OVER (PARTITION BY customer_id ORDER BY visited_on DESC) AS rn,
         sum(amount)  OVER (PARTITION BY customer_id ORDER BY visited_on
                            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total,
         lag(visited_on) OVER (PARTITION BY customer_id ORDER BY visited_on) AS prev_visit
  FROM visits
)
SELECT * FROM ranked WHERE rn = 1;          -- latest visit per customer
```

- **Latest row per group:** `row_number()` in a CTE then `rn = 1` works everywhere. PostgreSQL
  also has `SELECT DISTINCT ON (customer_id) ... ORDER BY customer_id, visited_on DESC`. Add a
  tiebreaker column to the `ORDER BY`, or ties pick a random row.
- **The default frame trap.** With `ORDER BY` and no frame clause, the frame is
  `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, which includes **all rows tied** on the
  order key. Two visits on the same day both show the day's combined running total (22 and 22
  instead of 15 and 22). Write `ROWS BETWEEN ...` for a true row-by-row running sum.
- `rank()` leaves gaps after ties, `dense_rank()` doesn't, `row_number()` breaks ties arbitrarily.
- `lag`/`lead` for "days since the previous visit", churn gaps and period-over-period change.
- **CTEs** make queries readable. In PostgreSQL 12+ a CTE referenced once is inlined into the
  main query; `MATERIALIZED` forces it to be computed once (sometimes faster, sometimes much
  slower). Check with `EXPLAIN ANALYZE`.

### NULL and arithmetic traps

| Expression | Result | Why |
|---|---|---|
| `count(*)` vs `count(col)` | all rows vs non-NULL values | 6 rows, 5 amounts: `avg(amount)` divides by 5, not 6 |
| `WHERE crew <> 'A'` | drops rows where crew is NULL | NULL compared to anything is unknown; use `IS DISTINCT FROM` |
| `WHERE x NOT IN (SELECT y ...)` | **no rows at all** if any y is NULL | use `NOT EXISTS` |
| `sum(col)` over zero rows | NULL, not 0 | `coalesce(sum(col), 0)` |
| `1 / 2` | 0 | integer division; cast: `1::numeric / 2` |
| `count(*) FILTER (WHERE status = 'done')` | conditional count | clearer than `sum(CASE ...)` (PostgreSQL, SQLite; not MySQL) |
| `GROUP BY` on a nullable column | NULLs form one group | pandas `groupby` **drops** NaN keys by default (`dropna=False` keeps them) |

### Time in reports

- Bucket in the business's time zone: `date_trunc('day', created_at AT TIME ZONE 'America/Toronto')`.
  With the server in UTC, evening sales otherwise land on tomorrow. See `math.md`.
- **Fill gaps**: a day with no bookings is missing from `GROUP BY`, and a chart silently connects
  across it. Join to `generate_series(start, end, interval '1 day')`.
- Use half-open ranges: `created_at >= '2026-11-01' AND created_at < '2026-12-01'`. `BETWEEN`
  with a date and a timestamp drops most of the last day.

## ETL, ELT and loads that can run twice

**ETL** transforms before loading; **ELT** loads raw data first and transforms with SQL inside the
database. ELT is the usual modern choice: the raw copy lets you re-run transformations when a rule
changes. Either way, the pipeline must be safe to re-run.

- **Idempotent loads.** Re-running a job must not duplicate data. Upsert on a natural or source
  key: `INSERT ... ON CONFLICT (source, source_id) DO UPDATE SET ...`. Or load into a staging table
  and swap or merge in one transaction.
- **Incremental loads with a watermark:** fetch rows where `updated_at > last_watermark - overlap`
  (a few minutes of overlap catches late commits and clock skew), upsert, then advance the
  watermark only after the load commits. Hard deletes at the source don't show up in an
  `updated_at` scan; use soft deletes, change data capture or a periodic full reconciliation.
- **Keep the raw input** (file or API response) with a load ID and timestamp. Debugging and
  backfills need it. **It holds personal data:** apply the same access control and retention as the
  main database.
- **Backfills** use the same code path as daily runs, parameterised by date range, in batches.
- **Fail loudly.** A job that silently loads zero rows is worse than one that crashes. Alert on
  failures and on suspicious row counts (see `devops-infrastructure.md`).
- **Batch writes.** Row-by-row inserts over a network are slow; use `COPY` (PostgreSQL, via
  psycopg `copy`) or multi-row inserts in chunks of a few thousand.
- **Tenancy.** In a multi-tenant app every extract and load names the tenant explicitly; an import
  that relies on a column default for `tenant_id` writes into the wrong tenant (see
  `databases-postgres.md` and `security.md`).

## Data quality checks

Run checks as part of the pipeline and fail or quarantine on violation. Tools exist (dbt tests,
Great Expectations, Soda, pandera); plain SQL assertions work too.

| Check | Example |
|---|---|
| Row count within expected range | today's import is within ±30 % of the 7-day average |
| Uniqueness | no two customers with the same `(tenant_id, email)` |
| Not null | every visit has a customer and a date |
| Referential integrity | every visit's `customer_id` exists |
| Valid values and ranges | status in the known set; amount ≥ 0; latitude between −90 and 90 |
| Freshness | the newest row is less than 26 hours old |
| Reconciliation | the sum of imported invoice totals equals the source system's total |
| Distribution | share of NULL postcodes didn't jump from 2 % to 40 % |

Prefer database constraints (`NOT NULL`, `UNIQUE`, `CHECK`, foreign keys) for anything that must
always hold: checks find bad data, constraints prevent it.

## CSV and Excel import traps

Files from spreadsheets and other systems are the most common source of corrupted data. Read every
column as text first, inspect, then convert deliberately.

| Trap | Symptom | Fix |
|---|---|---|
| **Encoding** | `UnicodeDecodeError`, or "CafÃ©" instead of "Café" (UTF-8 bytes read as Windows-1252, called mojibake) | Excel on Windows often saves CSV as cp1252; newer versions offer "CSV UTF-8" with a BOM. Try `utf-8-sig` (strips the BOM), then `cp1252`. Repair mojibake with `s.encode("cp1252").decode("utf-8")` or the `ftfy` library |
| **BOM** | first column name is `﻿code`, so `df["code"]` fails | `encoding="utf-8-sig"` |
| **Delimiter** | one column containing semicolons | French and other locales export `;` because `,` is the decimal mark |
| **Decimal comma and thousands separator** | "1 234,50" read as text or as 1 | `decimal=","` and the right `thousands`; French-Canadian formatting uses a no-break space (U+00A0) or narrow no-break space (U+202F), not a normal space |
| **Leading zeros** | product code "00123" becomes 123; postal and phone codes damaged | `dtype={"code": "string"}` (pandas), `schema_overrides` (polars), `types={...: 'VARCHAR'}` (DuckDB) |
| **Long numbers** | IDs over 15 digits shown as 1.23457E+15 and the last digits lost | Excel keeps 15 significant digits: once saved, the data is gone. Get a new export with the column formatted as text |
| **Ambiguous dates** | 03/04/2026 is 3 April or 4 March | always pass an explicit format (`format="%d/%m/%Y"`); reject rows that don't parse instead of guessing |
| **Excel serial dates** | 45000 instead of a date | 1900 date system: origin 1899-12-30, correct from 1 March 1900 on (Excel wrongly treats 1900 as a leap year). Mac files may use the 1904 system. 45000 is 2023-03-15 |
| **Auto-conversion on open** | "MARCH1" became a date, "1-2" became 2 January, "+1 514..." became a formula | don't open-and-save in Excel before import; import the original |
| **Money as float** | 0.1 + 0.2 sums off by a cent | parse to `Decimal` or `DECIMAL(12,2)`, not float (see `math.md`) |
| **Whitespace and invisible characters** | "Smith " ≠ "Smith"; non-breaking spaces; zero-width characters | strip and normalise (`unicodedata.normalize("NFC", s)`) on the way in |
| **Headers** | duplicate names, merged cells, two header rows, notes in row 1 | validate the header row against the expected list and fail with a clear message |
| **Quoted newlines** | addresses split across rows by a naive line reader | use a real CSV parser, never `line.split(",")` |

A French-Canadian export read correctly in pandas 3:

```python
import io, pandas as pd

df = pd.read_csv(io.BytesIO(raw), sep=";", encoding="cp1252",
                 decimal=",", thousands=" ", dtype={"code": "string"})
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")
# code "00123" kept, montant 1234.5, date datetime64[us]
```

For money columns, read them as strings and convert to `Decimal`, or in DuckDB declare the type:
`read_csv('f.csv', delim=';', decimal_separator=',', types={'montant': 'DECIMAL(12,2)'})`.
DuckDB reads UTF-8, UTF-16 and Latin-1 directly; other encodings such as cp1252 need an extension
or a re-encode first (check the DuckDB CSV docs).

**Exporting: CSV injection (a security issue).** A cell starting with `=`, `+`, `-`, `@`, tab or
carriage return can run as a formula when the file is opened in a spreadsheet, which can leak data
or trigger commands. When exporting user-entered text, prefix such cells with a single quote (the
OWASP recommendation) and quote every field. Write CSV for Excel users as `utf-8-sig` so accents
survive.

## Deduplication and record linkage

Duplicates arrive from imports, web forms and staff typing. Matching people and addresses is
fuzzy, so treat it as scoring plus review, never silent deletion.

1. **Normalise a matching copy** (keep the original): case-fold, trim, collapse spaces, strip
   accents for comparison only, phone numbers to E.164 with the `phonenumbers` library, emails
   lowercased (don't apply Gmail dot rules to all domains), postal codes uppercased without the
   space, street types standardised ("Avenue" vs "av.").
2. **Block** to avoid comparing every pair (n² gets large fast: 50,000 records is 1.25 billion
   pairs): only compare records sharing a postal code, phone, email or the first letters of a
   name.
3. **Score** pairs: exact matches on strong keys (email, phone), similarity on names and
   addresses (Jaro-Winkler, token-set ratio, PostgreSQL `pg_trgm` similarity). Libraries such as
   Splink, recordlinkage and dedupe implement probabilistic matching.
4. **Threshold in three bands:** auto-merge above a high score, ignore below a low one, send the
   middle to a human review queue. Measure precision on a hand-labelled sample before turning on
   auto-merge.
5. **Cluster** matched pairs into groups with union-find (see `algorithms-data-structures.md`);
   watch for chains (A~B, B~C but A and C clearly different people, such as family members at one
   address).
6. **Merge with survivorship rules** (which phone, which address wins: most recent, most complete,
   or source priority), repoint all child rows (visits, invoices, notes) in one transaction, and
   keep a merge log so a wrong merge can be undone. **Never hard-delete the losing record first.**

Prevent new duplicates at entry: search-before-create in the UI, a unique index on normalised
email or phone within a tenant, and idempotency keys on form submissions.

## Reporting people can trust

- **Define each metric once** in a SQL view, dbt model or a single function, with a written
  definition: does "revenue" include tax, tips, refunds, cancelled visits? Two screens computing
  it differently destroy trust in both.
- **State the time zone, the date range and the as-of time** on every report. Late-arriving data
  changes last week's numbers; say when it's final.
- **Reconcile** with an independent source (bank deposits, the payment processor, the accounting
  system) and investigate any gap, even a small one; small gaps hide systematic bugs.
- **Rounding:** the sum of rounded line items differs from the rounded sum. Round once, at the
  end, and use the same rule as invoices.
- **Percentages need their denominators:** "conversion up 50 %" from 2 to 3 bookings is noise.
  Show counts next to rates.
- **Medians and percentiles** for skewed measures (job duration, ticket value); see `math.md`.
- **Performance:** pre-aggregate heavy reports into summary tables or materialized views refreshed
  on a schedule (`REFRESH MATERIALIZED VIEW CONCURRENTLY` needs a unique index); index the filter
  and join columns; never run an unbounded export on the primary during business hours.
- **Tenant isolation:** every report query is filtered by tenant, ideally enforced by row-level
  security, and exports are tested by checking a second tenant sees none of the first tenant's
  rows (see `security.md`).
- **Test reports** with small fixed datasets whose answers you computed by hand, including
  NULLs, ties, empty periods and DST days (see `testing.md`).
