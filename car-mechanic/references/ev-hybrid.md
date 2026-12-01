# EVs and hybrids: types, high-voltage safety, batteries, charging and maintenance

Last checked: December 2026. Hybrid and electric vehicles for owners, DIYers and technicians:
the types, high-voltage (HV) safety and who may work on it, the 12 V battery in an EV, HV battery
health and warranties, charging levels and connectors, home chargers, cold weather, brakes, thermal
management, maintenance, towing, jump-starting and fire. **This file does not teach live HV work.**
Anything past the orange cables belongs to a trained, equipped technician following the maker's
procedure for that VIN.

## Types

| Type | What it is | HV system | Plugs in? |
|---|---|---|---|
| **MHEV (mild hybrid)** | Belt or crank starter-generator assists the engine, powers stop-start and recovers braking energy | Usually **48 V** (some older 12 V or 100+ V systems) | No |
| **HEV (full hybrid)** | Engine plus electric motor(s); can move on electric alone briefly | Commonly 100 to 650 V | No |
| **PHEV (plug-in hybrid)** | Bigger battery, real electric range (often 30 to 100 km / 20 to 60 miles), engine for longer trips | Commonly 300 to 400 V | Yes |
| **BEV (battery electric)** | Battery and motor(s) only | Commonly **400 V**, more and more **800 V** class | Yes |
| **FCEV (fuel cell)** | Hydrogen fuel cell makes electricity; small buffer battery | HV, plus hydrogen at up to about 700 bar (10,000 psi) | Refuels with hydrogen |

**48 V** is below the usual HV threshold (60 V DC) but can still arc and burn. Treat it with
respect and follow the procedure.

## High-voltage safety

**Anything above 60 V DC or 30 V AC is classed as high voltage in vehicles.** An EV pack can kill
instantly and hold its charge after a crash or with the car "off".

### Rules for everyone

- **Orange cables and orange-labelled parts are HV.** Don't cut, probe, unplug or pierce them.
  Don't drill or weld near them.
- **"Off" isn't safe.** The pack stays charged. Capacitors in the inverter hold charge for minutes
  after shutdown.
- **No touching a damaged pack, leaking coolant near the pack, or a car after a hard hit to the
  underside** until a trained person has checked it.
- Cars may start or move silently. Key or card well away (out of range) before working, and the
  car in Park with the parking brake on.
- Pacemaker and implanted-device users: follow the maker's advice around motors and charging.

### What a trained technician does (in outline)

1. **Isolate:** power off, key away, disconnect the 12 V battery, then remove the **service plug /
   service disconnect** (or follow the maker's isolation steps), lock it out and keep it in your
   pocket.
2. **Wait** the maker's time for capacitors to discharge (commonly 5 to 10 minutes or more).
3. **Verify zero voltage** with a **CAT III 1000 V (or higher) rated meter** and insulated leads:
   test the meter on a known source, test the circuit between all points per the procedure, then
   test the meter again ("live-dead-live").
4. **PPE:** **Class 0 rubber insulating gloves** (rated for **1,000 V AC / 1,500 V DC** maximum use)
   with leather protectors over them, inspected and air-tested before each use, and electrically
   retested at intervals (US practice under ASTM F496 is every 6 months once issued). Face shield
   and arc-rated clothing where the procedure calls for them. Insulated tools rated 1000 V.
5. **Barrier and sign** the car; a second trained person nearby with an insulated rescue hook for
   HV work.

### Who may work on HV systems

| Where | Position |
|---|---|
| **UK** | No licence by law, but employers must control the risk under electricity at work rules. The **IMI** sets the industry levels: **Level 2** (routine maintenance, safe isolation and reinstatement; not work on HV parts), **Level 3** (HV system repair and component replacement), **Level 4** (diagnosis, testing and repair, including live work). **IMI TechSafe** recognises the qualified technician. Many insurers and fleets require these |
| **US** | No federal EV technician licence. Employers must protect workers from electrical hazards (OSHA), and NFPA 70E is the common workplace electrical safety standard. **ASE L3** (Light Duty Hybrid/Electric Vehicle Specialist) is the common certification; carmakers require their own training for dealer techs |
| **Canada** | No national EV licence. Provincial OHS law applies to employers; colleges and carmakers run HV training. In Quebec, CNESST rules on electrical hazards apply to the shop |
| **EU** | Many countries require HV training for anyone working on HV systems. **Germany** follows the DGUV information 209-093 qualification levels, and others have similar schemes |

**For a DIYer:** tyres, wipers, cabin filter, 12 V battery (per the manual), washer fluid, brake pad
inspection and other non-HV jobs are fine. HV components, the pack, the inverter, the onboard
charger, the HV cables and the HV coolant circuits on some cars are not DIY work.

## The 12 V battery in an EV or hybrid

- **It boots the car.** The 12 V battery powers the computers and closes the HV contactors. A flat
  12 V means the car won't "start" or unlock, even with a full HV pack.
- It's charged from the HV pack through a DC-DC converter, usually only while the car is awake or
  charging. Cars that sit for weeks can flatten it.
- Many EVs use AGM or **lithium 12 V** batteries. Replace with the specified type; some need
  registration.
- Symptoms of a weak 12 V: warnings everywhere, failure to enter Ready, door handles not presenting,
  random module faults. Test it first (see `electrical-electronics.md`).
- Most EVs and hybrids say: **you may jump-start the car's own 12 V from a booster pack, but don't
  use the EV to jump another car.** Check the manual.

## HV battery health

- **State of health (SOH):** usable capacity now compared with new, as a percentage. Read it with a
  scan tool or app that supports the car, the car's own battery health screen (more cars are adding
  one), or a dealer battery health report.
- **Degradation:** typical packs lose capacity gradually. Many retain 80 to 90% after 8 years of
  normal use; heat, frequent DC fast charging to 100%, and long storage at 100% or near 0% speed it
  up.
- **Test what matters:** SOH, cell voltage spread (one weak module drags the pack), isolation
  faults, and the car's charging history. A range drop alone can be cold weather or tyres.
- **Repairs:** many packs can be repaired by replacing modules, done by trained shops with the
  maker's balancing procedures.

### HV battery warranties

| Where | Rule |
|---|---|
| **Manufacturers (all markets)** | Commonly **8 years / 160,000 km (100,000 miles)** on the HV battery, often with a capacity floor of about **70%**. Read the warranty booklet |
| **US federal** | The Clean Air Act requires **8 years / 80,000 miles** only on "specified major emission control components" (catalytic converter, engine control unit, OBD computer) on gasoline and hybrid vehicles. EPA's 2024 rule for 2027+ models added battery durability monitoring; in February 2026 EPA rescinded its vehicle greenhouse gas standards, and the status of the battery provisions should be checked before relying on them |
| **California and CARB states** | Advanced Clean Cars II requires a battery warranty of **8 years / 100,000 miles** against SOH falling below **70%** (2026 to 2030 models; 75% from 2031). Congress voted to revoke the ACC II waiver in June 2025; California is suing and the status is in court. California also requires longer warranties on hybrid battery and emission parts on some vehicles (check the warranty booklet) |
| **Canada** | No federal battery warranty requirement; manufacturer warranty applies. Quebec's Consumer Protection Act gives extra protection on durability (the "legal warranty") |
| **EU** | **Euro 7** (Regulation (EU) 2024/1257) sets minimum battery durability for EVs and PHEVs, with SOH thresholds over the vehicle's life, starting with new types. EU consumer law gives at least 2 years' conformity guarantee |
| **UK** | Manufacturer warranty plus the Consumer Rights Act |

## Charging

| Level | Supply | Typical rate | Use |
|---|---|---|---|
| **Level 1** | 120 V household outlet (North America) | About 1.4 to 1.9 kW: **5 to 8 km (3 to 5 miles) of range per hour** | Overnight top-up, PHEVs |
| **Level 2** | 240 V (North America) or 230 V single or three-phase (UK, EU) | **3.6 to 19.2 kW** in North America (commonly 7 to 11 kW); **7.4 kW single-phase, 11 or 22 kW three-phase** in Europe | Home and destination charging |
| **DC fast** | Off-board DC charger | **50 to 350 kW**, limited by the car and the battery temperature | Road trips |

### Connectors

| Connector | Where |
|---|---|
| **J1772 (Type 1)** | North America AC charging; older and many current non-Tesla cars |
| **CCS1** | North America DC fast charging (J1772 plus two DC pins) |
| **NACS / SAE J3400** | Tesla's connector, standardised by SAE; most makers in North America are moving to it from 2025. Adapters link CCS1 cars to J3400 chargers and the reverse; use approved adapters only |
| **Type 2 (Mennekes)** | Europe and UK AC charging |
| **CCS2** | Europe and UK DC fast charging (Type 2 plus two DC pins) |
| **CHAdeMO** | Older Nissan Leaf, Mitsubishi and some others; being phased out in North America and Europe |

### Home charger installation

- **Use a licensed electrician and the required permit or notification.** A Level 2 charger is a
  continuous load: the circuit is sized at 125% of the charger current (a 40 A charger on a 50 A
  circuit). See `laws-inspections-warranty.md` and the construction electrical references.
- **Quebec:** electrical work must be done by an RBQ-licensed electrical contractor (master
  electrician, CMEQ member). Hydro-Québec and the government have offered rebates on home chargers;
  check the current programme. Use a charger certified for Canada (CSA, cUL or another accredited
  mark).
- **US:** NEC Article 625 and local permits; listed equipment (UL).
- **UK:** chargers must meet the smart charge point regulations; installation under BS 7671 by a
  competent electrician, notified to building control.
- **EU:** national wiring rules; Type 2 sockets.
- **Don't use extension cords** or adapters on household outlets for regular Level 1 charging, and
  don't charge from an old or warm outlet. Melted outlets are a common fire cause.

## Cold weather (Quebec and other cold places)

- **Range drops in winter.** AAA testing found that at **-7 °C (20 °F)** with the heater on, average
  range fell about **40%** compared with 24 °C (75 °F); without the heater, about 12%. Heat-pump
  cars lose less.
- **Precondition** the cabin and battery while plugged in, using the app or schedule. It warms the
  battery for faster charging and saves range.
- **DC fast charging is slow** on a cold battery. Use the navigation to a fast charger so the car
  warms the pack on the way, if it has that feature.
- Park plugged in when you can. A cold-soaked car at -25 °C (-13 °F) may limit power and regen.
- **Tyres:** winter tyres are required in Quebec from 1 December to 15 March (see
  `brakes-steering-suspension.md`). EVs are heavy; check load index on replacements.

## Regenerative braking and brake corrosion

- Regen does most of the slowing, so friction brakes are used little. **Rotors rust, pads glaze and
  caliper slides seize**, especially with road salt.
- Inspect, clean and lubricate the brakes every year in salt regions. Some cars have a brake
  cleaning mode; occasional firm stops help.
- Brake fluid still absorbs water; change it on schedule.
- Many hybrids and EVs use **brake-by-wire** that can pressurise the brakes by itself. Put it in
  service mode first (see `brakes-steering-suspension.md`).

## Thermal management

- Packs, motors and inverters are cooled by liquid circuits, often several with different
  coolants and a **refrigerant chiller** linked to the A/C. Heat pumps are common.
- **Use the exact coolant specified.** Some HV coolant must have low electrical conductivity; the
  wrong coolant can cause isolation faults.
- Filling and bleeding often needs a scan tool routine to run the pumps and valves, and a vacuum
  filler. A/C service on EVs needs the right oil (non-conductive POE oil for electric compressors);
  the wrong oil can cause isolation faults. See `cooling-heating-ac.md`.

## Inverter, motor and drive unit issues

| Symptom | Possible causes |
|---|---|
| "Isolation fault" / "HV system check" warning | Moisture in a connector, damaged cable, wrong coolant or A/C oil, failing component. Trained diagnosis with an insulation tester |
| Whine or grinding from the drive unit | Bearing or gear wear; check fluid where serviceable |
| Loss of power, reduced power mode | Overheating, cell imbalance, inverter fault, low 12 V |
| Car won't charge | Charge port, onboard charger, charger or cable fault, 12 V state, software. Try another charger first |
| Clunk on take-off | Motor mounts, half shafts |

Many issues are fixed by **software updates** from the maker, over the air or at the dealer. Check
for recalls and service campaigns (see `adas-safety-systems.md` for lookups).

## EV maintenance: less but not zero

| Item | Typical guidance |
|---|---|
| Tyres | Rotate as scheduled; EVs are heavy and torquey, so tyres wear faster |
| Brakes | Inspect and service yearly in salt regions; fluid change per schedule |
| Cabin filter | Yearly or per schedule |
| Coolant | Long intervals on many cars, but check the schedule |
| Reduction gear oil | Some makers specify a change; many say lifetime |
| 12 V battery | Test yearly; replace when weak |
| Suspension and steering | Heavier cars load bushings and ball joints more |
| Wipers, washer fluid, lights | As any car |

**Hybrids** still have an engine: oil changes (often low-viscosity oil), spark plugs, coolant for
the engine and inverter loops, air filters, and sometimes a hybrid battery cooling fan filter that
clogs with pet hair and dust.

## Towing and transport

- **Flatbed is the safe default** for EVs and most hybrids. Towing with drive wheels on the ground
  can spin the motor, generate voltage and overheat or damage it.
- Some cars allow short, slow tows in a transport or tow mode; follow the owner's manual exactly.
- **Damaged EVs:** store **at least 15 m (50 ft)** from buildings and other vehicles where you can,
  outdoors, because a damaged pack can ignite hours or days later. Tow operators follow the maker's
  emergency response guide.

## EV fire: what to do

- **Lithium battery fires** release toxic, flammable gas and can reignite. Water cools the pack;
  ordinary extinguishers won't stop thermal runaway.
- **If you see smoke, hissing, popping or a sweet chemical smell from the battery area:** stop
  safely, get everyone out, move well away (at least 30 m / 100 ft and upwind), and **call 911 /
  999 / 112**. Tell them it's an EV.
- **Don't try to fight it** yourself or go back for belongings. Don't open the hood or trunk.
- **Charging:** if a car or cable overheats at home, stop the charger at the breaker only if it's
  safe to reach, get out and call emergency services.
- First responders use the maker's **emergency response guide** and the rescue sheet (often a QR
  code on the car or a sticker inside the fuel door / B-pillar).
- After any fire, flood or hard underbody hit, have the pack inspected before use. **Flooded EVs**
  (especially in salt water) can ignite days later; keep them outdoors and away from buildings.
