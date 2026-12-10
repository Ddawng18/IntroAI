---
source: AIMA 2nd edition, Chapter 8 "First-Order Logic" (PDF 269-300, book 240-271) + Chapter 9 "Inference in First-Order Logic" (PDF 301-348, book 272-319)
topics: [facts, numbers, parameters, identifiers, page spans, algorithm counts, complexity bounds]
last_processed: 2026-12-09
---

# Facts & data g4 — Số liệu, tham số và định danh của Chương 8 và Chương 9

Every row is a value that appears in the source. Page references give the PDF page, with the book page in parentheses (book page = PDF page − 29). `[reconstructed]` marks a value re-derived from context because the extraction lost it; `[KHÔNG RÕ]` marks a value the extraction does not contain.

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Chapter 8 page span | PDF 269–300 = book 240–271 (including 8.5 Summary and Exercises 8.1–8.19) | 08_first_order_logic.md, PDF 269 |
| Chapter 8 sections | 5 numbered sections (8.1–8.5) + historical notes + 19 exercises | 08_first_order_logic.md, PDF 269–300 |
| Chapter 9 page span | PDF 301–348 = book 272–319 (including 9.6 Summary and Exercises 9.1–9.21) | 09_inference_fol.md, PDF 301 |
| Chapter 9 sections | 6 numbered sections (9.1–9.6) + historical notes + 21 exercises | 09_inference_fol.md, PDF 301–348 |
| Book-page offset used by both chapters | book page = PDF page − 29 | 08/09 file headers |
| Objects in the Figure 8.2 model | 5: Richard the Lionheart, King John, Richard's left leg, John's left leg, the crown | 08, PDF 274 (sách 245) |
| Reign dates in the example | Richard 1189–1199; John 1199–1215 | 08, PDF 274 (sách 245) |
| Brotherhood relation (intended interpretation) | {⟨Richard the Lionheart, King John⟩, ⟨King John, Richard the Lionheart⟩} — Equation (8.1) | 08, PDF 274 (sách 245) |
| Left-leg function mappings | Equation (8.2): Richard the Lionheart → Richard's left leg; King John → John's left leg | 08, PDF 274 (sách 245) |
| Interpretations for two constant symbols over 5 objects | 25 (5²) | 08, PDF 276 (sách 247) |
| Interpretation-model combinations for 5 objects | [KHÔNG RÕ: the exponent appears in the source as a bare "roughly … combinations"; Exercise 8.5 asks the reader to derive it] | 08, PDF 276 (sách 247) |
| Grammar productions (Figure 8.3) | Sentence 4 alternatives; AtomicSentence 2; Term 3; 4 connectives; 2 quantifiers | 08, PDF 276 (sách 247) |
| Number-theory kernel | 1 constant (0), 1 function (S), 1 predicate (NatNum), 4 axioms → "the whole of number theory (including cryptography)" | 08, PDF 286 (sách 257) |
| Peano axioms count | 4 listed (NatNum(0); ∀n NatNum(n)⇒NatNum(S(n)); ∀n 0≠S(n); ∀m,n m≠n⇒S(m)≠S(n)) plus the second-order induction principle | 08, PDF 285–286 (sách 256–257) |
| Set axioms count | 8 numbered axioms | 08, PDF 286 (sách 257) |
| List vocabulary | Nil, Cons, Append, First, Rest (functions); Find, List? (predicates) | 08, PDF 286 (sách 257) |
| Wumpus percept vector length | 5 elements, e.g. Percept([Stench, Breeze, Glitter, None, None], 5) | 08, PDF 287 (sách 258) |
| Wumpus action terms | 7 terms: 5 constants (Forward, Shoot, Grab, Release, Climb) plus 2 compound terms (Turn(Right), Turn(Left)) | 08, PDF 287 (sách 258) |
| Wumpus KB query form | ∃a BestAction(a,5) → binding list {a/Grab} | 08, PDF 287 (sách 258) |
| Biconditional for breeziness | Equation (8.3): ∀s Breezy(s) ⇔ ∃r Adjacent(r,s) ∧ Pit(r) | 08, PDF 288 (sách 259) |
| Knowledge-engineering steps | 7 (identify task; assemble knowledge; decide vocabulary; encode general knowledge; encode instance; pose queries; debug) | 08, PDF 290–291 (sách 261–262) |
| Circuit C1 composition | 1-bit full adder: 2 XOR, 2 AND, 1 OR gate; 3 input terminals, 2 output terminals; first two inputs are bits, third is carry; first output sum, second carry | 08, PDF 292 (sách 263) |
| Gate arities | AND, OR, XOR: 2 input terminals; NOT: 1; all gates: 1 output terminal | 08, PDF 292 (sách 263) |
| Circuit general axioms | 7 | 08, PDF 293–294 (sách 264–265) |
| C1 instance facts | 5 gate-type facts (X1,X2 = XOR; A1,A2 = AND; O1 = OR) + 12 Connected facts | 08, PDF 294 (sách 265) |
| Adder input query | ∃i1,i2,i3 with Signal(Out(1,C1))=0 ∧ Signal(Out(2,C1))=1 — "There are three such substitutions" [KHÔNG RÕ: substitutions not printed in the extraction] | 08, PDF 294 (sách 265) |
| Debug counterexample | without the axiom 1 ≠ 0 only input cases 000 and 110 produce outputs; 10 and 01 give no X1 output | 08, PDF 295 (sách 266) |
| Chapter 8 exercises | 8.1–8.19; Figure 8.5 family tree (PDF 299); Figure 8.6 four-bit adder (PDF 299) | 08, PDF 297–300 (sách 268–271) |
| GMP premise count | n + 1 (n atomic sentences + 1 implication) | 09, PDF 305 (sách 276) |
| UNIFY worked examples (Knows(John,x)) | 5 cases: {x/Jane}; {x/Bill, y/John}; {y/John, x/Mother(John)}; fail for Knows(x,Elizabeth); {x/Elizabeth, z17/John} after standardizing apart | 09, PDF 306 (sách 277) |
| MGU of Knows(John,x) and Knows(y,z) | {y/John, x/z} (unique up to renaming) | 09, PDF 306 (sách 277) |
| UNIFY complexity | quadratic in expression size with the occur check; linear-time algorithms exist | 09, PDF 306 (sách 277) |
| Subsumption lattice size | O(2^n) nodes for a predicate of n arguments [the OCR prints "0(2n)"]; exponential again with function symbols | 09, PDF 309 (sách 280) |
| Crime KB clause numbers | (9.3) criminal rule; (9.4) Owns(Nono,M1); (9.5) Missile(M1); (9.6) sells rule; (9.7) missiles are weapons; (9.8) enemies are hostile; (9.9) American(West); (9.10) Enemy(Nono,America) | 09, PDF 310 (sách 281) |
| Forward-chaining trace | 2 iterations: iteration 1 adds 3 facts (Sells, Weapon, Hostile), iteration 2 adds Criminal(West), iteration 3 adds nothing | 09, PDF 310–311 (sách 281–282) |
| Datalog fact bound | at most p·n^k distinct ground facts (k max arity, p predicates, n constants) → at most that many iterations | 09, PDF 312 (sách 283) |
| Map-colouring clause | 9 Diff conjuncts ⇒ Colorable() (Figure 9.5) | 09, PDF 313 (sách 284) |
| Forward-chaining data complexity | polynomial (with bounded rule size and predicate arity) | 09, PDF 314 (sách 285) |
| Prolog interpreter cost | several thousand machine instructions per inference step | 09, PDF 320 (sách 291) |
| Path example (Figure 9.9(b)) | Prolog 877 inferences; forward chaining 62 inferences; at most n² path(X,Y) facts for n nodes | 09, PDF 322–323 (sách 293–294) |
| Small path graph | link(a,b), link(b,c); query path(a,c) | 09, PDF 321–322 (sách 292–293) |
| Map-colouring under Prolog | diff(q,sa) has 6 solutions with three colours | 09, PDF 323 (sách 294) |
| CLP triangle result | triangle(3,4,Z) yields 7 ≥ Z ≥ 1 | 09, PDF 323 (sách 294) |
| CNF conversion | 6 steps; the worked sentence ends as 2 clauses | 09, PDF 325–326 (sách 296–297) |
| Resolution rule | binary resolution + factoring is complete; binary resolution alone is not | 09, PDF 326 (sách 297) |
| Curiosity example clauses | A, B, C, D, E, F + negated goal; CNF forms A1, A2, B, C, D, E, F, ¬G | 09, PDF 328–329 (sách 299–300) |
| Answer-literal form | ¬Kills(w,Tuna) ∨ Answer(w) → Answer(Curiosity) | 09, PDF 329 (sách 300) |
| Completeness proof structure | 3 steps: Herbrand's theorem → ground resolution theorem → lifting lemma (Figure 9.13) | 09, PDF 330 (sách 301) |
| Herbrand universe example | {A, B, F(A,A), F(A,B), F(B,A), F(B,B), F(A,F(A,A)), …} — infinite | 09, PDF 330 (sách 301) |
| Equality axiomatization size | 3 basic axioms + 1 per predicate + 1 per function | 09, PDF 332–333 (sách 303–304) |
| Resolution strategies | 6 compared: unit preference, unit resolution, set of support, input resolution, linear resolution, subsumption | 09, PDF 333–335 (sách 304–306) |
| OTTER knowledge division | 4 parts: set of support, usable axioms, rewrites/demodulators, parameters + control clauses | 09, PDF 335 (sách 306) |
| PTTP changes to Prolog | 5 (occur check, iterative deepening, negated literals, locking, linear input resolution) | 09, PDF 336–337 (sách 307–308) |
| Robbins algebra proof | proposed 1933; EQP (a version of OTTER) found a proof on October 10, 1996 after 8 days of computation | 09, PDF 338 (sách 309) |
| Hardware/software verification | RSA and Boyer-Moore string matching verified; 16-bit adder verified by AURA; entire CPUs incl. timing verified; SPIN verified the Remote Agent control program before and after flight | 09, PDF 338 (sách 309) |
| SOAR scale | TACAIR-SOAR handled over 8,000 rules; XCON had several thousand rules; modern optimized production systems handle over a million rules in real time | 09, PDF 315 (sách 286), PDF 342 (sách 313) |
| SETHEO throughput | several million inferences per second on 2000-model workstations | 09, PDF 344 (sách 315) |
| LEANTAP size | an efficient theorem prover implemented in only 25 lines of Prolog | 09, PDF 344 (sách 315) |
| Journal/conference facts | Journal of Logic Programming ended 2000, replaced by Theory and Practice of Logic Programming; ICLP and ILPS conferences; CADE annual; Journal of Automated Reasoning; Logic in Computer Science conference | 09, PDF 343–344 (sách 314–315) |
| Chapter 9 exercises | 9.1–9.21 | 09, PDF 344–348 (sách 315–319) |
| Historical firsts | Frege 1879 (quantifiers, Begriffschrift); Peano 1889 (present notation); Grassmann 1861 and Dedekind 1888 (Peano's axioms); De Morgan 1864 (relations); Peirce 1870/1883; Löwenheim 1915; Skolem 1920/1928; Tarski 1935/1956; Herbrand 1930; Gödel 1930/1931; Turing 1936; Church 1936; Robinson 1965; Kowalski 1974; Warren 1983; McCune 1992/1997 | 08, PDF 296–297; 09, PDF 339–344 |
