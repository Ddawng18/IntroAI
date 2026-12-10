---
source: LIPIcs.FUN.2021.12.pdf (Dempsey & Guinn, "A Phase Transition in Minesweeper", FUN 2021)
topics: [skill, CNF reduction, UNSAT, GMUS core, hardness metric, k-set search benchmark]
last_processed: 2026-12-10
---

# Skill — Reduce inference to UNSAT and measure core hardness

## 1. Mục đích & phạm vi (Purpose & Scope)

Builds the Boolean formula that certifies what is forced in a partially revealed instance, extracts the minimal unsatisfiable subset witnessing each inference, and uses that subset's size as a solver-independent hardness measure — the machinery of eq. (2)–(7) and of Figure 3's green curve (trang 4–7). Three artefacts: (i) a CNF encoding of the frontier; (ii) for each deducible site, a proof by contradiction whose witness is a GMUS core; (iii) the number C = |S| of labelled sites the witness needed — the paper's hardness metric (trang 5). The skill also benchmarks the polynomial-time approximation (k-set search) against the exact answer, since any inference reachable by k-set search is reachable by a SAT solver limited to C ≤ k (trang 7). Out of scope: playing whole boards, game AI, probability estimates of mine locations.

## 2. Khi nào dùng / không dùng (When to use / When not to use)

**Use when** you need hardness that does not depend on a solver's heuristics: C "roughly indicates the number of labeled sites one needs to look at in order to make inferences" (trang 5). Also use it to decide which k is worth implementing — in 0.2 < ρ < 0.3 "a Minesweeper player would benefit substantially from using (k+1)-set search over k-set search" (trang 7).

**Do not use when** the constraints are not local cardinality sums (each labelled site must become one formula over its covered neighbours, trang 4), or when you only need the answer rather than the witness — a plain SAT call is cheaper than MUS extraction. Note that the full problem is co-NP-complete (trang 3): this skill measures, it does not decide all instances.

## 3. Đầu vào & điều kiện tiên quyết (Inputs & Prerequisites)

| Input | Form | Anchor |
|---|---|---|
| Board with some sites uncovered | N × N, ⌊N²ρ⌋ mines, labels = neighbouring mine counts | trang 2 |
| Flags | each subtracts 1 from neighbours' labels → effective label | trang 2 |
| Outer frontier | covered sites bordering uncovered → Boolean variables | trang 3–4 |
| Inner frontier | uncovered sites bordering covered → one constraint each | trang 3–4 |
| SAT solver | called twice per candidate site (x_β and ¬x_β) | trang 4 (eq. 4) |
| MUS extractor | the source uses MUSer2 [3] | trang 5 |

Prerequisites: CNF emission, a solver with unsat-core or deletion-based MUS support, and a cost budget — extraction calls the solver many times.

## 4. Quy trình thực thi (Procedure)

1. **Freeze the frontier:** covered sites bordering uncovered ones go to `frontier_outer`; uncovered sites bordering covered ones go to `frontier_inner` (trang 3).
2. **Variable per covered site:** x_β true iff the outer-frontier site holds a mine (trang 4).
3. **Compute effective labels:** label minus flagged neighbours (trang 2).
4. **Emit one formula per labelled site:** effective label e over m covered neighbours means "exactly e of m are true". The source's case — effective label 1 over two sites — is (¬x_β ∧ x_γ) ∨ (x_β ∧ ¬x_γ) (eq. 2), in CNF (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) (eq. 3, trang 4).
5. **Conjoin:** F = ⋀_{i∈I} F_i over the inner-frontier index set I (trang 4).
6. **Test both polarities:** if F ∧ x_β is unsatisfiable, β is safe (reveal); else if F ∧ ¬x_β is unsatisfiable, β holds a mine (flag) (trang 4).
7. **Extract the witness:** shrink the used constraints to a GMUS — S ⊆ I with ⋀_{i∈S} F_i ∧ x_β unsatisfiable and every proper subset S′ ⊊ S satisfiable (trang 5).
8. **Record C = |S|**, and keep the per-game maximum — that is the green curve of Figure 3 (trang 5).
9. **Run the k-set arm:** enumerate combinations of up to k constraint vectors with replacement and signs (−1)^{b_ℓ} ∈ {±1} (eq. 7), inferring a variable when the right-hand side equals the min or max of the left-hand side (trang 7); cost O(n_inner^k) (trang 6).
10. **Report** the C distribution per density and the k at which the polynomial arm stops matching the exact answer.

## 5. Công thức & tham số (Formulas & Parameters)

| Quantity | Expression | Page |
|---|---|---|
| Constraint set | F = ⋀_{i∈I} F_i | trang 4 |
| Inference test | F ∧ x_β unsat ⇒ safe; F ∧ ¬x_β unsat ⇒ mined (eq. 4) | trang 4 |
| CNF, effective label 1 over two sites | (x_β ∨ x_γ) ∧ (¬x_β ∨ ¬x_γ) (eq. 3) | trang 4 |
| Incidence | a_ij = 1 iff inner site i borders outer site j (eq. 5) | trang 6 |
| Linear constraint | Σ_j a_ij x_j = e_i (eq. 6) | trang 6 |
| Combination rule | Σ_ℓ (−1)^{b_ℓ} Σ_j a_{i_ℓ j} x_j = Σ_ℓ (−1)^{b_ℓ} e_{i_ℓ} (eq. 7) | trang 7 |
| Hardness | C = \|S\| | trang 5 |
| Costs | O(n_inner) single-point; O(n_inner^k) k-set | trang 6 |

## 6. Kiểm chứng & tiêu chí thành công (Verification & Success Criteria)

- **Soundness:** every reveal/flag is backed by an unsatisfiable formula; nothing accepted heuristically (trang 4).
- **Minimality:** dropping any single constraint from S makes it satisfiable again (trang 5). Test it — a non-minimal core inflates C.
- **Single-point regression:** at C = 1 the inferences must coincide exactly with the naive rules (label 0 ⇒ neighbours safe; label = number of covered neighbours ⇒ neighbours mined) (trang 6). Cheapest regression test available.
- **Monotone completeness:** the exact solver's α ≥ any k-set arm's α at the same ρ, by the C ≤ k inclusion (trang 7).
- **Frontier bookkeeping:** the number of outer-frontier sites equals the number of Boolean variables in F (trang 4).

## 7. Cạm bẫy & cảnh báo (Pitfalls & Warnings)

1. **Stale effective labels.** Recompute after every flag (trang 2); raw labels produce unsatisfiable constraints and bogus inferences.
2. **Testing one polarity only.** The logic is two-sided — unsat with x_β ⇒ safe, unsat with ¬x_β ⇒ mined (trang 4); one-sided testing halves the inferences.
3. **Testing F alone.** F is satisfiable for consistent instances; the deduction comes from conjoining the tentative assignment (eq. 4, trang 4).
4. **Assuming the converse of C ≤ k.** It is "almost true", failing for combinations with coefficients other than ±1, "which is rare" (trang 7). [KHÔNG RÕ: how rare, and whether any bound exists].
5. **Averaging core sizes.** The published metric is the expected *maximum* per game (trang 5); averaging changes the curve's shape.
6. **Extractor cost.** Unreported in the source (trang 5); budget many solver calls per inference. [KHÔNG RÕ: cost per extraction].
7. **Boundary convention.** Wrapping changes frontier shape (wrap-around in Definition 1, trang 2; non-periodic in Figure 2, trang 4) and changes C near the transition.
8. **Arbitrary coefficients.** k-set search uses ±1 only (eq. 7, trang 7); general integer coefficients turn it into a different algorithm and void the O(n_inner^k) claim.

## 8. Ví dụ áp dụng (Worked Example)

At a moderate density, take the Figure 2 situation: for every covered site both F ∧ x_β and F ∧ ¬x_β are satisfiable, so no inference exists and the game stalls — α stops rising on that board (trang 4). At low density most labelled sites have effective label 0 or equal to their covered-neighbour count, so each yields a core of size 1 (trang 6) and naive rules agree with the exact solver. At ρ ≈ 0.25 the exact solver still infers, but the cores are large — the expected maximum core size is at its peak and grows with N (trang 5). Running 1-, 2- and 3-set search on the same boards reproduces the stratification: identical at low ρ, separated in the band, ordered by k (trang 6). Size-1 cores at low density, large cores in the band, k-stratification within it — that triple is the acceptance test for a correct implementation.

## 9. Biến thể & mở rộng (Variants & Extensions)

- **Hypergraph generalisation:** replace the incidence matrix of eq. (5) with an arbitrary hypergraph and integer labels in 0..|e| (trang 8–9); the same pipeline extracts cores, and hardness becomes "is any vertex forced?" (trang 8).
- **Stronger polynomial families:** bounded-coefficient combinations or clause learning on the same CNF; the C ≤ k inclusion no longer applies, so benchmark instead of assuming (trang 7).
- **Whole-game hardness:** track the maximum C over the game rather than per inference, to reproduce the published curve (trang 5).
- **Other counting games:** any instance whose constraints are local cardinality sums admits the identical encoding.

## 10. Truy vết nguồn (Source Traceability)

| Step | Anchor |
|---|---|
| Frontier definitions | trang 3 (steps 2–3) |
| Definition 1, mine count, labels | trang 2 |
| Definition 2, effective label | trang 2 |
| CNF construction, eq. (2)–(3) | trang 4 |
| Two-sided test, eq. (4) | trang 4 |
| GMUS definition, C = \|S\| | trang 5 |
| MUSer2 | trang 1, trang 5 |
| Eq. (5)–(7), O(n_inner^k) | trang 6–7 |
| C ≤ k inclusion and near-converse | trang 7 |
| Hypergraph abstraction | trang 8–9 |

Raw signpost: `knowledge_base/raw/pdf/dempsey_guinn_2021_phase_transition.md`.

## 11. Chủ đề & skill liên quan (Related Topics & Skills)

- [Topic 02 — The game model, the frontiers, and the reduction to Boolean formulas](../../knowledge_base/topics/02_game-model-and-encoding.md)
- [Topic 04 — Theorems, barrier arguments, and the k-set search family](../../knowledge_base/topics/04_hardness-metric-and-algorithmic-barriers.md)
- [Skill: analyze-average-case-complexity-by-simulation](../analyze-average-case-complexity-by-simulation/SKILL.md) — consumes the α and C measurements produced here.
- [Skill: design-phase-transition-experiment](../design-phase-transition-experiment/SKILL.md) — decides how many boards to run.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — GMUS, effective label, frontier.

**Editorial note.** Steps 8 and 10 (per-game maximum, reporting the divergence k) follow the published metrics (trang 5–6) but are compiler-chosen formats; the C = 1 regression test in §6 is derived from the source's remark that single-point inferences occur "precisely when C = 1" (trang 6).
