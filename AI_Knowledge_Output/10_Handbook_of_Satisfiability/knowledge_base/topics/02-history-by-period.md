---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [lịch sử SAT theo thời kỳ, timeline, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, Figure 1.2]
last_processed: 2026-12-10
---

# Topic 02 — A History of Satisfiability by Period (Lịch sử SAT theo thời kỳ)

## Bản đồ tiết mục (Section map)

The chapter is ordered by subject, so this topic re-slices sections 1.2–1.27 onto the decade axis that the chapter itself uses in **Figure 1.2** (trang 57–58): −500, 1700, 1800, 1850, 1880, 1900, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2006.

| Period | Sections supplying the material | Pages |
|---|---|---|
| −500 → 1880 | 1.2 ancients; 1.3 medieval; 1.4 renaissance; 1.5 first logic machine | 10–14 |
| 1880 → 1930 | 1.6 Boolean algebra; 1.7 Frege; 1.8 Russell and Whitehead | 14–17 |
| 1930 → 1940 | 1.9 Gödel; 1.10 effective process; 1.11 Herbrand; 1.12 model theory; 1.13 completeness | 17–21 |
| 1940 → 1950 | 1.14 Shannon's master's thesis | 22 |
| 1950 → 1970 | 1.14 consensus/minimisation; 1.15 Resolution | 22–24 |
| 1970 → 1980 | 1.15 Tseitin extension; 1.16 Cook 1971 and resolution complexity | 24–26 |
| 1980 → 1990 | 1.16 lower bounds; 1.17 first refinements; 1.18 upper bounds; 1.19 easy classes; 1.20 BDDs | 25–36 |
| 1990 → 2000 | 1.17 heuristics and clause learning; 1.19 SLUR/q-Horn; 1.21–1.22 probabilities and thresholds; 1.23 SLS | 27–47 |
| 2000 → 2006 | 1.17 VSIDS and watched literals; 1.22 thresholds closed; 1.23 new SLS; 1.24–1.27 MAX-SAT, SDP, pseudo-Boolean, QBF | 28–56 |

## Tóm tắt

The chapter's verdict on the modern era: most current interest "is due to refinements to the basic DPLL framework that have resulted in speed-ups of many orders of magnitude that have turned many problems that were considered intractable in the 1980s into trivially solved problems now" (trang 27) — namely better variable-choice heuristics, early pruning, and a DAG-like instead of tree-like search space (trang 27).

Two cautions. Figure 1.2 marks *activity*, not first publication: its caption says the intention "is to provide some perspective on the level of activity in a particular area during a particular period" (trang 57). The figure also shows a "Survey Propagation" node that the text never discusses (trang 58).

## Nội dung chi tiết

**1950s–1970s — automated deduction and DPLL.** Gilmore (121) (1960) "served as a stimulus for others"; Prawitz (235) (1960) used modified semantic tableaux; the "Logic Theory Machine" (225) (1957) added a search heuristic; the Geometry machine (119) (1959) exploited symmetry (trang 23). Davis and Putnam's 1958 unpublished manuscript for the NSA (90) per Davis (88) "cited all the essentials of modern DPLL variants" — the one-literal (unit-clause) rule, the affirmative-negative (pure-literal) rule, the rule for eliminating atomic formulas (ground resolution), and splitting, "called in the manuscript 'the rule of case analysis'" (trang 23–24). The published version is (91) (1960); DPP eliminated variables by ground resolution (trang 24), and because that "used too much RAM, which was quite limited in those days", Logemann and Loveland substituted splitting to give DPLL (89) (1962) (trang 24). Robinson lifted resolution to Skolem form (243; 244) (1963, 1965), "a landmark result in mechanically proving first-order logic sentences" (trang 24). Tseitin's extension rule (278) (1968) appends `z ⇔ f(a,b,...)` with fresh `z`, giving polynomial-size refutations for the pigeonhole formulas and a linear-time CNF translation (trang 24–25). Cook's 1971 theorem (68) showed decidable problems could still be effectively unsolvable, turning the field toward complexity (trang 25).

**1980s — proof complexity and first worst-case bounds.** Galil (117) (1977) gave a truly exponential lower bound for regular resolution on bounded-degree expander graphs; Haken (135) (1985) proved `2^Ω(n)` lower bounds for the pigeonhole clauses `PHCn`; Urquhart (282) (1987) adapted the argument; Chvátal and Szemerédi (64) (1988) did the same for random clause sets; Ben-Sasson and Wigderson (34) later unified these through width (trang 26–27). Algorithmically: the first non-trivial `k`-SAT bound `O(α_n^k·|φ|)` from (221; 222), with `α3 ≥ 1.681`, `α4 ≥ 1.8393`, `α5 ≥ 1.9276` (trang 29); 2-SAT (103) (1976), linear-time 2-SAT (23) (1979), renameable Horn (195) (1978), (22) (1980), matched (275) (1984) (trang 31–34). Goldberg (125) (1979) was still called definitive "even 10 years afterward" (trang 37); Franco and Paull (112) (1983) introduced the constant width distribution and showed random `(n,m,k)`-CNF unsatisfiable with high probability when `m/n > −ln(2)/ln(1−2^{−k})`, i.e. `5.19` at `k = 3` (trang 40). BDDs were introduced (193) (1959), publicized (43) (1976), (10) (1978), and made useful by reduced ordered BDDs (48; 49) (1986, 1992) (trang 35–36).

**1990s — the densest decade.** *Heuristics:* shortest-clause rule (59; 63) (1990), Jeroslow-Wang weights `w = Σ 2^{−|C|}` (163) (1990), Böhm (54) (1992), Freeman (114) (1995), Stålmarck's breadth-first lookahead in **Prover** (267) (1992), GRASP's DLIS and non-chronological backtracking (204) (1996), clause learning turning tree-like into DAG-like search (trang 28–29). *Easy classes:* extended Horn (57) (1991) on Chandrasekaran's theorem (56) (1984), CC-balanced (67) (1994), SLUR (252) (1995), q-Horn (39; 42) (1990) with the satisfiability index (40) (1994), nested satisfiability (185) (1990) after Lichtenstein (197) (1982) (trang 31–34). *Probabilities and thresholds:* unit propagation (109) (1993), probe-order backtracking (238) (1997), Chvátal-Reed SC (63) (1992) (trang 40–41); "easy-hard-easy" named by Mitchell, Selman and Levesque (217) (1992), backbones by Cheeseman (60) (1991), spin-glass analogy (220; 213) (trang 44). *SLS:* Gu (133) and Selman et al. (262) in 1992 (GSAT), HSAT (120) and GWSAT (260) (1993), WalkSAT (261) (1994), WalkSAT/Tabu (206) (1997), Novelty+ (153; 154) (1998), Discrete Lagrangian Method (263) (1998) (trang 46–47).

**2000s to 2006 — engineering dominance, closed thresholds.** Chaff's VSIDS (223) and watched literals become default, and "most recent DPLL based SAT solvers use variations of the VSIDS branching heuristic" (trang 28–29); linear autarkies (284) (2000) extend the pure-literal rule (trang 28); greedy analyses reach `m/n < 3.42` (170) (2002) and `3.52` (134; 169) (2003) (trang 41–42); Achlioptas–Moore–Peres (6; 7) (2002, 2004) show `rk = 2k ln(2) − O(k)` (trang 41); `0.4 < pc < 0.696` for the 2+p distribution (5) (2001) (trang 45). New SLS work includes SAPS (157) (2002), Adaptive Novelty+ (155) (2002), G2WSAT (196) (2005) and DDFW (158) (2006) (trang 46–47); optimization and extensions add MAX-2-SAT `O(m2^{m/5})` (128) (2003), SDP ratios 0.87856 (122), 0.931 (104) and 0.7846 (21) (trang 48–50), and PBS (14) (2002) → PBS4 (12) (2005), Galena (55) (2003), Pueblo (265) (2006) (trang 54). The cut-off is 2006, the right edge of Figure 1.2 (trang 57).

## Mốc thời gian & số liệu

| Year | Milestone | Page |
|---|---|---|
| 1940 | Shannon (264) | 22 |
| 1957 / 1958 | Logic Theory Machine (225); Davis-Putnam NSA manuscript (90) | 23 |
| 1960 / 1962 | Gilmore (121), Prawitz (235), (91); DPLL (89) | 23–24 |
| 1968 / 1971 | Tseitin (278); Cook (68) | 24–26 |
| 1979 / 1983 | Goldberg (125); Franco-Paull (112) | 37, 40 |
| 1985 / 1986 | Haken (135); majority rule (58); Bryant ROBDD (48) | 26–28, 36 |
| 1990 / 1992 | shortest-clause (59; 63); GSAT (262); Prover (267) | 28, 46 |
| 1996 / 1999 | GRASP (204); Friedgut (115); Schöning (253) | 29, 30, 45 |
| 2001 / 2004 | Chaff (223); Achlioptas-Peres (7) | 28, 41 |
| 2006 | PBS4 (12), Pueblo (265), DDFW (158); chapter cut-off | 47, 54, 57 |

## Ngoại lệ & cảnh báo

- **Figure 1.2 cannot be read as a label→decade mapping.** Pages 57–58 print node labels as a flat stream without coordinates `[KHÔNG RÕ: vị trí nhãn trên trục thời gian Hình 1.2 (tr.57–58) không xác định được từ lớp văn bản]`; the period table above is therefore built from section content and running-text dates, not node positions.
- Figure 1.2 shows "Survey propagation" although "the text does not mention it"; that chapter is outside this 80-page excerpt (trang 58).
- Two text/bibliography mismatches carry over: "Limited Resolution (107) (1991)" (trang 38) versus [107] dated 1986, and "Achlioptas, Moore, and Perez (6; 7)" (trang 41) versus [7] "D. Achlioptas and Y. Peres".
- Single sections span decades (Section 1.17 runs 1986–2003); nothing after 2006 is dated anywhere in the excerpt (trang 57–58).

## Nguồn gốc

Chapter 1, sections 1.2–1.27 (trang 10–56) plus Figure 1.2 (trang 57–58). Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 10]`–`## [trang 58]`.

## Chủ đề liên quan

- [Topic 01 — Concept and logic roots](01-concept-and-logic-roots.md) — the full pre-1950 narrative.
- [Topic 03 — DPLL, resolution and solver refinement](03-dpll-resolution-and-solver-refinement.md).
- [Facts and data](../facts_and_data.md) — exhaustive dated table with authors and venues.
