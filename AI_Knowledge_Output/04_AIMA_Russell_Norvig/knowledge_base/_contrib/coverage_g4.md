---
source: AIMA 2nd edition, Chapter 8 "First-Order Logic" (PDF 269-300) + Chapter 9 "Inference in First-Order Logic" (PDF 301-348)
topics: [coverage map, traceability, section-to-file mapping, technique inventory]
last_processed: 2026-12-09
---

# Coverage g4 — Bản đồ phủ nội dung Chương 8 và Chương 9

Every heading, figure, algorithm, strategy and worked example of the two assigned chapters, with the page where it occurs and where this group processed it. "Topic §" refers to a heading inside the topic file; "Skill" refers to a phase/step of a skill file. Book page = PDF page − 29.

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.8 opening: why propositional logic is too puny; roadmap | PDF 269 (240) | [08 §Tóm tắt](../topics/08_first_order_logic.md), §8.1 | Full |
| 8.1 Representation Revisited — programming languages vs. declarative logic | PDF 269–271 (240–242) | 08 §8.1 | Includes the procedural/declarative contrast and partial-information argument |
| 8.1 — compositionality; natural language as communication; ambiguity | PDF 270–271 (241–242) | 08 §8.1 | Pinker (1995) quote retained |
| 8.1 — objects / relations / functions with the three worked paraphrases | PDF 271 (242) | 08 §8.1 | Full list of examples |
| 8.1 — ontological vs. epistemological commitment; Figure 8.1 (five logics) | PDF 272–273 (243–244) | 08 §8.1, table reproduced | Figure 8.1 rebuilt as a markdown table |
| 8.1 — temporal logic, higher-order logic, probability, fuzzy logic; degrees of belief vs. degrees of truth | PDF 273 (244) | 08 §8.1 | Footnote 3 content included |
| 8.2 — models for FOL: domain, domain elements, tuples, relations, total functions, invisible object | PDF 274–275 (245–246) | 08 §8.2 | Equations (8.1) and (8.2) reproduced |
| 8.2 — constant/predicate/function symbols, arity, interpretation, intended interpretation, 25 interpretations, unnamed objects, multiple names | PDF 275–276 (246–247) | 08 §8.2 | Unbounded-model argument included |
| 8.2 — Figure 8.3 grammar (BNF) | PDF 276 (247) | 08 §8.2, code block | Connectives line reconstructed from p.205 cross-reference `[reconstructed]` |
| 8.2 — terms, complex terms are names not subroutine calls, ground terms, term semantics, lambda expressions | PDF 277 (248) | 08 §8.2 | Footnote 4 (λ, Lisp lambda) included |
| 8.2 — atomic sentences, complex terms as arguments, argument-order convention | PDF 277 (248) | 08 §8.2 | Footnote 5 included |
| 8.2 — complex sentences; four true sentences in the Figure 8.2 model | PDF 278 (249) | 08 §8.2 | All four sentences given |
| 8.2 — universal quantification; extended interpretations; the ⇒ vs. ∧ warning | PDF 278–279 (249–250) | 08 §8.2 (Universal quantification) | Warning retained verbatim in substance |
| 8.2 — existential quantification; ∧ vs. ⇒ warning; ∃! variant | PDF 279–280 (250–251) | 08 §8.2 (Existential quantification) | Footnote 6 included |
| 8.2 — nested quantifiers; order of quantification; innermost-quantifier rule | PDF 280–281 (251–252) | 08 §8.2 (Nested quantifiers) | Footnote 7 (extended interpretations vs. substitution) included |
| 8.2 — De Morgan rules for quantifiers | PDF 281 (252) | 08 §8.2, equivalence table | Table of six equivalences |
| 8.2 — equality; at least two brothers; x ≠ y abbreviation | PDF 282 (253) | 08 §8.2 (Equality) | Full |
| 8.3 — assertions and queries; TELL/ASK; goals; substitution/binding list | PDF 282–283 (253–254) | 08 §8.3 | Both TELL examples and the {x/John} answer |
| 8.3 — database-style query semantics; unique-names remark | PDF 283, 295 (254, 266) | 08 §8.3 (Database-style semantics), §8.4.2g | Cross-reference to Ch.10 assumptions; footnote 12 |
| 8.3 — kinship domain: vocabulary, six axioms, primitives, axiom/definition/theorem distinction, partial definitions, plain facts, missing-axiom example (Female(Laura)) | PDF 283–285 (254–256) | 08 §8.3 (kinship), Skill 1 Example 1 | Full |
| 8.3 — numbers: Peano axioms, successor constraints, addition, infix/prefix, syntactic sugar | PDF 285–286 (256–257) | 08 §8.3 (Numbers) | Footnote 8 (induction is second-order) included |
| 8.3 — sets: vocabulary and eight axioms | PDF 286 (257) | 08 §8.3 (Sets) | Axioms 3 and 7 reconstructed `[reconstructed]` |
| 8.3 — lists: Lisp vocabulary, list sugar, Cons nesting | PDF 286 (257) | 08 §8.3 (Lists) | Full; axioms deferred to Exercise 8.14 as in the book |
| 8.3 — wumpus percepts with time, action terms, ∃a BestAction(a,5), perception rules, reflex rule | PDF 287 (258) | 08 §8.3 (Wumpus) | Full |
| 8.3 — synchronic vs. diachronic sentences | PDF 287 (258) | 08 §8.3 (Wumpus) | Deferred to Ch.10 as in the book |
| 8.3 — squares as list terms, Adjacent definition, pits as predicate, Wumpus constant/Home, At(Agent,s,t), Breezy(s) | PDF 288 (258–259) | 08 §8.3 (Wumpus) | Adjacent formula reconstructed `[reconstructed]`; footnotes 9–10 included |
| 8.3 — diagnostic rules and biconditional (8.3) | PDF 288–289 (259) | 08 §8.3 (Wumpus) | Full |
| 8.3 — causal rules, model-based reasoning, medical-diagnosis parallel | PDF 289 (260) | 08 §8.3 (Wumpus) | First causal formula reconstructed `[reconstructed]` |
| 8.4 — knowledge engineering definition; seven-step process | PDF 289–291 (260–262) | 08 §8.4, Skill 1 Phases A–D | All seven steps with their sub-arguments |
| 8.4 — circuit task: functionality vs. structure questions | PDF 291 (262) | 08 §8.4 (circuits) | Full |
| 8.4 — assemble knowledge: gates, wires, terminals; irrelevant factors; alternate ontologies (faults, timing, cost) | PDF 292 (263) | 08 §8.4 | Full |
| 8.4 — vocabulary: Type function vs. predicates, In/Out functions vs. compound names, Connected, Signal, constants 1 and 0 | PDF 292–293 (263–264) | 08 §8.4, Skill 1 Phase B | Footnote 11 included |
| 8.4 — seven circuit axioms | PDF 293–294 (264–265) | 08 §8.4, axioms 1–7 | Full |
| 8.4 — C1 instance: gate types + 11 Connected facts | PDF 294 (265) | 08 §8.4, facts table | Full |
| 8.4 — queries: three input substitutions; full input-output table query | PDF 294 (265) | 08 §8.4 (queries) | Substitutions marked `[KHÔNG RÕ]` |
| 8.4 — debugging: omit 1 ≠ 0, only 000/110, localise at X1 | PDF 295 (266) | 08 §8.4, Skill 1 Example 4 | Full, including the reduction to 1 ≠ 0 |
| 8.5 — summary (seven points) | PDF 295–296 (266–267) | 08 §Tóm tắt, §8.4–8.5 | Full |
| Ch.8 bibliographical and historical notes | PDF 296–297 (267–268) | 08 §Nguồn gốc, facts g4 | Key names/dates only |
| Exercises 8.1–8.19 | PDF 297–300 (268–271) | 08 §Bản đồ tiết mục (row) | Scope listed, not solved |
| Ch.9 opening: three families of inference; efficiency ordering | PDF 301 (272) | [09 §Tóm tắt](../topics/09_inference_fol.md) | Full |
| 9.1 — UI, with the three instantiation examples | PDF 302 (273) | 09 §9.1, Skill 2 Phase A | Rule form reproduced |
| 9.1 — EI, Skolem constants, e/π example, inferential equivalence, discard-after-use | PDF 302–303 (273–274) | 09 §9.1 | Footnote 1 (substitution vs. interpretation) included |
| 9.1 — propositionalization, infinite ground terms, Herbrand 1930, depth-by-depth generation, semidecidability, Turing/Church 1936 | PDF 303–304 (274–275) | 09 §9.1, Skill 2 Phase D | Full |
| 9.2 — Generalized Modus Ponens, worked instantiation, soundness proof | PDF 304–305 (275–276) | 09 §9.2, Skill 2 Phase C | n+1 premises stated |
| 9.2 — lifting; GMP less general than MP in one sense | PDF 305–306 (276) | 09 §9.2 | Full |
| 9.2 — unification, five UNIFY examples, standardizing apart, more-general unifier, MGU, occur check, quadratic complexity | PDF 306 (277) | 09 §9.2, Skill 2 Phase C, glossary | Examples tabulated |
| 9.2 — Figure 9.1 UNIFY and UNIFY-VAR pseudocode | PDF 307 (278) | 09 §9.2, code block | Reproduced with OCR repairs |
| 9.2 — STORE/FETCH; predicate indexing; hash tables; multi-key indexing; subsumption lattice (Figure 9.2); O(2^n) nodes; indexing policy | PDF 307–309 (278–280) | 09 §9.2 (Storage and retrieval) | "0(2n)" read as O(2^n) with note |
| 9.3 — first-order definite clauses; single-positive-literal form; implicit universal quantification | PDF 309 (280) | 09 §9.3 | Full |
| 9.3 — crime example, clauses (9.3)–(9.10), Existential Elimination with M1, Datalog | PDF 309–310 (280–281) | 09 §9.3, Skill 2 Examples 1 and 3 | Full |
| 9.3 — Figure 9.3 FOL-FC-ASK pseudocode | PDF 311 (282) | 09 §9.3, code block | Reproduced |
| 9.3 — two-iteration trace, proof tree (Figure 9.4), fixed point, universally quantified fixed point | PDF 310–312 (281–283) | 09 §9.3, Skill 2 Example 1 | Full |
| 9.3 — soundness, completeness for definite clauses, p·n^k bound, Peano nontermination, semidecidability | PDF 312 (283) | 09 §9.3, Skill 2 Phase A/D | Full |
| 9.3 — efficient forward chaining: pattern matching, conjunct ordering (NP-hard), CSP equivalence, Figure 9.5 map colouring, three reassurances, data complexity, tree-structured CSPs | PDF 312–314 (283–285) | 09 §9.3, Skill 2 Phase C | Full |
| 9.3 — incremental forward chaining, rete, production systems, XCON/R1, OPS-5, ACT/SOAR, million-rule systems | PDF 314–315 (285–286) | 09 §9.3, glossary | Full; rete pronunciation footnote kept |
| 9.3 — irrelevant facts; magic sets; Magic(West) rewrite; hybrid nature | PDF 315–316 (286–287) | 09 §9.3 | Full |
| 9.4 — Figure 9.6 FOL-BC-ASK pseudocode | PDF 317 (288) | 09 §9.4, code block | Reproduced |
| 9.4 — proof tree (Figure 9.7), depth-first character, linear space, repeated states, incompleteness | PDF 317–318 (288–289) | 09 §9.4, Skill 2 Example 3 | Full |
| 9.4 — COMPOSE and its SUBST law | PDF 317 (288) | 09 §9.2/§9.4, Skill 2 step 10 | Set-level form reconstructed and marked |
| 9.4 — logic programming; Kowalski's equation; Prolog popularity/uses; Prolog syntax; append program and its four solutions | PDF 318–319 (289–290) | 09 §9.4 | Full |
| 9.4 — five departures from logic: arithmetic, side effects, negation as failure, = as unifiability, occur check omitted | PDF 319 (290) | 09 §9.4, Skill 2 error table | Full; footnote 5 (Peano in Prolog) included |
| 9.4 — choice points, logic variables, trail, interpreter cost, compilation, Figure 9.8 compiled APPEND, continuations, WAM, open coding, benchmarks | PDF 320–321 (291–292) | 09 §9.4, glossary | Full |
| 9.4 — OR-parallelism and AND-parallelism | PDF 321 (292) | 09 §9.4 | Full |
| 9.4 — path program, infinite loop (Figures 9.9, 9.10), 877 vs. 62 inferences, n² bound, dynamic programming, memoization, tabled logic programming | PDF 321–323 (292–294) | 09 §9.4, Skill 2 Example 5 | Full |
| 9.4 — CLP: backtracking limits, triangle inequality, 7 ≥ Z ≥ 1, CLP solvers, search optimizations, MRS metarules | PDF 323–324 (294–295) | 09 §9.4, glossary | Full |
| 9.5 — completeness theorem (Gödel 1930), incompleteness theorem (Gödel 1931), needle-in-haystack remark | PDF 324 (295) | 09 §9.5 | Full |
| 9.5 — CNF definition; the six conversion steps on the animals sentence; skolemization and skolem functions; CNF example in clause form | PDF 324–326 (295–297) | 09 §9.5, Skill 2 step 7 | Six steps enumerated; OCR-corrupted disjunct corrected with note |
| 9.5 — resolution rule; complementary literals; worked resolvent; binary resolution; factoring; completeness of the combination | PDF 326 (297) | 09 §9.5, Skill 2 steps 13 | Rule schema given |
| 9.5 — crime resolution proof (Figure 9.11); spine structure; relation to backward chaining | PDF 326–327 (297–298) | 09 §9.5 (Example proofs) | Figure is an image: structure described from text |
| 9.5 — Curiosity/Tuna example: English, six sentences, CNF clauses, proof (Figure 9.12), factoring step, paraphrase | PDF 328–329 (298–300) | 09 §9.5, Skill 2 Example 4 | Full |
| 9.5 — answer extraction; nonconstructive proofs; single-binding restriction; answer literals | PDF 329 (300) | 09 §9.5, Skill 2 Example 6 | Full |
| 9.5 — refutation completeness; completeness proof; Herbrand universe/saturation/base; Herbrand's theorem; lifting lemma and worked C1/C2 instalment; lifting consequences | PDF 329–332 (300–303) | 09 §9.5, Skill 2 Phase D | Figure 9.13 structure described |
| 9.5 — Gödel-numbering sidebar (incompleteness hint) | PDF 331 (302) | 09 §9.5 | Paraphrased with the self-unprovability argument |
| 9.5 — equality: three approaches; three basic axioms + substitutivity; demodulation; paramodulation; equational unification | PDF 332–333 (303–304) | 09 §9.5, comparison table | Full |
| 9.5 — unit preference; unit resolution; set of support; input resolution; linear resolution; subsumption | PDF 333–335 (304–306) | 09 §9.5, strategies table | Six-row comparison with completeness status |
| 9.5 — theorem provers vs. logic programming; OTTER's four-part division; best-first weight; Figure 9.14 OTTER pseudocode | PDF 335–336 (306–307) | 09 §9.5, code block | Pseudocode reproduced |
| 9.5 — PTTP's five changes; locking; drawbacks (contrapositives) | PDF 336–337 (307–308) | 09 §9.5 | Full |
| 9.5 — provers as assistants; proof-checker; Socratic reasoner; ONTIC | PDF 336–337 (308) | 09 §9.5, glossary | Full |
| 9.5 — practical uses: SAM, AURA, Boyer-Moore, Shankar's Gödel proof, OTTER/EQP and Robbins algebra, verification, deductive synthesis, SPIN/Remote Agent | PDF 338 (309) | 09 §9.5, facts g4 | Full, dates retained |
| 9.6 — summary (eleven points) | PDF 339–340 (310–311) | 09 §9.6, §Tóm tắt | Full |
| Ch.9 bibliographical and historical notes | PDF 339–344 (310–315) | 09 §Nguồn gốc, facts g4 | Names, dates, systems, journals |
| Exercises 9.1–9.21 | PDF 344–348 (315–319) | 09 §Bản đồ tiết mục (row) | Scope listed, not solved |
| Skill: writing a verified FOL KB from prose (7-step KE process, vocabulary choice, model check) | Ch.8 passim (PDF 261–266 chiefly) | [write-first-order-knowledge-base](../../skill_set/write-first-order-knowledge-base/SKILL.md) | Skill file lives outside `knowledge_base`; link is two levels up |
| Skill: choosing and executing FOL inference (unification, FC/BC/resolution, completeness/termination) | Ch.9 passim (PDF 275–309 chiefly) | [run-fol-inference](../../skill_set/run-fol-inference/SKILL.md) | Same |
| Glossary of the two chapters | PDF 269–348 | [glossary_g4.md](glossary_g4.md) | ~100 terms, quoted or ¶-paraphrased |
| Numeric facts of the two chapters | PDF 269–348 | [facts_g4.md](facts_g4.md) | ~55 data points |
| Coverage map (this file) | PDF 269–348 | coverage_g4.md | Every heading, figure, algorithm and strategy mapped |
