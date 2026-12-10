---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [analysis, mâu thuẫn, trùng lặp, KHÔNG RÕ, trích xuất]
last_processed: 2026-12-10
---

# _analysis_notes — Themes, dependencies, tensions, gaps, extraction notes

Working notes behind the seven topic files. Everything below is either a statement about the *source's structure* or an explicitly labelled observation; nothing is an added fact about SAT, Java or software design.

## 1. What the lecture is actually about

The deck is a **design-methods lecture disguised as an algorithms lecture**. The SAT material (clausal form, backtracking, DPLL, unit propagation, trang 15–18) occupies five slides and is presented as a worked example of *datatype design*, not as an algorithms topic: the deck's own framing is "a SAT solver needs: booleans, literals, clauses, environments … so design datatypes before other program components" (trang 14). The real spine is the five-item plan on trang 3 — datatypes and structure, the idea of data abstraction, types and operations for DPLL, example abstract types & design challenges, designing an equals operation — plus one named pattern, Factory Method "(in Literal)" (trang 3).

Two claims carry the lecture and reappear verbatim in the summary: "deﬁne an abstract type by its operations" and "hide the representation from clients" (trang 40). Everything else is evidence for them.

## 2. Dependencies between the parts

```
trang 8  datatype production vs abstract datatype
   └── trang 9  what makes a type abstract (operations, hidden rep, language support)
        ├── trang 10  two reasons to encapsulate: rep independence, rep invariants
        │      └── trang 26–27  rep choice + how independence is achieved
        └── trang 5–7  Set<T>: structural definition rejected, interface + ListSet
trang 14  types a SAT solver needs
   └── trang 15–18  clausal form, backtracking, DPLL, implementation
        ├── trang 21  Bool (three-valued)
        ├── trang 22  Environment (should it be an ADT? yes)
        ├── trang 23  Clause operations (producers vs observers)
        │      └── trang 24  what add/reduce return at TRUE
        └── trang 29–30  comparing literals → equals vs interning → Factory Method
trang 32–36  Sudoku case study (uses everything above)
trang 37–38  what modern solvers add
trang 40  summary
```

Note the order inversion: the **implementation on trang 18 already uses the `null` convention** that trang 24 later evaluates as one of three design options (`if (r != null) reducedClauses = ...`). A reader who meets trang 18 first sees a design decision before its justification. The topic files keep the deck's order but flag the dependency (see [`topics/04-bool-environment-clause-operations.md`](topics/04-bool-environment-clause-operations.md)).

## 3. Recurring themes (with the slides that carry them)

| Theme | Slides | Note |
|---|---|---|
| Structure vs. behaviour as two definitions of a type | 5, 8, 9, 12, 40 | The single idea the deck returns to most; the summary restates it as a "principle" (trang 40) |
| Hiding the representation | 9, 10, 26, 27, 40 | Trang 27 turns the principle into a three-level scale of exposure — the most actionable slide in the deck |
| Operations as the unit of design | 6, 12, 23, 24 | Producers/observers vocabulary (trang 12) is reused to classify `Clause`'s eight operations (trang 23) |
| Immutability by construction | 7, 22, 23, 30 | `ListSet.add` returns a new set, `Environment.put` returns a new environment, `Pos.make` recycles — the deck never uses the word "immutable" of these classes, only "equality of immutable types" (trang 29) |
| Degenerate results need an explicit decision | 23, 24, 18 | TRUE-clause case; the deck's answer is `null` |
| Efficiency as a design force | 16, 17, 29, 36 | `2^#literals` motivates DPLL (trang 16–17); "will do this a lot, so must be efﬁcient" motivates interning (trang 29) |
| Pattern naming | 3, 30, 40 | Only one pattern is named: Factory Method |

## 4. Tensions, inconsistencies and gaps in the source

These are properties of the deck, recorded rather than resolved. None is repaired by invention.

1. **`Neg` vs `NegLiteral`.** Trang 18 tests `l instanceof NegLiteral`; trang 30 shows a class named `Neg` (and `Pos`, not `PosLiteral`). The deck never says they are the same class or that the second slide is older/newer. → *naming inconsistency across slides.*
2. **Two different `Formula`s.** Trang 5 introduces `F = Var(name:String) + Or(...) + And(...) + Not(...)` as a datatype production and defines `vars` over its variants. Trang 32–34 instead use an opaque `Formula` API — `Formula.TRUE`, `Formula.FALSE`, `Formula.makeVariable(...)`, `.and`, `.or`, `.not`, `.implies`, `.eval(env)`, `.solve()`. No slide shows `Formula`'s definition or the bridge between the production and the API. `[KHÔNG RÕ: quan hệ giữa datatype F (trang 5) và lớp Formula dùng ở trang 32–34 không được trình bày]`
3. **`null` carries two different meanings in the same module.** `solve` returns `null` to mean *unsatisfiable* ("if empty clause found, then unsat", trang 18) while `clause.reduce` returns `null` to mean *this clause became TRUE* (`if (r != null)`, trang 18). Trang 24 discusses `null` only for the second case and warns that "compiler doesn't ensure that null return value is checked". The collision is a real hazard the deck does not remark on.
4. **The types list is not exhaustive.** Trang 14 says a SAT solver needs "booleans, literals, clauses, environments"; the code additionally depends on `List<Clause>`, `Variable` (as `bool.Variable`, trang 18, 30) and `Formula` (trang 32) — none of which appear in that list.
5. **`Set` by operations is only sketched.** Trang 5 says a set "should be deﬁned by operations instead: {}, ∪"; the interface on trang 6 does not contain a union method by that name — it has `addAll(Set<E> s)`. Whether `addAll` *is* the union is not stated. `[KHÔNG RÕ: ánh xạ giữa ∪ (trang 5) và addAll (trang 6)]`
6. **`ListSet` is incomplete.** Trang 7 shows `add`, `remove`, `contains` and ends with `...}`; `addAll`, `choose`, `isEmpty`, `size` are never shown, and the constructor taking an existing `List<E>` (`new ListSet<E>(elements.add(e))`) is used but not declared. `[KHÔNG RÕ: constructor ListSet(List<E>) và bốn phương thức còn lại không có trong raw]`
7. **`Environment`'s constructor is missing.** `put` is written `return new Environment (bindings.put (v, b));` (trang 22) but the class shows only `private Map<Variable, Bool> bindings;` and the two methods. On trang 26 the first version has no `put` at all. `[KHÔNG RÕ: constructor của Environment không được hiển thị]`
8. **`Neg` is constructed but never declared.** `Pos.make` does `Neg n = new Neg(name); l.negation = n; n.negation = l;` (trang 30) — the `Neg` class, its constructor's visibility and its own `make` are absent. `[KHÔNG RÕ: lớp Neg không xuất hiện trong raw]`
9. **Interning is presented, never adjudicated.** Trang 29 offers two strategies (`equals` comparing values char-by-char, or interning) and trang 30 develops interning; no slide says which one the finished solver uses, nor whether `equals` is kept alongside. `[KHÔNG RÕ: lựa chọn cuối cùng giữa equals và interning không được phát biểu]`
10. **`hashCode` is absent.** Interning objects and storing them in `Map<String,Pos>` / `Map<Variable,Bool>` raises the `equals`/`hashCode` contract in Java, but the deck never mentions `hashCode`. Recorded as a gap, not filled.
11. **`Bool`'s rationale is a question.** "why did I do this?" (trang 21) has no answer sentence in the extract; the three-valued enum and its use in `Environment.get` are the only evidence.
12. **Trang 37 is a stub.** It carries the four words "features of modern SAT solvers" and no footer; trang 38 repeats a near-identical heading over the actual content. Treated as a section divider.
13. **The zoo table's vocabulary drifts.** The `set` row lists producers "insert, remove" (trang 12) while the interface calls them `add`, `remove` (trang 6). Harmless, but a reader matching table to code will notice.
14. **The deck counts 39 printed slides, not 40.** Page 1 is the OCW cover and carries no slide number; footers run "2©" on trang 3 to "39©" on trang 40 (with trang 37 unfootered). The task brief's "40 slide" therefore means 40 PDF pages.

## 5. Duplication

| Duplicate | Pages | Handling |
|---|---|---|
| The complete `solve` / `reduceClauses` listing appears twice, byte-for-byte | 18 and 20 | Topic 03 quotes it once and points to both pages; the second copy is the "types and operations" reading of the same code |
| The first `Environment` version on trang 26 repeats `get` verbatim from trang 22 | 22, 26 | Topic 04 owns `get`; topic 05 quotes only the differing part |
| `getFormula` structure (at-most/at-least loops) is described in prose and then shown in code on the same slide | 33 | Quoted once |
| The closing summary restates the plan and the data-abstraction principles | 40 vs 3, 8–9 | Topic 07 quotes trang 40 and cross-references, rather than re-explaining |
| "modern SAT solvers" appears as a heading twice | 37, 38 | Treated as one section |

## 6. `[KHÔNG RÕ]` register (complete)

| # | Trang | Marker |
|---|---|---|
| 1 | 4 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 2 | 13 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 3 | 19 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 4 | 25 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 5 | 28 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 6 | 31 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 7 | 39 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |
| 8 | 8 | `[KHÔNG RÕ: ký tự 㱨 trong "set: {}, 㱮, 㱨" không đọc được — có thể là ∈ hoặc ∩, không đủ căn cứ]` |
| 9 | 16 | `[KHÔNG RÕ: dòng chú thích trên cây tìm kiếm bị dính chữ ("set Hset H"), không khôi phục được nhãn từng cạnh]` |
| 10 | 29 | `[KHÔNG RÕ: hai clause đều in ra là {SH}; dấu phủ định (overbar) bị mất khi trích xuất nên không rõ literal nào bị phủ định trong từng clause]` |
| 11 | 21 | `[KHÔNG RÕ: slide đặt câu hỏi "why did I do this?" nhưng không có câu trả lời trong raw]` |
| 12 | 22 | `[KHÔNG RÕ: constructor của Environment (dùng trong put) không được hiển thị]` |
| 13 | 30 | `[KHÔNG RÕ: lớp Neg không xuất hiện trong raw]` |
| 14 | 30 | `[KHÔNG RÕ: cách bool.Variable được tạo từ String không được hiển thị]` |
| 15 | 7 | `[KHÔNG RÕ: constructor ListSet(List<E>) và addAll/choose/isEmpty/size không có trong raw]` |
| 16 | 5 | `[KHÔNG RÕ: quan hệ giữa ∪ (trang 5) và addAll (trang 6) không được phát biểu]` |
| 17 | 5 / 32 | `[KHÔNG RÕ: quan hệ giữa datatype F và lớp Formula không được trình bày]` |
| 18 | 29–30 | `[KHÔNG RÕ: lựa chọn cuối cùng giữa equals và interning không được phát biểu]` |
| 19 | 33 | `[KHÔNG RÕ: thuật toán chuyển sang CNF không được trình bày ("my solver converts to CNF")]` |
| 20 | 38 | `[KHÔNG RÕ: "clever representation invariants" chỉ được nêu tên, hứa giải thích sau]` |

## 7. Extraction notes (technical)

- Producer: `pypdf`, page order preserved, 1-based `## [trang N]` markers, 17.943 characters over 40 pages (`_inventory.md` §1).
- **Footer offset.** Every footered slide prints `n© Daniel Jackson 2008` while sitting on PDF page `n+1`. Citations in this KB use the PDF page; the index gives both.
- **Ligatures.** `ﬂ`, `ﬁ`, `ﬀ` appear as single glyphs: "deﬁned", "efﬁcient", "ﬂoating", "ﬁrst". The variables `ﬂ`/`fr` on trang 5 are `fl`/`fr` — the deck's shorthand for *first-left* / *first-right* of a binary formula node.
- **Mangled mathematical glyphs** (mapping used throughout this KB):

| Glyph | Reading | Evidence |
|---|---|---|
| `㱮` | set union (∪) | trang 5 `vars(Or(ﬂ, fr)) = vars(ﬂ) 㱮 vars(fr)`; trang 8 "set: {}, 㱮, 㱨" |
| `㱺` | implication (⇒) | trang 15 "Socrates㱺Mortal", "Socrates㱺Human" |
| `㱸` | conjunction (∧) | trang 15 "Socrates㱺Human 㱸 Human㱺Mortal" |
| `㱨` | **unknown** | trang 8 only; no context disambiguates ∈ from ∩ |
| `�` | bullet | every agenda-style list, e.g. trang 3 |
| `‣` | bullet | trang 38 |

- **Code shape.** Listings are abridged: methods end in `...}`, braces are unbalanced (the `� }` / `� � � � }` fragments that open trang 7, 21, 22, 24, 26, 32, 33, 34 and 35 are braces pulled out of order), and indentation is partly lost. The topic files re-indent for readability but do not add, delete or reorder tokens. No listing here is compilable.
- **Page 37** yields four words and no footer — consistent with a section-divider slide rather than a failed extraction (unlike the seven truly empty pages).
- **Seven pages have zero characters**: 4, 13, 19, 25, 28, 31, 39. Their position in the flow (each sits between two substantive slides) suggests graphical slides whose text was rasterised; per the brief they are marked, never guessed.

## 8. Capabilities derivable from this lecture

| Capability | Grounding | Skill |
|---|---|---|
| Design an immutable abstract type for a problem domain, operations first, representation private | trang 6–7, 22, 23, 27 | [`../skill_set/design-immutable-adt/SKILL.md`](../skill_set/design-immutable-adt/SKILL.md) |
| Audit and remove rep exposure; keep a type changeable without touching clients | trang 9, 10, 26, 27 | [`../skill_set/avoid-rep-exposure/SKILL.md`](../skill_set/avoid-rep-exposure/SKILL.md) |
| Choose and implement an equality strategy for a value type, including interning via Factory Method | trang 29, 30 | [`../skill_set/apply-factory-method/SKILL.md`](../skill_set/apply-factory-method/SKILL.md) |
| Decide what a producer returns when its result is degenerate (TRUE / absent / failure) | trang 23, 24, 18 | [`../skill_set/handle-special-result-values/SKILL.md`](../skill_set/handle-special-result-values/SKILL.md) |

Not convertible into a skill from this source alone: DPLL itself (trang 15–18 gives the algorithm and code but frames it as context, and the mechanics of CNF conversion are missing), Sudoku encoding (trang 32–33 depends on an unseen `Formula`), and performance work (trang 38 names four techniques without detail).
