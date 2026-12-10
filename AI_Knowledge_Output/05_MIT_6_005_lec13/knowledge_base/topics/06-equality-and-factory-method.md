---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [equals, interning, Factory Method, Literal, immutability]
last_processed: 2026-12-10
---

# 06 — Comparing literals: `equals`, interning, and the Factory Method

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 29 | "comparing literals": why comparison is needed (`Clause.reduce`), why it must be cheap, the two-constructors problem (`a==b` prints "not"), two strategies — value-comparing `equals` vs. interning |
| 30 | "interning with a factory method": the pattern, the generic `make` sketch, `abstract class Literal`, `Pos.make` with its `static Map<String,Pos> alloc` table and `negation` linkage |
| 28, 31 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 3, 40 | The pattern is announced in the plan ("Factory Method (in `Literal`)") and restated in the summary |

## Tóm tắt

The last design problem is deceptively small. The solver must compare literals, because `Clause.reduce` has to recognise which literal it is removing or satisfying; it must do so often, so comparison must be cheap — "a SAT solver will do this a lot, so must be efﬁcient" (trang 29). Two distinct objects can denote the same literal, as a two-line program shows ("prints not", trang 29). Two strategies are offered: write `equals` and "code it to compare object values" — for literals, "compare names char-by-char every time!" — or "intern the objects so there's at most one object with a given value" (trang 29). The deck develops interning through the **Factory Method** pattern: clients stop calling a constructor and call a static `make`, which consults a per-class allocation table, recycles an existing object, and wires up the positive/negative pair on first creation (trang 30). It is the only pattern named in the lecture and the only treatment of equality, the fifth item of the plan on trang 3.

## Nội dung chi tiết

### Why literals must be compared (trang 29)

"need to compare literals — eg, in `Clause.reduce`", with the example "when S is true: {SH} reduces to {H}, and {SH} reduces to TRUE". As printed both clauses read `{SH}` because the overbars distinguishing a positive from a negated literal are lost in extraction (`[KHÔNG RÕ: hai clause đều in ra là {SH}; dấu phủ định bị mất, nên không rõ literal nào bị phủ định]`). What survives is the point: reducing a clause by a literal requires deciding, for each literal in the clause, whether it is that literal, its negation, or neither — and distinguishing "the clause shrank" from "the clause became TRUE", the distinction behind the `null` convention of trang 24.

### Why identity comparison is wrong (trang 29)

"equality of immutable types — calling constructor twice on same args gives distinct objects":

```java
Literal a = new Literal ("S");
Literal b = new Literal ("S");
System.out.println (a==b ? "same" : "not");  // prints not
```

Two literals any solver would call the same are different objects, so `==` answers a question nobody asked. Immutability makes it worse: the objects never change, there is no other observable difference between them, yet identity still says "not".

### Strategy 1: `equals` by value (trang 29)

"use equals method, and code it to compare object values" — for literals, "compare names char-by-char every time!". Correctness is easy, cost is not: every comparison walks two strings, and `reduce` runs inside the innermost loop of the solver (`reduceClauses` maps it over every clause, trang 18). Nothing is cached.

### Strategy 2: interning via the Factory Method (trang 29–30)

"intern the objects so there's at most one object with a given value". If that holds, `==` and value equality coincide and comparison becomes a pointer test. The price is that creation must funnel through one place able to enforce the invariant — which a public constructor cannot. Hence the pattern: "instead of constructor, client calls a static 'factory' method",

```java
public static T make () { return new T(); }
```

and its decisive property: "factory method can call constructor, but can also recycle objects" (trang 30). A constructor *must* produce a fresh object; a static method may return an existing one.

### The `Literal` hierarchy and the intern table (trang 30)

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

Five mechanics:

1. **The constructor is private**, so `make` is the only door and interning cannot be bypassed.
2. **The table is `static`, per subclass, keyed by the name string**: one map get on the hit path, one get plus create plus put on the miss path.
3. **`negation` links are set once, in both directions**, at creation; because both objects are interned and immutable, the pair stays consistent forever.
4. **The negative counterpart is created eagerly** (`Neg n = new Neg(name)` inside the `if (l==null)` block), so a `Pos` never exists without its `Neg`.
5. **`alloc` is reassigned, not mutated** (`alloc = alloc.put(name, l)`), matching the persistent style of `ListSet` and `Environment` (trang 7, 22).

The cost: static mutable state shared program-wide — a thing the rest of the lecture's design avoids.

## Ví dụ / số liệu

- 2 constructions of `Literal("S")` yielding 1 printed answer: "not" (trang 29).
- 2 strategies: `equals` by value; interning (trang 29).
- 2 links set per interned pair (`l.negation = n`, `n.negation = l`) (trang 30).
- 1 map lookup per `make` call on the hit path; 1 lookup + 1 creation + 1 put on the miss path (trang 30).

## Ngoại lệ & cảnh báo

- **Signature inconsistency.** `Literal`'s constructor is `public Literal (Variable name)` with body `this.var = new bool.Variable(name)`, while `Pos(String name)` calls `super(name)` with a `String` (trang 30). A `String` cannot be passed to a `Variable` parameter as written. `[KHÔNG RÕ: kiểu tham số của Literal(Variable) mâu thuẫn với lời gọi super(name:String)]`
- **`Neg` is never declared**: `Pos.make` constructs it, but the class, its constructor visibility and its own `make` are absent. `[KHÔNG RÕ: lớp Neg không xuất hiện trong raw]`
- **The table interns one polarity only.** `alloc` is declared in `Pos` and typed `Map<String,Pos>`, so `Neg` objects are interned only indirectly; whether `Neg` has its own table is not shown (trang 30).
- **The strategy is never adopted explicitly.** Trang 29 presents two; trang 30 develops the second; no slide says `equals` was dropped or that the solver relies on `==`. `[KHÔNG RÕ: lựa chọn cuối cùng giữa equals và interning không được phát biểu]`
- **`hashCode` is never mentioned.** Interning makes identity comparison valid, which is why the question does not arise here; but the deck never discusses the `equals`/`hashCode` contract for the value-comparing alternative. Any statement about `hashCode` would be invention and is absent.
- **Static mutable state** — `alloc` is `static` and reassigned; nothing is said about thread safety, test isolation or memory growth (trang 30).
- **Trang 28 and trang 31 have no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`; possibly the `reduce` diagram and the rest of the hierarchy. Not reconstructed.

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 3, 18, 23, 24, 29, 30, 40. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. Code reproduced with re-indentation only.

## Chủ đề liên quan

- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — `Clause.reduce`, the client that forces this design.
- [`03-dpll-and-the-types-it-needs.md`](03-dpll-and-the-types-it-needs.md) — the `solve` loop where comparisons happen.
- [`07-sudoku-case-study-and-modern-solvers.md`](07-sudoku-case-study-and-modern-solvers.md) — the scale at which comparison cost matters.
- Skill: [`../../skill_set/apply-factory-method/SKILL.md`](../../skill_set/apply-factory-method/SKILL.md).
