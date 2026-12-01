# OBD-II and trouble codes

Last checked: December 2026. What on-board diagnostics are, how to read a trouble code, readiness
monitors and inspections, freeze frame, code statuses, Mode 6, and the common generic codes with
causes ranked cheapest-first. **A code tells you what the computer saw, not which part failed.**
Manufacturer-specific codes, exact enabling conditions and test procedures come from the service
information for that VIN. Method for testing: `diagnosis.md`.

## Which cars have OBD-II

| Where | Required from | Notes |
|---|---|---|
| **United States** | **1996 model year** cars and light trucks (petrol); light-duty diesels too | Federal (EPA) and California (CARB) rules. **CAN bus** protocol required from the **2008** model year; earlier cars may use J1850, ISO 9141 or KWP2000 (any decent scan tool handles all) |
| **Canada** | Commonly cited as **1998 model year** under federal law, though most 1996 and 1997 Canadian cars already had it because they were built to US specs | Canadian emission rules are harmonized with the US EPA. Check the emissions label under the hood ("OBD II certified") |
| **EU and UK (EOBD)** | Petrol cars: new types from **2000**, all new cars from **2001**. Diesel cars: from about **2003 to 2004** (new types first) | Directive 98/69/EC and amendments; now under Regulation (EU) 2018/858 (EU) and retained law (UK). EOBD uses the same connector and generic codes |
| Other | Many markets follow the US or EU rules (JOBD in Japan differs) | Grey imports may not support generic OBD; check the connector and protocol |

The **16-pin connector (SAE J1962)** is within reach of the driver, usually under the dash left of
the steering column. Pin 16 is battery power, pins 4 and 5 ground; a scan tool that won't power up
usually means a blown fuse on that circuit (often the cigarette lighter or accessory fuse).

Heavy trucks use other standards (SAE J1939, HD-OBD from the 2010s). See `diesel.md` and
`other-vehicles.md`.

## Reading a code

Example: **P0301**.

| Position | Meaning | Values |
|---|---|---|
| 1st (letter) | System | **P** powertrain (engine, transmission), **B** body (airbags, seats, lighting), **C** chassis (ABS, steering, suspension), **U** network (communication between modules) |
| 2nd (digit) | Who defines it | **0** generic (SAE J2012 / ISO 15031-6, same meaning on every car); **1** manufacturer-specific; **2** mostly generic in P codes (P2xxx), manufacturer in others; **3** mixed (P3000 to P33xx manufacturer, P34xx generic for cylinder deactivation) |
| 3rd | Subsystem (P codes) | **0** fuel, air and auxiliary emissions; **1** fuel and air metering; **2** fuel and air metering (injector circuit); **3** ignition and misfire; **4** auxiliary emissions (EGR, EVAP, cat, secondary air); **5** speed, idle control, auxiliary inputs; **6** computer and output circuits; **7, 8, 9** transmission; **A, B, C** hybrid propulsion |
| 4th and 5th | Specific fault | P0301 = cylinder 1 misfire detected |

**Manufacturer codes (P1xxx and many B, C, U codes) mean different things on different makes.**
Look them up for the make, model and year; a generic code list will mislead you.

Many modern tools also show a **failure type byte** (for example "-1C circuit voltage out of
range") on UDS-based modules. It narrows the fault considerably: write it down.

## Code statuses

| Status | What it means | Turns on the MIL? |
|---|---|---|
| **Pending** | Fault seen once (in one drive cycle); the system waits to see it again | No |
| **Confirmed (stored)** | Fault seen on two consecutive trips for most emissions codes (one trip for some, like catalyst-damaging misfire) | Yes, for emissions-related codes |
| **Permanent (PDTC)** | A copy of a confirmed code that **cannot be erased by a scan tool or disconnecting the battery**. It clears itself only after the computer re-runs the test and passes | Stays until the monitor passes |
| **History** | Fault happened before, not current (manufacturer modes) | No |

Permanent codes became a requirement in the US from about the 2010 model year. California's Smog
Check began failing 2010 and newer vehicles for permanent codes on **1 July 2019** (BAR).

The MIL usually goes off on its own after **three consecutive good trips**; the code stays in
memory for a set number of warm-up cycles (often about 40) before it erases.

## Freeze frame

When a code sets, the computer saves a snapshot: engine speed, load, coolant temperature, fuel
trims, vehicle speed, fuel system status and more. **Read it before you clear anything.** It tells
you the conditions to re-create on a test drive (cold start? highway? idle?).

## Readiness monitors and inspections

The computer runs self-tests ("monitors") on emissions systems. Some run all the time
(**continuous**: misfire, fuel system, comprehensive components); others need specific conditions
(**non-continuous**: catalyst, EVAP, oxygen sensors, O2 heaters, EGR, secondary air; on diesels,
NMHC catalyst, NOx/SCR, boost, exhaust gas sensor, PM filter).

Each shows **complete (ready)** or **incomplete (not ready)**. After codes are cleared or the
battery is disconnected, all non-continuous monitors reset to incomplete and need a **drive cycle**
(a mix of cold start, idle, steady cruise and deceleration, sometimes an overnight cold soak for
EVAP) to complete. Exact drive cycles are in the service information.

| Where | How OBD is used at inspection |
|---|---|
| **US I/M states** | Plug-in test: MIL commanded on = fail; too many monitors not ready = reject ("not ready", come back). EPA's baseline (40 CFR 85.2207): **1996 to 2000 cars may have up to two** monitors not ready, **2001 and newer up to one**. States can be stricter (California allows only the EVAP monitor incomplete on 2000+ petrol cars) |
| **Canada** | Quebec and Ontario have **no periodic emissions test** for private light vehicles (Ontario ended Drive Clean light-vehicle testing on 1 April 2019). Some provinces use OBD in safety or out-of-province inspections; heavy vehicles have their own programs. Check the province |
| **UK MOT** | Testers check the **engine MIL** comes on with the ignition and goes off: inoperative or **indicating a malfunction is a major defect** (petrol from 1 July 2003, diesel from 1 July 2008 first use). Diesel smoke test; DPF tampering is a major defect |
| **EU** | Periodic technical inspection under Directive 2014/45/EU; several countries read OBD data during the emissions part. Rules by country |

### Why clearing codes before an inspection fails

Clearing codes **also resets every readiness monitor to "not ready"**, which the inspection station
sees at once and rejects. Many systems also report "distance since codes cleared", and **permanent
codes** survive the clear. The only honest route is to repair the fault, then drive normally (or
follow the drive cycle) until the monitors complete, then test. Disabling the MIL, unplugging
sensors, or "tunes" that hide codes are emissions tampering and illegal on road vehicles in every
jurisdiction this skill covers.

## Mode 6 and the other OBD services

| Service (mode) | Gives |
|---|---|
| $01 | Live data (PIDs), monitor status |
| $02 | Freeze frame |
| $03 | Confirmed codes |
| $04 | Clear codes and reset monitors |
| $05 | Oxygen sensor test results (older, non-CAN cars) |
| **$06** | **On-board monitor test results**: the raw values each test measured, with the min and max limits |
| $07 | Pending codes |
| $08 | Control of on-board systems (EVAP seal test on some cars) |
| $09 | Vehicle information: VIN, calibration IDs (CALID), calibration verification numbers (CVN) |
| $0A | Permanent codes |

**Mode 6 is how pros catch a fault before the light comes on**: a misfire counter climbing on one
cylinder, a catalyst result just inside its limit, an EVAP test barely passing. Values are often
in scaled units with test IDs that differ by maker, so use a tool that translates them, or the
maker's Mode 6 definitions.

## Common generic codes, cheapest causes first

Before buying any part: check for TSBs and software updates for the code; look at freeze frame and
fuel trims; inspect wiring and connectors at the component; test the part.

| Code | Meaning | Likely causes, cheapest and most common first | Check before buying parts |
|---|---|---|---|
| **P0300** | Random or multiple misfire | Worn plugs, vacuum leak, low fuel pressure, dirty MAF, bad fuel; low compression; ignition supply | Fuel trims (lean?), misfire counts per cylinder in Mode 6, smoke test |
| **P0301 to P0308** | Misfire in cylinder 1 to 8 | Spark plug, coil (swap coil to another cylinder and see if the misfire follows), injector, intake leak near that cylinder, low compression (valve, ring, head gasket) | Swap test; compression or leak-down if it doesn't follow the coil or plug. **Flashing MIL: stop driving hard** |
| **P0171 / P0174** | System too lean, bank 1 / bank 2 | Vacuum leak (cracked hose, intake gasket, PCV valve or hose), dirty or failing MAF, unmetered air after the MAF (intake boot crack), weak fuel pump or clogged filter, exhaust leak before the upstream O2 sensor | Smoke test; trims at idle vs 2,500 RPM; MAF reading vs expected; fuel pressure. Both banks lean together points to a shared cause (MAF, fuel, PCV) |
| **P0172 / P0175** | System too rich | Leaking injector, high fuel pressure, stuck-open purge valve, oil diluted with fuel, MAF reading high, coolant temperature sensor reading cold | Trims, fuel pressure and leak-down, purge valve test |
| **P0420 / P0430** | Catalyst efficiency below threshold, bank 1 / 2 | Exhaust leak near the O2 sensors, aging downstream O2 sensor, an engine problem (misfire, rich running, burning oil) that damaged or fooled the cat, then the converter itself | Fix every other code first; check for exhaust leaks; compare upstream and downstream sensor activity; Mode 6 catalyst result. Replace with a converter **legal for that vehicle** (CARB-approved in California and states following CARB; OEM or approved type elsewhere). **No delete pipes or O2 "spacers"** |
| **P0440** | EVAP system malfunction | Loose or worn fuel cap, purge or vent valve | Cap seal; smoke test |
| **P0441** | Incorrect purge flow | Purge valve stuck or not opening, hose off | Command the valve with a scan tool, check vacuum |
| **P0442** | Small EVAP leak (about **1 mm / 0.040 in**) | Fuel cap, cracked filler neck, hose, purge or vent valve seal | Smoke test at low pressure; replace the cap only if it fails a cap test or the seal is damaged |
| **P0446** | Vent control circuit | Vent valve blocked (dirt, spider webs, mud), stuck, wiring | Inspect the canister and vent filter, often near the tank |
| **P0455** | Large EVAP leak or no flow | Cap off or not clicked, filler neck, disconnected hose, vent stuck open | Cap first, then smoke test |
| **P0456** | Very small EVAP leak (about **0.5 mm / 0.020 in**) | Cap seal, tiny hose cracks, purge valve seal | Smoke test; often needs patience |
| P0451 to P0453 | EVAP pressure sensor | Sensor, wiring, connector | Sensor data while commanding the test |
| **P0101** | MAF sensor range/performance | Dirty MAF (clean with MAF-safe cleaner only), air leak after the MAF, clogged air filter, wrong or oiled aftermarket filter | MAF grams per second vs specs. Rule of thumb at warm idle: roughly 1 g/s per litre of engine size (a 2.0 L reads about 2 to 3 g/s); far below that, suspect a dirty sensor or a leak after it |
| **P0113** | Intake air temperature sensor, high input | Sensor unplugged or open circuit (it reads very cold), corroded connector | IAT reading vs actual; on many cars the IAT is inside the MAF |
| **P0128** | Coolant below thermostat temperature | Thermostat stuck open (most common), coolant temperature sensor, low coolant | Temperature data on a warm-up; slow warm-up and weak heater confirm it |
| **P0335** | Crankshaft position sensor A circuit | Connector or wiring, sensor, damaged reluctor ring, gap | Scan-tool RPM while cranking; scope signal if available |
| **P0340** | Camshaft position sensor A circuit (bank 1 or single) | Wiring, sensor; timing jumped or stretched chain (look for correlation codes P0016 to P0019) | Cam-crank correlation data |
| **P0401** | EGR flow insufficient | Carbon-clogged EGR passages or valve, EGR cooler blocked (diesel), DPFE or position sensor | Command the valve and watch the effect; clean passages. **Repair, never block or delete** |
| **P0500** | Vehicle speed sensor A | Wheel speed sensor or output-shaft sensor, wiring, ABS module data | Compare speed sources on the scan tool; check ABS codes |
| **P0505 / P0506 / P0507** | Idle control / idle low / idle high | Dirty throttle body, vacuum leak, idle relearn needed after battery work | Clean the throttle body, perform the relearn from the service information |
| **P0700** | Transmission control system malfunction (MIL request) | The transmission module has its own code | **Scan the transmission module** for the real code; check fluid level and condition |
| **P0562 / P0563** | System voltage low / high | Battery, alternator, grounds | Charging test (see `diagnosis.md`) |
| **U0100** | Lost communication with the ECM/PCM | Battery voltage low, ECM power or ground fuse, CAN wiring damage, failing module, water in a connector | Battery and fuses first; CAN resistance at the DLC (about **60 Ω** between pins 6 and 14 with power off on most cars, meaning both terminating resistors are present) |
| U0121, U0140, U0155 | Lost communication with ABS, body module, instrument cluster | Same family: power, ground, network wiring | Which modules respond to a full scan narrows the wiring section |

## When the code doesn't add up

- **Several unrelated codes at once**, especially U codes and voltage codes: fix the battery,
  charging and grounds first. Low voltage makes modules log nonsense.
- **Codes after a repair or accident**: connectors not fully seated, ground straps not
  reinstalled, a calibration or relearn not done (throttle body, steering angle, ADAS).
- **Aftermarket parts**: cheap sensors and coils cause repeat codes; aftermarket "tunes" and
  emissions deletes cause codes, failed inspections and legal trouble (see `tuning-performance.md`
  and `laws-inspections-warranty.md`).
- **Software**: makers fix many codes with reflashes. Check for an updated calibration ID (Mode
  $09) against the TSB list. See `coding-ecu.md`.

## Legal lines

The skill helps diagnose and repair emissions faults. It doesn't help hide or defeat them:
clearing codes to pass an inspection, simulators, delete pipes, "O2 sensor spacers" on cats,
DPF, EGR or SCR/DEF deletes and defeat tunes are illegal on road vehicles (US Clean Air Act and
state law, Canadian federal and provincial law, UK and EU type-approval and inspection rules) and
carry large fines. The legal path is the repair, or an approved replacement part.

Related: `diagnosis.md`, `fuel-ignition-air.md`, `diesel.md`, `laws-inspections-warranty.md`,
`tools-equipment.md` (scan tool tiers), `vin-and-data.md`.
