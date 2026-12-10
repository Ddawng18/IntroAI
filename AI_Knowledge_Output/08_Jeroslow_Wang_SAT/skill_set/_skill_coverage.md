---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [skill coverage, ma trận phủ, đối chiếu nguồn]
last_processed: 2026-12-10
---

# Skill coverage / Ma trận phủ

Which part of the paper each skill operationalises, and which parts are deliberately
left un-covered.

## 1. Phủ theo mục / Coverage by paper section

| Paper section | Pages | `implement-jw-branching-heuristic` | `run-sat-benchmark-experiment` | `simplify-cnf-during-search` |
|---|---|---|---|---|
| Abstract, §1 | 167–169 | heuristic roles | non-Horn test-set rationale | subroutine-first principle |
| §2.1 Terminology | 169 | clause length $p$ | — | unit clause vs literal |
| §2.2 CC / Monotone | 169–170 | — (consumes the simplified set) | — | **core** |
| §2.2 Split | 170 | **core** (which letter, which polarity) | — | state restoration |
| §2.3 SR | 170–171 | — | baseline input format | — |
| §3 incumbent finding | 171–172 | iterative use | — | interplay with Mon |
| §3.1 selection rule | 172 | **core** | — | — |
| §3.2 motivation, $W(S)<1$ | 172–173 | **core** (certificate) | sanity check | — |
| §3.3 `DG`, `clauselist`/`letterlist` | 173–174 | — | — | **core** |
| §3.4 DPLH loop; node storage | 174–176 | iterative phase | — | when to call; restore |
| §4–4.3 XPGE / APEX / Tables 1–3 | 176–178 | — | **core** | — |
| Tables 4–5 hard region | 179–180 | — | **core** | — |
| Appendix A control | 180–181 | — | — | call order |
| App. B Exp. 1 (out-of-core) | 181–182 | — | measurement design | node re-creation |
| App. B Exp. 2 (alternative rule) | 182–183 | **core** (variant) | head-to-head protocol | — |
| App. B Exp. 3 (non-standard IP) | 183–185 | — | representation comparison | — |
| App. B Exp. 4 (balls & slots) | 185–186 | — | **core** (family + recursion) | — |
| Discussion / limits | 168, 180, 186 | caveats | caveats | caveats |

## 2. Phủ theo đầu ra / Coverage by deliverable

| Deliverable the user may want | Skill | Section to run |
|---|---|---|
| a `score()` / `pick_branch()` function | implement-jw-branching-heuristic | §4, §5 |
| a unit of the alternative $m_j$ rule | implement-jw-branching-heuristic | §4 (variant) |
| a SAT certificate shortcut | implement-jw-branching-heuristic | §6 |
| a random-CNF generator matching XPGE | run-sat-benchmark-experiment | §3 (step 1–2), §5 |
| a results table with ratio and censoring marks | run-sat-benchmark-experiment | §4, §5 |
| a hard instance family with known growth | run-sat-benchmark-experiment | §9 |
| a propagation routine with restoration | simplify-cnf-during-search | §5 |
| a monotone-fixing routine | simplify-cnf-during-search | §3, §5 |
| a node-recreation routine | simplify-cnf-during-search | §8, §5 |

## 3. Không phủ / Deliberately not covered

| Topic | Why not covered |
|---|---|
| CDCL, watched literals, clause learning, VSIDS | Not in this paper (1990, pre-CDCL); adding them would be invention |
| Modern JW scoring variants (e.g. two-sided decay, JW-OS) | Not in this paper |
| Non-standard IP representation in full | Experiment 3 only; steps are sketched and its worked example is partly garbled in the source (trang 183–184) |
| Parallelism, GPU, portfolio solvers | Not in this paper |
| Proof logging / DRAT | Not in this paper |
| Phase-transition theory beyond the paper's own boundary observations | The paper reports a satisfiable/unsatisfiable boundary at 100 clauses, length 3, between 30 and 29 letters (trang 179) but offers no theory |

## 4. Kiểm tra tính đầy đủ / Completeness checks

- Every numbered section of the paper (§1, §2.1–2.3, §3.1–3.4, §4.1–4.3, App. A,
  App. B Exp. 1–4) appears in §1 above.
- Every one of the nine tables is used by at least one skill (§1) and transcribed in
  `../knowledge_base/facts_and_data.md`.
- Every `[KHÔNG RÕ]` marker from the KB that affects an implementation decision is
  repeated as an explicit *engineering default* in the relevant skill (§8 of each).
- Skills contain no claim that is not traceable to a page in the source or explicitly
  labelled an engineering default.

## 5. Nguồn / Provenance

Coverage derived from `raw/pdf/jeroslow_wang_1990_sat.md` (21 pages) and from
[`../knowledge_base/_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §4.
