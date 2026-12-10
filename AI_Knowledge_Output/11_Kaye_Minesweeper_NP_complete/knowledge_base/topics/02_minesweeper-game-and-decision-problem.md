---
source: np.pdf (Kaye 2000), pp. 3–4
topics: [Minesweeper rules, decision problem, consistency, NP membership, complement, reduction to SAT, Figure 5]
last_processed: 2026-12-10
---

# 02 — The Minesweeper game and its decision problem

## Bản đồ tiết mục (Section map)

| Paper section | PDF page | Raw lines | Content |
|---|---|---|---|
| *The Minesweeper Game* — rules | trang 3 | 284–308 | grid; reveal; numbers 0–8 |
| Figure 3 | trang 3–4 | 310–339 | deductions A–F |
| Figure 4 | trang 4 | 319–345 | $6 \times 6$, sixteen revealed |
| General problem | trang 4 | 346–363 | consistency; playing aid |
| NP and complement | trang 4 | 364–373 | guess mines; open complement |
| Figure 5 | trang 4 | 374–392 | 90 inputs; AND output |

## Tóm tắt

Minesweeper is an initially blank grid with a mine possibly under each square; the goal is to locate all mines without being blown up, and revealing a non-mine square shows "a number from 0 to 8, which is the number of mines in the eight immediately neighbouring squares" (trang 3). Kaye's **general Minesweeper problem**: given a rectangular grid partially marked with numbers and/or mines, some squares blank, determine whether some pattern of mines in the blank squares gives rise to the numbers seen — whether the data are consistent (trang 4). It is in **NP**, since one may guess the mine positions and verify that they produce the numbers (trang 4). Whether the *complement* is in NP "is not at all clear", because it is unclear what could be guessed to show inconsistency (trang 4). The easy direction — Minesweeper reduces to SAT via a circuit of the local rules (Figure 5) — is also recorded (trang 4), and the paper asserts flatly that "in fact, the Minesweeper problem is NP-complete" (trang 4) before proof.

## Nội dung chi tiết

### 2.1 Rules as stated

Selecting a square reveals it; if it is a mine the player is blown up and the game ends; otherwise a number from **0 to 8** appears, the count of mines in the eight neighbouring squares (trang 3). In Figure 3, "a typical position in such a game", the numbered squares are the revealed ones and no others have been uncovered; two unrevealed squares are marked **\*** and already identified as mines; the rest are lettered (trang 3).

### 2.2 The worked position of Figure 3

| Square | Deduction | Reason given |
|---|---|---|
| A | mines | "because of the 2s just below them" |
| B | mines | "because of the 4s and the 5 to their left", which include the two starred mines |
| C | a mine | stated after B |
| D, E | clear | the mines at A, B, C "account for the numbers neighbouring these squares" |
| F | undetermined | "not possible to determine if square F has a mine or not" |

Resolution: mark A, B, C, uncover D and E, and "from the number revealed at square D (a 2 or a 3) determine if square F is safe or has a mine, thereby clearing the whole board" (trang 4). Figure 4 is a second exercise: a **$6 \times 6$ board** with **sixteen** squares revealed, from which "it is possible to deduce the location of all the mines" (trang 4).

> `[KHÔNG RÕ: nội dung hai bảng của Figure 3 và Figure 4 — chỉ còn chú thích và mảnh OCR rời ("AAI3 *4 B", "223.,5B", "2222 / 2002 / 2002 / 2222"); KB không vẽ lại lưới]`

### 2.3 The decision problem and its use

"Given a rectangular grid partially marked with numbers and/or mines, some squares being left blank, to determine if there is some pattern of mines in the blank squares that give rise to the numbers seen. In other words, to determine if the data given are consistent" (trang 4). An efficient solver would be "an excellent method for playing the game": mark a square as a mine and feed the configuration in; if inconsistent there is no mine there. Rewriting the square as "0", "1", … "8" similarly tests whether a mine belongs there (trang 4).

### 2.4 Membership in NP, and the open complement

"It is not at all clear whether the complementary problem — whether some input configuration is inconsistent — is in NP, for what might we guess to show inconsistency?" (trang 4). This is topic 01's warning in concrete form: nondeterminism certifies "yes" answers, not "no" answers (trang 2).

### 2.5 Minesweeper reduces to SAT (Figure 5)

"It is also reasonably straightforward to see that the Minesweeper problem can be reduced to SAT, for the rules of the game and any particular configuration can be described by a boolean circuit" (trang 4). Take a three-by-three block $(a\,b\,c \,/\, d\,e\,f \,/\, g\,h\,i)$, with $a_m$ meaning "there is a mine at $a$", and for $0 \le j \le 8$, $a_j$ meaning "there is no mine at $a$ and precisely $j$ mines in the neighbouring squares around $a$"; similarly for $b, \ldots, i$ (trang 4). The rules for the centre square $e$ become:

1. precisely one of $e_m, e_0, e_1, \ldots, e_8$ is true;
2. for $k = 0, \ldots, 8$, if $e_k$ is true then precisely $k$ of $a_m, b_m, c_m, d_m, f_m, g_m, h_m, i_m$ are true (trang 4).

These "can all be expressed (in a rather cumbersome fashion) by boolean circuits in the 90 inputs $a_m, a_0, \ldots, i_8$" (trang 4). Let $C$ combine all such circuits for all grid points into a single AND output; Minesweeper then becomes a SAT instance: given truth values for certain inputs of $C$, are there values for the others making $C$'s output true? (trang 4).

## Số liệu & cấu trúc

| Quantity | Value | Page |
|---|---|---|
| Figure 4 | $6 \times 6$, sixteen revealed | trang 4 |
| Figure 5 block | three-by-three, $a \dots i$ | trang 4 |
| States per square | 10: $a_m$, $a_0 \ldots a_8$ | trang 4 |
| Inputs to the per-square circuit | 90 (9 squares × 10 states — compiler's arithmetic) | trang 4 |

## Ngoại lệ & cảnh báo

1. **Asserted before proved**: the claim on trang 4 precedes the construction on trang 5.
2. **The complement question is open** (trang 4).
3. **Figures 3 and 4 are unreadable** — see the `[KHÔNG RÕ]` block; "4s and the 5" and "a 2 or a 3" come from prose.
4. **Figure 3's caption is OCR-corrupted** to "An example positron" (trang 4). `[KHÔNG RÕ: chú thích Figure 3]`
5. **Cardinality constraints, not XOR gates**; no gate-level circuit is given (trang 4).
6. **This reduction is the easy way** (Minesweeper → SAT); it does not show NP-hardness.

## Nguồn gốc

- `raw/pdf/kaye_minesweeper_np_complete.md`, trang 3–4 (raw lines 284–392).
- Deductions: raw lines 324–339; Figure 4: 341–345; "90 inputs": 387.

## Chủ đề liên quan

- [01 — Complexity background](01_complexity-background-p-np-reductions.md)
- [03 — Wires, splitters and the NOT gate](03_wires-splitters-not-gate.md)
- [05 — Reduction from Boolean circuits to Minesweeper](05_reduction-from-boolean-circuits.md)
