---
source: AIMA 2nd edition, Chapter 9 "Inference in First-Order Logic", PDF pp.301-348 (book pp.272-319); raw file 09_inference_fol.md
topics: [first-order inference, universal instantiation, existential instantiation, propositionalization, unification, most general unifier, generalized modus ponens, forward chaining, backward chaining, logic programming, Prolog, resolution, CNF, skolemization, factoring, paramodulation, resolution strategies, theorem provers]
last_processed: 2026-12-09
---

# Chương 9 — Inference in First-Order Logic (Suy diễn trong logic bậc nhất)

## Bản đồ tiết mục (Section map)

Page numbers are **PDF pages** (book page = PDF page − 29). The book prints numbers only for sections 9.1–9.6; the third-level numbers below (9.1.1, 9.2.2, 9.5.8 …) are assigned by this digest in reading order, and the heading text itself is quoted as printed.

| # | Section / heading (as printed) | One-line summary | PDF p. | Book p. |
|---|---|---|---|---|
| — | Chapter 9 opening: "In which we define effective procedures for answering questions posed in first-order logic" | Roadmap: quantifier rules → unification → forward chaining, backward chaining, resolution | 301 | 272 |
| 9.1 | Propositional vs. First-Order Inference | Instantiation rules, then reduce FOL inference to propositional inference | 301 | 272 |
| 9.1.1 | Inference rules for quantifiers | Universal Instantiation (UI) and Existential Instantiation (EI); Skolem constants; inferential equivalence | 302 | 273 |
| 9.1.2 | Reduction to propositional inference | Propositionalization, Herbrand's theorem, semidecidability (Turing 1936, Church 1936) | 303–304 | 274–275 |
| 9.2 | Unification and Lifting | Replace blind instantiation by finding the substitution an inference actually needs | 304 | 275 |
| 9.2.1 | A first-order inference rule | Generalized Modus Ponens, its soundness proof, and "lifting" | 304–305 | 275–276 |
| 9.2.2 | Unification | UNIFY, standardizing apart, most general unifier, occur check, Figure 9.1 | 305–307 | 276–278 |
| 9.2.3 | Storage and retrieval | STORE/FETCH, predicate indexing, subsumption lattice (Figure 9.2), $O(2^n)$ index blow-up | 307–309 | 278–280 |
| 9.3 | Forward Chaining | Definite clauses in FOL, FOL-FC-ASK, then efficiency | 309 | 280 |
| 9.3.1 | First-order definite clauses | Disjunctions with exactly one positive literal; Datalog = function-free; the crime example | 309–310 | 280–281 |
| 9.3.2 | A simple forward-chaining algorithm | FOL-FC-ASK (Figure 9.3), worked trace, proof tree (Figure 9.4), soundness/completeness, fixed point | 310–312 | 281–283 |
| 9.3.3 | Efficient forward chaining | Three complexity sources; pattern matching | 312 | 283 |
| 9.3.4 | Matching rules against known facts | Conjunct ordering (NP-hard), CSP equivalence, data complexity, tree-structured CSPs, Figure 9.5 | 312–314 | 283–285 |
| 9.3.5 | Incremental forward chaining | Only rules with a premise unified by a fact new at $t-1$; rete network; production systems | 314–315 | 285–286 |
| 9.3.6 | Irrelevant facts | Goal-directedness; magic sets rewriting | 315–316 | 286–287 |
| 9.4 | Backward Chaining | Work backwards from the goal; logic programming | 316 | 287 |
| 9.4.1 | A backward chaining algorithm | FOL-BC-ASK (Figure 9.6), COMPOSE, proof tree (Figure 9.7), depth-first consequences | 316–318 | 287–289 |
| 9.4.2 | Logic programming | Kowalski's "Algorithm = Logic + Control"; Prolog syntax; the five departures from logic | 318–319 | 289–290 |
| 9.4.3 | Efficient implementation of logic programs | Choice points, logic variables, the trail, WAM, compiled APPEND (Figure 9.8), OR/AND-parallelism | 319–321 | 290–292 |
| 9.4.4 | Redundant inference and infinite loops | The path program loops; 877 vs. 62 inferences; memoization; tabled logic programming | 321–323 | 292–294 |
| 9.4.5 | Constraint logic programming | CLP constrains instead of binds; triangle(3,4,Z) gives $7 \geq Z \geq 1$; metarules (MRS) | 323–324 | 294–295 |
| 9.5 | Resolution | Refutation-complete inference for full FOL | 324 | 295 |
| 9.5.1 | Conjunctive normal form for first-order logic | Six-step CNF conversion, skolemization, skolem functions | 324–326 | 295–297 |
| 9.5.2 | The resolution inference rule | Binary resolution, complementary literals, factoring, completeness of the combination | 326 | 297 |
| 9.5.3 | Example proofs | Crime proof (Figure 9.11) and Curiosity/Tuna proof (Figure 9.12); answer literals and nonconstructive proofs | 326–329 | 297–300 |
| 9.5.4 | Completeness of resolution | Herbrand universe, saturation, Herbrand base, Herbrand's theorem, lifting lemma, Figure 9.13 | 329–332 | 300–303 |
| 9.5.5 | Dealing with equality | Three approaches: axiomatize, demodulation/paramodulation, equational unification | 332–333 | 303–304 |
| 9.5.6 | Resolution strategies | Unit preference, unit resolution, set of support, input resolution, linear resolution, subsumption | 333–335 | 304–306 |
| 9.5.7 | Theorem provers | OTTER vs. logic programming; the four-part problem division | 335 | 306 |
| 9.5.8 | Design of a theorem prover | OTTER's best-first "lightest clause" loop (Figure 9.14) | 335–336 | 306–307 |
| 9.5.9 | Extending Prolog | PTTP's five changes: occur check, iterative deepening, negative literals, locking, linear input resolution | 336–337 | 307–308 |
| 9.5.10 | Theorem provers as assistants | Proof-checker, Socratic reasoner (ONTIC) | 336–337 | 308 |
| 9.5.11 | Practical uses of theorem provers | SAM, AURA, Boyer-Moore, OTTER/EQP and Robbins algebra, verification and synthesis, SPIN | 338 | 309 |
| 9.6 | Summary | Eleven summary points | 339–340 | 310–311 |
| — | Bibliographical and historical notes | Aristotle's syllogisms, Frege, Gentzen/Jaśkowski, Skolem, Herbrand, Gödel, Robinson 1965, resolution descendants | 339–344 | 310–315 |
| — | Exercises 9.1–9.21 | UI/EI soundness, Existential Introduction, MGUs, subsumption lattices, indexing, 3-SAT as one clause, Prolog sorting/rewrite rules, head-of-a-horse proof, the two quantifier sentences (A) and (B) | 344–348 | 315–319 |

## Tóm tắt (Summary)

Chapter 9 makes first-order logic *usable*: it defines procedures that answer any answerable FOL question. Three families are developed. (1) **Instantiation + propositionalization**: UI and EI strip quantifiers and a complete propositional procedure finishes the job — correct but very slow, and only semidecidable because function symbols generate infinitely many ground terms. (2) **Lifted inference with Generalized Modus Ponens**: unification computes only the substitution an inference needs, and forward chaining / backward chaining apply GMP to definite clauses; these are complete for definite clauses, decidable (and polynomial) for Datalog, and underlie deductive databases, production systems, and Prolog. (3) **Resolution**: CNF conversion plus binary resolution plus factoring gives a refutation-complete procedure for full first-order logic, extended to equality by demodulation/paramodulation, and made efficient by control strategies (unit preference, set of support, input/linear resolution, subsumption) as embodied in OTTER and PTTP.

The intellectual backbone is unification and the most general unifier; the theoretical backbone is Herbrand's theorem plus the lifting lemma, which together prove that ground (propositional) completeness lifts to first-order completeness.

## Nội dung chi tiết (Detailed content)

### 9.1 From quantifier rules to propositionalization (PDF 301–304)

**Universal Instantiation (UI).** From $\forall x\ King(x) \wedge Greedy(x) \Rightarrow Evil(x)$ we may infer any instance with a ground term substituted for the variable: $King(John) \wedge Greedy(John) \Rightarrow Evil(John)$, $King(Richard) \wedge Greedy(Richard) \Rightarrow Evil(Richard)$, $King(Father(John)) \wedge Greedy(Father(John)) \Rightarrow Evil(Father(John))$. Formally, with $SUBST(\theta,\alpha)$ the result of applying substitution $\theta$ to sentence $\alpha$:

$$\frac{\forall v\ \alpha}{SUBST(\{v/g\},\ \alpha)}\quad\text{for any variable } v \text{ and ground term } g.$$

**Existential Instantiation (EI).** For any sentence $\alpha$, variable $v$, and constant symbol $k$ that does not appear elsewhere in the KB:

$$\frac{\exists v\ \alpha}{SUBST(\{v/k\},\ \alpha)}.$$

From $\exists x\ Crown(x) \wedge OnHead(x, John)$ infer $Crown(C1) \wedge OnHead(C1, John)$, provided $C1$ is new: "the existential sentence says there is some object satisfying a condition, and the instantiation process is just giving a name to that object". The mathematical illustration: having discovered a number a little bigger than 2.71828 satisfying $d(x^y)/dy = x^y$ for $x$, we may name it $e$ but must not name it $\pi$. The new name is a **Skolem constant**; EI is a special case of skolemization (9.5.1). Unlike UI, EI is applied **once**, after which the existential sentence can be discarded: after adding $Kill(Murderer, Victim)$ we no longer need $\exists x\ Kill(x, Victim)$. The new KB is not logically equivalent but is **inferentially equivalent** — satisfiable exactly when the original is. (Footnote 1: substitutions replace a variable with a *term*, a piece of syntax, whereas interpretations map variables to objects in the domain; do not confuse the two.)

**Propositionalization.** Replace each universally quantified sentence by the set of all its instantiations over the ground terms of the KB vocabulary, discard the quantifier, then treat ground atoms as proposition symbols and run any complete propositional algorithm. With KB $\{\forall x\ King(x) \wedge Greedy(x) \Rightarrow Evil(x),\ King(John),\ Greedy(John),\ Brother(Richard,John)\}$ and substitutions $\{x/John\}, \{x/Richard\}$ we obtain the two ground implications and conclude $Evil(John)$. Propositionalization can be made completely general — every FOL KB and query can be propositionalized preserving entailment — **but** with a function symbol the set of ground terms is infinite ($Father(Father(Father(John))), \ldots$). Herbrand's theorem (1930) rescues completeness: if a sentence is entailed there is a proof using only a finite subset, so generate instantiations by increasing term depth (constants, then depth 1, then depth 2, …) until a propositional proof appears. This is complete but we do not know *when* — if the sentence is not entailed the procedure may run forever, "very much like the halting problem for Turing machines" (Turing 1936, Church 1936). FOL entailment is **semidecidable**: algorithms say yes to every entailed sentence, but no algorithm also says no to every nonentailed sentence.

### 9.2 Unification and lifting (PDF 304–309)

**Generalized Modus Ponens (GMP).** The human-obvious step from $\forall x\ King(x) \wedge Greedy(x) \Rightarrow Evil(x)$, $King(John)$, $Greedy(John)$ to $Evil(John)$ is captured by one lifted rule. For atomic sentences $p_i$, $p_i'$ and $q$, where there is a substitution $\theta$ such that $SUBST(\theta,p_i') = SUBST(\theta,p_i)$ for all $i$:

$$\frac{p_1',\ \ldots,\ p_n',\quad (p_1 \wedge \ldots \wedge p_n \Rightarrow q)}{SUBST(\theta,\ q)}.$$

There are $n+1$ premises: the $n$ atomic sentences and one implication; the conclusion applies $\theta$ to the consequent. In the example $p_1' = King(John)$, $p_1 = King(x)$, $p_2' = Greedy(y)$, $p_2 = Greedy(x)$, $\theta = \{x/John, y/John\}$, $q = Evil(x)$, $SUBST(\theta,q) = Evil(John)$. Note that even when the KB contains $\forall y\ Greedy(y)$ rather than $Greedy(John)$, the substitution also has to bind the *KB* sentence's variable, hence $\{x/John, y/John\}$.

*Soundness.* For any sentence $p$ whose variables are universally quantified and any substitution $\theta$, $p \models SUBST(\theta,p)$ (same reason as UI). Hence from $p_i'$ we get $SUBST(\theta,p_1') \wedge \ldots \wedge SUBST(\theta,p_n')$, and from the implication we get $SUBST(\theta,p_1) \wedge \ldots \wedge SUBST(\theta,p_n) \Rightarrow SUBST(\theta,q)$; since GMP's $\theta$ makes $SUBST(\theta,p_i') = SUBST(\theta,p_i)$, the premises match and Modus Ponens yields $SUBST(\theta,q)$.

GMP is a **lifted** version of Modus Ponens: it raises the rule from propositional to first-order logic, and the rest of the chapter lifts forward chaining, backward chaining and resolution the same way. The key advantage over propositionalization is that lifted rules "make only those substitutions which are required to allow particular inferences to proceed". GMP is in one sense *less* general than Modus Ponens (which allows any single $\alpha$ on the left of an implication, whereas GMP demands a conjunction of atomic sentences) and generalized in that it allows any number of $p_i'$.

**Unification.** Lifted rules need substitutions that make expressions identical. $UNIFY(x,y) = \theta$ where $SUBST(\theta,x) = SUBST(\theta,y)$. Examples around the query $Knows(John,x)$ ("whom does John know?"):

| Unification attempted | Result |
|---|---|
| $UNIFY(Knows(John,x),\ Knows(John,Jane))$ | $\{x/Jane\}$ |
| $UNIFY(Knows(John,x),\ Knows(y,Bill))$ | $\{x/Bill,\ y/John\}$ |
| $UNIFY(Knows(John,x),\ Knows(y,Mother(y)))$ | $\{y/John,\ x/Mother(John)\}$ |
| $UNIFY(Knows(John,x),\ Knows(x,Elizabeth))$ | *fail* — $x$ cannot be John and Elizabeth |
| $UNIFY(Knows(John,x),\ Knows(z17,Elizabeth))$ after **standardizing apart** | $\{x/Elizabeth,\ z17/John\}$ |

The fourth failure is an artifact of shared variable names: $Knows(x,Elizabeth)$ means "everyone knows Elizabeth", so John must know her. **Standardizing apart** renames the variables of one sentence to avoid clashes. A second complication: there may be several unifiers — $UNIFY(Knows(John,x), Knows(y,z))$ could return $\{y/John, x/z\}$ (giving $Knows(John,z)$) or $\{y/John, z/John, x/John\}$ (giving $Knows(John,John)$); the first is **more general** because it places fewer restrictions and the second is obtainable from it by an extra substitution $\{z/John\}$. For every unifiable pair there is a single **most general unifier (MGU)**, unique up to renaming of variables: here $\{y/John, x/z\}$.

**SUBST.** The book's notation: $SUBST(\theta,\alpha)$ is "the result of applying the substitution $\theta$ to the sentence $\alpha$" (introduced in 8.3), where a substitution is a set of variable/term pairs (a binding list) and application replaces each free occurrence of a variable by its term, recursively through compound terms and literals. Two book facts fix its behaviour: $p \models SUBST(\theta,p)$ for universally quantified $p$ (used in the GMP soundness proof), and composition is defined by $SUBST(COMPOSE(\theta_1,\theta_2), p) = SUBST(\theta_2, SUBST(\theta_1, p))$. [KHÔNG RÕ: the book does not print a SUBST algorithm; only this specification.]

> Ghi chú của người biên soạn (ngoài nguồn): a direct implementation of that specification, consistent with the two laws above and with UNIFY's use of $\theta$ as an accumulating binding list:
> ```
> function SUBST(θ, α) returns a new expression
>   if α is a variable then
>       if {α/val} ∈ θ then return SUBST(θ, val) else return α
>   else if α is a compound or list then
>       return rebuild α with SUBST(θ, ·) applied to every argument/element
>   else return α            // constants are unchanged
> ```

**The UNIFY algorithm (Figure 9.1, book p.278).** The book's pseudocode, re-set from the extraction:

```
function UNIFY(x, y, θ) returns a substitution to make x and y identical
  inputs: x, a variable, constant, list, or compound
          y, a variable, constant, list, or compound
          θ, the substitution built up so far (optional, defaults to empty)
  if θ = failure then return failure
  else if x = y then return θ
  else if VARIABLE?(x) then return UNIFY-VAR(x, y, θ)
  else if VARIABLE?(y) then return UNIFY-VAR(y, x, θ)
  else if COMPOUND?(x) and COMPOUND?(y) then
      return UNIFY(ARGS[x], ARGS[y], UNIFY(OP[x], OP[y], θ))
  else if LIST?(x) and LIST?(y) then
      return UNIFY(REST[x], REST[y], UNIFY(FIRST[x], FIRST[y], θ))
  else return failure

function UNIFY-VAR(var, x, θ) returns a substitution
  inputs: var, a variable
          x, any expression
          θ, the substitution built up so far
  if {var/val} ∈ θ then return UNIFY(val, x, θ)
  else if {x/val} ∈ θ then return UNIFY(var, val, θ)
  else if OCCUR-CHECK?(var, x) then return failure
  else return add {var/x} to θ
```

The process is simple: "recursively explore the two expressions simultaneously 'side by side,' building up a unifier along the way, but failing if two corresponding points in the structures do not match." For a compound $F(A,B)$, $OP$ picks out $F$ and $ARGS$ the argument list $(A,B)$; the substitution $\theta$ is carried along so later comparisons stay consistent with earlier bindings. The one expensive step is the **occur check**: when matching a variable against a complex term one must check whether the variable occurs inside it, because "no consistent unifier can be constructed" otherwise. The occur check makes UNIFY **quadratic** in the size of the expressions; some systems (including all logic-programming systems) omit it and "sometimes make unsound inferences as a result", while others use more complex **linear-time** algorithms (Martelli–Montanari 1976, Paterson–Wegman 1978, per the historical notes).

**COMPOSE.** $COMPOSE(\theta_1,\theta_2)$ is "the substitution whose effect is identical to the effect of applying each substitution in turn": $SUBST(COMPOSE(\theta_1,\theta_2),p) = SUBST(\theta_2, SUBST(\theta_1,p))$. Written as a set operation on binding lists, this is $\{\,var/t_2 \mid var/t_1 \in \theta_1,\ t_2 = SUBST(\theta_2,t_1)\,\} \cup \{\,var/t \in \theta_2 \mid var \text{ not bound by } \theta_1\,\}$ `[reconstructed: the book states only the SUBST law, not the set-level definition; the formula is the standard reading of "applying each substitution in turn"]`. In FOL-BC-ASK the current bindings $\theta$ are composed with the bindings $\theta'$ from unifying the goal with a clause head, giving the bindings for the recursive call.

**Storage and retrieval.** TELL/ASK rest on $STORE(s)$ and $FETCH(q)$, the latter returning all unifiers such that $q$ unifies with some stored sentence (finding all facts that unify with $Knows(John,x)$ is a $FETCH$). The simplest implementation keeps facts in one long list and calls $UNIFY(q,s)$ on each. **Predicate indexing** buckets facts by predicate symbol in a hash table (a hash table can be considered $O(1)$ for practical purposes). When one predicate has millions of facts (e.g. $Employs(x,y)$), index by predicate plus argument position (or several keys per fact), so that exactly the unifying facts are retrieved. For the fact $Employs(AIMA.org, Richard)$ the queries are $Employs(AIMA.org,Richard)$, $Employs(x,Richard)$, $Employs(AIMA.org,y)$, $Employs(x,y)$ — a **subsumption lattice** (Figure 9.2) in which the child of a node is obtained by a single substitution and "the 'highest' common descendant of any two nodes is the result of applying their most general unifier". A sentence with repeated constants ($Employs(John,John)$) gives a different lattice. A predicate with $n$ arguments yields $O(2^n)$ nodes `[OCR prints "0(2n)"; read as $O(2^n)$ from context]`, exponential again when function symbols and variables are allowed, so indexing policy (fixed keys versus adaptive) is a cost/benefit trade-off; for most AI systems efficient indexing is considered solved, for industrial databases it has received substantial technology development.

### 9.3 Forward chaining (PDF 309–316)

**First-order definite clauses** are disjunctions of literals with **exactly one positive** literal; equivalently an atom, or an implication whose antecedent is a conjunction of positive literals and whose consequent is a single positive literal. Variables are implicitly universally quantified (typically the quantifiers are omitted) and definite clauses are the natural normal form for GMP. Not every KB converts, because of the single-positive-literal restriction, but many do. The running example:

> The law says that it is a crime for an American to sell weapons to hostile nations. The country Nono, an enemy of America, has some missiles, and all of its missiles were sold to it by Colonel West, who is American.

Encoded (numbers are the book's):

$$American(x) \wedge Weapon(y) \wedge Sells(x,y,z) \wedge Hostile(z) \Rightarrow Criminal(x) \tag{9.3}$$
$$Owns(Nono,M1) \tag{9.4}\qquad Missile(M1) \tag{9.5}$$
$$Missile(x) \wedge Owns(Nono,x) \Rightarrow Sells(West,x,Nono) \tag{9.6}$$
$$Missile(x) \Rightarrow Weapon(x) \tag{9.7}$$
$$Enemy(x,America) \Rightarrow Hostile(x) \tag{9.8}$$
$$American(West) \tag{9.9}\qquad Enemy(Nono,America) \tag{9.10}$$

$\exists x\ Owns(Nono,x) \wedge Missile(x)$ becomes two clauses via **Existential Elimination** with the new constant $M1$. No function symbols appear, so the KB is an instance of **Datalog**, which makes inference much easier.

**FOL-FC-ASK (Figure 9.3, book p.282).** Starting from known facts, trigger all rules whose premises are satisfied, add their conclusions, repeat until the query is answered or no new facts appear. A fact is not "new" if it is only a **renaming** of a known one ($Likes(x,Icecream)$ and $Likes(y,Icecream)$ are renamings: identical except for variable names).

```
function FOL-FC-ASK(KB, α) returns a substitution or false
  inputs: KB, the knowledge base, a set of first-order definite clauses
          α, the query, an atomic sentence
  local variables: new, the new sentences inferred on each iteration
  repeat until new is empty
      new ← {}
      for each sentence r in KB do
          (p1 ∧ ... ∧ pn ⇒ q) ← STANDARDIZE-APART(r)
          for each θ such that SUBST(θ, p1 ∧ ... ∧ pn) = SUBST(θ, p1' ∧ ... ∧ pn')
                  for some p1', ..., pn' in KB
              q' ← SUBST(θ, q)
              if q' is not a renaming of some sentence already in KB or new then do
                  add q' to new
                  φ ← UNIFY(q', α)
                  if φ is not fail then return φ
      add new to KB
  return false
```

Trace on the crime problem: iteration 1 — (9.3) unsatisfied; (9.6) satisfied with $\{x/M1\}$ adding $Sells(West,M1,Nono)$; (9.7) with $\{x/M1\}$ adding $Weapon(M1)$; (9.8) with $\{x/Nono\}$ adding $Hostile(Nono)$. Iteration 2 — (9.3) satisfied with $\{x/West, y/M1, z/Nono\}$ adding $Criminal(West)$. No further inferences are possible: the KB is a **fixed point** of the inference process (Figure 9.4 shows the proof tree; the principal difference from the propositional case is that a first-order fixed point can include universally quantified atomic sentences).

*Properties.* Sound, because every inference is an application of GMP. Complete for definite-clause KBs. For **Datalog**, let $k$ be the maximum predicate arity, $p$ the number of predicates and $n$ the number of constant symbols; there can be no more than $p \cdot n^k$ distinct ground facts, so after that many iterations a fixed point must be reached. For general definite clauses with function symbols FOL-FC-ASK can generate infinitely many facts (the Peano axioms produce $NatNum(S(0)), NatNum(S(S(0))), \ldots$), so termination is guaranteed only when an answer exists (by Herbrand's theorem); entailment with definite clauses is semidecidable, and no answer means possible nontermination.

**Efficient forward chaining.** Three sources of complexity: the inner loop's **pattern matching**, rechecking every rule every iteration, and generating irrelevant facts. (i) *Conjunct ordering*: for $Missile(x) \wedge Owns(Nono,x) \Rightarrow Sells(West,x,Nono)$ it may be cheaper to find all missiles first than all objects owned by Nono; finding the optimal ordering is **NP-hard**, but heuristics suffice — the most-constrained-variable heuristic of Chapter 5 suggests solving the smallest conjunct first. Matching is intimately connected to CSPs: each conjunct is a constraint on its variables, and *every finite-domain CSP can be expressed as a single definite clause plus ground facts* — Figure 9.5 does the Australian map colouring with nine $Diff$ conjuncts concluding $Colorable()$. Since CSPs include 3SAT, **matching a definite clause against facts is NP-hard**. Three reassurances: real rules are small and simple, and under bounded rule size/arity the **data complexity** (complexity as a function of the number of ground facts) is polynomial; tractable CSP subclasses give tractable matching (if the constraint graph is a tree, matching is linear — remove South Australia and the clause corresponds to the reduced tree CSP of Figure 5.11); and redundancy can be eliminated (next point). (ii) *Incremental forward chaining*: every new fact at iteration $t$ must be derived from at least one fact new at $t-1$ (otherwise it could have been derived at $t-1$), so at iteration $t$ check a rule only if one of its premises unifies with a fact newly inferred at $t-1$; the rule-matching step fixes that premise but lets the other conjuncts match facts from any earlier iteration — same facts per iteration, far cheaper. With indexing, the rules triggerable by a fact are found directly, so systems run in "update" mode where inferences cascade from each newly TELLed fact. The **rete** algorithm (Latin for net; pronounced to rhyme with "treaty") preprocesses rules into a dataflow network whose nodes are premise literals; bindings flow through and are filtered when they fail a literal, shared variables are filtered through an equality node, and the network state captures all partial matches, avoiding recomputation. Rete underpins **production systems** (condition–action rules), among the earliest widely used forward chaining systems: XCON (originally R1, McDermott 1982) had several thousand rules for configuring DEC computer components and was one of the first clear commercial successes of expert systems; OPS-5 is the general-purpose language; production systems also appear in **cognitive architectures** such as ACT (Anderson 1983) and SOAR (Laird et al. 1987), where working memory models short-term memory and productions long-term memory — many rules, few facts, and modern optimized systems handle over a million rules in real time. (iii) *Irrelevant facts*: forward chaining draws all allowable conclusions; cures are backward chaining, restricting to a subset of rules, or **magic sets** — rewrite the rule set using goal information so only relevant bindings are considered: for goal $Criminal(West)$, add $Magic(x)$ as an extra conjunct to the $Criminal$ rule and assert $Magic(West)$, so only Colonel West is considered even if the KB has facts about millions of Americans. Magic sets are "a kind of hybrid between forward inference and backward preprocessing".

### 9.4 Backward chaining (PDF 316–324)

**FOL-BC-ASK (Figure 9.6, book p.288).** Called with a one-element goal list (the query), it returns all satisfying substitutions. The goal list is a stack: if all goals can be satisfied the current branch succeeds. It takes the first goal, finds every clause whose head unifies with it, and recurses with that clause's body pushed onto the stack; facts are clauses with a head and no body, so unifying with a fact adds no subgoals.

```
function FOL-BC-ASK(KB, goals, θ) returns a set of substitutions
  inputs: KB, a knowledge base
          goals, a list of conjuncts forming a query (θ already applied)
          θ, the current substitution, initially the empty substitution {}
  local variables: answers, a set of substitutions, initially empty
  if goals is empty then return {θ}
  q' ← SUBST(θ, FIRST(goals))
  for each sentence r in KB where STANDARDIZE-APART(r) = (p1 ∧ ... ∧ pn ⇒ q)
                        and θ' ← UNIFY(q, q') succeeds
      new-goals ← [p1, ..., pn | REST(goals)]
      answers ← FOL-BC-ASK(KB, new-goals, COMPOSE(θ', θ)) ∪ answers
  return answers
```

Figure 9.7 shows the proof tree for $Criminal(West)$: the four conjuncts $American(West)$, $Weapon(y)$, $Sells(West,y,z)$, $Hostile(z)$ must be proved, some directly and some by further chaining; bindings are shown next to successful unifications, and because each success's substitution is applied to the remaining subgoals, by the last conjunct $z$ is already bound to $Nono$.

Backward chaining as written is a **depth-first** search: space linear in proof size, but subject to repeated states and incompleteness.

**Logic programming.** Kowalski's equation $Algorithm = Logic + Control$ sums up the declarative ideal. **Prolog** is the most widely used logic programming language (hundreds of thousands of users), used for rapid prototyping and symbol manipulation — compilers (Van Roy 1990), natural language parsing (Pereira and Warren 1980) — and for expert systems in legal, medical and financial domains. Prolog programs are sets of definite clauses in a different notation: uppercase for variables, lowercase for constants, head before body, `:-` for left-implication, commas separating body literals, a period ending a sentence, plus sugar for lists and arithmetic. The `append(X,Y,Z)` program (Z is X appended to Y) reads: appending the empty list to Y gives Y; and $[A\,|\,Z]$ results from appending $[A\,|\,X]$ to $Y$ provided $Z$ results from appending $X$ to $Y$. Asking `append(A,B,[1,2])` returns the solutions $(A=[],B=[1,2])$ and $(A=[1],B=[2])$ and $(A=[1,2],B=[])$. Execution is depth-first backward chaining with clauses tried in written order.

Five aspects fall outside standard logical inference: (1) **built-in arithmetic** — `X is 4+3` succeeds with X=7, but `5 is X+Y` fails because built-ins do not do arbitrary equation solving; (2) **side-effecting predicates** — I/O and `assert`/`retract` modify the KB and have no logical counterpart, with confusing effects if facts are asserted on a branch that later fails; (3) **negation as failure** — `not P` is proved if the system fails to prove P, so `alive(X) :- not dead(X)` means "everyone is alive if not provably dead"; (4) the **equality operator** `=` succeeds iff the terms are unifiable and fails otherwise, so `X+Y = 2+3` succeeds with X=2, Y=3, but `morningstar = eveningstar` fails (in classical logic that equality might or might not be true), and no facts or rules about equality can be asserted; (5) the **occur check is omitted**, permitting unsound inferences — seldom a problem except in mathematical theorem proving. These decisions are "a compromise between declarativeness and execution efficiency — inasmuch as efficiency was understood at the time Prolog was designed".

**Efficient implementation.** Interpretation essentially runs FOL-BC-ASK with the program as KB, plus two improvements: **choice points** (generate one answer plus a promise to generate the rest when the current answer is exhausted, saving time and space and giving a single solution path for debugging) and **logic variables** with a **trail** (every variable is unbound or bound; the current bindings implicitly define the substitution; extending the path only adds bindings; on failure Prolog backs up to a choice point and unbinds variables popped from the trail). Interpreters need several thousand machine instructions per inference step; compilation generates a miniature theorem prover per predicate. Figure 9.8 gives the compiled `APPEND` procedure: the clauses become a procedure (no KB search), the first clause's bindings are undone by `RESET-TRAIL`, and **continuations** implement choice points — "packaging up a procedure and a list of arguments that together define what should be done next whenever the current goal succeeds"; returning from the procedure would not do because a goal can succeed in several ways. Most compilers target an intermediate language, the **Warren Abstract Machine (WAM)**, named after David H. D. Warren; before Warren's compilation work logic programming was too slow for general use, afterwards Prolog reached speeds competitive with C on standard benchmarks. Parallelism comes in two forms: **OR-parallelism** (a goal unifies with many clauses, giving independent branches) and **AND-parallelism** (conjuncts of a body solved in parallel) — the latter is harder because a global solution needs consistent bindings, so branches must communicate.

**Redundant inference and infinite loops.** The `path(X,Z) :- path(X,Y), link(Y,Z)` / `path(X,Z) :- link(X,Z)` program on the three-node graph $link(a,b)$, $link(b,c)$ proves `path(a,c)` when the clauses are in that order, but with the two clauses swapped Prolog follows an infinite path (Figure 9.10b) — so Prolog is **incomplete** as a theorem prover for definite clauses, even for Datalog. Forward chaining does not suffer: once `path(a,b)`, `path(b,c)`, `path(a,c)` are inferred it halts. Depth-first backward chaining also repeats work: finding a path from A1 to J4 in the layered graph of Figure 9.9(b) takes **877 inferences**, most spent on nodes from which the goal is unreachable, and the total can be exponential in the ground facts generated; forward chaining needs only **62** inferences and at most $n^2$ `path(X,Y)` facts for $n$ nodes. Forward chaining on graphs is **dynamic programming** — solutions to subproblems built incrementally and cached. The backward analogue is **memoization**: cache solutions to subgoals and reuse them, as **tabled logic programming** does, combining goal-directedness with dynamic-programming efficiency and completeness for Datalog, so the programmer worries less about infinite loops.

**Constraint logic programming.** Standard Prolog solves CSPs exactly like the backtracking algorithm of Figure 5.3, enumerating domains, so it works only for finite-domain CSPs (e.g. `diff(q,sa)` has six solutions with three colours). Infinite domains (integers, reals) need bounds propagation or linear programming. `triangle(A,B,C) :- A+B>C, B+C>A, A+C>B, A>=0, B>=0, C>=0.` answers `triangle(3,4,5)` but finds nothing for `triangle(3,4,Z)` because the subgoal `Z>=0` cannot be handled: Prolog variables are either unbound or bound to a term. Binding is an extreme form of constraint — an equality constraint. **Constraint logic programming (CLP)** lets variables be *constrained* rather than bound; a solution is "the most specific set of constraints on the query variables that can be derived from the knowledge base", and `triangle(3,4,Z)` yields $7 \geq Z \geq 1$. Standard logic programs are the special case where the solution constraints are equality constraints (bindings). CLP systems embed constraint solvers (a system over linear real inequalities might include linear programming), and adopt more flexible search than depth-first left-to-right backtracking — heuristic conjunct ordering, backjumping, cutset conditioning — plus variable/value ordering, forward checking and intelligent backtracking from Chapter 5. Some, like the **MRS** language (Genesereth and Smith 1981; Russell 1985), let the programmer write **metarules** to control which conjuncts are tried first ("the goal with the fewest variables first", or domain-specific rules).

### 9.5 Resolution (PDF 324–339)

Propositional resolution is refutation-complete; this section lifts it. The completeness question mattered to mathematicians: Gödel (1930) proved the first completeness theorem for FOL — every entailed sentence has a finite proof (no practical procedure until Robinson 1965) — and Gödel (1931) proved the **incompleteness theorem**: any logical system including the principle of induction is necessarily incomplete, so some entailed sentences have no finite proof within the system. "The needle may be in the metaphorical haystack, but no procedure can guarantee that it will be found." The book gives a 30-page-proof hint on PDF 331: number every sentence and every proof with a Gödel number, write $\alpha(j,A)$ saying "for all $i$, $i$ is not the Gödel number of a proof of the sentence whose Gödel number is $j$, using only premises in $A$", let $\alpha = \alpha(\#\alpha, A)$ (a sentence stating its own unprovability), then: if $\alpha$ were provable, $\alpha$ would be false, so $A$ would contain a falsehood — contradiction; hence $\alpha$ is unprovable, which is exactly what $\alpha$ claims, so $\alpha$ is true. So for any set of true axioms of number theory there are true sentences unprovable from them.

**CNF conversion.** First-order resolution requires **conjunctive normal form**: a conjunction of clauses, each a disjunction of literals, where literals may contain variables that are implicitly universally quantified. E.g. $\forall x\ American(x) \wedge Weapon(y) \wedge Sells(x,y,z) \wedge Hostile(z) \Rightarrow Criminal(x)$ becomes $\neg American(x) \vee \neg Weapon(y) \vee \neg Sells(x,y,z) \vee \neg Hostile(z) \vee Criminal(x)$. Every FOL sentence can be converted into an **inferentially equivalent** CNF sentence — unsatisfiable just when the original is — which is the basis of proof by contradiction. The six steps, illustrated on "Everyone who loves all animals is loved by someone", $\forall x\ [\forall y\ Animal(y) \Rightarrow Loves(x,y)] \Rightarrow [\exists y\ Loves(y,x)]$:

1. **Eliminate implications**: $\forall x\ [\neg(\forall y\ (\neg Animal(y) \vee Loves(x,y)))] \vee [\exists y\ Loves(y,x)]$ — the source prints the same step with the inner implication already understood, as $\forall x\ [\neg(\forall y\ Animal(y) \Rightarrow Loves(x,y))] \vee [\exists y\ Loves(y,x)]$.
2. **Move $\neg$ inwards**, adding the quantifier rules $\neg\forall x\ p \Rightarrow \exists x\ \neg p$ and $\neg\exists x\ p \Rightarrow \forall x\ \neg p$: $\forall x\ [\exists y\ \neg(\neg Animal(y) \vee Loves(x,y))] \vee [\exists y\ Loves(y,x)]$, then $\forall x\ [\exists y\ \neg\neg Animal(y) \wedge \neg Loves(x,y)] \vee [\exists y\ Loves(y,x)]$, then $\forall x\ [\exists y\ Animal(y) \wedge \neg Loves(x,y)] \vee [\exists y\ Loves(y,x)]$. Note the universal $\forall y$ in the premise became an existential: "Either there is some animal that $x$ doesn't love, or (if this is not the case) someone loves $x$."
3. **Standardize variables**: $\forall x\ [\exists y\ Animal(y) \wedge \neg Loves(x,y)] \vee [\exists z\ Loves(z,x)]$ `[the extraction prints the second disjunct as $\exists z\ Loves(x,x)$; the standardized variable is $z$ and the argument must be $x$ for the proof to close — corrected per context]`.
4. **Skolemize** — remove existential quantifiers by elimination. The naive reading ($A$ a new constant) gives $\forall x\ [Animal(A) \wedge \neg Loves(x,A)] \vee Loves(B,x)$, "which has the wrong meaning entirely": it says everyone fails to love one particular animal $A$ or is loved by one particular entity $B$, whereas each person may fail on a different animal and be loved by a different person. The Skolem entities must depend on $x$: $\forall x\ [Animal(F(x)) \wedge \neg Loves(x,F(x))] \vee Loves(G(x),x)$. **Skolem functions** $F$, $G$; the general rule is that the arguments of a Skolem function are **all the universally quantified variables in whose scope the existential quantifier appears**. As with EI, the result is satisfiable exactly when the original is.
5. **Drop universal quantifiers** (all remaining variables are universally quantified and all quantifiers can be moved to the left): $[Animal(F(x)) \wedge \neg Loves(x,F(x))] \vee Loves(G(x),x)$.
6. **Distribute $\vee$ over $\wedge$** (flattening nested connectives): $[Animal(F(x)) \vee Loves(G(x),x)] \wedge [\neg Loves(x,F(x)) \vee Loves(G(x),x)]$ — two clauses, quite unreadable, but the translation is automated. ($F(x)$ is the animal $x$ potentially does not love; $G(x)$ someone who might love $x$.)

**The resolution rule.** Two clauses, standardized apart, resolve if they contain **complementary** literals — first-order literals are complementary if one unifies with the negation of the other:

$$\frac{l_1 \vee \ldots \vee l_k,\qquad m_1 \vee \ldots \vee m_n}{SUBST(\theta,\ l_1 \vee \ldots \vee l_{i-1} \vee l_{i+1} \vee \ldots \vee l_k \vee m_1 \vee \ldots \vee m_{j-1} \vee m_{j+1} \vee \ldots \vee m_n)}$$

where $UNIFY(l_i, \neg m_j) = \theta$. Example: $[Animal(F(x)) \vee Loves(G(x),x)]$ and $[\neg Loves(u,v) \vee \neg Kills(u,v)]$ resolve on $Loves(G(x),x)$ / $\neg Loves(u,v)$ with $\theta = \{u/G(x), v/x\}$, producing $[Animal(F(x)) \vee \neg Kills(G(x),x)]$.

This is **binary resolution**, and "the binary resolution rule by itself does not yield a complete inference procedure". Full resolution resolves subsets of literals unifiable in each clause; equivalently, extend **factoring** — the removal of redundant literals — to first order: two literals reduce to one if they are **unifiable**, with the unifier applied to the entire clause. **Binary resolution plus factoring is complete.**

**Example proofs.** Resolution proves $KB \models \alpha$ by showing $KB \wedge \neg\alpha$ unsatisfiable, i.e. deriving the empty clause; algorithmically identical to the propositional case (Figure 7.12), so the book gives two proofs instead. *Crime example*: the CNF clauses are $\neg American(x) \vee \neg Weapon(y) \vee \neg Sells(x,y,z) \vee \neg Hostile(z) \vee Criminal(x)$; $\neg Missile(x) \vee \neg Owns(Nono,x) \vee Sells(West,x,Nono)$; $\neg Enemy(x,America) \vee Hostile(x)$; $\neg Missile(x) \vee Weapon(x)$; $Owns(Nono,M1)$; $Missile(M1)$; $American(West)$; $Enemy(Nono,America)$; plus the negated goal $\neg Criminal(West)$. Figure 9.11's proof has "a single 'spine' beginning with the goal clause, resolving against clauses from the KB until the empty clause is generated. This is characteristic of resolution on Horn clause knowledge bases" — and the clauses along the spine correspond exactly to consecutive values of the `goals` variable in FOL-BC-ASK, because each step resolves with a clause whose positive literal unifies with the leftmost literal; "backward chaining is really just a special case of resolution with a particular control strategy". *Curiosity/Tuna example*, needing skolemization and non-definite clauses:

A. $\forall x\ [\forall y\ Animal(y) \Rightarrow Loves(x,y)] \Rightarrow [\exists y\ Loves(y,x)]$
B. $\forall x\ [\exists y\ Animal(y) \wedge Kills(x,y)] \Rightarrow [\forall z\ \neg Loves(z,x)]$
C. $\forall x\ Animal(x) \Rightarrow Loves(Jack,x)$
D. $Kills(Jack,Tuna) \vee Kills(Curiosity,Tuna)$
E. $Cat(Tuna)$
F. $\forall x\ Cat(x) \Rightarrow Animal(x)$
$\neg G$. $\neg Kills(Curiosity,Tuna)$

in CNF: A1. $Animal(F(x)) \vee Loves(G(x),x)$; A2. $\neg Loves(x,F(x)) \vee Loves(G(x),x)$; B. $\neg Animal(y) \vee \neg Kills(x,y) \vee \neg Loves(z,x)$; C. $\neg Animal(x) \vee Loves(Jack,x)$; D. $Kills(Jack,Tuna) \vee Kills(Curiosity,Tuna)$; E. $Cat(Tuna)$; F. $\neg Cat(x) \vee Animal(x)$; $\neg G$. $\neg Kills(Curiosity,Tuna)$. Figure 9.12's proof — "notice the use of factoring in the derivation of the clause $Loves(G(Jack),Jack)$" — paraphrases as: suppose Curiosity did not kill Tuna; either Jack or Curiosity did, so Jack did; Tuna is a cat and cats are animals, so Tuna is an animal; anyone who kills an animal is loved by no one, so no one loves Jack; but Jack loves all animals, so someone loves him — contradiction. Therefore Curiosity killed the cat.

For "Who killed the cat?" the goal is $\exists w\ Kills(w,Tuna)$, negated to $\neg Kills(w,Tuna)$; repeating the proof tracks the substitution $\{w/Curiosity\}$, so "finding out who killed the cat is just a matter of keeping track of the bindings for the query variables in the proof". But resolution can produce **nonconstructive proofs**: $\neg Kills(w,Tuna)$ resolves with D to $Kills(Jack,Tuna)$, which resolves with $\neg Kills(w,Tuna)$ again to the empty clause, with $w$ bound differently in the two steps — resolution reports that *someone* killed Tuna, either Jack or Curiosity. Cures: restrict resolution so a query variable is bound only once per proof (backtracking over bindings), or add an **answer literal**: the negated goal becomes $\neg Kills(w,Tuna) \vee Answer(w)$, and a clause containing just one answer literal gives the answer — $Answer(Curiosity)$ here, whereas the nonconstructive proof would give $Answer(Curiosity) \vee Answer(Jack)$, which is not an answer.

**Completeness of resolution.** Resolution is **refutation-complete**: if a set of sentences is unsatisfiable, resolution will always derive a contradiction. It cannot generate all logical consequences, but it can establish entailment, hence find all answers via the negated-goal method. Assume any FOL sentence (without equality) can be rewritten as a set of clauses in CNF (provable by induction, Davis and Putnam 1960). The proof structure (Figure 9.13) is: (1) if $S$ is unsatisfiable, some set of **ground instances** of its clauses is also unsatisfiable (Herbrand's theorem); (2) by the ground resolution theorem of Chapter 7, propositional resolution finds a contradiction in that ground set; (3) by the **lifting lemma**, that propositional proof lifts to a first-order proof on the original clauses. Three concepts for step 1:

- **Herbrand universe** $H_S$: all ground terms constructible from the function symbols in $S$ (if any) and the constant symbols in $S$ (if none, the constant $A$). For $S = \{\neg P(x,F(x,A)) \vee \neg Q(x,A) \vee R(x,B)\}$, $H_S = \{A, B, F(A,A), F(A,B), F(B,A), F(B,B), F(A,F(A,A)), \ldots\}$ — infinite.
- **Saturation** $P(S)$: all ground clauses obtained by applying all possible consistent substitutions of ground terms in $P$ for variables in $S$.
- **Herbrand base** $H_S(S)$: the saturation with respect to the Herbrand universe — an infinite set of ground clauses.

**Herbrand's theorem** (Herbrand 1930): if a set $S$ of clauses is unsatisfiable, then there is a finite subset of $H_S(S)$ that is also unsatisfiable. Let that subset be $S'$; the ground resolution theorem says the resolution closure $RC(S')$ contains the empty clause. The **lifting lemma**: let $C_1$, $C_2$ have no shared variables and $C_1'$, $C_2'$ be ground instances; if $C'$ is a resolvent of $C_1'$ and $C_2'$, there is a clause $C$ such that (1) $C$ is a resolvent of $C_1$ and $C_2$ and (2) $C'$ is a ground instance of $C$. Robinson had to invent unification and derive the MGU properties to prove it. The book's illustration:

$C_1 = \neg P(x,F(x,A)) \vee \neg Q(x,A) \vee R(x,B)$; $C_2 = \neg N(G(y),z) \vee P(H(y),z)$;
$C_1' = \neg P(H(B),F(H(B),A)) \vee \neg Q(H(B),A) \vee R(H(B),B)$; $C_2' = \neg N(G(B),F(H(B),A)) \vee P(H(B),F(H(B),A))$;
$C' = \neg N(G(B),F(H(B),A)) \vee \neg Q(H(B),A) \vee R(H(B),B)$; $C = \neg N(G(y),F(H(y),A)) \vee \neg Q(H(y),A) \vee R(H(y),B)$,

and indeed $C'$ is a ground instance of $C$. In general $C_1$ and $C_2$ must first be instantiated by the MGU of a pair of complementary literals. The lifting argument extends to sequences: for any clause $C'$ in the resolution closure of $S'$ there is a clause $C$ in the resolution closure of $S$ such that $C'$ is a ground instance of $C$ and the derivations have the same length; hence if the empty clause is in $RC(S')$ it is in $RC(S)$ too, because the empty clause cannot be a ground instance of any other clause. The payoff: "the first-order proof need instantiate variables only as far as necessary for the proof, whereas the ground-clause methods were required to examine a huge number of arbitrary instantiations."

**Dealing with equality.** None of the methods so far handles equality. Three approaches:

| Approach | Mechanism | Status |
|---|---|---|
| Axiomatize equality | Reflexivity $\forall x\ x=x$; symmetry $\forall x,y\ x=y \Rightarrow y=x$; transitivity $\forall x,y,z\ x=y \wedge y=z \Rightarrow x=z$; substitutivity $\forall x,y\ x=y \Rightarrow (P_i(x) \Leftrightarrow P_i(y))$ for every predicate and one for every function | Three basic axioms plus one per predicate/function; lets any standard procedure solve equations, but is very inefficient |
| Additional inference rules | **Demodulation**: from a unit clause $x=y$, substitute $y$ for any term unifying with $x$ in another clause. **Paramodulation**: the same when the equality appears in a non-unit clause | Demodulation simplifies with rewrite-like equations ($x+0=x$, $x^1=x$); paramodulation alone yields a **complete** procedure for FOL with equality |
| Extended unification | Terms are unifiable if provably equal under some substitution — e.g. $1+2$ and $2+1$ unify with the empty substitution given $x+y=y+x$ | **Equational unification** with algorithms specialized to commutativity, associativity, etc.; closely related to CLP |

$$\text{Demodulation:}\quad \frac{x=y,\qquad m_1 \vee \ldots \vee m_n[z]}{m_1 \vee \ldots \vee m_{n-1} \vee SUBST(\theta,y)}\quad\text{where } UNIFY(x,z)=\theta \text{ and } m_n[z] \text{ is a literal containing } z.$$
$$\text{Paramodulation:}\quad \frac{l_1 \vee \ldots \vee l_k \vee x=y,\qquad m_1 \vee \ldots \vee m_n[z]}{SUBST(\theta,\ l_1 \vee \ldots \vee l_k \vee m_1 \vee \ldots \vee m_n[y])}\quad\text{where } UNIFY(x,z)=\theta.$$

**Resolution strategies.** Repeated application will eventually find a proof; strategies find it efficiently.

| Strategy | Rule / mechanism | Completeness | Book's note |
|---|---|---|---|
| **Unit preference** | Prefer resolutions in which one sentence is a single literal (a **unit clause**), because that always yields a clause shorter than the other parent | Heuristic only; does not by itself reduce the branching factor enough for medium problems | Introduced for propositional inference in 1964 with "a dramatic speedup"; useful in combination with other strategies |
| **Unit resolution** | Restricted resolution in which **every** step must involve a unit clause | Incomplete in general; **complete for Horn knowledge bases** | Unit-resolution proofs on Horn KBs resemble forward chaining |
| **Set of support** | Fix a subset (the set of support); every resolution combines a member of it with another sentence, and the resolvent joins the set | Complete **provided** the remaining sentences are jointly satisfiable; a bad choice makes it incomplete | Common choice: the negated query, assuming the KB is consistent; proofs are goal-directed and easy for humans to read |
| **Input resolution** | Every resolution combines one of the **input** sentences (from the KB or the query) with some other sentence; proof looks like a single spine | **Complete for Horn** KBs (Modus Ponens is a kind of input resolution), **incomplete in general** | Figure 9.11's proof uses only input resolutions |
| **Linear resolution** | Slight generalization: $P$ and $Q$ may resolve if $P$ is in the original KB **or** $P$ is an ancestor of $Q$ in the proof tree | **Complete** | — |
| **Subsumption** | Eliminate every sentence subsumed by (i.e. more specific than) an existing sentence: if $P(x)$ is in the KB, do not add $P(A)$, and even less $P(A) \vee Q(B)$ | A deletion/filtering rule, not a search order; preserves completeness of the underlying strategy | Keeps the KB small and hence the search space small |

**Theorem provers.** They differ from logic programming languages in two ways: most logic programming languages handle only Horn clauses whereas theorem provers accept full FOL; and Prolog intertwines logic and control (the programmer's choice of `A :- B, C` versus `A :- C, B` changes execution), whereas in most theorem provers the syntactic form chosen for sentences does not affect results — control information is kept distinct from the KB. **OTTER** (Organized Techniques for Theorem-proving and Effective Research, McCune 1992) requires the user to divide knowledge into four parts: (1) the **set of support (sos)** — the important facts; every resolution resolves a member of the sos against another axiom; (2) **usable axioms** outside the sos — background knowledge, the boundary being the user's judgement; (3) **rewrites/demodulators** — equations always applied left-to-right, defining a canonical form ($x+0=x$ replaces $x+0$ by $x$); (4) **parameters and clauses defining the control strategy** — a heuristic function controlling search and a filtering function eliminating uninteresting subgoals. OTTER uses best-first search with a clause **weight** (lighter preferred; unit clauses are light, so it generalizes unit preference); at each step it moves the lightest sos clause to the usable list and adds immediate consequences of resolving it with usable clauses; it halts on refutation or when the sos is empty.

```
procedure OTTER(sos, usable)
  inputs: sos, a set of support-clauses defining the problem (a global variable)
          usable, background knowledge potentially relevant to the problem
  repeat
      clause ← the lightest member of sos
      move clause from sos to usable
      PROCESS(INFER(clause, usable), sos)
  until sos = [] or a refutation has been found

function INFER(clause, usable) returns clauses
  resolve clause with each member of usable
  return the resulting clauses after applying FILTER

procedure PROCESS(clauses, sos)
  for each clause in clauses do
      clause ← SIMPLIFY(clause)
      merge identical literals
      discard clause if it is a tautology
      sos ← [clause | sos]
      if clause has no literals then a refutation has been found
      if clause has one literal then look for unit refutation
```

**Extending Prolog: PTTP.** The Prolog Technology Theorem Prover (Stickel 1988) restores soundness and completeness with five changes: (1) put the occur check back; (2) replace depth-first with **iterative deepening** (complete, constant factor more time); (3) allow negated literals, with two routines, one proving $P$ and one proving $\neg P$; (4) store a clause with $n$ atoms as $n$ rules — **locking** — so the current goal need unify only with a clause head while negation is still handled, e.g. $A \Leftarrow B \wedge C$ is also stored as $\neg B \Leftarrow C \wedge \neg A$ and $\neg C \Leftarrow B \wedge \neg A$; (5) add the **linear input resolution** rule: if the current goal unifies with the negation of one of the goals on the stack, that goal counts as solved (reasoning by contradiction: reducing $P$ to $\neg P$ establishes $\neg P \Rightarrow P$, equivalent to $P$). PTTP keeps Prolog's speed (direct variable modification, trail unwinding, input resolution permitting compilation of all original clauses). Its main drawback: the user relinquishes control, and each rule is used both in original and contrapositive form, producing unintuitive searches — the rule for proving two terms equal also generates a contrapositive that is "a wasteful way to prove that any two terms $x$ and $a$ are different".

**Theorem provers as assistants.** Instead of an autonomous agent, a prover can advise a mathematician who supervises strategy and asks the prover to fill in details — which also mitigates semidecidability, because the supervisor can cancel a query and try another approach. A **proof-checker** takes a human proof in large steps and fills in the individual inferences. A **Socratic reasoner** has an incomplete ASK but "can always arrive at a solution if asked the right series of questions"; ONTIC (McAllester 1989) is a Socratic reasoning system for mathematics.

**Practical uses.** SAM was the first to prove a lemma in lattice theory (Guard et al. 1969); AURA answered open questions in several areas (Wos and Winker 1983); the Boyer-Moore prover, used and extended for years, let Natarajan Shankar give the first fully rigorous formal proof of Gödel's Incompleteness Theorem (Shankar 1986); OTTER solved several open problems in combinatorial logic, most famously **Robbins algebra** — proposed in 1933 as apparently defining Boolean algebra, unproved despite work by several mathematicians including Tarski, until on **October 10, 1996**, after **eight days of computation**, EQP (a version of OTTER) found a proof (McCune 1997). Provers verify and synthesize hardware and software because both domains can be axiomatized: the RSA public-key algorithm and the Boyer-Moore string-matching algorithm were verified (Boyer and Moore 1984); a 16-bit adder was verified by AURA (Wojcik 1983); reasoners built for verification have verified entire CPUs including timing properties (Srivas and Bickford 1990). Deductive synthesis proves "there exists a program $p$ satisfying a specification" and extracts the program from a constructive proof (Green 1969a, building on Simon 1963); fully automated deductive synthesis is not yet feasible for general-purpose programming, but hand-guided synthesis has produced novel algorithms, and AURA designed circuits more compact than any previous design (Wojciechowski and Wojcik 1983). Propositional logic suffices for many circuit designs because the set of interesting propositions is fixed by the circuit elements; model checkers such as SPIN (Holzmann 1997) now verify software — the Remote Agent spacecraft control program was verified before and after flight (Havelund et al. 2000).

### Consolidated inference-rule table (all rules used in this chapter)

| Rule | Form | Condition | Status | PDF p. |
|---|---|---|---|---|
| Universal Instantiation (UI) | from $\forall v\ \alpha$ infer $SUBST(\{v/g\},\alpha)$ | $v$ a variable, $g$ a **ground** term | Sound; the basis of propositionalization; may be applied many times | 302 |
| Existential Instantiation (EI) | from $\exists v\ \alpha$ infer $SUBST(\{v/k\},\alpha)$ | $k$ a **new** constant symbol not elsewhere in the KB | Yields an inferentially equivalent (equisatisfiable) KB; apply **once**, then discard the existential | 302 |
| Generalized Modus Ponens (GMP) | from $p_1',\ldots,p_n'$ and $p_1 \wedge \ldots \wedge p_n \Rightarrow q$ infer $SUBST(\theta,q)$ | $\theta$ with $SUBST(\theta,p_i') = SUBST(\theta,p_i)$ for **all** $i$ | Sound; **complete for definite clauses**; $n+1$ premises | 304–305 |
| Binary resolution | from $l_1 \vee \ldots \vee l_k$ and $m_1 \vee \ldots \vee m_n$ infer the resolvent on $l_i$ / $m_j$ | clauses standardized apart; $UNIFY(l_i, \neg m_j) = \theta$; $\theta$ applied to the whole resolvent | Sound; **incomplete alone** | 326 |
| Factoring | from a clause with two unifiable literals infer the clause with them merged | unifier applied to the **entire clause** | Required with binary resolution | 326 |
| Binary resolution + factoring | combined calculus | as above | **Complete** for first-order clauses | 326 |
| Demodulation | from unit $x = y$ and a clause containing a literal $m_n[z]$, replace $z$ by $SUBST(\theta,y)$ | $UNIFY(x,z) = \theta$; rewrite applied left-to-right | Simplification only; **not** complete for equality | 333 |
| Paramodulation | from $l_1 \vee \ldots \vee l_k \vee x = y$ and $m_1 \vee \ldots \vee m_n[z]$ infer the substituted clause | $UNIFY(x,z) = \theta$; equality inside a non-unit clause | **Complete** for first-order logic with equality | 333 |

### 9.6 Summary (PDF 339–340)

The book's eleven points: instantiation-based propositionalization is typically very slow; unification eliminates the instantiation step and makes first-order proofs much more efficient; lifted Modus Ponens (GMP) is the natural powerful rule, and the forward/backward chaining algorithms apply it to definite clauses; GMP is complete for definite clauses although entailment is semidecidable, and for Datalog (function-free definite clauses) entailment is decidable; forward chaining is used in deductive databases (combined with relational operations) and in production systems (efficient updates with very large rule sets); forward chaining is complete for Datalog and runs in polynomial time; backward chaining is used in logic programming such as Prolog, which employs sophisticated compiler technology for very fast inference; backward chaining suffers from redundant inferences and infinite loops, alleviated by memoization; generalized resolution is a complete proof system for FOL using CNF knowledge bases; several strategies reduce the search space without compromising completeness; and efficient resolution provers have proved interesting mathematical theorems and verified and synthesized software and hardware.

## Số liệu & dữ kiện (Figures & data)

| Item | Value / statement | Source (file, page) |
|---|---|---|
| GMP premises | $n+1$: the $n$ atomic $p_i'$ plus one implication | 09_inference_fol.md, PDF 305 |
| UNIFY examples | 5 worked cases including 1 failure and 1 after standardizing apart | PDF 305–306 |
| MGU uniqueness | unique up to renaming of variables | PDF 306 |
| UNIFY complexity | quadratic with occur check; linear-time algorithms exist if omitted/optimized | PDF 306 |
| Subsumption lattice size | $O(2^n)$ for a predicate of $n$ arguments (OCR reads "0(2n)") | PDF 309 |
| Datalog fact bound | at most $p \cdot n^k$ distinct ground facts ($k$ max arity, $p$ predicates, $n$ constants) → at most that many iterations | PDF 312 |
| Crime proof | 2 iterations; iteration 1 adds 3 facts, iteration 2 adds $Criminal(West)$ | PDF 311 |
| Map-colouring clause | 9 $Diff$ conjuncts + conclusion $Colorable()$ (Figure 9.5) | PDF 313 |
| Rete | Latin for net; pronounced to rhyme with "treaty"; XCON several thousand rules; TACAIR-SOAR over 8,000 rules; over a million rules in real time for modern optimized systems | PDF 315, 342 |
| Prolog inference cost | several thousand machine instructions per inference step for the most efficient interpreters | PDF 320 |
| Path example (Figure 9.9b) | Prolog: 877 inferences; forward chaining: 62 inferences; at most $n^2$ `path(X,Y)` facts for $n$ nodes | PDF 322–323 |
| CLP triangle | `triangle(3,4,Z)` gives $7 \geq Z \geq 1$; `diff(q,sa)` has 6 solutions with 3 colours | PDF 323 |
| CNF example | 6 conversion steps; final 2 clauses | PDF 325–326 |
| Resolution completeness | 3-step proof structure (Herbrand → ground resolution → lifting) | PDF 330 |
| Herbrand universe example | infinite set starting $\{A, B, F(A,A), F(A,B), F(B,A), F(B,B), F(A,F(A,A)), \ldots\}$ | PDF 330 |
| Equality axiomatization | 3 basic axioms + 1 per predicate + 1 per function | PDF 332–333 |
| Resolution strategies compared | 6 (unit preference, unit resolution, set of support, input resolution, linear resolution, subsumption) | PDF 333–335 |
| OTTER parts | 4 (sos, usable axioms, rewrites/demodulators, parameters + control clauses) | PDF 335 |
| PTTP changes | 5 | PDF 336–337 |
| Robbins algebra proof | EQP (a version of OTTER), October 10, 1996, after 8 days of computation; axioms proposed 1933 | PDF 338 |
| Verification milestones | RSA and Boyer-Moore string matching verified; 16-bit adder by AURA; entire CPUs with timing; Remote Agent verified before and after flight (SPIN) | PDF 338 |
| LEANTAP | efficient theorem prover in only 25 lines of Prolog | PDF 344 |
| Exercises | 9.1–9.21 | PDF 344–348 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **Semidecidability, twice.** FOL entailment is semidecidable (Turing 1936, Church 1936); so is entailment with definite clauses. Datalog is the decidable, polynomial island (PDF 303–304, 312).
- **Incompleteness.** Any system with the induction principle has true sentences with no finite proof (Gödel 1931); resolution is refutation-complete, not consequence-complete — it cannot generate all consequences (PDF 324, 329).
- **Binary resolution alone is incomplete.** Factoring (or resolving unifiable literal subsets) is required (PDF 326).
- **Prolog is incomplete and unsound in places.** Depth-first search loops on the swapped `path` clauses; the occur check is omitted; `=` is unifiability, not logical equality; negation as failure is not classical negation; arithmetic built-ins cannot solve equations; `assert`/`retract` have side effects that survive a failing branch (PDF 319, 322).
- **Nonconstructive proofs.** Resolution may answer an existential query with "either Jack or Curiosity" — use single-binding restriction or answer literals (PDF 329).
- **Skolemization must not use constants for nested existentials.** Using a constant instead of a Skolem function changes meaning; the arguments of the Skolem function are exactly the universally quantified variables in whose scope the existential appears (PDF 325–326).
- **Standardizing apart is mandatory.** `Knows(x,Elizabeth)` clashes with the query's `x`; UNIFY then fails although a unifier exists (PDF 306).
- **Unit resolution and input resolution are incomplete in general**, complete only for Horn; set-of-support completeness depends on the rest being satisfiable (PDF 334–335).
- **Matching is NP-hard** (CSPs, 3SAT); tractability comes from bounded rule/arity (polynomial data complexity) or from tractable constraint graphs (PDF 313–314).
- **Extraction defects (this file).** OCR garbled the CNF step-3 second disjunct ($Loves(x,x)$ printed for $Loves(z,x)$), the OCR string "0(2n)" for $O(2^n)$, and several subscripts; Figures 9.11 and 9.12 are page images, so the two resolution proof trees are described from the surrounding text (which states their shape and the factoring step) rather than quoted. Reconstructions and dropped formulas are marked inline.

## Nguồn gốc (Provenance)

- Primary: AIMA 2nd edition, Chapter 9 "Inference in First-Order Logic", book pp.272–319 = PDF pp.301–348, extracted at [raw/book/chapters/09_inference_fol.md](../raw/book/chapters/09_inference_fol.md) (page markers `## [trang N]`, PDF page N; book page = N − 29).
- Sections used: 9.1 (PDF 301–304), 9.2 (304–309), 9.3 (309–316), 9.4 (316–324), 9.5 (324–339), 9.6 Summary (339–340), bibliographical notes (339–344), Exercises (344–348).
- All pseudocode blocks reproduce the book's Figures 9.1, 9.3, 9.6 and 9.14 with OCR errors corrected (variable names, arrows, `←`, `θ`, `φ`); no step was added or removed. COMPOSE and SUBST are definitions in the book, not algorithms; the SUBST implementation sketch is explicitly marked as compiler-supplied and outside the source.
- Historical attributions (Frege, Peano, Herbrand, Gödel, Robinson, Kowalski, Warren, McCune, Stickel) are as stated in the chapter's historical notes.

## Chủ đề liên quan (Related)

- [Chapter 8 — First-Order Logic](08_first_order_logic.md) — syntax, semantics, quantifiers, equality, the kinship/numbers/sets/wumpus/circuits domains whose queries this chapter answers.
- [Chapter 7 — Logical Agents](07_logical_agents.md) — propositional inference, the resolution and forward/backward chaining algorithms being lifted here (source 04, Chapter 7).
- [Chapter 10 — Knowledge Representation](10_knowledge_representation.md) — situation calculus, ontologies, and the closed-world/unique-names assumptions that Prolog-style systems make silently.
- [Chapter 5 — Constraint Satisfaction](05_constraint_satisfaction.md) — CSP formulations, backtracking, tree-structured CSPs and the most-constrained-variable heuristic used for conjunct ordering (source 04, Chapter 5).
- [Glossary (group 4)](../_contrib/glossary_g4.md), [Facts & data (group 4)](../_contrib/facts_g4.md), [Coverage map (group 4)](../_contrib/coverage_g4.md) — shared glossary, data points and coverage map contributed by this group.
- [run-fol-inference](../../skill_set/run-fol-inference/SKILL.md) — procedure for choosing and executing unification, forward chaining, backward chaining or resolution, and for judging completeness and termination.
