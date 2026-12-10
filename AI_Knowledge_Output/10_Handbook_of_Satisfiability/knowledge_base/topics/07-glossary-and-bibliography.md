---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [glossary, thuật ngữ Handbook, bibliography, cấu trúc thư mục tham khảo, trích dẫn]
last_processed: 2026-12-10
---

# Topic 07 — The Glossary and the Bibliography (Chương 2 và Thư mục tham khảo)

## Bản đồ tiết mục (Section map)

| Part | Content | Pages |
|---|---|---|
| Chapter 2 | Glossary, 11 entries A→T, each headword followed by the page(s) where the term is discussed | 59–61 |
| — | Page 62 has no text layer | 62 |
| Bibliography | Items [1]–[297], author-alphabetical, no section headings | 63–80 |

## Tóm tắt

Chapter 2 is a glossary of eleven entries: algebraic structure, Boolean algebra, epistemic modifier, formal language, homomorphism, interpretation, modal modifier, model, prenex form, structure and theory (trang 59–61). Its format is distinctive: each headword is followed by the page reference used in Chapter 1 where the term is introduced, so the glossary doubles as an index into the chapter's conceptual vocabulary — for example "structure: (8,60)" points to its two occurrences (trang 61).

The Bibliography is a single alphabetical list of 297 items, from Achlioptas [1] to Zhao and Zhang [297], with no thematic grouping (trang 63–80). Because the excerpt contains only this list and no other chapters, the bibliography is the only evidence in the excerpt for what the rest of the Handbook covers — but it is *evidence of citation*, not of content (trang 3).

## Nội dung chi tiết

**What the glossary contains (trang 59–61).** The entries are of two kinds. The logical-semantic core is covered by **algebraic structure**, **Boolean algebra**, **formal language**, **homomorphism**, **interpretation**, **model**, **structure** and **theory**; the grammatical categories of the medieval chapters are covered by **epistemic modifier** and **modal modifier**; the QBF section is covered by **prenex form** (trang 59–61). This distribution mirrors the chapter's own trajectory: eight entries serve sections 1.1–1.13, two serve the sentence-level analysis in section 1.3, and one serves section 1.27.

Two definitions are unusually long and are effectively mini-articles. **formal language** is defined as "an unordered pair {A, F} where F is a set of finite-length sequences of elements taken from a set A of symbols", followed by the four sets of non-logical symbols of a first-order language — constants `C`, predicates `P` with arity `α(P)`, functions `F` with arity `α(f)`, and the quantifier symbols `{∀,∃}` (trang 59). **structure** is given twice: first as a pair `A = ⟨D, R⟩` with a non-empty domain and an interpretation, then in the alternative algebraic form `A = ⟨D, {P^A}, {f^A}, {c^A}⟩` with the three arity conditions `P^A ⊆ D^{α(P)}`, `f^A : D^{α(f)} → D` and `c^A ∈ D` (trang 61). The chapter notes on trang 8 that this traditional algebraic notation "is stated in the glossary, Page 61, and used in Section 1.6" — so the glossary is load-bearing for Section 1.6, not decorative.

The entries also fix the **satisfaction/truth** vocabulary that Section 1.12 builds. **interpretation** is defined as "a homomorphism h : A → B from the syntax of a formal language viewed as an algebraic structure to semantic values in some other structure. The structure B is said to be a model" (trang 60). **model** is "a model of a theory T consists of a structure in which all sentences of T are true" (trang 60). **theory** is "a set of sentences in a language L", closed if closed under the usual rules of inference (trang 61).

**What the bibliography shows (trang 63–80).** The list is dense and its structure is informative. The oldest item is Herlinus and Dasypodius (1566) [148]; other pre-1900 items include Jevons (1870) [164], Venn (1880) [287], Peirce-related material [194], [280], Frege-era material via [192], and Herbrand-adjacent material. The most recent items are dated 2006–2008: [19], [51], [70], [158], [184], [265], [286] (trang 66–79). Venues recur heavily: *Journal of the Association for Computing Machinery*, *SIAM Journal on Computing*, *Theoretical Computer Science*, *Discrete Applied Mathematics*, *Information Processing Letters*, *Journal of Algorithms*, *Random Structures and Algorithms*, *Artificial Intelligence*, *Journal of Automated Reasoning*, *Annals of Mathematics and Artificial Intelligence*, *Information and Computation*, *Combinatorica*, *Nature*, *Science*, *Physical Review E*, *Bell System Technical Journal*, *IBM Journal of Research and Development*, *IEEE Transactions on Computers*, *Mathematical Programming*, *Operations Research*, and conference proceedings of ACM STOC, IEEE FOCS, ACM-SIAM SODA, AAAI, IJCAI, SAT, CP, DAC, ICCAD, TACAS, CSL, ICALP, STACS, COCOON and SOFSEM (trang 63–80). Several entries are technical reports or URLs, e.g. [12] (PBS4), [145] (SDP page) and [264] (Shannon's thesis at `http://hdl.handle.net/1721.1/11173`) (trang 64, 71, 78).

**How to use the numbering.** The chapter cites by bracketed number in parentheses, e.g. "(278)" for Tseitin, "(223)" for Chaff, "(204)" for GRASP (trang 24, 28–29). This makes the bibliography the resolution table for every citation in the KB. Two hazards follow. First, several numbers are cited with a year in the text that differs from the bibliography (see below). Second, some citations are marked `,` (a repeated author) in the printed list, so the author must be read from the previous item — for example "[2] , Lower bounds for random 3-sat via differential equations" continues Achlioptas from [1] (trang 63).

## Mốc thời gian & số liệu

| Fact | Value | Page |
|---|---|---|
| Glossary entries | 11 | 59–61 |
| Bibliography items | 297 ([1]–[297]) | 63–80 |
| Earliest item | Herlinus and Dasypodius, 1566 [148] | 71 |
| Latest items | 2006–2008, e.g. [19], [286] | 66, 79 |
| Pages with no text layer | 2, 4, 5, 6, 62 | per marker |
| Page markers in excerpt | 1–80 | — |

## Ngoại lệ & cảnh báo

- **Page 62 is empty**, and it sits between the last glossary entry (trang 61) and the Bibliography (trang 63), so any glossary entry on that page is lost `[KHÔNG RÕ: tr.62 không có lớp văn bản, có thể chứa mục glossary tiếp theo]`.
- `[KHÔNG RÕ: mục "algebraic structure: (8)" và "structure: (8,60)" cùng trỏ tr.8; glossary dùng số trang của Chương 1, không phải số trang của chính nó]`.
- The glossary is **not alphabetically complete for SAT**: no entry for clause, literal, resolution, DPLL, CNF, satisfiability itself, threshold or unit propagation appears on trang 59–61 `[KHÔNG RÕ: các thuật ngữ SAT cốt lõi không có mục riêng trong Chương 2 của bản trích]`.
- Bibliography entries [107] and [108] both carry pages 103–106 in *Discrete Applied Mathematics*/[108] *Information Processing Letters*, which looks like a transcription error in the source (trang 70).
- Repeated-author entries print as `[n] ,` with the author omitted (trang 63, 71).
- The excerpt's bibliography cannot be used to infer the *content* of chapters not included; only that they are cited (trang 3).

## Nguồn gốc

Chapter 2, "Glossary", pages 59–61, and "Bibliography", pages 63–80. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 59]`–`## [trang 80]`. Verbatim definitions are transcribed in [glossary.md](../glossary.md); the citation-number map is in [facts_and_data.md](../facts_and_data.md).

## Chủ đề liên quan

- [Glossary (verbatim)](../glossary.md) — the 11 definitions quoted exactly.
- [Topic 01 — Concept and logic roots](01-concept-and-logic-roots.md) — where eight of the eleven terms are used.
- [Topic 06 — MAX-SAT, relaxations, extensions and applications](06-optimization-relaxations-extensions-and-applications.md) — where *prenex form* is used.
- [Skill: use-sat-terminology-correctly](../../skill_set/use-sat-terminology-correctly/SKILL.md).
