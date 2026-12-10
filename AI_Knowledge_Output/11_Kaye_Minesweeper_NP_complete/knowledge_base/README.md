---
source: np.pdf (Kaye 2000), 7 pages
topics: [README, scope, usage, structure, conventions]
last_processed: 2026-12-10
---

# Knowledge Base — Kaye, "Minesweeper is NP-complete" (2000)

## Mục tiêu (Goal)

Turn the whole 7-page article by Richard Kaye, *Minesweeper is NP-complete*, *The Mathematical Intelligencer* **22**(2), 2000, into a self-sufficient knowledge base: a reader or an AI agent should be able to answer every question about the paper's content, argument and caveats without reopening the PDF.

## Phạm vi (Scope)

| In scope | Out of scope |
|---|---|
| The full text of all 7 pages, in order, including figure captions and footnotes | The actual cell-by-cell diagrams of Figures 3–14 (lost in extraction) |
| The NP-completeness proof: P/NP background, the decision problem, the gadget library, the reduction, the size bound | Infinite-board versions of Minesweeper, game variants, later literature |
| Every number, gadget name, symbol and citation appearing in the paper | Reconstructions of the figures invented by the compiler |
| The two strengthenings on the last page and the practical caveats | Proofs the paper does not give (Figures 11, 12 and the two strengthenings) |

## Cách dùng (How to use)

| You need | Read |
|---|---|
| The overall argument in one pass | [`index.md`](index.md) |
| P, NP, certificates, reduction, NP-completeness | [`topics/01_complexity-background-p-np-reductions.md`](topics/01_complexity-background-p-np-reductions.md) |
| The game's rules and the exact decision problem | [`topics/02_minesweeper-game-and-decision-problem.md`](topics/02_minesweeper-game-and-decision-problem.md) |
| Wires, bends, terminators, splitter, NOT, phase-changer | [`topics/03_wires-splitters-not-gate.md`](topics/03_wires-splitters-not-gate.md) |
| Cross-overs, XOR, the AND gate gadget | [`topics/04_and-gate-and-planar-gate-library.md`](topics/04_and-gate-and-planar-gate-library.md) |
| Figure 14, the $N \times N$ boxes and $N^2n^2$ | [`topics/05_reduction-from-boolean-circuits.md`](topics/05_reduction-from-boolean-circuits.md) |
| The two strengthenings and the practical caveats | [`topics/06_strengthened-result-and-consequences.md`](topics/06_strengthened-result-and-consequences.md) |
| Numbers, citations, figure inventory | [`facts_and_data.md`](facts_and_data.md) |
| Terminology | [`glossary.md`](glossary.md) |
| Quick answers | [`faq.md`](faq.md) |
| Mâu thuẫn, OCR damage, the list of unclear points | [`_analysis_notes.md`](_analysis_notes.md) |
| Source inventory | [`_inventory.md`](_inventory.md) |
| Skills built on this KB | [`../skill_set/README.md`](../skill_set/README.md) |

## Cấu trúc (Structure)

```text
knowledge_base/
├── README.md
├── index.md
├── glossary.md
├── facts_and_data.md
├── faq.md
├── _analysis_notes.md
├── _inventory.md              (pre-existing, by lead)
├── topics/
│   ├── 01_complexity-background-p-np-reductions.md
│   ├── 02_minesweeper-game-and-decision-problem.md
│   ├── 03_wires-splitters-not-gate.md
│   ├── 04_and-gate-and-planar-gate-library.md
│   ├── 05_reduction-from-boolean-circuits.md
│   └── 06_strengthened-result-and-consequences.md
└── raw/
    └── pdf/
        └── kaye_minesweeper_np_complete.md   (full extraction, `## [trang N]` markers)
```

## Quy ước (Conventions)

1. **Language:** content is **English** (the source's language); scaffolding headings are Vietnamese with an English gloss, as required.
2. **Page citations:** every claim carries `(trang N)`, where $N$ is the **PDF page** 1–7. The printed journal page is $N + 8$ (journal pages 9–15, running head "VOLUME 22, NUMBER 2, 2000").
3. **Raw signpost:** `raw/pdf/kaye_minesweeper_np_complete.md`, with `## [trang N]` markers; line ranges are given in each topic's Section map.
4. **No invention:** when the source is silent or the extraction is damaged, the text says `[KHÔNG RÕ: reason]`. Figures are never redrawn from prose.
5. **Figures:** 14 numbered figures exist; none survives as an image. Captions are quoted where the extraction preserves them; grids are not reconstructed.
6. **Arithmetic by the compiler** is marked as such (e.g. 90 inputs = 9 squares × 10 states).

## Thống kê nguồn

| Quantity | Value |
|---|---|
| Source file | `np.pdf` (text layer, 2.351.006 bytes) |
| Pages | **7** (journal pages 9–15) |
| Extracted characters | **30.926** (per `_inventory.md`) |
| Figures | **14** numbered |
| Footnotes | **6** |
| Topics in this KB | **6** |
| Skills in `skill_set/` | 3 |

## Giới hạn đã biết (Known limits)

1. **No figure survives.** Figures 3–14 exist only as captions and OCR debris; the gadget layouts (wire, splitter, NOT, AND, phase-changer, cross-over, Figure 14) cannot be read off this extraction. This is the single largest limit on the KB.
2. **The paper is expository, not a formal proof paper.** It gives no pseudocode for the reduction; "it is clear from the diagram how to devise an algorithm" (trang 6–7).
3. **$N$ is never computed** in the size bound $N^2n^2$ (trang 7).
4. **No infinite boards and no variants** appear in this source.
5. **OCR noise** is present in every figure region and in a few inline symbols; each instance is flagged in `_analysis_notes.md`.
