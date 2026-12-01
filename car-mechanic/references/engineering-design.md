# Engineering and design: how cars work as engineered systems

Last checked: December 2026. The engineering behind cars, for people designing, modifying or just
understanding them: engine output and efficiency, power and torque maths, gearing, vehicle
dynamics, aerodynamics, structures and materials, crash standards, EV design, NVH and how a car is
developed. It gives working formulas and typical ranges. **Real design work on anything that goes
on a public road needs the data for that vehicle and, for safety-critical structures, a qualified
engineer.** Numbers here are typical, never a spec for a particular model.

## Units and conversions you'll use constantly

| Quantity | Conversion |
|---|---|
| Power | 1 hp (mechanical, SAE) = **0.7457 kW**; 1 kW = 1.341 hp; 1 PS (metric hp, DIN/European) = 0.7355 kW = 0.986 hp |
| Torque | 1 lb·ft = **1.356 N·m**; 1 N·m = 0.7376 lb·ft |
| Pressure | 1 bar = 100 kPa = **14.50 psi**; 1 psi = 6.895 kPa |
| Speed | 1 mph = 1.609 km/h; 1 m/s = 3.6 km/h = 2.237 mph |
| Mass and force | 1 kg = 2.205 lb; weight (N) = mass (kg) × 9.81 |
| Displacement | 1 L = 61.02 in³ (cubic inches) |
| Energy | 1 kWh = 3.6 MJ; US gallon of gasoline holds about 33.7 kWh (the EPA MPGe figure) |

## Power and torque

**Torque** is the twisting force at the crank. **Power** is how fast that work gets done: torque
times rotational speed.

| Units | Formula |
|---|---|
| Imperial | **hp = torque (lb·ft) × rpm / 5252** |
| Metric | **kW = torque (N·m) × rpm / 9549** |

- On any dyno chart plotted in hp and lb·ft on the same scale, the two curves **cross at 5252
  rpm**. If they don't, the scales differ or the chart is wrong. In kW and N·m they cross at 9549
  rpm.
- Peak power sits above peak torque because rpm keeps climbing while torque falls off slowly.
- **What you feel** when accelerating is wheel torque: engine torque × gear ratio × final drive ×
  driveline efficiency, divided by tyre radius. Gearing multiplies torque; it can't create power.
- For acceleration, what matters is **power available across the rev range you'll use**, divided
  by mass. A broad torque curve beats a high peak number for a road car.
- Power-to-weight: kW per tonne or hp per ton. A family car is roughly 60 to 100 kW/t (80 to 135
  hp per metric tonne); a serious sports car 200 kW/t and up.

## Engine output and efficiency in plain terms

### BMEP: comparing engines fairly

**Brake mean effective pressure** is the average cylinder pressure that would produce the measured
torque. It strips out engine size, so a 1.5 L and a 6.2 L engine can be compared.

| Four-stroke engine | Formula |
|---|---|
| Metric | **BMEP (bar) = 0.1257 × torque (N·m) / displacement (L)** |
| Imperial | **BMEP (psi) = 150.8 × torque (lb·ft) / displacement (in³)** |

Example: 2.0 L making 200 N·m (148 lb·ft) peak torque = about 12.6 bar (182 psi).

| Engine type | Typical BMEP at peak torque |
|---|---|
| Naturally aspirated gasoline, road car | about 11 to 13.5 bar (160 to 195 psi) |
| Naturally aspirated race engine | 14 to 16 bar (200 to 230 psi) |
| Modern turbocharged gasoline (direct injection) | about 18 to 25 bar (260 to 360 psi) |
| Modern turbo diesel, light duty | about 20 to 30 bar (290 to 435 psi) |

A claimed figure far above these for the engine type is either a highly developed race engine or a
claim to check.

### Volumetric efficiency (VE)

How much air the engine actually breathes, compared with its swept volume at intake conditions.
- Typical road NA engines: 80 to 95 percent, peaking near peak torque.
- Well-tuned NA engines can pass 100 percent in a narrow band thanks to intake and exhaust
  resonance (tuned runners, cam timing).
- Turbos and superchargers push the effective figure well past 100 percent by raising intake
  pressure.
- VE limits come from valve size and lift, port flow, cam timing, intake restriction and exhaust
  back pressure.

### Compression ratio and knock

- **Compression ratio** = (swept volume + clearance volume) / clearance volume. Higher ratios give
  better thermal efficiency and more torque, up to the knock limit.
- **Typical ranges:** NA gasoline 10:1 to 13.5:1 (some direct-injection engines higher); turbo
  gasoline about 8.5:1 to 10.5:1; diesel about 15:1 to 18:1 on modern engines, higher on older
  indirect-injection designs.
- **Knock (detonation)** is end-gas auto-igniting after the spark, causing a pressure spike that
  hammers pistons, ring lands and head gaskets. Pre-ignition (fuel lighting before the spark,
  including low-speed pre-ignition in small turbo DI engines) is a separate and more violent event.
- **What pushes an engine toward knock:** higher compression or boost, more ignition advance,
  hotter intake air, lean mixtures, carbon deposits, high coolant temperature, low-octane fuel.
- **Octane labels differ:** North American pumps show **AKI = (RON + MON) / 2**; Europe and the UK
  show **RON**. Roughly, 87 AKI is about 91 to 92 RON, and 91 AKI is about 95 to 96 RON. Using the
  fuel the maker specifies matters most on turbo and high-compression engines; knock sensors pull
  timing to protect the engine, which costs power and economy.

### Thermal efficiency

The best modern gasoline engines reach about 38 to 41 percent peak brake thermal efficiency;
light-duty diesels slightly more; big truck diesels near 46 to 50 percent in their best zone. In
real driving, average efficiency is far lower because engines spend most time at light load.
Hybrids help by keeping the engine near its efficient zone.

## Gearing and top speed

**Tyre diameter** (for metric sizes like 225/45R17):
diameter (mm) = rim (in) × 25.4 + 2 × width (mm) × aspect ratio / 100.
Example: 17 × 25.4 + 2 × 225 × 0.45 = **634 mm (25.0 in)**; circumference about 1.99 m (78.4 in).
The loaded rolling radius is a few percent smaller; use the tyre maker's revs per km (or per mile)
figure when you need accuracy.

**Road speed from rpm:**
- km/h = rpm × tyre circumference (m) × 0.06 / (gear ratio × final drive ratio)
- mph = rpm × tyre diameter (in) / (gear ratio × final drive ratio × 336)

Example: 3,000 rpm, 6th gear 0.70, final drive 3.50, 25.0 in tyre: 3000 × 25.0 / (2.45 × 336) =
**about 91 mph (146 km/h)**.

**Top speed** is the lower of:
1. **Gearing-limited:** redline in top gear (from the formula above).
2. **Power-limited:** where the power the car needs (aero plus rolling resistance plus driveline
   losses) equals the power the engine makes at that rpm.
3. **Electronic limiter** (common, often tied to the tyre speed rating).

Changing tyre size changes speedometer reading, gearing and ABS/ESC calibration. A swap that
changes overall diameter by more than a few percent may need recalibration, and in Quebec the SAAQ
treats a tyre diameter change over 3 percent on a modified suspension as an issue (see
`tuning-performance.md`).

## Vehicle dynamics

### Weight transfer

| Situation | Formula |
|---|---|
| Braking or accelerating (longitudinal) | **ΔW = W × (a / g) × h / L** (W = vehicle weight, a = acceleration, h = centre of gravity height, L = wheelbase) |
| Cornering (lateral) | **ΔW = W × (a_y / g) × h / t** (t = track width) |

Example: 1,500 kg (3,300 lb) car, CG height 0.55 m (21.7 in), wheelbase 2.7 m (106 in), braking
at 1.0 g: about **306 kg (675 lb)** moves onto the front axle. This is why front brakes do most
of the work and why rear brakes are proportioned down.

Key points:
- **Total lateral weight transfer depends only on mass, CG height, track width and cornering g.**
  Springs and anti-roll bars change how it's **split between front and rear**, and that split
  steers the balance.
- More weight transfer on an axle means that axle's tyre pair makes less total grip (tyre load
  sensitivity), so the end with the higher roll stiffness tends to lose grip first.
- Lowering the CG reduces all weight transfer, which is why it's so valuable (and why lowering
  beyond the suspension's travel isn't).

### Understeer and oversteer

- **Understeer:** front tyres reach their limit first; the car runs wide and needs more steering.
  Road cars are built to understeer mildly at the limit because it's more stable for most drivers.
- **Oversteer:** rear tyres let go first; the rear steps out. Lift-off oversteer and power
  oversteer are the two classic forms.
- **Neutral:** both ends near the limit together.

| To reduce understeer (more front grip or less rear grip) | To reduce oversteer |
|---|---|
| Softer front anti-roll bar or springs, stiffer rear | Stiffer front, softer rear |
| More negative front camber (within reason) | More rear camber or rear toe-in |
| Wider or stickier front tyres | Wider rear tyres |
| Lower front tyre pressure slightly, or higher rear (test, don't guess) | The reverse |
| Rear wing angle down / front downforce up | More rear downforce |

### Suspension geometry

| Type | Where you see it | Notes |
|---|---|---|
| **MacPherson strut** | Front of most cars | Cheap, compact, light; limited camber gain in roll |
| **Double wishbone (SLA)** | Performance cars, trucks' front ends | Unequal arms give camber gain as the body rolls; packaging is harder |
| **Multi-link** | Rear of most modern cars, some fronts | Lets engineers tune each motion separately; many bushings to wear |
| **Twist beam** | Rear of many small front-drive cars | Simple and space-efficient; semi-independent |
| **Solid (live) axle** | Pickups, body-on-frame SUVs, older RWD | Strong, cheap, good articulation; heavy unsprung mass. Located by leaf springs, 4-link, Panhard rod or Watts link |
| **De Dion** | Some older sports cars and specials | Beam axle with diff mounted to the chassis |

Terms worth knowing:
- **Roll centre:** the point the body rolls about, found from the suspension's instant centres. A
  higher roll centre means less body roll but more jacking force; lowering a car often drops the
  roll centre faster than the CG, which can make roll **worse** and is why serious lowering kits
  include roll-centre correction.
- **Camber, caster, toe:** alignment angles; caster also gives self-centring and camber gain on
  steer.
- **Kingpin inclination and scrub radius:** affect steering feel and how the car reacts to braking
  on split grip. Wheels with a very different offset change scrub radius.
- **Bump steer:** toe change as the suspension moves; worsens when ride height or steering
  geometry changes.
- **Anti-dive and anti-squat:** geometry that resists pitch under braking and acceleration.
- **Unsprung mass:** wheels, tyres, brakes, hubs, part of the arms. Less unsprung mass lets the tyre
  follow the road better.

**Safety:** coil springs and strut assemblies store enough energy to kill. Use a proper spring
compressor rated for the job and follow `brakes-steering-suspension.md`.

## Aerodynamics

**Drag force** = 0.5 × ρ × Cd × A × v²
**Power to push through the air** = 0.5 × ρ × Cd × A × v³
(ρ = air density, about 1.225 kg/m³ at sea level and 15 °C / 59 °F; Cd = drag coefficient;
A = frontal area in m²; v in m/s.)

The **cube** is the key fact: double the speed and aero power needed rises eightfold.

Worked example (Cd 0.30, frontal area 2.2 m² / 23.7 ft², so CdA = 0.66 m²):

| Speed | Aero power | Rolling resistance (1,500 kg, Crr 0.010) | Total at the wheels |
|---|---|---|---|
| 100 km/h (62 mph) | about 8.7 kW (11.7 hp) | about 4.1 kW (5.5 hp) | about 13 kW (17 hp) |
| 200 km/h (124 mph) | about 69 kW (93 hp) | about 8.2 kW (11 hp) | about 77 kW (104 hp) |

Add driveline losses for engine power. Real cars need more because of cooling drag, wheel
turbulence and accessories.

| Vehicle type | Typical Cd | Typical frontal area |
|---|---|---|
| Efficient sedan or EV | 0.20 to 0.27 | 2.1 to 2.3 m² (22 to 25 ft²) |
| Ordinary car | 0.27 to 0.33 | 2.0 to 2.4 m² |
| SUV / crossover | 0.30 to 0.40 | 2.4 to 2.9 m² (26 to 31 ft²) |
| Full-size pickup | 0.38 to 0.50 | 3.0 to 3.6 m² (32 to 39 ft²) |

- **CdA** (Cd times area) is what matters on the road; a low Cd on a big truck still means high drag.
- **Downforce** (negative lift) also rises with v². It adds grip without adding mass but nearly
  always adds drag. Balance matters: too much rear downforce and too little front gives high-speed
  understeer; the reverse gives frightening high-speed oversteer.
- **Roof racks, open windows, lift kits and big tyres** all raise drag noticeably; on an EV that
  shows straight away in highway range.
- Aftermarket wings and splitters must still meet local rules on protrusions and sharp edges
  (see `tuning-performance.md`).

## Chassis, structure and materials

| Construction | Where | Notes |
|---|---|---|
| **Unibody (monocoque)** | Nearly all cars and crossovers | Body is the structure; light and stiff; crash energy managed through designed load paths |
| **Body-on-frame** | Full-size pickups, some large SUVs, commercial trucks | Separate ladder frame; tough, easy to modify and tow with; heavier |
| **Space frame** | Some sports cars, kit cars, race cars | Tube or extrusion frame with non-structural panels |
| **Carbon tub** | Supercars, race cars | Very stiff and light; repair is specialist only |

**Steels and metals:**
- **Mild steel:** easy to weld and shape; older cars and non-structural panels.
- **HSLA (high-strength low-alloy):** common structural steel.
- **AHSS (advanced high-strength: dual-phase, TRIP and others):** pillars, rails, sills.
- **Press-hardened (hot-stamped) boron steel:** around 1,500 MPa (about 218,000 psi) tensile
  strength; B-pillars, roof rails, door rings. **Must not be heated, straightened or sectioned
  except where the maker's body repair manual allows.** Heat destroys its strength.
- **Aluminium:** hoods, doors, whole bodies on some models. Needs its own tools and a separate
  clean area (steel dust contaminates it and causes corrosion), and is joined with rivets,
  adhesives and specific welding processes.
- **Composites and plastics:** CFRP, SMC panels, plastic fenders and bumper covers.

Why it matters to repairers and builders: modern structures are designed as a system, so the OEM
body repair procedure for that VIN decides where you can cut, weld or replace. See
`body-paint-rust.md`.

**Safety:** welding galvanised steel gives off zinc fumes (metal fume fever); grinding old paint
can release lead; use extraction and a proper respirator, and keep fire watch near fuel lines,
undercoating and interiors.

## Crash structures and safety standards

**How it works:** the front and rear are crumple zones that absorb energy by folding in a
controlled way; the passenger cell is a rigid safety cage that should stay intact; restraints
(belts with pretensioners and load limiters, airbags) ride the occupant down with the cell.

| Region | Legal standards (must be met to sell) | Who runs them |
|---|---|---|
| **US** | **FMVSS** (Federal Motor Vehicle Safety Standards, 49 CFR Part 571) | NHTSA; makers self-certify |
| **Canada** | **CMVSS** (Motor Vehicle Safety Regulations under the Motor Vehicle Safety Act); largely harmonised with FMVSS, with Canadian differences (daytime running lights, immobilisers under CMVSS 114) | Transport Canada |
| **EU** | Type approval under Regulation (EU) 2018/858 plus the **General Safety Regulation (EU) 2019/2144** (mandatory features such as intelligent speed assistance and emergency lane keeping on new cars; new types from July 2022, all new registrations from July 2024) and **UN Regulations** under the 1958 Agreement (UNECE WP.29) | Member state approval authorities |
| **UK** | GB type approval, largely mirroring UN Regulations | DVSA / Vehicle Certification Agency |

**Consumer ratings (not laws, but they drive design):**
- **NHTSA NCAP** (US 5-star ratings).
- **IIHS** (US insurers' institute; small-overlap and side tests, headlights, Top Safety Pick).
- **Euro NCAP** (EU and UK; adult, child, vulnerable road user and safety assist scores).
- Other NCAPs exist in Australia, Latin America, Asia and elsewhere.

A car that passes every law can still score poorly in these tests; a high score in one test
programme doesn't transfer to another.

## EV design basics

| Part | What to know |
|---|---|
| **Battery pack** | Cells (cylindrical, prismatic or pouch) grouped into modules or straight into the pack (cell-to-pack). Chemistries: **LFP** (iron phosphate: long life, safer, lower energy density, weaker in cold) and **NMC/NCA** (nickel-based: more energy per kg). Most packs are **400 V class**; a growing number are **800 V class** for faster charging |
| **BMS** | Monitors every cell voltage and temperature, balances cells, limits charge and discharge power |
| **Thermal system** | Liquid cooling and heating of the pack; heat pumps for cabin heat. Cold packs charge slowly and lose range |
| **Motors** | **Permanent-magnet synchronous** (most common, efficient); **induction** (no magnets, robust, used as a secondary motor); **wound-rotor / externally excited synchronous** (no rare-earth magnets). Axial-flux motors appear in some high-performance models |
| **Inverter** | Turns pack DC into AC for the motor; silicon-carbide devices cut losses on newer designs |
| **Efficiency** | Typical cars use about **140 to 200 Wh/km (225 to 320 Wh/mile)**; big SUVs and pickups 220 to 320 Wh/km (350 to 515 Wh/mile). Winter driving in Quebec or the Prairies can add 20 to 40 percent or more from cabin and pack heating |

**High-voltage danger:** orange cables carry lethal DC voltage. Only trained people with the
proper PPE and procedure should open the HV system; follow `ev-hybrid.md`.

## NVH (noise, vibration and harshness)

| Source | Clue |
|---|---|
| Engine and driveline orders | Frequency rises with rpm; 2nd order on four-cylinder engines is the classic boom |
| Tyres and wheels | Rises with road speed, not rpm; changes with road surface |
| Wind noise | Rises sharply with speed; seals, mirrors, roof racks |
| Buzz, squeak and rattle | Loose trim, worn bushings, temperature-sensitive plastics |

Engineers use accelerometers, microphones, order analysis and transfer path analysis; workshops use
chassis-ear tools and vibration analyser apps. Fixes come from four directions: **reduce the source,
isolate it (mounts and bushings), add damping, or change stiffness/mass to move a resonance.**
Stiff aftermarket engine mounts and polyurethane bushings sharpen response and usually make NVH
worse. See `photo-sound-analysis.md` for diagnosing by sound.

## How a car gets developed

1. **Concept and targets:** market, cost, weight, performance, emissions, safety ratings.
2. **Architecture and platform:** often shared across many models.
3. **Design and simulation:** CAD, then virtual crash, durability, aero and NVH.
4. **Prototypes:** mules (new parts in an old body), then true prototypes.
5. **Validation:** durability, hot and cold climate, altitude, crash, EMC, software.
6. **Pre-production and launch:** supplier part approval (PPAP in North American practice), start
   of production.

A new vehicle typically takes about 3 to 5 years from concept to production. Standards that shape
the process include **ISO 26262** (functional safety of electronics), **ISO/SAE 21434** and **UN
R155/R156** (cybersecurity and software updates, required for new vehicles in the EU and other
UNECE markets), and FMEA methods for design and process.

### Simulation and testing tools (by category)

| Tool type | Used for |
|---|---|
| CAD | Geometry and packaging |
| FEA (finite element analysis) | Stress, stiffness, durability; explicit FEA for crash |
| CFD (computational fluid dynamics) | Aero, cooling airflow, combustion |
| Multibody dynamics | Suspension kinematics and ride/handling |
| 1D engine and system simulation | Engine breathing, cooling circuits, EV energy use |
| HIL / SIL (hardware/software in the loop) | Testing control modules against simulated vehicles |
| Physical rigs | Engine and chassis dynos, K&C (kinematics and compliance) rigs, 4-post shakers, wind tunnels, climate chambers, proving grounds |

## Where engineers learn

- **SAE International:** technical papers, standards (J-standards), student chapters.
- **Formula SAE** (North America and worldwide) and **Formula Student** (UK through IMechE, plus
  events across Europe): students design, build and race a small formula car; the best practical
  vehicle-engineering training there is. **Baja SAE** builds off-road vehicles. Many teams now
  build electric cars.
- **Classic textbooks:** Gillespie, *Fundamentals of Vehicle Dynamics*; Milliken and Milliken,
  *Race Car Vehicle Dynamics*; Heywood, *Internal Combustion Engine Fundamentals*; Hucho,
  *Aerodynamics of Road Vehicles*.
- **Professional status:** engineering is a regulated profession in Canada (P.Eng.; in Quebec,
  *ingénieur* through the Ordre des ingénieurs du Québec, which the SAAQ may ask to sign off on
  modified vehicles), the US (PE licence by state) and the UK (CEng through a professional body).

## Related files

`tuning-performance.md` (applying this to mods), `builds-restoration.md` (projects and swaps),
`ev-hybrid.md`, `brakes-steering-suspension.md`, `body-paint-rust.md`, `adas-safety-systems.md`.
