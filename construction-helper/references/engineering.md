# Structural and construction engineering, in plain language

Last checked: November 2026. Explains loads, load paths, span tables, deflection, point loads,
soil, when an engineer's seal is required, who does what between architects and engineers, and
construction engineering (formwork, shoring, temporary works, lifts) at an overview level. **This
file helps a tradesperson understand and check; it doesn't replace a design.** Anything outside
the code's prescriptive tables needs a span table, a manufacturer's table, or a licensed engineer.
Rules of thumb are labelled as such.

**Which code:** Canada: NBC 2020 (Part 4 for engineered structural design, Part 9 for houses and
small buildings; NBC 2025 released early 2026 and adopted province by province), Quebec
Construction Code Chapter I, Ontario Building Code; CSA standards for materials (O86 wood, A23.3
concrete, S16 steel). US: IRC 2021/2024 for houses, IBC with ASCE 7 for loads, plus ACI 318, AISC
360 and the NDS for wood. Local amendments apply.

## Loads

| Load | What it is | Where the number comes from |
|---|---|---|
| **Dead** | Weight of the building itself: framing, sheathing, roofing, drywall, finishes, fixed equipment | Material weights; tables assume typical dead loads (heavy tile, stone, green roofs and plaster need more) |
| **Live** | People, furniture, stored things, movable loads | Code tables by use |
| **Snow** | Snow on roofs, including drifts beside higher roofs and parapets, and sliding snow | Ground snow load for the location, adjusted for roof shape, exposure, and importance |
| **Rain** | Water ponding, rain on snow | Rain load added to snow in Canada; ponding checks on flat roofs |
| **Wind** | Pressure and suction on walls and roofs; uplift on roofs | Wind pressure or speed for the location, exposure, height |
| **Seismic (earthquake)** | Sideways forces from ground shaking | Seismic hazard for the location and soil class |
| **Soil (lateral)** | Earth pushing on foundation and retaining walls | Soil type, height, water, surcharge |
| **Other** | Impact, vibration, thermal movement, construction loads, hot tubs, safes, vehicles | Engineer |

**Units:** 1 kPa = 20.9 psf (lb/ft²); 1 psf = 0.0479 kPa. 1 kN = 225 lb. 1 kN/m (line load) =
68.5 lb/ft.

### Typical residential live loads

| Area | US (IRC Table R301.5) | Canada |
|---|---|---|
| Living areas (not sleeping) | 40 psf (1.9 kPa) | 1.9 kPa (40 psf) for residential areas; Part 9 span tables are built on that value |
| Sleeping rooms | 30 psf (1.4 kPa) | see above |
| Decks and exterior balconies | 40 psf in the model code; some states use 60 psf | Part 9 deck guidance commonly uses 1.9 kPa; add snow where it accumulates |
| Uninhabitable attic, no storage | 10 psf (0.48 kPa) | by table |
| Uninhabitable attic, limited storage | 20 psf (0.96 kPa) | by table |
| Habitable attic, attic with fixed stair | 30 psf (1.4 kPa) | by table |
| Garages (cars) | 50 psf (2.4 kPa) | by table |
| Guards and handrails | 200 lb (0.89 kN) concentrated at the top | by Part 4 / Part 9 |

Check the edition adopted locally; states amend some of these. Commercial occupancies (assembly,
storage, offices, corridors) carry higher loads from IBC/ASCE 7 or NBC Part 4.

### Snow load: how to find it

- **Canada:** NBC Division B **Appendix C** lists, for hundreds of locations, the 1-in-50-year
  **ground snow load (Ss)** and the associated **rain load (Sr)** in kPa. Find the nearest listed
  place (or the value the municipality publishes; some publish snow load zone maps). Part 9 uses a
  simplified roof snow load from Ss and Sr; Part 4 applies factors for roof shape, wind exposure,
  slope, drifting and building importance. Southern Quebec values are among the heavier in
  populated Canada; **use the table, not a remembered number.**
- **US:** the IRC uses the **ground snow load (pg)** the local jurisdiction writes into Table
  R301.2(1). For engineered work, ASCE 7 maps (the online ASCE Hazard Tool gives site values);
  ASCE 7-22 updated ground snow loads in many areas. Some mountain regions are "case study" areas
  with local values only.
- **Drifts**: snow piles up against a higher wall, behind parapets, and where a lower roof meets a
  taller one. **Additions with a lower roof next to the house** often need a drift check. Many flat
  roof collapses in snowy winters are at drifts.
- **Existing buildings in heavy snow:** old flat roofs on commercial or multi-unit buildings (and
  carports, sheds, older barns) can fail; snow removal by trained crews with fall protection.

### Wind and seismic: where the numbers come from

- **Canada:** Appendix C gives 1-in-50 hourly wind pressures; seismic hazard values come from
  Natural Resources Canada's seismic hazard calculator, entered by site, with the site's soil
  class. Part 9 houses in low to moderate seismic and wind zones follow prescriptive bracing; high
  zones (coastal BC, parts of Quebec's Charlevoix and Ottawa valley region carry notable seismic
  hazard) need more bracing or design.
- **US:** wind speed maps (IRC and ASCE 7) and seismic design categories (A to E for houses).
  Hurricane-prone and high-seismic regions trigger extra prescriptive rules or engineered design
  (IRC Section R301.2 sets the limits).

## Load path

Every load must travel continuously to the ground: roof covering, sheathing, rafters or trusses,
top plates, studs (or posts), headers, floor framing, beams, posts, footings, soil. Uplift (wind
pulling the roof up) goes the other way: connectors tie rafters to walls, walls to floors, floors
to foundation (hurricane ties, straps, hold-downs, anchor bolts).

**Ask at every change:** where does this load go now, and is each piece and each connection along
the way strong enough? Common breaks in the path:
- A post landing on a single floor joist or the middle of a slab with no footing.
- A beam end landing on a stud wall without a built-up post under it.
- A wall moved so a load above it now lands mid-span on joists.
- Hangers missing nails; connectors from the wrong maker's table.

## Bending, shear, deflection: what they mean

- **Bending**: a beam sags in the middle; the top squeezes, the bottom stretches. Bending stress
  is highest **at mid-span at the top and bottom edges**. That's why codes forbid notches in the
  bottom edge and in the middle third of joists and allow holes near mid-depth.
- **Shear**: the force that tries to slide one part of the beam past the next, highest **near the
  supports**. That's why notches at bearing ends are limited and why short heavy beams fail at
  the ends.
- **Bearing**: the beam end crushing into its support, or the support crushing. Bearing length
  matters (minimum lengths in codes and maker tables; LVL often needs more than people give it).
- **Deflection**: how much it bends under load. A beam can be strong enough but too bouncy, so
  codes limit deflection as a fraction of span **L**.

| Limit | Typical use (IRC Table R301.7 and similar) | For a 4.8 m (16 ft) span |
|---|---|---|
| L/360 | Floors; ceilings with plaster or stucco | 13 mm (0.53 in) |
| L/240 | Ceilings with drywall; most other members | 20 mm (0.8 in) |
| L/180 | Rafters steeper than 3:12 with no finished ceiling | 27 mm (1.07 in) |
| L/480 to L/720 | Stiffer floors for tile and natural stone (tile industry guidance; stone often L/720) | 10 mm to 7 mm |

**Floor vibration (bounce)** isn't fully covered by deflection limits: long spans with I-joists can
meet code and still feel springy. Stiffer joists, closer spacing, glued subfloor, strapping and
bridging help; makers publish "performance" span tables tighter than code.

**Creep**: wood and concrete keep sagging slowly under long-term load, especially if wet. Old
beams sag more than the day they were built.

## How to read a span table

1. **Pick the right table**: floor joists (by live load: bedrooms or other rooms), ceiling joists,
   rafters (by snow load, with or without ceiling attached, roof dead load), beams and headers (by
   building width, floors supported, snow load), deck joists and beams.
2. **Species and grade** of the lumber you'll actually use (from its stamp).
3. **Spacing** of the members.
4. **Dead load assumption**: tables assume a typical dead load (often 10 psf / about 0.5 kPa for
   floors, more for heavy roofs). Heavy finishes need the heavier column or a design.
5. **Read the maximum allowable span** (usually clear span between supports, in feet-inches or
   metres). Rafter spans are horizontal projection.
6. **Choose the size** whose span equals or exceeds your clear span. Interpolation between columns
   isn't allowed unless the table says so: go to the next stricter column.
7. **Check the footnotes**: bearing length, bridging, ceiling type, cantilever limits, notching
   rules.

Sources: IRC Chapter 5 (floors), Chapter 6 (headers, R602.7), Chapter 8 (roofs); American Wood
Council span tables and DCA 6 for decks; NBC Part 9 span tables (Article 9.23.4.2) and the
Canadian Wood Council span book; maker tables and software for I-joists, LVL, glulam, steel. Anything that doesn't fit inside the table needs a
design.

## Point loads and why they matter

A **point load** is a load concentrated on a small area: a post, a beam end, a girder truss, a
column, a hot tub leg, a heavy safe, a cast-iron tub on a short span.
- Tables assume **uniform loads** spread along joists. A post on a joist mid-span can overload it
  even if the uniform load is fine.
- The point load needs **its own path to the foundation**: solid blocking or squash blocks
  through each floor, a post, and a footing sized for it (often a thicker, wider pad than the wall
  footing).
- **A footing pad under a new basement post** is part of the design: a 100 mm (4 in) basement slab
  isn't a footing.
- Engineered wood makers have tables for point loads on I-joists (squash blocks, web stiffeners,
  blocking panels).

## Soil bearing basics and geotechnical reports

- **Bearing capacity** is the pressure the soil can carry without excessive settlement. Footing
  size = load / allowable bearing pressure (plus factors in engineered design).
- **US (IRC Table R401.4.1) presumptive values** (used when no report is required): about 1,500 psf
  (72 kPa) for clay, silt and similar soils; 2,000 psf (96 kPa) for sand, silty sand, clayey sand
  and silty or clayey gravel; 3,000 psf (144 kPa) only for sandy gravel and gravel (GW, GP); 4,000 psf (192 kPa) for sedimentary rock; 12,000 psf (575 kPa)
  for crystalline bedrock. Weak soils (organic, peat, loose fill, soft clay) need investigation.
- **Canada (Part 9):** footing size tables assume a minimum soil capacity (commonly cited as 75 kPa
  / about 1,570 psf); poorer soils or larger loads go to Part 4 design.
- **Get a geotechnical report** when: commercial or multi-storey work; fill or organic soil;
  sensitive clay (St. Lawrence lowlands Leda clay, which can settle in droughts or fail in slopes);
  expansive clay (swells and shrinks: parts of the US West, Texas, the Prairies); high water table;
  slopes, ravines, and landslide-prone zones (Quebec maps landslide constraint zones in clay areas;
  municipalities restrict work in them); large retaining walls; piles; neighbouring excavation.
- A report gives: soil layers from boreholes, water level, allowable bearing, frost depth,
  recommendations for footing type, drainage, slab support, excavation slopes, and sometimes
  seismic site class.

## When an engineer's seal is required

**Generally needed (any jurisdiction, as a rule of thumb):**
- Anything outside the prescriptive tables of Part 9 / the IRC: spans, loads, openings, snow or
  wind beyond the table range.
- **Removing or altering load-bearing walls** with a beam over the table's range (many cities ask
  for an engineer's letter for any beam replacing a bearing wall).
- **Large openings** in exterior walls, and openings in shear walls or braced wall panels.
- **Retaining walls** over the code threshold (US: 48 in / 1.2 m of unbalanced fill; Canada: often
  about 1 to 1.2 m by local rule; see `exteriors.md`).
- Altered or damaged trusses (truss maker's engineer); new loads on existing trusses (solar
  panels, HVAC units, storage).
- Foundations on poor soil, underpinning, lowering basements, bench footings.
- Steel beams and columns, unusual framing, cantilevers beyond tables, heavy loads (hot tubs on
  decks, pools on roofs, green roofs).
- Fire damage, rot or termite damage to structure.
- **All commercial, institutional and larger multi-unit buildings.**

**Canada: Part 9 vs Part 3/Part 4.**
- Part 9 (prescriptive, no engineer needed for the standard parts) covers buildings of **3 storeys
  or less, with a building area of 600 m² (6,458 ft²) or less**, used for residential, business
  and personal services, mercantile, or medium- and low-hazard industrial occupancies.
- Bigger buildings, and assembly, care, treatment, detention and high-hazard industrial
  occupancies, fall under **Part 3 (fire and life safety) and Part 4 (structural)**: designed by
  architects and engineers. If such an occupancy is anywhere in the building, the whole building is
  in Part 3.
- **Provincial acts** set who must seal what. **Quebec:** the Engineers Act and the Architects Act
  reserve certain work to members of the OIQ (Ordre des ingénieurs du Québec) and OAQ (Ordre des
  architectes du Québec); smaller houses are typically exempt from the architect requirement, but
  structural engineering and larger or multi-unit buildings need sealed plans. Ontario requires
  designers to be registered (BCIN) or licensed architects/engineers, with an architect or engineer
  for larger Part 3 buildings. Check with the provincial order or ministry.

**US: IRC vs IBC.**
- **IRC** covers detached one- and two-family dwellings and townhouses up to three stories above
  grade plane (with limits on height, area and loads). Within its prescriptive limits, no engineer
  is required; outside them (Section R301.1.3), the non-conforming parts must be engineered.
- **IBC** covers everything else (commercial, multi-family beyond townhouses, mixed-use): designed
  by registered design professionals under state licensing law, which sets thresholds for when an
  architect or engineer must seal drawings.

## Architect vs engineer (and the others)

| Role | Does | Seals |
|---|---|---|
| **Architect** | Building design: layout, code compliance (fire separations, exits, accessibility), envelope, coordination of consultants, construction administration | Architectural drawings |
| **Structural engineer** | Structure: foundations, framing, connections, lateral systems, loads | Structural drawings, letters, field reviews |
| **Geotechnical engineer** | Soil and groundwater; footing, pile and excavation recommendations | Geotechnical report |
| **Mechanical / electrical engineers** | HVAC, plumbing, fire protection; power, lighting, fire alarm | M/E drawings (commercial; often not needed for houses) |
| **Civil engineer** | Site grading, stormwater, roads, utilities | Site plans |
| **Building designer / technologist** | House plans within Part 9 / IRC limits (licensing varies: BCIN in Ontario, technologists in Quebec within limits) | Varies |
| **Truss and engineered-wood maker's engineer** | Designs the specific product | Truss drawings, layouts |
| **Contractor** | Builds per drawings; designs **temporary works** (or hires an engineer to) | n/a |

**Field review**: on engineered work, the engineer usually inspects key stages (rebar before a
pour, framing connections) and writes letters for the building department. Don't cover work that's
waiting for field review.

**Change orders that touch structure** (moving a post, swapping a beam material, a bigger opening)
go back to the engineer before building them. See `contracts-clients.md`.

## Construction engineering: temporary works

Temporary works hold things up or keep people safe while the permanent structure isn't finished.
They fail often and badly, so many are engineered by law.

| Temporary work | What it is | Engineered when (overview) |
|---|---|---|
| **Formwork** | Molds for concrete (walls, columns, slabs) | Tall walls and columns, elevated slabs, and reused or custom systems: designed per the form maker's tables or by an engineer (CSA S269.3 in Canada; ACI 347 guidance in the US). Wet concrete pushes hard on forms: pour rate and temperature change the pressure |
| **Shoring and falsework** | Temporary support under slabs, beams, bridges during construction; reshoring floors below | Usually engineered, with drawings on site (CSA S269.1 in Canada; OSHA 1926 Subpart Q in the US) |
| **Excavation support** | Trench boxes, shoring, sloping, benching | US OSHA: excavations over 20 ft (6.1 m) deep need a registered engineer's design; trenches from 5 ft (1.5 m) need protection. Provinces set similar depths (many at about 1.2 m / 4 ft for protection); engineering for deep or unusual cuts |
| **Underpinning and bracing for neighbours** | Supporting adjacent foundations during digging | Engineer, with monitoring |
| **Scaffolding** | Access platforms | Built to maker's rules; engineered when tall, loaded, enclosed (wind) or non-standard (US OSHA: some types over 125 ft / 38 m need a PE design) |
| **Temporary bracing** | Walls, trusses, steel, tilt-up panels, ICF and block walls before the floor ties them in | Per maker guides (BCSI for trusses) or engineer; wind on unbraced walls is a common collapse cause |
| **Crane pads, outriggers, temporary loads on slabs** | Stockpiles of drywall or rebar on new floors | Check capacity; engineer for heavy loads |

## Lifting plans (overview)

- **Every crane lift** needs: the load weight (including rigging), radius, boom length, the
  crane's load chart, ground conditions under outriggers (mats), power line clearances, and a
  qualified operator, rigger and signal person.
- **Critical lifts** get a written lift plan, often reviewed by an engineer: a common industry
  definition (rule of thumb) is a lift **over about 75% of the crane's rated capacity** at that
  radius, lifts with two cranes (tandem), lifting people, lifts over occupied areas or near power
  lines, and unusual or high-value loads.
- **Never** stand under a suspended load; tag lines to control it.
- Crane operators are certified (US NCCCO and OSHA rules; in Canada provincial certification, in
  Quebec through the CCQ trade system). See `tools-equipment.md`, `safety.md`, and
  `commercial-large.md`.

## Rules of thumb (checks, not designs)

- **Joist span (sawn, 16 in / 400 mm spacing, normal floor loads):** feet of span about 1.3 to 1.5
  times depth in inches (a 2x10 spans roughly 14 to 16 ft, about 4.3 to 4.9 m, depending on
  species, grade and table). A rough check only: use the span table.
- **Steel beam depth** for floors, rough: span / 20 to span / 24. Check with an engineer.
- **Glulam or LVL beam depth**, rough: span / 12 to span / 16 for floor beams. A rough check only:
  size it with the maker's software or tables, or an engineer. There is no safe rule of thumb for
  roof beams carrying snow: use the tables.
- **Footings** commonly about twice the wall width; pads under posts sized by load / soil capacity.
- **Bigger opening, more load above, more snow = bigger header**; doubling the span roughly
  quadruples bending demand on a uniformly loaded beam and multiplies deflection about 16 times.
  That's why a "slightly longer" span fails.
- **If the answer is "probably fine," it isn't checked.** Look it up or call the engineer.

## When to stop and call

- Sagging floors or roofs, cracked or crushed beams and posts, bowing walls, new cracks that grow.
- Any time a load path change isn't covered by a table.
- Excavating near existing foundations or below their footing level.
- Signs of overload: snow on an old flat roof, a deck bouncing badly, doors that stopped closing
  after a renovation above.

See `framing.md` (members and tables), `concrete-masonry.md` (foundations and cracks),
`exteriors.md` (decks and retaining walls), `codes-permits.md` (permits and inspections).
