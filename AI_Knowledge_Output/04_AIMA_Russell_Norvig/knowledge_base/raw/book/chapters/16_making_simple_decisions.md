---
source: AIMA 2nd edition PDF
pdf_pages: 613-641
book_pages: 584-612
section: Chapter 16. Making Simple Decisions (book p.584)
---

# Chapter 16. Making Simple Decisions (book p.584)

> Trích xuất thô từ PDF gốc, trang PDF 613–641 (trang sách 584–612). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 613]

MAKING SIMPLE 
16 
 mcmms 
In which we see how an agent should make decisions so that it gets what it wants- 
on average, at least. 
In this chapter, we return to the idea of utility theory that was introduced in Chapter 13 and 
show how it is combined with probability theory to yield a decision-theoretic agent-an agent 
that can make rational decisions based on what it believes and what it wants. Such an agent 
can make decisions in contexts where uncertainty and conflicting goals leave a logical agent 
with no way to decide. In effect, a goal-based agent has a binary distinction between good 
(goal) and bad (non-goal) states, while a decision-theoretic agent has a continuous measure 
of state quality. 
Section 16.1 introduces the basic principle of decision theory: the maximization of 
expected utility. Section 16.2 shows that the behavior of any rational agent can be captured 
by supposing a utility function that is being maximized. Section 16.3 discusses the nature of 
utility functions in more detail, and in particular their relation to individual quantities such as 
money. Section 16.4 shows how to handle utility functions that depend on several quantities. 
In Section 16.5, we describe the implementation of decision-making systems. In particular, 
we introduce a formalism called decision networks (also known as influence diagrams) 
that extends Bayesian networks by incorporating actions and utilities. The remainder of the 
chapter discusses issues that arise in applications of decision theory to expert systems. 
16.1 COMBINING BELIEFS AND DESIRES UNDER UNCERTAINTY 
In the Port-Royal Logic, written in 1662, the French philosopher Arnauld stated 
To judge what one must do to obtain a good or avoid an evil, it is necessary to consider 
not only the good and the evil in itself, but also the probability that it happens or does not 
happen; and to view geometrically the proportion that all these things have together. 
Modern texts talk of utility rather than good and evil, but the principle is exactly the same. An 
agent's preferences between world states are captured by a utility function, which assigns

## [trang 614]

Section 16.1. Combining Beliefs and Desires under Uncertainty 585 
a single number to express the desirability of a state. Utilities are combined with outcome 
probabilities of actions to give an expected utility for each action. 
We will use the notation U(S) to denote the utility of state S according to the agent 
that is making the decisions. For now, we will consider states as complete snapshots of the 
world, similar to the situations of Chapter 10. This will simplify our initial discussions, but 
it can become rather cumbersome to specify the utility of each possible state separately. In 
Section 16.4, we will see how states can be decomposed under some circumstances for the 
purpose of assigning utilities. 
A nondeterministic action A will have possible outcome states Result, (A), where the 
index i ranges over the different outcomes. Prior to the execution of A, the agent assigns prob- 
ability 
P(Result, (A) 
I Do (A), E) to each outcome, where E summarizes the agent's available 
evidence about the world and Do(A) is the proposition that action A is executed in the current 
EXPECTEDUTILITY state. Then we can calculate the expected utility of the action given the evidence, 
E'U(A1 E), 
using the following formula: 
EU(A1E) = 
~(~esult,(~)l~o(~), E) 
U(Result,(A)) . (16.1) 
2 
EXPECTED The principle of maximum expected utility (MEU) says that a rational agent should choose UTILITY 
an action that maximizes the agent's expected utility. If we wanted to choose the best se- 
quence of actions using this equation we would have to enumerate all action sequences and 
choose the best; this is clearly infeasible for long sequences. Therefore, this chapter will 
focus on simple decisions (usually a single action) and the next chapter will introduce new 
techniques for efficiently dealing with action sequences. 
In a sense, the MEU principle could be seen as defining all of AI. All an intelligent 
agent has to do is calculate the various quantities, maximize utility over its actions, and away 
it goes. But this does not mean that the A1 problem is solved by the definition! 
Although the MEU principle defines the right action to take in any decision problem, 
the computations involved can be prohibitive, and it is som~etimes difficult even to formu- 
late the problem completely. Knowing the initial state of the world requires perception, 
learning, knowledge representation, and inference. Computing 
 P(Result, (A) 
1 Do (A), E) 
requires a complete causal model of the world and, as we saw in Chapter 14, NP-hard in- 
ference in Bayesian networks. Computing the utility of each state, 
 U(Result,(il)), often 
requires searching or planning, because an agent does not know how good a state is until it 
knows where it can get to from that state. So, decision theory is not a panacea that solves the 
A1 problem. On the other hand, it does provide a framework mto which we can see where all 
the components of an A1 system fit. 
The MEU principle has a clear relation to the ideal of performance measures introduced 
in Chapter 2. The basic idea is very simple. Consider t~he environments that could lead to an 
agent having a given percept history, and consider the different agents that we could design. 
If an agent maximizes a utility function that correctly reflects the performance measure by 
which its behavior is being judged, then it will achieve the 
higrhestpossible performance score 
if we average over the environments in which the agent 
cou1,d be placed. This is the central 
justification for the MEU principle itself. While the claim may seem tautological, it does in 
fact embody a very important transition from a global, external criterion of rationality-the

## [trang 615]

5 86 Chapter 16. Making Simple Decisions 
performance measure over environment histories-to a local, internal criterion involving the 
maximization of a utility function applied to the next state. 
ONE-SHOT 
DECISIONS In this chapter, we will be concerned only with single or one-shot decisions, whereas 
Chapter 2 defined performance measures over environment histories, which usually involve 
many decisions. In the next chapter, which covers the case of sequential decisions, we will 
show how these two views can be reconciled. 
Intuitively, the principle of Maximum Expected Utility (MEU) seems like a reasonable way 
to make decisions, but it is by no means obvious that it is the only rational way. After all, why 
should maximizing the average utility be so special? Why not try to maximize the sum of 
the cubes of the possible utilities, or try to minimize the worst possible loss? Also, couldn't 
an agent act rationally just by expressing preferences between states, without giving them 
numeric values? Finally, why should a utility function with the required properties exist at 
all? Perhaps a rational agent can have a preference structure that is too complex to be captured 
by something as simple as a single real number for each state. 
Constraints on rational preferences 
These questions can be answered by writing down some constraints on the preferences that a 
rational agent should have and then showing that the MEU principle can be derived from the 
constraints. We use the following notation to describe an agent's preferences: 
A + B A is preferred to B. 
A - B the agent is indifferent between A and B. 
A 
k B the agent prefers A to B or is indifferent between them. 
Now the obvious question is, what sorts of things are A and B? If the agent's actions are 
deterministic, then A and B will typically be the concrete, fully specified outcome states 
LOTTERIES of those actions. In the more general, nondeterministic case, A and B will be lotteries. A 
lottery is essentially a probability distribution over a set of actual outcomes (the "prizes" of 
the lottery). A lottery L with possible outcomes C1, . . . , C, that can occur with probabilities 
PI, . . . , p, is written 
L= 
~I,CI; 
~2,C2; 
... 
Pn,Cn] . 
(A lottery with only one outcome can be written either as A or as 
 [I, A].) In general, each 
outcome of a lottery can be either an atomic state or another lottery. The primary issue 
for utility theory is to understand how preferences between complex lotteries are related to 
preferences between the underlying states in those lotteries. 
To do this, we impose reasonable constraints on the preference relation, much as we 
imposed rationality constraints on degrees of belief in order to obtain the axioms of probabil- 
ity in Chapter 13. One reasonable constraint is that preference should be transitive: that is, if 
A 
+ B and B + C, then we would expect that A 
+ C. We argue for transitivity by showing

## [trang 616]

Section 16.2. The Basis of Utility Theory 587 
that an agent whose preferences do not respect transitivity lcvould behave irrationally. Sup- 
pose, for example, that an agent has the nontransitive preferences A + B + C + A, where 
A, B, and C are goods that can be freely exchanged. If the agent currently has A, then we 
could offer to trade C for A and some cash. The agent prefers C, and so would be willing 
to give up some amount of cash to make this trade. 
 We could then offer to trade B for C, 
extracting more cash, and finally trade A for B. This brings us back where we started from, 
except that the agent has less money (Figure 16.l(a)). We can keep going around the cycle 
until the agent has no money at all. Clearly, this case 
the agent has not acted rationally. 
ORDERABILITY 
TRANSITIVITY 
CONTINUITY 
is equivalent to 
Figure 16.1 (a) A cycle of exchanges showing that the nontransitive preferences A 
 + 
B > C > A result in irrational behavior. (b) The 
decoinposability axiom. 
The following six constraints are known as the axioms of utility theory. They specify 
the most obvious semantic constraints on preferences and lotteries. 
0 Orderability: Given any two states, a rational agent miust either prefer one to the other 
or else rate the two as equally preferable. That is, the agent cannot avoid deciding. As 
we said on page 474, refusing to bet is like refusing to allow time to pass. 
(A > B) V (B + A) V (A - B) . 
0 Transitivity: Given any three states, if an agent pirefers A to B and prefers B to C, then 
the agent must prefer A to C. 
(A 
+ B) A (B 
> C) =+ (A + C) . 
0 Continuity: If some state B is between A and C in preference, then there is some 
proba.bility p for which the rational agent will be indifferent between getting B for sure 
and the lottery that yields A with probability p and C with probability 1 - p.

## [trang 617]

588 Chapter 16. Making Simple Decisions 
SUBSTITUTABILITY 0 Substitutability: If an agent is indifferent between two lotteries, A and B, then the 
agent is indifferent between two more complex lotteries that are the same except that B 
is substituted for A in one of them. This holds regardless of the probabilities and the 
other outcome(s) in the lotteries. 
A- B + [p,A; 1-p,C] 
-- 
 b,B;1-p,C]. 
MONOTONICITY 
 0 Monotonicity: Suppose there are two lotteries that have the same two outcomes, A and 
B. If an agent prefers A to B, then the agent must prefer the lottery that has a higher 
probability for A (and vice versa). 
AFB + (p>q 
@ 
 b,A; 
l-p,BIk[q,A; 
1-q,B]). 
DECOMPOSABILITY 0 Decomposability: Compound lotteries can be reduced to simpler ones using the laws 
of probability. This has been called the "no fun in gambling" rule because it says that 
two consecutive lotteries can be compressed into a single equivalent lottery, as shown 
in Figure 16.l(b).' 
[P,A; 
l-p,[q,B; 
l-q,CIl b,A; 
(l-p)q,B; 
(l-p)(l-q),CI. 
And then there was Utility 
Notice that the axioms of utility theory do not say anything about utility: They talk only about 
preferences. Preference is assumed to be a basic property of rational agents. The existence of 
a utility function follows from the axioms of utility: 
1. Utility principle 
If an agent's preferences obey the axioms of utility, then there exists a real-valued func- 
tion U that operates on states such that U(A) > U(B) if and only if A is preferred to 
B, and U(A) = U(B) if and only if the agent is indifferent between A and B. 
U(A) 
> U(B) 
# A 
F B ; 
U(A) = U(B) 
# A - B . 
2. Maximum Expected Utility principle 
The utility of a lottery is the sum of the probability of each outcome times the utility of 
that outcome. 
U([PI, 
SI;. 
 ; ~n, Sn]) 
= 
Cpiu(Si) . 
i 
In other words, once the probabilities and utilities of the possible outcome states are specified, 
the utility of a compound lottery involving those states is completely determined. Because 
the outcome of a nondeterministic action is a lottery, this gives us the MEU decision rule 
from Equation (16.1). 
It is important to remember that the existence of a utility function that describes an 
agent's preference behavior does not necessarily mean that the agent is explicitly maximizing 
that utility function in its own deliberations. As we showed in Chapter 2, rational behavior 
can be generated in any number of ways, some of which are more efficient than explicit 
We can account for the enjoyment of gambling by encoding gambling events into the state description; for 
example, "Have $10 and gambled" could be preferred to "Have $10 and didn't gamble."

## [trang 618]

Section 16.3. Utility Functions 589 
utility maximization. By observing a rational agent's preferences, however, it is possible to 
construct the utility function that represents what it is that the agent's actions are actually 
trying to achieve. 
Utility is a function that maps from states to real numbers. Is that all we can say about utility 
functions? Strictly speaking, that is it. Beyond the constraints listed earlier, an agent can 
have any preferences it likes. For example, an agent might prefer to have a prime number 
of dollars in its bank account; in which case, if it had $16 it would give away $3. It might 
prefer a dented 1973 Ford Pinto to a shiny new Mercedes. Preferences can also inleract: for 
example, it might only prefer prime numbers of dollars when it owns the Pinto, but when it 
owns the Mercedes, it might prefer more dollars to less. 
If all utility functions were as arbitrary as this, however, then utility theory would not 
be of much help because we would have to observe the agent's preferences in every possible 
combination of circumstances before being able to make any predictions about its behavior. 
Fortunately, the preferences of real agents are usually more systematic. Conversely, there are 
systematic ways of designing utility functions that, when installed in an artificial agent, cause 
it to generate the kinds of behavior we want. 
The utility of money 
Utility theory has its roots in economics, and economics provides one obvious candidate 
for a utility measure: money (or more specifically, an agent's total net assets). The almost 
universal exchangeability of money for all kinds of goods arid services suggests that money 
plays a significant role in human utility functions. (In fact, most people think of economics 
as the study of money, when actually the root of the word c7cordomy refers to management, 
and its current emphasis is on the management of choice.) 
If we restrict our attention to actions that only affect the amount of money that an agent 
has, then it will usually be the case that the agent prefers more money to less, all other things 
MONOTONIC 
PREFERENCE being equal. We say that the agent exhibits a monotonic preference for definite amounts of 
money. This is not, however, sufficient to guarantee that money behaves as a utility function, 
because it says nothing about preferences between lotteries involving money. 
Suppose you have triumphed over the other competitors in a television game show. The 
host now ofTers you a choice: either you can take the $1,000,000 prize or you can gamble it 
on the flip of a coin. If the coin comes up heads, you end up with nothing, but if it comes 
up tails, you get $3,000,000. If you're like most people, you would decline the gamble and 
pocket the million. Are you being irrational? 
EXPECTED 
MONETAW VALUE Assuming you believe that the coin is fair, the expected monetary value (EMV) of the 
gamble is &($o) -t 
 &($3,000,000) = $1,500,000, and the EMV of taking the orignnal prize 
is of course $1,000,000, which is less. But that does not necessarily mean that accepting 
the gamble is a better decision. Suppose we use S, to denote the state of possessing total

## [trang 619]

590 Chapter 16. Making Simple Decisions 
wealth $n, and that your current wealth is $k. Then the expected utilities of the two actions 
of accepting and declining the gamble are 
EU(Accept) = 
 $u(s~) + 
~~(~k+3,000,000) , 
EU(Decline) 
 = 
u(Sk+1,000,000) . 
To determine what to do, we need to assign utilities to the outcome states. Utility is not 
directly proportional to monetary value, because the utility-the positive change in lifestyle- 
for your first million is very high (or so we are told), whereas the utility for an additional 
million is much smaller. Suppose you assign a utility of 5 to your current financial status 
(Sk), a 10 to the state 
Sk+s,ooo,ooo, and an 8 to the state 
Sk+l,ooo,ooo. Then the rational action 
would be to decline, because the expected utility of accepting is only 7.5 (less than the 8 for 
declining). On the other hand, suppose that you happen to have $500,000,000 in the bank 
already (and appear on game shows just for fun, one assumes). In this case, the gamble is 
probably acceptable, because the additional benefit of the 503rd million is probably about the 
same as that of the 501st million. 
In a pioneering study of actual utility functions, Grayson (1960) found that the utility 
of money was almost exactly proportional to the logarithm of the amount. (This idea was 
first suggested by Bernoulli (1738); see Exercise 16.3.) One particular curve, for a certain 
Mr. Beard, is shown in Figure 16.2(a). The data obtained for Mr. Beard's preferences are 
consistent with a utility function 
U(Sk+n) = -263.31 + 
22.091og(n + 150,000) 
for the range between n = 
-$150,000 and n = $800,000. 
We should not assume that this is the definitive utility function for monetary value, 
but it is likely that most people have a utility function that is concave for positive wealth. 
Going into debt is usually considered disastrous, but preferences between different levels of 
debt can display a reversal of the concavity associated with positive wealth. For example, 
(a) (b) 
Figure 16.2 The utility of money. (a) Empirical data for Mr. Beard over a limited range. 
(b) A typical curve for the full range.

## [trang 620]

Section 16.3. Utility Functions 59 1 
RISK-AVERSE 
RISK-SEEKING 
CERTAINTY 
EQUIVALENT 
INSURANCE 
PREMIUM 
RISK-NEUTRAL 
VALUE FUNCTION 
ORDINAL UTILITY 
FUNCTION 
someone already $10,000,000 in debt might well accept a gamble on a fair coin with a gain 
of $10,000,000 for heads and a loss of $20,000,000 for tails.' This yields the S-shaped curve 
shown in Figure 16.2(b). 
If we restrict our attention to the positive part of 
(he curves, where the slope is decreas- 
ing, then for any lottery L, the utility of being faced with that lottery is less than the utility of 
being handed the expected monetary value of the lottery as a sure thing: 
U(L) 
< 
~(SEMV~L)) . 
That is, agents with curves of this shape are risk-av~erse: they prefer a sure thing with a 
payoff that is less than the expected monetary value of a gamble. On the other hand, in the 
"desperate" region at large negative wealth in Figure 16.2(b), the behavior is risk-seeking. 
The value an agent will accept in lieu of a lottery is called the certainty equivalent of the 
lottery. Studies have shown that most people will accept about $400 in lieu of a gamble that 
gives $1000 half the time and $0 the other half-that is, the certainty equivalent of the lottery 
is $400. The difference between the expected monetary value of a lottery and its certainty 
equivalent is called the insurance premium. Risk aversion is the basis for the insurance 
industry, because it means that insurance premiums are positive. People would rather pay a 
small insurance premium than gamble the price of their house against the chance of a fire. 
From the insurance company's point of view, the price of the house is very small compared 
with the firm's total reserves. This means that the insurer's utility curve is approximately 
linear over such a small region, and the gamble costs the conlpany almost nothing. 
Notice that for small changes in wealth relative to the current wealth, almost any curve 
will be approximately linear. An agent that has a linear curve is said to be risk-neutral. For 
gambles with small sums, therefore, we expect risk neutral~ty. In a sense, this justifies the 
simplified procedure that proposed small gambles to assess probabilities and to justify the 
axioms of probability in Chapter 13. 
Utility scales and utility assessment 
The axioms of utility do not specify a unique utility fun'ction 
for an agent, given its preference 
behavior. For example, we can transform a utility funcition U (S) into 
U1(S) = kl + 
k2U(S) , 
where kl is a constant and k2 is any positive constant. Clearly, this linear transformation 
leaves the agent's behavior unchanged. 
In deterministic contexts, where there are states 
but no lotteries, behavior is unchanged 
by any morzotonic transformation. For example, we can take the cube root of all the utilities 
without affecting the preference ordering on actions. 
Ail agent in a deterministic environment 
is said to have a value function or ordinal utility fiinctioa; the function really provides 
just rankings of states rather than meaningful nunlerical values.. We saw this distinction in 
Chapter 6 for games: evaluation functions in deterministic games such as chess are value 
functions, whereas evaluation functions in nondeterministic games like backgammon are true 
utility functions. 
Such behavior might be called desperate, but it is rational if one is already in a desperate situation.

## [trang 621]

592 Chauter 16. Malunn Sim~le Decisions 
HUMAN JUDGMENT AND FALLIBILITY 
Decision theory is a normative theory: it describes how a rational agent should 
act. The application of economic theory would be greatly enhanced if it were 
also a descriptive theory of actual human decision making. However, there is 
experimental evidence indicating that people systematically violate the axioms of 
utility theory. An example is given by the psychologists Tversky and Kahneman 
(1982), based on an example by the economist Allais (1953). Subjects in this 
experiment are given a choice between lotteries A and B and then between C and 
D : 
A : 80% chance of $4000 C : 20% chance of $4000 
B : 100% chance of $3000 D : 25% chance of $3000 . 
The majority of subjects choose B over A and C over D. But if we assign U($O) = 
0, then the first of these choices implies that 
0.8U($4000) 
 < 
U($3000), whereas 
the second choice implies exactly the reverse. In other words, there seems to be 
no utility function that is consistent with these choices. One possible conclusion 
is that humans are simply irrational by the standards of our utility axioms. An 
alternative view is that the analysis does not take into account regret-the feeling 
that humans know they would experience if they gave up a certain reward (B) for 
an 80% chance at a higher reward and then lost. In other words, if A is chosen, 
there is a 20% chance of getting no money and feeling like u complete idiot. 
Kahneman and Tversky go on to develop a descriptive theory that explains 
how people are risk-averse with high-probability events, but are willing to take 
more risks with unlikely payoffs. The connection between this finding and 
A1 is 
that the choices our agents can make are only as good as the preferences they are 
based on. If our human informants insist on contradictory preference judgments, 
there is nothing our agent can do to be consistent with them. 
Fortunately, preference judgments made by humans are often open to revision 
in the light of further consideration. In early work at Harvard Business School 
on assessing the utility of money, Keeney and Raiffa (1976, p. 210) found the 
following: 
A great deal of empirical investigation has shown that there is a serious defi- 
ciency in the assessment protocol. Subjects tend to be too risk-averse in the 
small and therefore . . . the fitted utility functions exhibit unacceptably large 
risk premiums for lotteries with a large spread. . . . Most of the subjects, how- 
ever, can reconcile their inconsistencies and feel that they have learned an 
important lesson about how they want to behave. As a consequence, some 
subjects cancel their automobile collision insurance and take out more term 
insurance on their lives. 
Even today, human 
(ir)rationality is the subject of intensive investigation.

## [trang 622]

Section 16.4. Multiattribute Utility Functions 593 
One procedure for assessing utilities is to establish a scale with a "best possible prize" 
NORMALIZED 
UTILITIES at U(S) = u~ and a "worst possible catastrophe" at U(S) == 
u~. Normalized utilities use 
a scale with ul = 0 and u~ = 1. Utilities of intermediate cutcomes are assessed by asking 
STANDARDLOTTERY the agent to indicate a preference between the given outcome state S and a standard lottery 
b, UT; (1 - p), uI]. The probability p is adjusted until the agent is indifferent between S and 
the standard lottery. Assuming normalized utilities, the utility of S is given by p. 
In medical, transportation, and environmental decision problems, among others, peo- 
ple's lives are at stake. In such cases, ul is the value assigned to immediate death (or perhaps 
many deaths). Although nobody feels comfortable with putting a value on human life, it is 
a fact that tradeoffs are made all the time. Aircraft are given a complete overhaul at inter- 
vals determined by trips and miles flown, rather than after every trip. Car bodies are made 
with relatively thin sheet metal to reduce costs, despite the decrease in accident survival rates. 
Leaded fuel is still widely used even though it has known health hazards. Paradoxically, a 
refusal to "put a monetary value on life" means that lifie is often undervalued. Ross Shachter 
relates an experience with a government agency that commissioned a study on removing as- 
bestos from schools. The study assumed a particular dollar value for the life of a school-age 
child, and argued that the rational choice under that assumption was to remove the asbestos. 
The government agency, morally outraged, rejected rh~e report out of hand. It then decided 
against asbestos removal. 
Some attempts have been made to find out the value thai people place on their own lives. 
MICROMORT Two common "currencies" used in medical and safety analysis are the micromort (a one in 
QALY a million chance of death) and the QALY, or 
quality-a~djusted life year (equivalenl to a year 
in good health with no infirmities). A number of studiles across a wide range of individuals 
have shown that a micromort is worth about $20 (1980 dollars). We have already seen that 
utility functions need not be linear, so this does not innply tlhat a decision maker would kill 
himself for $20 million. Again, the local linearity of any utility curve means that nnicromort 
and QALY values are most appropriate for small incrementall risks and rewards. 
Decision making in the field of public policy involves both millions of dollars and life and 
death. For example, in deciding what levels of a carcinogenic substance to allow into the 
environment, policy makers must weigh the prevention of deaths against the economic hard- 
ship that might result from the elimination of certain products and processes. Siting a new 
airport requires consideration of the disruption caused by construction; the cost of land; the 
distance from centers of population; the noise of flight operations; safety issues arising from 
local topography and weather conditions; and so on. Problems like these, in which outcomes 
are characterized by two or more attributes, are handled by multiattribute utility theory. 
We will call the attributes X = 
XI,. . . , X,; a complete vector of assignments will be 
x = 
(XI, . . . , 2,). Each attribute is generally assumed to have discrete or continuous scalar 
values. For simplicity, we will assume that each attribute is defined in such a way that,

## [trang 623]

594 Chapter 16. Malung Simple Decisions 
all other things being equal, higher values of the attribute correspond to higher utilities. For 
example, if we choose 
AbsenceOfNoise as an attribute in the airport problem then the greater 
its value, the better the solution. In some cases, it may be necessary to subdivide the range of 
values so that utility varies monotonically within each range. 
We begin by examining cases in which decisions can be made without combining the 
attribute values into a single utility value. Then we look at cases where the utilities of attribute 
combinations can be specified very concisely. 
Dominance 
Suppose that airport site S1 costs less, generates less noise pollution, and is safer than site S2. 
STRICTDOMINANCE One would not hesitate to reject S2. We then say that there is strict dominance of Sl over 
S2. In general, if an option is of lower value on all attributes than some other option, it need 
not be considered further. Strict dominance is often very useful in narrowing down the field 
of choices to the real contenders, although it seldom yields a unique choice. Figure 16.3(a) 
shows a schematic diagram for the two-attribute case. 
x2 
I This region 
I dominates A 
I 
I 
Co B, 
I 
A 
 c ---------- 
(a> (b) 
Figure 16.3 Strict dominance. (a) Deterministic: Option A is strictly dominated by B but 
not by C or D. (b) Uncertain: A is strictly dominated by B but not by C. 
That is fine for the deterministic case, in which the attribute values are known for sure. 
What about the general case, where the action outcomes are uncertain? A direct analog of 
strict dominance can be constructed, where, despite the uncertainty, all possible concrete 
outcomes for S1 strictly dominate all possible outcomes for S2. (See Figure 16.3(b).) Of 
course, this will probably occur even less often than in the deterministic case. 
Fortunately, there is a more useful generalization called stochastic dominance, which 
occurs very frequently in real problems. Stochastic dominance is easiest to understand in 
the context of a single attribute. Suppose we believe that the cost of siting the airport at S1 is 
uniformly distributed between $2.8 billion and $4.8 billion and that the cost at S2 is uniformly 
distributed between $3 billion and $5.2 billion. Figure 16.4(a) shows these distributions, with 
cost plotted as a negative value. Then, given only the information that utility decreases with 
cost, we can say that S1 stochastically dominates Sz (i.e., S2 can be discarded). It is important

## [trang 624]

Section 16.4. Multiattribute Utility Functions 595 
-6 -5.5 -5 -4.5 -4 -3.5 -3 -2.5 -2 -6 -5.5 -5 -4.5 -4 -3.5 -3 -2.5 -2 
Negative cost Negative cost 
(a> (b> 
Figure 16.4 Stochastic dominance. (a) S1 stochastically dominates S2 on cost. (b) Cu- 
mulative distributions for the negative cost of S1 and S2. 
to note that this does not follow from comparing the expected costs. For example, if we knew 
the cost of S1 to be exactly $3.8 billion, then we would be unable to make a decision without 
additional information on the utility of 
money.3 
The exact relationship between the attribute distributiorls needed to establish stochastic 
dominance is best seen by examining the cumulative distributions, shown in Figure 16.4(b). 
The cumulative distribution measures the probability that the cost is less than or equal to any 
given amount-that is, it integrates the original distribution. If the cumulative distribution for 
S1 is always to the riglit of the cumulative distribution for 
S:2, then, stochastically speaking, 
S1 is cheaper than S2. Formally, if two actions Al an~d A2 liead to probability distributions 
p1 (x) and p2 (x) on attribute X, then A1 stochastically dominates A2 on X if 
The relevance of this definition to the selection of optimal decisions comes from the following 
property: 
$Al stochastically dominates A2, then for an,y monotonically nondecreasing utility 
function U(z), the expected utility of A1 is at least as high as the expected utility of A2. 
Hence, if 
 ail action is stochastically dominated by another action on all attributes, then it can 
be discarded. 
The stochastic dominance condition might seem rather technical and perhaps not so 
easy to evaluate without extensive probability calculations. In fact, it can be decided very 
easily in many cases. Suppose, for example, that the construction cost depends on the distance 
to centers of population. The cost itself is uncertain, but the greater the distance, the greater 
the cost. If S1 is less remote than S2, then S1 will dominate S2 on cost. Although we will not 
It might seem odd that more information on the cost of S1 could make the agent less able to decide. The 
paradox is resolved by noting that the decision reached in the abse.nce of exact cost information is less likely to 
have the highest utility payoff.

## [trang 625]

596 Chapter 16. Making Simple Decisions 
QUALITATIVE 
PROBABILISTIC 
NETWORKS 
REPRESENTATION 
THEOREMS 
present them here, there exist algorithms for propagating this kind of qualitative information 
among uncertain variables in qualitative probabilistic networks, enabling a system to make 
rational decisions based on stochastic dominance, without using any numeric values. 
Preference structure and multiattribute utility 
Suppose we have n attributes, each of which has d distinct possible values. To specify the 
complete utility function U(xl, . . . , x,), we need dn values in the worst case. Now, the worst 
case corresponds to a situation in which the agent's preferences have no regularity at all. Mul- 
tiattribute utility theory is based on the supposition that the preferences of typical agents have 
much more structure than that. The basic approach is to identify regularities in the preference 
behavior we would expect to see and to use what are called representation theorems to show 
that an agent with a certain lund of preference structure has a utility function 
U(x1, 
.. . ?xn) 
= 
f[fi(xl),... 
?fn(xn) 
,I 
where f is, we hope, a simple function such as addition. Notice the similarity to the use of 
Bayesian networks to decompose the joint probability of several random variables. 
Preferences without uncertainty 
Let us begin with the deterministic case. Remember that for deterministic environments the 
agent has a value function V(xl,. . . , x,); the aim is to represent this function concisely. 
The basic regularity that arises in deterministic preference structures is called preference 
PREFERENCE independence. Two attributes X1 and X2 are preferentially independent of a third attribute 
X3 if the preference between outcomes (zl, 22, 23) and (xi, 
4, 23) does not depend on the 
particular value xs for attribute X3. 
Going back to the airport example, where we have (among other attributes) Noise, 
Cost, and Deaths to consider, one may propose that Noise and Cost are preferentially inde- 
pendent of Deaths. For example, if we prefer a state with 20,000 people residing in the flight 
path and a construction cost of $4 billion to a state with 70,000 people residing in the flight 
path and a cost of $3.7 billion when the safety level is 0.06 deaths per million passenger miles 
in both cases, then we would have the same preference when the safety level is 0.13 or 0.01; 
and the same independence would hold for preferences between any other pair of values for 
Noise and Cost. It is also apparent that Cost and Deaths are preferentially independent of 
Noise and that Noise and Deaths are preferentially independent of Cost. We say that the 
MUTUAL 
PREFERENTIAL set of attributes {Nozse, Cost, Deaths) exhibits mutual preferential independence (MPI). 
INDEPENDENCE 
MPI says that, whereas each attribute may be important, it does not affect the way in which 
one trades off the other attributes against each other. 
Mutual preferential independence is something of a mouthful, but thanks to a remark- 
able theorem due to the economist Debreu (1960), we can derive from it a very simple form 
for the agent's value function: 
Ifattributes 
XI, . . . , X, are 
mutuallypreferentially indepen- 
dent, then the agent's preference behavior can be described as maximizing the function

## [trang 626]

Section 16.5. Decision Networks 597 
where each V, is a valuefunction referring only to the attribute Xi. For example, it might 
well be the case that the airport decision can be made using a value function 
V(noise, cost, deaths) = -noise x 
 lo4 - cost - deaths x 1012 . 
ADDITIVEVALUE FUNCTION A value function of this type is called an additive value function. Additive functions are an 
extremely natural way to describe an agent's value function and are valid in many real-world 
situations. Even when MPI does not strictly hold, as might be the case at extreme values 
of the attributes, an additive value function might still provide a good approximation to the 
agent's preferences. This is especially true when the violatjons of MPI occur in portions of 
the attribute ranges that are unlikely to occur in practice. 
Preferences with uncertainty 
When uncertainty is present in the domain, we will also need to consider the structure of pref- 
erences between lotteries and to understand the resulting properties of utility functions, rather 
than just value functions. The mathematics of this problem can become quite complicated, so 
we will present just one of the main results to give a flavor of what can be done. The reader 
is referred to Keeney and Raiffa (1976) for a thorough survey of the field. 
UTILITY 
INDEPENDENCE The basic notion of utility independence extends preference independence to cover 
lotteries: a set of attributes X is utility-independent of a set of attributes Y if preferences be- 
tween lotteries on the attributes in X are independent of the particular values of the attributes 
in Y. A set of attributes is mutually 
utility-indepeindent (MUI) if each of its subsets is INDEPENDENT 
utility-independent of the remaining attributes. Again, it seems reasonable to propose that 
the airport attributes are MUI. 
MU1 implies that the agent's behavior can be described using a multiplicative utility 
$',~~~L~~~&oN function (Keeney, 1974). The general form of a 
multiplicati-ve utility function is best seen by 
looking at the case for three attributes. For conciseness, we 
will use U, to mean U, (x,) : 
Although this does not look very simple, it contains just three single-attribute utility functions 
and three constants. In general, an n-attribute problem exhibiting MU1 can be modeled using 
n single-attribute utilities and n constants. Each of the single-attribute utility functions can 
be developed independently of the other attributes, and this combination will be guaranteed 
to generate the correct overall preferences. Additional assumptions are required to obtain a 
purely additive utility function. 
In this section, we will look at a general mechanism for making rational decisions. The 
INFLUENCE DIAGRAM notation is often called an influence diagram (Howard. and l\rlatheson, 1984), but we will use 
DECISION NETWORK the more descriptive term decision network. Decision networks combine Bayesian networks 
with additional node types for actions and utilities. We, will use airport siting as an example.

## [trang 627]

598 Chapter 16. Malung Simple Decisions 
Airpofl Site 
/ Figure 16.5 A simple decision network for the airport-siting problem. i 
Representing a decision problem with a decision network 
In its most general form, a decision network represents information about the agent's current 
state, its possible actions, the state that will result from the agent's action, and the utility of 
that state. It therefore provides a substrate for implementing utility-based agents of the type 
first introduced in Section 2.4. Figure 16.5 shows a decision network for the airport siting 
problem. It illustrates the three types of nodes used: 
CHANCE NODES 
 0 Chance nodes (ovals) represent random variables, just as they do in Bayes nets. The 
agent could be uncertain about the construction cost, the level of air traffic and the 
potential for litigation, and the Deaths, Noise, and total Cost variables, each of which 
also depends on the site chosen. Each chance node has associated with it a conditional 
distribution that is indexed by the state of the parent nodes. In decision networks, the 
parent nodes can include decision nodes as well as chance nodes. Note that each of the 
current-state chance nodes could be part of a large Bayes net for assessing construction 
costs, air traffic levels, or litigation potentials. 
DECISION NODES Decision nodes (rectangles) represent points where the decision-maker has a choice of 
actions. In this case, the 
Airportsite action can take on a different value for each site 
under consideration. The choice influences the cost, safety, and noise that will result. In 
this chapter, we will assume that we are dealing with a single decision node. Chapter 17 
deals with cases where more than one decision must be made. 
UTILITY NODES 
 0 Utility nodes (diamonds) represent the agent's utility 
f~nction.~ The utility node has 
as parents all variables describing the outcome that directly affect utility. Associated 
with the utility node is a description of the agent's utility as a function of the parent 
attributes. The description could be just a tabulation of the function, or it might be a 
parameterized additive or multilinear function. 
These nodes are often called value nodes in the literature. We prefer to maintain the distinction between utility 
and value functions, as discussed earlier, because the outcome state may represent a lottery.

## [trang 628]

Section 16.5. Decision Networks 599 
A simplified form is also used in many cases. The notation remains identical, but the 
chance nodes describing the outcome state are omitted. Instead, the utility node is connected 
directly to the current-state nodes and the decision node. In 
this case, rather than representing 
a utility function on states, the utility node represents the expected utility associated with 
ACT'oN-UT'L'TY TABLES each action, as defined in Equation (16.1). We therefore call such tables action-utility tables. 
Figure 16.6 shows the action-utility representation of the airport problem. 
Air Trafic 
a 
Litigation 
c3 
Figure 16.6 A simplified representation of the airport-siting problem. Chance nodes cor- 
responding to outcome states have been factored out. 
Notice that, because the Noise, Deaths, and Cost chance nodes in Figure 16.5 refer to 
future states, they can never have their values set as evidence variables. Thus, the simplified 
version that omits these nodes can be used whenever the rnore general form car1 be used. 
Although the simplified form contains fewer nodes, the omission of an explicit description 
of the outcome of the siting decision means that it is less flexible with respect to changes in 
circumstances. For example, in Figure 16.5, a change in aircraft noise levels can be reflected 
by a change in the conditional probability table associated with the Noise node, whereas a 
change in the weight accorded to noise pollution in the utility function can be reflected by 
a change in the utility table. In the action-utility diagram, Figure 16.6, on the other hand, 
all such changes have to be reflected by changes to th~e action-utility table. Essentially, the 
action-utility formulation is a compiled version of the original formulation. 
Evaluating decision networks 
Actions are selected by evaluating the decision network for each possible setting of the deci- 
sion node. Once the decision node is set, it behaves exactly like a chance node that has been 
set as an evidence variable. The algorithm for evaluating decision networks is the following: 
I. Set the evidence variables for the current state. 
2. For each possible value of the decision node; 
(a) Set the decision node to that value.

## [trang 629]

600 Chapter 16. Making Simple Decisions 
(b) Calculate the posterior probabilities for the parent nodes of the utility node, using 
a standard probabilistic inference algorithm. 
(c) Calculate the resulting utility for the action. 
3. Return the action with the highest utility. 
This is a straightforward extension of the Bayes net algorithm and can be incorporated directly 
into the agent design given in Figure 13.1. We will see in Chapter 17 that the possibility of 
executing several actions in sequence makes the problem much more interesting. 
In the preceding analysis, we have assumed that all relevant information, or at least all avail- 
able information, is provided to the agent before it makes its decision. In practice, this is 
hardly ever the case. One of the most important parts of decision making is knowing what 
questions to ask. For example, a doctor cannot expect to be provided with the results of all 
possible diagnostic tests and questions at the time a patient first enters the consulting 
room.5 
Tests are often expensive and sometimes hazardous (both directly and because of associated 
delays). Their importance depends on two factors: whether the test results would lead to a 
significantly better treatment plan, and how likely the various test results are. 
INFORMATION VALUE 
THEORY This section describes information value theory, which enables an agent to choose 
what information to acquire. The acquisition of information is achieved by sensing actions, 
as described in Chapter 12. Because the agent's utility function seldom refers to the contents 
of the agent's internal state, whereas the whole purpose of sensing actions is to affect the 
internal state, we must evaluate sensing actions by their effect on the agent's subsequent 
"real
7
' actions. Thus, information value theory involves a form of sequential decision making. 
A simple example 
Suppose an oil company is hoping to buy one of n indistinguishable blocks of ocean drilling 
rights. Let us assume f~lrther that exactly one of the blocks contains oil worth C dollars and 
that the price of each block is C/n dollars. If the company is risk-neutral, then it will be 
indifferent between buying a block and not buying one. 
Now suppose that a seismologist offers the company the results of a survey of block 
number 3, which indicates definitively whether the block contains oil. How much should 
the company be willing to pay for the information? The way to answer this question is to 
examine what the company would do if it had the information: 
With probability lln, the survey will indicate oil in block 3. In this case, the company 
will buy block 3 for Cln dollars and make a profit of C - C/n = (n - 1)Cln dollars. 
With probability (n - l)/n, the survey will show that the block contains no oil, in which 
case the company will buy a different block. Now the probability of finding oil in one 
In the United States, the only question that is always asked beforehand is whether the patient has insurance.

## [trang 630]

Section 16.6. The Value of Information 60 1 
of the other blocks changes from 1 /n to 1 / (n - It), so the company makes an expected 
profit of C/(n - 1) - C/n = C/n(n - 1) dollars. 
Now we 
can calculate the expected profit, given the suirvey information: 
Therefore, the company should be willing to pay the 
seismc~logist up to C/n dollars for the 
information: the information is worth as much as the block itself. 
The value of information derives from the fact that with the information, one's course 
of action ca.n be changed to suit the actual situation. One can discriminate according to the 
situation, whereas without the information, one has to do what's best on average over the 
possible situations. In general, the value of a given piece of information is definedl to be the 
difference in expected value between best actions before and after information is obtained. 
A general formula 
It is simple to derive a general mathematical formula 
for the value of information. Usually, 
we assume that exact evidence is obtained about the value of some random variable Ej, so 
OF the phrase value of perfect information (VPI) is 
used.6 Let the agent's current knowledge INFORMATION 
be E. Then the value of the current best action a is defined by 
EU(a(E) = max 
 U(Resulti(A)) 
P(Resz~lt,~(A) 
1 Do(A), E) 
A i 
and the value of the new best action (after the new evidence .Ej is obtained) will be 
EU(~E, IE, Ej) = max 
 U(Resulti(A)) 
P(Eesz~lt~(A) IDo(A), E, 
El) . 
A i 
But E,, is a random variable whose value is currently unknown, so we must average over all 
possible values 
elk that we might discover for E,, usiing our current beliefs about its value. 
The value of discovering E:,, given current information E, is then defined as 
In order to get some intuition for this formula, coinsider the simple case where there are 
only two actions, A1 and A2, from which to choose. Their current expected utilities are Ul 
and U2. The information E:, will yield some new expected utilities Ul and Ui for the actions, 
but before we obtain E,, we will have some probability distributions over the possible values 
of U: and Ui (which we will assume are independent). 
Suppose that Al and A2 represent two different routes through a mountain range in 
winter. A1 is a nice, straight highway through a low pass, and 
A2 is a winding dirt road over 
the top. Just given this information, A1 is clearly preferable, because it is quite likely that 
the second route is blocked by avalanches, whereas it is quite unlikely that the first route is 
blocked by traffic. Ul is therefore clearly higher than U2. It 
is possible to obtain satellite 
Imperfect information about a variable X can be modeled as perfect nnformation about a variable Y that is 
probabilistically related to X. See Exercise 16.1 1 for an example of this.

## [trang 631]

602 Chapter 16. Making Simple Decisions 
Figure 16.7 Three generic cases for the value of information. In (a), Al will almost cer- 
tainly remain superior to A2, so the information is not needed. In (b), the choice is unclear 
and the information is crucial. In (c), the choice is unclear but because it makes little differ- 
ence, the information is less valuable. 
reports E3 on the actual state of each road that would give new expectations, Ui and Ui, 
for the two crossings. The distributions for these expectations are shown in Figure 16.7(a). 
Obviously, in this case, it is not worth the expense of obtaining satellite reports, because it 
is unlikely that the information derived from them will change the plan. With no change, 
information has no value. 
Now suppose that we are choosing between two different winding dirt roads of slightly 
different lengths and we are carrying a seriously injured passenger. Then, even when Ul 
and U2 are quite close, the distributions of Ui and U; are very broad. There is a significant 
possibility that the second route will turn out to be clear while the first is blocked, and in this 
case the difference in utilities will be very high. The VPI formula indicates that it might be 
worthwhile getting the satellite reports. Such a situation is shown in Figure 16.7(b). 
Now suppose that we are choosing between the two dirt roads in summertime, when 
blockage by avalanches is unlikely. In this case, satellite reports might show one route to be 
more scenic than the other because of flowering alpine meadows, or perhaps wetter because 
of errant streams. It is therefore quite likely that we would change our plan if we had the 
information. But in this case, the difference in value between the two routes is still likely 
to be very small, so we will not bother to obtain the reports. This situation is shown in 
Figure 16.7(c). 
In sum, information has value to the extent that it is likely to cause a change of plan 
and to the extent that the new plan will be 
signijicantly better than the old plan. 
Properties of the value of information 
One might ask whether it is possible for information to be deleterious: can it actually have 
negative expected value? Intuitively, one should expect this to be impossible. After all, one 
could in the worst case just ignore the information and pretend that one has never received it. 
This is confirmed by the following theorem, which applies to any decision-theoretic agent:

## [trang 632]

Section 16.6. The Value of Information 
 -- 603 
The value of information is nonnegative: 
Vj,E 
VPIE(Ej) 
2 0. 
The theorem follows directly from the definition of VPI, and we leave the proof as an exer- 
cise (Exercise 16.12). It is important to remember tha~t VPI depends on the current state of 
information, which is why it is subscripted. It can change as 
more information is acquired. In 
the extreme case, it will become zero if the variable in question already has a known value. 
Thus, VPI is not additive. That is, 
VPIE(EJ, Ek) # 
VPIE(E,) + 
VPIE(Ek) (in general) . 
VPI is, however, order-independent, which should be iintuitively obvious. That is, 
VPIE(E~, Ek) = 
VPIE(E,) + 
VPIE,E~ (Ek) = 
VPIE(E~) + 
VPIE,E~(JT~) . 
Order independence distinguishes sensing actions froin ordinary actions and simplifies the 
problem of calculating the value of a sequence of sensing actions. 
Implementing an information-gathering agent 
A sensible agent should ask questions of the user in a reasonable order, should avoid aslung 
questions that are irrelevant, should take into account the importance of each piece of infor- 
mation in relation to its cost, and should stop asking qluestions when that is appropriate. All 
of these capabilities can be achieved by using the value of information as a guide. 
Figure 16.8 shows the overall design of an agent that can gather information intelli- 
gently before acting. For now, we will assume that with each observable evidence variable 
E,, there is an associated cost, 
Cost(E,), which reflects the cost of obtaining the evidence 
through tests, consultants, questions, or whatever. The agent requests what appears to be the 
most valuable piece of information, compared with its cost. We assume that the result of the 
action 
Request(E,) is that the next percept provides the value of EJ. If no observation is 
worth its cost, the agent selects a "real" action. 
The agent algorithm we have described implernents a form of information gathering 
MYOPIC that is called myopic. This is because it uses the VE'I formula shortsightedly, calculating 
function 
INF~RMATION-GATHERING-AGENT(~~~C~~~) returns an action 
static: D, a decision network 
integrate percept into D 
j +- the value that maximizes VPI (Ej) - Cost (Ej) 
if VPI(Ej) 
> Cost(Ej) 
then return 
REQUEST(E,.) 
else return the best action from D 
Figure 16.8 Design of a simple information-gathering agent. The agent works by repeat- 
edly selecting the observation with the highest information value, until the cost of the next 
observation is greater than its expected benefit.

## [trang 633]

604 Chapter 16. Making Simple Decisions 
the value of information as if only a single evidence variable will be acquired. If there is 
no single evidence variable that will help a lot, a myopic agent might hastily take an action 
when it would have been better to request two or more variables first and then take action. 
Myopic control is based on the same heuristic idea as greedy search and often works well in 
practice. (For example, it has been shown to outperform expert physicians in selecting diag- 
nostic tests.) However, a perfectly rational information-gathering agent should consider all 
possible sequences of information requests terminating in an external action and all possible 
outcomes of those requests. Because the value of the second request depends on the outcome 
of the first request, the agent needs to explore the space of conditional plans, as described in 
Chapter 12. 
DECISION ANALYSIS The field of decision analysis, which evolved in the 1950s and 1960s, studies the application 
of decision theory to actual decision problems. It is used to help make rational decisions in 
important domains where the stakes are high, such as business, government, law, military 
strategy, medical diagnosis and public health, engineering design, and resource management. 
The process involves a careful study of the possible actions and outcomes, as well as the 
preferences placed on each outcome. It is traditional in decision analysis to talk about two 
DECISIONMAKER roles: the decision maker states preferences between outcomes, and the decision analyst 
DECISION ANALYST enumerates the possible actions and outcomes and elicits preferences from the decision maker 
to determine the best course of action. Until the early 1980s, the main purpose of decision 
analysis was to help humans make decisions that actually reflect their own preferences. In the 
current day, more and more decision processes are automated, and decision analysis is used 
to make sure that the automated processes are behaving as desired. 
As we discussed in Chapter 14, early expert system research concentrated on answering 
questions, rather than on making decisions. Those systems that did recommend actions rather 
than providing opinions on matters of fact generally did so using condition-action rules, rather 
than with explicit representations of outcomes and preferences. The emergence of Bayesian 
networks in the late 1980s made it possible to build large-scale systems that generated sound 
probabilistic inferences from evidence. The addition of decision networks means that expert 
systems can be developed that recommend optimal decisions, reflecting the preferences of 
the user as well as the available evidence. 
A system that incorporates utilities can avoid one of the most common pitfalls associ- 
ated with the consultation process: confusing likelihood and importance. A common strategy 
in early medical expert systems, for example, was to rank possible diagnoses in order of like- 
lihood and report the most likely. Unfortunately, this can be disastrous! For the majority of 
patients in general practice, the two most likely diagnoses are usually "There's nothing wrong 
with you" and "You have a bad cold," but if the third-most-likely diagnosis for a given patient 
is lung cancer, that's a serious matter. Obviously, a testing or treatment plan should depend 
both on probabilities and utilities.

## [trang 634]

Section 16.7. Decision-Theoretic Expert Systems 605 
We will now describe the knowledge engineering process for decision-theoretic expert 
systems. As an example we will consider the problem of selecting a medical treatment for a 
kind of congenital heart disease in children (see Lucas, 1996). 
About 0.8% of children are born with a heart anomaly, the most common beang aortic 
AORTIC 
COARCTATION coarctation (a constriction of the aorta). It can be treared with surgery, angioplasty (expand- 
ing the aorta with a balloon placed inside the artery) or medication. The problem is to decide 
what treatment to use and when to do it: the younger the infant the greater the risks of certain 
treatments, but one mustn't wait too long. A 
decision-theoretiic expert system for this problem 
can be created by a team consisting of at least one domain expert ~(a pediatric cardiologist) and 
one knowledge engineer. The process can be broken (down into the following steps (which 
you can compare to the steps in developing a logic-based system in Section 8.4). 
Create a causal model. Determine what are the possible symptoms, disorders, treat- 
ments, and outcomes. Then draw arcs between them, indicating what disorders cause what 
symptoms, and what treatments alleviate what disorders. Some of this will be well known to 
the domain expert, and some will come from the literature. Often the model will match well 
with the informal graphical descriptions given in medical textbooks. 
Simplify to a qualitative decision model. Since we are using the modell to make 
treatment decisions and not for other purposes (such as determining the joint probability of 
certain 
 symptom/disorder combinations), we can often simplify by removing variables that 
are not involved in treatment decisions. Sometimes variables will have to be split or joined 
to match the expert's intuitions. For example, the original aortic coarctation model had a 
Treatment variable with values surgery, angioplasty 
and medication, and a separate variable 
for Timing of the treatment. But the expert had a hard time thinking of these separately, so 
they were combined, with Treatment taking on values such as surgery in 1 nzonth. 'This gives 
us the model of Figure 16.9. 
Assign probabilities. Probabilities can come from patient databases, literature studies, 
or the expert's subjective assessments. In cases where the wrong kinds of probabilities are 
given in the literature, techniques such as Bayes' rule and marginalization can be used to 
compute the desired probabilities. It has been found 
that experts are best able to assess the 
probability of an effect given a cause (e.g. 
P(dyspnoea1 heartfailure)) rather than the other 
way around. 
Assign utilities. When there are a small number of possible outcomes, they can be 
enumerated and evaluated individually. We would create a scale from best to worst outcome 
and give each a numeric value, for example - 1000 for death and 0 for complete recovery. We 
would then place the other outcomes on this scale. This can be done by the expent, but it is 
better if the patient (or in the case of infants, the patient's parents) can be involved, because 
different people have different preferences. If there 
 are exponentially many outcomes, we 
need some way to combine them using multiattribute utility functions. For example, we may 
say that the negative utility of various complications is additive. 
Verify and refine the model. To evaluate the system we will need a set of correct 
GOLDSTANDARD (input, output) pairs; a so-called gold standard to compare against. For medical expert 
systems this usually means assembling the best available doctors, presenting them with a few 
cases, and ashng them for their diagnosis and recommended treatment plan. We then see

## [trang 635]

606 Chapter 16. Making Simple Decisions 
Figure 16.9 Influence diagram for aortic coarctation (courtesy of Peter Lucas). 
how well the system matches their recommendations. If it does poorly, we try to isolate the 
parts that are going wrong and fix them. It can be useful to run the system "backwards." 
Instead of presenting the system with symptoms and asking for a diagnosis, we can present it 
with a diagnosis such as "heart failure," examine the predicted probability of symptoms such 
as tachycardia, and compare to the medical literature. 
Perform sensitivity analysis. This important step checks whether the best decision is 
sensitive to small changes in the assigned probabilities and utilities by systematically varying 
those parameters and running the evaluation again. If small changes lead to significantly 
different decisions, then it could be worthwhile to spend more resources to collect better 
data. If all variations lead to the same decision, then the user will have more confidence that 
it is the right decision. Sensitivity analysis is particularly important, because one of the main 
criticisms of probabilistic approaches to expert systems is that it is too difficult to assess the

## [trang 636]

Section 16.8. Summary 607 
numerical probabilities required. Sensitivity analysis often reveals that many of the numbers 
need be specified only very approximately. For example, we might be uncertain about the 
prior probability 
P(tachycardia), but if we try many different values for this probability and 
in each case the recommended action of the influence diagram is the same then we can be 
less concerned about our ignorance. 
This chapter shows how to combine utility theory with 
proba1)ilicy to enable an agent to select 
actions that will maximize its expected performance. 
Probability theory describes what an agent should believe on the basis of evidence, 
utility theory describes what an agent wants, and decision theory puts the two together 
to describe what an agent should do. 
We can use decision theory to build a system that makes decisions by considering all 
possible actions and choosing the one that leads 
.to the best expected outcome. Such a 
system is known as a rational agent. 
e Utility theory shows that an agent whose preferences between lotteries are consistent 
with a set of simple axioms can be described as posselssing a utility function; further- 
more, the agent selects actions as if maximizing its expected utility. 
e Multiattribute utility theory deals with utilities that depend on several distinct at- 
tributes of states. Stochastic dominance is a particularly useful technique for making 
unambiguous decisions, even without precise utility values for attributes. 
e Decision networks provide a simple formalism for expressing and solving decision 
problems. They are a natural extension of Bayesian nei:wolrks, containing decision and 
utility nodes in addition to chance nodes. 
e Sometimes, solving a problem involves finding more information before making a de- 
cision. The value of information is defined as the expected improvement in utility 
compared with making a decision without the infonnatjon. 
e Expert systems that incorporate utility information ha.ve additional capabilities com- 
pared with pure inference systems. In addition to being able to make decisions, they 
can use the value of information to decide whether to acquire it and they can calculate 
the sensitivity of their decisions to small changes in probability and utility assessments. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
One of the earliest applications of the principle of maximum expected utility (although a 
deviant one involving infinite utilities) was Pascal's wager, first published as part of the Port- 
Royal Logic (Arnauld, 1662). Daniel Bernoulli (17381, investigating the St. Petersburg para- 
dox (see Exercise 16.3), was the first to realize the importance of preference measurement

## [trang 637]

608 Chapter 16. Making Simple Decisions 
for lotteries, writing "the value of an item must not be based on its price, but rather on the 
utility that it yields" (italics his). Jeremy Bentham (1823) proposed the hedonic calculus for 
weighing "pleasures" and "pains," arguing that all decisions (not just monetary ones) could 
be reduced to utility comparisons. 
The derivation of numerical utilities from preferences was first carried out by Ram- 
sey (1931); the axioms for preference in the present text are closer in form to those rediscov- 
ered in Theory of Games and Economic Behavior (von Neumann and Morgenstern, 1944). 
A good presentation of these axioms, in the course of a discussion on risk preference, is given 
by Howard (1977). Ramsey had derived subjective probabilities (not just utilities) from an 
agent's preferences; Savage (1954) and Jeffrey (1983) carry out more recent constructions 
of this kind. Von Winterfeldt and Edwards (1986) provide a modern perspective on decision 
analysis and its relationship to human preference structures. The rnicromort utility measure 
is discussed by Howard (1989). A 1994 survey by the Economist set the value of a life at be- 
tween $750,000 and $2.6 million. However, Richard Thaler (1992) found irrational variation 
in the price one is willing to pay to avoid a risk of death versus the price one is willing to 
be paid to accept a risk. For a 1/1000 chance, a respondent wouldn't pay more than $200 to 
remove the risk, but wouldn't accept $50,000 to take on the risk. 
QALYs are much more widely used in medical and social policy decision making than 
are micromorts; see (Russell, 1990) for a typical example of an argument for a major change 
in public health policy on grounds of increased expected utility measured in QALYs. 
The book Decisions with Multiple Objectives: Preferences and Value Tradeoffs (Keeney 
and Raiffa, 1976) gives a thorough introduction to multiattribute utility theory. It describes 
early computer implementations of methods for eliciting the necessary parameters for a mul- 
tiattribute utility function and includes extensive accounts of real applications of the theory. 
In AI, the principal reference for MAUT is Wellman's (1985) paper, which includes a sys- 
tem called URP (Utility Reasoning Package) that can use a collection of statements about 
preference independence and conditional independence to analyze the structure of decision 
problems. The use of stochastic dominance together with qualitative probability models was 
investigated extensively by Wellman (1988, 1990a). Wellman and Doyle (1992) provide a 
preliminary sketch of how a complex set of utility-independence relationships might be used 
to provide a structured model of a utility function, in much the same way that Bayesian 
networks provide a structured model of joint probability distributions. Bacchus and Grove 
(1995, 1996) and La Mura and Shoham (1999) give further results along these lines. 
Decision theory has been a standard tool in economics, finance, and management sci- 
ence since the 1950s. Until the 1980s, decision trees were the main tool used for representing 
simple decision problems. Smith (1988) gives an overview of the methodology of decision 
analysis. Decision networks or influence diagrams were introduced by Howard and Math- 
eson (1984), based on earlier work by a group (including Howard and Matheson) at SRI 
(Miller et al., 1976). Howard and Matheson's method involved the derivation of a decision 
tree from a decision network, but in general the tree is of exponential size. Shachter (1986) 
developed a method for making decisions based directly on a decision network, without the 
creation of an intermediate decision tree. This algorithm was also one of the first to provide 
complete inference for multiply connected Bayesian networks. Recent work by Nilsson and

## [trang 638]

Section 16.8. Summary 609 
Lauritzen (2000) links algorithms for decision networks to ongoing developments in clus- 
tering algorithms for Bayesian networks. The collection by Oliver and Smith (1990) has a 
number of useful articles on decision networks, as does the 1990 special issue of the jour- 
nal Networks. Papers on decision networks and utility modeling also appear regularly in the 
journal Management Science. 
Information value theory was first analyzed by Ron Howard (1966). His paper ends 
with the remark "If information value theory and associated decision theoretic structures do 
not in the future occupy a large part of the education of engineers, then the engineering 
profession will find that its traditional role of managing scientific and economic resources for 
the benefit of man has been forfeited to another profession." To date, the implied revolution 
in managerial methods has not occurred, although this may change as the use of information 
value theory in Bayesian expert systems becomes more widespread. 
Surprisingly few A1 researchers adopted 
decisioin-theoretic tools after the early appli- 
cations in medical decision making described in Chapter 13. One of the few exceptions was 
Jerry Feldman, who applied decision theory to problems in vision (Feldman and 
Yakimovsky, 
1974) and planning (Feldman and Sproull, 1977). After the resurgence of interest in prob- 
abilistic methods in A1 in the 1980s, decision-theoretic expert systems gained widespread 
acceptance (Horvitz et al., 1988). In fact, from 1991 onward, the cover design of the journal 
A~tijicial Intelligence has depicted a decision network, although some artistic license appears 
to have been taken with the direction of the arrows. 
16.1 (Adapted from David Heckerman.) This exercise: concerns the Almanac Game, which 
is used by decision analysts to calibrate numeric estimations. For each of the questions that 
follow, give your best guess of the answer, that is, a number that you think is as likely to be 
too high as it is to be too low. Also give your guess at a 25th percentile estimate, that is, a 
number that you think has a 25% chance of being too high, and a 75% chance of being too 
low. Do the same for the 75th percentile. (Thus, you sh~ould give three estimates in all-low, 
median, and high-for each question.) 
a. Number of passengers who flew between New York and Los Angeles in 1989. 
b. Population of Warsaw in 1992. 
c. Year in which Coronado discovered the Mississippi River. 
d. Number of votes received by Jimmy Carter in the 1976 presidential election. 
e. Age of the oldest living tree, as of 2002. 
f. Height of the Hoover Dam in feet. 
g. Number of eggs produced in Oregon in 1985. 
h. Number of Buddhists in the world in 1992. 
i. Number of deaths due to AIDS in the United States in 198 1. 
j. Number of U.S. patents granted in 1901.

## [trang 639]

610 Chapter 16. Making Simple Decisions 
The correct answers appear after the last exercise of this chapter. From the point of view of 
decision analysis, the interesting thing is not how close your median guesses came to the real 
answers, but rather how often the real answer came within your 25% and 75% bounds. If it 
was about half the time, then your bounds are accurate. But if you're like most people, you 
will be more sure of yourself than you should be, and fewer than half the answers will fall 
within the bounds. With practice, you can calibrate yourself to give realistic bounds, and thus 
be more useful in supplying information for decision making. Try this second set of questions 
and see if there is any improvement: 
a. Year of birth of Zsa Zsa Gabor. 
b. Maximum distance from Mars to the sun in miles. 
c. Value in dollars of exports of wheat from the United States in 1992. 
d. Tons handled by the port of Honolulu in 199 1. 
e. Annual salary in dollars of the governor of California in 1993. 
f. Population of San Diego in 1990. 
g. Year in which Roger Williams founded Providence, Rhode Island. 
h. Height of Mt. Kilimanjaro in feet. 
i. Length of the Brooklyn Bridge in feet. 
j. Number of deaths due to automobile accidents in the United States in 1992. 
16.2 Tickets to a lottery cost $1. There are two possible prizes: a $10 payoff with probabil- 
ity 1/50, and a $1,000,000 payoff with probability 
 1/2,000,000. What is the expected mone- 
tary value of a lottery ticket? When (if ever) is it rational to buy a ticket? Be precise-show 
an equation involving utilities. You may assume current wealth of $k and that U(Sk) = 0. 
You may also assume that 
U(Sk+lo) = 10 x 
 U(Sk+l)), but you may not make any assump- 
tions about 
 U(Sk+l,ooo,ooo). Sociological studies show that people with lower income buy 
a disproportionate number of lottery tickets. Do you think this is because they are worse 
decision makers or because they have a different utility function? 
16.3 In 1738, J. Bernoulli investigated the St. Petersburg paradox, which works as follows. 
You have the opportunity to play a game in which a fair coin is tossed repeatedly until it 
comes up heads. If the first heads appears on the nth toss, you win 
2, dollars. 
a. Show that the expected monetary value of this game is infinite. 
b. How much would you, personally, pay to play the game? 
c. Bernoulli resolved the apparent paradox by suggesting that the utility of money is mea- 
sured on a logarithmic scale (i.e., U(S,) = a logz n + b, where S, is the state of having 
$n). What is the expected utility of the game under this assumption? 
d. What is the maximum amount that it would be rational to pay to play the game, assum- 
ing that one's initial wealth is $k ? 
16.4 Assess your own utility for different incremental amounts of money by running a series 
of preference tests between some definite amount 
MI and a lottery Ip, M2; (1 -p), 01. Choose

## [trang 640]

Section 16.8. Summai-v 61 1 
different values of 
 MI and M2, and vary p until you are indifferent between the two choices. 
Plot the resulting utility function. 
lgzjtnp 16.5 Write a computer program to automate the process in Exercise 16.4. Try your pro- gram out on several people of different net worth and political outlook. Comment on the 
consisteilcy of your results, both for an individual and across individuals. 
16.6 How much is a micromort worth to you? Devise a protocol to determine this. Ask 
questions based both on paying to avoid risk and being paid to accept risk. 
16.7 Show that if X1 and X2 are preferentially independent of X3, and X2 and X3 are 
preferentially independent of X1, then X3 and 
XI are 
prefere:ntially independent of X2. 
1-p 16.8 This exercise completes the analysis of the airport-siting problem in Figure 16.5. 
a. Provide reasonable variable domains, probabilities, and utilities for the network, assum- 
ing that there are three possible sites. 
b. Solve the decision problem. 
c. What happens if changes in technology mean that each aircraft generates half as much 
noise? 
d. What if noise avoidance becomes three times more important? 
e. Calculate the VPI for 
AirTrafic, Litigation, and Construction in your model. 
16.9 Repeat Exercise 16.8, using the action-utility representation shown in Figure 16.6. 
16.10 For either of the airport-siting diagrams from Exercises 16.8 and 16.9, to which con- 
ditional probability table entry is the utility most sensitive, given the available evidence? 
16.11 (Adapted from Pearl (1988).) A used-car buyer can decide to carry out various tests 
with various costs (e.g., kick the tires, take the car to a qualified mechanic) and then, depend- 
ing on the outcome of the tests, decide which car to buy. We will assume that the buyer is 
deciding whether to buy car cl, that there is time to carry ouit at most one test, and that tl is 
the test of 
 el and costs $50. 
A car can be in good shape (quality q+) or bad shape (quality q-), and the tests might 
help to indicate what shape the car is in. Car cl costs $1,500, and its market value is $2,000 
if it is in good shape; if not, $700 in repairs will be needed to make it in good shape. The 
buyer's estimate is that cl has a 70% chance of being in good shape. 
a. Draw the decision network that represents this pr'oblem~. 
b. Calculate the expected net gain from buying cl, given no test. 
c. Tests can be described by the probability that the car will pass or fail the test given that 
the car is in good or bad shape. We have the following information: 
P(pass(c1, t~) 
lq+(cl)) = 0.8 
P(pass(c1, 
tl)lq-(ci)) = 0.35 
Use Bayes' theorem to calculate the probability th.at the car will pass (or fail) its test and 
hence the probability that it is in good (or bad) shape gjven each possible test outcome.

## [trang 641]

612 Chapter 16. Making Simple Decisions 
d. Calculate the optimal decisions given either a pass or a fail, and their expected utilities. 
e. Calculate the value of information of the test, and derive an optimal conditional plan 
for the buyer. 
16.12 Prove that the value of information is nonnegative and order-independent, as stated in 
Section 16.6. Explain how it is that one can make a worse decision after receiving information 
than one would have made before receiving it. 
1-p 16.13 Modify and extend the Bayesian network code in the code repository to provide for creation and evaluation of decision networks and the calculation of information value. 
The answers to Exercise 16.1 (where M stands for million): First set: 3M, 1.6M, 1541,41M, 
4768, 221, 649M, 295M, 132, 25,546. Second set: 1917, 155M, 4,50OM, llM, 120,000, 
l.lM, 1,636, 19,340, 
1,595,41,710.
