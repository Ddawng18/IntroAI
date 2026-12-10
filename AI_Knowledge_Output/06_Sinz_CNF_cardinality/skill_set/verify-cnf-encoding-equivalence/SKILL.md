---
source: raw/pdf/sinz_2005_cnf_cardinality.md
topics: [skill, verification, Definition 1, counterexample]
last_processed: 2026-12-10
---

# verify-cnf-encoding-equivalence

## Objective (Mục tiêu)

Decide whether a given clause set $E$ over $\{x_1,\dots,x_n,s_1,\dots,s_m\}$ really is a clausal encoding of $\le_k(x_1,\dots,x_n)$ under Definition 1 of Sinz (2005) (trang 2): for **every** assignment $\alpha$ of the $x_i$, there is an extension $\alpha^{*}$ that models $E$ **iff** at most $k$ of the $x_i$ are true. Report pass/fail per property, with a concrete counterexample for each failure.

## When to use (Khi nào dùng)

- Immediately after generating an encoding (own or third-party), before shipping.
- When a solver returns "satisfiable" for an assignment that should violate the bound, or "unsatisfiable" for one that should satisfy it.
- When checking that a claimed clause count matches the paper's closed forms (trang 2, 4).
- When auditing whether a claimed "unit-propagation decidable" property actually holds (trang 3).
- Not for: proving runtime behaviour, comparing solver speed, or validating encodings of constraints other than at-most-$k$.

## Required inputs (Đầu vào cần thiết)

| Input | Required | Notes |
|---|---|---|
| Clause set $E$ | yes | DIMACS or clause list |
| $n$ | yes | Number of constraint variables |
| $k$ | yes | Bound; check $k>0$, $n>1$ against the paper's domain (trang 2) |
| Auxiliary variable set | yes | To separate $x$-variables from $s$-variables |
| Claimed identity | no | e.g. "$\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$" — enables count checking |
| Claimed properties | no | "unit-propagation decidable", "3n−4 clauses", ... |

## Step-by-step (Các bước)

1. **Restate the contract.** Quote Definition 1 verbatim (trang 2): $E$ is an encoding iff $\forall\alpha\,\big(\exists\alpha^{*}\supseteq\alpha:\ \alpha^{*}\models E \iff |\{i:\alpha(x_i)=1\}|\le k\big)$. Auxiliary variables are existentially quantified — never report them as part of the answer.
2. **Structural checks.** Every variable in $E$ is either some $x_i$ or a declared auxiliary; no clause is empty or tautological; no $x_i$ is missing from the constraint's scope.
3. **Count check.** Sequential: $2nk+n-3k-1$ clauses and $(n-1)k$ auxiliaries; $k=1$: $3n-4$ and $n-1$ (trang 2). Parallel: at most $7n-3\lfloor\log n\rfloor-6$ clauses and $2n-2$ auxiliaries (trang 4). A mismatch is either a bug or a different (renamed) encoding — decide which, do not hand-wave.
4. **Exhaustive equivalence test (small $n$).** For every $\alpha\in\{0,1\}^n$ with $n\le 8$: solve $E\wedge\alpha$ over the auxiliary variables only. If $|\alpha|\le k$ and the result is UNSAT → **incompleteness** (satisfying assignment has no extension). If $|\alpha|>k$ and the result is SAT → **unsoundness** (violating assignment has an extension). Exhaustive, not random.
5. **Minimise each counterexample.** Report the smallest violating $\alpha$ and the extension $\alpha^{*}$ that witnesses it; shrink by flipping single variables while the witness survives.
6. **Propagation check (sequential only, if claimed).** (a) Set $k+1$ variables to true as units; unit propagation alone must derive a conflict, with no decisions (trang 3). (b) Set exactly $k$ variables true; unit propagation must fix every remaining $x_j$ (trang 3). Any decision needed ⇒ the property does not hold for this clause set.
7. **Scope check.** If the encoding is claimed for at-least or exactly, reject the attribution: the paper encodes only $\le_k$ (trang 2–4, against trang 1). For $\ge_k$ the dualised clause set must be checked against $\le_{n-k}(\neg x)$ *(derived)*.
8. **Report.** One line per property: PASS / FAIL / NOT CLAIMED, the evidence (count, witness, propagation trace), and the page the property comes from.

## Rules & constraints (Quy tắc & ràng buộc)

- **Exhaustive or structural — never random sampling** as the only evidence. Random tests are a smoke test, not a proof.
- **Existential auxiliaries.** A failing extension search must explore all auxiliary assignments (a SAT call does); do not fix $s$-values heuristically.
- **Uniqueness is not required.** Multiple extensions are fine; Definition 1 only asks for existence (trang 2).
- **Non-definitional is fine.** Missing converse implications are correct, not a bug (trang 2, 4). Do not "repair" them by adding clauses.
- **Do not conflate encoding correctness with propagation strength.** A correct encoding may still need search (trang 5, Table 1).
- **Never claim a paper guarantee you did not test.** "Unit propagation decides it" is a claim of trang 3; either test it or mark it untested.
- **Recount after every edit.** Any repair changes the closed-form count and must be re-checked.

## Ví dụ (Example)

Claimed $\mathrm{LT}^{\mathrm{SEQ}}_{n,k}$ for $n=4$, $k=2$, but the final clause is missing. Full set has $2\cdot4\cdot2+4-3\cdot2-1=13$ clauses; the candidate has 12. Missing: $(\neg x_4\vee\neg s_{3,2})$ (trang 2, final clause).

Take $\alpha$: $x_1=0$, $x_2=x_3=x_4=1$ — three true variables, so $\alpha$ violates $\le_2$ and must be rejected. Test the candidate:

- $(\neg x_1\vee s_{1,1})$ satisfied with $s_{1,1}=0$; $(\neg s_{1,2})$ forces $s_{1,2}=0$.
- $i=2$: $(\neg x_2\vee s_{2,1})$ ⇒ $s_{2,1}=1$; $(\neg x_2\vee\neg s_{1,1}\vee s_{2,2})$ satisfied since $s_{1,1}=0$; $(\neg s_{1,2}\vee s_{2,2})$ satisfied.
- $i=3$: $(\neg x_3\vee s_{3,1})$ ⇒ $s_{3,1}=1$; $(\neg x_3\vee\neg s_{2,1}\vee s_{3,2})$ ⇒ $s_{3,2}=1$; $(\neg x_3\vee\neg s_{2,2})$ ⇒ $s_{2,2}=0$.
- The one clause that would fire, $(\neg x_4\vee\neg s_{3,2})$, is absent.

So the extension $\alpha^{*}=(s_{1,1},s_{1,2},s_{2,1},s_{2,2},s_{3,1},s_{3,2})=(0,0,1,0,1,1)$ models the candidate ⇒ **unsound**. Verdict: FAIL, witness $\alpha=(0,1,1,1)$, page 2 for the missing clause. With the clause restored, $\alpha$ becomes UNSAT because $s_{3,2}=1$ and $x_4=1$ falsify it — encoding sound again.

## Common errors (Lỗi thường gặp)

1. **Testing only satisfying assignments** — this detects incompleteness but never unsoundness. Both directions are needed.
2. **Treating a found extension as proof of correctness** without checking $\alpha$ against $\le_k$ first.
3. **Requiring a unique extension** and rejecting a correct encoding.
4. **"Fixing" missing converses** — that is a different, larger encoding (trang 4).
5. **Running the check at only one $(n,k)$**, e.g. $k=1$ (where $3n-4$ hides group errors) instead of $k\ge2$ (where the $j$-indexed groups appear).
6. **Ignoring the case $k=n-1$**: the paper's lower bound excludes it (trang 5), so bound-based arguments do not apply there.
7. **Confusing "no decision needed to detect a violation"** with "the constraint is entailed by unit propagation".
8. **Skipping the clause-count check** and therefore validating a set that silently drops or duplicates a group.

## Acceptance criteria (Tiêu chí nghiệm thu)

- [ ] Exhaustive check over all $2^n$ assignments for at least one $n\le 8$ (ideally several $k$), with $\ge_k(x)\equiv\le_{n-k}(\neg x)$ applied first if needed.
- [ ] Both directions reported separately: soundness (no violating $\alpha$ extendable) and completeness (every satisfying $\alpha$ extendable).
- [ ] Clause and auxiliary-variable counts match the relevant closed form (trang 2 or 4).
- [ ] Propagation claims tested explicitly (conflict from $k+1$ units; forced values from $k$ units) or marked untested (trang 3).
- [ ] Every FAIL comes with a minimal witness $\alpha$ and its extension $\alpha^{*}$.
- [ ] Scope of the verdict stated: at-most-$k$ only, or explicitly labelled derived for other forms.
- [ ] Report cites the page behind each checked property.

## KB references (Tham chiếu KB)

- [Sequential counter encoding](../../knowledge_base/topics/sequential-counter-encoding.md) — the clause groups you are checking, and the propagation claims.
- [Parallel counter encoding](../../knowledge_base/topics/parallel-counter-encoding.md) — comparator and adder clauses, Theorem 2.
- [Cardinality constraints and applications](../../knowledge_base/topics/cardinality-constraints-and-applications.md) — Definition 1 in context.
- [At-least-k, exactly-k and duality](../../knowledge_base/topics/at-least-k-exactly-k-and-duality.md) — scope traps.
- [Facts & data](../../knowledge_base/facts_and_data.md) — closed forms and Table 1.
- Raw text: [raw/pdf/sinz_2005_cnf_cardinality.md](../../knowledge_base/raw/pdf/sinz_2005_cnf_cardinality.md).

## Provenance (Nguồn gốc)

- Source: Carsten Sinz, *Towards an Optimal CNF Encoding of Boolean Cardinality Constraints*, CP 2005 — Definition 1 (trang 2), propagation claims (trang 3), Theorem 2 and Table 1 (trang 4–5).
- The counterexample in "Ví dụ" was derived from the printed clause groups on trang 2; it is not printed in the paper.
- KB built 2026-12-10.
