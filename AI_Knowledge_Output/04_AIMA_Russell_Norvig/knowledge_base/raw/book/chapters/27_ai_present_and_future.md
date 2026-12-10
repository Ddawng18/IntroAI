---
source: AIMA 2nd edition PDF
pdf_pages: 997-1005
book_pages: 968-976
section: Chapter 27. AI: Present and Future (book p.968)
---

# Chapter 27. AI: Present and Future (book p.968)

> Trích xuất thô từ PDF gốc, trang PDF 997–1005 (trang sách 968–976). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 997]

AI: PRESENT AND 
27 
 FUTURE 
In which we take stock of where we are and where we are going, this being a good 
thing to do before continuing. 
In Part I, we proposed a unified view of A1 as rational agent design. We showed that 
the design problem depends on the percepts and actions available to the agent, the goals that 
the agent's behavior should satisfy, and the nature of the environment. A variety of differ- 
ent agent designs are possible, ranging from reflex agents to fully deliberative, 
knowledge- 
based agents. Moreover, the components of these designs can have a number of different 
instantiations-for example, logical, probabilistic, or "neural." The intervening chapters pre- 
sented the principles by which these components operate. 
For all the agent designs and components, there has been tremendous progress both in 
our scientific understanding and in our technological capabilities. In this chapter, we stand 
back from the details and ask, "Will all this progress lead to a general-purpose intelligent 
agent that can pe$orm well in a wide variety of environments? Section 27.1 looks at the 
components of an intelligent agent to assess what's known and what's missing. Section 27.2 
does the same for the overall agent architecture. Section 27.3 asks whether "rational agent 
design" is the right goal in the first place. (The answer is, "Not really, but it's OK for now.") 
Finally, Section 27.4 examines the consequences of success in our endeavors. 
Chapter 2 presented several agent designs and their components. To focus our discussion 
here, we will look at the utility-based agent, which we show again in Figure 27.1. This 
is the most general of our agent designs; we will also consider its extension with learning 
capabilities, as depicted in Figure 2.15. 
Interaction with the environment through sensors and actuators: For much of the his- 
tory of AI, this has been a glaring weak point. With a few honorable exceptions, A1 systems 
were built in such a way that humans had to supply the inputs and interpret the outputs, while 
robotic systems focused on low-level tasks in which high-level reasoning and planning were 
largely absent. This was due in part to the great expense and engineering effort required

## [trang 998]

Section 27.1. Agent Components 969 
Figure 27.1 A model-based, utility-based agent, as first presented in Figure 2.14. 
IDENTITY 
UNCERTAINTY 
to get real robots to work at all. The situation has changed rapidly in recent years with the 
availability of ready-made programmable robots, such as the four-legged robots shown in Fig- 
ure 25.4(b). These, in turn, have benefited from small, cheap, high-resolution CCD cameras 
and compact, reliable motor drives. MEMS (micro-electromechanical systems) technology 
has supplied miniaturized accelerometers and gyroscopes and is now producing actuators 
that will, for example, power an artificial flying insect. (It may also be possible to combine 
millions of MEMS actuators to produce very powerful macroscopic actuators.) For physical 
environments, then, A1 systems no longer have a real excuse. Furthermore, an entirely new 
environment-the Internet-has become available. 
Keeping track of the state of the world: This is one of the core capabilities required 
for an intelligent agent. It requires both perception and updating of internal representations. 
Chapter 7 described methods for keeping track of worlds described by propositional logic; 
Chapter 10 extended this to first-order logic; and Chapter 15 described filtering algorithms 
for tracking uncertain environments. These filtering tools are: required when real (and there- 
fore imperfect) perception is involved. Current filtering and perception algorithms can be 
combined to do a reasonable job of reporting low-level predicates such as "the cup is on the 
table" but we have some way to go before they can report that "Dr. Russell is having a cup 
of tea with Dr. Norvig." Another problem is that, although approximate filtering algorithms 
can handle quite large environments, they are still essentially propositional-like proposi- 
tional logic, they do not represent objects and relations explicitly. Chapter 14 explained how 
probability and first-order logic can be combined to solve this problem; we expect that the 
application of these ideas for tracking complex environments will yield huge benefits. Inci- 
dentally, as soon as we start talking about objects in an uncertain environment, we encounter 
identity uncertainty-we don't know which object is which. This problem has been largely 
ignored in logic-based AI, where it has generally been assumed that percepts incorporate 
constant symbols that identify the objects.

## [trang 999]

970 Chapter 27. AI: Present and Future 
Projecting, evaluating, and selecting jitture courses of action: The basic knowledge 
representation requirements here are the same as for keeping track of the world; the primary 
difficulty is coping with courses of action-such as having a conversation or a cup of tea- 
that consist eventually of thousands or millions of primitive steps for a real agent. It is only 
by imposing hierarchical structure on behavior that we humans cope at all. Some of the 
planning algorithms in Chapter 12 use hierarchical representations and first-order representa- 
tions to handle problems of this scale; on the other hand, the algorithms given in Chapter 17 
for decision making under uncertainty are essentially using the same ideas as the state-based 
search algorithms of Chapter 3. There is clearly a great deal of work to do here, perhaps 
along the lines of recent developments in hierarchical reinforcement learning. 
Utility as an expression of preferences: In principle, basing rational decisions on the 
maximization of expected utility is completely general and avoids many of the problems of 
purely goal-based approaches, such as conflicting goals and uncertain attainment. As yet, 
however, there has been very little work on constructing realistic utility functions-imagine, 
for example, the complex web of interacting preferences that must be understood by an agent 
operating as an office assistant for a human being. It has proven very difficult to decompose 
preferences over complex states in the same way that Bayes nets decompose beliefs over 
complex states. One reason may be that preferences over states are really compiled from 
preferences over state histories, which are described by reward functions (see Chapter 17). 
Even if the reward function is simple, the corresponding utility function may be very complex. 
This suggests that we take seriously the task of knowledge engineering for reward functions 
as a way of conveying to our agents what it is that we want them to do. 
Learning: Chapters 18 to 20 described how learning in an agent can be formulated 
as inductive learning (supervised, unsupervised, or reinforcement-based) of the functions 
that constitute the various components of the agent. Very powerful logical and statistical 
techniques have been developed that can cope with quite large problems, often reaching or 
exceeding human capabilities in the identification of predictive patterns defined on a given 
vocabulary. On the other hand, machine learning has made very little progress on the im- 
portant problem of constructing new representations at levels of abstraction higher than the 
input vocabulary. For example, how can an autonomous robot generate useful predicates such 
as Ofice and Cafe if they are not supplied to it by humans? Similar considerations apply 
to learning behavior-HavingACupOfTea is an important high-level action, but how does 
it get into an action library that initially contains much simpler actions such as RaiseArm 
and Swallow? Unless we understand such issues, we are faced with the daunting task of 
constructing large commonsense knowledge bases by hand. 
It is natural to ask, "Which of the agent architectures in Chapter 2 should an agent use?" 
The answer is, "All of them!" We have seen that reflex responses are needed for situations 
in which time is of the essence, whereas knowledge-based deliberation allows the agent to

## [trang 1000]

Section 27.2. Agent Architectures 97 1 
HYBRID 
ARCHITECTURE plan ahead. A complete agent must be able to do both, using a hybrid architecture. One 
important property of hybrid architectures is that the boundaries between different decision 
components are not fixed. For example, compilation continually converts declarative in- 
formation at the deliberative level into more efficient representations, eventually reaching the 
reflex level-see Figure 27.2. (This is the purpose of explanation-based learning, as discussed 
in Chapter 19.) Agent architectures such as SOAR (Laird et al., 1987) and THEO (Mitchell, 
1990) have exactly this structure. Every time they solve a problem by explicit deliberation, 
they save away a generalized version of the solution for use by the reflex component. A 
less studied problem is the reversal of this process: when the environment changes, learned 
reflexes may no longer be appropriate and the agent 
must return to the deliberative level to 
produce new behaviors. 
Knowledge-based 
Actions 
Figure 27.2 Compilation serves to convert deliberative decision making into more effi- 
 I 
cient, reflexive mechanisms. 
 1 
Agents also need ways to control their own 
deliberations. They must be able to cease 
deliberating when action is demanded, and they must be able to use the time available for 
deliberation to execute the most profitable computations. For example, a taxi-driving agent 
that sees an accident ahead must decide in a split second either to brake or to take evasive 
action. It should also spend that split second thinlung about the most important questions, 
such as whether the lanes to the left and right are clear and whether there is a large truck 
close behind, rather than worrying about wear and tear on the tires or where to pick up the 
REAL-TIME AI next passenger. These issues are usually studied under the heading of real-time AI. As A1 
systems move into more complex domains, all problems will become real-time, because the 
agent will never have long enough to solve the decision problem exactly. 
Clearly, there is a pressing need for methods that work in more general decision-making 
situations. Two promising techniques have emerged in recent years. The first involves the use 
ANUlME 
ALGORITHMS of anytime algorithms (Dean and Boddy, 1988; Horvitz, 1'987). An anytime algorithm is 
an algorithm whose output quality improves gradually over time, so that it has a reasonable 
decision ready whenever it is interrupted. Such algorithms are controlled by a metalevel deci- 
sion procedure that assesses whether further computation is worthwhile. Iterative deepening 
search in game playing provides a simple example of ari anytime algorithm. More complex 
systems, composed of many such algorithms working together, can also be constructed (Zil- 
DECISION- 
THEORETIC 
METAREASONING berstein and Russell, 1996). The second technique is decision-theoretic metareasoning

## [trang 1001]

972 Chapter 27. AI: Present and Future 
REFLECTIVE 
ARCHITECTURE 
(Horvitz, 1989; Russell and Wefald, 1991 ; Horvitz and Breese, 1996). This method applies 
the theory of information value (Chapter 16) to the selection of computations. The value of a 
computation depends on both its cost (in terms of delaying action) and its benefits (in terms 
of improved decision quality). Metareasoning techniques can be used to design better search 
algorithms and to guarantee that the algorithms have the anytime property. Metareasoning is 
expensive, of course, and compilation methods can be applied so that the overhead is small 
compared to the costs of the computations being controlled. 
Metareasoning is but one aspect of a general reflective architecture-that is, an archi- 
tecture that enables deliberation about the computational entities and actions occurring within 
the architecture itself. A theoretical foundation for reflective architectures can be built by 
defining a joint state space composed from the environment state and the computational state 
of the agent itself. Decision-making and learning algorithms can be designed that operate 
over this joint state space and thereby serve to implement and improve the agent's compu- 
tational activities. Eventually, we expect task-specific algorithms such as alpha-beta search 
and backward chaining to disappear from A1 systems, to be replaced by general methods that 
direct the agent's computations toward the efficient generation of high-quality decisions. 
27.3 ARE WE GOING IN THE RIGHT DIRECTION? 
The preceding section listed many advances and many opportunities for further progress. But 
where is this all leading? Dreyfus (1992) gives the analogy of trying to get to the moon by 
climbing a tree; one can report steady progress, all the way to the top of the tree. In this 
section, we consider whether AI's current path is more like a tree climb or a rocket trip. 
In Chapter 1, we said that our goal was to build agents that act rationally. However, we 
also said that 
. . . achieving perfect rationality-always doing the right thing-is not feasible in compli- 
cated environments. The computational demands are just too high. For most of the book, 
however, we will adopt the working hypothesis that perfect rationality is a good starting 
point for analysis. 
Now it is time to consider again what exactly the goal of A1 is. We want to build agents, but 
with what specification in mind? Here are four possibilities: 
PERFECT 
RATIONALITY Perfect rationality. A perfectly rational agent acts at every instant in such a way as to 
maximize its expected utility, given the information it has acquired from the environment. We 
have seen that the calculations necessary to achieve perfect rationality in most environments 
are too time-consuming, so perfect rationality is not a realistic goal. 
CALCULATIVE 
RATIONALITY Calculative rationality. This is the notion of rationality that we have used implicitly 
in designing logical and decision-theoretic agents. A calculatively rational agent eventually 
returns what would have been the rational choice at the beginning of its deliberation. This is 
an interesting property for a system to exhibit, but in most environments, the right answer at 
the wrong time is of no value. In practice, A1 system designers are forced to compromise on 
decision quality to obtain reasonable overall performance; unfortunately, the theoretical basis

## [trang 1002]

Section 27.3. Are We Going in the Right Direction? 973 
of calculative rationality does not provide a well-founded way to make such compromises. 
BOUNDED 
RATIONALITY Bounded rationality. Herbert Simon (1957) rejected the notion of perfect (or even ap- 
proximately perfect) rationality and replaced it with bounded rationality, a descriptive theory 
of decision making by real agents. He wrote, 
The capacity of the human mind for formulating and solving complex problems is very 
small compared with the size of the problems whose solution is required for objectively 
rational behavior in the real world-or even for a reasonabte approximation to such ob- 
jective rationality. 
He suggested that bounded rationality works primarily by satisficing-that is, deliberating 
only long enough to come up with an answer that is "good enough." Simon won the Nobel 
prize in economics for this work and has written about it in depth (Simon, 1982). It appears 
to be a useful model of human behaviors in many cases. It is not a formal specification 
for intelligent agents, however, because the definition of "good enough" is not given by the 
theory. Furthermore, satisficing seems to be just one of a large range of methods used to cope 
with bounded resources. 
BOUNDED 
OPTIMAUTY Bounded optimality (BO). A bounded optimal agent behaves as well as possible, given 
its computational resources. That is, the expected utility of the agent program for a bounded 
optimal agent is at least as high as the expected utility of any other agent program running on 
the same machine. 
Of these four possibilities, bounded optimality seems to offer the best hope for a strong 
theoretical foundation for AI. It has the advantage of being possible to achieve: there is always 
at least one best program-something that perfect rationality lacks. Bounded optimal agents 
are actually useful in the real world, whereas calculatively rational agents usually are not, and 
satisficing agents might or might not be, depending on their own whims. 
The traditional approach in A1 has been to start with calculative rationality and then 
make compromises to meet resource constraints. If the problems imposed by the constraints 
are minor, one would expect the final design to be similar to a BO agent design. But as the re- 
source constraints become more 
critical--e.g., as the environment becomes more 
complex- 
one would expect the two designs to diverge. In the theory of bounded optimality, these 
constraints can be handled in a principled fashion. 
As yet, little is known about bounded optimality. It is possible to construct bounded 
optimal programs for very simple machines and for somewhat restricted kinds of environ- 
ments (Etzioni, 1989; Russell et al., 1993), but as yet we have no idea what BO programs 
are like for large, general-purpose computers in complex environments. If there is to be a 
constructive theory of bounded optimality, we have to hope that the design of bounded op- 
timal programs does not depend too strongly on the details of the computer being used. It 
would make scientific research very difficult if adding a few kilobytes of memory to a giga- 
byte machine made a significant difference to the design of the BO program. One way to 
make sure this cannot happen is to be slightly more relaxed about the criteria for bounded 
optimality. By analogy with the notion of asymptotic complexity (Appendix A), we can de- 
ASYMPTOTIC 
BOUNDED 
OPTlMALlTY fine asymptotic bounded optimality (ABO) as follows (Russell and Subramanian, 1995). Suppose a program P is bounded optimal for a machine M in a class of environments E,

## [trang 1003]

974 Chapter 27. AI: Present and Future 
where the complexity of environments in E is unbounded. Then program P' is ABO for M 
in E if it can outperform P by running on a machine kM that is k times faster (or larger) 
than M. Unless k were enormous, we would be happy with a program that was ABO for 
a nontrivial environment on a nontrivial architecture. There would be little point in putting 
enormous effort into finding BO rather than ABO programs, because the size and speed of 
available machines tends to increase by a constant factor in a fixed amount of time anyway. 
We can hazard a guess that BO or ABO programs for powerful computers in complex 
environments will not necessarily have a simple, elegant structure. We have already seen that 
general-purpose intelligence requires some reflex capability and some deliberative capability, 
a variety of forms of knowledge and decision making, learning and compilation mechanisms 
for all of those forms, methods for controlling reasoning, and a large store of domain-specific 
knowledge. A bounded optimal agent must adapt to the environment in which it finds itself, 
so that eventually its internal organization will reflect optimizations that are specific to the 
particular environment. This is only to be expected, and it is similar to the way in which 
racing cars restricted by engine capacity have evolved into extremely complex designs. We 
suspect that a science of artificial intelligence based on bounded optimality will involve a 
good deal of study of the processes that allow an agent program to converge to bounded 
optimality and perhaps less concentration on the details of the messy programs that result. 
In sum, the concept of bounded optimality is proposed as a formal task for 
A1 research 
that is both well defined and feasible. Bounded optimality specifies optimal programs rather 
than optimal actions. Actions are, after all, generated by programs, and it is over programs 
that designers have control. 
In David Lodge's Small World (1984), a novel about the academic world of literary criticism, 
the protagonist causes consternation by asking a panel of eminent but contradictory literary 
theorists the following question: "What ifyou were right?" None of the theorists seems to 
have considered this question before, perhaps because debating unfalsifiable theories is an 
end in itself. Similar confusion can sometimes be evoked by asking 
A1 researchers, "What 
if you 
 succeed?'AI is fascinating, and intelligent computers are clearly more useful than 
unintelligent computers, so why worry? 
As Section 26.3 relates, there are ethical issues to consider. Intelligent computers are 
more powerful, but will that power be used for good or ill? Those who strive to develop 
A1 have a responsibility to see that the impact of their work is a positive one. The scope of 
the impact will depend on the degree of success of AI. Even modest successes in 
A1 have 
already changed the ways in which computer science is taught (Stein, 2002) and software 
development is practiced. A1 has made possible new applications such as speech recognition 
systems, inventory control systems, surveillance systems, robots, and search engines. 
We can expect that medium-level successes in A1 would affect all kinds of people in 
their daily lives. So far, computerized communication networks, such as cell phones and the

## [trang 1004]

Section 27.4. What if A1 Does Succeed? 975 
Internet, have had this kind of pervasive effect on society, but A1 has not. We can imagine that 
truly useful personal assistants for the office or the home would have a large positive impact 
on people's lives, although they might cause some economic dislocation in the short term. A 
technological capability at this level might also be applied to .the development of autonomous 
weapons, which many view as an undesirable development. 
Finally, it seems likely that a large-scale success in AI--the creation of human-level in- 
telligence and beyond-would change the lives of a majority of humankind. The very nature 
of our work and play would be altered, as would our view of intelligence, consciousness, and 
the future destiny of the human race. At this level, A1 systems could pose a more direct threat 
to human autonomy, freedom, and even survival. For these reasons, we cannot divorce A1 
research from its ethical consequences. 
Which way will the future go? Science fiction authors seem to favor dystopian futures 
over utopian ones, probably because they make for more interesting plots. But so far, A1 
seems to fit in with other revolutionary technologies (printing, plumbing, air travel, telephony) 
whose negative repercussions are outweighed by their positive aspects. 
In conclusion, we see that A1 has made great progress in its short history, but the final 
sentence of Alan Turing's essay on Computing Machinery and Intelligence is still valid today: 
We can see only a short distance ahead, but we can see that much remains to be done.

## [trang 1005]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*
