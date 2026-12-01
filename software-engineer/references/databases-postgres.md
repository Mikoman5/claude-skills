# Databases: PostgreSQL in production

Last checked: December 2026. Schema design, indexes, query plans, transactions and locks,
zero-downtime migrations, multi-tenancy with row-level security, JSONB, full-text search,
connection pooling and backups, with the traps that cause outages and data leaks. Written for
PostgreSQL; SQLite and MySQL differences are at the end. For Redis see `caching-queues-redis.md`,
for SQLAlchemy and Alembic code see `backend-fastapi.md`, for query profiling see
`performance-scaling.md`.

## Versions (checked against postgresql.org, December 2026)

| Major | Released | End of life | Notes worth knowing |
|---|---|---|---|
| 19 | 19 Nov 2026 | Nov 2031 | `REPACK (CONCURRENTLY)` replaces `VACUUM FULL` and `CLUSTER` without blocking; `INSERT ... ON CONFLICT DO SELECT` (get-or-create in one statement); parallel index vacuuming in autovacuum; `WAIT FOR LSN` for read-your-writes on replicas; JIT now off by default; RADIUS auth removed; `md5` logins log a warning |
| 18 | 25 Sep 2025 | Nov 2030 | Asynchronous I/O (`io_method`), `uuidv7()` built in, `md5` password auth deprecated |
| 17 | 26 Sep 2024 | Nov 2029 | |
| 16 | 14 Sep 2023 | Nov 2028 | |
| 15 | 13 Oct 2022 | Nov 2027 | `security_invoker` views (matters for RLS, below) |

Each major is supported for five years. Upgrade minors promptly (they are bug and security fixes
only, no dump needed). A new major is a `pg_upgrade` or dump and restore; read the release notes'
"Migration" section first. Move off `md5` password authentication to `scram-sha-256` now.

## Schema design

- **Normalise first, denormalise with a reason.** Third normal form until a measured query
  needs otherwise. Every denormalised copy needs an owner that keeps it in sync (trigger,
  generated column, or a job), or it drifts.
- **Primary keys.** `bigint generated always as identity` is the default choice. Use UUIDs when
  IDs are created on clients, merged across databases, or must not be guessable. Random UUIDv4
  keys scatter inserts across the index; UUIDv7 is time-ordered and keeps the index hot
  (`uuidv7()` is built in from PostgreSQL 18). Sequential integer IDs in URLs are enumerable:
  pair them with an authorisation check, never rely on obscurity.
- **Types.** `timestamptz` for every point in time (it stores UTC and converts on output;
  `timestamp` without time zone is a bug waiting for a DST change). `numeric` or integer cents for
  money, never `float`. `text` with a `CHECK` beats `varchar(n)`. Enums are hard to change; a
  lookup table or `text` + `CHECK` is easier to migrate.
- **Constraints are free tests.** `NOT NULL`, `CHECK`, `UNIQUE`, foreign keys and exclusion
  constraints catch bugs the application missed. A rule enforced only in Python will be broken by
  the next script, admin screen or migration.
- **Soft delete** (`deleted_at`) makes every query and every unique constraint harder. If you need
  it, use partial unique indexes (`WHERE deleted_at IS NULL`) and consider a view for live rows.
- **Never let a business column default to a real value it shouldn't guess.** A `tenant_id`
  column with `DEFAULT 1` silently files every row that forgot to set it under tenant 1.

## Indexes

| Need | Index | Watch out for |
|---|---|---|
| Equality, range, sort, prefix `LIKE 'abc%'` | B-tree (default) | Column order matters: `(tenant_id, created_at)` serves `WHERE tenant_id = ? ORDER BY created_at`, not `WHERE created_at > ?` alone |
| Subset of rows (`WHERE status = 'open'`) | Partial index | The query's `WHERE` must imply the index predicate |
| `lower(email)`, `(data->>'sku')` | Expression index | Query must use the identical expression |
| JSONB containment `@>`, arrays, full-text | GIN | Slower writes; `jsonb_path_ops` is smaller but supports only `@>` |
| Fuzzy text, `ILIKE '%abc%'` | GIN or GiST with `pg_trgm` | Needs at least 3 characters to help |
| Huge append-only table ordered by time | BRIN | Useless if rows are not physically in time order |
| Ranges, geometry, "no overlapping bookings" | GiST, exclusion constraint | Needs `btree_gist` to mix equality columns |
| Index-only scans | Covering index with `INCLUDE (...)` | Visibility map must be current (vacuum) |

Rules: index every foreign key column you join or delete through (PostgreSQL does not do it for
you, and an unindexed FK makes parent deletes scan the child table). In a multi-tenant schema,
lead most indexes with `tenant_id`. Every index slows writes and costs RAM; find unused ones in
`pg_stat_user_indexes` (`idx_scan = 0` since the last stats reset).

**Build indexes on live tables with `CREATE INDEX CONCURRENTLY`.** A plain `CREATE INDEX` blocks
writes for the whole build. `CONCURRENTLY` cannot run inside a transaction block (in Alembic, wrap
it in `op.get_context().autocommit_block()`), and if it fails it leaves an `INVALID` index you must
drop and retry.

## Reading EXPLAIN ANALYZE

Run `EXPLAIN (ANALYZE, BUFFERS)` on the real query with realistic parameters against realistic
data volume. `ANALYZE` actually executes the statement: wrap a write in `BEGIN; ... ROLLBACK;`.

What to look for, in order:
1. **Estimated rows vs actual rows.** A 100x mismatch means bad statistics or correlated columns.
   Run `ANALYZE table`; for correlated columns consider `CREATE STATISTICS`.
2. **Seq Scan on a big table** with a selective filter: missing or unusable index (type mismatch,
   function wrapped around the column, leading column not in the filter).
3. **Nested Loop with a large outer side**: the classic N+1 inside the database.
4. **Sort or Hash spilling to disk** ("external merge", "Batches: 8"): raise `work_mem` for that
   query or reduce the rows earlier.
5. **Buffers: shared read** high means cold cache or too much data touched.

Query by query from the app: turn on `pg_stat_statements` and sort by `total_exec_time`; the
worst offender is usually a cheap query called a million times.

## Transactions, isolation and locks

| Level | Prevents | Use when | Cost |
|---|---|---|---|
| Read committed (default) | Dirty reads | Most CRUD | Each statement sees a new snapshot, so check-then-act races are possible |
| Repeatable read | Non-repeatable reads, phantoms (snapshot isolation) | Reports needing one consistent view | Write conflicts raise serialization errors |
| Serializable | All anomalies, including write skew | Invariants across rows ("at most 3 bookings per slot") | Must retry on SQLSTATE `40001` |

**Retry loop is mandatory** at repeatable read and serializable: catch `40001` (and `40P01`
deadlock) and rerun the whole transaction, not just the last statement.

Race-free patterns at read committed:
- `INSERT ... ON CONFLICT DO UPDATE` (upsert) or, in 19, `ON CONFLICT DO SELECT` for
  get-or-create, instead of select-then-insert.
- `UPDATE ... SET stock = stock - 1 WHERE id = ? AND stock > 0` and check the row count, instead of
  reading then writing.
- `SELECT ... FOR UPDATE` to lock rows you are about to change; `FOR UPDATE SKIP LOCKED` to build a
  job queue where workers never block each other.
- `pg_advisory_xact_lock(key)` for "only one of these at a time" without a row to lock. Prefer the
  `_xact_` variant: it releases at commit and works behind a transaction pooler.

**Deadlocks** come from two transactions taking the same locks in different orders. Fix by
locking in a consistent order (sort IDs before `FOR UPDATE`), keeping transactions short, and
never holding a transaction open across an HTTP call, an LLM call or user think-time.

**Idle in transaction** sessions hold locks and stop vacuum from cleaning up. Set
`idle_in_transaction_session_timeout` (for example `60s`) and `statement_timeout` per role.

## Zero-downtime migrations

The danger is the lock, not the work. Most `ALTER TABLE` forms take an `ACCESS EXCLUSIVE` lock;
if it waits behind one long query, every query behind it queues too, and the site stops.

Always set `SET lock_timeout = '5s'` at the start of a migration so it fails fast instead of
freezing traffic, then retry.

| Change | Safe way |
|---|---|
| Add nullable column, or column with a constant default | Instant since PG 11 |
| Add column with volatile default (`now()`, `gen_random_uuid()`) | Rewrites the table: add nullable, backfill in batches, then set default |
| Add `NOT NULL` | Add `CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT`, then `SET NOT NULL` (uses the check, no scan, PG 12+), drop the check |
| Add foreign key | `ADD CONSTRAINT ... NOT VALID`, then `VALIDATE CONSTRAINT` separately (weaker lock) |
| Add index | `CREATE INDEX CONCURRENTLY` |
| Change column type | New column, dual-write, backfill, switch reads, drop old (expand and contract) |
| Rename column or table | Expand and contract; a rename breaks the old app version still running during deploy |
| Drop column | Stop reading it in code first, deploy, then drop |
| Backfill millions of rows | Batches of 1k to 10k by primary key range, commit each, sleep between |

Expand and contract means: the database must work with both the old and the new app version at
once, because during a rolling deploy both run.

## Multi-tenant SaaS

### Choosing the model

| Model | Isolation | Ops cost | Choose when |
|---|---|---|---|
| Shared tables, `tenant_id` on every row | Logical (app + RLS) | Lowest; one migration | Many small tenants; the common SaaS default |
| Schema per tenant | Better, `search_path` per request | Migrations run N times; catalog bloat past a few thousand schemas | Tens to hundreds of tenants with custom needs |
| Database per tenant | Strongest; per-tenant backup and restore | Highest; pooling and migrations multiply | Few large or regulated tenants |

The rest of this section is about the shared-table model.

### Rules for `tenant_id`

1. **Every tenant-owned table carries `tenant_id NOT NULL`, with no default.** Including child
   tables (addresses, notes, line items, files) even though the parent already has it. It makes
   RLS policies simple and lets every index lead with it.
2. **Make cross-tenant references impossible.** A foreign key check bypasses RLS, so a tenant can
   point a row at another tenant's customer ID. Use composite keys:
   ```sql
   ALTER TABLE customers ADD UNIQUE (tenant_id, id);
   ALTER TABLE jobs ADD FOREIGN KEY (tenant_id, customer_id)
       REFERENCES customers (tenant_id, id);
   ```
3. **Uniqueness is per tenant.** `UNIQUE (email)` across all tenants leaks that an address exists
   elsewhere (the unique violation is a covert channel) and blocks a legitimate second signup.
   Use `UNIQUE (tenant_id, email)`.
4. **Per-tenant numbering** (invoice 1001, 1002) needs a counter row per tenant updated with
   `UPDATE ... RETURNING`, not a global sequence.

### Row-level security (RLS)

RLS makes PostgreSQL itself filter rows, so a forgotten `WHERE tenant_id = ?` returns nothing
instead of another company's data. It is a second wall behind the application's own checks.

```sql
ALTER TABLE customers ENABLE ROW LEVEL SECURITY;
ALTER TABLE customers FORCE ROW LEVEL SECURITY;   -- owner is subject too

CREATE POLICY tenant_isolation ON customers
    USING (tenant_id = nullif(current_setting('app.tenant_id', true), '')::bigint)
    WITH CHECK (tenant_id = nullif(current_setting('app.tenant_id', true), '')::bigint);
```

- `USING` filters rows you can see, update or delete. `WITH CHECK` validates rows you insert or
  update. If you give only `USING`, PostgreSQL applies it as `WITH CHECK` too; write both anyway
  so readers see the intent.
- `current_setting(name, true)` returns NULL instead of erroring when the setting is missing.
  After a setting has been used once in a session it can come back as an empty string rather than
  NULL, and `''::bigint` raises an error; `nullif(..., '')` makes both cases NULL, and
  `tenant_id = NULL` matches no rows. That is **fail closed**: no tenant set, no rows.
- With RLS enabled and **no policy**, the table is default-deny: no rows at all.
- Multiple permissive policies combine with OR; `AS RESTRICTIVE` policies combine with AND. Put
  tenant isolation in a restrictive policy if other permissive policies (roles, sharing) exist, so
  an OR can never widen it across tenants.

### Who bypasses RLS (the silent-off traps)

From the PostgreSQL docs: superusers and roles with `BYPASSRLS` always bypass row security, and
table owners bypass it unless the table has `FORCE ROW LEVEL SECURITY`. That gives the most
common failure: **RLS is "on" and does nothing, because the app connects as the owner or a
superuser.**

- The official Docker `postgres` image makes `POSTGRES_USER` a superuser. An app using that user
  has no RLS at all, and its isolation tests still pass because nothing is filtered.
- Use three roles: an owner role that runs migrations (`NOLOGIN` or used only by the migrator), an
  app role (`NOSUPERUSER NOBYPASSRLS`, not the owner, granted only DML), and if needed an operator
  role with `BYPASSRLS` used only by audited admin code paths.
- **Views** run with the view owner's rights and skip the caller's RLS unless created
  `WITH (security_invoker = true)` (PG 15+).
- **`SECURITY DEFINER` functions** run as their owner and bypass RLS if that owner does.
- **Materialized views** have no RLS. Filter them in the app or don't expose them.
- **Backups:** `pg_dump` turns `row_security` off and errors if the role cannot bypass RLS, so run
  backups as a role that can. Setting `row_security = off` makes a query error instead of
  silently returning filtered rows, which is the behaviour you want in any job that must see
  everything.

### Setting the tenant per request, and the pooling traps

The tenant must be set **inside the transaction** with `SET LOCAL` or
`set_config('app.tenant_id', value, true)` (the third argument `true` means "this transaction
only"). Both disappear at commit or rollback, so the next request on the same pooled connection
cannot inherit them.

```python
# SQLAlchemy 2: re-apply on EVERY transaction the session begins
from sqlalchemy import event, text

@event.listens_for(Session, "after_begin")
def _set_tenant(session, transaction, connection):
    tid = session.info.get("tenant_id")          # set by the request dependency
    if tid is not None:
        connection.execute(text("select set_config('app.tenant_id', :t, true)"),
                           {"t": str(tid)})
```

| Trap | What happens | Fix |
|---|---|---|
| Plain `SET` or `set_config(..., false)` | Setting survives on the connection; the next request served by it runs as the previous tenant | Only transaction-local settings, ever |
| Plain `SET` inside a transaction that rolls back | The setting reverts to its value before the transaction, which is the previous job's tenant | Transaction-local settings only, set in `after_begin` |
| `SET` through one connection checkout, queries through another | The queries carry whatever tenant their connection last had | One session per job; set the tenant in `after_begin` so it rides every transaction |
| `SET LOCAL` in autocommit mode | Outside a transaction block it only warns and has no effect | Make sure a transaction is open (the `after_begin` hook guarantees it) |
| `session.commit()` mid-request | The next statement starts a new transaction with no tenant set | Re-apply in `after_begin`, not once per request |
| `SET LOCAL app.tenant_id = $1` | Utility statements take no bind parameters; people then f-string the value in, which is SQL injection | Use `set_config` with a bound parameter |
| PgBouncer in transaction mode | Session state (plain `SET`, `LISTEN`, session advisory locks, SQL `PREPARE`) is unsupported because each transaction may land on a different server connection | `set_config(..., true)` is fine; it lives and dies with the transaction |
| Background jobs, schedulers, websockets, CLI scripts | No request, so no tenant; code then "fixes" it by using a privileged connection | Pass `tenant_id` explicitly into every job and set it the same way; fail closed when absent |
| One query must span tenants (operator console) | Fails closed, shows nothing | A dedicated, audited path: a `BYPASSRLS` role or explicit per-tenant loop, never a flag the request can set |

**Belt and braces.** RLS protects reads and writes that reach the database. Keep application
checks too: RLS cannot stop a leak through a cache key without the tenant, a file path, a search
index, or an outbound email. Some teams also add an ORM-level guard that refuses to build a query
on a tenant table without a tenant filter, and an ORM model check that refuses to construct a row
without an explicit `tenant_id`.

**Performance.** `current_setting()` is stable, so the planner evaluates it once per query and can
use an index on `tenant_id`. Lead indexes with `tenant_id`. If a policy calls your own function,
mark it `STABLE` and keep it simple; a policy that does a subquery per row is slow.

### Testing tenant isolation

A tenant-isolation test that passes as a superuser proves nothing. Build the suite so it fails
loudly if the setup is wrong.

1. **Assert the role.** First test: the app connection's role is not superuser, not
   `BYPASSRLS`, and does not own the tables.
   ```sql
   SELECT rolsuper, rolbypassrls FROM pg_roles WHERE rolname = current_user;  -- both false
   ```
2. **Catalog guard.** Every table with a `tenant_id` column has RLS enabled, forced, and at least
   one policy. New tables then cannot ship unprotected.
   ```sql
   SELECT c.relname FROM pg_class c
   JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id'
   WHERE c.relkind = 'r' AND c.relnamespace = 'public'::regnamespace
     AND (NOT c.relrowsecurity OR NOT c.relforcerowsecurity
          OR NOT EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid));
   -- expect zero rows
   ```
3. **Two-tenant behaviour tests.** Seed tenants A and B. As A: list endpoints return none of B's
   rows; fetching B's ID by URL returns 404 (not 403, which confirms existence); updating or
   deleting B's row affects 0 rows; inserting a row with `tenant_id = B` is rejected by
   `WITH CHECK`; a foreign key to B's customer fails.
4. **No tenant set.** Every tenant table returns zero rows, and nothing errors into a fallback.
5. **Pool reuse.** Run request A then request B on a pool of size 1 and check B cannot see A's
   rows. This catches a session-level `SET`.
6. **Prove the guard bites.** Temporarily drop a policy or connect as the owner and watch the
   tests go red, then restore. See `testing.md`.

## JSONB

Good for: payloads from third parties, sparse per-tenant custom fields, settings. Bad for: any
field you filter, join or sort on routinely, or that has integrity rules. Promote those to real
columns (a generated column `GENERATED ALWAYS AS (data->>'sku') STORED` is a cheap bridge).

- `->` returns JSON, `->>` returns text. `data->>'qty' > '9'` compares strings; cast it.
- Index containment queries (`data @> '{"status":"paid"}'`) with GIN; index one key with an
  expression index.
- Updating one key rewrites the whole value. Large, often-updated documents bloat the table.

## Full-text search

- Store a `tsvector` as a generated column and index it with GIN. Query with
  `websearch_to_tsquery` (accepts what users type, quotes and `-` included) and rank with
  `ts_rank`.
- The text search configuration matters: `english` stems words, `simple` does not. For bilingual
  content, store per-language vectors or use `simple` plus the `unaccent` extension (wrap
  `unaccent` in an immutable function to use it in an index).
- For typo-tolerant name search ("Jon Smtih"), use `pg_trgm` similarity instead of full-text.
- Past a few million documents, or when you need facets and relevance tuning, consider a search
  engine. Below that, PostgreSQL is usually enough and stays transactionally consistent.

## Connection pooling

Each PostgreSQL connection is a process using several MB; `max_connections` defaults to 100.
Total demand is `app processes x (pool_size + max_overflow)` plus workers, migrations and admin
tools. SQLAlchemy's default is `pool_size=5, max_overflow=10` per engine, so 4 Uvicorn workers can
open 60 connections before a Celery worker connects.

- Use `pool_pre_ping=True` (or `pool_recycle`) so connections dropped by a restart or firewall do
  not surface as errors on the next request.
- Add **PgBouncer** when connection count, not query speed, is the limit. Transaction mode gives
  the most reuse but forbids session state (see the table above). Protocol-level prepared
  statements work in transaction mode only when `max_prepared_statements` is non-zero
  (supported since PgBouncer 1.21, 2023). With asyncpg behind an older or unconfigured PgBouncer,
  set `statement_cache_size=0` or expect "prepared statement does not exist" errors.
- `LISTEN/NOTIFY` needs a dedicated direct connection, not a transaction-pooled one.

## Backups and point-in-time recovery

| Method | Gives | Restore point | Use |
|---|---|---|---|
| `pg_dump` (logical) | Portable SQL or custom-format dump | Time of the dump | Small databases, migrations between versions, per-tenant export |
| Base backup + WAL archiving (pgBackRest, WAL-G, Barman, or a managed service) | Physical copy plus continuous change log | Any second in the retention window (PITR) | Production; recovers from "someone ran DELETE without WHERE at 14:02" |
| Volume snapshot | Crash-consistent copy | Snapshot time | Only if the database is consistent in it (same-instant snapshot of all volumes) |

**A backup you have not restored is a hope.** Schedule a restore into a scratch instance, run row
counts and a smoke query, and alert if it fails. Keep at least one copy off the server and off
the provider account (3-2-1 rule: three copies, two media, one off-site). `docker compose down -v`
deletes named volumes, database included; see `devops-infrastructure.md`.

Before any risky manual change in production: `BEGIN;` run it, check the row count, then
`COMMIT` or `ROLLBACK`. Never run an `UPDATE` or `DELETE` you have not first run as a `SELECT`
with the same `WHERE`.

## Operations checklist

- Autovacuum on and keeping up (`pg_stat_user_tables.n_dead_tup`, `last_autovacuum`). Bloat and
  transaction ID wraparound are the slow-motion outages. On 19, `REPACK (CONCURRENTLY)` reclaims
  bloat without blocking.
- `log_min_duration_statement` set (for example 500ms) and `pg_stat_statements` installed.
- Timeouts per role: `statement_timeout`, `idle_in_transaction_session_timeout`, `lock_timeout`
  for migration roles.
- Disk alerts at 80 percent. A full disk stops PostgreSQL writing WAL and the database goes
  read-only or down.
- Never expose port 5432 to the internet. Require TLS for remote connections and
  `scram-sha-256` authentication.

## SQLite and MySQL differences

| Topic | PostgreSQL | SQLite | MySQL (InnoDB) |
|---|---|---|---|
| Typing | Strict | Flexible by default; `STRICT` tables since 3.37 | Strict only with strict SQL mode (default in 8.x) |
| Concurrency | MVCC, many writers | One writer at a time; enable WAL mode | MVCC, row locks, gap locks at repeatable read |
| Default isolation | Read committed | Serializable (single writer) | Repeatable read |
| Foreign keys | Enforced | Off until `PRAGMA foreign_keys = ON` per connection | Enforced |
| Transactional DDL | Yes, migrations roll back cleanly | Yes | No: a failed migration leaves a half-applied schema |
| Row-level security | Yes | No | No (use views or app-level filters) |
| Upsert | `ON CONFLICT` | `ON CONFLICT` | `ON DUPLICATE KEY UPDATE` |
| Case sensitivity of `=` on text | Sensitive | Sensitive (ASCII `NOCASE` optional) | Usually insensitive (collation dependent) |

Tests on SQLite for a PostgreSQL app hide real bugs (locking, types, JSONB, RLS, constraint
timing). Test against the same PostgreSQL major as production, in a container. See `testing.md`.
