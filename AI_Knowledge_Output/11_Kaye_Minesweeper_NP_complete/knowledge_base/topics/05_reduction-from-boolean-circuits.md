---
source: np.pdf (Kaye 2000), pp. 6–7
topics: [reduction, Figure 14, layout algorithm, N×N box, polynomial time, SAT, NP-completeness conclusion]
last_processed: 2026-12-10
---

# 05 — Reduction from Boolean circuits to Minesweeper grids

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| Figure 14 and notation | trang 6 | 614–639 | formula; cross-overs, splitters, boxes, wires, terminators |
| The construction program | trang 6–7 | 640–648 | consistency iff satisfiability |
| Complexity bound | trang 7 | 641–649 | $N \times N$ boxes; $N^2 n^2$ |
| Conclusion | trang 7 | 646–649 | SAT reduces to Minesweeper; NP-complete |

## Tóm tắt

The reduction is a picture plus a paragraph. Figure 14 "illustrates the idea for the formula $(P \lor Q) \land (R \lor \lnot Q)$", and Kaye fixes the drawing conventions: "the crossed lines are cross-overs, the filled-in circles are splitters, boxes denote gates, and the lines are wires. Square brackets denote terminators, as in Figure 7(b), except that the terminator marked $T$ forces this wire to have the value 'true'. (This can be done by simply cutting a wire going from left-to-right just after a vertical row of three 1s.)" (trang 6). He then asserts: "We write a program which, given as input a boolean formula, constructs a Minesweeper configuration such as that in the figure", and "it is clear from the diagram how to devise an algorithm that converts an arbitrary boolean formula to a Minesweeper configuration that is consistent if and only if the boolean formula is satisfiable" (trang 6–7). The size accounting is the proof's quantitative heart: "Each gate, terminator, and crossover can be put inside an $N \times N$ box (for some fixed value of $N$ that can be predetermined), and the overall size of the configuration is therefore of the order of $N^2n^2$, where $n$ is the number of symbols in the boolean formula" (trang 7). Hence the program runs in polynomial time, SAT reduces to Minesweeper, and "SAT itself is NP-complete, hence so is the Minesweeper problem" (trang 7).

## Nội dung chi tiết

### 5.1 The drawing conventions of Figure 14

| Visual element | Meaning |
|---|---|
| crossed lines | cross-overs |
| filled-in circles | splitters |
| boxes | gates |
| lines | wires |
| square brackets | terminators, as in Figure 7(b) |

One terminator is special: the one "marked $T$ forces this wire to have the value 'true'", by "simply cutting a wire going from left-to-right just after a vertical row of three 1s" (trang 6). This gadget fixes an input to true without needing a star-marked mine.

> `[KHÔNG RÕ: hình minh hoạ gadget, chỉ có chú thích]` — the Figure 14 layout is lost; only the labels `P[`, `q[`, `R[`, `P∨Q`, `¬q`, `R∨`, `T]` survive (trang 7, raw lines 635–677). The legend above is quoted from prose; box placement is not recoverable.

### 5.2 What the construction must achieve

The target property is stated twice, once as a program and once positively: the configuration must be "consistent if and only if the boolean formula is satisfiable" (trang 6–7). A formula is satisfiable when some assignment of true/false to its inputs makes its output true; the grid must have a mine pattern exactly when such an assignment exists. The grid is *fixed* by the formula; only the mine pattern is free — the SAT instance of Figure 5 with some inputs pinned by terminators (trang 4).

### 5.3 The program and the size bound

"We write a program which, given as input a boolean formula, constructs a Minesweeper configuration such as that in the figure" (trang 6). The complexity argument then runs on boxes:

1. Every gate, terminator and cross-over sits "inside an $N \times N$ box", for "some fixed value of $N$ that can be predetermined" (trang 7).
2. There are $O(n)$ components for a formula with $n$ symbols — the compiler's reading of the aggregate bound, which the paper states only as a whole.
3. The total area is therefore of order $N^2 n^2$ (trang 7), a polynomial in $n$.
4. "It follows that our program runs in polynomial time, and hence that SAT is reducible to the Minesweeper problem" (trang 7).

The bound is deliberately coarse: the paper never computes $N$ and never counts components exactly. What matters is that $N$ is constant and the box count grows polynomially with the formula's symbol count.

### 5.4 Closing the loop

"But SAT itself is NP-complete, hence so is the Minesweeper problem" (trang 7). With membership in NP already established on trang 4 (guess the mines, verify the numbers), this completes NP-completeness: SAT $\le_p$ Minesweeper and Minesweeper $\in$ NP. Kaye had prepared the logic on trang 5: "as SAT is NP-complete, this suffices, because we will have shown how SAT reduces to Minesweeper, and Cook's result shows that any NP problem can be reduced to SAT" (trang 5).

### 5.5 The worked small instance (as far as the source goes)

The figure's formula has three inputs $P, Q, R$, the intermediate labels that extract as `P∨Q`, `¬q` and `R∨`, and a forced-true terminator $T$ (trang 6–7). Only the labels survive, not the geometry, so no step-by-step construction can be given from the source.

## Số liệu & cấu trúc

| Quantity | Value | Page |
|---|---|---|
| Formula in Figure 14 | $(P \lor Q) \land (R \lor \lnot Q)$; inputs $P, Q, R$ | trang 6 |
| Caption as extracted | "A Minesweeper circuit for (P V Q) A (R V -~V)" | trang 7 |
| Layout unit | $N \times N$ box per gate, terminator or cross-over | trang 7 |
| $N$ | fixed and predeterminable; value not given | trang 7 |
| Total size | order of $N^2 n^2$ | trang 7 |
| $n$ | number of symbols in the boolean formula | trang 7 |
| Forced-true gadget | cut a left-to-right wire after a vertical row of three 1s | trang 6 |

## Ngoại lệ & cảnh báo

1. **The proof leans on the diagram**: "it is clear from the diagram how to devise an algorithm" (trang 6–7). No pseudocode or placement rule is given.
2. **Caption and body disagree on the formula**: body $(P \lor Q) \land (R \lor \lnot Q)$ (trang 6); extracted caption "(R V -~V)" (trang 7). `[KHÔNG RÕ: chú thích Figure 14 không khớp phần chữ]`
3. **$N$ is never computed**, only asserted constant (trang 7).
4. **No exact component count**: only the order $N^2n^2$ (trang 7).
5. **The $T$-terminator forces a value**, it is not a gate (trang 6).
6. **The output is a partial grid** (numbers plus blanks), not a fully numbered board (trang 4).

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 6–7 (raw lines 614–649).
- Figure 14 caption: raw line 639; legend: 620–628; size bound: 641–647; formula: 617.

## Chủ đề liên quan

- [04 — The AND gate and the planar gate library](04_and-gate-and-planar-gate-library.md)
- [02 — The Minesweeper game and its decision problem](02_minesweeper-game-and-decision-problem.md)
- [06 — Strengthened result and consequences](06_strengthened-result-and-consequences.md)
