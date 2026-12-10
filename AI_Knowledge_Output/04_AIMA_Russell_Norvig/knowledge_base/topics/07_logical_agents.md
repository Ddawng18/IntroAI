---
source: AIMA 2nd edition (Russell & Norvig), Chapter 7 "Logical Agents", book p.194-239, PDF p.223-268 (raw file 07_logical_agents.md)
topics: [knowledge-based agents, wumpus world, logic, entailment, propositional logic, syntax and semantics, truth tables, equivalence, validity, satisfiability, inference rules, resolution, CNF, Horn clauses, forward chaining, backward chaining, DPLL, WALKSAT, circuit-based agents]
last_processed: 2026-12-09
---

# Chapter 7. Logical Agents (Tác tử logic)

## Bản đồ tiết mục (Section map)

Page numbers are **PDF pages** (book page = PDF page − 29).

| # | Section / subsection (as printed in the book) | PDF p. | One-line summary |
|---|---|---|---|
| 7.1 | Knowledge-Based Agents | 224 | A KB is a set of sentences; TELL/ASK with inference; the generic `KB-AGENT`; knowledge level vs implementation level; declarative vs procedural. |
| 7.2 | The Wumpus World | 226 | PEAS description of the 4×4 cave with pits, wumpus, gold; the five one-bit sensors; the agent's first inferences up to grabbing the gold. |
| 7.3 | Logic | 229 | Syntax, semantics, models, entailment, model checking, soundness, completeness, grounding. |
| 7.4 | Propositional Logic: A Very Simple Logic | 233 | Atomic sentences, five connectives, BNF grammar, precedence, truth tables, the wumpus KB R1–R5, `TT-ENTAILS?`, equivalence/validity/satisfiability, the deduction theorem. |
| 7.4.1 | Syntax | 233 | Atomic sentences = proposition symbols; complex sentences from ¬, ∧, ∨, ⇒, ⇔; BNF grammar and parentheses. |
| 7.4.2 | Semantics | 235 | A model fixes a truth value for every symbol; recursive truth evaluation; truth tables (Figure 7.8). |
| 7.4.3 | A simple knowledge base | 237 | Vocabulary $P_{i,j}$, $B_{i,j}$ and sentences R1–R5 for the pit-only wumpus world. |
| 7.4.4 | Inference | 237 | Seven symbols → 128 models, 3 KB-true; `TT-ENTAILS?`/`TT-CHECK-ALL`, sound and complete, $O(2^n)$ time, $O(n)$ space; co-NP-complete. |
| 7.4.5 | Equivalence, validity, and satisfiability | 239 | Logical equivalence (Figure 7.11), validity/tautology, deduction theorem, satisfiability, NP-completeness, refutation. |
| 7.5 | Reasoning Patterns in Propositional Logic | 240 | Modus Ponens, And-Elimination, biconditional elimination; a proof in the wumpus world; monotonicity; resolution and its completeness; CNF; Horn clauses; forward/backward chaining. |
| 7.5.1 | Resolution | 242 | Unit resolution and the full resolution rule, complementary literals, clauses, factoring, refutation completeness. |
| 7.5.2 | Conjunctive normal form | 244 | k-CNF, 3-CNF, the four-step conversion procedure illustrated on R2. |
| 7.5.3 | A resolution algorithm | 244 | `PL-RESOLUTION` (Figure 7.12), the empty clause, worked example (Figure 7.13). |
| 7.5.4 | Completeness of resolution | 246 | Resolution closure RC(S), finiteness, the ground resolution theorem and its constructive proof. |
| 7.5.5 | Forward and backward chaining | 246 | Horn clauses, definite clauses, head/body, facts, integrity constraints, Horn form, linear-time entailment. |
| 7.5.6 | The forward-chaining algorithm | 247 | `PL-FC-ENTAILS?` (Figure 7.14), AND-OR graphs (Figure 7.15), soundness, completeness, data-driven reasoning. |
| 7.5.7 | The backward-chaining algorithm | 249 | Goal-directed reasoning from the query; cost often much less than linear in KB size. |
| 7.6 | Effective Propositional Inference | 249 | Model-checking algorithms for satisfiability: DPLL (backtracking) and WALKSAT (local search), plus hard-problem structure. |
| 7.6.1 | A complete backtracking algorithm | 250 | DPLL: early termination, pure symbol heuristic, unit clause heuristic/unit propagation; clause learning, variable selection, restarts; CHAFF. |
| 7.6.2 | Local-search algorithms | 251 | Evaluation = number of unsatisfied clauses; `WALKSAT` (Figure 7.17) with min-conflicts and random walk. |
| 7.6.3 | Hard satisfiability problems | 253 | Underconstrained vs constrained problems; critical point at $m/n\approx 4.3$ for 3-CNF with $n=50$; DPLL vs WALKSAT runtimes. |
| 7.7 | Agents Based on Propositional Logic | 254 | Inference-based agent (`PL-WUMPUS-AGENT`), location/orientation tracking, circuit-based agents, and a four-way comparison. |
| 7.7.1 | Finding pits and wumpuses using logical inference | 254 | Equations (7.1)–(7.2), exactly-one-wumpus, 155 sentences over 64 symbols, provably safe vs possibly safe fringe squares. |
| 7.7.2 | Keeping track of location and orientation | 256 | Why location propositions need a time index; the clause-proliferation problem. |
| 7.7.3 | Circuit-based agents | 256 | Sequential circuits, registers, delay lines, knowledge propositions, locality, acyclicity. |
| 7.7.4 | A comparison | 260 | Conciseness, computational efficiency, completeness, ease of construction. |
| 7.8 | Summary | 261 | Ten-point recap of the chapter. |
| — | Bibliographical and Historical Notes | 262 | McCarthy, Newell, Aristotle's syllogisms, Stoics, Boole, Frege, Horn, Davis–Putnam, DPLL, Robinson, Cook, GSAT/WALKSAT, phase transition, McCulloch & Pitts, Yob's wumpus. |
| — | Exercises 7.1–7.17 | 265 | Wumpus environment classification, possible worlds, `PL-TRUE?`, validity proofs, equivalences, CNF, Minesweeper, circuits, DPLL traces. |

## Tóm tắt (Summary)

The chapter introduces **knowledge-based agents**: agents whose central component is a **knowledge base (KB)** — a set of **sentences** in a **knowledge representation language** — manipulated by **TELL** and **ASK**, with **inference** deriving new sentences from old. Knowledge and reasoning matter because they enable general, flexible behaviour, because they cope with **partially observable** environments (inferring hidden state before acting, as a physician diagnoses before treating), because they handle the open-ended ambiguity of natural language, and because agents can be given new tasks declaratively, taught or made to learn, and updated. Figure 7.1 gives the generic `KB-AGENT`: TELL the percept, ASK for the action, TELL that the action was taken. Such an agent is describable at the **knowledge level**, independently of the **implementation level**; the **declarative** and **procedural** approaches are extremes that a successful agent must combine.

The running example is the **wumpus world**: a 4×4 cave with one wumpus, bottomless pits (probability 0.2 per non-start square) and gold, five one-bit sensors (stench, breeze, glitter, bump, scream), performance +1000 for gold, −1000 for death, −1 per action, −10 for using the arrow. The agent's progression shows how conclusions guaranteed correct (given correct information) can be drawn from percepts and prior knowledge — including the subtle inference that the pit must be in [3,1] because there is no breeze in [1,2].

Section 7.3 abstracts the general concepts: **syntax** (which sentences are well formed), **semantics** (truth of a sentence in each possible world or **model**), **entailment** ($\alpha\models\beta$ iff $\beta$ is true in every model in which $\alpha$ is true), **model checking**, **soundness** (truth-preserving) and **completeness**, and **grounding** (how KB sentences connect to the real world). Section 7.4 defines **propositional logic** — proposition symbols, five connectives, a BNF grammar, truth-table semantics — and builds a 5-sentence wumpus KB (R1–R5) for which `TT-ENTAILS?` decides entailment by enumerating all $2^n$ models, soundly and completely but in exponential time (entailment is co-NP-complete).

Section 7.5 develops **inference rules** (Modus Ponens, And-Elimination, biconditional elimination, the equivalences of Figure 7.11), the notion of a **proof**, **monotonicity**, and then **resolution**, which — with CNF conversion and refutation — yields a **complete** inference procedure (the ground resolution theorem). Because full resolution is often unnecessary, **Horn clauses** allow **forward chaining** (`PL-FC-ENTAILS?`, linear time, data-driven) and **backward chaining** (goal-directed). Section 7.6 covers efficient model checking: **DPLL** (early termination, pure symbols, unit propagation, plus clause learning, variable selection and restarts) and **WALKSAT** (min-conflicts plus random walk), and the empirical structure of hard random 3-CNF problems around the critical ratio $m/n\approx4.3$. Section 7.7 builds two agents from propositional logic — an **inference-based** wumpus agent and a **circuit-based** reflex agent with registers — and compares them on conciseness, efficiency, completeness and ease of construction. The chapter ends by noting that propositional logic does not scale to unbounded environments because it cannot concisely express time, space and universal patterns — motivating first-order logic (Chapter 8).

## Nội dung chi tiết (Detailed content)

### 7.1 Knowledge-based agents (p.195)

The central component is the **knowledge base (KB)**: a set of **sentences**, each expressed in a **knowledge representation language** and asserting something about the world. There must be a way to add sentences (**TELL**) and to query (**ASK**); both may involve **inference**, and in **logical agents** the answer to an ASK must **follow from** what has been TELLed.

```
function KB-AGENT(percept) returns an action
  static: KB, a knowledge base
          t, a counter, initially 0, indicating time
  TELL(KB, MAKE-PERCEPT-SENTENCE(percept, t))
  action ← ASK(KB, MAKE-ACTION-QUERY(t))
  TELL(KB, MAKE-ACTION-SENTENCE(action, t))
  t ← t + 1
  return action
```
(nguồn: 07_logical_agents.md, trang 225 = Figure 7.1)

The agent TELLs what it perceives, ASKs what to do (extensive reasoning may occur here), then records its choice with a second TELL so the KB knows the hypothetical action was executed. The representation language is hidden inside three functions — `MAKE-PERCEPT-SENTENCE`, `MAKE-ACTION-QUERY`, `MAKE-ACTION-SENTENCE` — and the inference mechanisms inside TELL and ASK.

Because of the definitions of TELL and ASK, the agent is not an arbitrary action-computing program: it is describable at the **knowledge level** (specify only what the agent knows and what its goals are, and its behaviour is fixed) independently of the **implementation level** (linked lists vs pixel maps; registers vs neurons). Example: an automated taxi that knows it is in San Francisco, that the Golden Gate Bridge is the only link to Marin County, and has the goal of delivering a passenger to Marin County, will cross the bridge.

Knowledge can be installed by TELLing the agent what it needs to know — the **declarative** approach, which eases construction enormously — as opposed to the **procedural** approach, which encodes desired behaviours directly as program code and can be much more efficient. The 1970s–80s debates concluded that a successful agent must combine both. Mechanisms that let the agent **learn** general knowledge from percepts (Chapter 18) make it fully autonomous.

### 7.2 The wumpus world (p.197)

A cave of rooms connected by passageways, containing a **wumpus** that eats anyone entering its room (it can be shot, but the agent has **only one arrow**), **bottomless pits** (which the wumpus is too big to fall into), and heaps of **gold**. Michael Genesereth first suggested it as a testbed. PEAS description:

| PEAS element | Specification (as given) |
|---|---|
| **Performance measure** | +1000 for picking up the gold; −1000 for falling into a pit or being eaten by the wumpus; −1 for each action taken; −10 for using up the arrow |
| **Environment** | 4×4 grid of rooms; agent starts in [1,1] facing right; gold and wumpus placed **randomly with uniform distribution** from squares other than the start; each square other than the start can be a pit **with probability 0.2** |
| **Actuators** | `Forward`, `TurnLeft` (90°), `TurnRight` (90°), `Grab` (pick up an object in the same square), `Shoot` (fire the arrow in a straight line in the facing direction, until it hits and kills the wumpus or hits a wall; only the **first** Shoot has effect). Moving forward into a wall has no effect. Death on entering a square with a pit or a **live** wumpus; a dead wumpus is safe (though smelly) |
| **Sensors** | Five sensors, each one bit: **stench** (in the wumpus's square and directly, not diagonally, adjacent squares), **breeze** (in squares directly adjacent to a pit), **glitter** (in the gold's square), **bump** (when walking into a wall), **scream** (when the wumpus is killed, perceivable anywhere in the cave) |

Percepts are given as a list of five symbols, e.g. stench and breeze but nothing else → `[Stench, Breeze, None, None, None]`. The principal difficulty is **initial ignorance** of the configuration, which "seems to require logical reasoning". In most instances the gold can be retrieved safely; occasionally the agent must choose between going home empty-handed and risking death. **About 21% of the environments are utterly unfair**, because the gold is in a pit or surrounded by pits.

**The worked exploration** (Figures 7.3, 7.4): the initial percept `[None,None,None,None,None]` in [1,1] implies the neighbouring squares are safe (**OK**), so the agent moves forward to [2,1]. There it perceives a breeze, so a pit must be in [2,2] or [3,1] (not [1,1], by the rules) — marked **P?**. Only one known OK unvisited square remains, so the agent returns to [1,1] and proceeds to [1,2], where the percept is `[Stench, None, None, None, None]`. The stench means a wumpus is nearby; it cannot be in [1,1] (rules) nor in [2,2] (a stench would have been detected in [2,1]), so **the wumpus is in [1,3]** (**W!**). The **absence** of a breeze in [1,2] implies no pit in [2,2]; combined with the earlier disjunction, **the pit must be in [3,1]**. This is "a fairly difficult inference, because it combines knowledge gained at different times in different places and relies on the lack of a percept", and is "beyond the abilities of most animals, but typical of the kind of reasoning that a logical agent does". The agent then moves via [2,2] to [2,3], perceives a **glitter**, and grabs the gold.

"In each case where the agent draws a conclusion from the available information, that conclusion is **guaranteed to be correct if** the available information is correct. This is a fundamental property of logical reasoning."

### 7.3 Logic (p.200)

- **Syntax** specifies all the sentences that are well formed ("x + y = 4" is well formed; "x2y+ =" is not). Dozens of syntaxes exist (Greek letters, diagrams); in all cases the sentences in an agent's KB are **real physical configurations of parts of the agent**, and reasoning generates and manipulates those configurations.
- **Semantics** defines the **truth** of each sentence with respect to each **possible world**. In standard logics every sentence is true or false in each possible world — "there is no in between" (fuzzy logic, Chapter 14, allows degrees of truth).
- A **model** is the precise term for a possible world; "m is a model of α" means α is true in m. Models are mathematical abstractions that fix the truth or falsehood of every relevant sentence: for arithmetic, all assignments of numbers to x and y.
- **Entailment**: $\alpha \models \beta$ iff in every model in which α is true, β is also true; informally the truth of β is "contained" in the truth of α. Example: $x+y=4$ entails $4=x+y$.

**Wumpus entailment example** (Figure 7.5): given nothing in [1,1] and a breeze in [2,1], the agent cares whether [1,2], [2,2], [3,1] contain pits, so there are $2^3=8$ possible models. The KB is **false** in models contradicting what the agent knows (e.g. a pit in [1,2], because there is no breeze in [1,1]); exactly **three** models make the KB true. Then:

- $\alpha_1$ = "There is no pit in [1,2]": in **every** KB-true model $\alpha_1$ is true → $KB\models\alpha_1$.
- $\alpha_2$ = "There is no pit in [2,2]": in **some** KB-true model $\alpha_2$ is false → $KB\not\models\alpha_2$ (nor can the agent conclude there *is* a pit in [2,2]; it can compute the probability — Chapter 13).

The inference algorithm of Figure 7.5 is **model checking**: enumerate all possible models and check that α is true in all models where KB is true. (The "models" are just truth assignments; they need not contain "orrible 'airy wumpuses".) The distinction between entailment and inference is "the needle in the haystack": if algorithm $i$ derives α from KB we write $KB \vdash_i \alpha$.

- **Sound** (truth-preserving): derives only entailed sentences. An unsound procedure "makes things up as it goes along — it announces the discovery of nonexistent needles". Model checking, when applicable (finite model space), is sound.
- **Complete**: can derive any entailed sentence. For many KBs the haystack of consequences is infinite, making completeness important; fortunately complete procedures exist for sufficiently expressive logics.
- Reasoning operates on syntax (bits, blips) yet corresponds to a real-world relationship: if KB is true in the real world, any sentence derived by a **sound** procedure is true in the real world (Figure 7.6: sentence *entails* sentence / aspect of the real world *follows* from aspect of the real world).
- **Grounding** is the connection between reasoning processes and the real environment: how do we know KB is true in the real world? A simple answer: the **sensors** create the connection — the program creates a suitable sentence whenever there is a smell, so whenever that sentence is in the KB it is true in the real world. General rules (e.g. "wumpuses cause smells in adjacent squares") come from **learning**, which is fallible — "it could be the case that wumpuses cause smells except on February 29 in leap years, which is when they take their baths"; hence KB may not be true in the real world, though with good learning procedures there is reason for optimism.

### 7.4 Propositional logic: a very simple logic (p.204)

Also called **Boolean logic**, after George Boole (1815–1864).

**Syntax.** **Atomic sentences** are a single **proposition symbol** (P, Q, R, …; uppercase; names arbitrary but often mnemonic, e.g. $W_{1,3}$ for "the wumpus is in [1,3]" — the symbol is atomic, so W, 1 and 3 are not meaningful parts). Two symbols have fixed meaning: **True** (always true) and **False** (always false). **Complex sentences** are built with five connectives:

| Connective | Name | Example | Terminology |
|---|---|---|---|
| $\neg$ | negation | $\neg W_{1,3}$ | a **literal** is an atomic sentence (positive literal) or a negated atomic sentence (negative literal) |
| $\wedge$ | and | $W_{1,3}\wedge P_{3,1}$ | **conjunction**, its parts are **conjuncts** |
| $\vee$ | or | $(W_{1,3}\wedge P_{3,1})\vee W_{2,2}$ | **disjunction** of **disjuncts** (from Latin *vel*; "an upside-down A") |
| $\Rightarrow$ | implies | $(W_{1,3}\wedge P_{3,1})\Rightarrow \neg W_{2,2}$ | **implication**/**conditional**; **premise**/**antecedent** and **conclusion**/**consequent**; also called a **rule** or if–then statement (other books: ⊃ or →) |
| $\Leftrightarrow$ | if and only if | $W_{1,3}\Leftrightarrow \neg W_{2,2}$ | **biconditional** |

BNF grammar (Figure 7.7):

```
Sentence        → AtomicSentence | ComplexSentence
AtomicSentence  → True | False | Symbol
Symbol          → P | Q | R | ...
ComplexSentence → ¬ Sentence
                | ( Sentence ∧ Sentence )
                | ( Sentence ∨ Sentence )
                | ( Sentence ⇒ Sentence )
                | ( Sentence ⇔ Sentence )
```

The grammar is strict about parentheses: every sentence built with binary connectives must be parenthesised, so $((A\wedge B)\Rightarrow C)$ must be written instead of $A\wedge B\Rightarrow C$. Readability is restored by an **order of precedence** (highest to lowest): $\neg, \wedge, \vee, \Rightarrow, \Leftrightarrow$; hence $\neg P\vee Q\wedge R\Rightarrow S$ is $((\neg P\vee(Q\wedge R))\Rightarrow S)$. Precedence does not resolve $A\wedge B\wedge C$ (either reading means the same), so such sentences are allowed, as are $A\vee B\vee C$ and $A\Leftrightarrow B\Leftrightarrow C$; $A\Rightarrow B\Rightarrow C$ is **not** allowed because the two readings differ, so parentheses are required. Square brackets are sometimes used instead of parentheses for clarity.

**Semantics.** A model fixes the truth value of **every** proposition symbol; with symbols $P_{1,2}, P_{2,2}, P_{3,1}$ one model is $m_1=\{P_{1,2}{=}\text{false}, P_{2,2}{=}\text{false}, P_{3,1}{=}\text{true}\}$, and with three symbols there are $2^3=8$ models. Once the syntax is pinned down, models are purely mathematical objects: $P_{1,2}$ "might mean 'there is a pit in [1,2]' or 'I'm in Paris today and tomorrow'." Semantics is defined recursively: True is true in every model, False false in every model; other symbols are given directly by the model; for complex sentences, e.g. $\neg s$ is true in $m$ iff $s$ is false in $m$.

**Figure 7.8 — truth tables for the five connectives** (each row is a model):

| $P$ | $Q$ | $\neg P$ | $P\wedge Q$ | $P\vee Q$ | $P\Rightarrow Q$ | $P\Leftrightarrow Q$ |
|---|---|---|---|---|---|---|
| false | false | true | false | false | true | true |
| false | true | true | false | true | true | false |
| true | false | false | false | true | false | false |
| true | true | false | true | true | true | true |

Example evaluation: $P_{1,2}\wedge(P_{2,2}\vee P_{3,1})$ in $m_1$ gives $\text{true}\wedge(\text{false}\vee\text{true})=\text{true}\wedge\text{true}=\text{true}$. Exercise 7.3 asks for `PL-TRUE?(s, m)`, which computes truth in time linear in the size of the sentence.

A logical KB is a **conjunction** of its sentences: TELLing $s_1\dots s_n$ into an empty KB gives $KB = s_1\wedge\dots\wedge s_n$, so KBs and sentences can be treated interchangeably. Cautions: $P\vee Q$ is true when P is true **or** Q is true **or both** — "exclusive or" is a different connective ($\veebar$ or $\oplus$; Latin *aut*); the $\Rightarrow$ truth table surprises people because propositional logic requires **no relation of causation or relevance** ("5 is odd implies Tokyo is the capital of Japan" is true), and any implication with a false antecedent is true ("5 is even implies Sam is smart" is true regardless). The reading is: "If P is true, then I am claiming that Q is true. Otherwise I am making no claim." The only way for $P\Rightarrow Q$ to be false is P true and Q false. $P\Leftrightarrow Q$ is true whenever both $P\Rightarrow Q$ and $Q\Rightarrow P$ are true ("P iff Q"). The wumpus rules are best written with $\Leftrightarrow$: a square is breezy **if** a neighbouring square has a pit **and only if** a neighbouring square has a pit, e.g. $B_{1,1}\Leftrightarrow(P_{1,2}\vee P_{2,1})$; the one-way implication is true in the wumpus world but **incomplete**, since it does not rule out models where $B_{1,1}$ is false and $P_{1,2}\vee P_{2,1}$ is true. "The implication requires the presence of pits if there is a breeze, whereas the biconditional also requires the absence of pits if there is no breeze."

**A simple knowledge base** (pits only; the wumpus is left as an exercise). Vocabulary: $P_{i,j}$ true if there is a pit in $[i,j]$; $B_{i,j}$ true if there is a breeze in $[i,j]$.

| Label | Sentence | Reading |
|---|---|---|
| R1 | $\neg P_{1,1}$ | There is no pit in [1,1] |
| R2 | $B_{1,1}\Leftrightarrow(P_{1,2}\vee P_{2,1})$ | [1,1] is breezy iff a neighbour has a pit |
| R3 | $B_{2,1}\Leftrightarrow(P_{1,1}\vee P_{2,2}\vee P_{3,1})$ | [2,1] is breezy iff a neighbour has a pit |
| R4 | $\neg B_{1,1}$ | Percept: no breeze in [1,1] |
| R5 | $B_{2,1}$ | Percept: breeze in [2,1] |

R1–R3 are true in all wumpus worlds; R4–R5 are the percepts for the specific world. The KB is the single sentence $R1\wedge R2\wedge R3\wedge R4\wedge R5$.

**Inference.** Is $P_{1,2}$ entailed? Enumerate models. The relevant symbols are $B_{1,1}, B_{2,1}, P_{1,1}, P_{1,2}, P_{2,1}, P_{2,2}, P_{3,1}$ — **seven symbols, so $2^7=128$ models**; in **three** of them the KB is true, and in all three $\neg P_{1,2}$ holds, hence there is no pit in [1,2]. $P_{2,2}$ is true in two of the three and false in one, so nothing can be concluded about [2,2].

**Figure 7.9 — the KB-true rows (compressed reproduction of the 128-row table).** The remaining 125 rows falsify at least one of R1–R5:

| $B_{1,1}$ | $B_{2,1}$ | $P_{1,1}$ | $P_{1,2}$ | $P_{2,1}$ | $P_{2,2}$ | $P_{3,1}$ | $\neg P_{1,2}$ | $P_{2,2}$ |
|---|---|---|---|---|---|---|---|---|
| false | true | false | false | false | true | false | true | true |
| false | true | false | false | false | false | true | true | false |
| false | true | false | false | false | true | true | true | true |

(nguồn: 07_logical_agents.md, trang 238 = Figure 7.9. The raw caption reads: "KB is true if R1 through R5 are true, which occurs in just 3 of the 128 rows. In all 3 rows, [symbol lost in extraction] is false, so there is no pit in [1,2]. On the other hand, there might (or might not) be a pit in [2,2]." The lost symbol is $P_{1,2}$; the table above is the row-by-row consequence of R1–R5. The raw text lists only six of the "seven symbols" — $B_{1,1},B_{2,1},P_{1,2},P_{2,1},P_{2,2},P_{3,1}$ — but $P_{1,1}$ is needed by R1 and R3 and makes the count seven, consistent with $2^7=128$.)

```
function TT-ENTAILS?(KB, α) returns true or false
  inputs: KB, the knowledge base, a sentence in propositional logic
          α, the query, a sentence in propositional logic
  symbols ← a list of the proposition symbols in KB and α
  return TT-CHECK-ALL(KB, α, symbols, {})

function TT-CHECK-ALL(KB, α, symbols, model) returns true or false
  if EMPTY?(symbols) then
    if PL-TRUE?(KB, model) then return PL-TRUE?(α, model)
    else return true
  else do
    P ← FIRST(symbols); rest ← REST(symbols)
    return TT-CHECK-ALL(KB, α, rest, EXTEND(P, true, model)) and
           TT-CHECK-ALL(KB, α, rest, EXTEND(P, false, model))
```
(nguồn: 07_logical_agents.md, trang 238 = Figure 7.10)

`PL-TRUE?` returns true if a sentence holds in a model; `model` is a **partial** model (an assignment to only some variables); `EXTEND(P, true, model)` returns a new partial model in which P is true. The algorithm is **sound** (it implements the definition of entailment directly) and **complete** (it works for any KB and α and always terminates, since there are finitely many models). But "finitely many" is not "few": with $n$ symbols there are $2^n$ models, so **time is $O(2^n)$** and **space is only $O(n)$** because the enumeration is depth-first. Every known inference algorithm for propositional logic has exponential worst-case complexity; propositional entailment is **co-NP-complete** (Appendix A).

**Logical equivalence** (p.239): α and β are logically equivalent, $\alpha\equiv\beta$, if they are true in the same set of models; equivalently $\alpha\equiv\beta$ iff $\alpha\models\beta$ and $\beta\models\alpha$. Equivalences play the role of arithmetic identities.

**Figure 7.11 — standard logical equivalences** ($\alpha,\beta,\gamma$ arbitrary sentences):

| # | Equivalence | Name |
|---|---|---|
| 1 | $(\alpha\wedge\beta)\equiv(\beta\wedge\alpha)$ | commutativity of $\wedge$ |
| 2 | $(\alpha\vee\beta)\equiv(\beta\vee\alpha)$ | commutativity of $\vee$ |
| 3 | $((\alpha\wedge\beta)\wedge\gamma)\equiv(\alpha\wedge(\beta\wedge\gamma))$ | associativity of $\wedge$ |
| 4 | $((\alpha\vee\beta)\vee\gamma)\equiv(\alpha\vee(\beta\vee\gamma))$ | associativity of $\vee$ |
| 5 | $\neg(\neg\alpha)\equiv\alpha$ | double-negation elimination |
| 6 | $(\alpha\Rightarrow\beta)\equiv(\neg\beta\Rightarrow\neg\alpha)$ | contraposition |
| 7 | $(\alpha\Rightarrow\beta)\equiv(\neg\alpha\vee\beta)$ | implication elimination |
| 8 | $(\alpha\Leftrightarrow\beta)\equiv((\alpha\Rightarrow\beta)\wedge(\beta\Rightarrow\alpha))$ | biconditional elimination |
| 9 | $\neg(\alpha\wedge\beta)\equiv(\neg\alpha\vee\neg\beta)$ | De Morgan |
| 10 | $\neg(\alpha\vee\beta)\equiv(\neg\alpha\wedge\neg\beta)$ | De Morgan |
| 11 | $(\alpha\wedge(\beta\vee\gamma))\equiv((\alpha\wedge\beta)\vee(\alpha\wedge\gamma))$ | distributivity of $\wedge$ over $\vee$ |
| 12 | $(\alpha\vee(\beta\wedge\gamma))\equiv((\alpha\vee\beta)\wedge(\alpha\vee\gamma))$ | distributivity of $\vee$ over $\wedge$ |

**Validity**: a sentence is **valid** if true in **all** models (e.g. $P\vee\neg P$); valid sentences are **tautologies** — necessarily true and hence vacuous — and every valid sentence is logically equivalent to True. **Deduction theorem** (known to the ancient Greeks): for any sentences α and β,

$$\alpha\models\beta \quad\text{if and only if}\quad (\alpha\Rightarrow\beta)\ \text{is valid.}$$

So the algorithm of Figure 7.10 can be seen as checking the validity of $(KB\Rightarrow\alpha)$, and conversely every valid implication describes a legitimate inference (Exercise 7.4 asks for a proof).

**Satisfiability**: a sentence is **satisfiable** if true in some model; if α is true in m then **m satisfies α** and m is a **model of α**. The wumpus KB is satisfiable because three models make it true. Satisfiability in propositional logic was the **first problem proved NP-complete**; many problems in computer science are satisfiability problems — all CSPs of Chapter 5 are essentially satisfiability questions, and search problems can be transformed into satisfiability. Validity and satisfiability are connected: α is valid iff $\neg\alpha$ is unsatisfiable; α is satisfiable iff $\neg\alpha$ is not valid. And:

$$\alpha\models\beta \quad\text{if and only if the sentence } (\alpha\wedge\neg\beta)\ \text{is unsatisfiable.}$$

Proving β from α by checking the unsatisfiability of $(\alpha\wedge\neg\beta)$ is the standard technique of **reductio ad absurdum** ("reduction to an absurd thing"), also **proof by refutation** or **proof by contradiction**: assume β false and derive a contradiction with the axioms α.

### 7.5 Reasoning patterns in propositional logic (p.211)

**Inference rules.** The best-known is **Modus Ponens**:

$$\frac{\alpha\Rightarrow\beta,\quad \alpha}{\beta}$$

i.e. whenever sentences of the form $\alpha\Rightarrow\beta$ and $\alpha$ are given, $\beta$ may be inferred (if $(WumpusAhead\wedge WumpusAlive)\Rightarrow Shoot$ and $(WumpusAhead\wedge WumpusAlive)$, then $Shoot$). **And-Elimination**: from a conjunction any conjunct may be inferred:

$$\frac{\alpha\wedge\beta}{\alpha}$$

From $(WumpusAhead\wedge WumpusAlive)$, $WumpusAlive$ follows. Both are **sound once and for all** (by considering the possible truth values of α and β), so they generate sound inferences without enumerating models. Every equivalence of Figure 7.11 can be used as an inference rule; e.g. biconditional elimination gives two rules, in both directions:

$$\frac{\alpha\Leftrightarrow\beta}{(\alpha\Rightarrow\beta)\wedge(\beta\Rightarrow\alpha)} \qquad\text{and}\qquad \frac{(\alpha\Rightarrow\beta)\wedge(\beta\Rightarrow\alpha)}{\alpha\Leftrightarrow\beta}$$

"Not all inference rules work in both directions like this": Modus Ponens cannot be run backwards to obtain $\alpha\Rightarrow\beta$ and α from β.

**A proof in the wumpus world.** From R1–R5, prove $\neg P_{1,2}$:

1. Biconditional elimination on R2 → R6: $(B_{1,1}\Rightarrow(P_{1,2}\vee P_{2,1}))\wedge((P_{1,2}\vee P_{2,1})\Rightarrow B_{1,1})$.
2. And-Elimination on R6 → R7: $(P_{1,2}\vee P_{2,1})\Rightarrow B_{1,1}$.
3. Contraposition → R8: $\neg B_{1,1}\Rightarrow\neg(P_{1,2}\vee P_{2,1})$.
4. Modus Ponens with R8 and R4 ($\neg B_{1,1}$) → R9: $\neg(P_{1,2}\vee P_{2,1})$.
5. De Morgan → R10: $\neg P_{1,2}\wedge\neg P_{2,1}$ — i.e. neither [1,2] nor [2,1] contains a pit.

A **proof** is such a sequence of rule applications. Finding proofs is exactly like finding solutions to search problems: define the successor function to generate all possible rule applications, then any search algorithm of Chapters 3–4 applies. Search may go **forward** from the KB or **backward** from the goal sentence.

Although propositional inference is NP-complete, in practice finding a proof can be highly efficient because it can **ignore irrelevant propositions** no matter how many there are: the proof above never mentions $B_{2,1}$, $P_{2,2}$ or $P_{3,1}$ — the goal literal appears only in R4, the other propositions of R4 appear only in R4 and R2, so R1, R3 and R5 have no bearing. Adding a million sentences would not hurt, whereas truth-table enumeration would be overwhelmed.

This follows from **monotonicity**: the set of entailed sentences can only increase as information is added, i.e. if $KB\models\alpha$ then $KB\wedge\beta\models\alpha$. Knowing that there are exactly eight pits cannot invalidate the conclusion that [1,2] has none. Monotonicity means inference rules can be applied whenever suitable premises are found, regardless of what else is in the KB. (Nonmonotonic logics, which violate this and capture "changing one's mind", are discussed in Section 10.7.)

#### 7.5.1 Resolution (p.242)

The rules above are sound but not shown complete; resolution is a **single inference rule** that, coupled with any complete search algorithm, yields a complete inference procedure.

Applying it to the wumpus world after Figure 7.4(a) — the agent returns from [2,1] to [1,1] and goes to [1,2], perceiving a stench but no breeze — we add the new fact and derive, "by the same process that led to R10 earlier", the absence of pits in [2,2] and [1,3] ([1,1] already known pitless). Biconditional elimination on R3 followed by Modus Ponens with R5 gives that there is a pit in [1,1], [2,2] or [3,1]. Now the resolution steps:

- $\neg P_{2,2}$ resolves with $(P_{1,1}\vee P_{2,2}\vee P_{3,1})$ to give $(P_{1,1}\vee P_{3,1})$ — "if there's a pit in one of [1,1], [2,2] and [3,1], and it's not in [2,2], then it's in [1,1] or [3,1]";
- $\neg P_{1,1}$ (R1) resolves with $(P_{1,1}\vee P_{3,1})$ to give $P_{3,1}$ — "if there's a pit in [1,1] or [3,1], and it's not in [1,1], then it's in [3,1]".

> Ghi chú của người biên soạn (ngoài nguồn): nhãn R6…R16 của các câu trong tiểu mục Resolution bị lỗi trích xuất (raw nhắc tới "R13", "R15", "R16" không nhất quán). Nội dung suy diễn và thứ tự hai bước resolution thì rõ ràng và được trình bày ở trên; nhãn R6–R10 của chứng minh trước đó thì nhất quán với raw.

These two steps are examples of **unit resolution**, where each $\ell$ is a literal and $\ell_i$ and $m$ are **complementary literals** (one is the negation of the other):

$$\frac{\ell_1\vee\dots\vee\ell_k,\quad m}{\ell_1\vee\dots\vee\ell_{i-1}\vee\ell_{i+1}\vee\dots\vee\ell_k}\qquad\text{where } \ell_i \text{ and } m \text{ are complementary}$$

It takes a **clause** (a disjunction of literals) and a literal and produces a new clause; a single literal is a disjunction of one literal, a **unit clause**. The generalisation is the **full resolution rule**, with $Q_i$ and $m_i$ complementary:

$$\frac{\ell_1\vee\dots\vee\ell_k,\quad m_1\vee\dots\vee m_n}{\ell_1\vee\dots\vee\ell_{i-1}\vee\ell_{i+1}\vee\dots\vee\ell_k\ \vee\ m_1\vee\dots\vee m_{j-1}\vee m_{j+1}\vee\dots\vee m_n}$$

For clauses of length two this is written

$$\frac{\ell_1\vee\ell_2,\quad \neg\ell_2\vee m_2}{\ell_1\vee m_2}$$

Resolution takes two clauses and produces a new clause containing all literals of both **except the two complementary literals**; e.g. resolving $(P_{1,3}\vee Q)$ with $(\neg P_{1,3}\vee R)$ gives $(Q\vee R)$.

One further technicality: the resulting clause should contain only **one copy of each literal**; removal of duplicates is **factoring** — resolving $(A\vee B)$ with $(A\vee\neg B)$ gives $(A\vee A)$, reduced to just $A$. (If a clause is viewed as a set of literals this is automatic.)

**Soundness of resolution** is seen by considering $\ell_i$: if $\ell_i$ is true then $m_j$ is false, hence $m_1\vee\dots\vee m_n$ being given forces the rest of the m-clause to be true; if $\ell_i$ is false, the given $\ell$-clause forces the rest of the $\ell$-clause to be true. Since $\ell_i$ is either true or false, one or other conclusion holds.

More surprising: resolution is the basis for **complete** inference procedures — any complete search algorithm applying only resolution can derive any conclusion entailed by any propositional KB. With a caveat: resolution is complete in a **specialised sense**. Given A, resolution cannot be used to *generate* the consequence $A\vee B$; it can be used to answer whether $A\vee B$ is true. This is **refutation completeness**: resolution can always confirm or refute a sentence, but cannot enumerate true sentences.

#### 7.5.2 Conjunctive normal form (p.244)

Resolution applies only to disjunctions of literals, yet every sentence of propositional logic is logically equivalent to a **conjunction of disjunctions of literals** — **conjunctive normal form (CNF)**. A sentence in **k-CNF** has exactly k literals per clause; every sentence can be transformed into a **3-CNF** sentence with an equivalent set of models. The four-step conversion, illustrated on R2 $=B_{1,1}\Leftrightarrow(P_{1,2}\vee P_{2,1})$:

1. **Eliminate $\Leftrightarrow$**, replacing $\alpha\Leftrightarrow\beta$ by $(\alpha\Rightarrow\beta)\wedge(\beta\Rightarrow\alpha)$:
   $(B_{1,1}\Rightarrow(P_{1,2}\vee P_{2,1}))\wedge((P_{1,2}\vee P_{2,1})\Rightarrow B_{1,1})$.
2. **Eliminate $\Rightarrow$**, replacing $\alpha\Rightarrow\beta$ by $\neg\alpha\vee\beta$:
   $(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1})\wedge(\neg(P_{1,2}\vee P_{2,1})\vee B_{1,1})$.
3. **Move $\neg$ inwards** so it appears only in literals, using double-negation elimination and De Morgan:
   $(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1})\wedge((\neg P_{1,2}\wedge\neg P_{2,1})\vee B_{1,1})$.
4. **Distribute $\vee$ over $\wedge$** where possible:
   $(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1})\wedge(\neg P_{1,2}\vee B_{1,1})\wedge(\neg P_{2,1}\vee B_{1,1})$.

The result is a conjunction of three clauses — "much harder to read, but it can be used as input to a resolution procedure".

#### 7.5.3 A resolution algorithm (p.244)

Resolution procedures use proof by contradiction: to show $KB\models\alpha$, show that $(KB\wedge\neg\alpha)$ is unsatisfiable, by proving a contradiction.

```
function PL-RESOLUTION(KB, α) returns true or false
  inputs: KB, the knowledge base, a sentence in propositional logic
          α, the query, a sentence in propositional logic
  clauses ← the set of clauses in the CNF representation of KB ∧ ¬α
  new ← {}
  loop do
    for each Ci, Cj in clauses do
      resolvents ← PL-RESOLVE(Ci, Cj)
      if resolvents contains the empty clause then return true
      new ← new ∪ resolvents
    if new ⊆ clauses then return false
    clauses ← clauses ∪ new
```
(nguồn: 07_logical_agents.md, trang 245 = Figure 7.12)

First $(KB\wedge\neg\alpha)$ is converted to CNF; then resolution is applied to each pair containing complementary literals, producing a new clause added to the set if not already present. The process ends in one of two ways: **no new clauses can be added**, in which case KB does not entail α; or **two clauses resolve to yield the empty clause**, in which case KB entails α. The empty clause — a disjunction of no disjuncts — is equivalent to **False**, because a disjunction is true only if at least one disjunct is true; equivalently it arises only from resolving two complementary unit clauses such as P and $\neg P$.

**Worked example** (Figure 7.13). When the agent is in [1,1] there is no breeze, so no neighbouring pits; the relevant KB is (in CNF, after adding $\neg\alpha$ where $\alpha = \neg P_{1,2}$):

- $(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1})$
- $(\neg P_{1,2}\vee B_{1,1})$
- $(\neg P_{2,1}\vee B_{1,1})$
- $\neg B_{1,1}$
- $P_{1,2}$   ← from $\neg\alpha$, i.e. $\neg\neg P_{1,2}$

Resolving pairs in the first row yields, among others, $(\neg P_{2,1}\vee B_{1,1})$ with $\neg B_{1,1}$ → $\neg P_{2,1}$; $(\neg P_{1,2}\vee B_{1,1})$ with $\neg B_{1,1}$ → $\neg P_{1,2}$; and then $\neg P_{1,2}$ resolves with the negated query $P_{1,2}$ to give the **empty clause** (drawn as a small square), proving $\neg P_{1,2}$ follows from the first four clauses. As the figure shows, many resolution steps are pointless: a clause such as $(B_{1,1}\vee\neg B_{1,1}\vee\dots)$ is equivalent to True and hence to True — "deducing that True is true is not very helpful". Therefore any clause containing two complementary literals can be discarded.

#### 7.5.4 Completeness of resolution (p.246)

The **resolution closure** $RC(S)$ of a set of clauses S is the set of all clauses derivable by repeated application of resolution to clauses in S or their derivatives; it is what `PL-RESOLUTION` computes as the final value of `clauses`. $RC(S)$ is **finite**, because only finitely many distinct clauses can be constructed from the symbols $P_1,\dots,P_k$ appearing in S (this would not be true without factoring), hence `PL-RESOLUTION` always terminates.

**Ground resolution theorem**: *If a set of clauses is unsatisfiable, then the resolution closure of those clauses contains the empty clause.*

The proof demonstrates the contrapositive: if $RC(S)$ does not contain the empty clause, then S is satisfiable; indeed a model can be constructed. For $i$ from 1 to $k$:

- if there is a clause in $RC(S)$ containing the literal $\neg P_i$ such that all its other literals are false under the assignment chosen for $P_1,\dots,P_{i-1}$, then assign **false** to $P_i$;
- otherwise assign **true** to $P_i$.

It remains to show this assignment is a model of S, given that $RC(S)$ is closed under resolution and contains no empty clause (left as an exercise).

#### 7.5.5 Forward and backward chaining (p.246)

Real KBs often contain only **Horn clauses**: a disjunction of literals of which **at most one is positive**. E.g. $(\neg L_{1,1}\vee\neg Breeze\vee B_{1,1})$ is a Horn clause; $(\neg B_{1,1}\vee P_{1,2}\vee P_{2,1})$ is not. The restriction matters for three reasons:

1. Every Horn clause can be written as an **implication whose premise is a conjunction of positive literals and whose conclusion is a single positive literal**: $(\neg L_{1,1}\vee\neg Breeze\vee B_{1,1})$ becomes $(L_{1,1}\wedge Breeze)\Rightarrow B_{1,1}$ — "if the agent is in [1,1] and there is a breeze, then [1,1] is breezy". People find this form easy to read and write. Horn clauses with **exactly one** positive literal are **definite clauses**; the positive literal is the **head**, the negative literals form the **body**; a definite clause with no negative literals asserts a proposition and is a **fact**. Definite clauses form the basis for **logic programming** (Chapter 9). A Horn clause with **no** positive literals can be written as an implication concluding False, e.g. $(\neg W_{1,1}\vee\neg W_{1,2})$ ≡ $W_{1,1}\wedge W_{1,2}\Rightarrow False$ — called **integrity constraints** in the database world, where they signal errors in data. The algorithms below assume a KB of definite clauses with no integrity constraints — KBs in **Horn form**.
2. Inference can be done by **forward chaining** and **backward chaining**, both very natural: the inference steps are obvious and easy for humans to follow.
3. Deciding entailment with Horn clauses can be done in time **linear in the size of the KB** — "a pleasant surprise", meaning logical inference is very cheap for many practical propositional KBs.

#### 7.5.6 The forward-chaining algorithm (p.247)

`PL-FC-ENTAILS?(KB, q)` decides whether a single proposition symbol q is entailed by a KB of Horn clauses. It starts from the known facts and, whenever all premises of an implication are known, adds its conclusion to the known facts (e.g. if $L_{1,1}$ and $Breeze$ are known and $(L_{1,1}\wedge Breeze)\Rightarrow B_{1,1}$ is in the KB, add $B_{1,1}$), continuing until q is added or no further inferences are possible.

```
function PL-FC-ENTAILS?(KB, q) returns true or false
  inputs: KB, the knowledge base, a set of propositional Horn clauses
          q, the query, a proposition symbol
  local variables: count, a table, indexed by clause, initially the number of premises
                   inferred, a table, indexed by symbol, each entry initially false
                   agenda, a list of symbols, initially the symbols known to be true in KB
  while agenda is not empty do
    p ← POP(agenda)
    if p = q then return true
    unless inferred[p] do
      inferred[p] ← true
      for each Horn clause c in whose premise p appears do
        decrement count[c]
        if count[c] = 0 then
          PUSH(HEAD[c], agenda)
  return false
```
(nguồn: 07_logical_agents.md, trang 248 = Figure 7.14)

The agenda holds symbols known true but not yet processed; `count` tracks how many premises of each implication are still unknown; when a new p is processed, `count` is decremented for each implication in whose premise p appears (identifiable in constant time if KB is indexed appropriately). When a count reaches zero all premises are known and the conclusion is pushed. The `inferred` table avoids redundant work and **prevents infinite loops from implications such as $P\Rightarrow Q$ and $Q\Rightarrow P$**.

**AND-OR graphs.** Figure 7.15(a) is a simple Horn KB:

| # | Clause as implication |
|---|---|
| 1 | $P\Rightarrow Q$ |
| 2 | $L\wedge M\Rightarrow P$ |
| 3 | $B\wedge L\Rightarrow M$ |
| 4 | $A\wedge P\Rightarrow L$ |
| 5 | $A\wedge B\Rightarrow L$ |
| 6 | $A$ (fact) |
| 7 | $B$ (fact) |

Figure 7.15(b) draws it as an **AND-OR graph**: multiple links joined by an arc indicate a **conjunction** (every link must be proved); multiple links without an arc indicate a **disjunction** (any link can be proved). The known leaves A and B are set and inference propagates upward as far as possible, waiting at each conjunction until all conjuncts are known (A, B → L via clause 5; B, L → M; L, M → P; P → Q).

Forward chaining is **sound**: every inference is essentially an application of Modus Ponens. It is also **complete**: every entailed atomic sentence will be derived. Proof sketch: consider the final state of the `inferred` table (after a **fixed point** with no new inferences). It contains true for each inferred symbol and false for all others, and can be viewed as a logical model in which every definite clause of the original KB is true — otherwise some clause $a_1\wedge\dots\wedge a_k\Rightarrow b$ would be false, so all $a_i$ true and b false in the model, contradicting the fixed point. Hence the set of atomic sentences inferred at the fixed point defines a model of the original KB; any atomic sentence q entailed by the KB is true in all its models, in particular this one, so every entailed q is inferred.

Forward chaining is **data-driven** reasoning: the focus of attention starts with the known data, and it can be used within an agent to derive conclusions from incoming percepts often without a specific query in mind — e.g. the wumpus agent might TELL percepts to an incremental forward-chaining algorithm. Humans do some data-driven reasoning (hearing rain might suggest the picnic will be cancelled, but not that the seventeenth petal on the largest rose next door will get wet): humans keep forward chaining under careful control "lest they be swamped with irrelevant consequences".

#### 7.5.7 The backward-chaining algorithm (p.249)

It works **backwards from the query**. If q is known true, no work is needed; otherwise find the implications that conclude q, and if all the premises of one of them can be proved true (by backward chaining), q is true. Applied to query Q in Figure 7.15 it works back down the graph until it reaches a set of known facts forming the basis for a proof. The detailed algorithm is left as an exercise; as with forward chaining, an efficient implementation runs in **linear time**.

Backward chaining is **goal-directed reasoning**, useful for answering specific questions such as "What shall I do now?" and "Where are my keys?". Its cost is often **much less than linear** in the size of the KB, because it touches only relevant facts. In general an agent should **share the work** between forward and backward reasoning, limiting forward reasoning to generating facts likely to be relevant to queries solved by backward chaining.

### 7.6 Effective propositional inference (p.220)

Both algorithm families check **satisfiability**, and they closely resemble the backtracking algorithms of Section 5.2 and the local-search algorithms of Section 5.3 — unsurprising, given the connection between satisfying a sentence and solving a CSP. They matter because so many combinatorial problems reduce to propositional satisfiability: "any improvement in satisfiability algorithms has huge consequences for our ability to handle complexity in general".

#### 7.6.1 A complete backtracking algorithm (p.250)

The first algorithm is usually called the **Davis–Putnam algorithm**, after Davis and Putnam (1960), but the version described is that of Davis, Logemann and Loveland (1962), hence **DPLL** after all four initials. It takes a sentence in CNF — a set of clauses — and is essentially a recursive depth-first enumeration of possible models (like `BACKTRACKING-SEARCH` and `TT-ENTAILS?`) with **three improvements**:

1. **Early termination.** The algorithm detects whether the sentence must be true or false even with a partially completed model. A clause is true if **any** literal is true, even if others are unassigned; so the sentence may be judged true before the model is complete (e.g. $(A\vee B)\wedge(A\vee C)$ is true if A is true regardless of B and C). Similarly the sentence is false if **any clause is false**, which happens when each of its literals is false — again possibly long before the model is complete. Early termination avoids examining entire subtrees.
2. **Pure symbol heuristic.** A **pure symbol** always appears with the same "sign" in all clauses. In $(A\vee\neg B)$, $(\neg B\vee\neg C)$, $(C\vee A)$: A is pure (only the positive literal appears), B is pure (only negative), C is impure. If a sentence has a model, it has a model with pure symbols assigned so as to make their literals true, because that can never make a clause false. Clauses already known true in the model so far can be ignored when determining purity: if the model contains $B{=}\text{false}$, then $(\neg B\vee\neg C)$ is already true and C becomes pure (it appears only in $(C\vee A)$).
3. **Unit clause heuristic.** A **unit clause** was defined as a clause with just one literal; in DPLL it also means clauses in which all literals but one are already assigned false by the model. If the model contains $B{=}\text{false}$, then $(B\vee\neg C)$ becomes a unit clause equivalent to $(\text{False}\vee\neg C)$, i.e. $\neg C$, so C must be set to false. The heuristic assigns all such symbols before branching on the remainder. One important consequence: any attempt to prove (by refutation) a literal already in the KB will succeed immediately (Exercise 7.16). Assigning one unit clause can create another — when C is set false, $(C\vee A)$ becomes a unit clause forcing A true — and this "cascade" of forced assignments is **unit propagation**. It resembles forward chaining with Horn clauses; indeed if the CNF contains only Horn clauses, DPLL essentially replicates forward chaining (Exercise 7.17).

```
function DPLL-SATISFIABLE?(s) returns true or false
  inputs: s, a sentence in propositional logic
  clauses ← the set of clauses in the CNF representation of s
  symbols ← a list of the proposition symbols in s
  return DPLL(clauses, symbols, {})

function DPLL(clauses, symbols, model) returns true or false
  if every clause in clauses is true in model then return true
  if some clause in clauses is false in model then return false
  P, value ← FIND-PURE-SYMBOL(symbols, clauses, model)
  if P is non-null then return DPLL(clauses, symbols − P, EXTEND(P, value, model))
  P, value ← FIND-UNIT-CLAUSE(clauses, model)
  if P is non-null then return DPLL(clauses, symbols − P, EXTEND(P, value, model))
  P ← FIRST(symbols); rest ← REST(symbols)
  return DPLL(clauses, rest, EXTEND(P, true, model)) or
         DPLL(clauses, rest, EXTEND(P, false, model))
```
(nguồn: 07_logical_agents.md, trang 251 = Figure 7.16)

`FIND-PURE-SYMBOL` and `FIND-UNIT-CLAUSE` each return a symbol (or null) and the truth value to assign; both operate over partial models. The figure gives "the essential skeleton" — not the data structures that make each step efficient, nor **clause learning, variable selection heuristics and randomized restarts**, with which DPLL is "one of the fastest satisfiability algorithms yet developed, despite its antiquity"; the **CHAFF** implementation solves hardware verification problems with **a million variables**.

#### 7.6.2 Local-search algorithms (p.251)

`HILL-CLIMBING` (p.112) and `SIMULATED-ANNEALING` (p.116) apply directly to satisfiability with the right evaluation function: since the goal is to satisfy every clause, **count the number of unsatisfied clauses** — exactly the measure used by `MIN-CONFLICTS` for CSPs (p.151). All these algorithms take steps in the space of **complete** assignments, flipping one symbol at a time; the space usually contains many local minima, so randomness is required, and much experimentation has gone into balancing greediness and randomness.

```
function WALKSAT(clauses, p, max-flips) returns a satisfying model or failure
  inputs: clauses, a set of clauses in propositional logic
          p, the probability of choosing to do a "random walk" move, typically around 0.5
          max-flips, number of flips allowed before giving up
  model ← a random assignment of true/false to the symbols in clauses
  for i = 1 to max-flips do
    if model satisfies clauses then return model
    clause ← a randomly selected clause from clauses that is false in model
    with probability p flip the value in model of a randomly selected symbol from clause
    else flip whichever symbol in clause maximizes the number of satisfied clauses
  return failure
```
(nguồn: 07_logical_agents.md, trang 252 = Figure 7.17; "many versions of the algorithm exist")

Each iteration picks an unsatisfied clause and a symbol in it to flip, choosing randomly between (1) a **min-conflicts** step minimising the number of unsatisfied clauses in the new state and (2) a **random walk** step picking the symbol randomly.

If `WALKSAT` returns a model, the sentence **is** satisfiable. If it returns failure we cannot tell whether the sentence is unsatisfiable or more time is needed. With `max-flips` set to infinity, `WALKSAT` will eventually return a model (if one exists) provided $p>0$, since some sequence of flips leads to a satisfying assignment and random-walk steps will eventually generate it; but with infinite `max-flips` and an **unsatisfiable** sentence, the algorithm **never terminates**. Hence local search is most useful when a solution is expected to exist (as in the problems of Chapters 3 and 5), and it **cannot always detect unsatisfiability**, which is required for deciding entailment. An agent cannot reliably use local search to prove a square safe in the wumpus world; instead it can say "I thought about it for an hour and couldn't come up with a possible world in which the square isn't safe". If local search is usually very fast at finding a model when one exists, the agent might be justified in assuming failure indicates unsatisfiability — "this isn't the same as a proof, of course, and the agent should think twice before staking its life on it".

#### 7.6.3 Hard satisfiability problems (p.253)

Easy problems can be solved by any old algorithm; interest is in hard ones. As seen in Chapter 5, n-queens — thought tricky for backtracking — is trivially easy for local search because solutions are densely distributed and any initial assignment has a solution nearby: n-queens is easy because it is **underconstrained**. In CNF, an underconstrained problem has relatively few clauses constraining the variables. The example random 3-CNF sentence with **five symbols and five clauses** has **16 of 32 possible assignments** as models, so on average two random guesses suffice. (Footnote: each clause contains three randomly selected distinct symbols, each negated with 50% probability.)

Hard problems live near the **constrained/unconstrained boundary**. Let m be the number of clauses and n the number of symbols. Figure 7.18(a) plots the probability that a random 3-CNF sentence is satisfiable as a function of the **clause/symbol ratio m/n** with n fixed at **50**: near 1 for small m/n, near 0 for large m/n, dropping fairly sharply around **m/n = 4.3** — the **critical point**, where sentences could be described as "nearly satisfiable" or "nearly unsatisfiable". Figure 7.18(b) plots runtime for DPLL and WALKSAT around this point (restricted to satisfiable problems), showing three things:

1. problems near the critical point are **much more difficult** than other random problems;
2. even on the hardest problems **DPLL is quite effective** — an average of a few thousand steps, compared with **250 ≈ 10^15** for truth-table enumeration;
3. **WALKSAT is much faster than DPLL** throughout the range.

These are results for randomly generated problems; real problems need not share their structure (proportions of positive/negative literals, densities of connections). Yet in practice WALKSAT and related algorithms are very good on real problems too, often as good as the best special-purpose algorithms, and problems with **thousands of symbols and millions of clauses** are routinely handled by solvers such as CHAFF — suggesting that some combination of min-conflicts and random walk provides a general-purpose capability for most situations requiring combinatorial reasoning.

### 7.7 Agents based on propositional logic (p.225)

Two kinds: agents using inference algorithms and a KB (like Figure 7.1), and agents evaluating logical expressions directly as **circuits**. Both are demonstrated in the wumpus world, and both "suffer from serious drawbacks".

#### 7.7.1 Finding pits and wumpuses using logical inference (p.254)

The agent's initial KB states the "physics": $\neg P_{1,1}$ and $\neg W_{1,1}$; for every square $[x,y]$ a sentence for how a breeze arises,

$$B_{x,y} \Leftrightarrow (P_{x,y+1}\vee P_{x,y-1}\vee P_{x+1,y}\vee P_{x-1,y}) \tag{7.1}$$

and one for how a stench arises,

$$S_{x,y} \Leftrightarrow (W_{x,y+1}\vee W_{x,y-1}\vee W_{x+1,y}\vee W_{x-1,y}) \tag{7.2}$$

Finally, that there is **exactly one wumpus**, in two parts. "At least one":

$$W_{1,1}\vee W_{1,2}\vee\dots\vee W_{4,3}\vee W_{4,4}$$

and "at most one": for any two squares, one of them must be wumpus-free, i.e. with n squares, $n(n-1)/2$ sentences such as $\neg W_{1,1}\vee\neg W_{1,2}$. For a 4×4 world this gives a total of **155 sentences containing 64 distinct symbols**.

```
function PL-WUMPUS-AGENT(percept) returns an action
  inputs: percept, a list, [stench, breeze, glitter]
  static: KB, a knowledge base, initially containing the "physics" of the wumpus world
          x, y, orientation, the agent's position (initially 1, 1) and orientation (initially right)
          visited, an array indicating which squares have been visited, initially false
          action, the agent's most recent action, initially null
          plan, an action sequence, initially empty
  update x, y, orientation, visited based on action
  if stench then TELL(KB, Sx,y) else TELL(KB, ¬Sx,y)
  if breeze then TELL(KB, Bx,y) else TELL(KB, ¬Bx,y)
  if glitter then action ← grab
  else if plan is nonempty then action ← POP(plan)
  else if for some fringe square [i,j],
          ASK(KB, (¬Pi,j ∧ ¬Wi,j)) is true or
          for some fringe square [i,j], ASK(KB, (Pi,j ∨ Wi,j)) is false then do
    plan ← A*-GRAPH-SEARCH(ROUTE-PROBLEM([x,y], orientation, [i,j], visited))
    action ← POP(plan)
  else action ← a randomly chosen move
  return action
```
(nguồn: 07_logical_agents.md, trang 255 = Figure 7.19)

The agent TELLs the KB each new breeze and stench percept (and updates ordinary program variables for position and visited squares), then chooses where to look among the **fringe squares** — those adjacent to already visited squares. A fringe square $[i,j]$ is **provably safe** if $(\neg P_{i,j}\wedge\neg W_{i,j})$ is entailed by the KB. The next best thing is a **possibly safe** square, for which the agent cannot prove that there is a pit or a wumpus, i.e. $(P_{i,j}\vee W_{i,j})$ is **not** entailed. `ROUTE-PROBLEM` constructs a search problem whose solution is a sequence of actions from [x,y] to [i,j] through only previously visited squares.

The entailment computation in ASK can use any method described earlier. `TT-ENTAILS?` is obviously impractical since it would enumerate **$2^{64}$** rows. **DPLL performs the required inferences in a few milliseconds**, thanks mainly to unit propagation. `WALKSAT` can also be used, with the usual caveats about incompleteness: in wumpus worlds, failures to find a model given **10,000 flips** invariably correspond to unsatisfiability, so no errors are likely from incompleteness.

`PL-WUMPUS-AGENT` works quite well in a small wumpus world, but there is "something deeply unsatisfying" about the KB: it needs "physics" sentences (7.1) and (7.2) for **every single square**, so the larger the environment the larger the initial KB. We would prefer just two sentences saying how breezes and stenches arise in **all** squares — beyond the powers of propositional logic, but easy in the more expressive language of the next chapter.

#### 7.7.2 Keeping track of location and orientation (p.256)

The program in Figure 7.19 "cheats" by keeping location outside the KB instead of using logical reasoning. Doing it properly needs propositions for location. The first inclination, a symbol such as $L_{1,1}$ for "the agent is in [1,1]", fails: with sentences like

$$L_{1,1}\wedge FacingRight\wedge Forward \Rightarrow L_{2,1}$$

the KB would entail both $L_{1,1}$ (original location) and $L_{2,1}$ (new location) after moving forward — yet both cannot be true. Location propositions must refer to **two different times**: $L^1_{1,1}$ means the agent is in [1,1] at time 1, $L^2_{2,1}$ that it is in [2,1] at time 2, and orientation and action propositions must also depend on time. The correct sentence is

$$L^t_{1,1}\wedge FacingRight^t\wedge Forward^t \Rightarrow L^{t+1}_{2,1}$$

and so on. Building a complete and correct KB for everything in the wumpus world is tricky (deferred to Chapter 10); the point here is that the initial KB contains such sentences for **every time t** as well as every location — for every t and [x,y] a sentence of the form

$$L^t_{x,y}\wedge Orientation^t\wedge Action^t \Rightarrow L^{t+1}_{x',y'}. \tag{7.3}$$

Even with an upper limit of **100** time steps this yields **tens of thousands** of sentences, and the same problem arises if sentences are added "as needed" for each new time step. This proliferation makes the KB unreadable for a human, though fast propositional solvers still handle the 4×4 wumpus world with ease (they reach their limit at around **100×100**). Circuit-based agents offer a partial solution; the full solution waits for first-order logic (Chapter 8).

#### 7.7.3 Circuit-based agents (p.256)

A **circuit-based agent** is a particular kind of reflex agent with state (Chapter 2): percepts are inputs to a **sequential circuit** — a network of **gates**, each implementing a logical connective, and **registers**, each storing the truth value of a single proposition. Outputs are registers corresponding to actions (e.g. the `Grab` output is true if the agent wants to grab; connecting the `Glitter` input directly to `Grab` makes the agent grab the gold whenever it sees it — Figure 7.20). Circuits are evaluated in a **dataflow** fashion: at each time step the inputs are set and signals propagate; whenever a gate has all its inputs it produces an output. This is closely related to forward chaining in an AND-OR graph (Figure 7.15(b)).

Circuits handle **time** more satisfactorily than propositional inference-based agents because the value stored in each register gives the truth value of the corresponding symbol **at the current time t**, rather than needing a different copy per time step. E.g. an `Alive` register corresponds to the symbol $Alive^t$, so on each step it refers to a different proposition. The agent's internal state (memory) is maintained by connecting the output of a register back into the circuit through a **delay line**, which delivers the value at the previous time step. The value for `Alive` is the conjunction of the negation of `Scream` and the delayed value of `Alive`:

$$Alive^t \Leftrightarrow (\neg Scream^t \wedge Alive^{t-1}) \tag{7.4}$$

i.e. the wumpus is alive at t iff there was no scream perceived at t (from a scream at t−1) and it was alive at t−1. With `Alive` initialised to true, it stays true until a scream, whereupon it becomes false and stays false.

Location is handled similarly: an $L_{x,y}$ register for each x and y, true if the agent is at [x,y]. The circuit setting $L_{1,1}$ is more complicated than the one for `Alive`: the agent is at [1,1] at time t if (a) it was there at t−1 and either didn't move forward or tried but bumped into a wall; or (b) it was at [1,2] facing down and moved forward; or (c) it was at [2,1] facing left and moved forward:

$$
L^t_{1,1} \Leftrightarrow \big(L^{t-1}_{1,1}\wedge(\neg Forward^t\vee Bump^t)\big)
\vee\big(L^{t-1}_{1,2}\wedge FacingDown^{t-1}\wedge Forward^t\big)
\vee\big(L^{t-1}_{2,1}\wedge FacingLeft^{t-1}\wedge Forward^t\big)
\tag{7.5}
$$

Figure 7.21 shows the circuit for $L_{1,1}$; every location register has a similar circuit attached (Exercise 7.13(b) asks for the orientation propositions).

These circuits maintain the correct truth values for `Alive` and $L_{x,y}$ at all times, but those propositions are unusual in that their correct values can **always** be ascertained. Consider instead $B_{4,4}$: "[4,4] is breezy" — its truth value is fixed, but the agent cannot learn it until it has visited [4,4] (or deduced an adjacent pit). Propositional and first-order logic represent **true, false and unknown** automatically, but circuits do not: the register must hold some value, possibly wrong, even before the truth is discovered — "we need to represent three possible states (known true, known false, or unknown) and we only have one bit to do it with".

The solution: **two bits instead of one**. $B_{4,4}$ is represented by two registers, $K(B_{4,4})$ and $K(\neg B_{4,4})$, where K stands for "known" (these are still just symbols with complicated names, even though they look like structured expressions). When both are false, the truth value of $B_{4,4}$ is **unknown**; if both are true, "there's a bug in the knowledge base!". Whenever $B_{4,4}$ would be used in the circuit, $K(B_{4,4})$ is used instead; whenever $\neg B_{4,4}$ would be used, $K(\neg B_{4,4})$ is used. In general each potentially indeterminate proposition is represented by two **knowledge propositions** stating whether the underlying proposition is known true and known false.

Whereas $B_{4,4}$ has a fixed truth value, $K(B_{4,4})$ and $K(\neg B_{4,4})$ **change** as the agent finds out more: $K(B_{4,4})$ starts false and becomes true as soon as $B_{4,4}$ can be determined to be true — when the agent is in [4,4] and detects a breeze — and stays true thereafter:

$$K(B_{4,4})^t \Leftrightarrow K(B_{4,4})^{t-1}\vee(L^t_{4,4}\wedge Breeze^t) \tag{7.6}$$

A similar equation can be written for $K(\neg B_{4,4})$. Knowing about breezy squares makes pits tractable: **the absence of a pit in a square can be ascertained if and only if one of the neighbouring squares is known not to be breezy**, e.g.

$$K(\neg P_{1,1})^t \Leftrightarrow K(\neg B_{1,2})^t\vee K(\neg B_{2,1})^t \tag{7.7}$$

and **determining that there is a pit is more difficult — there must be a breeze in an adjacent square that cannot be accounted for by another pit**, e.g.

$$
K(P_{1,1})^t \Leftrightarrow \big(K(B_{1,2})^t\wedge K(\neg P_{2,2})^t\wedge K(\neg P_{1,3})^t\big)
\vee\big(K(B_{2,1})^t\wedge K(\neg P_{2,2})^t\wedge K(\neg P_{3,1})^t\big)
\tag{7.8}
$$

> Ghi chú của người biên soạn (ngoài nguồn): công thức (7.3) và (7.7)–(7.8) bị mất/hỏng ký tự trong bản trích xuất; dạng trên được khôi phục **theo đúng mô tả bằng lời** trong sách (tr. 229–230). Các công thức (7.4), (7.5), (7.6), (7.9) khôi phục được gần như nguyên văn từ các ký tự còn lại.

While the pit circuits are "somewhat hairy", they have only a **constant number of gates for each square** — essential for scaling. This is really a property of the wumpus world: an environment exhibits **locality** if the truth of each proposition of interest can be determined by looking only at a constant number of other propositions. Locality is very sensitive to the precise "physics": the **minesweeper** domain (Exercise 7.11) is **nonlocal**, because determining that a mine is in a given square can involve looking at squares arbitrarily far away; for nonlocal domains circuit-based agents are not always practical.

**Acyclicity.** A circuit is **acyclic** if every path connecting the output of a register back to its input has an intervening delay element. All circuits must be acyclic "because cyclic circuits, as physical devices, do not work! They can go into unstable oscillations resulting in undefined values." Consider augmenting (7.6):

$$
K(B_{4,4})^t \Leftrightarrow K(B_{4,4})^{t-1}\vee(L^t_{4,4}\wedge Breeze^t)\vee K(P_{3,4})^t\vee K(P_{4,3})^t \tag{7.9}
$$

The extra disjuncts let the agent determine breeziness from the known presence of adjacent pits, which seems reasonable — but then breeziness depends on adjacent pits and pits depend on adjacent breeziness through equations such as (7.8), so the complete circuit contains **cycles**. The difficulty is not that (7.9) is incorrect, but that the interlocking dependencies cannot be resolved by simply propagating truth values in a Boolean circuit. The acyclic version using (7.6) — determining breeziness only from direct observation — is **incomplete**: at some points the circuit agent may know less than an inference-based agent using a complete procedure. If there is a breeze in [1,1], the inference-based agent can conclude there is also a breeze in [2,2], whereas the acyclic circuit agent using (7.6) cannot. A complete circuit can be built — sequential circuits can emulate any digital computer — but it would be significantly more complex.

#### 7.7.4 A comparison (p.260)

The inference-based and circuit-based agents represent the **declarative** and **procedural** extremes:

| Dimension | Inference-based agent | Circuit-based agent |
|---|---|---|
| **Conciseness** | Needs a copy of its knowledge for every time step | Refers only to the current and previous time step; no per-time copies |
| **Computational efficiency** | Worst case exponential in the number of symbols (though DPLL was very quick in practice) | Evaluating a circuit takes time linear in the size of the circuit (or linear in its depth as a physical device) |
| **Completeness** | Complete inference can derive every entailed sentence; remembers every percept and, implicitly or explicitly, everything that follows from them | Incomplete: the acyclicity restriction, and a complete circuit could be exponentially larger than the KB (else entailment would be solvable in less than exponential time); it also forgets previous percepts, remembering only individual register values, so after the first percept $P_{1,2}$ and $P_{2,1}$ remain individually unknown and $B_{2,2}$ cannot be concluded |
| **Ease of construction** | "This author found it much easier to state the 'physics' declaratively" | Devising small, acyclic, not-too-incomplete circuits for direct detection of pits "seemed quite difficult" |

Both need copies of the "physics" per square and so do not scale; in environments with many objects related in complex ways the number of propositions "will swamp any propositional agent", requiring first-order logic (Chapter 13 cross-reference as printed). Both are also poorly suited to finding a path to a nearby safe square — which is why `PL-WUMPUS-AGENT` falls back on a search algorithm.

The trade-off conclusion: when the connection between percepts and actions is simple — as between `Glitter` and `Grab` — a circuit seems optimal; for more complex connections the declarative approach may be better (in chess the declarative rules are concise and easily encoded in first-order logic, while a circuit computing moves from board states would be unimaginably vast). The animal kingdom shows different points on these trade-offs: lower animals with simple nervous systems are probably circuit-based, higher animals including humans seem to perform inference on explicit representations, and humans also have circuits for reflexes and perhaps **compile** declarative representations into circuits when inferences become routine — so a hybrid design can have the best of both worlds.

### 7.8 Summary (p.261)

The book's ten points: agents need knowledge to reach good decisions; knowledge is contained as sentences in a knowledge representation language stored in a KB; a knowledge-based agent = KB + inference mechanism, storing sentences, inferring new ones and using them to decide actions; a representation language is defined by **syntax** (structure) and **semantics** (truth in each possible world/model); **entailment** is central — α entails β iff β is true in all worlds where α is true, equivalently $(\alpha\Rightarrow\beta)$ is valid or $(\alpha\wedge\neg\beta)$ is unsatisfiable; **inference** derives new sentences from old, **sound** algorithms derive only entailed sentences, **complete** algorithms derive all of them; propositional logic is a very simple language of proposition symbols and connectives handling propositions known true, known false or completely unknown; the set of possible models is finite so entailment can be checked by enumeration, with efficient model-checking algorithms (backtracking, local search); inference rules are patterns of sound inference for finding proofs, resolution yields a complete algorithm for CNF KBs, and forward/backward chaining are natural for Horn form; two kinds of agents can be built (inference-based and circuit-based); and propositional logic is reasonably effective for certain tasks but **does not scale** to unbounded environments because it lacks the expressive power to deal concisely with time, space, and universal patterns of relationships among objects.

## Số liệu & dữ kiện (Numbers & facts)

| Item | Value | Source (PDF p.) |
|---|---|---|
| Wumpus performance: gold / death / per action / arrow | +1000 / −1000 / −1 / −10 | 226 |
| Wumpus grid | 4×4; start [1,1] facing right | 226 |
| Pit probability per non-start square | 0.2 | 226 |
| Utterly unfair environments | about 21% | 227 |
| Number of sensors | five, one bit each | 227 |
| Possible models in the Figure 7.5 example | $2^3 = 8$; KB true in 3 | 231 |
| Proposition symbols in the wumpus KB example | seven ($B_{1,1},B_{2,1},P_{1,1},P_{1,2},P_{2,1},P_{2,2},P_{3,1}$) → 128 models, 3 true | 237–238 |
| `TT-ENTAILS?` complexity | time $O(2^n)$, space $O(n)$ | 238 |
| Propositional entailment complexity | co-NP-complete; satisfiability NP-complete (first problem proved NP-complete) | 239, 264 |
| Connectives / equivalences listed | 5; 12 (Figure 7.11) | 233, 239 |
| Wumpus agent KB size (4×4) | 155 sentences, 64 distinct symbols | 255 |
| Rows a truth table over 64 symbols would need | $2^{64}$ | 255 |
| WALKSAT flips before declaring failure (wumpus) | 10,000 | 255 |
| Time steps used in the location example | upper limit of 100 → tens of thousands of sentences | 256 |
| Propositional solvers' limit on the wumpus world | around 100×100 | 256 |
| Random 3-CNF example | 5 symbols, 5 clauses → 16 of 32 assignments are models | 253 |
| Critical clause/symbol ratio (3-CNF, n = 50) | about 4.3 | 253 |
| DPLL steps on hardest random problems | a few thousand, vs **250 ≈ 10^15** for truth-table enumeration | 253 |
| Experimental phase transition (large random 3-SAT) | about 4.24 (Crawford and Auton 1993) | 264 |
| Proven bounds on the 3-SAT threshold | [3.003, 4.598] | 264 |
| Schöning's randomised GSAT bound | worst-case expected runtime $1.333^n$ | 264 |
| WALKSAT random-walk probability p | typically around 0.5 | 252 |
| CHAFF scale | hardware verification problems with a million variables | 251 |
| CHAFF / DPLL lineage | Davis–Putnam 1960; DPLL Davis, Logemann & Loveland 1962 | 250, 264 |
| Resolution rule / completeness | J. A. Robinson (1965) | 264 |
| Horn form | Alfred Horn (1951); CNF described by Schröder (1877) | 263 |
| Linear-time forward chaining | Dowling and Gallier (1984) | 264 |
| GSAT | Gu (1989); Selman et al. (1992) | 264 |
| WALKSAT attribution | Selman et al. (1996) | 264 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **"Follows from" must be made precise.** The intuitive requirement that inference "should not just make things up" is formalised as entailment; without it TELL/ASK are arbitrary (p.195).
2. **Truth tables are exponential.** `TT-ENTAILS?` is sound and complete but $O(2^n)$; with 64 symbols the wumpus world needs $2^{64}$ rows, so truth-table inference is "obviously impractical" (p.238, p.255).
3. **Every known propositional inference algorithm is exponential in the worst case**, and this is expected because entailment is co-NP-complete (p.239).
4. **Implication is not causation.** Any implication with a false antecedent is true; $\Rightarrow$ requires no relevance between P and Q (p.236).
5. **$\vee$ is inclusive.** Exclusive or is a different connective ($\veebar$/$\oplus$) with no consensus symbol (p.236).
6. **Biconditionals, not implications, for the wumpus physics.** The one-way implication is true in the wumpus world but incomplete: it does not rule out a pit with no breeze (p.236).
7. **Parentheses rules are strict.** $A\Rightarrow B\Rightarrow C$ is not allowed (the readings differ); $A\wedge B\wedge C$ is allowed because the readings agree (p.235).
8. **Resolution cannot enumerate consequences** — it is only **refutation complete**: from A it cannot generate $A\vee B$, though it can decide whether $A\vee B$ is true (p.243).
9. **Pointless resolvents.** Any clause containing complementary literals is equivalent to True and can be discarded (p.246).
10. **Forward chaining must avoid loops.** Implications such as $P\Rightarrow Q$ and $Q\Rightarrow P$ would cycle; the `inferred` table prevents redundant work and infinite loops (p.248).
11. **WALKSAT failure is not a proof of unsatisfiability**, and with `max-flips` = ∞ on an unsatisfiable sentence it never terminates (p.252). Local search "cannot always detect unsatisfiability, which is required for deciding entailment" (p.252).
12. **Random-problem results do not transfer automatically.** Real problems need not have the structure of random 3-CNF, though in practice WALKSAT-type algorithms do well (p.253).
13. **Propositional logic does not scale.** "Physics" must be restated per square, and time-indexed location sentences proliferate to tens of thousands; solvers reach their limit around 100×100 (p.255–256).
14. **The plain `PL-WUMPUS-AGENT` "cheats"** by keeping location/orientation outside the KB (p.256, footnote 13).
15. **Circuits cannot represent "unknown" with one bit**, and both $K(B)$ and $K(\neg B)$ true signals a bug in the KB (p.229).
16. **Cyclic circuits do not work** — unstable oscillations give undefined values; the acyclic fix costs completeness (p.230–231).
17. **Locality is not universal.** Minesweeper is nonlocal (distant squares can be relevant), so circuit-based agents are not always practical (p.230; Exercise 7.11, and Minesweeper's NP-completeness per Kaye 2000, p.264).
18. **OCR damage in the raw source.** The extracted text loses most logical symbols (e.g. `1P2,2` for $\neg P_{2,2}$, `V` for $\vee$, `A` for $\wedge$, `+` for $\Rightarrow$, `%`/`H` for $\Leftrightarrow$, `t`/`+-`/`+` for assignment, `h` for $\wedge$, `~` for $\neg$). Figure 7.8's table appears as a flattened column dump (`true true false false …`) and was reassembled by matching the five columns to the standard table implied by the surrounding prose; Figure 7.9's 128-row table is represented above only by its three KB-true rows; Figure 7.11's equivalences were restored from the mangled operator glyphs by their printed names (commutativity, De Morgan, …). Equations (7.3) and (7.7)–(7.8) were lost in extraction and are reconstructed from the accompanying prose (flagged inline above). Raw artefacts also include "wc learn" for "we learn", "sotisfiability" for "satisfiability", "prlopositional" for "propositional", "Minesweeper"/"~i~lomac~~~" for Diplomacy, "Due" for True, and "Chapter 13" printed where first-order logic (Chapter 8) is meant in the comparison table on p.231.

## Nguồn gốc (Provenance)

- Primary: `raw/book/chapters/07_logical_agents.md` — Chapter 7, PDF pages 223–268 (book pages 194–239), extracted from the AIMA 2nd-edition PDF (1112 pp.).
- Running heads used to fix section pages: `Section 7.1. Knowledge-Based Agents 195` (PDF 224), `Section 7.2. The Wumpus World 197` (PDF 226), `Section 7.3. Logic 201` (PDF 230), `Section 7.4. Propositional Logic: A Very Simple Logic 205` (PDF 234), `Section 7.5. Reasoning Patterns in Propositional Logic 211` (PDF 240), `Section 7.6. Effective propositional inference 221` (PDF 250), `Section 7.7. Agents Based on Propositional Logic 225` (PDF 254), `Section 7.8. Summary 233` (PDF 262), `BIBLIOGRAPHICAL AND HISTORICAL NOTES` (PDF 262), exercises 7.1–7.17 (PDF 265–268).
- Figures: 7.1 `KB-AGENT` (PDF 225), 7.2 sample wumpus world (PDF 227), 7.3 first step (PDF 228), 7.4 later stages (PDF 229), 7.5 possible models (PDF 231), 7.6 sentences/world correspondence (PDF 232), 7.7 BNF grammar (PDF 234), 7.8 truth tables (PDF 236), 7.9 KB truth table (PDF 238), 7.10 `TT-ENTAILS?` (PDF 238), 7.11 equivalences (PDF 239), 7.12 `PL-RESOLUTION` (PDF 245), 7.13 partial resolution (PDF 245), 7.14 `PL-FC-ENTAILS?` (PDF 248), 7.15 Horn KB and AND-OR graph (PDF 249), 7.16 DPLL (PDF 251), 7.17 `WALKSAT` (PDF 252), 7.18 satisfiability/runtime graphs (PDF 254), 7.19 `PL-WUMPUS-AGENT` (PDF 255), 7.20 circuit for grab / Alive (PDF 257), 7.21 circuit for $L_{1,1}$ (PDF 258).
- All page references in this file are PDF page numbers; book page = PDF page − 29.

## Chủ đề liên quan (Related)

- [02_intelligent_agents.md](02_intelligent_agents.md) — agent types (reflex with state), PEAS, partially observable environments, knowledge level vs implementation level.
- [03_solving_problems_by_searching.md](03_solving_problems_by_searching.md) — proofs as search problems; `BACKTRACKING-SEARCH`, `A*-GRAPH-SEARCH` used by `PL-WUMPUS-AGENT`.
- [05_constraint_satisfaction.md](05_constraint_satisfaction.md) — CSPs as satisfiability; `BACKTRACKING-SEARCH` and `MIN-CONFLICTS` which DPLL and WALKSAT resemble.
- [08_first_order_logic.md](08_first_order_logic.md) — the more expressive language that removes the per-square and per-time proliferation.
- [09_inference_fol.md](09_inference_fol.md) — resolution and forward/backward chaining generalised to first-order logic; logic programming.
- [10_knowledge_representation.md](10_knowledge_representation.md) — full treatment of time and change (successor-state axioms), nonmonotonic logics (Section 10.7).
- [13_uncertainty.md](13_uncertainty.md) — representing the uncertainty that logic cannot handle.
- `14_probabilistic_reasoning.md` — fuzzy logic as degrees of truth, probabilistic inference (Chapter 14).
- `18_learning_from_observations.md` — learning general rules that ground the KB in experience (Chapter 18).
- `25_robotics.md` — Brooks' subsumption/circuit-based robot control (Chapter 25).

> Ghi chú của người biên soạn (ngoài nguồn): tại thời điểm biên soạn, các chương 14–27 chưa có file topic trong thư mục `topics/`; chúng được tham chiếu bằng tên chương/file dự kiến thay vì liên kết để tránh link hỏng.
