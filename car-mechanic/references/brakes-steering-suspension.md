# Brakes, steering, suspension, alignment, wheels and tyres

Last checked: December 2026. How to inspect, diagnose and repair brakes, steering and suspension on
cars and light trucks, plus alignment, wheels and tyres and the tyre laws in Canada, the US, the UK
and the EU (with Quebec detail). Specs below are typical ranges. Minimum thicknesses, runout limits,
torque values and fluid types come from the service information for that VIN and from what's
stamped on the part.

## Safety first

- **Never work under a car held only by a jack.** Use rated axle stands on solid ground at the
  maker's lift points, wheels chocked, and give the car a shove before you go under. On a lift, use
  the lift points in the service information; EVs have specific points to avoid the battery pack.
- **Brake dust:** don't blow it off with compressed air. Use brake cleaner or a wet method and a
  disposable cloth. **Old vehicles and some aftermarket friction parts can contain asbestos.**
  Treat unknown old pads and shoes as asbestos: wet them, wear a P100 / FFP3 respirator, bag the
  waste.
- **Brake cleaner** is flammable and some types are chlorinated. Chlorinated cleaner near welding
  or heat can form phosgene gas. Keep it away from flames, hot exhausts and welding.
- **Brake fluid** strips paint and is toxic. Glycol fluids absorb water.
- **Coil springs under load can kill.** Use a proper strut spring compressor with both jaws seated,
  or replace the complete strut assembly. Never unbolt a strut top nut with the spring loaded.
  Torsion bars and leaf springs store energy too.
- **Electronic parking brakes and brake-by-wire** can move pistons on their own. Put the system in
  service mode with a scan tool before touching the caliper (below).
- **Air suspension:** depressurise per the procedure before removing a strut or line; some systems
  need the suspension locked in jack or service mode before lifting.

## Brakes

### Pads and shoes

| Item | Typical guidance |
|---|---|
| Pad lining replace point | Many shops replace at about **3 mm (1/8 in)**; the legal and OEM minimums are often lower (commonly 1.5 to 2 mm). Check the service information |
| Wear indicators | Squealing metal tab, electronic sensor (often replaced with the pads), or visual groove |
| Uneven wear | Inner pad worn more: sticking caliper piston or seized slides. Tapered wear: slides or caliper mounting |
| Drum shoes | Check lining, wheel cylinder leaks, adjuster operation; replace hardware springs |

Replace pads in axle sets. **Bed in** new pads and rotors with the maker's procedure (a series of
moderate stops without coming to a full stop, then cool-down) to lay down a transfer layer.

### Rotors (discs)

- **Minimum thickness** is cast or stamped on the rotor (often "MIN TH" in mm). Measure with a
  micrometer at several points. Below minimum: replace, never machine below it.
- **Lateral runout:** measure with a dial indicator on the hub-mounted rotor with lug nuts torqued.
  Typical limits are tight, around **0.05 mm (0.002 in)** or less; check the spec.
- **Thickness variation (DTV)** of a few hundredths of a millimetre (thousandths of an inch) causes
  **pedal pulsation**. Runout creates DTV over time because the pad brushes one spot.
- **Common causes of pulsation:** rust and dirt on the hub face, uneven lug nut torque (impact guns),
  pad material deposits, or a rotor that sat rusting (common on EVs and hybrids). Clean the hub to
  bare metal, torque in a star pattern to spec.
- **On-car lathes** correct runout in the hub too; some makers require them for warranty pulsation
  repairs.

### Calipers, slides and hoses

- **Slides:** clean, check boots, lubricate with the high-temperature brake grease the maker
  specifies (often silicone-based for rubber parts). A seized slide pin causes uneven wear, pull and
  heat.
- **Calipers:** check for piston seal leaks, torn dust boots and stuck pistons. Rebuild or replace
  in pairs if corroded.
- **Hoses:** look for cracks, bulges when the pedal is pressed, and internal collapse (a wheel
  that drags after release can be a hose acting as a one-way valve).
- **Lines:** steel lines rust badly in salt regions. Replace with the correct material (coated
  steel, copper-nickel), proper double flare or ISO bubble flare as the original, and never use
  compression fittings on brake lines.

### Fluid and bleeding

| Fluid | Base | Notes |
|---|---|---|
| DOT 3, DOT 4, DOT 5.1 | Glycol | Absorb water; dry boiling point falls with age. Many makers say replace every **2 to 3 years**; check the schedule |
| DOT 5 | Silicone | Not compatible with glycol systems or most ABS units. Never mix |
| LHM / mineral oil | Mineral | Some older Citroen and a few others. Not interchangeable |

- Use the fluid printed on the reservoir cap. Test with a boiling-point tester or copper content
  strips; moisture pens are a rough guide only.
- **Bleeding sequence:** often farthest wheel first, but many ABS and diagonal-split systems have
  their own order. Follow the service information.
- **ABS units:** if air got into the hydraulic unit (pump or valves replaced, reservoir run dry),
  many cars need an **automated bleed** run from a scan tool that cycles the valves and pump.
- **Pressure bleeders** must be set to the maker's pressure, commonly around 1 bar (15 psi) or as
  specified. Don't push the pedal to the floor on an old master cylinder; it can damage the seals.

### Electronic parking brake (EPB)

- **Put the system in service (maintenance) mode** with a scan tool or the maker's manual
  procedure before replacing rear pads. This retracts the motor-driven piston.
- Never force back the piston on an EPB caliper by hand without retracting it; you'll strip the
  motor gears.
- After the job, exit service mode and run any calibration or **pad thickness relearn** required.

### Brake-by-wire and regenerative systems

- Many hybrids, EVs and newer cars use an electronic booster or a fully electronic brake system
  that **can build pressure on its own** when a door opens, the car wakes up or the key is near.
- Disable it per the service information before working (often battery disconnect, service mode,
  or a specific fuse). Otherwise pistons can clamp on fingers or push pads out.
- Bleeding often needs the scan tool procedure. Hybrids and EVs use regenerative braking, so pads
  last longer but **rotors rust and calipers seize** from little use. See `ev-hybrid.md`.

### Brake symptoms

| Symptom | Common causes |
|---|---|
| Squeal | Wear indicator, glazed pads, missing shims or anti-noise grease, rust lip on rotor |
| Grinding | Pads worn to the backing plate; stone in the shield |
| Pulsation | Thickness variation, runout, hub rust, uneven torque |
| Pull to one side | Sticking caliper or slide, collapsed hose, contaminated pad, or tyres and alignment |
| Soft or sinking pedal | Air, a leak, a failed master cylinder (internal bypass), boiling fluid |
| Hard pedal | Booster vacuum leak, failed electric booster, check valve |
| Dragging, hot wheel | Seized piston or slide, hose restriction, parking brake not releasing |

**Brake warning light with low fluid:** check for leaks before topping up. Worn pads lower the level
normally.

## Steering

| Part | Checks |
|---|---|
| **Rack and pinion** | Leaks (hydraulic), boot tears, play at the inner tie rod, mounting bushes |
| **Hydraulic power steering** | Fluid type (ATF or a specific PSF), pump whine, belt, hose leaks |
| **Electric power steering (EPS)** | Codes, steering angle sensor calibration, torque sensor; low battery voltage can reduce assist. Some need initialisation after battery or column work |
| **Tie rods** | Inner and outer: check for play by hand with the wheel off the ground, at 3 and 9 o'clock |
| **Steering column and intermediate shaft** | Clunk or knock felt in the wheel at low speed (a known issue on some models with worn intermediate shafts) |

**Play check:** with the engine running (for power steering) and wheels straight on the ground,
rock the wheel gently and watch the road wheel. Free play at the rim beyond the spec (often only a
few cm or about 1 in on modern racks) needs investigation. After any steering repair, an alignment
and often a **steering angle sensor reset** are needed, and ADAS may need calibration (see
`adas-safety-systems.md`).

## Suspension

| Part | What it does | Signs it's worn |
|---|---|---|
| Struts and shocks | Control bounce | Leaking oil, bouncing more than once after a push, nose dive, cupped tyres, poor wet grip |
| Springs | Carry the weight | Low ride height, broken coil (common in salt areas, often at the bottom coil), clunk |
| Control arms and bushings | Locate the wheel | Cracked or torn rubber, clunk over bumps, wandering, uneven tyre wear |
| Ball joints | Pivot for the knuckle | Play when you lever the wheel top and bottom; torn boot; clunk. **A separated ball joint drops the wheel; treat play as urgent** |
| Sway bar (anti-roll bar) links and bushes | Reduce body roll | Rattle or knock over small bumps |
| Wheel bearings | Support the hub | Hum or growl that changes with speed and when weaving; play at 12 and 6 o'clock |
| Air suspension | Self-levelling | Car sits low overnight, compressor runs often, codes |

**Inspection method:** raise the car with the suspension loaded where the procedure says (some ball
joints must be checked with the weight on the joint), use a pry bar gently, and have someone turn
the wheel while you watch. Look at tyre wear patterns: they tell you what's happening.

**Bushings:** tighten rubber-bushed arm bolts with the suspension at normal ride height (car on
the ground or the hub supported), or the bushing is pre-twisted and fails early.

## Wheel alignment in plain words

| Angle | What it is | Effect when wrong |
|---|---|---|
| **Toe** | Whether the fronts of the tyres point in or out, seen from above | The biggest cause of tyre wear (feathered edges); off-centre steering wheel |
| **Camber** | Tilt of the wheel in or out at the top, seen from the front | Wear on one shoulder; pull toward the side with more positive camber |
| **Caster** | Tilt of the steering axis forward or back, seen from the side | Straight-line stability and self-centring; pull toward the side with less positive caster |
| **Thrust angle** | Where the rear axle points | Car "crabs", steering wheel off-centre |

- Check and correct ride height, tyre pressures and worn parts **before** aligning. An alignment on
  worn parts won't hold.
- Many cars only adjust toe from the factory; camber kits or offset bushings exist for others.
- **After an alignment, ADAS cameras and radar may need calibration** (steering angle, thrust
  angle and ride height all affect them). See `adas-safety-systems.md`.

## Wheels and tyres

### Reading a tyre

Example: **225/45R17 94W**

| Part | Meaning |
|---|---|
| 225 | Width in mm |
| 45 | Sidewall height as a percentage of width (aspect ratio) |
| R | Radial |
| 17 | Rim diameter in inches |
| 94 | **Load index**: 94 = 670 kg (1,477 lb) per tyre |
| W | **Speed rating**: W = 270 km/h (168 mph) |

Common speed ratings: **Q** 160 km/h (99 mph), **S** 180 (112), **T** 190 (118), **H** 210 (130),
**V** 240 (149), **W** 270 (168), **Y** 300 (186). Fit at least the load index and speed rating on
the placard (door jamb). Light truck tyres (**LT**) and extra load (**XL**, reinforced) have
different load and pressure tables.

- **DOT code (US and Canada) and date:** the last four digits are week and year of manufacture
  (**2423** = week 24 of 2023). Tyres made before 2000 use three digits.
- **E-mark** (an E in a circle with a number) shows UN ECE approval, required in the UK and EU.
- **Pressure:** use the placard pressure for that car, cold, not the maximum on the sidewall.

### Tread depth: legal minimums

| Where | Legal minimum | Notes |
|---|---|---|
| **US** | Commonly **2/32 in (1.6 mm)** under state law | Varies by state; trucks have higher front tyre limits under federal rules. Wear bars across the tread sit at 2/32 in |
| **Canada** | Set by each province. **Quebec 1.6 mm** (2/32 in); **Ontario** about **1.5 mm** for passenger vehicles; others similar | Quebec recommends at least **4.8 mm (6/32 in)** for winter. **British Columbia** requires at least **3.5 mm** on tyres used as winter tyres on signed highways (1 October to 31 March, some routes to 30 April) |
| **UK** | **1.6 mm** across the central three-quarters of the tread, all the way round | Fine up to **£2,500 and 3 penalty points per tyre** |
| **EU** | **1.6 mm** baseline | Some countries require more for winter: **Austria 4 mm** on winter tyres (radial, cars and vans). Germany's legal minimum is 1.6 mm, with 4 mm widely recommended for winter |

**Practical replacement:** grip in rain falls sharply below about 3 mm (4/32 in); in snow, below
about 4 to 5 mm (5 to 6/32 in).

### Quebec winter tyre law

- **From 1 December to 15 March inclusive,** motor vehicles registered in Quebec (other than heavy
  vehicles, tool vehicles and farm machinery) must have **winter tyres on all four wheels**. Rental
  cars and taxis are included.
- **Only tyres with the three-peak mountain snowflake pictogram** (or studded tyres) count. M+S
  alone does not qualify in Quebec.
- **Fine: $200 to $300.** The SAAQ recommends fitting before 1 December and keeping them a few weeks
  after 15 March.
- Studded tyres have their own allowed period; check the SAAQ.

Elsewhere in Canada, winter tyres are mostly recommended (and rewarded with insurance discounts in
Ontario), with BC requiring them on signed highways. In the EU, Germany, Austria and several other
countries have winter-condition or seasonal rules; the UK has no winter tyre law.

### TPMS

- **Direct TPMS** has a sensor in each wheel (battery life commonly 5 to 10 years). **Indirect**
  uses ABS wheel speed and needs a reset after inflation or tyre changes.
- Required on new cars in the **US** (FMVSS 138, fully phased in from the 2008 model year) and the
  **EU** (all new cars registered from 1 November 2014). Most cars sold in Canada and the UK have it.
- After a sensor or wheel change, many cars need a **relearn** (automatic, stationary with a TPMS
  tool, or through the OBD port). Replace valve cores and seals with each tyre change.
- **US:** a repair business may not knowingly disable a working TPMS. Fix it.

### Wheel torque and retorque

- **Torque lug nuts or bolts to the vehicle's spec** with a torque wrench, in a **star (criss-cross)
  pattern**, in two stages. Typical passenger car values are roughly **80 to 140 N·m (60 to 100
  lb·ft)**; trucks are higher. The exact figure comes from the service information.
- **Impact guns** cause warped-feeling rotors and stretched studs. Use torque sticks only as a
  first stage, then finish with a wrench.
- **Retorque after 50 to 100 km (30 to 60 miles)** is common advice, especially for alloy wheels
  and after a hub or rotor change.
- Clean hub and wheel mating faces. Don't lubricate threads unless the maker says to; it changes
  the clamp load.
- Match nut seat type (conical, ball, flat) to the wheel. Aftermarket wheels often need different
  nuts and **hub-centric rings**.

### Run-flats and tyre age

- **Run-flat tyres** carry the car a limited distance after a puncture, commonly about **80 km at
  80 km/h (50 miles at 50 mph)**; check the tyre maker. Many makers advise not repairing a
  run-flat that's been driven flat. Cars with run-flats usually have no spare.
- **Tyre age:** rubber ages even unused. Many tyre and vehicle makers advise inspecting annually
  from about **5 years** and replacing at about **10 years** from the date code at the latest,
  whatever the tread. Look for sidewall cracking. No general age limit applies to cars in the US,
  Canada or the EU. The **UK bans tyres over 10 years old** on the front axles of heavy goods
  vehicles, buses and coaches (and single wheels on minibuses) since 2021; it doesn't apply to cars.
- **Repairs:** a puncture in the tread area can be repaired from the inside with a plug-patch
  combination. Sidewall and shoulder damage can't. Follow the tyre industry repair limits.
