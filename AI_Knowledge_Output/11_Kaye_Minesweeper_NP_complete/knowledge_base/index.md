---
source: np.pdf (Kaye 2000), 7 pages
topics: [index, mục lục, bản đồ tri thức, figure inventory]
last_processed: 2026-12-10
---

# Index — Minesweeper is NP-complete (Kaye 2000)

## Mục lục theo chủ đề

| # | Topic | File | Core content |
|---|---|---|---|
| 01 | Complexity background | [`topics/01_complexity-background-p-np-reductions.md`](topics/01_complexity-background-p-np-reductions.md) | **P**, **NP**, nondeterminism, Pratt certificate (Figure 1), reduction, NP-completeness, Cook–Levin, SAT (Figure 2) |
| 02 | Game and decision problem | [`topics/02_minesweeper-game-and-decision-problem.md`](topics/02_minesweeper-game-and-decision-problem.md) | rules 0–8; Figures 3–4; consistency; membership in NP; open complement; Figure 5 (90 inputs) |
| 03 | Wires and routing | [`topics/03_wires-splitters-not-gate.md`](topics/03_wires-splitters-not-gate.md) | Figure 6 wire; centre 1s; Figure 7 bend/terminator; Figure 8 splitter; Figure 9 NOT; Figure 10 phase-changer |
| 04 | AND gate and planar library | [`topics/04_and-gate-and-planar-gate-library.md`](topics/04_and-gate-and-planar-gate-library.md) | Figures 11–12 cross-over via three splitters + three XOR gates; Figure 13 AND gate analysis |
| 05 | Reduction from circuits | [`topics/05_reduction-from-boolean-circuits.md`](topics/05_reduction-from-boolean-circuits.md) | Figure 14 formula; $T$ terminator; $N \times N$ boxes; $N^2n^2$; polynomial time; conclusion |
| 06 | Strengthened result | [`topics/06_strengthened-result-and-consequences.md`](topics/06_strengthened-result-and-consequences.md) | star mines dispensable; 0-neighbour condition; auto-clear; practical play; $P$ vs $NP$; acknowledgment |

## Tra cứu nhanh

| Cần gì | Đi đâu |
|---|---|
| Thuật ngữ | [`glossary.md`](glossary.md) |
| Số liệu, tham chiếu, bảng hình | [`facts_and_data.md`](facts_and_data.md) |
| Q&A | [`faq.md`](faq.md) |
| Mâu thuẫn, OCR, điểm mờ | [`_analysis_notes.md`](_analysis_notes.md) |
| Kiểm kê nguồn | [`_inventory.md`](_inventory.md) |
| Toàn văn gốc | [`raw/pdf/kaye_minesweeper_np_complete.md`](raw/pdf/kaye_minesweeper_np_complete.md) |
| Skill set | [`../skill_set/README.md`](../skill_set/README.md) |

## Mục lục theo cấu trúc bài báo

| Paper section | PDF page | Raw lines | Topic(s) |
|---|---|---|---|
| *NP-completeness* — opening, P, robustness | trang 1–2 | 14–96 | 01 |
| *NP-completeness* — NP, Figure 1 (Pratt) | trang 2 | 97–193 | 01 |
| Figure 2 (SAT) and the NP-complete definition | trang 3 | 196–308 | 01 |
| *The Minesweeper Game* — rules, Figure 3 | trang 3–4 | 284–339 | 02 |
| Figure 4, the general problem, NP membership, complement | trang 4 | 319–373 | 02 |
| Figure 5 (reduction to SAT) | trang 4 | 374–392 | 02 |
| *Boolean Circuits in Minesweeper* — Figures 6–10 | trang 5 | 395–534 | 03 |
| Figures 11–12 (cross-over, XOR) | trang 5–6 | 535–570 | 04 |
| Figure 13 (AND gate) | trang 6 | 547–613 | 04 |
| Figure 14, $N^2n^2$, conclusion | trang 6–7 | 614–649 | 05 |
| Strengthenings, practice, open problem, Acknowledgment | trang 7 | 650–694 | 06 |

## Bảng 14 hình của bài

| Figure | Caption / subject | Page | State in this KB |
|---|---|---|---|
| 1 | Pratt's nondeterministic algorithm for primality | trang 2 | **text captured** (4 steps) |
| 2 | The NP-complete problem SAT | trang 3 | **text captured** (definition) |
| 3 | An example position in Minesweeper | trang 4 | caption + debris only — `[KHÔNG RÕ]` |
| 4 | Determine the location of all mines ($6 \times 6$) | trang 4 | caption + debris only — `[KHÔNG RÕ]` |
| 5 | Reduction of the Minesweeper problem to SAT | trang 4 | **text captured** (90 inputs) |
| 6 | A wire | trang 5 | caption only — `[KHÔNG RÕ]` |
| 7 | (a) A bent wire (b) A terminated wire | trang 5 | caption only — `[KHÔNG RÕ]` |
| 8 | A three-way splitter | trang 5 | caption only — `[KHÔNG RÕ]` |
| 9 | A NOT gate | trang 5 | caption only — `[KHÔNG RÕ]` |
| 10 | A phase-changer made from two NOT gates | trang 6 | caption only — `[KHÔNG RÕ]` |
| 11 | Crossing two wires with three XOR gates | trang 6 | caption only — `[KHÔNG RÕ]` |
| 12 | Making an XOR gate with AND and NOT gates | trang 6 | caption only — `[KHÔNG RÕ]` |
| 13 | An AND gate | trang 6 | caption (OCR: "Figure t3") + prose analysis — `[KHÔNG RÕ]` for layout |
| 14 | A Minesweeper circuit for $(P \lor Q) \land (R \lor \lnot Q)$ | trang 7 | caption + labels only — `[KHÔNG RÕ]` |

## Bản đồ khái niệm

```text
Minesweeper is NP-complete (Kaye 2000)
├── Background (trang 1–3)
│   ├── P: n, n², n³, n⁴; input length; fixed alphabet
│   ├── NP: guess + verify
│   ├── Certificate: Pratt's algorithm (1975)
│   └── Reduction → NP-completeness → Cook (1971) / Levin (1973)
├── The problem (trang 3–4)
│   ├── rules: 0–8 mines in 8 neighbours
│   ├── decision problem: is the partial grid consistent?
│   ├── in NP: guess the mines
│   ├── complement: open ("not at all clear")
│   └── Minesweeper → SAT (Figure 5: 90 inputs per square)
├── The construction (trang 5–6)
│   ├── wire (Figure 6): x / x', truth behind centre 1s
│   ├── bend + terminator (Figure 7): 1221 / 12321
│   ├── splitter (Figure 8): X and X'
│   ├── NOT gate (Figure 9)
│   ├── phase-changer (Figure 10): two NOT gates
│   ├── cross-over (Figure 11): 3 splitters + 3 XOR gates
│   ├── XOR (Figure 12): AND + NOT
│   └── AND gate (Figure 13): U, V → T; central 4
└── The reduction (trang 6–7)
    ├── Figure 14: (P ∨ Q) ∧ (R ∨ ¬Q); legend
    ├── T terminator forces true
    ├── N × N boxes → N²n²
    ├── polynomial time → SAT ≤p Minesweeper
    └── NP-complete; strengthened: no *s; 0-neighbour condition
```
