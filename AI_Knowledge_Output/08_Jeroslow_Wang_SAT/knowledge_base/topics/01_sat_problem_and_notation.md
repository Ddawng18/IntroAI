---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [bài toán SAT, ký pháp, CNF, standard representation, integer programming]
last_processed: 2026-12-10
---

# Bài toán SAT & ký pháp / The SAT problem and the paper's notation

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| Abstract | 167 | `## [trang 1]` |
| §1 Introduction | 167–169 | `## [trang 1]`–`## [trang 3]` |
| §2 The Davis-Putnam algorithm (mở đầu) | 169 | `## [trang 3]` |
| §2.1 Terminology and abbreviations | 169 | `## [trang 3]` |
| §2.3 The standard representation of a disjunctive clause via integer programming | 170–171 | `## [trang 4]`–`## [trang 5]` |
| §3 (mở đầu, quan hệ DPL ↔ BB) | 171–172 | `## [trang 5]`–`## [trang 6]` |
| References [3] Cook, [7] Garey–Johnson, [9] Karp (NP-completeness) | 186–187 | `## [trang 20]`–`## [trang 21]` |

## Tóm tắt / Summary

The paper addresses the **satisfiability problem of propositional logic**: given a
proposition in conjunctive normal form, decide whether some truth valuation makes
it true (trang 167). The authors do not restate the problem formally — they
define the vocabulary and move straight to DPL and to the
**standard representation (SR)** of a clause as one linear inequality over binary
variables (trang 169–171). Two notational commitments do the heavy lifting later:
(i) a clause has a *length* = number of literals, which is what the heuristic of
§3.1 weighs; and (ii) every clause maps to exactly one SR constraint
$\sum z(\pm P_j) \ge 1$, which is what makes the APEX IV comparison possible
(trang 170, 177). Section 1 positions the work against mixed-integer programming:
DPL is "very closely related" to branch-and-bound on the SR, and the slogan
`DPL = BB + monotone fixing - incumbent finding` (trang 171) is the conceptual
frame for all of DPLH.

## Nội dung chi tiết / Detailed content

**Vocabulary (trang 169).** A *propositional letter* such as $P_1, P_2, P_3,\dots$
stands for an atomic proposition. Complex propositions are built with
disjunction $\vee$ ("or", non-exclusive), conjunction $\wedge$ ("and") and
negation $\neg$ ("not"), e.g. $(P_1 \vee \neg P_2) \wedge (\neg P_1 \vee (P_3 \wedge P_5))$.
A *literal* is a letter or its negation ($P_5$ and $\neg P_7$). A proposition $B$
is in *conjunctive normal form* (c.n.f.) if $B = B_1 \wedge B_2 \wedge \dots \wedge B_t$
where each $B_i = \bigvee_{j \in J_i} \pm P_j$ is a disjunction of literals; the
$B_i$ are *disjunctive clauses*. Here $+P_j$ abbreviates $P_j$ and $-P_j$
abbreviates $\neg P_j$ (trang 169). The $\pm$ notation is what lets the paper
write a clause as an index set $J_i$, which the SR then converts to a sum.

**Unit clause vs literal (trang 169).** A *unit clause* is a clause of one
literal. The authors explicitly say they "conceptually differentiate a unit clause
from a literal" — a unit clause is a one-element list, not the letter itself. This
matters for the data structures of §3.3, where `L(i) = 1` triggers a push onto the
unit stack (trang 174).

**Monotone letters (trang 169).** A letter $P_j$ occurring in a c.n.f. $B$ is
*monotone* if either $P_j$ does not occur at all, or $\neg P_j$ does not occur.
This definition is deliberately degenerate ("either ... does not occur ... or does
not occur"): it makes letters that are entirely absent monotone, which is harmless
because monotone fixing only removes clauses containing them (trang 170).

**Abbreviations (trang 169).** *DPL* = the Davis–Putnam procedure in Loveland's
form [10]; *SR* = the standard representation of a proposition via integer
programming; *DPLH* = "DPL plus heuristic", the authors' algorithm. Note that DPL
is *not* Davis–Putnam's original resolution algorithm: it replaces resolution with
Loveland's splitting, and the paper argues this is generally preferable because
splitting always improves the remainder and the two subproblems are often jointly
smaller than the single problem DP keeps (trang 168).

**Two problems with the same shape (trang 171–172).** Because satisfiability is
NP-complete [3,7,9], any integer program is polynomial-time convertible to a SAT
problem, but the authors deliberately avoid such instances: "test problems would
compound the effects of the reductions with the algorithm DPLH" (trang 176). This
is the justification for using randomly generated purely propositional instances
instead of MIP-derived ones, and it is the reason the APEX IV comparison is fair.

**Standard representation (trang 170–171).** Every proposition can be moved to an
equivalent c.n.f. by the distribution law or by Tseitin's linear-time procedure
(cited via [2], trang 170). Each clause $\bigvee_{j \in J} \pm P_j$ then becomes a
single linear constraint, so a c.n.f. becomes a 0/1 feasibility problem — exactly
the input format of a MIP code. The paper's whole empirical claim rests on this
translation being faithful: "the binary solutions of the SR are exactly the
satisfying truth valuations of the clause" (trang 171).

## Công thức & số liệu / Formulas & data

Standard representation of one clause (trang 170):

$$\sum_{j \in J} z(\pm P_j) \ge 1, \qquad z(P_i) \in \{0,1\},$$

where $z(+P_j)$ is $z(P_j)$ and $z(-P_j)$ abbreviates $1 - z(P_j)$.

Worked example from the paper (trang 171), for the clause $P_1 \vee \neg P_2 \vee \neg P_5 \vee P_7$:

$$z(P_1) + (1 - z(P_2)) + (1 - z(P_5)) + z(P_7) \ge 1, \qquad z(P_1), z(P_2), z(P_5), z(P_7) \in \{0,1\}.$$

The relation between the two search paradigms (trang 171), stated by the authors
as holding "in an imprecise sense":

$$\text{DPL} = \text{BB} + \text{monotone fixing} - \text{incumbent finding}.$$

Clause length, the quantity the heuristic later uses, is defined operationally:
"a clause has length $p$" means there are $p$ literals in the clause (trang 172).

## Ngoại lệ & cảnh báo / Exceptions & caveats

- **Symbols are corrupted in the raw file.** The extract writes `v` for $\vee$,
  `/x` or `^` for $\wedge$, `--1`, `--,`, `7`, `~` or `n` for $\neg$, and `P/`,
  `/'5`, `5:` for $P_j$. All formulas in this KB are normalised; the notation
  follows trang 169, not the OCR. `[KHÔNG RÕ: …]` markers elsewhere in this KB
  flag places where the *token* itself is unrecoverable rather than merely ugly.
- **"Satisfiable" is never formally defined.** The paper assumes the standard
  meaning (existence of a truth valuation making the c.n.f. true) and never
  states a decision procedure's specification separately from DPL (trang 167,
  169). This KB therefore does not quote a definition it cannot cite.
- **The SR is not claimed to be model-preserving beyond binary solutions.** The
  paper only asserts that the binary solutions of the SR coincide with the
  satisfying valuations (trang 171); the linear relaxation of the SR has
  non-integral solutions whose meaning is discussed only as "incumbent finding"
  (trang 171).
- **Monotone is a syntactic property of one c.n.f.** A letter can be monotone in
  $B$ and non-monotone in an equivalent c.n.f.; the definition is relative to the
  clause list at hand (trang 169).
- The claim that Tseitin's conversion is linear time is attributed to [2], not
  proved in this paper (trang 170).

## Nguồn gốc / Provenance

All statements above are from `raw/pdf/jeroslow_wang_1990_sat.md`, pages 167–171
and the references on pages 186–187. Primary locations: terminology (trang 169),
SR definition and example (trang 170–171), DPL/BB relation (trang 171–172),
NP-completeness framing (trang 167, 176).

## Chủ đề liên quan / Related topics

- [02_dpl_algorithm.md](02_dpl_algorithm.md) — the three DPL subroutines that the
  notation is designed for.
- [03_jeroslow_wang_heuristic.md](03_jeroslow_wang_heuristic.md) — clause length
  becomes the weight $2^{-p}$.
- [06_complexity_and_discussion.md](06_complexity_and_discussion.md) — what
  NP-completeness does and does not imply for DPLH.
- [../glossary.md](../glossary.md), [../facts_and_data.md](../facts_and_data.md).
