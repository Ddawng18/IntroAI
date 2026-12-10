---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [skill, CNF generation, sequential counter, parallel counter]
last_processed: 2026-12-10
---

# encode-cardinality-constraint-into-cnf

## Objective (Mục tiêu)

Produce a CNF clause set that is a clausal encoding of "at most $k$ of $n$ variables $x_1,\dots,x_n$ are true" in the sense of Definition 1 of Sinz (2005) (trang 2), using the sequential counter $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ (trang 2) or the parallel counter $\mathrm{LT}^{\mathrm{PAR}}_{n,k}$ (trang 3–4), together with a verified clause count: $2nk+n-3k-1$, $3n-4$ for $k=1$, or $7n-3\lfloor\log n\rfloor-6$.

## When to use (Khi nào dùng)

- A constraint is literally a cardinality bound over positive literals: at most $k$ of a set of Boolean variables may be true (trang 1).
- The target is CNF/DIMACS for a SAT solver, so auxiliary encoding variables are allowed (trang 1–2).
- At least / exactly is involved → dualise first ("at least" is outside the paper; see Rules).
- Not for: weighted/PB constraints, pseudo-Boolean optimisation, constraints over non-Boolean domains — none is treated in the five pages.

## Required inputs (Đầu vào cần thiết)

| Input | Required | Default | Notes |
|---|---|---|---|
| $n$ | yes | — | Number of constrained variables |
| $k$ | yes | — | Bound; paper's domain is $k>0$, $n>1$ (trang 2) |
| Variable names $x_1..x_n$ | yes | `x1..xn` | Must be positive literals in the constraint |
| Encoding choice | no | sequential | `seq` or `par`; if unknown, run `choose-cardinality-encoding` |
| Auxiliary namespace | no | `s` | Required if composing several constraints |
| Output format | no | DIMACS | Alternative: clause list in LaTeX |

## Step-by-step (Các bước)

1. **Normalise the constraint.** Confirm the form is $\le_k(x_1,\dots,x_n)$ (trang 1). If the request is "at least $k$", rewrite it as $\le_{n-k}(\neg x_1,\dots,\neg x_n)$ *(derived: not in the paper)* and mark the result as derived.
2. **Check the domain.** Paper's clause set is stated for $k>0$ and $n>1$ (trang 2). If $k\ge n$ the constraint is a tautology; if $k=0$ every $x_i$ must be false. Both cases lie outside the paper — handle them by direct simplification and say so. `[KHÔNG RÕ: bài không nêu k=0 hoặc k≥n]`
3. **Pick the encoding.** Sequential if unit-propagation decidability or small $k$ matters (trang 3); parallel if clause count dominates and search is acceptable (trang 5).
4. **Allocate auxiliary variables.** Sequential: $(n-1)\cdot k$ variables $s_{i,j}$ with $1\le i\le n-1$, $1\le j\le k$ (trang 2). Parallel: up to $2(n-1)$ sum/carry bits plus counter outputs $s_0..s_m$ with $m=\lfloor\log n\rfloor$ (trang 3–4).
5. **Emit the sequential groups** for $k>0$, $n>1$ (trang 2), in this order:
   - $(\neg x_1\vee s_{1,1})$ and $(\neg s_{1,j})$ for $1<j\le k$;
   - for each $1<i<n$: $(\neg x_i\vee s_{i,1})$, $(\neg s_{i-1,1}\vee s_{i,1})$, then $(\neg x_i\vee\neg s_{i-1,j-1}\vee s_{i,j})$ and $(\neg s_{i-1,j}\vee s_{i,j})$ for $1<j\le k$, then $(\neg x_i\vee\neg s_{i-1,k})$;
   - $(\neg x_n\vee\neg s_{n-1,k})$.
6. **Special-case $k=1$** (trang 2): $(\neg x_1\vee s_{1,1})\wedge(\neg x_n\vee\neg s_{n-1,1})\wedge\bigwedge_{1<i<n}\big((\neg x_i\vee s_{i,1})\wedge(\neg s_{i-1,1}\vee s_{i,1})\wedge(\neg x_i\vee\neg s_{i-1,1})\big)$ — $3n-4$ clauses, $n-1$ variables.
7. **Emit the parallel groups** if chosen: 3 clauses per half-adder $\{(a\vee\neg b\vee s_{out}),(\neg a\vee\neg b\vee c_{out}),(\neg a\vee b\vee s_{out})\}$; 7 clauses per full-adder (trang 3–4); then the comparator clause set $L(k_m\dots k_0)$ with $L(k_0)=\{\{\neg s_0\}\}$ if $k_0=0$ else $\emptyset$, and $L(k_i\dots k_0)=\{\{\neg s_i\}\}\cup L(\cdot)$ if $k_i=0$, $\{\{\neg s_i\}\}\otimes L(\cdot)$ if $k_i=1$ (trang 4).
8. **Count and check.** Sequential: $2nk+n-3k-1$ clauses, $(n-1)k$ variables (trang 2). Parallel: at most $7n-3\lfloor\log n\rfloor-6$ clauses, $2n-2$ variables (trang 4). A mismatch is a bug — recount per group ($2k+1$ per interior index for sequential).
9. **Emit DIMACS** (header `p cnf V C`, one line per clause) and record the construction + counts in a provenance note.
10. **Hand off to verification** (`verify-cnf-encoding-equivalence`); never ship unchecked.

## Rules & constraints (Quy tắc & ràng buộc)

- **Definition 1 is binding** (trang 2): auxiliary variables are existential; every satisfying assignment must extend to a model, every violating one must not.
- **Do not add the converse implications.** The paper drops one direction by polarity (trang 2, 4). Adding them changes the size and is no longer this encoding.
- **Keep the base clauses** $(\neg s_{1,j})$ for $1<j\le k$: without them the unary prefix invariant is lost.
- **Keep the final clause** $(\neg x_n\vee\neg s_{n-1,k})$: dropping it makes the encoding unsound for assignments whose $(k+1)$-st true variable is $x_n$ (counterexample in `verify-cnf-encoding-equivalence`).
- **Never share auxiliary variables** between two cardinality constraints; union clause sets only with disjoint $s$-namespaces.
- **At-most only.** For $\ge_k$ dualise and label derived; for $=_{\!k}$ conjoin both and label derived. The paper provides neither (trang 1 vs 2–4).
- **Cite pages, not memory.** Every emitted group must be traceable to trang 2 or 3–4.
- **No size "improvements".** Do not optimise clauses beyond the paper's forms while still calling the result $\mathrm{LT}^{\mathrm{SEQ}}$/$\mathrm{LT}^{\mathrm{PAR}}$.

## Ví dụ (Example)

Encode at most 2 of $\{x_1,\dots,x_5\}$ sequentially: $n=5$, $k=2$ → $(n-1)k=8$ variables $s_{1,1},s_{1,2},\dots,s_{4,2}$, and $2\cdot5\cdot2+5-3\cdot2-1=18$ clauses (trang 2).

- Base: `(¬x1 ∨ s1,1)`, `(¬s1,2)` — 2 clauses.
- $i=2$: `(¬x2 ∨ s2,1)`, `(¬s1,1 ∨ s2,1)`, `(¬x2 ∨ ¬s1,1 ∨ s2,2)`, `(¬s1,2 ∨ s2,2)`, `(¬x2 ∨ ¬s1,2)` — 5.
- $i=3$: `(¬x3 ∨ s3,1)`, `(¬s2,1 ∨ s3,1)`, `(¬x3 ∨ ¬s2,1 ∨ s3,2)`, `(¬s2,2 ∨ s3,2)`, `(¬x3 ∨ ¬s2,2)` — 5.
- $i=4$: `(¬x4 ∨ s4,1)`, `(¬s3,1 ∨ s4,1)`, `(¬x4 ∨ ¬s3,1 ∨ s4,2)`, `(¬s3,2 ∨ s4,2)`, `(¬x4 ∨ ¬s3,2)` — 5.
- Final: `(¬x5 ∨ ¬s4,2)` — 1.

Total $2+5+5+5+1=18$ ✔ and per interior index $2k+1=5$ ✔. Sanity: $x_1=x_2=x_3=1$ must be rejected — $s_{2,2}$ is forced by `(¬x3 ∨ ¬s2,2)`, conflict; $x_2=x_3=1$ with $x_1=0$ must be accepted — set $s_{1,\cdot}=0$, $s_{3,2}=s_{4,2}=1$, all clauses satisfied.

## Common errors (Lỗi thường gặp)

1. **Encoding at-least-$k$ by passing $k$ unchanged** to the at-most construction. Correct: $k'=n-k$ over negated variables *(derived)*.
2. **Omitting $(\neg s_{1,j})$** for $1<j\le k$, so $s_{1,2}$ may be set true and over-constrains later steps.
3. **Omitting the final clause**, so $k+1$ true variables that include $x_n$ go undetected.
4. **Assuming the encoding is definitional** and using $s_{i,j}\Rightarrow\ldots$ in a proof.
5. **Counting wrong**: forgetting that the step group has $2k+1$ clauses, not $2k+2$, because the digit-1 pair and the digit-$j$ pairs overlap at $j=1$.
6. **Reusing $s_{i,j}$ names** across two constraints, silently conjoining counters.
7. **Reporting "7n clauses"** instead of $7n-3\lfloor\log n\rfloor-6$ (trang 4), or $2n$ instead of $2n-2$ auxiliary variables.
8. **Using $\lceil\log n\rceil$** where the paper uses $m=\lfloor\log n\rfloor$ ("logarithmus dualis", trang 3–4).

## Acceptance criteria (Tiêu chí nghiệm thu)

- [ ] Clause count equals the closed form: $2nk+n-3k-1$, or $3n-4$ for $k=1$, or $\le 7n-3\lfloor\log n\rfloor-6$ (trang 2, 4).
- [ ] Auxiliary-variable count equals $(n-1)k$, or $n-1$ for $k=1$, or $2n-2$ (trang 2, 4).
- [ ] Every clause in the output matches one of the paper's groups (no added converses, no missing groups).
- [ ] The set passes `verify-cnf-encoding-equivalence` for $n\le 6$ exhaustively.
- [ ] No auxiliary variable name is shared with another constraint.
- [ ] Provenance note cites trang 2 or 3–4 for each group and labels any derived step.
- [ ] Any at-least/exactly extension is explicitly marked derived, not attributed to the paper.

## KB references (Tham chiếu KB)

- [Sequential counter encoding](../../knowledge_base/topics/sequential-counter-encoding.md) — clause groups, counts, Theorem 1, propagation.
- [Parallel counter encoding](../../knowledge_base/topics/parallel-counter-encoding.md) — adder and comparator clauses, Theorem 2.
- [Cardinality constraints and applications](../../knowledge_base/topics/cardinality-constraints-and-applications.md) — the constraint form and Definition 1.
- [Facts & data](../../knowledge_base/facts_and_data.md) — all formulas and counts in one table.
- [Glossary](../../knowledge_base/glossary.md) — $s_{i,j}$, overflow bit, unary representation, Tseitin.
- Raw text: [raw/pdf/sinz_2005_cnf_cardinality.md](../../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md).

## Provenance (Nguồn gốc)

- Source: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005 — pages 2 (clause set, counts), 3 (Theorem 1, propagation, adders), 4 (comparator, Theorem 2).
- KB built 2026-12-10; all quoted clause forms are verbatim from the extraction.
- The at-least dualisation in Step 1 is this KB's derivation, not the paper's.
