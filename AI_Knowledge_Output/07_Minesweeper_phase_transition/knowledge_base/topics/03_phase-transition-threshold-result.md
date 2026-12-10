---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [main result, phase transition, critical mine density, sigmoid, easy-hard-easy, GMUS peak]
last_processed: 2026-12-10
---

# Topic 03 — The main result: a transition in the band 0.2 < ρ < 0.3

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §3 | Phase Transition | trang 3–5 | The measured decline of α, its steepening with N, and the GMUS peak |
| Figure 3 | caption + surrounding text | trang 5 | 300 games per density per size; black α curve, green core-size curve |
| §5 (recall) | Asymptotic Behavior | trang 7, trang 9 | The sigmoidal shape that the phenomenological model must reproduce |

## Tóm tắt (Summary)

For grids of size N = 20, 40 and 80 the paper plots the empirical fraction α of mines flagged by inference as a function of mine density ρ, and finds that α "rapidly declines to 0 roughly in the interval 0.2 < ρ < 0.3", with a steeper decline at higher N (trang 4). In the same figure the expected maximum GMUS core size is plotted in green; it is "strongly peaked in the vicinity of the phase transition" and the peak core size grows with the lattice size (trang 5). Taken together the two curves exhibit the easy-hard-easy pattern first suggested in [4] (trang 5). The transition is a statement about finite N: the paper later argues that the N → ∞ shape is unresolved (trang 9).

## Nội dung chi tiết (Detailed content)

**The two curves.** Figure 3 reports averaged results and standard errors of 300 Minesweeper games at each mine density for each grid size N = 20, 40 and 80 (trang 5). Black is the expected fraction α of mines flagged by the INFERENCE solver as a function of ρ; green is the expected maximum size of the GMUS cores encountered (trang 5). The black curve is the operational definition of "solvable by inference": α = 1 means every mine on the board was deduced, α = 0 means the solver stalled immediately.

**The measured transition.** The decline is located as "roughly in the interval 0.2 < ρ < 0.3" and is described as steeper at higher values of N (trang 4). The paper's causal story for the existence of a transition has three regimes: at low density there are many valid inferences so polynomial approaches work; at high density "we expect to encounter configurations like that in Figure 2 where no inference is possible"; hence for intermediate densities Minesweeper "must go from being easily solvable by inference to rarely solvable by inference" (trang 3). Figure 2 shows an instance where no inference is possible because "the instance could have arisen from any of the boards shown above (among others), and for each covered site there is a consistent configuration in which it contains a mine and another in which it is empty" (trang 4).

**The hardness peak.** Using MUSer2 [3], the authors extract the GMUS core for each inference and record the maximum core size encountered during a game (trang 5). The average of that maximum is "strongly peaked in the vicinity of the phase transition", and "the peak core size grows with the size of the lattice" (trang 5). The interpretation offered is that playing near the critical density "requires looking at large patches of the board to make inferences" (trang 5). This is the paper's central hardness statement: hardness is not merely "fewer inferences available" but "each available inference needs more labelled sites".

**Easy-hard-easy.** The paper explicitly reads Figure 3 as showing "the easy-hard-easy pattern first suggested in [4]" (trang 5): easy below the transition (α high, cores small), hard at the transition (α falling, cores maximal), easy above it (few or no inferences, so no hard search — the solver simply stops). This three-regime reading is what licenses calling the peak a phase-transition phenomenon rather than a monotone degradation.

**Why α rather than win rate.** The solver deduces a mine or a safe site at a time until the game is won or no more inferences are possible (trang 3); α therefore measures how much of the board logic alone can settle, not how often a lucky guess wins. The paper talks about "the fraction α of mines which can be flagged by inference" (trang 7) and notes that the SAT solver "finds the theoretical maximum fraction of mines which can be flagged by inference" (trang 6).

**Relation to the rest of the paper.** Section 4 checks the same hypothesis from the algorithmic side by showing that a polynomial-time family falls behind exactly in this band (trang 6–7); Section 5 asks whether the finite-N transition sharpens as N → ∞ (trang 7–9); and the phenomenological model of equations (10)–(11) is constructed specifically because it "reproduces the sigmoidal behavior evident in Figure 3" (trang 9).

## Công thức & số liệu (Formulas & data)

| Item | Value | Page |
|---|---|---|
| Observed transition band | 0.2 < ρ < 0.3 | trang 4 |
| Grid sizes | N = 20, 40, 80 | trang 4 |
| Games per density per size | 300 (averaged, with standard errors) | trang 5 |
| Trend with N | decline steeper at higher N; peak core size grows with lattice size | trang 4, trang 5 |
| α range | from high (α ≈ 1 territory at low ρ) to 0 above the band | trang 4, trang 7 |
| Hardness metric at the peak | expected maximum GMUS core size C = \|S\| | trang 5 |
| Solver used for cores | MUSer2 [3] | trang 5 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **The critical density is never given as a number.** Only the interval 0.2 < ρ < 0.3 is stated (trang 4). [KHÔNG RÕ: the estimated value of ρ_c, and whether the authors regard the interval as bounding a single critical point].
2. **No axis values are recoverable from the text layer.** The figure is an image; the extracted markdown contains only the caption (raw lines 273–278). [KHÔNG RÕ: the exact density grid sampled, the plotted α values, and the magnitude of the standard errors].
3. **α is not explicitly normalised.** It is "the empirical fraction α of mines flagged by inference" (trang 4); the natural denominator is ⌊N²ρ⌋, the number of mines (trang 2), but the paper does not write the ratio out. [KHÔNG RÕ: exact normalisation].
4. **The band is resolution-limited.** With 300 games and unspecified density spacing, "0.2 < ρ < 0.3" is the reported granularity, not a measured width of the transition (trang 5). Do not quote a critical exponent.
5. **"Rapidly declines to 0" is qualitative**; no functional form is fitted to α in §3 (trang 4). The only model is the phenomenological equation (11) in §5 (trang 9).

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 152–167 (trang 3, framing), lines 233–268 (trang 4, Figure 2 and the α result), lines 270–290 (trang 5, Figure 3 caption and GMUS peak). Section heading at line 152.

## Chủ đề liên quan (Related topics)

- [Topic 02](02_game-model-and-encoding.md) — how α and C are computed from the frontiers.
- [Topic 04](04_hardness-metric-and-algorithmic-barriers.md) — the polynomial-time algorithms that fail in this band.
- [Topic 06](06_asymptotic-behavior-percolation-implications.md) — whether the transition is sharp or coarse as N → ∞.
- [Skill: analyze-average-case-complexity-by-simulation](../../skill_set/analyze-average-case-complexity-by-simulation/SKILL.md)
