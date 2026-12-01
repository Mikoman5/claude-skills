# Aircraft systems and avionics

Last checked: December 2026. How aircraft systems work and fail (electrical, hydraulic, fuel, landing
gear and brakes, pressurisation, oxygen, ice and fire protection, flight controls and fly-by-wire),
the avionics (glass cockpits, autopilots, FMS, GNSS, ADS-B, transponders, TCAS, TAWS, ELT), a
practical troubleshooting method, and how new equipment gets approved for installation in each
country. **The aircraft's AFM or POH, maintenance manual, wiring diagrams and approved data always
govern**; this is background for learning and thinking a fault through, not an approved procedure.
Only the right licence holder may sign for the work.

For airspace rules on transponders and ADS-B in more depth, see `airspace-navigation.md`. For
emergencies involving these systems, see `emergencies-safety.md`.

## A troubleshooting method for systems and avionics

1. **Get the exact symptom:** which display, message or annunciator, in which phase of flight, how
   often. Ask for photos of the screen and fault codes; download maintenance data (central
   maintenance computer, display unit fault logs, engine monitor).
2. **Check history:** repeat defects in the tech log, recent work in the area (a connector disturbed
   last week is the first suspect), SBs and service letters for known issues.
3. **Use the fault isolation manual (FIM) or troubleshooting chart** where one exists. On modern
   aircraft, follow the maintenance message to the FIM task; don't skip steps.
4. **Check the basics before the boxes:** power at the unit (voltage under load, not just open
   circuit), ground continuity (low resistance, clean bonding), circuit breakers, connectors (bent or
   pushed-back pins, corrosion, water), antenna and coax (VSWR, connector, the ground plane),
   configuration and software versions (a unit replaced with the wrong configuration module or
   software causes "phantom" faults).
5. **Split the system in half:** measure at the midpoint (signal present at the connector? then the
   fault is downstream). Use the wiring diagram and the system schematic manual.
6. **Swap only with logic:** swapping two identical units between positions to see if the fault
   follows is a valid test when the manual allows it. Replacing units until the fault disappears
   leads to high "no fault found" rates and wasted money.
7. **Test and record:** the operational or functional test from the AMM, then a record entry with
   what was found, not only what was replaced. Intermittent faults: write down what was checked so the
   next person doesn't repeat it.

**Safety:** pull and collar circuit breakers before working on circuits, depressurise hydraulic
systems before opening lines, observe electrostatic discharge (ESD) precautions with avionics units,
treat oxygen systems as a fire hazard (no oil or grease), and follow lock-out procedures on large
aircraft (landing gear, flight controls, thrust reversers move with great force).

## Electrical

- **Light aircraft:** 14 V or 28 V DC; an alternator (or older generator) with a voltage regulator,
  a battery, a master switch and relays, a bus bar with circuit breakers, an ammeter or loadmeter and
  a low-voltage warning. Some have a standby battery or second alternator for glass cockpits.
- **Large aircraft:** engine-driven generators producing 115 V AC at 400 Hz (constant frequency via
  an integrated drive, or variable frequency on newer types), transformer-rectifier units for 28 V
  DC, multiple buses (main, essential, emergency), automatic load shedding, APU and ram air turbine
  (RAT) as backups, and high-voltage DC on some newer designs.
- **Common faults:** alternator not charging (field circuit, regulator, belt, overvoltage relay trip),
  battery failure (capacity check, not just voltage), corroded grounds causing erratic instruments,
  chafed wiring (look at clamps, bulkheads, near hydraulics), loose terminals that overheat.
- **Wiring practice:** follow the AMM and standard practices manual (or FAA AC 43.13-1B chapter 11
  where acceptable): correct wire type and gauge for current and length, approved crimp tools
  calibrated for the terminal, clamping and separation from fluid lines, and continuity and insulation
  tests. **Electrical Wiring Interconnection System (EWIS)** inspections are part of large aircraft
  programs.
- **Batteries:** lead-acid, nickel-cadmium (with specific capacity and deep-cycle servicing), and
  lithium-ion (with containment and specific rules after battery fire events). Lithium replacements
  for lead-acid need approved data.

## Hydraulics

- Pumps (engine-driven, electric, air-driven, RAT), reservoir (often pressurised), accumulators (store
  pressure, damp surges), filters with bypass indicators, relief valves, actuators. Typical large
  aircraft pressure 3,000 psi (about 207 bar), some 5,000 psi.
- **Fluids:** mineral-based (MIL-PRF-5606, red) on many light and older aircraft; phosphate-ester
  (Skydrol-type, purple) on airliners. **Never mix them**; wrong fluid destroys seals. Phosphate ester
  attacks paint and skin: wear eye and hand protection.
- **Faults:** external leaks (stains, drips, measured per the AMM drip rates), internal leakage (slow
  operation, pump running often), air in the system (spongy operation: bleed per the manual), filter
  bypass (find the contamination source), accumulator precharge loss (check precharge with the
  system depressurised).

## Fuel systems

- Gravity-fed (high-wing light aircraft) or pump-fed (low-wing: an engine-driven pump plus an
  electric boost pump). Selector valve, strainers, sumps, vents, quantity indication (float or
  capacitance probes).
- **Large aircraft:** multiple tanks, boost pumps, crossfeed, transfer, jettison on some types, centre
  tank fuel tank inerting systems on many, and ignition source limitations in the maintenance program.
- **Faults:** blocked vents (tank collapse, fuel starvation), water and contamination, quantity
  indication errors (calibration, probe contamination), leaks at seals and tank sealant. Fuel tank
  entry is confined-space work with strict procedures.

## Landing gear and brakes

- **Fixed gear** (tricycle or tailwheel) and **retractable gear** (hydraulic or electric actuation,
  uplocks and downlocks, position indicators, a gear warning horn, emergency extension by gravity,
  hand pump or blow-down bottle).
- **Oleo-pneumatic struts:** service with the correct nitrogen and fluid per the manual's chart
  (extension against load). A flat strut affects ground clearance and loads.
- **Tyres:** pressure checked cold; nitrogen inflation on large aircraft; inspect for cuts, bulges,
  wear to limits.
- **Brakes:** single-disc on light aircraft, multi-disc carbon or steel on large aircraft, with wear
  pins showing remaining life. Anti-skid and autobrakes on large types. After a hot brake event
  (rejected takeoff), follow cooling and fuse-plug procedures; approach hot brakes from the front or
  rear, not the side.
- **Gear swings** (retraction tests on jacks) after gear work and at inspections per the program:
  check rigging, lock engagement, clearances and warning system.

## Pressurisation, air conditioning and oxygen

- **Pressurisation** uses engine bleed air (or electric compressors on some newer types); an outflow
  valve controls cabin altitude; safety valves limit differential pressure. Typical maximum cabin
  altitude in normal operation about 8,000 ft (lower on newer composite airliners).
- **Faults:** door seal leaks, outflow valve or controller problems, pressure leak checks per the AMM.
- **Oxygen:** gaseous (high-pressure cylinders) or chemical generators (passenger masks in many
  airliners). Use only aviation breathing oxygen; keep oil and grease away; hydrostatic test cylinders
  at the interval marked on them.
- **When oxygen is required (examples):**

| Rule | Requirement |
|---|---|
| **Canada, CAR 605.31 and 605.32** (unpressurised) | Crew and passengers: above 10,000 ft ASL up to 13,000 ft for more than 30 minutes; above 13,000 ft at all times |
| **US, 14 CFR 91.211** | Crew: above 12,500 ft MSL up to 14,000 ft for more than 30 minutes; above 14,000 ft at all times; passengers must be provided oxygen above 15,000 ft |
| **UK and EU** | Air Ops rules (for example NCO.OP.190 and NCO.IDE for non-commercial operations, CAT.IDE for commercial) by pressure altitude and duration |

## Ice and rain protection

- **Anti-ice** (prevents ice forming: heated windshields, pitot heat, bleed-air wing leading edges,
  heated propellers) and **de-ice** (removes ice after it forms: pneumatic boots, propeller
  electrothermal boots, weeping-wing fluid systems).
- **Certification matters:** an aircraft "approved for flight into known icing" (FIKI) is certified
  for it; equipment alone (a heated pitot, boots on a non-FIKI aircraft) doesn't make it legal to fly
  into icing. Check the AFM limitations.
- **Maintenance:** boot condition and conductive coatings, timer and pressure checks, heater current
  checks, windshield heat controller tests. Pitot heat failures are a common snag.
- **Ground de-icing and anti-icing** (Type I to IV fluids, holdover times) is an operations topic:
  see `cabin-crew-ground.md` and `weather.md`.

## Fire protection

- **Detection:** continuous loop or spot detectors in engine nacelles, APU and cargo, with test
  switches; smoke detectors in cargo and lavatories.
- **Extinguishing:** engine and APU bottles (Halon 1301 in most current aircraft, with replacements
  being developed under environmental rules), cargo suppression, portable extinguishers (Halon 1211
  or alternatives, water), lavatory waste bin extinguishers.
- **Maintenance:** bottle weight or pressure checks, squib (cartridge) life and continuity checks,
  loop resistance tests, hydrostatic test dates on portables.

## Flight controls and fly-by-wire

- **Mechanical:** cables, pulleys, pushrods, bellcranks, trim tabs. Rigging per the AMM: cable
  tension with a calibrated tensiometer (corrected for temperature), surface travel with travel
  boards, stops, and correct sense of movement. **Reversed controls after maintenance have caused
  fatal accidents: always do an independent inspection and a full and free, correct-sense check.**
- **Powered controls:** hydraulic actuators with manual reversion or multiple hydraulic systems.
- **Fly-by-wire:** pilot inputs go to computers that command actuators, with flight envelope
  protection (laws differ by maker). Redundant computers, sensors and power. Maintenance centres on
  BITE (built-in test equipment), sensor calibration, actuator replacement and rigging per the manual,
  software configuration control.
- **Control surface balance:** after painting or repairing a control surface, check mass balance per
  the SRM; an out-of-balance surface can flutter.

## Avionics

### Flight instruments and displays

- **Pitot-static** instruments (airspeed, altimeter, vertical speed) and **gyro** instruments (attitude,
  heading, turn coordinator), increasingly replaced by **glass cockpits**: primary flight display (PFD)
  and multifunction display (MFD) fed by an air data computer (ADC) and attitude and heading reference
  system (AHRS).
- **Pitot-static faults:** blocked pitot (airspeed acts like an altimeter if the drain is also
  blocked), blocked static (airspeed and altimeter freeze; use the alternate static source). Leak tests
  after any opening of the system.
- **Standby instruments** and backup batteries must work for the time the AFM says.

### Navigation and autopilot

- **GNSS** (GPS, plus Galileo, GLONASS and BeiDou; SBAS augmentation: WAAS in North America, EGNOS in
  Europe) gives the position for RNAV and RNP approaches. The navigation **database** must be current
  for IFR use (28-day AIRAC cycle).
- **VOR, ILS, DME, ADF** remain in use, with VOR networks being reduced. GNSS **interference and
  spoofing** have become frequent near conflict areas; know how your system reports it.
- **Autopilots:** single-axis (roll) to three-axis with flight director, altitude preselect, coupled
  approaches. Servos, servo clutches and the autopilot disconnect must be tested per the manual.
- **FMS** (flight management system): flight plan, performance calculation, lateral and vertical
  navigation, fed by multiple sensors.

### Surveillance and collision avoidance

| System | What it does | Where required (summary; check `airspace-navigation.md`) |
|---|---|---|
| **Transponder** Mode A/C/S | Replies to radar interrogation with code, altitude, identity (Mode S) | Controlled airspace classes and transponder areas by country; tested every 24 months in the US and Canada |
| **ADS-B Out** | Broadcasts GNSS position, altitude, identity once per second | **US:** 14 CFR 91.225 and 91.227 since 1 January 2020 in Class A, B, C and much other airspace. **Canada:** NAV CANADA mandate in Class A since 10 August 2023 and Class B since 16 May 2024; Class C, D and E no sooner than 2028 (a November 2026 proposal was still in consultation); Canada uses space-based ADS-B, so it needs a top-mounted or diversity antenna. **UK and EU:** ADS-B Out and Mode S Enhanced Surveillance required for aircraft over 5,700 kg MTOM or faster than 250 kt true airspeed (EU: Implementing Regulation (EU) 2023/1770, which replaced Regulation 1207/2011 in October 2023; UK: the retained 1207/2011; check the current text for thresholds and exemptions); light aircraft voluntary or Mode S only |
| **ADS-B In** | Receives traffic and (in the US) weather | Optional for most |
| **TCAS / ACAS II** | Traffic alerts and resolution advisories, coordinated between aircraft | Larger aircraft (for example over 5,700 kg or over 19 passenger seats under ICAO Annex 6 and national rules). **Always follow a resolution advisory, even against an ATC instruction** |
| **TAWS** (EGPWS) | Terrain warnings | Turbine aircraft with 6 or more passenger seats in many countries; check national rules |
| **ELT** | Emergency locator transmitter on 406 MHz (to satellites) and 121.5 MHz (homing) | Required on most aircraft with exceptions by country; 406 MHz ELTs must be registered with the national beacon registry |

**Transponder and ADS-B installation checks:** the ICAO 24-bit address must match the aircraft's
registration (wrong addresses are a common error after a sale between countries), the flight ID
setting, the altitude encoder correlation, and the GNSS source position quality. US owners can request
a free ADS-B performance report from the FAA after a flight.

### Data and software

- Avionics software and databases are part of the type design. Loading a software version not
  approved for that aircraft (or a navigation database that's out of date for IFR) affects
  airworthiness. Record software part numbers on installation.
- Data loaders, configuration modules and "pin programming" set what a unit does in that aircraft;
  check them on every replacement.

## Installing new equipment: approvals by country

| Step | Canada | United States | UK | EU |
|---|---|---|---|---|
| Classify the change | Major or minor modification per Standard 571 Appendix A | Major or minor alteration per 14 CFR Part 1 and Part 43 Appendix A | Major or minor change (UK Part 21) | Major or minor change (Part 21); **Standard Changes** under CS-STAN for many light aircraft |
| Approved data for a major change | STC or limited STC (CAR 521), or design approval through a **Design Approval Representative (DAR)** or **Design Approval Organization (DAO)** | **STC** (often with an approved model list covering many aircraft), or a **field approval** by an FAA inspector on Form 337 | CAA approval, an approved design organisation, or a foreign STC validated by the CAA | **EASA STC** or minor change approval, often from a design organisation (Part 21J); CS-STAN changes need no further approval if all conditions are met |
| Sign-off | AME (usually E for avionics) or AMO; modification record and updated equipment list and weight and balance | A&P does the work; IA or repair station approves on Form 337 for a major alteration; AFM supplement added | Certifying staff (B2 for avionics); AFM supplement | Certifying staff (B2 or B2L); AFM supplement; CS-STAN change recorded with its reference |
| Cross-border | TC validates foreign STCs | FAA validates foreign approvals under bilateral agreements | CAA validates EASA and FAA STCs | EASA validates FAA STCs under the EU-US agreement |

Before buying equipment for installation, ask the installer to confirm the approval path for your
exact aircraft and serial number, including whether a US STC is accepted in your country. A box that
is "certified" (TSO or ETSO authorisation for the unit) still needs an installation approval for the
aircraft.

## For owners and students

- Write down the exact message and phase of flight when something fails; a photo of the screen is
  worth more than "the GPS acted up".
- Keep avionics manuals, software versions and the equipment list with the aircraft records.
- Upgrades (ADS-B, a glass panel, an autopilot) change weight and balance, the electrical load
  analysis and the AFM supplements: make sure all three are delivered.
- Students: the systems chapters of the POH and the ATA chapter structure (24 electrical, 27 flight
  controls, 29 hydraulics, 32 landing gear, 34 navigation) are the framework every exam and job uses.

Related files: `airspace-navigation.md`, `aircraft-maintenance.md`, `powerplants.md`,
`emergencies-safety.md`, `aerospace-engineering.md`.
