---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [DPLL, resolution, proof complexity, clause learning, VSIDS, watched literals, upper bounds, Shannon expansion]
last_processed: 2026-12-10
---

# Topic 03 — DPLL, Resolution and the Refinement of SAT Solvers (DPLL, resolution và tinh chỉnh solver)

## Bản đồ tiết mục (Section map)

| § | Title | Pages |
|---|---|---|
| 1.14 | Application of logic to circuits | 22–23 |
| 1.15 | Resolution | 23–25 |
| 1.16 | The complexity of resolution (Urquhart) | 25–27 |
| 1.17 | Refinement of resolution-based SAT solvers | 27–29 |
| 1.18 | Upper bounds (Speckenmeyer) | 29–31 |

## Tóm tắt

The main line runs from Shannon's 1940 splitting expansion, through Davis-Putnam elimination and DPLL splitting, to clause learning. Shannon's `f(x1,...,xn) = x1·f(1,x2,...,xn) + x′1·f(0,x2,...,xn)` is named "the basic splitting operation of DPLL algorithms" and the foundation of Binary Decision Diagrams (trang 22). Modern speed-ups come from better variable choice, earlier pruning, and a DAG-like instead of tree-like search space (trang 27).

The family's limit is proof-theoretic: a DPLL run reporting unsatisfiability yields a binary "semantic tree" whose leaves falsify clauses, and that tree converts into a tree-resolution refutation, so tree-resolution lower bounds bound DPLL running time "no matter what strategies are employed for the order of variable elimination" (trang 25–26).

## Nội dung chi tiết

**From circuits to consensus (trang 22–23).** Shannon (264) (1940) used `+` for *or* and `·` for *and*, and derived DNF/CNF canonical forms plus simplification laws (trang 22). In `x·y + x′·z = x·y + x′·z + y·z` the term `y·z` is the *consensus*, and "the dual of the last operation amounts to adding a propositional resolvent to a CNF clause set"; the first two operations are subsumption (trang 23). Archie Blake introduced consensus in his 1937 thesis (36) and showed DNFs are not minimal unless consensus is impossible; it was rediscovered by Samson and Mills (1954) and Quine (1955), then Quine (1959) and McCluskey (1959) turned two-level minimisation into a covering problem — "perhaps the first confrontation with complexity issues", at cost `O(3^n/√n)` (trang 23).

**Resolution and DPLL (trang 23–25).** The Davis-Putnam 1958 NSA manuscript (90) named the four essentials of DPLL — the one-literal/unit-clause rule, the affirmative-negative/pure-literal rule, elimination of atomic formulas (ground resolution), and splitting, "called in the manuscript 'the rule of case analysis'" (trang 23–24). Because ground resolution "used too much RAM, which was quite limited in those days", Logemann and Loveland substituted recursive 0/1 assignment, giving DPLL (89) (1962) (trang 24). Robinson lifted resolution to the Skolem form (1963, 1965), "a landmark result" (trang 24). Tseitin's extension rule (1968) may append `z ⇔ f(a,b,...)` with fresh `z`, which "can result in polynomial size refutations for problems that have no polynomial size refutations without extension" — the pigeonhole formulas — and gives a linear-time CNF translation with constant-factor blow-up (trang 24–25).

**Complexity of resolution (trang 25–27).** From `A ∨ l` and `B ∨ ¬l` infer `A ∨ B`; a refutation of `Σ` is a proof of the empty clause, and trees versus sequences are distinguished as "tree resolution" versus "resolution" (trang 25). Semantic trees, "an idea introduced by Robinson (245) and Kowalski and Hayes (186)", convert into tree refutations (trang 25–26). Tseitin (1968) showed that for all `n > 0` there are contradictory `Σn` with `O(n²)` clauses of at most four literals whose smallest tree refutation has `2^Ω(n)` leaves, on `n × n` grids; he also proved lower bounds for *regular* resolution (trang 26). Galil (1977) proved a truly exponential lower bound for regular resolution on expanders `En` with `O(n)` clauses (trang 26). Haken (1985) proved `2^Ω(n)` lower bounds for the pigeonhole clauses `PHCn` — an injective map from `{1,...,n+1}` into `{1,...,n}`, i.e. `n+1` clauses of `n` literals plus `O(n³)` two-literal clauses (trang 26). Urquhart (1987) adapted the argument to expander clauses; Chvátal and Szemerédi (1988) proved that for `k ≥ 3` with `c2^{−k} ≥ 0.7`, random `cn` clauses of size `k` over `n` variables are unsatisfiable with resolution complexity at least `(1+ǫ)^n` (trang 26–27). These proofs bound size via *width* (`w(Σ)`, `w(Σ⊢0)`), and Ben-Sasson and Wigderson unified them as `S(Σ) = exp(Ω((w(Σ⊢0) − w(Σ))²/|V|))` (trang 27); the tree-versus-general separation became truly exponential via Ben-Sasson, Impagliazzo and Wigderson (33) on pebbling problems (trang 27). Since tree resolution may re-prove clauses and DPLL discards branch information, storing it as clauses — "clause learning" — gives dramatic speed-ups (Beame, Kautz and Sabharwal (31)) (trang 27).

**Refinements (trang 27–29).** DPLL shipped with the pure-literal and unit-clause rules, but "variable choices in case no unit clauses or pure literals exist were undefined", so extensions were analysed from the 1980s on: shortest-clause rule (59; 63) (1990), linear autarkies (284) (2000), majority rule (58) (1986), probe-order backtracking (238) (1997), a greedy heuristic (134; 169) (2003) (trang 28). Jeroslow and Wang (163) (1990) weight literals by `Σ 2^{−|C|}`; Böhm (1992) and Freeman (1995) balance the estimated search-space sides; activity led to DLIS in GRASP (204) and VSIDS in Chaff (223), and "most recent DPLL based SAT solvers use variations of the VSIDS branching heuristic" (trang 28). Stålmarck's **Prover** (1992) used breadth-first lookahead limited to about 2 levels; Chaff used depth-first lookahead — "generally called restarts" — which also lets cached non-unit inferences be applied and the cache cleared (trang 28–29). Conflict analysis identifies the variables `Vs` responsible for a falsified node and collapses the path to them, i.e. non-chronological backtracking (204) (1996) (trang 29); the same analysis saved as a clause lets backtracking fire immediately on a matching partial assignment, and "its power comes from turning what would be a tree-like search space into a DAG-like search space" (trang 29). The most important data structure is the one supporting the watched literal (223) (trang 29).

**Worst-case upper bounds (trang 29–31).** Enumeration costs `O(2^n|φ|)`, with `m` clauses and `l` literals as further parameters (trang 29). The first non-trivial bound `O(α_n^k·|φ|)`, from a Fibonacci-like recursion `T(n) = T(n−1) + … + T(n−k+1)`, gives `α3 ≥ 1.681`, `α4 ≥ 1.8393`, `α5 ≥ 1.9276`; the algorithm splits on a shortest clause and uses *autark* subassignments (trang 29–30). For `k = 3` case analysis improved this to `1.497` (trang 30). From (85) the best deterministic `k`-SAT algorithms run in `O((2 − 2/(k+1))^n)` — `O(1.5^n)`, `O(1.6^n)`, `O(1.666...^n)` for 3, 4, 5 literal clauses — by derandomising a multistart random walk over covering codes, and `k = 3` improves to `O(1.473^n)`, "currently the best bound for deterministic 3-SAT solvers" (trang 30). Probabilistically, Paturi-Pudlak-Zane needs `r = 2^{n(1−1/k)}` rounds and resolvent augmentation improves the base to 1.36406, 1.49579, 1.56943 for `k = 3, 4, 5` (trang 30); Schöning's algorithm, extending Papadimitriou's random walk (229), needs `O(λ(2(k−1)/k)^n)` rounds for error `e^{−λ}`, with bases 1.3334, 1.5, 1.6 (trang 30–31), and Iwama and Tamaki reach `O(1.324^n)` for `k = 3` (trang 31). For unrestricted clause length the best deterministic bound is `O(2^{n(1−1/log(2m))})` by Dantsin and Wolpert, derandomising Schuler (trang 31).

## Mốc thời gian & số liệu

| Year | Result | Page |
|---|---|---|
| 1937 / 1940 | Blake's consensus (36); Shannon's expansion (264) | 22–23 |
| 1954 / 1955 / 1959 | Samson-Mills; Quine; Quine and McCluskey | 23 |
| 1960 / 1962 | Davis-Putnam (91); DPLL (89) | 24 |
| 1963, 1965 | Robinson (243; 244) | 24 |
| 1968 | Tseitin: extension rule, `2^Ω(n)` tree bounds | 24–26 |
| 1971 / 1977 | Cook (68); Galil (117) | 25–26 |
| 1985 / 1987 / 1988 | Haken (135); Urquhart (282); Chvátal-Szemerédi (64) | 26–27 |
| 1996 / 2001 | GRASP (204); Chaff VSIDS and watched literals (223) | 28–29 |

## Ngoại lệ & cảnh báo

- The OCR prints `O((2 − 2 k + 1)n)` (trang 30); the companion values 1.5/1.6/1.666 fix the intended `(2 − 2/(k+1))^n`.
- Haken's year appears only in the bibliography; the running text gives the bare citation `(135)` (trang 26) `[KHÔNG RÕ: năm 1985 lấy từ thư mục, không nêu trong thân bài]`.
- "Currently the best bound" (trang 30) is the chapter's own present tense; nothing in the excerpt updates it after 2006.
- Width lower bounds are attributed collectively to Tseitin, Galil, Haken and Urquhart, but only Ben-Sasson and Wigderson state the general bound (trang 27).
- The four DPLL rules are printed on trang 24; later cross-references say "described on Page 24" (trang 28).

## Nguồn gốc

Chapter 1, sections 1.14–1.18, pages 22–31; Sections 1.16 and 1.18 are credited to Alasdair Urquhart and Ewald Speckenmeyer (trang 25, 29). Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 22]`–`## [trang 31]`.

## Chủ đề liên quan

- [Topic 04 — Tractable classes and BDDs](04-tractable-classes-and-bdds.md).
- [Topic 05 — Probabilistic analysis, thresholds and local search](05-probabilistic-analysis-thresholds-and-local-search.md).
- [Skill: trace-sat-algorithm-lineage](../../skill_set/trace-sat-algorithm-lineage/SKILL.md).
- [Facts and data](../facts_and_data.md).
