---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [khái niệm thoả mãn, nguồn gốc logic, Aristotle, syllogistic, Frege, Gödel, Tarski, Herbrand, Henkin]
last_processed: 2026-12-10
---

# Topic 01 — The Concept of Satisfiability and Its Logic Roots (Khái niệm thoả mãn và nguồn gốc logic)

## Bản đồ tiết mục (Section map)

| § | Title in source | Pages |
|---|---|---|
| 1.1 | Preface: the concept of satisfiability | 7–10 |
| 1.2 | The ancients | 10–12 |
| 1.3 | The medieval period | 12–13 |
| 1.4 | The renaissance | 13–14 |
| 1.5 | The first logic machine | 14 |
| 1.6 | Boolean algebra | 14–16 |
| 1.7 | Frege, logicism, and quantification logic | 16–17 |
| 1.8 | Russell and Whitehead | 17 |
| 1.9 | Gödel's incompleteness theorem | 17–18 |
| 1.10 | Effective process and recursive functions | 18–19 |
| 1.11 | Herbrand's theorem | 19 |
| 1.12 | Model theory and Satisfiability | 19–21 |
| 1.13 | Completeness of first-order logic | 21 |

## Tóm tắt

Satisfiability is defined as the **semantic version of consistency**: `{p1,...,pn}` is satisfiable iff there is a structure `A` with `A |= p1` … `A |= pn` (trang 8). Validity and consistency are interdefinable through negation, because the argument from `p1,...,pn` to `q` is valid iff `{p1,...,pn, ¬q}` is inconsistent (trang 7). Relative to a complete axiom system — one where ⊢ coincides with |= and consistency with satisfiability (trang 9) — satisfiability can define, and be defined by, validity, derivability, consistency, necessity, possibility, logical truth, tautology and theorem-hood (trang 9).

The sections reviewed here trace the enrichment of logical languages from Aristotle's subject-predicate syntax to languages describing complex structures and computer programs (trang 10). The load-bearing dating claim: the syntax/semantics distinction "took over 2000 years before this was clearly enunciated by Tarski in the 1930s", so the formal notion of satisfiability was absent until then, though "informally understood since Aristotle" (trang 9–10).

## Nội dung chi tiết

**Syntax versus semantics (trang 7–9).** The syntactic route gives proof theory: `p1,...,pn ⊢ q` iff a proof of `q` exists in the axiom system, and `{p1,...,pn}` is consistent iff no contradiction is derivable from it (trang 8). The semantic route gives model theory: a structure is `⟨D,R⟩`, a non-empty domain plus an interpretation of constants, predicates and functors (trang 8), and `p1,...,pn |= q` iff every structure satisfying all premises satisfies `q` (trang 8). Necessity and possibility reduce to logical truth and satisfiability once a possible world is identified with a structure (trang 9).

**Ancients (trang 10–12).** Aristotle (384-322 B.C.) founded logic in the *Organon* with syllogistic, subject-predicate syntax (trang 10). The four categorical propositions — A (universal affirmative), E (universal negative), I (particular affirmative), O (particular negative) — get truth conditions (trang 10–11) and set-theoretic counterparts (trang 11); the logic is two-valued, though Aristotle doubted bivalence for future contingents such as "there will be a sea battle tomorrow", while classical logic kept *tertium non datur* (trang 11). The chapter calls this "the first theory of satisfiability" (trang 11) and illustrates it by refuting `(some M is A ∧ some C is A) → every M is C` with man/animal/cow, so `{some M is A, some C is A, ¬(every M is C)}` is satisfiable (trang 11). Valid conditionals reduce to schemata A1, A2 by rules R1–R4 (trang 12). The Stoics (c. 300s-200s BC) built a sentential logic on `→, ∧, ¬, ∨` and established modus ponens, modus tollens, disjunctive and hypothetical syllogism (trang 12).

**Medieval and renaissance (trang 12–14).** Medieval logicians had modal/epistemic operators and relative clauses, and described predicate interpretations with set-like "group" or "collection" (trang 12–13); decision by an effective process was already a goal (trang 13). Ramon Lull (1232-1315) built the first diagram-and-wheel logic, akin to Venn circles, and influenced Leibniz (trang 13). Leibniz used concept inclusion `≼` and real addition `⊕` (idempotent, commutative, associative) with `t ≼ t′` iff `t ⊕ t′ = t′`, plus dual intensional/extensional readings (trang 13); he came within "250 years" of complete axiom systems with decision procedures, invented binary arithmetic and built a Stepped Reckoner — yet "the notion of satisfiability still had not been enunciated" (trang 14). The first machine to solve formal-logic problems was Charles Stanhope, 3rd Earl Stanhope's (1753-1816), per Gardner (118); it handled numerical syllogisms such as 8 of 10 pigeons in holes (trang 14).

**Boolean algebra (trang 14–16).** George Boole (1815-1864) introduced `⟨B, ∨, ∧, ¬, 0, 1⟩` with the displayed axioms (trang 14); a footnote credits Jevons with the name and the inclusive *or* (trang 14). Boole encoded the four categorical propositions as equations and pursued a theory of inference, not axiom systems (trang 15). Jevons (1835-1882) added the 1860s "method of indirect inference" (*reductio* over triples of "class explanations") and a "logic piano" solving five-term problems (1870) (trang 15). Venn's (1834-1923) 1880 diagrams brought clarity (trang 15–16), and Boole–Jevons–Venn "rang down the curtain on Aristotelian syllogisms, ending a reign of over 2000 years" (trang 16).

**Frege to Gödel (trang 16–18).** Frege (1848-1925) pursued *logicism*; his *Begriffsschrift* invented modern sentential and quantificational syntax, and *Grundgesetze der Arithmetik* (1890) rested on five basic laws (trang 16–17). Russell (1882-1970) derived his paradox in that system (trang 17); *Principia Mathematica* (1910-13) added n-place predicates for relations (trang 17). Gödel's 1931 theorem showed any system able to formulate arithmetic is incomplete, so logicism is false (trang 17–18); Hilbert and Bernays then christened "first-order" and "higher-order" logic (trang 18). Gödel's primitive recursive functions, Church (62) and Turing (279) in 1936, Kleene's 1943 equivalence proof (179), and alternatives by Post (1897-1954) and Markov (1903-1979) gave the indirect definition of effective process (trang 18–19).

**Herbrand, Tarski, Henkin (trang 19–21).** Herbrand's theorem: `p` is satisfiable iff satisfied in its Herbrand model, whose domain is the terms generated from `p`; satisfiability reduces to truth-table testing of a possibly infinite set of sentential instantiations, giving a decision function that answers 1 for unsatisfiable `p` and may be undefined otherwise (trang 19). Stone's 1936 representation theorem interpreted classical sentential logic in Boolean algebras via a "filter"; Łukasiewicz (1878-1956) led many-valued logic (trang 20). Tarski (1902-1983) coined *satisfaction* for truth relative to a variable assignment, defining `A |=s p` inductively and then `A |= p` iff for all `s`, `A |=s p` (trang 20–21). Henkin (1921-2006) proved completeness by extending a consistent set to a "maximally consistent saturated set" satisfied in a syntactic structure (147) (1949) — a prototype of syntactic proxies for models alongside Herbrand models (trang 21).

## Mốc thời gian & số liệu

| Year | Event | Page |
|---|---|---|
| 1232-1315 | Ramon Lull | 13 |
| 17th c. | Leibniz: `≼`, `⊕`, Stepped Reckoner | 13–14 |
| 1753-1816 | Charles Stanhope: first logic machine | 14 |
| 1815-1864 | George Boole | 14 |
| 1870 | Jevons' "logic piano" (Jevons 1835-1882) | 15 |
| 1880 | Venn's diagrams (Venn 1834-1923) | 15 |
| 1890 | Frege, *Grundgesetze* (Frege 1848-1925) | 16–17 |
| 1910-13 | Russell–Whitehead, *Principia Mathematica* | 17 |
| 1931 | Gödel's incompleteness theorem | 17–18 |
| 1936 | Church (62), Turing (279); Stone | 18–20 |
| 1943 | Kleene (179) | 19 |
| 1930s | Tarski's precise notion of satisfiability | 9, 20 |
| 1949 | Henkin (147) | 21 |

## Ngoại lệ & cảnh báo

- `|=` is used both for logical truth and for "theorem of the system" (trang 9); read the context `[KHÔNG RÕ: ký hiệu in gốc ở tr.9 có thể là ⊢]`.
- OCR: `⁄=` stands for `≠`, `¯P` for the complement of `P` (trang 11); `G¨odel`, `B¨uning` are umlaut splits.
- Tarski's dating is the chapter's own "1930s" (trang 9); the cited items are dated 1944/1954/1956 (Bibliography tr.77).
- Pages 2, 4, 5, 6 have no text layer, so volume front matter is unknown `[KHÔNG RÕ: tr.2, 4, 5, 6]`.
- This is an 80-page excerpt: it supports no claim about Handbook chapters other than 1, 2 and the Bibliography (trang 3).

## Nguồn gốc

Chapter 1, "A History of Satisfiability", John Franco and John Martin, §1.1–1.13, pages 7–21; contributors named on trang 7. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 7]`–`## [trang 21]`.

## Chủ đề liên quan

- [Glossary of Handbook terms](../glossary.md) — *structure*, *interpretation*, *model*, *theory*, *formal language*.
- [Topic 02 — History by period](02-history-by-period.md); [Topic 07 — Glossary and bibliography](07-glossary-and-bibliography.md).
- [Facts and data](../facts_and_data.md).
