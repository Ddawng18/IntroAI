---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [analysis notes, editorial decisions, gaps, uncertainties, extraction quality]
last_processed: 2026-12-10
---

# Analysis Notes — editorial record

## 1. Method

Compiled from one artefact: `raw/pdf/dempsey_guinn_2021_phase_transition.md`, a page-marked (`## [trang N]`, 1-based) pypdf extraction of a 10-page article whose text layer is complete on every page (`_inventory.md` §2). I read all 517 lines. Structure: Abstract + §1 + §2 Worst-Case Complexity + §3 Phase Transition + §4 Algorithmic Barriers + §5 Asymptotic Behavior + 14 references (trang 1–10). One topic file per coherent unit; §3 is split across Topics 02 (model/encoding), 03 (result) and 05 (protocol) because it carries three separable things.

## 2. Extraction quality and artefacts

1. **All numbers survive**: 0.2 < ρ < 0.3, N = 20/40/80, 300 games, p ≈ 0.59, ρ ≈ 0.1, dν > 2, ⌊N²ρ⌋, 1 − (1−ρ)^9 (raw lines 255, 273, 385–388, 408, 85) — no OCR repair needed.
2. **Figures give captions only.** Plot values are absent; Figure 2's board labels leak as loose digit lines (raw lines 173–232) and are used nowhere.
3. **Equations are linearised** (e.g. raw lines 261–266, 461–470). Every equation here was re-set by hand; equation numbers (1)–(11) are the source's own.
4. **Typography is lost**: subscripts (x_β, e_i, a_ij, n_inner, n_outer, p_m), the script ℓ, ligatures ("satisﬁable"). Subscripts are normalised to `_` notation; quoted wording and spelling are restored silently but never changed.

## 3. Complete list of `[KHÔNG RÕ]` items

Eighteen gaps, each of which is marked `[KHÔNG RÕ: …]` in the file where it matters; this table is the canonical list, so a reader who finds a marker elsewhere can look it up here.

| # | Item | Why unknown | Best reading offered |
|---|---|---|---|
| 1 | Value of the critical density ρ_c | paper only states 0.2 < ρ < 0.3 (trang 4) | treat the band as the result |
| 2 | The density grid sampled | never listed (trang 5) | must have been coarse enough to report only a 0.1-wide band |
| 3 | Magnitudes of the standard errors | Figure 3 only (trang 5) | not recoverable |
| 4 | How standard errors were computed | not stated (trang 5) | assume across games within a density |
| 5 | Form of α's normalisation | not written (trang 3–4) | ⌊N²ρ⌋, the mine count of Definition 1 |
| 6 | Identity/configuration of "the SAT solver" | not stated (trang 6) | reference [3] is only cited for MUS extraction |
| 7 | Whether the N-runs use periodic boundaries | Definition 1 says wrap-around (trang 2); Figure 2 caption says no periodic conditions (trang 4) | undecidable from the text — declare your choice |
| 8 | How the guaranteed zero is constructed | not stated (trang 3) | re-draw or post-select; affects the exact mine count |
| 9 | Meaning of "grouped" in GMUS | only minimality is defined (trang 5) | an MUS over grouped/clustered constraints as MUSer2 defines them |
| 10 | Definition of "average-case complexity" as used in the title/abstract | no input distribution is specified (trang 1) | operational: typical behaviour under the paper's sampling |
| 11 | The constant C in equation (8), and any estimate of |ρ dα/dρ| | never given (trang 7) | cannot check coarse vs sharp numerically |
| 12 | Whether the nine in (1−ρ)^9 counts the site itself | not derived (trang 7) | 3×3 block = site + 8 neighbours, consistent with Definition 1 |
| 13 | Sample size and lattice size of the Figure 5 Monte Carlo | not stated (trang 7–8) | unknown precision of the ρ ≈ 0.1 check |
| 14 | Numeric percolation threshold measured for Minesweeper | text says "roughly the correct location" (trang 8) | only ρ ≈ 0.1 is quotable |
| 15 | Values/parametrisation of p*(N) and f(p; N,ρ) | model is qualitative (trang 9) | no fit is reported |
| 16 | Distribution of the integer label on a hyperedge under μ | only p_m independence is given (trang 9) | unspecified |
| 17 | Absolute runtimes, memory, hardware | absent (trang 4–8) | cost of a 300-game sweep is unknown |
| 18 | Number of uncovered sites at the start, beyond the guaranteed zero | not stated (trang 3) | one site revealed |

## 4. Editorial decisions

1. **Every factual sentence is page-anchored** with `(trang N)`, and every claim the source numbers is named (eq. 4, Definition 2) so it can be re-checked mechanically.
2. **No numeric synthesis.** Nothing was averaged, extrapolated or re-derived — in particular no ρ_c point estimate, no error-bar widths, no runtime estimates.
3. **"Algorithmic barriers" is reported as argued, not proved** (topics 04 and 05): the barrier is the C ≤ k inclusion plus the observed core-size peak (trang 6–7).
4. **ρ ≈ 0.1 is kept separate from the phase transition.** The paper uses it for percolation of frontier geometry (trang 7–8); conflating it with the 0.2–0.3 band would be a reading error, so the KB states the distinction twice ([Topic 06](topics/06_asymptotic-behavior-percolation-implications.md); FAQ Q13).
5. **Quotes are verbatim**, occasionally truncated with "…" where the remainder is redundant; truncation never changes the claim. Skills add only procedural scaffolding, labelled in each skill's §11 and in [`../skill_set/_skill_coverage.md`](../skill_set/_skill_coverage.md) §3.

## 5. Internal consistency checks run on this KB

- **Band / sizes / trials:** 0.2 < ρ < 0.3, N = 20, 40, 80 (Figure 3) and N = 40 (Figure 4), 300 games per (N, ρ) — quoted identically in README, index, topics 01–06, FAQ and facts.
- **Equation numbers:** (1) trang 1; (2)–(4) trang 4; (5)–(6) trang 6; (7)–(9) trang 7; (10)–(11) trang 9.
- **Definitions:** Definition 1 (board/instance/moves) and Definition 2 (effective label), both trang 2.
- **Attributions:** NP-complete [10], co-NP-complete [12], Turing-complete [9]; only the source's own 14 references are cited, by source numbering.

## 6. Coverage judgement

The paper contains **no proof of its own** — no lemma or theorem is stated and proved in the body. Its formal content is the two inherited complexity results (trang 3) plus the C ≤ k inclusion argument (trang 7). Topic 04 therefore documents "theorems and barrier arguments" as exactly what they are, rather than manufacturing a proof structure the source lacks. Likewise the source has no pseudocode beyond the six numbered steps (trang 3–4); the skills reconstruct the procedure from those steps plus equations (2)–(7), and say so.

The five most load-bearing items, all preserved verbatim in [`facts_and_data.md`](facts_and_data.md): the 0.2 < ρ < 0.3 band (trang 4), N = 20/40/80 with 300 games (trang 4–5), C = |S| (trang 5), O(n_inner^k) (trang 6), and 1 − (1−ρ)^9 with p ≈ 0.59 giving ρ ≈ 0.1 (trang 7).
