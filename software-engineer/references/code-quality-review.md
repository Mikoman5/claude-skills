# Code quality and code review

Last checked: December 2026. What good code is and how to judge it: simplicity, naming, functions
and modules, error handling, refactoring without breaking things, a code review method that
puts correctness first, comments, and technical debt. Mostly language-neutral; examples use
Python and TypeScript. For tests see `testing.md`; for security review see `security.md`; for
module boundaries at system scale see `architecture-design.md`.

## What good code is, in priority order

1. **Correct.** Does what it claims for every input it will meet, including the empty, the huge,
   the duplicate, the null and the concurrent.
2. **Clear.** A competent reader new to it can tell what it does and why in one pass.
3. **Easy to change safely.** Changes stay local; tests catch breakage; there's one place to
   edit for each decision.
4. **Fast enough.** Measured against a real requirement, not imagined.

Clever code fails 2 and 3. Speculative "flexible" code fails 2 and usually 1, because the
unused paths are never tested.

## Simplicity and YAGNI

YAGNI ("you aren't gonna need it"): don't build for requirements you don't have yet. The cost of
a speculative abstraction is paid every day by every reader; the benefit arrives only if your
guess about the future was right, and it usually wasn't.

Heuristics:
- **Write the minimum code that solves the stated problem.** If you wrote 200 lines and it could
  be 50, rewrite it.
- **Three before abstracting.** Duplicate once; extract on the third copy, when you can see what
  actually varies. A wrong abstraction is harder to remove than duplication.
- **No configuration nobody asked for.** Every flag doubles the states to test.
- **No error handling for impossible cases.** Handle the failures that can happen (network,
  bad input, missing rows); let genuine programmer errors crash loudly.
- **Prefer boring.** The standard library, the framework's normal way, a plain function. A
  pattern from a book needs a reason specific to this code.
- **Delete code.** Unused code is still read, still upgraded and still breaks builds.

Ask: would a senior engineer reading this say it's overcomplicated? If you have to explain why
the structure exists, the structure probably shouldn't.

## Naming

Names are the main documentation. A good name makes the comment unnecessary.

| Rule | Bad | Better |
|---|---|---|
| Say what it is in the domain, not its type | `data`, `obj`, `list2`, `info` | `unpaid_invoices`, `crew_member` |
| Booleans read as yes/no questions | `flag`, `status_check` | `is_active`, `has_paid`, `should_notify` |
| Functions say what they do or return | `process()`, `handle()` | `send_reminder()`, `next_visit_date()` |
| Units in the name when the type doesn't carry them | `timeout`, `price` | `timeout_seconds`, `price_cents` |
| One word per concept across the codebase | `customer`, `client`, `account` for the same thing | pick one |
| Length matches scope | `i` for a 3-line loop is fine; `i` for a module global is not | |
| Don't lie | `get_user()` that creates one if missing | `get_or_create_user()` |

A name you can't find is a smell: if you can't name a function, it probably does two things.

## Functions and modules

- **One job per function, at one level of abstraction.** A function that parses a request,
  checks permissions, writes the database and sends an email is four functions and a fifth that
  calls them.
- **Deep modules beat shallow ones** (John Ousterhout's term): a simple interface hiding a lot of
  work is good. Many tiny pass-through wrappers add interface without hiding anything.
- **Pure core, effects at the edges.** Keep calculations (pricing, scheduling rules, validation)
  in functions that take values and return values; do I/O (database, HTTP, clock, randomness)
  in a thin outer layer. The core becomes trivially testable.
- **Pass in what you depend on.** The current time, a database session, an HTTP client: as
  arguments or injected dependencies, not reached for globally. That is what makes code testable
  without patching.
- **Arguments:** more than about four suggests a missing object. Boolean arguments
  (`render(True, False)`) are unreadable at the call site; use keyword-only arguments or two
  functions.
- **Return early** for guard cases instead of nesting the happy path five levels deep.
- **Dependency direction:** low-level modules never import high-level ones (a shared service
  must not import from a web route module). Cycles are a design bug, not an import-order puzzle.
- **File size:** no hard rule, but a file over roughly 1,000 lines usually mixes concerns. Split
  by domain (invoices, scheduling), not by kind (all models, all helpers).

## Error handling

| Do | Because |
|---|---|
| Validate at the boundary (request body, file import, webhook, env vars at startup) and trust inside | One place checks; the core doesn't repeat defensive checks everywhere |
| Fail fast and loudly on programmer errors | A crash with a traceback is found in minutes; a silently wrong value is found by a customer |
| Catch the narrowest exception you can handle | `except Exception` also catches your typo's `NameError` |
| Either handle an error, or add context and re-raise | Logging and re-raising the same error at every layer produces five copies of one problem |
| Keep the cause when wrapping (`raise AppError(...) from e` in Python, `new Error(msg, { cause })` in JavaScript) | The original traceback is the evidence |
| Retry only idempotent operations, with backoff and a limit | Retrying a non-idempotent payment charges twice (see `apis-integrations.md`) |
| Release resources with `with` / `try...finally` / `using` | Leaked connections and locks outlive the error |
| Return user-safe messages, log details | Stack traces and SQL in responses leak internals (see `security.md`) |

Never:

```python
try:
    sync_invoices()
except Exception:
    pass   # the bug report will say "invoices just stopped syncing" months from now
```

If an error is truly ignorable, catch the specific type and say why in a comment. In
JavaScript, a promise without `await` or `.catch()` loses its error entirely; lint rules such as
`no-floating-promises` (typescript-eslint) catch that.

**Errors as values vs exceptions.** Go and Rust return errors; Python and JavaScript throw. In
throwing languages, use exceptions for failures and return values for expected outcomes
("customer not found" from a search can be `None`; "database unreachable" is an exception).

## Refactoring safely

Refactoring means changing structure without changing behaviour. The risk is that behaviour
changes anyway and nobody notices.

1. **Tests first.** If the code has none, write characterisation tests: tests that record what
   it does now, right or wrong. Fix wrong behaviour in a separate change.
2. **Small steps, each one green.** Rename, then move, then extract. Run tests after each.
3. **Separate refactor commits from behaviour changes.** A reviewer can check a pure move in
   seconds if it's alone; mixed with a fix, neither gets reviewed properly.
4. **Use the tools.** IDE rename and move refactorings update every reference; search-and-replace
   by hand misses dynamic uses.
5. **Mechanical moves need mechanical checks.** After moving code between files, check for names
   used but no longer defined (lint `no-undef` in JavaScript; a static checker such as Ruff,
   Pyflakes or a type checker in Python) and imports no longer used. **An import that looks
   unused can be load-bearing:** a test may monkeypatch through it (`patch("app.routes.send_email")`
   only works if `app.routes` imports `send_email`). Search the tests before deleting it.
6. **Snapshot the public surface.** For an API, dump the list of routes before and after and
   diff it; for a library, the exported names. Unintended diffs are bugs.
7. **Strangler approach for big rewrites:** route a slice of traffic or one feature to the new
   code, keep the old path working, delete the old one when nothing uses it. Big-bang rewrites
   usually ship late and lose behaviour nobody documented.

## Code review: the method

Review is the cheapest place to catch a bug. It's also where most teams waste effort arguing
about style while the null-pointer goes through. **Correctness first, style last, and style
mostly belongs to the formatter and linter.**

### Before reading the code

- **Read the description.** What problem, what approach, how was it tested? If you can't tell
  what the change is for, ask before reviewing; you can't judge correctness without intent.
- **Check the size.** Review quality drops sharply on big diffs; a few hundred changed lines is a
  practical ceiling for a careful review. Ask for a split (refactor, then behaviour) rather than
  skimming.
- **Read the tests first.** They tell you what the author thinks the change does. Missing tests
  for a behaviour change is the first comment.

### The correctness pass

Go through the diff asking, for each change:

- **Does it do what the description says?** Trace one real input through it end to end.
- **Edge cases:** empty, one, many, very large; null or missing; duplicates; zero and negative
  numbers; Unicode and accents; leading or trailing spaces; time zones, DST and month ends;
  first run (no data yet) and the hundredth.
- **Failure paths:** what happens when the database, the network or the third party fails
  halfway? Is anything left half-written? Is a transaction wrapping the steps that must succeed
  together?
- **Concurrency:** two requests at once, a retried webhook, a double-clicked button, a job
  running while a user edits the same row.
- **Data:** migrations reversible and safe on a large table (see `databases-postgres.md`);
  defaults for existing rows; every query filtered to the right tenant or user.
- **Security:** authorisation on every new endpoint (who may call it, for which records?), input
  reaching SQL, shell, templates or file paths, secrets in code or logs.
- **Contracts:** does a changed function signature, response shape or event format break callers
  that aren't in the diff?

### Read what isn't in the diff

The diff shows the lines that changed, not the lines that should have. The worst bugs hide
outside it.

- **Find every caller** of a changed function (`grep` or "find references"). A changed default or
  return type breaks code the author never opened.
- **Find the other copies.** A fix to one of three duplicated validators leaves two broken.
- **Check what the change makes unused** and what now needs updating: docs, config, feature flags,
  the frontend for an API change, translations, help text.

### Don't trust the green tick

**A green build proves only what the tests check.** Ask:
- Would these tests fail if the change were reverted? If not, they don't test it.
- Do the tests assert behaviour, or only that a mock was called with what the code passes it?
- Do the tests use realistic data (accents, nulls, many rows, more than one tenant)?
- Was it checked against real data or a real screen, not only the suite?

### The quality pass

Only after correctness: naming, structure, duplication, simplicity (is there a much smaller way?),
dead code, comments that explain why, consistency with surrounding code. Don't ask for changes
that match your taste but not the codebase's conventions.

### Writing review comments

- **Label severity:** *blocking* (must fix: bug, security, data loss), *should* (fix unless
  there's a reason), *nit* (optional), *question* (I don't understand; may be fine).
- **Say why and suggest a fix:** "This loses the update if two requests arrive together; an
  atomic `UPDATE ... SET n = n + 1` avoids it" beats "race condition?".
- **Ask instead of accusing** when unsure: "What happens here if `email` is None?"
- **Comment on the code, never the person.** Praise good solutions too; it tells people what to
  repeat.
- **Approve with nits** when only nits remain. Blocking a correct change over taste slows the
  team and teaches nothing.

### Reviewing your own change

Before asking anyone, read your own diff as a stranger would. You'll find debug prints, leftover
experiments, files changed by accident, and missing tests. Check `git status` and `git diff
--staged` for files you didn't mean to include (a parallel task or generated file bleeding in).
Every changed line should trace to the request; revert drive-by "improvements" to unrelated code
and mention them instead.

### Reviewing AI-generated code

Generated code is fluent, so it looks more right than it is. Check specifically for:
- **Invented APIs:** functions, parameters, flags or config keys that don't exist, or existed in
  an older version. Check the docs for the version in the lockfile.
- **Plausible but wrong logic:** off-by-one boundaries, inverted conditions, wrong time zone
  handling, rounding on money.
- **Broad `try/except` that hides failures,** and fallbacks that return fake data on error.
- **Unrequested scope:** extra abstractions, configuration, refactors of unrelated code.
- **Tests that test the mock,** or assertions loosened until they pass.
- **Duplicated helpers** that already exist elsewhere in the codebase under another name.

## Review checklist (copy this)

```
[ ] I understand what this change is for and how it was tested
[ ] Traced one real input end to end
[ ] Edge cases: empty / one / many / null / duplicate / Unicode / time zone / boundaries
[ ] Failure halfway leaves consistent data (transactions, idempotency)
[ ] Concurrency: double submit, retries, parallel jobs
[ ] Authorisation and tenant scoping on every new query and endpoint
[ ] No secrets, personal data or stack traces in code, logs or responses
[ ] Callers and other copies outside the diff still correct
[ ] Migrations safe and reversible; existing rows handled
[ ] Tests would fail without the change; realistic data
[ ] No dead code, debug output or unrelated edits
[ ] Names and structure clear; simplest version that works
[ ] Docs, help text, config and changelog updated where behaviour changed
```

## Comments and documentation

- **Comment why, not what.** The code says what. The comment says why it's done this unusual
  way, what bug it prevents, which constraint forces it, what was tried and failed.
- **Good comment:** `# Square rejects amounts with more than 2 decimals; round before sending.`
  **Useless comment:** `# round the amount`.
- **A comment that has to explain confusing code** is a request to rename or restructure it.
- **Stale comments are worse than none.** Update or delete comments in the code you change.
- **Docstrings for contracts:** what the function promises, what it raises, units, whether it
  mutates arguments, whether it's safe to call twice.
- **Link the reason:** a ticket number or incident next to a surprising guard stops the next
  person from "cleaning it up".
- **Project docs:** a README that gets a new developer running in under an hour; decision
  records for choices someone will question later (see `architecture-design.md`).

## Technical debt

Technical debt is the extra cost of future change caused by shortcuts taken now. Some is a good
trade (ship the experiment, learn, then clean up). The problem is debt nobody tracks.

- **Name it where it lives.** A `TODO` with a ticket and a reason, or a list in the repo. "Fix
  later" with no record is never fixed.
- **Rate it by interest, not by ugliness.** Ugly code nobody touches costs nothing. Messy code
  in the file everyone edits weekly costs hours every week; pay that first.
- **Pay down where you're working.** Improve the code you have to change for the feature, in a
  separate commit. Don't open unrelated files to tidy them; mention them instead.
- **Install guards when you pay it down.** After removing a class of bug (duplicate routes,
  missing tenant filters, undefined names), add a test or lint rule that fails if it comes back.
  Prove the guard works by breaking the code on purpose and watching it fail (see `testing.md`).
- **Ratchets beat bans for legacy code.** If 40 files break a new rule, list them as allowed
  exceptions and fail on any new one; shrink the list over time.
- **Rewrites:** justified when the cost of change is high everywhere and the behaviour is well
  understood and tested. Otherwise refactor in place.

## Smells worth a comment in review

| Smell | Often means |
|---|---|
| Function over about 50 lines or nested more than 3 levels | does several jobs |
| Same `if` on a type or status in many places | a missing polymorphism or lookup table |
| Comment like "don't change this" with no reason | hidden constraint; ask and document it |
| Boolean parameter that switches behaviour | two functions |
| Catch-all `except` / empty `catch {}` | swallowed failures |
| Magic numbers (`86400`, `0.15`) | missing named constant with units |
| Copy-pasted block with one change | extract once a third copy appears |
| Mutable global state | hidden coupling, test pollution, races |
| Time read with `now()` deep inside logic | untestable, time-zone bugs; pass the time in |
| String-building SQL, shell commands or HTML | injection risk (see `security.md`) |
