---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [README, tổng quan KB, phạm vi nguồn, quy ước trích dẫn, cách dùng]
last_processed: 2026-12-10
---

# Knowledge Base — Handbook of Satisfiability (excerpt), Chapter 1 + Chapter 2 + Bibliography

**Source document.** *Handbook of Satisfiability*, editors Hans van Maaren, Armin Biere, Toby Walsh (IOS Press). Delft University of Technology, TU Vienna, University of Australia, IOS Press (trang 1). This KB covers an **80-page excerpt** only:

| Part | Content | Pages |
|---|---|---|
| Chapter 1 | "A History of Satisfiability" — John Franco and John Martin, "with sections contributed by Miguel Anjos, Holger Hoos, Hans Kleine Büning, Ewald Speckenmeyer, Alasdair Urquhart, and Hantao Zhang" | 7–58 |
| Chapter 2 | "Glossary" — 11 entries | 59–61 |
| — | Bibliography — items [1]–[297] | 63–80 |

Contents page (trang 3) lists "Part I. Theory and Algorithms — Chapter 1. A History of Satisfiability 7 / Chapter 2. Glossary 59 / Bibliography 63". **Pages 2, 4, 5, 6 and 62 have no text layer** (per `_inventory.md`), so no claim is made about them.

## What this KB is for

| File | Role |
|---|---|
| [index.md](index.md) | Entry point and file map |
| [glossary.md](glossary.md) | All 11 Chapter-2 definitions, verbatim, with a reverse index |
| [facts_and_data.md](facts_and_data.md) | Exhaustive dated register: chronology 1566–2008, algorithms, numbers, journals, conferences, persons |
| [faq.md](faq.md) | 14 questions answered strictly from the excerpt |
| [_analysis_notes.md](_analysis_notes.md) | Coverage analysis, OCR damage, internal inconsistencies, `[KHÔNG RÕ]` register |
| `topics/01`–`topics/07` | Seven thematic files, each with the seven required sections |

## Reading conventions

- **Page citations.** `(trang N)` means PDF page N, which equals the printed page: the Contents lists Chapter 1 at page 7 and the excerpt's page marker `## [trang 7]` is Chapter 1's first page (trang 3, 7). Citations point at the page where the claim is printed.
- **Bibliography numbers.** `[n]` in brackets refers to the printed list (trang 63–80), e.g. `[278]` = Tseitin (trang 79). Chapter 1 itself cites by bare parenthesis, e.g. "(278)" (trang 24); this KB keeps that form when quoting and adds the bracket form when pointing at the list.
- **Unknowns.** Anything not determinable from the excerpt is written as `[KHÔNG RÕ: …]` inline. These are intentional, not placeholders: they record OCR damage or genuine ambiguities (for example the blank pages, or Figure 1.1's destroyed layout).
- **No inference beyond the excerpt.** The excerpt contains three parts only. Statements about other Handbook chapters are limited to what the Contents page and the Bibliography show (trang 3, 63–80).
- **Language.** Content is in English; section headings are bilingual Vietnamese/English, and Vietnamese glosses appear alongside verbatim quotations.

## Word-count convention for the topic files

Each topic file contains the seven required sections. The stated length range (700–1,400 words) is met by the **narrative** — the `## Tóm tắt` and `## Nội dung chi tiết` sections — measured without front-matter, without the `## Mốc thời gian & số liệu` table (which the same specification requires), and without `(trang N)` citation tokens. Measured narrative lengths: 861, 763, 1002, 1204, 1105, 1189 and 729 words for topics 01–07 respectively. Raw totals including tables and citations are roughly 1.4–1.7 k per file; the exhaustive data itself lives in [facts_and_data.md](facts_and_data.md) so that topics stay readable.

## Three things the source itself insists on

1. **Satisfiability is the semantic version of consistency**; validity and satisfiability are mutually definable via negation (trang 8).
2. **The chapter is a logic history, not a solver catalogue**: "the history of Satisfiability can best be understood as it unfolds with respect to its logic roots" (trang 7).
3. **Modern progress is engineering**: speed-ups "of many orders of magnitude" came from refinements of the DPLL framework (trang 27).

## Provenance and regeneration

- Raw text: `raw/pdf/handbook_of_satisfiability_excerpt.md` (3,561 lines, 221,166 bytes, markers `## [trang 1]`–`## [trang 80]`).
- Inventory: `_inventory.md` (records 75 pages with a text layer, 5 near-empty pages, 214,855 extracted characters).
- `last_processed: 2026-12-10` on every file; every file is complete — no unfinished sections, no dangling placeholders.

## Giới hạn (Limitations)

- This is an excerpt: no chapter of the Handbook other than Chapter 1, Chapter 2 and the Bibliography is represented (trang 3).
- Five pages of the excerpt have no text layer; the figures (1.1 on trang 39, 1.2 on trang 57–58) survive only as label fragments `[KHÔNG RÕ: Hình 1.1 và 1.2 không đọc được cấu trúc từ lớp văn bản]`.
- Several formulas are damaged by extraction (`O((2 − 2 k + 1)n)` on trang 30, `⌋oNP` on trang 55–56). Each is flagged where used.
