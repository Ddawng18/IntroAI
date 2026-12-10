---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [Set<T>, set interface, ListSet, operations-first definition, persistence]
last_processed: 2026-12-10
---

# 02 — `Set<T>`: defining a collection by its operations

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 5 | "using sets": the `vars : F -> Set<Var>` function, the `F` datatype, `vars` over its four variants, and the claim that `Set<T>` should be defined by operations (`{}`, union) rather than structurally as `List<T>` |
| 6 | "a set interface": `public interface Set<E>` with seven operations |
| 7 | "a set implementation": `class ListSet<E> implements Set<E>`, `private List<E> elements`, and the `add` / `remove` / `contains` bodies |
| 8 | "a new viewpoint": the neighbouring slide that supplies the vocabulary (datatype productions vs. abstract datatypes) used to justify trang 5's claim |

## Tóm tắt

The segment is a three-slide demonstration of the lecture's central claim. It starts inside real code — a function `vars` that computes the set of variables in a formula (trang 5) — and notices that although `Set<T>` *could* be defined structurally as `List<T>`, it "should be deﬁned by operations instead: `{}`, `㱮`" (trang 5). The next two slides do exactly that: an interface of seven operations (trang 6), then a class implementing it over a private list (trang 7). The interesting part is not the API but the **direction of dependency**: the interface knows nothing about lists, and the class never leaks its `List<E> elements`. The `ListSet` body — which returns a **new** set instead of mutating — is also the template for the persistent style the solver relies on.

## Nội dung chi tiết

### The use case: `vars` over a formula datatype (trang 5)

The slide is titled "using sets" and begins with a recall: "computing set of vars appearing in a formula". It declares a function and a datatype:

```
vars: F -> Set<Var>

F = Var(name:String) + Or(left:F,right:F) + And(left:F,right:F) + Not(formula:F)
```

and then defines `vars` by structural recursion over the variants:

```
vars (Var(n)) = {Var(n)}
vars (Or(ﬂ, fr)) = vars(ﬂ) 㱮 vars(fr)
vars (And(ﬂ, fr)) = vars(ﬂ) 㱮 vars(fr)
vars (Not(f)) = vars(f)
```

Here `ﬂ` and `fr` are the extraction's rendering of the ligatures `fl` / `fr`, i.e. *first-left* and *first-right* — the two children of a binary node (trang 5, see [`../_analysis_notes.md`](../_analysis_notes.md) §7). The definition is a textbook structural recursion: one equation per variant, the recursive calls applied to the sub-formulas, and the results combined with union.

### The claim: `Set<T>` should not be defined as `List<T>` (trang 5)

Immediately under the equations the slide asks "where do sets come from?" and answers:

- "deﬁned structurally like this: `Set<T> = List<T>`";
- "but should be deﬁned by operations instead: `{}`, `㱮`".

So the deck names the structural definition explicitly and then rejects it as the *interface*. The reason is supplied by trang 8–9: a structural definition exposes the representation, which destroys rep independence and makes rep invariants unenforceable (trang 10). Note that the rejection is about the **client-visible definition**, not about implementation: trang 7 then implements the set *with* a list, which is entirely legitimate because the list is private.

### The interface (trang 6)

```java
public interface Set<E> {
  public Set<E> add (E e);
  public Set<E> remove (E e);
  public Set<E> addAll (Set<E> s);
  public boolean contains (E e);
  public E choose ();
  public boolean isEmpty ();
  public int size ();
}
```

Three observations that matter later:

1. **Producers return `Set<E>`, not `void`.** `add`, `remove` and `addAll` hand back a set, which allows both a mutating and a persistent implementation to satisfy the same interface. The lecture's implementation is persistent.
2. **`choose` is an observer with no order guarantee.** It returns an element, any element — the same design decision as `Clause.chooseLiteral`, explicitly "non-deterministic" (trang 23).
3. **Nothing exposes ordering, indexing or internal structure** — exactly the property trang 9 demands.

The glyph note: the union symbol on trang 5 is `㱮` (∪). Whether the interface's `addAll` *is* that union is not stated — see Ngoại lệ.

### The implementation (trang 7)

```java
public class ListSet<E> implements Set<E> {
  private List<E> elements;
  public ListSet () {elements = new EmptyList<E> ();}
  public Set<E> add (E e) {
    if (elements.contains (e)) return this;
    return new ListSet<E> (elements.add (e));
  }
  public Set<E> remove (E e) {
    if (isEmpty()) return this;
    E first = elements.first();
    ListSet<E> rest = new ListSet<E> (elements.rest());
    if (first.equals(e))
      return rest;
    else
      return rest.remove(e).add(first);
  }
  public boolean contains (E e) {
    return elements.contains(e);
    ...}
```

Four design points in these eleven lines:

- **The representation is a private field.** `elements` has no getter; the client cannot learn that a list is involved, which is what makes the rep swappable for an array or a tree without touching clients (trang 27).
- **The rep invariant is enforced by `add`.** `if (elements.contains (e)) return this;` guarantees no element appears twice — the exact invariant named on trang 10. Because `add` is the only way in and the field is private, the invariant holds for every reachable `ListSet`.
- **Updates are persistent.** A new `ListSet` is returned; `this` is only returned when nothing changes, so structures can be shared freely — what a backtracking search needs when it explores a positive and a negative branch from the same clause set (trang 18).
- **`remove` recurses and rebuilds.** It peels `first`, recurses on `rest.remove(e)`, and re-adds `first` — an illustration that element order is *not* part of the abstraction, since the rebuilt set may order elements differently and no client can tell.

## Ví dụ / số liệu

- 4 equations define `vars`, one per variant of `F` (trang 5).
- 7 operations in the `Set<E>` interface; 3 of them producers returning `Set<E>` (trang 6).
- 3 of 7 methods shown in the `ListSet` body: `add`, `remove`, `contains` (trang 7).
- `Set<T> = List<T>` — the structural definition the deck names and rejects as the interface (trang 5).
- Invariant in action: adding an element already present returns `this` unchanged (trang 7, 10).

## Ngoại lệ & cảnh báo

- **`{}` and `㱮` are not a complete operation set.** Trang 5 names only the empty set and union as the operations that should define a set, while the interface on trang 6 has seven methods and none named `union`. `[KHÔNG RÕ: quan hệ giữa ∪ (trang 5) và addAll (trang 6) không được phát biểu]`
- **`ListSet` is incomplete in the raw.** Only `add`, `remove` and `contains` appear, the last ending in `...}`. `[KHÔNG RÕ: constructor ListSet(List<E>) và addAll/choose/isEmpty/size không có trong raw]` — the body uses `new ListSet<E>(elements.add(e))`, so such a constructor must exist.
- **`EmptyList`, `List`, `first`, `rest` are assumed, not defined.** The implementation relies on a list ADT used but never specified.
- **`remove` compares with `equals`.** `if (first.equals(e))` (trang 7) silently adopts the value-equality idea argued for only at trang 29.
- **Persistence is a property of this implementation, not of the interface.** A mutable `ListSet` would satisfy the same seven signatures.
- **Do not read `Set<T> = List<T>` as a recommendation.** It is the foil (trang 5).

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 5, 6, 7, plus trang 8, 10, 11 for the vocabulary and the invariant. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. The `ListSet` listing is reproduced with re-indentation only; no token added or removed.

## Chủ đề liên quan

- [`01-datatypes-and-data-abstraction.md`](01-datatypes-and-data-abstraction.md) — the general principle this segment demonstrates.
- [`05-rep-choice-and-rep-independence.md`](05-rep-choice-and-rep-independence.md) — swapping the rep behind an interface, as promised by trang 27.
- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — `Clause` and `Environment` designed with the same producers/observers split.
- [`06-equality-and-factory-method.md`](06-equality-and-factory-method.md) — why `first.equals(e)` is the load-bearing call in `remove`.
- Skill: [`../../skill_set/design-immutable-adt/SKILL.md`](../../skill_set/design-immutable-adt/SKILL.md).
