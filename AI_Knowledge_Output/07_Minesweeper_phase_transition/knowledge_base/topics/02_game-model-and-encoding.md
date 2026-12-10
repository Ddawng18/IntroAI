---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [game model, definitions, effective label, frontier, CNF encoding, random variables, GMUS core]
last_processed: 2026-12-10
---

# Topic 02 — The game model, the frontiers, and the reduction to Boolean formulas

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §2 | Worst-Case Complexity: CONSISTENCY and INFERENCE | trang 2–3 | Definition 1 (board, instance, moves), Definition 2 (effective label), CONSISTENCY and INFERENCE |
| §3 | Phase Transition | trang 3–5 | The six-step inference algorithm, the CNF constraints, the GMUS core |
| §3 | (measurement of hardness) | trang 4–5 | Equation (4), core size C = \|S\| |

## Tóm tắt (Summary)

Everything the paper measures is defined on an N × N board with ⌊N²ρ⌋ mines, in which a subset of sites is uncovered and labelled by the number of neighbouring mines (trang 2). Two derived objects carry the whole analysis: the *effective label* (label minus flagged neighbours, Definition 2, trang 2) and the two frontiers — `frontier_outer` (covered sites bordering uncovered ones) and `frontier_inner` (uncovered sites bordering covered ones) (trang 3). The paper assigns a Boolean variable to each outer-frontier site, emits one CNF constraint per inner-frontier site, conjoins them into F, and treats "site β is safe / mined" as the unsatisfiability of F ∧ x_β versus F ∧ ¬x_β (trang 4). Hardness is then the size of the grouped minimal unsatisfiable subset that certifies the inference (trang 5).

## Nội dung chi tiết (Detailed content)

**Definition 1 — board and instance.** A Minesweeper board with size N and mine density ρ is an N × N array with ⌊N²ρ⌋ sites occupied by mines and the remainder empty or "safe"; a Minesweeper *instance* is a board with a subset of its sites uncovered (trang 2). All uncovered sites are labelled by the number of neighbouring sites containing mines, neighbours including diagonals and, for edge sites, wrap-around neighbours (trang 2). A move is either revealing a covered site (losing if it is a mine; otherwise its number is revealed, and a zero reveals all neighbours automatically) or flagging a covered site as bookkeeping (trang 2). The game is won when all empty sites are uncovered (trang 2). The paper studies the classic Windows game on an N × N square lattice (trang 2); the experiments use N ∈ {20, 40, 80} (trang 4).

**Definition 2 — effective label.** When reasoning about covered squares it helps to subtract mines already accounted for by flags, so the effective label of a site is its label minus its number of flagged neighbours [2] (trang 2). This is the quantity that appears on the right-hand side of every constraint.

**CONSISTENCY and INFERENCE.** CONSISTENCY asks whether an instance could be realised by some assignment of mines to covered squares (trang 2). It is in NP by reduction to SAT: each covered site becomes a Boolean variable true iff the site holds a mine, and each site with at least one covered neighbour yields one Boolean constraint; the instance is consistent iff the conjunction is satisfiable [10] (trang 2). It is in fact NP-complete, via AND and NOT gate gadgets that link variables stored at covered sites, so any Boolean circuit can be built [10]; on an infinite board it is Turing-complete [9] (trang 3). INFERENCE — the player's problem — asks whether some covered square can be inferred to contain a mine or to not contain one (trang 3). It reduces to the complement of CONSISTENCY: iterate over covered sites, tentatively assume each is empty or mined, consult a CONSISTENCY oracle, and if the assumption is inconsistent make the opposite inference; since CONSISTENCY ∈ NP this puts INFERENCE in co-NP, and a reduction from UNSAT makes it co-NP-complete [12] (trang 3).

**The six-step inference procedure.** (1) Start by uncovering the guaranteed 0-labelled site (trang 3). (2) Collect covered squares bordering uncovered squares into `frontier_outer`, and uncovered squares bordering covered squares into `frontier_inner` (trang 3). (3) Assign a Boolean variable to each site in `frontier_outer` (trang 4). (4) From each site i in `frontier_inner` build a Boolean constraint F_i and put it in CNF: a site with effective label 1 bordering sites assigned x_β and x_γ gives (¬x_β ∧ x_γ) ∨ (x_β ∧ ¬x_γ), i.e. F_i = (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) (trang 4, equations 2–3). (5) Let F = ⋀_{i∈I} F_i over the inner frontier index set I; for each outer-frontier variable x_β test F ∧ x_β — if unsatisfiable the site is safe, so reveal it; if satisfiable test F ∧ ¬x_β — if that is unsatisfiable the site is mined, so flag it (trang 4). (6) If all mines are flagged or no inferences are found, stop; otherwise return to step 2 (trang 4).

**Random variables and the hardness metric.** The measured dependent variable is the empirical fraction α of mines flagged by inference (trang 4). The hardness metric is derived from the same reduction: test ⋀_{i∈I} F_i ∧ x_β or ⋀_{i∈I} F_i ∧ ¬x_β (equation 4, trang 4); when one is unsatisfiable the presence or absence of a mine is proved by contradiction, and one extracts the grouped minimal unsatisfiable (GMUS) core — a subset S ⊆ I such that ⋀_{i∈S} F_i ∧ x_β is unsatisfiable while every proper subset S′ ⊊ S is satisfiable, or the equivalent with ¬x_β (trang 5). Hardness is C = |S|, "the number of labeled sites one needs to look at in order to make the inference about the presence or absence of a mine at site β" (trang 5). Cores are computed with MUSer2 [3] (trang 5).

Because C counts labelled sites rather than solver operations it is algorithm-agnostic, and it "roughly indicates the number of labeled sites one needs to look at in order to make inferences" (trang 5). It also lines up with the polynomial-time family of §4: core size C = 1 is precisely when the naive single-point rules suffice (trang 6).

## Công thức & số liệu (Formulas & data)

| Item | Statement | Page |
|---|---|---|
| Mines on board | ⌊N²ρ⌋ | trang 2 |
| Neighbourhood | 8 neighbours, including diagonals; wrap-around at edges in Definition 1 | trang 2 |
| Effective label | label − number of flagged neighbours | trang 2 |
| CNF example (effective label 1) | F_i = (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) (eq. 2–3) | trang 4 |
| Inference test | F ∧ x_β unsatisfiable ⇒ safe; F ∧ ¬x_β unsatisfiable ⇒ mined (eq. 4) | trang 4 |
| GMUS core | S ⊆ I minimal unsatisfiable; C = \|S\| | trang 5 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **Periodic boundaries are ambiguous.** Definition 1 counts wrap-around neighbours for edge sites (trang 2), yet the Figure 2 caption states "we are not employing periodic boundary conditions here" and asks the reader to think of the grid as part of a large instance (trang 4). [KHÔNG RÕ: whether the N = 20/40/80 experiments use toroidal wrapping or plain boundaries]. Do not assume either one when reproducing.
2. **The label convention follows the classic game** (8-neighbour, digits 0–8), but the paper never states the exact number of uncovered sites at the start beyond the single guaranteed zero (trang 3).
3. **GMUS is named but not defined in the paper**; only the minimality property is spelled out (trang 5). [KHÔNG RÕ: the precise difference between a "grouped" MUS and an ordinary MUS as used by MUSer2].
4. **The CNF instance in step 5 is existential over the outer frontier only**; sites beyond the frontier are outside F, which is sound only because the constraints are local (editorial reading of trang 4).
5. Equation (2) prints the "effective label 1 over two sites" semantics, equation (3) the CNF form the solver consumes; keep both, since the first motivates the second (trang 4).

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 80–168 (trang 2–3), lines 168–268 (trang 4), lines 270–290 (trang 5). Definitions 1–2 appear at trang 2; equations (2), (3), (4) at trang 4; the GMUS definition at trang 5.

## Chủ đề liên quan (Related topics)

- [Topic 03](03_phase-transition-threshold-result.md) — α(N,ρ) and the peak of C(N,ρ) measured with this machinery.
- [Topic 04](04_hardness-metric-and-algorithmic-barriers.md) — k-set search, which is the C ≤ k restriction of this solver.
- [Skill: reduce-inference-to-unsat-and-measure-core-hardness](../../skill_set/reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md)
- [`../glossary.md`](../glossary.md) — definitions of frontier, effective label, GMUS.
