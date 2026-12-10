---
name: implement-jw-branching-heuristic
description: Implement the branching-variable rule of Jeroslow & Wang (1990) — weight each clause by 2^-length, score both polarities of every letter, branch on the maximum, break ties by least index. Use when you need a deterministic, page-cited Jeroslow–Wang / JW branching rule (or its |w(S^T)-w(S^F)| variant) inside a DPLL/DPL-style SAT solver, with the W(S)<1 satisfiability certificate.
topics: [skill, quy trình, implement-jw-branching-heuristic]
source: Solving_Propositional_Satisfiability_Pro.pdf
last_processed: 2026-12-10
---

# implement-jw-branching-heuristic

## 1. Khi nào dùng / When to use

Use this skill to add or audit a **branching-variable choice rule** of the
Jeroslow–Wang type: "which letter, and which polarity, do I split on next?", answered by
a deterministic score rather than by guesswork.

Source: §3.1 "The heuristic for splitting", Jeroslow & Wang, Ann. Math. Artif. Intell. 1
(1990) 167–187, page 172, with motivation on pages 172–173 and a variant in Appendix B
Experiment 2 (pages 182–183). `[KHÔNG RÕ: the paper never uses the name
"Jeroslow–Wang heuristic" — that is later usage — and it credits the weight concept to
unpublished notes [1] (page 173), which are not part of this source]`.

Not for: clause learning, VSIDS-style activity, phase saving, restarts — none exist in
the source.

## 2. Đầu vào & đầu ra / Inputs and outputs

**Input:** clause set $S$ over $P_1..P_n$ as signed literal lists, with **current**
lengths (after whatever simplification the solver has applied — the heuristic runs on
the current problem, page 174); optional tie-break policy for the degenerate case in §8.

**Output:** `(j*, i*)` — the branching letter and polarity; `score[j][i]`, the full score
table (for logging and for the paper's example); optionally `sat_certificate := W(S) < 1`,
which proves satisfiability without search (page 172).

**Cost:** one pass over the literal occurrences, $O(\sum_c |c|)$ per decision if
recomputed from scratch. `[KHÔNG RÕ: no cost analysis of the selection step in the paper,
and no statement on incremental maintenance]`.

## 3. Quy trình / Procedure

1. **Drop tautologies first** (clauses containing both $P_j$ and $\neg P_j$), as DPL's CC
   does (page 169); otherwise they score on both polarities and distort the rule.
2. **Initialise** `score[j][T] = score[j][F] = 0`.
3. **Accumulate:** for each clause $c$ add $2^{-|c|}$ to the score of **every literal in
   $c$** — positive to `score[j][T]`, negative to `score[j][F]`. This is $w(S_j^i)$
   (page 172).
4. **Select** $(j^*, i^*)$ maximising `score[j][i]`.
5. **Tie-break by least letter index** (page 172); polarity ties as in §8.
6. **Branch**, then immediately re-run propagation (see `simplify-cnf-during-search`), then
   score again on the new clause set.
7. **Optionally certify:** if $W(S) < 1$, stop and report SAT (page 172).

## 4. Công thức & tham số / Formulas and parameters

$$W(S) = \sum_{p \ge 1} \frac{N_p}{2^p}, \qquad N_p = \#\{c \in S : |c| = p\}.$$

$$w(S_j^T) = \sum_{\substack{c \in S \\ P_j \in c}} 2^{-|c|}, \qquad w(S_j^F) = \sum_{\substack{c \in S \\ \neg P_j \in c}} 2^{-|c|}.$$

$$(i^*, j^*) \in \arg\max_{j,\, i \in \{T,F\}} w(S_j^i), \qquad \text{ties} \to \text{least } j.$$

$$W(S) < 1 \;\Longrightarrow\; S \text{ is satisfiable.}$$

$$m_j = \left| w(S_j^T) - w(S_j^F) \right|, \qquad j^* \in \arg\max_j m_j, \qquad i^* = \begin{cases} T & w(S_{j^*}^T) \ge w(S_{j^*}^F) \\ F & w(S_{j^*}^F) > w(S_{j^*}^T)\end{cases}$$

| Parameter | Paper value | Note |
|---|---|---|
| weight per length unit | $2^{-p}$ (base $\tfrac12$) | page 172; not $1/p$, not occurrence counts |
| aggregation / tie-break | sum over occurrences / least letter index | page 172 |
| variant | `max_w` (default) or `max_abs_diff` ($m_j$) | page 182 |

## 5. Mã giả / Pseudocode

```
JW_SCORES(S):
    for j in 1..n: score[j][T] = 0; score[j][F] = 0
    for c in S:
        w = 2 ** (-len(c))
        for lit in c:
            if lit > 0: score[lit][T] += w
            else:       score[-lit][F] += w
    return score

PICK_BRANCH(S):                      # page 172
    score = JW_SCORES(S); best = -inf; best_j = +inf
    for j in 1..n:                   # ascending order implements "least index" ties
        for i in (T, F):
            if score[j][i] > best: best = score[j][i]; best_j = j; best_i = i
    return (best_j, best_i)

PICK_BRANCH_MJ(S):                   # page 182
    score = JW_SCORES(S); best = -inf; best_j = +inf
    for j in 1..n:
        m = abs(score[j][T] - score[j][F])
        if m > best: best = m; best_j = j
    return (best_j, T) if score[best_j][T] >= score[best_j][F] else (best_j, F)

# exact arithmetic: scale every weight by 2^L, L = max clause length, so a clause of
# length p contributes 2^(L-p); comparisons and tie-breaks are then exact.
```

## 6. Kiểm tra & xác minh / Verification

1. **Paper's weight example (page 172).** Clauses $\neg P_1 \vee P_2$,
   $P_1 \vee \neg P_2 \vee P_3$, $P_2 \vee P_4$, $P_1 \vee \neg P_3$ must give
   $W(S) = 3\cdot2^{-2} + 2^{-3} = 7/8$. Getting $3/8$ means you wrote $2\cdot2^{-3}$
   instead of $2^{-3}$ for the single length-3 clause.
2. **Paper's miniature (page 173).** For $P_1 \vee P_2 \vee \neg P_3$ and
   $\neg P_2 \vee P_3$: $W(S) = 3/8 < 1$, and the maximum score $1/4$ is attained at
   $(P_2,F)$ and $(P_3,T)$ — the two choices the paper names.
3. **Certificate** — whenever $W(S)<1$, brute-force small $n$ to confirm satisfiability.
4. **Determinism** — clause order must not change $(j^*,i^*)$; if it does, you are
   accumulating into shared state.
5. **Tie determinism** — two runs on the same clause list must agree.

## 7. Lỗi thường gặp / Common pitfalls

- **Counting occurrences, or using $1/p$, or weighting only binary clauses** (page 172).
- **Scoring the wrong side**: $w(S_j^i)$ is the weight of the clauses the assignment
  *satisfies*, not the remainder; the paper's "system of minimum weight" paraphrase
  (page 172) refers to the remainder — do not invert the comparison.
- **Stale lengths**: after propagation a clause of current length 1 scores $1/2$, not
  $2^{-p_{\text{original}}}$.
- **Ignoring tautologies** — weight lands on both polarities (page 169).
- **Floating-point ties** — $2^{-p}$ collides at double precision; use integers scaled
  by $2^{\max|c|}$.
- **Branching on a letter with zero score** (already eliminated) — skip it
  (*engineering default*).
- **Re-using $j^*$ without flipping** on backtrack: DPLH keeps the letter but takes the
  **opposite** direction (page 175).

## 8. Ngoại lệ & giới hạn / Exceptions and limits

- **Both polarities of one letter tie at the global maximum.** The paper's tie-break is
  by letter index only (page 172). `[KHÔNG RÕ: polarity tie-break]`. *Engineering
  default:* prefer `T` and log the choice.
- **The $m_j$ variant has no published tie-break.** `[KHÔNG RÕ: page 182]`.
  *Engineering default:* least index; the `>=` in the rule already forces `T` when the
  two sides are equal.
- **No approximation guarantee** — nothing bounds the branch quality. The only proven
  statement is the $W(S)<1$ certificate (page 172).
- **$W(S) \ge 1$ says nothing**; satisfiable instances can exceed 1, so the certificate
  cannot be inverted.
- **Scores are per-decision**, and in DPLH the whole chain of heuristic fixes is abandoned
  at once on failure (pages 174–175) — not a one-shot preprocessing order.
- **Scoring decides only *where* to split**; SAT/UNSAT comes from propagation and
  exhaustive branching (page 181).

## 9. Ví dụ chạy tay / Worked example

The paper's four clauses (page 172): $c_1=\neg P_1 \vee P_2$,
$c_2=P_1 \vee \neg P_2 \vee P_3$, $c_3=P_2 \vee P_4$, $c_4=P_1 \vee \neg P_3$, giving
$W(S)=3\cdot2^{-2}+2^{-3}=7/8$ — the paper's printed value.

Scores (computed from the page-172 definition; the paper prints only $W(S)$):

| | $P_1$ | $P_2$ | $P_3$ | $P_4$ |
|---|---|---|---|---|
| $w(S_j^T)$ | $1/8+1/4=3/8$ | $1/4+1/4=1/2$ | $1/8$ | $1/4$ |
| $w(S_j^F)$ | $1/4$ | $1/8$ | $1/4$ | $0$ |

Maximum $1/2$ at $(P_2,T)$ → branch $P_2:=T$; propagation deletes $c_1,c_3$ leaving
$P_1 \vee P_3$ and $P_1 \vee \neg P_3$. Rescoring: $w(P_1,T)=1/2$, $w(P_1,F)=0$,
$w(P_3,T)=w(P_3,F)=1/4$ → branch $P_1:=T$ and everything is satisfied. A model is
$P_1=P_2=T$ with $P_3,P_4$ free.

Second check (page 173): $P_1 \vee P_2 \vee \neg P_3$ and $\neg P_2 \vee P_3$ give
$W(S)=3/8<1$ → certify SAT before branching, then confirm via $(P_2,F)$ or $(P_3,T)$.

## 10. Nguồn & trích dẫn / Sources and citations

- Rule and example: page 172. Counting motivation and $W(S)<1$: pages 172–173. Iterative
  use in DPLH: pages 174–175. $m_j$ variant: pages 182–183, with Table 7 (page 183).
- Raw text: `raw/pdf/jeroslow_wang_1990_sat.md` (journal page $N$ = PDF page $N-166$);
  analysis:
  [`../../knowledge_base/topics/03_jeroslow_wang_heuristic.md`](../../knowledge_base/topics/03_jeroslow_wang_heuristic.md).

## 11. Chủ đề liên quan / Related topics and files

- [`../../knowledge_base/topics/03_jeroslow_wang_heuristic.md`](../../knowledge_base/topics/03_jeroslow_wang_heuristic.md) — derivation, OCR
  reconstruction, full ambiguity list.
- [`../../knowledge_base/topics/02_dpl_algorithm.md`](../../knowledge_base/topics/02_dpl_algorithm.md) — the Split subroutine this rule fills in.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — Table 7's comparison of the two rules.
- [`../simplify-cnf-during-search/SKILL.md`](../simplify-cnf-during-search/SKILL.md) — what runs between two decisions.
