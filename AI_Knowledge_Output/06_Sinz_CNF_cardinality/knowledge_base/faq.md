---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [FAQ, encoding choice, unit propagation, clause counts]
last_processed: 2026-12-10
---

# FAQ — Câu hỏi thường gặp

Answers are restricted to the five pages of Sinz (2005); page numbers in parentheses. Where the paper does not answer, the answer says so.

## A. Vấn đề & ký hiệu (Problem and notation)

**Q1. What exactly is a Boolean cardinality constraint here?**
A formula expressing "that at most (resp. at least) $k$ out of $n$ propositional variables are true" (trang 1). The paper's notation $\le_k(x_1,\dots,x_n)$ means "not more than $k$ of the $n$ variables $x_1,\dots,x_n$ are allowed to be true" (trang 1).

**Q2. Why not just use the obvious encoding?**
Because it explodes. Excluding all $(k+1)$-subsets needs $\binom{n}{k+1}$ clauses of length $k+1$, and at $k=\lceil n/2\rceil-1$ this is $O(2^{n}/\sqrt{n/2})$ (trang 1). The paper's goal is to do much better by counting instead of enumerating.

**Q3. What does "encoding" mean formally?**
Definition 1 (trang 2): a clause set $E$ over $V=\{x_1,\dots,x_n,s_1,\dots,s_m\}$ such that every assignment $\alpha$ of the $x_i$ has an extension to a model of $E$ if and only if $\alpha$ satisfies $\le_k$. The auxiliary variables are existentially quantified — the encoding only has to be *equisatisfiable per assignment*, not definitional.

**Q4. Does an encoding have to be unique / functional?**
No. Definition 1 only asks for *some* extension of each satisfying assignment (trang 2). This is exactly what allows dropping one direction of the gate equations (trang 2, 4).

## B. Hai mã hoá (The two encodings)

**Q5. What is the sequential counter encoding?**
$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$: a circuit computing the unary partial sums $s_i=\sum_{j=1}^{i}x_j$ (trang 2), translated to clauses. It has $2nk+n-3k-1$ clauses and $(n-1)\cdot k$ auxiliary variables (trang 2), summarised as $O(n\cdot k)$ clauses and $O(n\cdot k)$ variables in Theorem 1 (trang 3).

**Q6. How small is it for $k=1$?**
"$3n-4$ clauses (and $n-1$ additional encoding variables)", which beats the naive encoding on clause count "for all $n>5$" (trang 2).

**Q7. What is the parallel counter encoding?**
$\mathrm{LT}^{\mathrm{PAR}}_{n,k}$: a Muller–Preparata counter that halves the inputs recursively, counts each half in binary, adds the two counts with an $m$-bit adder, then compares the result with $k$ (trang 3). At most $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ auxiliary variables (trang 4, Theorem 2).

**Q8. Why are the gate encodings so small (3 clauses per half-adder, 7 per full-adder)?**
Because only implications are encoded, not equivalences: "only ones have to be propagated to the outputs, but not zeroes" (trang 4), a polarity-based simplification going back to Tseitin [5] and Jackson–Sheridan [6] (trang 2).

**Q9. What is the comparator doing, and how big is it?**
It "checks whether or not the counter value is less than $k$" (trang 3). Given $k=k_m\dots k_0$ in binary, the clause set $L(k_m\dots k_0)$ is defined recursively using $\cup$ and clause distribution $\otimes$, and "contains at most $m+1$ clauses" (trang 4).

**Q10. Is the comparator drawn in the figures?**
No for Fig. 2: "The comparator is not shown in Fig. 2" (trang 3). Fig. 1 shows the sequential circuit and a sub-circuit for one partial sum (trang 3).

## C. Chất lượng mã hoá (Encoding quality)

**Q11. Which encoding has the fewest clauses?**
$\mathrm{LT}^{\mathrm{PAR}}_{n,k}$, "the best, as can be seen from Table 1" (trang 5). Its bound is linear in $n$ with a $\lfloor\log n\rfloor$ correction.

**Q12. Which encodings avoid search?**
$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ and Bailleux–Boufkhad [3] are "decided by unit prop."; the naive one "immediately"; $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ and Warners [4] are "by search" (trang 5, Table 1).

**Q13. Why does the smallest encoding need search?**
The paper states the fact — $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ "requires search to check whether the constraint is fulfilled or not" — without a proof or a complexity analysis (trang 5). `[KHÔNG RÕ: bài không phân tích vì sao bộ đếm song song không quyết định được bằng unit propagation]`

**Q14. What exactly does unit propagation achieve on the sequential encoding?**
Two things (trang 3): (i) if more than $k$ variables are true, the violation "can be detected by unit propagation alone, i.e. by a linear time decision procedure"; (ii) if a partial assignment already sets $k$ of the variables true, "the value of all other $x_i$'s can be derived by unit propagation".

**Q15. Sequential or Bailleux–Boufkhad?**
Both avoid search. "The latter performs better for small values of $k$, whereas the former is better for large bounds" (trang 5) — i.e. $\mathrm{LT}^{\mathrm{SEQ}}$ wins for small $k$, Bailleux–Boufkhad for large $k$. The crossover is not quantified: `[KHÔNG RÕ: bài không cho ngưỡng k cụ thể]`.

**Q16. Can I conclude which encoding is fastest in a solver?**
No. The paper compares clause counts, auxiliary-variable counts and the decision mode only (trang 4), and explicitly says "an experimental evaluation of the different encodings should be of great practical value" (trang 5) — no experiments are reported.

## D. Giới hạn & cận dưới (Limits and lower bound)

**Q17. Is there a lower bound?**
Yes, but only quoted: "we have shown elsewhere that for all $n\in\mathbb{N}$ and all $k$ with $0\le k<n-1$, each clausal (CNF) encoding of $\le_k(x_1,\dots,x_n)$ requires at least $n$ clauses" (trang 5). The abstract announces it in the first person — "we prove a linear lower bound" (trang 1) — yet footnote 1 says proofs are omitted for space (trang 2). `[KHÔNG RÕ: chứng minh không nằm trong bài]`

**Q18. Does the paper encode at-least-$k$ or exactly-$k$?**
Only $\le_k$ gets clause sets. The abstract and the introductory definition mention "at most (resp. at least)" (trang 1), but no $\ge_k$ or $=_k$ encoding is written down in the five pages. `[KHÔNG RÕ: cách xử lý at-least-k không được trình bày]` See `topics/at-least-k-exactly-k-and-duality.md`.

**Q19. Are the paper's encodings provably optimal in size?**
The paper does not claim that. It proves/quotations a lower bound of $n$ clauses (trang 5) while its own encodings use $O(n\cdot k)$ or $\approx 7n$ clauses (trang 2, 4), so a gap remains; the paper calls for "improved lower bounds" and says it expects "much room for improvement" (trang 5).

**Q20. Does it matter that $k$ is given in binary for the comparator?**
Yes — the comparator construction assumes "$k$ is given as an $(m+1)$-bit binary number, say $k=k_m\dots k_0$" with $m=\lfloor\log n\rfloor$ (trang 4). The number of comparator clauses depends on the bit pattern of $k$, bounded by $m+1$.

## Nguồn gốc (Provenance)

Grounded in [raw/pdf/sinz_2005_cnf_cardinality.md](raw/pdf/sinz_2005_cnf_cardinality.md), pages 1–5. Every answer carries a page reference; the two `[KHÔNG RÕ]` markers name gaps in the source rather than in the KB.
