---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [glossary, terminology, definitions]
last_processed: 2026-12-10
---

# Glossary — A Phase Transition in Minesweeper

Terms are listed alphabetically. **A (trang N)** marker means the definition or first use is on page N of LIPIcs.FUN.2021.12.pdf. Where the source never defines a term, the entry says so explicitly.

---

**α (alpha), fraction of mines flagged.** The empirical fraction of mines on a board that the inference solver manages to flag, plotted against ρ in Figure 3 (trang 4, trang 5). It is the paper's operational notion of "how playable by logic" a density is; α = 0 means the solver stalled with nothing inferred. The normalisation is not written out explicitly. [KHÔNG RÕ: exact denominator].

**β (beta).** Index of a covered outer-frontier site whose two tentative assignments x_β and ¬x_β are tested against F (trang 4); x_β is true iff the site holds a mine.

**Board (Definition 1).** An N × N array with ⌊N²ρ⌋ sites occupied by mines and the rest empty or "safe" (trang 2). The paper means the classic Windows game on an N × N square lattice (trang 2).

**C (core size, C = |S|).** Number of labelled inner-frontier sites in the GMUS core that certifies one inference; the algorithm-agnostic hardness measure, "the number of labeled sites one needs to look at in order to make the inference about the presence or absence of a mine at site β" (trang 5). C = 1 corresponds exactly to the two naive single-point rules (trang 6). The same letter is reused for the unspecified constant in equation (8) (trang 7).

**Coarse transition.** Coarse if there is a constant C > 0 with lim_{N→∞} |ρ dα(N,ρ)/dρ| ≤ C for all ρ; otherwise sharp (equation 8, trang 7, following [7]).

**CONSISTENCY.** Could a given instance be realised by some assignment of mines to the covered squares? NP-complete: in NP by reduction to SAT, NP-hard by circuit-gadget construction from SAT [10] (trang 2–3).

**Constraint F_i.** The CNF formula contributed by inner-frontier site i, built from its effective label e_i and the Boolean variables of its covered neighbours; F = ⋀_{i∈I} F_i (trang 4).

**Effective label (Definition 2).** A site's label minus its number of flagged neighbours (trang 2); the right-hand side e_i of equation (6) (trang 6).

**Easy-hard-easy.** Easy at low constraint density, hardest at the transition, easy again above it (trivially, because no inference exists); attributed to [4], read off Figure 3 (trang 5).

**Friedgut's theorem.** [6, 7]: a hypergraph property without a sharp threshold must be approximable by a local property; used to argue that inference on random hypergraphs should have a sharp threshold (trang 1, trang 9).

**Frontiers.** `frontier_outer` = covered squares bordering uncovered squares; `frontier_inner` = uncovered squares bordering covered squares (trang 3); sizes n_outer and n_inner (trang 6).

**GMUS.** Subset S ⊆ I with ⋀_{i∈S} F_i ∧ x_β unsatisfiable while every proper subset S′ ⊊ S is satisfiable, or the same with ¬x_β (trang 5); extracted with MUSer2 (open-source GMUS extractor by Belov and Marques-Silva [3], trang 1, trang 5). "Grouped" is undefined. [KHÔNG RÕ: how a grouped MUS differs from an ordinary MUS].

**Hypergraph formulation.** Equation (5) is the incidence matrix of a hypergraph — vertices = covered outer-frontier sites, hyperedges = labelled inner-frontier sites carrying their effective labels (trang 8). INFERENCE becomes: with each vertex 0 or 1 so that each hyperedge sums to its label, is any vertex forced? (trang 8).

**INFERENCE.** Does there exist a covered square which can be inferred to contain a mine, or to not contain one? co-NP-complete by reduction from UNSAT [12] (trang 3). This is the player's problem; CONSISTENCY is not (trang 3).

**k-set search.** Generalisation of the naive single-point algorithm: enumerate combinations of up to k inner-frontier constraint vectors with replacement and signs (−1)^{b_ℓ} ∈ {±1}, inferring a variable when the right-hand side attains the min or max of the left-hand side (equations 5–7, trang 6–7). Cost O(n_inner^k) (trang 6).

**Mine density ρ.** Parameter of Definition 1; the board contains exactly ⌊N²ρ⌋ mines (trang 2). The empirical transition sits in 0.2 < ρ < 0.3 (trang 4).

**Naive single-point algorithm.** From [2]: infer safety when an effective label is 0, mines when it equals the number of covered neighbours; O(n_inner) per instance (trang 6).

**P(N,ρ), T(N,ρ).** In the phenomenological model, P(N,ρ) is the per-turn probability that the sampling parameter p falls below p*(N) (equation 10), and T(N,ρ) the expected turns to finish with all mines flagged (equation 11) (trang 9).

**p ≈ 0.59.** Site-percolation threshold for the 2D square lattice [13], used to convert the mine-or-nonzero probability into ρ ≈ 0.1 (trang 7).

**p*(N).** Hypothetical hyperedge probability above which inferences become possible in the random-hypergraph abstraction (trang 9); postulated, not measured. [KHÔNG RÕ: numerical values].

**Percolation clusters.** Clusters of sites that either contain a mine or carry a nonzero label; their geometry governs which frontiers arise during play (trang 7). Average cluster size s_avg is defined as in [5] (trang 8).

**Phase transition.** Here: the rapid change of α from high to near zero as ρ crosses a critical band, analogous to the SAT transition in ℓ = c/n (trang 1, trang 4).

**Universality.** Microscopic details do not affect bulk critical behaviour; formalised here through dν > 2, which makes finite-range correlations irrelevant at the critical point [11] (trang 8).

---

## Terms that appear but are not defined in the source

"grouped" in GMUS (trang 5), "average-case complexity" (trang 1), "standard errors" (trang 5), the hypergraph measure μ and p_m (trang 9), and "the SAT solver" (trang 6) are used without definition — all five are itemised with their best reading in [`_analysis_notes.md`](_analysis_notes.md) §3.
