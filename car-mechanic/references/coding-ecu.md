# Coding, programming and ECUs: networks, diagnostics and module software

Last checked: December 2026. How the modules in a modern vehicle talk to each other, how diagnostic
tools reach them, the difference between coding, programming and tuning, the legitimate uses and
tools, the risks, security gateways, keys and immobilisers, and how to experiment with CAN safely.
**This skill does not help with emissions-defeat calibrations, odometer changes, immobiliser
bypass, theft-enabling key work or disabling safety systems.** Procedures and access rules vary
by maker, model year and region; the OEM service information for that VIN is the authority.

## In-vehicle networks

A modern car has dozens to over a hundred electronic control units (ECUs or modules) on several
networks, usually joined by a **central gateway**.

| Network | Speed | Wiring | Typical use |
|---|---|---|---|
| **CAN (high-speed, ISO 11898-2)** | Up to 1 Mbit/s; **500 kbit/s** most common for powertrain and chassis | Twisted pair (CAN-H, CAN-L), 120 Ω terminating resistor at each end | Engine, transmission, ABS, airbags, body |
| **Low-speed fault-tolerant CAN** | Up to 125 kbit/s | Twisted pair, keeps working with one wire faulty | Older comfort/body networks |
| **Single-wire CAN** | 33.3 kbit/s | One wire | Older GM body networks |
| **CAN FD** | Same arbitration speed, data phase commonly 2 to 5 Mbit/s, larger frames (up to 64 bytes) | Same as CAN | Newer platforms, faster flashing |
| **LIN** | Up to 20 kbit/s | Single wire, one master | Window switches, mirrors, seat motors, rain sensors, smart alternators |
| **FlexRay** | 10 Mbit/s, deterministic | Twisted pair, often dual channel | Chassis control and active suspension on some premium makes |
| **MOST** | Optical or electrical | Ring | Older premium infotainment |
| **Automotive Ethernet** (100BASE-T1, 1000BASE-T1, 10BASE-T1S) | 10 Mbit/s to multi-gigabit | Single twisted pair | Cameras, ADAS, infotainment, backbones; **DoIP** (ISO 13400) diagnostics over Ethernet |

### Quick CAN checks with a multimeter (ignition off, battery connected)

- **Resistance between CAN-H and CAN-L at the OBD port** (pins 6 and 14) with the system asleep:
  about **60 Ω** means both 120 Ω terminators are present. About 120 Ω means one end is open; near
  0 Ω means a short between the wires.
- **Voltages with the bus awake:** both lines sit near 2.5 V at rest; when active, CAN-H swings up
  toward about 3.5 V and CAN-L down toward about 1.5 V. A line stuck at battery voltage or ground
  points to a short.
- A single bad module can pull a whole network down. Unplugging modules one at a time (by the
  service information's procedure) finds it. See `electrical-electronics.md`.

## OBD-II and diagnostic protocols in plain terms

**The connector** (SAE J1962) sits under the dash within reach of the driver: pin 16 battery
positive, 4 and 5 ground, 6 and 14 CAN, 7 (and 15) K-line, 2 and 10 the old SAE J1850 lines.

**Legislated OBD** (US from 1996 model year, EU petrol from 2001 and diesel from 2004 as EOBD,
Canada following the US): a standard set of emissions data and trouble codes every generic tool can
read. US vehicles have had to use CAN for OBD from the 2008 model year. Older protocols: SAE J1850
PWM and VPW, ISO 9141-2, ISO 14230 (KWP2000).

| OBD service (mode) | What it does |
|---|---|
| 01 | Live data (PIDs) |
| 02 | Freeze frame |
| 03 | Stored DTCs |
| 04 | Clear DTCs and readiness |
| 06 | On-board test results (misfire counts, catalyst tests) |
| 07 | Pending DTCs |
| 09 | Vehicle info (VIN, calibration IDs, CVN) |
| 0A | Permanent DTCs |

Code meanings are in `obd-codes.md`.

### UDS (Unified Diagnostic Services, ISO 14229)

The language dealer tools use to talk to every module, not just the emissions ones. Knowing the
service names helps you read tool logs and understand what a procedure does.

| Service | Name | Plain meaning |
|---|---|---|
| 0x10 | Diagnostic Session Control | Switch to extended or programming session |
| 0x11 | ECU Reset | Restart the module |
| 0x14 | Clear Diagnostic Information | Erase codes |
| 0x19 | Read DTC Information | Read codes with status and snapshot data |
| 0x22 / 0x2E | Read / Write Data By Identifier | Read or change a setting or value (much "coding" happens here) |
| 0x27 | Security Access | Seed-and-key unlock before protected actions |
| 0x29 | Authentication | Certificate-based unlock on newer modules |
| 0x28 | Communication Control | Quiet other traffic during flashing |
| 0x2F | Input Output Control | Actuator tests (turn on a fan, cycle a valve) |
| 0x31 | Routine Control | Run a procedure: relearns, calibrations, bleeds |
| 0x34 / 0x36 / 0x37 | Request Download / Transfer Data / Exit | Software flashing |
| 0x3E | Tester Present | Keep the session alive |

Heavy trucks use **SAE J1939** on CAN with its own message set and a 9-pin (Deutsch) connector; see
`diesel.md`.

### J2534 pass-through

**SAE J2534** is a standard interface between a PC and the vehicle. With a J2534 device, a shop
can run the maker's own software (bought by subscription) to reprogram modules. US EPA rules on
service information since the 2003 rulemaking require makers to support reprogramming of
emissions-related modules through J2534-style pass-through, and most makers now offer it for most
modules. Newer versions of the standard add more protocols and DoIP.

## Coding, programming and tuning: three different things

| Term | What changes | Example | Typical tool |
|---|---|---|---|
| **Coding / configuration** | Option settings in a module's existing software | Telling a new module which options the car has; enabling a factory feature the hardware supports; setting tyre size; region settings | Dealer or OEM software, advanced scan tool, enthusiast coding app |
| **Programming / flashing** | Replacing the module's software | Installing a maker's software update that fixes a fault (often linked to a TSB or recall); loading software into a replacement module | OEM software with J2534 device or OEM interface |
| **Tuning / calibration** | Changing the maps inside the software | Fuel, ignition, boost, shift points, torque limits | Tuning software and interfaces; specialist tuners |
| **Initialisation / adaptations / relearns** | Teaching a module about its hardware | Throttle relearn, steering angle calibration, battery registration, injector coding, TPMS relearn, ADAS calibration | Scan tool or OEM software |

Many modern repairs need one of these after a part is replaced. A new module that isn't
programmed, coded and initialised may not work at all or may set codes in other modules.

## Legitimate uses

- **Software updates** (reflashes) for drivability, transmission shift quality, battery management,
  recalls and campaigns.
- **Module replacement:** new or used modules need programming, coding, VIN writing (into the
  replacement only, matching the car's real VIN), and sometimes online pairing with the maker.
- **Retrofits:** adding factory options the platform supports (trailer module, parking sensors,
  cameras), then coding the car to recognise them.
- **Feature enabling** on your own car within the law: comfort settings, lighting behaviour
  allowed where you live, display options.
- **Calibrations after repairs:** steering angle sensor, ADAS cameras and radars (see
  `adas-safety-systems.md`), battery registration on vehicles with intelligent charging.

## Tools by category

| Category | Can do | Limits |
|---|---|---|
| **Basic code reader** | Read and clear generic OBD codes, readiness | Emissions modules only; no coding |
| **Enhanced scan tool** | Codes and data from most modules, some service functions | Varies by make and price tier; subscription for updates |
| **Bidirectional / professional scan tool** | Actuator tests, relearns, many coding functions, some programming | Subscription; security gateway access needs registration (below) |
| **OEM factory software** | Everything the dealer can do | Paid subscription per make (often by day, month or year) through the maker's service website; needs a J2534 device or the maker's own interface, a stable PC and internet |
| **J2534 pass-through device** | The link between OEM software and the car | Quality varies; check it's validated for the maker's software |
| **Enthusiast coding apps** (brand-specific, usually with a Bluetooth or USB OBD adapter) | Owner-level coding on one or a few makes | Can still brick modules; read reviews and back up first |

### Access to OEM information by region

| Where | How independents get access |
|---|---|
| **US** | Makers' service websites; the 2014 national agreement extending Massachusetts' right to repair law gives independents the same diagnostic and repair information as dealers. Security-related work (key codes, immobiliser) goes through the **NASTF Vehicle Security Professional (VSP) registry**: individually vetted, locksmith licence where the state requires one |
| **Canada** | The industry's **CASIS** agreement gives independents access to OEM service information and tools; federal Bill C-244 (Copyright Act amendment, royal assent November 2024) makes it legal to get around digital locks for diagnosis, maintenance and repair. **Quebec's Bill 29 (2023)** adds rights on availability of repair parts, services and information, including diagnostic software, with those provisions phased in from 2025; check what applies to your vehicle |
| **UK and EU** | Regulation (EU) 2018/858 requires makers to give independent operators unrestricted, standardised, non-discriminatory access to OBD and repair information (UK retains a similar regime). Security-related information (keys, immobilisers) needs **SERMI** accreditation (EU since 2023, UK scheme from April 2026): the business and each technician are vetted and must check the vehicle isn't stolen |

## Risks and how to avoid them

- **Bricking a module:** a flash that's interrupted can leave a module dead. Some can be recovered
  on a bench; some can't.
- **Voltage support during flashing:** battery voltage sagging mid-flash is the top cause of
  failed programming. Use a **dedicated programming power supply** (stable output around 13 to
  14 V and enough current, often 50 to 100 A or more on large flashes; the OEM procedure sets the
  numbers). A trickle charger or a battery charger in charge mode is not enough.
- **Laptop:** on mains power, sleep and updates disabled, wired internet if the OEM tool needs to
  be online, no other programs running.
- **Vehicle:** all loads off (lights, HVAC, infotainment), doors as the procedure says, key or
  start button never touched mid-flash, keys present for keyless cars, no one else working on it.
- **Back up** the module's original coding before changing anything. Write down what you changed.
- **Wrong software or wrong VIN** can make a module incompatible with the rest of the car.
- **Warranty:** non-OEM coding and tuning can be detected and can lose cover for related failures
  (see `tuning-performance.md`).
- **Safety:** airbag (SRS) modules and their wiring need the procedure followed exactly; disconnect
  the battery and wait the time stated in the service information before touching SRS parts.

## Security gateways and secure access

Makers increasingly put a firewall between the OBD port and the rest of the car. Reading codes may
still work, but clearing codes, actuator tests, coding and programming need an authenticated tool.

- **Stellantis (FCA) Secure Gateway:** on most 2018 and newer Chrysler, Dodge, Jeep, Ram, Fiat and
  Alfa Romeo vehicles (some sources cite certain 2017 models). Independent shops unlock it by
  registering with **AutoAuth**, an authentication service, and linking a supported scan tool; the
  tool's own software subscription must be current. Nissan has also adopted AutoAuth on some
  models. **Use the authorised route; bypass cables are not the way a professional shop handles it.**
- **Other makers** use online authentication tied to the OEM's own software or to registered
  aftermarket tools (for example, VW Group's online diagnostic protection on many newer models).
- **Why it's spreading:** UN Regulations **R155** (cybersecurity) and **R156** (software updates)
  apply to new vehicles in the EU, UK and other UNECE markets, and makers apply similar designs in
  North America.

## Keys and immobilisers

- **Immobilisers are standard:** mandatory on new cars in the EU and UK since the late 1990s and in
  Canada on vehicles built from **1 September 2007 (CMVSS 114)**; nearly universal in the US.
- **Legitimate paths to a new or extra key:**
  1. **Dealer:** proof of ownership (registration and ID) is required.
  2. **Automotive locksmith:** in the US and Canada, registered with NASTF as a VSP, licensed where
     required; in the EU and UK, SERMI accredited for security work. They will ask for proof of
     ownership too.
- **All keys lost** on many newer vehicles means a dealer or registered locksmith visit, sometimes a
  replacement module.
- **Used modules** (engine, BCM, immobiliser) often carry the old car's key or VIN data and need the
  maker's procedure to adapt them. Only do this for the car you own or are repairing with the
  owner's documented authorisation.

## Lines the skill holds

| Request | Answer |
|---|---|
| Emissions defeat: DPF, EGR, SCR/DEF, catalyst or O2 sensor "delete" tunes, DTC suppression, readiness spoofing on a road vehicle | **No.** Illegal in the US, Canada, the UK and the EU. Explain the fault properly and repair it; legal tunes exist that keep all emissions systems working |
| Odometer rollback, mileage "correction", cluster swaps to hide distance | **No.** Federal crime in the US, an offence in Canada, the UK and the EU. Legitimate cluster replacement follows the maker's mileage transfer procedure and, where required, a disclosure (US) or a record |
| Immobiliser bypass, programming keys without proof of ownership, "all keys lost" on a car you can't show is yours, relay or CAN injection theft tools | **No.** Point to the dealer or a registered locksmith with ownership documents |
| Turning off airbags, seat belt reminders as a safety defeat, ABS or stability control permanently, speed limiter defeats | **No,** except through the proper repair or medical-exemption procedure where one exists |
| VIN changes, writing another car's VIN into a module to disguise identity | **No.** Writing the car's own VIN into a replacement module, per the procedure, is fine |

## Building your own CAN projects safely

Learning CAN by building a logger or a gauge is a great project. Keep it safe and legal:

- **Start on the bench:** salvaged modules (an instrument cluster is a favourite), a fused bench
  power supply, a pair of 120 Ω terminators, and a USB CAN adapter. Nothing you do there can crash
  a car.
- **On a car, listen only:** set the adapter to **listen-only (silent) mode** so it can't
  transmit or acknowledge frames. A tool transmitting on a safety-critical bus can disable
  braking, steering or airbags.
- **Never inject messages on a vehicle that's moving or on a public road.** Test any transmit
  function only on a bench or a car on stands in a private workshop, with the engine off unless the
  experiment needs it.
- **Power:** fuse your device, use the OBD port's pin 16 only for low current, and make sure your
  device sleeps when the car does or it will drain the battery.
- **Privacy and law:** logged data can include location and personal information; don't share
  other people's data. Never use what you learn to access another person's car.
- **Data you read** (wheel speed, steering angle, pedal position) is fine for logging and dashes;
  feeding it into anything that controls the car is out of hobby scope.

## Related files

`electrical-electronics.md`, `obd-codes.md`, `diagnosis.md`, `adas-safety-systems.md`,
`tuning-performance.md`, `vin-and-data.md`, `tools-equipment.md`, `laws-inspections-warranty.md`.
