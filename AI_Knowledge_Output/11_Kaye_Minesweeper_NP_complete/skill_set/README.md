---
source: np.pdf (Kaye 2000), 7 pages
topics: [skill set, README, hướng dẫn dùng skill, ánh xạ]
last_processed: 2026-12-10
---

# Skill Set — Minesweeper is NP-complete (Kaye 2000)

Three executable skills distilled from the paper. Each `SKILL.md` follows the 11-heading template (10 standard sections + a quick-reference appendix) and links back to the knowledge base with `../../knowledge_base/...` paths.

## Danh sách skill

| # | Skill | Answers | Source anchor |
|---|---|---|---|
| 1 | [`reduce-boolean-circuit-to-minesweeper`](reduce-boolean-circuit-to-minesweeper/SKILL.md) | How do I turn a Boolean circuit into a Minesweeper grid, and is a proposed mine pattern valid? | Figures 6–14 (trang 5–7) |
| 2 | [`prove-np-hardness-by-construction`](prove-np-hardness-by-construction/SKILL.md) | How do I write or audit a gadget-based NP-completeness proof? | trang 3–7 (reduction + construction + bound) |
| 3 | [`verify-minesweeper-consistency`](verify-minesweeper-consistency/SKILL.md) | Is this partial grid consistent, and is this square safe or mined? | trang 3–4 (rules + decision problem) |

## Chọn skill nào?

| Your task | Use |
|---|---|
| Encode a formula as cells; place wires, splitters, AND gates | **1** |
| Check that a construction is polynomial and answer-preserving | **2** |
| Decide consistency of a board; verify a certificate; answer "safe?" | **3** |
| Explain the paper end-to-end | read `../../knowledge_base/index.md` first |
| Explain why practical boards are still playable | `../../knowledge_base/topics/06_strengthened-result-and-consequences.md` |

## Quan hệ giữa ba skill

```text
prove-np-hardness-by-construction
        │  (supplies the obligations)
        ├──────────────► reduce-boolean-circuit-to-minesweeper
        │                  (builds the instance, checks a pattern)
        └──────────────► verify-minesweeper-consistency
                           (decides the instance the proof produces)
```

Skill 2 defines what a valid proof must contain. Skill 1 produces the constructed instance that the proof talks about. Skill 3 decides that instance, which is exactly the step the reduction must preserve.

## Ranh giới chung (shared boundaries)

All three skills inherit the source's limits:

1. **No figure layouts.** Figures 6–14 are lost; no skill reconstructs cell coordinates.
2. **No numeric $N$.** The $N \times N$ box size is "predeterminable" but never computed (trang 7).
3. **No claim of a polynomial solver.** The existence question is open (trang 7).
4. **No claim that real boards are hard.** The paper says the opposite is likely (trang 7).
5. **No claim about infinite boards or variants.** Outside this source.

## Cách dùng nhanh

1. Read the skill's *Khi nào dùng / khi nào KHÔNG dùng* section.
2. Assemble the required inputs listed in the table.
3. Follow the numbered procedure; do not skip the verification steps.
4. Check the acceptance criteria before returning a result.

## Kiểm tra tính nhất quán

[`_skill_coverage.md`](_skill_coverage.md) maps every section, claim and figure of the source to the topic and/or skill that covers it; it is the audit trail for this skill set.
