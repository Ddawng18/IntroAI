---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [DPLH, điều khiển tìm kiếm, incumbent, backtracking, cấu trúc dữ liệu, active problem]
last_processed: 2026-12-10
---

# DPLH: tìm kiếm, phân nhánh & điều khiển / DPLH search, branching and control

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| §3 (mục tiêu: incumbent không cần cấu trúc đại số) | 171–172 | `## [trang 5]`–`## [trang 6]` |
| §3.3 Linear time CC (`DG`; `clauselist`, `letterlist`, `L`, `setting`) | 173–174 | `## [trang 7]`–`## [trang 8]` |
| §3.4 DPLH — our algorithm | 174–175 | `## [trang 8]`–`## [trang 9]` |
| Fig. 1 (search tree, inconsistent 400×50×3) | 175 | `## [trang 9]` |
| Thông tin lưu cho mỗi node | 175–176 | `## [trang 9]`–`## [trang 10]` |
| Appendix A (LOOP-I, LOOP-II, LOOP-III) | 180–181 | `## [trang 14]`–`## [trang 15]` |

## Tóm tắt / Summary

DPLH adds exactly one thing to DPL: **before Split, and after CC and Mon, the §3.1
heuristic runs iteratively to try to find an incumbent**; Split is entered only if that
fails (trang 174). The phase sets one letter, re-runs CC and Mon, sets the next, and
never backtracks while it runs. When it dead-ends, control jumps not to the parent but
to the **active problem**, the node the heuristic trace started from, "which may be a
considerable distance up the search tree" (trang 175); the branching letter stays
$P_{j^*}$ but is taken in the opposite direction. The tree is kept in core by storing
only the original problem plus a per-node **setting list**, re-creating nodes by
simplification (trang 175). Appendix A gives the control structure as three loops:
LOOP-I descend, LOOP-II fathom and climb, LOOP-III choose the next child (trang 180–181).

## Nội dung chi tiết / Detailed content

**Why an iterative heuristic (trang 172).** The authors wanted "a method with the
incumbent-finding advantages of BB but which would avoid the algebraic data structures
of BB", since bases and vectors are irrelevant "to do just propositional logic". The
heuristic supplies BB's incumbent service by list processing alone: "use of the
heuristic is a substitute for the role of the linear relaxation of branch-and-bound"
(trang 174).

**The phase and its subtleties (trang 174).** The simple description hides a
recursion: the heuristic fixes only **one** letter; DPLH then enters CC and Mon before
the heuristic picks the next. The repetition ends with an incumbent (SAT) or an
inconsistency (phase fails). Because the phase also builds real tree nodes, it "serves
to develop part of the search tree" (trang 175), so the node it descends from must be
remembered — that is the **active problem**; the node being processed at any moment is
the **current problem**.

**Backjumping (trang 175).** "When the 'current problem' is found inconsistent,
backtracking jumps control to the 'active problem'." If the phase failed, the
branching letter is still $P_{j^*}$, and the algorithm "proceeds in the direction
opposite to the heuristic to develop a new active subproblem" — the heuristic's choice
is reused as the split decision with flipped polarity, not discarded.

**Storage (trang 175–176).** Because "the core memory is not large enough to store
every whole problem corresponding to each node", only the original problem and each
node's setting list are kept; a node is re-created by applying its settings "and then
simplifying it". This all-in-core scheme "is also faster than retrieval from disk
files". The node record holds: fathomed flag; whether it has children; the branching
letter; the left child's node number (produced by negating the branching letter); the
right child's number (letter set true); whether each child is fathomed; the parent's
node number (trang 175–176).

**Fig. 1 (trang 175).** A search tree for an inconsistent 400×50×3 instance; "the
numbers corresponding to nodes agree with the sequence of processing" (trang 176), so
node labels are processing order.

**Linear-time machinery (trang 173–174).** `clauselist(i)` lists clause $i$'s signed
letters; `letterlist(j)` lists the clauses where $P_j$ occurs, with signs; $L(i)$ is
the current length ($L(i)=0$ → dropped); `setting(j) ∈ {-1,0,1}`. Algorithm DG pops a
unit clause, assigns it, then walks `letterlist(j)`: satisfied clauses are dropped, the
opposite literal is erased from the rest with $L$ decremented, and a clause whose $L$
becomes 1 is pushed. Linearity is argued by amortisation: "every cycle of the algorithm
shortens the list of clauses by at least a number of occurrences of some letter which
is proportional to the number of computation steps in the cycle", since "only those
clauses in `letterlist(j)` are examined". Monotone fixing is implemented in linear time
with the same structures (trang 174).

## Công thức & số liệu / Formulas & data

Appendix A's control structure in skeleton form (trang 181):

```
Let Active-Problem = Current-Problem = the original problem.
LOOP-I.  Call CC. If inconsistent -> LOOP-II.
         If all letters set by CC -> Stop, satisfiable.
         Call MON. If all letters set by MON -> Stop, satisfiable.
         Store Current-Problem.
         Call HEURISTIC to fix one letter -> new problem; Current-Problem = new.
         Return to beginning of LOOP-I.
LOOP-II. If Current-Problem is the original problem -> Stop, inconsistent.
         Fathom Current-Problem.
         If Current-Problem = Active-Problem ->
             Active-Problem = parent; Current-Problem = Active-Problem.
             If both children of Current-Problem are fathomed -> LOOP-II again.
LOOP-III. If Current-Problem was not branched by HEURISTIC -> LOOP-I.
          If one child does not exist ->
              Active-Problem = Current-Problem - the opposite of the existing child;
              Return to beginning of LOOP-I.
          If both children are unfathomed ->
              Active-Problem = Current-Problem = the child generated more lately;
          otherwise Active-Problem = Current-Problem = the unfathomed child.
          Return to beginning of LOOP-III.
```

Node state, in the paper's order (trang 175–176): `fathomed`, `has_children`,
`branching_letter`, `left_child`, `right_child`, `left_fathomed`, `right_fathomed`,
`parent`. The illustrated tree is an **inconsistent 400×50×3** problem (trang 175).

## Ngoại lệ & cảnh báo / Exceptions and caveats

- **"Fathomed" is never defined.** It is a stored flag switched by LOOP-II/III (trang
  175–176, 181). Operational reading from LOOP-I: CC or MON proved satisfiability, or
  CC proved inconsistency. `[KHÔNG RÕ: no definition, and no statement whether a node
  whose heuristic phase succeeded ends the whole search]`.
- **LOOP-II/III scoping is ambiguous in the extract.** The "both children fathomed →
  LOOP-II again" clause sits inside the "Current-Problem = Active-Problem" case
  (trang 181); whether the fathom test applies only after climbing is a reading choice.
- **"Current-Problem - the opposite of the existing child problem"** (trang 181) is
  cryptic; the consistent reading is "make the not-yet-existing, opposite-polarity
  child the new current problem". `[KHÔNG RÕ: exact intended operation]`.
- **"Return to the beginning of LOOP-III"** read literally would re-test conditions the
  preceding assignment just settled. `[KHÔNG RÕ: likely intended as "proceed to the
  child just selected"]`.
- **All-in-core is a constraint, not an efficiency claim**: it exists because core
  memory was insufficient (trang 175), and its cost is measured in Appendix B
  Experiment 1 (trang 181–182).
- **No restarts, no clause learning, no CDCL-style backjumping.** The only state carried
  across backtracks is the setting list; do not attribute modern features to DPLH.
- **`L(i) = 0` is specified as "dropped"** (trang 173), yet a clause whose literals are
  all falsified is an inconsistency; read literally, dropping it would let an
  unsatisfiable branch look satisfiable. `[KHÔNG RÕ: whether "dropped" means "removed
  because falsified" or is unmodelled bookkeeping]`.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`: §3.3 (trang 173–174), §3.4 (trang 174–175),
Fig. 1 and node record (trang 175–176), Appendix A (trang 180–181). The "substitute for
the linear relaxation" motivation is on trang 174; "avoid algebraic data structures" on
trang 172.

## Chủ đề liên quan / Related topics

- [02_dpl_algorithm.md](02_dpl_algorithm.md) — CC / Mon / Split semantics.
- [03_jeroslow_wang_heuristic.md](03_jeroslow_wang_heuristic.md) — the letter choice
  reused on backtrack.
- [05_experiments_results.md](05_experiments_results.md) — node counts from this control
  structure.
- [../../skill_set/simplify-cnf-during-search/SKILL.md](../../skill_set/simplify-cnf-during-search/SKILL.md).
