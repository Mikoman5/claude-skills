# Commercial and large construction: systems, delivery, documents, management

Last checked: November 2026. An overview of how bigger buildings are classified, framed, enclosed,
protected and delivered, and the paperwork and planning that run a commercial job. Useful for a
residential contractor stepping up, a site super, or an owner trying to follow along. Everything
on these projects is designed and sealed by architects and engineers; this file explains the
vocabulary and the process, not the design.

## Classifying a building: occupancy and construction type

The code decides what a building may be made of, how big it can be and what fire protection it
needs from two things: **what it's used for** (occupancy) and **what it's built with**
(construction type).

### Occupancy groups

| Use | NBC (Canada) | IBC (US) |
|---|---|---|
| Assembly (theatres, restaurants, churches, arenas) | Group A (A1 to A4) | Group A (A-1 to A-5) |
| Care, treatment, detention | Group B (B1 to B3) | Group I (I-1 to I-4) |
| Residential (apartments, hotels) | Group C | Group R (R-1 to R-4) |
| Offices, business | Group D | Group B |
| Retail | Group E | Group M |
| Industrial / factory / storage | Group F (F1 high, F2 medium, F3 low hazard) | Groups F, S, H (hazardous) |
| Schools | Group A2 | Group E |
| Utility, misc. | | Group U |

Note the trap: **"Group B" means care facilities in Canada and offices in the US.**

### Construction types

| | NBC (Canada) | IBC (US) |
|---|---|---|
| Fully noncombustible, high fire ratings | noncombustible construction | **Type I-A, I-B** (concrete, protected steel) |
| Noncombustible, lower ratings | noncombustible construction | **Type II-A, II-B** (e.g., unprotected steel) |
| Noncombustible exterior, any interior | | **Type III-A, III-B** (masonry or fire-retardant-treated wood walls with wood interior) |
| Heavy timber | heavy timber construction | **Type IV-HT** |
| Mass timber | **encapsulated mass timber construction (EMTC)**, introduced in NBC 2020 up to 12 storeys; Ontario allows up to 18 storeys since January 1, 2025, and BC has moved in the same direction (check the BC Building Code in force) | **Type IV-A, IV-B, IV-C** (since IBC 2021: up to 18, 12 and 9 stories for common occupancies) |
| Any material, including light wood frame | combustible construction | **Type V-A, V-B** |

- "A" types (I-A, II-A, III-A, V-A) are "protected", with fire-resistance ratings on the structure;
  "B" types are lower or unrated.
- The NBC sets allowable height and area by occupancy in Part 3 (Subsection 3.2.2), with
  sprinklered and unsprinklered options; the IBC does it in Chapter 5 tables. **Sprinklers buy
  height and area** in both.
- Mid-rise wood (5 and 6 storeys of light wood frame, sometimes on a concrete podium) is allowed by
  NBC 2015 onward and by IBC Type III and V limits, with conditions.

## Structural systems

| System | Typical use | Strengths | Things to know on site |
|---|---|---|---|
| **Structural steel frame** | offices, retail, industrial, mid- and high-rise | fast erection, long spans, easy to modify | shop drawings and erection drawings; bolting and welding inspections; fireproofing (spray or intumescent) unless the type allows exposed steel; deck and slab on metal deck |
| **Cast-in-place concrete frame** | residential towers, parking, hospitals | fire-resistant, mass, sound control, flat soffits | formwork cycle drives schedule; rebar inspection before every pour; cylinder tests; cold-weather and hot-weather concreting (see `concrete-masonry.md`) |
| **Post-tensioned (PT) slabs** | condos, parking garages | thinner slabs, longer spans, fewer columns | **never drill or core a PT slab without scanning (GPR or X-ray) and engineer approval**: cutting a live tendon can injure and damage the structure; stressing sequence and records |
| **Precast concrete** | parking, warehouses, hollow-core floors | speed, quality from a plant | crane planning, connections, grouting, tolerances |
| **Tilt-up** | warehouses, big-box retail | cheap, fast for big single-storey walls | panels cast on the slab and lifted; bracing until roof diaphragm is complete; lift engineering |
| **Mass timber (CLT, glulam, NLT)** | offices, schools, mid-rise residential | light, fast, low carbon, prefabricated | moisture protection during construction; encapsulation or char design for fire; tight tolerances; connections from the supplier's engineer |
| **Pre-engineered metal buildings (PEMB)** | warehouses, shops, agricultural, arenas | cost, speed, clear spans | anchor-bolt layout must match the manufacturer's drawings exactly; the manufacturer's engineer designs the frame; the foundation engineer must have their reactions |
| **Light-gauge steel / load-bearing masonry** | low and mid-rise | | see `framing.md` and `concrete-masonry.md` |

Structural review in the field: in Canada, the engineer does **field reviews** (Ontario: "general
review") during construction. In the US, IBC **Chapter 17 special inspections** require third-party
inspection of things like concrete, structural steel welding and bolting, high-strength masonry
and soils, under a special inspection program filed with the permit.

## Envelope systems

| System | What it is | Notes |
|---|---|---|
| **Curtain wall** | non-structural aluminum-and-glass wall hung off the slab edges | **stick-built** (assembled on site) vs **unitized** (factory panels, faster, better quality, needs crane or hoist); mock-up and water testing (AAMA 501 field tests) common |
| **Window wall** | glazing sitting between slabs | cheaper than curtain wall; slab edges need cladding |
| **Storefront** | ground-floor framed glazing | lower performance than curtain wall |
| **Rainscreen** | cladding (metal, fibre cement, terracotta, wood) with a drained, ventilated cavity behind | the standard approach for walls in wet and cold climates; see `envelope.md` |
| **EIFS** | insulation board with a reinforced base coat and finish | use **drained EIFS** (with a drainage plane); barrier EIFS on wood framing has a history of rot failures |
| **Masonry veneer** | brick or stone with an air space and ties | flashing, weep holes, shelf angles |
| **Precast / metal panels** | panel systems | joints and sealant maintenance |

The air barrier must be continuous across every material change (wall to window, wall to roof,
wall to foundation). Many commercial projects hire a **building envelope consultant** and do
air-tightness testing.

## MEP coordination

Mechanical, electrical and plumbing (plus fire protection and low-voltage) fight for the same
ceiling space.

- **Coordination drawings** or a federated **BIM** model overlay ducts, pipes, cable trays,
  sprinklers and structure.
- **Clash detection** (software checks for hard clashes such as a duct through a beam, and soft
  clashes such as missing service clearance) is run before fabrication. Resolve clashes in weekly
  coordination meetings.
- Priority order usually goes: gravity drainage (slope can't change), large ducts, sprinkler
  mains, cable tray, then smaller pipes and conduits.
- **Sleeves and embeds** must be placed before concrete pours; missed sleeves mean coring, which
  needs engineer approval (and a scan, especially in PT slabs).

## Fire protection

| Item | US | Canada |
|---|---|---|
| Sprinkler design | **NFPA 13** (commercial and most buildings), **13R** (low-rise residential), **13D** (one- and two-family homes) | the same NFPA standards, referenced by the NBC |
| Fire alarm | NFPA 72 | CAN/ULC-S524 (installation), S537 (verification), S536 (inspection and testing) |
| Standpipes | NFPA 14 | NFPA 14 via the NBC |
| Firestopping | tested systems (UL and similar listings) for every penetration through rated assemblies | tested systems to CAN/ULC-S115 |

- **Firestopping** is a common inspection failure: every pipe, duct, cable or conduit through a
  fire-rated wall or floor needs a tested firestop system matching that exact penetration
  (material, size, annular space). Keep the system data sheets on site. Fire dampers in rated walls
  must be installed per the listing.
- Sprinkler, alarm and standpipe systems are designed by fire protection engineers or designers
  and installed by licensed fitters. The fire department often witnesses acceptance tests.
- During construction, the fire code (NFC / IFC) requires fire safety plans, hot-work control,
  access for fire trucks and standpipes as the building rises.

## Project delivery methods

| Method | How it works | Pros | Cons |
|---|---|---|---|
| **Design-bid-build (DBB)** | owner hires the designer; finished drawings go to tender; lowest qualified bid builds | clear price, competition, public-sector default | slow; designer and builder separated; change orders and claims |
| **Design-build (DB)** | one contract covers design and construction | single point of responsibility, faster | owner has less control of design details; needs a good performance spec |
| **Construction management at risk (CMAR / CM-GC)** | CM joins during design, then guarantees a maximum price (GMP) and builds | early cost and constructability input, fast-tracking | GMP negotiations; contingency arguments |
| **Construction management for fee (agency CM)** | CM advises and manages; owner holds trade contracts | owner control and transparency | owner carries more risk |
| **Integrated project delivery (IPD)** | owner, designer, builder sign one multi-party contract, share risk and reward | collaboration, fewer claims | needs experienced, trusting parties; less common |
| **Progressive design-build, P3** | variations for large public projects | | |

## Contracts in principle

| Purpose | Canada (CCDC) | US (AIA; ConsensusDocs is the main alternative) |
|---|---|---|
| Stipulated (lump-sum) price | **CCDC 2-2020** Stipulated Price Contract | **A101** (agreement) with **A201** General Conditions (2017 editions current at last check) |
| Cost plus a fee | CCDC 3 | A102 (with or without a GMP) |
| Construction management | CCDC 5A (for services), 5B (for services and construction) | A133, A134 |
| Design-build | CCDC 14 | A141 |
| Owner to trade contractor on a CM job | CCDC 17 | A132 family (CM as adviser) |
| Subcontract | CCA 1 (Canadian Construction Association stipulated price subcontract) | A401 |

Key ideas that run through all of them: scope defined by the contract documents, how changes are
priced and approved, payment and holdback or retainage, substantial completion, warranties,
insurance and bonds, dispute resolution. Read the **supplementary conditions**: owners rewrite the
standard terms heavily.

- **Holdback / retainage**: Canada uses statutory **holdbacks** under provincial lien and prompt
  payment laws (Ontario: 10 % under the Construction Act, with prompt-payment timelines).
  US contracts commonly retain 5 to 10 %, limited by state law on many public jobs.
- **Quebec**: the Civil Code governs contracts for work; legal hypothecs protect those who
  supply work and materials (with notice rules for subcontractors and suppliers), and the
  contractor, architect and engineer are liable for the loss of the work for five years after
  completion (art. 2118). Have a Quebec lawyer review contract changes.
- More on change orders, contract terms and payment in `contracts-clients.md` and
  `invoicing-tax.md`.

## Project management

- **Scope**: a work breakdown structure (WBS) splits the project into packages (by trade, area or
  system) that get a budget and a schedule line.
- **Schedule**: the **critical path method (CPM)** links activities with logic (finish-to-start
  and others). The **critical path** is the longest chain; any delay on it delays completion.
  **Float** is how much an activity can slip without delaying the end. Shown as a **Gantt chart**
  (bars on a calendar). Update it regularly with real progress.
- **Look-ahead schedules**: a 3- to 6-week detailed plan from the master schedule, reviewed in a
  weekly foremen's meeting. Lean "Last Planner" methods add weekly work plans and track percent of
  plan complete.
- **Cost control**: budget by cost code, committed costs (subcontracts, POs), actual costs,
  forecast to complete.
- **Earned value basics**:

| Term | Meaning |
|---|---|
| PV (planned value) | budgeted cost of work scheduled to date |
| EV (earned value) | budgeted cost of work actually done |
| AC (actual cost) | what that work actually cost |
| SPI = EV / PV | under 1.0 means behind schedule |
| CPI = EV / AC | under 1.0 means over budget |

Example: $500,000 of work was planned by now (PV); $450,000 worth is done (EV); it cost $480,000
(AC). SPI = 0.90 (behind), CPI = 0.94 (over budget).

## Documents

- **Drawings**: by discipline (G general, C civil, L landscape, A architectural, S structural, M
  mechanical, P plumbing, FP fire protection, E electrical, T telecom). Specifications govern quality
  and products; drawings show quantity and location. The contract states which governs in a
  conflict.
- **Specifications**: organized by **MasterFormat** divisions (Canada's National Master
  Specification uses the same structure). Common ones:

| Div. | Content | Div. | Content |
|---|---|---|---|
| 00 | procurement and contracting | 09 | finishes |
| 01 | general requirements | 21 | fire suppression |
| 03 | concrete | 22 | plumbing |
| 04 | masonry | 23 | HVAC |
| 05 | metals | 26 | electrical |
| 06 | wood, plastics, composites | 27 | communications |
| 07 | thermal and moisture protection | 28 | electronic safety and security |
| 08 | openings (doors, windows, glazing) | 31 to 33 | earthwork, exterior improvements, utilities |

- **Submittals**: product data, samples, test reports, sent through the GC to the designer for
  review before ordering.
- **Shop drawings**: the fabricator's detailed drawings (steel, rebar, millwork, curtain wall,
  ductwork, sprinklers). The designer reviews for general conformance; the trade keeps
  responsibility for dimensions and fit.
- **RFI (request for information)**: a written question to the designer when documents are
  unclear or conflict. Log them, number them, track response time; an RFI answer that adds cost
  becomes a change.
- **Changes**: CCDC uses **Change Orders** (agreed price and time) and **Change Directives**
  (proceed now, price later). AIA uses Change Orders, **Construction Change Directives** and
  Architect's Supplemental Instructions (no cost change). Never do extra work on a verbal
  instruction without writing it down the same day.
- **Daily logs**: weather, crews and headcount by trade, equipment, work done, deliveries,
  inspections, delays, incidents, photos. They win or lose delay claims.
- **Meeting minutes**: owner-architect-contractor (OAC) meetings, coordination, safety.
- **Closeout**: deficiency (punch) list, as-built drawings (red-lined changes), O&M manuals,
  warranties, spare parts and attic stock, training of the owner's staff, commissioning reports,
  final inspections and occupancy, lien releases or statutory declarations, final payment and
  holdback release.

## BIM

- A 3D model with data (sizes, products, systems), used for coordination, quantity take-off,
  4D (schedule) and 5D (cost) planning, and handover to facilities management.
- **LOD** (level of development) states how detailed each element is at each phase.
- A BIM execution plan sets who models what, file formats and the coordination schedule.

## Commissioning

**Commissioning (Cx)** verifies that building systems (HVAC, controls, lighting controls,
domestic hot water, envelope, fire and life-safety integration) are installed and work as the owner
needs. Steps: owner's project requirements, design review, pre-functional checklists, functional
performance tests, training, seasonal testing, final report. The energy codes require it on many
commercial buildings (IECC commercial provisions; NECB and provincial rules in Canada), and green
programs (LEED and others) require it. Guidance: ASHRAE Guideline 0 and Standard 202 (US), CSA
Z320 (Canada).

## Site logistics and quality control

**Site logistics plan** (a drawing, updated by phase): hoarding and fencing, gates, crane position
and swing radius, hoists, laydown areas, trailers, parking, delivery times and routes, traffic
control and street-occupation permits, waste bins, temporary power and water, neighbour
protection.

**Quality control:**
- An inspection and test plan listing what is checked, by whom and when (hold points before
  concealment).
- **Mock-ups** of envelope assemblies, finishes and curtain wall, approved before production.
- Third-party testing: concrete cylinders and slump, soil compaction, weld inspection, air and
  water tests on windows.
- First-installation inspections for each trade; photo documentation before closing walls and
  ceilings.

## Who's who

| Role | Job |
|---|---|
| Owner | pays, sets requirements, signs the contracts |
| Owner's representative / project manager | manages the project for the owner |
| Architect (prime consultant) | leads design, coordinates engineers, administers the contract, certifies payment |
| Engineer of record (structural, mechanical, electrical, civil, geotechnical) | designs and seals their discipline; field reviews |
| Building envelope consultant, fire protection engineer, Cx agent | specialist design and review |
| General contractor or construction manager | builds the project, manages subs, schedule, safety, cost |
| Superintendent | runs the site day to day |
| Project manager (contractor's) | contract, cost, schedule, submittals, RFIs, changes |
| Subcontractors / trade contractors | build their scope |
| Suppliers and fabricators | materials, shop drawings |
| Building official / inspectors | permit, code inspections, occupancy |
| Special inspectors and testing agencies | third-party inspection and testing |
| Surety, insurers, lender | bonds, coverage, financing draws |

Related: `codes-permits.md` (which code applies), `safety.md` (site safety and fall protection),
`engineering.md` (loads and when an engineer is needed), `estimating.md` and `pricing.md`
(bidding), `contracts-clients.md`.
