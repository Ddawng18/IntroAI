---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [comparison, Table 1, trade-offs, encoding selection]
last_processed: 2026-12-10
---

# So sánh các mã hoá (Comparison of encodings)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 4 | §4 opening | Three criteria: (i) clauses, (ii) auxiliary variables, (iii) decision time |
| 5 | Table 1 | Five encodings compared on all three criteria |
| 5 | §4 verdicts | $\mathrm{LT}^{\mathrm{PAR}}$ best on clauses but needs search; among search-free, $\mathrm{LT}^{\mathrm{SEQ}}$ wins for small $k$, Bailleux–Boufkhad for large bounds |
| 5 | References | [3] Bailleux & Boufkhad, [4] Warners, [5] Tseitin, [6] Jackson & Sheridan, [7] Muller & Preparata, [8] Wegener |

## Tóm tắt (Summary)

Section 4 is short but decisive: it fixes three criteria and tabulates five encodings. The criteria are "(i) the number of clauses required; (ii) the number of additional propositional variables required; and (iii) the time needed to decide the encoding" (trang 4). Table 1 then lists the naive encoding, the sequential unary counter $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$, the parallel binary counter $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$, Bailleux & Boufkhad [3] and Warners [4] (trang 5).

The verdicts are explicit: "With respect to the number of clauses required, our encoding $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is the best ... however, it requires search to check whether the constraint is fulfilled or not. Among the encodings requiring no search is that of Bailleux&Boufkhad and our $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ encoding. The latter performs better for small values of $k$, whereas the former is better for large bounds." (trang 5) Nothing in the paper ranks solver run time; the comparison stays on the three stated criteria.

## Nội dung chi tiết (Detailed content)

**Table 1 in words.** Five rows, three columns (trang 5):

| Encoding | #clauses | #aux. vars | decided |
|---|---|---|---|
| Naïve | $\binom{n}{k+1}$ | $0$ | immediately |
| Sequential unary counter ($\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$) | $O(n\cdot k)$ | $O(n\cdot k)$ | by unit prop. |
| Parallel binary counter ($\mathrm{LT}^{\mathrm{PAR}}_{n,k}$) | $7n-3\lfloor\log n\rfloor-6$ | $2n-2$ | by search |
| Bailleux & Boufkhad [3] | $O(n^2)$ | $O(n\cdot\log n)$ | by unit prop. |
| Warners [4] | $8n$ | $2n$ | by search |

**Clause-count ordering.** For every fixed $k$ and large $n$ the ordering is naive $\gg$ ($O(n^2)$ Bailleux–Boufkhad) $>$ $\mathrm{LT}^{\mathrm{SEQ}}$ $\approx 7n$ $\mathrm{LT}^{\mathrm{PAR}}$, with Warners' $8n$ sitting just above $\mathrm{LT}^{\mathrm{PAR}}$ (trang 5). The paper's precise claim is only the top of that chain: $\mathrm{LT}^{\mathrm{PAR}}$ "is the best" (trang 5). The comparison with Warners is a constant-factor win: $7n-3\lfloor\log n\rfloor-6<8n$ for all $n\ge 1$.

**Variable-count ordering.** Bailleux–Boufkhad spend $O(n\cdot\log n)$ auxiliary variables — the most of the four non-naive encodings; $\mathrm{LT}^{\mathrm{PAR}}$ and Warners spend $2n-2$ and $2n$ respectively; $\mathrm{LT}^{\mathrm{SEQ}}$ spends $O(n\cdot k)$, which is the cheapest for small $k$ and the most expensive for large $k$ (trang 5). The naive encoding is the extreme point: zero variables, exponential clauses (trang 5).

**Decision-mode split.** Three modes appear: "immediately" (naive), "by unit prop." ($\mathrm{LT}^{\mathrm{SEQ}}$, Bailleux–Boufkhad) and "by search" ($\mathrm{LT}^{\mathrm{PAR}}$, Warners) (trang 5). The split cuts across the clause-count ordering, which is the paper's central trade-off: the two smallest encodings are exactly the two that need search.

**Why $\mathrm{LT}^{\mathrm{SEQ}}$ wins for small $k$.** Its clause count is $2nk+n-3k-1$ (trang 2), linear in $k$; for $k=1$ that is $3n-4$ (trang 2), below every other non-naive row. Bailleux–Boufkhad is $O(n^2)$ regardless of $k$ (trang 5), so for small $k$ the sequential counter is asymptotically smaller.

**Why Bailleux–Boufkhad wins for large $k$.** For $k$ proportional to $n$, $\mathrm{LT}^{\mathrm{SEQ}}$ is $O(n^2)$ with a constant driven by $k$, while Bailleux–Boufkhad stays $O(n^2)$ in $n$ alone (trang 2, 5). The paper states the verdict without quantifying the crossover. `[KHÔNG RÕ: bài không cho ngưỡng k chuyển giao]`

**Why $\mathrm{LT}^{\mathrm{PAR}}$ is not automatically the choice.** It has the fewest clauses but "requires search to check whether the constraint is fulfilled or not" (trang 5). For a CDCL solver, clause count and propagation strength pull in opposite directions; the paper does not resolve that tension and instead calls for an experimental evaluation (trang 5).

**What is *not* compared.** No comparison of solving time, no benchmark family, no instance from the three motivating applications (trang 1). Table 1 is an analytical table, not an empirical one. `[KHÔNG RÕ: không có dữ liệu thực nghiệm]`

## Công thức & số liệu (Formulas & figures)

| Encoding | #clauses (verbatim) | #aux. vars | decided | Trang |
|---|---|---|---|---|
| Naïve | $\binom{n}{k+1}$ | $0$ | immediately | 5 |
| $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ | $O(n\cdot k)$ | $O(n\cdot k)$ | by unit prop. | 5 |
| $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ | $7n-3\lfloor\log n\rfloor-6$ | $2n-2$ | by search | 5 |
| Bailleux & Boufkhad [3] | $O(n^2)$ | $O(n\cdot\log n)$ | by unit prop. | 5 |
| Warners [4] | $8n$ | $2n$ | by search | 5 |
| $\mathrm{LT}^{\mathrm{SEQ}}_{n,1}$ detail | $3n-4$ | $n-1$ | by unit prop. | 2 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **"Best" is relative.** Table 1's verdict compares four encodings plus the naive one, not all possible encodings (trang 5). The $n$-clause lower bound (trang 5) shows the true optimum is lower.
- **Constants are hidden for two rows.** $O(n^2)$ and $O(n\log n)$ for Bailleux–Boufkhad, and only "asymptotic" statements for $\mathrm{LT}^{\mathrm{SEQ}}$ (trang 5). Use the closed forms $2nk+n-3k-1$ and $7n-3\lfloor\log n\rfloor-6$ when exact numbers are needed (trang 2, 4). `[KHÔNG RÕ: hằng số của [3] không có trong bài]`
- **"decided by search" is undefined.** No formal meaning, no complexity bound. `[KHÔNG RÕ: không định nghĩa hình thức]`
- **The crossover between $\mathrm{LT}^{\mathrm{SEQ}}$ and Bailleux–Boufkhad is unquantified** ("small values of $k$" vs "large bounds", trang 5). `[KHÔNG RÕ: không có ngưỡng]`
- **Table 1 is not a runtime table.** No experiment is reported anywhere in the paper (trang 5). `[KHÔNG RÕ: không có dữ liệu thực nghiệm]`
- **Warners' $8n$ and $2n$ are stated without derivation** (trang 5); the paper does not reproduce Warners' construction.
- **Mixing criteria is a common error.** "Fewest clauses" and "cheapest to decide" point to different rows; state which criterion a recommendation uses (trang 4).

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — page 4 (criteria), page 5 (Table 1 and verdicts).
- Inventory: [_inventory.md](../_inventory.md). Page numbers are PDF pages.
- Table 1 is reproduced cell by cell; the only added column is the page reference.

## Chủ đề liên quan (Related topics)

- [Độ phức tạp kích thước & cận dưới](size-complexity-and-lower-bound.md) — how the compared numbers relate to the $n$-clause bound.
- [Mã hoá bằng bộ đếm tuần tự](sequential-counter-encoding.md) — the row with the best propagation behaviour.
- [Mã hoá bằng bộ đếm song song](parallel-counter-encoding.md) — the row with the fewest clauses.
- [Ràng buộc lực lượng & ứng dụng](cardinality-constraints-and-applications.md) — the naive row and the motivation.
- [At-least-k, exactly-k và tính đối ngẫu](at-least-k-exactly-k-and-duality.md) — how the ordering flips under complementation.
