---
source: np.pdf (Kaye 2000), 7 pages
topics: [analysis, cấu trúc lập luận, mâu thuẫn, OCR, điểm mờ, năng lực]
last_processed: 2026-12-10
---

# Analysis Notes — Minesweeper is NP-complete

## 1. Shape of the source

Seven journal pages (9–15), four titled sections plus an Acknowledgment, **14 numbered figures** and **6 footnotes**. The article is expository: it is written for a general mathematical readership, and it proves one theorem by construction while explaining the surrounding complexity theory.

| Section | Pages | Function | Knowledge type |
|---|---|---|---|
| *NP-completeness* | 1–3 | defines P, NP, certificates, reduction, NP-completeness; Cook–Levin | definitions + theorem statements |
| *The Minesweeper Game* | 3–4 | rules, a worked position, the decision problem, NP membership, reduction to SAT | definitions + procedure |
| *Boolean Circuits in Minesweeper* | 5–7 | wire, routing, gates, Figure 14, size bound | constructive proof |
| *Acknowledgment* | 7 | referee credit | metadata |

The logical chain: **P/NP vocabulary** → **decision problem** → **membership in NP** (trang 4) → **gadget library** (trang 5–6) → **layout + size bound** (trang 6–7) → **NP-completeness** (trang 7) → **strengthened version + limits** (trang 7). Every later step depends on the earlier ones; no section can be skipped without losing the proof.

## 2. What the paper actually demonstrates

| Claim | How supported | Strength |
|---|---|---|
| Minesweeper $\in$ NP | one paragraph: guess mines, verify numbers (trang 4) | adequate sketch |
| Minesweeper reduces to SAT | Figure 5 + "reasonably straightforward" (trang 4) | adequate sketch |
| SAT reduces to Minesweeper | Figures 6–14 + $N^2n^2$ bound (trang 5–7) | constructive, but leans on lost diagrams |
| Minesweeper is NP-complete | combination (trang 7) | follows if the construction is accepted |
| AND gate correct | full two-case analysis (trang 6) | the only gadget proved in detail |
| NOT, splitter, wire, bend, terminator, phase-changer, XOR, cross-over | asserted with prose description | asserted, not proved |
| Strengthenings (no \*, 0-neighbour) | remarks + referee (trang 7) | asserted |

The asymmetry matters: the paper's own rhetoric ("a moment's thought", "it is clear from the diagram") signals that the gadgets are meant to be checked visually. With the figures lost, the KB can report the claims but not verify them.

## 3. Internal tensions and inconsistencies

### A1. The Figure 14 formula (body vs caption)

Body: "the formula $(P \lor Q) \land (R \lor \lnot Q)$" (trang 6). Extracted caption: "A Minesweeper circuit for (P V Q) A (R V -~V)" (trang 7). The second occurrence of $\lnot Q$ has become "-~V". **Assessment:** OCR damage; the body is authoritative. KB uses the body reading and flags the caption.

### A2. "Three-way splitter" vs two outputs

Caption: "A three-way splitter" (trang 5). Prose: "the outputs are two signals $X$ and an inverted signal $X'$" (trang 5). **Assessment:** most likely "three-way" counts input + two outputs, but the paper does not reconcile the two statements. Flagged `[KHÔNG RÕ]`.

### A3. The claim precedes the proof

"In fact, the Minesweeper problem is NP-complete" appears on trang 4, while the construction only starts on trang 5 and concludes on trang 7. This is normal expository sequencing, but a reader skimming trang 4 may treat the claim as established. The KB marks the promissory note explicitly.

### A4. Which squares hold "the 3 above and below $a_3$"?

The AND gate analysis (trang 6) refers to "the 3 above and below $a_3$" and later to "the central 4". With Figure 13 unreadable, the referenced squares cannot be located. Not a contradiction — an unverifiable reference.

### A5. Numbering and caption damage

The Figure 13 caption extracts as "Figure t3. An AND gate" (trang 6); Figure 3's caption as "An example positron in Minesweeper" (trang 4); Figure 7's caption ends with a double period ("A terminated wire..", trang 5). All are OCR artefacts, not source errors.

### A6. "Centre 1s" is load-bearing but never drawn

The definition of truth (trang 5) depends on "the squares just behind the centre 1s". No textual description fixes what a "centre 1" is beyond the figure. This is the single most consequential loss for reconstructing the construction.

## 4. Points flagged `[KHÔNG RÕ]`

| # | Point | Reason |
|---|---|---|
| 1 | Contents of the Figure 3 position | only caption + OCR debris (trang 3–4) |
| 2 | Contents of the Figure 4 $6 \times 6$ board | only caption + debris (trang 4) |
| 3 | Layouts of Figures 6–10 (wire, bend, terminator, splitter, NOT, phase-changer) | diagrams lost (trang 5–6) |
| 4 | Layouts of Figures 11–12 (cross-over, XOR) | diagrams lost; no proofs either (trang 6) |
| 5 | Layout of Figure 13 (AND gate) | diagram lost; only inventory and analysis survive (trang 6) |
| 6 | Layout of Figure 14 | diagram lost; labels only (trang 7) |
| 7 | Figure 14 formula in the caption | "R V -~V" vs body "R V ¬Q" (trang 7) |
| 8 | Meaning of "three-way" in the splitter caption | caption vs prose (trang 5) |
| 9 | Pratt step 1 "if $x$ -- 1" | OCR of "$x = 1$" (trang 2) |
| 10 | Value of $N$ | never given (trang 7) |
| 11 | Mine counts and cell numbers inside the gadgets | never stated in text (trang 5–6) |
| 12 | The claim that "all the gadgets in the figures satisfy" the 0-condition | not checkable without the figures (trang 7) |

## 5. OCR damage log

| Location | Raw text | Intended |
|---|---|---|
| Figure 1 step 1 (trang 2) | "if x -- 1" | $x = 1$ |
| Figure 1 hypothesis (trang 2) | "yX- 1 ~_ 1 modx", "yq ~ 1 modx" | $y^{x-1} \equiv 1 \bmod x$, $y^q \not\equiv 1 \bmod x$ |
| Figure 2 gates (trang 3) | "AND (/~), OR (~/), XOR (+), NOT (-m)" | AND ($\land$), OR ($\lor$), XOR ($+$), NOT ($\lnot$) |
| Figure 3 caption (trang 4) | "An example positron" | "An example position" |
| Figure 13 caption (trang 6) | "Figure t3" | "Figure 13" |
| Figure 14 caption (trang 7) | "(R V -~V)" | "(R V ¬Q)" |
| Body (trang 6) | "al, a2, a3 and bl, b2, b3" | $a_1,a_2,a_3$ and $b_1,b_2,b_3$ |
| Body (trang 4) | "the 90 inputs am, a0,..., is" | $a_m, a_0, \ldots, i_8$ |

All figure interiors are additionally corrupted into number strings (e.g. "2222 / 2002 / 2002 / 2222", "1221", "12321", "1111…"); those strings are the only surviving trace of the grids and are quoted as debris, never interpreted.

## 6. Capabilities an agent can take from this source

| # | Capability | Evidence | Skill |
|---|---|---|---|
| 1 | Build a Minesweeper grid from a Boolean circuit and check a mine configuration against it | Figures 6–14 + $N^2n^2$ + AND gate analysis | `reduce-boolean-circuit-to-minesweeper` |
| 2 | Prove NP-hardness by constructing gadgets, bounding the layout, and completing the two-direction argument | trang 3–7 structure | `prove-np-hardness-by-construction` |
| 3 | Decide whether a partial Minesweeper grid is consistent, and produce/verify a certificate | trang 4 membership argument | `verify-minesweeper-consistency` |

## 7. Quality assessment

| Criterion | Assessment |
|---|---|
| Clarity of the theorem | **High** — one decision problem, stated twice |
| Proof completeness | **Medium** — only the AND gate is fully analysed; everything else rests on figures |
| Reproducibility from text alone | **Low** — the gadgets cannot be rebuilt without the diagrams |
| Numerical precision | **Mixed** — the size bound is order-of-magnitude; $N$ is never fixed |
| Honesty about limits | **High** — the last page explicitly denies hardness for practical boards |
| Citation practice | **Good** — 6 footnotes, all traceable |

## 8. Coverage check

- Every PDF page 1–7 appears in at least one topic's Section map.
- Every number listed in `facts_and_data.md` §2 is traceable to a raw line.
- All 6 footnotes are transcribed.
- All 14 figure captions are recorded, with the state of each in the KB.
