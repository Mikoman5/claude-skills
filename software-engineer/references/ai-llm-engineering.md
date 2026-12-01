# AI and LLM engineering: models, the Claude API, prompts, cost

Last checked: December 2026. How to build reliable features on large language models (LLMs): what
the model actually does with your request, the Claude API in depth, choosing a model, prompt and
context engineering, and controlling cost and latency. Model names, prices and parameters change
every few months: treat the figures here as a December 2026 snapshot and confirm them at
platform.claude.com/docs (models overview, pricing, and the API reference) before quoting a price or
writing a migration. Agents, tool design and RAG are in `ai-agents-rag.md`; evals, prompt injection
and monitoring are in `ai-evals-safety.md`.

## How LLMs behave, as far as engineering is concerned

| Fact | What it means for your code |
|---|---|
| **Tokens, not characters.** Text is split into tokens (sub-word pieces). English averages roughly 3 to 4 characters per token; code, JSON, numbers and non-English text use more. | Price, limits and latency are all per token. Count with the provider's own counter. For Claude use `client.messages.count_tokens(...)`; never `tiktoken` (OpenAI's tokenizer undercounts Claude by 15 to 20 % on prose and more on code). Counts are model-specific: re-baseline when you change model generation. |
| **The context window** is everything the model sees in one request: tools, system prompt, history, documents, and its own output. | Current Claude models take 1M tokens, but bigger is not free: every token is billed, slows the first token, and dilutes attention. Send what the task needs. |
| **The API is stateless.** | You resend the whole conversation each call. Cost of a long chat or agent grows roughly with the square of turns; caching the repeated prefix cuts the cost per turn a lot but not the shape (see caching below). |
| **Output is sampled**, so the same input can give different outputs. | Design for variance: validate outputs, run evals with repeats, never assume byte-identical answers. Current Claude models reject `temperature`, `top_p` and `top_k` (Sonnet 5.5 and Haiku 5.5 reject only non-default values), and API version `2026-10-21` removes them for every model; steer with the prompt, examples, structured outputs and `effort` instead. |
| **Knowledge has a cutoff** and the model will confidently fill gaps. | Give it the facts (retrieval, tools, web search) for anything current, private or precise. Ask for citations; allow "I don't know". |
| **Reasoning happens in tokens.** Current Claude models think before answering (adaptive thinking), and you pay for those tokens. | Depth is controlled with `output_config.effort`, not by asking the model to "think step by step". |
| **Position matters in long prompts.** | Put long documents near the top and the question and instructions after them. Quote-then-answer helps on long inputs. |

## Choosing a model

Prices are US dollars per million tokens (MTok), first-party Claude API, as listed in December 2026.
Every model below has a 1M-token context window and up to 128K output tokens (stream anything that large).

| Need | Model (API ID) | Input / output $ per MTok | Notes |
|---|---|---|---|
| Default for most work: coding, agents, analysis | Claude Opus 5.5 (`claude-opus-5-5`) | 4 / 20 | Cache reads $0.20. Default effort is `medium`; set it explicitly |
| High-volume production where Opus is more than needed | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 2 / 10 | Cache reads $0.10. Effort default `high`, levels recalibrated from Sonnet 5 |
| Classification, routing, extraction at scale, subagent workers | Claude Haiku 5.5 (`claude-haiku-5-5`) | 0.10 / 0.50 (prompts up to 100K tokens; 0.50 / 2.50 beyond) | Checkable outputs, not long agent loops |
| Hardest reasoning, long-horizon agentic work | Claude Fable 5.2 (`claude-fable-5-2`) | 8 / 40 | Thinking always on; single turns can run for minutes; requires 30-day data retention (not available under zero data retention without authorisation) |

Rules that beat intuition:

- **Choose by cost per completed task, not price per token.** A bigger model at lower effort often
  finishes in fewer turns and costs less. Measure on your own eval (`ai-evals-safety.md`).
- **Sweep effort before you switch model.** Effort (`low`, `medium`, `high`, `xhigh`, `max`) trades
  depth for tokens within one model. Chat and classification usually hold at `low`; coding and
  long agent work repay `high` or more.
- **Use exact model IDs** from the docs. Never invent date suffixes. Query `GET /v1/models` for live
  context window (`max_input_tokens`), output cap (`max_tokens`) and capabilities.
- **Moving models is a migration.** Each generation changes request rules (see the next section).
  Read the provider's migration guide, re-run your eval, and re-check caching.

## The Messages API: what changed recently (verify against your SDK)

Everything goes through `POST /v1/messages`. The drift points that break code written from older
examples:

| Old pattern | Current behaviour (December 2026) |
|---|---|
| `thinking: {type: "enabled", budget_tokens: N}` | Rejected (400) on current models. Use adaptive thinking (`{type: "adaptive"}`, or omit it where it's the default) and control depth with `output_config: {effort: ...}`. On Opus 5.5 thinking can't be disabled; lower the effort instead |
| Assistant prefill (ending `messages` with a partial assistant turn to force a format) | Rejected (400) on current models. Use structured outputs or instructions |
| `tool_choice: {type: "any"}` or `{type: "tool", name}` to force a call | Rejected (400) on Opus 5.5, Sonnet 5.5 and Fable 5.1/5.2. Use `auto`, name the tool in the prompt, check a call was made, and use `strict: true` for schema-valid arguments, or structured outputs when you only wanted JSON |
| `temperature`, `top_p`, `top_k` | Rejected on current models and removed by API version `2026-10-21` |
| `output_format=` on `messages.create` | Deprecated. Use `output_config: {format: {...}}`, or `client.messages.parse()` |
| Editing `system` mid-conversation to change mode | Append a `{"role": "system", ...}` message to `messages` instead (supported on current models except Sonnet 5): it keeps the cache and is the operator channel users cannot forge |
| Thinking text shown to users | Thinking `display` defaults to `"omitted"` (empty text) on current models; set `display: "summarized"` if you stream reasoning, or users see a long silence |

### Handle every stop reason

Always branch on `stop_reason` before reading `content`.

| `stop_reason` | Meaning | Do |
|---|---|---|
| `end_turn` | Finished | Use the text blocks |
| `max_tokens` | Cut off at your cap | Treat as a failed attempt; raise `max_tokens` (and stream). Never execute a tool call from this turn |
| `tool_use` | Wants tools run | Run them, return all results in one user message (see `ai-agents-rag.md`) |
| `pause_turn` | A server-side tool loop paused | Resend the conversation unchanged (no "continue" message); cap continuations |
| `refusal` | Safety classifier declined (HTTP 200) | Check `stop_details.category`; on current top models opt into server-side `fallbacks` (beta) so a refused request reruns on a fallback model |
| `stop_sequence` | Hit your stop string | Use as an early exit sentinel |

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY or an `ant auth login` profile

resp = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,                        # non-streaming default; ~64000 when streaming
    output_config={"effort": "low"},
    system="You label support emails. Reply with one label only.",
    messages=[{"role": "user", "content": email_text}],
)
if resp.stop_reason != "end_turn":
    raise RuntimeError(f"unexpected stop: {resp.stop_reason} {resp._request_id}")
label = "".join(b.text for b in resp.content if b.type == "text").strip()
```

### Transport, timeouts and errors

- **Stream** anything long (long output, high `max_tokens`, user watching). The SDKs require
  streaming for very large `max_tokens`; use `client.messages.stream(...)` and
  `.get_final_message()` / `.finalMessage()` if you don't need the events. To relay to a browser
  from FastAPI, re-emit as Server-Sent Events (see `backend-fastapi.md`) and disable proxy
  buffering in Nginx for that route (`devops-infrastructure.md`).
- **SDK defaults:** 10-minute timeout, 2 automatic retries on connection errors, 408, 409, 429 and
  5xx. Units differ: Python seconds, TypeScript milliseconds. Wall-clock can reach
  timeout × (retries + 1): set a per-request timeout on user-facing paths.
- **Catch a chain, most specific first:** `RateLimitError` (honour `retry-after`), then
  `APIStatusError` with `status_code >= 500` (retry with jittered backoff), then
  `APIConnectionError`. Never retry a 400: it will fail the same way and cost you a request.
- **Log `request-id`** (`resp._request_id` in Python) with every failure. It is what support needs.
- **Parse tool inputs with `json.loads`/the SDK objects**, never string-match the serialised JSON:
  escaping differs between model versions.

## Structured outputs

Two guarantees, both on current models:

- **JSON outputs:** `output_config: {format: {type: "json_schema", schema: ...}}` constrains the
  reply to your schema. In Python, `client.messages.parse(..., output_format=MyPydanticModel)`
  validates and returns `response.parsed_output`.
- **Strict tools:** `strict: true` on a tool definition guarantees `tool_use.input` matches its
  schema. Schemas need `additionalProperties: false` and `required`.

```python
from pydantic import BaseModel

class Invoice(BaseModel):
    vendor: str
    total_cents: int
    currency: str
    due_date: str  # ISO date

resp = client.messages.parse(
    model="claude-sonnet-5-5", max_tokens=4000,
    messages=[{"role": "user", "content": f"Extract the invoice fields.\n<doc>{text}</doc>"}],
    output_format=Invoice,
)
inv = resp.parsed_output
```

Traps: schema features like `minimum`, `maxLength` and recursive schemas are not enforced by the API
(the Python and TypeScript SDKs strip them and validate client-side); a `refusal` or `max_tokens`
stop can still return non-conforming output; structured outputs cannot be combined with citations
(400). A schema guarantees shape, not truth: still validate business rules (totals add up, dates
are real). Ask for money as integer cents, not floats (see `math.md`).

## Vision and documents

- Images: base64, URL or Files API `file_id`. Cost scales with pixel area (about one token per
  28×28 patch on current models, so 1280×720 is around 1,200 tokens). Downscale to what the task
  needs before sending.
- PDFs: a `document` block (base64 or `file_id`), up to 32 MB per request and 600 pages
  (100 on 200K-context models). Put the document before the question.
- Citations: set `citations: {enabled: true}` on each `document` block; replies carry
  `cited_text` with character or page locations. Use it for any answer a user must be able to check.
- Files API (`client.files.upload`) is out of beta: upload once, reference many times.

## Prompt engineering that still matters

Current models follow instructions closely, so the old tricks (shouting, threats, "you MUST",
repeating rules three times) now cause over-correction. Prompts written for older models are often
too prescriptive and cost more for no gain. What works:

1. **State the task, the audience and what done looks like.** One clear paragraph beats a list of
   twenty rules.
2. **Give the reason behind a constraint.** "Keep it under 40 words because it is read aloud on a
   phone call" generalises; "be brief" does not.
3. **Separate instructions from data with tags**: `<email>...</email>`, `<policy>...</policy>`. It
   reduces confusion and is the first (weak) layer against injected instructions.
4. **Show the output shape with one example**, or better, use structured outputs. Several varied
   examples beat one when the task has edge cases; make sure examples don't leak eval answers.
5. **Say what to do when information is missing**: "If the document does not state the price,
   answer `unknown`." Without an exit, the model invents.
6. **Put long material first, instructions and the question last.**
7. **Describe tools by when to call them**, not only what they do (see `ai-agents-rag.md`).
8. **Don't explain thinking mechanics.** Effort controls depth. Remove "think step by step" and
   "don't think, just answer" carry-overs.
9. **Iterate against an eval, one change at a time.** A prompt edit you cannot measure is a guess.

## Context engineering

Prompt engineering is wording; context engineering is deciding *what is in the window* on each
call. It matters more as tasks get longer.

- **Smallest high-signal set.** Every token competes for attention. Trim boilerplate, old tool
  output, duplicate instructions, and tool recaps in the system prompt (schemas already render).
- **Just-in-time over up-front.** Give the model tools to fetch detail (search, read file, get
  record by id) instead of pasting everything. Exception: a stable reference under roughly 200K
  tokens that most calls need is cheaper inline *and cached*.
- **Shape tool results for the model**: return the 5 relevant fields, not the 80-field row; paginate
  with `limit`; summarise logs before returning them.
- **Stable layout:** tools, then system, then history, then the new turn. Everything volatile goes
  at the end. This one rule is also what makes caching work.
- **Inject dynamic facts late.** Today's date, the user's plan, a mode switch: append them as a
  mid-conversation system message or in the user turn, never interpolate into the system prompt.
- **Long sessions:** server-side compaction (beta) summarises old history; context editing (beta)
  clears old tool results; a memory tool or notes file persists across sessions. Details in
  `ai-agents-rag.md`.

## Prompt caching: lay out the prompt for cost

Caching is a **prefix match**: the API caches the rendered request up to a `cache_control`
breakpoint, and any byte change before that point invalidates everything after it. Render order is
`tools` → `system` → `messages`.

| Item (December 2026) | Value |
|---|---|
| Cache write | 1.25× base input (5-minute TTL, default) or 2× (1-hour TTL, `"ttl": "1h"`) |
| Cache read | 0.05× base input on Opus 5.5 and Sonnet 5.5, 0.025× on Fable 5.2, about 0.1× on older models |
| Breakpoints | Up to 4 per request; or top-level `cache_control` for automatic placement |
| Minimum cacheable prefix | 512 tokens on the current models (1,024 to 4,096 on older ones); shorter prefixes silently don't cache |
| Scope | Per workspace on the Claude API, per model; never shared across organisations |
| Timer | A read refreshes the TTL for free; lifetime counts from the *start* of the request |

The layout that works for chat and agents:

```python
resp = client.messages.create(
    model="claude-opus-5-5", max_tokens=16000,
    tools=TOOLS,                                  # sorted, identical every call
    system=[{"type": "text", "text": STATIC_SYSTEM,
             "cache_control": {"type": "ephemeral"}}],   # explicit read point for the shared prefix
    cache_control={"type": "ephemeral"},          # automatic breakpoint follows the growing tail
    messages=history + [{"role": "user", "content": user_turn}],
)
u = resp.usage
log.info("cache", read=u.cache_read_input_tokens,
         write=u.cache_creation_input_tokens, fresh=u.input_tokens)
```

Silent invalidators to grep for in anything that feeds the prefix:

| Pattern | Fix |
|---|---|
| `datetime.now()`, request IDs or the user's name in the system prompt | Move to the latest user turn or a mid-conversation system message |
| `json.dumps(d)` without `sort_keys=True`, iterating a `set` | Deterministic serialisation |
| Tool list built per user or per mode | One fixed, sorted tool list; record modes in messages |
| Switching model, `effort` or thinking settings mid-conversation | Pin per route; caches are model-scoped |
| Rewriting or trimming earlier messages client-side | Append-only history; use server-side compaction or context editing |
| Breakpoint after unique per-request content | Put the marker at the end of the *shared* part |

Verify with numbers, not code review: on the second identical request `cache_read_input_tokens`
must be above zero, and in a healthy loop reads grow turn over turn while writes stay about one
turn's worth. Total prompt size is `input_tokens + cache_creation_input_tokens +
cache_read_input_tokens`. Add an integration test that asserts a cache read, because the classic
failure is a later refactor that quietly puts a timestamp at the top and doubles the bill.

Choosing the TTL: under 5 minutes between requests sharing a prefix, keep the default; 5 to 60
minutes (a human replying), the 1-hour TTL can pay; over an hour, neither helps. Parallel requests
cannot read a cache that is still being written: for fan-out, send one request, wait for its first
streamed token, then fire the rest.

## Batches, fast mode and other cost and latency levers

- **Message Batches** (`client.messages.batches.create`): 50 % off every token, stacking with cache
  discounts; results within 24 hours, in any order (key by `custom_id`). Use it for evals,
  backfills, nightly enrichment. Single-shot: no tool loop inside a batch.
- **Fast mode** (`speed: "fast"`): higher output speed at a premium (Opus 5.5 at 2× standard price
  in December 2026; check platform support). Has its own rate limit and switching speed invalidates
  the cache.
- **Task budgets** (beta) tell the model a token budget for an agent loop so it paces itself.
  `max_tokens` is only a hard backstop the model cannot see.
- **Message threads** (beta) let long loops send only new messages; they cannot be combined with
  compaction, batches or token counting.

### The order to pull cost levers

| Order | Lever | Typical effect | Watch out |
|---|---|---|---|
| 1 | Prompt caching | Largest single saving for chat and agents | One invalidator undoes it |
| 2 | Input hygiene: trim, defer reference docs behind tools, narrow tool results, downscale images | Smaller every call | Deferring can add discovery turns |
| 3 | Agent-loop hygiene: fewer turns, subagents for bulky steps, compaction for very long runs | Stops quadratic growth | Each history edit breaks the cache |
| 4 | Output: exact output shape, stop sequences | Fewer output tokens (5× input price) | A shape can cut needed content |
| 5 | Batches for anything nobody waits for | 50 % | 24-hour window |
| 6 | Lower effort | Big on chat and research, a real trade on coding | Measure per route |
| 7 | Smaller model | Large per-token saving | Last: it lowers the ceiling; price the hardest 10 % of tasks, where failures cost most |

A worked example: 1,000 requests a day on Opus 5.5, a 20K-token shared system prompt, 500 fresh
input tokens and 400 output tokens each. Uncached: 20.5M input × $4 + 0.4M output × $20 ≈ $90 a
day. Cached (traffic keeps the 5-minute cache warm): 20M reads × $0.20 + 0.5M × $4 + $8 output ≈
$14 a day. Same answers, a sixth of the cost, before touching the model choice.

### Latency

Task time ≈ calls × time to first token + output tokens ÷ output speed + time outside the model
(tools, network, retries). So: fewer calls, a cached prefix (shorter time to first token), fewer
output tokens (thinking included), faster output, faster tools. Stream so users see progress; show
a summarised thinking display or a status line during long reasoning. Measure p50 and p90
separately: the slow tail usually has a different cause (retries, a long tool, a huge input).

## Production checklist

- [ ] API key in a secret store, never in the repo or the browser; the PWA calls your backend
- [ ] Per-request timeout and retry policy fit the user-facing wait
- [ ] Every `stop_reason` handled; `max_tokens` and `refusal` never execute tools
- [ ] Outputs validated (schema plus business rules) before they touch the database
- [ ] Cache read asserted in a test; usage (all four token fields), model, latency, cost and
      request-id logged per call
- [ ] Per-tenant and per-feature cost attribution and a spend alarm (`ai-evals-safety.md`)
- [ ] Rate limiting per user on your own endpoint so one user can't burn the budget
- [ ] An eval set that runs before any prompt, model or SDK change ships
- [ ] Untrusted content (email, web, uploads) treated as data, with tools gated (`ai-evals-safety.md`)

## Other providers, briefly

OpenAI (GPT models, Responses API), Google (Gemini) and open-weight models (Llama, Mistral, Qwen
and others, served with vLLM, Ollama or a cloud host) follow the same broad shape: messages, tools
with JSON Schema, structured output, streaming, prompt caching of some kind. The details differ:
caching rules and discounts, tool-call formats, reasoning controls, rate limits, data-retention
terms. Practical rules:

- **Keep a thin adapter** per provider in your own code (one function: messages and tools in,
  normalised result out). Avoid lowest-common-denominator layers that hide caching, thinking or
  citations: you pay for that abstraction in cost and quality.
- **Don't call Claude through OpenAI-compatible shims** in production; you lose caching control,
  thinking, citations and typed errors. Use the official SDK.
- **A prompt tuned on one model is not tuned on another.** Re-run the eval per provider and model.
- **Open-weight self-hosting** is a GPU operations project (batching, quantisation, KV-cache
  memory, autoscaling); choose it for data control or very high fixed volume, not to save money on
  modest traffic.
- **Check each provider's data terms** (training on inputs, retention, region) before sending
  customer data.

Related: `ai-agents-rag.md`, `ai-evals-safety.md`, `machine-learning.md` (fine-tuning vs prompting
vs RAG), `backend-fastapi.md` (streaming endpoints), `security.md` (secrets),
`performance-scaling.md` (measuring latency).
