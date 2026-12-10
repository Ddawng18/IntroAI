---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [thực nghiệm, kết quả so sánh, bảng số liệu, APEX IV, benchmark]
last_processed: 2026-12-10
---

# Thực nghiệm & kết quả so sánh / Experiments and comparative results

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| §4 Experiments and results | 176 | `## [trang 10]` |
| §4.1 XPGE / XCOR | 176–177 | `## [trang 10]`–`## [trang 11]` |
| §4.2 APEX IV | 177 | `## [trang 11]` |
| §4.3 Tables 1–3 | 177–178 | `## [trang 11]`–`## [trang 12]` |
| Table 4 (hard region) | 179–180 | `## [trang 13]`–`## [trang 14]` |
| Table 5; kết luận 8–10× | 180 | `## [trang 14]` |
| Appendix B, Tables 6–9 | 181–186 | `## [trang 15]`–`## [trang 20]` |

## Tóm tắt / Summary

All measurements were made on a **CDC CYBER 180/855 System B** in **FORTRAN V**,
without bit mapping or maximum compilation, comparing `XCOR` (DPLH) against **APEX IV**,
a commercial general mixed-integer programming code (trang 167, 176). Headline: "on
problems of the size we studied, DPLH is typically about 8 to 10 times faster than
APEX IV. The harder the problem is, the more efficient DPLH is relative to the general
MIP code" (trang 180). The sharpest evidence is APEX IV failing to conclude on
*satisfiable* instances: 400×50×4 cut off at 91.971 s and 600×100×4 at 456 s, versus
0.347 s and 2.140 s for DPLH (trang 178).

## Nội dung chi tiết / Detailed content

**Test-set construction (trang 176).** `XPGE` takes "the number of clauses, number of
letters and a lower and upper bound on clause size (which may be set equal)". Clause
size is drawn equiprobably between the bounds; that many letters are drawn **without
replacement**; signs are initially random "but subsequent occurrences of a letter have
sign opposite the previous one". So no clause repeats a letter, and repeat occurrences
alternate sign. `XCOR` is the DPLH control program, whose output includes the verdict,
an incumbent if satisfiable, and a tree trace (trang 176–177).

**Why random non-Horn (trang 176).** Real-world instances "have evidently not been
collected" apart from Horn clauses in expert systems; Horn instances were rejected
because the Dowling–Gallier propagation in CC is already very strong there, and
MIP-derived instances because the reduction would "compound the effects of the
reductions with the algorithm DPLH". Every reported instance is a random non-Horn c.n.f.

**Protocol (trang 177).** APEX IV receives the standard representation, and "the time
for the transformation is not counted as APEX time" — APEX figures are lower bounds on
the true MIP cost. `APEX/XCOR` is APEX CPU over XCOR CPU; a cut-off run yields only `> r`.

**Tables 1–2, satisfiability tests (trang 177–178).**

| Problem size | Sat? | DPLH nodes | XCOR [s] | APEX nodes | APEX [s] | APEX/XCOR |
|---|---|---|---|---|---|---|
| 100×50×3 | Y | 14 | 0.109 | 3 | 0.689 | 6.32 |
| 200×50×3 | N | 79 | 0.586 | 104 | 21.029 | 35.88 |
| 450×50×3 | N | 33 | 0.515 | 35 | 19.11 | 37.10 |
| 100×100×3 | Y | 1 | 0.065 | 1 | 0.738 | 11.35 |
| 200×100×3 | Y | 20 | 0.222 | 10 | 2.287 | 10.30 |
| 400×100×3 | N | 603 | 7.083 | terminated, node 748 | 406 | > 57 |
| 600×100×3 | N | 219 | 5.020 | terminated, node 940 | 940 | > 187 |
| 100×50×4 | Y | 11 | 0.109 | 1 | 0.676 | 6.20 |
| 200×50×4 | Y | 18 | 0.197 | 13 | 3.203 | 16.25 |
| 400×50×4 | Y | 20 | 0.347 | terminated, node 201 | 91.971 | > 265 |
| 100×100×4 | Y | 4 | 0.090 | 1 | 0.758 | 8.42 |
| 200×100×4 | Y | 22 | 0.256 | 1 | 1.216 | 4.75 |
| 400×100×4 | Y | 46 | 0.576 | 29 | 14.604 | 25.35 |
| 600×100×4 | Y | 114 | 2.140 | terminated, node 618 | 456 | > 213 |

**Table 3, implications (trang 178).** Fixed letters are imposed before either code
runs; "61 to 1" means 61 letters fixed positive, and fixes are limited so that "at
least three free letters per clause" remain. All nine instances are satisfiable; DPLH
takes 1 node except 8, 12, 14, 15, 16, and APEX 1 node throughout; DPLH times
0.171–0.391 s versus APEX 2.207–3.881 s, ratios 9.68–14.55. Implications testing "is
easier than satisfiability testing, and ... can be done with excellent response time"
(trang 178).

**Table 4, hard region (trang 179).** 22 instances of 100 clauses × length 3 with 5–100
letters. DPLH nodes stay between 1 and 33; APEX peaks at 43 nodes / 3.685 s on
100×35×3, the worst ratio (40.49). The SAT/UNSAT boundary lies between 30 and
29 letters, and the ratio is **not monotone** across it.

**Table 5, fixed letters (trang 180).** With 0–50 letters fixed and one free letter per
clause, DPLH collapses to 1 node and 0.057–0.093 s almost everywhere (largest:
27 nodes / 0.163 s). The Lowe-style "boundary of consistency" maximum-run-time
phenomenon "did not occur with DPLH or, when it did, it was much less pronounced".

**Appendix B (trang 181–186).** Table 6: out-of-core storing (`XTT3`) is
"approximately 3 times or more slower" than in-core (`XCOR`), e.g. 200×50×3 5.573 vs
0.586 s. Table 7: the $m_j$ variant is "comparable ... but
generally somewhat slower" (100×30×3: 41 nodes / 0.212 s vs 18 / 0.119 s). Table 8: the
tighter non-standard representation sometimes cuts nodes (100×27×3, k=4: 16 vs 29) but
"the total CPU time is usually longer". Table 9, balls and slots: `DPLH-SEQ` beats
`DPLH` — 1439 nodes / 3.293 s versus 2055 / 9.601 s at $b=7$ — "the hardest problem we
have met" (trang 186).

## Công thức & số liệu / Formulas & data

$$r = \frac{T_{\text{APEX}}}{T_{\text{XCOR}}} \quad (\text{censored rows: } r > T_{\text{limit}}/T_{\text{XCOR}}).$$

$$N_2 = 1, \qquad N_b = (N_{b-1}+1)(b-1)-1 \;\;(b \ge 3); \qquad N_8 = 10079,\ N_9 = 80639,\ N_{10} = 725759.$$

## Ngoại lệ & cảnh báo / Exceptions and caveats

- **One run per instance.** No seeds, no repetitions, no variance, no confidence
  intervals (trang 176–177). `[KHÔNG RÕ: XPGE's RNG and seeds; only its parameters and
  sign rule are printed]`.
- **"Terminated without conclusion" rows are censored** — `> 57`, `> 265` are lower
  bounds, never measurements, and must not be averaged (trang 177–178).
- **APEX timing excludes the SR transformation** (trang 177), so DPLH's advantage is if
  anything understated.
- **The authors bound their own claim**: DPLH "may have less order of magnitude
  improvement if compared to a BB code cleverly designed for satisfiability problems",
  one with unit resolution, monotone fixing and stronger fathoming (trang 180).
- **The instances are random and non-Horn**; nothing transfers automatically to
  structured benchmarks (trang 176).
- **Lost metadata**: Table 3 rows 1 and 7 lost their letter counts, Table 5 lost block
  labels, Table 8's header is jumbled — see
  [../facts_and_data.md](../facts_and_data.md) §3, §5, §8. The promised "trivial problem
  which our algorithm did not solve" (trang 168–169) is in Appendix B, most plausibly
  balls and slots (trang 185–186). `[KHÔNG RÕ: never explicitly labelled]`.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`: §4–4.3 and Tables 1–3 (trang 176–178), Table 4
(trang 179), Table 5 and the 8–10× conclusion (trang 180), Appendix B Experiments 1–4
and Tables 6–9 (trang 181–186). Full transcriptions:
[../facts_and_data.md](../facts_and_data.md).

## Chủ đề liên quan / Related topics

- [03_jeroslow_wang_heuristic.md](03_jeroslow_wang_heuristic.md) — the two rules Table 7 compares.
- [04_dplh_search_and_control.md](04_dplh_search_and_control.md) — the control structure behind the node counts.
- [06_complexity_and_discussion.md](06_complexity_and_discussion.md) — what the data cannot support.
- [../../skill_set/run-sat-benchmark-experiment/SKILL.md](../../skill_set/run-sat-benchmark-experiment/SKILL.md).
