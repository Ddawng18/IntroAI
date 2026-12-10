---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [complexity, clause count, lower bound, optimality, open problems]
last_processed: 2026-12-10
---

# Độ phức tạp kích thước & cận dưới (Size complexity and the lower bound)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 1 | Abstract | "a linear lower bound on the number of required clauses for any such encoding" |
| 1 | §1 | Naive cost $\binom{n}{k+1}$, worst case $O(2^{n}/\sqrt{n/2})$; "optimal encoding (typically minimizing the number of clauses)" |
| 2 | §2 | Closed forms $2nk+n-3k-1$ and $3n-4$ |
| 3 | Theorem 1 | $O(n\cdot k)$ clauses, $O(n\cdot k)$ auxiliary variables |
| 4 | Theorem 2 | At most $7n-3\lfloor\log n\rfloor-6$ clauses, $2n-2$ variables |
| 4 | §4 opening | The three assessment criteria: clauses, variables, decision time |
| 5 | §4 | "each clausal (CNF) encoding ... requires at least $n$ clauses"; Boolean function complexity; calls for better bounds and experiments |

## Tóm tắt (Summary)

The paper's title promises optimality and the body delivers a *partial* answer. On the constructive side the numbers are concrete: $\binom{n}{k+1}$ for the naive encoding (trang 1), $2nk+n-3k-1$ for $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ (trang 2), at most $7n-3\lfloor\log n\rfloor-6$ for $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ (trang 4), and Table 1's $O(n^2)$ for Bailleux–Boufkhad and $8n$ for Warners (trang 5).

On the lower-bound side the paper quotes one linear result: "for all $n\in\mathbb{N}$ and all $k$ with $0\le k<n-1$, each clausal (CNF) encoding of $\le_k(x_1,\dots,x_n)$ requires at least $n$ clauses" (trang 5). The abstract presents this as a proof of the paper — "we prove a linear lower bound" (trang 1) — while the body says "we have shown elsewhere" (trang 5). The honest reading: the encodings are near-linear in $n$, but no optimality claim is established within these five pages.

## Nội dung chi tiết (Detailed content)

**What "optimal" means here.** The target is fixed early: "we are looking for an optimal encoding (typically minimizing the number of clauses) according to the following definition" (trang 1–2). Later three criteria appear: "(i) the number of clauses required; (ii) the number of additional propositional variables required; and (iii) the time needed to decide the encoding" (trang 4). "Optimal" is thus multi-objective, and Table 1 is a Pareto-style display rather than a ranking.

**The constructive bounds.** Four data points define the landscape: the naive $\binom{n}{k+1}$ (trang 1); $\mathrm{LT}^{\mathrm{SEQ}}$ at $O(n\cdot k)$ clauses and variables (Theorem 1, trang 3); $\mathrm{LT}^{\mathrm{PAR}}$ at $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ variables (Theorem 2, trang 4); and the two literature points $O(n^2)$/$O(n\log n)$ and $8n$/$2n$ (trang 5). Note what varies: the sequential counter is linear in $n$ only when $k$ is constant, while the parallel counter is linear in $n$ for every $k$ (trang 5).

**The lower bound as stated.** The statement is quantifier-explicit: all $n\in\mathbb{N}$, all $k$ with $0\le k<n-1$, every clausal (CNF) encoding, at least $n$ clauses (trang 5). Three features deserve attention. First, the bound is *linear* in $n$ — the same order as the parallel encoding — so it certifies that $O(n)$ clauses suffice and that no sub-linear family exists. Second, the exclusion $k=n-1$ is not explained (trang 5); since $\le_{n-1}$ is trivially encodable with very few clauses, the exclusion looks necessary rather than incidental. `[KHÔNG RÕ: không giải thích vì sao loại k=n-1]` Third, "each clausal (CNF) encoding" is meant to range over Definition 1's encodings, i.e. including auxiliary variables (trang 2), but the paper does not say so explicitly. `[KHÔNG RÕ: phạm vi cận dưới không nêu rõ]`

**The gap that remains.** Comparing $n$ with $7n-3\lfloor\log n\rfloor-6$ leaves a multiplicative gap of roughly seven; comparing with $O(n\cdot k)$ leaves a gap that widens with $k$. The paper does state the direction of travel: "We think that looking for improved lower bounds is worthwhile and still expect much room for improvement here." (trang 5)

**Why the lower bound is hard.** "Such a proof touches the realm of Boolean function complexity [8]." (trang 5) The paper suggests a research programme rather than a technique: "It might be an interesting topic for future research to see in how far results from this field are transferrable to the area of minimal clausal encodings." (trang 5)

**The missing empirical dimension.** The third criterion, decision time (trang 4), is reported only qualitatively ("immediately", "by unit prop.", "by search", trang 5); no run time, instance or solver appears, and the paper closes by saying "an experimental evaluation of the different encodings should be of great practical value" (trang 5). `[KHÔNG RÕ: không có dữ liệu thực nghiệm]`

**The title's "Towards".** "Towards an Optimal CNF Encoding" is programmatic: the paper delivers the best clause count among the encodings it compares (trang 5) and a linear lower bound quoted from elsewhere (trang 5) — not an optimality theorem for $\mathrm{LT}^{\mathrm{SEQ}}$ or $\mathrm{LT}^{\mathrm{PAR}}$.

## Công thức & số liệu (Formulas & figures)

| Đại lượng (Quantity) | Giá trị (Value) | Trang |
|---|---|---|
| Naive | $\binom{n}{k+1}$ clauses | 1 |
| Naive worst case | $O(2^{n}/\sqrt{n/2})$ at $k=\lceil n/2\rceil-1$ | 1 |
| $\mathrm{LT}^{\mathrm{SEQ}}$ | $2nk+n-3k-1$ clauses; $O(n\cdot k)$ by Theorem 1 | 2, 3 |
| $\mathrm{LT}^{\mathrm{PAR}}$ | $7n-3\lfloor\log n\rfloor-6$ clauses | 4 |
| Bailleux–Boufkhad | $O(n^2)$ clauses, $O(n\log n)$ variables | 5 |
| Warners | $8n$ clauses, $2n$ variables | 5 |
| Lower bound | $\ge n$ clauses, for $0\le k<n-1$ | 5 |
| Criteria | (i) clauses, (ii) variables, (iii) decision time | 4 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **The abstract overstates the paper's contents.** "we prove a linear lower bound" (trang 1) vs "we have shown elsewhere" (trang 5) plus footnote 1 (trang 2). Cite the bound, not a proof in this paper. `[KHÔNG RÕ: chứng minh không có trong bài]`
- **No optimality theorem for $\mathrm{LT}^{\mathrm{PAR}}$.** Table 1's "best" is relative to the four compared encodings (trang 5), not absolute.
- **"Linear" lower bound ≠ "linear" upper bound in $k$.** $\mathrm{LT}^{\mathrm{SEQ}}$ is $O(n\cdot k)$, so linear only for constant $k$ (trang 3).
- **The $n$-clause bound excludes $k=n-1$** and says nothing about $k=0$ or $k\ge n$ (trang 5).
- **No constants for the competitors.** $O(n^2)$ and $O(n\log n)$ for Bailleux–Boufkhad hide the constants (trang 5). `[KHÔNG RÕ: hằng số không có trong bài]`

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — page 1 (abstract, naive cost), page 2 (closed forms), page 3 (Theorem 1), page 4 (criteria, Theorem 2), page 5 (Table 1, lower bound, future work).
- Inventory: [_inventory.md](../_inventory.md). Page numbers are PDF pages.
- Derived comparisons are labelled as such; all quoted numbers are verbatim from the paper.

## Chủ đề liên quan (Related topics)

- [So sánh các mã hoá](encoding-comparison.md) — the full Table 1 and its verdicts.
- [Mã hoá bằng bộ đếm tuần tự](sequential-counter-encoding.md) — the $O(n\cdot k)$ side of the trade-off.
- [Mã hoá bằng bộ đếm song song](parallel-counter-encoding.md) — the $\approx 7n$ side.
- [At-least-k, exactly-k và tính đối ngẫu](at-least-k-exactly-k-and-duality.md) — the $0\le k<n-1$ restriction seen from the other end.
- [Ràng buộc lực lượng & ứng dụng](cardinality-constraints-and-applications.md) — the naive baseline the bound is measured against.
