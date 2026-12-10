---
name: simplify-cnf-during-search
description: Implement clausal chaining (unit resolution) and monotone variable fixing for a DPL/DPLH-style SAT search, with the four data structures of Jeroslow & Wang's Algorithm DG (clauselist, letterlist, clause length L, setting), linear-time incremental maintenance, and correct restoration on backtrack or node re-creation. Use when propagation is too slow, when monotone fixing is missing, or when backtracking corrupts clause lengths and occurrence lists.
topics: [skill, quy trình, simplify-cnf-during-search]
source: Solving_Propositional_Satisfiability_Pro.pdf
last_processed: 2026-12-10
---

# simplify-cnf-during-search

## 1. Khi nào dùng / When to use

Use this skill when you need **sound, incremental CNF simplification inside a search
loop**: derive forced literals by unit propagation, delete satisfied clauses, fix
monotone letters, and undo all of it on backtrack — without rescanning the formula.

Source: Jeroslow & Wang, Ann. Math. Artif. Intell. 1 (1990) 167–187 — CC and Mon
(pages 169–170), Algorithm DG (pages 173–174), setting-list storage (page 175), call
order (pages 174, 181). The ordering principle is Nevins': cheap subroutines before
size-increasing steps, which are a "last resort" (page 168).

## 2. Đầu vào & đầu ra / Inputs and outputs

**Input:** clause set $S$ over $P_1..P_n$ as literal lists; for node re-creation, the
original problem plus that node's **setting list** (page 175).

**Output:** `SAT` (with a total assignment), `INCONSISTENT`, or
`SIMPLIFIED(S', partial_assignment)`; plus a trail sufficient to restore the previous
state exactly.

| Structure | Meaning (page 173) |
|---|---|
| `clauselist(i)` | signed letters currently in clause $i$, e.g. `{-1, 4, -2}` for $\neg P_1 \vee P_4 \vee \neg P_2$ |
| `letterlist(j)` | clauses where $P_j$ currently occurs, with signs, e.g. `{1, -2, 3}` |
| `L(i)` | current clause length |
| `setting(j)` | `0` unfixed, `-1` false, `1` true |

## 3. Quy trình / Procedure

1. **Pre-clean once**: delete clauses containing both $P_j$ and $\neg P_j$ (tautologies,
   page 169) — before building occurrence lists.
2. **Build** all four structures in one pass; push every unit clause ($L(i)=1$) on a stack.
3. **Propagate (CC/DG)**: pop a unit clause $\{\pm P_j\}$; if `setting(j)` already holds
   the opposite value → **INCONSISTENT** (page 170); else set it and walk `letterlist(j)`:
   clauses with the **same** sign are satisfied → remove; clauses with the **opposite**
   sign lose that literal → erase, decrement $L$, and push if $L$ becomes 1.
4. **No clauses left** → SAT (page 170).
5. **Monotone (Mon)**: while a letter occurs with only one polarity, set it to the value
   satisfying its clauses and remove them; empty list → SAT (page 170).
6. **Hand over** to `implement-jw-branching-heuristic`.
7. **Backtrack**: undo the trail in reverse, or discard the node and re-create it from the
   original problem plus its setting list (page 175).

## 4. Công thức & tham số / Formulas and parameters

$$c \in \texttt{letterlist}(j),\ \operatorname{sign}(c,P_j)=v \Rightarrow \text{remove } c; \qquad \operatorname{sign}(c,P_j)=\neg v \Rightarrow L(c) \mathrel{-}= 1,$$

$$L(c)=1 \Rightarrow \text{push } c \text{ on the unit stack.} \qquad W(S)=\sum_{p\ge1} N_p 2^{-p} \ \text{(invariant, page 172)}.$$

$$v(P_j)=\begin{cases}T & P_j \text{ occurs only positively}\\ F & \text{only negatively}\\ \text{skip} & \text{occurs in no clause}\end{cases} \qquad \text{(monotone predicate, page 169)}.$$

Node re-creation is "just a linear time list processing" (page 182).

## 5. Mã giả / Pseudocode

```
DG_PROPAGATE(state):
    while stack not empty:
        c = stack.pop(); lit = only element of clauselist(c)
        j, v = abs(lit), sign(lit)
        if setting[j] != 0 and setting[j] != v: return INCONSISTENT
        setting[j] = v; trail.push(('setting', j, 0))
        for (c2, sign2) in letterlist[j]:
            if c2 removed: continue
            if sign2 == v: REMOVE_CLAUSE(c2)              # satisfied
            else:
                trail.push(('len', c2, L[c2]))
                clauselist[c2].erase(-j*v); L[c2] -= 1
                if L[c2] == 0: return INCONSISTENT        # falsified -- see 8
                if L[c2] == 1: stack.push(c2)
    if no clauses remain: return SAT

MONOTONE_FIX(state):
    repeat until no change:
        for j with setting[j] == 0:
            pos = exists clause containing +j; neg = exists clause containing -j
            if pos and not neg: v = T
            elif neg and not pos: v = F
            else: continue                                 # absent or not monotone
            setting[j] = v; trail.push(('setting', j, 0))
            remove every clause made true by v
    if no clauses remain: return SAT

REMOVE_CLAUSE(c):
    mark c removed; trail.push(('remove', c))
    for lit in clauselist(c): delete (c, lit) from letterlist[abs(lit)]

UNDO(trail):   # exact inverse, reverse order: restore setting / L / re-insert clause
               # and its (c, lit) pairs into letterlist

RECREATE_NODE(original, setting_list):
    state = BUILD(original); for (j,v) in setting_list: APPLY_ONE_FIX(state, j, v)
    DG_PROPAGATE(state)
```

## 6. Kiểm tra & xác minh / Verification

1. **Paper's data structures (page 173).** For $c_1=\neg P_1 \vee P_2$,
   $c_2=P_1 \vee \neg P_2 \vee P_3$, $c_3=P_2 \vee P_4$, $c_4=P_1 \vee \neg P_3$:
   `letterlist(1) = {-1, 2, 4}`, `letterlist(2) = {1, -2, 3}`, `letterlist(3) = {2, -4}`,
   `letterlist(4) = {3}`. Any mismatch means a sign or indexing bug.
2. **Undo completeness** — after `UNDO` to level 0 the state must equal the freshly built
   state (`L`, `clauselist`, `letterlist`, `setting`, removal marks). The single most
   valuable assertion in the routine.
3. **Verdict soundness** — evaluate every SAT assignment against the *original* formula;
   for INCONSISTENT, only two triggers are legitimate: opposite unit clauses (page 170)
   or $L=0$ (see §8).
4. **Monotone safety** — assert the opposite polarity really is absent before fixing; and
   unit-stack order may change work but never the verdict (page 170 vs the LIFO of 174).

## 7. Lỗi thường gặp / Common pitfalls

- **Erasing the wrong literal**: same-sign clauses are deleted whole; only the opposite
  literal is erased from the rest (page 174).
- **Untrailed length decrements** leave shrunken clauses after backtracking.
- **Restoring only the clause mark** on undo leaves dangling `(clause, literal)` pairs in
  `letterlist`.
- **Re-pushing** a unit on every observation instead of on the $L=1$ transition.
- **Overwriting a contradiction** instead of reporting it (page 170).
- **Fixing absent letters** — "monotone" by definition (page 169) but clause-free.
- **Full formula copy per node** instead of setting-list re-creation (page 175); storing
  problems out of core measured "approximately 3 times or more slower" (page 182).
- **Confusing a unit clause with a literal** — the paper distinguishes them (page 169).

## 8. Ngoại lệ & giới hạn / Exceptions and limits

- **`L(i) = 0` is the dangerous case.** The paper says such a clause "is dropped" (page
  173); read literally, dropping a clause whose literals are all falsified loses the
  inconsistency and could report SAT on an unsatisfiable branch. `[KHÔNG RÕ: whether
  "dropped" means "removed as falsified" (which must set the inconsistent flag) or is
  unmodelled bookkeeping]`. *Engineering default (sound):* treat $L=0$ as INCONSISTENT
  and log the deviation.
- **Monotone polarity is implicit** — the paper says only that the assignment "makes all
  clauses true that contain them" (page 170). `[KHÔNG RÕ: polarity rule never printed]`.
- **Fixpoint of CC∘Mon is unspecified.** §2.2 runs CC then Mon (pages 169–170) without
  saying whether the pair repeats; LOOP-I loops back to CC (page 181), so iterate to
  fixpoint.
- **Linearity is amortised**, not per operation: "every cycle ... shortens the list of
  clauses by at least a number of occurrences of some letter which is proportional to
  the number of computation steps" (page 174).
- **Mon's linear-time algorithm is not given** — "We leave details to the reader" (page
  174); validate by tests, not by citation.
- **Tautology removal preserves satisfiability, not model counts** (page 169).

## 9. Ví dụ chạy tay / Worked example

Propagation, starting from the paper's four clauses (page 173) plus $c_5 = P_1$:

| clause | literals | $L$ |
|---|---|---|
| $c_1$ | $\neg P_1, P_2$ | 2 |
| $c_2$ | $P_1, \neg P_2, P_3$ | 3 |
| $c_3$ | $P_2, P_4$ | 2 |
| $c_4$ | $P_1, \neg P_3$ | 2 |
| $c_5$ | $P_1$ | 1 |

Pop $c_5$: $P_1 := T$. Walk `letterlist(1) = {-1, 2, 4}`: clause 1 carries $\neg P_1$ →
erase, $L(1)=1$ → push; clauses 2 and 4 carry $+P_1$ → removed. Pop $c_1$: $P_2 := T$;
`letterlist(2) = {1, -2, 3}` → clause 3 carries $+P_2$ → removed. No clauses remain →
**SAT** with $P_1=P_2=T$, $P_3,P_4$ free. Check: $c_1=\neg T \vee T=T$,
$c_2=T \vee ..=T$, $c_3=T \vee P_4=T$, $c_4=T \vee \neg P_3=T$.

Monotone on the paper's contrast example (page 171):
$(\neg P_1 \vee P_2) \wedge (\neg P_1 \vee \neg P_2)$ — CC idles (no unit clause), but
$P_1$ occurs only negatively, so Mon fixes $P_1 := F$, both clauses are satisfied and
removed → SAT. Exactly the case the paper uses to show "not all forced values are
detected by CC" (page 171).

Cost intuition: the $P_1 := T$ step touches $|\texttt{letterlist}(1)| = 3$ clauses, not
$|S|$ — the amortised argument of page 174.

## 10. Nguồn & trích dẫn / Sources and citations

- CC / Mon / Split semantics: pages 169–170. `clauselist`/`letterlist`/`L`/`setting` and
  DG: pages 173–174. $L=0$ drop rule: page 173. Node storage and re-creation: page 175,
  cost page 182. Call order: pages 174, 181.
- Raw text: `raw/pdf/jeroslow_wang_1990_sat.md`; narrative:
  [`../../knowledge_base/topics/02_dpl_algorithm.md`](../../knowledge_base/topics/02_dpl_algorithm.md),
  [`../../knowledge_base/topics/04_dplh_search_and_control.md`](../../knowledge_base/topics/04_dplh_search_and_control.md).

## 11. Chủ đề liên quan / Related topics and files

- [`../../knowledge_base/topics/02_dpl_algorithm.md`](../../knowledge_base/topics/02_dpl_algorithm.md) — CC / Mon / Split in full.
- [`../../knowledge_base/topics/04_dplh_search_and_control.md`](../../knowledge_base/topics/04_dplh_search_and_control.md) — active/current
  problem, backjumping, setting-list storage.
- [`../implement-jw-branching-heuristic/SKILL.md`](../implement-jw-branching-heuristic/SKILL.md) — what runs after
  simplification.
- [`../run-sat-benchmark-experiment/SKILL.md`](../run-sat-benchmark-experiment/SKILL.md) — measuring the effect.
