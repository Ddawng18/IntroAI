---
source: AIMA 2nd edition PDF
pdf_pages: 819-862
book_pages: 790-833
section: Chapter 22. Communication (book p.790)
---

# Chapter 22. Communication (book p.790)

> Trích xuất thô từ PDF gốc, trang PDF 819–862 (trang sách 790–833). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 819]

In which we see why agents might want to exchange information-carrying mes- 
sages with each other and how they can do so. 
It is dusk in the savanna woodlands of Amboseli National Park near the base of Kilimanjaro. 
A group of vervet monkeys are foraging for food when one lets out a loud barking call. The 
others in the group recognize this as the leopard warning call (distinct from the short cough 
used to warn of eagles, or the chutter for snakes) and scramble for the trees. The vervet has 
successfully communicated with the group. 
COMMUNICATION Communication is the intentional exchange of information brought about by the pro- 
SIGNS duction and perception of signs drawn from a shared system of conventional signs. Most 
animals use signs to represent important messages: food here, predator nearby, approach, 
withdraw, let's mate. In a partially observable world, communication can help agents be 
successful because they can learn information that is observed or inferred by others. 
What sets humans apart from other animals is the complex system of structured mes- 
LANGUAGE sages known as language that enables us to communicate most of what we know about the 
world. Although chimpanzees, dolphins, and other mammals have shown vocabularies of 
hundreds of signs and some aptitude for stringing them together, only humans can reliably 
communicate an unbounded number of qualitatively different messages. 
Of course, there are other attributes that are uniquely human: no other species wears 
clothes, creates representational art, or watches three hours of television a day. But when 
Turing proposed his test (see Section 1.1), he based it on language, because language is 
intimately tied to thinking. In this chapter, we will both explain how a communicating agent 
works and describe a fragment of English. 
SPEECH ACT One of the actions available to an agent is to produce language. This is called a speech act. 
"Speech" is used in the same sense as in "free speech," not "talking," so e-mailing, skywriting, 
and using sign language all count as speech acts. English has no neutral word for an agent that 
SPEAKER produces language by any means, so we will use speaker, hearer, and utterance as generic 
HEARER 
UTTERANCE 790

## [trang 820]

Section 22.1. 
 Commui~ication as Action 79 1 
WORD terms referring to any mode of communication. We will also use the term word to refer to 
any kind of conventional communicative sign. 
Why would an agent bother to perform a speech ,act when it could be doing a "regular" 
action? We saw in Chapter 12 that agents in a multiagen~t environment can use communication 
to help arrive at joint plans. For example, a group of agents exploring the wumpus world 
together gains an advantage (collectively and individually) by being able to do the following: 
Query other agents about particular aspects of the world. This is typically done by 
asking questions: Have you smelled the wumpus anywhere? 
Inform each other about the world. This is done by making representative statements: 
There's a breeze here in 3 4. Answering a question is another Pund of informing. 
Request other agents to perform actions: Please help me carry the gold. Sometimes 
INDIRECT SPEECH 
ACT an indirect speech act (a request in the form of a statement or question) is considered 
more polite: I could use some help carrying this. An agent with authority can give 
commands (Alpha go right; Bravo and Charlie go lejl), and an agent with power can 
make a threat (Give me the gold, or else). Together, these lunds of speech acts are called 
directives. 
Acknowledge requests: OK. 
Promise or commit to a plan: I'll shoot the wumpus; you grab the gold. 
All speech acts affect the world by making air molecules vibrate (or the equivalent effect in 
some other medium) and thereby changing the mental state and eventually the future actions 
of other agents. Some kinds of speech acts transfer inforimatzon to the hearer, assuming 
that the hearer's decision making will be suitably affected by that information. Others are 
aimed more directly at making the hearer take some action. Another class of speech act, the 
DECLARATIVE declarative, appears to have a more direct effect on the world, as in I now pronounce you man 
and wife or Strike three, you're out. Of course, the effect is achieved by creating or 
confirming 
a complex web of mental states among the agents involved: being married and being out are 
states characterized primarily by convention rather than by "physical" properties of the world. 
The communicating agent's task is to decide when a speech act of some kind is called 
for and which speech act, out of all the possibilities, is the right one. The problem of un- 
UNDERSTANDING derstanding speech acts is much like other understandfng problems, such as understanding 
images or diagnosing illnesses. We are given a set of ambiguous inputs, and from them we 
have to work backwards to decide what state of the world could have created these inputs. 
However, because speech is a planned action, understantding it also involves plan recognition. 
Fundamentals of language 
FORMALLANGUAGE A formal language is defined as a (possibly infinite) set of' strings. Each string is a con- 
STRINGS catenation sf terminal symbols, sometimes called words. For example, in the language of 
TERMINALSYMBOLS first-order logic, the terminal symbols include A and P, and a typical string is "P A Q." The 
string "P Q A " is not a member of the language. Fornial languages such as first-order logic 
NATURAL 
LANGUAGES and Java have strict mathematical definitions. This is in contrast to natural languages, such 
as Chinese, Danish, and English, that have no strict definition but are used by a community

## [trang 821]

792 Chapter 22. Communication 
GRAMMAR 
PRAGMATICS 
PHRASE STRUCl 
NOUN PHRASE 
VERB PHRASE 
SENTENCE 
NONTERMINAL 
SYMBOLS 
REWRITE RULES 
INTENTION 
GENERATION 
of speakers. For this chapter we will attempt to treat natural languages as if they were formal 
languages, although we recognize the match will not be perfect. 
A grammar is a finite set of rules that specifies a language. Formal languages always 
have an official grammar, specified in manuals or books. Natural languages have no official 
grammar, but linguists strive to discover properties of the language by a process of scientific 
inquiry and then to codify their discoveries in a grammar. To date, no linguist has succeeded 
completely. Note that linguists are scientists, attempting to define a language as it is. There 
are also prescriptive grammarians who try to dictate how a language should be. They create 
rules such as "Don't split infinitives" which are sometimes printed in style guides, but have 
little relevance to actual language usage. 
Both formal and natural languages associate a meaning or semantics to each valid 
string. For example, in the language of arithmetic, we would have a rule saying that if "X" 
and " Y" are expressions, then "X + Y" is also an expression, and its semantics is the sum of 
X and Y. In natural languages, it is also important to understand the pragmatics of a string: 
the actual meaning of the string as it is spoken in a given situation. The meaning is not just 
in the words themselves, but in the interpretation of the words in situ. 
-URE Most grammar rule formalisms are based on the idea of phrase structure-that strings 
are composed of substrings called phrases, which come in different categories. For example, 
the phrases "the wumpus," "the king," and "the agent in the corner" are all examples of the 
category noun phrase, or NP. There are two reasons for identifying phrases in this way. 
First, phrases usually correspond to natural semantic elements from which the meaning of an 
utterance can be constructed; for example, noun phrases refer to objects in the world. Second, 
categorizing phrases helps us to describe the allowable strings of the language. We can say 
that any of the noun phrases can combine with a verb phrase (or VP) such as "is dead" to 
form a phrase of category sentence (or S). Without the intermediate notions of noun phrase 
and verb phrase, it would be difficult to explain why "the wumpus is dead" is a sentence 
whereas "wumpus the dead is" is not. 
Category names such as NP, VP, and S are called nonterminal symbols. Grammars 
define nonterminals using rewrite rules. We will adopt the Backus-Naur form (BNF) nota- 
tion for rewrite rules, which is described in Appendix B on page 984. In this notation, the 
meaning of a rule such as 
S -t NP VP 
is that an S may consist of any NP followed by any VP. 
The component steps of communication 
A typical communication episode, in which speaker S wants to inform hearer H about propo- 
sition P using words W, is composed of seven processes: 
Intention. Somehow, speaker S decides that there is some proposition P that is worth 
saying to hearer H. For our example, the speaker has the intention of having the hearer know 
that the wumpus is no longer alive. 
Generation. The speaker plans how to turn the proposition P into an utterance that 
makes it likely that the hearer, upon perceiving the utterance in the current situation, can infer

## [trang 822]

Section 22.1. Communication as Action 793 
GENERATIVE CAPACITY 
Grammatical formalisms can be classified by their generative capacity: the set of 
languages they can represent. Chomsky (1957) describes four classes of grammat- 
ical formalisms that differ only in the form of the rewrite rules. The classes can 
be arranged in a hierarchy, where each class can be 
uljed to describe all the lan- 
guages that can be described by a less powerful class, as well as some additional 
languages. Here we list the hierarchy, most powerful class first: 
Recursively enumerable grammars use unrestricted rules: both sides of the 
rewrite rules can have any number of terminal and nonitemiinal symbols, as 
in the 
rule A B 
 + C. These grammars are equivalent to Turing machines in their 
expressive power. 
Context-sensitive grammars are restricted only in that the right-hand side 
must contain at least as many symbols as the left-hand side. The name "context- 
sensitive" comes from the fact that a rule such as A S B -+ A X B says that 
an S can be rewritten as an X in the context of a preceding A and a following B. 
Context-sensitive grammars can represent languages such as anbncn (a sequence 
of n copies of a followed by the same number of bs and then cs). 
In context-free grammars (or CFGs), the left-hand side consists of a sin- 
gle nonterminal symbol. Thus, each rule licenses rewriting the nonterminal as 
the right-hand side in any context. CFGs are populal- for natural language and 
programming language grammars, although it is riow widely accepted that at least 
some natural languages have constructions that are not context-free (Pullum, 199 1). 
Context-free grammars can represent anbn, but not anb'"cn. 
Regular grammars are the most restricted class. Every rule has a single non- 
terminal on the left-hand side and a terminal symbol oplionally followed by a non- 
terminal on the right-hand side. Regular grammars are equivalent in power to finite- 
state machines. They are poorly suited for programming languages, because they 
cannot represent constructs such as balanced opening and closing parentheses (a 
variation of the anbn language). The closest they can come is representing a*b*, a 
sequence of any number of as followed by any number of bs. 
The grammars higher up in the hierarchy have more expressive power, but the 
algorithms for dealing with them are less efficienl. Up to the mid 1980s, linguists 
focused on context-free and context-sensitive languages. Since then, there has been 
increased emphasis on regular grammars, brought about by the need to process 
megabytes and gigabytes of online text very quickly, even at the cost of a less 
complete analysis. As Fernando Pereira put it, "The older I get, the further down 
the Chomsky hierarchy I go." To see what he means, compare Pereira and Warren 
(1980) with Mohri, Pereira, and Riley (2002).

## [trang 823]

Chapter 22. Communication 
SYNTHESIS 
PERCEPTION 
ANALYSIS 
PARSING 
PARSE TREE 
SEMANTIC INTERPRETATION 
PRAGMATIC 
INTERPRETATION 
the meaning P (or something close to it). Assume that the speaker is able to come up with 
the words "The wumpus is dead," and call this W. 
Synthesis. The speaker produces the physical realization W' of the words W. This 
can be via ink on paper, vibrations in air, or some other medium. In Figure 22.1, we show 
the agent synthesizing a string of sounds W' written in the phonetic alphabet defined on 
page 569: "[thaxwahmpaxsihzdehd]." The words are run together; this is typical of quickly 
spoken speech. 
Perception. H perceives the physical realization W' as Wi and decodes it as the words 
W2. When the medium is speech, the perception step is called speech recognition; when it is 
printing, it is called optical character recognition. Both moved from being esoteric to being 
commonplace in the 1990s, due largely to increased desktop computing power. 
Analysis. H infers that W2 has possible meanings 
PI, . . . , P,. We divide analysis into 
three main parts: syntactic interpretation (or parsing), semantic interpretation, and pragmatic 
interpretation. Parsing is the process of building a parse tree for an input string, as shown in 
Figure 22.1. The interior nodes of the parse tree represent phrases and the leaf nodes represent 
words. Semantic interpretation is the process of extracting the meaning of an utterance as 
an expression in some representation language. Figure 22.1 shows two possible semantic 
interpretations: that the wumpus is not alive and that it is tired (a colloquial meaning of 
dead). Utterances with several possible interpretations are said to be ambiguous. Pragmatic 
interpretation takes into account the fact that the same words can have different meanings in 
I I 
I I 
 !##%a$" 
I I 
Intention: 
 i Generation: 
 I Synthesis: 
I I 
I I 
Know(H,~ 
Alive(Wumpus,S3)) I The wumpus is dead 
 ! [thaxwahmpaxsihzdehd] 
I I 
j@@#@ 
I 
 1 
I 
,i-iXi 
I 
Perception: ( Analysis: S 
 ; Disambiguation: 
I (Parsing): 
 A I I 
The wumpus is dead 
! 
 I 
 l 
Alive(Wumpusl,Ss) 
I 
I 
I I 
I Article Noun Verb Adjective ,----------------- 
I I I I 
 11 
I 
I The wumpus is dead 
 In~~rp~rati~n: 
I I 
I (Semantic 
 Alive(Wumpus,Now) 
 I TELL(KB, 
Interpretation): 
 Tired(Wumpus,Now) 
 1 
 l 
Alive(Wumpusl,S3)) 
 I 
I 
! (Pragmatic 
 Alive(Wumpusl,S3) I 
Interpretation): Tired( Wumpusl,S3) 
 I 
Figure 22.1 Seven processes involved in communication, using the example sentence 
"The wumpus is dead."

## [trang 824]

Section 22.2. A Formal Grammar for a Fragment of English 795 
different situations. Whereas syntactic interpretation is a function of one argument, the string, 
pragmatic interpretation is a function of the utterance and 
the context or situation in which 
it is uttered. In the example, pragmatics does two things: replace the constant Notv with the 
constant Sg, which stands for the current situation, and replace Wumpus with Wumpusl, 
which stands for the single Wumpus that is known to be in this cave. In general, pragmatics 
can contribute much more to the final interpretation of an utterance; consider "I'm looking at 
the diamond when spoken by a jeweler or by a baseball p1a:yer. In Section 22.7, we will see 
that pragmatics allows us to interpret "It is dead as meaning that the wumpus is dead if we 
are in a situation where the wumpus is salient. 
DISAMBIGUATION Disambiguation. H infers that S intended to convey P, (where ideally P, = P). 
Most speakers are not intentionally ambiguous, but most utterances have several feasible 
interpretations. Communication works because the hexer does the work of figuring out which 
interpretation is the one the speaker probably meant to convey. Notice that this is the first 
time we have used the word probably, and disambiguation is the first process that depends 
heavily on uncertain reasoning. Analysis generates possible 
~nterpretations; if more than one 
interpretation is found, then disambiguation chooses the one that is best. 
INCORPORATION Incorporation. H decides to believe P, (or not). A totally naive agent might believe 
everything it hears, but a sophisticated agent treats the speech act as evidence for P,, not 
confirmation of it. 
Putting it all together, we get the agent program shown in Figure 22.2. Here the agent 
acts as a robot slave that can be commanded by a master. On each turn, the slave will answer 
a question or obey a command if the master has made one, 
and it will believe any statements 
made by the master. It will also comment (once) on the current situation if it has nothing 
more pressing to do, 
and it will plan its own action if left aloine. Here is a typical dialog: 
ROBOT SLAVE MASTER 
I feel a breeze. Go to 12. 
Nothing is here. Go north. 
I feel a breeze and I smell a stench 
and I see a glitter. Grab the gold. 
22.2 
 A FORMAL 
 GRAMMAR FOR A FRAGMENT OF 
ENGLISH 
In this section, we define a formal grammar for a small1 fragment of English that is suitable 
for making statements about the wumpus world. We will call this language 
lo. Later sections 
will improve on 
lo to make it somewhat closer to real English. We are unlikely ever to devise 
a complete grammar for English, if only because no two p~ersons would agree entirely on 
what constitutes valid English. 
The Lexicon of 
lo 
LEXICON First we define the lexicon, or list of allowable words. The viords are grouped into the cate- 
gories or parts of speech familiar to dictionary users: nouns, pronouns, and names to denote

## [trang 825]

796 Chapter 22. Communication 
function 
NAIVE-COMMUNICATING-AGENT(~~~C~~~) returns action 
static: KB, a knowledge base 
state, the current state of the environment 
action, the most recent action, initially none 
state +- 
 UPDATE-~TATE(S~~~~, action, percept) 
words t 
SPEECH-PART(~~~~~~~) 
semantics +- 
 DI~AMB~GUATE(PRAGMATICS(SEMANTICS(PARSE(~~~~~)))) 
if words = None and action is not a SAY then / * Describe the state * / 
return 
SAY(GENERATE-DESCRIPTION(S~~~~)) 
else if 
TY~~[semantzcs] = Command then / * Obey the command * / 
return 
CoN~~N~s[semantics] 
else if 
 TY~E[semantics] = Question then / * Answer the question * / 
answer t 
AsK(KB, semantics) 
return 
SAY(GENERATE-DESCRIPTION(~~SW~~)) 
else if 
TY~~[semantics] = Statement then / * Believe the statement * / 
TELL(KB, CONTENTS [semantics]) 
/ * If we fall through to here, do a "regular" action * / 
return 
FIRST(PLANNER(KB, state)) 
Figure 22.2 A communicating agent that accepts commands, questions, and statements. 
The agent can also describe the current state or perform a "regular" non-speech-act action 
when there is nothing to say. 
things, verbs to denote events, adjectives to modify nouns, and adverbs to modify verbs. Cat- 
egories that are perhaps less familiar to some readers are articles (such as the), prepositions 
(in), and conjunctions (and). Figure 22.3 shows a small lexicon. 
Each of the categories ends in . . . to indicate that there are other words in the category. 
However, it should be noted that there are two distinct reasons for the missing words. For 
nouns, verbs, adjectives, and adverbs, it is in principle infeasible to list them all. Not only 
are there tens of thousands of members in each class, but new ones-like MP3 or anime-are 
OPEN CLASSES being added constantly. These four categories are called open classes. The other categories 
CLOSED CLASSES (pronoun, article, preposition, and conjunction) are called closed classes. They have a small 
number of words (a few to a few dozen) that can in principle be enumerated in full. Closed 
classes change over the course of centuries, not months. For example, "thee" and "thou" were 
commonly used pronouns in the 17th century, were on the decline in the 19th, and are seen 
today only in poetry and some regional dialects. 
The Grammar of 
 lo 
The next step is to combine the words into phrases. We will use five nonterminal symbols 
to define the different kinds of phrases: sentence (S), noun phrase (NP), verb phrase (VP),

## [trang 826]

Section 22.2. A Formal Grammar for a Fragment of English 797 
Noun + stench 
1 breeze 
1 glitter 
I nothing 
I agent 
1 wumpus 
I pit 
I pits( 
gold 
1 east 
I . . . 
Verb + is 
1 see 
1 smell 
1 shoot 
1 feel 
1 stinks 
I 
 1 go 
 1 grab 
I carry 
1 kill 
1 turn ) . . . 
~ 
I Adjective + right ( left ( east 
1 dead ( back 
1 smelly 
 1 . . 
Adverb 4 here 
1 there ( nearby ( ahead 
I right 
I left 
I east 
I south 
I 
back 
I . . . 
Pronoun + me 
 1 you 
 1 I / it 
1 . . . 
Name -+ John 
 1 Mary 
1 Boston 
 1 Aristotle 
1 . . . 
Article + the 
1 a 
1 an 
1 . . . 
Preposition 
 4 to 
1 in ) on ) near 
1 . . . 
Conjunction -+ and 
1 or / but / . . . 
Digit -+ 
 01 
 11 21 
 31 
 41 
 51 
 61 
 71 
 81 9 
Figure 22.3 The lexicon for Eo . 
 -7 
I S -i NP VP I + feel a breeze 
 I 
I S Conjunction S I feel a breeze + and + I smell a wumpus 
NP -+ Pronoun I 
I Name John 
I Noun pits 
I Article Noun the + wnmpus 
I Digit Digit 3 -4 
1 NP PP the wumpus + to the east 
( NP RelClause the wumpus + that is smelly 
VP -i Verb stinks 
1 VP NP feel + a breeze: 
I VP Adjective is + smellly 
I VP PP turn + to the east 
1 VP Adverb go + ahead 
PP -+ Preposition NP to + the east 
RelClause -> that VP that + is smelly 
Figure 22.4 The grammar for Eo, with example phrases folr each rule.

## [trang 827]

798 Chapter 22. Communication 
prepositional phrase (PP), and relative clause 
 e el clause).' Figure 22.4 shows a grammar 
for 
lo, with an example for each rewrite rule. lo generates good English sentences such as 
the following: 
John is in the pit 
The wumpus that stinks is in 2 2 
Mary is in Boston and John stinks 
OVERGENERATION Unfortunately, the grammar overgenerates: that is, it generates sentences that are not grarn- 
matical, such as "Me go Boston" and "I smell pit gold wumpus nothing east." It also under- 
UNDERGENERATION generates: there are many sentences of English that it rejects, such as "I think the wumpus 
is smelly." (Another shortcoming is that the grammar does not capitalize the first word of a 
sentence, nor add punctuation at the end. That is because it is designed primarily for speech, 
not writing.) 
We have already defined parsing as the process of finding a parse tree for a given input string. 
That is, a call to the parsing function PARSE, such as 
 PARSE("^^^ wumpus is dead", 
lo, S) 
should return a parse tree with root S whose leaves are "the wumpus is dead" and whose 
internal nodes are nonterrninal symbols from the grammar 
 lo. You can see such a tree in 
Figure 22.1. In linear text, we write the tree as 
[S: [NP: [Article: the] [Noun: wumpus]] 
[VP: [Verb: is] [Adjective: dead]]] . 
Parsing can be seen as a process of searching for a parse tree. There are two extreme ways 
of specifying the search space (and many variants in between). First, we can start with the S 
TOP-DOWN PARSING symbol and search for a tree that has the words as its leaves. This is called top-down parsing 
(because the S is drawn at the top of the tree). Second, we could start with the words and 
BOTTOM-UP PARSING search for a tree with root S. This is called bottom-up 
parsing.2 Top-down parsing can be 
precisely defined as a search problem as follows: 
a The initial state is a parse tree consisting of the root S and unknown children: [S: 
?I. 
In general, each state in the search space is a parse tree. 
a The successor function selects the leftmost node in the tree with unknown children. It 
then looks in the grammar for rules that have the root label of the node on the left-hand 
side. For each such rule, it creates a successor state where the ? is replaced by a list 
corresponding to the right-hand side of the rule. For example, in £0 there are two rules 
for 3, so the tree [S: ?] would be replaced by the following two successors: 
A relative clause follows and modifies a noun phrase. It consists of a relative pronoun (such as "who" or 
"that") followed by a verb phrase. (Another kind of relative clause is discussed in exercise 22.12.) An example 
of a relative clause is that stinks in "The wumpus that stinks is in 2 2." 
The reader might notice that top-down and bottom-up parsing are analogous to backward and forward chaining, 
respectively, as described in Chapter 7. We will see shortly that the analogy is exact.

## [trang 828]

Section 22.3. Syntactic Analysis (Parsing) 799 
[S: [S: ?] [Conjunction: ?] [S: 
?]I 
[S: [NP: ?] [ VP: 
?I] 
The second of these has seven successors, one for each rewrite rule of NP. 
The goal test checks that the leaves of the parse tree comespond exactly to the input 
string, with no unknowns and no uncovered inputs. 
One big problem for top-down parsing is dealing with so-called left-recursive rules-that 
is, rules of the form X + X . . .. With a depth-first search, such a rule would lead us to 
keep replacing X with [X: X . . . ] in an infinite loop. With a breadth-first search we would 
successfully find parses for valid sentences, but when given1 an invalid sentence, we would 
get stuck in an infinite search space. 
The formulation of bottom-up parsing as a search is as follows: 
The initial state is a list of the words in the input string, each viewed as a parse tree 
that is just a single leaf node-for example; [the, wumlpus, is, dead]. In general, each 
state in the search space is a list of parse trees. 
The successor function looks at every position i in the list of trees and at every right- 
hand side of a rule in the grammar. If the subsequence of the list of trees starting at 
i matches the right-hand side, then the subsequence is replaced by a new tree whose 
category is the left-hand side of the rule and whose children are the subsequence. By 
"matches," we mean that the category of the node is the same as the element in the right- 
hand side. For example, the rule Article + the matches the subsequence consisting 
of the first node in the list [the, wumpus, is, clead], so a successor state would be 
[[Article: the], wumpus, is, dead]. 
The goal test checks for a state consisting of a single tree with root S. 
See Figure 22.5 for an example of bottom-up parsing. 
/ step list of nodes subsequence rule 
 1 
-- 
INIT the wumpus is dead the Article 
 4 the 
2 Article wumpus is dead wumpus Noun + wumpus 
3 Article Noun is dead Article Noun NP 4 Article Noun 
4 NP is dead is Verb -+ is 
5 NP Verb dead dead Adjective -+ dead 
6 NP Verb Adjective Verb VP 
 4 Verb 
7 NP VP Adjective VP Adjective VP 
 4 VP Adjective 
8 NP VP NP VP S -+ NP VP 
GOAL S 
Figure 22.5 Trace of a bottom up parse on the string "The wumpus is dead." We start with 
a list of nodes consisting of words. Then we replace subsequences that match the right-hand 
side of a rule with a new node whose root is the left-hand side. For example, in the third 
line the Article and Noun nodes are replaced by an NP node that has those two nodes as 
children. The top-down parse would produce a similar trace, but in the opposite direction.

## [trang 829]

800 Chapter 22. Communication 
Both top-down and bottom-up parsing can be inefficient, because of the multiplicity of 
ways in which multiple parses for different phrases can be combined. Both can waste time 
searching irrelevant portions of the search space. Top-down parsing can generate intermediate 
nodes that could never be latched by the words, and bottom-up parsing can generate partial 
parses of the words that could not appear in an S. 
Even if we had a perfect heuristic function that allowed us to search without any irrel- 
evant digressions, these algorithms would still be inefficient, because some sentences have 
exponentially many parse trees. The next subsection shows what to do about that. 
Efficient parsing 
Consider the following two sentences: 
Have the students in section 2 of Computer Science 101 take the exam. 
Have the students in section 2 of Computer Science 101 taken the exam? 
Even though they share the first 10 words, these sentences have very different parses, because 
the first is a command and the second is a question. A left-to-right parsing algorithm would 
have to guess whether the first word is part of a command or a question and will not be able 
to tell if the guess is correct until at least the eleventh word, take or taken. If the algorithm 
guesses wrong, it will have to backtrack all the way to the first word. This kind of backtrack- 
ing is inevitable, but if our parsing algorithm is to be efficient, it must avoid reanalyzing "the 
students in section 2 of Computer Science 101" as an NP each time it backtracks. 
In this section, we will develop a parsing algorithm that avoids this source of ineffi- 
ciency. The basic idea is an example of dynamic programming: every time we analyze a 
substring, store the results so we won't have to re-analyze it later: For example, once we 
discover that "the students in section 2 of Computer Science 101" is an NP, we can record 
CHART that result in a data structure known as a chart. Algorithms that do this are called chart 
parsers. Because we are dealing with context-free grammars, any phrase that was found in 
the context of one branch of the search space can work just as well in any other branch of the 
search space. 
VERTICES The chart for an n-word sentence consists of n + 1 vertices and a number of edges that 
EDGES connect vertices. Figure 22.6 shows a chart with six vertices (circles) and three edges (lines). 
For example, the edge labeled 
means that an NP followed by a VP combine to make an S that spans the string from 0 to 
5. The symbol in an edge separates what has been found so far from what remains to be 
found.3 Edges with at the end are called complete edges. The edge 
[0,2, S -+ NP VP] 
says that an NP spans the string from 0 to 2 (the first two words) and that if we could find 
a VP to follow it, then we would have an S. Edges like this with the dot before the end are 
called incomplete edges, and we say that the edge is looking for a VP. 
It is because of the that edges are sometimes called dotted rules.

## [trang 830]

Section 22.3. Syntactic Analysis (Parsing) 801 
[O, 2 S + NP VP] [2,5 VF' --t 
 Verb NP.] 
Figure 22.6 Part of the chart for the sentence "The agent feels a breeze." All six vertices 
are shown, but only three of the edges that would make up a complete parse. 
function 
CHART-PARSE(WO~~S, grammar) returns chart 
chart 
c arrayto. . . 
 LENGTH(WO~~S)] of empty lists 
ADD-EDGE([O, 0, S' 
 + l S]) 
for 2 + 
from 
0 
to 
LENGTH(WO~~S) 
do 
SCANNER(Z, words[i]) 
return chart 
procedure 
ADD-EDGE(~~~~) 
/ * Add edge to chart, and see if it extends or predicts another edge. * / 
if edge not in 
chart[E~~(edge)] then 
append edge to 
chart[E~D(edge)] 
if edge has nothing after the dot then 
 EXTENDER(^^^^) 
else 
 PREDICTOR(^^^^) 
procedure SCANNERG, word) 
/ * For each edge expecting a word of this category here, extend the edge. * / 
for each [i, j, A -, a l B P] in chartlj] do 
if word is of category B then 
ADD-EDGE([i,j+l, 
A 
 + cy. 
B l P]) 
procedure 
PREDICTOR([Z, j, 
 A + a l B P]) 
/ * Add to chart any rules for B that could help extend this edge * / 
for each (B 
 i y) in 
REWRITES-FoR(B, grammar) do 
ADD- EDGE([^,^, 
 B 
 -4 
 T]) 
procedure 
 EXTENDER([^, k, B + y 
el) 
/ * See what edges can be extended by this edge * / 
eB c the edge that is the input to this procedure 
for each [i, j, A + a l B' p] in chartlj] do 
if B = B' then 
ADD-EDGE@, k, A + a eg l 
PI) 
Figure 22.7 The chart-parsing algorithm. S is the start sym~bol and S' is a new nontenni- 
nal symbol. chart[j] is the list of edges that end at vertex j. The Greek letters match a string 
of zero or more symbols. 
-1

## [trang 831]

802 Chapter 22. Communication 
Figure 22.7 shows the chart-parsing algorithm. The main idea is to combine the best of 
top-down and bottom-up parsing. The procedure PREDICTOR is top-down: it makes entries 
into the chart that say what symbols are desired at what locations. SCANNER is the bottom-up 
procedure that starts from the words, but it will use a word only to extend an existing chart 
entry. Similarly, EXTENDER builds constituents bottom-up, but only to extend an existing 
chart entry. 
We use a trick to start the whole algorithm: we add the edge [0, 0, St -+ . S] to the 
chart, where S is the grammar's start symbol, and St is a new symbol that we just invented. 
The call to ADD-EDGE causes the PREDICTOR to add edges for the rules that can yield an 
S-that is, [S -+ NP VP]. Then we look at the first constituent of that rule, NP, and add 
rules for every way to yield an NP. Eventually, the predictor adds, in a top-down fashion, all 
possible edges that could be used in the service of creating the final S. 
When the predictor for St is finished, we enter a loop that calls SCANNER for each 
word in the sentence. If the word at position j is a member of a category B that some edge is 
looking for at j, then we extend that edge, noting the word as an instance of B. Notice that 
each call to SCANNER can end up calling PREDICTOR and EXTENDER recursively, thereby 
interleaving the top-down and bottom-up processing. 
The other bottom-up component, 
 EXTENDER,^ takes a complete edge with left hand 
side B and uses it to extend any incomplete rule in the chart that ends where the complete 
edge starts if the incomplete rule is looking for a B. 
Figures 22.8 and 22.9 show a chart and trace of the algorithm parsing the sentence "I 
feel it" (which is an answer to the question "Do you feel a breeze?'). Thirteen edges (labeled 
a-m) are recorded in the chart, including five complete edges (shown above the vertices of the 
chart) and eight incomplete ones (below the vertices). Note the cycle of predictor, scanner, 
and extender actions. For example, the predictor uses the fact that edge (a) is looking for an 
S to license the prediction of an NP (edge b) and then a Pronoun (edge c). Then the scanner 
recognizes that there is a Pronoun in the right place (edge d), and the extender combines the 
incomplete edge b with the complete edge d to yield a new edge, e. 
The chart-parsing algorithm avoids building a large class of edges that would have been 
examined by the simple bottom-up procedure. Consider the sentence "The ride the horse gave 
was wild." A bottom-up parse would label "ride the horse" as a VP and then discard the parse 
tree when it is found not to fit into a larger S. But Eo does not allow a VP to follow "the," so 
the chart-parsing algorithm will never predict a VP at that point and thus will avoid wasting 
time building the VP constituent there. Algorithms that work from left to right and avoid 
LEFT-CORNER building these impossible constituents are called left-corner parsers, because they build up a 
parse tree that starts with the grammar's start symbol and extends down to the leftmost word 
in the sentence (the left corner). An edge is added to the chart only if it can serve to extend 
this parse tree. (See Figure 22.10 for an example.) 
The chart parser uses only polynomial time and space. It requires 0(kn2) space to store 
the edges, where n is the number of words in the sentence and k is a constant that depends 
Traditionally, our EXTENDER procedure has been called COMPLETER. This name is misleading, because the 
procedure does not complete edges: it takes a complete edge as input and extends incomplete edges.

## [trang 832]

Section 22.3. Syntactic Analysis (Parsing) 803 
a : S'/S 
 f VPNerb 
 j:AIP/P'ronoun 
b:S/NP VP g: VPNP NP 
c:NP/Pronoun 
Figure 22.8 Chart for a parse of I 
 1 feel 
2 it 3.'' The notation m:S means that edge m 
has an S on the left-hand side, while the 
notation)VP~,'Verb rearis that edge f has a VP on 
the left-hand side, but is looking for a Verb. There are five complete edges above the vertices 
and eight incomplete edges below. 
/ Edge 
 I Procedure 
 1 
a 
b 
c 
d 
e 
f 
g 
h 
i 
j 
k 
1 
m 
Figure 22.9 Trace of a parse of I 
 1 feel 
 2 it 3.'' For each edge a-m, we show the 
procedure used to derive the edge from other edges already in the chart. Some edges were 
omitted for brevity. 
~NITIALIZER 
 PREDICTOR(^) 
 PREDICTOR(^) 
SCANNER(C) 
 EXTENDER(^,^) 
 PREDICTOR(^) 
 PREDICTOR(^) 
 SCANNER(^) 
 EXTENDER(^,^) 
PREDICTOR&) 
SCANNERQ) 
 EXTENDER(^,^) 
 EXTENDER(^,^) 
- 
[O,O, S' 
 -4 
 as] 
[o,o, 
s -+ *NP VP] 
[O, 0, NP -+ 
 *Pronoun] 
[O, 1, NP -+ Pronoun*] 
[0,1, S -+ NP* VP] 
[I, 1, 
 v?' -+ 
 a Verb] 
[I, 1, 
vP -+ . I/P NP] 
[I, 2, V,P -+ Verb*] 
[l,2, VJP -+ VPaNP] 
[2,2, NP -+ 
 *Pronoun] 
[2.3, NP -+ 
 Pronouns] 
[1,3, 
 Vl' -+ VP NP*] 
[0,3, 
S -+ NP VP*]

## [trang 833]

804 Chapter 22. Communication 
NP RelClause 
The ride the horse gave was wild 
Figure 22.10 A left-corner parsing algorithm avoids predicting a VP starting with "ride," 
but does predict a VP starting with "was:' because the grammar expects a VP following an 
NP. The triangle over "the horse gave" means that the words have a parse as a RelClause, 
but with additional intermediate constituents that are not shown. 
on the grammar. When it can build no more edges it stops, so we know that the algorithm 
terminates (even when there are left-recursive rules). In fact, it takes time 0(n3) in the 
worst case, which is the best that can be achieved for context-free grammars. The bottleneck 
for CHART-PARSE is EXTENDER, which must try to extend each of O(n) incomplete edges 
ending at position j with each of O(n) complete edges starting at j, for each of n+ 1 different 
values of j. Multiplying these together, we get O(n3). This gives us something of a paradox: 
how can an O(n3) algorithm return an answer that might contain an exponential number of 
parse trees? Consider an example: the sentence 
"Fall leaves fall and spring leaves spring" 
is ambiguous because each word (except "and") can be either a noun or a verb, and "fall" and 
"spring" can be adjectives as well. Altogether, the sentence has four 
parses:5 
[S: [S: [NP: Fall leaves] fall] and [S: [NP: spring leaves] spring] ; 
[S: [S: [NP: Fall leaves] fall] and [S: spring [VP: leaves spring]] ; 
[S: [S: Fall [ VP: leaves fall]] and [S: [NP: spring leaves] spring] ; 
[S: [S: Fall [VP: leaves fall]] and [S: spring [VP: leaves spring]] . 
If we had n ambiguous conjoined subsentences, we would have 
2n ways of choosing parses 
for the 
sub sentence^.^ How does the chart parser avoid exponential processing time? There 
are actually two answers. First, the CHART-PARSE algorithm itself is actually a recognizer, 
not a parser. If there is a complete edge of the form [0, n, S -+ a .] in the chart, then 
we have recognized an S. Recovering the parse tree from this edge is not considered part of 
The parse [S: Fall [VP: leaves fall]] is equivalent to "Autumn abandons autumn." 
There also would be O(n!) ambiguity in the way the components conjoin with each other-for example, (X 
and (Y and 2)) versus ((X and Y) and 2). But that is another story, one that is told quite well by Church and 
Patil (1982).

## [trang 834]

Section 22.3. Syntactic Analysis (Parsing) 805 
CHART-PARSE'S job, but it can be done. Note, in the last line of EXTENDER, that we build 
up a as a list of edges, e~, not just a list of category names. So to convert an edge into a parse 
tree, simply look recursively at the component edges, converting each [i, j, X + a 
01 into 
the tree [X : a]. This is straightforward, but it gives us only one parse tree. 
The second answer is that if you want all possible parses, you'll have to dig deeper into 
the chart. While we're converting the edge [i, j, X 
 i a 
01 into the tree [X : a], we'll also 
look to see whether there are any other edges of the 
form [a, j, X 7- 
 P 01. If there are, 
these edges will generate additional parses. Now we have a choice of what to do with them. 
We could enumerate all the possibilities, and that means that the paradox would be resolved 
and we would require an exponential amount of time to list the parses. Or we could prolong 
PACKED FOREST the mystery a little longer and represent the parses with a structure called a packed forest, 
which looks like this: 
IS: [S: { [NP: Fall leaves] [ VP: fall] [NP , spring leaves] [ VP: spring] [NP: Fall] [ VP: leaves fall] [NP spring] [ VP: leaves spring] 
The idea is that each node can be either a regular pa.rse tree node or a set of tree nodes. 
This enables us to return a representation of an 
exponer~tial number of parses in a polynomial 
amount of space and time. Of course, when n = 2, there is not much difference between 2" 
and 2n, but for large n, such a representation offers coinsiderable saving. Unfortunately, this 
simple packed forest approach won't handle all the O(nY) ambiguity in how the conjunctions 
associate. Maxwell and Kaplan (1995) show how a more complex representation based on 
the principles of truth maintenance systems can pack th~e trees even tighter. 
S -t NPs VP ( ... 
NPs + Pronouns 
 1 Name 
1 Noun 
1 . . . 
NPo -+ Pronouno 
 1 Name 
1 Noun 
1 . . . 
VP -+ VP NPo / ... 
PP + Preposition NPo 
Pronouns + I 
1 you 
 1 he 
 1 she 
1 it / . . . 
Pronouno t me ( you ( him ( her 
1 it 
1 . . . 
S 7- 
 NP(Subjective) 1P 
I .. . . 
NP(case) 7- 
 Pronoun(case) ( Name ( Noun ( . . . 
VP -+ VP 
NP(Objectivle) 
I . . . 
PP + Preposition NP ( (Objec tive) 
Pronoun(Subjective) 7- I ( you ( he ( she 
1 it 
 1 . . . 
Pronoun(0bjective) 
 + me 
 1 you 
 1 him 
1 her 
 1 it 
 1 
Figure 22.11 Top: A BNF grammar for the language 
El, which handles subjective and 
objective cases in noun phrases and thus does not over-generate quite so badly. The portions 
that are identical to Eo have been omitted. Bottom: A definite clause grammar (DCG) of 
 El.

## [trang 835]

806 Chapter 22. Communication 
We saw in Section 22.2 that the simple grammar for 
£0 generates "I smell a stench and 
many other sentences of English. Unfortunately, it also generates many non-sentences such 
as "Me smell a stench." To avoid this problem, our grammar would have to know that "me" 
is not a valid NP when it is the subject of a sentence. Linguists say that the pronoun "I" is 
in the subjective case, and "me" is in the objective 
case.7 When we take case into account, 
we realize that the 
£0 grammar is not context-free: it is not true that any NP is equal to any 
other regardless of context. We can fix the problem by introducing new categories such as 
NPs and NPo, to stand for noun phrases in the subjective and objective case, respectively. 
We would also need to split the category Pronoun into the two categories Pronouns (which 
includes "I") and Pronouno (which includes "me"). The top part of Figure 22.1 1 shows the 
complete BNF grammar for case agreement; we call the resulting language 
 El. Notice that 
all the NP rules must be duplicated, once for NPs and once for NPo. 
Unfortunately, 
El still overgenerates. English and many other languages require agree- 
AGREEMENT ment between the subject and main verb of a sentence. For example, if "I" is the subject, then 
"I smell" is grammatical, but "I smells" is not. If "it" is the subject, we get the reverse. In 
English, the agreement distinctions are minimal: most verbs have one form for third-person 
singular subjects (he, she, or it), and a second form for all other combinations of person and 
number. There is one exception: "I am / you are / he is" has three forms. If we multiply these 
three distinctions by the two distinctions of NPs and NPo, we end up with six forms of NP. 
As we discover more distinctions, we end up with an exponential number. 
AUGMENT The alternative is to augment the existing rules of the grammar instead of introducing 
new rules. We will first give an example of what we would like an augmented rule to look 
like (see the bottom half of Figure 22.11) and then formally define how to interpret the rules. 
Augmented rules allow for parameters on nonterminal categories. Figure 22.11 shows how 
to describe 
El using augmented rules. The categories NP and Pronoun have a parameter 
indicating their case. (Nouns do not have case in English, although they do in many other 
languages.) In the rule for S, the NP must be in the subjective case, whereas in the rules for 
VP and PP, the NP must be in the objective case. The rule for NP takes a variable, case, 
as its argument. The intent is that the NP can have any case, but if the NP is rewritten as 
a Pronoun, then it must have the same case. This use of a variable-avoiding a decision 
where the distinction is not important-is what keeps the size of the rule set from growing 
exponentially with the number of features. 
DEFINITE CLAUSE 
GRAMMAR This formalism for augmentations is called definite clause grammar or DCG, because 
each grammar rule can be interpreted as a definite clause in Horn 
logic.8 First we will show 
how a normal, unaugmented rule can be interpreted as a definite clause. We consider each 
The subjective case is also sometimes called the nominative case and the objective case is sometimes called 
the accusative case. Many languages also have a dative case for words in the indirect object position. 
Recall that a definite clause, when written as an implication, has exactly one atom in its consequent, and a 
conjunction of zero or more atoms in its antecedent. Two examples are A 
A B 
 + C and just C.

## [trang 836]

Section 22.4. Augmented Grammars 807 
category symbol to be a predicate on strings, so that .IVP(s) is true if the string s forms an 
NP. The CFG rule 
S + NP VP 
is shorthand for the definite clause 
NP(sl) A VP(s2) 
+ S(sl + s2) 
Here sl +s2 denotes the concatenation of two strings, so this lule says that if the string sl is an 
NP and the string s2 is a VP, then their concatenation is an :5', which is exactly how we were 
already interpreting the CFG rule. It is important to 
note that DCGs allow us to falk about 
parsing as logical inference. This makes it possible to reason about languages and strings 
in many different ways. For example, it means we can do bottom-up parsing using forward 
chaining or top-down parsing using backward chaining. We will see that it also means that 
we can use the same grammar for both parsing and generation. 
The real benefit of the DCG approach is that we can augment the category symbols with 
additional arguments other than the string argument. For example, the rule 
NP(case) --t 
 Pronoun(case) 
is shorthand for the definite clause 
This says that if the string sl is a Pronoun with case specified by the variable case, then sl 
is also an IVP with the same case. In general, we can augment a category symbol with any 
number of arguments, and the arguments are parameters that are subject to unification as in 
regular Horn clause inference. 
There is a price to pay for this convenience: vve are providing the grammar writer 
with the full power of a theorem-prover, so we give up the guarantees of O(n3) syntactic 
parsing; parsing with augmentations can be NP-complete or (even undecidable, depending on 
the augmentations. 
A few more tricks are necessary to make DCG work; for example, we need a way to 
specify terminal symbols, and it is convenient to have a way not to add the automatic string 
argument. Putting everything together, we define definite clause grammar as follows: 
The notation X 
 + Y Z . . . translates as Y (sl) A 
 Z(:i2) A . . . 
 * X(sl + s2 + . . .). 
The notation X 
 -4 Y 1 Z ( . . . translates as Y (s) V Z(s) V . . . 
 + X(s). 
In either of the preceding rules, any nonterminal symbol Y can be augmented with 
one or more arguments. Each argument can be a variable, a constant, or a function 
of arguments. In the translation, these arguments precede the string argument (e.g., 
NP (case) translates as NP(case, sl)). 
e The notation {P(. . .)} can appear on the right-hand slide of a rule and translates ver- 
batim into P(. . .). This allows the grammar writer to insert a test for P(. . .) without 
having the automatic string argument added. 
e The notation X 
 + word translates as 
X([word]). 
The problem of subject-verb agreement could also be handled with augmentations, but we 
defer that to Exercise 22.2. Instead, we address a harder problem: verb subcategorization.

## [trang 837]

808 Chapter 22. Communication 
( Verb 
 1 Subcats 
 I Example Verb Phrase 
 I 
give 
smell [NPI 
[Adjective] 
[PPI 
give the gold in 3 3 to me 
give me the gold 
smell a wumpus 
smell awful 
smell like a wumpus 
[Adjective] 
[PPI 
[NPI 
is smelly 
is in 2 2 
is a pit 
1 I 
died 
111 died 
[ believe 
 1 [sl 
 1 believe the wumpus is dead 
 I 
I I 
Figure 22.12 Examples of verbs with their subcategorization lists. 
Verb subcategorization 
El is an improvement over Eo, but the 
El grammar still overgenerates. One problem is in the 
way verb phrases are put together. We want to accept verb phrases like "give me the gold" 
and "go to 1 2.'' All these are in 
El, but unfortunately so are "go me the gold and "give to 
1 2." The language I2 eliminates these VPs by stating explicitly which phrases can follow 
~UBCATEGORIZATION which verbs. We call this list the subcategorization list for the verb. The idea is that the 
category Verb is broken into subcategories---one for verbs that have no object, one for verbs 
that take a single object, and so on. 
SUBCATEGORIZATION 
LIST To implement this idea, we give each verb a subcategorization list that lists the verb's 
COMPLEMENTS complements. A complement is an obligatory phrase that follows the verb within the verb 
phrase. So in "Give the gold to me," the NP "the gold" and the PP "to me" are complements 
of 
"gi~e."~ We would write this as 
Verb([NP, PP]) -+ give 
 1 hand 
 1 . . . 
It is possible for a verb to have several different subcategorizations, just as it is possible 
for a word to belong to several different categories. In fact, "give" also has the subcatego- 
rization list [NP, NP], as in "Give me the gold." We can treat this like any other kind of 
ambiguity. Figure 22.12 gives some examples of verbs and their subcategorization lists (or 
subcats for short). 
To integrate verb subcategorization into the grammar, we take three steps. The first 
step is to augment the category VP to take a subcategorization argument, 
 VP(subcat), that 
indicates the list of complements that are needed to form a complete VP. For example, 
"give" can be made into a complete VP by adding [NP, PP], "give the gold" can be made 
complete by adding [PP], and "give the gold to me" is already a complete VP; therefore its 
This is one definition of complenzent, but other authors have different terminology. Some say that the subject 
of the verb is also a complement. Others say that only the prepositional phrase is a complement and that the noun 
phrase should be called an argument.

## [trang 838]

Section 22.4. Augmented Grammars 809 
subcategorization list is the empty list, [I. That gives us these: rules for VP: 
VP(subcat) + Verb (subcat) 
I 
 VP(subcat + [NP]) 
NP(0bjective) 
I 
 VP(subcat + [Adjective]) Adjectiue 
1 
 VP(subcat + [PP]) PP . 
The last line can be read as "A VP with a given subcat list, subcat, can be formed by an 
embedded VP followed by a PP, as long as the embedded VP has a subcat list that starts 
with the elements of the list subcat and ends with the symbol PP." For example, a VP([]) is 
formed by a 
 VP([PP]) followed by a PP. The first line says that a VP with 
subcategoriza- 
tion list subcat can be formed by a Verb with the same subcategorization list. For example, a 
VP([NP]) can be fomied by a 
 Verb([NP]). One example of such a verb is "grab," so "grab 
the gold" is a VP([]). 
The second step is to change the rule for S to say that it requires a verb phrase that has 
all its complements and thus has the subcat list [I. This means that "I grab the gold is a legal 
sentence, but "You give" is not. The new rule, 
can be read as "A sentence can be composed of a NP in the subjective case, followed by a 
VP that has a null subcat list." Figure 22.13 shows a parse tree using this grammar. 
The third step is to remember that, in addition to complements, verb phrases (and other 
ADJUNCTS phrases) can also take adjuncts, which are phrases that are not licensed by the individual verb 
but rather may appear in any verb phrase. Phrases representing time and place are adjuncts, 
because almost any action or event can have a time or place. For example, the adverb "now" 
in "I smell a wumpus now" and the PP "on Tuesday" in "give me the gold on Tuesday" are 
adjuncts. Here are two rules that allow propositional and adverbial adjuncts on any VP: 
VP(subcat) -i 
 VP(subcat) PP 
I 
 VP(subcat) Adverb 
Generative capacity of augmented grammars 
RULESCHEMA Each augmented rule is a rule schema, that stands for a set of rules, one for each. possible 
combination of values for the augmented constituents. The generative capacity of augmented 
grammars depends on the number of combinations. If there is a finite number, then the 
augmented grammar is equivalent to a context-free grammar: the rule schema could be re- 
placed with individual context-free rules. But if there are an infinite number of values, then 
augmented grammars can represent non-context-free 
limguages. For example, the context- 
sensitive language anbncn can be represented as: 
S(n> + 
 C(n) 
A(l) -+ a A(n + 1) + a A(n) 
B(l) + b B(n+ 1) + b B(n) 
C(1) -+ c C(n + 1) + c C(n)

## [trang 839]

810 Chapter 22. Communication 
I Pronoun 
 Verb([NP,NP]) Pronoun Article Noun I 
You give me the gold 
Figure 22.13 Parse tree for "You give me the gold" showing subcategorization of the verb 
and verb phrase. 
So far, we have only looked at the syntactic analysis of language. In this section, we turn to 
the semantics-the extraction of the meaning of utterances. For this chapter we are using 
first-order logic as our representation language, so semantic interpretation is the process of 
associating an FOL expression with a phrase. Intuitively, the meaning of the phrase "the 
wumpus" is the big, hairy beast that we represent in logic as the logical term Wumpusl, and 
the meaning of "the wumpus is dead" is the logical sentence Dead ( 
Wumpusl). This section 
will make that intuition more precise. We'll start with a simple example: a rule for describing 
grid locations: 
NP 
 4 Digit Digit . 
We will augment the rule by adding to each constituent an argument representing the seman- 
tics of the constituent. We get 
NP([x, y]) + Digit(x) Digit(y) . 
This says that a string consisting of a digit with semantics x followed by another digit with 
semantics y forms an NP with semantics [x, y], which is our notation for a square in the grid. 
Notice that the semantics of the whole NP is composed largely of the semantics of the 
constituent parts. We have seen this idea of compositional semantics before: in logic, the 
meaning of PA Q is determined by the meaning of P, Q, and A; in arithmetic, the meaning of 
x+ y is determined by the meaning of x, y, and +. Figure 22.14 shows how DCG notation can 
be used to augment a grammar for arithmetic expressions with semantics and Figure 22.15

## [trang 840]

Section 22.5. Semantic Interpretation 811 
Exp(x) -+ Exp(x1) 
Operator(op) 
Exp(x2) {x .= 
Apply (op, 
XI, 
22)) 
EXP(X) -+ 
 ( 
EXP(X) 
Exp (x) -+ 
 Number(x) 
Number (x) 
+ Digit (x) 
Number(x) 
-4 
 Number(xl) Digit (xz) {x = 10 x 
 XI + xz} 
Digit(%) + x {O 
 5 x 
5 9) 
Operator(x) -+ x 
{xE{+,-,+, x}) 
Figure 22.14 A grammar for arithmetic expressions, augmented with semantics. Each 
variable 
xi represents the semantics of a constituent. 
Note the use of the {test} notation to 
define logical predicates that must be satisfied, but that are not constituents. 
3 
 +4 
- 2 
 1 
Figure 22.15 Parse tree with semantic interpretations for 
the string "3 + (4 t 2)". 
shows the parse tree for 3 + (4 t 2) according to this grammar. The root of the parse tree is 
Exp(5), an expression whose semantic interpretation is 5. 
The semantics of an English fragment 
We are now ready to write the semantic augmentations for a fragment of English. We start 
by determining what semantic representations we want to associate with what phrases. We 
will use the simple example sentence "John loves Mary." The NP "John" should have as 
its semantic interpretation the logical term John, and the sentence as a whole should have 
as its interpretation the logical sentence 
 Loves(John, Mary:). That much seems clear. The 
complicated part is the VP "loves Mary." The semantic interpretation of this phrase is neither 
a logical term nor a complete logical sentence. Intuitively, "loves Mary" is a description that

## [trang 841]

812 Chauter 22. Communication 
might or might not apply to a particular person. (In this case, it applies to John.) This means 
that "loves Mary" is a predicate that, when combined with a term that represents a person 
(the person doing the loving), yields a complete logical sentence. Using the A-notation (see 
page 248), we can represent "loves Mary" as the predicate 
Ax Loves(x, Mary) . 
Now we need a rule that says "an NP with semantics obj followed by a VP with semantics 
re1 yields a sentence whose semantics is the result of applying re1 to obj:" 
The rule tells us that the semantic interpretation of "John loves Mary" is 
(Ax Loves(x, Mary)) (John) , 
which is equivalent to Loves (John, Mary). 
The rest of the semantics follows in a straightforward way from the choices we have 
made so far. Because VPs are represented as predicates, it is a good idea to be consistent and 
represent verbs as predicates as well. The verb "loves" is represented as Ay Ax Loves(x, y), 
the predicate that, when given the argument Mary, returns the predicate Ax Loves (x, Mary). 
The VP -+ Verb NP rule applies the predicate that is the semantic interpretation 
of the verb to the object that is the semantic interpretation of the NP to get the semantic 
interpretation of the whole VP. We end up with the grammar shown in Figure 22.16 and the 
parse tree shown in Figure 22.17. 
S(rel(obj)) -+ NP(obj) VP(re1) 
VP(re1 (obj)) t Verb(re1) NP(obj) 
NP(obj) -+ 
 Name(obj) 
Name(John) t John 
Name(Mary) + Mary 
Verb(Ay Ax Loves (x, y)) -+ loves 
Figure 22.16 A grammar that can derive a parse tree and semantic interpretation for 'Yohn 
loves MaryW(and three other sentences). Each category is augmented with a single argument 
representing the semantics. 
Time and tense 
Now suppose we want to represent the difference between "John loves Mary" and "John 
loved Mary." English uses verb tenses (past, present, and future) to indicate the relative time 
of an event. One good choice to represent the time of events is the event calculus notation of 
Section 10.3. In event calculus, our two sentences have the following interpretations: 
e E Loves (John, Mary) A During (Now, e) ; 
e 
E Loves( John, Mary) A After (Now , e) .

## [trang 842]

Section 22.5. Semantic Interpretation 
 -- 813 
S(Loves(John,Mary)) 
NP (John) NP(Mary) 
I 
Name(John) Verb(hy hx Loves(x,y)) Na!me(Mary) 
I 
John 
I 
loves 
I 
Mary 
I Figure 22.17 A parse tree with semantic 
interpretati~ons 
for the string "John loves Mary". -- 
This suggests that our two lexical rules for the words "l~oves" and "loved" should be these: 
Verb(Ay Ax e E 
Loves(John, Mary) A 
During(Now, e)) -+ loves ; 
Verb(Ay Ax e E Loves(x, y) 
A 
After(Now, e)) 4 loved . 
Other than this change, everything else about the grammar remains the same, which is en- 
couraging news; it suggests we are on the right track if we can so easily add a complication 
like the tense of verbs (although we have just scratched the surface of a complete grammar for 
time and tense). With this success as a warm-up, we are now ready to tackle a much harder 
representation problem. 
Quantification 
Consider the sentence "Every agent smells a wumpus." The sentence is actually ambiguous; 
the preferred meaning is that the agents might be smelling different wumpuses, but an alterna- 
tive meaning is that there is a single wumpus that everyone snnells. 
lo The two interpretations 
can be represented as follows: 
Va 
a€ Agents 
 + 
3 w w E Wumpuses 
A 3 e e E Smell (a, w) A 
Durzng(Now, e) ; 
3 w w E Wumpuses V a a E Agents =+ 
3 e e E Smell (a, w) A 
 Durzng(Now, e) . 
We will defer the problem of ambiguity and for now look only at tlie first interpretation. We'll 
try to analyze it compositionally, breaking it into the 
NIP and VF components: 
Every agent NP(V a a E Agents =+ P) 
smells a wumpus VP(3 w w E Wumpuses A 
3 e (e E Smell(a, w) A 
During(Now, e)) . 
Right away, there are two difficulties. First, the  semantic:^ of the entire sentence appears to be 
the semantics of the NP, with the semantics of the VP filling in the P part. That means that 
we cannot form the semantics of the sentence with rel(obj). We could do it with obj (rel), 
which seems a little odd (at least at first glance). The second problem is that we need to get 
lo If this interpretation seems unlikely, consider 'Every Protestant believes in a just God."

## [trang 843]

814 Chapter 22. Communication 
the variable a as an argument of the relation Smell. In other words, the semantics of the 
sentence is formed by plugging the semantics of the VP into the correct argument slot of the 
NP, while also plugging the variable a from the NP into the correct argument slot of the 
semantics of the VP. It looks as if we need two functional compositions and promises to 
be rather confusing. The complexity stems from the fact that the semantic structure is very 
different from the syntactic structure. 
To avoid this confusion, many modern grammars take a different tack. They define an 
INTERMEDIATE FORM intermediate form to mediate between syntax and semantics. The intermediate form has 
two key properties. First, it is structurally similar to the syntax of the sentence and thus can 
be easily constructed through compositional means. Second, it contains enough information 
that it can be translated into a regular first-order logical sentence. Because it sits between 
QuAsl-LOGcAL FORM the syntactic and logical forms, it is called a quasi-logical form." In this section, we will 
use a quasi-logical form that includes all of first-order logic and is augmented by lambda 
QUANTIFIEDTERM expressions and one new construction, which we will call a quantified term. The quantified 
term that is the semantic interpretation of "every agent" is written 
[V a a E Agents] . 
This looks like a logical sentence, but it is used in the same way that a logical term is used. 
The interpretation of "Every agent smells a wumpus" in quasi-logical form is 
3 e (e E Smell([V a a E Agents], [3 w w E 
 Wumpuses]) A 
During(Now, e)) 
To generate quasi-logical form, many of our rules remain unchanged. The rule for S still 
creates the semantics of the S with re1 (obj) . Some rules do change; the lexical rule for "a" is 
and the rule for combining an article with a noun is 
This says that the semantics of the NP is a quantified term, with a quantifier specified by the 
article, with a new variable x, and with a proposition formed by applying the semantics of the 
noun to the variable x. The other rules for NP are similar. Figure 22.18 shows the semantic 
types and example forms for each syntactic category under the quasi-logical form approach. 
Figure 22.19 shows the parse of "every agent smells a wumpus" using this approach, and 
Figure 22.20 shows the complete grammar. 
Now we need to convert the quasi-logical form into real first-order logic by turning 
quantified terms into real terms. This is done by a simple rule: For each quantified term 
[q x P(x)] within a quasi-logical form QLF, replace the quantified term with x, and replace 
QLF with qx P(x) op QLF, where op is 
 + when q is 'd and is A when q is 3 or 3!. For 
example, the sentence "Every dog has a day" has the quasi-logical form: 
3 e (e E Has([Vd d E Dogs], [3 a a 
E Days], Now)) . 
l1 Some quasi-logical forms have the third property that they can succinctly represent ambiguities that could be 
represented in logical form only by a long disjunction.

## [trang 844]

Section 22.5. Semantic Interpretation 815 
Category Semantic Type ( Example 
 Tuasi-~o~ical Form 
sentence 
object 
object2 + sentence 
object -+ sentence 
objectn -+ sentence 
I sleep. 
a dog 
in [2,2] 
that sees nne 
sees me 
3 e e E 
 Sleep(Speaker) 
A During (Now, e) 
13 
 d 
Dog(d)l 
Xx 
 Wx, 12,211 
,Ax 3 e e E Sees (x, Speaker) 
A During (Now, e) 
,Ax 3 e e E Sees(x, Speaker) 
A During (Now, e) 
Adjective 
Adverb 
Article 
Conjunction 
Digit 
Noun 
Preposition 
Pronoun 
Verb 
object -+ sentence 
event -+ sentence 
quantifier 
sentence2 -+ sentence 
object 
object -+ sentence 
object2 + sentence 
object 
objectn + sentence 
smelly 
today 
the 
and 
7 
wumpus 
in 
I 
eats 
Xx Smelly (x) 
.Ae During (e, Today) 
3 ! 
,AP, (P 
A 4) 
'7 
.Ax IL: E Wumpuses 
.Ax Xy In(%, y) 
Speaker 
,AyXxSe 
e€Eats(x,y) 
A During (Now, e) 
Figure 22.18 Table showing the type of quasi-logical form expression for each syntactic 
category. The notation t t r denotes a function that takes an argument of type t and returns 
a result of type I-. For example, the semantic type for Preposition is object2 -+ sentence, 
which means that the semantics of a preposition is a function thlt, when applied to two logical 
objects, will yield a logical sentence. 
We did not specify which of the two quantified terms gets pulled out first, so there are actually 
two possible logical interpretations: 
b'd 
 d~Dogs 
+ 3a 
aEDaysA3e 
e€Has(d,a,JJow); 
3a aEDays Ab'd 
 d~Dogs 
+ 3e 
e€Has(d,a,JJow). 
The first one says that each dog has his own day, while the second says that there is a special 
day that all dogs share. Choosing between them is a job for disambiguation. Often, the 
left-to-right order of the quantified terms matches the left-to-right order of the quantifiers, 
but other factors come into play. The advantage of quasi-logical form is that it succinctly 
represents all the possibilities. The disadvantage is that it do~esn't help you choose between 
them; for that we need the full power of disambiguation using all sources of evidence. 
Pragmatic Interpretation 
We have shown how an agent can perceive a string of words arid use a grammar to derive 
a set of possible semantic interpretations. Now we address the problem of completing the 
interpretation by adding context-dependent information about the current situation to each 
candidate interpretation.

## [trang 845]

816 Chapter 22. Communication 
Every agent smells a wumpus 
Figure 22.19 Parse tree for the sentence "Every agent smells a wumpus," showing both 
syntactic structure and semantic interpretations. 
NP(sem) -+ 
 Pronoun(sem) 
NP(sem) -t 
 Name(sem) 
NP([q x sem(x)]) t 
Article(q) 
Noun(sem) 
NP([qx obj A rel(x)]) + NP([qx obj]) PP(re1) 
NP([q x obj 
A re1 (x)]) -+ NP([q x obj]) 
RelClause(re1) 
NP([seml, semz]) -+ 
Digit(sem1) 
Digit(sem2) 
RelClause(sem) -t that VP(sem) 
PP(Xx re1 (x, obj)) -+ 
 Preposition(rel) NP(obj) I 
Figure 22.20 A grammar with semantics in quasi-logical form.

## [trang 846]

Section 22.5. Semantic Interpretation 8 17 
The most obvious need for pragmatic information is in resolving the meaning of in- 
INDEXICALS dexicals, which are phrases that refer directly to the current situation. For example, in the 
sentence "I am in Boston today," the interpretations of the indexicals "I" and "today" depend 
on who uttered the sentence when. We represent indexicals by "constants" (such as Speaker) 
which actually are fluents-that is, they depend on th~e situation. The hearer who perceives 
a speech act should also perceive who the speaker is and use this information to resolve the 
indexical. For example, the hearer might know 
T((Speaker = AgentB), Now). 
A command such as "go to 2 2" implicitly refers to the hearer. So far, our grammar for 
S covers only declarative sentences. We can easily extend it to cover 
commands.12 
A command can be formed from a VP, where the subject is implicitly the hearer. We 
need to distinguish commands from statements, so we alter the nlles for S to include the type 
of speech act as part of the quasi-logical form: 
S(Statement(Speaker, 
rel(obj))) i NP(obj) VP(re1) 
S( Command (Speaker, re1 (Hearer))) -+ VP(re1) . 
So the quasi-logical form for "Go to 2 2" is13 
Command (3 e e E 
 Go(Hearer, [2,2])) . 
Language generation with DCGs 
So far, we have concentrated on parsing language, not on geinerating it. Generation is a topic 
of similar richness. Choosing the right utterance to express a proposition involves many of 
the same choices that parsing the utterance does. 
Remember that a DCG is a logical programming system that specifies constraints be- 
tween a string and the parse of a string. We know that a logic programming definition 
of the Append predicate can be used both to tell us that in 
 Append([l, 21, [3], x) we have 
x = [1, 2,3] and to enumerate the values of x and y that make 
Append(z, y, 
[I, 2,3]) true. 
In the same way, we can write a definition of S that can be used in two ways: to parse, we 
ask S(sem, [John, Loves, Mary]) and get back sem, = 
Loves(John, Mary); to generate, 
we ask 
 S(Loves(John, Mary), words) and get back words = [John, Loves, Mary]. We 
can also test a grammar by asking S(sem, words) and getting back as an answer a stream of 
[sem, words] pairs that are generated by the grammar. 
This approach works for the simple grammars in this chapter, but there can be difficul- 
ties in scaling up to larger grammars. The search strategy used by the logical inference engine 
is important; depth-first strategies can lead to infinite loops. Some care must be taken in the 
l2 To implement a complete communicating agent we would also need a grammar of questions. Questions are 
beyond the scope of this book because they impose long-distance dependencies between constituents. For 
example, in "Whom did the agent tell you to give the gold to?'the final word "to" should be parsed as a PP 
with a missing NP; the missing NP is licensed by the first word of the sentence, "who." A complex system of 
augmentations is used to make sure that the missing NPs match up with the licensing words. 
l3 Note that the quasi-logical form for a command does not include the time of the event (e.g.; During (Now, e)). 
That is because the "go" is actually the untensed version of the word, not the present tense version. You can't tell 
the difference with "go," but observe that the correct form of a command is "Be good!" (using the untensed form 
"be"), not "Are good!" To ensure the correct tense is used, we could augment VPs with a tense argument and 
write VP(rel; untensed) on the right-hand side of the command rule.

## [trang 847]

818 Chapter 22. Communication 
exact details of the semantic form. It could be that a given grammar has no way to express the 
logical form X A Y for some values of X and Y, but can express Y A X; this suggests that 
we need a way to canonicalize semantic forms, or we need to extend the unification routine 
so that X A Y can unify with Y A X. 
Serious work in generation tends to use more complex generation models that are dis- 
tinct from the parsing grammar and offer more control over exactly how components of the 
semantics are expressed. Systemic grammar is one approach that makes it easy to put empha- 
sis on the most important parts of the semantic form. 
22.6 AMBIGUITY AND DISAMBIGUATION 
In some cases, hearers are consciously aware of ambiguity in an utterance. Here are some 
examples taken from newspaper headlines: 
Squad helps dog bite victim. 
Helicopter powered by human flies. 
Once-sagging cloth diaper industry saved by full dumps. 
Portable toilet bombed; police have nothing to go on. 
British left waffles on Falkland Islands. 
Teacher strikes idle kids. 
Milk drinkers are turning to powder. 
Drunk gets nine months in violin case. 
But most of the time the language we hear seems unambiguous. Thus, when researchers first 
began to use computers to analyze language in the 1960s they were quite surprised to learn 
that almost every utterance is highly ambiguous, even though the alternative interpretations 
might not be apparent to a native speaker: A system with a large grammar and lexicon might 
find thousands of interpretations for a perfectly ordinary sentence. Consider "The batter hit 
the ball," which seems to have an unambiguous interpretation in which a baseball player 
strikes a baseball. But we get a different interpretation if the previous sentence is "The mad 
scientist unleashed a tidal wave of cake mix towards the ballroom." This example relies on 
LEXICALAMBIGUITY lexical ambiguity, in which a word has more than one meaning. Lexical ambiguity is quite 
common; "back" can be an adverb (go back), an adjective (back door), a noun (the back of 
the room) or a verb (back up your files). "Jack" can be a name, a noun (a playing card, a 
six-pointed metal game piece, a nautical flag, a fish, a male donkey, a socket, or a device for 
raising heavy objects), or a verb (to jack up a car, to hunt with a light, or to hit a baseball 
hard). 
SYNTACTIC 
AMBIGUITY Syntactic ambiguity (also known as structural ambiguity) can occur with or without 
lexical ambiguity. For example, the string "I smelled a wumpus in 2,2" has two parses: one 
where the prepositional phrase "in 2,2" modifies the noun and one where it modifies the verb. 
SEMANTIC 
AMBIGUITY The syntactic ambiguity leads to a semantic ambiguity, because one parse means that the 
wumpus is in 2,2 and the other means that a stench is in 2,2. In this case, getting the wrong 
interpretation could be a deadly mistake.

## [trang 848]

Section 22.6. Ambiguity and Disambiguation 819 
Semantic ambiguity can occur even in phrases with ncl lexical or syntactic ambiguity. 
For example, the noun phrase "cat person" can be someone who likes felines or the lead of 
the movie Attack of the Cat People. A "coast road" can be a road that follows the coast or one 
that leads to it. 
Finally, there can be ambiguity between literal and figurative meanings. Figures of 
speech are important in poetry, but are surprisingly co~mmon in everyday speech as well. A 
METONYMY metonymy is a figure of speech in which one object is used to stand for another. When 
we hear "Chrysler announced a new model," we do not interpret it as saying that compa- 
nies can talk; rather we understand that a spokesperson representing the company made the 
announcement. Metonymy is common and is often interpreted unconsciously by human hear- 
ers. Unfortunately, our grammar as it is written is not so facile. To handle the semantics of 
metonymy properly, we need to introduce a whole new level of ambiguity. We do this by pro- 
viding two objects for the semantic interpretation of evely phrase in the sentence: one for the 
object that the phrase literally refers to (Chrysler) and one for th~e metonymic reference (the 
spokesperson). We then have to say that there is a relation between the two. In our current 
grammar, "Chrysler announced" gets interpreted as 
3 x, e x = Chrysler A e 
E 
 Announce(x) A 
Agcter(Now, e) . 
We need to change that to 
3 m, x, e x = Chrysler 
A e E 
Announce(m) A 
After(Now, e) 
A 
Metonymy(m, x) . 
This says that there is one entity x that is equal to Ch~rysler, and another entity m that did 
the 
annollncing, and that the two are in a metonymy relation. The next step is to define what 
kinds of metonymy relations can occur. The simplest case is when there is no metonymy at 
all-the literal object J: and the metonymic object m are identical: 
For the Chrysler example, a reasonable generalization is that an organization can be used to 
stand for a spokesperson of that organization: 
V m, x x E Organizations A 
Spokesperson(m, x) Metonymy (m, x) . 
Other metonymies include the author for the works (I read Shakespeare) or more generally 
the produces for the product (I drive a Honda) and the part 
for the whole (The Red Sox need 
a strong arnz). Some examples of metonymy, such as "The ham sandwich on Table 4 wants 
another beer," are more novel and are interpreted with respect to a situation. 
The rules we have outlined here allow us to construct an explanation for "Chrysler 
announced a new model," but the explanation doesn't follow by logical deduction. We need 
to use probabilistic or nonmonotonic reasoning to come up with candidate explanations. 
METAPHOR A metaphor is a figure of speech in which a phrase with one literal meaning is used to 
suggest a different meaning by way of an analogy. 
 Mast people think of metaphor as a tool 
used by poets that does not play a large role in everyday text. However, a number of basic 
metaphors are so common that we do not even recognize them as such. One such metaphor 
is the idea that more is up. This metaphor allows us to say that piices have risen, climbed, or

## [trang 849]

820 Chapter 22. Communication 
skyrocketed, that the temperature has dipped or fallen, that one's confidence has plummeted, 
or that a celebrity's popularity has jumped or soared. 
There are two ways to approach metaphors like ths. One is to compile all knowledge 
of the metaphor into the lexicon-to add new senses of the words "rise," "fall," "climb," and 
so on, that describe them as dealing with quantities on any scale rather than just altitude. 
This approach suffices for many applications, but it does not capture the generative character 
of the metaphor that allows humans to use new instances such as "nosedive" or "blasting 
through the roof" without fear of misunderstanding. The second approach is to include ex- 
plicit knowledge of common metaphors and use them to interpret new uses as they are read. 
For example, suppose the system knows the "more is up" metaphor. That is, it knows that 
logical expressions that refer to a point on a vertical scale can be inteipreted as being about 
corresponding points on a quantity scale. Then the expression "sales are high would get 
a literal interpretation along the lines of 
 Altitude(Sales, High), which could be interpreted 
metaphorically as Quantity (Sales, Much). 
Disambiguation 
As we said before, disambiguation is a question of diagnosis. The speaker's intent to com- 
municate is an unobserved cause of the words in the utterance, and the hearer's job is to work 
backwards from the words and from knowledge of the situation to recover the most likely 
intent of the speaker. In other words, the hearer is solving for 
argmax Likelihood (intent 
I words, situation) , 
intent 
where Likelihood can either be probability or any numeric measure of preference. Some sort 
of preference is needed because syntactic and semantic interpretation rules alone cannot iden- 
tify a unique correct interpretation of a phrase or sentence. So we divide the work: syntactic 
and semantic interpretation is responsible for enumerating a set of candidate interpretations, 
and the disambiguation process chooses the best one. 
Note that we talk about the intent of the speech act, not just the actual proposition that 
the speaker is proclaiming. For example, after hearing a politician say, "I am not a crook," we 
might assign a probability of only 50% to the proposition that the politician is not a criminal, 
and 99.999% to the proposition that the speaker is not a hooked shepherd's staff. Still, we 
assign a higher probability to the interpretation 
Assert(Speaker, 
 speaker E Criminals)) 
because this is a more likely thing to say. 
Consider again the ambiguous example "I smelled a wumpus in 2,2." One preference 
RIGHTASSOCIATION heuristic is the rule of right association, which says that when it is time to decide where in 
the parse tree to place the PP "in 
2,2," we should prefer to attach it to the rightmost existing 
constituent, which in this case is the NP "a wumpus." Of course, this is only a heuristic; for 
the sentence "I smelled a wumpus with my nose," the heuristic would be outweighed by the 
fact that the NP "a wumpus with my nose" is unlikely. 
Disambiguation is made possible by combining evidence, using all the techniques for 
knowledge representation and uncertain reasoning that we have seen throughout this book.

## [trang 850]

Section 22.7. Discourse Understanding 82 1 
We can break the knowledge down into four models: 
1. The world model: the likelihood that a 
proposititon occurs in the world. 
2. The mental model: the likelihood that the speaker forms the intention of communicat- 
ing a certain fact to the hearer, given that it occurs. This approach combines models of 
what the speaker believes, what the speaker believes the hearer believes, anci so on. 
3. The language model: the likelihood that a certain string of words will be chosen, given 
that the speaker has the intention of communicating a certain fact. The CFG and DCG 
models presented in this chapter have a Boolean model of likelihood: either a string can 
have a certain interpretation or it cannot. In the next chapter, we will see a probabilistic 
version of CFG that makes for a more informed language model for disambiguation. 
4. The acoustic model: the likelihood that a particular sequence of sounds will be gener- 
ated, given that the speaker has chosen a given string of words. Section 15.6 covered 
speech recognition. 
DISCOURSE A discourse is any string of language-usually one 
that is more than one sentence long. Text- 
books, novels, weather reports and conversations are all discourses. So far we have largely 
ignored the problems of discourse, preferring to dissect language into individual sentences 
that can be studied in vitro. This section studies sentences in their native habitat. We will 
look at two particular subproblems: reference resolution and coherence. 
Reference resolution 
REFERENCE 
RESOLUTION Reference resolution is the interpretation of a pronoun or a definite noun phrase that refers 
to an object in the world.14 The resolution is based cln 
 knctwledge of the world and of the 
previous parts of the discourse. Consider the passage 
"John flagged down the waiter. He ordered a hani sandwich." 
To understand that "he" in the second sentence refers to John, we need to have understood 
that the first sentence rnentions two people and that John is playing the role of a customer and 
hence is likely to order, whereas the waiter is not. Usually, reference resolution is a matter 
of selecting a referent from a list of candidates, but sometimes it involves the creation of new 
candidates. Consider the following sentence: 
"After John proposed to Marsha, they found a preacher and got married. For the 
honeymoon, they went to Hawaii." 
Here, the definite noun phrase "the honeymoon" refers to something that was only implicitly 
alluded to by the verb "married." The pronoun "they" rtefers to a group that was not explicitly 
mentioned before: John and Marsha (but not the preacher). 
l4 In linguistics, reference to something that has already been introduced is called anaphoric reference. Refer- 
ence to something yet to be introduced is called cataphoric reference, as with the pronoun "he" in "When he won 
his first tournament, Tiger was 20."

## [trang 851]

822 Chapter 22. Communication 
Choosing the best referent is a process of disambiguation that relies on combining a 
variety of syntactic, semantic, and pragmatic information. Some clues are in the form of 
constraints. For example, pronouns must agree in gender and number with their antecedents: 
"he" can refer to John, but not Marsha; "they" can refer to a group, but not a single person. 
Pronouns must also obey syntactic constraints for reflexivity. For example, in "He saw him 
in the mirror" the two pronouns must refer to different people, whereas in "He saw himself," 
they must refer to the same person. There are also constraints for semantic consistency. In 
"He ate it," the pronoun "he" must refer to something that eats and "it" to something that can 
be eaten. 
Some clues are preferences that do not always hold. For example, when adjacent sen- 
tences have a parallel structure, it is preferable for pronominal reference to follow that struc- 
ture. So in 
Marsha flew to San Francisco from New York. John flew there from Boston. 
we prefer for "there" to refer to San Francisco because it plays the same syntactic role. Absent 
a parallel structure, there is a preference for subjects over objects as antecedents. Thus, in 
Marsha gave Sally the homework assignment. Then she left. 
"Marsha," the subject of the first sentence, is the preferred antecedent for "she." Another 
preference is for the entity that has been discussed most prominently. Considered in isolation, 
the pair of sentences 
Dana dropped the cup on the plate. It broke. 
poses a problem: it is not clear whether the cup or the plate is the referent of "it." But in a 
larger context the ambiguity is resolved: 
Dana was quite fond of the blue cup. The cup had been a present from a close 
friend. Unfortunately, one day while setting the table. Dana dropped the cup on 
the plate. It broke. 
Here, the cup is the focus of attention and hence is the preferred referent. 
A variety of reference resolution algorithms have been devised. One of the first (Hobbs, 
1978) is remarkable because it underwent a degree of statistical verification that was unusual 
for the time. Using three different genres of text, Hobbs reports an accuracy of 92%. This 
assumed that a correct parse was generated by a parser; not having one available, Hobbs 
constructed the parses by hand. The Hobbs algorithm works as a search: it searches sentences 
starting from the current sentence and going backwards. This technique ensures that more 
recent candidates will be considered first. Within a sentence it searches breadth first, from 
left to right. This ensures that subjects will be considered before objects. The algorithm 
chooses the first candidate that satisfies the constraints just outlined. 
The structure of coherent discourse 
Open up this book to 10 random pages, and copy down the first sentence from each page. The 
result is bound to be incoherent. Similarly, if you take a coherent 10-sentence passage and 
permute the sentences, the result is incoherent. This demonstrates that sentences in natural

## [trang 852]

Section 22.7. Discourse Understanding 823 
Enable or cause: S1 brings about a change of state (which may be 
causes or enables S2. Example: "I went outside. I drove to school." (Going outside 
enables the implicit getting into a car.) 
 I 
Explanation: The reverse of enablement: S2 causes or enables Sl and thus is an 
explanation for it. Example: "I was late for school. I overslept." 
Ground-Figure: S1 describes a setting or 
back:ground for S2. Example: "It was a 
dark and stormy night. Rest of story." 
a Evaluation: From S2 infer that S1 is part of the speaker's plan for executing the 
segment as a speech act. Example: "A funny thing happened. Rest of story." 
Exemplification: S2 is an example of the general principle in S1. Example: "This 
algorithm reverses a list. The input [A, B, C] is ]mapped to [C, B, A] ." 
Generalization: S1 is an example of the general principle in S2. Example: 
"[A, B, C] is mapped to [C, B, A]. In general, 
the algorithm reverses a list." 
Violated Expectation: Infer 1P from S2, negating the nlormal inference of P from 
S1. Example: "This paper is weak. On the other hand:, it is interesting." 
Figure 22.21 A list of coherence relations, taken from Hobbs (1990). Each relation holds 
between two adjacent text segments, Sl and S2. 
language discourse are quite different from sentences in logic. In logic, if we TELL sentences 
A, B and C to a knowledge base, in any order, we endl up with Ithe conjunction A A B A C. 
In natural language, sentence order matters; consider th~e difference between "Go two blocks. 
Turn right." and "Turn right. Go two blocks." 
A discourse has structure above the level of a sentence. We can examine this structure 
with the help of a grammar of discourse: 
Segment(x) -+ S(x) 
Segment(CoherenceRelation(x, y)) -+ 
 Segmlent(x) 
Segment(y) . 
This grammar says that a discourse is composed of segments, where each segment is either a 
COHERENCE 
RELATIONS sentence or a group of sentences and where segments are joined by coherence relations. In 
the text "Go two blocks. Turn right," the coherence relation is 
 that the first sentence enables 
the second: the listener should turn right only after traveling two blocks. Different researchers 
have proposed different inventories of coherence relations; Figure 22.21 lists a representative 
set. Now consider the :following story: 
(1) A funny thing happened yesterday. 
(2) John went to a fancy restaurant. 
(3) He ordered the duck. 
(4) The bill came to $50. 
(5) John got a shock when he realized he had no money. 
(6) He had left his wallet at home. 
(7) The waiter said it was all right to pay later. 
(8) He was very embarrassed by his forgetfulness.

## [trang 853]

824 Chapter 22. Communication 
Here, sentence (1) stands in the Evaluation relation to the rest of the discourse; (1) is the 
speaker's metacomment on the discourse. Sentence (2) enables (3), and together the (2-3) 
pair cause (4), with the implicit intermediate state that John ate the duck. Now (2-4) serve 
as the ground for the rest of the discourse. Sentence (6) is an explanation of (5), and (5-6) 
enable (7). Note that this is an Enable and not a Cause, because the waiter might have had a 
different reaction. Together, (5-7) cause (8). Exercise 22.13 asks you to draw the parse tree 
for this discourse. 
Coherence relations serve to bind a discourse together. They guide the speaker in de- 
ciding what to say and what to leave implicit, and they guide the hearer in recovering the 
speaker's intent. Coherence relations can serve as a filter on the ambiguity of sentences: indi- 
vidually, the sentences might be ambiguous, but most of these ambiguous interpretations do 
not fit together into a coherent discourse. 
So far we have looked at reference resolution and discourse structure separately. But the 
two are actually intertwined. The theory of Grosz and Sidner (1986), for example, accounts 
for where the speaker's and hearer's attention is focused during the discourse. Their theory 
FOCUSSPACES includes a pushdown stack of focus spaces. Certain utterances cause the focus to shift by 
pushing or popping elements off the stack. For example, in the restaurant story, the sentence 
"John went to a fancy restaurant" pushes a new focus onto the stack. Within that focus, the 
speaker can use a definite NP to refer to "the waiter" (rather than "a waiter"). If the story 
continued with "John went home," then the focus space would be popped from the stack and 
the discourse could no longer refer to the waiter with "the waiter" or "he." 
Grammar induction is the task of learning a grammar from data. It is an obvious task 
to attempt, given that it has proven to be so difficult to construct a grammar by hand and 
that billions of example utterances are available for free on the Internet. It is a difficult task 
because the space of possible grammars is infinite and because verifying that a given grammar 
generates a set of sentences is computationally expensive. 
One interesting model is the SEQUITUR system (Nevill-Manning and Witten, 1997). It 
requires no input except a single text (which does not need to be predivided into sentences). 
It produces a grammar of a very specialized form: a grammar that generates only a single 
string, namely, the original text. Another way to look at this is that SEQUITUR learns just 
enough grammar to parse the text. Here is the bracketing it discovers for one sentence within 
a larger text of news stories: 
[Most Labour] [sentiment [[would still] [favor the] abolition]] [[of [the House]] [of Lords]] 
It has correctly picked out constituents such as the PP "of the House of Lords," although it 
also goes against traditional analysis in, for example, grouping "the" with the preceding verb 
rather than the following noun. 
SEQUITUR is based on the idea that a good grammar is a compact grammar. In particu- 
lar, it enforces the following two constraints: (1) No pair of adjacent symbols should appear

## [trang 854]

Section 22.8. Grammar Induction 825 
more than once in the grammar. If the symbol pair A B appears on the right-hand side of 
several rules, then we should replace the pair with a new nonterminal that we will call C and 
add the rule C + A B. (2) Every rule should be used at least twice. If a nonterminal C 
appears only once in the grammar, then we should eliminzte the rule for C and replace its 
single use with the rule's right-hand side. These two constraiints are applied in a greedy search 
that scans the input text from left to right, incrementally building a grammar as it goes, and 
imposing the constraints as soon as possible. Figure 22.22 shows the algorithm in operation 
on the input text "abcdbcabcd." The algorithm recovers an optimally compact grammar for 
the text. 
In~ut Grammar Comments 
4 
 abed S -t 
 abed 
5 abcdb S -+ abcdb 
6 abcdbc S -t abcdbc bc twice 
S -+ aAdA;A t bc 
7 abcdbca S -t aAdAa; A -+ bc -- 
8 abcdbcab S -t aAdAab; A -+ bc 
9 abcdbcabc S -+ 
 aAdAabc;A + bc bc twice 
S -+ aAdAaA; A + bc aA twice 
S -+ BdAB; A -+ bc; B -+ aA 
10 abcdbcabcd S 
 4 BdABd; A -+ bc; B 4 aA Bd twice 
S -+ CAC; A -t bc; B + aA; C + Bd B only once 
S -+ CAC;A -+ bc; C + aAd 
Figure 22.22 A trace of SEQUITUR inducing a gra~mmar for the input text "abcdbcabcd." 
We start with a rule for S and add each symbol to the end of this rule in turn. After adding 
the sixth symbol, we have the first occurrence of a repeated pair: bc. So we replace both 
occurrences of bc with the new nonterminal A and add the rule A + bc. After three more 
symbols are added, the ninth causes another repetition of bc, so again we replace it with A. 
This leads to two occurrences of aA, so we replace them with a new nonterminal, B. After 
adding the tenth and last terminal symbol we get two occurrences of Bd, so we replace them 
with the new nonterminal C. But now B appears only once, in the right-hand side of the C 
rule, so we replace B by its expansion, aA. 
I 
In the next chapter, we will see other grammar induction algorithms that work with 
probabilistic context-free grammars. But now we turn to the problem of learning a gram- 
mar that is augmented with semantics. Since an augmented grammar is a Horn clause logic 
program, the techniques of inductive logic programming are appropriate. CHILL (Zelle and 
Mooney, 1996) is an inductive logic programming (ILP) program that learns a grammar and 
a specialized parser for that grammar from examples. The target domain is natural language 
3 abc S -t abc

## [trang 855]

826 Chapter 22. Communication 
database queries. The training examples consist of pairs of word strings and corresponding 
queries-for example; 
What is the capital of the state with the largest population? 
Answer(c, Capital (s, c) A Largest (p, State (s) 
A 
Population(s, p))) 
CHILL'S task is to learn a predicate 
Parse(words, query) that is consistent with the exam- 
ples and, hopefully, generalizes well to other examples. Applying ILP directly to learn this 
predicate results in poor performance: the induced parser has only about 20% accuracy. For- 
tunately, ILP learners can improve by adding knowledge. In this case, most of the Parse 
predicate was defined as a logic program, and CHILL'S task was reduced to inducing the 
control rules that guide the parser to select one parse over another. With this additional back- 
ground knowledge, CHILL achieves 70% to 85% accuracy on various database query tasks. 
Natural language understanding is one of the most important subfields of AI. It draws on 
ideas from philosophy and linguistics, as well as on techniques of logical and probabilistic 
knowledge representation and reasoning. Unlike other areas of AI, natural language under- 
standing requires an empirical investigation of actual human behavior-which turns out to be 
complex and interesting. 
Agents send signals to each other to achieve certain purposes: to inform, to warn, to 
elicit help, to share knowledge, or to promise something. Sending a signal in this way 
is called a speech act. Ultimately, all speech acts are an attempt to get another agent to 
believe something or do something. 
Language consists of conventional signs that convey meaning. Many animals use signs 
in this sense. Humans appear to be the only animals that use grammar to produce an 
unbounded variety of structured messages. 
Communication involves three steps by the speaker: the intention to convey an idea, the 
mental generation of words, and their physical synthesis. The hearer then has four steps: 
perception, analysis, disambiguation, and incorporation of the meaning. All language 
use is situated, in the sense that the meaning of an utterance can depend on the situation 
in which it is produced. 
Formal language theory and phrase structure grammars (and in particular, context- 
free grammar) are useful tools for dealing with some aspects of natural language. 
Sentences in a context-free language can be parsed in 0(n3) time by a chart parser. 
It is convenient to augment a grammar to handle such problems as subject-verb agree- 
ment and pronoun case. Definite clause grammar (DCG) is a formalism that allows for 
augmentations. With DCG, parsing and semantic interpretation (and even generation) 
can be done using logical inference. 
Semantic interpretation can also be handled by an augmented grammar. A quasi- 
logical form can be a useful intermediate between syntactic trees and semantics.

## [trang 856]

Section 22.9. Summary 827 
Ambiguity is a very important problem in natural language understanding; most sen- 
tences have many possible interpretations, but usually only one is appropriate. Disam- 
biguation relies on knowledge about the world, about the current situation, and about 
language use. 
Most language exists in the context of multiple sentences, not just a single one. Dis- 
course is the study of connected texts. We saw how to resolve pronominal references 
across sentences and how sentences are joined into coherent segments. 
Grammar induction can learn a grammar from examples, although there are limita- 
tions on how well the grammar will generalize. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
SEMIOTICS The study of signs and symbols as elements of language was named semiotics by John 
Locke (1690), although it was not developed until the 20th century (Peirce, 1902; de Saus- 
sure, 1993). Recent overview texts include Eco's (1979) and Cobley 's (1997). 
The idea of language as action stems from 20th-century linguistically oriented philoso- 
phy (Wittgenstein, 1953; Grice, 1957; Austin, 1962) and particularly from the book Speech 
Acts (Searle, 1969). A precursor to the idea of speeclh acts was Protagoras's (c. 430 B.c.) 
identification of four types of sentence: prayer, question, answer, and injunction. A plan- 
based model of speech acts was suggested first by Cohen and Penault (1979). Connecting 
language to action by using plan recognition to understand stories was studied by Wilensky 
(1983). Cohen, Morgan, and Pollack (1990) collect more recent work in this area. 
Like semantic networks, context-free grammars (also known as phrase structure gram- 
mars) are a reinvention of a technique first used by ancient Indian grammarians (especially 
Panini, c. 350 B.C.) studying Shastric Sanskrit (Ingerman, 1967). They were reinvented 
by Noam Chomsky (1956) for the analysis of English syntax and independently by John 
Backus for the analysis of Algol-58 syntax. Naur (1963) extended Backus's notation and 
is now credited (Backus, 1996) with the "N" in BNF, which originally stood for "Backus 
Normal Form." Knuth (1968) defined a kind of augmented grammar called attribute gram- 
ATTRIBUTE 
GRAMMAR mar that is useful for programming languages. Definite clause grammars were introduced by 
Colmerauer (1975) and developed and popularized by Pereira and Warren (1980). The Pro- 
log programming language was invented by Alain CoArnerauer specifically for the problem of 
parsing the French language. Colmerauer actually int1roducr:d a formalism called metamor- 
phosis grammar that went beyond definite clauses, but DCG followed soon after. 
There have been many attempts to write formal grammars of natural languages, both 
in "pure" linguistics and in computational linguistics. Maclhine-oriented grammars include 
those developed in the Linguistic String Project at New Yoi-k University (Sager, 1981) and 
the XTAG project at the University of Pennsylvania (Doran et al., 1994). A good example 
of a modern DCG system is the Core Language Engine (Alshawi, 1992). There are several 
comprehensive but: informal grammars of English (Jespersen, 1965; Quirk et al., 1985; Mc- 
Cawley, 1988; Huddleston and Pullum, 2002). Good textboolts on linguistics include Sag and

## [trang 857]

828 Chapter 22. Communication 
Wasow's (1999) introduction to syntax and the semantics texts by Chierchia and McConnell- 
Ginet (1990) and by Heim and Kratzer (1998). 
 McCawley's (1993) text concentrates on 
logic for linguists. 
Since the mid-1980s, there has been a trend toward putting more information in the 
lexicon and less in the grammar. Lexical-functional grammar, or LFG, (Bresnan, 1982) was 
the first major grammar formalism to be highly lexicalized. If we carry lexicalization to an 
extreme, we end up with categorial grammar, in which there can be as few as two grammar 
rules, or dependency grammar (MelCuk and Polguere, 1988), in which there are no phrases, 
only words. Sleator and Temperley (1993) describe a popular parser that uses dependency 
grammar. Tree-Adjoining Grammar, or TAG, (Joshi, 1985) is not strictly lexical, but it is 
gaining popularity in its lexicalized form (Schabes et al., 1988). Wordnet (Fellbaum, 2001) 
is a publicly-available dictionary of about 100,000 words and phrases, categorized into parts 
of speech and linked by semantic relations such as synonym, antonym, and part-of. 
The first computerized parsing algorithms were demonstrated by Yngve (1955). Effi- 
cient algorithms were developed in the late 1960s, with a few twists since then (Kasarni, 1965; 
Younger, 1967; Graham et al., 1980). Our chart parser is closest to Earley's (1970). A good 
summary appears in the text on parsing and compiling by Aho and Ullman (1972). Maxwell 
and Kaplan (1993) show how chart parsing with augmentations can be made efficient in the 
average case. Church and 
Patil(1982) address the resolution of syntactic ambiguity. 
Formal semantic interpretation of natural languages originates within philosophy and 
formal logic and is especially closely related to Alfred Tarski's (1935) work on the semantics 
of formal languages. Bar-Hillel was the first to consider the problems of pragmatics and 
propose that they could be handled by formal logic. For example, he introduced C. S. Peirce's 
(1902) term indexical into linguistics (Bar-Hillel, 1954). Richard Montague's essay "English 
as a formal language" (1970) is a kind of manifesto for the logical analysis of language, 
but the book by Dowty et al. (1991) and the article by Lewis (1972) are more readable. A 
complete collection of Montague's contributions has been edited by Thomason (1974). In 
artificial intelligence, the work of McAllester and Givan (1992) continues the Montagovian 
tradition, adding many new technical insights. 
The idea of an intermediate or quasi-logical form to handle problems such as quantifier 
scoping goes back to Woods (1978) and is present in many recent systems (Alshawi, 1992; 
Hwang and Schubert, 1993). 
The first NLP system to solve an actual task was probably the BASEBALL question an- 
swering system (Green et al., 1961), which handled questions about a database of baseball 
statistics. Close after that was Woods's (1973) LUNAR, which answered questions about the 
rocks brought back by the Apollo program. Roger Schank and his students built a series of 
programs (Schank and Abelson, 1977; Wilensky, 1978; Schank and Riesbeck, 1981; Dyer, 
1983) that all had the task of understanding language. The emphasis, however, was less on 
language per se and more on representation and reasoning. The problems included repre- 
senting stereotypical situations (Cullingford, 198 
I), describing human memory organization 
(Rieger, 1976; Kolodner, 1983), and understanding plans and goals (Wilensky, 1983). 
Natural language generation was considered from the earliest days of machine transla- 
tion in the 1950s, but it didn't appear as a monolingual concern until the 1970s. The work

## [trang 858]

Section 22.9. Summary 829 
by Simmons and Slocum (1972) and Goldman (1975) are representative. PENMAN (Bateman 
et al., 1989) was one of the first full-scale generation syslems, based on Systemic Grarn- 
mar (Kasper, 1988). In the 1990s, two important public-dornain generation systems, KPML 
(Bateman, 1997) and FUF (Elhadad, 1993), became availalble. Important books on genera- 
tion include McKeown (1985), Hovy (1988), Patten (1988) and Reiter and Dale (2000). 
Some of the earliest work on disambiguation was Willts's (1975) theory of preference 
semantics, which tried to find interpretations that minimize the number of semantic anoma- 
lies. Hirst (1987) describes a system with similar aiims that is closer to the compositional 
semantics described in this chapter. Hobbs et al. (1993) describes a quantitative framework 
for measuring the quality of a syntactic and semantic 
ir1terprc:tation. Since then, it has become 
more common to use an explicitly Bayesian framework (Charniak and Goldman, 1992; Wu, 
1993). In linguistics, optimality theory (Linguistics) (Kager, 1999) is based on the idea of 
building soft constraints into the grammar, giving a natural ranking to interpretations, rather 
than having the grammar generate all possibilities with 
equiil rank. Norvig (1988) discusses 
the problems of considering multiple simultaneous interpretations, rather than settling for 
a single maximum likelihood interpretation. Literary critics (E,mpson, 1953; Hobbs, 1990) 
have been ambiguous about whether ambiguity is something to be resolved or cherished. 
Nunberg (1979) outlines a formal model of metonymy. Lakoff and Johnson (1980) 
give an engaging analysis and catalog of common rnetaphors in English. Ortony (1979) 
presents a collection of articles on metaphor; Martin (1990) offers a computational approach 
to metaphor interpretation. 
Our treatment of reference resolution follows Hobbs (1978). A more complex model 
by Lappin and Leass (1994) is based on a quantitative scoring mechanism. More recent 
work (Kehler, 1997; Ge et al., 1998) has used machine learning to tune the quantitative 
parameters. Two excellent surveys of reference resolution 
are the books by Hirst (1981) and 
Mitkov (2002). 
In 1758, David Hume's Enquiry Concerning the Human Understanding argued that 
discourse is connected by "three principles of connexion among ideas, namely Resemblance, 
Contiguity in time or place, and Cause or Effect." So began a long history of trying to define 
coherence relations. Hobbs (1990) gives us the set used in this chapter; Mann and Thomp- 
son (1983) provide a more elaborate set that includes solutionhood, evidence, justification, 
motivation, reason, sequence, enablement, elaboration, restatement, condition, circumstance, 
cause, concession, background, and thesis-antithesis. 
 Thai model evolved into rhetorical 
structure theory (RST), which is perhaps the most prominent theory today (Mann and Thomp- 
son, 1988). This chapter borrows some of the examl~les from the chapter in Jurafsky and 
Martin (2000) written by Andrew Kehler. 
Grosz and Sidner (1986) present a theory of discourse coherence based on shifting 
one's focus of attention, and Grosz et al. (1995) offer a related theory based on the notion of 
centering. Joshi, Webber, and Sag (1981) collect impoirtant early work on discourse. Webber 
presents a model of the interacting constraints of syntax and discourse on what can be said at 
any point in the discourse (1983) and of the way verb tense interacts with discourse (1988). 
The first important result on grammar induction was a negative one: Gold (1967) 
showed that it is not possible to reliably learn a correct context-free grammar, given a set of

## [trang 859]

830 Chapter 22. Communication 
strings from that grammar. Essentially, the idea is that, given a set of strings sl, sz . . . s,, 
the correct grammar could be all-inclusive (S --t word*), or it could be a copy of the input 
(S -t sl 
 I s2 
 I . . . 
 I s,), or anywhere in between. Prominent linguists, such as Chom- 
sky (1957, 1980) and Pinker (1989, 2000), have used Gold's result to argue that there must 
UNIVERSAL 
GRAMMAR be an innate universal grammar that all children have from birth. The so-called Poverty 
of the Stimulus argument is that children have no language inputs other than positive exam- 
ples: their parents and peers produce mostly accurate examples of their language, and very 
rarely correct mistakes. Therefore, because Gold proved that learning a CFG from positive 
examples is impossible, the children must already "know
7
' the grammar and be merely tuning 
some of its parameters of this innate grammar and learning vocabulary. While this argument 
continues to hold sway throughout much of Chomskian linguistics, it has been dismissed by 
some other linguists (Pullum, 1996; Elman et al., 1997) and most computer scientists. As 
early as 1969, Horning showed that it is possible to learn, in the sense of PAC learning, a 
probabilistic context-free grammar. Since then there have been many convincing empirical 
demonstrations of learning from positive examples alone, such as the ILP work of Mooney 
(1999) and Muggleton and De Raedt (1994) and the remarkable Ph.D. theses of Schiitze 
(1995) and de Marcken (1996). It is possible to learn other grammar formalisms, such as reg- 
ular languages (Oncina and Garcia, 1992; Denis, 2001), and regular tree languages (Carrasco 
et al., 1998), and finite state automata (Parekh and Honavar, 2001). 
The SEQUITUR system is due to Nevill-Manning and Witten (1997). Interestingly, 
they, as well as de Marcken, remark that their grammar induction schemes are also good 
compression schemes. This is in accordance with the principle of minimal description length 
encoding: a good grammar is a grammar that minimizes the sum of two lengths: the length 
of the grammar and the length of the parse tree of the text. 
Inductive Logic Programming work for language learning includes the CHILL system 
by Zelle and Mooney (1996) and a program by Mooney and Califf (1995) that learned rules 
for the past tense of verbs better than past neural net or decision tree systems. Cussens and 
Dzeroski (2000) edited a collection of papers on learning language in logic. 
The Association for Computational Linguistics (ACL) holds regular conferences and 
publishes the journal Computational Linguistics. There is also an International Conference 
on Computational Linguistics (COLING). Readings in Natural Language Processing (Grosz 
et al., 1986) is an anthology containing many important early papers. Dale et al. (2000) 
emphasize practical tools for building NLP systems. The textbook by Jurafsky and Mar- 
tin (2000) gives a comprehensive introduction to the field. Allen (1995) is a slightly older 
treatment. Pereira and Sheiber (1987) and Covington (1994) offer concise overviews of syn- 
tactic processing based on implementations in Prolog. The Encyclopedia of AI has many 
useful articles on the field; see especially the entries "Computational Linguistics
7
' and "Nat- 
ural Language Understanding."

## [trang 860]

Section 22.9. Summary 83 1 
22.1 Read the following text once for understanding, and remember as much of it as you 
can. There will be a test later. 
The procedure is actually quite simple. First you arrange things into different groups. Of 
course, one pile may be sufficient depending on how nnuch there is to do. If you have to go 
somewhere else due to lack of facilities that is the next step, otherwise you are pretty well 
set. It is important not to overdo things. That is, it is better to do too few things at once 
than too many. In the short run this may not seem importani but complications can easily 
arise. A mistake is expensive as well. At first the whole procedure will seem complicated. 
Soon, however, it will become just another facet of liife. It is difficult to foresee any end 
to the necessity for this task in the immediate future, but thein one can never tell. After the 
procedure is coml~leted one arranges the material into different groups again. Then they 
can be put into their appropriate places. Eventually they will be used once more and the 
whole cycle will have to be repeated. However, this is part of life. 
22.2 Using DCG notation, write a grammar for a language that is just like 
El, except that it 
enforces agreement between the subject and verb of a sentence and thus does not generate "I 
smells the wumpus." 
22.3 Augment the 
El grammar so that it handles article-noun agreement. That is, make 
sure that "agents" is an NP, but "agent" and "an agents
7
' are not. 
22.4 Outline the major differences between Java (or any other computer language with 
which you are familiar) and English, commenting on the 
"understanding7' problem in each 
case. Think about such things as grammar, syntax, semantics, pragmatics, 
 compositional- 
ity, context-dependence, lexical ambiguity, syntactic ambiguity, reference finding (including 
pronouns), background knowledge, and what it means t:o "~n~derstand" in the first place. 
22.5 Which of the following are reasons for introducing a 
quasi-logical form? 
a. To make it easier to write simple compositional grammar rules. 
b. To extend the expressiveness of the semantic representation language. 
c. To be able to represent quantifier scoping ambiguities (a~mong others) in a succinct form. 
d. To make it easier to do semantic disambiguation. 
22.6 Determine what semantic interpretation would be given to the following sentences by 
the grammar in this chapter: 
a. It is a wumpus. 
b. The wumpus is dead. 
c. The wumpus is in 2,2. 
Would it be a good idea to have the semantic interpretation for "It is a wumpus" be simply 
3 x x E Wumpuses? Consider alternative sentences such as "It was a wumpus."

## [trang 861]

832 Chapter 22. Communication 
22.7 Without looking back at Exercise 22.1, answer the following 
questioAs: 
a. What are the four steps that are mentioned? 
b. What step is left out? 
c. What is "the material" that is mentioned in the text? 
d. What kind of mistake would be expensive? 
e. Is it better to do too few or too many? Why? 
22.8 This exercise concerns grammars for very simple languages. 
a. Write a context-free grammar for the language anbn. 
b. Write a context-free grammar for the palindrome language: the set of all strings whose 
second half is the reverse of the first half. 
c. Write a context-sensitive grammar for the duplicate language: the set of all strings 
whose second half is the same as the first half. 
22.9 Consider the sentence "Someone walked slowly to the supermarket" and the following 
lexicon: 
Pronoun -+ someone V -+ walked 
Adv -+ slowly Prep + to 
Det -+ the Noun -t supermarket 
Which of the following three grammars, combined with the lexicon, generates the given sen- 
tence? Show the corresponding parse tree(s). 
(A): (B): (C>: 
S -t NP VP S -+ NP VP S -+ NP VP 
NP -+ Pronoun NP -+ Pronoun NP -+ Pronoun 
NP -+ Article Noun NP -+ Noun NP -+ Article NP 
VP -+ VP PP NP -+ Article NP VP -+ Verb Adv 
VP -+ VP Adv Adv VP t Verb Vmod Adv -+ Adv Adv 
VP -+ Verb Vmod + Adv Vmod Adv -+ PP 
PP -t Prep NP Vmod i Adv PP -+ Prep NP 
NP -+ Noun Adv -t PP NP + Noun 
PP -+ Prep NP 
For each of the preceding three grammars, write down three sentences of English and three 
sentences of non-English generated by the grammar. Each sentence should be significantly 
different, should be at least six words long, and should be based on an entirely new set of 
lexical entries (which you should define). Suggest ways to improve each grammar to avoid 
generating the non-English sentences. 
22.10 Implement a version of the chart-parsing algorithm that returns a packed tree of all 
edges that span the entire input. 
22.11 Implement a version of the chart-parsing algorithm that returns a packed tree for the 
longest leftmost edge, and then if that edge does not span the whole input, continues the parse

## [trang 862]

Section22.9. Summary 833 
from the end of that edge. Show why you will need to call PREDICT before continuing. The 
final result is a list of packed trees such that the list as a whole spans the input. 
22.12 (Derived from Barton et ul. (1987).) This exerci:;e concerns a language we call 
Buffalon, which is very much like English (or at least Eo), except that the only word in its 
lexicon is buflulo. Here are two sentences from the language: 
Buffalo buffalo buffalo Buffalo buffalo. 
Buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo. 
In ease you don't believe these are sentences, here are two English sentences with corre- 
sponding syntactic structure: 
Dallas cattle bewilder Denver cattle. 
Chefs London critics admire cook French food. 
Write a grammar for Buffalon. The lexical categories are cilty, plural noun, and (transitive) 
verb, and there should be one grammar rule for sentence, one for verb phrase, and three for 
noun phrase: plural noun, noun phrase preceded by a city as a modifier, and noun phrase 
followed by a reduced relative clause. A reduced relative clause is a clause that is missing 
the relative pronoun. In addition, the clause consists 
of a subject noun phrase followed by 
a verb without an object. An example reduced relative clause is "London critics admire" 
in the example above. Tabulate the number of possible parses for Bu#alon for n up to 10. 
Extra credit: Carl de Marcken calculated that there are 
121,030,872,213,055,159,68 1,184,485 
Buffalon sentences of length 200 (for the grammar he used). How did he do that? 
22.13 Draw a discourse parse tree for the story on page 823 about John going to a fancy 
restaurant. Use to the two grammar rules for Segment, giving the proper 
CoherenceRelation 
for each node. (You needn't show the parse for individual sentences.) Now do the same for a 
5 to 10-sentence discourse of your choosing. 
22.14 We forgot to mention that the text in Exercise 22.1 is entitled "Washing Clothes." 
Reread the text and answer the questions in Exercise 22.7. Did you do better this time? 
Bransford and Johnson (1973) used this text in a better contr~olled experiment and found that 
the title helped significantly. What does this tell you absout discourse comprehension?
