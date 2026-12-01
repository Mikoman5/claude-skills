#!/usr/bin/env python3
"""Decode a 17-character VIN: format, check digit, model year, region and maker.

Usage:
    python vin_decode.py <VIN> [more VINs ...] [--online] [--json]

Offline it reads the VIN's own structure (ISO 3779 / US 49 CFR 565): the world manufacturer
identifier (WMI, characters 1 to 3), the check digit (character 9, required in North America),
the model year (character 10) and the plant and serial number. The maker table is partial.

--online also asks the free NHTSA vPIC service (vpic.nhtsa.dot.gov) for make, model, engine and
body details. That sends the VIN to NHTSA; it works best for vehicles sold in North America.

Standard library only.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

TRANSLIT = {**{str(d): d for d in range(10)},
            "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7, "H": 8,
            "J": 1, "K": 2, "L": 3, "M": 4, "N": 5, "P": 7, "R": 9,
            "S": 2, "T": 3, "U": 4, "V": 5, "W": 6, "X": 7, "Y": 8, "Z": 9}
WEIGHTS = [8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2]
YEAR_CODES = "ABCDEFGHJKLMNPRSTVWXY123456789"  # 30-year cycle starting 1980

# Partial maker table: longest prefix wins. Codes change and are reassigned; treat as a hint.
WMI = {
    "1G1": "Chevrolet (USA)", "1GC": "Chevrolet truck (USA)", "1GT": "GMC truck (USA)",
    "1G": "General Motors (USA)", "2G": "General Motors (Canada)", "3G": "General Motors (Mexico)",
    "1FT": "Ford truck (USA)", "1FA": "Ford car (USA)", "1FM": "Ford SUV/MPV (USA)",
    "1F": "Ford (USA)", "2F": "Ford (Canada)", "3F": "Ford (Mexico)", "1L": "Lincoln (USA)",
    "1C": "Chrysler group / Stellantis (USA)", "2C": "Chrysler group / Stellantis (Canada)",
    "3C": "Chrysler group / Stellantis (Mexico)", "1J": "Jeep (USA)",
    "1HG": "Honda (USA)", "2HG": "Honda (Canada)", "5FN": "Honda (USA)", "5J6": "Honda (USA)",
    "19X": "Honda (USA)", "19U": "Acura (USA)", "JHM": "Honda (Japan)", "JH4": "Acura (Japan)",
    "JT": "Toyota (Japan)", "2T": "Toyota (Canada)", "4T": "Toyota (USA)", "5T": "Toyota (USA)",
    "JN": "Nissan (Japan)", "1N": "Nissan (USA)", "5N1": "Nissan (USA)", "3N": "Nissan (Mexico)",
    "JM": "Mazda (Japan)", "JF": "Subaru (Japan)", "4S": "Subaru (USA)",
    "JA": "Mitsubishi or Isuzu (Japan)",
    "KMH": "Hyundai (Korea)", "KM": "Hyundai (Korea)", "KN": "Kia (Korea)", "5NP": "Hyundai (USA)",
    "5XY": "Kia or Hyundai (USA)",
    "WBA": "BMW (Germany)", "WBS": "BMW M (Germany)", "WBY": "BMW i (Germany)", "5UX": "BMW (USA)",
    "WDD": "Mercedes-Benz (Germany)", "WDB": "Mercedes-Benz (Germany)",
    "W1K": "Mercedes-Benz (Germany)", "W1N": "Mercedes-Benz SUV (Germany)",
    "4JG": "Mercedes-Benz (USA)",
    "WVW": "Volkswagen (Germany)", "WVG": "Volkswagen SUV/MPV (Germany)",
    "3VW": "Volkswagen (Mexico)", "1VW": "Volkswagen (USA)",
    "WAU": "Audi (Germany)", "WA1": "Audi SUV (Germany)", "WP0": "Porsche (Germany)",
    "WP1": "Porsche SUV (Germany)", "TMB": "Skoda (Czechia)", "VSS": "SEAT (Spain)",
    "VF1": "Renault (France)", "VF3": "Peugeot (France)", "VF7": "Citroen (France)",
    "UU1": "Dacia (Romania)", "ZFA": "Fiat (Italy)", "ZAR": "Alfa Romeo (Italy)",
    "ZFF": "Ferrari (Italy)", "ZHW": "Lamborghini (Italy)",
    "SAJ": "Jaguar (UK)", "SAL": "Land Rover (UK)", "SCC": "Lotus (UK)",
    "YV1": "Volvo car (Sweden)", "YV4": "Volvo SUV (Sweden)",
    "5YJ": "Tesla (USA)", "7SA": "Tesla (USA)", "LRW": "Tesla (China)", "XP7": "Tesla (Germany)",
}

# First-character regions (ISO 3780, approximate; individual codes are assigned more finely).
REGION = [("ABCDEFGH", "Africa"), ("JKLMNPR", "Asia"), ("STUVWXYZ", "Europe"),
          ("12345", "North America"), ("67", "Oceania (and some newer North American codes)"),
          ("89", "South America")]
COUNTRY_HINT = {"1": "United States", "4": "United States", "5": "United States", "2": "Canada",
                "3": "Mexico (mostly)", "J": "Japan", "K": "South Korea (mostly)", "L": "China",
                "W": "Germany", "Z": "Italy (mostly)", "S": "United Kingdom (SA to SM) or other",
                "V": "France or Spain (mostly)", "Y": "Sweden, Finland or Belgium (mostly)"}


def clean(vin):
    return "".join(ch for ch in vin.upper() if ch.isalnum())


def check_digit(vin):
    total = sum(TRANSLIT[c] * w for c, w in zip(vin, WEIGHTS))
    r = total % 11
    return "X" if r == 10 else str(r)


def model_year(vin):
    code = vin[9]
    if code not in YEAR_CODES:
        return None, []
    i = YEAR_CODES.index(code)
    candidates = [1980 + i, 2010 + i]
    # North American light vehicles: a letter in position 7 means the 2010-2039 cycle.
    if vin[0] in "12345":
        return (2010 + i if vin[6].isalpha() else 1980 + i), candidates
    return None, candidates


def maker(vin):
    for n in (3, 2):
        if vin[:n] in WMI:
            return WMI[vin[:n]]
    return None


def region(vin):
    for chars, name in REGION:
        if vin[0] in chars:
            return name
    return "unknown"


def decode(raw):
    vin = clean(raw)
    out = {"input": raw, "vin": vin, "problems": []}
    if len(vin) != 17:
        out["problems"].append(f"{len(vin)} characters; a modern VIN (1981 and later) has 17. "
                               "Older or some non-North-American vehicles may use other formats.")
        return out
    bad = [c for c in vin if c in "IOQ"]
    if bad:
        out["problems"].append("contains I, O or Q, which VINs never use: probably a misread 1, 0 "
                               "or a typo")
    if any(c not in TRANSLIT for c in vin if c not in "IOQ"):
        out["problems"].append("contains characters outside A-Z and 0-9")
    out["wmi"] = vin[:3]
    out["descriptor"] = vin[3:8]
    out["plant"] = vin[10]
    out["serial"] = vin[11:]
    out["maker_hint"] = maker(vin)
    out["region"] = region(vin)
    out["country_hint"] = COUNTRY_HINT.get(vin[0])
    year, cands = model_year(vin)
    out["model_year"] = year
    out["model_year_candidates"] = cands
    if not bad and all(c in TRANSLIT for c in vin):
        expected = check_digit(vin)
        out["check_digit"] = {"found": vin[8], "expected": expected, "valid": vin[8] == expected}
        if vin[8] != expected:
            if vin[0] in "12345":
                out["problems"].append(f"check digit is {vin[8]} but should be {expected}: for a "
                                       "North American vehicle this means a typo or an altered VIN")
            else:
                out["problems"].append(f"check digit {vin[8]} doesn't match {expected}; many "
                                       "vehicles built for outside North America don't use it")
    return out


def nhtsa(vin, timeout=15):
    url = f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/{vin}?format=json"
    req = urllib.request.Request(url, headers={"User-Agent": "vin-decode/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.load(r)
    res = (data.get("Results") or [{}])[0]
    keep = ["Make", "Model", "ModelYear", "Trim", "Series", "BodyClass", "DriveType",
            "EngineConfiguration", "EngineCylinders", "DisplacementL", "EngineModel",
            "FuelTypePrimary", "ElectrificationLevel", "TransmissionStyle", "PlantCountry",
            "PlantCity", "Manufacturer", "GVWR", "ErrorText"]
    return {k: res[k] for k in keep if res.get(k) not in (None, "", "Not Applicable")}


def show(d):
    lines = [f"VIN {d['vin'] or d['input']}"]
    if "wmi" in d:
        lines.append(f"  maker (WMI {d['wmi']}): {d['maker_hint'] or 'not in the offline table'}"
                     f"; region: {d['region']}" + (f" ({d['country_hint']})" if d["country_hint"] else ""))
        if d["model_year"]:
            lines.append(f"  model year: {d['model_year']}")
        elif d["model_year_candidates"]:
            a, b = d["model_year_candidates"]
            lines.append(f"  model year: {a} or {b} (the code repeats every 30 years)")
        if "check_digit" in d:
            c = d["check_digit"]
            lines.append(f"  check digit: {'valid' if c['valid'] else 'does not match'}")
        lines.append(f"  descriptor (model, body, engine codes): {d['descriptor']}; plant: {d['plant']}; "
                     f"serial: {d['serial']}")
    for p in d["problems"]:
        lines.append(f"  ! {p}")
    if d.get("nhtsa"):
        lines.append("  NHTSA vPIC:")
        for k, v in d["nhtsa"].items():
            lines.append(f"    {k}: {v}")
    if d.get("nhtsa_error"):
        lines.append(f"  NHTSA lookup failed: {d['nhtsa_error']}")
    return "\n".join(lines)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("vins", nargs="+")
    ap.add_argument("--online", action="store_true", help="also query NHTSA vPIC (sends the VIN to NHTSA)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    results = []
    for raw in a.vins:
        d = decode(raw)
        if a.online and len(d["vin"]) == 17:
            try:
                d["nhtsa"] = nhtsa(d["vin"])
            except (urllib.error.URLError, TimeoutError, ValueError, OSError) as e:
                d["nhtsa_error"] = str(e)
        results.append(d)
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        print("\n\n".join(show(d) for d in results))


if __name__ == "__main__":
    main()
