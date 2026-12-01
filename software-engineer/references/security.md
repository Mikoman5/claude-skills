# Security

Last checked: December 2026. Application security for web and API backends: the OWASP Top 10 as
a working checklist, authentication and sessions, password storage, authorisation and tenant
isolation, injection, XSS, CSRF, SSRF, uploads, secrets, supply chain, headers, safe logging,
privacy basics, and how to review code for security. This is defensive guidance for building
and reviewing your own systems. It is not a substitute for a professional penetration test before
handling payments, health data or large volumes of personal data. Prompt injection and LLM
guardrails are in `ai-evals-safety.md`.

## How to think about it

1. **Find the trust boundaries.** Every place data crosses from less trusted to more trusted:
   browser to API, webhook to handler, tenant to shared database, user file to image library, LLM
   output to a tool call or HTML page. Most bugs sit on a boundary where input was assumed clean.
2. **Deny by default.** A new endpoint, table, role or bucket starts closed. Access is granted by
   an explicit check that a reviewer can see.
3. **Defence in depth.** Assume one layer fails: app check plus database row-level security,
   input validation plus parameterised queries plus output encoding.
4. **Fail closed.** When the tenant, the user, a signature or a config value is missing, refuse.
   Never fall back to "admin" or "all".
5. **Least privilege** for database roles, cloud credentials, API keys, containers and people.

## OWASP Top 10:2025 in practice

The current edition is the **OWASP Top 10:2025** (top10.owasp.org). It was presented as a release
candidate on 6 November 2025 and finalised in early 2026, replacing the 2021 edition. Changes
from 2021: Server-Side Request Forgery was folded into Broken Access Control; "Vulnerable and
Outdated Components" widened into **Software Supply Chain Failures**; Security Misconfiguration
rose to second; **Mishandling of Exceptional Conditions** is new.

| Code | Category | What it looks like in a FastAPI/React SaaS | First defence |
|---|---|---|---|
| A01:2025 | Broken Access Control (includes SSRF) | `GET /invoices/{id}` returns any tenant's invoice; a user edits their own `role` field; a URL fetcher reaches cloud metadata | Object-level checks on every route, tenant scoping plus RLS, server-side role checks, SSRF egress rules |
| A02:2025 | Security Misconfiguration | Debug mode on, default credentials, open CORS with credentials, Postgres or Redis port published, verbose errors | Hardened defaults in code, config review in CI, no ports exposed but 80/443 |
| A03:2025 | Software Supply Chain Failures | Malicious or hijacked npm or PyPI package, unpinned base image, compromised CI action | Lockfiles, pinned versions and digests, minimal dependencies, scanning, least-privilege CI tokens |
| A04:2025 | Cryptographic Failures | Plain HTTP, weak password hashes, secrets in code, home-made encryption | TLS everywhere, Argon2id, vetted libraries, key management |
| A05:2025 | Injection | SQL built with f-strings, shell commands with user input, template injection, LLM output executed | Parameterised queries, no shell, autoescaping templates |
| A06:2025 | Insecure Design | Password reset that reveals accounts, no rate limit on OTP, trust in client-side price | Threat model the feature before building it |
| A07:2025 | Authentication Failures | Credential stuffing, no MFA for admins, sessions that never expire, JWT accepted unsigned | Rate limits, MFA, session expiry and rotation, maintained auth libraries |
| A08:2025 | Software or Data Integrity Failures | Unsigned webhooks accepted, pickle of untrusted data, auto-update without signature | Verify signatures, never deserialize untrusted pickles or YAML with `load` |
| A09:2025 | Security Logging and Alerting Failures | No log of failed logins or permission denials; nobody alerted | Log security events with context, alert on patterns |
| A10:2025 | Mishandling of Exceptional Conditions | An exception path skips the authorisation check, fails open, or leaks a stack trace | Fail closed, central exception handling, test the error paths |

## Authentication and sessions

**Prefer a proven implementation** (your framework's session system, a maintained library, or an
identity provider) over writing login from scratch. If you build it, you own all of this:

- **Sessions in HttpOnly cookies** with `Secure`, `SameSite=Lax` (or `Strict`), a narrow `Path`,
  and preferably the `__Host-` name prefix (forces `Secure`, `Path=/`, no `Domain`). JavaScript
  can't read an HttpOnly cookie, so XSS can't steal it.
- **Rotate the session ID at login** and on privilege change (prevents session fixation).
  Server-side sessions can be revoked; stateless tokens can't until they expire.
- **Idle and absolute timeouts.** Short for admin and operator sessions.
- **Logout invalidates server-side**, not just in the browser.
- **MFA** for owners, admins and operators at least. TOTP or passkeys (WebAuthn) over SMS codes,
  which can be intercepted through SIM swaps.
- **Login responses don't reveal whether the account exists** ("email or password is wrong"), and
  neither do password reset or signup pages, within reason.
- **Rate limit** login, reset and OTP per account and per IP, with backoff. Lock nothing
  permanently (that hands attackers a denial-of-service switch).
- **Password reset tokens:** random (at least 128 bits), single use, short expiry (under an hour),
  stored hashed, invalidated when the password changes. Reset links must use your configured base
  URL, never the request's `Host` header (host header injection sends the link to an attacker's
  domain).

### JWTs: the traps

| Trap | Fix |
|---|---|
| Library accepts `alg: none` or switches from RS256 to HS256 using the public key as the secret | Pass an explicit allowed `algorithms=[...]` list on decode |
| No expiry, or long expiry with no revocation | Short-lived access tokens (minutes) plus refresh tokens you can revoke |
| Token in `localStorage` | Any XSS reads it. Prefer HttpOnly cookies (with CSRF protection) for browser apps |
| Sensitive data in the payload | JWTs are signed, not encrypted: anyone can base64-decode them |
| Not checking `aud` and `iss` | A token issued for another service is accepted by yours |
| Trusting claims for tenant or role without re-checking the database | A demoted user keeps admin until expiry; fine only if expiry is short and you accept that window |

## Password storage

Hash with a slow, salted, memory-hard function. OWASP's Password Storage Cheat Sheet recommends
**Argon2id** (minimum 19 MiB memory, 2 iterations, parallelism 1), with **scrypt** or **bcrypt**
(work factor 10 or more) as fallbacks where Argon2id is unavailable. In Python, `argon2-cffi` or
`pwdlib`; `passlib` has gone largely unmaintained, so check before adopting it.

- bcrypt only uses the first 72 bytes of the password. Long passphrases beyond that are
  truncated, and pre-hashing to get around it has its own traps; prefer Argon2id.
- Re-hash on login when parameters change (`check_needs_rehash`).
- Never MD5, SHA-1 or SHA-256 alone for passwords, never reversible encryption.
- Allow long passwords (64+ characters) and paste; check new passwords against known-breached
  lists (k-anonymity range APIs exist for this). Drop composition rules and forced periodic
  changes, in line with NIST SP 800-63B.

## Authorisation and tenant isolation

Broken access control has been the top web risk in both of the last two OWASP editions. The
pattern behind most incidents is **BOLA** (broken object-level authorisation): the route checks
that you are logged in, but not that this object is yours.

- **Every query that loads by ID also filters by owner or tenant:**
  `select(Invoice).where(Invoice.id == id, Invoice.tenant_id == ctx.tenant_id)`. A route that
  fetches by ID and checks ownership afterwards is one forgotten `if` away from a leak.
- **Tenant comes from the authenticated session or token, never from the request body, query or
  a header the client controls.**
- **Return 404 for other tenants' objects**, not 403.
- **Mass assignment:** a `PATCH` that copies every JSON field onto the model lets a user set
  `role`, `tenant_id`, `is_paid`. Use separate input schemas (Pydantic models) listing only
  editable fields.
- **Function-level checks:** admin routes need a role check on the server; hiding the button in
  React changes only what honest users see.
- **Second wall in the database:** PostgreSQL row-level security with the tenant set per
  transaction. The setup, the bypass traps (superuser, `BYPASSRLS`, table owner, views, pooled
  connections) and how to test isolation are in `databases-postgres.md`.
- **Everything else that holds tenant data needs the tenant too:** cache keys
  (`caching-queues-redis.md`), file storage paths and signed URLs, search indexes, background jobs,
  exports, logs, analytics, and LLM context and embeddings (a retrieval query without a tenant
  filter leaks documents into another tenant's answers).
- **Operator and support access** to tenant data goes through an explicit, logged path, ideally
  one the tenant switches on.
- **Test it:** two tenants in fixtures, every endpoint tried across the wall. Generate the test
  list from the route table so new routes are covered automatically.

## Injection

- **SQL:** parameters always (`text("... where id = :id")`, ORM expressions). Identifiers such as
  column names for sorting can't be parameters: map user input through an allow-list dict. `LIKE`
  patterns need `%` and `_` escaped. Utility statements such as `SET LOCAL` don't take parameters,
  so use `set_config()` with a bound value instead.
- **Shell:** avoid it. `subprocess.run([...], shell=False)` with a list of arguments; never
  `os.system` or `shell=True` with input. Prefix user-supplied file names with `./` or use `--` so
  a name starting with `-` isn't read as a flag.
- **Templates:** Jinja2 with autoescape on; never render a user-supplied string *as a template*
  (server-side template injection runs code).
- **Deserialization:** never `pickle.loads`, `yaml.load` (use `yaml.safe_load`) or
  `eval` on untrusted data.
- **Path traversal:** user-supplied names joined into paths (`../../etc/passwd`). Generate your
  own storage names; if you must use theirs, resolve and check the result is inside the base
  directory.
- **LLM output is untrusted input.** Treat model output that becomes SQL, shell, HTML, a URL or a
  tool argument exactly like user input. See `ai-evals-safety.md`.

## XSS

- React escapes text by default. The holes: `dangerouslySetInnerHTML`, `href` or `src` built from
  user data (`javascript:` URLs), rendering Markdown or LLM output to HTML, inserting HTML from a
  rich text editor, and server-rendered templates with autoescape off.
- Sanitise HTML you must render with DOMPurify (client) or `nh3` (Python), with an allow-list.
- Validate URLs: allow only `http:` and `https:` (and `mailto:` if needed).
- Add a **Content Security Policy** as the safety net (below). A strict CSP with no
  `unsafe-inline` scripts turns most XSS into a blocked request.

## CSRF

Cookie-authenticated endpoints that change state need protection, because the browser attaches
cookies to cross-site requests.
- `SameSite=Lax` cookies block most cross-site `POST`s; add a CSRF token or require a custom header
  (which forces a CORS preflight) for defence in depth.
- Never change state on `GET`.
- APIs authenticated only by a bearer token in a header are not exposed to CSRF, but are exposed to
  token theft through XSS.
- **CORS is not access control.** `Access-Control-Allow-Origin: *` with credentials is refused by
  browsers; reflecting any `Origin` with `Allow-Credentials: true` lets any site act as the user.
  Use an explicit allow-list.

## SSRF

Any feature where the server fetches a URL from user input: webhooks you send, "import from URL",
link previews, image proxies, PDF renderers loading remote assets, LLM browsing tools.
- Allow-list destinations when possible.
- Otherwise resolve the hostname and reject loopback, private (RFC 1918), link-local
  (`169.254.0.0/16`, cloud metadata) and IPv6 equivalents; connect to the IP you checked (to defeat
  DNS rebinding); re-check every redirect or disable redirects.
- Run fetchers in a network segment that can't reach the database, Redis, Docker socket or
  internal admin endpoints. On cloud VMs, require the token-based metadata service (for example
  IMDSv2 on AWS).

## File uploads

- Limit size at the proxy (`client_max_body_size` in Nginx) and in the app.
- Check type by content (magic bytes), not by extension or the client's `Content-Type`.
- Store outside the web root, under generated names, ideally in object storage; serve with
  `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`, or from a separate
  domain, so an uploaded HTML or SVG can't run script on your origin.
- SVG is script-capable. Sanitise or rasterise it.
- Re-encode images to strip metadata (GPS location in phone photos) and neutralise malformed
  files; keep image libraries patched (they parse hostile input).
- Unzipping: guard against zip bombs (total size limit) and zip slip (entries with `../`).
- Signed URLs for private files: short expiry, scoped to tenant.

## Secrets management

- Not in the repo, not in the Docker image, not in the frontend bundle. Anything in a Vite
  `VITE_*` variable ships to every browser.
- Load from environment or a secret manager at runtime; `.env` files stay out of git
  (`.gitignore`) and out of image build context (`.dockerignore`).
- Scan for committed secrets (gitleaks, trufflehog, GitHub secret scanning) in CI and pre-commit.
  A secret that reached git history is compromised: **rotate it**, then clean history.
- One key per environment and per tenant integration; scoped permissions; documented rotation.
- Don't pass secrets on command lines (visible in `ps` and shell history) or log them.

## Dependency and supply-chain security

2025 brought repeated large compromises of npm packages, including self-propagating malware that
stole publish tokens and republished infected versions. Treat dependencies as code you run with
full privileges.

- **Lockfiles committed and used:** `npm ci` (not `npm install`) in CI and Docker; `uv lock` /
  `uv sync --frozen` or `pip install --require-hashes` in Python.
- **Fewer dependencies.** Each one is an attack surface and a maintenance cost. Question tiny
  utility packages.
- **Delay adoption of brand-new versions** for a few days where your tooling supports a minimum
  release age; most malicious versions are caught and pulled within that time.
- **Install scripts** (`postinstall`) run arbitrary code at install time. Consider
  `npm ci --ignore-scripts` where the build allows, and review packages that need them.
- **Scan:** `npm audit`, `pip-audit`, OSV-Scanner, Dependabot or Renovate. Triage by
  reachability; don't drown in low-severity noise.
- **Pin CI actions to a commit SHA** and give CI tokens the least permissions. Pin Docker base
  images by digest for reproducibility, and rebuild regularly to pick up patches.
- **Typosquatting:** check the exact package name and publisher before adding anything an LLM or
  a blog post suggested. LLMs sometimes invent package names that attackers then register.
- Keep a software bill of materials (SBOM) if customers or regulators ask.

## Security headers

| Header | Value to start from | Purpose |
|---|---|---|
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` | Forces HTTPS. Add `preload` only when every subdomain is HTTPS forever |
| `Content-Security-Policy` | `default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'` then widen as needed | Limits script sources; stops clickjacking with `frame-ancestors` |
| `X-Content-Type-Options` | `nosniff` | Stops MIME sniffing |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Keeps paths and tokens in URLs from leaking to other sites |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` (allow what you use) | Disables powerful features |

Roll out CSP with `Content-Security-Policy-Report-Only` first. `X-XSS-Protection` is obsolete;
don't rely on it. Set headers once, at Nginx or in middleware, and test with the browser's
devtools on a real page.

## Logging without leaking

- **Log:** authentication successes and failures, permission denials, admin and operator actions,
  tenant switches, password and MFA changes, webhook signature failures, rate limit hits. Include
  timestamp, request ID, user ID, tenant ID, source IP, action, result.
- **Never log:** passwords, tokens, session IDs, API keys, full card numbers, one-time codes,
  full request bodies of auth or payment endpoints. Redact in a logging filter, centrally, so a
  new `logger.info(request.json())` can't leak.
- Personal data in logs counts as personal data: retention limits and access control apply.
- Error responses carry a request ID, not a stack trace. Exceptions go to your error tracker with
  personal data scrubbing enabled.
- Logs must be write-only for the app and kept off the box, so an attacker who gets in can't
  erase them.

## Privacy basics

- **Collect less.** Every field you store is a field you can leak. Know why you hold each one and
  for how long, and delete on schedule.
- Know which laws apply where your users are (examples: GDPR in the EU and UK, CCPA/CPRA in
  California, PIPEDA and Quebec's Law 25 in Canada). Common duties: a privacy notice, a lawful
  basis or consent, access and deletion requests, breach notification within set deadlines, and
  care with transfers abroad (including to AI and analytics vendors).
- Build export and delete per person and per tenant early. Deleting a tenant must cover backups
  (on their retention schedule), files, caches, search indexes and third parties.
- Encrypt in transit (TLS) and at rest (disk or column level for the most sensitive fields).
- Don't send personal data to third-party services (analytics, LLM APIs, error trackers) unless
  your terms and their data processing agreement allow it.

## Reviewing code for security

Work through a change in this order. Stop and flag rather than assume.

1. **Entry points.** List new or changed routes, webhooks, jobs, CLI commands, file parsers, and
   LLM tools. Each is attack surface.
2. **Authentication.** Is every new route behind the auth dependency? Any public route, and why?
3. **Authorisation.** For every object loaded by ID: is it filtered by tenant and owner in the
   query? Can a lower role call it? Does any input set `tenant_id`, `role`, `user_id` or a price?
4. **Input to dangerous sinks.** Follow user, webhook, file and LLM data to SQL, shell, file
   paths, templates, HTML, URLs fetched by the server, redirects, deserialisers, `eval`.
5. **Error paths** (A10:2025). What happens on exception, timeout, missing config or empty
   result? Does it fail closed? Does the response leak internals?
6. **Secrets and config.** New keys in code, logs or the frontend bundle? Debug flags? CORS?
7. **Data exposure.** Do responses return more fields than the screen needs (password hashes,
   internal notes, other tenants' names in a dropdown)? Use explicit response schemas.
8. **Dependencies.** New packages: needed, maintained, correct name, pinned?
9. **Tests.** Is there a test that proves the other tenant gets 404 and the lower role gets 403?

Severity in the report: what an attacker needs (anonymous, any user, admin), what they get (one
record, all tenants, code execution), and how likely. Give the fix next to each finding.

**Incident first moves:** contain (revoke keys, disable the feature), preserve logs, assess scope
(which tenants, which data, since when), notify according to law and contract, fix the root cause,
write the post-mortem (`method-debugging.md`).
