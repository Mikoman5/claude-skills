#!/usr/bin/env python3
"""Money maths: time to a goal and the odds of reaching it, FIRE, fee drag, debt payoff, trade sizing,
Kelly, CAGR, loss recovery, loans (with Canadian compounding), rental property and a simple DCF.
Standard library only. Amounts are plain numbers in any one currency.

  py money_calc.py goal --target 1000000 --monthly 1500 --return 7 [--start 0] [--years 20] [--inflation 2.5]
  py money_calc.py odds --target 1000000 --monthly 2000 --years 15 --mix stocks [--start 0]
  py money_calc.py fire --spend 50000 [--saved 100000 --monthly 2500 --return 6]
  py money_calc.py fees --amount 100000 --years 30 --return 6 --fee 2.0 --vs 0.2 [--monthly 500]
  py money_calc.py debt card:8000:21.99:200 car:15000:7.5:350 --extra 300
  py money_calc.py size --account 25000 --risk 1 --entry 50 --stop 47 [--target 56]
  py money_calc.py kelly --win 55 --payoff 1.5
  py money_calc.py cagr --start 10000 --end 25000 --years 7 [--inflation 2.5]
  py money_calc.py recover 35
  py money_calc.py loan --amount 500000 --rate 4.5 --years 25 [--canadian] [--extra 200]
  py money_calc.py rental --price 450000 --down 20 --rate 5 --years 25 --rent 2600 [--costs 35]
  py money_calc.py dcf --fcf 120 --growth 10 --years 10 --terminal 2.5 --discount 9 --shares 50 [--price 40]

Returns, rates and fees are yearly percentages (7 means 7 %). The odds use a random simulation with
assumed average returns and swings: they show the spread of outcomes, not a forecast.
"""
import argparse
import math
import random
import sys

MIXES = {  # assumed yearly average return and volatility (standard deviation), in %, nominal
    "cash": (3.0, 1.0, "savings, GICs, CDs, T-bills"),
    "bonds": (4.0, 6.0, "a broad bond fund"),
    "balanced": (6.0, 10.0, "about 60 % stocks, 40 % bonds"),
    "stocks": (8.0, 16.0, "a diversified all-world stock index fund"),
    "concentrated": (8.0, 35.0, "a handful of individual stocks, same average, far bigger swings"),
    "crypto": (15.0, 70.0, "a crypto-heavy portfolio; any expected return here is a pure guess"),
}


def money(x):
    return ("-" if x < 0 else "") + "{:,.0f}".format(abs(x))


def pct(x, d=1):
    return ("{:,.%df} %%" % d).format(x)


def mrate(annual_pct):
    """Monthly rate equivalent to an effective yearly return."""
    return (1 + annual_pct / 100.0) ** (1 / 12.0) - 1


def fv(start, monthly, annual_pct, months):
    r = mrate(annual_pct)
    if abs(r) < 1e-12:
        return start + monthly * months
    g = (1 + r) ** months
    return start * g + monthly * (g - 1) / r


def months_to(target, start, monthly, annual_pct, cap=1200):
    v, r = start, mrate(annual_pct)
    for m in range(cap + 1):
        if v >= target:
            return m
        v = v * (1 + r) + monthly
    return None


def solve(fn, lo, hi, want, it=200):
    """Bisection for an increasing fn."""
    for _ in range(it):
        mid = (lo + hi) / 2
        if fn(mid) < want:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def yrs(m):
    if m is None:
        return "more than 100 years"
    y, mo = divmod(m, 12)
    return "%d year%s%s" % (y, "" if y == 1 else "s", " %d month%s" % (mo, "" if mo == 1 else "s") if mo else "")


def cmd_goal(a):
    t, s, m, R = a.target, a.start, a.monthly, a.ret
    if a.years:
        n = int(round(a.years * 12))
        end = fv(s, m, R, n)
        if m > 0 or s > 0:
            print("Saving %s a month for %g years at %s a year, from %s:" % (money(m), a.years, pct(R), money(s)))
            print("  You'd have about %s (you put in %s; growth %s)." % (money(end), money(s + m * n), money(end - s - m * n)))
        need = solve(lambda x: fv(s, x, R, n), 0, max(t, 1) * 2, t)
        print("  To reach %s in %g years at %s you'd need %s a month." % (money(t), a.years, pct(R), money(need)))
        if m > 0 or s > 0:
            if fv(s, m, 60, n) < t:
                print("  Even 60 %% a year wouldn't get %s a month there in %g years." % (money(m), a.years))
            else:
                rr = solve(lambda x: fv(s, m, x, n), -50, 60, t)
                print("  Or, keeping %s a month, a return of %s a year, every year." % (money(m), pct(rr)))
                if rr > 12:
                    print("  (Above about 10 to 12 % a year sustained is beyond what diversified investing has delivered; it means much more risk.)")
    else:
        mo = months_to(t, s, m, R)
        print("From %s, saving %s a month at %s a year: %s reached in %s." % (money(s), money(m), pct(R), money(t), yrs(mo)))
    if m > 0 or s > 0:
        print("\nYears to %s at %s a month, by yearly return:" % (money(t), money(m)))
        for r in (0, 4, 6, 8, 10):
            print("  %5s  %s" % (pct(r, 0), yrs(months_to(t, s, m, r))))
    if a.inflation:
        n = int(round(a.years * 12)) if a.years else (months_to(t, s, m, R) or 0)
        real = t / (1 + a.inflation / 100.0) ** (n / 12.0)
        print("\nWith %s inflation, %s in %s buys what about %s does today." % (pct(a.inflation), money(t), yrs(n), money(real)))


def lognormal_params(mean_pct, vol_pct):
    m, s = mean_pct / 100.0, vol_pct / 100.0
    sl2 = math.log(1 + (s * s) / ((1 + m) ** 2))
    return math.log(1 + m) - sl2 / 2, math.sqrt(sl2)


def cmd_odds(a):
    if a.mix:
        mean, vol, what = MIXES[a.mix]
    else:
        mean, vol, what = a.mean, a.vol, "your own assumption"
    if a.mean is not None:
        mean = a.mean
    if a.vol is not None:
        vol = a.vol
    mu, sg = lognormal_params(mean, vol)
    mu_m, sg_m = mu / 12.0, sg / math.sqrt(12.0)
    n = int(round(a.years * 12))
    rnd = random.Random(a.seed)
    finals, hits, hit_months = [], 0, []
    paid = a.start + a.monthly * n
    for _ in range(a.runs):
        v, first = a.start, None
        for k in range(n):
            v = v * math.exp(rnd.gauss(mu_m, sg_m)) + a.monthly
            if first is None and v >= a.target:
                first = k + 1
        finals.append(v)
        if v >= a.target:
            hits += 1
        if first is not None:
            hit_months.append(first)
    finals.sort()
    q = lambda p: finals[min(len(finals) - 1, int(p * len(finals)))]
    below = sum(1 for v in finals if v < paid) / float(a.runs)
    print("%s for %g years, %s a month from %s. Assumed average %s a year, swings of %s (%s)." % (
        (a.mix or "custom").capitalize(), a.years, money(a.monthly), money(a.start), pct(mean), pct(vol), what))
    print("%d simulated paths. These are assumptions, not a forecast.\n" % a.runs)
    def chance(k):
        if k == 0:
            return "under %s" % pct(100.0 / a.runs, 2)
        p = 100.0 * k / a.runs
        return pct(p, 1 if p < 1 else 0)
    print("  Chance of ending at %s or more: %s" % (money(a.target), chance(hits)))
    print("  Chance of touching it at some point: %s" % chance(len(hit_months)))
    print("  Chance of ending below what you put in (%s): %s" % (money(paid), chance(int(round(below * a.runs)))))
    print("\n  Ending value: bad luck (1 in 10) %s, typical (median) %s, good luck (1 in 10) %s" % (money(q(.1)), money(q(.5)), money(q(.9))))
    if hit_months:
        hit_months.sort()
        print("  When it was reached, the median time was %s." % yrs(hit_months[len(hit_months) // 2]))
    else:
        print("  No simulated path reached %s in %g years." % (money(a.target), a.years))
    if a.inflation:
        k = (1 + a.inflation / 100.0) ** a.years
        print("  In today's money (%s inflation), the median ending value is about %s." % (pct(a.inflation), money(q(.5) / k)))


def cmd_fire(a):
    print("Spending %s a year:" % money(a.spend))
    for r in sorted({3.5, 4.0, a.rate}):
        print("  at a %s withdrawal rate you need about %s" % (pct(r), money(a.spend / (r / 100.0))))
    print("  (4 % is a rule of thumb from US history for about 30 years; longer retirements or early retirees often use 3 to 3.5 %.)")
    if a.monthly is not None or a.saved:
        t = a.spend / (a.rate / 100.0)
        mo = months_to(t, a.saved, a.monthly or 0, a.ret)
        print("From %s, adding %s a month at %s a year: %s at a %s rate in %s." % (
            money(a.saved), money(a.monthly or 0), pct(a.ret), money(t), pct(a.rate), yrs(mo)))


def cmd_fees(a):
    n = int(round(a.years * 12))
    hi = fv(a.amount, a.monthly, a.ret - a.fee, n)
    lo = fv(a.amount, a.monthly, a.ret - a.vs, n)
    print("%s invested%s for %g years at %s before fees:" % (money(a.amount), " plus %s a month" % money(a.monthly) if a.monthly else "", a.years, pct(a.ret)))
    print("  With %s a year in fees: %s" % (pct(a.fee, 2), money(hi)))
    print("  With %s a year in fees: %s" % (pct(a.vs, 2), money(lo)))
    print("  The higher fee costs %s, or %s of the lower-fee result." % (money(lo - hi), pct(100 * (lo - hi) / lo)))


def parse_debts(items):
    out = []
    for it in items:
        p = it.split(":")
        if len(p) != 4:
            sys.exit("Each debt is name:balance:rate:minimum, e.g. card:8000:21.99:200")
        out.append({"name": p[0], "bal": float(p[1]), "apr": float(p[2]), "min": float(p[3])})
    return out


def payoff(debts, extra, order):
    ds = [dict(d) for d in debts]
    months, interest, budget = 0, 0.0, sum(d["min"] for d in ds) + extra
    done = []
    while any(d["bal"] > 0.005 for d in ds):
        months += 1
        if months > 1200:
            return None, None, done
        for d in ds:
            if d["bal"] > 0:
                i = d["bal"] * d["apr"] / 1200.0
                d["bal"] += i
                interest += i
        left = budget
        for d in ds:
            if d["bal"] > 0:
                p = min(d["min"], d["bal"], left)
                d["bal"] -= p
                left -= p
        live = [d for d in ds if d["bal"] > 0.005]
        live.sort(key=order)
        for d in live:
            if left <= 0:
                break
            p = min(left, d["bal"])
            d["bal"] -= p
            left -= p
        for d in ds:
            if d["bal"] <= 0.005 and d["name"] not in done:
                done.append(d["name"])
                d["bal"] = 0
    return months, interest, done


def cmd_debt(a):
    ds = parse_debts(a.debts)
    for d in ds:
        if d["min"] <= d["bal"] * d["apr"] / 1200.0:
            print("Warning: the minimum on %s (%s) doesn't cover its monthly interest; it never shrinks on its own." % (d["name"], money(d["min"])))
    total = sum(d["bal"] for d in ds)
    print("Debts %s in all, paying %s a month (minimums plus %s extra):\n" % (money(total), money(sum(d["min"] for d in ds) + a.extra), money(a.extra)))
    for label, key in (("Avalanche (highest rate first)", lambda d: -d["apr"]), ("Snowball (smallest balance first)", lambda d: d["bal"])):
        m, i, order = payoff(ds, a.extra, key)
        if m is None:
            print("  %s: not paid off within 100 years at this payment." % label)
        else:
            print("  %s: debt-free in %s, interest %s. Order: %s" % (label, yrs(m), money(i), ", ".join(order)))
    print("\nAvalanche always costs the least interest; snowball's quick wins help some people stick with it.")


def cmd_size(a):
    risk = a.account * a.risk / 100.0
    per = abs(a.entry - a.stop)
    if per <= 0:
        sys.exit("The stop must differ from the entry.")
    units = math.floor(risk / per)
    value = units * a.entry
    side = "long" if a.stop < a.entry else "short"
    print("Account %s, risking %s per trade = %s." % (money(a.account), pct(a.risk, 2), money(risk)))
    print("  %s from %g with a stop at %g: %g at risk per unit." % (side.capitalize(), a.entry, a.stop, per))
    print("  Size: %d units, worth %s (%s of the account)." % (units, money(value), pct(100.0 * value / a.account)))
    if value > a.account:
        print("  That's more than the account, so it needs margin. Risk less per trade, or skip it: this stop is too tight for the account.")
    if a.target:
        r = abs(a.target - a.entry) / per
        print("  Target %g is %.2fR. Break-even win rate at that payoff: %s (before costs)." % (a.target, r, pct(100.0 / (1 + r))))
    for k in (5, 10, 20):
        print("  %d losses in a row would take the account down %s." % (k, pct(100 * (1 - (1 - a.risk / 100.0) ** k))))


def cmd_kelly(a):
    p, b = a.win / 100.0, a.payoff
    f = p - (1 - p) / b
    ev = p * b - (1 - p)
    print("Win rate %s, average win %.2f times the average loss." % (pct(a.win), b))
    print("  Expected value per unit risked: %+.3f" % ev)
    if f <= 0:
        print("  Kelly: no edge. The maths says don't bet at all.")
        return
    print("  Full Kelly: %s of the bankroll per bet. Half: %s. Quarter: %s." % (pct(100 * f), pct(50 * f), pct(25 * f)))
    print("  Your win rate and payoff are estimates; if they're even a little optimistic, full Kelly overbets.")
    print("  Most professionals use a quarter Kelly or less, and cap any single position.")


def cmd_cagr(a):
    c = (a.end / a.start) ** (1.0 / a.years) - 1
    print("%s to %s in %g years: %s a year compounded (total %s)." % (money(a.start), money(a.end), a.years, pct(100 * c, 2), pct(100 * (a.end / a.start - 1))))
    if a.inflation:
        real = (1 + c) / (1 + a.inflation / 100.0) - 1
        print("  After %s inflation: about %s a year in real terms." % (pct(a.inflation), pct(100 * real, 2)))


def cmd_recover(a):
    for L in a.loss:
        if not 0 < L < 100:
            sys.exit("A loss is between 0 and 100 (percent).")
        g = 1 / (1 - L / 100.0) - 1
        print("Down %s: it needs a rise of %s to get back to even." % (pct(L, 0), pct(100 * g)))


def loan_rate(rate, canadian):
    if canadian:
        return (1 + rate / 200.0) ** (2 / 12.0) - 1
    return rate / 1200.0


def cmd_loan(a):
    r, n = loan_rate(a.rate, a.canadian), int(round(a.years * 12))
    pay = a.amount * r / (1 - (1 + r) ** -n) if r else a.amount / n
    print("%s at %s over %g years%s:" % (money(a.amount), pct(a.rate, 2), a.years, " (Canadian fixed: compounded twice a year)" if a.canadian else ""))
    print("  Payment %s a month; total interest %s." % ("{:,.2f}".format(pay), money(pay * n - a.amount)))
    if a.extra:
        bal, m, paid = a.amount, 0, 0.0
        while bal > 0.005 and m < n:
            m += 1
            i = bal * r
            p = min(bal + i, pay + a.extra)
            bal = bal + i - p
            paid += p
        print("  Adding %s a month: paid off in %s, saving %s in interest." % (money(a.extra), yrs(m), money(pay * n - paid)))


def cmd_rental(a):
    down = a.price * a.down / 100.0
    loan = a.price - down
    cash_in = down + a.price * a.closing / 100.0
    r, n = loan_rate(a.rate, a.canadian), int(round(a.years * 12))
    pay = loan * r / (1 - (1 + r) ** -n) if r else loan / n
    gross = a.rent * 12
    eff = gross * (1 - a.vacancy / 100.0)
    opex = gross * a.costs / 100.0
    noi = eff - opex
    debt = pay * 12
    cf = noi - debt
    print("Price %s, %s down (%s), closing costs %s, rent %s a month." % (money(a.price), pct(a.down, 0), money(down), pct(a.closing, 1), money(a.rent)))
    print("  Gross rent %s; after %s vacancy %s; running costs (%s of rent) %s." % (money(gross), pct(a.vacancy, 0), money(eff), pct(a.costs, 0), money(opex)))
    print("  Net operating income (NOI): %s.  Cap rate: %s." % (money(noi), pct(100 * noi / a.price, 2)))
    print("  Mortgage %s at %s: %s a month, %s a year." % (money(loan), pct(a.rate, 2), "{:,.0f}".format(pay), money(debt)))
    print("  Cash flow after the mortgage: %s a year (%s a month)." % (money(cf), money(cf / 12)))
    print("  Cash-on-cash return: %s on %s put in.  Debt service cover (NOI / mortgage): %.2f." % (pct(100 * cf / cash_in, 2), money(cash_in), noi / debt if debt else float("inf")))
    print("  Rent is %s of the price a month (the '1 %% rule' is a rough screen, not a verdict)." % pct(100.0 * a.rent / a.price, 2))
    if cf < 0:
        print("  It loses money each month at this rent: the bet is on price growth and paying down the loan.")


def dcf_value(fcf, g, years, tg, d, net_debt, shares):
    pv, f = 0.0, fcf
    for t in range(1, years + 1):
        f *= 1 + g / 100.0
        pv += f / (1 + d / 100.0) ** t
    tv = f * (1 + tg / 100.0) / ((d - tg) / 100.0)
    pv_tv = tv / (1 + d / 100.0) ** years
    ev = pv + pv_tv
    return (ev - net_debt) / shares, ev, pv_tv / ev


def cmd_dcf(a):
    if a.discount <= a.terminal:
        sys.exit("The discount rate must be above the terminal growth rate.")
    v, ev, share = dcf_value(a.fcf, a.growth, a.years, a.terminal, a.discount, a.net_debt, a.shares)
    print("Free cash flow %g growing %s a year for %d years, then %s; discount rate %s." % (a.fcf, pct(a.growth), a.years, pct(a.terminal), pct(a.discount)))
    print("  Enterprise value %s; equity %s; value per share %.2f." % ("{:,.1f}".format(ev), "{:,.1f}".format(ev - a.net_debt), v))
    print("  %s of the value comes from after year %d: the answer leans on the far future." % (pct(100 * share, 0), a.years))
    print("\n  Per-share value by discount rate (rows) and growth (columns):")
    gs = [a.growth - 5, a.growth, a.growth + 5]
    print("  %8s" % "" + "".join("%10s" % pct(g, 0) for g in gs))
    for d in (a.discount - 1, a.discount, a.discount + 1):
        if d <= a.terminal:
            continue
        print("  %8s" % pct(d, 0) + "".join("%10.2f" % dcf_value(a.fcf, g, a.years, a.terminal, d, a.net_debt, a.shares)[0] for g in gs))
    if a.price:
        lo, hi = -20.0, 60.0
        if dcf_value(a.fcf, hi, a.years, a.terminal, a.discount, a.net_debt, a.shares)[0] < a.price:
            print("\n  Even 60 %% growth a year doesn't justify %g." % a.price)
        else:
            g = solve(lambda x: dcf_value(a.fcf, x, a.years, a.terminal, a.discount, a.net_debt, a.shares)[0], lo, hi, a.price)
            print("\n  Reverse DCF: a price of %g assumes about %s growth a year for %d years." % (a.price, pct(g), a.years))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("goal", help="time to a target, or what it takes in a set time")
    g.add_argument("--target", type=float, default=1000000)
    g.add_argument("--start", type=float, default=0)
    g.add_argument("--monthly", type=float, default=0)
    g.add_argument("--return", dest="ret", type=float, default=7, help="yearly compound return after fees, in %%")
    g.add_argument("--years", type=float)
    g.add_argument("--inflation", type=float)

    o = sub.add_parser("odds", help="chance of reaching a target, by simulation")
    o.add_argument("--target", type=float, default=1000000)
    o.add_argument("--start", type=float, default=0)
    o.add_argument("--monthly", type=float, default=0)
    o.add_argument("--years", type=float, required=True)
    o.add_argument("--mix", choices=sorted(MIXES))
    o.add_argument("--mean", type=float, help="your own average yearly return, %%")
    o.add_argument("--vol", type=float, help="your own yearly volatility, %%")
    o.add_argument("--runs", type=int, default=10000)
    o.add_argument("--seed", type=int, default=1)
    o.add_argument("--inflation", type=float)

    f = sub.add_parser("fire", help="how much is enough, and when")
    f.add_argument("--spend", type=float, required=True, help="yearly spending in retirement")
    f.add_argument("--rate", type=float, default=4.0)
    f.add_argument("--saved", type=float, default=0)
    f.add_argument("--monthly", type=float)
    f.add_argument("--return", dest="ret", type=float, default=6)

    fe = sub.add_parser("fees", help="what a higher fee costs over time")
    fe.add_argument("--amount", type=float, required=True)
    fe.add_argument("--monthly", type=float, default=0)
    fe.add_argument("--years", type=float, required=True)
    fe.add_argument("--return", dest="ret", type=float, default=6)
    fe.add_argument("--fee", type=float, required=True)
    fe.add_argument("--vs", type=float, default=0.2)

    d = sub.add_parser("debt", help="avalanche vs snowball payoff")
    d.add_argument("debts", nargs="+", help="name:balance:rate:minimum")
    d.add_argument("--extra", type=float, default=0)

    s = sub.add_parser("size", help="position size from account risk and stop")
    s.add_argument("--account", type=float, required=True)
    s.add_argument("--risk", type=float, default=1.0, help="%% of the account risked per trade")
    s.add_argument("--entry", type=float, required=True)
    s.add_argument("--stop", type=float, required=True)
    s.add_argument("--target", type=float)

    k = sub.add_parser("kelly", help="Kelly fraction from win rate and payoff")
    k.add_argument("--win", type=float, required=True, help="win rate, %%")
    k.add_argument("--payoff", type=float, required=True, help="average win / average loss")

    c = sub.add_parser("cagr", help="compound yearly growth rate")
    c.add_argument("--start", type=float, required=True)
    c.add_argument("--end", type=float, required=True)
    c.add_argument("--years", type=float, required=True)
    c.add_argument("--inflation", type=float)

    rc = sub.add_parser("recover", help="gain needed to recover a loss")
    rc.add_argument("loss", type=float, nargs="+")

    lo = sub.add_parser("loan", help="loan or mortgage payment")
    lo.add_argument("--amount", type=float, required=True)
    lo.add_argument("--rate", type=float, required=True)
    lo.add_argument("--years", type=float, required=True)
    lo.add_argument("--canadian", action="store_true", help="fixed-rate mortgage compounded semi-annually")
    lo.add_argument("--extra", type=float, default=0)

    re_ = sub.add_parser("rental", help="rental property numbers")
    re_.add_argument("--price", type=float, required=True)
    re_.add_argument("--down", type=float, default=20, help="%% down payment")
    re_.add_argument("--rate", type=float, required=True)
    re_.add_argument("--years", type=float, default=25)
    re_.add_argument("--rent", type=float, required=True, help="monthly rent")
    re_.add_argument("--costs", type=float, default=35, help="running costs as %% of gross rent")
    re_.add_argument("--vacancy", type=float, default=4)
    re_.add_argument("--closing", type=float, default=3, help="closing costs, %% of price")
    re_.add_argument("--canadian", action="store_true")

    v = sub.add_parser("dcf", help="discounted cash flow value per share")
    v.add_argument("--fcf", type=float, required=True, help="free cash flow now (any unit)")
    v.add_argument("--growth", type=float, required=True)
    v.add_argument("--years", type=int, default=10)
    v.add_argument("--terminal", type=float, default=2.5)
    v.add_argument("--discount", type=float, default=9)
    v.add_argument("--shares", type=float, required=True, help="shares, in the same unit as fcf")
    v.add_argument("--net-debt", dest="net_debt", type=float, default=0)
    v.add_argument("--price", type=float, help="current price, for a reverse DCF")

    a = p.parse_args()
    if a.cmd == "odds" and not a.mix and (a.mean is None or a.vol is None):
        sys.exit("Give --mix (%s) or both --mean and --vol." % ", ".join(sorted(MIXES)))
    {"goal": cmd_goal, "odds": cmd_odds, "fire": cmd_fire, "fees": cmd_fees, "debt": cmd_debt, "size": cmd_size,
     "kelly": cmd_kelly, "cagr": cmd_cagr, "recover": cmd_recover, "loan": cmd_loan, "rental": cmd_rental,
     "dcf": cmd_dcf}[a.cmd](a)


if __name__ == "__main__":
    main()
