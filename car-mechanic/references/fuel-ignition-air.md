# Fuel, ignition and air: injection, misfires, sensors, trims, boost and fuel quality

Last checked: December 2026. How gasoline engines meter air and fuel and light the mixture, and how
to diagnose them: port and direct injection, carbon buildup, pumps and injectors, coils and plugs,
misfires, MAF, MAP and oxygen sensors, fuel trims, vacuum and boost leaks, turbos and superchargers,
EVAP, octane, ethanol and cold starts. Typical values only; the spec for the engine comes from the
service information for that VIN. Diesel fuel systems are in `diesel.md`, code meanings in
`obd-codes.md`, the general diagnostic method in `diagnosis.md`.

**Fuel safety first.** Gasoline vapour ignites from a spark, a drop light or a hot exhaust. Work
outdoors or with strong ventilation, battery disconnected when opening fuel lines, an ABC
extinguisher within reach, no smoking, and catch fuel in an approved container. **Relieve fuel
pressure before opening any line** (the service procedure: pump fuse out and run the engine until it
stalls, or the test port). **Direct-injection high-pressure lines carry many megapascals**: never
loosen one with the engine running or just shut off, and replace lines the maker calls single use.

## Port injection versus direct injection

| | Port injection (PFI/MPI) | Direct injection (GDI, DI, TSI, EcoBoost etc.) |
|---|---|---|
| Where fuel goes | into the intake port, onto the back of the intake valve | straight into the cylinder |
| Pressure | commonly **250 to 415 kPa (35 to 60 psi)** | commonly **5 to 20 MPa (725 to 2,900 psi)**, newer systems up to about **35 MPa (5,000 psi)** |
| Pumps | one in-tank electric pump | in-tank low-pressure pump plus a cam-driven **high-pressure pump** |
| Pluses | fuel washes intake valves clean; quiet | power, economy, knock resistance |
| Minuses | less efficient | intake valve carbon, injector tick, fuel dilution of oil, LSPI risk |

Many newer engines use **both** (dual injection), which mostly solves carbon buildup.

**GDI carbon buildup:** oil vapour from the PCV system and EGR bakes onto the intake valves because no
fuel washes them. Symptoms show often from about **80,000 to 160,000 km (50,000 to 100,000 miles)**:
rough cold idle, cold-start misfires, hesitation, lost power. Confirm with a borescope through the
intake ports before selling the job.
- **Walnut blasting:** intake manifold off, each port blasted with crushed walnut shell media with the
  valves closed, then vacuumed clean. The most effective fix. Make sure no media is left in the port.
- **Induction chemical cleaners** sprayed into the running engine help light deposits.
- **Oil catch cans** reduce oil reaching the intake. A can that vents crankcase gases to the air
  breaks the emissions system and is illegal on road vehicles; only a sealed, return-to-intake design
  keeps the system closed.

## Fuel pumps, regulators and injectors

| Test | How | What it tells you |
|---|---|---|
| Pressure, key on and running | gauge on the test port (PFI) or scan-tool data for rail pressure (DI) | low = pump, filter, regulator, wiring; high = regulator or return blocked |
| Pressure hold after shut-off | watch for bleed-down over 5 to 20 minutes | fast drop = leaking injector, check valve, regulator; causes long cranking when warm |
| Volume | measure litres or pints per time into a container | a weak pump can make pressure at idle and starve under load |
| Pump current | low-amp clamp on the pump circuit | worn commutator shows as a ragged current trace |
| Voltage drop | at the pump connector while running | corroded grounds and connectors kill pumps early |

**Regulators:** older systems have a vacuum-referenced regulator on the rail (fuel in the vacuum hose
means a torn diaphragm). **Returnless** systems control pressure at the tank or by varying pump speed
with a fuel pump control module, which is a common failure part on its own.

**Injectors:**
- Resistance check: high-impedance PFI injectors are commonly about **11 to 16 ohms**, low-impedance
  about **2 to 5 ohms**; compare cylinders against each other and the spec. DI injectors use
  high-voltage drivers; don't power-test them off a battery.
- A **noid light** or scope shows the ECU is pulsing them.
- **Balance test:** with a scan tool or gauge, pulse each injector and compare the pressure drop.
  A cylinder with a stuck-open injector shows rich and floods; a clogged one shows lean and misfires.
- DI injectors often need **new seals, Teflon rings sized with a special tool, and sometimes coding**
  to the ECU. Follow the procedure.

## Ignition: coils, plugs and misfires

Most engines use **coil-on-plug**: one coil per cylinder. Secondary voltage can exceed **30,000
volts**; don't hold a lead or coil while cranking, and people with pacemakers should keep clear.

**Misfire codes:** P0300 is random, **P0301 to P0312** name the cylinder. Mode 6 data (in a decent
scan tool) shows misfire counts per cylinder even before a code sets.

**Swap test, the cheapest diagnosis:**
1. Note the misfiring cylinder (say cylinder 3).
2. Swap its coil with a neighbour (cylinder 2). Clear codes, drive under the same conditions.
3. Misfire moved to 2: **coil**. Stayed on 3: swap the **plug**, then the **injector** (where easy).
4. Stayed after all swaps: compression or leak-down on that cylinder (`engine-mechanical.md`), wiring,
   or a valve problem.

**Spark plugs:**
- Change on the maker's interval (iridium and platinum plugs often around **100,000 to 160,000 km,
  60,000 to 100,000 miles**; turbo engines sooner). Use the specified heat range and gap.
- Remove from a **cold** aluminium head, clean the well with air first (eye protection) so grit
  doesn't fall in, and thread new plugs in by hand to start.
- Torque to the spec. Many makers say **no anti-seize** on plated plugs because it changes torque;
  follow the plug and vehicle instructions.
- Reading plugs: oil-fouled (wet black) = oil entry; dry fluffy black = rich or weak spark; white
  blistered = lean or too hot; coolant-washed clean = coolant entry.

## Air intake and sensors

| Sensor | What it does | Typical healthy reading (varies) | Failure signs |
|---|---|---|---|
| **MAF** (mass airflow) | measures air entering | warm idle often roughly **1 g/s per litre of displacement** (a 2.0 L engine about 2 to 4 g/s), rising smoothly with rpm | lean trims across the range, hesitation, stalling after a dirty or oiled filter element |
| **MAP** (manifold absolute pressure) | measures manifold vacuum or boost | key on engine off reads barometric (about **100 kPa, 29.5 inHg** at sea level); warm idle often **25 to 40 kPa** absolute | rough running, wrong load calculation, codes P0105 to P0109 |
| **IAT** (intake air temp) | air density correction | close to outside temperature on a cold engine | wrong values cause rich or lean running and knock retard |
| Throttle body (electronic) | controls airflow | commanded and actual positions match | carbon at the plate gives low or surging idle; clean only with the maker's method and relearn if required |
| **Upstream O2 or air-fuel (A/F) sensor** | measures mixture before the catalyst | narrowband: switches **0.1 to 0.9 V** about once a second; wideband A/F: reports lambda or mA around stoichiometric (lambda 1.0) | slow response, stuck lean or rich |
| **Downstream O2** | checks the catalyst | fairly steady around 0.5 to 0.7 V on a good catalyst | copying the upstream signal = worn catalyst |

**Cleaning a MAF:** only with a cleaner labelled for MAF sensors, sprayed, never touched or wiped.
A cleaned sensor that still reads low is replaced with OEM or a known-good part; cheap MAFs often
read wrong.

## Fuel trims: how to read them

The ECU aims for the chemically correct mixture (about **14.7:1** air to fuel for pure gasoline,
lambda 1.0). Fuel trims are its corrections, in percent.

- **Short-term fuel trim (STFT):** fast, moment-to-moment. Swings a few percent either side of zero.
- **Long-term fuel trim (LTFT):** the learned correction, stored and carried forward.
- **Positive** numbers mean the ECU is **adding fuel** because it sees a lean mixture.
  **Negative** means it is **taking fuel away** because it sees rich.
- Look at **total trim (STFT plus LTFT)**. Within about **plus or minus 10 percent** is generally
  fine; past about **plus or minus 20 to 25 percent** usually sets P0171/P0174 (lean) or P0172/P0175
  (rich).

| Pattern | Most likely |
|---|---|
| High positive at idle, close to normal at 2,500 rpm | **vacuum leak** (unmetered air matters most at idle) |
| High positive at all speeds and loads, worse with load | **low fuel pressure or volume**, or a **MAF under-reading** |
| Positive on one bank only (V engines) | vacuum leak or injector problem on that bank, or an exhaust leak before that bank's O2 sensor |
| Positive on both banks | something common: MAF, fuel pressure, a central vacuum leak, PCV |
| High negative at idle | leaking injector, **EVAP purge valve stuck open**, fuel in the oil (PCV feeding fuel vapour), high fuel pressure |
| Negative under load | MAF over-reading, high pressure |

Compare trims at **idle, 2,500 rpm no load, and under load** (driving). A snapshot of one condition
misleads.

## Vacuum leaks and smoke testing

Common sources: cracked PCV hoses and valves, intake manifold gaskets, brake booster hoses,
throttle body gaskets, oil filler caps, dipstick seals, split intake boots after the MAF.

**Smoke testing** is the standard method: a smoke machine fills the intake (engine off, intake
blocked at the filter or throttle as the tool directs) with visible vapour at low pressure, and smoke
comes out at the leak. A bright light and UV-dye smoke help.

Spraying carb cleaner or propane around a running engine and listening for idle change works but is a
fire risk near hot exhaust and electrical parts. The smoke machine is safer and finds leaks the
spray can't reach.

## Turbochargers and superchargers

| Type | How driven | Typical issues |
|---|---|---|
| Turbocharger | exhaust gas spins a turbine | oil starvation, contaminated oil, foreign object damage, seal leaks, wastegate faults, boost leaks |
| Roots or twin-screw supercharger | belt from the crank | belt slip, bearing noise, coupler rattle (some), oil level in its own case on some units |
| Centrifugal supercharger | belt, with internal step-up gears | bearing whine, oil supply if engine-fed |

**Boost leaks:** loss of power, slow spool, lean codes or MAF-based "underboost" codes (often
P0299). Test by pressurising the intake from the turbo outlet to the throttle with a boost leak
tester, usually at **70 to 100 kPa (10 to 15 psi)** or as the tool and maker allow, and listen and
spray soapy water on couplers, clamps and the intercooler. Split couplers and loose clamps are the
usual finds.

**Wastegates:** they limit boost by bypassing exhaust around the turbine. Pneumatic wastegates use
a boost-control solenoid; electronic ones use a motor with position feedback. A rattling or seized
wastegate linkage (common on some small turbos) causes overboost or underboost codes. Variable
geometry turbos (mostly diesel) have their own failure modes (`diesel.md`).

**Turbo checks:**
- Shaft play: a little radial play is normal on journal-bearing turbos; **in-and-out (axial) play,
  or the wheel touching the housing, is not**. Chipped blades mean something went through it; find
  what before fitting a new turbo.
- Oil in the intake and intercooler: a thin film is normal (PCV); pooled oil points to turbo seals,
  often caused by a **blocked oil drain** or high crankcase pressure.
- When replacing a turbo, replace the oil feed line (or its filter screen), clean or replace the
  drain, change the oil and filter, and prime the turbo with oil before first start.

## EVAP system

The evaporative emissions system stores fuel vapour in a charcoal canister and burns it in the
engine. The ECU leak-tests it.

| Code (generic) | Meaning | Common causes |
|---|---|---|
| P0455 | large leak | gas cap missing or loose, cracked filler neck, disconnected hose |
| P0442 | small leak (about 1 mm, 0.040 in) | cap seal, hoses, canister |
| P0456 | very small leak (about 0.5 mm, 0.020 in) | cap seal, filler neck seal, vent valve |
| P0441, P0496 | purge flow wrong, purge valve stuck open | purge solenoid; a stuck-open purge valve causes **hard starts right after refuelling** and rich trims |
| P0446 to P0449 | vent system faults | vent valve clogged (dust, spiders), wiring |

Start with the cap (inspect the seal, try a known-good one). Then **smoke test** the EVAP system
through its service port using a machine made for EVAP, which uses an inert carrier gas so it's
safe near fuel vapour. Don't top off past the pump's first click; liquid fuel ruins canisters.

## Octane and fuel quality

| Region | Rating on the pump | Regular | Premium |
|---|---|---|---|
| Canada and US | **AKI**, the (R+M)/2 average | 87 | 91 to 94 |
| UK and EU | **RON** | 95 | 97 to 99 (some 100) |

The two scales differ: **87 AKI is roughly 91 to 92 RON**; **91 AKI is roughly 95 RON**. A car
built for 95 RON in Europe runs on 91 AKI premium in North America, not 87.

- **"Premium required"**: use it. The knock sensor protects the engine, but at lower octane power and
  economy drop, and in hot weather or towing knock can still do damage.
- **"Premium recommended"**: regular is safe, with some loss in performance.
- Detergent quality matters for injectors and valves (look for a recognised high-detergent standard
  such as TOP TIER, which many brands meet).
- Bad fuel symptoms: sudden misfires and lean or rich trims after a fill-up, water (phase separation
  in ethanol blends), or debris in the filter. Drain a sample into a clear jar and look.

## Ethanol: E10, E15 and E85

| Blend | Where | Use |
|---|---|---|
| E10 (up to 10 percent) | standard regular in Canada, the US, the UK (since September 2021 in Great Britain) and much of the EU | all vehicles from about the 1990s on; some older classics and small engines prefer E5 or ethanol-free |
| E5 | UK "super" grades and some EU stations | the safer choice for older vehicles |
| **E15** | US; **EPA approved it for model year 2001 and newer cars and light trucks** and flex-fuel vehicles | **not** for motorcycles, older vehicles, boats or small engines; check the owner's manual and warranty. Summer sales have depended on EPA emergency waivers, renewed again for 2026; check the current status |
| E85 (51 to 83 percent) | US, parts of Canada, some EU | **flex-fuel vehicles only** (yellow cap, badge, owner's manual). In a non-FFV it causes lean misfires and can damage fuel parts |

Ethanol carries about a third less energy than gasoline, so economy drops with higher blends. It
absorbs water: fuel that sits for months (lawn equipment, stored classics) can separate. Use a
stabiliser or ethanol-free fuel for storage. Canada requires renewable content in gasoline
federally, and Quebec has its own rising low-carbon blending requirement; check the current
percentage. See `builds-restoration.md` for older fuel systems.

## Cold-start problems

| Symptom | Check |
|---|---|
| Long crank, then starts | fuel pressure bleed-down (check valve, leaking injector), weak battery or starter, ECT sensor reading wrong |
| Starts then dies when cold | idle air control or throttle body dirty, vacuum leak, coolant temp sensor, carbon on intake valves (DI) |
| Rough for a minute, then smooth | intake valve carbon (DI), leaking injector, coolant seeping into a cylinder |
| Hard start below about **-20 °C (-4 °F)** | battery capacity drops sharply in cold; oil too thick; use the cold-weather oil grade; in Quebec and similar winters a **block heater** on a timer (2 to 3 hours before start is plenty) helps a lot |
| Hard start only after refuelling | EVAP purge valve stuck open |

Compare **ECT and IAT** readings after the car sits overnight: they should match outside temperature
within a few degrees. A coolant sensor that reads warm on a cold engine makes the ECU under-fuel the
start.

## Legal lines

The skill doesn't help remove or defeat catalytic converters, oxygen sensors, EVAP or PCV systems,
or write defeat tunes on road vehicles. A lean code with a hole in the exhaust or a cleared readiness
monitor before an inspection is a repair job, not a workaround. See `laws-inspections-warranty.md`
and `tuning-performance.md` for legal performance work.
