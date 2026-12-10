---
source: AIMA 2nd edition, Chapter 4 "Informed Search and Exploration", PDF pages 123-165 (book pages 94-136)
topics: [informed search, heuristic search, best-first search, evaluation function, heuristic function, greedy best-first search, A* search, admissibility, consistency, monotonicity, triangle inequality, contours, pruning, optimally efficient, IDA*, RBFS, MA*, SMA*, metalevel state space, heuristic functions, 8-puzzle, effective branching factor, domination, relaxed problem, pattern database, disjoint pattern databases, local search, state space landscape, hill climbing, simulated annealing, local beam search, stochastic beam search, genetic algorithm, fitness function, crossover, mutation, schema, continuous spaces, gradient, Newton-Raphson, line search, constrained optimization, linear programming, online search, competitive ratio, safely explorable, ONLINE-DFS-AGENT, LRTA*, random walk, optimism under uncertainty]
last_processed: 2026-12-09
---

# Chương 4 — Informed Search and Exploration (Tìm kiếm có thông tin và khám phá)

## Bản đồ tiết mục (Section map)

Top-level numbers follow the book (4.1 … 4.6); headings printed without a number are labelled 4.1.x, 4.2.x, 4.3.x, 4.5.x so that every heading is traceable. "PDF page" is the **PDF page number** (book page = PDF page − 29).

| Section / heading as printed in the book | One-line summary | PDF page | Book page |
|---|---|---|---|
| 4 Informed Search and Exploration (chapter opening) | Information about the state space keeps algorithms from blundering about in the dark | 123 | 94 |
| 4.1 Informed (Heuristic) Search Strategies | Best-first search, greedy, A*, memory-bounded variants, learning to search better | 123 | 94 |
| 4.1.1 Best-first search / heuristic function | Selects nodes by lowest **evaluation function** `f(n)`; `h(n)` = estimated cost to the goal | 123 | 94 |
| 4.1.2 Greedy best-first search | `f(n) = h(n)`; fast but not optimal, not complete, `O(b^m)` | 124 | 95 |
| 4.1.3 A* search: Minimizing the total estimated solution cost | `f(n) = g(n) + h(n)`; optimal if `h` is admissible (TREE-SEARCH) or consistent (GRAPH-SEARCH) | 126 | 97 |
| 4.1.4 Memory-bounded heuristic search | IDA*, RBFS, MA*, SMA* — trade time for memory while keeping optimality | 130 | 101 |
| 4.1.5 Learning to search better | **Metalevel state space**: the internal state of the searching program; learning to avoid unpromising subtrees | 133 | 104 |
| 4.2 Heuristic Functions | Studying heuristics on the 8-puzzle: `h1` misplaced tiles, `h2` Manhattan distance | 134 | 105 |
| 4.2.1 The effect of heuristic accuracy on performance | **Effective branching factor** `b*`; IDS vs A*(`h1`) vs A*(`h2`) | 135 | 106 |
| 4.2.2 Inventing admissible heuristic functions | **Relaxed problem**, **pattern databases**, **disjoint pattern databases**, `h = max{h1, …, hm}` | 136 | 107 |
| 4.2.3 Learning heuristics from experience | Learning `h(n)` from optimal solutions; **features** and the linear combination `c1x1 + c2x2` | 138 | 109 |
| 4.3 Local Search Algorithms and Optimization Problems | Local search keeps a single current state; the **state space landscape** | 139 | 110 |
| 4.3.1 Hill-climbing search | Uphill moves; local maxima, ridges, plateaux; sideways moves; random restart | 140 | 111 |
| 4.3.2 Simulated annealing search | Accepts a bad move with probability `e^{ΔE/T}`; cooling schedule | 144 | 115 |
| 4.3.3 Local beam search | Keeps `k` states, generates all successors, keeps the `k` best; **stochastic beam search** | 144 | 115 |
| 4.3.4 Genetic algorithms | Population of `k` individuals, fitness, crossover, mutation, **schema** | 145 | 116 |
| 4.4 Local Search in Continuous Spaces | Gradient, empirical gradient, line search, Newton-Raphson, **constrained optimization**, LP | 148 | 119 |
| 4.5 Online Search Agents and Unknown Environments | Online search interleaves computation and action; **competitive ratio** | 151 | 122 |
| 4.5.1 Online search problems | Agent knows only `ACTIONS(s)`, `c(s,a,s')`, `GOAL-TEST(s)`; adversary argument; safely explorable | 152 | 123 |
| 4.5.2 Online search agents | **ONLINE-DFS-AGENT**, the `result[a, s]` table, physical backtracking | 154 | 125 |
| 4.5.3 Online local search | Random walk; **LRTA\*** updates `H(s)`; optimism under uncertainty | 155 | 126 |
| 4.5.4 Learning in online search | The agent learns a map and state values; updates converge to exact values | 156 | 127 |
| 4.6 Summary | Summary: best-first, greedy, A*, heuristics, RBFS/SMA*, local search, GA, online search | 158 | 129 |
| Bibliographical and Historical Notes | History of heuristic search, A*, IDA*, RBFS, pattern DBs, SA, GA, LRTA* | 159 | 130 |
| Exercises 4.1–4.18 | A* from Lugoj, heuristic path algorithm, consistency ⇒ admissibility, MST heuristic, Gaschnig | 163 | 134 |

## Tóm tắt (Summary)

Chapter 4 moves from **uninformed** to **informed search** (heuristic search): a strategy that uses problem-specific knowledge beyond the definition of the problem itself to find solutions more efficiently. The general mechanism is **best-first search**, an instance of TREE-SEARCH/GRAPH-SEARCH in which the node selected for expansion is chosen by an **evaluation function** `f(n)` — traditionally the node with the lowest evaluation — and the fringe is maintained by a **priority queue** (nguồn: 04_informed_search.md, trang 123).

The key component is a **heuristic function** `h(n)`: *the estimated cost of the cheapest path from node `n` to a goal node*, with the single constraint that `h(n) = 0` if `n` is a goal node. Heuristics are used in two ways: **GREEDY-BEST-FIRST-SEARCH** (`f(n) = h(n)`) — fast but neither optimal nor complete; and **A\* SEARCH** (`f(n) = g(n) + h(n)`) — complete and optimal if `h` is **admissible** (for TREE-SEARCH) or **consistent/monotone** (for GRAPH-SEARCH), and **optimally efficient** among algorithms that extend search paths from the root, but still exponential in space (trang 123–130).

The chapter then covers **memory-bounded** algorithms — IDA\*, RBFS, MA\*, SMA\* — that overcome A\*'s memory limitations at a small cost in execution time (trang 130–134); **heuristics for the 8-puzzle** (`h1` misplaced tiles, `h2` Manhattan distance), the **effective branching factor**, **domination**, and three ways to obtain heuristics: **relaxed problems**, **pattern databases**, and **learning from experience** (trang 134–139); **local search** (hill climbing, simulated annealing, local beam search, genetic algorithms) for problems where the path is irrelevant (trang 139–148); **local search in continuous spaces** (gradient, Newton-Raphson, constrained optimization, linear programming) (trang 148–151); and finally **online search** for completely unknown environments, including `ONLINE-DFS-AGENT` and `LRTA*` (trang 151–158).

## Nội dung chi tiết (Detailed content)

### 4.1 Informed (Heuristic) Search Strategies (trang 123–134)

An **informed search** strategy uses problem-specific knowledge beyond the definition of the problem itself. **BEST-FIRST-SEARCH** is the general approach: an instance of the general TREE-SEARCH or GRAPH-SEARCH algorithm in which a node is selected for expansion based on an **evaluation function** `f(n)`; traditionally the node with the lowest evaluation is selected because the evaluation measures distance to the goal. Best-first search can be implemented within the general framework via a **priority queue**, a data structure that maintains the fringe in ascending order of `f`-values (trang 123).

The book warns that the name is "venerable but inaccurate": if we could really expand the best node first it would not be a search at all but a straight march to the goal. All we can do is choose the node that *appears* to be best according to the evaluation function; if the evaluation function is exactly accurate this will indeed be the best node, but in reality it will sometimes be off and can lead the search astray. The name is kept because "seemingly-best-first search" is a little awkward (trang 124).

A key component of these algorithms is a **heuristic function**, denoted `h(n)`:

`h(n) = estimated cost of the cheapest path from node n to a goal node`

For example, in Romania one might estimate the cost of the cheapest path from Arad to Bucharest by the straight-line distance from Arad to Bucharest. Heuristic functions are the most common form in which additional knowledge of the problem is imparted to the search algorithm; the chapter treats them as arbitrary problem-specific functions subject to one constraint: if `n` is a goal node then `h(n) = 0` (trang 124).

#### 4.1.1 GREEDY-BEST-FIRST-SEARCH (trang 124–126)

Greedy best-first search tries to expand the node that is closest to the goal, on the grounds that this is likely to lead to a solution quickly; it evaluates nodes using only the heuristic function: `f(n) = h(n)`.

```
GREEDY-BEST-FIRST-SEARCH(problem) =
    BEST-FIRST-SEARCH(problem) with evaluation function  f(n) = h(n)
    -- i.e. TREE-SEARCH / GRAPH-SEARCH with a priority queue ordered by h(n)
```

Applied to Romania with the straight-line distance heuristic `h_SLD` (Figure 4.1, trang 124):

| City | `h_SLD` | City | `h_SLD` |
|---|---|---|---|
| Arad | 366 | Mehadia | 241 |
| Bucharest | 0 | Neamt | 234 |
| Craiova | 160 | Oradea | 380 |
| Drobeta | 242 | Pitesti | 100 |
| Eforie | 161 | Rimnicu Vilcea | 193 |
| Fagaras | 176 | Sibiu | 253 |
| Giurgiu | 77 | Timisoara | 329 |
| Hirsova | 151 | Urziceni | 80 |
| Iasi | 226 | Vaslui | 199 |
| Lugoj | 244 | Zerind | 374 |

Note that `h_SLD(In(Arad)) = 366`. The values cannot be computed from the problem description itself, and it takes a certain amount of experience to know that `h_SLD` is correlated with actual road distances and is therefore a useful heuristic (trang 124).

Figure 4.2 (trang 125) traces the progress: the first node expanded from Arad is **Sibiu**, because it is closer to Bucharest than either Zerind or Timisoara; the next is **Fagaras**; Fagaras in turn generates **Bucharest**, the goal. For this particular problem greedy best-first search finds a solution without ever expanding a node that is not on the solution path, so its search cost is minimal. It is **not optimal**, however: the path via Sibiu and Fagaras to Bucharest is **32 kilometres longer** than the path through Rimnicu Vilcea and Pitesti. This shows why the algorithm is called "greedy" — at each step it tries to get as close to the goal as it can (trang 125).

Minimising `h(n)` is susceptible to **false starts**. Consider getting from Iasi to Fagaras: the heuristic suggests expanding Neamt first because it is closest to Fagaras, but Neamt is a dead end. The solution is to go first to Vaslui — a step that is actually farther from the goal according to the heuristic — and then on to Urziceni, Bucharest and Fagaras; here the heuristic causes unnecessary nodes to be expanded. Furthermore, if repeated states are not detected, the solution will never be found: the search will oscillate between Neamt and Iasi (trang 125–126).

Greedy best-first search resembles depth-first search in preferring to follow a single path all the way to the goal but backing up at a dead end, and it suffers from the same defects: it is **not optimal** and **not complete** (it can start down an infinite path and never return to try other possibilities). The worst-case time and space complexity is **`O(b^m)`**, where `m` is the maximum depth of the search space; with a good heuristic the complexity can be reduced substantially, the amount depending on the particular problem and on the quality of the heuristic (trang 126).

#### 4.1.2 A\* SEARCH: Minimizing the total estimated solution cost (trang 126–130)

The most widely known form of best-first search evaluates nodes by combining `g(n)`, the cost to reach the node, and `h(n)`, the cost to get from the node to the goal:

`f(n) = g(n) + h(n)`

Since `g(n)` gives the path cost from the start node to node `n` and `h(n)` is the estimated cost of the cheapest path from `n` to the goal, we have

`f(n) = estimated cost of the cheapest solution through n`

Thus, if we are trying to find the cheapest solution, a reasonable thing to try first is the node with the lowest value of `g(n) + h(n)`. Provided the heuristic satisfies certain conditions, A\* is both complete and optimal (trang 126).

```
A*-SEARCH(problem) =
    BEST-FIRST-SEARCH(problem) with evaluation function  f(n) = g(n) + h(n)
    -- TREE-SEARCH or GRAPH-SEARCH with a priority queue ordered by f
    -- the goal test is applied to a node when it is selected for expansion
```

The book prints no separate pseudocode figure for A\*; the algorithm is defined exactly as above (best-first with `f = g + h`) and illustrated by the search stages of Figure 4.3 (trang 127–128). No step beyond those of the previously defined TREE-SEARCH/GRAPH-SEARCH is added.

**Figure 4.3 — `f = g + h` values for Arad → Bucharest** (trang 127–128):

| Stage | Nodes with `f = g + h` |
|---|---|
| (a) The initial state | Arad `366 = 0 + 366` |
| (b) After expanding Arad | Sibiu `393 = 140 + 253`; Timisoara `447`; Zerind `449` |
| (c) After expanding Sibiu | `646 = 280 + 366` (Oradea), `415 = 239 + 176` (Fagaras), `671 = 291 + 380` (Rimnicu Vilcea), `413 = 220 + 193` (Timisoara) |
| (d) After expanding Rimnicu Vilcea | `526 = 366 + 160` (Craiova), `417 = 317 + 100` (Pitesti), `553 = 300 + 253` (Sibiu) |
| (e) After expanding Fagaras | `591 = 338 + 253` (Sibiu), `450 = 450 + 0` (Bucharest), `526 = 366 + 160`, `417 = 317 + 100`, `553 = 300 + 253` |
| (f) After expanding Pitesti | `418 = 418 + 0` (Bucharest), `615 = 455 + 160` (Craiova), `607 = 414 + 193` (Sibiu) |

The crucial observation: Bucharest first appears on the fringe at step (e) but is **not** selected for expansion because its `f`-cost (450) is higher than that of Pitesti (417). Another way to say this is that there might be a solution through Pitesti whose cost is as low as 417, so the algorithm will not settle for a solution that costs 450 (trang 127).

**ADMISSIBLE HEURISTIC** — `h(n)` never **overestimates** the cost to reach the goal. Admissible heuristics are by nature **optimistic**, because they think the cost of solving the problem is less than it actually is. Since `g(n)` is the exact cost to reach `n`, the immediate consequence is that `f(n)` never overestimates the true cost of a solution through `n` (trang 126). An obvious example is `h_SLD`: straight-line distance is admissible because the shortest path between any two points is a straight line, so the straight line cannot be an overestimate (trang 126).

**Proof that A\* using TREE-SEARCH is optimal if `h(n)` is admissible** (trang 128). Suppose a suboptimal goal node `G2` appears on the fringe, and let the cost of the optimal solution be `C*`. Then, because `G2` is suboptimal and because `h(G2) = 0` (true for any goal node),

`f(G2) = g(G2) + h(G2) = g(G2) > C*`

Now consider a fringe node `n` that is on an optimal solution path — for example Pitesti in the example above (there must always be such a node if a solution exists). If `h(n)` does not overestimate the cost of completing the solution path, then

`f(n) = g(n) + h(n) ≤ C*`

We have shown that `f(n) ≤ C* < f(G2)`, so `G2` will not be expanded and A\* must return an optimal solution.

**The GRAPH-SEARCH complication**: if the GRAPH-SEARCH algorithm is used instead of TREE-SEARCH, this proof breaks down. Suboptimal solutions can be returned because GRAPH-SEARCH can discard the optimal path to a repeated state if it is not the first one generated (Exercise 4.4). There are two ways to fix this: (1) extend GRAPH-SEARCH so that it discards the more expensive of any two paths found to the same node — the extra bookkeeping is messy, but it does guarantee optimality; or (2) ensure that the optimal path to any repeated state is always the first one followed, as is the case with uniform-cost search. This property holds if we impose an extra requirement on `h(n)`, namely **CONSISTENCY** (also called **MONOTONICITY**) (trang 128–129).

**CONSISTENCY** — `h(n)` is consistent if, for every node `n` and every successor `n'` of `n` generated by any action `a`, the estimated cost of reaching the goal from `n` is no greater than the step cost of getting to `n'` plus the estimated cost of reaching the goal from `n'`:

`h(n) ≤ c(n, a, n') + h(n')`

This is a form of the general **triangle inequality**, which stipulates that each side of a triangle cannot be longer than the sum of the other two sides; here the triangle is formed by `n`, `n'`, and the goal closest to `n`. It is fairly easy to show (Exercise 4.7) that every consistent heuristic is also admissible. The most important consequence: **A\* using GRAPH-SEARCH is optimal if `h(n)` is consistent**. Although consistency is a stricter requirement than admissibility, "one has to work quite hard to concoct heuristics that are admissible but not consistent"; all the admissible heuristics discussed in this chapter are also consistent, and `h_SLD` is consistent because the general triangle inequality is satisfied when each side is measured by straight-line distance and the straight-line distance between `n` and `n'` is no greater than `c(n, a, n')` (trang 129).

Another important consequence: **if `h(n)` is consistent then the values of `f(n)` along any path are nondecreasing**. The proof follows directly from the definition: suppose `n'` is a successor of `n`; then `g(n') = g(n) + c(n, a, n')` for some `a`, and

`f(n') = g(n') + h(n') = g(n) + c(n, a, n') + h(n') ≥ g(n) + h(n) = f(n)`

It follows that the sequence of nodes expanded by A\* using GRAPH-SEARCH is in nondecreasing order of `f(n)`, hence **the first goal node selected for expansion must be an optimal solution**, since all later nodes will be at least as expensive (trang 129).

**CONTOURS** — the fact that `f`-costs are nondecreasing along any path means we can draw contours in the state space, just like the contours in a topographic map. Figure 4.4 (trang 130) shows contours at `f = 380`, `f = 400` and `f = 420` with Arad as the start state; nodes inside a given contour have `f`-costs less than or equal to the contour value. Because A\* expands the fringe node of lowest `f`-cost, an A\* search fans out from the start node adding nodes in concentric bands of increasing `f`-cost. With uniform-cost search (`h(n) = 0`) the bands are "circular" around the start state; with more accurate heuristics the bands stretch toward the goal state and become more narrowly focused around the optimal path. If `C*` is the cost of the optimal solution path then:

- A\* expands all nodes with `f(n) < C*`;
- A\* might then expand some of the nodes right on the "goal contour" (where `f(n) = C*`) before selecting a goal node.

A\* expands **no** nodes with `f(n) > C*` — for example Timisoara is not expanded in Figure 4.3 even though it is a child of the root. The subtree below Timisoara is **pruned**; because `h_SLD` is admissible the algorithm can safely ignore this subtree while still guaranteeing optimality. The concept of pruning — eliminating possibilities from consideration without having to examine them — is important for many areas of AI (trang 129–130).

**Completeness**: as we add bands of increasing `f` we must eventually reach a band where `f` is equal to the cost of the path to a goal state; completeness requires that there be only finitely many nodes with cost less than or equal to `C*`, a condition that is true if all step costs exceed some finite `ε` and if `b` is finite (trang 129).

**Optimally efficient**: among optimal algorithms of this type — algorithms that extend search paths from the root — A\* is **optimally efficient for any given heuristic function**; no other optimal algorithm is guaranteed to expand fewer nodes than A\* (except possibly through tie-breaking among nodes with `f(n) = C*`). This is because any algorithm that does not expand all nodes with `f(n) < C*` runs the risk of missing the optimal solution (trang 130).

**Limits of A\***: being complete, optimal and optimally efficient does not make A\* the answer to all searching needs. For most problems the number of nodes within the goal contour search space is still **exponential in the length of the solution**. Although the proof is beyond the scope of the book, it has been shown that exponential growth will occur unless the error in the heuristic function grows no faster than the logarithm of the actual path cost:

`|h(n) − h*(n)| ≤ O(log h*(n))`

where `h*(n)` is the true cost of getting from `n` to the goal. For almost all heuristics in practical use the error is at least proportional to the path cost, and the resulting exponential growth eventually overtakes any computer. For this reason it is often impractical to insist on finding an optimal solution; one can use variants of A\* that find suboptimal solutions quickly, or design heuristics that are more accurate but not strictly admissible. In any case a good heuristic still provides enormous savings compared with uninformed search (trang 130).

Computation time is not, however, A\*'s main drawback: because it keeps all generated nodes in memory (as do all GRAPH-SEARCH algorithms), A\* usually **runs out of space long before it runs out of time**, which makes it impractical for many large-scale problems (trang 130).

#### 4.1.3 Memory-bounded heuristic search (trang 130–133)

The simplest way to reduce memory requirements for A\* is to adapt the idea of iterative deepening to the heuristic search context, resulting in **IDA\*** (iterative-deepening A\*). The main difference from standard iterative deepening is that the cutoff used is the **`f`-cost (`g + h`)** rather than the depth; at each iteration the cutoff value is the smallest `f`-cost of any node that exceeded the cutoff on the previous iteration. IDA\* is practical for many problems with unit step costs and avoids the substantial overhead associated with keeping a sorted queue of nodes; unfortunately it suffers from the same difficulties with real-valued costs as the iterative version of uniform-cost search described in Exercise 3.11 (trang 130).

**RECURSIVE-BEST-FIRST-SEARCH (RBFS)** — Figure 4.5, trang 131 — a simple recursive algorithm that attempts to mimic standard best-first search using only linear space:

```
function RECURSIVE-BEST-FIRST-SEARCH(problem) returns a solution, or failure
  RBFS(problem, MAKE-NODE(INITIAL-STATE[problem]), ∞)

function RBFS(problem, node, f-limit) returns a solution, or failure and a new f-cost limit
  if GOAL-TEST[problem](STATE[node]) then return node
  successors ← EXPAND(node, problem)
  if successors is empty then return failure, ∞
  for each s in successors do
      f[s] ← max(g(s) + h(s), f[node])
  repeat
      best ← the lowest f-value node in successors
      if f[best] > f-limit then return failure, f[best]
      alternative ← the second-lowest f-value among successors
      result, f[best] ← RBFS(problem, best, min(f-limit, alternative))
      if result ≠ failure then return result
```

Its structure is similar to that of recursive depth-first search, but rather than continuing indefinitely down the current path it keeps track of the `f`-value of the best alternative path available from any ancestor of the current node. If the current node exceeds this limit, the recursion unwinds back to the alternative path. As the recursion unwinds, RBFS replaces the `f`-value of each node along the path with the best `f`-value of its children; in this way it remembers the `f`-value of the best leaf in the forgotten subtree and can therefore decide whether it is worth reexpanding the subtree at some later time (trang 131–132).

Figure 4.6 (trang 132) shows how RBFS reaches Bucharest: (a) the path via Rimnicu Vilcea is followed until the current best leaf (Pitesti) has a value that is worse than the best alternative path (Fagaras); (b) the recursion unwinds and the best leaf value of the forgotten subtree (**417**) is backed up to Rimnicu Vilcea, then Fagaras is expanded revealing a best leaf value of **450**; (c) the recursion unwinds and **450** is backed up to Fagaras, then Rimnicu Vilcea is expanded — this time, because the best alternative path (through Timisoara) costs at least **447**, the expansion continues to Bucharest.

RBFS is somewhat more efficient than IDA\* but still suffers from excessive node regeneration. In the example, RBFS first follows the path via Rimnicu Vilcea, then "changes its mind" and tries Fagaras, then changes its mind back again. These mind changes occur because every time the current best path is extended there is a good chance its `f`-value will increase (`h` is usually less optimistic for nodes closer to the goal); when this happens, particularly in large search spaces, the second-best path might become the best path and the search has to backtrack to follow it. Each mind change corresponds to an iteration of IDA\* and could require many reexpansions of forgotten nodes (trang 132).

Like A\*, RBFS is **optimal if the heuristic function `h(n)` is admissible**. Its **space complexity is linear in the depth of the deepest optimal solution**, but its **time complexity is rather difficult to characterize**: it depends both on the accuracy of the heuristic function and on how often the best path changes as nodes are expanded. Both IDA\* and RBFS are subject to the potentially exponential increase in complexity associated with searching on graphs (Section 3.5), because they cannot check for repeated states other than those on the current path, so they may explore the same state many times (trang 132).

IDA\* and RBFS also suffer from using **too little** memory: between iterations IDA\* retains only a single number (the current `f`-cost limit), and RBFS retains more information but still uses only linear space — "even if more memory were available, RBFS has no way to make use of it" (trang 132).

**MA\*** (memory-bounded A\*) and **SMA\*** (simplified MA\*) do use all available memory. SMA\* proceeds just like A\*, expanding the best leaf until memory is full; at that point it cannot add a new node without dropping an old one, so SMA\* always drops the **worst leaf node** — the one with the highest `f`-value. Like RBFS, SMA\* then backs up the value of the forgotten node to its parent, so the ancestor of a forgotten subtree knows the quality of the best path in that subtree; SMA\* regenerates the subtree only when all other paths have been shown to look worse than the path it has forgotten. Another way of saying this: if all descendants of a node `n` are forgotten, we will not know which way to go from `n`, but we will still have an idea of how worthwhile it is to go anywhere from `n` (trang 132–133).

The book does not reproduce the complete algorithm ("too complicated to reproduce here") but highlights one subtlety: if all leaf nodes have the same `f`-value, the algorithm might select the same node for deletion and expansion. SMA\* solves this by expanding the **newest** best leaf and deleting the **oldest** worst leaf; these can be the same node only if there is only one leaf, in which case the current search tree must be a single path from root to leaf that fills all of memory. If that leaf is not a goal node then even if it is on an optimal solution path, that solution is not reachable with the available memory, so the node can be discarded exactly as if it had no successors (trang 133).

SMA\* is **complete if there is any reachable solution** — that is, if `d`, the depth of the shallowest goal node, is less than the memory size expressed in nodes. It is **optimal if any optimal solution is reachable**; otherwise it returns the best reachable solution. In practical terms SMA\* might well be the best general-purpose algorithm for finding optimal solutions, particularly when the state space is a graph, step costs are not uniform, and node generation is expensive compared with the additional overhead of maintaining the open and closed lists. On very hard problems, however, SMA\* is often forced to switch back and forth continually between a set of candidate solution paths, only a small subset of which can fit in memory — this resembles **THRASHING** in disk paging systems. The extra time required for repeated regeneration of the same nodes means that problems practically solvable by A\* given unlimited memory become intractable for SMA\*: **memory limitations can make a problem intractable from the point of view of computation time**. "Although there is no theory to explain the tradeoff between time and memory, it seems that this is an inescapable problem. The only way out is to drop the optimality requirement" (trang 133).

#### 4.1.4 Learning to search better (trang 133–134)

**METALEVEL STATE SPACE**: each state captures the internal (computational) state of a program searching in an object-level state space such as Romania. For example, the internal state of the A\* algorithm consists of the current search tree; each action in the metalevel state space is a computation step that alters the internal state, such as expanding a leaf node and adding its successors to the tree. Thus Figure 4.3 — a sequence of larger and larger search trees — can be seen as depicting a path in the metalevel state space where each state on the path is an object-level search tree (trang 133–134).

The path in Figure 4.3 has five steps, including one step — the expansion of Fagaras — that is not especially helpful. For harder problems there will be many such missteps, and a metalevel learning algorithm can learn from these experiences to avoid exploring unpromising subtrees; the techniques are described in Chapter 21. The goal of learning is to **minimize the total cost of problem solving**, trading off computational expense and path cost (trang 134).

### 4.2 Heuristic Functions (trang 134–139)

#### 4.2.1 Heuristics for the 8-puzzle (trang 134–135)

The 8-puzzle was one of the earliest heuristic search problems; the object is to slide the tiles horizontally or vertically into the empty space until the configuration matches the goal configuration (Figure 4.7). The book's figures:

- The average solution cost for a randomly generated 8-puzzle instance is about **22 steps**;
- the **branching factor is about 3** (four possible moves when the empty tile is in the middle, two in a corner, three along an edge);
- an exhaustive search to depth 22 would look at about `3^22 ≈ 3.1 × 10^19` states;
- keeping track of repeated states cuts this down by a factor of about **170,000**, because there are only `9!/2 = 181,440` distinct reachable states;
- the corresponding number for the 15-puzzle is roughly `10^13`.

Two commonly used candidate heuristics (trang 135):

- `h1` = **the number of misplaced tiles**. For Figure 4.7 all eight tiles are out of position, so the start state has `h1 = 8`. `h1` is admissible because any tile that is out of place must be moved at least once.
- `h2` = **the sum of the distances of the tiles from their goal positions**. Because tiles cannot move along diagonals, the distance counted is the sum of the horizontal and vertical distances — sometimes called the **city block distance** or **Manhattan distance**. `h2` is also admissible because all any move can do is move one tile one step closer to the goal. Tiles 1 to 8 in the start state give a Manhattan distance of `h2 = 3 + 1 + 2 + 2 + 2 + 3 + 3 + 2 = 18`.

Neither overestimates the true solution cost, which is **26** (the solution of the Figure 4.7 instance is 26 steps long).

#### 4.2.2 EFFECTIVE BRANCHING FACTOR and heuristic accuracy (trang 135–136)

One way to characterize the quality of a heuristic is the **effective branching factor `b*`**. If the total number of nodes generated by A\* for a particular problem is `N` and the solution depth is `d`, then `b*` is the branching factor that a uniform tree of depth `d` would have to have in order to contain `N + 1` nodes:

`N + 1 = 1 + b* + (b*)^2 + … + (b*)^d`

For example, if A\* finds a solution at depth 5 using 52 nodes, the effective branching factor is **1.92**. `b*` can vary across problem instances but is usually fairly constant for sufficiently hard problems, so experimental measurements on a small set of problems provide a good guide to a heuristic's overall usefulness. A well-designed heuristic would have `b*` close to 1, allowing fairly large problems to be solved (trang 135).

The book's experiment: **1200 random problems** with solution lengths from 2 to 24 (100 for each even number), solved with iterative deepening search and with A\* tree search using `h1` and `h2`. Figure 4.8 (trang 136) gives the average number of nodes generated and the effective branching factor:

| `d` | IDS search cost | A\*(`h1`) | A\*(`h2`) | IDS `b*` | A\*(`h1`) `b*` | A\*(`h2`) `b*` |
|---|---|---|---|---|---|---|
| 2 | 10 | 6 | 6 | 2.45 | 1.79 | 1.79 |
| 4 | 112 | 13 | 12 | 2.87 | 1.48 | 1.45 |
| 6 | 680 | 20 | 18 | 2.73 | 1.34 | 1.30 |
| 8 | 6,384 | 39 | 25 | 2.80 | 1.33 | 1.24 |
| 10 | 47,127 | 93 | 39 | 2.79 | 1.38 | 1.22 |
| 12 | 3,644,035 | 227 | 73 | 2.78 | 1.42 | 1.24 |
| 14 | — | 539 | 113 | — | 1.44 | 1.23 |

The results suggest that `h2` is better than `h1` and far better than using iterative deepening search; on solutions of length 14, A\* with `h2` is **30,000 times** more efficient than uninformed iterative deepening search (trang 136).

**DOMINATION**: it is easy to see from the definitions that `h2(n) ≥ h1(n)` for any node `n`, so `h2` **dominates** `h1`. Domination translates directly into efficiency: A\* using `h2` will never expand more nodes than A\* using `h1` (except possibly for some nodes with `f(n) = C*`). The argument: every node with `f(n) < C*` will surely be expanded, which is the same as saying every node with `h(n) < C* − g(n)` will surely be expanded; but because `h2` is at least as big as `h1` for all nodes, every node surely expanded by A\* with `h2` will also surely be expanded with `h1`, and `h1` might also cause other nodes to be expanded as well. Hence it is **always better to use a heuristic function with higher values**, provided it does not overestimate and the computation time for the heuristic is not too large (trang 136).

#### 4.2.3 Inventing admissible heuristic functions (trang 136–138)

`h1` and `h2` are estimates of the remaining path length for the 8-puzzle, but they are also **perfectly accurate path lengths for simplified versions of the puzzle**. If the rules were changed so that a tile could move anywhere instead of just to the adjacent empty square, then `h1` would give the exact number of steps in the shortest solution. Similarly, if a tile could move one square in any direction, even onto an occupied square, then `h2` would give the exact number of steps. A problem with fewer restrictions on the actions is called a **RELAXED PROBLEM**, and: **the cost of an optimal solution to a relaxed problem is an admissible heuristic for the original problem**. The heuristic is admissible because the optimal solution in the original problem is, by definition, also a solution in the relaxed problem and therefore must be at least as expensive as the optimal solution in the relaxed problem. Because the derived heuristic is an exact cost for the relaxed problem, it must obey the triangle inequality and is therefore **consistent** (trang 137).

If a problem definition is written down in a formal language it is possible to construct relaxed problems automatically. For the 8-puzzle, the actions are described as:

> A tile can move from square A to square B if A is horizontally or vertically adjacent to B **and** B is blank.

Removing one or both conditions yields three relaxed problems (trang 138):

- (a) *A tile can move from square A to square B if A is adjacent to B.* → derives `h2` (Manhattan distance), because `h2` would be the proper score if we moved each tile in turn to its destination.
- (b) *A tile can move from square A to square B if B is blank.* → the derived heuristic is discussed in Exercise 4.9 (Gaschnig's heuristic).
- (c) *A tile can move from square A to square B.* → derives `h1` (misplaced tiles), because it would be the proper score if tiles could move to their intended destination in one step.

It is **crucial** that the relaxed problems generated by this technique can be solved essentially without search, because the relaxed rules allow the problem to be decomposed into eight independent subproblems; if the relaxed problem is hard to solve, the values of the corresponding heuristic will be expensive to obtain (trang 138).

**ABSOLVER** — a program that can generate heuristics automatically from problem definitions using the relaxed-problem method and various other techniques (Prieditis, 1993). ABSOLVER generated a new heuristic for the 8-puzzle better than any preexisting heuristic and found the first useful heuristic for the Rubik's cube puzzle (trang 138).

One problem with generating new heuristics is that one often fails to get one "clearly best" heuristic. If a collection of admissible heuristics `h1 … hm` is available and none dominates any of the others, we need not choose: we can define

`h(n) = max{h1(n), …, hm(n)}`

This composite heuristic uses whichever function is most accurate on the node in question. Because the component heuristics are admissible, `h` is admissible; it is also easy to prove that `h` is consistent, and `h` dominates all of its component heuristics (trang 138).

**SUBPROBLEM** and **PATTERN DATABASES**: admissible heuristics can also be derived from the solution cost of a **subproblem**. Figure 4.9 (trang 139) shows a subproblem of the 8-puzzle instance in Figure 4.7: getting tiles 1, 2, 3 and 4 into their correct positions without worrying about the other tiles. The cost of the optimal solution of this subproblem is clearly a lower bound on the cost of the complete problem, and it turns out to be substantially more accurate than Manhattan distance in some cases. The idea behind **pattern databases** is to store these exact solution costs for every possible subproblem instance — in this example every possible configuration of the four tiles and the blank. (The locations of the other four tiles are irrelevant for the subproblem, but moves of those tiles do count towards the cost.) Then an admissible heuristic `h_DB` is computed for each complete state encountered during a search simply by looking up the corresponding subproblem configuration in the database; the database itself is constructed by searching backwards from the goal state and recording the cost of each new pattern encountered, and the expense of this search is amortized over many subsequent problem instances (trang 138).

The choice of 1-2-3-4 is fairly arbitrary; databases could also be constructed for 5-6-7-8, for 2-4-6-8, and so on. Each database yields an admissible heuristic and these heuristics can be combined by taking the maximum. A combined heuristic of this kind is much more accurate than Manhattan distance: the number of nodes generated when solving random 15-puzzles can be reduced by a factor of **1000** (trang 139).

One might wonder whether the heuristics from the 1-2-3-4 database and the 5-6-7-8 database could be **added**, since the two subproblems seem not to overlap. The answer is **no**, because the solutions of the two subproblems for a given state will almost certainly share some moves — it is unlikely that 1-2-3-4 can be moved into place without touching 5-6-7-8 and vice versa. But if we record **not** the total cost of solving the 1-2-3-4 subproblem but just the number of moves involving 1-2-3-4, then the sum of the two costs is still a lower bound on the cost of solving the entire problem. This is the idea behind **DISJOINT PATTERN DATABASES**, with which random 15-puzzles can be solved in a few milliseconds — the number of nodes generated is reduced by a factor of **10,000** compared with Manhattan distance — and for 24-puzzles a speedup of roughly a **million** can be obtained (trang 139).

Disjoint pattern databases work for sliding-tile puzzles because the problem can be divided so that each move affects only one subproblem (only one tile is moved at a time). For a problem such as Rubik's cube this subdivision cannot be done because each move affects **8 or 9 of the 26 cubies**, and it is currently not clear how to define disjoint databases for such problems (trang 139).

#### 4.2.4 Learning heuristics from experience (trang 138–139)

A heuristic function `h(n)` is supposed to estimate the cost of a solution beginning from the state at node `n`. One solution is to devise relaxed problems whose optimal solution can be found easily; another is to **learn from experience**, where "experience" means solving lots of 8-puzzles. Each optimal solution to an 8-puzzle problem provides examples from which `h(n)` can be learned; each example consists of a state from the solution path and the actual cost of the solution from that point. From these examples an inductive learning algorithm can construct a function `h(n)` that can (with luck) predict solution costs for other states that arise during search; techniques using neural nets and decision trees are demonstrated in Chapter 18, and the reinforcement learning methods of Chapter 21 are also applicable (trang 138–139).

Inductive learning methods work best when supplied with **FEATURES** of a state that are relevant to its evaluation rather than with just the raw state description. For example the feature "number of misplaced tiles" might be helpful in predicting the actual distance of a state from the goal; call this feature `x1(n)`. Taking 100 randomly generated 8-puzzle configurations and gathering statistics on their actual solution costs might show that when `x1(n)` is 5 the average solution cost is around 14, and so on. A second feature `x2(n)` might be "number of pairs of adjacent tiles that are also adjacent in the goal state". A common approach is to combine them in a **linear combination**:

`h(n) = c1·x1(n) + c2·x2(n)`

with the constants `c1` and `c2` adjusted to give the best fit to the actual data on solution costs; presumably `c1` should be positive and `c2` should be negative (trang 139).

### 4.3 Local Search Algorithms and Optimization Problems (trang 139–148)

The search algorithms seen so far explore search spaces systematically, keeping one or more paths in memory and recording which alternatives have been explored at each point; when a goal is found, the path to that goal constitutes the solution. In many problems, however, **the path to the goal is irrelevant**: in the 8-queens problem what matters is the final configuration of queens, not the order in which they are added. This class includes integrated-circuit design, factory-floor layout, job-shop scheduling, automatic programming, telecommunications network optimization, vehicle routing and portfolio management (trang 139).

**LOCAL SEARCH** algorithms operate using a single **current state** rather than multiple paths and generally move only to neighbors of that state; typically the paths followed are not retained. They are not systematic, but they have two key advantages: (1) they use very little memory — usually a constant amount; and (2) they can often find reasonable solutions in large or infinite (continuous) state spaces for which systematic algorithms are unsuitable (trang 139).

Besides finding goals, local search is useful for solving pure **OPTIMIZATION PROBLEMS**, in which the aim is to find the best state according to an **OBJECTIVE FUNCTION**. Many optimization problems do not fit the standard search model of Chapter 3: nature provides an objective function — reproductive fitness — that Darwinian evolution could be seen as attempting to optimize, but there is no "goal test" and no "path cost" for this problem (trang 139–140).

The **STATE SPACE LANDSCAPE** (Figure 4.10, trang 140) has both "location" (defined by the state) and "elevation" (defined by the value of the heuristic cost function or objective function). If elevation corresponds to cost, the aim is to find the lowest valley — a **global minimum**; if elevation corresponds to an objective function, the aim is to find the highest peak — a **global maximum** (convert from one to the other by inserting a minus sign). A **complete** local search algorithm always finds a goal if one exists; an **optimal** one always finds a global minimum/maximum (trang 140).

#### 4.3.1 HILL-CLIMBING search (trang 140–143)

```
function HILL-CLIMBING(problem) returns a state that is a local maximum
  inputs: problem, a problem
  local variables: current, a node
                   neighbor, a node
  current ← MAKE-NODE(INITIAL-STATE[problem])
  loop do
      neighbor ← a highest-valued successor of current
      if VALUE[neighbor] < VALUE[current] then return STATE[current]
      current ← neighbor
```

Figure 4.11, trang 141 — the **steepest-ascent** version, the most basic local search technique: at each step the current node is replaced by the best neighbor, meaning the neighbor with the highest `VALUE`; if a heuristic cost estimate `h` is used we would find the neighbor with the lowest `h`. The algorithm does not maintain a search tree, so the current node data structure need only record the state and its objective function value. It does not look ahead beyond the immediate neighbors of the current state — the book compares this to trying to find the top of Mount Everest in a thick fog while suffering from amnesia (trang 140).

For the 8-queens problem, local-search algorithms typically use a **complete-state formulation** where each state has 8 queens on the board, one per column; the successor function returns all states generated by moving a single queen to another square in the same column, so each state has `8 × 7 = 56` successors. The heuristic cost function `h` is the number of pairs of queens that are attacking each other, either directly or indirectly; the global minimum of this function is zero, occurring only at perfect solutions. Figure 4.12(a) (trang 141) shows a state with `h = 17` and the values of all its successors, with the best successors having `h = 12`. Hill-climbing algorithms typically choose randomly among the set of best successors if there is more than one (trang 141).

Hill climbing is sometimes called **GREEDY LOCAL SEARCH** because it grabs a good neighbor state without thinking ahead about where to go next. It often makes very rapid progress toward a solution because it is usually quite easy to improve a bad state: from the state in Figure 4.12(a) it takes just **five steps** to reach the state in Figure 4.12(b), which has `h = 1` and is very nearly a solution. Unfortunately hill climbing often gets stuck for the following reasons (trang 142):

- **Local maxima**: a local maximum is a peak that is higher than each of its neighboring states but lower than the global maximum; hill-climbing algorithms that reach the vicinity of a local maximum are drawn upwards toward the peak and then stuck with nowhere to go (Figure 4.10). Concretely, the state in Figure 4.12(b) is a local maximum (i.e. a local minimum for the cost `h`): every move of a single queen makes the situation worse.
- **Ridges** (Figure 4.13, trang 143): a ridge results in a sequence of local maxima that is very difficult for greedy algorithms to navigate; from each local maximum, all the available actions point downhill.
- **Plateaux**: an area of the state space landscape where the evaluation function is flat; it can be a flat local maximum, from which no uphill exit exists, or a **shoulder**, from which it is possible to make progress. A hill-climbing search might be unable to find its way off the plateau.

In each case the algorithm reaches a point at which no progress is being made. Starting from a randomly generated 8-queens state, steepest-ascent hill climbing gets stuck **86%** of the time, solving only **14%** of problem instances; it works quickly, taking just **4 steps** on average when it succeeds and **3** when it gets stuck — "not bad for a state space with `8^8 ≈ 17 million` states" (trang 142).

The algorithm in Figure 4.11 halts if it reaches a plateau where the best successor has the same value as the current state. Allowing a **SIDEWAYS MOVE** in the hope that the plateau is really a shoulder is usually a good idea, but care is needed: if sideways moves are always allowed when there are no uphill moves, an infinite loop occurs whenever the algorithm reaches a flat local maximum that is not a shoulder. One common solution is to limit the number of consecutive sideways moves, for example up to **100** consecutive sideways moves in the 8-queens problem; this raises the percentage of instances solved by hill climbing from **14% to 94%**. Success comes at a cost: the algorithm averages roughly **21 steps** for each successful instance and **64** for each failure (trang 142).

**STOCHASTIC HILL CLIMBING** chooses at random from among the uphill moves; the probability of selection can vary with the steepness of the uphill move. This usually converges more slowly than steepest ascent, but in some state landscapes it finds better solutions. **FIRST-CHOICE HILL CLIMBING** implements stochastic hill climbing by generating successors randomly until one is generated that is better than the current state — a good strategy when a state has many (e.g. thousands of) successors (trang 142).

Hill climbing is **incomplete** — it often fails to find a goal when one exists because it can get stuck on local maxima. **RANDOM-RESTART HILL CLIMBING** adopts the adage "if at first you don't succeed, try, try again": it conducts a series of hill-climbing searches from randomly generated initial states, stopping when a goal is found. It is complete with probability approaching 1, for the trivial reason that it will eventually generate a goal state as the initial state. If each hill-climbing search has probability `p` of success, the expected number of restarts required is `1/p`. For 8-queens instances with no sideways moves allowed, `p ≈ 0.14`, so roughly **7 iterations** are needed to find a goal (**6 failures and 1 success**); the expected number of steps is the cost of one successful iteration plus `(1 − p)/p` times the cost of failure, or roughly **22 steps**. When sideways moves are allowed, `1/0.94 ≈ 1.06` iterations are needed on average and about `(1 × 21) + (0.06/0.94) × 64 ≈ 25` steps. For 8-queens, then, random-restart hill climbing is very effective indeed; even for **three million queens** the approach can find solutions in under a minute (trang 142–143).

The success of hill climbing depends very much on the shape of the state-space landscape: if there are few local maxima and plateaux, random-restart hill climbing will find a good solution very quickly. Many real problems, however, have a landscape that "looks more like a family of porcupines on a flat floor, with miniature porcupines living on the tip of each porcupine needle, ad infinitum"; NP-hard problems typically have an exponential number of local maxima to get stuck on. Despite this, a reasonably good local maximum can often be found after a small number of restarts (trang 143).

#### 4.3.2 SIMULATED ANNEALING search (trang 144–145)

A hill-climbing algorithm that never makes "downhill" moves is guaranteed to be incomplete because it can get stuck on a local maximum; in contrast a purely **random walk** — moving to a successor chosen uniformly at random — is complete but extremely inefficient. Simulated annealing combines hill climbing with a random walk in a way that yields both efficiency and completeness. In metallurgy, *annealing* is the process used to temper or harden metals and glass by heating them to a high temperature and then gradually cooling them, allowing the material to coalesce into a low-energy crystalline state. From the point of view of **GRADIENT DESCENT** (minimizing cost), imagine getting a ping-pong ball into the deepest crevice in a bumpy surface: letting it roll brings it to rest at a local minimum, while shaking the surface can bounce it out of the local minimum. The trick is to shake just hard enough to bounce the ball out of local minima but not hard enough to dislodge it from the global minimum; simulated annealing starts by shaking hard (high temperature) and then gradually reduces the intensity of the shaking (lowers the temperature) (trang 144).

```
function SIMULATED-ANNEALING(problem, schedule) returns a solution state
  inputs: problem, a problem
          schedule, a mapping from time to "temperature"
  local variables: current, a node
                   next, a node
                   T, a "temperature" controlling the probability of downward steps
  current ← MAKE-NODE(INITIAL-STATE[problem])
  for t ← 1 to ∞ do
      T ← schedule[t]
      if T = 0 then return current
      next ← a randomly selected successor of current
      ΔE ← VALUE[next] − VALUE[current]
      if ΔE > 0 then current ← next
      else current ← next only with probability e^{ΔE/T}
```

Figure 4.14, trang 145. The innermost loop is quite similar to hill climbing, but instead of picking the best move it picks a random move: if the move improves the situation it is always accepted, otherwise it is accepted with some probability less than 1. The probability decreases exponentially with the "badness" of the move — the amount `ΔE` by which the evaluation is worsened — and also decreases as the temperature `T` goes down: bad moves are more likely to be allowed at the start when the temperature is high, and become more unlikely as `T` decreases. One can prove that if the schedule lowers `T` slowly enough, the algorithm will find a global optimum with probability approaching 1 (trang 145).

Simulated annealing was first used extensively to solve VLSI layout problems in the early 1980s and has been applied widely to factory scheduling and other large-scale optimization tasks (trang 145).

#### 4.3.3 LOCAL BEAM SEARCH (trang 144–145)

Keeping just one node in memory might seem an extreme reaction to memory limitations: the local beam search algorithm keeps track of **`k` states** rather than just one. It begins with `k` randomly generated states; at each step all the successors of all `k` states are generated; if any one is a goal the algorithm halts; otherwise it selects the `k` best successors from the complete list and repeats (trang 145).

```
LOCAL-BEAM-SEARCH(k, problem):
  current ← k randomly generated states
  loop do
      if any state is a goal then return it
      successors ← all successors of all k states
      current ← the k best successors
```

Local beam search with `k` states may seem like nothing more than running `k` random restarts in parallel, but the two algorithms are quite different: in a random-restart search each search process runs independently, whereas in local beam search useful information is passed among the `k` parallel search threads. For example, if one state generates several good successors and the other `k − 1` states all generate bad successors, then the first state says to the others "come over here, the grass is greener!" — the algorithm quickly abandons unfruitful searches and moves its resources to where the most progress is being made (trang 145–146).

In its simplest form local beam search can suffer from a **lack of diversity** among the `k` states: they can quickly become concentrated in a small region of the state space, making the search little more than an expensive version of hill climbing. A variant called **STOCHASTIC BEAM SEARCH**, analogous to stochastic hill climbing, helps: instead of choosing the best `k` from the pool of candidate successors, it chooses `k` successors at random, with the probability of choosing a given successor an increasing function of its value. Stochastic beam search bears some resemblance to natural selection, whereby the successors (offspring) of a state (organism) populate the next generation according to its value (fitness) (trang 146).

#### 4.3.4 GENETIC ALGORITHM (trang 145–148)

A **genetic algorithm (GA)** is a variant of stochastic beam search in which successor states are generated by **combining two parent states** rather than by modifying a single state; the analogy to natural selection is the same, except that this is sexual rather than asexual reproduction. Like beam search, GAs begin with a set of `k` randomly generated states called the **POPULATION**; each state, or individual, is represented as a string over a finite alphabet — most commonly a string of 0s and 1s. For example an 8-queens state must specify the positions of 8 queens, each in a column of 8 squares, and so requires `8 × log2 8 = 24` bits; alternatively the state could be represented as **8 digits**, each in the range from 1 to 8 (the two encodings behave differently) (trang 146).

Figure 4.15 (trang 147) shows the production of the next generation: (a) a population of four 8-digit strings; (b) each state is rated by the evaluation function, or in GA terminology the **FITNESS FUNCTION**. A fitness function should return higher values for better states, so for 8-queens the book uses the number of nonattacking pairs of queens, which has a value of **28** for a solution; the values of the four states are **24, 23, 20 and 11**, and in this particular variant the probability of being chosen for reproducing is directly proportional to the fitness score. (c) A random choice of two pairs is selected for reproduction in accordance with those probabilities — one individual is selected twice and one not at all. (d) For each pair a **crossover point** is randomly chosen from the positions in the string; in Figure 4.15 the crossover points are after the third digit in the first pair and after the fifth digit in the second pair. The offspring are created by crossing over the parent strings at the crossover point: the first child of the first pair gets the first three digits from the first parent and the remaining digits from the second, whereas the second child gets the first three digits from the second parent and the rest from the first. (e) Each location is subject to random **MUTATION** with a small independent probability — one digit was mutated in the first, third and fourth offspring, which in 8-queens corresponds to choosing a queen at random and moving it to a random square in its column (trang 147–148).

Figure 4.16 (trang 147) shows the 8-queens states corresponding to the first two parents in Figure 4.15(c) and the first offspring in Figure 4.15(d): the shaded columns are lost in the crossover step and the unshaded columns are retained. The example illustrates that when two parent states are quite different, crossover can produce a state that is a long way from either parent state; the population is often quite diverse early on, so crossover (like simulated annealing) frequently takes large steps in the state space early in the search and smaller steps later when most individuals are quite similar (trang 147–148).

```
function GENETIC-ALGORITHM(population, FITNESS-FN) returns an individual
  inputs: population, a set of individuals
          FITNESS-FN, a function that measures the fitness of an individual
  repeat
      new-population ← empty set
      loop for i from 1 to SIZE(population) do
          x ← RANDOM-SELECTION(population, FITNESS-FN)
          y ← RANDOM-SELECTION(population, FITNESS-FN)
          child ← REPRODUCE(x, y)
          if (small random probability) then child ← MUTATE(child)
          add child to new-population
      population ← new-population
  until some individual is fit enough, or enough time has elapsed
  return the best individual in population, according to FITNESS-FN

function REPRODUCE(x, y) returns an individual
  inputs: x, y, parent individuals
  n ← LENGTH(x)
  c ← random number from 1 to n
  return APPEND(SUBSTRING(x, 1, c), SUBSTRING(y, c + 1, n))
```

Figure 4.17, trang 148. The book notes this is the same algorithm as diagrammed in Figure 4.15 with one variation: in this more popular version each mating of two parents produces only **one** offspring, not two. A footnote adds that there are many variants of the selection rule; the method of culling, in which all individuals below a given threshold are discarded, can be shown to converge faster than the random version (Baum et al., 1995) (trang 146).

Like stochastic beam search, genetic algorithms combine an uphill tendency with random exploration and exchange of information among parallel search threads. The primary advantage, if any, comes from the crossover operation; yet it can be shown mathematically that if the positions of the genetic code are permuted initially in a random order, crossover conveys **no advantage**. Intuitively the advantage comes from the ability of crossover to combine large blocks of letters that have evolved independently to perform useful functions, thus raising the level of granularity at which the search operates — for example, putting the first three queens in positions 2, 4 and 6 (where they do not attack each other) might constitute a useful block that can be combined with other blocks (trang 148).

**SCHEMA**: the theory of genetic algorithms explains this using the idea of a **schema**, a substring in which some of the positions can be left unspecified. For example the schema `246*****` describes all 8-queens states in which the first three queens are in positions 2, 4 and 6 respectively; strings that match the schema (such as `24613578`) are called **instances** of the schema. It can be shown that if the average fitness of the instances of a schema is above the mean, then the number of instances of the schema within the population will grow over time. Clearly this effect is unlikely to be significant if adjacent bits are totally unrelated to each other, because then there will be few contiguous blocks that provide a consistent benefit. Genetic algorithms work best when schemas correspond to **meaningful components of a solution** — for example, if the string represents an antenna, the schemas may represent components such as reflectors and deflectors, and a good component is likely to be good in a variety of different designs. This suggests that successful use of genetic algorithms requires **careful engineering of the representation** (trang 148). A footnote also notes that the encoding matters: with a 24-bit encoding instead of 8 digits, the crossover point has a **2/3** chance of being in the middle of a digit, resulting in an essentially arbitrary mutation of that digit (trang 147).

In practice genetic algorithms have had a widespread impact on optimization problems such as circuit layout and job-shop scheduling. At present it is not clear whether the appeal of genetic algorithms arises from their performance or from their aesthetically pleasing origins in the theory of evolution; much work remains to be done to identify the conditions under which they perform well (trang 148).

### 4.4 Local Search in Continuous Spaces (trang 148–151)

Most real-world environments are continuous, yet none of the algorithms described so far can handle continuous state spaces — the successor function would in most cases return infinitely many states. The literature on this topic is vast; many of the basic techniques originated in the 17th century after the development of calculus by Newton and Leibniz (trang 148).

The book's example: place three new airports anywhere in Romania such that the sum of squared distances from each city on the map to its nearest airport is minimized. The state space is defined by the coordinates of the airports, `(x1, y1), (x2, y2), (x3, y3)` — a **six-dimensional** space; states are defined by an `n`-dimensional vector of variables `x`. The objective function `f(x1, y1, x2, y2, x3, y3)` is relatively easy to compute for a particular state once we compute the closest cities, but rather tricky to write down in general (trang 150).

One way to avoid continuous problems is to **discretize** the neighborhood of each state: move only one airport at a time in either the `x` or `y` direction by a fixed amount `±δ`, giving 12 possible successors for each state with 6 variables; then any of the local search algorithms described previously can be applied. Stochastic hill climbing and simulated annealing can also be applied directly without discretizing, since these algorithms choose successors randomly, which can be done by generating random vectors of length 6 (trang 150).

**GRADIENT** methods attempt to use the gradient of the landscape: the gradient of the objective function is a vector `∇f` giving the magnitude and direction of the steepest slope. In some cases a maximum can be found by solving `∇f = 0` (for example if we were placing just one airport, the solution is the arithmetic mean of all the cities' coordinates). In many cases this equation cannot be solved in closed form: with three airports the expression for the gradient depends on which cities are closest to each airport in the current state, so the gradient can be computed locally but not globally. Even so, steepest-ascent hill climbing can be performed by updating the current state via

`x ← x + α∇f(x)`

where `α` is a small constant. In other cases the objective function might not be available in differentiable form at all — for example when its value is determined by running a large-scale economic simulation package; then a so-called **EMPIRICAL GRADIENT** can be determined by evaluating the response to small increments and decrements in each coordinate. Empirical gradient search is the same as steepest-ascent hill climbing in a discretized version of the state space (trang 150–151).

Hidden beneath the phrase "`α` is a small constant" lies a huge variety of methods for adjusting `α`: if `α` is too small, too many steps are needed; if it is too large, the search could overshoot the maximum. The technique of **LINE SEARCH** tries to overcome this dilemma by extending the current gradient direction — usually by repeatedly doubling `α` — until `f` starts to decrease again; the point at which this occurs becomes the new current state. There are several schools of thought about how the new direction should be chosen at this point (trang 151).

**NEWTON-RAPHSON** is, for many problems, the most effective algorithm (Newton, 1671; Raphson, 1690). It is a general technique for finding roots of functions — solving equations of the form `g(x) = 0` — by computing a new estimate for the root `x` according to Newton's formula `x ← x − g(x)/g'(x)` [the displayed formula is lost in the extraction, trang 151]. To find a maximum or minimum of `f` we need `x` such that the gradient is zero (i.e. `∇f(x) = 0`); thus `g(x)` becomes `∇f(x)` and the update equation can be written in matrix-vector form as

`x ← x − H_f^{-1}(x) ∇f(x)`

where `H_f(x)` is the **HESSIAN** matrix of second derivatives, whose elements `H_ij` are given by `∂²f/∂x_i∂x_j`. Since the Hessian has `n^2` entries, Newton-Raphson becomes expensive in high-dimensional spaces, and many approximations have been developed (trang 151).

Local search methods suffer from local maxima, ridges and plateaux in continuous state spaces just as much as in discrete spaces; random restarts and simulated annealing can be used and are often helpful, but "high-dimensional continuous spaces are big places in which it is easy to get lost" (trang 151).

**CONSTRAINED OPTIMIZATION**: an optimization problem is constrained if solutions must satisfy some hard constraints on the values of each variable — for example, constraining airport sites to be inside Romania and on dry land rather than in the middle of lakes. The difficulty depends on the nature of the constraints and the objective function. The best-known category is **LINEAR PROGRAMMING**, where constraints must be linear inequalities forming a **convex** region and the objective function is also linear; linear programming problems can be solved in time **polynomial in the number of variables**. Problems with different types of constraints and objective functions have also been studied — quadratic programming, second-order conic programming, and so on (trang 151).

### 4.5 Online Search Agents and Unknown Environments (trang 151–158)

Up to this point the agents use **OFFLINE SEARCH** algorithms: they compute a complete solution before setting foot in the real world (Figure 3.1) and then execute the solution without recourse to their percepts. In contrast, an **ONLINE SEARCH** agent operates by interleaving computation and action: first it takes an action, then it observes the environment and computes the next action. Online search is a good idea in dynamic or semidynamic domains, where there is a penalty for sitting around and computing too long, and an even better idea for stochastic domains: an offline search would have to come up with an exponentially large contingency plan considering all possible happenings, while an online search need only consider what actually does happen. For example, a chess-playing agent is well advised to make its first move long before it has figured out the complete course of the game (trang 151–152).

Online search is a necessary idea for an **exploration problem**, where the states and actions are unknown to the agent: an agent in this state of ignorance must use its actions as experiments to determine what to do next, and hence must interleave computation and action. The canonical example is a robot placed in a new building that must explore it to build a map it can use for getting from A to B; methods for escaping from labyrinths are also examples. Spatial exploration is not the only form: a newborn baby has many possible actions but knows the outcomes of none of them and has experienced only a few of the reachable states, and its gradual discovery of how the world works is in part an online search process (trang 152).

#### 4.5.1 Online search problems (trang 152–154)

An online search problem can be solved only by an agent executing actions rather than by a purely computational process. The agent knows just the following (trang 152):

- `ACTIONS(s)`, which returns a list of actions allowed in state `s`;
- the step-cost function `c(s, a, s')` — note that this cannot be used until the agent knows that `s'` is the outcome;
- `GOAL-TEST(s)`.

In particular the agent cannot access the successors of a state except by actually trying all the actions in that state: in the maze of Figure 4.18 the agent does not know that going Up from `(1,1)` leads to `(1,2)`, nor, having done that, does it know that going Down will take it back to `(1,1)`. This degree of ignorance can be reduced in some applications — a robot explorer might know how its movement actions work and be ignorant only of the locations of obstacles (trang 152).

The book assumes the agent can always recognize a state it has visited before, and that the actions are deterministic (both assumptions are relaxed in Chapter 17). The agent might have access to an admissible heuristic function `h(s)` that estimates the distance from the current state to a goal state — for example in Figure 4.18 the agent might know the location of the goal and use the Manhattan distance heuristic. Typically the objective is to reach a goal state while minimizing cost; the cost is the total path cost of the path the agent actually travels, commonly compared with the path cost the agent would follow if it knew the search space in advance — the actual shortest path (or shortest complete exploration). In the language of online algorithms this is the **COMPETITIVE RATIO**, and we would like it to be as small as possible (trang 152).

It is easy to see that the best achievable competitive ratio is **infinite** in some cases: if some actions are irreversible, the online search might accidentally reach a dead-end state from which no goal state is reachable. More precisely, **no algorithm can avoid dead ends in all state spaces**: consider the two dead-end state spaces in Figure 4.19(a) — to an online search algorithm that has visited states `S` and `A` the two state spaces look identical, so it must make the same decision in both and will therefore fail in one of them. This is an example of an **ADVERSARY ARGUMENT**: we can imagine an adversary that constructs the state space while the agent explores it and can put the goals and dead ends wherever it likes. Figure 4.19(b) shows a two-dimensional environment that can cause an online search agent to follow an arbitrarily inefficient route to the goal: whichever choice the agent makes, the adversary blocks that route with another long, thin wall, so the path followed is much longer than the best possible path (trang 153–154).

Dead ends are a real difficulty for robot exploration — staircases, ramps, cliffs and all kinds of natural terrain present opportunities for irreversible actions. To make progress the book assumes the state space is **SAFELY EXPLORABLE** — some goal state is reachable from every reachable state. State spaces with reversible actions, such as mazes and 8-puzzles, can be viewed as undirected graphs and are clearly safely explorable. Even in safely explorable environments, **no bounded competitive ratio can be guaranteed** if there are paths of unbounded cost; this is easy to show with irreversible actions but remains true in the reversible case as Figure 4.19(b) shows. For this reason it is common to describe the performance of online search algorithms in terms of the **size of the entire state space** rather than just the depth of the shallowest goal (trang 154).

#### 4.5.2 Online search agents (trang 154–155)

After each action an online agent receives a percept telling it what state it has reached; from this information it can augment its map of the environment, and the current map is used to decide where to go next. This interleaving of planning and action means online search algorithms are quite different from offline algorithms: A\* can expand a node in one part of the space and then immediately expand a node in another part because node expansion involves **simulated** rather than real actions, whereas an online algorithm can expand only a node it physically occupies. To avoid traveling all the way across the tree to expand the next node it is better to expand nodes in a **local order** — depth-first search has exactly this property, because (except when backtracking) the next node expanded is a child of the previous node expanded (trang 154–155).

**ONLINE-DFS-AGENT** — Figure 4.20, trang 155:

```
function ONLINE-DFS-AGENT(s') returns an action
  inputs: s', a percept that identifies the current state
  static: result, a table, indexed by action and state, initially empty
          unexplored, a table that lists, for each visited state, the actions not yet tried
          unbacktracked, a table that lists, for each visited state, the backtracks not yet tried
          s, a, the previous state and action, initially null
  if GOAL-TEST(s') then return stop
  if s' is a new state then unexplored[s'] ← ACTIONS(s')
  if s is not null then do
      result[a, s] ← s'
      add s to the front of unbacktracked[s']
  if unexplored[s'] is empty then
      if unbacktracked[s'] is empty then return stop
      else a ← an action b such that result[b, s'] = POP(unbacktracked[s'])
  else a ← POP(unexplored[s'])
  s ← s'
  return a
```

The agent stores its map in a table `result[a, s]` that records the state resulting from executing action `a` in state `s`. Whenever an action from the current state has not been explored the agent tries that action; the difficulty comes when the agent has tried all the actions in a state. In offline depth-first search the state is simply dropped from the queue; in an online search the agent has to **backtrack physically** — going back to the state from which it entered the current state most recently, achieved by keeping a table that lists, for each state, the predecessor states to which the agent has not yet backtracked. If the agent has run out of states to which it can backtrack, its search is complete (trang 155).

The book recommends tracing `ONLINE-DFS-AGENT` on the maze of Figure 4.18; it is fairly easy to see that in the worst case the agent will end up traversing every link in the state space exactly **twice**. For exploration this is optimal; for finding a goal, on the other hand, the competitive ratio could be arbitrarily bad if the agent goes off on a long excursion when there is a goal right next to the initial state. An online variant of iterative deepening solves this problem: for an environment that is a uniform tree, the competitive ratio of such an agent is a small constant. Because of its method of backtracking, `ONLINE-DFS-AGENT` works only in state spaces where the actions are **reversible**; there are slightly more complex algorithms that work in general state spaces, but no such algorithm has a bounded competitive ratio (trang 155–156).

#### 4.5.3 Online local search (trang 155–157)

Like depth-first search, hill-climbing search has the property of locality in its node expansions; in fact, because it keeps just one current state in memory, hill-climbing search is **already an online search algorithm**. Unfortunately it is not very useful in its simplest form because it leaves the agent sitting at local maxima with nowhere to go, and **random restarts cannot be used** because the agent cannot transport itself to a new state (trang 156).

Instead of random restarts one might use a **RANDOM WALK**: select at random one of the available actions from the current state, with preference possibly given to actions not yet tried. It is easy to prove that a random walk will eventually find a goal or complete its exploration provided the space is finite, but the process can be very slow. Figure 4.21 (trang 157) shows an environment in which a random walk will take exponentially many steps to find the goal because at each step backward progress is twice as likely as forward progress; the example is contrived, but many real-world state spaces have topologies that cause these kinds of traps. A footnote adds that the infinite case is much trickier: random walks are complete on infinite one-dimensional and two-dimensional grids but **not** on three-dimensional grids, where the probability that the walk ever returns to the starting point is only about **0.3405** (Hughes, 1995) (trang 156).

Augmenting hill climbing with **memory** rather than randomness turns out to be more effective: store a "current best estimate" `H(s)` of the cost to reach the goal from each state that has been visited. `H(s)` starts out being just the heuristic estimate `h(s)` and is updated as the agent gains experience. Figure 4.22 (trang 158) shows a simple example in a one-dimensional state space: in (a) the agent seems stuck in a flat local minimum at the shaded state; rather than staying where it is, the agent should follow what seems to be the best path to the goal based on the current cost estimates for its neighbors. The estimated cost to reach the goal through a neighbor `s'` is the cost to get to `s'` plus the estimated cost to get to a goal from there — that is, `c(s, a, s') + H(s')`. In the example there are two actions with estimated costs `1 + 9` and `1 + 2`, so it seems best to move right. Now it is clear that the cost estimate of 2 for the shaded state was overly optimistic: since the best move cost 1 and led to a state that is at least 2 steps from a goal, the shaded state must be at least 3 steps from a goal, so its `H` should be updated accordingly, as shown in (b). Continuing this process the agent will move back and forth twice more, updating `H` each time and "flattening out" the local minimum until it escapes to the right (trang 156–157).

```
function LRTA*-AGENT(s') returns an action
  inputs: s', a percept that identifies the current state
  static: result, a table, indexed by action and state, initially empty
          H, a table of cost estimates indexed by state, initially empty
          s, a, the previous state and action, initially null
  if GOAL-TEST(s') then return stop
  if s' is a new state (not in H) then H[s'] ← h(s')
  unless s is null
      result[a, s] ← s'
      H[s] ← min over b ∈ ACTIONS(s) of LRTA*-COST(s, b, result[b, s], H)
  a ← an action b in ACTIONS(s') that minimizes LRTA*-COST(s', b, result[b, s'], H)
  s ← s'
  return a

function LRTA*-COST(s, a, s', H) returns a cost estimate
  if s' is undefined then return h(s)
  else return c(s, a, s') + H[s']
```

Figure 4.23, trang 157 — **LRTA\*** (learning real-time A\*). Like `ONLINE-DFS-AGENT` it builds a map of the environment using the `result` table; it updates the cost estimate for the state it has just left and then chooses the "apparently best" move according to its current cost estimates. One important detail: actions that have not yet been tried in a state `s` are always assumed to lead immediately to the goal with the least possible cost, namely `h(s)` — **optimism under uncertainty** — which encourages the agent to explore new, possibly promising paths (trang 157).

An LRTA\* agent is guaranteed to find a goal in any finite, safely explorable environment. Unlike A\*, however, it is **not complete for infinite state spaces** — there are cases where it can be led infinitely astray. It can explore an environment of `n` states in `O(n^2)` steps in the worst case, but often does much better. The LRTA\* agent is just one of a large family of online agents that can be defined by specifying the action selection rule and the update rule in different ways; this family, developed originally for stochastic environments, is discussed in Chapter 21 (trang 157).

#### 4.5.4 Learning in online search (trang 156–158)

The initial ignorance of online search agents provides several opportunities for learning. First, the agents learn a "map" of the environment — more precisely the outcome of each action in each state — simply by recording each of their experiences (the assumption of deterministic environments means one experience is enough for each action). Second, the local search agents acquire more accurate estimates of the value of each state by using local updating rules, as in LRTA\*; Chapter 21 shows that these updates eventually converge to exact values for every state, provided the agent explores the state space in the right way. Once exact values are known, optimal decisions can be taken simply by moving to the highest-valued successor — that is, **pure hill climbing is then an optimal strategy** (trang 157–158).

The book notes that `ONLINE-DFS-AGENT` "is not very bright": after it has seen that the `Up` action goes from `(1,1)` to `(1,2)`, it still has no idea that `Down` goes back to `(1,1)`, or that `Up` also goes from `(2,1)` to `(2,2)`, from `(2,2)` to `(2,3)`, and so on. In general we would like the agent to learn that `Up` increases the `y`-coordinate unless there is a wall in the way and that `Down` reduces it. For this we need two things: first, a formal and explicitly manipulable representation for these kinds of general rules — so far the information has been hidden inside the black box called the successor function (Part III); second, algorithms that can construct suitable general rules from the specific observations made by the agent (Chapter 18) (trang 158).

### 4.6 Summary (trang 158–159)

The book's summary (trang 158–159):

- The chapter examined the application of **heuristics** to reduce search costs, and found that **optimality comes at a stiff price in terms of search cost**, even with good heuristics.
- **Best-first search** is just GRAPH-SEARCH where the minimum-cost unexpanded nodes (according to some measure) are selected for expansion; best-first algorithms typically use a heuristic function `h(n)` that estimates the cost of a solution from `n`.
- **Greedy best-first search** expands nodes with minimal `h(n)`; it is not optimal but is often efficient.
- **A\* search** expands nodes with minimal `f(n) = g(n) + h(n)`. A\* is complete and optimal provided `h(n)` is **admissible** (for TREE-SEARCH) or **consistent** (for GRAPH-SEARCH). **The space complexity of A\* is still prohibitive.**
- The performance of heuristic search algorithms depends on the **quality of the heuristic function**; good heuristics can sometimes be constructed by **relaxing the problem definition**, by **precomputing solution costs for subproblems in a pattern database**, or by **learning from experience** with the problem class.
- **RBFS** and **SMA\*** are robust, optimal search algorithms that use limited amounts of memory; given enough time they can solve problems that A\* cannot solve because it runs out of memory.
- **Local search** methods such as hill climbing operate on **complete-state formulations**, keeping only a small number of nodes in memory. Several stochastic algorithms have been developed, including **simulated annealing**, which returns optimal solutions when given an appropriate **cooling schedule**. Many local search methods can also be used to solve problems in **continuous spaces**.
- A **genetic algorithm** is a stochastic hill-climbing search in which a large **population** of states is maintained; new states are generated by **mutation** and by **crossover**, which combines pairs of states from the population.
- **Exploration problems** arise when the agent has no idea about the states and actions of its environment. For **safely explorable** environments, online search agents can build a map and find a goal if one exists; updating heuristic estimates from experience provides an effective method to escape from local minima.

## Số liệu & dữ kiện (Examples & data)

| Fact | Value | PDF page |
|---|---|---|
| Straight-line distance Arad → Bucharest (`h_SLD(In(Arad))`) | 366 | 124 |
| Greedy: the Sibiu–Fagaras route is longer than the Rimnicu Vilcea–Pitesti route by | 32 km | 125 |
| Greedy worst-case time and space | `O(b^m)` | 126 |
| Bucharest on the fringe with `f = 450` vs Pitesti with `f = 417` | 450 vs 417 | 127 |
| Bucharest through Pitesti | `418 = 418 + 0` | 128 |
| Contours illustrated in Figure 4.4 | `f = 380`, `f = 400`, `f = 420` | 130 |
| Subexponential-growth condition for A\* | `\|h(n) − h*(n)\| ≤ O(log h*(n))` | 130 |
| Average solution cost, random 8-puzzle | about 22 steps | 134 |
| Branching factor of the 8-puzzle | about 3 | 134 |
| States examined by exhaustive search to depth 22 | `3^22 ≈ 3.1 × 10^19` | 134 |
| Reduction from tracking repeated states | about 170,000 | 134 |
| Distinct reachable states of the 8-puzzle | `9!/2 = 181,440` | 134 |
| States of the 15-puzzle | roughly `10^13` | 134 |
| `h1` (misplaced tiles) of the start state in Figure 4.7 | 8 | 135 |
| `h2` (Manhattan distance) of the start state in Figure 4.7 | `3+1+2+2+2+3+3+2 = 18` | 135 |
| True solution cost of the Figure 4.7 instance | 26 steps | 135 |
| Effective branching factor when A\* uses 52 nodes at depth 5 | 1.92 | 135 |
| Random problems in the experiment | 1200 (100 for each even length 2..24) | 135 |
| Efficiency of A\*(`h2`) versus IDS at solution length 14 | 30,000 times | 136 |
| Node reduction with a combined pattern database (15-puzzle) | 1000 times | 139 |
| Node reduction with disjoint pattern databases (15-puzzle) | 10,000 times | 139 |
| Speedup of disjoint databases on the 24-puzzle | roughly a million times | 139 |
| 8-queens: successors per state (complete-state formulation) | `8 × 7 = 56` | 141 |
| 8-queens: `h` of the state in Figure 4.12(a) / of the best successors | 17 / 12 | 141 |
| 8-queens: steps from Figure 4.12(a) to a state with `h = 1` | 5 steps | 142 |
| 8-queens: hill climbing gets stuck / solves (random start) | 86% / 14% | 142 |
| 8-queens: average steps on success / on failure | 4 / 3 | 142 |
| 8-queens: size of the state space | `8^8 ≈ 17 million` | 142 |
| 8-queens: 100 sideways moves raise the success rate | 14% → 94% | 142 |
| 8-queens: average steps with sideways moves (success / failure) | 21 / 64 | 142 |
| Random restart: `p ≈ 0.14` ⇒ expected iterations | about 7 (6 failures and 1 success) | 142 |
| Random restart: expected number of steps (no sideways) | about 22 | 142 |
| Random restart with sideways: iterations / steps | `1/0.94 ≈ 1.06` iterations; about 25 steps | 143 |
| Three million queens by random-restart hill climbing | under a minute | 143 |
| Three-airport problem: dimensions / successors after discretizing `±δ` | 6 dimensions / 12 | 150 |
| Newton-Raphson: size of the Hessian | `n^2` entries | 151 |
| GA: bits needed for an 8-queens state | `8 × log2 8 = 24` bits | 146 |
| GA: fitness of an 8-queens solution (nonattacking pairs) | 28 | 147 |
| GA: fitness values of the four individuals in Figure 4.15 | 24, 23, 20, 11 | 147 |
| GA: chance a crossover point falls mid-digit with 24-bit encoding | 2/3 | 147 |
| Online DFS: worst case traverses each link | exactly twice | 155 |
| Random walk: return probability on a 3-D grid | about 0.3405 | 156 |
| LRTA\*: worst-case steps to explore `n` states | `O(n^2)` | 157 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **"Best-first" does not mean expanding the truly best node** — only the node that *appears* best under the evaluation function, which can be wrong and lead the search astray (trang 124).
- **Greedy best-first search** is not optimal (the Sibiu–Fagaras route is 32 km longer) and not complete (it can go down an infinite path); without repeated-state detection the search **oscillates** between Neamt and Iasi (trang 125–126).
- **A\* using TREE-SEARCH is optimal only if `h` is admissible**; the optimality proof **breaks down** for GRAPH-SEARCH, which can return suboptimal solutions (Exercise 4.4) (trang 128–129).
- **A\* using GRAPH-SEARCH requires `h` to be consistent** (stricter than admissible) for optimality; consistency implies admissibility but not conversely (Exercise 4.7) (trang 129).
- **A\* still grows exponentially** unless the heuristic error grows no faster than `O(log h*)`; for practical heuristics the error is at least proportional to path cost, so exponential growth eventually overtakes any computer (trang 130).
- **A\* runs out of space before it runs out of time** — the main reason it is impractical for many large-scale problems (trang 130).
- **IDA\*** suffers from the same difficulties with real-valued costs as the iterative version of uniform-cost search (trang 130).
- **IDA\* and RBFS** cannot check for repeated states other than those on the current path, so they may explore the same state many times and suffer exponential blow-up on graphs (trang 132).
- **RBFS** changes its mind repeatedly (Figure 4.6), causing node regeneration; space is linear but time is hard to characterize (trang 132).
- **SMA\*** can **thrash**; memory limitations can make a problem intractable in time, and the only way out is to drop the optimality requirement (trang 133).
- **Pattern-database heuristics cannot simply be added** unless the databases are **disjoint**, and the counting must include only moves involving that subproblem (trang 139).
- **Disjoint pattern databases do not apply to Rubik's cube**, where one move affects 8 or 9 of the 26 cubies (trang 139).
- **Hill climbing is incomplete**; random restart is complete only **with probability approaching 1**; NP-hard problems typically have an exponential number of local maxima (trang 142–143).
- **Unlimited sideways moves** cause an infinite loop on a flat local maximum that is not a shoulder (trang 142).
- **Simulated annealing** finds a global optimum with probability approaching 1 only if the schedule lowers `T` slowly enough (trang 145).
- **Genetic algorithms**: crossover conveys no advantage if the genetic code positions are randomly permuted, and success depends on careful engineering of the representation and on schemas matching meaningful components (trang 148). The book's Notes also record that most comparisons found GAs **slower to converge** than other approaches, especially stochastic hill climbing (trang 162).
- **Local search in continuous spaces** suffers from local maxima, ridges and plateaux; `α` too small needs too many steps, `α` too large can overshoot (trang 151).
- **Newton-Raphson** becomes expensive in high-dimensional spaces because the Hessian has `n^2` entries (trang 151).
- **Online search**: **no algorithm** can avoid dead ends in all state spaces (adversary argument), and no bounded competitive ratio can be guaranteed even in safely explorable environments if there are paths of unbounded cost (trang 153–155).
- **ONLINE-DFS-AGENT** works only where actions are reversible (trang 155–156).
- **Random walk** is complete on infinite 1-D and 2-D grids but **not** on 3-D grids (trang 156).
- **LRTA\*** is **not complete** for infinite state spaces (trang 157).
- **OCR errors corrected**: "A1" → "AI"; "arid"/"aild" → "and"; "f~nction" → "function"; "solutioins" → "solutions"; "Tlie" → "The"; "w11"/"wrll" → "will"; "Itbe"/"Ithe" → "the"; "lo1'" → `10^11`; "loz5" → `10^25`; "~SLD"/"~sLD"/"hsLD"/"hsto" → `h_SLD`; "K search" → "A\* search"; "becixuse" → "because"; "$#$,·" → "A\*"; "hto" → `h2`; "ha" → `h2`; "hl" → `h1`; "~b*/" → `b*`; "A'"/"MA'"/"SMA'" → `MA*`/`SMA*`; "1i0.94" → `1/0.94`; "eAEIT" → `e^{ΔE/T}`; "&queens"/"%queens" → 8-queens; "rhe"/"rthe" → "the"; "~xt" → "next"; "MA'" → `MA*`.

## Nguồn gốc (Provenance)

- **Source file**: `knowledge_base/raw/book/chapters/04_informed_search.md` (AIMA 2nd edition, PDF pages 123–165 / book pages 94–136).
- **Scope read**: all 1937 lines of the raw file, from `## [trang 123]` to `## [trang 165]`, including all Notes and Exercises 4.1–4.18.
- **Figures/tables reproduced**: Figure 4.1 (`h_SLD`), Figure 4.3 (A\* stages), Figure 4.5 (RBFS), Figure 4.8 (search cost and `b*`), Figure 4.11 (`HILL-CLIMBING`), Figure 4.14 (`SIMULATED-ANNEALING`), Figure 4.17 (`GENETIC-ALGORITHM` + `REPRODUCE`), Figure 4.20 (`ONLINE-DFS-AGENT`), Figure 4.23 (`LRTA*-AGENT` + `LRTA*-COST`); descriptions of Figures 4.2 (greedy), 4.4 (contours), 4.6 (RBFS), 4.7 (8-puzzle), 4.9 (subproblem), 4.10 (landscape), 4.12 (8-queens), 4.13 (ridges), 4.15 (GA), 4.16 (crossover), 4.18 (maze), 4.19 (dead ends and adversary), 4.21 (random-walk trap), 4.22 (five LRTA\* iterations).
- **Symbols preserved**: `f(n) = g(n) + h(n)`, `f(n) = h(n)`, `h(n)`, `h*(n)`, `g(n)`, `c(n, a, n')`, `h(n) ≤ c(n, a, n') + h(n')`, `|h(n) − h*(n)| ≤ O(log h*(n))`, `N + 1 = 1 + b* + (b*)^2 + … + (b*)^d`, `h(n) = max{h1(n), …, hm(n)}`, `h(n) = c1x1(n) + c2x2(n)`, `e^{ΔE/T}`, `x ← x + α∇f(x)`, `x ← x − H_f^{-1}(x)∇f(x)`, `H_ij = ∂²f/∂x_i∂x_j`, `8 × log2 8 = 24`, `1/p`, `(1 − p)/p`, `c(s, a, s') + H(s')`, `O(b^m)`, `O(b^{d/2})`, `O(n^2)`.
- **Table with incomplete OCR**: Figure 4.8 — the extraction scrambles the row/column placement of the values; the table above is a reconstruction from the reading order of the seven rows `d = 2,4,6,8,10,12,14` and the three algorithm groups (IDS, A\*(h1), A\*(h2)). The IDS `b*` at `d = 6` is OCR'd as "2.73" and may be 2.73 or 2.83 — flagged as **uncertain**; the IDS entry for `d = 14` is blank because the original shows "—".
- **Unclear / missing data**: the full Newton formula `x ← x − g(x)/g'(x)` is not rendered in the extraction (trang 151) and is flagged in place; the gradient expression `∇f` for the three-airport objective is likewise lost (trang 150).

## Chủ đề liên quan (Related)

- [03_solving_problems_by_searching.md](03_solving_problems_by_searching.md) — TREE-SEARCH/GRAPH-SEARCH, `b`/`d`/`m`/`ℓ`, uninformed search, repeated states, belief states.
- [05_constraint_satisfaction.md](05_constraint_satisfaction.md) — min-conflicts is local search for CSPs; n-queens; hill climbing reappears there.
- Chapter 6, "Adversarial Search" (raw: `06_adversarial_search.md`) — real-time search, game playing.
- Chapter 12, "Planning in the Real World" (raw: `12_planning_real_world.md`) — contingency planning, online execution.
- Chapter 17, "Making Complex Decisions" (raw: `17_making_complex_decisions.md`) — tradeoffs between computation and action cost; metalevel ideas.
- Chapter 18, "Learning from Observations" (raw: `18_learning_from_observations.md`) — inductive learning of heuristics from features.
- Chapter 21, "Reinforcement Learning" (raw: `21_reinforcement_learning.md`) — LRTA\* as a special case of reinforcement learning; convergence of local updates.
- Shared contributions: [glossary](../_contrib/glossary_g2.md), [facts](../_contrib/facts_g2.md), [coverage](../_contrib/coverage_g2.md).
