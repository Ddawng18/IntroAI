---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [cardinality constraints, applications, naive encoding, CNF, SAT]
last_processed: 2026-12-10
---

# Ràng buộc lực lượng & ứng dụng (Cardinality constraints and applications)

## Bản đồ tiết mục (Section map)

| Trang PDF | Mục (Section) | Nội dung (Content) |
|---|---|---|
| 1 | Abstract | Two novel encodings ($7n$ clauses / $2n$ variables; $O(n\cdot k)$ clauses with unit-propagation detection) and a linear lower bound |
| 1 | §1 Introduction | Definition of $\le_k(x_1,\dots,x_n)$, applications, why CNF, the naive encoding and its $\binom{n}{k+1}$ cost, the count-and-compare programme |
| 1–2 | §1 → §2 transition | Auxiliary encoding variables $s_1,\dots,s_m$ admitted; optimality target defined as "typically minimizing the number of clauses" |
| 2 | Definition 1 | Formal notion of clausal encoding (used by both later encodings) |

## Tóm tắt (Summary)

A Boolean cardinality constraint puts a numerical bound on how many propositional variables may be true simultaneously. The paper's running form is $\le_k(x_1,\dots,x_n)$: "not more than $k$ of the $n$ variables $x_1,\dots,x_n$ are allowed to be true" (trang 1). Such constraints "arise frequently out of the encoding of real-world problems, e.g. in product configuration, radio frequency assignment or in reconstructing images form computer tomographs [1–3]" (trang 1).

Because SAT solvers consume CNF, the constraint must be compiled into clauses (trang 1). The textbook compilation — exclude every $(k+1)$-subset — costs $\binom{n}{k+1}$ clauses of length $k+1$, degenerating to $O(2^{n}/\sqrt{n/2})$ at $k=\lceil n/2\rceil-1$ (trang 1). The paper's remedy is not a cleverer enumeration but a different object: "build a count-and-compare hardware circuit and then translate this circuit to CNF", with auxiliary variables $s_1,\dots,s_m$ admitted alongside $x_1,\dots,x_n$ (trang 1). This topic covers the problem statement, the applications and the baseline; the two circuits are treated in the next two topics.

## Nội dung chi tiết (Detailed content)

**The constraint.** Cardinality constraints "put numerical restrictions on the number of propositional variables that are allowed to be true at the same time" (trang 1). The paper writes the at-most form as $\le_k(x_1,\dots,x_n)$ and reads it as a bound on the number of simultaneously true variables among $x_1,\dots,x_n$ (trang 1). The mirrored form, at least $k$, is announced in the same sentence — "at most (resp. at least) $k$ out of $n$ propositional variables are true" (trang 1) — but the five pages build clause sets only for $\le_k$ (trang 2, 3). That asymmetry is the subject of `at-least-k-exactly-k-and-duality.md`.

**Why it matters.** The three applications named in the introduction are cited, not developed: product configuration [1], radio frequency assignment [2], and reconstructing images from computer tomographs [3] (trang 1). Their common shape is a combinatorial configuration problem with quotas, where a quota is naturally a cardinality bound. Progress in propositional satisfiability is the second motivation: "With considerable progress made over the last years in solving propositional satisfiability (SAT) instances, interest increased in tackling problems that include cardinality constraints using SAT-solvers" (trang 1).

**Why CNF.** CNF is "the predominant input language of modern SAT-solvers" (trang 1); any richer constraint language must be paid for in clauses, so clause count is the currency.

**The naive encoding.** Excluding all combinations of $k+1$ simultaneously true variables gives

$$\bigwedge_{\substack{M\subseteq\{1,\dots,n\}\\|M|=k+1}}\ \bigvee_{i\in M}\neg x_i$$

"which requires $\binom{n}{k+1}$ clauses of length $k+1$" (trang 1). The blow-up is worst in the middle of the range: "In the worst case of $k=\lceil n/2\rceil-1$ this amounts to $O(2^{n}/\sqrt{n/2})$ clauses" (trang 1). Two properties are worth naming. First, the naive encoding uses **no auxiliary variables** (trang 5, Table 1) — it is the only encoding in the comparison with zero. Second, it is **decided immediately** (trang 5, Table 1): a violated constraint is witnessed by a single falsified clause, so no propagation or search is required to detect it. The paper does not spell out this reading, but Table 1's "immediately" is the only entry that can mean it.

**The encoding paradigm.** "The general idea of these improved encodings is to build a count-and-compare hardware circuit and then translate this circuit to CNF. Besides the constraint's variables $x_1,\dots,x_n$, additional encoding variables $s_1,\dots,s_m$ will be allowed." (trang 1) The two halves of that sentence are the two levers of the paper: a *counting* circuit (sequential or parallel) and a *comparison* against $k$. Auxiliary variables are what make the counting compact, and they are legitimate because Definition 1 only requires an existential extension, not a definitional one (trang 2).

**The optimality target.** The paper formalises what "optimal" means before optimising: "we are looking for an optimal encoding (typically minimizing the number of clauses) according to the following definition" (trang 1–2). So the optimisation objective is clause count, with auxiliary-variable count as a secondary axis (trang 4), and decision time as a third (trang 4). Definition 1 then pins down correctness independently of size (trang 2).

## Công thức & số liệu (Formulas & figures)

| Đại lượng (Quantity) | Giá trị (Value) | Trang |
|---|---|---|
| Constraint form | $\le_k(x_1,\dots,x_n)$ | 1 |
| Naive clause count | $\binom{n}{k+1}$, clauses of length $k+1$ | 1 |
| Naive worst case | $k=\lceil n/2\rceil-1\Rightarrow O(2^{n}/\sqrt{n/2})$ | 1 |
| Naive auxiliary variables | $0$ | 5 (Table 1) |
| Naive decision mode | immediately | 5 (Table 1) |
| Variables in an encoding | $V=\{x_1,\dots,x_n,s_1,\dots,s_m\}$ | 2 |

## Ngoại lệ & cảnh báo (Exceptions & caveats)

- **"resp. at least" is not followed through.** The definition sentence covers at-most and at-least (trang 1); only at-most is encoded (trang 2, 3). Do not attribute a $\ge_k$ clause set to this paper.
- **The worst-case claim is asserted, not derived.** $O(2^{n}/\sqrt{n/2})$ at the middle binomial coefficient is stated without asymptotics (trang 1). `[KHÔNG RÕ: bài không dẫn chứng asymptotic]`
- **Applications are citations, not case studies.** No instance, size or solver result is reported (trang 1; no experiment appears on trang 5).
- **Auxiliary variables are not free in practice.** Admitting $s_1,\dots,s_m$ enlarges the variable set, and the paper tracks that cost separately (trang 4, 5). Size claims must always be read as a pair (clauses, variables).
- **No claim that the naive encoding is useless.** It has zero auxiliary variables and immediate detection (trang 5); the objection is exponential growth, not incorrectness.

## Nguồn gốc (Provenance)

- Base text: [raw/pdf/sinz_2005_cnf_cardinality.md](../raw/pdf/sinz_2005_cnf_cardinality.md) — pages 1–2, Definition 1 on page 2.
- Inventory: [_inventory.md](../_inventory.md) (1 PDF, 5 pages).
- All page references are PDF pages, matching the `## [trang N]` markers in the raw file.

## Chủ đề liên quan (Related topics)

- [Mã hoá bằng bộ đếm tuần tự (Sequential counter encoding)](sequential-counter-encoding.md) — the first count-and-compare circuit.
- [Mã hoá bằng bộ đếm song song (Parallel counter encoding)](parallel-counter-encoding.md) — the second, clause-count-optimal one.
- [At-least-k, exactly-k và tính đối ngẫu](at-least-k-exactly-k-and-duality.md) — what the "resp. at least" leaves open.
- [Độ phức tạp kích thước & cận dưới](size-complexity-and-lower-bound.md) — the optimality target quantified.
- [So sánh các mã hoá](encoding-comparison.md) — Table 1 puts the naive encoding next to the four alternatives.
