# AI agents and retrieval (RAG)

Last checked: December 2026. When an agent is the right design and when it isn't, how to design
tools a model uses well, agent loops with hard stop conditions, context management for long runs,
the Claude Agent SDK and Managed Agents, MCP, multi-agent patterns and memory; then
retrieval-augmented generation (RAG): chunking, embeddings, hybrid search, reranking, pgvector,
and measuring retrieval. Beta features and protocol versions move fast: confirm at
platform.claude.com/docs, code.claude.com/docs/en/agent-sdk and modelcontextprotocol.io. API basics
and caching are in `ai-llm-engineering.md`; prompt injection and evals in `ai-evals-safety.md`.

## Do you need an agent?

An **agent** is a loop where the model chooses its own next tool call until it decides it's done. A
**workflow** is a loop where your code decides the steps and calls the model at fixed points.
Workflows are cheaper, faster, testable and predictable. Climb this ladder only as far as the task
forces you:

| Rung | Shape | Use when |
|---|---|---|
| 1 | Single call (plus retrieval) | Classify, extract, summarise, answer from given context |
| 2 | Prompt chain | Fixed steps, each checkable (draft → check → format) |
| 3 | Routing | Inputs fall into types that need different prompts or models (cheap model routes, right model answers) |
| 4 | Parallelisation | Independent sections, or several attempts voted on |
| 5 | Orchestrator and workers | A planner splits work you can't enumerate in advance |
| 6 | Evaluator and optimiser | A checker can say what's wrong and the draft improves with feedback |
| 7 | Autonomous agent | Open-ended, multi-step, path unknown in advance |

Before building rung 7, check all four: **complexity** (hard to specify the steps up front),
**value** (outcome justifies more cost and latency), **viability** (the model can actually do this
task type), **recoverable errors** (tests, review or rollback catch mistakes). A "no" to any means
stay lower. "Turn this bug report into a tested PR" is an agent. "Extract the due date from this
invoice" is one call.

## Where the loop runs

| Approach | You write | You host | Pick it when |
|---|---|---|---|
| Messages API, manual loop | The whole loop | Loop and tools | You need full control or no beta dependency |
| Messages API, tool runner (`client.beta.messages.tool_runner`, beta) | Tool functions | Loop and tools | Default for your own tools in your own service; hooks still allow approval gates, result edits, retries |
| Managed Agents (beta) | Agent config, your custom tools | Anthropic hosts the loop and a per-session sandbox (a self-hosted sandbox option also exists) | You want hosted sessions, scheduled runs, versioned agent configs; billed for session runtime on top of tokens; check data-retention fit |
| Claude Agent SDK (`claude-agent-sdk` for Python, `@anthropic-ai/claude-agent-sdk` for TypeScript) | A prompt and options, via `query()` | Your process | You want Claude Code's harness as a library: built-in file, shell and web tools, permissions, hooks, subagents, sessions, MCP |

The tool runner and the Agent SDK are different products: the runner only loops over tools you
define; the Agent SDK ships the full Claude Code toolset and context management. Agent SDK apps
must authenticate with API keys (Anthropic does not allow third-party products to offer claude.ai
login unless approved).

## Tool design: the highest-leverage part of an agent

The model only knows your tool through its name, description and schema, and only learns from what
the tool returns. Design tools for a capable new colleague who has never seen your system.

| Principle | Weak | Strong |
|---|---|---|
| Describe *when* to call it | "Gets orders" | "Look up a customer's orders. Call this whenever the user mentions a past booking, invoice or visit. Returns at most `limit` orders, newest first." |
| Match the task, not your REST endpoints | `list_customers`, `list_orders`, `list_payments` chained by the model | `get_customer_summary(customer_id)` returning the fields a support answer needs |
| Narrow inputs | `query(sql: str)` | `search_orders(customer_id, status, date_from, date_to, limit)` with `enum` for status |
| Identifiers the model can carry | Internal UUIDs only | Human-meaningful names plus ids; accept either |
| Token-efficient results | Whole rows, raw HTML, 5,000-line logs | Only relevant fields, truncation with "showing 20 of 312, refine with date_from", summaries |
| Errors that teach | `500 Internal Error` | `"is_error": true`, "No customer with email x@y.com. Try search_customers(name=...)" |
| Safe by construction | `delete_records(filter)` | Soft delete, explicit ids, dry-run flag, approval gate for anything irreversible |
| Idempotent writes | Retried `create_invoice` makes two invoices | Accept an idempotency key (see `caching-queues-redis.md`) |
| Namespaced names | `search` in three servers | `crm_search_customers`, `docs_search` |

More rules:

- **Fewer, better tools.** Every schema costs tokens on every call and adds choice confusion. When
  schemas pass roughly 10K tokens, mark rarely used tools `defer_loading: true` and add the tool
  search tool so they load on demand without breaking the cache.
- **A dedicated tool beats a shell for anything you need to gate, audit, render or parallelise.**
  `send_email(to, subject, body)` can be held for approval; `bash -c "curl ..."` cannot. Read-only
  tools can be run concurrently; your harness can't tell a safe `grep` from `git push` inside one
  opaque command string.
- **Validate every input** in the handler (Pydantic, Zod). Treat tool input as untrusted model
  output: resolve file paths and check they stay inside a root (`Path.resolve()` then
  `.is_relative_to(root)`), allowlist executables, never pass input to a shell or SQL string.
- **Enforce authorisation in the tool, not the prompt.** The tool runs with the end user's tenant
  and permissions, taken from the session, never from a model-supplied `tenant_id`.
- **Show an example call** for complex schemas, in the description or with the API's tool-use
  examples feature (see "implement tool use" in the Claude docs for the current field).
- **Test tools with the model.** Run 20 realistic tasks, read the transcripts, and fix the
  descriptions where the model hesitated, guessed parameters or picked the wrong tool.

On current Claude models forced `tool_choice` (`any` or a named tool) is rejected on Opus 5.5,
Sonnet 5.5 and Fable 5.1/5.2: use `auto`, say in the prompt which tool to use, set `strict: true`,
and check that a call happened.

## The agent loop, with stop conditions

The SDK tool runner is the recommended default; this manual version shows every condition a
production loop must handle.

```python
import json, logging, time
import anthropic

log = logging.getLogger("agent")

client = anthropic.Anthropic()
MAX_TURNS, WALL_CLOCK_S = 25, 300
NEEDS_APPROVAL = {"issue_refund", "send_email", "delete_record"}   # side effects: a human says yes

def queue_for_approval(name: str, args: dict) -> None:
    ...   # store the request; your app shows it to a person and runs it only on their yes

def run_agent(task: str, tools: list, handlers: dict, system: str) -> str:
    messages = [{"role": "user", "content": task}]
    deadline = time.monotonic() + WALL_CLOCK_S
    for _ in range(MAX_TURNS):
        if time.monotonic() > deadline:
            raise TimeoutError("agent exceeded its wall-clock budget")
        resp = client.messages.create(
            model="claude-opus-5-5", max_tokens=16000, system=system,
            tools=tools, messages=messages,
            cache_control={"type": "ephemeral"},   # cache the growing history
        )
        messages.append({"role": "assistant", "content": resp.content})  # keep every block
        if resp.stop_reason in ("end_turn", "stop_sequence"):
            return "".join(b.text for b in resp.content if b.type == "text")
        if resp.stop_reason == "pause_turn":
            continue                    # server tool paused: resend unchanged
        if resp.stop_reason != "tool_use":
            raise RuntimeError(f"stopped: {resp.stop_reason}")  # max_tokens, refusal: run nothing
        results = []
        for block in resp.content:
            if block.type != "tool_use":
                continue
            if block.name in NEEDS_APPROVAL:            # never run a side effect unasked
                queue_for_approval(block.name, block.input)   # your UI: the human taps yes or no
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": "Queued for human approval; not done yet."})
                continue
            try:
                out = handlers[block.name](**block.input)   # validate inside the handler
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": json.dumps(out, sort_keys=True)})
            except Exception:           # unknown tool, bad input, tool failure
                log.exception("tool %s failed", block.name)   # details to your logs only
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": f"Tool {block.name} failed; try another approach.",
                                "is_error": True})
        messages.append({"role": "user", "content": results})  # all results, one message
    raise RuntimeError("agent hit MAX_TURNS without finishing")
```

Stop conditions to have, every time:

| Condition | Why |
|---|---|
| Max turns and wall-clock deadline | A confused agent loops forever and bills every turn |
| Token or dollar budget per task (sum `usage` each turn); task budgets (beta) let the model pace itself | Cost is quadratic in turns |
| `max_tokens` or `refusal` stop: execute nothing | A cut-off tool call can parse as a valid but truncated input |
| Repetition detector (same tool and arguments three times) | Classic stuck loop; return a hint or stop |
| Approval gate on irreversible actions | Sending, paying, deleting, deploying need a human or a policy check |
| Clear "done" definition in the prompt | Tell it what a finished result looks like and to stop there |

Other loop rules: return **all** parallel tool results in **one** user message (splitting them
teaches the model to stop calling tools in parallel); always append the full `resp.content`, not
just the text (it carries `tool_use`, thinking and compaction blocks); treat history as
append-only (current models bind thinking blocks to the exact conversation, so client-side edits
of earlier turns can invalidate them and break the cache).

## Context management for long runs

| Tool | What it does | Use when | Cost note |
|---|---|---|---|
| Server-side compaction (beta) | Summarises earlier history into a compaction block near a threshold | Sessions that approach the context window | Only pays on long runs; append `resp.content` or you lose the state |
| Context editing (beta) | Clears old tool results or thinking blocks | Bulky stale tool output | Each clear rewrites the cached prefix; clear rarely, in big batches |
| Subagent | A nested loop does a bulky step and returns a short result, optionally on a cheaper model | Self-contained research, file sweeps, log digging | Fresh prefix, no shared cache with the parent |
| Memory tool or notes file | Model reads and writes files that persist across sessions | Multi-session work, user preferences, progress logs | Never store secrets; per-user directories |
| Tool search | Loads tool schemas on demand | Large toolsets, many MCP servers | Overhead below roughly 10K schema tokens |
| Programmatic tool calling | Model writes code that calls tools inside the sandbox; only the final result returns | Many chained calls with large intermediates | Needs the code execution tool |

For caching in agents: keep `tools` and `system` byte-identical for the whole session; put an
explicit breakpoint on the static system prompt and use top-level automatic caching for the tail;
send mode changes and fresh facts as `{"role": "system", ...}` messages appended to `messages`;
never switch model mid-session (spawn a subagent instead). For a coding agent, a compact repository
summary (for example from `scripts/repo_map.py`) in the static prefix is a cheap primer.

## Multi-agent patterns

Multiple agents cost more: each reads its own context, and parallel workers can't share a cache
entry still being written. They pay off only when there is real bulk to split.

| Pattern | Pays when | Doesn't pay when |
|---|---|---|
| Orchestrator plus workers | Many independent pieces, ideally more than one context window can hold | One dependent chain, or work that fits one context: a single model at lower effort wins |
| Parallel reviewers or voters | Independent judgements improve reliability | Reviewers share the same blind spot (same model, same prompt) |
| Advisor (cheap executor consults a strong model, beta tool) | Wide capability gap and the executor actually consults | Consults collapse at low effort; benchmark against the strong model alone |
| Specialist subagents | A step floods context with reading | The parent needs the raw details to decide |

Hand-offs are where multi-agent systems fail: give each worker a self-contained brief (goal,
inputs, constraints, output format, what's already ruled out) and require a structured result.

## MCP (Model Context Protocol)

MCP is an open JSON-RPC 2.0 protocol that lets a **host** application (with one **client** per
connection) use **servers** that expose capabilities. Current revision: **2026-07-28**.

- **Server features:** tools (functions the model calls), resources (data for the user or model),
  prompts (templated workflows). **Client feature:** elicitation (server asks the user for input).
- **Transports:** stdio (newline-delimited JSON-RPC to a client-launched subprocess, for local
  tools) and Streamable HTTP (each message an HTTP POST to one endpoint, replies as JSON or a
  request-scoped SSE stream, for remote servers).
- **2026-07-28 is stateless per request**: protocol version and client capabilities travel in each
  request's `_meta`, servers don't initiate JSON-RPC requests, and capability discovery uses
  `server/discover`. Earlier revisions used an `initialize` handshake and connection-scoped
  sessions; SDKs detect the counterpart's era and fall back. Check that your SDK version supports
  the revision you target.
- **Optional extensions** (negotiated): Tasks (long-running async work), Skills over MCP, MCP Apps
  (inline UI).
- **Calling remote MCP servers from the Claude API:** the MCP connector (beta header
  `mcp-client-2025-11-20`) needs both `mcp_servers=[{"type": "url", "url": ..., "name": ...}]` and a
  matching `{"type": "mcp_toolset", "mcp_server_name": ...}` in `tools`.

Building an MCP server: apply the tool design table above (MCP servers often wrap a REST API
one-to-one and end up with 60 vague tools; consolidate). Security, from the spec's own principles:
tools are arbitrary code execution; hosts must get user consent before invoking tools; **tool
descriptions and annotations from an untrusted server are untrusted input** (a malicious server can
put instructions in a description); for remote servers use OAuth-based authorisation as the spec
defines, scope tokens narrowly and never pass a user's token through to a third party. For local
HTTP servers bind to 127.0.0.1 and validate the `Origin` header. Pin and review third-party servers
like any dependency (`security.md`).

## Memory

| Kind | Store | Example |
|---|---|---|
| Working | The context window | This conversation |
| Session summary | Compaction block, notes file | "Done: steps 1 to 4. Next: migrate tests." |
| Long-term facts | Database rows or memory files | Customer prefers French, account plan |
| Episodic retrieval | Vector or keyword search over past interactions | "Last time this error was a DNS issue" |

Write memory deliberately (explicit tool calls, reviewed facts), scope it per user and tenant, give
it an expiry, and let users see and delete it. Memory is a persistence channel for prompt
injection: a poisoned note is re-read every session (`ai-evals-safety.md`).

## RAG: when it's the wrong answer

Retrieval-augmented generation fetches relevant text and puts it in the prompt. Before building a
pipeline, check:

| Situation | Better answer |
|---|---|
| Knowledge base under about 200K tokens (around 500 pages) | Put it all in the prompt and cache it. Simpler, often more accurate |
| Answers live in structured data (orders, invoices, schedules) | A SQL-backed tool with narrow parameters; embeddings are bad at numbers, dates and exact ids |
| Codebases, logs, file trees | Agentic search: grep, glob, read file tools. Exact matching beats similarity for identifiers |
| Changing behaviour, tone or format | Prompting, examples, or fine-tuning (`machine-learning.md`), not retrieval |
| Questions need the whole corpus ("which customers churned and why") | Batch summarisation or analytics, not top-k retrieval |

## The RAG pipeline

**1. Ingest and clean.** Extract text with structure (headings, tables, page numbers). Keep a
stable `doc_id`, source URL, `updated_at`, tenant and access-control fields on every chunk.
Re-ingest on change, delete on removal: stale chunks are the most common source of confident wrong
answers.

**2. Chunk.** Split on structure (headings, paragraphs, functions), aiming for chunks that answer a
question on their own: a few hundred tokens with a small overlap is a reasonable start; tune by
measuring recall. Don't split tables or code blocks mid-way. **Contextual retrieval** (Anthropic,
2024): prepend a 50 to 100 token model-written blurb that situates each chunk in its document
("This section is from the 2025 refund policy, covering cancellations") before embedding and
keyword indexing. Generate the blurbs with a small model and a cached copy of the document, so the
cost is low.

**3. Embed.** Anthropic does not offer an embedding model; its docs point to Voyage AI
(December 2026: `voyage-4-large` best quality, `voyage-4` balanced, `voyage-4-lite` cheapest,
`voyage-code-4` for code, `voyage-context-4` for contextualised chunks, 1024 dimensions by default).
Evaluate a few providers on your own data. Rules for any provider:
- Embed queries and documents with the right mode (Voyage: `input_type="query"` vs `"document"`).
- Store the model name and dimension with each vector. Changing embedding model means
  re-embedding everything; vectors from different models are not comparable.
- Normalised vectors make cosine and dot product equivalent; pick one operator and use it
  consistently in index and query.

**4. Search: hybrid by default.** Vector search finds paraphrases; keyword search finds exact
terms, codes, names and rare words. Combine them with reciprocal rank fusion (RRF): score =
Σ 1 / (60 + rank). In Anthropic's contextual retrieval study, measured as top-20 retrieval failure
rate: contextual embeddings cut failures 35 %, adding contextual BM25 keyword search 49 %, adding
reranking 67 %.

**5. Rerank.** Retrieve broadly (for example the top 150), rerank with a cross-encoder reranker
(such as Voyage `rerank-3` or `rerank-3-lite`), keep the top 20 or so for the prompt. In the same
study, 20 chunks beat 5 or 10.

**6. Generate.** Put retrieved chunks in tagged blocks with their source ids, ask for an answer
grounded in them with citations (or use `document` blocks with `citations` enabled), and give an
explicit "not found in the sources" exit.

## pgvector on PostgreSQL

pgvector 0.8.x (0.8.7 is current in December 2026) turns Postgres into a capable vector store, which
for most apps beats running a separate vector database: one backup, one transaction, real joins,
row-level security.

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE chunks (
  id bigserial PRIMARY KEY,
  tenant_id bigint NOT NULL,
  doc_id text NOT NULL,
  body text NOT NULL,
  embedding vector(1024) NOT NULL,
  tsv tsvector GENERATED ALWAYS AS (to_tsvector('english', body)) STORED
);
CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);
CREATE INDEX ON chunks USING gin (tsv);
CREATE INDEX ON chunks (tenant_id);
```

| Fact | Detail |
|---|---|
| Operators | `<->` L2, `<=>` cosine distance, `<#>` negative inner product (multiply by -1). The query operator must match the index opclass or the index isn't used |
| HNSW | Better speed and recall than IVFFlat, slower build, more memory. `m` (default 16), `ef_construction` (default 64), query-time `hnsw.ef_search` (default 40) |
| IVFFlat | Faster build, less memory, lower recall. Build after loading data; `lists` about rows/1000 up to 1M rows, `ivfflat.probes` start near sqrt(lists) |
| Dimension limits for indexes | `vector` up to 2,000; `halfvec` up to 4,000; `bit` up to 64,000. A 2048-dimension embedding needs `halfvec` or a smaller output dimension |
| **Filtering trap** | With approximate indexes the filter applies *after* the index scan. A filter matching 10 % of rows with `ef_search` 40 returns about 4 rows. Fix: `SET hnsw.iterative_scan = relaxed_order;` (0.8.0+), or partial indexes per few filter values, or partitioning per tenant |

Hybrid search with RRF in one query (Postgres full-text ranking is not true BM25 but works well as
the keyword leg):

```sql
-- In the same transaction: let the index return enough rows after the tenant filter.
SET LOCAL hnsw.ef_search = 100;                   -- at least the LIMIT below (default 40)
SET LOCAL hnsw.iterative_scan = relaxed_order;    -- pgvector 0.8.0+
WITH semantic AS (
  SELECT id, row_number() OVER (ORDER BY embedding <=> $1) AS rnk
  FROM chunks WHERE tenant_id = $2
  ORDER BY embedding <=> $1 LIMIT 50
), keyword AS (
  SELECT id, row_number() OVER (ORDER BY ts_rank_cd(tsv, q) DESC) AS rnk
  FROM chunks, websearch_to_tsquery('english', $3) AS q
  WHERE tenant_id = $2 AND tsv @@ q
  ORDER BY ts_rank_cd(tsv, q) DESC LIMIT 50
)
SELECT id, sum(1.0 / (60 + rnk)) AS score
FROM (SELECT * FROM semantic UNION ALL SELECT * FROM keyword) AS r
GROUP BY id ORDER BY score DESC LIMIT 20;
```

**Security: tenant isolation.** Every retrieval query filters by the caller's tenant from the
session, ideally enforced by row-level security as well (`databases-postgres.md`). A missing filter
leaks one customer's documents into another's answers, and the model will quote them fluently.
Apply document-level permissions at query time, not only at ingest.

## Evaluating retrieval

Measure retrieval separately from generation, or you can't tell which half broke.

1. Build 50 to 200 real questions, each labelled with the chunk or document ids that answer it.
   Include questions with no answer in the corpus.
2. Metrics: **recall@k** (did a relevant chunk make the top k: the one that matters most for RAG),
   **MRR** (how high the first relevant result ranks), **nDCG** when relevance is graded.
3. Change one thing at a time (chunk size, contextual blurbs, hybrid weight, reranker, k) and
   compare against the baseline with repeats.
4. Then evaluate answers end to end for faithfulness (claims supported by the retrieved text) and
   correctness (`ai-evals-safety.md`).

| Symptom | Likely cause |
|---|---|
| Right document, wrong answer | Chunk boundaries cut the fact; generation ignoring context; too many distracting chunks |
| Misses exact codes, SKUs, names | No keyword leg; tokenisation of identifiers |
| Good offline, bad in production | Queries in production are shorter, misspelled, conversational; rewrite queries with the conversation context first |
| Returns too few results with filters | HNSW post-filtering (see the trap above) |
| Old answers after a policy change | Stale chunks; missing delete-on-update |
| Answers mix tenants | Missing tenant filter: a security incident, not a quality bug |

Related: `ai-llm-engineering.md`, `ai-evals-safety.md`, `databases-postgres.md`,
`caching-queues-redis.md` (idempotency, queues for ingestion), `security.md`,
`architecture-design.md` (multi-tenant design).
