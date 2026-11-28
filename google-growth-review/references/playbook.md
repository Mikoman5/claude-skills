# Google growth playbook (local service businesses)

Read this before diagnosing. It holds how an expert reads the numbers. The business itself lives in
`growth/profile.md`, and the standing decisions the user made live in `growth/decisions.md`. Read
both; never re-recommend something the user declined unless the data has changed, and say what
changed.

## Contents
1. The business
2. "Top of Google": the three shelves
3. Diagnosis order (paid)
4. Conversions: the intended setup
5. Search terms & negatives
6. Bidding, budget, impression share
7. Local SEO / map pack
8. Organic SEO (Search Console)
9. Analytics funnel
10. Regional rules
11. Setup gaps & how to fix them
12. Sample-size rules

## 1. The business

From `growth/profile.md`: services and typical ticket sizes, the areas served **and the areas not
served** (both matter for negatives), languages, how a lead arrives (forms, calls, chat, booking
flow), which of those actually turns into customers, and what a repeat customer is worth. For most
service businesses a lead that becomes a repeat customer is the prize, so judge channels on cost
per *customer*, not cost per click.

**Free AI traffic is real.** Visits from ChatGPT, Perplexity, Gemini, Copilot and Claude often
convert far better than paid clicks. Track them every run.

## 2. "Top of Google": the three shelves

On a local service search Google shows three shelves, and each is won differently:

| Shelf | What wins it | Lever |
|---|---|---|
| **Sponsored (top ads)** | Ad Rank = bid × quality (expected CTR, ad relevance, landing page) | Ads account; `search_top_impression_share`, `search_absolute_top_impression_share` |
| **Map pack (3 businesses + map)** | Google Business Profile: relevance, **distance**, prominence (review count, rating and velocity, replies, photos, categories, posts) | The Business Profile, usually owner-managed and not API-connected (§11) |
| **Organic (blue links)** | Relevance + authority: one strong page per service × area, in each language, fast, linked, cited | The website + Search Console |

**Local Services Ads ("Google Guaranteed")** exist only in some countries, regions and categories.
Check availability for the business before recommending them.

Be honest about "every search": the map pack is distance-weighted, so a business can't be #1 in the
map for a searcher across the city from its address. Organic and ads can cover everywhere. Say which
shelf each recommendation moves.

## 3. Diagnosis order (paid)

Work top-down; a problem higher up makes everything below it meaningless.

1. **Tracking.** Are real leads counted, once each, as Primary? (§4) If not, nothing about CPA or
   ROAS is trustworthy. Trace the attribution chain: ad click → `_gcl_aw` cookie / `gclid` → form →
   whatever forwards the form (serverless function, backend) → the stored lead. Anything that
   rebuilds the request body field by field silently drops a new field the browser sends.
2. **Query match.** Are we paying for the right searches? (§5)
3. **Ad Rank.** Lost impression share to rank, and the Quality Score parts (expected CTR, ad
   relevance, landing page experience). Below-average landing page experience: send the keyword to
   its matching service page, not the home page.
4. **Landing → lead.** The GA4 funnel by medium (§9). Paid visitors who open the form but never
   reach a lead are a page or offer problem, not an ads problem.
5. **Budget & bids** (§6) last, because more money into a leaky funnel buys more leak.

## 4. Conversions: the intended setup

| Action | Should be |
|---|---|
| Lead form submitted (GA4 `generate_lead` import, or an Ads tag) | **Primary, Count One**. One source of truth for every lead type (quote, call request, chat) |
| Purchase / paid booking | Primary, Count Every, value = booking total |
| A second tag for something the first already counts (e.g. "Book appointment" when `generate_lead` covers it) | **Secondary**. Primary on both double-counts |
| Step signals (form opened, reached payment, "add to cart") | **Secondary, not in account-default goals**. They inflate conversions and teach Smart Bidding to find form-openers |
| Phone calls from ads | Primary only with a minimum call length that means a real enquiry |

Any conversion worth exactly the same small value × N (e.g. $1.00 each) is a step signal, not a
sale; never report it as revenue. Check with "Conversions by action" (queries A2).

## 5. Search terms & negatives

**Negate once seen paying**, by intent class:
- **Job seekers:** "hiring", "jobs", "job", "careers", "salary", "employment", "staffing agency",
  plus the local-language equivalents.
- **Subsidized or public services** that look like the business's service but aren't (e.g. state
  or government home-care programmes).
- **Out of area:** every city and neighbourhood the profile lists as not served.
- **Wrong service:** adjacent services the business doesn't offer. Check intent first; some are
  ambiguous.
- **Competitors**, unless the user decided to bid on them (`decisions.md`).
- **Adult** and other obviously irrelevant terms.

**Never negate** the business's core service words, "price", "cost", "rates", "near me", the served
areas, or "looking for <service>" (that's a customer looking). Ambiguous terms that could be a
bigger customer (e.g. "office", "hotel" for a residential business with a commercial line): watch,
don't block.

Prefer a **shared negative list** applied to every campaign. Use phrase match for multi-word
negatives, exact for ones that could block good traffic.

## 6. Bidding, budget, impression share

- Don't move to Maximize Conversions or target CPA until there are **≥15–30 real Primary
  conversions per campaign per 30 days** and §4 is clean. Smart Bidding on step signals optimizes
  toward form-openers. Google's recommendations will keep pushing it; decline in the report with the
  reason. Until then, Maximize Clicks with a CPC cap or manual CPC is the safer default.
- Read impression share: **lost to budget** high means budget-limited; **lost to rank** high means
  quality- or bid-limited. Fix the one that's actually binding.
- Budget increases come after tracking is clean and a channel shows a real cost per lead. Then put
  money where cost per *customer* (from the business's own records) is lowest.
- No device, age or location bid cuts on thin data.
- Look for high-CTR, high-ticket terms starved of budget (deep clean, emergency, install, move-out).
  They deserve their own small ad group or campaign pointed at the matching service page.

## 7. Local SEO / map pack (Google Business Profile)

Usually not API-connected (§11). Check by public signals, and ask the owner for what only they see.
- The right **primary category** for the core service; secondary categories only for services
  actually offered. Services listed with descriptions, in each language.
- Service area set to the served cities; no address shown if it's a home base.
- **Reviews are the biggest lever the business controls:** steady velocity (ask after every
  completed job), reply to every review within days, in the reviewer's language, mentioning the
  service and area naturally.
- Photos monthly (team, work with permission), weekly Posts (offers, seasonal peaks).
- NAP (name, address, phone) identical everywhere: site footer, Business Profile, Facebook, Yelp,
  Bing Places, Apple Business Connect, local directories.
- Link the Business Profile to Google Ads (location asset) so ads show the address and rating.

## 8. Organic SEO (Search Console)

- **Position bands:** 1–3 (owned), 4–10 (page one, push), 11–20 (page two: the cheapest wins, so
  improve the page that already ranks), >20 or absent (needs a dedicated page or links).
- **CTR vs position:** at positions 1–3 expect roughly 15–30% CTR on non-brand terms. Far below that
  means the title or description loses the click; rewrite them, in the query's language.
- One indexable page per service × language, plus area pages for the main served cities. Each
  targets ONE query cluster; titles carry the query in the language it's searched. Reciprocal
  hreflang between language versions.
- LocalBusiness (or the specific subtype) JSON-LD with `areaServed` and `sameAs` (Business Profile,
  social). Aggregate rating only if the reviews are shown on that page.
- Internal links from home and blog to service and area pages; blog posts that answer real queries
  seen in Search Console (prices, "how much does X cost", checklists).
- Site work is code: propose concrete page and title edits, and build them when the user asks.

## 9. Analytics funnel

Map the site's events in `growth/profile.md` (for example: form step, form opened, payment step,
purchase, `generate_lead`, chat started). Read them by `sessionMedium` and in **users**, not event
counts, since steps fire repeatedly. Record a baseline on the first run so later runs can say what
moved.

## 10. Regional rules

Check the rules that apply where the business operates and flag them when relevant:
- **Language laws.** Some regions require the local language to be at least as available as English
  in ads and on landing pages (Quebec's Charter of the French language / Bill 96, for example).
  Each language campaign should land on pages in that language.
- **Privacy and consent.** If the site sets ad cookies with no consent banner or Consent Mode in a
  region that requires consent (GDPR in the EU/UK, Quebec's Law 25, some US states), flag it as a
  compliance risk. Fixing it changes how much data Ads and GA4 see, so plan it; don't surprise.
- **Advertising claims.** "Best" or "#1" need proof under most consumer-protection law; plain facts
  like "insured" or "since <year>" are fine if true.
- **Seasonal peaks** for the business's service (spring cleaning, moving season, heating season,
  holidays). Plan budget and Posts ahead of them.

## 11. Setup gaps & how to fix them

| Gap | Fix |
|---|---|
| Search Console: no property for the site | search.google.com/search-console → add a **Domain** property (verify by DNS TXT), or have the owner add the user to the existing one. In the Google Cloud project used for sign-in, enable the **Google Search Console API**, then sign in again with the `webmasters.readonly` scope |
| Search Console: 403 "insufficient scopes" | The sign-in predates the scope. Re-run the Application Default Credentials login with `webmasters.readonly` added |
| Google Business Profile | The API needs an access application. Until then, the owner reports review count and rating each run, or Claude checks public signals |
| Google Ads / GA4 tools missing | Install Google's official MCP servers: github.com/googleads/google-ads-mcp and github.com/googleanalytics/google-analytics-mcp |
| TLS errors from scripts on this machine | Antivirus or corporate TLS inspection: point `REQUESTS_CA_BUNDLE` at its root certificate |

## 12. Sample-size rules

Most local accounts are small (a few hundred clicks a month). Before calling something a trend:
- A rate needs **≥100 clicks** (CTR or conversion rate) behind it; below that, say "too early".
- A keyword is "bad" only after **≥ 2 × the target cost per lead in spend, or ≥15 clicks**, with no lead.
- Week-over-week swings under ±20% on these volumes are noise.
- A recommendation's effect is judged after **≥14 days** live (Ads learning plus lag).
