---
source: AIMA 2nd edition, Chapter 2 "Intelligent Agents", PDF pages 61-87 (book pages 32-58)
topics: [agent, agent function, agent program, rationality, performance measure, omniscience, autonomy, PEAS, task environment properties, agent architectures, simple reflex agent, model-based reflex agent, goal-based agent, utility-based agent, learning agent]
last_processed: 2026-12-09
---

# Chương 2 — Intelligent Agents (Tác nhân thông minh)

Book page = PDF page − 29.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề (English) | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|---|
| 2.1 | Agents and Environments | Agent = perceives through sensors, acts through actuators; percept, percept sequence, agent function vs. agent program; the vacuum-cleaner world | 61 | 32 |
| 2.2 | Good Behavior: The Concept of Rationality | What makes an entry in the agent table "right": performance measure + prior knowledge + actions + percept sequence | 63 | 34 |
| 2.2.1 | Performance measures | Objective criterion for success; design measures by what you want in the environment, not by how the agent should behave | 64 | 35 |
| 2.2.2 | Rationality | The four things rationality depends on, and the formal definition (maximise *expected* performance) | 64 | 35 |
| 2.2.3 | Omniscience, learning, and autonomy | Rationality ≠ perfection; information gathering; learning; autonomy; dung beetle and sphex wasp | 65 | 36 |
| 2.3 | The Nature of Environments | Task environments are the "problems" to which rational agents are the "solutions" | 67 | 38 |
| 2.3.1 | Specifying the task environment | The **PEAS** description; automated-taxi worked example; Figure 2.5 sample agent types | 67 | 38 |
| 2.3.2 | Properties of task environments | Seven dimensions (observable, deterministic, episodic, static, discrete, agents, + strategic/semidynamic refinements); Figure 2.6 comparison table | 69 | 40 |
| 2.4 | The Structure of Agents | agent = architecture + program; the table-driven program and why it fails; the four basic agent designs | 73 | 44 |
| 2.4.1 | Agent programs | Skeleton: takes current percept, returns action; TABLE-DRIVEN-AGENT; table-size argument | 73 | 44 |
| 2.4.2 | Simple reflex agents | Condition-action rules; SIMPLE-REFLEX-AGENT; works only if fully observable; infinite loops; randomization | 75 | 46 |
| 2.4.3 | Model-based reflex agents | Internal state + model of the world; UPDATE-STATE; REFLEX-AGENT-WITH-STATE | 77 | 48 |
| 2.4.4 | Goal-based agents | Goal information + consideration of the future; more flexible than reflex rules | 78 | 49 |
| 2.4.5 | Utility-based agents | Utility function maps states to real numbers; resolves conflicting goals and uncertain success | 80 | 51 |
| 2.4.6 | Learning agents | Learning element, performance element, critic, problem generator; taxi example | 80 | 51 |
| 2.5 | Summary | Seven summary points | 83 | 54 |
| — | Bibliographical and Historical Notes | Controller/agent identity; control-theory tradition; behaviourism→functionalism; goal-based lineage; learning-agent lineage | 84 | 55 |
| — | Exercises | Exercises 2.1–2.12 (incl. vacuum-world projects) | 85 | 56 |

## Tóm tắt (Summary)

An **agent** "is anything that can be viewed as perceiving its environment through **sensors** and acting upon that environment through **actuators**". Its behaviour is described mathematically by the **agent function** mapping percept sequences to actions; that function is implemented by an **agent program** running on an **architecture** — "**agent = architecture + program**". A **rational agent** "should select an action that is expected to maximize its performance measure, given the evidence provided by the percept sequence and whatever built-in knowledge the agent has"; rationality is *not* omniscience and *not* perfection. The task environment is specified with the **PEAS** description (Performance measure, Environment, Actuators, Sensors), and is then classified along seven dimensions — **fully vs. partially observable, deterministic vs. stochastic (with *strategic* as a special case), episodic vs. sequential, static vs. dynamic (with *semidynamic*), discrete vs. continuous, single-agent vs. multiagent** — where the hardest case is "partially observable, stochastic, sequential, dynamic, continuous, and multiagent" (taxi driving). The chapter then presents five agent designs: **simple reflex**, **model-based reflex**, **goal-based**, **utility-based**, and the **learning agent** wrapper (learning element / performance element / critic / problem generator). Two arguments carry the chapter: the table-driven agent is provably infeasible ($\sum_{t=1}^{T}|P|^t$ entries; over $10^{250{,}000{,}000{,}000}$ for an hour of taxi video), and the right design depends directly on the properties of the environment.

## Nội dung chi tiết (Detailed content)

### 2.1 Agents and Environments (PDF 61–63)

"An **agent** is anything that can be viewed as perceiving its **environment** through **sensors** and acting upon that environment through **actuators**." (Figure 2.1). Examples: "A human agent has eyes, ears, and other organs for sensors and hands, legs, mouth, and other body parts for actuators. A robotic agent might have cameras and infrared range finders for sensors and various motors for actuators. A software agent receives keystrokes, file contents, and network packets as sensory inputs and acts on the environment by displaying on the screen, writing files, and sending network packets." General assumption: "every agent can perceive its own actions (but not always the effects)."

A **percept** is "the agent's perceptual inputs at any given instant"; a **percept sequence** is "the complete history of everything the agent has ever perceived". "If we can specify the agent's choice of action for every possible percept sequence, then we have said more or less everything there is to say about the agent." Formally, "an agent's behavior is described by the **agent function** that maps any given percept sequence to an action."

The distinction that the chapter insists on: "We can imagine tabulating the agent function ... The table is, of course, an **external characterization** of the agent. Internally, the agent function for an artificial agent will be implemented by an **agent program**. It is important to keep these two ideas distinct. **The agent function is an abstract mathematical description; the agent program is a concrete implementation, running on the agent architecture.**" A footnote notes that if the agent randomises, "we would have to try each sequence many times to identify the probability of each action", and that "acting randomly is rather silly, but we'll see later in this chapter that it can be very intelligent."

**The vacuum-cleaner world** (Figure 2.2): "just two locations: squares A and B. The vacuum agent perceives which square it is in and whether there is dirt in the square. It can choose to move left, move right, suck up the dirt, or do nothing." One simple agent function: "if the current square is dirty, then suck, otherwise move to the other square."

**Figure 2.3 — partial tabulation of that agent function:**

| Percept sequence | Action |
|---|---|
| [A, Clean] | Right |
| [A, Dirty] | Suck |
| [B, Clean] | Left |
| [B, Dirty] | Suck |
| [A, Clean], [A, Clean] | Right |
| [A, Clean], [A, Dirty] | Suck |
| [A, Clean], [A, Clean], [A, Clean] | Right |
| [A, Clean], [A, Clean], [A, Dirty] | Suck |

"Various vacuum-world agents can be defined simply by filling in the right-hand column in various ways. The obvious question, then, is this: What is the right way to fill out the table?"

Caution on the status of the concept: "the notion of an agent is meant to be a tool for analyzing systems, not an absolute characterization that divides the world into agents and non-agents. One could view a hand-held calculator as an agent that chooses the action of displaying '4' when given the percept sequence '2 + 2 =,' but such an analysis would hardly aid our understanding of the calculator."

### 2.2 Good Behavior: The Concept of Rationality (PDF 63–67)

"A **rational agent** is one that does the right thing—conceptually speaking, every entry in the table for the agent function is filled out correctly." "As a first approximation, we will say that the right action is the one that will cause the agent to be most successful. Therefore, we will need some way to measure success. **Together with the description of the environment and the sensors and actuators of the agent, this will provide a complete specification of the task facing the agent.**"

#### Performance measures (PDF 64)

"A **performance measure** embodies the criterion for success of an agent's behavior." "If the sequence [of actions] is desirable, then the agent has performed well." "We will insist on an **objective** performance measure, typically one imposed by the designer", because a subjective opinion would be unavailable for some agents and self-deluding for others (footnote: humans are "notorious for 'sour grapes'—believing they did not really want something after not getting it").

Worked example of a *bad* measure: measuring "the amount of dirt cleaned up in a single eight-hour shift" is gamed by a rational agent that cleans, dumps the dirt, re-cleans, etc. "A more suitable performance measure would reward the agent for having a clean floor. For example, one point could be awarded for each clean square at each time step (perhaps with a penalty for electricity consumed and noise generated)." General rule: "**it is better to design performance measures according to what one actually wants in the environment, rather than according to how one thinks the agent should behave.**"

"The selection of a performance measure is not always easy." The same average cleanliness "can be achieved by two different agents, one of which does a mediocre job all the time while the other cleans energetically but takes long breaks." The book calls the comparison "a deep philosophical question with far-reaching implications ... Which is better—a reckless life of highs and lows, or a safe but humdrum existence?"

#### Rationality (PDF 64–65)

"**What is rational at any given time depends on four things:**"
1. "The performance measure that defines the criterion of success."
2. "The agent's prior knowledge of the environment."
3. "The actions that the agent can perform."
4. "The agent's percept sequence to date."

**Definition (verbatim):** "For each possible percept sequence, a rational agent should select an action that is expected to maximize its performance measure, given the evidence provided by the percept sequence and whatever built-in knowledge the agent has."

Rationality is context-dependent: "we need to say what the performance measure is, what is known about the environment, and what sensors and actuators the agent has." For the vacuum agent the book assumes:

- "The performance measure awards **one point for each clean square at each time step**, over a 'lifetime' of **1000 time steps**."
- "The 'geography' of the environment is known a priori (Figure 2.2) but the dirt distribution and the initial location of the agent are not. Clean squares stay clean and sucking cleans the current square. The Left and Right actions move the agent left and right except when this would take the agent outside the environment, in which case the agent remains where it is."
- "The only available actions are **Left, Right, Suck, and NoOp** (do nothing)."
- "The agent correctly perceives its location and whether that location contains dirt."

"Under these circumstances the agent is indeed rational; its expected performance is at least as high as any other agent's." The same agent "would be irrational under different circumstances": it "will oscillate needlessly back and forth" once everything is clean; with a **penalty of one point for each movement left or right** it "will fare poorly"; a better agent would "do nothing once it is sure that all the squares are clean". If clean squares can become dirty again, it should re-check; if the geography is unknown, "the agent will need to explore it rather than stick to squares A and B."

#### Omniscience, learning, and autonomy (PDF 65–67)

"**An omniscient agent knows the actual outcome of its actions and can act accordingly; but omniscience is impossible in reality.**" The Champs-Élysées example: crossing a quiet street rationally, being flattened by "a cargo door [that] falls off a passing airliner" (footnote cites N. Henderson, "New door latches urged for Boeing 747 jumbo jets," *Washington Post*, August 24, 1989). "Was I irrational to cross the street? ... This example shows that **rationality is not the same as perfection. Rationality maximizes expected performance, while perfection maximizes actual performance.**" Retreating from perfection "is not just a question of being fair to agents. The point is that if we expect an agent to do what turns out to be the best action after the fact, it will be impossible to design an agent to fulfill this specification—unless we improve the performance of crystal balls or time machines."

"Our definition of rationality does not require omniscience, because the rational choice depends only on the percept sequence to date." Does that license not looking both ways? "Far from it!" First, crossing on an uninformative percept sequence is too risky; second, "a rational agent should choose the 'looking' action before stepping into the street, because looking helps maximize the expected performance. **Doing actions in order to modify future percepts—sometimes called information gathering—is an important part of rationality** and is covered in depth in Chapter 16. A second example of information gathering is provided by the **exploration** that must be undertaken by a vacuum-cleaning agent in an initially unknown environment."

"**Our definition requires a rational agent not only to gather information, but also to learn as much as possible from what it perceives.**" The agent's initial configuration "could reflect some prior knowledge of the environment, but as the agent gains experience this may be modified and augmented. There are extreme cases in which the environment is completely known a priori. In such cases, the agent need not perceive or learn; it simply acts correctly. Of course, such agents are very fragile."

Two animal illustrations:
- **Dung beetle**: "After digging its nest and laying its eggs, it fetches a ball of dung from a nearby heap to plug the entrance. If the ball of dung is removed from its grasp en route, the beetle continues on and pantomimes plugging the nest with the nonexistent dung ball, never noticing that it is missing. Evolution has built an assumption into the beetle's behavior, and when it is violated, unsuccessful behavior results."
- **Sphex wasp**: the female digs a burrow, stings a caterpillar, drags it to the burrow, enters to check, drags the caterpillar in, and lays eggs. "If an entomologist moves the caterpillar a few inches away while the sphex is doing the check, it will revert back to the 'drag' step of its plan, and will continue the plan without modification, even after dozens of caterpillar-moving interventions. The sphex is unable to learn that its innate plan is failing."

"Successful agents split the task of computing the agent function into **three different periods**: when the agent is being designed, some of the computation is done by its designers; when it is deliberating on its next action, the agent does more computation; and as it learns from experience, it does even more computation to decide how to modify its behavior."

**Autonomy**: "To the extent that an agent relies on the prior knowledge of its designer rather than on its own percepts, we say that the agent lacks **autonomy**. A rational agent should be autonomous—it should learn what it can to compensate for partial or incorrect prior knowledge." Practical caveat: "one seldom requires complete autonomy from the start: when the agent has had little or no experience, it would have to act randomly unless the designer gave some assistance. So, just as evolution provides animals with enough built-in reflexes so that they can survive long enough to learn for themselves, it would be reasonable to provide an artificial intelligent agent with some initial knowledge as well as an ability to learn. After sufficient experience of its environment, the behavior of a rational agent can become effectively independent of its prior knowledge. Hence, **the incorporation of learning allows one to design a single rational agent that will succeed in a vast variety of environments.**"

### 2.3 The Nature of Environments (PDF 67–73)

"**Task environments ... are essentially the 'problems' to which rational agents are the 'solutions.'**" "The flavor of the task environment directly affects the appropriate design for the agent program."

#### Specifying the task environment — PEAS (PDF 67–69)

"For the acronymically minded, we call this the **PEAS (Performance, Environment, Actuators, Sensors)** description. **In designing an agent, the first step must always be to specify the task environment as fully as possible.**"

**Automated taxi driver** (Figure 2.4) — the chapter's running example; the book warns "a fully automated taxi is currently somewhat beyond the capabilities of existing technology":

| PEAS element | Content |
|---|---|
| **Performance measure** | "Safe: fast, legal, comfortable trip, maximize profits" — the prose expands: "getting to the correct destination; minimizing fuel consumption and wear and tear; minimizing the trip time and/or cost; minimizing violations of traffic laws and disturbances to other drivers; maximizing safety and passenger comfort; maximizing profits. Obviously, some of these goals conflict, so there will be tradeoffs involved." |
| **Environment** | "Roads, other traffic, pedestrians, customers" — prose: "variety of roads, ranging from rural lanes and urban alleys to 12-lane freeways. The roads contain other traffic, pedestrians, stray animals, road works, police cars, puddles, and potholes. The taxi must also interact with potential and actual passengers." |
| **Actuators** | "Steering, accelerator, brake, signal, horn, display" — prose adds "output to a display screen or voice synthesizer to talk back to the passengers, and perhaps some way to communicate with other vehicles" |
| **Sensors** | "Cameras, sonar, speedometer, GPS, odometer, accelerometer, engine sensors, keyboard" — prose: "one or more controllable TV cameras, the speedometer, and the odometer ... an accelerometer ... the usual array of engine and electrical system sensors ... a satellite global positioning system (GPS) ... and infrared or sonar sensors ... a keyboard or microphone for the passenger to request a destination" |

**Figure 2.5 — examples of agent types and their PEAS descriptions** (reconstructed column-wise from the raw page; the OCR prints the five agent-type names first, then each column separately):

| Agent type | Performance measure | Environment | Actuators | Sensors |
|---|---|---|---|---|
| Medical diagnosis system | Healthy patient, minimize costs, lawsuits | Patient, hospital, staff | Display questions, tests, diagnoses, treatments, referrals | Keyboard entry of symptoms, findings, patient's answers |
| Satellite image analysis system | Correct image categorization | Downlink from orbiting satellite | Display categorization of scene | Color pixel arrays |
| Part-picking robot | Percentage of parts in correct bins | Conveyor belt with parts; bins | Jointed arm and hand | Camera, joint angle sensors |
| Refinery controller | Maximize purity, yield, safety | Refinery, operators | Valves, pumps, heaters, displays | Temperature, pressure, chemical sensors |
| Interactive English tutor | Maximize student's score on test | Set of students, testing agency | Display exercises, suggestions, corrections | Keyboard entry |

On "artificial" environments: "what matters is not the distinction between 'real' and 'artificial' environments, but **the complexity of the relationship among the behavior of the agent, the percept sequence generated by the environment, and the performance measure**." A conveyor-belt inspection robot is a simple "real" environment (fixed lighting, only known part kinds, "only two actions (accept or reject)"). In contrast, "some **software agents** (or **software robots** or **softbots**) exist in rich, unlimited domains" — e.g. a softbot flying a full flight simulator, or one scanning Internet news sources, which "will need some natural language processing abilities ... will need to learn what each customer is interested in, and it will need to change its plans dynamically". "**The Internet is an environment whose complexity rivals that of the physical world and whose inhabitants include many artificial agents.**"

#### Properties of task environments (PDF 69–73)

The chapter identifies "a fairly small number of dimensions along which task environments can be categorized. **These dimensions determine, to a large extent, the appropriate agent design and the applicability of each of the principal families of techniques for agent implementation.**" The definitions are explicitly "informal".

| Dimension | Definition (as stated) | Notes / examples | New terms |
|---|---|---|---|
| **Fully observable vs. partially observable** | "If an agent's sensors give it access to the complete state of the environment at each point in time, then we say that the task environment is **fully observable**." | "A task environment is **effectively fully observable** if the sensors detect all aspects that are relevant to the choice of action; relevance, in turn, depends on the performance measure." Fully observable is convenient because "the agent need not maintain any internal state". Partial observability arises "because of noisy and inaccurate sensors or because parts of the state are simply missing from the sensor data" (local dirt sensor; "an automated taxi cannot see what other drivers are thinking"). | fully observable, partially observable, effectively fully observable |
| **Deterministic vs. stochastic** | "If the next state of the environment is completely determined by the current state and the action executed by the agent, then we say the environment is **deterministic**; otherwise, it is **stochastic**." | "it is often better to think of an environment as deterministic or stochastic **from the point of view of the agent**" (partial observability can make a deterministic world *appear* stochastic). Taxi driving is stochastic ("one's tires blow out and one's engine seizes up without warning"); the described vacuum world is deterministic. | deterministic, stochastic, **strategic** ("If the environment is deterministic except for the actions of other agents, we say that the environment is **strategic**") |
| **Episodic vs. sequential** | "In an **episodic** task environment, the agent's experience is divided into atomic episodes. Each episode consists of the agent perceiving and then performing a single action. Crucially, the next episode does not depend on the actions taken in previous episodes." In **sequential** environments "the current decision could affect all future decisions." | Classification tasks are often episodic (spotting defective parts on an assembly line). Chess and taxi driving are sequential. "Episodic environments are much simpler ... because the agent does not need to think ahead." | episodic, sequential |
| **Static vs. dynamic** | "If the environment can change while an agent is deliberating, then we say the environment is **dynamic** for that agent; otherwise, it is **static**." "If the environment itself does not change with the passage of time but the agent's performance score does, then we say the environment is **semidynamic**." | Dynamic environments "are continuously asking the agent what it wants to do; if it hasn't decided yet, that counts as deciding to do nothing." Taxi driving is dynamic; "Chess, when played with a clock, is semidynamic. Crossword puzzles are static." | static, dynamic, semidynamic |
| **Discrete vs. continuous** | "The discrete/continuous distinction can be applied to the state of the environment, to the way time is handled, and to the percepts and actions of the agent." | Chess: finite distinct states, discrete percepts and actions. Taxi driving: "a continuous-state and continuous-time problem" with continuous actions (steering angles). "Input from digital cameras is discrete, strictly speaking, but is typically treated as representing continuously varying intensities and locations." | discrete, continuous |
| **Single agent vs. multiagent** | Distinguishes environments by whether other entities must be modelled as agents. | "The key distinction is whether B's behavior is best described as maximizing a performance measure whose value depends on agent A's behavior." Chess is "a **competitive** multiagent environment"; taxi driving is "a **partially cooperative** multiagent environment ... also partially competitive because, for example, only one car can occupy a parking space." | single agent, multiagent, competitive, cooperative |

Consequences noted: "communication often emerges as a rational behavior in multiagent environments; in some partially observable competitive environments, stochastic behavior is rational because it avoids the pitfalls of predictability." "The hardest case is partially observable, stochastic, sequential, dynamic, continuous, and multiagent ... **Taxi driving is hard in all these senses.**" Also: "most real situations are so complex that whether they are really deterministic is a moot point. For practical purposes, they must be treated as stochastic."

**Figure 2.6 — example environments and their characteristics:**

| Task environment | Observable | Deterministic | Episodic | Static | Discrete | Agents |
|---|---|---|---|---|---|---|
| Crossword puzzle | Fully | Deterministic | Sequential | Static | Discrete | Single |
| Chess with a clock | Fully | Strategic | Sequential | Semi | Discrete | Multi |
| Poker | Partially | Stochastic | Sequential | Static | Discrete | Multi |
| Backgammon | Fully | Stochastic | Sequential | Static | Discrete | Multi |
| Taxi driving | Partially | Stochastic | Sequential | Dynamic | Continuous | Multi |
| Medical diagnosis | Partially | Stochastic | Sequential | Dynamic | Continuous | Single |
| Image-analysis | Fully | Deterministic | Episodic | Semi | Continuous | Single |
| Part-picking robot | Partially | Stochastic | Episodic | Dynamic | Continuous | Single |
| Refinery controller | Partially | Stochastic | Sequential | Dynamic | Continuous | Single |
| Interactive English tutor | Partially | Stochastic | Sequential | Dynamic | Discrete | Multi |

"The answers are not always cut and dried": chess is listed fully observable although "strictly speaking, this is false because certain rules about castling, en passant capture, and draws by repetition require remembering some facts about the game history that are not observable as part of the board state." Other answers depend on how the environment is defined: medical diagnosis is single-agent "because the disease process in a patient is not profitably modeled as an agent", but "a medical-diagnosis system might also have to deal with recalcitrant patients and skeptical staff"; and diagnosis is episodic "if one conceives of the task as selecting a diagnosis given a list of symptoms" but sequential "if the task can include proposing a series of tests, evaluating progress over the course of treatment". Also: "many environments are episodic at higher levels than the agent's individual actions" — "a chess tournament consists of a sequence of games; each game is an episode".

**Environment class and environment generator.** The code repository at aima.cs.berkeley.edu "includes implementations of a number of environments, together with a general-purpose environment simulator that places one or more agents in a simulated environment, observes their behavior over time, and evaluates them according to a given performance measure." Because experiments are "often carried out not for a single environment, but for many environments drawn from an **environment class**", "the code repository also includes an **environment generator** for each environment class that selects particular environments (with certain likelihoods) in which to run the agent. For example, the vacuum environment generator initializes the dirt pattern and agent location randomly. We are then interested in the agent's **average performance over the environment class**. **A rational agent for a given environment class maximizes this average performance.**"

### 2.4 The Structure of Agents (PDF 73–83)

"The job of AI is to design the **agent program** that implements the agent function mapping percepts to actions. We assume this program will run on some sort of computing device with physical sensors and actuators—we call this the **architecture**: **agent = architecture + program**." The program "has to be one that is appropriate for the architecture. If the program is going to recommend actions like Walk, the architecture had better have legs." The architecture "makes the percepts from the sensors available to the program, runs the program, and feeds the program's action choices to the actuators as they are generated." "Chapters 24 and 25 deal directly with the sensors and actuators."

#### Agent programs (PDF 73–75)

"All [agent programs] have the same skeleton: they take the current percept as input from the sensors and return an action to the actuators." Key distinction: "**the agent program ... takes the current percept as input, and the agent function, which takes the entire percept history.** The agent program takes just the current percept ... because nothing more is available from the environment; if the agent's actions depend on the entire percept sequence, the agent will have to remember the percepts." A footnote notes an alternative skeleton: agent programs as coroutines running asynchronously, each with an input and output port.

**Figure 2.7 — TABLE-DRIVEN-AGENT** (pseudocode):

```
function TABLE-DRIVEN-AGENT(percept) returns an action
  static: percepts, a sequence, initially empty
          table, a table of actions, indexed by percept sequences, initially fully specified
  append percept to the end of percepts
  action ← LOOKUP(percepts, table)
  return action
```

"The table represents explicitly the agent function that the agent program embodies."

**Why the table-driven approach is doomed** (the chapter's central feasibility argument). "Let $P$ be the set of possible percepts and let $T$ be the lifetime of the agent (the total number of percepts it will receive). The lookup table will contain $\sum_{t=1}^{T} |P|^t$ entries." *(the exponent expression is garbled by OCR — see warnings)*

"Consider the automated taxi: **the visual input from a single camera comes in at the rate of roughly 27 megabytes per second (30 frames per second, 640 × 480 pixels with 24 bits of color information)**. This gives a lookup table with over $10^{250{,}000{,}000{,}000}$ entries for an hour's driving. Even the lookup table for chess—a tiny, well-behaved fragment of the real world—would have at least [figure lost to OCR: 10^150] entries. The daunting size of these tables (**the number of atoms in the observable universe is less than $10^{80}$**) means that (a) no physical agent in this universe will have the space to store the table, (b) the designer would not have time to create the table, (c) no agent could ever learn all the right table entries from its experience, and (d) even if the environment is simple enough to yield a feasible table size, the designer still has no guidance about how to fill in the table entries."

"Despite all this, TABLE-DRIVEN-AGENT does do what we want: it implements the desired agent function. **The key challenge for AI is to find out how to write programs that, to the extent possible, produce rational behavior from a small amount of code rather than from a large number of table entries.**" Analogy: "the huge tables of square roots used by engineers and schoolchildren prior to the 1970s have now been replaced by a five-line program for Newton's method running on electronic calculators. The question is, can AI do for general intelligent behavior what Newton did for square roots? We believe the answer is yes."

"The remainder of this section outlines four basic kinds of agent program ... Simple reflex agents; Model-based reflex agents; Goal-based agents; and Utility-based agents." Then "we explain in general terms how to convert all these into learning agents."

#### Simple reflex agents (PDF 75–77)

"The simplest kind of agent is the **simple reflex agent**. These agents select actions on the basis of the **current percept**, ignoring the rest of the percept history."

**Figure 2.8 — the vacuum-agent program:**

```
function REFLEX-VACUUM-AGENT([location, status]) returns an action
  if status = Dirty then return Suck
  else if location = A then return Right
  else if location = B then return Left
```

"The most obvious reduction comes from ignoring the percept history, which cuts down the number of possibilities **from $4^T$ to just 4**. A further, small reduction comes from the fact that, when the current square is dirty, the action does not depend on the location."

The taxi illustration: "If the car in front brakes, and its brake lights come on, then you should notice this and initiate braking ... We call such a connection a **condition-action rule**: written as `if car-in-front-is-braking then initiate-braking`." A footnote: "Also called **situation-action rules**, **productions**, or **if-then rules**." "Humans also have many such connections, some of which are learned responses (as for driving) and some of which are innate reflexes (such as blinking when something approaches the eye)."

A general interpreter is preferable to a program tied to one environment. **Figure 2.10 — SIMPLE-REFLEX-AGENT:**

```
function SIMPLE-REFLEX-AGENT(percept) returns an action
  static: rules, a set of condition-action rules
  state ← INTERPRET-INPUT(percept)
  rule ← RULE-MATCH(state, rules)
  action ← RULE-ACTION[rule]
  return action
```

"The INTERPRET-INPUT function generates an abstracted description of the current state from the percept, and the RULE-MATCH function returns the first rule in the set of rules that matches the given state description. Note that the description in terms of 'rules' and 'matching' is purely conceptual; actual implementations can be as simple as a collection of logic gates implementing a Boolean circuit." (In the schematic diagrams, "we use rectangles to denote the current internal state of the agent's decision process and ovals to represent the background information used in the process.")

Limitation: "Simple reflex agents have the admirable property of being simple, but they turn out to be of very limited intelligence. The agent in Figure 2.10 will work only if the correct decision can be made on the basis of only the current percept—that is, **only if the environment is fully observable**. Even a little bit of unobservability can cause serious trouble." Example: the braking rule assumes the condition can be determined from the current video image if the car has a centrally mounted brake light; "older models have different configurations of taillights, brake lights, and turn-signal lights, and it is not always possible to tell from a single image whether the car is braking. A simple reflex agent driving behind such a car would either brake continuously and unnecessarily, or, worse, never brake at all."

Vacuum variant: with only a dirt sensor, "just two possible percepts: [Dirty] and [Clean] ... Moving Left fails (for ever) if it happens to start in square A, and moving Right fails (for ever) if it happens to start in square B. **Infinite loops are often unavoidable for simple reflex agents operating in partially observable environments.**"

**Randomization**: "Escape from infinite loops is possible if the agent can randomize its actions. For example, if the vacuum agent perceives [Clean], it might flip a coin to choose between Left and Right. It is easy to show that the agent will reach the other square in an average of **two steps** ... Hence, a randomized simple reflex agent might outperform a deterministic simple reflex agent." But: "In single-agent environments, randomization is usually not rational. It is a useful trick ... but in most cases we can do much better with more sophisticated deterministic agents."

#### Model-based reflex agents (PDF 77–78)

"The most effective way to handle partial observability is for the agent to keep track of the part of the world it can't see now. That is, the agent should maintain some sort of **internal state** that depends on the percept history and thereby reflects at least some of the unobserved aspects of the current state." For braking, "the internal state is not too extensive—just the previous frame from the camera"; for lane changing "the agent needs to keep track of where the other cars are".

"Updating this internal state information ... requires **two kinds of knowledge** to be encoded in the agent program. First, we need some information about **how the world evolves independently of the agent** ... Second, we need some information about **how the agent's own actions affect the world** ... This knowledge about 'how the world works'—whether implemented in simple Boolean circuits or in complete scientific theories—is called a **model** of the world. An agent that uses such a model is called a **model-based agent**."

**Figure 2.12 — REFLEX-AGENT-WITH-STATE:**

```
function REFLEX-AGENT-WITH-STATE(percept) returns an action
  static: state, a description of the current world state
          rules, a set of condition-action rules
          action, the most recent action, initially none
  state ← UPDATE-STATE(state, action, percept)
  rule ← RULE-MATCH(state, rules)
  action ← RULE-ACTION[rule]
  return action
```

"The interesting part is the function UPDATE-STATE, which is responsible for creating the new internal state description. As well as interpreting the new percept in the light of existing knowledge about the state, it uses information about how the world evolves to keep track of the unseen parts of the world, and also must know about what the agent's actions do to the state of the world. Detailed examples appear in Chapters 10 and 17."

#### Goal-based agents (PDF 78–80)

"Knowing about the current state of the environment is not always enough to decide what to do. For example, at a road junction, the taxi can turn left, turn right, or go straight on. The correct decision depends on where the taxi is trying to get to. In other words, as well as a current state description, the agent needs some sort of **goal** information that describes situations that are desirable." The agent "can combine this with information about the results of possible actions ... in order to choose actions that achieve the goal." "**Search (Chapters 3 to 6) and planning (Chapters 11 and 12) are the subfields of AI devoted to finding action sequences that achieve the agent's goals.**"

"Decision making of this kind is fundamentally different from the condition-action rules ... in that it involves **consideration of the future**—both 'What will happen if I do such-and-such?' and 'Will that make me happy?' In the reflex agent designs, this information is not explicitly represented, because the built-in rules map directly from percepts to actions."

Trade-off: "Although the goal-based agent appears less efficient, it is **more flexible** because the knowledge that supports its decisions is represented explicitly and can be modified. If it starts to rain, the agent can update its knowledge of how effectively its brakes will operate; this will automatically cause all of the relevant behaviors to be altered ... For the reflex agent, on the other hand, we would have to rewrite many condition-action rules. The goal-based agent's behavior can easily be changed to go to a different location. The reflex agent's rules for when to turn and when to go straight will work only for a single destination."

#### Utility-based agents (PDF 80)

"Goals alone are not really enough to generate high-quality behavior in most environments ... there are many action sequences that will get the taxi to its destination (thereby achieving the goal) but some are quicker, safer, more reliable, or cheaper than others. **Goals just provide a crude binary distinction between 'happy' and 'unhappy' states**, whereas a more general performance measure should allow a comparison of different world states according to exactly how happy they would make the agent." Because "'happy' does not sound very scientific", the terminology is **utility**: "if one world state is preferred to another, then it has higher **utility** for the agent." A **utility function** "maps a state (or a sequence of states) onto a real number, which describes the associated degree of happiness." (Footnote: "'utility' here refers to 'the quality of being useful,' not to the electric company or water works.")

"A complete specification of the utility function allows rational decisions in **two kinds of cases where goals are inadequate**. First, when there are **conflicting goals**, only some of which can be achieved (for example, speed and safety), the utility function specifies the appropriate tradeoff. Second, when there are **several goals** that the agent can aim for, none of which can be achieved with certainty, utility provides a way in which the likelihood of success can be weighed up against the importance of the goals."

"In Chapter 16, we will show that **any rational agent must behave as if it possesses a utility function whose expected value it tries to maximize**. An agent that possesses an explicit utility function therefore can make rational decisions, and it can do so via a general-purpose algorithm that does not depend on the specific utility function being maximized. In this way, the 'global' definition of rationality—designating as rational those agent functions that have the highest performance—is turned into a 'local' constraint on rational-agent designs that can be expressed in a simple program." Figure 2.14 shows the structure: "It uses a model of the world, along with a utility function that measures its preferences among states of the world. Then it chooses the action that leads to the best expected utility, where expected utility is computed by averaging over all possible outcome states, weighted by the probability of the outcome."

#### Learning agents (PDF 80–83)

Motivation: Turing (1950) considered programming intelligent machines by hand, estimated the work, and concluded "Some more expeditious method seems desirable." "The method he proposes is to build learning machines and then to teach them. In many areas of AI, this is now the preferred method for creating state-of-the-art systems." Second advantage: "it allows the agent to operate in initially unknown environments and to become more competent than its initial knowledge alone might allow."

Four conceptual components (Figure 2.15):

| Component | Role (as stated) |
|---|---|
| **Learning element** | "responsible for making improvements" |
| **Performance element** | "responsible for selecting external actions"; "what we have previously considered to be the entire agent: it takes in percepts and decides on actions" |
| **Critic** | "tells the learning element how well the agent is doing with respect to a fixed performance standard"; "the percepts themselves provide no indication of the agent's success" (a chess program may perceive checkmate but needs a standard to know it is good); "it is important that the performance standard be fixed ... one should think of it as being outside the agent altogether, because the agent must not modify it to fit its own behavior" |
| **Problem generator** | "responsible for suggesting actions that will lead to new and informative experiences"; "if the performance element had its way, it would keep doing the actions that are best, given what it knows. But if the agent is willing to explore a little, and do some perhaps suboptimal actions in the short run, it might discover much better actions for the long run" |

"The design of the learning element depends very much on the design of the performance element. When trying to design an agent that learns a certain capability, the first question is not 'How am I going to get it to learn this?' but '**What kind of performance element will my agent need to do this once it has learned how?**'"

Illustration (Galileo): "Galileo did not think that dropping rocks from the top of a tower in Pisa was valuable in itself ... His aim was to modify his own brain, by identifying a better theory of the motion of objects."

Worked taxi example: "The performance element consists of whatever collection of knowledge and procedures the taxi has for selecting its driving actions ... The critic observes the world and passes information along to the learning element. For example, after the taxi makes a quick left turn across three lanes of traffic, the critic observes the shocking language used by other drivers. From this experience, the learning element is able to formulate a rule saying this was a bad action, and the performance element is modified by installing the new rule. The problem generator might identify certain areas of behavior in need of improvement and suggest experiments, such as trying out the brakes on different road surfaces under different conditions."

"The learning element can make changes to any of the 'knowledge' components shown in the agent diagrams (Figures 2.9, 2.11, 2.13, and 2.14). The simplest cases involve learning directly from the percept sequence. Observation of pairs of successive states of the environment can allow the agent to learn '**How the world evolves**,' and observation of the results of its actions can allow the agent to learn '**What my actions do**.'" These "do not need to access the external performance standard—in a sense, the standard is the universal one of making predictions that agree with experiment." Utility learning is harder: "suppose the taxi-driving agent receives no tips from passengers who have been thoroughly shaken up during the trip. The external performance standard must inform the agent that the loss of tips is a negative contribution to its overall performance ... In a sense, the performance standard distinguishes part of the incoming percept as a **reward** (or penalty) ... Hard-wired performance standards such as pain and hunger in animals can be understood in this way" (see Chapter 21).

Unifying theme: "**Learning in intelligent agents can be summarized as a process of modification of each component of the agent to bring the components into closer agreement with the available feedback information, thereby improving the overall performance of the agent.**"

### 2.5 Summary (PDF 83) — seven points

1. "An **agent** is something that perceives and acts in an environment. The **agent function** for an agent specifies the action taken by the agent in response to any percept sequence."
2. "The **performance measure** evaluates the behavior of the agent in an environment. A **rational agent** acts so as to maximize the expected value of the performance measure, given the percept sequence it has seen so far."
3. "A **task environment** specification includes the performance measure, the external environment, the actuators, and the sensors. In designing an agent, the first step must always be to specify the task environment as fully as possible."
4. "Task environments vary along several significant dimensions. They can be fully or partially observable, deterministic or stochastic, episodic or sequential, static or dynamic, discrete or continuous, and single-agent or multiagent."
5. "The **agent program** implements the agent function. There exists a variety of basic agent-program designs, reflecting the kind of information made explicit and used in the decision process. The designs vary in efficiency, compactness, and flexibility. The appropriate design of the agent program depends on the nature of the environment."
6. "**Simple reflex agents** respond directly to percepts, whereas **model-based reflex agents** maintain internal state to track aspects of the world that are not evident in the current percept. **Goal-based agents** act to achieve their goals, and **utility-based agents** try to maximize their own expected 'happiness.'"
7. "All agents can improve their performance through **learning**."

### Bibliographical and Historical Notes (PDF 84–85)

- "The central role of action in intelligence—the notion of **practical reasoning**—goes back at least as far as Aristotle's *Nicomachean Ethics*. Practical reasoning was also the subject of McCarthy's (1958) influential paper 'Programs with Common Sense.'"
- "The concept of a **controller** in control theory is identical to that of an agent in AI." "AI has concentrated for most of its history on isolated components of agents—question-answering systems, theorem-provers, vision systems, and so on—rather than on whole agents. The discussion of agents in the text by Genesereth and Nilsson (1987) was an influential exception."
- Rationality: "In AI, the concept was of peripheral interest until the mid-1980s ... A paper by Jon Doyle (1983) predicted that rational agent design would come to be seen as the core mission of AI."
- Environment properties in the control tradition: "classical control systems (Dorf and Bishop, 1999) handle fully observable, deterministic environments; stochastic optimal control (Kumar and Varaiya, 1986) handles partially observable, stochastic environments; and hybrid control (Henzinger and Sastry, 1998) deals with environments containing both discrete and continuous elements." The observable/partially observable distinction is "central in the dynamic programming literature developed in the field of operations research (Puterman, 1994)".
- "Reflex agents were the primary model for psychological behaviorists such as Skinner (1953), who attempted to reduce the psychology of organisms strictly to input/output or stimulus/response mappings. The advance from behaviorism to **functionalism** in psychology, which was at least partly driven by the application of the computer metaphor to agents (Putnam, 1960; Lewis, 1966), introduced the internal state of the agent into the picture." Work by Rosenschein (1985) and Brooks (1986) questioned the view that pure reflex agents with state are "too simple to provide much leverage" (see Chapter 25). Keeping track of complex environments: Hamscher et al. (1992); Remote Agent is "a particularly impressive example" (Muscettola et al., 1998; Jonsson et al., 2000).
- Goal-based agents: "from Aristotle's view of practical reasoning to McCarthy's early papers on logical AI"; "**Shakey the Robot** (Fikes and Nilsson, 1971; Nilsson, 1984) was the first robotic embodiment of a logical, goal-based agent"; "**agent-oriented programming** was developed by Shoham (1993)"; Newell and Simon's *Human Problem Solving* (1972); goals as "desires (general) and intentions (currently pursued)" in Bratman (1987).
- Utility-based: "Horvitz et al. (1988) specifically suggest the use of rationality conceived as the maximization of expected utility as a basis for AI. The text by Pearl (1988) was the first in AI to cover probability and utility theory in depth."
- Learning agents: "The general design ... portrayed in Figure 2.15 is classic in the machine learning literature (Buchanan et al., 1978; Mitchell, 1997). Examples ... go back at least as far as Arthur Samuel's (1959, 1967) learning program for playing checkers."
- Agents and the Internet: softbots (Etzioni and Weld, 1994); *Readings in Agents* (Huhns and Singh, 1998); *Foundations of Rational Agency* (Wooldridge and Rao, 1999); *Multiagent Systems* (Weiss, 1999); conferences: International Conference on Autonomous Agents, International Workshop on Agent Theories, Architectures, and Languages, International Conference on Multiagent Systems; "Finally, *Dung Beetle Ecology* (Hanski and Cambefort, 1991) provides a wealth of interesting information on the behavior of dung beetles."

### Exercises (PDF 85–87)

2.1 Define agent, agent function, agent program, rationality, autonomy, reflex agent, model-based agent, goal-based agent, utility-based agent, learning agent. 2.2 Difference between the performance measure and the utility function. 2.3 Agent functions vs. agent programs: multiple programs per function? functions implementable by no program? one function per program per architecture? how many programs with an $n$-bit architecture? 2.4 Rationality of vacuum agents: (a) prove Figure 2.3's function rational under the page-36 assumptions; (b) design a function for the "−1 per movement" measure and say whether internal state is needed; (c) designs when clean squares can get dirty and geography is unknown, and what the agent should learn. 2.5 PEAS for a robot soccer player, an Internet book-shopping agent, an autonomous Mars rover, a mathematician's theorem-proving assistant. 2.6 Characterise those four environments per §2.3 and select a design. 2.7–2.12 (keyboard-marked) vacuum-world programming projects: performance-measuring environment simulator; simple reflex agent over all initial configurations; the movement-penalty variant; unknown geography with Up/Down; a "bump" sensor instead of a location sensor; and stochastic variants — (a) **Murphy's law**: "**twenty-five percent** of the time, the Suck action fails to clean the floor if it is dirty and deposits dirt onto the floor if the floor is clean", with a dirt sensor "wrong **10%** of the time"; (b) **small children**: "At each time step, each clean square has a **10%** chance of becoming dirty."

## Số liệu & dữ kiện (Numbers, dates, names, parameters)

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Agent definition | perceives via sensors, acts via actuators | PDF 61 / p.32 |
| Vacuum world | 2 locations (A, B); actions Left, Right, Suck, NoOp | PDF 62–63 / p.33–34 |
| Vacuum rationality assumptions | 1 point per clean square per time step; lifetime 1000 time steps | PDF 65 / p.36 |
| Rationality depends on | 4 things (performance measure, prior knowledge, actions, percept sequence) | PDF 64 / p.35 |
| Behaviourism dates (cross-ref) | ~1920–1960 | PDF 42 / p.13 (ch.1) |
| Taxi environment | roads from rural lanes to 12-lane freeways | PDF 67 / p.38 |
| Environment dimensions | 6 named dimensions + 4 refinements (effectively fully observable, strategic, semidynamic, competitive/cooperative) | PDF 69–72 / p.40–43 |
| Hardest environment | partially observable, stochastic, sequential, dynamic, continuous, multiagent | PDF 72 / p.43 |
| Figure 2.6 rows | 10 task environments | PDF 72 / p.43 |
| Architecture equation | agent = architecture + program | PDF 73 / p.44 |
| Table size | $\sum_{t=1}^{T}\lvert P\rvert^t$ entries | PDF 74 / p.45 |
| Taxi camera rate | ~27 megabytes/second = 30 frames/second × 640×480 pixels × 24 bits | PDF 74 / p.45 |
| Taxi lookup table | over $10^{250{,}000{,}000{,}000}$ entries for an hour's driving | PDF 74 / p.45 |
| Chess lookup table | "at least [exponent lost]" entries | PDF 74 / p.45 |
| Atoms in observable universe | less than $10^{80}$ | PDF 74 / p.45 |
| Reduction from table to reflex program | $4^T$ → 4 | PDF 75 / p.46 |
| Newton's method replacement | "a five-line program" | PDF 74 / p.45 |
| Randomised vacuum agent | reaches the other square in an average of 2 steps | PDF 77 / p.48 |
| Learning agent components | 4 (learning element, performance element, critic, problem generator) | PDF 81–82 / p.52–53 |
| Exercise 2.12a | Suck fails / deposits dirt 25% of the time; dirt sensor wrong 10% of the time | PDF 87 / p.58 |
| Exercise 2.12b | each clean square becomes dirty with 10% chance per time step | PDF 87 / p.58 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **OCR damage in this chapter:** "pe@ect or otherwise" (PDF 61) = "perfect or otherwise"; "bouind" = "bound"; "Ihe" = "the"; "Nowig" = "Norvig"; "ob~ervable" = "observable"; "sequentiaL" = "sequential"; "Ratioilality" = "Rationality"; "cornbinat.oria1" = "combinatorial"; "Continons"/"Continuou.~" = "Continuous"; "dnving" = "driving"; "MEN$~~N,~~{T" (PDF 65) is the margin marker for "RATIONAL AGENT"; "s:ymptoms" = "symptoms"; "actuatorn"/"actuatom" = "actuators"; "R~~~~~-V~cuu~-A~~~~" = "REFLEX-VACUUM-AGENT"; "Ru~~-M~TcH" = "RULE-MATCH"; "INTERPRET-I[NPUT" = "INTERPRET-INPUT"; "funcl-ion" = "function"; "peirformance" = "performance"; "air~iner" = "airliner"; "in ,which" = "in which"; "th~e" = "the"; "asle" = "as"; "in~" = "in".
- **Pseudocode was heavily mangled by OCR.** The four function names and bodies above are reconstructed to be runnable-looking pseudocode consistent with the prose; the printed names are `TABLE-DRIVEN-AGENT`, `REFLEX-VACUUM-AGENT`, `SIMPLE-REFLEX-AGENT`, `REFLEX-AGENT-WITH-STATE`. The arrow symbol in the raw OCR appears as "`+-`" or "`t`" and is rendered here as `←`.
- **Table-size formula and the chess number are partly lost.** The raw OCR reads "The lookup table will contain `c:= ('PIt` entries", i.e. the summation with exponent is not recoverable character-by-character; the form $\sum_{t=1}^{T}|P|^t$ is the reading consistent with "Let $P$ be the set of possible percepts and let $T$ be the lifetime". The chess entry's exponent is **missing entirely** in the raw text ("would have at least  entries") — `[KHÔNG RÕ: số mũ của bảng tra cứu cờ vua bị mất trong bản OCR]`. Do not fill in a number from memory.
- **Figure 2.5 was column-scrambled by OCR**: the raw page prints the five agent-type names, then the Performance-Measure column, then Environment, then Actuators, then Sensors, with the caption interleaved. The table above reconstructs row-by-row using the column order of the printed labels; each cell is verbatim from its column.
- **Figure 2.6 answers are the book's own, and the book itself flags exceptions**: chess is not *strictly* fully observable (castling, en passant, draws by repetition); "Some other answers in the table depend on how the task environment is defined"; medical diagnosis may be single- or multi-agent and episodic or sequential depending on the task conception; environments can be episodic at a higher level (a chess tournament). Do not treat Figure 2.6 as definitional.
- **Chapter 1 used different terminology** (footnote on PDF 70): "The first edition of this book used the terms **accessible** and **inaccessible** instead of fully and partially observable; **nondeterministic** instead of stochastic; and **nonepisodic** instead of sequential. The new terminology is more consistent with established usage."
- **"Sequential" is ambiguous** (footnote): "The word 'sequential' is also used in computer science as the antonym of 'parallel.' The two meanings are largely unrelated."
- **The book does not claim the taxi is buildable**: "a fully automated taxi is currently somewhat beyond the capabilities of existing technology."
- **Condition-action rules have four names**: condition-action rules, situation-action rules, productions, if-then rules (footnote PDF 75).
- **The critic's standard must be fixed and external**: an agent "must not modify it to fit its own behavior" — this is a constraint, not an implementation detail.
- The chapter uses "happiness" informally for utility and explicitly apologises for it; the footnote disambiguates "utility" from a public utility company.

## Nguồn gốc (Provenance)

- `knowledge_base/raw/book/chapters/02_intelligent_agents.md`, PDF pages 61–87 = book pages 32–58. §2.1 PDF 61–63 (p.32–34); §2.2 PDF 63–67 (p.34–38); §2.3 PDF 67–73 (p.38–44); §2.4 PDF 73–83 (p.44–54); §2.5 PDF 83–84 (p.54–55); Bibliographical notes PDF 84–85 (p.55–56); Exercises PDF 85–87 (p.56–58).
- Section start pages cross-checked against the printed Contents (raw `00_front_matter.md`, PDF 16–17), which also supplies the sub-section page numbers 49, 51, 51, 54, 55, 56.

## Chủ đề liên quan (Related)

- [Front matter — Preface & Contents](./00_front_matter.md) — where Chapter 2 sits in the eight-part structure.
- [Chương 1 — Introduction](./01_introduction.md) — §1.1d defines the rational-agent approach that this chapter operationalises; §1.2.7 (control theory) and §1.2.5 (psychology) are the roots traced in the bibliographical notes.
- [Skill: specify-ai-agent-task-environment](../../skill_set/specify-ai-agent-task-environment/SKILL.md) — turns §2.3 (PEAS + environment properties) and §2.4 (agent designs) into a repeatable procedure.
- [Glossary g1](../_contrib/glossary_g1.md) — verbatim definitions of every NEW TERM in Chapter 2.
- [Facts g1](../_contrib/facts_g1.md) — the numbers above in one flat table.
- [Coverage g1](../_contrib/coverage_g1.md) — section-by-section coverage map.
