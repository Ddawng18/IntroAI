---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [index, bản đồ KB, bảng tiết mục, điều hướng, độ phủ]
last_processed: 2026-12-10
---

# Index — coverage map of the excerpt (Bản đồ tra cứu)

## 1. File map

| File | Answers the question | Size class |
|---|---|---|
| [README.md](README.md) | What is in this KB, what conventions apply | meta |
| [glossary.md](glossary.md) | "What exactly does the Handbook mean by *structure* / *theory* / *model*?" | 11 verbatim entries |
| [facts_and_data.md](facts_and_data.md) | "In what year, by whom, in which venue, with which bound?" | register |
| [faq.md](faq.md) | 14 concrete questions with page-cited answers | Q&A |
| [_analysis_notes.md](_analysis_notes.md) | Where the source is damaged, inconsistent or silent | audit |
| [topics/01-concept-and-logic-roots.md](topics/01-concept-and-logic-roots.md) | Satisfiability as a logical concept, Aristotle → Henkin | §1.1–1.13 |
| [topics/02-history-by-period.md](topics/02-history-by-period.md) | The same history on a decade axis, −500 → 2006 | §1.2–1.27 |
| [topics/03-dpll-resolution-and-solver-refinement.md](topics/03-dpll-resolution-and-solver-refinement.md) | Resolution, proof complexity, DPLL engineering, worst-case bounds | §1.14–1.18 |
| [topics/04-tractable-classes-and-bdds.md](topics/04-tractable-classes-and-bdds.md) | Polynomial classes and BDDs | §1.19–1.20 |
| [topics/05-probabilistic-analysis-thresholds-and-local-search.md](topics/05-probabilistic-analysis-thresholds-and-local-search.md) | Random formulas, thresholds, SLS | §1.21–1.23 |
| [topics/06-optimization-relaxations-extensions-and-applications.md](topics/06-optimization-relaxations-extensions-and-applications.md) | MAX-SAT, SDP, pseudo-Boolean, QBF, applications | §1.24–1.27 |
| [topics/07-glossary-and-bibliography.md](topics/07-glossary-and-bibliography.md) | How Chapter 2 and the Bibliography are built | Chapter 2, tr.63–80 |

## 2. Section-by-section coverage

| Section | Title | Pages | Primary topic | Secondary |
|---|---|---|---|---|
| 1.1 | Preface: the concept of satisfiability | 7–10 | 01 | 07 (terms) |
| 1.2 | The ancients | 10–12 | 01 | 02 |
| 1.3 | The medieval period | 12–13 | 01 | 07 (epistemic/modal) |
| 1.4 | The renaissance | 13–14 | 01 | 02 |
| 1.5 | The first logic machine | 14 | 01 | 02 |
| 1.6 | Boolean algebra | 14–16 | 01 | 07 (Boolean algebra) |
| 1.7 | Frege, logicism, quantification logic | 16–17 | 01 | 02 |
| 1.8 | Russell and Whitehead | 17 | 01 | 02 |
| 1.9 | Gödel's incompleteness theorem | 17–18 | 01 | 02 |
| 1.10 | Effective process and recursive functions | 18–19 | 01 | 02 |
| 1.11 | Herbrand's theorem | 19 | 01 | 03 |
| 1.12 | Model theory and Satisfiability | 19–21 | 01 | 07 (structure) |
| 1.13 | Completeness of first-order logic | 21 | 01 | 07 (formal language) |
| 1.14 | Application of logic to circuits | 22–23 | 03 | 06 (applications) |
| 1.15 | Resolution | 23–25 | 03 | 02 |
| 1.16 | The complexity of resolution | 25–27 | 03 | 05 (resolution hardness) |
| 1.17 | Refinement of resolution-based SAT solvers | 27–29 | 03 | 02 |
| 1.18 | Upper bounds | 29–31 | 03 | 05 |
| 1.19 | Classes of easy expressions | 31–35 | 04 | 05 (class thresholds) |
| 1.20 | Binary Decision Diagrams | 35–36 | 04 | 06 (model checking) |
| 1.21 | Probabilistic analysis: SAT algorithms | 36–43 | 05 | 03 |
| 1.22 | Probabilistic analysis: thresholds | 43–46 | 05 | 04 |
| 1.23 | Stochastic Local Search | 46–47 | 05 | 06 (MAX-SAT context) |
| 1.24 | Maximum Satisfiability | 47–48 | 06 | 05 |
| 1.25 | Nonlinear formulations | 48–53 | 06 | — |
| 1.26 | Pseudo-Boolean Forms | 53–54 | 06 | — |
| 1.27 | Quantified Boolean formulas | 54–56 | 06 | 07 (prenex form) |
| Figure 1.1 | Parameter space of the variable width distribution | 39 | 05 | _analysis_notes |
| Figure 1.2 | Timeline of the history tree | 57–58 | 02 | _analysis_notes |
| Chapter 2 | Glossary (11 entries) | 59–61 | 07 | glossary.md |
| Bibliography | [1]–[297] | 63–80 | 07 | facts_and_data |

## 3. Navigation by question type

- **"What does term X mean here?"** → [glossary.md](glossary.md) first; if X is not one of the eleven entries (clause, literal, DPLL, threshold…), go to the section that uses it — the mapping is in [glossary.md](glossary.md#terms-used-by-chapter-1-that-have-no-glossary-entry).
- **"When did Y happen?"** → [facts_and_data.md](facts_and_data.md) §§1–6 (chronologies), or [topics/02](topics/02-history-by-period.md) for a decade narrative.
- **"Who worked on Z and what did they publish?"** → [facts_and_data.md](facts_and_data.md) §§7–11 (algorithms, persons, venues).
- **"What is the best known bound for …?"** → [facts_and_data.md](facts_and_data.md) §8, then the topic that owns the section.
- **"Which parts of the excerpt are unusable?"** → [_analysis_notes.md](_analysis_notes.md) §3.
- **"How do I cite this in an answer?"** → [README.md](README.md) (conventions) and the `## Nguồn gốc` section of the relevant topic.

## 4. Coverage statistics

| Metric | Value |
|---|---|
| Pages in excerpt | 80 (trang 1–80) |
| Pages with text layer | 75; blank: 2, 4, 5, 6, 62 (`_inventory.md`) |
| Chapter 1 sections covered | 27 of 27 (§1.1–1.27) |
| Glossary entries covered | 11 of 11 (verbatim) |
| Topic files | 7 |
| `[KHÔNG RÕ]` markers across the KB | see [_analysis_notes.md](_analysis_notes.md) §4 for the register |

## 5. Reading order for a newcomer

[README.md](README.md) → [topics/01](topics/01-concept-and-logic-roots.md) (what satisfiability *is*) → [topics/03](topics/03-dpll-resolution-and-solver-refinement.md) (the algorithm spine) → [topics/05](topics/05-probabilistic-analysis-thresholds-and-local-search.md) (where hardness lives) → [topics/06](topics/06-optimization-relaxations-extensions-and-applications.md) (where SAT is used) → [glossary.md](glossary.md) (check vocabulary before writing).

## 6. Nguồn gốc

Built from the raw extract `raw/pdf/handbook_of_satisfiability_excerpt.md` (markers `## [trang 1]`–`## [trang 80]`), the inventory `_inventory.md`, and the Contents page (trang 3).
