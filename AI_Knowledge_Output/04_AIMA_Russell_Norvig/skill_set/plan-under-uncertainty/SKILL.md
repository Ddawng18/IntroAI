---
name: plan-under-uncertainty
description: Choose and apply the right planning technique when actions are nondeterministic, the environment is only partially observable, or other agents are present (conditional/AND-OR, hierarchical HTN, replanning, continuous, multiagent), including time and resource scheduling. Use when a plan must survive outcomes the agent cannot predict, or when a "plan first, execute blind" approach would be unsound.
---

# Mục tiêu (Objective)

Given a planning problem stated in STRIPS/ADL-style terms (or a real-world task that can be stated that way), this skill produces a **defensible choice of planning regime** plus the **artefacts that regime requires**, following Chapter 12 of AIMA 2e:

1. a **schedule** (ES/LS/slack) when actions have durations and resources;
2. a **plan representation** matched to the kind of indeterminacy present (sensorless / conditional / replanning / continuous);
3. a **hierarchical decomposition** when expert "how to do it" knowledge exists;
4. a **monitoring + repair contract** when execution can diverge from the plan;
5. a **coordination mechanism** when the environment contains other agents.

The deliverable is not merely "a plan". It is the plan **plus the explicit list of assumptions under which that plan is claimed to work**, because every technique in Chapter 12 trades a guarantee for tractability.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when at least one of the following holds:**
- Actions have **duration**, consume **reusable** resources (hoists, stations, inspectors) or **consumable** resources (screws, fuel), and the completion time matters — not just the set of actions.
- The action model is **incomplete** (world partially observable, or outcomes not determined) or **incorrect** (the world need not match the model).
- Perception is available at execution time but not at planning time.
- Somebody already knows *how* complex tasks are done and that knowledge can be written as decompositions (HTN).
- There are **other agents** whose plans interact with yours, cooperatively or competitively.

**Do NOT use when:**
- The domain is fully observable, static, deterministic, and the action descriptions are known correct — then classical planning (Chapter 11) is simpler and gives a guarantee; adding machinery here only adds cost.
- The decision hinges on **how likely** an outcome is and on **how much you care** — Chapter 12 has *no* machinery for trading probability of success against plan-construction cost. Escalate to a decision-theoretic treatment (probability + utility; see the `apply-probability-and-bayes` skill and AIMA ch. 13/16/17).
- The state space is finite and tiny: hand-enumerate; the apparatus below is not worth it.

# Đầu vào cần có (Required inputs)

| # | Input | Why it is needed | If missing |
|---|---|---|---|
| 1 | **Action schema** (preconditions, effects), with `Duration(d)` where relevant | base representation for every technique | stop: cannot plan |
| 2 | **Resource inventory** — which resources exist, capacities, reusable vs consumable | scheduling layer | assume unconstrained, and **state that assumption** |
| 3 | **Observability** — fully / partially; which sensors exist; are sensory actions available (active sensing) or automatic | decides sensorless vs conditional vs replanning | assume fully observable and record it as a risk |
| 4 | **Indeterminacy class** — bounded (outcomes enumerable) or unbounded (outcomes unknown/too many) | decides which of the four regimes is legal | default to **replanning** (it degrades gracefully) |
| 5 | **Initial state / belief state** — full state, a state set, or a knowledge-proposition list | needed for conditional planning over belief states | if unknown, sensorless only if coercion is possible |
| 6 | **Goal** (or goal-creation policy, for continuous planning) | termination criterion | stop |
| 7 | **Plan library** — `Decompose(a, d)` methods from a domain expert | HTN efficiency | skip HTN; expect exponential planning |
| 8 | **Agent roster** — how many agents, cooperative or competitive, shared conventions | multiagent layer | assume single agent |

# Quy trình từng bước (Step-by-step procedure)

## Step 1 — Classify the environment in writing

Write one line per axis, and keep it: it is the justification for everything later.

```
Observability : fully | partially (sensors: ...; automatic | active)
Determinism   : deterministic | nondeterministic (bounded | unbounded)
Model quality : complete+correct | incomplete | incorrect
Agents        : 1 | n (cooperative | competitive)
Time/Resources: none | durations only | durations + reusable/consumable resources
```

Anything you cannot determine, mark `[UNKNOWN: reason]` rather than guessing. Chapter 12's whole point is that *which* technique is sound depends on these answers.

## Step 2 — Add the time/schedule layer (only if durations or resources exist)

2.1 Put duration inside the **effect**, not in a separate field: `Duration(d)` as an effect literal (`d` bound to a number). This keeps conditional and disjunctive effects expressible (AIMA Exercise 12.1a).

2.2 Add resources as a **separate field**, never as an ordinary effect: `RESOURCE: R(k)` means the action needs `k` units of `R` and holds them **for its duration**. A reusable resource is both a prerequisite and a *temporary* effect — availability is restored when the action ends, so it cannot be modelled with ordinary add/delete effects. (Consumable resources *can* be modelled with ordinary effects; see Exercise 12.2.)

2.3 **Aggregate indistinguishable objects into quantities**: write `Inspectors(2)`, not `Inspector(I1) ∧ Inspector(I2)`. Rationale from the source: a proposed schedule needing 10 concurrent `Inspect` actions with only 9 inspectors fails **immediately** under aggregation; under individual representation the planner backtracks over **10!** assignments "to no avail".

2.4 Compute the unconstrained schedule with the **critical path method**:
- enumerate paths from `Start` to `Finish` in the partial-order plan;
- the **critical path** is the one with the greatest total duration — it sets the plan's duration;
- assign `ES(Start) = 0`; for each action `B`, once all immediate predecessors have ES, set `ES(B) = max over immediate predecessors A of (ES(A) + duration(A))`; iterate until every action has an ES;
- compute `LS` by the same sweep **backwards from `Finish`**;
- `slack = LS − ES`; actions with **slack 0** lie on the critical path (always true);
- the set of all `(ES, LS)` pairs is the **schedule**. Cost: `O(N·b)` — `N` actions, `b` max branching factor into/out of an action.

2.5 If resources are present, the fastest-completion schedule is **NP-hard** to find. Do **not** claim optimality from CPM. Options in order of honesty:
- run a real scheduler (branch-and-bound, simulated annealing, tabu search, CSP — all mentioned by the source);
- run the **MINIMUM SLACK** heuristic (greedy: repeatedly schedule, among actions whose predecessors are all scheduled, the one with **least slack**, at its earliest start; then update ES/LS). It is the scheduling analogue of *most-constrained-variable*, works well in practice, but **is not optimal** (it returns 130 minutes where the optimum is 115 on the source's car-assembly problem). Always report the number as *heuristic*, not *optimal*.
- or integrate scheduling into planning (detect resource violations the way POP detects causal-link conflicts; estimate completion time in the heuristic). The source calls this an active research area — label it as such rather than presenting it as settled.

2.6 Decide explicitly between **"plan first, schedule later"** (fine when resource constraints are mild or a human does the planning phase) and **integrated planning+scheduling** (necessary when severe resource constraints mean that different legal plans yield very different schedules).

## Step 3 — Choose the planning regime (decision table)

| Indeterminacy | Perception at execution | Regime | What the plan looks like | Guarantee you get |
|---|---|---|---|---|
| none (deterministic) | irrelevant | **classical** (ch. 11) | sequence / partial order | goal achieved if model correct |
| bounded | none needed, and the world can be **coerced** | **sensorless / conformant** | ordinary sequential plan | goal in **all** circumstances, *if* coercion works |
| bounded | sensors in the plan | **conditional / contingency** | tree with `if <test> then … else …` branches and sensing actions | goal in all circumstances the branches cover |
| unbounded | sensors at execution | **execution monitoring + replanning** | a plan plus a repair procedure | goal *eventually*, under no-dead-end + nonzero-success assumptions |
| unbounded | sensors, and goals change over time | **continuous** | a persistent partial-order plan, refined one flaw per cycle | reacts in real time; no termination claim |

Rules for applying the table:
- **Bounded indeterminacy** means the possible effects can be **listed** in the action axioms (a coin lands Heads or Tails). Only then is a plan that "works in all possible circumstances" constructible.
- **Unbounded indeterminacy** means the precondition/effect set is unknown or too large to enumerate (driving, economic planning, military strategy). It is the close relative of the **qualification problem**: you cannot list all preconditions for an action to have its intended effect. Only monitoring + replanning (or continuous planning) copes.
- Do **not** use conditional planning for unbounded indeterminacy — the branch set is not enumerable (AIMA Exercise 12.9).

## Step 4 — If expert decomposition knowledge exists, build an HTN layer

4.1 Write each method as `Decompose(a, d)` where `d` is a **partial-order plan** with `Start`/`Finish`, steps, orderings and causal links.

4.2 For each method identify:
- **external preconditions** = preconditions of steps in `d` supplied by `Start` (i.e. not supplied by another step). Example: `Land`, `Money`.
- **external effects** = effects of steps in `d` not negated by another step (they are `Finish`'s preconditions). Example: `House`, `¬Money`.
- **internal effects** = temporary effects inside `d` (`Permit`, `¬Contract`) — deliberately hidden.
- **primary vs secondary effects**: primary effects (e.g. `House`) may be used to achieve goals; secondary effects (e.g. `¬Money`) only cause conflicts. Restricting goal achievement to primary effects prunes hard but can hide legitimate plans.

4.3 Set the high-level action's preconditions to the **intersection** of the external preconditions of its decompositions, and its effects to the **intersection** of the external effects. State plainly that the high-level description is a **subset** of the truth of every primitive implementation — that is what makes hierarchy cheap.

4.4 To refine a plan: pick a non-primitive action `a'`, unify it with a method head `a` under `θ`, replace `a'` with `d' = SUBST(θ, d)`, then
1. remove `a'`; for each step of `d'` either instantiate a new action or reuse an existing step that unifies (**subtask sharing**); copy `d'`'s internal constraints;
2. re-attach orderings — **do not** assume "everything before `a'` comes before every step of `d'`". Keep the *reason* for each ordering and make the new constraints as relaxed as that reason allows (`BuyLand` before `BuildHouse` does **not** imply `BuyLand` before `HireBuilder`);
3. re-attach causal links: `B --p--> a'` becomes links from `B` to every step of `d'` having `p` as an **external precondition**; `a' --p--> C` becomes links to `C` from the step of `d'` having `p` as an **external effect**. Anything not supplied becomes an **open condition**.

4.5 Two properties to state in the output, not to hide:
- **Pure HTN is undecidable** even with a finite state space, because decompositions may be recursive and the shortest solution can be arbitrarily long. Mitigate by (a) forbidding recursion, (b) bounding solution length by the number of states, or (c) using the **hybrid POP+HTN** planner, which is decidable because POP alone decides existence.
- An **apparently irresolvable conflict** between high-level actions may be resolvable *after* decomposition (the "Gift of the Magi" case: give the gift now, deliver the payment later). A complete HTN planner must therefore forgo pruning that a plain POP planner enjoys — if you prune, say that you may miss solutions.

4.6 Prefer decomposition over adding fresh actions via a **cost discount** on decomposition-introduced actions; the larger the discount, the more hierarchical (and more executable/debuggable) the plan, but the longer the plans generated before any primitive action is added.

## Step 5 — If conditional planning: build and read an AND-OR graph

5.1 Nodes: **state/OR nodes** (agent chooses one action) and **chance/AND nodes** (nature chooses the outcome; every branch must be handled). This is *minimax without an opponent* — the source calls it **games against nature**.

5.2 A solution subtree must satisfy all three: (1) **every leaf is a goal node**; (2) **one action specified at each state node**; (3) **every outcome branch included at each chance node**.

5.3 Run `AND-OR-GRAPH-SEARCH`:

```text
OR-SEARCH(state, problem, path):
    if GOAL-TEST(state) then return empty plan
    if state is on path then return failure
    for each (action, state-set) in SUCCESSORS(state):
        plan ← AND-SEARCH(state-set, problem, [state | path])
        if plan ≠ failure then return [action | plan]
    return failure

AND-SEARCH(state-set, problem, path):
    for each s_i in state-set:
        plan_i ← OR-SEARCH(s_i, problem, path)
        if plan_i = failure then return failure
    return [if s_1 then plan_1 else if s_2 then plan_2 … else plan_n]
```

5.4 Keep the **state-on-path** check. It does not prove "no solution from here"; it proves that any acyclic solution is reachable from the earlier incarnation of the state, so the new incarnation is redundant. With this check the algorithm terminates in every **finite** state space (every path reaches a goal, a dead end, or a repeated state).

5.5 If no acyclic plan exists, consider a **cyclic solution** with labels: `[L1: Left, if AtR then L1 else if CleanL then [] else Suck]` (`while AtR do Left`). Accept it only if **every leaf is a goal** and **a leaf is reachable from every point in the plan** — and state that such loops are **potentially infinite**, since nothing in the action model says the action will eventually succeed.

5.6 Minimise tests when you can: a series of if-then-else tests on **single variables** always suffices to split a state set into singletons **provided the state is fully observable**, so full-state tests are not necessary.

5.7 **Partially observable case.** The search space becomes an AND-OR graph **of belief states**; the same algorithm applies. Pick a belief-state representation and say which one:
- **set of full state descriptions** — exact but up to `O(2^n)` states of size `O(n)`;
- **logical sentence** — exact, but needs a **canonical** form for state-repeat checking (conjunction of literals ordered by proposition name; general canonical form = BDD), and `AtL ∨ ¬CleanR` is not expressible in the simple form;
- **knowledge propositions** (`K(P)`, closed-world) — most vivid for sensing, `3^n` representable belief states vs `2^(2^n)` true belief states, i.e. `O(n)` bits per state against an `O(2^n)`-bit worst case.

5.8 Decide **automatic sensing** (all available percepts each step) vs **active sensing** (percepts only via sensory actions such as `CheckDirt`). Key invariant to use: with active sensing, **physical actions map a belief state to exactly one successor belief state**; only sensory actions introduce branching. Write conditional effects as `when <plain proposition>: K(...)` — preconditions and `when` conditions are **plain propositions**, never knowledge propositions.

5.9 Do not promise tractability: conditional planning is **harder than NP**, because verification requires checking "for all states, there exists a path" (an all/some combination).

## Step 6 — If replanning: define the monitoring and repair contract

6.1 Choose the monitoring strength and justify it:
- **action monitoring** — check the next action's preconditions only; cheap, but can be stupid (it will not notice that the paint can is too small until *after* the chair is painted);
- **plan monitoring** — check the preconditions for success of the **whole remaining plan** (all step preconditions except those achieved by another remaining step). It cuts off a doomed plan as early as possible and can save the agent from a dead end.

6.2 Specify the repair procedure:
1. keep **both** `plan` (unexecuted tail) and `whole-plan` (the original);
2. before executing `FIRST(plan)`, check its preconditions against the current state;
3. if unsatisfied: order candidate resume points of `whole-plan` **by distance to the current state**; call the planner to reach the nearest one it can reach; the result is `repair`;
4. new plan = `APPEND(repair, continuation)` where `continuation` is the tail of `whole-plan` from that point;
5. execute, and repeat. Loops produced this way are **plan–execute–replan loops**, not explicit loops in the plan.

6.3 State the guarantees honestly:
- **No** guarantee of goal achievement with unbounded indeterminacy: the agent can wander into a **dead end** (e.g. it may not know its batteries can run out).
- If there are **no dead ends** and each repair attempt has **some nonzero chance** of success, the agent reaches the goal **eventually**. So replanning has capabilities analogous to conditional planning — and is much cheaper: you may build only a partial conditional plan containing steps of the form `if <test> then plan-A else replan`.
- **Futile** cases exist (the wrong hotel card key: re-inserting it forever never opens the door). Mitigate by **randomising** repairs and by **learning** corrected action descriptions; the source names the sphex wasp as the pathological case.
- Known limits: no real-time operation, unbounded replanning time, and it cannot adopt or invent new goals.

6.4 Prefer checking variables that are **important**, **likely to go wrong**, and **cheap to perceive**; do not try to verify everything (under partial observability, verifying a precondition may itself require a plan, which requires monitoring, and so on).

## Step 7 — If the agent must persist: switch to continuous planning

7.1 Represent the agent as always mid-execution of the "grand plan of living its life": a persistent partial-order plan whose `Start` is the **current** state, updated from every percept.

7.2 Each cycle, remove **one flaw** and possibly return an action (default `NoOp`):

```text
CONTINUOUS-POP-AGENT(percept):
    static: plan (initially just Start, Finish)
    action ← NoOp
    EFFECTS[Start] ← UPDATE(EFFECTS[Start], percept)
    REMOVE-FLAW(plan)          // may set action
    return action
```

7.3 The flaw vocabulary (all seven; the last two are what make it *continuous*):

| Flaw | Repair |
|---|---|
| missing goal | add a goal to `Finish` |
| open precondition | add a causal link from a new or existing action |
| causal conflict | add an ordering or variable constraint |
| unsupported link (`Start --p--> A` with `p` false in `Start`) | remove the link |
| redundant action (supplies no causal links) | remove the action and its links |
| unexecuted action (preconditions satisfied in `Start`, nothing else forced before it, no conflict) | remove and **return it as the action to execute** |
| unnecessary historical goal (no open preconditions, no actions) | drop the goals so new ones can be adopted |

7.4 Deliberately use **extending a causal link** (supply a condition from an earlier step when that causes no new conflict) and **dropping redundant steps** — this is how the agent exploits **serendipity** (a bystander paints the table red while you paint the chair; the goal is met and you can go home).

## Step 8 — If other agents exist: joint plans and coordination

8.1 Declare the roster with `Agents(A, B)` and make the **agent a parameter of every action** — otherwise you cannot say who does what.

8.2 A **joint plan** assigns a sequence to each agent; it is a solution iff the goal is achieved when each agent performs its assigned actions. **Two correct joint plans can both exist** and choosing different ones fails (in the source's tennis problem, one pairing leaves the ball unreturned, the other has the players collide). Therefore: **the existence of a correct joint plan does not mean the goal will be achieved.** Always pair the plan with a coordination mechanism.

8.3 For **multibody planning** (one central planner dictating to several bodies): use POP over **joint actions** (one action per agent, possibly `NoOp`, at each point), but do **not** enumerate joint actions — with 10 actions and 5 agents that is `10^5`. Instead define them implicitly with a **concurrent action list**:
- `CONCURRENT: ¬Hit(B, Ball)` — prohibited concurrency (both players must not hit the ball);
- `CONCURRENT: Carry(B, cooler, here, there)` — required concurrency (two agents must carry together).

Three modifications to POP: allow `A = B` (concurrent) and `A ≼ B` (before-or-concurrent) besides `A ≺ B`; instantiate required concurrent actions from new or existing steps; treat prohibited concurrency as a constraint source resolved by ordering one action before/after the other. Assume synchronised, equal-duration steps, and say so.

8.4 Choose a coordination mechanism and name it:
- **convention** adopted before joint activity (domain-specific: "stick to your side of the court"); widely adopted conventions are **social laws** ("drive on the proper side");
- **domain-independent convention**: every agent runs the same multibody planner on the same inputs and executes the **first feasible joint plan found**; a more robust but costlier variant generates all joint plans and picks, say, the alphabetically first printed representation;
- **communication** to make a joint plan common knowledge ("Mine!" / "Yours!");
- **plan recognition**: execute the first part of the plan so the choice is unambiguous (heading for the net forces the partner to the baseline);
- **joint intention**: agents may act only once it is **common knowledge** that they intend to execute a particular joint plan; the source's axiom schema is `∀p,s Feasible(p,s) ⇔ CommonKnowledge({A,B}, Achieves(p,s,Goal))`.

8.5 For **competition** (conflicting utility functions, e.g. zero-sum games) the agent must (a) recognise other agents, (b) compute some of their possible plans, (c) compute how those interact with its own, (d) choose the best action given the interactions. There is **no** commitment to a joint plan. Use AND-OR search when only success/failure matters (worst-case assumption), and minimax when plan **cost** matters. Note that combining minimax with POP/HTN is, per the source, largely open.

## Step 9 — Validate and hand over

Produce a short report with exactly these sections:
1. environment classification (Step 1 table);
2. regime chosen **and the rejected alternatives with reasons**;
3. schedule numbers (`ES`, `LS`, `slack`, makespan) plus whether they are **optimal or heuristic**;
4. plan artefact (partial order / conditional tree / decomposition / joint plan);
5. monitoring contract (which preconditions are checked, when, and what repair is attempted);
6. coordination mechanism (if multiagent);
7. guarantees delivered and assumptions consumed;
8. open risks and the `[UNKNOWN: …]` items.

# Quy tắc & ràng buộc (Rules & constraints)

1. **Never claim a guarantee you did not earn.** Deterministic + correct model ⇒ "goal achieved". Bounded indeterminacy + full branch coverage ⇒ "goal in all circumstances covered". Unbounded indeterminacy ⇒ at most "eventually, assuming no dead ends and nonzero chance of success".
2. **Do not silently convert a heuristic into an optimum.** CPM is exact `O(Nb)` for a fixed partial order with no resources; resource-constrained makespan is NP-hard and MINIMUM SLACK is a heuristic (115 vs 130 in the source).
3. **Never model a reusable resource as an ordinary effect.** Availability must be restored at the end of the action; use `RESOURCE: R(k)`.
4. **Aggregate indistinguishable objects into quantities** before scheduling.
5. **A requirement you cannot meet must appear in the output**, not be dropped: missing plan library, unbounded indeterminacy in a conditional plan, unlimited possible loop iterations.
6. **High-level preconditions/effects are intersections, hence subsets.** Any claim inferred from a high-level description must be marked as *guaranteed only up to the subset*, and internal effects/intervals are hidden by design — conflicts between internal conditions of two high-level actions are undetectable at that level.
7. **Every belief-state representation is a trade-off**: exact representations cost exponential space; compact ones (`3^n` knowledge propositions) cannot represent every belief state, and an action with an unknown precondition yields an inexactly-representable successor.
8. **Conditional planning requires a decision on sensing**: automatic vs active; with active sensing, only sensory actions branch.
9. **Replanning must not loop blindly**: randomise repairs; prefer plan monitoring over action monitoring; check only important/cheap/likely-wrong variables.
10. **Multiagent plans require coordination.** A joint plan without a coordination mechanism is not a plan, it is a hope.
11. **Chapter 12 has no probability.** If the question is "which plan is more likely to succeed, and is the extra chance worth the extra cost?", say so and escalate, rather than inventing a probabilistic argument.
12. **Cite pages** for every non-obvious claim (see Provenance) and mark anything not in the source as an out-of-source note.

# Ví dụ (input → output)

## Example A — car assembly with resources (source's job shop problem)

**Input.**
```
Init( Chassis(C1) ∧ Chassis(C2)
      ∧ Engine(E1,C1,30) ∧ Engine(E2,C2,60)
      ∧ Wheels(W1,C1,30) ∧ Wheels(W2,C2,15)
      ∧ EngineHoists(1) ∧ WheelStations(1) ∧ Inspectors(2) )
Goal( Done(C1) ∧ Done(C2) )
Actions: AddEngine(e,c), AddWheels(w,c), Inspect(c)   // Inspect has Duration(10)
```

**Output (abridged).**
- Classification: deterministic, fully observable, single agent, durations + 3 reusable resources.
- Unconstrained CPM: C2 path = 60+15+10 = **85**; C1 path = 30+30+10 = **70**; makespan **85**, C1 actions have **slack 15**, critical-path actions have slack 0.
- With `EngineHoists(1)`, the 85-minute schedule is **infeasible** (two engines cannot be installed simultaneously). Optimum reported by the source: **115 minutes**. MINIMUM SLACK gives **130** — therefore *heuristic, not optimal*.
- Observation from the source worth passing to the user: no time instant needs **both** inspectors, so one can be reassigned.
- Do **not** use `Inspector(I1) ∧ Inspector(I2)`: a 10-concurrent-inspect proposal would backtrack over **10!** assignments under individual representation.

## Example B — chair and table of matching colour, unknown colours

**Input.** Initial state has a chair, a table, and paint cans, all colours unknown; goal: chair and table have the same colour.

**Output.**
- **Sensorless**: open any can and paint both pieces — this **coerces** them to the same colour without perceiving anything. Applicable because the propositions (colours) are expensive or impossible to perceive; the source's medical analogue is prescribing a broad-spectrum antibiotic instead of waiting for a blood test.
- **Conditional**: sense table and chair colour; if equal, done; else sense can labels; if a can matches one piece, paint the other; else paint both with any colour.
- **Replanning**: build fewer branches now, fill in at execution; additionally **verify** the effect of `Paint` and replan the missed spot (handles an *incorrect* action model), which a conditional planner would assume.
- **Continuous**: same, plus it can pause the painting plan when a new goal (dinner on the table) appears.

## Example C — blocks world, continuous planning under interference

**Input.** Goal `On(C,D) ∧ On(D,B)`; `Move(x,y)` with `Clear(x) ∧ Clear(y)`; a teacher moves `D` onto `B` before the agent acts; later the agent drops `C` on `A` instead of `D`.

**Output.**
1. Plan: `Move(D,B)` before `Move(C,D)` (ordering needed to keep `Clear(D)` true).
2. Interference observed ⇒ `Clear(B)` and `On(D,G)` links become **unsupported** ⇒ remove them; `Move(D,B)` loses its links ⇒ **redundant step** ⇒ drop it; replace the `Finish` link with a direct one from `Start` (**extending a causal link**). This is serendipity being exploited, not a re-plan from scratch.
3. Execute `Move(C,D)` → fails, `C` lands on `A` ⇒ open condition `On(C,D)` remains with no actions ⇒ replan: add `Move(C,D)` back with fresh bindings from `Start`.
4. Execute again → succeeds; the goal is then satisfied by a link from the updated `Start`; drop the goal and formulate a new one.

## Example D — doubles tennis, choosing a coordination mechanism

**Input.** `Agents(A,B)`; goal `Returned(Ball) ∧ At(agent,[x,Net])`; ball approaching `[Right, Baseline]`.

**Output.** Two correct joint plans: (1) A → `[Right,Baseline]` and hits, B stays; (2) A → `[Left,Net]`, B → `[Right,Baseline]` and hits. Because both are correct, a **convention** is required: "stick to your side" selects (2); "one player always stays at the net" selects (1). Without a convention, use communication ("Mine!") or **plan recognition** — A heading for the net makes (2) the only joint plan consistent with that first action.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Error | Symptom | Fix |
|---|---|---|---|
| 1 | Treating a high-level action as a point event | Conflicts "disappear" and the primitive plan fails | Primitive actions are point events; high-level actions have temporal extent. Decompose before claiming consistency |
| 2 | Modelling reusable resources as effects | Plan claims a hoist is available twice | Use `RESOURCE: R(k)`; resource release is implicit at action end |
| 3 | Reporting a heuristic makespan as optimal | 130 reported where 115 is achievable | Label MINIMUM SLACK results as heuristic; resource-constrained makespan is NP-hard |
| 4 | Imposing `B ≺ every step of d'` when decomposing | Solutions vanish | Record the *reason* for each ordering; add only the constraints that reason requires |
| 5 | Assuming "pure HTN is cheap, therefore complete" | Search never terminates | Pure HTN is undecidable with recursion; forbid recursion, bound length, or use the hybrid planner |
| 6 | Pruning apparently irresolvable high-level conflicts | Missed solutions (Gift of the Magi) | Either decompose the conflicting actions and interleave, or state that pruning may lose solutions |
| 7 | Using conditional planning for unbounded indeterminacy | Endless branch generation | Switch to monitoring + replanning (or continuous planning) |
| 8 | Forgetting sensing in a conditional plan | Plan has branches that can never be selected | Add sensing actions; with active sensing, only sensory actions branch |
| 9 | Belief-state representation chosen without stating the trade-off | Reviewer cannot tell what is lost | Name it: state sets / canonical sentence / knowledge propositions, and the `3^n` vs `2^(2^n)` gap |
| 10 | Action monitoring only | Failure detected after the damage | Use plan monitoring — preconditions for success of the remaining plan |
| 11 | Repair loop retrying the identical repair forever | Agent behaves like the sphex wasp | Randomise among repairs; learn corrected action descriptions |
| 12 | Claiming replanning always reaches the goal | Ignored dead ends | State: no guarantee with dead ends; "eventually" needs no-dead-end + nonzero success chance |
| 13 | Enumerating joint actions | Combinatorial explosion (`10^5`) | Implicit definitions via `CONCURRENT` lists |
| 14 | Delivering a joint plan without coordination | Both agents pick different correct plans and fail | Add convention / communication / plan recognition / joint intention, and make it common knowledge |
| 15 | Answering a probabilistic question with ch. 12 machinery | Hand-waving about "likely to work" | Escalate: Chapter 12 does not trade probability of success against plan cost |
| 16 | Aggregating objects that are *not* indistinguishable | Wrong schedules (e.g. when inspector identity matters) | Aggregate only when objects are indistinguishable for the purpose at hand |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Environment classification written on all five axes; every unknown marked `[UNKNOWN: reason]`.
- [ ] Regime chosen from the decision table, **with rejected alternatives and reasons**.
- [ ] If durations exist: `ES`, `LS`, `slack`, and makespan reported; critical path identified; **optimal vs heuristic** stated explicitly.
- [ ] If resources exist: `RESOURCE: R(k)` used, reusable vs consumable distinguished, aggregation applied where justified.
- [ ] If HTN used: each `Decompose(a,d)` has external preconditions, external effects, internal effects, primary/secondary effects listed; high-level description declared a **subset** of every primitive implementation; subtask-sharing decision recorded.
- [ ] If conditional: solution subtree satisfies all three conditions (goal at every leaf, one action per state node, every chance branch included); cyc/loop handling stated; test granularity justified.
- [ ] If partially observable: belief-state representation named with its expressiveness/space trade-off; sensing mode (automatic/active) stated; action descriptions use `when <plain proposition>: K(...)`.
- [ ] If monitoring: action vs plan monitoring justified; repair procedure specifies how the resume point is chosen; guard against futile repetition.
- [ ] If continuous: all seven flaw types accounted for; `NoOp` cycles allowed and explained.
- [ ] If multiagent: joint plan shown **and** coordination mechanism named, with common knowledge addressed.
- [ ] Guarantees and assumptions listed separately; nothing stronger than the source supports.
- [ ] No `TODO`, no invented numbers; every figure traceable to a page in the source.

# Tham chiếu knowledge base (KB references)

- [Chapter 12 — Planning and acting in the real world](../../knowledge_base/topics/12_planning_real_world.md) — the primary source for this skill: §12.1 scheduling, §12.2 HTN, §12.3 regimes, §12.4 conditional, §12.5 replanning, §12.6 continuous, §12.7 multiagent.
- [Chapter 11 — Planning](../../knowledge_base/topics/11_planning.md) — STRIPS/ADL, POP `Start`/`Finish`, causal links, open conditions, conflict resolution; the substrate that §12.2/§12.6 modify.
- [Chapter 13 — Uncertainty](../../knowledge_base/topics/13_uncertainty.md) — why "guaranteed plan" is impossible in the real world, and the probability/utility machinery Chapter 12 deliberately lacks.
- [Chapter 6 — Adversarial search](../../knowledge_base/topics/06_adversarial_search.md) — minimax and AND-OR, the ancestry of conditional planning ("games against nature").
- [Chapter 5 — Constraint satisfaction](../../knowledge_base/topics/05_constraint_satisfaction.md) — most-constrained-variable heuristic behind MINIMUM SLACK.
- [Chapter 7 — Logical agents](../../knowledge_base/topics/07_logical_agents.md) — `K` propositions, common knowledge, wumpus world.
- [Skill: apply-probability-and-bayes](../apply-probability-and-bayes/SKILL.md) — the escalation path when success probability and utility enter the question.

# Nguồn gốc (Provenance)

- Russell & Norvig, *Artificial Intelligence: A Modern Approach*, 2nd ed., **Chapter 12** "Planning and Acting in the Real World", book pages **417–461** / PDF pages **446–490**.
- Raw extraction: `knowledge_base/raw/book/chapters/12_planning_real_world.md`. Book page = PDF page − 29.
- Every rule above is anchored in the raw chapter; specific page anchors: `Duration(d)` and job shop (PDF 446–447); CPM/slack/`O(Nb)` (447–449); `RESOURCE: R(k)` and aggregation (449–450); NP-hardness + 1963 challenge + MINIMUM SLACK 130 (450–451); HTN, `Decompose`, external/primary effects (451–454); POP modification and subtask sharing (454–456); undecidability + three remedies + cost discount (456–458); complexity `d^{(n−1)/(k−1)}` and O-PLAN/Hitachi (458–459); four regimes (459–461); conditional planning and AND-OR (462–469); monitoring/replanning (470–474); continuous planning and seven flaws (474–478); multiagent/joint plan/`CONCURRENT`/boids/competition (478–483); summary (483–484).
- Gaps: PDF page **462** (book 433) has **no text layer**, so the opening definition of conditional planning and **Equation (12.1)** could not be extracted; Figure 12.1's caption conflicts with the figure body on the E1→C1 duration (30 vs 60) — 30 is the value consistent with the 85-minute makespan and the 15-minute slack. See the "Ngoại lệ & cảnh báo" section of the Chapter 12 topic before quoting those passages.
- Out-of-source note: the acceptance-criteria checklist and the "Step 9 report" structure are editorial devices of this skill, not text from the book.
