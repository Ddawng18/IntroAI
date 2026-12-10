---
name: run-sat-benchmark-experiment
description: Design and audit a SAT-solver benchmark comparison the way Jeroslow & Wang (1990) did — random non-Horn CNF from an XPGE-style generator, node counts plus CPU time, APEX/XCOR-style ratios, censored ("terminated without conclusion") runs kept as lower bounds, fixed-letter implication tests, a hard-region sweep and a pigeonhole family. Use when you must produce or reproduce a page-cited DPLH-vs-MIP comparison table without statistical or timing errors.
topics: [skill, quy trình, run-sat-benchmark-experiment]
source: Solving_Propositional_Satisfiability_Pro.pdf
last_processed: 2026-12-10
---

# run-sat-benchmark-experiment

## 1. Khi nào dùng / When to use

Use this skill to **build, run or audit a comparative SAT benchmark** designed like
Jeroslow & Wang's §4 and Appendix B: a list-processing SAT solver (DPLH/XCOR) against a
general MIP code (APEX IV), on randomly generated non-Horn clause sets, reported as
nodes and CPU seconds with a ratio column (pages 176–180, 181–186).

Do **not** use it to claim results on public suites: the paper reports that real-world
instances "have evidently not been collected" apart from Horn clauses from expert
systems (page 176).

## 2. Đầu vào & đầu ra / Inputs and outputs

**Input:** solver under test (the "XCOR" role); a baseline (the "APEX IV" role) able to
accept the standard representation (page 170); generator parameters — clauses $m$,
letters $n$, clause-length bounds $p_{\min}, p_{\max}$ (may be equal); optional
fixed-letter settings; optional balls/slots parameters.

**Output:** a table with exactly these columns — `problem size`, `satisfiable?`,
`nodes` (solver), `cpu [s]` (solver), `nodes` (baseline), `cpu [s]` (baseline),
`ratio` — and a per-instance verdict: SAT (with an incumbent), UNSAT, or *terminated
without conclusion*, which is a distinct outcome, not a failure to hide (page 177).

## 3. Quy trình / Procedure

1. **Fix the generator semantics** to match XPGE (page 176): clause size drawn
   **equiprobably** between $p_{\min}$ and $p_{\max}$; that many letters drawn
   **without replacement** (no clause repeats a letter); signs initially random, but a
   repeated occurrence of a letter gets the **opposite** sign of its previous occurrence.
2. **Non-Horn only.** Horn instances are excluded because the Dowling–Gallier
   propagation in CC is already very strong there; MIP-derived instances because the
   reduction would confound solver and reduction effects (page 176).
3. **Transform to the standard representation** for the baseline and **exclude the
   transformation time** from its CPU (page 177); disclose it if you do count it.
4. **Run both codes on the same instance**; set a node/time limit; on hitting it record
   the limit, the node reached, and the *terminated* mark (pages 177–178).
5. **Ratio** = baseline time / solver time; for censored rows print a lower bound `> r`.
6. **Implication test (optional):** fix letters *before* either code runs, with enough
   headroom that **at least three free letters per clause** remain; report the count as
   e.g. "61 to 1" (page 178).
7. **Hard-region sweep:** hold clauses and length fixed, vary the number of letters.
   Expect a SAT/UNSAT boundary (the paper's is between 30 and 29 letters at 100×3) and do
   **not** assume the ratio is monotone across it (page 179).
8. **One structured family:** balls and slots ($b$ balls, $b-1$ slots, always UNSAT),
   comparing heuristic branching with lowest-index branching (pages 185–186).
9. **Report the caveats with the table:** one run per instance, no seeds, no variance,
   time-shared hardware (pages 176–177).

## 4. Công thức & tham số / Formulas and parameters

$$r = \frac{T_{\text{baseline}}}{T_{\text{solver}}}, \qquad \text{censored: } r > \frac{T_{\text{limit}}}{T_{\text{solver}}}.$$

Size notation (page 177): `clauses × letters × clause length`, e.g. `100 × 50 × 3`.

Balls-and-slots encoding (page 185; garbled in the source, reconstruction justified in
the KB):

$$m_{\text{clauses}} = b + b\binom{s}{2} + s\binom{b}{2}.$$

Tree size of the sequential-branching variant (page 186):

$$N_2 = 1, \qquad N_b = (N_{b-1}+1)(b-1)-1 \;\; (b \ge 3), \qquad N_{10} = 725759.$$

Reference points to validate a harness against (pages 177–178, 185):

| Instance | Solver | Baseline | Ratio |
|---|---|---|---|
| 100×50×3 | 14 nodes / 0.109 s | 3 nodes / 0.689 s | 6.32 |
| 200×50×3 | 79 nodes / 0.586 s | 104 nodes / 21.029 s | 35.88 |
| 400×100×3 | 603 nodes / 7.083 s | terminated at node 748 / 406 s | > 57 |
| 600×100×4 | 114 nodes / 2.140 s | terminated at node 618 / 456 s | > 213 |
| b=7, s=6 | 1439 nodes / 3.293 s | 2055 nodes / 9.601 s | (two codes) |

## 5. Mã giả / Pseudocode

```
GENERATE(m, n, pmin, pmax):            # XPGE semantics, page 176
    last_sign = {}; S = []
    for i in 1..m:
        p = uniform_int(pmin, pmax)                 # equiprobable, not size-weighted
        c = []
        for L in sample_without_replacement(1..n, p):
            s = -last_sign[L] if L in last_sign else choice(+1, -1)
            last_sign[L] = s; c.append(s * L)
        S.append(c)
    return S

RUN_PAIR(S, solver, baseline, limit):
    (v_s, nodes_s, t_s) = timer(solver.solve, S)
    R = to_standard_representation(S)                # build outside the timer
    (v_b, nodes_b, t_b, hit) = timer(baseline.solve, R, limit)
    ratio = ("> " + str(floor(t_b / t_s))) if hit else round(t_b / t_s, 2)
    return row(m x n x p, v_s, nodes_s, t_s, nodes_b, t_b, ratio)

AUDIT(rows):
    - censored rows keep both the node reached and the CPU limit; never average them
    - recompute every ratio from the two CPU columns; flag rounding disagreements
    - every "Y" row must ship an incumbent that satisfies all clauses
```

## 6. Kiểm tra & xác minh / Verification

1. **Ratio arithmetic** — on the paper's tables every ratio agrees to two decimals:
   `0.689/0.109 = 6.32`, `21.029/0.586 = 35.89` vs printed 35.88,
   `406/7.083 = 57.3 > 57`.
2. **Incumbent check** — evaluate every SAT verdict against **all** clauses.
3. **UNSAT cross-check** — brute force on small instances; a second solver on large ones.
4. **Generator invariants** — assert no repeated letter in a clause, sign flips on repeat
   occurrences, clause sizes match the uniform draw, letters used $= n$ when $m\cdot p$
   is large enough.
5. **Storage sanity** — the setting-list (in-core) variant should beat out-of-core by
   "approximately 3 times or more", measured ratios 2.89×–9.51× (page 182).

## 7. Lỗi thường gặp / Common pitfalls

- **Averaging censored runs** — `> 57` is not 57 (page 177).
- **Counting SR transformation time** in the baseline (page 177).
- **A Horn-only or hand-picked test set** — flatters the list processor (page 176).
- **A different generator** — repeated letters or independent signs change the instance
  distribution and void comparability (page 176).
- **Reporting only a mean ratio** — the paper's ratios span 4.75× to `> 265` in one table
  (page 178).
- **Hiding terminated runs** — a baseline cut off after 406 s at node 748 has *not*
  decided the instance (page 177).
- **Interpolating across the hard region** — ratios jump 6.12 → 40.49 → down again
  (page 179).

## 8. Ngoại lệ & giới hạn / Exceptions and limits

- **One observation per instance**; no seeds, no repetitions, no variance, no confidence
  intervals (pages 176–177). `[KHÔNG RÕ: XPGE's RNG and seeds]`. If you add repetitions,
  say so — the paper does not.
- **Time-shared hardware**: CDC CYBER 180/855 System B, FORTRAN V, no bit mapping or
  maximum compilation (page 176). Only within-table ratios travel.
- **Censored data are lower bounds, never measurements.**
- **The baseline is a general MIP code**; DPLH "may have less order of magnitude
  improvement if compared to a BB code cleverly designed for satisfiability problems"
  (page 180) — do not generalise 8–10× to SAT-specific baselines.
- **Lost metadata**: Table 3 rows 1 and 7 (letter counts), Table 5 block labels, Table 8
  header — see `../../knowledge_base/facts_and_data.md` §3, §5, §8.

## 9. Ví dụ chạy tay / Worked example

Table 1, first row (page 177): 100×50×3, satisfiable.

1. `GENERATE(100, 50, 3, 3)` → 100 clauses of length 3 over 50 letters, no repeated
   letter per clause, alternating signs on repeats.
2. Solver: 14 nodes, 0.109 s, SAT with a model.
3. Standard representation: 100 constraints $\sum z(\pm P_j)\ge 1$; transform time excluded.
4. Baseline: 3 nodes, 0.689 s, SAT.
5. Ratio $0.689/0.109 = 6.32$ — matches.

Censored row: 400×100×3, UNSAT; solver 603 nodes / 7.083 s; baseline cut off after 406 s
at node 748 → ratio $406/7.083 = 57.3$, printed `> 57`, because the baseline's true time
is unknown and larger.

Hard family: with $b=7, s=6$ the encoding has $7 + 7\binom{6}{2} + 6\binom{7}{2} = 238$
clauses, matching Table 9. From $N_2=1$, $N_3=3$: $N_4 = 11$, $N_5 = 47$, $N_6 = 239$,
$N_7 = (239+1)\cdot 6 - 1 = 1439$ — exactly the printed `DPLH-SEQ` node count
(pages 185–186). Reproducing 1439 is a strong end-to-end check of your branching order.

## 10. Nguồn & trích dẫn / Sources and citations

- §4 opening, hardware, language: page 176. §4.1 XPGE/XCOR: pages 176–177. §4.2 APEX
  protocol: page 177. §4.3, Tables 1–2 and ratio column: pages 177–178. Table 3 and the
  implication protocol: page 178. Tables 4–5 and the boundary: pages 179–180. The 8–10×
  conclusion and its limits: page 180. Appendix B: pages 181–186.
- Raw text: `raw/pdf/jeroslow_wang_1990_sat.md`; all nine tables:
  [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md).

## 11. Chủ đề liên quan / Related topics and files

- [`../../knowledge_base/topics/05_experiments_results.md`](../../knowledge_base/topics/05_experiments_results.md) — narrative of the
  experiments.
- [`../../knowledge_base/topics/06_complexity_and_discussion.md`](../../knowledge_base/topics/06_complexity_and_discussion.md) — why no
  asymptotic claim accompanies these numbers.
- [`../implement-jw-branching-heuristic/SKILL.md`](../implement-jw-branching-heuristic/SKILL.md) — the rule being measured.
- [`../simplify-cnf-during-search/SKILL.md`](../simplify-cnf-during-search/SKILL.md) — the propagation behind the node counts.
