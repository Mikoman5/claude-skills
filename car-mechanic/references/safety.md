# Safety in vehicle work

Last checked: December 2026. The hazards that injure and kill people working on cars, from a
driveway oil change to a busy shop: falling vehicles, hot coolant, fuel and fire, batteries,
hybrid and EV high voltage, airbags, springs, brake dust, solvents and welding, exhaust, refrigerant,
waste fluids, PPE, heavy parts and working alone. It summarizes good practice and the main rules;
the maker's service information for that vehicle and the workplace safety law where you work (OSHA
or a state plan in the US, provincial OHS law in Canada, HSE in the UK, national law in the EU)
come first. **If someone is hurt, trapped or exposed right now, call 911 (North America) or 999 /
112 (UK and EU) first.**

## The first minute

| Situation | Do now | Don't |
|---|---|---|
| **Car fell on someone** | Call 911/999/112. If you can lift it safely with a jack (or several people) **without** risking a second fall, do it, then stand it on stands. Keep the person still if a spine injury is possible | Don't put your own body under an unsupported car |
| **Fire** (fuel, wiring, in the shop) | Shout, get people out, call the fire service. Small fire with a clear exit behind you: ABC extinguisher at the base, sweep. Disconnect the battery only if it's safe | Don't open a hood fully on an engine fire (air feeds it); don't fight a fire growing beyond a single extinguisher |
| **Scald from coolant** | Cool the burn under cool running water for 20 minutes; remove rings and wet clothing around it; get care for large or facial burns | No ice, no butter |
| **Battery acid or brake fluid in the eyes** | Flush with clean water for at least 15 minutes (eyewash, hose on low), then medical care | Don't rub |
| **Electric shock (hybrid/EV high voltage)** | Don't touch the person while they may still be in contact. Use an insulated rescue hook or dry non-conductive object to pull them free only if trained; call for help; CPR/AED | Don't assume it's off because the car is off |
| **Exhaust exposure** (headache, dizziness, nausea) | Everyone into fresh air, engine off, call 911/999/112 for symptoms | Don't go back in to finish the job |
| **Phosgene exposure** suspected (sweet or musty "new hay" smell, coughing after welding near solvent) | Leave, fresh air, **get medical care even if you feel better**: lung damage can appear hours later | Don't wait it out |

## Lifting: jacks, stands and chocks

The full rules are in `tools-equipment.md`. The short version:

- Level, hard ground. Chock the wheels staying down. Lift at the maker's points.
- **Stands under the car before any part of you goes under it.** Never rely on a jack. Shake test.
- Removing wheels, engines, transmissions or axles changes the balance: re-check.
- On a two-post lift, raise a few centimetres, shake test, then lift; lower onto the locks.

## Hot cooling systems

- **Never open the radiator cap or reservoir cap on a hot engine.** The system runs at about
  **100 to 140 kPa (15 to 20 psi)** above atmosphere, so coolant is above 100 °C (212 °F) without
  boiling. Releasing the pressure lets it flash to steam and spray. Wait until the upper hose is
  cool and soft, at least 30 minutes and often longer. Then cover the cap with a thick rag and turn
  it slowly to the first stop to vent.
- Electric fans can start with the engine off and the key out. Keep hands clear or unplug the fan.
- Exhaust manifolds, turbochargers and catalytic converters stay hot enough to burn skin and
  ignite fuel for a long time after shutdown.

## Fuel and fire

- **Petrol vapour is heavier than air** and flows along floors to a water heater pilot, a light
  switch or a grinder. Work outdoors or with strong ventilation; no ignition sources within
  several metres.
- **Relieve fuel pressure** before opening lines (service information method: pump fuse or relay
  out and run the engine until it stalls, or a test-port valve). Direct-injection high-pressure
  lines run at very high pressure: follow the procedure exactly.
- **Draining a tank**: use an approved fuel container and a transfer pump designed for fuel
  (hand-operated or explosion-proof electric), bonded and grounded. Never a shop vac, never a
  standard electric pump, never into an open pan. Disconnect the battery first.
- **Diesel** is less volatile but still burns; leaking injector lines on a running diesel can
  inject fuel under the skin (an injection injury is a surgical emergency even if it looks small).
- **Extinguishers**: in North America, carry and stock **Class ABC dry chemical** (B is
  flammable liquids, C is energized electrical). In the UK and EU, B is also flammable liquids
  (electrical isn't a separate class; look for the electrical symbol); dry powder ABC is the usual
  vehicle extinguisher, foam for liquid fires in workshops. **Lithium-ion EV battery fires need
  large amounts of water from the fire service**: get away and call them.
- Oily rags can self-heat and ignite: keep them in a closed metal can, empty it daily.
- Don't weld, grind or use a torch near fuel lines, tanks, the EVAP canister or fresh brake cleaner.

## 12 V batteries

- Lead-acid batteries vent **hydrogen**, especially while charging or after hard cranking. A spark
  at the terminals can make the battery explode and spray acid. Eye protection every time.
- **Disconnect negative first, reconnect it last.** A wrench touching the body while on the
  positive terminal is a dead short.
- Charge in a ventilated area, charger off before connecting or disconnecting the clamps.
- **Jump-start order**: (1) red to the dead battery's **+**; (2) red to the good battery's **+**;
  (3) black to the good battery's **−**; (4) black to an **unpainted metal ground on the dead car,
  away from the battery** (or the maker's marked ground point). Remove in reverse. Check the
  owner's manual: many cars have remote jump terminals under the hood. A frozen battery (bulging
  case, ice) must never be jumped or charged. See `emergencies-roadside.md` for hybrids and EVs.
- Sulphuric acid burns skin and clothing; neutralize spills with baking soda and water.
- Lithium 12 V and start-stop AGM batteries need the matching charger mode.

## Hybrid and EV high voltage

High-voltage systems run from about **48 V** (mild hybrids; below the usual 60 V DC hazard
threshold but still a serious arc and burn risk) to about **200 to 900 V DC** on full hybrids and
EVs. **That is enough to kill.** Capacitors in the inverter can stay charged after shutdown.

- **Orange cables and orange-labelled parts are high voltage.** Don't cut, probe or unplug them
  without training.
- **De-energize per the maker**: ignition off and key away (proximity keys out of range),
  12 V battery disconnected, **service disconnect** (plug, switch or first-responder cut loop)
  removed and kept in your pocket, then **wait the maker's time for the capacitors to discharge**
  (commonly **5 to 10 minutes**, sometimes longer), then **verify zero voltage** with a CAT III
  1000 V meter, checked on a known live source before and after (live-dead-live).
- **PPE**: insulated **Class 0 rubber gloves** (rated 1,000 V AC / 1,500 V DC) with leather
  protectors, air-tested for holes before each use and re-certified on schedule; face shield for
  live work; insulated tools; no jewellery. Barriers and "high voltage" signs around the car.
- **Crash-damaged EVs**: the battery can go into thermal runaway hours or days later. Park damaged
  EVs outdoors, at least 15 m (50 ft) from buildings and other vehicles, as many fire services
  advise; follow the maker's emergency response guide.
- **Lifting EVs**: only at points that avoid the battery pack.

### Training and certification

| Where | What exists |
|---|---|
| **US** | No federal licence for EV work. OSHA's electrical safety rules apply to employers; **NFPA 70E** (electrical safe work practices) is the reference; the **ASE L3** (light duty hybrid/electric specialist) is a voluntary certification. Maker training for dealer techs |
| **Canada** | No national EV licence. Provincial OHS law makes the employer responsible for training and safe work; **CSA Z462** (Canada's workplace electrical safety standard) is the reference. Automotive service technician (310S) is a compulsory trade in some provinces (Ontario, for example) and not others. Colleges and makers run hybrid/EV courses |
| **UK** | **IMI qualifications at levels 1 to 4** (level 1 awareness, level 2 routine maintenance, level 3 repair and component replacement, level 4 diagnosis and live working) and **IMI TechSafe** recognition. Not a legal licence, but employers use them to show competence under health and safety law |
| **EU** | National schemes; for example Germany's DGUV 209-093 qualification levels for high-voltage vehicle work. Check the country |

**This skill explains high-voltage safety but treats work on HV components as trained-technician
work.** For DIY owners: the 12 V battery, tyres, brakes (some EVs need a brake service mode), cabin
filter and wipers are fine; orange cables are not.

## Airbags and SRS

- An airbag module deploys in milliseconds with enough force to break bones and blind. Seat belt
  pretensioners are pyrotechnic too.
- **Before working on or near SRS parts** (steering wheel, dash, seats, pillars, roof lining,
  clockspring, some bumper sensors): ignition off, **disconnect the 12 V negative**, insulate the
  cable end, then **wait the maker's time** for the backup capacitor to discharge. Times range
  from about **1 minute to 10 minutes** depending on the vehicle; if you don't have the figure,
  wait at least 10 minutes. Some makers also require the yellow SRS connectors to be unplugged in
  a set order.
- **Don't probe SRS circuits with a test light or ordinary ohmmeter**; use the maker's procedure
  and scan tool. Yellow connectors and harnesses mean SRS.
- **Live (undeployed) modules**: carry with the trim cover facing **away** from your body; store
  **trim side up**, on a flat surface, away from heat, sparks and electrical sources; never stack
  things on them. Shipping live modules is regulated as dangerous goods.
- **Deployed modules**: wear gloves and eye protection; residue can irritate skin and eyes.
- **Never disable airbags** except as part of a proper repair procedure, and never install a
  counterfeit or unapproved module. A few jurisdictions allow an on/off switch for medical or
  child-seat reasons through an approved process (for example, NHTSA authorization in the US).
  Check recalls: some inflators are under recall and **must not be used** (see `makes-models.md`).

## Springs and struts

- A coil spring on a strut holds hundreds to thousands of kilograms of force. Use a proper
  compressor (see `tools-equipment.md`) and never unbolt the strut top nut with the spring
  uncompressed.
- **Air suspension** holds pressure: deflate per the service information before removing
  components; some systems need a scan tool.
- Torsion bars, leaf springs, hood and hatch gas struts, and clutch springs all store energy.
  Support parts before releasing them; don't heat gas struts.

## Brake dust and asbestos

- **Asbestos** was used in drum brake shoes, disc pads, clutch discs and gaskets for decades. Most
  new parts are asbestos-free, but **old cars, classics and some imported aftermarket parts** may
  still contain it. Canada banned the import, sale and use of asbestos products from **30 December
  2018**; the US EPA's March 2024 rule restricts remaining asbestos uses including some vehicle friction
  products (the rule is under court challenge: check its status); the UK banned asbestos in 1999 and the EU
  from 2005. Existing parts on vehicles are still out there.
- **Never blow out brakes with compressed air, and never dry brush or dry sweep.** Use a wet
  method (low-pressure aqueous cleaner and a catch basin) or an enclosed HEPA vacuum system.
  This is OSHA's required practice for shops (29 CFR 1910.1001 Appendix F) and good practice for
  everyone.
- Wear a respirator (at least a P100 / FFP3 class) if dust is unavoidable. Wash hands; don't take
  dusty clothes home.
- Ordinary non-asbestos brake dust still contains metals and fine particles; the same habits apply.

## Brake cleaner, solvents and welding

- **Chlorinated brake cleaner** (containing tetrachloroethylene, also called perchloroethylene)
  breaks down into **phosgene**, a poison gas that damages the lungs, when exposed to open
  flame, a welding arc or very hot metal (check the product's safety data sheet). **Welding, grinding, cutting with a torch or even a hot exhaust
  on parts wet with chlorinated cleaner can produce it.** UV from arc welding can also break down
  vapour in the air nearby.
  - Use **non-chlorinated** brake cleaner around any heat, and let parts dry completely.
  - **Never weld or torch near solvent tanks or freshly cleaned parts**; ventilate.
  - Check the label or Safety Data Sheet; chlorinated products are still sold.
- Non-chlorinated brake cleaners are **extremely flammable**: no smoking, no sparks, don't spray
  on hot parts.
- **Galvanized metal** welding fumes (zinc) cause metal fume fever; ventilate and use a respirator.
- Gloves (nitrile) for solvents, oils and fuels: skin absorbs them.

## Exhaust and carbon monoxide

- **Never run an engine in a closed garage**, not even "for a minute" or with the door partly
  open. CO is invisible and odourless and kills quickly. Use an **exhaust extraction hose** to the
  outside, and a CO alarm in any garage attached to a home or used as a shop.
- A hybrid in "Ready" mode can start its engine without warning. Shut it down fully.
- Diesel exhaust is a carcinogen; extraction hoses are standard in shops.

## Refrigerant

- Liquid refrigerant leaving a hose or fitting boils at about **−26 °C (−15 °F)** (R-134a) or
  about **−29 °C (−21 °F)** (R-1234yf) and causes **frostbite and eye damage**. Safety glasses and
  gloves on every A/C job.
- **R-1234yf is mildly flammable** (class A2L); its combustion products include hydrogen fluoride.
  Use equipment approved for it, no open flames.
- Venting refrigerant is illegal in the US, Canada, the UK and the EU; recovery requires
  certified technicians and equipment (US EPA Section 609, Canadian provincial certification,
  UK/EU F-gas mobile A/C training). See `cooling-heating-ac.md`.

## Used oil, coolant and other wastes

- **Ethylene glycol coolant is poisonous**: it tastes sweet and small amounts kill cats and dogs
  and harm children. Clean spills at once (absorbent, then wash), store coolant sealed and out of
  reach. Propylene glycol coolants are less toxic but still shouldn't be swallowed.
- **Used engine oil** contains compounds linked to skin cancer: wear nitrile gloves, wash skin.
- **Never pour fluids on the ground, down drains or in household trash.** Most auto parts stores,
  municipal eco-centres (écocentres in Quebec) and garages take used oil, filters, antifreeze and
  batteries free. Quebec's SOGHU program runs used-oil, filter and antifreeze collection; other
  provinces and US states have their own programs. Shops are regulated waste generators.
- Batteries: return to the retailer (core charge) or a collection point.

## PPE basics

| Task | Minimum |
|---|---|
| Everything under a car or near fluids | **Safety glasses** (side shields) |
| Grinding, cutting, chiselling, pressing | Face shield over safety glasses |
| Oils, fuels, solvents, coolant | Nitrile gloves |
| Brake and clutch work | Gloves, wet methods, respirator if dust possible |
| Lifting heavy parts, wheel work | Safety boots (CSA Z195 / ASTM F2413 / EN ISO 20345) |
| Air tools, impact wrenches, grinders | Hearing protection |
| Welding | Helmet (auto-darkening), flame-resistant clothing, gloves, ventilation |
| Hybrid and EV high voltage | Class 0 insulated gloves with leather protectors, face shield, insulated tools |
| Spraying paint or isocyanate products | Supplied-air or appropriate respirator, fit-tested (see `body-paint-rust.md`) |

Loose clothing, long hair, rings and watches catch on belts and fans; metal jewellery shorts out
batteries and high-voltage circuits.

## Heavy parts

- **Use the right lifting aid**: transmission jack, engine hoist, wheel dolly, brake rotor and
  drum handling with two hands. A truck wheel and tyre can weigh 40 to 70 kg (90 to 150 lb).
- Lift with legs, keep the load close, no twisting; get a second person or a mechanical aid for
  anything heavy or awkward.
- Support components before removing the last bolt (transmissions, subframes, exhaust, fuel tanks,
  driveshafts).

## Working alone

- In a driveway or a one-person shop, **someone should know you're under a car** and when to check
  on you. Keep a phone within reach while you're under it (not in the other room).
- Don't do the highest-risk jobs alone: spring compression on unfamiliar setups, lifting engines,
  high-voltage work, fuel tank removal.
- Several provinces (BC and Alberta among them) have specific working-alone rules for employers,
  with check-in procedures; elsewhere in Canada and the US the employer's general duty covers it.

Related: `tools-equipment.md`, `emergencies-roadside.md`, `ev-hybrid.md`,
`brakes-steering-suspension.md`, `cooling-heating-ac.md`, `adas-safety-systems.md`,
`shop-business.md`.
