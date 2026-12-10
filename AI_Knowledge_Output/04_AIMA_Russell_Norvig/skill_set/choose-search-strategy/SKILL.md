---
name: choose-search-strategy
description: Pick the correct search algorithm from AIMA Chapters 3–4 for a described problem (state space, step costs, optimality requirement, memory limit, available heuristic), justify the choice with the book's four criteria, and list the required warnings. Use when someone must decide between BFS, uniform-cost, DFS, depth-limited, iterative deepening, bidirectional, greedy best-first, A*, IDA*, RBFS, SMA*, or a local/online search method before implementing it.
---

# Mục tiêu (Objective)

Turn a natural-language description of a search problem into a **defended choice of algorithm** from AIMA 2nd edition Chapters 3–4, together with the complexity, the completeness/optimality conditions, the memory consequence, and the implementation caveats that the book attaches to that algorithm. The output is a short strategy memo — not code — that a developer can implement without further guessing.

The skill must never invent algorithms or complexities: every claim it emits is traceable to Chapter 3 or Chapter 4 of the source (see [03_solving_problems_by_searching.md](../../knowledge_base/topics/03_solving_problems_by_searching.md) and [04_informed_search.md](../../knowledge_base/topics/04_informed_search.md)).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when**

- The problem is already formulated (initial state, successor function, goal test, path cost) but the algorithm is not yet chosen.
- Someone asks "which search should I use", "why is A\* running out of memory", "is greedy good enough here", "BFS or iterative deepening".
- A design review needs the completeness/optimality/space argument for a chosen strategy.
- A heuristic exists (or could exist) and the question is whether it can be trusted for optimality.
- The environment is unknown or the agent must act before planning (online search decision).

**Do NOT use when**

- The problem has not been formulated yet — first produce the four components (initial state, successor function, goal test, path cost); otherwise the choice is meaningless (AIMA: problem formulation precedes search).
- The problem is a constraint satisfaction problem with a standard variable/domain/constraint structure — use the CSP skill instead ([implement-csp-solver](../implement-csp-solver/SKILL.md)); CSPs have their own generic heuristics and propagation techniques.
- The problem has an adversary (games) — that is adversarial search, not covered here.
- The path cost is irrelevant and only the final state matters — jump directly to the local-search branch of this skill, do not evaluate path-based algorithms.
- The state space is continuous and differentiable — that is the gradient/Newton-Raphson territory of Section 4.4, not a graph search.

# Đầu vào cần có (Required inputs)

Collect explicitly; if an input is missing say so and state which branch becomes undecidable.

1. **State space shape**: tree or graph (can the same state be reached by several paths? are actions reversible?). AIMA: route finding and sliding-block puzzles are graphs with reversible actions.
2. **Branching factor `b`** — maximum number of successors of any node; and whether it is finite.
3. **Solution depth `d`** if known, or at least whether it is known/bounded; **maximum depth `m`** of the state space; the **diameter** if available (Romania's is 9).
4. **Step costs**: all equal (unit), nonnegative but varying, or possibly zero/negative. The book assumes nonnegative step costs and requires a positive lower bound `ε` for uniform-cost optimality.
5. **Optimality requirement**: is the cheapest solution mandatory, or is any solution acceptable? Is a bounded suboptimality acceptable?
6. **Memory budget**: number of nodes storable (this is the single most common deciding factor — A\* and BFS keep everything).
7. **Heuristic availability**: is there an admissible `h(n)`? Is it consistent? Is `h(n) = 0` at goal nodes? How expensive is it to compute? Are several heuristics available (then take the max)?
8. **Goal knowledge**: single explicit goal state, several explicit goal states, or only an implicit goal test (e.g. "checkmate")? Bidirectional search needs computable predecessors `Pred(x)`.
9. **Environment knowledge**: fully known and offline, or unknown so the agent must act (online)?
10. **Time budget / real-time constraint**: must the agent act after a fixed amount of search?

# Quy trình từng bước (Step-by-step procedure)

1. **Check that the four problem components exist.** Initial state, successor function, goal test, path cost. If any is missing, stop and formulate it; do not choose an algorithm for an unformulated problem.
2. **Classify the problem type.** Answer in order, taking the first match:
   1. Is the path irrelevant (only the final configuration matters) or is it a pure optimisation problem with an objective function? → **local search** branch (step 6).
   2. Is the environment unknown so the agent must act to discover it? → **online search** branch (step 7).
   3. Otherwise → **systematic search** branch (steps 3–5).
3. **Decide optimality.** If any solution is acceptable and the heuristic is good, consider **GREEDY-BEST-FIRST-SEARCH** (`f(n) = h(n)`) — but only with repeated-state detection, because otherwise it can oscillate between a dead end and its predecessor (`Neamt`/`Iasi` in the book). If the cheapest solution is required, continue.
4. **Match the cost structure to a strategy**, using the book's own conditions:
   - All step costs identical and `d` small enough for memory → **BREADTH-FIRST-SEARCH** (`O(b^{d+1})` time and space).
   - All step costs identical, `d` unknown, memory tight → **ITERATIVE-DEEPENING-SEARCH** (`O(b^d)` time and space; preferred uninformed method when the space is large and the depth unknown).
   - Costs nonnegative and varying, no useful heuristic → **UNIFORM-COST-SEARCH** (`O(b^{1+⌊C*/ε⌋})`, complete and optimal provided every step cost is `≥ ε > 0`).
   - Costs varying and an admissible heuristic exists → **A\* SEARCH** (`f = g + h`); optimal with TREE-SEARCH if `h` admissible, and with GRAPH-SEARCH if `h` consistent.
   - Memory cannot hold the fringe but time is available → **IDA\*** (cutoff on `f`-cost; practical for unit step costs, awkward with real-valued costs), **RBFS** (linear space, optimal with admissible `h`, high node regeneration), or **SMA\*** (uses all memory; complete if `d` fits in memory; optimal if an optimal solution is reachable; can thrash).
   - A single goal state, reversible actions, and `Pred(x)` computable → consider **BIDIRECTIONAL SEARCH** (`O(b^{d/2})` time and space; complete and optimal only if both directions are breadth-first).
   - Any solution is enough, the space may be infinite, and memory is nearly zero → **DEPTH-FIRST-SEARCH**, or **DEPTH-LIMITED-SEARCH** with `ℓ` set from problem knowledge (Romania: `ℓ = 9` from the diameter), accepting that DFS is neither complete nor optimal.
5. **Stress-test the choice against the failure modes.** Write down explicitly: (a) does the strategy need `h` admissible, consistent, or neither; (b) does it keep all generated nodes in memory; (c) is the state space a graph, and if so does the algorithm with a closed list stay optimal (only uniform-cost and constant-cost breadth-first are safe out of the box); (d) can `h` mislead it into a dead end; (e) does it require step costs `≥ ε`.
6. **Local-search branch.** Choose among: **HILL-CLIMBING** (steepest ascent; may add sideways moves with a limit; expected to get stuck often — 86% on random 8-queens), **random-restart hill climbing** (complete with probability approaching 1; ~7 restarts when `p ≈ 0.14`), **SIMULATED-ANNEALING** (accepts a worse move with probability `e^{ΔE/T}`; global optimum with probability → 1 for a slow enough cooling schedule), **LOCAL BEAM SEARCH** with `k` states (or stochastic beam search for diversity), **GENETIC-ALGORITHM** (population, fitness, crossover, mutation; needs careful representation engineering). State that the answer is a state, not a path.
7. **Online-search branch.** If actions are reversible and the space must be explored, use **ONLINE-DFS-AGENT** (traverses every link at most twice — optimal for exploration). If an admissible heuristic is available and the environment is finite and safely explorable, use **LRTA\*** (guaranteed to find a goal; `O(n^2)` worst case; optimism under uncertainty). If nothing better is available, a **random walk** is complete on a finite space but can be exponentially slow. State that no algorithm has a bounded competitive ratio in general.
8. **Improve the heuristic before accepting an expensive search.** If A\* is chosen and memory is the bottleneck, first try to strengthen `h`: take `h(n) = max{h1(n), …, hm(n)}` of available admissible heuristics (domination ⇒ never more nodes), derive a heuristic from a **relaxed problem**, or use **pattern databases** (disjoint ones, whose costs may be summed when counted per subproblem). Only after that, fall back to a memory-bounded algorithm.
9. **Write the strategy memo.** Include: chosen algorithm, one-line justification per decision, the four-criteria verdict (complete / optimal / time / space) with the exact bounds, the required preconditions (`h` admissible or consistent, step costs `≥ ε`, `b` finite, memory ≥ `d` nodes, actions reversible, `Pred(x)` computable), the fallback if a precondition fails, and the single most likely failure mode with its mitigation.

# Quy tắc & ràng buộc (Rules & constraints)

- **Only algorithms from Chapters 3–4.** `TREE-SEARCH`, `GRAPH-SEARCH`, `SIMPLE-PROBLEM-SOLVING-AGENT`, breadth-first, uniform-cost, depth-first, depth-limited, iterative deepening, bidirectional, greedy best-first, A\*, IDA\*, RBFS, MA\*/SMA\*, hill climbing, simulated annealing, local beam search, genetic algorithm, `ONLINE-DFS-AGENT`, LRTA\*. Anything else must be labelled a compiler note outside the source.
- **Never quote a complexity the book does not give.** Allowed bounds: `O(b^{d+1})`, `O(b^{1+⌊C*/ε⌋})`, `O(b^m)`, `O(b^ℓ)`, `O(b^d)`, `O(b^{d/2})`, `O(n^2)` (LRTA\* steps), and the linear-space claims for DFS (`bm + 1` nodes, `O(m)` for the backtracking variant), RBFS (linear in the depth of the deepest optimal solution), SMA\* (all memory).
- **Preserve the notation**: `b`, `d`, `m`, `ℓ`, `C*`, `ε`, `g(n)`, `h(n)`, `h*(n)`, `f(n) = g(n) + h(n)`, `c(n, a, n')`, `h(n) ≤ c(n, a, n') + h(n')`, `|h(n) − h*(n)| ≤ O(log h*(n))`.
- **Optimality is conditional, never unconditional.** State the condition: `h` admissible (A\* + TREE-SEARCH), `h` consistent (A\* + GRAPH-SEARCH), step costs `≥ ε` (uniform-cost), step costs identical (BFS/IDS), both directions breadth-first (bidirectional), `d` within memory and an optimal solution reachable (SMA\*).
- **Memory outranks time as a practical constraint** for breadth-first search and A\*, both of which keep every generated node. Say so explicitly whenever either is chosen.
- **Graph search changes optimality.** If the state space is a graph, mention the closed list and the fact that only uniform-cost search and constant-step-cost breadth-first search remain optimal with the book's discarding rule; iterative deepening graph search would have to revise depths and path costs of descendants.
- **Greedy needs repeated-state detection.** Without it the book's Iasi → Fagaras example oscillates forever.
- **Every recommendation must carry its most likely failure mode** and the mitigation, drawn from the book: A\* running out of space, SMA\* thrashing, IDA\* real-valued cost overhead, greedy false starts, DFS infinite paths, bidirectional predecessor computation, online search dead ends, local search local maxima.
- **Do not silently relax optimality.** If a suboptimal method is recommended, say that the optimality requirement is being dropped and why (e.g. `|h − h*|` growing proportionally to path cost makes the goal contour exponential).

# Ví dụ (input → output)

**Input (a typical request)**

> "Route planner over a 20-city road map. Roads are two-way and we have distances in km. I need the shortest route; a map of straight-line distances to the destination is available. The machine has about 10 million nodes of memory and the search must finish fast."

**Output (strategy memo, condensed)**

1. Four components present: initial state `In(Arad)`, successor function over roads, goal test `In(Bucharest)`, path cost = km (nonnegative, varies).
2. Classification: path matters, environment known → systematic search.
3. Optimality required → skip greedy.
4. Step costs are nonnegative and vary → **A\* SEARCH** with `f(n) = g(n) + h(n)`, `h = h_SLD` (straight-line distance to Bucharest; `h_SLD(In(Arad)) = 366`).
5. Preconditions: `h_SLD` is **admissible** (a straight line cannot overestimate a road distance) and **consistent** (`h(n) ≤ c(n, a, n') + h(n')` follows from the triangle inequality), so A\* with GRAPH-SEARCH is optimal. State space is a graph with reversible actions ⇒ keep a closed list.
6. Four criteria: complete (finite `b`, `h` admissible), optimal, time `O(b^d)` in the contour sense but exponential in general, space dominated by the fringe (`b = 3`-ish here, `d ≤ 9` by the diameter of the map ⇒ affordable).
7. Failure mode: A\* keeps every generated node; with `d = 12` and `b = 10` the book's own table would need 10 petabytes. Mitigation if the map grows: strengthen `h` first (max of admissible heuristics, pattern databases are not applicable here), then switch to **SMA\*** (all memory, optimal if a solution is reachable) or **RBFS** (linear space).
8. Do not use: breadth-first (also keeps everything and ignores the distances), greedy (would return the route that is 32 km longer), depth-first (not optimal), bidirectional (predecessors are computable here since roads are two-way, but memory `O(b^{d/2})` is not the binding constraint).

**Second input**

> "8-puzzle solver. Step cost is 1 per move. Only 64 MB of RAM. Manhattan distance is available as a heuristic. Must be optimal."

**Output (condensed)**

Unit step costs + strict memory limit + admissible heuristic + optimality required → **IDA\*** with the `f`-cost cutoff (`f = g + h`, cutoff = smallest `f` that exceeded the previous limit), using Manhattan distance (`h2`, admissible; `h2 = 18` for the book's start state, whose true solution is 26). Complete and optimal with admissible `h`, space linear in the depth of the deepest optimal solution. Do **not** choose A\* (it keeps all generated nodes; the caveat is that it runs out of space before time) and do **not** choose plain iterative deepening (it ignores the heuristic; A\*(`h2`) is 30,000 times more efficient at solution length 14). Watch out: IDA\* suffers with real-valued costs, which is not an issue here because all costs are 1, and it cannot detect repeated states off the current path.

**Third input**

> "We must place 1,000,000 queens on a 1,000,000 × 1,000,000 board, no two attacking. Any valid board is fine; we need it in seconds."

**Output (condensed)**

Path is irrelevant and it is a complete-state problem → local search. Use **MIN-CONFLICTS** (see the CSP skill): the book reports it solves the million-queens problem in an average of **50 steps** after the initial assignment, with runtime roughly independent of problem size. Do not use A\* or IDS — the state space is hopeless for systematic search. Expected outcome: a valid board, not an optimal one; no path.

# Lỗi thường gặp & cách xử lý (Common errors)

| Error | Why it is wrong | Fix |
|---|---|---|
| Choosing breadth-first because "it is complete" | Its space complexity equals its time complexity, `O(b^{d+1})`; at depth 12 with `b = 10` it needs 10 petabytes | If the depth is unknown and memory is tight, use iterative deepening (`O(b^d)` space) |
| Claiming A\* is optimal without conditions | Only optimal with admissible `h` (TREE-SEARCH) or consistent `h` (GRAPH-SEARCH); GRAPH-SEARCH can discard the optimal path to a repeated state | State the condition; if `h` may be inconsistent, either keep the cheaper path explicitly or use the consistent version |
| Using A\* on a huge graph and ignoring memory | A\* keeps all generated nodes and usually runs out of space before time | Strengthen `h` (max of heuristics, relaxed problem, pattern DBs) or use RBFS/SMA\*/IDA\* |
| Forgetting the positive lower bound on step costs | Uniform-cost search loops forever on a zero-cost action back to the same state | Require every step cost `≥ ε > 0`; if zero-cost actions exist, remove them or preprocess |
| Using greedy search with no repeated-state check | It oscillates between a dead end and its predecessor (Neamt ↔ Iasi) | Add a closed list, and accept that greedy is still not optimal and not complete |
| Thinking the shallowest goal is the cheapest | Breadth-first is optimal only when path cost is nondecreasing in depth | Use uniform-cost search when step costs differ |
| Forgetting that DFS is neither complete nor optimal | An unbounded subtree with no solution never terminates; it may return a deeper goal | Use depth-limited with `ℓ` from problem knowledge (e.g. the diameter), or iterative deepening |
| Choosing bidirectional without checking predecessors | It requires `Pred(x)` to be efficiently computable; the implicit-goal case (checkmate) has no efficient general method | Verify reversibility or an explicit goal set; otherwise drop bidirectional |
| Believing graph search fixes everything | With a closed list, iterative deepening graph search can follow a suboptimal path and must revise descendants' depths and costs | Restrict closed-list optimality claims to uniform-cost and constant-cost BFS |
| Applying local search to a problem whose path matters | Local search returns a state, not a path | Use a path-based algorithm, or reformulate so the path is irrelevant |
| Using random restart in an online setting | The agent cannot transport itself to a new random state | Use random walk or LRTA\*; random restarts are offline only |
| Claiming a bounded competitive ratio for online search | No algorithm can avoid dead ends in all state spaces, and no bounded ratio is possible even in safely explorable spaces with unbounded-cost paths | Report the ratio as unbounded and describe performance in terms of state-space size |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] The four problem components are restated, and `b`, `d`, `m`/`ℓ`, step-cost character, optimality requirement, memory budget and heuristic status are all named or explicitly marked unknown.
- [ ] Exactly one algorithm is recommended (plus at most one named fallback), and every recommendation traces to Chapter 3 or 4.
- [ ] The four-criteria verdict is present with the book's exact bounds, and each "Yes" for complete/optimal carries its condition.
- [ ] The memory consequence is stated in nodes or bytes for the chosen algorithm, and the practical ranking "memory is the binding constraint for BFS and A\*" is acknowledged.
- [ ] The graph-versus-tree status is handled: closed list mentioned, and the optimality caveat for graph search stated if applicable.
- [ ] The single most likely failure mode is named with a concrete mitigation.
- [ ] No algorithm, complexity, or constant appears that is not in Chapters 3–4; any outside remark is explicitly labelled as a compiler note.
- [ ] The notation (`g`, `h`, `f`, `b`, `d`, `m`, `ℓ`, `C*`, `ε`) is unchanged from the book.
- [ ] If optimality is being dropped, that is stated as a deliberate tradeoff with the reason.

# Tham chiếu knowledge base (KB references)

- [03_solving_problems_by_searching.md](../../knowledge_base/topics/03_solving_problems_by_searching.md) — problem formulation, TREE-SEARCH/GRAPH-SEARCH, the b/d/m/ℓ comparison table (Figure 3.17), repeated states, belief states.
- [04_informed_search.md](../../knowledge_base/topics/04_informed_search.md) — best-first search, greedy, A\*, admissibility/consistency, IDA\*/RBFS/SMA\*, effective branching factor, domination, relaxed problems, pattern databases, local search, online search.
- [05_constraint_satisfaction.md](../../knowledge_base/topics/05_constraint_satisfaction.md) — CSP-specific methods, min-conflicts, structure-based decomposition.
- [../implement-csp-solver/SKILL.md](../implement-csp-solver/SKILL.md) — the companion skill for problems that should be modelled as CSPs.
- [glossary_g2.md](../../knowledge_base/_contrib/glossary_g2.md), [facts_g2.md](../../knowledge_base/_contrib/facts_g2.md), [coverage_g2.md](../../knowledge_base/_contrib/coverage_g2.md) — terminology, numeric constants and page mapping used above.

# Nguồn gốc (Provenance)

- Source: AIMA 2nd edition, Stuart Russell & Peter Norvig, Chapter 3 "Solving Problems by Searching" (PDF pages 88–122 / book 59–93) and Chapter 4 "Informed Search and Exploration" (PDF pages 123–165 / book 94–136).
- Compiled from the full raw extractions `knowledge_base/raw/book/chapters/03_solving_problems_by_searching.md` and `04_informed_search.md`; every numeric claim (32 km, 366, 86%, 14%→94%, 30,000×, 1000×, 10,000×, million-queens in 50 steps, 10 petabytes, 118 kilobytes) is taken from those files at the page noted in the topic documents.
- The decision tree in "Step-by-step procedure" is a compiler's ordering of the book's own conditions (admissibility, consistency, `ε`, memory, reversibility); it adds no algorithm and no complexity beyond the source.

# Phụ lục: bảng quyết định nhanh (Appendix: quick decision table)

| Situation (from the book's conditions) | Recommended | Why | Mandatory warning |
|---|---|---|---|
| Unit step costs, small `d`, memory available | `BREADTH-FIRST-SEARCH` | Complete, optimal for unit costs, `O(b^{d+1})` | Space = time; at `d = 12`, `b = 10` it needs 10 petabytes |
| Unit step costs, `d` unknown, memory tight | `ITERATIVE-DEEPENING-SEARCH` | `O(b^d)` time and space, complete, optimal for unit costs | Regenerates upper levels (`N(IDS)`), and graph search needs path-cost revision |
| Nonnegative varying costs, no heuristic | `UNIFORM-COST-SEARCH` | Optimal if every step cost `≥ ε > 0` | `O(b^{1+⌊C*/ε⌋})` can far exceed `b^d`; loops on zero-cost cycles |
| Nonnegative varying costs, admissible heuristic | `A*-SEARCH` | Complete and optimal; optimally efficient in its class | Keeps all nodes; exponential unless `\|h − h*\| ≤ O(log h*)` |
| Admissible heuristic, memory cannot hold the fringe | `IDA*` / `RBFS` / `SMA*` | Optimal with limited memory | IDA\*: real-valued costs; RBFS: regeneration; SMA\*: thrashing |
| Any solution, single goal, reversible actions, computable `Pred` | `BIDIRECTIONAL SEARCH` | `O(b^{d/2})` time and space | Needs `Pred(x)`; both directions must be breadth-first for optimality |
| Any solution, infinite or huge space, minimal memory | `DEPTH-FIRST-SEARCH` / `DEPTH-LIMITED-SEARCH` | `bm + 1` nodes (`O(m)` for backtracking) | Not complete, not optimal |
| Speed over optimality, good heuristic | `GREEDY-BEST-FIRST-SEARCH` | Often very fast, `O(b^m)` worst case | Not optimal (32 km longer route), not complete; must detect repeated states |
| Path irrelevant, complete-state formulation | Hill climbing / simulated annealing / local beam / GA | Constant memory, works in huge or continuous spaces | Returns a state, not a path; local maxima, plateaus, ridges |
| Environment unknown, agent must act | `ONLINE-DFS-AGENT`, `LRTA*` | Interleaves computation and action | Dead ends unavoidable in general; no bounded competitive ratio |
