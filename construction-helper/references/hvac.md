# HVAC: sizing, heat pumps, furnaces, ducts, ventilation and combustion safety

Last checked: November 2026. Heating, cooling and ventilation for houses and small buildings in
Canada and the US: how equipment should be sized, heat pumps in cold climates, furnaces and
boilers, ducts, ventilation, combustion safety, licensing for gas and refrigerants, and the
mistakes that cause callbacks. **Gas work and refrigerant handling are licensed trades
everywhere.** Equipment sizing comes from a load calculation, not a rule of thumb. Codes and
programs differ by province, state and city; the local authority has the final word.

## Load calculation first

| Where | Method | What it covers |
|---|---|---|
| US | **ACCA Manual J** (loads), **Manual S** (picking equipment that matches the load), **Manual D** (duct design), **Manual T** (registers and grilles) | Referenced by the IRC and IECC for new homes and many permits |
| Canada | **CSA F280-12** (reaffirmed 2021), "Determining the required capacity of residential space heating and cooling appliances" | Referenced by the NBC (Section 9.33) and provincial codes; many utility and federal rebate programs require an F280 or equivalent calculation by a trained designer |

**Inputs:** design temperatures for the location (cold winter and hot summer design days),
insulation levels, window areas, orientation and type, air leakage (a blower door number if the
house is tested), duct location and leakage, internal gains, occupants. The calculation is done
room by room, because each room needs its own airflow.

**Why rules of thumb oversize.** "One ton per 500 ft²" or "50 BTU per square foot" ignore the
envelope; old houses have been tightened and insulated, new ones are far better than the rules
assume, and contractors add margin on top of margin. **Oversized equipment** short-cycles (wears
out sooner, less efficient), dehumidifies poorly in summer (cold and clammy), makes rooms uneven,
needs bigger ducts and costs more. A replacement sized by matching the old unit's nameplate
inherits the old mistake.

**Quick checks on an existing house:** past fuel bills (a heating-degree-day method), or the
existing furnace's actual run time on a design-cold day. These are sanity checks, not a
substitute for a calculation.

## Heat pumps

**How they work:** a refrigerant circuit moves heat from outdoors to indoors (heating) or the
reverse (cooling). Output and efficiency drop as the outdoor temperature drops.

| Type | Notes |
|---|---|
| **Ducted central** | replaces or pairs with a furnace or air handler |
| **Ductless mini-split** (wall, ceiling cassette, floor console) | one outdoor unit to one or several heads; good for additions, houses without ducts, zoning |
| **Short-run ducted / slim duct** | small air handler serving a few rooms |
| **Ground-source (geothermal)** | high and steady efficiency; drilling or trenching cost; loop design by a qualified designer |
| **Air-to-water** | feeds radiant floors or radiators; lower water temperatures than a boiler |

**Ratings (US since 1 January 2023, increasingly shown in Canada):**
- **SEER2** (cooling seasonal efficiency) and **EER2** (cooling at a hot condition).
- **HSPF2** (heating seasonal efficiency). The "2" versions use a tougher test with more realistic
  external static pressure, so the numbers are lower than old SEER/HSPF for the same unit.
- **COP at a stated temperature** (e.g. COP at 5 °F / -15 °C): the useful number for cold-climate
  performance.
- **Cold-climate models:** ENERGY STAR's cold-climate designation requires a **COP of at least
  1.75 at 5 °F (-15 °C)** and a heating capacity at 5 °F that's a large share of the 47 °F
  capacity (70% in the criteria at last check; the ENERGY STAR heat pump spec is being revised, so check the current version). Many cold-climate units keep producing heat to about
  -25 to -30 °C (-13 to -22 °F), at reduced capacity. **Check the maker's extended performance
  table** for capacity at your design temperature; the nameplate number is at 47 °F (8 °C).
- Canadian rebate programs and Quebec programs often require units from a qualifying list; check
  the current program rules before quoting.

**Sizing a heat pump in a cold climate:**
- Size to the **heating** load at a chosen balance point, using the extended performance table.
  A variable-speed (inverter) unit can be sized closer to the heating load without short-cycling
  in mild weather.
- **Backup heat** covers the coldest days and defrost: electric resistance strips in the air
  handler, the existing furnace (a **dual-fuel** or hybrid system with a switchover temperature),
  baseboards, or a boiler. In Quebec, many installs pair the heat pump with existing electric
  baseboards or an electric or fossil furnace.
- **Defrost:** the outdoor coil frosts below about 0 to 5 °C (32 to 40 °F) in humid weather; the
  unit reverses briefly to melt it. Mount the outdoor unit **above the expected snow line** on a
  stand or wall bracket, out of roof drip lines, with room for meltwater to drain and freeze
  without building up under the coil.
- **Line sets:** length and lift limits from the maker; added refrigerant charge for long runs.
- **Electrical:** a dedicated circuit sized from the nameplate MCA/MOP (minimum circuit ampacity,
  maximum overcurrent protection), a disconnect within sight, and a load calculation if the
  service is tight. See `electrical.md`.

## Furnaces and boilers

| | Notes |
|---|---|
| **Gas furnace** | efficiency shown as **AFUE**. 90%+ condensing units vent with plastic pipe (PVC, CPVC or polypropylene per the maker) and need a condensate drain; mid-efficiency (about 80%) units vent into a lined chimney or B-vent. Many jurisdictions now require condensing furnaces for new installs |
| **Oil furnace / boiler** | still common in rural Quebec and the Maritimes; tank inspections and insurer rules; many owners are converting to heat pumps with programs that help pay for removal |
| **Electric furnace** | 100% efficient at the point of use but expensive to run in most places; common in Quebec because electricity is cheap there |
| **Hot water boiler** | radiators, baseboard or radiant floors. **Condensing boilers** reach their rated efficiency only with low return water temperatures (outdoor reset control, properly sized emitters) |
| **Combi boiler** | space heat plus on-demand domestic hot water |

- **Sizing:** from the load calculation; boilers often replaced at the old (oversized) size.
- **Temperature rise** across a furnace must stay within the range on the rating plate; too high
  means not enough airflow (dirty filter, small ducts) and overheats the heat exchanger.
- **Clearances to combustibles** and service clearances per the maker's manual.

## Ducts

- **Sizing principle:** each room's airflow comes from its load (Manual J / F280 room by room),
  then ducts are sized for that airflow at the **available static pressure** of the blower
  (Manual D). Undersized ducts and restrictive filters are the most common cause of noisy,
  ineffective systems. Measure **total external static pressure** on start-up and compare with the
  blower table.
- **Sealing:** seal joints and seams with **mastic or listed foil tape** (UL 181 type), not
  generic cloth duct tape. Many codes require duct leakage testing for new homes, especially ducts
  outside the conditioned space.
- **Ducts outside the envelope** (attics, vented crawlspaces, garages) lose heat and pull in dirty
  air. Keep them inside where possible; otherwise seal and insulate to the code minimum.
- **Returns:** every room that's closed off by a door needs a return path (a return grille,
  transfer grille or jumper duct), or the supply can't deliver and the house goes unbalanced.
  **Never put a return in a bathroom, kitchen, garage, or the furnace room of a fuel-fired
  appliance** (it can pull combustion gases or odours through the house).
- **Panned joist cavities** as returns leak badly; many codes restrict them.
- **Flex duct:** stretch it fully, support it, keep bends gentle; compressed flex can lose half
  its airflow.
- **Balancing:** measure airflow at registers and set dampers. Commission it; don't guess.

## Ventilation

**Whole-house ventilation** replaces stale air continuously or on a schedule. Tighter houses need
it.

| | **HRV (heat recovery ventilator)** | **ERV (energy recovery ventilator)** |
|---|---|---|
| Transfers | heat only | heat and some moisture |
| Best for | cold, humid-inside winters (most of Canada): it removes indoor moisture and reduces window condensation | hot humid summers, or very dry winters where indoor air gets too dry |
| Defrost | needs a defrost strategy in cold climates | many have better frost tolerance, but check ratings at low temperatures |
| Drain | condensate drain usually needed | often no drain |

- **Canada:** NBC Section 9.32 requires mechanical ventilation in houses (a principal exhaust or
  supply fan running on a control, plus kitchen and bathroom exhaust, with rates in L/s from the
  code's tables). **Quebec has required an HRV in each new dwelling since 2012** (Part 11 energy
  efficiency of the Quebec Construction Code, Chapter I), HVI-certified. Some provinces have
  similar rules. Install, ducting and balancing per **CSA F326** (current edition F326:23) and the maker.
- **US:** the IRC and IECC require whole-house mechanical ventilation for new homes below an air
  leakage threshold; rates are from the code formula based on floor area and bedrooms (or ASHRAE
  62.2).
- **Bathroom exhaust:** IRC minimum is **50 cfm (24 L/s) intermittent or 20 cfm (9 L/s)
  continuous**. Canadian rates come from the NBC tables (in L/s). **Duct it outside** through a
  proper roof or wall cap with a damper, never into the attic or soffit (it feeds mould and ice
  dams). Use smooth, short, insulated duct in cold spaces.
- **Kitchen exhaust:** IRC minimum is **100 cfm (47 L/s) intermittent or 25 cfm (12 L/s)
  continuous**. A range hood ducted outside beats a recirculating one.
- **Make-up air for big range hoods:** the IRC requires make-up air for kitchen exhaust over
  **400 cfm (about 190 L/s)** in homes with fuel-burning appliances that can backdraft (the
  section number has changed between editions; often cited as M1503.6). The make-up air system
  opens automatically when the hood runs. Many Canadian codes and the gas code have related rules
  about depressurization near natural-draft appliances. **A big hood in a tight house with a
  natural-draft water heater can pull flue gases into the home.**
- **Dryers:** vent outside with rigid or listed metal duct, short runs, no screws through the duct,
  maker's maximum length.

## Combustion safety

- **CO alarms** are required near sleeping areas in homes with fuel-burning appliances or
  attached garages under the IRC, the NBC and provincial codes (Quebec, Ontario and others have
  their own rules on where). Smoke and CO alarms are often required to be hardwired and
  interconnected in new work and major renovations.
- **Venting:** natural-draft appliances need a properly sized, lined chimney or B-vent with
  enough rise; replacing a furnace with a high-efficiency one can **orphan a water heater** in an
  oversized masonry chimney, causing condensation and spillage. The chimney then needs a liner
  sized for the remaining appliance. Direct-vent and power-vent appliances use the maker's venting
  only.
- **Vent terminations** have minimum distances from windows, doors, air intakes, grade, gas
  meters and the property line, from the gas code and the maker. Snow cover can block low
  terminations.
- **Combustion air:** natural-draft appliances in tight rooms need combustion air openings or
  ducts per the gas code; sealed-combustion appliances bring their own.
- **Spillage test:** after work on a house with natural-draft appliances, run all exhaust fans and
  the dryer and check for spillage at the draft hood (worst-case depressurization test).
- **Gas leaks:** smell gas, no switches, no flames, leave and call the utility from outside.

### Gas codes and who may do gas work

| Where | Code | Licensing |
|---|---|---|
| Canada | **CSA B149.1** (Natural gas and propane installation code) and B149.2 (propane storage and handling), adopted by each province | Licensed gas fitters/technicians in every province |
| Ontario | B149 as adopted under the Technical Standards and Safety Act | **TSSA** certificates: **G3** (works under supervision), **G2** (appliances up to 400,000 BTU/h), **G1** (all sizes); a registered gas contractor |
| Quebec | **Quebec Construction Code, Chapter II, Gas** (B149 with Quebec amendments; updated in 2026) | Contractor needs an **RBQ gas licence** (pipe-trade contractors through the **CMMTQ**); workers need a **Quebec gas qualification certificate** (issued by the Quebec government; examples include the TAG series, with separate levels by appliance size and fuel). **No homeowner gas work** in Quebec |
| US | **International Fuel Gas Code (IFGC)** or **NFPA 54 (National Fuel Gas Code)**; propane under NFPA 58 | State or local gas fitter, plumber or mechanical licence, and a permit |

**Gas pipe sizing** is done from the code's tables (length, total BTU load, pressure, pipe material)
by the licensed fitter. **CSST must be bonded** per the maker and the code (see `electrical.md`).

## Refrigerant handling

| Where | Requirement |
|---|---|
| US | **EPA Section 608 certification** to buy refrigerant and work on systems: **Type I** (small appliances), **Type II** (high-pressure, which includes residential AC and heat pumps), **Type III** (low-pressure), or **Universal**. Certification doesn't expire. EPA is revising the exam to add A2L and A3 refrigerant content; current cards stay valid |
| Canada | An **environmental awareness certificate** (often called the **ODP card**, Ozone Depletion Prevention) is required to handle halocarbon refrigerants under federal and provincial rules; HRAI runs the course in most provinces. **The ODP card alone doesn't let you install or repair**: you also need the trade qualification (refrigeration and AC mechanic) and, in Ontario, the provincial certificate |
| Quebec | The provincial halocarbon regulation (Règlement sur les halocarbures) requires an environmental qualification for anyone handling refrigerants, and refrigeration work requires the relevant **Quebec certificate of qualification** (CCQ on construction sites) and an **RBQ-licensed contractor** |

**The refrigerant change:** new US residential AC and heat pump equipment has moved to
lower-GWP **A2L** refrigerants (mainly **R-454B** and **R-32**) under the AIM Act rules, replacing
R-410A; Canada is following a similar path under federal HFC rules. A2Ls are **mildly
flammable**: they need A2L-rated recovery machines and tools, leak detection, ventilation and
the maker's charge limits and room-size rules. Don't mix refrigerants or top up with the wrong
one; **never vent refrigerant** (illegal and fined). Pre-charged line sets and flare fittings on
mini-splits still need proper torque, a pressure test with dry nitrogen and a deep vacuum.

## Condensate

- AC coils, condensing furnaces, heat pumps (indoor and outdoor in defrost), HRVs and heat pump
  water heaters all make water.
- **Trap** the condensate line where the maker says (a negative-pressure coil without a trap won't
  drain); slope it; **secondary drain pan or float switch** when the unit is above a finished
  space (required by the IRC/IMC in those locations).
- **Condensing furnace condensate is acidic:** many jurisdictions require or recommend a
  neutralizer before the drain.
- **Freeze protection:** condensate lines in unheated spaces freeze; route inside or use a
  condensate pump inside the heated space.
- Discharge to a drain with an air gap or where the code allows; not onto a walkway that ices.

## Commissioning (start-up)

Write the numbers down and leave a copy with the owner.
- **Gas:** gas pressure (inlet and manifold) per the rating plate, **combustion analysis** (CO,
  O2, flue temperature), temperature rise, vent draft or pressure, safety controls tested.
- **Refrigerant:** pressure test with nitrogen, **vacuum to the maker's target (commonly 500
  microns or lower) and a decay test**, charge by weight per the maker then check superheat or
  subcooling.
- **Airflow:** external static pressure, blower setting, filter pressure drop; register flows if
  balancing.
- **Ventilation:** HRV/ERV balanced (supply and exhaust equal), flows measured.
- **Controls:** thermostat set up for the equipment (heat pump and backup staging, dual-fuel
  switchover, fan settings), and the owner shown how to use it.

## Common mistakes

| Mistake | Result | Avoid it |
|---|---|---|
| Sizing by rule of thumb or the old nameplate | short-cycling, humidity, uneven rooms | load calculation |
| Undersized or leaky ducts, no returns | noise, rooms too hot or cold, high bills | Manual D / measure static pressure, transfer grilles, seal |
| Heat pump outdoor unit on the ground in snow country | iced coil, blocked airflow | stand or bracket above snow, away from roof drips |
| No backup heat plan in a cold climate | cold house on the coldest night | balance point, backup sized |
| Orphaned water heater in an old chimney | condensation, CO spillage | liner sized for it, or a power-vent heater |
| Big range hood, no make-up air | backdrafting, doors whistle | make-up air or a smaller hood |
| Bath fan venting into the attic | mould, ice dams | duct to outside with a damper |
| Condensate line untrapped or freezing | water damage, shutdowns | trap per maker, route warm, safety switch |
| Not pulling a vacuum or not using nitrogen | early compressor failure | commission properly |
| Quoting a rebate without checking the current program | angry client | check program rules and qualifying lists at the time of quote |

## Safety next to the task

- **Carbon monoxide** has no smell; any combustion appliance work ends with a CO check.
- **Refrigerant** can cause frostbite and displaces oxygen in small rooms; **brazing** creates
  fire risk and toxic fumes from some old refrigerants in contact with flame. Purge with nitrogen
  while brazing.
- **Electrical:** HVAC equipment has 240 V and capacitors that stay charged after power is off.
  Discharge capacitors safely; lock out the disconnect. See `electrical.md`.
- **Attics and crawlspaces:** heat stress, fall through ceilings, old insulation (vermiculite may
  contain asbestos; see `demolition-hazards.md`).
- **Rooftop units:** fall protection; see `safety.md`.

See also: `envelope.md` (air sealing and insulation that change the load), `electrical.md`,
`plumbing.md` (water heaters), `commercial-large.md` (commercial HVAC).
