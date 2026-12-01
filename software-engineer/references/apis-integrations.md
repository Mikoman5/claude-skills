# APIs and integrations

Last checked: December 2026. Designing APIs others will call (style, versioning, pagination,
errors, idempotency, rate limits), receiving and sending webhooks, OAuth 2 and OpenID Connect,
calling third-party APIs without letting them take you down, payments, email deliverability,
SMS, and maps. Provider-specific details (field names, limits, prices) change often: check the
provider's current docs before quoting them. For framework code see `backend-fastapi.md`; for
security review see `security.md`.

## Choosing an API style

| Style | Pick when | Costs | Watch out for |
|---|---|---|---|
| REST over JSON | Public APIs, CRUD, anything cached by HTTP, most web and mobile backends | Over- or under-fetching; many round trips for nested data | Inconsistent naming and error shapes across endpoints |
| GraphQL | Many client types needing different shapes of a rich graph; a team owning a gateway | Harder caching, query cost control, N+1 in resolvers | Unbounded query depth and size (denial of service), per-field authorisation, introspection exposing the schema |
| gRPC | Internal service-to-service, streaming, strict contracts, polyglot | Not browser-native (needs gRPC-Web or a proxy); binary is harder to debug | Deadlines must be set on every call; versioning protobuf fields (never reuse a field number) |
| Server-sent events / websockets | Live updates | Stateful connections, proxy timeouts | See `devops-infrastructure.md` for Nginx settings |

A small team building one web app plus one mobile app should usually pick REST and generate
client types from the OpenAPI schema FastAPI already produces.

## REST design that ages well

- **Resources are nouns, methods are verbs.** `POST /invoices/{id}/send` is acceptable for an
  action that is not CRUD; don't contort it into a `PATCH`.
- **Method semantics matter for retries.** `GET`, `PUT`, `DELETE` are idempotent by definition;
  `POST` and `PATCH` are not unless you add an idempotency key. Proxies and clients retry
  idempotent methods automatically.
- **Status codes:** `200` with body, `201` with a `Location` header on create, `204` no body,
  `400` malformed, `401` not authenticated, `403` authenticated but not allowed, `404` not found
  **or not yours** (return 404 for another tenant's object so you don't confirm it exists),
  `409` conflict (state or version), `422` validation (FastAPI's default), `429` rate limited,
  `5xx` your fault.
- **Errors in one shape everywhere.** Use RFC 9457 Problem Details (`application/problem+json`
  with `type`, `title`, `status`, `detail`, `instance`; RFC 9457 replaced RFC 7807 in 2023) or
  your own consistent envelope. Include a machine-readable code clients can branch on and a
  request ID they can quote to support. Never include stack traces, SQL or internal hostnames.
- **Money** as integer minor units plus a currency code (`{"amount": 1999, "currency": "CAD"}`)
  or a decimal string. Never a JSON float.
- **Time** as ISO 8601 with offset (`2026-12-01T14:00:00Z`). Dates without time as `YYYY-MM-DD`,
  and say in which time zone a "day" is counted.
- **IDs as strings** in JSON if they can exceed 2^53 (JavaScript loses precision on large
  integers).
- **Optimistic concurrency:** return an `ETag` or `version`, accept `If-Match`, reply `412` (or
  `409`) when it changed. This stops two people editing the same record silently overwriting each
  other.

### Versioning

| Approach | Example | Notes |
|---|---|---|
| URL prefix | `/v1/invoices` | Most visible, easiest to route and cache. Common default |
| Header | `Accept: application/vnd.example.v2+json` or a custom version header | Cleaner URLs, harder to test in a browser |
| Date-based | `API-Version: 2026-11-01` | Fine-grained; each change is pinned to a date (used by several payment providers) |
| No versions, only additive change | | Works for internal APIs whose clients you deploy together |

Additive changes (new optional field, new endpoint) are not breaking. Removing or renaming a
field, changing a type, making an optional input required, or changing a default is breaking.
For a PWA or mobile app, old clients stay installed for weeks or months: keep the server
compatible with the oldest client you still support, and ship a "please update" path.

### Pagination

| Method | How | Pros | Cons |
|---|---|---|---|
| Offset | `?limit=50&offset=100` | Jump to page N, simple | Slow at deep offsets (the database reads and discards rows); rows shift when data changes, causing duplicates and gaps |
| Cursor (keyset) | `?limit=50&after=<opaque>`, where the cursor encodes the last `(created_at, id)` | Fast at any depth, stable under inserts | No random page jumps |

Keyset pagination must order by a unique tiebreaker: `ORDER BY created_at DESC, id DESC` and
`WHERE (created_at, id) < (:c, :i)`. Ordering by a non-unique column alone skips or repeats rows.
Make cursors opaque (base64 of JSON) so you can change them later. Cap `limit` on the server.

### Rate limits and quotas

Return `429` with `Retry-After`. Many APIs also send remaining-quota headers; an IETF draft
standardises `RateLimit` and `RateLimit-Policy` fields, but naming varies across providers, so
document yours. Limit per API key or user, and per tenant for fairness in SaaS. See
`caching-queues-redis.md` for algorithms.

### Idempotency keys

For any `POST` that moves money, sends messages or creates orders, accept an `Idempotency-Key`
header (an IETF draft standardises this). Store key, request fingerprint and response; replay the
stored response on a repeat. Details in `caching-queues-redis.md`.

## Webhooks you receive

A webhook is an HTTP call from a provider to your server when something happens. Treat every one
as untrusted, duplicated, late and out of order.

1. **Verify the signature on the raw request bytes**, before parsing. Re-serialising parsed JSON
   changes whitespace and key order and breaks the HMAC. In FastAPI, read `await request.body()`.
   Compare with a constant-time function (`hmac.compare_digest`).
2. **Check the timestamp** in the signed payload and reject anything outside a tolerance (5
   minutes is typical) to stop replays.
3. **Respond fast.** Store the event and enqueue processing; return `2xx` within a few seconds.
   Slow handlers time out and the provider retries, creating duplicates.
4. **Dedupe on the event ID** with a unique constraint, in the same transaction as the effect.
5. **Don't trust order.** `payment.succeeded` can arrive before `payment.created`. Either fetch
   the current object from the provider's API when an event arrives (the event is a nudge, the
   API is the truth), or compare a version or timestamp and ignore older states.
6. **Expect retries for days** after an outage, and have a way to replay or backfill from the
   provider's event list for anything you missed.
7. **Route by tenant safely.** For per-tenant integrations, use a per-tenant webhook URL or secret
   and look up the tenant from the verified secret, never from a field in the body.
8. **A failing signature check is a security event.** Log it with source IP, rate limit it, but
   don't alert on every one: scanners and your own misconfiguration both produce them.

## Webhooks you send

- Sign each delivery: HMAC-SHA256 over the message ID, timestamp and body (`id + "." + timestamp + "." + body`, the Standard Webhooks shape; Stripe signs `timestamp + "." + body`) with a per-subscriber secret, sent
  in headers. The Standard Webhooks specification (standardwebhooks.com) is a reasonable shape.
- Include an event ID, type, timestamp and API version. Keep payloads small or send IDs only.
- Deliver from a queue, retry with exponential backoff for a day or more, then mark the endpoint
  failing and notify the owner. Disable after sustained failure.
- **SSRF:** a customer-supplied URL can point at `http://169.254.169.254/` (cloud metadata),
  `localhost` or your private network. Resolve the hostname, reject private, loopback and
  link-local ranges, re-check after redirects (or disable redirects), and send from an egress
  proxy without access to internal services. See `security.md`.
- Time out each delivery (5 to 10 seconds) so a slow customer endpoint can't fill your workers.

## OAuth 2 and OpenID Connect

OAuth 2 delegates **authorisation** (an access token to call an API). OpenID Connect (OIDC) adds
**authentication** on top (an ID token saying who the user is). "Sign in with Google" is OIDC.

| Flow | Use for | Status |
|---|---|---|
| Authorization code + PKCE | Every user-facing app: web server apps, SPAs, mobile, desktop | The default. RFC 9700 (OAuth 2.0 Security Best Current Practice, January 2025) recommends PKCE for all clients |
| Client credentials | Server-to-server with no user | Fine; keep the secret in a secret store |
| Device authorization | TVs, CLIs without a browser | Fine |
| Refresh token | Getting new access tokens | Rotate on use for public clients; detect reuse and revoke the family |
| Implicit | | Deprecated: tokens in the URL fragment leak |
| Resource owner password | | Deprecated: the app sees the user's password |

Checklist for a login or "connect your account" integration:
- `state` parameter, random and bound to the user's session, checked on callback (CSRF).
- PKCE `code_verifier` / `code_challenge` with `S256`.
- Exact redirect URI matching registered at the provider. No wildcards, no open redirects on
  your callback page.
- Verify ID tokens: signature against the provider's JWKS, `iss`, `aud` equals your client ID,
  `exp`, and `nonce` if you sent one. Use a maintained library (Authlib, `PyJWT` or `joserfc` in
  Python; `openid-client` in Node) and check its last release date before adopting it.
- Identify users by `iss` + `sub`, never by email alone. An email can change or be unverified;
  linking accounts by email has caused account takeovers.
- Store third-party refresh tokens encrypted at rest, per tenant. Handle `invalid_grant` (user
  revoked access, password changed, token expired) by marking the connection broken and asking
  the owner to reconnect, rather than retrying forever.
- Request the smallest scopes. Google, Microsoft and others require app verification for
  sensitive scopes, which can take weeks; plan for it.
- In a SPA, the backend-for-frontend pattern (the server does the OAuth exchange and gives the
  browser an HttpOnly session cookie) keeps tokens out of JavaScript and away from XSS.

## Calling third-party APIs

Every external call will eventually be slow, fail, or return something unexpected. Design for it.

**Timeouts on every call.** `requests` has no default timeout and will wait forever. `httpx`
defaults to 5 seconds. Set connect and read timeouts explicitly per integration, based on the
provider's real latency, and keep the total below your own request timeout.

**Retries, carefully.**

| Retry | Don't retry |
|---|---|
| Connection errors, timeouts on idempotent calls | `4xx` other than `408`, `425`, `429` |
| `429` (honour `Retry-After`) | Non-idempotent `POST` without an idempotency key (you may charge twice) |
| `502`, `503`, `504` | Validation errors, auth errors (fix and alert instead) |

Use exponential backoff with **full jitter**: `sleep(random.uniform(0, min(cap, base * 2**n)))`.
Without jitter, all clients retry in lockstep and hit the recovering service together. Cap
attempts (3 to 5) and total time. Retries multiply across layers: 3 retries in the client x 3 in
a proxy x 3 in the job queue is 27 calls.

**Circuit breaker.** After N consecutive failures, stop calling for a cool-down period and fail
fast (or serve a fallback), then let one trial call through. This protects your worker pool and
the struggling provider.

**Bulkheads.** Give each integration its own connection pool or concurrency limit
(`asyncio.Semaphore`, separate queue) so one slow provider can't consume every worker.

**Other habits:**
- One shared `httpx.AsyncClient` per provider, created at startup, for connection reuse.
- Log request ID, provider, endpoint, status and duration; never log tokens, full card data or
  personal data in bodies.
- Validate responses with a schema (Pydantic); providers add, remove and null fields.
- Record calls in tests (VCR-style cassettes or `respx`) but also keep one contract test that hits
  the provider's sandbox on a schedule, to notice when they change.
- Keep provider SDK versions pinned and read changelogs; payment and messaging SDKs ship breaking
  changes on major versions.

## Payments

- **Never touch raw card numbers.** Use the provider's hosted fields, checkout page or mobile SDK
  so card data goes straight to them. That keeps you in the lightest PCI DSS scope (a
  self-assessment such as SAQ A). Storing a card means storing the provider's token or customer
  ID only.
- **The webhook is the source of truth** for payment status. The browser redirect after checkout
  can be closed, duplicated or forged. Fulfil on the verified webhook (and reconcile with the
  provider's API).
- **Idempotency keys on every create or charge call**, derived from your own record ID (for
  example `invoice-842-attempt-1`), so a retry after a timeout cannot double charge.
- **Amounts in minor units** with an explicit currency; compute tax and totals in `Decimal` and
  round once, at the documented step. See `math.md`.
- **Model the payment as a state machine** in your database (pending, requires_action, succeeded,
  failed, refunded, disputed) and only move forward on verified events.
- **Strong Customer Authentication / 3-D Secure** can interrupt any payment with a challenge;
  off-session charges on saved cards can fail with "authentication required". Have a path that
  emails the customer a link to complete it.
- **Multi-tenant marketplaces** (each tenant gets paid): use the provider's platform product
  (connected accounts) so funds and liability sit with each tenant. Never route one tenant's
  payments through another tenant's keys or account.
- **Test mode and live mode keys are different.** A deploy that ships test keys takes no money and
  reports success.
- Reconcile daily: provider payouts vs your ledger. Differences reveal missed webhooks.

## Email deliverability

Sending mail that lands in the inbox needs three DNS records on the sending domain:

| Record | What it proves | Common mistake |
|---|---|---|
| SPF (TXT `v=spf1 ...`) | Which servers may send for the envelope domain | More than 10 DNS lookups (silently fails); several SPF records instead of one |
| DKIM (TXT at `selector._domainkey`) | The message was signed by the domain and not altered | Provider's DKIM not enabled, so mail is signed with the provider's domain |
| DMARC (TXT at `_dmarc`) | Policy when SPF or DKIM fail, and alignment with the visible From domain | Missing; or jumping straight to `p=reject` before reading reports |

Since February 2024, Google and Yahoo require bulk senders (about 5,000+ messages a day to their
users) to have SPF, DKIM and DMARC, one-click unsubscribe for marketing mail (RFC 8058
`List-Unsubscribe-Post`), and a spam complaint rate under 0.3 percent; Microsoft announced
similar rules for Outlook consumer domains in 2025. Every sender should meet them anyway.

- Send through a transactional email provider (API over HTTPS) rather than your own SMTP server.
  Many cloud and VPS hosts block outbound ports 25 and sometimes 465; port 587 with STARTTLS or an
  HTTPS API is the usual way out.
- Separate transactional mail (receipts, password resets) from marketing on different
  subdomains or streams, so a marketing complaint spike doesn't block password resets.
- Handle bounces and complaints via the provider's webhooks: stop sending to hard-bounced and
  complaining addresses.
- In multi-tenant products, sending "as" a tenant needs that tenant's domain authenticated (their
  DNS records), or send from your domain with their name and a `Reply-To`. Never spoof a domain
  you can't sign for.
- Plain-text alternative, a real From address, no URL shorteners, and links on your own domain.

## SMS

- Store and send numbers in **E.164** (`+15145551234`). Parse with a library (libphonenumber or
  its ports), not regexes.
- A segment is 160 GSM-7 characters or 70 UCS-2 characters. One accented or emoji character can
  switch the whole message to UCS-2 and double the cost.
- Honour `STOP` (and local equivalents such as `ARRET` in French) and keep consent records.
  Carriers filter unregistered traffic: US application-to-person messaging on ordinary numbers
  requires 10DLC brand and campaign registration, and other countries have their own rules.
  Check the provider's docs for your countries.
- Rate limit and fail closed on anything that sends SMS from public input (OTP, "text me a
  link"): SMS pumping fraud uses your form to send to premium numbers at your expense.
- Delivery receipts are best effort. Don't build critical logic on "delivered".

## Maps and geocoding

- **Coordinate order:** GeoJSON and PostGIS use longitude, latitude. Most map APIs and humans say
  latitude, longitude. Swapped coordinates put Montreal in Antarctica. Name variables `lat` and
  `lng`, never `x` and `y`.
- **Geocoding is fuzzy.** Store the returned confidence or match type; a postal-code centroid or a
  city-level fallback can be kilometres off. Flag low-confidence results for a human rather than
  silently pinning them.
- **Caching is governed by the provider's terms.** Some restrict how long you may store
  geocoding results or forbid storing them for use on another provider's map. Read the terms
  before building a geocode table. The public OpenStreetMap Nominatim server allows at most one
  request per second and requires an identifying User-Agent; bulk work needs your own instance or
  a commercial provider.
- **Straight-line distance (haversine) is not travel time.** Use a routing API or engine for
  scheduling and dispatch; cache route matrices because they are the expensive call. See
  `math.md` for haversine and `algorithm-design.md` for routing problems.
- Restrict browser API keys by HTTP referrer and by API, and server keys by IP. A leaked
  unrestricted maps key is billed to you.

## Integration checklist

- Timeouts, retries with jitter only where safe, circuit breaker, per-provider concurrency limit.
- Webhooks: raw-body signature check, timestamp tolerance, dedupe by event ID, fast `2xx`, async
  processing, no order assumptions.
- Idempotency keys on every call that creates or charges.
- Credentials per tenant, encrypted, with a "connection broken, reconnect" state.
- Sandbox vs production keys checked at startup.
- A runbook entry: how to see the integration is failing, and how to replay what was missed.
