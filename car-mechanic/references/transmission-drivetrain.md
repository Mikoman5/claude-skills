# Transmission and drivetrain: automatics, CVTs, dual-clutch, manuals, AWD, axles and fluids

Last checked: December 2026. How to check, diagnose and decide on automatic, CVT, dual-clutch and
manual transmissions, clutches and flywheels, differentials and transfer cases, AWD and 4WD, CV axles,
driveshafts and U-joints, and how to choose the right fluid. Typical values only: fluid specs,
capacities, check procedures and torque figures come from the service information for that VIN.
Transmission control codes are in `obd-codes.md`; module coding and adaptations in `coding-ecu.md`.

**Safety:** transmissions and transfer cases are heavy (an automatic often weighs **50 to 100 kg,
110 to 220 lb** or more). Use a transmission jack with a strap, the vehicle on a lift or on stands on
solid ground, never a jack alone. Never run an AWD vehicle in gear with only one axle lifted; it can
drive itself off the stands. Hot ATF and gear oil burn: let it cool before draining. Older clutch
discs can contain **asbestos**: never blow clutch dust with compressed air; wet it down, wipe with a
damp cloth and bag it, and wear a respirator.

## Automatic transmissions

### Checking fluid

| Type of transmission | How to check |
|---|---|
| Older units with a dipstick | engine running, warm, on level ground, in Park (some say Neutral), after shifting through the gears. Read the HOT range. Colour: red or pink and clear is good; brown with a burnt smell means overheating or wear |
| **Sealed units** (no dipstick, most modern cars) | a **check plug** on the case; the level is right when fluid just trickles out **at a set fluid temperature** (often around **35 to 45 °C, 95 to 113 °F**, read with a scan tool), engine running, level vehicle. Overfilled and underfilled both cause problems |

**"Lifetime" fluid:** usually means the life of the warranty under normal use, not the life of the car.
Heat breaks ATF down. Towing, hot climates, stop-and-go city driving, mountain driving and taxis count
as **severe service**. Many makers publish a severe-service interval somewhere around **50,000 to
100,000 km (30,000 to 60,000 miles)**; plenty of technicians change it on that schedule anyway.

**Drain-and-fill versus flush:** a drain-and-fill replaces only part of the fluid (often 30 to 50
percent, the rest sits in the torque converter and cooler lines). Repeating it two or three times
gets most of it. A machine exchange through the cooler lines replaces more. On a high-mileage unit
that has never been serviced, a fluid change sometimes gets blamed for a failure that was already
coming; tell the owner before you do it, and don't skip a change just because of that story.

### Symptoms and likely causes

| Symptom | Likely |
|---|---|
| **Slipping** (rpm flares, no matching speed gain) | low fluid, worn clutch packs, a leaking piston seal, pressure control solenoid, valve body wear |
| **Harsh or delayed shifts** | low or burnt fluid, needs **adaptation reset or relearn** after repair or battery disconnect, solenoid, valve body, engine mounts (clunk felt as a harsh shift) |
| Delayed engagement into Drive or Reverse | low fluid, worn input clutches, internal leak (often worse hot) |
| **Limp mode** (stuck in one gear, often 2nd or 3rd, light on) | the module saw a fault and locked to a safe gear: read codes, check fluid temperature sensor, speed sensors, wiring, battery voltage |
| Shudder at light throttle around 40 to 80 km/h (25 to 50 mph) | **torque converter clutch** shudder, often fluid related; some makers have a fluid-change fix |
| Whine that changes with engine speed in any gear | pump or torque converter |
| No movement in any gear | very low fluid, broken flexplate or converter drive, failed pump, shift cable unhooked |

**Solenoids and valve bodies:** many failures are electrical. Check codes, wiring, connectors (ATF
wicking into connectors happens), solenoid resistance against the spec, and command the solenoids with
a scan tool where possible. A worn valve body on some designs is replaced as a unit, sometimes needing
coding to the TCM.

**Torque converters:** after a major failure, metal from the transmission sits in the converter and the
cooler. Rebuild or replace the converter and **flush or replace the cooler** (many coolers can't be
cleaned; some rebuilders require a new one for the warranty). Seat the converter fully into the pump
(it drops in two or three steps) before bolting the transmission to the engine, or the pump breaks
when you tighten it.

## CVTs (continuously variable transmissions)

**Normal behaviour:** no fixed gears, so engine rpm stays steady while the car speeds up (the
"rubber band" feel). Many CVTs now simulate stepped shifts. Some whine is normal.

**Common failures:**
- Judder or shudder from a stop, slipping, a loud whine or roar that rises with speed (bearing or belt
  and pulley wear).
- **Overheat protection mode**: reduced power, a flashing light or message, often after long climbs or
  towing.
- Hesitation and jerky starts.

**Fluid:** CVTs need **their own CVT fluid** to the exact maker spec (for example Nissan NS-2 or NS-3,
Toyota FE, Honda HCF-2, Subaru's own grades). Regular ATF in a CVT ruins it. Many have
interval-based fluid changes that owners skip; follow the severe-service schedule. Some need a
**fluid degradation counter reset** or a relearn after the change.

**Known for:** Nissan CVTs in several models were the subject of US class settlements that
**extended CVT warranty coverage**, for example 2012-2017 Versa, 2014-2017 Versa Note, 2013-2017 Sentra and
Juke, and 2013-2016 Altima, and 2017-2019 Altima, Sentra and Versa, often to 84 months / 84,000 miles; Murano and
Maxima had a later settlement. Terms differ by settlement;
check the VIN with the dealer or the settlement administrator. The maker may also have its own
extended coverage outside the US.

## Dual-clutch transmissions (DCT, DSG, PDK and similar)

Two clutches, one for odd gears and one for even, pre-select the next gear for very fast shifts.
They feel like an automatic but are built like two manuals.

| Type | Notes |
|---|---|
| **Dry clutch** (smaller cars, lower torque) | clutches wear like a manual's; prone to shudder and heat at low speed |
| **Wet clutch** (higher torque) | clutches run in oil; needs regular fluid and filter changes on the maker's schedule (often around 60,000 km or 40,000 miles) |

**Low-speed behaviour:** some judder, slight hesitation from a stop, and clunks in parking are
typical. Creeping in traffic and holding the car on a hill with the throttle (instead of the brake)
heats the clutches fast.

**Mechatronics:** the combined control module and hydraulic unit. Failures show as sudden loss of
odd or even gears, flashing gear indicator, or no drive. Diagnosis needs a capable scan tool:
codes, clutch adaptation values, pressure data. After a clutch or mechatronic replacement, a
**basic setting or adaptation** run with the scan tool is required.

**Known for:** Ford's dry dual-clutch PowerShift (DPS6) in Focus and Fiesta (roughly 2011-2016): class
action settlements and extended clutch coverage (7 years or 100,000 miles on certain 2014-2016 Focus
and 2014-2015 Fiesta builds) for shudder and clutch failures. Check the VIN with Ford.

## Manual transmissions and clutches

| Symptom | Likely |
|---|---|
| **Slipping** (rpm rises in a high gear under load without speed) | worn disc, oil-soaked disc (rear main or input shaft seal leak), weak pressure plate, hydraulic not releasing fully, cable adjusted too tight |
| **Chatter** or judder pulling away | oil or grease on the disc, worn or hot-spotted flywheel, loose or worn engine mounts, warped pressure plate |
| Hard to shift, grinding into gears | clutch not fully releasing (air in hydraulics, leaking slave or master cylinder), worn synchros, wrong oil |
| Squeal or chirp with pedal down | release (throw-out) bearing |
| Noise with pedal up, gone with pedal down | input shaft bearing in the gearbox |
| Rattle at idle that changes with the pedal, or knocks on tip-in | **dual-mass flywheel** wear |

**Dual-mass flywheels (DMF):** two masses with springs between them, common on diesels and many
modern petrol cars. They wear out. Makers publish limits for **free play (rotation) and rock (tilt)**
with a special tool or method. Many owners convert to a solid flywheel kit: it works in some
applications but transmits more vibration, can be noisier, and should only be done with a kit made for
that car. Replace the clutch and DMF together when the DMF is near its limit.

**Clutch replacement:** new disc, pressure plate, release bearing and usually the slave cylinder (a
concentric slave inside the bell housing is a common failure and a whole-job to change later). Resurface
or replace a single-mass flywheel per the spec. Use an alignment tool for the disc, and torque
pressure plate bolts in a star pattern.

**Hydraulic clutch bleeding:** use the brake fluid the reservoir specifies (usually DOT 3 or DOT 4,
often shared with the brakes). Gravity bleed, pressure bleed, or two-person pedal bleed at the slave's
bleed screw; some systems need **reverse bleeding** (pushing fluid up from the slave) or a scan tool
step. Brake fluid damages paint; cover the paint and clean spills right away.

**Gear oil:** many manual gearboxes use specific manual transmission fluids or even ATF. **GL-4 and
GL-5** gear oils are not interchangeable everywhere: GL-5's extra additives can harm brass or bronze
synchros in some boxes built for GL-4. Use the exact spec.

## Differentials and transfer cases

| Noise | Usually |
|---|---|
| Whine on acceleration, quiet on coast (or the reverse) | ring and pinion wear or set-up (contact pattern) |
| Constant rumble or growl rising with speed, regardless of throttle | carrier or pinion bearings (rule out wheel bearings first) |
| Clunk on taking up drive | worn spider gears, excessive backlash, U-joints, mounts |
| Chatter in tight turns (limited-slip) | wrong or worn fluid, missing **friction modifier**; many clutch-type LSDs need it added |

**Transfer cases** (4WD and many AWD): chain stretch shows as a clunk or a slapping noise; low fluid
causes chain and bearing wear. Electrically shifted cases have shift motors and encoders that fail.
Use the exact fluid; many use a specific ATF or a dedicated transfer case fluid, not gear oil.

## AWD versus 4WD, and why tyres must match

| | Part-time 4WD | Full-time 4WD | AWD (on-demand or full-time) |
|---|---|---|---|
| Centre differential or coupling | none: front and rear locked together | centre differential (often lockable) | centre differential or a clutch coupling |
| On dry pavement | **don't use 4WD**: the axles fight each other in turns (binding, hopping, damaged parts) | fine | fine |
| Low range | usually | often | usually not |

**Tyre matching on AWD:** every tyre must be the **same make, model, size and close in tread depth**.
A tyre that is more worn has a smaller circumference and turns faster, so the centre coupling or
differential slips all the time, overheats and wears out. Many makers specify a maximum tread depth
difference (commonly in the range of about **1.5 to 3 mm, 2/32 to 4/32 in**) or a circumference
difference. Check the owner's manual. If one tyre is ruined on a car with worn tyres, replace all
four, or have a new tyre **shaved** to match the others. Mixing winter and summer tyres on one car,
or a different spare size, has the same effect: use the mini spare only briefly and as the maker
directs, and on some AWD cars the maker says to disable AWD (pull a fuse) when it's fitted.

## CV axles and joints

| Symptom | Likely |
|---|---|
| **Clicking or popping in tight turns** under power | **outer CV joint** worn, usually after a torn boot let grit in and grease out |
| Clunk or shudder on acceleration, vibration at speed | **inner joint** (plunging) wear, or a bent axle |
| Grease flung around the inside of the wheel | torn boot: replace the boot early (or the axle) before the joint wears |

- Axle nuts are often **single use** and torqued to a high value (commonly a few hundred N·m, hundreds
  of lb·ft); many must be torqued with the vehicle's weight on the wheels, or with the brakes held.
  Follow the spec and the angle step if there is one.
- Don't let a disconnected axle hang from the inner joint, and don't pull the axle out by its shaft
  (it can pull apart). Lever the inner joint out of the differential and replace the circlip.
- Quality varies a lot between new aftermarket axles; a poor one can vibrate from day one.

## Driveshafts and U-joints

- Symptoms of a worn U-joint: squeak at low speed, clunk when shifting into gear, vibration rising with
  speed, rust dust around the cups.
- Check by twisting the shaft by hand against the joint with the vehicle on stands in neutral and
  parking brake on; any play is worn.
- **Mark the driveshaft** to its flanges before removing it, so it goes back in the same position
  (balance and joint phasing).
- Two-piece shafts have a **centre support bearing** that fails (vibration on take-off). Lifted or
  lowered trucks can have wrong driveline angles that cause vibration: see `builds-restoration.md`.
- A driveshaft that drops while driving can pole-vault the vehicle. Fix worn joints promptly.

## Fluid types: use the exact spec

| Fluid family | Examples of specs | Notes |
|---|---|---|
| ATF (stepped automatics) | Dexron VI, Mercon LV, Mercon ULV, ATF+4, Toyota WS, Honda ATF DW-1, Mercedes and ZF specs | Low-viscosity fluids in newer 8, 9 and 10-speed units; wrong fluid causes shift quality problems and early wear |
| CVT fluid | maker-specific CVT fluids | never use regular ATF |
| DCT fluid | maker-specific (wet clutch units) | dry DCTs use gear oil in the gearbox side only |
| Manual transmission | MTF, GL-4 gear oil, some ATF | check synchro compatibility |
| Differential | GL-5 gear oil (75W-90, 75W-85 and others), plus friction modifier for some LSDs | some electronic couplings use their own fluid |
| Transfer case | maker-specific fluid or ATF | |

**"Universal" or "multi-vehicle" ATF:** these claim to meet many specs. Some are fine for a top-up
on older units; for a fluid change, use a fluid that states it meets **that maker's exact
specification**, or the OEM fluid. Several makers state that only their fluid is approved, and a
warranty claim can turn on it. When the spec is unclear, the OEM fluid is the safe answer.

## Repair, rebuild or replace

| Option | Fits when |
|---|---|
| External repair (solenoid, sensor, valve body, wiring, fluid) | codes and tests point outside the hard parts |
| Rebuild (local transmission shop) | known shop, reasonable price, parts available |
| Remanufactured unit | common transmission; better warranty, often needs TCM programming |
| Used unit | older or lower-value car; ask about mileage and warranty |

Check for **recalls, extended warranties and class settlements** before any transmission repair (see
the known cases above and `makes-models.md`). Many modern automatics need **TCM programming or
adaptation** after replacement; budget for it.
