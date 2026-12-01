#!/usr/bin/env python3
"""Aviation calculator: METAR decode, wind components, density altitude, true airspeed,
weight and balance, time-speed-distance and fuel, unit conversions.

Standard library only. For study and planning help: the aircraft's POH/AFM, official weather
briefings and ATC always take precedence.

Examples:
  py aviation_calc.py metar "CYUL 011800Z 24015G25KT 3SM -SN BR BKN012 OVC025 M05/M07 A2992"
  py aviation_calc.py wind --runway 24 --wind 270/15G25
  py aviation_calc.py da --elev 5000 --altimeter 29.92 --temp 30
  py aviation_calc.py tas --cas 120 --pa 8000 --temp 5
  py aviation_calc.py wb --item "Empty,1500,85" --item "Front seats,340,37" --item "Fuel,240,48" --max-weight 2300 --fwd 82.9 --aft 93
  py aviation_calc.py tsd --dist 240 --gs 120 --burn 9.5 --reserve 45
  py aviation_calc.py convert 1013 hPa inHg
"""
import argparse
import math
import re
import sys

NOTE = "Study and planning aid only: use the POH/AFM, an official weather briefing and ATC."

# ---------------------------------------------------------------- standard atmosphere

def pressure_altitude(elev_ft, altimeter):
    """Pressure altitude (ft) from field elevation and altimeter setting (inHg or hPa)."""
    qnh = altimeter * 33.8639 if altimeter < 100 else altimeter  # hPa
    elev_m = elev_ft * 0.3048
    p_station = qnh * (1 - 2.25577e-5 * elev_m) ** 5.25588
    return (1 - (p_station / 1013.25) ** 0.190284) * 145366.45, p_station


def isa_temp(pa_ft):
    return 15.0 - 1.98 * pa_ft / 1000.0


def density_ratio(pa_ft, oat_c):
    p_ratio = (1 - 6.8756e-6 * pa_ft) ** 5.2559
    t_ratio = (oat_c + 273.15) / 288.15
    return p_ratio / t_ratio


def density_altitude(pa_ft, oat_c):
    sigma = density_ratio(pa_ft, oat_c)
    return (1 - sigma ** 0.234969) * 145442.16


# ---------------------------------------------------------------- METAR

DESC = {"MI": "shallow", "PR": "partial", "BC": "patches of", "DR": "low drifting",
        "BL": "blowing", "SH": "showers of", "TS": "thunderstorm", "FZ": "freezing"}
PHEN = {"DZ": "drizzle", "RA": "rain", "SN": "snow", "SG": "snow grains", "IC": "ice crystals",
        "PL": "ice pellets", "GR": "hail", "GS": "small hail or snow pellets",
        "UP": "unknown precipitation", "BR": "mist", "FG": "fog", "FU": "smoke",
        "VA": "volcanic ash", "DU": "dust", "SA": "sand", "HZ": "haze", "PY": "spray",
        "PO": "dust or sand whirls", "SQ": "squalls", "FC": "funnel cloud (tornado or waterspout)",
        "SS": "sandstorm", "DS": "duststorm"}
COVER = {"FEW": "few (1-2 oktas)", "SCT": "scattered (3-4 oktas)",
         "BKN": "broken (5-7 oktas)", "OVC": "overcast (8 oktas)", "VV": "sky obscured, vertical visibility"}
WX_RE = re.compile(r"^(RE)?(\+|-|VC)?(MI|PR|BC|DR|BL|SH|TS|FZ)?((?:%s)*)$" % "|".join(PHEN))


def decode_weather(tok):
    m = WX_RE.match(tok)
    if not m or not (m.group(3) or m.group(4)):
        return None
    recent, inten, desc, phen = m.groups()
    strength = {"+": "heavy", "-": "light"}.get(inten, "")
    names = " and ".join(PHEN[phen[i:i + 2]] for i in range(0, len(phen), 2))
    if desc == "TS" and names:
        words = ["thunderstorm with", strength, names]
    else:
        words = [strength, DESC.get(desc, ""), names]
    text = " ".join(w for w in words if w)
    if inten == "VC":
        text += " in the vicinity"
    if recent:
        text = "recent " + text
    return text


def parse_vis_sm(tok, prev=None):
    """Return statute miles from a US/Canada visibility token, or None."""
    m = re.match(r"^([PM])?(\d+)?(?:/(\d+))?SM$", tok)
    if not m:
        return None
    pm, a, b = m.groups()
    if b:
        val = int(a) / int(b)
    else:
        val = float(a)
    if prev is not None:
        val += prev
    return val, pm


def flight_category(ceiling_ft, vis_sm):
    c = ceiling_ft if ceiling_ft is not None else 99999
    v = vis_sm if vis_sm is not None else 99
    if c < 500 or v < 1:
        return "LIFR"
    if c < 1000 or v < 3:
        return "IFR"
    if c <= 3000 or v <= 5:
        return "MVFR"
    return "VFR"


def metar(raw):
    toks = raw.upper().replace("=", "").split()
    out, ceiling, vis_sm, temp, dew = [], None, None, None, None
    wx_tokens = []
    i = 0
    if toks and toks[0] in ("METAR", "SPECI"):
        out.append("Report type: " + ("special report" if toks[0] == "SPECI" else "routine report"))
        i += 1
    if i < len(toks) and re.match(r"^[A-Z][A-Z0-9]{3}$", toks[i]):
        out.append("Station: " + toks[i])
        i += 1
    rest = toks[i:]
    remarks = []
    j = 0
    while j < len(rest):
        t = rest[j]
        nxt = rest[j + 1] if j + 1 < len(rest) else ""
        if t == "RMK":
            remarks = rest[j + 1:]
            break
        if t in ("BECMG", "TEMPO", "NOSIG"):
            out.append("Trend: " + " ".join(rest[j:]) + ("  (no significant change expected)" if t == "NOSIG" else ""))
            break
        m = re.match(r"^(\d{2})(\d{2})(\d{2})Z$", t)
        if m:
            out.append("Time: day %s, %s:%s UTC" % m.groups())
        elif t == "AUTO":
            out.append("Automated station (no human observer)")
        elif t == "COR":
            out.append("Corrected report")
        elif re.match(r"^(\d{3}|VRB)(\d{2,3})(G(\d{2,3}))?(KT|MPS|KMH)$", t):
            m = re.match(r"^(\d{3}|VRB)(\d{2,3})(G(\d{2,3}))?(KT|MPS|KMH)$", t)
            d, s, _, g, u = m.groups()
            unit = {"KT": "kt", "MPS": "m/s", "KMH": "km/h"}[u]
            if d == "000" and int(s) == 0:
                out.append("Wind: calm")
            else:
                w = "Wind: %s at %d %s" % ("variable" if d == "VRB" else d + "° true", int(s), unit)
                if g:
                    w += ", gusting %d %s" % (int(g), unit)
                out.append(w)
        elif re.match(r"^\d{3}V\d{3}$", t):
            out.append("Wind direction varying between %s° and %s°" % (t[:3], t[4:]))
        elif t == "CAVOK":
            vis_sm = 6.2
            out.append("CAVOK: visibility 10 km or more, no cloud below 5,000 ft or the highest "
                       "minimum sector altitude, no cumulonimbus or towering cumulus, no significant weather")
        elif re.match(r"^\d+$", t) and nxt.endswith("SM") and "/" in nxt:
            v, pm = parse_vis_sm(nxt, prev=int(t))
            vis_sm = v
            out.append("Visibility: %g statute miles" % v)
            j += 1
        elif parse_vis_sm(t):
            v, pm = parse_vis_sm(t)
            vis_sm = v
            pre = {"P": "more than ", "M": "less than "}.get(pm, "")
            out.append("Visibility: %s%g statute miles" % (pre, v))
        elif re.match(r"^\d{4}(NDV)?$", t):
            metres = int(t[:4])
            vis_sm = metres / 1609.34
            out.append("Visibility: " + ("10 km or more" if metres == 9999 else "%d m" % metres))
        elif re.match(r"^R\d{2}[LRC]?/", t):
            m = re.match(r"^R(\d{2}[LRC]?)/([PM]?\d{4})(?:V([PM]?\d{4}))?(FT)?(?:/?([UDN]))?$", t)
            if m:
                rwy, a, b, ft, tend = m.groups()
                unit = "ft" if ft else "m"
                txt = "Runway visual range, runway %s: %s %s" % (rwy, a.replace("P", "more than ").replace("M", "less than "), unit)
                if b:
                    txt += " varying to %s %s" % (b.replace("P", "more than ").replace("M", "less than "), unit)
                if tend:
                    txt += " (%s)" % {"U": "improving", "D": "getting worse", "N": "no change"}[tend]
                out.append(txt)
            else:
                out.append("Runway report: " + t)
        elif t in ("SKC", "CLR", "NSC", "NCD"):
            out.append({"SKC": "Sky clear", "CLR": "No clouds below 12,000 ft (automated)",
                        "NSC": "No significant cloud", "NCD": "No cloud detected (automated)"}[t])
        elif re.match(r"^(FEW|SCT|BKN|OVC|VV)(\d{3}|///)(CB|TCU|///)?$", t):
            m = re.match(r"^(FEW|SCT|BKN|OVC|VV)(\d{3}|///)(CB|TCU|///)?$", t)
            cov, h, typ = m.groups()
            height = "unknown height" if h == "///" else "{:,} ft above ground".format(int(h) * 100)
            txt = "Cloud: %s at %s" % (COVER[cov], height)
            if typ in ("CB", "TCU"):
                txt += ", %s" % ("CUMULONIMBUS (thunderstorm cloud)" if typ == "CB" else "towering cumulus")
            if cov in ("BKN", "OVC", "VV") and h != "///" and ceiling is None:
                ceiling = int(h) * 100
                txt += "  <- ceiling"
            out.append(txt)
        elif re.match(r"^M?\d{2}/(M?\d{2})?$", t):
            a, b = t.split("/")
            temp = -int(a[1:]) if a.startswith("M") else int(a)
            out.append("Temperature: %d °C (%d °F)" % (temp, round(temp * 9 / 5 + 32)))
            if b:
                dew = -int(b[1:]) if b.startswith("M") else int(b)
                out.append("Dew point: %d °C (%d °F), spread %d °C" % (dew, round(dew * 9 / 5 + 32), temp - dew))
        elif re.match(r"^A\d{4}$", t):
            inhg = int(t[1:]) / 100
            out.append("Altimeter: %.2f inHg (%d hPa)" % (inhg, round(inhg * 33.8639)))
        elif re.match(r"^Q\d{4}$", t):
            hpa = int(t[1:])
            out.append("QNH: %d hPa (%.2f inHg)" % (hpa, hpa / 33.8639))
        elif t == "NSW":
            out.append("No significant weather")
        elif decode_weather(t):
            wx_tokens.append(t)
            out.append("Weather: " + decode_weather(t))
        else:
            out.append("Not decoded: " + t)
        j += 1
    print("\n".join(out))
    if remarks:
        print("Remarks (not decoded): " + " ".join(remarks))
    if ceiling is not None or vis_sm is not None:
        print("\nFlight category (US definitions): %s  (ceiling %s, visibility %s)" % (
            flight_category(ceiling, vis_sm),
            "%d ft" % ceiling if ceiling is not None else "none",
            "%.1f SM" % vis_sm if vis_sm is not None else "not given"))
    if temp is not None and dew is not None and temp - dew <= 3:
        print("Temperature and dew point within 3 °C: watch for fog, low cloud or carburettor icing.")
    if any("FZ" in w for w in wx_tokens):
        print("FREEZING PRECIPITATION OR FOG REPORTED: icing conditions exist now. No takeoff or "
              "flight into it in an aircraft not certified for known icing.")
    elif temp is not None and temp <= 3 and any(p in w for w in wx_tokens for p in ("RA", "DZ", "BR", "FG", "SN")):
        print("Near or below freezing with moisture: icing is possible.")
    if any("TS" in w for w in wx_tokens) or any(
            re.match(r"^(FEW|SCT|BKN|OVC)\d{3}CB$", x) for x in raw.upper().split()):
        print("Thunderstorm or cumulonimbus reported: keep well clear (commonly 20 NM).")
    if (ceiling is not None and ceiling < 1000) or (vis_sm is not None and vis_sm < 3):
        print("Below basic VFR in most control zones (3 SM and a ceiling of about 1,000 ft): "
              "check the minima for the airspace in references/airspace-navigation.md.")
    print("\n" + NOTE)


# ---------------------------------------------------------------- commands

def cmd_wind(a):
    r = a.runway.upper().rstrip("LRC")
    hdg = int(r) * 10 if len(r) <= 2 else int(r)
    m = re.match(r"^(\d{1,3})/(\d{1,3})(?:G(\d{1,3}))?$", a.wind.upper())
    if not m:
        sys.exit("Wind must look like 270/15 or 270/15G25")
    d, s, g = int(m.group(1)), int(m.group(2)), m.group(3)
    if a.var:
        v = re.match(r"^(\d+(?:\.\d+)?)([EW])$", a.var.upper())
        if not v:
            sys.exit("--var looks like 14W or 3E")
        var = float(v.group(1)) * (1 if v.group(2) == "E" else -1)
        d_mag = round((d - var) % 360)
        print("True wind %03d° with %s variation = %03d° magnetic" % (d, a.var.upper(), d_mag))
        d = d_mag
    ang = math.radians((d - hdg + 540) % 360 - 180)
    print("Runway heading %03d°, wind %03d° at %d kt%s" % (hdg, d, s, " gusting %s" % g if g else ""))
    for label, spd in [("Steady", s)] + ([("Gust", int(g))] if g else []):
        head = spd * math.cos(ang)
        cross = spd * math.sin(ang)
        side = "from the right" if cross > 0.05 else "from the left" if cross < -0.05 else ""
        hw = "headwind %.0f kt" % head if head >= 0 else "TAILWIND %.0f kt" % -head
        print("  %s: %s, crosswind %.0f kt %s" % (label, hw, abs(cross), side))
    if not a.var:
        print("Check: runway numbers are magnetic; METAR and TAF winds are true (add --var, e.g. 14W), "
              "ATIS winds magnetic.")
    print("Compare with the aircraft's demonstrated crosswind and your own limits. " + NOTE)


def cmd_da(a):
    pa, _ = pressure_altitude(a.elev, a.altimeter)
    isa = isa_temp(pa)
    da = density_altitude(pa, a.temp)
    print("Pressure altitude: %.0f ft" % pa)
    print("ISA temperature at that altitude: %.1f °C (actual is %+.1f °C from ISA)" % (isa, a.temp - isa))
    print("Density altitude: %.0f ft" % da)
    print("Rule of thumb (PA + 120 ft per °C above ISA): %.0f ft" % (pa + 120 * (a.temp - isa)))
    if da - a.elev > 2000:
        print("The aircraft will perform as if it were %.0f ft higher than the field: longer takeoff "
              "roll, weaker climb. Use the POH performance charts." % (da - a.elev))
    print(NOTE)


def cmd_tas(a):
    sigma = density_ratio(a.pa, a.temp)
    tas = a.cas / math.sqrt(sigma)
    print("Density ratio: %.3f" % sigma)
    print("True airspeed: %.0f kt (from %.0f kt calibrated)" % (tas, a.cas))
    print("Approximation that ignores compressibility: good below about 250 kt. "
          "Rule of thumb: TAS rises about 2% per 1,000 ft. " + NOTE)


def cmd_wb(a):
    rows = []
    for spec in a.item:
        try:
            name, w, arm = [x.strip() for x in spec.split(",")]
            rows.append((name, float(w), float(arm)))
        except ValueError:
            sys.exit("Each --item is NAME,WEIGHT,ARM, e.g. \"Pilot,170,37\"")
    tw = sum(r[1] for r in rows)
    tm = sum(r[1] * r[2] for r in rows)
    print("%-22s %10s %10s %12s" % ("Item", "Weight", "Arm", "Moment"))
    for n, w, arm in rows:
        print("%-22s %10.1f %10.2f %12.1f" % (n, w, arm, w * arm))
    cg = tm / tw
    print("%-22s %10.1f %10.2f %12.1f" % ("TOTAL (takeoff)", tw, cg, tm))
    check(tw, cg, a)
    if a.minus:
        for spec in a.minus:
            n, w, arm = [x.strip() for x in spec.split(",")]
            tw -= float(w)
            tm -= float(w) * float(arm)
        print("%-22s %10.1f %10.2f %12.1f" % ("After burn/drop", tw, tm / tw, tm))
        check(tw, tm / tw, a)
    print("Use the same units throughout (lb and inches, or kg and mm). The POH envelope is a "
          "shape, not just two limits: plot the point on it. " + NOTE)


def check(w, cg, a):
    msgs = []
    if a.max_weight and w > a.max_weight:
        msgs.append("OVER max weight by %.1f" % (w - a.max_weight))
    if a.fwd is not None and cg < a.fwd:
        msgs.append("CG FORWARD of limit by %.2f" % (a.fwd - cg))
    if a.aft is not None and cg > a.aft:
        msgs.append("CG AFT of limit by %.2f (dangerous: reduced stability, possible unrecoverable stall)" % (cg - a.aft))
    if msgs:
        print("   ** " + "; ".join(msgs))
    elif a.max_weight or a.fwd is not None or a.aft is not None:
        print("   within the limits given")


def cmd_tsd(a):
    if a.dist is None and a.time is None:
        sys.exit("Give --dist (nm) or --time (minutes)")
    if a.dist is not None:
        minutes = a.dist / a.gs * 60
        print("Distance %.1f nm at %.0f kt ground speed: %d h %02d min" % (a.dist, a.gs, minutes // 60, round(minutes % 60)))
    else:
        minutes = a.time
        print("%.0f min at %.0f kt: %.1f nm" % (minutes, a.gs, a.gs * minutes / 60))
    if a.burn:
        trip = a.burn * minutes / 60
        res = a.burn * (a.reserve or 0) / 60
        print("Trip fuel: %.1f   Reserve (%d min): %.1f   Total minimum: %.1f  (same unit as --burn)" % (trip, a.reserve or 0, res, trip + res))
        print("Add taxi, climb, alternate and contingency fuel as your rules and the POH require.")
    print(NOTE)


UNITS = {
    "speed": {"kt": 1.0, "km/h": 1 / 1.852, "kmh": 1 / 1.852, "mph": 0.868976, "m/s": 1.943844, "fpm": 0.00987473, "ft/min": 0.00987473},
    "length": {"ft": 0.3048, "m": 1.0, "nm": 1852.0, "km": 1000.0, "sm": 1609.344, "mi": 1609.344, "in": 0.0254, "mm": 0.001},
    "pressure": {"hpa": 1.0, "mb": 1.0, "inhg": 33.8639, "psi": 68.9476, "kpa": 10.0},
    "mass": {"kg": 1.0, "lb": 0.45359237},
    "volume": {"l": 1.0, "usgal": 3.785411784, "gal": 3.785411784, "impgal": 4.54609, "qt": 0.946352946},
}


def cmd_convert(a):
    f, t = a.from_unit.lower(), a.to_unit.lower()
    temps = {"c", "f", "k"}
    if f in temps and t in temps:
        c = {"c": a.value, "f": (a.value - 32) * 5 / 9, "k": a.value - 273.15}[f]
        r = {"c": c, "f": c * 9 / 5 + 32, "k": c + 273.15}[t]
        print("%g %s = %.2f %s" % (a.value, a.from_unit, r, a.to_unit))
        return
    for cat in UNITS.values():
        if f in cat and t in cat:
            print("%g %s = %.4g %s" % (a.value, a.from_unit, a.value * cat[f] / cat[t], a.to_unit))
            return
    if {f, t} <= {"usgal-avgas", "usgal-jeta", "lb"} or f in ("usgal-avgas", "usgal-jeta"):
        dens = {"usgal-avgas": 6.0, "usgal-jeta": 6.7}
        if f in dens:
            print("%g US gal = %.1f lb (typical %.1f lb/US gal; actual varies with temperature)" % (a.value, a.value * dens[f], dens[f]))
            return
    sys.exit("Unknown pair. Units: " + ", ".join(sorted({u for c in UNITS.values() for u in c} | temps | {"usgal-avgas", "usgal-jeta"})))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("metar", help="decode a METAR into plain English")
    s.add_argument("raw")
    s = sub.add_parser("wind", help="headwind and crosswind components")
    s.add_argument("--runway", required=True, help="runway number (24, 06L) or heading (243)")
    s.add_argument("--wind", required=True, help="direction/speed, e.g. 270/15 or 270/15G25")
    s.add_argument("--var", help="magnetic variation to turn a true (METAR) wind magnetic, e.g. 14W")
    s = sub.add_parser("da", help="pressure and density altitude")
    s.add_argument("--elev", type=float, required=True, help="field elevation, ft")
    s.add_argument("--altimeter", type=float, required=True, help="inHg (29.92) or hPa (1013)")
    s.add_argument("--temp", type=float, required=True, help="outside air temperature, °C")
    s = sub.add_parser("tas", help="true airspeed from calibrated airspeed")
    s.add_argument("--cas", type=float, required=True)
    s.add_argument("--pa", type=float, required=True, help="pressure altitude, ft")
    s.add_argument("--temp", type=float, required=True, help="outside air temperature, °C")
    s = sub.add_parser("wb", help="weight and balance")
    s.add_argument("--item", action="append", required=True, help="NAME,WEIGHT,ARM (repeat)")
    s.add_argument("--minus", action="append", help="NAME,WEIGHT,ARM removed in flight (fuel burned)")
    s.add_argument("--max-weight", type=float)
    s.add_argument("--fwd", type=float, help="forward CG limit at this weight")
    s.add_argument("--aft", type=float, help="aft CG limit at this weight")
    s = sub.add_parser("tsd", help="time, speed, distance and fuel")
    s.add_argument("--gs", type=float, required=True, help="ground speed, kt")
    s.add_argument("--dist", type=float, help="distance, nm")
    s.add_argument("--time", type=float, help="time, minutes")
    s.add_argument("--burn", type=float, help="fuel burn per hour (any unit)")
    s.add_argument("--reserve", type=int, help="reserve, minutes")
    s = sub.add_parser("convert", help="unit conversion, e.g. convert 1013 hPa inHg")
    s.add_argument("value", type=float)
    s.add_argument("from_unit")
    s.add_argument("to_unit")
    a = p.parse_args()
    {"metar": lambda: metar(a.raw), "wind": lambda: cmd_wind(a), "da": lambda: cmd_da(a),
     "tas": lambda: cmd_tas(a), "wb": lambda: cmd_wb(a), "tsd": lambda: cmd_tsd(a),
     "convert": lambda: cmd_convert(a)}[a.cmd]()


if __name__ == "__main__":
    main()
