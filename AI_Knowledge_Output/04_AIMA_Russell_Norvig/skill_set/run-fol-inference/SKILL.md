---
name: run-fol-inference
description: Choose and execute a first-order-logic inference procedure — forward chaining, backward chaining, or resolution — including unification/MGU handling, CNF conversion, and an explicit judgement of soundness, completeness and termination. Use when a task asks to derive a conclusion from FOL sentences, to answer a query over a first-order KB, to trace/implement GMP or resolution, or to explain why a prover does not terminate or misses an answer.
---

# Mục tiêu (Objective)

Given a first-order KB and a query, (a) **select** the cheapest procedure that is sound and complete for the KB's syntactic class, (b) **execute** it correctly — standardizing apart, unifying with an MGU, respecting the occur check, converting to CNF or to definite clauses when required, factoring where required, (c) **report the answer as a binding list** (or "no answer"), and (d) **state the completeness and termination status** of the run, so the caller knows whether "no answer" means "not entailed" or "not found yet".

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

Use when:
- A conclusion must be derived from FOL sentences, or a query answered with bindings.
- An algorithm must be traced or implemented: UNIFY, FOL-FC-ASK, FOL-BC-ASK, resolution with factoring, OTTER-style saturation, PTTP.
- A prover's behaviour must be explained: it loops, it is slow, it returns a nonconstructive answer, it misses an obvious answer, or it makes an unsound inference.
- A KB must be judged for *inferability* — is it Datalog? Horn? does it need full resolution? does it need equality reasoning?

Do **not** use when:
- The KB must first be *written* or repaired — use `write-first-order-knowledge-base`.
- The question is a CSP to be solved directly (backtracking, forward checking, tree decomposition) rather than through a clause encoding.
- The question is probabilistic, default, or nonmonotonic.
- The task is to prove a *specific* theorem in an interactive proof assistant with human guidance — the assistant mode and Socratic reasoners are discussed in the KB but out of scope for execution here.

# Đầu vào cần có (Required inputs)

1. **KB sentences**, each classified syntactically: ground atom, definite clause (exactly one positive literal), Horn clause, general clause, clause with equality.
2. **Query**, and whether **one answer** or **all answers** are required.
3. **Function-symbol presence**: yes/no (Datalog vs. general definite clauses) — this determines decidability.
4. **Negation/equality presence**: does the KB use $\neg$, $\neq$, $=$, or predicates that need equality reasoning?
5. **Resource bound**: maximum iterations, depth, or time; and whether the caller can tolerate semidecidability.
6. **Order-sensitivity requirements**: is the answer set required to be order-independent (then do not use Prolog's depth-first order)?

# Quy trình từng bước (Step-by-step procedure)

## Phase A — Classify the KB and choose the procedure

1. **Normalise for inspection.** Strip $\Leftrightarrow$ into two implications, eliminate $\Rightarrow$ where convenient, and note which sentences are definite clauses (exactly one positive literal).
2. **Decide the class:**

| KB class | Test | Procedure | Guarantee |
|---|---|---|---|
| Ground atoms + definite clauses, **no function symbols** (Datalog) | all clauses definite; arity of every term is 0 | forward chaining (`FOL-FC-ASK`), or backward chaining, or resolution | entailment **decidable**; FC terminates after at most $p \cdot n^k$ facts ($p$ predicates, $n$ constants, $k$ max arity) and runs in polynomial time |
| Definite clauses **with** function symbols | definite, but terms nest | forward chaining or backward chaining | sound; **complete** (answers found when entailed, by Herbrand's theorem) but only **semidecidable** — may not terminate when there is no answer |
| Horn but not definite (some clauses with one positive literal and negated body literals) | at most one positive literal per clause | backward chaining with care, unit resolution, input resolution | unit/input resolution complete **only** for Horn |
| Full FOL with $\neg$, $\vee$-heavy clauses, non-Horn | any number of positive literals | **resolution** (binary + factoring), CNF first | refutation-complete; semidecidable |
| Any of the above **with equality** | `=`, `≠`, arithmetic | resolution + demodulation/paramodulation, or equational unification | paramodulation gives completeness; demodulation alone does not |

3. **Prefer the least general complete method that fits**: definite clauses → forward/backward chaining (cheaper than resolution); full FOL → resolution; equality → paramodulation or an extended unifier.
4. **Choose direction.** Forward chaining when new facts arrive continuously or all consequences are wanted (deductive databases, production systems); backward chaining when the query is selective and the KB is large (logic programming); resolution when the KB is not Horn or the query needs a refutation.
5. **Announce the expected termination regime** before running: "Datalog → guaranteed termination", "function symbols present → may loop", "Prolog order → may loop even on Datalog" (the `path` example).

## Phase B — Prepare the clauses

6. **Standardize apart** every sentence before matching: rename its variables so that no two sentences being unified share a variable name. Unifying $Knows(John,x)$ with $Knows(x,Elizabeth)$ fails for exactly this reason; after renaming the second to $Knows(z17,Elizabeth)$ the MGU is $\{x/Elizabeth, z17/John\}$.
7. **To CNF** (resolution only), in this order: eliminate implications; move $\neg$ inwards using $\neg\forall x\ p \Rightarrow \exists x\ \neg p$ and $\neg\exists x\ p \Rightarrow \forall x\ \neg p$; standardize variables; **skolemize**; drop universal quantifiers; distribute $\vee$ over $\wedge$ and flatten. Skolemization rule: a Skolem **constant** if the existential is outermost, otherwise a Skolem **function** whose arguments are exactly the universally quantified variables in whose scope the existential appears — otherwise the meaning changes ("everyone either fails to love a particular animal A or is loved by some particular entity B" is the wrong reading).
8. **Count the clauses and literals** and record them; this is the basis for the strategy choice in Phase C.

## Phase C — Execute

9. **Unify with an MGU, never with an arbitrary unifier.** Run UNIFY (see pseudocode in the KB): fail immediately on `θ = failure`; return `θ` when the two expressions are identical; dispatch to UNIFY-VAR when either side is a variable; recurse on `OP` then `ARGS` for compounds, `FIRST` then `REST` for lists; otherwise fail. UNIFY-VAR must first follow existing bindings in `θ`, then apply the **occur check**, then add `{var/x}`. Return the MGU (unique up to renaming), not a more specific unifier: for $Knows(John,x)$ vs. $Knows(y,z)$ return $\{y/John, x/z\}$, not $\{y/John, z/John, x/John\}$.
10. **Compose substitutions** instead of applying them repeatedly: $SUBST(COMPOSE(\theta_1,\theta_2),p) = SUBST(\theta_2, SUBST(\theta_1,p))$. In backward chaining the recursive call uses $COMPOSE(\theta', \theta)$, and each success's substitution must be applied to the remaining subgoals (so that by the last conjunct of $Criminal(West)$, $z$ is already bound to $Nono$).
11. **Forward chaining**: repeat { for each rule, standardize apart, find all $\theta$ matching all premises against KB facts, derive $SUBST(\theta,q)$; skip $q'$ if it is a **renaming** of a known sentence; add to `new`; test $UNIFY(q', \alpha)$ and return the first success } until `new` is empty; then add `new` to KB and iterate. Optimise in this order: incremental triggering (only rules with a premise unified by a fact new at $t-1$), then conjunct ordering (most constrained conjunct first), then indexing/rete, then magic sets if irrelevant facts dominate.
12. **Backward chaining**: maintain a goal stack and $\theta$; take `FIRST(goals)`, apply $\theta$, find clauses whose head unifies, push the body on the stack, recurse with $COMPOSE(\theta',\theta)$; return $\{\theta\}$ when the stack is empty. Guard against loops: depth limit, iterative deepening, or memoize/tabling subgoal solutions.
13. **Resolution**: negate the goal, add it to the clause set, and repeatedly (i) pick two clauses, (ii) **standardize apart**, (iii) resolve on a complementary pair with MGU $\theta$, (iv) **factor** any clause whose literals are unifiable, applying the unifier to the whole clause, (v) simplify (merge identical literals, discard tautologies), until the empty clause appears. Binary resolution without factoring is **incomplete**.
14. **Equality**: either add the three equality axioms plus substitutivity for every predicate/function, or use **demodulation** (unit equality, left-to-right, for simplification) plus **paramodulation** (equality inside a non-unit clause) — only the latter is complete; or use equational unification when the theory is fixed (commutativity, associativity).
15. **Extract answers.** For existential queries, track bindings along the proof. If resolution may bind a query variable differently in different steps, either restrict to a single binding per proof (with backtracking) or add an **answer literal**: negate $\exists w\ Kills(w,Tuna)$ as $\neg Kills(w,Tuna) \vee Answer(w)$ and read the answer off any clause containing only an answer literal ($Answer(Curiosity)$ here; the nonconstructive route yields $Answer(Curiosity) \vee Answer(Jack)$, which is not an answer).

## Phase D — Judge completeness and termination, then report

16. **Separate the three claims**: *sound* (every derived sentence is entailed), *complete for the class* (every entailed sentence is eventually derived), *decidable* (a terminating yes/no procedure exists). Report all three; "complete" never implies "terminates".
17. **Termination analysis**: Datalog → yes, bounded by $p \cdot n^k$ facts; function symbols → no guarantee, and the run may loop forever with no answer; Prolog's depth-first order → can loop even on Datalog (`path(X,Z) :- path(X,Y), link(Y,Z)` before the base clause); resolution → loops when the Herbrand universe generates clauses indefinitely.
18. **Cost estimate**: report the dominant cost — pattern matching per iteration (NP-hard in general, polynomial in data complexity, linear on tree-structured constraint graphs), the $O(2^n)$ index/subsumption-lattice blow-up, or the branching factor of the resolution search.
19. **State what "no answer" means** for this run: "not entailed" is only justified when the procedure is complete *and* terminated; otherwise report "no answer found within the bound; entailment unknown".
20. **Report** the procedure used, the answer bindings, the derivation (spine or proof tree), the termination reason, and the completeness status.

# Quy tắc & ràng buộc (Rules & constraints)

**R1. Always standardize apart before unifying two sentences.** Skipping it causes spurious failures ($Knows(x,Elizabeth)$ vs. the query's $x$).

**R2. Always return an MGU.** A more specific unifier loses answers (it commits variables prematurely).

**R3. Apply the occur check.** Without it, $P(x)$ can unify with $P(F(x))$ and the procedure becomes unsound. If the implementation omits it (as Prolog does), say so and restrict use to cases where it cannot bite.

**R4. Never resolve without factoring when literals are unifiable.** Binary resolution alone is incomplete; factoring must be applied with the unifier to the whole clause.

**R5. Skolemize with functions, not constants, for nested existentials**; scope the Skolem arguments to the enclosing universally quantified variables.

**R6. Resolution proves by refutation only.** Negate the goal; the empty clause is the proof. Resolution does not enumerate all consequences, so do not claim it "generates" the theory.

**R7. Do not use a heuristic as a completeness guarantee.** Unit preference, unit resolution, set of support, input resolution: unit/input resolution are complete only for Horn; set of support is complete only if the rest of the KB is jointly satisfiable; unit preference is a heuristic that can miss proofs.

**R8. Respect the direction of demodulators.** Rewrites are applied left-to-right to a canonical form; running them backwards is not demodulation.

**R9. Renamings are not new facts.** In forward chaining, do not add $q'$ if it is a renaming of a known sentence; otherwise the fixed point is never reached.

**R10. No unsupported "complete" claim.** State the class (Datalog / definite clauses / full FOL) with the guarantee, and cite semidecidability whenever function symbols are present.

**R11. Report nonconstructive answers as such.** "Someone, either Jack or Curiosity" is not an answer to "who?".

# Ví dụ (input → output)

## Example 1 — choose forward chaining (Datalog)

Input: KB = crime clauses (9.3)–(9.10), no function symbols; query $Criminal(West)$.
Choice: definite clauses, no functions → forward chaining is complete and terminating.
Run: iteration 1 triggers (9.6) $\{x/M1\}$ → $Sells(West,M1,Nono)$, (9.7) $\{x/M1\}$ → $Weapon(M1)$, (9.8) $\{x/Nono\}$ → $Hostile(Nono)$; iteration 2 triggers (9.3) $\{x/West, y/M1, z/Nono\}$ → $Criminal(West)$; iteration 3 adds nothing → fixed point.
Output: `true` (ground query). Bound: at most $p \cdot n^k$ facts, so termination is guaranteed; data complexity polynomial.

## Example 2 — MGU computation

Input: MGU of $Knows(John,x)$ and $Knows(y,z)$.
Run: compounds match on $Knows$; unify $\{John,y\}$ → $\{y/John\}$; unify $\{x,z\}$ → $\{x/z\}$ (either direction, choose one).
Output: $\{y/John, x/z\}$. Reject $\{y/John, z/John, x/John\}$ — more specific, obtainable from the MGU by $\{z/John\}$.

## Example 3 — backward chaining trace (crime)

Input: query $Criminal(West)$.
Run: FOL-BC-ASK with goals $[Criminal(West)]$; unify with (9.3)'s head, new goals $[American(West), Weapon(y), Sells(West,y,z), Hostile(z)]$; $American(West)$ is a fact → no subgoals; $Weapon(y)$ → $Missile(y)$ → $Missile(M1)$ → $\{y/M1\}$; $Sells(West,M1,z)$ → $Missile(M1) \wedge Owns(Nono,M1)$ → fact; $Hostile(z)$ with $z$ already bound to $Nono$ → $Enemy(Nono,America)$ → fact.
Output: `true`; the goal stack values form the proof tree of Figure 9.7.

## Example 4 — resolution with factoring (Curiosity/Tuna)

Input: clauses A1 $Animal(F(x)) \vee Loves(G(x),x)$; A2 $\neg Loves(x,F(x)) \vee Loves(G(x),x)$; B $\neg Animal(y) \vee \neg Kills(x,y) \vee \neg Loves(z,x)$; C $\neg Animal(x) \vee Loves(Jack,x)$; D $Kills(Jack,Tuna) \vee Kills(Curiosity,Tuna)$; E $Cat(Tuna)$; F $\neg Cat(x) \vee Animal(x)$; $\neg G$ $\neg Kills(Curiosity,Tuna)$.
Run: D with $\neg G$ → $Kills(Jack,Tuna)$; with F,E → $Animal(Tuna)$; with B on $Animal(Tuna)$ and $Kills(Jack,Tuna)$ → $\neg Loves(z,Jack)$; C with F,E on $Animal(Tuna)$ → $Loves(Jack,Tuna)$; A2 and C need **factoring** to derive $Loves(G(Jack),Jack)$, which then contradicts $\neg Loves(z,Jack)$.
Output: empty clause → the goal is entailed; answer literal yields $Answer(Curiosity)$.

## Example 5 — detect a non-terminating backward chain

Input: `path(X,Z) :- path(X,Y), link(Y,Z).` / `path(X,Z) :- link(X,Z).` with $link(a,b)$, $link(b,c)$; query `path(a,c)`.
Run: left-recursive clause tried first → subgoal `path(a,Y)` recurses on itself with growing stack, never reaching the base clause.
Output: no answer, nontermination despite entailment → Prolog is incomplete here. Remedies: reorder clauses (base case first), iterative deepening, tabling/memoization, or switch to forward chaining (which needs 62 inferences on the layered graph where Prolog needs 877).

## Example 6 — answer extraction

Input: query $\exists w\ Kills(w,Tuna)$ over the same clauses.
Run: $\neg Kills(w,Tuna)$ resolves with D to $Kills(Jack,Tuna)$, which resolves again with $\neg Kills(w,Tuna)$ → empty clause with $w$ bound differently in the two steps.
Output: report **nonconstructive** ("either Jack or Curiosity"); to get a definite answer add $Answer(w)$ to the negated goal and take $Answer(Curiosity)$, or restrict to one binding per proof and backtrack.

# Lỗi thường gặp & cách xử lý (Common errors)

| Error | Symptom | Fix |
|---|---|---|
| No standardizing apart | unification fails although a unifier exists ("everyone knows Elizabeth" case) | rename variables of one sentence before matching |
| Returning a non-MGU | some answers never found; proof needs extra instantiations | return the most general unifier; confirm the other unifier is obtainable from it |
| Occur check omitted | unsound inference, e.g. unifying a variable with a term containing it | add the occur check, or document the omission and avoid cyclic terms |
| Binary resolution without factoring | a refutation exists but is never found | factor unifiable literals, applying the unifier to the whole clause |
| Skolem constant where a function is needed | wrong meaning; over-strong or over-weak sentence | make the Skolem term a function of the enclosing universal variables |
| Renaming counted as new | forward chaining never reaches a fixed point | skip conclusions that are renamings of known sentences |
| Forward chaining on irrelevant facts | huge slow derivation of useless conclusions | restrict rules, use backward chaining, or rewrite with magic sets |
| Backward chaining loops | no answer although the query is entailed | depth limit / iterative deepening / tabling; or reorder clauses |
| Claiming "not entailed" from a bounded run | false negative in a semidecidable logic | report "not found within bound"; only claim non-entailment when the class is decidable |
| Using Prolog `=` as logical equality | `morningstar = eveningstar` fails even if the identity holds | add explicit equality axioms, or use paramodulation |
| Nonconstructive answer accepted | "someone" returned for "who?" | answer literal or single-binding restriction |
| Unit preference assumed complete | a proof is missed | treat it as a heuristic; combine with a complete strategy |
| Set of support chosen badly | incompleteness | ensure the complement is jointly satisfiable; use the negated query as support |
| Demodulation claimed complete | equality reasoning incomplete | add paramodulation, or use equational unification |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] The KB was classified (Datalog / definite / Horn / full FOL / with equality) and the class is stated.
- [ ] The chosen procedure is justified against the class, with the guarantee it provides.
- [ ] Every unification used an MGU, with sentences standardized apart and the occur check applied (or its omission documented).
- [ ] Resolution runs used CNF (skolemization correct) and included factoring where literals were unifiable.
- [ ] The answer is reported as a binding list (or "no answer"), and each binding is traceable to a derivation step.
- [ ] Soundness, completeness-for-the-class, and decidability are reported as three separate claims.
- [ ] The termination outcome is explained by the class (bounded for Datalog; unbounded with function symbols; order-dependent for Prolog).
- [ ] A "no answer" result is labelled "not found within the bound" unless the class is decidable and the run terminated.
- [ ] Cost drivers are reported (matching per iteration, index/lattice size, resolution branching).
- [ ] Any nonconstructive answer is flagged, with the remedy named.
- [ ] The derivation is recorded in a reproducible form (proof tree, spine, or iteration trace).

# Tham chiếu knowledge base (KB references)

- [Chapter 9 — Inference in FOL](../../knowledge_base/topics/09_inference_fol.md): 9.1 UI/EI and propositionalization, 9.2 unification (UNIFY, MGU, occur check, storage/retrieval), 9.3 forward chaining (FOL-FC-ASK, Datalog bound, rete, magic sets), 9.4 backward chaining (FOL-BC-ASK, COMPOSE, Prolog, CLP), 9.5 resolution (CNF, factoring, completeness, equality, strategies, OTTER, PTTP).
- [Chapter 8 — First-Order Logic](../../knowledge_base/topics/08_first_order_logic.md): the vocabulary and sentence forms being processed, plus the debugging style used when a query fails.
- [Glossary (group 4)](../../knowledge_base/_contrib/glossary_g4.md): unifier, MGU, occur check, definite clause, Datalog, Horn clause, resolvent, factoring, paramodulation, refutation-complete, Herbrand universe.
- [Facts & data (group 4)](../../knowledge_base/_contrib/facts_g4.md): the numeric bounds and identifiers used in the cost analysis ($p \cdot n^k$, 877 vs. 62 inferences, $O(2^n)$ lattice, 5 PTTP changes, 4 OTTER parts).
- [Coverage map (group 4)](../../knowledge_base/_contrib/coverage_g4.md): source page for each algorithm and strategy.
- Companion skill: [write-first-order-knowledge-base](../write-first-order-knowledge-base/SKILL.md).

# Nguồn gốc (Provenance)

- Source: AIMA 2nd edition (Russell & Norvig), Chapter 9 "Inference in First-Order Logic", book pp.272–319 = PDF pp.301–348 (`raw/book/chapters/09_inference_fol.md`).
- Algorithms reproduced from the book's figures: UNIFY/UNIFY-VAR (Figure 9.1, p.278), FOL-FC-ASK (Figure 9.3, p.282), FOL-BC-ASK (Figure 9.6, p.288), OTTER (Figure 9.14, p.307). The occurrence-check, composition, CNF, factoring, demodulation/paramodulation and strategy rules come from pp.276–278, 288, 295–298, 303–306.
- The decision table in Phase A tabulates the chapter's own claims: Datalog decidable and polynomial (pp.281–283, 310), semidecidability with function symbols (pp.275, 283), unit/input resolution complete only for Horn, set-of-support conditions, linear resolution complete (pp.304–306).
- Worked traces (crime forward/backward, Curiosity/Tuna, the `path` loop) are the book's own examples on pp.281–282, 288, 292–294, 297–300.
- Nothing in this skill is drawn from outside the source; the tables and checklists are the compiler's organisation of that material.

# Phụ lục — mẫu nhanh & checklist (Appendix: quick template & checklist)

```
KB CLASS: Datalog | definite+functions | Horn | full FOL | with equality
QUERY: <sentence>        ANSWERS NEEDED: one | all
PROCEDURE: FC | BC | resolution (+factoring) | resolution+paramodulation
PREP: standardize apart ✔ | CNF (steps: impl → ¬in → std vars → skolem → drop ∀ → distribute) ✔
RUN LOG: step i: clauses/goals, θ (MGU), derived sentence
ANSWER: {bindings} | no answer within bound
SOUNDNESS: yes
COMPLETENESS FOR CLASS: yes/no (why)
DECIDABILITY: decidable (bound p·n^k) | semidecidable (may loop)
TERMINATION: fixed point after k iterations | depth bound hit | loop detected (reason)
COST DRIVERS: matching per iteration | index size O(2^n) | branching factor
CAVEATS: occur check omitted? nonconstructive answer? equality via axioms only?
```

Quick checklist: classify first · least general complete method · standardize apart · MGU only · occur check · factor · skolemize correctly · skip renamings · bound the search · separate sound/complete/decidable · never call a bounded failure "not entailed" · report bindings and proof.
