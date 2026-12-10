---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [FAQ, questions and answers, clarification]
last_processed: 2026-12-10
---

# FAQ — A Phase Transition in Minesweeper

13 questions, each answered only from the source, with the page that supports the answer. Where the source is silent the answer ends with a `[KHÔNG RÕ]` item.

### Q1. What is the paper's one-sentence thesis?
Minesweeper has an empirical phase transition analogous to the SAT phase transition: above a critical mine density it becomes almost impossible to play by logical inference, and hardness peaks at the transition (trang 1).

### Q2. Is that a theorem?
No. The paper says "We show empirically" (trang 1) and leaves the asymptotic question open: the limiting shape "may approach either a discontinuous function … or some curve which interpolates" (trang 9). The only theorems quoted are inherited: CONSISTENCY is NP-complete [10], INFERENCE co-NP-complete [12] (trang 3).

### Q3. What exactly is a Minesweeper board here?
An N × N array with ⌊N²ρ⌋ mines, the rest empty (Definition 1, trang 2): the classic Windows game on a square lattice, with 8-neighbour labels including wrap-around neighbours for edge sites (trang 2).

### Q4. Where is the transition?
"For grids of sizes N = 20, 40, and 80 … α rapidly declines to 0 roughly in the interval 0.2 < ρ < 0.3, and the decline is steeper at higher values of N" (trang 4). No single critical density is given. [KHÔNG RÕ: the numeric value of ρ_c].

### Q5. What is α?
The empirical fraction of mines flagged by inference (trang 4) — how much of the board pure logic settles before the solver stalls. The SAT solver is described as finding "the theoretical maximum fraction of mines which can be flagged by inference" (trang 6).

### Q6. What is measured as hardness?
The size C = |S| of the GMUS core needed to prove one inference: "the number of labeled sites one needs to look at in order to make the inference about the presence or absence of a mine at site β" (trang 5). Its expected maximum over a game is the green curve of Figure 3, strongly peaked at the transition with a peak that grows with N (trang 5).

### Q7. Why is the hardness metric called algorithm-agnostic?
It counts labelled inner-frontier sites in a minimal unsatisfiable subset rather than operations of a particular solver (trang 5), and it lines up with the algorithmic family: C = 1 is exactly the naive single-point rules (trang 6).

### Q8. How does the inference solver work?
Six steps: uncover the guaranteed zero; build both frontiers; assign a variable to each outer site; emit a CNF constraint per inner site from its effective label; test F ∧ x_β and F ∧ ¬x_β, revealing when the first is unsatisfiable and flagging when the second is; stop when all mines are flagged or nothing can be inferred (trang 3–4).

### Q9. How many simulations were run?
Figure 3 averages 300 games at each mine density for each of N = 20, 40, 80, reporting averages and standard errors (trang 5); Figure 4 reports the same kind of average for N = 40 across the SAT solver and 1-, 2-, 3-set search (trang 6).

### Q10. What is k-set search, and how does it relate to the SAT solver?
It generalises naive single-point search: enumerate combinations of up to k inner-frontier constraints with replacement and all sign patterns, and infer a variable when the right-hand side attains the min or max of the left-hand side (equations 5–7, trang 6–7), at cost O(n_inner^k) (trang 6). Any inference it makes is also reachable by a SAT solver limited to core size C ≤ k; the converse is "almost true", failing only for coefficients other than ±1, "which is rare" (trang 7).

### Q11. So do the polynomial-time algorithms fail at the transition?
They fall behind: on N = 40 the k-set algorithms "perform comparably until the phase transition at 0.2 < ρ < 0.3, at which point the SAT solver clearly outperforms k-set search, and moreover the polynomial-time algorithms are stratified by k" (trang 6). This is an empirical barrier, not a lower bound. [KHÔNG RÕ: any proved hardness for the k-set family].

### Q12. Is the transition sharp or coarse?
Undetermined. Coarse is defined via a uniform bound on |ρ dα/dρ| (equation 8, trang 7), but the paper only says the limit "may approach either" shape (trang 9). It argues that inference on random hypergraphs should have a sharp threshold, and declines to prove it (trang 9).

### Q13. Where does ρ ≈ 0.1 come from, and what is it?
From setting the probability that a site has a mine or a nonzero label, 1 − (1−ρ)^9 (equation 9), equal to the 2D square-lattice site-percolation threshold p ≈ 0.59 [13], giving ρ ≈ 0.1 (trang 7). It is a percolation-threshold estimate for frontier geometry, *not* the §3 transition; the authors caution that nearby sites are correlated and check the estimate by Monte Carlo (trang 7–8). Correlations have finite range, so by renormalisation-group arguments they are irrelevant at criticality when dν > 2 [11], and the paper uses this to argue that random Minesweeper instances "sample in a very complicated way from the space of possible INFERENCE problems" (trang 8).

---

**Reproducibility in one line.** The board definition, the six-step solver, the CNF construction, the metrics, the sizes and the trial count are all given, but not the density grid, the SAT backend, the standard-error method, the seed policy, the boundary treatment or any code [KHÔNG RÕ: those six items] (trang 3–9). See [Topic 05](topics/05_simulation-experiments-and-reproducibility.md) and [`_analysis_notes.md`](_analysis_notes.md) §3.

**Related:** [`glossary.md`](glossary.md) for terms, [`facts_and_data.md`](facts_and_data.md) for constants, [`_analysis_notes.md`](_analysis_notes.md) for the full uncertainty list.
