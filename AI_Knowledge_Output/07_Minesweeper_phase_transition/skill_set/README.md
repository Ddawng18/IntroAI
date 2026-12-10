---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [skill set, README, skill catalogue, dependencies]
last_processed: 2026-12-10
---

# Skill Set — A Phase Transition in Minesweeper

**3 skills** that an agent can execute using only the knowledge in this source: the game model of `N × N` boards with ⌊N²ρ⌋ mines (trang 2), the inference solver of §3 (trang 3–4), the GMUS hardness metric (trang 5), and the k-set search benchmark (trang 6–7).

Each skill file follows the **same 11 section headings** (numbered 1–11 below the H1 title), so an agent can read any two of them side by side.

## Skill catalogue

| # | Skill | What it produces | When to invoke |
|---|---|---|---|
| 1 | [`analyze-average-case-complexity-by-simulation`](analyze-average-case-complexity-by-simulation/SKILL.md) | an α(ρ) curve with error bars, a located transition band, and a size-trend check | you must answer "is this problem hard in practice?" for a family with a density parameter |
| 2 | [`design-phase-transition-experiment`](design-phase-transition-experiment/SKILL.md) | a pre-registered design: sizes, ρ grid, trial count, two metrics, ablation, falsification condition | before running any sweep, or when a claimed transition may be an artefact |
| 3 | [`reduce-inference-to-unsat-and-measure-core-hardness`](reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md) | a CNF encoding of the frontier, minimal UNSAT witnesses, and the C = \|S\| hardness number | you need solver-independent hardness, or want to know which k is worth implementing |

## Which skill do I need?

```text
You are ABOUT to run an experiment           → 2. design-phase-transition-experiment  (do this first)
You HAVE an instance and need hardness       → 3. reduce-inference-to-unsat-and-measure-core-hardness
You HAVE a solver and need the α(ρ) curve    → 1. analyze-average-case-complexity-by-simulation
```

## Dependency order

```text
2. design-phase-transition-experiment
        │  (fixes N, ρ grid, trials, metrics, ablations)
        ▼
3. reduce-inference-to-unsat-and-measure-core-hardness
        │  (produces the solver, the CNF encoding, C and the k-set arm)
        ▼
1. analyze-average-case-complexity-by-simulation
        │  (sweeps ρ, aggregates, locates the band, checks the size trend)
        ▼
   report: α falls in 0.2 < ρ < 0.3, C peaks there, k-set search stratifies
```

Skills 1 and 3 are usable independently; skill 2 is meant to precede both.

## Shared prerequisites

| Prerequisite | Why every skill needs it | Page |
|---|---|---|
| Board = N × N with exactly ⌊N²ρ⌋ mines | the density parameter is the independent variable everywhere | trang 2 |
| Effective label = label − flagged neighbours | every constraint's right-hand side | trang 2 |
| A sound inference procedure over two frontiers | both metrics are defined on its output | trang 3–4 |
| A SAT solver for the two polarity tests | the exact arm of every comparison | trang 4 |
| A GMUS extractor | the hardness metric C = \|S\| | trang 5 |

## Shared warnings

1. **Nothing here proves a phase transition.** The source shows it empirically and leaves sharpness open (trang 1, trang 9). All three skills are measurement tools.
2. **The transition band is an interval, never a point.** The only published statement is `0.2 < ρ < 0.3` (trang 4). No skill may output a single ρ_c.
3. **ρ ≈ 0.1 is a different threshold.** It is the percolation threshold of "mine or nonzero label" sites (trang 7–8), not the α transition. Skill 1 �9 (variant) and Skill 2 step 9 use it only as a geometry control.
4. **Boundary conditions are ambiguous in the source.** Definition 1 counts wrap-around neighbours (trang 2); the Figure 2 caption says no periodic conditions are used there (trang 4). Declare your choice.
5. **The published parameters are incomplete.** Density grid, SAT backend, standard-error method, seeds, and code are all absent (trang 3–9). Every skill marks the decisions you must make in its §11 editorial note.
6. **"Algorithmic barriers" is an empirical claim.** The k-set family is sound but incomplete, and its failure at the transition is observed, not proved (trang 6–7). Skill 3 must not be read as a lower bound.

## Heading template (identical in all 3 skills)

1. Mục đích & phạm vi · 2. Khi nào dùng / không dùng · 3. Đầu vào & điều kiện tiên quyết · 4. Quy trình thực thi · 5. Công thức & tham số · 6. Kiểm chứng & tiêu chí thành công · 7. Cạm bẫy & cảnh báo · 8. Ví dụ áp dụng · 9. Biến thể & mở rộng · 10. Truy vết nguồn · 11. Chủ đề & skill liên quan (Purpose & Scope, When to use, Inputs, Procedure, Formulas, Verification, Pitfalls, Worked example, Variants, Source traceability, Related).

## Coverage

[`_skill_coverage.md`](_skill_coverage.md) maps every procedural, rule-like and decision-bearing item in the source to a skill section or a topic, and lists what was deliberately left out of the skill set.

## Knowledge base links

- [`../knowledge_base/README.md`](../knowledge_base/README.md)
- [`../knowledge_base/facts_and_data.md`](../knowledge_base/facts_and_data.md)
- Raw source signpost: `knowledge_base/raw/pdf/dempsey_guinn_2021_phase_transition.md`
