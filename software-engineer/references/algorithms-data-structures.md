# Algorithms and data structures

Last checked: December 2026. The working engineer's view: how to reason about cost, which structure
wins for which need, the classic algorithms with their real bounds, and the traps that turn an
O(n) job into an O(n²) outage. Examples are Python (3.11 to 3.14) unless labelled; the bounds hold
in any language. For how to attack a new problem (greedy, DP, search, scheduling and routing) see
`algorithm-design.md`; for measuring real speed see `performance-scaling.md`.

## Complexity: what the letters promise

- **Big O** is an upper bound on growth as input size n grows, ignoring constants. O(n log n) with
  a big constant can lose to O(n²) for n = 20. It says nothing about small inputs.
- **Worst, average, amortised.** A hash lookup is O(1) on average and O(n) in the worst case. A
  dynamic array append is O(1) **amortised**: most appends are cheap, an occasional resize copies
  everything, and the total over n appends is O(n). Amortised is a guarantee over a sequence;
  average is a bet on the input distribution.
- **Space counts too.** Recursion uses stack space (Python's default recursion limit is 1,000
  frames). Copying slices (`xs[1:]`) in a recursive call quietly makes a linear algorithm
  quadratic in time and memory.
- **Name the variables.** "O(n)" is ambiguous when there are customers (n), visits per customer
  (m) and crews (k). Write O(n·m + k log k).
- **Hidden loops are the usual cause of slowness**: `x in some_list`, `list.pop(0)`,
  `list.insert(0, x)`, `str.find` in a loop, an ORM attribute that triggers a query per row (the
  N+1 problem, see `performance-scaling.md`), `.index()` inside a loop, sorting inside a loop.

### Cost of everyday Python operations

| Operation | Cost | Trap |
|---|---|---|
| `list.append`, `list.pop()` | O(1) amortised | |
| `list.pop(0)`, `list.insert(0, x)` | **O(n)** | Use `collections.deque`. Draining 100,000 items with `pop(0)` took seconds here; `deque.popleft()` took milliseconds |
| `x in list`, `list.index`, `list.remove` | O(n) | Build a `set` or `dict` once if you test membership more than a few times |
| `x in set`, `dict[k]` | O(1) average | Keys must be hashable and must not change while stored |
| `deque` ends | O(1) | Indexing the middle of a deque is O(n) |
| `heapq.heappush/heappop` | O(log n) | `heapify` is O(n), not O(n log n) |
| `bisect.bisect_left` | O(log n) | `bisect.insort` is O(n) because the list shifts |
| `sorted`, `list.sort` | O(n log n), O(n) on already sorted data | Stable; sort by a key, don't write comparators |
| `s += t` in a loop | usually fast in CPython (in-place trick) | Don't rely on it: it is a CPython detail. Java and JS strings are immutable too; collect parts and `"".join(parts)` |
| `copy.deepcopy`, slicing | O(size) | Slicing in a loop or recursion multiplies the cost |

## Which structure for this need

| Need | Use | Why | Watch out for |
|---|---|---|---|
| Look up by key | hash map (`dict`) | O(1) average | Unhashable keys; mutable keys; ordering is insertion order (guaranteed since Python 3.7), not sorted |
| "Have I seen this?" | hash set | O(1) average | Huge sets: consider a Bloom filter |
| FIFO queue | `deque` | O(1) both ends | `list.pop(0)` |
| Thread-safe or async queue | `queue.Queue`, `asyncio.Queue` | blocking and backpressure | Don't share one across processes; see `concurrency-distributed.md` |
| Smallest or largest item, repeatedly | binary heap (`heapq`) | O(log n) push and pop | `heapq` is a min-heap; Python 3.14 added `heapify_max`, `heappush_max`, `heappop_max` and friends; before 3.14 push negated keys |
| Top k of n | heap of size k (`heapq.nlargest`) | O(n log k) | For k close to n, just sort |
| Sorted data with inserts and range queries | balanced tree, B-tree, or `sortedcontainers.SortedList` (third-party) | O(log n) insert, ordered iteration | No balanced tree in the Python standard library; in a database this is just an index |
| Static sorted data, many lookups | sorted array + binary search (`bisect`) | cache-friendly, tiny | Inserts are O(n) |
| Prefix lookups, autocomplete | trie, or a sorted list with `bisect` on the prefix | O(length of key) | Tries use a lot of memory in Python; a sorted list often wins |
| Group items that are "connected" | union-find (disjoint set) | near O(1) per operation | Can't split groups apart |
| Running sums with updates | Fenwick tree (binary indexed tree) | O(log n) update and prefix sum | For range min/max use a segment tree |
| Interval overlap ("is this crew free 9:00 to 11:00?") | sort + sweep, interval tree, or **PostgreSQL range types with a GiST exclusion constraint** | the database enforces no overlap under concurrency | Half-open intervals `[start, end)` or back-to-back bookings collide |
| Recently used cache | hash map + doubly linked list (`OrderedDict.move_to_end`, `functools.lru_cache`) | O(1) get and evict | `lru_cache` on a method keeps `self` alive; unbounded `cache` grows forever |
| Approximate membership at scale | Bloom filter | fixed memory, no false negatives | False positives; can't delete (use a counting or cuckoo filter) |
| Approximate distinct count | HyperLogLog (Redis `PFADD`/`PFCOUNT`) | 12 KB in Redis for about 0.81 % standard error | Not exact: don't bill from it |
| Approximate frequency of heavy hitters | count-min sketch | fixed memory | Overestimates, never under |
| Ordered set with rank queries in Redis | sorted set (skip list + hash) | O(log n) | Scores are doubles: integers above 2^53 lose precision |
| Graph | adjacency list (`dict[node, list[neighbour]]`) | O(V + E) space | Adjacency matrix only when dense or tiny (V up to a few thousand) |

## Sorting

- **Comparison sorts can't beat O(n log n)** in the worst case. Counting sort O(n + k) and radix
  sort O(d·(n + b)) beat it when keys are small integers or fixed-width.
- **Stability** (equal keys keep their input order) lets you sort by several keys in passes: sort
  by the secondary key first, then the primary. Python's sort is stable (Timsort, with the
  Powersort merge policy since 3.11). JavaScript's `Array.prototype.sort` is stable since
  ES2019. Java's `Arrays.sort` on primitives is a dual-pivot quicksort (not stable); on objects it
  is stable. C++ `std::sort` is not stable; use `std::stable_sort`.
- **JavaScript trap:** `[10, 9, 1].sort()` sorts as strings, giving `[1, 10, 9]`. Always pass
  `(a, b) => a - b`.
- **Locale and case:** sorting user-facing names needs a collation (`locale.strxfrm`, ICU,
  PostgreSQL `COLLATE`), or "Émilie" lands after "Zoé". Case-insensitive: `key=str.casefold`.
- **Quicksort** is O(n²) on adversarial or already-sorted input with a naive pivot; real
  libraries use introsort or randomised pivots. Don't hand-roll a sort in production.
- **External sort** (data bigger than memory): sort chunks, write them out, k-way merge with a
  heap (`heapq.merge`). Usually the answer is "let the database or DuckDB do it".

```python
rows.sort(key=lambda r: (r.city, -r.revenue, r.name))   # multi-key, one pass, descending via minus
```

## Searching and binary search

Binary search works on any **monotonic predicate**, not just sorted arrays: "first day the
backlog drops below 10", "smallest capacity that fits". Off-by-one errors are the classic bug.
Pick one convention (half-open `[lo, hi)`, loop `while lo < hi`) and use `bisect` where you can.

```python
from bisect import bisect_left, bisect_right
xs = [1, 3, 3, 3, 7, 9]
bisect_left(xs, 8) - bisect_left(xs, 3)    # 4 values in [3, 8)
bisect_right(xs, 3) - bisect_left(xs, 3)   # 3 copies of 3
```

In languages with fixed-width integers, `mid = (lo + hi) / 2` overflows for large indices; write
`lo + (hi - lo) / 2`. This bug sat in Java's own `Arrays.binarySearch` for years.

## Hashing

- **Equal objects must hash equal.** If you override equality, override hashing consistently
  (`__eq__` with `__hash__`; Java `equals` with `hashCode`). A `@dataclass` with `eq=True` and no
  `frozen=True` sets `__hash__` to `None`, so instances can't go in sets.
- **Never mutate a key** after inserting it. The entry becomes unreachable.
- **Hash flooding:** an attacker who can choose keys can force collisions and turn O(1) into O(n),
  a denial-of-service. Python randomises `str` and `bytes` hashes per process (so `hash("a")`
  differs between runs; never persist it); `int` hashes are not randomised. Cap the size of
  user-supplied JSON objects and form fields.
- **Not for security or storage:** use `hashlib.sha256` for content fingerprints, HMAC for
  signatures, and a password hash (Argon2id, bcrypt, scrypt) for passwords. See `security.md`.
- **Consistent hashing** (or rendezvous hashing) maps keys to servers so adding a server moves
  only about 1/n of the keys. Plain `hash(key) % n` moves almost all of them.
- Collision odds for random IDs are a birthday problem; see `math.md`.

## Trees

- **Binary search tree:** O(log n) only when balanced (AVL, red-black). Inserting sorted keys into
  a plain BST gives a linked list with O(n) operations.
- **B-tree / B+tree:** wide nodes (hundreds of keys) so the tree is 3 or 4 levels deep for
  millions of rows. This is why a PostgreSQL B-tree index lookup costs a handful of page reads and
  why index range scans are cheap. See `databases-postgres.md`.
- **Heap:** a complete binary tree in an array; parent of `i` is `(i - 1) // 2`. Supports
  priority queues, top-k, merging sorted streams, and Dijkstra.
- **Trie:** keys stored by character path. Autocomplete, IP routing (radix trie), spell checkers.
- **Segment tree / Fenwick tree:** range queries with point updates in O(log n). Rare in business
  code, common in competitive programming.

## Union-find (disjoint set union)

Merges groups and answers "same group?" in effectively constant time: O(α(n)) amortised with path
compression plus union by size or rank (α, the inverse Ackermann function, is under 5 for any
real n). Uses: duplicate-customer clustering after pairwise matching (see `data-engineering.md`),
Kruskal's MST, connected components, "are these accounts linked?".

```python
class DSU:
    def __init__(self, n):
        self.parent, self.size = list(range(n)), [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra                              # union by size
        self.size[ra] += self.size[rb]
        return True
```

## Graphs

Represent as an adjacency list. V is vertices, E edges.

| Problem | Algorithm | Cost | Conditions and traps |
|---|---|---|---|
| Reachability, connected components | BFS or DFS | O(V + E) | Recursive DFS hits Python's recursion limit around depth 1,000: use an explicit stack |
| Shortest path, unweighted | BFS | O(V + E) | Mark a node visited **when you enqueue it**, not when you pop it, or nodes get queued many times |
| Shortest path, non-negative weights | Dijkstra with a binary heap | O((V + E) log V) | **Wrong with negative edges.** Skip stale heap entries |
| Shortest path, negative edges | Bellman-Ford | O(V·E) | Detects negative cycles (an extra round still relaxes) |
| All pairs, small graph | Floyd-Warshall | O(V³) | Fine to about V = 500 in Python, more with NumPy |
| Shortest path with a good guess | A* | depends on heuristic | Heuristic must never overestimate (admissible); for graph search it should also be consistent, or the result can be wrong. Straight-line distance is admissible for road travel time only if you divide by the top speed |
| Order with dependencies (migrations, build steps, DAG jobs) | topological sort (Kahn's algorithm) | O(V + E) | If fewer nodes come out than went in, there is a cycle: report it, don't loop |
| Cheapest network connecting all nodes | MST: Kruskal (sort edges + union-find) or Prim (heap) | O(E log E) / O(E log V) | MST is not the shortest route visiting all nodes (that's the travelling salesman problem, NP-hard) |
| Max throughput, min cut | max flow: Edmonds-Karp, Dinic | O(V·E²) / O(V²·E) | Max flow equals min cut; use a library (NetworkX, OR-Tools) |
| One-to-one matching (crew to job) | bipartite matching (Hopcroft-Karp O(E√V)); weighted: Hungarian O(n³) | | SciPy's `linear_sum_assignment` solves the weighted case; see `algorithm-design.md` |
| Strongly connected components | Tarjan or Kosaraju | O(V + E) | Finds cycles in dependency graphs |

```python
import heapq

def dijkstra(graph, src):
    """graph: {node: [(neighbour, weight >= 0), ...]}"""
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue                      # stale entry: a shorter path was already found
        for v, w in graph.get(u, ()):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
```

Heap entries `(distance, node)` compare the node on ties. If nodes are objects that don't
support `<`, push `(distance, counter, node)` with an increasing counter.

```python
from collections import defaultdict, deque

def topo_sort(nodes, edges):              # edge (a, b): a must come before b
    indeg = {n: 0 for n in nodes}
    out = defaultdict(list)
    for a, b in edges:
        out[a].append(b)
        indeg[b] += 1
    q = deque(n for n in nodes if indeg[n] == 0)
    order = []
    while q:
        n = q.popleft()
        order.append(n)
        for m in out[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)
    if len(order) != len(nodes):
        raise ValueError("cycle among the remaining nodes")
    return order
```

**Road networks are not straight lines.** For travel times between addresses use a routing
engine (OSRM, Valhalla, GraphHopper, or a maps API distance matrix); straight-line distance is a
fallback and a heuristic. See `math.md` for haversine and `apis-integrations.md` for geocoding.

## Strings

- **Substring search:** the built-in (`in`, `str.find`) is fast; reach for KMP or Z-algorithm
  (O(n + m)) only when implementing search yourself. Many patterns at once: Aho-Corasick. Many
  queries on one big text: suffix array or a full-text index (PostgreSQL `tsvector`, trigram
  `pg_trgm`).
- **Rolling hash (Rabin-Karp):** O(n + m) expected, used for duplicate-chunk detection. Verify
  matches; hashes collide.
- **Edit distance (Levenshtein):** O(n·m) dynamic programming; see `algorithm-design.md`. For
  fuzzy matching names at scale, block first (compare only within the same postcode or first
  letter), then score.
- **Unicode traps:** "é" can be one code point or two (e + combining accent). Normalise with
  `unicodedata.normalize("NFC", s)` before comparing or hashing. `len()` counts code points, not
  what users see as characters (emoji with skin tones are several). Case-fold with
  `str.casefold()`, not `lower()` ("ß"). JavaScript string length counts UTF-16 units.
- **Regex:** nested quantifiers like `(a+)+$` can backtrack exponentially (ReDoS). Never run
  user-supplied regex patterns; bound input length; prefer linear-time engines (RE2, Rust
  `regex`) for untrusted input.

## Bit tricks worth knowing

| Trick | Meaning |
|---|---|
| `x & (x - 1) == 0` | x is a power of two (or zero). Fine in Python, where `&` binds tighter than `==`; in C, Java and JavaScript `==` binds tighter, so write `(x & (x - 1)) == 0` |
| `x & -x` | lowest set bit |
| `x.bit_count()` (Python 3.10+) | number of set bits |
| `s = (s - 1) & mask` | step through all subsets of `mask`; loop while `s` |
| `mask \| (1 << i)`, `mask & ~(1 << i)`, `mask >> i & 1` | set, clear, test bit i |
| Bitmask DP over subsets | n up to about 20 (2^20 is about a million states) |

Weekday sets ("works Mon, Wed, Fri") fit in a 7-bit mask, but store them readably in the
database (an array or a small table) unless space truly matters. Python integers never overflow;
C, Java, Go and Rust integers do, and right-shifting negative numbers differs between languages.

## Probabilistic structures, sized correctly

- **Bloom filter:** m bits, k hash functions, n items. False-positive rate about
  (1 − e^(−kn/m))^k, best k = (m/n)·ln 2. For 1 % false positives you need about 9.6 bits per
  item and 7 hash functions.
- **HyperLogLog:** standard error about 1.04/√m for m registers. Redis uses 16,384 registers,
  giving about 0.81 % in 12 KB per key.
- **Reservoir sampling:** a uniform random sample of k items from a stream of unknown length in
  O(k) memory: keep item i (1-based) with probability k/i, replacing a random slot.

## Review checklist for algorithmic code

1. What is n in production, today and in two years? Test at that size, not with 10 rows.
2. Any membership test, `pop(0)`, `index`, or query inside a loop?
3. Recursion depth bounded? Iterative version needed?
4. Empty input, one element, duplicates, all equal, already sorted, reverse sorted, negative
   numbers, ties.
5. Do comparisons involve floats (use a tolerance) or money (use integers or `Decimal`, see
   `math.md`)?
6. Is the result deterministic (ties broken explicitly, no reliance on set iteration order or
   `hash()` of strings)?
7. Can the database do this with an index, a window function or a constraint instead?
8. Is there a property-based test (Hypothesis, fast-check) comparing it with a brute-force
   version on small inputs? See `testing.md`.
