#!/usr/bin/env python3
"""Kitchen sums: scale a recipe, convert cups to grams, oven temperatures, pan swaps, baker's
percentages, brines and turkey thawing times. Standard library only.

  py kitchen_calc.py scale --from 4 --to 6 "400 g spaghetti" "1 1/2 cups milk" "2 eggs"
  py kitchen_calc.py convert 2 1/2 cups bread flour  (cups/spoons <-> grams by ingredient)
  py kitchen_calc.py convert 250 g sugar --to cup
  py kitchen_calc.py convert 1 lb --to g             (plain units: g kg oz lb ml l cup tbsp tsp fl-oz)
  py kitchen_calc.py oven 180   |   oven 350F   |   oven gas 4
  py kitchen_calc.py pan "9x13" "8x8"                (inches; add cm: "23 cm round")
  py kitchen_calc.py bakers flour=500 water=350 salt=10 yeast=3
  py kitchen_calc.py bakers --flour 1000 water=70 salt=2 yeast=0.5    (percent -> grams)
  py kitchen_calc.py brine --water 2000 --pct 5
  py kitchen_calc.py brine --meat 1500 --water 1000 --pct 1.5         (equilibrium brine)
  py kitchen_calc.py thaw 7 kg   |   thaw 16 lb
  py kitchen_calc.py ingredients                     (list the cup weights it knows)

Cups are US cups (236.6 ml) unless --cup metric (250 ml) or --cup imperial (284 ml).
Cup weights are spooned-and-levelled averages; a scale is always more accurate.
"""
import argparse
import math
import re
import sys

ML = {"ml": 1, "l": 1000, "litre": 1000, "liter": 1000, "cl": 10, "dl": 100,
      "tsp": 4.929, "tbsp": 14.787, "fl-oz": 29.574, "cup": 236.588, "pint": 473.176, "quart": 946.353,
      "gallon": 3785.41}
CUPS = {"us": 236.588, "metric": 250.0, "imperial": 284.131}
G = {"g": 1, "kg": 1000, "mg": 0.001, "oz": 28.3495, "lb": 453.592, "stick": 113.0}
ALIASES = {"teaspoon": "tsp", "teaspoons": "tsp", "tsps": "tsp", "t": "tsp", "tablespoon": "tbsp",
           "tablespoons": "tbsp", "tbsps": "tbsp", "tbs": "tbsp", "tbl": "tbsp", "cups": "cup", "c": "cup",
           "grams": "g", "gram": "g", "gr": "g", "kilograms": "kg", "kilogram": "kg", "kilo": "kg", "kilos": "kg",
           "ounces": "oz", "ounce": "oz", "pounds": "lb", "pound": "lb", "lbs": "lb", "millilitres": "ml",
           "milliliters": "ml", "millilitre": "ml", "milliliter": "ml", "litres": "l", "liters": "l",
           "floz": "fl-oz", "fl.oz": "fl-oz", "fluid-ounce": "fl-oz", "pints": "pint", "quarts": "quart",
           "qt": "quart", "pt": "pint", "gallons": "gallon", "gal": "gallon", "sticks": "stick"}

# Grams per US cup (236.6 ml), spooned and levelled. Source: King Arthur Baking ingredient weight
# chart; kept in step with the table in references/scaling-conversions.md.
CUP_G = {
    "all-purpose flour": 120, "bread flour": 120, "cake flour": 120, "whole wheat flour": 113,
    "pastry flour": 106, "self-rising flour": 113, "rye flour": 106, "semolina": 163, "almond flour": 96,
    "cornmeal": 138, "cornstarch": 112, "cocoa powder": 84, "granulated sugar": 198, "brown sugar": 213,
    "confectioners' sugar": 113, "butter": 227, "vegetable oil": 198, "water": 227, "milk": 227,
    "buttermilk": 227, "heavy cream": 227, "sour cream": 227, "yogurt": 227, "cream cheese": 227,
    "ricotta": 227, "mayonnaise": 226, "peanut butter": 270, "honey": 336, "maple syrup": 312,
    "corn syrup": 312, "molasses": 340, "rolled oats": 89, "white rice": 198, "chocolate chips": 170,
    "chopped walnuts": 113, "diced pecans": 114, "raisins": 149, "sweetened shredded coconut": 85,
    "unsweetened shredded coconut": 53, "grated parmesan": 100, "grated cheddar": 113,
    "dried breadcrumbs": 112, "panko": 50,
}
ING_ALIASES = {"flour": "all-purpose flour", "ap flour": "all-purpose flour", "plain flour": "all-purpose flour",
               "self-raising flour": "self-rising flour", "medium rye flour": "rye flour",
               "sugar": "granulated sugar", "white sugar": "granulated sugar", "caster sugar": "granulated sugar",
               "icing sugar": "confectioners' sugar", "powdered sugar": "confectioners' sugar",
               "packed brown sugar": "brown sugar", "cocoa": "cocoa powder", "oil": "vegetable oil",
               "canola oil": "vegetable oil", "cream": "heavy cream", "whipping cream": "heavy cream",
               "double cream": "heavy cream", "35% cream": "heavy cream", "half and half": "heavy cream",
               "oats": "rolled oats", "quick oats": "rolled oats", "rice": "white rice",
               "cornflour": "cornstarch", "corn starch": "cornstarch", "wholemeal flour": "whole wheat flour",
               "strong flour": "bread flour", "greek yogurt": "yogurt", "walnuts": "chopped walnuts",
               "pecans": "diced pecans", "parmesan": "grated parmesan", "cheddar": "grated cheddar",
               "mozzarella": "grated cheddar", "swiss": "grated cheddar", "grated mozzarella": "grated cheddar",
               "chocolate": "chocolate chips", "coconut": "sweetened shredded coconut",
               "breadcrumbs": "dried breadcrumbs", "mayo": "mayonnaise"}
GAS = [(0.25, 110, 225), (0.5, 120, 250), (1, 140, 275), (2, 150, 300), (3, 160, 325), (4, 180, 350),
       (5, 190, 375), (6, 200, 400), (7, 220, 425), (8, 230, 450), (9, 240, 475)]
VULGAR = {"½": .5, "⅓": 1 / 3, "⅔": 2 / 3, "¼": .25, "¾": .75, "⅛": .125, "⅜": .375, "⅝": .625, "⅞": .875}
FRACS = [(0, ""), (1 / 8, "1/8"), (1 / 4, "1/4"), (1 / 3, "1/3"), (3 / 8, "3/8"), (1 / 2, "1/2"),
         (5 / 8, "5/8"), (2 / 3, "2/3"), (3 / 4, "3/4"), (7 / 8, "7/8"), (1, "")]
FRAC_UNITS = {"cup", "tbsp", "tsp", "stick", "oz", "lb", "pint", "quart", ""}


def unit(u):
    u = (u or "").strip().lower().rstrip(".")
    return ALIASES.get(u, u)


def num(s):
    s = s.strip().replace(",", ".")
    total = 0.0
    for part in s.split():
        if part in VULGAR:
            total += VULGAR[part]
        elif re.fullmatch(r"\d+[½⅓⅔¼¾⅛⅜⅝⅞]", part):
            total += int(part[:-1]) + VULGAR[part[-1]]
        elif "/" in part:
            a, b = part.split("/")
            total += float(a) / float(b)
        else:
            total += float(part)
    return total


def frac(q):
    w = math.floor(q + 1e-9)
    best = min(FRACS, key=lambda f: abs(q - w - f[0]))
    if best[0] == 1:
        w, best = w + 1, FRACS[0]
    if w == 0 and not best[1]:
        return "1/8" if q > 0 else "0"
    return ("%d %s" % (w, best[1]) if w and best[1] else str(w) if w else best[1])


def nice(q, u):
    if u in FRAC_UNITS and q < 20:
        return frac(q)
    if q >= 100:
        return "%d" % round(q)
    return ("%.1f" % q).rstrip("0").rstrip(".")


QTY = r"(?:\d+\s+\d+/\d+|\d+/\d+|\d+[½⅓⅔¼¾⅛⅜⅝⅞]|[½⅓⅔¼¾⅛⅜⅝⅞]|\d+(?:[.,]\d+)?)"
UNITS_RE = r"(?:fl\.?\s?oz|fluid ounces?|[a-zA-Z]+\.?)"
LINE_RE = re.compile(r"^\s*(%s)(?:\s*(?:-|to|\u2013)\s*(%s))?\s*(%s)?\s*(.*)$" % (QTY, QTY, UNITS_RE))
SLOW = re.compile(r"baking (powder|soda)|bicarb|yeast|salt|chil+i|cayenne|pepper flakes|hot sauce|sriracha|"
                  r"cumin|curry|spice|\bcloves?\b(?!\s+(of\s+)?garlic)|gelatin", re.I)


def cmd_scale(a):
    k = a.to / a.frm
    print("Scaling %g -> %g (x%s)\n" % (a.frm, a.to, ("%.3f" % k).rstrip("0").rstrip(".")))
    flagged = []
    for line in a.lines:
        m = LINE_RE.match(line)
        if not m:
            print("  %s   (no quantity, left as is)" % line)
            continue
        q1, q2, u, rest = m.group(1), m.group(2), m.group(3) or "", m.group(4)
        nu = unit(u)
        if u and nu not in ML and nu not in G and nu not in ("stick",):
            # the "unit" was really the first word of the ingredient (e.g. "2 eggs")
            rest, u, nu = (u + " " + rest).strip(), "", ""
        v1 = num(q1) * k
        out = nice(v1, nu) + ((" to " + nice(num(q2) * k, nu)) if q2 else "")
        print("  %-12s %s" % ((out + " " + u).strip(), rest))
        if SLOW.search(rest):
            flagged.append(rest)
    print("\nScale by eye, not just by number:")
    if flagged:
        print("  - Salt, spice, heat and leaveners: start with about %s of the new amount for %s, taste, then add."
              % ("three-quarters" if k > 1 else "the full", ", ".join(sorted(set(flagged)))))
    print("  - Cooking time doesn't scale with the amount: a bigger batch in a deeper pan takes longer; use the"
          " doneness cue and a thermometer.")
    print("  - Use a pan with the same depth of food, or adjust time (see: kitchen_calc.py pan).")
    if k != int(k) and any(re.search(r"\begg", l, re.I) for l in a.lines):
        print("  - Part of an egg: beat it and weigh it (a large egg is about 50 g out of the shell).")


def cmd_convert(a):
    if re.fullmatch(r"\d+/\d+|[½⅓⅔¼¾⅛⅜⅝⅞]", a.unit) and a.ingredient:  # convert 2 1/2 cups flour, unquoted
        a.qty, a.unit, a.ingredient = a.qty + " " + a.unit, a.ingredient[0], a.ingredient[1:]
    q = num(a.qty)
    u = unit(a.unit)
    ing = " ".join(a.ingredient).strip().lower()
    to = unit(a.to) if a.to else None
    cup_ml = CUPS[a.cup]
    ml_table = dict(ML, cup=cup_ml)
    if ing:
        key = ING_ALIASES.get(ing, ing)
        if key not in CUP_G:
            near = [k for k in CUP_G if any(w in k for w in key.split())]
            sys.exit("Don't know the weight of \"%s\". Known: %s" % (ing, ", ".join(near or sorted(CUP_G))))
        g_per_ml = CUP_G[key] / CUPS["us"]
        if u in ml_table:
            grams = q * ml_table[u] * g_per_ml
            if to and to in G:
                print("%s %s %s = %s %s" % (a.qty, a.unit, key, nice(grams / G[to], to), to))
            else:
                print("%s %s %s = %d g (%.1f oz)" % (a.qty, a.unit, key, round(grams), grams / G["oz"]))
        elif u in G:
            ml = q * G[u] / g_per_ml
            to = to or "cup"
            if to not in ml_table:
                sys.exit("Convert grams to a volume: --to cup, tbsp, tsp or ml")
            v = ml / ml_table[to]
            print("%s %s %s = %s %s" % (a.qty, a.unit, key, nice(v, to), to + ("s" if to == "cup" and v > 1.05 else "")))
        else:
            sys.exit("Unit \"%s\" unknown" % a.unit)
        if a.cup != "us":
            print("(using a %s cup of %d ml)" % (a.cup, cup_ml))
        if "flour" in key or key in ("cocoa powder", "confectioners' sugar", "cornstarch"):
            print("Spooned and levelled; a scooped cup of flour can weigh 20 % more. Weigh it if it matters.")
        else:
            print("An average for a level cup; a scale is more accurate.")
        return
    if u in G and (to in G or to is None):
        to = to or ("oz" if u in ("g", "kg") else "g")
        print("%s %s = %s %s" % (a.qty, a.unit, nice(q * G[u] / G[to], to), to))
    elif u in ml_table and (to in ml_table or to is None):
        to = to or ("cup" if u in ("ml", "l", "cl", "dl") else "ml")
        print("%s %s = %s %s" % (a.qty, a.unit, nice(q * ml_table[u] / ml_table[to], to), to))
    else:
        sys.exit("Weight to volume needs an ingredient: convert 200 g flour --to cup")


def cmd_oven(a):
    s = " ".join(a.value).lower().replace("°", "").strip()
    if s.startswith("gas"):
        g = num(s[3:].replace("mark", ""))
        row = min(GAS, key=lambda r: abs(r[0] - g))
        c, f = row[1], row[2]
    else:
        m = re.fullmatch(r"([\d.]+)\s*([cf])?", s)
        if not m:
            sys.exit("Give a temperature: oven 180, oven 350F, oven gas 4")
        v = float(m.group(1))
        is_f = m.group(2) == "f" or (m.group(2) is None and v > 290)
        c, f = ((v - 32) * 5 / 9, v) if is_f else (v, v * 9 / 5 + 32)
    gas = min(GAS, key=lambda r: abs(r[1] - c))
    g_txt = ("1/4" if gas[0] == .25 else "1/2" if gas[0] == .5 else "%d" % gas[0])
    close = abs(gas[1] - c) <= 6
    if close:  # recipes round these pairs: 180 °C is written as 350 °F, not 356 °F
        c, f = gas[1], gas[2]
        print("%d °C = %d °F = gas mark %s (the rounded pair recipes use)" % (c, f, g_txt))
    else:
        print("%d °C = %d °F, nearest gas mark %s" % (round(c), round(f), g_txt))
    print("Fan / convection: about %d °C (%d °F): 20 °C or 25 °F lower, or the same temperature and"
          " check earlier." % (round(c - 20), round(f - 25)))


def area(spec):
    s = spec.lower().replace("inch", "").replace('"', "").strip()
    scale = 1 / 2.54 if "cm" in s else 1
    s = s.replace("cm", "").strip()
    m = re.fullmatch(r"([\d.]+)\s*(?:round|circle|springform)", s)
    if m:
        d = float(m.group(1)) * scale
        return math.pi * (d / 2) ** 2, "%s round" % spec
    m = re.fullmatch(r"([\d.]+)\s*[x×*]\s*([\d.]+)(?:\s*\w*)?", s)
    if m:
        return float(m.group(1)) * float(m.group(2)) * scale * scale, spec
    m = re.fullmatch(r"([\d.]+)\s*(?:square|sq)?", s)
    if m:
        return (float(m.group(1)) * scale) ** 2, spec + " square"
    sys.exit("Pan \"%s\": use 9x13, 8x8, 9 round, 9x5, or add cm: \"23 cm round\"" % spec)


def cmd_pan(a):
    a1, n1 = area(a.frm)
    a2, n2 = area(a.to)
    k = a2 / a1
    print("%s: %.0f sq in (%.0f cm²)" % (a.frm, a1, a1 * 6.4516))
    print("%s: %.0f sq in (%.0f cm²)" % (a.to, a2, a2 * 6.4516))
    print("Multiply the recipe by %.2f to keep the same depth." % k)
    if 0.9 <= k <= 1.1:
        print("Close enough to swap without changing the recipe; check doneness a few minutes early.")
    elif k > 1:
        print("Or keep the recipe: the batter will be thinner, so it bakes faster. Start checking at about"
              " two-thirds of the time.")
    else:
        print("Or keep the recipe: deeper batter takes longer and may need 10 to 15 °C (25 °F) less heat so"
              " the edges don't overbake. Never fill a pan more than two-thirds.")


def cmd_bakers(a):
    pairs = {}
    for kv in a.items:
        if "=" not in kv:
            sys.exit("Use name=value, e.g. water=350")
        k, v = kv.split("=", 1)
        pairs[k.strip().lower()] = float(v)
    if a.flour:
        print("Flour %g g = 100 %%" % a.flour)
        tot = a.flour
        for k, pct in pairs.items():
            g = a.flour * pct / 100
            tot += g
            print("  %-12s %6.1f %%  = %7.1f g" % (k, pct, g))
        print("Dough total: %.0f g" % tot)
        return
    flour = sum(v for k, v in pairs.items() if "flour" in k)
    if not flour:
        sys.exit("Name the flour(s): flour=500 (or bread-flour=400 rye-flour=100)")
    print("Flour %.0f g = 100 %%" % flour)
    for k, v in pairs.items():
        print("  %-14s %7.1f g = %5.1f %%" % (k, v, v / flour * 100))
    water = sum(v for k, v in pairs.items() if k in ("water", "milk"))
    if water:
        print("Hydration: %.0f %% (lean breads about 60 to 75 %%; milk is about 87 %% water, so it counts a"
              " little less)" % (water / flour * 100))


def cmd_brine(a):
    if a.meat:
        tot = a.meat + a.water
        salt = tot * a.pct / 100
        print("Equilibrium brine: %.0f g salt for %.0f g meat + %.0f g water at %.2g %%." % (salt, a.meat, a.water, a.pct))
        print("The meat ends up seasoned at about %.2g %% salt however long it sits; it can't get too salty."
              % a.pct)
    else:
        salt = a.water * a.pct / 100
        print("%.0f g salt in %.0f g (ml) water = a %.2g %% brine (salt as a percentage of the water)."
              % (salt, a.water, a.pct))
        print("Strong brines over-salt with time: keep to the recipe's hours.")
    print("Weigh the salt: by the spoonful, table salt is about twice as salty as Diamond Crystal kosher"
          " salt (Morton kosher is close to table salt).")


def cmd_thaw(a):
    w = num(a.weight)
    lb = w * (2.20462 if unit(a.unit) == "kg" else 1 if unit(a.unit) == "lb" else 0.00220462)
    if lb <= 0:
        sys.exit("Give a weight: thaw 7 kg or thaw 16 lb")
    lo, hi = max(1, round(lb / 5)), max(1, math.ceil(lb / 4))
    print("%.1f lb (%.1f kg) bird, by the USDA FSIS rules of thumb:" % (lb, lb / 2.20462))
    days = "%d" % hi if lo >= hi else "%d to %d" % (lo, hi)
    print("  Fridge (4 °C / 40 °F or colder): about %s day%s (24 hours per 4 to 5 lb). It keeps 1 to 2 days"
          " in the fridge once thawed." % (days, "" if days == "1" else "s"))
    print("  Cold water (sealed bag, change the water every 30 minutes): about %.0f hours. Cook right away."
          % (lb * 0.5))
    print("  Never on the counter. Cooking from frozen is safe; it takes about 50 % longer.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scale")
    s.add_argument("--from", dest="frm", type=float, required=True)
    s.add_argument("--to", type=float, required=True)
    s.add_argument("lines", nargs="+")
    c = sub.add_parser("convert")
    c.add_argument("qty")
    c.add_argument("unit")
    c.add_argument("ingredient", nargs="*")
    c.add_argument("--to")
    c.add_argument("--cup", choices=sorted(CUPS), default="us")
    o = sub.add_parser("oven")
    o.add_argument("value", nargs="+")
    pa = sub.add_parser("pan")
    pa.add_argument("frm")
    pa.add_argument("to")
    b = sub.add_parser("bakers")
    b.add_argument("items", nargs="+")
    b.add_argument("--flour", type=float)
    br = sub.add_parser("brine")
    br.add_argument("--water", type=float, required=True, help="grams (= ml) of water")
    br.add_argument("--pct", type=float, required=True)
    br.add_argument("--meat", type=float, help="grams of meat, for an equilibrium brine")
    t = sub.add_parser("thaw")
    t.add_argument("weight")
    t.add_argument("unit", nargs="?", default="lb")
    sub.add_parser("ingredients")
    a = p.parse_args()
    if a.cmd == "ingredients":
        for k, v in sorted(CUP_G.items()):
            print("%-22s %4d g per US cup" % (k, v))
        return
    {"scale": cmd_scale, "convert": cmd_convert, "oven": cmd_oven, "pan": cmd_pan, "bakers": cmd_bakers,
     "brine": cmd_brine, "thaw": cmd_thaw}[a.cmd](a)


if __name__ == "__main__":
    main()
