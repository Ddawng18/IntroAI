---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [phân tích xác suất, ngưỡng thoả mãn, SAT threshold, easy-hard-easy, Friedgut, stochastic local search, GSAT, WalkSAT]
last_processed: 2026-12-10
---

# Topic 05 — Probabilistic Analysis, Thresholds and Local Search (Phân tích xác suất, ngưỡng và tìm kiếm cục bộ)

## Bản đồ tiết mục (Section map)

| § | Title | Pages |
|---|---|---|
| 1.21 | Probabilistic analysis: SAT algorithms | 36–43 |
| 1.22 | Probabilistic analysis: thresholds | 43–46 |
| 1.23 | Stochastic Local Search (Hoos) | 46–47 |

## Tóm tắt

Two input distributions dominate the literature: the **variable width** distribution, producing random `(n,m,p)`-CNF expressions, and the **constant width** distribution, producing random `(n,m,k)`-CNF, "widely known as a uniform random k-SAT instance" (trang 37). The first produced a surprising negative lesson: large random `(n,m,p)` expressions are dominated by trivially satisfiable or trivially refutable formulas, so "probabilistic analysis can be highly misleading" and by the mid-1990s research on that distribution "all but disappeared" (trang 38–40).

The second produced the satisfiability threshold `rk` and the "easy-hard-easy" phenomenon, dated by the chapter to Mitchell, Selman and Levesque (217) (1992) (trang 44). Section 1.23 then presents stochastic local search, "one of the most successfully and widely used general strategies for solving hard combinatorial problems" (trang 46).

## Nội dung chi tiết

**Variable width (trang 37–40).** Goldberg (125) (1979) analysed a DPLL variant that ignores pure literals and unit clauses, bounding average complexity by `O(m^{−1/log(p)n})` for fixed `0 < p < 1` — including the "unbiased" space at `p = 1/3` — and "even 10 years afterward some people still believed it was the definitive probabilistic result on satisfiability algorithms" (trang 37). Franco and Paull (112) (1983) then showed large random `(n,m,p)` sets are dominated by trivially satisfiable expressions; (108) (1986) refined this to `p > ln(m)/n` for satisfiability with high probability and `p < ln(m)/2n` for unsatisfiability, the latter usually because a clause is empty (trang 37–38). Hence such formulas "are usually trivially solved" and the generator "are no longer considered interesting by many" (trang 38). Figure 1.1 partitions the parameter space by polynomial-average-time solvability, with named regions for Goldberg, Counting (Iwama (160) (1989)), Backtracking, Pure Literals ((237) (1985)), Unit Clauses ((109) (1993)), Limited Resolution ((107) (1991)) and Probe Order Backtracking ((238) (1997)); by 1997 "what Goldberg had set out to do in 1979 … had been accomplished", yet near-total coverage is "rather disturbing" given practical hardness, which pushed attention to constant width (trang 38–40).

**Constant width and the threshold (trang 40–43).** Franco and Paull (112) (1983, corrections (234) (1987)) showed that for all `k ≥ 3` and fixed `m/n > 0` Goldberg's algorithm takes exponentially many steps, and that a random `(n,m,k)`-CNF is unsatisfiable with probability tending to 1 when `m/n > −ln(2)/ln(1−2^{−k})` — `5.19` for `k = 3` (trang 40). Positive results began with UC (58) (1986), whose "clause-flows" analysis was later refined by Achlioptas (2) (2001) using a theorem of Wormald (291); GUC (59) (1990) and SC (63) (1992) reached `m/n < O(1)·2^k/k` (trang 40–41). The gap between `2^k ln(2)` and `2^k/k` made the location of `rk` "the 'Why 2^k?' problem (Pittel, 1999)", settled as `rk = 2^k ln(2) − O(k)` by Achlioptas, Moore and Peres (6; 7) (2002, 2004) through the second moment method on NAE-k-SAT (trang 41). For `k = 3` experiments suggest `r3 ≈ 4.25`; UC reaches `2.66`, with a majority rule `2.9`, Frieze and Suen (116) (1996) `3.003`, Achlioptas (1) (2000) `3.145`, the myopic barrier is `3.26` (8) (2000), and greedy analyses reach `3.42` (170) (2002) and `3.52` (134; 169) (2003) (trang 41–42). Pure literals reach `1.63` (45) (1993), tight by Mitzenmacher (218) (1997) (trang 42). For unsatisfiability certificates, Chvátal and Szemerédi (64) (1988) showed resolution proofs are exponentially long when `m/n > 2^k ln(2)`, the cause being sparseness, and Goerdt's spectral technique (124) certifies unsatisfiability in polynomial time with high probability when `m/n > n^{k/2−1+o(1)}` (trang 42–43).

**Threshold theory (trang 43–46).** For a monotone property with `µp(AX) = Σ_{s∈AX} p^{|s|}(1−p)^{e−|s|}`, a **sharp** threshold has `(p_{1−ǫ}(X) − p_{ǫ}(X))/p_{1/2}(X) → 0` and a **coarse** threshold a positive limit (trang 43–44). The sharp-threshold conjecture for `UNSAT Ck,n` "can be traced to a paper by Mitchell, Selman, and Levesque (217) (1992) where the 'easy-hard-easy' phenomenon is pointed out"; Cheeseman (60) (1991) blames long "backbones", and statistical mechanics supplied the spin-glass analogy (220; 213) (trang 44). The `k = 2` threshold is sharp with `r2 = 1`, by Chvátal and Reed (63) (1992) and independently de la Vega (96) and Goerdt (123) (trang 44). For `k = 3` the upper bound was pushed to "just over 4.5" — by Frieze and Suen (116) (1996), Kamath, Motwani, Palem and Spirakis (168) (1995), de la Vega (102) (1997), Dubois and Boufkhad (99) (1997), Kirousis, Kranakis and Krizanc (177) (1996), Dubois (98) (2001), Dubois, Boufkhad and Mandler (100) (2002) — against a lower bound of 3.52 (trang 44). Friedgut (115) (1999) proved sharp thresholds exist for random `(n,m,k)`-CNF, yet whether the threshold depends on `n` remains open (trang 45). Monasson (220; 219) (1999) linked threshold order to hardness; Bollobás et al. (37) (2001) fixed the scaling window `m = n + λn^{2/3}` for `k = 2`, and the link was disproved in (4) (2001) with 1-in-k SAT (trang 45). Creignou and Daudé (81) (2002), (78) (2004) showed minimal monotonic structures govern sharpness, which explains why q-Horn, SLUR and renameable Horn are "vulnerable" to cyclic clause structures: a random expression is q-Horn with probability tending to 1 if `m/n < O(1)/(k2^{−k})` and matched if `m/n < 0.64` (113; 79) (trang 45). The 2+p distribution (176) (1994) mixes widths 2 and 3; `pc ≈ 0.417` by experiment, with `0.4 < pc < 0.696` proved in (5) (2001) and `pc = 0.4` conjectured (trang 45–46).

**Stochastic local search (trang 46–47).** SLS applications to optimisation date to the 1950s (82; 105; 198); Lin-Kernighan for the Traveling Salesman problem (199) (1973) remains widely known, and two prominent general methods are Simulated Annealing (175) (1983) and Evolutionary Algorithms (106; 150; 258) (1966–1981) (trang 46). SLS for SAT was first presented in 1992 by Gu (133) and Selman et al. (262), after applications to Constraint Satisfaction (216) and MAX-SAT (142); "both Gu and Selman et al. were apparently unaware of the MAX-SAT work" (trang 46). **GSAT** is iterative best improvement with static restarts, flipping the variable that maximally reduces unsatisfied clauses; within a year came **HSAT** (120) with limited search memory, GSAT with Clause Weighting (260), and **GWSAT** (260), hybridising greedy search with a random walk that Papadimitriou (229) had shown solves satisfiable 2-CNF almost certainly in `O(n²)` steps (trang 46). **WalkSAT** (261) (1994), or WalkSAT/SKC, picks an unsatisfied clause and flips one of its variables; **WalkSAT/Tabu** (206) (1997) and **Novelty+** (153; 154) (1998) — extending McAllester et al.'s Novelty (206) — add memory, and adaptive noise (155) (2002) produced Adaptive Novelty+ (trang 46). Clause-weighting lines include the **Discrete Lagrangian Method** (263) (1998) and variants (293; 294), and Schuurmans et al.'s multiplicative weights (257) (2001), improved by Hutter et al. (157) (2002) into **SAPS** (trang 47). A survey to 2004 is Chapter 6 of Hoos and Stützle (152); later work includes **G2WSAT** (196) (2005) and **DDFW** (158) (2006), and Anbulagan et al. (15) (2005) report gains from resolution-based preprocessing (trang 47). SLS also feeds worst-case theory via Papadimitriou (229) (1991), Schöning (253) (1999) and Schuler et al. (256) (2001) (trang 47).

## Mốc thời gian & số liệu

| Year | Item | Page |
|---|---|---|
| 1979 / 1983 | Goldberg (125); Franco-Paull (112) | 37, 40 |
| 1986 / 1990 / 1992 | UC (58); GUC (59); SC (63) | 40–41 |
| 1988 / 1992 | Chvátal-Szemerédi (64); `r2 = 1` (63), (96), (123) | 42–44 |
| 1992 / 1994 / 1999 | easy-hard-easy (217); 2+p (176); Friedgut (115) | 44–45 |
| 2001 / 2004 | scaling window (37); `(2+p)` bounds (5); `rk` (6; 7) | 41, 45 |
| 1992 / 1994 / 1998 | GSAT (262); WalkSAT (261); Novelty+ (153; 154) | 46 |
| 2002 / 2005 / 2006 | SAPS (157), Adaptive Novelty+ (155); G2WSAT (196); DDFW (158) | 46–47 |

Numbers: `5.19` for `k = 3` (trang 40); `2^k ln(2)` and `2^k/k` (trang 41); `2.66`, `2.9`, `3.003`, `3.145` (trang 41); `3.26`, `3.42`, `3.52` (trang 41–42); `1.63` (trang 42); `r3 ≈ 4.25`, upper "just over 4.5" (trang 44); `pc ≈ 0.417`, `0.4 < pc < 0.696` (trang 45); `0.64` (trang 45).

## Ngoại lệ & cảnh báo

- `[KHÔNG RÕ: văn bản tr.41 viết "Achlioptas, Moore, and Perez" nhưng thư mục [7] là "D. Achlioptas and Y. Peres"; tên thứ ba không nhất quán]`.
- `[KHÔNG RÕ: "Limited Resolution (107) (1991)" (tr.38) nhưng [107] trong thư mục ghi 1986; con số năm trong thân bài có thể sai]`.
- Figure 1.1 (trang 39) survives only as scattered characters — `A`, `@`, `S` rows and a few labels — so the partition cannot be reconstructed beyond the line labels quoted above `[KHÔNG RÕ: hình 1.1 không đọc được từ lớp văn bản]`.
- `[KHÔNG RÕ: "Counting" region và "Iwama (160) (1989)" được mô tả là có mọi clause thành tautology với xác suất cao, tức kết quả bị chính tác giả đánh giá là gây hiểu nhầm; tr.38-39]`.
- The chapter's "currently" claims (e.g. best upper bound "just over 4.5") are as of writing, not a standing fact (trang 44).
- The SLS section is credited to Holger Hoos; its survey citation stops at 2004 (152) (trang 46–47).

## Nguồn gốc

Chapter 1, sections 1.21–1.23, pages 36–47; Section 1.23 credited to Holger Hoos (trang 46). Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 36]`–`## [trang 47]`.

## Chủ đề liên quan

- [Topic 03 — DPLL, resolution and solver refinement](03-dpll-resolution-and-solver-refinement.md) — where the analysed algorithms come from.
- [Topic 04 — Tractable classes and BDDs](04-tractable-classes-and-bdds.md) — the classes whose thresholds are computed here.
- [Topic 02 — History by period](02-history-by-period.md).
- [Facts and data](../facts_and_data.md) — all threshold numbers in one table.
