---
source: AIMA 2nd edition PDF
pdf_pages: 863-891
book_pages: 834-862
section: Chapter 23. Probabilistic Language Processing (book p.834)
---

# Chapter 23. Probabilistic Language Processing (book p.834)

> Trích xuất thô từ PDF gốc, trang PDF 863–891 (trang sách 834–862). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 863]

PROBABILISTIC 
2 3 
 LANGUAGE 
PROCESSING 
In which we see how simple, statistically trained language models can be used to 
process collections of millions of words, rather than just single sentences. 
In Chapter 22, we saw how an agent could communicate with another agent (human or 
software), using utterances in a common language. Complete syntactic and semantic analysis 
of the utterances is necessary to extract the full meaning of the utterances, and is possible 
because the utterances are short and restricted to a limited domain. 
CORPUS-BASED In this chapter, we consider the corpus-based approach to language understanding. A 
corpus (plural corpora) is a large collection of text, such as the billions of pages that make 
up the World Wide Web. The text is written by and for humans, and the task of the software 
is to make it easier for the human to find the right information. This approach implies the use 
of statistics and learning to take advantage of the corpus, and it usually entails probabilistic 
language models that can be learned from data and that are simpler than the augmented DCGs 
of Chapter 22. For most tasks, the volume of data more than makes up for the simpler 
language model. We will look at three specific tasks: information retrieval (Section 23.2), 
information extraction (Section 23.3), and machine translation (Section 23.4). But first we 
present an overview of probabilistic language models. 
Chapter 22 gave us a logical model of language: we used CFGs and DCGs to characterize 
a string as either a member or a nonmember of a language. In this section, we will intro- 
duce several probabilistic models. Probabilistic models have several advantages. They can 
conveniently be trained from data: learning is just a matter of counting occurrences (with 
some allowances for the errors of relying on a small sample size). Also, they are more robust 
(because they can accept any string, albeit with a low probability), they reflect the fact that 
not 100% of speakers agree on which sentences are actually part of a language, and they can 
be used for disambiguation: probability can be used to choose the most likely interpretation. 
PROBABILISTIC 
LANGUAGE MODEL A probabilistic language model defines a probability distribution over a (possibly in- 
finite) set of strings. Example models that we have already seen are the bigram and trigram

## [trang 864]

Section 23.1. Probabilistic Language Models 835 
language models used in speech recognition (Section 15.6). A unigram model assigns a prob- 
ability P(w) to each word in the lexicon. The model assumes that words are chosen indepen- 
dently, so the probability of a string is just the product of the probability of its words, given by 
ni P(wi). The following 20-word sequence was generated 
at random from a unigram model 
of the words in this book: 
logical are as are confusion a may right tries agent goal the was diesel more object 
then information-gathering search is 
A bigram model assigns a probability 
P(W~(W~-~) to each word, given the previous word. 
Figure 15.21 listed some of these bigram probabilities. A bigram model of this book generates 
the following random sequence: 
planning purely diagnostic expert systems are very similar computational ap- 
proach would be represented compactly using tjic tac toe a predicate 
In general, an n-gram model conditions on the previous n - 1 words, assigning a probability 
for 
P(W~JW~-(,_~) . . . 
wiP1). A trigram model of this book generates this random sequence: 
planning and scheduling are integrated the success of naive bayes model is just a 
possible prior source by that time 
Even with this small sample, it should be clear that the tsigracn model is better than the bigram 
model (which is better than the unigram model), both for approximating the English language 
and for approximating the subject matter of an A1 textbook. The models themselves agree: 
the trigram model assigns its random string a probability of 
lo-'', the bigram 
10-", and the 
unigram 
At half a million words, this book does not contain enlough data to produce a good bi- 
gram model, let alone a trigram model. There are about 15,0(30 different words in the lexicon 
of this book, so the bigram model includes 15, 0002 := 225 million word pairs. Clearly, at 
least 99.8% of these pairs will have a count of zero, but we don't want our model to say 
SMOOTHING that all these pairs are impossible. We need some way of smoothing over the zero counts. 
ADD-ONE 
SMOOTHING The simplest way to do this is called add-one smoothing: vte add one to the count of every 
possible bigram. So if there are N words in the corpus and. B possible bigrams, then each 
bigram with an actual count of c is assigned a probability estimate of (c + l)/(N + B). This 
method eliminates the problem of zero-probability n-grams, but the assumption that every 
count should be incrernented by exactly one is dubious and can lead to poor estimates. 
LINEAR 
INTERPOLATION 
SMOOTHING Another approach is linear interpolation smoothing, which combines trigram, bigram, 
and unigrani models by linear interpolation. We define our probability estimate as 
P(W~IW~-2Wi-1) 
= 
C~P(Wi.~Wi-~Wi-~) 
+ 
~2P(l'liiIw~--l) 
+ 
c$(w,) 
; 
where 
c3 + 
c2 + 
c1= 1. The parameters ci can be fixed, or they can be trained with an EM 
algorithm. It is possible to have values of ci that are dependent on the n-gram counts, so that 
we place a higher weight on the probability estimates tlhat are derived from higher counts. 
One method for evaluating a language model is as follows: First, split your corpus into 
a training corpus and a test corpus. Determine the parameters of the model from the training 
data. Then calculate the probability assigned to the tes,t corplus by the model; the higher the

## [trang 865]

836 Chapter 23. Probabilistic Language Processing 
probability the better. One problem with this approach is that 
 P(words) is quite small for 
long strings; the numbers could cause floating point underflow, or could just be hard to read. 
PERPLEXITY So instead of probability we can compute the perplexity of a model on a test string of words: 
where N is the number of words. The lower the perplexity, the better the model. An n-gram 
model that assigns every word a probability of 
 Ilk will have perplexity k; you can think of 
perplexity as the average branching factor. 
SEGMENTATION As an example of what n-gram models can do, consider the task of segmentation: 
finding the words boundaries in a text with no spaces. This task is necessary in Japanese and 
Chinese, languages that are written with no spaces between words, but we assume that most 
readers will be more comfortable with English. The sentence 
Itiseasytoreadwordswithoutspaces 
is in fact easy for us to read. You might think that is because we have our full knowledge of 
English syntax, semantics, and pragmatics. We will show that the sentence can be decoded 
easily by a simple unigram word model. 
Earlier we saw how the Viterbi equation (15.9), can be used to solve the problem of 
finding the most probable sequence through a lattice of word possibilities. Figure 23.1 shows 
a version of the Viterbi algorithm specifically designed for the segmentation problem. It 
takes as input a unigram word probability distribution, P(word), and a string. Then, for each 
position i in the string, it stores in best[i] the probability of the most probable string spanning 
from the start up to i. It also stores in words[i] the word ending at position i that yielded the 
best probability. Once it has built up the best and words arrays in a dynamic programming 
fashion, it then works backwards through words to find the best path. In this case, with the 
unigram model from the book, the best sequence of words is indeed "It is easy to read words 
without spaces," with probability Comparing subparts of the sequence, we see for 
example that "easy" has unigram probability 2.6 x 
 lop4, whereas the alternative "e as y" 
has a much lower probability, 9.8 x 
 lo-'', despite the fact that the words e and y are fairly 
common in equations in the book. Similarly, we have 
P("without") = 0.0004 ; 
P("with") = 0.005; P("outfl) = 0.0008 ; 
P("with out") = 0.005 x 0.0008 = 0.000004 . 
Hence, "without" is 100 times more likely than "with out,'' according to the unigram model. 
In this section we have discussed n-gram models over words, but there are also many 
uses of n-gram models over other units, such as characters or parts of speech. 
Probabilistic context-free grammars 
n-gram models take advantage of co-occurrence statistics in the corpora, but they have no 
notion of grammar at distances greater than n. An alternative language model is the prob- 
PROBABILISTIC 
CONTEXT-FREE abilistic context-free grammar, or PCFG,' which consists of a CFG wherein each rewrite 
GRAMMAR 
PCFGs are also known as stochastic context-free grammars or SCFGs.

## [trang 866]

Section 23.1. Probabilistic Language Models 837 
function 
VITERBI-SEGMENTATION(~~X~, P) returns best words and their probabilities 
inputs: text, a string of characters with spaces removed 
P, a unigram probability distribution over worals 
n +- LENGTH( text) 
words + empty vector of length n + 1 
best t vector of length n + 1, initially all 0.0 
best [O] t 1.0 
/ * Fill in the vectors best, words via dynamic 
program~ning * / 
for i = 0 to n do 
forj=Otoi-1do 
word t text[j:i] 
w + 
LENGTH(WO~~) 
if P[word] x best [i - w] 
2 best [i] then 
best[i] + P[word] x best[i - w] 
words[i] +- word 
/ * Now recover the sequence of best words * / 
sequence t the empty list 
itn 
while i 
 > 0 do 
push words[i] onto front of sequence 
z +- i - 
LENGTH(w~~~s[~]) 
/ * Return sequence of best words and overall probability of sequence * / 
return sequence, best[i] 
Figure 23.1 A Viterbi-based word segmentation algorithm. Given a string of words with 
spaces removed, it recovers the most probable segmentation into words. 
rule has an associated probability. The sum of the 
probalbilities across all rules with the same 
left-hand side is 1. Figure 23.2 shows a PCFG for a portion of the Eo grammar. 
In the PCFG model, the probability of a string, 
P(words), is just the sum of the proba- 
bilities of its parse trees. The probability of a given tree is the product of the probabilities of 
all the rules that make up the nodes of the tree. Figure 
;!3.3 shows how to compute the prob- 
ability of a sentence. It is possible to compute this probability by using a CFG chart parser 
to enumerate the possible parses and then simply adding up the probabilities. However, if we 
are interested only in the most probable parse then enumerating the unlikely ones is wasteful. 
We can use a variation 
(of the Viterbi algorithm to find tlhe most probable parse efficiently, or 
we can use a best-first search technique (such as A*). 
The problem with PCFGs is that they are context-free. 
 That means that the difference 
between PC6eat a banana") and P("eat a bandanna") dlepencls only on 
P("banana") versus 
P("bandanna3') and not on the relation between "eat" and the respective objects. To get 
at that kind of relationship, we will need some kind of context-sensitive model, such as a 
lexicalized PCFG, in which the head of a 
 phrase2 can play a role in the probability of a 
The head of a phrase is the most important word, e.g., the noun of a noun phrase.

## [trang 867]

838 Chapter 23. Probabilistic Language Processing 
NP --i Pronoun [O.lO] 
1 
 Name[0.10] 
1 Noun [0.20] 
( Article Noun [0.50] 
1 
 NPPP[O.lO] 
VP -t Verb [0.60] 
I 
 VPNP[O.20] 
I 
 VPPP[0.20] 
PP -t Preposition NP [1.00] 
Noun 
 --+ breeze [0.10] 
1 wumpus [0.15] 1 agent [0.05] 1 . . . 
Verb -t sees [0.15] 1 smells [0.10] 1 goes [0.25] 1 ... 
Pronoun -t me [0.05] 
1 you [O.lO] 
1 I [0.25] 
1 it [0.20] 
1 . . . 
Article -t the [0.30] 1 a [0.35] 1 every [0.05] 1 ... 
Preposition -t to [0.30] ( in [0.25] ( on [0.05] / . . . 
Figure 23.2 A probabilistic context-free grammar (PCFG) and lexicon for a portion of 
the Eo grammar. The numbers in square brackets indicate the probability that a left-hand-side 
symbol will be rewritten with the corresponding rule. 
NP VP 
,,A+, 1 0.60 
Article Noun Verb 
1 0.05 10.15 
 1 0.10 
Every wumpus smells 
-- 
- 
 - 
23.3 Parse tree for the sentence "Every wumpus smells," showing 
the probabilities of each subtree. The probability of the tree as a whole is 
1.0 x 0.5 x 0.05 x 0.15 x 0.60 x 0.10 =0.000225. Since this tree is the only parse of 
the sentence, that number is also the probability of the sentence. 
containing phrase. With enough training data, we could have the rule for VP 
 + VP NP 
be conditioned on the head of the embedded VP (eat) and on the head of the NP (banana). 
Lexicalized PCFGs thus capture some of the co-occurrence restrictions of n-gram models, 
along with the grammatical restrictions of CFG models. 
One more problem is that PCFGs tend to have too strong a preference for shorter sen- 
tences. In a corpus such as the Wall Street Journal, the average length of a sentence is about

## [trang 868]

Section 23.1. Probabilistic Language Models 839 
25 words. But a PCFG will usually end up assigning a fairly high probability to rules such 
as S + NP VP and NP -+ Pronoun and VP -+ Verb. This means that the PCFG 
will assign fairly high probability to many short sentences, such as "He slept," whereas in 
the Journal we're more likely to see something like "It has 
been reported by a reliable gov- 
ernment source that the allegation that he slept is credrble." It seems that the phrases in the 
Journal really are not context-free; instead the writers lrlave an idea of the expected sentence 
length and use that length as a soft global constraint on their sent~ences. This is hard to reflect 
in a PCFG. 
Learning probabilities for PCFGs 
To create a PCFG, we have all the difficulty of constructing a CFG, combined with the prob- 
lem of setting the probabilities for each rule. This suggests that learning the grammar from 
data might be better than a knowledge engineering approach. Just as with speech recognition, 
there are two types of data we might be given: parsed aind unparsed. The task is considerably 
easier if we have data 
that have been parsed into trees by linguists (or at least by trained na- 
tive speakers). Creating such a corpus is a big investment, ancl the largest ones contain "only" 
about a million words. Given a corpus of trees, we can create a PCFG just by counting (and 
smoothing): For each nonterminal symbol, just look at all the nodes with that symbol as root, 
and create rules for each different combination of children in those nodes. For example, if 
the symbol NP appears 100,000 times, and there are 20,000 instances of NP with the list of 
children [NP, PP], then create the rule 
The task is much harder if all we have is unparsed text. First of all, we actually have two 
problems: learning the structure of the grammar rules and learning the probabilities associ- 
ated with each rule. (We have the same distinction in learning neural nets or Bayes nets.) 
For the moment we will assume that the structure of the rules is given and that we 
are just trying to learn the probabilities. We can use an 
 expectation-maximizatjon (EM) 
approach, just as we did in learning HMMs. The parameters we are trying to learn are the 
rule probabilities. The hidden variables are the parse trees: we don't know whether a string 
of words w, . . . 
wJ is or is not generated by a rule X 
 + a The E step estimates the 
probability that each subsequence is generated by each rule. The M step then estimates the 
probability of each rule. The whole computation can be done in a dynamic programming 
'NS'DE-OUTS'DE fashion with an algorithm called the inside-outside allgoritlhm in analogy to the forward- ALGORITHM 
backward algorithm for HMMs. 
The inside-outside algorithm seems magical in 
that it induces a grammar from unparsed 
text. But it has several drawbacks. First, it is slow: O(n3t3), where n is the number of words 
in a sentence and t is tlie number of nonterminal symbols. Second, the space of probability 
assignments is very large, and empirically it seems that getting stuck in local maxima is a 
severe problem. Alternatives such as simulated annealing can be tried, at a cost of even more 
computation. Third, the parses that are assigned by the resulting grammars are often diffi- 
cult to understand and unsatisfying to linguists. This niakes it hard to combine handcrafted 
knowledge with automated induction.

## [trang 869]

840 Chapter 23. Probabilistic Language Processing 
Learning rule structure for PCFGs 
Now suppose the structure of the grammar rules is not known. Our first problem is that the 
space of possible rule sets is infinite, so we don't know how many rules to consider nor how 
long each rule can be. One way to sidestep this problem is to learn a grammar in Chomsky 
CHOMsKy FORM normal form, which means that every rule is in one of the two forms 
X 
 4 YZ 
X 
 4 t, 
where X, Y and Z .are nonterminals and t is a terminal. Any context-free grammar can 
be rewritten as a Chomsky normal form grammar that recognizes the exact same language. 
We can then arbitrarily restrict ourself to n non-terminal symbols, thus yielding n3 + nu 
rules, where v is the number of terminal symbols. In practice, this approach has proven 
effective only for small grammars. An alternative approach called Bayesian model merging MERGING 
is similar to the SEQUITUR model (Section 22.8). The approach starts by building local 
models (grammars) of each sentence and then uses minimum description length to merge 
models. 
RESULT SET 
RELEVANT 
PRESENTATION 
INFORMATION 
RETRIEVAL Information retrieval is the task of finding documents that are relevant to a user's need for 
information. The best-known examples of information retrieval systems are search engines 
on the World Wide Web. A Web user can type a query such as [A1 book] into a search engine 
and see a list of relevant pages. In this section, we will see how such systems are built. An 
information retrieval (henceforth IR) system can be characterized by: 
1. A document collection. Each system must decide what it wants to treat as a document: 
a paragraph, a page, or a multi-page text. 
QUERY 2. A query posed in a query language. The query specifies what the user wants to know. 
QUERY LANGUAGE The query language can be just a list of words, such as 
 [A1 book]; or it can specify 
a phrase of words that must be adjacent, as in ["A1 book"]; it can contain Boolean 
operators as in [A1 AND book]; it can include non-Boolean operators such as 
[A1 NEAR 
book] or [A1 book 
SZTE:www.aaai.org]. 
3. A result set. This is the subset of documents that the IR system judges to be relevant to 
the query. By relevant, we mean likely to be of use to the person who asked the query, 
for the particular information need expressed in the query. 
4. A presentation of the result set. This can be as simple as a ranked list of document 
titles or as complex as a rotating color map of the result set projected onto a three- 
dimensional space. 
After reading the previous chapter, one might suppose that an information retrieval system 
could be built by parsing the document collection into a knowledge base of logical sentences 
and then parsing each query and AsKing the knowledge base for answers. Unfortunately, no 
one has ever succeeded in building a large-scale IR system that way. It is just too difficult

## [trang 870]

Section 23.2. Information Retrieval 84 1 
to build a lexicon and grammar that cover a large document collection, so all IR systems use 
simpler language models. 
BOOLEAN KEYWORD 
MODEL The earliest IR systems worked on a Boolean keyword model. Each word in the docu- 
ment collection is treated as a Boolean feature that is tnxe of 
 ah document if the word occurs in 
the document and false if it does not. So the feature "retrieval" is true for the current chapter 
but false for Chapter 15. The query language is the language of Boolean expressions over 
features. A document is relevant only if the expression evaluates to true. For example, the 
query [information AND retrieval] is true for the current chapter and false for Chapter 15. 
This model has the advantage of being simple to explain and implement. However, 
it has some disadvantages. First, the degree of relevance of a document is a single bit, so 
there is no guidance as to how to order the relevant documents for presentation. Second, 
Boolean expressions might be unfamiliar to users who are not programmers or Logicians. 
Third, it can be hard to formulate an appropriate querq: even for a skilled user. Suppose we 
try [information AND retrieval AND models AND optimization] and get an empty result set. 
We could try [information OR retrieval OR models OR optimization], but if that returns too 
many results, it is difficult to know what to try next. 
Most IR systems use models based on the statistics of word counts (and sometimes 
other low-level features). We will explain a 
probabilistjic framework that fits in well with the 
language models we have covered. The key idea is that, given a query, we want to find the 
documents that are most likely to be relevant. In other words, we want to compute 
where D is a document, Q is a query, and R is a Boolean random variable indicating rele- 
vance. Once we have this, we can apply the probability ranking principle, which says that if 
we have to present the result set as an ordered list, we should do it in decreasing probability 
of relevance. 
There are several ways to decompose the joint distribution P(R = true 
ID, Q). We will 
LANGUAGE 
MODELING show the one known as the language modeling approach, which estimates a language model 
for each document and then, for each query, computes the probability of the query, given 
the document's language model. Using r to denote 
the value R = true, we can rewrite the 
probability as follows: 
P(r(D, Q) = 
P(D, 
QIr)P(r)/P(D, Q) 
 (by 
Ba~es' rule) 
= 
P(QID,r)P(Dlr)P(r)/P(D,Q) 
(bychainrule) 
= 
 aP(QID,r)P(rJD)/P(D,Q) 
 (byBayes7mle,forfixedD). 
We said we were trying to maximize P(r 
I D, Q), but, equivalently, we can maximize the odds 
ratio P(r 
1 D, 
Q)/P(lr 
I D, Q). That is, we can rank documents based on the score: 
P(rID,Q) 
= 
 P(QID,r)P(rlD) 
P(-rID,Q) 
 P(QID,--)P(irlD) ' 
This has the advantage of canceling out the P(D, Q) term. Now we will make the assumption 
that for irrelevant documents, the document is independent of the query. In other words, if a 
document is irrelevant to a query, then knowing the doc~ument won't help you figure out what 
the query is. This assumption can be expressed by

## [trang 871]

842 Chapter 23. Probabilistic Language Processing 
With the assumption, we get 
The factor P(r ( D) 
/ P (lr 
1 D) is the query-independent odds that the document is relevant. 
This is a measure of document quality; some documents are more likely to be relevant to any 
query, because the document is just inherently of high quality. For academic journal articles 
we can estimate the quality by the number of citations, and for web pages we can use the 
number of hyperlinks to the page. In either case, we might give more weight to high-quality 
referrers. The age of a document might also be a factor in estimating its query-independent 
relevance. 
The first factor, P(QID, r), is the probability of a query given a relevant document. 
To estimate this probability we must choose a language model of how queries are related 
to relevant documents. One popular choice is to represent documents with a unigram word 
BAGOFWORDS model. This is also known as the bag of words model in IR, because what matters is the 
frequency of each word in the document, not their order. In this model the (very short) 
documents "man bites dog" and "dog bites man" will behave identically. Clearly, they mean 
different things, but it is true that they are both relevant to queries about dogs and biting. 
Now to calculate the probability of a query given a relevant document, we just multiply the 
probabilities of the words in the query, according to the document unigram model. This is a 
naive Bayes model of the query. Using Qj to indicate the jth word in the query, we have 
P(QlD, = 
n 
P(Q~ID, . 
j 
This allows us to make the simplification 
At last, we are ready to apply these mathematical models to an example. Figure 23.4 shows 
unigram statistics for the words in the query [Bayes information retrieval model] over a docu- 
ment collection consisting of five selected chapters from this book. We assume that the chap- 
ters are of uniform quality, so we are interested only in computing the probability of the query 
given the document, for each document. We do this two times, once using an unsmoothed 
maximum likelihood estimator Di and once using a model Da with add-one-smoothing. One 
would expect that the current chapter should be ranked highest for this query, and in fact in 
either model it is. 
The smoothed model has the advantage that it is less susceptible to noise and that it can 
assign a nonzero probability of relevance to a document that doesn't contain all the words. 
The unsmoothed model has the advantage that it is easier to compute for collections with 
many documents: if we create an index that lists which documents mention each word, then 
we can quickly generate a result set by intersecting these lists, and we need to compute 
P(QIDi) only for those documents in the intersection, rather than for every document. 
Evaluating IR systems 
How do we know whether an IR system is performing well? We undertake an experiment in 
which the system is given a set of queries and the result sets are scored with respect to human

## [trang 872]

Section 23.2. Information Retrieval 843 
1 Figure 23.4 A probabilistic IR model for the query [Bayes information retrieval model] 
 I 
I over a document collection consisting of five chapters from this book. We give the word 
 I 
Chapter 23 
Current 
7 
3 9 
17 
63 
12574 
1.2 x 
10-11 
1.5 x 
 lo-'' 
1 counts for each document-word pair and the total word count N for each document. We use 
 I 
Chapter 22 
NLP 
0 
12 
0 
9 
16397 
0 
1.7 x 
 10-l5 
Words 
Bayes 
information 
retrieval 
model 
N 
P(QPi, r) 
1 
 P(QIDI, 
r) 
two document models-Di is an unsmoothed unigram word tnodel of the ith document, and 
D: is the same model with add-one smoothing-and compute the probability of the query 
I given each document for both models. The current chapter (2.3) is the clear winner, over 200 1 
Query 
1 
1 
1 
1 
4 
( times more likely than any other chapter under either model. 
 1 
relevance judgments. Traditionally there have been two measures used in the scoring: recall 
and precision. We will explain them with the help of an example. Imagine that an IR system 
has returned a result set for a single query, for which we know which documents are and are 
not relevant, out of a corpus of 100 documents. The d.ocument counts in each category are 
given in the following table: 
Chapter 1 
Intro 
5 
15 
1 
9 
14680 
1.5 x 
 lo-14 
4.1 x 
In result set Not in result set 
Not relevant 
PRECISION Precision measures the proportion of documents in th~e result set that are actually relevant. 
In our example, the precision is 30/(30 + 10) = .75. 
The false positive rate is 1 - .75 = .25. 
RECALL Recall measures the proportion of all the relevant documerits in the collection that are in 
the result set. In our example, recall is 30/(30 + 20) = .60. The false negative rate is 1 - 
.60 = .40. In a very large document collection, such as the World Wide Web, recall is difficult 
to compute, because there is no easy way to examine every page on the web for relevance. 
The best we can do is either to estimate recall by sampling or to ignore recall completely and 
just judge precision. 
Chapter 13 
Uncertainty 
32 
18 
1 
7 
10941 
2.8 x 
7.0 x 
A system can trade off precision against recall. [n the extreme, a system that returns 
every document in the document collection as its result set is guaranteed a recall of 
 loo%, 
but will have low precision. Alternately, a system could return a single document and have 
low recall, but a decent chance at 100% precision. One wa,y to summarize this tradeoff is 
ROC CURVE with an ROC curve. "ROC" stands for "receiver operating characteristic" (which is not very 
enlightening). It is a graph measuring the false negative rate on the y axis and false positive 
rate on the x axis, for various tradeoff points. The area under the curve is a summary of the 
effectiveness of an IR system. 
Chapter 15 
Time 
3 8 
8 
0 
1 t10 
181~16 
0 
5.2 x 
 10-IL3

## [trang 873]

Chapter 23. Probabilistic Language Processing 
RECIPROCAL RANK 
TIME TO ANSWER 
CASE FOLDING 
STEMMING 
SYNONYMS 
SPELLING 
CORRECTION 
METADATA 
Recall and precision were defined when IR searches were done primarily by librarians 
who were interested in thorough, scholarly results. Today, most queries (hundreds of millions 
per day) are done by Internet users who are less interested in thoroughness and more inter- 
ested in finding an immediate answer. For them, one good measure is the average reciprocal 
rank of the first relevant result. That is, if a system's first result is relevant, it gets a score of 
1 on the query, and if the first two are not relevant, but the third is, it gets a score of 113. An 
alternative measure is time to answer, which measures how long it takes a user to find the 
desired answer to a problem. This gets closest to what we really want to measure, but it has 
the disadvantage that each experiment requires a fresh batch of human test subjects. 
IR refinements 
The unigram word model treats all words as completely independent, but we know that some 
words are correlated: "couch" is closely related to both "couches" and "sofa." Many IR 
systems attempt to account for these correlations. 
For example, if the query is [couch], it would be a shame to exclude from the result set 
those documents that mention "COUCH" or "couches" but not "couch." Most IR systems 
do case folding of "COUCH to "couch," and many use a stemming algorithm to reduce 
"couches" to the stem form "couch." This typically yields a small increase in recall (on the 
order of 2% for English). However, it can harm precision. For example, stemming "stocking" 
to "stock" will tend to decrease precision for queries about either foot coverings or financial 
instruments, although it could improve recall for queries about warehousing. Stemming algo- 
rithms based on rules (e.g. remove "-ing") cannot avoid this problem, but newer algorithms 
based on dictionaries (don't remove "-ing" if the word is already listed in the dictionary) can. 
While stemming has a small effect in English, it is more important in other languages. In Ger- 
man, for example, it is not uncommon to see words like 
"Lebensversicherungsgesellschaft- 
sangestellter" (life insurance company employee). Languages such as Finnish, Turkish, Inuit, 
and Yupik have recursive morphological rules that in principle generate words of unbounded 
length. 
The next step is to recognize synonyms, such as "sofa" for "couch." As with stemming, 
this has the potential for small gains in recall, but with a danger of decreasing precision if 
applied too aggressively. Those interested in football player Tim Couch would not want to 
wade through results about sofas. The problem is that "languages abhor absolute synonymy 
just as nature abhors a vacuum" (Cruse, 1986). That is, anytime there are two words that 
mean the same thing, speakers of the language conspire to modify the meanings to remove 
the confusion. 
Many IR systems use word bigrams to some extent, although few implement a com- 
plete probabilistic bigram model. Spelling correction routines can be used to correct for 
errors in both documents and queries. 
As a final refinement, IR can be improved by considering metadata-data outside of 
the text of the document. Examples include human-supplied keywords and hypertext links 
between documents.

## [trang 874]

Section 23.2. Information Retrieval 845 
Presentation of result sets 
The probability ranking principle says to take a result set 
and present it to the user as a list 
ordered by probability of relevance. This makes sense if a user is interested in finding all the 
relevant documents as quickly as possible. But it runs into trouble because it doesn't consider 
utility. For example, if there are two copies of the most relevant document in the collection, 
then once you have seen the first, the second has equal relevance, but zero utility. Many IR 
systems have mechanisms for eliminating results that are too similar to previous results. 
One of the most powerful ways to improve the performance of an IR system is to allow 
RELEVANCE 
FEEDBACK for relevance feedback-feedback from the user saying which documents from an initial 
result set are relevant. The system can then present a second result set of documents that are 
similar to those. 
An alternative approach is to present the result stet as a labeled tree rather than an or- 
DOCUMENT 
ClnsslFICAT,oN dered list. With document classification, the results are classified into a preexisting taxon- 
omy of topics. For example, a collection of news stories might be classified into World News, 
DOCUMENT 
CLUSTERING Local news, Business, Entertainment, and Sports. With docuiment clustering, the tree of cat- 
egories is created from scratch for each result set. Classificatilon is appropriate when there are 
a small number of topics in a collection, and clustering is appropriate for broader collections 
such as the World Wide Web. In either case, when the user issues a query, the result set is 
shown organized into folders based on the categories. 
Classification is a supervised learning problem, arid as such, it can be attacked with any 
of the methods from Chapter 18. One popular approach is decision trees. Given a training set 
of documents labeled with the correct categories, we could build a single decision tree whose 
leaves assign the document to the proper category. This wolrks well when there are only a 
few categories, but for larger category sets we will build one decision tree for each category, 
with the leaves labeling the document as either a member 
01- a nonmember of the category. 
Usually, the features tested at each node are individual words. For example, a node in the 
decision tree for the "Sports" category might test for the presence of the word "basketball." 
Boosted decision trees, naive Bayes models, and support vector machines have all been used 
to classify text; in many cases accuracy is in the 90-98% range for Boolean classification. 
Clustering is an unsupervised learning problem. In Section 20.3 we saw how the EM 
algorithm can be used to improve an initial estimate of a clustering, based on a mixture of 
Gaussians model. The task of clustering documents is harder because we don't know that 
the data were generated by a nice Gaussian model and because we are dealing with a much 
higher dimensional space. A number of approaches have been developed. 
AGGLOMERATIVE 
CLUSTERING Agglomerative clustering creates a tree of clusters going all the way down to individual 
documents. The tree can be pruned at any level to yield a smaller number of categories, 
but that is considered outside the algorithm. We begin by considering each docurnent as a 
separate cluster. Then we find the two clusters that are closest to each other according to 
some distance measure and merge these two clusters into one. We repeat the process until 
one cluster remains. The distance measure between two documents is some measure of the 
overlap between the words in the documents. For example, 
we could represent a document 
by a vector of word counts, and define the distance as the Euclidean distance between two

## [trang 875]

846 Chapter 23. Probabilistic Language Processing 
K-MEANS 
CLUSTERING 
vectors. The distance measure between two clusters can be the distance to the median of 
the cluster, or it can take into account the average distance between members of the clusters. 
Agglomerative clustering takes time O(n2), where n is the number of documents. 
K-means clustering creates a flat set of exactly k categories. It works as follows: 
1. Pick k documents at random to represent the k categories. 
2. Assign every document to the closest category. 
3. Compute the mean of each cluster and use the k means to represent the new values of 
the k categories. 
4. Repeat steps (2) and (3) until convergence. 
K-means takes time O(n), giving it one advantage over agglomerative clustering. It is often 
reported to be less accurate than agglomerative clustering, although some have reported that 
it can do almost as well (Steinbach et al., 2000). 
Regardless of the clustering algorithm used, there is one more task before a clustering 
can be used to present a result set: finding a good way of describing the cluster. In classifi- 
cation, the category names are already defined (e.g. "Earnings"), but in clustering we need to 
invent the category names. One way to do that is to choose a list of words that are represen- 
tative of the cluster. Another option is to choose the title of one or more documents near the 
center of the cluster. 
Implementing IR systems 
So far, we have defined how IR systems work in the abstract, but we haven't explained how 
to make them efficient so that a Web search engine can return the top results from a multi- 
billion-page collection in a tenth of a second. The two key data structures for any IR system 
are the lexicon, which lists all the words in the document collection, and the inverted index, 
which lists all the places where each word appears in the document collection. 
The lexicon is a data structure that supports one operation: given a word, it returns the 
location in the inverted index that stores the occurrences of the word. In some implementa- 
tions it also returns the total number of documents that contain the word. The lexicon should 
be implemented with a hash table or similar data structure that allows this lookup to be fast. 
Sometimes a set of common words with little information content will be omitted from the 
STOP WORDS lexicon. These stop words ("the," "of," "to," "be," "a," etc.) take up space in the index and 
don't improve the scoring of results. The only good reason for keeping them in the lexicon 
is for systems that support phrase queries: an index of stop words is necessary to efficiently 
retrieve hits for queries such as "to be or not to be." 
INVERTED INDEX The inverted 
index,3 like the index in the back of this book, consists of a set of hit 
HIT LISTS lists: places where each word occurs. For the Boolean keyword model, a hit list is just a 
list of documents. For the unigram model, it is a list of (document, count) pairs. To support 
phrase search, the hit list must also include the positions within each document where the 
word occurs. 
The term "inverted index" is redundant; a better term would be just "index." It is inverted in the sense that it 
is in a different order than the words in the text, but that is what all indices are like. But "inverted index" is the 
traditional term in IR.

## [trang 876]

Section 23.2. Information Retrieval 847 
VECTOR SPACE 
MODEL 
When the query is a single word (26% of the time, according to Silverstein et al. (1998)), 
processing is very fast. We make a single lookup in th~e lexicon to get the address of the hit 
list, and then we create an empty priority queue. After that, we go through the hit list one 
document at a time and check the count for the document. If the priority queue has fewer than 
R elements (where R is the size of the desired result set), we add the (document, count) pair to 
the queue. Otherwise, if the count is larger than that of the lo'west entry in the priority queue, 
we delete the lowest entry and add the new (document, count) pair. Thus, answering the query 
takes time O(H + Rlog R), where H is the number of documents in the hit list. When the 
query has n words, we have to merge n hit lists, which can be done in time O(nH + R log R). 
We have presented our theoretical overview of IR using the probabilistic model because 
that model makes use of the ideas we have already covered for other topics. But actual IR 
systems in practice are more likely to use a different approach called the vector space model. 
This model uses the same bag-of-words approach as the probability model. Each document 
is represented as a vector of unigram word frequencies. The query too is represented in the 
exact same way; the query [Bayes information retrieval model] is represented as the vector 
[O ,..., 1,o ,..., 1,o ,..., 1,o ,..., 1,o ,... ] 
where the idea is that there is one dimension for every word in the document collection and 
the query gets a score of 0 on every dimension except the four that actually appear in the 
query. Relevant documents are selected by finding the document vectors that are nearest 
neighbors to the query vector in vector space. One measure of similarity is the dot product 
between query vector and document vector; the larger this is, the closer the two vectors. 
Algebraically, this gives high scores for words that appear frceq~~ently in both document and 
query. Geometrically, the dot product between two vectors is equal to the cosine of the angle 
between the vectors; maximizing the cosine of two such vectors (in the same quadrant) means 
that the angle between them is close to 0. 
There is much more to the vector space model than this. In practice, it has grown to 
accommodate a wide variety of extra features, 
refinements, corrections, and additions. The 
basic idea of ranking documents by their similarity in a vector space makes it possible to fold 
in new ideas into the numeric ranking system. Some argue that a probabilistic model would 
allow these same manipulations to be done in a more principled way, but IR researchers are 
unlikely to change unless they can see a clear performance advantage to another model. 
To get an idea of the magnitude of the indexing ptroblem for a typical IR task, consider 
a standard document collection from the TREC (Text IiEtrieval Conference) collection con- 
sisting of 750,000 documents totaling 2 GB (gigabytes) of text. The lexicon contains roughly 
500,000 words after stemming and case folding; these: wordls can be stored in 7 to 10 MB. 
The inverted index with (document, count) pairs takes 324 MB, although one can use com- 
pression techniques to get it down to 83 MB. Compression sa.ves space, at the cost of slightly 
increased processing requirements. However, if compression allows you to keep the whole 
index in memory rather than storing it on disk, then it will yield a substantial net increase in 
performance. Support for phrase queries increases the size to about 1,200 MB uncompressed 
or 600 MB with compression. Web search engines work on a scale about 3000 times larger 
than this. Many of the issues are the same, but because it is 
irnpractical to deal with terabytes

## [trang 877]

848 Chapter 23. Probabilistic Language Processing 
of data on a single computer, the index is divided into k segments, with each segment stored 
on a different computer. A query is sent to all of the computers in parallel, and then the k re- 
sult sets are merged into a single result set that is shown to the user. Web search engines also 
have to deal with thousands of queries per second, so they need n copies of the k computers. 
Values of k and n continue to grow over time. 
INFORMATION 
EXTRACTION Information extraction is the process of creating database entries by skimming a text and 
looking for occurrences of a particular class of object or event and for relationships among 
those objects and events. We could be trying to extract instances of addresses from web pages, 
with database fields for street, city, state, and zip code; or instances of storms from weather 
reports, with fields for temperature, wind speed, and precipitation. Information extraction 
systems are mid-way between information retrieval systems and full-text parsers, in that they 
need to do more than consider a document as a bag of words, but less than completely analyze 
every sentence. 
The simplest type of information extraction system is called an attribute-based system 
because it assumes that the entire text refers to a single object and the task is to extract 
attributes of that object. For example, we mentioned in Section 10.5 the problem of extracting 
from the text "17in SXGA Monitor for only $249.99" the database relations given by 
3 m m E 
 ComputerMonitors A Size(m, 
Inches(l7)) A Price(m, 
$(249.99)) 
A 
Resolution(m, 1280 x 1024) . 
REGULAR 
EXPREssloNs Some of this information can be handled with the help of regular expressions, which define a 
regular grammar in a single text string. Regular expressions are used in Unix commands such 
as grep, in 
programming languages such as Perl, and in word processors such as Microsoft 
Word. The details vary slightly from one tool to another and so are best learned from the 
appropriate manual, but here we show how to build up a regular expression for prices in 
dollars, demonstrating common subexpressions: 
[O-91 matches any digit from 0 to 9 
[O-91+ matches one or more digits 
. [O-91 [O-91 matches a period followed by two digits 
(. [O-91 [O-91 )? matches a period followed by two digits, or nothing 
$[o-9]+(. 
 [o-91 
10-9])? 
 matches$249.99or$1.23or$1000000or ... 
Attribute-based extraction systems can be built as a series of regular expressions, one for 
each attribute. If a regular expression matches the text exactly once, then we can pull out 
the portion of the text that is the value of the attribute. If there is no match there's nothing 
more we can do, but if there are several matches, we need a process to choose among them. 
One strategy is to have several regular expressions for each attribute, ordered by priority. 
So, for example, the top priority regular expression for price might look for the string "our 
price:" immediately preceding the dollar sign; if that is not found, we fall back on a less 
reliable regular expression. Another strategy is to take all the matches and find some way

## [trang 878]

Section 23.3. Information Extraction 849 
to choose between them. For example, we could take the lowest price that is within 50% of 
the highest price. This will handle texts like "List price $99.00, special sale price $78.00, 
shipping $3.00." 
One step up from attribute-based extraction systems are relational-based extraction sys- 
tems, which have to worry about more than one object and the relations between them. Thus, 
when these systems see the text "$249.99," they need to determine not just that it is a price, 
but also which object has that price. A typical relational-based extraction system is FASTUS, 
which handles news stories about corporate mergers 
and acquisitions. It can read the story: 
Bridgestone Sports Co. said Friday it has set up a joint venture in Taiwan with a local 
concern and a Japanese trading house to produce golf clubs 
.to be shipped to Japan. 
and generate a database record like 
e E 
Joint Ventul-es A 
Product(e, "go1 f clubs") A Date(e, "Friday") 
A Entity (e, "Bridgestone Sports Con) Entity(e, "a local concern") 
A Entity (e, "a Japanese trading house") . 
CASCADED 
FINITE-STATE 
TRANSDUCERS Relational extraction systems often are built by using cascaded finite-state transducers. That is, they consist of a series of finite-state automata (FSAs), where each automaton re- 
ceives text as input, transduces the text into a different format, and passes it along to the next 
automaton. This is appropriate because each FSA can be effi~cient and because together they 
can extract the necessary information. A typical system is FASTUS, which consists of the 
following five stages: 
1. Tokenization 
2. Complex word handling 
3; Basic group handling 
4. Complex phrase handling 
5. Structure merging 
FASTUS's first stage is tokenization, which segments the stream of characters into tokens 
(words, numbers, and punctuation). For English, tokenization can be fairly simple; just sepa- 
rating characters at white space or punctuation does a fairly good job. For Japanese, tokeniza- 
tion would need to do segmentation, using something like the Viterbi segmentation algorithm. 
(See Figure 23.1 .) Some tokenizers also deal with markup languages such as HTML, SGML, 
and XML. 
The second stage handles complex words, including collocations such as "set up" and 
"joint venture," as well as proper names such as "Prime Minister Tony Blair" and "Bridge- 
stone Sports Co." These are recognized by a combination olf lexical entries and finite-state 
grammar rules. For example, a company name might b~e recognized by the rule 
CapitalizedWordi ("Company" ( "Co" ( "Inc" ( "Ltd) 
These rules should be constructed with care and tested for recall and precision. One commer- 
cial system recognized "Intel Chairman Andy Grove" as a place rather than a person because 
of a rule of the form 
CapitalizedWord+ ("Grove" 
1 "Forest" 
 1 "Village" 
I . . . )

## [trang 879]

850 Chapter 23. Probabilistic Language Processing 
The third stage handles basic groups, meaning noun groups and verb groups. The idea 
is to chunk these into units that will be managed by the later stages. A noun group consists 
of a head noun, optionally preceded by determiners and other modifiers. Because the noun 
group does not include the full complexity of the NP in 
&I we do not need recursive context- 
free grammar rules: the regular grammar rules allowed in finite state automata suffice. The 
verb group consists of a verb and its attached auxiliaries and adverbs, but without the direct 
and indirect object and prepositional phrases. The example sentence would emerge from this 
stage as follows: 
1 NG: 
2 VG: 
3 NG: 
4 NG: 
5 VG: 
6 NG: 
7 PR: 
8 NG: 
9 PR: 
Bridgestone Sports Co.) 10 NG: 
said / 11 CJ: 
Friday 1 12 NG: 
it ) 13 VG: 
had set up 1 14 NG: 
a joint venture 1 15 VG: 
in ) 16 PR: 
Taiwan 1 17 NG: 
with 
a local concern 
and 
a Japanese trading house 
to produce 
golf clubs 
to be shipped 
to 
Japan 
Here NG means noun group, VG is verb group, PR is preposition, and CJ is conjunction. 
The fourth stage combines the basic groups into complex phrases. Again, the aim 
is to have rules that are finite-state and thus can be processed quickly, and that result in 
unambiguous (or nearly unambiguous) output phrases. One type of combination rule deals 
with domain-specific events. For example, the rule 
Company+ Setup Jointventure ("with" Company+)? 
captures one way to describe the formation of a joint venture. This stage is the first one in 
the cascade where the output is placed into a database template as well as being placed in the 
output stream. 
The final stage merges structures that were built up in the previous step. If the next 
sentence says "The joint venture will start production in January," then this step will notice 
that there are two reference to a joint venture, and that they should be merged into one. 
In general, information extraction works well for a restricted domain in which it is 
possible to predetermine what subjects will be discussed, and how they will be mentioned. 
It has proven useful in a number of domains, but is not a substitute for full-scale natural 
language processing. 
Machine translation is the automatic translation of text from one natural language (the source) 
to another (the target). This process has proven to be useful for a number of tasks, including 
the following: 
1. Rough translation, in which the goal is just to get the gist of a passage. Ungrammatical 
and inelegant sentences are tolerated as long as the meaning is clear. For example, in

## [trang 880]

Section 23.4. Machine Translation 85 1 
Web surfing, a user is often happy with a rough tran~slation of a foreign web page. 
Sometimes a monolingual human can post-edit the output without having to read the 
source. This type of machine-assisted translation saves money because such editors can 
be paid less than bilingual translators. 
2. Restricted-source translation, in which the subject rnatter and format of the source 
text are severely limited. One of the most successful examples is the TAUM-METEO 
system, which translates weather reports from English to French. It works because the 
language used in weather reports is highly stylized and regular. 
3. Preedited translation, in which a human preedits the source document to make it con- 
form to a restricted subset of English (or whatever tlhe original language is) before 
machine translation. This approach is particularly cost-'effective when there is a need to 
translate one document into many languages, as is the case for legal documents in the 
European Community or for companies that sell the same product in many countries. 
Restricted languages are sometimes called "Caterpillar English," because Caterpillar 
Corp. was the first firm to try writing its manuals in this form. Xerox defined a lan- 
guage for its maintenance manuals which was simple einough that it could be translated 
by machine into all the languages Xerox deals with. 
 AS an added benefit, the original 
English manuals became clearer as well. 
4. Literary translation, in which all the nuances of the source text are preserved. This is 
currently beyond the state of the art for machine translation. 
As an example of rough translation, the SY STRAN trandation service translated the first para- 
graph of this chapter into Italian and back to English as follows: 
Italian: In capitol0 22 abbiamo visto 
come un agente potrebbe comunicare con 
un altro agente (essere umano o soft- 
ware) che usando le espressioni in un lin- 
guaggio reciprocamente accordato. Com- 
pletare sintattico e l'analisi semantica 
delle espressionii. necessaria da estrarre 
il significato cornpleto del utterances ed i. 
possibile perch6 le espressioni sono corte 
e limitate ad un settore limitato. 
English: In chapter 22 we have seen 
as an agent could communicate with an 
other agent (to be human or software) that 
using the 
er~pressions in a language mu- 
tual come 1.0 an agreement. Complete 
syntactic and the semantic analysis of the 
expressions is necessary to extract the 
complete meant one of the utterances and 
is pos,sible because the expressions short 
and are limited to a dominion. 
Translation is difficult because, in the general case, it requires in-depth understanding of the 
text, and that in turn requires in-depth understanding of the situation that is being commu- 
nicated. This is true even for very simple texts-even "texts" of one word. Consider the 
word "Open" on the door of a 
 sto~-e.4 It communicates the idea that the store is accepting 
customers at the moment. Now consider the same world "Open" on a large banner outside a 
newly constructed store. It means that the store is now in daily operation, but readers of this 
sign would not feel misled if the store closed at night without removing the banner. The two 
This example is due to Martin Kay.

## [trang 881]

852 Chapter 23. Probabilistic Language Processing 
signs use the identical word to convey different meanings. In German, on the other hand, the 
sign on the door would be "Offen" while the banner would read "Neu Eroffnet." 
The problem is that different languages categorize the world differently. For example, 
the French word "doux" covers a wide range of meanings corresponding approximately to 
the English words "soft," "sweet," and "gentle." Similarly, the English word "hard covers 
virtually all uses of the German word "hart" (physically recalcitrant, cruel) and some uses 
of the word "schwierig" (difficult). The German verb "heilen" covers the medical uses of 
the English word "cure," as well as the transitive and intransitive uses of "heal." There- 
fore, representing the meaning of a sentence is more difficult for translation than it is for 
single-language understanding. A single-language parsing system could use predicates like 
Open(x), but for translation, the representation language would have to make more distinc- 
tions, perhaps with Openl (x) representing the "Offen" sense and Opena (x) representing the 
"Neu Eroffnet" sense. A representation language that makes all the distinctions necessary for 
INTERLINGUA a set of languages is called an interlingua. 
To do fluent translation, a translator (human or machine) must read the original text, 
understand the situation to which it is referring, and find a corresponding text in the target 
language that does a good job of describing the same or a similar situation. Often, this 
involves a choice. For example, the English word "you," when referring to a single person, 
can be translated into French as either the formal "vous" or the informal "tu." There is just 
no way that one can refer to the concept of "you" in French without also making a choice of 
formal or informal. Translators (both machine and human) sometimes find it difficult to make 
this choice. 
Machine translation systems 
Machine translation systems vary in the level to which they analyze the text. Some systems 
attempt to analyze the input text all the way into an interlingua representation (as we did in 
Chapter 22) and then generate sentences in the target language from that representation. This 
is difficult because it includes the complete language understanding problem as a subproblem, 
to which is added the difficulty of dealing with an interlingua. It is brittle because if the 
analysis fails, there is no output. It does have the advantage that there is no part of the 
system that relies on knowledge of two languages at once. That means that one can build an 
interlingua system to translate among n languages with 0 (n) work instead of O(n2). 
TRANSFER Other systems are based on a transfer. They keep a data base of translation rules (or 
examples), and whenever the rule (or example) matches, they translate directly. Transfer can 
occur at the lexical, syntactic, or semantic level. For example, a strictly syntactic rule maps 
English [Adjective Noun] to French [Noun Adjective]. A mixed syntactic and lexical rule 
maps French [S1 "et puis" Sz] to English [S1 "and then" S2]. A transfer that goes directly 
from one sentence to another is called a memory-based translation method, because it relies TRANSLATION 
on memorizing a large set of (English, French) pairs. The transfer method is robust in that 
it will always generate some output, and at least some of the words are bound to be right. 
Figure 23.5 diagrams the various transfer points.

## [trang 882]

Section 23.4. Machine Translation 853 
Interlingua Semantics 
Attraction(NarnedJohn, NarnedMary, ~Yigh) 
1 
English Semantics 
 - 
- 
- 
- 
- 
-- 
- 
- 
- 
- -- 
Loves(John, Mary) 
English Syntax 
S(NP(John), VP(loves, NP(Mary))) S'(NP(Jean), VP(airne, NP(Marie))) 
/ 
1 Figure 23.5 A schematic diagram of the choices for a machine translation system. We 
 I 
start with English text at the top. An interlingua-based system follows the solid lines, parsing 
English first into a syntactic form, then into a sema~~tic representation and an interlingua 
/ representation, and then through generation to a semantic, syntactic, and lexical form in 
 I / French. A transfer-based system uses the dashed lines as a shortcut. Different systems make 
 1 
I the transfer at different points; some make it at multiple points. 
 I 
Statistical machine translation 
In the early 1960s, there was great hope that computers would be able to translate from one 
natural language to another, just as Turing's project "translated coded German messages into 
intelligible German. By 1966, it became clear that fluent translation requires an understanding 
of the meaning of the message, whereas code breaking does not. 
In the last decade, there has been a move towar~ds 
stattistically based machine transla- 
tion systems. Of course, any of the steps in Figure 23.5 could benefit from the application 
of statistical data and from a clear probabilistic model of wh~at constitutes a good analysis or 
transfer. But "statistical machine translation" has come to denote an approach to the whole 
translation problem that is based on finding the most probable translation of a sentence, using 
HANSARD data gathered from a bilingual corpus. As an example of a bilingual corpus, 
~ansard~ is 
a record of parliamentary debate. Canada, Hong Kong, an'd other countries produce bilin- 
gual Hansards, the European Union publishes its official d.ocuments in 11 languages, and 
the United Nations publishes multilingual documents. These have proven to be invaluable 
resources for statistical machine translation. 
We can express the problem of translating an English sentence E into, say, a 
~rench~ 
sentence F by the following application of Bayes' rule:: 
Warned after William Hansard, who first published the British parliamentary debates in 181 1. 
Throughout this section we consider the problem of translating from English to French. Do not be confused 
by the fact that Bayes' rule leads us to consider P(EF) rather than P(FJE), making it seem as if we were 
translating French to English.

## [trang 883]

854 Chapter 23. Probabilistic Language Processing 
This rule says we should consider all possible French sentences F and choose the one that 
maximizes the product P(E 
I F) P(F). The factor P(E) can be ignored because it is the same 
LANGUAGE MODEL for every F. The factor P(F) is the language model for French; it says how probable a given 
TRANSLATION 
MODEL sentence is in French. P(E1F) is the translation model; it says how probable an English 
sentence is as a translation, given a French sentence. 
The astute reader will wonder what we have gained from defining P(FI E) in terms of 
P(E 
I F). In other applications of Bayes' rule, we made this reversal because we wanted to use 
a causal model. For example, we use the causal model 
P(Symptoms(Disease) to compute 
P(Disease 
I Symptoms). With translation, however, neither direction is more causal than the 
other. The reason for applying Bayes' rule in this case is that we believe we will be able to 
learn a language model P(F) that is more accurate than the translation model P(EI F) (and 
more accurate than estimating P(F 
I E) directly). Essentially, we have divided the problem 
into two parts: first we use the translation model P(F 
I E) to find candidate French sentences 
that mention the right concepts from the English sentence, but that might not be fluent French; 
then we use the language model P(F) (for which we have much better probability estimates) 
to pick out the best candidate. 
The language model P(F) can be any model that gives a probability to a sentence. 
With a very large corpus, we could estimate P(F) directly by counting how many times each 
sentence appears in the corpus. For example, we use the Web to collect 100 million French 
sentences, and if the sentence "Clique ici" appears 50,000 times, then P(C1ique ici) is .0005. 
But even with 100 million examples, most sentence counts will be 
zero.7 Therefore, we 
will use the familiar bigram language model, in which the probability of a French sentence 
consisting of the words fl . . . f, is 
We will need to know bigram probabilities such as 
P(Eiffel1tour) = .02. This captures only 
a very local notion of syntax, where a word depends on just the previous word. However, for 
rough translation that is often sufficient.' 
The translation model, P(EIF), is more difficult to come by. For one thing, we don't 
have a ready collection of (English, French) sentence pairs from which to train. For another, 
the complexity of the model is greater, because it considers the cross product of sentences 
rather than just individual sentences. We will start with an overly simplistic translation model 
and build up to something approximating the "IBM Model 3" (Brown et al., 1993) which 
might still seem overly simplistic, but has proven to generate acceptable translations roughly 
half the time. 
The overly simplistic model is "to translate a sentence, just translate each word indi- 
vidually and independently, in left-to-right order." This is a unigram word choice model. It 
If there are just 100,000 words in the lexicon, then 99.99999% of the three-word sentences have a count of 
zero in the 100 million sentence corpus. It gets worse for longer sentences. 
For the finer points of translation, 
 P(fi1 
fi-l) is clearly not enough. As a famous example, Marcel Proust's 
3500 page novel A la rkcherclte du temps perdu begins and ends with the same word, so some translators have 
decided to do the same, thus basing the translation of a word on one that appeared roughly 2 million words earlier.

## [trang 884]

Section 23.4. Machine Translation 855 
makes it easy to compute the probability of a translation: 
P(E(F) 
= 
 P(EilFi) . 
In a few cases this model works fine. For example, consider 
P(the doglle chien) = P(the1le) x 
 P(dog1chien) . 
Under any reasonable set of probability values, "the dog" would be the maximum likelihood 
translation of "le chien." In most cases, however, the model fails. One problem is word order. 
In French, "dog" is "chien" and "brown" is "brun," but "brovdn dog" is "chien brun." Another 
problem is that word choice is not a one-to-one mapping. The English word "home" is often 
translated as "a la maison," a one-to-three mapping (or three-to-one in the other direction). 
Despite these problems, IBM Model 3 stubbornly sticks to a basically unigram model, but 
adds a few complications to patch it up. 
To handle the fact that words are not translated one for one, the model introduces the 
FERTILITY notion of the fertility of a word. A word with fertility n, gets copied over n times, and 
then each of those n copies gets translated independently. The model contains parameters 
for 
P(Fertility = nJ word) for each French word. To translate 
"a la maison" to "home," the 
model would choose fertility 0 for "a" and "la" and fertility 1 for "maison" and then use the 
unigram translation model to translate "maison" to "home." This seems reasonable enough: 
''2' and "la" are low-content words that could reasonably trzmslate to nothing. Translating in 
the other direction is inore dubious. The word "home" would be assigned fertility 3, giving 
us "home home home." The first "home
7
' would translate to "8," the second to "la" and the 
third to "maison." In terms of the translation model, "a la maison" would get the exact same 
probability as "maison la a." (That's the dubious part.) It would be up to the language model 
to decide which is better. It might seem to make more sense tcs make "home" translate directly 
to "8 la maison," rather than indirectly via "home h0m.e home," but that would require many 
more parameters, and they would be hard to obtain from the available corpus. 
The final part of the translation model is to permute th~e words into the right positions. 
This is done by a model of the offsets by which a word moves from its original position to 
its final position. For example, in translating "chien brim" to "brown dog," the word "brown" 
gets an offset of +1 (it is moved one position to the right) and "dog" gets an offset of -1. 
You might imagine that the offset should be dependent on the word: adjectives like "brown" 
would tend to have a positive offset because French tentds to put the adjectives after the noun. 
But IBM Model 3 decided that making offsets dependant on the word would require too many 
parameters, so the offset is independent of the word and dependent only on the position within 
the sentence, and the length of the sentences in both languages. That is, the model estimates 
the parameters 
P(0ffset = 
01 Position = p, EngLen = m, FrLen = n) . 
So to determine the offset for "brown" in "brown dog," we consult P(0flset J1,2,2), which 
might give us, say, +1 with probability .3 and 0 with probability .7. The offset model seems 
even more dubious, as if it had been concocted by someone more familiar with moving mag- 
netic words around on a refrigerator than with actually speaking a natural language. We will 
see shortly that it was designed that way not because it is a good model of language, but be-

## [trang 885]

856 Chapter 23. Probabilistic Language Processing 
cause it makes reasonable use of the available data. In any case, it serves to remind us vividly 
that a mediocre translation model can be saved by a good French language model. Here is an 
example showing all the steps in translating a sentence: 
Source French: Le chien brun n' est pas all6 B la maison 
Fertility model: 11 1 
 .I 10 1 001 
Transformed French: Le chien brun n' est all6 maison 
Word choice model: The dog brown not did go home 
Offset model: 0 +1 -1 +1 -1 0 0 
Target English: The brown dog did not go home 
Now, we know how to compute the probability P(F1E) for any pair of (French, English) 
sentences. But what we really want to do is, given an English sentence, find the French 
sentence which maximizes that probability. We can't just enumerate sentences; with 
 lo5 
words in French, there are sentences of length n, and many alignments for each one. 
Even if we consider only the 10 most frequent word-to-word translations for each word, and 
only consider offsets of 0 or hl, we still get about 
2n/210n sentences, which means that we 
could enumerate them all for n = 5, but not for n = 10. Instead, we need to search for the 
best solution. A version of A* search has proven effective; see Gel-mann et al. (2001). 
Learning probabilities for machine translation 
We have outlined a model for P(F 
I E) that involves four sets of parameters: 
Language model: 
P(wordi 
I wordipl) 
Fertility model: 
P(Ferti1ity = 
n(wordF) 
Word choice model: 
P(wordE 
I wordF) 
Offset model: 
P(O8set = olpos, lenE, lenF) 
Even with a modest vocabulary of 1,000 words, this model requires millions of parameters. 
Obviously, we will have to learn them from data. We will assume that the only data available 
to us is a bilingual corpus. Here is how to use it: 
Segment into sentences: The unit of translation is a sentence, so we will have to break 
the corpus into sentences. Periods are strong indicators of the end of a sentence, but consider 
"Dr. J. R. Smith of Rodeo Dr. arrived."; only the final period ends a sentence. Sentence 
segmentation can be done with about 98% accuracy. 
Estimate the French language model P( wordi ( wordi- 
1) : Considering just the French 
half of the corpus, count the frequencies of word pairs and do smoothing to give an estimate 
of P(wordil wordipl). For example we might have 
P(Eiffel1tour) = .02. 
Align sentences: For each sentence in the English version, determine what sentence(s) 
it corresponds to in the French version. Usually, the next sentence of English corresponds to 
the next sentence of French in a 1 : 1 match, but sometimes there is variation: one sentence in 
one language will be split into a 2:l match, or the order of two sentences will be swapped, 
resulting in a 2:2 match. By looking at the sentence lengths alone, it is possible to align 
them (1:1, 1:2, or 2:2, etc.) with accuracy in the 90% to 99% range using a variation on 
the Viterbi segmentation algorithm (Figure 23.1). Even better alignment can be achieved by

## [trang 886]

Section 23.5. Summary 857 
WORD ALIGNMENT 
VECTOR 
using landmarks that are common to both languages, such as numbers or proper names, or 
words that we know have an unambiguous translation from a bilingual dictionary. 
Now we are ready to estimate the parameters of the translation model. We will do that 
by first making a poor initial guess and then improving it. 
Estimate the initial fertility model 
P(Ferti1ity = 
nluiordF): Given a French sentence 
of length m that is aligned to an English sentence of length n, consider this as evidence that 
each French word has fertility n/m. Consider all the evidence over all sentences to get a 
fertility probability distribution for each word. 
Estimate the initial word choice model P(word 
 1 wordF): Look at all the French 
sentences that contain, say, "brun." The words that appear most frequently in the English 
sentences aligned with these sentences are the likely word-to-word translations of "brun." 
Estimate the initial offset model 
 P(O#set = olpos, lenE, lenF): Now that we have 
the word choice model, use it to estimate the offset moldel. For an English sentence of length 
n that is aligned to a French sentence of length m, look at each French word in the sentence 
(at position i) and at each English word in the sentence (at position j) that is a likely word 
choice for the French word, and consider that as evidence for 
PI Ofset = i - j li, n, m). 
Improve all the estimates: Use EM (expectation-maximization) to improve the es- 
timates. 
 The hidden variable will be a word alignmlent vector between sentence-aligned 
sentence pairs. The vector gives, for each English word, the position in the French sentence 
of the corresponding French word. For example, we might have the following: 
Source French: Le chien brun n' est pas all6 a la maison 
Target English: The brown dog did not go home 
Word alignment: 1 3 2 54 7 10 
First, using the current estimates of the parameters, cr~eate a word alignment vector for each 
sentence pair. This will allow us to make better estirniates. The fertility model is estimated 
by counting how many times a member of the word alignment vector goes to multiple words 
or to zero words. The word choice model now can llook only at words that are aligned to 
each other, rather than at all words in the sentence, and the offset model can look at each 
position in the sentence to see how often it moves according to the word alignment vector. 
Unfortunately, we don't know for sure what the correct alignment is, and there are too many 
of them to enumerate. So we are forced to search for a few .high-probability alignments and 
weight them by their probabilities when we collect evidence :for the new parameter estimates. 
That is all we need for the EM algorithm. From the initial parameters we compute alignments 
and from the alignments we improve the parameter estimates. Repeat until convergence. 
The main points of this chapter are: 
1. Probabilistic language models based on n-grams recover a surprising amount of infor- 
mation about a language.

## [trang 887]

858 Chapter 23. Probabilistic Language Processing 
2. CFGs can be extended to probabilistic CFGs, making it easier to learn them from data 
and easier to do disambiguation. 
3. Information retrieval systems use a very simple language model based on bags of 
words, yet still manage to perform well in terms of recall and precision on very large 
corpora of text. 
4. Information extraction systems use a more complex model that includes limited no- 
tions of syntax and semantics. They are often implemented using a cascade of finite 
state automata. 
5. Machine translation systems have been implemented using a range of techniques, 
from full syntactic and semantic analysis to statistical techniques based on word fre- 
quencies. 
6. In building a statistical language system, it is best to devise a model that can make good 
use of available data, even if the model seems overly simplistic. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
n-gram letter models for language modeling were proposed by Markov (1913). Claude 
Shannon (Shannon and Weaver, 1949) was the first to generate n-gram word models of En- 
glish. Chomsky (1956, 1957) pointed out the limitations of finite-state models compared with 
context-free models, concluding "Probabilistic models give no particular insight into some of 
the basic problems of syntactic structure." This is true, but it ignores the fact that probabilis- 
tic models do provide insight into some other basic problems-problems that CFGs do not 
address. Chomsky's remarks had the unfortunate effect of scaring many people away from 
statistical model for two decades, until these models reemerged for use in speech recognition 
(Jelinek, 1976). 
Add-one smoothing is due to Jeffreys (1948)' and deleted interpolation smoothing is due 
to Jelinek and Mercer (1980), who used it for speech recognition. Other techniques include 
Witten-Bell smoothing (1991) and Good-Turing smoothing (Church and Gale, 1991). The 
later also arises frequently in bioinformatics problems. Biostatistics and probabilistic NLP 
are coming closer together, as each deals with long, structured sequences chosen from an 
alphabet of constituents. 
Simple n-gram letter and word models are not the only possible probabilistic models. 
Blei et al. (2001) describe a probabilistic text model called latent Dirichlet allocation that 
views a document as a mixture of topics, each with its own distribution of words. This model 
can be seen as an extension and rationalization of the latent semantic indexing model of 
(Deerwester et al., 1990) (see also Papadimitriou et al. (1998)) and is also related to the 
multiple cause mixture model of (Sahami et al., 1996). 
Probabilistic context-free grammars (PCFGs) answer all of Chomsky's objections 
about probabilistic models, and have advantages over CFGs. PCFGs were investigated by 
Booth (1969) and Salomaa (1969). Jelinek (1969) presents the stack decoding algorithm, a 
variation of Viterbi search that can be used to find the most probable parse with a PCFG.

## [trang 888]

Section 23.5. Summary 859 
Baker (1979) introduced the inside-outside algorithm, and 1,ari and Young (1990) described 
its uses and limitations. Charniak (1996) and Klein and Manning (2001) discuss parsing with 
treebank grammars. Stolcke and Omohundro (1994) show lhow to learn grammar rules with 
Bayesian model merging. Other algorithms for PCFGs are presented by Charniak (1993) and 
by Manning and Schiitze (1999). Collins (1999) offers a survey of the field and an explanation 
of one of the most successful programs for statistical p~arsing. 
Unfortunately, PCFGs perform worse than simple n-gram models on a variety of tasks, 
because PCFGs cannot represent information associated w~th individual words. To correct 
for that deficiency, several authors (Collins, 1996; Charniak, 1997; Hwa, 1998) have in- 
troduced versions of lexicalized probabilistic gramn~ars, ,which combine context-free and 
word-based statistics. 
The Brown Corpus (Francis and Kucera, 1967) 
was the first effort to collect a balanced 
corpus of text for empirical linguistics. It contained about a million words, tagged with part 
of speech. It was originally stored on 100,000 punched cards. The Penn treebank (Marcus 
et al., 1993) is a collection of about 1.6 million words. hand-parsed into trees. It is stored on 
a CD. The British National Corpus (Leech et al., 2001) extends that to 100 million words. 
The World Wide Web has over a trillion words. It is stored on over 10 million servers. 
The field of information retrieval is experiencing a regrowth in interest, sparked by the 
wide usage of Internet searching. Robertson (1977) gives an early overview, and introduces 
the probability ranking principle. Manning and Schiitze (1999) give a short introduction to 
IR in the context of statistical approaches to NLP. Baeza-Yates and Ribeiro-Neto (1999) is 
a general-purpose overview, replacing older classics by Salton and McGill (1983) and by 
Frakes and Baeza-Yates (1992). The book Managing Gigabytes (Witten et al., 1999) does 
just what the title says: explains how to efficiently index, compress, and make queries on 
corpora in the gigabyte range. The TREC conference, organized by the U.S. government's 
National Institute of Standards and Technology (NIST), hosts an annual competition for IR 
systems and publishes proceedings with results. In the first seven years of the competition 
performance roughly doubled. 
The most popular model for IR is the vector space model (Salton et al., 1975). Salton's 
work dominated the early years of the field. There are two alternative probabilistic models. 
The one we presented is based on the work of Ponte and Croft (1998). It models the joint 
probability distribution P(D, Q) in terms of P(Q1D). 
 An alternative model (Maron and 
Kuhns, 1960; Robertson and Sparck Jones, 1976) uses P(D(Q). Lafferty and Zhai (2001) 
show that the models are based on the same joint probability distribution, but that the choice 
of model has implications for training the parameters. Our presentation is derived from theirs. 
Turtle and Croft (1992) compare the various IR models. 
Brin and Page (1998) describe the implementation of a search engine for the World 
Wide Web, including the PAGERANK algorithm, a query-independent measure of document 
quality based on an analysis of Web links. Kleinberg (1999) describes how to find au- 
thoritative sources on the Web using link analysis. Silverstein et al. (1998) investigate a 
log of a billion Web searches. Kukich (1992) surveys the literature on spelling correction. 
Porter (1980) describes the classic rule-based stemming algorithm, and Krovetz (1993) de- 
scribes a dictionary-based version.

## [trang 889]

860 Chapter 23. Probabilistic Language Processing 
Manning and Schiitze (1999) provide a good overview of document classification and 
clustering. Joachims (2001) uses statistical learning theory and support vector machines to 
give a theoretical analysis of when classification will be successful. Apt6 et al. (1994) report 
an accuracy of 96% in classifying Reuters news articles into the "Earnings" category. Koller 
and Sahami (1997) report accuracy up to 95% using a naive Bayes classifier, and up to 98.6% 
using a Bayes classifier that accounts for some dependencies among features. Lewis (1998) 
surveys forty years of application of naive Bayes techniques to text classification and retrieval. 
The journal Information Retrieval and the proceedings of the annual SIGIR conference 
cover recent developments in the field. 
Early information extraction programs include GUS (Bobrow et al., 1977) and FRUMP 
(DeJong, 1982). Some of the design of modern information extraction systems can be traced 
to work on semantic grammars in the 1970s and 1980s. For example, an interface to an 
airline reservation system with a semantic grammar would have categories like Location and 
Fly To instead of NP and VP. See Birnbaum and Selfridge (1981) for an implementation of 
a system based on semantic grammars. 
Recent information extraction has been pushed forward by the annual Message Un- 
derstand Conferences (MUC), sponsored by the U.S. government. The FASTUS system was 
done by Hobbs et al. (1997); the collection of papers in which it appears (Roche and Schabes, 
1997) lists other systems using finite state models. 
In the 1930s Petr Troyanskii applied for a patent for a "translating machine," but there 
were no computers available to implement his ideas. In March 1947, the Rockefeller Foun- 
dation's Warren Weaver wrote to Norbert Weiner, suggesting machine translation might be 
possible. Drawing on work in cryptography and information theory, Weaver wrote, "When I 
look at an article in Russian, I say: 'This is really written in English, but it has been coded 
in strange symbols. I will now proceed to decode."' For the next decade, the community 
tried to decode in this way. IBM exhibited a rudimentary system in 1954. Bar-Hillel (1960) 
and Locke and Booth (1955) describe the enthusiasm of this period. Later disillusionment 
with machine translation is described by Lindsay (1963), who also points out some of the 
obstacles to machine translation having to do with the interaction between syntax and se- 
mantics and with the need for world knowledge. The U.S. government became disappointed 
in the lack of progress, and a report (ALPAC, 1966) concluded "there is no immediate or 
predictable prospect of useful machine translation." However, limited work continued, and 
the SYSTRAN system was deployed by the U.S. Air Force in 1970 and by the European 
Community in 1976. the TAUM-METEO weather translation system was also deployed in 
1976 (Quinlan and O'Brien, 1992). Starting in the 1980s, computer power had increased 
to the point where the ALPAC findings were no longer correct. Voorhees (1993) reports 
some recent translation applications based on Wordnet. A textbook introduction is given by 
Hutchins and Somers (1992). 
Statistical machine translation harkens back to Weaver's 1947 note, but it was only in 
the 1980s that it became practical. Our presentation was based on the work of Brown and his 
colleagues at IBM (Brown et al., 1988, 1993). It is very mathematical, so the accompany- 
ing tutorial by Kevin Knight (1999) is a breath of fresh air. More recent work on statistical

## [trang 890]

Section 23.5. Summan, 
machine translation goes beyond the bigram model to models that include some syntax (Ya- 
mada and Knight, 2001). Early work on sentence segmentation was done by Palmer and 
Hearst (1994). Michel and Plamondon (1996) cover bilingual sentence alignment. 
There are two excellent books on probabilistic language processing: Charniak (1993) 
is brief and to the point while Manning and Schiitze (1999) 
1s comprehensive and up to date. 
Work on practical language processing is presented at the biennial Applied Natural Language 
Processing conference (ANLP), the conference on Empirical Methods in Natural Language 
Processing (EMNLP), and the journal Natural Language Engineering. SIGIR sponsors a 
newsletter and an annual conference on information retrieval. 
1pfjSJqp 23.1 (Adapted from Jurafsky and Martin (2000).) In this exercise we will develop a classi- fier for authorship: given a text, it will try to determine whiclh of two candidate authors wrote 
the text. Obtain samples of text from two different authors. Separate them into training and 
test sets. Now train a unigram word model for each author on the training set. Finally, for 
each test set, calculate its probability according to 
each unigram model and assign it to the 
most probable model. Assess the accuracy of this technique. Can you improve its accuracy 
STYLOMETRY with additional features? This subfield of linguistics is called stylometry; its successes in- 
clude the identification of the author of the Federalist Papers (Mosteller and Wallace, 1964) 
and some disputed works of Shakespeare (Foster, 1989). 
1-F 23.2 This exercise explores the quality of the n-gram model of language. Find or create a monolingual corpus of about 100,000 words. Segment it into words, and compute the fre- 
quency of each word. How many distinct words are there? Plot the frequency of words versus 
their rank (first, second, third, . . . ) on a log-log scale. Also, count frequencies of bigrams 
(two consecutive words) and trigrams (three consecuti.ve words). Now use those frequencies 
to generate language: Erom the unigram, bigram, and trigram models, in turn, generate a 100- 
word text by making random choices according to the frequency counts. Compare the three 
generated texts with actual language. Finally, calculate the p~erplexity of each model. 
1-la 23.3 This exercise concerns the detection of spam email. Spam is defined as unsolicited bulk commercial email messages. Dealing with spam is an annoying problem for many email 
users, so a reliable way of eliminating it would be a boon. Create a corpus of spam email and 
one of non-spam mail. Examine each corpus and decide what features appear to be useful 
for classification: unigram words? bigrams? message lengtlh, sender, time of arrival? Then 
train a classification algorithm (decision tree, naive Bayes, or some other algorithm of your 
choosing) on a training set and report its accuracy on a test set. 
23.4 Create a test set of five queries, and pose them to three major Web search engines. 
Evaluate each one for precision at 1, 3, and 10 documents returned and for mean reciprocal 
rank. Try to explain the differences.

## [trang 891]

862 Chapter 23. Probabilistic Language Processing 
23.5 Try to ascertain which of the search engines from the previous exercise are using case 
folding, stemming, synonyms, and spelling correction. 
23.6 Estimate how much storage space is necessary for the index to a billion-page corpus 
of Web pages. Show the assumptions you made. 
23.7 Write a regular expression or a short program to extract company names. Test it on a 
corpus of business news articles. Report your recall and precision. 
23.8 Select five sentences and submit them to an online translation service. Translate them 
from English to another language and back to English. Rate the resulting sentences for gram- 
maticality and preservation of meaning. Repeat the process; does the second round of itera- 
tion give worse results or the same results? Does the choice of intermediate language make a 
difference to the quality of the results? 
23.9 Collect some examples of time expressions, such as "two o'clock," "midnight," and 
"12:46." Also think up some examples that are ungrammatical, such as "thirteen o'clock or 
"half past two fifteen." Write a grammar for the time language. 
23.10 (Adapted from Knight (1999).) The IBM Model 3 machine translation model as- 
sumes that, after the word choice model proposes a list of words and the offset proposes 
possible permutations of the words, the language model can choose the best permutation. 
This exercise investigates how sensible that assumption is. Try to unscramble these proposed 
sentences into the correct order: 
have programming a seen never I language better 
loves john mary 
is the communication exchange of intentional information brought by about the produc- 
tion perception of and signs from drawn a of system signs conventional shared 
Which ones could you do? What type of knowledge did you draw upon? Train a bigram 
model from a training corpus, and use it to find the highest-probability permutation of some 
sentences from a test corpus. Report on the accuracy of this model. 
23.11 If you look in an English-French dictionary, the translation for "hear" is the verb 
"entendre." But if you train the IBM Model 3 on the Canadian Hansard, the most probable 
translation for "hear" is "Bravo." Explain why that is, and estimate what the fertility distri- 
bution for "hear" might be. (Hint: you might want to look at some Hansard text. Try a web 
search for [Hansard hear].)
