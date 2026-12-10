---
source: AIMA 2nd edition PDF
pdf_pages: 566-612
book_pages: 537-583
section: Chapter 15. Probabilistic Reasoning over Time (book p.537)
---

# Chapter 15. Probabilistic Reasoning over Time (book p.537)

> Trích xuất thô từ PDF gốc, trang PDF 566–612 (trang sách 537–583). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 566]

In which we try to interpret the present, understand 
the past, and perhaps predict 
the future, even when very little is crystal clear: 
i 
Agents in uncertain environments must be able to keep track of the current state of the 
environment, just as logical agents must. The task is made more difficult by partial and noisy 
percepts and uncertainty about how the environment changes over time. At best, the agent 
will be able to obtain only a probabilistic assessment of the current situation. This chapter 
describes the representations and inference algorithms that make that assessment possible, 
building on the ideas introduced in Chapter 14. 
The basic approach is described in Section 15.1: a chianging world is modeled using 
a random variable for each aspect of the world state at each point in time. The relations 
among these variables describe how the state evolves. Sectiora 15.2 defines the basic inference 
tasks and describes the general structure of inference algorithms for temporal models. Then 
we describe three specific lunds of models: hidden Rilarkov models, Kalman filters. and 
dynamic Bayesian networks (which include hidden Ivlarkov models and Kalman filters as 
special cases). Finally, Section 15.6 explains how temporal probability models 
form the core 
of modern speech recognition systems. Learning plays 
,a central role in the construction of all 
these models, but a detailed investigation of learning algorithms is left until Part VI. 
PROB AB 
ILlS TIC 
5 REASONING OVER 
TIME 
15.1 TIME AND 
{JNCERTAINTY 
We have developed our techniques for probabilistic reasoning in the context of static worlds, 
in which each random variable has a single fixed value. For example, when repairing a car, 
we assume that whatever is broken remains broken during the process of diagnosis; our job 
is to infer the state of the car from observed evidence, which also remains fixed. 
Now consider a slightly different problem: treating a diabetic patient. As in the case 
of car repair, we have evidence such as recent insulin doses, food intake, blood sugar mea- 
surements, and other physical signs. The task is to assess the current state of the patient, 
including the actual blood sugar level and insulin level. Given this information, the doctor 
((or patient) makes a decision about the patient's food intake and insulin dose. Unlike the case

## [trang 567]

538 Chapter 15. Probabilistic Reasoning over Time 
of car repair, here the dynamic aspects of the problem are essential. Blood sugar levels and 
measurements thereof can change rapidly over time, depending on one's recent food intake 
and insulin doses, one's metabolic activity, the time of day, and so on. To assess the current 
state from the history of evidence and to predict the outcomes of treatment actions, we must 
model these changes. 
The same considerations arise in many other contexts, ranging from tracking the eco- 
nomic activity of a nation, given approximate and partial statistics, to understanding a se- 
quence of spoken words, given noisy and ambiguous acoustic measurements. How can dy- 
namic situations like these be modeled? 
States and observations 
The basic approach we will adopt is similar to the idea underlying situation calculus, as 
described in Chapter 10: the process of change can be viewed as a series of snapshots, each 
TIME SLICE of which describes the state of the world at a particular time. Each snapshot, or time slice, 
contains a set of random variables, some of which are observable and some of which are not. 
For simplicity, we will assume that the same subset of variables is observable in each slice 
(although this is not strictly necessary in anything that follows). We will use Xt to denote the 
set of unobservable state variables at time t and Et to denote the set of observable evidence 
variables. The observation at time t is Et = et for some set of values et. 
Consider the following oversimplified example: Suppose you are the security guard at 
some secret underground installation. You want to know whether it's raining today, but your 
only access to the outside world occurs each morning when you see the director coming in 
with, or without, an umbrella. For each day t, the set Et thus contains a single evidence 
variable Ut (whether the umbrella appears), and the set Xt contains a single state variable Rt 
(whether it is raining). Other problems can involve larger sets of variables. In the diabetes 
example, we might have evidence variables such as 
MeasuredBloodSugart and 
PulseRatet, 
and state variables such as 
BloodSugart and 
Stoma~hContentst.~ 
The interval between time slices also depends on the problem. For diabetes monitoring, 
a suitable interval might be an hour rather than a day. In this chapter, we will generally assume 
a fixed, finite interval; this means that times can be labeled by integers. We will assume 
that the state sequence starts at t = 0; for various uninteresting reasons, we will assume that 
evidence starts arriving at t = 1 rather than t = 0. Hence, our umbrella world is represented by 
state variables Ro , R1, R2, . . . and evidence variables Ul , U2, . . . . We will use the notation 
a:b to denote the sequence of integers from a to b (inclusive), and the notation 
XaZb to denote 
the corresponding set of variables from X, to Xb. For example, 
 U1:3 corresponds to the 
variables Ul, U2, U3. 
Stationary processes and the Markov assumption 
With the set of state and evidence variables for a given problem decided on, the next step is 
to specify the dependencies among the variables. We could follow the procedure laid down 
Notice that BloodSugart and 
 MeasuredBloodS~gar~ are not the same variable; this is how we deal with 
noisy measurements of actual quantities.

## [trang 568]

Section 15.1. Time and Uncertainty 539 
in Chapter 14, placing the variables in some order and asking questions about conditional 
independence of predecessors, given some set of parents. One obvious choice is to order the 
variables in their natural temporal order, since cause usually precedes effect and we prefer to 
add the variables in causal order. 
We .would quickly run into an obstacle, howev~er: thle set of variables is unbounded, 
because it includes the state and evidence variables for every time slice. This actually creates 
two problems: first, we might have to specify an unbounded number of conditional probabil- 
ity tables, one for each variable in each slice; second, each one might involve an unbounded 
number of parents. 
The first problem is solved by assuming that changes in the world state are caused 
STATIONARY 
PROCESS by a stationary process-that is, a process of change that is governed by laws tlhat do not 
themselves change over time. (Don't confuse stationary with static: in a static process, the 
state itself does not change.) In the umbrella world, then, the conditional probability that 
the umbrella appears, 
 P(UtlParents(Ut)), is the same for all t. Given the assumption of 
stationarity, therefore, we need specify conditional dislributions only for the variables within 
a "representative" time slice. 
The second problem, that of handling the potentially infinite number of parents, is 
MARKOV 
ASSUMPTION solved by making what is called a Markov assumption-that is, that the current state de- 
pends on only aJinite history of previous states. Processes satisfying this assumption were 
first studied in depth by the Russian statistician Andrei Markov and are called Markov pro- 
MARKOV 
PROCESSES cesses or Markov chains. They come in various flavors; the simplest is the first-order 
FIRST-ORDER 
MARKoVPRoCEss Markov process, in which the current state depends only on the previous state and not on 
any earlier states. In other words, a state is the information you need to make the future 
independen1 of the past given the state. Using our notation, the corresponding conditional 
independercce assertion states that, for all t, 
Hence, in a first-order Markov process, the laws describing how the state evolves over time 
are contained entirely within the conditional distribution P(Xt 
(Xt-l), which we call the tran- 
sition model for first-order 
 processes.2 The transition model for a second-order Markov 
process is the conditional distribution P(Xt 
lXt-2, 
Xt-l). Figure 15.1 shows the Bayesian 
network structures corresponding to first-order and second-order Markov processes. 
In addition to restricting the parents of the state variables Xt, we must restrict the parents 
of the evidence variables Et. Typically, we will assume that the evidence variables at time t 
depend only on the current state: 
P(Et 
lXo:t, Eo:t-I) 
 = P(Et 
1%) . (15.2) 
SENSORMODEL The conditional distribution P(Et lXt) is called the sensor model (or sometimes the obser- 
vation model), because it describes how the "sensors
7
'--that is, the evidence variables-are 
affected by the actual state of the world. Notice the direction of the dependence: the "arrow" 
goes from state to sensor values because the state of the world causes the sensors to take on 
The transition model is the probabilistic analog of the Boolean update circuits in Chapter 7 and the successor- 
state axioms in Chapter 10.

## [trang 569]

540 Chapter 15. Probabilistic Reasoning over Time 
Figure 15.1 (a) Bayesian network structure corresponding to a first-order Markov process 
with state defined by the variables Xt. (b) A second-order Markov process. 
Figure 15.2 Bayesian network structure and conditional distributions describing the 
umbrella world. The transition model is 
 P(R~in~lRain~-~) and the sensor model is 
P(Umbrellat(Raint). 
particular values. In the umbrella world, for example, the rain causes the umbrella to ap- 
pear. (The inference process, of course, goes in the other direction; the distinction between 
the direction of modeled dependencies and the direction of inference is one of the principal 
advantages of Bayesian networks.) 
In addition to the transition model and sensor model, we need to specify a prior prob- 
ability P(Xo) over the states at time 0. These three distributions, combined with the condi- 
tional independence assertions in Equations (15.1) and (15.2), give us a specification of the 
complete joint distribution over all the variables. For any finite t, we have 
t 
P(Xo, XI,. . . , Xt, 
El, . . . , Et) 
= 
~(XO) 
n .(Xi. 
 lXi-~)P(EilXi) . 
i=l 
The independence assumptions correspond to a very simple structure for the Bayesian net- 
work describing the whole system. Figure 15.2 shows the network structure for the umbrella 
example, including the conditional distributions for the transition and sensor models. 
The structure in the figure assumes a first-order Markov process, because the probability 
of rain is assumed to depend only on whether it rained the previous day. Whether such an 
assumption is reasonable depends on the domain itself. The first-order Markov assumption 
says that the state variables contain all the information needed to characterize the probability 
distribution for the next time slice. Sometimes the assumption is exactly true-for example, 
RANDOMWALK if a particle is executing a random walk along the x-axis, changing its position by f 1 at 
each time step, then using the x-coordinate as the state gives a first-order Markov process.

## [trang 570]

Section 15.2. Inference in Temporal Models 
Sometimes the assumption is only approximate, as in the case of predicting rain 
only on the 
basis of wh~ether it rained the previous day. There are two possible fixes if the approximation 
proves too inaccurate: 
1. Increasing the order of the Markov process model. For example, we could make a 
second-order model by adding 
Ra~n~-~ as a parent of Raint, which might give slightly 
more accurate predictions (for example, in Palo 
,41to it very rarely rains more than two 
days in a row). 
2. Increasing the set of state variables. For example, 
 we could add Season{ to allow 
us to incorporate historical records of rainy seasons, or we could add 
 Temperaturet, 
Humzdityt and Pressuret to allow us to use a physical model of rainy conditions. 
Exercise 15.1 asks you to show that the first solution--increasing the order-can always be 
reformulated as an increase in the set of state variables, keeping the order fixed. Notice that 
adding state variables might improve the system's pr~edictive power but also increases the 
prediction requirements: we now have to predict the new variables as well. Thus, we are 
looking for a "self-sufficient" set of variables, which really means that we have to understand 
the "physics" of the process being modeled. The 
requlirement for accurate modelilng of the 
process is obviously lessened if we can add new sensors (e.g., measurements of temperature 
and pressure) that provide information directly about the new state variables. 
Consider, for example, the problem of tracking a robot wandering randomly on the X-Y 
plane. One might propose that the position and velocity are a sufficient set of state variables: 
one can simply use Newton's laws to calculate the new ]position, and the velocity may change 
unpredictably. If the robot is battery-powered, however, then battery exhaustion would tend to 
have a syste~natic effect on the change in velocity. Because this in turn depends on how much 
power was used by all previous maneuvers, the Markov property is violated. We can restore 
the Markov property by including the charge level Batteryt as one of the state variables that 
make up Xt. This helps in predicting the motion of the robot, but in turn requires a model 
for predicting Batteryt from 
Batteryt-1 and the velocity. In some cases, that can be done 
reliably; accluracy would be improved by adding a new sensor for the battery level 
Having set up the structure of a generic temporal model, we can formulate the basic inference 
tasks that must be solved: 
FILTERING 
MONITORING 
BELIEF STATE 
0 Filtering or monitoring: This is the task of conlputing the belief state-the poste- 
rior distribution over the current state, given all evidence to date. That is, we wish to 
compute P(Xt 
(el:t), assuming that evidence arrives in a continuous stream beginning 
at t = 1. In the umbrella example, this would mean computing the probability of rain 
today, given all the observations of the umbrella carrier made so far. Filtering is what a 
rational agent needs to do in order to keep track of the current state so that rational de- 
cisions can be made. (See Chapter 17.) It turns 
out that iin almost identical calculation 
provides the likelihood of the evidence sequence, 
iP(elZt).

## [trang 571]

542 Chapter 15. Probabilistic Reasoning over Time 
SMOOTHING 
HINDSIGHT 
PREDICTION 
 0 Prediction: This is the task of computing the posterior distribution over thefuture state, 
given all evidence to date. That is, we wish to compute 
P(Xt+k(el:t) for some k 
 > 0. 
In the umbrella example, this might mean computing the probability of rain three days 
from now, given all the observations of the umbrella-carrier made so far. Prediction is 
useful for evaluating possible courses of action. 
0 Smoothing, or hindsight: This is the task of computing the posterior distribution over a 
past state, given all evidence up to the present. That is, we wish to compute 
P(XkJel:t) 
for some k such that 0 <_ k 
 < t. In the umbrella example, it might mean computing 
the probability that it rained last Wednesday, given all the observations of the umbrella 
carrier made up to today. Hindsight provides a better estimate of the state than was 
available at the time, because it incorporates more evidence. 
0 Most likely explanation: Given a sequence of observations, we might wish to find the 
sequence of states that is most likely to have generated those observations. That is, we 
wish to compute argmax,, , 
P(xlZt 
(el,t). For example, if the umbrella appears on each 
of the first three days and is absent on the fourth, then the most likely explanation is that 
it rained on the first three days and did not rain on the fourth. Algorithms for this task 
are useful in many applications, including speech recognition-where the aim is to find 
the most likely sequence of words, given a series of sounds-and the reconstruction of 
bit strings transmitted over a noisy channel. 
In addition to these tasks, methods are needed for learning the transition and sensor models 
from observations. Just as with static Bayesian networks, dynamic Bayes net learning can be 
done as a by-product of inference. Inference provides an estimate of what transitions actually 
occurred and of what states generated the sensor readings, and these estimates can be used 
to update the models. The updated models provide new estimates, and the process iterates 
to convergence. The overall process is an instance of the 
expectation-maxjmization or EM 
algorithm. (See Section 20.3.) One point to note is that learning requires the full smoothing 
inference, rather than filtering, because it provides better estimates of the states of the process. 
Learning with filtering can fail to converge correctly; consider, for example, the problem of 
learning to solve murders: hindsight is always required to infer what happened at the murder 
scene from the observable variables. 
Algorithms for the four inference tasks listed in the preceding paragraph can be de- 
scribed first at a generic level, independently of the particular kind of model employed. Im- 
provements specific to each model will be described in the corresponding sections. 
Filtering and prediction 
Let us begin with filtering. We will show that this can be done in a simple online fashion: 
given the result of filtering up to time t, one can easily compute the result for t + 1 from the 
new evidence et+, . That is, 
P(Xt+llel:t+l) = f 
(%+I> P(Xt 
Ie1:t)) . 
RECURSIVE 
ESTIMATION for some function f. This process is often called recursive estimation. We can view the 
calculation as actually being composed of two parts: first, the current state distribution is

## [trang 572]

Section 15.2. Inference in Temporal Models 543 
projected forward from t to t + 1; then it is updated using the new evidence 
et+l. This 
two-part process emerges quite simply: 
P(Xt+1 
lel,t+l) = 
P(Xt+l 
lelZt, 
et+l) (dividing up the evidence) 
= 
a 
P(et+l 
IXt+l, 
el,t)P(Xt+l 
(el:t) (using 
Bayes' rule) 
= a 
P(ett1 
IXt+l)P(Xt+l 
lel:t) (by the Markov property of evidence). 
Here and throughout this chapter, a is a normalizing constant used to make probabilities sum 
up to 1. The second term, 
P(Xt+llel,t) represents a one-step prediction of the next state, 
and the first term updates this with the new evidence; notice that 
P(et+l 
lXt+1) is obtainable 
directly from the sensor model. Now we obtain the one-step prediction for the next state by 
conditioning on the current state Xt: 
P(Xt+l 
lel:t+l) = 
a 
P(et+l 
\&+I) 
C 
~(~t+l Ixt, 
el:t)P(xt 
1el:t) 
Xt 
= a 
P(et+l 
 P(X~+L lxt) 
~(xtlel:t) (using the Markov property). (15.3) 
Xt 
Within the summation, the first factor is simply the transition model and the second is the 
current state, distribution. Hence, we have the desired recursive formulation. We can think 
of the filtered estimate 
P(Xt/el,t) as a "message" 
fl:t that is propagated forward along the 
sequence, modified by each transition and updated by each new observation. The process is 
fi:t+l 
= 
a 
 FORWARD(^^:^) 
%+I) 
where FORWARD implements the update described in Equation (15.3). 
When all the state variables are discrete, the time for each update is constant (i.e., inde- 
pendent oft), and the space required is also constant. (The constants depend, of course, on 
the size of the state space and the specific type of the temporal model in question.) The time 
and space requirements for updating must be constant if an agent with limited memory is to 
keep track ofthe current state distribution over an unbounded sequence of observations. 
Let us illustrate the filtering process for two steps in the basic umbrella example. (See 
Figure 15.2.) We assume that our security guard has some prior belief about whether it 
rained on day 0, just before the observation sequence begins. Let's suppose this is 
P(Ro) = 
(0.5,0.5). Mow we process the two observations as follows: 
a On day 1, the umbrella appears, so Ul = true. The prediction from t = 0 to t == 1 is 
P(R1) = 
 C~(~llro)~(ro) 
TO 
= (0.7,0.3) x 0.5 + (0.3,0.7) x 0.5 = (0.5,0.5) , 
and updating it with the evidence for t = 1 gives 
P(RIIzLI) = a 
P(ul(Rl)P(Rl) = a (0.9,0.2) (0.5,0.5) 
= a 
(0.45,O.l) 
% 
(0.818,0.182) . 
On day 2, the umbrella appears, so Uz = true. The prediction from t = 1 to t = 2 is 
P(Ralu1) = 
C 
P(RZJ~I)P(I.~IU~) 
T1 
= (0.7,0.3) x 0.818 + (0.3,0.7) x 0.182 
FZ 
 (0.627,0.373) ,

## [trang 573]

544 Chapter 15. Probabilistic Reasoning over Time 
MIXING TIME 
and updating it with the evidence for t = 2 gives 
P(R21u1, u2) = 
 a!P(u21R2)P(Rzlul) = a 
(0.9,0.2)(0.627,0.373) 
= a! 
 (0.565,0.075) 
G 
(0.883,0.117) . 
Intuitively, the probability of rain increases from day 1 to day 2 because rain persists. Exer- 
cise 15.2(a) asks you to investigate this tendency further. 
The task of prediction can be seen simply as filtering without the addition of new 
evidence. In fact, the filtering process already incorporates a one-step prediction, and it is 
easy to derive the following recursive computation for predicting the state at t + k + 1 from 
a prediction for t + k: 
P(Xt+h+lle~:t) 
= 
x 
P(Xt+k+l 
Ixt+n)P(xt+xlel:i) . (15.4) 
Xttk 
Naturally, this computation involves only the transition model and not the sensor model. 
It is interesting to consider what happens as we try to predict further and further into 
the future. As Exercise 15.2(b) shows, the predicted distribution for rain converges to a 
fixed point (0.5,0.5), after which it remains constant for all time. This is the stationary 
distribution of the Markov process defined by the transition model. (See also page 517.) A 
great deal is known about the properties of such distributions and about the mixing time- 
roughly, the time taken to reach the fixed point. In practical terms, this dooms to failure any 
attempt to predict the actual state for a number of steps that is more than a small fraction of 
the mixing time. The more uncertainty there is in the transition model, the shorter will be the 
mixing time and the more the future is obscured. 
In addition to filtering and prediction, we can use a forward recursion to compute the 
likelihood of the evidence sequence, P(elrt). This is a useful quantity if we want to compare 
different temporal models that might have produced the same evidence sequence; for exam- 
ple, in Section 15.6, we compare different words that might have produced the same sound 
sequence. For this recursion, we use a likelihood message 
ll:t = P(Xt, el,t). It is a simple 
exercise to show that 
&:,+I = 
 FORWARD(&,^, 
%+I) . 
Having computed 
lilt, we obtain the actual likelihood by summing out Xt: 
Smoothing 
As we said earlier, smoothing is the process of computing the distribution over past states 
given evidence up to the present; that is, P(Xk for 1 < k 
 < t. (See Figure 15.3.) This is 
done most conveniently in two parts-the evidence up to k and the evidence from k + 1 to t, 
P(Xklel:t) 
= P(Xk 
(el:k, ek+l:t) 
= 
a P(Xk 
lel:k)P(ek+l:t JXk, 
el:k) (using Bayes' rule) 
= a! P(Xk 
lel:k)P(ek+l:t lXk) (using conditional independence) 
= 
 fl:lcbk+l:t , (15.6)

## [trang 574]

Section 15.2. Inference in Temporal Models 545 
Figure 15.3 Smoothing computes 
P(Xk(el:t), the posterior distribution of the state at 
some past time k given a complete sequence of observations from 1 to t. 
where we have defined a "backward" message 
bk+pt = 
P(ek+l,tlXk), analogous to the for- 
ward message 
flYk. The forward message 
 flzk can be: comlputed by filtering forward from 
1 to k, as given by Equation (15.3). It turns out that the backward message 
bk+pt can be 
computed by a recursive process that runs backwards from t:. 
= 
 P(erz+1 
:t 
~X~+~)P(X~+~ 
1x4 (by conditional independence) 
Xk+l 
= 
 C 
P(er+l 
Ixx+l)p(ek+z:t 
Ix~+I)P(x~+I 
Ixi) , (15.7) 
Xk+l 
where the last step follows by the conditional independence of 
 ek+l and 
ek+zZt, given 
Xktl. 
Of the three factors in this summation, the first and third are obtained directly from the model, 
and the second is the "recursive call." Using the message notation, we have 
where BACKWARD implements the update described in Equation (15.7). As with the forward 
recursion, the time and space needed for each update are constant and thus independent oft. 
We can now see that the two terms in Equation (15.6) can both be computed by recur- 
sions through time, one running forward from 1 to k and using the filtering equation (15.3) 
and the other running backward from t to k+ 1 and using Equation (15.7). Note that the back- 
ward phase is initialized with 
bt+pt = 
P(et+l,t IXt) = 1, where 1 is a vector of ones. (Because 
et+l,t is an empty sequence, the probability of observing it is 1.) 
Let us now apply this algorithm to the umbrella exaimple, computing the smoothed 
estimate for the probability of rain at t = 1, given the umbrella observations on days 1 and 2. 
From Equation (15.6), this is given by 
The first term we already know to be (318, .182), :from the forward filtering process de- 
scribed earlier. The second term can be computed by applying the backward recursion in 
Equation (15.7):

## [trang 575]

546 Chapter 15. Probabilistic Reasoning over Time 
Plugging this into Equation (15.8), we find that the smoothed estimate for rain on day 1 is 
Thus, the smoothed estimate is higher than the filtered estimate (0.818) in this case. This is 
because the umbrella on day 2 makes it more likely to have rained on day 2; in turn, because 
rain tends to persist, that makes it more likely to have rained on day 1. 
Both the forward and backward recursions take a constant amount of time per step; 
hence, the time complexity of smoothing with respect to evidence 
elzt is O(t). This is the 
complexity for smoothing at a particular time step k. If we want to smooth the whole se- 
quence, one obvious method is simply to run the whole smoothing process once for each 
time step to be smoothed. This results in a time complexity of 0(t2). A better approach uses 
a very simple application of dynamic programming to reduce the complexity to O(t). A clue 
appears in the preceding analysis of the umbrella example, where we were able to reuse the 
results of the forward filtering phase. The key to the linear-time algorithm is to record the 
results of forward filtering over the whole sequence. Then we run the backward recursion 
from t down to 1, computing the smoothed estimate at each step k from the computed back- 
ward message 
 bk+pt and the stored forward message 
flZk. The algorithm, aptly called the 
FORWARD- 
BACKWARD 
ALGORITHM forward-backward algorithm, is shown in Figure 15.4. The alert reader will have spotted that the Bayesian network structure shown in Fig- 
ure 15.3 is a polytree in the terminology of Chapter 14. This means that a straightfor- 
ward application of the clustering algorithm also yields a linear-time algorithm that computes 
smoothed estimates for the entire sequence. It is now understood that the forward-backward 
algorithm is in fact a special case of the polytree propagation algorithm used with clustering 
methods (although the two were developed independently). 
function 
FORWARD-BACKWARD(~V, prior) returns a vector of probability distributions 
inputs: ev, a vector of evidence values for steps 1, . . . , t 
prior, the prior distribution on the initial state, P(Xo) 
local variables: fv, a vector of forward messages for steps 0, . . . , t 
b, a representation of the backward message, initially all 1s 
sv, a vector of smoothed estimates for steps 1, . . . , t 
fv[O] +prior 
fori= ltotdo 
fv[i] t 
FORWARD(~V[Z - 11, ev[i]) 
for i = t dowuto 1 do 
sv[i] + 
NORMALIZE(~V[~] X b) 
b c 
 BACKWARD(^, ev[i]) 
return sv 
Figure 15.4 The forward-backward algorithm for computing posterior probabilities of 
a sequence of states given a sequence of observations. The FORWARD and BACKWARD 
operators are defined by Equations (15.3) and (15.7), respectively.

## [trang 576]

Section 15.2. Inference in Temporal Models 547 
The forward-backward algorithm forms the backbone of the computational methods 
employed in many applications that deal with sequences of noisy observations, ranging from 
speech recognition to radar tracking of aircraft. As described, it has two practical drawbacks. 
The first is that its space complexity can be too high for applications where the state space is 
large and the sequences are long. It uses O(l fit) space where /fl is the size of the represen- 
tation of the forward message. The space 
requirement can 
be reduced to 
O(lf1 log t) with a 
concomitant increase in the time complexity by a factor of log t, as shown in Exercise 15.3. In 
some cases (see Section 15.3), a constant-space algorithm can be used with no time penalty. 
The second drawback of the basic algorithm is that i1 needs to be modified to work 
in an online setting where smoothed estimates must be computed for earlier time slices as 
new observations are continuously added to the end of the sequence. The most common 
FIXED-LAG 
SMOOTHING requirement is for fixed-lag smoothing, which requires colnputing the smoothed estimate 
P(Xt-d]el,t) for fixed d. That is, smoothing is done for the time slice d steps behind the 
current time t; as t increases, the smoothing has to 
keep up. Obviously, we can run the 
forward-backward algorithm over the d-step "window" as each new observation is added, 
but this seems inefficient. In Section 15.3, we will see  that fixed-lag smoothing can, in some 
cases, be done in constant time per update, independently of the lag d. 
Pinding the most likely sequence 
Suppose that [true, true, false, true, true] is the umbrlella sequence for the security guard's 
first five days on the job. What is the weather sequence most likely to explain this? Does 
the absence of the umbrella on day 3 mean that it wasn't raining, or did the director forget 
to bring it? If it didn't rain on day 3, perhaps (because weather tends to persist) it didn't 
rain on day 4 either, but the director brought the umbrella just in case. In all, there are 
25 
possible weather sequences we could pick. Is there a way to find the most likely one, short of 
enumerating all of them? 
One approach we could try is the following linear-time procedure: use the smoothing 
algorithm to find the posterior distribution for the weather alt each time step; then construct 
the sequence, using at each step the weather most likely according to the posterior. Such an 
approach should set off alarm bells in the reader's head, because the posteriors computed by 
smoothing are distributions over single time steps, whereas to find the most likely sequence 
we must consider joinl probabilities over all the time steps. The results can in fact be quite 
different. (See Exercise 15.4.) 
There is a linear-time algorithm for finding the most likely sequence, but it requires a 
little more thought. It relies on the same Markov property that yielded efficient algorithms for 
filtering and smoothing. The easiest way to think about the problem is to view each sequence 
as a path through a graph whose nodes are the possible sttxtes at each time step. Such a 
graph is shown for the umbrella world in Figure 15.5(a). Now consider the task of finding 
the most likely path through this graph, where the likelihood of any path is the product of 
the transition probabilities along the path and the 
problabilities of the given observations at 
each state. Let's focus in particular on paths that reach the state 
 Razn5 = true. Because of 
the Markov property, it follows that the most likely path[ to the state Rain5 = true consists of

## [trang 577]

548 Chapter 15. Probabilistic Reasoning over Time 
Rain Rain2 Rain3 Rain4 Rain 
-I--- 
< true 
$1 true true 
bi true $; true ; 
(a) 
false false false false false 
Umbrella true true false true true 
3182 
(b) 
.I818 
Figure 15.5 (a) Possible state sequences for Raint can be viewed as paths through a graph 
of the possible states at each time step. (States are shown as rectangles to avoid confusion 
with nodes in a Bayes net.) (b) Operation of the Viterbi algorithm for the umbrella obser- 
vation sequence [true, true, false, true, true]. For each t, we have shown the values of the 
message 
rnlrt, which gives the probability of the best sequence reaching each state at time t. 
Also, for each state, the bold arrow leading into it indicates its best predecessor as measured 
by the product of the preceding sequence probability and the transition probability. Following 
the bold arrows back from the most likely state in 
rnl:~, gives the most likely sequence. 
the most likely path to some state at time 4 followed by a transition to Rain5 = true; and the 
state at time 4 that will become part of the path to Rain5 = true is whichever maximizes the 
likelihood of that path. In other words, there is a recursive relationship between most likely 
paths to each state xt+l and most likelypaths to each state xt. We can write this relationship 
as an equation connecting the probabilities of the paths: 
max 
P(x1, . . . , xt, Xt+l 
]el:t+l) 
X1 ... Xt 
Equation (15.9) is identical to the filtering equation (15.3) except that 
1. The forward message 
fpt = P(Xt is replaced by the message 
ml:t = max P(x1,. . . , xt-I, 
Xtle1:t) , X1 ... Xt-1 
that is, the probabilities of the most likely path to each state xt; and 
2. the summation over xt in Equation (15.3) is replaced by the maximization over xt in 
Equation (15.9). 
Thus, the algorithm for computing the most likely sequence is similar to filtering: it runs for- 
ward along the sequence, computing the m message at each time step, using Equation (15.9). 
The progress of this computation is shown in Figure 15.5(b). At the end, it will have the 
probability for the most likely sequence reaching each of the final states. One can thus easily 
select the most likely sequence overall (the state outlined in bold). In order to identify the 
actual sequence, as opposed to just computing its probability, the algorithm will also need

## [trang 578]

Section 15.3. Hidden Markov Models 549 
to keep pointers from each state back to the best state that leads to it (shown in bold); the 
sequence is identified by following the pointers back from the best final state. 
VITERBI ALGORITHM The algorithm we have just described is called the Viterbi algorithm, after its inventor. 
Like the filtering algorithm, its complexity is linear in t, the length of the sequence. Un- 
like filtering, however, its space requirement is also linear in t. This is because the Viterbi 
algorithm needs to keep the pointers that identify the best sequence leading to each state. 
The preceding section developed algorithms for temporal 
problabilistic reasoning using a gen- 
eral framework that was independent of the specific 
form of the transition and sensor models. 
In this and the next two sections, we discuss more concrete models and applications that 
illustrate the power of the basic algorithms and in some cases allow further improvements. 
HIDDEN MARKOV 
MODEL We begin with the hidden Markov model, or HMM. An HMM is a temporal prob- 
abilistic model in which the state of the process is described by a single discrete random 
variable. The possible values of the variable are the possible states of the world. The um- 
brella example described in the preceding section is therefore an HMM, since it has just one 
state variable: Raint. Additional state variables can be added 
to a temporal model while stay- 
ing within the HMM framework, but only by combining all the state variables into a single 
"megavariable" whose values are all possible tuples of values of the individual state variables. 
We will see that the restricted structure of HMMs allows for a very simple and elegant matrix 
implementation of all the basic 
 algorithms.3 Section 15.6 shows how HMMs are used for 
speech recognition. 
Simplified matrix algorithms 
With a single, discrete state variable Xt, we can give concrete form to the representations 
of the transition model, the sensor model, and the 
forw<wd and backward messages. Let the 
state variable Xt have values denoted by integers 1, . . . , S, where S is the number of possible 
states. The transition model P(Xt 
IXtPl) becomes an S x S matrix T, where 
'That is, Tij is the probability of a transition from state i to stat(? j. For example, the transition 
matrix for the umbrella world is 
We also put the sensor model in matrix form. In this case, because the value of the evidence 
variable Et is known to be, say, et, we need use only that part of the model specifying the 
probability that et appears. For each time step t, we construct a diagonal matrix Ot whose 
The reader unfamiliar with basic operations on vectors and matrices might wish to consult Appendix A before 
proceeding with this section.

## [trang 579]

550 Chapter 15. Probabilistic Reasoning over Time 
diagonal entries are given by the values P(et lXt = i) and whose other entries are 0. For 
example, on day 1 in the umbrella world, Ul = true, so, from Figure 15.2, we have 
Now, if we use column vectors to represent the forward and backward messages, the compu- 
tations become simple matrix-vector operations. The forward equation (15.3) becomes 
f1:t+1 = 
 0t+1TTfi:t (15.10) 
and the backward equation (15.7) becomes 
bk+l:t 
= 
TOk+lbk+2:t . (15.11) 
From these equations, we can see that the time complexity of the forward-backward algo- 
rithm (Figure 15.4) applied to a sequence of length t is O(s2t), because each step requires 
multiplying an S-element vector by an S x S matrix. The space requirement is O(St), be- 
cause the forward pass stores t vectors of size S. 
Besides providing an elegant description of the filtering and smoothing algorithms for 
HMMs, the matrix formulation reveals opportunities for improved algorithms. The first is 
a simple variation on the forward-backward algorithm that allows smoothing to be carried 
out in constant space, independently of the length of the sequence. The idea is that smooth- 
ing for any particular time slice k requires the simultaneous presence of both the forward and 
backward messages, 
fpk and 
bk+pt, according to Equation (15.6). The forward-backward al- 
gorithm achieves this by storing the fs computed on the forward pass so that they are available 
during the backward pass. Another way to achieve this is with a single pass that propagates 
both f and b in the same direction. For example, the "forward" message f can be propagated 
backwards if we manipulate Equation (15.10) to work in the other direction: 
T -1 -1 
f1:t = a'(T ) 
 Ott1f1:t+l . 
The modified smoothing algorithm works by first running the standard forward pass to com- 
pute 
ft:t (forgetting all the intermediate results) and then running the backward pass for both 
b and f together, using them to compute the smoothed estimate at each step. Since only one 
copy of each message is needed, the storage requirements are constant (i.e. independent oft, 
the length of the sequence). There is one significant restriction on this algorithm: it requires 
that the transition matrix be invertible and that the sensor model have no zeroes-that is, 
every observation is possible in every state. 
A second area in which the matrix formulation reveals an improvement is in online 
smoothing with a fixed lag. The fact that smoothing can be done in constant space suggests 
that there should exist an efficient recursive algorithm for online smoothing-that is, an al- 
gorithm whose time complexity is independent of the length of the lag. Let us suppose that 
the lag is d; that is, we are smoothing at time slice t - d, where the current time is t. By 
Equation (15.6), we need to compute 
af1:t-dbt-d+l:t 
for slice t - d. Then, when a new observation arrives, we need to compute 
a 
f1:t-d+lbt-d+2:t+1

## [trang 580]

Section 15.4. Kalman Filters 55 1 
for slice t - d + 1. How can this be done incrementally? First, we can compute 
fl:t-d+l from 
flzt-d, using the standard filtering process, Equation (15.3). 
Computing the backward message incrementally is more tricky, because there is no sim- 
ple relationship between the old backward message 
bt-d+pt and the new backward message 
bt-d+2:t+l Instead, vve will examine the relationship between the old backward message 
bt-d+pt and the backward message at the front of the sequence, 
bt+lZt. To do this, we apply 
Equation (15.1 1) d times to get 
where the matrix 
 BtPd+pt is the product of the sequence of T and 0 matrices. B can be 
thought of as a "transformation operator" that transforms a later backward message into an 
earlier one. A similar equation holds for the new bachvard messages after the next observa- 
tion arrives: 
bt-d+2:t+1 
 = ( 
 Toi) 
 bt+2:t+l 
= 
Bt-d+2:t+ll . (15.13) 
i = t-d+2 
Examining the product expressions in Equations (1 5.12,) and (1 5.13), we see that they have a 
simple relationship: to get the second product, "divide" the first product by the first element 
TOt-d+l, and multiply by the new last element TOt+,. . In rnatrix language, then, there is a 
simple relationship between the old and new B mat rice;^: 
This equation provides an incremental update for the B matrix, which in turn (through Equa- 
tion (15.13)) allows us to compute the new backward message 
 bt-d+2:t+l The complete 
algorithm, which requires storing and updating f and B, is shown in Figure 15.6. 
Imagine watching a small bird flying through dense jungle foliage at dusk: you glimpse 
brief, intermittent flashes of motion; you try hard to guess wh~ere the bird is and where it will 
appear next so that you don't lose it. Or imagine that you are a World War I1 radar operator 
peering at a faint, wandering blip that appears once every 10 seconds on the screen. Or, going 
back further still, imagine you are Kepler trying to reconst]-uct the motions of the planets 
from a collection of highly inaccurate angular observati~ons taken at irregular and imprecisely 
measured intervals. In all these cases, you are trying to estimate the state (position and 
velocity, for example) of a physical system from noisy observations over time. The problem 
can be formulated as inference in a temporal probabiliity model, where the transition model 
describes the physics of motion and the sensor model describes the measurement process. 
This section examines the special representations and inference algorithms that have been 
developed to solve these sorts of problems; the method we will cover is called Kalman 
KALMAN FILTERING filtering, after its inventor, Rudolf E. Kalman.

## [trang 581]

552 Chapter 15. Probabilistic Reasoning over Time 
function 
FIXED-LAG-SMOOTHING(~~, hmm, d) returns a distribution over 
Xt-d 
inputs: et, the current evidence for time step t 
hmm, a hidden Markov model with S x S transition matrix T 
d, the length of the lag for smoothing 
static: t, the current time, initially 1 
f, a probability distribution, the forward message P(Xt 
(el:t), initially 
P~10~[hmm] 
B, the d-step backward transformation matrix, initially the identity matrix 
et-d,t, double-ended list of evidence from t - d to t, initially empty 
local variables: 
Ot-d, Ot, diagonal matrices containing the sensor model information 
add et to the end of 
 et-dit 
Ot +- diagonal matrix containing P(et lXt) 
if t > d then 
f + 
 FORWARD(^, et) 
remove 
et-d-1 from the beginning of 
 et-d:t 
Ot-d +- diagonal matrix containing 
P(etPd lXt 
-d) 
B + 
o;-~~T-~BTo~ 
else B t BTOt 
ttt+l 
if t 
> d then return 
 NORMALIZE(^ x B1) else return null 
Figure 15.6 An algorithm for smoothing with a fixed time lag of d steps, implemented as 
an online algorithm that outputs the new smoothed estimate given the observation for a new 
time step. 
Clearly, we will need several continuous variables to specify the state of the system. For 
example, the bird's flight might be specified by position (X, Y, 
2) and velocity (x, Y, 2) at 
each point in time. We will also need suitable conditional densities to represent the transition 
and sensor models; as in Chapter 14, we will use linear Gaussian distributions. This means 
that the next state 
Xt+l must be a linear function of the current state Xt, plus some Gaussian 
noise, a condition that turns out to be quite reasonable in practice. Consider, for example, the 
X-coordinate of the bird, ignoring the other coordinates for now. Let the interval between 
observations be A, and let us assume constant velocity; then the position update is given by 
xt+,=xt+xn. 
If we add Gaussian noise then we have a linear Gaussian transition model: 
P(Xt+* = xt+n IXt = xt, 
~t = 
it) = N(xt + xt A, a) (xt+a) . 
The Bayesian network structure for a system with position Xt and velocity is shown in 
Figure 15.7. Note that this is a very specific form of linear Gaussian model; the general form 
will be described later in this section and covers a vast array of applications beyond the simple 
motion examples of the first paragraph. The reader might wish to consult Appendix A for 
some of the mathematical properties of Gaussian distributions; for our immediate purposes, 
MULTIVARIATE 
GAUSSIAN the most important is that a multivariate Gaussian distribution for d variables is specified 
by a d-element mean p and a d x d covariance matrix E.

## [trang 582]

Section 15.4. Kalman Filters 553 
Figure 15.7 Bayesian network structure for a linear dyna~nical system with position Xt, 
velocity 
xt, and position measurement Zt. 
Updating Gaussian distributions 
In Chapter 14, we alluded to a key property of the 
line<ar Gaussian family of distributions: it 
remains closed under the standard Bayesian network operations. Here, we make this claim 
precise in the context of filtering in a temporal probability model. The required properties 
correspond to the two-step filtering calculation in Equation (115.3): 
1. If the current distribution P(Xt 
lelZt) is Gaussian and the transition model 
P(Xt+l lxt) is 
linear Gaussian, then the one-step predicted distribution given by 
is also a Gaussian distribution. 
2. If the predicted distribution 
P(Xt+l 
(elIt) is Gaussian and sensor model 
P(et+l 
lXt+l) is 
linear Gaussian, then, after conditioning on the new evidence, the updated distribution 
is also a Gaussian distribution. 
Thus, the FORWARD operator for Kalman filtering takes a Gaussian forward message fl 
t, 
specified by a mean pt and covariance matrix Xt, and produces a new multivariate Gaussian 
forward message 
fl,t+l, specified by a mean 
pt+~ and covariance matrix So, if we 
start with a Gaussian prior 
fl:o = P(Xo) = 
N(pa, 
XO)? lfilteririg with a linear Gaussian model 
produces a Gaussian state distribution for all time. 
This seems to be a nice, elegant result, but why is it so important? The reason is that, 
except for a few special cases such as this, $filtering with continuous or hybrid (discrete and 
continuous) networks generates state distributions whose representation grows without bound 
over time. This statement is not easy to prove in general, but Exercise 15.5 shows what 
happens for a simple example.

## [trang 583]

554 Chapter 15. Probabilistic Reasoning over Time 
A simple one-dimensional example 
We have said that the FORWARD operator for the Kalman filter maps a Gaussian into a new 
Gaussian. This translates into computing a new mean and covariance matrix from the previ- 
ous mean and covariance matrix. Deriving the update rule in the general (multivariate) case 
requires rather a lot of linear algebra, so we will stick to a very simple univariate case for now; 
later we will give the results for the general case. Even for the univariate case, the calculations 
are somewhat tedious, but we feel that they are worth seeing because the usefulness of the 
Kalman filter is tied so intimately to the mathematical properties of Gaussian distributions. 
The temporal model we will consider describes a random walk of a single continuous 
state variable Xt with a noisy observation Zt. An example might be the "consumer confi- 
dence" index, which can be modeled as undergoing a random Gaussian-distributed change 
each month and is measured by a random consumer survey that also introduces Gaussian 
sampling noise. The prior distribution is assumed to be Gaussian with variance 
002: 
(For simplicity, we will use the same symbol a! for all normalizing constants in this section.) 
The transition model simply adds a Gaussian perturbation of constant variance 
 a: to the 
current state: 
The sensor model then assumes Gaussian noise with variance 
02: 
Now, given the prior P(Xo), we can compute the one-step predicted distribution using Equa- 
tion (15.15): 
00 
J-00 
This integral looks rather complicated. The key to progress is to notice that the exponent is the 
sum of two expressions that are quadratic in xo and hence is itself a quadratic in xo. A simple 
CoMPLET'NGTHE SQUARE trick known as completing the square allows the rewriting of any quadratic ax; + bxo + c 
b2 
as the sum of a squared term a(xo - and a residual term c - 
4a that is independent of 
24. 
xo. The residual term can be taken outside the integral, giving us 
Now the integral is just the integral of a Gaussian over its full range, which is simply 1. Thus, 
we are left with only the residual term from the quadratic.

## [trang 584]

Section 15.4. Kalman Filters 555 
x position 
Figure 15.8 Stages in the Kalman filter update cycle for a random walk with a prior given 
by po = 0.0 and 
go = 1.0, transition noise given by a, = 2.0, sensor noise given by a, = 1.0, 
and a first observation zl = 2.5 (marked on the x-axis). Notice how the prediction P(xl) 
is flattened out, relative to P(xo), by the transition nollse. Notice also that the mean of the 
posterior P(xl lzl) is slightly to the left of the observation zl hecause the mean is a weighted 
average of the prediction and the observation. 
The second key step is to notice that the residual1 term has to be a quadratic in 
XI; in 
fact, after 
simplificatioa, we obtain 
That is, the one-step predicted distribution is a Gaussian with the same mean po and a variance 
equal to the sum of the original variance 
a: and the tiransition variance 02. A momentary 
exercise of intuition reveals that this is intuitively reasonable. 
To complete the update step, we need to condition on Ithe observation at the first time 
step, namely, zl. From Equation (15.16), this is given by 
P(~ll~1) = 
a! 
P(zllxl)P(xl) 
Once again, we combine the exponents and complete th~e square (Exercise 15.6), obtaining 
Thus, after one update cycle, we have a new Gaussian distribution for the state variable. 
From the Gaussian formula in Equation (l5.17), we see that the new mean and standard 
deviation can be calculated from the old mean and standard deviation as follows:

## [trang 585]

556 Chapter 15. Probabilistic Reasoning over Time 
Figure 15.8 shows one update cycle for particular values of the transition and sensor models. 
The preceding pair of equations plays exactly the same role as the general filtering 
equation (15.3) or the HMM filtering equation (15.10). Because of the special nature of 
Gaussian distributions, however, the equations have some interesting additional properties. 
First, we can interpret the calculation for the new mean pt+l as simply a weighted mean of 
the new observation 
zt+l and the old mean pt. If the observation is unreliable, then 
a: is large 
and we pay more attention to the old mean; if the old mean is unreliable 
(a: is large) or the 
process is highly unpredictable 
(a; is large), then we pay more attention to the observation. 
Second, notice that the update for the variance 
a:+, is independent of the observation. We 
can therefore compute in advance what the sequence of variance values will be. Third, the 
sequence of variance values converges quickly to a fixed value that depends only on 
a: and 
02, thereby substantially simplifying the subsequent calculations. (See Exercise 15.7.) 
The general case 
The preceding derivation illustrates the key property of Gaussian distributions that allows 
Kalman filtering to work: the fact that the exponent is a quadratic form. This is true not just 
for the univariate case; the full multivariate Gaussian distribution has the form 
Multiplying out the terms in the exponent makes it clear that the exponent is also a quadratic 
function of the random variables 
xi in x. As in the univariate case, the filtering update pre- 
serves the Gaussian nature of the state distribution. 
Let us first define the general temporal model used with Kalman filtering. Both the tran- 
sition model and the sensor model allow for a linear transformation with additive Gaussian 
noise. Thus, we have 
where F and E, are matrices describing the linear transition model and transition noise co- 
variance and H and x, are the corresponding matrices for the sensor model. Now the update 
equations for the mean and covariance, in their full, hairy horribleness, are 
Pt+l = Fpt + 
Kt+l(~t+l - 
HFpt) 
&+l = (I - 
K~+~)(F'c~F~ + x,) 
where 
Kt+l = 
(F&F~ + 
E,)H~(H(F&F~ + 
x,)H~ + 
X,)-' is called the Kalman gain 
GAIN matrix. Believe it or not, these equations make some intuitive sense. For example, consider 
the update for the mean state estimate p. The term Fp, is the predicted state at t + 1, so 
HFpt is the predicted observation. Therefore, the term zt+l - HFpt represents the error in 
the predicted observation. This is multiplied by 
 Kt+l to correct the predicted state; hence 
&+I is a measure of how seriously to take the new observation relative to the prediction. As 
in Equation (15.18), we also have the property that the variance update is independent of the 
observations. The sequence of values for Et and 
Kt can therefore be computed offline, and 
the actual calculations required during online tracking are quite modest.

## [trang 586]

Section 15.4. Kalman Filters 557 
To illustrate these equations at work, we have applied 'them to the problem of tracking 
an object moving on the X-Y plane. The state variables are X = (X, Y, X, so F, X,, 
H, and X, are 4 x 4 matrices. Figure 15.9(a) shows the tirue trajectory, a series of noisy 
observations, and the trajectory estimated by Kalman filter,~ng, along with the covariances 
indicated by the one-standard-deviation contours. The, filtering process does a good job of 
tracking the actual motion, and, as expected, the variance quickly reaches a fixed point. 
We can also derive equations for smoothing as well as filtering with linear Gaussian 
models. The smoothing results are shown in Figure 15.9(b). Notice how the variance in the 
position estimate is sharply reduced, except at the ends of th~e trajectory (why?), and that the 
estimated trajectory is much smoother. 
2D filtering 
12- 
11- 
10- 
> 9. 
8 - 
2D smoothing 
12r 
.-*- smoothed 
Figure 15.9 (a) Results of Kalman filtering for an object moving on the X-Y plane, 
Applicability of Kalman filtering 
The Kalman filter and its elaborations are used in a vast array of applications. The "classical" 
application is in radar tracking of aircraft and missiles. Relatled applications include acoustic 
tracking of submarines and ground vehicles and visual trachng of vehicles and people. In a 
slightly more esoteric vein, Kalman filters are used to recon~struct particle trajectories from 
bubble-chamber photographs and ocean currents from satellite surface measurements. The 
range of application is much larger than just the tracking of motion: any system characterized 
by continuous state variables and noisy measurements will do. Such systems include pulp 
mills, chemical plants, nuclear reactors, plant ecosystems, and national economies. 
The fact that Kalman filtering can be applied to a system does not mean that the re- 
sults will be valid or useful. The assumptions made-a linear Gaussian transition and sensor 
EXTENDEDKALMAN FILTER (EKF) models-are very strong. The extended Kalman filter (EKF) attempts to overcome nonlin-

## [trang 587]

558 Chapter 15. Probabilistic Reasoning over Time 
(a) (b) 
Figure 15.10 A bird flying toward a tree (top views). (a) A Kalman filter will predict the 
location of the bird using a single Gaussian centered on the obstacle. (b) A more realistic 
model allows for the bird's evasive action, predicting that it will fly to one side or the other. 
earities in the system being modeled. A system is nonlinear if the transition model cannot 
be described as a matrix multiplication of the state vector, as in Equation (15.19). The EKF 
works by modeling the system as locally linear in xt in the region of xt = pt, the mean of the 
current state distribution. This works well for smooth, well-behaved systems and allows the 
tracker to maintain and update a Gaussian state distribution that is a reasonable approximation 
to the true posterior. 
What does it mean for a system to be "unsmooth" or "poorly behaved"? Technically, 
it means that there is significant nonlinearity in system response within the region that is 
"close" (according to the covariance Et) to the current mean pt. To understand this idea 
in nontechnical terms, consider the example of trying to track a bird as it flies through the 
jungle. The bird appears to be heading at high speed straight for a tree trunk. The Kalman 
filter, whether regular or extended, can make only a Gaussian prediction of the location of the 
bird, and the mean of this Gaussian will be centered on the trunk, as shown in Figure 15.10(a). 
A reasonable model of the bird, on the other hand, would predict evasive action to one side or 
the other, as shown in Figure 15.10(b). Such a model is highly nonlinear, because the bird's 
decision varies sharply depending on its precise location relative to the trunk. 
In order to handle examples like these, we clearly need a more expressive language 
for representing the behavior of the system being modeled. Within the control theory com- 
munity, for which problems such as evasive maneuvering by aircraft raise the same kinds of 
KALMAN difficulties, the standard solution is the switching Kalman filter. In this approach, multiple FILTER 
Kalman filters run in parallel, each using a different model of the system-for example, one 
for straight flight, one for sharp left turns, and one for sharp right turns. A weighted sum of 
predictions is used, where the weight depends on how well each filter fits the current data. We

## [trang 588]

Section 15.5. Dynamic Bayesian Networks 559 
will see in the next section that this is simply a special case of the general dynamic Bayesian 
network model, obtained by adding a discrete "maneuver" state variable to the network shown 
in Figure 15.7. Switching Kalman filters are discussed further in Exercise 15.5. 
DYNAMICB*YESiAN NETWORK A dynamic Bayesian network, or DBN, is a Bayesian network that represents a temporal 
probability model of the kind described in Section 15.1. We have already seen examples of 
DBNs: the umbrella network in Figure 15.2 and the Kalman filter network in Figure 15.7. 
In general, each slice of a DBN can have any number of state variables Xt and evidence 
variables Et. For simplicity, we will assume that the varial~les and their links are exactly 
replicated from slice to slice and that the DBN represlents a first-order Markov process, so 
that each variable can have parents only in its own slice or the immediately preceding slice. 
It should be clear that every hidden Markov model can be represented as a DBN with 
a single state variable and a single evidence variable. I[t is also the case that every discrete- 
variable DBN can be represented as an HMM; as explained in Section 15.3, we can combine 
all the state variables in the DEN into a single state variable whose values are all possible tu- 
ples of values of the individual state variables. Now, if every HMM is a DBN and every DBN 
can be translated into an HMM, what's the difference? The difference is that, by decomposing 
the state of a complex system into its constituent variabLes, the DBN is able to take advantage 
of sparseness in the temporal probability model. Suppose, for example, that a DBN has 
20 Boolean state variables, each of which has three parents in the preceding slice. Then the 
DBN transition model has 20 x 
23 = 160 probabilities, whereas the corresponding HMM has 
220 states and therefore 
240, or roughly a trillion, probabilities in the transition matrix. This 
is bad for at least three reasons: first, the HMM itself requires much more space; second, 
the huge transition matrix makes HMM inference much more expensive; and third, the prob- 
lem of learning such a huge number of parameters makes the pure HMM model unsuitable 
for large problems. The relationship between DBNs and HMMs is roughly analogous to the 
relationship between ordinary Bayesian networks and fiull tabulated joint distributions. 
We have already explained that every Kalman filter model can be represented in a 
DBN with continuous variables and linear Gaussian conditional distributions (Figure 15.7). 
It should be clear from the discussion at the end of the preceding section that not every DBN 
can be represented by a Kalman filter model. In a Kalman filter, the current state distribution 
is always a single multivariate Gaussian distribution-that is, a single "bump" in a particular 
location. DBNs, on the other hand, can model arbitrary distributions. For many rcal-world 
applications, this flexibility is essential. Consider, for example, the current location of my 
keys. They might be in my pocket, on the bedside table, on the kitchen counter, or dangling 
from the front door. A single Gaussian bump that included all these places would have to 
allocate significant probability to the keys being in mid-air in the front hall. Aspects of the 
real world such as purposive agents, obstacles, and pockets introduce "nonlinearities" that 
require combinations of discrete and contin~~ous variables in order to get reasonable models.

## [trang 589]

560 Chapter 15. Probabilistic Reasoning over Time 
(a) (b) 
Figure 15.11 (a) Specification of the prior, transition model, and sensor model for the 
umbrella DBN. All subsequent slices are assumed to be copies of slice 1. (b) A simple DBN 
for robot motion in the X-Y plane. 
Constructing DBNs 
To construct a DBN, one must specify three kinds of information: the prior distribution over 
the state variables, P(Xo); the transition model 
P(Xt+l 
lXt); and the sensor model P(Et 
IXt). 
To specify the transition and sensor models, one must also specify the topology of the con- 
nections between successive slices and between the state and evidence variables. Because 
the transition and sensor models are assumed to be stationary-the same for all t-it is most 
convenient simply to specify them for the first slice. For example, the complete DBN speci- 
fication for the umbrella world is given by the three-node network shown in Figure 15.1 1(a). 
From this specification, the complete (semi-infinite) DBN can be constructed as needed by 
copying the first slice. 
Let us now consider a more interesting example: monitoring a battery-powered robot 
moving in the X-Y plane, as introduced in Section 15.1. First, we need state variables, 
which will include both Xt = 
(Kt, &) for position and 
xt = (x~, 
lit) for velocity. We will 
assume some method of measuring position-perhaps a fixed camera or onboard GPS (Global 
Positioning System)-yielding measurements Zt. The position at the next time step depends 
on the current position and velocity, as in the standard Kalman filter model. The velocity at 
the next step depends on the current velocity and the state of the battery. We add Batteryt to 
represent the actual battery charge level, which has as parents the previous battery level and 
the velocity, and we add BMetert, which measures the battery charge level. This gives us the 
basic model shown in Figure 15.1 1 (b). 
It is worth looking in more depth at the nature of the sensor model for BMetert. Let 
us suppose, for simplicity, that both Batteryt and BMetert can take on discrete values 0 
through 5-rather like the battery meter on a typical laptop computer. If the meter is always 
accurate, then the CPT 
P(BMetertlBatteryt) should have probabilities of 1.0 "along the

## [trang 590]

Section 15.5. Dynamic Bayesian Networks 56 1 
diagonal" and probabilities of 0.0 elsewhere. In reality, noise always creeps into measure- 
ments. For continuous measurements, a Gaussian distribution with a small variance might be 
used 
in~tead.~ For our discrete variables, we can approximate a Gaussian using a distribution 
in which the probability of error drops off in the appropriate way, so that the probability of 
GAUSSIANERRoR MODEL a large error is very small. We will use the term Gaussian error model to cover both the 
continuous and discrete versions. 
Anyone with hands-on experience of robotics, computerized process control, or other 
forms of automatic sensing will readily testify to the fact that small amounts of measurement 
noise are often the least of one's problems. Real sensors fail. When a sensor fails, it does 
not necessarily send a signal saying, "Oh, by the way, the data I'm about to send you is a 
load of nonsense." Instead, it simply sends the nonsense. The simplest kind of failure is 
TRANSIENT FAILURE called a transient failure, where the sensor occasionally decides to send some nonsense. For 
example, the battery level sensor might have a habit of sending a zero when someone bumps 
the robot, even if the battery is fully charged. 
Let's see what happens when a transient failure occurs with a Gaussian error model that 
doesn't accommodate such failures. Suppose, for example, that the robot is sitting quietly 
and observes 20 consecutive battery readings of 5. Then the battery meter has a temporary 
seizure and the next reading is 
BMeterzl = 0. What 
will th~e simple Gaussian error model 
lead us to believe about Batteryzl? According to Bayes' rule, the answer depends on both 
the sensor model 
P(BMeterzl = 01 
 Batteryzl) and the prediction 
P(Batteryal 
I 
BMeterl.zo). 
If the probability of a large sensor error is 
significant1.y less likely than the probability of a 
transition to Batterysl = 0, even if the latter is very unlikely, then the posterior distribution 
will assign a high probability to the battery's being empty. A second reading of zero at t = 22 
will make this conclusion almost certain. If the transient failure then disappears and the 
reading returns to 5 from t = 23 onwards, the estimate for the battery level will quickly return 
to 5, as if by magic. This course of events is illustrated in the upper curve of Figure 15.12(a), 
which shows the expected value of Batteryt over time using a discrete Gaussian error model. 
Despite the recovery, there is a time (t = 22) when, the robot is convinced that its battery 
is empty; presumably, then, it should send out a mayday signal and shut down. Alas, its 
oversimplified sensor model has led it astray. How can this be fixed? Consider a familiar 
example from everyday human driving: on sharp curves or steep hills, one's "fuel tank empty" 
warning light sometimes turns on. Rather than looking for the emergency phone, one simply 
recalls that the fuel gauge sometimes gives a very large (error when the fuel is sloshing around 
in the tank. The moral of the story is the following: in order for the system to handle sensor 
failure properly, the sensor model must include the possibility of failure. 
The simplest kind of failure model for a sensor allows a certain probability that the 
sensor will return some completely incorrect value, regardless of the true state of the world. 
For example, if the battery meter fails by returning 0, we might say that 
P(BMetert = 01 Batteryt = 5) = 0.03 , 
which is presumably much larger than the probability a.ssigned by the simple Gaussian error 
Strictly speaking, a Gaussian distribution is problematic because it assigns nonzero probability to large nega- 
tive charge levels. The beta distribution is sometimes a better choice for a variable whose range is restricted.

## [trang 591]

562 Chapter 15. Probabilistic Reasoning over Time 
Figure 15.12 (a) Upper curve: trajectory of the expected value of Battery, for an observa- 
tion sequence consisting of all 5s except for 0s at t = 21 and t = 22, using a simple Gaussian 
error model. Lower curve: trajectory when the observation remains at 0 from t = 21 onwards. 
(b) The same experiment run with the transient failure model. Notice that the transient failure 
is handled well, but the persistent failure results in excessive pessimism. 
4 
 - 
- 
c3- 
% 
h 
$2- 
1. 
0 - 
-1 - 
model. Let's call this the transient failure model. How does it help when we are faced MODEL 
with a reading of O? Provided that the predicted probability of an empty battery, according 
to the readings so far, is much less than 0.03, then the best explanation of the observation 
BMeter21 = 0 is that the sensor has temporarily failed. Intuitively, we can think of the belief 
about the battery level as having a certain amount of "inertia" that helps to overcome tempo- 
rary blips in the meter reading. The upper curve in Figure 15.12(b) shows that the transient 
failure model can handle transient failures without a catastrophic change in beliefs. 
So much for temporary blips. What about a persistent sensor failure? Sadly, failures of 
this kind are all too common. If the sensor returns 20 readings of 5 followed by 20 readings 
of 0, then the transient sensor failure model described in the preceding paragraph will result 
in the robot gradually coming to believe that its battery is empty when in fact it may be that 
the meter has failed. The lower curve in Figure 15.12(b) shows the belief "trajectory" for 
this case. By t = 25-five readings of 0-the robot is convinced that its battery is empty. 
Obviously, we would prefer the robot to believe that its battery meter is broken-if indeed 
this is the more likely event. 
PERSISTENT 
FAILURE MODEL Unsurprisingly, to handle persistent failure, we will need a persistent failure model 
that describes how the sensor behaves under normal conditions and after failure. To do 
this, we need to augment the hidden state of the system with an additional variable, say 
BMBroken, that describes the status of the battery meter. The persistence of failure must be 
PERSISTENCEARC modeled by an arc linking 
BMBrokeno to 
BMBrokenl. This persistence arc has a CPT that 
gives a small probability of failure in any given time step, say 0.001, but specifies that the 
sensor stays broken once it breaks. When the sensor is OK, the sensor model for BMeter is 
identical to the transient failure model; when the sensor is broken, it says BMeter is always 
0, regardless of the actual battery charge. 
15 20 25 30 15 20 25 30 
Time step t Time step 
(4 (b) 
E(Battery, 1...5555005555...) 
5,:=**x===x 
4. 
'7. 
?3- 
B 
Q2- 
1 - 
0. 
E(Battery, 1...5555000000...) 
-1 - 
E(Battery, 1...5555005555...) 
5~:::::*--**~:: : ::: : : 
 1 
7 
x. X-x-X-x--x-W-X-X 
E(Battery, 1...5555000000...)

## [trang 592]

Section 15.5. Dynamic Bayesian Networks 563 
P(BMBroken, 1...5555000000...) 
P(BMBroken, 1...5555005555...) 
20 25 30 
Time step 
Figure 15.13 (a) A DBN fragment showing the sensor status variable required for mod- 
eling persistent failure of the battery sensor. (b) Upper curves: trajectories of the expected 
I value of Batteryt for the "transient failure" and "permanent hilure" observations sequences. 
Lower curves: probability trajectories for BMBroken given the two observation sequences. 
The persistent failure model for the battery sensor is shown in Figure 15.13(a). Its 
performance on the two data sequences (temporary blip and persistent failure) is shown in 
Figure 15.13(b). There are several things to notice about these curves. First, in the case 
of the temporary blip, the probability that the sensor is broken rises significantly after the 
second G reading, but immediately drops back to zero once a 5 is observed. Second, in the 
case of persistent failure, the probability that the sensor is broken rises quickly to almost 1 
and stays there. Finally, once the sensor is known to be broken, the robot can only assume 
that its battery discharges at the "normal" rate, as shown by the gradually descending level of 
E(Batteryt/. . . ). 
So far, we have merely scratched the surface of the problem of representing complex 
processes. The variety of transition models is huge, encornpassing topics as disparate as 
modeling the human endocrine system and modeling multiple vehicles driving on a freeway. 
Sensor modeling is also a vast subfield in itself, but even subtle phenomena, such as sensor 
drift, sudden decalibration, and the effects of exogenous csonditions (such as weather) on 
sensor readings, can be handled by explicit representation within dynamic Bayesian networks. 
Exact inference in DBNs 
Having sketched some ideas for representing complex processes as DBNs, we now turn to the 
question of inference. In a sense, this question has already been answered: dynamic Bayesian 
networks are Bayesian networks, and we already have algorithms for inference in Bayesian 
networks. Given a sequence of observations, one can colnstruct the full Bayesian network rep- 
resentation of a DBN by replicating slices until the network is large enough to accommodate 
UNROLLING the 
observal.ions, as in Figure 15.14. This technique is called unrolling. (Technically, the 
DBN is equivalent to the semi-infinite network obtained by unrolling forever, Slices added

## [trang 593]

564 Chapter 15. Probabilistic Reasoning over Time 
Figure 15.14 Unrolling a dynamic Bayesian network: slices are replicated to accornmo- 
date the observation sequence (shaded nodes). Further slices have no effect on inferences 
within the observation period. 
beyond the last observation have no effect on inferences within the observation period and 
can be omitted.) Once the DBN is unrolled, one can use any of the inference 
algorithms- 
variable elimination, join-tree methods, and so on-described in Chapter 14. 
Unfortunately, a naive application of unrolling would not be particularly efficient. If 
we want to perform filtering or smoothing with a long sequence of observations 
 elzt, the 
unrolled network would require O(t) space and would thus grow without bound as more 
observations were added. Moreover, if we simply run the inference algorithm anew each 
time an observation is added, the inference time per update will also increase as O(t). 
Looking back to Section 15.2, we see that constant time and space per filtering update 
can be achieved if the computation can be done in a recursive fashion. Essentially, the filter- 
ing update in Equation (15.3) works by summing out the state variables of the previous time 
step to get the distribution for the new time step. Summing out variables is exactly what the 
variable elimination (Figure 14.10) algorithm does, and it turns out that running variable 
elimination with the variables in temporal order exactly mimics the operation of the recursive 
filtering update in Equation (15.3). The modified algorithm keeps at most two slices in mem- 
ory at any one time: starting with slice 0, we add slice 1, then sum out slice 0, then add slice 
2, then sum out slice 1, and so on. In this way, we can achieve constant space and time per 
filtering update. (The same performance can be achieved by making suitable modifications to 
the join tree algorithm.) Exercise 15.10 asks you to verify this fact for the umbrella network. 
So much for the good news; now for the bad news: It turns out that the "constant" for 
the per-update time and space complexity is, in almost all cases, exponential in the number 
of state variables. What happens is that, as the variable elimination proceeds, the factors 
grow to include all the state variables (or, more precisely, all those state variables that have 
parents in the previous time slice). The maximum factor size is O(dn+') and the update cost 
is 
O(dn".+2). 
Of course, this is much less than the cost of HMM updating, which is O(dZn), but it 
is still infeasible for large numbers of variables. This grim fact is somewhat hard to accept. 
What it means is that even though we can use DBNs to represent very complex temporal 
processes with many sparsely connected variables, we cannot reason eficiently and exactly 
about those processes. The DBN model itself, which represents the prior joint distribution 
over all the variables, is factorable into its constituent CPTs, but the posterior joint distribu-

## [trang 594]

Section 15.5. Dynamic Bayesian Networks 565 
tion conditioned on arr observation sequence-that is, the forward message-is generally not 
factorable. So far, no one has found a way around this problem, despite the fact that many 
important areas of science and engineering would benefit 
enormously from its solution. Thus, 
we must fall back on approximate methods. 
Approximate inference in DBNs 
Chapter 14 described two approximation algorithms: likelihood weighting (Figure 14.14) 
and Markov chain Monte Carlo (MCMC, Figure 14.15). Of the two, the former is most easily 
adapted to the DBN context. We will see, however, tlhat several improvements are required 
over the standard likelihood weighting algorithm before a practical method emerges. 
Recall that likelihood weighting works by sampling the non-evidence nodes of the net- 
work in topological order, weighting each sample by the likelihood it accords to the observed 
evidence variables. As with the exact algorithms, we: could apply likelihood weighting di- 
rectly to an unrolled DBN, but this would suffer from ithe same problems in terms of increas- 
ing time and space requirements per update as the observation sequence grows. The problem 
is that the standard algorithm runs each sample in turn, all the way through the network. In- 
stead, we can simply run all N samples together through the DBN, one slice at a time. The 
modified algorithm fits the general pattern of filtering algorithms, with the set of N samples 
as the forward message. The first key innovation, then, is to use the samples themselves as 
an approximate representation of the current state distribution. This meets the requirement 
of a "constant" time per update, although the constant depends on the number of samples 
required to maintain a reasonable approximation to the true posterior distribution. There is 
also no need to unroll the DBN, because we need to have in memory only the current slice 
and the next slice. 
In our discussion of likelihood weighting in Chapter 14, we pointed out that the al- 
gorithm's accuracy suffers if the evidence variables are "downstream" from the variables 
being sampled, because in that case the samples are gener,ated without any influence from 
the evidence. Looking at the typical structure of a DBN--say, the umbrella DBN in Fig- 
ure 15.14-we see that indeed the early state variables will be sampled without the benefit of 
the later evidence. In fact, loolung more carefully, we see that none of the state variables has 
any evidence variables among its ancestors! Hence, although the weight of each sample will 
depend on the evidence, the actual set of samples generated will be completely independent 
of the evidence. For example, even if the boss brings in the umbrella every day, the sampling 
process could still hallucinate endless days of sunshine. Wlhat this means in practice is that 
the fraction of samples that remain reasonably close to the actual series of events drops expo- 
nentially with t, the length of the observation sequence; in other words, to maintain a given 
level of accuracy, we need to increase the number of samples exponentially with t. Given that 
a filtering algorithm that works in real time can only use a fixed number of samples, what 
happens in practice is that the error blows up after a very small number of update steps. 
Clearly, we need a better solution. The second1 key innovation is to focus the set of 
samples on the high-probability regions of the state space. This can be done by throwing 
away samples that have very low weight, according to the observations, while multiplying

## [trang 595]

566 Chapter 15. Probabilistic Reasoning over Time 
I 
function PARTICLE-FILTERING(~, N, dbn) returns a set of samples for the next time step 
inputs: e, the new incoming evidence 
N, the number of samples to be maintained 
dbn, a DBN with prior P(Xo), transition model 
P(XIIXo), and sensor model 
P(ElIX1) 
static: S, a vector of samples of size N, initially generated from P(Xo) 
local variables: W, a vector of weights of size N 
for i = 1 to N do 
S[i] t sample from P(X1 
1x0 = S [i]) 
W[i] + 
P(elX1 = S[i]) 
S t 
WEIGHTED-SAMPLE-WITH-REPLACEMENT(N, S, W) 
return S 
Figure 15.15 The particle filtering algorithm implemented as a recursive update op- 
eration with state (the set of samples). Each of the sampling steps involves sam- 
pling the relevant slice variables in topological order, much as in PRIOR-SAMPLE. The 
WEIGHTED-SAMPLE-WITH-REPLACEMENT operation can be implemented to run in O(N) 
expected time. 
those that have high weight. In that way, the population of samples will stay reasonably close 
to reality. If we think of samples as a resource for modeling the posterior distribution, then it 
makes sense to use more samples in regions of the state space where the posterior is higher. 
PARTICLE FILTERING A family of algorithms called particle filtering is designed to do just that. Particle 
filtering works as follows: First, a population of N samples is created by sampling from the 
prior distribution at time 0, P(Xo). Then the update cycle is repeated for each time step: 
Each sample is propagated forward by sampling the next state value xt+l given the 
current value xt for the sample, and using the transition model 
P(Xt+l 
lxt). 
Each sample is weighted by the likelihood it assigns to the new evidence, 
P(et+l 
IX~+~). 
The population is resampled to generate a new population of N samples. Each new 
sample is selected from the current population; the probability that a particular sample 
is selected is proportional to its weight. The new samples are unweighted. 
The algorithm is shown in detail in Figure 15.15, and its operation for the umbrella DBN is 
illustrated in Figure 15.16. 
We can show that this algorithm is consistent-gives the correct probabilities as N tends 
to infinity-by considering what happens during one update cycle. We will assume that the 
sample population starts with a correct representation of the forward message flCt at time t. 
Writing 
N(xtlelit) for the number of samples occupying state xt after observations 
elCt have 
been processed, we therefore have 
N(xt 
le~,t)/N = 
P(xtle~:t) (15.21) 
for large N. Now we propagate each sample forward by sampling the state variables at t $- 1, 
given the values for the sample at t. The number of samples reaching state xt+l from each

## [trang 596]

Section 15.5. Dvnamic Bavesian Networks 567 
Rain, Rain 
,+1 
 Rain,+l Rain,, 
true 
false 
 I::) 
1 
PI 
(a) Propagate (b) Weight (c) Resample 
Figure 15.16 The particle filtering update cycle for the uml~rella DBN with N = 10, show- 
ing the sample populations of each state. (a) At time t, 8 samples indicate Ruin and 2 indicate 
 rain. Each is propagated forward by sampling the next state via the transition model. At 
time t + 1, 6 samples indicate Rain and 4 indicate 1Rain. (b) 
1 Umbrella is observed at 
t + 1. Each sample is weighted by its likelihood for thie obseirvation, as indicated by the size 
of the circles. (c) A new set of 10 samples is generate~d by weighted random selection from 
the current set, resulting in 2 samples that indicate Rain and 8 that indicate -Rain. 
xt is the transition probability times the population of :ut; hence, the total number of samples 
reaching xt+l is 
Now we weight each sample by its likelihood for the evidence at t + 1. A sample in state 
xt+l receives weight 
P(ettl 
lxtil). The total weight o-F the samples in xt+l after seeing et+l 
is therefore 
Now for the resampling step. Since each sample is replicated with probability proportional 
to its weight, the number of samples in state xt+l after 
resar~pling is proportional to the total 
weight in xt+l before resampling: 
= 
nNP(et+~lxt+~) 
C 
~(xt+llxt)~(xtlel:~) (by 15.21) 
Xt 
= 
nlP(et+l 
lxt+l) 
 P(xt+l 
lxt)P(xt 
lel:t) 
Xt 
= 
 P(xt+l 
lel,t+l) (by 15.3). 
Therefore the sample population after one update cycle correctly represents the forward mes- 
sage at time t + 1. 
Particle filtering is consistent, therefore, but is it ~eflcient? In practice, it seems that the 
answer is yes: particle filtering seems to maintain a good approximation to the true posterior 
using a constant number of samples. There are, as yet, no theoretical guarantees; particle

## [trang 597]

568 Chapter 15. Probabilistic Reasoning over Time 
filtering is currently an area of intensive study. Many variants and improvements have been 
proposed, and the set of applications is growing rapidly. Because it is a sampling algorithm, 
particle filtering can be used easily with hybrid and continuous DBNs, allowing it to be 
applied to areas such as tracking complex motion patterns in video (Isard and Blake, 1996) 
and predicting the stock market (de Freitas et al., 2000). 
In this section, we look at one of the most important applications of temporal probabil- 
SPEECH 
RECOGNITION ity models-speech recognition. The task is to identify a sequence of words uttered by 
a speaker, given the acoustic signal. Speech is the dominant modality for communication 
between humans, and reliable speech recognition by machines would be immensely useful. 
Still more useful would be speech understanding-the identification of the meaning of the 
utterance. For this, we must wait until Chapter 22. 
Speech provides our first contact with the raw, unwashed world of real sensor data. 
These data are noisy, quite literally: there can be background noise as well as artifacts intro- 
duced by the digitization process; there is variation in the way that words are pronounced, 
even by the same speaker; different words can sound the same; and so on. For these reasons, 
speech recognition has come to be viewed as a problem of probabilistic inference. 
At the most general level, we can define the probabilistic inference problem as follows. 
Let Words be a random variable ranging over all possible sequences of words that might 
be uttered, and let signal be the observed acoustic signal sequence. Then the most likely 
interpretation of the utterance is the value of Words that maximizes P(words 
I signal). As is 
often the case, applying Bayes' 
 rule is helpful: 
P(words 
I signal) = a 
P(signa1l words) 
P(words) . 
ACOUSTIC MODEL 
 P(signal1 words) is the acoustic model. It describes the sounds of words-that "ceiling" 
begins with a soft "c" and sounds the same as "sealing." (Words that sound the same are 
HOMOPHONES called homophones.) 
 P(words) is known as the language model. It specifies the prior 
probability of each utterance-for example, that "high ceiling" is a much more likely word 
sequence than "high sealing." 
The language models used in speech recognition systems are usually very simple. The 
bigram model that we describe later in this section gives the probability of each word follow- 
ing each other word. The acoustic model is much more complex. At its heart is an important 
PHONOLOGY discovery made in the field of phonology (the study of how language sounds), namely, that all 
PHONES human languages use a limited repertoire of about 40 or 50 sounds, called phones. Roughly 
speaking, a phone is the sound that corresponds to a single vowel or consonant, but there are 
some complications: combinations of letters, such as "th" and "ng" produce single phones, 
and some letters produce different phones in different contexts (e.g., the "a" in rat and rate. 
PHONEME Figure 15.17 lists phones that are used in English with an example of each. A phoneme is the 
smallest unit of sound that has a distinct meaning to speakers of a particular language. For 
example, in English the "t" phone in "stick is the same phoneme as the "t
7
' phone in "tick,"

## [trang 598]

Section 15.6. Speech Recognition 569 
Vowels 
Phone Example 
but in Thai they are distinguishable as two separate phonemes. 
The existence of phones makes it possible to divide th~e acoustic model into two parts. 
PRONUNCIATION The first part deals with pronunciation and specifies, for each word, a probability distribu- 
tion over possible phone sequences. For example, "ceiling" is pronounced [s iy 1 ih ng], or 
sometimes [s iy 1 ix ng], or sometimes even [s iy 1 en]. The phones are not directly ol?servable, 
so, roughly speaking, speech is represented as a hidden Markov model whose state variable 
Xt specifies which phone is being uttered at time t. 
The second part of the acoustic model deals with the way that phones are realized as 
acoustic signals: that is, the evidence variable Et for the hidden Markov model gives the 
observed features of the acoustic signal at time t, and 
.the acoustic model specifies P(Et 
IXt), 
where Xt is the current phone. The model must allow for variations in pitch, speed, and 
SIGNAL PROCESSING volume, and relies on techniques from signal processi~ng to provide signal descriptions that 
are reasonably robust against these kinds of variations. 
The remainder of the section describes the models and algorithms from the bottom 
up, beginning with acoustic signals and phones, then individual words, and finally entire 
sentences. We conclude with a description of how all these models are trained and how well 
the resulting systems work. 
Consonants B-N Consonants P-Z 
Phone Example 
-t Phone Example 
1i~ 
1 
 beat 
[ihl bit 
[ehl bgt 
[=I bgt 
[ah1 but 
[a01 bought 
- 
[owl 
 boat 
[uhl 
 book 
[ey 
1 bajt 
14 
 Bert 
[ayl 
 buy 
[OY I 
 boy 
[axrl ding 
[awl dmn 
[ax] 
 - about 
[ixl rosgs 
[aal 
 cot 
Figure 15.17 The DARPA phonetic alphabet, or ARLPAbelt, listing all the phones used in 
American English. There are several alternative notations, including an International Pho- 
netic Alphabet (IPA), which contains the phones in all Iaown languages. 
[bl 
 - bet 
[chi 
 met 
[dl 
 - debt 
[ fl fat 
[g 
1 
 get 
[hhl hat 
[hvl high 
bhl jet 
- 
[kl 
 - kick 
[ll let 
[ell bottle 
[ml 
 - met 
[em] bottw 
[nl 
 - net 
[en] butt- 
[ngl sing 
[eng] washing 
[PI 
 Pet 
[TI 
 - rat 
[s] 
 - set 
[shl 
 shoe 
Ct I ten 
[th] thick. 
[dhl 
 that 
[dxl butter 
[vl 
 - vet 
[wl 
 - wet 
[\~hl which 
[Y 1 
 - 
yet 
[zl zoo 
[zhl measure 
[-I silence

## [trang 599]

570 Chapter 15. Probabilistic Reasoning over Time 
Speech sounds 
Sound waves are periodic changes in pressure that propagate through the air. Sound can 
be measured by a microphone whose diaphragm is displaced by the pressure changes and 
generates a continuously varying current. An analog-to-digital converter measures the size 
of the current-which corresponds to the amplitude of the sound wave-at discrete intervals 
SAMPLING RATE determined by the sampling rate. For speech, a sampling rate between 8 and 16 kHz (i.e., 8 
to 16,000 times per second) is typical. (High-quality music recordings sample at a rate of 44 
QUANT1zAT'ON FACTOR kHz or more.) The precision of each measurement is determined by the quantization factor; 
speech recognizers typically keep 8 to 12 bits. That means that a low-end system, sampling 
at 8 kHz with 8-bit quantization, would require nearly half a megabyte per minute of speech. 
It would be impractical to construct and manipulate 
P(szgna1Jphone) distributions with so 
much signal information; therefore, we need to develop more concise descriptions of the 
acoustic signal. 
First, we observe that although the sound frequencies in speech may be several kHz, 
the changes in the content of the signal occur much less often, perhaps at no more than 100 
Hz. Therefore, speech systems summarize the properties of the signal over extended intervals 
FRAMES called frames. A frame length of about 10 msecs (i.e., 80 samples at 8 kHz) is short enough to 
ensure that few short-duration phenomena will be smudged out by the summarization process. 
FEATURES Within each frame, we represent what is happening with a vector of features. For example, 
we might want to characterize the amount of energy at each of several frequency ranges. 
Other important features include the overall energy in a frame and the difference from the 
previous frame. Picking out features from a speech signal is like listening to an orchestra 
and saying "here the French horns are playing loudly and the violins are playing softly." 
Figure 15.18 shows the sequence of transformations from the raw sound to a sequence of 
frames. Note that the frames overlap; this prevents us from losing information if an important 
acoustic event just happens to fall on a frame boundary. 
In our example, we have shown frames with just three features. Real systems have tens 
or even hundreds of features. If there are n features and each has, say, 256 possible values, 
then a frame is described by a point in n-dimensional space and there are 
 256n possible 
Analog acoustic signal: 
10 15 38 22 63 24 10 12 73 
Frames with features: 
 I 52 47 82 89 94 11 , 
Figure 15.18 Translating the acoustic signal into a sequence of frames; each frame is 
described by the values of three acoustic features.

## [trang 600]

Section 15.6. Speech Recognition 57 1 
frames. For n 
 > 2 it would be impractical to represeint the distribution 
 P(features1phone) 
as an explicit table, so we need further compression. There alre two possible approaches: 
VECTOR 
QUANTIZATION The method of vector quantization, or VQ, divides the n-dimensional space into, say, 
256 regions labeled C1 through C256. Each frame can 
then be represented with a single 
label rather than a vector of n numbers. Thus, the tabulated distribution P( 
VQlphone) 
has 256 probabilities specified for each phone. Vector quantization is no longer popular 
in large-scale systems. 
Instead of discretizing the feature space, we can use a parameterized continuous distri- 
bution to describe 
P(features1phone). For example, we could use a Gaussian distri- 
bution with a different mean and covariance matrix for each phone. This works well 
if the acoustic realizations of each phone are clusterled in a single region of feature 
space. In practice, the sounds can be spread over several regions, and a mixture of 
Gaussians must be used. A mixture is a weighted sum of k individual distributions, so 
P(features1phone) has k weights, k mean vectors of size n, and k covariance matrices 
of size n2-that is, O(kn2) parameters for each phone. 
Of course, some information is lost in going from the full speech signal to a VQ label or a 
set of mixture parameters. The art of signal processing lies 
:in choosing features and regions 
(or Gaussians) so that the loss of useful information is minimized. A given speech sound 
can be pronounced so many ways: loud or soft, fast or slocv, high pitched or low, against a 
background of silence or of noise, and by any of millions of different speakers, each with 
a different accent and vocal tract. Signal processing hopes 
to eliminate the variations while 
keeping the commonalities that define the 
sound.5 
There are two more refinements we need to make to the simple model we have de- 
scribed so far. The first deals with the temporal stnucture of phones. In normal speech, 
most phones have a duration of 50-100 milliseconds, or 5-110 frames. The probability model 
P(features1phone) is the same for all these frames, whereas most phones have a good deal 
STOP CONSONANTS of internal structure. For example, [t] is one of several stop c:onsonants, in which the flow of 
air is cut off for a short period before a sharp release. Examining the acoustic signal, we find 
that [t] has a silent beginning, a small explosion in the middle, and (usually) a hissing at the 
THREE-STATE PHONE end. This internal structure of phones can be captured by the: three-state phone model; each 
phone has Onset, Mid, and End states, and each state h.as its own distribution over features. 
The second refinement deals with the context in which the phone is uttered. The sound 
of a given phone can be changed by the surrounding 
phones.6 Remember that speech sounds 
are produced by moving the lips, tongue, and jaw and forcing air through the vocal tract. To 
coordinate these complex movements at the rate of five or mlore phones per second, the brain 
initiates action for a second phone before the first is compleited, thereby altering 
one or both 
phones. For example, in pronouncing "sweet" the lips are rounded during the production of 
coART'culnT'oN EFFECTS [s] in anticipation of the following [w]. These 
coarticulatic~n effects are partially captured 
The complementary problem, speaker identification, eliminates the commonalities and keeps the individual 
differences, and then tries to match the differences to models of individual speakers. 
In this sense, the "phone model" of speech should be thought of as a useful approximation rather than an 
immutable law.

## [trang 601]

572 Chapter 15. Probabilistic Reasoning over Time 
TRIPHONE by the triphone model, in which the acoustic model for each phone is allowed to depend on 
the preceding and succeeding phones. Thus, the [w] in "sweet is written [w(s,iy)], i.e., [w] 
with left-context [s] and right-context [iy]. 
The combined effect of the three-state and triphone models is to increase the number of 
possible states of the temporal process from n phones in the original phone alphabet (n 
E 50 
for the ARPAbet) to 3n3. Experience shows that the improved accuracy more than offsets the 
extra expense in terms of inference and learning. 
Words 
We can think of each word as specifying a distinct probability distribution 
P(Xl,t(word), 
where Xi specifies the phone state in the ith frame. Typically, we separate this distribution 
into two parts. The pronunciation model gives a distribution over phone sequences (ignoring 
metric time and frames), while the phone model describes how a phone maps into a sequence 
of frames. 
Consider the word "tomato." According to Gershwin (1937), you say [t ow m ey t ow] 
and I say [t ow m aa t ow]. The top of Figure 15.19 shows a transition model that provides 
for this variation. There are only two possible paths through the model, one corresponding to 
the phone sequence [t ow m ey t ow] and the other to [t ow m aa t ow]. The probability of a 
path is the product of the probabilities on the arcs that make up the path: 
The second source of phonetic variation is coarticulation. For example, the [t] phone is 
produced with the tongue at the top of the mouth, whereas the [ow] has the tongue near the 
bottom. When spoken quickly, the tongue often goes to an intermediate position, and we 
get [t ah] rather than [t ow]. The bottom half of Figure 15.19 gives a more complicated 
pronunciation model for "tomato" that takes this coarticulation effect into account. In this 
model, there are four distinct paths, and we have 
P( [towmeytow] 
I "tomato") = P( [towmaatow] 
I "tomato") = 0.1 , 
P([tahmeytow] 
I"tomato") = 
P([tahmaatow] 
IGtomato") = 0.4 . 
Similar models can be constructed for every word we want to be able to recognize. 
The model for a three-state phone is shown as a state transition diagram in Figure 15.20. 
The model is for a particular phone, [m], but all phones will have models with similar topol- 
ogy. For each phone state, we show the associated acoustic model, assuming that the signal is 
represented by a VQ label. For example, the model asserts that P(Et = C1 
I Xt = 
[m]o,,,t) = 
0.5. Notice the self-loops in the figure; for instance, the 
[mIMid state persists with probability 
0.9, which means that the 
[mIMid state has an expected duration of 10 frames. In the model 
we have, the duration of each phone is independent of the duration of other phones; a more 
sophisticated model could distinguish between fast and slow speech. 
We can construct similar models for each phone, possibly depending on the triphone 
context. Each word model, when combined with the phone models, gives a complete spec- 
ification of an HMM. The model specifies the transition probabilities between phone states 
from frame to frame, as well as the acoustic feature probabilities for each phone state.

## [trang 602]

Section 15.6. Speech Recognition 573 
(a) Word model with dialect variation: 
(b) Word model with coarticulation and dialect variations 
Figure 15.19 Two pronunciation models of the word "tomato." Each model is shown as 
a transition diagram with states as circles and arrows showing allowed transitions with their 
associated probabilities. (a) A model allowing for dialect differences. The 0.5 numbers are 
estimates based on the two authors' preferred 
pronunci;ations. (b) A model with a coarticula- 
tion effect on the first vowel, allowing either the [ow] 
or the [,ah] phone. 
Phone HMM for [m]: 
Output probabilities for the pho~ne HMM: 
Onset: Mid: End: 
C1: 0.5 C3: 0.2 C4: 
0.1 
c2: 0.2 
 c4: 0.7 
 c6: 0.5 
C3:0.3 C5:0.1 
 C7:0.4 
Figure 15.20 An HMM for the three-state phone [m]. Each state has several possible 
outputs, each with its own probability. The VQ labels C1 through C7 are arbitrary.

## [trang 603]

574 Chapter 15. Probabilistic Reasoning over Time 
ISOLATED WORDS If we want to recognized isolated words-that is, words spoken without any surround- 
ing context and with clear boundaries-then we need to find the word that maximizes 
P(w~rdle~,~) = a 
P(el:tjword)P(word) . 
The prior probability P(word) can be obtained from actual text data. 
 P(elZt 
1 word) is the 
likelihood of the sequence of acoustic features according to the word model. Section 15.2 
covered the computation of such likelihoods; in particular, Equation (15.5) gives a simple 
recursive computation whose cost is linear in t and in the number of states of the Markov 
chain. To find the most likely word, we can perform this calculation for each possible word 
model, multiply by the prior, and select the best word accordingly. 
Sentences 
To have a conversation with a human, a machine needs to be able to recognize continuous 
CONTINUOUS 
SPEECH speech rather than just isolated words. One might think that continuous speech is nothing 
more than a sequence of words, to each of which we can apply the algorithm from the previous 
section. This approach fails for two reasons. First, we have already seen (page 547) that the 
sequence of most likely words is not the most likely sequence of words. For example, in the 
movie Take the Money and Run, a bank teller interprets Woody Allen's sloppily written hold- 
up note as saying "I have a gub." A good language model would suggest "I have a gun" as a 
much more likely sequence, even though the last word looks more like "gub" than "gun." The 
SEGMENTATION second issue we must face with continuous speech is segmentation-the problem of deciding 
where one word ends and the next begins. Anyone who has tried to learn a foreign language 
will appreciate this problem: at first all the words seem to run together. Gradually, one learns 
to pick out words from the jumble of sounds. In this case, first impressions are correct; a 
spectrographic analysis shows that in fluent speech, the words really do run together with no 
silence between them. We learn to identify word boundaries despite the lack of silence. 
Let us begin with the language model, whose job in speech recognition is to specify 
the probability of each possible sequence of words. Using the notation wl 
- . . w, to denote a 
string of n words and wi to denote the ith word of the string, we can write an expression for 
the probability of a string with the use of the chain rule as 
 follow^:^ 
P(w, . . . w,) = P(wl) 
P(w21w1) 
P(w31w1w2) . . . 
P(w,Iwl . . . 
w,-~) 
= 
ne1 
~(~~l~~ . . . . 
Most of these terms are quite complex and difficult to estimate or compute. Fortunately, we 
can approximate this formula with something simpler and still capture a large part of the 
BIGRAM language model. One simple, popular, and effective approach is the bigram model. This 
model approximates P(w, 
1 wl . . . 
wi-l) with P(wi 
l~i-~). In other words, it makes a first- 
order Markov assumption for word sequences. 
A big advantage of the bigram model is that it is easy to train the model by counting 
the number of times each word pair occurs in a representative corpus of strings and using the 
Strictly speaking, the probability of a word sequence depends strongly on the context of the utterance; for 
example, "I have a gun" is much more common on notes passed to a bank teller than it is in, say, the Wall Street 
Journal. Few speech recognizers handle context, other than by training a special-purpose language model for a 
particular task.

## [trang 604]

Section 15.6. S~eech Recognition 575 
Word 
the 
on 
of 
to 
is 
model 
agent 
idea 
Unigram 
count 
Previous words 
I Figure 15.21 A partial table of unigrarn and bigram counts for the words in this book. 
model 
28 
0 
88 
9 
47 
6 
0 
0 
of 
3833 1 
0 
0 
3 
8 
10 
I 0 
1 "The" is the most common single word with a count of 33,508 (out of 513,893 total words). 
agent 
24 
6 
7 
82 
127 
4 
36 
0 
/ The bigrarn "of the" is the most common, at 3,833. Some counts are higher than expected 
in 
24'79 0 
0 
4 
6 
1 
3 
0 
(e.g. 4 for "on is") because the bigram counts ignore ]punctuation: one sentence might end 
with "on" and the next begin with "is." 
counts to estimate the probabilities. For example, if "at' appears 10,000 times in the training 
corpus and it is followed by "gun" 37 times, then 
~l(~un,~a,-l) = 
37/10,000, where by 
P we mean the estimated probability. After such training one would expect "I have" and 
"a gun" to have high estimated probabilities, while "I has" and "an gun" would have low 
probabilities. Figure 15.21 shows some bigram counts derived from the words in this book. 
TRIGRAM It is possible to go to a trigram model that provi~des values for 
P(W,~W,-~W,-~). This 
is a more powerful language model, capable of judging that "ate 
;a banana" is more likely than 
"ate a bandanna." For trigram models and to a lesser extent for bigram and unigram models, 
there is a problem with counts of zero: We wouldn't want to say that a combination of words 
is impossible just because they didn't happen to appear in the training corpus. The process 
of smoothing gives a small non-zero probability to such 
 clombinations. It is discussed on 
page 835. 
Bigram or trigram models are not as sophisticated as some of the grammar models we 
will see in Chapters 22 and 23, but they account for lolcal context-sensitive effects better and 
manage to capture some local syntax. For example, the fact that the word pairs ''I has" and 
"man have" get low scores is reflective of subject-verb agreement. The problem is that these 
relationships can be detected only locally: "the man have" gets a low score, but "the man 
with the yellow hat have" is not penalized. 
Now we consider how to combine the language model with the word models, so that we 
can handle word sequences properly. We'll assume a bigranl language model for simplicity. 
With such a model, we can combine all the word models ('which are composed in turn of 
pronunciation models and phone models) into one large HPidM model. A state in a single- 
word HMM is a frame labeled by the current phone anid phone state (for example, 
[m]o,,,t); 
a state in a continuous-speech HMM is also labeled with a word, as in 
 [m]EzF. If each 
word has an average of p three-state phones in its pronunciation model, and there are W 
is 
832 33 
29 
450 
1 
0 
3 
0 
on 
944 2 
1 
21 
4 
1 
2 
0 
to from 
13:r 
0 
4 
2 
14. 
3 
0 0

## [trang 605]

576 Chapter 15. Probabilistic Reasoning over Time 
words, then the continuous-speech HMM has 3pW states. Transitions can occur between 
phone states within a given phone, between phones in a given word, and between the final 
state of one word and the initial state of another. The transitions between words occur with 
probabilities specified by the bigram model. 
Once we have constructed the combined HMM, we can use it to analyze the continuous 
speech signal. In particular, the Viterbi algorithm embodied in Equation (15.9) can be used 
to find the most likely state sequence. From this state sequence, we can then extract a word 
sequence simply by reading the word labels from the states. Thus, the Viterbi algorithm 
solves the word segmentation problem by using dynamic programming to consider (in effect) 
all possible word sequences and word boundaries simultaneously. 
Notice that we didn't say "we can extract the most likely word sequence." The most 
likely word sequence is not necessarily the one that contains the most likely state sequence. 
This is because the probability of a word sequence is the sum of the probabilities over all pos- 
sible state sequences consistent with that word sequence. Comparing two word sequences, 
say, "a back and "aback," it might be that case that there are ten alternative state sequences 
for "a back," each with probability 0.03, but just one state sequence for "aback," with proba- 
bility 0.20. Viterbi chooses "aback," but "a back" is actually more likely. 
In practice, this difficulty is not life-threatening, but it is serious enough that other 
A* DECODER approaches have been tried. The most common is the A* decoder, which makes ingenious 
use of A* search (see Chapter 4) to find the most likely word sequence. The idea is to view 
each word sequence as a path through a graph whose nodes are labeled with words. The 
successors of a node are all the words that can come next; thus, the graph for all sentences of 
length n or less has n layers, each of width at most W, where W is the number of possible 
words. With a bigram model, the cost g(wl, w2) of an arc between nodes labeled wl to w2 is 
given by -log 
P(wzJwl); in this way, the total path cost of a sequence is 
n n 
Cost(wl 
- . . w,) 
= 
C 
- log P(wi 
1 
 w,-~) 
= 
- 
log 
n P(w~ 
wi-1) . 
i=l i=l 
With this definition of path cost, finding the shortest path is exactly equivalent to finding the 
most likely word sequence. For the process to be efficient, we also need a good heuristic 
h(wi) to estimate the cost of completing the word sequence. Obviously, this has something 
to do with how much of the speech signal is not yet covered by the words on the current path. 
As yet, no especially interesting heuristics have been devised for this problem. 
Building a speech recognizer 
The quality of a speech recognition system depends on the quality of all of its 
components- 
the language model, the word pronunciation models, the phone models, and the signal pro- 
cessing algorithms used to extract spectral features from the acoustic signal. We have dis- 
cussed how the language model can be constructed, and we leave the details of signal process- 
ing to other textbooks. We are left with the pronunciation and phone models. The structure of 
the pronunciation models-such as the tomato models in Figure 15.19-is usually developed 
by hand. Large pronunciation dictionaries are now available for English and other languages, 
although their accuracy varies greatly. The structure of the three-state phone models is the

## [trang 606]

Section 15.6. Speech Recognition 577 
same for a11 phones, as shown in Figure 15.20. That leaves the probabilities themselves. 
How are these to be obtained, given that the models c~ould require hundreds of thousands or 
millions of parameters? 
The only plausible method is to learn the models from actual speech data, of which there 
is certainly no shortage. The next question is how to clo the learning. We give the answer in 
full in Chapter 20, but we can present the main ideas here. Consider the bigram language 
model; we explained how to learn it by looking at frequencies of word pairs in actual text. 
Can we do the same for, say, phone transition probabilities in the pronunciation model? The 
answer is yes, but only if someone goes to the trouble of annotating every occurrence of each 
word with the right phone sequence. This is a difficult and error-prone task, but it has been 
carried out for some standard data sets containing several hours of speech. If we know the 
phone sequences, we can estimate transition probabilities for the pronunciation models from 
frequencies of phone pairs. Similarly, if we are given the phone state for each frame-an even 
more excruciating manual labeling task-then we can estimate transition 
probabililies for the 
phone models. Given the phone state and the acoustic features in each frame, we can also 
estimate the acoustic model, either directly from 
frequenci~es (for VQ models) or by using 
statistical fitting methods (for mixture-of-Gaussian maldels; :see Chapter 20). 
The cost and rarity of hand-labeled data, and the fact that the available hand-labeled data 
sets might not represent the kinds of speakers and acou,stic conditions found in a new recogni- 
tion context, could doom this approach to failure. 
Forrfimately, the expectation-maximization 
or EM algorithm learns HMM transition and sensor models without the need for labeled data. 
Estimates derived from hand-labeled data can be used to initialize the models; after that, EM 
takes over and trains the models for the task at hand. The idea is simple: given an HMM and 
an observation sequence, we can use the smoothing algorithms from Sections 15.2 and 15.3 
to compute the probability of each state at each time step and. by a simple extension, the prob- 
ability of each state-state pair at consecutive time steps. These probabilities can be viewed 
as uncertain labels. From the uncertain labels, we can estlmate new transition and sensor 
probabilities, and the EM procedure repeats. The method is guaranteed to increase the fit 
between model and data on each iteration, and it generally converges to a much better set of 
parameter values than those provided by the initial, hand-labeled estimates. 
State-of-the-art speech systems use enormous dalta 
sets and massive computational re- 
sources to train their models. For isolated word recognition under good acoustic conditions 
(no background noise or reverberation) with a 
 vocablulary of a few thousand words and a 
single speaker, accuracy can be over 99%. For unrestricted continuous speech with a va- 
riety of speakers, 60-80% accuracy is common, even with good acoustic conditions. With 
background noise and telephone transmission, accuracy degrades further. Although fielded 
systems have improved continuously for decades, there is still room for many new ideas.

## [trang 607]

578 Chapter 15. Probabilistic Reasoning over Time 
This chapter has addressed the general problem of representing and reasoning about proba- 
bilistic temporal processes. The main points are as follows: 
The changing state of the world is handled by using a set of random variables to repre- 
sent the state at each point in time. 
Representations can be designed to satisfy the Markov property, so that the future 
is independent of the past given the present. Combined with the assumption that the 
process is stationary-that is, the dynamics do not change over time-this greatly 
simplifies the representation. 
A temporal probability model can be thought of as containing a transition model de- 
scribing the evolution and a sensor model describing the observation process. 
The principal inference tasks in temporal models are filtering, prediction, smooth- 
ing, and computing the most likely explanation. Each of these can be achieved using 
simple, recursive algorithms whose runtime is linear in the length of the sequence. 
Three families of temporal models were studied in more depth: hidden Markov mod- 
els, Kalman filters, and dynamic Bayesian networks (which include the other two as 
special cases). 
Speech recognition and tracking are two important applications for temporal proba- 
bility models. 
Unless special assumptions are made, as in Kalman filters, exact inference with many 
state variables appears to be intractable. In practice, the particle filtering algorithm 
seems to be an effective approximation algorithm. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
Many of the basic ideas for estimating the state of dynamical systems came from the math- 
ematician C. F. Gauss (1809), who formulated a deterministic least-squares algorithm for 
the problem of estimating orbits from astronomical observations. The Russian mathemati- 
cian A. A. Markov (1913) developed what was later called the Markov assumption in his 
analysis of stochastic processes; he estimated a first-order Markov chain on letters from the 
text of Eugene Onegin. Significant classified work on filtering was done during World War 
I1 by Wiener (1942) for continuous-time processes and by Kolmogorov (1941) for discrete- 
time processes. Although this work led to important technological developments over the 
next 20 years, its use of a frequency-domain representation made many calculations quite 
cumbersome. Direct state-space modeling of the stochastic process turned out to be sim- 
pler, as shown by Swerling (1959) and Kalman (1960). The latter paper introduced what is 
now known as the Kalman filter for forward inference in linear systems with Gaussian noise. 
Important results on smoothing were derived by Rauch et al. (1965), and the impressively 
named Rauch-Tung-Striebel smoother is still a standard technique today. Many early results

## [trang 608]

Section 15.7. Summary 579 
are gathered in Gelb (1974). Bar-Shalom and Fortmann (1'988) give a more modern treat- 
ment with a Bayesian flavor, as well as many references to the vast literature on the subject. 
Chatfield (1989) covers the "classical7' approach to time series analysis. 
In many applications of Kalman filtering, one must deal not only with uncertain sens- 
ing and dynamics, but also with uncertain identity; thal. is, if there are multiple objects being 
monitored, the system must determine which observations viere generated by which objects 
DATAASSOCIATION before it can update each of the state estimates. This is the problem of data association (Bar- 
Shalom and Fortmann, 1988; Bar-Shalom, 1992). With n observations and n tracks (a fairly 
benign case), there are n! possible assignments of observations to tracks; a proper probabilis- 
tic treatment must take, all of them into account, and this car1 be shown to be NP-hard (Cox, 
1993; Cox and Hingorani, 1994). Polynomial-time approximation methods based on MCMC 
appear to work well in practice (Pasula et al., 1999). It is interesting to note that the data asso- 
ciation problem is an instance of probabilistic inference in a first-order language; unlike most 
probabilistic inference problems, which are purely 
prlopositional, data association involves 
objects as well as the identity relation. It is therefore intimately connected to the first-order 
probabilistic languages that were mentioned in Chapteir 14. Recent work has shown that rea- 
soning about identity in general, and data association in particular, can be carried out within 
the first-order probabilistic framework (Pasula and Russell, 2001). 
The hidden Markov model and associated algorithms for inference and learning, includ- 
ing the forward-backward algorithm, were developed by Baum and Petrie (1966). Similar 
ideas also appeared independently in the Kalman filtering community (Rauch et al., 1965). 
The forward-backward algorithm was one of the main precursors of the general formulation 
of the EM algorithm (Dempster et al., 1977); see also Chapter 20. Constant-space smooth- 
ing appears in Binder et al. (1997b), as does the divide-and-conquer algorithm developed in 
Exercise 15.3. 
Dynamic Bayesian networks (DBNs) can be viewed as a sparse encoding of a Markov 
process and were first used in A1 by Dean and Kanazawa (1989b), Nicholson (1992), and 
Kjaerulff (1992). The last work includes a generic exlension to the HUGIN belief net system 
to provide the necessary facilities for dynamic Bayesian network generation and compila- 
tion. Dynamic Bayesian networks have become popular for modeling a variety of complex 
motion processes in computer vision (Huang et al., 1994; [ntille and Bobick, 1999). The 
link between HMMs and DBNs, and between the forward-backward algorithm and Bayesian 
network propagation, was made explicitly by Smyth et al. (1997). A further unification with 
Kalman filters (and other statistical models) appears in Roweis and Ghahramani (1999). 
The particle filtering algorithm described in Section 151.5 has a particularly interesting 
history. The first sampling algorithms for filtering were developed in the control theory com- 
munity by Handschin and Mayne (1969), and the resampling idea that is the core of particle 
filtering appeared in a Russian control journal (Zaritskji et al., 1975). It was later reinvented 
in statistics as sequential importance-sampling 
resampling, or SIR (Rubin, 1988; Liu and 
Chen, 1998), in control theory as particle filtering (Gordon et al., 1993; Gordon, 1994), in 
A1 as survival of the fittest (Kanazawa et al., 1995). (and in computer vision as condensa- 
tion (Isard and Blake, 1996). The paper by Kanazawa et al. (1995) includes an improvement 
called evidence reversal whereby the state at time t + 1 is sampled conditional on both the

## [trang 609]

580 Chapter 15. Probabilistic Reasoning over Time 
state at time t and the evidence at time t + 1. This allows the evidence to influence sample 
generation directly and was proved by Doucet (1997) to reduce the approximation error. 
Other methods for approximate filtering include the decayed MCMC algorithm (Marthi 
et al., 2002) and the factored approximation method of Boyen et al. (1999). Both of these 
methods have the important property that the approximation error does not diverge over 
time. Variational techniques (see Chapter 14) have also been developed for temporal models. 
Ghahramani and Jordan (1997) discuss an approximation algorithm for the factorial HMM, 
a DBN in which two or more independently evolving Markov chains are linked by a shared 
observation stream. Jordan et al. (1998) cover a number of other applications. Properties of 
mixing times are discussed by Pak (2001) and by (Luby and Vigoda, 1999). 
The prehistory of speech recognition began in the 1920s with Radio Rex, a voice- 
activated toy dog. Rex jumped in response to sound frequencies near 500 Hz, which cor- 
responds to the [eh] vowel in "Rex!" Somewhat more serious work began after World War 
11. At AT&T Bell Labs, a system was built for recognizing isolated digits (Davis et al., 1952) 
by means of simple pattern matching of acoustic features. Phone transition probabilities 
were first used in a system built at University College, London, by Fry (1959) and Denes 
(1959). Starting in 1971, the Defense Advanced Research Projects Agency (DARPA) of the 
United States Department of Defense funded four competing five-year projects to develop 
high-performance speech recognition systems. The winner, and the only system to meet the 
goal of 90% accuracy with a 1000-word vocabulary, was the HARPY system at CMU (Low- 
erre, 1976; Lowerre and Reddy, 
 1980).~ The final version of HARPY was derived from a 
system called DRAGON built by CMU graduate student James Baker (1975); DRAGON was 
the first to use HMMs for speech. Almost simultaneously, Jelinek (1976) at IBM had de- 
veloped another HMM-based system. From that point onwards, probabilistic methods in 
general, and HMMs in particular, came to dominate speech recognition research and devel- 
opment. Recent years have been characterized by incremental progress, larger data sets and 
models, and more rigorous competitions on more realistic speech tasks. Some researchers 
have explored the possibility of using DBNs instead of HMMs for speech, with the aim of 
using the greater expressive power of DBNs to capture more of the complex hidden state of 
the speech apparatus (Zweig and Russell, 1998; Richardson et al., 2000). 
Several good textbooks on speech recognition are available (Rabiner and Juang, 1993; 
Jelinek, 1997; Gold and Morgan, 2000; Huang et al., 2001). Waibel and Lee (1990) collect 
important papers in the area, including some tutorial ones. The presentation in this chapter 
drew on the survey by Kay, Gawron, and Norvig (1994) and on the textbook by Jurafsky and 
Martin (2000). Speech recognition research is published in Computer Speech and Language, 
Speech Communications, and the IEEE Transactions on Acoustics, Speech, and Signal Pro- 
cessing and at the DARPA Workshops on Speech and Natural Language Processing and the 
Eurospeech, ICSLP, and ASRU conferences. 
The second-ranked system in the competition, HEARSAY-I1 (Erman et al., 1980), had a great deal of influence 
on other branches of 
A1 research because of its use of the blackboard architecture. It was a rule-based expert 
system with a number of more or less independent, modular knowledge sources that communicated via a common 
blackboard from which they could write and read. Blackboard systems are the foundation of modern user 
interface architectures.

## [trang 610]

Section 15.7. Summary 
 -- 581 
15.1 Show that any second-order Markov process can be rewritten as a first-order Markov 
process with an augmented set of state variables. Can this always be done parsimoniously; 
that is, without increasing the number of parameters needed to specify the transition model? 
15.2 In this exercise, we examine what happens to the probabilities in the umbrella world 
in the limit of long time sequences. 
a. Suppose we observe an unending sequence of days on which the umbrella appears. 
Show that, as the days go by, the probability of rain on the current day increases mono- 
tonically towards a fixed point. Calculate this fixed point. 
b. Now consider forecasting further and further into the future, given just the first two 
umbrella observations. First, compute the probability 
P(r2+k\~l, u2) for lc = 1 . . .20 
and plot the results. You should see that the probability converges towards a fixed point. 
Calculate the exact value of this fixed point. 
15.3 This exercise develops a space-efficient variant of the forward-backward algorithm 
described in Figure 15.4. We wish to compute 
P(Xklel,t) for lc = 1, . . . , t. This will be done 
with a divide-and-conquer approach. 
a. Suppose, for simplicity, that t is odd, and let the halfway point be h = (t + 1)/2. Show 
that P(Xk can be computed for 
I; = 1, . . . , h given just the initial forward message 
fpo, the backward message 
bh+pt, and the evidence el:,;. 
b. Show a similar result for the second half of the sequence. 
c. Given the results of (a) and (b), a recursive divide-and-conquer algorithm can be con- 
structed by first running forward along the sequence and then backwards from the end, 
storing just the required messages at the middle 
,and thie ends. Then the algorithm is 
called on each half. Write out the algorithm in detail. 
d. Compute the time and space complexity of the algorithm as a function oft, the length of 
the sequence. How does this change if we divide the input into more than two pieces? 
15.4 On page 547, we outlined a flawed procedure for finding the most likely state sequence, 
given an observation sequence. The procedure involves finding the most likely state at each 
time step, using smoothing, and returning the sequence   compose dl of these states. Show that, 
for some temporal probability models and observation sequei~ces, this procedure returns an 
impossible state sequence (i.e., the posterior probability of the: sequence is zero). 
15.5 Often, we wish to monitor a continuous-state system whose behavior switches unpre- 
dictably among a set of k distinct "modes." For example:, an aircraft trying to evade a missile 
can execute a series of distinct maneuvers that the missile may attempt to track. A Bayesian 
network representation of such a switching Kalman filter model is shown in Figure 15.22.

## [trang 611]

582 Chapter 15. Probabilistic Reasoning over Time 
Figure 15.22 A Bayesian network representation of a switching Kalman filter. The 
switching variable 
 St is a discrete state variable whose value determines the transition 
model for the continuous state variables Xt. For any discrete state i, the transition model 
P(Xt+l (Xt , 
St = i) is a linear Gaussian model, just as in a regular Kalman filter. The tran- 
sition model for the discrete state, 
P(St+l ISt), can be thought of as a matrix, as in a hidden 
Markov model. 
a. Suppose that the discrete state St has k possible values and that the prior continuous 
state estimate P(Xo) is a multivariate Gaussian distribution. Show that the prediction 
P(X1) is a mixture of Gaussians-that is, a weighted sum of Gaussians such that the 
weights sum to 1. 
b. Show that if the current continuous state estimate 
P(Xt(el,t) is a mixture of m Gaus- 
sian~, then in the general case the updated state estimate 
P(Xt+1 
lel:t+1) will be a mix- 
ture of km Gaussians. 
c. What aspect of the temporal process do the weights in the Gaussian mixture represent? 
Together, the results in (a) and (b) show that the representation of the posterior grows without 
limit even for switching Kalman filters, which are the simplest hybrid dynamic models. 
15.6 Complete the missing step in the derivation of Equation (15.17), the first update step 
for the one-dimensional Kalman filter. 
15.7 Let us examine the behavior of the variance update in Equation (15.18). 
a. Plot the value of 
 a? as a function oft, given various values for 
a; and 
02. 
b. Show that the update has a fixed point a2 such that 
a: a2 as t -+ oo, and calculate 
the value of 02. 
c. Give a qualitative explanation for what happens as 
a: -+ 0 and as 
a: --+ 0. 
15.8 Show how to represent an HMM as a recursive relational probabilistic model, as sug- 
gested in Section 14.6. 
15.9 In this exercise, we analyze in more detail the persistent-failure model for the battery 
sensor in Figure 15.13(a). 
a. Figure 15.13(b) stops at t = 32. Describe qualitatively what should happen as t i. oo 
if the sensor continues to read 0.

## [trang 612]

Section 15.7. Summary 583 
b. Suppose that the external temperature affects the .battery sensor in such a way that tran- 
sient failures become more likely as temperature increases. Show how to augment the 
DBN structure in Figure 15.13(a), and explain any required changes to the CPTs. 
c. Given the new network structure, can battery readings be used by the robot to infer the 
current temperature? 
15.10 Consider applying the variable elimination algorithm to the umbrella DBN unrolled 
for three slices, where the query is 
 P(R31Ul, U2, 
Us). Shtow that the complexity of the 
algorithm--the size of the largest factor-is the same, regardless of whether the rain vari- 
ables are eliminated in forward or backward order. 
15.11 The model of "tomato" in Figure 15.19 allows for a ~coarticulation on the first vowel 
by giving two possible phones. An alternative approach is to use a triphone model in which 
the [ow(t,m)] phone automatically includes the change in vowel sound. Draw a complete 
triphone model for "tomato," including the dialect variation. 
15.12 Calculate the most probable path through the HMM. in Figure 15.20 for the output 
sequence [C1, C2, C3, C4, C4, C6, C7]. Also give its probability.
