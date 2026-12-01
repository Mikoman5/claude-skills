# Testing

Last checked: December 2026. How to decide what to test and at which layer, write tests that
catch real bugs, use fixtures and mocks without lying to yourself, test async code and databases,
handle flaky tests, and judge coverage. Version facts: pytest 9.x (9.0 released November 2025,
9.2 current), pytest-asyncio 1.x, Vitest 5 (5.0 September 2026; 4.0 was October 2025), Python 3.12 to 3.14. Examples use
pytest and Vitest; the method applies to any framework. For evaluating LLM output see
`ai-evals-safety.md`.

## What tests are for

A test is worth its maintenance cost if it **fails when behaviour users depend on breaks, and
stays green otherwise**. Two failure modes waste more time than missing tests:
- **Tests that never fail:** they assert on mocks, or on what the code already returned, so they
  pass whatever the code does.
- **Tests that fail for nothing:** they pin implementation details, timing or order, so every
  refactor turns them red and people learn to ignore red.

**A green build proves only what the tests check.** Before trusting a suite, ask what it doesn't
exercise: real data shapes, other tenants, concurrency, the browser, the deployed config.

## Strategy by layer

Test each behaviour at the **lowest layer that can catch the bug**, plus enough integration tests
to catch wiring bugs, which unit tests can't see.

| Layer | What it tests | Speed | Use for | Don't use for |
|---|---|---|---|---|
| **Unit** | one function or class, no I/O | milliseconds | pure logic: pricing, date rules, parsing, validation, state machines | proving components fit together |
| **Integration** | your code plus real infrastructure: database, cache, HTTP stack in-process | 10 to 500 ms | queries, transactions, migrations, API endpoints with auth, serialisation | every branch of business logic (slow) |
| **Contract** | the shape agreed with another service or the frontend | fast | API responses, webhook payloads, events | logic |
| **End-to-end (e2e)** | the whole app in a browser or via public API | seconds | a handful of critical journeys: sign up, book, pay, log in | edge cases (slow and flaky) |
| **Static** | types, lint, architecture guards | fast | undefined names, wrong types, forbidden imports | behaviour |

For a typical FastAPI plus Postgres plus React app, the highest-value tests are usually
**integration tests of API endpoints against a real Postgres**: they catch query, permission,
serialisation and migration bugs together. Pure logic gets unit tests; a few Playwright journeys
cover the browser.

## Writing a good test

- **One behaviour per test, named for it:** `test_invoice_total_rounds_half_up_to_cents`, not
  `test_invoice_2`.
- **Arrange, act, assert,** visibly separated. If arrange is 40 lines, you need a factory.
- **Assert on outcomes users see:** return values, rows written, responses, emails queued. Not
  on which private helper was called.
- **Use realistic and nasty data:** accents (`Émilie`), apostrophes (`O'Brien`), empty strings,
  nulls, very long strings, zero and negative amounts, two tenants with similar data.
- **Make failure messages useful:** `assert resp.status_code == 200, resp.text` shows the error
  body when it fails.
- **No logic in tests.** Loops and conditionals in a test need their own tests. Use
  parametrisation instead.
- **Never use real dates that will pass.** A test that says "the visit on 2026-03-01 is in the
  future" turns red on 2 March. Freeze the clock or compute dates relative to a fixed "now".

```python
import pytest

@pytest.mark.parametrize("raw, expected", [
    ("  Émilie ", "Émilie"),
    ("", None),
    ("O'Brien", "O'Brien"),
])
def test_clean_name(raw, expected):
    assert clean_name(raw) == expected
```

## Fixtures and test data

- **pytest fixtures** have a scope: `function` (default, fresh each test), `module`, `session`.
  Wider scope is faster but shares state: a session-scoped fixture that a test mutates breaks
  later tests in an order-dependent way.
- **Factories over shared fixtures.** A `make_customer(**overrides)` function gives each test the
  data it needs and shows the relevant fields at the call site. A shared "customer_with_everything"
  fixture becomes a mystery guest that no one dares change. Libraries such as factory_boy help;
  a plain function is often enough.
- **Each test creates what it reads.** Don't depend on rows another test created.
- **Keep fixtures near their use:** `conftest.py` in the folder that needs them, not one giant
  root file.

## Mocks: when to use them and when not to

A mock (or fake, stub, double) replaces a real dependency. Every mock is a claim about how the
real thing behaves; if the claim is wrong, the test passes and production fails.

| Dependency | Mock it? | Why |
|---|---|---|
| Third-party HTTP API (payments, SMS, email, maps, LLM) | **Yes**, at the HTTP boundary (respx for httpx, `responses` for requests, MSW in the browser) | Slow, costs money, rate-limited, not yours. Record real responses to use as fixtures |
| The clock | **Yes**: inject `now`, or freeze it (time-machine, freezegun; `vi.useFakeTimers()` and `vi.setSystemTime()` in Vitest) | Otherwise tests break at midnight, month end and DST |
| Randomness, UUIDs | Seed or inject | Reproducible failures |
| Your own database | **Usually no.** Use a real Postgres | Mocked queries can't catch SQL errors, constraint violations, transactions, row-level security or migrations, which are where the bugs are |
| Redis | Prefer real (a container) | Fakes miss expiry and atomicity behaviour |
| Your own modules | Rarely | Mocking your own code pins the implementation; refactors break tests while bugs pass |
| The file system | Use a temp dir (`tmp_path` in pytest) | Real and fast enough |

Rules for mocks you do use:
- **Patch where the name is looked up, not where it's defined.** If `app/billing.py` does
  `from app.email import send_email`, patch `app.billing.send_email`. Patching `app.email.send_email`
  does nothing to the copy `billing` already imported. This is the single most common mock bug.
- **Use spec'd mocks** (`create_autospec(real_fn)` or `Mock(spec_set=RealClass)`) so a call with
  wrong arguments or a misspelled method fails instead of silently returning another mock.
- **Don't assert only that the mock was called.** Assert on what your code did with its result,
  and test the error path (timeout, 500, malformed JSON).
- **In FastAPI, override dependencies instead of patching:** `app.dependency_overrides[get_db] =
  lambda: test_session`, and clear the dict after the test.

## Testing a FastAPI app

```python
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from app.main import app

# pytest-asyncio's default strict mode needs these markers (or set asyncio_mode = "auto")
@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c

@pytest.mark.asyncio
async def test_create_customer_requires_auth(client):
    resp = await client.post("/customers", json={"name": "Émilie"})
    assert resp.status_code == 401, resp.text
```

Traps:
- `ASGITransport` does **not** run the app's lifespan (startup and shutdown). If your app opens
  pools or loads config in lifespan, run it explicitly (the asgi-lifespan package) or use the
  sync `TestClient` inside `with TestClient(app) as client:`, which does run lifespan. Without
  the `with`, it doesn't.
- Test **authorisation** per endpoint: anonymous, wrong user, wrong tenant, right user. The
  wrong-tenant case is the one that leaks data (see `security.md`).
- Snapshot the route list (method plus path) in a committed file and fail the suite on any
  unexplained difference. It catches routes that vanished in a refactor or got registered twice.

## Testing async code

- **pytest-asyncio 1.x** (1.0 released 2025; 1.5 current): the old `event_loop` fixture is
  **removed**. Default mode is **strict**: async tests need `@pytest.mark.asyncio` (or set
  `asyncio_mode = "auto"` in config). Choose a loop per scope with
  `@pytest.mark.asyncio(loop_scope="module")`, and set the loop scope for async fixtures with the
  `asyncio_default_fixture_loop_scope` config option. Many older tutorials still show
  `event_loop` overrides; they fail on 1.x.
- The AnyIO pytest plugin (`@pytest.mark.anyio`) is an alternative and is what Starlette and
  FastAPI's own docs use.
- **A session-scoped async engine or connection pool must live on the same event loop** as the
  tests that use it. "Future attached to a different loop" or "Event loop is closed" errors mean
  the scopes don't match.
- **Never `sleep` to wait for something.** Await the actual event, poll a condition with a
  timeout, or use fake timers. Sleeps are both slow and flaky.
- Test **cancellation and timeouts**: what's left behind when a task is cancelled halfway?

## Testing with a database

- **Use the same engine as production.** SQLite differs from Postgres in types, constraints,
  JSON, locking and case sensitivity; a suite that passes on SQLite proves little about
  Postgres. Run Postgres in Docker (Testcontainers, or a compose service in CI).
- **Isolate tests with a transaction per test** that is rolled back. With SQLAlchemy 2, bind the
  session to an outer connection and let the code's own commits become savepoints:

```python
from sqlalchemy.orm import Session

@pytest.fixture
def db(engine):
    with engine.connect() as conn:
        trans = conn.begin()
        session = Session(bind=conn, join_transaction_mode="create_savepoint")
        yield session
        session.close()
        trans.rollback()
```

- **Run migrations in the test setup,** from empty, the same way production does. Also test that
  each new migration applies to a database that has realistic existing rows.
- **Row-level security (RLS) needs a realistic role.** Superusers and roles with `BYPASSRLS`
  ignore policies, and **table owners bypass RLS unless the table has `FORCE ROW LEVEL
  SECURITY`**. A test suite connecting as the owner or as `postgres` passes every isolation test
  vacuously. Connect as the same non-owner role the app uses (see `databases-postgres.md`).
- **Seed two tenants** in multi-tenant tests and assert that tenant A never sees B's rows.

## Frontend tests

- **Vitest** (5.x current; browser mode became stable in v4 with visual regression assertions
  through `toMatchScreenshot`: check the v5 migration guide for changes) for unit and component
  tests, with **Testing Library**.
- **Query like a user:** `getByRole("button", { name: "Save" })`, `getByLabelText("Email")`. Avoid
  selecting by CSS class or test IDs unless nothing else works; role queries also catch missing
  accessibility labels.
- **Async UI:** use `findBy...` (waits) instead of `getBy...` plus manual waits.
- **Playwright** for e2e: auto-waiting locators, runs Chromium, Firefox and WebKit (the Safari
  engine, which catches many real bugs). Record traces for failures (`trace: "on-first-retry"` in
  the config) and read them in the trace viewer before guessing.
- **Theme and layout** regressions are invisible to DOM assertions. Screenshot tests in both
  light and dark mode, at phone and desktop widths, catch them; keep them few and review diffs.

## Property-based testing

Instead of hand-picking examples, describe a property that must hold for all inputs and let the
library generate hundreds of cases, then **shrink** a failure to the smallest example.
Hypothesis (Python) and fast-check (JavaScript) are the standard tools.

```python
from hypothesis import given, strategies as st

@given(st.text())
def test_slug_roundtrip_is_stable(s):
    assert slugify(slugify(s)) == slugify(s)          # idempotent

@given(st.lists(st.integers(min_value=0, max_value=10**6)))
def test_split_bill_never_loses_cents(amounts):
    parts = split_evenly(sum(amounts), 3)
    assert sum(parts) == sum(amounts)                 # invariant
```

Good properties: round trips (`decode(encode(x)) == x`), invariants (totals preserved, output
sorted, no duplicates), idempotence, comparing against a slow but obviously correct version (an
oracle). Excellent for parsers, money, dates, serialisation and anything with many edge cases.
Hypothesis stores failing examples and replays them on the next run.

## Snapshot tests

A snapshot test saves output (HTML, JSON, a screenshot) and fails when it changes.

- **Good for:** large stable outputs (generated emails, API schemas, route lists, rendered
  documents) where a change should be deliberate.
- **Bad for:** anything that changes often, so people update snapshots without reading them.
- **Keep snapshots small and reviewed.** A snapshot update in a pull request is a behaviour change
  and gets read like code.
- **Strip volatile values** (timestamps, IDs) before snapshotting.

## Flaky tests

A flaky test passes and fails on the same code. It trains people to rerun until green, which
hides real failures. Treat flakiness as a bug in the test or, often, in the code.

| Cause | Sign | Fix |
|---|---|---|
| Time | fails near midnight, month end, DST, or after a date passes | freeze or inject the clock |
| Order dependence | fails only in the full suite or a certain order | random order (pytest-randomly, `--randomly-seed` to replay); find the leaking state |
| Shared state | global caches, module variables, env vars, singletons | reset in fixtures; narrower fixture scope |
| Waiting with `sleep` | fails on slow CI machines | await the condition |
| Real network | fails when a service is slow | mock at the HTTP boundary |
| Randomness | fails with some seeds | seed it and log the seed |
| Parallel runs (pytest-xdist `-n auto`) | port, file or database collisions | per-worker resources |
| Race in the code | fails under load | that's a real bug; see `method-debugging.md` |

Policy: **quarantine with a ticket, never retry silently.** Automatic reruns (pytest-rerunfailures,
Playwright `retries`) are acceptable only if retried passes are reported and tracked. To prove a
flaky test is fixed, run it a few hundred times in a loop.

## Test-driven development (TDD)

Write a failing test, make it pass with the simplest code, then refactor. Worth it when:
- **Fixing a bug:** always write the reproducing test first. It proves you understood the bug and
  stops it returning.
- **Logic with clear inputs and outputs:** pricing, parsing, scheduling rules.
- **The design is unclear:** writing the call first shows whether the interface is pleasant.

Less useful for exploratory UI work or spikes; write tests once the shape settles.

## Coverage and mutation testing

- **Coverage** measures which lines (better: **branches**, `--cov-branch` with pytest-cov) ran
  during tests. It finds untested code; it doesn't prove tested code is checked. A test with no
  assertions gives 100 % coverage.
- **Don't chase a number.** Look at what's uncovered and ask whether a bug there would matter.
  Error paths and permission checks are usually worth covering; trivial getters aren't.
- **Mutation testing** (mutmut for Python, Stryker for JavaScript and TypeScript) changes your
  code in small ways (flip `<` to `<=`, replace `+` with `-`, delete a line) and reruns the
  tests. A mutant that survives is a change no test noticed. It's slow; run it on core modules
  such as billing, not the whole codebase.

## Guards that prove themselves

A guard is a test that enforces a rule across the codebase: no duplicate routes, every query
filtered by tenant, no imports from one layer into another, every help article in both
languages. Guards are powerful and dangerous: **a guard that can't fail looks exactly like a
guard that passes.**

1. **Show it red first.** Add a deliberate violation, run the guard, see it fail with a clear
   message, then revert. If you can't make it fail, it isn't guarding anything.
2. **Break it more than one way,** and run it from more than one working directory. `python -m
   pytest` adds the current directory to `sys.path`, so a guard can pass because of where it was
   run rather than because the code is right.
3. **Make sure the bite ran new code.** Cached bytecode, an old build or a watch process that
   didn't reload can make "red" or "green" reflect the previous version. Change something
   visible (a message) and confirm it appears.
4. **Ratchet legacy violations:** list existing exceptions explicitly and fail on any new one,
   instead of disabling the guard.
5. **Don't weaken a guard to get a deploy through.** If it's wrong, fix the guard in a visible
   commit; silently loosening it hides the failure it was built to catch.

The same applies to any bug-fix test: revert the fix, watch the test fail, restore the fix.

## Running tests well

| Need | pytest | Vitest |
|---|---|---|
| Stop at first failure | `-x` | `--bail 1` |
| Rerun last failures | `--lf` | watch mode reruns related tests |
| One test | `path::test_name`, or `-k name` | `-t "name"` |
| Slowest tests | `--durations=10` | reporter output |
| Warnings as errors | `-W error` (or `filterwarnings` config) | |
| Parallel | pytest-xdist `-n auto` | parallel by default |

pytest 9 reads native TOML config from a `[tool.pytest]` table in `pyproject.toml` (the older
`[tool.pytest.ini_options]` table still works) and adds a `strict` option that turns on
`strict_markers`, `strict_config`, `strict_xfail` and `strict_parametrization_ids` together;
pytest 9 dropped Python 3.9. Turning on strict settings catches misspelled markers and config
keys that otherwise do nothing silently.

**Gate deploys on the suite.** Tests that nobody is forced to run rot: a red test that ships
anyway teaches everyone that red means nothing. Run lint, unit and integration tests before
anything leaves the machine or CI (see `devops-infrastructure.md`).
