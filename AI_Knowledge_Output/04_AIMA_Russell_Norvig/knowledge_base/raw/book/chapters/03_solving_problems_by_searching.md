---
source: AIMA 2nd edition PDF
pdf_pages: 88-122
book_pages: 59-93
section: Chapter 3. Solving Problems by Searching (book p.59)
---

# Chapter 3. Solving Problems by Searching (book p.59)

> Trích xuất thô từ PDF gốc, trang PDF 88–122 (trang sách 59–93). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 88]

3 
SOLVING PROBLEMS BY 
SEARCHING 
In which we see how an agent can find a sequence of actions that achieves its 
goals, when no single action will do. 
The simplest agents discussed in Chapter 2 were the reflex agents, which base their actions on 
a direct mapping from states to actions. Such agents cannot operate well in environments for 
which this mapping would be too large to store and would take too long to learn. Goal-based 
agents, on the other hand, can succeed by considering future actions and the desirability of 
their outcomes. 
PROBLEM-SOLVING 
AGENT This chapter describes one kind of goal-based agent called a problem-solving agent. 
Problem-solving agents decide what to do by finding sequences of actions that lead to desir- 
able states. We start by defining precisely the elements that constitute a "problem" and its 
"solution," and give several examples to illustrate these definitions. We then describe sev- 
eral general-purpose search algorithms that can be used to solve these problems and compare 
the advantages of each algorithm. The algorithms are uninformed, in the sense that they 
are given no information about the problem other than its definition. Chapter 4 deals with 
informed search algorithms, ones that have some idea of where to look for solutioins. 
This chapter uses concepts from the analysis of algorithms. Readers unfanuliar with 
the concepts of asymptotic complexity (that is, 
00 notation) and NP-completeness should 
consult Appendix A. 
Intelligent agents are supposed to maximize their performance measure. As we mentioned 
in Chapter 2, achieving this is sometimes simplified if the agent can adopt a goal 
and aim at 
satisfying it. Let us first look at why and how an agent might do this. 
Imagine an agent in the city of Arad, Romania, enjoying a touring holiday. Tlie agent's 
performance measure contains many factors: it wants to improve its suntan, improve its Ro- 
manian, take in the sights, enjoy the nightlife (such as it is), avoid hangovers, and so on. The 
decision problem is a complex one involving many tradeoffs and careful reading of guide- 
books. Now, suppose the agent has a nonrefundable ticket to fly out of Bucharest the follow-

## [trang 89]

60 Chapter 3. Solving Problems by Searching 
ing day. In that case, it makes sense for the agent to adopt the goal of getting to Bucharest. 
Courses of action that don't reach Bucharest on time can be rejected without further consid- 
eration and the agent's decision problem is greatly simplified. Goals help organize behavior 
GOAL FORMULATION by limiting the objectives that the agent is trying to achieve. Goal formulation, based on the 
current situation and the agent's performance measure, is the first step in problem solving. 
We will consider a goal to be a set of world states-exactly those states in which the 
goal is satisfied. The agent's task is to find out which sequence of actions will get it to a goal 
state. Before it can do this, it needs to decide what sorts of actions and states to consider. If it 
were to try to consider actions at the level of "move the left foot forward an inch" or "turn the 
steering wheel one degree left," the agent would probably never find its way out of the parking 
lot, let alone to Bucharest, because at that level of detail there is too much uncertainty in the 
PROBLEM FORMULATION world and there would be too many steps in a solution. Problem formulation is the process 
of deciding what actions and states to consider, given a goal. We will discuss this process in 
more detail later. For now, let us assume that the agent will consider actions at the level of 
driving from one major town to another. The states it will consider therefore correspond to 
being in a particular town.' 
Our agent has now adopted the goal of driving to Bucharest, and is considering where 
to go from Arad. There are three roads out of Arad, one toward Sibiu, one to Timisoara, and 
one to Zerind. None of these achieves the goal, so unless the agent is very familiar with the 
geography of Romania, it will not know which road to 
f01low.~ In other words, the agent will 
not know which of its possible actions is best, because it does not know enough about the 
state that results from taking each action. If the agent has no additional knowledge, then it is 
stuck. The best it can do is choose one of the actions at random. 
But suppose the agent has a map of Romania, either on paper or in its memory. The 
point of a map is to provide the agent with information about the states it might get itself 
into, and the actions it can take. The agent can use this information to consider subsequent 
stages of a hypothetical journey via each of the three towns, trying to find a journey that 
eventually gets to Bucharest. Once it has found a path on the map from Arad to Bucharest, 
it can achieve its goal by carrying out the driving actions that correspond to the legs of the 
journey. In general, an agent with several immediate options of unknown value can decide 
what to do by jrst examining diflerent possible sequences of actions that lead to states of 
known value, and then choosing the best sequence. 
SEARCH This process of looking for such a sequence is called search. A search algorithm takes a 
SOLUTION problem as input and returns a solution in the form of an action sequence. Once a solution is 
EXECUTION found, the actions it recommends can be carried out. This is called the execution phase. Thus, 
we have a simple "formulate, search, execute" design for the agent, as shown in Figure 3.1. 
After formulating a goal and a problem to solve, the agent calls a search procedure to solve 
it. It then uses the solution to guide its actions, doing whatever the solution recommends as 
Notice that each of these "states" actually corresponds to a large set of world states, because a real world state 
specifies every aspect of reality. It is important to keep in mind the distinction between states in problem solving 
and world states. 
We are assuming that most readers are in the same position and can easily imagine themselves to be as clueless 
as our agent. We apologize to Romanian readers who are unable to take advantage of this pedagogical device.

## [trang 90]

Section 3.1. Problem-Solving Agents 6 1 
function 
SIMPLE-PROELEM-SOLVING-AGENT(~~~C~P~) returns an action 
inputs: percept, a percept 
static: seq, an action sequence, initially empty 
state, some description of the current world state 
goal, a goal, initially null 
problem, a problem formulation 
state 
c 
UPDATE-~TATE(S~~~~, percept) 
if seq is empty then do 
goal + 
FORMULATE-GOAL(~~~~~) 
problem + 
FORMULATE-PROBLEM(~~~~~, goal) 
seq + 
S~~~c~(problem) 
action t 
FIRST(S~~) 
seq + 
REsT(seq) 
return action 
Figure 3.1 A simple problem-solving agent. It first formulates a goal and a problem, 
searches for a sequence of actions that would solve the problem, and then executes the actions 
one at a time. When this is complete, it formulates another goal and starts over. Note that 
when it is executing the sequence it ignores its percepts: it assumes that the solution it has 
found will always work. 
the next thing to do-typically, the first action of the sequence-and then removing that step 
from the sequence. Once the solution has been executed, the agent will formulate 
aL new goal. 
We first describe the process of problem formulation, and then devote the bulk of the 
chapter to various algorithms for the SEARCH function. We will not discuss the workings of 
the UPDATE-STATE and FORMULATE-GOAL functions further in this chapter. 
Before plunging into the details, let us pause briefly to see where 
 prob1e:m-solving 
agents fit into the discussion of agents and environments in Chapter 2. The agent design 
in Figure 3.1 assumes that the environment is static, because formulating and solving the 
problem is done without paying attention to any changes that might be occurring in the envi- 
ronment. The agent design also assumes that the initial state is known; knowing it is easiest 
if the environment is observable. The idea of enumerating "alternative courses of action" 
assumes that the environment can be viewed as discrete. Finally, and most 
impol-tantly, the 
agent design assumes that the environment is deterministic. Solutions to problems are single 
sequences of actions, so they cannot handle any unexpected events; moreover, solutions are 
executed without paying attention to the percepts! An agent that carries out its plans with its 
eyes closed, so to speak., must be quite certain of what is going on. (Control theorists call 
OPEN-LOOP this an open-loop system, because ignoring the percepts breaks the loop between agent and 
environment.) All these assumptions mean that we are dealing with the easiest kinds of en- 
vironments, which is one reason this chapter comes early on in the book. Section 3.6 takes a 
brief look at what happens when we relax the assumptions of observability and determinism. 
Chapters 12 and 17 go into much greater depth.

## [trang 91]

62 Chapter 3. Solving Problems by Searching 
Well-defined problems and solutions 
PROBLEM A problem can be defined formally by four components: 
STATE SPACE 
PATH COST 
INITIAL STATE The initial state that the agent starts in. For example, the initial state for our agent in 
Romania might be described as 
In(Arad). 
A description of the possible actions available to the agent. The most common for- 
SUCCESSOR 
FUNCTION mulation3 uses a successor function. Given a particular state x, 
SUCCESSOR-FN(x) 
returns a set of (action, successor) ordered pairs, where each action is one of the legal 
actions in state x and each successor is a state that can be reached from x by applying 
the action. For example, from the state 
In(Arad), the successor function for the Roma- 
nia problem would return 
{( Go(Sibzu), In(Sibiu)) , (Go( Timisoara), In( Tzmisoara)), 
(Go(Zerznd), 
In(Zerind))) 
Together, the initial state and successor function implicitly define the state space of the 
problem-the set of all states reachable from the initial state. The state space forms a 
graph in which the nodes are states and the arcs between nodes are actions. (The map 
of Romania shown in Figure 3.2 can be interpreted as a state space graph if we view 
PATH each road as standing for two driving actions, one in each direction.) A path in the state 
space is a sequence of states connected by a sequence of actions. 
GOAL TEST The goal test, which determines whether a given state is a goal state. Sometimes there 
is an explicit set of possible goal states, and the test simply checks whether the given 
state is one of them. The agent's goal in Romania is the singleton set 
{In(Bucharest)). 
Sometimes the goal is specified by an abstract property rather than an explicitly enumer- 
ated set of states. For example, in chess, the goal is to reach a state called "checkmate," 
where the opponent's king is under attack and can't escape. 
A path cost function that assigns a numeric cost to each path. The problem-solving 
agent chooses a cost function that reflects its own performance measure. For the agent 
trying to get to Bucharest, time is of the essence, so the cost of a path might be its length 
in kilometers. In this chapter, we assume that the cost of a path can be described as the 
STEP COST sum of the costs of the individual actions along the path. The step cost of taking action 
a to go from state x to state y is denoted by c(x, a, y). The step costs for Romania are 
shown in Figure 3.2 as route distances. We will assume that step costs are 
n~nne~ative.~ 
The preceding elements define a problem and can be gathered together into a single data 
structure that is given as input to a problem-solving algorithm. A solution to a problem is 
a path from the initial state to a goal state. Solution quality is measured by the path cost 
OPTIMALSOLUTION function, and an optimal solution has the lowest path cost among all solutions. 
Formulating problems 
In the preceding section we proposed a formulation of the problem of getting to Bucharest in 
terms of the initial state, successor function, goal test, and path cost. This formulation seems 
- 
An alternative formulation uses a set of operators that can be applied to a state to generate successors. 
The implications of negative costs are explored in Exercise 3.17.

## [trang 92]

Section 3.1. Problem-Solving Agents 63 
Figure 3.2 A simplified road map of part of Romania. 
 I 
reasonable, yet it omits a great many aspects of the real world. Compare the sirnple state 
description we have chosen, In(Arad), to an actual cross-country trip, where the state of the 
world includes so many things: the traveling companions, what is on the radio, the scenery 
out of the window, whether there are any law enforcement officers nearby, how far 
lit is to the 
next rest stop, the condition of the road, the weather, and so on. All these considerations are 
left out of our state descriptions because they are irrelevant to the problem of finding a route 
ABSTRACTION to Bucharest. The process of removing detail from a representation is called abstraction. 
In addition to abstracting the state description, we must abstract the actions themselves. 
A driving action has many effects. Besides changing the location of the vehicle and its occu- 
pants, it takes up time, consumes fuel, generates pollution, and changes the agent (as they say, 
travel is broadening). In our formulation, we take into account only the change in location. 
Also, there are many actions that we will omit altogether: turning on the radio, lookling out of 
the window, slowing down for law enforcement officers, and so on. And of course, we don't 
specify actions at the level of "turn steering wheel to the left by three degrees." 
Can we be more precise about defining the appropriate level of abstraction? Think of the 
abstract states and actions we have chosen as corresponding to large sets of detailed world 
states and detailed action sequences. Now consider a solution to the abstract pro1)lem: for 
example, the path from Arad to Sibiu to Rimnicu Vilcea to Pitesti to Bucharest. This abstract 
solution corresponds to a large number of more detailed paths. For example, we could drive 
with the radio on between Sibiu and Rimnicu Vilcea, and then switch it off for the rest of 
the trip. The abstraction is valid if we can expand any abstract solution into a soluti~on in the 
more detailed world; a sufficient condition is that for every detailed state that is "in Arad,"

## [trang 93]

64 Chapter 3. Solving Problems by Searching 
there is a detailed path to some state that is "in Sibiu," and so on. The abstraction is useful 
if carrying out each of the actions in the solution is easier than the original problem; in this 
case they are easy enough that they can be carried out without further search or planning by 
an average driving agent. The choice of a good abstraction thus involves removing as much 
detail as possible while retaining validity and ensuring that the abstract actions are easy to 
carry out. Were it not for the ability to construct useful abstractions, intelligent agents would 
be completely swamped by the real world. 
The problem-solving approach has been applied to a vast array of task environments. We 
list some of the best known here, distinguishing between toy and real-world problems. A toy 
TOY PROBLEM problem is intended to illustrate or exercise various problem-solving methods. It can be given 
a concise, exact description. This means that it can be used easily by different researchers 
REAL-WORLD 
PROBLEM to compare the performance of algorithms. A real-world problem is one whose solutions 
people actually care about. They tend not to have a single agreed-upon description, but we 
will attempt to give the general Aavor of their formulations. 
Toy problems 
The first example we will examine is the vacuum world first introduced in Chapter 2. (See 
Figure 2.2.) This can be formulated as a problem as follows: 
0 States: The agent is in one of two locations, each of which might or might not contain 
dirt. Thus there are 2 x 
22 = 8 possible world states. 
0 Initial state: Any state can be designated as the initial state. 
0 Successor function: This generates the legal states that result from trying the three 
actions (Left, Right, and Suck). The complete state space is shown in Figure 3.3. 
0 Goal test: This checks whether all the squares are clean. 
0 Path cost: Each step costs 1, so the path cost is the number of steps in the path. 
Compared with the real world, this toy problem has discrete locations, discrete dirt, reliable 
cleaning, and it never gets messed up once cleaned. (In Section 3.6, we will relax these 
assumptions.) One important thing to note is that the state is determined by both the agent 
location and the dirt locations. A larger environment with n locations has n 
2n states. 
The 8-puzzle, an instance of which is shown in Figure 3.4, consists of a 3 x 3 board with 
eight numbered tiles and a blank space. A tile adjacent to the blank space can slide into the 
space. The object is to reach a specified goal state, such as the one shown on the right of the 
figure. The standard formulation is as follows: 
0 States: A state description specifies the location of each of the eight tiles and the blank 
in one of the nine squares. 
0 Initial state: Any state can be designated as the initial state. Note that any given goal 
can be reached from exactly half of the possible initial states (Exercise 3.4).

## [trang 94]

Section 3.2. Example Problems 65 
Figure 3.3 The state space for the vacuum world. Arcs denote actions: L = Left, R = 
Right, S = Suck. 
0 Successor function: This generates the legal states that result from trying the four 
actions (blank moves Left, Right, Up, or Down). 
0 Goal test: This checks whether the state matches the goal configuration shown in Fig- 
ure 3.4. (Other goal configurations are possible.) 
0 Path cost: Each step costs 1, so the path cost is the number of steps in the path. 
What abstractions have we included here? The actions are abstracted to their begin- 
ning and final states, ignoring the intermediate locations where the block is slidiing. We've 
abstracted away actions such as shaking the board when pieces get stuck, or extracting the 
pieces with a knife and putting them back again. We're left with a description of tlhe rules of 
the puzzle, avoiding all the details of physical manipulations. 
Start State Goal State 1 
Figure 3.4 A typical instance of the 8-puzzle. 
I

## [trang 95]

66 Chapter 3. Solving Problems by Searching 
SLIDING-BLOCK 
PUZZLES The 8-puzzle belongs to the family of sliding-block puzzles, which are often used as 
test problems for new search algorithms in AI. This general class is known to be NP-complete, 
so one does not expect to find methods significantly better in the worst case than the search 
algorithms described in this chapter and the next. The 8-puzzle has 9!/2 = 181,440 reachable 
states and is easily solved. The 15-puzzle (on a 4 x 4 board) has around 1.3 trillion states, and 
random instances can be solved optimally in a few milliseconds by the best search algorithms. 
The 24-puzzle (on a 5 x 5 board) has around 
loz5 states, and random instances are still quite 
difficult to solve optimally with current machines and algorithms. 
8-QUEENS PROBLEM The goal of the 8-queens problem is to place eight queens on a chessboard such that 
no queen attacks any other. (A queen attacks any piece in the same row, column or diago- 
nal.) Figure 3.5 shows an attempted solution that fails: the queen in the rightmost column is 
attacked by the queen at the top left. 
Figure 3.5 Almost a solution to the 8-queens problem. (Solution is left as an exercise.) 
Although efficient special-purpose algorithms exist for this problem and the whole n- 
queens family, it remains an interesting test problem for search algorithms. There are two 
INCREMENTAL main kinds of formulation. An incremental formulation involves operators that augment 
the state description, starting with an empty state; for the 8-queens problem, this means that 
~~~~&fi~~ATE each action adds a queen to the state. A complete-state formulation starts with all 8 queens 
on the board and moves them around. In either case, the path cost is of no interest because 
only the final state counts. The first incremental formulation one might try is the following: 
Q States: Any arrangement of 0 to 8 queens on the board is a state. 
Q Initial state: No queens on the board. 
Q Successor function: Add a queen to any empty square. 
Q Goal test: 8 queens are on the board, none attacked.

## [trang 96]

Section 3.2. Example Problems 67 
In this formulation, we have 64 . 63 . . .57 
3 1.8 x 1014 
possible sequences to investigate. A 
better formulation would prohibit placing a queen in any square that is already attacked: 
0 States: Arrangements of n queens (0 < n 
 5 8), one per column in the leftmost n 
columns, with no queen attacking another are states. 
0 Successor function: Add a queen to any square in the leftmost empty colum~~ such that 
it is not attacked b:y any other queen. 
This formulation reduces the 8-queens state space from 3 x 1014 to just 2,057, and solutions 
are easy to find. On the other hand, for 100 queens the initial formulation has roughly 
10400 
states whereas the improved formulation has about states (Exercise 3.5). Thils is a huge 
reduction, but the improved state space is still too big for the algorithms in this chapter to 
handle. Chapter 4 describes the complete-state formulation and Chapter 5 gives a simple 
algorithm that makes even the million-queens problem easy to solve. 
Real-world problems 
We have already seen how the route-finding problem is defined in terms of specified loca- PROBLIiM 
tions and transitions along links between them. Route-finding algorithms are used iin a variety 
of applications, such as routing in computer networks, military operations planning, and air- 
line travel planning systems. These problems are typically complex to specify. Consider a 
simplified example of an airline travel problem specified as follows: 
0 States: Each is represented by a location (e.g., an airport) and the current tim~e. 
0 Initial state: This is specified by the problem. 
0 Successor function: This returns the states resulting from taking any scheduled flight 
(perhaps further specified by seat class and location), leaving later than the current time 
plus the within-airport transit time, from the current airport to another. 
Goal test: Are we at the destination by some prespecified time? 
0 Path cost: This depends on monetary cost, waiting time, flight time, customs and im- 
migration procedures, seat quality, time of day, type of airplane, frequent-flyer mileage 
awards, and so on. 
Commercial travel advice systems use a problem formulation of this kind, with many addi- 
tional complications to handle the byzantine fare structures that airlines impose. Any sea- 
soned traveller knows, however, that not all air travel goes according to plan. A really good 
system should include contingency plans-such as backup reservations on alternate flights- 
to the extent that these are justified by the cost and likelihood of failure of the original plan. 
TOURING PROBLEMS Touring problems are closely related to route-finding problems, but with an important 
difference. Consider, for example, the problem, "Visit every city in Figure 3.2 at least once, 
starting and ending in Bucharest." As with route finding, the actions correspond to trips 
between adjacent cities. The state space, however, is quite different. Each state must include 
not just the current location but also the set of cities the agent has visited. So the initial 
state would be "In Bucharest; visited {Bucharest}," a typical intermediate state would be "In 
Vaslui; visited 
{Bucharest,Urziceni,Vaslui)," and the goal test would check whether the agent 
is in Bucharest and all 20 cities have been visited.

## [trang 97]

68 Chapter 3. Solving Problems by Searching 
TRAVELING 
SALESPERSON 
PROBLEM The traveling salesperson problem (TSP) is a touring problem in which each city must be visited exactly once. The aim is to find the shortest tour. The problem is known to 
be NP-hard, but an enormous amount of effort has been expended to improve the capabilities 
of TSP algorithms. In addition to planning trips for traveling salespersons, these algorithms 
have been used for tasks such as planning movements of automatic circuit-board drills and of 
stocking machines on shop floors. 
VLSI LAYOUT A VLSI layout problem requires positioning millions of components and connections 
on a chip to minimize area, minimize circuit delays, minimize stray capacitances, and max- 
imize manufacturing yield. The layout problem comes after the logical design phase, and is 
usually split into two parts: cell layout and channel routing. In cell layout, the primitive 
components of the circuit are grouped into cells, each of which performs some recognized 
function. Each cell has a fixed footprint (size and shape) and requires a certain number of 
connections to each of the other cells. The aim is to place the cells on the chip so that they 
do not overlap and so that there is room for the connecting wires to be placed between the 
cells. Channel routing finds a specific route for each wire through the gaps between the cells. 
These search problems are extremely complex, but definitely worth solving. In Chapter 4, we 
will see some algorithms capable of solving them. 
ROBOT NAVIGATION Robot navigation is a generalization of the route-finding problem described earlier. 
Rather than a discrete set of routes, a robot can move in a continuous space with (in principle) 
an infinite set of possible actions and states. For a circular robot moving on a flat surface, 
the space is essentially two-dimensional. When the robot has arms and legs or wheels that 
must also be controlled, the search space becomes many-dimensional. Advanced techniques 
are required just to make the search space finite. We examine some of these methods in 
Chapter 25. In addition to the complexity of the problem, real robots must also deal with 
errors in their sensor readings and motor controls. 
AUTOMATIC 
ASSEMBLY 
SEQUENCING 
Automatic assembly sequencing of complex objects by a robot was first demonstrated 
by FREDDY (Michie, 1972). Progress since then has been slow but sure, to the point where 
the assembly of intricate objects such as electric motors is economically feasible. In assembly 
problems, the aim is to find an order in which to assemble the parts of some object. If the 
wrong order is chosen, there will be no way to add some part later in the sequence without 
undoing some of the work already done. Checking a step in the sequence for feasibility is a 
difficult geometrical search problem closely related to robot navigation. Thus, the generation 
of legal successors is the expensive part of assembly sequencing. Any practical algorithm 
must avoid exploring all but a tiny fraction of the state space. Another important assembly 
PROTEINDESIGN problem is protein design, in which the goal is to find a sequence of amino acids that will 
fold into a three-dimensional protein with the right properties to cure some disease. 
In recent years there has been increased demand for software robots that perform In- 
INTERNET 
SEARCHING 
ternet searching, looking for answers to questions, for related information, or for shopping 
deals. This is a good application for search techniques, because it is easy to conceptualize the 
Internet as a graph of nodes (pages) connected by links. A full description of Internet search 
is deferred until Chapter 10.

## [trang 98]

Section 3.3. Searching for Solutions 69 
3.3 
 SEA.RCHING FOR SOLUTIONS 
Having formulated some problems, we now need to solve them. This is done by a search 
through the state space. This chapter deals with search techniques that use an explilcit search 
SEARCH TREE tree that is generated by the initial state and the successor function that together define the 
state space. In general, we may have a search graph rather than a search tree, when the 
same state can be reached from multiple paths. We defer consideration of this important 
complication until Section 3.5. 
Figure 3.6 shows some of the expansions in the search tree for finding a route from 
SEARCIHNODE Arad to Bucharest. The root of the search tree is a search node corresponding to the initial 
state, In(Arad). The first step is to test whether this is a goal state. Clearly it 
 is not, but 
it is important to check so that we can solve trick problems like "starting in Arad, get to 
Arad." Because this is not a goal state, we need to consider some other states. This is done 
EXPANDING by expanding the current state; that is, applying the successor function to the cur~ent state, 
GENERATTING thereby generating a new set of states. In this case, we get three new states: In(Sibiu), 
In(Timisoara), and In(Zerind). Now we must choose which of these three 
possjbilities to 
consider further. 
This is the essence of search-following up one option now and putting the others aside 
for later, in case the first choice does not lead to a solution. Suppose we choose Sibiu first. 
We check to see whether it is a goal state (it is not) and then expand it to get In(Arad), 
In(Fagaras), 
In(Oradea), and 
In(RimnicuVi1cea). We can then choose any of these four, or 
go back and choose Timisoara or Zerind. We continue choosing, testing, and expanding until 
either a solution is found or there are no more states to be expanded. The choice of which 
SEARCH STRATEGY state to expand is determined by the search strategy. The general tree-search algorithm is 
described informally in Figure 3 
.I. 
It is important to distinguish between the state space and the search tree. For the route 
finding problem, there are only 20 states in the state space, one for each city. But there are 
an infinite number of paths in this state space, so the search tree has an infinite number of 
nodes. For example, the lhree paths Arad-Sibiu, Arad-Sibiu-Arad, 
Arad-Sibiu-Alrad-Sibiu 
are the first three of an infinite sequence of paths. (Obviously, a good search algorithm avoids 
following such repeated paths; Section 3.5 shows how.) 
There are many ways to represent nodes, but we will assume that a node is a data 
structure with five components: 
STATE: the state in the state space to which the node corresponds; 
PARENT-NODE: the node in the search tree that generated this node; 
ACTION: the action that was applied to the parent to generate the node; 
PATH-COST: the cost, traditionally denoted by g(n), of the path from the initial state to 
the node, as indicated by the parent pointers; and 
DEPTH: the number of steps along the path from the initial state. 
It is important to remember the distinction between nodes and states. A node is a boolkkeeping 
'data structure used to represent the search tree. A state corresponds to a 
configurati~on of the

## [trang 99]

70 Chapter 3. Solving Problems by Searching 
world. Thus, nodes are on particular paths, as defined by PARENT-NODE pointers, whereas 
states are not. Furthermore, two different nodes can contain the same world state, if that state 
is generated via two different search paths. The node data structure is depicted in Figure 3.8. 
We also need to represent the collection of nodes that have been generated but not yet 
FRINGE expanded-this collection is called the fringe. Each element of the fringe is a leaf node, that 
LEAF NODE 
(c) After expanding Sibiu 
,- ., ,.- 8 -.., . . 
Figure 3.6 Partial search trees for finding a route from Arad to Bucharest. Nodes that 
have been expanded are shaded; nodes that have been generated but not yet expanded are 
outlined in bold; nodes that have not yet been generated are shown in faint dashed lines. 
function 
TREE-~EARCH(~~O~~~~, strategy) returns a solution, or failure 
initialize the search tree using the initial state of problem 
ioop do 
if there are no candidates for expansion then return failure 
choose a leaf node for expansion according to strategy 
if the node contains a goal state then return the corresponding solution 
else expand the node and add the resulting nodes to the search tree 
Figure 3.7 An informal description of the general tree-search algorithm.

## [trang 100]

Section 3.3. Searching for Solutions 7 1 
QUEUE 
Figure 3.8 Nodes are the data structures from which the search tree is constructed. Each 
has a parent, a state, and various bookkeeping fields. Arrows point from child to parent. 
is, a node with no successors in the tree. In Figure 3.6, the fringe of each tree consis1:s of those 
nodes with bold outlines. The simplest representation of the fringe would be a set of nodes. 
The search strategy then would be a function that selects the next node to be expanded from 
this set. Although this is conceptually straightforward, it could be computationally e:xpensive, 
because the strategy function might have to look at every element of the set to 
choosie the best 
one. Therefore, we will assume that the collection of nodes is implemented as a queue. The 
operations on a queue are as follows: 
r 
 M~~E-Qu~u~(element, . . .) creates a queue with the given element(s). 
E~pT~?(queue) returns true only if there are no more elements in the queue. 
r 
 FIRsT(queue) returns the first element of the queue. 
r 
 REMOVE-FIRST(~~~~~) returns 
F~RsT(queue) and removes it from the queue. 
r 
 INsE~T(elernent, queue) inserts an element into the queue and returns the resulting 
queue. (We will see that different types of queues insert elements in different orders.) 
r 
 INs~~~-A~L(eiernents, queue) inserts a set of elements into the queue and returns the 
resulting queue. 
With these definitions, we can write the more formal version of the general tree-search algo- 
rithm shown in Figure 3.9. 
Measuring problem-solving performance 
The output of a problem-solving algorithm is either failure or a solution. (Some algorithms 
might get stuck in an infinite loop and never return an output.) We will evaluate an algorithm's 
performance in four ways: 
COMPLElrENESS 
 0 Completeness: Is the algorithm guaranteed to find a solution when there is one? 
OPTIMALUTY 0 Optimality: Does the strategy find the optimal solution, as defined on page 62? 
TIME COMPLEXITY 
 0 Time complexity: How long does it take to find a solution? 
SPACE COMPLEXITY 
 0 Space complexity: How much memory is needed to perform the search?

## [trang 101]

72 Chapter 3. Solving Problems by Searching 
I function 
Tlt~E-S~~n~~(problem, fringe) returns a solution, or failure 
fringe 
+ 
INSERT(MAKE-NODE(~NITIAL-STATE[~~~~~~~]), fringe) 
loop do 
if EMPTY?( fringe) then return failure 
node c 
REMOVE-FIRST(~~~~~~) 
if 
 Go~~-T~sT[problem] applied to 
STATE[node] succeeds 
then return 
So~U~Io~(node) 
fringe t 
INSERT-ALL(EXPAND(~O~~, problem), fringe) 
function 
EXPAND(~O~~, problem) returns a set of nodes 
successors t the empty set 
for each (action, result) in 
SUCCESSOR-FN[~~~~~~~](STATE[~~~~]) do 
s t a new NODE 
STATE[S] +- result 
PARENT-NODE[S] +- node 
ACTION[S] t action 
PATH-COST[s] 
c 
PATH-COST[~~~~] + 
STEP-COST(STATE[~O~~], action, result) 
DEPTH[s] 
+ 
D~pT~[node] + 1 
add s to successors 
return successors 
Figure 3.9 The general tree-search algorithm. (Note that the fringe argument must be an 
empty queue, and the type of the queue will affect the order of the search.) The SOLUTION 
function returns the sequence of actions obtained by following parent pointers back to the 
root. 
Time and space complexity are always considered with respect to some measure of the prob- 
lem difficulty. In theoretical computer science, the typical measure is the size of the state 
space graph, because the graph is viewed as an explicit data structure that is input to the 
search program. (The map of Romania is an example of this.) In AI, where the graph is 
represented implicitly by the initial state and successor function and is frequently infinite, 
BRANCHINGFACTOR complexity is expressed in terms of three quantities: 13, the branching factor or maximum 
number of successors of any node; d, the depth of the shallowest goal node; and m, the 
maximum length of any path in the state space. 
Time is often measured in terms of the number of nodes generated5 during the search, 
and space in terms of the maximum number of nodes stored in memory. 
SEARCH COST To assess the effectiveness of a search algorithm, we can consider just the search cost- 
which typically depends on the time complexity but can also include a term for memory 
TOTAL COST usage-or we can use the total cost, which combines the search cost and the path cost of the 
solution found. For the problem of finding a route from Arad to Bucharest, the search cost 
Some texts measure time in terms of the number of node expansions instead. The two measures differ by at 
most a factor of b. It seems to us that the execution time of a node expansion increases with the number of nodes 
generated in that expansion.

## [trang 102]

Section 3.4. Uninformed Search Strategies 73 
is the amount of time taken by the search and the solution cost is the total length of the path 
in kilometers. Thus, to compute the total cost, we have to add kilometers and milliseconds. 
There is no "official exchange rate" between the two, but it might be reasonable in this case to 
convert kilometers into milliseconds by using an estimate of the car's average speed (because 
time is what the agent cares about). This enables the agent to find an optimal tradeoff point 
at which further computation to find a shorter path becomes counterproductive. The more 
general problem of tradeoffs between different goods will be taken up in Chapter 16. 
UNINFORMED 
SEARCH This section covers five search strategies that come under the heading of uninformed search 
(also called blind search). The term means that they have no additional information about 
states beyond that provided in the problem definition. All they can do is generate successors 
and distinguish a goal state from a nongoal state. Strategies that know whether one non- 
INFORMED SEARCH goal state is "more promising" than another are called informed search or heuristic search 
HEURISTICSEARCH strategies; they will be covered in Chapter 4. All search strategies are distinguished by the 
order in which nodes are expanded. 
Breadth-first search 
BREADTH-FIRST SEARCH Breadth-first search is a simple strategy in which the root node is expanded first, then all the 
successors of the root node are expanded next, then their successors, and so on. In general, 
all the nodes are expanded at a given depth in the search tree before any nodes at the next 
level are expanded. 
Breadth-first search can be implemented by calling TREE-SEARCH with an empty 
fringe that is a first-in-first-out (FIFO) queue, assuring that the nodes that are visited first 
will be expanded first. In other words, calling 
TREE-SEARCH(~~O~~~~,FIFO-QU~EUE()) re- 
sults in a breadth-first search. The FIFO queue puts all newly generated successors at the end 
of the queue, which means that shallow nodes are expanded before deeper nodes. Figure 3.10 
shows the progress of the search on a simple binary tree. 
We will evaluate breadth-first search using the four criteria from the previous section. 
We can easily see that it is complete-if the shallowest goal node is at some finite depth d, 
breadth-first search will eventually find it after expanding all shallower nodes (prolvided the 
branching factor b is finite). The shallowest goal node is not necessarily the optimal one; 
technically, breadth-first search is optimal if the path cost is a nondecreasing function of the 
depth of the node. (For example, when all actions have the same cost.) 
So far, the news about breadth-first search has been good. To see why it is not always the 
strategy of choice, we have to consider the amount of time and memory it takes to complete a 
search. To do this, we consider a hypothetical state space where every state has b successors. 
The root of the search tree generates b nodes at the first level, each of which generates b more 
nodes, for a total of b2 at the second level. Each of these generates b more nodes, yielding b3 
nodes at the third level, and so on. Now suppose that the solution is at depth d. In the worst

## [trang 103]

74 Chapter 3. Solving Problems by Searching 
case, we would expand all but the last node at level d (since the goal itself is not expanded), 
generating bdS1 - b nodes at level d f 1. Then the total number of nodes generated is 
Every node that is generated must remain in memory, because it is either part of the fringe 
or is an ancestor of a fringe node. The space complexity is, therefore, the same as the time 
complexity (plus one node for the root). 
Those who do complexity analysis are worried (or excited, if they like a challenge) by 
exponential complexity bounds such as 
O(bdsl). Figure 3.1 1 shows why. It lists the time and 
memory required for a breadth-first search with branching factor b = 10, for various values 
of the solution depth d. The table assumes that 10,000 nodes can be generated per second and 
that a node requires 1000 bytes of storage. Many search problems fit roughly within these 
assumptions (give or take a factor of 100) when run on a modern personal computer. 
There are two lessons to be learned from Figure 3.11. First, the memory requirements 
are a bigger problem for 
breadth9rst search than is the execution time. 3 1 hours would not 
be too long to wait for the solution to an important problem of depth 8, but few computers 
have the terabyte of main memory it would take. Fortunately, there are other search strategies 
that require less memory. 
The second lesson is that the time requirements are still a major factor. If your problem 
has a solution at depth 12, then (given our assumptions) it will take 35 years for breadth-first 
search (or indeed any uninformed search) to find it. In general, exponential-complexity search 
problems cannot be solved by uninformed methods for any but the smallest instances. 
Depth Nodes Time Memory 
2 1100 .ll seconds 1 megabyte 
4 111,100 11 seconds 106 megabytes 
6 
 lo7 19 minutes 10 gigabytes 
8 lo9 3 1 hours 1 terabytes 
10 1011 129 days 10 1 terabytes 
12 1013 35 years 10 petabytes 
14 
 l0l5 3,523 years 1 exabyte 
Figure 3.11 Time and memory requirements for breadth-first search. The numbers shown 
assume branching factor b = 10; 10,000 nodes/second; 1000 byteshode.

## [trang 104]

Section 3.4. Uninformed Search Strategies 7 5 
UNIFORM-COST 
SEARCH 
Uniform-cost search 
Breadth-first search is optimal when all step costs are equal, because it always expands the 
shallowest unexpanded node. By a simple extension, we can find an algorithm that is optimal 
with any step cost function. Instead of expanding the shallowest node, uniform-cost search 
expands the node n with the lowest path cost. Note that if all step costs are equal, this is 
identical to breadth-first search. 
Uniform-cost search does not care about the number of steps a path has, but only about 
their total cost. Therefore, it will get stuck in an infinite loop if it ever expands a node that 
has a zero-cost action leading back to the same state (for example, a NoOp action). We can 
guarantee completeness provided the cost of every step is greater than or equal to siome small 
positive constant c. This condition is also sufficient to ensure optimality. It means that the 
cost of a path always increases as we go along the path. From this property, it is easy to see 
that the algorithm expands nodes in order of increasing path cost. Therefore, the: first goal 
node selected for expansion is the optimal solution. (Remember that TREE-SEARCH applies 
the goal test only to the nodes that are selected for expansion.) We recommend trying the 
algorithm out to find the shortest path to Bucharest. 
Uniform-cost search is guided by path costs rather than depths, so its complexity cannot 
easily be characterized in terms of b and d. Instead, let C* be the cost of the optimal solution, 
and assume that every action costs at least E. Then the algorithm's worst-case time and space 
complexity is 
O(bl+Lc*l"l), which can be much greater than bd. This is because uniform-cost 
search can, and often does, explore large trees of small steps before exploring paths involving 
large and perhaps useful steps. When all step costs are equal, of course, 
bl+LC*/" is just bd. 
Depth-first search 
Depth-first search always expands the deepest node in the current fringe of the search tree. 
The progress of the search is illustrated in Figure 3.12. The search proceeds immediately 
to the deepest level of the search tree, where the nodes have no successors. As those nodes 
are expanded, they are dropped from the fringe, so then the search "backs up" to the next 
shallowest node that still has unexplored successors. 
This strategy can be implemented by TREE-SEARCH with a last-in-first-out (LIFO) 
queue, also known as a stack. As an alternative to the TREE-SEARCH implementation, it is 
common to implement depth-first search with a recursive function that calls itself oln each of 
its children in turn. (A recursive depth-first algorithm incorporating a depth limit is shown in 
Figure 3.13.) 
Depth-first search has very modest memory requirements. It needs to store only a single 
path from the root to a leaf node, along with the remaining unexpanded sibling nodes for each 
node on the path. Once a node has been expanded, it can be removed from memory as soon 
as all its descendants have been fully explored. (See Figure 3.12.) For a state space with 
branching factor b and maximum depth m, depth-first search requires storage of only bm + 1 
nodes. Using the same assumptions as Figure 3.11, and assuming that nodes at the same 
depth as the goal node have no successors, we find that depth-first search would require 118 
kilobytes instead of 10 petabytes at depth d = 12, a factor of 10 billion times less space.

## [trang 105]

76 Chapter 3. Solving Problems by Searching 
Figure 3.12 Depth-first search on a binary tree. Nodes that have been expanded and have 
no descendants in the fringe can be removed from memory; these are shown in black. Nodes 
at depth 3 are assumed to have no successors and M is the only goal node. 
A variant of depth-first search called backtracking search uses still less memory. In 
backtracking, only one successor is generated at a time rather than all successors; each par- 
tially expanded node remembers which successor to generate next. In this way, only O(m) 
memory is needed rather than O(bm). Backtracking search facilitates yet another memory- 
saving (and time-saving) trick: the idea of generating a successor by modifying the current 
state description directly rather than copying it first. This reduces the memory requirements 
to just one state description and O(m) actions. For this to work, we must be able to undo 
each modification when we go back to generate the next successor. For problems with large 
state descriptions, such as robotic assembly, these techniques are critical to success. 
The drawback of depth-first search is that it can make a wrong choice and get stuck 
going down a very long (or even infinite) path when a different choice would lead to a solution 
near the root of the search tree. For example, in Figure 3.12, depth-first search will explore 
the entire left subtree even if node C is a goal node. If node J were also a goal node, then 
depth-first search would return it as a solution; hence, depth-first search is not optimal. If

## [trang 106]

Section 3.4. Uninformed Search Strategies 77 
function 
DEPTH-LIMITED-SEARCH(~~O~~~~, limit) returns a solution, or failurelcutoff 
return 
RECURSIVE-]L~LS(~AKE-NODE(INITIAL-STATE[~~O~~~]), problem, limit) 
function 
RECURSIVE-DLS(~O~~, problem, limit) returns a solution, or failurelcutoff 
cuto8-occurred? t false 
if 
GoAL-TEsT[~~o~~~~](STATE[~O~~]) then return 
SOLUTION(~O~~) 
else if 
DEp~H[node] = limit then return cut08 
else for each successor in 
EXPAND(~O~~, problem) do 
result + 
RECURSIVE-DLS(successor, problem, limit) 
if result = cut08 then 
 cutog-occurred? +true 
else if result # failure then return result 
if 
 cutofl-occurred? then return cut08 else return failure 
Figure 3.13 A recursive implementation of depth-limited search. 
 1 
the left subtree were of unbounded depth but contained no solutions, depth-first search would 
never terminate; hence, it is not complete. In the worst case, depth-first search will generate 
all of the O(bm) nodes in the search tree, where m is the maximum depth of any niode. Note 
that m can be much larger than d (the depth of the shallowest solution), and is infinite if the 
tree is unbounded. 
Depth-limited search 
The problem of unbounded trees can be alleviated by supplying depth-first search with a pre- 
determined depth limit l. That is, nodes at depth l are treated as if they have no successors. 
This approach is called depth-limited search. The depth limit solves the infinite-path prob- SEARCH 
lem. Unfortunately, it also introduces an additional source of incompleteness if 
 we choose 
t 
 < d, that is, the shallowest goal is beyond the depth limit. (This is not unlikeky when d 
is unknown.) Depth-limited search will also be nonoptimal if we choose 
! > d. Its time 
complexity is O(be) and its space complexity is O(bl). Depth-first search can be viewed as a 
special case of depth-limited search with 
! = GO. 
Sometimes, depth limits can be based on knowledge of the problem. For example, on 
the map of Romania there are 20 cities. Therefore, we know that if there is a solutiom, it must 
be of length 19 at the longest, so 
! = 19 is a possible choice. But in fact if we studied the 
map carefully, we would discover that any city can be reached from any other city 
ity at most 
DIAMETER 9 steps. This number, known as the diameter of the state space, gives us a better depth limit, 
which leads to a more efficient depth-limited search. For most problems, however, we will 
not know a good depth limit until we have solved the problem. 
Depth-limited search can be implemented as a simple modification to the general tree- 
search algorithm or to the recursive depth-first search algorithm. We show the pseudocode for 
I-ecursive depth-limited search in Figure 3.13. Notice that depth-limited search can terminate 
with two kinds of failure: the standard failure value indicates no solution; the cutclff value 
indicates no solution within the depth limit.

## [trang 107]

7 8 Chapter 3. Solving Problems by Searching 
Iterative deepening depth-first search 
ITERATIVE Iterative deepening search (or iterative deepening depth-first search) is a general strategy, 
often used in combination with depth-first search, that finds the best depth limit. It does this 
by gradually increasing the limit-first 0, then 1, then 2, and so on-until a goal is found. 
This will occur when the depth limit reaches d, the depth of the shallowest goal node. The 
algorithm is shown in Figure 3.14. Iterative deepening combines the benefits of depth-first 
and breadth-first search. Like depth-first search, its memory requirements are very modest: 
O(bd) to be precise. Like breadth-first search, it is complete when the branching factor is 
finite and optimal when the path cost is a nondecreasing function of the depth of the node. 
Figure 3.15 shows four iterations of ITERATIVE-DEEPENING-SEARCH on a binary search 
tree, where the solution is found on the fourth iteration. 
Iterative deepening search may seem wasteful, because states are generated multiple 
times. It turns out this is not very costly. The reason is that in a search tree with the same 
(or nearly the same) branching factor at each level, most of the nodes are in the bottom level, 
so it does not matter much that the upper levels are generated multiple times. In an iterative 
deepening search, the nodes on the bottom level (depth d) are generated once, those on the 
next to bottom level are generated twice, and so on, up to the children of the root, which are 
generated d times. So the total number of nodes generated is 
N(1DS) = (d) b + (d - l)b2 + . . . + (1) bd , 
which gives a time complexity of O(bd). We can compare this to the nodes generated by a 
breadth-first search: 
N(BFS) = b + b2 + . . . + bd + (bdtl - b) . 
Notice that breadth-first search generates some nodes at depth d+ 1, whereas iterative deepen- 
ing does not. The result is that iterative deepening is actually faster than breadth-first search, 
despite the repeated generation of states. For example, if b = 10 and d = 5, the numbers are 
In general, iterative deepening is the preferred uninformed search method when there is a 
large search space and the depth of the solution is not known. 
function 
ITERATIVE-DEEPENING-SEARCH(~~O~~~~) returns a solution, or failure 
inputs: problem, a problem 
for depth t 0 to oo do 
result t 
DEPTH-LIMITED-SEARCH(~~~~~~~, depth) 
if result # cutoff then return result 
Figure 3.14 The iterative deepening search algorithm, which repeatedly applies depth- 
limited search with increasing limits. It terminates when a solution is found or if the depth- 
limited search returns failure, meaning that no solution exists.

## [trang 108]

Section 3.4. Uninformed Search Strategies 79 
~imit = o 
 ,!@.- 
 ,,ab. 
Limit = 3 
 ,>@,. 
, . ., . 
;:< 
 8 
,-LI .-. 
$ 
, 
 < , 
 \ , , 
,.' i . 
 *.. \ .. , 
 * 
*I( 
 ,I. " /, ,^ 
j '., 
 :::. 
 ::>I 
 <) :"' r i 
.; / 
 :I! : . , r , , , > , , 
;>: 
 !'> 
 ,'- 
 '> 
,.. ,. 
 ,, 
<,<; ,,.., 
 ,;vT$ 
 >.<'> ,>. 
 2 
 "% ".! :. 
!.<* 
?< 
 < 
<*.; 
 :,:; 
 r.> 
 ~;( 
 ~",> 
 \:< 
 .9; 
 ~F; 
 :;; 
'>> 
 ',?> 
 (.;) 
Figure 3.15 Four iterations of iterative deepening search on a binary tree. 
I 
Iterative deepening search is analogous to breadth-first search in that it explores a com- 
plete layer of new nodes at each iteration before going on to the next layer. It would seem 
worthwhile to develop an iterative analog to uniform-cost search, inheriting the latter algo- 
rithm's optimality guarantees while avoiding its memory requirements. The idea is to use 
increasing path-cost limits instead of increasing depth limits. The resulting algorithm, called 
ITERATIVE: 
LENGTHENING iterative lengthening search, is explored in Exercise 3.1 1. It turns out, unfortunately, that SEARCH 
iterative lengthening incurs substantial overhead compared to uniform-cost search. 
Bidirectional search 
The idea behind bidirectional search is to run two simultaneous searches-one forward from 
the initial state and the other backward from the goal, stopping when the two searches meet

## [trang 109]

80 Chapter 3. Solving Problems by Searching 
Figure 3.16 A schematic view of a bidirectional search that is about to succeed, when a 
branch from the start node meets a branch from the goal node. 
in the middle (Figure 3.16). The motivation is that bd12 + bdI2 is much less than bd, or in the 
figure, the area of the two small circles is less than the area of one big circle centered on the 
start and reaching to the goal. 
Bidirectional search is implemented by having one or both of the searches check each 
node before it is expanded to see if it is in the fringe of the other search tree; if so, a solution 
has been found. For example, if a problem has solution depth d = 6, and each direction runs 
breadth-first search one node at a time, then in the worst case the two searches meet when 
each has expanded all but one of the nodes at depth 3. For b = 10, this means a total of 22,200 
node generations, compared with 1 1,111,100 for a standard breadth-first search. Checking a 
node for membership in the other search tree can be done in constant time with a hash table, 
so the time complexity of bidirectional search is 
0(bd12). At least one of the search trees must 
be kept in memory so that the membership check can be done, hence the space complexity 
is also 
 0(bd12). This space requirement is the most significant weakness of bidirectional 
search. The algorithm is complete and optimal (for uniform step costs) if both searches are 
breadth-first; other combinations may sacrifice completeness, optimality, or both. 
The reduction in time complexity makes bidirectional search attractive, but how do 
PREDECESSORS we search backwards? This is not as easy as it sounds. Let the predecessors of a state x, 
Pred(x), be all those states that have x as a successor. Bidirectional search requires that 
Pred (x) be efficiently computable. The easiest case is when all the actions in the state space 
are reversible, so that Pred (x) = Succ(x). Other cases may require substantial ingenuity. 
Consider the question of what we mean by "the goal" in searching "backward from the 
goal." For the 8-puzzle and for finding a route in Romania, there is just one goal state, so the 
backward search is very much like the forward search. If there are several explicitly listed goal 
states-for example, the two dirt-free goal states in Figure 3.3-then we can construct a new 
dummy goal state whose immediate predecessors are all the actual goal states. Alternatively, 
some redundant node generations can be avoided by viewing the set of goal states as a single 
state, each of whose predecessors is also a set of states-specifically, the set of states having 
a corresponding successor in the set of goal states. (See also Section 3.6.) 
The most difficult case for bidirectional search is when the goal test gives only an im- 
plicit description of some possibly large set of goal states-for example, all the states satisfy-

## [trang 110]

Section 3.5. Avoiding Repeated States 8 1 
ing the "checkmate" goal test in chess. A backward search would need to construct compact 
descriptions of "all states that lead to checkmate by move ml" and so on; and those descrip- 
tions would have to be tested against the states generated by the forward search. There is no 
general way to do this efficiently. 
Comparing uninformed search strategies 
Figure 3.17 compares search strategies in terms of the four evaluation criteria set forth in 
Section 3.4. 
Up to this point, we have all but ignored one of the most important complications to the 
search process: the possibility of wasting time by expanding states that have alre,ady been 
encountered and expanded before. For some problems, this possibility never comes up; the 
state space is a tree and there is only one path to each state. The efficient formulation of the 8- 
queens problem (where each new queen is placed in the leftmost empty column) is efficient in 
large part because of this--each state can be reached only through one path. If we formulate 
the 8-queens problem so that a queen can be placed in any column, then each state with n 
'queens can be reached by n! different paths. 
For some problems, repeated states are unavoidable. This includes all problen~s where 
the actions are reversible, such as route-finding problems and sliding-blocks puzzles. The 
:search trees for these problems are infinite, but if we prune some of the repeated states, 
we can cut the search tree down to finite size, generating only the portion of the tree that 
spans the state-space graph. Considering just the search tree up to a fixed depth, it is easy to 
jind cases where eliminating repeated states yields an exponential reduction in search cost. 
In the extreme case, a state space of size d + 1 (Figure 3.18(a)) becomes a tree with 
 2d 
RECTANG~IMR GRID leaves (Figure 3.18(b)). k more realistic example is the rectangular grid as illustrated in 
Figure 3.18(c). On a grid, each state has four successors, so the search tree including repeated 
Criterion 
Complete? 
Time 
Space 
Optimal? 
Breadth- Uniform- Depth- Depth- Iterative Bidirectional 
First Cost First Limited Deepening (if applicable) 
Yesa 
 Y~s~,~ No No Yesa Jlesald 
O(bdf l) 
 0(b1+LC*/'l) O(bm) O(be) 
 O(bd) 0 (bd/') 
O(bd+l) O(bl+ 
LC'lel) O(bm) 
 O(bt) 
 0 (bd) 
 ~(b~/~) 
Yes
C 
Yes No No Yesc 
 ~les~>~ 
Figure 3.17 Evaluation of search strategies. b is the branching factor; d is the depth of 
the shallowest solution; m is the maximum depth of the search tree; 1 is the depth limit. 
Superscript caveats are as follows: 
 a complete if b is finite; complete if step costs 
2 E for 
positive E; optimal if step costs are all identical; if both directions use breadth-first search.

## [trang 111]

82 Chapter 3. Solving Problems by Searching 
states has 
4d leaves; but there are only about 2d2 distinct states within d steps of any given 
state. For d = 20, this means about a trillion nodes but only about 800 distinct states. 
Repeated states, then, can cause a solvable problem to become unsolvable if the al- 
gorithm does not detect them. Detection usually means comparing the node about to be 
expanded to those that have been expanded already; if a match is found, then the algorithm 
has discovered two paths to the same state and can discard one of them. 
For depth-first search, the only nodes in memory are those on the path from the root to 
the current node. Comparing those nodes to the current node allows the algorithm to detect 
looping paths that can be discarded immediately. This is fine for ensuring that finite state 
spaces do not become infinite search trees because of loops; unfortunately, it does not avoid 
the exponential proliferation of nonlooping paths in problems such as those in Figure 3.18. 
The only way to avoid these is to keep more nodes in memory. There is a fundamental tradeoff 
between space and time. Algorithms that forget their history are doomed to repeat it. 
If an algorithm remembers every state that it has visited, then it can be viewed as ex- 
ploring the state-space graph directly. We can modify the general TREE-SEARCH algorithm 
CLOSED LIST to include a data structure called the closed list, which stores every expanded node. (The 
OPEN LIST fringe of unexpanded nodes is sometimes called the open list.) If the current node matches a 
node on the closed list, it is discarded instead of being expanded. The new algorithm is called 
GRAPH-SEARCH (Figure 3.19). On problems with many repeated states, GRAPH-SEARCH 
is much more efficient than TREE-SEARCH. Its worst-case time and space requirements are 
proportional to the size of the state space. This may be much smaller than O(bd). 
Optimality for graph search is a tricky issue. We said earlier that when a repeated 
state is detected, the algorithm has found two paths to the same state. The GRAPH-SEARCH 
algorithm in Figure 3.19 always discards the newly discovered path; obviously, if the newly 
discovered path is shorter than the original one, GRAPH-SEARCH could miss an optimal 
solution. Fortunately, we can show (Exercise 3.12) that this cannot happen when using either 
f 
(a> (b) (c> 
Figure 3.18 State spaces that generate an exponentially larger search tree. (a) A state 
space in which there are two possible actions leading from A to B, two from B to C, and so on. 
The state space contains d + 1 states, where d is the maximum depth. (b) The corresponding 
search tree, which has 
2d branches corresponding to the 
2d paths through the space. (c) A 
rectangular grid space. States within 2 steps of the initial state (A) are shown in gray.

## [trang 112]

Section 3.6. Searching with Partial Information 8 3 
function 
GRAPH-SEARCH(~~O~~~~, fringe) returns a solution, or failure 
closed t an empty set 
fringe t 
INSERT(MAKE-NoDE(INITIAL-STATE[~~O~~~~]), fringe) 
loop do 
if EMPTY?( fringe) then return failure 
node 
c 
REMOVE-FIRST(~~~~~~) 
if 
GoAL-TEsT[~~o~~~~](STATE[~O~~]) then return 
SOLUTION(~O~~) 
if 
 sTAT~[node] is not in closed then 
add 
STATE[~O~~] to closed 
fringe +- 
 INSERT-ALL(EXPAND(~O~~, 
problem),binge) 
Figure 3.19 The general graph-search algorithm. The set closed can be implemented with 
a hash table to allow efficient checking for repeated states. This algorithm assumes that the 
first path to a state s is the cheapest (see text). 
uniform-cost search or breadth-first search with constant step costs; hence, these 
two optimal 
tree-search strategies are also optimal graph-search strategies. Iterative deepening search, 
on the other hand, uses depth-first expansion and can easily follow a suboptimal path to a 
node before finding the optimal one. Hence, iterative deepening graph search needs to check 
whether a newly discovered path to a node is better than the original one, and if so, it might 
need to revise the depths and path costs of that node's descendants. 
Note that the use of a closed list means that depth-first search and iterative deepening 
search no longer have linear space requirements. Because the GRAPH-SEARCH algorithm 
keeps every node in memory, some searches are infeasible because of memory limitations. 
3.6 SEARCHING WITH PARTIAL INFORMATION 
In Section 3.3 we assumed that the environment is fully observable and deterministic and that 
the agent knows what the effects of each action are. Therefore, the agent can calcula.te exactly 
which state results from any sequence of actions and always knows which state it is in. Its 
percepts provide no new information after each action. What happens when 
knowle~dge of the 
states or actions is incomplete? We find that different types of incompleteness lead to three 
distinct problem types: 
1. Sensorless problems (also called conformant problems): If the agent has no sensors 
at all, then (as far as it knows) it could be in one of several possible initial states, and 
each action might therefore lead to one of several possible successor states. 
2. Contingency problems: If the environment is partially observable or if actions are 
uncertain, then the agent's percepts provide new information after each action. Each 
possible percept defines a contingency that must be planned for. A problem is called 
adversarial if the uncertainty is caused by the actions of another agent.

## [trang 113]

84 Chapter 3. Solving Problems by Searching 
I Figure 3.20 The eight possible states of the vacuum world. I 
3. Exploration problems: When the states and actions of the environment are unknown, 
the agent must act to discover them. Exploration problems can be viewed as an extreme 
case of contingency problems. 
As an example, we will use the vacuum world environment. Recall that the state space has 
eight states, as shown in Figure 3.20. There are three actions-Left, Right, and Suck-and the 
goal is to clean up all the dirt (states 7 and 8). If the environment is observable, deterministic, 
and completely known, then the problem is trivially solvable by any of the algorithms we 
have described. For example, if the initial state is 5, then the action sequence 
 [Right,Suck] 
will reach a goal state, 8. The remainder of this section deals with the sensorless and contin- 
gency versions of the problem. Exploration problems are covered in Section 4.5, adversarial 
problems in Chapter 6. 
Sensorless problems 
Suppose that the vacuum agent knows all the effects of its actions, but has no sensors. Then 
it knows only that its initial state is one of the set 
{1,2,3,4,5,6,7,8). One might suppose 
that the agent's predicament is hopeless, but in fact it can do quite well. Because it knows 
what its actions do, it can, for example, calculate that the action Right will cause it to be in 
one of the states 
{2,4,6,8), and the action sequence 
[Right,Suck] will always end up in one 
of the states {4,8}. Finally, the sequence 
 [Right,Suck,Left,Suck] is guaranteed to reach the 
COERCION goal state 7 no matter what the start state. We say that the agent can coerce the world into 
state 7, even when it doesn't know where it started. To summarize: when the world is not 
fully observable, the agent must reason about sets of states that it might get to, rather than 
BELIEF STATE single states. We call each such set of states a belief state, representing the agent's current 
belief about the possible physical states it might be in. (In a fully observable environment, 
each belief state contains one physical state.)

## [trang 114]

Section 3.6. Searching with Partial Information 85 
Figure 3.21 The reachable portion of the belief state space for the deterministic, 'sensor- 
less vacuum world. Each shaded box corresponds to a single belief state. At any given point, 
the agent is in a particular belief state but does not know which physical state it is in. The 
initial belief state (complete ignorance) is the top center box. Actions are represented by 
labeled arcs. Self-loops are omitted for clarity. 
To solve sensorless problems, we search in the space of belief states rather than physical 
states. The initial state is a belief state, and each action maps from a belief state to another 
belief state. An action is applied to a belief state by unioning the results of applying the 
action to each physical state in the belief state. A path now connects several belief states, 
and a solution is now a path that leads to a belief state, all of whose members are goal states. 
Figure 3.21 shows the reachable belief-state space for the deterministic, sensorless vacuum 
world. There are only 12 reachable belief states, but the entire belief state space contains 
every possible set of physical states, i.e., 
 28 = 256 belief states. In general, if the physical 
state space has S states, the belief state space has 2' belief states. 
Our discussion of sensorless problems so far has assumed deterministic actions, but the 
analysis is essentially un~changed if the environment is nondeterministic-that is, if actions 
may have several possible outcomes. The reason is that, in the absence of sensors, the agent

## [trang 115]

86 Chapter 3. Solving Problems by Searching 
CONTINGENCY 
PROBLEM 
has no way to tell which outcome actually occurred, so the various possible outcomes are 
just additional physical states in the successor belief state. For example, suppose the environ- 
ment obeys Murphy's Law: the so-called Suck action sometimes deposits dirt on the carpet 
but only if there is no dirt there 
already.6 Then, if Suck is applied in physical state 4 (see 
Figure 3.20), there are two possible outcomes: states 2 and 4. Applied to the initial belief 
state, 
 {1,2,3,4,5,6,7,8), Suck now leads to the belief state that is the union of the out- 
come sets for the eight physical states. Calculating this, we find that the new belief state is 
{1,2,3,4,5,6,7,8). So, for a sensorless agent in the Murphy's Law world, the Suck action 
leaves the belief state unchanged! In fact, the problem is unsolvable. (See Exercise 3.18.) In- 
tuitively, the reason is that the agent cannot tell whether the current square is dirty and hence 
cannot tell whether the Suck action will clean it up or create more dirt. 
Contingency problems 
When the environment is such that the agent can obtain new information from its sensors 
after acting, the agent faces a contingency problem. The solution to a contingency problem 
often takes the form of a tree, where each branch may be selected depending on the percepts 
received up to that point in the tree. For example, suppose that the agent is in the Murphy's 
Law world and that it has a position sensor and a local dirt sensor, but no sensor capable of 
detecting dirt in other squares. Thus, the percept [L, Dirty] means that the agent is in one of 
the states {1,3). The agent might formulate the action sequence [Suck, Right, Suck]. Suclung 
would change the state to one of {5,7), and moving right would then change the state to one 
of {6,8). Executing the final Suck action in state 6 takes us to state 8, a goal, but executing it 
in state 8 might take us back to state 6 (by Murphy's Law), in which case the plan fails. 
By examining the belief-state space for this version of the problem, it can easily be 
determined that no fixed action sequence guarantees a solution to this problem. There is, 
however, a solution if we don't insist on aJixed action sequence: 
[Suck, Right, 
if[R,Dirtyj then Suck] 
This extends the space of solutions to include the possibility of selecting actions based on 
contingencies arising during execution. Many problems in the real, physical world are con- 
tingency problems, because exact prediction is impossible. For this reason, many people keep 
their eyes open while walking around or driving. 
Contingency problems sometimes allow purely sequential solutions. For example, con- 
sider a fully observable Murphy's Law world. Contingencies arise if the agent performs a 
Suck action in a clean square, because dirt might or might not be deposited in the square. 
As long as the agent never does this, no contingencies arise and there is a sequential solution 
from every initial state (Exercise 3.18). 
The algorithms for contingency problems are more complex than the standard search 
algorithms in this chapter; they are covered in Chapter 12. Contingency problems also lend 
themselves to a somewhat different agent design, in which the agent can act before it has 
found a guaranteed plan. This is useful because rather than considering in advance every 
We assume that most readers face similar problems and can sympathize with our agent. We apologize to 
owners of modem, efficient home appliances who cannot take advantage of this pedagogical device.

## [trang 116]

Section 3.7. Summary 87 
possible contingency that might arise during execution, it is often better to start acting and 
see which contingencies do arise. The agent can then continue to solve the problem, taking 
INTERLEAVING into account the additional information. This type of interleaving of search and execution is 
also useful for exploration problems (see Section 4.5) and for game playing (see Chapter 6). 
This chapter has introduced methods that an agent can use to select actions in environments 
that are deterministic, observable, static, and completely known. In such cases, the: agent can 
construct sequences of actions that achieve its goals; this process is called search. 
Before an agent can start searching for solutions, it must formulate a goal and then use 
the goal to formulate a problem. 
A problem consists of four parts: the initial state, a set of actions, a goal test function, 
and a path cost function. The environment of the problem is represented by a state 
space. A path through the state space from the initial state to a goal state is a solution. 
A single, general TREE-SEARCH algorithm can be used to solve any problem; specific 
variants of the algorithm embody different strategies. 
Search algorithms are judged on the basis of completeness, optimality, time complex- 
ity, and space complexity. Complexity depends on b, the branching factor in the state 
space, and d, the depth of the shallowest solution. 
Breadth-first search selects the shallowest unexpanded node in the search tree for 
expansion. It is complete, optimal for unit step costs, and has time and space complexity 
of 
 O(bd+l). The space complexity makes it impractical in most cases. Uniform-cost 
search is similar to breadth-first search but expands the node with lowest path cost, 
g(n). It is complete and optimal if the cost of each step exceeds some positive bound E. 
Depth-first search selects the deepest unexpanded node in the search tree for expan- 
sion. It is neither complete nor optimal, and has time complexity of O(bm) and space 
complexity of O(bm), where m is the maximum depth of any path in the state space. 
Depth-limited search imposes a fixed depth limit on a depth-first search. 
Iterative deepening search calls depth-limited search with increasing limits until a 
goal is found. It is complete, optimal for unit step costs, and has time complexity of 
0 (bd) and space complexity of 0 (bd) . 
Bidirectional search can enormously reduce time complexity, but it is not always ap- 
plicable and may require too much space. 
When the state space is a graph rather than a tree, it can pay off to check for repeated 
states in the search tree. The GRAPH-SEARCH algorithm eliminates all duplicate states. 
When the environment is partially observable, the agent can apply search algorithms in 
the space of belief states, or sets of possible states that the agent might be in. In some 
cases, a single solution sequence can be constructed; in other. cases, the agent needs a 
contingency plan to handle unknown circumstances that may arise.

## [trang 117]

8 8 Chapter 3. Solving Problems by Searching 
- 
 -- 
 - 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
Most of the state-space search problems analyzed in this chapter have a long history in the 
literature and are less trivial than they might seem. The missionaries and cannibals prob- 
lem used in Exercise 3.9 was analyzed in detail by Amarel (1968). It had been considered 
earlier in A1 by Simon and Newel1 (1961), and in operations research by Bellman and Drey- 
fus (1962). Studies such as these and Newel1 and Simon's work on the Logic Theorist (1957) 
and GPS (1961) led to the establishment of search algorithms as the primary weapons in the 
armory of 1960s A1 researchers and to the establishment of problem solving as the canonical 
A1 task. Unfortunately, very little work was done on the automation of the problem formu- 
lation step. A more recent treatment of problem representation and abstraction, including 
A1 programs that themselves perform these tasks (in part), is in Knoblock (1990). 
The 8-puzzle is a smaller cousin of the 15-puzzle, which was invented by the famous 
American game designer Sam Loyd (1959) in the 1870s. The 15-puzzle quickly achieved 
immense popularity in the United States, comparable to the more recent sensation caused by 
Rubik's Cube. It also quickly attracted the attention of mathematicians (Johnson and Story, 
1879; Tait, 1880). The editors of the American Journal of Mathematics stated "The '15' 
puzzle for the last few weeks has been prominently before the American public, and may 
safely be said to have engaged the attention of nine out of ten persons of both sexes and all 
ages and conditions of the community. But this would not have weighed with the editors to 
induce them to insert articles upon such a subject in the American Journal 
ofMathematics, but 
for the fact that . . ." (there follows a summary of the mathematical interest of the 15-puzzle). 
An exhaustive analysis of the 8-puzzle was carried out with computer aid by Schofield (1967). 
Ratner and Warmuth (1986) showed that the general n x n version of the 15-puzzle belongs 
to the class of NP-complete problems. 
The 8-queens problem was first published anonymously in the German chess maga- 
zine Schach in 1848; it was later attributed to one Max Bezzel. It was republished in 1850 
and at that time drew the attention of the eminent mathematician Carl Friedrich Gauss, who 
attempted to enumerate all possible solutions, but found only 72. Nauck published all 92 
solutions later in 1850. Netto (1901) generalized the problem to n queens, and Abramson 
and Yung (1989) found an O(n) algorithm. 
Each of the real-world search problems listed in the chapter has been the subject of 
a good deal of research effort. Methods for selecting optimal airline flights remain propri- 
etary for the most part, but Carl de Marcken (personal communication) has shown that airline 
ticket pricing and restrictions have become so convoluted that the problem of selecting an 
optimal flight is formally undecidable. The traveling-salesperson problem is a standard com- 
binatorial problem in theoretical computer science (Lawler, 1985; Lawler et al., 1992). Karp 
(1972) proved the TSP to be NP-hard, but effective heuristic approximation methods were de- 
veloped (Lin and Kernighan, 1973). Arora (1998) devised a fully polynomial approximation 
scheme for Euclidean TSPs. VLSI layout methods are surveyed by Shahookar and Mazumder 
(1991), and many layout optimization papers appear in VLSI journals. Robotic navigation 
and assembly problems are discussed in Chapter 25.

## [trang 118]

Section 3.7. Summary 89 
Uninformed search algorithms for problem solving are a central topic of classical com- 
puter science (Horowitz and Sahni, 1978) and operations research (Dreyfus, 1969); Deo and 
Pang (1984) and Gallo and Pallottino (1988) give more recent surveys. Breadth-first search 
was formulated for solving mazes by Moore (1959). The method of dynamic program- 
ming (Bellman and Dreyfus, 1962), which systematically records solutions for all subprob- 
lems of increasing lengths, can be seen as a form of breadth-first search on graphs. The 
two-point shortest-path algorithm of Dijkstra (1959) is the origin of uniform-cost search. 
A version of iterative deepening designed to make efficient use of the chess clock was 
first used by Slate and Atkin (1977) in the CHESS 4.5 game-playing program, but the appli- 
cation to shortest path graph search is due to Korf (1985a). Bidirectional search, which was 
introduced by 
Pohl(1969, 1971), can also be very effective in some cases. 
Partially observable and nondeterministic environments have not been studied in great 
depth within the problem-solving approach. Some efficiency issues in belief-state search 
have been investigated by Genesereth and Nourbakhsh (1993). Koenig and Simmons (1998) 
studied robot navigation from an unknown initial position, and Erdmann and Mason (1988) 
studied the problem of robotic manipulation without sensors, using a continuou~s form of 
belief-state search. Contingency search has been studied within the planning subfield. (See 
Chapter 12.) For the most part, planning and acting with uncertain information have been 
handled using the tools of probability and decision theory (see Chapter 17). 
The textbooks by Nilsson (1971, 1980) are good general sources of information about 
classical search algorithms. A comprehensive and more up-to-date survey can be found 
in Korf (1988). Papers about new search algorithms-which, remarkably, continue to be 
discovered-appear in journals such as Artijicial Intelligence. 
3.1 Define in your own words the following terms: state, state space, search tree, search 
node, goal, action, successor function, and branching factor. 
3.2 Explain why problem formulation must follow goal formulation. 
3.3 Suppose that LEGAL-ACTIONS(~) denotes the set of actions that are legal in state s, 
and 
 RESULT(^, s) denotes the state that results from performing a legal action a i~n state s. 
Define SUCCESSOR-FN in terms of LEGAL-ACTIONS and RESULT, and vice versa. 
3.4 Show that the 8-puzzle states are divided into two disjoint sets, such that n'o state in 
one set can be transformed into a state in the other set by any number of moves. (~Yint: See 
Berlekamp et al. (1982).) Devise a procedure that will tell you which class a given state is in, 
and explain why this is a good thing to have for generating random states. 
3.5 Consider the n-queens problem using the "efficient" incremental formulation given on 
page 67. Explain why the state space size is at least 
$'% and estimate the largest n for which 
exhaustive exploration is feasible. (Hint: Derive a lower bound on the branching factor by 
considering the maximum number of squares that a queen can attack in any column.)

## [trang 119]

90 Chapter 3. Solving Problems by Searching 
3.6 Does a finite state space always lead to a finite search tree? How about a finite state 
space that is a tree? Can you be more precise about what types of state spaces always lead to 
finite search trees? (Adapted from Bender, 1996.) 
3.7 Give the initial state, goal test, successor function, and cost function for each of the 
following. Choose a formulation that is precise enough to be implemented. 
a. You have to color a planar map using only four colors, in such a way that no two 
adjacent regions have the same color. 
b. A 3-foot-tall monkey is in a room where some bananas are suspended from the 8-foot 
ceiling. He would like to get the bananas. The room contains two stackable, movable, 
climbable 3-foot-high crates. 
c. You have a program that outputs the message "illegal input record" when fed a certain 
file of input records. You know that processing of each record is independent of the 
other records. You want to discover what record is illegal. 
d. You have three jugs, measuring 12 gallons, 8 gallons, and 3 gallons, and a water faucet. 
You can fill the jugs up or empty them out from one to another or onto the ground. You 
need to measure out exactly one gallon. 
3.8 Consider a state space where the start state is number 1 and the successor function for 
state n returns two states, numbers 2n and 2n + 1. 
a. Draw the portion of the state space for states 1 to 15. 
b. Suppose the goal state is 11. List the order in which nodes will be visited for breadth- 
first search, depth-limited search with limit 3, and iterative deepening search. 
c. Would bidirectional search be appropriate for this problem? If so, describe in detail 
how it would work. 
d. What is the branching factor in each direction of the bidirectional search? 
e. Does the answer to (c) suggest a reformulation of the problem that would allow you to 
solve the problem of getting from state 1 to a given goal state with almost no search? 
/gasjEp 3.9 The missionaries and cannibals problem is usually stated as follows. Three mission- aries and three cannibals are on one side of a river, along with a boat that can hold one or two 
people. Find a way to get everyone to the other side, without ever leaving a group of rnis- 
sionaries in one place outnumbered by the cannibals in that place. This problem is famous in 
A1 because it was the subject of the first paper that approached problem formulation from an 
analytical viewpoint (Amarel, 1968). 
a. Formulate the problem precisely, making only those distinctions necessary to ensure a 
valid solution. Draw a diagram of the complete state space. 
b. Implement and solve the problem optimally using an appropriate search algorithm. Is it 
a good idea to check for repeated states? 
c. Why do you think people have a hard time solving this puzzle, given that the state space 
is so simple?

## [trang 120]

Section3.7. Summary 91 
IgigigF 3.10 Implement two versions of the successor function for the 8-puzzle: one that generates all the successors at once by copying and editing the 8-puzzle data structure, and one that 
generates one new successor each time it is called and works by modifying the parent state 
directly (and undoing the modifications as needed). Write versions of iterative deepening 
depth-first search that use these functions and compare their performance. 
I-ggEp 3.11 On page 79, we mentioned iterative lengthening search, an iterative analog of uni- form cost search. The idea is to use increasing limits on path cost. If a node is generated 
whose path cost exceeds the current limit, it is immediately discarded. For each new itera- 
tion, the limit is set to the lowest path cost of any node discarded in the previous iteration. 
a. Show that this algorithm is optimal for general path costs. 
b. Consider a uniform tree with branching factor b, solution depth d, and unit step costs. 
How many iterations will iterative lengthening require? 
c. Now consider step costs drawn from the continuous range [O,l] with a minimum posi- 
tive cost E. How many iterations are required in the worst case? 
d. Implement the algorithm and apply it to instances of the 8-puzzle and traveling sales- 
person problems. Compare the algorithm's performance to that of uniform-cost search, 
and comment on your results. 
3.12 Prove that uniform-cost search and breadth-first search with constant step costs are 
optimal when used with the GRAPH-SEARCH algorithm. Show a state space with varying step 
costs in which GRAPH-SEARCH using iterative deepening finds a suboptimal solutj~on. 
3.13 Describe a state space in which iterative deepening search performs much worse than 
depth-first search (for example, O(n2) vs. O(n)). 
\jfEiJEp 3.14 Write a program that will take as input two Web page URLs and find a path of links from one to the other. What is an appropriate search strategy? Is bidirectional search a good 
idea? Could a search engine be used to implement a predecessor function? 
= 3.15 Consider the problem of finding the shortest path between two points on a plane that has convex polygonal obstacles as shown in Figure 3.22. Ths is an idealization of the problem 
that a robot has to solve to navigate its way around a crowded environment. 
a. Suppose the state space consists of all positions (x, y) in the plane. How many states 
are there? How many paths are there to the goal? 
b. Explain briefly why the shortest path from one polygon vertex to any other in the scene 
must consist of straight-line segments joining some of the vertices of the polygons. 
Define a good state space now. How large is this state space? 
c. Define the necessary functions to implement the search problem, including a successor 
function that takes a vertex as input and returns the set of vertices that can be reached in 
a straight line from the given vertex. (Do not forget the neighbors on the same polygon.) 
Use the straight-line distance for the heuristic function. 
d. Apply one or more of the algorithms in this chapter to solve a range of problems in the 
domain, and comment on their performance.

## [trang 121]

92 Chapter 3. Solving Problems by Searching 
Figure 3.22 A scene with polygonal obstacles. 
3.16 We can turn the navigation problem in Exercise 3.15 into an environment as follows: 
The percept will be a list of the positions, relative to the agent, of the visible vertices. 
The percept does not include the position of the robot! The robot must learn its own po- 
sition from the map; for now, you can assume that each location has a different "view." 
Each action will be a vector describing a straight-line path to follow. If the path is 
unobstructed, the action succeeds; otherwise, the robot stops at the point where its path 
first intersects an obstacle. If the agent returns a zero motion vector and is at the goal 
(which is fixed and known), then the environment should teleport the agent to a random 
location (not inside an obstacle). 
a The performance measure charges the agent 1 point for each unit of distance traversed 
and awards 1000 points each time the goal is reached. 
a. Implement this environment and a problem-solving agent for it. The agent will need 
to formulate a new problem after each teleportation, which will involve discovering its 
current location. 
b. Document your agent's performance (by having the agent generate suitable commentary 
as it moves around) and report its performance over 100 episodes. 
c. Modify the environment so that 30% of the time the agent ends up at an unintended 
destination (chosen randomly from the other visible vertices if any, otherwise no move 
at all). This is a crude model of the motion errors of a real robot. Modify the agent 
so that when such an error is detected, it finds out where it is and then constructs a 
plan to get back to where it was and resume the old plan. Remember that sometimes 
getting back to where it was might also fail! Show an example of the agent successfully 
overcoming two successive motion errors and still reaching the goal. 
d. Now try two different recovery schemes after an error: (1) Head for the closest vertex 
on the original route; and (2) replan a route to the goal from the new location. Compare 
the performance of the three recovery schemes. Would the inclusion of search costs 
affect the comparison?

## [trang 122]

Section 3.7. Summary 93 
e. Now suppose that there are locations from which the view is identical. (For example, 
suppose the world is a grid with square obstacles.) What kind of problem does the agent 
now face? What do solutions look like? 
3.17 On page 62, we said that we would not consider problems with negative path costs. In 
this exercise, we explore this in more depth. 
a. Suppose that actions can have arbitrarily large negative costs; explain why 
this possi- 
bility would force any optimal algorithm to explore the entire state space. 
b. Does it help if we insist that step costs must be greater than or equal to some negative 
constant c? Consider both trees and graphs. 
c. Suppose that there is a set of operators that form a loop, so that executing the set in some 
order results in no net change to the state. If all of these operators have neg<ative cost, 
what does this imply about the optimal behavior for an agent in such an environment? 
d. One can easily imagine operators with high negative cost, even in domai~~s such as 
route finding. For example, some stretches of road might have such beautiful scenery 
as to far outweigh the normal costs in terms of time and fuel. Explain, in precise terms, 
within the context 
(of state-space search, why humans do not drive round scenic loops 
indefinitely, and explain how to define the state space and operators for route ,finding so 
that artificial agents can also avoid looping. 
e. Can you think of a real domain in which step costs are such as to cause looping? 
3.18 Consider the sensorless, two-location vacuum world under Murphy's Law. Draw the 
belief state space reachable from the initial belief state 
{1,2,3,4,5,6,7,8), and explain why 
the problem is unsolvable. Show also that if the world is fully observable then .there is a 
solution sequence for each possible initial state. 
\--* 3.19 Consider the vacuum-world problem defined in Figure 2.2. 
a. Which of the algorithms defined in this chapter would be appropriate for this problem? 
Should the algorithm check for repeated states? 
b. Apply your chosen algorithm to compute an optimal sequence of actions for a 3 x 3 
world whose initial state has dirt in the three top squares and the agent in the center. 
c. Construct a search agent for the vacuum world, and evaluate its performance in a set of 
3 x 3 worlds with probability 0.2 of dirt in each square. Include the search co!;t as well 
as path cost in the performance measure, using a reasonable exchange rate. 
d. Compare your best search agent with a simple randomized reflex agent that sucks if 
there is dirt and otherwise moves randomly. 
e. Consider what would happen if the world were enlarged to n x n. How does the per- 
formance of the search agent and of the reflex agent vary with n?
