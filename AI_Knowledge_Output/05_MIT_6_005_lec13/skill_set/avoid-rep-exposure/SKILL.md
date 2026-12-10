---
name: avoid-rep-exposure
description: Audit a type for representation exposure and repair it so the representation can change behind its interface. Use when a getter, a public field, or a shared internal collection lets clients depend on how a type is built, or before swapping an implementation.
---
# Mục tiêu (Objective)

Find every path by which a client can see, depend on, or mutate a type's representation, then close those paths so that changing the representation requires editing only the type itself. The lecture states the goal — "want to be able to change rep without changing client" — and grades the three states a type can be in: fully exposed, fixable-but-ugly, and independent (trang 27).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not)

**Use when**
- A representation change is being planned — exactly what trang 26 demonstrates by writing `Environment` twice.
- A client compiles against a field or against the concrete type of a returned collection.
- A rep invariant (e.g. "element does not appear twice", trang 10) can be broken from outside.
- You are reviewing a type before publishing it as an ADT (trang 9).

**Do not use when**
- The type is deliberately a transparent record with no invariant and no change anticipated — the ladder's bottom rung is an accepted engineering choice, not a sin (trang 27).
- The "leak" is inside the same file or a nested helper with the same author and no independent clients (the deck's argument is about *client* code, trang 27).
- You would have to break a published API to gain nothing: the middle rung exists precisely because the fix can "be ugly" (trang 27).

# Đầu vào cần có (Required inputs)

1. **The type's source**, including all getters and constructors.
2. **The rep invariant**, in one sentence (trang 10).
3. **The client call sites** — every use of the type's fields, getters and returned collections.
4. **The intended next representation** (optional but decisive): if you cannot name a plausible alternative, the audit cannot be tested (trang 26).

# Quy trình từng bước (Step-by-step procedure)

1. **List every way a client touches the type**: fields, getters, methods returning a collection, constructors taking a mutable object by reference.
2. **Grade each path** on the lecture's scale: (a) direct field access → "rep is fully 'exposed': heavy modiﬁcation of client code required"; (b) methods that "return ﬁelds directly" → "can ﬁx by modifying ADT methods, but will be ugly"; (c) no access "even indirectly" → "ADT is easily modiﬁed locally" (trang 27).
3. **Count the blast radius**: how many files must change if the rep changes? The target demonstrated on trang 26–27 is one class body.
4. **Close path (a)** by making fields private and adding the operations clients actually need (trang 6, 27).
5. **Close path (b)** by returning a value instead of a structure: a boolean, a count, an element, or a new value of the ADT — the observers on trang 6 (`contains`, `choose`, `isEmpty`, `size`) are exactly such answer-shaped returns.
6. **Check the invariant's entry points**: every constructor and every producer must leave the invariant true, as `ListSet.add` does with `if (elements.contains (e)) return this;` (trang 7, 10).
7. **Check aliasing of arguments**: if a constructor keeps a reference the client still holds, the rep is exposed through that shared object; state the requirement explicitly in the type's documentation.
8. **Prove independence by swapping the rep** in a scratch copy — the two `Environment` versions on trang 26 are the model: same `get` contract, different fields, no client edits.
9. **Re-run the client tests** after the swap; any change needed is a leak you missed.

# Quy tắc & ràng buộc (Rules & constraints)

- **`private` is necessary, not sufficient**: the requirement is that the client cannot reach the fields "even indirectly" (trang 27).
- **Returning an internal collection is exposure** even if the field it came from is private (trang 27).
- **Independence is "combination of language support and programmer discipline"** — the compiler helps with visibility, nothing more (trang 27).
- **The invariant belongs to the ADT**: "prevent client from accessing rep so code of ADT can preserve invariants" (trang 10).
- **Rep exposure is judged by what a client can depend on, not by intent** (trang 9: "client can't see how the type is represented in memory").
- **A second representation must share the contract, not the encoding**: in `Environment` version A absence is a missing map key, in version B it is membership in neither set, yet `get` answers `TRUE`/`FALSE`/`UNDEFINED` identically (trang 26).
- **If a new representation needs a new invariant** (e.g. a variable may not be in both `trues` and `falses`), the ADT must enforce it — the map version gets it for free, the set version does not (trang 26).

# Ví dụ (input → output)

**Input (exposed)**

```java
public class Environment {
  public Map<Variable, Bool> bindings;         // field is public
  public Map<Variable, Bool> getBindings() {   // getter returns the field
    return bindings;
  }
  public Bool get(Variable v) { return bindings.get(v); }
}
```

**Symptoms:** `refresh.patch(env.bindings)`; `env.getBindings().put(v, Bool.TRUE)`; `get` returns `null` for an unassigned variable, forcing every client to test for `null` (compare trang 22).

**Output (independent)**

```java
public class Environment {
  private Map<Variable, Bool> bindings;
  public Environment put(Variable v, Bool b) {
    return new Environment (bindings.put (v, b));
  }
  public Bool get (Variable v) {
    Bool b = bindings.get(v);
    if (b == null) return Bool.UNDEFINED;
    else return b;
  }
}
```

**Now the rep can be swapped** for `private Set<Variable> trues, falses;` with the same `get` contract — `if (trues.contains(v)) return Bool.TRUE; if (falses.contains(v)) return Bool.FALSE; return Bool.UNDEFINED;` — and no client changes (trang 22, 26).

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Cause | Fix |
|---|---|---|
| Clients break on a rep change | public field or field-returning method | private fields; answer-shaped observers (trang 27) |
| Invariant violated after clients run | the client mutated a returned collection | return values, not collections (trang 10, 27) |
| `null` escapes the ADT | no mapping reached the client instead of a domain value | map absence to `Bool.UNDEFINED` inside the type (trang 22) |
| Test suite passes but production breaks | the rep is exposed through an argument retained by the constructor | copy or document ownership |
| Two reps behave differently | the second rep needs an invariant the first did not (e.g. no variable in both sets) | state and enforce it in the ADT (trang 26, 10) |
| "Encapsulated" type still cannot change | inheritance or package-private access opened a side door | treat "even indirectly" as the test (trang 27) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

1. No field of the type is readable or writable from another class (trang 27).
2. No method returns an internal collection or an object whose mutation would alter the rep (trang 27).
3. Every rep invariant is named and enforced at every entry point (trang 7, 10).
4. A scratch swap of the representation compiles with zero client edits (trang 26–27).
5. Absence/`null` is converted inside the ADT to a domain value (trang 22).
6. The exposure grade of the type is written down: (a), (b) or (c) (trang 27).

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/05-rep-choice-and-rep-independence.md`](../../knowledge_base/topics/05-rep-choice-and-rep-independence.md) — the two `Environment` versions and the exposure ladder.
- [`../../knowledge_base/topics/01-datatypes-and-data-abstraction.md`](../../knowledge_base/topics/01-datatypes-and-data-abstraction.md) — rep independence and rep invariants as the two reasons to encapsulate.
- [`../../knowledge_base/topics/02-set-as-abstract-type.md`](../../knowledge_base/topics/02-set-as-abstract-type.md) — a private field with the invariant enforced by `add`.
- [`../../knowledge_base/topics/04-bool-environment-clause-operations.md`](../../knowledge_base/topics/04-bool-environment-clause-operations.md) — `Environment`'s contract.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — the three grades of access, two rep versions.
- [`../design-immutable-adt/SKILL.md`](../design-immutable-adt/SKILL.md).

# Ghi chú triển khai (Implementation notes)

- The audit presumes a language with visibility control; the deck's phrasing is Java-specific ("client can access ﬁelds directly", trang 27).
- The lecture gives only one concrete invariant in this area — "sets: make sure element does not appear twice" (trang 10) — and one concrete second representation — `Environment` over `Set<Variable> trues, falses` (trang 26). Do not expect more worked examples in the source.
- "Ugly" in the middle rung is a judgement the deck leaves unoperationalised; a reviewer must supply the criterion (trang 27).
- The seven graphical slides may have carried the diagrams for this material; nothing is inferred from them.

# Nguồn gốc (Provenance)

Derived from MIT 6.005 (Fall 2008), Lecture 13, Daniel Jackson: trang 6–7, 9–10, 22, 26–27. The "input" class in the example is a **constructed counter-example**, not a slide — it is labelled as such and its individual symptoms are each traceable to the slide that forbids them (trang 22, 27). The "output" class is the lecture's own listing (trang 22).
