#!/usr/bin/env python3
"""Lab unit conversions (US conventional <-> SI), eGFR (CKD-EPI 2021) and BMI.

Usage:
  python lab_convert.py convert TEST VALUE UNIT      e.g.  convert glucose 6.1 mmol/L
  python lab_convert.py egfr CREATININE UNIT AGE SEX  e.g.  egfr 88 umol/L 50 F
  python lab_convert.py bmi WEIGHT HEIGHT [--imperial] (kg and cm, or lb and inches)
  python lab_convert.py list

Conversions change units only. Reference ranges differ between labs, ages and sexes: read the
range printed on the person's own report. eGFR uses the 2021 CKD-EPI creatinine equation (no race
term) for adults 18 and over. Standard library only.
"""
import argparse
import sys

# test: (conventional unit, SI unit, factor: SI = conventional * factor)
TESTS = {
    "glucose": ("mg/dL", "mmol/L", 1 / 18.016),
    "cholesterol": ("mg/dL", "mmol/L", 1 / 38.67),   # total, LDL, HDL, non-HDL
    "ldl": ("mg/dL", "mmol/L", 1 / 38.67),
    "hdl": ("mg/dL", "mmol/L", 1 / 38.67),
    "nonhdl": ("mg/dL", "mmol/L", 1 / 38.67),
    "triglycerides": ("mg/dL", "mmol/L", 1 / 88.57),
    "creatinine": ("mg/dL", "umol/L", 88.42),
    "bun-urea": ("mg/dL", "mmol/L", 0.357),        # BUN mg/dL to urea mmol/L
    "calcium": ("mg/dL", "mmol/L", 0.2495),
    "hemoglobin": ("g/dL", "g/L", 10.0),
    "albumin": ("g/dL", "g/L", 10.0),
    "bilirubin": ("mg/dL", "umol/L", 17.1),
    "uric-acid": ("mg/dL", "umol/L", 59.48),
    "vitamin-d": ("ng/mL", "nmol/L", 2.496),       # 25-hydroxyvitamin D
    "b12": ("pg/mL", "pmol/L", 0.738),
    "testosterone": ("ng/dL", "nmol/L", 0.0347),
    "ferritin": ("ng/mL", "ug/L", 1.0),
}
UNIT_ALIASES = {"µmol/l": "umol/L", "umol/l": "umol/L", "mmol/l": "mmol/L", "mg/dl": "mg/dL",
                "g/dl": "g/dL", "g/l": "g/L", "ng/ml": "ng/mL", "nmol/l": "nmol/L", "pg/ml": "pg/mL",
                "pmol/l": "pmol/L", "ng/dl": "ng/dL", "µg/l": "ug/L", "ug/l": "ug/L", "%": "%",
                "mmol/mol": "mmol/mol"}


def norm_unit(u):
    return UNIT_ALIASES.get(u.strip().lower(), u.strip())


def convert(test, value, unit):
    test = test.lower()
    unit = norm_unit(unit)
    if test in ("a1c", "hba1c"):
        if unit == "%":
            return f"HbA1c {value}% (NGSP/DCCT) = {(value - 2.15) * 10.929:.0f} mmol/mol (IFCC)"
        if unit == "mmol/mol":
            return f"HbA1c {value} mmol/mol (IFCC) = {value / 10.929 + 2.15:.1f}% (NGSP/DCCT)"
        return "HbA1c units are % or mmol/mol"
    if test not in TESTS:
        return f"Unknown test '{test}'. Try: list"
    conv, si, f = TESTS[test]
    if unit == conv:
        return f"{test} {value} {conv} = {value * f:.2f} {si}"
    if unit == si:
        return f"{test} {value} {si} = {value / f:.1f} {conv}"
    return f"{test} uses {conv} or {si}"


def egfr(scr, unit, age, sex):
    unit = norm_unit(unit)
    if unit == "umol/L":
        scr = scr / 88.42
    elif unit != "mg/dL":
        return "Creatinine unit must be umol/L or mg/dL"
    if age < 18:
        return "CKD-EPI is for adults; children use other equations (ask the lab or the clinician)."
    female = sex.upper().startswith("F")
    k, a = (0.7, -0.241) if female else (0.9, -0.302)
    val = 142 * min(scr / k, 1) ** a * max(scr / k, 1) ** -1.200 * 0.9938 ** age * (1.012 if female else 1)
    stage = ("G1 (normal or high, if other kidney damage markers)" if val >= 90 else
             "G2 (mildly decreased)" if val >= 60 else "G3a (mildly to moderately decreased)" if val >= 45 else
             "G3b (moderately to severely decreased)" if val >= 30 else "G4 (severely decreased)" if val >= 15
             else "G5 (kidney failure range)")
    return (f"eGFR (CKD-EPI 2021) about {val:.0f} mL/min/1.73 m2: KDIGO category {stage}. "
            "Chronic kidney disease needs a low eGFR or kidney damage for over 3 months, and urine "
            "albumin matters too; one result isn't a diagnosis.")


def bmi(w, h, imperial):
    if imperial:
        val = 703 * w / h ** 2
    else:
        val = w / (h / 100) ** 2
    cat = ("underweight" if val < 18.5 else "healthy range" if val < 25 else "overweight" if val < 30
           else "obesity class 1" if val < 35 else "obesity class 2" if val < 40 else "obesity class 3")
    return (f"BMI {val:.1f}: {cat} (adult WHO categories). BMI doesn't measure body fat or where it sits; "
            "waist size and health markers matter, and some groups use lower cut-offs.")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("convert"); p.add_argument("test"); p.add_argument("value", type=float); p.add_argument("unit")
    p = sub.add_parser("egfr"); p.add_argument("creatinine", type=float); p.add_argument("unit")
    p.add_argument("age", type=float); p.add_argument("sex")
    p = sub.add_parser("bmi"); p.add_argument("weight", type=float); p.add_argument("height", type=float)
    p.add_argument("--imperial", action="store_true")
    sub.add_parser("list")
    a = ap.parse_args()
    if a.cmd == "convert":
        print(convert(a.test, a.value, a.unit))
    elif a.cmd == "egfr":
        print(egfr(a.creatinine, a.unit, a.age, a.sex))
    elif a.cmd == "bmi":
        print(bmi(a.weight, a.height, a.imperial))
    else:
        print("a1c (% or mmol/mol)")
        for t, (c, s, _) in TESTS.items():
            print(f"{t}: {c} <-> {s}")


if __name__ == "__main__":
    main()
