---
source: AIMA 2nd edition, Chapter 12 (PDF 446-490) + Chapter 13 (PDF 491-520)
topics: [facts, numbers, dates, proper names, parameters, bibliographic data, complexity results]
last_processed: 2026-12-09
---

# Facts g6 — Số liệu, năm, tên riêng, tham số (Chương 12 và Chương 13)

Format: `| Dữ kiện | Giá trị | Nguồn |`. Nguồn gives the raw chapter file + PDF page, with the book page in parentheses (book page = PDF page − 29). Rows whose value had to be resolved against an OCR defect are marked **⚠** and explained in section F.

## A. Chapter 12 — scheduling and resources (§12.1)

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Duration to install engine E1 in chassis C1 | **30** minutes ⚠ | 12_planning_real_world.md, PDF 447 (sách 418) |
| Duration to install engine E2 in chassis C2 | **60** minutes | 12_planning_real_world.md, PDF 447 (sách 418) |
| Duration to fit wheels W1 to C1 | **30** minutes | 12_planning_real_world.md, PDF 447 (sách 418) |
| Duration to fit wheels W2 to C2 | **15** minutes | 12_planning_real_world.md, PDF 447 (sách 418) |
| Duration of `Inspect(c)` | **10** minutes | 12_planning_real_world.md, PDF 447 (sách 418) |
| Number of jobs / actions per job in the example | **2** jobs (C1, C2), **3** actions each | 12_planning_real_world.md, PDF 446–447 (sách 417–418) |
| Optimal makespan, **no** resource constraints | **85** minutes | 12_planning_real_world.md, PDF 448 (sách 419) |
| Slack of every C1 action (no resources) | **15** minutes | 12_planning_real_world.md, PDF 448 (sách 419) |
| Slack of every critical-path action | **0** (stated to always hold) | 12_planning_real_world.md, PDF 448 (sách 419) |
| Number of paths in the Figure 12.2 partial-order plan | **2** | 12_planning_real_world.md, PDF 447 (sách 418) |
| Complexity of the critical path algorithm | **O(Nb)** — `N` actions, `b` max branching factor | 12_planning_real_world.md, PDF 448 (sách 419) |
| Resources in the extended example | **1** engine hoist, **1** wheel station, **2** inspectors | 12_planning_real_world.md, PDF 450 (sách 421) |
| Optimal makespan, **with** resource constraints | **115** minutes | 12_planning_real_world.md, PDF 450 (sách 421) |
| Number of schedules existing for that problem | **2** (depends on which assembly uses the engine station first); the optimal one is shown | 12_planning_real_world.md, Figure 12.4 caption, PDF 450 (sách 421) |
| Makespan produced by MINIMUM SLACK | **130** minutes | 12_planning_real_world.md, PDF 451 (sách 422) |
| Max simultaneous inspectors needed | **1** (so one inspector can be reassigned) | 12_planning_real_world.md, PDF 449 (sách 420) |
| Backtracking factor if inspectors are individuals, not a quantity | **10!** ways of assigning inspectors to 10 concurrent `Inspect` actions | 12_planning_real_world.md, PDF 449 (sách 420) |
| Year of the challenge job-shop problem cited | **1963** | 12_planning_real_world.md, PDF 450 (sách 421) |
| That problem's size | **10** machines, **10** jobs, **100** actions each | 12_planning_real_world.md, PDF 450 (sách 421) |
| How long it stayed unsolved | **23 years** (Lawler et al., 1993) | 12_planning_real_world.md, PDF 450 (sách 421) |
| Complexity of resource-constrained earliest-completion scheduling | **NP-hard** | 12_planning_real_world.md, PDF 449 (sách 420) |
| Approaches tried on it | branch-and-bound, simulated annealing, tabu search, constraint satisfaction, other Part II techniques | 12_planning_real_world.md, PDF 450 (sách 421) |
| Heuristic that MINIMUM SLACK mirrors in CSP | most-constrained-variable | 12_planning_real_world.md, PDF 451 (sách 422) |

## B. Chapter 12 — hierarchical planning and complexity (§12.2)

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Number of actions in the `BuildHouse` decomposition | **4** (`GetPermit`, `HireBuilder`, `Construction`, `PayBuilder`) | 12_planning_real_world.md, PDF 453 (sách 424) |
| External preconditions of `BuildHouse` | `Land`, `Money` | 12_planning_real_world.md, PDF 452 (sách 423) |
| External effects of `BuildHouse` | `House`, `¬Money` | 12_planning_real_world.md, PDF 452 (sách 423) |
| Primary vs secondary effect in the example | primary `House`; secondary `¬Money` | 12_planning_real_world.md, PDF 452 (sách 423) |
| Interior effect negated by `Construction` | `Permit` (otherwise one permit could build many houses) | 12_planning_real_world.md, PDF 454 footnote 3 (sách 425) |
| Cost of a nonhierarchical forward state-space planner | **O(bⁿ)** — `b` actions per state, `n`-action plan | 12_planning_real_world.md, PDF 458 (sách 429) |
| HTN regular-decomposition parameters | `d` decompositions per non-primitive action, `k` actions per decomposition | 12_planning_real_world.md, PDF 458 (sách 429) |
| Number of levels below the root | **log_k n** | 12_planning_real_world.md, PDF 458 (sách 429) |
| Number of internal decomposition nodes | **1 + k + k² + … + k^{log_k n} = (n − 1)/(k − 1)** | 12_planning_real_world.md, PDF 458 (sách 429) |
| Number of regular decomposition trees | **d^{(n−1)/(k−1)}** | 12_planning_real_world.md, PDF 458 (sách 429) |
| O-PLAN application at Hitachi — product line | **350** different products | 12_planning_real_world.md, PDF 459 (sách 430) |
| O-PLAN application at Hitachi — machines | **35** assembly machines | 12_planning_real_world.md, PDF 459 (sách 430) |
| O-PLAN application at Hitachi — operations | over **2000** different operations | 12_planning_real_world.md, PDF 459 (sách 430) |
| O-PLAN schedule generated | **30-day** schedule, **three 8-hour shifts** a day, **millions** of steps | 12_planning_real_world.md, PDF 459 (sách 430) |
| Decidability of pure HTN planning | **undecidable**, even with a finite state space | 12_planning_real_world.md, PDF 456 (sách 427) |
| Decidability of hybrid POP+HTN | **decidable** (POP alone decides plan existence) | 12_planning_real_world.md, PDF 457 (sách 428) |

## C. Chapter 12 — systems, planners and bibliographic facts

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| DEVISER | Vere, **1983** — first to deal with planning with continuous time | 12_planning_real_world.md, PDF 484 (sách 455) |
| FORBIN | Dean et al., **1990** — systematic representation of time in plans; used for factory control | 12_planning_real_world.md, PDF 484 (sách 455) |
| NONLIN+ | Tate and Whiter, **1984** — reasoning about limited resources; used for naval logistics planning | 12_planning_real_world.md, PDF 484 (sách 455) |
| SIPE | Wilkins, **1988, 1990**; "System for Interactive Planning and Execution monitoring"; first planner to deal systematically with replanning; used for aircraft-carrier flight-deck operations, an Australian beer factory's job-shop scheduling, and multistory building construction | 12_planning_real_world.md, PDF 484, 486–487 (sách 455, 457–458) |
| O-PLAN | Bell and Tate, **1985** — HTN planner with a uniform general representation of time and resource constraints; also applied to software procurement planning at Price Waterhouse and back-axle assembly planning at Jaguar Cars | 12_planning_real_world.md, PDF 484 (sách 455) |
| ISIS | Fox et al., **1982**; Fox, **1990** — job shop scheduling at Westinghouse | 12_planning_real_world.md, PDF 484 (sách 455) |
| GARI | Descotte and Latombe, **1985** — machining and construction of mechanical parts | 12_planning_real_world.md, PDF 484 (sách 455) |
| SAPA | Do and Kambhampati, **2001** — forward state-space search with sophisticated heuristics for durations and resources | 12_planning_real_world.md, PDF 484 (sách 455) |
| T4 | Haslum and Geffner, **2001** — same approach as SAPA | 12_planning_real_world.md, PDF 484 (sách 455) |
| ASPEN | Fukunaga et al., **1997** — expressive action language guided by human-written domain heuristics | 12_planning_real_world.md, PDF 484 (sách 455) |
| HSTS | Jonsson et al., **2000** — as ASPEN | 12_planning_real_world.md, PDF 484 (sách 455) |
| IxTeT | Ghallab and Laruelle, **1994** — as ASPEN | 12_planning_real_world.md, PDF 484 (sách 455) |
| T-SCHED | Drabble, **1990** — scheduled mission-command sequences for the UoSAT-II satellite | 12_planning_real_world.md, PDF 484 (sách 455) |
| OPTIMUM-AIV | Aarup et al., **1994**, based on O-PLAN — spacecraft assembly at the European Space Agency | 12_planning_real_world.md, PDF 484 (sách 455) |
| PLAN-ERS1 | Fuchs et al., **1990**, based on O-PLAN — observation planning at ESA | 12_planning_real_world.md, PDF 484 (sách 455) |
| SPIKE | Johnston and Adorf, **1992** — observation planning at NASA for the Hubble Space Telescope | 12_planning_real_world.md, PDF 485 (sách 456) |
| Space Shuttle Ground Processing Scheduling System | Deale et al., **1994** — job-shop scheduling of up to **16,000 worker-shifts** | 12_planning_real_world.md, PDF 485 (sách 456) |
| Remote Agent | Muscettola et al., **1998** — first autonomous planner-scheduler to control a spacecraft; flew on **Deep Space One** in **1999** | 12_planning_real_world.md, PDF 485 (sách 456) |
| Job-shop survey / theory references | Vaessens et al., **1996** (survey in operations research); Martin and Shmoys, **1996** (theoretical results) | 12_planning_real_world.md, PDF 485 (sách 456) |
| MACROPS | Fikes et al., **1972** — STRIPS macro-operators, "the first mechanism for hierarchical planning" | 12_planning_real_world.md, PDF 485 (sách 456) |
| LAWALY | Siklossy and Dreussi, **1973** — used hierarchy | 12_planning_real_world.md, PDF 485 (sách 456) |
| ABSTRIPS | Sacerdoti, **1974** — abstraction hierarchy | 12_planning_real_world.md, PDF 485 (sách 456) |
| Austin Tate's PhD thesis | year printed as "197%" in the extract — **unresolved** ⚠ | 12_planning_real_world.md, PDF 485 (sách 456) |
| Sacerdoti | **1977** — developed the basic ideas of HTN planning in modern form | 12_planning_real_world.md, PDF 485 (sách 456) |
| Yang | **1990** — properties of actions that make HTN planning efficient | 12_planning_real_world.md, PDF 485 (sách 456) |
| Erol, Hendler, Nau | **1994, 1996** — complete hierarchical decomposition planner plus complexity results for pure HTN | 12_planning_real_world.md, PDF 485 (sách 456) |
| Hybrid HTN-in-POP proponents | Ambros-Ingerson and Steel, **1988**; Young et al., **1994**; Barrett and Weld, **1994**; Kambhampati et al., **1998** | 12_planning_real_world.md, PDF 485 (sách 456) |
| SOAR | Laird et al., **1986** — explanation-based learning used to generalize plans | 12_planning_real_world.md, PDF 485 (sách 456) |
| PRODIGY | Carbonell et al., **1989** — same | 12_planning_real_world.md, PDF 485 (sách 456) |
| Case-based planning | Carbonell, **1983**; Alterman, **1988**; Hammond, **1989**; analysed as refinement planning by Kambhampati, **1994** | 12_planning_real_world.md, PDF 485 (sách 456) |
| Shakey | Fikes et al., **1972** — early robotics project that recognized unpredictability and partial observability | 12_planning_real_world.md, PDF 485 (sách 456) |
| FREDDY | Michie, **1974** — same | 12_planning_real_world.md, PDF 485 (sách 456) |
| "Planning and Acting" | McDermott, **1978a** — influential article that raised the profile of the problem | 12_planning_real_world.md, PDF 485 (sách 456) |
| NOAH / "keys and boxes" | Sacerdoti — used coercion in its solution to the keys-and-boxes planning challenge | 12_planning_real_world.md, PDF 485 (sách 456) |
| Mason | **1993** — argued sensing can and should be dispensed with in robotic planning; sensorless tilting plan to move a tool to a fixed position (see Figure 25.17) | 12_planning_real_world.md, PDF 485 (sách 456) |
| "conformant planning" (term) | coined by Goldman and Boddy, **1996** | 12_planning_real_world.md, PDF 486 (sách 457) |
| CGP (Conformant Graphplan) | Smith and Weld, **1998** — first moderately efficient conformant planner | 12_planning_real_world.md, PDF 486 (sách 457) |
| SATplan-based conformant planners | Ferraris and Giunchiglia, **2000**; Rintanen, **1999** (independently) | 12_planning_real_world.md, PDF 486 (sách 457) |
| Belief-state conformant planner | Bonet and Geffner, **2000** — heuristic search in belief-state space, drawing on 1960s POMDP ideas | 12_planning_real_world.md, PDF 486 (sách 457) |
| HSCP | Bertoli et al., **2001a** — uses BDDs to represent belief states; up to **five orders of magnitude** faster than CGP | 12_planning_real_world.md, PDF 486 (sách 457) |
| WARPLAN-C | Warren, **1976** — one of the earliest planners to use conditional actions | 12_planning_real_world.md, PDF 486 (sách 457) |
| Issues in conditional planning | Olawski and Gini, **1990** | 12_planning_real_world.md, PDF 486 (sách 457) |
| Efficient search for cyclic AND-OR graphs | Jimenez and Torras, **2000**; Hansen and Zilberstein, **2001** | 12_planning_real_world.md, PDF 486 (sách 457) |
| BDD-based conditional plans with loops | Bertoli et al., **2001b** | 12_planning_real_world.md, PDF 486 (sách 457) |
| C-BURIDAN | Draper et al., **1994** — conditional planning for actions with probabilistic outcomes | 12_planning_real_world.md, PDF 486 (sách 457) |
| Program synthesis cross-fertilization | Linden, **1991** | 12_planning_real_world.md, PDF 486 (sách 457) |
| Stochastic SATPLAN | Majercik and Littman, **1999** | 12_planning_real_world.md, PDF 486 (sách 457) |
| Planning with quantified Boolean logic | Rintanen, **1999** | 12_planning_real_world.md, PDF 486 (sách 457) |
| Partial-order planners extended for uncertainty | UWL (Etzioni et al., **1992**), CNLP (Peot and Smith, **1992**), CASSANDRA (Pryor and Collins, **1996**) | 12_planning_real_world.md, PDF 486 (sách 457) |
| SGP (Sensory Graphplan) | Weld et al., **1998**; a full probabilistic GRAPHPLAN had **not** been developed at the time of writing | 12_planning_real_world.md, PDF 486 (sách 457) |
| PLANEX | Fikes et al., **1972** — earliest major treatment of execution monitoring; worked with STRIPS to control Shakey; used triangle tables | 12_planning_real_world.md, PDF 486 (sách 457) |
| NASL | McDermott, **1978a** — treated a planning problem as a specification for a complex action; unified execution and planning; used theorem proving | 12_planning_real_world.md, PDF 486 (sách 457) |
| IPEM | Ambros-Ingerson and Steel, **1988** — first to integrate partial-order planning and execution into a continuous planning agent | 12_planning_real_world.md, PDF 487 (sách 458) |
| Components of `CONTINUOUS-POP-AGENT` | ideas from IPEM, the PUCCINI planner (Golden, **1998**), and CYPRESS (Wilkins et al., **1995**) | 12_planning_real_world.md, PDF 487 (sách 458) |
| Argument that POP could never run fast enough | Agre and Chapman, **1987** | 12_planning_real_world.md, PDF 487 (sách 458) |
| Subsumption architecture | Brooks, **1986** — layered finite-state machines in legged and wheeled robots | 12_planning_real_world.md, PDF 487 (sách 458) |
| Pengi | Agre and Chapman, **1987** — played a fully observable video game using Boolean circuits | 12_planning_real_world.md, PDF 487 (sách 458) |
| Universal plans | Schoppers, **1987** — turned out to be a rediscovery of the idea of policies from MDPs; Ginsberg, **1989** attacked the idea with intractability results; Schoppers, **1989** replied | 12_planning_real_world.md, PDF 487 (sách 458) |
| Hybrid hierarchy-based planners | PRS (Georgeff and Lansky, **1987**), RAP (Firby, **1996**) | 12_planning_real_world.md, PDF 487 (sách 458) |
| Formalization of multiagent planning | Konolige, **1982** (first-order logic); Pednault, **1986** (STRIPS-style description) | 12_planning_real_world.md, PDF 487 (sách 458) |
| Joint intention | Cohen and Levesque, **1990**; Cohen et al., **1990** — from work on communicative acts | 12_planning_real_world.md, PDF 487 (sách 458) |
| Multibody partial-order planning | Boutilier and Brafman, **2001** | 12_planning_real_world.md, PDF 487 (sách 458) |
| Negotiation | Durfee and Lesser, **1989** — sharing tasks among agents by negotiation | 12_planning_real_world.md, PDF 487 (sách 458) |
| Diplomacy system | Kraus et al., **1991** — negotiation, coalition formation and dissolution, dishonesty | 12_planning_real_world.md, PDF 487 (sách 458) |
| Robotic soccer teammates | Stone, **2000** — cooperation in a competitive, dynamic, partially observable environment | 12_planning_real_world.md, PDF 487 (sách 458) |
| Multiagent systems overview | Weiss, **1999** (book-length) | 12_planning_real_world.md, PDF 487 (sách 458) |
| Boid model | Reynolds, **1987**; won an Academy Award for its application to flocks of bats and swarms of penguins in *Batman Returns* | 12_planning_real_world.md, PDF 487 (sách 458) |

## D. Chapter 13 — probability numbers and examples

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Degree of belief that a toothache patient has a cavity (illustrative) | **0.8** | 13_uncertainty.md, PDF 493 (sách 464) |
| Toothache/cavity/catch joint cell (`cavity`, `toothache`, `catch`) | **0.108** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`cavity`, `toothache`, `¬catch`) | **0.012** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`cavity`, `¬toothache`, `catch`) | **0.072** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`cavity`, `¬toothache`, `¬catch`) | **0.008** ⚠ | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`¬cavity`, `toothache`, `catch`) | **0.016** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`¬cavity`, `toothache`, `¬catch`) | **0.064** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`¬cavity`, `¬toothache`, `catch`) | **0.144** | 13_uncertainty.md, PDF 504 (sách 475) |
| Joint cell (`¬cavity`, `¬toothache`, `¬catch`) | **0.576** | 13_uncertainty.md, PDF 504 (sách 475) |
| $P(\text{cavity} \vee \text{toothache})$ | **0.28** (sum of six cells) | 13_uncertainty.md, PDF 504 (sách 475) |
| $P(\text{cavity})$ | **0.2** | 13_uncertainty.md, PDF 504 (sách 475) |
| $P(\text{cavity} \mid \text{toothache})$ | **0.6** (0.12/0.2) | 13_uncertainty.md, PDF 505 (sách 476) |
| $P(\neg\text{cavity} \mid \text{toothache})$ | **0.4** (0.08/0.2) | 13_uncertainty.md, PDF 505 (sách 476) |
| $P(\text{Weather})$ example vector | ⟨**0.7**, **0.2**, **0.08**, **0.02**⟩ | 13_uncertainty.md, PDF 498 (sách 469) |
| Number of entries in the `Toothache, Catch, Cavity` full joint | **8** ($2^3$) | 13_uncertainty.md, PDF 504 (sách 475) |
| Number of entries in `Cavity, Toothache, Weather` full joint | **16** ($2 \times 2 \times 4$) | 13_uncertainty.md, PDF 498 (sách 469) |
| Number of entries once `Weather` is added to the dental table | **32** (four editions of the 8-entry table) | 13_uncertainty.md, PDF 506 (sách 477) |
| Berkeley maximum-temperature example | uniform on **[18, 26]** °C | 13_uncertainty.md, PDF 499 (sách 470) |
| Density value at 20.5 °C | **0.125/°C** | 13_uncertainty.md, PDF 499 (sách 470) |
| Probability of drawing the ace of spades, before/after looking | **1/52** → **0 or 1** | 13_uncertainty.md, PDF 493 (sách 464) |
| de Finetti example beliefs | $P(a) = $ **0.4**, $P(b) = $ **0.3**, $P(a \vee b) = $ **0.8** | 13_uncertainty.md, PDF 503 (sách 474) |
| de Finetti example bets | **4 to 6** on $a$, **3 to 7** on $b$, **2 to 8** on $\neg(a \vee b)$ | 13_uncertainty.md, PDF 503 (sách 474) |
| de Finetti example outcome for Agent 1 | **−1** in every one of the four outcomes | 13_uncertainty.md, PDF 503 (sách 474) |
| Meningitis → stiff neck likelihood $P(s \mid m)$ | **0.5** | 13_uncertainty.md, PDF 509 (sách 480) |
| Prior probability of meningitis $P(m)$ | **1/50,000** ⚠ | 13_uncertainty.md, PDF 509 (sách 480) |
| Prior probability of a stiff neck $P(s)$ | **1/20** ⚠ | 13_uncertainty.md, PDF 509 (sách 480) |
| Posterior $P(m \mid s)$ | **1/5000** = **0.0002** | 13_uncertainty.md, PDF 509 (sách 480) |
| Prior probability of a cavity (prior example) | **0.1** | 13_uncertainty.md, PDF 497 (sách 468) |
| $P(\text{Cavity} \mid \text{toothache} \wedge \text{catch})$ | α⟨0.108, 0.016⟩ ≈ ⟨**0.871**, **0.129**⟩ | 13_uncertainty.md, PDF 510 (sách 481) |
| Independent numbers in the 3-variable dental table | **7** ($2^3 - 1$) | 13_uncertainty.md, PDF 511 (sách 482) |
| Independent numbers after conditional-independence factorisation | **5** ($2 \times (2^1 - 1) + (2^1 - 1)$) | 13_uncertainty.md, PDF 511 (sách 482) |
| Representation growth with conditional independence | **O(n)** instead of **O(2ⁿ)** | 13_uncertainty.md, PDF 511 (sách 482) |
| Wumpus pit prior per square | **0.2**, independent across squares | 13_uncertainty.md, PDF 512 (sách 483) |
| Wumpus prior of a configuration with `n` pits (16 squares) | **0.2ⁿ × 0.8^{16−n}** | 13_uncertainty.md, PDF 513 (sách 484) |
| Unknown squares when querying `[1,3]` | **12** ⇒ **2¹² = 4096** terms | 13_uncertainty.md, PDF 513 (sách 484) |
| Size of `Fringe` for that query | **2** squares (`[2,2]`, `[3,1]`) | 13_uncertainty.md, PDF 513 (sách 484) |
| Size of `Other` for that query | **10** squares | 13_uncertainty.md, PDF 513 (sách 484) |
| Number of terms after using conditional independence | **4** | 13_uncertainty.md, PDF 514 (sách 485) |
| Models consistent with the breeze evidence | **3** with $P_{1,3} = $ true (two or three pits), **2** with $P_{1,3} = $ false (one or two pits) | 13_uncertainty.md, Figure 13.7 caption, PDF 514 (sách 485) |
| Prior terms used in the wumpus computation | **0.2(0.04+0.16+0.16)** and **0.8(0.04+0.16)** | 13_uncertainty.md, PDF 514 (sách 485) |
| $P(P_{1,3} \mid \text{known}, b)$ | ⟨**0.31**, **0.69**⟩ | 13_uncertainty.md, PDF 514 (sách 485) |
| $P(P_{2,2} \mid \text{known}, b)$ | approximately **0.86** | 13_uncertainty.md, PDF 514 (sách 485) |
| Complexity of `ENUMERATE-JOINT-ASK` | input table **O(2ⁿ)**, time **O(2ⁿ)** | 13_uncertainty.md, PDF 506 (sách 477) |
| Number of belief states representable by knowledge propositions | **3ⁿ** (vs **2^(2ⁿ)** true belief states) | 12_planning_real_world.md, PDF 468 (sách 439) — cross-chapter, listed here for reference |

## E. Chapter 13 — historical dates and proper names

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Games of chance date back to | at least around **300 B.C.** | 13_uncertainty.md, PDF 516 (sách 487) |
| Mahaviracarya's work on odds (India) | roughly the **ninth century A.D.** | 13_uncertainty.md, PDF 516 (sách 487) |
| First European attempts | Italian Renaissance, beginning around **1500 A.D.** | 13_uncertainty.md, PDF 516 (sách 487) |
| Girolamo Cardano's systematic analyses | around **1565**, unpublished until **1663** | 13_uncertainty.md, PDF 516 (sách 487) |
| Pascal–Fermat correspondence | **1654** — established probability as a mathematical discipline | 13_uncertainty.md, PDF 516 (sách 487) |
| First published probability textbook | *De Ratiociniis in Ludo Aleae*, Huygens, **1657** | 13_uncertainty.md, PDF 516 (sách 487) |
| Conditional probability introduced by | Pascal; covered in Huygens's textbook | 13_uncertainty.md, PDF 516 (sách 487) |
| Rev. Thomas Bayes | **1702–1761**; his rule published posthumously (**1763**) | 13_uncertainty.md, PDF 516 (sách 487) |
| Kolmogorov's axiomatic presentation | **1950** (first published in German in **1933**) | 13_uncertainty.md, PDF 516 (sách 487) |
| Rényi | **1970** — axiomatisation taking conditional probability as primitive | 13_uncertainty.md, PDF 516 (sách 487) |
| James Bernoulli | **1654–1705** — first drew the objective/subjective distinction clearly | 13_uncertainty.md, PDF 516 (sách 487) |
| Laplace | **1749–1827** — brought the "classical" notion of probability to prominence | 13_uncertainty.md, PDF 516 (sách 487) |
| Principle of indifference (Keynes) | **1921** | 13_uncertainty.md, PDF 516 (sách 487) |
| Laplace's principle of indifference | **1816** | 13_uncertainty.md, PDF 502 (sách 473) |
| Relative-frequency advocates | Kolmogorov (**1963**), R. A. Fisher (**1922**), Richard von Mises (**1928**) | 13_uncertainty.md, PDF 516 (sách 487) |
| Popper's propensity interpretation | **1959** (first published in German in **1934**) | 13_uncertainty.md, PDF 516 (sách 487) |
| Degree-of-belief interpreters | Frank Ramsey (**1931**), Bruno de Finetti (**1937**), R. T. Cox (**1946**), Leonard Savage (**1954**), Richard Jeffrey (**1983**) | 13_uncertainty.md, PDF 516 (sách 487) |
| Carnap's inductive logic | **1948, 1950** | 13_uncertainty.md, PDF 517 (sách 488) |
| Putnam's limitative result on inductive logic | **1963** | 13_uncertainty.md, PDF 517 (sách 488) |
| "Most specific reference class" proposal | Reichenbach, **1949** | 13_uncertainty.md, PDF 517 (sách 488) |
| More sophisticated reference-class policies | Henry Kyburg, **1977, 1983** | 13_uncertainty.md, PDF 517 (sách 488) |
| Carnap's methods extended to first-order theories | Bacchus, Grove, Halpern, Koller, **1992** | 13_uncertainty.md, PDF 517 (sách 488) |
| Bayesian AI in medical diagnosis since | the **1960s** | 13_uncertainty.md, PDF 517 (sách 488) |
| Information-value theory for selecting tests | Gorry, **1968**; Gorry et al., **1973** (Section 16.6) | 13_uncertainty.md, PDF 517 (sách 488) |
| System that outperformed human experts on acute abdominal illnesses | de Dombal et al., **1974** | 13_uncertainty.md, PDF 517 (sách 488) |
| Unrepresentative-data problem in early Bayesian systems | de Dombal et al., **1981** | 13_uncertainty.md, PDF 517 (sách 488) |
| Period when probabilistic methods fell out of favour in AI | from the **1970s** to the **mid-1980s** | 13_uncertainty.md, PDF 517 (sách 488) |
| Naive Bayes in pattern recognition literature since | the **1950s** (Duda and Hart, **1973**) | 13_uncertainty.md, PDF 517 (sách 488) |
| Naive Bayes in text retrieval, first use | Maron, **1961** | 13_uncertainty.md, PDF 517 (sách 488) |
| Probabilistic foundations of that technique | Robertson and Sparck Jones, **1976** | 13_uncertainty.md, PDF 517 (sách 488) |
| Explanation of naive Bayes' surprising success | Domingos and Pazzani, **1997** | 13_uncertainty.md, PDF 517 (sách 488) |
| Probability textbooks cited | Chung (**1979**), Ross (**1988**), DeGroot (**1989**, and a more advanced **1970**), Hamming (**1991**), Hacking (**1975**), Hald (**1990**), Bernstein (**1996**) | 13_uncertainty.md, PDF 517 (sách 488) |
| Stats not taken from this source (worked exercises) | Exercise 13.5 poker hands, 13.8 disease 1 in 10,000, 13.11 fake coin, 13.15 Athens taxi 75%/9-of-10, 13.16 three prisoners | 13_uncertainty.md, PDF 518–520 (sách 489–491) |

## F. Cross-checks, OCR corrections and unresolved items

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| ⚠ E1→C1 duration | Figure 12.1 body says **30**; its caption says "60" | 12_planning_real_world.md, PDF 447 (sách 418) |
| Why 30 is correct | C1 = 30 + 30 + 10 = 70, and 85 − 70 = **15** = the slack the text reports; the critical path is C2 = 60 + 15 + 10 = **85** | arithmetic over PDF 447–448 (sách 418–419) |
| ⚠ Austin Tate's PhD thesis year | printed "197%" — **unresolved**, not guessed | 12_planning_real_world.md, PDF 485 (sách 456) |
| ⚠ `¬toothache ∧ ¬catch ∧ cavity` cell | text layer "0.0108" = OCR merge of `¬catch` + **0.008**; the cavity row must sum to 0.2 (0.108+0.012+0.072+0.008) | 13_uncertainty.md, PDF 504, 505 (sách 475, 476) |
| ⚠ Meningitis priors | text layer "1150,000" and "1120" = **1/50,000** and **1/20**; the arithmetic must yield the stated **1/5000** | 13_uncertainty.md, PDF 509 (sách 480) |
| ⚠ de Finetti table, column $a \wedge b$ | the four printed outcome rows are −6/−7/+2 ⇒ sum **−11**; the other three columns each sum to **−1** (the value the book's argument needs) | 13_uncertainty.md, PDF 503 (sách 474) |
| ⚠ Taylor expansions for `sin`/`tan` | only fragments survive: denominators **6, 120, 5040** (sine) and pieces "2…", "17…", "7" (tangent); coefficients/exponents **not recoverable** — not reconstructed | 12_planning_real_world.md, PDF 458 (sách 429) |
| ⚠ `Move(x, y)` action schema (blocks world) | text layer gives `Clear(z) ∧ Clear(y) ∧ On(x, x)` and `On(z, y) ∧ ¬Ciear(z) ∧ ¬On(x, z) ∧ ¬Clear(y)`; only the prose ("moves block `x` onto block `y`, provided that both are clear") is reliable | 12_planning_real_world.md, PDF 474 (sách 445) |
| ⚠ Page with no text layer, Chapter 12 | **PDF 462** (book 433) — contains the opening of §12.4 and **Equation (12.1)** | 12_planning_real_world.md, PDF 462 (sách 433) |
| Number of ch.12 exercises | **12.1–12.21** (21 exercises) | 12_planning_real_world.md, PDF 488–490 (sách 459–461) |
| Number of ch.13 exercises | **13.1–13.19** (19 exercises) | 13_uncertainty.md, PDF 518–520 (sách 489–491) |
| Summary bullet count, Chapter 12 | **9** readable bullets | 12_planning_real_world.md, PDF 483–484 (sách 454–455) |
| Summary bullet count, Chapter 13 | **11** bullets | 13_uncertainty.md, PDF 515–516 (sách 486–487) |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **Two durations are load-bearing.** The 85-minute makespan, the 15-minute slack, and the 115/130-minute resource numbers all depend on E1→C1 being **30** minutes. If you quote the caption's "60", every derived number becomes internally inconsistent. Recompute before trusting any secondary source.
- **The 115-minute figure is an optimum; the 130-minute figure is a heuristic result.** Do not present 130 as "the" answer for the problem.
- **One historical year is unrecoverable** (Tate's PhD thesis). It is left as a printed defect rather than filled in from memory.
- **Bibliographic years in section C are publication years as printed in the chapter's notes**, not necessarily the year of the underlying idea (e.g. Kolmogorov's axioms are cited as 1933/1950 in Chapter 13).
- **Chapter 13's historical section is dense and the OCR splits proper names** ("Rknyi" = Rényi, "Gerrnail" = German, "Leibnnz" = Leibniz, "co~lstitute" = constitute). Names above are normalised; the raw forms are in the chapter extract.
- **Exercise numbers, not values, are the reliable part of section E's last row.** The worked statistics inside Exercises 13.5/13.8/13.11/13.15/13.16 were deliberately **not** imported into the KB because they are posed as problems, not stated as facts.
- **The `3ⁿ` vs `2^(2ⁿ)` row in section D comes from Chapter 12**, not Chapter 13; it is listed there because it is the belief-state counting result a probability reader needs, and it is cross-referenced to avoid double-counting when the three contrib files are merged.

## Nguồn gốc (Provenance)

- Chapter 12: `knowledge_base/raw/book/chapters/12_planning_real_world.md`, PDF 446–490 (book p.417–461).
- Chapter 13: `knowledge_base/raw/book/chapters/13_uncertainty.md`, PDF 491–520 (book p.462–491).
- Arithmetic cross-checks in section F were performed by the compiler against the printed figures (85 = 60+15+10; 85−70 = 15; 0.108+0.012+0.072+0.008 = 0.2; 0.5×20/50000 = 1/5000; 0.072/(0.072+0.16) = 0.310).
- Section boundaries were verified against the running heads (e.g. "Section 12.4. Conditional Planning 435" on PDF 464; "Section 13.6. Bayes' Rule and Its Use 479" on PDF 508).

## Chủ đề liên quan (Related)

- [12_planning_real_world.md](../topics/12_planning_real_world.md)
- [13_uncertainty.md](../topics/13_uncertainty.md)
- [glossary_g6.md](./glossary_g6.md)
- [coverage_g6.md](./coverage_g6.md)
