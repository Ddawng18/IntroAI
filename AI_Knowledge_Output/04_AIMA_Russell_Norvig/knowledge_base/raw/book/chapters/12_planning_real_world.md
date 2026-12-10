---
source: AIMA 2nd edition PDF
pdf_pages: 446-490
book_pages: 417-461
section: Chapter 12. Planning and Acting in the Real World (book p.417)
---

# Chapter 12. Planning and Acting in the Real World (book p.417)

> Trích xuất thô từ PDF gốc, trang PDF 446–490 (trang sách 417–461). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 446]

PLANNING AND ACTING 
1 
2 
 IN THE REAL WORLD 
In which we see how more expressive representations and more interactive agent 
architectures lead to planners that are useful in 
the real world. 
The previous chapter introduced the most basic conc~epts, representations, and algo- 
rithms for planning. Planners that are are used in the real world for tasks such as scheduling 
Hubble Space Telescope observations, operating factories, and handling the logistics for mil- 
itary campaigns are more complex; they extend the ba.sics in terms both of the representation 
language and of the way the planner interacts with the e:nviroiiment. This chapter shows how. 
Section 12.1 describes planning and scheduling with 
time and resource constraints, and Sec- 
tion 12.2 describes planning with predefined subplans. Sections 12.3 to 12.6 present a series 
of agent architectures designed to deal with uncertain environments. Section 12.7 shows how 
to plan when the environment contains other agents. 
12.1 TIME, SCHEDULES, AND RESOURCES 
 -- 
The STRIPS representation talks about what actions do, but, because the representation is 
based on situation calculus, it cannot talk about how long an action takes or even about when 
an action occurs, except to say that it is before or after another action. For some domains, 
we would like to talk about when actions begin and end. For example, in the cargo delivery 
domain, we might like to know when the plane carrying some cargo will arrive, not just that 
it will arrive when it is done flying. 
JOB SHOP 
SCHEDULING Time is of the essence in the general family of 
appllications called job shop scheduling. 
Such tasks require completing a set of jobs, each of whi.ch consists of a sequence of actions, 
where each action has a given duration and might require some resources. The problem is to 
determine a schedule that minimizes the total time required 
to complete all the jobs, while 
respecting the resource constraints. 
An example of a job shop scheduling problem is given in Figure 12.1. This is a highly 
simplified automobile assembly problem. There are two jobs: assembling cars C1 and C2. 
Each job consists of three actions: adding the engine, adding the wheels, and inspecting the

## [trang 447]

418 Chapter 12. Planning and Acting in the Real World 
1 Init ( Chassis (C1) A Chassis (Cz) 
A Engine (El, Cl ,30) A Engine (E2, 
C2,60) 
I A 
 Wheels(Wl, Cl, 30) A 
 Wheels(W2, C2, 15)) 
Goal (Done (C1) 
A Done (C2)) 
Action(AddEngine (e, c), 
PRECOND: 
Engine(e, c, d) A Chassis (c) A 
1 
EngineIn(c) , 
EFFECT: 
EngineIn(c) A 
 Duration(d)) 
Action(Add Wheels (w , c) , 
PRECOND: Wheels (w , c, d) A Chassis (c) A EngineIn (c) , 
EFFECT: 
WheelsOn(c) A 
 Duration(d)) 
Action(Inspect (c), PRECOND: 
EngineIn(c) A 
 WheelsOn(c) A Chassis (c) 
: 
EFFECT: Done (c) A Duration (lo)) 
Figure 12.1 A job shop scheduling problem for assembling two cars. The notation 
Duration(d) means that an action takes d minutes to execute. 
 Engine(E1, CI, 60) means 
that 
El is an engine that fits into chassis C1 and takes 60 minutes to install. 
results. The engine must be put in first (because having the front wheels on would inhibit 
access to the engine compartment) and of course the inspection must be done last. 
The problem in Figure 12.1 can be solved by any of the planners we have already seen. 
Figure 12.2 (if you ignore the numbers) shows the solution that the partial-order planner POP 
would come up with. To make this a scheduling problem rather than a planning problem, we 
must now determine when each action should begin and end, based on the durations of actions 
as well as their ordering. The notation 
Duration(d) in the effect of an action (where d must 
be bound to a number) means that the action takes d minutes to complete. 
Given a partial ordering of actions with durations, as in Figure 12.2, we can apply the 
CR'TrCALPATH METHOD critical path method (CPM) to determine the possible start and end times of each action. 
A path through a partial-order plan is a linearly ordered sequence of actions beginning with 
Start and ending with Finish. (For example, there are two paths in the partial-order plan in 
Figure 12.2.) 
CRITICAL PATH The critical path is that path whose total duration is longest; the path is "critical" 
because it determines the duration of the entire plan-shortening other paths doesn't shorten 
the plan as a whole, but delaying the start of any action on the critical path slows down the 
whole plan. In the figure, the critical path is shown with bold lines. To complete the whole 
plan in the minimal total time, the actions on the critical path must be executed with no delay 
between them. Actions that are off the critical path have some leeway-a window of time 
in which they can be executed. The window is specified in terms of an earliest possible start 
SLACK time, ES, and a latest possible start time, LS. The quantity LS - ES is known as the slack of 
an action. We can see in Figure 12.2 that the whole plan will take 85 minutes, that each action 
on the critical path has 0 slack (this will always be the case) and that each of the actions in 
the assembly of C1 have a 15-minute window in which they can be started. Together the ES 
SCHEDULE and LS times for all the actions constitute a schedule for the problem.

## [trang 448]

Section 12.1. Time. Schedules. and Resources 419 
- 
30 30 
[O,Ol 
Start Finish 
Addwheels2 Inspect2 
- --- 
Figure 12.2 A solution to the job shop scheduling problem from Figure 12.1. At the top, 
the solution is given as a partial-order plan. The duration of each action is given at the bottom 
of each rectangle, with the earliest and latest start time listed as [ES, LS] in the upper left. 
The difference between these two numbers is the slack of an action; actions with zero slack 
are on the critical path, shown with bold arrows. At the bottom of the figure, the same solution 
is shown as a timeline. Grey rectangles represent time ilntervals during which an action may 
be executed, provided that the ordering constraints are respected. The unoccupied portion of 
a gray rectangle indicates the slack. 
The following formulas serve as a definition for ES and LS and also as the outline of a 
dynamic programming algorithm to compute them: 
The idea is that we start by assigning 
 ES(Start) to be 0. Then as soon as we get an action 
B such that all the actions that come immediately before B have ES values assigned, we 
set ES(B) to be the maximum of the earliest finish times of those immediately preceding 
actions, where the earliest finish time of an action is defined as the earliest start time plus the 
duration. This process repeats until every action has been assigned an ES value. The LS 
values are computed in a similar manner, working backwards from the Finish action. The 
details are left as an exercise. 
The complexity of the critical path algorithm is 
just 
 O(Nb), where N is the number 
of actions and b is the maximum branching factor into or out of an action. (To see this,

## [trang 449]

420 Chapter 12. Planning and Acting in the Real World 
note that the LS and ES computations are done once for each action, and each computation 
iterates over at most b other actions.) Therefore, the problem of finding a minimum-duration 
schedule, given a partial ordering on the actions, is quite easy to solve. 
Scheduling with resource constraints 
RESOURCES Real scheduling problems are complicated by the presence of constraints on resources. For 
example, adding an engine to a car requires an engine hoist. If there is only one hoist, then we 
cannot simultaneously add engine 
El to car C1 and engine E2 to car Cz; hence, the schedule 
shown in Figure 12.2 would be infeasible. The engine hoist is an example of a reusable 
REUSABLE 
RESOURCE resource-a resource that is "occupied" during the action but that becomes available again 
when the action is finished. Notice that reusable resources cannot be handled in our standard 
description of actions in terms of preconditions and effects, because the amount of resource 
available is unchanged after the action is completed.' For this reason, we augment our repre- 
sentation to include a field of the form RESOURCE: R(k), which means that k units of resource 
R are required by the action. The resource requirement is both a prerequisite-the action can- 
not be performed if the resource is unavailable-and a temporary effect, in the sense that the 
availability of resource r is reduced by k for the duration of the action. Figure 12.3 shows 
how to extend the engine assembly problem to include three resources: an engine hoist for 
installing engines, a wheel station for putting on the wheels, and two inspectors. Figure 12.4 
shows the solution with the fastest completion time, 115 minutes. This is longer than the 85 
minutes required for a schedule without resource constraints. Notice that there is no time at 
which both inspectors are required, so we can immediately move one of our two inspectors 
to a more productive position. 
The representation of resources as numerical quantities, such as Inspectors (2), rather 
than as named entities, such as 
 Inspector(Il) and 
 Inspector(12), is an example of a very 
AGGREGATION general technique called aggregation. The central idea of aggregation is to group individual 
objects into quantities when the objects are all indistinguishable with respect to the purpose 
at hand. In our assembly problem, it does not matter which inspector inspects the car, so there 
is no need to make the distinction. (The same idea works in the missionaries-and-cannibals 
problem in Exercise 3.9.) Aggregation is essential for reducing complexity. Consider what 
happens when a schedule is proposed that has 10 concurrent Inspect actions but only 9 in- 
spectors are available. With inspectors represented as quantities, a failure is detected imme- 
diately and the algorithm backtracks to try another schedule. With inspectors represented as 
individuals, the algorithm backtracks to try all 
 lo! ways of assigning inspectors to Inspect 
actions, to no avail. 
Despite their advantages, resource constraints make scheduling problems more compli- 
cated by introducing additional interactions among actions. Whereas unconstrained schedul- 
ing using the critical-path method is easy, finding a resource-constrained schedule with the 
earliest possible completion time is NP-hard. This complexity is often seen in practice as 
well as in theory. A challenge problem posed in 1963-to find the optimal schedule for a 
In contrast, consumable resources, such as screws for assembling the engine, can be handled within the 
standard framework; see Exercise 12.2.

## [trang 450]

Section 12.1. Time, Schedules, and Resources 42 1 
Init (Chassis (C1) A 
 Chassis(C2) 
A 
Engine(E, C1, 30) A 
Engine(E2, 
C2,60! 
A 
 Wheels(W1, Cl, 30) A 
 Wheels(W2, Cz, 15) 
A 
EngineHoists(1) A 
 WheelStations(1) A 
Jnspectors(2)) 
Goal(Done(C1) A 
 Done(C2)) 
Action(AddEngine(e, c), 
PR~~0~D:Engine(e, c, d) A 
 Chassis(c) A 
1 
EngineIn(c), 
EFFECT:E?L~~~~I~(C) A 
Duration(d) , 
R~S0~~~~:EngineHoisCs (1)) 
Aetion(Add 
Wheels(w, c), 
PRECOND: 
Wheels(w, c, d) A 
 Chassis(c) A 
 Engin,eIn(c), 
EFFECT: 
WheelsOn(c) A 
Duration(d), 
RESOURCE: 
WheelStations(1)) 
Action(Inspect (c), 
PR~C0~~:EngzneIn(c) A 
 WheelsOn(c), 
E~l?EcT:Done(c) A 
Duration(l0) , 
R~S0~1~C~:Inspectors (1)) 
Figure 12.3 Job shop scheduling problem for assembling two cars, with resources. The 
available resources are one engine assembly station, one wheel assembly station, and two 
inspectors. The notation RESOURCE:?- means that the resource r is used during execution of 
an action, but becomes free again when the action is complete. 
Figure 12.4 A solution to the job shop scheduling problem with resources from Fig- 
ure 12.3. The left-hand margin lists the three resources, and actions are shown aligned 
horizontally with the resources they consume. There are two possible schedules, depend- 
ing on which assembly uses the engine station first; we've shown the optimal solution, which 
takes 1 15 minutes. 
problem involving just 10 machines and 10 jobs of 100 actiolns each-went unsolved for 23 
years (Lawler et al., 1993). Many approaches have been tried, including branch-and-bound, 
simulated annealing, tabu search, constraint satisfaction, and other techniques from Part 11. 
MINIMUM SLACK One simple but popular heuristic is the minimum slack algolrithm. It schedules actions in a 
greedy fashion. On each iteration, it considers the unscheduled actions that have had all their 
predecessors scheduled and schedules the one with the least slack for the earliest possible 
start. It then updates the ES and LS times for each affected action and repeats. The heuristic

## [trang 451]

422 Chapter 12. Planning and Acting in the Real World 
is based on the same principle as the most-constrained-variable heuristic in constraint satis- 
faction. It often works well in practice, but for our assembly problem it yields a 130-minute 
solution, not the 115-minute solution of Figure 12.4. 
The approach we have taken in this section is "plan first, schedule later": that is, we 
divided the overall problem into a planning phase in which actions are selected and partially 
ordered to meet the goals of the problem, and a later scheduling phase, in which temporal in- 
formation is added to the plan to ensure that it meets resource and deadline constraints. This 
approach is common in real-world manufacturing and logistical settings, where the planning 
phase is often performed by human experts. When there are severe resource constraints, how- 
ever, it could be that some legal plans will lead to much better schedules than others. In that 
case, it makes sense to integrate planning and scheduling by taking into account durations and 
overlaps during the construction of a partial-order plan. Several of the planning algorithms in 
Chapter 11 can be augmented to handle this information. For example, partial-order planners 
can detect resource constraint violations in much the same way that they detect conflicts with 
causal links. Heuristics can be modified to estimate the total completion time of a plan, rather 
than just the total cost of the actions. This is currently an active area of research. 
fN One of the most pervasive ideas for dealing with complexity is hierarchical decomposition. 
Complex software is created from a hierarchy of subroutines or object classes, armies operate 
as a hierarchy of units, governments and corporations have hierarchies of departments, sub- 
sidiaries, and branch offices. The key benefit of hierarchical structure is that, at each level of 
the hierarchy, a computational task, military mission, or administrative function is reduced to 
a small number of activities at the next lower level, so that the computational cost of finding 
the correct way to arrange those activities for the current problem is small. Nonhierarchical 
methods, on the other hand, reduce a task to a large number of individual actions; for large- 
scale problems, this is completely impractical. In the best case-when high-level solutions 
always turn out to have satisfactory low-level implementations-hierarchical methods can 
result in linear-time instead of exponential-time planning algorithms. 
HIERARCHICAL TASK 
NETWORK This section describes a planning method based on hierarchical task networks or 
HTNs. The approach we take combines ideas from both partial-order planning (Section 1 1.3) 
and the area known as "HTN planning." In HTN planning, the initial plan, which describes 
the problem, is viewed as a very high-level description of what is to be done-for exam- 
ACTION 
DECOMPOSITION ple, building a house. Plans are refined by applying action decompositions. Each action 
decomposition reduces a high-level action to a partially ordered set of lower-level actions. 
Action decompositions, therefore, embody knowledge about how to implement actions. For 
example, building a house might be reduced to obtaining a permit, hiring a contractor, doing 
the construction, and paying the contractor. (Figure 12.5 shows such a decomposition.) The 
PRIMITIVE ACTION process continues until only primitive actions remain in the plan. Typically, the primitive 
actions will be actions that the agent can execute automatically. For a general contractor,

## [trang 452]

Section 12.2. Hierarchical Task Network Planning 423 
"install landscaping
7
' might be primitive because it simply involves calling the landscaping 
contractor. For the landscaping contractor, actions such as '"plant rhododendrons here" might 
be considered primitive. 
In "pure" HTN planning, plans are generated only by successive action decomposi- 
tions. The HTN therefore views planning as a process of making ari activity description more 
concrete, rather than (as in the case of state-space and partial-order planning) a process of 
constructing an activity description, starting from the empty activity. It turns out that every 
STRIPS action description can be turned into an action decomposition (see Exercise 12.6), 
and that partial-order planning can be viewed as a special case of pure HTN planning. For 
certain tasks, however--especially "novel" conjunctive goals-the pure HTN viewpoint is 
rather unnatural, and we prefer to take a hybrid approach in which action decompositions are 
used as plan refinements in partial-order planning, in addition to the standard operations of 
establishing an open condition and resolving conflicts by adding ordering constraints. (View- 
ing HTN planning as an extension of partial-order plainning has the additional advantage that 
we can use the same notational conventions instead of introducing a whole new set.) We be- 
gin by describing action decomposition in more detail. Then we explain how the partial-order 
planning algorithm must be modified to handle 
decornpositions, and finally we discuss issues 
of completeness, complexity, and practicality. 
Representing action decompositions 
PLAN LIBRARY General descriptions of action decomposition methods are stored in a plan library, from 
which they are extracted and instantiated to fit the nee~ds of 
the plan being constructed. Each 
method is an expression of the form 
 Decompose(a, d). This says that an action a can be 
decomposed into the plan d, which is represented as a partial-order plan, as described in 
Section 1 1.3. 
Building a house is a nice, concrete example, so we will use it to illustrate the concept 
of action decomposition. Figure 12.5 depicts one possible decomposition of the BwildHouse 
action into four lower-level actions. Figure 12.6 shows some of the action descriptions for the 
domain, as well as the decomposition for BuildHouse as it would appear in the plan library. 
There might be other possible decompositions in the lilbrary. 
The Start action of the decomposition supplies all those preconditions of actions in the 
EXTERNAL 
PRECoNolTloNs plan that are not supplied by other actions. We call these i.he external preconditions. In 
our example, the external preconditions of the 
deconnposition are Land and Mon,ey. Sim- 
EXTERNALEFFECT ilarly, the external effects, which are the preconditions of Finish, are all those effects of 
actions in the plan that are not negated by other actions. In 
our example, the external effects 
of BuildHouse are House and  money. Some HTN planners also distinguish between pri- 
PRIMARY EFFECT mary effects, such as House, and secondary effects, such as  money. Only primary effects 
SECONDARY EFFECT may be used to achieve goals, whereas both kinds of effects might cause conflicts with other 
actions; this can greatly reduce the search 
space.2 
It could also prevent the discovery of unexpected plans. For example, a person facing bankruptcy proceedings 
can eliminate all liquid assets (i.e., achieve  money) by buying or building a house. This plan is useful because 
current law precludes the seizure of a primary residence by creditors.

## [trang 453]

424 Chapter 12. Planning and Acting in the Real World 
land 
(1 House House 
1 decomposes to 
Get 
Permit 
Finish 
Hire 
Builder 
Figure 12.5 One possible decomposition for the BuildHouse action. 
Action(BuyLand, 
PRECOND:MO~~~, 
Ew~c~:Land A 
1 Money) 
Action(GetLoan, PRECOND: GoodCredit, 
EFFECT:M~~~~ A Mortgage) 
Action(BuildHouse, 
PRECOND:LU~~, 
EFFECT:HOUS~) 
Action( GetPermit, PRECOND: Land, EFFECT: Permit) 
Action(HireBuilder, EFFECT: Contract) 
Action(Construction, 
PREcoND:P~~~z~ A Contract, 
E~~EC~:HouseBuzlt A 
 7 Permit) 
Action(PayBuilder, 
P~Ec0~D:Money A HouseBuilt, 
EFFECT: 7 Money A House A 
 7 Contract) 
Decompose(BuildHouse, 
 STEPS: {S1 : GetPermit, S2 : HireBuilder, 
S3 : 
 Construction, S4 : 
 PayBuilder} 
ORDERINGS: {Start 
 3 SI 
3 S3 
+ S4 
3 Finish, Start 
3 S2 -: 
 5'31, 
LINKS: {Start 
La"d S1, Start 
 S4, 
s Permit 
s3, 
s2 GO-t s3, 
s3 Hou~Euilt 
s 1 ----t 4, 
7 Money Sq 
H~Finish, Sq 
 - Finish})) 
Figure 12.6 Action descriptions for the house-building problem and a detailed decompo- 
sition for the BuildHouse action. The descriptions adopt a simplified view of money and an 
optimistic view of builders. 
A decomposition should be a correct implementation of the action. A plan d imple- 
ments an action a correctly if d is a complete and consistent partial-order plan for the problem 
of achieving the effects of a given the preconditions of a. Obviously, a decomposition will 
be correct if it is the result of running a sound partial-order planner. 
A plan library could contain several decompositions for any given high-level action; 
for example, there might be another decomposition for BuildHouse that describes a process 
whereby the agent builds a house from rocks and turf with its own bare hands. Each de-

## [trang 454]

Section 12.2. Hierarchical Task Network Planning 425 
composition should be a correct plan, but it could have addlitional preconditions and effects 
beyond those stated in the high-level action description. For example, the decomposition for 
BuzldHouse in Figure 12.5 requires Money in addition to Land and has the effect  money. 
The self-build option, on the other hand, doesn't require money, but does require a ready 
supply of Rocks and Turf, and could result in a BadBack. 
Given that a high-level action, such as 
BuildHouse, 
may have several possible decom- 
positions, it is inevitable that its STRIPS action description will hide some of the preconditions 
and effects of those decompositions. The preconditions of the high-level action should be the 
intersection of the external preconditions of its 
decom~positions, and the effects should be the 
intersection of the external effects of the decompositions. Put another way, the high-level 
preconditions and effects are guaranteed to be a subset of the true preconditions and effects 
of every primitive implementation. 
Two other forms of information hiding should be noted. First, the high-level description 
INTERNALEFFECT completely ignores all internal effects of the decompositions. For example, our BuzldHouse 
decomposition has temporary internal effects Permit and 
 Ctmty-a~t.~ Second, the high-level 
description does not specify the intervals "inside" the activity during which the high-level 
preconditions and effects must hold. For example, thle Land precondition needs to be true 
(in our very approximate model) only until Getpermit is performed, and House is true only 
after 
PayBuilder is performed. 
Information hiding of this kind is essential if hierarchical planning is to reduce com- 
plexity; we need to be able to reason about high-level actions without worrying about myriad 
details of the implementations. There is, however, a price to pay. For example, conflicts might 
exist between internal conditions of one high-level action and internal actions of another, but 
these is no way to detect this from the high-level descriptions. This issue has significant 
implications for HTN planning algorithms. In a nutsh~ell, whereas primitive actions can be 
treated as point events by the planning algorithm, high-level actions have temporal extent 
within which all sorts of things can be going on. 
Modifying the planner for decompositions 
We now show how to modify POP to incorporate HTN planning. We do that by modifying 
the POP successor function (page 390) to allow decomposition methods to be applied to the 
current partial plan P. The new successor plans are formed by first selecting some nonprimi- 
tive action a' in P and then, for any 
Decompose(a, d) method from the plan library such that 
a and a' unify with substitution 8, replacing a' with d' = SUB ST(^, d). 
Figure 12.7 shows an example. At the top, there is a plan P for getting a house. The 
high-level action, a' = BuildHouse, is selected for decomposition. The decomposition d is 
selected from Figure 12.5, and BuildHouse is replaced by this decomposition. An additional 
step, GetLoan, is then introduced to resolve the new open condition, Money, that is created 
by the decomposition step. Replacing an action with its deconnposition is a bit like transplant 
surgery: we have to take the new subplan out of its packaging (the Start and 
Fin,islz steps), 
Constr~~ction negates the Permit, otherwise the same permit could be used to build many houses. Unfortu- 
nately, Construction does not terminate the Contract because we have to PayBuilder first.

## [trang 455]

426 Chapter 12. Planning and Acting in the Real World 
I 
(1 
Ions? Buy land 
I Land Build House 
* House 
Start 
 1 
Figure 12.7 Decomposition of a high-level action within an existing plan. The 
BuildHouse action is replaced by the decomposition from Figure 12.5. The external precon- 
dition Land is supplied by the existing causal link from BuyLand. The external precondition 
Money remains open after the decomposition step, so we add a new action, GetLoan. 
insert it, and hook everything up properly. There might be several ways to do this. To be 
more precise, we have for each possible decomposition d': 
1. First, the action a' is removed from P. Then, for each step s in the decomposition d', 
we need to choose an action to fill the role of s and add it to the plan. It can be either 
a new instantiation of s or an existing step 
sf from P that unifies with s. For example, 
the decomposition of a Make Wine action might suggest that we BuyLand; possibly, 
we can use the same BuyLand action that we already have in the plan. We call this 
SUBTASK SHARING subtask sharing. 
In Figure 12.7, there are no sharing opportunities, so new instances of the actions 
are created. Once the actions have been chosen, all the internal constraints from d' are 
copied over-for example, that Getpermit is ordered before Construction and that 
there is a causal link between these two steps supplying the Permit precondition of 
Construction. This completes the task of replacing a' with the instantiation of 
 dB. 
2. The next step is to hook up the ordering constraints for a' in the original plan to the 
steps in d'. First, consider an ordering constraint in P of the form B -i a'. How should 
B be ordered with respect to the steps in d'? The most obvious solution is that B should 
come before every step in d', and that can be achieved by replacing every constraint of 
the form Start + s in d' with a constraint B + s. On the other hand, this approach might 
be too strict! For example, BuyLand has to come before 
BuildHouse, but there is no 
need for BuyLand to come before HireBuilder in the expanded plan. Imposing an 
overly strict ordering might prevent some solutions from being found. Therefore, the 
best solution is for each ordering constraint to record the reason for the constraint; then, 
when a high-level action is expanded, the new ordering constraints can be as relaxed 
as possible, consistent with the reason for the original constraint. Exactly the same 
considerations apply when we are replacing constraints of the form a' 
 4 C.

## [trang 456]

Section 12.2. Hierarchical Task Network Planning 427 
3. The final step is to hook up causal links. If B -5 a' was a causal link in the original 
plan, replace it by a set of causal links from B to all 
the steps in 
dl with preconditions 
p that were supplied by the Start step in the decomposition d (i.e., to all the steps in d' 
for which p is an external precondition). In the example, the causal link BuyLand 
 L~d 
BuildHouse is replaced by the link BuyLand Permit. (The hloney precondition 
for 
 PayBuilder in the decomposition becomes an open condition, because no action 
in the original plan supplies Money to BuildHouse.) Similarly, for each causal link 
a' 
 5 C in the plan, replace it with a set of causal links to C from whichever step in 
dl supplies p to the Finish step in the decomposition d (i.e., from the step in 
dl that has 
p as an external effect). In the example, we replaice the: link BuildHouse 
 H3e Finish 
with the link 
PayBuilder 
H3 Finish. 
This completes the additions required for generating deconnpositions in the context of the 
POP 
planner.4 
Additional modifications to the POP algorithm are required because of the fact that 
high-level actions hide information about their final primitive implementations. In l~articular, 
the original POP algorithm backtracks with failure if the current plan contains an irresolvable 
conflict-that is, if an action conflicts with a causal lintk but cannot be ordered either before 
or after the link. (Figure 1 1.9 shows an example.) With high-level actions, on the other hand, 
apparently irresolvable conflicts can sometimes be resolved by decomposing the conflicting 
actions and interleaving their steps. An example is given in Figure 12.8. Thus, it may be 
the case that a complete and consistent primitive plan can be obtained by 
 decornposition 
even when no complete and consistent high-level plan exists. This possibility means that a 
complete HTN planner must forgo many pruning 
oppor~iunities that are available to a standard 
POP planner. Alternatively, we can prune anyway and hope that no solution is missed. 
Discussion 
Let's begin with the bad news: pure HTN planning (where the only allowable plan refinement 
is decomposition) is undecidable, even though the underlying state space isfinite! This might 
seem very depressing, since the point of HTN planning is to gain efficiency. The difficulty 
arises because action decompositions can be recursive-for example, going for a walk can 
be implemented by taking a step and then going for a walk-so HTN plans can be arbitrarily 
long. In particular, the shortest HTN solution could be arbitrarily long, so that there is no way 
to terminate the search after any fixed time. There are, however, at least three ways to look 
on the bright side: 
1. We can rule out recursion, which very few domains require. In that case, all HTN plans 
are of finite length and can be enumerated. 
2. We can bound the length of solutions we care about. B'ecause the state space is finite, 
a plan that has more steps than there are states in the state space must include a loop 
that visits the same state twice. We would lose littl'e by ruling out HTN solutions of this 
kind, and we would control the search. 
a There are some additional minor modifications required for handling conflict resolution with high-level ac- 
tions; the interested reader can consult the papers cited at the end of the chapter.

## [trang 457]

428 Chapter 12. Planning and Acting in the Real World 
Wafch HappHHe) 
Hair HappHSh 
- 
 - 
Watch 
Hair 
Finish 
(a) Initial Problem (b) Abstract Inconsistent Plan 
Watch 
 ~i~~ 
comb 
 Comb Wafch 
 ~~li~~~ 
7 Watch 
Owe( Watch) 
(On Credit) Happy(She) 
 Watch 1 Owe(Watch) 
Give Chain Deliver 
 ~~i~ 
Watch 
 (On Credit) Happy(He) 
 ~a: Hair , 
o~~(H~M 
- 
- 
- ---- 
- 
- 
- 
- 
- 
- 
Figure 12.8 The Gift of the Magi problem, taken from the 0. Henry story, shows an 
inconsistent abstract plan that nevertheless can be deconlposed into a consistent solution. 
Part (a) shows the problem: A poor couple has only two prized possessions-he a gold watch 
and she her beautiful long hair. Each plans to buy a present to make the other happy. He 
decides to trade his watch to buy a silver comb for her hair, and she decides to sell her hair to 
get a gold chain for his watch. In (b) the partial plan is inconsistent, because there is no way 
to order the "Give Comb" and "Give Chain" abstract steps without a conflict. (We assume 
that the "Give Comb" action has the precondition Hair, because if the wife doesn't have her 
long hair, the action won't have the intended effect of making her happy, and similarly for 
the "Give Chain" action.) In (c) we decompose the "Give Comb" step with an "installment 
plan" method. In the first step of the decomposition, the husband takes possession of the 
comb and gives it to his wife, while agreeing to deliver the watch in payment at a later date. 
In the second step, the watch is handed over and the obligation is fulfilled. A similar method 
decomposes the "Give Chain" step. As long as both giving steps are ordered before the 
delivery steps, this decomposition solves the problem. (Note that it relies on the problem 
being defined so that the happiness of using the chain with the watch or the comb with the 
hair persists even after the possessions are surrendered.) 
1 
3. We can adopt the hybrid approach that combines POP and HTN planning. Partial-order 
planning by itself suffices to decide whether a plan exists, so the hybrid problem is 
clearly decidable. 
(c) Decomposition of (b) into a Consistent Solution 
 I 
We need to be a little bit careful with the third answer. POP can string together primitive 
actions in arbitrary ways, so we might find ourselves with solutions that are very hard to un- 
derstand and do not have the nice, hierarchical organization of HTN plans. An appropriate 
compromise is to control the hybrid search so that action decompositions are preferred over 
adding new actions, although not to such an extent that arbitrarily long HTN plans are gener- 
ated before any primitive actions can be added. One way to do this is to use a cost function

## [trang 458]

Section 12.2. Hierarchical Task Network Planning 429 
that gives a discount for actions introduced by decomposition; the larger the discount, the 
more the search will resemble pure HTN planning and the more hierarchical the solution will 
be. Hierarchical plans are usually much easier to execute in realistic settings, and are easier 
to fix when things go wrong. 
Another important characteristic of HTN plans is the possibility of subtask sharing. Re- 
call that subtask sharing means using the same action 
to1 implement two different steps in plan 
decompositions. If we disallow subtask sharing, then each instantiation of a 
deco~nposition 
d' can be done in only one way, rather than many, thereby greatly pruning the search space. 
Usually, this pruning saves some time and at worst leads to a solution that is slightly longer 
than optimal. In some cases, however, it can be more problematic. For example, consider the 
goal "enjoy a honeymoon and raise a family." The plan library might come up with "get mar- 
ried and go to Hawaii" for the first subgoal and "get married and have two children" for the 
second. Without subtask sharing, the plan will include two distinct marriage actions, often 
considered highly undesirable. 
An interesting example of the costs and benefits of subtask sharing occurs in optimiz- 
ing compilers. Consider the problem of compiling the expression tan(x) - sin(z). Most 
compilers accomplish this by merging two separate sllbroutine calls in a trivial way: all the 
steps of tan come before any of the steps of sin. But consider the following Taylor series 
approximations for sin and tan: 
23 
 2~~ 
 17~~ 7 
tan~=z+~+~+~; 
sinr=x-~+~-~ 6 120 5040 
 ' 
An HTN planner with subtask sharing could generate a more efficient solution, because it 
could choose to implement many steps of the sin computation with existing steps from tan. 
Most compilers do not do this kind of interprocedural sharing because it would take too much 
time to consider all the possible shared plans. Instead, most compilers generate each subplan 
independently, and then perhaps modify the result with a peephole optimizer. 
Given all the additional complications caused by the introduction of action decomposi- 
tions, why do we believe that HTN planning can be efficient? 'The actual sources of complex- 
ity are hard to analyze in practice, so we consider an idealized case. Suppose, for example, 
that we want to construct a plan with n actions. For a nonhierarchical, forward state-space 
planner with b allowable actions at each state, the cost is O(bn). For an HTN planner, let 
us suppose a very regular decomposition structure: each 
nonlprimitive action has d possible 
decompositions, each into k actions at the next lower level. We want to know how many 
different decomposition trees there are with this structure. Now, af there are n actions at the 
primitive level, then the number of levels below the root is logl, n, so the number of internal 
decomposition nodes is 1 + k + k2 + . . . f 
klogk = (n - l)/(k - 1). Each internal node 
has d possible decompositions, so there are 
d(n-l)l(k-l) possible regular decomposition trees 
that could be constructed. Examining this formula, we see that keeping d small and k large 
can result in huge savings: essentially we are taking the kth root of the nonhierarchical cost, 
if b and d are comparable. On the other hand, constructing ii plan library that has a small 
number of long decompositions, but nonetheless allows us to solve any problem, is not al- 
ways possible. Another way of saying this is that long macro:; that are usable across a wide 
range of problems are extremely precious.

## [trang 459]

430 Chapter 12. Planning and Acting in the Real World 
Another, and perhaps better, reason for believing that HTN planning is efficient is that 
it works in practice. Almost all planners for large-scale applications are HTN planners, be- 
cause HTN planning allows the human expert to provide the crucial knowledge about how to 
perform complex tasks so that large plans can be constructed with little computational effort. 
For example, 0-PLAN (Bell and Tate, 1985), which combines HTN planning with schedul- 
ing, has been used to develop production plans for Hitachi. A typical problem involves a 
product line of 350 different products, 35 assembly machines, and over 2000 different op- 
erations. The planner generates a 30-day schedule with three 8-hour shifts a day, involving 
millions of steps. 
The key to HTN planning, then, is the construction of a plan library containing known 
methods for implementing complex, high-level actions. One method of constructing the li- 
brary is to learn the methods from problem-solving experience. After the excruciating ex- 
perience of constructing a plan from scratch, the agent can save the plan in the library as a 
method for implementing the high-level action defined by the task. In this way, the agent can 
become more and more competent over time as new methods are built on top of old methods. 
One important aspect of this learning process is the ability to generalize the methods that 
are constructed, eliminating detail that is specific to the problem instance (e.g., the name of 
the builder or the address of the plot of land) and keeping just the key elements of the plan. 
Methods for achieving this kind of generalization are described in Chapter 19. It seems to us 
inconceivable that humans could be as competent as they are without some such mechanism. 
12.3 PLANNING AND ACTING IN NONDETERMINISTIC DOMAINS 
So far we have considered only classical planning domains that are fully observable, static, 
and deterministic. Furthermore, we have assumed that the action descriptions are correct and 
complete. In these circumstances, an agent can plan first and then execute the plan "with its 
eyes closed." In an uncertain environment, on the other hand, an agent must use its percepts 
to discover what is happening while the plan is being executed and possibly modify or replace 
the plan if something unexpected happens. 
Agents have to deal with both incomplete and incorrect information. Incompleteness 
arises because the world is partially observable, nondeterministic, or both. For example, the 
door to the office supply cabinet might or might not be locked; one of my keys might or 
might not open the door if it is locked; and I might or might not be aware of these kinds of 
incompleteness in my knowledge. Thus, my model of the world is weak, but correct. On the 
other hand, incorrectness arises because the world does not necessarily match my model of 
the world; for example, I might believe that my key opens the supply cabinet, but I could be 
wrong if the locks have been changed. Without the ability to handle incorrect information, an 
agent can end up being as unintelligent as the dung beetle (page 37), which attempts to plug 
up its nest with a ball of dung even after the ball has been removed from its grasp. 
The possibility of having complete or correct knowledge depends on how much indeter- 
BOUNDED minacy there is in the world. With bounded indeterminacy, actions can have unpredictable

## [trang 460]

Section 12.3. Planning and Acting in Nondeterministic Domains 43 1 
effects, but the possible effects can be listed in the action description axioms. For exam- 
ple, when we flip a coin, it is reasonable to say that the oiltcome will be Heads or Tails. 
An agent can cope with bounded indeterminacy by making plans that work in all possible 
UNBOUNDED circumstances. With unbounded indeterminacy, on the other hand, the set of possible pre- 
conditions or effects either is unknown or is too large to be enumerated completely. This 
would be the case in very complex or dynamic domains such as driving, economic planning, 
and military strategy. An agent can cope with unbounded 
incleternlinacy only if it is prepared 
to revise its plans andfor its knowledge base. Unbounded indeterminacy is closely related 
to the qualification problem discussed in Chapter 10-tht: impossibility of listing all the 
preconditions required for a real-world action to have its intended effect. 
There are four planning methods for handling indeterminacy. The first two are suitable 
for bounded indeterminacy, and the second two for unbounded 
indeterminacy: 
SENSORLESS 
PLANNING 
 0 Sensorless planning: Also called conformant pdanning, this method constructs stan- 
dard, sequential plans that are to be executed without perception. The sensorless plan- 
ning algorithm must ensure that the plan achieves the goal in all possible circumstances, 
regardless of the true initial state and the actual action outcomes. Sensorless planning 
relies on coercion-the idea that the world can be forced into a given state even when 
the agent has only partial information about the current state. Coercion is not always 
possible, so sensorless planning is often inapplicable. Sensorless problem solving, in- 
volving search in belief state space, was described in Chapter 3. 
CONDITIONAL 
PLANNING 
 0 Conditional planning: Also known as contingency planning, this approach deals with 
bounded indeterminacy by constructing a conditional plan with different branches for 
the different contingencies that could arise. Just as in c1;issical planning, the agent plans 
first and then executes the plan that was produced. The agent finds out which part of 
SENSING ACTIONS the plan to execute by including sensing actions in the plan to test for the appropriate 
conditions. In the air transport domain, for example, we could have plans that say 
"check whether SF0 airport is operational. If so, fly there; otherwise, fly to Oakland." 
Conditional planning is covered in Section 12.4. 
EXECUTION 
MONITORING AND 
REPLANNING 
 0 Execution monitoring and replanning: In this approach, the agent can use any of the 
preceding planning techniques (classical, sensorless, or conditional) to construct a plan, 
but it also uses execution monitoring to judge whether the plan has a provision for 
the actual current situation or need to be revised. Replanning occurs when something 
goes wrong. In this way, the agent can handle unbounded indeterminacy. For example, 
even if a replanning agent did not envision the possibility of SFO's being closed, it can 
recognize that situation when it occurs and call the planner again to find a new path to 
the goal. Replanning agents are covered in Section 12.5. 
0 Continuous planning: All the planners we have seen so far are designed to achieve 
a goal and then stop. A continuous planner is designed to persist over a lifetime. It 
can handle unexpected circumstances in the environment, 
even if these occur while the 
agent is in the middle of constructing a plan. It can also handle the abandonment of 
goals and the creation of additional goals by goal formulation. Continuous planning is 
described in Section 12.6. 
CONTINUOUS 
PLANNING

## [trang 461]

432 Chapter 12. Planning and Acting in the Real World 
Let's consider an example to clarify the differences among the various kinds of agents. The 
problem is this: given an initial state with a chair, a table, and some cans of paint, with 
everything of unknown color, achieve the state where the chair and table have the same color. 
A classical planning agent could not handle this problem, because the initial state is 
not fully specified-we don't know what color the furniture is. 
A sensorless planning agent must find a plan that works without requiring any sensors 
during plan execution. The solution is to open any can of paint and apply it to both chair and 
table, thus coercing them to be the same color (even though the agent doesn't know what 
the color is). Coercion is most appropriate when propositions are expensive or impossible to 
perceive. For example, doctors often prescribe a broad-spectrum antibiotic rather than using 
the conditional plan of doing a blood test, then waiting for the results to come back, and then 
prescribing a more specific antibiotic. They do this because the delays and costs involved in 
performing the blood tests are usually too great. 
A conditional planning agent can generate a better plan: first sense the color of the 
table and chair; if they are already the same then the plan is done. If not, sense the labels on 
the paint cans; if there is a can that is the same color as one piece of furniture, then apply the 
paint to the other piece. Otherwise paint both pieces with any color. 
A replanning agent could generate the same plan as the conditional planner, or it 
could generate fewer branches at first and fill in the others at execution time as needed. It 
could also deal with incorrectness of its action descriptions. For example, suppose that the 
Paint ( o bj , color) action is believed to have the deterministic effect Color (obj , color). A 
conditional planner would just assume that the effect has occurred once the action has been 
executed, but a replanning agent would check for the effect, and if it were not true (perhaps 
because the agent was careless and missed a spot), it could then replan to repaint the spot. 
We will return to this example on page 441. 
A continuous planning agent, in addition to handling unexpected events, can revise its 
plans appropriately if, say, we add the goal of having dinner on the table, so that the painting 
plan must be postponed. 
In the real world, agents use a combination of approaches. Car manufacturers sell spare 
tires and air bags, which are physical embodiments of conditional plan branches designed 
to handle punctures or crashes; on the other hand, most car drivers never consider these 
possibilities, so they respond to punctures and crashes as replanning agents. In general, agents 
create conditional plans only for those contingencies that have important consequences and 
a nonnegligible chance of going wrong. Thus, a car driver contemplating a trip across the 
Sahara desert might do well to consider explicitly the possibility of breakdowns, whereas a 
trip to the supermarket requires less advance planning. 
The agents we describe in this chapter are designed to handle indeterminacy, but are not 
capable of making tradeoffs between the probability of success and the cost of plan construc- 
tion. Chapter 16 provides additional tools for dealing with these issues.

## [trang 462]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 463]

434 Chapter 12. Planning and Acting in the Real World 
GAMES AGAINST 
NATURE 
<test> is a Boolean function of the state variables. For example, a conditional step for the 
vacuum world might be, "if AtL A CleanL then Right else Suck." The execution of such a 
step proceeds in the obvious way. By nesting conditional steps, plans become trees. 
We want conditional plans that work regardless of which actiorz outcomes actually oc- 
cur. We have seen this problem before, in a different guise. In two-player games (Chapter 6), 
we want moves that will win regardless of which moves the opponent makes. For this reason, 
nondeterministic planning problems are often called games against nature. 
Let us consider a specific example in the vacuum world. The initial state has the robot 
in the right square of a clean world; because the environment is fully observable, the agent 
knows the full state description, AtR A CleanL A CleanR. The goal state has the robot in the 
left square of a clean world. This would be quite trivial, were it not for the "double Murphy" 
vacuum cleaner that sometimes deposits dirt when it moves to a clean destination square and 
sometimes deposits dirt if Suck is applied to a clean square. 
A "game tree" for this environment is shown in Figure 12.9. Actions are taken by 
the robot in the "state" nodes of the tree, and nature decides what the outcome will be at the 
"chance" nodes, shown as circles. A solution is a subtree that (1) has a goal node at every leaf, 
(2) specifies one action at each of its "state" nodes, and (3) includes every outcome branch at 
each of its "chance" nodes. The solution is shown in bold lines in the figure; it corresponds 
to the plan [Left, if AtL 
A CleanL A CleanR then 
[I else Suck]. (For now, because we are 
using a state-space planner, the tests in conditional steps will be complete state descriptions.) 
For exact solutions of games, we use the minimax algorithm (Figure 6.3). For condi- 
tional planning, there are typically two modifications. First, MAX and MIN nodes can become 
GOAL 
 n.-r, /\ 
c..r. LOOP 
 r 
ax+ / \ 
V.,-I, 
\ GOAL 
 /\ 
\ /\ LOOP 
Figure 12.9 The first two levels of the search tree for the "double Murphy" vacuum world. 
State nodes are OR nodes where some action must be chosen. Chance nodes, shown as circles, 
are AND nodes where every outcome must be handled, as indicated by the arc linking the 
outgoing branches. The solution is shown in bold lines.

## [trang 464]

Section 12.4. Conditional Planning 435 
function 
AND-OR-GRAPH-SEARCH(~~O~~~~) returns a contlitional plan, or failure 
OR-SEARCH(INITIAL-STATE[~~~~~~~], problem, 
[I) 
- 
function 
OR-sEARCH(state, problem, path) returns a conditional plan, or failure 
if 
 GOAL-TEs~[prob~em](state) then return the empty plan 
if state is on path then return failure 
for each action, state-set in 
S~CC~~S~RS[prob~em](state) do 
plan c 
AN~-sE~Rc~(state-set, problem, [state 
I path]) 
if plan # failure then return [action / plan] 
return failure 
function 
A~~-s~~~~~(state_set, problem, path) returns a conditional plan, or failure 
for each si in state-set do 
plani c 
OR-SEARCH(~~, problem, path) 
if plan =failure then return failure 
return [if sl then plan, else if sz then plan, else . . . iif 
 s,-1 then plan,-, else plan,] 
Figure 12.10 An algorithm for searching AND-OR graphs generated by nondeterministic 
environments. We assume that SUCCESSORS returns a list of actions, each associated with a 
set of possible outcomes. The aim is to find a conditional plain that reaches a goal state in all 
circumstances. 
OR and AND nodes. Intuitively, the plan needs to take some action at every state it reaches, 
but must handle every outcome for the action it takes. Second, the algorithm needs to return 
a conditional plan rather than just a single move. At an OR node, the plan is just the action 
selected, followed by whatever comes next. At an AND node, the plan is a nested series of if- 
then-else steps specifying subplans for each outcome; tlhe tests in these steps are the complete 
state 
de~cri~tions.~ 
Formally speaking, the search space we have defined is an AND-OR graph. In Chap- 
ter 7, AND-OR graphs showed up in propositional Horn clause inference. Here, the branches 
are actions rather than logical inference steps, but the algorjthm is the same. Figure 12.10 
gives a recursive, depth-first algorithm for AND-OR graph search. 
One key aspect of the algorithm is the way in which it deals with cycles, which often 
arise in nondeterministic planning problems (e.g., if an action sometimes has no effect, or if 
an unintended effect can be corrected). If the current state is identical to a state on the path 
from the root, then it returns with failure. This doesn't mean 
that there is no solution from the 
current state; it simply means that if there is a noncyclic solution, it must be reachable from 
the earlier incarnation of the current state, so the new incarnation can be discarded. With 
this check, we ensure that the algorithm terminates in every finite state space, because every 
path must reach a goal, a dead end, or a repeated state. Notice that the algorithm does not 
check whether the current state is a repetition of a state on some other path from the root. 
Exercise 12.15 investigates this issue. 
Such plans could also be written using a case construct.

## [trang 465]

436 Chapter 12. Planning and Acting in the Real World 
Figure 12.11 The first level of the search graph for the "triple Murphy" vacuum world, 
where we have shown cycles explicitly. All solutions for this problem are cyclic plans. 
The plans returned by AND-OR-GRAPH-SEARCH contain conditional steps that test 
the entire state description to decide on a branch. In many cases, we can get away with less 
exhaustive tests. For example, the solution plan in Figure 12.9 could be written simply as 
[Left, if CleanL then 
[I else Suck]. This is because the single test, CleanL, suffices to divide 
the states at the AND-node into two singleton sets, so that after the test the agent knows exactly 
what state it is in. In fact, a series of if-then-else tests of single variables always suffices to 
divide a set of states into singletons, provided that the state is fully observable. We could, 
therefore, restrict the tests to be of single variables without loss of generality. 
There is one final complication that often arises in nondeterministic domains: things 
don't always work the first time, and one has to try again. For example, consider the "triple 
Murphy" vacuum cleaner, which (in addition to its previously stated habits) sometimes fails to 
move when commanded-for example, Left can have the disjunctive effect AtL V AtR, as in 
Equation (12.1). Now the plan [Left, if CleanL then 
[I else Suck] is no longer guaranteed to 
work. Figure 12.11 shows part of the the search graph; clearly, there are no longer any acyclic 
solutions, and AND-OR-GRAPH-SEARCH would return with failure. There is, however, a 
CYCLICSOLUTION cyclic solution, which is to keep trying Left until it works. We can express this solution 
LABEL by adding a label to denote some portion of the plan and using that label later instead of 
repeating the plan itself. Thus, our cyclic solution is 
[L1 : Left, if AtR then L1 else if CleanL then 
 [I else Suck] . 
(A better syntax for the looping part of this plan would be "while AtR do Left.") The modi- 
fications needed to AND-OR-GRAPH-SEARCH are covered in Exercise 12.16. The key real- 
ization is that a loop in the state space back to a state L translates to a loop in the plan back 
to the point where the subplan for state L is executed. 
Now we have the ability to synthesize complex plans that look more like programs, 
with conditionals and loops. Unfortunately, these loops are, potentially, inJinite loops. For 
example, nothing in the action representation for the triple Murphy world says that Left will 
eventually succeed. Cyclic plans are therefore less desirable than acyclic plans, but they may 
be considered solutions, provided that every leaf is a goal state and a leaf is reachable from 
every point in the plan.

## [trang 466]

Section 12.4. Conditional Planning 437 
Conditional planning in partially observable 
enviroinments 
The preceding section dealt with fully observable environments, which have the advantage 
that condit.ional tests can ask any question at all and be sure of getting an answer. In the real 
world, partial observability is much more common. In the initial state of a partially observable 
planning problem, the agent knows only a certain amount about the actual state. The simplest 
way to model this situation is to say that the initial state belongs to a state set; the state set is 
a way of describing the agent's initial belief 
state.8 
Suppose that a vacuum-world agent knows that it is iin the right-hand square and that 
the square is clean, but it cannot sense the presence or absence of dirt in other squares. Then 
as far as 
it knows it could be in one of two states: the left-hand square might be either clean 
or dirty. This belief state is marked 
A in Figure 12.112. The figure shows part of the AND- 
OR graph for the "alternate double Murphy" vacuum world, in which dirt can sometimes 
be left behind when the agent leaves a clean 
 ~quare.~ If the world were fully observable, 
the agent could construct a cyclic solution of the forrn "Keep moving left and right, sucking 
up dirt whenever it appears, until both squares are cl~ean arid I'm in the left square." (See 
Exercise 12.16.) Unfortunately, with local dirt sensing, this plan is unexecutable, because the 
truth value sf the test "both squares are clean" cannot be determined. 
Let us look at how the AND-OR graph is constructed. Ekom belief state A, we show the 
outcome of moving Left. (The other actions make no sense.) Because the agent can leave dirt 
behind, the two possible initial worlds become four possible worlds, as shown in B and C. 
The worlds form two distinct belief states, classified by the available sensor information. 
lo In 
B, the agent knows CleanL; in C it knows 
1 CleanL. From C, cleaning up the dirt moves the 
agent to B. From B, moving Right might or might not leave dirt behind, so there are again 
four possible worlds, divided according to the agent's knowledge of CleanR (back to A) or 
1 CleanR (belief state D). 
In sum, nondeterministic, partially observable emvironnnents give us an AND-OR graph 
of belief states. Conditional plans can be found, therefore, usiing exactly the same algorithm as 
in the fully observable case, namely AND-OR-GRAPH-SEARCH. Another way to understand 
what's going on is to see that the agent's belief state is alwtzys fully observable--it always 
knows what it knows. "Standard fully observable problem solving is just a special case in 
which every belief state is a singleton set containing exactly one physical state. 
Are we done? Not quite! We still need to decide how belief states should be represented, 
how sensing works, and how action descriptions shoullcl be written in this new setting. 
There are three basic choices for belief states: 
1. Sets of full state descriptions. For example, the initial belief state in Figure 12..12 is 
{ (AtR A CleanR A CleanL), (AtR A CleianR A 1 CleanL) } . 
This representation is simple to work with, but very expensive: if there are n Boolean 
These concepts are introduced in Section 3.6, which the reader might wish to consult before proceeding. 
Parents with young children will be familiar with this phenomenon. Apologies to others, as usual. 
lo Notice that they are not classified by whether there is dirt left behind when the agent moves. Branching in 
belief-state space is caused by alternative knowledge outcomes, not alternative physical outcomes.

## [trang 467]

438 Chapter 12. Planning and Acting in the Real World 
Figure 12.12 Part of the AND-OR graph for the "alternate double Murphy" vacuum world, 
in which dirt can sometimes be left behind when the agent leaves a clean square. The agent 
cannot sense dirt in other squares. 
propositions defining the state, then a belief state can contain 
0(2n) physical state de- 
scriptions, each of size O(n). Exponentially large belief states will occur whenever the 
agent knows only a fraction of the propositions-the less it knows, the more possible 
states it might be in. 
2. Logical sentences that capture exactly the set of possible worlds in the belief state. For 
example, the initial state can be written as 
AtR /\ CleanR . 
Clearly, every belief state can be captured exactly by a single logical sentence; if we 
have to, we can use the disjunction of all the conjunctive state descriptions, but our 
example shows that more compact sentences could exist. 
One drawback with general logical sentences is that, because there are many dif- 
ferent, logically equivalent sentences that describe the same belief state, repeated state 
checking in the graph search algorithm can require general theorem proving. For this

## [trang 468]

Section 12.4. Conditional Planning 439 
reason, we would like a canonical representation for sentences in which every belief 
state corresponds to exactly one sentence.ll One such representation uses a conjunc- 
tion of literals ordered by proposition name-AtR A CleanR is an example. This is just 
the standard state representation under the 
open-.worltl assumption from Chapter 11. 
Not all logical sentences can be written in such form--for example, there is no way to 
represent AtL V 
 CleanR-but many domains can be handled. 
3. Knowledge propositions describing the agent's 
kaowledge. (See also Section 7.7.) For 
the initial state, we have 
Here, K stands for "knows that" and K(P) means that the agent knows that P is true.12 
With knowledge propositions, we use the closed-world assumption-if a knowledge 
proposition does not appear in the list, it is assumed false. For example, 
 lK(C1eanL) 
and 
 lK(1CleanL) are implicit in the sentence above, so it captures the fact that the 
agent is ignorant of the truth value of CleanL. 
It turns out that the second and third options are roughly equivalent, but we will use the third 
option, knowledge propositions, because it gives a more vivid description of sensing and be- 
cause we already know how to write STRIPS descriptions with the closed-world assumption. 
In both options, each proposition symbol can appear in one sf three ways: positive, 
negative, or unknown. Therefore, there are exactly 
 3n possible belief states that can be de- 
scribed this way. Now, the set of belief states is the powerset (set of all subsets) of the set 
of physical states. There are 
2n physical states, so there are 
~2~" belief states-far more than 
3", so options 2 and 3 are quite restricted as representations of belief states. This currently is 
believed to be inevitable, because any scheme capable of representing every possible belief 
state will require 
O(l0~~(2~")) = 
0(2n) bits to represent each one in the worst case. Our 
simple schemes require only O(n) bits to represent each beljef state, trading expressiveness 
for compactness. In particular, if an action occurs, one of whose preconditions is ~mknown, 
then the resulting belief state will not be exactly representable and the action outcome be- 
comes unknown. 
Now we need to decide how sensing works. There are two choices here. We can 
AUTOMATIC SENSING have automatic sensing, which means that at every time step the agent gets all the available 
percepts. The example in Figure 12.12 assumes automatic sensing of location and local dirt. 
ACTIVESENSING Alternatively, we can insist on active sensing, which means that percepts are obtained only 
SENSORY ACTIONS by executing specific sensory actions such as CheckDirt and 
 ChleckLocatzon. We will treat 
each lund of sensing in turn. 
Let us now write an action description using 
 kn~owleclge propositions. Suppose the 
agent moves Left in the alternate-double-Murphy world with automatic local dirt sensing; 
according to the rules for that world, the agent might or might not leave dirt behind if the 
square was clean. As aphysical effect, this would be disjunctive; but as a knowledge effect, it 
l1 The best-known canonical representation for a general propositiolnal sentence is the binary decision diagram, 
or BDD (Bryant, 1992). 
l2 This is the same notation used for circuit-based agents in Chapter 7. Some authors use it to mean "knows 
whether P is true." Translating between the two representations is sltraightforwai-d.

## [trang 469]

440 Chapter 12. Planning and Acting in the Real World 
simply deletes the agent's knowledge of CleanR. The agent will also know whether CleanL 
is true, one way or the other, because of local dirt sensing, and it will know that it is AtL: 
Action(Left, PRECOND: AtR, 
EFFECT:K(A~L) A 
lK(AtR) A when CleanR: 
iK(C1eanR) A 
when CleanL: K ( CleanL) A (12.2) 
when 1 CleanL: K(1 CleanL)) . 
Notice that the preconditions and when conditions are plain propositions, not knowledge 
propositions. This is as it should be, because the outcomes of actions do depend on the actual 
world, but how do we check the truth of those conditions when all we have is the belief 
state? If the agent knows a proposition, say K(AtR), in the current belief state, then the 
proposition must be true in the current physical state, and indeed the action is applicable. If 
the agent doesn't know a proposition-for example, the when condition 
 CleanL--then the 
belief state must include worlds in which CleanL is true and worlds in which CleanL is false. 
It is this that gives rise to multiple belief states resulting from the action. Thus, if the initial 
state is (K ( AtR) A K ( 
CleanR)), then after the move Lef%, the two outcome belief states are 
(K(AtL) A 
 K(C1eanL)) and (K(AtL) A K(1 CleanL)). In both cases, the truth value of 
CleanL is known, so the CleanL test can be used in the plan. 
With active sensing (as opposed to automatic sensing), the agent gets new percepts only 
by asking for them. Thus, after moving Left, the agent will not know whether the left-hand 
square is dirty, so the last two conditional effects no longer appear in the action description 
in Equation (12.2). To find out whether the square is dirty, the agent can CheckDirt: 
Action(CheckDirt, 
 EFFECT:^^^^ AtL A CleanL: 
K(C1eanL) A 
when AtL A ~CleanL: K(1 CleanL) A (12.3) when AtR A CleanR: 
K(C1eanR) A 
when AtR A 
1 CleanR: K(1 CleanR)) . 
It is easy to show that Lefl followed by CheckDirt in the active sensing setting results in 
the same two belief states as Left did in the automatic sensing setting. With active sensing, 
it is always the case that physical actions map a belief state into a single successor belief 
state. Multiple belief states can be introduced only by sensory actions, which provide specific 
knowledge and hence allow conditional tests to be used in plans. 
We have described a general approach to conditional planning based on state-space 
AND-OR search. The approach has proved to be quite effective on some test problems, but 
other problems are intractable. Theoretically, it can be shown that conditional planning be- 
longs to a harder complexity class than classical planning. Recall that the definition of the 
class NP is that a candidate solution can be checked to see whether it really is a solution in 
polynomial time. This is true for classical plans (at least, for those of polynomial size) so 
the problem of classical planning is in NP. But in conditional planning a candidate must be 
checked to see whether, for all possible states, there exists some path through the plan that 
satisfies the goal. Checking the "all/some" combination cannot be done in polynomial time, 
so conditional planning is harder than NP. The only way out is to ignore some of the possible 
contingencies during the planning phase and to handle them only when they actually occur. 
This is the approach we pursue in the next section.

## [trang 470]

Section 12.5. Execution Monitoring and Replanning 44 1 
12.5 EXECUTION MONITORING AND REPLANNING 
An execution monitoring agent checks its percepts to see whether everything is going ac- 
cording to plan. Murphy's law tells us that even the best-laid plans of mice, men, and con- 
ditional planning agents frequently fail. The problem is unbounded indeterminacy-some 
unanticipated circumstance will always arise for which the agent's actions descriptions are 
incorrect. Therefore, execution monitoring is a necessity in realistic environments. We will 
consider two kinds of execution monitoring: a simple, but w~eak form called action monitor- 
ing, whereby the agent checks the environment to verify that the next action will work, and 
a more complex but more effective form called plan monitoring, in which the agent verifies 
the entire remaining plan. 
A replanning agent knows what to do when something unexpected happens: call a 
planner again to come up with a new plan to reach the goal. 
To avoid spending too much time 
planning, this is usually done by trying to repair the old plan-to find a way from the current 
unexpected state back onto the plan. 
As an example, let us return to the double Murphy vacuum world in Figure 12.9. In 
this world, moving into a clean square sometimes deposits dirt in that square; but what if the 
agent doesn't know that or doesn't worry about it? Then it will come up with a very simple 
solution: [Left]. If no dirt is dumped on arrival when the plan is actually executed, then the 
agent will detect the achievement of the goal. Otherwsse, because the CleanL 
precondition of 
the implicit Finish step is not satisfied, the agent will generate a new plan: [Suck]. Execution 
of this plan always succeeds. 
Together, execution monitoring and replanning fiorm a general strategy that can be ap- 
plied to both fully and partially observable environments, and 
to a variety of planning repre- 
sentations including state-space, partial-order, and conditional plans. One simple approach 
to state-space planning is shown in Figure 12.13. The planning agent starts with a goal and 
creates an initial plan to achieve it. The agent then starts executing actions one by one. 
The replanning agent, unlike our other planning agents, keeps track of both the remaining 
unexecuted plan segment plan and the complete original plan whole-plan. It uses action 
ACTIONMONITORING monitoring: before carrying out the next action of plan, the agent examines its percepts to 
see whether any preconditions of the plan have unexpectedly become unsatisfied. If they 
have, the agent will 
try to get back on track by replanning a sequence of actions that should 
take it back to some point in the whole-plan. 
Figure 12.14 provides a schematic illustration of the process. The replanner notices 
that the preconditions of the first action in plan are 
not satisfied by the current state. It then 
calls the planner to come up with a new subplan called repazr that will get from the current 
situation to some state s on whole-plan. In this example, the state s happens to be one step 
back from the current remaining plan. (That is why 
we keep track of the whole plan, rather 
than just the remaining plan.) In general, we choose s to be as close as possible to the current 
state. The concatenation of repair and the portion of whole-plan from s onward, which we 
call continuation, makes up the new plan, and the agent is ready to resume execution.

## [trang 471]

442 Chapter 12. Planning and Acting in the Real World 
function 
~EPLANNINC-AGENT(~~~~~~~) returns an action 
static: KB, a knowledge base (includes action descriptions) 
plan, a plan, initially 
[I 
whole-plan, a plan, initially 
[I 
goal, a goal 
TELL(KB, 
MAKE-PERCEPT-SENTENCE(~~~~~~~, t)) 
current +- 
 STATE-DESCRIPTION(KB, t) 
if plan = 
 [I then 
whole-plan +- plan 
+ 
PL~NNER(current, goal, KB) 
if 
PREC~NDITI~NS(FIRST(~~~~)) not currently true in KB then 
candidates c 
SoRT(whole-plan, ordered by distance to current) 
find state s in candidates such that 
failure # repair +- 
 PLAN~ER(current, S, KB) 
continuation +- the tail of whole-plan starting at s 
whole-plan +- plan +- 
 A~~EN~(repair, continuation) 
return 
Pop(p1an) 
Figure 12.13 An agent that does action monitoring and replanning. It uses a complete 
state-space planning algorithm called PLANNER as a subroutine. If the preconditions of the 
next action are not met, the agent loops through the possible points p in whole-plan, trying to 
find one that PLANNER can plan a path to. This path is called repair. If PLANNER succeeds 
in finding a repair, the agent appends repair and the tail of the plan after p, to create the new 
plan. The agent then returns the first step in the plan. 
l i 
continuation 
I repair 
1; 
Figure 12.14 Before execution, the planner comes up with a plan, here called whole-plan, 
to get from S to G. The agent executes the plan until the point marked E. Before executing 
the remaining plan, it checks 
preconditions as usual and finds that it is actually in state 0 
rather than state E. It then calls its planning algorithm to come up with repair, which is a 
plan to get from 0 to some point P on the original whole-plan. The new plan now becomes 
the concatenation of repair and continuation (the resumption of the original whole-plan).

## [trang 472]

Section 12.5. Execution Monitoring and Replanning 443 
Now let's return to the example problem of achieving a chair and table of matching 
color, this time via replanning. We'll assume a fully observable environment. In the initial 
state the chair is blue, the table is green, and there is a can of blue paint and a can of red paint. 
That gives us the following problem definition: 
Init(Color(Cha,ir, Blue) A Color( Table, Green) 
A 
 ContainsColor(BC, Blue) A 
PaintCan(BC)) 
A 
 ContainsColor(RC, Red) A 
 PaintCan(RC) 
Goal 
(Color(Chair, x) A 
Color(Table, x)) 
Action (Paint (object, color), 
P~E~0~~:HauePaint (color) 
EFFECT: 
Color(object, color)) 
Action (Open (can), 
PR~~~~~:PaintCan(can) A 
 Conta~nsC~olor (can, color) 
E~~E~~:HauePaint(color) 
The agent's PLANNER should come up with the following plan: 
[Start; 
Open(BC); Paint ( Table, Blue); Finish] 
Now the agent is ready to execute the plan. Assume that a11 goes well as the agent opens 
the blue paint and applies it to the table. The agents from previous sections would declare 
victory at this point, having completed the steps in the plan. But the execution monitoring 
agent must first check the precondition of the Finish step, which says that the two pieces 
must have the same color. Suppose the agent perceives that they do not have the same color, 
because it missed a spot of green on the table. The agent then needs to figure out a position 
in 
whole-plan to aim for and a repair action sequence to get there. The agent notices that the 
current state is identical to the precondition before the Paint action, so the agent chooses the 
empty sequence for repair and makes its plan be the same [Paint, Finish] sequence that it 
just attempted. With this new plan in place, execution monitoring resumes, and the Paznt 
action is retried. This behavior will loop until the table is perceived to be completely painted. 
But notice that the loop is created by a process of plan-execute-replan, rather than by an 
explicit loop in a plan. 
Action monitoring is a very simple method of execution monitoring but it can some- 
times lead to less than intelligent behavior. For examplle, suppose that the agent constructs a 
plan to solve the painting problem by painting the chair and table red. Then it opens the can 
of red paint and finds that there is only enough paint for the (chair. Action monitoring would 
not detect failure until after the chair has been painted, at which point 
HavePaint(Red) be- 
comes false. What we really need to do is detect failure whenever the state is such that the 
PLAN MONITORING remaining plan no longer works. Plan monitoring acl~ieves this by checking the precondi- 
tions for success of the entire remaining plan-that is, the preconditions of each step in the 
plan, except those preconditions that are achieved by another step in the remaining plan. Plan 
monitoring cuts off execution of a doomed plan as soon as possible, rather than continuing 
until the failure actually occurs.13 In some cases, it can rescue the agent from disaster when 
the doomed plan would have led to a dead end from which the goal would be unachievable. 
l3 Plan monitoring makes our agent smarter than a dung beetle. (See page 37.) Our agent would notice that the

## [trang 473]

444 Chapter 12. Planning and Acting in the Real World 
It is relatively straightforward to modify a planning algorithm so that it annotates the 
plan at each point with the preconditions for success of the remaining plan. If we extend 
plan monitoring to check whether the current state satisfies the plan preconditions at any 
future point, rather than just the current point, then plan monitoring will also be able to take 
advantage of serendipity-that is, accidental success. If someone comes along and paints 
the table red at the same time that the agent is painting the chair red, then the final plan 
preconditions are satisfied (the goal has been achieved), and the agent can go home early. 
So far, we have described monitoring and replanning in fully observable environments. 
Things can become much more complicated when the environment is partially observable. 
First, things can go wrong without the agent's being able to detect it. Second, "checking 
preconditions" could require the execution of sensing actions, which have to be planned for- 
either at planning time, which takes us back to conditional planning, or at execution time. In 
the worst case, the execution of a sensing action could require a complex plan that itself 
requires monitoring and hence further sensing actions, and so on. If the agent insists on 
checking every precondition, it might never get around to actually doing anything. The agent 
should prefer to check those variables that are important, have a good chance of going wrong, 
and are not too expensive to perceive. This allows the agent to respond appropriately to 
important threats, but not waste time checking to see whether the sky is falling. 
Now that we have described a method for monitoring and replanning, we need to ask, 
"Does it work?" This is a surprisingly tricky question. If we mean, "Can we guarantee 
that the agent will always achieve the goal, even with unbounded indeterminacy?" then the 
answer is no, because the agent could inadvertently arrive at a dead end, as described for 
online search in Section 4.5. For example, the vacuum agent might not know that its batteries 
can run out. Let's rule out dead ends; that is, let's assume that the agent can construct a plan 
to reach the goal from any state in the environment. If we assume that the environment is 
really nondeterministic, in the sense that such a plan always has some chance of success on 
any given execution attempt, then the agent will eventually reach the goal. The replanning 
agent therefore has capabilities analogous to those of the conditional planning agent. In fact, 
we can modify a conditional planner so that it constructs only a partial solution plan that 
includes steps of the form "if <test> then plan-A else replan." Under the assumptions we 
have made, such a plan can be a correct solution to the original problem; it might also be 
much cheaper to construct than a full conditional plan. 
Trouble occurs when the agent's repeated attempts to reach the goal are futile-when 
they are blocked by some precondition or effect that it doesn't know about. For example, if 
the agent has the wrong card key to its hotel room, no amount of inserting and removing it is 
going to open the door.14 One solution is to choose randomly from among the set of possible 
repair plans, rather than trying the same one each time. In this case, the repair plan of going 
to the front desk and getting a card key to the room would be a useful alternative. Given that 
the agent might not be able to distinguish between the truly nondeterministic case and the 
futile case, some variation in repairs is a good idea in general. 
dung ball was missing from its grasp and would replan to get another ball and plug its hole. 
l4 Futile repetition of a plan repair is exactly the behavior exhibited by the sphex wasp. (See page 37.)

## [trang 474]

Section 12.6. Continuous Planning 445 
Another solution to the problem of incorrect actilon descriptions is learning. After a few 
tries, a learning agent should be able to modify the action description that says that the key 
opens the door. At that point, the replanner will automatically come up with an alternative 
plan, such as getting a new key. This kind of learning is described in Chapter 21. 
Even with all these potential improvements, the replanning agent still has a few short- 
comings. It cannot perform in real-time environments, and there is no bound on the amount 
of time it will spend replanning and thus no bound on the tirne it takes to decide on an action. 
Also, it cannot formulate new goals of its own or accept new goals in addition to its current 
goals, so it cannot be a long-lived agent in a complex environment. These shortcomings will 
be addressed in the next section. 
CONTINUOUS 
PLANNING AGENT 
In this section, we design an agent that persists indefinitely in an environment. Thus it is 
not a "problem solver" that is given a single goal and 
 then plans and acts until the goal 
is achieved; rather, it lives through a series of ever-changing goal formulation, planning, 
and acting phases. Rather than thinking of the planner and execution monitor as separate 
processes, one of which passes its results to the orher, we can think of them as a single 
process in a continuous planning agent. 
The agent is thought of as always being part of lhe way through executing a plan-the 
grand plan of living its life. Its activities include executing some steps of the plan that are 
ready to be executed, refining the plan to satisfy open preconditions or resolve conflicts, and 
modifying the plan in the light of additional information obtained during execution. Obvi- 
ously, when it first formulates a new goal, the agent wi~ll have no actions ready to execute, so 
it will spend a while generating a partial plan. It is quite possible, however, for the agent to 
begin execution before the plan is complete, especial1:y when it has independent subgoals to 
achieve. The continuous planning agent monitors the 
7~0rld continuously, updating its world 
model from new percepts even if its deliberations are still continuing. 
We will first go through an example and then describe the agent program, which we will 
call CONTINUOUS-POP-AGENT because it uses partial-order plans to represent its intended 
activities. To simplify the presentation, we will assume a fully observable environment. The 
same technnques can be extended to the partially observable case. 
The example we will use is a problem from the blocks world domain (Section 11.1 j. 
The start state is shown in Figure 12.15(aj. The action we will need is Move(x, y), which 
moves block x onto block y, provided that both are clear. Its action schema is 
Action(Move(x, y), 
PRECOND: Clear(z) A Clear(y) A On(x, x), 
EFFECT: On(z, y) A 
 Ciear(z) A 1 On(x, z) A 
7 Clear(y)) . 
The agent first needs to formulate a goal for itself. We won't discuss goal formulation 
here, but instead we 
will assume that somehow the agent was told (or decided on its own) 
to achieve the goal On(C, D) A On(D, B). The agent start:s planning for this goal. Unlike

## [trang 475]

446 Chapter 12. Planning and Acting in the Real World 
Figure 12.15 The sequence of states as the continuous planning agent tries to reach the 
goal state On(C, D) A On(D, B), as shown in (d). The start state is (a). At (b), another 
agent has interfered, putting D on B. At (c), the agent has executed Move(C, D) but has 
failed, dropping C on A instead. It retries Move(C, D), reaching the goal state (d). 
all our other agents, which would shut off their percepts until the planner returns a complete 
solution to this problem, the continuous planning agent builds the plan incrementally, with 
each increment taking a bounded amount of time. After each increment, the agent returns 
NoOp as its action and checks its percepts again. We assume that the percepts don't change 
and the agent quickly constructs the plan shown in Figure 12.16. Notice that although the 
preconditions of both actions are satisfied by Start, there is an ordering constraint putting 
Move(D, B) before Move(C, D). This is needed to ensure that Clear(D) remains true until 
Move(D, B) is completed. Throughout the continuous planning process, Start is always 
used as the label for the current state. The agent updates the state after each action. 
Figure 12.16 The initial plan constructed by the continuous planning agent. The plan is 
indistinguishable, so far, from that produced by a normal partial-order planner. 
The plan is now ready to be executed, but before the agent can take action, nature in- 
tervenes. An external agent (perhaps the agent's teacher getting impatient) moves D onto B 
and the world is now in the state shown in Figure 12.15(b). The agent perceives this, rec- 
ognizes that Clear(B) and On(D, G) are no longer true in the current state, and updates its 
model of the current state accordingly. The causal links that were supplying the preconditions 
Clear(B) and On(D, G) for the Move(D, B) action become invalid and must be removed 
from the plan. The new plan is shown in Figure 12.17. At all times, Start represents the 
current state, so this Start is different from the one in the previous figure. Notice that the 
plan is now incomplete: two of the preconditions for Move(D, B) are open, and its precon- 
dition On(D, y) is now uninstantiated, because there is no longer any reason to assume the 
that move will be from G.

## [trang 476]

Section 12.6. Continuous Planning 447 
I Finish 
 I 
Figure 12.17 After someone else moves D 
 onto B, 
 the unsupported links supplying 
Clear(B) and On(D, G) are dropped, producing this plan. 
Now the agent can take advantage of the "helpful" interference by noticing that the 
causal link Move(D, B) 
 on!??!+B) Finish can be replaced by a direct link from Start to 
EXTENSION Finish. This process is called extending a causal link and is done whenever a condition can 
be supplied by an earlier step instead of a later one without causing a new conflict. 
Once the old causal link from Moue(D, B) to Finish is removed, Move(D, B) no 
REDUNDANTSTEP longer supplies any causal links at all. It is now a redundant step. All redundant steps, and 
any links supplying them, are dropped from the plan. 'This gives the plan in Figure 12.18. 
Figure 12.18 The link supplied by Move(D, B) h~as 
been replaced by one from Start, 
and the now-redundant step Move(D, B) has been drolpped. 
Now the step Move(C, D) is ready to be executed, because all of its preconditions are 
satisfied by the Start step, no other steps are necessarily before it, and it does not conflict with 
any other link in the plan. The step is removed from the plan iind executed. Unfortunately, the 
agent is clumsy and drops C onto A instead of D, giving the: state shown in Figure 12.15(c). 
The new plan state is shown in Figure 12.19. Notice that although there are now no actions 
in the plan, there is still an open condition for the Finish step. 
Figure 12.19 After Move(C, D) is executed and removed from the plan, the effects of 
the Start step reflect the fact that C ended up on A instead of the intended D. The goal 
precondition On(C, D) is still open.

## [trang 477]

448 Chapter 12. Planning and Acting in the Real World 
Figure 12.20 The open condition is resolved by adding Move(C, D) back in. Notice the 
new bindings for the preconditions. 
The agent decides to plan for the open condition. Once again, Move(C, D) will satisfy 
the goal condition. Its preconditions are satisfied by new causal links from the Start step. 
The new plan appears in Figure 12.20. 
Once again, Move((?, D) is ready for execution. This time it works, resulting in the goal 
state shown in Figure 12.15(d). Once the step is dropped from the plan, the goal condition 
On(C, D) becomes open again. Because the Start step is updated to reflect the new world 
state, however, the goal condition can be satisfied immediately by a link from the Start step. 
This is the normal course of events when an action is successful. The final plan state is shown 
in Figure 12.21. Because all the goal conditions are satisfied by the Start step and there are 
no remaining actions, the agent is now free to remove the goals from Finish and formulate a 
new goal. 
Figure 12.21 After Move(C, D) is executed and dropped from the plan, the remaining 
open conditio~l On(C, D) is resolved by adding a causal link from the new Start step. The 
plan is now completed. 
From this example, we can see that continuous planning is quite similar to partial-order 
planning. On each iteration, the algorithm finds something about the plan that needs fixing- 
PLAN FLAW a so-called plan flaw-and fixes it. The POP algorithm can be seen as a flaw-removal al- 
gorithm where the two flaws are open preconditions and causal conflicts. The continuous 
planning agent, on the other hand, addresses a much broader range of flaws: 
Missing goal: The agent can decide to add a new goal or goals to the Finish state. 
(Under continuous planning, it might make more sense to change the name of Finish 
to Infinity, and of Start to Current, but we will stick with tradition.) 
Open precondition: Add a causal link to an open precondition, choosing either a new 
or an existing action (as in POP). 
Causal Conjict: Given a causal link A 
 -% B and an action C with effect ip, choose 
an ordering constraint or variable constraint to resolve the conflict (as in POP).

## [trang 478]

Section 12.7. MultiAgent Planning 449 
Unszpported link: If there is a causal link Start 
 5 A where p is no longer true in 
Start, then remove the link. (This prevents us from executing an action whose precon- 
ditions are false.) 
Redundant action: If an action A supplies no causal links, remove it and its links. (This 
allows us to take advantage of serendipitous events.) 
Unexecuted action: If an action A (other than Finish) has its preconditions satisfied 
in Start, has no other actions (besides Start) ordered before it, and conflicts with no 
causal links, then remove A and its causal links artd retusn it as the action to be executed. 
Unnecessary historical goal: If there are no open preconditions and no actions in the 
plan (so that all causal links go directly from Start to Finish), then we have achieved 
the current goal set. Remove the goals and the links to them to allow for new goals. 
The CONTINUOUS-POP-AGENT is shown in Figure 12.22. It has a cycle of "perceive, re- 
move flaw, act." It keeps a persistent plan in its knowledge base, and on each turn it removes 
one flaw from the plan. It then takes an action (although often the action will be NoOp) and 
repeats the loop. This agent can handle many of the problems listed in the discussion of the 
replanning agent on page 445. In particular, it can act in real time, it handles serendipity, it 
can formula.te its own goals, and it can handle unexpected events that affect future plans. 
function 
~~NTINUOUS-POP-AGENT(~~~~~~~) returns an 
 ackion 
static: plan, a plan, initially with just Start, Finish 
action t NoOp (the default) 
EFFECTS[~~~~~] = 
UPDATE(EFFECTS[S~~~~), percept) 
REMOVE-FLAW(~~~~) //possibly updating action 
return action 
Figure 12.22 CONTINUOUS-POP-AGENT, a continuous partial-order planning agent. 
After receiving a percept, the agent removes a flaw from its constantly updated plan and 
then returns an action. Often it will take many steps of flaw-removal planning, during which 
it returns NoOp, before it is ready to take a real action. 
12.7 
 MULTIAGENT PLANNING 
So far we have dealt with single-agent environments, in which our agent is alone. When 
there are other agents 
in the environment, our agent could simply include them in its model of 
the environment, without changing its basic algorithms. In many cases, however, that would 
lead to poor performance because dealing with other agents Is not the same as dealing with 
nature. In particular, nature is (one assumes) indifferent to the agent's 
 intentions,15 whereas 
other agents are not. This section introduces multiagent planning to handle these issues. 
l5 Residents of the United Kingdom, where the mere act of planning a picric guarantees rain, might disagree.

## [trang 479]

450 Chapter 12. Planning and Acting in the Real World 
Agents(A, B) 
Init(At(A, [Left, Baseline]) 
A At(B, [Right, Net]) 
A 
Appmaching(Ball, [Right, Baseline])) 
A 
 Partner(A, B) A 
 Partner(B,A) 
Goal(Returned(Bal1) 
A At(agent, [x, Net])) 
Action(Hit (agent, Ball), 
P~~~~~~:Approachzng(Ball, [x, y]) A At(agent, [x, y]) A 
Partner(agent , partner) 
A 
 1 At (partner, [x, y]) 
EFFECT: Returned (Ball)) 
Action(Go(agent, [x, y]), 
P~E~o~~:At(agent, [a, b]), 
E~~Ec~:At(agent, [x, y]) A 
 1 At(agent, [a, b])) 
Figure 12.23 The doubles tennis problem. Two agents are playing together and can be 
in one of four locations: [Left, Baseline], [Right, Baseline], [Left, Net], and [Right, Net]. 
The ball can be returned if exactly one player is in the right place. 
We saw in Chapter 2 that multiagent environments can be cooperative or competitive. 
We will begin with a simple cooperative example: team planning in doubles tennis. Plans can 
be constructed that specify actions for both players on the team; we will describe techniques 
for constructing such plans efficiently. Efficient plan construction is useful, but does not 
guarantee success; the agents have to agree to use the same plan! This requires some form of 
coordination, possibly achieved by communication. 
Cooperation: Joint goals and plans 
Two agents playing on a doubles tennis team have the joint goal of winning the match, which 
gives rise to various subgoals. Let's suppose that at one point in the game, they have the joint 
goal of returning the ball that has been hit to them and ensuring that at least one of them is 
MULTIAGENT 
PLANNING covering the net. We can represent this notion as a multiagent planning problem, as shown 
in Figure 12.23. 
This notation introduces two new features. First, 
Agents(A, B) declares that there are 
two agents, A and B, who are participating in the plan. (For this problem the opposing 
players are not considered agents.) Second, each action explicitly mentions the agent as a 
parameter, because we need to keep track of which agent does what. 
JOINT PLAN A solution to a multiagent planning problem is a joint plan consisting of actions for 
each agent. A joint plan is a solution if the goal will be achieved when each agent performs 
its assigned actions. The following plan is a solution to the tennis problem: 
PLAN 1 : 
A : [Go(A, [Right, Baseline]), Hit(A, Ball)] 
B : 
 [NoOp(B), 
NoOp(B)] . 
If both agents have the same knowledge base, and if this is the only solution, then everything 
would be fine; the agents could each determine the solution and then jointly execute it. Un- 
fortunately for the agents (and we will soon see why it's unfortunate), there is another plan

## [trang 480]

Section 12.7. 
 MultiAgent Planning 45 1 
that satisfies the goal just as well as the first: 
PLAN 2: 
A : [Go(A, [Left, Net]), 
NoOp(A)] 
B : [Go(B, [Right, baseline]), Hit(23, Bar!l)] 
If A chooses plan 2 and B chooses plan 1, then nobody will return the ball. Conversely, if A 
chooses 1 and B chooses 2, then they will probably collide with each other; no one returns 
the ball and the net may remain uncovered. Hence, the existence of correct joint plans does 
COORDINATION not mean that the goal will be achieved. The agents need a mechanism for coordination to 
reach the same joint plan; moreover, it must be common knowledge (see Chapter 10) among 
the agents that some particular joint plan will be executed. 
Multibody planning 
This section concentrates on the construction of correct joint plans, deferring the coordination 
MULTIBODY 
PLANNING issue for the time being. We call this multibody planning; it is essentially the planning 
problem faced by a single centralized agent that can dictate actions to each of several physical 
entities. In the truly multiagent case, it enables each agent to figure out what the possible joint 
plans are that would succeed if executed jointly. 
Our approach to multibody planning will be based on partial-order planning, as de- 
scribed in Section 11.3. We will assume full observability, to keep things simple. There is 
one additional issue that doesn't arise in the single-agent case: the environment is no longer 
truly static, because other agents could act while any particular agent is deliberating. There- 
SYNCHRONIZATION fore, we need to be concerned about synchronization. For simplicity, we will assume that 
each action takes the same amount of time and that actions at each point in the joint plan are 
simultaneous. 
At any point in time, each agent is executing exactly one action (perhaps including 
JOINT ACTION NoOp). This set of concurrent actions is called a joint action. Flor example, a joint action in 
the tennis domain (page 450) with two agents A and B is 
(NoOp(A), Hit(B, Ball)). A joint 
plan consists of a partially ordered graph of joint actions. For example, Plan 2 for the tennis 
problem can be represented as this sequence of joint actlons: 
(Go(A, [Left, Net]), Go(B, [Right, baseline])) 
(NoOp(A), Hit(B, Ball)) 
We could do planning using the regular POP algorithm, applied to the set of all possible joint 
actions. The only problem is the size of this set: with 10 actions and 5 agents we get 
lo5 joint 
actions. It would be tedious to specify the preconditions and effects of each action correctly, 
and inefficient to do planning with such a large set. 
An alternative is to define joint actions implicitly, by describing how each individual 
action interacts with other possible actions. This will be simpler, because most actions are 
independent of most others; we need list only the few actionls that actually interact. We can 
do that by augmenting the usual STRIPS or ADL action descriptions with one new feature: a 
concurrent action list. This is similar to the precondition of an action description except that ACTION LIST 
rather than describing state variables, it describes actioins that must or must not be executed

## [trang 481]

452 Chapter 12. Planning and Acting in the Real World 
concurrently. For example, the Hit action could be described as follows: 
Action(Hzt(A, Ball), 
CONCURRENT:~H~~(B, Ball) 
PR~co~~:Approaching(Ball, [x, Y]) A 
At(A, [x, y]) 
EFFECT: Returned (Ball)) . 
Here, we have the prohibited-concurrency constraint that, during the execution of the Hit 
action, there can be no other Hit action by another agent. We can also require concurrent 
action, for example when two agents are needed to carry a cooler full of beverages to the 
tennis court. The description for this action says that agent A cannot execute a Carry action 
unless there is another agent B who is simultaneously executing a Carry of the same cooler: 
Action(Carry(A, cooler, here, there), 
CONCURRENT: Carry (B, cooler, here, there) 
PRECOND: At (A, here) A At (cooler, here) A 
 Cooler(coo1er) 
EFFECT:A~(A, there) A 
 At(cooler, there) A lAt(A, here) A 
-iAt(cooler, here)). 
With this representation, it is possible to create a planner that is very close to the POP partial- 
order planner. There are three differences: 
1. In addition to the temporal ordering relation A -i B, we allow A = B and A 
 5 B, 
meaning "concurrent" and "before or concurrent," respectively. 
2. When a new action has required concurrent actions, we must instantiate those actions, 
using new or existing actions in the plan. 
3. Prohibited concurrent actions are an additional source of constraints. Each constraint 
must be resolved by constraining conflicting actions to be before or after. 
This representation gives us the equivalent of POP for multibody domains. We could extend 
this approach with the refinements of the last two 
chapters-HTNs, partial observability, con- 
ditionals, execution monitoring, and replanning-but that is beyond the scope of this book. 
Coordination mechanisms 
The simplest method by which a group of agents can ensure agreement on a joint plan is 
CONVENTION to adopt a convention prior to engaging in joint activity. A convention is any constraint on 
the selection of joint plans, beyond the basic constraint that the joint plan must work if all 
agents adopt it. For example, the convention "stick to your side of the court" would cause 
the doubles partners to select plan 2, whereas the convention "one player always stays at the 
net" would lead them to plan 1. Some conventions, such as driving on the proper side of the 
SOCIAL LAWS road, are so widely adopted that they are considered social laws. Human languages can also 
be viewed as conventions. 
The conventions in the preceding paragraph are domain-specific and can be imple- 
mented by constraining the action descriptions to rule out violations of the convention. A 
more general approach is to use domain-independent conventions. For example, if each agent 
runs the same multibody planning algorithm with the same inputs, it can follow the conven- 
tion of executing the first feasible joint plan found, confident that the other agents will come

## [trang 482]

Section 12.7. 
 MultiAgent Planning 453 
to the same choice. A more robust but more expensive strategy would be to generate all joint 
plans and then pick the one, say, whose printed representation is alphabetically first. 
Conventions can also arise through evolutionary processes. For example, colonies of 
social insects execute very elaborate joint plans, which are facilitated by the common genetic 
makeup of the individuals in the colony. Conformity can also be enforced by the fact that 
deviation from conventions reduces evolutionary fitness, so that any feasible joint plan can 
become a stable equilibrium. Similar considerations apply to the development of human lan- 
guage, where the important thing is not which language each indavidual should speak, but the 
fact that all individuals speak the same language. One final example appears in the flocking 
behavior of birds. We can obtain a reasonable simulation if each bird agent (sometimes called 
a birdoid or boid) executes the following three rules with sorne method of combination: 
1. Separation: Steer away from neighbors when you start to get too close. 
2. Cohesion: Steer towards the average position of the neighbors. 
3. Alignment: Steer towards the average orientation (heading) of the neighbors. 
EMERGENT 
BEHAVIOR If all the birds execute the same policy, the floclc exhibits the emergent behavior of 
flying as a pseudo-rigid body with roughly constant density that does not disperse over time. 
As with insects, there is no need for each agent to possess the joint plan that models the 
actions of other agents. 
Typically, conventions are adopted to cover a universe of individual multiagent planning 
problems, rather than being developed anew for each problem. This can lead to inflexibility 
and breakdown, as can be seen sometimes in doubles tennis when the ball is roughly equidis- 
tant between the two partners. In the absence of an applicable convention, agents can use 
communication to achieve common knowledge of a feasible joint plan. For example, a dou- 
bles tennis player could shout "Mine!" or "Yours!" to indicate a preferred joint plan. We 
cover mechanisms for communication in more depth in Chapter 22, where we observe that 
communication does not necessarily involve a verbal exchange. For example, one player can 
communicate a preferred joint plan to the other simply by executing the first part of it. In our 
tennis problem, if agent A heads for the net, then agent B is obliged to go back to the base- 
line to hit the ball, because plan 2 is the only joint plan that begins with A's heading for the 
PLAN RECOGNITION net. This approach to coordination, sometimes called plan recognition, works when a single 
action (or short sequence of actions) is enough to determine a joint plan unambiguously. 
The burden for ensuring that the agents arrive at a successful joint plan can be placed 
either on the agent designers or on the agents themselves. In the former case, before the 
agents begin to plan, the agent designer should prove th~at the agents' policies and strategies 
will be successful. The agents themselves can be reactive if that works for the environment 
they exist in, and they need not have explicit models about the other agents. In the latter case, 
the agents are deliberative; they must prove or otherwise demionstrate that their plan will be 
effective, taking the other agents' reasoning into account. For example, in an environment 
with two logical agents A and B, they could both have the following definition: 
b'p, s 
Feasible(p, s) 
* 
CommonKnowledge( [A, B), 
Achzeves(p, s, Goal)) 
This says that in any situation s, the plan p is a feasible joint plan in that situation if it is 
common knowledge among the agents that p will achieve the goal. We need further axioms

## [trang 483]

454 Chapter 12. Planning and Acting in the Real World 
JOINT INTENTION to establish common knowledge of a joint intention to execute a particular joint plan; only 
then can agents begin to act. 
Competition 
Not all multiagent environments involve cooperative agents. Agents with conflicting utility 
COMPETITION functions are in competition with each other. One example of this is two-player zero-sum 
games, such as chess. We saw in Chapter 6 that a chess-playing agent needs to consider the 
opponent's possible moves for several steps into the future. That is, an agent in a competitive 
environment must (a) recognize that there are other agents, (b) compute some of the other 
agent's possible plans, (c) compute how the other agent's plans interact with its own plans, 
and (d) decide on the best action in view of these interactions. So competition, like coopera- 
tion, requires a model of the other agent's plans. On the other hand, there is no commitment 
to a joint plan in a competitive environment. 
Section 12.4 drew the analogy between games and conditional planning problems. The 
conditional planning algorithm in Figure 12.10 constructs plans that work under worst-case 
assumptions about the environment, so it can be applied in competitive situations where the 
agent is concerned only with success and failure. When the agent and its opponents are 
concerned about the cost of a plan, then minimax is appropriate. As yet, there has been little 
work on combining minimax with methods, such as POP and HTN planning, that go beyond 
the state-space search model used in Chapter 6. We will return to the question of competition 
in Section 17.6, which covers game theory. 
This chapter has addressed some of the complications of planning and acting in the real world. 
The main points are: 
Many actions consume resources, such as money, gas, or raw materials. It is convenient 
to treat these resources as numeric measures in a pool rather than try to reason about, 
say, each individual coin and bill in the world. Actions can generate and consume 
resources, and it is usually cheap and effective to check partial plans for satisfaction of 
resource constraints before attempting further refinements. 
Time is one of the most important resources. It can be handled by specialized schedul- 
ing algorithms, or scheduling can be integrated with planning. 
Hierarchical task network (HTN) planning allows the agent to take advice from the 
domain designer in the form of 
 decoinposition rules. This makes it feasible to create 
the very large plans required by many real-world applications. 
Standard planning algorithms assume complete and correct information and determin- 
istic, fully observable environments. Many domains violate this assumption. 
Incomplete information can be dealt with by planning to use sensing actions to obtain 
the information needed. Conditional plans allow the agent to sense the world during

## [trang 484]

Section 12.8. Summary 455 
execution to decide what branch of the plan to follow. :[n some cases, sensorless or 
conformant planning can be used to construct a 
plan that works without the need for 
perception. Both sensorless and conditional plans car1 be constructed by search in the 
space of belief states. 
Incorrect information results in unsatisfied preconditions for actions and plans. Exe- 
cution monitoring detects violations of the preconditions for successful completion of 
the plan. 
a A replanning agent uses execution monitoring and splices in repairs as needed. 
A continuous planning agent creates new goals as it goes and reacts in real time. 
Multiagent planning is necessary when there 
a.r~e other agents in the environment with 
which to cooperate, compete, or coordinate. Multibody planning constructs joint plans, 
using an efficient decomposition of joint action descriptions, but must be augmented 
with some form of coordination if two cooperative agents are to agree on which joint 
plan to execute. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
Planning 
 ~~ith continuous time was first dealt with bly DEVISER (Vere, 1983). The issue 
of systematic representation of time in plans was addressed by Dean et al. (1990) in the 
FORBIN system. NONLIN+ (Tate and Whiter, 1984) and SIPE (Wilkins, 1988, 1990) could 
reason about the allocation of limited resources to various plan steps. 0-PLAN (Bell and 
Tate, 1985), an HTN planner, had a uniform, general representation for constraints on time 
and resources. In addition to the Hitachi application mentioned in the text. 0-PLAN has 
been applied to software procurement planning at Pricle Waterhouse and back-axle assembly 
planning at Jaguar Cars. A number of hybrid planning-and-scheduling systems have been 
deployed: ISIS (Fox et al., 1982; Fox, 1990) has been used for job shop scheduling at West- 
inghouse, GARI (Descotte and Latombe, 1985) planned the machining and construction of 
mechanical parts, FORBIN was used for factory control, and NONLIN+ was used for naval 
logistics planning. 
After an initial flurry of theoretical work in the late 1980s, temporal planning made a 
comeback recently, when new algorithms and increased processing power made it feasible to 
attack practical applications. The two planners SAPA (Do artd 
K.ambhampati, 2001) and T4 
(Haslum and Geffner, 2001) both used forward state-space search with sophisticated heuris- 
tics to handle actions with durations and resources. An alternative is to use very expressive 
action languages, but guide them by human-written domain-specific heuristics, as is done 
by ASPEN (Fukunaga et al., 1997), HSTS (Jonsson et al., 2000), and 1xTeT (Ghallab and 
Laruelle, 1994). 
There is a long history of scheduling in aerospace. T-SCHED (Drabble, 1990) was used 
to schedule mission-command sequences for the 
Uos~r-I1 saltellite. OPTIMUM-AIV (Aarup 
et al., 1994.1 and PLAN-ERSI (Fuchs et al., 1990), both based on @PLAN, were used for 
spacecraft assembly and observation planning, respectively, 
;it the European Space Agency.

## [trang 485]

456 Chapter 12. Planning and Acting in the Real World 
SPIKE (Johnston and Adorf, 1992) was used for observation planning at NASA for the Hub- 
ble Space Telescope, while the Space Shuttle Ground Processing Scheduling System (Deale 
et al., 1994) does job-shop scheduling of up to 16,000 worker-shifts. Remote Agent (Muscet- 
tola et al., 1998) became the first autonomous planner-scheduler to control a spacecraft when 
it flew onboard the Deep Space One probe in 1999. The literature on job-shop scheduling in 
operations research is surveyed by Vaessens et al. (1996); theoretical results are presented by 
Martin and Shmoys (1996). 
MACROPS The facility in the STRIPS program for learning macrops-"macro-operators" consist- 
ing of a sequence of primitive steps-could be considered the first mechanism for hierarchi- 
cal planning (Fikes et al., 1972). Hierarchy was also used in the LAWALY system (Siklossy 
and Dreussi, 1973). The ABSTRIPS system (Sacerdoti, 1974) introduced the idea of an ab- 
ABSTRACTION 
HIERARCHY straction hierarchy, whereby planning at higher levels was permitted to ignore lower-level 
preconditions of actions in order to derive the general structure of a working plan. Austin 
Tate's Ph.D. thesis (197%) and work by Earl Sacerdoti (1977) developed the basic ideas of 
HTN planning in its modern form. Many practical planners, including 0-PLAN and SIPE, are 
HTN planners. Yang (1990) discusses properties of actions that make HTN planning efficient. 
Erol, Hendler, and Nau (1994, 1996) present a complete hierarchical decomposition planner 
as well as a range of complexity results for pure HTN planners. Other authors (Ambros- 
Ingerson and Steel, 1988; Young et al., 1994; Barrett and Weld, 1994; Kambhampati et al., 
1998) have proposed the hybrid approach taken in this chapter, in which decompositions are 
just another form of refinement that can be used in partial-order planning. 
Beginning with the work on macro-operators in STRIPS, one of the goals of hierarchical 
planning has been the reuse of previous planning experience in the form of generalized plans. 
The technique of explanation-based learning, described in depth in Chapter 19, has been 
applied in several systems as a means of generalizing previously computed plans, including 
SOAR (Laird et al., 1986) and PRODIGY (Carbonell et al., 1989). An alternative approach is 
to store previously computed plans in their original form and then reuse them to solve new, 
similar problems by analogy to the original problem. This is the approach taken by the field 
CASE-BASED 
PLANNING called case-based planning (Carbonell, 1983; Alterman, 1988; Hammond, 1989). Kamb- 
hampati (1994) argues that case-based planning should be analyzed as a form of refinement 
planning and provides a formal foundation for case-based partial-order planning. 
The unpredictability and partial observability of real environments was recognized early 
on in robotics projects that used planning techniques, including Shakey (Fikes et al., 1972) 
and FREDDY (Michie, 1974). The problem received more attention after the publication of 
McDermott's (1978a) influential article, Planning and Acting. 
Early planners, which lacked conditionals and loops, did not explicitly recognize the 
concept of conditional planning; but nevertheless they sometimes resorted to a coercive style 
in response to environmental uncertainty. Sacerdoti's NOAH used coercion in its solution to 
the "keys and boxes" problem, a planning challenge problem in which the planner knows little 
about the initial state. Mason (1993) argued that sensing often can and should be dispensed 
with in robotic planning, and described a sensorless plan that can move a tool into a specific 
position on a table by a sequence of tilting actions, regardless of the initial position. We 
describe this idea in the context of robotics. (See Figure 25.17.)

## [trang 486]

Section 12.8. Summary 457 
Goldman and Boddy (1996) introduced the term confbrmant planning for sensorless 
planners that handle uncertainty by coercing the world into known states, noting that sen- 
sorless plans are often effective even if the agent has sensol-s. The first moderately efficient 
conformant planner was Smith and Weld's (1998) Colnformant Graphplan or CGP. Ferraris 
and Giunchiglia (2000) and Rintanen (1999) 
indepen~dently developed 
SATplan-based con- 
formant planners. Bonet and Geffner (2000) describe a confclrmant planner based on heuristic 
search in the space of belief states, drawing on ideas first developed in the 1960s for partially 
observable Markov decision processes, or POMDPs (see Chapter 17). Currently, the fastest 
belief-state conformant planners, such as HSCP (Bertoli et al., 2001a), use binary decision 
diagrams (BDDs) (Bryant, 1992) to represent belief states arid are up to five orders of magni- 
tude faster than CGP. 
WARPLAN-C (Warren, 1976), a variant of WARPLAN, was one of the earliest planners 
to use conditional actions. Olawski and Gini (1990) lay out the major issues irivolved in 
conditional planning. 
The conditional planning approach described in the chapter is based on the efficient 
search algorithms for cyclic AND-OR graphs developed by Jirrtenez and Torras (2000) and 
Hansen and Zilberstein (2001). Bertoli et al. (2001b) describe a BDD-based approach that 
constructs conditional plans with loops. C-BURIDAN (Draper et al., 1994) handles condi- 
tional planning for actions with probabilistic outcomes, a problem also addressed under the 
heading of POMDPs (Chapter 17). 
There is a close relation between conditional planning and automated program synthe- 
sis; a number of references appear in Chapter 9. The two fields have been pursued sepa- 
rately, because of the enormous difference in cost between er;ecution of machine instructions 
and execution of actions by robot vehicles or manipulators. Linden (1991) attempts explicit 
cross-fertilization between the two fields. 
In retrospect, it is now possible to see how the major classical planning algorithms led to 
extended versions for domains involving uncertainty. Search[-based techniques led to search 
in belief space (Bonet and Geffner, 2000); SATPLAN led to stochastic SATPLAN (Majercik 
and Littman, 1999) and to planning using quantified Boolean logic (Rintanen, 1999); par- 
tial order planning led to UWL (Etzioni et al., 1992), CNL,P (Peot and Smith, 1992), and 
CASSANDRA (Pryor and Collins, 1996). GRAPHPLAN led to Sensory Graphplan or SGP 
(Weld et al.. 1998), but a full probabilistic GRAPHPLAN has yet to be developed. 
The earliest major treatment of execution monitoring was PLANEX (Fikes et al., 19721, 
which worked with the STRIPS planner to control the robot Shakey. PLANEX used triangle 
tables-essentially an efficient storage mechanism for the plan preconditions at each point 
in the plan-to allow recovery from partial execution failure without complete replanning. 
Shakey's model of execution is discussed further in Chapter 25. The NASL planner (McDer- 
mott, 1978a) treated a planning problem simply as a specification for carrying out a complex 
action, so that execution and planning were 
completeljr unified. It used theorem proving to 
reason about these cornplex actions. 
SIPE (System for Interactive Planning and Executilon monitoring) (Wilkins, 19138, 1990) 
was the first planner to deal systematically with the problem of replanning. It has been used in

## [trang 487]

45 8 Chapter 12. Planning and Acting in the Real World 
demonstration projects in several domains, including planning operations on the flight deck 
of an aircraft carrier and job-shop scheduling for an Australian beer factory. Another study 
used SIPE to plan the construction of multistory buildings, one of the most complex domains 
ever tackled by a planner. 
IPEM (Integrated Planning, Execution, and Monitoring) (Ambros-Ingerson and Steel, 
1988) was the first system to integrate partial-order planning and execution to yield a con- 
tinuous planning agent. Our CONTINUOUS-POP-AGENT combines ideas from IPEM, the 
PUCCINI planner (Golden, 1998), and the CYPRESS system (Wilkins et al., 1995). 
In the mid-1980s, it was believed by some that partial-order planning and related tech- 
niques could never run fast enough to generate effective behavior for an agent in the real world 
REACTIVEPLANNING (Agre and Chapman, 1987). Instead, reactive planning systems were proposed; in their ba- 
sic form, these are reflex agents, possibly with internal state, that can be implemented with 
any of a variety of representations for condition-action rules. Brooks's (1986) subsumption 
architecture (see Chapters 7 and 25) used layered finite-state machines in legged and wheeled 
robots to control their locomotion and avoid obstacles. Pengi (Agre and Chapman, 1987) was 
able to play a (fully observable) video game using Boolean circuits combined with a "visual" 
representation of current goals and the agent's internal state. 
"Universal plans" (Schoppers, 1987) were developed as a lookup-table method for re- 
POLICIES active planning, but turned out to be a rediscovery of the idea of policies that had long been 
used in Markov decision processes. A universal plan (or a policy) contains a mapping from 
any state to the action that should be taken in that state. Ginsberg (1989) made a spirited at- 
tack on universal plans, including intractability results for some formulations of the reactive 
planning problem. Schoppers (1989) made an equally spirited reply. 
As is often the case, a hybrid approach resolves the controversy. Using well-designed 
hierarchies, HTN planners, such as PRS (Georgeff and Lansky, 1987) and RAP (Firby, 
1996), as well as continuous planning agents, can achieve reactive response times and com- 
plex long-range planning behavior in many problem domains. 
Multiagent planning has leaped in popularity in recent years, although it does have a 
long history. Konolige (1982) provided a formalization of multiagent planning in first-order 
logic, while Pednault (1986) gave a STRIPS-style description. The notion of joint intention, 
which is essential if agents are to execute a joint plan, comes from work on communicative 
acts (Cohen and Levesque, 1990; Cohen et al., 1990). Our presentation of multibody partial- 
order planning is based on the work of Boutilier and Brafman (2001). 
We have barely skimmed the surface of work on negotiation in multiagent planning. 
Durfee and Lesser (1989) discuss how tasks can be shared out among agents by negotiation. 
Kraus et al. (1991) describe a system for playing Diplomacy, a board game requiring nego- 
tiation, coalition formation and dissolution, and dishonesty. Stone (2000) shows how agents 
can cooperate as teammates in the competitive, dynamic, partially observable environment of 
robotic soccer. (Weiss, 1999) is a book-length overview of multiagent systems. 
The boid model on page 453 is due to Reynolds (1987), who won an Academy Award 
for its application to flocks of bats and swarms of penguins in Batman Returns.

## [trang 488]

Section 12.8. Summary 459 
12.1 Examine carefully the representation of time aind resources in Section 12.1. 
a. Why is it a good idea to have 
Duration(d) be 
a11 effect of an action, rather than having 
a separate field in the action of the form DURA.TION: d? (Hint: Consider conditional 
effects and disjunctive effects.) 
b. Why is 
 RESOURCE:^ a separate field in the action, rather than being an effect? 
CONSUMABLE 
RESOURCE 12.2 A consumable resource is a resource that is (partially) used up by an action. For 
example, attaching engines to cars requires screws. The screws, once used, are not available 
for other attachments. 
a. Explain how to modify the representation in Fi,gure 12.3 so that there are KO0 screws 
initially, engine 
El requires 40 screws, and engine 
E:2 requires 50 screws. 'The + and 
- function symbols may be used in effect literals for resources. 
b. Explain how the definition of conflict between causal links and actions in partial-order 
planning must be modified to handle consumabl~: resources. 
c. Some actions-for example, resupplying the factory with screws or refueling a car- 
can irzcrease the availability of resources. A reslource is monotonically non-increasing 
if no action increases it. Explain how to use this property to prune the search space. 
12.3 Give decompositions for the HireBuilder and GetPernzit steps in Figure 12.7, and show 
how the decomposed subplans connect into the overalll plan. 
12.4 Give an example in the house-building domain of 
 two1 abstract subplans that cannot be 
merged into a consistent plan without sharing steps. (.Hint: Places where two physical parts 
of the house come together are also places where two subplalns tend to interact.) 
12.5 Some people say an advantage of HTN planning is that it can solve problems like "tike 
a round trip from Los Angeles to New York and bac8c" that are hard to express in non-HTN 
notations because the start and goal states would be the same 
(At(LA)). Can you think of a 
way to represent and solve this problem without HTNs? 
12.6 Show how a standard STRIPS action description can be rewritten as an HTN decompo- 
sition, using the notation 
Achieve(p) to denote the actilvity of' achieving the condition p. 
12.7 Some of the operations in standard programming languages can be modeled as actions 
that change the state of the world. For example, the assignment operation copies the contents 
of a memory location, while the print operation changes the state of the output stream. A 
program consisting of these operations can also be considered as a plan, whose goal is given 
by the specification of the program. Therefore, planning algorithms can be used to construct 
programs that achieve a given specification. 
a. Write an operator schema for the assignment operator (assigning the value of one vari- 
able to another). Remember that the original value will be overwritten!

## [trang 489]

460 Chapter 12. Planning and Acting in the Real World 
b. Show how object creation can be used by a planner to produce a plan for exchanging 
the values of two variables using a temporary variable. 
12.8 Consider the following argument: In a framework that allows uncertain initial states, 
disjunctive effects are just a notational convenience, not a source of additional representa- 
tional power. For any action schema a with disjunctive effect P V Q, we could always replace 
it with the conditional effects when R: P A when 1R: Q, which in turn can be reduced to 
two regular actions. The proposition R stands for a random proposition that is unknown in 
the initial state and for which there are no sensing actions. Is this argument correct? Consider 
separately two cases, one in which only one instance of action schema a is in the plan, the 
other in which more than one instance is. 
12.9 Why can't conditional planning deal with unbounded indeterminacy? 
12.10 In the blocks world we were forced to introduce two STRIPS actions, Move and 
MoveToTable, in order to maintain the Clear predicate properly. Show how conditional 
effects can be used to represent both of these cases with a single action. 
12.11 Conditional effects were illustrated for the Suck action in the vacuum world-which 
square becomes clean depends on which square the robot is in. Can you think of a new set of 
propositional variables to define states of the vacuum world, such that Suck has an uncondi- 
tional description? Write out the descriptions of Suck, Left, and Right, using your proposi- 
tions, and demonstrate that they suffice to describe all possible states of the world. 
12.12 Write out the full description of Suck for the double Murphy vacuum cleaner that 
sometimes deposits dirt when it moves to a clean destination square and sometimes deposits 
dirt if Suck is applied to a clean square. 
12.13 Find a suitably dirty carpet, free of obstacles, and vacuum it. Draw the path taken 
by the vacuum cleaner as accurately as you can. Explain it, with reference to the forms of 
planning discussed in this chapter. 
12.14 The following quotes are from the backs of shampoo bottles. Identify each as an 
unconditional, conditional, or execution monitoring plan. (a) "Lather. Rinse. Repeat." (b) 
"Apply shampoo to scalp and let it remain for several minutes. Rinse and repeat if necessary." 
(c) "See a doctor if problems persist." 
12.15 The AND-OR-GRAPH-SEARCH algorithm in Figure 12.10 checks for repeated states 
only on the path from the root to the current state. Suppose that, in addition, the algorithm 
were to store every visited state and check against that list. (See GRAPH-SEARCH in Fig- 
ure 3.19 for an example.) Determine the information that should be stored and how the 
algorithm should use that information when a repeated state is found. (Hint: You will need to 
distinguish at least between states for which a successful subplan was constructed previously 
and states for which no subplan could be found.) Explain how to use labels to avoid having 
multiple copies of subplans. 
12.16 Explain precisely how to modify the AND-OR-GRAPH-SEARCH algorithm to gener- 
ate a cyclic plan if no acyclic plan exists. You will need to deal with three issues: labeling

## [trang 490]

Section 12.8. Summary 46 1 
the plan steps so that a cyclic plan can point back tc~ an earlier part of the plan, modifying 
OR-SEARCH so that it continues to look for acyclic plans after finding a cyclic plan, and 
augmenting the plan representation to indicate whether a plan is cyclic. Show how your al- 
gorithm works on (a) the triple Murphy vacuum world, and (b) the alternate double Murphy 
vacuum world. You might wish to use a computer implementation to check your results. Can 
the plan for case (b) be written using standard loop syntax? 
12.17 Specify in full the belief state update procedur~e for partially observable environments. 
That is, the method for computing the new belief state representation (as a list of knowledge 
propositions) from the current belief-state representation and an action description with con- 
ditional effects. 
12.18 Write action descriptions, analogous to Equation (12.2), for the Right and Suck ac- 
tions. Also write a description for 
 CheckLocation, analogous to Equation (12.3). Repeat 
using the alternative set of propositions from Exercise 12.11. 
12.19 Look at the list on page 445 of things that the replanning agent can't do. Sketch an 
algorithm that can handle one or more of them. 
12.20 Consider the following problem: A patient arrives at the doctor's office with symp- 
toms that could have been caused either by dehydration or by disease D (but not both). There 
are two possible actions: Drink, which unconditionally cures dehydration, and Medicate, 
which cures disease D, but has an undesirable side-effect if taken when the patient is dehy- 
drated. Write the problem description in PDDL, and dl~agranl a sensorless plan that solves the 
problem, enumerating all relevant possible worlds. 
12.21 To the medication problem in the previous exercise, add a Test action that has the 
conditional effect 
 CultureGrowth when Disease is true and in any case has the perceptual 
effect Known ( Culture Growth). Diagram a conditional plan that solves the problem and 
minimizes the use of the Medicate action.
