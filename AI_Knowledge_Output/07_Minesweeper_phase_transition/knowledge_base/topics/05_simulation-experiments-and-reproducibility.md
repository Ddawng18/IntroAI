---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [simulation methodology, experimental protocol, reproducibility, MUSer2, standard errors, Monte Carlo]
last_processed: 2026-12-10
---

# Topic 05 — The simulation experiments and what is reproducible

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §3 | Phase Transition | trang 3–5 | Board generation, guaranteed zero, the six-step solver loop, 300 games, Figures 3–4 |
| §5 | Asymptotic Behavior | trang 7–8 | Monte Carlo simulations of percolation clusters, Figure 5 |
| Acknowledgements | — | trang 1 | MUSer2 as the GMUS extractor |

## Tóm tắt (Summary)

The experimental protocol is short and partly implicit. Boards are N × N with ⌊N²ρ⌋ mines and "a single site guaranteed to the player to be labeled zero, in order to remove uncertainty arising from the first move [2]" (trang 3). Each game runs the six-step INFERENCE loop until every mine is flagged or no inference is found (trang 4). Each (N, ρ) cell aggregates 300 games and reports averages with standard errors (trang 5). Two metrics are recorded: the fraction α of mines flagged, and the maximum GMUS core size encountered, the latter via MUSer2 [3] (trang 4–5). A separate Monte Carlo study measures percolation cluster sizes on Minesweeper boards against standard percolation (trang 7–8).

## Nội dung chi tiết (Detailed content)

**Board generation.** A board of size N and density ρ has exactly ⌊N²ρ⌋ mines placed on an N × N array, the rest empty (trang 2). The paper describes the distribution of boards as "simple to define" as a uniformly random distribution (trang 7), but never states the placement algorithm — sampling without replacement of ⌊N²ρ⌋ cells out of N² is the natural reading of "sites occupied by mines" (trang 2, editorial reading). The first move is de-randomised by guaranteeing one 0-labelled site to the player (trang 3); how that site is selected is not stated.

**The solver loop as an experiment.** Step 1 uncovers the guaranteed 0-labelled site; step 2 rebuilds both frontiers; step 3 assigns Boolean variables to the outer frontier; step 4 emits one CNF constraint per inner-frontier site using the effective label; step 5 tests F ∧ x_β and F ∧ ¬x_β for every outer site and reveals or flags accordingly; step 6 terminates on "all mines flagged" or "no inferences found", otherwise loops to step 2 (trang 3–4). The stopping rule is what turns α into a measurement: after step 6 with no inferences, the board is abandoned with only part of the mines flagged, and α records how far logic got.

**Aggregation.** "Averaged results and standard errors of 300 Minesweeper games at each mine density for each grid size N = 20, 40 and 80" (trang 5). The black curve is the expected fraction α; the green curve is the expected maximum GMUS core size (trang 5). The performance comparison in Figure 4 uses a board of size N = 40 only, plotting the average fraction α for 1-, 2- and 3-set search alongside the SAT solver (trang 6).

**Hardness instrumentation.** For every inference the extraction target is the GMUS core: a minimal unsatisfiable subset S of the inner-frontier index set such that ⋀_{i∈S} F_i ∧ x_β is unsatisfiable with all proper subsets satisfiable (trang 5). Cores are computed with the open-source MUSer2 library of Belov and Marques-Silva [3] (trang 1, trang 5). The recorded statistic per game is the *maximum* core size encountered, not the mean, which is why the green curve is described as "strongly peaked" (trang 5).

**The percolation Monte Carlo.** A second simulation estimates the average cluster size s_avg, defined as in [5], of clusters formed by sites that either contain a mine or carry a nonzero label, across a range of mine densities, and compares it to standard percolation across site probabilities (trang 8, Figure 5). The result is used as a sanity check on the analytic estimate ρ ≈ 0.1 for the percolation threshold of Minesweeper (trang 7–8). The paper does not report the number of Monte Carlo samples or the lattice size used for this second study.

**What a replicator must fix by choice.** The source leaves the following unspecified: the density grid; the number of trials per density beyond the 300 figure (which applies to Figure 3); the random seed policy; the SAT backend used for step 5; the implementation of the frontier rebuild; and the treatment of edge wrapping. Each is an assumption a replication must declare and test.

## Công thức & số liệu (Formulas & data)

| Item | Value | Page |
|---|---|---|
| Mines per board | ⌊N²ρ⌋ | trang 2 |
| Guaranteed start | exactly one site labelled zero | trang 3 |
| Games per (N, ρ) | 300 | trang 5 |
| Grid sizes | N = 20, 40, 80 (Figure 3); N = 40 (Figure 4) | trang 4, trang 6 |
| Reported statistics | average and standard error for α; average maximum GMUS size | trang 5 |
| Core extractor | MUSer2 [3] | trang 1, trang 5 |
| Percolation comparison | average cluster size s_avg, defined as in [5] | trang 8 |
| Analytic percolation estimate | ρ ≈ 0.1 from p ≈ 0.59 | trang 7 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **Density grid not reported.** [KHÔNG RÕ: the list of ρ values sampled, and hence the resolution of the "0.2 < ρ < 0.3" statement] (trang 4–5).
2. **Standard error formula not given.** [KHÔNG RÕ: whether the standard errors are over games within a density or across repeated batches] (trang 5).
3. **SAT backend not named.** Step 5 requires a SAT oracle; the paper names MUSer2 only for GMUS extraction (trang 5) and otherwise says "the SAT solver" (trang 6). [KHÔNG RÕ: solver identity and configuration].
4. **Boundary conditions ambiguous in the figures.** Definition 1 counts wrap-around neighbours (trang 2), but the Figure 2 caption says no periodic boundary conditions are used there (trang 4). [KHÔNG RÕ: whether the N = 20/40/80 runs wrap].
5. **No runtime or resource data.** No absolute times, memory, or machine specification anywhere (trang 4–8). [KHÔNG RÕ: cost of a 300-game sweep].
6. **Monte Carlo sample size and lattice size for Figure 5 are not stated** (trang 7–8). [KHÔNG RÕ: those two parameters].
7. **How the guaranteed zero is produced is not specified** — whether mines are re-drawn or the site is chosen after placement (trang 3). [KHÔNG RÕ: the construction, which matters if the mine count must stay exactly ⌊N²ρ⌋].

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 156–168 (trang 3, protocol), lines 233–268 (trang 4, steps and results), lines 270–290 (trang 5, Figure 3 caption), lines 384–402 (trang 7–8, Monte Carlo and Figure 5).

## Chủ đề liên quan (Related topics)

- [Topic 03](03_phase-transition-threshold-result.md) — the results these experiments produce.
- [Topic 02](02_game-model-and-encoding.md) — the definitions the solver loop instantiates.
- [Skill: design-phase-transition-experiment](../../skill_set/design-phase-transition-experiment/SKILL.md)
- [Skill: analyze-average-case-complexity-by-simulation](../../skill_set/analyze-average-case-complexity-by-simulation/SKILL.md)
