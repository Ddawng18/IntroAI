---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [skill set, README, hướng dẫn dùng skill]
last_processed: 2026-12-10
---

# Skill set — DPLH / Jeroslow–Wang (1990)

Three operational skills derived from one source: Jeroslow & Wang, *Solving
Propositional Satisfiability Problems*, Ann. Math. Artif. Intell. 1 (1990) 167–187.
Each skill is a self-contained procedure with formulas, pseudocode, verification
steps and traps, and each cites the paper by journal page.

## 1. Danh sách / Inventory

| Skill | Purpose | Primary source pages |
|---|---|---|
| [`implement-jw-branching-heuristic`](implement-jw-branching-heuristic/SKILL.md) | Score literals by $2^{-\text{length}}$, pick the branching variable and polarity exactly as §3.1 does | 172–173 |
| [`run-sat-benchmark-experiment`](run-sat-benchmark-experiment/SKILL.md) | Build the random non-Horn test set and the DPLH-vs-MIP comparison the way §4 does, without statistical or timing errors | 176–180, 181–186 |
| [`simplify-cnf-during-search`](simplify-cnf-during-search/SKILL.md) | Implement clausal chaining (CC/`DG`) and monotone fixing with linear-time incremental maintenance and correct restoration on backtrack | 169–170, 173–174 |

## 2. Khi nào dùng skill nào / Choosing a skill

- **"I need the branching rule"** → `implement-jw-branching-heuristic`. It gives the
  score, the tie-break, the alternative $m_j$ rule, and the $W(S) < 1$ certificate.
- **"I need to show my solver is faster"** → `run-sat-benchmark-experiment`. It fixes
  the generator semantics, the timing conventions, and the censored-data handling that
  the paper's tables depend on.
- **"My propagation is too slow / my backtracking corrupts state"** →
  `simplify-cnf-during-search`. It specifies the four data structures, the propagation
  loop, the monotone rule, and what must be trailed.
- **The three together** reproduce DPLH: simplify → score → branch → backjump.

## 3. Quy ước chung / Shared conventions

1. **Page citations.** `(trang N)` = journal page 167–187 of the source, not the PDF
   page. Raw extract: `raw/pdf/jeroslow_wang_1990_sat.md`, where PDF page *M* is
   marked `## [trang M]` and corresponds to journal page *M + 166*.
2. **Notation.** `$P_j$` = letter, `$\pm P_j$` = signed literal, `$p$` = clause length,
   `$S$` = current clause set, `$S_j^T$` / `$S_j^F$` = clauses containing $P_j$
   positively / negatively, $W(S) = \sum_p N_p/2^p$.
3. **No invention.** Where the paper is silent (incremental rescoring, tie-breaks in
   the alternative rule, "fathomed"), the skill says so and prescribes a defensible
   choice marked *engineering default*, never a paper claim.
4. **Language.** Headings bilingual (VI/EN); body text English.

## 4. Cấu trúc một skill / Anatomy of a skill

Every `SKILL.md` has exactly 11 `##` sections, in this order:

1. Khi nào dùng / When to use
2. Đầu vào & đầu ra / Inputs and outputs
3. Quy trình / Procedure
4. Công thức & tham số / Formulas and parameters
5. Mã giả / Pseudocode
6. Kiểm tra & xác minh / Verification
7. Lỗi thường gặp / Common pitfalls
8. Ngoại lệ & giới hạn / Exceptions and limits
9. Ví dụ chạy tay / Worked example
10. Nguồn & trích dẫn / Sources and citations
11. Chủ đề liên quan / Related topics and files

## 5. Nguồn / Provenance

All three skills cite `../../knowledge_base/topics/…` for explanation and
`raw/pdf/jeroslow_wang_1990_sat.md` for the primary text. Coverage per section of the
paper is tracked in [`_skill_coverage.md`](_skill_coverage.md); the KB entry point is
[`../knowledge_base/README.md`](../knowledge_base/README.md).
