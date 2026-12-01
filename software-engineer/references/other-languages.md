# Other languages

Last checked: December 2026. For each language beyond Python and JS/TS: when to choose it, the
idioms that mark fluent code, the tooling a professional uses, and the traps that cause
production bugs. Covers Go, Rust, Java and Kotlin, C#, C and C++, Swift, PHP, Ruby, Bash and
PowerShell, and SQL dialect differences. Current versions come from each project's official
release feed (go.dev, rust-lang.org, jdk.java.net, dotnet.microsoft.com, php.net, the language
repositories) as of December 2026; they move every few months, so check before quoting one.
Python is in `python.md`, JS/TS in `javascript-typescript.md`, Postgres depth in
`databases-postgres.md`.

## Choosing a language

The best language for a new component is usually the one the team already runs in production.
A second language doubles the build, deploy, dependency and hiring surface. Switch only for a
reason you can name.

| Need | Strong choices | Why | Cost |
|---|---|---|---|
| Web API, glue, data, AI features | Python, TypeScript | Libraries and SDKs ship here first | Slower CPU-bound code |
| Network services, CLIs, infrastructure tools, small static binaries | Go | Simple language, fast builds, one static binary, good concurrency | Verbose error handling; less expressive types |
| Performance-critical or memory-safety-critical code, WebAssembly, Python/Node extensions | Rust | C-level speed without memory unsafety, strong types | Steep learning curve, slower compiles |
| Large enterprise systems, Android | Java, Kotlin | Mature JVM, huge ecosystem, virtual threads | Heavier runtime and frameworks |
| Windows and Microsoft-stack shops, games (Unity) | C# / .NET | Excellent tooling, fast runtime, good async | Ecosystem centred on Microsoft platforms |
| Embedded, OS, drivers, game engines, existing native code | C, C++ | Control over memory and hardware | Undefined behaviour, memory bugs |
| Apple platforms | Swift | First-class for iOS/macOS | Mostly Apple-only in practice |
| Classic web hosting, WordPress, Laravel | PHP | Cheap hosting, mature frameworks | Legacy code quality varies widely |
| Fast product building with conventions | Ruby on Rails | Productive, opinionated | Smaller hiring pool, slower runtime |
| Automating a machine | Bash (Linux/macOS), PowerShell (Windows, also cross-platform) | Already installed | Unsafe past roughly 100 lines; switch to Python |

**Calling across languages** is often better than rewriting: a Rust extension for Python via
PyO3 and maturin, a Go sidecar behind HTTP, WebAssembly in the browser. Rewrite the hot 2 %, not
the service.

## Go

**Current:** Go 1.27 (1.26 still supported; each release is supported until two newer ones
exist). Releases every February and August.

**Idioms:** small interfaces defined by the consumer; return `error` values and wrap with
`fmt.Errorf("load customer %d: %w", id, err)`; check with `errors.Is` / `errors.As`; pass
`context.Context` as the first argument to anything that does I/O and respect its cancellation;
zero values that are useful; composition over inheritance; `defer` for cleanup.

**Tooling:** `go mod tidy`, `go vet`, `gofmt` (non-negotiable), `staticcheck` or
`golangci-lint`, `go test -race`, `govulncheck` for known vulnerabilities, `pprof` for profiling.
`tool` directives in `go.mod` (1.24+) pin developer tools.

| Trap | Detail |
|---|---|
| Goroutine leaks | A goroutine blocked forever on a channel nobody reads. Every goroutine needs a way to stop (context, closed channel) |
| Data races | Maps aren't safe for concurrent writes; run tests with `-race` in CI |
| Nil interface vs nil pointer | An interface holding a typed nil pointer is not `== nil`; return a literal `nil` error |
| Loop variables | Since Go 1.22 each iteration gets a new variable; older code that copied `v := v` is now redundant, and code written for older modules behaves differently when its `go` line is older than 1.22 |
| Slices share arrays | `append` on a sub-slice can overwrite the parent's data; copy when handing slices out |
| `defer` in loops | Runs at function end, not iteration end: file handles pile up |
| HTTP client defaults | `http.DefaultClient` has **no timeout**; build a client with `Timeout` set |
| Containers | Go 1.25+ sets `GOMAXPROCS` from the container's CPU limit; older versions used the host's core count and over-scheduled |

```go
func loadCustomer(ctx context.Context, db *sql.DB, id int64) (*Customer, error) {
	ctx, cancel := context.WithTimeout(ctx, 2*time.Second)
	defer cancel()
	var c Customer
	err := db.QueryRowContext(ctx, `SELECT id, name FROM customers WHERE id = $1`, id).Scan(&c.ID, &c.Name)
	if errors.Is(err, sql.ErrNoRows) {
		return nil, ErrNotFound
	}
	if err != nil {
		return nil, fmt.Errorf("load customer %d: %w", id, err)
	}
	return &c, nil
}
```

## Rust

**Current:** Rust 1.100 (stable releases every six weeks); edition 2024 (stable since 1.85,
February 2025) for new crates.

**Idioms:** ownership and borrowing instead of a garbage collector; `Result<T, E>` with `?`;
`thiserror` for library error types, `anyhow` for applications; enums with data plus `match`
for state machines; iterators over index loops; newtypes for ids and units; `#[derive]` for
common traits.

**Tooling:** `cargo` (build, test, bench), `clippy` (lint; treat warnings as errors in CI),
`rustfmt`, `cargo audit` or `cargo deny` for advisories and licences, `cargo nextest` for faster
tests, `miri` to detect undefined behaviour in `unsafe` code.

| Trap | Detail |
|---|---|
| Fighting the borrow checker with `.clone()` everywhere | Usually a design signal: restructure ownership, borrow shorter, or use indices or `Rc`/`Arc` deliberately |
| `unwrap()` / `expect()` in library or server code | A panic kills the thread or request; return errors |
| Blocking inside async (Tokio) | `std::fs`, heavy CPU or a sync mutex held across `.await` stalls the runtime; use `spawn_blocking` and `tokio::sync` types |
| `unsafe` | Every block needs a written safety argument; most applications need none |
| Integer overflow | Panics in debug builds, wraps silently in release; use `checked_*` / `saturating_*` where it matters |
| Compile times | Split crates, trim generic-heavy dependencies, use `cargo check` while editing |

**Choose Rust** for a component where speed, memory use or memory safety is the requirement, or
for a Python/Node extension. For an ordinary CRUD API, a team new to Rust pays a large
productivity tax.

## Java and Kotlin

**Current:** JDK 27 is the latest release (September 2026); **JDK 25 (September 2025) is the
current long-term-support line** most production systems should target; JDK 21 is the previous
LTS. Kotlin 2.4 (the K2 compiler has been the default since 2.0).

**Idioms (Java):** records for data, sealed interfaces plus pattern-matching `switch` for closed
hierarchies, `Optional` only as a return type, immutable collections (`List.of`), dependency
injection through constructors, try-with-resources for anything closeable.

**Idioms (Kotlin):** null safety in the type system, data classes, extension functions, `when`
expressions, coroutines with structured concurrency (`coroutineScope`, never `GlobalScope`).

**Tooling:** Gradle (Kotlin DSL) or Maven; JUnit 5, AssertJ, Mockito or MockK; Testcontainers;
SpotBugs or Error Prone; JFR (Java Flight Recorder) and async-profiler for production profiling.

| Trap | Detail |
|---|---|
| Virtual threads (JDK 21+) | Cheap blocking threads for I/O-heavy servers. Before JDK 24, blocking inside `synchronized` pinned the carrier thread; on 21 use `ReentrantLock` in hot paths. Don't pool virtual threads |
| Kotlin platform types | Values from Java APIs have unknown nullability (`String!`); a `null` from Java crashes Kotlin code that assumed non-null |
| JPA/Hibernate N+1 | Lazy associations loaded in a loop; use fetch joins or entity graphs, and log SQL in tests |
| Memory in containers | Set `-XX:MaxRAMPercentage` (the JVM reads container limits, but default heap fractions may be wrong for your workload) |
| `equals`/`hashCode` | Mutable fields in a `HashMap` key lose the entry; records get this right |
| Dates | `java.util.Date` and `Calendar` are legacy; use `java.time` (`Instant`, `ZonedDateTime`) |

## C# and .NET

**Current:** .NET 10 (LTS, November 2025) and .NET 11 (STS, November 2026). Standard-term
releases now get 24 months of support, so .NET 10 and 11 both end in November 2028; **.NET 8
and 9 reached end of support on 2026-11-10**. C# version follows the SDK.

**Idioms:** nullable reference types enabled (`<Nullable>enable</Nullable>`) with warnings as
errors; `async`/`await` all the way down; records for data; dependency injection through the
built-in container; `IOptions<T>` for configuration; LINQ for queries over collections; minimal
APIs or controllers in ASP.NET Core.

| Trap | Detail |
|---|---|
| `.Result` / `.Wait()` on tasks | Deadlocks in UI and legacy ASP.NET contexts and starves the thread pool everywhere; await instead |
| `async void` | Exceptions crash the process; only for event handlers |
| `new HttpClient()` per request | Socket exhaustion; use `IHttpClientFactory` or one long-lived client |
| Entity Framework Core | Tracking queries are slower for read-only paths (`AsNoTracking`); N+1 through lazy loading; `IQueryable` leaking out of the data layer runs queries in surprising places |
| `DateTime` | `Kind` confusion (local, UTC, unspecified); use `DateTimeOffset` for instants |
| Disposal | Undisposed `DbContext`, streams or timers leak; `using` declarations |

**Tooling:** `dotnet` CLI, analyzers with `TreatWarningsAsErrors`, xUnit or NUnit,
`dotnet-counters` and `dotnet-trace` for production diagnostics.

## C and C++

**Current standards:** C23 (published 2024); C++23, with C++26 technically finalised by the committee
in 2026 with ISO publication still pending (compiler support arrives feature by feature; check cppreference's support tables).

**C++ idioms:** RAII (every resource owned by an object whose destructor frees it); the rule of
zero (let members manage themselves); `std::unique_ptr` by default, `std::shared_ptr` only for
real shared ownership; references and `std::span` / `std::string_view` for non-owning views;
`const` everywhere; algorithms and ranges over raw loops; no naked `new`/`delete`.

**Tooling:** CMake with presets; vcpkg or Conan for dependencies; compile with `-Wall -Wextra
-Werror` (or `/W4 /WX`); clang-tidy; clang-format; **sanitizers in CI** (AddressSanitizer,
UndefinedBehaviorSanitizer, ThreadSanitizer); fuzzing (libFuzzer) for parsers.

| Trap | Detail |
|---|---|
| Undefined behaviour | Signed overflow, out-of-bounds access, use-after-free, data races, uninitialised reads. The optimiser assumes UB never happens, so the bug may appear far from its cause or only in release builds |
| `string_view` / `span` outliving their data | Dangling views of temporaries compile cleanly |
| Iterator invalidation | Pushing to a `vector` while holding iterators or references into it |
| C strings | `strcpy`, `sprintf`, `gets`: buffer overflows; use bounded functions and track lengths |
| Header-only "quick fix" libraries | Compile-time explosion and ODR (one-definition rule) violations |
| ABI | Mixing compilers, standard libraries or build flags across shared libraries |

Memory-unsafe languages cause most severe security bugs in large C/C++ codebases; for new
security-exposed components (parsers, network-facing code), governments and large vendors now
recommend a memory-safe language. For existing code: sanitizers, fuzzing and hardened standard
library modes.

## Swift

**Current:** Swift 6.4. Swift 6's language mode turns data-race safety into compile-time errors.

**Idioms:** value types (`struct`, `enum` with associated values); optionals with `guard let`;
protocol-oriented design; `async`/`await` and actors; `@MainActor` for UI state; SwiftUI for new
screens, UIKit where SwiftUI lacks control; Swift Package Manager for dependencies.

| Trap | Detail |
|---|---|
| Force unwrap `!` and `try!` | Crashes in production; reserve for true programmer errors |
| Strict concurrency migration | Turning on Swift 6 mode in a large app produces many `Sendable` errors; migrate module by module, and prefer main-actor isolation for UI-heavy code |
| Retain cycles | Closures capturing `self` strongly in long-lived objects; `[weak self]` |
| Main thread | UI updates off the main actor are undefined; the compiler now catches most |

See `mobile-apps.md` for app store, push and background rules.

## PHP

**Current:** PHP 8.6 (November 2026); 8.5 and 8.4 still supported. Each release gets two years
of active support and two of security fixes.

**Idioms:** `declare(strict_types=1);` at the top of every file; typed properties, enums (8.1),
readonly classes, property hooks (8.4); Composer with a committed `composer.lock`; PSR-4
autoloading and PSR-12 style; a framework (Laravel, Symfony) instead of hand-rolled routing.

| Trap | Detail |
|---|---|
| Loose comparison `==` | Type juggling: compare with `===` |
| SQL built by string concatenation | Injection; use PDO prepared statements or the framework's query builder |
| Output without escaping | XSS; let the template engine (Blade, Twig) escape by default |
| `unserialize` on user input | Object injection, code execution; use JSON |
| Old PHP on shared hosting | Unsupported versions without security fixes; check `php -v` on the server, not your laptop |
| Request-per-process model | Nothing survives between requests in PHP-FPM (good for isolation); long-running workers (Octane, RoadRunner) bring back memory-leak and stale-state bugs |

**Tooling:** PHPStan or Psalm (static analysis; raise the level over time), PHPUnit or Pest,
PHP-CS-Fixer, OPcache enabled in production.

## Ruby

**Current:** Ruby 4.0 (December 2025) and its patch releases; Rails 8 (Solid Queue, Solid Cache
and Solid Cable use the database instead of Redis by default; Kamal for deploys).

**Idioms:** convention over configuration; small methods; blocks and `Enumerable`; service
objects when models grow fat; RSpec or Minitest.

| Trap | Detail |
|---|---|
| N+1 queries | `includes`/`preload`; the Bullet gem or strict loading to detect them |
| Mass assignment | Always strong parameters (`params.require(...).permit(...)`) |
| Monkey patching | Patching core classes in one gem breaks another; use refinements or don't |
| Callbacks in models | Hidden side effects on every save; prefer explicit service calls |
| Global VM lock | Threads don't run Ruby code in parallel; scale with processes (Puma workers) |

**Tooling:** Bundler with a committed `Gemfile.lock`, RuboCop, Brakeman (security scanner for
Rails), `bundle audit`.

## Bash and PowerShell

Shell scripts are glue. **Past roughly 100 lines, or once you need data structures, error
handling or tests, rewrite in Python.**

### Bash

```bash
#!/usr/bin/env bash
set -Eeuo pipefail                       # stop on errors, unset vars, failures inside pipes
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT             # cleanup runs on success, failure and Ctrl-C
name="${1:?usage: script.sh NAME}"      # required argument with a message
while IFS= read -r -d '' f; do           # filenames with spaces and newlines handled
  printf 'found %s\n' "$f"
done < <(find "$tmp" -type f -print0)
```

| Trap | Detail |
|---|---|
| Unquoted variables | `rm -rf $dir/*` with an empty `$dir` deletes from `/`. **Quote every expansion**: `"$var"`, `"${arr[@]}"`. A `${dir:?}` guard refuses an empty value |
| `set -e` gaps | Ignored inside functions called from `if`, `&&`, `\|\|` or `!`; `((count++))` returns status 1 when count was 0 and **exits the script** (use `count=$((count + 1))`); `local x=$(cmd)` hides `cmd`'s failure |
| Parsing `ls` | Breaks on spaces; use globs or `find -print0` |
| CRLF line endings | A script saved on Windows fails with `$'\r': command not found`; set `*.sh text eol=lf` in `.gitattributes` (`git-workflow.md`) |
| `sh` vs `bash` | `#!/bin/sh` is dash on Debian/Ubuntu: no arrays, no `[[ ]]` |
| Secrets in arguments | Visible in `ps` and shell history; pass through environment or files |

Run **ShellCheck** on every script; it finds most of the above.

### PowerShell

**Current:** PowerShell 7.7 (cross-platform, `pwsh`). Windows still ships Windows PowerShell 5.1
(`powershell.exe`), a different, older engine.

| Trap | Detail |
|---|---|
| 5.1 vs 7 | 5.1 lacks `&&`/`\|\|`, ternary and `??`; its `Out-File` and `>` write UTF-16 by default; 7 writes UTF-8 without BOM. Check `$PSVersionTable` |
| Native command failures | A failing `git` or `npm` call doesn't throw by default. Set `$ErrorActionPreference = 'Stop'` and `$PSNativeCommandUseErrorActionPreference = $true` (7.4+), or check `$LASTEXITCODE` after each call |
| Objects, not text | Pipe objects and select properties (`Get-Process \| Where-Object CPU -gt 100`); don't parse formatted output |
| Aliases | In 5.1, `curl` and `wget` are aliases for `Invoke-WebRequest`; scripts should use full cmdlet names |
| Destructive cmdlets | Test with `-WhatIf`; `Remove-Item -Recurse -Force` has no recycle bin |
| Execution policy | It's a safety prompt, not a security boundary; sign scripts in managed environments |

## SQL dialects

Postgres is the default recommendation (`databases-postgres.md`). The differences below bite
when porting queries, writing for several databases, or reading an unfamiliar schema.

| Topic | PostgreSQL | MySQL / MariaDB | SQLite | SQL Server | Oracle |
|---|---|---|---|---|---|
| Upsert | `INSERT ... ON CONFLICT (k) DO UPDATE` | `INSERT ... ON DUPLICATE KEY UPDATE` | `ON CONFLICT` (Postgres-style) | `MERGE` (has race caveats; add `HOLDLOCK`) | `MERGE` |
| Limit rows | `LIMIT n OFFSET m` | `LIMIT` | `LIMIT` | `TOP n`, or `OFFSET ... FETCH` | `FETCH FIRST n ROWS ONLY` |
| Auto ids | `GENERATED ... AS IDENTITY` (preferred over `serial`) | `AUTO_INCREMENT` | `INTEGER PRIMARY KEY` (rowid) | `IDENTITY` | `GENERATED AS IDENTITY` |
| Quoting identifiers | `"name"` (unquoted names fold to lower case) | `` `name` `` | `"name"` | `[name]` | `"NAME"` (unquoted fold to upper case) |
| Text comparison | Case-sensitive by default | Default collations are **case-insensitive** (and accent-insensitive in many) | Case-sensitive for `=`, ASCII-only `LIKE` case folding | Depends on collation, often case-insensitive | Case-sensitive |
| Empty string | `''` and `NULL` differ | Differ | Differ | Differ | **`''` is `NULL`** |
| DDL in transactions | Yes, roll back a failed migration whole | **No**: each DDL statement commits implicitly | Yes | Mostly yes | No (implicit commit) |
| Typing | Strict | Strict mode should be on (`STRICT_TRANS_TABLES`); otherwise silent truncation | **Flexible type affinity**: any value in any column unless the table is `STRICT` | Strict | Strict |
| Foreign keys | Enforced | Enforced (InnoDB) | **Off until `PRAGMA foreign_keys = ON` per connection** | Enforced | Enforced |
| Unicode | `UTF8` | Use **`utf8mb4`**; MySQL's legacy `utf8` holds only 3-byte characters and rejects emoji | UTF-8 | `nvarchar` for Unicode | `AL32UTF8` |
| Time zone type | `timestamptz` stores an instant | `TIMESTAMP` converts via session zone, limited range; `DATETIME` stores no zone | Text or numbers | `datetimeoffset` | `TIMESTAMP WITH TIME ZONE` |
| Booleans | `boolean` | `TINYINT(1)` | Integer 0/1 | `bit` | `BOOLEAN` only in 23ai+; `NUMBER(1)` before |

**Portable habits:** always parameterise (never format values into SQL); name constraints
explicitly so migrations can drop them; avoid relying on implicit ordering (no `ORDER BY` means
no order); test migrations against the real engine, not SQLite standing in for Postgres.

## Reviewing code in an unfamiliar language

1. Run the language's formatter, linter and type checker first; read what they flag.
2. Check error handling paths (ignored errors in Go, `unwrap` in Rust, empty `catch` in Java/C#,
   `|| true` in Bash).
3. Check resource lifetimes: files, connections, goroutines, tasks, threads.
4. Check concurrency: shared mutable state, locks held across I/O or `await`.
5. Check boundaries: input validation, SQL parameters, output escaping, secrets.
6. Run `scripts/repo_map.py` on an unfamiliar repository to see languages, manifests and test
   layout before reading code.

Related: `python.md`, `javascript-typescript.md`, `code-quality-review.md`, `security.md`,
`concurrency-distributed.md`, `databases-postgres.md`.
