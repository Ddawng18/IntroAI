---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [index, mục lục, slide map, SAT solver, data abstraction]
last_processed: 2026-12-10
---

# index — Table of contents and slide map

Lecture: **6.005 Elements of Software Construction (Fall 2008), Lecture 13 — "designing a SAT solver, part 3"**, Daniel Jackson. Source: [`raw/pdf/mit_6_005_f08_lec13.md`](raw/pdf/mit_6_005_f08_lec13.md) (40 PDF pages, 39 printed slides; page 1 is the OCW cover).

## 1. Topics

| # | Chủ đề | File | Nội dung cốt lõi |
|---|---|---|---|
| 01 | Datatypes and data abstraction | [`topics/01-datatypes-and-data-abstraction.md`](topics/01-datatypes-and-data-abstraction.md) | Two views of a datatype — *datatype productions* defined by structure vs. *abstract datatypes* defined by operations (trang 8); representation hidden ("encapsulated"), language support for data abstraction (trang 9); two reasons for encapsulation: rep independence and rep invariants (trang 10); domain-specific vs. generic "classic ADTs" in `java.util` (trang 11); the producer/observer/common-rep comparison table for list, queue, stack, map, set, bag (trang 12) |
| 02 | `Set<T>` as an abstract type | [`topics/02-set-as-abstract-type.md`](topics/02-set-as-abstract-type.md) | The `vars : F -> Set<Var>` function over the formula datatype (trang 5); `Set<T> = List<T>` is the structural definition but a set *should* be defined by its operations `{}` and union (trang 5); the seven-method `Set<E>` interface (trang 6); `ListSet` as a persistent, immutably-updated implementation with `private List<E> elements` (trang 7) |
| 03 | DPLL and the types it needs | [`topics/03-dpll-and-the-types-it-needs.md`](topics/03-dpll-and-the-types-it-needs.md) | "A SAT solver needs booleans, literals, clauses, environments" (trang 14); clausal form = product of sums, the Socrates refutation example (trang 15); the backtracking search tree and the `2^#literals` worst case (trang 16); DPLL (Davis-Putnam-Logemann-Loveland, 1962) and unit propagation (trang 17); the recursive `solve` / `reduceClauses` implementation with shortest-clause selection (trang 18, repeated at trang 20) |
| 04 | `Bool`, `Environment`, `Clause` — designing operations | [`topics/04-bool-environment-clause-operations.md`](topics/04-bool-environment-clause-operations.md) | The hand-written three-valued `enum Bool { TRUE, FALSE, UNDEFINED }` with `and`/`or`/`not` (trang 21); `Environment` as `Map<Variable,Bool>` returning `UNDEFINED` for an absent mapping (trang 22); the eight-operation `Clause` API, non-deterministic `chooseLiteral`, `add`/`reduce` as the key producers (trang 23); what `add`/`reduce` should return when the result is TRUE — sentinel clause vs. exception vs. `null`, and why `null` was chosen (trang 24) |
| 05 | Choice of rep and rep independence | [`topics/05-rep-choice-and-rep-independence.md`](topics/05-rep-choice-and-rep-independence.md) | One abstract type, two representations: `Map<Variable,Bool>` vs. `Set<Variable> trues, falses` (trang 26); the three grades of client access — direct fields ("fully exposed"), field-returning methods, no access at all — and why independence needs *language support plus programmer discipline* (trang 27) |
| 06 | Equality and Factory Method | [`topics/06-equality-and-factory-method.md`](topics/06-equality-and-factory-method.md) | Why literals must be compared (`Clause.reduce`) and must compare cheaply (trang 29); two constructors on equal arguments give distinct objects, `a==b` prints "not" (trang 29); two strategies — value-comparing `equals` ("compare names char-by-char every time") or **interning** (trang 29); the Factory Method pattern and the `Pos.make` intern table that also wires up `negation` pairs (trang 30) |
| 07 | Sudoku case study and modern solvers | [`topics/07-sudoku-case-study-and-modern-solvers.md`](topics/07-sudoku-case-study-and-modern-solvers.md) | `Sudoku` fields and variable allocation for `dim=3` → `size=9` → 729 `occupies` variables (trang 32); generating at-most/at-least formulas per row, column, block then converting to CNF (trang 33); `interpretSolution` reading each variable out of the `Environment` (trang 34); `solveStandardPuzzle` timing with `System.nanoTime()` (trang 35); the sample run — 1.000 variables, 24.000 clauses, ≈10 s, `Time:9211ms`, printed 9×9 solution (trang 36); what Sat4J/Chaff/Berkmin/MiniSat add: learning, splitting heuristics, randomization, clever rep invariants (trang 38); closing principles and patterns (trang 40) |

Fallback vocabulary: [`glossary.md`](glossary.md) · numbers and names: [`facts_and_data.md`](facts_and_data.md) · trust: [`_analysis_notes.md`](_analysis_notes.md) · questions: [`faq.md`](faq.md).

## 2. Mục trong bài giảng → topic

Page numbers are **PDF pages**; the printed slide number is the PDF page minus one (see [`README.md` §1](README.md)).

| Trang PDF | Slide (bản in) | Mục trong bài giảng | Topic |
|---|---|---|---|
| 1 | — | MIT OpenCourseWare cover: "6.005 Elements of Software Construction / Fall 2008", citation and terms-of-use URLs | [`README.md`](README.md) (metadata only) |
| 2 | 1 | Title: "6.005 elements of software construction / designing a SAT solver, part 3 / Daniel Jackson" | [`README.md`](README.md), [`_analysis_notes.md`](_analysis_notes.md) |
| 3 | 2 | "plan for today": topics (datatypes and structure; the idea of data abstraction; types and operations for DPLL; example abstract types & design challenges; designing an equals operation) and pattern (Factory Method, in `Literal`) | [`01`](topics/01-datatypes-and-data-abstraction.md), [`06`](topics/06-equality-and-factory-method.md) |
| 4 | 3 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 5 | 4 | "using sets": `vars : F -> Set<Var>`, the `F = Var + Or + And + Not` datatype, `vars` over variants, `Set<T>` defined structurally vs. "by operations instead: {}, ∪" | [`02`](topics/02-set-as-abstract-type.md) |
| 6 | 5 | "a set interface": `public interface Set<E>` with `add`, `remove`, `addAll`, `contains`, `choose`, `isEmpty`, `size` | [`02`](topics/02-set-as-abstract-type.md) |
| 7 | 6 | "a set implementation": `class ListSet<E> implements Set<E>`, `private List<E> elements`, `add`/`remove`/`contains` | [`02`](topics/02-set-as-abstract-type.md) |
| 8 | 7 | "a new viewpoint": datatype productions (structure/representation) vs. abstract datatypes (operations/behavior); extending the type repertoire — integers `+, *, <, =`, array `get`/`store`, string `concat`/`charAt`, set `{}`, `∪`, `...` | [`01`](topics/01-datatypes-and-data-abstraction.md) |
| 9 | 8 | "what makes an abstract type?": defined by operations, representation hidden/"encapsulated", language support for data abstraction | [`01`](topics/01-datatypes-and-data-abstraction.md) |
| 10 | 9 | "encapsulation": two reasons — rep independence (platform change; list→array) and rep invariants (no duplicate set elements) | [`01`](topics/01-datatypes-and-data-abstraction.md), [`05`](topics/05-rep-choice-and-rep-independence.md) |
| 11 | 10 | "classic types": domain-specific (`clause`, `literal`) vs. widely applicable (`list`, `set`), polymorphic "classic ADTs", Java `java.util` / "Java collection framework" | [`01`](topics/01-datatypes-and-data-abstraction.md) |
| 12 | 11 | "a zoo of types": list/queue/stack/map/set/bag table of producers, observers, common reps + two notes | [`01`](topics/01-datatypes-and-data-abstraction.md) |
| 13 | 12 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 14 | 13 | "what types do you need?": a square-root procedure needs floating point; a SAT solver needs booleans, literals, clauses, environments; design datatypes before other components | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 15 | 14 | "basic backtracking algorithm": clausal form, product of sums, backtracking search, empty clause-set = success, empty clause = failure, the Socrates example | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 16 | 15 | "backtracking execution": the `{SH}{HM}{S}{M}` search tree, stop conditions, worst case `2^#literals` | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 17 | 16 | "DPLL": Davis-Putnam-Logemann-Loveland 1962, unit propagation, the unit-only example, "often much better, but worst case still exponential" | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 18 | 17 | "an implementation": `solve(List<Clause>)`, `solve(List<Clause>, Environment)`, `reduceClauses` | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 19 | 18 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 20 | 19 | "types and operations": the same `solve`/`reduceClauses` listing, re-read as a datatype inventory | [`03`](topics/03-dpll-and-the-types-it-needs.md) |
| 21 | 20 | "bool type": own boolean ADT with `TRUE`, `FALSE`, `UNDEFINED`; `and`, `or`, `not` | [`04`](topics/04-bool-environment-clause-operations.md) |
| 22 | 21 | "environment type": should `Environment` be an ADT at all; `Map<Variable,Bool> bindings`; `put`; `get` returning `UNDEFINED` | [`04`](topics/04-bool-environment-clause-operations.md) |
| 23 | 22 | "clause type": constructors, `add`, `reduce`, `chooseLiteral`, `isUnit`, `isEmpty`, `size`; three notes on observers and producers | [`04`](topics/04-bool-environment-clause-operations.md) |
| 24 | 23 | "designing operations": what `add`/`reduce` return when the result is TRUE; three options; three considerations | [`04`](topics/04-bool-environment-clause-operations.md) |
| 25 | 24 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 26 | 25 | "choice of rep": the same abstract type with `Map<Variable,Bool>` and with `Set<Variable> trues, falses` | [`05`](topics/05-rep-choice-and-rep-independence.md) |
| 27 | 26 | "achieving rep independence": direct field access vs. field-returning methods vs. no access; language support + programmer discipline | [`05`](topics/05-rep-choice-and-rep-independence.md) |
| 28 | 27 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 29 | 28 | "comparing literals": why compare, `a==b` prints "not", two strategies (`equals` char-by-char vs. interning) | [`06`](topics/06-equality-and-factory-method.md) |
| 30 | 29 | "interning with a factory method": the factory pattern, `public static T make()`, `Literal`, `Pos.make` with `static Map<String,Pos> alloc` | [`06`](topics/06-equality-and-factory-method.md) |
| 31 | 30 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 32 | 31 | "allocating variables": `Sudoku` fields `dim`, `size`, `square`, `occupies`; the triple loop calling `Formula.makeVariable`; `fromFile` | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 33 | 32 | "creating formula": at-most and at-least formulas per row, column, block; "my solver converts to CNF"; the `getFormula` listing | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 34 | 33 | "interpreting the solution": iterate the puzzle, look each variable up in the environment, `eval(e) == Bool.TRUE` | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 35 | 34 | "executing the solver": `solveStandardPuzzle`, the five progress printouts, `System.nanoTime()`, `timeTaken/1000000 + "ms"` | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 36 | 35 | "sample run": 1.000 variables / 24.000 clauses, ≈10 s on a 2.4 GHz Intel Mac with 2 GB, the printed solution, `Time:9211ms` | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 37 | 36 | "features of modern SAT solvers" — section title only, no footer | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 38 | 37 | "modern SAT solvers": Sat4J, Chaff, Berkmin, MiniSat URLs; learning, splitting heuristics, randomization, clever representation invariants; the DNA-computing NYT article | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md) |
| 39 | 38 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` | [`_analysis_notes.md` §6](_analysis_notes.md) |
| 40 | 39 | "summary": principles — define an abstract type by its operations, hide the representation from clients; pattern — Factory Method | [`07`](topics/07-sudoku-case-study-and-modern-solvers.md), [`README.md`](README.md) |

## 3. By task

| If you need to… | Go to |
|---|---|
| judge whether a type should be an ADT at all (trang 22) | [`04`](topics/04-bool-environment-clause-operations.md) |
| decide between sentinel, exception and `null` for a producer's degenerate result (trang 24) | [`04`](topics/04-bool-environment-clause-operations.md), [`../skill_set/handle-special-result-values/SKILL.md`](../skill_set/handle-special-result-values/SKILL.md) |
| keep a representation changeable (trang 26–27) | [`05`](topics/05-rep-choice-and-rep-independence.md), [`../skill_set/avoid-rep-exposure/SKILL.md`](../skill_set/avoid-rep-exposure/SKILL.md) |
| design an immutable value type with producers and observers (trang 23, 26–27) | [`../skill_set/design-immutable-adt/SKILL.md`](../skill_set/design-immutable-adt/SKILL.md) |
| make equality cheap and safe for a value type (trang 29–30) | [`../skill_set/apply-factory-method/SKILL.md`](../skill_set/apply-factory-method/SKILL.md) |
| see where the abstract `Formula` of trang 5 turns into the `Formula` API of trang 32–34 | [`_analysis_notes.md` §4](_analysis_notes.md) |
