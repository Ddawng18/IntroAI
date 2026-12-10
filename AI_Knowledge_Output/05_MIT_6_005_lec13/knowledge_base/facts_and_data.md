---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [facts, số liệu, tham số, danh sách, SAT solver]
last_processed: 2026-12-10
---

# facts_and_data — Numbers, names, parameters, fixed lists

Every entry carries its page. Nothing here is computed or inferred beyond simple arithmetic on numbers the deck itself prints (such arithmetic is labelled "derived"). Page numbers are PDF pages; the printed slide number is the PDF page minus one.

## 1. Numbers

| Fact | Value | Trang |
|---|---|---|
| PDF pages in the deck | 40 | 1–40 (extract); `_inventory.md` §1 |
| Pages with a text layer | 33 | `_inventory.md` §2 |
| Pages with no text layer | 7 (pages 4, 13, 19, 25, 28, 31, 39) | `_inventory.md` §2 |
| Extracted characters | 17.943 | `_inventory.md` §1 |
| File size | 218.862 bytes | `_inventory.md` §1 |
| Printed slides | 39 (page 1 of the PDF is the OCW cover; printed numbers lag the PDF page by one) | derived from footers "4©…" on trang 5 … "39©…" on trang 40 |
| Lecture year / term | Fall 2008 | 1, 2 |
| Year in every slide footer | 2008 ("© Daniel Jackson 2008") | 3–36, 38, 40 |
| DPLL publication year | 1962 | 17 |
| Values in the lecture's `Bool` type | 3 — `TRUE`, `FALSE`, `UNDEFINED` | 21 |
| Operations in the `Set<E>` interface | 7 — `add`, `remove`, `addAll`, `contains`, `choose`, `isEmpty`, `size` | 6 |
| Operations in the `Clause` API shown | 8 — two constructors plus `add`, `reduce`, `chooseLiteral`, `isUnit`, `isEmpty`, `size` | 23 |
| Types compared in the "zoo of types" table | 6 — list, queue, stack, map, set, bag | 12 |
| Reasons for encapsulation | 2 — rep independence, rep invariants | 10 |
| Strategies for comparing literals | 2 — value-comparing `equals`, interning | 29 |
| Design options when `add`/`reduce` yield TRUE | 3 — create a clause for a special TRUE value, throw an exception, return `null` | 24 |
| Considerations among those options | 3 — no vacuous TRUE clauses in the clause set; exceptions are awkward; the compiler doesn't ensure a `null` return is checked | 24 |
| Grades of client access to a representation | 3 — direct field access (fully exposed), methods returning fields, no access even indirectly | 27 |
| Representations of `Environment` shown | 2 — `Map<Variable,Bool>` and `Set<Variable> trues, falses` | 26 |
| Backtracking worst case (leaves) | `2^#literals` | 16 |
| Sudoku `dim` used in the case study | 3 | 32, 35 |
| Sudoku `size` | `dim * dim` = 9 (derived from `size = dim * dim` on trang 32 with `dim = 3`) | 32 |
| `square` array shape | `int[size][size]` = 9×9 | 32 |
| `occupies` array shape | `Formula[size][size][size]` = 9×9×9 = 729 variables (derived) | 32 |
| Variables in the sample run | 1.000 | 36 |
| Clauses in the sample run | 24.000 | 36 |
| Reported run time | "about 10 seconds" | 36 |
| Measured run time printed by the program | `Time:9211ms` — i.e. 9211 milliseconds ≈ 9,2 seconds, consistent with the "about 10 seconds" stated on the same slide | 36 |
| Timer resolution used | `System.nanoTime()`; printed as `timeTaken/1000000 + "ms"` (nanoseconds → milliseconds) | 35 |
| Progress messages printed | 5 — "Parsing...", "Creating SAT formula...", "Solving...", "Interpreting solution...", "Solution is: \n" | 35, 36 |
| Modern solvers named | 4 — Sat4J, Chaff, Berkmin, MiniSat | 38 |
| Features beyond the lecture's algorithm | 4 — learning, splitting heuristics, randomization, clever representation invariants | 38 |
| Solution grid size in the sample output | 9 rows × 9 columns | 36 |
| New York Times article date | March 19, 2002 | 38 |
| Hardware of the sample run | "2.4GHz Intel Mac with 2GB memory" | 36 |

## 2. Names and string constants

| Name | Exact form in the source | Trang |
|---|---|---|
| Course | "6.005 Elements of Software Construction" | 1, 2 |
| Institution / programme | "MIT OpenCourseWare", "http://ocw.mit.edu" | 1 |
| Term | "Fall 2008" | 1, 2 |
| Lecturer | "Daniel Jackson" | 2 |
| Lecture title | "designing a SAT solver, part 3" | 2 |
| Terms-of-use URL | "http://ocw.mit.edu/terms" | 1 |
| Java package cited for classic ADTs | "java.util" | 11 |
| Framework nickname | "Java collection framework" | 11 |
| Formula variable naming | `"occupies(" + i + ","+ j + ","+ k + ")"` | 32 |
| Solver: Sat4J | "Sat4J (all Java) http://www.sat4j.org/" | 38 |
| Solver: Chaff | "Chaff http://www.princeton.edu/~chaff" | 38 |
| Solver: Berkmin | "Berkmin http://eigold.tripod.com/BerkMin.html" | 38 |
| Solver: MiniSat | "MiniSat http://minisat.se/" | 38 |
| Newspaper article | "'In Classic Math Riddle, DNA Gives a Satisfying Answer', George Johnson, New York Times, March 19, 2002" | 38 |
| Interface / class names on the slides | `Set<E>`, `ListSet<E>`, `EmptyList<E>`, `List<E>`, `Environment`, `Clause`, `Literal`, `Pos`, `Neg`, `Variable`, `Bool`, `Formula`, `Sudoku`, `ListMap<String,Pos>` | 5–7, 18, 21–23, 26, 30, 32 |
| Method / constant names on the slides | `vars`, `add`, `remove`, `addAll`, `contains`, `choose`, `isEmpty`, `size`, `put`, `get`, `reduce`, `chooseLiteral`, `isUnit`, `solve`, `reduceClauses`, `make`, `makeVariable`, `fromFile`, `getFormula`, `interpretSolution`, `solveStandardPuzzle`, `eval`, `and`, `or`, `not`, `implies`, `getVariable`, `getNegation`, `TRUE`, `FALSE`, `UNDEFINED`, `alloc` | 5–7, 18, 21–24, 26, 30, 32–35 |

## 3. Fixed lists

**Plan for today (trang 3)** — topics: (1) datatypes and structure, (2) the idea of data abstraction, (3) types and operations for DPLL, (4) example abstract types & design challenges, (5) designing an equals operation. Pattern: Factory Method (in `Literal`).

**The datatype production for formulas (trang 5)**:
```
F = Var(name:String) + Or(left:F,right:F) + And(left:F,right:F) + Not(formula:F)
```
plus the function declaration `vars: F -> Set<Var>` and its four defining equations (trang 5).

**The `Set<E>` interface, verbatim (trang 6)**:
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

**Operations offered as evidence that types are behavioural (trang 8)**: integers `+ , * , < , =`; array `get(a,i), store(a,i,e)`; string `concat(s,t), charAt(s,i)`; set `{}, ∪, [glyph unreadable]`.

**Zoo of types, verbatim (trang 12)**:

| type | overview | producers | observers | common reps |
|---|---|---|---|---|
| list | sequence for concatenation and front-append | add, append | first, rest, ith | array, linked list |
| queue | FIFO: first in, first out | enq, deq | first | array, list, circular buffer |
| stack | LIFO: last in, first out | push, pop | top | array, list |
| map | associates keys and values | put | get | association list, hash table, tree |
| set | unordered collection | insert, remove | contains | map, list, array, bitvector, tree |
| bag | like set, but element can appear more than once | insert, remove | count | map, array, association list |

Two notes attached to that table: "producers and observers: just examples"; "common reps: some (eg, hash table, bitvector) just for mutable versions" (trang 12).

**Elements of the basic backtracking algorithm (trang 15)**: backtracking search (pick a literal, try false then true); empty clause set = success; clause set containing an empty clause = failure.

**The Socrates run, verbatim (trang 15–16)**: goal `Socrates ⇒ Mortal` from `Socrates ⇒ Human ∧ Human ⇒ Mortal`; solver input `Socrates ⇒ Human ∧ Human ⇒ Mortal ∧ ¬(Socrates ⇒ Mortal)`; clausal form `{{¬Socrates,Human},{¬Human,Mortal},{Socrates},{¬Mortal}}`; shorthand `{SH}{HM}{S}{M}`. Outcome: "all paths fail, so theorem is valid" (trang 16).

**The DPLL unit-propagation run, verbatim (trang 17)**:
```
{SH}{HM}{S}{M}
unit S
{H}{HM}{M}
unit H
{M}{M}
unit M
{}
```

**The four things modern solvers add (trang 38)**: "learning: if literal choices ABC ended in failure, add {ABC}"; "splitting heuristics: pick the literal to split on carefully"; "randomization: restart with new literal order"; "clever representation invariants (explained later in course)".

**Closing principles and patterns (trang 40)**: principles — "deﬁne an abstract type by its operations", "hide the representation from clients"; patterns — "Factory Method".

## 4. Parameters and signature details worth preserving

- `solve` has two arities: `public static Environment solve(List<Clause> clauses)` and `private static Environment solve(List<Clause> clauses, Environment env)` (trang 18, 20).
- The clause chosen for branching is the **shortest** one: `if (min == null || c.size() < min.size()) min = c;` (trang 18, 20) — the deck labels this only as `min`, and gives no rationale for shortest-first.
- A `null` return from `solve` means unsatisfiable: `if (c.isEmpty()) return null; // if empty clause found, then unsat` (trang 18).
- `reduceClauses` drops a clause when `c.reduce(l)` returns `null`: `if (r != null) reducedClauses = reducedClauses.add(r);` (trang 18) — i.e. the "return null" option of trang 24 is what the code actually does.
- The solver flips a negative branch literal positive before splitting: `if (l instanceof NegLiteral) l = l.getNegation();` (trang 18); note the class name here is `NegLiteral`, while trang 30 shows a class named `Neg` — see [`_analysis_notes.md` §4](_analysis_notes.md).
- `Bool` is used through a lowercase package qualifier: `bool.Variable v = l.getVariable();` (trang 18, 20) and `new bool.Variable(name)` (trang 30).
- `Environment.get` returns `Bool.UNDEFINED` when the map has no entry (`if (b==null) return Bool.UNDEFINED;`) (trang 22, 26).
- `Environment.put` is written as `return new Environment (bindings.put (v, b));` — a functional update returning a new `Environment` (trang 22).
- `Pos.make` is the only entry point: `private Pos (String name)` is private, `public static Pos make (String name)` is the factory; it stores `alloc = alloc.put(name, l)` (trang 30).
- `Pos.make` creates the negative counterpart and links both directions: `Neg n = new Neg(name); l.negation = n; n.negation = l;` (trang 30).
- The Sudoku entry point hard-codes `dim = 3`: `Sudoku s = Sudoku.fromFile (filename, 3);` (trang 35).
