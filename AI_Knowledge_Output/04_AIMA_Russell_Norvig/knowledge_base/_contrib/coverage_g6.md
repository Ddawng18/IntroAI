---
source: AIMA 2nd edition, Chapter 12 (PDF 446-490) + Chapter 13 (PDF 491-520)
topics: [coverage, section map, algorithm inventory, figure inventory, traceability]
last_processed: 2026-12-09
---

# Coverage g6 — Bảng phủ nội dung (Chương 12 và Chương 13)

Every numbered section, every named figure, every named algorithm/pseudocode routine, every footnote of substance and every exercise block of the two assigned chapters, with the KB location that handles it. Paths are relative to this file. "Trang" is the PDF page (book page in parentheses; book page = PDF page − 29).

Legend for "Được xử lý ở": **C12** = [12_planning_real_world.md](../topics/12_planning_real_world.md); **C13** = [13_uncertainty.md](../topics/13_uncertainty.md); **SK-P** = [SKILL.md plan-under-uncertainty](../../skill_set/plan-under-uncertainty/SKILL.md); **SK-B** = [SKILL.md apply-probability-and-bayes](../../skill_set/apply-probability-and-bayes/SKILL.md); **GL** = [glossary_g6.md](./glossary_g6.md); **FA** = [facts_g6.md](./facts_g6.md).

## A. Chapter 12 — Planning and Acting in the Real World

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we see how more expressive representations…") + motivation | 446 | C12 opening | names the four real-world applications: Hubble scheduling, factories, military logistics |
| **12.1 Time, schedules, and resources** | 446–451 | C12 §12.1; **SK-P** Step 2 | why STRIPS/situation calculus cannot express duration or "when" |
| New term: JOB SHOP SCHEDULING | 446 | GL; C12 §12.1 | definition quoted verbatim |
| Figure 12.1 — two-car assembly problem (`Init`/`Goal`/3 actions) | 447 | C12 §12.1 (code block); FA | reproduced; E1→C1 duration conflict flagged |
| New term: `Duration(d)` as an effect | 447 | GL; C12 | Exercise 12.1a asks why it is an effect |
| Critical path method (CPM) + path + critical path | 447 | C12 §12.1; GL (4 rows); **SK-P** Step 2.4 | "two paths in Figure 12.2" |
| ES / LS / slack / schedule | 447–448 | C12 §12.1; GL (4 rows); FA | 85 min, 15-min slack, 0 slack on critical path |
| Figure 12.2 — partial-order solution + timeline with `[ES, LS]` | 448 | C12 §12.1 | grey rectangles = executable windows; unoccupied part = slack |
| ES/LS dynamic-programming definition | 448 | C12 §12.1 | **display formulas lost to text layer** — reconstructed as prose, flagged |
| Complexity `O(Nb)` of the critical path algorithm | 448–449 | C12 §12.1; FA | "the problem … is quite easy to solve" |
| **Scheduling with resource constraints** (subsection) | 449–451 | C12 §12.1; **SK-P** Step 2.5 | hoist example makes the 85-min schedule infeasible |
| Footnote 1 — consumable resources handled in the standard framework | 449 | C12 warnings; GL "consumable resource"; FA | points to Exercise 12.2 |
| New terms: RESOURCES, REUSABLE RESOURCE, `RESOURCE: R(k)` | 449 | GL (3 rows); C12; **SK-P** rule 3 | why an ordinary effect cannot model a reusable resource |
| New term: AGGREGATION (`Inspectors(2)` vs `Inspector(I1)`) | 449 | GL; C12; **SK-P** Step 2.3, rule 4 | 10 concurrent inspects vs 9 inspectors ⇒ 10! backtracking |
| Figure 12.3 — problem extended with 3 resources | 450 | C12 §12.1 | resource fields in all three actions |
| Figure 12.4 — optimal resource-constrained schedule | 450 | C12 §12.1; FA | **115** minutes; two schedules exist, the optimal one shown |
| NP-hardness of resource-constrained makespan | 449–450 | C12; FA; **SK-P** rule 2 | "often seen in practice as well as in theory" |
| 1963 challenge problem (10 machines, 10 jobs, 100 actions; unsolved 23 years) | 450 | C12; FA | Lawler et al., 1993 |
| Approaches: branch-and-bound, simulated annealing, tabu search, CSP | 450 | C12; FA; **SK-P** Step 2.5 | source points to Part II |
| New term: MINIMUM SLACK (heuristic) | 450–451 | GL; C12; **SK-P** Step 2.5 | mirrors most-constrained-variable; yields **130** not 115 |
| "Plan first, schedule later" vs integrated planning+scheduling | 451 | C12 §12.1; **SK-P** Step 2.6 | integrated = active research area (stated as such) |
| **12.2 Hierarchical task network planning** | 451–459 | C12 §12.2; **SK-P** Step 4 | printed heading absent from text layer; position derived from running head |
| New terms: HIERARCHICAL TASK NETWORK, ACTION DECOMPOSITION, PRIMITIVE ACTION | 451–452 | GL (3 rows); C12 | contractor-vs-landscaper example of "primitive" |
| Pure HTN vs hybrid POP+HTN; STRIPS action ⇒ decomposition (Ex. 12.6) | 452 | C12; GL "pure HTN planning"; **SK-P** Step 4.5 | every STRIPS description can become a decomposition |
| New term: PLAN LIBRARY + `Decompose(a, d)` | 452 | GL; C12 | methods extracted and instantiated |
| Figure 12.5 — `BuildHouse` decomposition | 453 | C12 §12.2 | figure text partly garbled; decomposition reproduced in C12 |
| Figure 12.6 — action descriptions + detailed decomposition | 453 | C12 (code block) | `STEPS`/`ORDERINGS`/`LINKS` structure preserved |
| New terms: EXTERNAL PRECONDITIONS, EXTERNAL EFFECTS (`Land`, `Money`; `House`, `¬Money`) | 452–453 | GL (2 rows); C12 | supplied by `Start` / read off `Finish` |
| New terms: PRIMARY EFFECT, SECONDARY EFFECT | 452 | GL (2 rows); C12 | only primary effects may achieve goals |
| Footnote 2 — bankruptcy example of an unexpected plan | 453 | C12 §12.2 | plan hidden by restricting goal achievement to primary effects |
| Correctness of a decomposition ("implements an action correctly") | 453 | GL; C12 | complete + consistent partial-order plan |
| Multiple decompositions; intersection rule for preconditions/effects | 454 | C12; **SK-P** rule 6 | high-level description is a **subset** of every implementation |
| New term: INTERNAL EFFECT (`Permit`, `¬Contract`) + hidden intervals | 454 | GL; C12 | price of information hiding |
| Footnote 3 — `Construction` negates `Permit` | 454 | C12; FA | "otherwise the same permit could be used to build many houses" |
| Modifying POP for decompositions — step 1 (replace action, subtask sharing) | 455 | C12 §12.2; **SK-P** Step 4.4 | "transplant surgery" with `Start`/`Finish` |
| New term: SUBTASK SHARING | 455 | GL; C12 | reuse an existing step that unifies |
| Figure 12.7 — decomposition inside an existing plan | 455 | C12 | `Money` becomes an open condition ⇒ add `GetLoan` |
| Modifying POP — step 2 (orderings must record their reason) | 455–456 | C12; **SK-P** Step 4.4, error 4 | `BuyLand` before `BuildHouse` ≠ before `HireBuilder` |
| Modifying POP — step 3 (re-attach causal links) | 456 | C12 | `BuyLand --Land--> GetPermit`; `PayBuilder --House--> Finish` |
| Footnote 4 — minor extra modifications for high-level conflict resolution | 456 | C12 | "interested reader can consult the papers" |
| Irresolvable conflicts resolvable after decomposition (Figure 12.8, Gift of the Magi) | 456–457 | C12 §12.2; **SK-P** Step 4.5, error 6 | complete HTN planner must forgo many pruning opportunities |
| **Discussion**: pure HTN is undecidable (recursive decompositions) | 456 | C12; GL; **SK-P** error 5; FA | "even though the underlying state space is finite" |
| Three ways out: ban recursion / bound length by `|states|` / hybrid | 456–457 | C12 §12.2; **SK-P** Step 4.5 | hybrid is decidable because POP alone decides existence |
| Cost function discounting decomposition-introduced actions | 457–458 | C12 | larger discount ⇒ more hierarchical solution |
| Subtask sharing: benefits, honeymoon example, `tan(x) − sin(x)` compiler example | 458 | C12 | Taylor coefficients **not recoverable**; flagged, not reconstructed |
| Complexity analysis `d^{(n−1)/(k−1)}` vs `O(bⁿ)` | 458 | C12 (table display); FA; **SK-P** Step 4.5 | "long macros usable across problems are extremely precious" |
| O-PLAN at Hitachi (350 products / 35 machines / 2000+ operations / 30 days / millions of steps) | 459 | C12; FA | the practical argument for HTN |
| Building the plan library by learning + generalization (Ch. 19) | 459 | C12 | "inconceivable that humans could be so competent without such a mechanism" |
| **12.3 Planning and acting in nondeterministic domains** | 459–461 | C12 §12.3; **SK-P** Step 3 | breaks the four classical assumptions |
| Incomplete vs incorrect information; dung-beetle analogy (p. 37) | 459–460 | C12; GL "uncertainty" (cross-ref C13) | "my model of the world is weak, but correct" |
| New terms: BOUNDED / UNBOUNDED INDETERMINACY | 459–460 | GL (2 rows); C12 | coin flip is the bounded example |
| Qualification problem link (Ch. 10) | 460 | C12; **SK-B** "when to use" | unbounded indeterminacy is closely related |
| Four planning methods (sensorless / conditional / replanning / continuous) | 460 | C12 (table); GL (4 rows); **SK-P** Step 3 table | the chapter's central taxonomy |
| New terms: SENSORLESS PLANNING, COERCION, CONDITIONAL PLANNING, SENSING ACTIONS, EXECUTION MONITORING AND REPLANNING, CONTINUOUS PLANNING | 460 | GL (6 rows) | each quoted |
| Paint example: chair and table of unknown colour, worked for all four agent types | 461 | C12 §12.3; **SK-P** Example B | includes the broad-spectrum-antibiotic analogy |
| Replanning agent vs conditional planner on **incorrect** action descriptions | 461 | C12; **SK-P** Example B | repaint the missed spot |
| Car spare tyres / airbags as physical conditional branches; when to branch | 461 | C12; **SK-P** Step 3 | Sahara vs supermarket |
| Explicit limit: no probability/cost trade-off here; Ch. 16 supplies it | 461 | C12; **SK-P** rule 11 | the escalation trigger |
| **12.4 Conditional planning** | 462–469 | C12 §12.4; **SK-P** Step 5 | — |
| **PDF 462 has no text layer** (opening of §12.4 + Equation (12.1)) | 462 | C12 warnings #1; FA | `[KHÔNG RÕ]`; not reconstructed |
| New term: conditional step (`<test>` is a Boolean function of state variables) | 463 | GL; C12 | example `if AtL ∧ CleanL then Right else Suck` |
| New term: GAMES AGAINST NATURE (analogy to two-player games) | 463 | GL; C12; **SK-P** Step 5.1 | minimax ancestry |
| Double Murphy vacuum world; Figure 12.9 game tree | 463 | C12 §12.4 | OR nodes = agent, AND/chance nodes = nature, bold solution |
| Solution definition (goal at every leaf / one action per state node / every outcome branch) | 463 | C12; **SK-P** Step 5.2, acceptance list | three-part criterion |
| **Algorithm: AND-OR-GRAPH-SEARCH** (Figure 12.10, `OR-SEARCH` + `AND-SEARCH`) | 464 | C12 (code block, OCR-cleaned); **SK-P** Step 5.3 | returns a conditional plan, not a move |
| New terms: AND node / OR node | 463 (Fig. 12.9 caption) | GL; C12 | "every outcome must be handled" |
| Cycle handling: state-on-path check; termination in any finite state space | 464 | C12 §12.4; **SK-P** Step 5.4 | does **not** check repeats on other paths (Exercise 12.15) |
| Test minimisation: single-variable if-then-else tests suffice when fully observable | 465 | C12; **SK-P** Step 5.6 | `[Left, if CleanL then [] else Suck]` |
| Triple Murphy world; no acyclic plan; Figure 12.11 | 465 | C12 §12.4 | Equation (12.1) reference unresolvable — see 462 |
| New terms: CYCLIC SOLUTION, LABEL | 465 | GL (2 rows); C12; **SK-P** Step 5.5 | `[L1: Left, if AtR then L1 else …]`; `while AtR do Left` |
| Warning: cyclic plans are potentially infinite loops | 465–466 | C12; **SK-P** Step 5.5, rule 5 | acceptance condition: goal at every leaf, leaf reachable from everywhere |
| **Conditional planning in partially observable environments** (subsection) | 466–469 | C12 §12.4 (sub); **SK-P** Step 5.7 | belief state = state set |
| Figure 12.12 — AND-OR graph over belief states A–D | 466 | C12 §12.4 | alternate double Murphy; local dirt sensing |
| Footnote 8 — belief-state concepts are in §3.6 | 466 | C12 | reading pointer |
| Footnote 9 — "parents with young children" aside | 466 | C12 | recorded, no knowledge content |
| Footnote 10 — branching is caused by **knowledge** outcomes, not physical outcomes | 466 | C12 §12.4 (block quote); **SK-P** Step 5.7 | important conceptual point |
| Three belief-state representations (state sets / logical sentences / knowledge propositions) | 466–468 | C12 §12.4; **SK-P** Step 5.7 | with the cost of each |
| Canonical form (ordered conjunction of literals; open-world assumption) + footnote 11 (BDD) | 468 | C12 | `AtL ∨ ¬CleanR` not representable |
| Footnote 12 — `K` notation also used for circuit-based agents (§7.7) | 468 | C12 | "knows whether" vs "knows that" |
| Counting: `3ⁿ` representable vs `2^(2ⁿ)` belief states; `O(2ⁿ)`-bit worst case | 468 | C12 §12.4; FA | compactness traded for expressiveness |
| New terms: AUTOMATIC SENSING, ACTIVE SENSING, SENSORY ACTIONS | 468 | GL (3 rows); C12 | `CheckDirt`, `CheckLocation` |
| Equation (12.2) — `Left` with knowledge effects (automatic sensing) | 468–469 | C12 (code block) | `when` conditions are **plain** propositions |
| Equation (12.3) — `CheckDirt` sensory action | 469 | C12 (code block) | four knowledge outcomes |
| Invariant: with active sensing, physical actions are deterministic on belief states | 469 | C12; **SK-P** Step 5.8 | only sensory actions branch |
| Complexity: conditional planning is **harder than NP** (all/some check) | 469 | C12; **SK-P** Step 5.9; FA | "the only way out" = ignore some contingencies |
| **12.5 Execution monitoring and replanning** | 470–474 | C12 §12.5; **SK-P** Step 6 | "Murphy's law" framing |
| New terms: ACTION MONITORING, PLAN MONITORING | 470 | GL (2 rows); C12 | simple/weak vs complex/effective |
| New term: REPLANNING AGENT | 470 | GL; C12 | call the planner again; usually repair rather than rebuild |
| Double Murphy replanning example (`[Left]` then `[Suck]`) | 470 | C12 §12.5 | monitoring turns a wrong plan into a recovery |
| Figure 12.13 — **Algorithm: REPLANNING-AGENT** | 471 | C12 (code block, OCR-cleaned); **SK-P** Step 6.2 | keeps both `plan` and `whole-plan` |
| New terms: REPAIR / CONTINUATION; Figure 12.14 schematic | 470–471 | GL (2 rows); C12 | choose `s` as close as possible to the current state |
| Painting example with full `Init`/`Goal`/`Paint`/`Open` | 472 | C12 (code block); **SK-P** Example B | missed green spot ⇒ empty repair, retry `Paint` |
| Plan–execute–replan loops instead of explicit loops | 472 | C12; **SK-P** Step 6.2 | behavioural consequence |
| Plan monitoring: preconditions of the whole remaining plan; too-small paint can | 472 | C12 §12.5; **SK-P** Step 6.1, error 10 | cuts off a doomed plan early |
| New term: SERENDIPITY (accidental success) + footnote 13 (dung beetle) | 473 | GL; C12 | check future points, not just the current one |
| Partial observability: undetectable failures, sensing actions needing plans, recursion | 473 | C12; **SK-P** Step 6.4 | "might never get around to doing anything" |
| Guarantee analysis: dead ends, "eventually", partial conditional plans | 473–474 | C12 §12.5; **SK-P** Step 6.3 | no guarantee under unbounded indeterminacy |
| Futile repairs (wrong hotel card key) + footnote 14 (sphex wasp) | 474 | C12; **SK-P** error 11 | randomise repairs |
| Learning as the other fix (Ch. 21) | 474 | C12 | corrected action descriptions |
| Three remaining shortcomings (no real time, unbounded deliberation, no new goals) | 474 | C12; **SK-P** Step 6.3 | motivates §12.6 |
| **12.6 Continuous planning** | 474–478 | C12 §12.6; **SK-P** Step 7 | "the grand plan of living its life" |
| New term: CONTINUOUS PLANNING AGENT | 474 | GL; C12 | persist indefinitely |
| Blocks-world `Move(x, y)` schema | 474 | C12 §12.6; FA (OCR row) | schema garbled in text layer — flagged |
| Figure 12.15 — state sequence (a)–(d) under interference and clumsiness | 475 | C12 §12.6 | external agent puts D on B; agent drops C on A |
| Figure 12.16 — initial plan (`Move(D,B)` before `Move(C,D)`) | 475 | C12 | `Clear(D)` must persist |
| Figure 12.17 — plan after unsupported links are dropped | 476 | C12 | two open preconditions, `On(D, y)` uninstantiated |
| New term: EXTENSION (extending a causal link) | 477 | GL; C12; **SK-P** Step 7.4 | supply a condition from an earlier step |
| New term: REDUNDANT STEP | 477 | GL; C12 | remove the step and its links |
| Figure 12.18 — redundant `Move(D,B)` dropped | 477 | C12 | — |
| Figure 12.19 — after a failed `Move(C,D)`: no actions, one open goal condition | 477 | C12 | — |
| Figure 12.20 — `Move(C,D)` re-added with new bindings | 478 | C12 | — |
| Figure 12.21 — goal satisfied from the updated `Start`; plan complete | 478 | C12 | then goals are dropped for new ones |
| New term: PLAN FLAW + the seven flaws | 477–478 | GL; C12 (table); **SK-P** Step 7.3 | the completeness of the flaw list is the substance here |
| **Algorithm: CONTINUOUS-POP-AGENT** (Figure 12.22) | 478 | C12 (code block); **SK-P** Step 7.2 | `EFFECTS[Start] ← UPDATE(...)`; `REMOVE-FLAW`; default `NoOp` |
| Problems this agent solves that replanning could not | 478 | C12; **SK-P** Step 7 | real time, serendipity, own goals, future-affecting events |
| **12.7 Multiagent planning** | 478–483 | C12 §12.7; **SK-P** Step 8 | nature is indifferent, agents are not |
| Footnote 15 — UK picnic aside | 478 | C12 | recorded, no knowledge content |
| **Cooperation: joint goals and plans** (subsection) + Figure 12.23 doubles tennis | 479–480 | C12 §12.7 (sub); **SK-P** Example D | `Agents(A,B)`; agent as an action parameter |
| New terms: MULTIAGENT PLANNING, JOINT PLAN | 478–479 | GL (2 rows) | — |
| Plan 1 / Plan 2 and why both are correct but jointly fatal | 480 | C12 §12.7 | collision or unreturned ball |
| New term: COORDINATION + common knowledge requirement | 480 | GL; C12; **SK-P** Step 8.2 | "existence of correct joint plans does not mean the goal will be achieved" |
| **Multibody planning** (subsection) | 480–481 | C12; **SK-P** Step 8.3 | central planner dictating to bodies |
| New terms: MULTIBODY PLANNING, SYNCHRONIZATION | 480 | GL (2 rows) | equal-duration, simultaneous actions assumption |
| New term: JOINT ACTION (with `NoOp`) | 481 | GL; C12 | `⟨NoOp(A), Hit(B, Ball)⟩` |
| Size argument: 10 actions × 5 agents = `10⁵` joint actions | 481 | C12; FA | why enumeration is rejected |
| New term: CONCURRENT ACTION LIST; prohibited vs required concurrency | 481–482 | GL; C12 (code blocks) | `¬Hit(B,Ball)` vs `Carry(B,cooler,…)` |
| Three differences from POP (`=`, `≼`, instantiate required, prohibited as constraints) | 482 | C12 §12.7; **SK-P** Step 8.3 | extension to HTN/partial observability declared out of scope |
| **Coordination mechanisms** (subsection) | 481–483 | C12; **SK-P** Step 8.4 | — |
| New terms: CONVENTION, SOCIAL LAWS | 481–482 | GL (2 rows) | "stick to your side" vs "one player always stays at the net" |
| Domain-specific vs domain-independent conventions (same algorithm / alphabetic first) | 482–483 | C12 §12.7 | cost vs robustness |
| Evolutionary conventions: social insects, language, boids (3 rules) | 483 | C12; GL "boids", "emergent behavior" | separation / cohesion / alignment |
| New term: PLAN RECOGNITION ("Mine!" / "Yours!") | 483 | GL; C12; **SK-P** Step 8.4 | one action can disambiguate the joint plan |
| New term: JOINT INTENTION + the `Feasible`/`CommonKnowledge` axiom schema | 483–484 | GL; C12 (formula) | designers vs deliberative agents |
| **Competition** (subsection) | 483→484 | C12; GL; **SK-P** Step 8.5 | four required capabilities; no joint-plan commitment |
| Conditional planning vs minimax for competition; open problem of minimax+POP/HTN | 483 | C12; FA | pointer to §17.6 game theory |
| **12.8 Summary** (9 bullets) | 483–484 | C12 §12.8 | printed order scrambled by the two-column layout; presented in logical order |
| Bibliographical and historical notes (planners, schedulers, systems, complexity results) | 484–487 | C12 (provenance list); FA §C (~70 rows) | every named system + year captured in FA |
| Exercises 12.1–12.21 | 488–490 | C12 (drawn on where relevant); FA | cited: 12.1, 12.2, 12.6, 12.15, 12.16; the rest not summarised |

## B. Chapter 13 — Uncertainty

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we see what an agent should do when not all is crystal clear") | 491 | C13 opening | — |
| **13.1 Acting under uncertainty** | 491–496 | C13 §13.1; **SK-B** "when to use" | epistemological commitment of logical agents |
| Wumpus-world motivation (two possible pit squares, must take a chance) | 491 | C13 §13.1 | — |
| Plan `A₉₀` airport example; the qualification problem resurfaces | 491 | C13 §13.1; **SK-B** rule 1 context | "as long as my car doesn't break down…" |
| Three attempted escapes (conditional planning / incorrect theory / probability) | 491–492 | C13 §13.1 | why none is adequate except probability |
| What "the right thing to do" means: expected performance measure | 492 | C13 §13.1 | depends on goal importance **and** likelihood |
| **Handling uncertain knowledge** (subsection) — toothache/cavity FOL rules | 492–493 | C13 §13.1 (sub) | six-step breakdown of the logical approach |
| New terms: LAZINESS, THEORETICAL IGNORANCE, PRACTICAL IGNORANCE | 492–493 | GL (3 rows); C13 (table) | the three reasons FOL fails |
| New term: DEGREE OF BELIEF / PROBABILITY THEORY; the 0.8 example | 493 | GL (2 rows); C13 | "80% of all situations indistinguishable from the current one" |
| Degree of belief vs degree of truth; fuzzy logic pointer (§14.7) | 493 | C13 (emphasis); **SK-B** rule 1; GL | "0.8 does not mean 80% true" |
| New term: EVIDENCE; ace-of-spades example (1/52 → 0 or 1) | 493 | GL; C13; FA | entailment analogy |
| Footnote 1 — probability changes ≠ world changes (mechanisms in Ch. 15) | 494 | C13 | — |
| Prior/unconditional vs posterior/conditional probability | 494 | C13; GL (2 rows) | "all probability statements must indicate the evidence" |
| **Uncertainty and rational decisions** (subsection) — `A₉₀`/`A₁₂₀`/`A₁₄₄₀` | 494–495 | C13 §13.1 (sub) | 95% is not automatically rational |
| New terms: PREFERENCES / OUTCOMES / UTILITY THEORY | 494 | GL (3 rows); C13 | utility of a state is agent-relative; jalapeño ice cream |
| New term: DECISION THEORY = probability + utility | 494 | GL; C13; **SK-B** | — |
| New term: principle of Maximum Expected Utility (MEU) | 495 | GL; C13 | "completely general principle" |
| **Design for a decision-theoretic agent** (subsection) + Figure 13.1 `DT-AGENT` | 495 | C13 (code block) | belief-state update → outcome probabilities → argmax expected utility |
| New term: BELIEF STATE (probabilistic sense) | 495 | GL; C13 | distinguish from the §12.4 sense (GL warning) |
| Chapter plan: Ch. 14 representation, 15 belief state, 16 utility, 17 complex decisions | 495 | C13 §13.1 | — |
| **Propositions** (subsection) — new term RANDOM VARIABLE | 496–497 | GL; C13 §13.1 (sub) | capitalisation convention; `P(a) = 1 − P(¬a)` lowercase usage |
| New term: DOMAIN; footnote 2 (tuple, not set, to allow ordering) | 496 | GL; C13 | ⟨true, false⟩ |
| New terms: BOOLEAN / DISCRETE / CONTINUOUS RANDOM VARIABLES | 496 | GL (3 rows); C13 | `cavity`, `¬cavity`; Weather domain; inequalities |
| **13.2 Basic probability notation** | 496–500 | C13 §13.2; **SK-B** Step 1 | — |
| New term: ATOMIC EVENT; footnote 3 (sample point as primitive) | 497 | GL; C13 | four atomic events for two Booleans |
| Four properties of atomic events (mutually exclusive, exhaustive, decide every proposition, proposition = disjunction) | 497–498 | C13 §13.2; **SK-B** Step 2 | Exercise 13.4 asks for proofs |
| New term: PRIOR / UNCONDITIONAL PROBABILITY (`P(cavity) = 0.1`) | 497 | GL; C13 | "can be used only when there is no other information" |
| New terms: PROBABILITY DISTRIBUTION (`P(Weather) = ⟨0.7,0.2,0.08,0.02⟩`) | 498 | GL; C13; FA | vector notation |
| New terms: JOINT / FULL JOINT PROBABILITY DISTRIBUTION (4×2 table; 2×2×4 = 16 entries) | 498 | GL (2 rows); C13; **SK-B** Step 3.1 | "any probabilistic query can be answered" |
| Footnote 4 — notation rule: distribution covers all values of capitalised variables | 498 | C13 | `P(Weather, cavity)` is a 4-vector |
| New term: PROBABILITY DENSITY FUNCTION; Berkeley temperature example | 499 | GL; C13; FA | `0.125/°C`; lim definition; units |
| New terms: CONDITIONAL / POSTERIOR PROBABILITY; `P(cavity | toothache) = 0.8` | 499 | GL; C13 | prior as the special case `P(cavity | {})` |
| Equation (13.1) — definition of conditional probability | 499 | C13; **SK-B** Step 4.1 | **display formula lost** — reconstructed from the product rule and later re-citations |
| New term: PRODUCT RULE (`P(a ∧ b) = P(a|b)P(b)`, both directions, distribution form) | 499 | GL; C13; **SK-B** Step 4.2 | "not a matrix multiplication of the tables" |
| Footnote 5 — `|` has the lowest precedence | 500 | C13; **SK-B** rule 5 | `P(a ∧ b | c ∨ d)` |
| Warning: conditional probability is **not** uncertain implication | 500 | C13; **SK-B** rule 3, error 3 | two reasons; `P(cavity | toothache ∧ cavity) = 1.0` |
| **13.3 The axioms of probability** | 500–504 | C13 §13.3; **SK-B** Step 3.2 | — |
| Axioms 1–3 (bounds; true = 1, false = 0; disjunction) | 500 | C13; **SK-B** Step 3.2, rule 4 | **display formulas lost** — reconstructed and justified |
| New term: KOLMOGOROV'S AXIOMS | 500 | GL; C13 | — |
| Box: frequentist / objectivist / subjectivist interpretations | 501–502 | C13 (own subsection); GL (4 rows) | reference class problem |
| Reference class problem (weight to the gram, mother's maiden name) | 501–502 | C13; GL | "vexing problem in the philosophy of science" |
| New term: PRINCIPLE OF INDIFFERENCE (Laplace 1816; Keynes 1921) | 502 | GL; C13; FA | — |
| Inductive logic: Carnap's programme and its limits | 502 | C13; GL; FA | "no unique inductive logic exists" |
| **Using the axioms of probability** (subsection) — derivation of `P(¬a) = 1 − P(a)` | 502 | C13 §13.3 (sub); **SK-B** Step 3.2 | four-line derivation reproduced |
| Sum-to-1 for a single variable and for any joint (megavariable argument) | 502–503 | C13; **SK-B** Step 3.2 | footnote 6: integral for continuous variables |
| Equation (13.2) — `P(a) = Σ_{e ∈ e(a)} P(e)` | 503 | C13; **SK-B** Step 2.3 | the computational basis of §13.4 |
| **Why the axioms of probability are reasonable** (subsection) — de Finetti's betting argument | 502–504 | C13 §13.3; **SK-B** rule 4 | 1931; incoherent beliefs ⇒ guaranteed loss |
| Equation (13.3) — the inconsistent belief set `0.4 / 0.3 / 0.8` | 503 | C13; FA | **display formula lost**; recovered from Figure 13.2 |
| Figure 13.2 — the three bets that lose in every outcome | 503 | C13 (table); FA ⚠ | column sums −11/−1/−1/−1; explained |
| Footnote 7 — small stakes / Savage 1954 | 503 | C13 | objection and answer |
| "Refusing to bet is like refusing to allow time to pass" | 503 | C13; **SK-B** rule 4 | the argument's crux |
| Cox (1946) and Carnap (1950) arguments; practical success as the real converter | 504 | C13; FA | — |
| **13.4 Inference using full joint distributions** | 504–506 | C13 §13.4; **SK-B** Step 4 | "the full joint distribution as the knowledge base" |
| Figure 13.3 — full joint table for Toothache/Cavity/Catch | 504 | C13 (table); FA (8 cells); **SK-B** Example B | one cell OCR-damaged; corrected and proved |
| `P(cavity ∨ toothache) = 0.28` by summing six cells | 504 | C13; FA | — |
| New terms: MARGINAL PROBABILITY, MARGINALIZATION (summing out) | 504 | GL (2 rows); C13; **SK-B** Step 4.4 | footnote 8: actuaries' margins |
| Equation (13.4) — marginalisation rule | 504 | C13; **SK-B** Step 4.4 | — |
| New term: CONDITIONING + Equation (13.5) | 505 | GL; C13; **SK-B** Step 4.4 | — |
| `P(cavity | toothache) = 0.6` and `P(¬cavity | toothache) = 0.4` | 505 | C13; FA | both shown with their sums |
| New term: NORMALIZATION constant `α` (= 1/P(e)) | 505 | GL; C13; **SK-B** Step 4.3, rule 6 | `α(0.12, 0.08) = ⟨0.6, 0.4⟩` |
| Equation (13.6) — the general query `P(X|e) = α Σ_y P(X,e,y)` | 505–506 | C13; **SK-B** Step 4.3 | `X`/`E`/`Y` naming |
| **Algorithm: ENUMERATE-JOINT-ASK** (Figure 13.4) + `ENUMERATE-JOINT` | 506 | C13 (code block, OCR-cleaned); **SK-B** Step 4.6 | complete but `O(2ⁿ)` |
| Why the tabular full joint is not a practical tool (thousands of variables; no data for each cell) | 506 | C13; **SK-B** rule 10 | "theoretical foundation on which more effective approaches may be built" |
| **13.5 Independence** — the Weather extension (32 entries = 4 editions of 8) | 506–507 | C13 §13.5; FA | product rule derivation |
| Equation (13.7) — `P(Weather | toothache, catch, cavity) = P(Weather)` | 507 | C13 | "unless one is in the deity business" |
| New term: INDEPENDENCE (marginal / absolute) + Equation (13.8), three equivalent forms | 507 | GL; C13; **SK-B** Step 3.3 | Exercise 13.7 asks for equivalence proof |
| Figure 13.5 — two factorisations (weather; independent coin flips) | 507 | C13 | — |
| Boundary of independence assertions (any indirect connection breaks it; subsets can still be large) | 508 | C13; **SK-B** Step 3.4 | motivates §13.6 |
| **13.6 Bayes' rule and its use** | 508–511 | C13 §13.6; **SK-B** Step 5 | — |
| Equation (13.9) — Bayes' rule + multi-valued form | 508 | C13; **SK-B** Step 5.1 | "underlies all modern AI systems for probabilistic inference" |
| Equation (13.10) — conditionalised on background evidence `e` | 508 | C13; **SK-B** Step 5.1 | Exercise 13.9 asks for the proof |
| Footnote 9 — Strunk & White on "Bayes's" vs "Bayes'" | 508 | C13 | recorded |
| **Applying Bayes' rule: the simple case** (subsection) — meningitis | 509–510 | C13 §13.6 (sub); **SK-B** Example A | `P(m|s) = 1/5000`; OCR digits corrected with proof |
| Equation (13.11) — `P(Y|X) = αP(X|Y)P(Y)` | 509 | C13; **SK-B** Step 5.1 | avoids estimating `P(e)` |
| Why causal knowledge is robust and diagnostic knowledge is fragile | 509–510 | C13; **SK-B** Step 5.5, rule 9 | the epidemic argument |
| **Using Bayes' rule: combining evidence** (subsection) | 510–511 | C13 §13.6 (sub); **SK-B** Step 6 | — |
| `α⟨0.108, 0.016⟩ ≈ ⟨0.871, 0.129⟩` read straight off the table | 510 | C13; FA | — |
| Equation (13.12) — the conjunction reformulation and its `2ⁿ` cost | 510 | C13; **SK-B** Step 6.2, error 8 | "what first led researchers away from probability theory" |
| New term: CONDITIONAL INDEPENDENCE + Equations (13.13)/(13.14) | 510–511 | GL; C13; **SK-B** Step 6.3 | stronger than per-value independence |
| Footnote 10 — patient and dentist are distinct individuals | 511 | C13 | — |
| Decomposition of the joint; 7 → 5 independent numbers; `O(n)` vs `O(2ⁿ)` | 511 | C13; FA; **SK-B** Step 6.4, rule 10 | "one of the most important developments in the recent history of AI" |
| New term: SEPARATION (`Cavity` separates `Toothache` and `Catch`) | 511 | GL; C13 | common-cause pattern |
| New terms: NAIVE BAYES MODEL / IDIOT BAYES; the product formula | 511 | GL (2 rows); C13; **SK-B** Step 6.5, rule 7 | "works surprisingly well even when the assumption is false" |
| Learning naive Bayes distributions (Ch. 20) | 511 | C13 | — |
| **13.7 The Wumpus World Revisited** | 512–515 | C13 §13.7; **SK-B** Example C; **SK-P** context | — |
| Figure 13.6 — stuck after breezes in `[1,2]` and `[2,1]`; Known/Fringe/Other partition | 512–513 | C13 §13.7 | logical agent can conclude nothing |
| Variables `P_{ij}`, `B_{ij}` (breeze variables only for observed squares) | 512 | C13 §13.7 | — |
| Full joint factorisation + Equation (13.15) `∏ P(P_{ij})`; `0.2ⁿ × 0.8^{16−n}` | 513 | C13; FA | — |
| Evidence encoding `b = ¬b₁,₁ ∧ b₁,₂ ∧ b₂,₁`, `known = ¬p₁,₁ ∧ ¬p₁,₂ ∧ ¬p₂,₁` | 513 | C13 | — |
| Naive summation: 12 unknown squares ⇒ `2¹² = 4096` terms | 513 | C13; FA; **SK-B** Step 8.1 | — |
| Fringe/Other partition and the conditional-independence manipulation | 513–514 | C13 §13.7 (four-line derivation); **SK-B** Step 8.2 | "a small matter of algebra" |
| Figure 13.7 — consistent fringe models and their priors | 514 | C13; FA | 3 models with `P₁,₃ = true`, 2 with false |
| `P(P₁,₃|known,b) = ⟨0.31, 0.69⟩`; `P(P₂,₂|known,b) ≈ 0.86` | 514 | C13; FA; **SK-B** Example C | "The wumpus agent should definitely avoid [2,2]!" |
| Conclusion: formulation + simple algorithms; efficiency from independence | 515 | C13; **SK-P** rule 11 | pointer to Ch. 14 |
| **13.8 Summary** (11 bullets) | 515–516 | C13 §13.8 | — |
| Bibliographical and historical notes (probability history, Bayesian AI) | 516–517 | C13 (provenance); FA §E (~40 rows) | Cardano → Pascal/Fermat → Huygens → Bayes → Kolmogorov → de Finetti/Cox/Savage |
| Exercises 13.1–13.19 | 518–520 | C13 (cited where relevant); FA | cited: 13.2, 13.4, 13.7, 13.18; the rest not summarised |

## C. Cross-source coverage (what this group feeds downstream)

| Hạng mục | Trạng thái | Nơi nhận |
|---|---|---|
| Every NEW TERM of Ch. 12 and Ch. 13 | covered, quoted | [glossary_g6.md](./glossary_g6.md) — **116 rows** (72 for Ch. 12, 44 for Ch. 13) |
| Every number, duration, makespan, complexity result, year and proper name | covered | [facts_g6.md](./facts_g6.md) — **6 tables, ~190 data rows** (A scheduling, B HTN/complexity, C systems/planners, D probability numbers, E history, F corrections) |
| Time/resource scheduling + regime selection + monitoring + multiagent choice | operationalised as a 9-step procedure with a decision table | [SKILL.md plan-under-uncertainty](../../skill_set/plan-under-uncertainty/SKILL.md) |
| Probability modelling, normalisation, Bayes' rule, conditional independence | operationalised as a 9-step procedure with 4 worked examples | [SKILL.md apply-probability-and-bayes](../../skill_set/apply-probability-and-bayes/SKILL.md) |
| Pseudocode (5 routines: `AND-OR-GRAPH-SEARCH`, `REPLANNING-AGENT`, `CONTINUOUS-POP-AGENT`, `ENUMERATE-JOINT-ASK`, `DT-AGENT`) | reproduced in code blocks, OCR-cleaned | C12, C13; skills Step 5.3 / 6.2 / 7.2 / 4.6 |
| Named algorithms without pseudocode (CPM, MINIMUM SLACK, HTN refinement, multibody POP) | procedures described step by step | C12 §12.1–12.2, §12.7; **SK-P** Steps 2, 4, 8 |
| Figures that are diagrams (12.2, 12.5, 12.7–12.9, 12.11–12.12, 12.14–12.21, 13.2, 13.5–13.7) | caption + surrounding prose captured; pixel content not extractable | C12/C13 warnings |
| Tables/figure-text reproduced as markdown tables (13.3 joint table, 13.2 betting table, 12.22 seven flaws, 12.1/12.3 action schemas) | reproduced | C12, C13 |
| Footnotes (Ch. 12: 15 footnotes; Ch. 13: 10 footnotes) | substantive ones placed at their point of use; the two jokes recorded as such | C12 §"Nguồn gốc"; C13 §"Nguồn gốc" |
| PDF 462 (book 433) — no text layer | not recoverable | C12 warnings #1; FA §F |
| Every display equation in Chapter 13 | lost from the text layer; reconstructed with per-formula justification | C13 warnings #1–#3, #7; **SK-B** Provenance |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **One page of Chapter 12 has no text layer at all** (PDF 462 = book 433). It contains the opening of §12.4 and **Equation (12.1)**. Nothing on that page was invented; both topic and facts files mark the gap.
- **All display equations of Chapter 13 were images**, so the text layer lost them. Each formula in C13 is the book's formula, but recovered from the surrounding sentence, the equation numbers the book re-cites, or the arithmetic the book performs — the reasoning is written out at each of the four affected places. A reader checking against a paper copy should verify Eq. (13.1) and axioms 1–3 first.
- **Five OCR defects were resolved with arithmetic proof** rather than guesswork: E1→C1 = 30 min (85 = 60+15+10 and 85−70 = 15); `¬toothache ∧ ¬catch ∧ cavity` = 0.008 (row sums to 0.2); `P(m) = 1/50 000` and `P(s) = 1/20` (must give 1/5000); de Finetti column sums (−11, −1, −1, −1). Each is tabulated in [facts_g6.md](./facts_g6.md) §F with its justification.
- **Three items were deliberately NOT reconstructed**: Austin Tate's PhD thesis year ("197%"), the Taylor-series coefficients for `sin`/`tan`, and the blocks-world `Move(x, y)` schema. Only the prose meaning is asserted.
- **The Chapter 12 summary bullets appear out of order** in the extract because of the two-column layout; C12 presents them in logical order and says so.
- **Exercises are indexed, not solved.** Values that appear only inside exercises (poker hands, 1-in-10,000 disease, fake coin, Athens taxi, three prisoners) are excluded from the facts file as they are posed as problems, not stated as results.
- **Chapters 11 and 14 are outside this assignment**; they appear only as cross-references. Their topic files are produced by other groups, so links to them may be unresolved until those files exist.
- **"Bản đồ tiết mục" page ranges** were verified against running heads, not guessed: e.g. "Section 12.4. Conditional Planning 435" on PDF 464, "Section 12.7. MultiAgent Planning 454" on PDF 483, "Section 13.4. Inference Using Full Joint Distributions 475" on PDF 504.

## Nguồn gốc (Provenance)

- Chapter 12: `knowledge_base/raw/book/chapters/12_planning_real_world.md`, PDF 446–490 (book p.417–461).
- Chapter 13: `knowledge_base/raw/book/chapters/13_uncertainty.md`, PDF 491–520 (book p.462–491).
- Book page = PDF page − 29, as stated in both raw files' front matter and in the task brief.
- Section boundaries cross-checked against the running heads printed at the top of each PDF page and against the figure numbering.

## Chủ đề liên quan (Related)

- [12_planning_real_world.md](../topics/12_planning_real_world.md)
- [13_uncertainty.md](../topics/13_uncertainty.md)
- [glossary_g6.md](./glossary_g6.md)
- [facts_g6.md](./facts_g6.md)
- [Skill: plan-under-uncertainty](../../skill_set/plan-under-uncertainty/SKILL.md)
- [Skill: apply-probability-and-bayes](../../skill_set/apply-probability-and-bayes/SKILL.md)
