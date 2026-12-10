---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [skill coverage, phủ nguồn, mapping, SAT solver]
last_processed: 2026-12-10
---

# _skill_coverage — every slide mapped to a skill or a topic

Coverage rule: every PDF page appears exactly once below. Pages with content map to a skill (`SKILL`) and/or the KB topic that owns them; the seven pages without a text layer map to the gap register and carry **no** invented content. `Trang` is the PDF page; the printed slide number is the PDF page minus one (trang 3 prints "2©", trang 40 prints "39©").

## 1. Coverage table

| Mục trong nguồn | Trang | Skill/Topic | Ghi chú |
|---|---|---|---|
| MIT OpenCourseWare cover — course title, citation and terms URLs | 1 | [`README.md`](../knowledge_base/README.md) | Metadata only: "6.005 Elements of Software Construction / Fall 2008" (trang 1) |
| Title slide — "designing a SAT solver, part 3", Daniel Jackson | 2 | [`README.md`](../knowledge_base/README.md) · [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §1 | Establishes the lecture's scope: part 3 of a sequence |
| "plan for today" — five topics + Factory Method pattern | 3 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) · `SKILL` [`apply-factory-method`](apply-factory-method/SKILL.md) | The plan is the KB's topic partition (trang 3) |
| *(no text layer)* | 4 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 1 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "using sets" — `vars : F -> Set<Var>`, the `F` production, `Set<T> = List<T>` rejected | 5 | topic [`02`](../knowledge_base/topics/02-set-as-abstract-type.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) | Operations-first definition (trang 5) |
| "a set interface" — seven-method `Set<E>` | 6 | topic [`02`](../knowledge_base/topics/02-set-as-abstract-type.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) step 1 | The interface to copy when listing operations (trang 6) |
| "a set implementation" — `ListSet`, private `elements`, invariant in `add` | 7 | topic [`02`](../knowledge_base/topics/02-set-as-abstract-type.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) steps 5–6 | Persistent update; invariant enforcement (trang 7) |
| "a new viewpoint" — datatype productions vs. abstract datatypes | 8 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) | The lecture's core distinction (trang 8) |
| "what makes an abstract type?" — operations, hidden rep, language support | 9 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) | The "client can't see" test (trang 9) |
| "encapsulation" — rep independence + rep invariants | 10 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) · topics [`05`](../knowledge_base/topics/05-rep-choice-and-rep-independence.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) | The two reasons, with examples (trang 10) |
| "classic types" — domain-specific vs. generic, `java.util` | 11 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) | Polymorphic "classic ADTs" (trang 11) |
| "a zoo of types" — list/queue/stack/map/set/bag table | 12 | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) · [`facts_and_data.md`](../knowledge_base/facts_and_data.md) §3 · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) step 2 | Producer/observer classification source (trang 12) |
| *(no text layer)* | 13 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 2 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "what types do you need?" — square root vs. SAT solver | 14 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) "when to use" | "design datatypes before other program components" (trang 14) |
| "basic backtracking algorithm" — clausal form, Socrates example | 15 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) | Product of sums; refutation (trang 15) |
| "backtracking execution" — search tree, `2^#literals` | 16 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) · [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 9 | Tree annotation garbled in the extract (trang 16) |
| "DPLL" — 1962, unit propagation, the unit-only run | 17 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) | "often much better, but worst case still exponential" (trang 17) |
| "an implementation" — `solve`, `reduceClauses` | 18 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) · `SKILL` [`handle-special-result-values`](handle-special-result-values/SKILL.md) | The `null` conventions the skills reason about (trang 18) |
| *(no text layer)* | 19 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 3 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "types and operations" — the same listing read as a type inventory | 20 | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) "required inputs" | Duplicate of trang 18 (trang 20) |
| "bool type" — `TRUE`, `FALSE`, `UNDEFINED`, `and`/`or`/`not` | 21 | topic [`04`](../knowledge_base/topics/04-bool-environment-clause-operations.md) · `SKILL` [`handle-special-result-values`](handle-special-result-values/SKILL.md) | The domain value that replaces a `null` (trang 21) |
| "environment type" — `Map<Variable,Bool>`, `put`, `get` → `UNDEFINED` | 22 | topic [`04`](../knowledge_base/topics/04-bool-environment-clause-operations.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) "example" | Encoding of absence, done right (trang 22) |
| "clause type" — eight operations, three notes | 23 | topic [`04`](../knowledge_base/topics/04-bool-environment-clause-operations.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) "example" | "no rep of TRUE"; non-deterministic observer (trang 23) |
| "designing operations" — sentinel vs. exception vs. `null` | 24 | topic [`04`](../knowledge_base/topics/04-bool-environment-clause-operations.md) · `SKILL` [`handle-special-result-values`](handle-special-result-values/SKILL.md) whole | The skill's three options and three considerations (trang 24) |
| *(no text layer)* | 25 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 4 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "choice of rep" — two `Environment` implementations | 26 | topic [`05`](../knowledge_base/topics/05-rep-choice-and-rep-independence.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) step 8 | Proof by construction that reps can swap (trang 26) |
| "achieving rep independence" — three grades of exposure | 27 | topic [`05`](../knowledge_base/topics/05-rep-choice-and-rep-independence.md) · `SKILL` [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) steps 2–3 | Language support + discipline (trang 27) |
| *(no text layer)* | 28 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 5 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "comparing literals" — `a==b` prints "not", two strategies | 29 | topic [`06`](../knowledge_base/topics/06-equality-and-factory-method.md) · `SKILL` [`apply-factory-method`](apply-factory-method/SKILL.md) steps 1–2 | `equals` vs. interning (trang 29) |
| "interning with a factory method" — `Literal`, `Pos.make`, `alloc` | 30 | topic [`06`](../knowledge_base/topics/06-equality-and-factory-method.md) · `SKILL` [`apply-factory-method`](apply-factory-method/SKILL.md) steps 3–7 | Factory Method pattern (trang 30) |
| *(no text layer)* | 31 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 6 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "allocating variables" — `Sudoku` fields, `occupies(i,j,k)` | 32 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) "example" | 729 generated variables for `dim = 3` (trang 32) |
| "creating formula" — at-most/at-least, "converts to CNF" | 33 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) | CNF conversion not shown (trang 33) |
| "interpreting the solution" — `eval(e) == Bool.TRUE` | 34 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) · `SKILL` [`handle-special-result-values`](handle-special-result-values/SKILL.md) | `UNDEFINED` filtered, not printed (trang 34) |
| "executing the solver" — `solveStandardPuzzle`, `nanoTime` | 35 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) | Four-call pipeline; ms conversion (trang 35) |
| "sample run" — 1.000 variables, 24.000 clauses, `Time:9211ms` | 36 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) · [`facts_and_data.md`](../knowledge_base/facts_and_data.md) §1 | The only measurement in the deck (trang 36) |
| "features of modern SAT solvers" — title only | 37 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) | Section divider, four words, no footer (trang 37) |
| "modern SAT solvers" — Sat4J/Chaff/Berkmin/MiniSat, four techniques, DNA article | 38 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) · [`facts_and_data.md`](../knowledge_base/facts_and_data.md) §2–3 | Learning, splitting heuristics, randomization, rep invariants (trang 38) |
| *(no text layer)* | 39 | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 row 7 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| "summary" — two principles, one pattern | 40 | topic [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) · `SKILL` [`design-immutable-adt`](design-immutable-adt/SKILL.md) constraint 1 | "deﬁne an abstract type by its operations"; "hide the representation" (trang 40) |

## 2. Coverage arithmetic

| Category | Pages | Count |
|---|---|---|
| Pages with content, mapped to at least one skill | 1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 14, 18, 20, 21, 22, 23, 24, 26, 27, 29, 30, 32, 34, 40 | 24 |
| Pages with content, mapped only to a topic (no skill step) | 11, 15, 16, 17, 33, 35, 36, 37, 38 | 9 |
| Pages with no text layer (gap register only) | 4, 13, 19, 25, 28, 31, 39 | 7 |
| **Total** | | **40** |

## 3. Skill-by-skill coverage

| Skill | Pages it draws on | Slides it is the primary consumer of |
|---|---|---|
| [`design-immutable-adt`](design-immutable-adt/SKILL.md) | 5–7, 9–10, 12, 14, 18, 20, 22–24, 26–27, 32, 40 | 5, 6, 8, 9, 12, 14, 20, 23, 32, 40 |
| [`avoid-rep-exposure`](avoid-rep-exposure/SKILL.md) | 6–7, 9–10, 22, 26–27 | 9, 10, 26, 27 |
| [`apply-factory-method`](apply-factory-method/SKILL.md) | 3, 18, 29, 30, 40 | 3, 29, 30 |
| [`handle-special-result-values`](handle-special-result-values/SKILL.md) | 18, 21–24, 34 | 21, 22, 23, 24 |

## 4. What is intentionally uncovered

| Not covered by a skill | Why | Where it lives instead |
|---|---|---|
| DPLL's algorithm and its correctness | The deck presents it as context for datatype design, not as teachable procedure; the CNF conversion is one sentence (trang 33) | topic [`03`](../knowledge_base/topics/03-dpll-and-the-types-it-needs.md), [`07`](../knowledge_base/topics/07-sudoku-case-study-and-modern-solvers.md) |
| The "zoo of types" as a taxonomy | The deck itself says producers and observers are "just examples" (trang 12) | topic [`01`](../knowledge_base/topics/01-datatypes-and-data-abstraction.md) |
| `hashCode` | Never mentioned (trang 29–30) | `[KHÔNG RÕ]` in [`apply-factory-method`](apply-factory-method/SKILL.md) "rules" |
| `Formula`, `Variable`, `Neg`, `ListMap`, `EmptyList` internals | Not in the source | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §4 |
| The seven graphical slides | No text layer | [`_analysis_notes.md`](../knowledge_base/_analysis_notes.md) §6 |
