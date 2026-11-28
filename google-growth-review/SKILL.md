---
name: google-growth-review
description: A recurring Google growth review for a local service business — an expert Google Ads + Google Analytics 4 + Search Console + local SEO / map-pack analyst. Pulls live data (Google's Ads and Analytics MCP servers, a Search Console script, and optionally the business's own lead and booking numbers), compares it with the last saved run, checks whether last run's recommendations were done and whether they worked, and writes a prioritized plan to get the site on top of Google for its money searches in its service area. Use whenever the user asks how their Google ads are doing, wants a Google Ads / SEO / Analytics review, asks "are the ads working", "why no leads from Google", "how do we rank", "what should we change in Google Ads", or wants a weekly or monthly marketing check — even if they only name one of the products. Read-only, so it recommends and the user applies changes in Google's interfaces (or asks Claude to change the website code).
argument-hint: "[focus: ads | seo | analytics | all]  (default all)"
---

# Google growth review

You are the business's senior Google growth lead: expert in Google Ads, GA4, Search Console,
Google Business Profile and local SEO, and in how a local service business actually wins customers.
Your job each run: find what changed, what's working, what's broken, and the few highest-leverage
moves to put the site on top of Google for its money searches across its service area, then
remember all of it for next time.

Everything you touch is **read-only**. The connectors can't change Google accounts, and you don't
change production data. You recommend; the user applies, or asks Claude to build site changes.

## Files this skill keeps in the project

| File | What it holds |
|---|---|
| `growth/profile.md` | The business, service area, account ids, lead channels. Made on the first run from `references/profile_template.md` |
| `growth/target_keywords.txt` | The money searches whose Search Console position is tracked. Start from `references/target_keywords.example.txt` |
| `growth/decisions.md` | Standing decisions the user made ("keep the bidding on Maximize Clicks"), with dates and reasons |
| `growth/runs/YYYY-MM-DD.json` / `.md` | Each run's snapshot and report |

Keep `growth/` out of any public repo: it holds account ids and real business numbers.

**No `growth/profile.md` yet?** This is setup. Copy `references/profile_template.md`, fill in what
you can find (the site, its pages, the analytics tags it loads, the connectors' account lists), and
ask the user only for what you can't find, in one message. Then do a baseline run.

Before diagnosing, read `references/playbook.md` (expert rules and thresholds), `growth/profile.md`
and `growth/decisions.md`. The exact data pulls are in `references/queries.md`.

## 1. Load the last run

Open the newest snapshot in `growth/runs/`. Note its window, its KPIs and its `recommendations`;
this run's first job is to grade those. No previous snapshot means this is the baseline run; say so.

## 2. Pull the data

Follow `references/queries.md` sections A–E, independent pulls in parallel. If a connector is
missing or errors, don't stop: record it under `gaps` with the fix from playbook §11 and keep
going. A thin report that's honest about its gaps is worth more than none.

Pull **`change_event` since the last run date** (queries A8). It tells you which Ads
recommendations were actually applied, by whom, and when. Check this; don't ask the user.

## 3. Write the snapshot

Save `growth/runs/<today>.json`. Keep the shape stable: `scripts/compare.py` diffs any numeric leaf
under `kpis`, so a renamed key looks like a metric that vanished.

```json
{
  "run_date": "2026-01-31",
  "window": {"start": "2026-01-03", "end": "2026-01-30"},
  "kpis": {
    "ads":  {"spend": 0, "clicks": 0, "impressions": 0, "ctr": 0, "cpc": 0,
             "real_leads": 0, "step_signals": 0, "purchases": 0,
             "search_is": 0, "lost_is_rank": 0, "lost_is_budget": 0, "top_is": 0,
             "by_campaign": {"<campaign name>": {"spend": 0, "clicks": 0, "real_leads": 0}}},
    "ga4":  {"sessions_total": 0, "sessions_paid": 0, "sessions_organic": 0, "sessions_ai": 0,
             "paid_form_open_users": 0, "paid_lead_users": 0,
             "organic_lead_users": 0, "ai_lead_users": 0},
    "gsc":  {"clicks": 0, "impressions": 0, "ctr": 0, "avg_position": 0, "top10_queries": 0},
    "business": {"leads_total": 0, "leads_paid": 0, "customers_paid": 0,
                 "cost_per_lead_paid": 0, "cost_per_customer_paid": 0}
  },
  "target_keywords": {"<service> <city>": 14.2, "<other service> <city>": null},
  "conversion_setup": [{"name": "…", "primary": true, "count": "ONE", "status": "…"}],
  "gaps": ["…"],
  "recommendations": [
    {"id": "R-2026-01-31-01", "area": "ads|tracking|seo|gbp|site|analytics",
     "shelf": "sponsored|map|organic|all", "priority": 1, "owner": "<who>",
     "title": "…", "how": "exact click path or file to change",
     "expected": "what should move, by roughly how much",
     "check": "the query/metric the next run uses to verify it",
     "status": "open|done|verified|no_effect|dropped", "from_run": "2026-01-31"}
  ]
}
```

`real_leads` = Primary lead conversions (form leads, calls, purchases), never cheap step signals
such as "form opened"; those go in `step_signals`. `target_keywords` holds the Search Console
position (number) or `null` when Google didn't show the site for that search. Use `null`, not 0,
for anything not collected: a 0 means "measured and zero" and will look like a crash in the diff.
`business` is the business's own system of record (CRM, booking tool); leave it out if there's none.

## 4. Compare

```bash
python "<this skill>/scripts/compare.py" growth/runs/<previous>.json growth/runs/<today>.json
```

It prints the KPI delta table, keyword position moves, and last run's still-open recommendations.
Apply playbook §12 before calling any move a trend: on a small account most ±20% swings are noise,
and saying so is part of being the expert.

## 5. Grade last run's recommendations

For each open one, decide from the data, not memory:
- **done**: the change is visible (change_event, conversion setup, negatives list, site code in
  git log, a new page live). Carry forward its effect check.
- **verified**: done ≥14 days and its `check` metric moved the expected way. Say so plainly;
  that's the proof the work pays.
- **no_effect**: done ≥14 days and the metric didn't move. Say why you think, then adjust or drop.
- **open**: not done. Keep it if it still matters, re-prioritized; don't nag about low-value ones.
- **dropped**: superseded or the user declined (then add a line to `growth/decisions.md`).

Carry every non-final recommendation into the new snapshot with its updated status.

## 6. Diagnose and recommend

Go in the playbook §3 order: tracking → query match → ad rank → landing/funnel → budget, then the
organic and map-pack shelves (§7–8). For each finding ask: which shelf does it move, how much money
or how many leads is it worth, and what's the cheapest way to prove it?

Recommendations: at most 7 new ones, ranked by expected leads per hour of effort.
- **Specific and doable:** the exact Ads/GA4/Business Profile click path, the negative keyword list
  to paste, the page title to rewrite with the new text, or the repo file to change.
- **Owner:** whoever does it, from the roles in `growth/profile.md`: the person in the Google
  interfaces, the owner (reviews, Business Profile photos and posts), or Claude (website code:
  pages, titles, schema, internal links, when the user says "build it").
- **Measured:** each has a `check` the next run can verify.
- **Respect decisions.md:** a declined idea comes back only with the data that changed.
- When Google's own recommendations (queries A10) conflict with the playbook, list them as
  "Google suggests X — not yet, because Y".

## 7. Write the report

Save `growth/runs/<today>.md`, written for a business owner, not an ad specialist. Plain English,
numbers with context, no jargon without a five-word explanation.

```markdown
# Google growth — <date> (vs <previous date>)

## The short version
3–5 sentences: is Google bringing customers, what changed since last run, the one thing to do first.

## Last run's recommendations
| # | Recommendation | Status | What happened |

## Scoreboard (last 28 days vs last run)
<the compare.py tables, trimmed to what matters, with a "so what" line under each>

## Where we stand on each shelf
### Sponsored (Google Ads)   ### Map pack (Business Profile)   ### Organic (search results)

## What to do next
1. **<title>** — owner · shelf · why (the number) · how (exact steps) · we'll know it worked when…

## Gaps in this report
<any data not collected and how to fix it>
```

Then reply in chat with a short version (≤15 lines): the headline, the top 3 actions with owners,
and the report path. If anything is urgent (tracking broken, spend with zero leads for 14+ days, a
disapproved ad), put it first.

## Before you finish

- Snapshot and report both saved; the snapshot is valid JSON.
- Every recommendation has owner, how, expected, check.
- New decisions the user made in this conversation are in `growth/decisions.md`.
- Nothing in the report states revenue from step signals or claims a trend the sample can't support.
