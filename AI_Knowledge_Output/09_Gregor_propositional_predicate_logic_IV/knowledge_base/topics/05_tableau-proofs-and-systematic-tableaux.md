---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 13–18
topics: [reduced entry, contradictory branch, finished branch, tableau proof, tableau refutation, systematic tableau, König's lemma, finiteness of proofs]
last_processed: 2026-12-10
---

# 05 — Tableau proofs, systematic tableaux and finiteness

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 13–15 | reduced / contradictory / finished; tableau proof (`T ⊢ φ`) and refutation (`T ⊢ ¬φ`); three worked examples |
| 16–17 | Systematic construction (4 steps); Proposition "Every systematic tableau is finished" + proof |
| 18 | Proposition: contradictory tableau ⇒ contradictory finite prefix (König's lemma); Corollary: a systematic proof is finite |

## Tóm tắt (Summary)

Slides 13–18 turn the raw tree definition into a proof system. An entry is *reduced* on a branch if it already occurs there as the root of an atomic tableau; a branch is *contradictory* if it contains `T φ` and `Fφ`; it is *finished* if it is contradictory, or all its entries are reduced and it contains `T φ` for every axiom φ of T. A *tableau proof* of φ from T is a contradictory tableau from T with root `Fφ`, written `T ⊢ φ`; a refutation has root `T φ` and gives `T ⊢ ¬φ` (p. 13). The *systematic* construction removes the freedom of the definition (p. 16): every systematic tableau is finished (p. 17) and every contradictory tableau has a contradictory finite prefix, so a systematic proof is finite (p. 18).

## Nội dung chi tiết (Detailed content)

### 5.1 The five local notions

Contradictory implies finished, so a proof never needs further expansion. For a noncontradictory branch the finished condition has two conjuncts — all entries reduced **and** all axioms present — so a fully expanded branch missing some `T φ` is not finished yet. Reduction is branch-local, which is why the systematic rule reduces an entry on *every* noncontradictory branch through it. A proof of φ from T differs from a general tableau from T only in the restricted root `Fφ` (p. 13, p. 16).

### 5.2 The three examples

Slide 14 works from `T = ∅`: (a) the tree with root `T ((p → q) ↔ (p ∧ ¬q))`, annotated "`F (¬p ∧ ¬q)` not reduced on B1, B1 contradictory, B2 finished, B3 unfinished"; (b) a refutation of `φ = (p → q) ↔ (p ∧ ¬q)`, i.e. `⊢ ¬φ` (p. 14). Slide 15 gives (a) a proof of ψ from `T = {φ, φ → ψ}`, so `T ⊢ ψ`; and (b) a finished tableau with root `Fp0` from the infinite theory `T = {pn+1 → pn | n ∈ N}`, whose leftmost noncontradictory branch is infinite and gives the only model of T in which `p0` is false (p. 15) — which is why finished does not imply finite.

### 5.3 Systematic construction and finiteness

Fix a root entry R and an enumeration `T = {φ0, φ1, …}`; start with the atomic tableau for R as `τ0`, then repeat: pick the leftmost entry in the smallest possible level not reduced on some noncontradictory branch through it (step 2); append its atomic tableau to every noncontradictory branch through it (step 3); append `T φn` to every noncontradictory branch not yet containing it (step 4). The result is `τ = ∪τn` (p. 16): the free choices become a priority order — level, leftmost, then the axiom enumeration.

Proposition p. 17 is proved by fairness: a noncontradictory branch of the union is noncontradictory on its prefixes, an unreduced entry would eventually be chosen at step (2) since only finitely many entries lie above it, and step (4) puts every φn on every noncontradictory branch. For Proposition p. 18, the set S of nodes without a contradictory pair among their predecessors is finite by König's lemma, else the subtree induced by S would contain an infinite branch and τ would not be contradictory; beyond some level m every node has a contradictory pair above it, so any `τn` agreeing with τ up to level m+1 has all branches contradictory. A systematic proof is therefore finite, because only noncontradictory branches are extended (Corollary, p. 18).

## Định nghĩa & định lý (Definitions & theorems)

**Definitions (p. 13).** "Let E be an entry on a branch B in a tableau τ from T . We say that E is reduced on B if it occurs on B as a root of an atomic tableau, i.e., it was already expanded on B during the construction of τ, B is contradictory if it contains entries T φ and Fφ for some proposition φ, B is finished if it is contradictory, or every entry on B is already reduced on B and for every axiom φ of T , B contains the entry T φ, τ is contradictory if every branch in τ is contradictory, τ is finished if every branch in τ is finished." (p. 13)

**Definition (tableau proof / refutation, p. 13).** "A tableau proof of φ from T is a contradictory tableau from T with the root Fφ. If it exists, φ is tableau provable from T , denoted by T ⊢ φ. Similarly, a tableau refutation of φ from T is a contradictory tableau from T with the root T φ. It it exists, φ is tableau refutable from T , i.e. T ⊢ ¬φ." (p. 13)

**Proposition (p. 17).** "Every systematic tableau is finished." (p. 17)

**Proposition (p. 18).** "For every contradictory tableau τ = ∪τn there is some n such that τn is a contradictory finite tableau." (p. 18)

**Corollary (p. 18).** "If a systematic tableau (from a theory) is a proof, it is finite." (p. 18)

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Finished does not mean finite** — the condition is local, per branch; p. 15(b) is finished but has an infinite branch. Only *proofs* are guaranteed finite, and only for systematic tableaux (p. 18).
2. **Slide 14's branch annotation cannot be reconstructed**: the tree is printed as a flat list of entries, so which sub-tree is `B1`, `B2`, `B3` is not visible. `[KHÔNG RÕ: ánh xạ B1/B2/B3 → nhánh cụ thể ở trang 14]`
3. **Subscripts are flattened by extraction**: `T = {pn+1 → pn | n ∈ N}` is read `p_{n+1} → p_n`, and `Fp0` is `F p₀`. `[KHÔNG RÕ: chỉ số dưới bị làm phẳng]`
4. **König's lemma is invoked without proof** (p. 18).

## Nguồn gốc (Provenance)

- `raw/pdf/gregor_logic_IV.md`, trang 13–18 (dòng 247–385); header các mục: "Tableau method Proof" (13–15), "Tableau method Systematic tableaux" (16–18).
- Định nghĩa, hai Proposition và Corollary chép nguyên văn; chứng minh tóm lược nhưng giữ bước lập luận của nguồn. "It it exists" (p. 13) là lỗi in cho "If it exists".

## Chủ đề liên quan (Related topics)

- [04 — Tableaux, entries and atomic tableaux](04_tableau-method-tableaux-and-atomic-tableaux.md): định nghĩa tableau và 12 schema mở rộng.
- [06 — Soundness and completeness](06_soundness-and-completeness.md): hai định lý nối `⊢` với `|=`.
- [../../skill_set/build-tableau-proof/SKILL.md](../../skill_set/build-tableau-proof/SKILL.md): quy trình dựng chứng minh tableau.
