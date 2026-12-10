---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [at-least-k, exactly-k, duality, complementation, scope limits]
last_processed: 2026-12-10
---

# At-least-k, exactly-k và tính đối ngẫu (At-least-k, exactly-k and duality)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 1 | Abstract | "at most (resp. at least) $k$ out of $n$ propositional variables are true" |
| 1 | §1 Introduction | Same phrase in the definition of Boolean cardinality constraints |
| 1–2 | §1–§2 | The only encoded form is $\le_k(x_1,\dots,x_n)$; no $\ge_k$ clause set appears |
| 2 | Definition 1 | Correctness contract quantified over *all* assignments $\alpha$ — the property that makes complementation sound |
| 5 | §4, lower bound | Bound stated for $0\le k<n-1$, i.e. the $k=n-1$ case is excluded |

## Tóm tắt (Summary)

The paper announces both directions — "formulae expressing that at most (resp. at least) $k$ out of $n$ propositional variables are true" (trang 1) — but every clause set in the five pages encodes the at-most form: $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ and $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ are both "a clausal encoding of $\le_k(x_1,\dots,x_n)$" (trang 3, 4). No at-least-$k$ and no exactly-$k$ clause set is written down. This topic states that scope limit precisely, then records the two standard reductions that a reader will need — clearly labelled as *derived beyond the paper*, not as content of the paper.

The two reductions are elementary: $\ge_k$ is at-most-$(n-k)$ over negated variables, and exactly-$k$ is the conjunction of at-most-$k$ and at-least-$k$. Both are consequences of Definition 1's universal quantification over assignments (trang 2), but the paper neither states nor uses them. `[KHÔNG RÕ: bài không trình bày mã hoá cho ≥k hay =k]`

## Nội dung chi tiết (Detailed content)

**What the paper actually says.** The phrase "(resp. at least)" occurs twice, in the abstract and in the introduction's definition sentence (trang 1). After that the paper works exclusively with $\le_k$: the naive encoding excludes $(k+1)$-subsets (trang 1), the sequential counter saturates a unary sum at $k$ (trang 2), the parallel counter compares its binary count against $k$ (trang 4). The abstract's own summary lists "two novel encodings" without distinguishing the two directions (trang 1). So: **at-least-$k$ is in scope rhetorically, out of scope technically.**

**Why the omission is not fatal.** Four facts make the at-most encoding reusable:

1. Definition 1 quantifies over *all* assignments $\alpha:\{x_1,\dots,x_n\}\to\mathbb{B}$ (trang 2), so an encoding is correct on every input, in particular where many variables are true.
2. $\ge_k(x_1,\dots,x_n)$ holds exactly when at most $n-k$ of $x_1,\dots,x_n$ are false.
3. $\le_{k'}$ over the literals $\neg x_i$ therefore encodes $\ge_{n-k'}$.
4. Substituting $\neg x_i$ for $x_i$ is a literal-level operation that preserves clause count and auxiliary-variable count.

**Derived reduction 1 — at-least-$k$** *(this KB's derivation, not printed in the paper)*:

$$\ge_k(x_1,\dots,x_n)\ \equiv\ \le_{n-k}(\neg x_1,\dots,\neg x_n)$$

Applying $\mathrm{LT}^{\mathrm{SEQ}}_{n,k'}$ with $k'=n-k$ gives $2n(n-k)+n-3(n-k)-1$ clauses and $(n-1)(n-k)$ auxiliary variables, by direct substitution into the closed form on page 2. This exposes an asymmetry the paper never states: the at-most encoding is cheap for small $k$ and expensive for large $k$, so its dual is cheap for *large* $k$ and expensive for small $k$ — neither form is uniformly cheap. `[KHÔNG RÕ: bài không bàn chi phí của dạng đối ngẫu]`

**Derived reduction 2 — exactly-$k$** *(this KB's derivation; `[KHÔNG RÕ: bài không đề cập ràng buộc đúng k]`)*:

$$=_{k}(x_1,\dots,x_n)\ \equiv\ \le_k(x_1,\dots,x_n)\ \wedge\ \ge_k(x_1,\dots,x_n)$$

The straightforward encoding is the union of two at-most clause sets, one over $x_i$ and one over $\neg x_i$, **with disjoint auxiliary variable names** (otherwise the two counters would share digits and the conjunction would be wrong). Clause count is the sum of the two closed forms; auxiliary-variable count likewise.

**Where the paper *does* touch the boundary.** The lower-bound claim is restricted: "for all $n\in\mathbb{N}$ and all $k$ with $0\le k<n-1$, each clausal (CNF) encoding of $\le_k(x_1,\dots,x_n)$ requires at least $n$ clauses" (trang 5). The exclusion of $k=n-1$ is notable because $\le_{n-1}$ is "at least one variable is false", which has a very short encoding; the paper gives no explanation of the restriction. `[KHÔNG RÕ: không giải thích vì sao loại k=n-1]`

**Relation to the two encodings.** Both encodings are parametric in $k$, so the dual reduction applies to $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ too: $\ge_k$ becomes $\le_{n-k}$ over negated variables, and the comparator constant becomes $n-k$ (trang 3–4).

**Practical reading rule.** When a downstream task says "at least $k$", do not claim Sinz (2005) provides an encoding. Say: Sinz (2005) provides at-most-$k$; at-least-$k$ follows from the complementation identity above, which is standard but outside the paper. The skill `verify-cnf-encoding-equivalence` is meant to police exactly this.

## Công thức & số liệu (Formulas & figures)

| Đại lượng (Quantity) | Giá trị (Value) | Nguồn (Source) |
|---|---|---|
| Forms named in the abstract | at most, at least | trang 1 |
| Form actually encoded | $\le_k(x_1,\dots,x_n)$ only | trang 2–4 |
| At-most encoding size | $2nk+n-3k-1$ clauses, $(n-1)k$ vars | trang 2 |
| Dual identity | $\ge_k(x)\equiv\le_{n-k}(\neg x)$ | *derived* |
| Dual size, sequential | $2n(n-k)+n-3(n-k)-1$ clauses, $(n-1)(n-k)$ vars | *derived* |
| Exactly-$k$ | $=_{k}\ \equiv\ \le_k\wedge\ge_k$ | *derived* |
| Lower-bound range | $0\le k<n-1$ | trang 5 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **Do not attribute $\ge_k$ or $=_k$ clause sets to this paper.** Neither appears; the abstract's "resp. at least" is a definitional remark (trang 1). `[KHÔNG RÕ: không có mã hoá ≥k, =k trong bài]`
- **Derived reductions carry no page citation, by construction.** They are labelled *derived* everywhere they appear; if a downstream artefact needs a citation, the citation must go to the complementation identity, not to Sinz (2005).
- **Disjoint auxiliary variables are mandatory** when conjoining two counters for exactly-$k$; sharing them silently changes the semantics. The paper gives no naming discipline because it never conjoins counters.
- **The $k=n-1$ exclusion in the lower bound** is a real restriction: $\le_{n-1}$ has very short encodings, so the bound cannot hold there (trang 5). `[KHÔNG RÕ: bài không giải thích]`
- **$k=0$** is likewise outside the sequential encoding's stated domain ("for $k>0$ and $n>1", trang 2).
- **Negation is literal-level.** Do not generalise the identity to constraints with mixed polarities.

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — page 1 (abstract, definition sentence), page 2 (Definition 1, clause-set domain), pages 3–4 (Theorems 1–2), page 5 (lower-bound range).
- Inventory: [_inventory.md](../_inventory.md). Page numbers are PDF pages.
- **Labelling rule:** items marked *(derived)* are this KB's reasoning, not the paper's; items marked `[KHÔNG RÕ]` are gaps in the source.

## Chủ đề liên quan (Related topics)

- [Ràng buộc lực lượng & ứng dụng](cardinality-constraints-and-applications.md) — where the "resp. at least" phrase appears.
- [Mã hoá bằng bộ đếm tuần tự](sequential-counter-encoding.md) — the clause set being dualised.
- [Mã hoá bằng bộ đếm song song](parallel-counter-encoding.md) — the comparator that receives the constant $k$.
- [Độ phức tạp kích thước & cận dưới](size-complexity-and-lower-bound.md) — the $0\le k<n-1$ restriction.
- [So sánh các mã hoá](encoding-comparison.md) — size trade-offs that the duality flips.
