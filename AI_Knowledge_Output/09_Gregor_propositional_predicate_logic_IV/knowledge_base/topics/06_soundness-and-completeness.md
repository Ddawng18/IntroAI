---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 19–22
topics: [soundness, completeness, agreement with assignment, counterexample, canonical assignment, model, valid in T]
last_processed: 2026-12-10
---

# 06 — Soundness and completeness of the tableau method

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 19–20 | Agreement of an entry / branch with an assignment v; Lemma (a model agreeing with the root is realised by a branch) + proof; Theorem on soundness `T ⊢ φ ⇒ T |= φ` + proof |
| 21–22 | Lemma: a noncontradictory branch of a finished tableau agrees with `v(p) = 1` iff `Tp` occurs on B, else `0` + proof; Theorem on completeness `T |= φ ⇒ T ⊢ φ` + proof |

## Tóm tắt (Summary)

The last four slides close the loop opened on slide 5. E *agrees* with v if E is `T φ` and `v(φ) = 1`, or E is `Fφ` and `v(φ) = 0`; a branch agrees with v if all its entries do (p. 19). The key lemma: a model v of T agreeing with the root of a tableau τ from T is realised by some branch of τ (p. 19). Soundness follows in three lines — from `T ⊢ φ` and a model v of T falsifying φ one gets a branch agreeing with v, but every branch of a proof is contradictory (p. 20). Completeness needs a second lemma: a noncontradictory branch of a *finished* tableau agrees with the assignment `v(p) = 1` exactly for letters p with `Tp` on the branch (p. 21), which yields a model of T falsifying φ and contradicts validity (p. 22).

## Nội dung chi tiết (Detailed content)

### 6.1 Agreement and the model-extension lemma

Agreement matches the truth value of the formula to the sign (p. 19) and is extended to branches pointwise; it makes "the branch follows the assumption recorded at the root" precise. The lemma is proved by induction over the construction of τ, building branches `Bn` of `τn` with `Bn ⊆ Bn+1`: if `τn+1` appends an axiom `T φ`, the branch already agrees because v models φ; if it appends the atomic tableau of an entry E on `Bn`, agreement of E with v guarantees that one child agrees too. The base case is discharged by checking the twelve schemas of p. 9 — "By considering all atomic tableaux we verify that base of induction holds" (p. 19).

### 6.2 Soundness

Assume `T ⊢ φ`, i.e. a contradictory tableau τ from T with root `Fφ`, and suppose some model v of T makes φ false. Then `Fφ` agrees with v, so by the lemma some branch of τ agrees with v; but every branch of τ contains `T ψ` and `Fψ` for some ψ, which cannot both agree with v (p. 20). The argument starts from a model of T, so this is soundness *from a theory*.

### 6.3 The countermodel lemma

Lemma p. 21 is the only place where the finished condition is used formula by formula: `T (φ ∧ ψ)` forces `T φ` and `T ψ` on B, `F (φ ∧ ψ)` forces `Fφ` or `Fψ` on B, "For other entries similarly as in previous two cases" (p. 21). The assignment is total and maximal-false: every letter without a positive occurrence on B gets 0, which is what the negated cases need.

### 6.4 Completeness

Let φ be valid in T and take an arbitrary finished tableau (e.g. systematic) τ from T with root `Fφ`. If τ were not contradictory, a noncontradictory branch B would exist; the lemma would give v agreeing with B, in particular `v(φ) = 0` from the root `Fφ`; since B is finished it contains `T ψ` for every ψ ∈ T, so v models T — contradicting validity. Hence τ is a proof of φ from T (p. 22). Together with soundness this gives `T ⊢ φ` iff `T |= φ`, the pair of requirements announced on p. 5; completeness is stated for an *arbitrary* finished tableau, systematic tableaux serving only to guarantee one exists (p. 16–17, p. 22).

## Định nghĩa & định lý (Definitions & theorems)

**Definition (agreement, p. 19).** "We say that an entry E agrees with an assignment v, if E = T φ and v(φ) = 1, or E = Fφ and v(φ) = 0. A branch B agrees with v, if every entry on B agrees with v." (p. 19)

**Lemma (p. 19).** "Let v be a model of a theory T that agrees with the root entry of a tableau τ = ∪τn from T . Then τ contains a branch that agrees with v." (p. 19)

**Theorem (soundness, p. 20).** "For every theory T and proposition φ, if φ is tableau provable from T , then φ is valid in T , i.e. T ⊢ φ ⇒ T |= φ." (p. 20)

**Lemma (p. 21).** "Let B be a noncontradictory branch of a finished tableau τ. Then B agrees with the following assignment v. v(p) = { 1 if Tp occurs on B, 0 otherwise" (p. 21)

**Theorem (completeness, p. 22).** "For every theory T and proposition φ, if φ is valid in T , then φ is tableau provable from T , i.e. T |= φ ⇒ T ⊢ φ." (p. 22)

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **`|=` is never defined in this deck**: it appears only inside the two theorems (p. 20, p. 22) and in the reading "valid in T"; the formal definition belongs to an earlier lecture of the series. `[KHÔNG RÕ: định nghĩa hình thức của T |= φ không có trong 22 slide này]`
2. **Both theorems concern the tableau method only**, not the other calculi merely named on p. 5.
3. **Completeness needs a *finished* tableau** — the lemma of p. 21 fails for an unfinished one, since an unreduced entry may leave no branch-level commitment; p. 17 supplies a finished tableau (systematic).
4. **Printing artifacts**: p. 20 reads "a model v of the theory T if which φ is false" (for "in which"); p. 21 prints the assignment as a two-case brace expression whose layout is lost. `[KHÔNG RÕ: cách trình bày ngoặc nhọn của định nghĩa v ở trang 21]`
5. **No compactness, no Herbrand, no resolution** in the 22 slides; König's lemma enters only on p. 18.

## Nguồn gốc (Provenance)

- `raw/pdf/gregor_logic_IV.md`, trang 19–22 (dòng 387–463); header các mục: "Soundness and completeness Soundness" (19–20), "Soundness and completeness Completeness" (21–22).
- Định nghĩa agreement, hai Lemma và hai Theorem chép nguyên văn; phần chứng minh giữ nguyên các bước và trích dẫn của nguồn.

## Chủ đề liên quan (Related topics)

- [05 — Tableau proofs and systematic tableaux](05_tableau-proofs-and-systematic-tableaux.md): các khái niệm reduced / contradictory / finished mà hai định lý dùng.
- [03 — Formal proof systems](03_formal-proof-systems.md): nơi sound/complete được đặt ra như yêu cầu.
- [01 — Horn-SAT and unit propagation](01_satisfiability-horn-sat.md): ngữ nghĩa "satisfiable" mà Observation dựa vào.
- [../../skill_set/use-soundness-and-completeness/SKILL.md](../../skill_set/use-soundness-and-completeness/SKILL.md): quy trình áp dụng hai định lý.
