---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [index, section map, concept index, equation index, figure index]
last_processed: 2026-12-10
---

# Index — A Phase Transition in Minesweeper

## 1. Section map of the source

| Section | Title (source) | Pages | Topic | Raw lines |
|---|---|---|---|---|
| Abstract | — | trang 1 | [01](topics/01_average-case-complexity-and-motivation.md) | 12–34 |
| §1 | Introduction | trang 1–2 | [01](topics/01_average-case-complexity-and-motivation.md) | 35–79 |
| §2 | Worst-Case Complexity: CONSISTENCY and INFERENCE | trang 2–3 | [02](topics/02_game-model-and-encoding.md), [04](topics/04_hardness-metric-and-algorithmic-barriers.md) | 80–151 |
| §3 | Phase Transition | trang 3–5 | [02](topics/02_game-model-and-encoding.md), [03](topics/03_phase-transition-threshold-result.md), [05](topics/05_simulation-experiments-and-reproducibility.md) | 152–290 |
| §4 | Algorithmic Barriers | trang 5–7 | [04](topics/04_hardness-metric-and-algorithmic-barriers.md) | 291–364 |
| §5 | Asymptotic Behavior | trang 7–9 | [06](topics/06_asymptotic-behavior-percolation-implications.md) | 365–484 |
| References | 14 items | trang 10 | [`facts_and_data.md`](facts_and_data.md) §6 | 489–517 |

## 2. Concept index

Concepts with page-anchored definitions live in [`glossary.md`](glossary.md); the load-bearing ones are: board / size N / mine density ρ (Definition 1, trang 2), effective label (Definition 2, trang 2), CONSISTENCY and INFERENCE (trang 2–3), `frontier_outer` / `frontier_inner` (trang 3–4), α (trang 4), GMUS core with C = |S| (trang 5), k-set search (trang 6–7), coarse vs sharp (trang 7), percolation threshold ρ ≈ 0.1 (trang 7–8), the hypergraph generalisation (trang 8–9) and the phenomenological P(N,ρ), T(N,ρ) (trang 9).

## 3. Equation index

| Eq. | Content | Page | File |
|---|---|---|---|
| (1) | Friedgut threshold for random k-SAT | trang 1 | [01](topics/01_average-case-complexity-and-motivation.md), [`facts_and_data.md`](facts_and_data.md) §3 |
| (2) | (¬x_β ∧ x_γ) ∨ (x_β ∧ ¬x_γ) — effective label 1 | trang 4 | [02](topics/02_game-model-and-encoding.md) |
| (3) | CNF form (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) | trang 4 | [02](topics/02_game-model-and-encoding.md) |
| (4) | ⋀ F_i ∧ x_β vs ⋀ F_i ∧ ¬x_β — the inference test | trang 4 | [02](topics/02_game-model-and-encoding.md) |
| (5) | Incidence a_ij ∈ {0,1} | trang 6 | [04](topics/04_hardness-metric-and-algorithmic-barriers.md) |
| (6) | Σ_j a_ij x_j = e_i | trang 6 | [04](topics/04_hardness-metric-and-algorithmic-barriers.md) |
| (7) | Σ_ℓ (−1)^{b_ℓ} Σ_j a_{i_ℓ j} x_j = Σ_ℓ (−1)^{b_ℓ} e_{i_ℓ} | trang 7 | [04](topics/04_hardness-metric-and-algorithmic-barriers.md) |
| (8) | Coarse-transition condition on \|ρ dα/dρ\| | trang 7 | [06](topics/06_asymptotic-behavior-percolation-implications.md) |
| (9) | P(mine or nonzero) = 1 − (1−ρ)^9 | trang 7 | [06](topics/06_asymptotic-behavior-percolation-implications.md) |
| (10) | P(N,ρ) = ∫_0^{p*(N)} f(p; N,ρ) dp | trang 9 | [06](topics/06_asymptotic-behavior-percolation-implications.md) |
| (11) | α(N,ρ) ∼ (1−P(N,ρ))^{T(N,ρ)} | trang 9 | [06](topics/06_asymptotic-behavior-percolation-implications.md) |

## 4. Figure index

Figure 1 (trang 3) consistent vs inconsistent instance, the only worked example · Figure 2 (trang 4) an instance where no inference is possible, caption insists on no periodic boundary conditions · Figure 3 (trang 5) α and expected maximum GMUS core size vs ρ for N = 20, 40, 80, 300 games per point — the main result, plotted values not recoverable · Figure 4 (trang 6) SAT solver vs 1-, 2-, 3-set search on N = 40, stratification by k · Figure 5 (trang 8) average cluster sizes, Minesweeper vs standard percolation, supports ρ ≈ 0.1.

## 5. Navigate by question

Measured quantity → [Topic 03](topics/03_phase-transition-threshold-result.md) · hardness C = |S| → [Topic 04](topics/04_hardness-metric-and-algorithmic-barriers.md) · rerun → [Topic 05](topics/05_simulation-experiments-and-reproducibility.md) · sharpness (open) → [Topic 06](topics/06_asymptotic-behavior-percolation-implications.md) · unknowns → [`_analysis_notes.md`](_analysis_notes.md) §3 · short answers → [`faq.md`](faq.md) · terms → [`glossary.md`](glossary.md).

## 6. Skill index

[`analyze-average-case-complexity-by-simulation`](../skill_set/analyze-average-case-complexity-by-simulation/SKILL.md) · [`design-phase-transition-experiment`](../skill_set/design-phase-transition-experiment/SKILL.md) · [`reduce-inference-to-unsat-and-measure-core-hardness`](../skill_set/reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md). Coverage proof: [`../skill_set/_skill_coverage.md`](../skill_set/_skill_coverage.md).
