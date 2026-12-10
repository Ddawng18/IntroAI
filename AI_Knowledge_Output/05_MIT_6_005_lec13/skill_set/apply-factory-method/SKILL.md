---
name: apply-factory-method
description: Make equality cheap and reliable for an immutable value type by interning its instances behind a static factory method (and by choosing deliberately between value-equals and interning). Use when the same value is created many times and compared in a hot loop — literals, variables, symbols, unit clauses.
---
# Mục tiêu (Objective)

Replace a public constructor with a static factory that guarantees **at most one object per value**, so that identity comparison answers value equality and costs one pointer test. In the lecture the trigger is concrete: `Clause.reduce` must compare literals, "a SAT solver will do this a lot, so must be efﬁcient", and two `new Literal("S")` calls produce distinct objects so that `a==b` prints "not" (trang 29). The pattern that fixes it is Factory Method: "instead of constructor, client calls a static 'factory' method", and "factory method can call constructor, but can also recycle objects" (trang 30, and named in the plan on trang 3 and the summary on trang 40).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not)

**Use when**
- Equal values are created repeatedly from cheap keys (names, symbols) and compared in an inner loop (trang 18, 29).
- The type is immutable, so an interned object can be shared forever (trang 29).
- You want `==` to be a valid, cheap equality test — e.g. for `switch`-like dispatch or for wiring inverse pairs (`negation`) once (trang 30).
- The value set is naturally closed or bounded, so the interning table cannot grow without limit (the deck does not discuss bounds; treat this as your own constraint, see *Rules*).

**Do not use when**
- The value carries large or highly variable payloads: an intern table then becomes a memory leak (not discussed in the source — an engineering caveat, not a lecture claim).
- Values must be garbage-collected promptly (interning keeps them alive for the life of the table).
- A simple `equals` over a short canonical field is already fast enough — the lecture lists this as the first of its two strategies (trang 29), so it is a legitimate choice, not a fallback.
- You cannot make the constructor private; interning is unenforceable if anyone can bypass the factory.

# Đầu vào cần có (Required inputs)

1. **The type's identity key** — for literals, the name string (trang 30).
2. **The comparison hot spot** and its expected frequency (trang 29).
3. **Immutability guarantee** for the interned object: no setters; all fields set at creation (trang 30).
4. **Ownership of the table** — one per class or one per hierarchy, and whether it should be shared with the negative counterpart (trang 30).
5. **Any inverse relationship to wire at creation** — in the lecture, `l.negation = n; n.negation = l;` (trang 30).

# Quy trình từng bước (Step-by-step procedure)

1. **Confirm the value type is immutable.** Interning a mutable object creates aliasing bugs the lecture's design otherwise avoids (trang 29–30).
2. **Choose the strategy explicitly**: value-comparing `equals` ("compare names char-by-char every time!") or interning ("at most one object with a given value", trang 29). Write the choice and its reason down.
3. **Hide the constructor**: `private Pos (String name) {super(name);}` (trang 30).
4. **Add a static table keyed by the identity key**: `protected static Map<String,Pos> alloc = new ListMap<String,Pos>();` (trang 30).
5. **Write `make`**: look up, create on miss, store, return —
   ```java
   public static Pos make (String name) {
     Pos l = alloc.get(name);
     if (l==null) {
       l = new Pos(name);
       Neg n = new Neg(name);
       l.negation = n; n.negation = l;
       alloc = alloc.put(name, l);
     }
     return l;
   }
   ```
   (trang 30).
6. **Wire inverse values eagerly**, inside the miss branch, so a value never exists with a dangling inverse (trang 30).
7. **Keep the table update functional if the rest of the design is** — `alloc = alloc.put(name, l);` mirrors `ListSet`/`Environment` (trang 7, 22, 30).
8. **Replace every construction site with `make`**, and delete the now-unused public constructor path.
9. **Test the promise**: two `make` calls with the same key must be `==`; different keys must not be.
10. **Decide whether `equals` is still needed**; the deck never says it was dropped — record your decision (`[KHÔNG RÕ]` in the source, trang 29–30).

# Quy tắc & ràng buộc (Rules & constraints)

- **A constructor cannot intern**; only a static method "can also recycle objects" (trang 30).
- **The table must be keyed on the value's identity key, not on object identity** (trang 30: `Map<String,Pos>` keyed by name).
- **Creation must be the only place that touches the table**, so the invariant "at most one object per value" cannot be broken (trang 30).
- **Inverse links are set once, at creation, in both directions** (trang 30).
- **Interning is a performance decision justified by a measured hot spot** — "will do this a lot, so must be efﬁcient" (trang 29); do not intern speculatively.
- **Static mutable state is a real cost**: the table lives for the life of the program and is shared by every client. The deck does not discuss this; the lecture's other types avoid shared mutable state (trang 7, 22, 30). Document the trade.
- **`hashCode` is out of scope here**: the source never mentions it (trang 29–30). `[KHÔNG RÕ: hashCode không được đề cập trong nguồn]` — if you keep a value-comparing `equals`, the `equals`/`hashCode` contract of your language applies and you must decide it yourself, not attribute it to this lecture.
- **Do not intern a type you cannot make immutable**, and do not expose the table.

# Ví dụ (input → output)

**Input**

> `Literal` is created from a name; `Clause.reduce` compares literals by name thousands of times per solve; two `new Literal("S")` objects compare `not` with `==`. Make equality cheap without changing the `Clause` API.

**Output (the lecture's shape)**

```java
public abstract class Literal {
  protected Literal negation;
  protected Variable var;
  public Literal (Variable name) {this.var = new bool.Variable(name);}
}

public class Pos extends Literal {
  protected static Map<String,Pos> alloc = new ListMap<String,Pos>();
  private Pos (String name) {super(name);}
  public static Pos make (String name) {
    Pos l = alloc.get(name);
    if (l==null) {
      l = new Pos(name);
      Neg n = new Neg(name);
      l.negation = n; n.negation = l;
      alloc = alloc.put(name, l);
    }
    return l;
  }
}
```

**Observable result:** `Pos.make("S") == Pos.make("S")` is now true, and `Pos.make("S").negation == Pos.make("S").negation` — the inverse pair is created once and shared (trang 30). The `Clause`/`solve` code does not change.

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Cause | Fix |
|---|---|---|
| Two equal values still compare unequal | a constructor call slipped past the factory | make the constructor private and grep for `new` (trang 30) |
| Interning "works" but mutation corrupts shared state | the interned type is mutable | make it immutable first (trang 29) |
| `negation` is null on one side | only one direction was assigned | assign both at creation, as the slide does (trang 30) |
| Memory grows without bound | unbounded key space in a static table | bound the key space, or use value `equals` instead (trang 29) |
| Table keyed by the wrong thing | keyed by object identity or by a mutable field | key by the value's identity key (trang 30) |
| Equality is fast but wrong for negation | positive and negative objects were interned separately with no link | create both polarities inside the miss branch (trang 30) |
| Signature mismatch on the superclass constructor | `Literal(Variable)` called with a `String` (`super(name)`) | fix the parameter type; the slide's listing is inconsistent here `[KHÔNG RÕ: kiểu tham số của Literal(Variable) mâu thuẫn với lời gọi super(name:String)]` (trang 30) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

1. Every construction of the type goes through `make`; no public constructor exists (trang 30).
2. `make(k) == make(k)` holds for repeated calls, and the objects are `equals` as well.
3. The intern table is private/protected and never returned to clients (trang 30).
4. Inverse values are linked in both directions at creation (trang 30).
5. The strategy choice (value `equals` vs interning) and the fate of `equals` are written down (trang 29–30).
6. The hot spot that justified interning is identified by page-level reasoning — "will do this a lot" (trang 29).
7. Any `hashCode` decision is attributed to your language's contract, not to the lecture.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/06-equality-and-factory-method.md`](../../knowledge_base/topics/06-equality-and-factory-method.md) — the whole design and its open ends.
- [`../../knowledge_base/topics/04-bool-environment-clause-operations.md`](../../knowledge_base/topics/04-bool-environment-clause-operations.md) — `Clause.reduce`, the client that forces cheap comparison.
- [`../../knowledge_base/topics/03-dpll-and-the-types-it-needs.md`](../../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) — where the comparisons happen.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — `alloc` declaration, `occupies` naming, the `a==b` output.
- [`../../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) — the `Neg` gap and the `Literal` signature inconsistency.
- [`../design-immutable-adt/SKILL.md`](../design-immutable-adt/SKILL.md).

# Ghi chú triển khai (Implementation notes)

- The listing on trang 30 is internally inconsistent: `Literal`'s constructor is declared `public Literal (Variable name)` while `Pos(String name)` calls `super(name)`; and `Neg` is used but never declared. Reproduce the *pattern*, fix the signatures in your own code (trang 30).
- `alloc` is a `static` field reassigned functionally; if your language lacks that idiom, a guarded map works, but the "at most one object" invariant must still be enforced in one place (trang 30).
- The source never states that the value-comparing `equals` was abandoned, so a hybrid (interning for hot values, `equals` for the rest) is consistent with what the deck actually claims (trang 29–30).
- Everything here assumes single-threaded use; the deck says nothing about concurrent `make` calls.

# Nguồn gốc (Provenance)

Derived from MIT 6.005 (Fall 2008), Lecture 13, Daniel Jackson: trang 3, 18, 29, 30, 40. The Factory Method sketch and the `Literal`/`Pos` listings are the slide's own code, reproduced with re-indentation only. The list of "when not to use" contains engineering caveats that the lecture does not state (memory retention, key-space bounds); they are marked as such in the text rather than attributed to a page.
