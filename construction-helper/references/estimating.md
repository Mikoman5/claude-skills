# Estimating: estimate types, takeoffs, waste, labour and a worked example

Last checked: November 2026. How to build an estimate a contractor can trust, from a one-day
repair to a commercial bid. This file gives methods and typical factors, **never current prices**:
material and labour costs change by region and by month, so check current supplier prices and
your own job records. Pricing the estimate (markup, overhead, profit) is in `pricing.md`.

## The five kinds of estimate

| Type | How it's built | When to use it | Typical accuracy |
|---|---|---|---|
| **Ballpark / order of magnitude** | Gut feel or past similar jobs ("kitchens like this ran 40 to 60k") | First phone call, screening a lead | Wide; say it out loud as a range |
| **Square-foot / square-metre** | Area x a cost per ft² or m² from past jobs or a cost book | Feasibility, budget for a client or lender | Wide; depends on how alike the jobs are |
| **Assembly (systems)** | Priced assemblies: "2x6 exterior wall, insulated, sheathed, drywalled, per linear foot" | Design development, comparing options | Better; still misses job specifics |
| **Unit-price** | Quantity of each item x a unit rate (per m³, per ft², per fixture) | Civil, repetitive work, contracts paid by unit | Good if quantities are measured |
| **Detailed (bottom-up)** | Full takeoff of every material, every labour task, every sub, equipment, overhead | Fixed-price bids, the contract price | Best; only as good as the drawings and scope |

**Never give a ballpark as a price.** Put "budget range only, not a quote" in writing, and say
what would move it.

### AACE estimate classes (the principle)

AACE International's Recommended Practice 18R-97 sorts estimates into **Class 5 (least
defined) to Class 1 (most defined)**. The class depends on **how complete the project
definition is**, not on how much effort went into the spreadsheet. A Class 5 estimate made at
concept stage can be off by roughly **-20% to -50% on the low side and +30% to +100% on the
high side**; the range narrows as drawings, specs and site information firm up. Use the idea
even on small jobs: **tell the client which stage the number belongs to** and how wide it is.
For the exact ranges of each class, look up the current AACE document for the industry
(process plants and buildings use different tables).

## Takeoff: measuring quantities

Work from the drawings, a site measure, or both. Rules that prevent most takeoff errors:

- **One method, every time**: go in the same order (site, foundation, structure, envelope,
  rough-ins, finishes), colour-mark what you've counted, and keep the takeoff sheet with the job.
- **Measure net, then add waste as a separate line** so you can check it later.
- **Write down units on every line.** Mixing m² and ft² is the classic error.
- **Check the scale** on PDFs and prints; measure a known dimension first.
- **Re-measure the big-money items twice** (concrete, framing, roofing, tile).

### Quantity formulas

| Item | Formula | Notes |
|---|---|---|
| **Area (floor, wall, ceiling)** | length x width (rectangles); split odd shapes into rectangles and triangles (½ x base x height) | Wall area = perimeter x height, minus large openings |
| **Volume** | length x width x depth | Keep all three in the same unit first |
| **Concrete** | m³ = L(m) x W(m) x D(m). yd³ = L(ft) x W(ft) x D(ft) ÷ 27 | 100 mm (4 in) slab: 1 m³ covers about 10 m²; 1 yd³ covers about 81 ft². Round **up** to the plant's ordering increment |
| **Footing / wall** | cross-section area x length | Column (round): π x r² x height |
| **Linear items** | total running length (baseboard, trim, fascia, gutters, edging) | Order in stock lengths and count the joints and cut-offs |
| **Counts** | count each item (doors, windows, fixtures, outlets, light boxes) | Make a count sheet; tick them off on the drawing |
| **Drywall sheets** | (wall area + ceiling area) ÷ sheet area, then add waste | 4 x 8 ft sheet = 32 ft² (about 2.97 m²); 4 x 12 ft = 48 ft² (about 4.46 m²). Metric sheet 1,220 x 2,440 mm ≈ 2.98 m² |
| **Paint** | area ÷ coverage per litre or gallon x number of coats | Use the **label's** spread rate. Many wall paints are in the order of 9 to 10 m² per litre (about 350 to 400 ft² per US gallon) per coat on smooth primed surfaces; rough, porous or new drywall uses more. Primer counts as its own coat |
| **Studs (one wall)** | (wall length ÷ spacing) + 1, then add for corners, intersections, openings | At 16 in (406 mm) on centre: length in ft x 0.75 + 1. Quick check: about **one stud per linear foot of wall** covers the extras on a typical house. Plates: 3 x wall length (one bottom, two top) |
| **Shingles** | roof area ÷ 100 ft² = **squares** | 1 square = 100 ft² = 9.29 m². Most asphalt shingles come 3 bundles per square (some heavy laminates 4: read the wrapper). Measure the **sloped** area, not the footprint: footprint x the pitch factor |
| **Tile / flooring** | net area + waste % ÷ box coverage, round up to whole boxes | Buy all boxes from the same lot (shade/batch number) |
| **Sheathing / subfloor** | area ÷ 32 ft² (4 x 8 sheet) | Add waste for hips, valleys, gables |
| **Insulation** | area ÷ coverage per bag or batt bundle at the R-value needed | Bag labels list coverage per R-value for blown products |

**Roof pitch factor** (sloped area ÷ plan area): 4/12 ≈ 1.054, 6/12 ≈ 1.118, 8/12 ≈ 1.202,
10/12 ≈ 1.302, 12/12 ≈ 1.414. It comes from the right-triangle math (√(rise² + run²) ÷ run), so
work it out for any pitch.

### Waste factors

Typical ranges seen in trade guides and estimating practice. Track your own: your crew, your
layouts and your suppliers set your real number.

| Material | Typical waste | Go higher when |
|---|---|---|
| Concrete (ready-mix) | 5 to 10% | Uneven subgrade, pumped pours, irregular forms |
| Framing lumber | 5 to 15% | Lots of corners and openings, complex roofs, poor-grade lumber |
| Sheathing, subfloor | 5 to 10% | Hips, valleys, angled walls |
| Drywall | 10 to 15% | Many openings, high walls, small rooms, sloped ceilings |
| Paint | Not a %: plan by coverage, add about 10% for touch-up | Dark-to-light colour change, rough or new surfaces |
| Asphalt shingles | 10% (simple gable) to 15% (hip roofs) | Many valleys, dormers, short runs |
| Siding | 10 to 15% | Lots of gables and openings |
| Tile, straight lay | 10% | Small rooms, lots of cuts, large-format tile |
| Tile, diagonal or herringbone | 15 to 20% | Patterns, natural stone with variation |
| Hardwood, laminate, vinyl plank | 5 to 10% | Angled rooms, diagonal lay, many doorways |
| Carpet | 10 to 15% | Seams, stairs, pattern matching |
| Insulation | 5 to 10% | Many framing obstructions |

Also keep a few **spare tiles and boards** for the client: future repairs need the same lot.

## Labour

Labour is where estimates go wrong most. Materials are on the invoice; labour is a guess unless
you have data.

### Build your own production rates

1. **Track hours by task on every job.** Cost codes on time sheets: "demo", "framing", "drywall
   hang", "tape", "tile floor", "tile walls". Phone time-tracking apps make this easy.
2. **Track the quantity installed** for the same task (m² of tile, sheets of drywall, linear
   metres of baseboard).
3. **Divide**: hours ÷ quantity = your rate (for example, crew-hours per m² of wall tile).
4. **Keep several jobs' worth** and look at the range, not one number. Note what made the slow
   jobs slow (access, occupied home, small rooms, winter, a new hire).
5. **Adjust for the job**: height and ladders, tight spaces, stairs with no elevator, occupied
   house protection, small quantities (setup time doesn't shrink with the job), travel and
   parking.

**Small jobs carry a minimum**: setup, travel, protection, clean-up and a trip to the supplier
can take half a day even for a one-hour fix. Price a minimum charge.

### Published sources

Cost books and databases (RSMeans is the best known; there are others, plus Canadian and
provincial guides) give national average unit costs and labour hours with **location factors**.
Use them as a **cross-check and for work you rarely do**, not as your price: they assume average
crews and conditions, and the dollars date fast. Your own records beat any book.

### Labour cost per hour

Wage alone isn't the cost. Multiply hours by a **burdened** rate (wage plus payroll taxes,
workers' comp, benefits, vacation and holidays). How to work that rate out, Quebec CCQ and US
specifics included, is in `pricing.md`.

## Equipment and rentals

Give equipment its own lines so it isn't forgotten:
- **Rentals**: daily, weekly or monthly rate (weekly is often cheaper than 4 days), delivery and
  pickup, fuel, damage waiver, consumables (blades, bits), operator if supplied.
- **Owned equipment**: charge it to jobs at an internal rate that covers ownership (payment or
  depreciation, insurance, storage) plus operating cost (fuel, maintenance, repairs). If you don't,
  the cost hides in overhead and you underprice equipment-heavy jobs.
- **Small tools and consumables**: many contractors add a small % of labour for blades, bits,
  tape, poly, screws and cleaning; set it from your own spending.
- **Site costs**: dumpster or bin (size, number of swaps, weight limits), toilet, temporary
  heat and power, fencing, protection (floor, dust walls), permits, parking.

## Subcontractor quotes and bid levelling

Get **at least two or three quotes** for each trade on bigger jobs, in writing, against **the
same scope**. Then **level** them so you compare like with like:

1. Make a table: one column per sub, one row per scope item from your scope sheet.
2. Mark each item **included / excluded / not mentioned**.
3. **Price the gaps**: if Sub A excludes the permit or disposal and Sub B includes it, add your
   cost for that item to A's number.
4. Check **conditions**: validity period, deposit, payment terms, schedule, number of mobilizations,
   overtime, winter conditions, who supplies what.
5. Check the **sub's paperwork**: licence (RBQ in Quebec, state licence in the US), insurance
   certificate, workers' comp clearance (in Quebec, a CNESST letter; CCQ status for construction
   work), and references. In several places the general contractor can be held liable for a sub's
   unpaid premiums or wages, so get proof they're in good standing.
6. The **lowest number isn't the cheapest sub** if it leaves gaps, delays the job or comes back
   with change orders.

**Electrical, plumbing and gas** are licensed trades almost everywhere (in Quebec: CMEQ
electricians, CMMTQ plumbers). Price them from a licensed sub's quote, never from a guess.

## Contingency and allowances

- **Contingency** = money for risk you can't see yet (what's behind the wall, rot, old wiring,
  soil). It's a **% of cost** set by how much is unknown: lower for new work on complete
  drawings, higher for renovations of old buildings. Decide whether it's **shown to the client**
  (and returned if unused, common in cost-plus) or **built into a fixed price** (your risk).
- **Allowance** = a placeholder amount for something the client hasn't chosen yet ("tile
  allowance: $X per ft²", "light fixtures allowance: $X"). Write what it covers (material only or
  supply and install), and that **the price goes up or down** by the difference, with your markup
  on any overage. Unrealistic low allowances are a top source of client anger.

## Assumptions and exclusions list

Every estimate needs a written list. It protects you and tells the client what they're buying.
Typical lines:

- Based on drawings dated ___ / site visit on ___.
- **Excludes**: permits and fees (or includes, say which), engineering, asbestos, lead or mould
  testing and abatement (see `demolition-hazards.md`), structural repairs found after opening walls,
  electrical panel or service upgrades, moving furniture, appliances, window coverings, landscaping
  repair, after-hours work.
- **Assumes**: normal working hours, clear access, parking at the door, water and power
  available, client choices made by a set date, no winter conditions (or winter included).
- Allowances listed with amounts.
- Price valid for ___ days (material prices move).
- Taxes shown separately (see `invoicing-tax.md`).

## Worked example: small bathroom remodel

**Job**: gut and rebuild a 1.5 x 2.4 m (5 x 8 ft) main bathroom, ceiling 2.4 m (8 ft). New tub
with tiled surround, toilet, vanity, tile floor, new drywall, paint, fan. Plumbing fixtures in
the same locations. Existing house, built before 1980.

> **All unit costs and hours below are made-up placeholders to show the structure. They are
> not real prices or production rates.** Replace every one with current supplier prices,
> sub quotes and your own labour data.

### Takeoff

| Item | Calculation | Quantity |
|---|---|---|
| Floor area | 1.5 x 2.4 m (5 x 8 ft) | 3.6 m² (40 ft²) |
| Wall area | perimeter 7.8 m (26 ft) x 2.4 m (8 ft) = 18.7 m² (208 ft²), minus door ~1.6 m² (17 ft²) | ~17.1 m² (191 ft²) |
| Tub surround tile | 3 walls around a 1.5 m (5 ft) tub, to about 2.1 m (7 ft) high: back 1.5 x 2.1 + 2 ends 0.76 x 2.1 | ~6.3 m² (68 ft²) |
| Drywall (walls not tiled + ceiling) | 17.1 - 6.3 = 10.8 m² walls + 3.6 m² ceiling = 14.4 m² (155 ft²); ÷ 2.97 m² sheet = 4.8 | 5 sheets + 15% waste → 6 sheets (moisture-resistant), plus tile backer board for the surround |
| Floor tile | 3.6 m² + 10% | ~4.0 m² (43 ft²) |
| Wall tile | 6.3 m² + 10 to 15% | ~7.1 m² (76 ft²) |
| Paint | walls 10.8 m² + ceiling 3.6 m² = 14.4 m² x 3 coats (primer + 2) ÷ 9 m²/L | ~4.8 L: buy 1 US gal (3.78 L) + 1 qt, or a 3.78 L can + 1 L can, per label coverage |

### Estimate sheet (structure)

| Code | Item | Qty | Unit | Unit cost (EXAMPLE) | Total (EXAMPLE) |
|---|---|---|---|---|---|
| 01 | Protection, dust wall, floor cover | 1 | lot | $150 | $150 |
| 02 | Demolition, labour | 12 | h | $60 | $720 |
| 02 | Bin / disposal | 1 | ea | $400 | $400 |
| 03 | Pre-demo hazard test (pre-1980: plaster, joint compound, flooring) | 1 | lot | $300 | $300 |
| 04 | Framing repairs, blocking for grab bars and vanity | 1 | lot | $250 | $250 |
| 05 | Plumbing rough-in and finish (licensed sub quote) | 1 | quote | $3,000 | $3,000 |
| 06 | Electrical: fan, GFCI/receptacle, lighting (licensed sub quote) | 1 | quote | $1,200 | $1,200 |
| 07 | Drywall, moisture-resistant, 6 sheets + backer board, supplies | 1 | lot | $350 | $350 |
| 07 | Drywall hang, tape, finish, labour | 14 | h | $60 | $840 |
| 08 | Waterproofing membrane, surround | 7 | m² | $25 | $175 |
| 09 | Tile, floor + wall (allowance) | 11.1 | m² | $50 | $555 |
| 09 | Setting materials, grout, trims | 1 | lot | $250 | $250 |
| 09 | Tile install, labour | 24 | h | $60 | $1,440 |
| 10 | Tub, toilet, vanity, faucet set (allowance) | 1 | lot | $2,000 | $2,000 |
| 11 | Paint and supplies | 1 | lot | $120 | $120 |
| 11 | Paint labour | 6 | h | $60 | $360 |
| 12 | Accessories, mirror, door hardware, install | 1 | lot | $300 | $300 |
| 13 | Permit (if required locally) | 1 | ea | $200 | $200 |
| 14 | Final clean | 3 | h | $60 | $180 |
| | **Direct cost subtotal** | | | | **$12,790** |
| | Contingency (example 10%, older house) | | | | $1,279 |
| | **Cost before overhead and profit** | | | | **$14,069** |
| | Overhead and profit: see `pricing.md` | | | | |
| | Sales taxes: see `invoicing-tax.md` | | | | |

Notes on the example:
- Labour shows a **burdened** rate, not the wage.
- **Allowances** are flagged so the client knows those lines can change.
- **Licensed trades** come from sub quotes.
- **Hazard testing** before demolition is listed because pre-1980 materials may contain asbestos
  or lead (see `demolition-hazards.md`). If found, abatement is an extra.
- The assumptions/exclusions list goes with it: same fixture locations, no subfloor or joist
  repair beyond the lot amount, no window work, client choices by a set date.

## Check before sending

- Units consistent; totals add up; quantity x unit cost on every line.
- Every scope item from the drawings or walk-through has a line (walk the job in your head,
  start to finish: protection, demo, disposal, rough-in, inspection, close-in, finish, clean).
- Waste and contingency are separate lines.
- Subs leveled; licensed trades quoted.
- Assumptions, exclusions, allowances, validity date written.
- Compare to a past similar job per m² or ft². If it's far off, find out why before sending.
- After the job: **compare actual to estimate** (job costing in `accounting-finance.md`) and
  update your rates. That's how estimates get better.
