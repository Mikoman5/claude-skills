# Aerodynamics and performance: lift, stalls, load factor, weight and balance, density altitude

Last checked: December 2026. How wings make lift, why aircraft stall and spin, load factor, high-speed
flight, weight and balance, takeoff, climb, cruise and landing performance, with worked examples. This
explains principles and gives rules of thumb. **The aircraft's POH/AFM (Pilot's Operating Handbook /
Aeroplane Flight Manual) is the only authority for its speeds, limits and performance**, and a worked
example here is not a flight briefing or a checkride standard. The calculator in
`scripts/aviation_calc.py` does density altitude, wind components, TAS, weight and balance and fuel.

## Speeds and terms used below

| Term | Meaning |
|---|---|
| IAS | Indicated airspeed, what the airspeed indicator shows |
| CAS | Calibrated airspeed: IAS corrected for instrument and position error (table in the POH) |
| TAS | True airspeed: speed through the air mass. Higher than CAS at altitude because the air is thinner |
| GS | Groundspeed: TAS corrected for wind |
| Mach | TAS divided by the local speed of sound |
| AoA | Angle of attack: the angle between the wing's chord line and the oncoming air. **A wing stalls when it exceeds its critical AoA, whatever the speed** |
| n | Load factor: lift divided by weight, felt as "g" |
| VS0 / VS1 | Stall speed landing configuration / specified configuration (bottom of white arc / green arc) |
| VX / VY | Best angle of climb (most height per distance) / best rate of climb (most height per minute) |
| VA / VO | Design manoeuvring speed / operating manoeuvring speed (newer aircraft) |
| VNO / VNE | Maximum structural cruising speed (top of green arc) / never-exceed speed (red line) |
| VFE / VLE / VLO | Max flaps extended / landing gear extended / gear operating |
| VR, V1, V2 | Rotation speed; takeoff decision speed (multi-engine transport); takeoff safety speed |
| VREF | Reference landing speed, typically 1.3 VS0 (small aircraft) or 1.23 VSR (transport, 14 CFR 25.125) |
| VMCA | Minimum control speed, airborne, with the critical engine failed (red radial line on light twins) |
| MAC | Mean aerodynamic chord, used for CG limits on larger aircraft |

## Lift and drag

**Lift = ½ × ρ × V² × S × CL**, where ρ (rho) is air density, V is true airspeed, S is wing area and
CL is the lift coefficient (set mostly by angle of attack and flap setting).

What this means in practice:
- In level flight lift equals weight. Fly slower and you must raise the AoA to keep lift equal to
  weight. Keep slowing and you reach the critical AoA (typically 15 to 20 degrees for a light-aircraft
  wing without slats): the airflow separates and the wing stalls.
- ½ρV² is dynamic pressure, which is what the airspeed indicator actually measures. That is why the
  **indicated** stall speed stays about the same at any altitude, while the **true** stall speed and
  the groundspeed at touchdown rise at high-elevation airports.
- Flaps raise CL (and drag), so the aircraft can fly slower for landing.

**Drag** has two families:
- **Parasite drag** (form, skin friction, interference) rises with the square of speed.
- **Induced drag** is the price of making lift (wingtip vortices). It is greatest at low speed and high
  AoA and falls roughly with the square of speed.
- Total drag is lowest at the speed where the two are equal: **best L/D speed**, close to the
  best-glide speed. Below it you are "behind the power curve": slower needs more power, a trap on a
  low, slow approach.
- **Ground effect** within about one wingspan of the surface cuts induced drag. The aircraft can lift
  off below the speed it needs to climb out of ground effect, which is why soft-field takeoffs
  accelerate in ground effect before climbing.

**Glide:** glide ratio equals L/D. Example: L/D of 9 from 6,000 ft above the ground gives about
6,000 × 9 = 54,000 ft = **8.9 NM** in still air (1 NM = 6,076 ft). A headwind shortens it; extra weight
does not change the best glide ratio, only the speed that gives it (heavier = faster best-glide speed).

## Stability and control

- **Longitudinal stability** comes mainly from the CG being ahead of the centre of lift and from the
  horizontal tail. A forward CG is more stable and heavier on the controls; an aft CG is less stable,
  lighter on the controls, and beyond the aft limit can be uncontrollable, especially in a stall.
- **Lateral stability** comes from dihedral, high wings and sweep. **Directional stability** comes from
  the fin. **Adverse yaw**: the down-going aileron makes more drag, yawing the nose away from the turn;
  coordinate with rudder.
- **Left-turning tendencies** in single-engine propeller aircraft (engine turning clockwise from the
  pilot's seat): torque, P-factor at high AoA, spiralling slipstream and gyroscopic precession. Most
  noticeable at high power and low speed (takeoff, go-around).

## Stalls and spins

- A wing stalls whenever it exceeds its critical AoA, **at any airspeed, attitude or power**. A steep
  turn, a sharp pull-up or turbulence can cause an "accelerated" stall above the published stall speed.
- **Recovery principle**: reduce the angle of attack first (forward pressure / unload), then level the
  wings, then add power, then return to level flight. The FAA's Airplane Flying Handbook (FAA-H-8083-3)
  and Transport Canada's Flight Instructor Guide teach this order; follow the AFM for your type.
- **Spins** need a stall plus yaw. The general recovery for many light aircraft is power idle, ailerons
  neutral, full opposite rudder, brisk forward elevator, then recover from the dive when rotation stops.
  This is the principle only: **use the exact procedure in the POH/AFM**, many aircraft are not approved
  for intentional spins (placards), and some types need different inputs.
- The **base-to-final skidding turn** (too much rudder to tighten the turn while holding the nose up) is
  a classic stall-spin setup at an altitude too low to recover.

## Load factor and stall speed

In a level, coordinated turn: **n = 1 / cos(bank angle)**. Stall speed rises with the square root of
load factor: **VS(turn) = VS(level) × √n**.

| Bank | Load factor n | √n | Stall speed if VS = 50 kt level |
|---|---|---|---|
| 0° | 1.00 | 1.000 | 50 kt |
| 30° | 1.15 | 1.075 | 54 kt |
| 45° | 1.41 | 1.189 | 59 kt |
| 60° | 2.00 | 1.414 | 71 kt |
| 75° | 3.86 | 1.966 | 98 kt |

**Worked example.** An aircraft stalls at 50 KIAS wings level. In a 60° bank level turn, n = 1/cos 60° =
1/0.5 = 2.0. Stall speed = 50 × √2 = 50 × 1.414 = **70.7 kt**. A pilot flying 65 kt in that turn is
already stalled.

Stall speed also changes with **weight**: VS(new) = VS(max weight) × √(new weight / max weight). Lighter
aircraft stall at lower speed.

**Manoeuvring speed falls with weight.** VA is quoted at maximum weight; at lower weight use
VA(new) = VA × √(W actual / W max). Example: VA 105 KIAS at 2,550 lb; at 2,000 lb,
√(2,000/2,550) = √0.784 = 0.886, so VA ≈ 105 × 0.886 = **93 KIAS**. Below VA, a full abrupt control
input should stall the wing before it overstresses the structure. It does not protect against rapid
alternating inputs or full inputs in more than one axis at once: 14 CFR 25.1583(a)(3) requires
transport AFMs to say so, a lesson reinforced by the 2001 American Airlines 587 accident.

**Certified limit load factors** (flaps up):

| Category | Positive | Negative | Source |
|---|---|---|---|
| Normal (legacy light aircraft; the rule was 2.1 + 24,000/(W + 10,000) up to 3.8, and most light aircraft use +3.8) | +3.8 | -1.52 (0.4 × positive) | Old 14 CFR 23.337, now carried in accepted means of compliance (ASTM F3116); CS-23 equivalent |
| Utility | +4.4 | -1.76 | Same |
| Aerobatic | +6.0 | -3.0 | Same |
| Transport (Part 25 / CS-25) | 2.1 + 24,000/(W + 10,000), not below +2.5 nor above +3.8 (W in lb) | -1.0 up to VC | 14 CFR 25.337 |

Ultimate load is limit load times a **factor of safety of 1.5** (14 CFR 25.303). Exceeding limit load can
leave permanent deformation; an overstress needs an inspection by maintenance per the maintenance manual
before further flight.

**Turns, more numbers:**
- Turn radius r = V² / (g × tan bank). With V in knots and r in feet: r ≈ V² / (11.3 × tan bank).
  Example: 100 KTAS at 30° bank: 10,000 / (11.3 × 0.577) ≈ **1,530 ft**.
- Standard-rate turn (3° per second, 2 minutes for 360°): bank ≈ 15% of TAS. At 100 KTAS, about 15°.

## Swept wings and tip stall

A swept-back wing tends to stall at the tips first, which is the worst place:
- **Why**: sweep creates a spanwise pressure gradient that drifts the boundary layer outboard, so
  it thickens and separates first near the tips. The inboard wing's upwash also loads the outboard
  sections, raising their local lift coefficient. Taper adds to it, because tips with small chords
  work at lower Reynolds numbers.
- **What it does**: the ailerons sit in the stalled region, so roll control goes when it's most
  needed. And because the tips of a swept-back wing are behind the centre of gravity, losing their
  lift moves the centre of lift forward and **pitches the nose up**, deepening the stall. With a
  T-tail, the wing's wake can blanket the tail (the "deep stall" risk).
- **The cures designers use**: washout (twisting the wing so the tips meet the air at a smaller
  angle of attack), different aerofoil sections towards the tip, leading-edge slats or droops
  outboard, **wing fences**, **saw-tooth or dog-tooth** leading edges and **vortilons**, which all
  break up the spanwise flow; vortex generators; stall strips inboard so the root stalls first; and
  on transport and some business jets, a **stick shaker and stick pusher** to stop the aircraft
  reaching the stall at all.
- **Certification** requires acceptable stall behaviour and warning (14 CFR 25.201 to 25.207 and
  CS-25 equivalents); the cures above are how designs meet it.

## High-speed flight

- **Speed of sound** depends only on temperature: a ≈ 38.94 × √(T in kelvin) knots. ISA sea level
  (15°C): about **661 kt**. At FL350 in ISA (-54°C): about **576 kt**.
- **Critical Mach number**: the flight Mach number at which airflow somewhere on the wing first reaches
  Mach 1. Above it, shock waves form, drag rises sharply (drag divergence) and **Mach tuck** (nose-down
  pitching) can appear. Swept wings and supercritical aerofoils delay this.
- **MMO / VMO**: maximum operating Mach / speed for jets. At high altitude the gap between the high-speed
  limit and the low-speed buffet narrows (the "coffin corner"). Buffet-boundary charts in the AFM set
  the margin; many operators keep 1.3 g buffet margin at cruise.
- **Dutch roll** (coupled yaw and roll in swept-wing aircraft) is damped by yaw dampers; the AFM says
  what to do if they fail.

## Density altitude

Engines, propellers and wings all care about air **density**. Density altitude is the altitude in the
standard atmosphere that has the same density as the air you're in. High, hot and humid all raise it,
and every performance figure gets worse.

**Step 1, pressure altitude (PA)**: what the altimeter reads set to 29.92 inHg / 1013 hPa.
- inHg: PA ≈ field elevation + (29.92 - altimeter setting) × 1,000 ft
- hPa: PA ≈ field elevation + (1013 - QNH) × 30 ft (the true figure near sea level is about 27 ft per
  hPa; 30 is the common rule of thumb)

**Step 2, ISA temperature at that altitude**: ISA = 15°C - 2°C per 1,000 ft of PA (the exact lapse rate
is 1.98°C per 1,000 ft).

**Step 3, density altitude**: DA ≈ PA + 120 ft × (OAT - ISA temperature).

**Worked example (North America).** Field elevation 5,000 ft, altimeter 29.82 inHg, OAT 30°C.
- PA = 5,000 + (29.92 - 29.82) × 1,000 = 5,000 + 100 = **5,100 ft**
- ISA at 5,100 ft = 15 - 2 × 5.1 = **4.8°C**
- Deviation = 30 - 4.8 = **+25.2°C**
- DA ≈ 5,100 + 120 × 25.2 = 5,100 + 3,024 = **about 8,100 ft**

A full standard-atmosphere calculation gives about 7,900 ft for dry air; the rule of thumb runs a
little high, which errs on the safe side. Humidity raises the real figure a further few hundred feet.
The aircraft performs as if it were at about 8,000 ft: a normally aspirated engine has lost roughly
a quarter of its sea-level power, and takeoff roll and climb suffer badly.

**Worked example (Europe, hPa).** Elevation 1,000 ft, QNH 1003 hPa, OAT 25°C.
- PA = 1,000 + (1013 - 1003) × 30 = **1,300 ft**
- ISA = 15 - 2 × 1.3 = **12.4°C**; deviation = 25 - 12.4 = **+12.6°C**
- DA ≈ 1,300 + 120 × 12.6 = 1,300 + 1,512 = **about 2,800 ft** (exact dry-air calculation: about
  2,730 ft)

Most POH charts are entered with **pressure altitude and actual temperature**, not density altitude. Use
the chart; density altitude is for understanding and quick checks.

## True airspeed

TAS = CAS / √σ, where σ (sigma) is the density ratio. Rule of thumb: TAS ≈ CAS + 2% per 1,000 ft of
density altitude.

Example: 110 KCAS at 8,000 ft density altitude. σ = 0.786, √σ = 0.887, TAS = 110 / 0.887 = **124 kt**.
The 2% rule gives 110 × 1.16 = 128 kt, slightly high. Use the flight computer or the script for planning.

## Takeoff and landing performance

**What lengthens the takeoff and landing**: high density altitude, high weight, tailwind, uphill slope
(for takeoff), soft, wet or long grass, snow or slush, a wet or contaminated runway (for landing),
flying faster than the target speed on approach, and obstacles to clear.

**Rule-of-thumb factors** for light aircraft, widely taught and published in the UK CAA's Safety Sense
Leaflet 7 (Aeroplane Performance), applied to the POH figure when the POH does not already account for
the condition:

| Condition | Takeoff distance | Landing distance |
|---|---|---|
| 10% more weight | x 1.20 | x 1.10 |
| Each 1,000 ft of elevation | x 1.10 | x 1.05 |
| Each 10°C above standard | x 1.10 | x 1.05 |
| Dry grass (firm, short) | x 1.20 | x 1.15 |
| Wet grass | x 1.30 | x 1.35 |
| 2% uphill slope (takeoff) / downhill slope (landing) | x 1.10 | x 1.10 |
| Tailwind of 10% of liftoff / touchdown speed | x 1.20 | x 1.20 |
| Overall safety factor (recommended for public transport-style margins) | x 1.33 (some UK sources give 1.25: check the current CAA Safety Sense leaflet) | x 1.43 |

Factors **multiply**, so they add up fast. Check the current leaflet on caa.co.uk; it is guidance, and
the POH figures and their own notes take priority.

**Simple sanity checks pilots use:**
- **Takeoff abort point**: if the aircraft hasn't reached about 70% of rotation speed by the halfway
  point of the runway, abort (a common rule of thumb in North American training; pick a marker before
  the roll).
- **Landing**: a stable approach at the right speed. Every 10% excess speed adds roughly 20% to landing
  distance (ratio of speeds squared: 1.1² = 1.21).
- **Wind**: POH charts typically take only 50% of a headwind and 150% of a tailwind; check the notes.

**Transport category aircraft** use certified, regulated figures: accelerate-stop and accelerate-go
distances, V1 and the balanced field, second-segment climb with one engine out, and landing distance
factors (for example the 60% rule: for turbine-powered aeroplanes under 14 CFR 121.195(b), the planned
landing must fit within 60% of the effective runway length at dispatch; EASA has similar rules in
CAT.POL.A.230). Runway condition is reported
using the ICAO **Global Reporting Format (GRF)** with Runway Condition Codes (RWYCC 0 to 6), in force in
ICAO states since November 2021 (the US uses its own TALPA RCAM, which GRF was modelled on).

## Climb, cruise and descent

- **Rate of climb** depends on excess power (power available minus power required). **Angle** depends on
  excess thrust. VX gives the steepest climb (obstacles); VY gives the most height per minute.
- VX rises and VY falls with altitude; they meet at the **absolute ceiling**. **Service ceiling** is
  where the climb rate falls to 100 ft/min (piston aircraft).
- **Cruise**: endurance (max time aloft) is near minimum-power speed; range (max distance) is near
  best L/D speed for propeller aircraft. Leaning the mixture per the POH is a large part of real-world
  range in piston aircraft (see `powerplants.md`).
- **Descent planning**: a 3° path needs about 300 ft per NM (precisely 318). Required descent rate is
  about groundspeed × 5 ft/min (precisely × 5.3): 120 kt groundspeed needs about 600 to 640 ft/min.
  Distance to start down ≈ height to lose (in thousands of feet) × 3 NM.

## Weight and balance

Two things must be in limits at every point of the flight: **total weight** and **centre of gravity
(CG)**. Over weight means longer takeoff, weaker climb, higher stall speed and reduced structural margin.
CG outside limits changes stability and control, and an aft CG can make stall recovery impossible.

**Terms**
- **Datum**: a reference point chosen by the manufacturer (often the firewall or the wing leading edge).
- **Arm**: distance from the datum, in inches (or mm). Aft of datum is positive.
- **Moment** = weight × arm. **CG** = total moment / total weight.
- **Basic empty weight** and its arm come from the aircraft's own current weight and balance report, not
  from the POH sample, and change whenever equipment is added or removed (see
  `airframes-structures.md`).
- Fuel weights: **avgas about 6.0 lb per US gallon (0.72 kg/L)**, **Jet A about 6.7 lb per US gallon
  (0.80 kg/L)**, varying with temperature. Use the figure the POH specifies.

**Worked example.** A fictional four-seat single. Max takeoff weight 2,550 lb. Forward CG limit 35.0 in,
aft limit 47.3 in (real aircraft have a sloping envelope; use the POH chart).

| Item | Weight (lb) | Arm (in) | Moment (lb-in) |
|---|---|---|---|
| Basic empty weight | 1,650 | 39.5 | 65,175 |
| Pilot and front passenger | 340 | 37.0 | 12,580 |
| Rear passenger | 170 | 73.0 | 12,410 |
| Baggage | 50 | 95.0 | 4,750 |
| Fuel, 40 US gal × 6 lb | 240 | 48.0 | 11,520 |
| **Takeoff total** | **2,450** | | **106,435** |

CG = 106,435 / 2,450 = **43.44 in**. Weight 2,450 lb is under 2,550 lb, and 43.44 in is inside 35.0 to
47.3 in. In limits.

**Landing check** after burning 30 US gal (180 lb, arm 48.0, moment 8,640):
weight = 2,450 - 180 = 2,270 lb; moment = 106,435 - 8,640 = 97,795 lb-in; CG = 97,795 / 2,270 =
**43.08 in**. Still in limits. Always check landing (zero-fuel or minimum fuel) too: in some aircraft the
CG moves aft as fuel burns, and a loading that's fine at takeoff can go out of limits.

**Moving weight**: change in CG = (weight moved × distance moved) / total weight. Moving the 50 lb bag
from the baggage area (95 in) to the rear seat (73 in): 50 × 22 / 2,450 = **0.45 in forward**.

**Larger aircraft** state CG as **% MAC**: %MAC = (CG - LEMAC) / MAC × 100, where LEMAC is the arm of the
leading edge of the MAC. Example: LEMAC 600 in, MAC 150 in, CG 630 in: (630 - 600)/150 × 100 = **20%
MAC**. Airlines use load sheets, standard passenger weights approved by the regulator (FAA AC 120-27F,
Transport Canada standard weights, EASA CAT.POL.MAB.100 and its AMC), and trim settings derived from CG.

## Performance with an engine failed (twins)

- A light twin loses about **80% of its climb performance**, not 50%, when one engine fails, because
  climb depends on excess power. Many light twins can barely hold altitude on one engine at high density
  altitude.
- **VMCA** is determined under certification conditions (maximum takeoff power on the operating engine,
  critical engine windmilling or feathered per the rule, most unfavourable CG, up to 5° bank toward the
  operating engine). Below VMCA, full rudder cannot hold direction. **Blue line** (VYSE) is the
  best single-engine rate of climb speed.
- The "identify, verify, feather" sequence and its order are type-specific: **follow the AFM checklist**.
  See `emergencies-safety.md`.

## Common questions

- **Why did my aircraft climb so poorly on a hot day?** Density altitude: less power, less propeller
  thrust and less lift for the same TAS. Compute it and enter the POH chart with PA and temperature.
- **Do heavy aircraft glide farther?** Same distance at the best glide ratio, just faster.
- **Why do pilots add half the gust factor to approach speed?** A common technique (FAA Airplane Flying
  Handbook) to keep a margin above stall in gusts; the AFM may say otherwise for your type.
- **Can I take off over weight if the runway is long?** No. Maximum weights are certified limits; flying
  over them is illegal in every jurisdiction here and voids the structural margin.

Related files: `weather.md` (density altitude, icing), `flight-operations.md` (fuel planning),
`airframes-structures.md` (weight and balance after modifications), `aerospace-engineering.md` (loads
and certification), `emergencies-safety.md`.
