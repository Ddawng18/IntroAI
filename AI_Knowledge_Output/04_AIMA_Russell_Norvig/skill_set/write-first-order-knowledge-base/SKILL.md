---
name: write-first-order-knowledge-base
description: Turn a natural-language description of a domain into syntactically correct first-order-logic sentences (constants, predicates, functions, quantifiers, equality) and verify them against an explicit model and by ASK-ing test queries. Use when a task asks to represent facts/rules in FOL, to build or repair a first-order knowledge base, or to check whether a proposed FOL rendering of an English sentence is correct.
---

# Mục tiêu (Objective)

Produce a first-order knowledge base that (a) uses a declared, arity-consistent vocabulary, (b) renders each natural-language statement into a sentence that matches the grammar of Figure 8.3, with the correct quantifier/connective pairing and explicit equality where identity matters, and (c) is *verified*: every sentence is checked against a hand-built model, and the intended conclusions are actually derivable (ASK) while unintended ones are not.

This skill covers the representational half of AIMA Chapter 8 (syntax, semantics, quantifiers, equality, the seven-step knowledge-engineering process). It deliberately stops at *writing* the KB; executing inference is the job of the companion skill `run-fol-inference`.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

Use when:
- The user gives domain prose and wants FOL sentences, axioms, an ontology, or a vocabulary for a KB.
- An existing FOL KB must be debugged ("why can't it prove X?", "is this axiom wrong?").
- A representation choice must be justified: pits as objects or as a unary predicate?, orientation as function or predicate?, does a fluent need a time argument? (AIMA p.261).
- An entailment/query result looks wrong and the fault may be in the axioms rather than in the inference procedure.

Do **not** use when:
- The task is to *run* inference, choose between forward/backward chaining and resolution, or analyse termination — use `run-fol-inference`.
- The task needs probabilistic or fuzzy degrees — FOL sentences are true/false/unknown only (AIMA Figure 8.1, p.244).
- The task needs default reasoning, closed-world negation, or unique names assumed silently — those are Chapter 10 assumptions and must be stated explicitly if wanted.
- The knowledge is genuinely second-order (e.g. the induction principle, or "transitive" as a property of relations) — FOL cannot express it finitely (AIMA p.244, 256).

# Đầu vào cần có (Required inputs)

1. **Domain prose** — the statements to be represented, plus the questions the KB must answer (this fixes the task, step 1 of the seven-step process).
2. **Scope statement** — which questions must be supported and which facts are given per problem instance (sensors vs. input data).
3. **Ontology decision** — the kinds of things that exist: objects, relations, functions; whether time, events or situations are needed.
4. **Vocabulary draft** — constant, predicate and function symbols with arities, plus the primitive/base predicates in terms of which the rest are defined.
5. **Intended model** — a small concrete domain (objects and their relations) used for verification, in the style of AIMA Figure 8.2's five-object model.
6. **Expected answers** — at least one query that *must* succeed with a specific binding list and one that *must* fail.
7. **Conventions** — symbol capitalisation (constants/predicates/functions uppercase, variables lowercase), argument-order convention ($P(x,y)$ read "x is a P of y"), and whether infix/list syntactic sugar is allowed.

# Quy trình từng bước (Step-by-step procedure)

## Phase A — Frame the task (AIMA p.261, steps 1–2)

1. **Write down the questions the KB must answer**, in English, before writing any logic. Classify: functionality questions vs. structural questions (the circuit example), or action-selection vs. environment-description questions (the wumpus example). If a question needs knowledge you were not given, either obtain it or record the gap as a documented limitation.
2. **Collect the facts available per instance** (percept sentences, sensor values, case data). Decide explicitly whether instance facts include things like the agent's current location or the time step.
3. **List the domain's regularities** ("all kings are persons", "squares adjacent to pits are breezy", "a pit causes neighbouring squares to be breezy") separately from instance facts. Regularities become quantified axioms; instance facts become ground atoms.
4. **Decide relevance**: drop what the task cannot need (wire paths, size, colour, cost in the circuit example). Record the dropped notions, because a different task (faulty wires, timing faults, profitability) needs them back.

## Phase B — Fix the vocabulary/ontology (AIMA p.261, step 3)

5. **Choose the objects.** Prefer a *complex term* over one constant per object when objects are structured: $[1,2]$ for a square, `In(1,X1)` for a terminal, `LeftLeg(John)` instead of a new constant. Name individual objects only when the task must distinguish them (Colonel West, gate X1); do not name the pits, because "there is no reason to distinguish among the pits".
6. **Decide what each domain concept is**: object vs. unary predicate vs. function. Heuristics from the book:
   - exactly one value per input → **function** (`Mother`, `Type`, `Home(Wumpus)`), which also removes the need for a "only one value" axiom;
   - a property that may hold of many objects → **unary predicate** (`Pit`, `Breezy`, `Male`);
   - an n-ary relationship → **predicate** (`Parent`, `Connected`, `Adjacent`);
   - a whole object that the task must count/compare → **constant** (the wumpus, the crown).
7. **Assign every symbol an arity and an argument order**, and write the vocabulary table. Check that no symbol is used with two arities.
8. **Identify the primitive predicates** in terms of which the others are defined (`Child`, `Spouse`, `Female` in the kinship domain) and note that the choice is not unique.
9. **Decide the time signature.** If the world changes, decide which predicates take a time argument. Facts that cannot change (a square's breeziness, `Breezy(s)`) get no time argument; percepts and locations do (`Percept(...,t)`, `At(Agent,s,t)`).
10. **Declare the sugar** you will use (infix arithmetic, $\{x\,|\,s\}$, $[A,B,C]$, $x \neq y$) and its desugaring, so the KB stays within the Figure 8.3 grammar.

## Phase C — Encode general knowledge (AIMA p.261, step 4)

11. **Render each regularity with the quantifier/connective pairing that matches its English form** (table in "Quy tắc & ràng buộc"). For every sentence, state aloud the quantified reading ("for all x, if x is a king then x is a person") and confirm it matches the English.
12. **Write definitions as biconditionals** when the predicate is *defined*: $\forall x,y\ P(x,y) \Leftrightarrow \ldots$ (kinship axioms). Write one-way implications when the sentence only gives sufficient or necessary conditions, and say so.
13. **Handle identity explicitly.** Use $=$ for "the same object", and add $\neg(x=y)$ (i.e. $x \neq y$) whenever the English says "two", "another", "only", or "exactly one". Remember that distinct names need not denote distinct objects unless stated (the missing $1 \neq 0$ bug).
14. **Write the negative information.** For every "no", "not", "only", "unless" in the prose, add the negative axiom (e.g. "if a square is not breezy, no adjacent square contains a pit"), because "there is a natural human tendency to forget to write down negative information".
15. **Add the frame/domain facts** needed to make the axioms applicable: adjacency, type facts, connectivity, $1 \neq 0$, category disjointness ($\forall x\ Male(x) \Leftrightarrow \neg Female(x)$).
16. **Mark partially defined predicates as such** with one-way implications and a note, instead of inventing a completed definition.

## Phase D — Encode the instance, then verify (AIMA p.261–266, steps 5–7)

17. **Encode the specific problem instance** as ground atoms only. If this step is hard, the ontology is wrong — go back to Phase B rather than adding special-case axioms.
18. **Build the intended model by hand**: a small domain (four to six objects), the extension of each predicate, the graph of each function. Write it as a table.
19. **Evaluate every sentence in the model** using the semantics: $\forall x\ P$ is true iff $P$ holds in *all* extended interpretations; $\exists x\ P$ iff it holds in *at least one*. For each universally quantified sentence, instantiate it for every domain element and check the implication; if a counterexample appears, the sentence is wrong (or the model is).
20. **Run the query battery.** For each must-succeed query, verify the expected binding list is derivable; for each must-fail query, verify no spurious answer appears. Treat "the expected answer is not forthcoming" as a missing axiom: from $Male(George)$ and $Spouse(George,Laura)$ one expects $Female(Laura)$ but it does not follow — the axiom is missing, not the inference procedure.
21. **Localise failures.** If a whole class of outputs is missing, ask for the intermediate quantities (per gate, per square) and inspect the axiom that should produce them. In the circuit case, asking for X1's output per input pair localises the fault to the XOR axiom, which reduces to $Signal(Out(1,X1)) = 1 \Rightarrow 1 \neq 0$.
22. **Check each axiom independently for truth in the world** (not just derivability): an incorrect axiom is a false statement about the domain ($\forall x\ NumOfLegs(x,4) \Rightarrow Mammal(x)$ is false for tables), and unlike a program bug its falsehood can be judged without reading the rest of the KB.
23. **Record the KB** as (vocabulary table, axioms with page-level provenance, instance facts, query battery, model used for verification, known gaps). Mark any sentence you could not verify.

# Quy tắc & ràng buộc (Rules & constraints)

**R1. Grammaticality.** Every sentence must match Figure 8.3: `Sentence → AtomicSentence | (Sentence Connective Sentence) | Quantifier Variable,... Sentence | ¬Sentence`; `AtomicSentence → Predicate(Term,...) | Term = Term`; `Term → Function(Term,...) | Constant | Variable`. Parenthesise strictly.

**R2. Symbol discipline.** Constants, predicates, functions uppercase; variables lowercase. Same symbol → same arity and same argument order everywhere. Quantify every variable that appears free.

**R3. Quantifier/connective pairing.** The single most common error is the wrong main connective. Required pairings:

| English form | FOL schema |
|---|---|
| All A are B | $\forall x\ A(x) \Rightarrow B(x)$ |
| No A are B | $\forall x\ A(x) \Rightarrow \neg B(x)$, equivalently $\neg\exists x\ A(x) \wedge B(x)$ |
| Some A is B | $\exists x\ A(x) \wedge B(x)$ |
| Only A are B | $\forall x\ B(x) \Rightarrow A(x)$ |
| Every A has a B | $\forall x\ A(x) \Rightarrow \exists y\ B(y) \wedge R(x,y)$ |
| Some A has every B | $\exists x\ A(x) \wedge \forall y\ (B(y) \Rightarrow R(x,y))$ |
| At least two A are B | $\exists x,y\ A(x) \wedge A(y) \wedge B(x) \wedge B(y) \wedge x \neq y$ |
| Exactly one A is B | $\exists x\ A(x) \wedge B(x) \wedge \forall y\ A(y) \wedge B(y) \Rightarrow y = x$ |
| Everyone who Fs, Gs | $\forall x\ F(x) \Rightarrow G(x)$ (nested quantifiers when F/G are themselves quantified) |

Never use $\wedge$ as the main connective under $\forall$, and never use $\Rightarrow$ as the main connective under $\exists$.

**R4. Quantifier order is meaning.** $\forall x\exists y\ Loves(x,y)$ ≠ $\exists y\forall x\ Loves(x,y)$. Parenthesise to display the dependency you intend, and state which reading you mean.

**R5. No variable capture.** Never reuse a variable name inside the scope of another quantifier; rename (the book always uses distinct variables). Standardizing apart applies when matching, and good hygiene starts at authoring time.

**R6. Equality is explicit.** Identity claims use $=$; distinctness uses $\neg(x=y)$. Do not rely on name distinctness.

**R7. Functions are total.** Every function symbol has a value for every input tuple. If a partial mapping is intended, use a predicate instead, or accept the "invisible object" convention and never assert anything about the undefined cases.

**R8. Declarative, compositional, context-independent, unambiguous.** No side conditions hidden in English; no context-dependent sentences; each sentence's meaning is a function of its parts.

**R9. Nothing invented.** Every axiom must be traceable to the domain description or to a stated assumption. Assumptions the user did not supply are recorded explicitly (e.g. "unique names assumed"), never silently baked in.

**R10. Definitions vs. constraints vs. facts.** Biconditional for a definition; one-way implication for a constraint; ground atom for a fact. Do not write a definition when only a constraint was given.

# Ví dụ (input → output)

## Example 1 — the kinship fragment

Input: "One's mother is one's female parent. Male and female are disjoint. A sibling is another child of one's parents. Richard has at least two brothers."

Output:
```
Vocabulary: constants {Richard, John}; predicates Male/1, Female/1, Parent/2, Child/2, Sibling/2, Brother/2; functions Mother/1, Father/1
∀m,c  Mother(c) = m  ⇔  Female(m) ∧ Parent(m,c)
∀x    Male(x) ⇔ ¬Female(x)
∀p,c  Parent(p,c) ⇔ Child(c,p)
∀x,y  Sibling(x,y) ⇔ x ≠ y ∧ ∃p Parent(p,x) ∧ Parent(p,y)
∃x,y  Brother(x,Richard) ∧ Brother(y,Richard) ∧ ¬(x = y)
```
Verification model: domain {Richard, John, Richard's left leg, John's left leg, the crown}; Parent = {…}; check that $Sibling(John,John)$ comes out false (blocked by the $x \neq y$ conjunct) and that the "at least two brothers" sentence is false in a model where only John is a brother.

## Example 2 — repairing an over-strong axiom

Input axiom (wrong): `∀x King(x) ∧ Person(x)` — intended: "All kings are persons".

Diagnosis: with the five-object model the sentence asserts that the crown and both left legs are kings *and* persons; it is false. Repair: `∀x King(x) ⇒ Person(x)`; re-evaluate: the four non-king instances become vacuously true and only King John is constrained.

## Example 3 — a missing negative axiom blocks a proof

Input KB: `∀s Breezy(s) ⇒ ∃r Adjacent(r,s) ∧ Pit(r)`; instance facts about non-breezy squares; query "is [2,3] pitless?" fails.

Diagnosis: absence of pits cannot be proved from a one-way effect→cause axiom. Repair: add `∀s ¬Breezy(s) ⇒ ¬∃r Adjacent(r,s) ∧ Pit(r)`, or assert the biconditional (8.3). Re-run: the query now succeeds.

## Example 4 — the missing $1 \neq 0$

Input KB: the seven circuit axioms plus C1's instance facts; query "outputs for all inputs" yields nothing for inputs 10 and 01.

Diagnosis: with `Signal(In(1,X1)) = 1` and `Signal(In(2,X1)) = 0`, the XOR axiom reduces to `Signal(Out(1,X1)) = 1 ⇒ 1 ≠ 0`, which cannot be discharged. Repair: add the axiom `1 ≠ 0` (a ground disequality). Re-run: the full input-output table is produced.

# Lỗi thường gặp & cách xử lý (Common errors)

| Error | Symptom | Fix |
|---|---|---|
| `∀` with `∧` | KB entails absurdities (everything is a king) | switch main connective to `⇒` |
| `∃` with `⇒` | KB is trivially true, query always succeeds vacuously | switch main connective to `∧` |
| Missing disequality | "two brothers" is satisfied by one object bound twice | add `¬(x = y)` |
| Wrong quantifier order | proves "someone is loved by all" when only "everyone loves someone" was meant | swap to the dependency the English expresses; parenthesise |
| Reusing a variable name | inner quantifier shadows outer; sentence about the wrong object | rename to a fresh variable |
| Naming every object with a constant | one extra axiom per pair (adjacency) and no way to state arithmetic relations | use a complex term, e.g. `[x,y]` |
| Naming indistinguishable individuals | KB bloats; "exactly one wumpus" needs many sentences | use a unary predicate (`Pit`) or one constant (`Wumpus`) |
| Missing negative information | absence cannot be proved; agent never rules out a pit | write the negative axiom explicitly |
| Using a partial function | axioms about undefined values become unsound | use a predicate, or restrict assertions to defined inputs |
| Relying on distinct names | cannot prove $1 \neq 0$; wrongly merges distinct individuals | state disequalities |
| Adding a special-case axiom instead of fixing the ontology | instance encoding becomes long and brittle | return to the vocabulary step and re-decide object vs. predicate vs. function |
| Verifying only by "it derives what I wanted" | an incorrect axiom passes because the model was never checked | also check each axiom's truth in the hand-built model |
| Second-order wish ("transitive", "induction") | no finite FOL axiomatisation exists | encode the instances you need, or record the limitation |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] A vocabulary table exists: every constant/predicate/function, its arity, its argument order, and which symbols are primitive.
- [ ] Every sentence parses against the Figure 8.3 grammar after desugaring; all parentheses balanced; no free variables.
- [ ] Every universal sentence uses `⇒` as main connective unless a definition was intended; every existential uses `∧`; each is paired with its spoken reading.
- [ ] Identity statements use `=`; every "two/another/only/exactly one" has the needed disequality or uniqueness clause.
- [ ] Negative information from the prose is present as axioms, not left implicit.
- [ ] Every axiom cites its source (domain statement, page, or explicit assumption); nothing invented.
- [ ] Definitions are biconditional, constraints one-way, facts ground — and the distinction is stated.
- [ ] A hand-built model with 4–6 objects is recorded, and every sentence was evaluated in it (∀ checked over all extended interpretations).
- [ ] The must-succeed query returns the expected binding list; the must-fail query returns none.
- [ ] At least one deliberately perturbed KB (missing axiom, missing disequality) was used to confirm the verification would have caught the defect.
- [ ] Known gaps are listed explicitly, not hidden.

# Tham chiếu knowledge base (KB references)

- [Chapter 8 — First-Order Logic](../../knowledge_base/topics/08_first_order_logic.md): 8.1 representation requirements, 8.2 syntax/semantics/quantifiers/equality, 8.3 the four worked domains, 8.4 the seven-step process and the circuit walkthrough (including the $1 \neq 0$ debugging episode).
- [Chapter 9 — Inference in FOL](../../knowledge_base/topics/09_inference_fol.md): what the KB must look like to be usable by forward chaining (definite clauses, Datalog), backward chaining (Horn) or resolution (CNF) — read before freezing the sentence forms.
- [Glossary (group 4)](../../knowledge_base/_contrib/glossary_g4.md): axiomatic terms used above (axiom, definition, theorem, ontology, intended interpretation, ground term, syntactic sugar).
- [Facts & data (group 4)](../../knowledge_base/_contrib/facts_g4.md): the concrete counts and identifiers (5-object model, 7 circuit axioms, 12 Connected facts, Peano kernel of 4 axioms) used in the exercises above.
- [Coverage map (group 4)](../../knowledge_base/_contrib/coverage_g4.md): which source page each rule/technique comes from.
- Companion skill: [run-fol-inference](../run-fol-inference/SKILL.md).

# Nguồn gốc (Provenance)

- Source: AIMA 2nd edition (Russell & Norvig), Chapter 8 "First-Order Logic", book pp.240–271 = PDF pp.269–300 (`raw/book/chapters/08_first_order_logic.md`), plus the CNF/definite-clause requirements of Chapter 9 (book pp.280–297) where this skill's output must be consumed.
- The seven-step procedure, the vocabulary heuristics, the quantifier/connective warnings, the $1 \neq 0$ episode and the "missing axiom" diagnosis are taken from pp.249–251, 254–256, 261–266.
- The pattern table in R3 is a tabulation of the semantics and examples on pp.249–253 (it introduces no new logic).
- Compound-term and predicate-vs-function guidance: pp.246–248, 258–259, 263–264.
- Nothing in this skill is drawn from outside the source; the checklist wording is the compiler's.

# Phụ lục — mẫu nhanh & checklist (Appendix: quick template & checklist)

```
DOMAIN: <one sentence>
TASK (questions the KB must answer): Q1, Q2, ... Qn
ONTOLOGY: objects = {<list>}; relations = {<list>}; functions = {<list>}; time = yes/no
VOCABULARY (one line per symbol):
  constants:  <sym>/0
  predicates: <sym>/<arity>
  functions:  <sym>/<arity>
  primitives: <the predicate set the definitions bottom out at>
  sugar:      infix arithmetic / set notation / list notation / x≠y
AXIOMS (one line per axiom: source → sentence → page):
  A1 <prose> ⇒ <FOL>            (p.NNN)
INSTANCE FACTS (one line per ground atom):
  F1 <ground atom>
MODEL FOR VERIFICATION: D = {<objects>}; extensions: P1 = {<tuples>}; functions: f1 = {<mappings>}
QUERY BATTERY: ASK <query> → expected {bindings} | no answer
PERTURBATION TEST: remove <axiom> → expected failure observed: yes/no
KNOWN GAPS: <each gap with its reason>
```

Quick checklist: pair connectives with quantifiers · quantify every variable · rename clashes · state disequalities · write the negatives · one arity per symbol · functions total · definitions biconditional · check the model · run both queries · record gaps.
