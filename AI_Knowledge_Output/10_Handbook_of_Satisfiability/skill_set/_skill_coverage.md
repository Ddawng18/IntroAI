---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [skill coverage, ma trận phủ, kiểm chứng, bảo trì skill]
last_processed: 2026-12-10
---

# Skill Coverage — skill × KB matrix (Ma trận phủ)

## 1. Mục đích (Purpose)

Record which parts of the source each skill actually exercises, so that a reader knows a skill's blind spots and a maintainer knows what to re-check when the KB changes.

## 2. Khi nào dùng (When to use)

- Adding a fourth skill or editing a KB file: check the matrix before and after.
- Auditing whether the skill set covers the source or only a comfortable slice of it.
- Deciding which skill to load first for a composite task.

## 3. Đầu vào (Inputs)

The three `SKILL.md` files, the seven topic files, and the four KB support files ([glossary.md](../knowledge_base/glossary.md), [facts_and_data.md](../knowledge_base/facts_and_data.md), [faq.md](../knowledge_base/faq.md), [_analysis_notes.md](../knowledge_base/_analysis_notes.md)).

## 4. Đầu ra (Outputs)

The matrix in §5, the gap list in §6, and the re-check triggers in §8.

## 5. Quy trình (Procedure) — the matrix

| KB asset | use-sat-terminology-correctly | trace-sat-algorithm-lineage | cite-sat-history-with-page-numbers |
|---|---|---|---|
| Chapter 2 glossary (trang 59–61) | **primary** (all 11 entries) | — | secondary (verbatim quoting) |
| §1.1–1.13 concept history (trang 7–21) | **primary** (structure, model, theory, satisfaction) | secondary (Herbrand → Henkin lineage) | primary (pre-1930 dates) |
| §1.14–1.18 DPLL/resolution (trang 22–31) | secondary (clause, resolution, width, autarky) | **primary** (the algorithm spine) | primary (all lower bounds) |
| §1.19–1.20 classes and BDDs (trang 31–36) | secondary (q-Horn, SLUR, ZDD) | secondary (BDD branch) | secondary |
| §1.21–1.23 probabilities and SLS (trang 36–47) | secondary (threshold, myopic, UC/GUC/SC) | **primary** (GSAT → WalkSAT branch) | primary (threshold numbers) |
| §1.24–1.27 MAX-SAT/SDP/PB/QBF (trang 47–56) | secondary (posiform, prenex) | secondary (PBS/Galena line) | secondary |
| Figure 1.1 (trang 39) | — | forbidden as evidence | **flagged** (damaged) |
| Figure 1.2 (trang 57–58) | — | forbidden as evidence | **flagged** (damaged) |
| Bibliography (trang 63–80) | — | dates for nodes | **primary** (bibliography-only facts) |

Legend: **primary** = the skill's main evidence; secondary = used on demand; — = not used; **flagged** = the skill must emit a `[KHÔNG RÕ]`.

## 6. Quy tắc quyết định (Decision rules)

| Situation | Decision |
|---|---|
| A term is needed but has no glossary entry | terminology skill → reverse index → cite the section; never invent a Chapter-2 citation |
| An edge is needed between two algorithms in different sections | lineage skill; if no connective exists, downgrade to "inferred co-evolution" and flag |
| A number is needed from Figure 1.1 or 1.2 | citation skill; refuse the number and emit `[KHÔNG RÕ]` |
| A date exists only in the bibliography | citation skill; label it "bibliography-only" |
| A skill would need a twelfth heading | split into two skills instead |

## 7. Ví dụ (Worked example)

Task: *"Explain why unit propagation matters, with evidence."*

1. **Terminology:** "unit propagation" is not a glossary entry (trang 59–61); its first substantive use is the one-literal/unit-clause rule (trang 24).
2. **Lineage:** the rule is present in the 1958 manuscript, kept in DPLL (1962), and unit propagation drives the average-case region in Figure 1.1 via (109) (1993) (trang 24, 40).
3. **Citation:** "empirically and theoretically demonstrated importance of unit propagation in DPLL algorithms" (trang 40); the class SLUR is *defined* by unit propagation with one-level lookahead (trang 32–33).

Coverage used: all three skills, four topic files. No `[KHÔNG RÕ]` required.

## 8. Tiêu chí chất lượng (Quality criteria)

- Every KB file appears in at least one row of §5.
- No skill is marked **primary** for a figure.
- The gap list in §9 is non-empty or explicitly states "none".
- The matrix is re-checked whenever a topic file is renamed or added.

## 9. Gaps (Những chỗ trống)

1. **No skill covers the threshold mathematics** (sharp vs coarse thresholds, second-moment method). A fourth skill — `reason-about-random-formula-thresholds` — would be the natural addition; it is deliberately omitted here to keep the set at three.
2. **No skill covers the QBF extension** (prefix types, Q-resolution).
3. **No skill covers the SDP/posiform layer** (Gap relaxation, SOS variants).
4. Figures 1.1 and 1.2 are covered only negatively: every skill is taught to refuse them.
5. The bibliography is covered only as a date-resolver; no skill teaches "find the paper that proves X".

## 10. Liên kết nguồn (Source links)

- [Skill set README](README.md) — the 11-heading contract.
- [use-sat-terminology-correctly](use-sat-terminology-correctly/SKILL.md), [trace-sat-algorithm-lineage](trace-sat-algorithm-lineage/SKILL.md), [cite-sat-history-with-page-numbers](cite-sat-history-with-page-numbers/SKILL.md).
- [Knowledge base index](../knowledge_base/index.md) — section map the matrix refers to.
- Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`.

## 11. Nhật ký thay đổi (Change log)

| Date | Change |
|---|---|
| 2026-12-10 | Matrix created for 3 skills × 9 KB assets; gap list recorded |
