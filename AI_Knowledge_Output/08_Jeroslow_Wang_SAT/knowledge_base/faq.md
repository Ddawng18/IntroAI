---
source: Solving_Propositional_Satisfiability_Pro.pdf
topics: [faq, câu hỏi thường gặp, Q&A]
last_processed: 2026-12-10
---

# FAQ — 16 câu hỏi thường gặp / 16 short answers

Each answer is limited to what the paper states, with the page where it states it.

**1. What is DPLH in one sentence?**
DPL (Davis–Putnam in Loveland form) plus one heuristic that supplies the splitting
rule, the subproblem-selection rule and an incumbent-finding phase that substitutes
for the linear relaxation (trang 169, 172, 174).

**2. What is the exact branching heuristic?**
$W(S) = \sum_p N_p/2^p$; for each letter $P_j$ and value $i \in \{T,F\}$ compute
$w(S_j^i)$, the weight of the clauses containing that literal; branch on the
$(P_j, i)$ maximising it, ties broken by least index (trang 172). Full derivation in
[03](topics/03_jeroslow_wang_heuristic.md).

**3. Why $2^{-p}$?**
Because a clause of length $p$ rules out exactly $2^{n-p}$ of the $2^n$ truth
valuations, i.e. a fraction $2^{-p}$. So $W(S)$ bounds the fraction of valuations
ruled out by $S$: at most $2^n W(S)$ (trang 172).

**4. Does the paper maximise or minimise the weight?**
It maximises $w(S_j^i)$ (trang 172). Its motivation sentence calls the result "a
system of minimum weight" because the chosen assignment removes the heaviest block of
clauses, leaving the lightest remainder (trang 172). Implement the $\arg\max$, not
the paraphrase — see [03 §Ngoại lệ](topics/03_jeroslow_wang_heuristic.md).

**5. How are ties broken?**
"Ties at the maximum are broken by least index" (trang 172). No tie-break is given
for the alternative $m_j$ rule of Experiment 2 (trang 182).

**6. Is the heuristic only a branching rule?**
No — it has three jobs: splitting rule, subproblem selection rule, and incumbent
finder (trang 172). §3.4 describes it primarily "from the view that it is an
efficient splitting rule".

**7. How can a list processor replace the linear relaxation?**
The heuristic is run iteratively: it fixes one letter, then CC and Mon run, then it
fixes the next, with no backtracking, until either an incumbent is found (SAT) or
inconsistency is hit (trang 174). That gives BB's incumbent-finding service without
bases and vectors (trang 172).

**8. What does "no backtracking until it is finished" mean practically?**
The whole chain of heuristic fixes is abandoned at once: on failure, control jumps to
the *active problem*, which may be far up the tree, and the branching letter stays
$P_{j^*}$ but is taken in the opposite direction (trang 174–175).

**9. Is DPLH complete?**
Yes. LOOP-II stops with "the original problem is inconsistent" only when the current
problem *is* the original problem, i.e. when every branch is fathomed (trang 181).

**10. Is DPLH polynomial?**
No claim of that kind exists. The linear-time results cover only CC (`DG`) and
monotone fixing (trang 173–174); the search is exhaustive over an NP-complete problem
(trang 176). See [06](topics/06_complexity_and_discussion.md).

**11. So how much faster is it, exactly?**
"Typically about 8 to 10 times faster than APEX IV" on the sizes studied, with the
gap widening on harder instances (trang 180); "more than an order of magnitude" on
the more difficult problems (trang 167). The authors then discount this against a
satisfiability-specific BB code (trang 180).

**12. What could APEX IV not solve?**
400×100×3 (cut off after 406 s at node 748) and 600×100×3 (940 s at node 940) in
Table 1; and — more tellingly — the *satisfiable* 400×50×4 (cut off after 91.971 s at
node 201) and 600×100×4 (456 s at node 618) in Table 2, where DPLH took 0.347 s and
2.140 s (trang 177–178).

**13. Are the test instances realistic?**
No: real-world instances "have evidently not been collected" apart from Horn
clauses in expert systems, and Horn instances were excluded because the Dowling–
Gallier CC is already very efficient there; MIP-derived instances were excluded
because reductions would confound the measurement. All reported instances are
randomly generated non-Horn problems from `XPGE` (trang 176).

**14. Why did DPLH fail on balls and slots?**
Because propositional codes cannot recognize the pigeonhole pattern: at $b = 7$ the
alternative code DPLH-SEQ needed 1439 nodes (3.293 s) and DPLH 2055 nodes (9.601 s),
with an extrapolated 725759 nodes at $b = 10$; storing one memorised lemma would
reduce DPLH-SEQ to $2b - 3$ nodes (trang 185–186). The authors read this as a
limitation of memoryless propositional logic, not of the algorithm (trang 186).

**15. Can I use the $W(S) < 1$ test as a solver shortcut?**
Yes, as a sound sufficient condition for SAT (trang 172), but it is not a decision
procedure: it never says UNSAT, and satisfiable instances can have $W(S) \ge 1$.

**16. What must I not claim from this paper?**
That DPLH is polynomial; that the paper names a "Jeroslow–Wang heuristic" (it does
not; the weight idea is credited to unpublished notes [1], trang 173); that the
heuristic has an approximation guarantee; that the experiments used public benchmarks
or repeated runs; or that "fathomed" is defined (trang 175–176, 181). See
[_analysis_notes.md](_analysis_notes.md) §4 for the full ambiguity list.

## Nguồn gốc / Provenance

`raw/pdf/jeroslow_wang_1990_sat.md`, pages as cited in each answer. Cross-references
point into [topics/](topics/) and [facts_and_data.md](facts_and_data.md).
