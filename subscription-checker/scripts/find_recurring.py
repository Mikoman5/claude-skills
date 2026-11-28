"""Find subscriptions and other repeat charges in bank or credit card CSV exports.

  python find_recurring.py statement.csv [more.csv ...] [--json]

Standard library only. Works out the date, description and amount columns by itself (with or
without a header row, one amount column or separate debit/credit columns, "12,99" or "12.99",
day/month or month/day dates), keeps only money going out, groups charges by merchant, and prints:
the repeat charges with how often they come and what they cost per year, price increases,
possible double charges, and repeat charges that seem to have stopped.

It's a first pass. Check the result against the statement.
"""
import csv
import io
import json
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime

DATE_FORMATS = ["%Y-%m-%d", "%Y/%m/%d", "%Y%m%d", "%m/%d/%Y", "%d/%m/%Y", "%m-%d-%Y", "%d-%m-%Y",
                "%d.%m.%Y", "%m/%d/%y", "%d/%m/%y", "%d %b %Y", "%b %d, %Y", "%b %d %Y", "%d-%b-%Y"]
OUT_WORDS = ("debit", "débit", "withdrawal", "retrait", "paid out", "money out", "charge")
IN_WORDS = ("credit", "crédit", "deposit", "dépôt", "depot", "paid in", "money in")
AMOUNT_WORDS = ("amount", "montant")
SKIP_WORDS = ("balance", "solde")
DESC_WORDS = ("description", "merchant", "payee", "details", "name", "commerçant", "libellé", "memo")
CADENCES = [  # name, min days, max days, times per year, minimum charges
    ("weekly", 6, 8, 52, 3), ("every 2 weeks", 13, 16, 26, 3), ("monthly", 26, 35, 12, 2),
    ("every 2 months", 55, 66, 6, 2), ("quarterly", 85, 97, 4, 2), ("twice a year", 170, 195, 2, 2),
    ("yearly", 350, 380, 1, 2),
]
PREFIXES = re.compile(r"^(POS|PURCHASE|ACHAT|DEBIT CARD PURCHASE|PRE-?AUTHORI[SZ]ED( DEBIT)?|PAP|PREAUTH|"
                      r"RECURRING|PAIEMENT|PAYMENT TO|TST\*|SP|CHECKCARD|VISA DEBIT)\s+", re.I)


def parse_amount(text):
    s = (text or "").strip().replace(" ", " ")
    if not s:
        return None
    neg = s.startswith("(") and s.endswith(")") or s.endswith("-") or s.startswith("-")
    s = re.sub(r"\b(CAD|USD|EUR|GBP)\b|[$€£()+\-]", "", s, flags=re.I).strip()
    if not re.fullmatch(r"[\d][\d,.\s]*", s):       # anything else (letters, phone-like text) isn't an amount
        return None
    if re.fullmatch(r"\d{1,3}([ .]\d{3})*,\d{1,2}|\d+,\d{1,2}", s):      # 1 234,56 / 1.234,56 / 12,99
        s = s.replace(" ", "").replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "").replace(" ", "")
    try:
        v = float(s)
    except ValueError:
        return None
    return -v if neg else v


def pick_date_format(values):
    best, best_n = None, 0
    for fmt in DATE_FORMATS:
        n = 0
        for v in values:
            try:
                datetime.strptime(v.strip(), fmt)
                n += 1
            except ValueError:
                pass
        if n > best_n:
            best, best_n = fmt, n
    return best, best_n


def read_rows(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    try:
        dialect = csv.Sniffer().sniff(text[:5000], delimiters=",;\t|")
    except csv.Error:
        dialect = csv.excel
    rows = [r for r in csv.reader(io.StringIO(text), dialect) if any(c.strip() for c in r)]
    width = max(len(r) for r in rows)
    return [r + [""] * (width - len(r)) for r in rows]


def find_columns(rows):
    """Returns (data rows, date col, date format, desc col, out col, in col, single amount col)."""
    first = [c.strip().lower() for c in rows[0]]
    has_header = not any(pick_date_format([c])[1] for c in rows[0])   # a header row holds no date
    data = rows[1:] if has_header else rows
    cols = list(zip(*data))

    date_scores = [(pick_date_format(c), i) for i, c in enumerate(cols)]
    (date_fmt, _), date_col = max(date_scores, key=lambda x: x[0][1])

    def head(i):
        return first[i] if has_header else ""

    amount_cols = [i for i, c in enumerate(cols) if i != date_col and not any(w in head(i) for w in SKIP_WORDS)
                   and sum(parse_amount(v) is not None for v in c if v.strip()) >= 0.8 * max(1, sum(bool(v.strip()) for v in c))
                   and sum(bool(v.strip()) for v in c) > 0]
    text_cols = [i for i in range(len(cols)) if i != date_col and i not in amount_cols]
    desc_col = next((i for i in text_cols if any(w in head(i) for w in DESC_WORDS)), None)
    if desc_col is None and text_cols:
        desc_col = max(text_cols, key=lambda i: len(set(cols[i])) + sum(len(v) for v in cols[i]) / max(1, len(cols[i])))

    out_col = next((i for i in amount_cols if any(w in head(i) for w in OUT_WORDS)), None)
    in_col = next((i for i in amount_cols if any(w in head(i) for w in IN_WORDS)), None)
    single = next((i for i in amount_cols if any(w in head(i) for w in AMOUNT_WORDS)), None)
    if out_col is None and single is None and amount_cols:
        sparse = [i for i in amount_cols if any(not v.strip() for v in cols[i])]
        if len(sparse) >= 2:                      # no header, debit then credit (then balance)
            out_col, in_col = sparse[0], sparse[1]
        else:
            single = amount_cols[0]
    return data, date_col, date_fmt, desc_col, out_col, in_col, single


def charges_from(path):
    rows = read_rows(path)
    data, dc, fmt, desc, out_col, in_col, single = find_columns(rows)
    found = []
    for r in data:
        try:
            d = datetime.strptime(r[dc].strip(), fmt).date()
        except (ValueError, TypeError):
            continue
        found.append((d, r[desc] if desc is not None else "", r))
    out = []
    if single is not None:
        vals = [parse_amount(r[single]) for _, _, r in found]
        neg = sum(1 for v in vals if v is not None and v < 0)
        pos = sum(1 for v in vals if v is not None and v > 0)
        spend_is_negative = neg >= pos                  # bank accounts: spending negative; cards: positive
        for (d, text, _), v in zip(found, vals):
            if v is None or v == 0:
                continue
            if (v < 0) == spend_is_negative:
                out.append((d, text.strip(), round(abs(v), 2)))
    elif out_col is not None:
        for d, text, r in found:
            v = parse_amount(r[out_col])
            if v:
                out.append((d, text.strip(), round(abs(v), 2)))
    return out


def merchant(text):
    s = re.sub(r"\s+", " ", text.upper()).strip()
    for _ in range(2):
        s = PREFIXES.sub("", s)
    via = ""
    m = re.match(r"^(PAYPAL|SQ|SQUARE|GOOGLE|APPLE\.COM/BILL|PP)\s*\*\s*(.+)$", s)
    if m:
        via, s = m.group(1), m.group(2)
    s = s.split("*")[0]
    tokens = [t for t in re.split(r"[\s#]+", s) if t and not re.search(r"\d", t)]
    while len(tokens) > 1 and re.fullmatch(r"[A-Z]{2}", tokens[-1]):   # trailing province/state/country
        tokens.pop()
    name = " ".join(tokens[:3]).strip(" -.,") or s[:20]
    return f"{name} (via {via.title()})" if via and via not in ("SQ", "SQUARE") else name


def cadence(dates):
    gaps = [(b - a).days for a, b in zip(dates, dates[1:])]
    if not gaps:
        return None
    med = statistics.median(gaps)
    for name, lo, hi, per_year, min_n in CADENCES:
        if lo <= med <= hi and len(dates) >= min_n:
            regular = sum(lo - 3 <= g <= hi + 3 for g in gaps) / len(gaps)
            if regular >= 0.6:
                return name, per_year, med
    return None


def steady(amounts):
    med = statistics.median(amounts)
    return med > 0 and statistics.median(abs(a - med) for a in amounts) / med <= 0.25


def analyse(charges):
    end = max(d for d, _, _ in charges)
    start = min(d for d, _, _ in charges)
    groups = defaultdict(list)
    for d, text, amt in charges:
        groups[merchant(text)].append((d, amt, text))

    found, varying = [], []

    def consider(name, items):
        items.sort()
        dates = [d for d, _, _ in items]
        c = cadence(dates)
        if not c:
            return False
        amounts = [a for _, a, _ in items]
        entry = {"merchant": name, "how_often": c[0], "times": len(items), "first": str(dates[0]),
                 "last": str(dates[-1]), "latest_amount": amounts[-1], "per_year": round(amounts[-1] * c[1], 2),
                 "example": items[-1][2]}
        if (end - dates[-1]).days > 1.5 * c[2] + 5:
            entry["note"] = "may have stopped"
        if steady(amounts):
            if amounts[-1] - amounts[0] >= max(0.5, 0.01 * amounts[0]):
                changed = next(d for d, a, _ in items if a == amounts[-1])
                entry["price_change"] = f"{amounts[0]:.2f} -> {amounts[-1]:.2f} from {changed}"
            found.append(entry)
        else:
            varying.append(entry)
        return True

    for name, items in groups.items():
        if consider(name, list(items)):
            continue
        by_amount = defaultdict(list)                    # several plans under one name (APPLE.COM/BILL)
        for it in items:
            by_amount[it[1]].append(it)
        for amt, sub in by_amount.items():
            if len(sub) >= 2:
                consider(f"{name} ({amt:.2f})", sub)

    doubles = []
    for name, items in groups.items():
        items.sort()
        for (d1, a1, _), (d2, a2, _) in zip(items, items[1:]):
            if a1 == a2 and (d2 - d1).days <= 1:
                doubles.append({"merchant": name, "amount": a1, "dates": f"{d1} / {d2}"})

    found.sort(key=lambda e: -e["per_year"])
    varying.sort(key=lambda e: -e["per_year"])
    return {"period": f"{start} to {end}", "days": (end - start).days + 1, "recurring": found,
            "regular_varying": varying, "possible_double_charges": doubles}


def money(v):
    return f"{v:,.2f}"


def print_report(r):
    print(f"# Repeat charges ({r['period']}, {r['days']} days of data)\n")
    if r["days"] < 300:
        print("Less than a year of data, so some yearly charges can't show up yet.\n")
    active = [e for e in r["recurring"] if e.get("note") != "may have stopped"]
    print("| Merchant | How often | Latest amount | Per year | Notes |\n|---|---|---|---|---|")
    for e in r["recurring"]:
        notes = "; ".join(x for x in (e.get("price_change") and f"price up {e['price_change']}", e.get("note")) if x)
        print(f"| {e['merchant']} | {e['how_often']} ({e['times']}x) | {money(e['latest_amount'])} | "
              f"{money(e['per_year'])} | {notes} |")
    print(f"\n**Total per year (still active): {money(sum(e['per_year'] for e in active))}**")
    if r["regular_varying"]:
        print("\n## Regular bills with changing amounts (utilities, phone, insurance?)\n")
        print("| Merchant | How often | Latest amount | Per year (estimate) |\n|---|---|---|---|")
        for e in r["regular_varying"]:
            print(f"| {e['merchant']} | {e['how_often']} ({e['times']}x) | {money(e['latest_amount'])} | {money(e['per_year'])} |")
    if r["possible_double_charges"]:
        print("\n## Possible double charges\n")
        for d in r["possible_double_charges"]:
            print(f"- {d['merchant']}: {money(d['amount'])} on {d['dates']}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    charges = []
    for path in args:
        got = charges_from(path)
        if not got:
            print(f"Couldn't read charges from {path}: check it's a transaction CSV.", file=sys.stderr)
        charges += got
    if not charges:
        raise SystemExit(1)
    result = analyse(charges)
    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        print_report(result)


if __name__ == "__main__":
    main()
