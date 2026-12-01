# Maths for engineers

Last checked: December 2026. The maths that shows up in real code and the mistakes it causes:
counting and probability (collisions, retries, A/B tests), statistics you can defend, linear
algebra and calculus for ML, number theory for programmers, floating point, money, dates and time
zones, and distances on the Earth. Worked numbers were computed in Python 3.11 and checked. For
algorithm costs see `algorithms-data-structures.md`; for ML metrics see `machine-learning.md`.

## Counting and combinatorics

| Question | Formula | Python |
|---|---|---|
| Orderings of n items | n! | `math.factorial(n)` |
| Ordered picks of k from n | n!/(n−k)! | `math.perm(n, k)` (10, 3 gives 720) |
| Unordered picks of k from n | C(n, k) = n!/(k!(n−k)!) | `math.comb(n, k)` (52, 5 gives 2,598,960) |
| Subsets of n items | 2^n | 30 items is over a billion: brute force over subsets stops around n = 25 |
| Ways to split n identical items into k groups | C(n+k−1, k−1) (stars and bars) | 10 hours over 3 days: 66 ways |
| Count of A or B | \|A\| + \|B\| − \|A and B\| (inclusion-exclusion) | |

Use counting to size a search space before you write the search. If the count is astronomical, you
need structure (see `algorithm-design.md`), not a faster loop.

## Probability and expectation

- **Linearity of expectation** works even when events are dependent: the expected number of
  no-shows among 40 bookings each with a 5 % no-show rate is 2, whatever the correlation.
- **Independence is an assumption, usually wrong in production.** Three retries that each fail
  10 % of the time fail together 0.1 % of the time only if failures are independent. When the
  cause is an outage, all three fail. The same goes for "two replicas, so 99.9999 %".
- **Availability:** components in series multiply (99.9 % × 99.9 % = 99.8 %). 99.9 % a year is
  8.76 hours down; 99.99 % is about 53 minutes.
- **Coupon collector:** to see all n equally likely items you need exactly n·H_n draws in
  expectation (H_n = 1 + 1/2 + … + 1/n, about n ln n + 0.577n): after k distinct items, the wait
  for a new one is geometric with mean n/(n−k); sum by linearity. n = 6 (a die) gives 14.7. For n = 50, about 225.
- **Base rates (Bayes):** a fraud check that catches 99 % of fraud and flags 1 % of honest orders,
  with fraud in 0.1 % of orders: only about 9 % of flagged orders are fraud
  (0.001·0.99 / (0.001·0.99 + 0.999·0.01)). Rare events produce mostly false alarms. Say this
  before anyone builds an alert that pages on every flag.

### The birthday problem: collisions come early

With N equally likely values and k draws, P(any collision) ≈ 1 − e^(−k(k−1)/(2N)). The 50 % point is
at about 1.1774·√N.

| Case | Result |
|---|---|
| 23 people, 365 birthdays | 50.7 % share a birthday |
| 1,000 random 6-digit codes (N = 10^6) | 39 % chance at least two match |
| Random 32-bit IDs | 50 % chance of a collision after about 77,000 IDs |
| 10^9 UUIDv4 (122 random bits) | effectively zero |

So: never use short random codes as unique keys without a uniqueness constraint and a retry on
conflict. Use the database sequence or a UUID for identity; short codes are for humans and need a
unique index. See `databases-postgres.md`.

## Statistics engineers actually need

- **Mean vs median.** Revenue per customer, job duration and latency are skewed: a few large values
  drag the mean. Report the median and percentiles (p50, p95, p99). **Never average percentiles**
  across servers or days; merge the raw data or histograms.
- **Standard error of a mean** is σ/√n: quadrupling the sample halves the error.
- **Confidence intervals for a rate.** The textbook p ± 1.96·√(p(1−p)/n) (the Wald interval) is
  wrong for small n or rates near 0 or 1: for 0 successes out of 20 it gives 0 to 0. Use the
  **Wilson interval**: 0/20 gives 0 % to 16.1 %; 9/10 gives 59.6 % to 98.2 %.
- **Rule of three:** zero events in n trials means the 95 % upper bound is about 3/n (exact for
  n = 20: 13.9 % versus 3/20 = 15 %). "No complaints from 20 customers" does not mean "under 1 %".
- **Bootstrap** (resample your data with replacement, recompute the statistic thousands of times,
  take the 2.5th and 97.5th percentiles) gives an interval for medians, ratios and anything
  awkward. It still needs independent observations.
- **Regression to the mean:** the worst-performing crew this month will probably look better next
  month with no intervention. Compare with a control.
- **Simpson's paradox:** a trend in every subgroup can reverse when groups are pooled (crew A beats
  B on both small and large homes but loses overall because A gets more large homes). Segment
  before concluding.
- **Correlation from observational data** is not causation; customers who get reminder texts may
  cancel less because the reminder goes to engaged customers.

### A/B tests

Two-sided test at significance α = 0.05 with 80 % power (z values 1.960 and 0.842). Sample size
per group for two proportions p1, p2:

n = (z_(1−α/2)·√(2·p̄(1−p̄)) + z_(1−β)·√(p1(1−p1) + p2(1−p2)))² / (p1 − p2)², with p̄ = (p1 + p2)/2.

| Baseline | Detect | Per group |
|---|---|---|
| 10 % | 12 % (2 points, 20 % relative) | 3,841 (rule of thumb 16·p̄(1−p̄)/δ² gives 3,916) |
| 3 % | 3.3 % (10 % relative) | 53,211 |

```python
import math
from statistics import NormalDist

def n_per_group(p1, p2, alpha=0.05, power=0.80):
    z = NormalDist().inv_cdf
    za, zb, pbar = z(1 - alpha / 2), z(power), (p1 + p2) / 2
    num = (za * math.sqrt(2 * pbar * (1 - pbar))
           + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p1 - p2) ** 2)      # n_per_group(0.10, 0.12) -> 3841
```

Consequences for small businesses: with a few hundred visitors a week, only large effects are
detectable. Say so instead of running an underpowered test.

Analysis: 200/2,000 converted in A, 250/2,000 in B gives z = 2.50, two-sided p = 0.012 with a
pooled two-proportion z-test. Traps:

- **Peeking.** Checking daily and stopping at the first p < 0.05 inflates false positives far above
  5 %. Fix the sample size in advance, or use a sequential method designed for it.
- **Many metrics or variants:** test 20 things and one will be "significant" by chance. Name one
  primary metric before starting; correct for multiple comparisons (Bonferroni: α/k) if needed.
- **Unit of randomisation** must match the unit of analysis: randomise by user, not page view, or
  observations aren't independent.
- **Sample ratio mismatch:** if a 50/50 split arrives as 52/48 on large numbers, the assignment is
  broken (bots, caching, redirects). Stop and fix before reading results.
- **Novelty effects** fade; run whole weeks to cover weekday patterns.

## Linear algebra in practice

- **Shapes first.** (m×n)·(n×p) gives m×p. Write shapes in comments on ML code.
- **NumPy broadcasting trap:** an array of shape (3,) minus one of shape (3, 1) silently gives a
  3×3 matrix. Assert shapes in data pipelines.
- **Never invert a matrix to solve Ax = b.** Use `np.linalg.solve` (square) or `np.linalg.lstsq`
  (least squares); they are faster and more accurate.
- **Condition number** (`np.linalg.cond`) says how much input error is amplified. [[1, 1],
  [1, 1.0001]] has a condition number of about 40,000: a change in the fourth decimal of the input
  moves the answer completely. Near-duplicate features in a regression cause exactly this.
- **Dot product and cosine similarity:** cos θ = a·b / (|a||b|). Normalise embeddings once, then
  cosine is a plain dot product (see `ai-agents-rag.md`).
- **SVD and PCA:** compress features, find the main directions of variation, denoise. Scale
  features first or the largest-unit column dominates.

## Calculus for optimisation and ML

- **Derivative** = slope; **gradient** = vector of partial derivatives, pointing uphill. Gradient
  descent steps against it: x ← x − η·∇f(x), with learning rate η.
- **Chain rule** is backpropagation: the derivative of a composition multiplies local derivatives.
  Frameworks do it for you (autograd); you still choose the loss and the learning rate.
- **Convex** functions have one minimum, so local equals global (linear and logistic regression).
  Neural networks are not convex; results depend on initialisation and seed.
- **Check a gradient numerically** with the central difference (f(x+h) − f(x−h)) / 2h, which has
  error O(h²); the forward difference has error O(h). For f(x) = x³ at x = 2 with h = 1e−5, central
  gives 12.0000000002, forward 12.00006. Too small an h amplifies rounding error.
- **Newton's method** uses curvature for fast convergence near the answer and can diverge far from
  it. `scipy.optimize` has robust versions; don't hand-roll.

## Number theory for programmers

- **Division and remainder differ by language.** Python: `-7 // 2 == -4`, `-7 % 2 == 1` (floor,
  result takes the divisor's sign). C, C++, Java, JavaScript, Go, Rust and `math.fmod`: `-7 / 2`
  is −3 and the remainder is −1 (truncation). Weekday or slot arithmetic with negative offsets
  breaks when ported; normalise with `((a % m) + m) % m` in truncating languages.
- **Cycles are modular arithmetic.** Weekday = (start weekday + days) mod 7. "Every 2 weeks from
  the anchor date": `(days_since_anchor // 7) % 2 == 0`. Two cycles (every 2 weeks and every 3
  weeks) coincide every lcm(2, 3) = 6 weeks (`math.lcm`, Python 3.9+).
- **Modular exponentiation and inverse:** `pow(a, e, m)` is fast for huge e; `pow(a, -1, m)`
  (Python 3.8+) gives the inverse when gcd(a, m) = 1.
- **Overflow:** Python integers are unbounded; C, Java, Go and Rust wrap or panic at 2^31 or 2^63.
  JavaScript numbers are doubles: integers are exact only up to 2^53 − 1
  (`Number.MAX_SAFE_INTEGER`), so 64-bit IDs from an API must travel as strings in JSON or the
  last digits change. Python's `float(9007199254740993)` prints 9007199254740992.0.
- **Check digits:** the Luhn algorithm validates card numbers, Canadian SINs and many IDs against
  typos (it is not security).
- **Primes:** sieve of Eratosthenes up to n in O(n log log n). For cryptography use a library,
  never your own primes or random numbers (`secrets`, not `random`).

## Floating point

IEEE 754 doubles have a 53-bit significand: about 15 to 17 significant decimal digits, and
integers exact up to 2^53.

| Trap | Example | Fix |
|---|---|---|
| Decimal fractions aren't exact | `0.1 + 0.2 == 0.3` is False | Compare with `math.isclose(a, b, rel_tol=..., abs_tol=...)`; set `abs_tol` when comparing to 0 |
| Summation drift | `sum([0.1] * 10)` is 0.9999999999999999 | `math.fsum`, Kahan summation, or integers |
| Rounding surprises | `round(2.675, 2)` is 2.67 (2.675 is stored as 2.67499…); `round(2.5)` is 2 (half to even) | `Decimal` with an explicit rounding mode for anything shown to people |
| Catastrophic cancellation | `1 - math.cos(1e-10)` is 0.0 | Rewrite: `2 * math.sin(x / 2) ** 2`; `math.log1p`, `math.expm1` |
| Naive variance | Σx² − (Σx)²/n on values near 1e9 gave **−170.7** instead of 30 | Welford's online algorithm or `statistics.variance` |
| Overflow in exp | `log(sum(exp(x)))` for x near 1000 raises OverflowError | log-sum-exp: subtract the max first (softmax does the same) |
| NaN | `nan != nan`; sorting a list containing NaN gives an unsorted result | Check with `math.isnan`; reject NaN at input. PostgreSQL treats NaN as equal to itself and larger than all numbers, unlike Python |
| Order matters | (a + b) + c can differ from a + (b + c) | Results differ between CPU and GPU and with parallel reduction order; don't assert exact equality across them |

## Money and decimal arithmetic

- **Never store money in floats** (`float`, `double`, `REAL`, JavaScript `Number` for
  arithmetic). Store integer minor units (cents) or `NUMERIC(12, 2)` in PostgreSQL. Avoid
  PostgreSQL's `money` type: its output depends on the `lc_monetary` locale setting.
- **Build `Decimal` from strings**: `Decimal("0.1")` is exact; `Decimal(0.1)` is
  0.1000000000000000055511151231257827021181583404541015625.
- **Pick the rounding rule deliberately and write it down.** `Decimal.quantize` with
  `ROUND_HALF_UP` is what most invoices and tax authorities expect; the default context of
  Python's `decimal` is `ROUND_HALF_EVEN` (banker's rounding), which avoids bias in large sums.
  `Decimal("2.675")` rounds to 2.68 half-up; `Decimal("2.665")` rounds to 2.66 half-even.
- **Where you round changes the total.** Tax per line and tax on the invoice subtotal can differ by
  a cent; follow the rule your jurisdiction and accounting system use, and use the same rule
  everywhere (app, PDF, accounting export, payment processor).
- **Splitting an amount must sum exactly.** $100.00 over three people is 33.34 + 33.33 + 33.33,
  not 3 × 33.33. Use largest-remainder allocation:

```python
def allocate(total_cents, weights):
    """Split total_cents in proportion to weights; always sums to total_cents."""
    s = sum(weights)
    raw = [total_cents * w / s for w in weights]
    base = [int(r) for r in raw]
    order = sorted(range(len(raw)), key=lambda i: raw[i] - base[i], reverse=True)
    for i in order[: total_cents - sum(base)]:
        base[i] += 1
    return base                         # allocate(10000, [1, 1, 1]) -> [3334, 3333, 3333]
```

  (For very large totals use integer arithmetic, `total_cents * w // s` and the remainder, instead
  of float division.)
- **Currencies have different minor units** (ISO 4217): JPY has 0 decimals, BHD and KWD have 3.
  Payment APIs usually take amounts in the smallest unit; check per currency.
- **Taxes are data, not constants.** Example, Quebec in 2026: GST 5 % and QST 9.975 % on a
  $59.97 subtotal gives $3.00 and $5.98 (rounded half-up per tax), total $68.95. Rates change;
  keep them in a dated table and store the rate used on each invoice.
- A 10 % increase followed by a 10 % decrease leaves you at 99 %, not 100 %.

## Dates and time zones

Treat time as two different things:

- **An instant** (a payment, a log line, a clock-in): store in UTC (`timestamptz` in PostgreSQL,
  aware `datetime` in Python).
- **A civil time** (an appointment "every Tuesday at 9:00 in Montreal"): store the local date and
  time **plus the IANA zone name** (`America/Toronto`), and compute the instant when needed. Zone
  rules change by law; a future appointment stored only as UTC moves when they do.

Python traps (all checked with `zoneinfo`):

```python
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
tz, utc = ZoneInfo("America/Toronto"), ZoneInfo("UTC")

a = datetime(2026, 3, 8, 0, 0, tzinfo=tz)       # DST starts at 02:00 that day
b = datetime(2026, 3, 9, 0, 0, tzinfo=tz)
b - a                                            # 1 day, 0:00:00  (wall-clock difference!)
b.astimezone(utc) - a.astimezone(utc)            # 23:00:00        (time that actually passed)

t = datetime(2026, 3, 7, 9, 0, tzinfo=tz)
t + timedelta(days=1)                            # 2026-03-08 09:00-04:00: same wall time
(t.astimezone(utc) + timedelta(hours=24)).astimezone(tz)   # 10:00-04:00: 24 real hours
```

- Python subtracts two aware datetimes **that share a tzinfo** as wall-clock times. For durations
  (hours worked, payroll), convert both to UTC first.
- **Nonexistent and repeated times.** 02:30 on the spring-forward day doesn't exist; 01:30 on the
  fall-back day happens twice. Python picks one silently (`fold=0` or `fold=1`); decide the policy
  (shift forward, ask the user) instead of trusting the default.
- **Adding months is not well defined.** Jan 31 + 1 month: clamp to Feb 28 (or 29). Chained
  additions drift: Jan 31 + 1 month + 1 month is Mar 28, but Jan 31 + 2 months is Mar 31. Always
  compute recurrences from the anchor date, not from the previous occurrence.
- **ISO week numbers:** 2026-12-31 and 2027-01-01 are both in ISO week 53 **of 2026**. Formatting
  with `%Y-W%V` labels the second one "2027-W53"; use `%G-W%V` (ISO year).
- **Leap years:** divisible by 4, except centuries, unless divisible by 400 (2000 yes, 2100 no).
  A yearly event on Feb 29 needs a rule for other years.
- **"Day" in reports depends on the zone.** `date_trunc('day', ts)` on a `timestamptz` uses the
  session `TimeZone`; a server in UTC puts a 9 pm Montreal sale on the next day. Truncate in the
  business's zone: `date_trunc('day', ts AT TIME ZONE 'America/Toronto')`.
- pandas 3.0 (January 2026) changed `pd.offsets.Day` to mean a calendar day rather than 24 hours
  across DST, matching the wall-clock behaviour above.
- See `concurrency-distributed.md` for cron and DST, and `javascript-typescript.md` for `Date`.

## Geometry and geodesy

- **Haversine** gives great-circle distance on a sphere. Mean Earth radius 6,371.0088 km. Error
  versus the real ellipsoid is up to about 0.5 %; for surveying precision use a geodesic library
  (GeographicLib, `pyproj.Geod`).

```python
import math

def haversine_km(lat1, lon1, lat2, lon2, r=6371.0088):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(min(1.0, math.sqrt(a)))   # clamp guards rounding above 1

haversine_km(45.5017, -73.5673, 46.8139, -71.2080)      # Montreal to Quebec City: about 233.0 km
```

- **Equirectangular approximation** (x = Δlon·cos(mean lat), y = Δlat, times R) is cheaper and
  within metres for city distances (on a 3.26 km hop the two agree to under a millimetre). Good for sorting candidates.
- **Rules of thumb:** 1° of latitude ≈ 111.2 km. 1° of longitude ≈ 111.2·cos(latitude) km
  (78.6 km at 45° N). 5 decimal places of a degree ≈ 1.1 m; 6 ≈ 0.11 m. More digits than 6 is
  false precision from a phone GPS.
- **Bounding-box prefilter:** for "within d km", filter lat ± d/111.2 and lon ±
  d/(111.2·cos lat) using an index, then compute exact distance on the survivors. In PostgreSQL,
  PostGIS `geography` with `ST_DWithin` does this with a GiST index, in metres.
- **Coordinate order trap:** GeoJSON (RFC 7946) and PostGIS `ST_MakePoint(x, y)` take
  **longitude first**; most map APIs and humans say latitude first. Swapped coordinates put
  Montreal (45.50, -73.57) in Antarctica. Validate ranges (lat −90 to 90, lon −180 to 180) at input.
- **Projections:** EPSG:4326 is WGS 84 latitude and longitude (degrees). EPSG:3857 (Web Mercator)
  is what tile maps draw; its "metres" are stretched by 1/cos(latitude), about 1.41 at 45°, so
  never measure distance or area in it.
- **Point in polygon:** ray casting (count edge crossings to the right; odd means inside). Points
  on the boundary and polygons with holes need a library (Shapely, PostGIS `ST_Contains` vs
  `ST_Covers`).
- **Straight-line distance is not travel time.** For routing use road networks; see
  `algorithm-design.md`.
