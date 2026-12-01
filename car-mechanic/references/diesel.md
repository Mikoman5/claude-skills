# Diesel: injection, glow plugs, turbo, EGR, DPF, SCR and DEF, winter fuel and the law

Last checked: December 2026. How modern diesels work and fail, for cars, light trucks and pickups:
common-rail injection, glow plugs, injector tests, turbos and intercoolers, EGR, DPF regeneration,
SCR with DEF (AdBlue), winter gelling, water in fuel, diesel-specific maintenance, and why emissions
deletes are illegal in Canada, the US, the UK and the EU, with the legal repair alternatives. Typical
values only: pressures, test limits, oil specs and procedures come from the service information for
that VIN. General engine mechanics are in `engine-mechanical.md`; heavy trucks and equipment in
`other-vehicles.md`.

**Diesel injection pressure can kill.** Common-rail systems run at **up to about 2,000 to 2,700 bar
(29,000 to 39,000 psi)**. A pinhole leak can inject fuel through the skin: it looks like a small
puncture and becomes a surgical emergency within hours. **Never feel for a leak with your hand** (use
cardboard), never loosen a high-pressure fitting with the engine running or just stopped, let the rail
pressure decay to zero on the scan tool first, and replace high-pressure lines the maker calls single
use. Diesel fuel on skin for long periods causes dermatitis; wear nitrile gloves.

## Diesel basics

A diesel has no spark. It compresses air hard (compression ratios commonly **15:1 to 18:1** in modern
engines) until it is hot enough to ignite fuel sprayed in at the right moment. That makes it efficient
and high in torque, but it produces **soot (particulates)** and **NOx**, which is why modern diesels
carry EGR, a DPF and SCR. Most diesel driveability faults come down to **fuel delivery, air (boost and
EGR) or the aftertreatment system** choking the engine.

## Common-rail injection

| Part | Job | Common faults |
|---|---|---|
| Lift (low-pressure) pump | feeds fuel from the tank | weak pump, clogged pickup, air leaks on the suction side |
| Fuel filter and water separator | protects the pump and injectors | clogged filter (power loss under load), water |
| High-pressure pump | builds rail pressure | wear from contaminated or wrong fuel; a failure can spread metal through the whole system (some designs are known for this when run on poor fuel) |
| Rail pressure sensor and regulator(s) | controls pressure | rail pressure codes, hard start, stalling |
| Injectors | spray precise multi-pulse doses | wear, sticking, leaking back, dribbling, knocking, smoke |

**Diagnosis with live data:** compare **desired and actual rail pressure** at crank, idle and under
load. Low actual pressure while cranking (often below a few hundred bar) means no start: check the lift
pump, filter, air in the fuel, excess injector back-leakage, or the high-pressure pump.

### Injectors and balance rates

- **Balance rates (also called correction quantities or contributions):** the ECU adds or removes fuel
  per cylinder to smooth the idle. A cylinder far from zero (limits are maker-defined, often a few
  mm³ per stroke either side) has an injector or a mechanical problem on that cylinder. Read them hot
  at idle with a scan tool.
- **Back-leak (leak-off) test:** connect measuring tubes to each injector's return, run or crank as
  the procedure says, and compare volumes. One injector returning much more than the others is
  leaking internally.
- **Cylinder cut-out and compression tests** (relative compression via the scan tool, or a diesel
  compression gauge) separate an injector fault from a mechanical one.
- New or reconditioned injectors often need their **correction code (IMA, QR, trim code) entered** into
  the ECU. Use new sealing washers and hold-down bolts per the procedure; a leaking washer causes
  "chuffing", carbon around the injector and a smell in the cabin.

## Glow plugs

Glow plugs heat the combustion chamber for cold starts and often keep running after start (afterglow)
to reduce smoke and noise.

- Symptoms: hard cold starts, rough running and white smoke for the first minutes, a glow plug light or
  codes.
- Testing: resistance (commonly around 0.5 to 2 ohms; the spec varies and **ceramic** plugs differ
  from metal ones), or current draw with a clamp meter. The **glow plug control module** fails too.
- Removal: plugs seize in aluminium heads and **snap**, which can mean head removal or a special
  extraction kit. Work on a warm engine, soak with penetrating oil over days if needed, use the torque
  limit, and stop if it won't move. Torque new plugs exactly to spec; overtightening swells the tip.

## Turbo and intercooler

Most modern diesels use a **variable geometry turbo (VGT or VNT)**: movable vanes control boost.
Soot sticks the vanes, especially on vehicles driven gently and briefly.

| Symptom | Check |
|---|---|
| Limp mode with overboost or underboost codes | vane actuator (electronic or vacuum), sticking vanes, boost pressure sensor, boost leaks |
| Power loss and black smoke under load | boost leak (split intercooler hose, cracked intercooler), clogged air filter, EGR stuck open |
| Oil in the intercooler | a thin film is normal; pooling points to turbo seals, a blocked oil drain, or high crankcase pressure |
| Whistle or siren under boost | boost leak or turbo bearing wear |

Boost leaks are found by pressurising the intake system (`fuel-ignition-air.md`). A failed turbo fed by
a blocked oil feed line fails again; replace the line or its filter and change the oil.

## EGR

Exhaust gas recirculation feeds some exhaust back into the intake to cut NOx. On diesels it brings soot
with it.

- **Clogged EGR valve and intake** (soot mixed with oil vapour from the PCV turns into tar): power loss,
  smoke, EGR flow codes. Cleaning the valve, the intake manifold and the swirl flaps (where fitted) is a
  normal repair.
- **EGR cooler leaks** let coolant into the intake: coolant loss with no visible leak, white smoke,
  steam smell; on some engines this has caused serious engine damage. Pressure test the cooler.
- High and low-pressure EGR systems exist; low-pressure EGR takes gas after the DPF and is cleaner.

## DPF: diesel particulate filter

The DPF traps soot and burns it off. The ECU measures soot load with a **differential pressure sensor**
across the filter plus a calculated model.

| Regeneration type | How it works | Driver's part |
|---|---|---|
| **Passive** | soot burns slowly at normal highway exhaust temperatures, helped by catalysts | regular steady driving at speed |
| **Active** | the ECU raises exhaust temperature (extra late injection, throttling, sometimes a fuel doser in the exhaust) for 10 to 30 minutes | keep driving when it starts; the idle may rise, the fan may run, there may be a hot smell |
| **Forced or service regeneration** | a technician starts it with a scan tool, the vehicle stationary or driven per the procedure | done when the soot load is too high for normal regeneration |

**Why short trips clog it:** the exhaust never gets hot enough and active regenerations keep getting
interrupted. Each interrupted regen also pushes some fuel into the oil (**oil dilution**), so the oil
level can rise. Diesel cars used only for short city trips are a poor fit for a DPF.

**Before a forced regeneration:**
- Fix the reason it clogged: faulty differential pressure sensor or its split hoses, a bad exhaust
  temperature sensor, a leaking injector, EGR faults, boost leaks, low-quality or wrong oil.
- Check the **oil level and quality** (change it if diluted).
- Check the soot load is below the maker's maximum for a forced regen. **Above that limit, the filter
  is removed and cleaned off the car or replaced**, because burning too much soot at once can crack it.
- Park outdoors on bare ground, away from grass, leaves and buildings, with a fire extinguisher at hand.
  Exhaust temperatures exceed **600 °C (1,100 °F)**. If indoors, use an exhaust extraction system rated
  for that heat.

**Ash:** oil additives leave ash that regeneration can't burn. Eventually the filter needs **off-car
cleaning** (thermal or pneumatic) or replacement, often somewhere over **200,000 km (125,000 miles)**,
sooner with high-ash oil or an oil-burning engine. Use the **low-ash oil** the maker specifies (ACEA C
categories in Europe; API CK-4 or FA-4 for many North American diesels, and OEM approvals).

## SCR and DEF (AdBlue)

Selective catalytic reduction sprays **diesel exhaust fluid (DEF, sold as AdBlue in Europe)** into the
exhaust to turn NOx into nitrogen and water.

| Fact | Value |
|---|---|
| What it is | **32.5 percent high-purity urea in deionised water**, made to **ISO 22241** (in North America look for the API certification mark) |
| Freezes at | about **-11 °C (12 °F)**; tanks and lines are heated, and the vehicle starts and runs while it thaws. Freezing doesn't harm the fluid |
| Shelf life | depends on storage temperature; ISO 22241 tables give long life (up to about 2 to 3 years) in cool storage, but only about 6 months if kept around 35 °C (95 °F). Keep it out of the sun |
| Consumption | roughly 2 to 5 percent of fuel used, depending on vehicle and load |

**Common faults:**
- **Poor-quality or contaminated DEF**: old, diluted, mixed with water or the wrong fluid. Set
  quality codes. Never put "almost DEF" or anything else in the tank.
- **Crystallisation**: white urea crystals block the dosing injector or the mixer. Dosing injectors are
  cleaned or replaced; crystals in the exhaust often mean low exhaust temperatures or a dripping
  injector.
- **Sensor faults**: NOx sensors (before and after the SCR), DEF quality, level and temperature
  sensors, and heaters. NOx sensors are a frequent and costly failure.
- **Pump and heater failures**, often in the tank as one assembly.

**Never put DEF in the fuel tank** (it destroys the injection system) **or diesel in the DEF tank**
(it contaminates the whole SCR system). Both are common mistakes because the fillers sit side by side.
If it happens: **don't start the engine**, and have the tank drained and the system flushed.

**Limp mode and no-restart countdown:** emissions law requires an "inducement" when DEF runs out, is
poor quality or the system is faulty: warnings with a distance or restart countdown, then reduced power
or speed, and in many light vehicles **no restart** once the countdown ends. In the **US**, EPA issued
guidance in 2025 encouraging makers to soften derates (for example longer countdowns and a final limit
of around 40 km/h, 25 mph, rather than 8 km/h, 5 mph); several heavy-duty makers have released
software updates, and in 2026 EPA also allowed some NOx-sensor-based monitoring updates. Light-duty
vehicles vary by maker. Ask the dealer whether an update applies; the cure for a countdown is still
fixing the fault or filling with good DEF, then clearing it with a scan tool if needed.

## Winter diesel and gelling (Quebec and other cold places)

Diesel contains paraffin wax that forms crystals as it cools.
- **Cloud point:** the temperature at which wax starts to appear. **Cold filter plugging point
  (CFPP)** and **pour point** are lower still.
- In Canada, diesel is sold under **CAN/CGSB-3.517**, with a Type A grade for very cold conditions and
  Type B for general use, and suppliers adjust the blend by **season and region**. In southern Quebec,
  winter diesel is typically blended to work to around **-20 to -25 °C (-4 to -13 °F)** or colder in
  the core winter months; northern regions get colder-rated fuel. The 2025 update of the standard
  allows up to 5 percent biodiesel, which can raise the cloud point slightly.
- The risky times are the **first cold snap of the season** (summer fuel still in the tank) and
  **bringing a vehicle from a warmer region**. Fill up locally before a cold night.

**Prevention:** buy fuel from busy stations in winter, keep the tank above half (less condensation),
use an **anti-gel additive before the cold hits** (it doesn't dissolve wax that has already formed),
plug in the block heater, and consider a fuel filter heater on older trucks.

**If it gels:** symptoms are hard start, then power loss and stalling. Get the vehicle somewhere warm,
use a de-gelling product made for that purpose (follow the label), and replace the fuel filter (it is
often full of wax). **Don't add gasoline**; most modern common-rail makers also forbid kerosene or
other blending. Never heat a fuel tank or filter with a flame.

## Water in fuel

- Water damages high-pressure pumps and injectors fast (corrosion, lost lubrication).
- Most diesels have a **water-in-fuel (WIF) sensor** and a drain on the filter. Drain it at every oil
  change or when the light comes on, into a container.
- A lot of water, or water plus stalling after a fill, means bad fuel: stop driving, drain the tank and
  lines, replace filters, and keep the receipt (the station may be liable).
- Microbial growth ("diesel bug") shows as black slime in filters, mainly in vehicles that sit; a
  biocide and tank cleaning fix it.

## Diesel-specific maintenance

| Item | Typical approach (check the schedule) |
|---|---|
| Engine oil | exact low-ash spec; shorter intervals for short-trip use and towing; check level for dilution |
| Fuel filter | often every 30,000 to 60,000 km (20,000 to 40,000 miles), sooner with poor fuel; bleed air afterwards as the procedure says |
| Air filter | critical for turbo and DPF health; check often in dusty use |
| DEF | top up with fresh ISO 22241 fluid; keep the cap and nozzle clean |
| Coolant | EGR coolers make coolant condition matter; use the right type |
| Glow plugs | replace when weak, before winter |
| Driving | a regular 20 to 30 minute highway run helps the DPF; don't shut off mid-regeneration if avoidable |
| Idling | long idling causes soot and oil dilution; avoid it |

## Deletes and defeat tunes: the law

**The skill doesn't help remove, disable or tune out a DPF, EGR, SCR or DEF system, or catalytic
converters, on road vehicles, or write a defeat tune.** Deleted vehicles fail inspections, can void
insurance and lose resale value, and the fines are real.

| Where | The rule |
|---|---|
| **US** | The **Clean Air Act** prohibits removing or rendering inoperative emissions controls, and making or selling defeat devices. Civil penalties are per vehicle or device and adjusted for inflation every year: as of the January 2025 adjustment, up to about **US$5,911 per tampering violation** for individuals and shops and about **US$59,114 per vehicle** for manufacturers and dealers (check the current table in 40 CFR 19.4). In **January 2026 the Justice Department said it would stop bringing criminal charges** over tampering with emissions software and on-board diagnostics. **Deleting or defeating emissions controls is still illegal** under the Clean Air Act: EPA and DOJ civil penalties continue, and states (California especially) enforce their own laws and inspections |
| **Canada** | Federal regulations under CEPA govern manufacturers and importers. Tampering by owners and shops is regulated **provincially**: **Ontario** prohibits tampering with emission controls under O. Reg. 169/22 (Highway Traffic Act). In **Quebec**, the heavy-vehicle environmental standards regulation (Q-2, r. 33, under the Environment Quality Act) bans removing or modifying pollution-control devices except to repair them, and bans using, selling or renting a vehicle where one has been removed; ministry guidance puts fines from about $1,000 for individuals up to $600,000 for companies (check current amounts). A 2022 ICCT review found most provinces prohibit tampering but four did not, and few had the tools to enforce it. Check the province, especially for light vehicles |
| **UK** | Driving a vehicle modified so it no longer meets its emissions standard is an offence under **Regulation 61A of the Road Vehicles (Construction and Use) Regulations**: fines up to **£1,000 for a car and £2,500 for a light goods vehicle**. The MOT fails a vehicle whose DPF was fitted at build but is missing or tampered with (testers began checking for it in February 2014); testers who pass deleted vehicles face bans. Undeclared modifications can void insurance |
| **EU** | Type-approval law bans defeat devices, and periodic roadworthiness tests check emissions equipment. Penalties are national and vary by member state; check the country |

**Legal repair alternatives:**
- Diagnose why the DPF or SCR keeps failing (sensors, injectors, EGR, boost, driving pattern) and fix the
  cause, then a forced regeneration or an **off-car DPF clean**.
- Replace NOx sensors, DEF pumps and heaters with OEM or certified parts; ask about **extended emissions
  warranties** (US federal law requires long coverage on some major emissions parts; see
  `laws-inspections-warranty.md`) and software updates.
- Use the right oil, fuel and DEF, and change driving habits (a weekly highway run).
- For performance, choose tuning **certified as emissions legal** where available (California's CARB
  Executive Orders are the reference in the US); see `tuning-performance.md`.
- Off-road-only competition vehicles fall under different rules that vary by country; the skill still
  won't help convert a road vehicle.
