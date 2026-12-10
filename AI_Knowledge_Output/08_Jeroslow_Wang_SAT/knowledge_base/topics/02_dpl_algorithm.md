---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [DPL, Davis-Putnam, Loveland splitting, clausal chaining, unit resolution, monotone variable fixing]
last_processed: 2026-12-10
---

# Thuật toán DPL / The DPL algorithm (Davis–Putnam in Loveland form)

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| §1 (splitting so với resolution) | 168 | `## [trang 2]` |
| §2.2 Review of DPL | 169 | `## [trang 3]` |
| §2.2.1 Subroutine CC | 169–170 | `## [trang 3]`–`## [trang 4]` |
| §2.2.2 Subroutine Monotone | 170 | `## [trang 4]` |
| §2.2.3 Subroutine Split | 170 | `## [trang 4]` |
| §3 (incumbent finding; hằng đẳng thức DPL/BB) | 171–172 | `## [trang 5]`–`## [trang 6]` |
| Appendix A (DPLH dùng các subroutine này) | 180–181 | `## [trang 14]`–`## [trang 15]` |

## Tóm tắt / Summary

DPL is the Davis–Putnam procedure with **Loveland's problem subdivision in place of
resolution** (trang 167–168). The paper reduces it to three subroutines — clausal
chaining `CC` (unit resolution), monotone variable fixing `Mon`, splitting `Split` —
run in that order over a *set of clause lists* (trang 169–170). Two things are left
open, which is why DPL is "not so much an algorithm as it is an algorithm framework":
the choice of the split letter (the branching variable) and the choice of which list
to process next (the node-choice rule) (trang 170). DPLH supplies both with one
heuristic. Structurally DPL beats DP (splitting always improves the remainder) and
beats BB on memory (no bases or vectors), but it lacks BB's ability to find an
incumbent from the linear relaxation: `DPL = BB + monotone fixing - incumbent finding`
(trang 168, 171).

## Nội dung chi tiết / Detailed content

**CC — clausal chaining = unit resolution (trang 169–170).** Three moves, repeated:
(1) remove all clauses containing both some letter $P_j$ and its negation (tautologies);
(2) for as long as there is a unit clause, assign its letter the value needed to make
that clause true — if two unit clauses are opposite the list is inconsistent — then
remove all clauses made true and remove *the opposite of this literal* from the
remaining clauses; (3) if no clauses remain, a satisfying valuation has been found,
otherwise go to Monotone. Step 2's inner loop is what makes it unit resolution: a
clause's residual shortens until it becomes a new unit. Note that CC never reports
"satisfiable" while clauses remain — only exhaustion of the list certifies a total
assignment.

**Monotone (trang 170).** "As long as there are monotone letters, set these letters
to truth valuations, which makes all clauses true that contain them, and remove these
clauses." Again: empty list → satisfiable, otherwise go to Split. Sound because a
monotone letter occurs with only one polarity (trang 169), so the value satisfying its
clauses cannot falsify another. `[KHÔNG RÕ: which value is assigned is not printed;
the only consistent reading is T if the letter occurs only positively, F if only
negatively, skip if absent]`.

**Split (trang 170).** Pick a letter $P_j$. Clauses fall into $A$ ($P_j$ positive,
$P_j \vee R_i$), $B$ ($P_j$ negative, $\neg P_j \vee S_i$) and $C$ (neither, $T_i$).
The list is replaced by two lists — $R_1..R_a, T_1..T_c$ with $P_j$ set to **F**, and
$S_1..S_b, T_1..T_c$ with $P_j$ set to **T** — both added to the set of lists; one list
is withdrawn and control returns to CC. "If all the lists currently in the set of
lists are inconsistent, the proposition we are testing is not satisfiable." The
polarity order matters downstream: DPLH calls the $P_j := F$ child the *left* child
and the $P_j := T$ child the *right* child (trang 176).

**What is open (trang 170).** The letter-choice strategy is "analogous to the branching
variable of branch-and-bound"; the list-selection strategy is "analogous to the node
choice rule". That sentence is the hook for §3.1's heuristic and Appendix A's loops.

**Why splitting (trang 168).** Quoting [8]: Loveland's splitting "always improves the
remainder of the algorithm as compared to the resolution used in DP ... and in many
instances the total size of the two subproblems of DPL is less than that of the single
problem retained by DP."

**Where BB wins (trang 171–172).** *Incumbent finding*: the linear relaxation at a
node may already yield an integer solution even when no value is forced. CC finds
incumbents only from forced values, and "not all forced values are detected by CC".
The paper's example is $(\neg P_1 \vee P_2) \wedge (\neg P_1 \vee \neg P_2)$: CC does
nothing (no unit clause), yet the LR has $z(P_1)=z(P_2)=0$ as a basic feasible
solution and $P_1$ is forced false. Conversely monotone fixing is a DPL advantage BB
lacks. Incumbent finding "can contribute only to consistent problems; in inconsistent
problems, it is not useful" (trang 171) — which is why DPLH still needs splitting.

## Công thức & số liệu / Formulas & data

$$\text{child}_L = \{R_1..R_a, T_1..T_c\}\ (P_j{:=}F), \qquad \text{child}_R = \{S_1..S_b, T_1..T_c\}\ (P_j{:=}T).$$

$$\text{DPL} = \text{BB} + \text{monotone fixing} - \text{incumbent finding}.$$

$$(\neg P_1 \vee P_2) \wedge (\neg P_1 \vee \neg P_2):\ \text{CC idle (no unit)};\ \ \text{LR}: z(P_1)=z(P_2)=0.$$

## Ngoại lệ & cảnh báo / Exceptions & caveats

- **Tautology removal preserves satisfiability, not models.** Dropping clauses that
  contain both $P_j$ and $\neg P_j$ never changes SAT/UNSAT but can remove models
  (trang 169–170); it is unusable for model counting.
- **"Inconsistent" is only reported when a letter is truly forced** — the test is "two
  unit clauses are opposite" (trang 170). Forced values CC cannot see are not
  contradictions.
- **Unit processing order is unconstrained** in §2.2; §3.3 implements a stack (trang
  174). Order changes work, not answers.
- **Split fixes neither the letter nor the next list**; DPL alone is not runnable
  without those two policies (trang 170).
- **The $T_1..T_c$ clauses are duplicated into both children**, which is why DPLH
  stores settings rather than problems (trang 175).
- **Absent letters are monotone** by definition (trang 169); a naive loop would invent
  assignments for letters not in the formula.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`, pages 168–172 (abbreviations and terminology
trang 169; CC trang 169–170; Monotone and Split trang 170; BB comparison trang
171–172). The comparison with DP's resolution and the "always improves the remainder"
claim are attributed by the authors to [8] and [10] (trang 168).

## Chủ đề liên quan / Related topics

- [01_sat_problem_and_notation.md](01_sat_problem_and_notation.md) — c.n.f., literals, SR.
- [03_jeroslow_wang_heuristic.md](03_jeroslow_wang_heuristic.md) — fills in Split's missing rule.
- [04_dplh_search_and_control.md](04_dplh_search_and_control.md) — fills in the node-choice rule.
- [../glossary.md](../glossary.md).
