# Reading screenshots, stack traces, errors, logs and diagrams

Last checked: December 2026. How to get reliable information out of what people paste or
photograph: code in screenshots, stack traces in Python, JavaScript, Java and Go, common error
messages from Nginx, Docker and PostgreSQL, log excerpts, architecture diagrams, database
schemas, and UI screenshots of layout bugs. Also what to ask for when the picture isn't enough.
For what to do once you've read it, see `method-debugging.md`.

## First: privacy and secrets

Screenshots and pasted logs often contain API keys, tokens, passwords, connection strings,
customer names, emails, phone numbers and addresses.

- **Never repeat a secret back,** not even partly, and don't paste it into code, commands or
  searches.
- **If a live secret is visible, say so and tell the person to rotate it,** whether or not it
  matters to the bug. Deleting the message doesn't un-leak it.
- **Ask for redacted copies** when you need more: replace values but keep their shape
  (`sk-...XXXX`, `postgres://user:***@host:5432/db`), because the shape is often the clue.
- **Personal data in logs** is a finding in itself: logs shouldn't hold it (see `security.md`).

## Code in screenshots

Screenshots and photos of screens lose information. Read them, then distrust exactly the parts
that pictures get wrong.

| Trap | What to do |
|---|---|
| Lookalike characters: `l` `1` `I`, `O` `0`, `rn` `m`, `,` `.`, `` ` `` `'` | When an identifier's meaning depends on it, say which reading you assumed |
| Curly quotes and long dashes from a document or chat app (`“ ” ‘ ’ –`) | These break code and shells when copied. If the error is a syntax error near a quote, this is a prime suspect |
| Indentation lost or ambiguous | In Python and YAML, indentation is syntax. Ask for text if structure matters |
| Lines cut off at the edge of the window | Don't guess the rest of a truncated line; say it's cut off |
| Editor squiggles, gutter icons, git markers | Useful evidence: a red squiggle marks where the editor's language server sees an error. Mention it |
| Font ligatures (`!=` shown as `≠`, `=>` as `⇒`) | Read as the ASCII pair |
| Only part of the file visible | Imports, decorators and class context are often off-screen; ask before concluding a name is undefined |
| Line numbers visible | Use them to match the stack trace's line numbers; a mismatch means the screenshot isn't the code that ran |

**Rule: if your answer depends on an exact character, ask for the text.** A pasted text block
beats any screenshot, and a file path plus line range beats both when you can read the repo
directly. For a whole unfamiliar codebase, `scripts/repo_map.py` summarises languages, sizes,
frameworks and test layout before you open files.

## Stack traces

### Which end to read

| Language | Innermost frame (where it failed) | Root cause in chained errors |
|---|---|---|
| **Python** | **bottom** ("most recent call last") | the **first** traceback block in the chain |
| **JavaScript / Node** | **top** | `cause` property (printed as `[cause]:` in Node) |
| **Java / Kotlin** | **top** | the **last** `Caused by:` block |
| **Go** | top of the panicking goroutine | errors wrapped with `%w`: the message reads outermost first, innermost last |
| **C# / .NET** | top | `---> ` inner exception, innermost last |

**The useful frame is usually the deepest one in the user's own code,** not inside the
framework or library. Library frames say *how* it failed; your frame says *why* (what you passed
in).

### Python specifics

- "During handling of the above exception, another exception occurred": a **second** error
  happened inside an `except` or `finally` block. The first block is the original problem; the
  second is often a bug in the error handling itself.
- "The above exception was the direct cause of the following exception": deliberate wrapping
  with `raise NewError(...) from e`. Again, the first block is the root.
- **Exception groups** (Python 3.11+, from `asyncio.TaskGroup` and `except*`): a tree drawn with
  `+-+---` and numbered sub-exceptions. Read every sub-exception; there may be several distinct
  failures.
- A traceback ending in library code with a `KeyError`, `AttributeError: 'NoneType' object has no
  attribute ...` or `ValidationError` is almost always bad input from the caller.
- **Pydantic v2 `ValidationError`** lists each failing field as a path (`body.items.0.price`), the
  error type and the input value. The path is the answer.
- **Uvicorn or Gunicorn logs** show the traceback once per failed request; read the request line
  just above it (method, path, status) to know which endpoint.

### JavaScript specifics

- **Minified traces** (`at e (index-a1b2c3.js:1:48213)`) are useless without source maps. Ask
  for the unminified trace from the dev server, or for source maps to be loaded in DevTools.
- `TypeError: Cannot read properties of undefined (reading 'name')`: the object *before*
  `.name` was undefined. Look for data not loaded yet, a wrong key, or an API response shape
  that changed.
- **React:** "Minified React error #N" in production builds links to a page decoding the message.
  "Too many re-renders" or "Maximum update depth exceeded" means state is set during render or
  in an effect whose dependencies change on every render. "Each child in a list should have a
  unique key prop" is a warning, but wrong keys do cause real bugs (state attached to the wrong
  row).
- `Unhandled promise rejection`: an `async` call without `await` or `.catch()`. The trace may
  not include the caller; search for the function name.

### Java and Go

- Java: skip framework frames (`org.springframework`, `sun.reflect`, `jdk.internal`). `... 42
  more` means frames identical to the enclosing trace, elided.
- Go panics print every goroutine. Find the one marked `panic:` and read its first frames. A
  dump with hundreds of goroutines all blocked on the same channel or mutex is a deadlock or a
  leak.

## Common error messages decoded

### Nginx (reverse proxy in front of the app)

| Status or log line | Means | Look at |
|---|---|---|
| **502 Bad Gateway**, log `connect() failed (111: Connection refused) while connecting to upstream` | Nginx can't reach the app: not running, crashed, wrong port or container name | app container status, restarts, its logs |
| **502**, `upstream prematurely closed connection` | the app died or closed the connection mid-request | app logs at that time; out-of-memory kills |
| **504 Gateway Timeout**, `upstream timed out (110: Connection timed out)` | the app took longer than `proxy_read_timeout` (60 s default) | the slow endpoint, a lock wait, an external call without a timeout |
| **413 Request Entity Too Large**, `client intended to send too large body` | upload over `client_max_body_size` (1 MB default) | raise it for upload routes only |
| **499** (in Nginx logs only) | the client gave up before the response | slow endpoint, or a client timeout shorter than the server's |
| `no live upstreams` | every upstream marked failed | health of all app instances |

### Docker and process exit codes

| Code | Means |
|---|---|
| 0 | clean exit; if the container "stops", its main process simply finished |
| 1 | the app's own error; read the logs |
| 125, 126, 127 | Docker couldn't run the container, command not executable, command not found (often CRLF line endings in an entrypoint script, or a missing binary in a slim image) |
| **137** | SIGKILL (128 + 9): **usually out of memory**. `docker inspect` shows `"OOMKilled": true` when Docker's limit did it |
| 139 | segmentation fault (128 + 11), native code crash |
| 143 | SIGTERM (128 + 15): normal stop request; if it happens unexpectedly, something is restarting the container |

### PostgreSQL (SQLSTATE codes)

Drivers expose a five-character SQLSTATE code; it's more reliable than the message text.

| Code | Name | Usually means |
|---|---|---|
| 23505 | unique_violation | duplicate insert, often a race (see `method-debugging.md`) |
| 23503 | foreign_key_violation | referenced row missing, or deleting a parent with children |
| 23502 | not_null_violation | a required column missing, often a new column without a default |
| 40001 | serialization_failure | retry the transaction (expected under SERIALIZABLE or REPEATABLE READ) |
| 40P01 | deadlock_detected | two transactions locking in opposite orders; Postgres killed one |
| 57014 | query_canceled | `statement_timeout` hit, or cancelled by the client |
| 53300 | too_many_connections | pool sizes add up past `max_connections`; use a pooler (see `databases-postgres.md`) |
| 42P01 / 42703 | undefined_table / undefined_column | migration not applied in this environment, wrong schema or `search_path` |
| 25P02 | in_failed_sql_transaction | an earlier statement failed in this transaction; the real error is the one before |

A query that returns **zero rows with no error** when rows obviously exist often means row-level
security filtered them: the session lacks the tenant setting or uses a role the policy
excludes.

### Browser network errors

- **"Blocked by CORS policy"** in the console often hides a different failure: a 500, 502 or 504
  error page from the server or Nginx usually lacks CORS headers, so the browser reports CORS
  instead of the real status. Check the Network tab for the actual response first.
- `net::ERR_CERT_*`: certificate problems. On a developer's machine, antivirus TLS interception
  is a frequent cause.
- `Mixed Content`: an HTTPS page calling an HTTP URL.
- A request that never appears in the Network tab never left the page: a JavaScript error
  before it, a service worker answering it, or an ad blocker.

## Logs

When someone pastes a log excerpt:

1. **Establish the time zone** of each source. App logs in UTC and a database in local time can
   look like effects before causes.
2. **Find the first error,** not the loudest or the last. Cascades produce hundreds of
   follow-on errors.
3. **Follow one request** by request ID, trace ID or user ID across services.
4. **Look for what's absent:** a request in the Nginx log but not the app log; a job that logged
   "started" but never "finished".
5. **Check the rate.** One error in a million requests and a sudden burst of 5,000 have
   different causes. Ask for counts over time, not one line.
6. **Repeated identical lines with growing timestamps** (retry loops, reconnects) usually mean a
   dependency is down; the first occurrence has the real reason.
7. **Warnings before the error** (pool exhausted, slow query, disk 95 % full, certificate expiring)
   are often the cause.

If the excerpt is too short, ask for the minute before the first error, from every service
involved, plus deploy and restart times.

## Architecture diagrams

Boxes and arrows hide the parts that fail. When reading one:

- **What does each arrow mean?** A synchronous call, a message on a queue, a database read, a
  data copy? Ask if unlabelled; the failure behaviour differs completely.
- **Where is the state?** Every database, cache, queue and file store. Who owns writes to each?
- **What's missing:** authentication between services, retries and timeouts, queues for slow
  work, the background scheduler, backups, monitoring, the CDN, DNS, secrets storage, the
  third-party APIs. Missing boxes are where outages come from.
- **Single points of failure:** one database, one server, one region, one API key.
- **Trust boundaries:** where does untrusted input enter, and is it validated there?
- **Multi-tenant systems:** where is the tenant decided, and does every arrow carry it?

Then check the diagram against the code or the deployment config (`docker-compose.yml`, Nginx
config); diagrams drift and the code wins.

## Database schemas and ER diagrams

| Look for | Why |
|---|---|
| Cardinality marks (crow's foot = many; bar = one; circle = optional) | Wrong cardinality means wrong joins and duplicated totals |
| Foreign keys without an index on the referencing column | Postgres doesn't create one automatically; joins and parent deletes get slow |
| Nullable columns that the business says are required | Bugs downstream; add `NOT NULL` with a migration plan |
| Money as `float` or `double` | Rounding errors; use `numeric` or integer cents (see `math.md`) |
| Timestamps without time zone | Ambiguous across DST; prefer `timestamptz` |
| Missing unique constraints on natural keys (email per tenant, invoice number per tenant) | Duplicates under race conditions |
| `tenant_id` missing on a child table in a multi-tenant schema | Isolation then depends on every query remembering a join |
| Status strings without a check constraint or enum | Typos become states |
| Many-to-many without a join table, or a comma-separated ID column | Can't index or constrain it |

Ask for the actual DDL (`pg_dump --schema-only`, or the migration files) when details matter;
diagram tools often omit indexes, constraints and defaults.

## UI screenshots of layout and theme bugs

A screenshot shows the symptom; the cause is in CSS you can't see. Read it carefully, then ask
for the minimum extra context.

What to note from the picture:
- **Viewport and device:** phone or desktop, approximate width, browser (Safari renders
  differently), zoom level, light or dark mode.
- **Exactly what's wrong:** text overflowing its card, a field poking past the edge, rows whose
  checkboxes don't line up, a dark box on a light page, text the same colour as its background,
  content hidden behind a fixed header or the phone's home indicator.
- **What's repeated:** if one row in a list is misaligned, compare it to the others; the
  difference (a long name, an optional field shown) is the trigger.

Common causes by symptom:

| Symptom | Likely cause | Fix direction |
|---|---|---|
| Input or text pushes past the card edge | grid track `1fr` grows to its widest child's minimum content | use `minmax(0, 1fr)`; `min-width: 0` on flex children |
| Long word or URL breaks the layout | no wrapping for unbroken strings | `overflow-wrap: anywhere` on that element |
| Horizontal scroll on phones | an element with a fixed width or `100vw` plus padding | find it in DevTools; use `max-width: 100%` |
| Rows misaligned when some show optional fields | each row is its own flex layout with a spacer | one shared grid for all rows |
| Dark panel in light mode (or white flash in dark) | hard-coded colours instead of theme tokens | use the shared CSS variables (see `frontend-react.md`) |
| Content under the notch or home bar on iPhone | missing safe-area insets | `env(safe-area-inset-*)` with `viewport-fit=cover` |
| Modal cut off or not scrollable on phones | `height: 100vh` on mobile | `100dvh`, and scroll inside the modal |
| Text blurry or tiny on one device | images or canvas not scaled for device pixel ratio | size assets for 2x and 3x |
| Looks right after reload, wrong after navigation | state or CSS from the previous screen leaking | check for global selectors and unmounted styles |

What to ask for when the picture isn't enough:
- The **element's computed styles** from DevTools (right-click, Inspect, Computed tab), or the
  component's CSS.
- The **same screen at another width and in the other theme,** to see whether the bug follows
  the content or the layout.
- **The data shown,** since overflow bugs depend on the longest real value.
- A **screen recording** for anything involving animation, scrolling, hover or timing.
- The **browser and version**, and whether a hard refresh changes it (a stale service worker or
  cached CSS can make a fixed bug persist on one device).

## What to ask for, by situation

| They sent | Ask for (if needed) |
|---|---|
| Error message only | the full stack trace as text, the command or request that triggered it, versions |
| Stack trace | the code at the deepest frame in their own code, the input that triggered it |
| "It doesn't work" | expected vs actual, steps to reproduce, when it last worked, what changed since |
| One log line | the minute before the first error from every involved service, in UTC |
| Screenshot of code | the text, with file path and surrounding lines |
| Screenshot of a broken screen | viewport width, browser, theme, the data shown, and DevTools computed styles |
| Architecture diagram | the deployment config or compose file, what each arrow means |
| Schema diagram | the DDL or migrations, row counts of the big tables, the slow query |
| Performance complaint | timings (p50, p95), `EXPLAIN (ANALYZE, BUFFERS)` output, the request in the Network tab |

Ask for everything you need in **one message,** prioritised, and say what you'll do with each.
Five rounds of single questions wear people out. If you can make progress without the extra
detail, give the best answer from what you have, state your assumptions, and say what would
confirm it.
