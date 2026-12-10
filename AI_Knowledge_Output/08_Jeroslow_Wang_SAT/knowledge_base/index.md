---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [index, mục lục, định tuyến tra cứu, ánh xạ trang]
last_processed: 2026-12-10
---

# Index — tra cứu nhanh / Quick lookup

Two ways in: **by question** (what you want to do) and **by page** (what the source
says where). Every entry is a link plus the page anchor.

## 1. Theo câu hỏi / By question

| Question | Answer lives in |
|---|---|
| What exactly does the paper solve? | [01 §Tóm tắt](topics/01_sat_problem_and_notation.md) (trang 167) |
| What is a clause "length" and why does it matter? | [01](topics/01_sat_problem_and_notation.md) (trang 172), [03](topics/03_jeroslow_wang_heuristic.md) |
| What are CC, Mon and Split, step by step? | [02](topics/02_dpl_algorithm.md) (trang 169–170) |
| How is a clause turned into a linear constraint (SR)? | [01](topics/01_sat_problem_and_notation.md) (trang 170–171) |
| What is the exact branching heuristic formula, and how are ties broken? | [03 §Công thức](topics/03_jeroslow_wang_heuristic.md) (trang 172) — least index |
| Why does small weight imply satisfiable? | [03](topics/03_jeroslow_wang_heuristic.md) (trang 172) |
| What is the alternative heuristic, and is it better? | [03](topics/03_jeroslow_wang_heuristic.md) (trang 182), [05](topics/05_experiments_results.md) |
| How does DPLH avoid the linear relaxation, and what are "active" / "current" problems? | [04](topics/04_dplh_search_and_control.md) (trang 172, 174–175) |
| What is the full control pseudocode? | [04 §Công thức](topics/04_dplh_search_and_control.md) (trang 181) |
| How are search-tree nodes stored in memory? | [04](topics/04_dplh_search_and_control.md) (trang 175) |
| Which subroutines are linear time? | [06](topics/06_complexity_and_discussion.md) (trang 173–174) |
| How much faster is DPLH than APEX IV? | [05](topics/05_experiments_results.md) (trang 180), [facts §11](facts_and_data.md) |
| Every number in every table | [facts_and_data.md](facts_and_data.md) |
| What did APEX IV fail to solve, and what was the hardest family? | [05](topics/05_experiments_results.md) (trang 177–178, 185–186) |
| Why random non-Horn instances? How does out-of-core compare? | [05](topics/05_experiments_results.md) (trang 176, 181–182) |
| Is DPLH polynomial? | [06](topics/06_complexity_and_discussion.md) — no; [faq](faq.md) |
| What are the paper's own caveats? | [06](topics/06_complexity_and_discussion.md) (trang 168, 180, 186) |
| A term I do not know | [glossary.md](glossary.md) |
| What is unreadable in the source? | [_analysis_notes.md](_analysis_notes.md) §4 |
| How do I implement this? | [../skill_set/README.md](../skill_set/README.md) |

## 2. Theo trang / By journal page

| Page | Content | Files |
|---|---|---|
| 167 | Title, abstract, §1 opening; DPLH faster than APEX IV; "order of magnitude" | [01](topics/01_sat_problem_and_notation.md), [06](topics/06_complexity_and_discussion.md) |
| 168 | Heuristic roles; Loveland splitting beats resolution; APEX failures (90 s vs ⅓ s; 7 min vs 2 s); Nevin's subroutine-first view; paper outline | [01](topics/01_sat_problem_and_notation.md), [02](topics/02_dpl_algorithm.md), [06](topics/06_complexity_and_discussion.md) |
| 169 | §2.1 terminology (letter, literal, c.n.f., clause, unit clause, monotone); DPL/SR/DPLH; §2.2 DPL intro; CC | [01](topics/01_sat_problem_and_notation.md), [02](topics/02_dpl_algorithm.md) |
| 170 | CC continued; Monotone; Split; DPL as framework; §2.3 SR | [02](topics/02_dpl_algorithm.md), [01](topics/01_sat_problem_and_notation.md) |
| 171 | SR example; §3 incumbent finding; `DPL = BB + Mon − incumbent`; P1/P2 example | [01](topics/01_sat_problem_and_notation.md), [02](topics/02_dpl_algorithm.md) |
| 172 | §3.1 weight $W(S)$, sets $S_j^i$, max rule, tie-break; §3.2 counting motivation; $W(S)<1$ | [03](topics/03_jeroslow_wang_heuristic.md) |
| 173 | §3.2 worked example (8 valuations, 3/8); credit to [1]; §3.3 data structures | [03](topics/03_jeroslow_wang_heuristic.md), [04](topics/04_dplh_search_and_control.md) |
| 174 | Algorithm DG and its linear-time argument; Mon linear time; §3.4 DPLH and the iterative heuristic phase | [04](topics/04_dplh_search_and_control.md), [06](topics/06_complexity_and_discussion.md) |
| 175 | Active/current problem; backjump; opposite direction; setting-list storage; node fields; Fig. 1 | [04](topics/04_dplh_search_and_control.md) |
| 176 | §4 why non-Horn; CYBER 180/855 System B; FORTRAN V; §4.1 XPGE/XCOR | [05](topics/05_experiments_results.md) |
| 177 | §4.2 APEX; §4.3 notation; Table 1 | [05](topics/05_experiments_results.md), [facts §1](facts_and_data.md) |
| 178 | Table 2; implications tests; Table 3 | [05](topics/05_experiments_results.md), [facts §2–§3](facts_and_data.md) |
| 179 | Table 4, hard-region search | [05](topics/05_experiments_results.md), [facts §4](facts_and_data.md) |
| 180 | Table 5; boundary of consistency; 8–10× conclusion; limits of the comparison | [05](topics/05_experiments_results.md), [06](topics/06_complexity_and_discussion.md), [facts §5](facts_and_data.md) |
| 180–181 | Appendix A: LOOP-I/II/III | [04](topics/04_dplh_search_and_control.md) |
| 181–182 | Appendix B Exp. 1: out-of-core `XTT3`; Table 6 | [05](topics/05_experiments_results.md), [facts §6](facts_and_data.md) |
| 182 | Exp. 2: alternative heuristic $m_j$ | [03](topics/03_jeroslow_wang_heuristic.md) |
| 183 | Table 7, two heuristics; Exp. 3 non-standard representation (steps 1–5) | [05](topics/05_experiments_results.md), [facts §7](facts_and_data.md) |
| 184 | Exp. 3 example and constraints (1)–(7); Table 8 | [facts §8](facts_and_data.md) |
| 185 | Exp. 3 verdict; Exp. 4 balls and slots; Table 9 | [05](topics/05_experiments_results.md), [facts §9](facts_and_data.md) |
| 186 | DPLH-SEQ ordering; recursion $N_b$; extrapolation; pattern-recognition remarks; references [1]–[5] | [06](topics/06_complexity_and_discussion.md), [facts §9](facts_and_data.md) |
| 187 | References [6]–[13] | [facts §12](facts_and_data.md) |

## 3. Theo khái niệm / By concept

| Concept | Primary | Secondary |
|---|---|---|
| c.n.f., clause, literal, unit clause | [01](topics/01_sat_problem_and_notation.md) | [glossary](glossary.md) |
| Standard representation (SR) | [01](topics/01_sat_problem_and_notation.md) | [02](topics/02_dpl_algorithm.md) |
| Clausal chaining / unit resolution (CC, `DG`) | [02](topics/02_dpl_algorithm.md) | [04](topics/04_dplh_search_and_control.md) |
| Monotone variable fixing, Splitting | [02](topics/02_dpl_algorithm.md) | [04](topics/04_dplh_search_and_control.md) |
| Weight $W(S)$ / $w(S_j^i)$ | [03](topics/03_jeroslow_wang_heuristic.md) | [facts](facts_and_data.md) |
| Incumbent finding, backjumping, all-in-core storage | [04](topics/04_dplh_search_and_control.md) | [glossary](glossary.md) |
| Benchmarks and ratios | [05](topics/05_experiments_results.md) | [facts](facts_and_data.md) |
| NP-completeness framing, balls and slots | [06](topics/06_complexity_and_discussion.md) | [05](topics/05_experiments_results.md) |

## 4. Ngoài KB này / Outside this KB

The paper's references [1]–[13] (trang 186–187) are cited, not summarised. In
particular [1] (Blair and Jeroslow, unpublished notes) is the acknowledged origin of
the weight concept (trang 173) but is not part of this source, so nothing in this KB
reports its contents. `[KHÔNG RÕ: contents of [1], [2], [8], [10], [11] beyond what
this paper quotes]`.
