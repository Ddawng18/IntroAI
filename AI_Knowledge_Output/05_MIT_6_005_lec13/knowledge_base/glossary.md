---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [glossary, thuật ngữ, định nghĩa, SAT, data abstraction]
last_processed: 2026-12-10
---

# glossary — Terms, verbatim definitions, page numbers

Quoted text is exactly as the slide deck words it (the deck's own spelling and ligatures preserved, e.g. "deﬁned", "behaviourally"). A term marked *(no definition given)* is used by the deck without being defined there; the gloss given is a one-line orientation drawn from how the deck uses it, not an added definition. Page numbers are PDF pages.

## A. Types and abstraction

| Term | Definition (verbatim where possible) | Trang |
|---|---|---|
| **datatype production** | "datatypes defined by their structure or representation" (trang 8). The deck's own example is the formula production `F = Var(name:String) + Or(left:F,right:F) + And(left:F,right:F) + Not(formula:F)` (trang 5). | 8, 5 |
| **abstract datatype (ADT)** | "datatypes defined by their operations or behavior" (trang 8); "abstract datatypes: user-deﬁned types" (trang 8); "an integer is something you can add, multiply, etc"; "a set is something you can test membership in, union, etc" (trang 9). | 8, 9 |
| **abstract type — defining property** | "deﬁned by operations" (trang 9). | 9 |
| **encapsulation** | "representation is hidden or 'encapsulated'": "client can't see how the type is represented in memory" (trang 9). Motivated on trang 10 by "two reasons for encapsulation of representations": rep independence and rep invariants. | 9, 10 |
| **rep independence** | "if client can't see choice of rep, implementor can change it" (trang 10). Examples given: "integers: your program can run on a different platform"; "sets: programmer can switch rep from list to array" (trang 10). Restated on trang 27 as "want to be able to change rep without changing client". | 10, 27 |
| **rep invariant** | "not all values of the rep make legal abstract values"; "prevent client from accessing rep so code of ADT can preserve invariants" (trang 10). The only concrete invariant given is "eg: sets: make sure element does not appear twice" (trang 10). *(No formal definition of "rep invariant" is given in the deck; "clever representation invariants" is promised for later in the course, trang 38.)* | 10, 38 |
| **rep exposure** | The deck never uses the noun "rep exposure"; it grades exposure in prose: "if client can access ﬁelds directly — rep is fully 'exposed': heavy modiﬁcation of client code required"; "if client calls methods that return ﬁelds directly — can ﬁx by modifying ADT methods, but will be ugly"; "if client can't access ﬁelds even indirectly (as in previous slide) — ADT is easily modiﬁed locally" (trang 27). | 27 |
| **language support for data abstraction** | "packaging operations with representations"; "hiding representation from clients" (trang 9). | 9 |
| **classic types / classic ADTs** | "widely applicable types are usually polymorphic"; "these are the 'classic ADTs'" (trang 11). In Java: "found in the standard package java.util"; "often called 'Java collection framework'" (trang 11). | 11 |
| **domain-specific vs. generic types** | "some types are speciﬁc to a domain (clause, literal)"; "some have wide application (list, set)" (trang 11). | 11 |
| **polymorphic** | *(no definition given)* Used of widely applicable types: "widely applicable types are usually polymorphic" (trang 11). | 11 |
| **producer** | *(no definition given; defined only by example)* A mutating or deriving operation that yields a new value of the type: in the zoo table the producer column holds `add, append` (list), `enq, deq` (queue), `push, pop` (stack), `put` (map), `insert, remove` (set), `insert, remove` (bag) (trang 12). On trang 23: "add, reduce are the key 'producers'". | 12, 23 |
| **observer** | *(no definition given; defined only by example)* A query operation: `first, rest, ith` (list), `first` (queue), `top` (stack), `get` (map), `contains` (set), `count` (bag) (trang 12). | 12 |
| **common rep** | *(no definition given)* The representations a type is usually built on: `array, linked list` (list), `array, list, circular buffer` (queue), `array, list` (stack), `association list, hash table, tree` (map), `map, list, array, bitvector, tree` (set), `map, array, association list` (bag) (trang 12). | 12 |

## B. Logic and SAT

| Term | Definition (verbatim where possible) | Trang |
|---|---|---|
| **clausal form** | "recall that algorithm acts on formula represented as clause-set"; "product of sums: need every clause true, some literal in each clause" (trang 15). | 15 |
| **clause** | "clause is disjunction of set of literals; empty means FALSE, no rep of TRUE" (trang 23). Elsewhere the deck speaks of a "clause-set" (trang 15) and of `List<Clause>` in code (trang 18). | 23, 15, 18 |
| **unit clause** | *(no definition given)* Identified by the observer `isUnit()` and used as the trigger for propagation: "if a clause contains one literal, set that literal to true" (trang 17); `if (min.isUnit()) { // a unit clause was found, so propagate }` (trang 18). | 17, 18 |
| **unit propagation** | "on top of backtracking search"; "if a clause contains one literal, set that literal to true" (trang 17). | 17 |
| **backtracking search** | "pick a literal, try false then true"; "if clause set is empty, success"; "if clause set contains empty clause, failure" (trang 15). | 15 |
| **DPLL** | "Davis-Putnam-Logemann-Loveland, 1962" — "classic SAT algorithm" (trang 17). | 17 |
| **environment** | *(no formal definition given)* "just a mapping from literals to booleans" (trang 22), implemented as `Map<Variable,Bool> bindings` (trang 22, 26) and read with `get`, which "return Bool.UNDEFINED if no mapping" (trang 22). | 22, 26 |
| **SAT solver** | *(no definition given)* The artifact the lecture builds; "a SAT solver needs: booleans, literals, clauses, environments" (trang 14). Usage example: proving `Socrates ⇒ Mortal` from `Socrates ⇒ Human ∧ Human ⇒ Mortal` (trang 15). | 14, 15 |
| **CNF** | Only in passing: "my solver converts to CNF" (trang 33). *(No definition or conversion algorithm given.)* | 33 |
| **product of sums** | "need every clause true, some literal in each clause" (trang 15). | 15 |
| **vacuous TRUE clause** | "clause set should not contain vacuous TRUE clauses" (trang 24) — a clause that has become unconditionally true and therefore carries no constraint. | 24 |

## C. Design and Java mechanics

| Term | Definition (verbatim where possible) | Trang |
|---|---|---|
| **non-deterministic observer** | "order not exposed in observers: chooseLiteral is non-deterministic" (trang 23) — the client may not rely on which literal is returned. | 23 |
| **equals (value equality)** | "use equals method, and code it to compare object values"; for literals: "compare names char-by-char every time!" (trang 29). | 29 |
| **interning** | "intern the objects so there's at most one object with a given value" (trang 29). Motivation: two constructors on equal arguments give distinct objects, so `a==b` prints "not" (trang 29). | 29 |
| **Factory Method (pattern)** | "instead of constructor, client calls a static 'factory' method": `public static T make () { return new T(); }`; "factory method can call constructor, but can also recycle objects" (trang 30). Listed as a pattern in the lecture plan (trang 3) and in the summary (trang 40). | 30, 3, 40 |
| **immutable type — equality note** | "equality of immutable types"; "calling constructor twice on same args gives distinct objects" (trang 29). | 29 |
| **`Bool.UNDEFINED`** | Third value of the lecture's own boolean ADT: "has three boolean values: TRUE, FALSE and UNDEFINED" (trang 21); `get` returns it when no mapping exists (trang 22). | 21, 22 |
| **`isUnit` / `isEmpty`** | "isUnit, isEmpty are for convenience of clients, not strictly necessary" (trang 23). | 23 |
| **`add` (on clause)** | "add (l): return clause obtained by adding l as a disjunct" (trang 23). | 23 |
| **`reduce` (on clause)** | "reduce (l): return clause obtained by setting l to TRUE" (trang 23). | 23 |
| **`chooseLiteral`** | *(no definition given)* The observer returning one literal of a clause; non-deterministic (trang 23); used on the smallest clause `min` in `solve` (trang 18). | 23, 18 |
| **`alloc` (intern table)** | `protected static Map<String,Pos> alloc = new ListMap<String,Pos>();` — the per-class table through which `Pos.make` recycles objects (trang 30). | 30 |
| **`occupies(i,j,k)`** | The Sudoku variable naming scheme: `Formula.makeVariable ("occupies(" + i + ","+ j + ","+ k + ")")` (trang 32). | 32 |
| **learning (SAT)** | "if literal choices ABC ended in failure, add {ABC}" (trang 38) — listed as one of the four things modern solvers do beyond the lecture's algorithm. | 38 |
| **representation invariant (clever, SAT)** | "clever representation invariants (explained later in course)" (trang 38) — named only; not explained in this lecture. | 38 |

## D. Terms the deck uses without defining

`Set<T>` (trang 5–7) is defined by its interface, not prose; `Literal`, `Variable`, `Formula`, `Neg`, `Pos`, `ListMap`, `EmptyList`, `List` are used but their definitions are not shown (trang 18, 26, 30, 32–34) — see [`_analysis_notes.md` §5](_analysis_notes.md). "SAT" itself is never expanded; the only expansion offered in the deck is of DPLL (trang 17).
