---
name: handle-special-result-values
description: Decide and document what a producer returns when its result is a degenerate or "impossible" value (TRUE clause, absent key, unsatisfiable search), choosing among a sentinel value, an exception, and null. Use when a type deliberately has no representation for a legitimate outcome.
---
# Mục tiêu (Objective)

Force an explicit, documented decision for the case a type cannot represent — the lecture's example is a clause that becomes TRUE when a literal is added to it, while "clause is disjunction of set of literals; empty means FALSE, **no rep of TRUE**" (trang 23). The question is stated on trang 24: "what should add, reduce return when result is TRUE? eg, add S to {S}". The deliverable is a decision plus its consequences, chosen from the three options the deck names, with the reasoning it supplies.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not)

**Use when**
- A producer can compute a value that the abstraction deliberately does not represent (TRUE clause, trang 23–24).
- An observer must answer for a key that may be missing — the deck resolves this one by returning a domain value (`Bool.UNDEFINED`, trang 22).
- A search returns "no solution" and must distinguish that from "no work to do" (`solve` returns `null` for unsat, trang 18).
- You are about to write a `null` return or a `throw` and cannot yet say why.

**Do not use when**
- The value is representable after all — extend the type instead of inventing a signal (general engineering judgement, not a slide claim).
- The failure is a programming error (a violated precondition, an impossible state): then an exception is the conventional answer, and the deck's caution — "exceptions are awkward; in Java, best used only when not expected" (trang 24) — does not forbid it.
- The result is genuinely on the normal path *and* has an obvious domain value: then return that value, as `get` returns `Bool.UNDEFINED` (trang 22).

# Đầu vào cần có (Required inputs)

1. **The type's value set**, including what it deliberately omits ("no rep of TRUE", trang 23).
2. **The exact call that can produce the degenerate result** — e.g. "add S to {S}" (trang 24).
3. **The caller's obligation**: can the caller test the outcome cheaply, and will the compiler force it to?
4. **The contract of sibling operations** — `reduce` returning `null` and `solve` returning `null` may coexist in one module (trang 18).
5. **Whether the case is expected or exceptional** in normal operation (trang 24).

# Quy trình từng bước (Step-by-step procedure)

1. **Name the missing value.** Write the sentence "the type has no representation of X" (trang 23).
2. **Find every producer that can reach X** and list them (`add`, `reduce`, trang 23–24).
3. **Enumerate the three options** in the deck's own terms (trang 24):
   - "create clause for special value TRUE";
   - "throw an exception";
   - "return `null`".
4. **Score each against the deck's three considerations** (trang 24):
   - "clause set should not contain vacuous TRUE clauses" → argues for *not* materialising a TRUE clause in the data;
   - "exceptions are awkward; in Java, best used only when not expected" → argues against exceptions for an expected case;
   - "compiler doesn't ensure that null return value is checked" → the risk of `null`.
5. **Pick one and write it into the type's documentation** in one sentence per producer.
6. **Make the caller handle it explicitly** — the lecture's caller does: `Clause r = c.reduce(l); if (r != null) reducedClauses = reducedClauses.add(r);` (trang 18). Without that test the clause list silently contains a bogus clause.
7. **Check for collisions with other uses of the same signal in the module.** In `solve`, `null` already means "unsatisfiable" (`if (c.isEmpty()) return null;`, trang 18). If two meanings coexist, either document both at their call sites or choose a distinguishable signal.
8. **Test both outcomes** of every affected producer, including the case that motivated the decision ("add S to {S}", trang 24).
9. **Prefer a domain value when one exists** — the `Environment.get` precedent: absence is not `null` but `Bool.UNDEFINED` (trang 22).

# Quy tắc & ràng buộc (Rules & constraints)

- **Silence is not an option**: an undocumented degenerate result is a defect waiting for a caller (trang 24).
- **Do not let a vacuous value into a collection** — "clause set should not contain vacuous TRUE clauses" (trang 24).
- **Do not throw for an expected outcome**; the deck's phrasing "best used only when not expected" (trang 24) is the whole criterion it offers.
- **If you return `null`, you own the checking** — no compiler help (trang 24).
- **One signal, one meaning.** If `null` already means "unsatisfiable" in the module, adding "became TRUE" to the same token creates a trap the deck itself leaves in place (trang 18) — document it, or avoid it.
- **A domain value beats a signal when one exists** — `Bool.UNDEFINED` is the model (trang 22, 21).
- **The degenerate case must be reachable in a test**, not only in argument (trang 24's own example).

# Ví dụ (input → output)

**Input**

> `Clause` has `add(Literal l)` and `reduce(Literal l)`. The empty clause means FALSE and there is no representation of TRUE. What should `add` return for `add S to {S}`, and what should `reduce` return when the literal it sets to TRUE satisfies the clause?

**Output (decision record)**

| Producer | Degenerate case | Decision | Caller obligation |
|---|---|---|---|
| `Clause.add(l)` | the clause already contains `l`, so it is unconditionally true | return `null` (reject the sentinel-clause option because "clause set should not contain vacuous TRUE clauses", trang 24) | test for `null` before adding to the clause list |
| `Clause.reduce(l)` | setting `l` TRUE satisfies the whole clause | return `null` | `if (r != null) reducedClauses = reducedClauses.add(r);` (trang 18) |
| `Environment.get(v)` | no mapping for `v` | return `Bool.UNDEFINED`, a domain value — not `null` (trang 22) | none; compare against `Bool.TRUE` / `Bool.FALSE` |
| `solve(clauses)` | an empty clause was found | return `null` = unsatisfiable (trang 18) | test for `null` to mean unsat |

**Resulting code shape** (the lecture's own caller):

```java
Clause r = c.reduce(l);
if (r != null)
  reducedClauses = reducedClauses.add(r);
```

(trang 18).

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Cause | Fix |
|---|---|---|
| A vacuous clause appears in the clause list | sentinel-TRUE option implemented by inserting a TRUE clause | drop it at the producer, per trang 24 |
| Caller crashes on `null` | producer returned `null`, caller assumed a value | either check at every call site or switch to a domain value (trang 22, 24) |
| Callers catch an exception they never expect | exception used for a normal outcome | use `null` or a domain value instead (trang 24) |
| Two different failures are indistinguishable | same signal reused in one module (`null` = unsat vs `null` = became TRUE, trang 18) | document both meanings at each call site, or use distinguishable results |
| Behaviour changes when a clause becomes a tautology | nobody wrote the decision down | write the per-producer decision record (trang 24) |
| `NullPointerException` deep in `solve` | the `null` from `reduce` was treated as an `Exception`-free value | add the explicit test as on trang 18 |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

1. Every producer that can reach a non-representable value has a documented result (trang 24).
2. The chosen option is one of the three, and the reason cites the deck's considerations (trang 24).
3. The degenerate case is covered by a test that mirrors "add S to {S}" (trang 24).
4. No vacuous value enters a collection (trang 24).
5. Callers test the signal explicitly, as `reduceClauses` does (trang 18).
6. Any reuse of one signal for two meanings is documented at both sites (trang 18).
7. Where a domain value existed, it was used instead of a signal (trang 22).

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/04-bool-environment-clause-operations.md`](../../knowledge_base/topics/04-bool-environment-clause-operations.md) — the `add`/`reduce` decision in full.
- [`../../knowledge_base/topics/03-dpll-and-the-types-it-needs.md`](../../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) — the caller that consumes `null`.
- [`../../knowledge_base/topics/06-equality-and-factory-method.md`](../../knowledge_base/topics/06-equality-and-factory-method.md) — `reduce`'s comparison requirement, which is why the degenerate case arises at all.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — "vacuous TRUE clause", `Bool.UNDEFINED`.
- [`../../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) §4 — the `null` overloading tension.
- [`../design-immutable-adt/SKILL.md`](../design-immutable-adt/SKILL.md), [`../avoid-rep-exposure/SKILL.md`](../avoid-rep-exposure/SKILL.md).

# Ghi chú triển khai (Implementation notes)

- The lecture's own code already commits to `null` for the TRUE-clause case (`if (r != null)`, trang 18), while the slide that evaluates the options leaves the choice open (trang 24). Treat the code as evidence of one choice, not as the deck's verdict.
- Two of the three considerations are arguments against the option the code uses; a reviewer should say so explicitly rather than presenting `null` as the settled answer.
- `Bool.UNDEFINED` (trang 21–22) is the deck's positive example of solving the same problem with a domain value instead of a signal — prefer it wherever the domain admits a third value.
- The `null` collision between `solve` and `reduce` (trang 18) is a warning from the source's own style, not an error the deck flags.

# Nguồn gốc (Provenance)

Derived from MIT 6.005 (Fall 2008), Lecture 13, Daniel Jackson: trang 18, 21–24. The decision-record table is a KB artefact built from the slide's three options and three considerations; the `Environment.get` row is the lecture's own precedent (trang 22). The source never states which option the author endorsed — trang 24 lists the considerations, while the code of trang 18 uses `null` — so this skill presents the choice as a documented decision, not as the lecture's verdict. `[KHÔNG RÕ: the deck does not adjudicate between the three options]`
