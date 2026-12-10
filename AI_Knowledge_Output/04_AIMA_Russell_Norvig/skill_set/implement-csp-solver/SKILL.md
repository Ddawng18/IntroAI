---
name: implement-csp-solver
description: Model a real problem as a constraint satisfaction problem (variables, domains, constraints), then choose and implement the right solving technique from AIMA Chapter 5 — backtracking, MRV/degree/least-constraining-value ordering, forward checking, AC-3/MAC, AllDiff and bounds propagation, conflict-directed backjumping, min-conflicts local search, or structure-based decomposition (tree algorithm, cutset conditioning, tree decomposition) — and evaluate the result. Use when a problem is naturally described by variables with allowed value combinations, or when a search over assignments must be made efficient.
---

# Mục tiêu (Objective)

Produce a **working CSP formulation plus a justified solving technique and an evaluation of the outcome**. The skill takes a problem statement, derives the standard CSP triple (variables, domains, constraints), decides satisfaction versus optimisation, inspects the constraint graph for exploitable structure, selects the cheapest technique that the structure allows, and specifies how success will be measured — using only the techniques and numbers in AIMA 2nd edition Chapter 5.

Output is a formulation table, a technique decision with its justification, an algorithm-level implementation plan (which book algorithm, which hooks, which propagation level), and an evaluation plan.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when**

- The problem is naturally stated as "assign a value from a set to each of several things, subject to rules about combinations of values" — timetabling, map colouring, n-queens, cryptarithmetic, scheduling, resource allocation, configuration, puzzle solving.
- A previous search formulation blew up: the naive CSP search tree has `n! · d^n` leaves even though there are only `d^n` complete assignments, so CSP-specific methods are needed.
- Constraints must be *repaired* incrementally (a schedule changes because of bad weather) — local search is then the natural method.
- A solver already exists but is too slow, and the question is whether propagation (forward checking vs AC-3 vs MAC) or decomposition (trees, cutsets, tree decomposition) buys enough.
- The problem has a special constraint shape — `AllDiff`, resource/atmost, or numeric bounds — where a special-purpose consistency procedure beats generic arc consistency.

**Do NOT use when**

- The solution is a **sequence of actions** whose cost matters — that is a path search problem; use [choose-search-strategy](../choose-search-strategy/SKILL.md) instead. CSPs deliberately discard the path (commutativity).
- The environment is unknown and the agent must discover constraints by acting — that is online search/exploration.
- Constraints are probabilistic or preferences must be optimised with utilities — plain CSP satisfaction is not enough; Chapter 5 explicitly does not treat preference CSPs further (they are optimised by path-based or local methods outside this skill's scope).
- The "constraint" cannot be checked locally but only by running a simulation with no structure — there is no generic propagation to exploit.
- The problem is a two-player game — use adversarial search.

# Đầu vào cần có (Required inputs)

1. **Entities to be decided** — the candidate variables. For map colouring: `WA, NT, Q, NSW, V, SA, T` (7 variables, a formality: 7 regions).
2. **Value sets** — the domain of each variable, with maximum domain size `d`; whether the domain is finite, infinite (integers/strings), or continuous.
3. **Rules** — every constraint, classified as unary, binary, or higher-order; each with the precise allowable combinations (or an inequality/expression the algorithm can evaluate, such as `WA ≠ NT`).
4. **Goal type** — satisfaction (any complete consistent assignment), all solutions, or optimisation with an objective function (preference constraints encoded as costs).
5. **Whether the problem changes online** — will the solver be re-run from scratch or repair an existing assignment?
6. **Scale** — number of variables `n`, maximum domain size `d`, density of the constraint graph, and the number of solutions expected (dense or sparse).
7. **Resource limits** — time budget, memory, and the acceptable number of consistency checks; whether an approximate answer is acceptable.
8. **Structural information** — is the constraint graph connected? Does it have a small cutset? Is it (nearly) a tree? What is the largest clique/subproblem size?

If any of 1–4 is missing, stop: the CSP cannot be formulated. If 6–8 are missing, proceed but state that the technique choice is provisional and must be revisited after measurement.

# Quy trình từng bước (Step-by-step procedure)

1. **Name the variables.** One variable per decision. Prefer the formulation with the smaller state space: the book's 8-queens example drops from `64 · 63 · … · 57 ≈ 1.8 × 10^14` sequences (a queen may go in any square) to **2,057** states (one queen per column, leftmost first, no attacks). Record the alternative formulations you rejected and why.
2. **Fix the domains.** Write each `Di` explicitly and nonempty. Record `d`, the maximum domain size, because the naive number of complete assignments is `O(d^n)`.
3. **Write the constraints and classify them.**
   - Unary constraints: eliminate them immediately by preprocessing the domain (remove violating values). The book does this for "South Australians dislike green".
   - Binary constraints: build the constraint graph (nodes = variables, arcs = constraints). Use the inequality form (`SA ≠ NSW`) if the solver can evaluate expressions.
   - Higher-order constraints: either keep them with a special-purpose algorithm (`AllDiff`, `atmost`) or introduce **auxiliary variables** to reduce them to binary constraints — every higher-order finite-domain constraint can be so reduced (Exercise 5.11). Example: `AllDiff(F,T,U,W,R,O)` for `TWO + TWO = FOUR`, plus carry variables `X1, X2, X3`.
   - Preferences: encode as costs on individual assignments (afternoon slot for Prof. X costs 2, morning costs 1) and switch to an optimisation method.
4. **Decide satisfaction vs optimisation vs all-solutions.** This determines the technique family: backtracking and propagation for satisfaction; local search or cost-annotated search for optimisation; and note that ordering heuristics do not matter when enumerating all solutions or when there are no solutions, because every value must be tried anyway.
5. **Inspect the structure of the constraint graph before writing any solver.**
   - Find **connected components**. Independent subproblems should be solved separately: with components of size `c`, the total work is `O(d^c · n/c)` instead of `O(d^n)`. The book's example: a Boolean CSP with `n = 80` split into four `c = 20` subproblems goes from the lifetime of the universe to less than a second.
   - If the graph is a **tree** (any two variables connected by at most one path), use the linear-time algorithm: root the tree and order variables so parents precede children; for `j` from `n` down to 2 apply arc consistency to `(Xi, Xj)` with `Xi` the parent; then for `j` from 1 to `n` assign any value consistent with the parent. Runtime `O(nd^2)`, and **no backtracking is required** because the CSP becomes directionally arc-consistent.
   - If the graph is *nearly* a tree, find a **cycle cutset** `S`; for each consistent assignment to `S`, prune the other domains and solve the remaining tree. Runtime `O(d^c · (n − c)d^2)` for `|S| = c`.
   - If the graph decomposes into small connected subproblems with a tree structure, build a **tree decomposition** satisfying the three requirements (every variable appears somewhere; every constrained pair appears together; a variable appearing in two subproblems appears along the whole connecting path), treat each subproblem as a mega-variable whose domain is its set of solutions, and solve the tree of subproblems. Runtime `O(n d^{w+1})` for tree width `w`.
   - Finding the smallest cycle cutset and the minimum-tree-width decomposition are both **NP-hard**; use heuristics/approximations and record that the result is not guaranteed minimal.
6. **Choose the systematic technique for the remaining general case**, in increasing order of implementation cost, stopping when the measured performance is acceptable:
   1. **BACKTRACKING-SEARCH** with the default static ordering (uninformed; expect it to be weak on large problems).
   2. Add **SELECT-UNASSIGNED-VARIABLE** hooks: **MRV** (minimum remaining values = most constrained variable = fail-first), with the **degree heuristic** as tie-breaker, and **ORDER-DOMAIN-VALUES** with **least-constraining-value**.
   3. Add **forward checking** after every assignment (delete inconsistent values from neighbours' domains; an empty domain triggers immediate backtracking). Pair it with MRV — forward checking is effectively an incremental computation of the information MRV needs.
   4. Add **arc consistency**: run **AC-3** either as preprocessing or after every assignment (**MAC**). AC-3 is `O(n^2d^3)` worst case; AC-4 is `O(n^2d^2)`. Use it when forward checking is not detecting inconsistencies early enough; do not use it when propagation already costs more than the search it saves.
   5. Add special-purpose propagation for the constraint types present: the singleton/`AllDiff` procedure (if `m` variables share fewer than `m` values, fail) and **bounds propagation** for `atmost`/resource constraints (represent domains as `[lower, upper]`, propagate sums).
   6. Add **conflict-directed backjumping** if the search wastes time on irrelevant recent decisions (e.g. recolouring Tasmania when South Australia is the problem). Use `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}`. Note that plain backjumping is redundant when forward checking or MAC is already used, because every branch it prunes is already pruned; conflict-directed backjumping is the version worth implementing. Add **constraint learning** only if the same conflicts recur across branches.
7. **Or choose local search** when the problem is large, dense, has many solutions, or must be repaired online: **MIN-CONFLICTS** with a complete-state formulation — start from a complete assignment (random or greedily minimal-conflict), repeatedly pick a conflicted variable at random and move it to the value minimising `CONFLICTS(var, value, current, csp)`, breaking ties randomly, and stop after `max-steps`. Justify with the book's evidence: roughly independent of problem size on n-queens, an average of **50 steps** for the million-queens problem after the initial assignment, and the Hubble scheduling improvement from three weeks to about 10 minutes. State clearly that this returns a solution or failure after `max-steps` and is not a systematic complete method.
8. **Implement with the book's own algorithms.** Use `RECURSIVE-BACKTRACKING(assignment, csp)` structure (extend the current assignment instead of copying it), `AC-3` with the arc queue, `REMOVE-INCONSISTENT-VALUES`, `MIN-CONFLICTS`. Keep the domain-restoration step correct: when a value is added and then removed on backtracking, every domain deletion performed by forward checking must be undone.
9. **Instrument the run.** Count **consistency checks** (the book's own performance measure in Figure 5.5), and also report wall-clock time, number of backtracks, number of propagation passes, and peak memory. A solution without a check count cannot be compared with the book's table.
10. **Evaluate the result.** Verify (a) the assignment is **complete** — every variable mentioned; (b) it is **consistent** — no constraint violated; (c) if optimisation, the objective value; (d) the measured check count against the expectation for the chosen technique; (e) whether the structural assumption actually held (was the graph really a tree after removing the cutset?).
11. **Record the fallback.** Write down which technique to try next if the measured cost is too high — e.g. backtracking → +MRV → +forward checking → +MAC → cutset/tree decomposition → min-conflicts — so the next iteration is not guesswork.

# Quy tắc & ràng buộc (Rules & constraints)

- **Only the book's techniques.** `BACKTRACKING-SEARCH`, `RECURSIVE-BACKTRACKING`, `SELECT-UNASSIGNED-VARIABLE`, `ORDER-DOMAIN-VALUES`, MRV, degree heuristic, least-constraining-value, forward checking, arc consistency, `AC-3`, `REMOVE-INCONSISTENT-VALUES`, MAC, AC-4 (only as the cited `O(n^2d^2)` variant), k-consistency/node/path consistency, strong k-consistency, `AllDiff` propagation, `atmost`/resource constraints, bounds propagation, backjumping, conflict-directed backjumping, constraint learning, `MIN-CONFLICTS`, `WALKSAT` (mentioned only), the tree algorithm, cycle cutset/cutset conditioning, tree decomposition/tree width.
- **Do not rewrite `BACKTRACKING-SEARCH` into something else.** It takes no domain-specific initial state, successor function or goal test; the only hooks are the two selection functions. Any extra machinery (forward checking, backjumping) must be described as an addition to the propagation/backtrack step, not as a hidden change to the search.
- **Do not add an algorithm's complexity that the book does not state.** Allowed: `O(d^n)` complete assignments, `n! · d^n` naive leaves, `O(n^2)` arcs, `O(d^2)` per arc check, `O(n^2d^3)` for AC-3, `O(n^2d^2)` for AC-4, `O(nd)` for solving a strongly n-consistent CSP, `O(nd^2)` for the tree algorithm, `O(d^c · n/c)` for components, `O(d^c · (n − c)d^2)` for cutset conditioning, `O(n d^{w+1})` for tree width `w`.
- **State the assumption behind every structural method.** The tree algorithm gives backtrack-free assignment because the CSP becomes directionally arc-consistent — say so. The cutset reduction works cleanly only for binary CSPs. Tree decomposition requires all three conditions, including the path condition.
- **Arc consistency is not a decision procedure.** It can prove inconsistency (empty domain) but cannot prove consistency, because CSPs include 3SAT. Never report "AC-3 found no inconsistency, therefore the CSP is satisfiable".
- **Backjumping is not free improvement.** Say explicitly that plain backjumping is subsumed by forward checking/MAC, and that conflict-directed backjumping is the useful form.
- **Min-conflicts is not complete.** Always pass `max-steps`, always report the outcome as "solution or failure", and never claim optimality.
- **Preference constraints are not absolute.** If you encode preferences as costs, you are solving an optimisation problem; do not report a "solution" without its objective value.
- **Preserve notation**: `Xi`, `Di`, `Ci`, `d`, `n`, `m`, `c`, `w`, `conf(Xj)`, `{Xi = vi, Xj = vj, …}`, `AllDiff(F,T,U,W,R,O)`, `atmost(10, PA1, PA2, PA3, PA4)`, `StartJob1 + 5 ≤ StartJob3`, `Flight271 ∈ [0, 165]`.
- **Every numeric claim must come from Chapter 5**: 2,057 states for the improved 8-queens formulation, 5 for `SA`'s degree, 3–3,000× for MRV, `[135,165]`/`[255,385]` for the flight bounds, 50 steps for million-queens, three weeks → 10 minutes for Hubble, `n = 80`/`c = 20` decomposition, six solutions for the three-variable subproblem.

# Ví dụ (input → output)

**Input A — map colouring (satisfaction)**

> "Colour the Australian regions `WA, NT, Q, NSW, V, SA, T` with red, green or blue so that no neighbouring regions share a colour."

**Output A**

1. Variables: the 7 regions. Domains: `{red, green, blue}` for all seven, so `d = 3`, `n = 7`, and there are `O(3^7)` complete assignments.
2. Constraints: binary inequalities, e.g. `WA ≠ NT`, `SA ≠ NSW`, `SA ≠ V`, `SA ≠ Q`, `SA ≠ NT`, `SA ≠ WA`, `Q ≠ NSW`, `NSW ≠ V`, plus `T` isolated (degree 0). Constraint graph = Figure 5.1(b) of the book.
3. Structure: two connected components — the mainland and Tasmania (`T` has degree 0), so the mainland problem and `T`'s problem are independent and can be solved separately (`T` has 3 solutions, all combined with any mainland solution).
4. Goal type: satisfaction; a known solution is `{WA=red, NT=green, Q=red, NSW=green, V=red, SA=blue, T=red}`.
5. Technique: `BACKTRACKING-SEARCH` + MRV + degree tie-breaker + least-constraining-value, then forward checking. Justification: `SA` has the highest degree (**5**) and is the right first variable; after `WA = red` and `Q = green`, forward checking reduces `NT` and `SA` to a single value and eliminates branching on them; MRV then selects them. This is the book's own worked instance, so the expected behaviour is directly checkable.
6. What to expect and report: forward checking will detect the empty domain of `SA` after `V = blue` and backtrack immediately; AC-3 (or MAC) would additionally detect the `{WA = red, Q = green}` + `NT`/`SA` = blue inconsistency that plain forward checking misses, and would also refute `{WA = red, NSW = red}` via the singleton/`AllDiff` procedure on `{SA, NT, Q}` (three variables, two colours left).
7. Evaluation: complete and consistent assignment, check count, number of backtracks; compare against Figure 5.5's ordering (backtracking < BT+MRV < forward checking/MAC in checks).

**Input B — resource scheduling (optimisation)**

> "Assign passengers to two flights, 271 and 272, with capacities 165 and 385. The two flights together must carry exactly 420 people. Some personnel assignments also have a cap: at most 10 people across four tasks."

**Output B**

1. Variables `Flight271`, `Flight272`; domains are integer intervals `[0, 165]` and `[0, 385]` — infinite-domain-style **bounds representation**, not an enumerated list.
2. Constraint: `Flight271 + Flight272 ∈ [420, 420]`, plus resource constraints `atmost(10, PA1, PA2, PA3, PA4)` for the personnel part.
3. Technique: **bounds propagation**, not arc consistency over enumerated domains. Propagating the sum constraint tightens the domains to `Flight271 ∈ [135, 165]` and `Flight272 ∈ [255, 385]`. The CSP is **bounds-consistent** when, for every variable and both its bounds, some value of every other constrained variable satisfies the constraint.
4. For the `atmost` part: if each `PAi` has domain `{3,4,5,6}` the constraint is unsatisfiable (the minimum sum is 12 > 10); if each has `{2,3,4,5,6}` then the values 5 and 6 can be deleted from each domain.
5. Evaluation: report the tightened bounds, the satisfaction/optimisation status, and that the atmost constraint needs its **special-purpose** check rather than generic arc consistency on the equivalent binary decomposition, which is weaker.

**Input C — large board, any solution (local search)**

> "Place 1,000,000 queens on a 1,000,000 × 1,000,000 board with no two attacking. Any valid configuration is acceptable."

**Output C**

1. Complete-state formulation: every state assigns one queen per column (a permutation of 1…1,000,000 rows). Successful function: move one queen elsewhere in its column, or swap two queens' rows.
2. Heuristic: `h` = number of attacking pairs; global minimum is 0.
3. Technique: **MIN-CONFLICTS** with `max-steps`, initial assignment random or greedily minimal-conflict. Rationale from the book: runtime is roughly independent of problem size on n-queens, and the million-queens problem is solved in an average of **50 steps** after the initial assignment because solutions are densely distributed in the state space.
4. Evaluation: confirm zero attacking pairs in the final state, report the step count and whether `max-steps` was hit; state explicitly that this is a solution, not an optimum, and that the method may fail and must be restarted.

# Lỗi thường gặp & cách xử lý (Common errors)

| Error | Why it is wrong | Fix |
|---|---|---|
| Branching on `nd` values at the root | Generates `n! · d^n` leaves although only `d^n` complete assignments exist; CSPs are **commutative** | Assign **one variable per node**; the branching factor at level `k` must be `(n−k)·d` at most, and with the default ordering it is one variable's `d` values |
| Forgetting to restore domain values on backtracking | Forward checking deletions persist and silently remove legal values from other branches | Undo every deletion when the assignment is removed, or use a trail/stack of removed values |
| Running AC-3 once and stopping | Deleting a value can create new arc inconsistencies in arcs pointing to that variable | Re-insert `(Xk, Xi)` whenever a value is deleted from `Xi`, i.e. propagate to a fixpoint (the queue-based AC-3 does this) |
| Treating arc consistency as a satisfiability test | CSPs include 3SAT; `{WA = red, NSW = red}` is inconsistent yet AC-3 does not find it | Report only "no empty domain found"; prove unsatisfiability by search or a stronger consistency level |
| Adding plain backjumping to a forward-checking solver | Every branch pruned by backjumping is already pruned by forward checking | Implement **conflict-directed** backjumping instead, and only when branches are doomed before a domain empties |
| Using the MRV heuristic on the first variable of a symmetric problem | Every variable has the same number of legal values, so MRV cannot discriminate | Use the **degree heuristic** as tie-breaker (Australia: `SA` with degree 5) |
| Ordering values with least-constraining-value when enumerating all solutions | Every value must be tried anyway, so the ordering cannot help | Skip value ordering when enumerating all solutions or when the CSP is unsatisfiable |
| Representing integer resources as huge explicit domain sets | Domains of thousands of integers cannot be reduced by enumeration in practice | Use **bounds** `[lower, upper]` and **bounds propagation** |
| Enumerating combinations for an infinite domain | Infinitely many assignments cannot be enumerated | Use a **constraint language** (`StartJob1 + 5 ≤ StartJob3`); note that only **linear** integer constraints have special solution algorithms — general nonlinear integer constraints have no algorithm |
| Using min-conflicts on a problem with no solutions or very tight constraints | Local search will wander and return failure after `max-steps` | Check satisfiability with a systematic method first, or accept failure and report it |
| Forgetting `max-steps` in min-conflicts | The loop may never terminate | Always pass a step bound; the book's algorithm returns failure when it expires |
| Declaring a graph a tree without checking | "Very few regions of the world, with the possible exception of Sulawesi, have tree-structured maps" | Test for cycles; if there are cycles, find a cutset or use a decomposition, and record that finding a minimum cutset/minimum tree width is NP-hard |
| Trusting a tree decomposition that violates the path condition | A variable appearing in two subproblems must appear in every subproblem on the connecting path, otherwise its value can differ across subproblems | Verify all three decomposition requirements, with `SA` appearing in all four connected subproblems of the book's example |
| Encoding preferences as hard constraints | A timetable with Prof. X at 2 p.m. is still a solution, just not optimal | Encode preferences as costs (afternoon = 2, morning = 1) and solve as optimisation, reporting the objective value |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] The formulation table lists every variable, its domain, the maximum domain size `d`, and every constraint classified as unary/binary/higher-order (with auxiliary variables named if used).
- [ ] The chosen goal type is stated: satisfaction, all solutions, or optimisation with an objective function; preference constraints are encoded as costs, not as absolutes.
- [ ] The structural analysis is done **before** the technique is chosen: components, tree/near-tree status, smallest known cutset, largest subproblem / tree width — with the note that minimal cutset and minimal tree width are NP-hard.
- [ ] The technique is named exactly as in the book, and the justification cites a structural fact or a measured number (not a preference).
- [ ] If a propagation level is chosen, the reason forward checking was insufficient (or sufficient) is stated, together with the cost (`O(n^2d^3)` for AC-3).
- [ ] If conflict-directed backjumping is used, the conflict-set update rule `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` is implemented and the redundancy of plain backjumping over forward checking is acknowledged.
- [ ] If local search is used, `max-steps` exists, the outcome is reported as solution-or-failure, and no optimality is claimed.
- [ ] The final assignment is verified complete (all variables assigned) and consistent (every constraint checked), and for optimisation the objective value is reported.
- [ ] Performance is reported in **consistency checks** (the book's measure) plus backtracks and propagation passes, so the run is comparable with Figure 5.5.
- [ ] A documented fallback ladder exists for the case where the measured cost is too high.
- [ ] No technique, complexity, or constant appears that is not in Chapter 5; any outside remark is labelled as a compiler note.

# Tham chiếu knowledge base (KB references)

- [05_constraint_satisfaction.md](../../knowledge_base/topics/05_constraint_satisfaction.md) — full CSP definition, the Australia and cryptarithmetic examples, backtracking, MRV/degree/LCV, forward checking, AC-3/MAC, k-consistency, `AllDiff`, bounds propagation, backjumping, min-conflicts, structure/tree algorithms.
- [03_solving_problems_by_searching.md](../../knowledge_base/topics/03_solving_problems_by_searching.md) — incremental successor generation, depth-first search, the 8-queens formulations the CSP formulation improves on.
- [04_informed_search.md](../../knowledge_base/topics/04_informed_search.md) — local search family (hill climbing, simulated annealing) that min-conflicts belongs to; n-queens hill-climbing numbers.
- [../choose-search-strategy/SKILL.md](../choose-search-strategy/SKILL.md) — when the problem is a path problem instead of a CSP.
- [glossary_g2.md](../../knowledge_base/_contrib/glossary_g2.md), [facts_g2.md](../../knowledge_base/_contrib/facts_g2.md), [coverage_g2.md](../../knowledge_base/_contrib/coverage_g2.md) — terminology, numbers and page mapping.

# Nguồn gốc (Provenance)

- Source: AIMA 2nd edition, Stuart Russell & Peter Norvig, Chapter 5 "Constraint Satisfaction Problems" (PDF pages 166–189 / book pages 137–160).
- Compiled from the full raw extraction `knowledge_base/raw/book/chapters/05_constraint_satisfaction.md`; all figures used here (2,057 states, degree 5 for `SA`, 3–3,000×, `[135,165]`, `[255,385]`, six solutions, 50 steps, three weeks → 10 minutes, `n = 80`/`c = 20`) come from that file at the pages recorded in the topic document.
- The technique ladder in step 6 is a compiler's ordering of the book's own techniques by implementation cost; it introduces no algorithm that Chapter 5 does not describe, and the complexity bounds are quoted verbatim from the book.

# Phụ lục: bảng chọn kỹ thuật (Appendix: technique selection table)

| Situation | Technique from Chapter 5 | Cost | Mandatory warning |
|---|---|---|---|
| General binary CSP, no structure, moderate size | `BACKTRACKING-SEARCH` + MRV + degree tie-break + least-constraining-value | `d^n` leaves, MRV 3–3,000× better in checks | Uninformed without the heuristics; ordering cannot help when enumerating all solutions |
| Inconsistencies should be caught early during assignment | Forward checking (+MRV) | cheaper than AC-3; detects an empty domain | Does not detect inconsistencies that need one more step of lookahead (the `NT`/`SA` = blue case) |
| Forward checking insufficient, propagation budget available | **AC-3** preprocessing or **MAC** after every assignment | `O(n^2d^3)` (AC-4: `O(n^2d^2)`) | Cannot prove consistency; must run to fixpoint |
| `AllDiff`-style constraints present | Singleton-domain removal + value deletion; `m > n` test | cheap, higher-order aware | Must repeat while singleton variables exist |
| Integer resource / `atmost` constraints | **Bounds propagation** on `[lower, upper]` domains | linear in constraint arity | Bounds-consistency only; values inside the interval are not checked |
| Search wasting time on irrelevant recent decisions | **Conflict-directed backjumping** (+ constraint learning if conflicts recur) | small bookkeeping, `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` | Plain backjumping is redundant with forward checking |
| Independent components | Solve each component separately | `O(d^c · n/c)` vs `O(d^n)` | Reassemble the solution as the union of component solutions |
| Constraint graph is a tree | Root, order, arc-consistency bottom-up, assign top-down | `O(nd^2)`, no backtracking | Must apply the arc checks in reverse order so deletions cannot break already-processed arcs |
| Nearly a tree with small cutset | **Cutset conditioning** over `S` | `O(d^c · (n − c)d^2)` | Minimum cutset is NP-hard; worst case `c = n − 2`; binary CSPs only |
| Decomposable into small connected subproblems | **Tree decomposition** into mega-variables | `O(n d^{w+1})` | All three conditions required; minimum tree width is NP-hard |
| Large, dense, many solutions, or online repair | **MIN-CONFLICTS** | ~constant on n-queens; 50 steps for a million queens | Not complete; needs `max-steps`; no optimality |
