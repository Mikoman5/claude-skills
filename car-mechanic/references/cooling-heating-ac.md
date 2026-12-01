# Cooling, heating and air conditioning: overheating, no heat, A/C and refrigerant law

Last checked: December 2026. The cooling system (thermostat, water pump, radiator, fans, coolant,
bleeding, caps), a step-by-step overheating diagnosis, heater faults, and automotive air
conditioning: R-134a versus R-1234yf, leak finding, compressors, and the law on who may handle
refrigerant in Canada (Quebec in detail), the US, the UK and the EU. Typical values only; coolant
type, capacities, cap ratings, refrigerant charge and oil type come from the under-hood labels and
the service information for that VIN. EV and hybrid thermal systems and electric compressors are
covered further in `ev-hybrid.md`.

**Hot cooling systems scald.** At operating temperature the coolant is above its open-air boiling
point and held liquid only by pressure. **Never open the cap or reservoir on a hot engine.** Wait
until the upper hose is soft and cool (often 30 minutes or more), cover the cap with a thick rag,
turn it to the first stop to vent, then remove it. Electric fans can start with the key off: keep
hands, hair and sleeves away. Coolant (ethylene glycol) is poisonous and sweet-tasting to children
and pets; clean up spills and recycle it.

## How the cooling system works

| Part | Job | Typical failure |
|---|---|---|
| Thermostat | stays shut until the engine reaches temperature, then opens to the radiator. Typical opening **82 to 95 °C (180 to 203 °F)**; some electronically mapped units run hotter at light load | stuck open (slow warm-up, weak heat, P0128), stuck shut (fast overheat with a cool radiator) |
| Water pump | circulates coolant; belt, timing-belt, or electric driven | leak at the weep hole, bearing noise or play, eroded or slipping impeller, electric pump failure (codes, overheating) |
| Radiator | sheds heat to the air | external clogging (bugs, debris), internal clogging, plastic tank cracks |
| Fans | pull air when the car is slow or the A/C is on | relay, fan control module, motor, wiring, temperature input |
| Pressure cap | raises boiling point. Typical ratings **90 to 140 kPa (13 to 20 psi)** | weak seal lets coolant boil and escape; test it on a cap adapter |
| Reservoir or expansion tank | holds expansion; on pressurised tanks it carries the cap | cracks, especially plastic tanks with age |
| Heater core | small radiator for cabin heat | clogs, leaks (sweet smell, fogged windows, wet floor) |

**Pressure and boiling point:** each 7 kPa (1 psi) of pressure raises the boiling point roughly
1.7 °C (3 °F). A 50/50 glycol mix under about 100 kPa (15 psi) boils near **129 °C (265 °F)** instead
of about 106 °C (223 °F) at open air. A weak cap is a common cause of "overheating" on a hot day.

## Coolant types and mixing

| Family | Typical use | Notes |
|---|---|---|
| IAT (inorganic, silicates) | older North American vehicles | short life, usually 2 years or about 50,000 km (30,000 miles) |
| OAT (organic acid) | many GM, VW and others | long life; some brands sold under specific OEM specs |
| HOAT (hybrid: organic plus silicate or phosphate) | many Ford, Chrysler, European | several variants with different additives |
| P-HOAT (phosphated) | many Asian makers | low or no silicate |
| Si-OAT and other newer long-life types | many current European | strict OEM specs |

- **Colour means nothing reliable.** Makers dye coolants many colours, and the same colour can be
  different chemistry. Go by the **specification** on the reservoir or in the manual.
- **Mixing** types usually doesn't cause instant damage but cuts protection life; some mixtures form
  gel or sludge. If the history is unknown, drain and refill (or flush) with the correct type.
- "Universal" coolants claim to mix with everything. They may be acceptable for a top-up; for a
  refill, use one listed for the OEM spec.
- Mix with **distilled or deionised water**, usually 50/50. A 50/50 mix protects to about **-37 °C
  (-34 °F)**; around 60 percent glycol to about -50 °C (-58 °F). **Don't go above about 70 percent**
  glycol; protection gets worse and heat transfer drops. Check with a refractometer.
- Hybrids and EVs may have separate low-temperature loops with special low-conductivity coolant.
  Use exactly what the label says.

## Filling and bleeding air

Air pockets cause overheating, no heat, gurgling behind the dash and erratic gauge readings.

1. Engine cold. Open any **bleed screws** the maker lists (often on the thermostat housing, heater
   hoses or the top of the radiator).
2. Best method: a **vacuum fill tool** on the reservoir, run from shop air. It pulls the system to
   vacuum (commonly around 85 kPa, 25 inHg), which also tests for leaks if the vacuum holds, then
   draws coolant in with no air.
3. Without one: a **spill-free funnel** on the filler, heater on full hot, engine idling, squeeze the
   upper hose, close bleed screws as solid coolant comes out, and run to fan cycle with the funnel
   fitted. Some vehicles need the front raised or a scan-tool **bleed procedure** that runs electric
   pumps and opens valves.
4. Recheck the level cold after the first drive or two.

## Overheating: a diagnosis tree

Start with the simple and visible; most overheating is low coolant from a leak.

| Step | Check | If yes |
|---|---|---|
| 1 | **Coolant level low** (cold engine)? | find the leak: pressure test (cap rating, engine cold), look for dried coolant crust, check under the car after sitting, check heater core (wet carpet, fog). No visible leak = head gasket tests (`engine-mechanical.md`) |
| 2 | Overheats **at idle or in traffic**, fine at highway speed? | fans: do they run when hot and with A/C on? Test the relay, fuse, motor, module; check the radiator fins aren't blocked; check the A/C condenser in front isn't packed with debris |
| 3 | Overheats **at highway speed or under load**, fine at idle? | radiator internally clogged (feel for cold spots after a run), weak water pump impeller, collapsed lower hose, missing air dam or shroud, head gasket |
| 4 | **Overheats quickly** from cold, upper hose stays cool? | thermostat stuck shut, air lock, failed pump |
| 5 | **Gauge high but the engine isn't** (no boiling, hoses normal)? | sensor or gauge fault; compare with scan-tool coolant temperature and an infrared thermometer on the thermostat housing |
| 6 | **Bubbles in the reservoir**, hoses hard soon after start, coolant pushed out of the overflow? | combustion leak: block test or gas analyser (`engine-mechanical.md`) |
| 7 | Only when towing or in hot weather, all else fine? | marginal radiator or fan, weak cap, low coolant concentration, wrong mix; consider a towing cooling package |

**If the engine overheats while driving:** turn off the A/C, turn the heater to full hot and the fan
to high (it pulls heat out), pull over safely and shut off. Don't open the cap hot. Driving on into
the red risks a head gasket, warped head or seized engine; see `emergencies-roadside.md`.

## Heater problems

| Problem | Causes |
|---|---|
| **No heat**, engine reaches temperature | low coolant (the heater core is often the highest point and loses coolant first), **air pocket**, **clogged heater core** (inlet hose hot, outlet hose cool), failed **blend door actuator** (clicking behind the dash, or one side hot and the other cold on dual-zone), heater control valve (some vehicles), weak water pump |
| Weak heat, slow warm-up, gauge stays low | **thermostat stuck open** (often sets P0128) |
| Heat only at higher rpm | low coolant or a weak water pump |
| Heat only when driving | air pocket, low coolant |
| Sweet smell, fogged windows, damp front carpet | **heater core leak**; don't ignore it: coolant fog is unpleasant to breathe and coats the glass |
| No airflow at all | blower motor, resistor or control module, fuse; a clogged **cabin air filter** cuts airflow a lot |

**Blend door actuators:** many can be recalibrated by a scan tool or a key-cycle procedure after
replacement; without it they can stop in the wrong place.

**Heater core flushing:** back-flushing with water through the two hoses (gentle pressure, never
full shop air) clears some clogs. Chemical flushes help sometimes. Replacement often means removing
the dash: a big job, and on vehicles with airbags in the dash it means following the airbag
disarming procedure (`adas-safety-systems.md`, `safety.md`).

## Air conditioning basics

The A/C moves heat out of the cabin using a refrigerant that boils in the **evaporator** (cold, inside
the dash), is compressed by the **compressor**, gives off heat in the **condenser** (in front of the
radiator) and drops pressure through an **expansion valve (TXV)** or **orifice tube**. A
**receiver-drier** (TXV systems) or **accumulator** (orifice systems) holds desiccant.

**R-134a or R-1234yf, and how to tell:**

| | R-134a | R-1234yf |
|---|---|---|
| Used in | most vehicles from the mid-1990s to the mid to late 2010s | most new vehicles since about 2017 in the EU (required for all new cars and light vans from 1 January 2017 under the EU MAC Directive's GWP 150 limit) and increasingly across North America over the same period |
| Global warming potential | about 1,430 | under 1 |
| Flammability | non-flammable (A1) | **mildly flammable (A2L)**; needs dedicated equipment and procedures |
| Service ports | R-134a quick couplers | **different, non-interchangeable** couplers |

**How to tell:** read the **under-hood A/C label** (refrigerant type, charge weight, oil type), look at
the service port fittings, and in a shop use a **refrigerant identifier** before connecting any
machine. Never mix refrigerants and never convert an R-1234yf system to R-134a: it contaminates
recovery equipment and breaks the vehicle's certification.

**Why DIY recharge cans are risky:**
- A/C systems are charged **by weight**, often only 350 to 800 g (12 to 28 oz). The gauge on a can
  reads low-side pressure only and can't tell you the charge. Overcharging gives poor cooling, high
  head pressure and compressor damage.
- Low refrigerant means **a leak**. A can tops it up; it doesn't fix it, and some jurisdictions restrict
  recharging a system known to leak without repairing it (check the local rule).
- Cans with **sealer** can clog the expansion valve and orifice, and contaminate a shop's recovery
  machine (many shops test for sealer and refuse or charge for the cleanup).
- Some products contain hydrocarbons (propane or isobutane blends). The US EPA lists these as
  unacceptable for car A/C, and they turn a cabin leak into a fire risk.
- Wrong or extra oil, and air or moisture let in by careless connection, shorten compressor life.

A professional service recovers what is in the system (weighs it), pulls a deep vacuum to boil off
moisture (commonly below about 1,000 microns, 133 Pa, then a hold test), and recharges the exact
weight with the right oil.

## Leak finding

| Method | Notes |
|---|---|
| **UV dye** plus a UV lamp and glasses | the most common; use only dye approved for that system (R-1234yf and EV systems are particular) |
| Electronic leak detector | sniff slowly **below** fittings (refrigerant is heavier than air); good for evaporators via the drain or a vent |
| Nitrogen pressure test | with an empty system, regulated dry nitrogen (often to **about 1,000 to 1,400 kPa, 150 to 200 psi**, within the system and tool limits) and soapy water or a pressure-drop watch; a nitrogen-hydrogen trace gas mix with a matching detector finds tiny leaks |
| Visual | oily, dirty spots at fittings, condenser damage from stones, compressor shaft seal |

**Never pressure-test with shop air or oxygen.** Oxygen with oil can explode; shop air adds moisture.

## Compressors and clutches

| Symptom | Check |
|---|---|
| Clutch doesn't engage | fuse, relay, low-pressure switch (system empty), clutch coil resistance, clutch air gap, commands from the ECU or HVAC module |
| Clutch cycles rapidly | low charge, faulty pressure switch or sensor |
| Clutch engages, no cold air | low charge, blend door, compressor not pumping (compare high and low pressures), failed expansion valve |
| Noise when A/C on | compressor bearing or internals; clutch bearing noise is present with A/C off too |
| Clutchless variable compressor not cooling | **control valve** (electronic, commanded by duty cycle); check the command in live data |

- Clutch air gap is set by shims; typical specs are tenths of a millimetre (a few thousandths of an
  inch). Check the service information.
- **Compressor failure with debris ("black death")** contaminates the whole system. The repair is a
  new compressor plus a new receiver-drier or accumulator, a new orifice tube or TXV, flushing the
  lines and evaporator, and usually a **new condenser** (parallel-flow condensers can't be flushed
  clean). Skipping this kills the new compressor; many compressor warranties require it.
- Add the **correct oil type and amount** (PAG of a specific viscosity, or POE in many electric
  compressors). Wrong oil in a high-voltage electric compressor can compromise its insulation;
  hybrid and EV A/C service needs equipment rated for it (`ev-hybrid.md`).

## Refrigerant law by country

**Venting refrigerant to the air is illegal in all four regions.** Every system is recovered with
certified equipment before it is opened.

| Where | Who may service vehicle A/C | Rules to know |
|---|---|---|
| **US** | Anyone repairing or servicing motor vehicle A/C **for payment** must be certified under **Clean Air Act Section 609** through an EPA-approved programme, and use approved recovery equipment (SAE standards for each refrigerant) | Venting is prohibited. Small cans (2 lb or less) of HFC refrigerant made since 1 January 2018 must have a **self-sealing valve**; those can still be sold to DIYers, but larger containers are restricted to certified technicians. Some states go further (California and Washington restrict small cans) |
| **Canada, federal** | The **Federal Halocarbon Regulations, 2022** cover only federal works, federal and Indigenous lands, and federally owned systems | Release is prohibited. Everywhere else, the **province** regulates handling and training |
| **Quebec** | Under the **Regulation respecting halocarbons (Q-2, r. 29)**, anyone who installs, maintains, repairs or dismantles a halocarbon A/C unit, or charges, transfers or drains its refrigerant, needs the **environmental qualification certificate in halocarbons (certificat H)**, issued through the ministère du Travail, de l'Emploi et de la Solidarité sociale. Automobile and heavy-vehicle mechanics and body repairers are among the trades listed. **Only certificate holders may buy halocarbons for these units** | Training via a school service centre or the EnviroCompétences distance course, then a 1-hour, 25-question exam (70 percent to pass); the certificate doesn't expire. The regulation has a section on vehicle air conditioning; check the current consolidated text on LégisQuébec for vehicle-specific rules |
| **Ontario** | **O. Reg. 463/10** (Ozone Depleting Substances and Other Halocarbons) under the Environmental Protection Act requires certification for people servicing equipment | Check the current text and the recognised course |
| Other provinces | Each has its own halocarbon or ozone-depleting substance regulation and recognised training | Check the province |
| **UK** | Anyone working on and handling F-gas in A/C on **passenger vehicles with 8 seats or fewer and goods vehicles under 3,500 kg** needs a personal **mobile air conditioning (MAC) qualification** from an approved body (retained Regulation 307/2008). A company F-gas certificate isn't required for car and van MAC work | Refrigerant must be recovered before the vehicle is scrapped or the system opened. The Environment Agency handles F-gas questions |
| **EU** | Under the **F-gas Regulation (EU) 2024/573** (applying since 11 March 2024), personnel handling MAC refrigerant need a training attestation; the training rules for mobile equipment were updated by Implementing Regulation (EU) 2025/1893, applying from 17 September 2025 | The MAC Directive bans refrigerants with GWP over 150 in new cars and light vans. National rules apply on top; check the member state |

In the US, new light vehicles can no longer use R-134a under EPA rules (SNAP, and the 2023 AIM Act
technology transitions rule); existing R-134a vehicles can still be serviced with it. For a
specific vehicle class or model year, check EPA's SNAP pages.

## Safety for A/C work

- Liquid refrigerant causes **frostbite** and eye injury: wear safety glasses and gloves; never point
  a hose at anyone.
- Refrigerant in an enclosed space displaces oxygen; heated R-134a and R-1234yf can form toxic
  decomposition products (hydrogen fluoride), so no welding, brazing or flames on charged lines.
- R-1234yf is mildly flammable: keep ignition sources away, use equipment certified for it.
- Electric compressors on hybrids and EVs run at high voltage; follow the HV disable procedure and
  wear rated gloves (`ev-hybrid.md`).
