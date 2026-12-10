---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [skill coverage, mapping matrix, completeness check]
last_processed: 2026-12-10
---

# Skill Coverage — source → skill mapping

Purpose: show that every procedural, rule-like or decision-bearing item in LIPIcs.FUN.2021.12 is handled by a skill section or, when it is pure knowledge, by a topic — and that no skill claims anything the source does not support.

## 1. Main coverage matrix

| # | Item in the source | Raw lines | Type | Handled in | Note |
|---|---|---|---|---|---|
| 1 | Definition 1: board (N, ρ, ⌊N²ρ⌋), instance, moves, win condition | 84–95 | Rule | [Topic 02](../knowledge_base/topics/02_game-model-and-encoding.md); Skill 1 §3, Skill 2 §3, Skill 3 §3 | no skill can run without it |
| 2 | Definition 2: effective label | 99–100 | Rule | [Topic 02](../knowledge_base/topics/02_game-model-and-encoding.md); Skill 3 step 3 | recomputed after every flag |
| 3 | CONSISTENCY is in NP / NP-complete; gate gadgets; Turing-complete on infinite boards | 102–110, 132–140 | Knowledge | [Topic 04](../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md) §Nội dung; [`../knowledge_base/facts_and_data.md`](../knowledge_base/facts_and_data.md) §2 | no skill needed |
| 4 | INFERENCE definition and co-NP-completeness | 141–151 | Knowledge | [Topic 01](../knowledge_base/topics/01_average-case-complexity-and-motivation.md), [Topic 04](../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md) | motivates all three skills |
| 5 | Why a transition must exist for intermediate density | 152–158 | Knowledge | [Topic 01](../knowledge_base/topics/01_average-case-complexity-and-motivation.md), [Topic 03](../knowledge_base/topics/03_phase-transition-threshold-result.md) | hypotheses for Skill 2 step 1 |
| 6 | Guaranteed 0-labelled start site | 159–163 | Rule | Skill 1 step 3, Skill 2 step 3 | removes first-move artefact |
| 7 | Solver steps 1–2: uncover zero; build `frontier_outer` / `frontier_inner` | 164–167 | Procedure | Skill 3 steps 1–2; [Topic 02](../knowledge_base/topics/02_game-model-and-encoding.md) | |
| 8 | Solver step 3: Boolean variable per outer site | 238 | Procedure | Skill 3 step 2 | |
| 9 | Solver step 4 + eq. (2)–(3): CNF per inner site | 239–245 | Procedure + formula | Skill 3 step 4; [Topic 02](../knowledge_base/topics/02_game-model-and-encoding.md) | the worked example is effective label 1 over two sites |
| 10 | Solver step 5 + eq. (4): two polarity tests | 246–250, 260–266 | Procedure + formula | Skill 3 step 6 | unsat ⇒ inference |
| 11 | Solver step 6: stop on all-flagged or no-inference | 251–252 | Rule | Skill 1 step 2, Skill 2 step 8 note | defines α |
| 12 | α measurement, N = 20/40/80, band 0.2 < ρ < 0.3, steeper for larger N | 253–255 | Data | Skill 1 steps 1, 7, 8; [Topic 03](../knowledge_base/topics/03_phase-transition-threshold-result.md) | |
| 13 | Hardness metric C = \|S\|, GMUS minimality, MUSer2 | 257–287 | Procedure + data | Skill 3 steps 7–8; [Topic 03](../knowledge_base/topics/03_phase-transition-threshold-result.md) | |
| 14 | 300 games per (N, ρ) with standard errors | 273–274 | Data | Skill 1 step 4, Skill 2 step 5 | |
| 15 | Easy-hard-easy reading [4] | 289–290 | Knowledge | [Topic 03](../knowledge_base/topics/03_phase-transition-threshold-result.md); Skill 1 step 9, Skill 2 step 7 | |
| 16 | Naive single-point rules and C = 1 equivalence | 310–317 | Rule | Skill 3 §6 regression test; [Topic 04](../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md) | |
| 17 | Complexities O(n_inner) and O(n_inner^k) | 318–323 | Data | Skill 3 step 9, §5; [Topic 04](../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md) | |
| 18 | k-set search procedure, eq. (5)–(7) | 322–352 | Procedure + formula | Skill 3 step 9; Skill 2 step 8 | |
| 19 | C ≤ k inclusion; near-converse; stratification by k; "benefit from (k+1)-set" | 353–364 | Decision | Skill 3 §2, §6, §7; [Topic 04](../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md) | why benchmark k |
| 20 | Coarse vs sharp definition, eq. (8) | 366–375 | Knowledge + formula | [Topic 06](../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md); Skill 2 §9 (asymptotic variant) | no skill claims sharpness |
| 21 | Percolation estimate, eq. (9), p ≈ 0.59 → ρ ≈ 0.1 | 376–402 | Formula + data | [Topic 06](../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md); Skill 1 �9, Skill 2 step 9 | geometry control only |
| 22 | Universality argument, dν > 2 | 403–413 | Knowledge | [Topic 06](../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md) | |
| 23 | Hypergraph generalisation and p*(N) | 421–447 | Knowledge + model | [Topic 06](../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md); Skill 2 §9, Skill 3 §9 | |
| 24 | Phenomenological model, eq. (10)–(11) | 448–479 | Formula | [Topic 06](../knowledge_base/topics/06_asymptotic-behavior-percolation-implications.md); Skill 2 §9 | |
| 25 | 14 references | 489–517 | Data | [`../knowledge_base/facts_and_data.md`](../knowledge_base/facts_and_data.md) §6 | |

**Total: 25/25 items mapped.** No item of the source is left without a destination.

## 2. Coverage by content type

Procedures 5 (#7, #8, #9+10, #13, #18) — 4 have a skill, #13's MUS internals are tool behaviour; rules/constraints 5 (#1, #2, #6, #11, #16) — 4 have a skill, #16 is a fact used as a test; decisions 2 — both covered; formulas 6 — 3 actionable, 3 asymptotic and knowledge-only; knowledge/data 7 — topic-only by design.

## 3. Reverse check: what the skills add beyond the source

- `analyze-average-case-complexity-by-simulation` — density-grid choice, "no smoothing across the band", pilot-based trial sizing, reporting an interval rather than a point.
- `design-phase-transition-experiment` — pre-registration, variance pilot, falsification conditions, four-artefact checklist.
- `reduce-inference-to-unsat-and-measure-core-hardness` — per-game maximum reporting, the k-divergence report, the C = 1 regression test.

All three label this scaffolding in their §11. No skill introduces a new theorem, constant or numeric claim; every parameter in each skill's §5 carries a page marker.

## 4. Deliberately excluded from the skill set

- Proving or disproving a sharp transition — the source does not, and says so (trang 9).
- Computing ρ_c — only an interval is published (trang 4).
- Reproducing Figures 3–5 exactly — plotted values are absent from the text layer (`_analysis_notes.md` §2).
- A general SAT-solver tutorial — only the two polarity tests matter here (trang 4).
- Game-playing strategy or win-rate optimisation — not studied; α ≠ win rate.

## 5. Conclusion

**3 skills**, each with the identical 11-heading skeleton and each executable from the KB alone; **25/25** source items mapped, **0** orphan items, **0** skills unsupported by the source. The three `[KHÔNG RÕ]` items that most constrain the skills — missing density grid, missing SAT backend, ambiguous boundary conditions — are repeated in each skill's warnings rather than silently resolved (see [`../knowledge_base/_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §3).
