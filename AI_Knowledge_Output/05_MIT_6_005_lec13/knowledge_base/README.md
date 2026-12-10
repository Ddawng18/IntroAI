---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [knowledge base, data abstraction, SAT solver, DPLL, MIT 6.005]
last_processed: 2026-12-10
---

# README — Knowledge Base for MIT 6.005 (Fall 2008), Lecture 13

## 1. What this source is

A single MIT OpenCourseWare slide deck: **6.005 Elements of Software Construction, Fall 2008, Lecture 13 — "designing a SAT solver, part 3"**, by Daniel Jackson (trang 1–2). The deck is 40 PDF pages, of which page 1 is the OCW cover page and pages 2–40 are the 39 printed slides (printed slide numbers run one behind the PDF page number; for example the page whose footer reads "4© Daniel Jackson 2008" is PDF page 5). The lecture closes a three-part sequence on building a SAT solver in Java and is used here as the single source of truth (trang 2–3, trang 40).

The raw text extract is at [`raw/pdf/mit_6_005_f08_lec13.md`](raw/pdf/mit_6_005_f08_lec13.md); the page-level extraction report is in [`_inventory.md`](_inventory.md).

## 2. Objective of this knowledge base

Turn a 40-page slide deck into a small, navigable, citation-bearing knowledge base so that the lecture can be (a) read as a coherent argument, (b) queried factually, and (c) converted into reusable engineering procedure. Every claim in the topic files carries a `(trang N)` trace to the PDF page it came from. Nothing outside the raw extract is asserted; where the extract is silent or damaged, the text says `[KHÔNG RÕ: <reason>]` instead of guessing.

## 3. Scope

**In scope** — everything the 39 printed slides actually say:

| Area | Pages |
|---|---|
| Datatypes by structure vs. abstract datatypes by operations | trang 3, 8, 9 |
| Encapsulation, rep independence, rep invariants | trang 9, 10, 26, 27 |
| Classic / generic types and the "zoo of types" table | trang 11, 12 |
| `Set<T>` defined by operations, `Set` interface, `ListSet` implementation | trang 5, 6, 7 |
| The types a SAT solver needs; backtracking; DPLL; unit propagation | trang 14–18, 20 |
| `Bool`, `Environment`, `Clause` designs; designing operations on special values | trang 21–24 |
| Choice of representation for `Environment` | trang 26 |
| Equality of literals, `equals` vs. interning, Factory Method in `Literal` | trang 29, 30 |
| Sudoku case study: generating and interpreting formulas, timing | trang 32–36 |
| What modern SAT solvers add; closing principles and patterns | trang 37, 38, 40 |

**Out of scope** — material the deck only names but never develops: the internals of the CNF conversion (`my solver converts to CNF`, trang 33), the `Variable` class, the `Formula` class implementation, `ListMap`, `EmptyList`/`List` implementations used by `ListSet` and `Literal`, and the "clever representation invariants (explained later in course)" (trang 38). These are recorded as gaps, not reconstructed.

## 4. How to use it

- **New to the lecture?** Read [`topics/01-datatypes-and-data-abstraction.md`](topics/01-datatypes-and-data-abstraction.md) → [`topics/02-set-as-abstract-type.md`](topics/02-set-as-abstract-type.md) → [`topics/03-dpll-and-the-types-it-needs.md`](topics/03-dpll-and-the-types-it-needs.md) in that order; they follow the deck's own narrative.
- **Need a definition fast?** [`glossary.md`](glossary.md) quotes the slide wording verbatim with page numbers.
- **Need a number, name, URL or fixed list?** [`facts_and_data.md`](facts_and_data.md).
- **Need to navigate?** [`index.md`](index.md) has both a topic table and a slide-by-slide map (`Mục trong bài giảng → topic`).
- **Need to judge trustworthiness?** [`_analysis_notes.md`](_analysis_notes.md) lists every damaged glyph, every blank page, every internal tension and every duplicate.
- **Need to act, not read?** The four procedures live in [`../skill_set/`](../skill_set/).

## 5. Structure

```
knowledge_base/
├── README.md                 this file
├── index.md                  topic table + slide-by-slide map
├── glossary.md               terms, verbatim definitions, page numbers
├── facts_and_data.md         every number, name, URL, fixed list
├── faq.md                    22 questions derived from the content
├── _analysis_notes.md        themes, dependencies, contradictions, gaps
├── _inventory.md             pre-existing extraction inventory
├── references.md             pre-existing note: the deck has no bibliography
├── raw/pdf/                  untouched source extract
└── topics/                   7 topic files (01 … 07)
```

The seven topic files partition the deck without overlap:

| File | Pages covered |
|---|---|
| `01-datatypes-and-data-abstraction.md` | 3, 8, 9, 10, 11, 12 |
| `02-set-as-abstract-type.md` | 5, 6, 7 |
| `03-dpll-and-the-types-it-needs.md` | 14, 15, 16, 17, 18, 20 |
| `04-bool-environment-clause-operations.md` | 21, 22, 23, 24 |
| `05-rep-choice-and-rep-independence.md` | 26, 27 |
| `06-equality-and-factory-method.md` | 29, 30 |
| `07-sudoku-case-study-and-modern-solvers.md` | 32, 33, 34, 35, 36, 37, 38, 40 |

## 6. Conventions

- **Page numbers** are always **PDF page numbers** as used by the `## [trang N]` markers in the raw file, not the printed slide number in the slide footer. Both are given where confusion is likely (see §1).
- **Verbatim** slide text appears in `"..."` or in a code block, unedited — including the deck's own typos (the deck really writes "efﬁcient", "deﬁned", "recall computing set of vars appearing in a formula").
- **Mangled glyphs** — the extract mangles some mathematical symbols: `㱮` is the set-union symbol, `ﬂ`/`fr` are the ligatures `fl`/`fr` (the variables "first-left"/"first-right"), `㱺` occupies an implication position, `㱸` a conjunction position, and `�` is a bullet. `㱨` (trang 8) has **no** reliable reading and is flagged as unclear wherever it appears. The full mapping table is in [`_analysis_notes.md` §7](_analysis_notes.md).
- **`[KHÔNG RÕ]`** marks anything the source does not settle. It is never a placeholder for work left undone.

## 7. Known limitations

1. **Seven pages have no text layer**: PDF pages 4, 13, 19, 25, 28, 31, 39 (`_inventory.md` §2). They are graphical slides; their content is unrecoverable from the extract and is **not** reconstructed. Every topic file that spans one of these pages marks it `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`.
2. **Slide page 37 contains four words only** ("features of modern SAT solvers") with no footer; its substance is on page 38.
3. **Code on the slides is abridged** — methods end in `...}`, braces are unbalanced by the extraction, and several classes shown in use (`Neg`, `Variable`, `Formula`, `ListMap`, `EmptyList`) are never shown. The code blocks here reproduce the extract as-is; they are not compilable programs.
4. **Two consecutive pages are identical** (trang 18 and trang 20 both carry the `solve`/`reduceClauses` listing), so the deck presents the same code twice with different commentary. This is a property of the source, not a duplication error here.
5. **`hashCode` is never discussed.** The deck covers `equals` only (trang 29). Any statement about `hashCode` would be invention and is therefore absent; see [`skill_set/apply-factory-method/SKILL.md`](../skill_set/apply-factory-method/SKILL.md) for how the gap is handled.
6. **This KB is one lecture of three.** Part 1 and part 2 of the sequence are not in the source, so references like "recall computing set of vars appearing in a formula" (trang 5) and "recall that algorithm acts on formula represented as clause-set" (trang 15) point at material not available here.

## 8. Provenance

Single source, single file: `35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf`, 218.862 bytes, 40 pages, 17.943 extracted characters (`_inventory.md` §1). Extract produced by `pypdf`, one `## [trang N]` marker per page, extraction language English. All seven topic files and all four skills trace back to it; nothing was taken from the web, from other lectures, or from memory of Java semantics.
