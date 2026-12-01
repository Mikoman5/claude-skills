# Architecture and system design

Last checked: December 2026. A method for designing a system or a feature, how to choose between
a monolith, a modular monolith and services, how to draw and enforce module boundaries, events
and messaging, multi-tenant SaaS architecture, feature flags, design docs and architecture
decision records (ADRs), trade-off tables for common decisions, and the key ideas behind the
classic system design questions. Capacity numbers and latency are in `performance-scaling.md`;
consistency, idempotency and the outbox pattern are in `concurrency-distributed.md`; tenant
isolation as a security matter is in `security.md`.

## The method: design in this order

Architecture is the set of decisions that are expensive to change later. Spend effort in
proportion to how hard a decision is to reverse.

1. **Write the problem in one paragraph**: who, what they need, why now. If you can't, stop and
   ask.
2. **List requirements with numbers.** Functional (what it does) and non-functional (how well):
   users, requests per second at peak, data size in a year, latency target (p95), availability,
   durability, cost ceiling, compliance (where data may live, retention), team size and skills.
   Turn "fast" and "scalable" into numbers such as "p95 under 300 ms at 50 req/s".
3. **State constraints and assumptions**: existing stack, deadline, budget, what must not change.
4. **Estimate** (back-of-envelope maths in `performance-scaling.md`). Most products fit on one
   Postgres and a few app processes for years; the estimate tells you whether this one does.
5. **Design the data model and the API first.** Entities, ownership, relationships, the
   invariants the database must enforce, and the operations clients call. A good data model makes
   most features obvious; a bad one makes every feature a migration.
6. **Draw the boxes**: the smallest set of components that meets the requirements.
7. **Walk the hard paths**: the write path with failures between each step, the hottest read path,
   the largest tenant, the deploy, the migration, the restore from backup.
8. **List the failure modes** and what the user sees for each (see the failure table below).
9. **Write down the decisions** (ADR) and what would make you revisit them.
10. **Plan the evolution**: what you build now, what you deliberately postpone, and the signal that
    says it's time.

**Reversibility test**: for each choice ask "if this is wrong, what does undoing it cost?" A
library inside one module is cheap to swap. The database, the tenancy model, the ID format, the
public API shape and the auth model are expensive. Spend design time on those.

## Monolith, modular monolith, or services

| Option | Choose when | Costs | Watch out for |
|---|---|---|---|
| **Monolith** (one deployable, one database) | one team, product still changing, under roughly 20 engineers | can turn into a tangle without boundaries | every change can touch everything; slow tests |
| **Modular monolith** (one deployable, strict internal modules, each owns its tables) | the default for most products in 2026 | discipline: boundaries must be enforced by tooling | modules that reach into each other's tables quietly undo it |
| **A few services** split along clear seams | a part has very different scaling, runtime, security or release needs (a video worker, a public webhook ingester, an ML model server) | network calls, separate deploys, versioned contracts, distributed tracing | splitting by technical layer (an "auth service", a "DB service") instead of by business capability |
| **Microservices** (many independently deployed services, one team each) | many teams that need to deploy without coordinating | high: platform team, service mesh or equivalent, observability, data consistency work | the **distributed monolith**: services that must deploy together and share a database, with all the costs and none of the benefits |

Good reasons to split out a service: independent scaling of a hot path, a different language or
runtime (GPU work), isolation of untrusted or risky work (file conversion, user-supplied code),
a team that needs its own release cadence, a hard security boundary. Bad reasons: "microservices
are modern", a file got long, a hope that it will fix unclear ownership.

**Every network hop you add** brings latency, a new failure mode, a timeout to choose, retries,
a contract to version, and a place where a transaction no longer covers both sides.

## Boundaries and module structure

A boundary is a line code may cross only through a small, deliberate interface.

- **Split by business capability** (scheduling, billing, customers, hiring), not by technical
  layer. Each module owns its tables; other modules go through its functions or its events, never
  its tables.
- **Dependencies point one way.** Typical layering for a FastAPI app: routers (HTTP) call
  services (business rules) call repositories or models (data). Services never import routers.
  Shared utilities never import feature code. In a React app, shared components never import from
  screens or feature folders.
- **Enforce boundaries with tests, not good intentions.** Python: `import-linter` contracts, or a
  small test that parses imports and fails on a forbidden edge. JavaScript: ESLint import rules or
  `dependency-cruiser`. Start a new rule as a ratchet (list today's violations, fail on any new
  one) when the codebase can't be fixed in one go. Prove the guard bites by adding a deliberate
  violation and watching it fail (see `testing.md`).
- **Size limits are a smell detector.** A router over about 1,000 to 1,500 lines or a component
  over about 500 lines usually holds two responsibilities. Splitting by domain under the same URL
  prefix keeps the public API unchanged.
- **A thing belongs in a feature folder only if every importer is in that folder.** Otherwise it
  is shared code and lives in the shared layer.
- **Snapshot the public surface.** A committed list of routes (or exported symbols) that a test
  compares against makes every URL change a visible, reviewed diff.

`scripts/repo_map.py` in this skill summarises an unfamiliar codebase (languages, largest files,
frameworks, test layout), which is the fastest way to see where boundaries already are.

## Events and messaging

| Concept | Meaning | Use for |
|---|---|---|
| **Command** | "do this" to one handler; may be rejected | creating a booking, sending one email |
| **Event** | "this happened", past tense, any number of listeners | `booking.created` triggers a confirmation, an analytics row and a calendar sync |
| **Event notification** | the event carries only IDs; listeners call back for data | small payloads; listeners always see current data |
| **Event-carried state** | the event carries the data listeners need | listeners don't call back; payload schemas must be versioned |
| **Queue** (RabbitMQ, SQS, Redis lists, a Postgres table) | each message goes to one consumer, then is gone | background jobs, work distribution |
| **Log / stream** (Kafka, Redis Streams, Postgres outbox read in order) | messages kept; many consumer groups read at their own pace | replay, audit, several independent consumers |

**Rules that save rework:**

- **Start in-process.** A function call or an in-process event dispatcher, plus a job queue for
  slow work, covers most products. Add a broker when you need durability across processes,
  fan-out to many consumers, or buffering against bursts.
- **Delivery is at least once.** Every consumer dedupes by message ID or is naturally idempotent.
- **Ordering is per key at best.** Kafka orders within a partition; most queues don't order at
  all once there are retries. If order matters, include a sequence or version and have consumers
  ignore older ones.
- **Publish from an outbox**, never "commit then publish" (see `concurrency-distributed.md`).
- **Version event schemas.** Add fields freely; never rename or change the meaning of one;
  consumers ignore unknown fields.
- **Poison messages**: a message that always fails must go to a dead-letter queue after N
  attempts, with an alert, or it blocks or loops forever.
- **Sync or async for the user?** If the user needs the result to continue (price quote, login),
  do it synchronously with a timeout. If not (email, report, sync to an accounting tool), queue
  it and show status.

## Multi-tenant SaaS architecture

A tenant is one customer organisation whose data must never be seen by another.

| Isolation model | Fits | Pros | Cons |
|---|---|---|---|
| **Shared tables with `tenant_id`** (plus row-level security) | most B2B SaaS with many small and mid tenants | one schema, one migration, cheap per tenant, easy cross-tenant reporting for operators | one missed filter leaks data; noisy neighbours share the database |
| **Schema per tenant** | tens to low thousands of tenants needing some separation | per-tenant backup and restore is easier | migrations run N times; connection and catalogue bloat at scale |
| **Database per tenant** | few large tenants, regulated data, contractual isolation | strongest isolation short of separate stacks; per-tenant restore and location | operational cost grows with tenants; cross-tenant queries are hard |
| **Stack per tenant** | enterprise or on-premises deals | full isolation, custom versions | you now run N products |

Hybrid is common: shared tables for everyone, with a dedicated database for the one tenant who
pays for it.

**Shared-table traps (the model most products use):**

- **Every query must be scoped.** Defence in depth: a tenant filter in the data-access layer, plus
  Postgres row-level security (RLS) as a backstop, plus tests that try to read another tenant's
  rows and must get nothing.
- **RLS bypasses**: table owners skip RLS unless the table has `FORCE ROW LEVEL SECURITY`;
  superusers and roles with `BYPASSRLS` always skip it. Run the app as a role that is neither.
- **Tenant context and connection pools**: set the tenant per transaction with
  `SET LOCAL app.tenant_id = '5'` or `set_config('app.tenant_id', '5', true)`. A plain session
  `SET` leaks to the next request that gets that connection, especially behind PgBouncer
  transaction pooling.
- **Defaults are dangerous.** A `tenant_id` column with a default value (such as 1) means a row
  built without an explicit tenant lands in the wrong tenant. Make it `NOT NULL` with no default,
  and add a test that every insert path names the tenant.
- **Unique constraints include the tenant**: `UNIQUE (tenant_id, email)`, not `UNIQUE (email)`,
  or one tenant's customer blocks another's signup and leaks that the email exists.
- **Human-facing numbers per tenant** (invoice 1001, customer 42) need a per-tenant counter, not a
  global sequence that reveals your total volume and has gaps.
- **Everything outside the database needs the tenant too**: cache keys, file storage paths,
  search indexes, job payloads (background jobs have no request to read the tenant from), log
  fields, rate limits, webhooks, outbound email sender identity.
- **Background and operator code** that must cross tenants should do so through one explicit,
  audited mechanism, not by turning off the filter.
- **Links and integrations are per tenant**: each tenant's emails link to that tenant's address,
  each tenant's third-party API keys are its own, no shared credentials across tenants.
- **Noisy neighbours**: per-tenant rate limits, query timeouts, job-queue fairness (round-robin by
  tenant instead of first in, first out), and visibility into the top tenants by load.
- **Lifecycle**: export and deletion of one tenant's data must be possible and tested, including
  backups' retention policy.

## Feature flags

A feature flag turns behaviour on or off at runtime without a deploy.

| Kind | Example | Lifetime | Default when the flag service fails |
|---|---|---|---|
| Release flag | ship code dark, turn it on per tenant | days to weeks, then delete | off |
| Ops kill switch | disable an expensive integration during an incident | permanent | on (the normal behaviour) |
| Experiment | A/B test a checkout change | until the test concludes | control variant |
| Entitlement | feature included in a paid plan | permanent, belongs in the billing model | the safe, lower tier |

- **Evaluate on the server** for anything that matters; a client-side flag is a hint, and the API
  must still enforce it.
- **Keep a registry** of what is switched off, why, who owns it and what turns it on. A feature
  built and left dark for months gets rebuilt by someone who didn't know it existed.
- **Delete release flags after rollout.** Each live flag doubles the paths to test; ten flags make
  1,024 combinations nobody tested.
- **Test both states** in CI for flags that are currently on in some tenants and off in others.
- **OpenFeature** (a CNCF project) is the vendor-neutral flag API if you want to avoid lock-in; a
  table of flags per tenant is enough for most small products.

## Design docs and ADRs

A **design doc** is written before building something big enough to get wrong: one to five pages.
An **architecture decision record (ADR)** is a short note recording one decision (format from
Michael Nygard, 2011). Keep ADRs in the repository (`docs/adr/0007-use-postgres-rls.md`), numbered,
never edited after acceptance except to mark them superseded.

```markdown
# ADR 0007: Enforce tenant isolation with Postgres row-level security
Status: Accepted (2026-11-02). Supersedes: none.
## Context
What forces are at play: requirements, constraints, the incident that prompted this.
## Decision
What we will do, in one or two sentences.
## Consequences
What becomes easier, what becomes harder, what we must now do (tests, monitoring).
## Alternatives considered
Each with the reason it lost.
```

A design doc adds: goals and non-goals, the requirements with numbers, the data model, the API,
the failure modes, the rollout and rollback plan, the migration plan, how success is measured, and
open questions. **Non-goals** prevent most scope creep. Review the doc before writing code; review
comments on a doc cost minutes, on a merged system cost weeks.

## Trade-off tables for common decisions

| Decision | Lean towards A when | Lean towards B when |
|---|---|---|
| Postgres (A) vs a document or key-value store (B) | relations, transactions, reporting, constraints; the default | huge write volume with simple access by key, or a schema you truly can't predict (JSONB in Postgres often covers this) |
| Postgres as the job queue (`SKIP LOCKED`) (A) vs Redis or a broker (B) | jobs must commit atomically with business data; modest volume (hundreds per second) | high throughput, many consumers, streaming, or the DB is already the bottleneck |
| Polling (A) vs SSE (B) vs WebSockets (C) | A: updates every 30 s are fine, simplest; B: server-to-client pushes over plain HTTP, auto-reconnect; C: two-way, low-latency (chat, collaborative editing) | proxies need care for B and C (buffering off, long timeouts) |
| Sync processing (A) vs a background job (B) | the user needs the result now and it takes under about 1 s | slow, retryable, or calls flaky third parties |
| Build (A) vs buy (B) | it is your differentiator, or vendors can't meet a hard requirement | commodity (auth, payments, email delivery, search at scale); count the cost of running it, not just writing it |
| Cache (A) vs make the query fast (B) | the data is expensive to compute and staleness is acceptable | an index or a better query fixes it; caching hides problems and adds invalidation bugs |
| Single-page app (A) vs server-rendered pages (B) | app-like interaction, offline (PWA), logged-in tools | content and SEO first, fast first load on weak devices |
| One region (A) vs multi-region (B) | almost always A, with backups in another region | legal data residency, or an availability target one region can't meet; multi-region writes are a large project |

### Failure-mode table (fill one in for every design)

| Component fails | What the user sees | Detection | Mitigation |
|---|---|---|---|
| Database down | errors on every page | health check, alert | restore plan, tested backups, read-only mode |
| Redis down | slower pages; lost rate limits | alert | treat cache as optional; fail open or closed by feature (rate limits on login fail closed) |
| Email provider down | confirmations delayed | queue depth alert | outbox plus retries |
| LLM API slow or down | assistant times out | latency and error metrics | timeout, fallback model, graceful message |
| Deploy goes wrong | errors after release | error rate alert | fast rollback, backward-compatible migrations |

## Classic system design questions: the ideas that carry them

Use the method above; these are the parts interviewers and real projects hinge on.

| System | Key ideas |
|---|---|
| **URL shortener** | read-heavy (often 100:1); ID generation (counter encoded in base62, or random with collision check); 301 vs 302 (302 if you need click analytics); cache hot links at the edge; abuse and malware checks |
| **Rate limiter** | token bucket or sliding window; atomic in Redis (Lua or a single command); per user, per IP, per tenant; what to do when the limiter store is down; return 429 with `Retry-After` |
| **Notification system** | per-channel queues (email, SMS, push); user preferences and quiet hours in the user's zone; templates with i18n; dedupe keys; retries and provider failover; delivery status webhooks |
| **Booking or scheduling** | prevent double-booking in the database, not in code: an exclusion constraint on a time range (below); holds that expire; time zones and DST; recurring series stored as a rule plus exceptions |
| **Chat** | WebSockets with a fan-out layer (Redis pub/sub or a broker) across app instances; message IDs for ordering and dedupe; offline delivery via push; read receipts as separate, lossy updates |
| **News feed / timeline** | fan-out on write (precompute each follower's feed) vs fan-out on read (merge at read time); hybrid for accounts with huge followings; cursor pagination |
| **File upload service** | direct-to-object-storage uploads with presigned URLs; size and type limits checked server-side; virus scan and processing in a queue; never serve uploads from the app's own origin without care (see `security.md`) |
| **Search and autocomplete** | Postgres full-text and trigram indexes go a long way; a dedicated engine when relevance tuning, facets or scale demand it; debounce on the client; index updates via the outbox |
| **Payments** | idempotency keys on every charge; store provider IDs; webhooks as the source of truth for final state; daily reconciliation against the provider; money as integer minor units or decimal, never float |
| **Multi-tenant SaaS** | the isolation table above; per-tenant config, limits and keys; tenant in every cache key and job |

```sql
-- PostgreSQL: no two bookings for the same cleaner may overlap in time
CREATE EXTENSION IF NOT EXISTS btree_gist;
ALTER TABLE booking ADD CONSTRAINT booking_no_overlap
  EXCLUDE USING gist (
    tenant_id WITH =,
    cleaner_id WITH =,
    tstzrange(starts_at, ends_at, '[)') WITH &&
  ) WHERE (status <> 'cancelled');
```

Two concurrent requests for overlapping slots: one succeeds, the other gets an exclusion-violation
error (SQLSTATE `23P01`) that the API turns into "that slot was just taken". No application lock
needed.

## Anti-patterns to name in a review

- **Distributed monolith**: services that share a database or must deploy together.
- **Shared database between services**: a schema change in one breaks another silently.
- **Premature generality**: a plugin system, a rules engine or a "configurable workflow builder"
  before three real cases exist.
- **Hidden coupling through the database**: module A reads module B's tables directly.
- **Golden hammer**: Kafka (or Kubernetes, or a graph database) because the team knows it, not
  because the problem needs it.
- **Synchronous chains**: request goes A to B to C to D; availability multiplies (four services at
  99.9 % each give about 99.6 %) and latency adds.
- **Designing for scale you don't have** while ignoring the failure modes you do have (no backups
  tested, no timeouts, no idempotency).

## Checklist for a design review

- [ ] Requirements have numbers; non-goals are written down.
- [ ] Data model shows ownership, invariants and which constraints the database enforces.
- [ ] Every cross-system write has an answer for "the process dies between these two lines".
- [ ] Tenant scoping covers DB, cache, files, jobs, search and logs.
- [ ] Failure-mode table is filled in, with detection for each row.
- [ ] Migration and rollback plan exist; the change can ship behind a flag.
- [ ] The decision is recorded in an ADR with the alternatives that lost.

Related: `performance-scaling.md`, `concurrency-distributed.md`, `databases-postgres.md`,
`apis-integrations.md`, `security.md`, `devops-infrastructure.md`, `code-quality-review.md`.
