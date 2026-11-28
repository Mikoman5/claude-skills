"""READ-ONLY Google Search Console pull for the google-growth-review skill.

Uses Google Application Default Credentials (GOOGLE_APPLICATION_CREDENTIALS, or the file written by
`gcloud auth application-default login --scopes=...,https://www.googleapis.com/auth/webmasters.readonly`)
and prints one JSON document: totals for this window and the one before it, top queries, top pages,
devices, and the position of every target keyword.

  pip install google-auth requests
  python gsc.py --site "sc-domain:example.com" --targets growth/target_keywords.txt > gsc.json

Without --site it uses the only verified property the account can see, or exits 2 listing them.
Behind antivirus or corporate TLS inspection, set REQUESTS_CA_BUNDLE to its root certificate.
Search Console data lags ~3 days, so the window ends 3 days ago.
"""
import argparse
import json
import sys
from datetime import date, timedelta
from urllib.parse import quote

import google.auth
from google.auth.transport.requests import AuthorizedSession

API = "https://www.googleapis.com/webmasters/v3"
SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"


def pick_site(session, wanted):
    r = session.get(f"{API}/sites")
    if r.status_code != 200:   # missing scope / API not enabled — say so, don't pretend "no property"
        print(json.dumps({"error": "search_console_api", "status": r.status_code, "detail": r.text[:400]}))
        sys.exit(3)
    sites = r.json().get("siteEntry", [])
    urls = [s["siteUrl"] for s in sites if s.get("permissionLevel") != "siteUnverifiedUser"]
    if wanted:
        return (wanted if wanted in urls else None), urls
    return (urls[0] if len(urls) == 1 else None), urls


def query(session, site, start, end, dims=None, limit=1000, filters=None):
    body = {"startDate": start.isoformat(), "endDate": end.isoformat(), "rowLimit": limit}
    if dims:
        body["dimensions"] = dims
    if filters:
        body["dimensionFilterGroups"] = [{"filters": filters}]
    r = session.post(f"{API}/sites/{quote(site, safe='')}/searchAnalytics/query", json=body)
    if r.status_code != 200:
        raise SystemExit(f"Search Console error {r.status_code}: {r.text[:400]}")
    return r.json().get("rows", [])


def row(r, dims):
    out = {d: r["keys"][i] for i, d in enumerate(dims)} if dims else {}
    out.update(clicks=r["clicks"], impressions=r["impressions"],
               ctr=round(r["ctr"], 4), position=round(r["position"], 1))
    return out


def totals(session, site, start, end):
    rows = query(session, site, start, end)
    return row(rows[0], None) if rows else {"clicks": 0, "impressions": 0, "ctr": 0, "position": None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--site", default=None, help="Search Console property, e.g. sc-domain:example.com")
    ap.add_argument("--targets", default=None, help="file with one target keyword per line")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")   # non-English queries; the Windows console defaults to cp1252

    creds, _ = google.auth.default(scopes=[SCOPE])
    s = AuthorizedSession(creds)
    site, available = pick_site(s, a.site)
    if not site:
        print(json.dumps({"error": "no_property", "wanted": a.site, "available_properties": available}))
        sys.exit(2)

    end = date.today() - timedelta(days=3)
    start = end - timedelta(days=a.days - 1)
    prev_end = start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=a.days - 1)

    queries = [row(r, ["query"]) for r in query(s, site, start, end, ["query"], 1000)]
    out = {
        "site": site,
        "window": {"start": start.isoformat(), "end": end.isoformat()},
        "totals": totals(s, site, start, end),
        "previous_window": {"start": prev_start.isoformat(), "end": prev_end.isoformat(),
                            "totals": totals(s, site, prev_start, prev_end)},
        "top_queries": sorted(queries, key=lambda q: -q["impressions"])[:60],
        "top_pages": [row(r, ["page"]) for r in query(s, site, start, end, ["page"], 50)],
        "devices": [row(r, ["device"]) for r in query(s, site, start, end, ["device"], 10)],
    }

    if a.targets:
        with open(a.targets, encoding="utf-8") as f:
            targets = [t.strip() for t in f if t.strip() and not t.startswith("#")]
        by_q = {q["query"].lower(): q for q in queries}
        # Exact query match first; otherwise the best-ranked query that CONTAINS the target, so
        # "house cleaning boston" still finds "house cleaning boston prices".
        tracked = {}
        for t in targets:
            hit = by_q.get(t.lower())
            if not hit:
                close = [q for q in queries if t.lower() in q["query"].lower()]
                hit = min(close, key=lambda q: q["position"]) if close else None
                if hit:
                    hit = {**hit, "matched": hit["query"]}
            tracked[t] = hit   # None = Google did not show the site for it at all this window
        out["target_keywords"] = tracked

    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
