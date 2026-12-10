---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [skill, thuật ngữ, glossary, SAT terminology, kiểm tra thuật ngữ]
last_processed: 2026-12-10
---

# Skill: use-sat-terminology-correctly

**Skill contract — the eleven headings below are mandatory and fixed.** All skills in this set use the same eleven: 1 Purpose, 2 When to use, 3 Inputs, 4 Outputs, 5 Procedure, 6 Decision rules, 7 Worked example, 8 Response template, 9 Quality criteria, 10 Source links, 11 Change log.

## 1. Mục đích (Purpose)

Use the Handbook's own vocabulary instead of generic SAT slang when writing about this source. The skill forces three checks before a term is used: (a) is it one of the eleven glossary entries, and if so what is its exact wording; (b) if it is not in the glossary, which section defines it in the running text; (c) does the term mean what the source means by it — most importantly *satisfaction* versus *truth*, *structure* versus *model*, and *validity* versus *satisfiability*.

## 2. Khi nào dùng (When to use)

- Writing any note, answer, slide or comparison that quotes or paraphrases Chapter 1 or Chapter 2.
- A draft uses a term the source does not use (e.g. "CDCL", "unit propagation" as if defined, "SAT solver" as a class) and you must decide whether to keep it, define it, or attribute it elsewhere.
- A glossary entry is being quoted and must be exact — the glossary is verbatim source material (trang 59–61).
- You are unsure whether the Handbook's "model" is the same as a satisfying assignment (it is not: "a model of a theory T consists of a structure in which all sentences of T are true", trang 60).

## 3. Đầu vào (Inputs)

1. The term or phrase to check, plus the sentence where it will appear.
2. [glossary.md](../../knowledge_base/glossary.md) — all 11 entries verbatim, with the reverse index.
3. [topics/01-concept-and-logic-roots.md](../../knowledge_base/topics/01-concept-and-logic-roots.md) — §1.1–1.13, where the semantic vocabulary is built.
4. [facts_and_data.md](../../knowledge_base/facts_and_data.md) — for terms that carry numbers (threshold, width, autarky).
5. The raw extract, signposted as `raw/pdf/handbook_of_satisfiability_excerpt.md` (markers `## [trang 59]`–`## [trang 61]` for Chapter 2).

## 4. Đầu ra (Outputs)

A **term card** per term: term, class (glossary / defined-in-text / not-in-source), exact quotation or page-anchored paraphrase, the trap to avoid, and the corrected sentence.

## 5. Quy trình (Procedure)

1. **Look up the glossary first.** Search [glossary.md](../../knowledge_base/glossary.md) for the headword. There are exactly 11 entries: algebraic structure, Boolean algebra, epistemic modifier, formal language, homomorphism, interpretation, modal modifier, model, prenex form, structure, theory (trang 59–61).
2. **If found, copy the definition, do not paraphrase it** when the output will be quoted as the Handbook's position. Keep the source's spelling, e.g. "absorbtion" (trang 59), and keep the headword's internal page reference, e.g. "structure: (8,60)" (trang 61).
3. **If not found, locate the section that introduces the term** using the reverse index at the end of [glossary.md](../../knowledge_base/glossary.md) and the section map in [index.md](../../knowledge_base/index.md). Cite the page where the term is used with its definition, e.g. clause width on trang 27, autarky on trang 33, threshold on trang 43.
4. **If the term is not in the source at all**, mark it. Write `[KHÔNG RÕ: thuật ngữ này không xuất hiện trong bản trích]` and either drop it or attribute it to a source outside the excerpt.
5. **Apply the three distinction checks** in §6 before releasing the sentence.
6. **Re-read the sentence aloud** with the source's own phrasing substituted; if the meaning changes, the draft used the term loosely.

## 6. Quy tắc quyết định (Decision rules)

| Situation | Rule |
|---|---|
| Term is a glossary headword | Quote verbatim; keep the headword's internal page reference; cite trang 59–61 |
| Term appears in Chapter 1 but not in the glossary | Define it from its first substantive use in the text; cite that page; never cite Chapter 2 for it |
| Term is modern jargon absent from the excerpt ("CDCL", "DRAT", "cube-and-conquer") | Do not attribute it to the Handbook; mark it or attribute externally |
| "Satisfied" vs "true" | Tarski coined *satisfaction* for "truth relative to an interpretation of variables" (trang 20); the common practice is to say "satisfied in a structure" for what Tarski called "true in a structure" (trang 21) |
| "Model" vs "assignment" | A model is a structure in which all sentences of a theory are true (trang 60); a satisfying assignment is a *witness* inside such a structure. Do not equate them when quoting the glossary |
| "Valid" vs "satisfiable" | `p1,...,pn |= q` iff `{p1,...,pn, ¬q}` is unsatisfiable (trang 8); never write "valid" for "satisfiable" |
| "Complete" | Two senses collide: an axiom system is complete when ⊢ coincides with |= (trang 9); a logic is incomplete in Gödel's sense (trang 17–18). Say which |
| "Structure" | Use the glossary's two notations `⟨D,R⟩` and `⟨D,{P^A},{f^A},{c^A}⟩` (trang 61); the second is the one Chapter 1 says Section 1.6 uses (trang 8) |

## 7. Ví dụ (Worked example)

Draft sentence: *"A formula is satisfiable if some model makes it true, which is the same as having a satisfying assignment."*

Term check: "satisfiable" — not a glossary headword (trang 59–61); defined on trang 8. "Model" — glossary headword (trang 60). "Satisfying assignment" — not defined in the excerpt.

Rewrite: *"A set of formulas `{p1,...,pn}` is satisfiable if and only if there is some structure `A` such that `A |= p1` and … and `A |= pn` (trang 8). The glossary defines a model as 'a structure in which all sentences of a theory are true' (trang 60), so 'model' here names the structure, not the assignment."*

Result: two page-anchored claims, one verbatim quotation, and the trap named instead of repeated.

## 8. Mẫu câu trả lời (Response template)

```
Term: <term>
Class: glossary (trang 59–61) | defined in text (trang N) | absent from excerpt
Source wording: "<verbatim quotation>" (trang N)
Trap: <the nearby term it is confused with> (trang N)
Corrected sentence: <one or two sentences, each with (trang N)>
Follow-up: <related term to check next, with its anchor>
```

## 9. Tiêu chí chất lượng (Quality criteria)

- Every quoted definition matches [glossary.md](../../knowledge_base/glossary.md) character for character apart from ligature normalisation.
- Every claim carries `(trang N)` with N between 7 and 61 for this skill's scope.
- No term is sourced to Chapter 2 unless it is one of the eleven headwords.
- No modern acronym is attributed to the Handbook.
- The three distinction checks (satisfaction/truth, model/assignment, valid/satisfiable) are explicitly addressed when relevant.
- Vietnamese glosses are optional; the quoted source wording is not.

## 10. Liên kết nguồn (Source links)

- [glossary.md](../../knowledge_base/glossary.md) — 11 verbatim entries plus reverse index and the list of terms with no entry.
- [topics/01-concept-and-logic-roots.md](../../knowledge_base/topics/01-concept-and-logic-roots.md) — §§1.1–1.13.
- [topics/07-glossary-and-bibliography.md](../../knowledge_base/topics/07-glossary-and-bibliography.md) — how Chapter 2 is constructed.
- [index.md](../../knowledge_base/index.md) — section-to-topic map.
- Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md` (Chapter 2 = markers `## [trang 59]`–`## [trang 61]`).

## 11. Nhật ký thay đổi (Change log)

| Date | Change |
|---|---|
| 2026-12-10 | Created; 11-heading contract fixed; glossary of 11 entries wired in |
