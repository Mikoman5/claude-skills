# Diagnosis: method, symptoms and basic tests

Last checked: December 2026. How to work out what is wrong with a car before spending money on
parts: the method professionals use, symptom tables for noises, smells, smoke, leaks, vibrations
and no-starts, and the core tests with what their readings mean. Readings and specs here are
typical ranges for ordinary petrol and diesel cars and light trucks; the exact figure for a
vehicle comes from its service information (factory service manual, OEM service site or a
professional database) for that VIN. For trouble codes see `obd-codes.md`. **If the car is unsafe
to drive right now (brakes, steering, smoke, a red warning light), start with
`emergencies-roadside.md`.**

## The method: test, don't guess

Parts-swapping is the most expensive way to fix a car. Good techs follow the same loop every time.

1. **Verify the complaint.** Drive the car or watch it happen. When, how often, hot or cold, at
   what speed, in which gear, turning which way, after rain? An intermittent fault you can't
   reproduce can't be confirmed fixed.
2. **Gather data.** Scan every module, not just the engine (save the report before clearing
   anything). Note freeze frame data, pending codes, fuel trims, live data. Look: fluid levels,
   leaks, chafed wiring, disconnected hoses, aftermarket accessories, recent repairs.
3. **Check known issues.** Look up technical service bulletins (TSBs) and recalls for the VIN:
   NHTSA (US), Transport Canada's recall database, DVSA (UK), and the maker's owner site. A TSB
   often names the exact cause and the updated part or software. Search for the symptom and
   the model on professional forums, but treat that as a lead, not proof.
4. **Form a theory and test it.** Pick the test that proves or rules out the cause cheapest and
   fastest. Measure; don't assume. A code names a symptom the computer saw, not a failed part.
5. **Repair the root cause.** A fouled plug may be the result of an oil-burning valve seal. A
   dead battery may be a parasitic drain. Ask why the part failed.
6. **Confirm the fix.** Re-create the original conditions. Clear codes only after recording
   them, then run a drive cycle and confirm monitors complete with no return of the fault.

**Keep notes** of every reading. They make the second visit faster and protect a shop if the
customer disputes the work.

## Noises

Where and when matter more than what it sounds like. Note speed, engine RPM, gear, braking,
turning, temperature and road surface. A mechanic's stethoscope (or a long screwdriver to the ear)
finds engine-bay noises; a chassis-ear kit or a passenger listening finds road noises.

| Noise | Usually comes with | Likely causes (most common first) |
|---|---|---|
| **Squeal** | engine start, cold, A/C on, turning the wheel | glazed or loose drive belt, weak belt tensioner, seized pulley; brake wear indicators (squeal while driving that stops when braking, or the reverse) |
| **Squeak** | over bumps, slow speed | dry suspension bushings, ball joints, sway-bar links, strut mounts |
| **Grind** | braking | pads worn to metal (stop driving: rotor damage, and less braking), stone in the caliper shield, seized caliper |
| **Grind** | shifting a manual | clutch not releasing fully, worn synchros |
| **Grind / growl** | turning, rising with speed | wheel bearing (louder loading one side in a turn), CV joint |
| **Knock (deep)** | engine RPM, worse under load or hot | rod bearing (serious: stop and check oil level and pressure), piston slap when cold (often fades warm), detonation (pinging under load: wrong fuel, carbon, lean, timing) |
| **Tick** | engine RPM, at idle | lifter or lash adjuster (low or old oil), exhaust manifold leak (worst cold), injectors (normal on direct injection), loose heat shield |
| **Clunk** | over bumps, shifting into gear, take-off | sway-bar links, ball joints, tie-rod ends, strut mounts, engine or transmission mounts, worn U-joints, excessive driveline lash |
| **Click** | turning sharply under power | outer CV joint (torn boot first) |
| **Whine** | rises with engine RPM | power steering pump (low fluid, aeration), alternator, idler pulley |
| **Whine** | rises with road speed | differential or transfer case (gear wear, low oil), transmission |
| **Hum / drone** | rises with road speed, changes with tyre pressure or road surface | tyre wear (cupping, feathering), wheel bearing |
| **Rattle** | idle or a certain RPM | heat shields, exhaust hangers, catalytic converter substrate broken, timing chain (on start-up, a few seconds), loose interior trim |
| **Hiss** | engine running | vacuum leak, hot coolant escaping (stop and let it cool), tyre leak |
| **Roar** | rising with throttle | exhaust leak or hole, failed muffler |

## Smells

| Smell | Where | Likely cause | Urgency |
|---|---|---|---|
| **Sweet, syrupy** | vents, under hood, under car | coolant leak (heater core if the windshield fogs greasy and the floor is damp) | Fix soon; watch temperature. Coolant is poisonous to people and pets |
| **Burning oil** | under hood, after a drive | oil leaking onto exhaust (valve cover gasket, oil filter, cam seals, turbo lines) | Fix soon; a fire risk if heavy |
| **Rotten eggs (sulphur)** | exhaust | catalytic converter overheating from a rich mixture or misfire, sometimes the fuel | Find the cause (check codes); a glowing cat is a fire risk |
| **Raw fuel** | anywhere | leaking injector seal, fuel line, filler neck, EVAP; flooding or misfire | **Stop and inspect if strong.** No smoking, no sparks |
| **Burning carpet / acrid hot metal** | at a wheel | dragging brake (seized caliper, parking brake on), hard braking downhill | Check wheel heat carefully (not with a bare hand); don't keep driving a dragging brake |
| **Burnt toast / hot plastic** | dash, fuse area | electrical short, overheating wiring or a motor | **Stop, turn off, check for smoke**; disconnect the battery if safe |
| **Clutch smell (burnt paper)** | after hill starts or towing | slipping clutch | Stop riding the clutch; inspect if it persists |
| **Musty** | vents | wet evaporator, blocked A/C drain, old cabin filter | Not urgent |
| **Exhaust in the cabin** | inside | exhaust leak, bad seals, rear hatch open | **Urgent: carbon monoxide.** Windows open, get it checked |

## Smoke

| Colour | When | Likely cause |
|---|---|---|
| **Thin white vapour** | cold start, clears when warm | normal condensation |
| **Thick white, sweet smell, persists warm** | any time | **coolant burning**: head gasket, cracked head, EGR cooler (diesel), intake gasket on some V engines. Watch coolant level and temperature; pressure test and combustion-gas (block) test |
| **Blue / grey** | start-up only | valve stem seals |
| **Blue / grey** | under load or on deceleration | piston rings, PCV system fault, turbo seals, overfilled oil |
| **Black** | under load | too much fuel: rich mixture, leaking injectors, clogged air filter, MAF fault; on diesels, overfuelling, a boost leak or a DPF/EGR problem (some soot on hard acceleration is normal on older diesels) |
| **White-grey from under the hood** | any time | coolant or oil on hot parts, or a fire starting. Pull over, engine off, get out if there are flames |

## Fluid leaks

Put clean cardboard under the car overnight. Colour, smell, feel and location identify most leaks.
Dyes vary by brand, and old fluid darkens.

| Colour and feel | Where | Probably |
|---|---|---|
| Clear, watery, no smell | under the front passenger area | A/C condensate (normal) |
| Green, orange, pink, yellow or blue; sweet; slightly slippery | front, near radiator, hoses, water pump | coolant |
| Brown to black, slippery | under the engine | engine oil |
| Red or pink, oily | middle (transmission) or front (some power steering) | ATF or power steering fluid |
| Light yellow to brown, slippery, thin | near a wheel or under the master cylinder | **brake fluid: don't drive until checked** |
| Thick, dark, gear-oil smell | rear axle, transfer case, manual gearbox | gear oil |
| Blue, thin | front | washer fluid |
| Thin, strong fuel smell | anywhere along the fuel line or tank | **fuel: stop, no ignition sources, get it repaired** |
| Clear-white crust on a battery | battery tray | acid leak or overcharging |

## Vibrations

| When | Likely cause |
|---|---|
| Starts about 80 to 110 km/h (50 to 70 mph), steering wheel shakes | front wheel balance, bent rim, tyre with a separated belt |
| Same speed, felt in the seat | rear wheel balance or tyre |
| Only when braking | warped (uneven thickness) rotors, pad deposits, loose suspension parts |
| On acceleration, goes away coasting | inner CV joint, U-joints, driveshaft angle, engine mounts |
| At idle, in gear | engine misfire, worn engine or transmission mounts |
| Grows with engine RPM in neutral | engine misfire, flywheel or harmonic balancer, accessory pulley |
| At all speeds, getting worse | tyre with internal damage (check for bulges), loose wheel (check lug nuts now) |

## Pulling and steering

| Symptom | Check first |
|---|---|
| Pulls one way all the time | tyre pressures, swap front tyres side to side (tyre "conicity" pull follows the tyre), alignment (camber, caster), dragging brake |
| Pulls only when braking | seized or sticking caliper, contaminated pad, collapsed brake hose, worn suspension bushing |
| Wanders, needs constant correction | worn tie-rod ends or ball joints, toe out of spec, worn rack, low tyre pressure |
| Steering wheel off-centre, car goes straight | toe adjusted with the wheel off-centre, or a steering angle sensor needing calibration (ADAS: see `adas-safety-systems.md`) |
| Heavy steering | low power steering fluid, worn pump or belt, electric steering fault (warning light) |

## Hard start and no-start

First split it: **does the engine crank (turn over) or not?**

### No crank (nothing, or a single click)

| Check | Reading | Means |
|---|---|---|
| Battery voltage, engine off, rested | **12.6 V** full; about 12.4 V roughly 75 %; **12.2 V** about half; under 12.0 V flat | Charge it, then load-test; don't diagnose a starter on a flat battery |
| Voltage while cranking | stays above about **9.6 to 10 V** | Below that: weak battery or bad cables |
| Terminals and grounds | corrosion, loose clamps, engine-to-body ground strap | Clean, tighten; voltage-drop test (below) |
| Interlocks | park/neutral switch, clutch switch, key or immobiliser light flashing | Try neutral; second key; an immobiliser fault needs proper diagnosis (see `coding-ecu.md`) |
| Starter signal | 12 V at the starter's small terminal when cranking | Present but no crank: starter or its supply; absent: relay, switch, wiring |
| Engine seized? | try turning the crank by hand with a breaker bar (key off) | Won't turn: hydrolock (water or coolant in a cylinder) or mechanical failure. Don't keep cranking |

### Cranks but won't start

An engine needs **spark, fuel, compression and correct timing** (diesels: fuel, compression,
timing; glow plugs when cold).

1. **Scan** for codes and check the security light. A crank sensor fault (P0335) means no spark
   and no injection on most cars; check the scan tool's RPM reading while cranking (zero RPM =
   no crank signal).
2. **Fuel**: listen for the pump priming with the key on; check fuel pressure at the rail (see
   tests). Don't trust the fuel gauge alone.
3. **Spark**: a spark tester (a gap tester, not holding a plug lead) on one coil or lead. Coil-on-
   plug engines rarely lose all spark at once unless the crank signal or the supply is gone.
4. **Compression**: cranking sounds even, or fast and free (a broken timing belt or chain spins
   the engine too easily)?
5. **Flooded?** Fuel smell, wet plugs. Most cars have a "clear flood" mode: accelerator to the
   floor while cranking (check the owner's manual).

| Cranks, won't start, and... | Think |
|---|---|
| Started fine yesterday, cold morning | weak battery cranking slowly, fuel gelled (diesel), ice in fuel line |
| Just had fuel | wrong fuel (petrol in a diesel or the reverse: **don't start it again, tow it**) |
| Starts then dies after 1 to 2 seconds | immobiliser, fuel pump, idle control, MAF |
| Spins fast, sounds different | timing belt or chain broken or jumped |
| Hot no-start only | failing crank sensor, vapour lock, leaking injector |

## Warning lights: red vs amber

Most makers follow a colour scheme (ISO 2575 symbols): **red means stop safely now, amber means
attention soon, green or blue is information.**

| Light | Colour | Do |
|---|---|---|
| Oil pressure (oil can) | red | **Stop the engine as soon as it's safe.** Check the level. Don't drive on it |
| Temperature | red | Stop, engine off; see `emergencies-roadside.md` |
| Brake system (! or BRAKE) | red | Check parking brake; if it stays on, low fluid or a hydraulic fault: drive only if braking is normal, to the nearest safe place |
| Charging (battery) | red | Alternator not charging; you have minutes to an hour on the battery. Turn off loads, head for a shop, don't stop and restart unless you must |
| Airbag / SRS | red or amber (by maker) | System may not deploy; get it scanned |
| Check engine (MIL) steady | amber | Get it scanned soon; check the fuel cap |
| **Check engine flashing** | amber | **Active misfire damaging the catalytic converter**: ease off, avoid hard acceleration, get it checked now |
| ABS, traction, tyre pressure (TPMS) | amber | Base brakes still work without ABS; check tyre pressures cold |
| EV/hybrid system, turtle symbol | amber or red | Reduced power; follow the owner's manual and see `ev-hybrid.md` |

## Basic tests and what the readings mean

Readings below are general guides. Compare with the service information and, best of all, with
the other cylinders on the same engine.

| Test | How (outline) | Reading means |
|---|---|---|
| **Compression** | Engine warm, all plugs out, throttle held open, fuel and ignition disabled, gauge in each cylinder, 4 to 6 compression strokes | Petrol: commonly about **900 to 1,400 kPa (130 to 200 psi)**; diesel much higher, around **2,400 to 3,500 kPa (350 to 500 psi)** with a diesel gauge. **Evenness matters most**: cylinders within about 10 to 15 % of each other. A low one: add a teaspoon of oil (**wet test**); if it rises, rings; if not, valves or head gasket. Two low neighbours: head gasket between them. Zero: valve or timing problem, holed piston |
| **Leak-down** | Cylinder at top dead centre on compression, regulated air in, gauge reads % leakage | Under about **10 %** good, 10 to 20 % worn, over **30 %** a real problem. Listen: air at the oil filler = rings; at the throttle body = intake valve; at the tailpipe = exhaust valve; bubbles in the coolant = head gasket or crack. **Hold the crank:** the engine can turn suddenly when air goes in |
| **Fuel pressure** | Gauge on the rail test port (port injection) or scan-tool data (direct injection high side, which runs at very high pressure: **never crack a DI line open**) | Port injection typically **270 to 450 kPa (40 to 65 psi)** depending on design. Low: pump, filter, regulator, wiring. Drops fast after shut-off: leaking injector, check valve or regulator |
| **Vacuum** | Gauge on a manifold port, warm idle | Steady about **57 to 71 kPa (17 to 21 inHg)** at sea level (less at altitude). Steady low: late timing, vacuum leak. Needle drops regularly: burnt valve. Fluttering: worn guides, misfire. Falls slowly as RPM is held at 2,500: restricted exhaust (plugged cat) |
| **Voltage drop** | Meter across a cable or connection **while current flows** (cranking, or the circuit on) | Under about **0.2 V** across a connection and about **0.5 V** across a whole starter cable path is normal. More means resistance: corrosion, loose terminal, broken strands. Finds faults an ohmmeter misses |
| **Charging** | Meter at the battery, engine running, loads off then on | About **13.8 to 14.7 V** on most systems (smart charging systems vary, some lower). Under 13: not charging. Over 15: overcharging, which boils batteries |
| **Parasitic draw** | Ammeter in series with the battery negative after modules sleep (can take 20 to 60 minutes) | Commonly under about **50 mA** on modern cars (check the maker's figure). Pull fuses one at a time (or measure voltage drop across them) to find the circuit |
| **Smoke test** | Smoke machine into the intake or EVAP system at low pressure | Smoke shows the leak: vacuum hoses, intake gaskets, EVAP lines, filler neck. Use the machine's EVAP mode and low pressure on EVAP systems |
| **Cooling pressure test** | Tester on the radiator or reservoir neck, **engine cold**, pump to the cap's rated pressure (often around **100 to 140 kPa / 15 to 20 psi**; read it off the cap) | Holds 10 to 15 minutes: no external leak. Drops with no visible leak: internal (head gasket, heater core: check the carpet). Also test the cap itself |
| **Combustion leak (block) test** | Chemical tester draws air from the radiator neck through blue fluid | Turns yellow (petrol) or green (diesel, depending on the kit): exhaust gas in the coolant, so head gasket or crack |
| **Fuel trims** (scan data) | Short and long term, warm idle and at 2,500 RPM | Total near 0 %, roughly within ±10 %. High positive at idle that improves at RPM: vacuum leak. High positive everywhere: low fuel pressure, dirty MAF, weak pump. Strongly negative: leaking injector, high fuel pressure, oil diluted with fuel |

**Safety while testing:** a running engine has a hot exhaust, moving belts and fans that start on
their own (electric fans can run with the key off). Keep hair, sleeves and leads clear. Disable
fuel and ignition the way the service information says before cranking with plugs out. Fuel
pressure tests release fuel: no ignition sources, eye protection, rags, extinguisher nearby. See
`safety.md`.

## When to send it out

- Internal engine or transmission diagnosis that needs teardown.
- High-voltage hybrid and EV systems (training and insulated tools needed; see `ev-hybrid.md`).
- Airbag and ADAS calibration (see `adas-safety-systems.md`).
- Intermittent electrical faults that need a scope and wiring diagrams: a shop with diagnostic
  experience is cheaper than three wrong parts.

Related: `obd-codes.md`, `photo-sound-analysis.md`, `tools-equipment.md`, `fuel-ignition-air.md`,
`electrical-electronics.md`, `cooling-heating-ac.md`.
