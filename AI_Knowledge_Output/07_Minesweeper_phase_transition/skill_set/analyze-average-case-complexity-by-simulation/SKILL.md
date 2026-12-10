---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [skill, average-case complexity, simulation, threshold location, phase transition measurement]
last_processed: 2026-12-10
---

# Skill — Analyze average-case complexity by simulation

## 1. Mục đích & phạm vi (Purpose & Scope)

Measures how much of an instance a sound inference procedure can settle, as a function of a control parameter, and locates the band where that measure collapses — the procedure used for Minesweeper in LIPIcs.FUN.2021.12 (trang 3–5). Output: a curve α(ρ) with error bars, a located band, and a size-trend check. It converts "problem X is NP-complete, but is it hard in practice?" into a measurement. The source's instantiation: an inference solver that deduces one mine or one safe site at a time, and the empirical fraction α of mines it flags, swept over mine density ρ for boards of N = 20, 40 and 80, averaged over 300 games per point (trang 3–5). In scope: choosing the measured quantity, running the sweep, aggregating, locating the band, reporting without overclaiming. Out of scope: proving a transition exists (the source does not, trang 9) and any asymptotic-sharpness claim.

## 2. Khi nào dùng / không dùng (When to use / When not to use)

**Use when** you have (a) a family controlled by one scalar parameter, (b) a sound but incomplete inference procedure, (c) a need to know where typical instances stop yielding. That is exactly the Minesweeper situation: worst case co-NP-complete (trang 3), yet "specific instances may yield to a polynomial-time approach, and experience suggests that this is the case for sufficiently low mine density" (trang 3).

**Do not use when** you need a worst-case bound, a lower bound against all algorithms, or a critical exponent. Do not use it to claim sharpness: the source leaves that open (trang 7–9). An unsound procedure makes the curve meaningless — the source's solver is sound because each step is a proof by contradiction against a satisfiability check (trang 4).

## 3. Đầu vào & điều kiện tiên quyết (Inputs & Prerequisites)

| Input | Source-defined form | If missing |
|---|---|---|
| Instance family | N × N board, exactly ⌊N²ρ⌋ mines (trang 2) | fix an equivalent counting rule and document it |
| Sizes | N = 20, 40, 80 (trang 4) | pick ≥ 3 spanning at least 4× |
| Parameter grid | not published | choose and publish; the band is 0.1 wide (trang 4) |
| Trials per point | 300 games (trang 5) | ≥ 300, or report the real standard error |
| Randomised start | one site guaranteed to be labelled 0 (trang 3) | implement it, or first-move luck contaminates α |
| Engine | CNF + SAT per step, eq. (2)–(4) (trang 4) | a weaker engine changes α; name it |
| Metric | fraction of mines flagged | keep the denominator explicit |

Prerequisites: a SAT solver, a generator hitting exactly ⌊N²ρ⌋ mines, deterministic seeding, standard-error computation.

## 4. Quy trình thực thi (Procedure)

1. **Define α** as the fraction of the board's mines flagged before the procedure stalls (trang 4); record it per game so the error bar is over games.
2. **Fix the stop rule:** terminate when all mines are flagged or a full pass yields no inference (trang 4). The second condition is what makes α a measure of logic, not luck.
3. **Remove the first-move artefact** by giving one site guaranteed to be labelled zero (trang 3).
4. **Run the sweep:** for each N ∈ {20, 40, 80} and each ρ, play 300 independent games (trang 5); keep one density grid across sizes so curves are comparable.
5. **Record level and difficulty:** level = α; difficulty = the maximum GMUS core size met during the game (trang 5), extracted with MUSer2 or equivalent (trang 5). The two curves together are the evidence — α falling *and* cores peaking.
6. **Aggregate** as mean and standard error per (N, ρ) (trang 5); do not smooth across the band you are locating.
7. **Locate the band** as the smallest interval in which α falls from clearly positive to ≈ 0 — the source reports "roughly in the interval 0.2 < ρ < 0.3" (trang 4). Quote an interval, not a point.
8. **Check the size trend:** steeper decline at larger N (trang 4) and a core-size peak growing with N (trang 5). If absent, you are seeing a solver artefact.
9. **Check easy-hard-easy:** easy below the band, hard in it, trivially easy above it because no inference exists (trang 5).
10. **Report the limits:** finite-N evidence; sharpness untested (trang 9).

## 5. Công thức & tham số (Formulas & Parameters)

| Quantity | Expression | Page |
|---|---|---|
| Mine count | ⌊N²ρ⌋ | trang 2 |
| Effective label | label − flagged neighbours | trang 2 |
| Constraint per inner site | F_i in CNF, e.g. (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) for effective label 1 | trang 4 |
| Inference test | F ∧ x_β unsat ⇒ safe; F ∧ ¬x_β unsat ⇒ mined | trang 4 |
| α | fraction of mines flagged, per game | trang 4 |
| Hardness | C = \|S\|, GMUS core size | trang 5 |
| Defaults | N ∈ {20, 40, 80}; 300 games/point; ρ grid spanning 0.0–0.4 | trang 4–5 |

## 6. Kiểm chứng & tiêu chí thành công (Verification & Success Criteria)

- α decreases in ρ apart from noise, near-maximal at the lowest density and near zero above the band (trang 4).
- A band is reported with its grid step, e.g. "α falls between 0.20 and 0.30 on a 0.02 grid".
- At least two sizes show the predicted steepening (trang 4).
- The core-size curve peaks inside the same band (trang 5) — α alone is insufficient, since a solver that simply runs out of inferences also gives falling α.
- Seeds, grid, trial count, boundary conditions and SAT backend are recorded.
- The report states the transition is empirical and finite-N (trang 1, trang 9).

## 7. Cạm bẫy & cảnh báo (Pitfalls & Warnings)

1. **Denominator drift.** Dividing by "mines remaining" inflates late-game α; the denominator should be the board count ⌊N²ρ⌋ (trang 2, trang 4). [KHÔNG RÕ: the source never writes the ratio out].
2. **Boundary ambiguity.** Definition 1 counts wrap-around neighbours (trang 2), while the Figure 2 caption says no periodic conditions are used there (trang 4). Declare your choice and rerun on the other if it matters.
3. **Too few trials.** 300 games per point still shows visible standard errors (trang 5); fewer cannot resolve a 0.1-wide band.
4. **Hidden engine parameter.** A full SAT check gives "the theoretical maximum fraction of mines which can be flagged by inference" (trang 6); weaker engines give a lower curve and a falsely early transition. Never compare α across engines.
5. **Confusing the two thresholds.** ρ ≈ 0.1 is percolation of frontier geometry (trang 7–8); the α transition is 0.2–0.3 (trang 4).
6. **Reading α as win rate.** α measures how much logic settles; the source never reports win rates.
7. **Inventing ρ_c.** Only a band is published (trang 4, trang 9).
8. **Broken stall condition.** Without exact "no inference" detection the loop probes the same frontier forever.

## 8. Ví dụ áp dụng (Worked Example)

N = 40, ρ from 0.10 to 0.35 step 0.05, 300 games per point. Per game: place ⌊1600ρ⌋ mines (trang 2), guarantee one 0-labelled site (trang 3), loop — reveal it, build both frontiers, emit one CNF constraint per inner-frontier site from its effective label (trang 4), and for each outer-frontier variable test F ∧ x_β and F ∧ ¬x_β, revealing on the first unsat and flagging on the second (trang 4); stop on all-flagged or no-inference (trang 4). Record α and the maximum core size, aggregate to mean ± SE, read the band. Expected: α maximal at 0.10, substantial at 0.20, in free fall through 0.20–0.30, ≈ 0 at 0.35, with the core curve peaking inside the fall (trang 4–5). Repeat at N = 80 and confirm a steeper fall (trang 4).

## 9. Biến thể & mở rộng (Variants & Extensions)

- **Swap the dependent variable** to maximum core size; its peak is easier to read than the α knee (trang 5).
- **Swap the engine**: replace the SAT oracle by k-set search for k = 1, 2, 3 and watch the curves stratify near the band (trang 6–7) — a check that α tracks engine strength.
- **Swap to geometry**: measure the average cluster size of "mine or nonzero label" sites against ρ, as in the source's ρ ≈ 0.1 estimate (trang 7–8).
- **Other games**: the protocol is parameter-agnostic.

## 10. Truy vết nguồn (Source Traceability)

| Step | Anchor |
|---|---|
| α and stop rule | trang 3–4 (solver steps 1–6) |
| Guaranteed zero | trang 3 |
| Board model, mine count | trang 2 |
| CNF constraints, SAT tests | trang 4 (eq. 2–4) |
| 300 games, standard errors | trang 5 (Figure 3 caption) |
| Band 0.2 < ρ < 0.3, steeper for larger N | trang 4 |
| Core-size peak, easy-hard-easy | trang 5 |
| Open asymptotic question | trang 9 |

Raw signpost: `knowledge_base/raw/pdf/dempsey_guinn_2021_phase_transition.md`.

## 11. Chủ đề & skill liên quan (Related Topics & Skills)

- [Topic 03 — The main result: a transition in the band 0.2 < ρ < 0.3](../../knowledge_base/topics/03_phase-transition-threshold-result.md)
- [Topic 05 — The simulation experiments and what is reproducible](../../knowledge_base/topics/05_simulation-experiments-and-reproducibility.md)
- [Skill: design-phase-transition-experiment](../design-phase-transition-experiment/SKILL.md) — settle sizes, grid and metrics first.
- [Skill: reduce-inference-to-unsat-and-measure-core-hardness](../reduce-inference-to-unsat-and-measure-core-hardness/SKILL.md) — builds the solver and the core metric consumed here.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — the constants above.

**Editorial note.** Steps 4 (grid) and 6 (no smoothing) are compiler recommendations; the source fixes the 300-game count and the standard errors (trang 5) but publishes neither the grid nor the aggregation method.
