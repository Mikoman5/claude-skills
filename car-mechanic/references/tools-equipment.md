# Tools, equipment and service information

Last checked: December 2026. What tools to buy and in what order, from a driveway starter kit to a
working shop: hand tools, torque wrenches, scan tools by tier, meters, lifting gear, specialty
tools, service information sources, and equipment for a repair business. Tool types are named,
not brands. Lifting safety is here because the tool and the risk are the same thing; general shop
safety is in `safety.md`.

## Starter kit (driveway DIY)

| Item | Why |
|---|---|
| **3/8 in drive socket set**, metric 8 to 19 mm (plus SAE if the car or truck is older North American), 6-point sockets, extensions, universal joint | Most of the work. 6-point grips better than 12-point on tight fasteners |
| **1/4 in drive set**, 5.5 to 14 mm | Interior and small fasteners |
| **1/2 in drive breaker bar** and sockets for wheels (17, 19, 21 mm and 13/16 in common) | Lug nuts, axle nuts, suspension |
| Combination wrenches, metric 8 to 19 mm | Where sockets don't fit |
| Screwdrivers, Torx and hex bits (T10 to T55, 4 to 10 mm), triple-square on some European cars | Modern cars use Torx everywhere |
| Pliers: slip-joint, needle-nose, side cutters, locking pliers, hose-clamp pliers | |
| **Torque wrench** (see below) | Wheels, plugs, drain plugs, anything with a spec |
| **Floor jack and a pair of jack stands** rated for the vehicle (see Lifting) | Never work under a car held by a jack |
| Wheel chocks | Every lift |
| Oil drain pan, funnel, filter wrench | Oil changes |
| Basic **digital multimeter** and a **code reader** | Electrical checks and codes |
| Work light (LED, rechargeable), nitrile gloves, safety glasses | |
| Tyre pressure gauge and tread depth gauge | |

## Intermediate (serious DIY, apprentice)

- 1/2 in drive full socket set, deep and shallow, metric up to 36 mm.
- Ratcheting wrenches, flare-nut (line) wrenches for brake and fuel lines.
- **Second torque wrench** covering a low range in N·m and lb·in.
- Cordless impact wrench (removal only: see below), cordless ratchet.
- Pry bars, dead-blow hammer, ball-peen hammer, punches and chisels.
- Brake tools: caliper piston tool (wind-back type for rear calipers with integral parking
  brakes, or electronic parking brake service mode via scan tool), bleeder kit, pressure or vacuum
  bleeder.
- Pick set, magnetic pick-up, inspection mirror, borescope camera.
- Fluid extractor, coolant funnel kit (spill-free bleeding), coolant refractometer.
- Battery conductance tester, memory saver, battery charger / maintainer.
- Enhanced scan tool (see tiers).

## Professional kit

Everything above, plus: air or high-torque cordless tools, full metric and SAE in every drive and
length, specialty pullers and presses, oscilloscope with current clamps and pressure transducers,
smoke machine, cooling system and combustion leak testers, compression and leak-down kits, fuel
pressure kit, bidirectional scan tool and OEM software access, **CAT III 1000 V insulated tools
and meter for hybrid and EV work** (see `safety.md`).

## Torque wrenches

| Type | Good for | Accuracy and care |
|---|---|---|
| **Click** (micrometer) | Most work | About ±4 % clockwise when calibrated (ISO 6789 class). **Store at the lowest setting** (not zero below the scale) to relieve the spring. Don't use it to loosen bolts |
| **Beam** | Cheap, no calibration drift | Read straight on; less handy in tight places |
| **Digital / electronic** | Torque plus angle, data logging | Batteries; good for torque-to-yield work |
| **Torque-angle gauge** | The "plus 90°" step on torque-to-yield bolts | Separate tool, or built into digital wrenches |
| **Torque sticks / limiting extensions** with an impact | Fast wheel snugging in tyre shops | **Not a substitute** for a final hand torque with a calibrated wrench |

- **Calibrate** about yearly or every 5,000 cycles in a shop (ISO 6789 is the reference standard),
  and after a drop.
- **Range**: torque wrenches are most accurate between about 20 % and 100 % of their scale. Use a
  small one for small values.
- **Units**: 1 lb·ft = 1.356 N·m; 1 N·m = 0.738 lb·ft; 1 lb·ft = 12 lb·in. Mixing lb·in and lb·ft
  breaks bolts.
- **Clean, dry threads** unless the spec says oiled; lubricant or anti-seize raises the actual
  clamping force for the same torque reading, which can stretch the bolt.
- **Torque-to-yield (TTY) bolts** (head bolts, many main and rod bolts, some suspension and axle
  bolts) are tightened in stages and then by angle so they stretch into their elastic limit.
  **Replace them; don't reuse them** unless the service information explicitly allows it and
  gives a length-check.
- **Impact wrenches** loosen; they tighten only to snug, then torque by hand. An impact wrench
  over-torques wheel studs, warps rotors and stretches studs.
- **Never invent a torque value.** Get it from the service information for that VIN. Generic
  charts are for unspecified hardware only.

## Scan tools by tier

| Tier | Does | For |
|---|---|---|
| **1. Code reader** | Reads and clears generic engine codes, readiness, sometimes freeze frame | Drivers, quick checks |
| **2. Enhanced (OBD plus maker codes)** | Live data, freeze frame, Mode 6, manufacturer codes in engine, transmission, ABS, airbag modules | Serious DIY, light shops |
| **3. Bidirectional** | Commands components (fans, fuel pump, ABS pump for bleeding, EVAP seal test), resets and relearns (throttle, steering angle, battery registration, electronic parking brake, injector coding, DPF regeneration) | Independent shops |
| **4. OEM-level** | The maker's own software through a J2534 pass-thru device or the maker's interface: full diagnostics, **programming and module setup**, security-gateway access | Shops doing modules, keys, ADAS, programming |

- **Bluetooth OBD dongles** with phone apps sit between tiers 1 and 2; some are surprisingly good
  for specific makes. Don't leave cheap ones plugged in: some drain the battery or cause
  communication glitches.
- **Security gateways**: many 2018-on vehicles (Stellantis first, others since) block
  bidirectional and write functions until the tool logs in with a registered account. Budget for
  those subscriptions.
- **J2534 pass-thru** (SAE J2534) lets an independent shop use the maker's software on a PC. US
  and EU rules require makers to offer it; Canada's CASIS agreement provides comparable access.
- **Key programming and immobiliser functions** require proof of ownership and, in North America,
  registration through the NASTF Secure Data Release Model; in the EU, SERMI accreditation is
  being phased in country by country. This skill doesn't help bypass immobilisers or program keys
  without proof of ownership.

## Multimeters and electrical test gear

| Tool | Notes |
|---|---|
| **Digital multimeter (DMM)** | Auto-ranging, high impedance (10 MΩ input, safe on computer circuits), min/max, at least CAT III rating. **CAT III 1000 V or CAT IV** with proper leads for hybrid and EV high-voltage work |
| **Test light** | **LED or low-current logic probe for computer circuits.** An old incandescent test light can damage sensor and module circuits; it is still useful as a load on power and ground circuits (it shows what a DMM misses) |
| **Inductive amp clamp** | Parasitic draw, starter current, fuel pump current, relative compression |
| **Fused jumper leads, back-probe pins** | Never pierce wire insulation (it lets water in); back-probe connectors |
| **Oscilloscope** (2 to 4 channels) | Cam/crank signals, ignition, injectors, CAN bus, pressure transducer work |
| **Battery conductance tester** | Battery health and CCA; many also test starting and charging |
| **Power probe type circuit tester** | Applying power or ground to test a component. Careful: back-feeding a module can destroy it |

## Lifting: jacks, stands, ramps and lifts

**More DIY mechanics are killed by falling cars than by any other job.** The rules are short.

1. **Flat, hard, level surface.** Never on soft ground, gravel slopes or asphalt on a hot day
   without a base plate.
2. **Chock the wheels** that stay on the ground (both sides of a tyre), parking brake on (it
   holds only one axle, usually the rear), automatic in Park, manual in gear.
3. **Lift only at the maker's jacking points** (owner's manual or service information): pinch
   welds with a slotted pad, frame rails, or reinforced pads. Not the oil pan, not the floor pan,
   not suspension arms unless the manual says so.
4. **Put jack stands under a solid point at once**, at the same height on both sides, then lower
   the car onto them. Rock the car firmly before getting under it. Leave the jack lightly in
   contact as a backup.
5. **Never get under a car supported only by a jack** (floor jack, bottle jack or the scissor jack
   from the trunk). Jacks are for lifting, stands are for holding.
6. **Stand ratings are per pair** on most stands; read the label. The rating should cover more than
   the axle you're supporting. Use stands that meet the **ASME PASE** standard (portable
   automotive service equipment) and check recalls (some popular stands have been recalled for
   sudden collapse). Inspect the pawl and ratchet each use; retire bent or rusted ones.
7. **Never use** bricks, concrete blocks (they shatter), wood scraps or wheels on their own as
   supports. A wheel or stacked hardwood cribbing under the frame **as a backup** is fine.
8. **Ramps**: rated for the vehicle, on level ground, wheels chocked, drive up slowly with a
   spotter; ramps can slide on smooth floors.
9. **Low cars**: low-profile jack, or drive onto boards first. Don't improvise.

### Lifts

| Type | Use | Safety |
|---|---|---|
| **Two-post** (symmetric, asymmetric) | Most repair work | Arms on the maker's lift points; adapters for frame trucks; check the **centre of gravity** (pickups and EVs differ). **Raise a few centimetres, shake test, then raise.** Lower onto the locks before working |
| **Four-post** | Storage, alignments, exhaust | Wheels free only with rolling jacks |
| **Scissor (mid-rise, low-rise)** | Tyre shops, small spaces | Limited access underneath |
| **Portable car lifts** | Home garages | Ratings and lock design vary widely |

- Lifts in North America should be **ALI certified** (ANSI/ALI ALCTV) and inspected yearly
  (ANSI/ALI ALOIM); operators should be trained. UK: under LOLER, HSE recommends a thorough examination of
  vehicle lifts by a competent person **every 6 months** (people work beneath them), and jacks,
  engine hoists and similar every 12 months, unless an examination scheme sets other intervals.
  EU: machinery rules and national inspection regimes.
- **Removing heavy components shifts the centre of gravity** (engine, transmission, rear axle,
  EV battery): use tall stands or safety stands under the vehicle first. A car can fall off a
  two-post lift this way.
- **EVs**: lift only at points that avoid the battery pack. The service information marks them.

## Specialty tools and their risks

| Tool | Risk and rule |
|---|---|
| **Coil spring compressor** | A compressed spring stores enough energy to kill. Use a quality clamshell or wall-mounted strut compressor where possible; hook-type compressors must sit opposite each other with full engagement, never on damaged coils, and never with an impact gun on cheap threads. Stand out of the line of the spring. **Buying complete pre-assembled struts (quick struts) avoids it** |
| **Ball-joint press / separators** | Pickle forks tear boots; use a press or puller. Keep fingers out when it lets go |
| **Slide hammer and pullers** | Eye protection; parts let go suddenly |
| **Hydraulic press** | Shield, eye protection, rated adapters; bearings shatter |
| **Engine hoist and stand** | Rated for the load, legs extended on lower boom settings, never leave an engine hanging |
| **Transmission jack** | Strap the transmission on; centre of gravity |
| **Torch (oxy-acetylene, induction heater)** | Fire extinguisher, no fuel or brake cleaner nearby, induction heaters are safer around fuel lines |
| **Line wrenches, tube flaring tools** | Use the right flare (double flare or ISO bubble flare) for brake lines; wrong flares leak |

## Service information sources

| Source | What it gives |
|---|---|
| **Owner's manual** | Fluids, capacities, maintenance schedule, jacking points, fuse charts, jump-start procedure |
| **OEM service information sites** | The maker's full repair manual, wiring diagrams, TSBs, procedures, torque specs, programming. Short-term subscriptions (a day, a week, a month) are sold to independents and owners |
| **Right to repair access** | **US**: 2014 national memorandum of understanding following Massachusetts' law (2012, telematics data extended by a 2020 ballot measure); OEM sites list prices. **Canada**: the voluntary **CASIS** agreement (from 2010) for OEM repair information to independents; the Copyright Act amendment **Bill C-244 (Royal Assent 7 November 2024)** allows getting around digital locks solely for diagnosis, maintenance and repair. **EU**: Regulation (EU) 2018/858 requires makers to give independents standardized access to repair and maintenance information; security-related information through SERMI. **UK**: retained version of the same framework, managed under UK type approval |
| **Professional databases** | Subscription repair databases with OEM procedures, wiring diagrams, labour times and TSBs, and shop-management integrations. Most independent shops use one or two |
| **TSB and recall lookup** | NHTSA (US, free, includes many TSB documents), Transport Canada Motor Vehicle Safety Recalls Database, DVSA vehicle recalls (UK), maker owner portals |
| **Technical forums and training videos** | Good for real-world patterns; verify against service information before acting |

Never guess a torque value, fluid spec or procedure for safety items (brakes, steering, suspension,
airbags, wheels). If the information isn't available, say so and look it up.

## Shop equipment for a business

| Category | Typical gear |
|---|---|
| Lifting | Two-post lifts (one per bay), a four-post or alignment lift, tall safety stands, transmission jack |
| Tyres and wheels | Tyre changer (with run-flat and low-profile capability), road-force or standard balancer, TPMS tool, torque wrenches for wheels |
| Alignment | Computerized alignment system; ADAS calibration targets or a partner for calibration (see `adas-safety-systems.md`) |
| Diagnostics | Bidirectional scan tool(s), OEM subscriptions and a J2534 device, oscilloscope, smoke machine, battery and charging analyzer |
| A/C | Recovery/recycle/recharge machines: **separate machines for R-134a and R-1234yf**, refrigerant identifier, leak detector; certified technicians (US EPA Section 609; Canada provincial ODS/halocarbon certification; UK/EU F-gas mobile A/C training) |
| Fluids | Oil dispensing reels, used-oil and coolant collection, waste fluid storage with spill containment |
| Air | Compressor sized for the tools, dryer, piping, regulated outlets |
| Safety | Eyewash station, first aid, Class ABC fire extinguishers (Class D or maker-specified response planning if you service EVs), spill kits, ventilation and **exhaust extraction hoses** |
| EV and hybrid | Insulated tool set (1000 V), Class 0 rubber gloves with leather protectors and a glove tester, rescue hook, warning signs and barriers, high-voltage-rated meter, battery lift table |
| Software | Shop management (estimates, invoices, parts ordering, vehicle history), labour-time guide |

Insurance, licensing, environmental permits and staff training: see `shop-business.md`.

Related: `safety.md`, `diagnosis.md`, `obd-codes.md`, `coding-ecu.md`, `shop-business.md`.
