---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [facts, formulas, clause counts, theorems, Table 1]
last_processed: 2026-12-10
---

# Facts & Data — Dữ kiện & số liệu

Every quantitative or formal claim of the paper, one row each, with the page it comes from. LaTeX is kept verbatim-in-spirit: symbols are not paraphrased.

## 1. Định nghĩa & định lý (Definitions & theorems)

**Definition 1 — clausal encoding (trang 2).** *"A clause set $E$ over the variables $V=\{x_1,\dots,x_n,s_1,\dots,s_m\}$ is a clausal encoding of $\le_k(x_1,\dots,x_n)$ if for all assignments $\alpha:\{x_1,\dots,x_n\}\to\mathbb{B}$ the following holds: there is an extension of $\alpha$ to $\alpha^{*}:V\to\mathbb{B}$ that is a model of $E$ if and only if $\alpha$ is a model of $\le_k(x_1,\dots,x_n)$, i.e. if and only if at most $k$ of the variables $x_i$ are set to 1 by $\alpha$."*

**Theorem 1 (trang 3).** *"$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ is a clausal encoding of $\le_k(x_1,\dots,x_n)$ requiring $O(n\cdot k)$ clauses and $O(n\cdot k)$ auxiliary variables."*

**Theorem 2 (trang 4).** *"$\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is a clausal encoding of $\le_k(x_1,\dots,x_n)$ requiring at most $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ auxiliary variables."*

**Unnumbered lower-bound claim (trang 5).** *"we have shown elsewhere that for all $n\in\mathbb{N}$ and all $k$ with $0\le k<n-1$, each clausal (CNF) encoding of $\le_k(x_1,\dots,x_n)$ requires at least $n$ clauses."* — Note the abstract's phrasing: *"we prove a linear lower bound on the number of required clauses for any such encoding"* (trang 1). The proof is not in the paper (trang 2, footnote 1).

> The paper contains **no** numbered lemma, corollary or proposition. Facts above are the complete formal inventory; see `_analysis_notes.md` for the completeness check.

## 2. Số clause & số biến (Clause and variable counts)

| Object | Formula | Value | Aux. vars | Page |
|---|---|---|---|---|
| Naive encoding | $\bigwedge_{\substack{M\subseteq\{1,\dots,n\}\\ |M|=k+1}}\bigvee_{i\in M}\neg x_i$ | $\binom{n}{k+1}$ clauses, each of length $k+1$ | $0$ | 1 |
| Naive, worst case | $k=\lceil n/2\rceil-1$ | $O\!\left(2^{n}/\sqrt{n/2}\right)$ clauses | $0$ | 1 |
| $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ | $2nk+n-3k-1$ | clauses, for $k>0$, $n>1$ | $(n-1)\cdot k$ | 2 |
| $\mathrm{LT}^{\mathrm{SEQ}}_{n,1}$ | $3n-4$ | clauses | $n-1$ | 2 |
| $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ adders only | $7n-4\lfloor\log n\rfloor-7$ (at most) | clauses | at most $2(n-1)$ | 4 |
| $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ comparator | at most $m+1$ | clauses | — | 4 |
| $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ total | $7n-3\lfloor\log n\rfloor-6$ (at most) | clauses | $2n-2$ | 4 |
| Bailleux & Boufkhad [3] | $O(n^2)$ | clauses | $O(n\cdot\log n)$ | 5 |
| Warners [4] | $8n$ | clauses | $2n$ | 5 |

**Consistency of the parallel counter numbers.** Adder bound plus comparator bound: $\left(7n-4\lfloor\log n\rfloor-7\right)+\left(m+1\right)$ with $m=\lfloor\log n\rfloor$ equals $7n-3\lfloor\log n\rfloor-6$, i.e. exactly Theorem 2 (trang 4). The "only $7n$ clauses and $2n$ auxiliary variables" in the abstract (trang 1) is this same bound read asymptotically.

**Consistency of the sequential counter numbers.** The general closed form at $k=1$ gives $2n+n-3-1=3n-4$, matching the explicit $k=1$ clause set (trang 2). Summing the clause groups of the printed set for general $k$ gives $(n-2)(2k+1)+1+(k-1)+1=2nk+n-3k-1$ (derived check, not printed in the paper).

## 3. Bộ đếm tuần tự (Sequential counter)

Circuit: computes partial sums $s_i=\sum_{j=1}^{i}x_j$ for $i=1,\dots,n$; all $s_i$ are unary numbers; overflow bits $v_i$ are true iff $s_i>k$ (trang 2; Fig. 1, trang 3).

Clause set $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ for $k>0$ and $n>1$ (trang 2), verbatim grouping:

| Group | Clauses |
|---|---|
| Base, $i=1$ | $(\neg x_1\vee s_{1,1})$; $(\neg s_{1,j})$ for $1<j\le k$ |
| Step, $1<i<n$ | $(\neg x_i\vee s_{i,1})$; $(\neg s_{i-1,1}\vee s_{i,1})$ |
| Step, $1<i<n$, $1<j\le k$ | $(\neg x_i\vee\neg s_{i-1,j-1}\vee s_{i,j})$; $(\neg s_{i-1,j}\vee s_{i,j})$ |
| Overflow, $1<i<n$ | $(\neg x_i\vee\neg s_{i-1,k})$ |
| Final | $(\neg x_n\vee\neg s_{n-1,k})$ |

Special case $k=1$ (trang 2), as a single formula:

$$(\neg x_1\vee s_{1,1})\wedge(\neg x_n\vee\neg s_{n-1,1})\wedge\bigwedge_{1<i<n}\Big((\neg x_i\vee s_{i,1})\wedge(\neg s_{i-1,1}\vee s_{i,1})\wedge(\neg x_i\vee\neg s_{i-1,1})\Big)$$

"consists of $3n-4$ clauses (and $n-1$ additional encoding variables) and is thus—with regard to the number of clauses—superior to the naïve encoding for all $n>5$" (trang 2).

Behaviour (trang 3): if more than $k$ variables are true, "this can be detected by unit propagation alone, i.e. by a linear time decision procedure. Moreover, for a partial assignment that sets $k$ of the variables $x_i$ to true, the value of all other $x_i$'s can be derived by unit propagation."

## 4. Bộ đếm song song (Parallel counter)

Structure (trang 3–4): recursive halving of the inputs, binary half-counts, standard $m$-bit binary adder, then a comparator; "The comparator is not shown in Fig. 2" (trang 3). Gate budget: "$n-\lfloor\log n\rfloor-1$ full-adders and at most $\lfloor\log n\rfloor$ half-adders" (trang 3).

| Element | Clause set | Count | Page |
|---|---|---|---|
| Half-adder ($a\oplus b$) | $(a\vee\neg b\vee s_{out})$, $(\neg a\vee\neg b\vee c_{out})$, $(\neg a\vee b\vee s_{out})$ | 3 | 3 |
| Full-adder ($a\oplus b\oplus c$) | $(a\vee b\vee\neg c\vee s_{out})$, $(\neg a\vee b\vee c\vee s_{out})$, $(\neg a\vee\neg b\vee c_{out})$, $(a\vee\neg b\vee c\vee s_{out})$, $(\neg a\vee\neg b\vee\neg c\vee s_{out})$, $(\neg a\vee\neg c\vee c_{out})$, $(\neg b\vee\neg c\vee c_{out})$ | 7 | 3–4 |

Note: only implications are encoded, not equivalences, "due to the polarity-based simplification technique already used above and the observation that only ones have to be propagated to the outputs, but not zeroes" (trang 4).

Comparator (trang 4), with $k$ given as an $(m+1)$-bit binary number $k=k_m\dots k_0$ and $m=\lfloor\log n\rfloor$:

$$L(k_0)=\begin{cases}\{\{\neg s_0\}\} & \text{if } k_0=0\\ \emptyset & \text{if } k_0=1\end{cases}\qquad
L(k_i\dots k_0)=\begin{cases}\{\{\neg s_i\}\}\cup L(k_{i-1}\dots k_0) & \text{if } k_i=0\\ \{\{\neg s_i\}\}\otimes L(k_{i-1}\dots k_0) & \text{if } k_i=1\end{cases}$$

with clause distribution $A\otimes B=\{x\cup y\mid x\in A,\ y\in B\}$ (trang 4). "$L(k_m\dots k_0)$ is the clause set that ensures that the counter's output is less than $k$. It contains at most $m+1$ clauses." (trang 4)

## 5. Bảng 1 — so sánh (Table 1, trang 5)

| Encoding | #clauses | #aux. vars | decided |
|---|---|---|---|
| Naïve | $\binom{n}{k+1}$ | 0 | immediately |
| Sequential unary counter ($\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$) | $O(n\cdot k)$ | $O(n\cdot k)$ | by unit prop. |
| Parallel binary counter ($\mathrm{LT}^{\mathrm{PAR}}_{n,k}$) | $7n-3\lfloor\log n\rfloor-6$ | $2n-2$ | by search |
| Bailleux & Boufkhad [3] | $O(n^2)$ | $O(n\cdot\log n)$ | by unit prop. |
| Warners [4] | $8n$ | $2n$ | by search |

Comparison verdicts (trang 5): "With respect to the number of clauses required, our encoding $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ is the best ... however, it requires search to check whether the constraint is fulfilled or not. Among the encodings requiring no search is that of Bailleux&Boufkhad and our $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ encoding. The latter performs better for small values of $k$, whereas the former is better for large bounds."

## 6. Tiêu chí đánh giá (Evaluation criteria, trang 4)

1. the number of clauses required;
2. the number of additional propositional variables required;
3. the time needed to decide the encoding.

## 7. Ứng dụng nêu trong bài (Applications, trang 1)

Product configuration [1]; radio frequency assignment [2]; reconstructing images from computer tomographs [3].

## 8. Tuyên bố về hướng nghiên cứu (Stated future work, trang 5)

- Whether results from Boolean function complexity transfer to minimal clausal encodings: "It might be an interesting topic for future research".
- "looking for improved lower bounds is worthwhile and still expect much room for improvement here".
- "an experimental evaluation of the different encodings should be of great practical value".

> No experimental data, no benchmark, no solver run appears anywhere in the five pages. Any performance number would be an invention.

## 9. Số liệu về nguồn (Source metrics)

From `_inventory.md`: 1 PDF, 5 pages, 202,745 bytes, 12,063 extracted characters, text layer present on all pages, status "xong".

## Nguồn gốc (Provenance)

All rows trace to [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md). Items labelled *derived* were recomputed from the paper's own formulas as a cross-check; they add no new claim. Gaps are tracked in `_analysis_notes.md` and marked `[KHÔNG RÕ]`.
