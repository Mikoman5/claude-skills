# Backend: FastAPI, Pydantic and SQLAlchemy

Last checked: December 2026. Building HTTP backends in Python with FastAPI: the 2026 breaking
changes, project structure, request and response models with Pydantic v2, dependency injection,
SQLAlchemy 2 (sync and async), Alembic migrations, background work and schedulers, auth, file
uploads, streaming, SSE and websockets, error handling, deployment settings and testing. Short
comparison notes for Django and Express/Nest at the end. Postgres depth lives in
`databases-postgres.md`; queues and Redis in `caching-queues-redis.md`; API design and webhooks in
`apis-integrations.md`; auth threats in `security.md`. Facts checked against
fastapi.tiangolo.com (release notes and source), docs.pydantic.dev, docs.sqlalchemy.org,
djangoproject.com and PyPI in December 2026.

## Versions and what broke recently

| Package | Current (Dec 2026) | Python | Notes |
|---|---|---|---|
| FastAPI | 0.165.0 (2026-11-18) | 3.11+ (3.10 dropped in 0.162.6) | Still 0.x: **minor versions break things**. Pin `fastapi==0.165.*`, read the release notes before every bump |
| Starlette | 1.10 | 3.11+ | `TestClient` now wants the `httpx2` package and warns when it falls back to `httpx` |
| Pydantic | 2.14.4 | 3.10+ | Pydantic v1 does not work on Python 3.14+ |
| SQLAlchemy | 2.1.9 (2.0.58 maintained) | 3.11+ for 2.1 | Read "What's New in 2.1" before upgrading (below) |
| Alembic | 1.20 | 3.10+ | |
| Uvicorn | 0.55 | 3.11+ | |

**FastAPI changes from late 2025 to late 2026 that change behaviour:**

| Version | Change | Impact |
|---|---|---|
| 0.118 (2025-09) | Exit code of `yield` dependencies runs **after the response is sent** | A commit that fails in a dependency's cleanup can't change the response the client already got. Commit explicitly in the endpoint or service, or use `Depends(dep, scope="function")` (0.121+) to close before the response |
| 0.126 / 0.128 (2025-12) | Pydantic v1 dropped, then `pydantic.v1` models too | Migrate models before upgrading |
| 0.130 (2026-02) | Responses with a declared return type or `response_model` are serialised by Pydantic in Rust, about 2x faster | Always declare the return type |
| 0.131 | `ORJSONResponse` and `UJSONResponse` deprecated | The default path is now faster; drop them |
| 0.132 | **JSON bodies require a JSON `Content-Type`** by default | Clients posting JSON as `text/plain` now get 422. `strict_content_type=False` if you can't fix them |
| 0.134 / 0.135 | Streaming JSON Lines with `yield`; **Server-Sent Events** in `fastapi.sse` | Replaces hand-rolled `StreamingResponse` generators |
| 0.137 (2026-06) | Included routers are kept as a tree; `router.routes` is no longer a flat list | Code that walks `app.routes` to list or modify endpoints breaks. Treat it as internal |
| 0.143 | OpenTelemetry auto-configuration from `OTEL_*` vars became opt-in | Set `FASTAPI_OTEL_AUTO_CONFIGURE=true` or `FastAPI(telemetry={"auto_configure": True})` |
| 0.146 | `FastAPI(root_path=...)` deprecated | Configure the server instead: `fastapi run --root-path /api` (or Uvicorn's `--root-path`) |
| 0.147 to 0.150 | Form handling: an omitted `bool` field is `False` (unchecked checkbox); empty text inputs are "missing"; an unselected file input is "missing" | Required form fields that used to accept `""` now return 422 |
| 0.148 | Defaults for omitted query, header, cookie and form values are no longer validated | Add `validate_default=True` if a validator must run on defaults |
| 0.151 | JSON `null` is distinct from an omitted value | A non-nullable field with a default now rejects explicit `null`; clients must omit the field to get the default |
| 0.155 | Unknown keyword arguments to `Query()`, `Body()` etc. raise `TypeError` | Move extras into `json_schema_extra={...}` |
| 0.164 / 0.165 | `max_body_size` and `form_limits` (`max_fields`, `max_files`, `max_part_size`) | `max_body_size` is **unlimited by default**; `form_limits` default to 1,000 fields, 1,000 files and 1 MiB per part (over a limit: HTTP 400). Set the body limit, and the proxy's too |
| any | `@app.on_event("startup")` deprecated | Use a `lifespan` context manager |

## Structure

```
app/
  main.py            # create FastAPI(), lifespan, include routers, middleware
  core/config.py     # pydantic-settings Settings, read once
  db.py              # engine, session factory, get_session dependency
  routers/           # one module per domain: customers.py, invoices.py
  schemas/           # Pydantic request/response models
  models/            # SQLAlchemy models
  services/          # business logic, no FastAPI imports
  tests/
```

- **Routers stay thin**: parse, authorise, call a service, return a response model. Business
  rules in `services/` can be tested and reused from workers and scripts without HTTP.
- **One router per domain**, split when one passes roughly 1,000 lines. Several routers can share
  one prefix (`APIRouter(prefix="/dashboard")` in three files).
- **Services must not import routers.** That edge creates import cycles and couples jobs to HTTP.
- **Route order matters** for overlapping paths: `/customers/{customer_id}` registered before
  `/customers/tags` swallows "tags" and returns 422. Type the parameter (`customer_id: int`, or
  Starlette's `{customer_id:int}` converter in the path) so a non-integer can't match.
- **Know what your proxy does to the path.** If Nginx strips `/api` before forwarding, mount
  routes without `/api` and tell the server its public root path (`--root-path /api`) so docs and
  redirects work.
- A committed snapshot of every method and path, compared in a test, catches accidental URL
  changes in refactors. `scripts/repo_map.py` shows which router files are growing.

## Requests, responses and Pydantic

- **Separate models per direction**: `CustomerIn` (what clients may send), `CustomerOut` (what
  they may see), `CustomerPatch` (all optional). Reusing the ORM model or one schema for all three
  leaks fields such as `password_hash` or `tenant_id`, and lets clients set fields they shouldn't
  (mass assignment).
- **Declare the return type** (`-> CustomerOut`). FastAPI validates, filters to those fields,
  documents, and serialises in Rust. Returning a dict with extra keys silently drops them;
  returning an ORM object needs `ConfigDict(from_attributes=True)`.
- `extra="forbid"` on input models turns a client's typo into a 422 instead of an ignored field.
- **PATCH**: `body.model_dump(exclude_unset=True)` gives only what the client sent, so "omitted"
  and "set to null" stay different (and since 0.151, FastAPI itself keeps them apart).
- Money: `Decimal` fields with `max_digits` and `decimal_places`; it serialises as a string in
  JSON, which keeps it exact. Tell frontend developers.
- Datetimes: accept only aware values (`AwareDatetime`) on APIs that store instants, or you will
  store naive local times as UTC.
- Settings: `pydantic-settings` `BaseSettings`, instantiated once; fail at startup on a missing
  secret, not on the first request that needs it.

## Dependency injection

```python
from typing import Annotated
from fastapi import Depends

SessionDep = Annotated[AsyncSession, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]

@router.get("/invoices/{invoice_id}")
async def read_invoice(invoice_id: int, session: SessionDep, user: CurrentUser) -> InvoiceOut:
    ...
```

- Use `Annotated` aliases; they are reusable and keep signatures short.
- A dependency runs **once per request** even if several others depend on it (cached); pass
  `use_cache=False` when you really need a fresh value.
- **`def` dependencies and endpoints run in a thread pool** (AnyIO's default limiter: 40
  threads, shared by the process). **`async def` ones run on the event loop**, so a blocking call
  inside freezes every request on that worker. Rule: blocking library, use `def`; async library,
  use `async def`; never mix blocking I/O into `async def`.
- Authorisation belongs in dependencies (`require_role("admin")`) so it can't be forgotten in one
  endpoint. For multi-tenant apps, derive the tenant from the authenticated user, never from a
  request parameter, and set it where every query will see it (session variable for Postgres RLS,
  or a scoped repository). See `security.md` and `databases-postgres.md`.
- Tests swap dependencies with `app.dependency_overrides[get_session] = fake_session`; clear the
  dict after each test.

## SQLAlchemy 2.x

Use the 2.0 style: `select()` and `session.execute()` / `session.scalars()`, typed models with
`Mapped[...]` and `mapped_column()`. `session.query()` is legacy.

**Upgrading to 2.1 (released 2026):** Python 3.11+; **the asyncio greenlet dependency no longer
installs by default** (install `sqlalchemy[asyncio]`); **a plain `postgresql://` URL now uses
psycopg 3**, not psycopg2, so an app with only psycopg2 installed fails to import a driver after
the upgrade (write `postgresql+psycopg2://` explicitly, or move to psycopg); autoflush became
unconditional; mapped dataclass defaults moved out of `__dict__`; t-string SQL support on 3.14+.

### Async sessions: the traps

```python
from sqlalchemy import select
from sqlalchemy.orm import selectinload

async with Session() as s:
    c = (await s.execute(select(Customer))).scalar_one()
    c.jobs        # raises MissingGreenlet: a lazy load needs I/O, which async can't do implicitly

    stmt = select(Customer).options(selectinload(Customer.jobs))
    c = (await s.execute(stmt)).scalar_one()
    len(c.jobs)   # fine: loaded up front in a second query
```

| Trap | Fix |
|---|---|
| Lazy loading in async raises `MissingGreenlet` | Eager-load with `selectinload` (collections) or `joinedload` (many-to-one); set `lazy="raise"` on relationships to find hidden loads in development; `AsyncAttrs` and `await obj.awaitable_attrs.jobs` for the odd case |
| Attributes expire after `commit()`, so touching them triggers a load | `async_sessionmaker(engine, expire_on_commit=False)` |
| One `AsyncSession` shared by concurrent tasks | One session per request or task; sessions aren't safe for concurrent use |
| N+1 queries in list endpoints | Eager loading, or a single query with joins; log SQL in development (`echo=True`) and count queries in tests. See `performance-scaling.md` |
| Pool exhaustion under load | `pool_size + max_overflow` per process, times workers, times replicas, must stay under Postgres `max_connections` minus admin headroom. Use `pool_pre_ping=True` behind proxies that drop idle connections |
| PgBouncer in transaction mode | Server-side prepared statements break: asyncpg needs `statement_cache_size=0` (passed through `connect_args`); psycopg 3 needs `prepare_threshold=None`. PgBouncer 1.21+ with `max_prepared_statements` above 0 (the default is 200 since 1.24) can track protocol-level prepared statements instead |
| In-memory SQLite in tests sees an empty database | Each connection gets its own memory DB; use `poolclass=StaticPool` or a temp file, and prefer real Postgres for anything Postgres-specific |
| `session.get()` ignoring your tenant filter | Filters added in `select()` don't apply to `get()` or relationship loads; use RLS or a `do_orm_execute` event that adds criteria to every query |

Sync SQLAlchemy in `def` endpoints is a fine choice for many apps: simpler, one less library in
the stack, and the 40-thread pool handles moderate traffic. Pick async when you have many slow
concurrent waits (external APIs, long polling, SSE).

### Alembic migrations

- `alembic revision --autogenerate -m "..."`, then **read the generated file**. Autogenerate
  misses or mangles renames (it emits drop and add, losing data), server defaults, some type
  changes, enum values, and anything in raw SQL (views, triggers, RLS policies).
- `alembic check` in CI fails if models and migrations disagree.
- Run migrations as a separate deploy step before the new code starts, never in each worker's
  startup (several workers race to migrate).
- **Zero-downtime changes are expand, migrate, contract**: add the nullable column, deploy code
  that writes both, backfill in batches, then add the constraint and remove the old path.
  `ALTER TABLE ... ADD COLUMN ... DEFAULT` with a volatile default, or creating an index without
  `CONCURRENTLY`, locks a busy table. Details in `databases-postgres.md`.
- **Data loss warning:** test downgrade paths only if you will really use them; a downgrade that
  drops a column drops its data. Take a backup before destructive migrations.

## Background work and schedules

| Need | Use | Watch out for |
|---|---|---|
| Small follow-up after a response (send one email) | `BackgroundTasks` | Runs in the same process after the response; **lost if the process restarts**; no retries |
| Work that must happen | A queue: Arq, Celery, RQ, Dramatiq, or Postgres-backed (Procrastinate) | Make jobs idempotent; retries with backoff; see `caching-queues-redis.md` |
| Periodic jobs | A scheduler (APScheduler, Celery beat, cron, or a loop in a dedicated process) | **With N web workers, an in-process scheduler runs every job N times.** Run it in one process, or take a Postgres advisory lock / Redis lock per run |
| Long CPU work | A worker process | Never in the web worker; it starves requests |
| Startup and shutdown work | `lifespan` | Exceptions in startup stop the app booting: good, fail fast |

Store scheduled times in UTC and compute "9 am local" with `zoneinfo` at run time, or DST moves
every job by an hour twice a year. See `concurrency-distributed.md`.

## Auth

| Approach | Good for | Traps |
|---|---|---|
| Server-side session (random id in an `HttpOnly; Secure; SameSite=Lax` cookie, data in Redis or Postgres) | Your own web app and PWA | CSRF on state-changing requests when `SameSite` isn't enough; rotate the id at login |
| Short-lived JWT access token + refresh token | Mobile apps, several services verifying tokens | No revocation until expiry; keep access tokens short (minutes); pin the algorithm on decode (`algorithms=["HS256"]` or your RS/ES algorithm), never accept `none`; don't put secrets or PII in the payload (it's only base64) |
| OAuth 2 / OIDC with an identity provider | "Sign in with Google", enterprise SSO | Validate `iss`, `aud`, `exp`, nonce; use PKCE. See `apis-integrations.md` |
| API keys | Server-to-server | Store a hash, show the key once, allow rotation, scope per tenant |

- Hash passwords with Argon2id (the FastAPI tutorial uses `pwdlib` with Argon2 and PyJWT;
  `passlib` and `python-jose` are unmaintained).
- Compare tokens and signatures with `hmac.compare_digest`.
- Tokens in `localStorage` are readable by any XSS; prefer `HttpOnly` cookies for browser apps.
- A 401 means "who are you?" (re-authenticate); 403 means "you can't do this". A client that
  logs the user out on a 403 logs out people who merely lack a permission.

## File uploads

- Set limits in three places: the proxy (Nginx `client_max_body_size`, default 1 MB), FastAPI
  (`max_body_size`, `form_limits`), and your own per-endpoint checks.
- `UploadFile` spools to disk past a size threshold; read in chunks, don't `await file.read()` a
  1 GB video into memory.
- Don't trust the filename or `content_type`: generate your own name, check magic bytes, re-encode
  images, store outside the web root or in object storage, serve with
  `Content-Disposition: attachment` for anything not an image you produced. See `security.md`.
- For large files, issue a presigned URL so the client uploads straight to object storage.

## Streaming, SSE and websockets

```python
from collections.abc import AsyncIterable
from fastapi.sse import EventSourceResponse

@app.get("/ticks", response_class=EventSourceResponse)
async def ticks() -> AsyncIterable[Tick]:     # each item is validated and sent as `data: {...}`
    for n in range(3):
        yield Tick(n=n)
```

- FastAPI's SSE (0.135+) sends a keep-alive comment every 15 s, sets `Cache-Control: no-cache`
  and `X-Accel-Buffering: no` (so Nginx doesn't buffer). Yield `ServerSentEvent(data=..., id=...,
  event=...)` for ids, and read the `Last-Event-ID` header to resume after a reconnect. SSE
  works over POST too, which LLM token streaming uses.
- **SSE vs websockets:** SSE is one-way, plain HTTP, reconnects by itself, and passes proxies
  easily; use it for notifications, progress and LLM streaming. Websockets are two-way; use
  them for chat, collaborative editing, live cursors.
- Websockets: authenticate during the handshake (cookie, or a short-lived ticket in the first
  message); a token in the query string ends up in access logs. With several workers or
  servers, a message published on one must reach sockets held by the others: use Redis pub/sub
  or streams. Nginx needs the `Upgrade` headers and a long `proxy_read_timeout`
  (`devops-infrastructure.md`).
- A `yield` dependency (database session) now stays open until a streamed response finishes,
  holding a pool connection for the whole stream. For long streams, load what you need first and
  use `Depends(..., scope="function")`.

## Errors

- Raise `HTTPException(status_code, detail)` for expected client errors; register handlers for
  your domain exceptions (`NotFound`, `Conflict`) so services don't import FastAPI.
- One error shape for the whole API (RFC 9457 problem details is a good default), including for
  422 validation errors, so clients handle errors in one place.
- Unhandled exceptions: log with stack trace and a request id, return a generic 500. **Never
  return stack traces or SQL errors to clients.**
- Add a request-id middleware and put the id in every log line and in the error response.

## Running it

- `fastapi dev` for local work (reload); `fastapi run` (Uvicorn) in production, `--workers N`
  roughly the number of CPU cores for async apps. `fastapi run` reads `X-Forwarded-*` headers by
  default but trusts them only from the addresses in `--forwarded-allow-ips` (Uvicorn's default
  is 127.0.0.1). With Nginx in another container, set it to the proxy's address, or every
  request appears to come from the proxy and `https` links come out as `http`. Never set `*`
  when clients can reach the app directly: they could forge their IP.
- Docker: exec-form `CMD ["fastapi", "run", "app/main.py", "--port", "8000"]` so SIGTERM reaches
  the server and lifespan shutdown runs.
- Health checks: `/healthz` (process alive, no dependencies) and `/readyz` (can reach the
  database). A liveness check that queries the database restarts every container when Postgres
  blips.
- Observability: FastAPI 0.142+ has native OpenTelemetry support; structured JSON logs with
  request id, route, status and duration. See `devops-infrastructure.md`.

## Testing with httpx

```python
from fastapi.testclient import TestClient
from app.main import app

def test_create_and_read():
    with TestClient(app) as client:          # "with" runs the lifespan (tables, pools)
        r = client.post("/customers", json={"name": "Ada"})
        assert r.status_code == 201
        cid = r.json()["id"]
        assert client.get(f"/customers/{cid}").json() == {"id": cid, "name": "Ada"}
        assert client.get("/customers/999").status_code == 404
        assert client.post("/customers", json={}).status_code == 422
```

- **`httpx.ASGITransport` does not run the lifespan.** Async tests using
  `AsyncClient(transport=ASGITransport(app=app))` must enter `app.router.lifespan_context(app)`
  themselves or set up resources in fixtures; otherwise tables and pools don't exist.
- Install `httpx2` for Starlette 1.10's `TestClient` to silence its deprecation warning.
- Test against real Postgres (a container per test run, a transaction rolled back per test) for
  anything involving constraints, JSONB, RLS or locking. SQLite passes tests that Postgres fails.
- Write one test per breaking change you depend on (null vs omitted, form defaults, content type)
  so the next FastAPI bump fails loudly in CI, not in production.
- More in `testing.md`.

## Django and Express/Nest, for comparison

| | FastAPI | Django 6.x | Express 5 / NestJS |
|---|---|---|---|
| Best at | Typed JSON APIs, async I/O, LLM streaming | Full products fast: ORM, admin, auth, forms, migrations built in | JS/TS teams sharing code with the frontend |
| Batteries | Bring your own (ORM, migrations, auth, admin) | Included; Django 6.0 (Dec 2025) added built-in CSP, template partials and a tasks API (you still need a worker backend) | Express: minimal. Nest: structured, Angular-style DI |
| Python / runtime | 3.11+ | 6.0 supports 3.12 to 3.14 | Node LTS |
| Traps | 0.x breaking minors; async/sync mixing | ORM lazy loading N+1 (`select_related`, `prefetch_related`); sync ORM in async views; `DEFAULT_AUTO_FIELD` now `BigAutoField` | Express 5 forwards rejected promises to error middleware, Express 4 didn't; validate bodies yourself (Zod) |

Choose by team and product shape: an admin-heavy internal product with forms suits Django; a
typed API serving a React PWA and LLM features suits FastAPI; a TypeScript-only team may be
fastest with Nest or a lighter Node framework.

## Review checklist for an endpoint

- Input model forbids extras; output model excludes secrets and internal ids; return type
  declared?
- Authorisation in a dependency; tenant derived from the user, applied to every query, including
  `session.get()`?
- No blocking call in `async def`; no N+1; eager loading in async code?
- Transaction committed explicitly where the response depends on it?
- Body, form and file limits set at the proxy and the app?
- Errors use the shared shape; no stack traces leak?
- Migration reviewed by hand, safe under load, backed up if destructive?
- Tests cover 401/403/404/422 paths and the behaviours that changed in recent FastAPI releases?

Related: `python.md`, `databases-postgres.md`, `caching-queues-redis.md`, `apis-integrations.md`,
`security.md`, `testing.md`, `devops-infrastructure.md`.
