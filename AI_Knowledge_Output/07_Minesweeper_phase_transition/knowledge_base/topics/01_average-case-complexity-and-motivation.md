---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [average-case complexity, worst-case vs typical case, SAT phase transition, easy-hard-easy, motivation]
last_processed: 2026-12-10
---

# Topic 01 — Average-case complexity and why a phase transition matters

## Bản đồ tiết mục (Section map)

| Section | Title in source | Pages | What this topic takes from it |
|---|---|---|---|
| §1 | Introduction | trang 1–2 | Motivation, the worst-case/typical-case discrepancy, the SAT analogy, the four contributions |
| §2 (opening) | Worst-Case Complexity: CONSISTENCY and INFERENCE | trang 2–3 | The co-NP-completeness that makes the average case interesting |
| §3 (opening) | Phase Transition | trang 3 | How the transition is framed as a testable empirical claim |

## Tóm tắt (Summary)

Minesweeper is decidable by logical inference only in the worst-case sense that the task is co-NP-complete, yet people play it casually; the paper resolves this tension by borrowing the phase-transition picture from random SAT (trang 1). The authors do not attempt a theorem about typical instances; they build an inference-based solver, measure the empirical fraction α of mines it can flag as a function of mine density ρ, and argue that α collapses in a narrow band of densities while an algorithm-agnostic hardness metric peaks there (trang 1, trang 4–5). The framing yields four claims: an empirical transition, a hardness metric that peaks at it, polynomial-time barriers at the transition, and a discussion of asymptotics (trang 1, trang 2).

## Nội dung chi tiết (Detailed content)

**The discrepancy the paper opens with.** Minesweeper was released by Microsoft with Windows 3.1 and is described as a mode of mindless procrastination, quoted in the paper via a line from *The Office* (trang 1). That popular view sits at odds with complexity theory: in §2 the authors review results showing that playing Minesweeper by logical inference is co-NP-complete [12], that deciding whether a board is consistent with some mine assignment is NP-complete [10], and that the infinite-board version is Turing-complete [9] (trang 1, trang 3).

**The remedy: phase transitions in NP-complete problems.** The paper's stated remedy is the classical theory of phase transitions in NP-complete problems: while such problems are widely believed to be exponentially hard in the worst case, they "can be much easier in typical cases" (trang 1). The representative example is random k-SAT with n literals and c clauses, where the probability p(n,c) that a formula is satisfiable drops sharply to zero once the ratio ℓ = c/n reaches a threshold [8] (trang 1). Friedgut's theorem [7, 6] implies a function ℓ*(n) such that for any ε > 0, as n → ∞, satisfiability probability tends to 1 below (1−ε)ℓ*(n)n and to 0 above (1+ε)ℓ*(n) — equation (1) of the source (trang 1). It is suspected that ℓ*(n) converges to a limiting critical value (trang 1).

**Why this is linked to hardness.** The transition is closely associated with average-case complexity: backtracking-based SAT search requires the largest number of branches when ℓ is near ℓ* [8], and a similar increase in hardness at the transition is observed in other constraint satisfaction problems [1] (trang 2). As long as ℓ is sufficiently separated from ℓ*, SAT is solvable relatively quickly in average cases (trang 2). This is the argumentative template the paper transports to Minesweeper.

**What the paper actually claims.** The abstract commits to four deliverables: (i) showing empirically that Minesweeper exhibits a phase transition analogous to the SAT phase transition, so that above the critical mine density playing by logical inference becomes almost impossible; (ii) using a reduction to Boolean unsatisfiability to characterise hardness and showing that hardness peaks at the transition; (iii) demonstrating algorithmic barriers at the transition for polynomial-time approaches to Minesweeper inference; (iv) commenting on expectations for asymptotic behaviour (trang 1). Correspondingly the body has one section per deliverable — §3 for the transition, §4 for the barriers, §5 for asymptotics (trang 2).

**How the claim is set up to be testable.** Rather than proving anything about a distribution of instances, the paper notes that for intermediate densities Minesweeper "must go from being easily solvable by inference to rarely solvable by inference", and that this claim is simple to test empirically (trang 3). The test uses boards with a single site guaranteed to be labelled zero, in order to remove uncertainty arising from the first move [2], and plays with an inference solver that deduces empty or mined sites one step at a time until the game is won or no inferences are possible (trang 3). The measured quantity is the empirical fraction α of mines flagged by inference, plotted for sizes N = 20, 40, 80 (trang 4).

**Positioning against prior work.** The paper credits [2] for the effective-label bookkeeping and the "naïve single-point" algorithm, [10] for CONSISTENCY, [12] for INFERENCE's co-NP-completeness, and [4] for the easy-hard-easy pattern (trang 2–3, trang 5–6). Its own contribution is the average-case, simulation-and-metric study, not new worst-case theorems.

## Công thức & số liệu (Formulas & data)

| Item | Statement | Page |
|---|---|---|
| SAT ratio | ℓ = c/n for n literals, c clauses | trang 1 |
| Threshold form | p(n,(1−ε)ℓ*(n)n) → 1 and p(n,(1+ε)ℓ*(n)) → 0 as n → ∞ (eq. 1) | trang 1 |
| Empirically observed transition band | 0.2 < ρ < 0.3 | trang 4 |
| Grid sizes measured | N = 20, 40, 80 | trang 4 |
| Games per density per size | 300 | trang 5 |
| Worst-case status | INFERENCE co-NP-complete [12]; CONSISTENCY NP-complete [10] | trang 1, trang 3 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

1. **No formal definition of "average-case complexity" is given.** The paper measures α and GMUS core size empirically but never defines an input distribution over instances, so "average case" here means "typical behaviour under the paper's own sampling" — the game-play distribution depends on the player's strategy (trang 7). [KHÔNG RÕ: whether the authors intend a specific formal distribution for the phrase "average-case complexity"]. Treat this as an editorial reading, not a source claim.
2. **The transition is empirical, not proved.** Section 5 explicitly declines to settle sharpness, and the abstract says "We show empirically" (trang 1, trang 9).
3. **Friedgut's theorem is invoked for SAT and later for hypergraphs**, not for Minesweeper itself; the paper says "We will not prove the existence of a sharp phase transition for inference on random hypergraphs" (trang 1, trang 9).
4. The easy-hard-easy attribution is to [4] (Cheeseman, Kanefsky, Taylor), and the paper says "we clearly see" the pattern — an observation about Figure 3, not a separate measurement (trang 5).

## Nguồn gốc (Provenance)

Raw text: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, lines 10–79 (trang 1–2) and lines 111–167 (trang 3). Original: LIPIcs.FUN.2021.12.pdf, DOI 10.4230/LIPIcs.FUN.2021.12, Article No. 12, pp. 12:1–12:10.

## Chủ đề liên quan (Related topics)

- [Topic 02](02_game-model-and-encoding.md) — the model, definitions and the inference solver used to produce α.
- [Topic 03](03_phase-transition-threshold-result.md) — the measured transition itself.
- [Topic 06](06_asymptotic-behavior-percolation-implications.md) — what can and cannot be said as N → ∞.
- [`../facts_and_data.md`](../facts_and_data.md) — the constant table (N values, 0.2–0.3 band, 300 games).
