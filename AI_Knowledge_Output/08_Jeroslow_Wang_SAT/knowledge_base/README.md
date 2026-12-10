---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [README, tổng quan, hướng dẫn sử dụng, cấu trúc KB]
last_processed: 2026-12-10
---

# KB — Jeroslow & Wang (1990), *Solving Propositional Satisfiability Problems*

Bilingual scaffold, English content. This knowledge base distils one 21-page
journal article and nothing else.

## 1. Source card / Thẻ nguồn

| Field | Value |
|---|---|
| Authors | Robert G. Jeroslow (deceased; research partially supported by NSF grant DMS-8513970) and Jinchang Wang |
| Affiliation | College of Management, Georgia Institute of Technology, Atlanta, GA 30332, USA |
| Title | Solving Propositional Satisfiability Problems |
| Venue | Annals of Mathematics and Artificial Intelligence **1** (1990) 167–187 |
| Length | 21 pages (journal pages 167–187) |
| Publisher line | J.C. Baltzer A.G. Scientific Publishing Company |
| Keywords (author-supplied) | Satisfiability problem, branch-and-bound, propositional logic |
| Raw extract | [`raw/pdf/jeroslow_wang_1990_sat.md`](raw/pdf/jeroslow_wang_1990_sat.md) — 21 pages, full text layer |
| Inventory | [`_inventory.md`](_inventory.md) |

**One-paragraph abstract of the source.** The paper describes `DPLH`, a list-processing
tree-search algorithm for propositional satisfiability, built on the Davis–Putnam
procedure in Loveland form (`DPL`) and equipped with a single heuristic that acts as
splitting rule, subproblem-selection rule and incumbent finder (trang 167, 172, 174).
On randomly generated non-Horn instances on a CDC CYBER 180/855, DPLH is reported to
be "typically about 8 to 10 times faster than APEX IV", a commercial general MIP code,
with the gap widening on harder instances (trang 180). Appendix B adds four further
experiments, including the "balls and slots" family that the authors call the hardest
problem they met (trang 181–186).

## 2. Cấu trúc / Layout

`knowledge_base/` holds `README.md`, `index.md`, `glossary.md`, `facts_and_data.md`,
`faq.md`, `_analysis_notes.md`, the pre-existing `_inventory.md`, the raw extract
`raw/pdf/jeroslow_wang_1990_sat.md`, and six topic files in `topics/`:
`01_sat_problem_and_notation`, `02_dpl_algorithm`, `03_jeroslow_wang_heuristic`,
`04_dplh_search_and_control`, `05_experiments_results`,
`06_complexity_and_discussion`.
`skill_set/` holds `README.md`, `_skill_coverage.md` and three skills:
`implement-jw-branching-heuristic`, `run-sat-benchmark-experiment`,
`simplify-cnf-during-search`.

## 3. Quy ước / Conventions

**Citations.** Every factual claim carries `(trang N)`, where *N* is the **journal**
page number printed in the running head (167–187). The raw extract marks PDF pages
1–21 as `## [trang M]`; the mapping is `N = M + 166` (PDF p. 1 = journal 167,
PDF p. 21 = journal 187). Each topic file's Section map gives both columns so any
statement can be located in the raw file in one step.

**Formulas.** LaTeX inside `$...$` (inline) or `$$...$$` (display). Notation follows
trang 169, not the OCR: `∨` for disjunction, `∧` for conjunction, `¬` for negation,
`$P_j$` for letters, `$\pm P_j$` for a signed literal.

**Uncertainty.** Where the source is unreadable, contradictory or silent, the text
carries `[KHÔNG RÕ: <what is unclear and why>]` rather than a guess. Known
ambiguities are collected in [`_analysis_notes.md`](_analysis_notes.md) §4.

**Provenance.** No statement in this KB comes from any source other than the paper.
Background that a reader would normally import (CDCL, modern JW scoring variants,
phase-transition theory) is deliberately **not** stated as fact here; where the paper
is silent, that silence is reported as silence.

**Numbers.** All nine tables are transcribed in full in
[`facts_and_data.md`](facts_and_data.md). Derived quantities (recomputed ratios, the
clause-count formula check, the recursion check) are explicitly labelled as computed.

## 4. Đọc theo nhu cầu / Reading paths

| If you want to … | Read |
|---|---|
| implement the branching heuristic | [03](topics/03_jeroslow_wang_heuristic.md) → [skill_set/implement-jw-branching-heuristic](../skill_set/implement-jw-branching-heuristic/SKILL.md) |
| understand the full algorithm and its control flow | [02](topics/02_dpl_algorithm.md) → [04](topics/04_dplh_search_and_control.md) |
| reproduce or audit the experiments | [05](topics/05_experiments_results.md) → [facts_and_data](facts_and_data.md) → [skill_set/run-sat-benchmark-experiment](../skill_set/run-sat-benchmark-experiment/SKILL.md) |
| implement CC and monotone fixing efficiently | [02](topics/02_dpl_algorithm.md) §CC → [skill_set/simplify-cnf-during-search](../skill_set/simplify-cnf-during-search/SKILL.md) |
| quote the paper's claims about complexity | [06](topics/06_complexity_and_discussion.md) (note: no theorem exists) |
| check whether a number is trustworthy | [facts_and_data](facts_and_data.md) §10, [_analysis_notes](_analysis_notes.md) |

## 5. Phạm vi & chất lượng / Scope and quality

- **Covered in full:** §1, §2 (2.1–2.3), §3 (3.1–3.4), §4 (4.1–4.3), Appendix A,
  Appendix B (Experiments 1–4), all nine tables, all 13 references.
- **Not invented:** the paper never names a "Jeroslow–Wang heuristic", never proves a
  complexity bound for DPLH, and never defines "fathomed"; all three facts are
  recorded as such (trang 172, 174, 181 vs the absence of a definition).
- **OCR defects:** the extract mangles logical symbols throughout and garbles three
  table headers and several formulas. Each reconstruction is justified in
  [`_analysis_notes.md`](_analysis_notes.md) §2–§3; each unresolved cell carries a
  `[KHÔNG RÕ]` marker.
- **Skills:** three operational skills are derived from this source in
  [`../skill_set/`](../skill_set/README.md); coverage is tracked in
  [`_skill_coverage.md`](../skill_set/_skill_coverage.md).

## 6. Ghi công / Attribution

Jeroslow, R.G. and Wang, J., "Solving Propositional Satisfiability Problems",
*Annals of Mathematics and Artificial Intelligence* 1 (1990) 167–187. All page
references in this KB point into that article; the raw text is reproduced in
`raw/pdf/` for traceability only.
