---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [heuristic chọn biến, Jeroslow-Wang, trọng số literal, branching variable, splitting rule]
last_processed: 2026-12-10
---

# Heuristic chọn biến (Jeroslow–Wang) / The branching-variable heuristic

## Bản đồ tiết mục (Section map)

| Mục trong bài báo | Trang tạp chí | Raw marker |
|---|---|---|
| §3 (ba vai trò của heuristic) | 172 | `## [trang 6]` |
| §3.1 The heuristic for splitting | 172 | `## [trang 6]` |
| §3.2 Motivation of this heuristic | 172–173 | `## [trang 6]`–`## [trang 7]` |
| §3.4 (dùng lặp để tìm incumbent) | 174–175 | `## [trang 8]`–`## [trang 9]` |
| Appendix B, Experiment 2 (biến thể $m_j$) | 182–183 | `## [trang 16]`–`## [trang 17]` |
| Table 7 (so sánh hai heuristic) | 183 | `## [trang 17]` |

## Tóm tắt / Summary

This is the origin of what later literature calls the **Jeroslow–Wang (JW)
heuristic**: weight a clause of length $p$ by $2^{-p}$, score a literal by the total
weight of the clauses containing it, and branch on the literal with the maximum score
(trang 172). Formally, $W(S) = \sum_p N_p/2^p$; $S_j^i$ is the subset of $S$ in which
$P_j$ occurs positively ($i=T$) or negatively ($i=F$); the rule picks $(i^*, j^*)$
maximising $w(S_j^i)$, ties broken by least index (trang 172). The justification is
counting: $S$ rules out at most $2^n W(S)$ of the $2^n$ valuations, so a light
remainder is likely satisfiable, and $W(S)<1$ *guarantees* satisfiability (trang 172).
Appendix B's Experiment 2 replaces the rule by $m_j = |w(S_j^T) - w(S_j^F)|$ and finds
it comparable but "generally somewhat slower" (trang 182). Naming caveat: the phrase
"Jeroslow–Wang heuristic" does not occur in the paper, which says "the heuristic for
splitting" or "the heuristic of section 3.1" (trang 172, 174).

## Nội dung chi tiết / Detailed content

**Weight (trang 172).** For a clause set $S$, $W(S) = \sum_p N_p/2^p$, $N_p$ = number
of clauses of length $p$; "a clause has length $p$" means $p$ literals. The $2^{-p}$
term is the fraction of all $2^n$ valuations that one length-$p$ clause rules out.
Worked example: $\neg P_1 \vee P_2$ (2), $P_1 \vee \neg P_2 \vee P_3$ (3),
$P_2 \vee P_4$ (2), $P_1 \vee \neg P_3$ (2) give $N_2=3$, $N_3=1$, hence
$W(S) = 3\cdot 2^{-2} + 2^{-3} = 7/8$.

**The subset (trang 172).** For a letter $P_j$ and value $i \in \{T,F\}$, $S_j^i$ is
"that subset of $S$ in which $P_j$ occurs positively, respectively negatively, if
$i=T$, resp. $i=F$". So $S_j^T$ collects exactly the clauses that $P_j := T$
satisfies, and $S_j^F$ those that $P_j := F$ satisfies.

**The rule (trang 172).** "Our heuristic for splitting is to pick $i^*$ and $j^*$ so as
to maximize $w(S_j^i)$", and "the branching variable (letter) will then be $P_{j^*}$";
ties at the maximum are broken by least index. DPLH then sets $P_{j^*} := i^*$.

**Motivation (trang 172).** There are $2^n$ valuations over the $n$ letters of $S$; a
length-$p$ clause rules out exactly $2^{n-p}$, so $S$ rules out at most
$\sum_p n_p 2^{n-p} = 2^n W(S)$. Choosing the maximum $w(S_j^i)$ removes the heaviest
block of clauses and leaves the lightest system.

**Certificate (trang 172).** "Note that when $w(S) < 1$, $S$ must be satisfiable" —
fewer than $2^n$ valuations are ruled out, so one survives. This is also the
hypothesis of the polynomial-time result attributed to [1] for the $m_j$ variant
(trang 182).

**Miniature (trang 173).** $S = \{P_1 \vee P_2 \vee \neg P_3,\ \neg P_2 \vee P_3\}$ has
$n = 3$, $8$ valuations. The length-3 clause rules out $2^{3-3} = 1$ valuation,
$(P_1{=}P_2{=}F, P_3{=}T)$; the length-2 clause rules out $2^{3-2} = 2$, namely
$(T,T,F)$ and $(F,T,F)$. Hence $W(S) = 2^{-3} + 2^{-2} = 3/8 < 1$: satisfiable.
Per-letter values are $w(S_1^T) = w(S_2^T) = w(S_3^F) = 1/8$ and
$w(S_2^F) = w(S_3^T) = 1/4$, so the rule may fix $P_2$ to F or $P_3$ to T.

**Three jobs (trang 172, 174).** The heuristic is simultaneously splitting rule,
subproblem selection rule, and — used iteratively after Mon and before Split —
incumbent finder: "Only if it fails, is subroutine Split entered." The iterative phase
sets one letter, re-enters CC and Mon, sets the next, "until either an incumbent is
found ... or until an inconsistency is encountered. During the iterative use of the
heuristic, there is no backtracking until it is finished" (trang 174).

**Variant (trang 182).** $m_j = |w(S_j^T) - w(S_j^F)|$, take the maximum, set T if
$w(S_j^T) \ge w(S_j^F)$ else F. Credit: [1] shows it finds a satisfying valuation in
polynomial time when $W(S) < 1$ (trang 182). Empirically it loses on the
100×26..30×3 family (e.g. 100×30×3: 41 nodes / 0.212 s versus 18 / 0.119 s) and
roughly ties on the 4-literal families (trang 183, Table 7).

## Công thức & số liệu / Formulas & data

$$W(S) = \sum_p \frac{N_p}{2^p}, \qquad w(S_j^T) = \sum_{\substack{c \in S \\ P_j \in c}} 2^{-|c|}, \qquad w(S_j^F) = \sum_{\substack{c \in S \\ \neg P_j \in c}} 2^{-|c|}.$$

$$(i^*, j^*) \in \arg\max_{j,\; i \in \{T,F\}} w(S_j^i), \qquad j^* = \min\{j : \exists i,\ w(S_j^i) = \max\}.$$

$$\#\{\text{valuations ruled out}\} \le \sum_p n_p\,2^{n-p} = 2^n W(S), \qquad W(S) < 1 \Rightarrow S \text{ satisfiable}.$$

$$m_j = \left| w(S_j^T) - w(S_j^F) \right|, \qquad i^* = \begin{cases} T & w(S_{j^*}^T) \ge w(S_{j^*}^F) \\ F & w(S_{j^*}^F) > w(S_{j^*}^T)\end{cases}$$

## Ngoại lệ & cảnh báo / Exceptions and caveats

- **Naming.** "Jeroslow–Wang heuristic" is later usage; the weight concept itself is
  credited to [1] (Blair and Jeroslow, unpublished notes): "The concept of the 'weight'
  ... and the sets $S_j$, occur in [1]" (trang 173). `[KHÔNG RÕ: how much of §3.1 is new
  versus taken from [1]; [1] is not part of this source]`.
- **Which clause list is scored is implicit.** §3.4 applies the heuristic to the
  current problem after CC and Mon, so lengths are the current, shortened ones
  (trang 174). `[KHÔNG RÕ: no statement on incremental rescoring and no cost analysis]`.
- **"Maximum" vs "minimum weight".** The rule maximises $w(S_j^i)$, while the
  motivation says the letter "can yield a system of minimum weight" (trang 172). They
  agree in intent only: shortening survivors doubles their weight ($2^{-p} \to
  2^{-(p-1)}$), so $w(\text{remainder}) \ne W(S) - w(S_j^i)$ in general (derived
  observation, not stated). Follow the **rule**.
- **Ties.** Only the §3.1 rule specifies a tie-break (least index, trang 172); the
  $m_j$ rule specifies none. `[KHÔNG RÕ: tie-break for the $m_j$ variant]`.
- **$W(S)<1$ is sufficient, not necessary** — satisfiable instances can exceed 1
  (trang 172), so the test cannot be inverted.
- **No approximation guarantee** for the chosen branch exists in the paper.
- **OCR.** The printed weight is garbled as `3  2 -2 + 2 -3`; the unique reading giving
  $7/8$ from $N_2=3, N_3=1$ is $3\cdot 2^{-2} + 2^{-3}$ (trang 172). The per-letter
  values are garbled as `w(S2r)=w(S3 r)=1/8 ... w(Sf)= l/4`; the reconstruction above
  is the unique one consistent with the definitions and with the paper immediately
  naming $P_2{:=}F$ and $P_3{:=}T$ (trang 173). `[KHÔNG RÕ: subscript/superscript
  pairs not individually recoverable]`.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`: §3.1 (trang 172), §3.2 (trang 172–173), §3.4
(trang 174–175), Appendix B Experiment 2 and Table 7 (trang 182–183). Weight credit:
[1], trang 173, 186.

## Chủ đề liên quan / Related topics

- [02_dpl_algorithm.md](02_dpl_algorithm.md) — the Split subroutine this rule fills in.
- [04_dplh_search_and_control.md](04_dplh_search_and_control.md) — iterative use and
  backjumping.
- [05_experiments_results.md](05_experiments_results.md) — Table 7 in context.
- [../../skill_set/implement-jw-branching-heuristic/SKILL.md](../../skill_set/implement-jw-branching-heuristic/SKILL.md).
