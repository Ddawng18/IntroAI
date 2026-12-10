---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [datatype production, abstract datatype, encapsulation, rep independence, rep invariant, classic types]
last_processed: 2026-12-10
---

# 01 — Datatypes by structure, abstract datatypes by behaviour

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 3 | "plan for today": the five topics and the one pattern, including "datatypes and structure" and "the idea of data abstraction" |
| 8 | "a new viewpoint": datatype productions vs. abstract datatypes; extending the type repertoire with integers, arrays, strings, sets |
| 9 | "what makes an abstract type?": defined by operations; representation hidden or encapsulated; language support for data abstraction |
| 10 | "encapsulation": the two reasons — rep independence and rep invariants — with examples |
| 11 | "classic types": domain-specific vs. widely applicable, polymorphic, `java.util`, "Java collection framework" |
| 12 | "a zoo of types": list / queue / stack / map / set / bag with producers, observers and common reps |
| 13 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |

## Tóm tắt

The lecture opens its design argument with a contrast. A datatype can be pinned down by its **structure** — a "datatype production" such as `F = Var(...) + Or(...) + And(...) + Not(...)` — or by its **behaviour**, as an "abstract datatype" defined by the operations a client may perform on it (trang 5, 8). The second view is what makes a type *abstract*: its representation is hidden or "encapsulated", so the client sees a set as "something you can test membership in, union, etc", not as a list, tree or array (trang 9). The deck then gives exactly two reasons to encapsulate — **rep independence** and **rep invariants** (trang 10) — notes Java's language support (trang 9), and closes with a comparison table of six "classic" types (trang 11–12). Every later slide reuses this vocabulary.

## Nội dung chi tiết

### Two definitions of "datatype" (trang 8)

- **datatype productions** — "datatypes defined by their structure or representation";
- **abstract datatypes** — "datatypes defined by their operations or behavior".

The lecture calls this "a new viewpoint" (trang 8), which is accurate: the earlier part of the course builds formulas structurally (trang 5), and this slide reframes the same artefacts as things a client *does* something with. It is not a rejection of structure — a production is still how you write the data down — but a claim about **what the client is allowed to depend on**.

### Extending the type repertoire (trang 8)

The motivation is that programmers already think of basic types behaviourally, so the habit extends to user-defined ones. The slide's examples:

- "integers: `+, *, <, =`"
- "array: `get(a,i), store(a,i,e)`"
- "string: `concat(s,t), charAt(s,i)`"
- "set: `{}`, `㱮`, `㱨`" — where `㱮` is the union symbol and `㱨` is unreadable in the extract (see Ngoại lệ).

Every line has the same shape: a type name followed by the operations that *are* its definition. None refers to memory layout.

### What makes an abstract type (trang 9)

Three conditions: **"deﬁned by operations"** — "an integer is something you can add, multiply, etc", "a set is something you can test membership in, union, etc"; **"representation is hidden or 'encapsulated'"** — "client can't see how the type is represented in memory"; **"language support for data abstraction"** — "packaging operations with representations" and "hiding representation from clients".

The slide tests the second condition with two deliberately unanswerable client questions: "is integer twos-complement? big or little endian?" and "is set a list? a binary tree? an array?" (trang 9). If the client cannot answer, the representation is genuinely hidden — and the client cannot have *depended* on the answer.

### Two reasons to encapsulate (trang 10)

- **rep independence** — "if client can't see choice of rep, implementor can change it". Examples: "integers: your program can run on a different platform"; "sets: programmer can switch rep from list to array".
- **rep invariants** — "not all values of the rep make legal abstract values"; "prevent client from accessing rep so code of ADT can preserve invariants". Example: "sets: make sure element does not appear twice".

The two reasons differ in kind. Rep independence is about *future change*: the implementation can be swapped. Rep invariants are about *present correctness*: some bit patterns would denote nothing, and only the ADT's own code can keep them out. `ListSet` shows the invariant being enforced (`if (elements.contains (e)) return this;` — no duplicates ever enter, trang 7).

### Classic types (trang 11)

The deck separates "domain speciﬁc and generic types": "some types are speciﬁc to a domain (clause, literal)"; "some have wide application (list, set)". Widely applicable types "are usually polymorphic" and "these are the 'classic ADTs'"; in Java they are "found in the standard package `java.util`", "often called 'Java collection framework'" — the bridge from the lecture's bespoke `Set<E>` (trang 6) to the library the student already uses.

### A zoo of types (trang 12)

A six-row table, reproduced in [`../facts_and_data.md`](../facts_and_data.md), classifies each type by overview, producers, observers and common reps. Two notes are attached: "producers and observers: just examples" and "common reps: some (eg, hash table, bitvector) just for mutable versions". The second matters here: a bitvector-backed set is a representation you would only pick if the set were mutable.

The plan on trang 3 lists "datatypes and structure" and "the idea of data abstraction" first, ahead of "types and operations for DPLL", so this vocabulary is a prerequisite: `Clause`'s eight operations (trang 23) and `Environment`'s two representations (trang 26) are argued in exactly these terms.

## Ví dụ / số liệu

- Four behavioural type descriptions: integers / array / string / set (trang 8).
- Six types in the zoo table, each with 2–5 common reps (trang 12).
- Two reasons for encapsulation, each with two examples (trang 10).
- Three conditions for "abstract type" (trang 9).
- The running structural example: `F = Var(name:String) + Or(left:F,right:F) + And(left:F,right:F) + Not(formula:F)` (trang 5).

## Ngoại lệ & cảnh báo

- **"Abstract" does not mean "immutable"** anywhere on these slides; the lecture's own types happen to return new objects (trang 7, 22), but the definition is about hidden representation and operations (trang 9).
- **"Producers and observers: just examples"** (trang 12) — a teaching aid, not a taxonomy; `Clause.add` and `Clause.reduce` are both called producers although one adds a disjunct and one substitutes a truth value (trang 23).
- **Some common reps are mutable-only** — hash table and bitvector (trang 12) — so the table is not a menu for the functional types this lecture builds.
- **`rep invariant` is never formally defined**, and the only example is "sets: make sure element does not appear twice" (trang 10); "clever representation invariants" is deferred to a later lecture (trang 38).
- **`㱨` on trang 8 is unreadable.** `[KHÔNG RÕ: ký tự 㱨 trong "set: {}, 㱮, 㱨" không đọc được — có thể là ∈ hoặc ∩, không đủ căn cứ]`
- **Trang 13 has no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`; its content is unknown.

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 3, 5, 8, 9, 10, 11, 12, 13, 38. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. Extraction by `pypdf`; glyph readings and the blank-page register are documented in [`../_analysis_notes.md`](../_analysis_notes.md) §6–7.

## Chủ đề liên quan

- [`02-set-as-abstract-type.md`](02-set-as-abstract-type.md) — the same argument carried out on `Set<T>`: structural definition rejected in favour of an interface.
- [`05-rep-choice-and-rep-independence.md`](05-rep-choice-and-rep-independence.md) — trang 10's first reason turned into a three-level exposure scale.
- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — the vocabulary applied to `Bool`, `Environment`, `Clause`.
- [`06-equality-and-factory-method.md`](06-equality-and-factory-method.md) — "equality of immutable types" picks up the immutability thread (trang 29).
