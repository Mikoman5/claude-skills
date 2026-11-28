"""Compare two google-growth-review snapshots and print a markdown delta table + the open recommendations.

  python compare.py growth/runs/<prev>.json growth/runs/<new>.json

With one argument (first run) it just lists the KPIs. Numbers live under "kpis" (any depth);
target keyword positions under "target_keywords". Lower is better for position, cost-per-*
and bounce; everything else higher is better.
"""
import json
import sys

LOWER_IS_BETTER = ("position", "cpc", "cost_per", "cpl", "bounce", "lost_is", "spend")
FLAG = 0.20   # ±20% is worth a sentence in the report


def flatten(d, prefix=""):
    out = {}
    for k, v in (d or {}).items():
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            out.update(flatten(v, key))
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out[key] = v
    return out


def fmt(v):
    if v is None:
        return "—"
    return f"{v:,.2f}" if isinstance(v, float) and not v.is_integer() else f"{v:,.0f}"


def verdict(key, prev, now):
    if prev in (None, 0) or now is None:
        return ""
    change = (now - prev) / abs(prev)
    if abs(change) < FLAG:
        return ""
    better = (change < 0) if any(t in key for t in LOWER_IS_BETTER) else (change > 0)
    return "better" if better else "WORSE"


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")   # non-English keywords; the Windows console defaults to cp1252
    new = json.load(open(sys.argv[-1], encoding="utf-8"))
    prev = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) == 3 else {}

    a, b = flatten(prev.get("kpis")), flatten(new.get("kpis"))
    print(f"## KPI changes ({prev.get('run_date', 'first run')} → {new.get('run_date')})\n")
    print("| Metric | Last run | This run | Change | |\n|---|---|---|---|---|")
    for k in sorted(set(a) | set(b)):
        p, n = a.get(k), b.get(k)
        ch = f"{(n - p) / abs(p):+.0%}" if p not in (None, 0) and n is not None else ""
        print(f"| {k} | {fmt(p)} | {fmt(n)} | {ch} | {verdict(k, p, n)} |")

    pt, nt = prev.get("target_keywords") or {}, new.get("target_keywords") or {}
    if pt or nt:
        print("\n## Target keyword positions (Search Console, lower = higher on the page)\n")
        print("| Keyword | Last run | This run | |\n|---|---|---|---|")
        for k in sorted(set(pt) | set(nt)):
            p, n = pt.get(k), nt.get(k)
            moved = ""
            if p is not None and n is not None:
                moved = "up" if n < p - 0.5 else "DOWN" if n > p + 0.5 else ""
            elif p is None and n is not None:
                moved = "new"
            elif p is not None and n is None:
                moved = "LOST"
            print(f"| {k} | {fmt(p)} | {fmt(n)} | {moved} |")

    recs = [r for r in prev.get("recommendations", []) if r.get("status") not in ("verified", "dropped")]
    if recs:
        print("\n## Recommendations from last run to check\n")
        for r in recs:
            print(f"- **{r.get('id')}** [{r.get('status')}] {r.get('title')} — check: {r.get('check')}")


if __name__ == "__main__":
    main()
