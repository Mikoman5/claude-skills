# Airspace and navigation: classes, VFR and IFR, charts, NOTAMs, VOR, GNSS, PBN, transponders

Last checked: December 2026. How airspace is classified in Canada, the US, the UK and the EU, VFR weather
minima by class, speed and altitude rules, charts and NOTAMs, navigation from pilotage to RNP, approach
types, and transponder and ADS-B rules, with worked wind-triangle examples. This is a study and planning
aid, not a flight briefing. **ATC instructions, the current charts and the country's AIP (Aeronautical
Information Publication) win** over anything here; airspace changes every 56 days on the AIRAC cycle.

## The ICAO classes

ICAO Annex 11 defines seven classes. Each state chooses which to use and may change details.

| Class | Flights allowed | ATC separation | Clearance needed | Typical use |
|---|---|---|---|---|
| **A** | IFR only (VFR only with special authorisation) | All aircraft | Yes | High-level airways and upper airspace |
| **B** | IFR and VFR | All aircraft | Yes | Busy terminal areas (US), Canada's mid-level airspace |
| **C** | IFR and VFR | IFR from IFR and from VFR; VFR gets traffic information on VFR | Yes (US: two-way radio contact only) | Busy terminal areas, UK upper airspace |
| **D** | IFR and VFR | IFR from IFR only; traffic information to all | Yes (US and Canada: two-way radio contact) | Control zones around towered airports |
| **E** | IFR and VFR | IFR from IFR only | IFR yes, VFR no | Controlled airspace for IFR in the open |
| **F** | IFR and VFR | Advisory to IFR where practical | No | Rarely used; Canada uses "F" for special-use areas |
| **G** | IFR and VFR | None | No | Uncontrolled airspace near the ground |

## By country

| | Canada | US | UK | EU (SERA states) |
|---|---|---|---|---|
| Rules | CARs Part VI (601.01 to 601.09); Designated Airspace Handbook; TC AIM RAC 2 | 14 CFR Part 71 and Part 91; FAA AIM chapter 3 | UK SERA, Air Navigation Order 2016, UK AIP ENR 1.4, CAP 774 for UK flight information services | Regulation (EU) 923/2012 (SERA) and each state's AIP |
| Class A | From the base of high-level controlled airspace (18,000 ft ASL in the Southern Control Area, FL230 Northern, FL270 Arctic) or 700 ft AGL if higher, up to FL600. IFR only | 18,000 ft MSL to FL600. IFR only | Airways and many terminal areas at low and medium level. IFR only | Varies by state |
| Class B | Low-level controlled airspace above 12,500 ft ASL or the MEA, whichever is higher, up to 18,000 ft, plus some terminal areas. VFR ("CVFR") needs a clearance and a flight plan | Major airports' "upside-down wedding cake", usually surface to 10,000 ft MSL. Clearance needed: "cleared into the Class Bravo" | Not used | Rare |
| Class C | Major terminal areas and control zones. **VFR needs a clearance** (CAR 601.08); becomes E when the unit is closed | Busy airports: typically 5 NM core surface to 4,000 ft AGL and 10 NM shelf from 1,200 ft. Two-way radio contact before entry | Above FL195 (upper airspace) | Common for terminal areas |
| Class D | Control zones and terminal areas; **two-way radio contact before entry** (CAR 601.09); becomes E when closed | Towered airports: typically surface to 2,500 ft AGL. Two-way contact | Most control zones and some terminal areas | Common |
| Class E | Controlled airspace with no VFR requirement; control-area extensions, some control zones at airports with flight service | Large areas, often from 700 or 1,200 ft AGL, and from 14,500 ft MSL up (outside other classes) | A few areas; check the UK AIP | Common |
| Class F | Special-use airspace: restricted (CYR), advisory (CYA), danger (CYD) | Not used | Not in use | Some states |
| Class G | Uncontrolled | Uncontrolled | Open FIR; UK flight information services (Basic, Traffic, Deconfliction) available on request | Uncontrolled |

**Special-use airspace** sits on top of classes: restricted, prohibited and danger areas, military
operating areas (US MOAs), temporary restrictions (US TFRs, Canada and UK restricted areas by NOTAM).
In Canada, check RAC 2.8.6 of the TC AIM and the Designated Airspace Handbook for the current types.

**UK specifics.** Aerodrome Traffic Zones (ATZ) at many airfields (generally 2 NM radius, 2.5 NM for longer
runways, to 2,000 ft above the aerodrome): contact the aerodrome before entering. **Transponder Mandatory
Zones (TMZ)** and **Radio Mandatory Zones (RMZ)**. Use **7000** when not receiving a service and listen on
a published frequency monitoring code frequency where one exists; **SafetyCom 135.480 MHz** at aerodromes
without their own frequency (check the UK AIP).

## VFR weather minima

### US (14 CFR 91.155)

| Airspace | Visibility | Cloud clearance |
|---|---|---|
| Class B | 3 SM | Clear of clouds |
| Class C, D, and E below 10,000 ft MSL | 3 SM | 500 ft below, 1,000 ft above, 2,000 ft horizontal |
| Class E at or above 10,000 ft MSL | 5 SM | 1,000 below, 1,000 above, 1 SM horizontal |
| Class G, 1,200 ft AGL or less, day (aeroplanes) | 1 SM | Clear of clouds |
| Class G, 1,200 ft AGL or less, night | 3 SM | 500 / 1,000 / 2,000 (1 SM clear of clouds allowed in the traffic pattern within ½ SM of the runway) |
| Class G, above 1,200 ft AGL and below 10,000 MSL | Day 1 SM, night 3 SM | 500 / 1,000 / 2,000 |
| Class G, above 1,200 ft AGL and at or above 10,000 MSL | 5 SM | 1,000 / 1,000 / 1 SM |

In surface areas of Class B, C, D or E: **ceiling at least 1,000 ft and ground visibility at least 3 SM**
to operate VFR beneath the ceiling, take off, land or enter the pattern. **Special VFR** (91.157): ATC
clearance, clear of clouds, 1 SM visibility; at night only for an instrument-rated pilot in an
IFR-equipped aircraft.

### Canada (CARs 602.114 to 602.117)

| Airspace | Visibility | Distance from cloud |
|---|---|---|
| Controlled | 3 SM flight visibility | 500 ft vertically, 1 SM horizontally |
| Control zone (additional) | Ground visibility 3 SM when reported | Not below 500 ft AGL except to take off or land |
| Uncontrolled, at or above 1,000 ft AGL | Day 1 SM, night 3 SM | 500 ft vertically, 2,000 ft horizontally |
| Uncontrolled, below 1,000 ft AGL, aeroplane | Day 2 SM (unless an air operator certificate allows otherwise), night 3 SM | Clear of cloud |
| Uncontrolled, below 1,000 ft AGL, helicopter | Day 1 SM, night 3 SM | Clear of cloud |

In a control zone, staying 500 ft below cloud and at least 500 ft above the ground means you need
a ceiling of about 1,000 ft above the ground in practice.

Always with visual reference to the surface. **Special VFR** in a control zone (602.117): ATC
authorisation, clear of cloud, visual reference to the surface, flight visibility 1 SM (helicopters
½ SM). **VFR over-the-top** (602.116) is allowed by day only with 1,000 ft clearance from cloud, 5 SM
visibility, and a destination forecast with no broken or overcast layer below 3,000 ft above the planned
altitude, among other conditions.

### EU and UK (SERA.5001 and SERA.5005)

| Altitude band | Classes | Visibility | Distance from cloud |
|---|---|---|---|
| At or above 10,000 ft AMSL | All | 8 km | 1,500 m horizontally, 1,000 ft vertically |
| Below 10,000 ft and above 3,000 ft AMSL (or 1,000 ft above terrain, whichever is higher) | All | 5 km | 1,500 m, 1,000 ft |
| At or below 3,000 ft AMSL (or 1,000 ft above terrain, whichever is higher) | A to E | 5 km | 1,500 m, 1,000 ft |
| Same | F and G | 5 km | Clear of cloud, surface in sight |

- **Reduced visibility**: in the EU, a competent authority may allow down to 1,500 m (helicopters 800 m)
  in F and G at 140 kt IAS or less; check the state's AIP. **The UK** has written this into its version:
  in Class F or G, by day, at or below 3,000 ft AMSL (or 1,000 ft above terrain), at 140 kt or less,
  **1,500 m**; and in Class D, by day, same height and speed, **clear of cloud with the surface in sight
  and 5 km** (1,500 m for helicopters).
- **Control zones**: no VFR takeoff, landing or entry into the ATZ or circuit if the **ceiling is below
  1,500 ft or ground visibility below 5 km**, without a special VFR clearance (SERA.5005(b)).
- **Special VFR** (SERA.5010): day only unless permitted, clear of cloud, surface in sight, flight
  visibility 1,500 m (helicopters 800 m), 140 kt or less; ATC won't clear it below 1,500 m ground
  visibility (800 m helicopters) or a 600 ft ceiling.
- **Night VFR**: ceiling at least 1,500 ft, no reduced visibility, continuous sight of the surface at or
  below 3,000 ft, and a flight plan when leaving the aerodrome's vicinity (SERA.5005(c)). VFR is not
  allowed above FL195 except in reserved or authorised airspace.

## Speed limits

| | Canada (CAR 602.32) | US (14 CFR 91.117) | EU and UK (SERA, Appendix 4) |
|---|---|---|---|
| General | 250 KIAS below 10,000 ft ASL | 250 KIAS below 10,000 ft MSL | 250 KIAS below FL100 for VFR in C to G and IFR in D to G (not in A or B) |
| Near airports | 200 KIAS below 3,000 ft AGL within 10 NM of a controlled aerodrome unless ATC authorises | 200 KIAS at or below 2,500 ft AGL within 4 NM of the primary Class C or D airport; 200 KIAS under Class B or in a VFR corridor | As published |

If the aircraft's minimum safe speed is higher, it may fly at that speed (all three).

## Cruising altitudes

- **US** (91.159): VFR above 3,000 ft AGL and below 18,000 ft MSL: **magnetic course 000 to 179°: odd
  thousands + 500** (3,500, 5,500); **180 to 359°: even thousands + 500**. IFR uses whole thousands
  (91.179).
- **Canada** (602.34): same pattern by **magnetic track in Southern Domestic Airspace and true track in
  Northern Domestic Airspace**, for VFR above 3,000 ft AGL and for IFR.
- **EU** (SERA.5015 and Appendix 3): semicircular table unless the AIP says otherwise; check the state.
- **UK**: IFR outside controlled airspace above the transition altitude uses the semicircular rule; VFR
  pilots are encouraged to follow it.

**Altimeter settings**: North America uses 29.92 inHg above 18,000 ft (the transition altitude); Canada
also has "standard pressure regions" in the north where 29.92 is used at all altitudes. The UK and EU set
QNH (hPa) below the transition altitude, which varies by area (often 3,000 to 6,000 ft in the UK, and
5,000 ft or more on the continent; check the AIP).

## Charts and publications

| Need | Canada | US | UK | EU |
|---|---|---|---|---|
| VFR charts | VNC 1:500,000; VTA 1:250,000 (terminal) | Sectional 1:500,000; Terminal Area Charts | CAA 1:500,000 and 1:250,000 | National ICAO charts |
| Aerodrome data | Canada Flight Supplement (CFS); Water Aerodrome Supplement | Chart Supplement | UK AIP AD section | National AIP |
| IFR | Canada Air Pilot (CAP), en route LO/HI charts | Terminal Procedures, en route charts | UK AIP | AIP / eAIP |
| Rules and procedures | TC AIM (published twice a year) | FAA AIM | UK AIP, CAP 413 (radiotelephony) | AIP |
| Sources | navcanada.ca (aeronautical information products) | faa.gov aeronav | NATS AIS (nats-uk.ead-it.com) | Eurocontrol EAD and national AIS |

**NOTAMs** (notices to air missions) carry temporary changes: closed runways, unserviceable navaids, new
obstacles, airspace activations, TFRs. Checking all applicable NOTAMs before flight is part of the
pre-flight duty in every country (for example 14 CFR 91.103 and CAR 602.71). Read the full text and the
validity times (UTC); reading them on a photo is covered in `documents-photos.md`.

## Navigation methods

**Pilotage**: following ground features on the chart. **Dead reckoning (DR)**: heading, speed and time
from a known point, corrected for wind.

**The wind triangle**
- Crosswind component = wind speed × sin(angle between wind and track).
- Headwind component = wind speed × cos(angle).
- Wind correction angle (WCA) ≈ asin(crosswind / TAS), or about crosswind × 60 / TAS in degrees.
- Groundspeed ≈ TAS × cos(WCA) - headwind component.

**Worked example.** True course 090°, wind from 030° true at 20 kt, TAS 100 kt. Angle = 60°.
- Crosswind = 20 × sin 60° = 20 × 0.866 = **17.3 kt** from the left.
- WCA = asin(17.3/100) = **10° left**, so true heading = **080°**.
- Headwind = 20 × cos 60° = **10 kt**; groundspeed = 100 × cos 10° - 10 = 98.5 - 10 = **88.5 kt**.
- With magnetic variation 15° W (about right for Montreal; check the chart): magnetic heading =
  080 + 15 = **095°** ("east is least, west is best": subtract east variation, add west). Then apply the
  compass deviation card.

**Rules of thumb**
- **1 in 60**: 1° off track for 60 NM puts you 1 NM off. If you're 3 NM off after 30 NM, you're 6° off;
  to regain track at the same distance again, turn 12°.
- Time = distance / groundspeed. 88.5 kt over 120 NM = 1.36 h = **1 h 21 min**.
- Every 6 minutes = one tenth of an hour.

**Radio navigation**
- **VOR** (VHF omnidirectional range, 108.00 to 117.95 MHz) gives a radial; **DME** gives slant-range
  distance. Check accuracy for IFR (US: VOR check within 30 days, 14 CFR 91.171). VORs are being thinned
  out: the FAA's VOR Minimum Operational Network and NAV CANADA's navaid modernisation keep a backbone.
- **NDB/ADF** is being decommissioned in many places but still found in Canada's north and abroad.
- **ILS**: localizer (lateral) and glideslope (vertical, typically 3°). Category I to III by minima.

**GNSS and PBN (performance-based navigation)**
- GNSS includes GPS, Galileo, GLONASS and BeiDou; augmentation by **SBAS** (WAAS in North America, EGNOS in
  Europe) gives approach-grade vertical guidance.
- **RNAV X** means the system keeps you within X NM 95% of the time; **RNP X** adds on-board monitoring
  and alerting. Examples: RNAV 1 for SIDs and STARs, RNP APCH for approaches, RNP AR for tailored
  approaches requiring special authorisation, RNP 4 and RNP 10 oceanic.
- **RNP approach minima lines**: **LPV** (SBAS vertical guidance, minima down to 200 ft in many cases),
  **LNAV/VNAV** (barometric or SBAS vertical), **LP** (SBAS lateral only), **LNAV** (lateral only,
  non-precision). The aircraft, receiver and pilot must be approved for the line used.
- **GNSS interference and spoofing** are a growing problem, especially near conflict zones; watch for
  NOTAMs and ICAO/EASA bulletins, cross-check with other sources, and know how to revert to conventional
  navigation.
- An **IFR-approved** GNSS installation needs a current database (28-day AIRAC); a tablet GPS is a
  situational-awareness aid unless approved otherwise.

## Approach types and categories

| Type | Vertical guidance | Examples |
|---|---|---|
| Precision approach | Yes, ground-based or certified equivalent | ILS, GLS (GBAS), PAR |
| APV (approach with vertical guidance) | Yes, from GNSS or baro | LPV, LNAV/VNAV |
| Non-precision approach | No | LNAV, LP, VOR, NDB, localizer-only |

**Approach categories** by VAT (1.3 × VS0, or VREF): **A** below 91 kt, **B** 91 to 120, **C** 121 to
140, **D** 141 to 165, **E** 166 to 210 (ICAO PANS-OPS). They set circling radii and minima.

## Transponders and ADS-B

**Codes**

| Code | Meaning |
|---|---|
| 7500 | Unlawful interference (hijack) |
| 7600 | Radio failure |
| 7700 | Emergency |
| 1200 | VFR, US; VFR at or below 12,500 ft ASL, Canada |
| 1400 | VFR above 12,500 ft ASL, Canada |
| 7000 | VFR conspicuity, UK and EU (SERA.13005), when not receiving a service |
| 2000 | No code assigned (ICAO default, entering surveillance airspace; Canada IFR in high-level airspace without an assigned code) |

When changing codes, avoid passing through 7500, 7600 or 7700 (TC AIM COM). Keep Mode C (altitude) on
unless ATC says otherwise.

**Equipment rules**

| | Transponder | ADS-B Out |
|---|---|---|
| **US** | Mode C (or S) required in Class A, B and C; within 30 NM of Class B primary airports ("Mode C veil") up to 10,000 ft MSL; above Class B and C to 10,000 ft; and in the 48 states at or above 10,000 ft MSL (excluding at or below 2,500 ft AGL) (14 CFR 91.215) | Required since **1 January 2020** in Class A (1090ES), and in Class B, C, the Mode C veil, above B and C, and in Class E at or above 10,000 ft MSL except at or below 2,500 ft AGL (1090ES or UAT below FL180) (14 CFR 91.225). Exemptions for aircraft without an engine-driven electrical system, gliders and balloons in some areas |
| **Canada** | Required in all **Class A, B and C**, and in Class D or E designated as transponder airspace (CAR 601.03, 605.35) | NAV CANADA's space-based ADS-B **performance mandate**: Class A since **10 August 2023**, Class B since **16 May 2024**; Classes C, D and E **no earlier than 2028** (AIC 26/23 and navcanada.ca). It needs a 1090ES transponder with an antenna that space-based receivers can see (top-mounted or diversity) |
| **UK** | Mode S required in much UK controlled airspace (with some VFR exceptions) and in TMZs; check UK AIP GEN 1.5 and ENR 1.6 | Not mandated for light aircraft; electronic conspicuity devices encouraged (CAP 1391) |
| **EU** | Mode S Elementary Surveillance widely required for IFR and many VFR flights by state rules (Regulation (EU) 2023/1770, which replaced 1207/2011 in 2023) | ADS-B Out (1090ES) for IFR aircraft above 5,700 kg or faster than 250 kt TAS, under Regulation (EU) 2023/1770 (the UK keeps the retained 1207/2011) |

Installation and approvals are covered in `systems-avionics.md`.

## Other rules worth knowing

- **Canada**: a VFR flight plan or flight itinerary is required for any flight beyond **25 NM** of the
  departure aerodrome (CAR 602.73); flights between Canada and another state need a flight plan.
  Monitor **126.7 MHz** en route outside mandatory frequency areas and broadcast intentions; at
  uncontrolled aerodromes use the published MF (mandatory frequency) or ATF.
- **US**: VFR flight plans are optional but recommended; at non-towered airports use the CTAF.
- **UK**: flight plans required for flights crossing an FIR boundary or into controlled airspace in some
  cases (see the UK AIP ENR 1.10).
- **Cross-border**: a flight between countries needs a flight plan, customs notice (eAPIS in the US, CANPASS
  in Canada, General Aviation Report in the UK) and the right documents.

Related files: `weather.md`, `flight-operations.md` (radio, fuel, minima), `emergencies-safety.md`,
`systems-avionics.md`, `drones.md` (drone airspace), `air-traffic-control.md`.
