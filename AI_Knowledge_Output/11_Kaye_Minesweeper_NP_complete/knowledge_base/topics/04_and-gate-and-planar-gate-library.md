---
source: np.pdf (Kaye 2000), pp. 5–6
topics: [AND gate, XOR, cross-over, planar circuits, Goldschlager, gate library, gadget analysis]
last_processed: 2026-12-10
---

# 04 — The AND gate and the planar gate library

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| Gate wish-list | trang 5 | 490–499 | AND, OR, XOR; De Morgan |
| Crossing problem | trang 5–6 | 535–546 | no crossing in the plane |
| Figure 11 | trang 6 | 540–566 | three splitters + three XOR gates |
| Figure 13 — layout | trang 6 | 547–565 | $U, V, T$, central 4, $a_i$, $b_i$ |
| Figure 13 — proof | trang 6 | 555–613 | $T$ true / $T$ false |

## Tóm tắt

Mimicking arbitrary circuits needs "AND, OR, XOR gates, and so on" (trang 5). AND with NOT is functionally complete — any circuit can be built from them, e.g. $A \lor B = \lnot(\lnot A \land \lnot B)$ (trang 5) — but a geometric obstacle remains: "we have not yet provided any method by which two signals can cross over each other" (trang 5–6). Crossing is impossible in the plane, yet "a crossing of two wires can be simulated in the plane by using three splitters and three XOR gates", and XOR can be made from AND and NOT (Figure 12), following Goldschlager's planar circuits (trang 6). The centrepiece is the **AND gate of Figure 13**: inputs $U$ and $V$, output wire $T$, and a central square containing a **4** "which is where the signals are combined" (trang 6). Kaye proves it by cases: if $T$ is true every other unknown square is forced; if an input is false then $T$ must be false while both sub-cases stay consistent (trang 6).

## Nội dung chi tiết

### 4.1 Simulating a crossing (Figures 11 and 12)

Kaye accepts the De Morgan shortcut as a fact about Boolean circuits but insists the geometric problem remains: "crossing two wires over is clearly not going to be possible in the plane" (trang 6). "Figure 11 shows that a crossing of two wires can be simulated in the plane by using three splitters and three XOR gates" (trang 6); since the splitter emits $X$ and $X'$, the crossing is a routing device rather than an overlap. "An XOR gate can in turn be made out of AND and NOT gates, as Figure 12 shows" (trang 6). Parenthetically: "(Planar circuits like these were discovered by Goldschlager.)" (trang 6), footnote 6 citing L. M. Goldschlager, "The monotone and planar circuit value problems are log space complete for P," *SIGACT News* **9**(2) (Summer 1977), 25–29.

> `[KHÔNG RÕ: hình minh hoạ gadget, chỉ có chú thích]` — only captions survive (trang 6).

### 4.2 The AND gate of Figure 13: what is on the board

"Figure 13 shows how an AND gate can be constructed. … It takes two input wires $U$ and $V$, has one output wire, labelled $T$, and has a central square at the heart of the gate (containing a 4) which is where the signals are combined. The AND gate has two internal wires, $R, S$, … looped back to a splitter at the output $T$ via a pair of devices labelled $a_1, a_2, a_3$ and $b_1, b_2, b_3$" (trang 6).

The inventory: inputs $U, V$; output $T$; internal wires $R, S$; a central **4**; a splitter at the output; two three-element devices (trang 6). Beyond that the figure is not recoverable:

> `[KHÔNG RÕ: hình minh hoạ gadget, chỉ có chú thích]` — the layout survives only as OCR debris (raw lines 573–590), and the caption is corrupted to "Figure t3. An AND gate" (trang 6). No cell pattern is reconstructed.

### 4.3 Correctness: the $T$ true case

"To analyse what happens here, we first see what happens if the output $T$ is true, i.e., if the $t$s are mines and the $t'$s are clear. In this case, from the 3 above and below $a_3$, we have that $a_2$ and $a_3$ must be mines, so $a_1$ is clear, and $s$ is a mine. Similarly $r$ is a mine. Thus the central 4 already sees four mines — $s$, $t$, $r$, and the \* — so $u'$, $v'$ are both clear and the inputs $U, V$ are both true" (trang 6). He adds that "if $t$ is a mine, all the other unknown squares are determined", and consistent (trang 6). So $T$ true ⇒ $U$ and $V$ true, the soundness direction an AND gate needs.

### 4.4 Correctness: the $T$ false case

"Now suppose one or both of $u, v$ is clear of mines, i.e., at least one of the inputs is false. Then, as we have just seen, $t$ must be clear, and $t'$ must be a mine. The central 4 sees 2 or 3 mines out of the $u'$, $v'$, and the \*. So either one or both of $r, s$ must be mines. We need to check both cases are possible" (trang 6).

Both sub-cases are checked: "if $s$ is a mine, it is easy to check that $a_1$ and $a_3$ being mines and $a_2$ clear is consistent with the data given. Likewise, if $s$ is clear, then $a_1$ and $a_2$ being mines and $a_3$ clear is consistent. The argument is identical for $r$, so if one or both of the inputs $U, V$ is false then the output $T$ is false, and each case is consistent with the data given" (trang 6). Hence "the whole configuration represents an AND gate, as required" (trang 6).

## Số liệu & cấu trúc

| Quantity | Value | Page |
|---|---|---|
| Crossing devices | three splitters + three XOR gates | trang 6 |
| AND gate wires | in $U$, $V$; out $T$; internal $R$, $S$ | trang 6 |
| Central square | **4** | trang 6 |
| Helper devices | $a_1, a_2, a_3$ and $b_1, b_2, b_3$ | trang 6 |
| Mines seen by the central 4 | four ($s$, $t$, $r$, \*) when $T$ true; 2 or 3 when $T$ false | trang 6 |

## Ngoại lệ & cảnh báo

1. **Only the AND gate is analysed**: a crossing "can be simulated" and XOR "can in turn be made" (trang 6). `[KHÔNG RÕ: chứng minh Figure 11 và Figure 12 — bài báo không trình bày]`
2. **Figure 13's layout is unrecoverable** — see §4.2; the names are quoted, their coordinates are not.
3. **Output-to-input reasoning**: the $T$-true argument is a validity check, not a propagation recipe.
4. **A 4 has eight neighbours**, but only four mines are listed when $T$ is true; the rest is fixed by numbers only the figure shows `[KHÔNG RÕ: phần còn lại vùng lân cận ô 4]`.

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 5–6 (raw lines 490–613), Figures 11–13.
- Layout: raw lines 547–565; proof: 555–613; captions: 566, 570, 590.

## Chủ đề liên quan

- [03 — Wires, splitters and the NOT gate](03_wires-splitters-not-gate.md)
- [05 — Reduction from Boolean circuits to Minesweeper](05_reduction-from-boolean-circuits.md)
- [06 — Strengthened result and consequences](06_strengthened-result-and-consequences.md)
