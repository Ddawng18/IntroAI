---
name: specify-ai-agent-task-environment
description: Analyse an AI problem the way Russell & Norvig do — write a PEAS description, classify the task environment along the book's six (plus four refinements) dimensions, read off the hardest aspects, and select the appropriate agent design (simple reflex / model-based reflex / goal-based / utility-based / learning). Use when you must scope a new agent or robot task, audit whether a proposed agent type fits its environment, or justify an architecture choice; not for algorithm selection inside an already-chosen design.
---

# Mục tiêu (Objective)

Convert a plain-language problem statement into a **PEAS specification**, an **environment classification**, and a **justified agent design**, using only the vocabulary and distinctions introduced in AIMA 2nd edition Chapters 1–2. The deliverable is a short structured record that another engineer can act on and that can be checked line by line against the book: for each PEAS field, for each environment dimension, and for the resulting agent type, the record states *what* was decided and *why*.

The skill encodes three claims of the book: (a) "In designing an agent, the first step must always be to specify the task environment as fully as possible"; (b) "The flavour of the task environment directly affects the appropriate design for the agent program"; (c) the hardest case is "partially observable, stochastic, sequential, dynamic, continuous, and multiagent", and a design that ignores any of those properties will be structurally wrong, not merely under-tuned.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when**
- A new task must be turned into an agent (robot, softbot, game player, medical-diagnosis system, tutor, controller) and nobody has yet written down sensors, actuators and success criteria.
- A review asks "is a reflex agent enough here?" or "why does this design need a world model?".
- An agent exists but fails in a way suggesting a mis-specified environment (e.g. infinite loops, oscillation, re-planning every step).
- You must compare two candidate designs for the same task on an explicit, book-grounded basis.
- You need to define an **environment class** and a generator for benchmarking.

**Do not use when**
- The environment classification is already fixed and the question is which search/inference/learning algorithm to run inside that design — that is a different (later-chapter) decision.
- The problem is a pure function-fitting or classification exercise with no action, sensor or performance measure — there is no agent to specify.
- You are asked for implementation code; this skill produces a specification, not a program.
- The question is about the internals of a sensor or actuator (Chapters 24–25 territory), not about the agent's decision structure.

# Đầu vào cần có (Required inputs)

1. **Task statement** — one or two sentences: what the agent must accomplish, for whom.
2. **Physical or informational embodiment** — what the agent can actually sense and do; if unknown, say so explicitly, because PEAS must not invent hardware.
3. **Success criterion** — what the principal cares about (safety, cost, time, accuracy, profit, comfort). If more than one, ask which conflicts.
4. **Deployment scope** — one fixed scenario or a *class* of environments (matters for the "environment class" step).
5. **Known constraints** — legal/safety rules, compute budget, whether other agents share the environment.
6. *(Optional)* An existing candidate design to audit.

If items 1–3 are missing, stop and ask; do not back-fill them with plausible values.

# Quy trình từng bước (Step-by-step procedure)

**Step 1 — Restate the task as "agent + environment + success".**
Write one sentence of the form: "<agent> must act in <environment> so that <performance measure> is maximised over <horizon>." Name the horizon explicitly (one decision, an episode, a lifetime of *n* steps). Rationality is defined relative to a performance measure over a horizon, so an unstated horizon makes the rest of the analysis undecidable.

**Step 2 — Fill the four PEAS fields.**
Produce a 4-row table with exactly these labels:

| Field | What belongs there (per the book) | Test it must pass |
|---|---|---|
| **P**erformance measure | "the criterion for success of an agent's behavior"; objective, "typically one imposed by the designer" | Would a rational agent be able to *game* it (clean the floor, dump the dirt, re-clean)? If yes, redesign the measure. |
| **E**nvironment | the external world the agent acts in, including other agents, customers, terrain, noise | Is it described from the agent's point of view, not the engineer's? |
| **A**ctuators | the mechanisms by which the agent affects the environment | Is every actuator something the agent physically/informatically *has*? |
| **S**ensors | the channels through which percepts arrive | Does the list distinguish what is sensed from what must be *inferred*? |

Rules of thumb from the book's taxi example: prefer measures of the *desired state of the environment* ("one point for each clean square at each time step") over measures of *activity* ("amount of dirt cleaned up in a shift"); list only actions the agent can actually perform; and note explicitly whether the agent perceives its own actions ("every agent can perceive its own actions (but not always the effects)").

**Step 3 — Decide observability.**
- Ask: do the sensors give access to **the complete state** at each point in time? If yes → *fully observable*.
- Apply the book's relaxations: a task environment is **effectively fully observable** "if the sensors detect all aspects that are relevant to the choice of action; relevance, in turn, depends on the performance measure". Relevance is judged *against the PEAS performance measure from Step 2*, not in the abstract.
- Otherwise → *partially observable*, and record the cause: noisy/inaccurate sensors, or missing parts of the state. State the consequence: the agent "need not maintain any internal state" (fully observable) or **must** maintain internal state (partially observable).

**Step 4 — Decide determinism, and check for strategic structure.**
- *Deterministic*: "the next state of the environment is completely determined by the current state and the action executed by the agent". Otherwise *stochastic*.
- Judge **from the agent's point of view**: "it is often better to think of an environment as deterministic or stochastic from the point of view of the agent", because partial observability can make a deterministic world appear stochastic.
- If the only source of unpredictability is other agents' choices → label it ***strategic*** (a named refinement, not a synonym for stochastic).
- Record whether the unpredictability comes from exogenous events (tyres blowing out, doors falling off airliners) or from other agents.

**Step 5 — Decide episodic vs. sequential.**
- *Episodic*: "the agent's experience is divided into atomic episodes ... the next episode does not depend on the actions taken in previous episodes"; the choice "depends only on the episode itself".
- *Sequential*: "the current decision could affect all future decisions".
- Check the level: "many environments are episodic at higher levels than the agent's individual actions" (a chess tournament is a sequence of episodic games even though each game is sequential). Record the level at which you are classifying.
- Consequence: episodic → "the agent does not need to think ahead"; sequential → lookahead/planning is mandatory.

**Step 6 — Decide static vs. dynamic.**
- *Dynamic*: "the environment can change while an agent is deliberating". *Static*: it cannot.
- *Semidynamic*: the world does not change with time but "the agent's performance score does" (chess with a clock).
- Consequence to record: in a dynamic environment, "if it hasn't decided yet, that counts as deciding to do nothing", so deliberation cost is part of the design.

**Step 7 — Decide discrete vs. continuous.**
Apply the distinction three times, as the book does: to **the state** of the environment, to **the way time is handled**, and to **the percepts and actions**. Note the standard caveat: "input from digital cameras is discrete, strictly speaking, but is typically treated as representing continuously varying intensities and locations". Flag any continuous quantity that will be discretised for implementation, because that changes the achievable behaviour.

**Step 8 — Decide single-agent vs. multiagent, then cooperative vs. competitive.**
- The book's test: does entity B's behaviour need to be described "as maximizing a performance measure whose value depends on agent A's behavior"? If yes, B is an agent; if it is better modelled as "a stochastically behaving object" (waves, leaves), it is not.
- If multiagent: is it **competitive** (the opponent's measure is minimised when yours is maximised, as in chess), **cooperative**, or **partially cooperative and partially competitive** (the taxi case: avoiding collisions helps everyone, but only one car fits in a parking space)?
- Record the consequence: "communication often emerges as a rational behavior in multiagent environments; in some partially observable competitive environments, stochastic behavior is rational because it avoids the pitfalls of predictability."

**Step 9 — Score the difficulty profile.**
Write the six-valued vector (observable, deterministic, episodic, static, discrete, agents). If it is *partially observable, stochastic, sequential, dynamic, continuous, multiagent*, say so: that is "the hardest case". Also record the book's practical warning: "most real situations are so complex that whether they are really deterministic is a moot point. For practical purposes, they must be treated as stochastic."

**Step 10 — Map the profile to an agent design.**
Use this decision table (each row is grounded in Chapter 2 §2.4):

| Trigger in the profile | Minimum design | Why (book's reason) |
|---|---|---|
| Fully observable **and** the correct action is a function of the current percept only | **Simple reflex agent** (condition-action rules) | "will work only if the correct decision can be made on the basis of only the current percept" |
| Partially observable / needs to track unobserved aspects | **Model-based reflex agent** (internal state + model of the world) | "The most effective way to handle partial observability is for the agent to keep track of the part of the world it can't see now" |
| Must choose *among destinations/outcomes*, or needs lookahead ("what will happen if I do X?") | **Goal-based agent** (goal information + results of actions; search/planning) | "the correct decision depends on where the taxi is trying to get to"; knowledge is explicit → modifiable |
| Several possibly conflicting goals, or goals achievable only with some probability | **Utility-based agent** (utility function over states, maximise expected utility) | goals give "a crude binary distinction between 'happy' and 'unhappy' states"; utility specifies tradeoffs and weighs likelihood against importance |
| Unknown environment, designer knowledge is incomplete, or performance improves with experience | Wrap the chosen design in a **learning agent** (learning element + performance element + critic with a *fixed external* standard + problem generator) | "the incorporation of learning allows one to design a single rational agent that will succeed in a vast variety of environments" |
| Profile is fully observable, deterministic, episodic, one-shot, and the mapping is explicit | Still *not* a table-driven agent | the lookup table needs $\sum_{t=1}^{T}\lvert P\rvert^{t}$ entries; "no physical agent in this universe will have the space to store the table" |

Prefer the **least** design that the profile forces, then add capabilities only for properties that are actually present. Both directions are errors: a goal-based agent in a fully observable one-shot classification task is over-engineered, and a simple reflex agent in a partially observable sequential environment is structurally broken.

**Step 11 — Check the state representation.**
For any design above simple reflex, write down what the internal state must contain and the two knowledge components the book requires: (i) "how the world evolves independently of the agent" and (ii) "how the agent's own actions affect the world". If either is unavailable, the model-based design cannot be justified and you must fall back to a reflex design plus explicit coping (e.g. randomisation) or flag the gap.

**Step 12 — Record the residual risks and the iteration hook.**
Note (a) any PEAS field still unknown; (b) any property that could flip under deployment (e.g. single-agent prototype → multiagent deployment); (c) whether an **environment class + generator** is needed for evaluation, and what must be randomised ("the vacuum environment generator initializes the dirt pattern and agent location randomly"); (d) the target metric: "A rational agent for a given environment class maximizes this average performance" — average over the class, not best-case on one instance.

**Step 13 — Emit the record.**
Output, in this order: task sentence; PEAS table; environment-profile table (6 dimensions + refinements, each with *classification* and *evidence*); difficulty sentence; chosen agent design with the deciding rows of the Step 10 table; state/model contents; residual risks. Keep the record short enough to be reviewed in one pass.

# Quy tắc & ràng buộc (Rules & constraints)

1. **Use only the book's dimensions and labels.** The set is: fully/partially observable (with *effectively fully observable*), deterministic/stochastic (with *strategic*), episodic/sequential, static/dynamic (with *semidynamic*), discrete/continuous, single-/multiagent (with *competitive*/*cooperative*). Do not introduce axes the book does not use (e.g. "tractable/intractable", "epistemic/on-line") as if they were part of this taxonomy.
2. **PEAS order and spelling are fixed**: Performance, Environment, Actuators, Sensors. Do not reorder, rename, or merge fields.
3. **No invented hardware.** Every actuator and sensor must be justified by the embodiment given in the inputs. If the embodiment is unknown, write it as unknown rather than inventing cameras or motors.
4. **Performance measure must be objective and non-gameable.** Reject activity-based measures when a state-based measure exists. Never use the agent's own opinion of its happiness.
5. **Judge determinism from the agent's viewpoint**, and separate "strategic" (other agents) from "stochastic" (exogenous chance).
6. **State the level** at which episodic/sequential is being judged (decision, episode, game, tournament).
7. **Rationality ≠ omniscience ≠ perfection.** A design may not assume the actual outcome of its actions, and the review must not criticise an agent for an outcome that was unknowable from its percept sequence. Do not confuse "the performance measure" with "utility"; they are different objects (utility is what a utility-based agent maximises; the measure is the external criterion).
8. **The critic's standard is external and fixed**; an agent "must not modify it to fit its own behavior".
9. **Do not smuggle in table-driven solutions.** Any design justification of the form "just enumerate all cases" must be checked against the table-size argument.
10. **Randomisation is not a general fix.** It may rescue a simple reflex agent from infinite loops in partially observable settings, and it can be rational in partially observable competitive multiagent settings; "in single-agent environments, randomization is usually not rational".
11. **Learning is an add-on with a cost**, not a default: it requires a performance standard, a critic, and a problem generator, and it changes the design of the performance element.
12. **Everything must be traceable** to a chapter/section/page of the source; unsupported claims get `[KHÔNG RÕ: ...]`, never a guess.
13. **Language:** keep the book's English terminology untranslated inside the record.

# Ví dụ (input → output)

**Input.** "We want a program that reads a patient's symptoms from a keyboard, asks for extra tests, and prints a diagnosis. It should be as accurate as an expert physician and avoid unnecessary tests. It will run in one hospital, and the lab staff may or may not cooperate."

**Output (abridged).**
*Task sentence:* "A medical-diagnosis agent must act on a patient plus hospital staff so that diagnostic accuracy is maximised while test cost is minimised over a course of treatment."

| PEAS | |
|---|---|
| Performance measure | healthy patient, minimise costs, lawsuits (book's Figure 2.5 wording), refined as: correct diagnosis, few unnecessary tests |
| Environment | patient, hospital, staff, lab |
| Actuators | display questions, tests, diagnoses, treatments, referrals |
| Sensors | keyboard entry of symptoms, findings, patient's answers |

*Profile:* partially observable (no direct access to the disease state; noisy test results) / stochastic (disease evolution and test noise) / **sequential** if the task includes proposing a series of tests and evaluating progress — episodic only if conceived as "selecting a diagnosis given a list of symptoms" / dynamic (patient state changes while deliberating) / continuous / **single-agent** with respect to the disease process, "because the disease process in a patient is not profitably modeled as an agent", but possibly multiagent because the system "might also have to deal with recalcitrant patients and skeptical staff".

*Design:* **model-based reflex agent with a utility-based decision layer** — model-based because of partial observability (belief state over diseases given evidence), utility-based because accuracy and test cost conflict; plus a **learning element** if historical outcome data exist. State must contain the current belief over hypotheses and the two knowledge components (how the disease evolves; how tests change beliefs). *Residual risks:* the "recalcitrant patient" may flip the environment to multiagent; the "avoid unnecessary tests" measure must be stated per-step or a rational agent may over-test early.

**Second, minimal example (input → output).** Input: "spot defective parts on a conveyor belt, accept or reject". Output: PEAS = percentage of parts in correct bins / conveyor belt with parts and bins / jointed arm and hand / camera plus joint-angle sensors; profile = partially observable, stochastic, **episodic**, dynamic, continuous, single-agent; design = **simple reflex agent** (each decision depends only on the current part, and "the current decision doesn't affect whether the next part is defective"), with the book's own simplifying assumptions (fixed lighting, known part kinds, two actions).

# Lỗi thường gặp & cách xử lý (Common errors)

| Lỗi | Triệu chứng | Cách xử lý |
|---|---|---|
| PEAS written from the engineer's view | Environment field lists software modules | Re-describe the external world the *agent* faces; actuators/sensors are the agent's interface only |
| Gameable performance measure | design "cleans", "dumps", "re-cleans" | Replace activity measures with state measures (clean squares per time step), add penalties (electricity, noise) |
| Confusing observable with "well instrumented" | claims fully observable because many sensors exist | Ask whether the sensors reveal "the complete state", or at least "all aspects relevant to the choice of action" |
| Treating a deterministic world as stochastic by default | labels everything stochastic | Judge from the agent's viewpoint; separate *strategic* (agents) from *stochastic* (chance) |
| Missing the strategic label | opponent modelled as noise | If B maximises a measure depending on A's behaviour, it is an agent → strategic/multiagent |
| Classifying episodes at the wrong level | "chess is episodic because games end" | State the level: a tournament is episodic, a game is sequential |
| Forgetting deliberation cost | dynamic environment treated as static | If the world changes while deliberating, "not deciding" counts as deciding to do nothing |
| Over-classifying continuous quantities | refuses to discretise camera input | The book allows treating discrete camera input as continuous intensities; flag the discretisation |
| Reflex design in a partially observable world | infinite loops, oscillation, "brakes always / never" | Move to a model-based reflex agent with internal state; randomisation only as a stopgap |
| Goal-based design with no notion of tradeoff | many plans achieve the goal, chosen arbitrarily | Add a utility function over states and maximise expected utility |
| Learning bolted on without a critic | no signal distinguishes good from bad | Define a fixed, external performance standard and a critic; then a problem generator for exploration |
| Table-driven "solution" | "we'll just enumerate all percept sequences" | Check $\sum_{t=1}^{T}\lvert P\rvert^{t}$ against available space/time; report infeasibility |
| Optimising on one scenario | benchmark on a single instance | Define an environment class + generator and report **average** performance over it |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Task restated in one sentence including the performance measure and the horizon.
- [ ] PEAS table has exactly four rows, in the order Performance / Environment / Actuators / Sensors, and every actuator and sensor is justified by the stated embodiment.
- [ ] Performance measure is objective and survives the "could a rational agent game it?" test.
- [ ] All six environment dimensions are classified, each with a one-line evidence sentence.
- [ ] Refinements used correctly where applicable: *effectively fully observable*, *strategic*, *semidynamic*, *competitive/cooperative*.
- [ ] The level of the episodic/sequential judgement is stated.
- [ ] The difficulty sentence is present; if the profile is the hardest case, that is stated explicitly.
- [ ] The chosen agent design is the **least** design the profile forces, and the deciding table row is cited.
- [ ] For model-based or stronger designs, internal state contents and both knowledge components ("how the world evolves", "what my actions do") are written down.
- [ ] If learning is proposed: performance element identified, critic's external fixed standard identified, problem generator's exploration role identified.
- [ ] Randomisation, if proposed, is justified (partial observability loop-breaking or partially observable competitive multiagent), not used as a default.
- [ ] Residual unknowns are marked, not invented; no unresolved placeholder text and no unmarked speculation.
- [ ] Every non-obvious claim carries a source reference (chapter/section/page).

# Tham chiếu knowledge base (KB references)

- [Chương 2 — Intelligent Agents](../../knowledge_base/topics/02_intelligent_agents.md) — §2.1 (agent, percept, agent function vs. program), §2.2 (performance measure, rationality definition, omniscience/learning/autonomy), §2.3.1 (PEAS, taxi, Figure 2.5), §2.3.2 (the six dimensions, refinements, Figure 2.6, environment class/generator), §2.4 (agent programs and the five designs), §2.5 (summary).
- [Chương 1 — Introduction](../../knowledge_base/topics/01_introduction.md) — §1.1d for the rational-agent definition and the perfect/limited rationality caveat; §1.2 for the disciplines whose questions the environment classification inherits.
- [Front matter — Preface & Contents](../../knowledge_base/topics/00_front_matter.md) — where Chapters 3–6 (search), 11–12 (planning), 16–17 (decisions) and 21 (reinforcement learning) live, i.e. where each design is fleshed out.
- [Glossary g1](../../knowledge_base/_contrib/glossary_g1.md) — verbatim definitions of agent, agent function, agent program, rationality, autonomy, PEAS and every environment property.
- [Facts g1](../../knowledge_base/_contrib/facts_g1.md) — the numbers this skill quotes (1000 time steps, 27 MB/s, $10^{250{,}000{,}000{,}000}$, $10^{80}$, average two steps).
- [Coverage g1](../../knowledge_base/_contrib/coverage_g1.md) — confirms which sections back each rule of this skill.

# Nguồn gốc (Provenance)

All procedural rules above derive from AIMA 2nd edition Chapter 2 ("Intelligent Agents", book pages 32–58) with the rational-agent framing from Chapter 1 §1.1d (book pages 4–5). Specific anchors: agent/sensors/actuators and agent function vs. agent program (p.32–33); performance measure (p.35); rationality's four inputs and its definition (p.35–36); omniscience, information gathering, learning, autonomy (p.36–38); PEAS and the taxi (p.38–40); environment dimensions and Figure 2.6 (p.40–43); environment class and generator (p.44); agent = architecture + program (p.44); table-driven agent and table-size argument (p.44–45); simple reflex agents, condition-action rules, infinite loops, randomisation (p.46–48); model-based reflex agents and UPDATE-STATE (p.48–49); goal-based agents (p.49–50); utility-based agents (p.50–51); learning agents, critic, problem generator (p.51–54); summary (p.54–55); exercises 2.4–2.6 and 2.12 for the worked variants (p.56–58).

No content in this skill comes from outside the source. Where the source is silent (e.g. how to elicit a performance measure from a stakeholder, or how to size implementation budgets) this skill deliberately gives no rule.

# Phụ lục — mẫu nhanh & checklist (Appendix: quick template & checklist)

## Fill-in template

```
TASK: <agent> must act in <environment> so that <performance measure> is maximised over <horizon>.

PEAS
  P (performance measure): <objective, non-gameable>
  E (environment):         <world, other agents, stakeholders>
  A (actuators):           <what the agent can do>
  S (sensors):             <what the agent can perceive>

ENVIRONMENT PROFILE
  Observable:  fully | effectively fully | partially     (cause: noisy sensors / missing state)
  Deterministic: deterministic | stochastic | strategic  (source of unpredictability: ...)
  Episodic/Sequential: episodic | sequential             (level judged at: ...)
  Static/Dynamic: static | semidynamic | dynamic
  Discrete/Continuous: discrete | continuous             (state / time / percepts / actions)
  Agents: single | multi (cooperative | competitive | both)
  Difficulty: <the six values in order>; hardest-case? yes/no

AGENT DESIGN
  Chosen: simple reflex | model-based reflex | goal-based | utility-based | learning wrapper
  Deciding reason: <the Step-10 row that applies>
  Internal state: <contents>
  Knowledge 1 — how the world evolves: <...>
  Knowledge 2 — what my actions do:     <...>
  Learning (if any): performance element = ...; critic standard (fixed, external) = ...; problem generator = ...

RESIDUAL RISKS
  Unknown PEAS fields: ...
  Properties that may flip in deployment: ...
  Evaluation: environment class + generator; metric = average performance over the class
```

## Pre-flight checklist (10 seconds)

1. Four PEAS rows, book order, nothing invented?
2. Performance measure survives the "clean–dump–re-clean" test?
3. All six dimensions classified, each with evidence?
4. Refinements used where they belong (*effectively fully observable*, *strategic*, *semidynamic*, *competitive/cooperative*)?
5. Level of episodic/sequential stated?
6. Design is the *least* one the profile forces, and the reason is traceable to §2.4?
7. Both model knowledge components written down (if model-based or stronger)?
8. Learning, if proposed, has a fixed external critic standard?
9. No table-driven "solution" without the $\sum_{t=1}^{T}\lvert P\rvert^{t}$ feasibility check?
10. Unknowns marked, page references present?
