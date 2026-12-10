---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [MAX-SAT, MAX-2-SAT, semidefinite programming, pseudo-Boolean, QBF, Q-resolution, ứng dụng công nghiệp, model checking]
last_processed: 2026-12-10
---

# Topic 06 — MAX-SAT, Relaxations, Extensions and Applications (MAX-SAT, nới lỏng, mở rộng và ứng dụng)

## Bản đồ tiết mục (Section map)

| § | Title | Pages |
|---|---|---|
| 1.14 | Application of logic to circuits | 22–23 |
| 1.20 | Binary Decision Diagrams (model checking, BMC) | 35–36 |
| 1.24 | Maximum Satisfiability (Zhang) | 47–48 |
| 1.25 | Nonlinear formulations (Anjos) | 48–53 |
| 1.26 | Pseudo-Boolean Forms | 53–54 |
| 1.27 | Quantified Boolean formulas (Kleine Büning) | 54–56 |

## Tóm tắt

Applications appear in the chapter as justifications rather than as a separate section: relay circuits (trang 22), circuit design, testing and verification (trang 35), symbolic and Bounded Model Checking (trang 36), Computer Science and Electrical Engineering (trang 47), VLSI, statistics, economics, graph theory and scheduling (trang 53) — consistent with the claim that problems from neighbouring fields "typically have multiple translations to Satisfiability" (trang 7).

The four technical sections move outward from SAT. MAX-SAT asks for the assignment satisfying the most clauses; it is NP-complete even for MAX-2-SAT, and there is "no polynomial time approximation scheme for MAX-SAT unless P = NP" (trang 47). Section 1.25 builds continuous, mostly semidefinite relaxations. Section 1.26 treats pseudo-Boolean functions and posiforms. Section 1.27 extends to quantified Boolean formulas, where QSAT is PSPACE-complete (trang 54).

## Nội dung chi tiết

**MAX-SAT and MAX-2-SAT (trang 47–48).** Methods divide into approximation algorithms, branch-and-bound, and translation of MAX-SAT into SAT (trang 47). Bounds are stated in the length `L` (number of literals), the clause count `m` and the variable count `n`; the best are `O(L2^{m/2.36})` and `O(L2^{L/6.89})`, and whether exact algorithms can reach `O(L2^n)` "has been open and of great interest" (trang 47). A branch-and-bound algorithm achieves `O(b2^n)`, where `b` is the maximum number of occurrences of a variable, "typically b ≃ L/n" (trang 48). Notable implementations are due to Wallace and Freuder (in Lisp) (288) (1996), Gramm (127) (1999), Borchers and Furman (38) (1999, in C and publicly available), Zhang, Shen and Manyà (296) (2003) and Zhao and Zhang (297) (2004) (trang 48). MAX-2-SAT matters because Maximum Cut, Independent Set and other NP-complete problems reduce to it naturally; bounds improved from `O(m2^{m/3.44})` (26) (1999) to `O(m2^{m/2.88})` (227) (2000) and `O(m2^{m/5})` (128) (2003) (trang 48).

**Nonlinear formulations (trang 48–53).** These rest on lift-and-project — constructing tractable continuous relaxations of binary optimisation — dating at least to Lovász's theta function (200) (trang 48). LP hierarchies include lift-and-project by Balas, Ceria and Cornuéjols (25), reformulation-linearisation by Sherali and Adams (266) and matrix cuts by Lovász and Schrijver (201); the Lasserre hierarchy uses semidefinite relaxations (189; 190), and Laurent (191) showed Lasserre is the tightest of the three (trang 48–49). A σ-approximation satisfies at least proportion σ of clauses: Johnson (166) gave the first MAX-SAT approximation, a 1/2-approximation by setting variable `i` to 1 with probability `πi` (trang 49). Håstad (144) proved that unless P=NP there is no `(21/22 + ǫ)`-approximation for MAX-2-SAT and no `(7/8 + ǫ)`-approximation for MAX-SAT (trang 49). Goemans and Williamson (122) gave an SDP-based 0.87856-approximation for MAX-2-SAT by random hyperplane rounding; Feige and Goemans (104) improved it to 0.931 with triangle inequalities and rotated vectors; Karloff and Zwick (171) generalised to MAX-k-SAT, Halperin and Zwick (136) approached the 7/8 bound for MAX-4-SAT, and Asano and Williamson (21) reached 0.7846 for general MAX-SAT (trang 49–50). For decision SAT, the first SDP approach is the **Gap relaxation** of de Klerk, van Maaren and Warners (95; 94), inspired by Goemans-Williamson and by elliptic approximations (283): a SAT formula becomes the search for a ±1 vector in an intersection of ellipsoids, relaxed to an SDP; it characterises unsatisfiability for 2-SAT and satisfiability for covering problems such as mutilated chessboard and pigeonhole instances (trang 50). Higher liftings index rows by subsets of variables; the Lasserre relaxation `QK−1` characterises satisfiability at `K = n` but has exponential dimension, motivating partial liftings such as `R3` (18), which proves unsatisfiability when infeasible and satisfiability when a feasible matrix of rank at most 3 exists, with `R2` (16) between the Gap relaxation `R1` and `R3` (trang 50–51). Computationally, SDP without branching "can successfully prove (without branching) the unsatisfiability of the hgen8 instances, one of which was the smallest unsatisfiable instance that remained unsolved during the SAT competitions of 2003 and 2004" (trang 51). A second route is van Maaren and van Norden's sum-of-squares approach (285; 286): the aggregate clause polynomial is non-negative on `{−1,1}^n` and equals the number of unsatisfied clauses, so MAX-SAT is its minimisation, and different monomial bases give the relaxations SOSGW, SOSp, SOSap, SOSt and SOSpt, with SOSGW the dual of Goemans-Williamson and SOSpt best in preliminary tests (trang 51–52). An SDP with a `14pq` matrix and `23pq − 1` linear equalities characterises unsatisfiability of Tseitin instances on `p × q` toroidal grids (19) (trang 52–53).

**Pseudo-Boolean forms (trang 53–54).** A pseudo-Boolean function maps `Bn` to the reals; the link to binary optimisation goes back at least to Hammer and Rudeanu (140) (1968), with impact on VLSI design (27), maximum satisfiability (172), clustering (242), economics (141), graph theory (233) and scheduling (trang 53). Every such function is a unique multilinear polynomial and may also be written in **posiform** — products of literals with non-negative coefficients — where minimising is essentially maximising the number of zero terms, so SAT becomes testing whether a posiform's minimum equals its constant term (trang 53). Optimisation reduces in polynomial time to the quadratic case (246) (1972); the basic algorithm dates to (139; 138) (1963) and (140) (1968), with fixed-parameter tractability in (75) (1990), roof duality in (137) (1984), the DDT algorithm in (41) (1989), and a Gröbner-basis variant modulo 2 in (66) (1996) whose derivation count is polynomially bounded and "cannot be much greater than, and may sometimes be far less than, the minimum number needed by resolution" (trang 53–54). Solvers include OPBDP (29) (1995), PBS (14) (2002) → PBS4 (12) (2005), Galena (55) (2003) and Pueblo (265) (2006); (101) (2006) argues that translating linear constraints into CNF and using a conventional SAT solver is viable, perhaps best "when problems are modeled with many clauses and a few pseudo-Boolean contraints" (trang 54).

**Quantified Boolean formulas (trang 54–56).** QBF adds `∃` and `∀`; `∀xφ` is true iff `φ` holds for both values of `x`, `∃xφ` iff for some value, and with free variables `ψ` is satisfiable if some assignment makes it true; the problem is QSAT (trang 54). Most research uses prenex form `Q1x1 ... Qnxnφ` with matrix `φ`, giving QCNF and Q3-CNF (trang 55). QSAT is PSPACE-complete (212) and formulas with a fixed number of alternations relate to the polynomial-time hierarchy (211); the satisfiability problem for prefix types `Σk`/`Πk` is `Σ^P_k`/`Π^P_k`-complete (268; 292), and since PSPACE = NPSPACE (249) almost all QBF problems are in PSPACE (trang 55). A dichotomy theorem for QBF (250) puts quantifier classes over Horn, anti-Horn, 2-CNF or XOR-CNF constraints in P and the rest in PSPACE-complete; Q2-CNF has a linear-time algorithm (23) and QHORN's best algorithm needs `O(r·n)` steps with `r` universal variables (182) (trang 55–56). Not everything stays polynomial: equivalence for quantified Horn is coNP-complete (183), and satisfiability for quantified FBDDs is PSPACE-complete (70) (trang 56). **Q-resolution** extends resolution: Q-unit-resolution (174) was generalised to Q-resolution (182), resolving only over complementary pairs of existential or free variables with careful handling of universal literals; it is refutation complete and sound for QCNF, and also for QHORN and QEHORN (173) (trang 56). A set of Boolean functions `fy` is a **satisfiability model** if substituting `fy` for each existential `y` (over its dominating universals) makes the formula true; quantified Horn formulas have such models built from constants or conjunctions of variables, and Q2-CNF models are constants or a literal (184); **equivalence models** instead make the result logically equivalent to the original, and monotone equivalence models for quantified Horn yield an `O(r·n)` transformation into an equivalent existentially quantified Horn formula (51) (trang 56).

## Mốc thời gian & số liệu

| Year | Item | Page |
|---|---|---|
| 1963 / 1968 / 1972 | Pseudo-Boolean algorithm (139; 138); Hammer-Rudeanu (140); quadratic reduction (246) | 53 |
| 1984 / 1989 / 1990 / 1996 | Roof duality (137); DDT (41); FPT (75); Gröbner (66) | 53–54 |
| 1995 / 2002 / 2003 / 2005 / 2006 | OPBDP (29); PBS (14); Galena (55); PBS4 (12); Pueblo (265) | 54 |
| 1998 / 2000 / 2003 | MAX-SAT bounds (26); (227); (128) | 48 |
| 1995 / 2001 | 0.87856 MAX-2-SAT (122); Håstad (144) | 49 |
| 2003 / 2004 | Gap relaxation (95; 94), R3 (18); hgen8 at SAT competitions | 50–51 |
| 1988 / 1995 | Q-unit-resolution (174); Q-resolution (182) | 56 |

Numbers: 0.87856, 0.931, 0.7846 (trang 49–50); 1/2, 21/22, 7/8 (trang 49); `O(L2^{m/2.36})`, `O(L2^{L/6.89})`, `O(b2^n)` (trang 47–48); `O(m2^{m/5})` (trang 48); `14pq`, `23pq − 1` (trang 52).

## Ngoại lệ & cảnh báo

- `[KHÔNG RÕ: mốc 1979 cho Lovász's theta function (200) chỉ suy ra từ thư mục, không nêu trong thân bài]` (trang 48).
- The hgen8 result concerns the SDP approach *without branching* and the 2003–2004 SAT competitions (trang 51).
- `[KHÔNG RÕ: "coNP" bị trích xuất thành "⌋oNP" ở tr.55–56]`.
- MAX-SAT bounds mix parameters `L`, `m`, `n`, `b`; the chapter itself notes `b ≃ L/n` (trang 47–48).
- The QBF dichotomy cites (250), the same reference as Schaefer's propositional dichotomy; the quantified proof is not restated (trang 55).

## Nguồn gốc

Chapter 1, sections 1.24–1.27, pages 47–56, with application material from sections 1.14 (trang 22) and 1.20 (trang 36). Section 1.24 is credited to Hantao Zhang, 1.25 to Miguel Anjos and 1.27 to Hans Kleine Büning (trang 47, 48, 54). Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 22]`–`## [trang 56]`.

## Chủ đề liên quan

- [Topic 04 — Tractable classes and BDDs](04-tractable-classes-and-bdds.md) — the BDD/model-checking context.
- [Topic 05 — Probabilistic analysis, thresholds and local search](05-probabilistic-analysis-thresholds-and-local-search.md) — SLS for MAX-SAT.
- [Topic 07 — Glossary and bibliography](07-glossary-and-bibliography.md).
- [Facts and data](../facts_and_data.md).
