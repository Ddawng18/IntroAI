---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [asymptotic behavior, sharp vs coarse transition, percolation threshold, universality, hypergraph inference, Friedgut theorem, phenomenological model]
last_processed: 2026-12-10
---

# Topic 06 — Asymptotics, percolation geometry, and the implications for SAT-style phase transitions

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §5 | Asymptotic Behavior | trang 7–9 | Coarse/sharp definition (eq. 8), percolation estimate (eq. 9), hypergraph generalisation, phenomenological model (eq. 10–11) |
| Figure 5 | caption | trang 8 | Average cluster sizes, Minesweeper vs standard percolation |
| §5 (closing) | — | trang 9 | What remains certain at finite N |

## Tóm tắt (Summary)

Section 5 asks whether the finite-N transition of §3 sharpens as N → ∞, and answers only conditionally. The paper defines the transition as *coarse* if sup over ρ of |ρ dα/dρ| stays bounded as N → ∞ and *sharp* otherwise (equation 8, trang 7), then explains why the question is hard: Minesweeper instances encountered in play depend on the player's strategy, and even for a perfectly logical player the frontiers depend on the geometry of percolation clusters (trang 7). A naive percolation estimate gives ρ ≈ 0.1 (equation 9 with p ≈ 0.59), which is verified by Monte Carlo (trang 7–8) and justified by renormalisation-group universality arguments (trang 8). The paper then abstracts INFERENCE to inference on random hypergraphs, argues that a sharp threshold there is plausible via Friedgut's theorem, and offers a phenomenological model (equations 10–11) that reproduces the sigmoidal α of Figure 3 without settling its limiting shape (trang 8–9).

## Nội dung chi tiết (Detailed content)

**Coarse versus sharp.** With α(N,ρ) the expected fraction of mines flaggable by inference on a board of size N at density ρ, following [7] the transition is coarse if there exists a constant C > 0 such that for all ρ, lim_{N→∞} |ρ dα(N,ρ)/dρ| ≤ C; otherwise it is sharp (equation 8, trang 7). The definition is deliberately weak: it asks only whether the density of α stays uniformly bounded.

**Why the question is hard.** Two obstacles are named. First, "the distribution of Minesweeper instances is quite complicated": although a uniformly random board distribution is simple to define, the instances that arise during play depend on the player's strategy (trang 7). Second, even for the perfectly logical player who operates by solving UNSAT, the frontiers depend on the geometry of the percolation clusters formed by mines and non-zero-label sites (trang 7). Any claim about α(N,ρ) as N → ∞ therefore requires a model of the sampler, not just of the boards.

**The percolation estimate.** The probability that a site has a mine or a nonzero label is P(mine or nonzero) = 1 − P(zero) = 1 − (1−ρ)^9 (equation 9, trang 7). Setting this equal to the site-percolation threshold p ≈ 0.59 for the 2D square lattice [13] gives ρ ≈ 0.1 (trang 7). The paper immediately cautions that a direct comparison to standard percolation is not justified because nearby Minesweeper sites are correlated (trang 7), and so performs Monte Carlo simulations of cluster formation (trang 7–8). Figure 5 compares the average cluster size s_avg of Minesweeper clusters with standard percolation across site probabilities, and "the behavior at ρ ≈ 0.1 shows that our calculation gives roughly the correct location of the percolation threshold for Minesweeper" (trang 8).

**Why correlations can be ignored at criticality.** Universality says microscopic details do not affect bulk properties at a critical point; more precisely, renormalisation-group methods show that if correlations between sites fall off faster than r^{−d}, they are irrelevant at the critical point as long as dν > 2, where ν is the correlation-length exponent [11] (trang 8). Minesweeper correlations have finite range, so they decay faster than any power law, and can be ignored for frontier geometry near the percolation threshold (trang 8). Since percolation clusters have complex fractal geometry near threshold [14], that complexity should carry over to random Minesweeper instances (trang 8). The purpose of the argument is stated plainly: "All this is simply to argue that random Minesweeper instances sample in a very complicated way from the space of possible INFERENCE problems" (trang 8).

**Two questions of separate import.** The paper distinguishes (i) whether INFERENCE itself, or a generalisation, has a sharp phase transition with respect to some parameterised distribution of instances, and (ii) whether Minesweeper samples from that space in a way that yields a transition in ρ (trang 8).

**The hypergraph abstraction.** Equation (5) defines the incidence matrix of a hypergraph whose vertices are outer-frontier covered sites and whose hyperedges are inner-frontier labelled sites; each hyperedge carries its effective label, and INFERENCE becomes: if each vertex must be 0 or 1 so that each hyperedge sums to its label, is any vertex's value forced? (trang 8). The natural generalisation replaces the hypergraph by an arbitrary one with integer labels between 0 and |e| on hyperedge e, under a measure μ where hyperedges of size m appear independently with probability p_m (trang 9). Friedgut's theorem [6] roughly says any hypergraph property without a sharp transition must be approximable by a local property (trang 9). The paper does not prove a sharp transition, but argues it is intuitively clear that the inference property is not locally approximable — inferences arise from large sets of hyperedges in myriad ways — and notes that k-set search checks only a finite set of sub-hypergraphs, so for any fixed k it should fail for sufficiently large N (trang 9). Hence "these considerations suggest that inference on random hypergraphs has a sharp phase transition at some hyperedge probability p*(N)" (trang 9).

**The phenomenological model.** Assume INFERENCE problems during play are sampled with a parameter p having a sharp threshold p*(N) above which inferences become possible, and that p is itself drawn from a distribution f(p; N, ρ); the game continues until p falls below p*(N), which happens on each turn with probability P(N,ρ) = ∫_0^{p*(N)} f(p; N,ρ) dp (equation 10, trang 9). The expected fraction flagged then scales as the number of turns played: α(N,ρ) ∼ (1/N) Σ_{n=0}^{T(N,ρ)} n(1−P)^n P ∼ (1−P(N,ρ))^{T(N,ρ)}, where T(N,ρ) is the expected number of turns to complete the game with all mines flagged (equation 11, trang 9). As ρ increases, P is expected to increase because under-constrained problems like Figure 2 become more likely, so (11) reproduces the sigmoidal behaviour of Figure 3 (trang 9). As N → ∞ the shape depends on the limiting behaviour of P and T, and may approach either a discontinuous function (sharp) or a curve interpolating between α = 1 and α = 0 over a finite density range (coarse) (trang 9).

**The closing claim.** "Despite this uncertainty in the asymptotic behavior, our empirical results show that the phase transition in Minesweeper at finite N is closely associated with the appearance of hard INFERENCE problems" (trang 9) — which is the justification for analysing average-case complexity through the transition at all.

## Công thức & số liệu (Formulas & data)

| Item | Statement | Page |
|---|---|---|
| Coarse definition | ∃C > 0 ∀ρ: lim_N \|ρ dα/dρ\| ≤ C; else sharp (eq. 8) | trang 7 |
| Mine-or-nonzero probability | P = 1 − (1−ρ)^9 (eq. 9) | trang 7 |
| Site percolation threshold | p ≈ 0.59 on 2D square lattice [13] | trang 7 |
| Implied mine density | ρ ≈ 0.1 | trang 7 |
| Universality condition | correlations decay faster than r^{−d}; irrelevant if dν > 2 | trang 8 |
| Turn-failure probability | P(N,ρ) = ∫_0^{p*(N)} f(p; N,ρ) dp (eq. 10) | trang 9 |
| Flagged fraction scaling | α(N,ρ) ∼ (1−P(N,ρ))^{T(N,ρ)} (eq. 11) | trang 9 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **No sharpness result is proved for Minesweeper.** The paper proves nothing about α; it only states that the limiting shape "may approach either" a discontinuous or an interpolating curve (trang 9).
2. **The percolation estimate is deliberately hedged.** ρ ≈ 0.1 comes from an independence assumption the authors call unjustified, then repair only qualitatively by Monte Carlo (trang 7–8). [KHÔNG RÕ: the numerical percolation threshold measured for Minesweeper; the text says "roughly" without a value].
3. **The constant C in equation (8) is not specified** and no estimate of sup |ρ dα/dρ| is given (trang 7). [KHÔNG RÕ: the value or scaling of C].
4. **p*(N) and f(p; N, ρ) are postulated, not measured.** The model is qualitative: no fit to data is reported (trang 9). [KHÔNG RÕ: parametric forms or fitted parameters for f, and the value of p*].
5. **The nine in (1−ρ)^9 is not derived in the text.** It matches a 3 × 3 block (the site plus its 8 neighbours) all being empty, which is consistent with the 8-neighbour label convention of Definition 1 (trang 2, trang 7) — but this reading is editorial. [KHÔNG RÕ: whether the authors counted the site itself].
6. **Friedgut's theorem is used as motivation only**, and the paper states it "will not prove the existence of a sharp phase transition for inference on random hypergraphs" (trang 9).
7. **The hypergraph measure μ is not fully specified** — only that size-m hyperedges appear independently with probability p_m (trang 9). [KHÔNG RÕ: how the integer label of a hyperedge is distributed].

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 365–421 (trang 7–8), lines 430–484 (trang 9). Equations (8)–(11) appear at trang 7 and trang 9; Figure 5 caption at lines 395–398.

## Chủ đề liên quan (Related topics)

- [Topic 01](01_average-case-complexity-and-motivation.md) — the SAT analogy that this section generalises to hypergraphs.
- [Topic 03](03_phase-transition-threshold-result.md) — the finite-N sigmoid that equation (11) reproduces.
- [Topic 04](04_hardness-metric-and-algorithmic-barriers.md) — k-set search as a local test, the point behind the sharp-threshold intuition.
- [`../facts_and_data.md`](../facts_and_data.md) — the p ≈ 0.59 and ρ ≈ 0.1 constants.
