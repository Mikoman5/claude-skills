# ADAS and safety systems: sensors, calibration, airbags, belts, ABS/ESC, TPMS and recalls

Last checked: December 2026. Driver assistance systems (ADAS) and passive safety: the sensors, when
calibration is needed and how it's done, airbags and seatbelt pretensioners, ABS, stability and
traction control faults, TPMS relearn, and how to check for recalls in Canada, the US, the UK and
the EU. Calibration and SRS procedures are specific to each car; follow the maker's service
information for that VIN and the equipment maker's instructions.

## Legal line

**Safety systems are repaired, not removed.** No disabling or bypassing airbags, seatbelts,
pretensioners, ABS, ESC, TPMS or ADAS, no resistors in place of airbags to clear a light, no
"airbag delete" coding, and no clearing crash data to hide a deployment. In the US, a repair
business may not knowingly make a required safety device inoperative (49 U.S.C. 30122). Other
countries have similar rules through roadworthiness testing and vehicle standards, and insurers
and courts take a dim view. The legal route is the proper repair with OEM parts and procedures.
For specific medical or child-seating needs, the US allows an authorised airbag on/off switch
through an NHTSA request; check the national authority elsewhere. That route is an approved
switch fitted by a dealer or repair shop, never a disconnection.

## ADAS sensors

| Sensor | Where | What it does |
|---|---|---|
| **Forward camera** | Behind the windshield, near the mirror | Lane keeping, traffic sign reading, automatic emergency braking (AEB), auto high beams |
| **Radar** | Behind the grille badge or bumper (front); rear bumper corners | Adaptive cruise, AEB, blind spot, rear cross traffic |
| **Lidar** | Some premium and newer cars, roof or grille | Distance mapping for advanced assistance |
| **Ultrasonic** | Small round sensors in the bumpers | Parking assistance |
| **Surround-view cameras** | Mirrors, grille, tailgate | 360° view, parking |
| **Driver monitoring camera** | Steering column or dash | Attention and drowsiness warnings |

In the **EU**, the General Safety Regulation (EU) 2019/2144 made systems like intelligent speed
assistance, AEB, emergency lane keeping and driver drowsiness warning mandatory on new types from
July 2022 and on all new cars from July 2024. The UK and other markets have many of the same
systems through Euro NCAP and maker choice. In the US, NHTSA's AEB rule (FMVSS 127) has been
adopted with compliance from the 2029 model year; check its current status.

## When calibration is required

Small changes matter: a camera aimed **1 degree** off looks at the wrong lane about 30 m (100 ft)
ahead.

| Event | Typical calibration needed |
|---|---|
| **Windshield replacement** | Forward camera, almost always |
| **Wheel alignment** (thrust angle change), ride height change, suspension work | Camera and radar on many cars; steering angle sensor reset |
| **Collision**, even minor, involving the sensor area | The affected sensors, after structural repair |
| **Bumper removal or repair**, paint over a radar area | Radar, ultrasonic; check paint thickness limits over radar |
| **Sensor removal or replacement**, bracket replacement | That sensor |
| **Grille or emblem replacement** in front of the radar | Radar check |
| **Airbag deployment** | Often several systems after the repair |
| Tyre size change, lift or lowering kits | Several systems; some cars can't be calibrated for non-standard sizes |
| Software update or module replacement | Per the procedure |

**Pre-scan and post-scan:** scan all modules before and after the repair to find stored faults and
confirm the repair. Many carmakers have position statements requiring this after collisions.

### Static vs dynamic calibration

| Type | How | Needs |
|---|---|---|
| **Static** | In the shop, with targets placed at exact distances and heights from the car | Level floor (tolerance set by the maker), enough space (often 3 to 10 m / 10 to 33 ft in front), controlled lighting, no reflective clutter, correct targets for the make, a scan tool, fuel and tyres per the procedure, alignment checked first |
| **Dynamic** | Driving the car at set speeds on well-marked roads until the system learns | Clear lane markings, good weather, traffic, sometimes 10 to 30 minutes or more of driving |
| **Both** | Some cars need a static then a dynamic step | |

Keep a **calibration report** (before and after) in the repair file. A calibration that "passes"
on a car with a bent bracket or wrong alignment is still wrong. Use OEM glass and brackets where the
maker requires them; aftermarket windshields with optical distortion can stop a camera calibrating.

## Airbags and SRS

### Safety rules

- **Disable before working near any airbag** (steering wheel, dash, seats, pillars, roof rails,
  knee bolsters, seatbelt buckles with pretensioners): ignition off, key away, **disconnect the 12 V
  battery negative**, and **wait the maker's time** for the SRS backup capacitor to drain (commonly
  1 to 10 minutes; check). On hybrids and EVs, follow the HV isolation procedure too.
- **Never probe airbag circuits with a test light or a standard ohmmeter on the squib.** The meter's
  current can fire the airbag. Use the maker's procedure and an airbag simulator (load tool) when
  diagnosing.
- Carry a live airbag **with the bag side away from you**; store it **bag side up** on a bench,
  away from heat, static and electrical sources.
- **Don't** take airbags apart, put anything over them, or fit seat covers that aren't approved for
  side-airbag seats.
- Deployed airbags and undeployed ones from scrapped cars are hazardous waste; follow the
  disposal rules.

### Diagnosis

- Read codes with a scan tool that reads the SRS module. Common faults: **clockspring** (spiral
  cable) in the steering column, seat connectors under the seats (moved seats pull wires), seat
  belt buckle switches, occupant classification sensors, low voltage.
- **Occupant classification system** (weight sensor in the passenger seat) often needs a **zero
  point calibration** with an empty seat after seat or sensor work.
- Clear codes only after the fault is fixed. A light that comes back means the fault is still
  there.

### After a collision

- **Replace every part the maker lists** after a deployment. Many lists include the SRS control
  module (crash data stored, "hard" codes that can't be cleared), sensors, seatbelt pretensioners,
  clockspring, wiring, and sometimes the steering column or seats.
- Some makers allow the SRS module to be reset by a specialised service; others forbid it. Follow
  the OEM. **Never** fit a used module that still holds crash data from another car.
- **Crash data:** the event data recorder (EDR) records speed, braking, belt use and more around a
  crash. In the US, standards are in 49 CFR Part 563 and federal law (Driver Privacy Act of 2015)
  says the data belongs to the vehicle owner or lessee, with exceptions (court order, consent,
  investigations). Don't erase or alter crash data on a car involved in a crash under investigation
  or a claim.
- Only fit **new OEM airbags**. Used airbags from unknown sources and counterfeit airbags (imported
  online) have killed people. NHTSA is investigating illegally imported inflators linked to deaths.

### Airbag recalls

- **Takata:** ammonium nitrate inflators can rupture and spray metal fragments. About **67 million
  inflators** were recalled in the US, the largest auto recall in US history; NHTSA has confirmed
  **28 US deaths**. Several makers (Honda, Acura, Ford, Mazda, Toyota, BMW, Nissan, Stellantis
  brands and others) have issued **"do not drive"** warnings on older vehicles with unrepaired
  inflators, with a new Stellantis warning in February 2026.
- **Europe:** in June 2025, Stellantis issued a **stop-drive** order across Europe for **Citroen C3
  (second generation) and DS3** with unrepaired Takata airbags, after a fatal incident in France.
- **ARC inflators:** some vehicles have been recalled for ARC inflator ruptures; check the VIN.
- **Check every used car, every time** (below). A repaired airbag in a rebuilt car may still be a
  recalled part.

## Seatbelts and pretensioners

- **Pretensioners** fire a small charge to pull the belt tight in a crash. After deployment, they
  must be replaced (the belt often won't retract or the light stays on).
- Belts worn in a crash may also need replacing; check the maker's list. Look for stretched or cut
  webbing, slow retraction, and buckles that don't latch firmly.
- Same SRS precautions apply: pretensioners are explosive devices.
- Never fit belt clip "alarm stoppers" or remove belt reminder functions.

## ABS, ESC and traction control

| Fault | Common causes |
|---|---|
| ABS light | Wheel speed sensor (damaged wire, rust lifting the sensor, debris on the magnetic tip), tone ring cracked or rusted (common on salt-region cars), low voltage, module or pump fault |
| ESC / traction light | Wheel speed sensor, **steering angle sensor needing calibration** (after alignment or steering work), yaw rate sensor, mismatched tyre sizes |
| Light after alignment | Steering angle sensor reset or calibration |
| Several warning lights at once | Low battery voltage, a network (U-code) fault, a brake switch fault |

- Use a scan tool with **live data**: compare all four wheel speeds while driving. A sensor that
  drops out or reads wrong is the suspect.
- **Mixed tyre sizes or very worn vs new tyres** on AWD cars can confuse ESC and damage the
  transfer case or centre coupling.
- ABS still lets you brake normally if it faults, but without anti-lock. ESC faults matter in winter;
  fix them.

## TPMS relearn

| System | After tyre rotation or sensor change |
|---|---|
| **Indirect** (ABS-based) | Set pressures, then press the reset button or menu; the car learns while driving |
| **Direct, auto-learn** | Drive for a set time (often 10 to 20 minutes above about 25 km/h / 15 mph) |
| **Direct, stationary relearn** | Put the car in learn mode, trigger each sensor in order with a TPMS tool or by deflating |
| **Direct, OBD relearn** | Read the sensor IDs with a TPMS tool and write them to the module through the OBD port |

Programmable aftermarket sensors must be programmed to the car's protocol first. Tyre details and
laws are in `brakes-steering-suspension.md`.

## Recalls: how to check

| Where | Where to look |
|---|---|
| **US** | **NHTSA** recall lookup by VIN at nhtsa.gov/recalls (and the NHTSA app), covering recalls from the past 15 years by most makers |
| **Canada** | **Transport Canada Motor Vehicle Safety Recalls Database** (search by make, model and year); the maker's Canadian site or dealer for a VIN check |
| **UK** | **DVSA**: gov.uk "check if a vehicle, part or accessory has been recalled" (by make, model and VIN on many makes) |
| **EU** | **Safety Gate** (formerly RAPEX), the EU rapid alert system; national authorities such as **KBA** (Germany) and **Rappel Conso** (France); the maker's VIN lookup |
| **All** | The maker's owner site or app by VIN; any franchised dealer |

- **Recall repairs are free** at an authorised dealer, regardless of the car's age or owner, within
  the rules of each country.
- Recalls differ from **service campaigns, TSBs and extended warranties**, which can also be free.
  See `vin-and-data.md` and `laws-inspections-warranty.md`.
- Shops: check recalls on every car that comes in and tell the owner in writing. Some airbag and
  fuel system recalls are "do not drive"; the owner should arrange a tow, and many makers provide
  loan cars.
