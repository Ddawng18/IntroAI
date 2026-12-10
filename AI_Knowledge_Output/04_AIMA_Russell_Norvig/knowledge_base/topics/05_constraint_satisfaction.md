---
source: AIMA 2nd edition, Chapter 5 "Constraint Satisfaction Problems", PDF pages 166-189 (book pages 137-160)
topics: [constraint satisfaction problem, variables, domains, constraints, assignment, consistent assignment, complete assignment, constraint graph, constraint hypergraph, finite domains, Boolean CSPs, infinite domains, constraint language, linear constraints, continuous domains, unary constraint, binary constraint, higher-order constraints, cryptarithmetic, auxiliary variables, preference constraints, backtracking search, commutativity, MRV heuristic, degree heuristic, least-constraining-value, forward checking, constraint propagation, arc consistency, AC-3, AC-4, MAC, k-consistency, node consistency, path consistency, strongly k-consistent, AllDiff constraint, resource constraint, bounds propagation, backjumping, conflict set, conflict-directed backjumping, constraint learning, min-conflicts, structure of problems, connected components, tree-structured CSP, cycle cutset, cutset conditioning, tree decomposition, tree width]
last_processed: 2026-12-09
---

# Chương 5 — Constraint Satisfaction Problems (Bài toán thoả mãn ràng buộc)

## Bản đồ tiết mục (Section map)

Top-level numbers follow the book (5.1 … 5.5); headings printed without a number are labelled 5.2.x with nested sub-headings so that every heading is traceable. "PDF page" is the **PDF page number** (book page = PDF page − 29).

| Section / heading as printed in the book | One-line summary | PDF page | Book page |
|---|---|---|---|
| 5 Constraint Satisfaction Problems (chapter opening) | Treating states as more than black boxes yields new search methods and insight into problem structure | 166 | 137 |
| 5.1 Constraint Satisfaction Problems | Formal CSP definition: variables, domains, constraints, assignments, solutions | 166 | 137 |
| — Australia map-colouring example | `WA, NT, Q, NSW, V, SA, T` with domain `{red, green, blue}`; the constraint graph | 167 | 138 |
| — CSP as an incremental search problem | Empty assignment, assign one variable per step, complete assignment as goal, constant path cost | 168 | 139 |
| — Finite domains / Boolean CSPs | `O(d^n)` complete assignments; 8-queens as a CSP; 3SAT as a Boolean CSP | 168 | 139 |
| — Infinite domains / constraint language | Integer and string domains; `StartJob1 + 5 ≤ StartJob3`; linear vs nonlinear constraints | 168 | 139 |
| — Continuous domains | Hubble Space Telescope scheduling; **linear programming**; quadratic and second-order conic programming | 169 | 140 |
| — Constraint types (unary / binary / higher-order) | `SA ≠ NSW`; cryptarithmetic `TWO + TWO = FOUR`; `AllDiff`; auxiliary variables; **constraint hypergraph** | 169 | 140 |
| — Preference constraints | Timetabling preferences encoded as costs against an objective function | 169 | 140 |
| 5.2 Backtracking Search for CSPs | Depth-first search assigning one variable at a time, backtracking when a variable has no legal values | 170 | 141 |
| — Commutativity and the naive branching factor | Breadth-first gives `n! · d^n` leaves although only `d^n` complete assignments exist | 170 | 141 |
| 5.2.1 Variable and value ordering | MRV heuristic, degree heuristic, least-constraining-value heuristic | 172 | 143 |
| 5.2.2 Propagating information through constraints | Forward checking and constraint propagation | 173 | 144 |
| 5.2.2.1 Forward checking | Deletes inconsistent values from neighbours' domains; pairs naturally with MRV | 173 | 144 |
| 5.2.2.2 Constraint propagation and arc consistency | Directed arcs; **AC-3** algorithm; `O(n^2d^3)`; k-consistency, node/path consistency, strong k-consistency | 174 | 145 |
| 5.2.3 Handling special constraints | `AllDiff` consistency procedure; **resource/atmost constraints**; **bounds propagation** | 176 | 147 |
| 5.2.4 Intelligent backtracking: looking backward | Chronological backtracking, conflict sets, backjumping, **conflict-directed backjumping**, constraint learning | 177 | 148 |
| 5.3 Local Search for Constraint Satisfaction Problems | Complete-state formulation; **MIN-CONFLICTS** algorithm; online repair of schedules | 179 | 150 |
| 5.4 The Structure of Problems | Exploiting the constraint graph: components, trees, cutset conditioning, tree decomposition | 180 | 151 |
| — Independent subproblems | Connected components give `O(d^c · n/c)` instead of `O(d^n)` | 181 | 152 |
| — Tree-structured CSPs | Linear-time algorithm: root the tree, apply arc consistency bottom-up, then assign top-down | 181 | 152 |
| — Cycle cutset and cutset conditioning | Fix values for a cutset so the rest becomes a tree | 182 | 153 |
| — Tree decomposition and tree width | Mega-variables, three requirements, `O(n d^{w+1})` | 183 | 154 |
| 5.5 Summary | Summary: CSPs, backtracking, heuristics, propagation, backjumping, min-conflicts, structure | 184 | 155 |
| Bibliographical and Historical Notes | Diophantine equations, graph colouring, Montanari, AC-3, MAC, backjumping, min-conflicts, tree width | 185 | 156 |
| Exercises 5.1–5.13 | Map-colouring count, crossword, floor-planning, class scheduling, AC-3 on a tree, zebra puzzle | 187 | 158 |

## Tóm tắt (Summary)

A **constraint satisfaction problem (CSP)** is defined by a set of **variables** `X1, X2, …, Xn` and a set of **constraints** `C1, C2, …, Cm`. Each variable `Xi` has a nonempty **domain** `Di` of possible values, and each constraint `Ci` involves some subset of the variables and specifies the allowable combinations of values for that subset. A **state** of the problem is an **assignment** of values to some or all of the variables, `{Xi = vi, Xj = vj, …}`. An assignment that does not violate any constraint is **consistent** (or legal); a **complete assignment** mentions every variable; and a **solution** is a complete assignment that satisfies all constraints. Some CSPs also require a solution that maximises an **objective function** (nguồn: 05_constraint_satisfaction.md, trang 166).

Treating states as structured objects rather than black boxes has three payoffs: the successor function and goal test can be written generically for all CSPs; effective **general-purpose heuristics** requiring no domain-specific expertise can be developed; and the **structure of the constraint graph** can be used to simplify the solution process, in some cases giving an exponential reduction in complexity (trang 167).

Because a CSP can be given an incremental formulation as a standard search problem, depth-first search algorithms are popular for CSPs; because the path by which a solution is reached is irrelevant, a **complete-state formulation** can also be used, and local search works well for that (trang 168). **Backtracking search** — a depth-first search that chooses values for one variable at a time and backtracks when a variable has no legal values left to assign — is the standard systematic method (trang 170). Its efficiency can be improved by generic heuristics for variable and value ordering (**MRV**, **degree heuristic**, **least-constraining-value**), by **constraint propagation** (**forward checking**, **arc consistency** via **AC-3**, **MAC**, **bounds propagation**), and by **intelligent backtracking** (**backjumping**, **conflict-directed backjumping**, **constraint learning**) (trang 172–179). **Local search with the min-conflicts heuristic** is surprisingly effective and makes even the million-queens problem easy (trang 179–180). Finally, the **structure** of the constraint graph — independent components, trees, small **cycle cutsets**, small **tree width** — determines the complexity of solving a CSP (trang 180–184).

## Nội dung chi tiết (Detailed content)

### 5.1 Constraint Satisfaction Problems (trang 166–170)

Chapters 3 and 4 treated states as **black boxes** with no discernible internal structure, accessible only through the problem-specific routines (successor function, heuristic function, goal test). A CSP instead conforms to a standard, structured, simple representation: a set of variables with assigned values. "Perhaps most importantly, the standard representation of the goal test reveals the structure of the problem itself", which leads to methods for problem decomposition and to an understanding of the connection between structure and difficulty (trang 166).

Formal definition (trang 166): a CSP is a set of **VARIABLES** `X1, X2, …, Xn` and a set of **CONSTRAINTS** `C1, C2, …, Cm`. Each variable `Xi` has a nonempty **DOMAIN** `Di` of possible **VALUES**. Each constraint `Ci` involves some subset of the variables and specifies the allowable combinations of values for that subset. A state is defined by an **ASSIGNMENT** of values to some or all of the variables, `{Xi = vi, Xj = vj, …}`. An assignment that does not violate any constraint is a **CONSISTENT** (or legal) assignment; a **complete assignment** is one in which every variable is mentioned; a **solution** is a complete assignment that satisfies all constraints. Some CSPs also require a solution that maximises an **OBJECTIVE FUNCTION**.

**Map colouring example** (Figure 5.1, trang 167). Having tired of Romania, consider a map of Australia showing each state and territory, and colour each region either red, green or blue so that no neighbouring regions have the same colour. The variables are the regions `WA, NT, Q, NSW, V, SA, T`; the domain of each variable is `{red, green, blue}`; the constraints require neighbouring regions to have distinct colours. For example the allowable combinations for `WA` and `NT` are the pairs

`{(red, green), (red, blue), (green, red), (green, blue), (blue, red), (blue, green)}`

which can be represented more succinctly as the inequality `WA ≠ NT`, provided the algorithm has some way to evaluate such expressions. There are many possible solutions, such as

`{WA = red, NT = green, Q = red, NSW = green, V = red, SA = blue, T = red}`

It is helpful to visualise a CSP as a **CONSTRAINT GRAPH**: the nodes correspond to variables and the arcs correspond to constraints (Figure 5.1(b)) (trang 167).

Treating a problem as a CSP confers several benefits (trang 167): because the representation of states conforms to a standard pattern, the successor function and goal test can be written generically for all CSPs; effective generic heuristics requiring no domain-specific expertise can be developed; and the structure of the constraint graph can be used to simplify the solution process, in some cases giving an **exponential** reduction in complexity. The CSP representation is the first and simplest in a series of representation schemes developed throughout the book.

#### 5.1.1 CSPs as search problems, and domain types (trang 168–169)

A CSP can be given an incremental formulation as a standard search problem (trang 168):

- **Initial state**: the empty assignment `{}`, in which all variables are unassigned.
- **Successor function**: a value can be assigned to any unassigned variable, provided it does not conflict with previously assigned variables.
- **Goal test**: the current assignment is complete.
- **Path cost**: a constant cost (e.g. 1) for every step.

Every solution must be a complete assignment and therefore appears at depth `n` if there are `n` variables, and the search tree extends only to depth `n`; for these reasons depth-first search algorithms are popular for CSPs (Section 5.2). Because the path by which a solution is reached is irrelevant, a **complete-state formulation** — in which every state is a complete assignment that might or might not satisfy the constraints — can also be used, and local search methods work well for it (Section 5.3).

**Finite domains** (trang 168): map colouring is of this kind. The 8-queens problem can also be viewed as a finite-domain CSP, where the variables `Q1, …, Q8` are the positions of each queen in columns `1, …, 8` and each variable has the domain `{1, 2, 3, 4, 5, 6, 7, 8}`. If the maximum domain size of any variable is `d`, the number of possible complete assignments is `O(d^n)` — exponential in the number of variables. Finite-domain CSPs include **Boolean CSPs**, whose variables can be either true or false; these include as special cases some NP-complete problems such as 3SAT (Chapter 7). In the worst case, therefore, finite-domain CSPs cannot be expected to be solved in less than exponential time — but in most practical applications general-purpose CSP algorithms solve problems orders of magnitude larger than the general-purpose search algorithms of Chapter 3.

**Infinite domains** (trang 168): discrete variables can also have infinite domains, such as the set of integers or the set of strings. When scheduling construction jobs onto a calendar, each job's start date is a variable and the possible values are integer numbers of days from the current date. With infinite domains it is no longer possible to describe constraints by enumerating all allowed combinations of values, so a **CONSTRAINT LANGUAGE** must be used: if `Job1` takes five days and must precede `Job3`, one needs a constraint language of algebraic inequalities such as `StartJob1 + 5 ≤ StartJob3`. It is also no longer possible to solve such constraints by enumerating all possible assignments, because there are infinitely many. Special solution algorithms exist for **LINEAR CONSTRAINTS** on integer variables — constraints in which each variable appears only in linear form; it can be shown that **no algorithm exists** for solving general **NONLINEAR CONSTRAINTS** on integer variables. In some cases integer constraint problems can be reduced to finite-domain problems simply by bounding the values of all the variables, for example by setting an upper bound equal to the total length of all the jobs to be scheduled.

**Continuous domains** (trang 168–169): CSPs with continuous domains are very common in the real world and are widely studied in operations research. Scheduling experiments on the Hubble Space Telescope requires very precise timing of observations: the start and finish of each observation and manoeuvre are continuous-valued variables that must obey astronomical, precedence and power constraints. The best-known category of continuous-domain CSPs is that of **LINEAR PROGRAMMING** problems, where constraints must be linear inequalities forming a convex region; these can be solved in time polynomial in the number of variables. Problems with different types of constraints and objective functions have also been studied — quadratic programming, second-order conic programming, and so on.

#### 5.1.2 Constraint types (trang 169–170)

**UNARY CONSTRAINT**: restricts the value of a single variable — for example, South Australians actively dislike the colour green. Every unary constraint can be eliminated simply by preprocessing the domain of the corresponding variable to remove any value that violates the constraint. **BINARY CONSTRAINT**: relates two variables — for example `SA ≠ NSW`. A **binary CSP** is one with only binary constraints and can be represented as a constraint graph (Figure 5.1(b)) (trang 169).

**Higher-order constraints** involve three or more variables, a familiar example being **CRYPTARITHMETIC** puzzles (Figure 5.2(a)). It is usual to insist that each letter stand for a different digit; for the puzzle `TWO + TWO = FOUR` this is the six-variable constraint `AllDiff(F, T, U, W, R, O)`, which can alternatively be represented by a collection of binary constraints such as `F ≠ T`. The addition constraints on the four columns also involve several variables and can be written as column-sum constraints where `X1, X2` and `X3` are **AUXILIARY VARIABLES** representing the digit (0 or 1) carried into the next column. Higher-order constraints can be represented in a **CONSTRAINT HYPERGRAPH** (Figure 5.2(b)), in which each constraint is a square box connected to the variables it constrains (trang 169).

The sharp-eyed reader will notice that the `AllDiff` constraint can be broken down into binary constraints — `F ≠ T`, `F ≠ U`, and so on. In fact, as Exercise 5.11 asks you to prove, **every higher-order, finite-domain constraint can be reduced to a set of binary constraints if enough auxiliary variables are introduced**; because of this the chapter deals only with binary constraints (trang 169).

**PREFERENCE CONSTRAINTS**: the constraints described so far are absolute — violation rules out a potential solution — but many real-world CSPs include preference constraints indicating which solutions are preferred. In a university timetabling problem, Prof. X might prefer teaching in the morning whereas Prof. Y prefers the afternoon; a timetable with Prof. X teaching at 2 p.m. would still be a solution but would not be an optimal one. Preference constraints can often be encoded as **costs on individual variable assignments** — assigning an afternoon slot for Prof. X costs 2 points against the overall objective function, whereas a morning slot costs 1. With this formulation, CSPs with preferences can be solved using optimization search methods, either path-based or local; such CSPs are not discussed further in this chapter (trang 169–170).

### 5.2 Backtracking Search for CSPs (trang 170–179)

Any of the search algorithms from Chapters 3 and 4 can solve CSPs using the generic formulation, but breadth-first search immediately reveals something terrible: the branching factor at the top level is `nd` (any of `d` values for any of `n` variables), at the next level it is `(n − 1)d`, and so on for `n` levels, generating a tree with `n! · d^n` leaves even though there are only `d^n` possible complete assignments (trang 170).

The naive formulation ignores a crucial property of all CSPs: **COMMUTATIVITY**. A problem is commutative if the order of application of any given set of actions has no effect on the outcome; this is the case for CSPs because, when assigning values to variables, the same partial assignment is reached regardless of order. Therefore all CSP search algorithms generate successors by considering possible assignments for **only a single variable** at each node: at the root of a search tree for colouring Australia one might choose between `SA = red`, `SA = green` and `SA = blue`, but never between `SA = red` and `WA = blue`. With this restriction the number of leaves is `d^n`, as we would hope (trang 170).

**BACKTRACKING SEARCH** is a depth-first search that chooses values for one variable at a time and backtracks when a variable has no legal values left to assign (Figure 5.3, trang 171):

```
function BACKTRACKING-SEARCH(csp) returns a solution, or failure
  return RECURSIVE-BACKTRACKING({}, csp)

function RECURSIVE-BACKTRACKING(assignment, csp) returns a solution, or failure
  if assignment is complete then return assignment
  var ← SELECT-UNASSIGNED-VARIABLE(VARIABLES[csp], assignment, csp)
  for each value in ORDER-DOMAIN-VALUES(var, assignment, csp) do
      if value is consistent with assignment according to CONSTRAINTS[csp] then
          add {var = value} to assignment
          result ← RECURSIVE-BACKTRACKING(assignment, csp)
          if result ≠ failure then return result
          remove {var = value} from assignment
  return failure
```

It uses, in effect, the one-at-a-time method of incremental successor generation described on page 76 (book), and it extends the current assignment to generate a successor rather than copying it. Because the representation of CSPs is standardised there is no need to supply `BACKTRACKING-SEARCH` with a domain-specific initial state, successor function or goal test. `SELECT-UNASSIGNED-VARIABLE` and `ORDER-DOMAIN-VALUES` are the hooks through which the general-purpose heuristics are implemented (trang 171).

Part of the search tree for the Australia problem is shown in Figure 5.4 (trang 172), with variables assigned in the order `WA, NT, Q, …`. Plain backtracking is an **uninformed** algorithm in the terminology of Chapter 3, so it is not expected to be very effective for large problems; the results for some sample problems are shown in the first column of Figure 5.5 (trang 172) and confirm this expectation. Instead of domain-specific heuristics, CSPs are solved efficiently by general-purpose methods addressing three questions (trang 172):

1. Which variable should be assigned next, and in what order should its values be tried?
2. What are the implications of the current variable assignments for the other unassigned variables?
3. When a path fails — that is, a state is reached in which a variable has no legal values — can the search avoid repeating this failure in subsequent paths?

#### 5.2.1 Variable and value ordering (trang 172–173)

By default `SELECT-UNASSIGNED-VARIABLE` simply selects the next unassigned variable in the order given by `VARIABLES[csp]`; this static ordering seldom results in the most efficient search. After the assignments `WA = red` and `NT = green` there is only one possible value for `SA`, so it makes sense to assign `SA = blue` next rather than `Q`; in fact, after `SA` is assigned the choices for `Q`, `NSW` and `V` are all forced. This intuition — choosing the variable with the fewest "legal" values — is the **minimum remaining values (MRV)** heuristic, also called the "most constrained variable" or "**fail-first**" heuristic, the latter because it picks a variable most likely to cause a failure soon, thereby pruning the search tree. If there is a variable `X` with zero legal values remaining, the MRV heuristic selects `X` and failure is detected immediately, avoiding pointless searches through other variables which would always fail when `X` is finally selected (trang 172).

The **BT+MRV** column of Figure 5.5 shows the performance of this heuristic: **3 to 3,000 times better** than simple backtracking depending on the problem. Note that the performance measure ignores the extra cost of computing the heuristic values (trang 173).

The MRV heuristic does not help at all in choosing the first region to colour in Australia, because initially every region has three legal colours. Here the **DEGREE HEURISTIC** comes in handy: it attempts to reduce the branching factor on future choices by selecting the variable involved in the largest number of constraints on other unassigned variables. In Figure 5.1, `SA` is the variable with the highest degree, **5**; the other variables have degree 2 or 3, except `T`, which has **0**. Once `SA` is chosen, applying the degree heuristic solves the problem without any false steps — any consistent colour can be chosen at each choice point and a solution is still reached with no backtracking. The MRV heuristic is usually a more powerful guide, but the degree heuristic is useful as a **tie-breaker** (trang 173).

Once a variable has been selected the algorithm must decide the order in which to examine its values. The **LEAST-CONSTRAINING-VALUE** heuristic prefers the value that rules out the fewest choices for the neighbouring variables in the constraint graph. In Figure 5.1, with the partial assignment `WA = red` and `NT = green` and the next choice being `Q`, blue would be a bad choice because it eliminates the last legal value left for `Q`'s neighbour `SA`; the heuristic therefore prefers red to blue. In general the heuristic tries to leave maximum flexibility for subsequent variable assignments. If we are trying to find **all** solutions, not just the first, then the ordering does not matter because every value must be considered anyway; the same holds if there are no solutions (trang 173).

#### 5.2.2 Propagating information through constraints (trang 173–177)

So far the algorithm considers constraints on a variable only when that variable is chosen by `SELECT-UNASSIGNED-VARIABLE`. By looking at some constraints earlier in the search — or even before the search starts — the search space can be drastically reduced (trang 173).

##### 5.2.2.1 Forward checking (trang 173–174)

Whenever a variable `X` is assigned, **FORWARD CHECKING** looks at each unassigned variable `Y` connected to `X` by a constraint and deletes from `Y`'s domain any value inconsistent with the value chosen for `X`. Figure 5.6 (trang 174) shows the progress of a map-colouring search with forward checking. Two points matter (trang 174):

- After assigning `WA = red` and `Q = green`, the domains of `NT` and `SA` are reduced to a single value, eliminating branching on those variables altogether by propagating information from `WA` and `Q`. The MRV heuristic — an obvious partner for forward checking — would automatically select `SA` and `NT` next. Indeed forward checking can be viewed as an efficient way to incrementally compute the information the MRV heuristic needs.
- After `V = blue`, the domain of `SA` is **empty**, so forward checking has detected that the partial assignment `{WA = red, Q = green, V = blue}` is inconsistent and the algorithm backtracks immediately.

##### 5.2.2.2 Constraint propagation and arc consistency (trang 174–177)

Forward checking detects many inconsistencies but not all. In the third row of Figure 5.6, when `WA` is red and `Q` is green both `NT` and `SA` are forced to be blue, but they are adjacent and so cannot have the same value; forward checking does not detect this because it does not look far enough ahead. **CONSTRAINT PROPAGATION** is the general term for propagating the implications of a constraint on one variable onto other variables: here propagation is needed from `WA` and `Q` onto `NT` and `SA` (as forward checking did) and then onto the constraint between `NT` and `SA` to detect the inconsistency. And this must be done fast: "it is no good reducing the amount of search if we spend more time propagating constraints than we would have spent doing a simple search" (trang 174).

**ARC CONSISTENCY** provides a fast method of constraint propagation substantially stronger than forward checking. Here "arc" refers to a **directed** arc in the constraint graph, such as the arc from `SA` to `NSW`. Given the current domains of `SA` and `NSW`, the arc is consistent if, for every value `x` of `SA`, there is some value `y` of `NSW` consistent with `x`. In the third row of Figure 5.6 the current domains of `SA` and `NSW` are `{blue}` and `{red, blue}` respectively: for `SA = blue` there is a consistent assignment for `NSW`, namely `NSW = red`, so the arc from `SA` to `NSW` is consistent. The reverse arc from `NSW` to `SA` is **not** consistent: for the assignment `NSW = blue` there is no consistent assignment for `SA`; the arc can be made consistent by deleting the value `blue` from the domain of `NSW`. Applying arc consistency to the arc from `SA` to `NT` at the same stage shows that both variables have the domain `{blue}`; therefore `blue` must be deleted from the domain of `SA`, leaving the domain empty — an early detection of inconsistency that pure forward checking does not find (trang 174–175).

**AC-3** (Figure 5.7, trang 175):

```
function AC-3(csp) returns the CSP, possibly with reduced domains
  inputs: csp, a binary CSP with variables {X1, X2, …, Xn}
  local variables: queue, a queue of arcs, initially all the arcs in csp
  while queue is not empty do
      (Xi, Xj) ← REMOVE-FIRST(queue)
      if REMOVE-INCONSISTENT-VALUES(Xi, Xj) then
          for each Xk in NEIGHBORS[Xi] − {Xj} do
              add (Xk, Xi) to queue

function REMOVE-INCONSISTENT-VALUES(Xi, Xj) returns true iff we remove a value
  removed ← false
  for each x in DOMAIN[Xi] do
      if no value y in DOMAIN[Xj] allows (x, y) to satisfy the constraint between Xi and Xj
          then delete x from DOMAIN[Xi]; removed ← true
  return removed
```

After applying AC-3, either every arc is arc-consistent or some variable has an empty domain, indicating that the CSP cannot be made arc-consistent and thus cannot be solved. The name "AC-3" was used by the algorithm's inventor (Mackworth, 1977) because it is the third version developed in the paper (trang 175).

Arc consistency checking can be applied either as a **preprocessing step** before the search begins or as a **propagation step** after every assignment during search — the latter algorithm is sometimes called **MAC**, for **Maintaining Arc Consistency**. In either case the process must be applied repeatedly until no more inconsistencies remain, because whenever a value is deleted from some variable's domain to remove an arc inconsistency, a new arc inconsistency could arise in arcs pointing to that variable. AC-3 uses a queue to keep track of the arcs that need to be checked: each arc `(Xi, Xj)` is removed from the agenda and checked; if any values need to be deleted from the domain of `Xi`, then every arc `(Xk, Xi)` pointing to `Xi` must be reinserted on the queue (trang 175).

**Complexity of AC-3**: a binary CSP has at most `O(n^2)` arcs; each arc `(Xk, Xi)` can be inserted on the agenda only `d` times, because `Xi` has at most `d` values to delete; checking consistency of an arc can be done in `O(d^2)` time; so the total worst-case time is `O(n^2d^3)`. Although this is substantially more expensive than forward checking, the extra cost is usually worthwhile. A footnote records that the **AC-4** algorithm (Mohr and Henderson, 1986) runs in `O(n^2d^2)` (trang 175, Exercise 5.10).

Because CSPs include 3SAT as a special case, no polynomial-time algorithm can be expected for deciding whether a given CSP is consistent; hence **arc consistency does not reveal every possible inconsistency**. For example, in Figure 5.1 the partial assignment `{WA = red, NSW = red}` is inconsistent, but AC-3 will not find the inconsistency (trang 176).

Stronger forms of propagation are defined using **K-CONSISTENCY**: a CSP is `k`-consistent if, for any set of `k − 1` variables and for any consistent assignment to those variables, a consistent value can always be assigned to any `k`th variable. **1-consistency** means each individual variable by itself is consistent and is also called **NODE CONSISTENCY**; **2-consistency** is the same as arc consistency; **3-consistency** means any pair of adjacent variables can always be extended to a third neighbouring variable and is also called **PATH CONSISTENCY**. A graph is **STRONGLY k-CONSISTENT** if it is `k`-consistent and also `(k − 1)`-consistent, `(k − 2)`-consistent, …, all the way down to 1-consistent (trang 147/176).

If a CSP with `n` nodes is made **strongly n-consistent**, the problem can be solved with **no backtracking**: choose a consistent value for `X1`, and a value for `X2` is guaranteed because the graph is 2-consistent, for `X3` because it is 3-consistent, and so on. For each variable `Xi` only the `d` values in the domain must be searched to find one consistent with `X1, …, X(i−1)`, so a solution is guaranteed in time `O(nd)`. There is no free lunch: any algorithm for establishing `n`-consistency must take time **exponential in `n`** in the worst case. There is a broad middle ground between `n`-consistency and arc consistency: stronger consistency checks take more time but reduce the branching factor and detect inconsistent partial assignments more effectively; calculating the smallest `k` such that `k`-consistency ensures backtrack-free solution is possible (Section 5.4) but often impractical, and in practice determining the appropriate level of consistency checking is mostly an empirical science (trang 176).

#### 5.2.3 Handling special constraints (trang 176–177)

Certain types of constraints occur frequently in real problems and can be handled by special-purpose algorithms more efficient than the general-purpose methods. The **AllDiff** constraint says that all variables involved must have distinct values (as in the cryptarithmetic problem). One simple form of inconsistency detection: if there are `m` variables involved in the constraint and they have `n` possible distinct values altogether, and `m > n`, then the constraint cannot be satisfied. The algorithm is: first remove any variable in the constraint that has a **singleton domain**, and delete that variable's value from the domains of the remaining variables; repeat as long as there are singleton variables; if at any point an empty domain is produced or there are more variables than domain values left, an inconsistency has been detected (trang 176).

This detects the inconsistency in the partial assignment `{WA = red, NSW = red}` for Figure 5.1: the variables `SA`, `NT` and `Q` are effectively connected by an `AllDiff` constraint because each pair must be a different colour; after applying AC-3 with the partial assignment the domain of each variable is reduced to `{green, blue}` — three variables and only two colours, so the `AllDiff` constraint is violated. Thus a simple consistency procedure for a higher-order constraint is sometimes more effective than applying arc consistency to an equivalent set of binary constraints (trang 176–177).

Perhaps the most important higher-order constraint is the **RESOURCE CONSTRAINT**, sometimes called the **atmost constraint**. If `PA1, …, PA4` denote the numbers of personnel assigned to each of four tasks, the constraint that no more than 10 personnel are assigned in total is written `atmost(10, PA1, PA2, PA3, PA4)`. An inconsistency can be detected simply by checking the sum of the minimum values of the current domains: if each variable has the domain `{3, 4, 5, 6}` the atmost constraint cannot be satisfied. Consistency can also be enforced by deleting the maximum value of any domain if it is not consistent with the minimum values of the other domains: if each variable has the domain `{2, 3, 4, 5, 6}`, the values 5 and 6 can be deleted from each domain (trang 177).

For large resource-limited problems with integer values — logistical problems involving moving thousands of people in hundreds of vehicles — it is usually not possible to represent each variable's domain as a large set of integers and gradually reduce it by consistency checking. Instead, domains are represented by **upper and lower bounds** and managed by **bounds propagation**. Example: two flights, 271 and 272, whose planes have capacities 165 and 385, give initial domains

`Flight271 ∈ [0, 165]` and `Flight272 ∈ [0, 385]`

Now add the constraint that the two flights together must carry 420 people: `Flight271 + Flight272 ∈ [420, 420]`. Propagating bounds constraints reduces the domains to

`Flight271 ∈ [135, 165]` and `Flight272 ∈ [255, 385]`

A CSP is **bounds-consistent** if for every variable `X`, and for both the lower-bound and upper-bound values of `X`, there exists some value of `Y` that satisfies the constraint between `X` and `Y`, for every variable `Y`. This kind of bounds propagation is widely used in practical constraint problems (trang 177).

#### 5.2.4 Intelligent backtracking: looking backward (trang 177–179)

When a branch of the search fails, `BACKTRACKING-SEARCH` backs up to the preceding variable and tries a different value for it. This is called **CHRONOLOGICAL BACKTRACKING**, because the most recent decision point is revisited. Consider simple backtracking in Figure 5.1 with the fixed variable ordering `Q, NSW, V, T, SA, WA, NT`: after generating the partial assignment `{Q = red, NSW = green, V = blue, T = red}`, every value for `SA` violates a constraint, so the algorithm backs up to `T` and tries a new colour for Tasmania — obviously silly, since recolouring Tasmania cannot resolve the problem with South Australia (trang 177).

A more intelligent approach backtracks to one of the set of variables that caused the failure: this set is the **CONFLICT SET**, here `{Q, NSW, V}` for `SA`. In general the conflict set for variable `X` is the set of previously assigned variables that are connected to `X` by constraints. **BACKJUMPING** backtracks to the most recent variable in the conflict set; here it would jump over Tasmania and try a new value for `V`. This is easily implemented by modifying `BACKTRACKING-SEARCH` so that it accumulates the conflict set while checking for a legal value to assign; if no legal value is found it returns the most recent element of the conflict set along with the failure indicator (trang 177–178).

Forward checking can supply the conflict set with no extra work: whenever forward checking based on an assignment to `X` deletes a value from `Y`'s domain it should add `X` to `Y`'s conflict set; also, every time the last value is deleted from `Y`'s domain, the variables in the conflict set of `Y` are added to the conflict set of `X`. Then when we get to `Y` we know immediately where to backtrack if needed. But there is something odd: backjumping occurs when every value in a domain is in conflict with the current assignment, yet forward checking detects this event and prevents the search from ever reaching such a node. In fact it can be shown that **every branch pruned by backjumping is also pruned by forward checking**, so simple backjumping is redundant in a forward-checking search or in a search using stronger consistency checking such as MAC (trang 178).

Despite this, the idea behind backjumping remains good: **to backtrack based on the reasons for failure**. Backjumping notices failure when a variable's domain becomes empty, but in many cases a branch is doomed long before that. Consider again the partial assignment `{WA = red, NSW = red}`, which is inconsistent; suppose we try `T = red` next and then assign `NT, Q, V, SA`. No assignment can work for these last four variables, so eventually we run out of values at `NT`. Where should we backtrack? Backjumping cannot help, because `NT` does have values consistent with the preceding assigned variables — `NT` does not have a complete conflict set of preceding variables that caused it to fail. We know, however, that the four variables `NT, Q, V, SA`, taken together, failed because of a set of preceding variables: those that directly conflict with the four. This leads to a deeper notion of the conflict set for a variable such as `NT`: the set of preceding variables that caused `NT`, together with any subsequent variables, to have no consistent solution. In this case the set is `WA` and `NSW`, so the algorithm should backtrack to `NSW` and skip over Tasmania. A backjumping algorithm using conflict sets defined this way is called **CONFLICT-DIRECTED BACKJUMPING** (trang 178).

The new conflict sets are computed as follows. The terminal failure of a branch always occurs because a variable's domain becomes empty, and that variable has a standard conflict set: in the example `SA` fails with conflict set (say) `{WA, NT, Q}`. We backjump to `Q`, and `Q` absorbs the conflict set from `SA` (minus `Q` itself) into its own direct conflict set, which is `{NT, NSW}`, giving the new set `{WA, NT, NSW}` — meaning there is no solution from `Q` onwards given the preceding assignment to `{WA, NT, NSW}`. Therefore we backtrack to `NT`, the most recent of these; `NT` absorbs `{WA, NT, NSW} − {NT}` into its own direct conflict set `{WA}`, giving `{WA, NSW}`. Now the algorithm backjumps to `NSW`, as we would hope. To summarize: let `Xj` be the current variable and `conf(Xj)` its conflict set; if every possible value for `Xj` fails, backjump to the most recent variable `Xi` in `conf(Xj)` and set

`conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}`

Conflict-directed backjumping takes the search back to the right point in the tree but does not prevent the same mistakes in another branch. **CONSTRAINT LEARNING** actually modifies the CSP by adding a new constraint induced from these conflicts (trang 179).

### 5.3 Local Search for Constraint Satisfaction Problems (trang 179–180)

Local-search algorithms (Section 4.3) turn out to be very effective in solving many CSPs. They use a **complete-state formulation**: the initial state assigns a value to every variable, and the successor function usually works by changing the value of one variable at a time. In the 8-queens problem the initial state might be a random configuration of 8 queens in 8 columns, and the successor function picks one queen and considers moving it elsewhere in its column; another possibility is to start with 8 queens one per column in a permutation of the 8 rows and generate a successor by having two queens swap rows (trang 179).

Local search for CSPs has already been seen: the application of hill climbing to the n-queens problem (page 112) and the application of `WALKSAT` (page 223) to satisfiability problems, which are a special case of CSPs. In choosing a new value for a variable the most obvious heuristic is to select the value that results in the **minimum number of conflicts** with other variables — the **MIN-CONFLICTS** heuristic (Figure 5.8, trang 180):

```
function MIN-CONFLICTS(csp, max-steps) returns a solution or failure
  inputs: csp, a constraint satisfaction problem
          max-steps, the number of steps allowed before giving up
  current ← an initial complete assignment for csp
  for i = 1 to max-steps do
      if current is a solution for csp then return current
      var ← a randomly chosen, conflicted variable from VARIABLES[csp]
      value ← the value v for var that minimizes CONFLICTS(var, v, current, csp)
      set var = value in current
  return failure
```

The initial state may be chosen randomly or by a greedy assignment process that chooses a minimal-conflict value for each variable in turn; the `CONFLICTS` function counts the number of constraints violated by a particular value, given the rest of the current assignment (trang 180). Figure 5.9 (trang 180) diagrams a two-step solution of an 8-queens problem using min-conflicts: at each stage a queen is chosen for reassignment in its column, the number of conflicts (here the number of attacking queens) is shown in each square, and the algorithm moves the queen to the min-conflict square, breaking ties randomly.

Min-conflicts is surprisingly effective for many CSPs, particularly when given a reasonable initial state; its performance is shown in the last column of Figure 5.5. Amazingly, on the n-queens problem, not counting the initial placement of queens, the runtime of min-conflicts is **roughly independent of problem size**: it solves even the **million-queens problem in an average of 50 steps** after the initial assignment. This observation was the stimulus for a great deal of 1990s research on local search and on the distinction between easy and hard problems (Chapter 7); roughly speaking, n-queens is easy for local search because solutions are densely distributed throughout the state space (trang 180).

Min-conflicts also works well for hard problems: it has been used to schedule observations for the Hubble Space Telescope, reducing the time taken to schedule a week of observations from **three weeks to around 10 minutes**. Another advantage of local search is that it can be used in an **online** setting when the problem changes — important in scheduling, where a week's airline schedule may involve thousands of flights and tens of thousands of personnel assignments and bad weather at one airport can render the schedule infeasible. Repairing the schedule with a minimum number of changes is easily done with a local search algorithm starting from the current schedule, whereas a backtracking search with the new set of constraints usually requires much more time and might find a solution with many changes (trang 180). A footnote adds that local search can easily be extended to CSPs with objective functions, applying all the techniques for hill climbing and simulated annealing (trang 179).

### 5.4 The Structure of Problems (trang 180–184)

The structure of the problem, as represented by the constraint graph, can be used to find solutions quickly; most of the approaches are very general and applicable to problems besides CSPs, such as probabilistic reasoning. "After all, the only way we can possibly hope to deal with the real world is to decompose it into many subproblems" (trang 180).

**Independent subproblems** (trang 181). Looking at Figure 5.1(b) with a view to identifying problem structure, one fact stands out: Tasmania is not connected to the mainland. Colouring Tasmania and colouring the mainland are therefore independent subproblems — any solution for the mainland combined with any solution for Tasmania yields a solution for the whole map. Independence can be ascertained simply by looking for **connected components** of the constraint graph: each component corresponds to a subproblem `CSPi`, and if assignment `Si` is a solution of `CSPi` then `∪i Si` is a solution of `∪i CSPi`. If each `CSPi` has `c` variables out of the total of `n`, where `c` is a constant, there are `n/c` subproblems each taking at most `d^c` work, so the total work is `O(d^c · n/c)`, which is **linear in `n`**; without decomposition the total work is `O(d^n)`, which is exponential in `n`. Concretely: dividing a Boolean CSP with `n = 80` into four subproblems with `c = 20` reduces the worst-case solution time from the lifetime of the universe to less than a second.

Completely independent subproblems are "delicious" but rare; in most cases the subproblems of a CSP are connected. The simplest case is when the constraint graph forms a **tree**: any two variables are connected by at most one path (Figure 5.10(a)). Any tree-structured CSP can be solved in time **linear in the number of variables**, by the following algorithm (trang 181–182):

1. Choose any variable as the root of the tree, and order the variables from the root to the leaves so that every node's parent in the tree precedes it in the ordering (Figure 5.10(b)); label the variables `X1, …, Xn` in order. Now every variable except the root has exactly one parent variable.
2. For `j` from `n` down to 2, apply arc consistency to the arc `(Xi, Xj)` where `Xi` is the parent of `Xj`, removing values from `DOMAIN[Xj]` as necessary.
3. For `j` from 1 to `n`, assign any value for `Xj` consistent with the value assigned for `Xi`, where `Xi` is the parent of `Xj`.

Two key points: after step 2 the CSP is **directionally arc-consistent**, so the assignment of values in step 3 requires **no backtracking** (see the discussion of k-consistency); and by applying the arc-consistency checks in reverse order in step 2, the algorithm ensures that any deleted values cannot endanger the consistency of arcs already processed. The complete algorithm runs in time **`O(nd^2)`** (trang 182).

**Cycle cutset and cutset conditioning** (trang 182–183). More general constraint graphs can be reduced to trees in two primary ways, one based on removing nodes and one based on collapsing nodes together. The first approach assigns values to some variables so that the remaining variables form a tree: in the constraint graph of Australia (Figure 5.11(a)), deleting South Australia makes the graph a tree (Figure 5.11(b)). This can be done (in the graph, not the continent) by fixing a value for `SA` and deleting from the domains of the other variables any values inconsistent with that choice; any solution for the CSP after `SA` and its constraints are removed will be consistent with the value chosen for `SA` (this works for binary CSPs, the situation being more complicated with higher-order constraints). In the general case the value chosen for `SA` could be wrong, so each value must be tried. The general algorithm is:

1. Choose a subset `S` from `VARIABLES[csp]` such that the constraint graph becomes a tree after removal of `S`; `S` is called a **CYCLE CUTSET**.
2. For each possible assignment to the variables in `S` that satisfies all constraints on `S`: (a) remove from the domains of the remaining variables any values inconsistent with the assignment for `S`, and (b) if the remaining CSP has a solution, return it together with the assignment for `S`.

If the cycle cutset has size `c`, the total runtime is `O(d^c · (n − c)d^2)`. If the graph is "nearly a tree" then `c` will be small and the savings over straight backtracking will be huge. In the worst case `c` can be as large as `(n − 2)`; finding the smallest cycle cutset is **NP-hard**, but several efficient approximation algorithms are known. The overall algorithmic approach is called **CUTSET CONDITIONING** and reappears in Chapter 14, where it is used for reasoning about probabilities (trang 182–183).

**Tree decomposition** (trang 183–184). The second approach constructs a **TREE DECOMPOSITION** of the constraint graph into a set of connected subproblems; each subproblem is solved independently and the resulting solutions are combined. Like most divide-and-conquer algorithms this works well if no subproblem is too large. Figure 5.12 (trang 184) shows a tree decomposition of the map-colouring problem into five subproblems. A tree decomposition must satisfy three requirements:

- Every variable in the original problem appears in at least one of the subproblems.
- If two variables are connected by a constraint in the original problem, they must appear together (along with the constraint) in at least one of the subproblems.
- If a variable appears in two subproblems in the tree, it must appear in every subproblem along the path connecting those subproblems.

The first two conditions ensure that all variables and constraints are represented in the decomposition; the third seems technical but simply reflects the requirement that any given variable has the same value in every subproblem in which it appears, enforced by the links joining subproblems in the tree. For example `SA` appears in all four of the connected subproblems in Figure 5.12 (trang 184).

To solve, each subproblem is solved independently; if any one has no solution, the entire problem has no solution. If all subproblems can be solved, a global solution is constructed by viewing each subproblem as a **"mega-variable"** whose domain is the set of all solutions for that subproblem — for example the leftmost subproblem in Figure 5.12 is a map-colouring problem with three variables and hence has **six** solutions, one of which is `{WA = red, SA = blue, NT = green}` — and then solving the constraints connecting the subproblems with the efficient algorithm for trees. The constraints between subproblems simply insist that the subproblem solutions agree on their shared variables: given the solution `{WA = red, SA = blue, NT = green}` for the first subproblem, the only consistent solution for the next subproblem is `{SA = blue, NT = green, Q = red}` (trang 184).

A given constraint graph admits many tree decompositions; in choosing one, the aim is to make the subproblems as small as possible. The **TREE WIDTH** of a tree decomposition is **one less than the size of the largest subproblem**, and the tree width of the graph itself is the minimum tree width among all its tree decompositions. If a graph has tree width `w` and the corresponding decomposition is given, the problem can be solved in time `O(n d^{w+1})`; hence CSPs with constraint graphs of bounded tree width are solvable in **polynomial time**. Unfortunately, finding the decomposition with minimal tree width is **NP-hard**, but heuristic methods work well in practice (trang 184).

### 5.5 Summary (trang 184)

The book's summary (trang 184):

- Constraint satisfaction problems (CSPs) consist of variables with constraints on them; many important real-world problems can be described as CSPs. The structure of a CSP can be represented by its constraint graph.
- Backtracking search, a form of depth-first search, is commonly used for solving CSPs.
- The **minimum remaining values** and **degree** heuristics are domain-independent methods for deciding which variable to choose next in a backtracking search; the **least-constraining-value** heuristic helps in ordering the variable values.
- By propagating the consequences of the partial assignments it constructs, the backtracking algorithm can greatly reduce the branching factor. **Forward checking** is the simplest method for doing this; **arc consistency** enforcement is a more powerful technique but can be more expensive to run.
- Backtracking occurs when no legal assignment can be found for a variable; **conflict-directed backjumping** backtracks directly to the source of the problem.
- Local search using the **min-conflicts** heuristic has been applied to CSPs with great success.
- The complexity of solving a CSP is strongly related to the structure of its constraint graph. Tree-structured problems can be solved in linear time; **cutset conditioning** can reduce a general CSP to a tree-structured one and is very efficient if a small cutset can be found; **tree decomposition** techniques transform the CSP into a tree of subproblems and are efficient if the tree width of the constraint graph is small.

## Số liệu & dữ kiện (Examples & data)

| Fact | Value | PDF page |
|---|---|---|
| Variables of the Australia map-colouring CSP | `WA, NT, Q, NSW, V, SA, T` (7 variables) | 167 |
| Domain of each variable | `{red, green, blue}` | 167 |
| Allowable pairs for `WA` and `NT` | 6 ordered pairs | 167 |
| A solution of the map-colouring CSP | `{WA=red, NT=green, Q=red, NSW=green, V=red, SA=blue, T=red}` | 167 |
| Complete assignments for maximum domain size `d` | `O(d^n)` | 168 |
| Domains of `Q1, …, Q8` in the 8-queens CSP | `{1,2,3,4,5,6,7,8}` | 168 |
| Scheduling constraint (Job1 takes 5 days, precedes Job3) | `StartJob1 + 5 ≤ StartJob3` | 168 |
| Cryptarithmetic puzzle | `TWO + TWO = FOUR`; `AllDiff(F,T,U,W,R,O)`; `X1, X2, X3` carries | 169 |
| Leaves of the naive CSP search tree | `n! · d^n` vs `d^n` complete assignments | 170 |
| Degree of `SA` / of the other Australia variables / of `T` | 5 / 2 or 3 / 0 | 173 |
| MRV speedup over simple backtracking | 3 to 3,000 times | 173 |
| Worst-case time of AC-3 | `O(n^2d^3)` | 175 |
| Time of AC-4 | `O(n^2d^2)` | 175 |
| Solving a strongly `n`-consistent CSP without backtracking | `O(nd)` | 176 |
| `atmost(10, PA1, PA2, PA3, PA4)`: domains `{3,4,5,6}` | unsatisfiable | 177 |
| Same constraint with domains `{2,3,4,5,6}` | values 5 and 6 deleted from each domain | 177 |
| Flight 271 / Flight 272 capacities | `[0, 165]` / `[0, 385]` | 177 |
| Combined constraint `Flight271 + Flight272 ∈ [420, 420]` | domains become `[135, 165]` and `[255, 385]` | 177 |
| Conflict set of `SA` in the example ordering | `{Q, NSW, V}` | 177 |
| Fixed ordering used in the chronological-backtracking example | `Q, NSW, V, T, SA, WA, NT` | 177 |
| Conflict-set update rule for conflict-directed backjumping | `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` | 179 |
| Min-conflicts on the million-queens problem | about 50 steps (excluding the initial assignment) | 180 |
| Min-conflicts on Hubble Space Telescope scheduling | three weeks → around 10 minutes | 180 |
| Independent components: work with `c` variables per component | `O(d^c · n/c)` vs `O(d^n)` | 181 |
| Boolean CSP `n = 80` split into four subproblems `c = 20` | from the lifetime of the universe to less than a second | 181 |
| Tree-structured CSP runtime | `O(nd^2)` | 182 |
| Cycle cutset of size `c`: total runtime | `O(d^c · (n − c)d^2)` | 183 |
| Worst-case size of a cycle cutset | `n − 2` | 183 |
| Solutions of the leftmost tree-decomposition subproblem (3 variables) | 6 | 184 |
| Tree width of a decomposition | one less than the size of the largest subproblem | 184 |
| Runtime for tree width `w` | `O(n d^{w+1})` | 184 |

**Figure 5.5 (trang 172)** — median number of consistency checks (over five runs) required to solve each problem. The OCR of this table loses the column alignment, so the cells are recorded as extracted rather than guessed:

| Problem | Tokens as extracted (column assignment not recoverable from the OCR) |
|---|---|
| 4-colouring, 50 US states | `>1,000K`, `>1,000K`, `<60`, `16` |
| n-Queens (all `n` from 2 to 50) | `>40,000K`, `13,500K`, `>40,000K`, `817K` |
| Zebra puzzle | `3,859K`, `351K`, `0.5K` |
| Random 1 | `415K`, `3K`, `26K`, `2K` |
| Random 2 | `942K`, `27K`, `771K`, `15K` |

Columns of Figure 5.5, left to right: simple backtracking, backtracking with MRV, forward checking, forward checking with MRV, and minimum-conflicts local search. The caption states that all entries except the two in the upper right are in thousands (K); numbers in parentheses mean no answer was found in the allotted number of checks; the first problem is a 4-colouring of the 50 states of the USA and the remaining problems are from Bacchus and van Run (1995), Table 1; the n-Queens entry counts the total checks to solve all n-Queens problems for `n` from 2 to 50; the last two are artificial random problems and **min-conflicts was not run on them**. The caption's conclusion: forward checking with the MRV heuristic is better on all these problems than the other backtracking algorithms, but not always better than min-conflicts local search (trang 172). [KHÔNG RÕ: the exact column of each extracted token cannot be recovered from the OCR — only the reading order is preserved.]

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **No polynomial-time algorithm** can decide consistency of a general CSP, because CSPs include 3SAT; arc consistency therefore **does not reveal every inconsistency** — `{WA = red, NSW = red}` is inconsistent but AC-3 does not find it (trang 175–176).
- **General nonlinear constraints on integer variables** have no solution algorithm at all; only linear integer constraints have special solution algorithms (trang 168).
- **Infinite domains** make enumeration of allowed combinations impossible, requiring a constraint language (trang 168).
- **Naive backtracking is uninformed** and hence weak on large problems; it needs the general-purpose heuristics of Sections 5.2.1–5.2.3 to be effective (trang 171–172).
- **Simple backjumping is redundant** in a forward-checking search or in a search using stronger consistency such as MAC: every branch pruned by backjumping is also pruned by forward checking (trang 178).
- **Backjumping alone cannot repair doomed branches**: in the `{WA = red, NSW = red}` example, `NT` has values consistent with the preceding assignment, so chrono/backjumping gives no useful target — conflict-directed backjumping is required (trang 178).
- **Constraint learning** changes the CSP itself by adding a new constraint induced from conflicts (trang 179).
- **Cycle cutset**: finding the smallest cutset is **NP-hard**, and in the worst case the cutset can be as large as `n − 2`, destroying the benefit (trang 183).
- **Tree decomposition**: finding the decomposition with minimal tree width is **NP-hard**; only bounded tree width gives polynomial time (trang 184).
- **The cutset/tree-decomposition reductions work cleanly for binary CSPs**; the situation is more complicated with higher-order constraints (trang 183).
- **Establishing `n`-consistency takes exponential time in `n`**, so the "solve with no backtracking" guarantee comes at an exponential price (trang 176).
- **Preference constraints** require optimisation rather than plain satisfaction; such CSPs are not covered further in the chapter (trang 169–170).
- **Min-conflicts** is a local search method: it is given `max-steps` and may return failure, i.e. it is not a systematic complete method (trang 180).
- **OCR errors corrected**: "p~roblem" → "problem"; "soluf on" → "solution"; "~~tructure" → "structure"; "problem-spec$c" → "problem-specific"; "AlldiSf"/"AlldzSf"/"Alldifl"/"Alldzf"/"Alldzfl" → `AllDiff`; "lorward" → "forward"; "chechng"/"checlung" → "checking"; "NS W"/"NSMT"/"NS W" → `NSW`; "Rirnnicu" → "Rimnicu"; "IVLA"/"IVA" → `WA`; "1JS'W"/"NS W" → `NSW`; "i~e" → "are"; "h~as" → "has"; "ge~erate" → "generate"; "w11"/"wrll" → "will"; "ba.cktraclung" → "backtracking"; "wa~" → "var"; "f~inction" → "function"; "1VP-hard"/"1VP" → "NP"; "&puzzle"/"%-puzzle" → 8-puzzle; "&queens"/"%queens"/"%queens" → 8-queens; "C;A" → "GA"; "S~ZE" → `SIZE`; "R~~~o~-S~~~c~~o~" → `RANDOM-SELECTION`; "M~r~TE" → `MUTATE`; "SU~IU~IO~(~~~, csp)" → `RECURSIVE-BACKTRACKING(assignment, csp)`; "~S~" → `csp`; "0(n2)" → `O(n^2)`; "O(dC . (n - c)d" → `O(d^c · (n − c)d^2)`; "O(ndW+')" → `O(n d^{w+1})`; "$'%" → `d^c`.

## Nguồn gốc (Provenance)

- **Source file**: `knowledge_base/raw/book/chapters/05_constraint_satisfaction.md` (AIMA 2nd edition, PDF pages 166–189 / book pages 137–160).
- **Scope read**: all 1089 lines of the raw file, from `## [trang 166]` to `## [trang 189]`, including all Notes and Exercises 5.1–5.13.
- **Pseudocode reproduced from the book**: Figure 5.3 (`BACKTRACKING-SEARCH` / `RECURSIVE-BACKTRACKING`), Figure 5.7 (`AC-3` / `REMOVE-INCONSISTENT-VALUES`), Figure 5.8 (`MIN-CONFLICTS`).
- **Figures/tables described or reproduced**: Figure 5.1 (Australia map and constraint graph), Figure 5.2 (cryptarithmetic and constraint hypergraph), Figure 5.4 (part of the backtracking search tree), Figure 5.5 (performance comparison, see the OCR caveat above), Figure 5.6 (forward-checking progress), Figure 5.9 (two-step min-conflicts solution), Figure 5.10 (tree-structured CSP and its linear ordering), Figure 5.11 (removing `SA` turns the graph into a tree), Figure 5.12 (a tree decomposition into five subproblems).
- **Symbols preserved**: `X1, …, Xn`, `C1, …, Cm`, `Di`, `{Xi = vi, Xi = vj, …}`, `WA ≠ NT`, `SA ≠ NSW`, `StartJob1 + 5 ≤ StartJob3`, `AllDiff(F,T,U,W,R,O)`, `atmost(10, PA1, PA2, PA3, PA4)`, `Flight271 ∈ [0, 165]`, `Flight272 ∈ [0, 385]`, `Flight271 + Flight272 ∈ [420, 420]`, `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}`, `O(d^n)`, `O(n^2)`, `O(d^2)`, `O(n^2d^3)`, `O(n^2d^2)`, `O(nd)`, `O(d^c · n/c)`, `O(nd^2)`, `O(d^c · (n − c)d^2)`, `O(n d^{w+1})`.
- **Unclear / incomplete data**: Figure 5.5's column alignment is destroyed in the OCR (documented above); the OCR of the `REPRODUCE`-like table lines and of the AC-3 queue variable names was partially corrupt but recoverable; the exact letters of the cryptarithmetic column-sum constraints are only partly legible (the auxiliary carry variables `X1, X2, X3` are clear, the per-column inequalities are not), so only the structure is reported.

## Chủ đề liên quan (Related)

- [03_solving_problems_by_searching.md](03_solving_problems_by_searching.md) — depth-first search, incremental successor generation, commutative problems, the 8-queens formulations.
- [04_informed_search.md](04_informed_search.md) — local search, hill climbing, simulated annealing, n-queens and the million-queens remark.
- Chapter 7, "Logical Agents" (raw: `07_logical_agents.md`) — 3SAT as a Boolean CSP; easy and hard problem instances; `WALKSAT`.
- Chapter 10, "Knowledge Representation" (raw: `10_knowledge_representation.md`) — truth maintenance systems and dependency-directed backtracking.
- Chapter 14, "Probabilistic Reasoning" (raw: `14_probabilistic_reasoning.md`) — cutset conditioning applied to probabilistic inference.
- Chapter 16, "Making Simple Decisions" (raw: `16_making_simple_decisions.md`) — optimisation with constraints and preferences.
- Shared contributions: [glossary](../_contrib/glossary_g2.md), [facts](../_contrib/facts_g2.md), [coverage](../_contrib/coverage_g2.md).
