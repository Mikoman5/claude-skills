# Debugging: method, heuristics and hard cases

Last checked: December 2026. How a senior engineer finds the cause of a bug instead of guessing:
the loop, the rules of thumb that save hours, bisecting, reading errors and logs, races and
heisenbugs, memory leaks, debugging in production and writing the post-mortem. Tool flags named
here are current for Python 3.14, Git 2.5x and PostgreSQL 18 to 19; check your versions. For
reading screenshots, stack traces and log excerpts see `documents-screenshots.md`; for the test
that locks the fix in see `testing.md`; for slowness see `performance-scaling.md`.

## The loop

Guessing and patching is the slowest way to fix software. Every good debugger runs the same loop.

1. **Reproduce.** Make it fail on demand, ideally with one command. A bug you can't reproduce
   can't be confirmed fixed. If you truly can't, add logging that will catch it next time and
   say so.
2. **Minimise.** Shrink the input, the code path and the environment until every remaining part
   is needed for the failure. A 3-line repro often names the cause by itself.
3. **Observe.** Read the whole error, the logs around it and the actual state (variables, rows,
   headers, versions). Look at what the program did, not what the code says it should do.
4. **Hypothesise.** Write down one specific, testable cause: "the cache returns the other
   tenant's value because the key lacks tenant_id". Vague hypotheses ("something with caching")
   can't be tested.
5. **Test one thing.** Pick the cheapest experiment that proves or kills the hypothesis. Predict
   the result before you run it. If the result surprises you, your model of the system is wrong,
   and that is the most useful thing you can learn.
6. **Fix the root cause.** Ask why the bad value got there, then why again, until the answer is
   something you can change so this class of bug can't recur.
7. **Prove it.** A test that fails before the fix and passes after. Then rerun the original
   reproduction, not only the new test.
8. **Look for siblings.** The same mistake is usually copied elsewhere. Search for the pattern
   (`grep` the call, the query shape, the missing filter) and fix or file every copy.
9. **Write it down.** A short note in the commit or ticket: symptom, cause, fix, how you found
   it. For incidents, a post-mortem (end of this file).

## Heuristics that save hours

These are the rules experienced engineers apply without thinking. Say them out loud when stuck.

- **The bug is in the code you're sure is right.** You already checked the code you doubted. The
  remaining suspects are the "obviously fine" helper, the config you didn't open, the library
  default you assumed. Re-read them as if a stranger wrote them.
- **Change one thing at a time.** Two changes at once means you can't tell which one mattered,
  and one of them may hide the other. Revert experiments that didn't help before trying the next.
- **A green build proves only what the tests check.** Passing tests say nothing about code paths,
  data shapes, environments or interleavings they don't exercise. "Tests pass" and "works" are
  separate claims; check the second against real data.
- **Exit codes lie; read the log.** A script can exit 0 after printing a traceback (a wrapper
  swallowed it), and exit non-zero for a harmless warning. Read what it said.
- **Is the code you're reading the code that's running?** Stale builds, cached `.pyc` files,
  an old Docker image, a service worker serving last week's JavaScript, a CDN cache, the wrong
  branch checked out, a deploy script that ships a different directory than the one you edited.
  Prove it: add a log line or version string and confirm you see it.
- **What changed?** Code that worked yesterday and fails today: list every change since. Deploys,
  dependency updates (lockfile diff), config and environment variables, data (a new customer, a
  record with an accent or a null), time (month end, DST change, leap day, year rollover),
  traffic, certificates expiring, a third party changing its API.
- **"Impossible" means an assumption is wrong.** Write your assumptions as a list and test each
  one. The broken one is usually something like "this function is only called once" or "this
  column is never null".
- **Read the first error, not the last.** Later errors are usually fallout. In a log, scroll up
  to the first thing that went wrong in time.
- **Two strange things at once are probably one thing.** Don't debug them separately until you've
  ruled out a shared cause.
- **Don't fix a symptom you can't explain.** If you can't say why the fix works, you've moved the
  bug or hidden it. A retry, a sleep, a null check or a `try/except` that makes the error go away
  is a symptom fix unless you know why the bad state occurs.
- **The simplest explanation that fits all the evidence.** Not most of it. One fact your theory
  can't explain means the theory is wrong or incomplete.
- **Time-box a hypothesis.** About 30 minutes without progress: change strategy (bisect, minimise
  harder, add logging, explain it to someone, sleep on it). Don't keep re-reading the same code.
- **Write down what you ruled out,** with the evidence. It stops you re-checking, and it's the
  most valuable part of a hand-off.
- **Explain it out loud** (rubber-duck debugging). Saying "and then this calls that, which
  always returns..." exposes the step you skipped.
- **Distrust your fix until it fails without it.** Revert the fix, watch the test go red, restore
  it. Otherwise the test may pass for an unrelated reason.

## Reproduce

| Situation | Do |
|---|---|
| Fails for one user or customer | Copy their exact input (request body, record, file) into a local fixture. Scrub personal data first |
| Works on my machine | Diff the environments (table below) one row at a time |
| Intermittent | Run it in a loop (`for i in $(seq 200); do ...; done`) and count failures; a 1-in-50 bug needs about 150 runs before "passed" means much |
| Only in production | Reproduce against a copy of production data or config in staging; never experiment on production data |
| Only under load | Load-test locally with a tool such as k6 or Locust (see `performance-scaling.md`) |
| Only after a while | Check for time, accumulated state (caches, connections, memory) or scheduled jobs |

**Environment differences that cause "works on my machine":** language and library versions
(lockfile honoured or not), environment variables and feature flags, database contents and
migration state, time zone and locale (`TZ`, `LANG`), OS differences (line endings, path
separators, case-insensitive file systems on Windows and macOS), file permissions, network
(proxy, DNS, firewall, TLS interception by antivirus), clock skew, CPU count (concurrency),
logged-in user or tenant, browser and its extensions, cached service worker.

## Minimise

- **Binary search on the input.** Cut the input in half; keep the half that still fails. A
  5,000-row CSV that breaks the import becomes one row in about 13 steps. Tools automate this
  (delta debugging; Hypothesis shrinks failing examples for you, see `testing.md`).
- **Binary search on the code.** Comment out or short-circuit half the pipeline; return a
  hard-coded value from a stage. If the bug survives, it isn't in what you removed.
- **Binary search on the environment.** Disable half the middleware, plugins, extensions or
  feature flags.
- **Strip to a standalone script.** If you're about to report a library bug, a 20-line file with
  pinned versions is the only report maintainers act on, and writing it often shows the bug is
  yours.

## Bisect: finding the commit that broke it

If it worked at some known commit and fails now, don't read diffs: bisect. Git checks out the
midpoint, you say good or bad, and it halves the range. 1,000 commits take about 10 steps.

```bash
git bisect start
git bisect bad                 # current commit is broken
git bisect good v4.2.0         # last known good tag or commit
# test, then: git bisect good   or   git bisect bad   (repeat)
git bisect reset               # always: returns you to where you started
```

Automate it with `git bisect run`. The script's exit code decides (git-scm.com docs): **0 means
good, 1 to 127 except 125 means bad, 125 means "can't test this commit, skip it"**, and anything
else (128 or more) aborts the bisect.

```bash
#!/bin/sh
# test.sh: skip commits that don't build, then run the one test that shows the bug
pip install -q -e . || exit 125
pytest -q tests/test_invoice.py::test_rounding
```

```bash
git bisect start HEAD v4.2.0
git bisect run ./test.sh
```

Traps:
- The test script must not live inside the repo history being bisected, or it changes as commits
  change. Keep it outside the tree or untracked.
- A dirty working tree blocks checkout. Commit or stash first.
- Merge-heavy history: `git bisect start --first-parent` follows only the main line, which
  finds the merge that broke it.
- If the bug depends on data or a dependency, pin those, or every commit looks bad.

**Bisect beyond commits.** The same halving works on dependency upgrades (apply half the lockfile
diff), configuration (half the settings), data (half the rows) and time ("did it work on the
1st? the 15th?"). See `git-workflow.md` for more on bisect.

## Read the error and the logs

- **Read the whole message, slowly.** Most error messages name the file, the value and the
  expectation. "Expected str, got NoneType at body.customer.email" is the answer, not a clue.
- **Stack traces:** in Python the innermost frame (where it failed) is at the **bottom**; in Java,
  JavaScript and Go it's at the **top**. The frame that matters is usually the last one in *your*
  code, not inside the library. Chained exceptions ("The above exception was the direct cause",
  "Caused by:") put the root cause in the *first* (Python) or *deepest* (Java) block. Detail in
  `documents-screenshots.md`.
- **Search the exact message** in quotes, minus your own names and IDs. Check the library's issue
  tracker and changelog for your version.
- **Logs:** find the first error in time, then read the 50 lines before it. Correlate across
  services with a request ID or trace ID; without one, by timestamp (convert everything to UTC
  first: mixed time zones in logs have sent many people chasing the wrong event).
- **Missing logs are evidence.** If the request never reached the app log, the problem is in
  front of it (DNS, TLS, proxy, firewall, rate limiter).

## Instrument: print, debugger or log

| Need | Use | Watch out |
|---|---|---|
| Quick look at a value in a reproducible case | a print or log line with a unique tag | Remove it; never commit print debugging |
| Step through logic, inspect state | debugger: `breakpoint()` in Python, `debugger;` or DevTools in the browser, `node --inspect` for Node | Breakpoints change timing; they can hide races |
| Stop only on the bad case | conditional breakpoint (`if order.total < 0`) | Much faster than stepping through a loop |
| Attach to a running Python process | Python 3.14: `python -m pdb -p PID` (PEP 768 remote attach); `py-spy dump --pid PID` for stacks of all threads without stopping it | Remote attach needs permission to trace the process (ptrace on Linux, often root in containers); can be disabled with `PYTHON_DISABLE_REMOTE_DEBUG` |
| See what asyncio tasks are stuck on | Python 3.14: `python -m asyncio ps PID` (table of tasks and coroutine stacks) or `pstree PID` (await tree) | Earlier Pythons: `asyncio.all_tasks()` plus `task.get_stack()` from a debug endpoint |
| Hard crash with no traceback (segfault, deadlock) | `faulthandler` (`python -X faulthandler`, or `faulthandler.dump_traceback_later(60)` for hangs) | Python 3.14 can also dump the C stack (`faulthandler.dump_c_stack()`) |
| Catch misuse early | `python -X dev` (development mode: extra warnings, asyncio debug checks) | Slower; don't leave on in production |
| Production behaviour | structured logs with request ID, metrics, traces | Logging secrets or personal data (see `security.md`) |
| Database: what is running now | `SELECT pid, state, wait_event_type, query, now() - xact_start FROM pg_stat_activity` | Row-level security or a missing tenant setting can make a correct query return 0 rows; check the session's settings before deciding data is missing |
| Database: why is it slow | `EXPLAIN (ANALYZE, BUFFERS)` | `ANALYZE` executes the statement: wrap writes in `BEGIN; ... ROLLBACK;` |

## Symptom table

| Symptom | Usual causes | First check |
|---|---|---|
| Passes alone, fails in the full suite | shared state between tests, test order, leaked mocks or env vars, a fixture with too wide a scope | Run with random order (pytest-randomly) and a fixed seed; bisect the test list |
| Fails only in CI | time zone, locale, missing env var, parallelism, slower machine exposing a race, case-sensitive file system | Print the environment in CI; run CI's container locally |
| First request after deploy fails | lazy initialisation, cold cache, migration not yet applied, old workers still serving | Deploy logs and migration state, then warm-up |
| Intermittent 502 or 504 behind Nginx | app worker crashed or restarted (out of memory), timeouts shorter than the slow request, keep-alive mismatch | Nginx error log line (see `documents-screenshots.md`), container restarts, exit code 137 |
| Wrong by exactly one hour | naive vs aware datetimes, DST, server in UTC vs user's zone | Print the value with its offset at every hop (see `math.md`) |
| Fails at midnight, month end or year end | date arithmetic, "last day of month", cron in the wrong zone, fixed dates in tests | Freeze the clock at the boundary in a test |
| Garbled accents (`Ã©` for `é`) | UTF-8 bytes decoded as Windows-1252 or Latin-1 somewhere | Find the hop where bytes become text; fix the declared encoding there |
| One tenant or customer sees another's data | cache key, query filter or background job missing the tenant | Treat as a security incident first (see `security.md`) |
| UI shows stale data | HTTP cache, service worker, client-side cache not invalidated, read from a replica | Hard reload with DevTools "Disable cache"; check the network response itself |
| Works in Chrome, not Safari | unsupported API, date parsing (`new Date("2026-12-01 10:00")` is not portable), stricter cookie rules | Use ISO strings with `T` and an offset |
| Bug "fixed" but back | symptom fix, a second copy of the code, a deploy that didn't ship the fix | Confirm the running version; grep for siblings |
| Slow sometimes | lock waits, garbage-collection pauses, cold cache, noisy neighbour, N+1 on certain data | p95 and p99 latency rather than averages; `pg_stat_activity` wait events |

## Heisenbugs and race conditions

A heisenbug changes or vanishes when you observe it, because logging, debuggers and breakpoints
change timing. That itself is evidence: **if adding a print fixes it, suspect a race or
uninitialised state.**

Signs of a race: failure depends on load or CPU count, it fails more on fast or slow machines,
results differ between runs with the same input, duplicates or lost updates appear in the data.

Common races in a typical web stack:
- **Check-then-act.** "If no row exists, insert one" in two statements. Two requests both see
  nothing and both insert. Fix with a unique constraint plus `INSERT ... ON CONFLICT`, not with
  a code-level check.
- **Read-modify-write.** Read balance, add, write back: concurrent requests lose updates. Use an
  atomic `UPDATE t SET n = n + 1`, `SELECT ... FOR UPDATE`, or a version column (optimistic
  locking).
- **Shared state across `await`.** In asyncio, any `await` is a point where another task can run
  and change module-level or instance state you read before it.
- **Double-submitted forms and retried webhooks.** Need idempotency keys (see
  `apis-integrations.md`).
- **React effects** racing: an older fetch resolving after a newer one overwrites fresh data.
  Ignore stale responses (abort controller or a request counter).

How to catch one:
- **Widen the window.** Insert a `sleep` between the check and the act in a local build; a race
  that happened 1 in 1,000 times now happens every time. Then you can test the fix.
- **Hammer it.** Run the operation from 20 concurrent clients in a loop.
- **Use race detectors** where they exist: Go's `-race`, ThreadSanitizer for C, C++ and Rust.
- **Log with thread or task IDs and monotonic timestamps** so you can reconstruct the
  interleaving afterwards.
- **Let the database be the referee.** Constraints and transactions are the guard that holds
  across processes and servers; locks in application memory hold only inside one process. See
  `concurrency-distributed.md` and `databases-postgres.md`.

## Memory leaks

First confirm it's a leak: memory that keeps growing under steady load and never comes back
after garbage collection. A process that grows and then plateaus is usually a cache or allocator
behaviour, not a leak.

| Clue | Meaning |
|---|---|
| Container restarts, exit code **137** | killed by SIGKILL (128 + 9), very often the out-of-memory killer; `docker inspect` shows `OOMKilled: true` when Docker's memory limit did it |
| Memory grows per request and never drops | real leak: something keeps references |
| Python RSS stays high after load stops though objects are freed | allocator fragmentation or freed memory not returned to the OS; often not a leak. Recycling workers (`max_requests` in Gunicorn) is a legitimate mitigation |
| Browser tab slows over hours | detached DOM nodes, listeners, intervals or subscriptions not cleaned up |

Usual causes: unbounded caches and dicts keyed by request data; `functools.lru_cache` on methods
(it keeps `self` alive); module-level lists that only grow; event listeners, `setInterval` and
subscriptions not removed in a React `useEffect` cleanup; closures holding large objects; ORM
sessions kept open for a whole job (the identity map holds every loaded row); connections and
files not closed.

Tools:
- **Python:** `tracemalloc`: take a snapshot, run the suspect operation many times, take another,
  compare with `snapshot2.compare_to(snapshot1, "lineno")` and read the top lines. Memray for
  native allocations.
- **Node and browsers:** heap snapshots in DevTools. The three-snapshot method: snapshot, do the
  action N times, snapshot, do it N more, snapshot; objects allocated between 1 and 2 that
  survive into 3 are the leak. `node --inspect` exposes the same tools for a server.
- **Containers:** chart memory over time (`docker stats`, your metrics). Growth per request is
  the signal; a single high reading is not.

## Debugging in production

1. **Stop the bleeding first.** Roll back, switch the feature flag off, scale up, or block the
   bad input. Diagnose after users are safe. A rollback you can do in two minutes beats a fix
   you think you can write in ten.
2. **Read-only by default.** Investigate with logs, metrics, traces and read-only queries.
   Never run an `UPDATE` or `DELETE` you haven't run inside a transaction and checked the row
   count of first. **Back up or snapshot before any manual data fix.**
3. **Compare good and bad.** The same endpoint for a working and a failing customer; the request
   before the errors started and after. The difference is the lead.
4. **Build a timeline in UTC:** deploys, config changes, error-rate changes, first user report.
5. **Don't hot-patch the server.** Edits made inside a running container vanish on the next
   deploy, and the fix never reaches source control. Fix in code, test, deploy.
6. **Confirm the fix in production,** with the same metric or log query that showed the problem.
   Watch it through one full cycle of whatever triggers it (the nightly job, the next Monday).

## Post-mortems

Write one for any incident users noticed, any data loss or exposure, and any near miss that
would have been bad. **Blameless:** describe what the system allowed, not who slipped. People
then report problems early instead of hiding them.

Template:
- **Summary:** two sentences a non-engineer understands.
- **Impact:** who, how many, how long, what data, money.
- **Timeline (UTC):** trigger, detection, each action, resolution.
- **Root cause and contributing factors.** Usually more than one: the bug, the missing test, the
  alert that didn't fire, the review that couldn't see it.
- **Detection:** how we found out. If a customer told us, that is an action item.
- **What went well, what went badly, where we got lucky.**
- **Action items:** each with an owner and a date, labelled prevent, detect or mitigate. Prefer
  guards that make the mistake impossible or loud (a constraint, a test that fails the deploy, a
  type) over "be more careful".

## When you're stuck

- Re-run the reproduction from scratch: clean build, fresh container, new browser profile.
- List assumptions; test the one you're most sure of.
- Bisect something: commits, input, config, time.
- Explain the problem in writing to someone else, including what you ruled out. Half the time
  the answer appears while you write.
- Take a break. Fresh eyes find in five minutes what tired ones missed in an hour.
