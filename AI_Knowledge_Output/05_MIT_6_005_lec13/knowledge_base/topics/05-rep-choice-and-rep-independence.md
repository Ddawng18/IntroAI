---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [choice of rep, rep independence, rep exposure, encapsulation, Environment]
last_processed: 2026-12-10
---

# 05 — Choice of representation and how independence is achieved

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 26 | "choice of rep": `Environment` implemented twice — once over `Map<Variable, Bool>` and once over `Set<Variable> trues, falses` — with the same `get` behaviour |
| 27 | "achieving rep independence": three grades of client access (direct fields, field-returning methods, no access at all) and the conclusion that independence needs language support *plus* programmer discipline |
| 25 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 28 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 10 | The principle being cashed out here: encapsulation for "rep independence" and "rep invariants" |

## Tóm tắt

The two slides make the principle of trang 9–10 checkable. Trang 26 shows the payoff by construction: the *same* abstract type, `Environment`, written against two completely different representations — a `Map<Variable, Bool> bindings` and a pair of sets `Set<Variable> trues, falses` — with client-visible behaviour unchanged (`get` still answers `TRUE`, `FALSE` or `UNDEFINED`). Trang 27 asks what has to be true for that swap to work, and answers with a three-level scale of exposure: direct field access means the "rep is fully 'exposed': heavy modiﬁcation of client code required"; field-returning methods are "can ﬁx by modifying ADT methods, but will be ugly"; only "if client can't access ﬁelds even indirectly" is the "ADT easily modiﬁed locally". The closing line is the honest summary: rep independence is a "combination of language support and programmer discipline" (trang 27).

## Nội dung chi tiết

### One type, two representations (trang 26)

The slide's claim: "an abstract type can be implemented with different reps", illustrated with "two versions of Environment". Version A, over a map (identical to trang 22):

```java
public class Environment {
  private Map <Variable, Bool> bindings;
  public Bool get(Variable v){
    Bool b = bindings.get(v);
    if (b==null) return Bool.UNDEFINED;
    else return b;
  }
}
```

Version B, over two sets:

```java
public class Environment {
  private Set <Variable> trues, falses;
  public Bool get(Variable v){
    if (trues.contains (v)) return Bool.TRUE;
    if (falses.contains (v)) return Bool.FALSE;
    return Bool.UNDEFINED;
  }
}
```

What is invariant across the two versions:

- **the signature**: `Bool get(Variable v)`;
- **the observable behaviour**: `TRUE` if the variable is known true, `FALSE` if known false, `UNDEFINED` otherwise;
- **the hiddenness**: in both versions the fields are `private` and no method returns them.

What changed: the data structure, the lookup cost (one hash lookup vs. two membership tests), the memory profile, and — importantly for the third value — the representation of "no information". Version A represents absence as a missing key, so the map's `null` must be intercepted (`if (b==null)`). Version B represents absence as membership in neither set, so `get` falls through to `return Bool.UNDEFINED;`. The *contract* is identical; the *encoding of absence* is not.

The slide stops at `get`. It does not show the second version's `put`, its constructor, or how an inconsistent state (a variable in both `trues` and `falses`) is prevented — a rep invariant that version B needs and version A gets for free from the map's key uniqueness. That asymmetry is exactly what trang 10 warned about: "not all values of the rep make legal abstract values" (trang 10).

### Three grades of exposure (trang 27)

The slide is organised as a ladder from worst to best, each rung with its consequence:

1. **"if client can access ﬁelds directly — rep is fully 'exposed': heavy modiﬁcation of client code required."** The client has compiled the representation into its own code; changing the rep means editing every client.
2. **"if client calls methods that return ﬁelds directly — can ﬁx by modifying ADT methods, but will be ugly."** A getter that hands out the internal collection still lets clients depend on the type of that collection. A local fix is possible (return a copy, or an interface type), but the deck calls the result ugly because the ADT now has to defend itself against its own clients' assumptions.
3. **"if client can't access ﬁelds even indirectly (as in previous slide) — ADT is easily modiﬁed locally."** This is the state the two `Environment` versions demonstrate: the change is confined to one class body.

The "previous slide" reference is trang 26 — i.e. the two `Environment` versions are offered as the positive example, and the ladder explains *why* they are interchangeable: nobody outside the class ever named `bindings`, `trues` or `falses`.

### Why language support alone is not enough (trang 27)

The conclusion is deliberately not a language feature: independence is achieved by "combination of language support and programmer discipline". The language support was named earlier: "packaging operations with representations"; "hiding representation from clients" (trang 9). Discipline is what the ladder is about: `private` prevents nothing if the class then hands out a reference to its internal `Set`, or if a client reaches into a package-private field. Two `private` fields and no getters is a *choice* the compiler can only partially enforce.

### The connection back to encapsulation (trang 10)

Trang 10 gives two reasons to hide the representation; this pair of slides is the first reason made concrete. Rep independence is not a slogan about future-proofing — it is a measurable property: *how many files must change if the rep changes?* For `Environment`, the answer demonstrated on trang 26 is **one**. For a client that does `env.bindings.get(v)`, it would be every client. The second reason, rep invariants, shows up on trang 26 as the `trues`/`falses` inconsistency problem, and on trang 7 as `ListSet.add`'s duplicate check.

## Ví dụ / số liệu

- 2 representations of one abstract type (trang 26).
- 3 observable outcomes of `get` in both versions: `TRUE`, `FALSE`, `UNDEFINED` (trang 26).
- 3 grades of exposure, each with its stated consequence (trang 27).
- 1 class body changed to swap the representation — the number the slide's argument implies for `Environment` (trang 26–27).
- 2 prerequisites for independence: language support and programmer discipline (trang 27).

## Ngoại lệ & cảnh báo

- **The second `Environment` version is incomplete.** Only the fields and `get` are shown; no `put`, no constructor, no invariant enforcement (trang 26). `[KHÔNG RÕ: put/constructor của phiên bản Set-based không được hiển thị]`
- **Inconsistent state is possible in version B.** Nothing on trang 26 prevents a variable from being in both `trues` and `falses`; the map version cannot represent that state. The slide does not remark on it (cf. trang 10).
- **`private` is not sufficient for grade 3.** The third rung requires that the client cannot reach the fields "even indirectly" (trang 27) — a getter returning the internal `Set` would satisfy `private` and fail the requirement.
- **"will be ugly" is a judgement, not a criterion.** The deck gives no test for when a field-returning method is acceptable (trang 27).
- **Trang 25 and trang 28 have no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`; the segment may have been introduced or summarised graphically.
- **"encapsulation" is doing double duty** in the deck: as a property of the type (trang 9) and as a design activity (trang 10, 27).

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 7, 9, 10, 26, 27. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. Both `Environment` listings reproduced with re-indentation only.

## Chủ đề liên quan

- [`01-datatypes-and-data-abstraction.md`](01-datatypes-and-data-abstraction.md) — the principle (trang 9–10) these slides operationalise.
- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — `Environment`'s contract, decided there.
- [`06-equality-and-factory-method.md`](06-equality-and-factory-method.md) — the other half of the same trade: hiding the rep while still comparing values.
- Skill: [`../../skill_set/avoid-rep-exposure/SKILL.md`](../../skill_set/avoid-rep-exposure/SKILL.md).
