---
source: AIMA 2nd edition PDF
pdf_pages: 976-996
book_pages: 947-967
section: Chapter 26. Philosophical Foundations (book p.947)
---

# Chapter 26. Philosophical Foundations (book p.947)

> Trích xuất thô từ PDF gốc, trang PDF 976–996 (trang sách 947–967). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 976]

PHILOSOPHICAL 
In which we consider what it means to think and whether artifacts could and 
should ever do so. 
As we mentioned in Chapter 1, philosophers have been around for much longer than 
computers and have been trying to resolve some questions that relate to AT: How do minds 
work? Is it possible for machines to act intelligently in the waly that people do, and if they did, 
would they have minds? What are the ethical implications of intelligent machines? For the 
first 25 chapters of this book, we have considered questions from A1 itself; now we consider 
the philosopher's agenda for one chapter. 
First, some terminology: the assertion that machines could possibly act intelligently (or, 
WEAK AI perhaps better, act as if they were intelligent) is called the weak A1 hypothesis by philoso- 
phers, and the assertion that machines that do so are actually thinking (as opposed to simu- 
STRONG AI lating thinking) is called the strong A1 hypothesis. 
Most A1 researchers take the weak A1 hypothesis for granted, and don't care about the 
strong A1 hypothesis-as long as their program works, they don't care whether you call it a 
simulation of intelligence or real intelligence. All A1 researchers should be concerned with 
the ethical implications of their work. 
26.1 WEAK AI: CAN MACHINES ACT INTELLIGENTLY? 
Some philosophers have tried to prove that A1 is impossible; that machines cannot possibly 
act intelligently. Some have used their arguments to call for a stop to A1 research: 
Artificial intelligence pursued within the cult of cornputationalism stands not even a 
ghost of a chance of producing durable results . . . it is time to divert the efforts of A1 
researchers-and 
the considerable monies made available for their support-into avenues 
other than the computational approach. (Sayre, 1993) 
Clearly, whether A1 is impossible depends on how it is defined. In essence, A1 is the quest 
for the best agent program on a given architecture. With this formulation, A1 is by definition 
possible: for any digital architecture consisting of k bits of storage there are exactly 
2hgent

## [trang 977]

948 Chapter 26. Philosophical Foundations 
programs, and all we have to do to find the best one is enumerate and test them all. This 
might not be feasible for large k, but philosophers deal with the theoretical, not the practical. 
Our definition of A1 works well for the engineering problem of finding a good agent, 
given an architecture. Therefore, we're tempted to end this section right now, answering the 
title question in the affirmative. But philosophers are interested in the problem of compar- 
ing two architectures-human and machine. Furthermore, they have traditionally posed the 
INES question as, "Can machines think?" Unfortunately, this question is ill-defined. To see why, 
consider the following questions: 
Can machines fly? 
Can machines swim? 
Most people agree that the answer to the first question is yes, airplanes can fly, but the answer 
to the second is no; boats and submarines do move through the water, but we do not call 
that swimming. However, neither the questions nor the answers have any impact at all on 
the working lives of aeronautic and naval engineers or on the users of their products. The 
answers have very little to do with the design or capabilities of airplanes and submarines, and 
much more to do with the way we have chosen to use words. The word "swim" in English 
has come to mean "to move along in the water by movement of body parts," whereas the 
word "fly" has no such limitation on the means of locomotion.' The practical possibility of 
"thinking machines" has been with us for only 50 years or so, not long enough for speakers 
of English to settle on a meaning for the word "think." 
Alan Turing, in his famous paper "Computing Machinery and Intelligence" (Turing, 
1950), suggested that instead of asking whether machines can think, we should ask whether 
machines can pass a behavioral intelligence test, which has come to be called the Turing 
Test. The test is for a program to have a conversation (via online typed messages) with an 
interrogator for 5 minutes. The interrogator then has to guess if the conversation is with a 
program or a person; the program passes the test if it fools the interrogator 30% of the time. 
Turing conjectured that, by the year 2000, a computer with a storage of 10' units could be 
programmed well enough to pass the test, but he was wrong. Some people have been fooled 
for 5 minutes; for example, the ELIZA program and the Internet chatbot called MGONZ have 
fooled humans who didn't realize they might be talking to a program, and the program ALICE 
fooled one judge in the 2001 Loebner Prize competition. But no program has come close to 
the 30% criterion against trained judges, and the field of A1 as a whole has paid little attention 
to Turing tests. 
Turing also examined a wide variety of possible objections to the possibility of intelli- 
gent machines, including virtually all of those that have been raised in the half century since 
his paper appeared. We will look at some of them. 
The argument from disability 
The "argument from disability" makes the claim that "a machine can never do X." As exam- 
ples of X, Turing lists the following: 
In Russian, the equivalent of "swim" does apply to ships.

## [trang 978]

Section 26.1. Weak AI: Can Machines Act Intelligently? 949 
Be kind, resourceful, beautiful, friendly, have initiative, have a sense of humor, tell right 
from wrong, make mistakes, fall in love, enjoy strawberries and cream, make someone 
fall in love with it, learn from experience, use words properly, be the subject of its own 
thought, have as much diversity of behavior as man, do something really new. 
Turing had to use his intuition to guess what would be possible in the future, but we have the 
luxury of looking back at what computers have already done. It is undeniable that computers 
now do many things that previously were the domain of humans alone. Programs play chess, 
checkers and other games, inspect parts on assembly lines, check the spelling of word pro- 
cessing documents, steer cars and helicopters, diagnose diseases, and do hundreds of other 
tasks as well as or better than humans. Computers have made small but significant discover- 
ies in astronomy, mathematics, chemistry, mineralogy, biology, computer science, and other 
fields. Each of these required performance at the level of a human expert. 
Given what we now know about computers, it is not surprising that they do well at 
combinatorial problems such as playing chess. But algorithms also perform at human levels 
on tasks that seemingly involve human judgment, or as Turing put it, "learning from experi- 
ence" and the ability to "tell right from wrong." As far back as 1955, Paul Meehl (see also 
Grove and Meehl, 1996) studied the decision-making processes of trained experts at subjec- 
tive tasks such as predicting the success of a student in a training program, or the recidivism 
of a criminal. In 19 out of the 20 studies he looked at, Meehl found that simple statistical 
learning algorithms (such as linear regression or naive Bayes) predict better than the experts. 
The Educational Testing Service has used an automated program to grade millions of essay 
questions on the GMAT exam since 1999. The program agrees with human graders 97% of 
the time, about the same level that two human graders agree (Burstein et al., 2001). 
It is clear that computers can do many things as well as or better than humans, including 
things that people believe require great human insight and understanding. This does not mean, 
of course, that computers use insight and understanding in performing these tasks-those are 
not part of behavior, and we address such questions elsewhere-but the point is that one's 
first guess about the mental processes required to produce a given behavior is often wrong. It 
is also true, of course, that there are many tasks at whlch computers do not yet excel (to put 
it mildly), including Turing's task of carrying on an open-ended conversation. 
The mathematical objection 
It is well known, through the work of Turing (1936) and Godel (1931), that certain math- 
ematical questions are in principle unanswerable by particular formal systems. Gijdel's in- 
completeness theorem (see Section 9.5) is the most famous example of this. Briefly, for any 
formal axiomatic system F powerful enough to do arithmetic, it is possible to construct a 
so-called "Godel sentence" G(F) with the following properties: 
G(F) is a sentence of F, but cannot be proved within F. 
If F is consistent, then G(F) is true. 
Philosophers such as J. R. Lucas (1961) have claimed that this theorem shows that machines 
are mentally inferior to humans, because machines are formal systems that are limited by the 
incompleteness theorem-they cannot establish the truth of their own Godel sentence-while

## [trang 979]

950 Chapter 26. Philosophical Foundations 
humans have no such limitation. This claim has caused decades of controversy, spawning a 
vast literature including two books by the mathematician Sir Roger Penrose (1989, 1994) 
that repeat the claim with some fresh twists (such as the hypothesis that humans are different 
because their brains operate by quantum gravity). We will examine only three of the problems 
with the claim. 
First, Godel
7
s incompleteness theorem applies only to formal systems that are powerful 
enough to do arithmetic. This includes Turing machines, and Lucas's claim is in part based 
on the assertion that computers are Turing machines. This is a good approximation, but is not 
quite true. Turing machines are infinite, whereas computers are finite, and any computer can 
therefore be described as a (very large) system in propositional logic, which is not subject to 
Godel's incompleteness theorem. 
Second, an agent should not be too ashamed that it cannot establish the truth of some 
sentence while other agents can. Consider the sentence 
J. R. Lucas cannot consistently assert that this sentence is true. 
If Lucas asserted this sentence then he would be contradicting himself, so therefore Lucas 
cannot consistently assert it, and hence it must be true. (The sentence cannot be false, because 
if it were then Lucas could not consistently assert it, so it would be true.) We have thus 
demonstrated that there is a sentence that Lucas cannot consistently assert while other people 
(and machines) can. But that does not make us think less of Lucas. To take another example, 
no human could compute the sum of 10 billion 10 digit numbers in his or her lifetime, but a 
computer could do it in seconds. Still, we do not see this as a fundamental limitation in the 
human's ability to think. Humans were behaving intelligently for thousands of years before 
they invented mathematics, so it is unlikely that mathematical reasoning plays more than a 
peripheral role in what it means to be intelligent. 
Third, and most importantly, even if we grant that computers have limitations on what 
they can prove, there is no evidence that humans are immune from those limitations. It is all 
too easy to show rigorously that a formal system cannot do X, and then claim that humans can 
do X using their own informal method, without giving any evidence for this claim. Indeed, 
it is impossible to prove that humans are not subject to Godel7s incompleteness theorem, 
because any rigorous proof would itself contain a formalization of the claimed unformalizable 
human talent, and hence refute itself. So we are left with an appeal to intuition that humans 
can somehow perform superhuman feats of mathematical insight. This appeal is expressed 
with arguments such as "we must assume our own consistency, if thought is to be possible at 
all" (Lucas, 1976). But if anything, humans are known to be inconsistent. This is certainly 
true for everyday reasoning, but it is also true for careful mathematical thought. A famous 
example is the four-color map problem. Alfred Kempe published a proof in 1879 that was 
widely accepted and contributed to his election as a Fellow of the Royal Society. In 1890, 
however, Percy Heawood pointed out a flaw and the theorem remained unproved until 1977. 
The argument from informality 
One of the most influential and persistent criticisms of A1 as an enterprise was raised by Tur- 
ing as the "argument from informality of behavior." Essentially, this is the claim that human

## [trang 980]

Section 26.1. Weak AI: Can Machines Act Intelligently? 95 1 
behavior is far too complex to be captured by any simple set of rules and that because com- 
puters can do no more than follow a set of rules, they cannot generate behavior as intelligent 
as that of humans. The inability to capture everything in a set of logical rules is called the 
qualification problem in AI. (See Chapter 10.) 
The principal proponent of this view has been the philosopher Hubert Dreyfus, who 
has produced a series of influential critiques of artificial intelligence: What Computers Can't 
Do (19721, What Computers Still Can't Do (19921, and, with his brother Stuart, Mind Over 
Machine (1 986). 
The position they criticize came to be called "Good (Old-Fashioned AI," or GOFAI, a 
term coined by Haugeland (1985). GOFAI is supposed to claim that all intelligent behavior 
can be captured by a system that reasons logically from a set of facts and rules describing the 
domain. It therefore corresponds to the simplest logical agent described in Chapter 7. Dreyfus 
is correct in saying that logical agents are vulnerable to the qualification problem. As we saw 
in Chapter 13, probabilistic reasoning systems are more appropriate for open-ended domains. 
The Dreyfus critique therefore is not addressed against computers per se, but rather against 
one particular way of programming them. It is reasonable to suppose, however, that a book 
called What First-Order Logical Rule-Based Systems Without Learning Can't Do might have 
had less impact. 
Under Dreyfus's view, human expertise does include knowledge of some rules, but only 
as a "holistic context" or "background" within which humans operate. He gives the example 
of appropriate social behavior in giving and receiving gifts: "Normally one simply responds 
in the appropriate circumstances by giving an 
approprialte gift." One apparently has "a direct 
sense of how things are done and what to expect." The same claim is made in the context of 
chess playing: "A mere chess master might need to figure out what to do, but a grandmaster 
just sees the board as demanding a certain move . . .the right response just pops into his or her 
head." It is certainly true that much of the thought processes of a present-giver or grandmaster 
is done at a level that is not open to introspection by the conscious mind. But that does not 
mean that the thought processes do not exist. The important question that Dreyfus does not 
answer is how the right move gets into the grandmaster's head. One is reminded of Daniel 
Dennett's (1 984) comment, 
It is rather as if philosophers were to proclaim themselves expert explainers of the meth- 
ods of stage magicians, and then, when we ask how 
 the magician does the sawing-the- 
lady-in-half trick. they explain that it is really quite obvious: the magician doesn't really 
saw her in half; he simply makes it appear that he does. "But how does he do that?' we 
ask. "Not our department," say the philosophers. 
Dreyfus and Dreyfus (1986) propose a five-stage process of acquiring expertise, beginning 
with rule-based processing (of the sort proposed in GOFAI) and ending with the ability to 
select correct responses instantaneously. In making this proposal, Dreyfus and Dreyfus in 
effect move from being A1 critics to A1 theorists-they propose a neural network architecture 
organized into a vast "case library," but point out severall problems. Fortunately, all of their 
problems have been addressed, some with partial success and some with total success. Their 
problems include:

## [trang 981]

952 Chapter 26. Philosophical Foundations 
1. Good generalization from examples cannot be achieved without background knowl- 
edge. They claim no one has any idea how to incorporate background knowledge into 
the neural network learning process. In fact, we saw in Chapter 19 that there are tech- 
niques for using prior knowledge in learning algorithms. Those techniques, however, 
rely on the availability of knowledge in explicit form, something that Dreyfus and Drey- 
fus strenuously deny. In our view, this is a good reason for a serious redesign of cur- 
rent models of neural processing so that they can take advantage of previously learned 
knowledge in the way that other learning algorithms do. 
2. Neural network learning is a form of supervised learning (see Chapter 18), requiring 
the prior identification of relevant inputs and correct outputs. Therefore, they claim, 
it cannot operate autonomously without the help of a human trainer. In fact, learning 
without a teacher can be accomplished by unsupervised learning (Chapter 20) and 
reinforcement learning (Chapter 21). 
3. Learning algorithms do not perform well with many features, and if we pick a subset 
of features, "there is no known way of adding new features should the current set prove 
inadequate to account for the learned facts." In fact, new methods such as support vector 
machines handle large feature sets very well. As we saw in Chapter 19, there are also 
principled ways to generate new features, although much more work is needed. 
4. The brain is able to direct its sensors to seek relevant information and to process it to 
extract aspects relevant to the current situation. But, they claim, "Currently, no details 
of this mechanism are understood or even hypothesized in a way that could guide A1 
research." In fact, the field of active vision, underpinned by the theory of information 
value (Chapter 16), is concerned with exactly the problem of directing sensors, and 
already some robots have incorporated the theoretical results obtained. 
In sum, many of the issues Dreyfus has focused on-background commonsense knowledge, 
the qualification problem, uncertainty, learning, compiled forms of decision making, the im- 
portance of considering situated agents rather than disembodied inference engines-have by 
now been incorporated into standard intelligent agent design. In our view, this is evidence of 
AI's progress, not of its impossibility. 
26.2 STRONG AI: CAN MACHINES REALLY THINK? 
Many philosophers have claimed that a machine that passes the Turing Test would still not 
be actually thinking, but would be only a simulation of thinking. Again, the objection was 
foreseen by Turing. He cites a speech by Professor Geoffrey Jefferson (1949): 
Not until a machine could write a sonnet or compose a concerto because of thoughts and 
emotions felt, and not by the chance fall of symbols, could we agree that machine equals 
brain-that is, not only write it but know that it had written it. 
Turing calls this the argument from consciousness-the machine has to be aware of its own 
mental states and actions. While consciousness is an important subject, Jefferson's key point

## [trang 982]

Section 26.2. Strong AI: Can Machines Really Think? 953 
actually relates to phenomenology, or the study of direct experience-the machine has to 
actually feel emotions. Others focus on intentionality-that is, the question of whether the 
machine's purported beliefs, desires, and other representations are actually "about" some- 
thing in the real world. 
Turing's response to the objection is interesting. He could have presented reasons that 
machines can in fact be conscious (or have 
phenomenallogy, or have intentions). Instead, he 
maintains that the question is just as ill-defined as asking, "Can machines think?" Besides, 
why should we insist on a higher standard for machines than we do for humans? After all, 
in ordinary life we never have any direct evidence about the internal mental states of other 
humans. Nevertheless, Turing says, "Instead of arguing continually over this point, it is usual 
POLITECONVENTION to have the polite convention that everyone thinks." 
Turing argues that Jefferson would be willing to extend the polite convention to ma- 
chines if only he had experience with ones that act intelligently. He cites the following dialog, 
which has become such a part of AI's oral tradition that we simply have to include it: 
HUMAN: In the first line of your sonnet which reads "shall I compare thee to a summer's 
day," would not a "spring day" do as well or better? 
MACHINE: 
 It wouldn't Scan. 
HUMAN: How about "a winter's day." That would scan all right. 
MACHINE: Yes, but nobody wants to be compared to a winter's day. 
HUMAN: Would you say Mr. Pickwick reminded you of Christmas? 
MACHINE: In a way. 
HUMAN: Yet Christmas is a winter's day, and I do not think Mr. Pickwick would mind 
the comparison. 
MACHINE: I don't think you're serious. By a winter's day one means a typical winter's 
day, rather than a special one like Christmas. 
Turing concedes that the question of consciousness is a difficult one, but denies that it has 
much relevance to the practice of AI: "I do not wish to give the impression that I think there 
is no mystery about consciousness . . . But I do not think these mysteries necessarily need 
to be solved before we can answer the question with which we axe concerned in this paper." 
We agree with Turing-we are interested in creating programs that behave intelligently, not 
in whether someone else pronounces them to be real or simulated. On the other hand, many 
philosophers are keenly interested in the question. To help understand it, we will consider the 
question of whether other artifacts are considered real. 
In 1848, artificial urea was synthesized for the first time, by Frederick Wohler. This was 
important because it proved that organic and inorganic chemistry could be united, a question 
that had been hotly debated. Once the synthesis was 
 accomnplished, chemists agreed that 
artificial urea was urea, because it had all the right physical properties. Similarly, artificial 
sweeteners are undeniably sweeteners, and artificial insernination (the other AI) is undeniably 
insemination. On the other hand, artificial Aowers are not flowers, and Daniel Dennett points 
out that artificial Chateau Latour wine would not be Chateau Latour wine, even if it was 
chemically indistinguishable, simply because it was not made in the right place in the right 
way. Nor is an artificial Picasso painting a Picasso painting, no matter what it looks like.

## [trang 983]

954 Chapter 26. Philosophical Foundations 
We can conclude that in some cases, the behavior of an artifact is important, while in 
others it is the artifact's pedigree that matters. Which one is important in which case seems 
to be a matter of convention. But for artificial minds, there is no convention, and we are left 
to rely on intuitions. The philosopher John Searle (1980) has a strong one: 
No one supposes that a computer simulation of a storm will leave us all wet . . . Why on 
earth would anyone in his right mind suppose a computer simulation of mental processes 
actually had mental processes? (pp. 37-38) 
While it is easy to agree that computer simulations of storms do not make us wet, it is not 
clear how to carry this analogy over to computer simulations of mental processes. After all, 
a Hollywood simulation of a storm using sprinklers and wind machines does make the actors 
wet. Most people are comfortable saying that a computer simulation of addition is addition, 
and a computer simulation of a chess game is a chess game. Are mental processes more like 
storms, or more like addition or chess? Like Chateau Latour and Picasso, or like urea? That 
all depends on your theory of mental states and processes. 
FUNCTIONALISM The theory of functionalism says that a mental state is any intermediate causal condi- 
tion between input and output. Under functionalist theory, any two systems with isomorphic 
causal processes would have the same mental states. Therefore, a computer program could 
have the same mental states as a person. Of course, we have not yet said what "isomorphic" 
really means, but the assumption is that there is some level of abstraction below which the 
specific implementation does not matter; as long as the processes are isomorphic down to the 
this level, the same mental states will occur. 
BIOLOGICAL 
NATURALISM In contrast, the biological naturalism theory says that mental states are high-level 
emergent features that are caused by low-level neurological processes in the neurons, and 
it is the (unspecified) properties of the neurons that matter. Thus, mental states cannot be 
duplicated just on the basis of some program having the same functional structure with the 
same input-output behavior; we would require that the program be running on an architecture 
with the same causal power as neurons. The theory does not say why neurons have this causal 
power, nor what other physical instantiations might or might not have it. 
To investigate these two viewpoints we will first look at one of the oldest problems in 
the philosophy of mind, and then turn to three thought experiments. 
The mind-body problem 
MIND-BODY 
PROBLEM The mind-body problem asks how mental states and processes are related to bodily (specif- 
ically, brain) states and processes. As if that wasn't hard enough, we will generalize the 
problem to the "mind-architecture" problem, to allow us to talk about the possibility of ma- 
chines having minds. 
Why is the mind-body problem a problem? The first difficulty goes back to RenC 
Descartes, who considered how an immortal soul interacts with a mortal body and concluded 
DUALISM that the soul and body are two distinct types of things-a dualist theory. The monist theory, 
MONISM often called materialism, holds that there are no such things as immaterial souls; only mate- 
MATERIALISM rial objects. Consequently, mental states-such as being in pain, knowing that one is riding a 
horse, or believing that Vienna is the capital of Austria-are brain states. John Searle pithily

## [trang 984]

Section 26.2. Strong Al: Can Machines Really Think? 955 
sums up the idea with the slogan, "Brains cause minds." 
The materialist must face at least two serious obstacles. The first is the problem of 
FREE WILL free will: how can it be that a purely physical mind, whose every transformation is governed 
strictly by the laws of physics, still retains any freedom of choice? Most philosophers regard 
this problem as requiring a careful reconstitution of our naive notion of free will, rather than 
presenting any threat to materialism. The second problem concerns the general issue of con- 
CONSCIOUSNE~S sciousness (and related, but not identical, questions of understanding and self-awareness). 
Put simply, why is it that it feels like something to have certain brain states, whereas it pre- 
sumably does not feel like anything to have other physical states (e.g., being a rock). 
To begin to answer such questions, we need ways to talk about brain states at levels 
more abstract than specific configurations of all the atoms of the brain of a particular person 
at a particular time. For example, as I think about the capital of Austria, my brain undergoes 
myriad tiny changes from one picosecond to the next, but these do not constitute a qualitative 
change in brain state. To account for this, we need a notion of brain state types, under which 
we can judge whether two brain states belong to the same or different types. Various authors 
have various positions on what one means by type in this case. Almost everyone believes that 
if one takes a brain and replaces some of the carbon atoms by a new set of carbon 
 atoms,2 
the mental state will not be affected. This is a good thing because real brains are continually 
replacing their atoms through metabolic processes, and yet this in itself does not seem to 
cause major mental upheavals. 
Now let's consider a particular kind of mental state: the propositional attitudes (first 
INTENTIONALSTATE discussed in Chapter 
lo), which are also known as intentional states. These are states, such 
as believing, knowing, desiring, fearing, and so on, that refer to some aspect of the external 
world. For example, the belief that Vienna is the capital of Austria is a belief about a particular 
city and its status. We will be aslung whether it is possible for computers to have intentional 
states, so it helps to understand how to characterize 
 such stales. For example, one might say 
that the mental state in which I desire a hamburger differs from the state in which I desire 
a pizza because hamburger and pizza are different things in the real world. That is to say, 
intentional states have a necessary connection to their objects in the external world. On the 
other hand, we argued just a few paragraphs back that mental states are brain states; hence the 
identity or non-identity of mental states should be determined by staying completely "inside 
the head," without reference to the real world. To examine this dilemma we turn to a thought 
experiment that attempts to separate intentional states from their external objects. 
The "brain in a vat" experiment 
Imagine, if you will, that your brain was removed from your body at birth and placed in 
a marvelously engineered vat. The vat sustains your brain, allowing it to grow and de- 
velop. At the same time, electronic signals are fed to your brain from a computer simula- 
tion of an entirely fictitious world, and motor signals from your brain are intercepted and 
used to modify the simulation as 
 appropriate.3 Then the brain could have the mental state 
Perhaps even atoms of a different isotope of carbon, as is sometim~es done in brain-scanning experiments. 
This situation may be familiar to those who have seen the 1999 film, The Matrix.

## [trang 985]

956 Chapter 26. Philosophical Foundations 
DyingFor(Me, Hamburger) even though it has no body to feel hunger and no taste buds to 
experience taste, and there may be no hamburger in the real world. In that case, would this 
be the same mental state as one held by a brain in a body? 
One way to resolve the dilemma is to say that the content of mental states can be inter- 
WIDE CONTENT preted from two different points of view. The "wide content" view interprets it from the point 
of view of an omniscient outside observer with access to the whole situation, who can distin- 
guish differences in the world. So under wide content the brain-in-a-vat beliefs are different 
NARROWCONTENT from those of a "normal" person. Narrow content considers only the internal subjective 
point of view, and under this view the beliefs would all be the same. 
The belief that a hamburger is delicious has a certain intrinsic nature-there is some- 
QUALIA thing that it is like to have this belief. Now we get into the realm of qualia, or intrinsic 
experiences (from the Latin word meaning, roughly, "such things"). Suppose, through some 
accident of retinal and neural wiring, that person X experiences as red the color that person 
Y perceives as green, and vice-versa. Then when both see the same traffic light they will act 
the same way, but the experience they have will be in some way different. Both may agree 
that the name for their experience is "the light is red," but the experiences feel different. It is 
not clear whether that means they are the same or different mental states. 
We now turn to another thought experiment that gets at the question of whether physical 
objects other than human neurons can have mental states. 
The brain prosthesis experiment 
The brain prosthesis experiment was introduced in the mid-1970s by Clark Glymour and 
was touched on by John Searle (1980), but is most commonly associated with the work of 
Hans Moravec (1988). It goes like this: Suppose neurophysiology has developed to the point 
where the input-output behavior and connectivity of all the neurons in the human brain are 
perfectly understood. Suppose further that we can build microscopic electronic devices that 
mimic this behavior and can be smoothly interfaced to neural tissue. Lastly, suppose that 
some miraculous surgical technique can replace individual neurons with the corresponding 
electronic devices without interrupting the operation of the brain as a whole. The experiment 
consists of gradually replacing all the neurons in someone's head with electronic devices and 
then reversing the process to return the subject to his or her normal biological state. 
We are concerned with both the external behavior and the internal experience of the 
subject, during and after the operation. By the definition of the experiment, the subject's 
external behavior must remain unchanged compared with what would be observed if the 
operation were not carried Now although the presence or absence of consciousness 
cannot easily be ascertained by a third party, the subject of the experiment ought at least to 
be able to record any changes in his or her own conscious experience. Apparently, there is 
a direct clash of intuitions as to what would happen. Moravec, a robotics researcher and 
functionalist, is convinced his consciousness would remain unaffected. Searle, a philosopher 
and biological naturalist, is equally convinced his consciousness would vanish: 
One can imagine using an identical "control" subject who is given a placebo operation, so that the two behav- 
iors can be compared.

## [trang 986]

Section 26.2. Strong AI: Can Machines Really Think? 957 
You find, to your total amazement, that you are indeed losing control of your external 
behavior. You find, for example, that when doctors test your vision, you hear them say 
"We are holding up a red object in front of you; please tell us what you see." You want 
to cry out "I can't see anything. I'm going totally blind." But you hear your voice saying 
in a way that is completely out of your control, "I see a red object in front of me." . . . 
[Ylour conscious experience slowly shnnks to nothing, while your externally observable 
behavior remains the same. (Searle, 1992) 
But one can do more than argue from intuition. First, note that, in order for the external 
behavior to remain the same while the subject gradually becomes unconscious, it must be the 
case that the subject's volition is removed instantaneously and totally; otherwise the shrinking 
of awareness would be reflected in external behavior-"Help, I'm shrinking!" or words to 
that effect. This instantaneous removal of volition as a result of gradual neuron-at-a-time 
replacement seems an unlikely claim to have to make. 
Second, consider what happens if we do ask the subject questions concerning his or 
her conscious experience during the period when no real neurons remain. By the conditions 
of the experiment, we will get responses such as "1 feel fine. 1 must say I'm a bit surprised 
because I believed Searle's argument." Or we might poke the subject with a pointed stick and 
observe the response, "Ouch, that hurt." Now, in the normal course of affairs, the skeptic can 
dismiss such outputs from A1 programs as mere contrivances. Certainly, it is easy enough to 
use a rule such as "If sensor 12 reads 'High' then output 'Ouch.' " But the point here is that, 
because we have replicated the functional properties of a normal human brain, we assume 
that the electronic brain contains no such contrivances. Then we must have an explanation of 
the manifestations of consciousness produced by the electronic brain that appeals only to the 
functional properties of the neurons. And this explanation must also apply to the real brain, 
which has the 
sarne&nctional properties. There are, it seems, only two possible conclusions: 
I!. The causal mechanisms of consciousness that generate these kinds of outputs in normal 
brains are still operating in the electronic version, which is therefore conscious. 
2. The conscious mental events in the normal brain have no causal connection to behavior, 
and are missing from the electronic brain, which is therefore not conscious. 
Although we cannot rule out the second possibility, it reduces consciousness to what philoso- 
EPIPHENOMENON phers call an epiphenomenal role-something that happens, but casts no shadow, as it were, 
on the observable world. Furthermore, if consciousness is indeed epiphenomenal, then the 
brain must contain a second, unconscious mechanism that is responsible for the "Ouch." 
Third, consider the situation after the operation has been reversed and the subject has a 
normal brain. Once again, the subject's external behavior must, by definition, be as if the op- 
eration had not occurred. In particular, we should be able to ask, "What was it like during the 
operation? Do you remember the pointed stick?The subject must have accurate memories 
of the actual nature of his or her conscious experiences, including the qualia, despite the fact 
that, according to Searle there were no such experiences. 
Searle might reply that we have not defined the experiment properly. If the real neurons 
are, say, put into suspended animation between the time they are extracted and the time they 
are replaced in the brain, then of course they will not "remember" the experiences during

## [trang 987]

958 Chapter 26. Philosophical Foundations 
the operation. To deal with this eventuality, we need to make sure that the neurons' state is 
updated to reflect the internal state of the artificial neurons they are replacing. If the supposed 
"nonfunctional" aspects of the real neurons then result in functionally different behavior from 
that observed with artificial neurons still in place, then we have a simple reductio ad absur- 
durn, because that would mean that the artificial neurons are not functionally equivalent to the 
real neurons. (See Exercise 26.3 for one possible rebuttal to this argument.) 
Patricia Churchland (1986) points out that the functionalist arguments that operate at 
the level of the neuron can also operate at the level of any larger functional unit-a clump 
of neurons, a mental module, a lobe, a hemisphere, or the whole brain. That means that if 
you accept the notion that the brain prosthesis experiment shows that the replacement brain 
is conscious, then you should also believe that consciousness is maintained when the entire 
brain is replaced by a circuit that maps from inputs to outputs via a huge lookup table. This is 
disconcerting to many people (including Turing himself), who have the intuition that lookup 
tables are not conscious-or at least, that the conscious experiences generated during table 
lookup are not the same as those generated during the operation of a system that might be de- 
scribed (even in a simple-minded, computational sense) as accessing and generating beliefs, 
introspections, goals, and so on. This would suggest that the brain prosthesis experiment 
cannot use whole-brain-at-once replacement if it is to be effective in guiding intuitions, but it 
does not mean that it must use one-atom-at-a-time replacement as Searle have us believe. 
The Chinese room 
Our final thought experiment is perhaps the most famous of all. It is due to John Searle (1980), 
who describes a hypothetical system that is clearly running a program and passes the Turing 
Test, but that equally clearly (according to Searle) does not understand anything of its inputs 
and outputs. His conclusion is that running the appropriate program (i.e., having the right 
outputs) is not a suficient condition for being a mind. 
The system consists of a human, who understands only English, equipped with a rule 
book, written in English, and various stacks of paper, some blank, some with indecipherable 
inscriptions. (The human therefore plays the role of the CPU, the rule book is the program, 
and the stacks of paper are the storage device.) The system is inside a room with a small 
opening to the outside. Through the opening appear slips of paper with indecipherable sym- 
bols. The human finds matching symbols in the rule book, and follows the instructions. The 
instructions may include writing symbols on new slips of paper, finding symbols in the stacks, 
rearranging the stacks, and so on. Eventually, the instructions will cause one or more symbols 
to be transcribed onto a piece of paper that is passed back to the outside world. 
So far, so good. But from the outside, we see a system that is taking input in the form 
of Chinese sentences and generating answers in Chinese that are as obviously "intelligent" as 
those in the conversation imagined by 
~urin~.~ Searle then argues as follows: the person in 
the room does not understand Chinese (given). The rule book and the stacks of paper, being 
- 
The fact that the stacks of paper might well be larger than the entire planet and the generation of answers 
would take millions of years has no bearing on the logical structure of the argument. One aim of philosophical 
training is to develop a finely honed sense of which objections are germane and which are not.

## [trang 988]

Section 26.2. Strong AI: Can Machines Really Think? 959 
just pieces of paper, do not understand Chinese. Therefore, there is no understanding of Chi- 
nese going on. Hence, according to Searle, running the right program does not necessarily 
generate understanding. 
Like Turing, Searle considered and attempted to rebuff a number of replies to his argu- 
ment. Several commentators, including John McCarthy and Robert Wilensky, proposed what 
Searle calls the systems reply. The objection is that, although one can ask if the human in 
the room understands Chinese, this is analogous to asking if the CPU can take cube roots. 
In both cases, the answer is no, and in both cases, according to the systems reply, the entire 
system does have the capacity in question. Certainly, if one asks the Chinese room whether it 
understands Chinese, the answer would be affirmative (in fluent Chinese). By Turing's polite 
convention, this should be enough. Searle's response is to reiterate the point that the under- 
standing is not in the human and cannot be in the paper, so there cannot be any understanding. 
He further suggests that one could imagine the human memorizing the rule book and the con- 
tents of all the stacks of paper, so that there would be nothing to have understanding except 
the human; and again, when one asks the human (in English), the reply will be in the negative. 
Now we are down to the real issues. The shift from paper to memorization is a red 
herring, because both forms are simply physical instantiations of a running program. The 
real claim made by Searle rests upon the following four axioms (Searle, 1990): 
1. Computer programs are formal, syntactic entities. 
2. Minds have mental contents, or semantics. 
3. Syntax by itself is not sufficient for semantics. 
4. Brains cause minds. 
From the first three axioms he concludes that programs are not sufficient for minds. In other 
words, an agent running a program might be a mind, but it is not necessarily a mind just 
by virtue of running the program. From the fourth axiom he concludes "Any other system 
capable of causing minds would have to have causal powers (at least) equivalent to those 
of brains." From there he infers that any artificial brain would have to duplicate the causal 
powers of brains, not just run a particular program, and that human brains do not produce 
mental phenomena solely by virtue of running a prograim. 
The conclusions that programs are not sufficient folr minds does follow from the axioms, 
if you are generous in interpreting them. But the conclusion is unsatisfactory-all Searle has 
shown is that if you explicitly deny functionalism (that is what his axiom (3) does) then you 
can't necessarily conclude that non-brains are minds. This is reasonable enough, so the whole 
argument comes down to whether axiom (3) can be accepted. According to Searle, the point 
of the Chinese room argument is to provide intuitions for axiom (3). But the reaction to his 
argument shows that it provides intuitions only to those who were already inclined to accept 
the idea that mere programs cannot generate true understanding. 
To reiterate, the aim of the Chinese Room argument is to refute strong AI-the claim 
that running the right sort of program necessarily results in a mind. It does this by exhibiting 
an apparently intelligent system running the right sort of program that is, according to Searle, 
demonstrably not a mind. Searle appeals to intuition, not proof, for this part: just look at the 
room; what's there to be a mind? But one could make the same argument about the brain:

## [trang 989]

960 Chapter 26. Philosophical Foundations 
just look at this collection of cells (or of atoms), blindly operating according to the laws of 
biochemistry (or of physics)-what's there to be a mind? Why can a hunk of brain be a mind 
while a hunk of liver cannot? 
Furthermore, when Searle admits that materials other than neurons could in principle 
be a mind, he weakens his argument even further, for two reasons: first, one has only Searle
7
s 
intuitions (or one's own) to say that the Chinese room is not a mind, and second, even if we 
decide the room is not a mind, that tells us nothing about whether a program running on some 
other physical medium (including a computer) might be a mind. 
Searle allows the logical possibility that the brain is actually implementing an A1 pro- 
gram of the traditional sort-but the same program running on the wrong kind of machine 
would not be a mind. Searle has denied that he believes that "machines cannot have minds," 
rather, he asserts that some machines do have minds-humans are biological machines with 
minds. We are left without much guidance as to what types of machines do or do not qualify. 
26.3 THE ETHICS AND RISKS OF DEVELOPING ARTIFICIAL INTELLIGENCE 
So far, we have concentrated on whether we can develop AI, but we must also consider 
whether we should. If the effects of A1 technology are more likely to be negative than posi- 
tive, then it would be the moral responsibility of workers in the field to redirect their research. 
Many new technologies have had unintended negative side-effects: the internal combustion 
engine brought air pollution and the paving-over of paradise; nuclear fission brought Cher- 
nobyl, Three Mile Island, and the threat of global destruction. All scientists and engineers 
face ethical considerations of how they should act on the job, what projects should or should 
not be done, and how they should be handled. There is even a handbook on the Ethics of 
Computing (Berleur and Brunnstein, 2001). AI, however, seems to pose some fresh problems 
beyond that of, say, building bridges that don't fall down: 
People might lose their jobs to automation. 
People might have too much (or too little) leisure time. 
People might lose their sense of being unique. 
People might lose some of their privacy rights. 
The use of A1 systems might result in a loss of accountability. 
The success of A1 might mean the end of the human race. 
We will look at each issue in turn. 
People might lose their jobs to automation. The modern industrial economy has be- 
come dependent on computers in general, and select A1 programs in particular. For example, 
much of the economy, especially in the United States, depends on the availability of con- 
sumer credit. Credit card applications, charge approvals, and fraud detection are now done 
by A1 programs. One could say that thousands of workers have been displaced by these A1 
programs, but in fact if you took away the A1 programs these jobs would not exist, because 
human labor would add an unacceptable cost to the transactions. So far, automation via A1

## [trang 990]

Section 26.3. The Ethics and Risks of Developing Artificial Intelligence 96 1 
technology has created more jobs than it has eliminated, and has created more interesting, 
higher-paying jobs. Now that the canonical 
A1 program is an "intelligent agent" designed 
to assist a human, loss of jobs is less of a concern than it was when A1 focused on "expert 
systems" designed to replace humans. 
People might have too much (or too little) leisure time. Alvin Toffler wrote in Future 
Shock (1970), "The work week has been cut by 50 percent since the turn of the century. It 
is not out of the way to predict that it will be slashed in half again by 2000." Arthur C. 
Clarke (1968b) wrote that people in 2001 might be "faced with a future of utter boredom, 
where the main problem in life is deciding which of several hundred TV channels to se- 
lect." The only one of these predictions that has come close to panning out is the number of 
TV channels (Springsteen, 1992). Instead, people working in knowledge-intensive industries 
have found themselves part of an integrated computerized system that operates 24 hours a 
day; to keep up, they have been forced to work longer hours. In an industrial economy, re- 
wards are roughly proportional to the time invested; working 10% more would tend to mean 
a 10% increase in income. In an information economy marked by high-bandwidth commu- 
nication and easy replication of intellectual property (what Frank and Cook (1996) call the 
"Winner-Take-All Society
7
'), there is a large reward for being slightly better than the com- 
petition; working 10% more could mean a 100% increase in income. So there is increasing 
pressure on everyone to work harder. A1 increases the pace of technological innovation and 
thus contributes to this overall trend, but A1 also holds the promise of allowing ns to take 
some time off and let our automated agents handle things for a while. 
People might lose their sense of being unique. In Computer Power and Human Reason, 
Weizenbaum (1976), the author of the ELIZA program, points out some of the potential threats 
that A1 poses to society. One of Weizenbaum's principal arguments is that A1 research makes 
possible the idea that humans are automata-an idea that results in a Ross of autonomy or even 
of h~~manity. We note that the idea has been around much longer than AI, going back at least 
to L'Homme Machine (La Mettrie, 1748). We also note that humanity has survived other 
setbacks to our sense of uniqueness: De Revolutionibus Orbiunz Coelestium (Copernicus, 
1543) moved the Earth away from the center of the solar system and Descent of Man (Darwin, 
187 1) put Homo sapiens at the same level as other species. AI, if widely successful, may be 
at least as threatening to the moral assumptions of 
 21st-centmy society as Darwin's theory of 
evolution was to those of the 19th century. 
People might lose some of their privacy rights. Weizenbaum also pointed out that 
speech recognition technology could lead to widespread wiretapping, and hence to a loss of 
civil liberties. He didn't foresee a world with terrorist threats that would change the balance 
of how much surveillance people are willing to accept, but he did correctly recognize that A1 
has the potential to mass-produce surveillance. His prediction may have come true: the U.S. 
government's classified Echelon system "consists of a network of listening posts, antenna 
fields, and radar stations; the system is backed by computers that use language translation, 
speech recognition, and keyword searching to automatically sift through telephone, email, 
fax, and telex 
 traffi~."~ some accept that computerization leads to a loss of privacy-Sun 
See "Eavesdropping on Europe," Wired news, 913011998, and cited EU reports.

## [trang 991]

962 Chapter 26. Philosophical Foundations 
Microsystems CEO Scott McNealy has said "You have zero privacy anyway. Get over it." 
Others disagree: Judge Louis Brandeis wrote in 1890, "Privacy is the most comprehensive of 
all rights . . . the right to one's personality." 
The use ofAI systems might result in a loss of accountability. In the litigious atmosphere 
that prevails in the United States, legal liability becomes an important issue. When a physi- 
cian relies on the judgment of a medical expert system for a diagnosis, who is at fault if the 
diagnosis is wrong? Fortunately, due in part to the growing influence of decision-theoretic 
methods in medicine, it is now accepted that negligence cannot be shown if the physician 
performs medical procedures that have high expected utility, even if the actual result is catas- 
trophic for the patient. The question should therefore be "Who is at fault if the diagnosis is 
unreasonable?" So far, courts have held that medical expert systems play the same role as 
medical textbooks and reference books; physicians are responsible for understanding the rea- 
soning behind any decision and for using their own judgment in deciding whether to accept 
the system's recommendations. In designing medical expert systems as agents, therefore, 
the actions should be thought of not as directly affecting the patient but as influencing the 
physician's behavior. If expert systems become reliably more accurate than human diagnosti- 
cians, doctors might become legally liable if they don't use the recommendations of an expert 
system. Gawande (2002) explores this premise. 
Similar issues are beginning to arise regarding the use of intelligent agents on the Inter- 
net. Some progress has been made in incorporating constraints into intelligent agents so that 
they cannot, for example, damage the files of other users (Weld and Etzioni, 1994). The prob- 
lem is magnified when money changes hands. If monetary transactions are made "on one's 
behalf" by an intelligent agent, is one liable for the debts incurred? Would it be possible for 
an intelligent agent to have assets itself and to perform electronic trades on its own behalf? 
So far, these questions do not seem to be well understood. To our knowledge, no program 
has been granted legal status as an individual for the purposes of financial transactions; at 
present, it seems unreasonable to do so. Programs are also not considered to be "drivers" 
for the purposes of enforcing traffic regulations on real highways. In California law, at least, 
there do not seem to be any legal sanctions to prevent an automated vehicle from exceeding 
the speed limits, although the designer of the vehicle's control mechanism would be liable in 
the case of an accident. As with human reproductive technology, the law has yet to catch up 
with the new developments. 
The success of AI might mean the end of the human race. Almost any technology has 
the potential to cause harm in the wrong hands, but with A1 and robotics, we have the new 
problem that the wrong hands might belong to the technology itself. Countless science fiction 
stories have warned about robots or robot-human cyborgs running amok. Early examples 
include Mary Shelley's Frankenstein, or the Modern Prometheus (1 8 1817 and Karel Capek's 
play R. U.R (1921), in which robots conquer the world. In movies, we have The Terminator 
(1984), which combines the cliches of robots-conquer-the-world with time travel, and The 
Matrix (1999), which combines robots-conquer-the-world with brain-in-a-vat. 
As a young man, Charles Babbage was influenced by reading Frankenstein.

## [trang 992]

Section 26.3. The Ethics and Risks of Developing Artificial Intelligence 963 
For the most past, it seems that robots are the protagonists of so many conquer-the- 
warld stories because they represent the unknown, just like the witches and ghosts of tales 
from earlier eras. Do they pose a more credible threat than witches and ghosts? If robots are 
properly designed as agents that adopt their owner's goals, then they probably do not: robots 
that derive from incremental advances over current designs will serve, not conquer. Humans 
use their intelligence in aggressive ways because humans have some innately aggressive ten- 
dencies, due to natural selection. But the machines we build need not be innately aggressive, 
unless we decide to build them that way. On the other hand, it is possible that computers will 
achieve a sort of conquest by serving and becoming irtdispensable, just as automobiles have 
in a sense conquered the industrialized world. One scenario deserves further consideration. 
I. J. Good wrote (1965), 
Let an ultraintelligent machine be defined as a machine that can far surpass all the in- 
tellectual activities of any man however clever. Since the design of machines is one of 
these intellectual activities, an ultraintelligent machine could design even better machines; 
there would then unquestionably be an "intelligence explosion," and the intelligence of 
man would be left far behind. Thus the first ultraintelligent machine is the last invention 
that man need ever make, provided that the machine is docile enough to tell us how to 
keep it under control. 
The "intelligence explosion" has also been called the technological singularity by mathe- SINGULARITY 
ma1:ics professor and science fiction author Vernor Vinge, who writes (1993), "Within thirty 
years, we will have the technological means to create superhuman intelligence. Shortly after, 
the human era will be ended." Good and Vinge (and many others) correctly note that the 
curve of technological progress is growing exponentially at present (consider Moore's Law). 
However, it is quite a step to extrapolate that the curve will continue on to a singularity of 
near-infinite growth. So far, every other technology has followed an S-shaped curve, where 
the exponential growth eventually tapers off. 
Vinge is concerned and scared about the coming singularity, but other computer sci- 
entists and futurists relish it. Hans Moravec's Robot: Mere Machine to Transcendent Mind 
predicts that robots will match human intelligence in 50 years and then exceed it. He writes, 
Rather quickly, they could displace us from existence. I'm not as alarmed as many by 
the latter possibility, since I consider these future machines our progeny, "mind children" 
built in our image and likeness, ourselves in more potent form. Like biological children 
of previous generations, they will embody humanity's best hope for a long-term future. 
It behooves us to give them every advantage, and to bow out when we can no longer 
contribute. (Moravec, 2000) 
Ray Kurzweil, in The Age of Spiritual Machines (2000), predicts that by the year 2099 there 
will be "a strong trend toward a merger of human thinking with the world of machine in- 
telligence that the human species initially created. There is no longer any clear distinction 
TRANSHUMANISM between humans and computers." There is even a new word--transhumanism-for the ac- 
tive social movement that looks forward to this future. Suffice it to say that such issues present 
a challenge for most moral theorists, who take the preservation of human life and the human 
species to be a good thing.

## [trang 993]

964 Chapter 26. Philosophical Foundations 
Finally, let us consider the robot's point of view. If robots become conscious, then to 
treat them as mere "machines" (e.g,, to take them apart) might be immoral. Robots also must 
themselves act morally-we would need to program them with a theory of what is right and 
wrong. Science fiction writers have addressed the issue of robot rights and responsibilities, 
starting with Isaac Asimov (1942). The well-known movie A.I. (Spielberg, 2001) was based 
on a story by Brian Aldiss about an intelligent robot who was programmed to believe that 
he was human and fails to understand his eventual abandonment by his owner-mother. The 
story (and the movie) convince one of the need for a civil rights movement for robots. 
This chapter has addressed the following issues: 
Philosophers use the term weak A1 for the hypothesis that machines could possibly 
behave intelligently, and strong A1 for the hypothesis that such machines would count 
as having actual minds (as opposed to simulated minds). 
Alan Turing rejected the question "Can machines think?'and replaced it with a behav- 
ioral test. He anticipated many objections to to the possibility of thinlung machines. 
Few A1 researchers pay attention to the Turing test, preferring to concentrate on their 
systems' performance on practical tasks, rather than the ability to imitate humans. 
There is general agreement in modern times that mental states are brain states. 
Arguments for and against strong A1 are inconclusive. Few mainstream A1 researchers 
believe that anything significant hinges on the outcome of the debate. 
Consciousness remains a mystery. 
We identified six potential threats to society posed by A1 and related technology. We 
concluded that some of the threats are either unlikely or differ little from threats posed 
by other, "unintelligent" technologies. One threat in particular is worthy of further 
consideration: that ultraintelligent machines might lead to a future that is very different 
from today-we may not like it, and at that point we may not have a choice. Such 
considerations lead inevitably to the conclusion that we must weigh carefully, and soon, 
the possible consequences of A1 research for the future of the human race. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
The nature of the mind has been a standard topic of philosophical theorizing from ancient 
times to the present. In the Phaedo, Plato specifically considered and rejected the idea that 
the mind could be an "attunement" or pattern of organization of the parts of the body, a 
viewpoint that approximates the functionalist viewpoint in modern philosophy of mind. He 
decided instead that the mind had to be an immortal, immaterial soul, separable from the 
body and different in substance-the viewpoint of dualism. Aristotle distinguished a variety

## [trang 994]

Section 26.4. Summary 965 
of souls (Greek 
$uxq) in living things, some of which, at least, he described in a functionalist 
manner. (See Nussbaum (1978) for more on Aristotle's functionalism.) 
Descartes is notorious for his dualistic view of the human mind, but ironically his his- 
torical influence was toward mechanism and materialism. He explicitly conceived of animals 
as automata, and he anticipated the Turing test, writing "it is not conceivable [that a machine] 
should produce different arrangements of words so as to give an appropriately meaningful 
answer to whatever is said in its presence, as even the dullest of men can do" (Descartes, 
1637). Descartes's spirited defense of the animals-as-automata viewpoint actually had the 
effect of making it easier to conceive of humans as automata as well, even though he himself 
did not take this step. The book L'Homme Machine or Adan n Machine (La Mettrie, 1748) did 
explicitly argue that humans are automata. 
Modern analytic philosophy has typically accepted materialism (often in the form of 
the brain-state identity theory (Place, 1956; Armstrong, 1968), which asserts that mental 
states are identical with brain states), but has been much more divided on functionalism, the 
machine analogy for the human mind, and the question of whether machines can literally 
think. A number of early philosophical responses to Turing's (1950) "Computing Machinery 
and Intelligence," for example, Scriven (1953), attempted to 
deny that it was even meaningful 
to say that machines could think, on the ground that such an assertion violated the meaning 
of the word. Scriven, at least, had retracted this view by 1963; see his addendum to a reprint 
of his article (Anderson, 1964). The computer scientist Edsger Dijkstra said that "The ques- 
tion of whether a computer can think is no more interesting than the question of whether a 
submarine can swim." Ford and Hayes (1995) argue that the Turing Test is not helpful for AI. 
Functionalism is the philosophy of mind most nalurally suggested by Al, and critiques 
of functionalism often take the form of critiques of A1 (as in the case of Searle). Following 
the classification used by Block (1980), we can distinguish varieties of functionalism. Func- 
tional specification theory (Lewis, 1966, 1980) is a variant of brain-state identity theory that 
selects the brain states that are to be identified with mental states on the basis of their func- 
tional role. Functional state identity theory (Putnam, 19610, 1967) is more closely based 
on a machine analogy. It identifies mental states not with physical brain states but with ab- 
stract computational states of the brain conceived expressly as a computing device. These 
abstract states are supposed to be independent of the specific physical composition of the 
brain, leading some to charge that functional state identity theory is a form of dualism! 
Both the brain-state identity theory and the various forms of functionalism have come 
under attack from authors who claim that they do not account for the qualia or "what it's like" 
aspect of mental states (Nagel, 1974). Searle has focused instead on the alleged inability 
of functionalism to account for intentionality (Searle, 1980, 1984, 1992). Churchland and 
Churchland (1982) rebut both these types of criticism. 
ELIMINATIVE 
MATERIALISM Eliminative materialism (Rorty, 1965; Churchlancl, 1979) differs from all other promi- 
nent theories in the philosophy of mind, in that it ldoes not attempt to give an account of why 
our "folk psychology" or commonsense ideas about the mind are true, but instead rejects 
them as false and attempts to replace them with a purely scientific theory of the mind. In 
principle, this scientific theory could be given by classical AI, but in practice, eliminative 
imaterialists tend to lean on neuroscience and neural network research instead (Churchland,

## [trang 995]

966 Chapter 26. Philosophical Foundations 
1986), on the grounds that classical AI, especially "knowledge representation" research of 
the kind described in Chapter 10, tends to rely on the truth of folk psychology. Although the 
"intentional stance" viewpoint (Dennett, 1971) could be interpreted as functionalist, it should 
probably instead be regarded as a form of eliminative materialism, in that taking the "inten- 
tional stance" is not supposed to reflect any objective property of the agent toward whom 
the stance is taken. It should also be noted that it is possible to be an eliminative materialist 
about some aspects of mentality while analyzing others in some other way. For instance, 
Dennett (1978) is much more strongly eliminativist about qualia than about intentionality. 
Sources for the main critics of weak A1 were given in the chapter. Although it became 
fashionable in the post-neural-network era to deride symbolic approaches, not all philoso- 
phers are critical of GOFAI. Some are, in fact, ardent advocates and even practitioners. Zenon 
Pylyshyn (1984) has argued that cognition can best be understood through a computational 
model, not only in principle but also as a way of conducting research at present, and has 
specifically rebutted Dreyfus's criticisms of the computational model of human cognition 
(Pylyshyn, 1974). Gilbert Harman (1983), in analyzing belief revision, makes connections 
with 
 A1 research on truth maintenance systems. Michael Bratman has applied his "belief- 
desire-intention" model of human psychology (Bratman, 1987) to A1 research on planning 
(Bratman, 1992). At the extreme end of strong AI, Aaron Sloman (1978, p. xiii) has even 
described as "racialist" Joseph Weizenbaum's view (Weizenbaum, 1976) that hypothetical 
intelligent machines should not be regarded as persons. 
The philosophical literature on minds, brains, and related topics is large and sometimes 
difficult to read without proper training in the terminology and methods of argument em- 
ployed. The Encyclopedia of Philosophy (Edwards, 1967) is an impressively authoritative 
and very useful aide in this process. The Cambridge Dictionary of Philosophy (Audi, 1999) 
is a shorter and more accessible work, but main entries (such as "philosophy of mind) still 
span 10 pages or more. The 
MITEncyclopedia of Cognitive Science (Wilson and Keil, 1999) 
covers the philosophy of mind as well as the biology and psychology of mind. General collec- 
tions of articles on philosophy of mind, including functionalism and other viewpoints related 
to AI, are Materialism and the Mind-Body Problem (Rosenthal, 1971) and Readings in the 
Philosophy of Psychology, volume 1 (Block, 1980). Biro and Shahan (1982) present a col- 
lection devoted to the pros and cons of functionalism. Anthologies of articles dealing more 
specifically with the relation between philosophy and 
A1 include Minds and Machines (An- 
derson, 1964), Philosophical Perspectives in ArtiJicial Intelligence (Ringle, 1979), Mind De- 
sign (Haugeland, 1981), and The Philosophy of ArtiJicial Intelligence (Boden, 1990). There 
are several general introductions to the philosophical "A1 question" (Boden, 1977, 1990; 
Haugeland, 1985; Copeland, 1993). The Behavioral and Brain Sciences, abbreviated BBS, 
is a major journal devoted to philosophical and scientific debates about A1 and neuroscience. 
Topics of ethics and responsibility in A1 are covered in journals such as 
A1 and Society, Law, 
Conzputers and Artijicial Intelligence, and Artijicial Intelligence and Law.

## [trang 996]

Section 26.4. Summary 967 
26.1 Go through Turing's list of alleged "disabilities" of machines, identifying which have 
been achieved, which are achievable in principle by a program, and which are still problem- 
atic because they require conscious mental states. 
26.2 Does a refutation of the Chinese room argument necessarily prove that appropriately 
programmed computers have mental states? Does an acceptance of the argument necessarily 
mean that computers cannot have mental states? 
26.3 In the brain prosthesis argument, it is important to be able to restore the subject's 
brain to normal, such that its external behavior is as it would have been if the operation had 
not taken place. Can the skeptic reasonably object that this would require updating those 
neurophysiological properties of the neurons relating to conscious experience, as distinct 
from those involved in the functional behavior of the neurons? 
26.4 Find and analyze an account in the popular media of one or more of the arguments to 
the effect that A1 is impossible. 
26.5 Attempt to write definitions of the terms "intelligence," "thinking," and "conscious- 
ness." Suggest some possible objections to your definitions. 
26.6 Analyze the potential threats from A1 technology to society. What threats are most se- 
rious, and how might they be combated? How do they compare to the potential benefits? 
26.7 How do the potential threats from A1 technology compare with those from other com- 
puter science technologies, and to bio-, nano-, and nuclear technologies? 
26.8 Some critics object that A1 is impossible, while others object that it is too possible, 
and that ultraintelligent machines pose a threat. Which of these objections do you think is 
more likely? Would it be a contradiction for someone to holcl both positions?
