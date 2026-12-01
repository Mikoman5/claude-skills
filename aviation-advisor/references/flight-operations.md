# Flight operations: planning, fuel, minima, alternates, radio, CRM, duty time, passengers, checklists

Last checked: December 2026. How a flight is planned and run: the pre-flight duty, fuel rules and a worked
fuel plan, VFR minima in brief, IFR alternate rules, radio phraseology, crew resource management and
threat and error management, flight and duty time limits, alcohol and oxygen rules, passenger briefings,
dangerous goods basics and checklist discipline, for Canada, the US, the UK and the EU. **The aircraft's
POH/AFM, the operator's approved manuals and ATC instructions take priority** over general guidance; this
is not a flight briefing, an operations manual or a checkride standard. `scripts/aviation_calc.py` does
time, speed, distance and fuel sums.

## The pre-flight duty

Every regime makes the pilot in command responsible for knowing everything relevant to the flight:
CARs 602.71 and 602.72 (Canada), 14 CFR 91.103 (US), and Air Ops NCO.OP.135 and CAT.OP.MPA rules (EU and
UK). In practice, a common memory aid (FAA) is **NWKRAFT**: NOTAMs, Weather, Known ATC delays, Runway
lengths, Alternates, Fuel requirements, Takeoff and landing distances.

**A practical planning sequence**
1. **Pilot**: current, rested, fit (IMSAFE in `emergencies-safety.md`), qualified for the conditions.
2. **Aircraft**: airworthy, documents aboard, inspections and ADs current, equipment for the airspace
   (see `aircraft-maintenance.md`).
3. **Weather**: reports, forecasts, PIREPs, trends along the route and at alternates (`weather.md`).
4. **Route and airspace**: charts, NOTAMs, TFRs and restricted areas, frequencies, minimum altitudes
   (`airspace-navigation.md`).
5. **Performance**: weight and balance, takeoff and landing distances, climb (`aerodynamics-performance.md`).
6. **Fuel**: legal minimum plus your own margin (below).
7. **Flight plan or itinerary**: required in Canada beyond 25 NM from the departure aerodrome
   (CAR 602.73); IFR always; cross-border always.
8. **Brief** passengers and crew.

## Fuel rules

| | VFR day | VFR night | IFR |
|---|---|---|---|
| **Canada** (CAR 602.88) | Destination + **30 min** at normal cruise (helicopters 20 min, day or night) | Destination + **45 min** | Propeller aeroplanes: destination, approach and missed approach, alternate (if required), + **45 min**. Turbojets and helicopters: + **30 min** |
| **US** (14 CFR 91.151, 91.167) | First point of intended landing + **30 min** (rotorcraft 20 min) | + **45 min** | Destination + alternate (if required) + **45 min** (helicopters 30 min) |
| **EU** (Air Ops, fuel/energy scheme from Regulation (EU) 2021/1296) and **UK** (same approach since 30 October 2025) | The rule (NCO.OP.125 for non-commercial) requires a planned **final reserve** chosen by risk: severity of a forced landing and the chance of unexpected delays. The AMC gives the figures to use; check AMC1 NCO.OP.125 (EU) or the UK equivalent | Same | Destination, alternate if required, plus final reserve |

All of them also require allowances for taxi, weather, routing and foreseeable delays (for example
CAR 602.88(5)). Commercial operators follow their own rules (14 CFR 121.639 to 121.645, 135.209 and 135.223; CAR 703
to 705 and their standards; the EU and UK Part-CAT fuel/energy scheme rules), usually with contingency
fuel on top.

**Declaring a fuel state** (ICAO, and written into EU and UK Air Ops): say **"MINIMUM FUEL"** when you're
committed to an aerodrome and any change or delay would make you land with less than final reserve;
declare **"MAYDAY MAYDAY MAYDAY FUEL"** when the fuel you'll have on landing at the nearest suitable
aerodrome is less than final reserve. "Minimum fuel" is not an emergency and gets no priority;
the MAYDAY does.

**Worked fuel plan (VFR day, piston single).** Distance 180 NM; TAS 110 kt; forecast headwind component
15 kt; cruise burn 8.5 US gal/h; taxi and run-up 1.0 gal.
- Groundspeed = 110 - 15 = **95 kt**.
- Time = 180 / 95 = 1.895 h = **1 h 54 min**.
- Trip fuel = 1.895 × 8.5 = **16.1 gal**.
- Reserve (30 min day VFR) = 0.5 × 8.5 = **4.25 gal**.
- Legal minimum at engine start ≈ 1.0 + 16.1 + 4.25 = **21.4 gal** (plus allowance for climb,
  which burns more than cruise; the POH has a time-fuel-distance to climb table).
- **Good practice**: many instructors and operators plan to land with at least **one hour** of fuel in a
  light aircraft, and verify the quantity visually (dipstick or sight gauge) before flight. Gauges in
  older light aircraft are often only required to be accurate when empty. Fuel exhaustion and
  starvation (fuel aboard but not reaching the engine) are both leading accident causes in
  TSB and NTSB data.
- Weight: 21.4 US gal of avgas ≈ 128 lb (6 lb/gal); check it in the weight and balance.

If the wind were a **15 kt tailwind**, GS = 125 kt, time = 1.44 h (1 h 26 min), trip fuel = 12.2 gal.
Don't plan on forecast tailwinds staying.

## VFR minima, in one line each

Full tables in `airspace-navigation.md`.
- **US**: 3 SM and 500 below / 1,000 above / 2,000 horizontal in most controlled airspace below
  10,000 ft; 1,000 ft ceiling and 3 SM in surface areas (91.155).
- **Canada**: 3 SM and 500 ft vertically / 1 SM horizontally in controlled airspace (602.114);
  uncontrolled 1 SM by day above 1,000 ft AGL, 2 SM by day below 1,000 ft AGL for aeroplanes (602.115).
- **EU and UK**: 5 km and 1,500 m / 1,000 ft from cloud below 10,000 ft; control zone needs 1,500 ft
  ceiling and 5 km ground visibility (SERA.5001, SERA.5005).

## IFR alternates

| | When an alternate is needed | Weather an alternate must have |
|---|---|---|
| **US** (14 CFR 91.169) | Unless the destination has an instrument approach and, from 1 hour before to 1 hour after ETA, the forecast is a ceiling of at least **2,000 ft** and visibility at least **3 SM** (the "1-2-3 rule"). Helicopters: ETA to 1 hour after, 1,000 ft (or 400 above minima) and 2 SM | At ETA, the alternate minima published on the procedure, or if none: precision approach **600 ft and 2 SM**; non-precision **800 ft and 2 SM**; no approach: descent from the MEA to landing possible in basic VFR |
| **Canada** (CAR 602.122 and 602.123; minima in the **Canada Air Pilot GEN** "Alternate Aerodrome Weather Minima Requirements", reproduced in TC AIM RAC 3.13.1) | **Always**, unless the Minister authorises otherwise in an air operator certificate or a special authorisation (CAR 602.122). Canada has no US-style 1-2-3 exemption for private IFR | Derived from the number and type of usable approaches (precision, non-precision, RNAV credit), applied to the lowest usable HAT/HAA and visibility. Aerodromes with only an aerodrome advisory forecast or a GFA can qualify under extra conditions (no cloud below 1,000 ft above the lowest usable HAT/HAA, no CB and 3 SM visibility for a GFA). **Use the current CAP GEN table** |
| **EU and UK** | Part-NCO (non-commercial) and Part-CAT (commercial) rules on aerodrome selection: a destination alternate unless the destination weather meets the stated conditions for a period around ETA | Planning minima tables in the rules and AMC, based on the approach type, with margins added to the landing minima. Check the current version: the 2021 fuel/energy scheme renumbered several points |

## Radio phraseology

Standard phraseology is in ICAO Doc 4444 and Annex 10 Volume II, and nationally in the TC AIM COM and RAC
sections and NAV CANADA's phraseology guides, the FAA AIM chapter 4 and FAA Order JO 7110.65, the UK
**CAP 413 Radiotelephony Manual**, and national AIPs in Europe.

- **Structure**: who you're calling, who you are, where you are, what you want. "Montreal Terminal,
  Cessna Golf Alpha Bravo Charlie, over Saint-Hubert, 3,500 feet, request transit to the north."
- **Read back** clearances, runway assignments, hold-short instructions, altimeter settings, headings,
  altitudes, speeds and frequencies. "Roger" means received, not "yes"; "wilco" means will comply.
- **Numbers**: "tree", "fife", "niner"; altitudes in thousands and hundreds; flight levels as digits
  ("flight level one two zero").
- **Differences worth knowing**: the UK uses "QNH" and "flight information service" terms from CAP 774
  (Basic, Traffic, Deconfliction Service); North America says "altimeter" and "flight following" (US) or
  "radar advisories". Canada uses **MF** (mandatory frequency) and **ATF** (aerodrome traffic frequency)
  at uncontrolled aerodromes, and **126.7 MHz** en route. The US uses **CTAF**. Quebec has bilingual
  ATC service at several airports and in the Montreal and Quebec areas.
- **Language**: international radiotelephony requires **ICAO language proficiency level 4 or higher** in
  English (or the language used with the station), endorsed on the licence (ICAO Annex 1).
- **Light gun signals** (ICAO Annex 2, also FAA AIM 4-3-13 and TC AIM):

| Signal | In flight | On the ground |
|---|---|---|
| Steady green | Cleared to land | Cleared for takeoff |
| Flashing green | Return for landing | Cleared to taxi |
| Steady red | Give way and continue circling | Stop |
| Flashing red | Airport unsafe, do not land | Taxi clear of the landing area |
| Flashing white | ICAO and Canada: land at this aerodrome and proceed to the apron (US: not used in flight) | Return to starting point |
| Alternating red and green (US) | Exercise extreme caution | Exercise extreme caution |

Radio failure procedures are in `emergencies-safety.md`.

## CRM and threat and error management

**CRM (crew resource management)** is the use of all available resources (people, equipment,
information) to fly safely. It came from accident investigations in the 1970s (for example Tenerife,
1977, and United 173, 1978) that found working aircraft and capable crews let down by communication,
authority gradients and lost situational awareness. Required training: 14 CFR 121.404 and 135.330
(US), CAR 705 and 704/703 standards (Canada), ORO.FC.115 and 215 (EU and UK). Single-pilot CRM applies to
private flying too.

Core skills: communication and assertiveness (a structured way to speak up: get attention, state concern,
state the problem, propose action, get agreement), workload management, situational awareness, decision
making, and leadership with a flat-enough authority gradient.

**TEM (threat and error management)**, developed with the University of Texas and adopted by ICAO:
- **Threats**: things outside the crew's control (weather, terrain, ATC, aircraft defects, unfamiliar
  airports). Anticipate them in the briefing.
- **Errors**: crew actions that deviate from intention or expectation. Trap them with checklists,
  cross-checks and monitoring.
- **Undesired aircraft states**: wrong speed, altitude, configuration or position. Recognise and recover
  before they become accidents. The **stabilised approach criteria** (by 1,000 ft in IMC or 500 ft in
  VMC for many operators) and a no-fault go-around policy are the classic TEM barriers.

**Decision-making models**: DECIDE (FAA), and FOR-DEC (detect facts, options, risks, decide, execute,
check) common in Europe. They share one idea: separate gathering options from choosing one, and
revisit the decision.

## Flight and duty time limits

| | Key limits (summary; check the full rule for your operation) |
|---|---|
| **US airlines, passenger** (14 CFR Part 117) | Flight time 100 h in any 672 consecutive hours, 1,000 h in 365 days; flight duty period (FDP) 60 h in 168 h and 190 h in 672 h. Unaugmented FDP **9 to 14 h** by start time and number of segments (Table B). Rest at least **10 consecutive hours with 8 hours uninterrupted sleep opportunity** before each FDP; 30 consecutive hours free in any 168 |
| **US cargo and on-demand** | All-cargo carriers may use Part 117 or Part 121 Subparts Q, R and S; Part 135 uses 135.261 to 135.273 |
| **Canada** (CAR 700 Division III, applying to airline, commuter and air taxi operators) | Flight time 112 h in 28 days, 300 h in 90 days, 1,000 h in 365 days, and **8 h in 24 h for single-pilot operations** (700.27). Maximum FDP set by start time and number of flights, up to 13 h unaugmented (700.28). Operators may use a fatigue risk management system instead |
| **EU and UK** (ORO.FTL, Regulation (EU) 83/2014; retained in the UK) | Duty 60 h in 7 days, 110 h in 14 days, 190 h in 28 days; flight time 100 h in 28 days, 900 h per calendar year, 1,000 h in 12 months (ORO.FTL.210). Basic maximum daily FDP **13 h** for 1 to 2 sectors starting 0600 to 1329, reducing with sectors and start time (ORO.FTL.205). Rest at least as long as the preceding duty, minimum **12 h at home base, 10 h away** with an 8-hour sleep opportunity (ORO.FTL.235) |

Private pilots have no legal duty limits, which is exactly why fatigue matters for them. See
`emergencies-safety.md`.

## Alcohol, drugs and oxygen

| | Alcohol | Oxygen (unpressurised, crew) |
|---|---|---|
| **Canada** | No acting as crew within **12 hours** of an alcoholic drink, or while under the influence, or on impairing drugs (CAR 602.03) | Crew and 10% of passengers (at least one) for flight of more than 30 min between 10,000 and 13,000 ft cabin altitude; everyone above 13,000 ft (CAR 605.31, 605.32) |
| **US** | Not within **8 hours**, not under the influence, and below **0.04** alcohol concentration (14 CFR 91.17). Many operators and the FAA recommend much longer | Required crew above 12,500 ft cabin altitude for flight time over 30 min there; crew at all times above 14,000 ft; oxygen provided for every occupant above 15,000 ft (14 CFR 91.211) |
| **UK** | Prescribed limits for aviation functions in the Railways and Transport Safety Act 2003 are lower than for driving | Air Ops NCO.OP.190 and the operator's rules |
| **EU** | Air Ops rules and national law; operators test crews under Regulation (EU) 2018/1042 | NCO.OP.190 and CAT.IDE rules |

Hypoxia sneaks up: night vision degrades from about 5,000 ft, and judgement suffers well before the legal
oxygen altitudes. A pulse oximeter is cheap insurance. Medical questions: `medical-certification.md`.

## Passengers

- **Briefings are required**: CAR 602.89 (exits, seat belts, seat backs and tables, carry-on stowage,
  oxygen, smoking); 14 CFR 91.107 (seat belt briefing) and 91.519 for large aircraft; NCO.OP.130 and
  CAT.OP.MPA.170 (EU and UK).
- **Seat belts** fastened for taxi, takeoff and landing; children under 2 may be held on a lap in most
  regimes; approved child restraint systems are recommended (see `passengers-travel.md`).
- **Intoxicated passengers**: don't carry them (14 CFR 91.17(b); CAR 602.04 covers alcohol on board).
- **Carrying passengers for money** needs a commercial licence and, nearly always, an air operator
  certificate. Cost-sharing rules for private pilots differ by country: FAA (pro-rata share, common
  purpose, 61.113(c)), Canada (CAR 401.28 on reimbursement of costs), EU and UK (cost-shared flights with up to six people
  including the pilot, under Air Ops and Part-NCO rules). See `aviation-business.md`.

## Dangerous goods basics

- International rules: **ICAO Technical Instructions (Doc 9284)**, applied by operators through the
  **IATA Dangerous Goods Regulations**. National law: Canada's **Transportation of Dangerous Goods
  Regulations, Part 12 (Air)**; US **49 CFR Parts 171 to 175** (Part 175 for air); EU and UK Air Ops
  (SPA.DG for operators carrying DG as cargo) plus national law.
- Shipping dangerous goods requires trained and certified people, correct classification, packing,
  marking, labelling and documentation. Undeclared DG (lithium batteries, fuel, aerosols, oxidisers)
  have caused fires and accidents.
- Passengers: lithium batteries, e-cigarettes and power banks in cabin baggage only, within size limits;
  see `passengers-travel.md`.
- Private pilots: avoid carrying fuel cans, propane, or loose spare lithium batteries in the cabin; secure
  any oxygen bottles; know your operator's or club's rules.

## Checklists and standard operating procedures

- **Use the checklist for the aircraft** (from the POH/AFM or the operator's approved checklist).
  Two styles: **read-and-do** (normal procedures at a calm pace, and non-memory items in abnormal
  situations) and **do-then-verify** (flow, then the checklist to confirm).
- **Memory items** are few and must be exact; everything else is read.
- **Interruptions** are where items get skipped: if interrupted, restart the checklist from a known point.
- **Briefings** before takeoff and approach: what we expect, what could go wrong, what we'll do about it
  (rejected takeoff, engine failure, missed approach).
- **Wake turbulence**: ATC applies time or distance separation by aircraft wake category (ICAO and FAA
  re-categorisation, "RECAT", varies by country). When taking your own separation, stay above and upwind
  of a larger aircraft's flight path, land beyond its touchdown point and rotate before its rotation
  point.
- **Runway incursions**: read back hold-short instructions, use the airport diagram, stop and ask when
  unsure. Airports guide: `airports-operations.md`.

## Common questions

- **How much fuel should I land with?** Legal minimums are in the table; most flight schools set at
  least 45 minutes to an hour for VFR light aircraft. Plan for the minimum you'd accept at the alternate,
  not just the destination.
- **Can I file IFR to a destination with no alternate?** In the US, yes, if the 1-2-3 rule is met; in
  Canada, no: CAR 602.122 requires an alternate unless an air operator certificate or special
  authorisation says otherwise, and CAR 602.123 and the CAP GEN set its weather minima; in the EU and UK, check the NCO or CAT rule.
- **Do private pilots have duty limits?** No legal ones in these four regimes for private flights. Set
  your own.
- **Is "roger" a readback?** No. Read back the clearance.

Related files: `airspace-navigation.md`, `weather.md`, `aerodynamics-performance.md`,
`emergencies-safety.md`, `airline-careers.md` (life with duty rules), `cabin-crew-ground.md`
(load control, dangerous goods jobs), `passengers-travel.md`.
