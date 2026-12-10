---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [glossary, thuật ngữ Handbook, định nghĩa nguyên văn, Chapter 2, index thuật ngữ]
last_processed: 2026-12-10
---

# Glossary — Chapter 2, verbatim (Thuật ngữ nguyên văn)

This file reproduces **all eleven entries** of the Handbook's Chapter 2 (trang 59–61). Each headword is given exactly as printed, including its internal page reference in parentheses, followed by the definition as a block quote. A Vietnamese-language gloss is added after each entry; the gloss is commentary and is not part of the source.

**Transcription policy.** Ligatures (`ﬁ`, `ﬂ`) are normalised to `fi`/`fl`; end-of-line hyphenation is joined; mathematical symbols are kept as printed (`∈`, `⊆`, `⟨⟩`, `∨`, `∧`, `¬`, `→`). Nothing else is changed. Where the printed line breaks split a formula, the formula is reflowed on one line and the original line breaks are not marked `[KHÔNG RÕ: ...]` because no text is lost.

## 1. algebraic structure (trang 59; the entry's own reference: page 8)

> A set of underlying elements and operations on them obeying defining axioms. See structure below for details and Boolean algebra below for the definition of Boolean algebra as a structure.

*Gloss:* a domain plus operations satisfying axioms; the entry deliberately defers to *structure* and *Boolean algebra* rather than defining the notion twice (trang 59).

## 2. Boolean algebra (trang 59; internal reference: page 14)

> An algebraic structure whose constant set is {0, 1}, whose operations ∨, ∧, ¬ obey axioms of distributivity, commutativity, associativity, absorbtion, and where x∨¬x = 1, x ∧ ¬x = 0, 1 ∧ x = x, and 0 ∨ x = x.

*Gloss:* six identities over `{0,1}`; "absorbtion" is spelled as in the source. Chapter 1 prints the same axioms in Section 1.6 and notes that the structures called Boolean algebras "were not defined by Boole but by Jevons" (trang 14).

## 3. epistemic modifier (trang 59; internal reference: page 12)

> A grammatical element which is neither an argument nor a predicate, but which modifies another element or phrase (e.g. a predicate) to indicate degree of truth. For example, A knows B, A believes B

*Gloss:* one of the two grammatical categories the glossary adds for Section 1.3's rich medieval syntax (trang 12). The source gives no terminal full stop after the examples.

## 4. formal language (trang 59; internal references: pages 14 and 18)

> An unordered pair {A, F} where F is a set of finite-length sequences of elements taken from a set A of symbols. A first-order logic language L has the following sets of non-logical symbols in A:
>
> 1. C, the set of constant symbols of L.
> 2. P, the set of predicate symbols of L. For each P ∈ P, α(P) denotes the arity of P. The symbols in P are also called relation symbols of L.
> 3. F, the set of function symbols of L. For each f ∈ F, α(f) denotes the arity of f. The symbols in F are also called operation symbols of L.
> 4. {∀,∃}, the universal and existential quantifier symbols of L.

*Gloss:* the formal-language definition is the only glossary entry that also enumerates the quantifier symbols; it is what Section 1.13 refers to when it speaks of "the language of Principia" (trang 19–21).

## 5. homomorphism (trang 60; internal reference: page 60)

> As used here, given structures A and B for a common language L, the mapping h : A → B is a homomorphism if
>
> 1. For each constant c ∈ C, h(cA) = cB.
> 2. For each predicate symbol P ∈ P, if α(P) = n, then P B = {h(a1), ..., h(an)|a1, ..., an ∈ P A}.
> 3. For each function symbol f ∈ F, if α(f) = n, then for any a1, ..., an ∈ A, h(f A(a1, ..., an)) = f B(h(a1), ..., h(an)).
>
> Thus, a homomorphism h between the Boolean algebras A and B is a function such that for all a, b ∈ A:
>
> h(a ∨ b) = h(a) ∨ h(b)
> h(a ∧ b) = h(a) ∧ h(b)
> h(0) = 0
> h(1) = 1

*Gloss:* the entry is self-referential — it cites page 60, the page it is printed on. Superscripts printed as `cA`, `P A`, `f A` are the interpretation superscripts of the source, not exponents.

## 6. interpretation (trang 60; internal reference: page 8)

> A homomorphism h : A → B from the syntax of a formal language viewed as an algebraic structure to semantic values in some other structure. The structure B is said to be a model. In first-order logic the underlying set of A includes symbols D representing values that may be assigned to variables. The interpretation supplies mappings for each of the function and predicate symbols of A to arity consistent functions of domain D for the former and domain {0, 1} for the latter.

*Gloss:* interpretation is defined *as* a homomorphism, which makes the glossary's semantic vocabulary interlocking rather than a list of primitives (trang 60).

## 7. modal modifier (trang 59; internal reference: page 12)

> A grammatical element which is neither an argument nor a predicate, but which modifies another element or phrase (e.g. a predicate) to indicate the attitude of the speaker with respect to the truth-value of the proposition expressed. Examples are must, should, maybe, possibly, can.

*Gloss:* the epistemic/modal pair is the only place where the glossary touches linguistics; both are used by Section 1.3's description of medieval syntax (trang 12).

## 8. model (trang 60; internal reference: page 8)

> A model of a theory T consists of a structure in which all sentences of T are true.

*Gloss:* the shortest entry in the glossary; combined with *structure* and *theory* it gives the classical model-theoretic triad (trang 60–61).

## 9. prenex form (trang 60; internal references: pages 24 and 55)

> A formula of the form Q1x1 . . . Qnxnφ, where Qi ∈ {∃, ∀}, x1, . . . , xn are variables, and φ is a propositional formula called the matrix.

*Gloss:* the only entry serving the quantified-Boolean-formula section; Section 1.27 uses exactly this vocabulary, adding QCNF and Q3-CNF for CNF and 3-CNF matrices (trang 55).

## 10. structure (trang 61; internal references: pages 8 and 60)

> For the purposes of this handbook, a structure for a language L is a pair A = ⟨D, R⟩, where D is a non-empty set of entities (objects, concepts, etc.) called the domain of L, and R is a function, called the interpretation, that assigns to each constant of L an entity in D, to each predicate symbol of L a relation among entities in D, and to each function symbol of L a function among entities in D. A sentence p of L is said to be true if the entities chosen as the interpretations of the sentence's terms and functors stand to the relations chosen as the interpretation of the sentence's predicates.
>
> Alternatively, A = ⟨D, {P A}P ∈P, {f A}f∈F, {cA}c∈C⟩ where P, F, and C are the constant, predicate, and function symbols for L. The set P A is a set of predicate symbols, f A is a set of function symbols, and cA is a set of constant symbols, such that
>
> 1. For each P ∈ P, P A ⊆ Dα(P),
> 2. For each f ∈ F, f A : Dα(f) → D.
> 3. For each c ∈ C, cA ∈ D,
>
> where α is the arity function.

*Gloss:* Chapter 1 says this "more traditional, algebraic notation for structure is stated in the glossary, Page 61, and used in Section 1.6" (trang 8), so this entry is a dependency of the Boolean-algebra section, not an appendix.

## 11. theory (trang 61; internal reference: page 7)

> A set of sentences in a language L. A theory is said to be closed if the set of sentences is closed under the usual rules of inference.

*Gloss:* the only entry whose internal reference points to page 7, the first page of Chapter 1.

## Reverse index — where each term is used in Chapter 1

| Term | Chapter-1 locus | Page |
|---|---|---|
| algebraic structure | Section 1.1 defines structure as an algebraic structure | 8 |
| Boolean algebra | Section 1.6, Boole's axioms | 14–15 |
| epistemic modifier | Section 1.3, medieval syntax | 12 |
| formal language | Sections 1.12–1.13, syntax of first-order languages | 14, 18 |
| homomorphism | Section 1.1, interpretation defined as a homomorphism | 8, 60 |
| interpretation | Section 1.1 | 8 |
| modal modifier | Section 1.3 | 12 |
| model | Sections 1.1, 1.11 (Herbrand model) | 8, 19 |
| prenex form | Sections 1.15 (ground resolution from prenex), 1.27 (QBF) | 24, 55 |
| structure | Sections 1.1, 1.12 (Tarski) | 8, 60 |
| theory | Section 1.1 | 7 |

## Terms used by Chapter 1 that have no glossary entry

`[KHÔNG RÕ: Chương 2 của bản trích không có mục riêng cho các thuật ngữ SAT cốt lõi]` (trang 59–61). The chapter uses, without a glossary entry: *clause*, *literal*, *CNF*, *DNF*, *resolution*, *refutation*, *unit clause*, *pure literal*, *DPLL*, *BDD*, *autarky*, *satisfiability threshold*, *model counting*, *QBF*, *MAX-SAT*, *posiform*. Definitions for these must be taken from the running text, not from Chapter 2 — see [facts_and_data.md](facts_and_data.md) and [topics/03](topics/03-dpll-resolution-and-solver-refinement.md).

## Nguồn gốc

Chapter 2, "Glossary", pages 59–61 of the source PDF; page 62 has no text layer. Raw signpost: `raw/pdf/handbook_of_satisfiability_excerpt.md`, markers `## [trang 59]`–`## [trang 61]`.
