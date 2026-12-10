---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [skill, experiment design, phase transition, sampling, metrics, error bars]
last_processed: 2026-12-10
---

# Skill — Design a phase-transition experiment

## 1. Mục đích & phạm vi (Purpose & Scope)

Turns a hunch ("instances get hard in the middle") into a pre-registered experiment — the design behind Figures 3–5 of LIPIcs.FUN.2021.12 (trang 4–8). This skill designs the study; it does not run it. Given a family with a density-like parameter it produces a specification covering the generator, the parameter grid, trials per cell, a primary metric (how much a sound procedure achieves), a secondary metric (how hard each step was), the termination rule, aggregation and anti-artefact controls. The source's design has exactly this anatomy: α as primary, expected maximum GMUS core size as secondary, 300 games per cell, N = 20/40/80 (trang 4–5). Out of scope: implementing the solver (companion skills) and any sharpness claim (trang 9).

## 2. Khi nào dùng / không dùng (When to use / When not to use)

**Use when** you must decide before running anything whether a claimed transition is an artefact of size, sampling, solver strength or boundary conditions — the four ways the source's own design could fail.

**Do not use when** the parameter is not a density, or instances are not randomly generated. The design assumes "it is simple to define a uniformly random distribution" of instances (trang 7), true for boards but not for play-derived instances, whose distribution "depend[s] on a player's strategy" (trang 7). If instances come from a process you cannot describe, design a sampler model first (equations 10–11, trang 9).

## 3. Đầu vào & điều kiện tiên quyết (Inputs & Prerequisites)

| Input | Source-fixed | You decide |
|---|---|---|
| Family | N × N board, ⌊N²ρ⌋ mines (trang 2) | generator |
| Sizes | N = 20, 40, 80 (trang 4) | ≥ 3 sizes, ≥ 4× span |
| Range | transition inside 0.2–0.3 (trang 4) | full grid (typically 0.0–0.4) |
| Trials | 300 per cell (trang 5) | scale with observed variance |
| Randomisation | uniform boards; start site guaranteed 0 (trang 3, trang 7) | seeds, opening stratification |
| Primary metric | α (trang 4) | normalisation and stop rule |
| Secondary metric | E[max GMUS core size] (trang 5) | extractor, cost budget |
| Comparison arm | 1-, 2-, 3-set search vs SAT, N = 40 (trang 6) | which ablations you need |

Prerequisites: a sound inference procedure, a deterministic seed policy, and compute for the ablation at the largest N.

## 4. Quy trình thực thi (Procedure)

1. **State hypothesis and negation.** Claim: α is high at low ρ, collapses in a narrow band, and the collapse steepens with N (trang 4); hardness peaks in the same band and the peak grows with N (trang 5). Negation: smooth decline with no size effect, or the core peak sits elsewhere.
2. **Fix the generator and the exact count:** exactly ⌊N²ρ⌋ mines (trang 2); document rounding at small N where the count changes by 1.
3. **Neutralise the opening:** one site guaranteed labelled zero "in order to remove uncertainty arising from the first move" (trang 3); record how it is chosen.
4. **Choose the grid before seeing data.** The published band is 0.1 wide (trang 4), so step ≤ 0.02 to do better than the source; publish the grid with results.
5. **Size the trials from a pilot.** The source used 300 and still plots standard errors (trang 5); run ~30 pilot games at the suspected knee, estimate per-game variance, scale to a target standard error.
6. **Pick two metrics, one algorithm-agnostic.** α answers "how much can logic settle"; C = |S| answers "how much of the board must be inspected per inference" (trang 5) and is independent of search order.
7. **Pre-register a prediction per metric:** α decreasing; core size unimodal with its peak inside the α collapse; both improving with N (trang 4–5). This is what makes the easy-hard-easy reading falsifiable.
8. **Add the ablation arm:** a weaker polynomial family (k-set search, k = 1, 2, 3) at the middle size only (trang 6). If it diverges from the full solver exactly in the band, the band is a search phenomenon, not saturation.
9. **Add the geometry control:** average cluster size of mine-or-nonzero sites vs standard percolation (trang 8, eq. 9) — separates "frontiers are fractal" from "inference is hard".
10. **Pre-register the report format:** mean ± SE per (N, ρ), the band as an interval, and an explicit statement that sharpness is untested (trang 9).

## 5. Công thức & tham số (Formulas & Parameters)

| Element | Default | Page |
|---|---|---|
| Mine count | ⌊N²ρ⌋ | trang 2 |
| Sizes | N = 20, 40, 80 | trang 4 |
| Trials | 300 per (N, ρ) | trang 5 |
| Band to resolve | 0.2 < ρ < 0.3 | trang 4 |
| Primary metric | α | trang 4 |
| Secondary metric | E[max GMUS core size], C = \|S\| | trang 5 |
| Ablation | N = 40, k-set search k = 1, 2, 3, cost O(n_inner^k) | trang 6 |
| Geometry control | 1 − (1−ρ)^9 vs p ≈ 0.59 | trang 7 |

## 6. Kiểm chứng & tiêu chí thành công (Verification & Success Criteria)

A design is adequate only if all of these are answerable **before** running: (1) can the band be resolved finer than 0.1? (grid step, trials) — trang 4–5; (2) is there a size trend to test? (≥ 2 sizes, ≥ 4× apart) — trang 4; (3) is α comparable across ablations? (one engine, vary only k) — trang 6; (4) does the secondary metric avoid solver-order bias? (minimal core size, not node counts) — trang 5; (5) are the four artefacts controlled: first move, boundaries, exact mine count, seed reuse — trang 2–5; (6) is the falsification condition written down? — trang 4–5; (7) is the asymptotic caveat in the report template? — trang 9.

## 7. Cạm bẫy & cảnh báo (Pitfalls & Warnings)

1. **One size only.** A single N cannot separate a transition from a finite-size crossover; the source needed 20, 40, 80 to see steepening (trang 4).
2. **Too few trials at the knee**, where variance is largest and resolution matters most (trang 5).
3. **A metric that measures the solver.** Node counts and runtimes are search-order dependent; C = |S| is deliberately algorithm-agnostic (trang 5).
4. **Uncontrolled boundaries.** Wrap-around neighbours (trang 2) versus the non-periodic grid of Figure 2 (trang 4) is a live ambiguity; mixing them breaks comparability with the source.
5. **Treating the percolation threshold as the phase transition.** ρ ≈ 0.1 is geometry (trang 7–8); the α transition is 0.2–0.3 (trang 4).
6. **Post-hoc grid changes** inflate significance; fix the grid at step 4.
7. **Reporting a point estimate for ρ_c.** Deliverable is an interval (trang 4).
8. **Missing stall condition.** Without "no inference" as a stop rule (trang 4) the ablation appears to run longer and look harder for the wrong reason.

## 8. Ví dụ áp dụng (Worked Example)

**Hypothesis.** For random Minesweeper boards the fraction of mines flaggable by sound inference collapses in a narrow density band, and hardness per inference peaks there.

**Design.** Boards N × N with ⌊N²ρ⌋ mines (trang 2), N ∈ {20, 40, 80} (trang 4); ρ ∈ {0.10, 0.12, …, 0.34} (step 0.02, to resolve a 0.1-wide band); 300 games per cell (trang 5) after a 30-game pilot at ρ = 0.24; one guaranteed zero-labelled site per game (trang 3); primary metric α = mines flagged / ⌊N²ρ⌋ per game, then mean ± SE; secondary metric the maximum GMUS core size per game (trang 5); ablation 1-, 2-, 3-set search at N = 40 against the full SAT solver (trang 6); control the average cluster size of mine-or-nonzero sites against standard percolation (trang 8).

**Predicted, falsifiable outcome.** α high at 0.10, collapsing between 0.20 and 0.30, ≈ 0 by 0.34, steeper at N = 80 (trang 4); core size unimodal, peaking inside the collapse and rising with N (trang 5); ablations coincident below 0.20 and stratified above it (trang 6). If the core peak lands outside the α collapse, the hypothesis fails.

## 9. Biến thể & mở rộng (Variants & Extensions)

- **No natural density:** use the satisfied-constraint fraction, or the clause/variable ratio ℓ = c/n of the SAT analogy (trang 1).
- **Generalised inference:** use the hypergraph abstraction — size-m hyperedges present independently with probability p_m, integer labels in 0..|e| (trang 9); the grid parameter becomes p_m.
- **Player-model variant:** if instances come from play, the sampler depends on strategy (trang 7); treat the phenomenological P(N,ρ), T(N,ρ) of eq. (10)–(11) as the reporting frame (trang 9).
- **Asymptotic study:** to attack sharpness you must estimate sup_ρ |ρ dα/dρ| across N (eq. 8, trang 7) — a different design with far larger N and a grid-refinement schedule.

## 10. Truy vết nguồn (Source Traceability)

| Element | Anchor |
|---|---|
| Uniform random boards are easy to define | trang 7 |
| Board and mine count | trang 2 |
| Guaranteed zero opening | trang 3 |
| α and stop rule | trang 3–4 |
| Sizes 20/40/80, band 0.2–0.3, steeper for larger N | trang 4 |
| 300 games, standard errors, core metric | trang 5 |
| Ablation at N = 40, k = 1, 2, 3 | trang 6 |
| Percolation control, eq. (9) | trang 7–8 |
| Sharp vs coarse unresolved | trang 7–9 |

Raw signpost: `knowledge_base/raw/pdf/dempsey_guinn_2021_phase_transition.md`.

## 11. Chủ đề & skill liên quan (Related Topics & Skills)

- [Topic 05 — The simulation experiments and what is reproducible](../../knowledge_base/topics/05_simulation-experiments-and-reproducibility.md)
- [Topic 06 — Asymptotics, percolation geometry, and implications](../../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md)
- [Skill: analyze-average-case-complexity-by-simulation](../analyze-average-case-complexity-by-simulation/SKILL.md) — runs the design produced here.
- [Skill: reduce-inference-to-unsat-and-measure-core-hardness](../reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md) — the solver and metric the design depends on.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — every default parameter above.

**Editorial note.** Steps 4 (grid), 5 (pilot) and 7 (pre-registration) are compiler recommendations: the source fixes sizes, the 300-game count and the metrics (trang 4–5) but publishes neither its density grid nor its standard-error method.
