# Performance and scaling

Last checked: December 2026. How to make software faster or handle more load without guessing:
the measure-first loop, profilers for Python, Node, browsers and Postgres, latency numbers to
reason with, N+1 queries, caching layers, concurrency models and worker sizing, load testing,
back-of-envelope capacity maths with worked numbers, the usual scaling path, and frontend
performance (bundle size, Core Web Vitals). Query tuning in depth is in `databases-postgres.md`;
cache invalidation and Redis in `caching-queues-redis.md`; async correctness in
`concurrency-distributed.md`.

## The method: measure, find the bottleneck, fix one thing, re-measure

1. **Name the goal in numbers**: "p95 of `GET /schedule` under 300 ms with 50 concurrent users",
   "import of 100,000 rows under 2 minutes", "monthly server bill under X". Without a target you
   can't know when to stop.
2. **Measure the real thing**: production metrics or a reproduction on production-sized data. A
   query that is instant on 200 rows can take seconds on 2 million.
3. **Find the bottleneck** before touching code. Two checklists:
   - **USE** (Brendan Gregg) for each resource: Utilisation, Saturation (queueing), Errors. CPU,
     memory, disk, network, connection pools, thread pools, locks.
   - **RED** (Tom Wilkie) for each service: Rate, Errors, Duration.
4. **Profile** the slow path (tools below). The cause is almost never where you'd guess.
5. **Fix the largest contributor only**, then re-measure. **Amdahl's law**: speeding up a part
   that takes fraction p of the time by factor s gives an overall speed-up of
   1 / ((1 - p) + p / s). Making a step that is 10 % of the request infinitely fast saves at most
   10 %.
6. **Keep a regression guard**: a benchmark, a query-count assertion in a test, or an alert.

**Report percentiles, not averages.** Mean latency hides the slow tail users feel. Track p50, p95,
p99 and max from histograms. And **watch the tail under fan-out**: if one page makes 100 backend
calls and each is slow 1 % of the time, the chance at least one is slow is 1 - 0.99^100, about
63 % (Dean and Barroso, "The Tail at Scale", 2013).

## Profiling tools

| Target | Tool | Use for | Notes (2026) |
|---|---|---|---|
| Python, live process | **py-spy** (`py-spy top --pid N`, `record -o out.svg --pid N`, `dump --pid N`) | CPU hot spots in production with near-zero overhead; stuck processes | supports CPython 3.3 to 3.15 per its README. In Docker it needs `cap_add: [SYS_PTRACE]`, or run it from the host |
| Python 3.15+ | **`profiling.sampling`** (Tachyon, PEP 799): `python -m profiling.sampling attach PID`, `run --flamegraph -o out.html script.py`, `--async-aware` for asyncio | built-in sampling profiler | needs root, `CAP_SYS_PTRACE` or relaxed ptrace scope on Linux; profiler and target must be the same minor version. `cProfile` stays as an alias of `profiling.tracing`; the old `profile` module is deprecated |
| Python, deterministic | `cProfile` / `profiling.tracing`, view with snakeviz | exact call counts in a test or script | high overhead distorts fast functions |
| Python, line level | `line_profiler` | which line in a known-slow function | decorate the function first |
| Python, memory | `tracemalloc` (standard library), `memray` | leaks, peak memory, big allocations | compare two snapshots to find growth |
| asyncio | `python -m asyncio pstree PID` (3.14+) | what every task is awaiting right now | finds tasks stuck with no timeout |
| Node | `node --cpu-prof`, `node --inspect` with Chrome DevTools, `--heap-prof` | CPU and heap | watch for event-loop blocking |
| Browser | DevTools Performance panel, Lighthouse, the `web-vitals` library for field data | long tasks, layout thrash, slow loads | lab results on a fast laptop are not what phones see; throttle CPU and network |
| Postgres | `EXPLAIN (ANALYZE, BUFFERS)`, `pg_stat_statements`, `auto_explain`, `log_min_duration_statement` | slow and frequent queries | `pg_stat_statements` ranked by total time finds the query that matters, which is often a fast one called a million times |
| Go | `pprof` (`net/http/pprof`) | CPU, heap, goroutines, contention | built in |
| Whole machine | `top`/`htop`, `vmstat 1`, `iostat -x 1`, `ss -s`, `docker stats`, `perf` | is it CPU, memory, disk or network | high load average with idle CPU usually means waiting on disk or locks |

`EXPLAIN ANALYZE` executes the statement. On an `UPDATE` or `DELETE`, wrap it in `BEGIN; ...
ROLLBACK;` or you change data.

## Latency numbers to reason with

Two columns: the classic list (circulated by Jeff Dean around 2010 to 2012, from Peter Norvig's
2001 essay; collected at gist.github.com/jboner/2841832), and a 2026 working ballpark for ordinary
cloud and VPS hardware. The ballpark column is an estimate from typical hardware specifications
and common measurements, not a benchmark; measure your own system before relying on a number.

| Operation | Classic (c. 2010 to 2012) | 2026 ballpark |
|---|---|---|
| L1 cache reference | 0.5 ns | about 1 ns |
| Branch mispredict | 5 ns | a few ns |
| L2 cache reference | 7 ns | about 3 to 5 ns |
| Mutex lock/unlock (uncontended) | 25 ns | about 15 to 25 ns |
| Main memory reference | 100 ns | about 80 to 120 ns |
| Compress 1 KB (fast compressor) | 3 µs | 1 to 3 µs |
| Read 1 MB sequentially from memory | 250 µs | about 20 to 100 µs |
| Random 4 KB read from SSD | 150 µs | NVMe: about 20 to 100 µs; cloud network block storage: 0.5 to 2 ms |
| Read 1 MB sequentially from SSD | 1 ms | NVMe: about 0.2 to 0.5 ms |
| Round trip within one data centre | 500 µs | same host (loopback or Docker network): 10 to 50 µs; same zone: 0.1 to 0.5 ms |
| Disk seek (spinning disk) | 10 ms | still 4 to 10 ms; avoid spinning disks for databases |
| Read 1 MB sequentially from spinning disk | 20 ms | 5 to 10 ms |
| Round trip California to Netherlands | 150 ms | 130 to 150 ms; light in fibre covers about 200 km per ms, so every 100 km of path adds about 1 ms of round trip |

Application-level ballparks (2026, same data centre, warm connections; measure yours):

| Operation | Typical |
|---|---|
| Redis `GET` from app to Redis | 0.2 to 0.5 ms |
| Postgres primary-key lookup, including the network | 0.3 to 1 ms |
| New TLS connection to a remote API | 1 to 2 extra round trips on top of the request (TLS 1.3 plus TCP), so reuse connections |
| Third-party REST API (payments, maps, email) | 100 to 500 ms, with tails in seconds |
| LLM API call | time to first token from a few hundred ms to several seconds; total time grows with output length (see `ai-llm-engineering.md`) |

What follows from the table: one network round trip costs as much as millions of CPU
instructions. Remove round trips (batch queries, pipeline Redis commands, avoid N+1, reuse
connections) before optimising code.

## N+1 queries

An N+1 is one query for a list and then one more per row. 50 jobs on a schedule page, each
loading its customer and its crew separately, is 101 queries; at 0.5 ms each that's 50 ms of pure
round trips, and it grows with the data.

**Triage by arithmetic first**: divide the request time by the query count. 3 s over 51 queries is
about 60 ms each, which points to a remote database, a missing index or a lock wait, not N+1
alone. One query near 3 s means EXPLAIN ANALYZE it. Fast queries but a slow request means the
time goes outside the database (serialisation, a blocking call, the network).

**Detect it:**

- Count queries per request in tests and assert a ceiling (attach a counter to SQLAlchemy's
  `before_cursor_execute` event).
- Turn on `echo=True` locally and look for repeating statements.
- In `pg_stat_statements`, a simple query with a huge `calls` count.

**Fix it:**

```python
# SQLAlchemy 2.0: load related rows in one extra query per relationship, not one per row
from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload

stmt = (
    select(Job)
    .where(Job.tenant_id == tenant_id, Job.day == day)
    .options(selectinload(Job.crew), joinedload(Job.customer))
)
jobs = (await session.scalars(stmt)).unique().all()   # unique() is needed only when joinedload targets a collection
```

- `selectinload` for collections (one `IN (...)` query), `joinedload` for many-to-one.
- Set `lazy="raise"` on relationships so a forgotten eager load fails loudly in tests instead of
  quietly issuing queries. With async SQLAlchemy a lazy load inside async code raises
  `MissingGreenlet` anyway, which is the same bug announcing itself.
- For GraphQL or nested APIs, batch per request with a DataLoader.
- Watch the frontend version too: a list component that fetches details per row is an N+1 over
  HTTP. Add a bulk endpoint.

**Other database wins, in order of payoff:** an index for the filter and sort you actually use;
keyset pagination (`WHERE id > last_id ORDER BY id LIMIT 50`) instead of large `OFFSET`; select
only needed columns; batch inserts (`executemany`, `COPY`); move aggregates into SQL instead of
Python loops; `statement_timeout` so one bad query can't hold a connection for minutes.

## Caching layers, outermost first

| Layer | Use for | Invalidation | Trap |
|---|---|---|---|
| Browser HTTP cache | hashed static assets (`Cache-Control: public, max-age=31536000, immutable`) | the file name changes on each build | never cache `index.html` or the service worker file for long |
| Service worker (PWA) | offline shell and assets | new build, update flow | users stuck on an old version if the update flow is broken (see `frontend-react.md`) |
| CDN | public assets and pages | purge or short TTL | caching a logged-in response for everyone: check `Vary` and `Cache-Control: private` |
| Nginx `proxy_cache` (even 1 to 5 s "microcaching") | hot public endpoints | TTL | per-user data must not be cached here |
| In-process memory (`functools.lru_cache`, a dict) | small, hot, rarely changing data | process restart or TTL | per process: 8 workers hold 8 copies that disagree; unbounded growth; missing the tenant in the key |
| Redis | shared cache, sessions, rate limits | delete on write, TTL, versioned keys | stampede when a hot key expires (see `caching-queues-redis.md`) |
| Database | materialised views, summary tables, Postgres's own buffer cache | refresh on a schedule or on write | stale reports; `REFRESH MATERIALIZED VIEW CONCURRENTLY` needs a unique index |

Hit rate decides the value of a cache: database load is (1 - hit rate) x requests. Going from 90 %
to 99 % hits cuts the database load from 10 % to 1 % of requests, a tenfold drop. Every cache key
in a multi-tenant app includes the tenant ID.

## Concurrency models and worker sizing

**Little's law**: average items in a system = arrival rate x average time in system (L = λW).
It sizes every pool:

- 200 requests per second with 150 ms average latency means 200 x 0.15 = **30 requests in flight**
  on average. Peaks need more.
- If each request holds a DB connection for 20 ms of that, 200 x 0.02 = **4 connections busy** on
  average. Connections held for the whole request (a session opened at the start and closed at the
  end) would need 30.

**Sizing rules:**

| Workload | Processes | Concurrency inside each |
|---|---|---|
| Async Python (FastAPI with async DB drivers) | about one per CPU core | hundreds of concurrent requests per process, limited by pools |
| Sync Python endpoints | about one per core, sometimes 2x | threadpool size (FastAPI/Starlette default 40 per process) caps concurrent requests |
| CPU-bound Python | one per core, no more | threads won't help on the default (GIL) build |
| Node | one per core (cluster mode or several containers) | event loop; keep CPU work off it |

FastAPI's docs (2026) show `fastapi run --workers 4` or `uvicorn --workers 4` for several
processes on one machine, and recommend one process per container when an orchestrator such as
Kubernetes runs the replicas.

**The pool multiplication trap.** SQLAlchemy's default pool is `pool_size=5` plus `max_overflow=10`,
so up to 15 connections per process. 4 workers x 15 = 60 per container; 3 containers = 180, above
Postgres's default `max_connections` of 100. Under load the database refuses connections and every
service fails at once. Add up all processes that connect (app workers, job workers, schedulers,
admin tools, migrations), set pool sizes deliberately, and put PgBouncer in front if the total is
large. Each Postgres connection is a process with its own memory, so a few dozen busy connections
usually beat hundreds.

**The slow-dependency trap.** A sync endpoint calling an LLM that takes 8 s, in a worker with 40
threads, can serve at most 40 / 8 = 5 requests per second per process, whatever the CPU says.
Async endpoints, a semaphore sized to the provider's rate limit, and streaming fix it.

## Load testing

- **Tools** (neutral list): k6 (JavaScript scripts), Locust (Python), wrk2 and vegeta (constant
  request rate), oha, JMeter, Gatling.
- **Open vs closed model.** A closed model (N virtual users each waiting for a reply before the
  next request) slows down when the server slows down and under-reports latency. Real traffic is
  open: users keep arriving. Prefer constant-arrival-rate modes.
- **Coordinated omission** (Gil Tene): a tool that waits for a slow response before sending the
  next one silently skips the requests that would have queued, making p99 look far better than
  reality. Use tools that correct for it or drive a fixed rate.
- **Test shapes**: ramp to find the knee where latency climbs; soak (hours at normal load) to find
  leaks and pool exhaustion; spike to see recovery; stress to find what breaks first.
- **Make it realistic**: production-sized data, a mix of endpoints in real proportions, realistic
  think time, warm and cold caches, several tenants of different sizes.
- **Watch the load generator**: if its CPU is pegged, you're measuring the tool.
- **Never load-test third-party APIs or production without permission.** Stub payment, email, SMS
  and LLM providers; a load test can send 10,000 real texts or burn a month's AI budget.

**Utilisation and queueing.** Latency rises sharply as a resource nears full. For a simple single
queue (M/M/1 model), response time is service time / (1 - utilisation): at 50 % busy it is 2x the
service time, at 80 % 5x, at 90 % 10x, at 95 % 20x. Plan to run CPU and pools around 60 to 70 % at
peak, not 95 %.

## Back-of-envelope capacity maths

Round aggressively; the goal is the order of magnitude. Useful constants: a day is 86,400 s (call
it 100,000); 1 million requests per day is about 12 per second on average; peak is often 3 to 10
times average for business-hours traffic.

**Worked example: a booking SaaS.**

| Question | Calculation | Answer |
|---|---|---|
| Average request rate | 2,000 users x 300 requests per working day = 600,000 per day; mostly in 10 business hours (36,000 s): 600,000 / 36,000 | about 17 req/s |
| Peak | 17 x 4 (Monday-morning peak) | about 70 req/s |
| CPU needed | 10 ms of CPU per request: one core does 100 req/s at 100 %; at a 65 % target, 65 req/s per core; 70 / 65 | 2 cores, so 4 for headroom and failover |
| In-flight requests at peak | Little's law: 70 req/s x 0.12 s average latency | about 8 |
| DB connections busy | 70 req/s x 15 ms of DB time per request | about 1, so a pool of 10 to 20 total is plenty |
| Bandwidth | 70 req/s x 40 KB average response = 2,800 KB/s = 2.8 MB/s x 8 | about 22 Mbit/s |
| Storage growth | 5 million new rows a year x 1 KB per row including indexes | about 5 GB per year |
| Idempotency keys kept 24 h | 600,000 per day x 200 bytes | about 120 MB |

Conclusion: one modest server with Postgres handles this with room to spare; the risks are slow
queries, N+1s and third-party latency, not raw capacity. That is the usual result, and the
reason to do the maths before reaching for more infrastructure.

**Other quick checks:**

- 1 million daily users x 20 requests = 20 million per day / 86,400 = about 230 req/s average,
  700 to 2,300 at peak.
- 300 req/s x 50 KB = 15 MB/s = 120 Mbit/s: check the server's network plan and egress pricing.
- 10,000 tenants x 50,000 rows = 500 million rows: indexes, partitioning and vacuum need
  planning; queries must always filter by tenant first.
- Job queue: 10,000 emails at a provider limit of 10 per second takes 1,000 s, about 17 minutes;
  a "send now" button needs a progress indicator, not a request that waits.
- Retries: one user click through three layers that each try up to 4 times can become 64 calls.

## The usual scaling path

Go down the list in order and stop when the target is met. Each step costs more than the last.

1. **Fix the code and queries**: N+1s, missing indexes, unbounded result sets, sync calls in async
   code. Usually the biggest win for the least money.
2. **Scale up**: a bigger server. One modern machine with fast NVMe runs a surprising amount of
   Postgres.
3. **Cache** the expensive, read-heavy, staleness-tolerant parts.
4. **Move slow work to background jobs** and stream long responses.
5. **More app instances** behind the load balancer (the app must be stateless: sessions, uploads
   and schedulers not tied to one process).
6. **Pooling (PgBouncer) and read replicas** for read-heavy load, minding replica lag
   (`concurrency-distributed.md`).
7. **Partition** big tables (by time or tenant), archive old data.
8. **Split out a service or a dedicated database** for the one hot component, or for one huge
   tenant.
9. **Shard** across databases: last, because cross-shard queries, transactions and migrations get
   much harder.

## Frontend performance

**Core Web Vitals** (web.dev, 2026), judged at the 75th percentile of real page loads, mobile and
desktop separately:

| Metric | Measures | Good |
|---|---|---|
| Largest Contentful Paint (LCP) | loading: when the main content appears | 2.5 s or less |
| Interaction to Next Paint (INP) | responsiveness to clicks, taps and keys | 200 ms or less |
| Cumulative Layout Shift (CLS) | visual stability | 0.1 or less |

INP replaced First Input Delay as a Core Web Vital in March 2024. Lab tools (Lighthouse) are for
debugging; field data (Chrome UX Report, the `web-vitals` library sending to your analytics) is
the truth.

**Fixes by metric:**

- **LCP**: serve the hero image in AVIF or WebP at the right size with `fetchpriority="high"` and
  no lazy loading on it; preload the main font; server response time (TTFB) under about 800 ms;
  don't render the first screen only after a chain of API calls.
- **INP**: break long tasks (anything over 50 ms on the main thread) into chunks and yield between
  them (`scheduler.yield()` where supported, check MDN; `setTimeout(0)` otherwise); move heavy
  work to a Web Worker; avoid re-rendering huge React trees on every keystroke (`useDeferredValue`,
  memoisation where profiling shows it helps); virtualise long lists.
- **CLS**: set `width` and `height` (or `aspect-ratio`) on images and embeds; reserve space for
  banners and late content; use `font-display: optional` or matched fallback metrics for web fonts.

**Bundle size (Vite and React):**

- Look before cutting: `npx vite-bundle-visualizer` or `rollup-plugin-visualizer` shows what is in
  each chunk.
- Split by route with `React.lazy(() => import('./screens/Reports'))` and `Suspense`; heavy
  libraries (charts, maps, editors, PDF) load only on the screens that need them.
- Import specific functions, not whole libraries; check for two copies of the same library at
  different versions.
- Big dates and locale data, icon packs imported whole, and moment-style libraries are common
  offenders.
- A PWA precaches what the service worker manifest lists; a precache that grows past a few MB
  slows every install and update.

**Network**: HTTP/2 or HTTP/3, Brotli or gzip compression on text, long cache lifetimes on hashed
assets, fewer API round trips on first load (one bootstrap endpoint instead of eight), and
`stale-while-revalidate` style data caching on the client (TanStack Query) so screens render
instantly from cache.

## Memory and leaks

- **Unbounded in-process caches** and module-level lists that grow with every request.
- **Loading a whole table into memory**: stream with `yield_per` (SQLAlchemy) or server-side
  cursors; paginate exports.
- **Event listeners and intervals** not cleaned up in React effects; closures holding large
  objects.
- **Find it**: memory that climbs during a soak test and never falls back. Compare two
  `tracemalloc` snapshots (Python) or two heap snapshots (Chrome, Node).
- A container killed with exit code 137 was usually killed for exceeding its memory limit.

## Checklist before calling something "fast enough"

- [ ] The target is written in numbers and met at p95 on production-sized data.
- [ ] Query count per request is asserted in a test for the hot endpoints.
- [ ] Pools add up: total connections across all processes stay under the database limit.
- [ ] Every outbound call has a timeout; slow dependencies don't hold sync threads.
- [ ] A load test at the expected peak passed, with the generator not saturated.
- [ ] Frontend: Core Web Vitals in the good range on a mid-range phone, bundle checked.

Related: `databases-postgres.md`, `caching-queues-redis.md`, `concurrency-distributed.md`,
`frontend-react.md`, `devops-infrastructure.md`, `architecture-design.md`, `backend-fastapi.md`.
