---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [lớp dễ giải, Schaefer, Horn, 2-SAT, SLUR, q-Horn, autarky, minimally unsatisfiable, BDD, ZDD, BMD, ADD]
last_processed: 2026-12-10
---

# Topic 04 — Tractable Classes and Binary Decision Diagrams (Lớp dễ giải và BDD)

## Bản đồ tiết mục (Section map)

| § | Title | Pages |
|---|---|---|
| 1.19 | Classes of easy expressions | 31–35 |
| 1.20 | Binary Decision Diagrams | 35–36 |

## Tóm tắt

Section 1.19 lists polynomial-time classes but insists that recognising membership is a separate problem: "for some classes the recognition step is unnecessary and for some it is necessary but not known to be tractable" (trang 31). Readers might expect few such classes because of "the famous dichotomy theorem of Schaefer (250)", but this is not so: Schaefer's scheme covers only classes "recognised in log space", so q-Horn, extended Horn, CC-balanced and SLUR fall outside it (trang 31). Section 1.20 presents BDDs as a non-repetitive representation of the search space, for a while "considered to be the best way to handle some problems that are rooted in real applications" such as circuit design, testing and verification (trang 35). The list comes with a warning: "none of the classes above covers a significant proportion of unsatisfiable expressions", and most polynomial-time classes with clauses of three or more literals are strongly biased toward satisfiable or toward unsatisfiable expressions (trang 34).

## Nội dung chi tiết

**2-SAT and Horn (trang 31–32).** A two-literal clause encodes two inferences: `(x ∨ y)` gives "if x is 0 then y is 1" and vice versa (trang 31). An implication graph records them; a cycle through complementary literals proves no model exists, and otherwise depth-first search yields one, "which amounts to applying unit propagation" — full algorithm (103) (1976), linear time (23) (1979) (trang 31–32). Horn expressions have at most one positive literal; `(¬v1 ∨ ¬v2 ∨ v)` expresses `v1 ∧ v2 → v`, tying the class to Logic Programming, though "the notion of causality is generally lost" in translation (trang 32). Every satisfiable Horn expression has a unique minimum model — the intersection of all models — found by unit propagation on positive literals then assigning 0 to the rest; see (159) (1982), (97) (1984), (259) (1990) (trang 32). Renameable Horn was recognised and solved in linear time by (195) (1978) and (22) (1980) (trang 32).

**Linear-programming relaxations (trang 32).** With CNF as a `(0, ±1)` matrix, satisfiability becomes Integer Programming; suitable structure relaxes to an LP, is solved, and non-integer values are rounded (trang 32). Extended Horn was introduced by Chandru and Hooker (57) (1991) using a theorem of Chandrasekaran (56) (1984) — unit propagation, unassigned variables set to 1/2, then rounding by matrix multiplication — but "the problem of recognising an expression as extended Horn is not known to be solved in polynomial time" (trang 32). CC-balanced expressions (67) (1994), motivated by the question of when LP relaxations have integer solutions, are both recognisable and solvable in linear time (trang 32).

**SLUR and q-Horn (trang 32–33).** Horn, renameable Horn, extended Horn, CC-balanced and others are subsumed by **SLUR** (Single Lookahead Unit Resolution) (252) (1995), "defined based on an algorithm rather than on properties of expressions": the algorithm selects variables sequentially and arbitrarily with one-level lookahead under unit propagation in both directions and "gives up" if no model appears, so an expression is SLUR if it never gives up for any variable order, which avoids recognition; the apparent quadratic cost becomes linear when both propagation calls alternate (trang 32–33). **q-Horn** (39; 42) (1990) came from Operations Research and was for years thought "the largest, succinctly expressed class of polynomial time solvable expressions", measured by the satisfiability index (40) (1994) (trang 33). Columns may be negated and permuted and rows permuted so the matrix splits into four quadrants — northeast all 0s, northwest a Horn expression, southeast a 2-SAT expression, southwest no +1s — and a model is found in linear time by solving the Horn quadrant, cancelling satisfied southern rows and solving the 2-SAT quadrant (trang 33). An expression is q-Horn iff its index is at most 1, classes with index above `1 + 1/n^ǫ` are NP-complete, and SLUR and q-Horn are incomparable (113) (2003) (trang 33).

**Autarkies, matched, nested (trang 33–34).** An autarky satisfies all clauses it affects — a pure literal is one — so applying it preserves satisfiability; a formula with matrix `A` has a linear autarky `x ∈ Q^n, x ≠ 0` if `Ax ≥ 0`, found in polynomial time (187) (2000), and van Maaren (284) (2000) showed linear autarkies include q-Horn yet are incomparable with SLUR (trang 33). Matched expressions (275) (1984) have a total matching in the clause-variable bipartite graph, "are always satisfiable and are trivially solved", and are incomparable with q-Horn and SLUR though far more common on random expressions (113) (2003) (trang 34). Nested satisfiability, inspired by Lichtenstein's planar satisfiability (197) (1982) and studied in (185) (1990), forbids overlapping clauses: a clause straddles another if one of its literals' indices lies strictly between two of the other's, and two clauses overlap if they straddle each other (trang 34). A nested expression holds at most `2m + n` literals, so none with `k`-literal clauses is nested unless `m/n < 1/(k−2)`; it is solved by dynamic programming rather than unit propagation, and whether indices can be permuted into nested form in linear time "appears to be open" (extension in (143) (1993)) (trang 34).

**Unsatisfiable classes (trang 34–35).** Minimally unsatisfiable expressions need at least `n + 1` clauses (9) (1986), with every variable occurring both positively and negatively; the class is solved in `n^{O(k)}` when clauses exceed variables by a fixed constant `k` (180) (1999), improved by Szeider to `O(2^k)n^4` (271) (2003) and generalised by Kullmann (188) (2003) (trang 34). A CNF expression is k-BRLR if all resolvents have at most `k` literals or the null clause is derivable from such resolvents; it is solved in `2^k(n choose k)` (trang 35). Semidefinite programming "is biased toward verifying unsatisfiability and this accounts for the success of this approach" (trang 35).

**Binary decision diagrams (trang 35–36).** A BDD is a DAG representation of a truth table: non-leaf vertices labelled by variables with two out-edges labelled 0 and 1, and two leaves labelled 1 and 0, so a root-to-1 path is a model (trang 35). No subproblem is represented more than once, unlike "the tree-like search spaces of DPLL implementations of the 1980s"; but every path must obey the same variable ordering, so a BDD need not be minimal, and repeated conjoining "may create outragiously large intermediate BDDs even though the final BDD is small" (trang 35). By the late 1990s DPLL advances gave DAG search with dynamic variable ordering, improving performance over BDDs in some cases (trang 35). BDDs were introduced in (193) (1959) on the Shannon expansion, publicized in (43) (1976) and (10) (1978), and became most useful with Bryant's reduced ordered BDDs (48; 49) (1986, 1992) and their implementation (44) (1990), which supports subproblem sharing (trang 36). Operations: existential quantification `f|v=0 ∨ f|v=1`; **restrict** (72) (1990) pruning paths false in a constraint; **constrain**, or generalized cofactor, (73) (1990) removing a BDD while enlarging others under a distance `d(x,y) = Σ 2^{n−i}·((xi + yi) mod 2)`; and restrict-based minimisations in (151) (1997) (trang 36). Variants: symbolic model checking (52; 209) (1992), though SAT-based Bounded Model Checking (35) (1999) "can sometimes achieve even better results"; the **ZDD** (214) (1993), dropping a vertex whose 1-edge points to the 0-leaf, used for irredundant DNFs (74) (1993), essential prime implicants (71) (1994), factorisation (215) (1996) and decomposition (162) (2001); the **BMD** for multiplication (50) (1995); the **ADD** with real-valued leaves (24) (1993), used for MOS delay (208) (2001); and the **XDD** for XOR equations (trang 36). "Many other varieties of BDD have been proposed but there is not enough space to mention them all" (trang 36).

## Mốc thời gian & số liệu

| Year | Item | Page |
|---|---|---|
| 1976 / 1979 | 2-SAT (103); linear time (23) | 31–32 |
| 1978 / 1980 / 1982 | Renameable Horn (195); (22); Horn (159) | 32 |
| 1984 / 1990 / 1991 | Matching (275); q-Horn (39; 42), Horn (259); extended Horn (57) | 32–34 |
| 1993 / 1994 / 1995 | ZDD (214); index (40), CC-balanced (67); SLUR (252) | 33, 36 |
| 1959 / 1976 / 1986 | BDD (193); publicised (43); ROBDD (48; 49) | 36 |
| 1990 / 1992 / 1999 | restrict and constrain (72; 73); model checking (52; 209); BMC (35) | 36 |
| 2000 / 2003 | linear autarkies (187; 284); Szeider (271), Kullmann (188) | 33–34 |

Numbers: `n + 1` clauses (trang 34); `O(2^k)n^4` (trang 34); `2m + n` literals (trang 34); `2^k(n choose k)` (trang 35); `1 + 1/n^ǫ` (trang 33).

## Ngoại lệ & cảnh báo

- The chapter gives a "full algorithm … in (103) (1976)" and a linear-time one in (23) (1979); both are needed (trang 31–32).
- `[KHÔNG RÕ: "restrict (72) (1990)" và "constrain (73) (1990)" cùng do Coudert et al., cùng năm; văn bản không phân biệt rõ hai bài]` (trang 36).
- Existential quantification is printed with subscripts the extraction flattens, so `f|v=0 ∨ f|v=1` is a reconstruction (trang 36).
- The BDD variant list is explicitly non-exhaustive (trang 36).
- The `2m + n` bound and its consequence for `k`-literal clauses are stated as a consequence, not proved, in the chapter (trang 34).

## Nguồn gốc

Chapter 1, sections 1.19 and 1.20, pages 31–36. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 31]`–`## [trang 36]`.

## Chủ đề liên quan

- [Topic 03 — DPLL, resolution and solver refinement](03-dpll-resolution-and-solver-refinement.md).
- [Topic 05 — Probabilistic analysis, thresholds and local search](05-probabilistic-analysis-thresholds-and-local-search.md).
- [Topic 06 — Optimization, relaxations, extensions and applications](06-optimization-relaxations-extensions-and-applications.md).
- [Glossary: terminology](../glossary.md).
