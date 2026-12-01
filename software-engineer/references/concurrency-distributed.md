# Concurrency and distributed systems

Last checked: December 2026. How to choose between threads, processes and async; how races happen
and how to find and close them; locks, queues and their limits; the distributed-systems ideas that
matter in a normal web product (consistency, clocks, retries, idempotency, sagas, the outbox,
leader election); and the time and scheduling traps that make jobs run twice, run at the wrong
hour, or never run. Redis-specific locks and job queues are in `caching-queues-redis.md`; Postgres
isolation levels and locks in depth are in `databases-postgres.md`; throughput maths is in
`performance-scaling.md`.

## Pick the concurrency model first

Concurrency means many tasks in progress at once; parallelism means many running at the same
instant on different cores. Most web backends need concurrency (waiting on the database, Redis,
HTTP APIs, LLMs) far more than parallelism.

| Work is mostly | Use | Because | Watch out for |
|---|---|---|---|
| Waiting on I/O (DB, HTTP, LLM calls) | async (asyncio, Node, Go goroutines) | thousands of waits cost little memory | one blocking call freezes every task on that event loop |
| I/O with blocking libraries you can't replace | a thread pool | threads release the GIL while blocked on I/O | pool size caps throughput (see the FastAPI 40-thread trap below) |
| CPU-heavy in Python (image work, parsing, numeric loops) | processes (`ProcessPoolExecutor`, separate workers, a job queue) | the GIL lets one thread run Python bytecode at a time on the default build | pickling cost; memory per process; start-up time |
| CPU-heavy in Go, Rust, Java, C# | threads or goroutines | real parallel threads | shared mutable state needs locks or channels |
| Long or retryable work triggered by a request | a job queue with workers | survives restarts and deploys, can retry | at-least-once delivery, so handlers must be idempotent |

**Python facts (2026, docs.python.org).** The free-threaded build (no GIL) is officially
supported since 3.14 (PEP 779) but is a separate build, not the default, with some single-thread
slowdown and C extensions still catching up; 3.15 added a stable ABI for it (PEP 803). 3.14 also
added `concurrent.interpreters` and `InterpreterPoolExecutor`. Unless a project has deliberately
moved to the free-threaded build, plan as if the GIL is there.

## Asyncio traps (FastAPI and any async Python)

1. **A blocking call inside `async def` stalls the whole worker.** `time.sleep`, `requests`, the
   sync SQLAlchemy `Session`, `open().read()` on a big file, or a 300 ms CPU loop all block every
   other request on that event loop. Use the async library, or `await asyncio.to_thread(fn, ...)`.
2. **FastAPI runs plain `def` endpoints in a thread pool with 40 tokens by default** (Starlette
   docs, via `anyio.to_thread`). Forty slow sync calls in flight and request 41 waits, even with
   idle CPU. If each sync endpoint calls an LLM for 8 s, that worker tops out at 40 / 8 = 5
   requests per second. Either make the path async or raise the limiter deliberately.
3. **Fire-and-forget tasks can vanish.** The event loop keeps only weak references to tasks. Keep
   a reference (a set you add to and discard from in a done callback) or use a `TaskGroup`.
4. **Unbounded fan-out.** `gather` over 5,000 URLs opens 5,000 sockets and hits every rate limit.
   Bound it with `asyncio.Semaphore(n)`.
5. **Shared async DB sessions.** One `AsyncSession` (SQLAlchemy) must not be used by two tasks at
   once. One session per task or per request.
6. **Cancellation is an exception.** `asyncio.CancelledError` passes through `await`. A bare
   `except Exception` does not catch it on 3.8+, but `except BaseException` and `finally` blocks
   do. Never swallow it; clean up and re-raise.
7. **Timeouts everywhere.** Use `async with asyncio.timeout(10):` (3.11+) around anything that
   talks to the network.

```python
# Python 3.11+: bounded, structured concurrency with a timeout
import asyncio

async def fetch_all(client, urls, limit=10):
    sem = asyncio.Semaphore(limit)
    async def one(url):
        async with sem, asyncio.timeout(10):
            return await client.get(url)
    async with asyncio.TaskGroup() as tg:          # one failure cancels the rest
        tasks = [tg.create_task(one(u)) for u in urls]
    return [t.result() for t in tasks]
```

Seeing what a live asyncio process is doing: Python 3.14 added `python -m asyncio ps PID` and
`python -m asyncio pstree PID`, which print every task and what it is awaiting. That finds a task
stuck forever on a lock or a socket with no timeout.

**Node** has the same single-loop trap (`fs.readFileSync`, a big `JSON.parse`, a slow regex):
move CPU work to `worker_threads`, and pass `AbortSignal.timeout(ms)` to `fetch`.

## Race conditions: the shapes they take

A race condition is a bug whose result depends on the timing of two or more actors. In web apps
the actors are usually two requests, two workers, or a request and a scheduled job, not threads
in one process.

| Shape | Example | Fix |
|---|---|---|
| Check then act on a balance | Read the balance, compare, then debit: two transfers both pass the check and overdraw | One conditional statement: `UPDATE accounts SET balance = balance - :amt WHERE id = :from AND balance >= :amt RETURNING balance`; zero rows means insufficient funds. Lock both accounts in id order so A to B and B to A can't deadlock |
| Check then act | "if no booking at 10:00, insert one", run by two requests at once | a database constraint (unique or exclusion) and handle the conflict error |
| Read-modify-write (lost update) | read balance 100, add 20, write 120, while another request adds 50 | atomic SQL (`SET x = x + 20`), `SELECT ... FOR UPDATE`, or a version column |
| Double submit | user taps Pay twice; webhook delivered twice | idempotency key with a unique constraint |
| Job vs request | nightly job recalculates invoices while the owner edits one | row locks, or have the job skip rows updated since it started |

```sql
-- Lost update fixed by doing the arithmetic in the database
UPDATE account SET balance = balance + 20 WHERE id = 42;

-- Optimistic concurrency: fails (0 rows) if someone else changed the row first
UPDATE job SET notes = 'new', version = version + 1
WHERE id = 7 AND version = 3;          -- 0 rows updated: reload and retry, or tell the user
```

**Postgres defaults to READ COMMITTED.** Two transactions can both read the same row and both
write, and the second silently overwrites the first. `SERIALIZABLE` prevents that but makes
transactions fail with SQLSTATE `40001` (serialization failure), which the code must retry;
deadlocks fail with `40P01`. Retry the whole transaction, not the last statement.

**A lock in your process does not protect a database row.** `asyncio.Lock` and `threading.Lock`
cover one process. With 4 Uvicorn workers and 2 containers there are 8 processes. Protect shared
data in the shared store: row locks, constraints, advisory locks, or a distributed lock.

**Finding races:** fire 50 identical requests at once (`asyncio.gather` with httpx in a test)
and check the invariant afterwards; widen the window with a `sleep` between check and act in a
test build, so a 1-in-10,000 race becomes 1 in 2; use `go test -race` or ThreadSanitizer where
they exist; log a request ID on every line so interleaved requests can be lined up. Then put the
invariant in the database (unique, `CHECK`, exclusion constraints), which turns a silent race into
a loud error. More method in `method-debugging.md`.

## Locks, atomics, queues

| Need | Use | Limits |
|---|---|---|
| Serialise work on one DB row | `SELECT ... FOR UPDATE` inside a transaction | holds the lock until commit; keep the transaction short |
| Many workers pulling jobs from a table | `SELECT ... FOR UPDATE SKIP LOCKED LIMIT n` | each worker gets different rows; a crash releases the lock on rollback |
| One-at-a-time across processes, no natural row | Postgres advisory lock (`pg_try_advisory_xact_lock(key)`) | session-level advisory locks break behind a transaction-pooling PgBouncer; use the `_xact_` variants there |
| Mutual exclusion via Redis | `SET key token NX PX 30000`, release only if the token matches | a lease can expire while the holder is paused; see below |
| Hand work between producers and consumers | a queue (in process: `asyncio.Queue`; across machines: a broker or a table) | bound its size, or a slow consumer turns into unbounded memory |

**Deadlocks** come from two actors taking the same locks in different orders. Always lock rows
in a fixed order (sort by primary key), keep transactions short, and set `lock_timeout` so a
stuck lock fails fast instead of piling up connections.

**A distributed lock with a timeout is a lease, and leases can lie.** A process takes the lock,
pauses for 40 s (garbage collection, a stalled VM, a slow network), the lease expires, a second
process takes it, then the first wakes and writes. Martin Kleppmann's "How to do distributed
locking" (2016) is the standard reference. The fix is a **fencing token**: a number that
increases on every acquisition, sent with each write, and the storage rejects a token lower than
the last one it saw. If the protected resource can't check a token, use the lock for efficiency
(avoid duplicate work) and make the work itself idempotent for correctness.

## Distributed systems basics that matter in a normal product

One app plus Postgres, Redis, a payment provider and an email service is already a distributed
system: the network fails, latency is not zero, and no transaction spans them.

### CAP and PACELC in practice

- **CAP** (Brewer 2000, proved by Gilbert and Lynch 2002): during a network partition a system
  must choose between consistency (every read sees the latest write) and availability (every
  request gets an answer). Partitions are rare but not optional.
- **PACELC** (Abadi, 2012) adds the everyday case: **else**, when there is no partition, you trade
  **latency against consistency**. This is the one you meet daily: synchronous replication costs
  write latency; reading from an async replica is fast but may be stale.

| Situation | Practical consequence |
|---|---|
| Write to the primary, then read from a read replica | user saves, the page reloads from the replica and shows the old value. Read your own writes from the primary for a few seconds, or route that user to the primary |
| Two regions both accepting writes | conflicts will happen; you need a merge rule (last write wins loses data) or a single writer per record |
| Payment provider, email provider | no transaction spans them; you get at-least-once and must reconcile |

### Consistency models, strongest to weakest

| Model | Guarantee | Typical source |
|---|---|---|
| Linearizable | every operation appears to happen at one instant between its start and end; reads see the latest write | single Postgres primary, etcd, ZooKeeper |
| Serializable (transactions) | the result equals some one-at-a-time order of transactions | Postgres `SERIALIZABLE` |
| Read your writes | a user always sees their own changes | sticky routing to the primary, session tokens |
| Eventual | replicas converge if writes stop | async replicas, caches, CDNs, search indexes |

Pick the weakest model each feature can tolerate and write it down ("the dashboard may be 60 s
stale"), so the staleness is a recorded decision that nobody later files as a bug.

### Clocks

- **Wall clocks jump.** NTP can step the clock backwards; VMs pause; leap seconds are smeared by
  some providers and not others. Measure durations with a monotonic clock (`time.monotonic()`,
  `performance.now()`, `System.nanoTime()`), never by subtracting wall-clock times.
- **Clocks on different machines disagree** by milliseconds normally and by seconds or worse when
  NTP is broken. Never decide "which happened first" across machines by timestamp alone. Use a
  database sequence, a version number, or a logical clock (Lamport clocks; hybrid logical clocks
  combine physical time with a counter).
- **Postgres `now()` is the start of the transaction**, the same value for every statement in it.
  Use `clock_timestamp()` for the actual current time inside a long transaction.
- **Time-ordered IDs.** UUID version 7 (RFC 9562, 2024) puts a millisecond timestamp in front, so
  new IDs sort roughly by creation and index well. Python 3.14 added `uuid.uuid7()`; PostgreSQL 18
  added `uuidv7()`. They sort by the generating machine's clock, so they are not a cross-machine
  ordering guarantee.

### Retries, timeouts and backoff

1. **Every network call gets a timeout.** Many client libraries default to none or to minutes.
2. **Retry only what is safe to repeat** (idempotent, or carrying an idempotency key), and only on
   timeouts, connection errors, 429 and 5xx. Respect `Retry-After`.
3. **Exponential backoff with full jitter**: wait `random(0, min(cap, base * 2**attempt))`.
   Without jitter every client retries in the same millisecond and knocks the service over again.
4. **Retry at one layer only.** Three layers each making up to 4 attempts is up to 4 x 4 x 4 = 64
   calls for one click. A retry budget (retries at most about 10 % of traffic) caps the storm.
5. **Propagate deadlines**: with 2 s left on the user's request, don't start a 10 s call.

### Idempotency: the property that makes retries safe

An operation is idempotent when doing it twice has the same effect as once. At-least-once
delivery plus an idempotent handler is the practical form of "exactly once". True exactly-once
delivery between independent systems does not exist.

- **Natural idempotency**: `SET status = 'paid'` is idempotent; `balance = balance + 20` is not.
- **Idempotency keys**: the client sends a unique key (a UUID made once per user intent, not per
  retry). The server stores the key with the result under a unique constraint; a repeat returns
  the stored result. Scope the key by tenant and endpoint, and keep keys at least as long as
  clients may retry (24 hours is common).
- **The gap that bites**: "do the side effect, then record the key" loses the record if the
  process dies in between, and the retry does it again. Record the key first in the same
  transaction as the database effect; for external effects (charging a card) pass your key to the
  provider so they dedupe too.

```sql
-- Claim the key; only the first request gets a row back
INSERT INTO idempotency_key (tenant_id, key, endpoint, created_at)
VALUES ($1, $2, 'POST /payments', now())
ON CONFLICT (tenant_id, key, endpoint) DO NOTHING
RETURNING id;
-- no row returned: someone already claimed it; return their stored response (or 409 if still in flight)
```

### The dual-write problem and the outbox pattern

"Commit to the database, then publish an event (or send an email, or call an API)" fails when the
process dies between the two: the DB says the booking exists and nobody was told. Doing it in the
other order fails the other way.

**Transactional outbox**: in the same transaction as the business change, insert a row into an
`outbox` table. A relay process reads unsent rows (`FOR UPDATE SKIP LOCKED`), publishes or
performs them, and marks them sent. The relay may send twice after a crash, so consumers must be
idempotent (dedupe by the outbox row ID). Change data capture tools that read the Postgres
write-ahead log are the heavier version of the same idea.

```sql
BEGIN;
INSERT INTO booking (...) VALUES (...) RETURNING id;
INSERT INTO outbox (tenant_id, topic, payload) VALUES ($1, 'booking.created', $2);
COMMIT;
```

Postgres `LISTEN/NOTIFY` can wake the relay instantly (notifications are delivered only after
commit, payloads under 8,000 bytes by default), but notifications are lost if no one is listening,
so keep polling as the safety net.

### Sagas: multi-step work with no global transaction

A saga is a sequence of local steps, each with a **compensating action** that undoes it in
business terms (refund, not "delete the charge row").

| Step | Action | Compensation |
|---|---|---|
| 1 | reserve the time slot (status `held`) | release the slot |
| 2 | charge the card with an idempotency key | refund |
| 3 | confirm the booking, notify the customer | send a cancellation |

**Orchestration** (one coordinator drives the steps and stores the saga's state) is easier to
reason about and debug than **choreography** (each service reacts to the previous one's event).
Prefer orchestration until there is a reason not to. Persist the saga's state so a crash resumes
it, and make every step and compensation idempotent.

### Leader election: "only one of us should do this"

Needed for schedulers, relays, and anything that must run once across replicas. Options, small to
large: one dedicated scheduler container (a single point of failure, fine if missed runs are
caught up); a Postgres advisory lock held by a long-lived session (connect directly, not through
a transaction-pooling PgBouncer); a lease row renewed well before it expires; etcd, ZooKeeper,
Consul or a Kubernetes Lease object. Any leader can be wrong about still being leader (the lease
problem above), so leader-only work also needs to be idempotent or fenced.

## Time and scheduling traps

Most "it ran twice", "it didn't run" and "it ran an hour early" bugs come from here. The maths of
time zones is in `math.md`; this section is the operational side.

### Store and compute rules

- **Store instants in UTC** (`timestamptz` in Postgres, which stores UTC and converts on output).
- **Store future local events as local time plus an IANA zone name** (`2027-04-02 09:00`,
  `America/Toronto`), not as a pre-computed UTC instant. Governments change DST rules with little
  notice, and a UTC value computed last year will then be an hour off. Convert to UTC when the
  event is close or on read.
- **Never use fixed offsets like `-05:00` as a zone.** Offsets change twice a year; zones don't.
- **Naive datetimes are a bug in waiting.** `datetime.utcnow()` is deprecated since Python 3.12;
  use `datetime.now(timezone.utc)`. On Windows, `zoneinfo` needs the `tzdata` package from PyPI.
  Slim container images may lack system tz data; install it or the `tzdata` package, and keep it
  updated.

### DST: days that are 23 or 25 hours long

**First check the hour.** Only local times between about 01:00 and 03:00 are skipped or repeated.
A 09:00 job that ran twice on a DST day did not hit the repeated hour: two notions of time are
mixed. Typically the next run was computed as last run + 7 x 24 h (or in UTC) while another rule
fires at 09:00 local, or a fixed UTC offset was stored with the schedule. Compare the two run times
in UTC: one hour apart means mixed offsets; the same minute means two schedulers. Fix: key each
run by its local slot (`('weekly-report', '2027-11-07')`) with a unique constraint, and compute the
next run in the zone (`zoneinfo`), never with a timedelta on UTC.

North America changes on 14 March and 7 November 2027; the EU on 28 March and 31 October 2027
(both at different hours of the day). Around those dates:

- **A local time can be missing** (spring forward: 02:30 does not exist) **or happen twice** (fall
  back: 01:30 occurs at -04:00 and again at -05:00). Python marks which one with `fold`.
- **"Tomorrow at the same time" is not "+24 hours".**

```python
# Python 3.9+, America/Toronto, spring forward on 2027-03-14
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
tz = ZoneInfo("America/Toronto")
a = datetime(2027, 3, 13, 9, 0, tzinfo=tz)
b = a + timedelta(days=1)          # 2027-03-14 09:00-04:00: same wall time, only 23 real hours
b - a                              # timedelta(days=1): same-tzinfo subtraction ignores the offset!
(b.astimezone(timezone.utc) - a.astimezone(timezone.utc))   # 23:00:00, the real elapsed time
datetime(2027, 3, 14, 2, 30, tzinfo=tz)   # nonexistent; no error, it maps to the instant 03:30 EDT
```

Decide per feature which one you mean: a weekly cleaning at 09:00 is wall-clock (09:00 every
week, whatever the offset); "remind me 24 hours before" is elapsed time; a timesheet must count
real hours (a night shift across fall-back is 9 hours, not 8).

### Cron in UTC vs local time

| Scheduler | Which zone it uses | DST behaviour |
|---|---|---|
| Classic cron (Debian/Ubuntu `cron`) | the system zone (`/etc/timezone`), one zone for all jobs | for a clock change under 3 hours: jobs at a fixed time in a skipped hour run soon after the change; jobs at a fixed time in a repeated hour don't re-run; jobs with `*` in the hour or minute follow the new time immediately (Debian cron(8) man page) |
| `cronie` (RHEL, Fedora) | system zone; supports `CRON_TZ=` per crontab | check `man 5 crontab` on the box |
| Kubernetes CronJob | `.spec.timeZone` (IANA name, stable since v1.27); if unset, the kube-controller-manager's local zone | `CRON_TZ`/`TZ` inside the schedule is rejected with a validation error |
| systemd timers | `OnCalendar=` accepts a zone name at the end of the expression | `Persistent=true` runs a missed run at next boot |
| Docker containers | UTC unless you set `TZ` and have tz data | a container in UTC running a "09:00" job runs at 04:00 or 05:00 in Toronto depending on the season |
| APScheduler and other in-app schedulers | the zone you pass to the trigger, else the scheduler's | always pass the zone explicitly |

**Rules:**

1. **Run servers in UTC.** Schedule maintenance jobs in UTC, where every day has 24 hours.
2. **Schedule business-facing jobs in the business's zone, explicitly** ("send the morning brief
   at 07:00 America/Toronto"). A UTC cron entry for a local-time job silently moves by an hour
   twice a year.
3. **Avoid 01:00 to 03:00 local** for local-zone jobs: that's where the skipped and repeated hours
   live in most zones.
4. **Multi-tenant**: one cron tick (every minute or five) that asks "which tenants are due now in
   their own zone?" beats one cron entry per tenant.

### Idempotent scheduled jobs: they will run twice, and sometimes not at all

The Kubernetes docs say it plainly: a CronJob creates a Job "approximately once per execution
time of its schedule... there are certain circumstances where two Jobs might be created, or no Job
might be created... the Jobs that you define should be idempotent." Every scheduler has a version
of this. Causes you will actually hit:

- **Duplicate runs**: an in-process scheduler (APScheduler, `setInterval`, a FastAPI startup task)
  starts in every Uvicorn worker and every replica (4 workers x 2 containers = 8 runs); a rolling
  deploy overlaps old and new containers; a retry fires while the first attempt is still going;
  DST fall-back repeats an hour.
- **Missed runs**: a restart or deploy during the scheduled minute; the job crashed halfway; DST
  spring-forward skipped the hour; Kubernetes missed more than 100 schedules and started only the
  most recent; a misfire grace period expired.

**The design that survives both:**

1. **Key each run by its logical slot**, not by "now": `(job_name, scheduled_for)` such as
   `('daily-invoices', '2027-03-14')`, with a unique constraint. The first runner to insert the
   row owns the run; the others exit.
2. **Compute what is due from the last successful slot**, so a missed run is caught up on the next
   tick ("generate every invoice not yet generated for days up to yesterday") rather than "generate
   today's invoices".
3. **Make each unit of work idempotent too**: unique constraint on `(tenant_id, invoice_period)`,
   a `sent_at` column checked and set atomically for emails, idempotency keys on payment calls.
   A run that dies halfway then resumes cleanly.
4. **Record outcome and alert on absence.** A "dead man's switch" check (alert if `daily-invoices`
   has no successful row for yesterday by 09:00) catches the silent "never ran" case that no error
   log will.
5. **Prevent overlap** when a run can take longer than the interval: Kubernetes
   `concurrencyPolicy: Forbid`, APScheduler `max_instances=1`, or an advisory lock.
6. **Bound catch-up**: `startingDeadlineSeconds` (Kubernetes) and `misfire_grace_time` plus
   `coalesce=True` (APScheduler 3.x, current stable 3.11 in 2026; 4.0 is still a pre-release) stop
   a recovered scheduler from firing 300 stale runs in a burst.

```python
# Claim a run slot once across all workers and replicas (SQLAlchemy 2, Postgres)
from sqlalchemy import text

def claim_run(session, job: str, slot: str) -> bool:
    row = session.execute(text("""
        INSERT INTO job_run (job_name, scheduled_for, started_at, status)
        VALUES (:job, :slot, now(), 'running')
        ON CONFLICT (job_name, scheduled_for) DO NOTHING
        RETURNING id
    """), {"job": job, "slot": slot}).first()
    session.commit()
    return row is not None      # False: another worker already owns this slot
```

A crashed run leaves a `running` row forever. Add a rule for it (for example, a run still
`running` after 2 hours may be re-claimed by updating it with a new `started_at`), and make sure
the work it did is idempotent so the re-run is safe.

### Other calendar traps

- **Month ends**: "the 31st" is missing in 7 months, and libraries disagree on "31 January plus
  one month" (Python's `dateutil.relativedelta` clamps to the end of February; JavaScript's
  `Date.setMonth` rolls over into March). Pick the rule and test it. Same for 29 February.
- **Week start**: ISO weeks start Monday (week 1 holds the first Thursday; some years have a week
  53); US calendars start Sunday.
- **"Today" depends on the zone.** At 23:30 UTC it is already tomorrow in Asia. Compute "today"
  in the tenant's zone.
- **Tests**: freeze time (`time-machine` or `freezegun` in Python, fake timers in Vitest and
  Jest) and include DST dates, month ends and 29 February.

## Quick checklist before shipping concurrent or scheduled code

- [ ] Two identical requests at the same moment: a constraint stops the duplicate.
- [ ] The process dies between any two lines that touch different systems: nothing is lost or doubled.
- [ ] Timeouts on every network call; retries with backoff, jitter and a cap; no blocking in `async def`.
- [ ] Locks live in shared storage, are taken in a fixed order, and time out.
- [ ] Scheduled jobs: explicit zone, keyed by logical slot, catch up on misses, alert on absence,
      and a test has run each one twice on purpose.

Related: `caching-queues-redis.md`, `databases-postgres.md`, `apis-integrations.md`,
`backend-fastapi.md`, `method-debugging.md`, `math.md`.
