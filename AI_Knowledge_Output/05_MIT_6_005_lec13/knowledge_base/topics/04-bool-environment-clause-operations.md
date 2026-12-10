---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [Bool, Environment, Clause, designing operations, null vs exception, three-valued logic]
last_processed: 2026-12-10
---

# 04 — `Bool`, `Environment`, `Clause`: designing the operations

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 21 | "bool type": a hand-written boolean ADT with `TRUE`, `FALSE`, `UNDEFINED`; `and`, `or`, `not`; the unanswered question "why did I do this?" |
| 22 | "environment type": should `Environment` be an ADT?; `private Map<Variable, Bool> bindings`; `put`; `get` returning `UNDEFINED` |
| 23 | "clause type": the definition, the eight-operation API, three notes on observers and producers |
| 24 | "designing operations": what `add`/`reduce` return when the result is TRUE; three options, three considerations |
| 25 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |

## Tóm tắt

The design core: three types, each justified by a decision rather than by code. `Bool` exists because the solver needs a third value that Java's `boolean` cannot express (trang 21) — exactly the value `Environment.get` must return for an unassigned variable (trang 22). `Environment` is an ADT although it is "just a mapping from literals to booleans", on the explicit bet "in case I wanted to add functionality later", a bet the deck says it won (trang 22). `Clause` gets an eight-operation API split into observers and producers, with two deliberate choices: `chooseLiteral` is non-deterministic ("order not exposed in observers"), and `isUnit`/`isEmpty` exist "for convenience of clients, not strictly necessary" (trang 23). The general lesson: when a producer's result would be the degenerate value TRUE, the type must say what it returns, and there are only three options (trang 24).

## Nội dung chi tiết

### `Bool`: three values instead of two (trang 21)

```java
public enum Bool {
  TRUE, FALSE, UNDEFINED;
  public Bool and (Bool b) {
    if (this==FALSE || b==FALSE) return FALSE;
    if (this==TRUE && b==TRUE) return TRUE;
    return UNDEFINED;
  }
  public Bool or (Bool b) {
    if (this==FALSE && b==FALSE) return FALSE;
    if (this==TRUE || b==TRUE) return TRUE;
    return UNDEFINED;
  }
  public Bool not () {
    if (this==FALSE) return TRUE;
    if (this==TRUE) return FALSE;
    return UNDEFINED;
  }
}
```

"introduced my own boolean ADT — has three boolean values: TRUE, FALSE and UNDEFINED — why did I do this?" (trang 21). Every operation's fall-through is `UNDEFINED`: `and` is `FALSE` if either side is, `TRUE` only if both are; `or` is `FALSE` only if both are, `TRUE` if either is; `not` swaps the definite values and leaves the third alone. `UNDEFINED` therefore *propagates* rather than being resolved — the behaviour `eval` relies on when a variable has no binding (trang 34). The slide gives no rationale. `[KHÔNG RÕ: slide đặt câu hỏi "why did I do this?" nhưng không có câu trả lời trong raw]`

### `Environment`: an ADT that barely qualifies (trang 22)

"should Environment be an ADT at all? — just a mapping from literals to booleans"; "decided yes, in case I wanted to add functionality later — sure enough, I did: return `Bool.UNDEFINED` if no mapping" (trang 22) — a decision justified *after the fact* by a requirement discovered during implementation.

```java
public class Environment {
  private Map <Variable, Bool> bindings;
  public Environment put(Variable v, Bool b) {
    return new Environment (bindings.put (v, b));
  }
  public Bool get(Variable v){
    Bool b = bindings.get(v);
    if (b==null) return Bool.UNDEFINED;
    else return b;
  }
}
```

- **The map is private and no method returns it** — the precondition for rep independence (trang 27).
- **`put` returns a new `Environment`**, so the parent survives when `solve` recurses into the positive branch and the fallback still sees the original bindings (trang 18).
- **`get` maps absence to `UNDEFINED`, not `null`**: the map's `null` is consumed inside the ADT, which is what gives `Bool`'s third value its purpose.

The class as printed has no constructor, yet `put` calls `new Environment(...)`. `[KHÔNG RÕ: constructor của Environment (dùng trong put) không được hiển thị]`

### `Clause`: eight operations (trang 23)

Definition first: "clause is disjunction of set of literals; empty means FALSE, no rep of TRUE" (trang 23) — the "no rep of TRUE" that creates the next slide's problem.
```java
public class Clause {
  public Clause() {...}
  public Clause(Literal literal) {...}
  public Clause add(Literal l) {...}
  public Clause reduce(Literal literal) {...}
  public Literal chooseLiteral() {...}
  public boolean isUnit() {...}
  public boolean isEmpty() {...}
  public int size() {...}
}
```

The three notes carry the design thinking:

1. **"order not exposed in observers: chooseLiteral is non-deterministic."** The clause has an internal order but the API refuses to expose it, so `solve` must be correct for any returned literal (trang 18).
2. **"isUnit, isEmpty are for convenience of clients, not strictly necessary"** — both derivable from `size()`, accepted for readability.
3. **"add, reduce are the key 'producers'"**, with contracts: "add (l): return clause obtained by adding l as a disjunct"; "reduce (l): return clause obtained by setting l to TRUE".

### Designing the degenerate case (trang 24)

The problem, stated precisely: "what should add, reduce return when result is TRUE? eg, add S to {S}". Adding a literal to a clause that already contains it yields an unconditionally true clause, and the type has "no rep of TRUE" (trang 23). Options and consequences:

| Option | Consequence |
|---|---|
| "create clause for special value TRUE" | every client must handle a second kind of clause |
| "throw an exception" | the caller must catch a case that is entirely expected |
| "return `null`" | one token, but invisible to the compiler |

Considerations: "clause set should not contain vacuous TRUE clauses"; "exceptions are awkward; in Java, best used only when not expected"; "compiler doesn't ensure that null return value is checked" (trang 24). The slide lists these but never states the choice — the implementation on trang 18 has already made it: `Clause r = c.reduce(l); if (r != null) ...`. Two of the three considerations are arguments *against* what the code does; the deck leaves that tension standing.

The generalisable lesson: a type with "no rep of TRUE" must decide, explicitly and documentedly, what its producers return for the degenerate case.

## Ví dụ / số liệu

- 3 values, 3 operations in `Bool`; every operation's fall-through is `UNDEFINED` (trang 21).
- 1 private field, 2 methods shown for `Environment` (trang 22).
- 8 operations in `Clause`: 2 constructors + `add`, `reduce`, `chooseLiteral`, `isUnit`, `isEmpty`, `size` (trang 23).
- 3 notes on `Clause`; 3 options and 3 considerations for the TRUE result (trang 23–24); the named degenerate case "add S to {S}" (trang 24).

## Ngoại lệ & cảnh báo

- **Bodies are elided** (`{...}`); no `Clause` implementation exists in the source.
- **`Environment` has no visible constructor** — `[KHÔNG RÕ: constructor của Environment không được hiển thị]`; the class as printed could not compile.
- **`Bool`'s rationale is a question, not an answer** — the deck names no such logic; do not import an outside name for it.
- **`null` is overloaded**: consumed internally by `Environment.get`, returned by `Clause.reduce` for "became TRUE", returned by `solve` for "unsatisfiable" (trang 18, 22, 24). Three uses, one token.
- **`chooseLiteral`'s non-determinism is a client obligation**: `solve` normalises negative literals before branching (trang 18, 23).
- **Trang 25 has no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`; a diagram of the degenerate cases may be missing.

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 18, 21, 22, 23, 24, 34. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. Code reproduced with re-indentation only.

## Chủ đề liên quan

- [`03-dpll-and-the-types-it-needs.md`](03-dpll-and-the-types-it-needs.md) — the implementation consuming these types.
- [`05-rep-choice-and-rep-independence.md`](05-rep-choice-and-rep-independence.md) — `Environment` rewritten with a different rep.
- [`02-set-as-abstract-type.md`](02-set-as-abstract-type.md) — the same producers-return-new-object discipline.
- Skills: [`../../skill_set/design-immutable-adt/SKILL.md`](../../skill_set/design-immutable-adt/SKILL.md), [`../../skill_set/handle-special-result-values/SKILL.md`](../../skill_set/handle-special-result-values/SKILL.md).
