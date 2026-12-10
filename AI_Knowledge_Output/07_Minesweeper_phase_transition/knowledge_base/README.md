---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [README, knowledge base overview, source metadata, reading paths]
last_processed: 2026-12-10
---

# Knowledge Base — A Phase Transition in Minesweeper

**Nguồn / Source:** Ross Dempsey & Charles Guinn, *A Phase Transition in Minesweeper*, 10th International Conference on Fun with Algorithms (FUN 2021), LIPIcs vol. 12, Article No. 12, pp. 12:1–12:10, DOI 10.4230/LIPIcs.FUN.2021.12 — Joseph Henry Laboratories, Princeton University (trang 1).

**Raw signpost:** [`raw/pdf/dempsey_guinn_2021_phase_transition.md`](raw/pdf/dempsey_guinn_2021_phase_transition.md) — 10 pages, all pages carry a text layer (`_inventory.md` §2).

## What the source claims, in one paragraph

Minesweeper's inference problem is co-NP-complete and its consistency problem NP-complete, so no polynomial-time algorithm decides all instances (trang 1, trang 3). Nevertheless the paper shows empirically that Minesweeper has a phase transition analogous to the SAT transition: for boards of size N = 20, 40 and 80 the fraction α of mines that an inference-based solver can flag collapses in the band 0.2 < ρ < 0.3, more steeply for larger N (trang 4). A hardness metric — the size of the grouped minimal unsatisfiable (GMUS) core, i.e. the number of labelled sites needed to certify an inference — peaks in the same band and its peak grows with N (trang 5). A polynomial-time family (k-set search, O(n_inner^k)) matches a full SAT solver at low density but falls behind and stratifies by k at the transition (trang 6–7). The asymptotic sharpness of the transition is left open, with a percolation argument suggesting ρ ≈ 0.1 as a related threshold (trang 7–9).

## Files in this knowledge base

| File | Role | Content |
|---|---|---|
| [`README.md`](README.md) | entry point | this page: metadata, key claims, reading paths, integrity notes |
| [`index.md`](index.md) | navigation | section map, topic index, concept and equation indices |
| [`glossary.md`](glossary.md) | vocabulary | 23 terms with page-anchored definitions |
| [`facts_and_data.md`](facts_and_data.md) | data | every constant, ratio, board size, trial count, equation and complexity bound |
| [`faq.md`](faq.md) | questions | 13 questions a reader or implementer actually asks |
| [`_analysis_notes.md`](_analysis_notes.md) | editorial | gaps, ambiguities, all `[KHÔNG RÕ]` items, extraction artefacts |
| [`topics/`](topics/) | depth | 6 topic files, 700–1300 words each |
| [`../skill_set/`](../skill_set/) | action | 3 executable skills + coverage matrix |

## Topics

| # | Topic | Why read it |
|---|---|---|
| 01 | [Average-case complexity and why a phase transition matters](topics/01_average-case-complexity-and-motivation.md) | the problem the paper is solving; the SAT analogy (eq. 1) |
| 02 | [The game model, the frontiers, and the reduction to Boolean formulas](topics/02_game-model-and-encoding.md) | Definitions 1–2, the six-step solver, CNF constraints (eq. 2–4), GMUS core |
| 03 | [The main result: a transition in the band 0.2 < ρ < 0.3](topics/03_phase-transition-threshold-result.md) | α(N,ρ) and the core-size peak; easy-hard-easy |
| 04 | [Theorems, barrier arguments, and the k-set search family](topics/04_hardness-metric-and-algorithmic-barriers.md) | NP/co-NP results, k-set search, equations (5)–(7), Figure 4 |
| 05 | [The simulation experiments and what is reproducible](topics/05_simulation-experiments-and-reproducibility.md) | protocol, 300 games, MUSer2, Monte Carlo, missing parameters |
| 06 | [Asymptotics, percolation geometry, and implications for SAT-style transitions](topics/06_asymptotic-behavior-percolation-implications.md) | coarse vs sharp (eq. 8), ρ ≈ 0.1 (eq. 9), hypergraphs, eq. (10)–(11) |

## Reading paths

- **Result in five minutes:** [Topic 03](topics/03_phase-transition-threshold-result.md) → [`facts_and_data.md`](facts_and_data.md) §1.
- **Reproduce it:** [Topic 05](topics/05_simulation-experiments-and-reproducibility.md) → [Topic 02](topics/02_game-model-and-encoding.md) → skill [`analyze-average-case-complexity-by-simulation`](../skill_set/analyze-average-case-complexity-by-simulation/SKILL.md).
- **Theory:** [Topic 01](topics/01_average-case-complexity-and-motivation.md) → [Topic 04](topics/04_hardness-metric-and-algorithmic-barriers.md) → [Topic 06](topics/06_asymptotic-behavior-percolation-implications.md).
- **What is missing from the source:** [`_analysis_notes.md`](_analysis_notes.md) §3.## Integrity notes

1. **Every factual sentence carries a page citation** `(trang N)`, N ∈ 1…10, plus equation or figure numbers where the source provides them. Nothing is invented: where the paper is silent or ambiguous the text says `[KHÔNG RÕ: …]`, itemised in [`_analysis_notes.md`](_analysis_notes.md) §3.
2. **Figures are images**, so only captions exist in the text layer — no plotted values, axis ticks or error-bar magnitudes are quoted anywhere (`_analysis_notes.md` §2). The critical density is never a number in the source: the KB always writes the interval `0.2 < ρ < 0.3` (trang 4).
3. **Quotes** are verbatim English; frame headings are bilingual (Vietnamese / English).

## Scope limits

One 10-page article, no supplementary material, no code (`_inventory.md`): the KB cannot supply the density grid, the SAT backend, runtimes, the constant C of equation (8), or a numeric ρ_c. These gaps are itemised in [`_analysis_notes.md`](_analysis_notes.md) §3; anything the skills add beyond the source is labelled as editorial inside the skill.
