---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [facts, data, constants, equations, complexity, references]
last_processed: 2026-12-10
---

# Facts & Data — A Phase Transition in Minesweeper

Every entry is traceable to a page of LIPIcs.FUN.2021.12.pdf. Nothing here is estimated, interpolated or inferred unless the cell says "editorial reading".

## 1. Constants and headline numbers

| # | Fact | Value | Page |
|---|---|---|---|
| 1 | Number of mines on a board of size N at density ρ | ⌊N²ρ⌋ | trang 2 |
| 2 | Grid sizes used in the main experiment | N = 20, 40, 80 | trang 4 |
| 3 | Games averaged per mine density per grid size | 300 | trang 5 |
| 4 | Reported transition band | 0.2 < ρ < 0.3 | trang 4 |
| 5 | Trend of the decline with N | steeper at higher N | trang 4 |
| 6 | Grid size used for the algorithmic-barrier comparison | N = 40 | trang 6 |
| 7 | k values benchmarked | k = 1, 2, 3 | trang 6–7 |
| 8 | Site-percolation threshold, 2D square lattice | p ≈ 0.59 | trang 7 |
| 9 | Implied percolation density for Minesweeper | ρ ≈ 0.1 | trang 7 |
| 10 | Exponent in the mine-or-nonzero probability | 9 in (1−ρ)^9 | trang 7 |
| 11 | Label neighbourhood size | 8 neighbours (incl. diagonals); wrap-around at edges per Definition 1 | trang 2 |
| 12 | Guaranteed starting information | exactly one site labelled zero | trang 3 |
| 13 | Number of references | 14 | trang 10 |
| 14 | Length of the article | 10 pages, pp. 12:1–12:10 | trang 1 |

## 2. Worst-case complexity results (inherited, not proved here)

| Problem | Statement | Class | Source cited | Page |
|---|---|---|---|---|
| CONSISTENCY | is the instance realisable by some mine assignment? | NP-complete | [10] Kaye | trang 2–3 |
| CONSISTENCY on an infinite board | same, unbounded board | Turing-complete | [9] Kaye | trang 3 |
| INFERENCE | is some covered site forced to be a mine or forced to be safe? | co-NP-complete | [12] Scott, Stege, van Rooij | trang 3 |
| Consequence | if P ≠ NP no polynomial-time algorithm decides INFERENCE for all instances | — | — | trang 3 |

The reduction chain used in the paper: INFERENCE → complement of CONSISTENCY by tentatively assigning each covered site both ways against a CONSISTENCY oracle, hence INFERENCE ∈ co-NP (trang 3); hardness by reduction from UNSAT (trang 3).

## 3. Equations, verbatim

| Eq. | Statement | Page |
|---|---|---|
| (1) | p(n,(1−ε)ℓ*(n)n) → 1 and p(n,(1+ε)ℓ*(n)) → 0 as n → ∞, with ℓ = c/n the clause-to-variable ratio | trang 1 |
| (2) | (¬x_β ∧ x_γ) ∨ (x_β ∧ ¬x_γ) | trang 4 |
| (3) | F_i = (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) | trang 4 |
| (4) | ⋀_{i∈I} F_i ∧ x_β and ⋀_{i∈I} F_i ∧ ¬x_β | trang 4 |
| (5) | a_ij = 1 if inner site i borders outer site j, else 0 | trang 6 |
| (6) | Σ_{j=1}^{n_outer} a_ij x_j = e_i | trang 6 |
| (7) | Σ_{ℓ=1}^{k} (−1)^{b_ℓ} Σ_j a_{i_ℓ j} x_j = Σ_{ℓ=1}^{k} (−1)^{b_ℓ} e_{i_ℓ}, b_ℓ ∈ {0,1} | trang 7 |
| (8) | lim_{N→∞} \|ρ dα(N,ρ)/dρ\| ≤ C ⇒ coarse, else sharp | trang 7 |
| (9) | P(mine or nonzero) = 1 − P(zero) = 1 − (1−ρ)^9 | trang 7 |
| (10) | P(N,ρ) = ∫_0^{p*(N)} f(p; N,ρ) dp | trang 9 |
| (11) | α(N,ρ) ∼ (1/N) Σ_{n=0}^{T(N,ρ)} n(1−P)^n P ∼ (1−P(N,ρ))^{T(N,ρ)} | trang 9 |

## 4. Complexity bounds for the algorithms

| Algorithm | Bound | Page |
|---|---|---|
| Naive single-point [2] | O(n_inner) per instance | trang 6 |
| k-set search | O(n_inner^k) | trang 6 |
| Frontier definitions | n_inner = \|frontier_inner\|, n_outer = \|frontier_outer\| | trang 6 |
| SAT solver with GMUS cores | no bound given; described as finding the theoretical maximum fraction flaggable | trang 6 |
| GMUS extraction tool | MUSer2 [3]; no complexity given | trang 5 |

## 5. Quantitative experimental facts

Boards are random with one guaranteed 0-labelled site (trang 3); a game ends on all-mines-flagged or no-inference (trang 4); α and the maximum GMUS core size are averaged with standard errors over 300 games per (N, ρ) (trang 5); α falls to 0 roughly in 0.2 < ρ < 0.3, steeper for larger N (trang 4); core size is strongly peaked at the transition with a peak growing in N (trang 5); the SAT solver outperforms 1-, 2-, 3-set search and those algorithms stratify by k in that band (trang 6); (k+1)-set beats k-set there in practice (trang 7); cluster sizes are consistent with a threshold near ρ ≈ 0.1 (trang 8); the easy-hard-easy pattern is "first suggested in [4]" (trang 5). Full treatment: [Topic 03](topics/03_phase-transition-threshold-result.md), [Topic 05](topics/05_simulation-experiments-and-reproducibility.md).

## 6. Reference list of the source (14 items, trang 10)

[1] Achlioptas & Coja-Oghlan, *Algorithmic barriers from phase transitions*, FOCS 2008 — hardness rises at transitions in other CSPs. [2] Becerra, *Algorithmic approaches to playing Minesweeper*, Harvard MSc 2015 — effective labels, guaranteed zero, naive single-point. [3] Belov & Marques-Silva, *MUSer2*, JSAT 2012 — GMUS extraction. [4] Cheeseman, Kanefsky & Taylor, *Where the really hard problems are*, IJCAI 1991 — easy-hard-easy. [5] Christensen, *Percolation theory*, 2002 — definition of s_avg. [6] Friedgut, *Hunting for sharp thresholds*, RSA 2005 — sharp-threshold criterion. [7] Bourgain & Friedgut, *Sharp thresholds of graph properties, and the k-SAT problem*, JAMS 1999 — equation (1) and the coarse/sharp framing. [8] Gent & Walsh, *The SAT phase transition*, ECAI 1994 — SAT transition, branching peak near ℓ*. [9] Kaye, *Infinite versions of Minesweeper are Turing complete* — Turing-completeness. [10] Kaye, *Minesweeper is NP-complete*, Math. Intelligencer 2000 — CONSISTENCY NP-completeness, gate gadgets. [11] Saberi, *Recent advances in percolation theory and its applications*, Phys. Rep. 2015 — dν > 2 irrelevance of correlations. [12] Scott, Stege & van Rooij, *Minesweeper may not be NP-complete but is hard nonetheless*, Math. Intelligencer 2011 — INFERENCE co-NP-completeness. [13] Stauffer & Aharony, *Introduction to percolation theory*, 1994 — p ≈ 0.59. [14] Strelniker, Havlin & Bunde, *Fractals and percolation*, 2009 — fractal geometry of clusters.

## 7. What is *not* in the data

No numeric critical density, density grid, error-bar magnitudes, runtime, memory use, solver configuration, code, seeds, value for C in equation (8), or Monte Carlo sample count (trang 4–9) — itemised in [`_analysis_notes.md`](_analysis_notes.md) §3.
