---
name: design-immutable-adt
description: Design an immutable abstract data type operations-first — private representation, producers that return new values, observers that expose no structure. Use when adding a domain type to a solver/model (clause, literal, environment, formula) or whenever clients must survive a representation change.
---
# Mục tiêu (Objective)

Produce the interface and skeleton of an immutable abstract data type whose *definition is its operations*, whose representation is private, and whose producers return new values rather than mutating. The procedure follows the lecture's own order: name the operations, classify them, fix the representation last, and validate that a client cannot see or depend on the representation (trang 5–7, 22–23, 26–27).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not)

**Use when**
- You are adding a domain type to a program whose components are not built-in — the lecture's rule: "computations deﬁned over set of datatypes; most of the datatypes are not built-in, but user-deﬁned; so design datatypes before other program components" (trang 14).
- Values will be shared between alternative computations (the solver reuses one clause set for the positive and negative branch, trang 18), so aliasing must be harmless.
- A rep invariant exists that clients must not be able to break (sets: "make sure element does not appear twice", trang 10).
- You expect the representation to change (trang 26–27).

**Do not use when**
- The type is only a bag of public data with no invariant and no expected rep change — the ceremony buys nothing (the deck's own ladder starts at "rep is fully 'exposed'", trang 27).
- You genuinely need in-place bulk update: the lecture itself notes that some common reps, "eg, hash table, bitvector", exist "just for mutable versions" (trang 12).
- You have not yet fixed the operations. Designing fields first is exactly the mistake the lecture avoids by declaring `Set<E>` (trang 6) before `ListSet` (trang 7).

# Đầu vào cần có (Required inputs)

1. **The client's use cases** — the calls that must exist, with the code that will make them (e.g. `solve` demands `isEmpty`, `size`, `chooseLiteral`, `isUnit`, `reduce` on `Clause`, trang 18, 20).
2. **The abstract values and the degenerate ones** — e.g. a clause "empty means FALSE, no rep of TRUE" (trang 23).
3. **The rep invariant**, in one sentence (trang 10).
4. **The equality requirement** — will values be compared, how often, and by identity or by value (trang 29)?
5. **Language constraints** — what visibility and interface mechanisms you have ("language support for data abstraction", trang 9).

# Quy trình từng bước (Step-by-step procedure)

1. **Write the operation list first, as signatures.** Follow trang 6: `add`, `remove`, `addAll`, `contains`, `choose`, `isEmpty`, `size` — no fields, no constructors yet.
2. **Classify every operation** as producer (returns a new value of the type) or observer (returns information). Use the zoo table's columns as the checklist (trang 12) and the lecture's own split of `Clause` into "add, reduce are the key 'producers'" with the rest as observers (trang 23).
3. **Decide what each producer returns for degenerate results** before writing bodies — a special value, an exception, or `null` (trang 24). Record the decision in the type's documentation.
4. **Choose the representation last**, and hide it: `private` field(s), no getter that returns the field, no method that returns an internal collection (trang 7, 22, 27).
5. **Make the constructor(s) enforce the invariant** or make them private and enforce it in a factory (trang 7, 30).
6. **Write producers so they return a new instance** and return `this` only when nothing changes — the `ListSet.add` pattern: `if (elements.contains (e)) return this; return new ListSet<E> (elements.add (e));` (trang 7); `Environment.put` returns `new Environment (bindings.put (v, b));` (trang 22).
7. **Write observers so they expose no ordering or structure** — `chooseLiteral` "is non-deterministic" precisely so the order stays hidden (trang 23).
8. **Decide the equality story** — value-comparing `equals` or interning; see [`../apply-factory-method/SKILL.md`](../apply-factory-method/SKILL.md) (trang 29–30).
9. **Audit for rep exposure** with [`../avoid-rep-exposure/SKILL.md`](../avoid-rep-exposure/SKILL.md) before declaring done.

# Quy tắc & ràng buộc (Rules & constraints)

- **Operations before representation.** "deﬁne an abstract type by its operations" (trang 40); the structural definition `Set<T> = List<T>` is explicitly the thing *not* to expose (trang 5).
- **No field is reachable from outside**, directly or indirectly (trang 27).
- **An observer may not reveal an ordering the abstraction does not promise** (trang 23).
- **A producer's degenerate result must be documented**, not left to chance (trang 24).
- **Returning an internal collection is not encapsulation** — it is the "can ﬁx by modifying ADT methods, but will be ugly" rung (trang 27).
- **Do not add convenience observers that leak rep** even if `isUnit`/`isEmpty`-style convenience is allowed: those are computed from `size()` and are "not strictly necessary" but harmless (trang 23).
- **Keep the price of accidental mutation at zero**: producers return new values so that a caller holding an older value is never surprised (trang 7, 22).

# Ví dụ (input → output)

**Input**

> Design the `Clause` type for a DPLL solver. Clients need: create the empty clause; create from one literal; add a literal as a disjunct; reduce by a literal (setting it TRUE); choose any literal; ask whether the clause is a unit; ask whether it is empty; ask its size. A clause is a disjunction of a *set* of literals; the empty clause means FALSE and there is no representation of TRUE.

**Output (interface first, representation absent)**

```java
public class Clause {
  public Clause() {...}                    // empty clause = FALSE
  public Clause(Literal literal) {...}     // singleton
  public Clause add(Literal l) {...}       // producer: l added as a disjunct
  public Clause reduce(Literal literal) {...} // producer: literal set to TRUE
  public Literal chooseLiteral() {...}     // observer: non-deterministic
  public boolean isUnit() {...}            // convenience, = size()==1
  public boolean isEmpty() {...}           // convenience, = size()==0
  public int size() {...}
}
```

**Decisions that must accompany it**
- Representation: private, unexported, and never returned by an observer (trang 23, 27).
- `add`/`reduce` when the result is TRUE: the lecture's options are a special clause, an exception, or `null`; the code of trang 18 takes `null` and drops the clause (`if (r != null)`). Document whichever you pick (trang 18, 24).
- `chooseLiteral` is deliberately non-deterministic, so no client may depend on which literal comes back (trang 23).

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Cause | Fix |
|---|---|---|
| A representation change ripples through client code | fields were public, or a getter returned the internal collection | make fields private and return values/derived answers only (trang 27) |
| Two "equal" values behave differently in a map or a comparison | the type has no value equality and clients compare with `==` | decide `equals` vs interning (trang 29–30) |
| Invariant breaks after a sequence of calls | invariant enforced only in the constructor, while producers mutate | enforce it in every producer, as `ListSet.add` does (trang 7) |
| Client code crashes on a degenerate result | producer returned a special value (`null`, sentinel) with no contract | document the degenerate result; see [`../handle-special-result-values/SKILL.md`](../handle-special-result-values/SKILL.md) (trang 24) |
| Observers force an order on the implementation | an observer returned the first element deterministically | declare the observer non-deterministic, as `chooseLiteral` (trang 23) |
| Speed collapses from defensive copying | every producer copies a large collection | consider interning or sharing immutable structure instead (trang 29–30) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

1. Every operation a client calls exists in the interface, and nothing else does (compare trang 6 with trang 18).
2. There is no public or package-visible field, and no method returns an internal collection (trang 27).
3. A producer returns a new value; `this` is returned only when the value is unchanged (trang 7, 22).
4. The rep invariant is stated in one sentence and enforced in every producer (trang 7, 10).
5. Degenerate results are documented for every producer (trang 24).
6. Observers reveal no ordering or structure not promised by the abstraction (trang 23).
7. Swapping the representation requires editing one class only (trang 26–27).

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/01-datatypes-and-data-abstraction.md`](../../knowledge_base/topics/01-datatypes-and-data-abstraction.md) — datatype productions vs. abstract datatypes; the two reasons to encapsulate.
- [`../../knowledge_base/topics/02-set-as-abstract-type.md`](../../knowledge_base/topics/02-set-as-abstract-type.md) — the worked interface-plus-implementation pair.
- [`../../knowledge_base/topics/04-bool-environment-clause-operations.md`](../../knowledge_base/topics/04-bool-environment-clause-operations.md) — `Bool`, `Environment`, `Clause` as designed types.
- [`../../knowledge_base/topics/05-rep-choice-and-rep-independence.md`](../../knowledge_base/topics/05-rep-choice-and-rep-independence.md) — the exposure ladder.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — producer, observer, rep invariant, non-deterministic observer.
- [`../avoid-rep-exposure/SKILL.md`](../avoid-rep-exposure/SKILL.md), [`../apply-factory-method/SKILL.md`](../apply-factory-method/SKILL.md), [`../handle-special-result-values/SKILL.md`](../handle-special-result-values/SKILL.md).

# Ghi chú triển khai (Implementation notes)

- The procedure assumes a Java-like setting, because that is the deck's setting: `private` fields, interfaces, and `java.util` as the home of the "classic ADTs" (trang 11, 27).
- The code in the slides is abridged — bodies appear as `{...}` and several collaborators (`List`, `EmptyList`, `Map`) are never defined — so the listings here are signatures and skeletons, not compilable programs (trang 7, 22).
- Page citations are PDF pages of the extract; the printed slide number is one less (trang 5 prints "4©").
- Two things stay open in the source and are marked so rather than decided: the final equality strategy (trang 29–30) and `hashCode` (never mentioned).
- Use with [`../avoid-rep-exposure/SKILL.md`](../avoid-rep-exposure/SKILL.md) as the closing audit; the lecture's own summary reduces to exactly that pair of obligations (trang 40).

# Nguồn gốc (Provenance)

Derived from MIT 6.005 (Fall 2008), Lecture 13, "designing a SAT solver, part 3", Daniel Jackson: trang 5–7, 9–10, 14, 18, 20, 22–24, 26–27, 29–30, 40. Source extract: `knowledge_base/raw/pdf/mit_6_005_f08_lec13.md`. Every rule traces to a cited page; nothing here is imported from outside the lecture. Where the deck leaves a question open (e.g. the final choice between `equals` and interning, trang 29–30) that is stated as open rather than resolved.
