---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [parallel counter, binary adder, comparator, Theorem 2, Muller-Preparata]
last_processed: 2026-12-10
---

# Mã hoá at-most-k bằng bộ đếm song song (Parallel counter encoding)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 3 | §3 Encoding Using a Parallel Counter | Muller–Preparata counter: recursive halving, binary half-counts, $m$-bit adder, comparator |
| 3 | §3, half-adder | Three clauses per half-adder computing $a\oplus b$ |
| 3–4 | §3, full-adder | Seven clauses per full-adder computing $a\oplus b\oplus c$; at most $7n-4\lfloor\log n\rfloor-7$ in total |
| 4 | §3, variables | Auxiliary variables for sum and carry bits, at most $2(n-1)$ |
| 4 | §3, comparator | Recursive clause sets $L(k_0)$, $L(k_i\dots k_0)$ with clause distribution $\otimes$; at most $m+1$ clauses |
| 4 | Theorem 2 | $\le 7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ variables |
| 4 | Fig. 2 | The Muller–Preparata counter; sub-circuits $A_j$ are 1-bit (full-)adders |

## Tóm tắt (Summary)

The second encoding abandons unary counting for binary counting. It is "based on a parallel counter circuit designed by Muller and Preparata [7]. Their counter ... recursively splits the input bits $x_i$ into two halves, and counts the number of inputs that are set to true in each half. The results—represented as binary numbers—are then added using a standard $m$-bit binary adder." (trang 3) The counter output then goes to "a subsequent comparator which checks whether or not the counter value is less than $k$. (The comparator is not shown in Fig. 2.)" (trang 3)

The result is the clause-count winner of the paper: at most $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ auxiliary variables (trang 4, Theorem 2), at the price that "it requires search to check whether the constraint is fulfilled or not" (trang 5). Nothing is quadratic in $k$: the constant enters only through the comparator's binary expansion.

## Nội dung chi tiết (Detailed content)

**Counter size.** "The parallel counter consists of $n-\lfloor\log n\rfloor-1$ full-adders and at most $\lfloor\log n\rfloor$ half-adders, as was shown by Muller and Preparata ('log' denoting the logarithmus dualis)." (trang 3) So 'log' is base 2 throughout, and the counter width is $m=\lfloor\log n\rfloor$ (trang 4). Figure 2 shows the recursive halving with sub-circuits $A_1,\dots,A_m$ ("1-bit-(full-)adders") and outputs $s_0,s_1,\dots,s_m$ (trang 4).

**Gate clauses.** "The encoding of each half-adder and full-adder is based on the well-known equations for these circuits. We finally obtain three clauses $\{(a\vee\neg b\vee s_{out}),(\neg a\vee\neg b\vee c_{out}),(\neg a\vee b\vee s_{out})\}$ for each half-adder (computing $a\oplus b$) and seven clauses ... for each full-adder (computing $a\oplus b\oplus c$), summing up to at most $7n-4\lfloor\log n\rfloor-7$ clauses." (trang 3–4) The seven are:

$$(a\vee b\vee\neg c\vee s_{out})\quad(\neg a\vee b\vee c\vee s_{out})\quad(\neg a\vee\neg b\vee c_{out})$$
$$(a\vee\neg b\vee c\vee s_{out})\quad(\neg a\vee\neg b\vee\neg c\vee s_{out})\quad(\neg a\vee\neg c\vee c_{out})\quad(\neg b\vee\neg c\vee c_{out})$$

**Why so few clauses.** "Here again, only implications, but not full equivalences, have to be encoded. This is due to the polarity-based simplification technique already used above and the observation that only ones have to be propagated to the outputs, but not zeroes." (trang 4)

**Variables.** "Auxiliary variables are needed for the sum and carry bits of the half- and full-adders, we therefore need at most $2\cdot(n-1)$ additional encoding variables." (trang 4) Theorem 2 states $2n-2$ (trang 4) — the two forms agree.

**The comparator.** "The comparator circuit has to make sure that the result of the binary counter ($s_ms_{m-1}\dots s_0$) is not greater than $k$. For building this binary comparator we assume that the constraint's limit $k$ is given as an $(m+1)$-bit binary number, say $k=k_m\dots k_0$. We can then easily give recursive equations to generate the clauses for the $(m+1)$-bit comparator" (trang 4):

$$L(k_0)=\begin{cases}\{\{\neg s_0\}\} & \text{if } k_0=0\\ \emptyset & \text{if } k_0=1\end{cases}\qquad
L(k_i\dots k_0)=\begin{cases}\{\{\neg s_i\}\}\cup L(k_{i-1}\dots k_0) & \text{if } k_i=0\\ \{\{\neg s_i\}\}\otimes L(k_{i-1}\dots k_0) & \text{if } k_i=1\end{cases}$$

"Here $\otimes$ denotes clause distribution, i.e. $A\otimes B=\{x\cup y\mid x\in A,\ y\in B\}$ for sets of clauses $A,B$. With this definition, $L(k_m\dots k_0)$ is the clause set that ensures that the counter's output is less than $k$. It contains at most $m+1$ clauses." (trang 4) Each 0-digit of $k$ contributes one unit clause $\{\neg s_i\}$; a 1-digit distributes the lower part, which keeps the total linear in the width $m$.

**Theorem 2 (trang 4).** *"$\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is a clausal encoding of $\le_k(x_1,\dots,x_n)$ requiring at most $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ auxiliary variables."* — with $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ denoting "the combined clause set (parallel counter and comparator)" and $m=\lfloor\log n\rfloor$ (trang 4).

## Công thức & số liệu (Formulas & figures)

| Đại lượng (Quantity) | Giá trị (Value) | Trang |
|---|---|---|
| Full-adders | $n-\lfloor\log n\rfloor-1$ | 3 |
| Half-adders | at most $\lfloor\log n\rfloor$ | 3 |
| Clauses per half-adder / full-adder | $3$ / $7$ | 3–4 |
| Adder clause total | at most $7n-4\lfloor\log n\rfloor-7$ | 4 |
| Auxiliary variables | at most $2(n-1)$, i.e. $2n-2$ | 4 |
| Comparator clauses | at most $m+1$ | 4 |
| Total (Theorem 2) | $7n-3\lfloor\log n\rfloor-6$ clauses, $2n-2$ variables, width $m=\lfloor\log n\rfloor$ | 4 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **The comparator is missing from the figure.** "The comparator is not shown in Fig. 2" (trang 3); only the recursive equations define it (trang 4).
- **Only an upper bound on comparator size.** "It contains at most $m+1$ clauses" (trang 4); the exact number depends on the bits of $k$. `[KHÔNG RÕ: chỉ có cận trên, không có giá trị chính xác]`
- **$k$ is assumed binary.** The construction presumes "$k$ is given as an $(m+1)$-bit binary number" (trang 4); $k$ outside $[0,n]$ is not discussed. `[KHÔNG RÕ: không thảo luận biên k]`
- **"by search" is asserted, not analysed.** Table 1 says "by search" (trang 5); no complexity statement, no explanation of why propagation is insufficient. `[KHÔNG RÕ: không định nghĩa/không chứng minh]`
- **Half-adder asymmetry.** The three clauses treat $a$ and $b$ differently (trang 3); the only justification offered is polarity (trang 4). `[KHÔNG RÕ: không giải thích bất đối xứng]`
- **No proof.** Footnote 1 defers proofs to the web (trang 2); Theorem 2 is asserted. `[KHÔNG RÕ: chứng minh không có trong bài]`

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — pages 3–4, Fig. 2 and Theorem 2 on page 4.
- Inventory: [_inventory.md](../_inventory.md). Page numbers are PDF pages.
- The gate clause lists are reproduced verbatim; the raw text's line breaks inside the full-adder list have been reflowed without changing symbols.

## Chủ đề liên quan (Related topics)

- [Mã hoá bằng bộ đếm tuần tự](sequential-counter-encoding.md) — the unary alternative with better decision behaviour.
- [So sánh các mã hoá](encoding-comparison.md) — why "best clause count" does not mean "best encoding".
- [Độ phức tạp kích thước & cận dưới](size-complexity-and-lower-bound.md) — how far $\approx 7n$ is from the $n$-clause bound.
- [Ràng buộc lực lượng & ứng dụng](cardinality-constraints-and-applications.md) — the count-and-compare programme instantiated.
- [At-least-k, exactly-k và tính đối ngẫu](at-least-k-exactly-k-and-duality.md) — the comparator constant under complementation.
