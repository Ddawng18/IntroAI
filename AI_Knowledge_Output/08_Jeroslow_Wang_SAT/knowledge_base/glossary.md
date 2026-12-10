---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [glossary, thuật ngữ, định nghĩa]
last_processed: 2026-12-10
---

# Glossary / Thuật ngữ

Definitions are the paper's own where the paper defines the term; where it does not,
the entry says so. `(trang N)` = journal page.

## A. Logic and problem

| Term | Definition (as used in this paper) | Page |
|---|---|---|
| **Propositional letter** | An atomic proposition $P_1, P_2, P_3, \dots$ | 169 |
| **Literal** | An atomic letter or its negation, e.g. $P_5$, $\neg P_7$ | 169 |
| **Disjunction / conjunction / negation** | $\vee$ ("or", non-exclusive), $\wedge$ ("and"), $\neg$ ("not") | 169 |
| **Conjunctive normal form (c.n.f.)** | $B = B_1 \wedge \dots \wedge B_t$ where each $B_i$ is a disjunction of literals | 169 |
| **Disjunctive clause** | One $B_i$ of a c.n.f.; written $\bigvee_{j \in J_i} \pm P_j$, where $+P_j$ abbreviates $P_j$ and $-P_j$ abbreviates $\neg P_j$ | 169 |
| **Clause length** | The number $p$ of literals in the clause | 172 |
| **Unit clause** | A clause consisting of one literal — conceptually distinguished from the literal itself | 169 |
| **Monotone letter** | $P_j$ is monotone in $B$ if either $P_j$ does not occur as a literal of $B$, or $\neg P_j$ does not | 169 |
| **Satisfiability problem (SAT)** | Decide whether a c.n.f. has a satisfying truth valuation. `[KHÔNG RÕ: the paper uses the notion throughout but never states a formal definition; trang 167, 169]` | 167 |
| **Horn clause logic** | The restriction where at most one conclusion ("true" literal) is possible per rule; solved by clausal chaining, "never requires branching" | 178 |
| **Implications test** | A satisfiability test in which some letters are fixed to truth values before the run; parallels expert-system inference over Horn clauses | 177–178 |

## B. Algorithms and procedures

| Term | Definition | Page |
|---|---|---|
| **DPL** | The Davis–Putnam procedure in Loveland's form: CC → Mon → Split, with splitting replacing resolution | 169 |
| **DPLH** | "DPL plus heuristic": DPL with the §3.1 heuristic used iteratively to find an incumbent before Split is entered | 169, 174 |
| **CC / clausal chaining** | Unit resolution: assign unit clauses, drop satisfied clauses, delete the opposite literal elsewhere; contradiction if two unit clauses are opposite | 169–170 |
| **Mon / monotone variable fixing** | Assign monotone letters the value that satisfies all their clauses, then remove those clauses | 170 |
| **Split** | Choose a letter $P_j$, partition clauses into $A$ ($P_j$ positive), $B$ ($P_j$ negative), $C$ (neither), and create two subproblems with $P_j := F$ and $P_j := T$ | 170 |
| **DG** | The paper's linear-time implementation of CC using `clauselist`, `letterlist`, $L$ and `setting` | 173–174 |
| **Branching variable** | The letter chosen in Split; chosen in DPLH by the §3.1 weight rule | 170, 172 |
| **Node choice rule / subproblem selection rule** | The rule deciding which clause list in the set is processed next; in DPLH supplied by the heuristic and by LOOP-III | 170, 172, 181 |
| **Incumbent** | An integer (fully-assigned) solution; in BB it may come from the linear relaxation even when no value is forced | 171 |
| **Incumbent finding** | The BB ability to certify satisfiability at a node without branching; what DPL lacks and DPLH emulates heuristically | 171–172 |
| **Linear relaxation (LR)** | The LP relaxation of the standard representation at a node | 171 |
| **Fathomed** | Node flag meaning the node needs no further exploration. `[KHÔNG RÕ: never defined in the paper; trang 175–176, 181]` | 175 |
| **Active problem** | The subproblem from which the current heuristic trace descends; the target of backtracking | 175 |
| **Current problem** | The subproblem currently being processed (by CC, fixing, or heuristic computation) | 175 |
| **All-in-core** | Storage scheme: keep the original problem plus a setting list per node and re-create nodes by simplification | 175 |
| **Setting list** | The list of letter/value fixes recorded for a node; used to re-create that node's clause list | 175 |
| **Tree size** | The number of nodes in the search tree (used in Table 9 and the extrapolation table) | 185–186 |

## C. The heuristic

| Term | Definition | Page |
|---|---|---|
| **Weight $W(S)$** | $W(S) = \sum_p N_p / 2^p$ over a clause set $S$, $N_p$ = number of clauses of length $p$ | 172 |
| **$S_j^i$** | The subset of $S$ in which $P_j$ occurs positively if $i = T$, negatively if $i = F$ | 172 |
| **$w(S_j^i)$** | The weight of that subset, i.e. the total $2^{-|c|}$ of the clauses containing that literal | 172 |
| **The splitting rule (§3.1)** | Pick $(i^*, j^*)$ maximising $w(S_j^i)$; ties broken by least index; branch on $P_{j^*}$ | 172 |
| **Alternative rule (Exp. 2)** | $m_j = \lvert w(S_j^T) - w(S_j^F) \rvert$; maximise $m_j$; set T if $w(S_j^T) \ge w(S_j^F)$, else F | 182 |
| **Weight certificate** | $W(S) < 1 \Rightarrow S$ is satisfiable | 172 |

## D. Programs, test sets, parameters

| Term | Definition | Page |
|---|---|---|
| **APEX IV** | Commercial general mixed-integer programming code used as the baseline | 167, 171, 176 |
| **XCOR** | The DPLH control program (main control + nearly a dozen subroutines) | 176–177 |
| **XPGE** | The random c.n.f. generator: parameters = #clauses, #letters, clause-size lower/upper bounds | 176 |
| **XTT3 / XH2** | Variants of XCOR for out-of-core storing (Exp. 1) and the alternative heuristic (Exp. 2) | 181–183 |
| **DPLH-SEQ** | Variant that branches on the lowest-indexed available variable, with ordering $(i,j) < (i',j')$ if $i' > i$, or $i' = i$ and $j' > j$ | 185 |
| **Balls and slots** | Karp's pigeonhole-style family: $b$ balls into $s$ slots, one ball per slot; unsatisfiable when $s < b$ | 185 |
| **Threshold $k$ / paired variables** | Non-standard IP representation: pair letters while $n(P,Q) \ge k$; "paired variables" counts the resulting pairs (Table 8) | 183–184 |
| **Standard representation (SR)** | The 0/1 linear formulation of a c.n.f.: one constraint $\sum_j z(\pm P_j) \ge 1$ per clause | 170 |
| **Non-standard representation** | A tighter IP formulation that pairs letters and introduces variables $z(P \wedge Q)$, $z(P \wedge \neg Q)$, $z(\neg P \wedge Q)$, $z(\neg P \wedge \neg Q)$ | 182–183 |
| **APEX/XCOR** | Ratio of APEX CPU time to XCOR CPU time; a lower bound when APEX was terminated (problem sizes are written `clauses × letters × length`) | 177 |
| **"Terminated without conclusion"** | A run stopped before SAT/UNSAT was decided; node count and CPU time are still reported | 177–178 |

## E. Named results and external items

| Term | Definition | Page |
|---|---|---|
| **Nevin's view** | Cheap, limited subroutines should be tried before size-increasing steps (branching, reasoning by cases), which are a "last resort" | 168 |
| **Loveland's splitting** | Problem subdivision used in DPL instead of DP's resolution; said to always improve the remainder | 168 |
| **Boundary of consistency** | The relaxation boundary sought by fixing many letters and then freeing them, expected to produce maximum run times (Lowe [11], [2]) | 179–180 |

## Nguồn gốc / Provenance

All entries from `raw/pdf/jeroslow_wang_1990_sat.md`; page numbers as printed in the
journal. Two entries are explicitly marked as *not defined* by the paper
(**satisfiability**, **fathomed**); they are included because the KB uses them.
