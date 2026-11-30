# Wood and steel framing

Last checked: November 2026. Covers platform framing, members and how they're sized, sheathing,
fastening, blocking, cutting limits, steel studs, trusses, and removing a bearing wall. It gives
methods and typical figures. **Joist, rafter, beam and header sizes come from the span tables in
the adopted code, a manufacturer's table, or an engineer, never from memory.** Loads and span
tables are explained in `engineering.md`.

**Which code:** Canada: National Building Code of Canada (NBC) 2020 Part 9 is what most provinces
use now; the NBC 2025 edition came out in early 2026 and provinces adopt it on their own timelines.
Quebec uses the Quebec Construction Code, Chapter I (Building), based on an NBC edition with Quebec
changes; Ontario has its own Building Code (OBC). US: the International Residential Code (IRC) 2021
or 2024 for houses, IBC for everything else, with state and city amendments. The local building
department has the final word on edition and amendments.

## Platform framing in one picture

Each floor is built as a platform (sill, rim, joists, subfloor), and the walls for the next storey
stand on it. Load runs down: roof to rafters or trusses, to top plates, to studs, to the floor
platform, to the wall below or a beam, to the foundation. **Every point load needs a solid path
straight down to the foundation** (squash blocks or solid blocking in floors, posts under beams,
not just subfloor). Balloon framing (studs running past the floors) is found in older houses; it
needs fireblocking at each floor where it's missing.

## Members and spacing

| Item | Common choices | Notes |
|---|---|---|
| Stud spacing | 400 mm (16 in) or 600 mm (24 in) on centre; 300 mm (12 in) for some loads | 600 mm (24 in) needs in-line framing (stud under each joist or truss) or a double top plate sized for it; check sheathing and drywall for the wider spacing |
| Wall studs | 38 x 89 mm (2x4), 38 x 140 mm (2x6) | 2x6 for deeper insulation and taller walls; stud height limits and spacing for storeys above are in the code's stud table |
| Bottom plate | single 2x | Treated lumber, or a sill gasket, where it sits on concrete |
| Top plate | double 2x, joints offset | Splices in the two plates offset by at least about 1.2 m (4 ft) is common practice; corners and intersections lapped or tied |
| Sill plate | 2x treated on a sill gasket | Anchored to the foundation with anchor bolts or straps at the spacing in the code |
| Floor joists | 2x8 to 2x12, I-joists, open-web trusses | Size from span tables |
| Rim / band | same depth as joists, or rim board for I-joists | Carries wall load and fastening |
| Subfloor | 15.5 to 19 mm (5/8 to 3/4 in) T&G plywood or OSB, glued and screwed or nailed | Panel span rating must match joist spacing |

**Grade stamps:** every structural piece needs a grade stamp (species group, grade, dryness). Span
tables are by species group and grade (for example, SPF No. 1/No. 2 in Canada; Douglas fir-larch,
hem-fir, SPF or southern pine in the US). Using No. 3 or stud grade where the table assumed No. 2
undersizes the floor.

## Headers (lintels) and beams

A header carries the load above an opening sideways to the jack (trimmer) studs, which carry it to
the plate below. Size depends on:

1. **Opening width** (span).
2. **What sits above**: roof only, roof plus one floor, roof plus two floors.
3. **Tributary width**: the building width (or half the joist span on each side) that loads it.
4. **Snow load** at the site (`engineering.md`).
5. **Material**: built-up 2x, LVL, glulam, steel.

**Method:** look up the opening in the header (lintel) span tables. In the US: IRC header span
tables in Section R602.7 (by building width, ground snow load and what the header supports). In
Canada: the lintel span tables in NBC Part 9, Section 9.23. For LVL, glulam or I-beams, use the
manufacturer's tables or software for that exact product. **Outside the tables (larger opening,
point load, snow load higher than the table, girder truss bearing on it) = engineered design.**

Practical points:
- Number of jack studs under each end comes from the table (wider openings and heavier loads need
  two or more).
- Built-up headers are nailed or screwed together per the fastening schedule; insulation or a foam
  spacer in exterior-wall headers cuts heat loss.
- Non-bearing walls (gable-end walls under trusses, many interior partitions) can use a flat 2x or
  a single header, but confirm the wall really is non-bearing first (below).

## Joists and rafters: using the span tables

1. Know the **live load** (bedrooms vs other rooms in the US; one floor load in Canada), the
   **dead load** (heavy tile or plaster raises it), and the **deflection limit** the table uses
   (L/360 is common for floors; stiffer for tile and stone, see `flooring-tile.md`).
2. Pick the **species and grade** you'll actually buy.
3. Pick the **spacing** (300, 400, 488 or 600 mm / 12, 16, 19.2 or 24 in).
4. Read the **maximum span** for each joist size; choose a size that covers your clear span.
5. For rafters: the table needs the **snow load** and whether a ceiling hangs on the rafters, and
   the span is the **horizontal** distance, not the sloped length.

Tables: US: IRC Section R502 (floor joists) and R802 (rafters and ceiling joists), or the American
Wood Council span tables. Canada: the span tables referenced from NBC Article 9.23.4.2, or the
Canadian Wood Council span book. A span that "just fits" with heavy tile, a cast-iron tub or a
piano on it is not a pass: that's a point or heavy load and needs a check.

**Rafter thrust:** rafters without a structural ridge beam push the walls out. Ceiling joists or
rafter ties low in the roof hold them in. Removing ceiling joists to make a cathedral ceiling, or
raising the ties high, needs a ridge beam or an engineered design.

## Engineered wood: I-joists, LVL, glulam, trusses

- **I-joists** (wood flanges, OSB web): long spans, straight, light. **Follow the maker's guide
  exactly**: web stiffeners where called for, rim board or blocking panels, squash blocks under
  point loads, and **only the holes the maker's chart allows**: never cut or notch the flanges.
  Holes in the web go by the chart (size vs distance from the support); knockouts are pre-marked.
- **LVL and PSL** (laminated veneer / parallel strand lumber): beams and headers. Multiple plies
  are fastened per the maker's pattern; side-loaded beams need more fastening.
- **Glulam**: large beams, often exposed. Camber up.
- **Engineered trusses (roof and floor): never cut, notch, drill, or remove a web or chord.**
  Each piece is designed. Damaged or altered truss = repair design from the truss maker or an
  engineer, in writing. Install with the permanent bracing shown on the truss drawings, and the
  temporary bracing from the truss industry guides (BCSI in the US) during erection: unbraced
  trusses fall like dominoes. Girder trusses carry other trusses and have their own bearing
  needs. Keep the truss layout and drawings on site for the inspector.

## Sheathing

| Use | Typical material | Install basics |
|---|---|---|
| Walls | 11 mm (7/16 in) OSB or 12.5 mm (1/2 in) plywood; sometimes fibreboard or foam (not structural) | Long side vertical or horizontal per bracing design; edges on framing or blocked where bracing requires |
| Roof | Rated OSB or plywood matching rafter/truss spacing (span rating such as 24/16) | About 3 mm (1/8 in) gap at edges and ends; H-clips or blocking at unsupported edges where the rating or code needs it |
| Subfloor | T&G rated panel | Glue and screws or ring-shank nails; leave the maker's gaps |

**Wall bracing** keeps the house from racking in wind and earthquakes. The IRC (Section R602.10)
and NBC Part 9 set bracing amounts and lengths by wind and seismic zone. Big window walls,
garage fronts and open corners often need portal frames or engineered bracing.

## Fastening

- Every connection has a fastener size, type and spacing in the code's **fastening schedule** (IRC
  Table R602.3(1); NBC Part 9 nailing tables in Section 9.23). Engineered products and hangers have
  their own schedules.
- **Use the fastener the hanger or connector calls for**: the right nail diameter and length in
  every hole. Drywall screws and deck screws are not structural fasteners.
- Nail guns: the nail must match the schedule's diameter and length. Clipped-head nails are not
  allowed in some high-wind areas.
- Sheathing nails: edges and field spacing from the schedule or the bracing/shear wall design;
  don't overdrive (a nail head crushed through the panel's skin loses strength).
- **Treated lumber needs corrosion-resistant fasteners** (hot-dip galvanized or stainless), see
  `exteriors.md`.

## Blocking and fireblocking

**Blocking** (solid wood between joists or studs) supports sheathing edges, carries point loads,
braces joists against rolling (bridging at mid-span on long spans), and backs cabinets, grab bars,
TV mounts and handrails. Add it before drywall.

**Fireblocking** closes concealed spaces so fire and smoke can't run through walls and floors:
- At ceiling and floor levels in stud walls, and horizontally at intervals in tall walls (the IRC
  says no more than 10 ft / 3 m horizontally in concealed spaces such as furred walls).
- At the junction of walls and ceilings, soffits and dropped ceilings, stair stringers at top and
  bottom.
- Around pipes, vents, ducts and wires where they pass through top and bottom plates: sealed with
  an approved fire-rated sealant or material.
- Materials: 2x lumber, two layers of 1x with joints staggered, 12.7 mm (1/2 in) drywall, OSB or
  plywood of set thickness, mineral wool batts secured in place, or listed products.
- In Canada, NBC Part 9 calls these **fire blocks** (Section 9.10.16); the rules are similar in
  intent but not identical. Fire separations (between units, garage to house) are a different
  thing: rated assemblies with sealed penetrations, see `drywall-paint.md` and `codes-permits.md`.

## Notching and boring limits

**These are common model-code figures. Check the edition your area adopted, and for I-joists,
LVL and trusses use the maker's rules instead (no notching of engineered flanges, ever).**

| Member | US (IRC, sawn lumber) | Canada (NBC Part 9, sawn lumber) |
|---|---|---|
| Joist notch | Max 1/6 of depth; not in the middle third of the span; at the ends up to 1/4 of depth | Top edge only, near the support (within half the joist depth of the bearing), max 1/3 of depth, unless the joist is sized up by the notch depth |
| Joist hole | Max 1/3 of depth; at least 2 in (51 mm) from top and bottom edges; not too close to a notch | Max 1/4 of depth; at least 50 mm (2 in) from either edge, unless the joist is sized up by the hole |
| Bearing (load-bearing) stud | Notch max 25% of width; bore max 40% (up to 60% if the stud is doubled, with limits) | Notch or bore so at least 2/3 of the depth stays intact, unless reinforced |
| Non-bearing stud | Notch max 40%; bore max 60% | At least 40 mm (1-9/16 in) of depth left |
| Top plate cut more than half its width | Steel strap across the cut (size and nailing in code) | Reinforce the plate to restore strength |

Other rules: keep holes and notches away from beam bearing points; never notch the bottom edge of a
joist mid-span; drill holes in a line near mid-depth; use nail plates (protective steel plates)
where pipes or cables run within about 32 mm (1-1/4 in) of the stud face, see `electrical.md` and
`plumbing.md`. A beam or girder has its own limits: ask the engineer or maker.

## Steel stud framing

- **Non-structural (interior partitions)** vs **structural (load-bearing, exterior curtain walls)**.
  Specify by **thickness in mils** (thousandths of an inch); gauge is only a rough reference.

| Mils | About gauge | Typical use |
|---|---|---|
| 18 | 25 | Light interior drywall partitions |
| 27 to 30 | 22 to 20 (drywall grade) | Taller interior walls, behind tile, door frames |
| 33 | 20 (structural) | Light structural |
| 43 | 18 | Structural walls, joists |
| 54 | 16 | Structural |
| 68 | 14 | Heavier structural |
| 97 | 12 | Heavy structural |

- Product names encode size: 362S162-43 means 3-5/8 in (92 mm) web, stud with flange 1-5/8 in,
  43 mil steel.
- Height and spacing limits come from the maker's **limiting height tables** (by deflection limit,
  L/240 for drywall, L/360 or L/600 for brittle finishes like tile or stone).
- Fasten with self-drilling or self-piercing screws; cut with snips or a chop saw with a metal blade
  (eye and hearing protection, hot sharp burrs; gloves).
- Use pre-punched knockouts for services; bushings or grommets protect cables and pipes from the
  sharp edges.
- Wood blocking or steel backing for cabinets, grab bars and doors.
- Structural steel framing (load-bearing walls, joists, trusses) is designed by an engineer in most
  commercial work; see `commercial-large.md`.

## Moisture content of lumber

- Kiln-dried framing lumber is stamped **S-DRY, KD or KD-19**: dried to 19% moisture content or
  less. **S-GRN** (green) was surfaced wet and will shrink a lot.
- Codes generally expect framing to be at or below about 19% when it's closed in. Check with a
  pin moisture meter (set for species) before insulating and drywalling; wet framing grows mould,
  shrinks, and pops nails and cracks drywall.
- Shrinkage happens across the grain (width and thickness), barely along the length. A tall
  platform-framed building settles through its plates and joists; mid-rise wood (5 and 6 storeys)
  needs shrinkage details designed in.
- Store lumber off the ground, covered on top, with air under the cover. Rained-on framing usually
  dries out if given time and air; don't close in until it reads dry.

## Load-bearing walls: how to tell, and how to remove one

**Signs a wall is bearing (none is proof alone):**
- Joists or rafters land on it, or splice or lap over it.
- It's near the middle of the house running perpendicular to the joists.
- Another wall, beam or post is directly above or below it, or a beam in the basement runs under
  it.
- Exterior walls are almost always bearing (gable ends under trusses carry less, but still hold
  wind and some load).
- Trusses usually span wall to wall, but some are designed to bear on an interior wall, or have
  girder trusses with point loads. Check the truss drawings.

**Look from the attic and the basement or crawlspace.** If in doubt, treat it as bearing and get
an engineer or experienced designer to confirm.

**Removal process (method, not a design):**
1. **Get the beam designed.** A new beam carrying a floor or roof needs a span table check at
   minimum, usually an engineer's or maker's sizing, and a permit almost everywhere. The posts at
   each end and the load path under them to the foundation are part of the design (a new point load
   on a slab or a single floor joist is a common failure).
2. **Check for services**: wires, pipes, ducts and gas inside the wall. Shut off and reroute with
   the licensed trades (`electrical.md`, `plumbing.md`, `hvac.md`).
3. **Shoring:** build temporary walls on **both sides** of the wall (when joists land from both
   sides), about 600 mm to 1 m (2 to 3 ft) away: a 2x plate on the floor, a 2x plate under the
   ceiling joists, studs or adjustable steel shores snug between them. Spread loads onto the floor
   below with planks, and **shore the floor underneath too** if it isn't over a slab or beam.
   Don't jack up the ceiling: just snug the shores.
4. Remove drywall and the wall; cut nails, don't pry the joists.
5. Install the beam (dropped below or flush with hangers), posts or jack studs, and the solid
   blocking or posts under them down to the foundation. Fasten per the design.
6. **Inspection** before closing up, where required.
7. Remove shoring slowly, watching for movement.

Danger: ceilings can drop without warning, and a wall removed without shoring can bring the floor
above down with it. Keep people out of the zone under the shores until the beam is in. More in
`demolition-hazards.md` (asbestos, lead paint, plaster dust in older walls) and `safety.md`.

## Common framing mistakes

- Joists or beams sized from memory instead of the table, or using lumber grade lower than the table
  assumed.
- Point loads (posts, girder trusses, beam ends) landing on nothing solid below.
- Over-notched joists and studs from plumbing and HVAC runs; cut I-joist flanges.
- Cut or modified trusses; trusses not braced per the drawings.
- Missing hangers, or hangers with missing or wrong nails.
- Headers missing over openings in bearing walls, or one jack stud where two were needed.
- Missing fireblocking at penetrations and soffits.
- Wall bracing short at garage fronts and big window walls.
- Wet lumber closed in; mould and shrinkage cracks later.
- Treated lumber with plain steel fasteners or hangers (they rust out).
- Sill plates on concrete without treated wood or a gasket, or anchors missing.
- Rafter ties removed, leaving walls to spread.
- No blocking for cabinets, grab bars, railings.
