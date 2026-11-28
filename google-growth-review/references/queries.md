# The fixed data pull

Same pulls every run, same windows, so two runs can be compared. Run independent pulls in parallel.
If a pull fails, record it under `gaps` in the snapshot and keep going: a partial report beats no
report.

**Window:** the last 28 complete days (`start` = today − 28, `end` = yesterday), in the business's
time zone. Search Console ends 3 days ago (its data lags). Also note the previous run's window from
its snapshot so the report can say what changed *between* runs, not just within one.

All ids (Ads customer id, manager id, GA4 property, tag ids, site URL, Search Console property) come
from `growth/profile.md`. Never hardcode them here.

## A. Google Ads (Google's Ads MCP server, `search` with GAQL, customer id from the profile)

Look up a resource's fields with the server's metadata tool before adding a field you haven't used.
Never guess field names. If the account is reached through a manager account, pass its id as the
login customer id.

1. **Campaigns**: `campaign`: name, status, bidding_strategy_type, campaign_budget.amount_micros,
   metrics.cost_micros, clicks, impressions, ctr, average_cpc, conversions, conversions_value,
   all_conversions, search_impression_share, search_budget_lost_impression_share,
   search_rank_lost_impression_share, search_top_impression_share, search_absolute_top_impression_share.
2. **Conversions by action**: `campaign` with segments.conversion_action_name: all_conversions,
   all_conversions_value, conversions. Separates real leads from step signals.
3. **Conversion setup**: `conversion_action`: name, status, type, category, primary_for_goal,
   counting_type, include_in_conversions_metric. Compare with playbook §4.
4. **Search terms**: `search_term_view`: search_term, campaign.name, cost, clicks, impressions,
   conversions; `metrics.clicks > 0`, order by cost desc, limit 60. Then a second pass for terms with
   impressions but 0 clicks and `impressions > 20` (missed demand or a bad ad match).
5. **Keywords**: `keyword_view`: keyword text, match_type, status, quality_score,
   post_click_quality_score, creative_quality_score, search_predicted_ctr, cost, clicks,
   impressions, conversions. Order by cost desc.
6. **Landing pages**: `landing_page_view`: unexpanded_final_url, cost, clicks, conversions.
7. **Device**: `campaign` segmented by segments.device.
8. **What changed in the account since the last run**: `change_event` (LIMIT ≤ 10000, date filter
   on change_event.change_date_time ≥ last run date): change_date_time, user_email,
   change_resource_type, resource_change_operation, changed_fields. This is how you verify whether
   last run's Ads recommendations were applied. Don't ask; look. Don't copy the emails into the
   report; say "changed in the Ads UI on <date>".
9. **Negatives**: `campaign_criterion` with campaign_criterion.negative = TRUE (keyword text, match
   type) and `shared_criterion` for shared negative lists.
10. **Google's own suggestions**: `recommendation`: type, campaign. Report them, but judge them
    against the playbook and `decisions.md`.

Money comes in micros: divide by 1,000,000. Use the account's currency.

## B. Google Analytics 4 (Google's Analytics MCP server, property id from the profile)

1. **Traffic by source**: run_report, dimensions sessionSourceMedium; metrics sessions,
   engagedSessions, keyEvents, totalUsers. Top 15.
2. **Funnel events by medium**: dimensions eventName, sessionMedium; metrics eventCount, totalUsers;
   filter eventName in the funnel events listed in the profile. Use totalUsers, not eventCount
   (steps fire repeatedly).
3. **Form step drop-off** (if the site sends a step parameter as a custom dimension): dimensions
   `customEvent:<step param>`, sessionMedium; metric totalUsers. Report "not collected yet" for dates
   before the custom dimension was created.
4. **Landing pages for paid**: dimensions landingPagePlusQueryString (strip the query),
   sessionMedium = cpc; metrics sessions, engagedSessions, keyEvents.
5. **AI assistants**: any source containing chatgpt / perplexity / gemini / copilot / claude:
   sessions and `generate_lead` users.

## C. Search Console (script)

```bash
python "<this skill>/scripts/gsc.py" --site "<property from the profile>" \
  --targets growth/target_keywords.txt > "<scratch dir>/gsc.json"
```

Needs Google Application Default Credentials with the `webmasters.readonly` scope, and the
`google-auth` and `requests` packages. Exit code 3 `search_console_api`: a 403 "insufficient
scopes" means the sign-in predates the scope; a 403 "API not enabled" means enable the Google Search
Console API in the Cloud project. Exit code 2 `no_property`: the signed-in account can't see a
property for the site. Report either as a gap with the fix in playbook §11.

## D. The business's own numbers (optional, the truth about leads and money)

If the business has a CRM, booking system or backend, pull for the same window: leads by source
(paid vs free), how many became customers, cost per lead and per customer, online bookings, and
leads that carry a `gclid`. The profile says where these live and how to reach them. Read any API
key from an environment variable or the project's secret store; never paste it into a report,
snapshot or this skill.

This is the number that matters most. Google's conversion count is a proxy; this is the business.
Parse JSON as UTF-8 (non-English text breaks other default encodings).

## E. The site itself (quick, read-only)

- Fetch the home page in each language: the Ads and GA4 tags from the profile are present;
  `<title>`, meta description, hreflang pair, LocalBusiness JSON-LD.
- `/sitemap.xml` and `/robots.txt` return 200.
- Only when attribution looks broken: load `/?gclid=TEST…` in a headless browser and check that the
  `_gcl_aw` cookie is set and the form sends the click id through to the stored lead.
