# JavaScript and TypeScript

Last checked: December 2026. Modern JS and TS for browsers and Node: current versions and what
changed, TypeScript strictness and the patterns that make types worth having, async and the event
loop, ESM vs CommonJS, Node in production, Vite, npm hygiene, the classic gotchas (`this`, loops,
equality, `Date`, floats, time zones), and linting as a correctness gate. React specifics are in
`frontend-react.md`; Node API servers compared with FastAPI in `backend-fastapi.md`. Versions were
checked against nodejs.org, typescriptlang.org, devblogs.microsoft.com/typescript, vite.dev,
eslint.org, developer.mozilla.org and the npm registry in December 2026.

## Versions that matter (December 2026)

| Thing | Current | Notes |
|---|---|---|
| Node.js | **26 "Lithium" Active LTS** (since 2026-10-28, end 2029-04-30) | 24 "Krypton" is Maintenance LTS until 2028-04-30; 22 "Jod" Maintenance until 2027-04-30; **20 reached end of life 2026-04-30** |
| Node release model | Changing with Node 27 | From 27 on, one major a year and **every major becomes LTS** (alpha, then six months Current, then LTS). Odd numbers no longer mean "short-lived" |
| TypeScript | **7.0** (released 2026-07-08; 7.0.2 current), 7.1 in beta | 7.0 is the native Go port, often about 10x faster. 6.0 (2026-03-23) was the last JS-based release |
| Vite | **8.4** (2026-11-26) | Vite 8 (2026-03-12) replaced esbuild and Rollup with Rolldown; needs Node 20.19+ or 22.12+ |
| ESLint | **10.x** | 10.0 (2026-02-06) removed `.eslintrc` entirely; flat config `eslint.config.js` only |
| Browsers | Evergreen | Check MDN "Baseline" before using a new API in a PWA; Vite transforms syntax but does not polyfill APIs |

Production runs **only Active or Maintenance LTS** Node. Pin it in `.nvmrc` or `package.json`
`"engines"` and in the Dockerfile (`node:26-slim`), so local, CI and production agree.

## TypeScript: what changed in 6.0 and 7.0

TypeScript 6.0 changed defaults and deprecated old options; 7.0 removed them. A `tsconfig.json`
that worked in 2024 may now error.

| Option | New default / status | What to do |
|---|---|---|
| `strict` | **`true` by default** (6.0) | Keep it; set `false` only for a planned migration |
| `module` | `esnext` | Use `nodenext` for Node packages, `esnext` + `moduleResolution: bundler` for Vite apps |
| `target` | Floating latest ES (`es2025` in 6.0) | Set it explicitly if you emit JS for older runtimes |
| `types` | `[]` (no automatic `@types/*`) | List them: `"types": ["node", "vite/client"]`. A sudden "Cannot find name 'process'" after upgrading is this |
| `noUncheckedSideEffectImports` | `true` | Catches a typo in `import "./styles.css"` |
| `baseUrl` | Deprecated | Move the prefix into `paths`: `"@app/*": ["./src/app/*"]` |
| `moduleResolution: node` / `node10` | Deprecated; `classic` removed | `nodenext` or `bundler` |
| `target: es5`, `downlevelIteration`, `module: amd/umd/system/none`, `outFile` | Gone in 7.0 | Let the bundler handle old targets |
| `esModuleInterop: false` | Can't be set | Fix default-import code that relied on it |
| `import x from "./a.json" assert {...}` | Error | Use `with { type: "json" }` |

`"ignoreDeprecations": "6.0"` buys time on 6.0 only. **TypeScript 7.0 ships no compiler API**
(a new one is planned for 7.1), so tools that use the API, notably typescript-eslint's type-aware
rules, keep running on 6.0 through the `@typescript/typescript6` package (binary `tsc6`). Vue,
Svelte, Astro and MDX editor support can't use 7.0 yet. A common setup in late 2026: `tsc` 7 for
the CI type check, 6.0 alongside it for lint tooling.

## Types that pay for themselves

`tsc` (or `tsc --noEmit` when a bundler emits) must be a CI gate. **Vite does not type-check**; it
strips types and ships whatever compiles syntactically.

| Situation | Use | Avoid |
|---|---|---|
| Data from `fetch`, `JSON.parse`, `localStorage`, `postMessage` | `unknown`, then validate (Zod 4, Valibot, ArkType) | `as User` (a cast checks nothing) |
| A value that can be one of several shapes | Discriminated union with a `kind` field and an exhaustive `switch` | Optional fields that are "set when status is X" |
| Object config you want checked but still narrow | `satisfies` | Annotating with a wide type and losing literal keys |
| Array index or record lookup | `noUncheckedIndexedAccess: true` so `arr[i]` is `T \| undefined` | Assuming the index exists |
| Ids that must not mix (`CustomerId` vs `InvoiceId`) | Branded types `string & { __brand: "CustomerId" }` | Plain `string` everywhere |
| Escape hatch | `// @ts-expect-error reason` (fails when no longer needed) | `// @ts-ignore`, `any` |
| Shared API types with a Python backend | Generate from OpenAPI (openapi-typescript, orval, hey-api) | Hand-written duplicates that drift |

```ts
// Runs as-is on Node 24+ (type stripping) and type-checks under tsc 7 defaults.
type JobEvent =
  | { kind: "scheduled"; at: string }
  | { kind: "cancelled"; reason: string }
  | { kind: "done"; minutes: number };

function describe(e: JobEvent): string {
  switch (e.kind) {
    case "scheduled": return `at ${e.at}`;
    case "cancelled": return `cancelled: ${e.reason}`;
    case "done": return `${e.minutes} min`;
    default: {
      const unreachable: never = e;   // compile error when a new kind is added and not handled
      return unreachable;
    }
  }
}

const routes = { home: "/", customers: "/customers" } satisfies Record<string, `/${string}`>;
```

**Types vanish at runtime.** A server that changes a field name breaks the client silently unless
the response is validated or the types are generated from the live schema in CI.

## Async and the event loop

One thread runs your JS. The loop takes a task (script, timer, I/O callback, event), runs it to
completion, then drains **all microtasks** (promise callbacks, `queueMicrotask`) before the next
task. In the browser, rendering happens between tasks.

| Consequence | Trap | Fix |
|---|---|---|
| Long synchronous work blocks everything | A 300 ms loop freezes the UI or every request on a Node server | Chunk it, move it to a Web Worker or `worker_threads`, or do it server-side |
| Microtasks run before timers | `setTimeout(fn, 0)` runs after every pending `.then` | Don't use timers for ordering |
| A forgotten `await` | The function returns a pending promise; errors escape `try/catch` | `@typescript-eslint/no-floating-promises` and `no-misused-promises` |
| Unhandled rejection | **Node crashes the process** by default (since Node 15) | Handle every promise; log `unhandledRejection` but still exit and restart |
| `forEach(async ...)` | Doesn't wait for anything | `for...of` with `await` (sequential) or `Promise.all(items.map(...))` (parallel) |
| `Promise.all` with one failure | Rejects at once; other work keeps running | `Promise.allSettled` when partial success is fine; cap concurrency (p-limit) for big lists |
| `fetch` never times out on its own | A hung upstream holds the request forever | `fetch(url, { signal: AbortSignal.timeout(5000) })` |
| Races between responses | An older, slower search response overwrites a newer one | Abort the previous request with an `AbortController`, or compare a request id |

## Modules: ESM and CommonJS

ESM (`import`/`export`) is the standard. CommonJS (`require`) remains in older Node code.

- `"type": "module"` in `package.json` makes `.js` files ESM; `.mjs` is always ESM, `.cjs`
  always CJS.
- In Node ESM, **relative imports need the file extension** (`./db.js`). TypeScript with
  `module: nodenext` makes you write the `.js` extension in `.ts` sources.
- Current Node LTS lines can `require()` an ES module (synchronous ESM graphs only, no top-level
  `await`). That ended most "ERR_REQUIRE_ESM" pain for apps; libraries should still ship ESM.
- No `__dirname` in ESM: use `import.meta.dirname` and `import.meta.filename`.
- **Dual-package hazard:** a library loaded once as CJS and once as ESM gives two copies of its
  state (two singletons, `instanceof` failing). Ship one format or a thin wrapper.

### Running TypeScript directly in Node

Type stripping is **stable** (Node 24.12+, 25.2+) and on by default since Node 22.18 / 23.6.
`node app.ts` replaces types with whitespace and runs. Limits:

- Only erasable syntax: `enum`, `namespace` with runtime code, parameter properties
  (`constructor(private x: number)`) and import aliases throw `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`.
  Set `"erasableSyntaxOnly": true` in tsconfig to catch them at check time.
- Type-only imports need `import type`, or the import fails at runtime. Use
  `"verbatimModuleSyntax": true`.
- `tsconfig.json` is ignored (`paths` don't work); imports need the `.ts` extension;
  `.tsx` isn't supported; nothing under `node_modules` is stripped.
- **No type checking.** Run `tsc --noEmit` in CI.
- `--experimental-transform-types` was removed in Node 26. Use tsx or a build step for code that
  needs transforms.

## Node in production

| Concern | Do |
|---|---|
| Process supervision | One process per container; the orchestrator or Docker restarts it. PM2 only on bare VMs |
| Graceful shutdown | On `SIGTERM`: stop accepting, finish in-flight requests, close DB pools, then exit. Docker sends SIGTERM, then SIGKILL after 10 s by default |
| PID 1 | Run `node` directly (`CMD ["node", "server.js"]`), not via `npm start`, which may not forward signals |
| Config | Env vars validated at startup (Zod schema); crash early on missing config. `node --env-file=.env` for local only |
| CPU work | `worker_threads`, or a separate service |
| Memory | Set `--max-old-space-size` below the container limit, or the kernel OOM-kills the process before V8 collects garbage |
| HTTP client | Built-in `fetch` (undici); set timeouts; reuse connections |
| Security | `npm audit`, never `eval`/`new Function` with input, `child_process.execFile` with arrays (not `exec` with strings). See `security.md` |

## Vite

Vite serves source files over native ESM in development and bundles for production. Since Vite 8
(March 2026) one Rust bundler, **Rolldown**, does both, and **Oxc** handles transforms.

- `build.target` defaults to `'baseline-widely-available'` (Chrome/Edge 111, Firefox 114,
  Safari/iOS 16.4 for the Vite 8 line). Vite lowers **syntax** only; a missing API
  (`Set.prototype.union`, `Promise.try`, Temporal) is still missing on an old browser. Check MDN
  Baseline or add a targeted polyfill.
- `build.rollupOptions` is now an alias of **`build.rolldownOptions`**; a compatibility layer maps
  old `esbuild` and Rollup settings. Upgrading a big project: move to the `rolldown-vite` package
  on Vite 7 first, then to 8.
- `resolve.tsconfigPaths` (opt-in) reads tsconfig `paths`; otherwise define aliases in
  `resolve.alias`.
- **Only variables prefixed `VITE_` reach client code** via `import.meta.env`, and they are
  inlined into the public bundle. **Never put a secret in a `VITE_` variable**: anyone can read it
  in the browser.
- `build.sourcemap` defaults to `false`. For error tracking, generate `'hidden'` maps and upload
  them to the error tracker rather than serving them publicly.
- `vite build` exits 0 with an undeclared variable or a missing import in code that only fails
  when run. **Lint and type-check are the gates**, not the build.

## npm hygiene

- **Commit the lock file** and install with `npm ci` in CI and Docker (exact lock, fails if
  `package.json` disagrees). Same idea: `pnpm install --frozen-lockfile`.
- **Supply-chain attacks are routine.** Compromised maintainer accounts have pushed malicious
  versions of popular packages, and install scripts run with your permissions. Defences: pin via
  the lock file; review lock-file diffs in PRs; prefer packages with provenance; consider
  `--ignore-scripts` in CI and allow-list the few packages that need install scripts; where your
  package manager offers a minimum release age (pnpm's `minimumReleaseAge`, for example), set it
  so brand-new versions wait a few days before they can install. See `security.md`.
- Before adding a dependency: size (bundlephobia or `vite build` output), maintenance, licence,
  and whether 20 lines of your own code would do.
- `^1.2.3` accepts any 1.x; `~1.2.3` accepts 1.2.x; `0.x` majors break on minors.
- `npm ls <pkg>` explains why something is installed; `npm explain` too. `overrides` forces a
  patched transitive version.

## Gotchas

| Trap | What happens | Fix |
|---|---|---|
| `this` in callbacks | `obj.method` passed as a callback loses `this` | Arrow functions or `.bind`; avoid `this` in new code |
| `var` in loops | Closures share one variable | `let`/`const` only (lint: `no-var`) |
| `==` | `"" == 0`, `null == undefined`, `[] == false` are all true | `===` always (lint: `eqeqeq`), except deliberate `x == null` |
| `arr.sort()` | Sorts as strings: `[10, 9, 1]` becomes `[1, 10, 9]`; also mutates | `toSorted((a, b) => a - b)` |
| Floats | `0.1 + 0.2 !== 0.3` | Integer cents, or a decimal library; format with `Intl.NumberFormat` |
| Large integers | Above 2^53 ids lose precision; a Postgres `bigint` id parsed by `JSON.parse` silently changes | Send big ids as strings |
| `typeof null` | `"object"` | Check `x === null` first |
| `parseInt("08")`, `parseInt("12px")` | `8` and `12`: stops at the first bad character | `Number(x)` with `Number.isFinite` checks |
| `new Date("2026-12-01")` | Date-only strings parse as **UTC midnight**: Nov 30 evening in the Americas | Parse dates as dates (`"2026-12-01T00:00"` is local) or use Temporal / a date library |
| `new Date(2026, 0, 31)` | Months are 0-based; overflow rolls silently (`Feb 30` becomes March) | Validate inputs; prefer Temporal |
| Time zones | `Date` has only UTC and "the machine's zone" | Store UTC instants; display with `Intl.DateTimeFormat(locale, { timeZone })`; use `Temporal.ZonedDateTime` where available |
| `JSON.stringify` | Drops `undefined`, turns `Date` into a string, throws on `BigInt` and cycles | Explicit serialisers; validate on parse |
| Object spread | Shallow copy | `structuredClone` for deep copies of plain data |
| `for...in` on arrays | Iterates keys as strings, including inherited ones | `for...of` |
| `localStorage` | Synchronous, strings only, throws in some private modes, readable by any script on the origin | Wrap in try/catch; never store tokens there if XSS is a risk |

**Temporal** (the replacement for `Date`) is in Chrome 144+, Firefox 139+ and Node 26+; Safari support
was not shipped as of late 2026 and MDN doesn't mark it Baseline, so a PWA that supports Safari needs
a polyfill or date-fns / Luxon / Day.js.

```js
// node demo.mjs (Node 24+)
import assert from "node:assert/strict";
assert.deepEqual([10, 9, 1].sort(), [1, 10, 9]);
assert.deepEqual([10, 9, 1].toSorted((a, b) => a - b), [1, 9, 10]);
// With TZ=America/Toronto:
//   new Date("2026-12-01").getDate()        -> 30  (UTC midnight is Nov 30, 19:00 local)
//   new Date("2026-12-01T00:00").getDate()  -> 1
const res = await Promise.allSettled([Promise.resolve(1), Promise.reject(new Error("x"))]);
assert.deepEqual(res.map((r) => r.status), ["fulfilled", "rejected"]);
```

## Modern built-ins worth using

All available in Node 24+ and evergreen browsers of 2026 (check Baseline for your oldest
supported Safari): `structuredClone`, `Object.groupBy` / `Map.groupBy`, `toSorted` /
`toReversed` / `with` (non-mutating), `Array.fromAsync`, `Set` methods (`union`,
`intersection`, `difference`), iterator helpers (`values().map().filter()`),
`Promise.withResolvers`, `Promise.try`, `RegExp.escape`, `AbortSignal.timeout` and
`AbortSignal.any`, `using` declarations for disposable resources (Node; browser support still
partial), `URL` and `URLSearchParams` (never build URLs by string concatenation), `Intl` for
numbers, currencies, dates, plurals and relative times.

## Linting as a correctness gate

A green build proves almost nothing in JS. **Lint and type-check gate every merge and every
deploy.**

- ESLint 10 flat config (`eslint.config.js`). Config is found per linted file's directory now,
  not from the working directory, which can change results in monorepos.
- Errors, not warnings, for: `no-undef` (JS without TS), `react/jsx-no-undef`,
  `react-hooks/rules-of-hooks`, `react-hooks/exhaustive-deps` (or the compiler rules, see
  `frontend-react.md`), `@typescript-eslint/no-floating-promises`, `eqeqeq`, `no-var`.
- **Lint catches a missing import but never a surplus one** unless you enable unused-import
  rules; turn on `@typescript-eslint/no-unused-vars` too.
- Biome and Oxlint are fast all-in-one alternatives; Oxlint can run beside ESLint as a quick
  first pass.
- Prettier (or Biome's formatter) ends formatting debates; run it in CI as a check, not as a
  reviewer's job.
- Prove a new rule bites: introduce a deliberate violation, see it fail, revert (see
  `testing.md`).

## Review checklist

- Every external input (`fetch`, storage, URL params, messages) validated before use?
- Every promise awaited or deliberately handled; no `forEach(async ...)`?
- Timeouts and abort on every network call; stale responses can't overwrite fresh ones?
- Dates: UTC storage, explicit time zone on display, no date-only string parsing?
- Money in integer cents or decimals; big ids as strings?
- No secrets in `VITE_*` or any client-side code?
- Lock file changes reviewed; new dependency justified?
- `tsc` and lint pass in CI, with no new `any`, `as` or `@ts-ignore` without a reason?

Related: `frontend-react.md`, `testing.md`, `security.md`, `performance-scaling.md`,
`devops-infrastructure.md`.
