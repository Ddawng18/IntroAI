---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [skill set, README, quy ước 11 heading, danh mục skill, bảo trì]
last_processed: 2026-12-10
---

# Skill Set — Handbook of Satisfiability (excerpt) (Bộ kỹ năng)

## Bản đồ (Map)

| Skill | Use it when |
|---|---|
| [use-sat-terminology-correctly](use-sat-terminology-correctly/SKILL.md) | A term must match the Handbook's own definition (glossary of 11 entries, trang 59–61) |
| [trace-sat-algorithm-lineage](trace-sat-algorithm-lineage/SKILL.md) | An algorithm-to-algorithm edge must be justified from the chapter's own sentences |
| [cite-sat-history-with-page-numbers](cite-sat-history-with-page-numbers/SKILL.md) | A claim, date or number must be pinned to a page, including damaged or contested evidence |

## 1. Mục đích (Purpose)

Three narrow, composable procedures for working with this KB. They are deliberately small: each one enforces a discipline that is easy to violate when writing quickly — exact terminology, defensible lineage edges, and page-anchored citations.

## 2. Khi nào dùng (When to use)

- Before quoting Chapter 1 or Chapter 2 in any deliverable.
- When a draft contains "everyone knows" claims about SAT history.
- When a claim's page cannot be located, or when the page is one of the blank/figure pages.
- When building a timeline, a lineage diagram, or a glossary-driven writing aid.

## 3. Đầu vào (Inputs)

1. The draft text or question.
2. The KB: [index.md](../knowledge_base/index.md), [glossary.md](../knowledge_base/glossary.md), [facts_and_data.md](../knowledge_base/facts_and_data.md), [faq.md](../knowledge_base/faq.md), [_analysis_notes.md](../knowledge_base/_analysis_notes.md).
3. The raw extract: `raw/pdf/handbook_of_satisfiability_excerpt.md` (signposted from every skill).

## 4. Đầu ra (Outputs)

A corrected draft, plus the skill's own artefact: a term card, a lineage table, or a cited claim block. Each artefact is small enough to paste into a review comment.

## 5. Quy trình (Procedure) — the eleven-heading contract

Every `SKILL.md` in this set has **exactly eleven** H2 headings, in this order and with these bilingual titles. The contract is fixed so that skills can be diffed, machine-listed and taught uniformly.

| # | Heading | What belongs there |
|---|---|---|
| 1 | `## 1. Mục đích (Purpose)` | one paragraph: the discipline enforced |
| 2 | `## 2. Khi nào dùng (When to use)` | trigger situations |
| 3 | `## 3. Đầu vào (Inputs)` | files and questions needed |
| 4 | `## 4. Đầu ra (Outputs)` | the artefact produced |
| 5 | `## 5. Quy trình (Procedure)` | numbered steps |
| 6 | `## 6. Quy tắc quyết định (Decision rules)` | table of cases → actions |
| 7 | `## 7. Ví dụ (Worked example)` | one draft, corrected, with pages |
| 8 | `## 8. Mẫu câu trả lời (Response template)` | copy-paste skeleton |
| 9 | `## 9. Tiêu chí chất lượng (Quality criteria)` | checkable acceptance list |
| 10 | `## 10. Liên kết nguồn (Source links)` | `../../knowledge_base/…` links + raw signpost |
| 11 | `## 11. Nhật ký thay đổi (Change log)` | dated table |

A skill that needs a twelfth section is two skills.

## 6. Quy tắc quyết định (Decision rules)

| Situation | Skill to use |
|---|---|
| "Is this term used correctly?" | use-sat-terminology-correctly |
| "Who came before whom, and why?" | trace-sat-algorithm-lineage |
| "Which page proves this?" | cite-sat-history-with-page-numbers |
| Term + lineage at once | terminology first (it fixes the node names), then lineage |
| Lineage + citation | lineage first (it decides which edges exist), then citation per edge |
| Claim lives on a blank page or in a figure | citation skill, `[KHÔNG RÕ]` branch — no lineage or terminology work can rescue it |

## 7. Ví dụ (Worked example)

Draft sentence: *"GSAT, the ancestor of all modern SAT solvers, was introduced in 1992 and proved satisfiability thresholds."*

1. **Terminology:** "ancestor of all modern SAT solvers" is unsupported; the chapter says GSAT's success "sparked considerable interest in the AI community" (trang 46) `[KHÔNG RÕ: không có câu nào trong bản trích nói GSAT là tổ tiên của mọi solver hiện đại]`.
2. **Lineage:** GSAT (262) (1992) → HSAT (120), clause weighting, GWSAT (260) (1993) → WalkSAT (261) (1994) — stated (trang 46).
3. **Citation:** 1992 verified (trang 46); "proved satisfiability thresholds" is false — thresholds are proved for algorithms by probabilistic analysis (trang 40–42), not by GSAT.

Rewrite: *"GSAT (Selman, Levesque and Mitchell, 1992) is iterative best improvement with static restarts, and its success 'sparked considerable interest in the AI community' (trang 46); its variants HSAT, clause weighting and GWSAT followed within a year (trang 46). Threshold results are separate, coming from the analysis of algorithms such as UC, GUC and SC (trang 40–42)."*

## 8. Mẫu câu trả lời (Response template)

```
Skill: <name>
Input: <draft / question>
Result: <corrected text or artefact>
Evidence: (trang N) × k | biblio [n] × m
Flags: [KHÔNG RÕ: …] × j
Next: <other skill if needed>
```

## 9. Tiêu chí chất lượng (Quality criteria)

- Every skill has exactly the eleven headings above, numbered and bilingual.
- Every skill links into `../../knowledge_base/…` with at least three working targets.
- Every skill signposts the raw extract as `raw/pdf/handbook_of_satisfiability_excerpt.md`.
- No skill asserts anything that [facts_and_data.md](../knowledge_base/facts_and_data.md) contradicts.
- No skill contains an unfinished placeholder or an open marker.
- Front-matter is the same three fields everywhere: `source`, `topics`, `last_processed`.

## 10. Liên kết nguồn (Source links)

- [Knowledge base index](../knowledge_base/index.md) — section map used by all three skills.
- [Glossary](../knowledge_base/glossary.md) — the terminology skill's primary asset.
- [Facts and data](../knowledge_base/facts_and_data.md) — page-cited register behind all three skills.
- [Analysis notes](../knowledge_base/_analysis_notes.md) — damage and inconsistency registers.
- [_skill_coverage.md](_skill_coverage.md) — skill × KB coverage matrix.
- Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`.

## 11. Nhật ký thay đổi (Change log)

| Date | Change |
|---|---|
| 2026-12-10 | Skill set created: 3 skills, 11-heading contract fixed, coverage matrix added |
