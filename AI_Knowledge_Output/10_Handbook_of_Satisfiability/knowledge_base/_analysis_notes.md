---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [phân tích nguồn, độ phủ, lỗi OCR, mâu thuẫn nội tại, KHÔNG RÕ, phương pháp]
last_processed: 2026-12-10
---

# Analysis Notes — source audit (Ghi chú phân tích nguồn)

## 1. What was read, and how

The whole excerpt was read end to end: `raw/pdf/handbook_of_satisfiability_excerpt.md`, 3,561 lines, 221,166 bytes on disk, with 80 page markers `## [trang 1]`–`## [trang 80]`. The inventory (`_inventory.md`) reports 80 pages, 214,855 extracted characters, 75 pages with a text layer and 5 near-empty pages (2, 4, 5, 6, 62). Every statement in the KB was mapped to a page marker; every date, name and number was cross-checked against the chapter's own text first and against the bibliography (trang 63–80) second, with the source of each date recorded in [facts_and_data.md](facts_and_data.md) (the word "biblio" marks dates that come only from the reference list).

**Structure recovered from the source itself.** Contents (trang 3): "Part I. Theory and Algorithms / Chapter 1. A History of Satisfiability 7 / Chapter 2. Glossary 59 / Bibliography 63". Chapter 1 runs trang 7–56, with Figures 1.1 (trang 39) and 1.2 (trang 57–58) between the text and Chapter 2. The chapter has 27 numbered sections; section-level attributions appear in headings: "1.16. The complexity of resolution (Urquhart)", "1.18. Upper bounds (Speckenmeyer)", "1.23. Stochastic Local Search (Hoos)", "1.24. Maximum Satisfiability (Zhang)", "1.25. Nonlinear formulations (Anjos)", "1.27. Quantified Boolean formulas (Kleine Büning)" (trang 25, 29, 46, 47, 48, 54).

**Page-number identity.** The PDF page and the printed page coincide: the Contents sends Chapter 1 to page 7 and the marker `## [trang 7]` is the chapter's opening page; the glossary entry "algebraic structure: (8)" points at printed page 8, which is `## [trang 8]` (trang 8, 59). This is why `(trang N)` is a safe citation form throughout the KB.

## 2. Coverage achieved

| Element | Count | Status |
|---|---|---|
| Chapter 1 sections | 27 | all covered (topics 01–06) |
| Glossary entries | 11 | all transcribed verbatim (glossary.md) |
| Bibliography items | 297 | structure described; the ~250 items referenced in Chapter 1's prose are dated in facts_and_data |
| Figures | 2 | neither reconstructable — see §3 |
| Tables in the source | 0 beyond Figures 1.1/1.2 and the chapter's inline displays | n/a |

Deliberate division of labour: topic files carry narrative plus a page-cited milestone table; [facts_and_data.md](facts_and_data.md) carries the exhaustive register (chronology by year, algorithms, numbers, journals, conferences, persons). This keeps the topics readable while preserving every date, name and venue the chapter names.

## 3. Damage in the text layer

- **Pages with no text layer: 2, 4, 5, 6, 62.** Page 2 follows the title page (trang 1) and page 3 is the Contents, so page 2 is most likely a copyright/series page; pages 4–6 precede Chapter 1 and are most likely preface/editorial matter; page 62 sits between the glossary (trang 61) and the Bibliography (trang 63), so it probably continues the glossary or starts the bibliography `[KHÔNG RÕ: tr.2, 4, 5, 6, 62 không có lớp văn bản; không suy đoán nội dung]`.
- **Figure 1.1 (trang 39)** survives as scattered characters: rows of `A`, `@`, `S`, `?`, `6` and a few axis labels (`m−1/2`, `m1/2`, `.p n`, `m−2`, `m−1`, `1`, `m/n`) followed by the line labels Goldberg, Counting, Backtracking, Pure Literals, Limited Resolution, Unit Clauses, Probe Order Backtracking. The partition itself cannot be redrawn `[KHÔNG RÕ: hình 1.1 chỉ còn nhãn, không còn hình học]`.
- **Figure 1.2 (trang 57–58)** is a timeline whose axis labels (−500, 1700, 1800, 1850, 1880, 1900, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2006) are printed as a flat list, with node labels printed separately in no determinable order. Any label→decade pairing would be invention `[KHÔNG RÕ: ánh xạ nhãn–năm của Hình 1.2 không xác định được]`. Also, the figure shows a "Survey propagation" node that "is shown on the chart but is not mentioned in the text" (trang 58).
- **Formulas.** `O((2 − 2 k + 1)n)` on trang 30 is a flattened `O((2 − 2/(k+1))^n)` — fixed by the printed values 1.5/1.6/1.666. `⌋oNP` on trang 55–56 is `coNP`. `⁄=` is `≠` and `¯P` is the complement of `P` on trang 11. Umlauts split as `G¨odel`, `Kleine B¨uning`, `Sch¨oning`, `Chv´atal`, `Szemer´edi`. Ligatures print as `ﬁ`/`ﬂ` ("Satisﬁability", "deﬁnition").
- **Running-text typos in the source** (not OCR): "concensus" (trang 23), "outragiously" (trang 35), "Satisﬁsﬁability" (trang 27), "absorbtion" (trang 59, kept in the verbatim glossary), "Criegnou" in bibliography [81] (trang 68), "Grighori" for Grigori Tseitin (trang 26), "Herlinus" (biblio [148]).

## 4. Internal inconsistencies (source vs source)

| # | Text says | Bibliography says | Where |
|---|---|---|---|
| 1 | "Achlioptas, Moore, and Perez (6; 7)" | [7] "D. Achlioptas and Y. Peres"; [6] "Achlioptas and C. Moore" | trang 41 vs 63 |
| 2 | "Limited Resolution (107) (1991)" | [107] dated 1986 | trang 38 vs 70 |
| 3 | "the class of (270) (1991)" | [270] Swaminathan and Wagner, 1995 | trang 33 vs 78 |
| 4 | "Franco and Ho (110) (1988)" | [110] "1988/89" | trang 37 vs 70 |
| 5 | [107] and [108] both "103–106" | same page range, two different journals | trang 70 |
| 6 | Haken's result quoted with no year in text | [135] dated 1985 | trang 26 vs 71 |
| 7 | Lovász theta "at least to" Lovász, no year | [200] dated 1979 | trang 48 vs 74 |
| 8 | "`(`107`)` (1991)" used for Limited Resolution | see #2 | trang 38 |

None of these changes a technical claim; all are recorded so that a reader citing the chapter does not inherit an error silently.

## 5. What the source does not contain

- **No statement about any other Handbook chapter.** The excerpt has only Chapter 1, Chapter 2 and the Bibliography (trang 3). The Bibliography lists works by other Handbook authors, but that is citation evidence, not content evidence.
- **No glossary entry for the core SAT vocabulary** — clause, literal, CNF, DNF, resolution, DPLL, BDD, autarky, threshold, MAX-SAT, QBF, posiform (trang 59–61) `[KHÔNG RÕ: Chương 2 của bản trích không định nghĩa các thuật ngữ SAT cốt lõi]`. Their definitions must be taken from the running text.
- **No definition of "satisfiability" in Chapter 2** even though it is the book's central term; the definition is only in Section 1.1 (trang 8).
- **No dates after 2006** in the narrative (trang 57–58), although bibliography items run to 2008.
- **No explicit statement of the Handbook's overall chapter list** beyond the three parts in the excerpt.

## 6. Register of `[KHÔNG RÕ]` markers in this KB

1. Pages 2, 4, 5, 6, 62 lack a text layer — content unknown (README, topics 01, 07, faq).
2. Figure 1.1's geometry is unrecoverable (topic 05, faq).
3. Figure 1.2's label→decade mapping is unrecoverable; its "Survey Propagation" node is unmentioned in the text (topic 02, faq).
4. `|=` is used for both logical truth and theorem-hood on trang 9 (topic 01).
5. "Perez" vs "Peres" (topic 05, §4 item 1 here).
6. "Limited Resolution (107) (1991)" vs 1986 (topic 05, §4 item 2 here).
7. `restrict (72)` vs `constrain (73)`: same authors, same year, two papers not distinguished in the text (topic 04).
8. `O((2 − 2 k + 1)n)` damaged formula (topic 03).
9. `⌋oNP` damaged symbol (topic 06).
10. Haken's year known only from the bibliography (topic 03).
11. Lovász's year known only from the bibliography (topic 06).
12. Glossary's "algebraic structure: (8)" and "structure: (8,60)" both point to printed page 8 (topic 07).
13. No core SAT terms in the glossary (glossary.md, topic 07).
14. Reference [107] vs [108] page-range collision (topic 07).

## 7. Editorial decisions taken

- **Bilingual headings, English body**, as required. Vietnamese appears in the H2 headings, in short glosses in [glossary.md](glossary.md), and inside `[KHÔNG RÕ: …]` annotations.
- **Length.** Topic files meet 700–1,400 words on the narrative sections (`Tóm tắt` + `Nội dung chi tiết`), excluding the mandated `Mốc thời gian & số liệu` table, front-matter and citation tokens. Measured narrative lengths are recorded in [README.md](README.md).
- **Verbatim where it matters.** Chapter 2 is quoted, not paraphrased, because the glossary is the chapter's main asset; only ligatures and line-break hyphenation are normalised.
- **No silent gaps.** Where the excerpt is silent or damaged, a `[KHÔNG RÕ]` marker is placed at the point of use rather than in a distant appendix.

## 8. Nguồn gốc

Raw extract `raw/pdf/handbook_of_satisfiability_excerpt.md`; inventory `_inventory.md`; Contents page trang 3; glossary trang 59–61; bibliography trang 63–80.
