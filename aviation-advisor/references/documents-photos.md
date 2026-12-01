# Reading aviation documents and photos: logbooks, records, weather, charts, panels, damage, licences

Last checked: December 2026. How to read the photos and documents people share: pilot and
maintenance logbooks, release certificates, METAR and TAF screenshots, charts and approach plates,
instrument panels, aircraft identification, damage and corrosion photos, and licences and
certificates. It explains what to look for and what a photo can't show. A reading of a photo is
never an inspection, an airworthiness decision, a flight briefing or legal verification: only the
right licence holder, looking at the aircraft or the original record, can sign or decide.

## General approach for any image or document

1. **Identify what it is** before interpreting: country, regulator, document type, date, aircraft or
   person it refers to.
2. **Read it literally first**, then explain. Quote fields as they appear and decode abbreviations.
3. **State what can't be seen:** cropped edges, illegible handwriting, glare, missing pages,
   missing dates or signatures.
4. **Protect privacy:** licence numbers, dates of birth, addresses, medical details and full
   registration ownership details shouldn't be repeated back unnecessarily. Suggest the person
   blurs them before posting anywhere.
5. **Hand off where it matters:** an engineer for anything about airworthiness, an examiner or
   regulator for licence questions, the official weather and NOTAM services for flight decisions.

## Pilot logbooks

### What a pilot logbook shows

| Column (common names) | Meaning |
|---|---|
| Date | Day of the flight (some logs use UTC) |
| Aircraft type and registration | For example C172, C-GABC |
| Route / from, to | Airport codes (ICAO four-letter, such as CYUL for Montreal-Trudeau, KJFK, EGLL; or local identifiers) |
| Departure and arrival times, or total | Block or flight time; check which the log uses |
| PIC, dual, solo, co-pilot (SIC), instructor | Who was doing what |
| Day, night | Night time is counted separately |
| Cross-country | Definitions differ by country and by what the time is for |
| Actual and simulated instrument, approaches | Instrument currency and rating requirements |
| Landings (day, night) | For passenger-carrying currency |
| Simulator / FSTD | Training device time, logged separately |
| Remarks and endorsements | Instructor signatures, exercises, sign-offs |

When checking totals for a licence application or job: add each column page by page, check carried
forward totals, confirm instructor signatures and licence numbers where required, and match the
rules for what counts (for example US cross-country for the private certificate is defined in 14
CFR 61.1; Canada and the EU use their own definitions). A logbook total that can't be supported
page by page is a common reason applications stall. Falsifying a logbook is a serious offence
everywhere. Use `pilot-licences.md` for the requirements the totals are checked against.

Digital logbooks are accepted in all four regions if they are accurate and retrievable; regulators
may still ask for signed entries or printouts for some training records.

## Aircraft maintenance records

### Which records exist

| Region | Main records |
|---|---|
| **Canada** | **Journey log** (CAR 605.94) carried on board: flights, air time, defects; **technical records**: airframe, engine and propeller logbooks (CAR 605.92 to 605.96); every maintenance task ends with a **maintenance release** signed under CAR 571.10 by an appropriately licensed AME or authorised person |
| **US** | Airframe, engine and propeller logbooks; entries under **14 CFR 43.9** (maintenance, preventive maintenance, alterations) and **43.11** (inspections, including annual and 100-hour); owner records required by **91.417** (including AD status and life-limited parts); **Form 337** for major repairs and alterations |
| **UK and EU** | Aircraft continuing airworthiness record system; release to service under Part-ML (ML.A.801) for light aircraft or a **certificate of release to service (CRS)** under Part-145 and Part-CAMO; technical log for commercial operators; airworthiness review certificate (ARC) |
| **All** | Parts come with release paperwork: **EASA Form 1**, **FAA Form 8130-3**, **Transport Canada Form One** (authorised release certificates) |

### What a good maintenance entry contains

- Date, and aircraft total time (and engine or prop time) at the time of work.
- A clear description of the work.
- Reference to **approved or acceptable data**: maintenance manual chapter, AD number, service
  bulletin, STC, structural repair manual section.
- Parts used, with part and serial numbers where relevant.
- The release or return-to-service statement, signature, licence or certificate number and, for
  organisations, approval number.

### Red flags when reviewing records (for example at a pre-buy)

| Red flag | Why it matters |
|---|---|
| Gaps in dates or hours | Missing records can mean unknown history or damage |
| Hours that go backward or jump | Possible replaced instrument or recording error; needs explanation |
| AD compliance list missing or not updated | You can't prove recurring ADs were done |
| "Repaired IAW AC 43.13" on major structural work with no 337 or equivalent approval (US) | Major repairs need proper approval and documentation |
| Engine overhauled by an unknown shop, with no paperwork | Time since overhaul can't be trusted |
| Damage history noted but repair not documented | Needs an engineer's assessment |
| Pages photocopied with missing originals | Ask for the originals |
| Signatures without licence numbers | Entry may not meet the rule |

Reviewing records is skilled work. See `aircraft-maintenance.md` and `aircraft-ownership.md`, and
use an independent licensed engineer for any purchase.

## Weather screenshots: METAR, TAF and charts

Read the raw text from the image and decode it in order. The calculator script
`scripts/aviation_calc.py` can decode a METAR and work out crosswind components.

Example METAR (fictional values):

`METAR CYUL 011800Z 24015G25KT 15SM -SHSN BKN025 OVC060 M02/M08 A2992 RMK SC5AC3`

| Group | Reads as |
|---|---|
| CYUL | Montreal-Trudeau |
| 011800Z | Day 01 of the month, 1800 UTC |
| 24015G25KT | Wind from 240 degrees true, 15 kt gusting 25 kt |
| 15SM | Visibility 15 statute miles |
| -SHSN | Light snow showers |
| BKN025 OVC060 | Broken cloud at 2,500 ft above the airport (the ceiling), overcast at 6,000 ft |
| M02/M08 | Temperature minus 2 °C, dew point minus 8 °C |
| A2992 | Altimeter 29.92 inHg (Europe: Q1013 means 1013 hPa) |
| RMK SC5AC3 | Remarks (Canada): stratocumulus 5 oktas, altocumulus 3 oktas (cloud types and opacity by layer) |

Points to watch in screenshots: the time stamp (an old METAR is history), whether it's a METAR or
a TAF (forecast periods like FM, TEMPO, BECMG, PROB30), the units (statute miles in North America,
metres elsewhere), and wind direction true in reports but magnetic in ATIS and tower instructions.
For a flight, always get a current official briefing: NAV CANADA's aviation weather site, the US
Aviation Weather Center and flight service, the UK Met Office aviation service, or the national
provider elsewhere. See `weather.md` for full decoding and charts.

## Charts and approach plates

| Chart | Canada | US | UK | EU |
|---|---|---|---|---|
| VFR | VNC (VFR navigation chart, 1:500,000), VTA (VFR terminal area) | Sectional (1:500,000), terminal area chart | 1:500,000 and 1:250,000 charts | ICAO 1:500,000 charts from national providers |
| IFR en route | Low and high altitude charts | IFR en route low and high | En route charts in the AIP and commercial | National AIP and commercial |
| Airports and procedures | Canada Air Pilot (CAP) approach charts; Canada Flight Supplement | Terminal procedures; Chart Supplement | UK AIP AD section | National AIP AD section |

Reading a chart photo: find the edition date first (out-of-date charts aren't legal for
navigation in many cases), then the legend for airspace colours and symbols, elevations (feet above
sea level), frequencies and restricted areas. On an approach plate, read top to bottom: identifier
and frequencies, minimum safe or sector altitudes, the plan view, the profile view with altitudes
at each fix, and the minima table (decision altitude or minimum descent altitude, visibility by
approach category). Explaining a plate is study help, not a briefing for flying it. See
`airspace-navigation.md`.

## Instrument panel photos

### The classic "six pack"

| Position (standard layout) | Instrument | What it shows |
|---|---|---|
| Top left | Airspeed indicator | Indicated airspeed in knots (older aircraft mph) |
| Top centre | Attitude indicator | Pitch and bank |
| Top right | Altimeter | Altitude above sea level on the set pressure (Kollsman window) |
| Bottom left | Turn coordinator or turn and slip | Rate of turn and coordination (ball) |
| Bottom centre | Heading indicator or HSI | Heading; an HSI also shows navigation course |
| Bottom right | Vertical speed indicator | Climb or descent rate in feet per minute |

**Airspeed indicator colour marks (most certified light aircraft):** white arc is the flap
operating range (bottom is the stall speed with flaps, Vso), green arc is the normal operating range
(bottom is clean stall speed, Vs1; top is maximum structural cruising speed, Vno), yellow arc is
caution range (smooth air only), red line is never exceed speed (Vne). Twins add a red line for
minimum control speed with one engine out (Vmc) and a blue line for best single-engine rate of
climb (Vyse).

### Glass cockpits

A **primary flight display (PFD)** puts airspeed tape on the left, attitude in the centre, altitude
tape and vertical speed on the right, heading at the bottom. A **multi-function display (MFD)**
shows the moving map, engine data, traffic, terrain and checklists. When reading a photo, describe
values and any red or yellow annunciations, and note the units.

### Engine gauges

Tachometer (RPM), manifold pressure (piston with constant-speed prop), oil temperature and pressure,
cylinder head and exhaust gas temperatures, fuel quantity and flow; for turbines, torque, ITT or
TOT (turbine temperature), N1 and N2 or Ng and Np (spool and propeller speeds). Red lines and
amber ranges come from the type's flight manual. A reading in the red is a matter for the POH
emergency procedure and an engineer, not a forum.

## Aircraft identification from photos

Use the method in `aircraft-types.md`: registration first (look it up on the national register),
then wing, engine, tail and gear configuration, then details. Be honest about confidence:
"probably a member of this family; the registration would confirm it". Photos taken from the ground
of aircraft overhead are usually best identified with a flight-tracking service using time and
place.

## Damage and corrosion photos

A photo can suggest that something needs inspection. It cannot clear anything. Say so every time,
and point to an appropriately licensed engineer (AME in Canada, A&P or repair station in the US,
Part-66 licensed engineer or Part-145 organisation in the UK and EU) using the manufacturer's
maintenance data or structural repair manual (SRM).

### What to look for and how to describe it

| Seen in photo | Possible meaning | Next step |
|---|---|---|
| White or grey powdery deposits on aluminium | Surface corrosion | Inspect, remove and treat per approved data |
| Blistered or lifted paint, especially along seams and fasteners | Filiform corrosion or corrosion underneath | Inspection, possibly paint removal |
| Layered, flaking or swollen metal along edges | **Exfoliation** corrosion: structural concern | Engineer assessment urgently |
| Small pits, sometimes in rows | Pitting corrosion | Measure depth against limits |
| Dark streaks trailing from rivets ("smoking rivets") | Rivets working loose (fretting) | Inspect the joint |
| Lines radiating from a fastener hole or edge | Possible **crack** | Do not fly until inspected; NDT (non-destructive testing) may be needed |
| Dents, buckles, wrinkles in skin | Impact or overload; wrinkles can mean structure behind has failed | Damage assessment against SRM limits |
| Composite: whitening, bubbling, a dull sound when tapped, soft spots | Delamination, disbond or impact damage | Tap test and NDT by a trained technician |
| Propeller nicks or bends | Erosion or strike | Prop strike usually requires engine and prop inspection per manufacturer |
| Oil streaks, wet areas, stains on the belly | Leaks | Trace the source before flight |
| Bird strike remains | Possible hidden damage | Inspect per the manufacturer's procedure |

Give scale (a coin or ruler in the photo helps), location on the aircraft (station, zone, panel
number if known) and lighting. See `airframes-structures.md` for corrosion types and repair
principles, and `aircraft-maintenance.md` for who may decide.

## Licences, permits and certificates

| Region | What it looks like | Validity notes |
|---|---|---|
| **Canada** | Aviation document booklet with the licence pages, ratings and medical validation; drone pilot certificates are separate | Medical validity depends on licence, age and category; check the CARs' medical validity table |
| **US** | Plastic pilot certificate showing grade and ratings, plus a separate medical certificate (or BasicMed for eligible pilots); drone Remote Pilot Certificate | Certificates don't expire; privileges depend on medical, flight review and currency |
| **UK and EU** | Part-FCL licence in a standard format with numbered fields (Roman numerals); ratings with expiry dates in a section of the licence; separate medical certificate | Ratings need revalidation; medical class and age set validity |

Reading one: name the licence type and level, list ratings and their expiry dates, note the
medical class and its expiry, and flag anything about to lapse. To **verify** that a licence is
real and current, ask the issuing authority: the FAA has a public airmen inquiry search; Transport
Canada, the UK CAA and EU authorities confirm through their licensing offices, usually with the
holder's consent. Never treat a photo as proof of authenticity. See `pilot-licences.md` and
`medical-certification.md`.

## Other common documents

| Document | What to check |
|---|---|
| **Certificate of airworthiness** | Type, serial, category; in most countries it stays valid while the aircraft is maintained to the rules (and, in the EU and UK, has a valid airworthiness review certificate) |
| **Certificate of registration** | Owner and address current; registration marks match the aircraft |
| **Weight and balance report** | Empty weight, empty CG (centre of gravity) and moment, date; it must reflect the current equipment. Recompute loading with `scripts/aviation_calc.py` and the POH envelope |
| **Type certificate data sheet (TCDS)** | Approved models, engines, propellers, limits; published by the certifying authority |
| **AD notices** | Applicability (model, serial range), compliance time, method; check against the aircraft's AD list |
| **NOTAMs** | Effective times in UTC, location, what is affected; decode abbreviations; always get the full current set for a flight |
| **Accident reports** (TSB, NTSB, AAIB, BEA) | Read the findings and the safety actions; preliminary reports are facts, not conclusions |
| **Flight plan forms** | ICAO format items (aircraft identification, rules, type, equipment, route, alternates) |
| **Insurance policy** | Named pilots, hours requirements, territory, use (private or commercial), hull value; check exclusions |

If a document is in French (common in Quebec), translate field by field and keep the official
French term alongside the English, since Transport Canada documents are bilingual and forms are
filed in either language.
