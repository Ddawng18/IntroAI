---
source: AIMA 2nd edition PDF
pdf_pages: 707-740
book_pages: 678-711
section: Chapter 19. Knowledge in Learning (book p.678)
---

# Chapter 19. Knowledge in Learning (book p.678)

> Trích xuất thô từ PDF gốc, trang PDF 707–740 (trang sách 678–711). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 707]

KNOWLEDGE IN 
19 LEARNING 
In which we examine the problem of learning when you know something already. 
In all of the approaches to learning described in the previous three chapters, the idea is to 
construct a function that has the 
 inputloutput behavior observed in the data. In each case, 
the learning methods can be understood as searching a hypothesis space to find a suitable 
function, starting from only a very basic assumption about the form of the function, such as 
"second degree polynomial" or "decision tree" and a bias such as "simpler is better." Doing 
this amounts to saying that before you can learn something new, you must first forget (almost) 
everything you know. In this chapter, we study learning methods that can take advantage 
PRIORKNOWLEDGE of prior knowledge about the world. In most cases, the prior knowledge is represented 
as general first-order logical theories; thus for the first time we bring together the work on 
knowledge representation and learning. 
Chapter 18 defined pure inductive learning as a process of finding a hypothesis that agrees 
with the observed examples. Here, we specialize this definition to the case where the hypoth- 
esis is represented by a set of logical sentences. Example descriptions and classifications will 
also be logical sentences, and a new example can be classified by inferring a classification 
sentence from the hypothesis and the example description. This approach allows for incre- 
mental construction of hypotheses, one sentence at a time. It also allows for prior knowledge, 
because sentences that are already known can assist in the classification of new examples. 
The logical formulation of learning may seem like a lot of extra work at first, but it turns out 
to clarify many of the issues in learning. It enables us to go well beyond the simple learning 
methods of Chapter 18 by using the full power of logical inference in the service of learning. 
Examples and hypotheses 
Recall from Chapter 18 the restaurant learning problem: learning a rule for deciding whether 
to wait for a table. Examples were described by attributes such as Alternate, Bar, FrilSat,

## [trang 708]

Section 19.1. A Logical Formulation of Learning 679 
and so on. In a logical setting, an example is an object that is described by a logical sentence; 
the attributes become unary predicates. Let us generically call the ith example Xi. For 
instance, the first example from Figure 18.3 is described by the sentences 
We will use the notation Di (Xi) to refer to the description of Xi, where Di can be 
any logical 
expression taking a single argument. The classification of the object is given by the sentence 
Will Wait 
(XI) . 
We will use the generic notation Q (X,) if the example is posil.ive, and 1Q (X,) if the example 
is negative. The complete training set is then just the 
conjuriction of all the description and 
classification sentences. 
The aim of inductive learning in the logical setting is to find an equivalent logical ex- 
pression for the goal predicate Q that we can use to classify examples correctly. Each hypoth- 
CANDIDATE 
DEFINITION esis proposes such an expression, which we call a candidate definition of the goal predicate. 
Using C, to denote the candidate definition, each 
 hypothes~s 
Hz is a sentence of the form 
'v' x Q(x) 
* C,(x). For example, a decision tree asserts that the goal predicate is true 
of an object if only if one of the branches leading to true is satisfied. Thus, the Figure 18.6 
expresses the following logical definition (which we will call H, for future reference): 
'v' r 1Wzll Wazt (r) Patrons (r, Some) 
V 
 Patrons(r, Full) A 
Hungry(r) A Type(r, French) 
V 
 Patrons(r, Full) A 
Hungry(r) A Type(r, Thaz) (19.1) 
A 
 Frz/Sat(r) 
V 
 Patrons(r, Full) A 
Hungry(r) A Type(r, Burger) . 
Each hypothesis predicts that a certain set of examples--namely, those that satisfy its candi- 
EXTENSION date definition-will be examples of the goal predicate. This set is called the extension of 
the predicate. Two hypotheses with different extensions are therefore logically inconsistent 
with each other, because they disagree on their predictions for at least one example. If they 
have the 
same extension, they are logically equivalent. 
The hypothesis space H is the set of all hypotheses (HI, . . . , H,) that the learning algo- 
rithm is designed to entertain. For example, the DECISION-TREE-LEARNING algorithm can 
entertain any decision tree hypothesis defined in terms of the attributes provided; it!; hypoth- 
esis space therefore consists of all these decision trees. Presumably, the learning algorithm 
believes 
that one of the hypotheses is correct; that is, it believes the sentence 
As the examples arrive, hypotheses that are not consistent with the examples can be ruled 
out. Let us examine this notion of consistency more car~efully. Obviously, if hypothesis 
Hi is 
consistent with the entire training set, it has to be consistent with each example. What would 
it mean for it to be inconsistent with an example? This can happen in one of two ways: 
FALSE NEGATIVE e An example can be a false negative for the hypotliesis, if the hypothesis says it should 
be negative but in fact it is positive. For instance, the new example XI3 described by 
Patrons 
(X13, Full) A 
 Wait(X13, 0-10) A ~Hunyry 
(X-13) 
A . . . A Will Wait (X13)

## [trang 709]

680 Chapter 19. Knowledge in Learning 
would be a false negative for the hypothesis H, given earlier. From H, and the example 
description, we can deduce both 
 WillWait(X13), which is what the example says, 
and 
1 
WzllWait(X13), which is what the hypothesis predicts. The hypothesis and the 
example are therefore logically inconsistent. 
FALSE POSITIVE An example can be a false positive for the hypothesis, if the hypothesis says it should 
be positive but in fact it is 
negative.' 
If an example is a false positive or false negative for a hypothesis, then the example and the 
hypothesis are logically inconsistent with each other. Assuming that the example is a correct 
observation of fact, then the hypothesis can be ruled out. Logically, this is exactly analo- 
gous to the resolution rule of inference (see Chapter 9), where the disjunction of hypotheses 
corresponds to a clause and the example corresponds to a literal that resolves against one of 
the literals in the clause. An ordinary logical inference system therefore could, in principle, 
learn from the example by eliminating one or more hypotheses. Suppose, for example, that 
the example is denoted by the sentence 
11, and the hypothesis space is Hl V H2 V H3 V H4. 
Then if Il is inconsistent with H2 and H3, the logical inference system can deduce the new 
hypothesis space H1 V H4. 
We therefore can characterize inductive learning in a logical setting as a process of 
gradually eliminating hypotheses that are inconsistent with the examples, narrowing down 
the possibilities. Because the hypothesis space is usually vast (or even infinite in the case of 
first-order logic), we do not recommend trying to build a learning system using resolution- 
based theorem proving and a complete enumeration of the hypothesis space. Instead, we will 
describe two approaches that find logically consistent hypotheses with much less effort. 
Current-best-hypothesis search 
CURRENT-BEST HYPOTHESIS The idea behind current-best-hypothesis search is to maintain a single hypothesis, and to 
adjust it as new examples arrive in order to maintain consistency. The basic algorithm was 
described by John Stuart Mill (1843), and may well have appeared even earlier. 
Suppose we have some hypothesis such as H,, of which we have grown quite fond. 
As long as each new example is consistent, we need do nothing. Then along comes a false 
negative example, X13. What do we do? Figure 19.l(a) shows H, schematically as a region: 
everything inside the rectangle is part of the extension of H,. The examples that have actually 
been seen so far are shown as "+" or "-", and we see that H, correctly categorizes all the 
examples as positive or negative examples of Will Wait. In Figure 19.l(b), a new example 
(circled) is a false negative: the hypothesis says it should be negative but it is actually positive. 
GENERALIZATION The extension of the hypothesis must be increased to include it. This is called generalization; 
one possible generalization is shown in Figure 19.l(c). Then in Figure 19.l(d), we see a false 
positive: the hypothesis says the new example (circled) should be positive, but it actually is 
negative. The extension of the hypothesis must be decreased to exclude the example. This is 
SPECIALIZATION called specialization; in Figure 19.l(e) we see one possible specialization of the hypothesis. 
The tenns "false positive" and "false negative" are used in medicine to describe erroneous results from lab 
tests. A result is a false positive if it indicates that the patient has the disease when in fact no disease is present.

## [trang 710]

Section 19.1. A Logical Formulation of Learning 68 1 
Figure 19.1 (a) A consistent hypothesis. (b) A false negative. (c) The hypothesis is gen- 
eralized. (d) A false positive. (e) The hypothesis is specialized. 
 J 
The "more general than" and "more specific than" relations between hypotheses provide the 
logical structure on the hypothesis space that makes efficient search possible. 
We can now specify the CURRENT-B EST-LEARNING algorithm, shown in Figure 19.2. 
Notice that each time we consider generalizing or specializing the hypothesis, we miust check 
for consistency with the other examples, because an arbitrary 
increaseldecrease in the exten- 
sion might 
includelexclude previously seen 
negativelpositive exaimples. 
function 
CURRENT-BEST-LEARNING(~X~~~~~S) returns a hypothesis 
H c any hypothesis consistent with the first example in examples 
for each remaining example in examples do 
if e is false positive for H then 
H 
t choose a specialization of H consistent with examples 
else if e is false negative for H then 
H 
+ choose a generalization of H consistent with examples 
if no consistent 
specialization/generalization can be found then fail 
return H 
Figure 19.2 The 
current-best-hypothesis learning algorithm. It searches for a consistent 
hypothesis and backtracks when no consistent 
specialization/generalization can be found. 
We have defined generalization and specialization as operations that change the exten- 
sion of a hypothesis. Now we need to determine exactly how they can be implemented as 
syntactic operations that change the candidate definition associated with the hypothesis, so 
that a prograin can carry them out. This is done by first noting that generalization and. special- 
ization are also logical relationships between hypotheses. If hypothesis 
HI, with definition 
C1, is a generalization of hypothesis H2 with definition C2, then we must have 
't x 
 C2(x) =+ Cl (x) . 
Therefore in order to construct a generalization of 
 Hz, we simply need to find a defini- 
tion Cl that is logically implied by C2. This is easily done. For example, if C2(x) is

## [trang 711]

682 Chapter 19. Knowledge in Learning 
Alternate(x) A 
 Patrons(x, Some), then one possible generalization is given by Cl (x) 
- 
Patrons(x, Some). This is called dropping conditions. Intuitively, it generates a weaker 
definition and therefore allows a larger set of positive examples. There are a number of other 
generalization operations, depending on the language being operated on. Similarly, we can 
specialize a hypothesis by adding extra conditions to its candidate definition or by removing 
disjuncts from a disjunctive definition. Let us see how this works on the restaurant example, 
using the data in Figure 18.3. 
The first example X1 is positive. 
Alternate(X1) is true, so let the initial hypothesis be 
HI : Vx Will Wait(x) 
H 
 Alternate(x) . 
The second example X2 is negative. 
HI predicts it to be positive, so it is a false positive. 
Therefore, we need to specialize 
HI. This can be done by adding an extra condition 
that will rule out X2. One possibility is 
H2 : Vx Will Wait (x) 
# 
Alternate(x) 
A 
Patrons(x, Some) 
The third example Xg is positive. H2 predicts it to be negative, so it is a false negative. 
Therefore, we need to generalize H2. We drop the Alternate condition, yielding 
H3 : V x Will Wait(x) 
++ Patrons (x, Some) 
The fourth example Xg is positive. H3 predicts it to be negative, so it is a false negative. 
We therefore need to generalize H3. We cannot drop the Patrons condition, because 
that would yield an all-inclusive hypothesis that would be inconsistent with X2. One 
possibility is to add a disjunct: 
H4 : Vx Will Wait (x) 
($ 
 Patrons(x, Some) 
V 
 (Patrons(x, Full) A 
Fri/Sat(x)) 
Already, the hypothesis is starting to look reasonable. Obviously, there are other possibilities 
consistent with the first four examples; here are two of them: 
Hi : Vx Will Wait(x) 
# 
1 
WaitEstimate(x, 30-60) . 
Hi : 'd x Will Wait (x) 
# Patrons (x, Some) 
V (Patrons (x, Full) A 
 WaitEstimate (x, 10-30)) . 
The CURRENT-BEST-LEARNING algorithm is described nondeterministically, because at any 
point, there may be several possible specializations or generalizations that can be applied. The 
choices that are made will not necessarily lead to the simplest hypothesis, and may lead to an 
unrecoverable situation where no simple modification of the hypothesis is consistent with all 
of the data. In such cases, the program must backtrack to a previous choice point. 
The CURRENT-BEST-LEARNING algorithm and its variants have been used in many 
machine learning systems, starting with Patrick Winston's (1970) "arch-learning" program. 
With a large number of instances and a large space, however, some difficulties arise: 
1. Checking all the previous instances over again for each modification is very expensive. 
2. The search process may involve a great deal of backtracking. As we saw in Chapter 18, 
hypothesis space can be a doubly exponentially large place.

## [trang 712]

Section 19.1. A Logical Formulation of Learning 683 
Least-commitment search 
Backtracking arises because the 
current-best-hypothesi~s approach has to choose a particular 
hypothesis as its best guess even though it does not have enough data yet to be wre of the 
choice. What we can do instead is to keep around all and only those hypotheses that are 
consistent with all the data so far. Each new instance will either have no effect or will get 
rid of some of the hypotheses. Recall that the original hypothesis space can be viewed as a 
disjunctive sentence 
HlVH2VH 
3...VHn. 
As various hypotheses are found to be inconsistent with the examples, this disjunction shrinks, 
retaining only those hypotheses not ruled out. Assuming that the original hypothesis space 
does in fact contain the right answer, the reduced disjunction must still contain the right an- 
swer because only incorrect hypotheses have been removed. The set of hypotheses remaining 
VERSIONSPACE is called the version space, and the learning algorithm (sketched in Figure 19.3) is called the 
CANDIDATE 
ELIMINATION version space learning algorithm (also the candidate ellimination algorithm). 
function 
VERSION-SPACE-LEARNING(~X~~~~~S) retur~ns a version space 
local variables: V, the version space: the set of all hypotheses 
V c the set of all hypotheses 
for each example e in examples do 
if V is not empty then V 
+ 
VERSION-SPACE-UPDATE('V, e) 
return V 
function VERSION-SPACE-UPDATE( V, e) returns an upldated version space 
V c {h E V : h is consistent with e) 
Figure 19.3 The version space learning algorithm. 11: finds a subset of V that is consistent 
with the examples. 
One important property of this approach is that it is incremental: one never has to 
go back and reexamine the old examples. All remaining 
hypotheses are guaranteed to be 
consistent with them anyway. It is also a 
least-commiltment algorithm because it makes no 
arbitrary choices (cf. the partial-order planning algorithm in Chapter 11). But there is an 
obvious problem. We already said that the hypothesis space is enormous, so how can we 
possibly write down this enormous disjunction? 
The following simple analogy is very helpful. Mow do you represent all the real num- 
bers between 1 and 2? After all, there is an infinite number of them! The answer is to use an 
interval representation that just specifies the boundaries of the set: [1,2]. It works because we 
have an ordering on the real numbers. 
We alslo have an ordering on the hypothesis space, namely, 
generalization/specialization. 
This is a pal-tial ordering, which means that each boundary will not be a point 
but rather a 
BOUNDARY SET set of hypotheses called a boundary set. The great thing is that we can represent the entire

## [trang 713]

684 Chapter 19. Knowledge in Learning 
This regian all inconsistent 
More general 
I More specific 
I 
This region all inconsistent 
I Figure 19.4 The version space contains all hypotheses consistent with the examples. 
 I 
G-SET version space using just two boundary sets: a most general boundary (the G-set) and a most 
S-SET specific boundary (the S-set). Everything in between is guaranteed to be consistent with the 
examples. Before we prove this, let us recap: 
The current version space is the set of hypotheses consistent with all the examples so 
far. It is represented by the S-set and G-set, each of which is a set of hypotheses. 
Every member of the S-set is consistent with all observations so far, and there are no 
consistent hypotheses that are more specific. 
Every member of the G-set is consistent with all observations so far, and there are no 
consistent hypotheses that are more general. 
We want the initial version space (before any examples have been seen) to represent all possi- 
ble hypotheses. We do this by setting the G-set to contain Due (the hypothesis that contains 
everything), and the S-set to contain False (the hypothesis whose extension is empty). 
Figure 19.4 shows the general structure of the boundary set representation of the version 
space. To show that the representation is sufficient, we need the following two properties: 
1. Every consistent hypothesis (other than those in the boundary sets) is more specific than 
some member of the G-set, and more general than some member of the S-set. (That is, 
there are no "stragglers" left outside.) This follows directly from the definitions of S 
and G. If there were a straggler h, then it would have to be no more specific than any 
member of G, in which case it belongs in G; or no more general than any member of 
S, in which case it belongs in S. 
2. Every hypothesis more specific than some member of the G-set and more general than 
some member of the S-set is a consistent hypothesis. (That is, there are no "holes" be-

## [trang 714]

Section 19.1. A Logical Formulation of Learning 685 
tween the boundaries.) Any h between S and G must reject all the negative examples 
rejected by each member of G (because it is more specific), and must accept all the pos- 
itive examples accepted by any member of S (because it is more general). Thus, h must 
agree with all the examples, and therefore cannot be inconsistent. Figure 19.5 shows 
the si1:uation: there are no known examples outside S but inside G, so any hypothesis 
in the gap must be consistent. 
We have therefore shown that if S and G are maintained according to their definitions, then 
they provide a satisfactory representation of the version space. The only remaining problem 
is how to update S and G for a new example (the job of the VERSION-SPACE-UPDATE 
function). This may appear rather complicated at first, but from the definitions and with the 
help of Figure 19.4, it is not too hard to reconstruct the algorithm. 
1 
Figure 19.5 The extensions of the members of G and S. No known examples lie in 
between the two sets of boundaries. 
We need to worry about the members Si and Gi of the S- and G-sets. For each one, the 
new instance may be a false positive or a false negative. 
I. False positive for Si: This means Si is too general, but there are no consistent special- 
izations of Si (by definition), so we throw it out ad the S-set. 
2. False negative for Si: This means Si is too specific, so we replace it by all its immediate 
generalizations, provided they are more specific t.han some member of G. 
3. False positive for Gi: This means Gi is too general, so we replace it by all its immediate 
specializations, provided they are more general th~an some member of S. 
4. False negative for Gi: This means Gi is too specific, but there are no consistent gener- 
alizations of Gi (by definition) so we throw it out of the G-set. 
We continue these operations for each new instance until one of three things happens: 
1. We have exactly one concept left in the version space, in which case we return it as the 
unique hypothesis. 
2. The version space collapses-either S or G becomes empty, indicating that there are 
no con~sistent hypotheses for the training set. This is the same case as the failure of the 
simple version of the decision tree algorithm.

## [trang 715]

686 Chapter 19. Knowledge in Learning 
3. We run out of examples with several hypotheses remaining in the version space. This 
means the version space represents a disjunction of hypotheses. For any new example, 
if all the disjuncts agree, then we can return their classification of the example. If they 
disagree, one possibility is to take the majority vote. 
We leave as an exercise the application of the VERSION-SPACE-LEARNING algorithm to the 
restaurant data. 
There are two principal drawbacks to the version-space approach: 
If the domain contains noise or insufficient attributes for exact classification, the version 
space will always collapse. 
If we allow unlimited disjunction in the hypothesis space, the S-set will always contain 
a single most-specific hypothesis, namely, the disjunction of the descriptions of the 
positive examples seen to date. Similarly, the G-set will contain just the negation of the 
disjunction of the descriptions of the negative examples. 
For some hypothesis spaces, the number of elements in the S-set of G-set may grow 
exponentially in the number of attributes, even though efficient learning algorithms exist 
for those hypothesis spaces. 
To date, no completely successful solution has been found for the problem of noise. The 
problem of disjunction can be addressed by allowing limited forms of disjunction or by in- 
GENERnLJzAT'oN HIERARCHY cluding a generalization hierarchy of more general predicates. For example, instead of 
using the disjunction 
 WaitEstimate(x, 30-60) V 
 WaitEstimate(x, >60), we might use the 
single literal Long Wait(x). The set of generalization and specialization operations can be 
easily extended to handle this. 
The pure version space algorithm was first applied in the 
 M~~~-DENDRAL system, 
which was designed to learn rules for predicting how molecules would break into pieces in 
a mass spectrometer (Buchanan and Mitchell, 1978). 
 M~~~-DENDRAL was able to generate 
rules that were sufficiently novel to warrant publication in a journal of analytical 
chernistry- 
the first real scientific knowledge generated by a computer program. It was also used in the 
elegant LEX system (Mitchell et al., 1983), which was able to learn to solve symbolic integra- 
tion problems by studying its own successes and failures. Although version space methods 
are probably not practical in most real-world learning problems, mainly because of noise, 
they provide a good deal of insight into the logical structure of hypothesis space. 
The preceding section described the simplest setting for inductive learning. To understand the 
role of prior knowledge, we need to talk about the logical relationships among hypotheses, 
example descriptions, and classifications. Let Descriptions denote the conjunction of all the 
example descriptions in the training set, and let Classifications denote the conjunction of all 
the example classifications. Then a Hypothesis that "explains the observations" must satisfy

## [trang 716]

Section 19.2. Knowledge in Learning 687 
the followiizg property (recall that 
k means "logically entails"): 
Hypothesis A 
Descrzptions 
 k Classifications . (19.3) 
ENTAILMENT 
CONSTRAINT We call this kind of relationship an entailment constraint, in which Hypothesis is the "un- 
known." Pure inductive learning means solving this constraint, where Hypotheszs is drawn 
from some predefined hypothesis space. For example, if we consider a decision tree as a 
logical formula (see Equation (19.1) on page 679), then a decision tree that is consistent with 
all the examples will satisfy Equation (19.3). If we place no restrictions on the logical form 
of the hypothesis, of course, then Hypotheszs = 
Classzficatzons also satisfies the constraint. 
Ockham
7
s razor tells us to prefer small, consistent hypotheses, so we try to do better than 
simply memorizing the examples. 
This simple knowledge-free picture of inductive learning persisted until the early 1980s. 
The modem approach is to design agents that already kitow something and are trying to learn 
some more This may not sound like a terrifically deep insight, but it makes quite a difference 
to the way 
we design agents. It might also have some relevance to our theories albout how 
science itself works. The general idea is shown schematically in Figure 19.6. 
Figure 19.6 A cumulative learning process uses, and adds to, its stock of background 
knowledge over time. 
If we want to build an autonomous learning agent that uses background knowledge, the 
agent must have some method for obtaining the background knowledge in the first place, in 
order for it to be used in the new learning episodes. This method rnust itself be a learning 
process. The agent's life history will therefore be characterized by cumulative, or incremen- 
tal, development. Presumably, the agent could start out with nothing, performing inductions 
in vacuo like a good little pure induction program. But once it has eaten from the Tree of 
Knowledge, it can no longer pursue such naive speculations and. should use its 
background 
knowledge to learn more and more effectively. The question is then how to actually do this. 
Some simple examples 
Let US consider some commonsense examples of learning with background knowledge. Many 
apparently rational cases of inferential behavior in the face of observations clearly do not 
follow the simple principles of pure induction. 
Sometimes one leaps to general conclusions after only one observation. Gary Larson 
once drew a cartoon in which a bespectacled caveman, Zog, is roasting his lizard on

## [trang 717]

688 Chapter 19. Knowledge in Learning 
the end of a pointed stick. He is watched by an amazed crowd of his less intellectual 
contemporaries, who have been using their bare hands to hold their victuals over the fire. 
This enlightening experience is enough to convince the watchers of a general principle 
of painless cooking. 
r Or consider the case of the traveller to Brazil meeting her first Brazilian. On hearing 
him speak Portuguese, she immediately concludes that Brazilians speak Portuguese, yet 
on discovering that his name is Fernando, she does not conclude that all Brazilians are 
called Fernando. Similar examples appear in science. For example, when a freshman 
physics student measures the density and conductance of a sample of copper at a par- 
ticular temperature, she is quite confident in generalizing those values to all pieces of 
copper. Yet when she measures its mass, she does not even consider the hypothesis that 
all pieces of copper have that mass. On the other hand, it would be quite reasonable to 
make such a generalization over all pennies. 
r Finally, consider the case of a pharmacologically ignorant but diagnostically sophisti- 
cated medical student observing a consulting session between a patient and an expert 
internist. After a series of questions and answers, the expert tells the patient to take a 
course of a particular antibiotic. The medical student infers the general rule that that 
particular antibiotic is effective for a particular type of infection. 
These are all cases in which the use of background knowledge allows much faster learning 
than one might expect from a pure induction program. 
Some general schemes 
In each of the preceding examples, one can appeal to prior knowledge to try to justify the 
generalizations chosen. We will now look at what kinds of entailment constraints are operat- 
ing in each case. The constraints will involve the Background knowledge, in addition to the 
Hypothesis and the observed Descriptions and Classifications. 
In the case of lizard toasting, the cavemen generalize by explaining the success of the 
pointed stick: it supports the lizard while keeping the hand away from the fire. From this 
explanation, they can infer a general rule: that any long, rigid, sharp object can be used to toast 
small, soft-bodied edibles. This kind of generalization process has been called 
explanation- 
EXPLANATION 
BASED 
LEARNING 
based learning, or EBL. Notice that the general rule follows logically from the background 
knowledge possessed by the cavemen. Hence, the entailment constraints satisfied by EBL are 
the following: 
Hypothesis A Descrzptions 
 I= 
 Classificatzons 
Background Hypothesis . 
Because EBL uses Equation (19.3), it was initially thought to be a better way to learn from 
examples. But because it requires that the background knowledge be sufficient to explain 
the Hypothesis, which in turn explains the observations, the agent does not actually learn 
anything factually new from the instance. The agent could have derived the example from 
what it already knew, although that might have required an unreasonable amount of compu- 
tation. EBL is now viewed as a method for converting first-principles theories into useful, 
special-purpose knowledge. We describe algorithms for EBL in Section 19.3.

## [trang 718]

Section 19.2. Knowledge in Learning 
 -- 
689 
The situation of our traveler in Brazil is quite different, for she cannot necessarily ex- 
plain why Fernando speaks the way he does, unless she knows her Papal bulls. Moreover, 
the same generalization would be forthcoming from a traveler entirely ignorant of colonial 
history. The relevant prior knowledge in this case is that, within any given country, most 
people tend to speak the same language; on the other hand, Fernando is not assumed to be 
the name sf all Brazilians because this kind of regularity does not hold for names. Similarly, 
the freshma.n physics student also would be hard put to explain the particular values that she 
discovers for the conductance and density of copper. Slhe does know, however, that the mate- 
rial of which an object is composed and its temperature together determine its con~ductance. 
RELEVANCE In each case, the prior knowledge Background concerns the relevance of a set of features to 
the goal predicate. This knowledge, together with the 
obsen~ations, allows the agent to infer 
a new, general rule that explains the observations: 
Hypothesis A Descriptions 
I= 
 ClasszficaiFions , (19.4) Background A 
Descrzptions A Classifications 
+ 
,Hypothesis . 
RELEVANCE-BASED We call this kind of generalization relevance-based learning, or RBL (although the name is LEARNING 
not standard). Notice that whereas RBL does make usie of the content of the observations, it 
does not produce hypotheses that go beyond the logical content of the background knowledge 
and the observations. It is a deductive form of learning and cannot by itself account for the 
creation of new knowledge starting from scratch. 
In the case of the medical student watching the expert, we assume that the student's 
prior knowledge is sufficient to infer the patient's disease D from the symptoms. This is 
not, however, enough to explain the fact that the doctor prescribes a particular medicine M. 
The student needs to propose another rule, namely, that 
 Ad generally is effective against 
D. Given this rule and the student's prior knowledge, the student can now explain why the 
expert prescribes M in this particular case. We can generalize this example to 
come up with 
the entailment constraint: 
Background A Hypothesis A Descriptions 
I= 
 c7lassijications . (19.5) 
That is, the background knowledge and the new hypothesis combine to explain the examples. 
As with 
pure inductive learning, the learning algorithm should propose hypotheses that are as 
simple as possible, consistent with this constraint. Algorithms that satisfy constraint (19.5) 
KNOWLEDGE-BASED 
INDUCTIVE 
LEARNING are called knowledge-based inductive learning, or KBIL, algorithms. KBIL algorithms, which are described in detail in Section 19.5, have been studied 
~~$~~~$M:~IC mainly in the field of inductive logic programming, or ILP. In ILP systems, prior knowl- 
edge plays 
two key roles in reducing the complexity of learning: 
1. Because any hypothesis generated must be consistent with the prior knowledge as well 
as with the new observations, the effective hypothesis space size is reduced 
.to include 
only those theories that are consistent with what is already known. 
2. For any given set of observations, the size of the hypothesis required to construct an 
explanation for the observations can be much reduced, because the prior knowledge 
will be available to help out the new rules in explaining the observations. The smaller 
the hypothesis, the easier it is to find.

## [trang 719]

690 Chapter 19. Knowledge in Learning 
In addition to allowing the use of prior knowledge in induction, ILP systems can formulate 
hypotheses in general first-order logic, rather than in the restricted attribute-based language 
of Chapter 18. This means that they can learn in environments that cannot be understood by 
simpler systems. 
As we explained in the introduction to this chapter, explanation-based learning is a method for 
extracting general rules from individual observations. As an example, consider the problem 
of differentiating and simplifying algebraic expressions (Exercise 9.15). If we differentiate 
an expression such as 
x2 with respect to X, we obtain 2X. (Notice that we use a capital 
letter for the arithmetic unknown X, to distinguish it from the logical variable x.) In a logical 
reasoning system, the goal might be expressed as 
~~~(~erivative(~~, X) = d, KB), with 
solution d = 2X. 
Anyone who knows differential calculus can see this solution "by inspection" as a result 
of practice in solving such problems. A student encountering such problems for the first time, 
or a program with no experience, will have a much more difficult job. Application of the 
standard rules of differentiation eventually yields the expression 1 x (2 x 
 (x(~~'))), and 
eventually this simplifies to 2X. In the authors
7 
logic programming implementation, this 
takes 136 proof steps, of which 99 are on dead-end branches in the proof. After such an 
experience, we would like the program to solve the same problem much more quickly the 
next time it arises.. 
MEMOIZATION The technique of memoization has long been used in computer science to speed up 
programs by saving the results of computation. The basic idea of memo functions is to 
accumulate a database of 
 inputloutput pairs; when the function is called, it first checks the 
database to see whether it can avoid solving the problem from scratch. Explanation-based 
learning takes this a good deal further, by creating general rules that cover an entire class 
of cases. In the case of differentiation, memoization would remember that the derivative of 
x2 with respect to X is 2X, but would leave the agent to calculate the derivative of Z2 with 
respect to Z from scratch. We would like to be able to extract the general rule2 that for any 
arithmetic unknown u, the derivative of u2 with respect to u is 2u. In logical terms, this is 
expressed by the rule 
Arithmetic 
Unknowa(u) 
+ 
~erivative(u~, u) = 2u . 
If the knowledge base contains such a rule, then any new case that is an instance of this rule 
can be solved immediately. 
This is, of course, merely a trivial example of a very general phenomenon. Once some- 
thing is understood, it can be generalized and reused in other circumstances. It becomes an 
"obvious" step and can then be used as a building block in solving problems still more com- 
plex. Alfred North Whitehead (191 
I), co-author with Bertrand Russell of Principia Mathe- 
Of course, a general rule for un can also be produced, but the current example suffices to make the point.

## [trang 720]

Section 19.3. Explanation-Based Learning 69 1 
matica, wrote "Civilization advances by extending the number of important operations that 
we can do without thinking about them," perhaps himself applying EBL to his understanding 
of events such as Zog's discovery. If you have understood the basic idea of the differenti- 
ation example, then your brain is already busily trying to extract the general principles of 
explanation-based learning from it. Notice that you hadn't already invented EBL before you 
saw the example. Like the cavemen watching Zog, 
you (and we) needed an example before 
we could generate the basic principles. This is because explaining why something is a good 
idea is mucli easier than coming up with the idea in the first place. 
Extracting general rules from examples 
The basic idea behind EBL is first to construct an explanation of the observation using prior 
knowledge, and then to establish a definition of the cla.ss of cases for which the saime expla- 
nation structure can be used. This definition provides  the basis for a rule covering all of the 
cases in the class. The "explanation" can be a logical proof, but more generally it can be any 
reasoning or problem-solving process whose steps are well defined. The key is to be able to 
identify the necessary conditions for those same steps to apply to another case. 
We will use for our reasoning system the simple backward-chaining theorem prover 
described in Chapter 9. The proof tree for 
~erivative(~~, X) = 2X is too large to use as an 
example, so we will use a simpler problem to illustrate the generalization method. Suppose 
our problerri is to simplify 1 x (0 + X). The knowledge base includes the following rules: 
Rewrite(u, v) A 
Simplify(v, w) + 
Simplzfy(u, w) . 
Primitive (u) ==+- Simp Lify (u, u) . 
A~ithmetic Unknown (u) 
+ Primitive (u) . 
Number (u) 
+ Primitive (u) . 
Rewrite(1 x u, u) . 
Rewrite(0 + u, u) . 
The proof that the answer is X is shown in the top half of Figure 19.7. The EBL method 
actually conlstructs two proof trees simultaneously. The second proof tree uses a variabilized 
goal in which the constants from the original goal are replaced by variables. As the original 
proof proce~eds, the variabilized proof proceeds in step, using exactly the same rule applica- 
tions. This could cause some of the variables to become instantiated. For example, in order 
to use the rule 
Rewrite(1 x u, u), the variable x in the subgoal 
Rewrite(x x (y + z), v) must 
be bound to 1. Similarly, y must be bound to 0 in the subgoal 
Rewrite(y + z, v') in order to 
use the rule 
Rewrite(0 + u, u). Once we have the generalized proof tree, we take 
the leaves 
(with the necessary bindings) and form a general rule fior the goal predicate: 
Rewrite(1 x (0 + z), 0 + z) A 
Rewrite(0 + z, z) A Arithmetic 
Unknown(z) 
+ 
Simplify(1 x (0 + z), z) . 
Notice that 
the first two conditions on the left-hand side are true regardless of the value of z. 
We can therefore drop them from the rule, yielding 
ArithmeticUnknown(z) + 
Szmplify(1 x (0 $- z), z)

## [trang 721]

692 Chapter 19. Knowledge in Learning 
Rewrite(1 x (O+X),v) 
Yes. Iv/O+Xl 
Rewrite(O+X,vf) 
Yes, {v'/X] 
Figure 19.7 Proof trees for the simplification problem. The first tree shows the proof for 
the original problem instance, from which we can derive 
I 
ArithmeticUnknown(X) 
I Arithmetic 
Unknown(z) =+ Simplify(1 x (0 + z), z) 
Simplify(x x Cy+z),w) 
The second shows the proof for a problem instance with all constants replaced by variables, 
from which we can derive a variety of other rules. 
Yes, 
{ 
 } 
In general, conditions can be dropped from the final rule if they impose no constraints on the 
variables on the right-hand side of the rule, because the resulting rule will still be true and 
will be more efficient. Notice that we cannot drop the condition 
 ArithmeticUnknown(z), 
because not all possible values of x are arithmetic unknowns. Values other than arithmetic 
unknowns might require different forms of simplification: for example, if z were 2 x 3, then 
the correct simplification of 1 x (0 + (2 x 3)) would be 6 and not 2 x 3. 
To recap, the basic EBL process works as follows: 
1. Given an example, construct a proof that the goal predicate applies to the example using 
the available background knowledge. 
2. In parallel, construct a generalized proof tree for the variabilized goal using the same 
inference steps as in the original proof. 
3. Construct a new rule whose left-hand side consists of the leaves of the proof tree and 
whose right-hand side is the variabilized goal (after applying the necessary bindings 
from the generalized proof). 
4. Drop any conditions that are true regardless of the values of the variables in the goal. 
Rewrite(x 
x Cy+z),v) 
 1 
 ~implif~(y+z,w) 
1 
Yes, {x/l, v/y+z] 
Simplzfi(z, w) 
Yes, {y/O, 
i~'/z} 
 {w/z) 
Primitive(z) 
I

## [trang 722]

Section 19.3. Explanation-Based Learning 693 
Improving efficiency 
The generalized proof tree in Figure 19.7 actually yields more than one generalized rule. For 
example, if we terminate, or prune, the growth of the right-hand branch in the proof tree 
when it reaches the Primitive step, we get the rule 
Prirnitive(z) 
+ 
Simplify(1 x (0 + z), z) . 
This rule is as valid as, but more general than, the rule using Arithmetic Unknown, because 
it covers cases where z is a number. We can extract a still more general rule by pruning after 
the step 
Simplify(y + 
2, w), yielding the rule 
Simplzfy(y + z, w) 
+ 
Simplify(1 x (y + x), w) . 
In general, a rule can be extracted from any partial subtree of the generalized proof tree. Now 
we have a problem: which of these rules do we choose? 
The choice of which rule to generate comes down to the question of efficiency. There 
are three factors involved in the analysis of efficiency gains from EBL: 
1. Adding large numbers of rules can slow down the reasoning process, because the in- 
ference mechanism must still check those rules even in cases where they do riot yield a 
solution. In other words, it increases the branching factor in the search space. 
2. To compensate for the slowdown in reasoning, tlhe derived rules must offer significant 
increases in speed for the cases that they do cover. These increases come about mainly 
because the derived rules avoid dead ends that would otherwise be taken, but also be- 
cause they shorten the proof itself. 
3. Deriv~ed rules should be as general as possible, SCI that they apply to the largest possible 
set of cases. 
A common approach to ensuring that derived rules are efficient is to insist on the 
operational- 
OPERATIONALITY ity of each subgoal in the rule. A subgoal is operational if it is "easy" to solve. For example, 
the subgoal 
Primitive(z) is easy to solve, requiring 
at most two steps, whereas th~e subgoal 
Simplify(y + z, w) could lead to an arbitrary amount of inference, depending on the values 
of y and z. If a test for operationality is carried out at each step in the construction of the 
generalized proof, then we can prune the rest of a branch as soon as an operational subgoal is 
found, keeping just the operational subgoal as a conjur~ct of  he new rule. 
Unfortunately, there is usually a tradeoff between operationality and generality. More 
specific subgoals are generally easier to solve but cover fewer cases. Also, 
ope]-ationality 
is a matter of degree: one or 2 steps is definitely operational, but what about 110 or 
 loo? 
Finally, the cost of solving a given subgoal depends om what other rules are available in the 
knowledge base. It can go up or down as more rules are added. Thus, EBL systems really 
face a very complex optimization problem in trying to maximize the efficiency of a given 
initial knowledge base. It is sometimes possible to derive a mathematical model of the effect 
on overall efficiency of adding a given rule and to use this model to select the best rule to 
add. The analysis can become very complicated, however, especially when recursive rules 
are involved. One promising approach is to address the problem of efficiency empirically, 
simply by adding several rules and seeing which ones are useful and actually speed things up.

## [trang 723]

694 Chapter 19. Knowledge in Learning 
Empirical analysis of efficiency is actually at the heart of EBL. What we have been 
calling loosely the "efficiency of a given knowledge base" is actually the average-case com- 
plexity on a distribution of problems. By generalizing from past example problems, EBL 
makes the knowledge base more eficient for the kind of problems that it is reasonable to 
expect. This works as long as the distribution of past examples is roughly the same as for 
future examples-the same assumption used for PAC-learning in Section 18.5. If the EBL 
system is carefully engineered, it is possible to obtain significant speedups. For example, a 
very large Prolog-based natural language system designed for speech-to-speech translation 
between Swedish and English was able to achieve real-time performance only by the appli- 
cation of EBL to the parsing process (Samuelsson and Rayner, 1991). 
Our traveler in Brazil seems to be able to make a confident generalization concerning the lan- 
guage spoken by other Brazilians. The inference is sanctioned by her background knowledge, 
namely, that people in a given country (usually) speak the same language. We can express 
this in first-order logic as 
 follow^:^ 
(Literal translation: "If x and y have the same nationality n and x speaks language 1, then y 
also speaks it.") It is not difficult to show that, from this sentence and the observation that 
Nationality(Fernando, Brazil) A 
Language(Fernand0, Portuguese) , 
the following conclusion is entailed (see Exercise 19.1): 
Nationality (x, Brazil) + Language (x, Portuguese) . 
Sentences such as (19.6) express a strict form of relevance: given nationality, language 
is fully determined. (Put another way: language is a function of nationality.) These sentences 
FUNCTIONAL are called functional dependencies or determinations. They occur so commonly in certain 
DETERMINATIONS kinds of applications (e.g., defining database designs) that a special syntax is used to write 
them. We adopt the notation of Davies (1985): 
Nationality (x, n) 
+ 
Language(x, 1) 
As usual, this is simply a syntactic sugaring, but it makes it clear that the determination is 
really a relationship between the predicates: nationality determines language. The relevant 
properties determining conductance and density can be expressed similarly: 
Material(x, m) A 
 Temperature(x, t) F 
Conductance(x, p) ; 
Material(x, m) A 
 Temperature(x, t) F Density (x, d) . 
The corresponding generalizations follow logically from the determinations and observations. 
We assume for the sake of simplicity that a person speaks only one language. Clearly, the rule also would have 
to be amended for countries such as Switzerland and India.

## [trang 724]

Section 19.4. Learning Using Relevance Information 695 
Determining the hypothesis space 
Although the determinations sanction general conclusions concerning all Brazilians, or all 
pieces of copper at a given temperature, they cannot, of course, yield a general predictive 
theory for all nationalities, or for all temperatures and materials, from a single example. 
Their main (effect can be seen as limiting the space of hypotheses that the learning agent need 
consider. In predicting conductance, for example, one need consider only material and tem- 
perature and can ignore mass, ownership, day of the week, the current president, and so on. 
Hypotheses can certainly include terms that are in turn determined by material and temper- 
ature, such as molecular structure, thermal energy, or free-electron density. 
 Determinations 
specib a suficient basis vocabulary from which to construct hypotlzeses concerning the target 
predicate. This statement can be proven by showing that a given determination is logically 
equivalent to a statement that the correct definition of the target predicate is one of the set of 
all definitioins expressible using the predicates on the left-hand side of the determination. 
Intuitively, it is clear that a reduction in the hypothesis space size should make it eas- 
ier to learn the target predicate. Using the basic results of computational learning theory 
(Section 18.5), we can quantify the possible gains. First, recall that for Boolean Functions, 
log(lH1) examples are required to converge to a reasonable hypothesis, where jH1 is the size 
of the hypothesis space. If the learner has n Boolean features with which to construct hy- 
potheses, then, in the absence of further restrictions, JEII = 0(2"), so the number of exam- 
ples is 
0(2n). If the determination contains d predicates in th~e left-hand side, the learner will 
require only 
~(2~) examples, a reduction of 
 0(2n-d). For biased hypothesis spaces, such as 
a conjunctively biased space, the reduction will be less dramatic, but still significant. 
Learning and using relevance information 
As we stated in the introduction to this chapter, prior knowledge is useful in learning, but it too 
has to be learned. In order to provide a complete story of relevance-based learning, we must 
therefore provide a learning algorithm for determinations. 'The learning algorithm we now 
present is based on a straightforward attempt to find the simplest determination consistent 
with the observations. A determination P 
+ Q says that if any examples match on P, then 
they must also match on Q. A determination is therefore consistent with a set of examples 
if every pail. that matches on the predicates on the left-hand side also matches on the target 
predicate-that is, has the same classification. For example, suppose we have the following 
examples of conductance measurements on material samples: 
Copper 
100 Lead 0.04 
26 Lead 0.05

## [trang 725]

696 Chapter 19. Knowledge in Learning 
function 
MINIMAL-CONSISTENT-DET(E, A) returns a set of attributes 
inputs: E, a set of examples 
A, a set of attributes, of size n 
forii-0, ..., ndo 
for each subset Ai of A of size i do 
if 
 CONSISTENT-DET?(A~, E) then return Ai 
function 
CONSISTENT-DET?(A, E) returns a h-uth-value 
inputs: A, a set of attributes 
E, a set of examples 
local variables: H. a hash table 
for each example e in E do 
if some example in H has the same values as e for the attributes A 
but a different classification then return false 
store the class of e in H, indexed by the values for attributes A of the example e 
return true 
Figure 19.8 An algorithm for finding a minimal consistent determination. 
The minimal consistent determination is Material A Temperature > Conductance. There 
is a nonminimal but consistent determination, namely, Mass A Size A Temperature 
 > 
Conductance. This is consistent with the examples because mass and size determine density 
and, in our data set, we do not have two different materials with the same density. As usual, 
we would need a larger sample set in order to eliminate a nearly correct hypothesis. 
There are several possible algorithms for finding minimal consistent determinations. 
The most obvious approach is to conduct a search through the space of determinations, check- 
ing all determinations with one predicate, two predicates, and so on, until a consistent deter- 
mination is found. We will assume a simple attribute-based representation, like that used 
for decision-tree learning in Chapter 18. A determination d will be represented by the set 
of attributes on the left-hand side, because the target predicate is assumed fixed. The basic 
algorithm is outlined in Figure 19.8. 
The time complexity of this algorithm depends on the size of the smallest consistent 
determination. Suppose this determination has p attributes out of the n total attributes. Then 
the algorithm will not find it until searching the subsets of A of size p. There are (F) = O(nP) 
such subsets; hence the algorithm is exponential in the size of the minimal determination. It 
turns out that the problem is 
NP-complete, so we cannot expect to do better in the general 
case. In most domains, however, there will be sufficient local structure (see Chapter 14 for a 
definition of locally structured domains) that p will be small. 
Given an algorithm for learning 
determinations, a learning agent has a way to construct 
a minimal hypothesis within which to learn the target predicate. For example, we can combine 
MINIMAL-CONSISTENT-DET with the DECISION-TREE-LEARNING algorithm. This yields 
a relevance-based decision-tree learning algorithm RBDTL that first identifies a minimal

## [trang 726]

Section 19.5. Inductive Logic Programming 697 
1 d 
RBDTL -- 
DTL . 
- 
- 
- - - 
- . 
0.4 
 1-- 
0 20 40 60 80 100 120 140 
Training set size 
Figure 19.9 A performance comparison between RBDTL 
depends on only 5 of 16 attributes. 
DECIS~ON-TREE-LEARNING on randomly generatled data for a target function that 
set of relevant attributes and then passes this set to the decision tree algorithm for learning. 
Unlike DECISION-TREE-LEARNING, RBDTL simultaneously learns and uses relevance in- 
formation in order to minimize its hypothesis space. We expect that RBDTL will learn faster 
than DECISION-TREE-LEARNING, and this is in fact the case. Figure 19.9 shows the learning 
performance for the two algorithms on randomly generated data for a function that depends 
on only 5 of 16 attributes. Obviously, in cases where all the available attributes are relevant, 
RBDTL will show no advantage. 
DECLARATIVE BIAS This section has only scratched the surface of the: field of declarative bias, which aims 
to understand how prior knowledge can be used to identify the appropriate hypothesis space 
within which to search for the correct target definition. There are many unanswered questions: 
How can the algorithms be extended to handle noise? 
Can 
we handle continuous-valued variables? 
How can other kinds of prior knowledge be used, besides determinations? 
How 
(can the algorithms be generalized to cover any first-order theory, rather than just 
an attribute-based representation? 
Some of these questions are addressed in the next section. 
Inductive logic programming (ILP) combines inductive: methods with the power of first-order 
representations, concentrating in particular on the 
relpresentati~on of theories as logic pro- 
gram~.~ It lhas gained popularity for three reasons. First, IL,P offers a rigorous approach to 
It might be appropriate at this point for the reader to refer to Chapter 9 for some of the underlying concepts, 
including Horn clauses, conjunctive normal form, unification, and resolution.

## [trang 727]

698 Chapter 19. Knowledge in Learning 
Zmhr - Four-helical up-and-down bundle lomd - EF-Hand 
(a) (b) 
Figure 19.10 (a) and (b) show positive and negative examples, respectively, of the 
"four-helical up-and-down bundle" concept in the domain of protein folding. Each 
example structure is coded into a logical expression of about 100 conjuncts such as 
TotalLength (D2mhr, 118) A NumberHelices (D2mhr, 6) A. . .. From these descriptions and 
from classifications such as 
 Fold(F0~~-HELICAL-UP-AND-DOWN-BUNDLE, D2mhr), 
the inductive logic programming system PROGOL (Muggleton, 1995) learned the following 
rule: 
Fold(Fou~-HELICAL-UP-AND-DOWN-BUNDLE, p) 
e 
Helix(p, hl) A Length(hl, HIGH) 
A Position(p, hl, n) 
A (1 
5 n < 3) 
A 
Adjacent(p, hl, hz) A Helix(p, 
ha) . 
This kind of rule could not be learned, or even represented, by an attribute-based mechanism 
such as we saw in previous chapters. The rule can be translated into English as 
The protein P has fold class "Four helical up and down bundle" if it contains a 
long helix hl at a secondary structure position between 1 and 3 and hl is next to 
a second helix. 
the general knowledge-based inductive learning problem. Second, it offers complete algo- 
rithms for inducing general, first-order theories from examples, which can therefore learn 
successfully in domains where attribute-based algorithms are hard to apply. An example is 
in learning how protein structures fold (Figure 19.10). The 
three-dmensional configuration 
of a protein molecule cannot be represented reasonably by a set of attributes, because the 
configuration inherently refers to relationships between objects, not to attributes of a single

## [trang 728]

Section 19.5. Inductive Logic Programming 699 
object. First-order logic is an appropriate language 
 for describing the relationships. Third, 
inductive logic programming produces hypotheses that are (relatively) easy for humans to 
read. For example, the English translation in Figure 19.10 can be scrutinized and criticized 
by working biologists. This means that inductive logic programming systems can participate 
in the scien1:ific cycle of experimentation, hypothesis generation, debate, and refutation. Such 
participatioin would not be possible for systems that generate "black-box" classifiers, such as 
neural networks. 
An example 
Recall from Equation (19.5) that the general knowledge-based induction problem is to "solve" 
the entailment constraint 
Background A Hypothesis A Descriptions 
 + 
(7lasszfications 
for the unknown Hypothesis, given the Background kaowledge and examples described by 
Descriptions and Classifications. To illustrate this, we will use the problem of learning 
family 
 relafionships from examples. The descriptions will consist of an extended family 
tree, described in terms of Mother, Father, and Married relations and Male and Female 
properties. As an example, we will use the family tree from Exercise 8.1 1, shown here in 
Figure 19.11. The corresponding descriptions are as follows: 
Father (Philip, Charles) Father (Philip, Anne) . . . 
Mother(Mum, Margaret) 
 Mother(Mum, Elizabeth) . . . 
Married(Diana, Charles) 
 Married(Elixabeth, Philip) . . . 
Male (Philip) Male( Charles) ... 
Fenaale (Beatrice) Female (Margaret:) . . . 
The sentences in Classifications depend on the target concept being learned. We might want 
to learn Grandparent, 
BrotherInLaw, or Ancestor, for example. For Grandparent, the 
complete set of Classifications contains 20 x 20 = 400 conjuncts of the form 
Grandparent(Mum, Charles) 
 Grandparent(Elizabeth, Beatrice) . . . 
7 
Grandparent(Mum, Harry) 
1 
Grandparent(Spencer, Peter) . . . 
We could of course learn from a subset of this complet~e set. 
Spencer W Kydd Elizabeth W Philip 
\ 
 &>.- 
Diana W Charles Anne W Mark Andrew W Sarah Edward 
A A 
 /\ 
William Harry Peter Zara Beatrice Eugenie 
Figure 19.11 A typical family tree.

## [trang 729]

700 Chapter 19. Knowledge in Learning 
The object of an inductive learning program is to come up with a set of sentences for 
the Hypothesis such that the entailment constraint is satisfied. Suppose, for the moment, that 
the agent has no background knowledge: Background is empty. Then one possible solution 
for Hypothesis is the following: 
Grandparent(x, y) [3 z 
 Mother(x, z) A Mother (z, y)] 
V [3 z 
 Mother(x, z) A 
Father(z, y)] 
V [3 z 
 Father(x, z) A 
Mother(z, y)] 
V [3 z 
 Father(x, z) A 
Father(x, y)] . 
Notice that an attribute-based learning algorithm, such as DECISION-TREE-LEARNING, will 
get nowhere in solving this problem. In order to express Grandparent as an attribute (i.e., a 
unary predicate), we would need to make pairs of people into objects: 
Grandparent((Mum, Charles)) . . . 
Then we get stuck in trying to represent the example descriptions. The only possible attributes 
are horrible things such as 
FzrstElementIsMotherOfElixabeth((Mum, Charles)) . 
The definition of Grandparent in terms of these attributes simply becomes a large disjunc- 
tion of specific cases that does not generalize to new examples at all. Attribute-based learning 
algorithms are incapable of learning relational predicates. Thus, one of the principal advan- 
tages of ILP algorithms is their applicability to a much wider range of problems, including 
relational problems. 
The reader will certainly have noticed that a little bit of background knowledge would 
help in the representation of the Grandparent definition. For example, if Background in- 
cluded the sentence 
Parent (x, y) 
H 
 [Mother(x, y) V 
 Father(x, y)] , 
then the definition of Grandparent would be reduced to 
Grandparent(x, y) 
* [3 z Parent (x, z) A Parent (z, y)] . 
This shows how background knowledge can dramatically reduce the size of hypotheses re- 
quired to explain the observations. 
It is also possible for ILP algorithms to create new predicates in order to facilitate the 
expression of explanatory hypotheses. Given the example data shown earlier, it is entirely 
reasonable for the ILP program to propose an additional predicate, which we would call 
"Parent," in order to simplify the definitions of the target predicates. Algorithms that can 
CoNsTRUCTIVE INDUCTION generate new predicates are called constructive induction algorithms. Clearly, constructive 
induction is a necessary part of the picture of cumulative learning sketched in the introduction. 
It has been one of the hardest problems in machine learning, but some ILP techniques provide 
effective mechanisms for achieving it. 
In the rest of this chapter, we will study the two principal approaches to ILP. The first 
uses a generalization of decision-tree methods, and the second uses techniques based on 
inverting a resolution proof.

## [trang 730]

Section 19.5. Inductive Logic Programming 70 1 
Top-down inductive learning methods 
The first approach to ILP works by starting with a very general rule and gradually specializing 
it so that it fits the data. This is essentially what happens in decision-tree learning, where a 
decision tree is gradually grown until it is consistent with 
the observations. To do ILP we 
use first-order literals instead of attributes, and the hypothesis is a set of clauses instead of a 
decision tree. This section describes FOIL (Quinlan, 1990), one of the first ILP programs. 
Suppose we are trying to learn a definition of the 
 Grandfzther(x, y) predicate, using 
the same fanily data as before. As with decision-tree learning, we can divide the examples 
into positive and negative examples. Positive examples are 
(George, Anne), (Philip, Peter), (Spencer, Harry) 
: . . 
and negative examples are 
(George, Elizabeth), (Harry, Zara) , (Charles, Philzp) , . . . 
Notice that each example is apair of objects, because 
  grandfather is a binary predicate. In 
all, there are 12 positive examples in the family tree and 388 negative examples (all the other 
pairs of people). 
FOIL constructs a set of clauses, each with 
Grandfather(x, y) as the head. The clauses 
must classify the 12 positive examples as instances of the 
 (:randfather(x, y) relationship, 
while ruling out the 388 negative examples. The clauses are Horn clauses, extended with 
negated literals using negation as failure, as in Prolog. 
The initial clause has an empty body: 
+ 
Grandfather(x, y) . 
This clause classifies every example as positive, so it needs to be specialized. We do this by 
adding literals one at a time to the left-hand side. Here are three potential additions: 
Father(%, y) + 
Grandfather(x, y) . 
Parent(x, z) 
+ 
Grandfather(x, y) . 
Father(x, z) =+ 
 Grandfather(x, y) . 
(Notice that we are assuming that a clause defining Parent is already part of the 
batckground 
knowledge.)l The first of these three clauses incorrectly classifies all of the 12 positive exam- 
ples as negative and can thus be ignored. The second and third agree with all of the positive 
examples, but the second is incorrect on a larger fraction of the negative examples--twice as 
many, because it allows mothers as well as fathers. Hence, we prefer the third clause. 
Now we need to specialize this clause further, to rule out the cases in which x is the 
father of some x, but z is not a parent of y. Adding the single literal 
Parent(z, y) gives 
Father(x, z) A 
 Parent(z, y) 
+ 
Grandfather(%, y) , 
which correctly classifies all the examples. FOIL will find 
 (and choose this literal, thereby 
solving the learning task. In general, FOIL will have to search through many unsuccessful 
clauses before finding a correct solution. 
This example is a very simple illustration of how FOIL operates. A sketch of the com- 
plete algorithm is shown in Figure 19.12. Essentially, ithe algorithm repeatedly constructs a 
clause, literal by literal, until it agrees with some subset of the positive examples and none of

## [trang 731]

702 Chapter 19. Knowledge in Learning 
function 
For~(examples, target) returns a set of Horn clauses 
inputs: examples, set of examples 
target, a literal for the goal predicate 
local variables: clauses, set of clauses, initially empty 
while examples contains positive examples do 
clause + 
NEW-CLAUSE(~~~~~~~~, target) 
remove examples covered by clause from examples 
add clause to clauses 
return clauses 
function 
NEW-CLAus~(examples, target) returns a Horn clause 
local variables: clause, a clause with target as head and an empty body 
1, a literal to be added to the clause 
extended-examples, a set of examples with values for new variables 
eztended-examples +- examples 
while extended-examples contains negative examples do 
1 + 
CHOOSE-LITERAL(NEW-LITERALS(~~~~~~), extended-examples) 
append 1 to the body of clause 
extended-examples + set of examples created by applying EXTEND-EXAMPLE 
to each example in extended-examples 
return clause 
function 
EXTEND-EXAMPLE(~~~~~~~, literal) returns 
if example satisfies literal 
then return the set of examples created by extending example with 
each possible constant value for each new variable in literal 
else return the empty set 
Figure 19.12 Sketch of the FOIL algorithm for learning sets of first-order Horn clauses 
from examples. NEW-LITERAL and CHOOSE-LITERAL are explained in the text. 
the negative examples. Then the positive examples covered by the clause are removed from 
the training set, and the process continues until no positive examples remain. The two main 
subroutines to be explained are NEW-LITERALS, which constructs all possible new literals to 
add to the clause, and CHOOSE-LITERAL, which selects a literal to add. 
NEW-LITERALS takes a clause and constructs all possible "useful" literals that could 
be added to the clause. Let us use as an example the clause 
There are three kinds of literals that can be added: 
1. Literals using predicates: the literal can be negated or unnegated, any existing predicate 
(including the goal predicate) can be used, and the arguments must all be variables. Any 
variable can be used for any argument of the predicate, with one restriction: each literal

## [trang 732]

Section 19.5. Inductive Logic Programming 703 
must include at least one variable from an earlier literal or from the head of the clause. 
Literals such as 
Mother(%, u), Married (z, z), -1Male (y), and 
 Grandfather(v, x) are 
allowed, whereas 
 Married(u, v) is not. Notice that the use of the predicate from the 
head of the clause allows FOIL to learn recursive definitions. 
2. Equality and inequality literals: these relate variables already appearing in the clause. 
For example, we might add z # x. These literals can also include user-specified con- 
stants. For learning arithmetic we might use 0 antd I, and for learning list functions we 
might use the empty list [I. 
3. Arithmetic comparisons: when dealing with functions of continuous variables, literals 
such as x > y and y < z can be added. As in decision-tree learning, a constant 
threshold value can be chosen to maximize the 
di~scriminatory power of the test. 
The resulting branching factor in this search space is very large (see Exercise 19.6), but FOIL 
can also use type information to reduce it. For example, if the domain included numbers as 
well as people, type restrictions would prevent NEW-LITERALS from generating literals such 
as 
Parent(x, n), where x is a person and n is a number. 
CHOOSE-LITERAL uses a heuristic somewhat similar to information gain (see page 660) 
to decide which literal to add. The exact details are not so important here, and a number of 
different variations have been tried. One interesting additional feature of FOIL is the use of 
Ockham's razor to eliminate some hypotheses. If a clause becomes longer (according to some 
metric) than the total length of the positive examples that the clause explains, that clause is 
not considered as a potential hypothesis. This technique provides a way to avoid overcom- 
plex clauses that fit noise in the data. For an explanation of the connection between noise and 
clause lengt.h, see page 715. 
FOIL and its relatives have been used to learn a wide variety of definitions. One of the 
most impressive demonstrations (Quinlan and Cameron-Jones, 1993) involved solving a long 
sequence of exercises on list-processing functions fronn Bratko's (1986) Prolog textbook. In 
each case, the program was able to learn a correct defiinition of the function from 
a1 small set 
of examples, using the previously learned functions as background knowledge. 
Inductive learning with inverse deduction 
The second major approach to ILP involves inverting the normal deductive proof process. 
INVERSE 
RESOLUTION Inverse resolution is based on the observation that 
if the example Classifications follow 
from Background A Hypothesis A Descriptions, then one must be able to prove this fact by 
resolution (lbecause resolution is complete). If we can "run the proof backward," then we can 
find a Hypothesis such that the proof goes through. Tihe key, then, is to find a way to invert 
the resolution process. 
We will show a backward proof process for inverse resolution that consists of individual 
backward steps. Recall that an ordinary resolution step takes 
two clauses C1 and C2 and 
resolves them to produce the resolvent C. An inverse resolution step takes a resolvent C 
and produces two clauses C1 and C2, such that C is the result of resolving C1 and C2. 
Alternatively, it may take a resolvent C and clause C1 and produce a clause C2 such that C 
is the result of resolving C1 and Cz.

## [trang 733]

704 Chapter 19. Knowledge in Learning 
The early steps in an inverse resolution process are shown in Figure 19.13, where we 
focus on the positive example Grandparent ( George, Anne). The process begins at the end 
of the proof (shown at the bottom of the figure). We take the resolvent C to be empty 
clause (i.e. a contradiction) and C2 to be 1 Grandparent ( George, Anne), which is the nega- 
tion of the goal example. The first inverse step takes C and C2 and generates the clause 
Grandparent(George, Anne) for C1. The next step takes this clause as C and the clause 
Parent(Elizabeth, Anne) as C2, and generates the clause 
1 Parent (Elizabeth, y) V Grandparent (George, y) 
as Cl. The final step treats this clause as the resolvent. With 
 Parent(George, Elizabeth) as 
C2, one possible clause C1 is the hypothesis 
Parent (x, z) 
A Parent (z, y) 
+ Grandparent (x, y) 
Now we have a resolution proof that the hypothesis, descriptions, and background knowledge 
entail the classification Grandparent (George, Anne). 
Clearly, inverse resolution involves a search. Each inverse resolution step is nonde- 
terministic, because for any C, there can be many or even an infinite number of clauses 
C1 and C2 that resolve to C. For example, instead of choosing 
 iParent(Elizabeth, y) V 
Grandparent (George, y) for C1 in the last step of Figure 19.13, the inverse resolution step 
might have chosen any of the following sentences: 
1 Parent (Elizabeth, Anne) V Grandparent (George, Anne) . 
lParent(z, Anne) V Grandparent (George, Anne) . 
1 Parent (z, y) V Grandparent (George, y) . 
(See Exercises 19.4 and 19.5.) Furthermore, the clauses that participate in each step can be 
chosen from the Background knowledge, from the example Descriptions, from the negated 
Figure 19.13 Early steps in an inverse resolution process. The shaded clauses are gen- 
erated by inverse resolution steps from the clause to the right and the clause below. The 
unshaded clauses are from the Descriptions and Classifications.

## [trang 734]

Section 19.5. Inductive Logic Programming 705 
Classifications, or from hypothesized clauses that have, already been generated in the inverse 
resolution tree. The large number of possibilities means a large branching factor (and there- 
fore an inefficient search) without additional controls. 12 number of approaches to taming the 
search have been tried in implemented ILP systems: 
I. Redundant choices can be eliminated-for example, by generating only the most spe- 
cific hypotheses possible and by requiring that all the hypothesized clauses be consistent 
with each other, and with the observations. This last criterion would rule out Ithe clause 
1 Parent (x, y) V Grandparent ( George, y), listed befolre. 
2. The proof strategy can be restricted. For example, we saw in Chapter 9 that linear 
resolution is a complete, restricted strategy that alllows proof trees to have only a linear 
branching structure (as in Figure 19.13). 
3. The representation language can be restricted, for example by eliminating function sym- 
bols or by allowing only Horn clauses. For instance, PROGOL operates vvith Horn 
INVERSE ENTAILMENT clauses using inverse entailment. The idea is to (change the entailment constraint 
Background A Hypothesis A Descriptions 
+ 
(?lassifications 
to the logically equivalent form 
Background A Descriptions A 1 
 classification,^ 
 + 
~Hypothesis. 
From this, one can use a process similar to the normal Prolog Horn-clause deduction, 
with negation-as-failure to derive Hypothesis. B~ecause it is restricted to Horn clauses, 
this is an incomplete method, but it can be more (efficient than full resolution. It is also 
possible to apply complete inference with inverse: entailment Inoue (2001). 
4. Inference can be done with model checking rather than theorem proving. The PROGOL 
system (Muggleton, 1995) uses a form of model checking to limit the search. That 
is, like answer set programming, it generates possible values for logical variables, and 
checks. for consistency. 
5. Inference can be done with ground propositional clauses rather than in first-order logic. 
The LINUS system (LavraC and Dieroski, 1994) works by translating first-order theories 
into 
p~ropositional logic, solving them with a propositional learning system, and then 
translating back. Working with propositional formulas can be more efficient on some 
problems, as we saw with SATPLAN in Chapter 11. 
Making discoveries with inductive logic 
prograimming 
An inverse resolution procedure that inverts a complete resolution strategy is, in principle, a 
complete algorithm for learning first-order theories. That is, if some unknown Hypothesis 
generates a set of examples, then an inverse resolution procedure can generate Hypothesis 
from the examples. This observation suggests an inte:resting possibility: Suppose that the 
available examples include a variety of trajectories of falling bodies. Would an inverse reso- 
lution program be theoretically capable of inferring the law of gravity? The answer is clearly 
yes, because the law of gravity allows one to explain the examples, given suitable background 
mathematics. Similarly, one can imagine that electromagnetism, quantum mechanics, and the

## [trang 735]

706 Chapter 19. Knowledge in Learning 
theory of relativity are also within the scope of ILP programs. Of course, they are also within 
the scope of a monkey with a typewriter; we still need better heuristics and new ways to 
structure the search space. 
One thing that inverse resolution systems will do for you is invent new predicates. This 
ability is often seen as somewhat magical, because computers are often thought of as "merely 
working with what they are given." In fact, new predicates fall directly out of the inverse 
resolution step. The simplest case arises in hypothesizing two new clauses C1 and C2, given 
a clause C. The resolution of C1 and C2 eliminates a literal that the two clauses share; hence, 
it is quite possible that the eliminated literal contained a predicate that does not appear in C. 
Thus, when working backward, one possibility is to generate a new predicate from which to 
reconstruct the missing literal. 
Figure 19.14 shows an example in which the new predicate P is generated in the process 
of learning a definition for Ancestor. Once generated, P can be used in later inverse resolu- 
tion steps. For example, a later step might hypothesize that 
Mother(x, y) =+ P(x, y). Thus, 
the new predicate P has its meaning constrained by the generation of hypotheses that involve 
it. Another example might lead to the constraint 
 Father(x, y) 
 + P(x, y). In other words, 
the predicate P is what we usually think of as the Parent relationship. As we mentioned 
earlier, the invention of new predicates can significantly reduce the size of the definition of 
the goal predicate. Hence, by including the ability to invent new predicates, inverse resolution 
systems can often solve learning problems that are infeasible with other techniques. 
/ Figure 19.14 An inverse resolution step that generates a new predicate P 
Some of the deepest revolutions in science come from the invention of new predicates 
and functions-for example, Galileo's invention of acceleration or Joule's invention of ther- 
mal energy. Once these terms are available, the discovery of new laws becomes (relatively) 
easy. The difficult part lies in realizing that some new entity, with a specific relationship 
to existing entities, will allow an entire body of observations to be explained with a much 
simpler and more elegant theory than previously existed. 
As yet, ILP systems have not made discoveries on the level of Galileo or Joule, but their 
discoveries have been deemed publishable in the scientific literature. For example, in the 
Journal of Molecular Biology, Turcotte et al. (2001) describe the automated discovery of rules 
for protein folding by the ILP program PROGOL. Many of the rules discovered by PROGOL 
could have been derived from known principles, but most had not been previously published 
as part of a standard biological database. (See Figure 19.10 for an example.). In related 
work, Srinivasan et al. (1994) dealt with the problem of discovering molecular-structure- 
based rules for the mutagenicity of nitroaromatic compounds. These compounds are found in

## [trang 736]

Section 19.6. Summary 707 
automobile exhaust fumes. For 80% of the compounds in a standard database, it is possible 
to identify four important features, and linear regression on these features outperforms ILP. 
For the remaining 20%, the features alone are not predictive, and ILP identifies relationships 
which allow it to outperform linear regression, neural nets, and decision trees. King et al. 
(1992) showed how to predict the therapeutic efficacy of various drugs from their ~nolecular 
structures. 
 ]For all these examples it appears that both the ability to represent rela.tions and 
to use background knowledge contribute to ILP's high 
perfa~rmance. The fact that the rules 
found by ILP can be interpreted by humans contributes to the: acceptance of these techniques 
in biology journals rather than just computer science journals. 
ILP has made contributions to other sciences besides biology. One of the 
most impor- 
tant is natural language processing, where ILP has been used to extract complex relational 
information from text. These results are summarized in Chapter 23. 
This chapter has investigated various ways in which prior knowledge can help an agent to 
learn from new experiences. Because much prior knowledge is expressed in terms of rela- 
tional models rather than attribute-based models, we have also covered systems that allow 
learning of relational models. The important points are: 
0 The use of prior knowledge in learning leads to a picture of cumulative learning, in 
which learning agents improve their learning ability as they acquire more knowledge. 
o Prior knowledge helps learning by eliminating otlherwise consistent hypotheses and by 
"filling in" the explanation of examples, thereby allowin~g for shorter hypotheses. These 
contributions often result in faster learning from fewer examples. 
o Understanding the different logical roles played by prior knowledge, as expiressed by 
entailment constraints, helps to define a variety of leaning techniques. 
e Explanation-based learning (EBL) extracts general rules from single examples by ex- 
plaining the examples and generalizing the 
explanlation. It provides a deductive method 
turning first-principles knowledge into useful, efficient, special-purpose expertise. 
0 Relevance-based learning (RBL) uses prior knowledge in the form of determinations 
to identify the relevant attributes, thereby generating a reduced hypothesis space and 
speeding up learning. RBL also allows deductive generalizations from single examples. 
e Knowledge-based inductive learning (KBIL) finds inductive hypotheses that explain 
sets of observations with the help of background knowledge. 
o Inductive logic programming (ILP) techniques perform KBIL on knowledge that is 
expressed in first-order logic. ILP methods can learn relational knowledge that is not 
expressible in attribute-based systems. 
o ILP can be done with a top-down approach of refi~ning a very general rule or through a 
bottom-up approach of inverting the deductive process. 
o ILP methods naturally generate new predicates with which concise new theories can be 
expressed and show promise as general-purpose scientific theory formation systems.

## [trang 737]

708 Chapter 19. Knowledge in Learning 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
Although the use of prior knowledge in learning would seem to be a natural topic for philoso- 
phers of science, little formal work was done until quite recently. Fact, Fiction, and Forecast, 
by the philosopher Nelson Goodman (1954), refuted the earlier supposition that induction 
was simply a matter of seeing enough examples of some universally quantified proposition 
and then adopting it as a hypothesis. Consider, for example, the hypothesis "All emeralds are 
GRUE grue," where grue means "green if observed before time t, but blue if observed thereafter." 
At any time up to t, we might have observed millions of instances confirming the rule that 
emeralds are grue, and no disconfirming instances, and yet we are unwilling to adopt the rule. 
This can be explained only by appeal to the role of relevant prior knowledge in the induction 
process. Goodman proposes a variety of different kinds of prior knowledge that might be use- 
ful, including a version of determinations called overhypotheses. Unfortunately, Goodman's 
ideas were never pursued in machine learning. 
EBL had its roots in the techniques used by the STRIPS planner (Fikes et al., 1972). 
When a plan was constructed, a generalized version of it was saved in a plan library and 
used in later planning as a macro-operator. Similar ideas appeared in Anderson's ACT* 
architecture, under the heading of knowledge compilation (Anderson, 1983), and in the 
SOAR architecture, as chunking (Laird et al., 1986). Schema acquisition (DeJong, 1981), 
analytical generalization (Mitchell, 1982), and constraint-based generalization (Minton, 
1984) were immediate precursors of the rapid growth of interest in EBL stimulated by the 
papers of Mitchell et al. (1986) and DeJong and Mooney (1986). Hirsh (1987) introduced 
the EBL algorithm described in the text, showing how it could be incorporated directly into a 
logic programming system. Van Harmelen and Bundy (1988) explain EBL as a variant of the 
partial evaluation method used in program analysis systems (Jones et al., 1993). 
More recently, rigorous analysis has led to a better understanding of the potential costs 
and benefits of EBL in terms of problem-solving speed. Minton (1988) showed that, with- 
out extensive extra work, EBL could easily slow down a program significantly. Tambe et 
al. (1990) found a similar problem with chunking and proposed a reduction in the expressive 
power of the rule language in order to minimize the cost of matching rules against working 
memory. This work has strong parallels with recent results on the complexity of inference 
in restricted versions of first-order logic. (See Chapter 9.) Formal probabilistic analysis of 
the expected payoff of EBL can be found in Greiner (1989) and Subramanian and Feldman 
(1990). An excellent survey appears in Dietterich (1990). 
Instead of using examples as foci for generalization, one can use them directly to solve 
ANALOGICAL 
REASONING new problems, in a process known as analogical reasoning. This form of reasoning ranges 
from a form of plausible reasoning based on degree of similarity (Gentner, 1983), through 
a form of deductive inference based on determinations but requiring the participation of the 
example (Davies and Russell, 1987), to a form of "lazy" EBL that tailors the direction of 
generalization of the old example to fit the needs of the new problem. This latter form of 
analogical reasoning is found most commonly in case-based reasoning (Kolodner, 1993) 
and derivational analogy (Veloso and Carbonell, 1993).

## [trang 738]

Section 19.6. Summary 709 
Releva~nce information in the form of functional dependencies was first developed in 
the database community, where it is used to structure large sets of attributes into manage- 
able subsets. Functional dependencies were used for ailalogical reasoning by Carbonell and 
Collins (1973) and were given a more logical flavor by Bobrow and Raphael (1974). De- 
pendencies were independently rediscovered and given a full logical analysis by Davies and 
Russell (Dzvies, 1985; Davies and Russell, 1987). Th~ey were used for declarative bias by 
Russell and Grosof (1987). The equivalence of 
 determinations to a restricted-vocabulary hy- 
pothesis space was proved in Russell (1988). Learning algorithms for determinations and 
the improved performance obtained by RBDTL were first shown in the FOCUS algorithm 
in Almuallim and Dietterich (1991). Tadepalli (1993) describes an ingenious algorithm for 
learning with determinations that shows large improvennents in learning speed. 
The idea that inductive learning can be performed by inverse deduction can be traced 
to W. S. Jevons (1874), who wrote, "The study both of Forrnal Logic and of the Theory of 
Probabilities has led me to adopt the opinion that there is no such thing as a distinct method 
of induction as contrasted with deduction, but that induction is simply an inverse employ- 
ment of deduction." Computational investigations began with the remarkable Ph.D. thesis 
by Gordon Plotkin (1971) at Edinburgh. Although Plotkin developed many of the theorems 
and methods that are in current use in ILP, he was discouraged by some undecidability re- 
sults for certain subproblems in induction. MIS (Shapiro, 1981) reintroduced the problem of 
learning logic programs, but was seen mainly as a contribution to the theory of automated 
debugging. Work on rule induction, such as the ID3 (Quinlan, 1986) and CN2 (Clark and 
Niblett, 1989) systems, led to FOIL (Quinlan, 1990), which for the first time allowed practical 
induction of relational rules. The field of relational learning was reinvigorated by Muggle- 
ton and Buntine (1988), whose CIGOL program incorporated a slightly incomplete version 
of inverse resolution and was capable of generating new 
 predicates.5 Wirth and O'Rorke 
(1991) also cover predicate invention. The next major system was GOLEM (Muggleton and 
Feng, 1990), which uses a covering algorithm based on Plotkin's concept of relative least 
general generalization. Where FOIL was top-down, CIGOL and GOLEM worked bottom-up. 
ITOU (Rouveirol and Puget, 1989) and CLINT (De Raedt, 1992) were other systems of that 
era. More recently, PROGOL (Muggleton, 1995) has taken a hybrid (top-down andl bottom- 
up) approach to inverse entailment and has been applied to a number of practical problems, 
particularly in biology and natural language processing. Muggleton (2000) describes an ex- 
tension of PROGOL to handle uncertainty in the form of stochastic logic programs. 
A formal analysis of ILP methods appears in Mulggleton (1991), a large collection of 
papers in Muggleton (1992), and a collection of techniques and applications in the book 
by Lavrai: and Dieroski (1994). Page and Srinivasan (2002) give a more recent overview of 
the field's history and challenges for the future. Early complexity results by Haussler (1989) 
suggested 
that learning first-order sentences was hopelessly complex. However, with better 
understanding of the importance of various kinds of syntactic restrictions on clauses, positive 
results have been obtained even for clauses with recursion (Dzeroski et al., 1992). Learnabil- 
ity results for ILP are surveyed by Kietz and Dzeroski (1994) and Cohen and Page (1995). 
The inverse resolution method also appears in (Russell, 1986), with a simple algorithm given in a footnote.

## [trang 739]

710 Chapter 19. Knowledge in Learning 
Although ILP now seems to be the dominant approach to constructive induction, it has 
DISCOVERY 
SYSTEMS not been the only approach taken. So-called discovery systems aim to model the process 
of scientific discovery of new concepts, usually by a direct search in the space of concept 
definitions. Doug Lenat's Automated Mathematician, or AM, (Davis and Lenat, 1982) used 
discovery heuristics expressed as expert system rules to guide its search for concepts and 
conjectures in elementary number theory. Unlike most systems designed for mathematical 
reasoning, AM lacked a concept of proof and could only make conjectures. It rediscovered 
Goldbach's conjecture and the Unique Prime Factorization theorem. AM'S architecture was 
generalized in the EURISKO system (Lenat, 1983) by adding a mechanism capable of rewrit- 
ing the system's own discovery heuristics. EURISKO was applied in a number of areas other 
than mathematical discovery, although with less success than AM. The methodology of AM 
and EURISKO has been controversial (Ritchie and Hanna, 1984; Lenat and Brown, 1984). 
Another class of discovery systems aims to operate with real scientific data to find new 
laws. The systems DALTON, GLAUBER, and STAHL (Langley et al., 1987) are rule-based 
systems that look for quantitative relationships in experimental data from physical systems; 
in each case, the system has been able to recapitulate a well-known discovery from the his- 
tory of science. Discovery systems based on probabilistic techniques-especially clustering 
algorithms that discover new categories-are discussed in Chapter 20. 
19.1 Show, by translating into conjunctive normal form and applying resolution, that the 
conclusion drawn on page 694 concerning Brazilians is sound. 
19.2 For each of the following determinations, write down the logical representation and 
explain why the determination is true (if it is): 
a. Zip code determines the state (U.S.). 
b. Design and denomination determine the mass of a coin. 
c. For a given program, input determines output. 
d. Climate, food intake, exercise, and metabolism determine weight gain and loss. 
e. Baldness is determined by the baldness (or lack thereof) of one's maternal grandfather. 
19.3 Would a probabilistic version of determinations be useful? Suggest a definition. 
19.4 Fill in the missing values for the clauses C1 or Cz (or both) in the following sets of 
clauses, given that C is the resolvent of Cl and Cz: 
a. C = True 
 + P(A, B), C1 = P(x,y) 
+ Q(x, y), Cz =??. 
b. C = True =+ P(A, B), C1 =??, Cz =??. 
c. C = P(x, y) =+ P(x, f (y)), C1 =??, C2 =??. 
If there is more than one possible solution, provide one example of each different kind.

## [trang 740]

Section 19.6. Summary 711 
\ggiijiEp 19.5 Suppose one writes a logic program that carries out a resolution inference step. That is, let 
 Resolve(cl, c2, c) succeed if c is the result of resolving cl and cz. Normally, Resolve 
would be used as part of a theorem prover by calling it with cl and c2 instantiated to par- 
ticular clauses, thereby generating the resolvent c. Now suppose instead that we call it with 
c instantiated and cl and cz uninstantiated. Will this succeed in generating the appropriate 
results of an inverse resolution step? Would you need any special modifications to the logic 
programming system for this to work? 
19.6 Suppose that FOIL is considering adding a literal to a clause using a binary predicate 
P and that previous literals (including the head of the  clause)^ contain five different variables. 
a. How many functionally different literals can be generated? Two literals are functionally 
identical if they differ only in the names of the new variablles that they contain. 
b. Can you find a general formula for the number of different literals with a predicate of 
arity r. when there are n variables previously used? 
c. Why does FOIL not allow literals that contain no previously used variables? 
19.7 Using the data from the family tree in Figure 19.11, or a subset thereof, apply the FOIL 
algorithm to learn a definition for the Ancestor predicate.
