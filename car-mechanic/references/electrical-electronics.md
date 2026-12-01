# Electrical and electronics: 12 V batteries, charging, starting, draws, wiring and networks

Last checked: December 2026. The 12 V side of cars and light trucks: battery types and testing,
battery registration, charging and starting systems, parasitic draw, voltage drop, fuses and
relays, wiring repair, grounds, CAN bus basics, module replacement, and lighting. High-voltage
hybrid and EV systems are in `ev-hybrid.md`; keys, immobilisers and coding are in `coding-ecu.md`.
Test values below are typical. The figure for a given car comes from the service information for
that VIN.

## Safety first

- **Battery gas is explosive.** Charging flooded batteries make hydrogen. No sparks or flames near
  the battery; connect the charger before switching it on, switch off before disconnecting.
- **Disconnect negative first, reconnect it last.** A spanner across the positive terminal and the
  body welds itself and can burn you or blow the battery.
- **Rings, watches and metal bracelets off.** A 12 V battery can push hundreds of amps through a
  ring and burn a finger to the bone.
- **Acid:** eye protection and gloves. Rinse skin or eyes with water for at least 15 minutes and
  get medical help for eyes.
- **Airbags:** before working near SRS wiring (steering column, seats, dash, pillars), follow the
  disable procedure in `adas-safety-systems.md`. Never probe airbag circuits with a test light.
- **Hybrids and EVs:** orange cables are high voltage. Stay off them unless trained. See
  `ev-hybrid.md`.
- **Lithium 12 V batteries** need a charger with a lithium mode. A lead-acid desulphation mode can
  damage them.

## 12 V battery types

| Type | Where you find it | Notes |
|---|---|---|
| **Flooded (wet) lead-acid** | Older and basic cars | Cheapest. Some have removable caps for topping up with distilled water. Dislikes deep discharge |
| **EFB (enhanced flooded)** | Entry-level stop-start cars | Tougher than flooded for frequent restarts. Replace with EFB or AGM, never plain flooded |
| **AGM (absorbent glass mat)** | Stop-start, brake energy recovery, many premium cars, often under a seat or in the boot/trunk | Sealed, vented through a tube when inside the cabin. **Replace AGM with AGM.** Charge with an AGM setting; overcharging dries it out |
| **Lithium (LiFePO4) 12 V** | Some EVs, hybrids and performance cars | Light. Has its own battery management. Use the OEM-approved replacement and a lithium-capable charger |

**Size, terminals and vent:** match group/DIN size, terminal layout, cold cranking amps (CCA) and
reserve capacity or Ah rating to the original. A battery inside the cabin must have its vent tube
connected.

## Testing a battery

### Resting voltage

Let the battery rest at least a few hours with no charge or load (overnight is best), or turn the
headlights on for a minute to remove surface charge. Measure at the posts at about 20 to 25 °C
(68 to 77 °F).

| Open-circuit voltage (flooded/EFB) | State of charge |
|---|---|
| 12.6 to 12.7 V and above | about 100% |
| about 12.4 V | about 75% |
| about 12.2 V | about 50% |
| about 12.0 V | about 25% |
| 11.9 V and below | flat |

AGM batteries usually read slightly higher when full (around 12.8 V). A battery that reads 0 V
or under about 10.5 V after charging probably has a shorted cell. **Voltage alone does not prove
a battery is good.** It tells you state of charge, not capacity.

### Load and conductance tests

| Test | How | Pass (typical) |
|---|---|---|
| **Carbon-pile load test** | Charge first. Apply half the rated CCA for 15 seconds | Stays at or above **9.6 V** at about 21 °C (70 °F); the minimum is lower in the cold (the tester's chart gives it) |
| **Conductance / impedance tester** | Enter battery type and rated CCA; reads in seconds | Gives measured CCA and a good / charge and retest / replace result. Most shops use this now |
| **Cranking voltage** | Watch voltage while cranking | Commonly should stay above about **9.6 to 10 V** |

Test a battery **charged**. A flat battery fails every load test, good or bad.

## Battery registration (battery management systems)

Many modern cars have an **intelligent battery sensor (IBS)** on the negative terminal that tracks
current, voltage and temperature. The car's energy management uses the battery's age and type to
decide how hard to charge it.

- **Registration (also called coding or adaptation) is required** on many BMW and Mini models and
  on the Volkswagen Group (VW, Audi, Seat, Skoda), and battery makers list others, including Jaguar,
  Land Rover and some Jeep and Mazda models. It needs a scan tool with that function.
- **Some makes self-learn** after a battery change, and some Ford models have a reset procedure
  without a scan tool. **Mercedes and Ford vary by model and year.**
- **Changing type or capacity** (EFB to AGM, 70 Ah to 80 Ah) usually needs coding, not just
  registration, on cars that care.
- **Skipping it** can mean the new battery is overcharged or undercharged, stop-start stops working,
  and the battery dies early.

Check the service information for the exact car. Use a **memory saver** (a 12 V supply through
the OBD port or the jump posts) if the car loses settings, radio codes or window learning when the
battery is disconnected.

## Charging system

| Check | Typical value | What it tells you |
|---|---|---|
| Running voltage at the battery, engine idling, loads off | **13.5 to 14.7 V** on conventional systems | Under about 13.2 V: not charging. Over about 15 V: overcharging (regulator) |
| Smart charging (most cars after about 2010) | Can vary from about **12.5 to 15 V** depending on battery state, temperature and load | Low voltage at cruise may be normal. Check with a scan tool before condemning the alternator |
| AC ripple (meter on AC volts at the battery or alternator output) | Commonly well under **0.5 V AC**; many techs look for under 0.1 to 0.2 V | High ripple: a failed diode or stator winding. Causes flickering lights, odd module faults and battery drain |
| Output under load | Load the system (carbon pile or headlights, blower, rear demist) | Should hold near rated output. Compare to the alternator's rating |

**Belts and connections first.** A slipping belt, a corroded B+ cable or a poor ground looks like
a failed alternator. On LIN-bus or PWM-controlled alternators, the ECU commands output; a fault in
that link sets a code and can stop charging. Some cars need the new alternator coded.

## Starting system

| Symptom | Likely areas |
|---|---|
| Click, no crank | Flat battery, bad battery terminal, starter solenoid, voltage drop in cables |
| Slow crank | Weak battery, high-resistance cable or ground, tight engine, wrong oil in cold weather |
| Nothing at all, lights work | Park/neutral or clutch switch, immobiliser, starter relay, fuse, key not recognised |
| Grinding | Starter drive or flywheel / flexplate ring gear teeth |
| Whirring, no engagement | Starter drive (bendix) or solenoid |

Measure **voltage drop** on the positive cable and the ground side while cranking (next section)
before replacing a starter. Starter current draw on a typical 4 to 6 cylinder car is commonly
around 100 to 250 A; a big V8 or diesel draws more. Compare to the spec.

## Parasitic draw (battery goes flat when parked)

**Method:**

1. Charge the battery. Make sure it tests good.
2. Close the doors (latch the door and hood switches with a screwdriver so the car thinks they're
   shut), turn everything off, lock the car if needed, and leave the key well away.
3. Connect an ammeter in series at the negative terminal, or use a **DC clamp meter** (milliamp
   range) around the negative cable. A clamp avoids waking modules by breaking the circuit.
4. **Wait for modules to sleep.** Many cars go to sleep in a few minutes; some modern cars take
   **20 to 60 minutes or longer**, and opening a door restarts the clock.
5. Read the draw.

| Draw after sleep | Meaning |
|---|---|
| Under about **50 mA** | Normal for most cars. Many modern cars sit around 20 to 50 mA |
| 50 to 100 mA | Suspect, especially on a car that sits for days. Check the spec |
| Over about 100 mA | A fault: something is staying awake |

6. **Find it.** Measure voltage drop across each fuse with a millivolt meter (no fuse pulling
   needed; the maker's or a tool's chart converts mV to mA by fuse size), or pull fuses one at a
   time and watch the meter. Common culprits: aftermarket accessories (dash cams, alarms, remote
   starters, amplifiers), glovebox and trunk lights, stuck relays, modules that won't sleep (a scan
   tool's network sleep test helps), and a failed alternator diode.

## Voltage drop testing

The best test for corrosion and loose connections. Measure **across** a part of a circuit while it
carries current.

| Circuit | Typical maximum drop |
|---|---|
| Battery positive to starter, while cranking | about 0.5 V |
| Engine block to battery negative, while cranking | about 0.2 to 0.3 V |
| Any single connection or switch | about 0.1 to 0.2 V |
| Alternator B+ to battery positive, under charge | about 0.2 to 0.5 V |

Over these: clean, tighten or replace the cable or connection. **No current, no drop.** The circuit
must be working when you measure.

## Fuses and relays

- **Replace a fuse with the same rating and type.** A bigger fuse lets the wire burn. A fuse that
  blows again means a short or an overload to find.
- **Fusible links and mega/midi fuses** protect main feeds near the battery. A blown one often
  means a hard short or a jump-start done backwards.
- **Relays:** listen and feel for the click, check coil resistance (commonly 50 to 120 ohms), and
  test the contacts by voltage drop under load. Swapping an identical relay from a non-critical
  circuit is a quick check.
- **Electronic fuses and smart power distribution** are replacing some fuses and relays. Faults
  show as codes in the body or power distribution module.

## Wiring repair

| Method | Use | Notes |
|---|---|---|
| **Crimp with a heat-shrink, adhesive-lined butt splice** | Most repairs; approved by many OEMs | Use the right crimper for the terminal (ratcheting). Pull-test it |
| **Solder with heat shrink** | Fine where the wire won't flex | Solder wicks up the wire and makes a stiff spot that can crack with vibration. Support the joint. Some OEMs forbid solder in certain circuits |
| **OEM repair kits and pigtails** | Connectors, terminals, sensors | Use the maker's terminal for the connector; generic terminals often fail |
| **Twisted pair and shielded wires** | CAN bus, sensor signals, airbag circuits | Keep the twist (about one twist per 25 mm / 1 in); repair per OEM, keep splices staggered, no long untwisted sections |

**Never use:** scotch-lock (insulation displacement) taps, twist-and-tape, or wire nuts. **Airbag
wiring:** many makers allow only their own repair kits, and some forbid repair. Match wire gauge
(mm² or AWG) and insulation type to the original. Seal any repair that's under the car or in the
engine bay.

## Grounds

Bad grounds cause the strangest faults: dim lights, gauges that move together, random module codes,
slow cranking, charging faults. Check:

- Battery negative to body and to engine (and gearbox).
- Engine-to-body straps, often hidden under the engine or by the gearbox.
- Ground points behind dash panels, under seats and in the trunk, especially after water leaks.

Clean to bare metal, use the correct fastener, protect against corrosion. **On aluminium bodies
and mixed-metal structures, use the OEM ground hardware**; a steel bolt on aluminium corrodes fast.

## CAN bus and networks (basics)

- Modules talk over **CAN** (high and low wires, twisted), plus **LIN** (single wire, slower, for
  things like window switches and alternators), **FlexRay**, **MOST** (fibre, some infotainment)
  and **automotive Ethernet** on newer cars, often behind a **gateway module**.
- **Termination:** a high-speed CAN bus has two 120 ohm resistors, one at each end. With the battery
  disconnected, resistance between CAN-H and CAN-L reads about **60 ohms**. About 120 ohms: one
  terminator or one branch open. Near 0: a short between the wires. Some cars have several buses;
  check the wiring diagram for where to measure.
- **Voltages (high-speed CAN, running):** CAN-H about 2.5 to 3.5 V, CAN-L about 1.5 to 2.5 V. An
  oscilloscope shows the mirror-image signals best.
- **U-codes** are network codes (lost communication with a module, invalid data). Common causes: a
  module without power or ground, low battery voltage, water in a connector, a damaged wire, or one
  module pulling the whole bus down. Unplug modules one at a time to find a bus killer. See
  `obd-codes.md`.

## Module replacement and programming (in principle)

- Many modules need **programming or coding** to the car after replacement: VIN, options, and
  often immobiliser or security data. A used module from another car often won't work until
  programmed, and some can't be reused at all.
- Programming needs a **stable power supply** (a programming-grade charger, commonly 13 to 14.5 V
  steady, at enough amps); a voltage dip mid-flash can ruin the module.
- Access to OEM software: in the US, Canada, UK and EU, carmakers sell short-term subscriptions to
  their service and programming sites, often with a J2534 pass-through device. **Security-related
  functions (keys, immobilisers) need extra registration**: in North America through the NASTF
  Vehicle Security Professional registry, in the EU through SERMI accreditation for
  independent repairers. The UK has its own arrangements; check with the carmaker's service site. See `coding-ecu.md`.
- **Legal line:** no unlocking, cloning or programming immobilisers, keys or modules without proof
  of ownership. The legal route is the dealer or a registered locksmith or technician who checks
  ownership.

## Lighting

### Headlight aiming

- Park on level ground, correct tyre pressures, normal load (driver weight or fuel per the
  procedure), facing a wall or a beam setter.
- **Low beam cut-off** is commonly set a little below lamp centre height: often about 5 cm at 7.6 m
  (2 in at 25 ft), or the percentage marked on the lamp (many European lamps carry a figure like
  1.0% or 1.2%). Follow the vehicle's procedure.
- **Beam setters** are used at UK MOT and EU inspection stations, and many shops have one.
- Cars with **adaptive or auto-levelling lamps** may need a scan tool to set the zero point after
  aiming, suspension work or a ride height sensor change.

### LED and HID retrofits

| Where | Plug-in LED bulbs in halogen headlamps |
|---|---|
| **US** | FMVSS 108 has no provision for LED retrofit bulbs in halogen headlamps; NHTSA allows LEDs only in headlamps certified as LED units. Sold "for off-road use". Some state inspections fail them |
| **Canada** | CMVSS 108 broadly mirrors the US standard. Treat retrofits as non-compliant unless certified for that car; provincial inspections may fail them |
| **UK** | From **14 October 2026**, MOT testers can pass **ECE-approved LED replacement (LEDr) bulbs** in compatible halogen units, but only with the maker's approval sticker on the car. Unapproved LED bulbs and HID kits in halogen lamps still fail |
| **EU** | Some countries (Germany, Austria and others) permit specific approved LED retrofit bulbs for listed car models only. Otherwise not road legal |

Retrofits in housings designed for halogen often scatter light and dazzle other drivers. The safe,
legal upgrade is a complete headlamp assembly approved for the car.

## Infotainment, keys and modules

Radio codes, infotainment updates, key fobs and immobilisers are covered in `coding-ecu.md`. Battery
disconnection can trigger a radio code request, lost window and sunroof positions (relearn by
holding the switch), and steering angle sensor resets on some cars.
