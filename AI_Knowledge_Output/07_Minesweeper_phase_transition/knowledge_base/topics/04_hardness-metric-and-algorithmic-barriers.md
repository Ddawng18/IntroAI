---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [algorithmic barriers, k-set search, polynomial-time algorithms, GMUS core size C, stratification by k, linear combination of constraints]
last_processed: 2026-12-10
---

# Topic 04 — Theorems, barrier arguments, and the k-set search family

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §2 | Worst-Case Complexity | trang 2–3 | CONSISTENCY ∈ NP-complete, INFERENCE ∈ co-NP-complete (the two "theorems" of the paper) |
| §3 | Phase Transition | trang 4–5 | The hardness metric C = \|S\| and its peak |
| §4 | Algorithmic Barriers | trang 5–7 | Naive single-point rules, k-set search, O(n_inner^k), equations (5)–(7), Figure 4 |
| Figure 4 | caption | trang 6 | N = 40 comparison; SAT solver vs 1-, 2-, 3-set search |

## Tóm tắt (Summary)

The paper contains no new theorem of its own; its formal content is a pair of inherited complexity results — CONSISTENCY is NP-complete [10] and INFERENCE is co-NP-complete [12] (trang 3) — plus an argued correspondence between the GMUS core size C and a family of polynomial-time algorithms (trang 6–7). The family is `k-set search`, a generalisation of the naive single-point algorithm [2]: single-point inference is exactly the case C = 1, runs in O(n_inner), and the generalisation costs O(n_inner^k) for k up to 3 in the experiments (trang 6). The barrier claim is that a k-set algorithm can only reproduce inferences certified by cores of size at most k, so once the typical core size exceeds k — which happens at the transition — the polynomial-time family must fall behind a full SAT solver, and the algorithms stratify by k (trang 6–7).

## Nội dung chi tiết (Detailed content)

**Inherited worst-case results.** CONSISTENCY is NP-complete by reduction from SAT using AND and NOT gate gadgets on covered sites, so any Boolean circuit can be embedded; on an infinite board the problem is Turing-complete [9, 10] (trang 3). INFERENCE reduces to the complement of CONSISTENCY by trying both tentative values for every covered site against a CONSISTENCY oracle, which places it in co-NP, and a reduction from UNSAT makes it co-NP-complete [12] (trang 3). Consequence stated explicitly: "If P ≠ NP, the results of Sec. 2 imply that no polynomial-time algorithm can decide INFERENCE for all instances" (trang 3). The paper is careful that this says nothing about typical instances.

**The two single-point rules.** The naive single-point algorithm [2] makes exactly two kinds of inference: if a site's effective label is 0 then any covered neighbour can be inferred safe; if the effective label equals the number of covered neighbours then any covered neighbour can be inferred to be a mine (trang 6). The paper's key observation is that these are "possible precisely when C = 1, i.e., when the SAT solver need only use a single labeled site to make an inference" (trang 6). The cost is O(n_inner) per instance, where n_inner is the size of the inner frontier (trang 6).

**k-set search, formally.** Sites of the outer frontier are labelled j = 1, …, n_outer, and each inner-frontier site i = 1, …, n_inner gets an incidence vector a_ij = 1 if i borders j and 0 otherwise (equation 5, trang 6). With e_i the effective label of site i, the constraint from an inner-frontier site is Σ_{j=1}^{n_outer} a_ij x_j = e_i (equation 6, trang 6). The algorithm iterates over all combinations of up to k of these vectors, with replacement, indexed by {i_1, …, i_k}, and for each combination considers all linear combinations Σ_{ℓ=1}^{k} (−1)^{b_ℓ} Σ_j a_{i_ℓ j} x_j = Σ_ℓ (−1)^{b_ℓ} e_{i_ℓ} with b_ℓ ∈ {0,1} (equation 7, trang 7). If the right-hand side equals the minimum or maximum attainable value of the left-hand side, then the value of any variable with a nonzero coefficient on the left can be inferred (trang 7). The cost is O(n_inner^k), reported as O(n^k_inner) in the source (trang 6).

**The barrier argument.** Two inclusions are asserted. First, "any inference made by k-set search could also be made by a SAT solver limited to a GMUS core size C ≤ k" (trang 7) — the k-set family is sound but incomplete. Second, the converse is "almost true": if the GMUS core has size k, k-set search fails only when the inference needs a linear combination with coefficients other than ±1, "which is rare" (trang 7). Since the core size is peaked around the transition (trang 5), the prediction is that k-set search performs significantly worse than a full SAT solver near the transition, and that performance is stratified by k (trang 7).

**Experimental confirmation.** Figure 4 compares the SAT solver with 1-, 2- and 3-set search on a board of size N = 40; the SAT solver finds the theoretical maximum fraction of mines flaggable by inference, the k-set approaches perform comparably until the transition at 0.2 < ρ < 0.3, "at which point the SAT solver clearly outperforms k-set search, and moreover the polynomial-time algorithms are stratified by k" (trang 6). The paper draws the practical conclusion that "in the interval 0.2 < ρ < 0.3, a Minesweeper player would benefit substantially from using (k+1)-set search over k-set search" (trang 7).

**Why this counts as an algorithmic barrier.** The claim is not a lower bound. It is a statement that a natural, efficiently-implementable family of inference rules — sound and complete for cores up to size k — degrades exactly where the hardness metric peaks, and that no fixed k suffices in that band (trang 7). The later hypergraph discussion sharpens this: k-set search "effectively checks for a finite set of sub-hypergraphs, and for any fixed k we do not expect this algorithm to perform well for sufficiently large N" (trang 9).

## Công thức & số liệu (Formulas & data)

| Item | Statement | Page |
|---|---|---|
| Single-point rules | effective label 0 ⇒ neighbours safe; effective label = #covered neighbours ⇒ neighbours mined | trang 6 |
| Single-point core equivalence | these inferences exist precisely when C = 1 | trang 6 |
| Incidence matrix | a_ij = 1 if inner site i borders outer site j, else 0 (eq. 5) | trang 6 |
| Constraint form | Σ_j a_ij x_j = e_i (eq. 6) | trang 6 |
| Linear combinations | Σ_ℓ (−1)^{b_ℓ} Σ_j a_{i_ℓ j} x_j = Σ_ℓ (−1)^{b_ℓ} e_{i_ℓ}, b_ℓ ∈ {0,1} (eq. 7) | trang 7 |
| Inference condition | RHS equals min or max of LHS ⇒ infer variables with nonzero coefficient | trang 7 |
| Complexities | O(n_inner) single-point; O(n_inner^k) k-set search | trang 6 |
| k values tested | k = 1, 2, 3 | trang 6–7 |
| Barrier measurement board | N = 40 | trang 6 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **"Algorithmic barriers" is empirical, not a lower bound.** No complexity-theoretic hardness of the k-set family is proved; the argument is the C ≤ k inclusion plus the observed peak (trang 6–7). Do not cite this as a proof that polynomial-time inference must fail.
2. **The converse inclusion is hedged.** Coefficients other than ±1 are called "rare" without a bound (trang 7). [KHÔNG RÕ: how often such inferences occur, or any measure of the gap between k-set search and C ≤ k SAT solving].
3. **The O(n_inner^k) figure is stated loosely** — "O(n^k_inner)" in the source, with n_inner described as the size of the inner frontier (trang 6). [KHÔNG RÕ: whether the stated complexity counts constraint-combination enumeration only, or also the per-combination arithmetic].
4. **Only k ≤ 3 is measured.** No runtime figures, no wall-clock comparison, no memory data are reported (trang 6–7). [KHÔNG RÕ: absolute cost of the algorithms].
5. **The SAT solver is not specified.** It is referred to as "the SAT solver" and as computing the theoretical maximum (trang 6); MUSer2 is cited for GMUS extraction (trang 5). [KHÔNG RÕ: which solver binary/settings produce the black α curve of Figure 3].
6. **The `n_outer`/`n_inner` notation is not tied to N.** Nothing in the text says how these frontier sizes scale with N for a given ρ (trang 6).

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 132–151 (trang 3, complexity results), lines 291–364 (trang 5–7, Section 4 and equations 5–7), lines 353–359 (trang 7, barrier argument). Figure 4 caption at lines 305–309.

## Chủ đề liên quan (Related topics)

- [Topic 03](03_phase-transition-threshold-result.md) — the peak of C that motivates the barrier.
- [Topic 02](02_game-model-and-encoding.md) — the CNF reduction the k-set family approximates.
- [Topic 06](06_asymptotic-behavior-percolation-implications.md) — why fixed k is expected to fail as N grows.
- [Skill: reduce-inference-to-unsat-and-measure-core-hardness](../../skill_set/reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md)
