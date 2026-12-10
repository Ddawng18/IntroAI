---
source: np.pdf (Kaye 2000), 7 pages
topics: [facts, numbers, citations, footnotes, key statements]
last_processed: 2026-12-10
---

# Facts & Data — Minesweeper is NP-complete

## 1. Bibliographic facts (from the article's own pages)

| Item | Value | Page |
|---|---|---|
| Author | Richard Kaye | trang 1 |
| Title | "Minesweeper is NP-complete" | trang 1 |
| Journal | *The Mathematical Intelligencer* | trang 1 |
| Volume / number / year | **22** / **2** / **2000** | trang 1 |
| Printed page range | **9–15** (footers "9", "10", … "15") | trang 1–7 |
| Publisher line | "© 2000 SPRINGER-VERLAG NEW YORK" | trang 1 |
| Running head | "VOLUME 22, NUMBER 2, 2000" | trang 1–7 |
| PDF pages | 7 | all |
| Extracted characters | 30.926 (per `_inventory.md`) | — |
| Section headings | *NP-completeness*; *The Minesweeper Game*; *Boolean Circuits in Minesweeper*; *Acknowledgment* | trang 1, 3, 5, 7 |

## 2. Every number in the paper

| Value | Where it appears | Page |
|---|---|---|
| $n$, $n^2$, $n^3$, $n^4$ | running times defining **P** | trang 1 |
| 10001 (binary), $n = 5$ | worked example with input 17 | trang 1 |
| $y, z > 1$; $yz = x$ | compositeness guess | trang 2 |
| $(x-1)$, $a_1 a_2 \cdots a_n$, $2^{(x-1)/a_i}$ | Pratt's algorithm | trang 2 |
| $x = 2$, $x = 1$ | Pratt's base cases | trang 2 |
| $2^n$ | brute-force combinations of SAT | trang 3 |
| 0 to 8 | a revealed square's number | trang 3 |
| eight | neighbouring squares counted | trang 3 |
| A, B, C, D, E, F | lettered squares of Figure 3 | trang 3–4 |
| "a 2 or a 3" | the number revealed at D that decides F | trang 4 |
| 2s, 4s, 5 | numbers driving the A/B deductions | trang 4 |
| $6 \times 6$; sixteen | Figure 4 board and revealed squares | trang 4 |
| 90 | inputs of each per-square SAT circuit ($a_m, a_0, \ldots, i_8$) | trang 4 |
| 9 squares × 10 states | compiler's arithmetic matching "90" | trang 4 |
| three-by-three | block $a \ldots i$ for Figure 5 | trang 4 |
| $90^\circ$ | the bend of Figure 7(a) | trang 5 |
| 1221 and 3 | numbers locating the bend's mines | trang 5 |
| 12321 | numbers locating the terminator's mines | trang 5 |
| 3 (three-way) | splitter caption | trang 5 |
| 1s in three-by-three blocks | what the phase-changer re-aligns | trang 5 |
| three splitters, three XOR gates | simulated crossing | trang 6 |
| two NOT gates | the phase-changer | trang 5 |
| three bent pieces | alternative phase-changer | trang 5 |
| 4 | the AND gate's central square | trang 6 |
| 3 above and below $a_3$ | the AND gate analysis | trang 6 |
| four mines ($s$, $t$, $r$, \*) | seen by the central 4 when $T$ true | trang 6 |
| 2 or 3 mines | seen by the central 4 when $T$ false | trang 6 |
| $a_1, a_2, a_3$; $b_1, b_2, b_3$ | the AND gate's helper devices | trang 6 |
| $N$ (unspecified), $N \times N$ | constant gadget box | trang 7 |
| $N^2 n^2$ | total size of the construction | trang 7 |
| three 1s | vertical row cut to force the $T$ wire true | trang 6 |
| 25–29, 9(2) | Goldschlager page range and volume | trang 6 |
| 214–220, 4 | Pratt page range and volume | trang 2 |
| 151–158 | Cook page range | trang 3 |
| 265–266, 9 | Levin page range and volume | trang 3 |

## 3. Footnotes (all six)

| # | Content | Page |
|---|---|---|
| 1 | V. R. Pratt, "Every prime has a succinct certificate," *SIAM J. Comput.* **4** (1975), 214–220 | trang 2 |
| 2 | Technical point: the algorithm for $A$ on input $f(x)$ is bounded by a polynomial in the length of $f(x)$, not $x$; but $f(x)$ is computed in polynomial time, so its length is polynomially bounded in the length of $x$ | trang 3 |
| 3 | S. A. Cook, "The complexity of theorem proving procedures," *Proc. Third Annual ACM Symposium on the Theory of Computing* (1971), 151–158 | trang 3 |
| 4 | L. Levin, "Universal search problems," *Problems of Information Transmission* **9** (1973), 265–266 | trang 3 |
| 5 | "Windows" is a trademark of Microsoft. The author has no connections with Microsoft, and nothing here should be regarded as comment on any of Microsoft's products | trang 3 |
| 6 | L. M. Goldschlager, "The monotone and planar circuit value problems are log space complete for P," *SIGACT News* **9**(2) (Summer 1977), 25–29 | trang 6 |

## 4. Verbatim statements worth quoting

| Statement | Page |
|---|---|
| "a number from 0 to 8, which is the number of mines in the eight immediately neighbouring squares" | trang 3 |
| "to determine if the data given are consistent" | trang 4 |
| "it suffices to guess the positions of the mines and then verify that these mines produce the numbers seen" | trang 4 |
| "It is not at all clear whether the complementary problem … is in NP" | trang 4 |
| "the Minesweeper problem can be reduced to SAT" | trang 4 |
| "In fact, the Minesweeper problem is NP-complete." | trang 4 |
| "If the squares just behind the centre 1s are mines … then the value carried is true" | trang 5 |
| "the outputs are two signals $X$ and an inverted signal $X'$" | trang 5 |
| "this device enables the alignment of the 1s in three-by-three blocks to change" | trang 5 |
| "a crossing of two wires can be simulated in the plane by using three splitters and three XOR gates" | trang 6 |
| "the whole configuration represents an AND gate, as required" | trang 6 |
| "the overall size of the configuration is therefore of the order of $N^2n^2$" | trang 7 |
| "hence so is the Minesweeper problem" | trang 7 |
| "no \*s need be given" | trang 7 |
| "all squares neighbouring one marked 0 are uncovered" | trang 7 |
| "this … does not give any significant help for solving the Minesweeper problem" | trang 7 |
| "there remains a considerable art to playing the game" | trang 7 |
| "assuming $P \ne NP$" | trang 7 |

## 5. Structure of the argument (claim inventory)

| Claim | Status in the paper | Page |
|---|---|---|
| Minesweeper $\in$ NP | argued (guess the mines, verify) | trang 4 |
| Minesweeper reduces to SAT | argued (Figure 5) | trang 4 |
| SAT reduces to Minesweeper | argued (Figures 6–14 + size bound) | trang 5–7 |
| Minesweeper is NP-complete | conclusion | trang 7 |
| Inconsistency (complement) $\in$ NP | **not settled** | trang 4 |
| Real-world boards are hard | **denied** in spirit ("unlikely to be like") | trang 7 |
| Efficient algorithm exists | **open**; finding one would settle $P = NP$ | trang 7 |
