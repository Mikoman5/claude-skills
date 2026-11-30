#!/usr/bin/env python3
"""Job profitability from a spreadsheet of construction jobs (CSV).

Usage:
    python job_costs.py jobs.csv [more.csv ...] [--target-margin 20] [--json]

One row per job. Column names are matched loosely, in English or French (see ALIASES):
job, client, type, revenue (contract / billed), estimated cost, labour, materials, subs,
equipment, other, total cost, hours. Only a job name (or number), revenue and either a total
cost or cost parts are required. Amounts like "$1,234.56", "1 234,56 $" and "(500)" are read.

Standard library only.
"""
import argparse
import csv
import io
import json
import os
import re
import statistics
import sys
import unicodedata

ALIASES = {
    "job": ["job", "job name", "job #", "job number", "job no", "project", "project name", "name",
            "projet", "chantier", "nom", "no", "numero", "no de projet", "id"],
    "client": ["client", "customer", "owner", "client name", "nom du client"],
    "type": ["type", "job type", "category", "trade", "work type", "categorie", "type de travaux"],
    "revenue": ["revenue", "contract", "contract amount", "contract value", "price", "sale", "sales",
                "billed", "invoiced", "total billed", "amount", "revenu", "revenus", "contrat",
                "montant", "prix", "facture", "montant facture", "vente", "ventes"],
    "estimate": ["estimated cost", "estimate", "est cost", "budget", "budgeted cost",
                 "cout estime", "estimation", "estime"],
    "labour": ["labour", "labor", "labour cost", "labor cost", "wages", "payroll",
               "main d oeuvre", "main d'oeuvre", "main-d'oeuvre", "main-d oeuvre", "salaires"],
    "materials": ["materials", "material", "materials cost", "materiaux", "materiel"],
    "subs": ["subcontractors", "subcontractor", "subs", "sub", "sous-traitants", "sous traitants",
             "sous-traitance", "sous traitance"],
    "equipment": ["equipment", "rental", "rentals", "equipment rental", "equipement", "location"],
    "other": ["other", "other costs", "misc", "miscellaneous", "permits", "disposal", "autres",
              "autres couts", "divers"],
    "total_cost": ["total cost", "cost", "costs", "actual cost", "job cost", "total costs",
                   "cout total", "cout", "couts", "cout reel", "couts reels"],
    "hours": ["hours", "labour hours", "labor hours", "man hours", "heures", "heures travaillees"],
}
COST_PARTS = ["labour", "materials", "subs", "equipment", "other"]


def norm(s):
    s = (s or "").replace("œ", "oe").replace("Œ", "OE").replace("æ", "ae")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = s.lower().replace("_", " ").replace("’", "'")
    s = re.sub(r"[()$€£:]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def map_columns(header):
    """Return {field: column index}; exact alias matches first, then 'starts with'."""
    cols = [norm(h) for h in header]
    found = {}
    for exact in (True, False):
        for field, names in ALIASES.items():
            if field in found:
                continue
            for i, c in enumerate(cols):
                if i in found.values() or (not exact and ("code" in c or "date" in c)):
                    continue
                if any((c == n) if exact else (c.startswith(n + " ") or c == n) for n in names):
                    found[field] = i
                    break
    return found


def parse_amount(raw):
    """Parse money or numbers in North American and French formats. None if not a number."""
    if raw is None:
        return None
    s = str(raw).strip().replace(" ", " ").replace(" ", " ")
    if not s or s in {"-", "--"}:
        return None
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()").replace("$", "").replace("CAD", "").replace("USD", "").strip()
    if s.startswith("-"):
        neg, s = True, s[1:]
    if re.search(r"[A-Za-z]", s):
        return None
    s = s.replace(" ", "")
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".") if re.search(r",\d{1,2}$", s) else s.replace(",", "")
    try:
        v = float(s)
    except ValueError:
        return None
    return -v if neg else v


def read_rows(path):
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
        text = f.read()
    try:
        dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    rows = [r for r in csv.reader(io.StringIO(text), dialect) if any(c.strip() for c in r)]
    if not rows:
        return [], {}
    cols = map_columns(rows[0])
    return rows[1:], cols


def load(paths):
    jobs, notes = [], []
    for path in paths:
        rows, cols = read_rows(path)
        if "revenue" not in cols or ("total_cost" not in cols and not any(p in cols for p in COST_PARTS)):
            notes.append(f"{path}: couldn't find a revenue column and a cost column; "
                         f"columns seen were matched as {sorted(cols)}")
            continue
        for n, r in enumerate(rows, start=2):
            get = lambda k: r[cols[k]] if k in cols and cols[k] < len(r) else None
            rev = parse_amount(get("revenue"))
            parts = {p: parse_amount(get(p)) for p in COST_PARTS if p in cols}
            total = parse_amount(get("total_cost")) if "total_cost" in cols else None
            part_sum = sum(v for v in parts.values() if v is not None) if parts else None
            cost = total if total is not None else part_sum
            if rev is None or cost is None:
                notes.append(f"{os.path.basename(path)} line {n}: skipped (no revenue or cost)")
                continue
            if total is not None and part_sum and abs(total - part_sum) > max(1.0, 0.02 * total):
                notes.append(f"{os.path.basename(path)} line {n}: total cost {total:,.0f} differs from the sum of parts "
                             f"{part_sum:,.0f}; used the total")
            name = (get("job") or "").strip() or f"line {n}"
            if rev <= 0:
                notes.append(f"{os.path.basename(path)} line {n} ({name}): revenue is zero or negative (a credit?); margin not calculated")
            jobs.append({
                "job": name,
                "client": (get("client") or "").strip(),
                "type": (get("type") or "").strip(),
                "revenue": rev,
                "cost": cost,
                "estimate": parse_amount(get("estimate")),
                "hours": parse_amount(get("hours")),
                **{p: v for p, v in parts.items()},
            })
    return jobs, notes


def pct(a, b):
    return (a / b * 100) if b else None


def summarise(jobs, target):
    for j in jobs:
        j["profit"] = j["revenue"] - j["cost"]
        j["margin"] = pct(j["profit"], j["revenue"]) if j["revenue"] > 0 else None
        j["overrun"] = pct(j["cost"] - j["estimate"], j["estimate"]) if j.get("estimate") else None
        j["profit_per_hour"] = j["profit"] / j["hours"] if j.get("hours") else None

    def group(key):
        out = {}
        for j in jobs:
            k = j[key] or "(blank)"
            g = out.setdefault(k, {"jobs": 0, "revenue": 0.0, "profit": 0.0})
            g["jobs"] += 1
            g["revenue"] += j["revenue"]
            g["profit"] += j["profit"]
        for g in out.values():
            g["margin"] = pct(g["profit"], g["revenue"])
        return dict(sorted(out.items(), key=lambda kv: (kv[1]["margin"] is None, kv[1]["margin"])))

    rev = sum(j["revenue"] for j in jobs)
    profit = sum(j["profit"] for j in jobs)
    result = {
        "jobs": len(jobs),
        "revenue": rev,
        "cost": rev - profit,
        "profit": profit,
        "margin": pct(profit, rev),
        "target_margin": target,
        "losing": [j["job"] for j in jobs if j["profit"] < 0],
        "below_target": [j["job"] for j in jobs if j["margin"] is not None and 0 <= j["margin"] < target],
        "by_type": group("type") if any(j["type"] for j in jobs) else {},
        "by_client": group("client") if any(j["client"] for j in jobs) else {},
        "per_job": sorted(jobs, key=lambda j: (j["margin"] is None, j["margin"])),
    }
    # Cost mix, when parts are present
    mix = {p: sum(j.get(p) or 0 for j in jobs) for p in COST_PARTS if any(p in j for j in jobs)}
    if mix:
        result["cost_mix_pct"] = {p: pct(v, result["cost"]) for p, v in mix.items()}
    # Estimating accuracy
    over = [j["overrun"] for j in jobs if j["overrun"] is not None]
    if over:
        result["estimate_vs_actual"] = {
            "jobs_with_estimate": len(over),
            "average_overrun_pct": statistics.mean(over),
            "median_overrun_pct": statistics.median(over),
            "over_by_10pct_or_more": [j["job"] for j in jobs if j["overrun"] is not None and j["overrun"] >= 10],
        }
    # Small vs large jobs (thirds by revenue)
    if len(jobs) >= 6:
        by_rev = sorted(jobs, key=lambda j: j["revenue"])
        third = len(by_rev) // 3
        buckets = {"smallest third": by_rev[:third], "middle third": by_rev[third:-third],
                   "largest third": by_rev[-third:]}
        result["by_size"] = {
            k: {"jobs": len(v), "revenue_range": [v[0]["revenue"], v[-1]["revenue"]],
                "margin": pct(sum(j["profit"] for j in v), sum(j["revenue"] for j in v))}
            for k, v in buckets.items()
        }
    hrs = [j for j in jobs if j.get("hours")]
    if hrs:
        result["profit_per_labour_hour"] = sum(j["profit"] for j in hrs) / sum(j["hours"] for j in hrs)
    return result


def money(v):
    return "" if v is None else f"{v:,.0f}"


def p(v):
    return "" if v is None else f"{v:.1f}%"


def report(r, notes):
    lines = [f"JOBS: {r['jobs']}   REVENUE: {money(r['revenue'])}   COST: {money(r['cost'])}   "
             f"GROSS PROFIT: {money(r['profit'])}   MARGIN: {p(r['margin'])} (target {r['target_margin']:.0f}%)"]
    if r["losing"]:
        lines.append(f"\nLOSING MONEY ({len(r['losing'])}): " + ", ".join(r["losing"]))
    if r["below_target"]:
        lines.append(f"BELOW TARGET ({len(r['below_target'])}): " + ", ".join(r["below_target"]))
    lines.append("\nPER JOB (worst margin first)")
    lines.append(f"{'job':<28}{'client':<18}{'type':<14}{'revenue':>11}{'cost':>11}{'profit':>11}{'margin':>9}{'vs est':>9}")
    for j in r["per_job"]:
        lines.append(f"{j['job'][:27]:<28}{j['client'][:17]:<18}{j['type'][:13]:<14}{money(j['revenue']):>11}"
                     f"{money(j['cost']):>11}{money(j['profit']):>11}{p(j['margin']):>9}{p(j['overrun']):>9}")
    for title, key in (("BY TYPE", "by_type"), ("BY CLIENT", "by_client")):
        if r[key]:
            lines.append(f"\n{title} (worst margin first)")
            for k, g in r[key].items():
                lines.append(f"  {k[:30]:<32}{g['jobs']:>4} jobs{money(g['revenue']):>12}{money(g['profit']):>12}{p(g['margin']):>9}")
    if "by_size" in r:
        lines.append("\nBY JOB SIZE")
        for k, g in r["by_size"].items():
            lo, hi = g["revenue_range"]
            lines.append(f"  {k:<16}{g['jobs']:>4} jobs  {money(lo)} to {money(hi)}   margin {p(g['margin'])}")
    if "cost_mix_pct" in r:
        lines.append("\nCOST MIX: " + ", ".join(f"{k} {p(v)}" for k, v in r["cost_mix_pct"].items()))
    if "estimate_vs_actual" in r:
        e = r["estimate_vs_actual"]
        lines.append(f"\nESTIMATE VS ACTUAL ({e['jobs_with_estimate']} jobs): average {p(e['average_overrun_pct'])}, "
                     f"median {p(e['median_overrun_pct'])} (positive = cost more than estimated)")
        if e["over_by_10pct_or_more"]:
            lines.append("  10%+ over: " + ", ".join(e["over_by_10pct_or_more"]))
    if "profit_per_labour_hour" in r:
        lines.append(f"\nGROSS PROFIT PER LABOUR HOUR: {r['profit_per_labour_hour']:,.2f}")
    if notes:
        lines.append("\nNOTES:\n  " + "\n  ".join(notes))
    return "\n".join(lines)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--target-margin", type=float, default=20.0, help="target gross margin %% (default 20)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    jobs, notes = load(a.files)
    if not jobs:
        print("No jobs could be read.\n" + "\n".join(notes))
        sys.exit(1)
    r = summarise(jobs, a.target_margin)
    if a.json:
        print(json.dumps({"result": r, "notes": notes}, indent=2, default=str))
    else:
        print(report(r, notes))


if __name__ == "__main__":
    main()
