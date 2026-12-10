---
source: AIMA 2nd edition PDF
pdf_pages: 1006-1012
book_pages: 977-983
section: Appendix A. Mathematical background (book p.977)
---

# Appendix A. Mathematical background (book p.977)

> Trích xuất thô từ PDF gốc, trang PDF 1006–1012 (trang sách 977–983). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 1006]

MATHEMATICAL 
A BACKGROUND 
A. 
1 COMPLEXITY ANALYSIS AND O() NOTATION 
Computer scientists are often faced with the task of comparing algorithms to see how fast 
they run or how much memory they require. There are two approaches to this task. The first 
BENCHMARKING is benchmarking-running the algorithms on a computer and measuring speed in seconds 
and memory consumption in bytes. Ultimately, this is what really matters, but a benchmark 
can be unsatisfactory because it is so specific: it measures the performance of a particular 
program written in a particular language, running on a particular computer, with a particular 
compiler and particular input data. From the single result that the benchmark provides, it can 
be difficult to predict how well the algorithm would do on a different compiler, computer, or 
data set. 
Asymptotic analysis 
ANALYSIS OF 
ALGORITHMS The second approach relies on a mathematical analysis of algorithms, independently of the 
particular implementation and input. We will examine the approach via the following exam- 
ple, a program to compute the sum of a sequence of numbers: 
function 
Su~~~~~o~(sequence) returns a number 
sum + 0 
for i +- 
 1 to 
L~~~T~(sequence) 
sum t sum + sequence[i] 
return sum 
The first step in the analysis is to abstract over tlie input, in order to find some parameter or 
parameters that characterize the size of the input. In this example, the input can be character- 
ized by the length of the sequence, which we will call n. The second step is to abstract over 
the implementation, to find some measure that reflects the running time of the algorithm, but 
is not tied to a particular compiler or computer. For the SUMMATION program, this could 
be just the number of lines of code executed, or it could be more detailed, measuring the 
number of additions, assignments, array references, and branches executed by the algorithm.

## [trang 1007]

978 Appendix A. Mathematical background 
Either way gives us a characterization of the total number of steps taken by the algorithm as 
a function of the size of the input. We will call this characterization T(n). If we count lines 
of code, we have T(n) = 2n + 2 for our example. 
If all programs were as simple as SUMMATION, the analysis of algorithms would be a 
trivial field. But two problems make it more complicated. First, it is rare to find a parameter 
like n that completely characterizes the number of steps taken by an algorithm. Instead, the 
best we can usually do is compute the worst case 
 T.,,,,,,,t(n) or the average case T,,,(n). 
Computing an average means that the analyst must assume some distribution of inputs. 
The second problem is that algorithms tend to resist exact analysis. In that case, it is 
necessary to fall back on an approximation. We say that the SUMMATION algorithm is O(n), 
meaning that its measure is at most a constant times n, with the possible exception of a few 
small values of n. More formally, 
T(n) is O(f (n)) if T(n) < k f (n) for some k, for all n > no . 
The O() notation gives us what is called an asymptotic analysis. We can say without ques- 
tion that, as n asymptotically approaches infinity, an O(n) algorithm is better than an 0(n2) 
algorithm. A single benchmark figure could not substantiate such a claim. 
The O() notation abstracts over constant factors, which makes it easier to use, but less 
precise, than the T() notation. For example, an O(n2) algorithm will always be worse than 
an O(n) in the long run, but if the two algorithms are 
~(n~ + 1) and T(100n + 1000), then 
the 0 (n2) algorithm is actually better for n 
5 110. 
Despite this drawback, asymptotic analysis is the most widely used tool for analyzing 
algorithms. It is precisely because the analysis abstracts over both the exact number of oper- 
ations (by ignoring the constant factor k) and the exact content of the input (by considering 
only its size n) that the analysis becomes mathematically feasible. The O() notation is a good 
compromise between precision and ease of analysis. 
NP and inherently hard problems 
The analysis of algorithms and the 
00 notation allow us to talk about the efficiency of a 
particular algorithm. However, they have nothing to say about whether there could be a better 
COMPLEXITY 
ANALYSIS algorithm for the problem at hand. The field of complexity analysis analyzes problems rather 
than algorithms. The first gross division is between problems that can be solved in polynomial 
time and problems that cannot be solved in polynomial time, no matter what algorithm is 
used. The class of polynomial problems-those which can be solved in time O(nk) for some 
k-is called P. These are sometimes called "easy" problems, because the class contains those 
problems with running times like O(1og n) and O(n). But it also contains those with time 
~(n'~~~), so the name "easy" should not be taken too literally. 
Another important class of problems is NP, the class of nondeterministic polynomial 
problems. A problem is in this class if there is some algorithm that can guess a solution 
and then verify whether the guess is correct in polynomial time. The idea is that if you 
have an arbitrarily large number of processors, so that you can try all the guesses at once, 
or you are very lucky and always guess right the first time, then the NP problems become 
P problems. One of the biggest open questions in computer science is whether the class

## [trang 1008]

Section A.2. Vectors, Matrices, and Linear Algebra 979 
NP is equivalent to the class P when one does not have the luxury of an infinite number of 
processors or omniscient guessing. Most computer scientists are convinced that P # NP- 
that NP problems are inherently hard and have no 
p01:ynomial time algorithms. But this has 
never been proven. 
Those who are interested in deciding whether P = 1VP look at a subclass of NP called the 
NP-COMPLETE NP-complete problems. The word "complete" is used here in the sense of "most extreme" 
and thus refers to the hardest problems in the class NP. It has been proven that either all 
the NP-complete problems are in P or none of them is. This makes the class theoretically 
interesting, but the class is also of practical interest because many important problems are 
known to be NP-complete. An example is the 
 satisfiabi1it.y problem: given a sentence of 
propositional logic, is there an assignment of truth values to the proposition symbols of the 
sentence that make it true? Unless a miracle occurs 
 and P = NP, there can be no algorithm 
that solves all satisfiability problems in polynomial time. However, A1 is more interested in 
whether there are algorithms that perform efficiently on typical problems drawn from a pre- 
determined distribution; as we saw in Chapter 7, there are algorithms such as WALKSAT that 
do quite well on many problems. 
CO-NP The class co-NP is the complement of NP, in the sense that, for every decision problem 
in NP, there is a corresponding problem in co-NP with 
the "yes
7
' and "no7' answers reversed. 
We know that P is a subset of both NP and co-NP, and it is believed that there are problems 
CO-NP-COMPLETE in co-NP that are not in P. The co-NP-complete problems are the hardest problems in co-NP. 
The class #P (pronounced "sharp P) is the set of counting problems corresponding to 
the decision problems in NP. Decision problems have a yes-or-no answer: is there a solution 
to this 3-SAT formula? Counting problems have an integer answer: how many solutions are 
there to this 3-SAT formula? In some cases, the counting problem is much harder than the 
decision problem. For example, deciding whether a bipartite graph has a perfect matching 
can be done in time O(VE) (where the graph has V vertices and E edges), but the counting 
problem "how many perfect matches does this bipartite graph have" is #P-complete, meaning 
that it is hard as any problem in #P and thus at least as hard as any NP problem. 
Also studied is the class of PSPACE problems-those 
that require a polynomial amount 
of space, even on a nondeterministic machine. It is believed that PSPACE-hard problems are 
worse than NP-complete problems, although it could turn olut that NP = PSPACE, just as it 
could turn out that P = NP. 
A.2 VECTORS, MATRICES, AND LINEAR 
 ALGEBRA 
VECTOR Mathematicians define a vector as a member of a vectlor space, but we will use a more con- 
crete definition: a vector is an ordered sequence of values. For example, in two-dimensional 
space, we have vectors such as x = (3,4) and y = (0,2). We follow the usual conven- 
tion of using bold face characters for vector names, althou,gh some authors use arrows or 
bars over the names: 
 2 or y. The elements of a vector can be accessed using subscripts: 
Z = (zl, z2,. . . , Zn).

## [trang 1009]

980 Appendix A. Mathematical background 
The two fundamental operations on vectors are vector addition and scalar multiplica- 
tion. The vector addition x + y is the elementwise sum: x + y = (3 + 0,4 + 2) = (3,6). 
Scalar multiplication multiplies each element by a constant: 5x = (5 x 3,5 x 4) = (15,20). 
The length of a vector is denoted 1x1 and is computed by talung the square root of the 
sum of the squares of the elements: 1x1 = = 5. The dot product (also called 
scalar product) of two vectors x . y is the sum of the products of corresponding elements, that 
is, x . y = 
Ci xiyi, or in our particular case, x . y = 3 x 0 + 4 x 2 = 8. 
Vectors are often interpreted as directed line segments (arrows) in an n-dimensional 
Euclidean space. Vector addition is then equivalent to placing the tail of one vector at the 
head of the other, and the dot product x . y is equal to 1x1 lyl cos 0, where 0 is the angle 
between x and y. 
MATRIX A matrix is a rectangular array of values arranged into rows and columns. Here is a 
matrix m of size 3 x 4: 
The first index of mi,j specifies the row and the second the column. In programming lan- 
guages, mi,j is often written m [i , j I or m 
[ i I 
 [ j I . 
The sum of two matrices is defined by adding corresponding elements; thus, (m + 
n)i,j = mij + 
nijj. (The sum is undefined if m and n have different sizes.) We can also 
define the multiplication of a matrix by a scalar: = cmij. Matrix multiplication (the 
product of two matrices) is more complicated. The product mn is defined only if m is of size 
a x b and n is of size b x c (i.e., the second matrix has the same number of rows as the first 
has columns); the result is a matrix of size a x c. This means that matrix multiplication is not 
commutative: mn # nm in general. If the matrices are of appropriate size, then the result is 
(mn)i,k 
= 
xmi,jnj,b . 
j 
The identity matrix I has elements Ii equal to 1 when i = j and equal to 0 otherwise. It has 
the property that mI = m for all m. The transpose of m, written mT is formed by turning 
rows into columns and vice versa, or, more formally, by mri = m,,i. 
Matrices are used to solve systems of linear equations via a process called Gauss- 
Jordan elimination, an 0(n3) algorithm. Consider the following set of equations, for which 
we want a solution in x, y, and z: 
We can represent this system as a matrix: 
xyz c 
2 1 -1 
(1: -; 
; 
-!:)

## [trang 1010]

Section A.3. Probability Distributions 981 
Here, the x y z c is not part of the matrix; it is just there as a reminder to the viewer. We know 
that if we multiply both sides of an equation by a constant or add two equations, we get an 
equally valid equation. Gauss-Jordan elimination works by repeatedly doing these operations 
in such a way that we start by eliminating the first variable (x) from all but the first equation 
and then continue on, eliminating the ith variable from all but the ith equation, for all i. We 
eliminate x from the second equation by multiplying Ithe first equation by 3/2 and adding it 
to the second. This gives us the following matrix: 
xyz c 
( .i 1 
 ;) 
-2 1 2 -3 
We continue in this fashion, eliminating x, y, and z until we get 
xyx c 
100 
( 
 :) 
001-1 
indicating that x = 2, y = 3, z = -1 is a solution. (Try it!) 
A probability is a measure over a set of events that satisfies three axioms: 
1. The measure of each event is between 0 and 1. We write this as 0 
 5 P(E = ei) 
5 1, 
where E is a random variable representing an event and 
 ei are the possible values of 
E. In general, random variables are denoted by uppercase letters and their values by 
lowercase letters. 
2. The measure of the whole set is 1; that is, 
C7=1 P(E = ei) = 1. 
3. The probability of a union of disjoint events is the 
sum of the probabilities of the indi- 
vidual events; that is, P(E = el V E = e2) = P(E = el) + P(E = e2), where 
el and 
e:! are disjoint. 
A probabilistic model consists of a sample space of mutually exclusive possible outcomes, 
together with a probability measure for each outcome. For example, in a model of the 
weather tomorrow, the outcomes might be sunny, cloudy, rainy, and snowy. A subset of 
these outcomes constitutes an event. For example, the event of precipitation is the subset 
{rainy, snowy}. 
We use P(E) to denote the vector of values (P(E = el), . . . , P(E = e,)). We also 
use P(ei) as an abbreviation for P(E = ei) and C, P(e) for 
Cr=2=1 P(E = ei). 
The conditional probability P(B 
\A) is defined as P(B fl 
A)/P(A). A and B are 
conditionally independent if P(B1A) = P(B) (or equivalently, P(A1B) = P(A)). For 
continuous variables, there are an infinite number of values, and unless there are point spikes,

## [trang 1011]

Appendix A. Mathematical background 
GAUSSIAN 
DISTRIBUTION 
STANDARD NORMAL 
DISTRIBUTION 
MULTIVARIATE 
GAUSSIAN 
COVARIANCE MATRIX 
CUMULATIVE 
DISTRIBUTION 
CENTRAL LIMIT 
THEOREM 
the probability of any one value is 0. Therefore, we define a probability density function, 
which we also denote as P(X), but which has a slightly different meaning from the discrete 
probability function P(A). The density function P(X = c) is defined as the ratio of the 
probability that X falls into an interval around c, divided by the width of the interval, as the 
interval width goes to zero: 
P(X = c) = lim P(c 
5 X 
5 
c+dx)/dx. 
dx+O 
The density function must be nonnegative for all x and must have 
We can also define a cumulative probability density function F (X), which is the probabil- 
ity of a random variable being less than x: 
Note that the probability density function has units, whereas the discrete probability function 
is unitless. For example, if X is measured in seconds, then the density is measured in Hz 
(i.e., l/sec). If X is a point in three-dimensional space measured in meters, then density is 
measured in 1/m3. 
One of the most important probability distributions is the Gaussian distribution, also 
known as the normal distribution. A Gaussian distribution with mean p and standard devi- 
ation a (and therefore variance a2) is defined as 
where x is a continuous variable ranging from -oo to +oo. With mean p = 0 and variance 
a2 = 1, we get the special case of the standard normal distribution. For a distribution over 
a vector x in n dimensions, there is the multivariate Gaussian distribution: 
where p is the mean vector and Z is the covariance matrix of the distribution. 
In one dimension, we can also define the cumulative distribution function F(x) as the 
probability that a random variable will be less than x. For the standard normal distribution, 
this is given by 
where erf(x) is the so-called error function, which has no closed form representation. 
The central limit theorem states that the mean of n random variables tends to a normal 
distribution as n tends to infinity. This holds for almost any collection of random variables, 
unless the variance of any finite subset of variables dominates the others.

## [trang 1012]

Section A.3. Probability Distributions 983 
-- 
- 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
The O() notation so widely used in computer science today 
was first introduced in the context 
of number theory by the German mathematician P. G. H. Ba.chmann (1894). The concept of 
NP-completeness was invented by Cook (1971), and  the modern method for establishing a 
reduction from one problem to another is due to Karp (1972). Cook and Karp have both won 
the Turing award, the highest honor in computer science, for their work. 
Classic works on the analysis and design of algorithms include those by Knuth (1973) 
and Aho, Hopcroft, and Ullman (1974); more recent contributions are by Tarjan (1983) and 
Cormen, Leiserson, and Rivest (1990). These books place an emphasis on designing and an- 
alyzing algorithms to solve tractable problems. For the theory of 
NP-completeness and other 
forms of intractability, see Garey and Johnson (1979) or Papadimitriou (1994). In addition to 
the underlying theory, Garey and Johnson provide examples that convey very forcefully why 
computer scientists are unanimous in drawing the line between tractable and intractable prob- 
lems at the border between polynomial and exponential .time complexity. They also provide a 
voluminous catalog of problems that are known to be NP-complete or otherwise intractable. 
Good texts on probability include Chung (1979), Ross (1988), Bertsekas and Tsitsiklis 
(2002), and Feller (197 1).
