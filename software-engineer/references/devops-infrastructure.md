# DevOps and infrastructure

Last checked: December 2026. Running a web app in production on Linux: the commands that find the
problem, Docker images and Compose, Nginx as reverse proxy, CI/CD and deploy gates, zero-downtime
deploys and rollback, configuration, observability, backups, and choosing between cloud and a
VPS. Aimed at teams running a handful of containers (API, database, Redis, proxy, workers) on one
to a few servers; Kubernetes is mentioned only where the choice matters. Database backups in
depth are in `databases-postgres.md`; security headers in `security.md`.

## Linux essentials for incidents

| Symptom | First commands | What you're looking for |
|---|---|---|
| Site down or slow | `docker compose ps`, `docker compose logs --tail=200 api`, `curl -I https://host/health` | Restarting containers, unhealthy status, the first error before the cascade |
| Disk full | `df -h`, `du -xh / --max-depth=2 \| sort -h \| tail`, `docker system df` | Container logs, old images, build cache, database WAL, backups kept on the same disk |
| Memory | `free -h`, `docker stats --no-stream`, `dmesg -T \| grep -i -E 'killed process\|oom'` | The kernel OOM killer silently killing a process; a container without a memory limit eating the box |
| CPU | `top` or `htop`, `uptime` (load average vs core count) | One process pinned; load far above cores means queueing |
| Network | `ss -tlnp` (what listens where), `curl -v`, `dig host`, `openssl s_client -connect host:443 -servername host` | Port bound to `0.0.0.0` that should be private; DNS; certificate expiry and chain |
| Service | `systemctl status x`, `journalctl -u x --since "1 hour ago"` | Crash loop, last exit code |
| Files | `lsof -p PID \| wc -l`, `ulimit -n` | "Too many open files" under load |

Habits: read the logs before restarting anything (a restart destroys the evidence); note the time
of the first error; check what changed (deploy, config, certificate, traffic). See
`method-debugging.md` for the method.

## Docker images

- **Multi-stage builds.** Build dependencies (compilers, Node for the PWA build) in one stage,
  copy only the output into a slim runtime stage.
- **Order layers by change frequency.** Copy the lockfile and install dependencies before copying
  source, so a code change doesn't reinstall everything.
  ```dockerfile
  FROM python:3.13-slim AS runtime
  WORKDIR /app
  COPY pyproject.toml uv.lock ./
  RUN pip install uv && uv sync --frozen --no-dev
  COPY . .
  ENV PATH="/app/.venv/bin:$PATH"
  USER 10001
  CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
  ```
  Run the installed virtualenv directly as the non-root user: `uv run` would try to write a cache
  and re-check the environment, which fails without a writable home directory.
- **`.dockerignore`** excludes `.git`, `node_modules`, `.env`, `__pycache__`, test data. Without it
  secrets and gigabytes go into the build context, and possibly the image.
- **Run as a non-root user.** A container escape as root is far worse.
- **Pin base images** to a minor version tag at least, or a digest for reproducibility, and
  rebuild on a schedule to pick up security patches. `latest` means "whatever it was that day".
- **One process per container**; let Compose or the orchestrator restart it.
- **PID 1 and signals.** Use the exec form `CMD ["..."]` so your process receives `SIGTERM` and
  can shut down cleanly; the shell form wraps it in `/bin/sh` which may not forward signals, and
  Docker kills it after the stop timeout (10 seconds by default).
- Never bake secrets into images (`ARG` and `ENV` values are visible in the image history). Use
  build secrets (`RUN --mount=type=secret`) for build-time credentials.

## Docker Compose (v2)

Compose v2 is the `docker compose` plugin (space, not hyphen). The old Python `docker-compose` v1
stopped receiving updates in July 2023. Under the Compose Specification the top-level `version:`
key is obsolete: it is ignored and triggers a warning, so delete it. Use `name:` to fix the
project name, which otherwise comes from the directory and changes container, network and volume
names if the folder is renamed.

```yaml
name: myapp
services:
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets: [db_password]
    volumes: [pgdata:/var/lib/postgresql]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 3s
      retries: 10
    restart: unless-stopped
  api:
    build: ./api
    depends_on:
      db: { condition: service_healthy }
    ports: ["127.0.0.1:8000:8000"]      # only reachable from the host (Nginx)
    restart: unless-stopped
    deploy:
      resources:
        limits: { memory: 1g }
volumes:
  pgdata:
secrets:
  db_password:
    file: ./secrets/db_password.txt
```

Check the data path for your exact Postgres image version on its Docker Hub page: the
recommended mount point changed for the 18 images, and mounting the wrong directory means data
lives in an anonymous volume that disappears.

Traps:
- **`docker compose down -v` deletes named volumes, including the database.** Plain `down` keeps
  them. Never put `-v` in a script that runs against production.
- **Published ports bypass the host firewall.** Docker writes its own iptables rules, so a port
  published as `"5432:5432"` is reachable from the internet even when UFW says it's blocked (the
  Docker docs say so explicitly). Publish only what Nginx needs, bound to `127.0.0.1`, and let
  containers talk over the Compose network by service name.
- **`depends_on` without a healthcheck condition** only waits for the container to start, not for
  Postgres to accept connections. Use `condition: service_healthy`, and still make the app retry
  its first connection.
- **Logs fill the disk.** The default `json-file` log driver keeps everything forever. Set
  `logging: { driver: json-file, options: { max-size: "10m", max-file: "5" } }` per service or in
  `/etc/docker/daemon.json`, or use the `local` driver, which rotates by default.
- **Bind mounts vs named volumes.** Bind mounts (`./data:/data`) are for config and dev source;
  named volumes for databases. Bind-mounting a database on a synced folder (OneDrive, Dropbox)
  or a Windows path through a VM layer causes corruption and slowness.
- **`restart: always` hides crash loops.** Monitor restart counts.
- **`.env` interpolation** fills `${VAR}` in the compose file; `env_file:` passes variables into
  the container. They are different mechanisms, and confusing them is a common "variable is
  empty" bug.
- **Images get rebuilt, containers get recreated:** `docker compose up -d --build api` rebuilds and
  recreates only `api`. Files a deploy removed from the source tree can still be inside an old
  image or a bind-mounted directory; a deploy process that copies files but never deletes them
  leaves dead code running.

## Nginx as reverse proxy

```nginx
server {
    listen 443 ssl;
    http2 on;                       # replaces "listen ... http2" since nginx 1.25.1
    server_name app.example.com;
    ssl_certificate     /etc/letsencrypt/live/app.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/app.example.com/privkey.pem;
    client_max_body_size 20m;       # default is 1m: uploads above it get 413

    location /api/ {
        proxy_pass http://api:8000/;           # trailing slash strips the /api/ prefix
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    location /ws/ {
        proxy_pass http://api:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 3600s;               # default 60s closes idle websockets
    }
}
```

| Trap | Effect | Fix |
|---|---|---|
| `proxy_pass http://api:8000/` vs `http://api:8000` | With a URI part (the trailing `/`), the matched location prefix is replaced; without, the path passes unchanged | Decide which one the app expects; test a nested path |
| Default `proxy_read_timeout 60s` | Long LLM calls, reports and SSE streams cut at 60 seconds with a 504 | Raise per location, or make the work async |
| Buffering on SSE | Events arrive in bursts or at the end | `proxy_buffering off;` for the stream location, or send `X-Accel-Buffering: no` from the app |
| Upstream hostname resolved once at startup | After the API container is recreated with a new IP, Nginx keeps the old one: 502s until Nginx reloads | Reload Nginx after recreating upstreams, or use Docker's resolver (`resolver 127.0.0.11 valid=10s;`) with a variable in `proxy_pass`. Recent nginx versions also offer a `resolve` option on upstream servers; check your version's docs |
| App trusts `X-Forwarded-For` from anyone | Clients spoof their IP and dodge rate limits | Configure the app (Uvicorn `--proxy-headers --forwarded-allow-ips`) to trust only the proxy's address |
| Missing `X-Forwarded-Proto` | App builds `http://` redirect and OAuth callback URLs | Set it and trust it from the proxy only |
| PWA `index.html` and `sw.js` cached long | Users stuck on an old version | `Cache-Control: no-cache` for `index.html` and the service worker; long immutable caching only for hashed assets |
| `add_header` in a nested `location` | Silently drops all headers set at the server level | Repeat the headers, or use an include file in each location |

Always run `nginx -t` before `nginx -s reload`. TLS: certificates from Let's Encrypt via certbot
or acme.sh with automatic renewal, plus a monitor that alerts 14 days before expiry (renewal
hooks fail silently). Use TLS 1.2 and 1.3 only.

## CI/CD and deploy gates

A deploy gate is a check that blocks a release automatically. Gates only work if they can't be
skipped casually.

Minimum pipeline, in order, all before anything ships:
1. **Lint** (Ruff for Python, ESLint for JS). For JavaScript, lint is a correctness gate: a
   bundler can produce a build containing an undeclared variable that only fails when a user
   clicks.
2. **Type check** where you have types (mypy or pyright, `tsc --noEmit`).
3. **Tests** against real dependencies (Postgres in a container, not SQLite).
4. **Build** the images and the frontend.
5. **Security scans:** dependency audit, secret scan, image scan.
6. **Migrations** run against a copy or staging database.
7. **Deploy, then smoke test** the live system (health endpoint, one real read, one real login),
   and confirm the running version matches what you meant to ship.

Rules:
- Ship an artifact built once (image tagged with the git SHA), not "whatever is on the build
  machine". If you deploy from a working tree, print `git status` first and know that uncommitted
  changes go out too.
- No `--skip-tests` flag. When a gate is wrong, fix or delete the test in a visible commit.
- Version every release and show the version in the app and in a `/health` or `/version`
  endpoint, so "is the fix live?" takes one request to answer.
- Bump frontend and backend together, or keep them compatible across versions.

## Zero-downtime deploys and rollback

| Strategy | How | Needs |
|---|---|---|
| Rolling | Replace instances one at a time behind the proxy | Two or more instances, health checks, old and new versions compatible |
| Blue-green | Start the new stack beside the old, switch the proxy, keep the old for rollback | Twice the resources briefly; a database both can use |
| Canary | Send a small share of traffic to the new version first | Traffic splitting and good metrics |
| Recreate (stop then start) | Simplest | Accepting seconds of downtime; fine for many small apps if done off-peak |

The hard part is the database: the schema must work with both versions during the switch. Use
expand and contract (add first, migrate data, switch code, remove later); see
`databases-postgres.md`. Never put a destructive migration in the same deploy as the code that
stops using the column.

Graceful shutdown: on `SIGTERM`, stop accepting connections, finish in-flight requests, close
pools. Uvicorn does this; make sure your stop timeout is longer than your slowest request and
that background tasks inside the web process can be interrupted safely.

**Rollback plan before every deploy:** the previous image tag, the command to redeploy it, and
whether the migration is backward compatible. A rollback that needs a down-migration on
production data is not a rollback; prefer roll-forward fixes for schema problems and rollback for
code problems.

Feature flags separate deploying code from releasing a feature; keep a registry of what is
switched off, or dark code accumulates.

## Configuration

- Config in environment variables, validated at startup (Pydantic `BaseSettings`). Crash on
  missing or malformed config at boot, not on the first request that needs it.
- Same image for every environment; only config differs.
- Secrets from a secret store or files mounted at runtime (`/run/secrets/...`), not in the image
  or the repo. See `security.md`.
- Print a redacted config summary at startup (which database host, which payment mode: test or
  live). It saves hours.
- Time zone: servers and containers in UTC; convert at the edges.

## Observability

| Signal | Tooling (examples) | Minimum to have |
|---|---|---|
| Logs | Structured JSON to stdout, shipped to Loki, Elasticsearch/OpenSearch, a cloud log service | Request ID on every line, tenant and user ID, level, duration; correlation across API and workers |
| Metrics | Prometheus + Grafana, or a hosted equivalent | RED per endpoint (rate, errors, duration p50/p95/p99); USE per resource (utilisation, saturation, errors); queue depth; DB connections |
| Traces | OpenTelemetry SDK to Jaeger, Tempo or a vendor | Spans for HTTP, DB, Redis and outbound calls; one trace ID from browser to worker |
| Errors | Sentry or similar | Grouped exceptions with release version; personal data scrubbing on |
| Uptime | External checker hitting the public URL | From outside your network, including TLS expiry |

Alerting rules:
- **Alert on symptoms users feel** (error rate, latency, failed jobs, health check down), not on
  every cause (CPU at 80 percent). Causes go on dashboards.
- Every alert must be actionable and have a runbook line: what it means, first three checks.
- Alert on **absence**: a nightly job that didn't run, a backup that didn't land, no webhooks
  received in an hour when there usually are dozens. Silent failure is the most common kind.
- Route alerts where someone will see them, with severity; page only for things that can't wait
  until morning.

## Backups

- **3-2-1:** three copies, two kinds of storage, one off-site (different provider or account).
- Database: continuous WAL archiving for point-in-time recovery, plus periodic logical dumps.
  Uploaded files: object storage versioning or a sync to a second location. Config and secrets:
  in the repo (encrypted) or a secret manager, so the server can be rebuilt.
- **Encrypt** backups and keep the key somewhere that survives losing the server.
- **Test restores** on a schedule, automatically, and alert on failure. Time how long a full
  restore takes: that is your real recovery time.
- Write the disaster runbook: new server from nothing to serving traffic, step by step. Run it
  once.

## Cloud vs VPS

| Option | Good for | Costs and risks |
|---|---|---|
| VPS or dedicated server (Hetzner, OVH, DigitalOcean, Linode and others) running Docker Compose | Small teams, predictable load, low cost, full control | You own patching, backups, failover and security; one box is a single point of failure |
| Platform as a service (Render, Fly.io, Railway, Heroku and others) | Fast start, no server admin | Higher unit cost at scale, platform limits, less control over networking |
| Managed cloud services (AWS, GCP, Azure: managed Postgres, Redis, containers) | Reliability features, compliance needs, elastic load | Complexity, egress fees, surprise bills; IAM misconfiguration is a top breach cause |
| Kubernetes | Many services, many teams, real autoscaling needs | Large operational overhead; rarely worth it for a handful of containers |

A single well-run VPS with Compose, automated off-site backups, monitoring and a tested rebuild
runbook serves a surprising amount of traffic. Move to managed services when the time you spend
operating something costs more than the service, or when downtime of one box becomes
unacceptable.

Hosting traps: many providers block outbound SMTP ports (25, sometimes 465) by default; use a
mail provider's HTTPS API or port 587. Check provider egress and bandwidth pricing before
designing anything that moves large files.

## Cost control

- Tag or label everything by environment and purpose; review the bill monthly.
- Set billing alerts and hard budget limits where the provider allows them, including for API
  providers (LLM, maps, SMS), which can run up costs in hours from a bug or abuse.
- Delete idle resources: old snapshots, unattached volumes, forgotten staging stacks, old images
  (`docker image prune` on a schedule, carefully).
- Right-size from measured usage, not guesses. See `performance-scaling.md` for capacity maths.
- Log and cap per-tenant usage of expensive features so one customer can't cost more than they
  pay.

## Server hardening checklist

- SSH keys only, password login off, root login off; a firewall allowing 22 (ideally from known
  IPs or via a VPN), 80 and 443.
- Remember Docker bypasses UFW for published ports: bind internal services to `127.0.0.1` or
  don't publish them.
- Unattended security updates for the OS; a monthly window for Docker and image updates.
- Fail2ban or equivalent on SSH if exposed.
- Separate deploy user with limited sudo; no shared accounts.
- Time synced (chrony or systemd-timesyncd): TLS, TOTP and logs depend on it.
- Disk, memory, certificate expiry, backup freshness and container restart counts all monitored.
