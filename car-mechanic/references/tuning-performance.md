# Tuning and performance: mods that work, doing them safely, and the law

Last checked: December 2026. Modifying cars for handling, braking, power and looks: what each mod
really does, what it costs, the supporting work it needs, how to read a dyno sheet, safe tuning
limits in general terms, and the legal side in Canada (with Quebec detail), the US, the UK and the
EU. **This skill does not help with emissions deletes or defeat tunes on road vehicles** (see
"Lines the skill holds" below). Prices are rough 2026 street prices in US or Canadian dollars and
vary widely by vehicle.

## Start with the goal

The cheapest, most effective sequence for most road cars: **driver training, tyres, brakes
(pads and fluid), alignment, then suspension, then power.** Power without grip and braking just
gets you to the next corner faster than you can deal with it.

### Handling

| Mod | What it really does | Rough cost | Watch out for |
|---|---|---|---|
| **Better tyres** | The single biggest change in grip, braking and wet behaviour | $600 to $1,800 a set | Summer performance tyres are dangerous in cold weather; Quebec requires winter tyres from 1 December to 15 March (see `laws-inspections-warranty.md`) |
| **Performance alignment** | More negative camber and tuned toe for turn-in and even tyre wear on track | $100 to $250 | Aggressive settings wear road tyres fast |
| **Anti-roll bars** | Shift balance front to rear; reduce roll | $250 to $700 | Too stiff at one end makes that end break away first |
| **Lowering springs** | Lower CG, less roll, the look | $250 to $500 | Usually mismatched to stock dampers; shortens bump travel; harsh ride; geometry changes (see below) |
| **Coilovers** | Adjustable ride height and damping | $900 to $4,000+ | Cheap units often ride badly and wear fast; set up properly or they're worse than stock |
| **Bushings (polyurethane or solid)** | Sharper response | $200 to $800 | More noise and vibration; some squeak |
| **Lighter wheels** | Less unsprung and rotating mass | $800 to $3,000+ | Offset and width change scrub radius and rubbing; check load rating |

### Braking

| Mod | What it really does | Rough cost | Watch out for |
|---|---|---|---|
| **High-temperature brake fluid** (DOT 4 or racing DOT 4) | Resists boiling and pedal fade | $30 to $80 | Absorbs water; change it often, before every track season. Never DOT 5 (silicone) in a system built for glycol fluid |
| **Performance pads** | More bite and fade resistance | $100 to $300 per axle | Track pads can be noisy, dusty and weak when cold on the street |
| **Braided lines** | Firmer pedal | $80 to $200 | Must be approved for road use (DOT marking in the US, CMVSS in Canada, E-mark or equivalent in UK/EU) |
| **Big brake kit** | More thermal capacity for repeated stops | $1,500 to $5,000+ | Rarely shortens a single stop (tyres limit that); can upset front-rear bias and ABS calibration |

**Safety:** brake dust from old cars may contain asbestos; never blow it off with compressed air.
Brake cleaner is toxic and must never reach a welding arc (chlorinated cleaners make phosgene gas).
See `brakes-steering-suspension.md`.

### Power

| Mod | Realistic gain | Rough cost | Notes |
|---|---|---|---|
| Cold air intake (NA engine) | 0 to 3 percent; often nothing measurable | $150 to $500 | Can draw hot air or water; MAF readings may shift |
| Cat-back exhaust | Small gains, mostly sound | $500 to $2,500 | Noise limits apply; keep every emissions part ahead of it |
| **ECU calibration on a turbo engine** (emissions-legal) | Often 10 to 30 percent | $500 to $1,500 | Biggest bang for the money on turbo cars; must keep all emission controls working |
| ECU calibration on an NA engine | 2 to 7 percent | $400 to $1,000 | NA engines have little headroom without hardware |
| Intercooler upgrade | Restores power lost to heat soak | $600 to $1,500 | Most useful for repeated pulls and track use |
| Turbo or supercharger kit | 30 to 60 percent or more | $4,000 to $10,000+ installed | Needs fuel, cooling, clutch and brake upgrades; legality depends on certification (below) |
| Engine swap | Whatever the donor makes | Often $8,000 to $30,000+ | See `builds-restoration.md` |

### Looks

Wheels, wraps, body kits, lighting and tint are where owners most often fall foul of the law
without meaning to. Check the lighting, tint and protrusion rules below before buying.

## Supporting mods: don't skip these

More power means more heat, more fuel, more torque through the driveline and more speed to stop.

| System | What to check or upgrade |
|---|---|
| **Cooling** | Radiator, fan control, oil cooler, transmission cooler; see `cooling-heating-ac.md` |
| **Fuel** | Pump and injector capacity (aim to stay under about 80 to 85 percent injector duty cycle); fuel pressure; the right octane |
| **Ignition** | Plugs one or two heat ranges colder on boosted engines, gapped tighter per the tuner |
| **Clutch and driveline** | Clutch torque capacity, axles, differential; automatic transmissions may need torque limits or recalibration |
| **Brakes and tyres** | Matched to the new speed potential |
| **Monitoring** | Wideband oxygen sensor, oil pressure and temperature, boost, knock count logging |

## Dynos and what the numbers mean

| Dyno type | How it works | Notes |
|---|---|---|
| **Inertia (drum) chassis dyno** | Car accelerates a heavy drum; power calculated from how fast it speeds up | Quick and repeatable; can't hold a steady load |
| **Load-bearing (eddy-current or water-brake) chassis dyno** | Brake holds the car at set rpm and load | Needed for proper part-throttle and steady-state tuning |
| **Hub dyno** | Bolts to the hubs in place of wheels | No tyre slip; consistent |
| **Engine dyno** | Engine on a stand | Where maker crank figures come from |

- **Crank (flywheel) vs wheel power:** makers quote crank power. A chassis dyno measures at the
  wheels. The difference (driveline loss) is often loosely quoted as 10 to 20 percent; the real
  figure varies with drivetrain layout, transmission type, tyres and dyno.
  **Compare wheel numbers to wheel numbers on the same dyno.**
- **Correction factors:** results are corrected to standard air. **SAE J1349** is the common
  conservative standard; older "STD" or uncorrected readings come out higher. Check which was used.
- **Same day, same dyno, same operator** is the only fair before-and-after test. Different dynos
  can disagree by 10 percent or more.
- **Look at the whole curve,** not just peak numbers: area under the curve across the rev range you
  use is what you feel.
- **Safety on a dyno:** ratchet straps rated for the vehicle, fire extinguisher ready, extraction
  for exhaust, nobody standing in line with the wheels.

## Forced induction basics

| Type | Character |
|---|---|
| **Turbocharger** | Driven by exhaust energy; efficient; some lag; boost builds with rpm and load |
| **Roots or twin-screw supercharger** | Belt-driven positive displacement; instant torque; more heat and parasitic loss |
| **Centrifugal supercharger** | Belt-driven compressor; power builds with rpm, like a linear turbo |

- **Boost** is gauge pressure above atmosphere: 1 bar is about 14.5 psi.
- **Pressure ratio** = (boost + atmospheric) / atmospheric. At altitude the same boost means less
  air.
- **Charge cooling (intercooler)** is essential; hot air means less density and more knock.
- **Lower compression or retarded timing** is usually needed on engines not designed for boost.
- **Oil and coolant supply to the turbo** must be right; turbos fail from oil starvation and
  contamination far more than from boost.

## Safe tuning in general terms

This is the theory; the calibration itself belongs to an experienced tuner using data logs.

- **Knock is the enemy.** Watch knock sensor activity in logs. Repeated knock retard means less
  timing, more fuel, lower boost or better fuel. On boosted engines, sustained knock destroys
  pistons quickly.
- **Air-fuel ratio (lambda):** stoichiometric gasoline is about 14.7:1 (lambda 1.0); E85 about
  9.8:1. Cruise sits at lambda 1.0 so the catalytic converter works. Full-load targets on gasoline
  are richer for cooling: naturally aspirated engines often around lambda 0.85 to 0.90 (about 12.5
  to 13.2:1), boosted engines often around lambda 0.75 to 0.82 (about 11.0 to 12.0:1). Use lambda
  when comparing fuels. Exact targets depend on the engine; follow the tuner's data.
- **Exhaust gas temperature (EGT):** sustained very high EGT kills turbos, exhaust valves and
  catalysts. Gasoline turbo engines commonly keep pre-turbine EGT below roughly 950 °C (1,740 °F);
  diesel tuners often keep sustained EGT below about 650 to 700 °C (1,200 to 1,300 °F) measured
  pre-turbo. Treat these as conservative rules of thumb, not specs.
- **Fuel quality:** tune for the fuel actually available. A tune for 94 AKI (98 RON) run on 87 AKI
  is how engines break.
- **Change one thing at a time** and log before and after.

## The legal side

### Emissions

| Where | Rule |
|---|---|
| **US federal** | The Clean Air Act prohibits tampering with emission controls and making, selling or installing defeat devices. EPA's enforcement focuses on sellers, installers and fleets, but owners are not exempt. Parts that affect emissions should be shown not to raise them |
| **California** (and states that adopt its rules) | Vehicle Code 27156: an aftermarket part that affects emissions may be sold and installed only if CARB has exempted it with an **Executive Order (EO) number**. The number appears on the part or its label and can be checked by Smog Check stations, BAR Referee stations and on CARB's EO database. An EO is valid only for the vehicles and model years listed. Failing Smog Check for an illegal part can block registration |
| **Canada federal** | The On-Road Vehicle and Engine Emission Regulations prohibit defeat devices for vehicles sold in Canada. Tampering by owners is mostly provincial |
| **Quebec** | The *Règlement sur la qualité de l'atmosphère* (section 96.2) prohibits removing or modifying anti-pollution equipment on vehicles, or allowing it; heavy vehicles have their own regulation |
| **Ontario** | Highway Traffic Act and O. Reg. 169/22: the emission control system must be intact and untampered |
| **Other provinces** | Most prohibit tampering; a few (Alberta is the most cited) have historically had no general prohibition. Federal rules still bind sellers |
| **UK** | MOT emissions test and visual check for the catalyst, DPF and other parts fitted as standard; removing a DPF or catalyst is a fail and can bring a fine. Notify the insurer of every modification |
| **EU** | Type approval law bans defeat devices; national roadworthiness tests (Directive 2014/45/EU) check emissions; national law sets penalties. In Germany, an emissions-relevant part needs approval documents (see below) |

**"Off-road only" and "race only" parts** are not legal on a car that is driven on public roads,
whatever the box says. In the US, the RPM Act, which would protect converting street cars into
dedicated race cars, has been introduced several times but was not law at the last check; verify
on congress.gov.

### Noise

- **US:** many states set limits; California has a 95 dB(A) limit for most passenger cars
  measured under SAE J1492, and modified exhausts louder than stock invite tickets in most states.
- **Canada:** provinces and municipalities enforce noise; Quebec's Highway Safety Code requires an
  exhaust system in good order and prohibits modifications that make it louder, and Montreal and
  other cities run noise enforcement.
- **UK:** the MOT checks that the exhaust isn't louder than a standard one, and modifying an exhaust
  to make it louder is an offence under the Construction and Use rules.
- **EU:** cars are type-approved to noise limits (Regulation (EU) 540/2014); aftermarket exhausts
  need approval (E-mark or national approval) to be legal.

### Lighting

- **US:** NHTSA's position is that **no LED light source is approved for use in a replaceable-bulb
  (halogen) headlamp**; LED "plug-in" bulbs in halogen housings are non-compliant, and states
  enforce. Complete headlamp assemblies built and certified for LED are legal.
- **Canada:** CMVSS 108 governs; the same physics problems apply, and the SAAQ has a page on LED and
  xenon headlight conversions. Assume a conversion bulb in a halogen housing will be rejected.
- **UK:** since **14 October 2026**, MOT testers can accept **approved LED replacement (LEDr) bulbs**
  in compatible halogen headlamps, if the bulb carries its approval marking. Unapproved LED or HID
  conversion bulbs in halogen units still fail, and DVSA says illegal fitment can bring a fine.
- **EU:** only type-approved lamps and approved replacement light sources; some member states have
  approved specific LED retrofit bulbs for listed models (Germany did this first). Check the approval
  list for the exact model.
- Coloured lights to the front (other than white/amber where allowed), flashing blue/red, and
  underglow while driving are restricted almost everywhere.

### Lowering, lifting and ride height

| Where | Rule |
|---|---|
| **Quebec** | The Highway Safety Code bars many modifications without **SAAQ approval**. The SAAQ inspects lowered and lifted vehicles: **no contact** between tyres and body, or between components and the ground, in normal driving; **cut, heated or bundled springs are prohibited**; the owner must show wheel alignment within the maker's specifications; **hellaflush** (extreme negative camber and stretched tyres) is prohibited; a tyre diameter change under 3 percent is acceptable on a modified suspension. Approved changes are recorded on a certificate of inspection with photos and measurements, and **any later height change voids it**. In some cases the SAAQ asks for an engineer's report. Front side windows must let through **at least 70 percent of light**; the windshield may only have a tinted band at the top (15 cm / 6 in) |
| **Other provinces** | Rules on lift height, bumper height, tyre size and fender coverage vary by province (BC, for example, sets lift limits). Check the provincial ministry |
| **US** | State law: many states set bumper or frame height limits by vehicle weight, headlight height and fender coverage rules. Check the state vehicle code |
| **UK** | No fixed lowering limit, but the car must pass the MOT (tyre contact, steering and suspension condition, headlamp aim) and be declared to the insurer |
| **EU** | Germany and several others require an approval for suspension changes (parts with an ABE or parts certificate, then an inspection and an entry in the registration papers); see below |

### Germany and the EU approval system

In Germany, many modifications cancel the car's operating permit unless they're approved:
- Parts with an **ABE** (general operating permit) can often be fitted with just the ABE paper in
  the car, if its conditions are met.
- Parts with a **Teilegutachten** (parts certificate) need a **change inspection (Änderungsabnahme)**
  by an inspection engineer (TÜV, DEKRA, GTÜ, KÜS and similar) and usually an update to the
  registration papers.
- Anything without these needs an **individual approval (§ 21 StVZO)** based on an expert report,
  which is slow and costly.
- Other EU countries have their own versions; some (Netherlands, Belgium) are strict, others less
  so. Check before buying parts.

### Insurance: declare everything

- **Undeclared modifications** are one of the most common reasons insurers refuse claims or void
  policies.
- **UK:** the Financial Ombudsman Service reports cases where insurers voided policies over undeclared
  modifications; under the Consumer Insurance (Disclosure and Representations) Act 2012 the remedy
  depends on whether non-disclosure was deliberate, reckless or careless, but either way you may end
  up paying. Also note that a declared modification may still not have its value covered unless the
  policy says so.
- **Canada and the US:** the same principle under provincial and state insurance law; tell the
  insurer in writing and keep the reply. In Quebec, the SAAQ public plan covers bodily injury, but
  your private insurer covers property damage and can deny a claim over a material change you
  didn't declare.
- **Track days** are almost always excluded from road policies; buy track day insurance.

### Warranty effects

| Where | Rule |
|---|---|
| **US** | Under the **Magnuson-Moss Warranty Act** (15 U.S.C. 2302) and the FTC's interpretation, a maker can't void a warranty just because aftermarket or recycled parts were used. **The warrantor must show the part caused the failure** before denying that claim; the rest of the warranty stays. A part that was defective or badly installed and damaged a covered part can justify denying that specific repair. Tuning that changes engine calibration is the most common reason powertrain claims are refused, and many makers flag reflashed ECUs |
| **Canada** | No direct federal equivalent; the warranty contract and provincial consumer law apply. Quebec's Consumer Protection Act gives a legal warranty of quality and, since Bill 29 (2023), strengthens rights on repair parts and information. Expect the dealer to deny claims they can link to a mod |
| **UK** | The Consumer Rights Act 2015 covers the seller; manufacturer warranties are contracts. Servicing at an independent garage using the maker's schedule and parts of matching quality shouldn't void it (Motor Vehicle Block Exemption rules) |
| **EU** | Block exemption rules (Regulation 461/2010, extended to 31 May 2028) protect servicing at independent garages; modifications that cause a failure can still lose cover for that failure |

## Track days and safety gear

- **Before the event:** fresh high-temperature brake fluid, pads with plenty of material, wheel
  nuts torqued to spec (the value from the service information, rechecked after the first session),
  no loose items in the cabin, tyres checked, fluids topped.
- **Helmet:** a current Snell SA or FIA-rated helmet; many events reject motorcycle-rated helmets.
  Replace after any impact and by the age limit the organiser sets.
- **Clothing:** long sleeves and pants (cotton or fire-resistant suit), closed shoes.
- **Seats and harnesses:** a harness without a proper roll bar or cage can make a rollover worse;
  never mount harnesses in a way the maker doesn't support. Head and neck restraints (FIA 8858 or
  SFI 38.1) go with harnesses.
- **Fire:** a mounted, secured extinguisher; never a loose one in the footwell.
- **Organisers:** HPDE groups in North America, track days and sprints in the UK, Nürburgring-style
  public sessions in the EU. Their technical inspection rules are a good minimum standard.

## Lines the skill holds

- **No help removing or defeating emissions equipment on road vehicles:** catalytic converter,
  DPF, EGR, SCR/DEF, evaporative system, oxygen sensor "simulators", O2 or DTC suppression tunes,
  or any other defeat calibration. The legal alternatives: fix the fault properly, use parts with
  a CARB EO or equivalent approval, choose an emissions-legal tune, or build a dedicated race car
  that never goes on the road (and check the local rules on that too).
- **No disabling of airbags, ABS, stability control or other safety systems** except under the
  proper repair procedure.
- **No odometer or speed limiter changes intended to mislead.** See `coding-ecu.md`.

## Related files

`engineering-design.md`, `coding-ecu.md`, `builds-restoration.md`, `laws-inspections-warranty.md`,
`brakes-steering-suspension.md`, `fuel-ignition-air.md`, `diesel.md`.
