# Caching, queues and Redis

Last checked: December 2026. When and how to cache, how caches go wrong (stale data, stampedes,
cross-tenant leaks), rate limiting, distributed locks and their real limits, job queues, pub/sub
and streams, and idempotency. Most examples use Redis; the same ideas apply to Valkey, Memcached
or a database table. For database-side locking and `SKIP LOCKED` queues see
`databases-postgres.md`; for retries, sagas and the outbox pattern see
`concurrency-distributed.md`.

## Redis, Valkey and the licence change (checked December 2026)

| Date | Event |
|---|---|
| Up to 7.2.4 | Redis under BSD-3-Clause. 7.2.4 was the last BSD release |
| March 2024 | Redis 7.4 onward moved to a dual licence: RSALv2 or SSPLv1, neither OSI-approved. Free to use inside your own product; the restriction targets companies selling Redis itself as a service |
| 28 March 2024 | Linux Foundation launched **Valkey**, a fork of Redis 7.2.4 under BSD-3-Clause, backed by major cloud vendors |
| 1 May 2025 | Redis 8.0 GA adds **AGPLv3** as a third licence option (source: redis.io legal page). Redis 8 also folds the former Redis Stack modules (JSON, query engine, time series, probabilistic types) into the main distribution |
| Late 2026 | Valkey 9.2.x current (9.2.1 released 26 Nov 2026, valkey.io) |

What it means in practice:
- Using Redis as a cache or queue behind your own app is allowed under any of these licences. The
  AGPL matters if you modify Redis itself and offer it over a network; RSAL and SSPL matter if you
  sell Redis as a service. Ask legal if you redistribute it.
- Valkey is wire-compatible with Redis 7.2, so `redis-py`, `ioredis`, Celery, RQ and BullMQ work
  against it. Features added to Redis after 7.2 (and Valkey's own later additions) diverge, so
  check both docs before relying on a newer command.
- Managed services increasingly default to Valkey. Pin the engine and major version in infra
  config so an upgrade is a choice.
- Python: use `redis` (redis-py); its `redis.asyncio` module replaced the old `aioredis`
  package. Node: `ioredis` or `node-redis`.

## Data types and what they are for

| Type | Use for | Commands | Trap |
|---|---|---|---|
| String | Cached values, counters, flags, locks | `GET`, `SET ... EX NX`, `INCR`, `GETEX` | Values up to 512 MB, but large values block the single command thread |
| Hash | Object with fields, per-field counters | `HSET`, `HGETALL`, `HINCRBY` | Per-field TTL needs Redis 7.4+ (`HEXPIRE`) or a recent Valkey; check your engine |
| List | Simple FIFO queue | `LPUSH`, `BRPOP`, `LMOVE` | Popped job is lost if the worker dies, unless you `LMOVE` to a processing list |
| Set | Membership, dedupe, tags | `SADD`, `SISMEMBER` | `SMEMBERS` on a huge set blocks; use `SSCAN` |
| Sorted set | Leaderboards, delayed jobs, sliding-window rate limits | `ZADD`, `ZRANGEBYSCORE`, `ZREMRANGEBYSCORE` | Score is a float; IDs larger than 2^53 lose precision |
| Stream | Durable event log with consumer groups | `XADD`, `XREADGROUP`, `XACK`, `XAUTOCLAIM` | Grows forever unless you `XADD ... MAXLEN ~ N` or `XTRIM` |
| Pub/sub | Fire-and-forget broadcast | `PUBLISH`, `SUBSCRIBE` | No storage; a disconnected subscriber misses messages |
| HyperLogLog | Approximate unique counts | `PFADD`, `PFCOUNT` | About 0.81 percent error |

**Never run `KEYS *` in production**: it scans every key and blocks the server. Use `SCAN` with a
`MATCH` pattern and a cursor. Same for `FLUSHALL` (rename or disable it with ACLs).

## Deciding to cache

Cache when the data is read far more than written, is expensive to compute or fetch, and can be
slightly stale. Do not cache to hide a slow query you can fix with an index (see
`databases-postgres.md`); the cache then hides the problem until it is cold, usually right after
a deploy or a restart under peak load.

Before adding a cache, write down:
1. **The key**, including every input that changes the answer: tenant, user or role, locale,
   currency, query parameters, API version.
2. **The staleness you can tolerate**, which sets the TTL.
3. **Who invalidates it**, on which writes.
4. **What happens when the cache is down**: fall through to the source (with a limit), or fail.

### Strategies

| Strategy | How | Good for | Watch out for |
|---|---|---|---|
| Cache-aside (lazy) | Read cache; on miss, load from DB and set with TTL | Default for most reads | Stampede on popular keys; stale until TTL or invalidation |
| Read-through | Cache library loads on miss | Same, with less code | Same |
| Write-through | Write DB then cache in the same code path | Read-after-write consistency | Two writes can interleave and leave the cache stale; prefer delete over set |
| Write-behind | Write cache, flush to DB later | High write volume, loss tolerable | Data loss on crash; rarely worth it |
| HTTP caching | `Cache-Control`, `ETag` at the browser or CDN | Public, cacheable responses | Never cache per-user responses on a shared CDN without `private` |

### Invalidation that works

- **Delete on write, don't update.** After the DB commit, `DEL` the key. The next read reloads it.
  Setting the new value from the writer races with a reader that loaded the old value just before.
- **Delete after commit, not before.** If you delete inside the transaction, a reader can reload
  the old value before the commit lands. Use an after-commit hook.
- **Version the key when bulk invalidation is needed:** store `tenant:42:catalog_version` and
  include it in every catalog key. Bumping the version invalidates everything at once without
  `SCAN` and `DEL`.
- **Always set a TTL**, even with explicit invalidation. It bounds the damage of a missed
  invalidation. Add random jitter (TTL x 0.9 to 1.1) so keys created together don't expire
  together.
- **Cache negative results** (not found) with a short TTL, or a flood of lookups for missing IDs
  goes straight to the database.

### Multi-tenant caching

The most dangerous cache bug in SaaS is a key that forgets the tenant: tenant B gets tenant A's
dashboard. Database row-level security cannot catch it, because the data never reaches the
database.

- Build keys through one helper that requires the tenant: `f"t:{tenant_id}:customer:{id}"`.
  Grep for raw key strings in review.
- Include the user or role when the response depends on permissions.
- `@lru_cache` or `functools.cache` on a function that takes `tenant_id` implicitly (from a
  context variable or global) shares results across tenants. Make the tenant an argument.
- Flushing one tenant's cache should be a version bump, not a `SCAN` over everyone's keys.

### Cache stampede

When a hot key expires, every concurrent request misses at once and hammers the source.

| Fix | How | Trade-off |
|---|---|---|
| Single flight (lock on miss) | First miss takes `SET lock:key token NX PX 10000`, loads, sets; others wait briefly and re-read or serve stale | Needs a lock timeout and a fallback if the loader dies |
| Serve stale while revalidating | Store value with a soft expiry inside it and a longer hard TTL; after soft expiry one request refreshes in the background | Users see slightly old data |
| Probabilistic early refresh | Each reader refreshes early with a probability that rises near expiry | No coordination; some duplicate loads |
| Pre-warm | A job refreshes known hot keys before they expire | Only for a known key set |

In-process, `asyncio` code can collapse concurrent misses with one shared future per key, which
removes most of the stampede without Redis coordination.

## Rate limiting

| Algorithm | Redis implementation | Behaviour |
|---|---|---|
| Fixed window | `INCR rl:{id}:{minute}` and `EXPIRE` on first hit | Simple; allows 2x the limit across a window boundary |
| Sliding log | Sorted set of timestamps; remove old, count, add | Exact; memory grows with the limit |
| Sliding window counter | Weighted sum of the current and previous fixed windows | Good approximation, cheap |
| Token bucket or GCRA | Lua script storing tokens and last refill time | Allows bursts up to the bucket size; smooth average |

- Do the check and increment **atomically**: one Lua script, or `INCR` then `EXPIRE` in a
  `MULTI` transaction. A separate `GET` then `SET` lets concurrent requests all pass.
- Key by the thing you want to protect: user ID or API key for fairness; IP for anonymous
  endpoints (behind a proxy, take the client IP from the trusted proxy's header only, see
  `devops-infrastructure.md`); account or email for login and password reset, so an attacker
  rotating IPs is still limited.
- Return `429 Too Many Requests` with `Retry-After`.
- Decide what happens when Redis is down: fail open for general API traffic (availability), fail
  closed for login, OTP and SMS sending (cost and abuse).

## Distributed locks and their limits

The correct single-instance Redis lock:

```python
import uuid
token = str(uuid.uuid4())
acquired = r.set("lock:invoice:42", token, nx=True, px=30_000)   # 30 s lease
# ... do work, shorter than the lease ...
RELEASE = """
if redis.call('get', KEYS[1]) == ARGV[1] then return redis.call('del', KEYS[1]) else return 0 end
"""
r.eval(RELEASE, 1, "lock:invoice:42", token)   # delete only if still ours
```

Why each part matters: `NX` makes acquisition atomic; the expiry prevents a crashed holder
locking forever; the random token plus compare-and-delete stops you releasing a lock that expired
and was taken by someone else.

**The limit:** a lease lock cannot guarantee mutual exclusion. A garbage-collection pause, a slow
network call or a VM freeze longer than the lease means two holders at once. Redlock (locking a
majority of several Redis nodes) does not remove this; the critique by Martin Kleppmann and the
reply by the Redis author are both worth reading before relying on it.

| You need | Use |
|---|---|
| Avoid duplicate work most of the time (efficiency) | Redis lease lock is fine |
| Never two writers, correctness depends on it | A fencing token (monotonic number checked by the storage on every write), or a database lock: `SELECT ... FOR UPDATE`, `pg_advisory_xact_lock`, or a unique constraint |
| One scheduler instance running a cron job | A unique constraint on `(job_name, run_date)` in the DB, or leader election in your orchestrator |

When the protected resource is a PostgreSQL row, lock in PostgreSQL. It is the only lock that
commits or rolls back together with the data.

## Job queues

Move work out of the request when it is slow (email, PDFs, LLM calls, image processing), can fail
and retry, or must happen later.

| Tool | Language | Broker | Fits | Watch out for |
|---|---|---|---|---|
| Celery | Python | Redis, RabbitMQ, SQS | Large Python systems, routing, chords, periodic tasks via beat | Complex config. With the Redis broker, a task not acknowledged within `visibility_timeout` (default 1 hour) is redelivered, so long tasks and far-future ETA tasks run twice unless you raise it |
| RQ | Python | Redis | Simple sync jobs | Fork per job by default; no native async |
| Arq | Python asyncio | Redis | Async FastAPI apps | Smaller ecosystem; check maintenance status before adopting |
| Dramatiq | Python | Redis, RabbitMQ | Simpler alternative to Celery | |
| BullMQ | Node.js | Redis | Node services, rate-limited and delayed jobs, flows | Needs `maxmemory-policy noeviction` |
| PostgreSQL table + `SKIP LOCKED` | Any | PostgreSQL | Low to moderate volume, jobs created in the same transaction as the data | Polling load; vacuum on high churn |
| In-process scheduler (APScheduler, `asyncio` tasks) | Python | None | Small single-instance apps | Runs once per process: 4 workers means 4 runs. Jobs are lost on restart |

Rules for every queue:
- **Assume at-least-once delivery.** Every job can run twice: worker crash after the work but
  before the acknowledgement, visibility timeouts, retries. Make jobs idempotent (below).
- **Enqueue after commit.** If you enqueue inside a transaction that then rolls back, the worker
  processes a row that does not exist. If you enqueue after commit and crash in between, the job
  is lost. The transactional outbox (write the job to a table in the same transaction, a relay
  pushes it) solves both; see `concurrency-distributed.md`.
- **Pass IDs, not objects.** The worker reloads current state. A pickled ORM object is stale and
  ties the job format to your code version.
- **Pass the tenant explicitly** and set it in the worker the same way requests do. A worker
  without tenant context tempts people to use a privileged database role.
- **Retry with exponential backoff and a cap**, then park the job in a dead-letter list you
  monitor. Distinguish retryable errors (timeouts, 5xx, 429) from permanent ones (validation,
  404); retrying a permanent error just delays the alert.
- **Set time limits** per job so one hung HTTP call doesn't hold a worker forever.
- **Deploys:** workers running old code receive jobs from new code and the reverse. Keep job
  signatures backward compatible for one release, like database columns.

## Pub/sub vs streams

| Need | Use | Why |
|---|---|---|
| Push live updates to connected browsers (websocket fan-out across app instances) | Pub/sub | Low latency; losing a message while disconnected is acceptable because the client reloads state on reconnect |
| Events that must not be lost, replay, multiple consumer groups | Streams | Persisted, acknowledged, pending list per consumer |
| Cross-service integration with ordering, retention, high volume | Kafka, NATS JetStream, RabbitMQ, or a cloud queue | Built for it; Redis memory is the limit |

Streams consumer basics: `XREADGROUP` to receive, `XACK` when done, and a periodic `XAUTOCLAIM`
to take over messages stuck with a dead consumer. Trim with `MAXLEN ~`.

## Idempotency keys and the exactly-once myth

**Exactly-once delivery does not exist** across a network. Retries make delivery at-least-once;
skipping retries makes it at-most-once. What you build is **exactly-once effect**: at-least-once
delivery plus an idempotent handler.

Idempotency patterns:
1. **Natural idempotency.** `SET status = 'paid'` is safe to repeat; `balance = balance - 10` is
   not.
2. **Dedupe table with a unique constraint.** Record the event or request ID in the same
   transaction as the effect:
   ```sql
   INSERT INTO processed_events (source, event_id) VALUES ('stripe', 'evt_123')
   ON CONFLICT DO NOTHING RETURNING 1;   -- no row returned = already processed, skip
   ```
   The unique constraint makes this race-free; a Redis `SET NX` check is not transactional with
   your database write.
3. **Idempotency-Key header for clients** (payments, order creation): store key, request hash,
   status and response. On a repeat with the same key return the stored response; with the same
   key and a different body return `422`; while the first is still running return `409`. Scope
   keys per tenant or API key and expire them (24 hours is common). See `apis-integrations.md`.
4. **Side effects outside your DB** (email, SMS, third-party charges): pass your own idempotency
   key to the provider when it supports one, and record "sent" before or atomically with the
   call according to which failure is worse: a duplicate email or a missing one.

## Running Redis safely

- **Separate cache and queue instances** (or at least databases with different policies). A
  cache wants `maxmemory` with `allkeys-lru` or `allkeys-lfu`; a queue must use `noeviction`,
  otherwise Redis silently evicts jobs under memory pressure. Redis's default
  `maxmemory-policy` is `noeviction`, which turns a full cache into write errors.
- **Persistence.** RDB snapshots lose the writes since the last snapshot; AOF with
  `appendfsync everysec` loses about a second. A pure cache can run without persistence. A
  queue needs AOF or a broker designed for durability.
- **Security.** Never expose 6379 to the internet; bind to a private network, require a password
  or ACL user (ACLs since Redis 6), and disable dangerous commands for the app user. Docker
  published ports bypass host firewalls such as UFW (see `devops-infrastructure.md`). Keep the
  server patched: a critical Lua scripting flaw (CVE-2025-49844) was disclosed in October 2025.
  If you don't use `EVAL`, deny it through ACLs.
- **Latency.** Redis runs commands on one main thread. One `HGETALL` on a million-field hash or a
  big Lua script stalls every client. Use `SLOWLOG GET` and `--bigkeys` to find offenders.
- **Clients.** One connection pool per process, created at startup; set socket timeouts and
  `health_check_interval`. Create the async client inside the running event loop.
- **Monitor** `used_memory`, `evicted_keys`, `connected_clients`, `blocked_clients`, hit ratio
  (`keyspace_hits` vs `keyspace_misses`), queue lengths and dead-letter size.

## Checklist before shipping a cache or queue

- Key includes tenant and every input that changes the result.
- TTL set, with jitter; invalidation happens after commit.
- Behaviour defined for Redis down: fail open or closed, chosen deliberately.
- Stampede protection on hot keys.
- Jobs idempotent, retried with backoff, time-limited, dead-lettered and monitored.
- Jobs enqueued after commit (or through an outbox) and carry the tenant ID.
- Eviction policy right for the instance's role; persistence matches the data's value.
- Redis not reachable from the internet, password or ACL set.
