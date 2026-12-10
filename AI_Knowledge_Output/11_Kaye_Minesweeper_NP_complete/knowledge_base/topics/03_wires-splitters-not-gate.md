---
source: np.pdf (Kaye 2000), pp. 5–6
topics: [wires, bends, terminators, splitters, NOT gate, phase-changer, signal alignment, gadgets]
last_processed: 2026-12-10
---

# 03 — Wires, bends, terminators, the splitter and the NOT gate

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| *Boolean Circuits in Minesweeper* — opening | trang 5 | 397–404 | why building "computers" suffices |
| Figure 6 | trang 5 | 405–424 | a wire; two configurations; centre 1s |
| Figure 7 | trang 5 | 425–460 | $90^\circ$ bend; terminator; star mines |
| Figure 8 | trang 5 | 439–476 | splitter; $X$ and $X'$ |
| Figure 9 | trang 5 | 444–515 | NOT gate |
| Figure 10 | trang 5–6 | 477–534 | phase-changer from two NOT gates |

## Tóm tắt

The constructive half begins with a strategy: "One way to prove Minesweeper is NP-complete is to show how to build 'computers' using Minesweeper configurations. Since computers can be thought of as being made out of wires and logic circuits, that is what we will try to imitate in Minesweeper" (trang 5). Because SAT is NP-complete, this suffices: showing SAT reduces to Minesweeper, plus Cook's result that any NP problem reduces to SAT, yields NP-completeness (trang 5). The primitive is the **wire** of Figure 6 — unrevealed squares labelled $x$ and $x'$ where exactly one label carries mines, so the wire holds one Boolean value (trang 5). Kaye adds a $90^\circ$ **bend** and a **terminator** (Figure 7), a **splitter** producing $X$ and the inverted $X'$ (Figure 8), a **NOT gate** (Figure 9), and a **phase-changer** of two NOT gates that re-aligns the "centre 1s" so a wire can feed a device placed elsewhere on the grid (Figure 10, trang 5–6).

## Nội dung chi tiết

### 3.1 The wire of Figure 6

The letters $x$ and $x'$ label unrevealed squares "which may or may not contain mines", and "there are just two possible configurations: either all of the squares marked $x$ contain a mine and those marked $x'$ do not, or else the other way round" (trang 5). Kaye fixes a convention: choose a direction — here left to right — and "say that the value is true if the $x$s are mines, and false otherwise. In other words, if the squares just behind the centre 1s are mines ('behind' meaning in the sense of the chosen direction of the wire) then the value carried is true, and it is false otherwise" (trang 5). Hence the signal's truth is defined **relative to its direction and the position of the centre 1s**, not by absolute grid position (trang 5).

> `[KHÔNG RÕ: hình minh hoạ gadget, chỉ có chú thích]` — the Figure 6 grid is not recoverable; only column debris (`0`, `1`, `X`, `1`, `0`) and repeated `1111…`/`x' x` rows survive (trang 5, raw lines 499–514). No cell layout is reconstructed.

### 3.2 Routing: bend and terminator (Figure 7)

"Figure 7(a) is a simple $90^\circ$ bend in the wire. Figure 7(b) shows how a wire can be terminated" (trang 5). In both diagrams the squares marked **\*** contain mines, and such configurations "can be given by explicitly marking the square as having a mine, but in all of the configurations here it is not necessary to do so" (trang 5). Globally, "the areas outside the bounding lines are assumed known to contain 0s, and in particular do not contain mines, and all the positions of the mines indicated by \*s on the diagrams can be deduced from the numbers given" (trang 5). Two patterns are offered as evidence: in (a) "the mines are located by the 1221 to the top and to the right and the 3 between them", in (b) "by the 12321 to the left" (trang 5).

### 3.3 Fan-out: the splitter (Figure 8)

"Figure 8 shows a way of 'splitting' a wire. Notice that the outputs are two signals $X$ and an inverted signal $X'$" (trang 5); the caption calls it "A three-way splitter" (trang 5). Since the prose names only two outputs, "three-way" appears to count the incoming wire plus the two outputs. `[KHÔNG RÕ: cách đếm "three-way"]` Any wire "can be terminated by a piece as in Figure 7(b)" and the splitter "can be combined with bends and further splitters, to make splitters with any number of outputs" (trang 5).

### 3.4 The NOT gate (Figure 9)

"Figure 9 shows how to construct a NOT gate (similar to part of the splitter in Figure 8)" (trang 5). It is "obviously an important device for logic circuits", and it serves a second purpose: because truth was defined relative to the position of the centre 1s, "we may find a problem when we want to combine two or more signals if they are not aligned correctly" (trang 5).

### 3.5 The phase-changer (Figure 10)

"Figure 10 gives a configuration made from two NOT gates and provides one possible solution: this device enables the alignment of the 1s in three-by-three blocks to change so that the wire in question can be used as the input to some other device placed just about anywhere on the grid" (trang 5). An alternative: "(It is also possible to make a phase-changer out of three bent pieces of wire of the correct length.)" (trang 5).

## Số liệu & cấu trúc

| Quantity | Value | Page |
|---|---|---|
| Bend angle | $90^\circ$ | trang 5 |
| Wire values | two configurations ($x$ mined / $x'$ mined) | trang 5 |
| Truth rule | true iff the squares just behind the centre 1s are mines | trang 5 |
| Bend deduction pattern | "1221" above and right, plus "the 3 between them" | trang 5 |
| Terminator deduction pattern | "12321" to the left | trang 5 |
| Splitter outputs | $X$ and inverted $X'$ | trang 5 |
| NOT gates in the phase-changer | two | trang 5 |

## Ngoại lệ & cảnh báo

1. **All five figures are lost as diagrams**; behaviour is known only from prose and captions.
2. **Star mines are redundant**: they "can be given … but … it is not necessary to do so" (trang 5); this becomes a strengthening on trang 7.
3. **"Behind" is direction-dependent**: reversing the direction flips what counts as behind the centre 1s (trang 5).
4. **The splitter inverts one output** — the outputs are $X$ and $X'$, not two copies of $X$ (trang 5).
5. **"Three-way" is loose wording** — see §3.3 (trang 5).
6. **The phase-changer's "correct length"** is never quantified (trang 5).

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 5–6 (raw lines 395–534).
- Captions: Figure 6 raw line 504; Figure 7 raw line 460; Figure 8 raw line 476; Figure 9 raw line 515; Figure 10 raw line 534.

## Chủ đề liên quan

- [02 — The Minesweeper game and its decision problem](02_minesweeper-game-and-decision-problem.md)
- [04 — The AND gate and the planar gate library](04_and-gate-and-planar-gate-library.md)
- [05 — Reduction from Boolean circuits to Minesweeper](05_reduction-from-boolean-circuits.md)
