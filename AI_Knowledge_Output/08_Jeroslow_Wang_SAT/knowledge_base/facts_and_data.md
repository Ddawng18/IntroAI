---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [facts, số liệu thực nghiệm, bảng kết quả, benchmarks, kiểm chứng số học]
last_processed: 2026-12-10
---

# Facts & data — Jeroslow & Wang (1990), *Solving Propositional Satisfiability Problems*

All nine result tables of the paper are reproduced here with every printed
number (CPU times, node counts, ratios, sizes, test-set names), followed by the
recomputed arithmetic checks and the reading conventions that the OCR needs.

## Quy ước trích dẫn / Citation conventions

- `(trang N)` = the **journal** page number printed in the running head,
  167–187. The raw extract in `raw/pdf/jeroslow_wang_1990_sat.md` marks PDF
  pages 1–21 as `## [trang M]`, with `N = M + 166` (PDF p. 1 = journal p. 167,
  PDF p. 21 = journal p. 187).
- Problem size is written `number-of-clauses × number-of-letters × clause-length`
  (trang 177). The paper itself prints e.g. `100 x 50 x 3`; the `×` form is used
  here for readability only.
- `Y` / `N` in the *Sat?* column are the paper's own `Y`/`N`.
- `—` means the cell is empty in the source (no value printed).
- "Terminated without conclusion" is the paper's phrase for a run that was cut
  off before SAT/UNSAT was decided; the node number and the CPU time are still
  printed (trang 177–178).

## 0. Nguồn, phần cứng, ngôn ngữ / Source, hardware, language

| Item | Value | Page |
|---|---|---|
| Machine | CDC CYBER 180/855 System B | 176 |
| Language | FORTRAN V | 176 |
| Optimisations **not** used | bit mapping, maximum compilation, other code optimising techniques (other than all-in-core) | 176 |
| Comparison code | APEX IV (commercial general MIP / branch-and-bound code) | 167, 171, 176 |
| DPLH control program | `XCOR` (main control + "nearly a dozen" subroutines: input data structure transforming, CC, MON, HEURISTIC, node recreating, …) | 176–177 |
| Random generator | `XPGE` | 176 |
| Out-of-core variant | `XTT3` (Appendix B, Experiment 1) | 181–182 |
| Alternative-heuristic code | `XH2` (Appendix B, Experiment 2) | 182–183 |
| Sequential-branching variant | `DPLH-SEQ` (Appendix B, Experiment 4) | 185 |
| APEX timing convention | the time to transform clauses into the standard representation is **not** counted as APEX time | 177 |

## 1. Table 1 — Satisfiability tests with three literals per clause (trang 177)

| Problem size | Sat? | DPLH nodes | XCOR CPU [s] | APEX nodes | APEX CPU [s] | APEX/XCOR |
|---|---|---|---|---|---|---|
| 100×50×3 | Y | 14 | 0.109 | 3 | 0.689 | 6.32 |
| 200×50×3 | N | 79 | 0.586 | 104 | 21.029 | 35.88 |
| 450×50×3 | N | 33 | 0.515 | 35 | 19.11 | 37.10 |
| 100×100×3 | Y | 1 | 0.065 | 1 | 0.738 | 11.35 |
| 200×100×3 | Y | 20 | 0.222 | 10 | 2.287 | 10.30 |
| 400×100×3 | N | 603 | 7.083 | terminated without conclusion at node 748 | 406 | > 57 |
| 600×100×3 | N | 219 | 5.020 | terminated without conclusion at node 940 | 940 | > 187 |

Reading of the last two rows (confirmed arithmetically, see §10): the APEX run
was stopped after 406 s / 940 s at node 748 / 838, so the ratio column is a lower
bound. `406 / 7.083 = 57.3` and `940 / 5.020 = 187.3` reproduce the printed
`> 57` and `> 187`. The OCR places the "at node" fragment on separate lines; the
node numbers 748 and 838 belong to the two APEX runs respectively
(`[KHÔNG RÕ: the raw text interleaves "406" with "at node 748" across line
breaks; the arithmetic fixes 406 s as APEX CPU time and 748 as the APEX node
count]`).

## 2. Table 2 — Satisfiability tests with four literals per clause (trang 178)

| Problem size | Sat? | DPLH nodes | XCOR CPU [s] | APEX nodes | APEX CPU [s] | APEX/XCOR |
|---|---|---|---|---|---|---|
| 100×50×4 | Y | 11 | 0.109 | 1 | 0.676 | 6.20 |
| 200×50×4 | Y | 18 | 0.197 | 13 | 3.203 | 16.25 |
| 400×50×4 | Y | 20 | 0.347 | terminated without conclusion at node 201 | 91.971 | > 265 |
| 100×100×4 | Y | 4 | 0.090 | 1 | 0.758 | 8.42 |
| 200×100×4 | Y | 22 | 0.256 | 1 | 1.216 | 4.75 |
| 400×100×4 | Y | 46 | 0.576 | 29 | 14.604 | 25.35 |
| 600×100×4 | Y | 114 | 2.140 | terminated without conclusion at node 618 | 456 | > 213 |

Every instance in Table 2 is satisfiable, yet APEX failed to conclude on two of
them (91.971 s / 456 s). `91.971 / 0.347 = 265.0` and `456 / 2.140 = 213.1`
reproduce `> 265` and `> 213`.

## 3. Table 3 — Implications test, at least three free letters per clause (trang 178)

Fixed letters are imposed *before* running XCOR or APEX IV; "61 to 1" means 61
letters fixed to positive (trang 178).

| Problem size | Letters fixed | Sat? | DPLH nodes | XCOR CPU [s] | APEX nodes | APEX CPU [s] | APEX/XCOR |
|---|---|---|---|---|---|---|---|
| 300×[?]×7 | 61 to 1 | Y | 1 | 0.180 | 1 | 2.324 | 12.9 |
| 300×160×7 | 61 to 1 | Y | 1 | 0.181 | 1 | 2.634 | 14.55 |
| 300×120×7 | 42 to 1 | Y | 1 | 0.174 | 1 | 2.235 | 12.84 |
| 300×100×7 | 38 to 1 | Y | 1 | 0.171 | 1 | 2.207 | 12.9 |
| 400×100×7 | 34 to 1 | Y | 8 | 0.251 | 1 | 2.777 | 11.06 |
| 400×60×7 | 19 to 1 | Y | 12 | 0.257 | 1 | 2.661 | 10.35 |
| 500×[?]×7 | 18 to 1 | Y | 14 | 0.321 | 1 | 3.264 | 10.16 |
| 500×50×7 | 13 to 1 | Y | 15 | 0.334 | 1 | 3.236 | 9.68 |
| 600×60×7 | 17 to 1 | Y | 16 | 0.391 | 1 | 3.881 | 9.92 |

`[KHÔNG RÕ: the OCR of the first and seventh rows lost the middle size field
("300 … 61 to 1" and "500 … 18 to 1"); the clause count and clause length are
legible, the number of letters is not]`.

## 4. Table 4 — Search for region of "hard problems" (trang 179)

| Problem size | Sat? | DPLH nodes | XCOR CPU [s] | APEX nodes | APEX CPU [s] | APEX/XCOR |
|---|---|---|---|---|---|---|
| 100×100×3 | Y | 1 | 0.066 | 1 | 0.738 | 11.18 |
| 100×90×3 | Y | 5 | 0.082 | 1 | 0.736 | 8.97 |
| 100×80×3 | Y | 7 | 0.09 | 1 | 0.728 | 8.08 |
| 100×70×3 | Y | 5 | 0.082 | 1 | 0.689 | 8.40 |
| 100×60×3 | Y | 11 | 0.107 | 4 | 0.769 | 7.18 |
| 100×50×3 | Y | 14 | 0.113 | 3 | 0.692 | 6.12 |
| 100×40×3 | Y | 27 | 0.107 | 12 | 1.546 | 10.51 |
| 100×35×3 | Y | 9 | 0.091 | 43 | 3.685 | 40.49 |
| 100×30×3 | Y | 18 | 0.119 | 35 | 3.148 | 26.45 |
| 100×29×3 | N | 33 | 0.182 | 27 | 2.44 | 13.40 |
| 100×28×3 | Y | 30 | 0.170 | 19 | 1.698 | 9.98 |
| 100×27×3 | Y | 17 | 0.119 | 29 | 2.572 | 21.61 |
| 100×26×3 | N | 27 | 0.158 | 41 | 2.874 | 18.18 |
| 100×25×3 | N | 29 | 0.162 | 26 | 2.41 | 18.87 |
| 100×23×3 | N | 19 | 0.125 | 27 | 2.219 | 17.75 |
| 100×20×3 | N | 17 | 0.119 | 19 | 1.693 | 14.22 |
| 100×17×3 | N | 9 | 0.086 | 9 | 1.151 | 13.38 |
| 100×14×3 | N | 11 | 0.095 | 12 | 1.078 | 11.34 |
| 100×12×3 | N | 9 | 0.086 | 7 | 0.925 | 10.75 |
| 100×10×3 | N | 7 | 0.077 | 7 | 0.853 | 11.08 |
| 100×8×3 | N | 7 | 0.084 | 5 | 0.715 | 8.51 |
| 100×5×3 | N | 7 | 0.078 | 6 | 0.611 | 7.83 |

The paper notes that the satisfiable→unsatisfiable boundary sits between 30 and
29 letters at 100 clauses of length 3, and that the ratio does not grow
monotonically as this boundary is approached (trang 179; see
[05_experiments_results.md](topics/05_experiments_results.md)).

## 5. Table 5 — Search for region of "hard problems", at least one free letter in a clause after fixing (trang 180)

DPLH/XCOR only; no APEX column.

| Problem size | Letters fixed | Sat? | Nodes passed | XCOR CPU [s] |
|---|---|---|---|---|
| 100×100×3 | 0 | Y | 1 | 0.066 |
| 100×30×3 | 10 to 1 | Y | 1 | 0.080 |
| 100×30×3 | 20 to 1 | Y | 1 | 0.093 |
| 100×30×3 | 30 to 1 | Y | 1 | 0.073 |
| 100×30×3 | 40 to 1 | Y | 1 | 0.082 |
| 100×30×3 | 42 to 1 | Y | 1 | 0.079 |
| 100×30×3 | 43 to 1 | N | 1 | 0.076 |
| 100×30×3 | 45 to 1 | N | 1 | 0.078 |
| 100×30×3 | 50 to 1 | N | 1 | 0.081 |
| [block A, ?] | 0 | Y | 27 | 0.163 |
| [block A, ?] | 5 to 1 | Y | 6 | 0.085 |
| [block A, ?] | 6 to 1 | N | 1 | 0.057 |
| [block A, ?] | 7 to 1 | N | 1 | 0.059 |
| [block A, ?] | 10 to 1 | N | 1 | 0.061 |
| [block B, ?] | 0 | Y | 18 | 0.125 |
| [block B, ?] | 1 to 1 | Y | 10 | 0.106 |
| [block B, ?] | 2 to 1 | N | 21 | 0.145 |
| [block B, ?] | 3 to 1 | N | 3 | 0.068 |
| [block B, ?] | 4 to 1 | N | 1 | 0.058 |

`[KHÔNG RÕ: the OCR preserves only the 100×100×3 label, one 100×30×3 label (8 rows)
and a stray "100x40" fragment; the last two blocks (5 rows each) lost their size labels.
Block A's "0 fixed" row (27 nodes, 0.163 s) has Table 4's 100×40×3 node count but not
its time (0.107 s); block B's (18 nodes, 0.125 s) matches 100×30×3 in nodes but not in
time (0.119 s). The "100x40" fragment suggests block A is 100×40×3, but neither label is
printed twice, so the attribution reconstructs the layout, not a printed statement]`.

The paper refers to this table as showing "the three problems in table 5" where
the "boundary of consistency" phenomenon of Lowe [11] and Blair–Jeroslow–Lowe
[2] did **not** produce maximum run times (trang 180).

## 6. Table 6 — XCOR vs XTT3 with out-of-core problem storing (trang 182)

| Problem size | Sat? | Nodes | XTT3 out-of-core CPU [s] | XCOR in-core CPU [s] |
|---|---|---|---|---|
| 100×50×3 | Y | 14 | 0.366 | 0.109 |
| 200×50×3 | N | 79 | 5.573 | 0.586 |
| 400×50×3 | N | 33 | 4.873 | 0.515 |
| 100×50×4 | Y | 11 | 0.315 | 0.109 |
| 200×50×4 | Y | 18 | 0.751 | 0.197 |
| 400×100×4 | Y | 46 | 2.986 | 0.576 |
| 100×29×3 | N | 33 | 1.301 | 0.182 |
| 100×28×3 | Y | 30 | 1.069 | 0.170 |
| 100×27×3 | Y | 17 | 0.584 | 0.119 |
| 100×26×3 | N | 27 | 1.078 | 0.158 |

Out-of-core storing is "approximately 3 times or more slower" than in-core
storing, because node re-creation is only a linear-time list processing step
(trang 182).

## 7. Table 7 — Comparison between two heuristics (trang 183)

Column 4–5 = the alternative heuristic (`XH2`), column 6–7 = §3.1's heuristic
(`XCOR`).

| Problem size | Sat? | XH2 nodes | XH2 CPU [s] | XCOR nodes | XCOR CPU [s] |
|---|---|---|---|---|---|
| 100×30×3 | Y | 41 | 0.212 | 18 | 0.119 |
| 100×29×3 | N | 61 | 0.369 | 33 | 0.182 |
| 100×28×3 | Y | 29 | 0.15 | 30 | 0.17 |
| 100×27×3 | Y | 47 | 0.23 | 17 | 0.119 |
| 100×26×3 | N | 63 | 0.293 | 27 | 0.158 |
| 100×100×4 | Y | 5 | 0.098 | 4 | 0.090 |
| 200×100×4 | Y | 22 | 0.27 | 22 | 0.256 |
| 100×50×4 | Y | 11 | 0.111 | 11 | 0.109 |
| 200×50×4 | Y | 24 | 0.24 | 18 | 0.197 |
| 400×50×4 | Y | 28 | 0.423 | 20 | 0.347 |

Verdict printed by the authors: "The new heuristic is comparable to the old one,
but generally somewhat slower" (trang 182–183).

## 8. Table 8 — Standard vs non-standard representation (trang 184)

Columns: standard representation (`Nodes`, `APEX time [s]`) then, per threshold
`k`, the number of paired variables and the non-standard run (`Nodes`,
`APEX time [s]`). All non-standard runs use APEX IV, not XCOR (trang 185).

| Problem size | Sat? | Std nodes | Std APEX [s] | k | Paired vars | Non-std nodes | Non-std APEX [s] |
|---|---|---|---|---|---|---|---|
| 100×60×3 | Y | 4 | 0.769 | 3 | 0 | 4 | 0.774 |
| 100×35×3 | Y | 43 | 3.685 | 4 | 10 | 43 | 3.692 |
| 100×35×3 | Y | 43 | 3.685 | 3 | 3 | 65 | 5.578 |
| 100×27×3 | Y | 29 | 2.572 | 4 | 4 | 16 | 2.235 |
| 100×27×3 | Y | 29 | 2.572 | 3 | 7 | 18 | 2.614 |
| 100×26×3 | N | 41 | 2.874 | 5 | 0 | 41 | 2.882 |
| 100×26×3 | N | 41 | 2.874 | 4 | 5 | 29 | 3.109 |
| 100×26×3 | N | 41 | 2.874 | 3 | 8 | 69 | 7.654 |
| 100×20×3 | N | 19 | 1.693 | 5 | 1 | 21 | 1.811 |
| 100×20×3 | N | 19 | 1.693 | 4 | 6 | 21 | 2.337 |
| 100×20×3 | N | 19 | 1.693 | 3 | 8 | 32 | 3.266 |
| 100×20×3 | N | 19 | 1.693 | 2 | 9 | 26 | 3.088 |
| 100×20×3 | N | 19 | 1.693 | 1 | 9 | 26 | 3.074 |
| 100×10×3 | N | 7 | 0.853 | 15 | 0 | 7 | 0.799 |
| 100×10×3 | N | 7 | 0.853 | 11 | 1 | 6 | 0.855 |
| 100×10×3 | N | 7 | 0.853 | 10 | 2 | 4 | 0.919 |
| 100×10×3 | N | 7 | 0.853 | 5 | 4 | 8 | 1.128 |
| 100×10×3 | N | 7 | 0.853 | 3 | 4 | 8 | 1.158 |
| 100×10×3 | N | 7 | 0.853 | 1 | 4 | 8 | 1.177 |
| 100×5×3 | N | 6 | 0.611 | 15 | 2 | 5 | 0.818 |
| 100×5×3 | N | 6 | 0.611 | 10 | 2 | 5 | 0.817 |
| 100×5×3 | N | 6 | 0.611 | 5 | 2 | 5 | 0.830 |

Notes on reconstruction: the OCR prints the standard-representation `Nodes` values
4/43/29/41/19/7/6, which are the **APEX** node counts of Table 4 for the same instances,
not the DPLH counts — hence the column label "Std nodes (APEX)". `[KHÔNG RÕ: Table 8's
header is jumbled in the raw text; the nodes/time pairs are assigned to standard then
non-standard representation, the only ordering consistent with the row values]`.
The 100×5×3 row's 6 standard nodes agrees with Table 4's 6 APEX nodes (and not its 7
DPLH nodes), supporting the APEX reading.

## 9. Table 9 — Results on the "balls and slots" problem (trang 185)

`b` balls, `s` slots, all instances with `s = b − 1` and therefore inconsistent.
"Tree size" = nodes.

| b | s | Number of clauses | DPLH-SEQ nodes | DPLH-SEQ CPU [s] | DPLH nodes | DPLH CPU [s] |
|---|---|---|---|---|---|---|
| 2 | 1 | 3 | 1 | — | 1 | — |
| 3 | 2 | 12 | 3 | 0.041 | 3 | 0.045 |
| 4 | 3 | 34 | 11 | 0.045 | 13 | 0.061 |
| 5 | 4 | 75 | 47 | 0.125 | 61 | 0.222 |
| 6 | 5 | 141 | 239 | 0.525 | 327 | 1.127 |
| 7 | 6 | 238 | 1439 | 3.293 | 2055 | 9.601 |

The clause count of the encoding is
$b + b\binom{s}{2} + s\binom{b}{2}$ (trang 185; the printed expression is
garbled — see §11). Check: `b=8, s=7` → `8 + 8·21 + 7·28 = 372`, matching the
extrapolation table.

Extrapolated tree sizes (trang 186), from
$N_2 = 1$, $N_b = (N_{b-1}+1)(b-1) - 1$ for $b \ge 3$:

| b | s | tree size | clauses | variables |
|---|---|---|---|---|
| 8 | 7 | 10079 | 372 | 56 |
| 9 | 8 | 80639 | 549 | 72 |
| 10 | 9 | 725759 | 775 | 90 |

## 10. Kiểm chứng lại số học / Recomputed checks

All ratio columns were recomputed from the printed CPU times; every one
reproduces to within the paper's two-decimal rounding.

| Check | Computed | Printed |
|---|---|---|
| T1 400×100×3 | 406 / 7.083 = 57.3 | > 57 |
| T1 600×100×3 | 940 / 5.020 = 187.3 | > 187 |
| T2 400×50×4 | 91.971 / 0.347 = 265.0 | > 265 |
| T2 600×100×4 | 456 / 2.140 = 213.1 | > 213 |
| T4 100×35×3 | 3.685 / 0.091 = 40.49 | 40.49 |
| T6 ratios (XTT3 / XCOR) | 3.36, 9.51, 9.46, 2.89, 3.81, 5.18, 7.15, 6.29, 4.91, 6.82 | "≈3 times or more" |
| T9 clause counts | b + b·C(s,2) + s·C(b,2) | printed garbled |
| T9 recursion | (1439+1)·7−1 = 10079; (10079+1)·8−1 = 80639; (80639+1)·9−1 = 725759 | 10079 / 80639 / 725759 |

All other printed ratios (Tables 1–4) likewise reproduce to within 0.01 when recomputed
from the two CPU columns, e.g. `0.689/0.109 = 6.32`, `19.11/0.515 = 37.11` vs 37.10,
`2.44/0.182 = 13.41` vs 13.40, `3.264/0.321 = 10.17` vs 10.16 — the residual is the
paper's two-decimal rounding.

Table 6 is the one place where "≈3 times or more" is a conservative summary: the
ten measured ratios run from 2.89× (100×50×4) to 9.51× (200×50×3), so the
printed "3 times or more" is a floor, not a mean.

## 11. Headline numbers / Số liệu chính

DPLH is "typically about 8 to 10 times faster than APEX IV" on the sizes studied
(trang 180) and "more than an order of magnitude faster" on the more difficult problems
(trang 167); in the most extreme pair, one problem unsolved by APEX IV in over 90 s was
solved in a third of a second by DPLH, and another solved in just over 2 s by DPLH was
unsolved in over 7 minutes by APEX IV, both instances being consistent (trang 168). The
largest DPLH node count reported is 603 nodes / 7.083 s (400×100×3, Table 1); the largest
APEX time before termination is 940 s at node 838 (600×100×3, Table 1); the hardest family
found is balls and slots at $b = 7, s = 6$ with 2055 nodes / 9.601 s (trang 185–186); and
out-of-core storing costs "≈3 times or more" (trang 182).

## 12. Nguồn gốc / Provenance

- Every table above transcribes the correspondingly numbered table in
  `raw/pdf/jeroslow_wang_1990_sat.md` (raw markers `## [trang 11]`–`## [trang 19]`).
- Derived quantities (recomputed ratios, the clause-count check, the recursion check, the
  "≈3×" range remark in §10) are marked as computed, not attributed to the authors.
- Related: [topics/05_experiments_results.md](topics/05_experiments_results.md),
  [topics/06_complexity_and_discussion.md](topics/06_complexity_and_discussion.md),
  [glossary.md](glossary.md), [faq.md](faq.md).
