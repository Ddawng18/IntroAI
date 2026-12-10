---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [DPLL, clausal form, backtracking, unit propagation, SAT solver types]
last_processed: 2026-12-10
---

# 03 — DPLL and the types a SAT solver needs

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 14 | "what types do you need?": square root needs floating point; a SAT solver needs "booleans, literals, clauses, environments"; design datatypes first |
| 15 | "basic backtracking algorithm": clausal form as product of sums; the three elements; the Socrates refutation |
| 16 | "backtracking execution": the search tree, the stop rule, the `2^#literals` worst case |
| 17 | "DPLL": Davis-Putnam-Logemann-Loveland 1962; unit propagation; the unit-only run; performance |
| 18 | "an implementation": `solve(List<Clause>)`, `solve(List<Clause>, Environment)`, `reduceClauses` |
| 19 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 20 | "types and operations": the same listing re-read as a type inventory |

## Tóm tắt

The deck derives the datatypes from the algorithm: a square-root procedure needs floating point because that is what it computes over, and "a SAT solver needs booleans, literals, clauses, environments" for the same reason, so you "design datatypes before other program components" (trang 14). The algorithm follows in three steps — clausal form (trang 15), backtracking with its `2^#literals` worst case (trang 16), unit propagation as an accelerator that leaves the worst case unchanged (trang 17) — then the recursive implementation (trang 18), re-read as a type inventory (trang 20). Every name in that listing becomes a design obligation.

## Nội dung chi tiết

### From computation to datatypes (trang 14)

"A square root procedure needs floating point numbers"; "a SAT solver needs booleans, literals, clauses, environments". The generalisation: "characteristic of complex programs — computations deﬁned over set of datatypes; most of the datatypes are not built-in, but user-deﬁned; so design datatypes before other program components". The algorithm is shown so the list is derived rather than guessed (trang 14).

### Clausal form (trang 15)

"recall that algorithm acts on formula represented as clause-set"; "product of sums: need every clause true, some literal in each clause". The three elements: "backtracking search: pick a literal, try false then true"; "if clause set is empty, success"; "if clause set contains empty clause, failure" (trang 15).

The worked example is a refutation — negate the conclusion, conjoin, convert to clauses, show unsatisfiability:

- goal: "want to prove Socrates㱺Mortal from Socrates㱺Human 㱸 Human㱺Mortal" (`㱺` = implication, `㱸` = conjunction);
- solver input: `Socrates㱺Human 㱸 Human㱺Mortal 㱸 ¬ (Socrates㱺Mortal)`;
- clausal form: `{{¬Socrates,Human},{¬Human,Mortal},{Socrates},{¬Mortal}}`, shorthand `{SH}{HM}{S}{M}` (trang 15).

### The search tree and its cost (trang 16)

The slide traces the tree level by level, annotating each branch with the assignment made, and states the stop rule: "stop when node contains {} (failure) or is empty (success)" — both conditions are in the code (trang 18). The verdict: "in this case, all paths fail, so theorem is valid", and "in worst case, number of leaves is 2^#literals", one leaf per assignment (trang 16).

### DPLL and unit propagation (trang 17)

"DPLL — classic SAT algorithm — Davis-Putnam-Logemann-Loveland, 1962". The one addition over backtracking: "unit propagation — on top of backtracking search — if a clause contains one literal, set that literal to true". The run shows why it matters:

```
{SH}{HM}{S}{M}
unit S
{H}{HM}{M}
unit H
{M}{M}
unit M
{}
```

Three forced assignments empty the clause set with no splitting: "in this case, no splitting needed; propagate S, then H, then M". The verdict is hedged: "often much better, but worst case still exponential" (trang 17).

### The implementation (trang 18)

```java
public static Environment solve(List<Clause> clauses) {
  return solve (clauses, new Environment());}

private static Environment solve(List<Clause> clauses, Environment env) {
  if (clauses.isEmpty()) return env;            // if no clauses, trivially solvable
  Clause min = null;
  for (Clause c : clauses) {
    if (c.isEmpty()) return null;               // if empty clause found, then unsat
    if (min == null || c.size() < min.size()) min = c;
  }
  Literal l = min.chooseLiteral();
  bool.Variable v = l.getVariable();
  if (min.isUnit()) {                           // a unit clause was found, so propagate
    env = env.put(v, l instanceof PosLiteral ? Bool.TRUE : Bool.FALSE);
    return solve(reduceClauses (clauses,l), env);
  }                                             // else split
  if (l instanceof NegLiteral) l = l.getNegation();
  Environment solvePos = solve (reduceClauses (clauses,l), env.put(v, Bool.TRUE));
  if (solvePos == null)
    return solve (reduceClauses (clauses,l.getNegation()), env.put(v, Bool.FALSE));
  else return solvePos;
}

private static List<Clause> reduceClauses(List<Clause> clauses, Literal l) {
  List<Clause> reducedClauses = new EmptyList<Clause>();
  for (Clause c : clauses) {
    Clause r = c.reduce(l);
    if (r != null)
      reducedClauses = reducedClauses.add(r);
  }
  return reducedClauses;
}
```

Four behaviours the prose did not state:

1. **It branches on the shortest clause** (`c.size() < min.size()`) — a splitting heuristic the deck credits to modern solvers on trang 38 without commenting on it here.
2. **`null` means two different things**: "unsatisfiable" from `solve`, "clause became TRUE, drop it" from `reduce` ([`../_analysis_notes.md`](../_analysis_notes.md) §4).
3. **The branch literal is normalised** (`if (l instanceof NegLiteral) l = l.getNegation();`) so the first branch assigns TRUE to a positive literal, the fallback taking the negation.
4. **`Environment` is threaded functionally** (`env.put(...)`), and `reduceClauses` rebuilds the list from `EmptyList` — nothing is mutated, which makes the two-way recursion safe.

### Re-reading the code as a type inventory (trang 20)

Trang 20 repeats the identical listing under the heading "types and operations", inviting the code to be read as a list of required types:

| Type | Operations demanded by the code |
|---|---|
| `List<Clause>` | `isEmpty`, iteration, `add` |
| `Environment` | no-arg constructor; `put(Variable, Bool)` returning an `Environment` |
| `Clause` | `isEmpty`, `size`, `chooseLiteral`, `isUnit`, `reduce` |
| `Literal` | `getVariable`, `getNegation`, `instanceof PosLiteral` / `NegLiteral` |
| `Variable` | map key; result of `getVariable` |
| `Bool` | `TRUE`, `FALSE` |
| `EmptyList<Clause>` | empty constructor; `add` |

That table is the bridge to slides 21–24, which design exactly these types.

## Ví dụ / số liệu

- 4 clauses in the Socrates clausal form (trang 15).
- `2^#literals` leaves in the worst case (trang 16).
- 3 unit propagations to reach `{}` (trang 17); DPLL dated 1962 (trang 17).
- 7 types named in the listing (trang 18, 20); 2 recursive `solve` calls in the split branch (trang 18).

## Ngoại lệ & cảnh báo

- **The tree annotation on trang 16 is garbled** ("set Hset H") — `[KHÔNG RÕ: dòng chú thích trên cây tìm kiếm bị dính chữ, không khôi phục được nhãn từng cạnh]`; the stop rule and the bound remain legible.
- **`NegLiteral` (trang 18) vs `Neg` (trang 30)** — two names for the negative-literal class, never reconciled.
- **`bool.Variable` is not in the trang 14 list** of four types, yet the implementation needs it (trang 18, 20).
- **`Formula` is absent from the implementation**: `solve` takes `List<Clause>`; the conversion is only alluded to on trang 33.
- **The listing is not compilable**: brace fragments precede the code, indentation is partly lost, and five types used have no definition in the deck.
- **No efficiency proof** — trang 17's sentence is the whole performance claim; trang 36's 10-second run is the only measurement.
- **Trang 19 has no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`; a recursion diagram may have been lost and is not reconstructed.

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 14, 15, 16, 17, 18, 20 (trang 20 duplicates trang 18 and is quoted once). Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson.

## Chủ đề liên quan

- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — the types this code demands, designed one by one.
- [`05-rep-choice-and-rep-independence.md`](05-rep-choice-and-rep-independence.md) — why `Environment` can be re-implemented without editing `solve`.
- [`07-sudoku-case-study-and-modern-solvers.md`](07-sudoku-case-study-and-modern-solvers.md) — the same solver at 1.000 variables.
- Skill: [`../../skill_set/design-immutable-adt/SKILL.md`](../../skill_set/design-immutable-adt/SKILL.md).
