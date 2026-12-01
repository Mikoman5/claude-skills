# Airframes and structures: materials, repairs, corrosion, NDT, weight and balance

Last checked: December 2026. How aircraft structures are built and repaired: metals and composites,
sheet metal and fasteners, corrosion, structural repair manual (SRM) repairs, damage assessment,
non-destructive testing (NDT), weight and balance after changes, and the tools of the hangar. This is
general trade knowledge for learning and for thinking through a problem. **The aircraft's SRM,
maintenance manual and approved data always govern; a repair outside them needs engineering approval,
and only the right licence holder may sign for it.**

For who may sign structural work, see `aircraft-maintenance.md`. For reading damage photos, see
`documents-photos.md`. For design and certification of structures, see `aerospace-engineering.md`.

## How an airframe carries load

- **Semi-monocoque** is the usual metal design: thin skin carries shear and some tension, stiffened by
  **stringers** (long), **frames** or **formers** (around the fuselage), **bulkheads**, and in wings
  **spars** (main load path for bending), **ribs** and stringers.
- **Primary structure** carries flight, ground or pressurisation loads and its failure would endanger
  the aircraft. **Secondary structure** (fairings, some doors and panels) doesn't. The distinction
  drives repair classification and inspection.
- **Damage tolerance and fail-safe** (large aircraft): structure is designed so cracks are found by
  scheduled inspection before they become critical. The **Airworthiness Limitations Section (ALS)**
  lists mandatory structural inspections and life limits; it's mandatory everywhere.
- **Pressurised fuselages** cycle with every flight. Cracks start at fastener holes, cut-outs and
  door corners. Lap joints, especially on older aircraft, are watched closely.
- **Fatigue** on light aircraft: wing spar and attach fitting ADs on several older light types came
  from fatigue in training and utility use. High-cycle operations (flight training, pipeline patrol,
  aerial work) age structure faster than hours suggest.

## Materials

| Material | Where used | Notes |
|---|---|---|
| **2024-T3** aluminium | Fuselage skins, wing lower skins (fatigue-critical) | Strong, good fatigue resistance, poor corrosion resistance unless clad (Alclad) |
| **7075-T6**, 7050, 7150 | Wing upper skins, spars, fittings (compression and high strength) | Stronger, more notch-sensitive, prone to exfoliation and stress corrosion in some tempers |
| **6061-T6** | Fittings, tubing, some light aircraft | Weldable, moderate strength |
| Aluminium-lithium alloys | Modern airliners | Lighter, needs specific repair data |
| **4130 steel** (chrome-moly) | Tube fuselages (fabric aircraft), engine mounts, landing gear | Weldable, rusts; internal corrosion in tubes |
| Stainless and high-strength steels | Fittings, gear, fasteners | Hydrogen embrittlement risk in plating and cleaning |
| **Titanium** | Hot areas, fittings, fasteners, firewalls | Strong, light, corrosion resistant; hard to machine |
| **Carbon fibre reinforced plastic (CFRP)** | Modern airliner wings and fuselages, control surfaces, many light aircraft | Strong and light; damage can be hidden below an intact surface |
| **Glass fibre**, aramid (Kevlar) | Fairings, radomes, light aircraft, interiors | Radomes need repairs that preserve radar transparency |
| **Honeycomb sandwich** (aluminium, Nomex) | Floors, control surfaces, panels | Water ingress, disbond |
| **Wood** (spruce, birch plywood) and **fabric** (polyester, older cotton) | Vintage and some light aircraft | Glue joint failures, rot; fabric strength testing |

**Heat treatment codes:** -T3, -T4, -T6 and so on describe the temper. Don't substitute a different
alloy or temper unless the SRM allows it; the IPC and SRM list acceptable alternatives.

## Sheet metal and fasteners

### Rivets

| Code letter (AN/MS) | Alloy | Head marking | Note |
|---|---|---|---|
| A | 1100 | Plain | Soft, non-structural |
| AD | 2117-T4 | Dimple | Most common, driven as received |
| D | 2017-T4 | Raised dot | Heat-treat before use ("icebox" handling) |
| DD | 2024-T4 | Two raised dashes | Icebox rivet: refrigerate after solution treatment, drive soon after |
| B | 5056 | Raised cross | For magnesium structure |

Common head shapes: MS20470 universal head, MS20426 100° countersunk. **Blind rivets** (Cherry-type,
Hi-Lok and Hi-Lite pin-and-collar fasteners, lockbolts) are used where the back side can't be
reached, only where the data permits.

**Rules of thumb from FAA AC 43.13-1B** (acceptable methods for minor repairs where no manufacturer
data exists; always use the SRM first):
- **Edge distance:** at least 2 rivet diameters (2D), often 2.5D for countersunk rivets.
- **Pitch** (spacing in a row): typically 3D minimum, commonly 4D to 6D.
- **Shop head** after driving: about 1.5D wide and 0.5D high.
- **Countersinking** vs **dimpling**: countersink only if the skin is thicker than the rivet head
  depth; otherwise dimple, or the skin is weakened (knife edge).
- **Patch repairs:** the replacement material is at least as strong as the original, usually one gauge
  thicker; the number of rivets each side of the damage is calculated from the shear and bearing
  strength. Stop-drill crack tips (often 3/32 in, 2.4 mm) only as a temporary measure where the data
  allows.

### Bolts, nuts and torque

- AN, MS and NAS hardware. Bolt grip length must suit the stack so threads don't bear in the hole.
- **Torque:** use the AMM value; AC 43.13-1B tables apply only when no value is given. Account for
  self-locking nut drag (add the measured running torque). Lubricated vs dry values differ.
- **Safety:** safety wire (double-twist, pulling in the tightening direction), cotter pins, self-locking
  nuts (not reused beyond the manufacturer's limits, never on rotating parts unless approved).
- **Torque stripes** (witness marks) after torquing make loosening visible at walkaround.

## Corrosion

| Type | What it looks like | Common places |
|---|---|---|
| **General surface** | Dulling, white powder on aluminium, rust on steel | Anywhere paint is damaged |
| **Pitting** | Small deep holes, often under white deposits | Unclad aluminium, magnesium wheels |
| **Intergranular** | Along grain boundaries, may not show at the surface | Heat-affected or improperly heat-treated parts |
| **Exfoliation** | Layers lifting like pages of a book, bulging around fasteners | 7075 extrusions and skins at fastener rows |
| **Filiform** | Thread-like worms under paint | Under polyurethane paint in humid climates |
| **Galvanic** (dissimilar metal) | Corrosion where two metals touch with moisture | Steel fasteners in aluminium, carbon fibre against aluminium |
| **Crevice and poultice** | Under sealant, tape, insulation blankets | Lap joints, floor beams under galleys and toilets |
| **Stress corrosion cracking** | Cracks with little visible corrosion | Highly stressed fittings, forgings |
| **Fretting** | Dark powder (aluminium) or red (steel) from small rubbing movement | Joints, splices, under clamps |
| **Microbial** | Black or brown sludge, pitting in tank bottoms | Jet fuel tanks with water |

**Hot spots:** battery boxes, lavatories and galleys, bilge areas under the floor, wheel wells, cargo
holds, exhaust trails, seaplane and coastal aircraft, wing-to-fuselage fairings, control surface
hinges, anywhere water is trapped (blocked drain holes).

**Treatment, in order:** clean and inspect; remove all corrosion (mechanically or chemically, with
the method and abrasive the data allows: no steel wool or carbon steel brushes on aluminium);
measure remaining thickness and compare with SRM **allowable damage limits** (blend-out limits);
repair if beyond limits; apply conversion coating, primer and paint; restore sealants and drains;
record it. Large aircraft programs classify findings as **Level 1, 2 or 3** under the corrosion
prevention and control program (CPCP); Level 2 or 3 findings drive program changes and reports.

## Composites

- **Damage types:** impact (barely visible impact damage, BVID, can hide serious delamination),
  delamination, disbond between skin and core, water ingress in honeycomb, lightning strike burns,
  heat damage, erosion on leading edges and radomes.
- **Inspection:** visual, **tap test** (a coin or tap hammer: a dull sound means disbond or
  delamination), ultrasonic, thermography, moisture meters.
- **Repairs:** the SRM specifies materials (fibre, weave, resin system, by specification), ply
  orientation, **scarf** or **step** taper (ratios set by the SRM), cure cycle (temperature, vacuum,
  time), and often a hot bonder with thermocouples. Wet layup vs prepreg depends on the data.
- **Shelf life and storage:** prepregs and adhesives have out-time and freezer storage limits; log them.
- **Health:** resins, sanding dust and solvents need ventilation, respirators and gloves.
- Composite repair is a specialist skill: training and the exact materials matter more than with
  metal, because a bad bond can look perfect.

## Damage assessment and repair classification

1. **Find and measure the damage:** length, depth, location relative to structure (stringer, frame,
   fastener rows), material and thickness (from drawings or measurement), and any hidden damage
   behind it.
2. **Check the SRM:** is it within **allowable damage** (no repair, maybe blend and protect)? Within a
   **standard repair** (follow the SRM figure exactly)? **Beyond SRM** limits?
3. **Beyond SRM** needs engineering approval: in Canada a design approval from TC or a delegate (a
   Design Approval Representative or a Design Approval Organization), in the US an FAA-approved repair
   (manufacturer, DER, ODA or field approval), in the UK and EU an approval from the type certificate
   holder or an approved design organisation (Part 21 Subpart M repairs), or the authority.
4. **Classify** as major or minor per the rule: CAR 571 and Standard 571 Appendix A (Canada), 14 CFR
   Part 1 and Part 43 Appendix A (US), Part 21 Subpart M (UK, EU). Major repairs need approved data
   and the right paperwork (Form 337 in the US).
5. **Damage tolerance** repairs on large aircraft carry new inspection requirements; enter them in the
   maintenance program.

**Hard landings, bird strikes, lightning strikes, overweight landings, severe turbulence:** follow the
AMM conditional inspection (in Canada, Standard 625 Appendix G gives the abnormal occurrence
inspections). These are mandatory when the event happens, not optional extras.

## Non-destructive testing (NDT)

| Method | Finds | Limits |
|---|---|---|
| **Visual** (with magnifier, borescope) | Most defects, first step always | Surface only; depends on light, access and training |
| **Liquid penetrant (PT)** | Surface-breaking cracks in non-porous materials | Surface must be clean; doesn't find subsurface flaws; remove paint |
| **Magnetic particle (MT)** | Surface and near-surface cracks in ferromagnetic steels | Steel only; demagnetise afterwards |
| **Eddy current (ET)** | Surface and near-surface cracks, cracks around fastener holes (bolt-hole probes), corrosion thinning, conductivity (heat damage, temper) | Conductive materials; needs reference standards |
| **Ultrasonic (UT)** | Internal flaws, thickness, delamination and disbond in composites | Couplant, skilled interpretation; phased array speeds large areas |
| **Radiography (RT)**, X-ray and gamma | Internal defects, water in honeycomb, foreign objects | Radiation safety, licensing |
| **Thermography, shearography** | Composite disbond, water | Specialist equipment |

NDT on aircraft is done to the manufacturer's **NDT manual** procedure (often referenced in an AD or
SB, with probe, frequency and reference standard specified). Inspectors are certified at Level 1, 2
or 3 to **NAS 410** or **EN 4179** under the employer's written practice; see `maintenance-licences.md`.

## Weight and balance after changes

Any change to installed equipment, repair with significant material, paint or interior changes the
**empty weight** and **empty centre of gravity (CG)**.

- **Calculation:** new empty weight = old weight plus added items minus removed items. New moment =
  sum of each weight times its arm (distance from the datum). New CG = total moment divided by total
  weight. Use the aircraft's datum and units (inches or millimetres; pounds or kilograms) from the
  type certificate data sheet and weight and balance report.
- **Reweighing:** required by the maintenance program or after major changes when calculation is
  unreliable; Canada's Standard 625 Appendix C requires large aircraft to be reweighed every 5 years
  unless an approved fleet empty weight program applies. Weigh on calibrated scales, level per the
  manual, with fuel drained to unusable and oil per the manual.
- **Records:** an amended weight and balance report and an updated **equipment list**, kept with the
  aircraft records and reflected in the pilot's loading data. In the US the change is recorded with
  the maintenance entry (and on Form 337 for major alterations).
- The skill's script `scripts/aviation_calc.py` has a weight and balance calculator for checking the
  arithmetic.

**Example:** empty weight 1,650 lb, arm 39.0 in (moment 64,350 lb-in). Remove a 12 lb radio at arm
15.0 in (moment 180) and install a 7 lb unit at the same arm (105). New weight 1,645 lb; new moment
64,275; new CG 64,275 / 1,645 = 39.07 in. Small, but it must still be recorded.

## Hangar tools and practice

- **Calibrated tools:** torque wrenches, pressure gauges, crimp tools for wiring, NDT equipment,
  scales. Each has a calibration label and record; an expired calibration makes the work suspect.
- **Rivet guns and bucking bars**, drill motors with stops and countersink cages, cleco fasteners,
  hole finders, deburring tools, shear and brake, English wheel for curved panels.
- **Drill sizes:** rivet holes are drilled slightly over the rivet diameter (for example a No. 30
  drill for a 1/8 in rivet, No. 40 for 3/32 in). Check the SRM for the exact size.
- **Jacking and shoring:** follow the AMM jacking procedure and weight limits; shore the structure
  before removing major parts so the fuselage doesn't sag or twist.
- **FOD control:** count tools, shadow boards, check before closing panels. A lost tool is a stop-work
  event until found.
- **Sealants:** two-part polysulfide (fuel tanks, pressure seals), with application and cure times;
  fuel tank entry needs gas-freeing, an atmospheric test and a confined-space permit.
- **Human factors:** the "dirty dozen" (lack of communication, complacency, lack of knowledge,
  distraction, lack of teamwork, fatigue, lack of resources, pressure, lack of assertiveness, stress,
  lack of awareness, norms) shows up in every maintenance error investigation.

## For owners and students

- Ask the shop to show you corrosion and damage before repair; a photo with a scale and location
  reference belongs in your records.
- A seaplane, coastal or crop-spraying aircraft needs corrosion inspections more often than the
  minimum program suggests.
- Buying an older aircraft: check spar and attach fitting ADs, corrosion history and any major repairs
  (Form 337s, Canadian repair records) before price talks (`aircraft-ownership.md`).
- Students: learn to read an SRM figure and a structural drawing; it's the core of every structures
  exam and job.

Related files: `aircraft-maintenance.md`, `maintenance-licences.md`, `aerospace-engineering.md`,
`documents-photos.md`, `aerodynamics-performance.md`.
