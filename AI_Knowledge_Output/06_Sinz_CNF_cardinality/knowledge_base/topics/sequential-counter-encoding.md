---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [sequential counter, at-most-k, CNF encoding, unit propagation, Theorem 1]
last_processed: 2026-12-10
---

# Mã hoá at-most-k bằng bộ đếm tuần tự (Sequential counter encoding)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 2 | §2 Encoding Using a Sequential Counter | Unary partial sums, overflow bits, the CNF derivation pipeline |
| 2 | §2, clause set | $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ group by group; $2nk+n-3k-1$ clauses; $(n-1)\cdot k$ auxiliary variables |
| 2 | §2, $k=1$ | Explicit formula, $3n-4$ clauses, $n-1$ variables, superiority over naive for $n>5$ |
| 2 | Footnote 1 | Proofs omitted for space; pointer to a web page |
| 3 | Theorem 1 | Clausal encoding of $\le_k$ with $O(n\cdot k)$ clauses and $O(n\cdot k)$ variables |
| 3 | §2, efficiency paragraph | Violations detected by unit propagation in linear time; $k$ true variables force the rest |
| 3 | Fig. 1 | Circuit for $\le_k(x_1,\dots,x_n)$ and the sub-circuit for one unary partial sum |

## Tóm tắt (Summary)

The first encoding is a unary sequential counter. A circuit "computes partial sums $s_i=\sum_{j=1}^{i}x_j$ for increasing values of $i$ up to the final $i=n$. The values of all $s_i$'s are represented as unary numbers. The overflow bits $v_i$ are set to true if the partial sum $s_i$ is greater than $k$." (trang 2) Translating this circuit into clauses — simplifying because overflow must never happen and only one implication direction is needed — yields $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ with $2nk+n-3k-1$ clauses and $(n-1)\cdot k$ auxiliary variables (trang 2). Theorem 1 records the asymptotic form, $O(n\cdot k)$ for both measures (trang 3).

Its selling point is not size — it is quadratic when $k$ grows with $n$ — but propagation behaviour: exceeding $k$ true variables is detected by unit propagation alone in linear time, and once $k$ variables are true every remaining $x_i$ is forced (trang 3).

## Nội dung chi tiết (Detailed content)

**The circuit.** Figure 1 shows the whole counter and "the sub-circuit for computing a partial sum $s_i$ in unary representation" (trang 3), using OR gates marked "≥1" and AND gates marked "&". The digit $s_{i,j}$ means "$s_i\ge j$", which is why $j$ stops at $k$: higher digits would encode only forbidden overflow.

**The derivation pipeline.** Four steps are named explicitly (trang 2): build defining equations for $s_{i,j}$ and $v_i$; simplify them "noting that all overflow bits have to be zero"; convert to CNF; and drop "one direction of the equations ... due to polarity considerations". The last step is attributed to Tseitin [5] and Jackson and Sheridan [6] (trang 2). Hence implications such as $(\neg x_i\vee s_{i,1})$, not equivalences — permissible because Definition 1 only requires an extension, not a definition (trang 2).

**The clause set.** For $k>0$ and $n>1$, $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ is given verbatim on page 2:

- $(\neg x_1\vee s_{1,1})$, and $(\neg s_{1,j})$ for $1<j\le k$ — the first input can only raise the sum to 1.
- For $1<i<n$: $(\neg x_i\vee s_{i,1})$, $(\neg s_{i-1,1}\vee s_{i,1})$, then for $1<j\le k$: $(\neg x_i\vee\neg s_{i-1,j-1}\vee s_{i,j})$ and $(\neg s_{i-1,j}\vee s_{i,j})$, and finally $(\neg x_i\vee\neg s_{i-1,k})$.
- $(\neg x_n\vee\neg s_{n-1,k})$ — the last input may not push the $k$-th digit over.

Read as arithmetic: digit $j$ of $s_i$ is true if $s_{i-1}$ already had $j$ ones, or if $x_i$ is true and $s_{i-1}$ had $j-1$ ones; digit $k$ may not be incremented — unary addition with saturation at $k$.

**Cost.** "$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ consists of $2nk+n-3k-1$ clauses and requires $(n-1)\cdot k$ auxiliary variables" (trang 2).

**The $k=1$ case.** Because of "its practical importance" the paper prints $k=1$ as one formula (trang 2):

$$(\neg x_1\vee s_{1,1})\wedge(\neg x_n\vee\neg s_{n-1,1})\wedge\bigwedge_{1<i<n}\Big((\neg x_i\vee s_{i,1})\wedge(\neg s_{i-1,1}\vee s_{i,1})\wedge(\neg x_i\vee\neg s_{i-1,1})\Big)$$

"This clause set consists of $3n-4$ clauses (and $n-1$ additional encoding variables) and is thus—with regard to the number of clauses—superior to the naïve encoding for all $n>5$." (trang 2) The qualifier matters: the naive at-most-one needs $\binom{n}{2}$ clauses and zero auxiliary variables (trang 1, 5), so variables are traded for clauses.

**Theorem 1 (trang 3).** *"$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ is a clausal encoding of $\le_k(x_1,\dots,x_n)$ requiring $O(n\cdot k)$ clauses and $O(n\cdot k)$ auxiliary variables."*

**Efficiency.** The encoding "also fulfills the efficiency condition given by Bailleux and Boufkhad [3]. If more than $k$ variables are set to true ..., this can be detected by unit propagation alone, i.e. by a linear time decision procedure. Moreover, for a partial assignment that sets $k$ of the variables $x_i$ to true, the value of all other $x_i$'s can be derived by unit propagation." (trang 3)

## Công thức & số liệu (Formulas & figures)

| Đại lượng (Quantity) | Giá trị (Value) | Trang |
|---|---|---|
| Partial sums | $s_i=\sum_{j=1}^{i}x_j$, unary digits $s_{i,j}$ | 2 |
| Clause count | $2nk+n-3k-1$ | 2 |
| Auxiliary variables | $(n-1)\cdot k$ | 2 |
| Clause count, $k=1$ | $3n-4$ | 2 |
| Auxiliary variables, $k=1$ | $n-1$ | 2 |
| Crossover vs naive, $k=1$ | $n>5$ | 2 |
| Asymptotics (Theorem 1) | $O(n\cdot k)$ clauses, $O(n\cdot k)$ variables | 3 |
| Decision procedure | unit propagation, linear time | 3 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **No proof in the paper.** Footnote 1: "Due to space limitations we do not give proofs here. They can be found, however, on the Web at http://www-sr.informatik.uni-tuebingen.de/~sinz/CardConstraints" (trang 2). `[KHÔNG RÕ: chứng minh không có trong bài]`
- **Domain.** Introduced "for $k>0$ and $n>1$" (trang 2); no $k=0$, $n=1$ or $k\ge n$ instance. `[KHÔNG RÕ: bài không nêu trường hợp biên]`
- **Overflow bits vanish.** The text says overflow must be zero (trang 2) but no printed clause mentions $v_i$; linking $v_i$ to $(\neg x_i\vee\neg s_{i-1,k})$ is an inference. `[KHÔNG RÕ: bài không chỉ rõ clause nào sinh từ v_i]`
- **One direction only.** Do not assume $s_{i,j}\Rightarrow(\ldots)$; polarity justifies dropping it (trang 2), but downstream proofs must not use the converse.
- **$O(n\cdot k)$ is quadratic for large $k$**; the paper positions Bailleux–Boufkhad as better there (trang 5).
- **Propagation claims are about detection, not completeness.** The two statements on trang 3 are the whole claim; do not extend them to arc consistency. `[KHÔNG RÕ: không có tuyên bố về arc consistency]`

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — page 2 (clause set, counts, $k=1$, footnote 1), page 3 (Theorem 1, efficiency, Fig. 1).
- Inventory: [_inventory.md](../_inventory.md). Page numbers are PDF pages.
- The raw extraction splits the displayed clause set across lines with brace fragments; the grouping above follows the printed structure.

## Chủ đề liên quan (Related topics)

- [Ràng buộc lực lượng & ứng dụng](cardinality-constraints-and-applications.md) — the constraint and the naive baseline.
- [Mã hoá bằng bộ đếm song song](parallel-counter-encoding.md) — the clause-count-first alternative.
- [So sánh các mã hoá](encoding-comparison.md) — Table 1: $\mathrm{LT}^{\mathrm{SEQ}}$ vs Bailleux–Boufkhad vs Warners.
- [Độ phức tạp kích thước & cận dưới](size-complexity-and-lower-bound.md) — why $O(n\cdot k)$ is far from the $n$-clause bound.
- [At-least-k, exactly-k và tính đối ngẫu](at-least-k-exactly-k-and-duality.md) — reusing this clause set for $\ge_k$.
