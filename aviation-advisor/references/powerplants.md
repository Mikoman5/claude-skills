# Powerplants: piston, turboprop, turbofan, turboshaft, APU and fuels

Last checked: December 2026. How aircraft engines work, how to operate and monitor them, common
faults and a troubleshooting method, overhaul and TBO, borescope and oil analysis, and fuels
(avgas, the unleaded replacements, Jet A, SAF). **The engine manufacturer's manuals, the aircraft's
POH or AFM, ADs and the approved maintenance data always govern**; limits quoted here are examples,
not the limits for your engine. Only the right licence holder may sign for engine maintenance.

For engineering and certification of engines (CS-E, 14 CFR Part 33), see `aerospace-engineering.md`.
For who signs what, see `aircraft-maintenance.md`.

## Piston engines

### How they work

Most light aircraft engines are **horizontally opposed, air-cooled, four-stroke** engines (four or six
cylinders) with **dual magneto ignition** (two independent magnetos, two plugs per cylinder), either
**carburetted** or **fuel-injected**, normally aspirated or **turbocharged**. A growing number use
electronic ignition, and some light aircraft use liquid-cooled geared engines or diesel (Jet A)
engines.

- **Mixture control:** air density falls with altitude, so the pilot leans the mixture. Over-rich
  wastes fuel and fouls plugs; too lean at high power risks detonation and overheating.
- **Carburettor icing** can happen in clear air at temperatures well above freezing (commonly cited
  up to about 30 °C, 86 °F, in humid air), worst at low power. Use carb heat as the POH says.
- **Constant-speed propeller:** the governor holds RPM; manifold pressure (MP) shows power. Change
  power in the order the POH gives (traditionally: increase RPM before MP, reduce MP before RPM).
- **Turbocharging** keeps sea-level MP to a critical altitude; watch turbine inlet temperature (TIT)
  and cool down before shutdown as the manual says.

### Operating limits and monitoring

| Parameter | What it tells you |
|---|---|
| **RPM, MP** | Power setting; redlines and placarded ranges (avoid ranges that cause propeller vibration) |
| **Oil pressure and temperature** | Lubrication; low pressure with rising temperature is an emergency |
| **CHT** (cylinder head temperature) | Cooling and combustion; redline in the TCDS or POH (commonly around 460 to 500 °F for many engines). Many operators keep CHTs well below redline (often under about 400 °F) for cylinder life |
| **EGT** (exhaust gas temperature) | Mixture; used to lean to peak, rich of peak or lean of peak per the POH |
| **Fuel flow** | Mixture and power; split fuel flow on twins shows a problem |
| **Engine monitor trend data** | Many modern monitors record every cylinder; download it and look at trends |

**Detonation** (fuel-air charge explodes instead of burning smoothly) and **pre-ignition** (charge
ignites before the spark, from a hot spot) destroy pistons quickly. Causes: too low an octane fuel,
too lean at high power, overheating, wrong spark plugs, carbon deposits. Signs: rapid CHT rise,
roughness, loss of power. Response: enrich, reduce power, increase cooling.

### Common piston faults and a troubleshooting method

**Method (applies to any engine problem):**
1. **Define the symptom exactly:** when (start, run-up, climb, cruise, descent), which cylinder or
   parameter, how big, repeatable or intermittent. Get the pilot's words and the engine monitor data.
2. **Check history:** the logbook, recent maintenance (the last thing touched is the first suspect),
   ADs and SBs, previous squawks.
3. **Start simple:** fuel (quantity, contamination, correct grade), air (intake, filter, induction
   leaks), ignition (plugs, leads, magneto timing), then mechanical.
4. **Split the problem:** one cylinder or all? One magneto or both? Hot or cold? Use the monitor to
   isolate a cylinder; swap plugs between positions to see if a fault follows the part.
5. **Test with the approved procedure,** not by guessing: differential compression, magneto timing,
   fuel flow check, borescope.
6. **Fix, test, record,** and watch for recurrence. Replacing parts until it goes away hides the cause
   and costs the owner more.

| Symptom | Common causes to check |
|---|---|
| **Rough on one magneto at run-up** (large drop) | Fouled or worn plug, cracked lead, magneto internal fault or timing; try leaning to clear lead fouling if the POH allows |
| **No drop on a magneto** | P-lead disconnected (hot magneto: a safety hazard, the prop can start the engine) |
| **Hard hot start (injected engines)** | Vapour in the fuel lines; follow the POH hot-start procedure |
| **Low compression in one cylinder** | Differential compression test (80 psi input, compared with the calibrated master orifice limit, Continental SB03-3 and equivalents). Listen: air at the exhaust (exhaust valve), intake (intake valve), crankcase breather (rings) |
| **High CHT on one cylinder** | Baffling gaps, induction leak, partially blocked injector nozzle, timing |
| **Rising oil consumption** | Rings, valve guides, breather or seal leaks; trend it in quarts per hour |
| **Metal in the oil filter** | Cut the filter open at each oil change; identify the metal (magnet for steel; aluminium, bronze, copper); oil analysis and the manufacturer's guidance decide whether to keep flying |
| **Sudden power loss** | Fuel exhaustion or starvation (most common), carb ice, induction blockage, ignition failure, mechanical failure |

### TBO, overhaul and life

- **TBO (time between overhauls)** is the manufacturer's recommended hours and calendar time. In the
  **US**, it's not mandatory for Part 91 private flying unless an AD or the operator's program
  requires it; Part 135 and other commercial operators follow it unless an approved program says
  otherwise. In **Canada**, Standard 625 Appendix C sets **no hard-time limit for private small piston
  engines**; commercial operators follow the maker's interval or an approved alternative. In the
  **UK and EU**, Part-ML lets the owner's maintenance program deviate from the maker's recommendations
  for non-commercial light aircraft within limits; commercial and Part-M aircraft follow the approved
  program.
- **On-condition** running past TBO needs good trend data: compression, oil analysis, oil consumption,
  borescope, filter findings and how the engine is used. Engines that sit unused corrode inside
  (cam and lifter rust) and may not reach TBO at all.
- **Overhaul vs rebuild vs repair:** in the US a "rebuilt" (zero-time) engine can only come from the
  manufacturer; an overhaul resets time since overhaul (TSO), not total time. A **top overhaul**
  covers cylinders only. Record major overhaul with the new TSO and serials of replaced parts.
- **Life-limited parts** (crankshafts in some engines, turbine disks) have mandatory lives in the
  airworthiness limitations.

### Borescope and oil analysis

- **Borescope** (an articulating camera through the spark plug hole): look at the exhaust valve face
  for uneven colour or a burning pattern (an early sign of a failing valve), cylinder walls for
  scoring and corrosion, piston crown for detonation damage. Record images for comparison.
- **Oil analysis** (spectrometric): parts per million of iron, chrome, nickel, aluminium, copper,
  silicon (dirt). One sample tells little; **the trend over several samples** at consistent oil hours
  is the useful signal. Send a sample at each change to the same lab.

## Turbine engines

### Types

| Type | Output | Examples of use |
|---|---|---|
| **Turbojet** | Thrust from the jet | Older jets, some missiles |
| **Turbofan** | Most thrust from the fan bypass air | Airliners, business jets |
| **Turboprop** | Shaft power to a propeller through a reduction gearbox | Regional airliners, utility aircraft, trainers |
| **Turboshaft** | Shaft power to a rotor | Helicopters |
| **APU** (auxiliary power unit) | Bleed air and electrical power on the ground and in flight | Airliners, business jets |

Free-turbine engines (for example many turboprops and turboshafts) have a separate power turbine
driving the propeller or rotor; single-shaft engines drive everything on one shaft.

### Key parameters

- **N1, N2** (spool speeds, %), **Ng and Np or Nr** on free-turbine engines.
- **ITT, EGT or TOT/MGT** (turbine temperature): the most important limit; overtemperature damages the
  hot section and must be recorded and inspected per the engine manual.
- **Torque** (turboprops, turboshafts), **EPR** or N1 (turbofans) for thrust setting.
- **Oil pressure, temperature, vibration, fuel flow.**

### Starting faults

| Fault | What happens | Response (follow the AFM) |
|---|---|---|
| **Hot start** | Temperature exceeds the start limit | Abort (fuel off, keep motoring per procedure); record the peak and time; inspection per engine manual |
| **Hung start** | Engine lights but won't accelerate to idle | Abort; check starter, battery or ground power, bleed loads, fuel scheduling |
| **No light-off** | No ignition | Abort, dry motor to clear fuel per procedure before retrying |
| **Tailpipe fire** | Fuel pooled in the combustor or exhaust | Keep motoring to blow it out per procedure |

### Condition monitoring and maintenance

- **Engine condition trend monitoring (ECTM):** stabilised cruise readings compared with a baseline
  model. A shift in ITT, fuel flow or spool speed at the same conditions points to compressor fouling,
  hot section deterioration, bleed leaks or instrument error before a failure.
- **Compressor wash** (desalination or performance recovery) per the engine manual, especially in
  salty or dusty environments.
- **Borescope inspection** of compressor blades (foreign object damage, erosion), combustor (cracks,
  burning) and turbine (coating loss, cracks, tip curl), at scheduled intervals and after events
  (bird strike, overtemperature, FOD).
- **Hot section inspection (HSI)** at a mid-life interval on many turboprops; **overhaul** at TBO or
  on-condition under an approved program. Intervals are set by the maker and the operator's approved
  program.
- **Life-limited parts:** disks and shafts have cycle limits that are mandatory; one start and shutdown
  is at least one cycle, and partial cycles may be counted per the manual. Back-to-birth traceability
  for these parts is essential.
- **Chip detectors** and filter bypass indicators: a chip light needs inspection per the manual
  before further flight.

### Common turbine faults

| Symptom | Possible causes |
|---|---|
| Rising ITT at constant power | Compressor fouling or damage, hot section deterioration, bleed leaks, indication error |
| **Compressor stall or surge** (bang, flames, temperature rise) | Disturbed inlet airflow (crosswind, ice, ingestion), bleed valve malfunction, damaged blades |
| High vibration | Fan or propeller imbalance (ice, damage), bearing problems, mounts |
| Oil consumption rise | Seal wear, leaks; trend and compare with limits |
| **Flameout** | Fuel starvation or contamination, severe icing, water ingestion; relight per the AFM |

## Propellers in brief

- Fixed-pitch, ground-adjustable, constant-speed (single-acting or double-acting), feathering and
  reversing (turboprops).
- Inspect for nicks on the leading edge (dressed out within the maker's limits: a nick can start a
  fatigue crack that throws a blade), erosion, cracks, grease leaks at the hub, spinner cracks.
- **Prop strike:** most engine makers require an engine inspection after any propeller strike;
  check the engine maker's service bulletin and any applicable AD.
- **Dynamic balancing** reduces vibration and wear on everything.
- Overhaul intervals: see `aircraft-maintenance.md` (Canada sets defaults if the maker doesn't).

## Fuels

### Grades

| Fuel | Use | Colour | Notes |
|---|---|---|---|
| **100LL** (100 low lead, ASTM D910) | Most piston aircraft | **Blue** | Contains tetraethyl lead (TEL); the main source of lead emissions from aviation |
| **100/130** (higher lead) | Rare now | Green | |
| **UL91** (ASTM D7547) | Piston engines approved for lower octane (many lower-compression engines, some light sport engines) | Undyed or lightly coloured | Sold at many European airfields |
| **UL94** (ASTM D7547) | US version for lower-octane engines | Undyed | Sold in the US since 2015 by Swift Fuels; needs the engine and airframe to be approved for it (TCDS, the engine maker's fuel list, or an STC) |
| **Mogas** (automotive petrol) | Some engines with an STC or maker approval | | Ethanol content is usually prohibited; vapour lock and storage problems |
| **Jet A** (max freeze point -40 °C) and **Jet A-1** (-47 °C), ASTM D1655 or Def Stan 91-091 | Turbine engines and diesel piston engines | Clear to straw | Jet A mainly in North America; Jet A-1 elsewhere |
| **Jet B** (wide-cut) | Very cold climates, some military | | More volatile, more fire risk |

**Misfuelling** (Jet A in a piston engine) causes detonation and engine failure shortly after takeoff.
Watch the fueller, check the grade on the truck and nozzle (jet nozzles are wide and flattened),
sump and check colour and smell before flight. If in doubt, don't start: drain and flush per the
manufacturer.

### The move away from leaded avgas (status at December 2026)

| Item | Status | Source |
|---|---|---|
| **US EPA endangerment finding** that lead emissions from piston aircraft endanger public health | Final finding published in the Federal Register on **20 October 2023**. It obliges the EPA to set lead emission standards and the FAA to set fuel standards; neither had final standards at last check | epa.gov |
| **EAGLE** (Eliminate Aviation Gasoline Lead Emissions), FAA and industry initiative launched in 2022 | Goal: end leaded avgas use by piston aircraft in the US by the **end of 2030** (**2032 in Alaska**), without harming the safety of the existing fleet. The 2024 FAA Reauthorization Act backs the 2030 target | flyeagle.org |
| **FAA transition plan** | Final plan released at the **end of July 2026**, a phased framework to be refined in its first phases | flyeagle.org, faa.gov |
| **G100UL** (General Aviation Modifications Inc.) | FAA STCs approved on **1 September 2022** for use in essentially all spark-ignition piston engines and the aircraft using them; rotorcraft approval still in process (2026). Used via the STC (buy it, keep it in the aircraft records) | aopa.org, flyeagle.org |
| **100R** (Swift Fuels) | First STC **6 September 2024** (one Cessna 172 and Lycoming combination), expanded in **March 2026** and **July 2026** to about **1,200 piston engine models and 1,600 airframes**. Meets ASTM D8603 (approved 2025). Swift has rejoined the FAA's fleet authorization program (PAFI) for wider approval; high-compression engine testing ongoing | aopa.org, avweb.com |
| **UL100** (LyondellBasell and VP Racing, earlier called UL100E) | In FAA PAFI testing on the **fleet authorization** path (no per-aircraft STC needed once authorised); initial fleet authorization targeted for **2027** | flyeagle.org |
| **Airports** | US airports that took federal grants must keep offering 100LL during the transition (Grant Assurance 40) | flyeagle.org |
| **Canada, UK, EU** | No national deadline to end leaded avgas found at last check. A US STC fuel needs the aircraft's own authority to accept or validate the approval before use on a non-US aircraft: ask TC, the CAA or EASA and the STC holder. UL91 is already common in Europe for engines approved for it | Not verified: check the regulator |

**Practical points for engineers and owners:** before using any unleaded fuel, confirm the aircraft
and engine are covered (TCDS fuel grades, the engine maker's approved-fuels service instruction, or
the STC and its approved model list), record the STC in the aircraft records, update placards and
fuel-filler labels as the STC requires, and follow any changes to inspection items (seals, fuel
system materials, plug fouling, valve wear). Mixing rules (with 100LL) are in each STC. Watch for
updates: approvals and approved model lists were expanding through 2026.

### Sustainable aviation fuel (SAF)

- **SAF** is jet fuel made from non-fossil feedstocks (used cooking oil and fats, agricultural
  residues, alcohol-to-jet, and synthetic fuels from captured carbon and hydrogen).
- Certified under **ASTM D7566**: blended with conventional jet fuel (up to 50% for most pathways)
  and then treated as ordinary Jet A or A-1 (ASTM D1655). No aircraft modification needed at those
  blends; 100% SAF is being tested.
- Mandates and incentives differ: the **EU ReFuelEU Aviation** regulation requires rising minimum
  SAF shares at EU airports from 2025; the **UK SAF mandate** started in 2025; the US uses tax
  credits; Canada uses its Clean Fuel Regulations and provincial programs. Check the current
  percentages with the regulator, as they step up over time. See `military-space.md` for the future
  of propulsion.

### Fuel quality and contamination

- **Sump** every drain before the first flight and after refuelling; look for water (beads at the
  bottom), sediment, wrong colour.
- **Microbial growth** in jet fuel (black sludge) clogs filters and corrodes tanks; use biocide per the
  manufacturer and drain water often.
- **Icing inhibitor** (FSII) is required in some turbine aircraft without fuel heaters; check the AFM.
- Fuel samples from a suspected contamination event: keep them sealed and labelled for investigation.

## Diesel and electric

- **Aviation diesel** engines burn Jet A, with FADEC (full authority digital engine control) and a
  single power lever. Check gearbox and clutch inspection items unique to them.
- **Electric propulsion:** a few certified electric trainers exist; maintenance centres on battery
  health, thermal management and high-voltage safety training (lock-out and insulated tools).

## For students and owners

- Learn the engine's numbers from the POH and the engine operator's manual, and why each limit exists.
- Ask your mechanic to show you the borescope images and oil filter findings at each annual.
- Keep an engine trend log: oil added per hour, compression, oil analysis, monitor downloads. It is
  the evidence for running on-condition and for resale.
- The skill's script `scripts/aviation_calc.py` includes density altitude and fuel planning, which
  affect engine performance.

Related files: `aircraft-maintenance.md`, `systems-avionics.md`, `aerodynamics-performance.md`,
`aircraft-ownership.md`, `emergencies-safety.md`, `aerospace-engineering.md`.
