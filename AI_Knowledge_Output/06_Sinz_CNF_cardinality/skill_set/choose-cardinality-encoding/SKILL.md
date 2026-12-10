---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [skill, encoding selection, trade-offs, Table 1]
last_processed: 2026-12-10
---

# choose-cardinality-encoding

## Objective (Mục tiêu)

Pick the right CNF encoding for "at most $k$ of $n$" (or its dual) using the three criteria of Sinz (2005) — "(i) the number of clauses required; (ii) the number of additional propositional variables required; and (iii) the time needed to decide the encoding" (trang 4) — and produce a justified recommendation with computed sizes, without overstating what the paper proves.

## When to use (Khi nào dùng)

- Before encoding, when several encodings are feasible and the choice affects propagation or size.
- When a colleague proposes "just use the smallest one" or "just use the sequential one" and a trade-off must be made explicit.
- When documenting why an encoding was chosen (design record, review, paper reproduction).
- Not for: proving optimality, predicting solver speed, or comparing against encodings outside Table 1 (trang 5).

## Required inputs (Đầu vào cần thiết)

| Input | Required | Notes |
|---|---|---|
| $n$, $k$ | yes | Exact values, not only asymptotics |
| Bound direction | yes | at-most, at-least, exactly (only at-most is native, trang 2–4) |
| Propagation requirement | yes | Must the solver decide the constraint by unit propagation? (trang 3) |
| Clause budget | no | Hard limit, if any |
| Auxiliary-variable budget | no | Some pipelines dislike many auxiliaries |
| Competing encodings allowed | no | Default: the five rows of Table 1 (trang 5) |

## Step-by-step (Các bước)

1. **Fix the direction.** At-most $k$: native. At-least $k$: dualise to $\le_{n-k}(\neg x)$ *(derived)*; exactly $k$: conjunction of the two *(derived)*, with disjoint auxiliary namespaces.
2. **Compute the naive cost first** to see whether the problem is even non-trivial: $\binom{n}{k+1}$ clauses, zero auxiliaries, decided immediately (trang 1, 5).
3. **Compute the sequential cost**: $2nk+n-3k-1$ clauses, $(n-1)k$ auxiliaries; at $k=1$, $3n-4$ and $n-1$ (trang 2). It is decided by unit propagation (trang 3, 5).
4. **Compute the parallel cost**: $7n-3\lfloor\log n\rfloor-6$ clauses, $2n-2$ auxiliaries (trang 4). It is decided by search (trang 5).
5. **Compute the literature rows** where possible: Bailleux–Boufkhad $O(n^2)$ clauses, $O(n\log n)$ auxiliaries, unit propagation; Warners $8n$ clauses, $2n$ auxiliaries, search (trang 5). Only their asymptotics are available — do not invent constants.
6. **Apply the paper's verdicts.** Fewest clauses: parallel (trang 5). Among encodings needing no search: sequential and Bailleux–Boufkhad; "The latter performs better for small values of $k$, whereas the former is better for large bounds" (trang 5).
7. **Break ties on the third criterion.** If the workflow depends on propagation (e.g. conflicts must be found without search), the clause-count winner is disqualified; if clause count dominates and search is acceptable, the sequential encoding is disqualified at large $k$.
8. **Record the decision** with: the computed numbers, the criterion that decided, the quoted page, and the explicit non-claim ("no runtime prediction; the paper reports no experiments", trang 5).

## Rules & constraints (Quy tắc & ràng buộc)

- **Never rank on clause count alone** without saying that it is the chosen criterion (trang 4).
- **Never claim solver speed.** The paper reports no experiments and calls for them as future work (trang 5). Any runtime statement must come from elsewhere.
- **Respect the domain**: $k>0$, $n>1$ for the sequential set (trang 2); $m=\lfloor\log n\rfloor$ for the comparator (trang 4).
- **"Best" is relative** to the four compared encodings plus naive (trang 5) — the $n$-clause lower bound (trang 5) shows headroom remains.
- **At-least/exactly are not native.** Their costs must be derived and labelled, never cited to the paper.
- **State the crossover status.** The paper does not quantify when Bailleux–Boufkhad overtakes the sequential encoding. `[KHÔNG RÕ: bài không cho ngưỡng k chuyển giao]`
- **One criterion per recommendation line.** Mixed justifications are unauditable.

## Ví dụ (Example)

$n=1000$ variables, two candidate bounds (all arithmetic derived from the closed forms):

| | $k=5$ | $k=200$ |
|---|---|---|
| Naive $\binom{n}{k+1}$ | $\approx1.37\times10^{15}$ clauses | astronomically larger |
| Sequential $\mathrm{LT}^{\mathrm{SEQ}}$ | $2\cdot1000\cdot5+1000-15-1=10{,}984$ clauses; $(999)(5)=4{,}995$ aux | $400{,}399$ clauses; $199{,}800$ aux |
| Parallel $\mathrm{LT}^{\mathrm{PAR}}$ | $7000-3\cdot9-6=6{,}967$ clauses; $1{,}998$ aux | $6{,}967$ clauses; $1{,}998$ aux |

- $k=5$: the parallel encoding has the fewest clauses (6,967 vs 10,984) but needs search; the sequential one is larger yet decides the constraint by unit propagation (trang 3, 5). If propagation matters, choose sequential; otherwise parallel.
- $k=200$: the sequential cost explodes to 400,399 clauses, so it is out on size; parallel stays at 6,967, and Bailleux–Boufkhad ($O(n^2)$, unit propagation) becomes the search-free contender (trang 5).
- $k=1$: sequential gives $3\cdot1000-4=2{,}996$ clauses and 999 auxiliaries (trang 2) — the at-most-one workhorse.
- At-least 5 over 1000 variables would dualise to $\le_{995}$: sequential then costs $1{,}988{,}014$ clauses *(derived)*, so the parallel encoding is the sane choice — an effect the paper never discusses. `[KHÔNG RÕ: bài không bàn dạng ≥k]`

## Common errors (Lỗi thường gặp)

1. **"Smallest is best."** Parallel wins on clauses but loses on decidability (trang 5).
2. **"Sequential is always linear."** It is $O(n\cdot k)$ — quadratic when $k$ scales with $n$ (trang 3).
3. **Quoting $7n$ as exact** instead of $7n-3\lfloor\log n\rfloor-6$ (trang 4).
4. **Forgetting auxiliary variables** in the comparison: $O(n\log n)$ for Bailleux–Boufkhad vs $2n-2$ for parallel (trang 5).
5. **Using the paper to justify a runtime claim.** It contains no experiments (trang 5).
6. **Treating Table 1's "best" as global optimality**, ignoring the $n$-clause lower bound (trang 5).
7. **Encoding at-least with the sequential counter at $k'=k$** rather than $k'=n-k$ — wrong constraint.
8. **Reusing auxiliary names** when conjoining at-most and at-least for exactly-$k$.

## Acceptance criteria (Tiêu chí nghiệm thu)

- [ ] Direction (at-most/at-least/exactly) stated, with dualisation shown if used.
- [ ] Clause and auxiliary-variable counts computed for at least: naive, sequential, parallel.
- [ ] The deciding criterion named explicitly (clauses / variables / decision time, trang 4).
- [ ] Verdict text matches the paper's wording: parallel best on clauses; sequential vs Bailleux–Boufkhad split at "small values of $k$" vs "large bounds" (trang 5).
- [ ] No runtime, speed or solver-performance claim.
- [ ] Uncertain points marked `[KHÔNG RÕ]` (e.g. crossover threshold, absent constants).
- [ ] Decision record cites pages 1–5 for every number used.

## KB references (Tham chiếu KB)

- [Encoding comparison](../../knowledge_base/topics/encoding-comparison.md) — Table 1 and the verdicts.
- [Size complexity and the lower bound](../../knowledge_base/topics/size-complexity-and-lower-bound.md) — criteria and headroom.
- [Sequential counter encoding](../../knowledge_base/topics/sequential-counter-encoding.md) — $O(n\cdot k)$ and propagation.
- [Parallel counter encoding](../../knowledge_base/topics/parallel-counter-encoding.md) — $\approx 7n$ and search.
- [At-least-k, exactly-k and duality](../../knowledge_base/topics/at-least-k-exactly-k-and-duality.md) — direction traps and cost flips.
- Raw text: [raw/pdf/sinz_2005_cnf_cardinality.md](../../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md).

## Provenance (Nguồn gốc)

- Source: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005 — criteria (trang 4), Table 1 and verdicts (trang 5), closed forms (trang 2, 4).
- The worked numbers in "Ví dụ" are computed from the paper's formulas; they are not printed in the paper.
- KB built 2026-12-10.
