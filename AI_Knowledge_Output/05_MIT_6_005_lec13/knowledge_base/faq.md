---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [faq, câu hỏi đáp, SAT solver, data abstraction, DPLL]
last_processed: 2026-12-10
---

# faq — 22 questions derived from the lecture

Answers are limited to what the deck says; each ends with its page. Where the deck leaves something open, the answer says so.

**Q1. What is the difference between a "datatype production" and an "abstract datatype"?**
A datatype production is a datatype "deﬁned by their structure or representation"; an abstract datatype is "deﬁned by their operations or behavior" (trang 8). The formula type `F = Var(name:String) + Or(...) + And(...) + Not(...)` is the deck's example of the first (trang 5); `Set<T>` with `{}` and union is its example of the second (trang 5, 8).

**Q2. Why does the lecture say a set "should be defined by operations instead" of as a list?**
Because defining `Set<T> = List<T>` exposes the structure (trang 5), whereas an abstract type is "deﬁned by operations" and its "representation is hidden or 'encapsulated'" (trang 9). The deck then shows a set defined purely by an interface (trang 6) with a list-based implementation behind it (trang 7) — the client sees the operations only.

**Q3. What exactly are the two reasons for encapsulating a representation?**
"rep independence" — "if client can't see choice of rep, implementor can change it" — and "rep invariants" — "not all values of the rep make legal abstract values" (trang 10). Examples: integers can move to another platform, sets can switch from list to array, and a set must "make sure element does not appear twice" (trang 10).

**Q4. Is a `Set` a list, a binary tree or an array?**
The deck poses exactly this question as the illustration of hidden representation: "is set a list? a binary tree? an array?" (trang 9). Its answer is that the client cannot see which, and the zoo table lists all of `map, list, array, bitvector, tree` as common reps for sets (trang 12).

**Q5. What does the `Set<E>` interface actually contain?**
Seven operations: `add`, `remove`, `addAll`, `contains`, `choose`, `isEmpty`, `size` — all returning either `Set<E>`, `boolean`, `E` or `int` (trang 6).

**Q6. How is the set implemented in the lecture?**
`public class ListSet<E> implements Set<E>` holding `private List<E> elements`, initialised to `new EmptyList<E>()`; `add` returns `this` if the element is already present and otherwise a **new** `ListSet` over `elements.add(e)`; `remove` recurses over the list and rebuilds (trang 7).

**Q7. Why does a SAT solver need a hand-written boolean type when Java has `boolean`?**
The deck does not give a direct justification; it states "introduced my own boolean ADT" with "three boolean values: TRUE, FALSE and UNDEFINED" and asks rhetorically "why did I do this?" (trang 21). The three-valued behaviour is visible in use: `Environment.get` returns `Bool.UNDEFINED` when a variable has no mapping (trang 22). `[KHÔNG RÕ: the slide poses the question but the extract contains no answer sentence]`.

**Q8. How do `and`, `or` and `not` behave on `UNDEFINED`?**
From the code on trang 21: `and` returns `FALSE` if either side is `FALSE`, `TRUE` only if both are `TRUE`, otherwise `UNDEFINED`; `or` returns `FALSE` only if both are `FALSE`, `TRUE` if either is `TRUE`, otherwise `UNDEFINED`; `not` maps `FALSE↔TRUE` and leaves `UNDEFINED` as `UNDEFINED`.

**Q9. Should `Environment` be an ADT at all?**
The deck weighs it: "should Environment be an ADT at all? just a mapping from literals to booleans" — then "decided yes, in case I wanted to add functionality later", and "sure enough, I did: return Bool.UNDEFINED if no mapping" (trang 22). So: yes, justified retroactively by an added behaviour.

**Q10. What is a clause, in this lecture's terms?**
"clause is disjunction of set of literals; empty means FALSE, no rep of TRUE" (trang 23). A clause-set is the "product of sums: need every clause true, some literal in each clause" (trang 15).

**Q11. Why is `chooseLiteral` allowed to be non-deterministic?**
Because "order not exposed in observers: chooseLiteral is non-deterministic" (trang 23) — the clause deliberately does not commit to an order, so the implementation keeps freedom. Similarly `isUnit` and `isEmpty` "are for convenience of clients, not strictly necessary" (trang 23).

**Q12. What is the design problem with `add` and `reduce` when the result is TRUE?**
`add(l)` returns the clause with `l` added as a disjunct and `reduce(l)` the clause with `l` set to TRUE; but `add S to {S}` yields a clause that is unconditionally true, and the type has "no rep of TRUE" (trang 23, 24). Options considered: create a clause for a special TRUE value, throw an exception, or return `null` — and the deck's considerations are that the clause set "should not contain vacuous TRUE clauses", "exceptions are awkward; in Java, best used only when not expected", and "compiler doesn't ensure that null return value is checked" (trang 24).

**Q13. Which of those three options does the code use?**
`null`: `reduceClauses` keeps a reduced clause only `if (r != null)`, so a clause that becomes TRUE disappears from the clause list (trang 18).

**Q14. How does the backtracking search decide success and failure?**
"if clause set is empty, success"; "if clause set contains empty clause, failure" (trang 15); the code agrees — `if (clauses.isEmpty()) return env;` and `if (c.isEmpty()) return null;` (trang 18). "stop when node contains {} (failure) or is empty (success)" (trang 16).

**Q15. How expensive is the basic backtracking search?**
"In worst case, number of leaves is 2^#literals" (trang 16).

**Q16. What does DPLL add to plain backtracking?**
Unit propagation: "on top of backtracking search"; "if a clause contains one literal, set that literal to true" (trang 17). In the worked example no splitting is needed — "propagate S, then H, then M" — and the clause set empties after three propagations (trang 17).

**Q17. Does unit propagation remove the exponential worst case?**
No: "often much better, but worst case still exponential" (trang 17).

**Q18. Why is comparing literals a design problem at all?**
Because `Clause.reduce` must compare literals (e.g. when S is true, `{SH}` reduces to `{H}` and `{SH}` reduces to TRUE — as printed, the two clauses differ only by which literal is negated, and the extraction loses the overbars), and "a SAT solver will do this a lot, so must be efﬁcient" (trang 29). Two constructors on the same argument give distinct objects — the slide's `a==b` prints "not" (trang 29) — so identity comparison is wrong by default.

**Q19. What are the two strategies for literal equality, and which one does the lecture adopt?**
"use equals method, and code it to compare object values" (for literals: "compare names char-by-char every time!") or "intern the objects so there's at most one object with a given value" (trang 29). The lecture then develops interning through a factory method: `Pos.make` consults `static Map<String,Pos> alloc` and recycles, also wiring the `negation` pair (trang 30). The deck presents interning as the way to make identity comparison valid; it does not state that `equals` is abandoned.

**Q20. What does the Sudoku case study demonstrate, and how well does it run?**
It demonstrates the whole pipeline on a real problem: allocate `size^3` boolean variables (`occupies(i,j,k)`), build at-most/at-least formulas per row/column/block, convert to CNF, solve, then read the solution back out of the `Environment` (trang 32–34). On a sample puzzle: "1,000 variables and 24,000 clauses", "about 10 seconds (on 2.4GHz Intel Mac with 2GB memory)", with the program printing `Time:9211ms` and a 9×9 grid (trang 36).

**Q21. Do the modern solvers listed differ from the lecture's DPLL in kind or only in engineering?**
The deck lists four additions — learning ("if literal choices ABC ended in failure, add {ABC}"), splitting heuristics, randomization ("restart with new literal order") and "clever representation invariants (explained later in course)" (trang 38). It does not characterise them as a different algorithm; it poses them as "what do they do beyond what I've explained?" (trang 38).

**Q22. What is the lecture's one-sentence takeaway?**
"deﬁne an abstract type by its operations" and "hide the representation from clients", with "Factory Method" as the pattern (trang 40).
