# Electrical: codes, circuits, protection and safe practice

Last checked: November 2026. Residential and light commercial electrical in Canada and the US:
which code applies, who may do the work, circuit basics, GFCI/AFCI, receptacle layout, grounding,
service upgrades, EV chargers, old wiring and safe work. **Electrical work is licensed almost
everywhere and lethal when done wrong.** This file explains the rules so a contractor can plan,
coordinate and check; the design and sign-off for a specific installation belong to a licensed
electrician under the code adopted where the job is. Editions and local amendments differ, and the
electrical inspector (or safety authority) has the final word.

## Which code applies

| Where | Code | Notes |
|---|---|---|
| Canada (most provinces) | **Canadian Electrical Code, Part I (CSA C22.1)**: the **2024 edition (26th)** is the newest; provinces adopt it on their own dates with amendments | Nova Scotia adopted 2024 in July 2024, BC in March 2025, Alberta in April 2025; others may still be on 2021 |
| Quebec | **Quebec Construction Code, Chapter V, Electricity**, based on the **CEC 2021 (25th edition)** with Quebec amendments | In force 26 March 2026. A transition period lets the previous version be used in some cases; the government extended it to 17 October 2027. Administered by the RBQ |
| Ontario | **Ontario Electrical Safety Code (OESC)**, the CEC with Ontario amendments; O. Reg. 449/24 adopts a 2024 CEC-based edition (check its in-force date) | Enforced by the **Electrical Safety Authority (ESA)** |
| US | **National Electrical Code (NEC, NFPA 70)**: 2023 is the most widely adopted edition in 2026; the **2026 NEC** is out and some states have started adopting it; others are still on 2020 or 2017 | States and cities adopt and amend; check the state's adoption page |

**Rule numbers move between editions** (the CEC renumbered much of Section 26 in recent
editions). Quote the requirement, then check the number in the book the job is under.

## Who may do the work

| Where | Contractor | Homeowner |
|---|---|---|
| **Quebec** | Only an **RBQ-licensed electrical contractor**, who must be a member of the **CMEQ** (Corporation des maîtres électriciens du Québec). Electricians on construction sites hold a **CCQ competency certificate**; outside the construction industry, a Quebec-issued certificate of qualification | **Very limited.** The RBQ says electrical installation work in your own house, condo or chalet requires a licensed contractor. Treat anything beyond plugging things in, and like-for-like replacement of a device on a de-energized circuit, as electrician's work, and check with the RBQ before doing any of it |
| **Ontario** | ESA-licensed **electrical contractor** with a **master electrician**; workers are certified electricians (309A) or registered apprentices | Allowed **in their own home**, but must meet the OESC and **file a notification (permit) with ESA** before (or within 48 hours of) starting; ESA inspects and issues a certificate of acceptance |
| Other provinces | Licensed contractor and journeyperson electricians; permits from the provincial or municipal authority (e.g. Technical Safety BC) | Many allow a homeowner permit for their own single-family home they live in, often with a test or declaration |
| US | State or local electrical licence (journeyman, master, contractor) and a permit | Many jurisdictions issue homeowner permits for an owner-occupied single-family home; some do not. Check locally |

**Insurance and resale:** unpermitted electrical work is a common reason claims get disputed and
sales stall. Pull the permit. See `licensing-labour.md` and `codes-permits.md`.

## Basics

- **North American homes get 120/240 V single-phase**: two hot legs at 120 V to neutral and 240 V
  between them. Larger buildings may get 120/208 V three-phase (common in apartments and
  commercial; 208 V appliances run differently from 240 V ones) or 347/600 V (Canada) and
  277/480 V (US) commercial services.
- **A circuit:** the breaker (or fuse) is there to protect the **wire**. Its size is set by the
  conductor's allowable ampacity, adjusted for conditions.
- **Common copper conductor sizes for ordinary residential branch circuits:**

| Copper size | Usual max breaker (both codes, typical house wiring) |
|---|---|
| 14 AWG | **15 A** |
| 12 AWG | **20 A** |
| 10 AWG | **30 A** |
| 8 AWG and up | from the ampacity tables |

  These are the familiar limits for small conductors in NM (Romex/NMD90) cable and similar wiring
  (NEC 240.4(D); CEC Table 2 with Rule 14-104). **Ampacity for a real installation depends on the
  insulation temperature rating, the cable type, how many conductors are bundled, ambient heat
  (attics), and the equipment's terminal ratings.** Bigger loads, long runs (voltage drop),
  aluminum conductors, motors and anything in a hot space need the electrician to work it from the
  tables (NEC 310.16; CEC Tables 1 to 4 and their correction factors).
- **Match the breaker to the wire and the device.** A 20 A breaker on 14 AWG wire is a fire
  waiting to happen and a common finding on renovated houses. A 15 A receptacle on a 20 A circuit
  is allowed in some cases (multiple outlets) under both codes; a single 15 A receptacle on a 20 A
  dedicated circuit generally is not.
- **Continuous loads** (3 hours or more: EV chargers, heaters, some lighting) are limited to
  **80% of the breaker rating**, which is the same as sizing the circuit at **125% of the load**.
- **Breakers are listed for their panel.** Putting another maker's breaker in a panel unless it's
  specifically listed (classified) for it is a code violation and an inspection fail.

## GFCI and AFCI protection

**GFCI (ground-fault circuit interrupter)** protects people from shock where water or earth is
nearby. It trips at about 5 mA (Class A).
**AFCI (arc-fault circuit interrupter)** protects against fires from damaged or loose wiring.

Requirements expand with almost every edition. In principle:

| Protection | US (NEC 2023, dwelling units) | Canada (CEC, dwelling units) |
|---|---|---|
| **GFCI** | 125 to 250 V receptacles in **bathrooms, kitchens (all receptacles, not just the counter), within 6 ft (1.8 m) of any sink, garages and accessory buildings, outdoors, crawlspaces, basements (finished or not), laundry areas, near tubs and showers, boathouses**; plus outdoor outlets and several appliances, with more added in 2023 | **Receptacles near sinks, tubs and showers** (the distance has changed between editions: check the edition in force), **bathroom** receptacles, **outdoor** receptacles (the 2021 CEC requires GFCI on outdoor receptacles within 2.5 m / 8 ft of grade), some others (hydromassage tubs, pools, hot tubs, heated floors in wet areas). Provinces amend; check |
| **AFCI** | 120 V, 15 and 20 A branch circuits supplying outlets or devices in kitchens, family rooms, dining rooms, living rooms, bedrooms, closets, hallways, laundry areas, recreation rooms and similar rooms; also when extending or modifying circuits in those areas | Since the 2015 CEC, **AFCI on essentially all 125 V, 15 and 20 A branch circuits supplying receptacles in dwelling units**, with a short list of exceptions that changes between editions (Rule 26-658 in the 2021 CEC and the codes based on it; Rule 26-724 in the 2015 edition; even dedicated appliance receptacles such as a dishwasher or microwave are generally included). Some provinces amended this; check |

- **Pools, hot tubs and fountains** have their own section (NEC Article 680; CEC Section 68),
  with bonding grids and distances. Licensed work only.
- **Sump pumps and refrigerators:** whether a dedicated receptacle needs GFCI differs by code and
  edition. A GFCI trip on a sump pump floods basements; some designs use a high-water alarm or a
  listed GFCI with a monitored circuit. Ask the inspector.
- **Replacing a receptacle** in a location that now requires GFCI generally means the replacement
  must be GFCI protected (both codes have replacement rules).

## Tamper-resistant receptacles

- **US:** required for 15 and 20 A, 125 V receptacles in dwelling units (NEC 406.12, since the 2008
  NEC), and in more occupancies in later editions (schools, childcare, hotel rooms and others).
- **Canada:** required in dwelling units for 5-15R and 5-20R receptacles (since the 2009 CEC; now
  Rule 26-706, which also covers childcare, schools and hotel rooms), except receptacles dedicated
  to inaccessible stationary appliances or more than 2 m (6.5 ft) above the floor. Ontario's ESA
  says existing non-TR receptacles needn't be replaced, but added ones must be TR. Use TR-marked
  devices on every replacement anyway.

## Receptacle spacing (in principle)

| Space | US (NEC 210.52) | Canada (CEC Section 26) |
|---|---|---|
| General walls (living rooms, bedrooms...) | **No point along the floor line more than 6 ft (1.8 m) from a receptacle**, which in practice means receptacles **no more than 12 ft (3.6 m) apart**; any wall space **2 ft (610 mm) or wider** needs one | **No point along the floor line of usable wall space more than 1.8 m (6 ft) from a receptacle**, so the same 3.6 m spacing in practice; wall spaces at or above a minimum width count |
| Kitchen counters | **No point along the counter wall line more than 24 in (610 mm) from a receptacle**, so about 4 ft (1.2 m) spacing; any counter space 12 in (305 mm) or wider needs one; the 2023 NEC no longer requires a receptacle on an island or peninsula: if one is installed it goes on or above the counter, no more than 20 in (500 mm) above it, not on the side, and if none is installed, provision for a future one is required | **No point along the counter wall line more than 900 mm (3 ft) from a receptacle**; islands and peninsulas over a minimum size need at least one; counter receptacles don't count toward the general wall rule |
| Kitchen circuits | **At least two 20 A small-appliance branch circuits** for counter receptacles | Counter receptacles are **20 A T-slot receptacles or 15 A split receptacles**, with a limit on how many per circuit (Rule 26-722 in recent editions; check your edition) |
| Bathroom | At least one **20 A** circuit for bathroom receptacles; a receptacle within **3 ft (900 mm) of each basin** | A receptacle near the basin (commonly within 1 m), **kept a minimum distance from the tub or shower**; GFCI |
| Hallways | US: hallways 10 ft (3 m) or longer need a receptacle | Canada: rules for hallways exist; check |
| Outdoors | at least one front and one back for one-family dwellings, accessible from grade | at least one outdoor receptacle for each single dwelling, more in recent editions |
| Laundry, garage | dedicated 20 A laundry circuit; garage receptacles per the NEC | dedicated laundry receptacle; garage/carport receptacle rules |

These are summaries. Fixed appliances (fridge, range, dishwasher, microwave, disposal) often need
dedicated circuits under the maker's instructions and the code.

## Box fill (concept)

Every box has a volume, and each conductor, device, clamp and grounding group "uses" a set
volume. Overfilled boxes overheat and damage insulation.

- **US (NEC 314.16):** each conductor counts by size: **14 AWG: 2.00 in³; 12 AWG: 2.25 in³; 10
  AWG: 2.50 in³**. A device (switch, receptacle) counts as **two conductors** of the largest size
  connected to it; all the equipment grounds together count as one; internal clamps count as one.
- **Canada (CEC Rule 12-3034 and the box tables):** the same idea in **millilitres** per conductor,
  with its own counting rules.
- Use deep boxes, extension rings or 4 in square boxes with mud rings when it's tight. **GFCI,
  AFCI and smart devices are bulky**; plan for them.

## Grounding and bonding

- **Grounding** connects the system to the earth through grounding electrodes (rods, plates,
  foundation steel or a concrete-encased electrode, water pipe where allowed). It stabilizes
  voltage and helps handle lightning and surges.
- **Bonding** ties all metal parts (boxes, panels, metal pipes, appliance frames) together and
  back to the neutral at the main service, so a fault trips the breaker instead of making a metal
  part live. **Bonding is what saves lives in a fault.**
- **Neutral and ground are joined only at the main service disconnect.** In a subpanel they are
  separated (isolated neutral bar, bonded ground bar), and a separate building has its own
  electrodes. Bonding neutral and ground in a subpanel puts current on metal pipes and cable
  sheaths.
- **Metal water pipe and gas pipe** are bonded per the code. **CSST (corrugated stainless steel gas
  tubing)** must be bonded per the maker's instructions and the code: lightning damage to unbonded
  CSST has caused house fires.
- **Electrode differences:** the NEC typically calls for a rod electrode of at least 8 ft
  (2.4 m) and a second electrode unless one rod meets a resistance test; the CEC has its own
  electrode lengths, number and spacing. Follow the adopted code and the inspector.
- A **plastic water main replacing metal** can remove the house's water-pipe electrode: check the
  grounding when the service is replaced.

## Panels, service upgrades and load calculation

- **Why upgrade:** EV charger, heat pump, electric range, hot tub, addition, or replacing a known
  problem panel (several old panel brands have recall or failure histories; insurers often ask).
- **Load calculation** decides if the existing service is enough:
  - **US:** NEC Article 220 (standard method, or the optional method for dwellings in 220.82),
    which adds general lighting and receptacle load by floor area, small-appliance and laundry
    circuits, fixed appliances, the larger of heating or cooling, and applies demand factors.
  - **Canada:** CEC Rule 8-200 for single dwellings: a basic load based on floor area (5,000 W for
    the first 90 m² of living area plus 1,000 W for each additional 90 m² or part), plus space
    heating, air conditioning, range, water heater, EV equipment and other loads with set demand
    factors. Rule 8-106 lets a utility's **12 months of actual maximum demand data** be used, with
    the new load added.
  - **Minimum size:** the NEC sets a 100 A minimum service for a one-family dwelling. The CEC sets
    a minimum calculated load instead: 24,000 W for houses of 80 m² (860 ft²) or more, excluding
    the basement, and 14,400 W below that, which at 240 V works out to 100 A and 60 A.
- **The utility owns the meter and decides the service drop.** In Quebec, coordinate with
  Hydro-Québec early; in Ontario with the local utility and ESA. Upgrades need a permit, an
  inspection and a utility disconnect/reconnect.
- **Panel labelling:** every circuit identified accurately. Inspectors check it.
- **Clearances in front of panels:** the NEC requires a working space generally 30 in (762 mm)
  wide, 36 in (914 mm) deep and 6.5 ft (1.98 m) high for typical residential panels; the CEC
  requires a minimum working space (1 m / 39 in in front of equipment in common cases). **No
  panels in clothes closets, bathrooms or over stairs** under either code.

## EV chargers

- **Level 1:** 120 V receptacle, slow (a few km of range per hour). **Level 2:** 208/240 V, the
  usual home charger.
- **EV charging is a continuous load:** the breaker is sized at **125% of the charger's maximum
  current** (a charger set to 40 A needs a 50 A circuit; 48 A needs 60 A). NEC Article 625; CEC
  Section 86 plus Section 8.
- Many chargers can be **dialled down** in their setup to fit the available capacity.
- **Load management (EVEMS in Canada, energy management systems in the NEC)** lets a charger share
  capacity with other loads, often avoiding a service upgrade. The CEC (Rule 8-106) lets the
  calculation count the managed maximum instead of full nameplate, under conditions. Some cities
  require EV-ready circuits or conduit in new homes.
- **Hardwired is usually better than a plug-in on a 240 V receptacle**: receptacles used for
  hours at high current have overheated and melted. If a receptacle is used, use an
  industrial-grade one rated for it and torque the terminals; the NEC requires GFCI on many of
  those receptacles.
- Rebates (federal, provincial, utility) often require a licensed installer and a permit.

## Aluminum wiring and knob-and-tube

**Aluminum branch-circuit wiring** (common in houses built about 1965 to 1975) expands, oxidizes
and loosens at terminals, which has caused fires.
- Warning signs: warm switch plates, flickering, burning smell, discoloured devices.
- **Permanent repairs recognized by the US CPSC:** full **rewire with copper**, **COPALUM crimp
  connectors** (installed by trained, authorized electricians with the special tool), or
  **AlumiConn-type connectors** listed for aluminum-to-copper pigtailing. The CPSC calls **CO/ALR
  devices** an incomplete repair and ordinary twist-on connectors a temporary fix only.
- Insurers often require an electrician's inspection or remediation.
- **Large aluminum feeders** (service, range, dryer, subpanel) in modern alloy are normal and
  allowed when terminated properly with antioxidant where required and torqued to spec.

**Knob-and-tube** (pre-1950s):
- No ground, brittle insulation, often extended with modern wire, and designed to dissipate heat
  into open air.
- **Never bury it in insulation** (blown-in insulation over live knob-and-tube is a fire hazard and
  prohibited in many places).
- Many insurers refuse or surcharge houses with active knob-and-tube. Plan for replacement during
  any major renovation.

## Lockout/tagout and working near electricity

- **De-energize, lock, tag and test before work**: open the breaker, lock it with your own lock,
  tag it, then **test for absence of voltage with a tester you've just proved on a known live
  source** (live-dead-live). Non-contact testers are a first check, not proof.
- Standards: **OSHA 1910.147** (lockout, general industry) and **1926.417** (construction),
  **NFPA 70E** (electrical safe work, arc flash) in the US; **CSA Z460** (lockout) and **CSA Z462**
  (workplace electrical safety) in Canada; in Quebec the CNESST occupational health and safety
  regulation has specific lockout (cadenassage) rules.
- **Multi-wire branch circuits** (two hots sharing a neutral) must be turned off together;
  breakers are handle-tied. A neutral can be live when only one breaker is off.
- **Overhead lines:** keep ladders, booms, scaffolds and lifts well clear. Minimum approach
  distances are set by OSHA and provincial rules and grow with voltage (often 3 m / 10 ft or more
  for distribution lines). Call the utility before working near them. See `safety.md`.
- **Digging:** call before you dig (Info-Excavation in Quebec, Ontario One Call, 811 in the US).
- **Temporary power and cords on site:** see `tools-equipment.md`.

## Never do

- Never work live when it can be turned off. Never trust a breaker label.
- Never put a bigger breaker on a circuit that keeps tripping.
- Never remove a ground pin, use a cheater plug, or connect ground to neutral at a receptacle
  ("bootleg ground").
- Never backfeed a house through a receptacle with a generator ("suicide cord"). It can kill line
  workers. Use a transfer switch or a listed interlock. See `tools-equipment.md`.
- Never mix copper and aluminum under a terminal not rated for it.
- Never bury junction boxes behind drywall: every splice stays accessible.
- Never put a panel where it gets wet, or block it with storage or cabinets.
- Never cover live knob-and-tube with insulation.
- Never install unlisted equipment (non-certified products: check for a CSA, cUL, ULC, cETL mark
  in Canada; UL, ETL or similar in the US). Imported online electrical goods often aren't certified
  for North America.
- In Quebec, don't do electrical installation work at all without the licence: hire the CMEQ
  contractor.

See also: `kitchens-baths.md` (kitchen and bath layouts), `hvac.md` (heat pump and furnace
circuits), `demolition-hazards.md` (old wiring in demolition), `safety.md`.
