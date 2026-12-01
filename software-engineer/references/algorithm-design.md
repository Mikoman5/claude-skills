# Algorithm design

Last checked: December 2026. How to solve a problem you have never seen, the main paradigms with
the proof or test that keeps each honest, how to recognise an NP-hard problem and what to do
then, and the scheduling and routing problems that business apps meet (vehicle routing, crew
assignment, bin packing, rostering) with exact and heuristic options and real solver code.
Examples are Python and were run (OR-Tools 9.15, SciPy 1.17). For the data structures and graph
algorithms themselves see `algorithms-data-structures.md`; for probability and distances see
`math.md`.

## The method

1. **Restate the problem in your own words**, with inputs, outputs and constraints. Ask: how big
   is n, today and at worst? Must the answer be optimal, or good and fast? Is it online (decide as
   items arrive) or offline (see everything first)?
2. **Work two or three small examples by hand**, including an edge case (empty, one item, ties,
   all equal). Most misunderstandings surface here.
3. **Write the brute force** and state its cost. It is a correctness oracle for testing the clever
   version, and sometimes it is fast enough (n = 12 permutations is 479 million; n = 8 is 40,320).
4. **Find structure.** Sorted? Monotonic (bigger capacity never hurts)? Overlapping subproblems?
   A greedy choice that is never wrong? A graph hiding in it (states and transitions)? Small
   parameter (k crews, 7 weekdays) to exploit?
5. **Pick the paradigm** (table below), design, then **prove or test**: compare with brute force
   on thousands of random small inputs (property-based testing, see `testing.md`).
6. **Check the cost against the constraints** before writing it.

### Constraints tell you the target complexity

Rough guide for about one second. Pure Python loops do roughly 10^7 simple steps per second;
C++, Java, Go and Rust roughly 10^8 to 10^9. NumPy and SQL move the work into C.

| n up to | Target | Typical shape |
|---|---|---|
| 10 to 12 | O(n!) | try all orders |
| 20 to 25 | O(2^n · n) | subsets, bitmask DP, meet in the middle (n up to about 40) |
| 300 to 500 | O(n³) | DP over intervals, Floyd-Warshall, Hungarian |
| 5,000 | O(n²) | DP over pairs, all pairs |
| 10^6 | O(n log n) | sort, heap, binary search, divide and conquer |
| 10^8 | O(n) | one pass, two pointers, hashing (not in pure Python) |
| huge or streaming | O(1) memory per item | sketches, sampling, external sort |

## Paradigms

| Paradigm | Signals | Keep it honest by | Classic examples |
|---|---|---|---|
| **Greedy** | a local choice that is never regretted | an exchange argument: any optimal solution can be changed step by step into the greedy one without getting worse. No proof: test against brute force | interval scheduling by earliest finish, Huffman codes, Kruskal, Dijkstra |
| **Divide and conquer** | split, solve halves, combine | recurrence (master theorem): T(n) = 2T(n/2) + O(n) gives O(n log n) | merge sort, closest pair, Karatsuba |
| **Dynamic programming** | optimal substructure + overlapping subproblems; "best way to do the first i items" | define the state precisely, write the transition, set base cases, check the order of evaluation | knapsack, edit distance, weighted interval scheduling, shortest paths in DAGs |
| **Backtracking / branch and bound** | search over choices with pruning | prune only when provably no better solution lies below | n-queens, sudoku, small exact scheduling |
| **Two pointers** | sorted array, pairs with a property | each pointer only moves forward, so O(n) | pair sum, merge two sorted lists, dedup in place |
| **Sliding window** | contiguous subarray or substring with a condition | the window condition must be monotonic as it grows | longest substring without repeats, rolling 7-day totals |
| **Binary search on the answer** | "smallest X such that feasible(X)" with feasible monotonic | prove monotonicity; test the boundary | minimum capacity, minimum crews, maximum minimum distance |
| **Sweep line** | events on a line (time, x-axis) | sort events; decide the tie order at equal coordinates | max overlapping bookings, interval union, skyline |
| **Randomisation** | adversarial inputs, hashing, sampling | expected bounds; fix the seed in tests | quickselect, random pivot, reservoir sampling, Monte Carlo estimates |
| **Approximation** | NP-hard, need a guarantee | a proven ratio to optimal | FFD for bin packing, Christofides for metric TSP (1.5), greedy set cover (ln n) |
| **Heuristics and local search** | NP-hard, large, "good" is enough | compare against a lower bound or an exact solve on small cases | 2-opt, simulated annealing, tabu search, guided local search |

### Greedy: right and wrong

Earliest finish time is optimal for "most non-overlapping jobs". Earliest start and shortest job
are not. Coin change is the standard warning: with coins {1, 3, 4} and amount 6, greedy takes
4 + 1 + 1 (three coins) but 3 + 3 (two) is optimal. Greedy works for Canadian and US coin sets
because of their structure, not in general.

```python
def max_non_overlapping(intervals):          # [(start, end), ...], half-open
    count, end = 0, float("-inf")
    for s, e in sorted(intervals, key=lambda iv: iv[1]):
        if s >= end:
            count, end = count + 1, e
    return count
```

### Dynamic programming

Write the state in one sentence: "`best[i]` = most value using only the first i jobs (sorted by
end time)". Then the transition: skip job i, or take it plus the best compatible prefix.

```python
from bisect import bisect_right

def weighted_schedule(jobs):                 # [(start, end, value), ...]
    jobs = sorted(jobs, key=lambda j: j[1])
    ends = [j[1] for j in jobs]
    best = [0] * (len(jobs) + 1)
    for i, (s, e, v) in enumerate(jobs, 1):
        k = bisect_right(ends, s, 0, i - 1)  # jobs that end by the time this one starts
        best[i] = max(best[i - 1], best[k] + v)
    return best[-1]                          # O(n log n)

def knapsack(items, W):                      # 0/1 knapsack, items = [(weight, value)], O(n·W)
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(W, w - 1, -1):        # downward so each item is used at most once
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[W]
```

Traps: iterating capacity upward in the 0/1 knapsack silently gives the unbounded version.
O(n·W) is **pseudo-polynomial**: fine for W = 10,000, hopeless for W in cents up to millions.
`functools.cache` on a recursive DP is quick to write but hits the recursion limit and keeps every
state in memory; convert to a bottom-up table when the depth or state count is large. To
reconstruct the solution, keep a parent pointer or walk the table backwards.

### Binary search on the answer

```python
def min_capacity(weights, days):             # smallest load per day so all ship in order within `days`
    def feasible(cap):
        used, cur = 1, 0
        for w in weights:
            if cur + w > cap:
                used, cur = used + 1, 0
            cur += w
        return used <= days
    lo, hi = max(weights), sum(weights)      # answer is in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo                                # weights 1..10, 5 days -> 15
```

### Sweep line: how many crews do we need at once?

```python
def max_overlap(intervals):                  # half-open [start, end)
    events = sorted([(s, 1) for s, e in intervals] + [(e, -1) for s, e in intervals])
    cur = best = 0
    for _, delta in events:                  # (t, -1) sorts before (t, 1): back-to-back is fine
        cur += delta
        best = max(best, cur)
    return best
```

The tie rule is the whole bug surface. With closed intervals or a travel buffer between jobs,
change it deliberately and test the boundary.

## Proving correctness

- **Loop invariant:** a statement true before and after each iteration that, at exit, implies the
  result. Binary search: "the answer is in `[lo, hi]`".
- **Induction** for recursion and DP: base cases right, and each state computed from correct
  smaller states.
- **Exchange argument** for greedy (above).
- **Termination:** name a quantity that strictly decreases (`hi - lo`, unvisited nodes).
- **Then test anyway**: brute-force oracle on random small inputs, plus the edge cases from step 2.
  A proof covers the algorithm you meant; the test covers the one you typed.

## Recognising NP-hard problems

If your problem is one of these in disguise, don't hunt for a fast exact algorithm for large n.
Nobody has one.

| Business wording | Known problem |
|---|---|
| "Shortest route visiting all these addresses" | travelling salesman (TSP) |
| "Plan routes for several vans with capacities and time windows" | vehicle routing (VRP, CVRP, VRPTW) |
| "Fit these jobs into as few shifts or trucks as possible" | bin packing |
| "Pick the most valuable set within a budget" | knapsack (weakly NP-hard: DP works if the budget is small) |
| "Timetable with no clashes" | graph colouring |
| "Fewest crews that cover every zone" | set cover |
| "Order jobs on machines to finish earliest" | job shop / parallel machine scheduling |
| "Split work evenly between two teams" | partition |
| "Rosters with skills, contracts, rest rules, preferences" | nurse rostering (constraint satisfaction plus optimisation) |

**What to do, in order:**

1. **Is n small?** Exact methods are fine: brute force to about 10, DP over subsets to about 20
   (Held-Karp TSP is O(n²·2^n)), and a CP or MIP solver often proves optimality for hundreds of
   variables in seconds.
2. **Is there special structure?** Intervals on a line, trees, bipartite graphs and unit sizes are
   often polynomial. One crew and one day is a TSP with time windows, much smaller than the
   whole-week VRP.
3. **Use a solver** (next section) with a time limit. It returns the best solution found and,
   for MIP, a bound telling you how far from optimal it could be (the gap).
4. **Approximation or heuristic** when the solver is too slow or the model too messy: a
   construction heuristic plus local search, measured against a bound or exact solves of small
   cases.
5. **Change the problem.** Relax a hard constraint to a penalty, split by region or day, fix
   decisions already promised to customers.

## Scheduling and routing in practice

Most service businesses (cleaning, repairs, deliveries, home care) need: who goes where, in what
order, when, with what skills, within working hours, and preferably with the same person as last
time. That is a vehicle routing problem with time windows, skills and soft preferences.

### Problem catalogue

| Problem | Exact | Heuristic | Tool |
|---|---|---|---|
| **Assignment** (n workers to n jobs, minimise total cost) | Hungarian algorithm O(n³), polynomial | rarely needed | `scipy.optimize.linear_sum_assignment` (rectangular matrices allowed) |
| Assignment with capacities, skills, max jobs per worker | MIP or CP-SAT | greedy by regret | OR-Tools CP-SAT, HiGHS via SciPy `milp` or PuLP |
| **Bin packing** (items into fewest bins) | MIP for small n; branch and bound | First Fit Decreasing: at most 11/9·OPT + 6/9 bins | OR-Tools, SciPy `milp` |
| Parallel machines, minimise makespan | MIP / CP-SAT | Longest Processing Time first: within 4/3 − 1/(3m) of optimal on m machines | CP-SAT interval variables |
| **TSP** (one vehicle) | Held-Karp to about 20 stops; Concorde for big pure TSPs | nearest neighbour (often about 25 % worse), then 2-opt (typically within about 5 % on random Euclidean instances), Or-opt, Lin-Kernighan | OR-Tools routing |
| **VRP with time windows, capacities, skills** | small instances only | construction + guided local search, tabu, large neighbourhood search | OR-Tools routing, VROOM (open-source, pairs with OSRM), Timefold (JVM successor to OptaPlanner), commercial APIs |
| **Rostering** (shifts over weeks, rules, fairness, preferences) | CP-SAT is the strong default | local search | OR-Tools CP-SAT |

### Assignment and bin packing, exactly

```python
import numpy as np
from scipy.optimize import linear_sum_assignment

cost = np.array([[4, 2, 8],                  # rows: cleaners, columns: jobs (minutes of travel)
                 [3, 7, 5],
                 [6, 4, 3]])
rows, cols = linear_sum_assignment(cost)     # pairs (0,1), (1,0), (2,2); total cost 8
```

Bin packing as a mixed-integer program: binary `x[i,b]` (item i in bin b), binary `y[b]` (bin b
used); minimise Σ y; each item in exactly one bin; Σ size·x[i,b] ≤ capacity·y[b]. SciPy's `milp`
(HiGHS) solves small cases exactly. Add symmetry breaking (`y[b] ≥ y[b+1]`) or it wastes time
trying identical relabellings of bins. FFD is the fast baseline:

```python
def first_fit_decreasing(sizes, cap):
    bins = []
    for s in sorted(sizes, reverse=True):
        for b in bins:
            if sum(b) + s <= cap:
                b.append(s)
                break
        else:
            bins.append([s])
    return bins                              # [4, 8, 1, 4, 2, 1], cap 10 -> [[8, 2], [4, 4, 1, 1]]
```

### Constraint programming: CP-SAT for assignment and rostering

CP-SAT (in OR-Tools) handles integer and boolean variables, linear constraints, intervals and
no-overlap, and optimises. It is the first tool to try for rostering and constrained assignment.
The Python API uses snake_case method names (`new_bool_var`, `add_exactly_one`, `solve`) in
current releases; older tutorials use CamelCase (`NewBoolVar`), which you may still see.

```python
from ortools.sat.python import cp_model   # pip install ortools (9.15 when checked)

cost = [[4, 2, 8, 6], [3, 7, 5, 2], [6, 4, 3, 9]]     # 3 cleaners x 4 jobs
m = cp_model.CpModel()
x = {(w, j): m.new_bool_var(f"x{w}_{j}") for w in range(3) for j in range(4)}
for j in range(4):
    m.add_exactly_one(x[w, j] for w in range(3))      # every job covered once
for w in range(3):
    m.add(sum(x[w, j] for j in range(4)) <= 2)        # at most 2 jobs per cleaner
m.minimize(sum(cost[w][j] * x[w, j] for w in range(3) for j in range(4)))

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 5
status = solver.solve(m)                    # OPTIMAL, objective 10
```

Always check the status: `OPTIMAL`, `FEASIBLE` (time ran out, solution may be improvable),
`INFEASIBLE` (constraints contradict: find which by relaxing them one at a time) or `UNKNOWN`.
CP-SAT needs integer coefficients: scale money to cents and time to minutes.

### Vehicle routing with OR-Tools

A day of visits: depot, stops with service times and time windows, several vehicles, and the
option to leave a stop unserved at a penalty rather than return nothing.

```python
from ortools.constraint_solver import pywrapcp, routing_enums_pb2

T = [[0, 12, 20, 15, 25], [12, 0, 10, 18, 22], [20, 10, 0, 14, 9],
     [15, 18, 14, 0, 11], [25, 22, 9, 11, 0]]          # travel minutes; node 0 is the depot
service = [0, 120, 90, 180, 60]                        # minutes on site
windows = [(0, 600), (0, 60), (60, 240), (0, 120), (240, 420)]   # minutes after 08:00

mgr = pywrapcp.RoutingIndexManager(len(T), 2, 0)       # nodes, vehicles, depot
routing = pywrapcp.RoutingModel(mgr)

def transit(i, j):                                      # travel + service at the stop we leave
    a, b = mgr.IndexToNode(i), mgr.IndexToNode(j)
    return T[a][b] + service[a]
cb = routing.RegisterTransitCallback(transit)
routing.SetArcCostEvaluatorOfAllVehicles(cb)
routing.AddDimension(cb, 60, 600, False, "Time")       # up to 60 min waiting, 600 min day
time = routing.GetDimensionOrDie("Time")
for node in range(1, len(T)):
    idx = mgr.NodeToIndex(node)
    time.CumulVar(idx).SetRange(*windows[node])
    routing.AddDisjunction([idx], 100_000)              # may drop the stop, at a big penalty

params = pywrapcp.DefaultRoutingSearchParameters()
params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
params.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
params.time_limit.FromSeconds(2)
sol = routing.SolveWithParameters(params)              # None if no solution was found
```

**Field technicians** usually start from home and need skills. Give each vehicle its own start
and end node and restrict stops to qualified vehicles:

```python
mgr = pywrapcp.RoutingIndexManager(len(T), len(techs), starts, ends)   # each tech's home nodes
routing = pywrapcp.RoutingModel(mgr)
# ... register the transit callback and the "Time" dimension as above, then:
for node, need in skills_needed.items():            # need: a set of skills
    routing.SetAllowedVehiclesForIndex(
        [v for v, t in enumerate(techs) if need <= t.skills], mgr.NodeToIndex(node))
for v, t in enumerate(techs):                       # each tech's shift, minutes after 08:00
    time.CumulVar(routing.Start(v)).SetRange(t.start, t.start)
    time.CumulVar(routing.End(v)).SetMax(t.end)
```

Read each route by following `sol.Value(routing.NextVar(i))` from `routing.Start(v)` until
`routing.IsEnd(i)`, and arrival times from `sol.Min(time.CumulVar(i))`. Here vehicle 1 serves
stops 1, 2, 4 (arriving at minutes 12, 142, 241) and vehicle 0 serves stop 3.

### What decides whether a routing project works

- **The distance matrix is the real input.** Use road travel times from a routing engine (OSRM,
  Valhalla, GraphHopper, or a maps API matrix endpoint), not straight-line distance; haversine
  underestimates city driving badly (rivers, bridges, one-way streets). n stops need n² pairs:
  200 stops is 40,000 entries, so cache them and watch API per-element pricing and limits. Rush
  hour changes the answer; use time-of-day matrices if it matters.
- **Integers only.** OR-Tools routing costs and dimensions are integers: use seconds or minutes,
  cents for money.
- **Hard versus soft.** Hard: the customer's promised window, skills (pets, keys, language),
  vehicle capacity, legal limits on hours and breaks. Soft, as penalties: preferred cleaner
  ("same crew as last time"), balanced workloads, minimal changes from yesterday's plan. Too many
  hard constraints gives `INFEASIBLE` and no plan at all; disjunction penalties give a plan plus a
  list of unserved stops, which is what a dispatcher needs.
- **Stability matters more than optimality.** Re-optimising every time a booking changes can move
  every crew and annoy every customer. Lock confirmed visits, penalise reassignments, and only
  re-plan the affected part of the day.
- **Time limits and determinism.** Metaheuristics improve with time; set a limit and log the
  objective. Results can differ between runs or machines; store the plan, don't recompute it on
  every page load.
- **Validate the output independently.** Recompute arrival times, window violations and shift
  lengths from the returned routes with plain code. Solver models get things subtly wrong (service
  time on the wrong side of the arc, waiting not allowed, depot window too short).
- **Measure against the human plan.** Kilometres, overtime, late arrivals, unserved visits.
  Dispatchers know constraints nobody wrote down; show the plan as a suggestion they can edit, and
  record their edits as missing constraints.
- **Start simple.** One crew, one day, a nearest-neighbour plus 2-opt tour, is often 80 % of the
  value. Add vehicles, windows and skills when the simple version is trusted.

### Local search in twenty lines

2-opt removes two edges and reconnects the tour the other way when that is shorter. On 30 random
points it cut a naive tour from 18.6 to 5.4 units here.

```python
def two_opt(tour, D):                         # D: symmetric distance matrix
    improved = True
    while improved:
        improved = False
        for i in range(1, len(tour) - 1):
            for j in range(i + 1, len(tour)):
                a, b, c, d = tour[i - 1], tour[i], tour[j], tour[(j + 1) % len(tour)]
                if D[a][c] + D[b][d] < D[a][b] + D[c][d] - 1e-12:
                    tour[i:j + 1] = reversed(tour[i:j + 1])
                    improved = True
    return tour
```

The `- 1e-12` prevents endless loops on float ties. Reversing a segment is only valid for
symmetric distances; one-way streets make road matrices asymmetric, which is one more reason to
use a solver.

**Simulated annealing** accepts a worse move with probability exp(−Δ/T) and lowers T over time,
which escapes local minima. Tune the cooling schedule on real data, keep the best solution seen,
and fix the random seed in tests.

## Interviews and competitive programming

- Say the brute force and its complexity out loud first, then improve. Interviewers grade the path.
- Read the constraints and pick the target complexity from the table above.
- Patterns to recognise: "k-th largest" (heap or quickselect), "subarray sum equals k" (prefix
  sums + hash map), "shortest steps" (BFS), "number of ways" (DP), "all combinations" (backtracking),
  "minimise the maximum" (binary search on the answer), "intervals" (sort by start or end, sweep).
- Test your own code by tracing a small example and an edge case before saying "done".
- In Python: `sys.setrecursionlimit` plus deep recursion can still crash the interpreter (C stack);
  prefer iteration. Read input fast with `sys.stdin.buffer`. Avoid `list.pop(0)`.
- Competitive programming rewards speed and tricks; production rewards clarity, tests and the
  library function. Don't ship a hand-written segment tree where `ORDER BY ... LIMIT` and an index
  would do.
