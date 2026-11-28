# Growth profile — <business name>

Copy to `growth/profile.md` in the project and fill in. Keep `growth/` out of any public repo.

## The business
- What it sells: <services, typical ticket sizes>
- What a repeat customer is worth: <e.g. weekly service ≈ N × one visit>
- Areas served: <cities / neighbourhoods>
- Areas NOT served (used for negatives): <cities / neighbourhoods>
- Languages: <e.g. English + French>; which has most of the search volume: <…>
- Phone shown on the site: <…>

## How a lead arrives
- <booking form — N steps, ends in …>
- <call request / quote form / chat / phone>
- Which of these actually turns into customers: <…>

## Who does what (recommendation owners)
- Google Ads / GA4 changes: <name or role>
- Business Profile reviews, photos, posts: <name or role>
- Website code: Claude, when asked

## Ids
| What | Value |
|---|---|
| Site | <https://…> (language paths: <…>) |
| Google Ads account | <customer id> |
| Manager (login) account | <id, or none> |
| GA4 property | <property id> (stream <G-…>) |
| Ads tag | <AW-…> |
| Search Console property | <sc-domain:… or https://…/> |

## Analytics events (funnel order)
- <event name> — <what it means>
- `generate_lead` — <which lead types it covers>

## The business's own numbers (optional)
- Where they live: <CRM / booking tool / API>
- How to reach them: <endpoint or export; key read from env var <NAME>>

## Tracking chain
<ad click → cookie → form → forwarder → backend → lead. Note anything that rebuilds the request.>
