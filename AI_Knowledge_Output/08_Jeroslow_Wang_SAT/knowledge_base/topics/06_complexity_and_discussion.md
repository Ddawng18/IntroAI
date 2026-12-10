---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [độ phức tạp, linear time, NP-completeness, nhận xét, giới hạn, balls and slots]
last_processed: 2026-12-10
---

# Độ phức tạp & nhận xét / Complexity and discussion

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| Abstract + §1 (tuyên bố hiệu quả) | 167–168 | `## [trang 1]`–`## [trang 2]` |
| §2.3 (SR; Tseitin linear time) | 170–171 | `## [trang 4]`–`## [trang 5]` |
| §3.3 (linear time của CC/DG; Mon) | 173–174 | `## [trang 7]`–`## [trang 8]` |
| §3.4 (node recreation linear time) | 175 | `## [trang 9]` |
| §4 (NP-completeness [3,7,9]) | 176 | `## [trang 10]` |
| §4.3 (kết luận 8–10×; giới hạn so sánh) | 180 | `## [trang 14]` |
| Appendix B Exp. 1 và Exp. 4 | 181–182, 185–186 | `## [trang 15]`–`## [trang 16]`, `## [trang 19]`–`## [trang 20]` |

## Tóm tắt / Summary

The paper contains **no worst-case complexity theorem for DPLH**. What it establishes
is local: clausal chaining is implemented in **linear time** by Algorithm DG
(trang 173–174), monotone fixing is "also done in linear time, using the same data
structures" (trang 174), and node re-creation is "just a linear time list processing"
(trang 182). The global search is a complete tree search over an NP-complete problem
[3,7,9] (trang 176), so its worst case is exponential by construction; the contribution
is empirical, not asymptotic. The discussion is candid about scope: the advantage over
APEX IV comes largely from not carrying bases and vectors (trang 168), it may shrink
against a satisfiability-specific BB code (trang 180), and the balls-and-slots
experiment is read as a limitation of "unstructured, memoryless propositional logic"
rather than of the algorithm (trang 186).

## Nội dung chi tiết / Detailed content

**Local linear-time guarantees (trang 173–174).** DG keeps `clauselist(i)` (signed
letters of clause $i$), `letterlist(j)` (clauses where $P_j$ occurs, with signs),
$L(i)$ (current length; $L(i)=0$ → dropped) and `setting(j)` ($-1$/0/$1$). A unit clause
is popped, its letter assigned, and `letterlist(j)` walked: satisfied clauses dropped,
the opposite literal erased from survivors with $L$ decremented, and any clause whose
$L$ becomes 1 pushed. The argument is amortisation by occurrence count: "every cycle of
the algorithm shortens the list of clauses by at least a number of occurrences of some
letter which is proportional to the number of computation steps in the cycle. This is
true, since only those clauses in `letterlist(j)` are examined during the cycle"
(trang 174).

**What is *not* bounded.** The paper never states the cost of one heuristic evaluation,
of a Split, or of DPLH as a whole in terms of nodes and clause occurrences.
`[KHÔNG RÕ: no
complexity analysis of the §3.1 selection step (which must score every letter on both
polarities) and no formal statement that DPLH runs in time polynomial in
(nodes × input size)]`. The only growth law is empirical and specific to `DPLH-SEQ` on
balls and slots (trang 186).

**Completeness and its price (trang 170, 181).** DPLH is exhaustive: LOOP-II stops with
"the original problem is inconsistent" only when the current problem *is* the original
problem, i.e. when every branch is fathomed (trang 181). The cost is the tree size —
603 nodes at 400×100×3 (trang 177), and 725759 nodes predicted at $b = 10$ for balls and
slots (trang 186).

**Memory, not time, drives the design (trang 175, 182).** Core memory could not hold a
whole problem per node, so nodes are stored as setting lists and re-created by
simplification; Appendix B Experiment 1 measures the alternative and finds out-of-core
storing "approximately 3 times or more slower" (trang 182).

**Where the speed-up comes from (trang 168).** "Much of the time saving of our algorithm
DPLH, as compared to APEX IV, derives from the fact that DPLH is a list processor which
acts directly on relevant data, while APEX IV carries around data structures such as
bases and vectors, much of which turn out to be unnecessary to do just propositional
logic." The claim is immediately bounded: "when logic is compounded by additional
constraints, such as capacity restrictions, it seems very likely that relatively more of
a linear programming algorithm will be needed ... Further investigations are needed."

**Self-limitation of the comparison (trang 180).** APEX IV "is designed for general MIP
rather than for the special satisfiability problems. DPLH may have less order of
magnitude improvement if compared to a BB code cleverly designed for satisfiability
problems" — one applying unit resolution and monotone fixing before each linear
relaxation, or using stronger node-fathoming rules. The 8–10× figure is therefore
against a general-purpose baseline, by the authors' own statement.

**The balls-and-slots moral (trang 185–186).** With $b$ balls and $b-1$ slots the
instance is obviously unsatisfiable (pigeonhole), yet both codes blow up: 1439 and 2055
nodes at $b = 7$, and $N_b = (N_{b-1}+1)(b-1)-1$ predicts 725759 nodes at $b = 10$. The
explanation is representational: propositional codes "have no means of recognizing the
pattern"; had the fact that $b-1$ balls cannot go into $b-2$ slots been in "long term
memory", `DPLH-SEQ` would need only $2b-3$ nodes, and with an induction schema "proofs
... can be made of constant length" (trang 186). Hence the deficiency "reflects a
deficiency of unstructured, memoryless propositional logic to represent general forms of
human reasoning, rather than any inefficiency of the algorithm itself" (trang 186).

**Subroutine-first (trang 168).** DPL, DPLH and APEX IV's BB all contain cheap
subroutines which, "while limited in their ability to diagnose satisfiability, are rather
fast and frequently helpful" — Nevins' view [12]: size-increasing steps (branching,
reasoning by cases) are a "last resort". This is why CC and Mon precede the heuristic and
the heuristic precedes Split (trang 168, 174).

## Công thức & số liệu / Formulas & data

$$N_2 = 1, \quad N_b = (N_{b-1}+1)(b-1)-1, \quad N_8 = 10079,\ N_9 = 80639,\ N_{10} = 725759.$$

$$2b - 3 \ \text{nodes with the memorised pattern} \quad\Longrightarrow\quad \frac{725759}{17} \approx 4.3\times10^{4}.$$

$$b + b\binom{s}{2} + s\binom{b}{2}\ \text{clauses} \quad (372 \text{ at } b{=}8, s{=}7).$$

Storage penalty (trang 182): out-of-core / in-core $\approx 3\times$ or more, the ten
Table 6 ratios spanning 2.89×–9.51×.

## Ngoại lệ & cảnh báo / Exceptions and caveats

- **No asymptotic claim exists, so none can be quoted.** The linear-time results cover
  only CC and Mon (trang 174); any "DPLH is $O(\cdot)$" statement is an extrapolation.
- **The linear-time argument is a sketch** — an amortisation intuition without a formal
  charging argument (trang 174) — and Mon's linear-time implementation is explicitly
  omitted: "We leave details to the reader" (trang 174).
- **Time-sharing hardware.** All CPU times come from a CDC CYBER 180/855 System B, with
  no repeats, no variance, no calibration (trang 176–177).
- **The 8–10× headline is an average over the studied sizes**, not a worst case, and the
  authors discount it against a SAT-specific BB code (trang 180).
- **The balls-and-slots reading is a belief**, stated as "we believe" (trang 186), not a
  proved separation between logic and algorithm.
- **Node counts are not work counts.** `[KHÔNG RÕ: the paper never separates heuristic-phase
  cost from splitting cost, and node/time inversions occur (Table 7: 29 nodes / 0.15 s
  versus 30 nodes / 0.17 s, trang 183)]`.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`: claims (trang 167–168), SR and Tseitin (trang 170),
linear-time CC/Mon (trang 173–174), node storage (trang 175), NP-completeness framing
(trang 176), comparative conclusion (trang 180), out-of-core experiment (trang 181–182),
balls and slots with remarks (trang 185–186).

## Chủ đề liên quan / Related topics

- [02_dpl_algorithm.md](02_dpl_algorithm.md) — the subroutines whose implementations are
  analysed here.
- [05_experiments_results.md](05_experiments_results.md) — the measurements behind every
  claim quoted above.
- [../faq.md](../faq.md) — "is DPLH polynomial?" and similar.
- [../facts_and_data.md](../facts_and_data.md) §10 — recomputed checks.
