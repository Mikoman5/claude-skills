# Python

Last checked: December 2026. Modern Python for production work: which version to target, what
changed from 3.11 to 3.15 that affects real code, packaging with uv and `pyproject.toml`, typing
that pays for itself, data containers (dataclasses vs Pydantic), asyncio done right, performance
and profiling, the gotchas that cause production bugs, and the standard library pieces worth
knowing. Web framework detail lives in `backend-fastapi.md`; tests in `testing.md`; databases in
`databases-postgres.md`. Version facts below were checked against docs.python.org,
devguide.python.org and PyPI in December 2026.

## Which version to target

Python ships one feature release each October and supports it for five years (two years of bug
fixes, then security fixes only).

| Branch | Status (Dec 2026) | Released | End of life |
|---|---|---|---|
| 3.15 | bugfix | 2026-10-09 | 2031-10 |
| 3.14 | bugfix | 2025-10-07 | 2030-10 |
| 3.13 | security only | 2024-10-07 | 2029-10 |
| 3.12 | security only | 2023-10-02 | 2028-10 |
| 3.11 | security only | 2022-10-24 | 2027-10 |
| 3.10 | **end of life** | 2021-10-04 | 2026-10 |

**The practical floor is now 3.11.** FastAPI dropped 3.10 in 0.162.6 (November 2026),
SQLAlchemy 2.1 needs 3.11+, Starlette and Uvicorn need 3.11+, Django 6.1 needs 3.12+, Pydantic
2.14 needs 3.10+.

| Situation | Target | Why |
|---|---|---|
| New service, Dec 2026 | 3.14 | Mature, every major wheel exists, deferred annotations and t-strings available |
| New service, all deps have 3.15 wheels | 3.15 | Lazy imports, UTF-8 default; check C-extension wheels first |
| Existing service on 3.10 or older | Upgrade now | No security fixes; libraries are dropping it |
| Library you publish | Oldest supported (3.11) up to newest | Test the whole range in CI |
| Docker image | Pin the minor (`python:3.14-slim`), let patch float, rebuild weekly | Patch releases carry security fixes |

On Windows the `py` launcher picks versions: `py -0p` lists installs, `py -3.14 script.py` runs a
specific one. Run scripts you didn't write with `-I` (isolated mode: ignores `PYTHON*` env vars,
the user site directory and the script's directory on `sys.path`), so a stray `json.py` next to
the script can't hijack `import json`.

## What changed that affects code (3.11 to 3.15)

| Version | Changes worth knowing |
|---|---|
| 3.11 | `asyncio.TaskGroup`, `asyncio.timeout()`, exception groups and `except*`, `tomllib`, `datetime.UTC`, `typing.Self`, big speedups (10 to 60 %) |
| 3.12 | Type parameter syntax `def first[T](xs: list[T]) -> T` and `type Alias = ...` (PEP 695); f-strings can nest quotes (PEP 701); `@override` (PEP 698); `itertools.batched`; `distutils` removed; `datetime.utcnow()` deprecated |
| 3.13 | New REPL; experimental free-threaded build (`python3.13t`, PEP 703) and JIT (PEP 744); `warnings.deprecated` (PEP 702); `typing.TypeIs` (PEP 742), `ReadOnly` (PEP 705), TypeVar defaults (PEP 696); `copy.replace`; "dead batteries" removed (`cgi`, `crypt`, `telnetlib`, `imghdr` and others, PEP 594) |
| 3.14 | **Deferred annotations** (PEP 649/749) and the `annotationlib` module; **template strings** `t"..."` (PEP 750); `except A, B:` without brackets when there is no `as` (PEP 758); `SyntaxWarning` for `return`/`break`/`continue` leaving a `finally` (PEP 765); `compression.zstd` (PEP 784); `python -m pdb -p PID` attaches to a running process (PEP 768); free-threaded build officially supported (PEP 779); `concurrent.interpreters` and `InterpreterPoolExecutor` (PEP 734); `python -m asyncio ps PID` / `pstree PID` show live tasks; `uuid.uuid7()` |
| 3.14 trap | `multiprocessing` and `ProcessPoolExecutor` default to **forkserver** on Linux and other Unix (not macOS). Code that relied on `fork` inheriting globals, open connections or lambdas now fails to pickle. Request `fork` explicitly with `get_context("fork")` only if you understand the thread-safety cost |
| 3.14.5 | The incremental garbage collector shipped in 3.14.0 was reverted to the 3.13 generational GC after memory-pressure reports. If a 3.14.0 to 3.14.4 deployment showed memory growth, upgrade the patch first |
| 3.15 | Explicit lazy imports with the `lazy` keyword (PEP 810); **UTF-8 is the default encoding** (PEP 686); built-in `frozendict` (PEP 814) and `sentinel` (PEP 661); `profiling` package with the Tachyon sampling profiler (`profiling.sampling`, PEP 799), `profile` module deprecated; `*`/`**` unpacking in comprehensions (PEP 798); `TypedDict` extra items (PEP 728); `TypeForm` (PEP 747); `re.prefixmatch()` as the explicit name for `re.match()` |

Deferred annotations matter for anyone with "forward reference" problems: on 3.14 a method can
annotate `other: Node` inside `class Node` without quotes. They also change a trap. **Libraries
that read annotations at runtime (Pydantic, FastAPI, SQLAlchemy's `Mapped[...]`, `dataclasses`
for `ClassVar` and `InitVar`) still need every name to exist when they build the model.** A type
imported only under `if TYPE_CHECKING:` passes the type checker and then fails when the model is
built. Keep runtime-used types as real imports.

```python
# Python 3.14+. Run with: py -3.14 -I demo.py
import annotationlib
from html import escape
from string.templatelib import Interpolation, Template

def render_html(tpl: Template) -> str:
    return "".join(
        escape(str(part.value)) if isinstance(part, Interpolation) else part
        for part in tpl
    )

name = "<script>alert(1)</script>"
print(render_html(t"<p>Hello {name}</p>"))   # <p>Hello &lt;script&gt;...</p>

class Node:
    def link(self, other: Node) -> Node:        # no quotes needed on 3.14
        return other

print(annotationlib.get_annotations(Node.link, format=annotationlib.Format.STRING))
```

T-strings matter for security: an f-string has already become a `str` by the time a function sees
it, so nothing can escape the inserted values. A t-string hands the function the pieces, so an
HTML, SQL or shell helper can escape or parameterise each value. SQLAlchemy 2.1 accepts t-strings
for SQL on 3.14+. Until your libraries accept them, keep using bound parameters.

## Project setup and packaging

**Use one tool for environments, locking and running.** In 2026 that is usually **uv** (Astral,
written in Rust, very fast); Poetry, PDM and Hatch remain workable. The rule matters more than the
tool: one `pyproject.toml`, one committed lock file, one virtual environment per project, nothing
installed into the system Python.

```bash
uv init myservice && cd myservice
uv python pin 3.14          # writes .python-version
uv add fastapi "sqlalchemy[asyncio]" psycopg   # updates pyproject.toml and uv.lock
uv add --dev pytest ruff
uv run pytest               # runs inside the project venv, syncing first
uv sync --frozen            # in CI and Docker: install exactly the lock, fail if stale
```

| Need | Do | Trap |
|---|---|---|
| Reproducible installs | Commit the lock file; install with `--frozen` / `--locked` in CI and Docker | A `requirements.txt` without pins installs a different set every build |
| Dev-only tools | `[dependency-groups]` (PEP 735) or `uv add --dev` | Test tools shipped in the production image grow it and the attack surface |
| Declared Python range | `requires-python = ">=3.12"` in `[project]` | Too loose and users install on a version you never tested |
| Installing on Debian/Ubuntu system Python | Don't; use a venv | `pip install` there fails with `externally-managed-environment` (PEP 668) by design |
| Running pip | `python -m pip`, never a bare `pip` | Bare `pip` may belong to a different interpreter than `python` |
| Standard lock format | `pylock.toml` (PEP 751, accepted 2025) | Tool support is still uneven; uv can export one |
| Private or internal package names | Pin the index per package | **Dependency confusion**: a public package with your internal name wins if the resolver checks PyPI first. See `security.md` |

**Docker:** copy `pyproject.toml` and the lock first, install, then copy the code, so dependency
layers cache. Set `PYTHONUNBUFFERED=1` (or logs appear late or never when the container dies) and
`PYTHONDONTWRITEBYTECODE=1`. Run as a non-root user. More in `devops-infrastructure.md`.

**Lint and format with Ruff** (`ruff check`, `ruff format`). It replaces flake8, isort and Black
for most teams. Enable at least the pyflakes (`F`), bugbear (`B`), and `UP` (pyupgrade) rule sets;
`F821` (undefined name) and `F401` (unused import) catch real breakage after a refactor, and
`B006` catches mutable defaults.

## Typing that pays

Types are a test suite that runs on every keystroke. Spend the effort at boundaries: function
signatures, public APIs, data that crosses a network or a process.

| Situation | Use | Avoid |
|---|---|---|
| Optional value | `str \| None` and handle `None` | `Optional` everywhere with no check |
| Unknown JSON | `object` or `Any` at the edge, then validate into a model | Passing `dict[str, Any]` through five layers |
| Dict-shaped data you don't own (JSON, kwargs) | `TypedDict` (with `NotRequired`, `ReadOnly`) | Bare `dict` |
| "Anything with a `.read()`" | `Protocol` | Inheritance just to satisfy a type |
| Generic helper | `def first[T](xs: Sequence[T]) -> T` (3.12+) | `TypeVar` boilerplate on new code |
| Narrowing helper | `def is_admin(u: User) -> TypeIs[Admin]` | `cast()`, which silences the checker without checking anything |
| Method that overrides a parent | `@override` | Silent breakage when the parent is renamed |
| Fixed set of strings | `Literal["draft", "sent"]` or `StrEnum` | Free-form strings compared in ten places |

**Type checkers in Dec 2026:** mypy (2.x), pyright/Pylance, and two fast newcomers written in
Rust, Astral's **ty** (1.0 on 1 December 2026) and Meta's **pyrefly**. They disagree on edge
cases; pick one for CI and make it a gate. Turn on strict mode for new modules and ratchet older
ones. `# type: ignore` without an error code hides the next real error on that line too; use
`# type: ignore[code]`.

Type hints are not runtime checks. Data from a request, a file, a queue or an LLM must be
validated (Pydantic, msgspec, attrs with validators) before the types mean anything.

## Data containers: which one

| Need | Use | Because | Watch out for |
|---|---|---|---|
| Internal value object | `@dataclass(slots=True, frozen=True, kw_only=True)` | Cheap, typed, immutable, no dependency | No validation: `Order(qty="3")` is accepted |
| Validating untrusted input or settings | Pydantic v2 `BaseModel` / `pydantic-settings` | Coercion, errors per field, JSON Schema | Lax mode coerces `"42"` to `42`; use `strict=True` where that's wrong |
| Very hot serialisation path | msgspec `Struct` | Faster than Pydantic for plain encode/decode | Smaller feature set |
| Database row | SQLAlchemy model | Identity map, relationships | Don't return ORM objects straight from an API; convert to a response model |
| Tuple with names, read-only | `NamedTuple` | Unpacks like a tuple | Equality compares as a tuple: `Point(1,2) == (1,2)` |

**Pydantic v2 essentials** (2.14 current, October 2026; v1 does not work on Python 3.14+):
`model_validate()` (not `parse_obj`), `model_dump()` and `model_dump_json()` (not `.dict()`),
`model_config = ConfigDict(...)` (not `class Config`), `@field_validator` and
`@model_validator` (not `@validator`). `model_dump()` keeps Python types (`Decimal`, `datetime`);
`model_dump(mode="json")` gives JSON-safe values. For PATCH endpoints use
`model_dump(exclude_unset=True)` so "field omitted" and "field set to null" stay different.

```python
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class InvoiceIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    customer_id: int
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    note: str | None = None

inv = InvoiceIn.model_validate({"customer_id": "42", "amount": "19.99"})
assert inv.customer_id == 42                              # lax mode coerced the string
assert inv.model_dump(mode="json")["amount"] == "19.99"   # Decimal kept exact as a string
try:
    InvoiceIn.model_validate({"customer_id": 1, "amount": 5, "amout": 6})
except ValidationError as e:
    print([err["type"] for err in e.errors()])            # ['extra_forbidden'] catches the typo
```

`extra="forbid"` turns a client's misspelled field into a 422 instead of a silently ignored value.

## asyncio done right

Async helps when a process spends its time waiting on many sockets. It does not make CPU work
faster, and one blocking call stalls every request on that event loop.

**Rules:**

1. **Never block the loop.** No `requests`, `time.sleep`, sync database drivers, large file reads
   or heavy CPU inside `async def`. Use async libraries (httpx, asyncpg, psycopg async), or push
   the call to a thread with `await asyncio.to_thread(fn, ...)`, or CPU work to a process pool.
2. **Prefer `asyncio.TaskGroup` over `gather`.** If one child fails, a TaskGroup cancels the
   others and raises an `ExceptionGroup`. `gather` without `return_exceptions` raises the first
   error and leaves the other tasks running unattended.
3. **Keep a reference to every task.** The event loop holds tasks weakly; a fire-and-forget
   `asyncio.create_task(...)` with no saved reference can be garbage-collected mid-flight. Use a
   TaskGroup, or store tasks in a set and discard them in a done callback.
4. **Put a timeout on every network wait** with `async with asyncio.timeout(seconds):`.
5. **Bound concurrency** with `asyncio.Semaphore` so 10,000 queued items don't open 10,000
   connections.
6. **Don't swallow `CancelledError`.** `except Exception` no longer catches it (it derives from
   `BaseException` since 3.8), but `except BaseException` or a bare `except:` does, and breaks
   timeouts and shutdown. If you catch it to clean up, re-raise.
7. **One `asyncio.run()` per program**, at the top. Calling it inside a running loop raises.

```python
import asyncio, time

async def fetch(i: int) -> int:
    await asyncio.sleep(0.01 * i)
    if i == 3:
        raise ValueError(f"item {i} failed")
    return i

async def main() -> None:
    try:
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(fetch(i)) for i in range(5)]
    except* ValueError as eg:
        print("failed:", [str(e) for e in eg.exceptions])   # the slower sibling was cancelled

    sem = asyncio.Semaphore(2)
    async def limited(i: int) -> int:
        async with sem:
            return await fetch(i)

    async with asyncio.timeout(1.0):
        results = await asyncio.gather(*(limited(i) for i in (0, 1, 2)))
        await asyncio.to_thread(time.sleep, 0.05)           # a blocking SDK call, off the loop
    print(results)

asyncio.run(main())
```

**Finding a blocked loop:** run with `asyncio.run(main(), debug=True)` (or `PYTHONASYNCIODEBUG=1`);
it logs any callback that holds the loop longer than 100 ms. On 3.14, `python -m asyncio pstree
PID` shows what a live process is awaiting, and `py-spy dump --pid PID` shows the Python stack of
every thread without stopping it.

### Which concurrency model

| Work | Use | Notes |
|---|---|---|
| Many network calls, one process | asyncio | Every library in the path must be async |
| A few blocking I/O calls, sync codebase | `ThreadPoolExecutor` | The GIL is released during I/O |
| CPU-bound pure Python | `ProcessPoolExecutor` | Arguments and results must pickle; 3.14 forkserver default |
| CPU-bound with NumPy, polars, hashing | Threads often suffice | Those release the GIL internally |
| CPU-bound threads without the GIL | Free-threaded build (`python3.14t`) | Officially supported since 3.14; single-thread code runs about 5 to 10 % slower; every C extension needs a free-threaded wheel. Measure before switching |
| Isolation inside one process | `concurrent.interpreters` (3.14) | New; limited object sharing |

See `concurrency-distributed.md` for races and locks.

## Performance and profiling

**Measure before changing anything.** Most slow Python services are slow because of I/O
patterns (N+1 queries, sequential HTTP calls, no connection pooling), not the interpreter.

| Question | Tool |
|---|---|
| Where does a script spend time? | `python -m cProfile -s cumtime script.py`; view with snakeviz |
| What is a live production process doing? | `py-spy top --pid PID` or `py-spy record -o out.svg --pid PID` (sampling, no restart, low overhead) |
| On 3.15 without extra installs | The stdlib Tachyon sampling profiler in `profiling.sampling` |
| Memory growth | `tracemalloc` snapshots compared over time; memray for allocation flame graphs |
| Slow startup | `python -X importtime -c "import app" 2> imports.txt` |
| Micro-benchmark | `python -m timeit`; pyperf for stable numbers |

Wins in rough order of payoff: fix the algorithm or the query (see
`algorithms-data-structures.md`, `performance-scaling.md`); batch I/O; use sets and dicts for
membership; move numeric loops into NumPy or polars; cache pure functions with
`functools.cache`; `"".join(parts)` over `+=` in loops; only then think about Cython, Rust
(PyO3) or the experimental JIT.

## Gotchas that reach production

| Trap | What happens | Fix |
|---|---|---|
| Mutable default argument `def f(x, acc=[])` | The default is built once at definition time and shared by every call | Default `None`, create inside |
| Late-binding closures in loops | `[lambda: i for i in range(3)]` all return 2 | Bind now: `lambda i=i: i` |
| Naive datetimes | `datetime.now()` has no zone; comparing it with an aware one raises `TypeError`; storing it loses the offset | `datetime.now(UTC)`; store UTC (`timestamptz`), convert at display. `utcnow()` is deprecated since 3.12 |
| DST arithmetic | Adding a `timedelta` to an aware datetime is **wall-clock** arithmetic in that zone | Do elapsed-time arithmetic in UTC (example below) |
| `zoneinfo` on Windows | `ZoneInfoNotFoundError`: Windows has no IANA database | Add the `tzdata` package to dependencies |
| Default file encoding before 3.15 | Windows uses the locale code page (cp1252), so a UTF-8 file reads as mojibake or raises | Always pass `encoding="utf-8"` to `open()`, `read_text()`, `subprocess` text mode |
| Floats for money | `0.1 + 0.2 != 0.3` | `Decimal("0.10")` from a string, never `Decimal(0.1)`; or integer cents. See `math.md` |
| `round(2.5) == 2` | Python rounds half to even | `Decimal.quantize(Decimal("0.01"), ROUND_HALF_UP)` for invoices |
| `is` for value comparison | `x is 1000` depends on interpreter caching | `==` for values; `is` only for `None` and sentinels |
| Module named like the stdlib | Your `random.py`, `json.py` or `email.py` shadows the real one | Rename; run untrusted scripts with `-I` |
| Import cycles | `ImportError: cannot import name ... (most likely due to a circular import)` | Move shared types to a lower module; import inside the function as a last resort; 3.15 `lazy import` |
| `except:` or `except BaseException:` | Catches `KeyboardInterrupt`, `SystemExit`, `CancelledError` | Catch the narrowest exception you can handle; log with `logger.exception` |
| `return` inside `finally` | Silently discards the in-flight exception (`SyntaxWarning` since 3.14) | Never return from `finally` |
| `assert` for validation | Removed under `python -O` | Raise a real exception |
| Mutating a list while iterating | Skips items | Iterate over a copy or build a new list |
| Shallow copies | `copy.copy` or `list(x)` shares nested objects | `copy.deepcopy` or immutable data |
| `pickle.loads`, `yaml.load`, `eval` on untrusted data | Remote code execution | JSON, `yaml.safe_load`, `ast.literal_eval`. See `security.md` |
| `subprocess.run(cmd, shell=True)` with user input | Command injection | Pass a list of arguments, `shell=False` |
| `random` for tokens | Predictable | `secrets.token_urlsafe(32)`; compare secrets with `hmac.compare_digest` |
| f-strings in log calls | Formatting cost paid even when the level is off; breaks log aggregation by message | `logger.info("user %s", uid)` |
| Missing `PYTHONUNBUFFERED=1` in containers | Logs lost on crash | Set it in the image |

```python
# Run with: py -I demo.py (needs the tzdata package on Windows)
from datetime import datetime, timedelta, UTC
from zoneinfo import ZoneInfo

tz = ZoneInfo("America/Toronto")
start = datetime(2026, 11, 1, 0, 30, tzinfo=tz)        # clocks fall back at 02:00
later = start + timedelta(hours=3)                      # wall clock: 03:30
assert later - start == timedelta(hours=3)              # same-zone subtraction is wall clock too
assert later.astimezone(UTC) - start.astimezone(UTC) == timedelta(hours=4)  # really 4 hours
real = (start.astimezone(UTC) + timedelta(hours=3)).astimezone(tz)
assert (real.hour, real.minute) == (2, 30)              # 3 real hours later it is 02:30 EST
```

A shift that "starts at 00:30 and lasts 3 hours" ends at 02:30 or 03:30 depending on which
question you are answering. Decide which one the business means, then write the test for the DST
weekend. More in `math.md` (dates and time zones).

## Standard library pieces worth knowing

| Module | Use it for |
|---|---|
| `pathlib` | Paths that work on Windows and Linux; `Path.read_text(encoding="utf-8")` |
| `dataclasses` | Value objects; `replace()` for modified copies |
| `functools` | `cache`, `lru_cache(maxsize=...)`, `cached_property`, `partial`, `singledispatch` |
| `itertools` | `batched` (3.12+), `pairwise`, `groupby` (input must be sorted by the key first), `chain`, `islice` |
| `collections` | `Counter`, `defaultdict`, `deque(maxlen=...)` as a ring buffer |
| `contextlib` | `contextmanager`, `asynccontextmanager`, `ExitStack`, `suppress` |
| `enum` | `StrEnum` for values that go to JSON or a database |
| `zoneinfo`, `datetime` | Time zones without third-party libraries (plus `tzdata` on Windows) |
| `decimal`, `fractions` | Exact money and ratios |
| `secrets`, `hmac`, `hashlib` | Tokens, signature checks (webhooks), hashing. Passwords need argon2 or bcrypt, not raw `hashlib` |
| `heapq`, `bisect` | Priority queues, sorted inserts and range lookups |
| `graphlib.TopologicalSorter` | Dependency ordering, with cycle detection |
| `concurrent.futures` | Thread and process pools with one interface |
| `logging` | Configure once at the entry point; libraries only call `getLogger(__name__)` |
| `tomllib` | Read TOML config (read-only) |
| `sqlite3` | Local storage, tests, small tools |
| `uuid` | `uuid7()` (3.14+) gives time-ordered ids that index well; `uuid4()` for unguessable ids |
| `shlex`, `textwrap`, `difflib` | Safe shell quoting, text layout, diffs |
| `statistics` | Mean, median, quantiles without NumPy |

## Reviewing Python code: quick checklist

- Does anything block an event loop? Any `requests`, `time.sleep`, or sync driver in `async def`?
- Is every datetime aware, stored in UTC, and is DST tested where durations matter?
- Are inputs validated at the boundary, with unknown fields rejected where typos are likely?
- Every `open()` and text subprocess call has `encoding="utf-8"`?
- Exceptions: narrow catches, logged with stack traces, nothing swallowed?
- Money in `Decimal` or integer cents?
- Dependencies pinned in a lock file, installed with `--frozen` in CI?
- New code type-checks in strict mode; `Any` and `cast` justified?
- Would `scripts/repo_map.py` show this module growing past the size where it should split?

Related: `backend-fastapi.md`, `testing.md`, `performance-scaling.md`,
`concurrency-distributed.md`, `security.md`, `data-engineering.md`.
