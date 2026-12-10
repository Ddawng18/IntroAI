---
source: AIMA 2nd edition, Chapter 3 "Solving Problems by Searching", PDF pages 88-122 (book pages 59-93)
topics: [problem-solving agent, goal formulation, problem formulation, well-defined problem, state space, successor function, path cost, abstraction, toy problems, real-world problems, tree search, graph search, fringe, queue, search strategy, completeness, optimality, time complexity, space complexity, branching factor, breadth-first search, uniform-cost search, depth-first search, depth-limited search, iterative deepening search, bidirectional search, repeated states, closed list, belief state, sensorless problem, contingency problem]
last_processed: 2026-12-09
---

# Chương 3 — Solving Problems by Searching (Giải bài toán bằng tìm kiếm)

## Bản đồ tiết mục (Section map)

The numbers follow the section numbers printed in the book at the top level (3.1, 3.2, …); headings that the book prints without a number are labelled 3.1.x, 3.4.x and so on so that every heading can be traced. The "PDF page" column is the **PDF page number** as marked by `## [trang N]` in the raw file (book page = PDF page − 29).

| Section / heading as printed in the book | One-line summary | PDF page | Book page |
|---|---|---|---|
| 3 Solving Problems by Searching (chapter opening) | A goal-based agent finds a sequence of actions that achieves its goal; the "formulate, search, execute" design | 88 | 59 |
| 3.1 Problem-Solving Agents | Defines the problem-solving agent; why goal formulation must precede problem formulation | 88 | 59 |
| 3.1.1 Well-defined problems and solutions | The four components: initial state, successor function, goal test, path cost | 91 | 62 |
| 3.1.2 Formulating problems | Abstracting states and actions; validity and usefulness of an abstraction | 91 | 62 |
| 3.2 Example Problems | Toy problems versus real-world problems; the standard examples | 93 | 64 |
| 3.2.1 Toy problems | Vacuum world, 8-puzzle, 8-queens (two formulations), sliding-block puzzles | 93 | 64 |
| 3.2.2 Real-world problems | Route finding, touring/TSP, VLSI layout, robot navigation, assembly sequencing, Internet searching | 96 | 67 |
| 3.3 Searching for Solutions | Search tree, node, expand, fringe, queue; TREE-SEARCH; the four evaluation criteria | 98 | 69 |
| 3.3.1 Measuring problem-solving performance | Completeness, optimality, time complexity, space complexity; `b`, `d`, `m`; search cost vs total cost | 100 | 71 |
| 3.4 Uninformed Search Strategies | The five uninformed (blind) strategies | 102 | 73 |
| 3.4.1 Breadth-first search | Expands level by level; FIFO queue | 102 | 73 |
| 3.4.2 Uniform-cost search | Expands the node with lowest `g(n)`; BFS generalised to arbitrary step costs | 104 | 75 |
| 3.4.3 Depth-first search | Expands the deepest node; LIFO queue/stack; backtracking variant | 104 | 75 |
| 3.4.4 Depth-limited search | DFS with a depth limit `ℓ`; two failure values (failure / cutoff) | 106 | 77 |
| 3.4.5 Iterative deepening depth-first search | Increases the limit 0, 1, 2, … until a goal is found | 107 | 78 |
| 3.4.6 Bidirectional search | Two simultaneous searches, forward from the start and backward from the goal | 108 | 79 |
| 3.4.7 Comparing uninformed search strategies | Six strategies against four criteria (Figure 3.17) | 110 | 81 |
| 3.5 Avoiding Repeated States | Why the search tree is infinite; closed list; GRAPH-SEARCH | 110 | 81 |
| 3.6 Searching with Partial Information | Three problem types: sensorless, contingency, exploration; belief state | 112 | 83 |
| 3.6.1 Sensorless problems | Search in belief-state space; coercion; `2^S` belief states | 113 | 84 |
| 3.6.2 Contingency problems | Tree-shaped plans, conditional actions; interleaving search and execution | 115 | 86 |
| 3.7 Summary | The chapter's summary points | 116 | 87 |
| Bibliographical and Historical Notes | History of the 8-puzzle, 8-queens, TSP, BFS, Dijkstra, IDS, bidirectional search | 117 | 88 |
| Exercises 3.1–3.19 | Exercises, including missionaries and cannibals, iterative lengthening, negative costs | 118 | 89 |

## Tóm tắt (Summary)

Chapter 3 describes the **problem-solving agent**, a kind of goal-based agent that decides what to do by finding sequences of actions that lead to desirable states. The agent design is the loop "formulate, search, execute": formulate a goal, formulate a problem, call a search procedure, then execute the first action of the solution and start over (nguồn: 03_solving_problems_by_searching.md, trang 89–90).

A problem is defined formally by four components: the **initial state**, a description of the available actions via a **successor function**, a **goal test**, and a **path cost**; together these implicitly define the **state space** (trang 91). A solution is a path from the initial state to a goal state, and an **optimal solution** is one with the lowest path cost. The chapter gives toy problems (vacuum world, 8-puzzle, 8-queens) and real-world problems (route finding, TSP, VLSI layout, robot navigation, assembly sequencing, Internet searching) (trang 93–97).

The core of the chapter is the family of **uninformed** (blind) **search strategies**, which use no information beyond the problem definition: `BREADTH-FIRST-SEARCH`, `UNIFORM-COST-SEARCH`, `DEPTH-FIRST-SEARCH`, `DEPTH-LIMITED-SEARCH`, `ITERATIVE-DEEPENING-SEARCH` and `BIDIRECTIONAL SEARCH`, all evaluated on completeness, optimality, time complexity and space complexity (trang 100–102, 110). The chapter closes with two important extensions: `GRAPH-SEARCH`, which eliminates repeated states (trang 110–112), and search in **belief-state** space when the environment is only partially observable (trang 112–116).

## Nội dung chi tiết (Detailed content)

### 3.1 Problem-Solving Agents (trang PDF 88–93)

An agent on a touring holiday in Arad, Romania, has a performance measure with many factors: improving its suntan, improving its Romanian, taking in the sights, enjoying the nightlife, avoiding hangovers, and so on. The decision problem is complex. Now suppose the agent has a nonrefundable ticket to fly out of Bucharest the following day; then it makes sense to adopt the goal of getting to Bucharest. Courses of action that do not reach Bucharest on time can be rejected without further consideration, and the decision problem is greatly simplified. Goals help organise behaviour by limiting the objectives the agent is trying to achieve. **Goal formulation**, based on the current situation and the agent's performance measure, is the first step in problem solving (trang 89).

The book defines a **goal** as *a set of world states — exactly those states in which the goal is satisfied*. **Problem formulation** is the process of deciding what actions and states to consider, given a goal. If the agent tried to consider actions at the level of "move the left foot forward an inch" or "turn the steering wheel one degree left", it would probably never find its way out of the parking lot, because at that level of detail there is too much uncertainty in the world and there would be too many steps in a solution. So the agent considers actions at the level of driving from one major town to another, and the states correspond to being in a particular town (trang 89).

**SIMPLE-PROBLEM-SOLVING-AGENT** (Figure 3.1, trang 90) — condensed pseudocode exactly as in the book:

```
function SIMPLE-PROBLEM-SOLVING-AGENT(percept) returns an action
  inputs: percept, a percept
  static: seq, an action sequence, initially empty
          state, some description of the current world state
          goal, a goal, initially null
          problem, a problem formulation
  state ← UPDATE-STATE(state, percept)
  if seq is empty then do
      goal    ← FORMULATE-GOAL(state)
      problem ← FORMULATE-PROBLEM(state, goal)
      seq     ← SEARCH(problem)
  action ← FIRST(seq)
  seq    ← REST(seq)
  return action
```

The book's caption to Figure 3.1 notes that while executing the sequence the agent **ignores its percepts**: it assumes the solution it has found will always work. The design therefore assumes the environment is **static** (formulating and solving the problem ignores changes in the environment), the **initial state is known** (easiest if the environment is observable), the environment can be viewed as **discrete** (so "alternative courses of action" can be enumerated), and — most importantly — the environment is **deterministic**. Solutions are single sequences of actions executed without paying attention to percepts; control theorists call this an **open-loop** system because ignoring the percepts breaks the loop between agent and environment (trang 90).

#### 3.1.1 Well-defined problems and solutions (trang 91)

A problem is defined formally by four components (trang 91):

1. **Initial state** — for the Romania agent, `In(Arad)`.
2. A description of the possible actions, most commonly a **successor function** `SUCCESSOR-FN(x)` that returns a set of `(action, successor)` ordered pairs. From `In(Arad)` it returns `{(Go(Sibiu), In(Sibiu)), (Go(Timisoara), In(Timisoara)), (Go(Zerind), In(Zerind))}`. (An alternative formulation uses a set of **operators** that can be applied to a state to generate successors.)
3. The **goal test**, which determines whether a given state is a goal state. In Romania the goal is the singleton set `{In(Bucharest)}`; in chess the goal is specified by an abstract property — a state called "checkmate", where the opponent's king is under attack and cannot escape.
4. A **path cost function** assigning a numeric cost to each path, reflecting the agent's own performance measure — for the Romania agent the cost of a path might be its length in kilometres. The chapter assumes the cost of a path is the sum of the costs of the individual actions; the **step cost** of taking action `a` from `x` to `y` is denoted `c(x, a, y)`, and step costs are assumed **nonnegative**.

The initial state and successor function implicitly define the **state space** — the set of all states reachable from the initial state. The state space forms a graph in which the nodes are states and the arcs are actions (the map of Romania can be read as a state-space graph if each road stands for two driving actions, one in each direction). A **path** is a sequence of states connected by a sequence of actions. A **solution** is a path from the initial state to a goal state; an **optimal solution** has the lowest path cost among all solutions (trang 91).

#### 3.1.2 Formulating problems (trang 91–93)

**Abstraction** is the process of removing detail from a representation. The book compares the simple state description `In(Arad)` with an actual cross-country trip, whose state includes travelling companions, what is on the radio, the scenery, law enforcement officers nearby, distance to the next rest stop, road condition, weather and so on; all of these are omitted because they are irrelevant to the problem of finding a route to Bucharest. Actions must be abstracted too: a driving action also takes time, consumes fuel, generates pollution and changes the agent, but only the change in location is modelled; many actions (turning on the radio, looking out of the window, slowing down for law enforcement officers) are omitted altogether, and actions are never specified at the level of "turn steering wheel to the left by three degrees" (trang 92).

The abstraction is **valid** if any abstract solution can be expanded into a solution in the more detailed world; a sufficient condition is that for every detailed state that is "in Arad" there is a detailed path to some state that is "in Sibiu", and so on. The abstraction is **useful** if carrying out each of the actions in the solution is easier than the original problem — in this case easy enough to be carried out without further search or planning by an average driving agent. "The choice of a good abstraction thus involves removing as much detail as possible while retaining validity and ensuring that the abstract actions are easy to carry out" (trang 92–93).

### 3.2 Example Problems (trang 93–97)

A **toy problem** is intended to illustrate or exercise various problem-solving methods; it can be given a concise, exact description, so different researchers can easily compare algorithm performance. A **real-world problem** is one whose solutions people actually care about; such problems tend not to have a single agreed-upon description (trang 93).

#### 3.2.1 Toy problems (trang 93–96)

**Vacuum world** (Figure 3.3, trang 94): the agent is in one of two locations, each of which might or might not contain dirt, so there are `2 × 2^2 = 8` possible world states. Any state can be designated as the initial state. The successor function generates the legal states resulting from the three actions (Left, Right and Suck). The goal test checks whether all the squares are clean. Each step costs 1, so path cost is the number of steps in the path. Compared with the real world this toy problem has discrete locations, discrete dirt, reliable cleaning, and it never gets messed up once cleaned. One important thing to note is that the state is determined by both the agent location and the dirt locations; a larger environment with `n` locations has `n · 2^n` states.

**8-puzzle** (Figure 3.4, trang 94): a `3 × 3` board with eight numbered tiles and a blank space; a tile adjacent to the blank can slide into it; the object is to reach a specified goal state. States specify the location of each of the eight tiles and the blank in one of the nine squares; any state can be the initial state, and any given goal can be reached from exactly half of the possible initial states (Exercise 3.4). The successor function generates the legal states from the four actions (blank moves Left, Right, Up or Down); the goal test checks whether the state matches the goal configuration; each step costs 1. The abstraction keeps the beginning and final states of each move, ignoring intermediate locations where the block is sliding, and ignores actions such as shaking the board when pieces get stuck or extracting pieces with a knife (trang 94–95).

**SLIDING-BLOCK PUZZLES** — the 8-puzzle belongs to this family, often used as test problems for new search algorithms. The general class is known to be **NP-complete**, so one does not expect methods significantly better in the worst case than the search algorithms in this chapter and the next. The 8-puzzle has `9!/2 = 181,440` reachable states and is easily solved; the 15-puzzle (on a `4 × 4` board) has around 1.3 trillion states and random instances can be solved optimally in a few milliseconds by the best search algorithms; the 24-puzzle (on a `5 × 5` board) has around `10^25` states and random instances are still quite difficult to solve optimally (trang 95).

**8-QUEENS PROBLEM** (Figure 3.5, trang 95): place eight queens on a chessboard so that no queen attacks any other (a queen attacks any piece in the same row, column or diagonal). There are two main kinds of formulation: an **incremental formulation**, whose operators augment the state description starting from an empty state (each action adds a queen), and a **complete-state formulation**, which starts with all 8 queens on the board and moves them around. In either case path cost is of no interest because only the final state counts (trang 95).

- The first incremental formulation one might try has states = any arrangement of 0 to 8 queens, initial state = no queens, successor = add a queen to any empty square, goal test = 8 queens on the board with none attacked. It leaves `64 · 63 · … · 57 ≈ 1.8 × 10^14` possible sequences to investigate (trang 96).
- A better formulation prohibits placing a queen in any square already attacked: states are arrangements of `n` queens (`0 ≤ n ≤ 8`), one per column in the leftmost `n` columns, with no queen attacking another; the successor adds a queen to any square in the leftmost empty column such that it is not attacked. This reduces the state space from `3 × 10^14` to just **2,057**, and solutions are easy to find. For 100 queens the initial formulation has roughly `10^400` states whereas the improved formulation has far fewer (Exercise 3.5) — still too big for the algorithms of this chapter; Chapter 4 describes the complete-state formulation and Chapter 5 gives an algorithm that makes even the million-queens problem easy (trang 96).

#### 3.2.2 Real-world problems (trang 96–97)

**Route finding**: route-finding algorithms are used for routing in computer networks, military operations planning and airline travel planning systems. In a simplified airline example, a state is represented by a location (e.g., an airport) and the current time; the initial state is specified by the problem; the successor function returns states resulting from taking any scheduled flight (perhaps further specified by seat class and location) leaving later than the current time plus the within-airport transit time; the goal test asks whether we are at the destination by some prespecified time; and path cost depends on monetary cost, waiting time, flight time, customs and immigration procedures, seat quality, time of day, type of airplane and frequent-flyer mileage awards. A really good system should include contingency plans such as backup reservations, to the extent justified by the cost and likelihood of failure (trang 96).

**TOURING PROBLEMS**: "Visit every city in Figure 3.2 at least once, starting and ending in Bucharest." Each state must include not just the current location but the set of cities visited, e.g. `In(Vaslui); visited {Bucharest, Urziceni, Vaslui}`, and the goal test checks that the agent is in Bucharest and all 20 cities have been visited. The **traveling salesperson problem (TSP)** is a touring problem in which each city must be visited exactly once and the aim is the shortest tour; it is known to be **NP-hard**, and TSP algorithms have also been used for planning movements of automatic circuit-board drills and stocking machines (trang 96–97).

**VLSI LAYOUT**: position millions of components and connections on a chip to minimise area, circuit delays and stray capacitances and maximise manufacturing yield. The layout problem comes after logical design and is usually split into **cell layout** (group primitive components into cells with fixed footprints and given connection requirements, placed without overlap and with room for wires) and **channel routing** (find a specific route for each wire through the gaps between cells). **ROBOT NAVIGATION** generalises route finding to a continuous space with (in principle) an infinite set of actions and states; for a circular robot on a flat surface the space is essentially two-dimensional, and with arms, legs or wheels it becomes many-dimensional; advanced techniques are needed just to make the search space finite (Chapter 25), and real robots must also deal with sensor and motor errors (trang 97).

**AUTOMATIC ASSEMBLY SEQUENCING** was first demonstrated by FREDDY (Michie, 1972); the aim is to find an order in which to assemble the parts, and a wrong order may make some later part impossible to add without undoing work already done. Checking a step for feasibility is a difficult geometrical search problem closely related to robot navigation, so generating legal successors is the expensive part; any practical algorithm must avoid exploring all but a tiny fraction of the state space. **PROTEIN DESIGN** is another important assembly problem: find a sequence of amino acids that will fold into a three-dimensional protein with the right properties to cure some disease. **INTERNET SEARCHING** is a good application for search techniques because the Internet is easy to conceptualise as a graph of nodes (pages) connected by links; details are deferred to Chapter 10 (trang 97).

### 3.3 Searching for Solutions (trang 98–101)

Search is done through the state space using an explicit **search tree** generated by the initial state and the successor function; in general there may be a search graph rather than a search tree when the same state can be reached from multiple paths (deferred to Section 3.5). The root of the search tree is a **search node** corresponding to `In(Arad)`. The first step is to test whether this is a goal state — important so that we can solve trick problems like "starting in Arad, get to Arad". Because it is not a goal state, the current state is **expanded** by applying the successor function, thereby **generating** a new set of states: `In(Sibiu)`, `In(Timisoara)` and `In(Zerind)`. This is the essence of search — following up one option now and putting the others aside for later. The choice of which state to expand is determined by the **search strategy** (trang 98).

A node is a data structure with five components (trang 98):

- `STATE`: the state in the state space to which the node corresponds;
- `PARENT-NODE`: the node in the search tree that generated this node;
- `ACTION`: the action applied to the parent to generate the node;
- `PATH-COST`: the cost, traditionally denoted `g(n)`, of the path from the initial state to the node as indicated by the parent pointers;
- `DEPTH`: the number of steps along the path from the initial state.

It is important to remember the distinction between nodes and states: a node is a bookkeeping data structure used to represent the search tree, whereas a state corresponds to a configuration of the world. Nodes are on particular paths defined by `PARENT-NODE` pointers whereas states are not, and two different nodes can contain the same world state if that state is generated via two different search paths (trang 99).

The collection of nodes that have been generated but not yet expanded is the **fringe**; each element of the fringe is a **leaf node**, that is, a node with no successors in the tree. The simplest representation of the fringe would be a set of nodes, with the strategy a function selecting the next node; but that could be computationally expensive because the strategy might have to look at every element. Therefore the collection of nodes is assumed to be implemented as a **queue**, with operations `MAKE-QUEUE`, `EMPTY?`, `FIRST`, `REMOVE-FIRST`, `INSERT` and `INSERT-ALL` (trang 100).

**TREE-SEARCH** (Figure 3.9, trang 101) — condensed pseudocode:

```
function TREE-SEARCH(problem, fringe) returns a solution, or failure
  fringe ← INSERT(MAKE-NODE(INITIAL-STATE[problem]), fringe)
  loop do
    if EMPTY?(fringe) then return failure
    node ← REMOVE-FIRST(fringe)
    if GOAL-TEST[problem] applied to STATE[node] succeeds
      then return SOLUTION(node)
    fringe ← INSERT-ALL(EXPAND(node, problem), fringe)

function EXPAND(node, problem) returns a set of nodes
  successors ← the empty set
  for each (action, result) in SUCCESSOR-FN[problem](STATE[node]) do
    s ← a new NODE
    STATE[s]       ← result
    PARENT-NODE[s] ← node
    ACTION[s]      ← action
    PATH-COST[s]   ← PATH-COST[node] + STEP-COST(STATE[node], action, result)
    DEPTH[s]       ← DEPTH[node] + 1
    add s to successors
  return successors
```

`SOLUTION` returns the sequence of actions obtained by following parent pointers back to the root. The book also gives an informal description of the same algorithm in Figure 3.7 (trang 99) and notes that the fringe argument must be an empty queue and that the type of the queue affects the order of the search (trang 99–101).

It is important to distinguish the state space from the search tree. For route finding there are only 20 states in the state space, one for each city, but there are an infinite number of paths in this state space, so the search tree has an infinite number of nodes: the paths Arad–Sibiu, Arad–Sibiu–Arad, Arad–Sibiu–Arad–Sibiu are the first three of an infinite sequence (trang 98).

#### 3.3.1 Measuring problem-solving performance (trang 100–102)

The output of a problem-solving algorithm is either failure or a solution (some algorithms might get stuck in an infinite loop and never return). Performance is evaluated in four ways (trang 100):

- **Completeness**: is the algorithm guaranteed to find a solution when there is one?
- **Optimality**: does the strategy find the optimal solution, as defined on page 62 (book)?
- **Time complexity**: how long does it take to find a solution?
- **Space complexity**: how much memory is needed to perform the search?

In AI, where the graph is represented implicitly by the initial state and successor function and is frequently infinite, complexity is expressed in terms of three quantities: `b`, the **branching factor** or maximum number of successors of any node; `d`, the depth of the shallowest goal node; and `m`, the maximum length of any path in the state space. Time is often measured in terms of the number of nodes generated during the search, and space in terms of the maximum number of nodes stored in memory (trang 101).

**Search cost** typically depends on time complexity but can also include a term for memory usage; **total cost** combines the search cost and the path cost of the solution found. For Arad → Bucharest the search cost is the amount of time taken by the search and the solution cost is the total length of the path in kilometres, so computing the total cost means adding kilometres and milliseconds; there is no "official exchange rate" but it might be reasonable to convert kilometres into milliseconds using an estimate of the car's average speed, which lets the agent find an optimal tradeoff point at which further computation to find a shorter path becomes counterproductive (trang 101–102). A footnote notes that some texts measure time in terms of node expansions instead; the two measures differ by at most a factor of `b` (trang 101).

### 3.4 Uninformed Search Strategies (trang 102–110)

**UNINFORMED SEARCH** (also called blind search) means the strategies have no additional information about states beyond that provided in the problem definition; all they can do is generate successors and distinguish a goal state from a nongoal state. Strategies that know whether one nongoal state is "more promising" than another are called **informed search** or **heuristic search** (Chapter 4). All search strategies are distinguished by the order in which nodes are expanded (trang 102).

#### 3.4.1 BREADTH-FIRST SEARCH (trang 102–103)

The root node is expanded first, then all the successors of the root, then their successors, and so on: in general all nodes at a given depth are expanded before any nodes at the next level. It can be implemented by calling `TREE-SEARCH` with an empty fringe that is a first-in-first-out (FIFO) queue, which puts all newly generated successors at the end of the queue so that shallow nodes are expanded before deeper nodes.

```
BREADTH-FIRST-SEARCH(problem) = TREE-SEARCH(problem, FIFO-QUEUE())
```

- **Complete**: yes — if the shallowest goal node is at some finite depth `d`, breadth-first search will eventually find it after expanding all shallower nodes, provided the branching factor `b` is finite.
- **Optimal**: only if the path cost is a nondecreasing function of the depth of the node (for example when all actions have the same cost). The shallowest goal node is not necessarily the optimal one.
- **Time and space**: `O(b^{d+1})`. In the worst case we would expand all but the last node at level `d` (since the goal itself is not expanded), generating `b^{d+1} − b` nodes at level `d+1`, so the total number of nodes generated is `b + b^2 + … + b^d + (b^{d+1} − b)`. Every node generated must remain in memory because it is either part of the fringe or an ancestor of a fringe node, so **space complexity equals time complexity** (plus one node for the root).

Figure 3.11 (trang 103) — time and memory for breadth-first search with `b = 10`, assuming 10,000 nodes/second and 1000 bytes/node:

| Depth | Nodes | Time | Memory |
|---|---|---|---|
| 2 | 1,100 | 0.11 seconds | 1 megabyte |
| 4 | 111,100 | 11 seconds | 106 megabytes |
| 6 | `10^7` | 19 minutes | 10 gigabytes |
| 8 | `10^9` | 31 hours | 1 terabyte |
| 10 | `10^11` | 129 days | 10 terabytes |
| 12 | `10^13` | 35 years | 10 petabytes |
| 14 | `10^15` | 3,523 years | 1 exabyte |

Two lessons: first, memory requirements are a bigger problem for breadth-first search than execution time — 31 hours would not be too long to wait for an important problem of depth 8, but few computers have the terabyte of main memory it would take; second, time requirements are still a major factor — a solution at depth 12 takes 35 years, so "exponential-complexity search problems cannot be solved by uninformed methods for any but the smallest instances" (trang 103).

#### 3.4.2 UNIFORM-COST SEARCH (trang 104)

Breadth-first search is optimal when all step costs are equal because it always expands the shallowest unexpanded node. By a simple extension we can find an algorithm that is optimal with any step-cost function: instead of expanding the shallowest node, **uniform-cost search expands the node `n` with the lowest path cost**. If all step costs are equal this is identical to breadth-first search.

```
UNIFORM-COST-SEARCH(problem) =
    TREE-SEARCH(problem, queue ordered by PATH-COST g(n))
    -- i.e. repeatedly expand the node with the lowest g(n)
```

The book specifies this strategy textually (it does not print a separate pseudocode figure); the implementation is `TREE-SEARCH` with the fringe ordered by `g(n)`, and the goal test is applied only to nodes selected for expansion.

- **Completeness**: guaranteed provided the cost of every step is greater than or equal to some small positive constant `ε`.
- **Optimality**: the same condition is sufficient. The cost of a path always increases as we go along the path, so the algorithm expands nodes in order of increasing path cost; therefore the first goal node selected for expansion is the optimal solution.
- **Failure mode**: it will get stuck in an infinite loop if it ever expands a node that has a zero-cost action leading back to the same state (for example a `NoOp` action).
- **Time and space**: guided by path costs rather than depths, so complexity cannot easily be characterised in terms of `b` and `d`. Let `C*` be the cost of the optimal solution and assume every action costs at least `ε`; then the worst-case time and space complexity is `O(b^{1+⌊C*/ε⌋})`, which can be much greater than `b^d`, because uniform-cost search can and often does explore large trees of small steps before exploring paths involving large and perhaps useful steps. When all step costs are equal, `b^{1+⌊C*/ε⌋}` is just `b^d`.

#### 3.4.3 DEPTH-FIRST SEARCH (trang 104–106)

Depth-first search always expands the **deepest** node in the current fringe. The search proceeds immediately to the deepest level of the search tree, where the nodes have no successors; as those nodes are expanded they are dropped from the fringe, so the search "backs up" to the next shallowest node that still has unexplored successors. It can be implemented with `TREE-SEARCH` and a last-in-first-out (LIFO) queue, also known as a stack, or with a recursive function that calls itself on each of its children in turn.

```
DEPTH-FIRST-SEARCH(problem) = TREE-SEARCH(problem, LIFO-QUEUE())
```

- **Space**: very modest — it needs to store only a single path from the root to a leaf node, along with the remaining unexpanded sibling nodes for each node on the path; once a node has been expanded it can be removed from memory as soon as all its descendants have been explored. For branching factor `b` and maximum depth `m` it requires storage of only `bm + 1` nodes. Using the same assumptions as Figure 3.11, and assuming that nodes at the same depth as the goal node have no successors, depth-first search would require **118 kilobytes** instead of 10 petabytes at depth `d = 12` — a factor of 10 billion times less space.
- **Backtracking variant**: only one successor is generated at a time rather than all successors, and each partially expanded node remembers which successor to generate next, so only `O(m)` memory is needed rather than `O(bm)`. This facilitates another memory-saving (and time-saving) trick: generating a successor by modifying the current state description directly rather than copying it first, reducing the requirement to just one state description and `O(m)` actions — for this to work we must be able to undo each modification. For problems with large state descriptions, such as robotic assembly, these techniques are critical.
- **Drawbacks**: it can make a wrong choice and get stuck going down a very long (or even infinite) path when a different choice would lead to a solution near the root. In Figure 3.12, depth-first search will explore the entire left subtree even if node C is a goal node; if node J were also a goal node, depth-first search would return it, hence it is **not optimal**; and if the left subtree were of unbounded depth but contained no solutions, depth-first search would never terminate, hence it is **not complete**.
- **Time**: `O(b^m)`, where `m` can be much larger than `d` and is infinite if the tree is unbounded.

#### 3.4.4 DEPTH-LIMITED SEARCH (trang 106–107)

The problem of unbounded trees can be alleviated by supplying depth-first search with a predetermined **depth limit** `ℓ`: nodes at depth `ℓ` are treated as if they have no successors. This solves the infinite-path problem but introduces an additional source of incompleteness if `ℓ < d` (the shallowest goal is beyond the depth limit, which is not unlikely when `d` is unknown); it is also nonoptimal if `ℓ > d`. Its **time complexity is `O(b^ℓ)`** and its **space complexity is `O(bℓ)`**. Depth-first search can be viewed as a special case with `ℓ = ∞`.

**DEPTH-LIMITED-SEARCH / RECURSIVE-DLS** (Figure 3.13, trang 106) — condensed pseudocode:

```
function DEPTH-LIMITED-SEARCH(problem, limit) returns a solution, or failure/cutoff
  return RECURSIVE-DLS(MAKE-NODE(INITIAL-STATE[problem]), problem, limit)

function RECURSIVE-DLS(node, problem, limit) returns a solution, or failure/cutoff
  cutoff-occurred? ← false
  if GOAL-TEST[problem](STATE[node]) then return SOLUTION(node)
  else if DEPTH[node] = limit then return cutoff
  else for each successor in EXPAND(node, problem) do
      result ← RECURSIVE-DLS(successor, problem, limit)
      if result = cutoff then cutoff-occurred? ← true
      else if result ≠ failure then return result
  if cutoff-occurred? then return cutoff else return failure
```

Depth-limited search can terminate with two kinds of failure: the standard `failure` value indicates no solution, and the `cutoff` value indicates no solution within the depth limit (trang 107).

Sometimes depth limits can be based on knowledge of the problem: on the map of Romania there are 20 cities, so any solution must be of length 19 at the longest and `ℓ = 19` is a possible choice; but any city can be reached from any other in at most **9** steps, and this number — the **diameter** of the state space — gives a better depth limit and a more efficient depth-limited search. For most problems, however, we will not know a good depth limit until we have solved the problem (trang 106).

#### 3.4.5 ITERATIVE DEEPENING SEARCH (trang 107–108)

Iterative deepening search (or iterative deepening depth-first search) finds the best depth limit by gradually increasing the limit — first 0, then 1, then 2, and so on — until a goal is found; this occurs when the depth limit reaches `d`, the depth of the shallowest goal node. It combines the benefits of depth-first and breadth-first search: like depth-first search its memory requirements are very modest (`O(bd)` to be precise); like breadth-first search it is complete when the branching factor is finite and optimal when the path cost is a nondecreasing function of the depth of the node.

```
function ITERATIVE-DEEPENING-SEARCH(problem) returns a solution, or failure
  for depth ← 0 to ∞ do
      result ← DEPTH-LIMITED-SEARCH(problem, depth)
      if result ≠ cutoff then return result
```

It terminates when a solution is found or when depth-limited search returns `failure`, meaning no solution exists (Figure 3.14, trang 107). Figure 3.15 (trang 108) shows four iterations on a binary search tree, with the solution found on the fourth iteration.

Iterative deepening may seem wasteful because states are generated multiple times, but this is not very costly: in a search tree with the same (or nearly the same) branching factor at each level, most nodes are in the bottom level, so it does not matter much that upper levels are generated multiple times. The nodes on the bottom level (depth `d`) are generated once, those on the next-to-bottom level are generated twice, and so on up to the children of the root, which are generated `d` times. So the total number of nodes generated is

`N(IDS) = (d)b + (d − 1)b^2 + … + (1)b^d`

which gives a time complexity of `O(b^d)`. Compare this to the nodes generated by breadth-first search:

`N(BFS) = b + b^2 + … + b^d + (b^{d+1} − b)`

Breadth-first search generates some nodes at depth `d+1` whereas iterative deepening does not, so iterative deepening is actually faster than breadth-first search despite the repeated generation of states. For example, if `b = 10` and `d = 5`, the numbers are [KHÔNG RÕ: the specific figures of this worked example were lost in the extraction, trang 108]. In general, iterative deepening is the preferred uninformed search method when there is a large search space and the depth of the solution is not known (trang 107).

The book also describes **ITERATIVE LENGTHENING SEARCH**: the idea is to use increasing **path-cost** limits instead of increasing depth limits, inheriting the optimality guarantees of uniform-cost search while avoiding its memory requirements. "It turns out, unfortunately, that iterative lengthening incurs substantial overhead compared to uniform-cost search" (trang 108; Exercise 3.11, trang 120).

#### 3.4.6 BIDIRECTIONAL SEARCH (trang 108–110)

The idea is to run two simultaneous searches — one forward from the initial state and the other backward from the goal — stopping when the two searches meet in the middle (Figure 3.16). The motivation is that `b^{d/2} + b^{d/2}` is much less than `b^d`. It is implemented by having one or both searches check each node before it is expanded to see if it is in the fringe of the other search tree; if so, a solution has been found.

- If a problem has solution depth `d = 6` and each direction runs breadth-first search one node at a time, then in the worst case the two searches meet when each has expanded all but one of the nodes at depth 3. For `b = 10` this means a total of **22,200** node generations, compared with **11,111,100** for a standard breadth-first search.
- Checking a node for membership in the other search tree can be done in constant time with a hash table, so the time complexity is `O(b^{d/2})`. At least one of the search trees must be kept in memory, so the space complexity is also `O(b^{d/2})`, and this space requirement is the most significant weakness.
- The algorithm is complete and optimal (for uniform step costs) if both searches are breadth-first; other combinations may sacrifice completeness, optimality, or both.

Searching backwards requires that the **predecessors** `Pred(x)` — all states that have `x` as a successor — be efficiently computable. The easiest case is when all the actions in the state space are reversible, so that `Pred(x) = Succ(x)`; other cases may require substantial ingenuity. If several goal states are explicitly listed (such as the two dirt-free goal states in Figure 3.3), one can construct a new dummy goal state whose immediate predecessors are all the actual goal states, or view the set of goal states as a single state each of whose predecessors is also a set of states. The most difficult case is when the goal test gives only an implicit description of a possibly large set of goal states — for example all states satisfying the "checkmate" goal test in chess; a backward search would need compact descriptions of "all states that lead to checkmate by move m", and those descriptions would have to be tested against the states generated by the forward search. "There is no general way to do this efficiently" (trang 109–110).

#### 3.4.7 Comparing uninformed search strategies (trang 110)

**Figure 3.17** — reproduced in full (trang 110):

| Criterion | Breadth-First | Uniform-Cost | Depth-First | Depth-Limited | Iterative Deepening | Bidirectional (if applicable) |
|---|---|---|---|---|---|---|
| Complete? | Yes^(a) | Yes^(a,b) | No | No | Yes^(a) | Yes^(a,d) |
| Optimal? | Yes^(c) | Yes | No | No | Yes^(c) | Yes^(a,d) |
| Time | `O(b^{d+1})` | `O(b^{1+⌊C*/ε⌋})` | `O(b^m)` | `O(b^ℓ)` | `O(b^d)` | `O(b^{d/2})` |
| Space | `O(b^{d+1})` | `O(b^{1+⌊C*/ε⌋})` | `O(bm)` | `O(bℓ)` | `O(b^d)` | `O(b^{d/2})` |

The book's caveats: `b` is the branching factor; `d` is the depth of the shallowest solution; `m` is the maximum depth of the search tree; `ℓ` is the depth limit. **(a)** complete if `b` is finite; **(b)** complete if step costs `≥ ε` for positive `ε`; **(c)** optimal if step costs are all identical; **(d)** if both directions use breadth-first search.

### 3.5 Avoiding Repeated States (trang 110–112)

For some problems the state space is a tree and there is only one path to each state — the efficient formulation of the 8-queens problem (each new queen placed in the leftmost empty column) is efficient in large part because of this. If a queen can be placed in any column, then each state with `n` queens can be reached by `n!` different paths. For problems where the actions are reversible — route finding and sliding-block puzzles — repeated states are unavoidable: the search trees are infinite, but pruning repeated states cuts the tree down to finite size, generating only the portion that spans the state-space graph. Considering just the search tree up to a fixed depth, eliminating repeated states can yield an **exponential** reduction in search cost (trang 110).

In the extreme case a state space of size `d + 1` (Figure 3.18(a)) becomes a tree with `2^d` leaves (Figure 3.18(b)). A more realistic example is a **rectangular grid** (Figure 3.18(c)): each state has four successors, so the search tree including repeated states has `4^d` leaves, but there are only about `2d^2` distinct states within `d` steps of any given state. For `d = 20` this means about a trillion nodes but only about **800** distinct states.

For depth-first search, the only nodes in memory are those on the path from the root to the current node; comparing those with the current node detects looping paths, which can be discarded immediately. That is fine for ensuring finite state spaces do not become infinite search trees because of loops, but it does not avoid the exponential proliferation of nonlooping paths. The only way to avoid these is to keep more nodes in memory — "there is a fundamental tradeoff between space and time. Algorithms that forget their history are doomed to repeat it." (trang 111).

**GRAPH-SEARCH** (Figure 3.19, trang 112) adds a **closed list** that stores every expanded node (the fringe of unexpanded nodes is sometimes called the **open list**); if the current node matches a node on the closed list, it is discarded instead of being expanded:

```
function GRAPH-SEARCH(problem, fringe) returns a solution, or failure
  closed ← an empty set
  fringe ← INSERT(MAKE-NODE(INITIAL-STATE[problem]), fringe)
  loop do
    if EMPTY?(fringe) then return failure
    node ← REMOVE-FIRST(fringe)
    if GOAL-TEST[problem](STATE[node]) then return SOLUTION(node)
    if STATE[node] is not in closed then
        add STATE[node] to closed
        fringe ← INSERT-ALL(EXPAND(node, problem), fringe)
```

The book notes that `closed` can be implemented with a hash table to allow efficient checking for repeated states, and that this algorithm **assumes the first path to a state `s` is the cheapest** (trang 112).

Optimality for graph search is tricky. The algorithm in Figure 3.19 always discards the newly discovered path, so if that path is shorter than the original one, GRAPH-SEARCH could miss an optimal solution. Fortunately it can be shown (Exercise 3.12) that this cannot happen when using either **uniform-cost search** or **breadth-first search with constant step costs**; hence these two optimal tree-search strategies are also optimal graph-search strategies. Iterative deepening search, on the other hand, uses depth-first expansion and can easily follow a suboptimal path to a node before finding the optimal one, so iterative deepening graph search needs to check whether a newly discovered path to a node is better than the original one and, if so, might need to revise the depths and path costs of that node's descendants (trang 112).

Note that the use of a closed list means depth-first search and iterative deepening search **no longer have linear space requirements**; because GRAPH-SEARCH keeps every node in memory, some searches are infeasible because of memory limitations (trang 112).

### 3.6 Searching with Partial Information (trang 112–116)

Section 3.3 assumed the environment is fully observable and deterministic and that the agent knows the effects of each action. When knowledge of the states or actions is incomplete, three distinct problem types arise (trang 112–113):

1. **Sensorless problems** (also called **conformant problems**): if the agent has no sensors at all, then (as far as it knows) it could be in one of several possible initial states, and each action might therefore lead to one of several possible successor states.
2. **Contingency problems**: if the environment is partially observable or actions are uncertain, the agent's percepts provide new information after each action; each possible percept defines a contingency that must be planned for. A problem is called **adversarial** if the uncertainty is caused by the actions of another agent.
3. **Exploration problems**: when the states and actions of the environment are unknown, the agent must act to discover them; exploration problems can be viewed as an extreme case of contingency problems.

Using the vacuum world (eight states, Figure 3.20; three actions Left, Right, Suck; goal states 7 and 8): if the environment is observable, deterministic and completely known, the problem is trivially solvable — if the initial state is 5, the action sequence `[Right, Suck]` reaches goal state 8. The rest of the section deals with the sensorless and contingency versions; exploration problems are covered in Section 4.5 and adversarial problems in Chapter 6 (trang 113).

#### 3.6.1 Sensorless problems (trang 113–115)

Suppose the vacuum agent knows all the effects of its actions but has no sensors. Then it knows only that its initial state is one of `{1,2,3,4,5,6,7,8}`. Its predicament is not hopeless: because it knows what its actions do, it can calculate that `Right` will cause it to be in one of `{2,4,6,8}`, and that `[Right, Suck]` will always end up in one of `{4,8}`; finally the sequence `[Right, Suck, Left, Suck]` is guaranteed to reach goal state 7 no matter what the start state. We say the agent can **coerce** the world into state 7 even when it does not know where it started (trang 113).

When the world is not fully observable, the agent must reason about **sets** of states it might get to rather than single states; each such set is a **belief state**, representing the agent's current belief about the possible physical states it might be in. (In a fully observable environment each belief state contains one physical state.) To solve sensorless problems we search in the space of belief states rather than physical states: the initial state is a belief state, each action maps from a belief state to another belief state by **unioning** the results of applying the action to each physical state in the belief state, a path connects several belief states, and a solution is a path that leads to a belief state all of whose members are goal states (trang 114).

Figure 3.21 (trang 114) shows the reachable belief-state space for the deterministic, sensorless vacuum world: there are only **12** reachable belief states, but the entire belief state space contains every possible set of physical states, i.e. `2^8 = 256` belief states. In general, if the physical state space has `S` states, the belief state space has `2^S` belief states (trang 114).

The analysis is essentially unchanged if the environment is **nondeterministic**. Suppose the environment obeys Murphy's Law: the so-called `Suck` action sometimes deposits dirt on the carpet, but only if there is no dirt there already. Then if `Suck` is applied in physical state 4 there are two possible outcomes: states 2 and 4. Applied to the initial belief state `{1,2,3,4,5,6,7,8}`, `Suck` now leads to the union of the outcome sets for the eight physical states, which calculates to `{1,2,3,4,5,6,7,8}` — the belief state is unchanged. So for a sensorless agent in the Murphy's Law world the `Suck` action leaves the belief state unchanged, and in fact the problem is **unsolvable** (Exercise 3.18). Intuitively the agent cannot tell whether the current square is dirty and hence cannot tell whether `Suck` will clean it up or create more dirt (trang 115).

#### 3.6.2 Contingency problems (trang 115–116)

When the agent can obtain new information from its sensors after acting, the solution to a contingency problem often takes the form of a **tree**, where each branch may be selected depending on the percepts received up to that point. Suppose the agent is in the Murphy's Law world with a position sensor and a local dirt sensor but no sensor capable of detecting dirt in other squares; then the percept `[L, Dirty]` means the agent is in one of the states `{1,3}`. The agent might formulate the action sequence `[Suck, Right, Suck]`: sucking would change the state to one of `{5,7}`, moving right would change it to one of `{6,8}`; executing the final `Suck` in state 6 reaches goal state 8, but executing it in state 8 might take us back to state 6 by Murphy's Law, in which case the plan fails. By examining the belief-state space it can be shown that **no fixed action sequence** guarantees a solution, but there is a solution if we do not insist on one:

```
[Suck, Right, if [R, Dirty] then Suck]
```

This extends the space of solutions to include selecting actions based on contingencies arising during execution. Many problems in the real, physical world are contingency problems because exact prediction is impossible; for this reason, "many people keep their eyes open while walking around or driving" (trang 115).

Contingency problems sometimes allow purely sequential solutions: consider a fully observable Murphy's Law world. Contingencies arise if the agent performs a `Suck` action in a clean square, because dirt might or might not be deposited; as long as the agent never does this, no contingencies arise and there is a sequential solution from every initial state (Exercise 3.18). Algorithms for contingency problems are more complex than the standard search algorithms of this chapter and are covered in Chapter 12; contingency problems also lend themselves to a different agent design in which the agent can act before it has found a guaranteed plan. Rather than considering in advance every possible contingency, it is often better to start acting and see which contingencies do arise, then continue solving with the additional information. This **interleaving** of search and execution is also useful for exploration problems (Section 4.5) and for game playing (Chapter 6) (trang 115–116).

### 3.7 Summary (trang 116)

The book's summary (trang 116):

- The chapter introduces methods an agent can use to select actions in environments that are deterministic, observable, static and completely known; in such cases the agent can construct sequences of actions that achieve its goals, and this process is called search.
- Before an agent can start searching, it must formulate a goal and then use the goal to formulate a problem.
- A problem consists of four parts: the initial state, a set of actions, a goal test function and a path cost function. The environment of the problem is represented by a state space; a path through the state space from the initial state to a goal state is a solution.
- A single general `TREE-SEARCH` algorithm can solve any problem; specific variants of the algorithm embody different strategies.
- Search algorithms are judged on completeness, optimality, time complexity and space complexity; complexity depends on `b`, the branching factor, and `d`, the depth of the shallowest solution.
- Breadth-first search selects the shallowest unexpanded node; it is complete, optimal for unit step costs, and has time and space complexity `O(b^{d+1})`; the space complexity makes it impractical in most cases.
- Uniform-cost search is similar but expands the node with lowest path cost `g(n)`; it is complete and optimal if the cost of each step exceeds some positive bound `ε`.
- Depth-first search selects the deepest unexpanded node; it is neither complete nor optimal and has time complexity `O(b^m)` and space complexity `O(bm)`, where `m` is the maximum depth of any path in the state space.
- Depth-limited search imposes a fixed depth limit on a depth-first search.
- Iterative deepening search calls depth-limited search with increasing limits until a goal is found; it is complete, optimal for unit step costs, and has time complexity `O(b^d)` and space complexity `O(b^d)`.
- Bidirectional search can enormously reduce time complexity, but it is not always applicable and may require too much space.
- When the state space is a graph rather than a tree, it can pay off to check for repeated states; the `GRAPH-SEARCH` algorithm eliminates all duplicate states.
- When the environment is partially observable, the agent can apply search algorithms in the space of belief states, or sets of possible states it might be in. In some cases a single solution sequence can be constructed; in other cases the agent needs a contingency plan to handle unknown circumstances.

## Số liệu & dữ kiện (Examples & data)

| Fact | Value | PDF page |
|---|---|---|
| States of the two-square vacuum world | `2 × 2^2 = 8` | 93 |
| Vacuum world with `n` locations | `n · 2^n` states | 93 |
| Reachable states of the 8-puzzle | `9!/2 = 181,440` | 95 |
| States of the 15-puzzle | around 1.3 trillion | 95 |
| States of the 24-puzzle | around `10^25` | 95 |
| Sequences to investigate, naive 8-queens formulation | `64 · 63 · … · 57 ≈ 1.8 × 10^14` | 96 |
| State space of the improved 8-queens formulation | 2,057 | 96 |
| Naive formulation with 100 queens | roughly `10^400` states | 96 |
| Cities on the Romania map | 20 (so `ℓ = 19` is a possible limit) | 106 |
| Diameter of the Romania state space | 9 steps | 106 |
| BFS at `d = 12` (`b = 10`, 10^4 nodes/s, 1000 bytes/node) | `10^13` nodes, 35 years, 10 petabytes | 103 |
| DFS at `d = 12`, same assumptions | 118 kilobytes | 104 |
| BFS at `d = 14` | `10^15` nodes, 3,523 years, 1 exabyte | 103 |
| Bidirectional with `d = 6`, `b = 10` | 22,200 node generations (vs 11,111,100 for BFS) | 109 |
| Grid: leaves of the search tree vs distinct states | `4^d` leaves vs about `2d^2`; `d = 20` ⇒ about a trillion nodes but about 800 distinct states | 111 |
| Reachable belief states (deterministic sensorless vacuum world) | 12 | 114 |
| Total belief states of the vacuum world | `2^8 = 256` | 114 |
| General belief state space | `2^S` for a physical state space of `S` states | 114 |
| `N(IDS)` | `(d)b + (d − 1)b^2 + … + (1)b^d` | 107 |
| `N(BFS)` | `b + b^2 + … + b^d + (b^{d+1} − b)` | 107 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **Negative costs are excluded**: the chapter assumes step costs are nonnegative; the consequences of negative costs are explored in Exercise 3.17 (trang 91, 122).
- **Uniform-cost search** loops forever if it ever expands a node with a zero-cost action back to the same state; completeness and optimality are guaranteed only when every step cost is `≥ ε > 0` (trang 104).
- **Breadth-first search is not optimal in general**: the shallowest goal node is not necessarily the cheapest; it is optimal only if path cost is a nondecreasing function of depth (trang 102–103).
- **Depth-first search** is not complete (an unbounded left subtree with no solutions) and not optimal (it returns goal node J instead of the shallower goal C) (trang 106).
- **Depth-limited search** adds a source of incompleteness when `ℓ < d` and is nonoptimal when `ℓ > d` (trang 106).
- **Iterative deepening graph search** may follow a suboptimal path and must then revise depths and path costs of descendants (trang 112).
- **GRAPH-SEARCH** always discards the newly discovered path, so it can miss an optimal solution if that path is shorter; it is safe only for uniform-cost search or breadth-first search with constant step costs (trang 112).
- A **closed list** destroys the linear space property of depth-first and iterative deepening search, making some searches infeasible because of memory limitations (trang 112).
- **Bidirectional search** requires `Pred(x)` to be efficiently computable; the hardest case is a goal test giving only an implicit description of a large set of goal states (checkmate), for which no efficient general method exists (trang 109–110).
- **Iterative lengthening search** incurs substantial overhead compared with uniform-cost search despite its optimality guarantee (trang 108).
- **Sensorless agent under Murphy's Law**: `Suck` leaves the belief state unchanged, so the problem is unsolvable (trang 115).
- **Contingency problems** may have no fixed action sequence as a solution; a tree-shaped or conditional solution is required (trang 115).
- Exercise 3.5 (trang 118) shows the improved 8-queens state space is still too big for this chapter's algorithms; Exercise 3.13 (trang 120) gives a state space where iterative deepening performs much worse than depth-first search (`O(n^2)` vs `O(n)`).
- **OCR errors corrected**: "A1" → "AI" (trang 88, 117, 119); "arid"/"aild"/"in" → "and"; "f~inction" → "function"; "Tlie" → "The"; "solutioins" → "solutions"; "unfanuliar" → "unfamiliar"; "goa1" → "goal"; "pro1)lem" → "problem"; "loz5"/"lo 2 5" → `10^25`; "3 1 hours" → 31 hours; "10 1 terabytes" → 10 terabytes; "3 x 1014" → `3 × 10^14`; "10400" → `10^400`; "0 (bd)" → `O(b^d)`; "O(bdsl)" → `O(b^{d+1})`; "O(be)" → `O(b^ℓ)`; "O(bl)" → `O(bℓ)`; "0(b1+LC*/'l)" → `O(b^{1+⌊C*/ε⌋})`; "~(b~/~)" → `O(b^{d/2})`; "Jlesald"/"~les~>~" → `Yes^(a,d)`; "Y~s~,~" → `Yes^(a,b)`; "M~~E-Qu~u~" → `MAKE-QUEUE`; "E~pT~?" → `EMPTY?`; "INsE~T" → `INSERT`.

## Nguồn gốc (Provenance)

- **Source file**: `knowledge_base/raw/book/chapters/03_solving_problems_by_searching.md` (AIMA 2nd edition, PDF pages 88–122 / book pages 59–93).
- **Scope read**: all 1499 lines of the raw file, from `## [trang 88]` to `## [trang 122]`, including all Notes and Exercises 3.1–3.19.
- **Figures/tables reproduced**: Figure 3.1 (`SIMPLE-PROBLEM-SOLVING-AGENT`), Figure 3.9 (`TREE-SEARCH` + `EXPAND`), Figure 3.11 (BFS time/memory), Figure 3.13 (`RECURSIVE-DLS`), Figure 3.14 (`ITERATIVE-DEEPENING-SEARCH`), Figure 3.17 (comparison table), Figure 3.19 (`GRAPH-SEARCH`); descriptions of Figures 3.2 (Romania map), 3.3 (vacuum world), 3.4 (8-puzzle), 3.5 (8-queens), 3.6 (partial search trees), 3.8 (node), 3.12 (DFS on a binary tree), 3.15 (four IDS iterations), 3.16 (bidirectional), 3.18 (state spaces generating larger trees), 3.20 (eight vacuum states), 3.21 (belief-state space), 3.22 (polygonal obstacles).
- **Symbols preserved**: `g(n)`, `c(x, a, y)`, `b`, `d`, `m`, `ℓ`, `C*`, `ε`, `O(b^{d+1})`, `O(b^{1+⌊C*/ε⌋})`, `O(bm)`, `O(bℓ)`, `O(b^d)`, `O(b^{d/2})`, `n · 2^n`, `9!/2`.
- **Unclear / missing data**: the numeric comparison of `N(IDS)` and `N(BFS)` for `b = 10`, `d = 5` (trang 108) is lost in the extraction; several symbols inside the Figure 3.17 table were corrupted by OCR but were recoverable from the structure.

## Chủ đề liên quan (Related)

- [04_informed_search.md](04_informed_search.md) — best-first, greedy, A*, heuristics, memory-bounded search, local search, online search.
- [05_constraint_satisfaction.md](05_constraint_satisfaction.md) — CSP, backtracking, forward checking, AC-3, min-conflicts.
- Chapter 2, "Intelligent Agents" (raw: `02_intelligent_agents.md`) — reflex agents vs goal-based agents; environment properties (static, observable, discrete, deterministic); the vacuum world.
- Chapter 6, "Adversarial Search" (raw: `06_adversarial_search.md`) — search in adversarial environments where uncertainty is caused by another agent.
- Chapter 7, "Logical Agents" (raw: `07_logical_agents.md`) — 3SAT as a Boolean CSP.
- Chapter 12, "Planning in the Real World" (raw: `12_planning_real_world.md`) — contingency planning and algorithms for partially observable problems.
- Chapter 25, "Robotics" (raw: `25_robotics.md`) — robot navigation and assembly sequencing.
- Shared contributions: [glossary](../_contrib/glossary_g2.md), [facts](../_contrib/facts_g2.md), [coverage](../_contrib/coverage_g2.md).
