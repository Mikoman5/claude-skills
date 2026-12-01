# Engine mechanical: timing, head gaskets, compression, noises, oil and the big decisions

Last checked: December 2026. How a piston engine works in short, and how to diagnose and decide on
its mechanical failures: timing belts and chains, head gaskets, compression and leak-down, oil
consumption, knocks and ticks, oil pressure, overheating damage, rebuild versus replace, head bolt
practice, break-in, variable valve timing, cylinder deactivation and turbo engines. **Every number
here is a typical range.** Torque values, clearances, timing procedures and oil specs come from the
service information for that VIN (factory service manual, OEM service site or a professional
database). Fuel, ignition and air faults are in `fuel-ignition-air.md`; cooling in
`cooling-heating-ac.md`; diesel-specific engines in `diesel.md`.

## How an engine works, in short

A four-stroke engine repeats **intake, compression, power, exhaust** in every cylinder, once every
two crankshaft turns. The crankshaft turns the camshaft(s) at **half crank speed** through a belt,
chain or gears; the cams open the valves. Everything depends on three things lining up: **air and
fuel in, a seal to compress it, and a spark (or, in a diesel, compression heat) at the right moment.**
Most engine diagnosis is checking those three in order: the top end (valvetrain, head, gasket), the
timing drive and the bottom end (crank, rods, bearings, pistons, rings), all kept alive by oil.

## Timing belts and chains

| | Timing belt | Timing chain |
|---|---|---|
| Life | Scheduled replacement, typically **every 90,000 to 170,000 km (60,000 to 105,000 miles) or 5 to 10 years**, whichever first | Meant to last the engine, but stretches with poor oil care, long oil intervals and some known weak designs |
| Warning before failure | Usually none. Cracks, missing teeth, oil contamination on inspection | Rattle on cold start for a few seconds, cam/crank correlation codes, timing deviation in live data |
| Replace with it | Tensioner, idlers, often the **water pump if the belt drives it**, cam and crank seals if leaking | Guides, tensioner, often sprockets and phasers; sometimes the oil pump chain |

**Chain stretch symptoms:** rattle at start-up that fades as oil pressure builds, a check engine light
with **P0008, P0009, P0016 to P0019** (cam/crank correlation), and in live data a cam position
deviation that grows over time. Many makers publish a scan-tool value or a measurement limit (for
example camshaft deviation in degrees). Use the maker's test before condemning a chain; a weak
tensioner, a bad phaser or low oil can mimic stretch.

**Interference engines:** in most modern engines the valves and pistons share space at different
times. If the belt or chain breaks or jumps, pistons hit open valves: bent valves, sometimes broken
pistons or a damaged head. In a **non-interference** engine it just stops. Look the engine up before
quoting; on an interference engine a skipped belt means a compression or leak-down test before
fitting a new belt, not just a new belt.

**Replacement in principle:**
1. Rotate the engine **by hand** with a wrench on the crank bolt, in the normal direction, to the
   maker's reference point (usually number 1 cylinder at top dead centre).
2. Line up the **timing marks** (sprocket dots, notches, painted links, or the cam and crank locking
   tools many engines need; many modern engines have no usable marks and must be locked with tools).
3. Fit the new parts, set tension the maker's way, and **turn the engine two full crank turns by
   hand** and recheck every mark. If it binds, stop: something is wrong and forcing it bends valves.
4. Crank bolts are often **single-use torque-plus-angle** bolts, and on some engines the crank
   sprocket is keyless (friction only). Use the procedure, not feel.

## Head gaskets

| Symptom | Points to |
|---|---|
| Coolant loss with no visible leak | head gasket, cracked head, leaking EGR cooler (diesel) or heater core |
| White exhaust smoke that smells sweet, especially after start-up | coolant burning in a cylinder |
| Bubbles in the reservoir, hoses rock-hard soon after a cold start, overheating under load | combustion gas in the cooling system |
| Misfire on one cylinder after sitting, worse at cold start | coolant seeping into the cylinder |
| Milky oil | coolant in oil (gasket, head, oil cooler) **or** just condensation from short trips; test before deciding |
| Oil in coolant | head gasket or a failed oil cooler |

**Tests, in order of cost:**
- **Combustion leak (block) test:** a chemical fluid in a tester over the reservoir neck changes
  colour (commonly blue to yellow or green) when it sees CO2 from combustion. Draw air from above the
  coolant, never coolant itself, and run the engine to temperature. An **exhaust gas analyser**
  sniffing the reservoir (HC or CO2) does the same job more sensitively.
- **Cooling system pressure test:** pump the system to the cap's rated pressure (commonly **90 to 140
  kPa, 13 to 20 psi**, stamped on the cap) with the engine cold. A drop with no external leak means
  coolant is going somewhere inside. Pull the plugs afterwards and look for a wet or steam-cleaned
  cylinder.
- **Leak-down test** with bubbles in the coolant confirms which cylinder (below).
- **Head flatness** once it's off: straight edge and feeler gauge across and diagonally. Limits are in
  the service information and are small (often hundredths of a millimetre, a few thousandths of an
  inch). Check the block deck too.

Sealer products can buy time on a small external or seep leak; they rarely fix a combustion leak and
can clog heater cores and radiators. Tell the owner both sides.

**Safety:** never open a hot cooling system (see `cooling-heating-ac.md`). Combustion gas in the
coolant makes it overpressure faster than normal.

## Compression and leak-down

**Compression test (dry):** engine warm, battery charged, all plugs out, **fuel and ignition
disabled** (pull the fuel pump fuse or relay and the coil or injector connectors), throttle held wide
open. Crank 4 to 6 compression strokes per cylinder and record the highest reading.

| What you see | Usually means |
|---|---|
| All cylinders even and in the normal range | bottom and top end sealing are fine |
| Healthy gasoline engine | **commonly 1,000 to 1,400 kPa (140 to 200 psi)**, depending on compression ratio, cam and altitude; some engines lower. Check the spec |
| Healthy diesel | much higher, commonly **2,400 to 3,400 kPa (350 to 500 psi)** or more, with a diesel adapter and gauge |
| One cylinder more than about **10 to 15 percent** below the others | that cylinder has a problem |
| Two **adjacent** cylinders low | head gasket between them, or a warped head |
| One cylinder near zero | burnt or bent valve, broken ring land, hole in a piston, broken rocker or cam lobe |

**Wet test:** squirt a teaspoon (about 5 mL) of engine oil into the low cylinder and retest. A big
rise points to **rings or bore**; no change points to **valves or gasket**.

**Leak-down test:** more precise. Bring the cylinder to TDC on its compression stroke, feed regulated
air (commonly **690 kPa, 100 psi** in), and read the percentage lost.

| Leakage | Reading |
|---|---|
| Under about 10 percent | good |
| About 10 to 20 percent | worn but usable; compare cylinders |
| Over about 20 to 30 percent | a problem; listen for where it goes |

| Air heard or seen at | Leaking past |
|---|---|
| Throttle body or intake | intake valve |
| Tailpipe | exhaust valve |
| Oil filler or dipstick tube | rings or piston |
| Bubbles in the coolant | head gasket or cracked head |
| Next spark plug hole | gasket between cylinders |

**Safety:** air at TDC can **spin the crank hard** if the piston is off-centre. Keep hands clear,
hold the crank with a breaker bar the right way, and keep the tester line from whipping. Some
leakage past rings on a cold engine is normal; test warm when you can.

## Oil consumption

| Clue | Likely source |
|---|---|
| Puff of blue smoke at start-up after sitting, then clears | valve stem seals or guides |
| Blue smoke on long downhill engine braking (high vacuum) | valve seals, or a PCV problem |
| Blue smoke under load, oily plugs, high crankcase pressure | worn or stuck rings (low-tension rings on some engines are known to stick with carbon) |
| Oil in the intake tract and intercooler, smoke on boost | turbo seals or a blocked turbo oil drain |
| Consumption with no smoke and clean exhaust | external leaks (rear main, valve cover, oil cooler) or the PCV system pulling oil |
| Oil level rising | fuel dilution (short trips, direct injection, diesel regeneration) or coolant; smell and test it |

**PCV system:** a stuck-open valve or a torn diaphragm in an integrated separator pulls oil into the
intake (sometimes with a whistle and lean codes); a blocked one raises crankcase pressure and pushes
oil out of seals. Check it before blaming rings.

**Measuring:** fill to the full mark on level ground with a warm engine after a set settling time,
note the odometer, drive, and recheck the same way. Some makers publish allowances as high as about
**1 L per 1,000 to 2,000 km (1 US quart per 1,000 to 2,000 miles)** before they call it abnormal.
For a warranty claim the dealer runs the maker's own consumption test; document every top-up.

## Knocks and ticks

Pin down three things: **speed** (crank speed or half speed, which is cam speed), **location** (top or
bottom of the engine) and **what changes it** (load, temperature, cutting a cylinder). A mechanic's
stethoscope, or a long screwdriver to the ear, and a phone recording help; see
`photo-sound-analysis.md`.

| Noise | Sounds like | Behaviour |
|---|---|---|
| **Rod knock** | deep, heavy knock from the bottom end | crank speed, louder under load and on throttle tip-in, often quieter when that cylinder's injector or coil is unplugged; usually low oil pressure too. **Stop driving it** |
| Main bearing knock | duller, deeper thud | under load, low oil pressure |
| Piston slap | hollow knock | loud cold, fades as the engine warms |
| **Lifter or lash tick** | light, fast tick from the top end | cam speed (half crank), may quiet when oil warms; worse with low or thin oil; collapsed or worn lifter if constant |
| **Injector tick** | sharp, even clicking at all injectors | **normal on direct-injection engines** and the high-pressure fuel pump; compare with a known-good car |
| Exhaust manifold leak | tick or puff near the manifold | loud cold, quieter warm as metal expands; soot marks at the joint |
| Timing chain rattle | rattle at the front | at start-up or when hot at idle |
| Detonation (spark knock) | metallic ping under load | low octane, carbon, overheating, lean mixture |

Cutting a cylinder (unplug its injector or coil briefly on a running engine, with the maker's
procedure) and listening for change is the classic rod-knock test. Low oil, a cheap filter or the
wrong viscosity cause many ticks; check level and oil first.

## Oil pressure

- **The red oil light means stop the engine now.** It usually means pressure has dropped below a
  minimum (often around 30 to 50 kPa, 4 to 7 psi). Minutes of driving can destroy bearings.
- Typical healthy values vary widely. A rough rule is about **70 kPa (10 psi) per 1,000 rpm hot**,
  with a warm idle commonly **70 to 200 kPa (10 to 30 psi)**. Use the spec.
- **Confirm with a mechanical gauge** in the sender port before condemning the engine. Senders and
  wiring fail often; on engines with variable-output oil pumps the ECU sets the pressure on purpose.
- Low pressure causes: low oil, wrong viscosity, fuel dilution, clogged pickup screen (sludge,
  silicone from too much sealant), worn bearings, worn pump, a stuck relief valve, a failed
  variable-pump solenoid.

## Overheating damage

A serious overheat can blow the head gasket, warp or crack an aluminium head (flatness check, then
a machine-shop pressure test), scuff pistons and stick rings (compression, leak-down, oil use
afterwards), stretch head bolts (always replace them) and cook seals. An engine that kept overheating after the gauge went red, lost all coolant, or went into a
temperature limp mode is a candidate for a full assessment before money goes into it.

## Repair, rebuild, used or remanufactured engine

| Option | Fits when | Watch for |
|---|---|---|
| Repair in place (gasket, chain, seals) | the bottom end is sound (good compression, oil pressure, no knock) | hidden damage; quote the "while you're in there" parts up front |
| Rebuild (machine shop) | uncommon engine, classic, high-value or a build; you want a known result | cost of machining, parts availability, time; quality depends on the shop |
| Remanufactured engine | common engine, long ownership planned | warranty terms (labour often excluded or capped), core charge, required fluids and break-in |
| Used engine | older or lower-value vehicle | unknown history; ask for mileage, a compression video or test, and a written warranty; swap sensors and accessories carefully |
| Replace the vehicle | repair cost passes the car's value or other big repairs are due | rust, transmission condition, the owner's plans |

Ask whether the engine is covered by a **recall, extended warranty or class settlement** first.
Examples of well-documented cases (check the VIN on the maker's or NHTSA's lookup, and Transport
Canada's in Canada):
- **GM 6.2 L V8 (L87)** in 2021-2024 full-size pickups and SUVs: recalled in 2025 for connecting rod
  and crankshaft bearing failures; NHTSA opened a follow-up query in January 2026 over failures after
  the remedy.
- **Hyundai and Kia Theta II** four-cylinders (roughly 2011-2019 models): recalls for connecting rod
  bearing failure, a knock-sensor detection software campaign, and a US class settlement giving
  lifetime engine coverage for that failure if the software was installed.
- **Honda 1.5 L turbo** (2017-2018 CR-V, 2016-2018 Civic): fuel dilution of the oil in cold climates
  with short trips; Honda issued software updates and extended powertrain coverage.

## Head bolts and torque-to-yield practice

- **Torque-to-yield (TTY) bolts** are tightened past their elastic limit (usually a torque, then one
  or more **angle** steps such as +90 degrees). They are **single use**: reuse them and they can snap
  or lose clamp load. Some makers allow reuse if the bolt's length stays within a limit; measure it.
- **Clean and dry blind holes.** Oil or coolant left in a bolt hole can hydraulic-lock and crack the
  block when the bolt is torqued. Chase threads with a thread chaser (not a cutting tap unless
  damaged) and blow out the holes, with eye protection.
- Lubricate threads and under the head only as the service information says; lubrication changes
  clamp load a lot at the same torque.
- **Follow the sequence** (usually from the centre outward in a spiral) and every step. Use an angle
  gauge, not a guess.
- **Surface prep:** plastic scrapers and the maker's approved method. Abrasive discs on aluminium
  remove metal and leave grit that destroys bearings. Keep debris out of oil and coolant passages.
- Multi-layer steel gaskets need very flat, smooth surfaces; follow the surface finish spec after
  machining.

Never invent a torque value. If the service information isn't available, say so and point the person
to it.

## Break-in

| Engine | Typical guidance |
|---|---|
| New vehicle | follow the owner's manual; many ask for varied speeds and no full-throttle or towing for the first 1,000 to 1,600 km (600 to 1,000 miles) |
| Freshly rebuilt engine | vary load and rpm, avoid long steady cruising and lugging, use moderate throttle to seat rings; first oil and filter change early (often a few hundred km or miles) |
| Flat-tappet camshaft (older engines) | cam break-in run, typically about 20 minutes at 2,000 to 3,000 rpm right after first start, with high-zinc break-in oil and assembly lube; don't idle it |

## Variable valve timing and cam phasers

Most modern engines move cam timing with **oil-pressure-driven phasers** controlled by solenoids
(oil control valves). Some use electric phasers.

| Symptom | Check |
|---|---|
| Codes **P0010 to P0025** (actuator circuit, timing over-advanced or retarded) | oil level and condition first, then the solenoid (resistance, command it with a scan tool and watch actual versus desired), its screen or filter, wiring |
| Knock or rattle at start-up for a second or two | phaser lock pin worn, low oil pressure at start |
| Rough idle, poor power, no codes | phaser stuck; compare desired and actual cam angles in live data |

Dirty or wrong-viscosity oil is the most common root cause; VVT engines are fussy about the exact
spec.

## Cylinder deactivation (AFM, DFM, ACT and similar)

Many V6 and V8 engines (and some four-cylinders) shut off cylinders at light load to save fuel. They
use special lifters or rocker arms that collapse on command.

Common problems in general terms:
- **Lifter failure** in the deactivating lifters: a tick, then a misfire and a flat cam lobe.
- **Oil consumption** on some designs (oil sprayed at the deactivated cylinders, or PCV loading).
- Shudder or vibration when cylinders drop out, especially with worn engine mounts or torque
  converter clutch issues.

Keep oil level and spec exact and the change interval honest. Plug-in devices that stop deactivation
change how the engine runs against its emissions and fuel-economy certification. The skill doesn't
recommend them on road vehicles; check the maker's guidance and repair the failed hardware instead.

## Turbocharged gasoline engines and oil

- **Use the exact oil approval** the maker lists (an API, ILSAC or ACEA category and often an OEM
  approval number). Modern categories (API SP or newer) include protection against **low-speed
  pre-ignition (LSPI)**, a violent knock at low rpm and high load that can break pistons in small
  turbo direct-injection engines.
- Turbo bearings live on oil. **Coking** (oil baking in the turbo's centre housing after a hot
  shutdown) is less common with modern water-cooled turbos, but after hard driving or towing let the
  engine idle 30 to 60 seconds before shutting off unless the maker says otherwise.
- Short trips in the cold plus direct injection dilute oil with fuel. Check the dipstick for a rising
  level and fuel smell, and use the severe-service oil interval.
- Turbo failures (smoke, whine, oil in intake, shaft play) are in `fuel-ignition-air.md`. A new turbo
  on an engine with a blocked oil feed or drain fails the same way; replace the feed line and its
  screen or banjo filter as the maker directs.

## Safety for engine work

- Support the vehicle on **stands on solid ground**, never a jack alone. Support the engine with an
  engine support bar or a jack under a wood block on the oil pan only where the maker allows.
- Use an engine hoist with a load leveller, chains on the maker's lift points and nobody under the
  load.
- Disconnect the battery before work near the starter, alternator or airbag wiring; see `safety.md`.
- Used engine oil is a skin irritant and suspected carcinogen; wear nitrile gloves and recycle it.
- Brake cleaner near hot exhaust or welding can form toxic gases; keep chlorinated cleaners away from
  heat and use non-chlorinated in an engine bay.
