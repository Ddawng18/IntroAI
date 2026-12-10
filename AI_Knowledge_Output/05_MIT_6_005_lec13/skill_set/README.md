---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [skill set, quy trình, data abstraction, SAT solver]
last_processed: 2026-12-10
---

# skill_set — README

Four procedures extracted from MIT 6.005 (Fall 2008), Lecture 13, "designing a SAT solver, part 3" (Daniel Jackson). Each skill is a decision procedure, not a summary: it tells you what to do, in what order, with the page it comes from. Content language is English; headings are bilingual.

## 1. The skills

| Skill | What it does | Grounding |
|---|---|---|
| [`design-immutable-adt/`](design-immutable-adt/SKILL.md) | Designs an immutable abstract type operations-first: operations listed before fields, private representation, producers returning new values, observers exposing no structure | trang 5–7, 14, 18, 22–24, 26–27, 29–30, 40 |
| [`avoid-rep-exposure/`](avoid-rep-exposure/SKILL.md) | Audits and repairs representation exposure so the representation can be swapped behind the interface | trang 6–7, 9–10, 22, 26–27 |
| [`apply-factory-method/`](apply-factory-method/SKILL.md) | Chooses between value-`equals` and interning, then implements interning with a static factory, a private constructor and an intern table (Factory Method) | trang 3, 18, 29, 30, 40 |
| [`handle-special-result-values/`](handle-special-result-values/SKILL.md) | Forces a documented decision when a producer's result cannot be represented (TRUE clause, missing key, unsatisfiable search): sentinel vs. exception vs. `null` | trang 18, 21–24 |

## 2. When to use which

| Situation | Skill |
|---|---|
| "I need a new domain type (clause, literal, environment, formula)." | `design-immutable-adt` |
| "Clients break whenever I change the internals." / "Is this getter a leak?" | `avoid-rep-exposure` |
| "Equality is slow / `==` says two equal literals differ." / "I want one object per value." | `apply-factory-method` |
| "What do I return when the answer is TRUE / absent / unsat?" | `handle-special-result-values` |

## 3. Decision tree

```
Is a type being designed or changed?
├── No → this skill set does not apply; use the KB topics instead.
└── Yes
    ├── Does the type already exist and the problem is clients depending on its internals?
    │     └── Yes → avoid-rep-exposure
    │           └── After the audit: does the type need value equality in a hot loop?
    │                 └── Yes → apply-factory-method
    ├── No (new type, or a rewrite)
    │     ├── 1. design-immutable-adt
    │     │     ├── Step 3 raises a degenerate result?  → handle-special-result-values
    │     │     ├── Step 8 raises equality?             → apply-factory-method
    │     │     └── Step 9 audit                        → avoid-rep-exposure
    │     └── If the type's values will be compared or interned:
    │           └── apply-factory-method
    └── Is the only question "what does this producer return at the edge?"
          └── Yes → handle-special-result-values
```

Ordering rule: `design-immutable-adt` is the entry point (the lecture designs operations before implementation, trang 5–6, 23); `handle-special-result-values` and `apply-factory-method` are called from its steps 3 and 8; `avoid-rep-exposure` is the final gate (trang 27).

## 4. How the four fit the lecture's own narrative

1. trang 5–10 — types by structure vs. by operations, and why to encapsulate → `design-immutable-adt` step 1, `avoid-rep-exposure` whole.
2. trang 14–18, 20 — the types a SAT solver needs, and the code that demands them → the *inputs* of `design-immutable-adt`.
3. trang 21–24 — `Bool`, `Environment`, `Clause` designed, including the TRUE-result decision → `handle-special-result-values`.
4. trang 26–27 — two representations of `Environment`, and the exposure ladder → `avoid-rep-exposure`.
5. trang 29–30 — literal equality, interning, Factory Method → `apply-factory-method`.
6. trang 32–40 — the Sudoku case study and the closing principles → examples in all four skills, plus the summary that names the pattern (trang 40).

## 5. Using the KB from a skill

Every skill links back with relative paths of the form `../../knowledge_base/...` (from `skill_set/<skill-name>/`). Start here:

- [`../knowledge_base/index.md`](../knowledge_base/index.md) — topic table and slide-by-slide map.
- [`../knowledge_base/glossary.md`](../knowledge_base/glossary.md) — the vocabulary each skill assumes (producer, observer, rep invariant, non-deterministic observer).
- [`../knowledge_base/_analysis_notes.md`](../knowledge_base/_analysis_notes.md) — the `[KHÔNG RÕ]` register; read before treating any skill step as fully specified by the source.

## 6. Coverage and gaps

[`_skill_coverage.md`](_skill_coverage.md) maps every slide with content to a skill or a topic. Two things this skill set deliberately does **not** do:

- **It does not teach DPLL.** The algorithm (trang 15–18) is context; a skill built from it would exceed what the deck explains (no CNF conversion, trang 33).
- **It does not specify `hashCode`.** The lecture discusses `equals` and interning only (trang 29–30). `[KHÔNG RÕ: hashCode không được đề cập trong nguồn]` — skills say so rather than inventing a contract.

## 7. Conventions

- `(trang N)` = PDF page of the source extract, matching the `## [trang N]` markers in [`../knowledge_base/raw/pdf/mit_6_005_f08_lec13.md`](../knowledge_base/raw/pdf/mit_6_005_f08_lec13.md). The printed slide number is the PDF page minus one.
- Code in the skills is the deck's own code, reproduced with re-indentation only, except where an example is explicitly labelled as a constructed counter-example.
- Gaps in the source are marked `[KHÔNG RÕ: reason]`, never filled by invention.
