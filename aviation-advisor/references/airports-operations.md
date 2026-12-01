# Airports and operations: certification, runways, lighting, signs, ARFF, wildlife, winter, careers, private strips

Last checked: December 2026. How airports are certified and run in Canada, the US, the UK and the
EU, how to read runway and taxiway markings, signs and lights, rescue and firefighting, wildlife and
winter operations, airside driving, airport careers, and what it takes to build a private strip or
heliport. A general explanation is not an airport certification manual, a design approval or an
airside driver course: the airport's own manual, the regulator's standard and ATC instructions always
win.

## Kinds of airports

| Term | Meaning |
|---|---|
| **Aerodrome** | Any area of land or water (or structure) used for aircraft to take off and land. In Canada, almost anywhere can legally be an aerodrome |
| **Registered aerodrome (Canada)** | Listed in the Canada Flight Supplement (CFS) with an operator who keeps its information current (CAR 301) |
| **Certified airport (Canada)** | Holds an airport certificate under **CAR 302** and must meet **TP 312, Aerodrome Standards and Recommended Practices**. Required, for example, for airports in built-up areas or serving scheduled passenger service; see CAR 302.01 for the triggers |
| **Part 139 airport (US)** | Holds an Airport Operating Certificate under **14 CFR Part 139** because it serves scheduled passenger operations of aircraft with more than 9 seats, or unscheduled ones with more than 30 seats. Classes I to IV by type of service |
| **Public-use / private-use (US)** | Public-use airports are open to all; many are federally funded and bound by **grant assurances**. Private-use airports need the owner's permission |
| **Licensed aerodrome (UK)** | Licensed by the CAA under the ANO (national standards in **CAP 168**), or certified under the UK version of **Regulation (EU) 139/2014** for larger airports. **Unlicensed aerodromes** (most farm strips) follow guidance in **CAP 793** |
| **EU certified aerodrome** | Aerodromes open to public use that serve commercial air transport and have a paved instrument runway of 800 m or more (or serve helicopters using instrument procedures) need certification under **Regulation (EU) 139/2014** (Part-ADR), using **CS-ADR-DSN** design specifications. Smaller ones follow national rules |
| **ICAO** | **Annex 14**: Volume I aerodromes, Volume II heliports |
| **Heliport** | Canada CAR 305 (certified heliports) and TP 325; US AC 150/5390-2 (current revision); UK CAP 1264 for hospital and similar sites; ICAO Annex 14 Volume II |

## Runways

### Runway numbers and layout

- **Designator** = magnetic direction to the nearest 10 degrees, divided by 10 (a runway heading 274
  degrees magnetic is 27). Parallel runways add **L, C, R**. In Canada's Northern Domestic Airspace
  some runways are numbered on **true** headings.
- **Displaced threshold:** pavement before it can be used for takeoff and rollout but not landing
  (white arrows). **Blast pad or stopway:** yellow chevrons, not for normal use.
- **Declared distances:** TORA (takeoff run available), TODA (takeoff distance available, including
  clearway), ASDA (accelerate-stop distance available, including stopway), LDA (landing distance
  available). Published in the CFS, Chart Supplement or AIP. Performance calculations use these (see
  `aerodynamics-performance.md`).

### Runway markings (white)

| Marking | Meaning |
|---|---|
| Threshold bars ("piano keys") | Start of the landing portion; the number of stripes can show runway width |
| Designator | Runway number |
| Centreline | Dashed line down the middle |
| **Aiming point** | Two large rectangles about 1,000 ft (300 m) past the threshold on instrument runways |
| **Touchdown zone** | Paired bars at regular intervals |
| Side stripes | Edges of the full-strength pavement |

### Taxiway and holding markings (yellow)

| Marking | Meaning |
|---|---|
| Taxiway centreline | Solid yellow line |
| **Runway holding position** | Two solid and two dashed yellow lines across the taxiway. **Solid side faces you: stop** and hold unless cleared onto or across the runway |
| ILS critical area hold | Ladder-style marking where ILS signals must be protected |
| Enhanced centreline (US, larger airports) | Dashed yellow lines either side of the centreline in the 150 ft before a holding position |
| Surface-painted holding position signs | Red background with white runway numbers on the pavement |

### Signs

| Colour | Type | Action |
|---|---|---|
| **Red background, white text** | **Mandatory instruction**: runway holding position (for example "27-09"), ILS critical area, no entry | Don't pass without a clearance |
| **Black background, yellow text and border** | **Location**: the taxiway or runway you're on | Confirms where you are |
| **Yellow background, black text with arrows** | **Direction**: taxiways leading off an intersection | Which way to turn |
| **Yellow background, black text** | **Destination**: to runway, apron, cargo area | Route guidance |
| **Black background, white numbers** | **Runway distance remaining** (US and some others): thousands of feet left | Situational awareness |

Runway incursions (an aircraft, vehicle or person wrongly on a runway) are a top safety priority in
all four systems. **If unsure where you are, stop and ask ATC.** Read back all hold-short
instructions.

### Lighting (typical, ICAO and FAA)

| Light | Colour |
|---|---|
| Runway edge | White; on instrument runways the last 2,000 ft (600 m) or last third shows **yellow** toward you as a caution zone |
| Threshold | **Green** toward the approaching aircraft |
| Runway end | **Red** toward the aircraft on the runway |
| Runway centreline | White, then alternating red and white, then all **red** for the last 1,000 ft (300 m) |
| Touchdown zone | Rows of white bars either side of the centreline |
| Taxiway edge | **Blue** |
| Taxiway centreline | **Green** (alternating green and yellow where it crosses a runway's protected area) |
| **Stop bar** | Row of **red** lights at a holding position; never cross a lit stop bar |
| **Runway guard lights** | Pairs of flashing yellow lights at holding positions |
| **PAPI** | Four lights beside the runway: **two white, two red = on the glide path**; more white = high; more red = low. VASI is the older two-bar version |
| **Approach lighting systems** | Patterns of white lights and flashing sequenced lights leading to the runway (ALSF, MALSR, SSALR and others); help pilots see the runway at instrument minimums |
| Airport beacon | Civil land airport: alternating **white and green**; water aerodrome: white and yellow; military: two white flashes and green |

**Pilot-controlled lighting (PCL / ARCAL):** at many uncontrolled airports pilots turn on lights by
keying the microphone a set number of times on a published frequency. Check the CFS, Chart
Supplement or AIP for the frequency and click pattern.

## Runway surface condition reporting (winter and rain)

- **ICAO Global Reporting Format (GRF)**, applicable from **4 November 2021**: airports report a
  **runway condition code (RWYCC)** from 6 (dry) to 0 (unusable) for each third of the runway, with
  contaminant type and depth. Pilots use it with the aircraft's performance data.
- **US:** the FAA's **TALPA** method with the **Runway Condition Assessment Matrix (RCAM)**,
  reported in Field Condition NOTAMs.
- **Canada, UK, EU:** GRF-based reporting (in Canada through the Aircraft Movement Surface Condition
  Report, AMSCR, and in Europe through the Runway Condition Report, RCR, in SNOWTAMs). Canada's older
  **CRFI** (Canadian Runway Friction Index) still appears at some airports; use it only as the
  CFS and AIP describe.
- See `weather.md` for winter weather and `flight-operations.md` for performance with
  contaminated runways.

## Winter operations at airports

- **Snow and ice control plan:** priorities (runway in use, taxiways to it, aprons), equipment
  (ploughs, blowers, brooms, sand and approved chemicals), and when to close.
- **Snowbanks and windrows** near runway and taxiway edges can hit wings, propellers and engines;
  height limits are in the national standard.
- **De-icing of aircraft** (fluid types, holdover times) is the operator's and de-icing provider's
  job; see `cabin-crew-ground.md`.
- **Pilot tips:** read the field condition NOTAM or AMSCR before departure; taxi slowly; expect
  braking action to differ from the report.

## ARFF (aircraft rescue and firefighting)

| Where | Rule |
|---|---|
| **ICAO** | **Annex 14** sets aerodrome RFF categories **1 to 10** by the length and fuselage width of the largest aircraft using the airport, with minimum extinguishing agent quantities and a response objective (generally 3 minutes, 2 minutes as a recommended target, to any point of each operational runway) |
| **US** | **14 CFR 139.315 to 139.319**: ARFF **Index A to E** by aircraft length (**A** under 90 ft, **B** 90 to under 126 ft, **C** 126 to under 159 ft, **D** 159 to under 200 ft, **E** 200 ft or more) and average daily departures. **Response time: within 3 minutes of the alarm, at least one required vehicle must reach the midpoint of the farthest runway serving air carriers and begin applying agent** (139.319, checked December 2026) |
| **Canada** | CARs Subpart 303 sets ARFF requirements at certain airports based on passenger traffic and aircraft size, with categories similar to ICAO |
| **UK and EU** | Part-ADR (ADR.OPS.B.010 and AMC) and CAP 168 apply ICAO-based RFF categories; remission factors allow a lower category in some low-traffic periods |

**ARFF careers:** usually firefighter certification (for example NFPA 1001 and NFPA 1003 in North
America, or the national equivalent), plus airport-specific training in aircraft rescue, fuel fires
and airside driving. Employers: airport authorities, municipalities, contractors and the military.

## Wildlife

- **Why it matters:** bird and mammal strikes damage engines, windshields and structure; most happen
  near the ground during takeoff, climb, approach and landing.
- **Rules:** US **14 CFR 139.337** requires a wildlife hazard assessment after certain triggering
  events and a wildlife hazard management plan when needed; Canada's CARs Subpart 302 requires
  certified airports to have an airport wildlife management plan; EU and UK aerodromes under Part-ADR
  must assess and control wildlife hazards.
- **Methods:** habitat control (grass height, drainage, removing food and water), deterrents
  (pyrotechnics, lasers, dogs, falconry), monitoring, and coordination with land users within several
  kilometres (landfills, wetlands, crops).
- **Reporting:** report every strike. US: FAA National Wildlife Strike Database. Canada: Transport
  Canada's bird and wildlife strike reporting. UK and EU: occurrence reporting under 376/2014.
- **Pilots:** read NOTAMs and ATIS for bird activity; consider delaying through dawn and dusk
  migrations; keep climb speeds; after a strike, land and have the aircraft inspected (see
  `emergencies-safety.md`).

## Airside driving and safety

| Where | Permit |
|---|---|
| **Canada** | **AVOP** (Airside Vehicle Operator Permit) issued by the airport, with classes for apron, manoeuvring area, and so on. Restricted area identity card (RAIC) for access |
| **US** | Airport-run driver training required at Part 139 airports (139.329); a Security Identification Display Area (SIDA) badge for access |
| **UK** | **ADP** (Airside Driving Permit) issued by the airport; airside ID pass |
| **EU** | Driver authorisation and training under Part-ADR at certified aerodromes; national ID pass |

Basics: aircraft always have right of way; never cross a runway or a holding position without ATC
clearance and two-way radio (or an escort); know the airport's vehicle radio phraseology; watch for
jet blast and propellers; obey speed limits on aprons; report any **FOD** (foreign object debris)
and pick it up.

## Obstacles and construction around airports

- **US:** file **FAA Form 7460-1** for proposed construction near airports or above set heights at
  least **45 days** before construction or before filing for a construction permit, whichever is
  earlier (**14 CFR 77.7**). Airport construction, new runways, and opening or closing an airport need
  **FAA Form 7480-1** at least **90 days** before work starts (**14 CFR 157.5**). FAA airport design
  is in **AC 150/5300-13** (current revision); markings, signs and lighting in the AC 150/5340 series.
- **Canada:** obstacles are marked and lit under CAR 601 and **Standard 621**; land-use around
  airports uses TP 1247 guidance and airport zoning regulations made under the Aeronautics Act.
  Notify Transport Canada and NAV CANADA of construction that could affect air navigation (NAV
  CANADA land use program).
- **UK:** safeguarding of aerodromes through the planning system (Town and Country Planning direction
  and CAP 738); obstacle notification to the CAA.
- **EU:** national safeguarding laws; Part-ADR obstacle limitation surfaces for certified
  aerodromes.

## Building a private strip or heliport

| Where | What applies |
|---|---|
| **Canada** | You can generally create an aerodrome on your land without permission, but **CAR 307** requires **consultation** with affected people and Transport Canada before building or extending certain aerodromes (for example within built-up areas or near other aerodromes); see the current CAR text and Advisory Circulars. Registration (to appear in the CFS) is optional. Because aeronautics is federal, a province or city can't ban it outright (**Supreme Court of Canada, 2010 SCC 38 and 39**, both from Quebec), but federal environmental, navigable waters and fisheries laws, and property law still apply. Water aerodromes are common in Quebec and Ontario |
| **US** | Notify the FAA on **Form 7480-1** at least **90 days** before (Part 157); the FAA does an airspace determination (not approval). **State aviation agencies** may license or register strips, and **local zoning** often decides whether you can build. Private-use status keeps it closed to the public |
| **UK** | Planning permission is usually needed for a permanent airstrip. Temporary use of land for flying under permitted development rights for a limited number of days a year may be possible; confirm with the local planning authority. Follow **CAP 793** for safe operation of unlicensed aerodromes. Tell the CAA if you want it on charts |
| **EU** | National rules: some countries require authorisation even for private strips (France has specific "ULM platform" and private aerodrome rules); check the national CAA |

Practical design points for a strip:

- Length: from the aircraft's POH/AFM performance data for a hot day, high weight and the actual
  surface (grass, wet grass), plus a safety margin (see `aerodynamics-performance.md`; the
  `scripts/aviation_calc.py` density altitude function helps).
- Clear approach and departure paths (trees, power lines, buildings); a windsock; markers for the
  edges and threshold.
- Drainage, surface firmness, and seasonal checks (frost heave, soft spring ground).
- Insurance: confirm the policy covers operations from private strips and any landing by guests.
- Neighbours: noise and overflight concerns; good relations prevent complaints.

## Airport management and operations careers

| Role | What it involves | Typical path |
|---|---|---|
| **Airport operations officer / airside operations** | Inspections, NOTAMs, runway condition reports, wildlife, emergency coordination | College diploma or degree in aviation management, or ex-ATC, ex-pilot, ex-ARFF; airport training |
| **Airport duty manager** | Running the airport shift | Operations experience |
| **Safety management (SMS) and compliance** | Audits, investigations, regulatory liaison | Safety qualifications, operations experience |
| **Airport planning and engineering** | Master plans, pavement, lighting, terminals | Civil or electrical engineering (licensed engineer for sign-off) |
| **Commercial and aviation business development** | Airline route development, leases, retail | Business degree, airline experience |
| **Security** | Access control, screening coordination | Security background; see `cabin-crew-ground.md` |
| **Airport executive** | General manager or CEO | Years in operations or commercial roles |

Credentials: the **ACI/ICAO Airport Management Professional Accreditation Programme (AMPAP)**
internationally; in the US, the **AAAE** Certified Member (C.M.) and Accredited Airport Executive
(A.A.E.) designations; in Canada, college aviation management programs and airport authority training.
**Pay:** varies hugely by airport size. Check official data: US Bureau of Labor Statistics
occupational data (for example "airfield operations specialists" and "transportation, storage and
distribution managers"), Canada's Job Bank wage pages by region, and the UK's ONS earnings survey, or
airport authorities' published salary bands. In Quebec, the major airport authorities and regional
airports hire in French; bilingualism helps at international airports.

Related files: `airspace-navigation.md`, `weather.md`, `flight-operations.md`,
`emergencies-safety.md`, `cabin-crew-ground.md`, `aviation-business.md`, `regulations-law.md`,
`drones.md`.
