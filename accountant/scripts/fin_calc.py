#!/usr/bin/env python3
"""Finance calculator: loans and mortgages, NPV and IRR, savings growth, break-even, markup vs margin.

Usage:
  python fin_calc.py amort PRINCIPAL RATE_PCT YEARS [--per-year 12] [--canadian] [--extra 0] [--schedule]
  python fin_calc.py npv RATE_PCT CF0 CF1 CF2 ...        (CF0 is usually negative: the investment)
  python fin_calc.py irr CF0 CF1 CF2 ...
  python fin_calc.py grow START RATE_PCT YEARS [--contribution 0] [--per-year 12]
  python fin_calc.py breakeven FIXED_COSTS PRICE VARIABLE_COST_PER_UNIT
  python fin_calc.py margin --markup PCT   |   python fin_calc.py margin --margin PCT

--canadian: Canadian fixed-rate mortgages quote an annual rate compounded semi-annually (Interest
Act); most other loans compound with each payment. Standard library only.
"""
import argparse
import sys


def periodic_rate(annual_pct, per_year, canadian=False):
    r = annual_pct / 100
    if canadian:
        return (1 + r / 2) ** (2 / per_year) - 1
    return r / per_year


def payment(principal, rate, n):
    if rate == 0:
        return principal / n
    return principal * rate / (1 - (1 + rate) ** -n)


def amort(a):
    n = int(round(a.years * a.per_year))
    i = periodic_rate(a.rate, a.per_year, a.canadian)
    pmt = payment(a.principal, i, n)
    bal, total_int, k = a.principal, 0.0, 0
    years = {}
    rows = []
    while bal > 0.005 and k < n * 2:
        k += 1
        interest = bal * i
        principal_paid = min(pmt + a.extra - interest, bal)
        if principal_paid <= 0:
            print("The payment doesn't cover the interest: the balance would never fall.")
            return
        bal -= principal_paid
        total_int += interest
        y = (k - 1) // a.per_year + 1
        yr = years.setdefault(y, [0.0, 0.0, 0.0])
        yr[0] += interest
        yr[1] += principal_paid
        yr[2] = bal
        rows.append((k, interest, principal_paid, bal))
    print(f"Loan {a.principal:,.2f} at {a.rate}% "
          f"({'compounded semi-annually, Canadian mortgage' if a.canadian else 'compounded each payment'}), "
          f"{a.years:g} years, {a.per_year} payments a year")
    print(f"Payment: {pmt:,.2f}" + (f" + extra {a.extra:,.2f} = {pmt + a.extra:,.2f}" if a.extra else ""))
    print(f"Paid off after {k} payments ({k / a.per_year:.1f} years); total interest {total_int:,.2f}; "
          f"total paid {a.principal + total_int:,.2f}")
    print(f"Effective annual rate: {((1 + i) ** a.per_year - 1) * 100:.3f}%")
    print("\nYear  interest      principal     balance")
    for y, (ii, pp, bb) in years.items():
        print(f"{y:>4}  {ii:>12,.2f}  {pp:>12,.2f}  {bb:>12,.2f}")
    if a.schedule:
        print("\nPayment  interest    principal   balance")
        for k_, ii, pp, bb in rows:
            print(f"{k_:>7}  {ii:>10,.2f}  {pp:>10,.2f}  {bb:>12,.2f}")


def npv(rate_pct, flows):
    r = rate_pct / 100
    return sum(cf / (1 + r) ** t for t, cf in enumerate(flows))


def irr(flows):
    if not (any(f < 0 for f in flows) and any(f > 0 for f in flows)):
        return None
    lo, hi = -0.9999, 10.0
    f_lo, f_hi = npv(lo * 100, flows), npv(hi * 100, flows)
    if f_lo * f_hi > 0:
        return None
    for _ in range(300):
        mid = (lo + hi) / 2
        f_mid = npv(mid * 100, flows)
        if abs(f_mid) < 1e-9:
            break
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return mid * 100


def grow(a):
    i = a.rate / 100 / a.per_year
    n = int(round(a.years * a.per_year))
    fv_start = a.start * (1 + i) ** n
    fv_contrib = a.contribution * (((1 + i) ** n - 1) / i) if i else a.contribution * n
    total_in = a.start + a.contribution * n
    fv = fv_start + fv_contrib
    print(f"Start {a.start:,.2f}, {a.rate}% a year compounded {a.per_year}x, {a.years:g} years, "
          f"contribution {a.contribution:,.2f} per period (end of period)")
    print(f"Future value: {fv:,.2f}  (put in {total_in:,.2f}, growth {fv - total_in:,.2f})")
    print("Before tax, fees and inflation. Rule of 72: money doubles in about "
          f"{72 / a.rate:.1f} years at {a.rate}%." if a.rate else "")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("amort")
    p.add_argument("principal", type=float); p.add_argument("rate", type=float); p.add_argument("years", type=float)
    p.add_argument("--per-year", type=int, default=12); p.add_argument("--canadian", action="store_true")
    p.add_argument("--extra", type=float, default=0.0); p.add_argument("--schedule", action="store_true")
    p = sub.add_parser("npv"); p.add_argument("rate", type=float); p.add_argument("flows", type=float, nargs="+")
    p = sub.add_parser("irr"); p.add_argument("flows", type=float, nargs="+")
    p = sub.add_parser("grow")
    p.add_argument("start", type=float); p.add_argument("rate", type=float); p.add_argument("years", type=float)
    p.add_argument("--contribution", type=float, default=0.0); p.add_argument("--per-year", type=int, default=12)
    p = sub.add_parser("breakeven")
    p.add_argument("fixed", type=float); p.add_argument("price", type=float); p.add_argument("variable", type=float)
    p = sub.add_parser("margin")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--markup", type=float); g.add_argument("--margin", type=float)
    a = ap.parse_args()

    if a.cmd == "amort":
        amort(a)
    elif a.cmd == "npv":
        v = npv(a.rate, a.flows)
        print(f"NPV at {a.rate}%: {v:,.2f}  ({'adds value' if v > 0 else 'destroys value' if v < 0 else 'break-even'} "
              "at that required return)")
    elif a.cmd == "irr":
        r = irr(a.flows)
        print("No single IRR (cash flows need at least one negative and one positive, with one sign change "
              "for a clean answer)." if r is None else f"IRR: {r:.2f}%")
    elif a.cmd == "grow":
        grow(a)
    elif a.cmd == "breakeven":
        cm = a.price - a.variable
        if cm <= 0:
            print("Price doesn't cover the variable cost per unit: no break-even.")
        else:
            units = a.fixed / cm
            print(f"Contribution margin: {cm:,.2f} per unit ({cm / a.price * 100:.1f}% of price)")
            print(f"Break-even: {units:,.1f} units, or {units * a.price:,.2f} in sales")
    elif a.cmd == "margin":
        if a.markup is not None:
            print(f"Markup {a.markup}% on cost = margin {a.markup / (100 + a.markup) * 100:.2f}% of price")
        else:
            if a.margin >= 100:
                print("A margin must be under 100%.")
            else:
                print(f"Margin {a.margin}% of price = markup {a.margin / (100 - a.margin) * 100:.2f}% on cost; "
                      f"price = cost / {1 - a.margin / 100:.4f}")


if __name__ == "__main__":
    main()
