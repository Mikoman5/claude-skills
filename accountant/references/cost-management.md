# Cost management: cost behaviour, break-even, costing systems, variances, pricing, unit economics

Last checked: December 2026. Fixed, variable and mixed costs; contribution margin; break-even and
margin of safety; job, process and activity-based costing; standard costs and variances;
pricing, including markup vs margin; make-or-buy and relevant costs; capacity and bottlenecks;
inventory ordering (EOQ); and unit economics (CAC, LTV, payback). These are management accounting
methods, the same in every country; tax and financial reporting rules for inventory and cost of
sales are in `bookkeeping.md` and `financial-statements.md`. All examples use made-up numbers.

## Cost behaviour

| Type | Behaves | Examples |
|---|---|---|
| **Variable** | Total moves in proportion to volume; constant per unit | Materials, sales commissions, card processing fees, hourly labour paid only for jobs worked |
| **Fixed** | Total stays the same within a range of activity (the **relevant range**); per unit falls as volume rises | Rent, insurance, salaried staff, software subscriptions, depreciation |
| **Mixed (semi-variable)** | A fixed part plus a variable part | Phone plan with overage, vehicle costs, utilities |
| **Step-fixed** | Fixed until capacity runs out, then jumps | A supervisor per 8 crews, a second van, a bigger warehouse |

**Splitting mixed costs**: the **high-low method** takes the highest- and lowest-activity months:
variable cost per unit = (cost at high - cost at low) / (activity at high - activity at low);
fixed = total cost - variable x activity. A **regression** on 12+ months of data is more reliable
(`data-analysis.md`).

Other terms: **direct costs** can be traced to a product or job; **indirect costs (overhead)**
can't, and are allocated. **Sunk costs** are already spent and irrelevant to decisions.
**Opportunity cost** is the benefit given up by choosing one option over another.

## Contribution margin

**Contribution margin (CM)** = revenue - variable costs. It's what each sale contributes toward
fixed costs and then profit.

- CM per unit = price - variable cost per unit
- **CM ratio** = CM / revenue
- Profit = total CM - fixed costs

Example: a residential cleaning visit sells for $200. Cleaner wages and payroll costs for the
visit $95, supplies $8, travel $7, card fee $5: variable cost $115. CM = $85 per visit; CM
ratio = 42.5%.

Contribution margin drives short-term decisions: which services to push, whether a discount
pays, which customers are worth keeping. A product with a positive CM helps cover fixed costs
even if its "fully loaded" cost shows a loss, as long as it doesn't displace something better.

## Break-even and margin of safety

| Measure | Formula |
|---|---|
| **Break-even units** | Fixed costs / CM per unit |
| **Break-even revenue** | Fixed costs / CM ratio |
| **Units for a target profit** | (Fixed costs + target profit) / CM per unit |
| **Margin of safety** | (Actual or budgeted sales - break-even sales) / actual or budgeted sales |
| **Degree of operating leverage (DOL)** | CM / operating profit. A 10% change in sales changes profit by about DOL x 10% |

Example (continuing): monthly fixed costs $25,500 (office, scheduler's salary, software,
insurance, vehicles' fixed costs, owner's salary).

- Break-even = 25,500 / 85 = **300 visits a month** (= $60,000 revenue = 25,500 / 0.425).
- Budget 400 visits: revenue $80,000; CM $34,000; profit $8,500.
- Margin of safety = (80,000 - 60,000) / 80,000 = **25%**: sales can fall a quarter before
  losses start.
- DOL = 34,000 / 8,500 = 4: a 10% drop in visits cuts profit by about 40%.

With several products, use the **weighted average CM** based on the sales mix; if the mix
shifts toward low-margin items, break-even rises.

## Costing systems

| System | Used when | How it works |
|---|---|---|
| **Job costing** | Each job or order is different: construction, custom manufacturing, renovations, law and accounting firms, deep cleans and move-outs | A **job cost sheet** per job collects direct materials, direct labour (timesheets) and applied overhead. Compare actual to the quote on every job |
| **Process costing** | Identical units in a continuous flow: food, chemicals, paint, bottling | Costs collected by department per period and divided by **equivalent units** (partly finished units counted by % complete) |
| **Hybrid / operation costing** | Batches with shared processes and different materials (clothing, furniture) | Materials by batch, conversion costs by process |

**Overhead application**: a **predetermined overhead rate** = budgeted overhead / budgeted
allocation base (labour hours, machine hours, or labour cost), set before the year. Applied
overhead = rate x actual base. Differences between applied and actual (**under- or over-applied
overhead**) are adjusted at period end.

**Absorption vs variable costing**: absorption (full) costing puts fixed production overhead into
inventory, as financial reporting frameworks and tax require for manufactured goods; variable
(direct) costing expenses it in the period, better for internal decisions. When inventory
builds up, absorption costing shows higher profit, which can tempt over-production.

## Activity-based costing (ABC)

Traditional costing spreads overhead on one base (often labour hours), which overcharges simple,
high-volume products and undercharges complex, low-volume ones. **ABC** assigns overhead by the
activities that cause it:

1. Identify the main activities (scheduling, setups, quality checks, customer support, billing).
2. Pool each activity's cost.
3. Choose a **cost driver** for each (number of schedule changes, setups, inspections, support
   tickets, invoices).
4. Rate = activity cost / total driver volume.
5. Charge each product, service or customer by its use of each driver.

ABC often reveals that a few customers or products absorb much of the overhead (many small
orders, frequent changes, heavy support). Use it for pricing and customer profitability; it's
usually too heavy to run monthly in a small business, so do it as a periodic study.

## Standard costing and variances

A **standard cost** is what a unit should cost: standard quantity x standard price for each
input. Comparing actual with standard isolates why costs differ.

AQ = actual quantity, SQ = standard quantity allowed for actual output, AP = actual price,
SP = standard price; AH = actual hours, SH = standard hours allowed, AR = actual rate,
SR = standard rate.

| Variance | Formula | Usually owned by |
|---|---|---|
| **Material price** | (AP - SP) x AQ purchased | Purchasing |
| **Material quantity (usage)** | (AQ used - SQ) x SP | Production |
| **Labour rate** | (AR - SR) x AH | HR / scheduling (overtime, wrong grade of worker) |
| **Labour efficiency** | (AH - SH) x SR | Supervisors, training, equipment |
| **Variable overhead spending** | Actual variable overhead - (AH x standard variable overhead rate) | Department managers |
| **Variable overhead efficiency** | (AH - SH) x standard variable overhead rate | Same as labour efficiency |
| **Fixed overhead budget (spending)** | Actual fixed overhead - budgeted fixed overhead | Managers |
| **Fixed overhead volume** | Budgeted fixed overhead - (SH x standard fixed overhead rate) | Reflects using more or less capacity than planned, not spending |
| **Sales price** | (Actual price - budgeted price) x actual units sold | Sales |
| **Sales volume** | (Actual units - budgeted units) x budgeted CM per unit | Sales |

Positive results in these formulas are **unfavourable** for costs. Example: standard for a
standard home clean is 3.0 hours at $28 = $84. Last month 300 cleans took 960 hours at an
average $29.

- SH = 300 x 3.0 = 900. Labour rate variance = (29 - 28) x 960 = **$960 U**.
- Labour efficiency variance = (960 - 900) x 28 = **$1,680 U**.
- Total labour variance = 960 x 29 - 900 x 28 = 27,840 - 25,200 = **$2,640 U** (= 960 + 1,680).

Then ask why: new staff, harder homes than quoted, travel time booked as cleaning time?

Variances interact: cheaper material (favourable price) can cause waste (unfavourable usage).
Judge them together, and update standards when the process changes.

## Pricing

| Method | How | Watch for |
|---|---|---|
| **Cost-plus** | Full cost per unit + a markup % | Easy and defensible, but ignores what customers will pay; if costs are wrong, so is the price |
| **Value-based** | Price set by the value to the customer and alternatives available | Needs customer insight; usually the most profitable |
| **Competitive / market** | Price relative to competitors | Race to the bottom if your costs are higher |
| **Target costing** | Market price - required margin = cost the product must be made for | Works backward; common in manufacturing |
| **Tiered / good-better-best** | Several packages | Most buyers pick the middle; anchor with the top |
| **Hourly vs flat rate** | Time billed vs fixed price per job | Flat rates reward efficiency but need good estimates |

### Markup vs margin

**Markup** is profit as a % of cost; **margin** is profit as a % of selling price. Confusing them
is one of the most common pricing errors.

- Margin = markup / (1 + markup)
- Markup = margin / (1 - margin)
- Price for a target margin = cost / (1 - margin)

| Markup on cost | Gross margin on price | Cost $100 sells for |
|---|---|---|
| 10% | 9.1% | $110 |
| 20% | 16.7% | $120 |
| 25% | 20.0% | $125 |
| 33.3% | 25.0% | $133.33 |
| 50% | 33.3% | $150 |
| 66.7% | 40.0% | $166.67 |
| 100% | 50.0% | $200 |
| 150% | 60.0% | $250 |

To earn a 40% margin on a $100 cost, price at 100 / (1 - 0.40) = $166.67, not $140.

**Discounts** need more volume to break even: with a 40% CM ratio, a 10% price cut means volume
must rise by 10 / (40 - 10) = 33% just to keep the same contribution. Formula: required volume
increase = discount % / (CM % - discount %).

Price rules: in Canada, the Competition Act prohibits price-fixing with competitors and
misleading price claims; the US (Sherman Act, FTC Act), the UK (Competition Act 1998, consumer
protection law) and the EU (Article 101 TFEU, Unfair Commercial Practices Directive) have
equivalents. Never agree prices with competitors.

## Make-or-buy and relevant costs

A **relevant cost** is a future cost that differs between the options. Ignore sunk costs and
fixed costs that stay the same either way.

Example: making a part costs $12 per unit (materials 5, labour 4, variable overhead 1, allocated
fixed overhead 2). A supplier offers $10.

- If the $2 of fixed overhead continues regardless, the relevant cost of making is $10: **no
  saving** from buying, and you lose control of quality.
- If buying lets you avoid $1.50 of fixed cost per unit (a lease you can cancel) or use the space
  for something earning more, buying wins.

Also consider: quality, reliability, lead times, the supplier's bargaining power, know-how you'd
lose, and employees affected. Same logic applies to **special orders** (accept if price exceeds
relevant cost and spare capacity exists, and it won't undercut regular prices), **dropping a
product or customer** (compare its contribution with the fixed costs that would actually
disappear) and **sell now or process further**.

## Capacity and bottlenecks

- **Practical capacity**: what you can realistically produce allowing for breaks, maintenance and
  travel, below theoretical maximum. **Utilization** = actual / practical capacity.
- **Bottleneck (constraint)**: the step with the least capacity limits the whole system. An hour
  lost at the bottleneck is an hour lost for the business; an hour saved elsewhere is often
  worth nothing.
- When capacity is limited, rank products by **contribution per unit of the constrained
  resource** (per machine hour, per crew hour, per truck day), not by contribution per unit.
- The **theory of constraints** five steps: identify the constraint, exploit it (no idle time,
  no defects reaching it), subordinate everything else to it, elevate it (add capacity), then
  repeat with the next constraint.
- Cost of idle capacity is a real management signal: show it separately rather than burying it
  in product costs.

## Inventory management

**Economic order quantity (EOQ)** balances ordering costs against holding costs:

**EOQ = square root of (2 x D x S / H)**

where D = annual demand in units, S = cost per order, H = annual holding cost per unit (storage,
insurance, capital, spoilage; often expressed as a % of unit cost).

Example: D = 2,400 cases a year, S = $50 an order, H = $4 per case per year.
EOQ = square root of (2 x 2,400 x 50 / 4) = square root of 60,000 = **about 245 cases**, so
roughly 10 orders a year.

- **Reorder point** = average daily usage x lead time in days + safety stock.
- **Safety stock** covers demand and lead-time variability; a common approach is a service-level
  factor x the standard deviation of demand during lead time.
- **ABC classification** (not to be confused with activity-based costing): A items (roughly the
  top 20% of items that make up most of the value) get tight control and frequent counts; C items
  get simple rules.
- **Just-in-time**: small, frequent deliveries; low holding cost but vulnerable to supply
  disruptions.
- Track inventory turnover and days of inventory (`analysis-ratios.md`) and write off obsolete
  stock promptly.

## Unit economics

For recurring-revenue and customer-acquisition businesses (subscriptions, recurring services,
e-commerce):

| Metric | Formula | Note |
|---|---|---|
| **CAC** (customer acquisition cost) | Sales and marketing spend in a period / new customers won in that period | Include salaries, agency fees, tools and ad spend, not only ads. Calculate by channel |
| **ARPA** | Average revenue per account per month | |
| **Churn rate** | Customers lost in the period / customers at the start | Monthly or annual; state which |
| **Customer lifetime** | 1 / churn rate | 4% monthly churn → 25 months |
| **LTV** (lifetime value) | ARPA x gross margin % x customer lifetime (= ARPA x GM% / churn) | Use gross margin, not revenue. Optionally discount future cash flows |
| **LTV : CAC** | LTV / CAC | A commonly cited target is 3:1 or better; much higher can mean under-investing in growth |
| **CAC payback (months)** | CAC / (ARPA x gross margin %) | Months to earn back acquisition cost. Shorter is safer for cash |
| **Net revenue retention** | (Starting recurring revenue + expansion - contraction - churn) / starting recurring revenue | Above 100% means existing customers grow on their own |

Example: a recurring cleaning customer pays $400 a month, gross margin 40% ($160 a month), monthly
churn 4% (average lifetime 25 months). LTV = 160 x 25 = **$4,000**. Marketing and sales cost
$24,000 last quarter and won 40 recurring customers: CAC = **$600**. LTV : CAC = 6.7; payback =
600 / 160 = **3.75 months**. Healthy on these numbers, but check that churn of new customers
isn't higher than the average (it often is in the first months) and that the cohort data is
large enough to trust.

Related files: `budgeting-forecasting.md`, `analysis-ratios.md`, `bookkeeping.md`,
`small-business.md`, `data-analysis.md`.
