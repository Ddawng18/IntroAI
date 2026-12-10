---
source: AIMA 2nd edition PDF
pdf_pages: 1013-1112
book_pages: 984-1083
section: Appendix B. Notes on Languages and Algorithms (book p.984) + bibliography + index
---

# Appendix B. Notes on Languages and Algorithms (book p.984) + bibliography + index

> Trích xuất thô từ PDF gốc, trang PDF 1013–1112 (trang sách 984–1083). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 1013]

NOTES ON LANGUAGES 
B AND ALGORITHMS 
B. 1 DEFINING LANGUAGES WITH BACKUS-NAUR FORM (BNF) 
In this book, we define several languages, including the languages of propositional logic 
(page 204), first-order logic (page 247), and a subset of English (page 805). A formal lan- 
guage is defined as a set of strings where each string is a sequence of symbols. All the 
languages we are interested in consist of an infinite set of stings, so we need a concise way 
to characterize the set. We do that with a grammar. We write our grammars in a formalism 
BACKUS-NAUR called Backus-Naur form (BNF). There are four components to a BNF grammar: FORM (BNF) 
TERMINALSYMBOLS A set of terminal symbols. These are the symbols or words that make up the strings of 
the language. They could be letters (A, B, C, . . .) or words (a, aardvark, abacus, . . .). 
NONTERMINAL 
SYMBOLS A set of nonterminal symbols that categorize subphrases of the language. For exam- 
ple, the nonterminal symbol NounPhrase in English denotes an infinite set of strings 
including "you" and "the big slobbery dog." 
START SYMBOL A start symbol, which is the nonterminal symbol that denotes the complete strings of 
the language. In English, this is Sentence; for arithmetic, it might be Expr. 
A set of rewrite rules, of the form LHS 
 4 RHS, where LHS is a nonterminal and 
RHS is a sequence of zero or more symbols (either terminal or nonterminal). 
A rewrite rule of the form 
Sentence --+ NounPhrase VerbPhrase 
means that whenever we have two strings categorized as a NounPhrase and a 
 VerbPhrase, 
we can append them together and categorize the result as a Sentence. As an abbreviation, 
the symbol ( can be used to separate alternative right-hand sides. Here is a BNF grammar for 
simple arithmetic expressions: 
Expr + Expr Operator Expr 
 1 ( Expr ) 
1 Number 
Number + Digit [ Number Digit 
Digit -t 
 01112(314(516/71819 
Operator 
 -3 + 
 I - 
I + 
1 
 x

## [trang 1014]

Section B.2. Describing Algorithms with Pseudocode 985 
We cover languages and grammars in more detail in Chapter 22. Be aware that other books 
use slightly different notations for BNF; for example, you might see (Digit) instead of Digit 
for a nonterrninal, 'word' instead of word for a terminal, or : : = instead of -+ in a rule. 
B .2 DESCRIBING ALGORITHMS WITH PSEUDOCODE 
In this book, we define over 80 algorithms in detail. Rather than picking a programming 
language (and risking the possibility that readers who are unfamiliar with the language will 
be lost), we have chosen to describe the algorithms in pseudocode. Most of the pseudocode 
should be familiar to users of languages like Java, C-t-+, or Lisp. In some places we use 
mathematical formulas or ordinary English to describe parts that would otherwise be more 
cumbersome. A few idiosyncrasies should be noted. 
Static variables. We use the keyword static to say that a variable is given an initial 
value the first time a function is called and retains that value (or the value given to it by a 
subsequent assignment statement) on all subsequent calls to the function. Thus, static vari- 
ables are like global variables in that they outlive a single call to their function, but they are 
accessible only within the function. The agent programs in the book use static variables for 
"memory." Programs with static variables can be implemented as "objects" in object-oriented 
languages such as Java and Smalltalk. In functional languages, they can be implemented by 
functional closures in an environment in which the required variables are defined. 
Functions as values. Functions and procedures have capitalized names, and variables 
have lowercase italic names. So most of the time, a function call looks like FN(x). However, 
we allow the value of a variable to be a function; for example, if the value of the variable f is 
the square root function, then f (9) returns 3. 
Arrays start at 1. Unless stated otherwise, the first index of an array is 1 as in usual 
mathematical notation, not 0, as in Java and C. 
Indentation is significant. Indentation is used lo mark the scope of a loop or condi- 
tional, as in the language Python, and unlike Java and C++ (which use braces) or Pascal and 
Visual Basic (which use end). 
Most of the algorithms in the book have been implemented at our online code repository: 
aima.cs.berkeley.edu 
If you have any comments, corrections, or suggestions for improving the book, we would 
like to hear from you. Please visit the Web site for instructions on discussion lists, or send an 
email message to: 
aima @ cs.berkeley.edu

## [trang 1015]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 1016]

Bibliography 
Aarup, M., Arentoft, M. M., Parrod, Y., Stader, J., 
and Stokes, 1. (1994). OPTIMUM-AIV: A knowledge- 
based planning and scheduling system for spacecraft 
AIV. In Fox, M. and Zweben, M. (Eds.), Knowl- 
edge Based Scheduling. Morgan Kaufmann, San Ma- 
teo, California. 
Abramson, B. and Yung, M. (1989). Divide and con- 
quer under global constraints: A solution to the N- 
queens problem. Journal of Parallel and Distributed 
Computing, 6(3), 649-662. 
Aekley, D. H. and Littman, M. L. (1991). Interactions 
between learning and evolution. In Langton, C., Tay- 
lor, C., Farmer, J. D., and Ramussen, S. (Eds.), Arti- 
ficial Life II, pp. 487-509. Addison-Wesley, Redwood 
City, California. 
Adelson-Velsky, G. M., Arlazarov, V. L., Bitman, 
A. R., Zhivotovsky, A. A., and Uskov, A. V. (1970). 
Programming a computer to play chess. Russian Math- 
ematical Surveys, 25,221-262. 
Adelson-Velsky, G. M., Arlazarov, V. L., and Don- 
skoy, M. V. (1975). Some methods of controlling the 
tree search in chess programs. ArtGcial Intelligence, 
6(4), 361-371. 
Agmon, S. (1954). The relaxation method for linear 
inequalities. Canadian J. Math., 6(3), 382-392. 
Agre, P. E. and Chapman, D. (1987). Pengi: an im- 
plementation of a theory of activity. In Proceedings 
of 
the Tenth Interrzational Joint Conference on Artificial 
Irztelligence (IJCAI-871, pp. 268-272, Milan. Morgan 
Kaufmann. 
Aha, A. V., Hopcroft, J., and Ullman, J. D. (1974). 
The Design and Analysis of Computer Algorithms. 
Addison-Wesley, Reading, Massachusetts. 
Aho, A. V. and Ullman, J. D. (1972). The Theory 
ofParsing, Translation and Compiling. Prentice-Hall, 
Upper Saddle River, New Jersey. 
Ait-Kaci, H. and Podelski, A. (1993). Towards a 
meaning of LIFE. Journal of Logic Programming, 
16(34), 195-234. 
Aizerman, M., Braverman, E., and Rozonoer, L. 
(1964). Theoretical foundations of the potential func- 
tion method in pattern recognition learning. Automa- 
tion 
and Remote Control, 25, 821-837. 
Albus, J. S. (1975). A new approach to manipulator 
control: The cerebellar model articulation controller 
(CMAC). Journal of Dynamic Systems, Measurement, 
and Control, 97,270-277. 
Aldous, D. and Vazirani, U. (1994). "Go with the win- 
ners" algorithms. In Proceedings of the 35th Annual 
,Symposium on Foundations of Computer Science, pp. 
492-501, Santa Fe, New Mexico. IEEE Computer So- 
ciety Press. 
Allais, M. (1953). Le comportment de l'homme ra- 
donne1 devant la risque: critique des postulats et ax- 
iomes de 1'Ccole AmCricaine. Econometrics, 21,503- 
546. 
Allen, J. F. (1983). Maintaining knowledge about tem- 
poral intervals. Communications of the Association for 
Computirzg Muchineuy, 26(11), 832-843. 
Allen, J. F. (1984). Towards a general theory of action 
and time. Artz5cial Intelligence, 23, 123-154. 
Allen, J. F. (1991). Time and time again: The many 
ways to represent time. International Journal of lntel- 
ligent Systems, 6, 341-355. 
Allen, J. F. (1995). Natural Language Understanding. 
BenjamidCummings, Redwood City; California. 
Allen, J. F., Hendler, J., and Tate, A. (Eds.). (1990). 
Readings in Planning. Morgan Kaufmann, San Ma- 
teo, California. 
Almuallim, H, and Dietterich, T. (1991). Learning 
with many irrelevant features. In Proceedings of the 
Ninth National Conference on Artificial Intelligence 
(MI-9I), Vol. 2, pp. 547-552, Anaheim. California. 
AAAI Press. 
ALPAC (1966). Language and machines: Computers 
in translal-ion and linguistics. Tech. rep. 1416, The Au- 
tomatic Language Processing Advisory Committee of 
the National Academy of Sciences, Washington, DC. 
Alshawi, H. (Ed.). (1992). The Core Language En- 
gine. MIT Press, Cambridge, Massachusetts. 
Alterman, R. (1988). Adaptive planning. Cognitive 
Science, 12,393-422. 
Amarel, S. (1968). On representations of problems of 
reasoning about actions. In Michie, D. (Ed.), Machine 
Intelligence 3, Vol. 3, pp. 131-171. ElsevierPTorth- 
Holland, Amsterdam, London, New York. 
Ambros-hgerson, J. and Steel, S. (1988). Integrating 
planning, execution and monitoring. In Proceedings 
of the Seventh Arational Conference on Artijicial Intel- 
ligence (AAAZ-881, pp. 735-740, St. Paul, Minnesota. 
Morgan Kaufmann. 
Amit, D., Gutfreund, H., and Sompolinsky. H. (1985). 
Spin-glass models of neural networks. Physical Re- 
view, A 32, 1007-101 8.

## [trang 1017]

Bibliography 
Andersen, S. K., Olesen, K. G., Jensen, F. V., and 
Jensen, F. (1989). HUGIN-a shell for building 
Bayesian belief universes for expert systems. In Pro- 
ceedings of the Eleventh International Joint Confer- 
ence on Artificial Intelligence (IJCAI-89), Vol. 2, pp. 
1080-1085, Detroit. Morgan Kaufmann. 
Anderson, A. R. (Ed.). (1964). Minds and Machines. 
Prentice-Hall, Upper Saddle River, New Jersey. 
Anderson, J. A. and Rosenfeld, E. (Eds.). 
(1988). Neurocomputing: Foundations of Research. 
MIT Press, Cambridge, Massachusetts. 
Anderson, J. R. (1980). Cognitive Psychology and Its 
Implications. W. H. Freeman, New York. 
Anderson, J. R. (1983). The Architecture of Cog- 
nition. Harvard University Press, Cambridge, Mas- 
sachusetts. 
Andre, D. and Russell, S. J. (2002). State abstrac- 
tion for programmable reinforcement learning agents. 
In Proceedings of the Eighteenth National Conference 
on Artificial Intelligence (AAAI-02), pp. 119-125, Ed- 
monton, Alberta. AAAI Press. 
Anshelevich, V. A. (2000). The game of Hex: An au- 
tomatic theorem proving approach to game program- 
ming. In Proceedings of the Seventeenth Natioizal 
Conference on Artificial Intelligence (AAAI-00), pp. 
189-194, Austin, Texas. AAAI Press. 
Anthony, M. and Bartlett, P. (1999). Neural Network 
Learning: Theoretical Foundations. Cambridge Uni- 
versity Press, Cambridge, UK. 
Appel, K. and Haken, W. (1977). Every planar map is 
four colorable: Part I: Discharging. Illinois 
J. Math., 
21,429-490. 
Apt, K. R. (1999). The essence of constraint propaga- 
tion. Theoretical Computer Science, 221(1-2), 179- 
210. 
AptC, C., Damerau, F., and Weiss, S. (1994). Auto- 
mated learning of decision rules for text categoriza- 
tion. ACM Transactions on Information Systems, 12, 
233-251. 
Arkin, R. (1998). Behavior-Based Robotics. MIT 
Press, Boston, MA. 
Armstrong, D. M. (1968). A Materialist Theory of the 
Mind. Routledge and Kegan Paul, London. 
Arnauld, A. (1662). La logique, ou l'art de penser. 
Chez Charles Savreux, au pied de la Tour de Nostre 
Dame, Paris. 
Arora, S. (1998). Polynomial time approximation 
schemes for Euclidean traveling salesman and other 
geometric problems. Journal of the Association for 
Computing Machinery, 45(5), 753-782. 
Ashby, W. R. (1940). Adaptiveness and equilibrium. 
Journal of Mental Science, 86,478483. 
Ashby, W. R. (1948). Design for a brain. Electronic 
Engineering, December, 379-383. 
Ashby, W. R. (1952). Design for a Brain. Wiley, New 
York. 
Asimov, 1. (1942). Runaround. Astounding Science 
Fiction, March. 
Asimov, I. (1950). I, Robot. Doubleday, Garden City, 
New York. 
Astrom, K. J. (1965). Optimal control of Markov 
decision processes with incomplete state estimation. 
J. Math. Anal. Applic., 10, 174-205. 
Audi, R. (Ed.). (1999). The Cambridge Dictionary of 
Philosophy. Cambridge University Press, Cambridge, 
UK. 
Austin, J. L. (1962). How To Do Things with Words. 
Harvard University Press, Cambridge, Massachusetts. 
Axelrod, R. (1985). The Evolution of Cooperation. 
Basic Books, New York. 
Bacchus, F. (1990). Representing and Reasoning 
with Probabilistic Knowledge. MIT Press, Cambridge, 
Massachusetts. 
Bacchus, F. and Grove, A. (1995). Graphical models 
for preference and utility. In Uncertainty in Artificial 
Intelligence: Proceedings of the Eleventh Conference, 
pp. 3-10, Montreal, Canada. Morgan Kaufmann. 
Bacchus, F. and Grove, A. (1996). Utility indepen- 
dence in a qualitative decision theory. In Proceedings 
of the Fifth International Conference on the Princi- 
ples of Knowledge Representation and Reasoning, pp. 
542-552, San Mateo, California. Morgan Kaufmann. 
Bacchus, F., Grove, A., Halpern, J. Y., and Koller, 
D. (1992). From statistics to beliefs. In Proceedings 
of the Tenth National Conference on Artificial Intelli- 
gence (AAAI-92), pp. 602-608, San Jose. AAAI Press. 
Bacchus, F. and van Beek, P. (1998). On the conver- 
sion between non-binary and binary constraint satis- 
faction problems. In Proceedings of the Fifeenth Na- 
tional Conference on ArtiJicial Intelligence (AAAI-98), 
pp. 31 1-318, Madison, Wisconsin. AAAI Press. 
Bacchus, F. and van Run, P. (1995). Dynamic variable 
ordering in CSPs. In Proceedings of the First Interna- 
tional Conference on Principles and Practice of Con- 
straint Programing, pp. 258-275, Cassis, France. 
Springer-Verlag. 
Bachmann, P. G. H. (1894). Die analytische Zahlen- 
theorie. B. G. Teubner, Leipzig.

## [trang 1018]

Bibliography 
Backus, J. W. (1996). Transcript of question and an- 
swer session. In Wexelblat, R. L. (Ed.), History of Pro- 
gramming Languages, p. 162. Academic Press, New 
York. 
Baeza-Yates, R. and Ribeiro-Neto, B. (1999). Mod- 
ern Information Retrieval. Addison Wesley Longman, 
Reading, Massachusetts. 
Bajcsy, R. and Lieberman, L. (1976). Texture gra- 
dient as a depth cue. Computer Graphics and Image 
Processing, 5(1), 52-67. 
Baker, C. L. (1989). English Syntax. MIT Press, Cam- 
bridge, Massachusetts. 
Baker, J. (1975). The Dragon system-an overview. 
IEEE Transactions on Acoustics, Speech, and Signal 
Processing, 23,24-29. 
Baker, J. (1979). Trainable grammars for speech 
recognition. In Speech Communication Papers for the 
97th Meeting of the Acoustical Society of America, pp. 
547-550, Cambridge, Massachusetts. MIT Press. 
Baldwin, J. M. (1896). A new factor in evolution. 
American Naturalist, 30, 44 1-45 1. Continued on 
pages 536-553. 
Ballard, B. W. (1983). The *-minimax search pro- 
cedure for trees containing chance nodes. Art$cial 
Intelligence, 21 (3), 327-350. 
Baluja, S. (1997). Genetic algorithms and explicit 
search statistics. In Mozer, M. C., Jordan, M. I., and 
Petsche, T. (Eds.), Advances in Neural Information 
Processing Systems, Vol. 9, pp. 319-325. MIT Press, 
Cambridge, Massachusetts. 
Bancilhon, F., Maier, D., Sagiv, Y., and Ullman, J. D. 
(1986). Magic sets and other strange ways to imple- 
ment logic programs. In Proceedings of the Fifth ACM 
Symposium on Principles of Database Systems, pp. 1- 
16, New York. ACM Press. 
Bar-Hillel, Y. (1954). Indexical expressions. Mind, 
63,559-379. 
Bar-Hillel, Y. (1960). The present status of automatic 
translation of languages. In Alt, F. L. (Ed.), Advances 
in Computers, Vol. 1, pp. 91-163. Academic Press, 
New York. 
Bar-Shalom, Y. (Ed.). (1992). Multitarget- 
multisensor tracking: Advanced applications. Artech 
House, Norwood, Massachusetts. 
Bar-Shalom, Y. and Fortmann, T. E. (1988). Tracking 
and Data Association. Academic Press, New York. 
Barrett, A. and Weld, D. S. (1994). Task- 
decomposition via plan parsing. In Proceedings of the 
Twevth National Conference on Artijcial Intelligence 
(AAAI-94), pp. 11 17-1 122, Seattle. AAAI Press. 
Bartak, R. (2001). Theory and practice of constraint 
propagat~on. In Proceedings of the Third Workshop 
on Constraint Programming for Decision and Control 
JCPDC-01), pp. 7-14, Gliwice, Poland. 
Barto, A. G., Bradtke, S. J., and Singh, S. P. (1995). 
Learning to act using real-time dynamic programming. 
ArtGcial Intelligence, 73(1), 81-138. 
Barto, A. G., Sutton, R. S., and Anderson, C. W. 
(1983). Neuronlike adaptive elements that can solve 
difficult learning control problems. IEEE Transactions 
on Systems, Man and Cybernetics, 13, 834-846. 
Barto, A. G., Sutton, R. S., and Brouwer, P. S. (1981). 
Associative search network: A reinforcement learning 
associative memory. Biological Cybernetics, 40(3), 
201-21 11. 
Barton, G. E., Benvick, R. C., and Ristad, E. S. 
(1987). Comp~~tational Complexity and Natural Lan- 
guage. MIT Press, Cambridge, Massachusetts. 
Barwise, J. and Etchemendy, J. (1993). The Language 
of First-Order Logic: Including the Macintosh Pro- 
gram Tarski's World 4.0 (Third Revised and Expanded 
edition). Center for the Study of Language and Infor- 
rnation (CSLI), Stanford, California. 
Bateman, J. A. (1997). Enabling technology for mul- 
tilingual natural language generation: The KPML de- 
velopment environment. Natural Language Engineer- 
ing, 3(1), 15-55 
Batemam, J. A., Kasper, R. T., Moore, J. D., and Whit- 
ney, R. A. (1989). A general organization of knowl- 
edge for natural language processing: The penman up- 
per model. Tech. rep., Information Sciences Institute, 
Marina del Rey. CA. 
Baum, E., Boneh, D., and Garrett, C. (1995). On 
genetic algorithms. In Proceedings of the Eighth 
Annual Conference on Computational Learning The- 
ory (COLT-92), pp. 230-239, Santa Cruz, California. 
ACM Press. 
Baum, E. and Haussler, D. (1989). What size net gives 
valid generalization?. Neural Computation, 1 (I), 15 1- 
160. 
Baum, E. and Smith, W. D. (1997). A Bayesian ap- 
proach to relevance in game playing. Artijicial Intelli- 
gence, 97(1-2), 195-242. 
Baum, E. and Wilczek, F. (1988). Supervised learn- 
ing of probability distributions by neural networks. In 
Anderson, D. Z. (Ed.), Neural Information Process- 
ing Systems, pp. 52-61. American Institute of Physics, 
New Yorlc. 
Baum, L. E. and Petrie, T. (1966). Statistical infer- 
ence for probabilistic functions of finite state Markov 
chains. Annals of Mathematical Statistics, 41.

## [trang 1019]

Bibliography 
Baxter, J. and Bartlett, P. (2000). Reinforcement 
learning in POMDP's via direct gradient ascent. In 
Proceedings of the Seventeenth International Confer- 
ence on Machine Learning, pp. 41-48, Stanford, Cali- 
fornia. Morgan Kaufmann. 
Bayardo, R. J. and Schrag, R. C. (1997). Using 
CSP look-back techniques to solve real-world SAT in- 
stances. In Proceedings of the Fourteenth National 
Conference on Artzjicial Intelligence (AAAI-97), pp. 
203-208, Providence, Rhode Island. AAAI Press. 
Bayes, T. (1763). An essay towards solving a problem 
in the doctrine of chances. Philosophical Transactions 
of the Royal Society of London, 53, 370-418. 
Beal, D. F. (1980). An analysis of minimax. In Clarke, 
M. R. B. (Ed.), Advances in Computer Chess 2, 
pp. 103-109. Edinburgh University Press, Edinburgh, 
Scotland. 
Beal, D. F. (1990). A generalised quiescence search 
algorithm. ArtiJicial Intelligerzce, 43(1), 85-98. 
Beckert, B. and Posegga, J. (1995). Leantap: Lean, 
tableau-based deduction. Journal of Automated Rea- 
soning, 15(3), 339-358. 
Beeri, C., Fagin, R., Maier, D., and Yannakakis, 
M. (1983). On the desirability of acyclic database 
schemes. Journal of the Association for Computing 
Machinery, 30(3), 479-5 13. 
Bell, C. and Tate, A. (1985). Using temporal con- 
straints to restrict search in a planner. In Proceedings 
of the Third Alvey IKBS SIC Workshop, Sunningdale, 
Oxfordshire, UK. Institution of Electrical Engineers. 
Bell, J. L. and Machover, M. (1977). A Course in 
Mathematical Logic. 
 ElsevierATorth-Holland, Ams- 
terdam, London, New York. 
Bellman, R. E. (1978). An Inrrocluction to Artificial 
Intelligence: Can 
 Computer,~ Think? Boyd & Fraser 
Publishing Company, San Francisco. 
Bellman, R. E. and Dreyfus, S. E. (1962). Applied 
Dynamic Programming. Princeton University Press, 
Princeton, New Jersey. 
Bellman, R. E. (1957). Dyrianzic Programming. 
Princeton University Press, Princeton, New Jersey. 
Belongie, S., Malik, J., and Puzicha, J. (2002). Shape 
matching and object recognition using shape contexts. 
IEEE Transactions on Pattern Analysis and Machine 
Intelligence (PAMI), 24(4), 509-522. 
Bender, E. A. (1996). Mathematical methods in arti- 
jicial intelligence. IEEE Computer Society Press, Los 
Alamitos, California. 
Bentham, J. (1 823). Principles of Morals and Legis- 
lation. Oxford University Press, Oxford, UK. Original 
work published in 1789. 
Berger, J. 0. (1985). Statistical Decision Theory and 
bayesian Analysis. Springer Verlag, Berlin. 
Berlekamp, E. R., Conway, J. H., and Guy, R. K. 
(1 982). Wiizning Ways, For Your Mathematical Plays. 
Academic Press, New York. 
Berleur, J. and Brunnstein, K. (2001). Ethics of Com- 
pufing: Codes, Spaces for Discussioiz and Law. Chap- 
man and Hall, London. 
Berliner, H. J. (1977). BKG-a program that plays 
backgammon. Tech. rep., Computer Science Depart- 
ment, Carnegie-Mellon University, Pittsburgh. 
Berliner, H. J. (1979). The B* tree search algorithm: 
A best-first proof procedure. Art$cial Intelligence, 
12(1), 23-40. 
Berliner, H. J. (1980a). Backgammon computer pro- 
gram beats world champion. Artzjicial Intelligence, 14, 
205-220. 
Berliner, H. J. (1 980b). Computer backgammon. Sci- 
entific American, 249(6), 64-72. 
Berliner, H. J. and Ebeling, C. (1989). Pattern knowl- 
edge and search: The SUPREM architecture. Artificial 
Intelligence, 38(2), 161-198. 
Bernardo, J. M. and Smith, A. F. M. (1994). Bayesian 
Theory. Wiley, New York. 
Berners-Lee, T., Hendler, J., and Lassila, 0. (2001). 
The semantic web. Scientific American, 284(5), 34- 
43. 
Bernoulli, D. (1738). Specimen theoriae novae de 
mensura sortis. Proceedi~~gs of the St. Petersburg Im- 
perial Academy of Scierzces, 5, 175-192. 
Bernstein, A. and Roberts, M. (1958). Computer 
vs. chess player. Scientc9c Americaiz, 198(6), 96-105. 
Bernstein, 
 A,, Roberts, M., Arbuckle, T., and Bel- 
sky, M. S. (1958). A chess playing program for 
the IBM 704. In Proceedings of the 1958 Westerrz 
Joint Computer Conference, pp. 157-159, Los Ange- 
les. American Institute of Electrical Engineers. 
Bernstein, P. L. (1996). Against the Odds: The Re- 
i~zarkable Story of Risk. Wiley, New York. 
Berron, C., Glavieux, 
 A,, and Thitimajshima, P. 
(1993). Near Shannon limit error control-correcting 
coding and decoding: Turbo-codes. 1. In Proc. 
IEEE International Conference on Communications, 
pp. 1064-1070, Geneva, Switzerland. IEEE. 
Berry, D. A. and Fristedt, B. (1985). Bandit Prob- 
lems: Sequential Allocation of Experiments. Chapman 
and Hall, London. 
Bertele, U. and Brioschi, F. (1972). Nonserial dy- 
namicprogramming. Academic Press, New York.

## [trang 1020]

Bibliography 
Bertoli, P., Cimatti, A., and Roveri, M. (2001a). 
Heuristic search + symbolic model checking = effi- 
cient conformant planning. In Proceedings of the Sev- 
enteenth International Joint Conference on Artificial 
Intelligence (IJCAI-OI), pp. 467-472, Seattle. Morgan 
Kaufmann. 
Bertoli, P., Cimatti, A,, Roveri, M., and Traverso, P. 
(200 lb). Planning in nondeterministic domains un- 
der partial observability via symbolic model checking. 
In Proceedings of the Seventeenth international Joint 
Conference on Artificial Intelligence (IJCAI-Ol), pp. 
473-478, Seattle. Morgan Kaufmann. 
Bertsekas, D. (1987). Dynamic Programming: Deter- 
ministic and Stochastic Models. Prentice-Hall, Upper 
Saddle River, New Jersey. 
Bertsekas, D. and Tsitsiklis, J. N. (1996). Neuro- 
dynamic programming. Athena Scientific, Belmont, 
Massachusetts. 
Bertsekas, D. and Tsitsiklis, J. N. (2002). Introduc- 
tion to Probability. Athena Scientific, Belmont, Mas- 
sachusetts. 
Bibel, W. (1981). On matrices with connections. 
Journal of the Association for Computing Machinery, 
28(4), 633445. 
Bibel, W. (1993). Deduction: Automated bgic. Aca- 
demic Press, London. 
Biggs, N. L., Lloyd, E. K., and Wilson, R. J. (1986). 
Graph Theory 1736-1936. Oxford University Press, 
Oxford, UK. 
Binder, J., Koller, D., Russell, S. J., and Kanazawa, K. 
(1997a). Adaptive probabilistic networks with hidden 
variables. Machine Learning, 29,213-244. 
Binder, J., Murphy, K., and Russell, S. J. (1997b). 
Space-efficient inference in dynamic probabilistic net- 
works. In Proceedings of the Fifeenth International 
Joint Conference on Artificial Intelligence (IJCAI-97), 
pp. 1292-1296, Nagoya, Japan. Morgan Kaufmann. 
Binford, T. 0. (1 97 1). Visual perception by computer. 
Invited paper presented at the IEEE Systems Science 
and Cybernetics Conference, Miami. 
Binmore, K. (1982). Essays on Foundations of Game 
Theory. Pitman, London. 
Birnbaum, L. and Selfridge, M. (1981). Concep- 
tual analysis of natural language. In Schank, R. and 
Riesbeck, C. (Eds.), Inside Computer Understanding. 
Lawrence Erlbaum, Potomac, Maryland. 
Biro, J. 1. and Shahan, R. W. (Eds.). (1982). Mind, 
Brain and Function: Essays in the Philosophy of 
Mind. University of Oklahoma Press, Norman, Ok- 
lahoma. 
Birtwistle, G., Dahl, 0.-J., Myrhaug, B., and Ny- 
gaard, K. (1 973). Simula Begin. St~~dentliteratur 
(Lund) and Auerbach, New York. 
Bishop, C. M. (1995). Neural Networks for Pattern 
Recognition. Oxford University Press, Oxford, UK. 
Bistarelli, S., Montanari, U., and Rossi, F. (1997). 
Semiring-based constraint satisfaction and optirniza- 
tion. Journal of the Association for Computing Ma- 
chine~, 44(2), 201-236. 
Bitner, J. R. a,nd Reingold, E. M. (1975). Backtrack 
programming techniques. Communications of the As- 
sociation for Computing Machinery, 18(1 
I), 651-656. 
Blei, D. M., Ng, A. Y., and Jordan, M. I. (2001). La- 
tent Dirichlet Allocation. In Neural Information Pro- 
cessing Systems, Vol. 14, Cambridge, Massachusetts. 
MIT Pfiess. 
Blinder, A. S. (1983). Issues in the coordination of 
monetary and fiscal policies. In Monetary Policy Is- 
sues in the 1980s. Federal Reserve Bank, Kansas City, 
Missouri. 
Block, N. (Ed.). (1980). Readings in Philosophy of 
Psychology, Vol. 1. Harvard University Press, Cam- 
'bridge, Massachusetts. 
Blum, 
 A. L. and Furst, M. (1995). Fast planning 
through planning graph analysis. In Proceedings of 
the Fourteenth International Joint Conference on Ar- 
tijicial Intelligence (IJCAI-95), pp. 1636-1642, Mon- 
treal. Morgan Kaufmann. 
Blum, A,. L. and Furst, M. (1997). Fast planning 
through planning graph analysis. Artificial Intelli- 
gence, YO(1-2), 281-300. 
Blumer, A., Ehrenfeucht, A., Haussler, D., and War- 
muth, 
 MI. (1989). Learnability and the Vapnik- 
Chervonenkis dimension. Journal of the Association 
for Computing Machinery, 36(4), 929-965. 
Bobrow-, D. G. (1967). Natural language input for a 
computer problem solving system. In Minsky, M. L. 
(Ed.), Semantic In$ormation Processing, pp. 133-215. 
MIT Press, Cambridge, Massachusetts. 
Bobrow, D. G., Kaplan, R., Kay, M., Norman, D. A., 
Thompson, H., and Winograd, T. (1977). GUS, a 
framedriven dialog system. Artificial Intelligence, 8, 
155-1731. 
Bobrow, D. G. and Raphael, B. (1974). New program- 
ming languages for artificial intelligence research. 
Computing Sun~eys, 6(3), 153-174. 
Boden, 1M. A. (1977). ArtiJicial Intelligence and Nat- 
ural Man. Basic Books, New York. 
Boden, M. A. (Ed.). (1990). The Philosophy of Arti- 
ficial Intelligence. Oxford University press: oxford, 
UK.

## [trang 1021]

Bibliography 
Bonet, B. and Geffner, H. (1999). Planning as heuris- 
tic search: New results. In Proceedings of the Euro- 
pean Conference on Planning, pp. 360-372, Durham, 
UK. Springer-Verlag. 
Bonet, B. and Geffner, H. (2000). Planning with 
incomplete information as heuristic search in belief 
space. In Chien, S., Kambhampati, S., and Knoblock, 
C. A. (Eds.), International Conference on Artificial In- 
telligence Planning and Scheduling, pp. 52-61, Menlo 
Park, California. AAAI Press. 
Boole, G. (1847). The Mathematical Analysis of 
Logic: Being an Essay towards a Calculus of Deduc- 
tive Reasoning. Macmillan, Barclay, and Macmillan, 
Cambridge. 
Boolos, G. S. and Jeffrey, R. C. (1989). Computability 
and Logic (3rd edition). Cambridge University Press, 
Cambridge, UK. 
Booth, T. L. (1969). Probabilistic representation of 
formal languages. In IEEE Conference Record of the 
1969 Tenrh Annual Symposium on Switching and Au- 
tomata Theory, pp. 74-81, Waterloo, Ontario. IEEE. 
Borel, E. (1921). La thCorie du jeu et les Cquations 
intCgrales B noyau symCtrique. Comptes Rendus Heb- 
dornadaires des Skances de 1'Acadimie des Sciences, 
173, 1304-1308. 
Borenstein, J., Everett, B., and Feng, L. (1996). Navi- 
gating Mobile Robots: Systems and Techniques. A. K. 
Peters, Ltd., Wellesley, MA. 
Borenstein, J. and Koren., Y. (1991). The vector field 
histogram-fast obstacle avoidance for moile robots. 
IEEE Transactions on Robotics and Automation, 7(3), 
278-288. 
Borgida, A., Brachman, R. J., McGuinness, D. L., and 
Alperin Resnick, L. (1989). CLASSIC: A structural 
data model for objects. SIGMOD Record, 18(2), 58- 
67. 
Boser, B. E., Guyon, I. M., and Vapnik, V. N. (1992). 
A training algorithm for optimal margin classifiers. 
In Proceedings of the Fifth Annual ACM Workshop 
on Computational Learning Theory (COLT-92), Pitts- 
burgh, Pennsylvania. ACM Press. 
Boutilier, C. and Brafman, R. I. (2001). Partial-order 
planning with concurrent interacting actions. Journal 
of Artificial Intelligence Research, 14, 105-136. 
Boutilier, C., Dearden, R., and Goldszmidt, M. 
(2000). Stochastic dynamic programming with fac- 
tored representations. Artificial Intelligence, 121,49- 
107. 
Boutilier, C., Reiter, R., and Price, B. (2001). Sym- 
bolic dynamic programming for first-order MDPs. In 
Proceedings of the Seventeenth International Joint 
Conference on Artzjicial Intelligence (IJCAI-OI), pp. 
467472, Seattle. Morgan Kaufmann. 
Boutilier, C., Reiter, R., Soutchanski, M., and Thrun, 
S. (2000). Decision-theoretic, high-level agent pro- 
gramming in the situation calculus. In Proceedings 
of the Seventeenth National Conference on Artificial 
Intelligence (MI-OO), pp. 355-362, Austin, Texas. 
AAAI Press. 
Box, G. E. P. (1957). Evolutionary operation: A 
method of increasing industrial productivity. Applied 
Statistics, 6, 8 1-101. 
Boyan, J. A. (2002). Technical update: Least-squares 
temporal difference learning. Machine Learning, 
49(2-3), 233-246. 
Boyan, J. A. and Moore, A. W. (1998). Learning eval- 
uation functions for global optimization and Boolean 
satisfiability. In Proceedings of the Fifteenth Na- 
tional Conference on Artificial Intelligence (MI-98), 
Madison, Wisconsin. AAAI Press. 
Boyen, X., Friedman, N., and Koller, D. (1999). Dis- 
covering the hidden structure of complex dynamic 
systems. In Uncertainty in ArtiJicial Intelligence: 
Proceedings of the Fifeenth Conference, Stockholm. 
Morgan Kaufmann. 
Boyer, R. S. andMoore, J. S. (1979). A Computational 
Logic. Academic Press, New York. 
Boyer, R. S. and Moore, J. S. (1984). Proof checking 
the RSA public key encryption algorithm. American 
Mathernatical Monthly, 91(3), 18 1-1 89. 
Brachman, R. J. (1979). On the epistemological status 
of semantic networks. In Findler, N. V. (Ed.), Associa- 
tive Networks: Representation and Use of Knowledge 
by Computers, pp. 3-50. Academic Press, New York. 
Brachman, R. J., Fikes, R. E., and Levesque, H. J. 
(1983). Krypton: A functional approach to knowledge 
representation. Computer, 16(10), 67-73. 
Brachman, R. J. and Levesque, H. J. (Eds.). (1985). 
Readings in Knowledge Representation. Morgan 
Kaufmann, San Mateo, California. 
Bradtke, S. J. and Barto, A. G. (1996). Linear least- 
squares algorithms for temporal difference learning. 
Machine Learning, 22, 33-57. 
Brafman, R. I. and Tennenholtz, M. (2000). A near 
optimal polynomial time algorithm for learning in cer- 
tain classes of stochastic games. Artificial Intelligence, 
121,31-47. 
Braitenberg, V. (1984). Vehicles: Experiments in Syn- 
thetic Psychology. MIT Press. 
Bransford, J. and Johnson, M. (1973). Consideration 
of some problems in comprehension. In Chase, W. G. 
(Ed.), Visual Information Processing. Academic Press, 
New York.

## [trang 1022]

Bibliography 
Bratko, I. (1986). Prolog Programming for Artificial 
Intelligence (1st edition). Addison-Wesley, Reading, 
Massachusetts. 
Bratko, I. (2001). Prolog Programming for Artificial 
Intelligence (Third edition). Addison-Wesley, Read- 
ing, Massachusetts. 
Bratman, M. E. (1987). Intention, Plans, and Prac- 
tical Reason. Harvard University Press, Cambridge, 
Massachusetts. 
Bratman, M. E. (1992). Planning and the stability of 
intention. Minds and Machines, 2(1), 1-16. 
Breese, J. S. and Heckerman, D. (1996). Decision- 
theoretic troubleshooting: A framework for repair and 
experiment. In Uncertainty in Artificial Intelligence: 
Proceedings of the Twelfih Conference, pp. 124-132, 
Portland, Oregon. Morgan Kaufmann. 
Breiman, L. (1996). Bagging predictors. Machine 
Learning, 26(2), 123-140. 
Breiman, L., Friedman, J., Olshen, R. A., and Stone, 
P. J. (1984). Classification and Regression Trees. 
Wadsworth International Group, Belmont, California. 
Brelaz, D. (1979). New methods to color the vertices 
of a graph. Communications of the Association for 
Computing Machinery, 22(4), 25 1-256. 
Brent, R. P. (1973). Algorithms for mirzimization with- 
out derivatives. Prentice-Hall, Upper Saddle River, 
New Jersey. 
Bresnan, J. (1982). The Mental Representation of 
Grammatical Relations. MIT Press, Cambridge, Mas- 
sachusetts. 
Brewka, G., Dix, J., and Konolige, K. (1997). 
Nononotonic Reasoning: An Overview. CSLI Publi- 
cations, Stanford, California. 
Bridle, J. S. (1990). Probabilistic interpretation of 
feedforward classification network outputs, with rela- 
tionships to statistical pattern recognition. In Fogel- 
man SouliC, E and HCrault, 9. (Eds.), 
Neurocomputing: 
Algorithms, Architectures and Applications. Springer- 
Verlag, Berlin. 
Briggs, R. (1985). Knowledge representation in San- 
skrit and artificial intelligence. AI Magazine, 6(1), 32- 
39. 
Brin, S. and Page, L. (1998). The anatomy of a large- 
scale hypertextual web search engine. In Proceedings 
of the Seventh World Wide Web Conference, Brisbane, 
Australia. 
Broadbent, D. E. (1958). Perception and communica- 
tion. Pergamon, Oxford, UK. 
Brooks, R. A. (1986). A robust layered control sys- 
tem for a mobile robot. IEEE Journal of Robotics and 
Automation, 2, 14-23. 
Brooks, R. A. (1989). Engineering approach to build- 
ing complete, intelligent beings. Proceedings of the 
SPIE-the International Society for Optical Engineer- 
ing, 1002,618-625. 
Brooks, R. A. (1990). Elephants don't play chess. Au- 
tonomous Robots, 6, 3-15, 
Brooks, R. A. (1991). Intelligence without represen- 
tation. Airtijicial Intelligence, 47(1-3), 139-1 59. 
Brooks, R. A. and Lozano-Perez, T. (1985). A sub- 
division algorithm in configuration space for findpath 
with rotation. IEEE Transactions on Systems, Man and 
Cybernetics, 15(2), 224-233. 
Brown, Pd., Gmndy, W., Lin, D., Cristianini, N., Sug- 
net, C., Furey, T., Ares, M., and Haussler, D. (2000). 
Knowle~dge-based analysis of microarray gene expres- 
sion data using support vector machines. In Proceed- 
ings of the national Academy of Sciences, Vol. 97, pp. 
262-267. 
Brown, P. E, Cocke, J., Della Pietra, S. A., 
Della Pietra, 
 \I. J., Jelinek, F., Mercer, R. L., and 
Roossin, P. (1988). A statistical approach to language 
translation. In Proceedings of the 12th International 
Conference on Computational Linguistics, pp. 71-76, 
Budapest. John von Neumann Society for Computing 
Sciences. 
Brown, P. F., Della Pietra, S. A., Della Pietra, V. J., 
and Mercer, R. L. (1993). The mathematics of statis- 
tical machine translation: Parameter estimation. Com- 
putational Linguistics, 19(2), 263-3 1 1. 
Brownston, L., Farrell, R., Kant, E., and Martin, N. 
(1985). Programming expert systems in OPS5: An 
introduction to rule-based programming. Addison- 
Wesley, Reading, Massachusetts. 
Brndno, A. L. (1963). Bounds and valuations for 
shortening the scanning of variations. Problems of Cy- 
bernetics, 10,225-241. 
Bruner, J. S., Goodnow, J. J., and Austin, G. A. 
(1 957). A Study of Thinking. Wiley, New York. 
Bryant, R. E. (1992). Symbolic Boolean manipulation 
with ordered binary decision diagrams. ACM Comput- 
ing Surveys, 24(3), 293-318. 
Bryson, A. E. and Ho, Y.-C. (1969). Applied Optimal 
Control. Blaisdell, New York. 
Buchanark, B. G. and Mitchell, T. M. (1978). Model- 
directed learning of production rules. In Waterman, 
D. A. and Hayes-Rotb, F. (Eds.), Pattern-Directed In- 
ference Systems. pp. 297-312. Academic Press, New 
York.

## [trang 1023]

Bibliography 
Buchanan, B. G., Mitchell, T. M., Smith, R. G., and 
Johnson, C. R. (1978). Models of learning systems. 
In Encyclopedia of Computer Science and Technology, 
Vol. 1 1. Dekker, New York. 
Buchanan, B. G. and Shortliffe, E. H. (Eds.). (1984). 
Rule-Based Expert Systems: The MYCIN Experi- 
ments of the Stanford Heuristic Programming Project. 
Addison-Wesley, Reading, Massachusetts. 
Buchanan, B. G., Sutherland, G. L., and Feigenbaum, 
E. A. (1969). Heuristic DENDRAL: A program for 
generating explanatory hypotheses in organic chem- 
istry. In Meltzer, B., Michie, D., and Swann, M. (Eds.), 
Machine Intelligence 4, pp. 209-254. Edinburgh Uni- 
versity Press, Edinburgh, Scotland. 
Bundy, A. (1999). A survey of automated deduction. 
In Wooldridge, M. J. and Veloso, M. (Eds.), Artificial 
intelligence today: Recent trends and developments, 
pp. 153-174. Springer-Verlag, Berlin. 
Bunt, H. C. (1985). The formal representation of 
(quasi-) continuous concepts. In Hobbs, J. R. and 
Moore, R. C. (Eds.), Formal Theories of the Com- 
monsense World, chap. 2, pp. 37-70. Ablex, Norwood, 
New Jersey. 
Burgard, W., Cremers, A. B., Fox, D., Hanel, D., 
Lakemeyer, G., Schulz, D., Steiner, W., and Thrun, S. 
(1999). Experiences with an interactive museum tour- 
guide robot. Artificial Intelligence, 114(1-2), 3-55. 
Buro, M. (2002). Improving heuristic mini-max 
search by supervised learning. Artificial Intelligence, 
134(1-2), 85-99. 
Burstall, R. M. (1974). Program proving as hand sim- 
ulation with a little induction. In Information Process- 
ing '74, pp. 308-312. ElsevierNorth-Holland, Ams- 
terdam, London, New York. 
Burstall, R. M. and Darlington, J. (1977). A trans- 
formation system for developing recursive programs. 
Journal of the Association for Computing Machinery, 
24(1), 44-67. 
Burstein, J., Leacock, C., and Swartz, R. (2001). 
Automated evaluation of essays and short answers. 
In Fifth International Computer Assisted Assessment 
(CAA) Conference, Loughborough, U.K. Loughbor- 
ongh University. 
Bylander, T. (1992). Complexity results for serial de- 
composability. In Proceedings of the Tenth National 
Conference on Art$cial Intelligence (AAAI-92), pp. 
729-734, San Jose. AAAI Press. 
Bylander, T. (1994). The computational complexity 
of propositional strips planning. Artificial Intelligence, 
69,165-204. 
Calvanese, D., Lenzerini, M., and Nardi, D. (1999). 
Unifying class-based representation formalisms. Jour- 
nal of Artificial Intelligence Research, 11, 199-240. 
Campbell, M. S., Hoane, A. J., and Hsu, F.-H. (2002). 
Deep Blue. Artificial Intelligence, 134(1-2), 57-83. 
Canny, J. and Reif, J. (1987). New lower bound tech- 
niques for robot motion planning problems. In IEEE 
Symposium on Foundations of Computer Science, pp. 
3948. 
Canny, J. (1986). A computational approach to edge 
detection. IEEE Transactions on Patterpz Analysis and 
Machine Intelligence (PAMI), 8,679-698. 
Canny, J. (1988). The Complexity of Robot Motion 
Planning. MIT Press, Cambridge, Massachusetts. 
Carbonell, 5. G. (1983). Derivational analogy and its 
role in problem solving. In Proceedings of the Na- 
tional Conference on Art$cial Intelligence (AAAI-83), 
pp. 64-69, Washington, DC. Morgan Kaufmann. 
Carbonell, J. G., Knoblock, C. A., and Minton, S. 
(1989). PRODIGY: An integrated architecture for 
planning and learning. Technical report CMU-CS-89- 
189, Computer Science Department, Carnegie-Mellon 
University, Pittsburgh. 
Carbonell, J. R. and Collins, A. M. (1973). Natural 
semantics in artificial intelligence. In Proceedings of 
the Third International Joint Conference on Artificial 
Intelligence (IJCAI-73), pp. 344-351, Stanford, Cali- 
fornia. IJCAII. 
Carnap, R. (1928). Der logische Aufbau der Welt. 
Weltkreis-verlag, Berlin-Schlachtensee. Translated 
into English as (Carnap, 1967). 
Carnap, R. (1948). On the application of inductive 
logic. Philosophy and Phenomenological Research, 8, 
133-148. 
Carnap, R. (1950). Logical Foundations of Probabil- 
ity. University of Chicago Press, Chicago. 
Carrasco, R. C., Oncina, J., and Calera, J. (1998). 
Stochastic Inference of Regular Tree Languages, Vol. 
1433 of Lecture Notes in Computer Science. Springer- 
Verlag, Berlin. 
Cassandra, A. R., Kaelbling, L. P., and Littman, 
M. L. (1994). Acting optimally in partially observable 
stochastic domains. In Proceedings of the Twelfth Na- 
tional Conference on Artificial Intelligence (AAAI-94), 
pp. 1023-1028, Seattle. AAAI Press. 
Ceri, S., Gottlob, G., and Tanca, L. (1990). Logicpro- 
gramming and databases. Springer-Verlag, Berlin. 
Chakrabarti, P. P., Ghose, S., Acharya, A., and 
de Sarkar, S. C. (1989). Heuristic search in restricted 
memory. Artificial Intelligence, 41(2), 197-222.

## [trang 1024]

Bibliography 
Chan, W. P., Prete, F., and Dickinson, M. H. (1998). 
Visual input to the efferent control system of a fly's 
'gyroscope'. Science, 289,289-292. 
Chandra, A. K. and Harel, D. (1980). Computable 
queries for relational data bases. Journal of Computer 
and System Sciences, 21(2), 156-178. 
Chandra, A. K. and Merlin, P. M. (1977). Optimal 
implementation of conjunctive queries in relational 
databases. In Proceedings of the 9th Annual ACM 
Syrnposiunz on Theory of Computing, pp. 77-90, New 
York. ACM Press. 
Chang, C.-L. and Lee, R. C.-T. (1973). Symbolic 
Logic and Mechanical Theorem Proving. Academic 
Press, New York. 
Chapman. D. (1987). Planning for conjunctive goals. 
Artijicial Intelligence, 32(3), 333-377. 
Charniak, E. (1993). Statistical Language Learning. 
MIT Press, Cambridge, Massachusetts. 
Charniak, E. (1996). Tree-bank grammars. In Pro- 
ceedings of the Thirteenth National Conference on Ar- 
tijicial Intelligence (AAAI-961, pp. 1031-1036, Port- 
land, Oregon. AAAI Press. 
Charniak, E. (1997). Statistical parsing with a 
context-free grammar and word statistics. In Proceed- 
ings of the Fourteenth National Conference on Art$- 
cia1 Intelligence (AAAI-971, pp. 598-603, Providence, 
Rhode Island. AAAI Press. 
Charniak, E. and Goldman, R. (1992). A Bayesian 
model of plan recognition. Art$cial Intelligence, 
64(1), 53-79. 
Charniak, E. and McDermott, D. (1985). Introduc- 
tion to Artijicial Intelligence. Addison-Wesley, Read- 
ing, Massachusetts. 
Charniak, E., Riesbeck, C., McDermott, D., and 
Meehan, J. (1987). Artificial Intelligence Program- 
ming (2nd edition). Lawrence Erlbaum Associates, 
Potomac, Maryland. 
Chatfield, C. (1989). The Analysis of Time Series: An 
Introduction (4th edition). Chapman and Hall, Lon- 
don. 
Cheeseman, P. (1985). In defense of probability. In 
Proceedings of the Ninth International Joint Confer- 
ence on Artllficial Intelligence (IJCAI-85), pp. 1002- 
1009, Los Angeles. Morgan Kaufmann. 
Cheeseman, P. (1988). An inquiry into computer un- 
derstanding. Computational Intelligence, 4(1), 58-66. 
Cheeseman, P., Kanefsky, B., and Taylor, W. (1991). 
Where the really hard problems are. In Proceedings 
of the Twelfth International Joint Conference on Ar- 
t13cial Intelligence (IJCAI-91), pp. 331-337, Sydney. 
Morgan Kaufmann. 
Cheeseman, P., Self, M., Kelly, J., and Stutz, J. 
(1988). Bayesian classification. In Proceedings of the 
Seventh lfational Conference on Artijicial Intelligence 
(AAAI-88), Vol. 2, pp. 607-611, St. Paul, Minnesota. 
Morgan Kaufmann. 
Cheeseman, P. and Stutz, J. (1996). Bayesian classi- 
fication (Autoclass): Theory and results. In Fayyad, 
W., Piatesky-Shapiro, G., Smyth, P., and IJthumsamy, 
R. (Eds.), Advances in Knowledge Discovery and Data 
Mining. AAAI PressIMIT Press, Menlo Park, Califor- 
nia. 
Cheng, J. and Druzdzel, M. J. (2000). AIS-BN: An 
adaptive importance sampling algorithm for evidential 
reasoning in large Bayesian networks. Journal of Ar- 
tificial li~telligence Research, 13, 155-1 88. 
Cheng, J., Grerner, R., Kelly, J., Bell, D. A., and Liu, 
W. (2002). Learning Bayesian networks from data: An 
information-theory based approach. Artificial Intelli- 
gence, 137,43-90. 
Chierchia, G. and 
 McConnell-Ginet, S. (1990). 
Meaning and Grammar. MIT Press, Cambridge, Mas- 
sachusetts. 
Chomskjr, N. ( 1956). Three models for the description 
of language. IRE Transactions on Information Theory, 
2(3), 113-124. 
Chomsky, N. (1957). Syntactic Structures. Mouton, 
The Hague and Paris. 
Chomsky, N. (1980). Rules and representations. The 
Behavioral and Brain Sciences, 3, 1-61. 
Choset, H. (1996). Sensor Based Motion Planning: 
The Hierarchical Generalized Voronoi Graph. Ph.D. 
thesis, California Institute of Technology. 
Chung, K. L. (1979). Elementary Probability The- 
ory with Stocha.rtic Processes (3rd edition). Springer- 
Verlag, Berlin. 
Church, A. (1936). A note on the 
Entscheidungsprob- 
lem. Journal of Symbolic Logic, 1, 4041 and 101- 
102. 
Church, K. and Patil, R. (1982). Coping with syntac- 
tic ambiguity or how to put the block in the box on the 
table. American Journal of Computational Linguistics, 
8(34), 139-149. 
Church, IK. and Gale, W. A. (1991). A compari- 
son of the enhanced Good-Turing and deleted estima- 
tion methods for estimating probabilities of English bi- 
grams. Computer Speech and Language, 5, 19-54. 
Churchland, P. M. (1979). Scientific Realism and the 
Plasticity of Mind. Cambridge University Press, Cam- 
bridge, UK.

## [trang 1025]

Bibliography 
Churchland, P. M. and Churchland, P. S. (1982). 
Functionalism, qualia, and intentionality. In Biro, J. I. 
and Shahan, R. W. (Eds.), Mind, Brain and Function: 
Essays in the Philosophy of Mind, pp. 121-145. Uni- 
versity of Oklahoma Press, Norman, Oklahoma. 
Churchland, P. S. (1986). Neurophilosophy: Toward 
a Unijied Science of the Mind-Brain. MIT Press, Cam- 
bridge, Massachusetts. 
Cimatti, 
A,, Roveri, M., and Traverso, P. (1998). Au- 
tomatic OBDD-based generation of universal plans in 
non-deterministic domains. In Proceedings of the Fif- 
teenth National Conference on Artijicial Intelligence 
(AAAI-98), pp. 875-881, Madison, Wisconsin. AAAI 
Press. 
Clark, K. L. (1978). Negation as failure. In Gallaire, 
H. and Minker, J. (Eds.), Logic and Data Bases, pp. 
293-322. Plenum, New York. 
Clark, P. and Niblett, T. (1989). The CN2 induction 
algorithm. Machine Learning, 3, 261-283. 
Clarke, A. C. (1968a). 2001: A Space Odyssey. 
Signet. 
Clarke, A. C. (1968b). The world of 2001. Vogue. 
Clarke, E. and Grumberg, 0. (1987). Research on au- 
tomatic verification of finite-state concurrent systems. 
Annual Review of Computer Science, 2,269-290. 
Clarke, E., Grumberg, O., and Peled, D. (1999). 
Model Checking. MIT Press, Cambridge, Mas- 
sachusetts. 
Clarke, M. R. B. (Ed.). (1977). Advances in Computer 
Chess 1. Edinburgh University Press, Edinburgh, Scot- 
land. 
Clearwater, S. H. (Ed.). (1996). Market-Based Con- 
trol. World Scientific, Singapore and Teaneck, New 
Jersey. 
Clocksin, W. F. and Mellish, C. S. (1994). Program- 
ming in Prolog (4th edition). Springer-Verlag, Berlin. 
Clowes, M. B. (1971). On seeing things. Artijicial 
Intelligence, 2(1), 79-1 16. 
Cobham, A. (1964). The intrinsic computational dif- 
ficulty of functions. In Bar-Hillel, Y. (Ed.), Proceed- 
ings of the 1964 International Congress for Logic, 
Methodology, and Philosophy of Science, pp. 24-30, 
Jerusalem. 
Elsevier/North-Holland. 
Cobley, P. (1997). Introducing Semiotics. Totem 
Books, New York. 
Cohen, J. (1988). A view of the origins and develop- 
ment of PROLOG. Communications of the Associa- 
tion for Computing Machinery, 31,26-36. 
Cohen, P. R. (1995). Empirical methods for art8cial 
intelligence. MIT Press, Cambridge, Massachusetts. 
Cohen, P. R. and Levesque, H. J. (1990). Intention is 
choice with commitment. ArtiJicial Intelligence, 42(2- 
3), 213-261. 
Cohen, P. R., Morgan, J., and Pollack, M. E. (1990). 
Intentions in Communication. MIT Press, Cambridge, 
Massachusetts. 
Cohen, P. R. and Perrault, C. R. (1979). Elements of 
a plan-based theory of speech acts. Cognitive Science, 
3(3), 177-212. 
Cohen, W. W. and Page, C. D. (1995). Learnability 
in inductive logic programming: Methods and results. 
New Generation Computing, 13(34), 369-409. 
Cohn, A. G., Bennett, B., Gooday, J. M., and Gotts, N. 
(1997). RCC: A calculus for region based qualitative 
spatial reasoning. GeoInformatica, 1, 275-3 16. 
Collins, M. J. (1996). A new statistical parser based 
on bigram lexical dependencies. In Joshi, A. K. 
and Palmer, M. (Eds.), Proceedings of the Thirty- 
Fourth Annual Meeting of the Association for Compu- 
tational Linguistics, pp. 184-19 1, San Francisco. Mor- 
gan Kaufmann Publishers. 
Collins, M. J. (1999). Head-driven Statistical Models 
for Natural Language Processing. Ph.D. thesis, Uni- 
versity of Pennsylvania. 
Collins, M. and Duffy, K. (2002). New ranking algo- 
rithms for parsing and tagging: Kernels over discrete 
structures, and the voted perceptron. In Proceedings 
of the ACL. 
Colmerauer, A. (1975). Les grammaires de metamor- 
phose. Tech. rep., Groupe $Intelligence Artificielle, 
Universitk de Marseille-Luminy. 
Colmerauer, A., Kanoui, H., Pasero, R., and Rous- 
sel, P. (1973). Un systCme de communication homme- 
machine en Fran~ais. Rapport, Groupe d'Intelligence 
Artificielle, UniversitC d' Aix-Marseille 11. 
Condon, J. H. and Thompson, K. (1982). Belle chess 
hardware. In Clarke, M. R. B. (Ed.), Advances in Com- 
puter Chess 3, pp. 45-54. Pergamon, Oxford, UK. 
Congdon, C. B., Huber, M., Kortenkamp, D., Bidlack, 
C., Cohen, C., Huffman, S., Koss, E, Raschke, U., and 
Weymouth, T. (1992). CARMEL versus Flakey: A 
comparison of two robots. Tech. rep. Papers from the 
AAAI Robot Competition, RC-92-01, American As- 
sociation for Artificial Intelligence, Menlo Park, CA. 
Connell, J. (1989). A Colony Architecture for an Ar- 
tificial Creature. Ph.D. thesis, Artificial Intelligence 
Laboratory, MIT, Cambridge, MA. also available as 
A1 Technical Report 115 1. 
Cook, S. A. (1971). The complexity of theorem- 
proving procedures. In Proceedings of the 3rd Annual 
ACM Symposium on Theory of Computing, pp. 151- 
158, New York. ACM Press.

## [trang 1026]

Bibliography 
Cook, S. A. and Mitchell, D. (1997). Finding hard 
instances of the satisfiability problem: A survey. In 
Du, D., Gu, J., and Pardalos, P. (Eds.), Satisfiability 
problems: Theory and applications. American Mathe- 
matical Society, Providence, Rhode Island. 
Cooper, G. (1990). The computational complexity 
of probabilistic inference using Bayesian belief net- 
works. Artijicial Intelligence, 42,39345. 
Cooper, G. and Herskovits, E. (1992). A Bayesian 
method for the induction of probabilistic networks 
from data. Machine Learning, 9, 309-347. 
Copeland, J. (1993). Artificial Intelligence: A Philo- 
sophical Introduction. Blackwell, Oxford, UK. 
Copernicus (1543). De Revolutionibus Orbium 
Coelestium. Apud Ioh. Petreium, Nuremberg. 
Cormen, T. H., Leiserson, C. E., and Rivest, R. 
(1990). Introduction to Algorithms. MIT Press, Cam- 
bridge, Massachusetts. 
Cortes, C. and Vapnik, V. N. (1995). Support vector 
networks. Machine Learning, 20,273-297. 
Cournot, A. (Ed.). (1838). Recherches sur les 
principes math6matiques de la the'orie des richesses. 
L. Hachette, Paris. 
Covington, M. A. (1994). Natural Language Process- 
ing for Prolog Programmers. Prentice-Hall, Upper 
Saddle River, New Jersey. 
Cowan, J. D. and Sharp, D. H. (1988a). Neural nets. 
Quarterly Reviews of Biophysics, 21, 365-427. 
Cowan, J. D. and Sharp, D. H. (1988b). Neural nets 
and artificial intelligence. Daedalus, 11 7, 85-1 2 1. 
Cox, I. (1993). A review of statistical data association 
techniques for motion correspondence. Internatior~al 
Journal of Computer Ksion, 10,53-66. 
Cox, I. and Hingorani, S. L. (1994). An efficient 
implementation and evaluation of Reid's multiple hy- 
pothesis tracking algorithm for visual tracking. In Pro- 
ceedings of the 12th International Conference on Pat- 
tern Recognition, Vol. 1, pp. 437-442, Jernsalem, Is- 
rael. International Association for Pattern Recognition 
(TAPR). 
Cox, I. and Wilfong, G. T. (Eds.). (1990). Autonomous 
Robot Vehicles. Springer Verlag, Berlin. 
Cox, R. T. (1946). Probability, frequency, and reason- 
able expectation. American Journal of Physics, 14(1), 
1-13. 
Craig, J. (1989). Introduction to Robotics: Mechanics 
and Control (2nd Edition). Addison-Wesley Publish- 
ing, Enc., Reading, MA. 
Craik, K. J. (1943). The Nature of Explanation. Cam- 
bridge University Press, Cambridge, UK. 
Crawford, J. 14. and Auton, L. D. (1993). Experimen- 
tal results on the crossover point in satisfiability prob- 
lems. In Proceedings ofthe Eleventh National Confer- 
ence on .Art@cial Intelligence (AAAI-93), pp. 21-27, 
Washington, DC. AAAI Press. 
Cristianini, N. and Scholkopf, B. (2002). Support 
vector machines and kernel methods: The new genera- 
tion of learning machines. AI Magazine, 23(3), 3 1-41. 
Cristianini, N. and Shawe-Taylor, J. (2000). An intro- 
duction to support vector machines and other kernel- 
based learning methods. Cambridge University Press, 
Cambridge, UK. 
Crockett, L. (1994). The Turing Test and the Frame 
Problem: AI's Mistaken Understanding of Intelli- 
gence. Ablex, Nonvood, New Jersey. 
Cross, S. E. and Walker, E. (1994). Dart: Apply- 
ing knowledge based planning 
and scheduling to cri- 
sis action planning. In Zweben, M. and Fox, M. S. 
(Eds.), Intelligent Scheduling, pp. 7 11-729. Morgan 
Kaufmann, San~ Mateo, California. 
Cruse, 
]Dl. A. (1986). Lexical Semantics. Cambridge 
University Press. 
Culberson, J. and Schaeffer, J. (1998). Pattern 
databases. Computational Intelligence, J4(4), 3 18- 
334. 
Cullingford, IR. E. (1981). Integrating knowl- 
edge sources for computer "understanding" tasks. 
IEEE Transactions on Systems, Man and Cybernetics 
(SMC), 
.I I. 
Cussens, J. and Dzeroski, S. (2000). Learning Lan- 
guage in Logic, Vol. 1925 of Lecture Notes in Com- 
puter Science. Springer-Verlag, Berlin. 
Cybenko, G. (1988). Continuous valued neural net- 
works with two hidden layers are sufficient. Technical 
report, Department of Computer Science, Tufts Uni- 
versity, Medford, Massachusetts. 
Cybenko, G. (1989). Approximation by superposi- 
tions of a sigmoidal function. Mathematics of Con- 
trols, Signals, and Systems, 2, 303-314. 
Daganzo, C. (1979). Multinomial probit: The theory 
and its a,pplication to demand forecasting. Academic 
Press, New York. 
Dagum, P. and Luby, M. (1993). Approximating prob- 
abilistic inference in Bayesian belief networks is NP- 
hard. Artijcial Intelligence, 60(1), 141-153. 
Dahl, 0.-J., Myrhaug, B., and Nygaard, K. (1970). 
(Simula 67) common base language. Tech. rep. N. S- 
22, Norsk Regnesentral (Norwegian Computing Cen- 
ter), Oslo.

## [trang 1027]

998 Bibliography 
Dale, R., Moisl, H., and Somers, H. (2000). Handbook 
of Natural Language Processing. Marcel Dekker, New 
York. 
Dantzig, G. B. (1949). Programming of interdepen- 
dent activities: 11. mathematical model. Econometrica, 
17,200-2 1 1. 
Darwiche, A. (2001). Recursive conditioning. Art@- 
cia1 Intelligence, 126,s-41. 
Darwiche, A. and Ginsberg, M. L. (1992). A symbolic 
generalization of probability theory. In Proceedings 
of the Tenth National Conference on ArtiJicial Intelli- 
gence (AAAI-92), pp. 622-627, San Jose. AAAI Press. 
Darwin, C. (1859). On The Origin of Species by 
Means of Natural Selection. J. Murray, London. 
Darwin, C. (1871). Descent of Man. J. Murray. 
Dasgupta, P., Chakrabarti, P. P., and DeSarkar, S. C. 
(1994). Agent searching in a tree and the optimality 
of iterative deepening. Artijicial Intelligence, 71, 195- 
208. 
Davidson, D. (1980). Essays on Actions and Events. 
Oxford University Press, Oxford, UK. 
Davies, T. R. (1985). Analogy. Informal note IN- 
CSLI-85-4, Center for the Study of Language and In- 
formation (CSLI), Stanford, California. 
Davies, T. R. and Russell, S. J. (1987). A logical ap- 
proach to reasoning by analogy. In Proceedings of 
the Tenth International Joint Conference on Artificial 
Intelligence (IJCAI-87), Vol. 1, pp. 264-270, Milan. 
Morgan Kaufmann. 
Davis, E. (1986). Representing and Acquiring Geo- 
graphic Knowledge. Pitman and Morgan Kaufmann, 
London and San Mateo, California. 
Davis, E. (1990). Representations of Commonsense 
Knowledge. Morgan Kaufmann, San Mateo, Califor- 
nia. 
Davis, K. H., Biddulph, R., and Balashek, S. (1952). 
Automatic recognition of spoken digits. Journal of the 
Acoustical Society of America, 24(6), 637-642. 
Davis, M. (1957). A computer program for Pres- 
burger's algorithm. In Robinson, A. (Ed.), Proving 
Theorems (as Done by Man, Logician, or Machine), 
pp. 215-233, Cornell University, Ithaca, New York. 
Communications Research Division, Institute for De- 
fense Analysis. Proceedings of the Summer Institute 
for Symbolic Logic. Second edition; publication date 
is 1960. 
Davis, M., Logemann, G., and Loveland, D. (1962). A 
machine program for theorem-proving. Communica- 
tions of the Association for Computing Machinery, 5, 
394-397. 
Davis, M. and Putnam, H. (1960). A computing pro- 
cedure for quantification theory. Journal of the Asso- 
ciation for Conzputing Machinery, 7(3), 201 -215. 
Davis, R. and Lenat, D. B. (1982). Knowledge-Based 
Systems in Artificial Intelligence. McGraw-Hill, New 
York. 
Dayan, P. (1992). The convergence of TD(A) for gen- 
eral A. Machine Learning, 8(3-4), 341-362. 
Dayan, P. and Abbott, L. F. (2001). Theoretical Neu- 
roscience: Co~nputational and Mathematical Model- 
ing of Neural Systems. MIT Press, Cambridge, Mas- 
sachusetts. 
de Dombal, F. T., Leaper, D. J., Horrocks, J. C., and 
Staniland, J. R. (1974). Human and computer-aided 
diagnosis of abdominal pain: Further report with em- 
phasis on performance of clinicians. British Medical 
Journal, 1,376-380. 
de Dombal, F. T., Staniland, J. R., and Clamp, S. E. 
(1981). Geographical variation in disease presentation. 
Medical Decision Making, 1, 59-69. 
de Finetti, B. (1937). Le pr6vision: ses lois logiques, 
ses sources subjectives. Ann. Inst. Poincare', 7, 1-68. 
de Freitas, J. F. G., Niranjan, M., and Gee, A. H. 
(2000). Sequential Monte Carlo methods to train neu- 
ral network models. Neural Computation, 12(4), 933- 
953. 
de Kleer, J. (1975). Qualitative and quantitative 
knowledge in classical mechanics. Tech. rep. AI-TR- 
352, MIT Artificial Intelligence Laboratory. 
de Kleer, J. (1986a). An assumption-based TMS. Ar- 
tijicial Intelligence, 28(2), 127-1 62. 
de Kleer, J. (1986b). Extending the ATMS. Artificial 
Intelligence, 28(2), 163-196. 
de Kleer, J. (1986~). Problem solving with the ATMS. 
Artificial Intelligence, 28(2), 197-224. 
de Kleer, J. (1989). A comparison of ATMS and 
CSP techniques. In Proceedings of the Eleventh 
IT?- 
ternational Joint Conference orz Artificial Intelligence 
(IJCAI-89), Vol. 1, pp. 290-296, Detroit. Morgan 
Kaufmann. 
de Kleer, J. and Brown, J. S. (1985). A qualitative 
physics based on confluences. In Hobbs, J. R. and 
Moore, R. C. (Eds.), Formal Theories of the Common- 
sense World, chap. 4, pp. 109-183. Ablex, Norwood, 
New Jersey. 
de Marcken, C. (1996). Unsupervised La~iguage Ac- 
quisition. Ph.D. thesis, MIT. 
De Morgan, A. (1864). On the syllogism IV and on 
the logic of relations. Cambridge Philosophical Trans- 
actions, x, 331-358.

## [trang 1028]

Bibliography 
De Raedt, L. (1992). Interactive Theory Revision: An 
Inductive Logic Programming Approach. Academic 
Press, New York. 
de Saussure, F. (1910 (republished 1993)). Lectures 
on General Linguistics. Pergamon Press, Oxford, UK. 
Deacon, T. W. (1997). Tlze symbolic species: The co- 
evolution of language and the brain. W. W. Norton, 
New York. 
Deale, M., Yvanovich, 
M.> Schnitzius, D., Kautz, D., 
Carpenter, M., Zweben, M., Davis, G., and Daun, B. 
(1994). The space shuttle ground processing schedul- 
ing system. In Zweben, M. and Fox, M. (Eds.), In- 
telligent Scheduling, pp. 423-449. Morgan Kaufmann, 
San Mateo, California. 
Dean, T., Basye, K., Chekaluk, R., and Hyun, S. 
(1990). Coping with uncertainty in a control system 
for navigation and exploration. In Proceedings of the 
Eighth National Conference on Artificial Intelligence 
(MI-90), Vol. 2, pp. 1010-1015, Boston. MIT Press. 
Dean, T. and Boddy, M. (1988). An analysis of time- 
dependent planning. In Proceedings of the Seventh Na- 
tional Conference on ArtiJicial Intelligence (MI-88), 
pp. 49-54, St. Paul, Minnesota. Morgan Kaufmann. 
Dean, T., Firby, R. J., and Miller, D. (1990). Hierar- 
chical planning involving deadlines, travel time, and 
resources. Computational Intelligence, 6(1), 381-398. 
Dean, T., Kaelbling, L. P., Kirman, J., and Nicholson, 
A. (1993). Planning with deadlines in stochastic do- 
mains. In Proceedings of the Eleventh National Con- 
ference on ArtiJicial Intelligence (MI-93), pp. 574- 
579, Washington, DC. AAAI Press. 
Dean, T. and Kanazawa, K. (1989a). A model for pro- 
jection and action. In Proceedings of the Eleventh In- 
ternational Joint Conference on ArtiJicial Intelligence 
(IJCAI-89), pp. 985-990, Detroit. Morgan Kaufmann. 
Dean, T. and Kanazawa, K. (1989b). A model for 
reasoning about persistence and causation. Compu- 
tational Intelligence, 5(3), 142-150. 
Dean, T., Kanazawa, K., and Shewchuk, J. (1990). 
Prediction, observation and estimation in planning and 
control. In 5th IEEE International Symposium on In- 
telligent Control, Vol. 2, pp. 645-650, Los Alarnitos, 
CA. IEEE Computer Society Press. 
Dean, T. and Wellman, M. P. (1991). Planning and 
Control. Morgan Kaufmann, San Mateo, California. 
Debevec, P., Taylor, C., and Malik, J. (1996). Mod- 
eling and rendering architecture from photographs: a 
hybrid geometry- and image-based approach. In Pro- 
ceedings of the 23rd Annual Conference on Computer 
Graphics JSIGGRAPH), pp. 11-20. 
Debreu, G. (1960). Topological methods in cardinal 
utility theory. In Arrow, K. J., Karlin, S., and Sup- 
pes, P. (Eds.), d4athematical Methods in the Social Sci- 
ences, 1959. Stanford University Press, Stanford, Cal- 
ifornia. 
Dechter, R. (1990a). Enhancement schemes for con- 
straint processing: Backjumping, learning and cutset 
decomposition. ArtiJicial Intelligence, 41, 273-312. 
Dechter, R. (1990b). On the expressiveness of net- 
works with hidden variables. In Proceedings of the 
Eighth National Conference on ArtiJicial Intelligence 
(MI-YO), pp. 379-385, Boston. MIT Press. 
Dechter, R. (1992). Constraint networks. In Shapiro, 
S. (Ed.), Encyclopedia ofArtificia1 Intelligence (2nd 
edition)., pp. 276-285. Wiley and Sons, New York. 
Dechter, R. (1999). Bucket elimination: A unifying 
framework for reasoning. Artificial Intelligence, 113, 
41-85. 
Dechter, R. and Frost, D. (1999). Backtracking al- 
gorothms for constraint satisfaction problems. Tech. 
rep., Department of Information and Computer Sci- 
ence, University of California, Irvine. 
Dechter, R. and Pearl, J. (1985). Generalized best-first 
search strategies and the optimality of A*. Journal 
of the Association for Computing Machinery, 32(3), 
505-536. 
Dechter, R. and Pearl, J. (1987). Network-based 
heuristics for constraint-satisfaction problems. Arti- 
ficial Intelligence, 34(1), 1-38. 
Dechter, R. and Pearl, J. (1989). Tree clustering 
for constraint networks. ArtiJicial Intelligence, 38(3), 
353-366. 
DeCoste, D. and Scholkopf, B. (2002). Training in- 
variant support vector machines. Machine Learning, 
46(1), 161-190. 
Dedekimd, R. (1888). Was sind und was sollen die 
Zahlen. Braunschweig, Germany. 
Deerwester, S. C., Dumais, S. T., Landauer, T. K., 
Furnas, (3. W., and Harshman, R. A. (1990). Indexing 
by latent semantic analysis. Journal of the American 
Society of Information Science, 41(6), 391-407. 
DeGroot, M. H. (1970). Optimal Statistical Decisions. 
McGraw-Hill, New York. 
DeGroot, M. !H. (1989). Probability and Statis- 
tics (2nd edition). Addison-Wesley, Reading, Mas- 
sachusetts. 
DeJong, G. (1981). Generalizations based on expla- 
nations. In Proceedings of the Seventh International 
Joint Conference on Artijicial Intelligence (ZJCAI- 
81), pp. 67-69, Vancouver, British Columbia. Morgan 
Kaufmann.

## [trang 1029]

Bibliography 
DeJong, G. (1982). An overview of the FRUMP sys- 
tem. In Lehnert, W. and Ringle, M. (Eds.), Strate- 
gies for Natural Language Processing, pp. 149-176. 
Lawrence Erlbaum, Potomac, Maryland. 
DeJong, G. and Mooney, R. (1986). Explanation- 
based learning: An alternative view. Machine Learn- 
ing, 1, 145-176. 
Dempster, A. P. (1968). A generalization of Bayesian 
inference. Journal of the Royal Statistical Society, 
30 (Series B), 205-247. 
Dempster, A. P., Laird, N., and Rubin, D. (1977). 
Maximum likelihood from incomplete data via the EM 
algorithm. Journal of the Royal Statistical Society, 
39 (Series B), 1-38. 
Denes, P. (1959). The design and operation of the me- 
chanical speech recognizer at University College Lon- 
don. Journal of the British Institution of Radio Engi- 
neers, 19(4), 219-234. 
Deng, X. and Papadimitriou, C. H. (1990). Explor- 
ing an unknown graph. In Proceedings 31st Annual 
Symposium on Foundations of Computer Science, pp. 
355-361, St. Louis. IEEE Computer Society Press. 
Denis, F. (2001). Learning regular languages from 
simple positive examples. Machine Learning, 44(1/2), 
37-66. 
Dennett, D. C. (1971). Intentional systems. The Jour- 
nal of Philosophy, 68(4), 87-106. 
Dennett, D. C. (1978). Why you can't make a com- 
puter that feels pain. Synthese, 38(3). 
Dennett, D. C. (1984). Cognitive wheels: the frame 
problem of AI. In Hookway, C. (Ed.), Minds, Ma- 
chines, and Evolution: Philosophical Studies, pp. 
129-15 1. Cambridge University Press, Cambridge, 
UK. 
Deo, N. and Pang, C.-Y. (1984). Shortest path algo- 
rithms: Taxonomy and annotation. Networks, 14(2), 
275-323. 
Descartes, R. (1637). Discourse on method. In Cot- 
tingham, J., Stoothoff, R., and Murdoch, D. (Eds.), 
The Philosophical Writings of Descartes, Vol. I. Cam- 
bridge University Press, Cambridge, UK. 
Descotte, Y. and Latombe, J.-C. (1985). Making com- 
promises among antagonist constraints in a planner. 
Art$cial Intelligence, 27, 183-217. 
Devroye, L. (1987). A course in density estimation. 
Birkhauser, Boston. 
Devroye, L., Gyorfi, L., and Lugosi, G. (1996). A 
probabilistic theory of pattern recognition. Springer- 
Verlag, Berlin. 
Dickmanns, E. D. and Zapp, A. (1987). Autonomous 
high speed road vehicle guidance by computer vi- 
sion. In Isermann, R. (Ed.), Automatic Control-World 
Congress, 1987: Selected Papers from the 10th Trien- 
nial World Congress of the International Federation of 
Automatic Control, pp. 221-226, Munich. Pergamon. 
Dietterich, T. (1990). Machine learning. Annual Re- 
view of Computer Science, 4,255-306. 
Dietterich, T. (2000). Hierarchical reinforcement 
learning with the MAXQ value function decomposi- 
tion. Journal of Art$cial Intelligence Research, 13, 
227-303. 
DiGioia, A. M., Kanade, T., and Wells, P. (1996). 
Final report of the second international workshop on 
robotics and computer assisted medical interventions. 
Computer Aided Surgery, 2,69-101. 
Dijkstra, E. W. (1959). A note on two problems in 
connexion with graphs. Numerische Mathematik, 1, 
269-27 1. 
Dissanayake, G., Newman, P., Clark, S., Durrant- 
Whyte, H., and Csorba, M. (2001). A solution to the 
simultaneous localisation and map building (SLAM) 
problem. IEEE Transactions of Robotics 
and Autorna- 
tion, 17(3), 229-241. 
Do, M. B. and Kambhampati, S. (2001). Sapa: A 
domain-independent heuristic metric temporal plan- 
ner. In Proceedings of the European Conference on 
Planning, Toledo, Spain. Springer-Verlag. 
Domingos, P. and Pazzani, M. (1997). On the optimal- 
ity of the simple Bayesian. classifier under zero-one 
loss. Machine harning, 29, 103-30. 
Doran, C., Egedi, D., Hockey, B. A., Srinivas, B., and 
Zaidel, M. (1994). XTAG system-a wide coverage 
grammar of English. In Nagao, M. (Ed.), Proceedings 
of the 15th COLING, Kyoto, Japan. 
Doran, J. and Michie, D. (1966). Experiments with 
the graph traverser program. Proceedings of the Royal 
Society of London, 294, Series A, 235-259. 
Dorf, R. C. and Bishop, R. H. (1999). Modern Control 
Systems. Addison-Wesley, Reading, Massachusetts. 
Doucet, A. (1997). Monte Carlo methods for Bayesian 
estimation of hidden Markov models: Application to 
rudiation signals. Ph.D. thesis, UniversitC de Paris- 
Sud, Orsay, France. 
Dowling, W. F. and Gallier, J. H. (1984). Linear-time 
algorithms for testing the satisfiability of propositional 
Horn formulas. Journal of Logic Programming, 1, 
267-284. 
Dowty, D., Wall, R., and Peters, S. (1991). Zntroduc- 
tion to Montague Semantics. D. Reidel, Dordrecht, 
Netherlands.

## [trang 1030]

Bibliography 
Doyle, J. (1979). A truth maintenance system. Artiji- 
cia1 Intelligence, 12(3), 231-272. 
Doyle, J. (1983). What is rational psychology? To- 
ward a modem mental philosophy. A1 Magazine, 4(3), 
50-53. 
Doyle, J. and Patil, R. (1991). Two theses of knowl- 
edge representation: Language restrictions, taxonomic 
classification, and the utility of representation ser- 
vices. Artijicial Intelligence, 48(3), 261-297. 
Drabble, B. (1990). Mission scheduling for space- 
craft: Diaries of T-SCHED. In Expert Planning Sys- 
tems, pp. 76-81, Brighton, UK. Institute of Electrical 
Engineers. 
Draper, D., Hanks, S., and Weld, D. S. (1994). Prob- 
abilistic planning with information gathering and con- 
tingent execution. In Proceedings of the Second In- 
ternational Conference on A1 Planning Systems, pp. 
31-36, Chicago. Morgan Kaufmann. 
Dreyfus, H. L. (1972). What Computers Can't Do: A 
Critique of Artijicial Reason. Harper and Row, New 
York. 
Dreyfus, H. L. (1992). What Computers Still Can't 
Do: A Critique of ArtiJicial Reason. MIT Press, Cam- 
bridge, Massachusetts. 
Dreyfus, H. L. and Dreyfus, S. E. (1986). Mind over 
Machine: The Power of Human Intuition and Exper- 
tise in the Era of the Computer. Blackwell, Oxford, 
UK. 
Dreyfus, S. E. (1969). An appraisal of some shortest- 
paths algorithms. Operatiorzs Research, 17, 395-412. 
Du, D., Gu, J., and Pardalos, P. M. (Eds.). (1999). Op- 
timization methods for logical inference. American 
Mathematical Society, Providence, Rhode Island. 
Dubois, D. and Prade, H. (1994). A survey of be- 
lief revision and updating rules in various uncertainty 
models. International Journal of Intelligent Systems, 
9(1), 61-100. 
Duda, R. O., Gaschnig, J., and Hart, P. E. (1979). 
Model design in the Prospector consultant system for 
mineral exploration. In Michie, D. (Ed.), Expert Sys- 
tems in the Microelectronic Age, pp. 153-167. Edin- 
burgh University Press, Edinburgh, Scotland. 
Duda, R. 0. and Hart, P. E. (1973). Pattern classzjica- 
tion and scene analysis. Wiley, New York. 
Duda, R. O., Hart, P. E., and Stork, D. G. (2001). Pat- 
tern Classification. Wiley, New York. 
Dudek, G. and Jenkin, M. (2000). Computational 
Principles of Mobile Robotics. Cambridge University 
Press, Cambridge CB2 2RU, UK. 
Durfee, E. H. and Lesser, V. R. (1989). Negotiating 
task decomposition and allocation using partial global 
planning. In Huhns, M. and Gasser, L. (Eds.), Dis- 
tributed .AI, Vol. 2. Morgan Kaufmann, San Mateo, 
California. 
Dyer, M. (1983). In-Depth Understanding. MIT Press, 
Cambridge, Massachusetts. 
Dzerosl~, S., Muggleton, S. H., and Russell, S. J. 
(1992). PAC-learnability of determinate logic pro- 
grams. In Proceedings of the Fifth Annual ACM Work- 
shop on Comp~ttational Learning Theory (COLT-92), 
pp. 128-135, Pittsburgh, Pennsylvania. ACM Press. 
Earley, J. (1970). An efficient context-free parsing al- 
gorithm. Comnzunications of the Association for Com- 
puting 
d4achinevy, 13(2), 94-102. 
Ebeling, C. (1987). All the Right Moves. MIT Press, 
Cambridge, Massachusetts. 
Eco, U. (1979). Theory of Semiotics. Indiana Univer- 
sity Press, Bloomington, Indiana. 
Edmon~ds, J. (1965). Paths, trees, and flowers. Cana- 
dian Jocirnal of Mathematics, 17,449-467. 
Edwards, P. (Ed.). (1967). The Encyclopedia of Phi- 
losophy. Macmillan, London. 
Eiter, T., Leone, N., Mateis, C., Pfeifer, G., and Scar- 
cello, F. (1998). The KR system dlv: Progress report, 
comparisons and benchmarks. In Cohn, A., Schubert, 
L., and Shapiro, S. (Eds.), Proceedings of the Sixth 
International Conference on Principles of Knowledge 
Represe~ritation and Reasoning, pp. 406417, Trento, 
Italy. 
Elhadad, M. (1993). FUF: The universal unifier- 
user manual. Technical report, Ben Gurion University 
of the Negev, Be'er Sheva, Israel. 
Elkan, C. (1993). The paradoxical success of fuzzy 
logic. In Proceedings of the Eleventh National Con- 
ference on ArtijTcial Intelligence (AAAI-93), pp. 698- 
703, Washington, DC. AAAI Press. 
Elkan, C. (1997). Boosting and naive Bayesian learn- 
ing. Tech. rep., Department of Computer Science and 
Engineering, University of California, San Diego. 
Elman, J., Bates, E., Johnson, M., Karrniloff-Smith, 
A., Parisi, D., and Plunkett, K. (1997). Rethinking In- 
nateness. MIT Press, Cambridge, Massachusetts. 
Empson, W. (1953). Seven Types of Ambiguity. New 
Directions, New York. 
Enderton, H. B. (1972). A Mathematical Introduction 
to Logic. Academic Press, New York. 
Erdmann, M. A. and Mason, M. (1988). An explo- 
ration of sensorless manipulation. IEEE Journal of 
Robotics and Automation, 4(4), 369-379.

## [trang 1031]

Bibliography 
Erman, L. D., Hayes-Roth, F., Lesser, V. R., 
and Reddy, R. (1980). The HEARSAY-11 speech- 
understanding system: Integrating knowledge to re- 
solve uncertainty. Computing Surveys, 12(2), 213- 
253. 
Ernst, H. A. (1961). MH-I, a Computer-Operated 
Mechanical Hand. Ph.D. thesis, Massachusetts Insti- 
tute of Technology, Cambridge, Massachusetts. 
Ernst, M., Millstein, T., and Weld, D. S. (1997). Auto- 
matic SAT-compilation of planning problems. In Pro- 
ceedings of the Fifteenth International Joint Confer- 
ence on ArtiJicial Intelligence (IJCAI-971, pp. 1169- 
1176, Nagoya, Japan. Morgan Kaufmann. 
Erol, K., Hendler, J., and Nau, D. S. (1994). HTN 
planning: Complexity and expressivity. In Proceed- 
ings of the Twelfrh National Conference on ArtiJicial 
Intelligence (AAAI-94), pp. 1123-1 128, Seattle. AAAI 
Press. 
Erol, K., Hendler, J., and Nau, D. S. (1996). Complex- 
ity results for HTN planning. Annals of Mathematics 
and ArtiJicial Intelligence, 18(1), 69-93. 
Etzioni, 0. (1989). Tractable decision-analytic con- 
trol. In Proc. of 1st International Conference on 
Knowledge Representation and Reasoning, pp. 114- 
125, Toronto. 
Etzioni, O., Hanks, S., Weld, D. S., Draper, D., Lesh, 
N., and Williamson, M. (1992). An approach to 
planning with incomplete information. In Proceed- 
ings of the 3rd Inter~zatio~zal Conference on Principles 
of Knowledge Representation and Reasoning, Cam- 
bridge, Massachusetts. 
Etzioni, 0. and Weld, D. S. (1994). A softbot-based 
interface to the Internet. Communications of tlze Asso- 
ciation for Computing Machinery, 37(7), 72-76. 
Evans, T. G. (1968). A program for the solution of a 
class of geometric-analogy intelligence-test questions. 
In Minsky, M. L. (Ed.), Semantic Information Pro- 
cessing, pp. 271-353. MIT Press, Cambridge, Mas- 
sachusetts. 
Fagin, R., Halpern, J. Y., Moses, Y., and Vardi, M. Y. 
(1995). Reasoning about Knowledge. MIT Press, 
Cambridge, Massachusetts. 
Fahlman, S. E. (1974). A planning system for robot 
construction tasks. Artijicial Intelligence, 5(1), 1-49. 
Fahlman, S. E. (1979). NETL: A System for Repre- 
senting and Using Real- World Knowledge. MIT Press, 
Cambridge, Massachusetts. 
Faugeras, 0. (1992). What can be seen in three di- 
mensions with an uncalibrated stereo rig?. In Sandini, 
G. (Ed.), Proceedings of the European Conference on 
Computer Vision, Vol. 588 of Lecture Notes in Com- 
puter Science, pp. 563-578. 
 Springer-Verlag. 
Faugeras, 0. (1993). Three-Dimensional Computer 
Wsion: A Geometric Viewpoint. MIT Press, Cam- 
bridge, Massachusetts. 
Faugeras, O., Luong, Q.-T., and Papadopoulo, T. 
(2001). The Geometry of Multiple Images. MIT Press, 
Cambridge, Massachusetts. 
Fearing, R. S. and Hollerbach, J. M. (1985). Basic 
solid mechanics for tactile sensing. International Jour- 
nal of Robotics Research, 4(3), 40-54. 
Featherstone, R. (1987). Robot Dynamics Algo- 
rithms. Kluwer Academic Publishers, Boston, MA. 
Feigenbaum, E. A. (1961). The simulation of verbal 
learning behavior. Proceedings of the Western Joint 
Compute;Conference, 19, 121-131. 
Feigenbaum, E. A., Buchanan, B. G., and Lederberg, 
J. (1971). On generality and problem solving: A 
case study using the DENDRAL program. In Meltzer, 
B. and Michie, D. (Eds.), Machine Intelligence 6, 
pp. 165-190. Edinburgh University Press, Edinburgh, 
Scotland. 
Feigenbaum, E. A. and Feldman, J. (Eds.). (1963). 
Computers and Thought. McGraw-Hill, New York. 
Feldman, J. and Sproull, R. F. (1977). Decision the- 
ory and artificial intelligence 11: The hungry monkey. 
Technical report, Computer Science Department, Uni- 
versity of Rochester. 
Feldman, J. and Yakimovsky, Y. (1974). Decision 
theory and artificial intelligence I: Semantics-based re- 
gion analyzer. Artijicial Intelligence, 5(4), 349-371. 
Fellbaum, C. (2001). Wordnet: An Electronic Lexical 
Database. MIT Press, Cambridge, Massachusetts. 
Feller, W. (1971). An Introductioon to Probability 
Theory and its Applications, Vol. 2. John Wiley. 
Ferraris, P. and Giunchiglia, E. (2000). Planning as 
satisability in nondeterministic domains. In Proceed- 
ings of Seventeenth National Conference on Artijicial 
Intelligence, pp. 748-753. AAAI Press. 
Fikes, R. E., Hart, P. E., and Nilsson, N. J. (1972). 
Learning and executing generalized robot plans. Arti- 
jicial Intelligence, 3(4), 251-288. 
Fikes, R. E. and Nilsson, N. J. (1971). STRIPS: A 
new approach to the application of theorem proving to 
problem solving. ArtiJicial Intelligence, 2(3-4), 189- 
208. 
Fikes, R. E. and Nilsson, N. J. (1993). STRIPS, a ret- 
rospective. Artificial Intelligence, 59(1-2), 227-232. 
Findlay, J. N. (1941). Time: A treatment of some 
puzzles. Australasian Journal of Psychology and Phi- 
losophy, 19(3), 216-235.

## [trang 1032]

Bibliography 
Finney, D. J. (1947). Probit analysis: A statistical 
treatment of the sigmoid response curve. Cambridge 
University Press, Cambridge, UK. 
Firby, J. (1994). Task networks for controlling contin- 
uous processes. In Hammond, K. (Ed.), Proceedings of 
the Second International Conference on AI Planning 
Systems, pp. 49-54, Menlo Park, CA. AAAI Press. 
Firby, R. J. (1996). Modularity issues in reactive 
planning. In Proceedings of the 3rd International 
Conference on Art$cial Intelligence Planning Systems 
(AIPS-96), pp. 78-85, Edinburgh, Scotland. AAAI 
Press. 
Fischer, M. J. and Ladner, R. E. (1977). Proposi- 
tional modal logic of programs. In Proceedings of the 
9th ACM Symposium on the Theory of Computing, pp. 
286-294, New York. ACM Press. 
Fisher, R. A. (1922). On the mathematical founda- 
tions of theoretical statistics. Philosophical Transac- 
tions of the Royal Society of London, Series A 222, 
309-368. 
Fix, E. and Hodges, J. L. (1951). Discriminatory 
analysis-nonparametric discrimination: Consistency 
properties. Tech. rep. 21-49-004, USAF School of 
Aviation Medicine, Randolph Field, Texas. 
Fogel, D. B. (2000). Evolutionary Computation: To- 
warda New Philosophy ofMachine Intelligence. IEEE 
Press, Piscataway, New Jersey. 
Fogel, L. J., Owens, A. J., and Walsh, M. J. (1966). Ar- 
tificial Intelligence through Simulated Evolution. Wi- 
ley, New York. 
Forbes, J. (2002). Learning Optimal Control for Au- 
tonomous Vehicles. Ph.D. thesis, University of Cali- 
fornia, Berkeley. 
Forbus, K. D. (1985). The role of qualitative dynam- 
ics in naive physics. In Hobbs, J. R. and Moore, R. C. 
(Eds.), Formal Theories of the Commonsense World, 
chap. 5, pp. 185-226. Ablex, Nonvood, New Jersey. 
Forbus, K. D. and de Kleer, J. (1993). Building Prob- 
lem Solvers. MIT Press, Cambridge, Massachusetts. 
Ford, K. M. and Hayes, P. J. (1995). Turing Test con- 
sidered harmful. In Proceedings of the Fourteenth In- 
ternational Joint Conference on Artificial Intelligence 
(IJCAI-95), pp. 972-977, Montreal. Morgan Kauf- 
mann. 
Forestier, J.-P. and Varaiya, P. (1978). Multilayer con- 
trol of large Markov chains. IEEE Transactions on Au- 
tomaiic Control. 23(2), 298-304. 
Forgy, C. (198 1). OPS5 user's manual. Technical 
report CMU-CS-8 1 - 135, Computer Science Depart- 
ment, 
Carnegie-Mellon University, Pittsburgh. 
Forgy, C. (1982). A fast algorithm for the many pat- 
ternslrnany objects inatch problem. ArtiJicial Intelli- 
gence, 19(1), 17-37. 
Forsyth, 
ID. and Zisserman, A. (1991). Reflections on 
shading. IEEE Transactions on Pattern Analysis and 
Machine Intelligence (PMI), 13(7), 671-679. 
Fortescue, M. D. (1984). West Greenlandic. Croom 
Helm, London. 
Foster, D. W. (1989). Elegy by W W: A Study in Attri- 
bution. Associated University Presses, Cranbury, New 
Jersey. 
Fourier, J. (1827). Analyse des travaux de 1'AcadCmie 
Royale des Sciences, pendant l'annte 1824; partie 
mathkmatique. Histoire de I'AcadLmie Royale des Sci- 
ences de France, 7, xlvii-lv. 
Fox, D., Burgard, W., Dellaert, E, and Thmn, S. 
(1999). Monte carlo localization: Efficient position 
estimation for mobile robots. In Proceedings of the 
National Conference on Artijcial Intelligence (AAAI), 
Orlando, FL. AAAI. 
Fox, M. S. (1990). Constraint-guided scheduling: A 
short history of research at CMU. Computers in In- 
dustry, 14(1-3), 79-88. 
Fox, M. S., Allen, B., and Strohm, G. (1982). Job shop 
scheduling: An investigation in constraint-directed 
reasoning. In Proceedings of the National Confer- 
ence on ArtGcial Intelligence (AAAI-82). pp. 155- 
1.58, Pittsburgh, Pennsylvania. Morgan Kaufmann. 
Fox, M. S. and Long, D. (1998). The automatic infer- 
ence of state invariants in TIM. Journal of Artificial 
Intelligence Research, 9,367421. 
Frakes, 'Vi. and Baeza-Yates, R. (Eds.). (1992). In- 
formation Retrieval: Data Structures and Algorithms. 
Prentice-Hall, Upper Saddle River, New Jersey. 
Francis, S). and Kucera, H. (1967). Computing Anal- 
ysis of Present-day American English. Brown Univer- 
sity Press, Providence, Rhode Island. 
Franco, J. and Paull, M. (1983). Probabilistic analysis 
of the Davis Putnam procedure for solving the satis- 
fiability problem. Discrete Applied Mathematics, 5, 
77-87. 
Frank, R. H. and Cook, P. J. (1996). The Winner-Take- 
All Society. Penguin, New York. 
Frege, G. (1879). Begriffsschrift, eine der arith- 
metischen nachgebildete Fonnelsprache des reinen 
Denkens. Halle, Berlin. English translation appears 
in van Heijenoort (1967 ). 
Freuder, E. C. (1978). Synthesizing constraint expres- 
sions. Communications of the Association for Comput- 
ing Machinery, 21(1 
I), 958-966.

## [trang 1033]

Bibliography 
Freuder, E. C. (1982). A sufficient condition for 
backtrack-free search. Journal of the Association for 
Computing Machinery, 29(1), 24-32. 
Freuder, E. C. (1985). A sufficient condition for 
backtrack-bounded search. Journal of the Association 
for Computing Machinery, 32(4), 755-761. 
Freuder, E. C. and Mackworth, A. K. (Eds.). (1994). 
Constraint-based reasoning. MIT Press, Cambridge, 
Massachusetts. 
Freund, Y, and Schapire, R. E. (1996). Experiments 
with a new boosting algorithm. In Proceedings of 
the Thirteenth International Conference on Machine 
Learning, Bari, Italy. Morgan Kaufmann. 
Friedberg, R. M. (1958). A learning machine: Part I. 
IBM Journal, 2,2-13. 
Friedberg, R. M., Dunham, B., and North, T. (1959). 
A learning machine: Part 11. IBM Journal of Research 
and Development, 3(3), 282-287. 
Friedman, G. J. (1959). Digital simulation of an evo- 
lutionary process. General Systems Yearbook, 4, 171- 
184. 
Friedman, J., Hastie, T., and Tibshirani, R. (2000). 
Additive logistic regression: A statistical view of 
boosting. Annals of Statistics, 28(2), 337-374. 
Friedman, N. (1998). The Bayesian structural EM 
algorithm. In Uncertainty in ArfiJicial Intelligence: 
Proceedings of the Fourteenth Conference, Madison, 
Wisconsin. Morgan Kaufmann. 
Friedman, N. and Goldszmidt, M. (1996). Learning 
Bayesian networks with local structure. In Uncertainty 
in ArtiJicial Intelligence: Proceedings of the Twelfth 
Conference, pp. 252-262, Portland, Oregon. Morgan 
Kaufmann. 
Fry, D. B. (1959). Theoretical aspects of mechanical 
speech recognition. Journal of the British Institution 
of Radio Engineers, 19(4), 21 1-218. 
Fuchs, J. J., Gasquet, A., Olalainty, B., and Currie, 
K. W. (1990). PlanERS-1: An expert planning system 
for generating spacecraft mission plans. In First Inter- 
national Conference on Expert Planning Systems, pp. 
70-75, Brighton, UK. Institute of Electrical Engineers. 
Fudenberg, D. and Tirole, J. (1991). Game theory. 
MIT Press, Cambridge, Massachusetts. 
Fukunaga, A. S., Rabideau, G., Chien, S., and Yan, 
D. (1997). ASPEN: A framework for automated plan- 
ning and scheduling of spacecraft control and opera- 
tions. In Proceedings of the International Symposium 
on AI, Robotics and Automation in Space, pp. 181- 
187, Tokyo. 
Fung, R. and Chang, K. C. (1989). Weighting 
and integrating evidence for stochastic simulation in 
Bayesian networks. In Proceedings of the Fzfth Con- 
ference on Uncertainty in ArtiJicial Intelligence (UAI- 
89), pp. 209-220, Windsor, Ontario. Morgan Kauf- 
mann. 
Gaifman, H. (1964). Concerning measures in first or- 
der calculi. Israel Journal of Mathematics, 2, 1-18. 
Gallaire, H. and Minker, J. (Eds.). (1978). Logic and 
Databases. Plenum, New York. 
Gallier, J. H. (1986). Logic for Computer Science: 
Foundations of Automatic Theorem Proving. Harper 
and Row, New York. 
Gallo, G. and Pallottino, S. (1988). Shortest path al- 
gorithms. Annals of Operations Research, 13,3-79. 
Gamba, 
A,, Gamberini, L., Palmieri, G., and Sanna, 
R. (1961). Further experiments with PAPA. Nuovo 
Cimento Supplemento, 20(2), 221-23 1. 
Garding, J. (1992). Shape from texture for smooth 
curved surfaces in perspective projection. Journal of 
Mathematical Imaging and Msion, 2(4). 327-350. 
Gardner, M. (1968). Logic Machines, Diagrams and 
Boolean Algebra. Dover, New York. 
Garey, M. R. and Johnson, D. S. (1979). Computers 
and Intractability. W. H. Freeman, New York. 
Gaschnig, J. (1977). A general backtrack algorithm 
that eliminates most redundant tests. In Proceedings 
of the Fifth International Joint Conference on 
Artz3- 
cia1 Intelligence (IJCAI-77), p. 457, Cambridge, Mas- 
sachusetts. IJCAII. 
Gaschnig, J. (1979). Performance measurement and 
analysis of certain search algorithms. Technical 
report CMU-CS-79-124, Computer Science Depart- 
ment, Carnegie-Mellon University. 
Gasser, R. (1995). Ejjiciently harnessing computa- 
tional resources for exhaustive search. Ph.D. thesis, 
ETH Ziirich, Switzerland. 
Gasser, R. (1998). Solving nine men's morris. In 
Nowakowski, R. (Ed.), Games of No Chance. Cam- 
bridge University Press, Cambridge, UK. 
Gat, E. (1998). Three-layered architectures. In Ko- 
rtenkamp, D., Bonasso, R. P., and Murphy, R. (Eds.), 
AI-based Mobile Robots: Case Studies of Successful 
Robot Systems, pp. 195-210. MIT Press. 
Gauss, K. E (1809). Theoria Motus Corporum 
Coelestium in Secfionibus Conicis Solem Ambientium. 
Sumtibus F. Perthes et I. H. Besser, Hamburg. 
Gauss, K. F. (1829). Beitrage zur theorie der 
algebraischen gleichungen. Collected in Werke, 
Vol. 3, pages 71-102. K. Gesellschaft Wissenschaft, 
Gottingen, Germany, 1876.

## [trang 1034]

Bibliography 
Gawande, A. (2002). Complications: A Surgeon's 
Notes on an Imperfect Science. Metropolitan Books, 
New York. 
Ge, N., Hale, J., and Charniak, E. (1998). A statistical 
approach to anaphora resolution. In Proceedings of the 
Sixth Workshop on Very Large Corpora, pp. 161-171, 
Montreal. COLING-ACL. 
Geiger, D., Verma, T., and Pearl, J. (1990). Identi- 
fying independence in Bayesian networks. Networks, 
20(5), 507-534. 
Gelb, A. (1974). Applied Optimal Estimation. 
MIT Press, Cambridge, Massachusetts. 
Gelernter, H. (1959). Realization of a geometry- 
theorem proving machine. In Proceedings of an Inter- 
national Conference on Information Processing, pp. 
273-282, Paris. UNESCO House. 
Gelfond, M. and Lifschitz, V. (1988). Compiling cir- 
cumscriptive theories into logic programs. In Rein- 
frank, M., de Kleer, J., Ginsberg, M. L., and Sande- 
wall, E. (Eds.), Non-Monotonic Reasoning: 2nd Inter- 
national Workshop Proceedings, pp. 74-99, Grassau, 
Germany. Springer-Verlag. 
Gelman, 
A,, Carlin, J. B., Stern, H. S., and Rubin, D. 
(1995). Bayesian Data Analysis. Chapman & Hall, 
London. 
Gernan, S. and Geman, D. (1984). Stochastic relax- 
ation, Gibbs distributions, and Bayesian restoration of 
images.. IEEE Transactions on Pattern Analysis and 
Machine Intelligence (PAMI), 6(6), 721-741. 
Genesereth, M. R. (1984). The use of design descrip- 
tions in automated diagnosis. ArtiJicial 
~ntelli~en;, 
24(1-3), 41 1436. 
Genesereth, M. R. and Nilsson, N. J. (1987). Logical 
Foundations of ArtiJicial Intelligence. Morgan Kauf- 
mann, San Mateo, California. 
Genesereth, M. R. and Nourbakhsh, I. (1993). Time- 
saving tips for problem solving with incomplete infor- 
mation. In Proceedings of the Eleventh National Con- 
ference on Artificial Intelligence (AAAZ-93), pp. 724- 
730, Washington, DC. AAAI Press. 
Genesereth, M. R. and Smith, D. E. (1981). Meta- 
level architecture. Memo HPP-81-6, Computer Sci- 
ence Department, Stanford University, Stanford, Cali- 
fornia. 
Gentner, D. (1983). Structure mapping: A theoretical 
framework for analogy. Cognitive Science, 7, 155- 
170. 
Gentzen, G. (1934). Untersuchungen iiber das logis- 
che Schliessen. Mathematische Zeitschrijt, 39, 176- 
210,405-431. 
Georgeff, M. P. and Lansky, A. L. (1987). Reactive 
reasoning and planning. In Proceedings of the Sixth 
National Conference on ArtiJicial Intelligence (AAAI- 
87), pp. 677-682, Seattle. Morgan Kaufmann. 
Gerevini, A. and Schubert, L. K. (1996). Accelerating 
partial-order planners: Some techniques for effective 
search control and pruning. Journal of ArtiJicial Intel- 
ligence Research, 5,95-137. 
Gerevini, A. and Serina, I. (2002). LPG: A planner 
based on planning graphs with action costs. In Pro- 
ceedings of the Sixth International Conference on 
A1 
Planning and Scheduling, pp. 281-290, Menlo Park, 
California. AAAI Press. 
Germann, U., Jahr, M., Knight, K., Marcu, D., and 
Yarnada, K. (2001). Fast decoding and optimal de- 
coding for machine translation. In Proceedings of the 
Conference of 
 the Association for Computational Lin- 
guistics (ACL), pp. 228-235, Toulouse, France. 
Gershwin, G. (1937). Let's call the whole thing off. 
song. 
Ghahramani, Z. and Jordan, M. I. (1997). Factorial 
hidden Markov models. Machine Learning, 29, 245- 
274. 
Ghallab, M., Howe, 
A,, Knoblock, C. A., and McDer- 
mott, D. (1998). PDDL-the planning domain defi- 
nition language. Tech. rep. DCS TR-1165. Yale Cen- 
ter for Computational Vision and Control, New Haven, 
Connecticut. 
Ghallab, M. and Laruelle, H. (1994). Representation 
and control in IxTeT, a temporal planner. In Proceed- 
ings of the 2nd International Conference on Artificial 
Intelligence Planning Systems (AIPS-941, pp. 61-67, 
Chicago. AAAI Press. 
Giacomo, G. D., LespCrance, Y., and Levesque, H. J. 
(2000). ConGolog, a concurrent programming lan- 
guage based on the situation calculus. ArtiJicial In- 
telligence, 121, 109-169. 
Gibson, J. J. (1950). The Perception of the Visual 
World. Houghton Mifflin, Boston. 
Gibson, J. J. (1979). The Ecological Approach to Vi- 
sual Perception. Houghton Mifflin, Boston. 
Gibson, I. J., Olum, P., and Rosenblatt, F. (1955). Par- 
allax and perspective during aircraft landings. Ameri- 
can Journal of Psychology, 68,372-385. 
Gilks, W. R., Richardson, S., and Spiegelhalter, D. J. 
(Eds.). (1996). Markov chain Monte Carlo inpractice. 
Chapman and Hall, London. 
Gilh, W. R., Thomas, A., and Spiegelhalter, D. J. 
(1994). A language and program for complex 
Bayesian modelling. The Statistician, 43, 169-178.

## [trang 1035]

Bibliography 
Gilmore, P. C. (1960). A proof method for quantifi- 
cation theory: Its justification and realization. IBM 
Journal of Research and Development, 4,28-35. 
Ginsberg, M. L. (1 989). Universal planning: An (al- 
most) universally bad idea. AI Magazine, 10(4), 40- 
44. 
Ginsberg, M. L. (1993). Essentials of Art$cial Intel- 
ligence. Morgan Kaufmann, San Mateo, California. 
Ginsberg, M. L. (1999). GIB: Steps toward an expert- 
level bridge-playing program. In Proceedings of the 
Sixteenth International Joint Conference on Art$- 
cia1 Intelligence (IJCAI-99), pp. 584-589, Stockholm. 
Morgan Kaufmann. 
Ginsberg, M. L., Frank, M., Halpin, M. P., and Tor- 
rance, M. C. (1990). Search lessons learned from 
crossword puzzles. In Proceedings of the Eighth Na- 
tional Conference on Artijicial Intelligence (AAAI-90), 
Vol. 1, pp. 210-215, Boston. MIT Press. 
Gittins, J. C. (1989). Multi-Armed Bandit Allocation 
Indices. Wiley, New York. 
Glanc, A. (1978). On the etymology of the word 
"robot". SIGART Newsletter, 67, 12. 
Glover, F. (1989). Tabu search: I. ORSA Journal on 
Computing, 1(3), 190-206. 
Glover, F. and Laguna, M. (Eds.). (1997). Tabu 
search. Kluwer, Dordrecht, Netherlands. 
Godel, K. (1930). Uber die Vollstandigkeit des 
Logikkalkiils. Ph.D. thesis, University of Vienna. 
Godel, K. (1931). ~ber formal unentscheidbare Satze 
der Principia mathernatica und verwandter Systeme I. 
Monatshefte fur Mathematik und Physik, 38,173-198. 
Goebel, J., Volk, K., Walker, H., and Gerbault, F. 
(1989). Automatic classification of spectra from the 
infrared astronomical satellite (IRAS). Astronomy and 
Astrophysics, 222, L5-L8. 
Gold, B. and Morgan, N. (2000). Speech and Audio 
Signal Processing. Wiley, New York. 
Gold, E. M. (1967). Language identification in the 
limit. Information and Control, 10,447474. 
Golden, K. (1998). Leap before you look: Informa- 
tion gathering in the PUCCINI planner. In Proceed- 
ings of the 4th International Conference on Art$cial 
Intelligence Planning Systeirzs (AIPS-98), pp. 70-77, 
Pittsburgh, Pennsylvania. AAAI Press. 
Goldman, N. (1975). Conceptual generation. In 
Schank, R. (Ed.), Conceptual Information Processing, 
chap. 6. North-Holland, Amsterdam. 
Goldman, R. and Boddy, M. (1996). Expressive plan- 
ning and explicit knowledge. In Proceedings of the 
3rd International Conference on Art$cial Intelligence 
Planning Systems (AIPS-96), pp. 11C117, Edinburgh, 
Scotland. AAAI Press. 
Gomes, C., Selman, B., and Kautz, H. (1998). Boost- 
ing combinatorial search through randomization. In 
Proceedings of the Fzfteenth National Conference on 
ArtiJicial Intelligence (AAAI-98), pp. 431437, Madi- 
son, Wisconsin. AAAI Press. 
Good, I. J. (1950). Contribution to the discussion of 
Eliot Slater's "Statistics for the chess computer and the 
factor of mobility". In Symposium on Information The- 
ory, p. 199, London. Ministry of Supply. 
Good, I. J. (1961). A causal calculus. British Journal 
of the Philosophy of Science, I I, 305-3 18. 
Good, I. J. (1965). Speculations concerning the first 
ultraintelligent machine. In Alt, F. L. and Rubinoff, 
M. (Eds.), Advances in Computers, Vol. 6, pp. 31-88. 
Academic Press, New York. 
Goodman, D. and Keene, R. (1997). Man versus Ma- 
chine: Kasparov versus Deep Blue. H3 Publications, 
Cambridge, Massachusetts. 
Goodman, N. (1954). Fact, Fiction and Forecast. Uni- 
versity of London Press, London. 
Goodman, N. (1977). The Structure of Appearance 
(3rd edition). D. Reidel, Dordrecht, Netherlands. 
Gordon, M. J., Milner, A. J., and Wadsworth, C. P. 
(1979). Edinburgh LCF. Springer-Verlag, Berlin. 
Gordon, N. J. (1994). Bayesian methods for tracking. 
Ph.D. thesis, Imperial College, University of London. 
Gordon, N. J., Salmond, D. J., and Smith, A. F. M. 
(1993). Novel approach to 
 nonlinearlnon-Gaussian 
Bayesian state estimation. IEE Proceedings F (Radar 
and Signal Processing), 140(2), 107-1 13. 
Gorry, G. A. (1968). Strategies for computer-aided di- 
agnosis. Mathematical Biosciences, 2(3-4), 293-3 18. 
Gorry, G. 
A,, Kassirer, J. P., Essig, A., and Schwartz, 
W. B. (1973). Decision analysis as the basis for 
computer-aided management of acute renal failure. 
American Journal of Medicine, 55,473-484. 
Gottlob, G., Leone, N., and Scarcello, F. (1999a). 
A comparison of structural CSP decomposition meth- 
ods. In Proceedings of the Sixteenth International 
Joint Conference on Art$cial Intelligence (IJCAI-99), 
pp. 394-399, Stockholm. Morgan Kaufmann. 
Gottlob, G., Leone, N., and Scarcello, F. (1999b). Hy- 
pertree decompositions and tractable queries. In Pro- 
ceedings of the 18th ACM International Symposium on 
Principles of Database Systems, pp. 21-32, Philadel- 
phia. Association for Computing Machinery.

## [trang 1036]

Bibliography 1007 
Graham, S. L., Harrison, M. 
A,, and Ruzzo, W. L. 
(1980). An improved context-free recognizer. ACM 
Transactions on Programming Languages and Sys- 
tems, 2(3), 415-462. 
Grassmann, H. (1 861). Lehrbuch der Arithmetik. Th. 
Chr. Fr. Enslin, Berlin. 
Grayson, C. J. (1960). Decisions under uncertainty: 
Drilling decisions by oil and gas operators. Tech. 
rep., Division of Research, Harvard Business School, 
Boston. 
Green, B., Wolf, A., Chomsky, C., and Laugherty, K. 
(1961). BASEBALL: An automatic question answerer. 
In Proceedings of the Western Joint Computer Confer- 
ence, pp. 219-224. 
Green, C. (1969a). Application of theorem proving 
to problem solving. In Proceedings of the First In- 
ternational Joint Conference on Artijicial Intelligence 
(IJCAI-69), pp. 219-239, Washington, DC. IJCAII. 
Green, C. (1969b). Theorem-proving by resolution as 
a basis for question-answering systems. In Meltzer, 
B., Michie, D., and Swann, M. (Eds.), Machine Intel- 
ligence 4, pp. 183-205. Edinburgh University Press, 
Edinburgh, Scotland. 
Green, C. and Raphael, B. (1968). The use of 
theorem-proving techniques in question-answering 
systems. In Proceedings of the 23rd ACM National 
Conference, Washington, DC. ACM Press. 
Greenblatt, R. D., Eastlake, D. E., and Crocker, S. D. 
(1967). The Greenblatt chess program. In Proceedings 
of the Fall Joint Computer Conference, pp. 801-810. 
American Federation of Information Processing Soci- 
eties (AFIPS). 
Greiner, R. (1989). Towards a formal analysis of 
EBL. In Proceedings of the Sixth International Ma- 
chine Learning Workshop, pp. 450-453, Ithaca, NY. 
Morgan Kaufmann. 
Grice, H. P. (1957). Meaning. Philosophical Review, 
66,377-388. 
Grosz, B. J., Joshi, A. K., and Weinstein, S. (1995). 
Centering: A framework for modeling the local coher- 
ence of discourse. Computational Linguistics, 21(2), 
203-225. 
Grosz, B. 3. and Sidner, C. L. (1986). Attention, in- 
tentions, and the structure of discourse. Computational 
Linguistics, 12(3), 175-204. 
Grosz, b. J., Sparck Jones, K., and Webber, B. L. 
(Eds.). (1986). Readings in Natural Language Pro- 
cessing. Morgan Kaufmann, San Mateo, California. 
Grove, W. and Meehl, P. (1996). Comparative ef- 
ficiency of informal (subjective, impressionistic) and 
formal (mechanical, algorithmic) prediction proce- 
dures: The clinical statistical controversy. Psychology, 
Public Policy, and Law, 2,293-323. 
Gu, J. (1989). Parallel Algorithms and Architectures 
for Very Fast AI Search. Ph.D. thesis, University of 
Utah. 
Guard, J., Oglesby, F., Bennett, J., and Settle, L. 
(1969). Semi-automated mathematics. Journal of the 
Association for Computing Machinery, 16,49-62. 
Guibas, L. J., Knuth, D. E., and Sharir, M. (1992). 
Randomized i~ncremental construction of Delaunay 
and Voronoi diagrams. Algorithmica, 7,38 1-413. See 
also 17th Int. Coll. on Automata, Languages and Pro- 
gramming, 1990, pp. 414-43 1. 
Haas, A. (1986). A syntactic theory of belief and ac- 
tion. ArtGcial Intelligence, 28(3), 245-292. 
Hackinlg, I. (1975). The Emergence of Probability. 
Cambridge University Press, Cambridge, UK. 
Wald, A,. (1990). A Histo~y of Probability and Statis- 
tics and Their ,4pplications before 1750. Wiley, New 
York. 
Halpern, J. Y. (1990). An analysis of first-order logics 
of probability. ilrtificial Intelligence, 46(3), 3 11-350. 
Hamming, R. W. (1991). The Art of Probability for 
Scientists and Engineers. Addison-Wesley, Reading, 
Massachusetts. 
Hammand, K. (1989). Case-Based Planning: View- 
ing Planning as a Memory Task. Academic Press, New 
'fork. 
Hamsclmer, W., Console, L., and Kleer, J. D. (1992). 
Readings in Model-based Diagnosis. Morgan Kauf- 
mann, San Mateo, California. 
Handschin, J. E. and Mayne, D. Q. (1969). Monte 
Carlo techniques to estimate the conditional expecta- 
tion in multi-stage nonlinear filtering. International 
Journal ofconrrol, 9(5), 547-559. 
Hansen, IE. (1998). Solving POMDPs by searching in 
policy space. In Uncertainty in Artz9cial Intelligence: 
Proceedings of the Fourteenth Conference, pp. 21 1- 
219, Madison, Wisconsin. Morgan Kaufmann. 
Hansen, E. and Zilberstein, S. (2001). LAO*: a 
heuristic search algorithm that finds solutions with 
loops. 
Artz$cial Intelligence, 129(1-2), 35-62. 
Hansen, P. and Jaumard, B. (1990). Algorithms for the 
maximum satisfiability problem. Computing, 44(4), 
279-303. 
Hanski, I. and Cambefort, Y. (Eds.). (1991). Dung 
Beetle Ecology. Princeton University Press, Princeton, 
New Jersey.

## [trang 1037]

Bibliography 
Hansson, 0. and Mayer, A. (1989). Heuristic search 
as evidential reasoning. In Proceedings of the Fifth 
Workshop on Uncertainty in Artijicial Intelligence, 
Windsor, Ontario. Morgan Kaufmann. 
Hansson, O., Mayer, A., and Yung, M. (1992). Criti- 
cizing solutions to relaxed models yields powerful ad- 
missible heuristics. Information Sciences, 63(3), 207- 
227. 
Haralick, R. M. and Elliot, G. L. (1980). Increasing 
tree search efficiency for constraint satisfaction prob- 
lems. ArtiJicial Intelligence, 14(3), 263-313. 
Hardin, G. (1 968). The tragedy of the commons. Sci- 
ence, 162, 1243-1248. 
Harel, D. (1984). Dynamic logic. In Gabbay, D. 
and Guenthner, F. (Eds.), Handbook of Philosophi- 
cal Logic, Vol. 2, pp. 497-604. D. Reidel, Dordrecht, 
Netherlands. 
Harman, G. H. (1983). Change in View: Principles 
of Reasoning. MIT Press, Cambridge, Massachusetts. 
Harsanyi, J. (1967). Games with incomplete infor- 
mation played by Bayesian players. Management Sci- 
ence, 14, 159-182. 
Hart, P. E., Nilsson, N. J., and Raphael, B. (1968). A 
formal basis for the heuristic determination of mini- 
mum cost paths. IEEE Transactions on Systems Sci- 
ence and Cybernetics, SSC-4(2), 100-107. 
Hart, P. E., Nilsson, N. J., and Raphael, B. (1972). 
Correction to "A formal basis for the heuristic deter- 
mination of minimum cost paths". SIGART Newslet- 
ter, 37, 28-29. 
Hart, T. P. and Edwards, D. J. (1961). The tree 
prune (TP) algorithm. Artificial intelligence project 
memo 30, Massachusetts Institute of Technology, 
Cambridge, Massachusetts. 
Hartley, R. and Zisserman, A. (2000). Multiple view 
geometry in computer vision. Cambridge University 
Press, Cambridge, UK. 
Haslum, P. and Geffner, H. (2001). Heuristic planning 
with time and resources. In Proceedings of the IJCAI- 
01 Workshop on Planning with Resources, Seattle. 
Hastie, T. and Tibshirani, R. (1996). Discriminant 
adaptive nearest neighbor classification and regres- 
sion. In Touretzky, D. s., Mozer, M. C., and Has- 
selmo, M. E. (Eds.), Advances in Neural Information 
Processing Systems, Vol. 8, pp. 409-15. MIT Press, 
Cambridge, Massachusetts. 
Hastie, T., Tibshirani, R., and Friedman, J. (2001). 
The Elements of Statistical Learning: Data Mining, 
Inference and Prediction. Springer-Verlag, Berlin. 
Haugeland, J. (Ed.). (1981). Mind Design. MIT Press, 
Cambridge, Massachusetts. 
Haugeland, J. (Ed.). (1985). Artificial Intelligence: 
The Veq Idea. MIT Press, Cambridge, Massachusetts. 
Haussler, D. (1989). Learning conjunctive concepts 
in structural domains. Machine Learning, 4(1), 7-40. 
Havelund, K., Lowry, M., Park, S., Pecheur, C., 
Penix, J., Visser, W., and White, J. L. (2000). Formal 
analysis of the remote agent before and after flight. In 
Proceedings of the 5th NASA Langley Formal Methods 
Workshop, Williamsburg, VA. 
Hayes, P. J. (1978). The naive physics manifesto. In 
Michie, D. (Ed.), Expert Systems in the Microelec- 
tronic Age. Edinburgh University Press, Edinburgh, 
Scotland. 
Hayes, P. J. (1979). The logic of frames. In Metzing, 
D. (Ed.), Frame Conceptions and Text Understanding, 
pp. 46-61. de Gruyter, Berlin. 
Hayes, P. J. (1985a). Naive physics I: Ontology for 
liquids. In Hobbs, J. R. and Moore, R. C. (Eds.), For- 
mal Theories of the Commonsense World, chap. 3, pp. 
71-107. Ablex, Norwood, New Jersey. 
Hayes, P. J. (1985b). The second naive physics mani- 
festo. In Hobbs, J. R. and Moore, R. C. (Eds.), Formal 
Theories of the Commonsense World, chap. 1, pp. 1- 
36. Ablex, Nonvood, New Jersey. 
Hebb, D. 0. (1949). The Organization of Behavior. 
Wiley, New York. 
Heckerman, D. (1986). Probabilistic interpretation 
for MYCIN's certainty factors. In Kanal, L. N. and 
Lemmer, J. F. (Eds.), Uncertain@ in Art~jicial Intelli- 
gence, pp. 167-1 96. 
ElsevierINorth-Holland, Amster- 
dam, London, New York. 
Heckerman, D. (1991). Probabilistic Similarity Net- 
works. MIT Press, Cambridge, Massachusetts. 
Heckerman, D. (1998). A tutorial on learning with 
Bayesian networks. In Jordan, M. I. (Ed.), Learning in 
graphical models. Kluwer, Dordrecht, Netherlands. 
Heckerman, D., Geiger, D., and Chickering, D. M. 
(1994). Learning Bayesian networks: The combina- 
tion of knowledge and statistical data. Technical re- 
port MSR-TR-94-09, Microsoft Research, Redmond, 
Washington. 
Heim, I. and Kratzer, A. (1998). Semantics in a Gen- 
erative Grammar. Blackwell, Oxford, UK. 
Heinz, E. A. (2000). Scalable search in computer 
chess. Vieweg, Braunschweig, Germany. 
Held, M. and Karp, R. M. (1970). The traveling sales- 
man problem and minimum spanning trees. Opera- 
tions Research, 18, 1138-1 162.

## [trang 1038]

Bibliography 
Helmert, M. (2001). On the complexity of planning in 
transportation domains. In Cesta, A. and Barrajo, D. 
(Eds.), Sixth European Conference on Planning (ECP- 
01), Toledo, Spain. Springer-Verlag. 
Hendrix, G. G. (1975). Expanding the utility of se- 
mantic networks through partitioning. In Proceedings 
of the Fourth International Joint Conference on Ar- 
tificial Intelligence (IJCAI-75), pp. 115-121, Tbilisi, 
Georgia. IJCAII. 
Henrion, M. (1988). Propagation of uncertainty in 
Bayesian networks by probabilistic logic sampling. In 
Lemmer, J. F. and Kanal, L. N. (Eds.), Uncertainty in 
Artijicial Intelligence 2, pp. 149-163. Elsevier/North- 
Holland, Amsterdam, London, New York. 
Henzinger, T. A. and Sastry, S. (Eds.). (1998). Hybrid 
systems: Computation and control. Springer-Verlag, 
Berlin. 
Herbrand, J. (1930). Recherches sur la Thiorie de la 
Dimonstration. Ph.D. thesis, University of Paris. 
Hewitt, C. (1969). PLANNER: a language for prov- 
ing theorems in robots. In Proceedings of the First In- 
ternational Joint Conference on Artificial Intelligence 
(IJCAI-69), pp. 295-301, Washington, DC. IJCAII. 
Hierholzer, C. (1 873). ijber die Moglichkeit, 
einen Linienzug ohne Wiederholung und ohne Unter- 
brechung zu umfahren. Mathematische Annalen, 6, 
30-32. 
Hilgard, E. R. and Bower, G. H. (1975). Theories of 
Learning (4th edition). Prentice-Hall, Upper Saddle 
River, New Jersey. 
Hintikka, J. (1962). Knowledge and Belief. Cornell 
University Press, Ithaca, New York. 
Hinton, G. E. and Anderson, J. A. (1981). Parallel 
Models of Associative Memory. Lawrence Erlbaum 
Associates, Potomac, Maryland. 
Hinton, G. E. and Nowlan, S. J. (1987). How learning 
can guide evolution. Complex Systems, 1 (3), 495-502. 
Hinton, G. E. and Sejnowski, T. (1983). Optimal 
perceptual inference. In Proceedings of the IEEE 
Computer Society Conference 
on Computer Wsion and 
Pattern Recognition, pp. 448-453, Washington, DC. 
IEEE Computer Society Press. 
Hinton, G. E. and Sejnowski, T. (1986). Learning 
and relearning in Boltzmann machines. In Rumel- 
hart, D. E. and McClelland, J. L. (Eds.), Parallel Dis- 
tributed Processing, chap. 7, pp. 282-317. MIT Press, 
Cambridge, Massachusetts. 
Hirsh, H. (1987). Explanation-based generalization in 
a logic programming environment. In Proceedings of 
the Tenth International Joint Conference on Artificial 
Intelligence (IJCAI-87), Milan. Morgan Kaufmann. 
Hirst, G. (1981). Anaphora in Natural Language Un- 
derstanding: A Survey, Vol. 119 of Lecture Notes in 
Computer Science. Springer Verlag, Berlin. 
Hirst, G. (1987). Semantic Interpretation against Am- 
biguity. Cambridge University Press, Cambridge, UK. 
Hobbs, J. R. (1978). Resolving pronoun references. 
Lingua, 44,339-352. 
Hobbs. 9. R. (1990). Literature and Cognition. CSLI 
Press, Stanford, California. 
Hobbs, J. R., Appelt, D., Bear, J., Israel, D., 
Kameyama, M., Stickel, M. E., and Tyson, M. (1997). 
FASTUS: A cascaded finite-state transducer for ex- 
tracting information from natural-language text. In 
Roche, E. and Schabes, Y. (Eds.), Finite-State Devices 
for Natural Language Processing, pp. 383-406. MIT 
Press, Cambridge, Massachusetts. 
Hobbs. J. R. and Moore, R. C. (Eds.). (1985). For- 
mal Theories of the Commonsense World. Ablex, Nor- 
wood, PJew Jersey. 
Hobbs, Jr. R., Stickel, M. E., Appelt, D., and Martin, 
P. (1993). Interpretation as abduction. ArtiJicial Intel- 
ligence, 63(1-2), 69-142. 
Hoffmann, J. (2000). A heuristic for domain in- 
dependent planning and its use in an enforced hill- 
climbing algorithm. In Proceedings of the 12th In- 
sernational Syinposium on Methodologies for Intelli- 
gent Systems, pp. 216-227, Charlotte, North Carolina. 
Springer-Verlag. 
Hogan, N. (1985). Impedance control: An approach 
to manipulation. parts i, ii, and iii. Transactions 
ASME ~roumal of Dynamics, Systems, Measurement, 
and Control, 107(3), 1-24. 
Hollancl, J. H. (1975). Adaption in Natural and Ar- 
tgcial Systems. University of Michigan Press, Ann 
Arbor, Michigan. 
Hollancl, J. H. (1995). Hidden order: How adap- 
tation builds complexity. Addison-Wesley, Reading, 
Massachusetts. 
Holldobler, S. and Schneeberger, J. (1990). A new de- 
ductive approach to planning. New Genemtion Com- 
puting, 8(3), 225-244. 
Holzmann, G. J. (1997). The Spin model checker. 
ISSS Transactions on Software Engineering, 23(5), 
279-295. 
Hood, A,. (1824). Case 4th-28 July 1824 (Mr. Hood's 
cases of injuries of the brain). The Phrenological Jour- 
nal and Miscellany, 2, 82-94. 
Hopfield, J. J. (1982). Neurons with graded response 
have collective computational properties like those 
of two-state neurons. Proceedings of the National 
Academy of Sciences of the United States of America, 
79,2554-2558.

## [trang 1039]

Bibliography 
Horn, A. (1951). On sentences which are true of di- 
rect unions of algebras. Journal of Symbolic Logic, 16, 
14-21. 
Horn, B. K. P. (1970). Shape from shading: A method 
for obtaining the shape of a smooth opaque object 
from one view. Technical report 232, MIT Artificial 
Intelligence Laboratory, Cambridge, Massachusetts. 
Horn, B. K. P. (1 986). Robot Vision. MIT Press, Cam- 
bridge, Massachusetts. 
Horn, B. K. P. and Brooks, M. J. (1989). Slzapefrom 
Shading. MIT Press, Cambridge, Massachusetts. 
Horning, J. J. (1969). A study of grammatical infer- 
ence. Ph.D. thesis, Stanford University. 
Horowitz, E. and Sahni, S. (1978). Fundamentals 
of computer algorithms. Computer Science Press, 
Rockville, Maryland. 
Horswill, I. (2000). Functional programming of 
behavior-based systems. Autonomous Robots, 9, 83- 
93. 
Horvitz, E. J. (1987). Problem-solving design: Rea- 
soning about computational value, trade-offs, and re- 
sources. In Proceedings of the Second Annual NASA 
Research Forum, pp. 26-43, Moffett Field, California. 
NASA Ames Research Center. 
Horvitz, E. J. (1989). Rational metareasoning and 
compilation for optimizing decisions under bounded 
resources. In Proceedings of Computational Intelli- 
gence 89, Milan. Association for Computing Machin- 
ery. 
Horvitz, E. J. and Barry, M. (1995). Display of in- 
formation for time-critical decision making. In Un- 
certainty in Artificial Intelligence: Proceedings of the 
Eleventh Conference, pp. 296-305, Montreal, Canada. 
Morgan Kaufmann. 
Horvitz, E. J., Breese, J. S., Heckerman, D., and 
Hovel, D. (1998). The Lumiere project: Bayesian user 
modeling for inferring the goals and needs of software 
users. In Uncertainty in ArtiJicial Intelligence: Pro- 
ceedings of the Fourteenth Conference, pp. 256-265, 
Madison, Wisconsin. Morgan Kaufmann. 
Horvitz, E. J., Breese, J. S., and Henrion, M. (1988). 
Decision theory in expert systems and artificial intelli- 
gence. International Journal of Approximate Reason- 
ing, 2,247-302. 
Horvitz, E. J. and Breese, J. S. (1996). Ideal parti- 
tion of resources for metareasoning. In Proceedings of 
the Thirteenth National Conference on Artificial Intel- 
ligence (AAAI-96), pp. 1229-1234, Portland, Oregon. 
AAAI Press. 
Horvitz, E. J. and Heckerman, D. (1986). The in- 
consistent use of measures of certainty in artificial 
intelligence research. In Kanal, L. N. and Lemmer, 
J. E (Eds.), Uncertainty in Artz3cial Intelligence, pp. 
137-15 1. 
ElsevierINorth-Holland, Amsterdam, Lon- 
don, New York. 
Horvitz, E. J., Heckerman, D., and Langlotz, C. P. 
(1986). A framework for comparing alternative for- 
malisms for plausible reasoning. In Proceedings of 
the Fifth National Conference on ArtiJicial Intelligence 
(AAAI-86), Vol. 1, pp. 2 10-214, Philadelphia. Morgan 
Kaufmann. 
Hovy, E. (1988). Generating Natural Language under 
Pragmatic Constraints. Lawrence Erlbaum, Potomac, 
Maryland. 
Howard, R. A. (1960). Dynamic Programming and 
Markov Processes. MIT Press, Cambridge, Mas- 
sachusetts. 
Howard, R. A. (1966). Information value theory. 
IEEE Transactions on Systems Science and Cybernet- 
ics, SSC-2,22-26. 
Howard, R. A. (1977). Risk preference. In Howard, 
R. A. and Matheson, J. E. (Eds.), Readings in Decision 
Analysis, pp. 429-465. Decision Analysis Group, SRI 
International, Menlo Park, California. 
Howard, R. A. (1989). Microrisks for medical de- 
cision analysis. International Journal of Technology 
Assessment in Health Care, 5,357-370. 
Howard, R. A. and Matheson, J. E. (1984). Influ- 
ence diagrams. In Howard, R. A. and Matheson, J. E. 
(Eds.), Readings on the Principles and Applications of 
Decision Analysis, pp. 721-762. Strategic Decisions 
Group, Menlo Park, California. 
Hsu, F.-H. (1999). IBM's Deep Blue chess grandmas- 
ter chips. IEEE Micro, 19(2), 70-80. 
Hsu, F.-H., Anantharaman, T. S., Campbell, M. S., and 
Nowatzyk, A. (1990). A grandmaster chess machine. 
Scientific American, 263(4), 44-50. 
Huang, T., Koller, D., Malik, J., Ogasawara, G., Rao, 
B., Russell, S. J., and Weber, J. (1994). Automatic 
symbolic traffic scene analysis using belief networks. 
In Proceedings of the Twelfth National Conference on 
ArtiJicial Intelligence (AAAI-94), pp. 966-972, Seattle. 
AAAI Press. 
Huang, X. D., Acero, A., and Hon, H. (2001). Spo- 
ken Language Processing. Prentice Hall, Upper Sad- 
dle River, New Jersey. 
Hubel, D. H. (1988). Eye, Brain, and Vision. W. H. 
Freeman, New York. 
Huddleston, R. D. and Pullum, G. K. (2002). The 
Cambridge Grammar of the English Language. Cam- 
bridge University Press, Cambridge, UK.

## [trang 1040]

Bibliography 
Huffman, D. A. (1971). Impossible objects as non- 
sense sentences. In Meltzer, B. and Michie, D. (Eds.), 
Machine Intelligence 6, pp. 295-324. Edinburgh Uni- 
versity Press, Edinburgh, Scotland. 
Hughes, B. D. (1995). Random Walks and Random 
Environments, Vol. I: Random Walks. Oxford Univer- 
sity Press, Oxford, UK. 
Huhns, M. N. and Singh, M. P. (Eds.). (1998). Read- 
ings in agents. Morgan Kaufmann, San Mateo, Cali- 
fornia. 
Hume, D. (1739). A Treatise of Human Nature (2nd 
edition). republished by Oxford University Press, 
1978, Oxford, UK. 
Hunsberger, L. and Grosz, B. J. (2000). A combi- 
natorial auction for collaborative planning. In Inter- 
national Conference on Multi-Agent Systems (ICMAS- 
2000). 
Hunt, E. B., Marin, J., and Stone, P. T. (1966). Exper- 
iments 
in Induction. Academic Press, New York. 
Hunter, L. and States, D. J. (1992). Bayesian classifi- 
cation of protein structure. IEEE Expert, 7(4), 67-75. 
Hurwicz, L. (1973). The design of mechanisms for re- 
source allocation. American Economic Review Papers 
and Proceedings, 63(1), 1-30. 
Hutchins, W. J. and Somers, H. (1992). An Introduc- 
tion to Machine Translation. Academic Press, New 
York. 
Huttenlocher, D. P. and Ullman, S. (1990). Recogniz- 
ing solid objects by alignment with an image. Interna- 
tional Journal of Computer Vision, 5(2), 195-212. 
Huygens, C. (1657). Ratiociniis in ludo aleae. In 
van Schooten, F. (Ed.), Exercitionum Mathematico- 
rum. Elsevirii, Amsterdam. 
Hwa, R. (1998). An empirical evaluation of proba- 
bilistic lexicalized tree insertion grammars. 
 1; Pro- 
ceedings of COLING-ACL '98, pp. 557-563, Mon- 
treal. International Committee on Computational Lin- 
guistics and Association for Computational Linguis- 
tics. 
Hwang, C. H. and Schubert, L. K. (1993). EL: A for- 
mal, yet natural, comprehensive knowledge represen- 
tation. In Proceedings of the Eleventh National Con- 
ference on Artz$cial Intelligence (AAAI-93), pp. 676- 
682, Washington, DC. AAAI Press. 
Indyk, P. (2000). Dimensionality reduction tech- 
niques for proximity problems. In Proceedings of the 
Eleventh Annual ACM-SIAM Symposium on Discrete 
Algorithms, pp. 371-378, San Francisco. Association 
for Computing Machinery. 
Ingerman, P. Z. (1967). Panini-Backus form sug- 
gested. Communications of the Association for Com- 
puting Machinery, 10(3), 137. 
Inoue, K. (2001). Inverse entailment for full clausal 
theories. In LICS-2001 Workshop on Logic and Leavn- 
ing, Boston. IEEE. 
Intille, S. and Bobick, A. (1999). A framework for 
recognizing multi-agent action from visual evidence. 
In Proceedings of the Sixteenth National Conference 
on ArtijFicial Intelligence (AAAI-99), pp. 518-525, Or- 
lando, Florida. AAAI Press. 
Isard, M. ancl Blake, A. (1996). Contour tracking 
by stochastic propagation of conditional density. In 
Proceedings of Fourth European Conference on Com- 
puter Vision, pp. 343-356, Cambridge, UK. Springer- 
Verlag. 
Jaakkda, T. and Jordan, M. I. (1996). Computing up- 
per and lower bounds on likelihoods in intractable net- 
works. In Urzcertairzty in Artificial Intelligence: Pro- 
ceedings of the Twelfth Conference, pp. 340-348. Mor- 
gan Kaufmann, Portland, Oregon. 
Jaakkolla, T., Singh, S. P., and Jordan, M. I. (1995). 
Reinforcement learning algorithm for partially ob- 
servable Markov decision problems. In Tesauro, G., 
Touretzky, D., and Leen, T. (Eds.), Advances in Neu- 
ral I~zformatiolz Processing Systems 7, pp. 345-352, 
Cambridge, Massachusetts. MIT Press. 
Jaffar, J. and Lassez, J.-L. (1987). Constraint logic 
programming. In Proceedings ofthe Fourteenth ACM 
Conference on Principles of Programming Languages, 
pp. 11 1-1 19, Munich. Association for Computing Ma- 
chinery. 
Jaffar, J., Michaylov, S., Stuckey, P. J., and Yap, R. 
H. C. (1992a). The CLP(R) language and system. 
ACM Z?ansactions on Programming Languages and 
Systems, 14(3), 339-395. 
Jaffar, J., Stuckey, P. J., Michaylov, S., and Yap, R. 
H. C. (1992b). An abstract machine for CLP(R). SIG- 
PLANAIotices, 27(7), 128-139. 
Jaskowski, S. (1934). On the rules of suppositions in 
formal logic. Studia Logica, 1. 
Jefferson, G. (1949). The mind of mechanical man: 
The Lister Oration delivered at the Royal College of 
Surgeon~s in England. British Medical Journal, 1(25), 
1105-1121. 
Jeffrey, R. C. (1983). The Logic of Decision (2nd edi- 
tion). University of Chicago Press, Chicago. 
Jeffreys, H. (1 948). Theory of Probability. Oxford, 
Oxford, UK. 
Selinek, F. (1969). Fast sequential decoding algorithm 
using a stack. IBM Journal of Research 
and Develop- 
ment, 64,532-556.

## [trang 1041]

Bibliography 
Jelinek, F. (1976). Continuous speech recognition by 
statistical methods. Proceedings of the IEEE, 64(4), 
532-556. 
Jelinek, F. (1997). Statistical methods for speech 
recognition. MIT Press, Cambridge, Massachusetts. 
Jelinek, F. and Mercer, R. L. (1980). Interpolated esti- 
mation of Markov source parameters from sparse data. 
In Proceedings of the Workshop on Pattern Recogni- 
tion in Practice, pp. 381-397, Amsterdam, London, 
New York. North Holland. 
Jennings, H. S. (1906). Behavior of the lower organ- 
isms. Columbia University Press, New York. 
Jensen, F. V. (2001). Bayesian Networks and Decision 
Graphs. Springer-Verlag, Berlin. 
Jespersen, 0. (1965). Essentials of English Grammar. 
University of Alabama Press, Tuscaloosa, Alabama. 
Jevons, W. S. (1874). The Principles of Science. Rout- 
ledge/Thoemmes Press, London. 
Jimenez, P. and Torras, C. (2000). An efficient al- 
gorithm for searching implicit AND/OR graphs with 
cycles. Artijicial Intelligence, 124(1), 1-30. 
Joachims, T. (2001). A statistical learning model 
of text classification with support vector machines. 
In Proceedings of the 24th Conference on Research 
and 
 Develop~?zerzt in Informatiorz Retrieval (SIGZR), 
pp. 128-136, New Orleans. Association for Comput- 
ing Machinery. 
Johnson, W. W. and Story, W. E. (1879). Notes on 
the "15" puzzle. Anzerican Journal of Mathematics, 2, 
397-404. 
Johnson-Laird, P. N. (1988). The Computer and the 
Mind: An Introduction to Cognitive Science. Harvard 
University Press, Cambridge, Massachusetts. 
Johnston, M. D. and Adorf, H.-M. (1992). Scheduling 
with neural networks: The case of the Hubble space 
telescope. Computers & Operations Research, 19(3- 
4), 209-240. 
Jones, N. D., Gomard, C. K., and Sestoft, P. (1993). 
Partial Evaluation and Automatic Program Genera- 
tion. Prentice-Hall, Upper Saddle River, New Jersey. 
Jones, R., Laird, J. E., and Nielsen, P. E. (1998). Auto- 
mated intelligent pilots for combat flight simulation. In 
Proceedings of the Fifteenth National Conference on 
Artijicial Intelligence (AAAI-98), pp. 1047-54, Madi- 
son, Wisconsin. AAAI Press. 
Jonsson, A., Morris, P., Muscettola, N., Rajan, K., and 
Smith, B. (2000). Planning in interplanetary space: 
Theory and practice. In Proceedings of the 5th Zn- 
temational Conference on Art@cial Intelligence Plan- 
ning Systems (AIPS-OO), pp. 177-186, Breckenridge, 
Colorado. AAAI Press. 
Jordan, M. I. (1995). Why the logistic function? 
a tutorial discussion on probabilities and neural net- 
works. Computational cognitive science technical re- 
port 9503, Massachusetts Institute of Technology. 
Jordan, M. I. (2003). An Introduction to Graphical 
Models. In press. 
Jordan, M. I., Ghahramani, Z., Jaakkola, T., and Saul, 
L. K. (1998). An introduction to variational methods 
for graphical models. In Jordan, M. I. (Ed.), Learn- 
ing in Graphical Models. Kluwer, Dordrecht, Nether- 
lands. 
Jordan, M. I., Ghahramani, Z., Jaakkola, T., and Saul, 
L. K. (1999). An introduction to variational meth- 
ods for graphical models. Machine Learning, 37(2-3), 
183-233. 
Joshi, A. K. (1985). Tree-adjoining grammars: How 
much context sensitivity is required to provide reason- 
able structural descriptions. In Dowty, D., Karttunen, 
L., and Zwicky, A. (Eds.), Natural Language Parsing. 
Cambridge University Press, Cambridge, UK. 
Joshi, A. K., Webber, B. L., and Sag, I. (1981). El- 
ements of Discourse Understanding. Cambridge Uni- 
versity Press, Cambridge, UK. 
Joslin, D. and Pollack, M. E. (1994). Least-cost flaw 
repair: A plan refinement strategy for partial-order 
planning. In Proceedings of the Twelfth National Con- 
ference on Artijicial Intelligence (AAAI-941, p. 1506, 
Seattle. AAAI Press. 
Jouannaud, J.-P. and Kirchner, C. (1991). Solving 
equations in abstract algebras: A rule-based survey of 
unification. In Lassez, J.-L. and Plotkin, G. (Eds.), 
Computational Logic, pp. 257-321. MIT Press, Cam- 
bridge, Massachusetts. 
Judd, J. S. (1990). Neural Network Design and the 
Complexity of Learning. MIT Press, Cambridge, Mas- 
sachusetts. 
Juels, A. and Wattenberg, M. (1996). Stochastic hill- 
climbing as a baseline method for evaluating genetic 
algorithms. In Touretzky, D. S., Mozer, M. C., and 
Hasselmo, M. E. (Eds.), Advances in Neural Informa- 
tion Processirzg Systems, Vol. 8, pp. 430-6. MIT Press, 
Cambridge, Massachusetts. 
Julesz, B. (1971). Foundations of Cyclopean Percep- 
tion. University of Chicago Press, Chicago. 
Jurafsky, D. and Martin, J. H. (2000). Speech 
and Language Processing: An Introduction to Natu- 
ral Language Processing, Computational Linguistics, 
and Speech Recognition. Prentice-Hall, Upper Saddle 
River, New Jersey.

## [trang 1042]

Bibliography 
Kadane, J. B. and Larkey, P. D. (1982). Subjective 
probability and the theory of games. Management Sci- 
ence, 28(2), 113-120. 
Kaelbling, L. P., Littman, M. L., and Cassandra, A. R. 
(1998). Planning and acting in partially observable 
stochastic domains. ArtiJicial Intelligence, 101, 99- 
134. 
Kaelbling, L. P., Littman, M. L., and Moore, A. W. 
(1996). Reinforcement learning: A survey. Journal of 
Artificial Intelligence Research, 4,237-285. 
Kaelbling, L. P. and Rosenschein, S. J. (1990). Ac- 
tion and planning in embedded agents. Robotics and 
Autonomo~is Systems, 6(1-2), 35-48. 
Kager, R. (1999). Optimality Theory. Cambridge Uni- 
versity Press, Cambridge, UK. 
Kahneman, D., Slovic, P., and Tversky, A. (Eds.). 
(1982). Judgment under Uncertainty: Heuristics and 
Biases. Cambridge University Press, Cambridge, UK. 
Kaindl, H. and Khorsand, A. (1994). Memory- 
bounded bidirectional search. In Proceedings of the 
Twelfth National Conference on Artificial Intelligence 
(MI-94), pp. 1359-1364, Seattle. AAAI Press. 
Kalman, R. (1960). A new approach to linear filtering 
and prediction problems. Journal of Basic Engineer- 
ing, 82,3546. 
Kambhampati, S. (1994). Exploiting causal struc- 
ture to control retrieval and refitting during plan reuse. 
Computational Intelligence, 10,213-244. 
Kambhampati, S., Mali, A. D., and Srivastava, B. 
(1998). Hybrid planning for partially hierarchical do- 
mains. In Proceedings of the Fifleenth National Con- 
ference on ArtiJicial Intelligence (AAAI-98), pp. 882- 
888, Madison, Wisconsin. AAAI Press. 
Kanal, L. N. and Kumar, V. (1988). Search in Artiji- 
cia1 Intelligence. Springer-Verlag, Berlin. 
Kanal, L. N. and Lemrner, J. F. (Eds.). (1986). Un- 
certainty in Artificial Intelligence. ElsevierDTorth- 
Holland, Amsterdam, London, New York. 
Kanazawa, K., Koller, D., and Russell, S. J. (1995). 
Stochastic simulation algorithms for dynamic proba- 
bilistic networks. In Uncertainty in ArtiJicial Intelli- 
gence: Proceedings of the Eleventh Conference, pp. 
346-35 1, Montreal, Canada. Morgan Kaufmann. 
Kaplan, D. and Montague, R. (1960). A paradox re- 
gained. Notre Dame Journal of Formal Logic, 1(3), 
79-90. 
Karmarkar, N. (1984). A new polynomial-time al- 
gorithm for linear programming. Combinatorica, 4, 
373-395. 
Karp, R. M. (1972). Reducibility among combina- 
torial problems. In Miller, R. E. and Thatcher, J. W. 
(Eds.), Complexity of Computer Computations, pp. 
85-103. Plenum, New York. 
Kasami, T. (11965). An efficient recognition and 
syntax analysis algorithm for context-free languages. 
Tech. rep. AFCRL-65-758, Air Force Cambridge Re- 
search Laboratory, Bedford, Massachusetts. 
Kasparov, G. (1997). IBM owes me a rematch. Time, 
149(21), 66-67. 
Kasper, R. T. (1988). Systemic grammar and func- 
tional unification grammar. In Benson, J. and Greaves, 
W. (Eds.), Systemic Functional Approaches to Dis- 
course. Ablex, Norwood, New Jersey. 
Kaufmann, M., Manolios, P., and Moore, J. S. (2000). 
Computer-Aided Reasoning: An Approach. Kluwer, 
Dordrecht, Netherlands. 
Kautz, H., McAllester, D. A., and Selman, B. (1996). 
Encoding plans in propositional logic. In Proceedings 
of the Fqth International Conference on Principles of 
Knowledge Representation and Reasoning, pp. 374- 
384, Cambridge, Massachusetts. Morgan Kaufmann. 
Kautz, H. and Selman, B. (1992). Planning as satis- 
fiability. In ECAI 92: 10th European Conference on 
Artificial Intelligence Proceedings, pp. 359-363, Vi- 
enna. Wiley. 
Kautz, H. and Selman, B. (1998). BLACKBOX: A 
new approach to the application of theorem proving 
to problem solving. Working Notes of the AIPS-98 
Workshop on Planning as Combinatorial Search. 
Kavrakii, L., Svestka, P., Latombe, J.-C., and Over- 
mars, M. (1996). Probabilistic roadmaps for path plan- 
ning in high-dimensional configuration spaces. IEEE 
Transac~~ions on Robotics and Automation, 12(4), 566- 
580. 
Kay, M., Gawron, J. M., and Norvig, P. (1994). Verb- 
mobil: A Translation System for Face-To-Face Dialog. 
CSLI Press, Stanford, California. 
Kaye, 1:. (2000). Minesweeper is NP-complete!. 
Mathematical Iiztelligencer, 5(22), 9-15. 
Kearns, M. (1990). The Computational Complexity 
of Machine Learning. MIT Press, Cambridge, Mas- 
sachuset~ts. 
Kearns, M., Mansour, Y., and Ng, A. Y. (2000). Ap- 
proximate planning in large POMDPs via reusable tra- 
jectories. In Solla, S. 
A,, Leen, T. K., and Miiller, K.- 
R.. (Eds.), Advances in Neural Information Processing 
Systems 12. MIT Press, Cambridge, Massachusetts. 
Kearns, 
 Id. and Singh, S. P. (1998). Near-optimal 
reinforcement learning in polynomial time. In Pro- 
ceedings of the Fifteenth International Conference on 
Machine Learning, pp. 260-268, Madison, Wisconsin. 
Morgan Kaufmann.

## [trang 1043]

Bibliography 
Kearns, M. and Vazirani, U. (1 994). An Introduction 
to Computational Learning Theory. MIT Press, Cam- 
bridge, Massachusetts. 
Keeney, R. L. (1974). Multiplicative utility functions. 
Operations Research, 22, 22-34. 
Keeney, R. L. and Raiffa, H. (1976). Decisions with 
Multiple Objectives: Preferences and Value Tradeoffs. 
Wiley, New York. 
Kehler, A. (1997). Probabilistic coreference in infor- 
mation extraction. In Cardie, C. and Weischedel, R. 
(Eds.), Proceedings of the Second Conference on Em- 
pirical Methods in Natural Language Processing, pp. 
163-173. Association for Computational Linguistics, 
Somerset, New Jersey. 
Kemp, M. (Ed.). (1989). Leonardo on Painting: An 
Anthology of Writings. Yale University Press, New 
Haven, Connecticut. 
Kern, C. and Greenstreet, M. R. (1999). Formal ver- 
ification in hardware design: A survey. ACM Trans- 
actions on Design Automation of Electronic Systems, 
4(2), 123-193. 
Keynes, J. M. (1921). A Treatise on Probability. 
Macmillan, London. 
Khatib, 0. (1986). Real-time obstacle avoidance for 
robot manipulator and mobile robots. The Interna- 
tional Journal of Robotics Research, 5(1), 90-98. 
Kietz, J.-U. and Dzeroski, S. (1994). Inductive logic 
programming and learnability. SIGART Bulletin, 5(1), 
22-32. 
Kim, J. H. (1983). CONVINCE: A Conversational In- 
ference Consolidation Engine. Ph.D. thesis, Depart- 
ment of Computer Science, University of California at 
Los Angeles. 
Kim, J. H. and Pearl, J. (1983). A computational 
model for combined causal and diagnostic reasoning 
in inference systems. In Proceedings of the Eighth In- 
ternational Joint Conference on Artijicial Intelligence 
(IJCAI-83), pp. 190-193, Karlsruhe, Germany. Mor- 
gan Kaufmann. 
Kim, J. H. and Pearl, J. (1987). CONVINCE: A con- 
versational inference consolidation engine. IEEE 
Transactions on Systems, Man, and Cybernetics, 
17(2), 120-132. 
King, R. D., Muggleton, S. H., Lewis, R. A., and 
Sternberg, M. J. E. (1992). Drug design by machine 
learning: The use of inductive logic programming to 
mode1 the structure activity relationships of trimetho- 
prim analogues binding to dihydrofolate reductase. 
Proceedings of the National Academy of Sciences of 
the United States of America, 89(23), 11322-1 1326. 
Kirkpatrick, S., Gelatt, C. D., and Vecchi, M. P. 
(1983). Optimization by simulated annealing. Science, 
220,671-680. 
Kirkpatrick, S. and Selman, B. (1994). Critical be- 
havior in the satisfiability of random Boolean expres- 
sions. Science, 264(5163), 1297-1301. 
Kirousis, L. M. and Papadimitriou, C. H. (1988). The 
complexity of recognizing polyhedral scenes. Journal 
of Computer and System Sciences, 37(1), 14-38. 
Kitano, H., Asada, M., Kuniyoshi, Y., Noda, I., and 
Osawa, E. (1997). RoboCup: The robot world cup ini- 
tiative. In Johnson, W. L. and Hayes-Roth, B. (Eds.), 
Proceedings of the First International Conference on 
Autonomous Agents, pp. 340-347, New York. ACM 
Press. 
Kjaerulff, U. (1992). A computational scheme for 
reasoning in dynamic probabilistic networks. In Un- 
certainty in Artijicial Intelligence: Proceedings of the 
Eighth Corlference, pp. 121-1 29, Stanford, California. 
Morgan Kaufmann. 
Klein, D. and Manning, C. D. (2001). Parsing with 
treebank grammars: Empirical bounds, theoretical 
models, and the structure of the Penn treebank. In Pro- 
ceedings of the 39th Annual Meeting of the ACL. 
Kleinberg, J. M. (1999). Authoritative sources in a 
hyperlinked environment. Journal of the ACM, 46(5), 
604-632. 
Knight, K. (1999). A statistical mt tutorial workbook. 
prepared in connection with the Johns Hopkins Uni- 
versity summer workshop. 
Knoblock, C. A. (1990). Learning abstraction hier- 
archies for problem solving. In Proceedings of the 
Eighth National Conference on ArtiJicial Intelligence 
(AAAI-90), Vol. 2, pp. 923-928, Boston. MIT Press. 
Knuth, D. E. (1968). Semantics for context-free lan- 
guages. Mathematical Systems Theory, 2(2), 127-145. 
Knuth, D. E. (1973). The Art of Computer Program- 
ming (second edition)., Vol. 2: Fundamental Algo- 
rithms. Addison-Wesley, Reading, Massachusetts. 
Knuth, D. E. (1975). An analysis of alpha-beta prun- 
ing. Artijicial Intelligence, 6(4), 293-326. 
Knuth, D. E. and Bendix, P. B. (1970). Simple 
word problems in universal algebras. In Leech, J. 
(Ed.), Conzputatiorzal Problems in Abstract Algebra, 
pp. 263-267. Pergamon, Oxford, UK. 
Koditschek, D. (1987). Exact robot navigation by 
means of potential functions: some topological con- 
siderations. In Proceedings of the 1987 IEEE Interna- 
tional Conference on Robotics and Automation, Vol. l, 
pp. 1-6, Raleigh, North Carolina. IEEE Computer So- 
ciety Press.

## [trang 1044]

Bibliography 
Koehler, J., Nebel, B., Hoffman, J., and Dimopou- 
los, Y. (1997). Extending planning graphs to an ADL 
subset. In Proceedings of the Fourth European Con- 
ference on Planning, pp. 273-285, Toulouse, France. 
Springer-Verlag. 
Koenderink, J. J. (1990). Solid Shape. MIT Press, 
Cambridge, Massachusetts. 
Koenderink, J. J. and van Doom, A. J. (1975). In- 
variant properties of the motion parallax field due to 
the movement of rigid bodies relative to an observer. 
Optica Acta, 22(9), 773-791. 
Koenderink, J. J. and van Doorn, A. J. (1991). Affine 
structure from motion. Journal of the Optical Society 
of America A, 8,377-385. 
Koenig, S. (199 1). Optimal probabilistic and decision- 
theoretic planning using Markovian decision theory. 
Master's report, Computer Science Division, Univer- 
sity of California, Berkeley. 
Koenig, S. (2000). Exploring unknown environments 
with real-time search or reinforcement learning. In 
Solla, S. A., Leen, T. K., and Miiller, K.-R. (Eds.), Ad- 
vances in Neural Information Processing Systems 12. 
MIT Press, Cambridge, Massachusetts. 
Koenig, S. and Simmons, R. (1998). Solving robot 
navigation problems with initial pose uncertainty us- 
ing real-time heuristic search. In aips98. AAAI Press, 
Menlo Park, California. 
Kohn, W. (1 99 1). Declarative control architecture. 
Communications of the Association for Computing 
Machinery, 34(8), 65-79. 
Koller, D., Meggido, N., and von Stengel, B. (1996). 
Efficient computation of equilibria for extensive two- 
person games. Games and Economic Behaviour, 
14(2), 247-259. 
Koller, D. and Pfeffer, A. (1997). Representations and 
solutions for game-theoretic problems. Artificial Intel- 
ligence, 94(1-2), 167-215. 
Koller, D. and Pfeffer, A. (1998). Probabilistic frarne- 
based systems. In Proceedings of the Fifteenth Na- 
tional Conference on Artificial Intelligence (AAAI-98), 
pp. 580-587, Madison, Wisconsin. AAAI Press. 
Koller, D. and Sahami, M. (1997). Hierarchically 
classifying documents using very few words. In Pro- 
ceedings of the Fourteenth International Conference 
on Machine Learning, pp. 170-178. Morgan Kauf- 
mann. 
Kolmogorov, A. N. (1941). Interpolation und extrapo- 
lation von stationaren zufalligen folgen. Bulletin of the 
Academy of Sciences of the USSR, Sel: Math. 5,3-14. 
Kolmogorov, A. N. (1950). Foundations of the Theory 
of Probability. Chelsea, New York. 
Kolmogorov, A. N. (1963). On tables of random num- 
bers. Sankhya, the Indian Journal of Statistics, Se- 
ries A 25. 
Kolmogorov, A. N. (1965). Three approaches to the 
quantitative definition of information. Problems in In- 
formation Transmission, 1(1), 1-7. 
Kolodner, J. (1 983). Reconstructive memory: A com- 
puter model. Cognitive Science, 7,281-328. 
Kolodner, J. (1993). Case-Based Reasoning. Morgan 
Kaufmmn, San Mateo, California. 
Kondrak, G. and van Beek, P. (1997). A theoretical 
evaluation of selected backtracking algorithms. Art$- 
cia1 Intelligence, 89, 365-387. 
Konolige, K. (1997). COLBERT: A language for re- 
active c~ontrol in Saphira. In KI-97: Advances in Arti- 
$cia1 Intelligence, LNAI, pp. 3 1-52. Springer verlag. 
Konolige, K. (1982). A first order formalization of 
knowledge and action for a multi-agent planning sys- 
tem. In Hayes, J. E., Michie, D., and Pao, Y.-H. (Eds.), 
Machine Intelligence 10. Ellis Horwood, Chichester, 
England. 
Koopmans, T. C. (1972). Representation of pref- 
erence ordering over time. In McGuire, C. B. 
and Radner, R. (Eds.), Decision and Organization. 
ElsevierAVorth-Holland, Amsterdam, London, New 
'fork. 
Korf, R. E. (1985a). Depth-first iterative-deepening: 
an optimal admissible tree search. Artificial Intelli- 
gence, 27(1), 9'7-109. 
Korf, R. E. (1985b). Iterative-deepening A*: An op- 
timal admissible tree search. In Proceedings of the 
Ninth International Joint Conference on Artijicial In- 
telligence (IJCAI-85), pp. 1034-1036, Los Angeles. 
Morgan Kaufmann. 
Korf, R. E. (1937). Planning as search: A quantitative 
approach. Artificial Intelligence, 33(1), 65-88. 
Korf, R E. (1988). Optimal path finding algorithms. 
In Kanal, L. N and Kumar, V. (Eds.), Search in Ar- 
t$cial Intelligence, chap. 7, pp. 223-267. Springer- 
Verlag, Berlin. 
Korf, R. E. (1990). Real-time heuristic search. Art$- 
cia1 Intelligence, 42(3), 189-212. 
Kerf, R. E. (1991). Best-first search with limited 
memory. UCLA Computer Science Annual. 
Korf, R. E. (1993). Linear-space best-first search. Ar- 
t$ciaE Intelligence, 62(1), 41-78. 
Korf, R. E. (1995). Space-efficient search algorithms. 
ACM Computing Surveys, 27(3), 337-339.

## [trang 1045]

Bibliography 
Korf, R. E. and Chickering, D. M. (1996). Best-first 
minimax search. ArtiJicial Intelligence, 84(1-2), 299- 
337. 
Korf, R. E. and Felner, A. (2002). Disjoint pattern 
database heuristics. ArtiJicial Intelligence, 134(1-2), 
9-22. 
Korf, R. E. and Zhang, W. (2000). Divide-and- 
conquer frontier search applied to optimal sequence 
alignment. In Proceedings of the 17th National Con- 
ference on ArfiJicial Intelligence, pp. 910-916, Cam- 
bridge, Massachusetts. MIT Press. 
Kortenkamp, D., Bonasso, R. P., and Murphy, R. 
(Eds.). (1998). AI-based Mobile Robots: Case stud- 
ies of successful robot systems, Cambridge, MA. MIT 
Press. 
Kotok, A. (1962). A chess playing program for the 
IBM 7090. Ai project memo 41, MIT Computation 
Center, Cambridge, Massachusetts. 
Koutsoupias, E. and Papadimitriou, C. H. (1992). On 
the greedy algorithm for satisfiability. Information 
Processing Letters, 43(1), 53-55. 
Kowalski, R. (1974). Predicate logic as a pro- 
gramming language. In Proceedings of the IFIP-74 
Congress, pp. 569-574. 
Elsevier/North-Holland. 
Kowalski, R. (1979a). Algorithm = logic + con- 
trol. Communications of the Association for Comput- 
ing Machinery, 22,424-436. 
Kowalski, R. (1979b). Logic for Problem Solving. 
ElsevierDIorth-Holland, Amsterdam, London, New 
York. 
Kowalski, R. (1988). The early years of logic pro- 
gramming. Communications of the Association for 
Computing Machinery, 31,38-43. 
Kowalski, R. and Kuehner, D. (1971). Linear reso- 
lution with selection function. ArtiJicial Intelligence, 
2(3-4), 227-260. 
Kowalski, R. and Sergot, M. (1986). A logic-based 
calculus of events. New Generation Computing, 4(1), 
67-95. 
Koza, J. R. (1992). Genetic Programming: On the 
Programming of Computers by Means of Natural Se- 
lection. MIT Press, Cambridge, Massachusetts. 
Koza, J. R. (1994). Genetic Programming II: Auto- 
matic discovery of reusable programs. MIT Press, 
Cambridge, Massachusetts. 
Koza, J. R., Bennett, E H., Andre, D., and Keane, 
M. A. (1999). Genetic Programming III: Danvinian 
invention and problem solving. Morgan Kaufmann, 
San Mateo, California. 
Kraus, S., Ephrati, E., and Lehmann, D. (1991). Ne- 
gotiation in a non-cooperative environment. Journal of 
Experimental and Theoretical Artz$cial Intelligence, 
3(4), 255-281. 
Kripke, S. A. (1963). Semantical considerations on 
modal logic. Acta Philosophica Fennica, 16, 83-94. 
Krovetz, R. (1993). Viewing morphology as an in- 
ference process. In Proceedings of the Sixteenth 
Annual International ACM-SIGIR Conference on Re- 
search and Development in Information Retrieval, pp. 
191-202, New York. ACM Press. 
Kruppa, E. (1913). Zur Ermittlung eines Objecktes 
aus zwei Perspektiven mit innerer Orientierung. Sitz.- 
Ber Akad. Wiss., Wien, Math. Naturw., Kl. Abt. IIa, 
122,1939-1948. 
Kuhn, H. W. (1953). Extensive games and the prob- 
lem of information. In Kuhn, H. W. and Tucker, 
A. W. (Eds.), Contributions to the Theory of Games 
II. Princeton University Press, Princeton, New Jersey. 
Kuipers, B. J. and Levitt, T. S. (1988). Navigation 
and mapping in large-scale space. AI Magazine, 9(2), 
25-43. 
Kukich, K. (1992). Techniques for automatically cor- 
recting words in text. ACM Computing Surveys, 24(4), 
377439. 
Kumar, P. R. and Varaiya, P. (1986). Stochastic sys- 
tems: Estimation, identijication, and adaptive control. 
Prentice-Hall, Upper Saddle River, New Jersey. 
Kumar, V. (1992). Algorithms for constraint satisfac- 
tion problems: A survey. AI Magazine, 13(1), 32-44. 
Kurnar, V. and Kanal, L. N. (1983). A general branch 
and bound formulation for understanding and synthe- 
sizing andlor tree search procedures. ArtiJicial Intelli- 
gence, 21, 179-198. 
Kumar, V. and Kanal, L. N. (1988). The CDP: A uni- 
fying formulation for heuristic search, dynamic pro- 
gramming, and branch-and-bound. In Kanal, L. N. 
and Kumar, V. (Eds.), Search in ArtiJicial Intelligence, 
chap. 1, pp. 1-27. Springer-Verlag, Berlin. 
Kumar, V., Nau, D. S., and Kanal, L. N. (1988). A 
general branch-and-bound formulation for AND/OR 
graph and game tree search. In Kanal, L. N. and 
Kumar, V. (Eds.), Search in ArtiJicial Intelligence, 
chap. 3, pp. 91-130. Springer-Verlag, Berlin. 
Kuper, G. M. and Vardi, M. Y. (1993). On the com- 
plexity of queries in the logical data model. Theoreti- 
cal Computer Science, 116(1), 33-57. 
Kurzweil, R. (1990). The Age of Intelligent Machines. 
MIT Press, Cambridge, Massachusetts. 
Kurzweil, R. (2000). The Age of Spiritual Machines. 
Penguin.

## [trang 1046]

Bibliography 
Kyburg, H. E. (1977). Randomness and the right ref- 
erence class. The Journal of Philosophy, 74(9), 501- 
521. 
Kyburg, H. E. (1983). The reference class. Philoso- 
phy of Science, 50, 374-397. 
La Mettrie, J. 0. (1748). L'homme machine. E. Luzac, 
Leyde, France. 
La Mura, P. and Shoham, Y. (1999). Expected util- 
ity networks. In Uncertainty in Artificial Intelligence: 
Proceedings of the Fifteenth Conference, pp. 366373, 
Stockholm. Morgan Kaufmann. 
Ladkin, P. (1986a). Primitives and units for time spec- 
ification. In Proceedings of the Fiflh National Confer- 
ence on ArtiJicial Intelligence (AAAI-861, Vol. 1, pp. 
354-359, Philadelphia. Morgan Kaufmann. 
Ladkin, P. (1986b). Time representation: a taxonomy 
of interval relations. In Proceedings of the Fifth Na- 
tional Conference orz Artificial Intelligence (MI-861, 
Vol. 1, pp. 360-366, Philadelphia. Morgan Kaufmann. 
Lafferty, J. and Zhai, C. (2001). Probabilistic rele- 
vance models based on document and query genera- 
tion. In Proceedings of the Workshop on Language 
Modeling and Information retrieval. 
Laird, J. E., Newell, 
 A,, and Rosenbloom, P. S. 
(1987). SOAR: An architecture for general intelli- 
gence. Artificial Intelligence, 33(1), 1-64. 
Laird, J. E., Rosenbloom, P. S., and Newell, A. 
(1986). Chunking in Soar: The anatomy of a general 
learning mechanism. Machine Learning, 1, 1146. 
Lakoff. G. (1987). Women, Fire, and Dangerous 
Things: What Categories Reveal about the Mind. Uni- 
versity of Chicago Press, Chicago. 
Lakoff, G. and Johnson, M. (1980). Metaphors We 
Live By. University of Chicago Press, Chicago. 
Lamarck, J. B. (1809). Philosophie zoologique. Chez 
Dentu et L'Auteur, Paris. 
Langley, P., Simon, H. A., Bradshaw, G. L., and 
Zytkow, J. M. (1987). Scientific Discovery: Com- 
putational Explorations of the Creative Processes. 
MIT Press, Cambridge, Massachusetts. 
Langton, C. (Ed.). (1995). Artificial life. MIT Press, 
Cambridge, Massachusetts. 
Laplace, P. (1816). Essai philosophique sur les prob- 
abilite's (3rd edition). Courcier Imprimeur, Paris. 
Lappin, S. and Leass, H. J. (1994). An algorithm for 
pronominal anaphora resolution. Computational Lin- 
guistics, 20(4), 535-561. 
Lari, K. and Young, S. J. (1990). The estimation 
of stochastic context-free grammars using the inside- 
outside algorithm. Conzputei; Speech and Language, 
4, 35-56. 
Larrailaga, P., Kuijpers, C., Murga, R., Inza, I., and 
Dizdarevic, S. (1999). Genetic algorithms for the trav- 
elling salesman problem: A review of representations 
and operators. Artificial Intelligence Review, 13, 129- 
170. 
Latornbe, J.-(2. (1991). Robot Motion Planning. 
Kluwer, Dordrecht, Netherlands. 
Lauritzen, S. (1995). The EM algorithm for graphical 
associa1.ion models with missing data. Computational 
Statistics and Data Analysis, 19, 19 1-201. 
Lauritzen, S. (1996). Graphical models. Oxford Uni- 
versity Press, Oxford, UK. 
Lauritzen, S., Dawid, 
A,, Larsen, B.. and Leimer, H. 
(1990). Independence properties of directed Markov 
fields. IVetworks, 20(5), 491-505. 
Lauritzen, S. and Spiegelhalter, D. J. (1988). Lo- 
cal computations with probabilities on graphical struc- 
tures and. their application to expert systems. Journal 
of the Royal Statistical Society, B 50(2), 157-224. 
Lauritzen, S. and Wermuth, N. (1989). Graphical 
models for associations between variables, some of 
which are qualitative and some quantitative. Annals 
of Statistics, 17, 3 1-57. 
LavraE, N. and Dieroski, S. (1994). Inductive Logic 
Programming: Techniques and Applications. Ellis 
Horwood, Chichester, England. 
Lawler, E. L. (1985). The traveling salesnzan prob- 
lem: A guided lour of conzbinatorial optimization. Wi- 
ley, 
New York. 
Eawler, E. L., Lenstra, J. K., Kan, A., and Shmoys, 
D. B. (1992). The Travelling Salesman Problem. Wi- 
ley Interscience. 
Lawler, E. L., Lenstra, J. K., Kan, A., and Shmoys, 
D. B. (1993). Sequencing and scheduling: algorithms 
and complexity. In Graves, S. C., Zipkin, P. H., and 
Kan, A. H. G. R. (Eds.), Logistics of Production and 
Inventory: Handbooks in Operations Research and 
Management Science, Volume 4, pp. 445-522. North- 
Holland, Amsterdam. 
Lawler, E. L. and Wood, D. E. (1966). Branch- 
and-bound methods: A survey. Operations Research, 
14(4), 699-719. 
Lazanas, A. and Latombe, J.-C. (1992). Landmark- 
based roblot navigation. In Proceedings of the Tenth 
National Coqference on Artificial Intelligence (AAAI- 
92), pp. 816-822, San Jose. AAAI Press. 
Le Cun, Y., Jackel, L., Boser, B., and Denker, J. 
(1989). Handwritten digit recognition: Applications 
of neural network chips and automatic learning. IEEE 
C~mmuni~cations Magazine, 27(1 
I), 4146.

## [trang 1047]

Bibliography 
LeCun, Y., Jackel, L., Bottou, L., Brunot, A., Cortes, 
C., Denker, J., Drucker, H., Guyon, I., Muller, U., 
Sackinger, E., Simard, P., and Vapnik, V. N. (1995). 
Comparison of learning algorithms for handwritten 
digit recognition. In Fogelman, E and Gallinari, P. 
(Eds.), International Conference on Artificial Neural 
Networks, pp. 53-60, Berlin. Springer-Verlag. 
Leech, G., Rayson, P., and Wilson, A. (2001). Word 
Frequencies in Written and Spoken English: Based on 
the British National Corpus. Longman, New York. 
Lefkovitz, D. (1960). A strategic pattern recogni- 
tion program for the game Go. Technical note 60- 
243, Wright Air Development Division, University of 
Pennsylvania, Moore School of Electrical Engineer- 
ing. 
Lenat, D. B. (1983). EURISKO: A program that 
learns new heuristics and domain concepts: The nature 
of heuristics, 111: Program design and results. ArtiJicial 
Intelligence, 21(1-2), 61-98. 
Lenat, D. B. (1995). Cyc: A large-scale investment 
in knowledge infrastructure. Communications of the 
ACM, 38(11). 
Lenat, D. B. and Brown, J. S. (1984). Why AM 
and EURISKO appear to work. Artificial Intelligence, 
23(3), 269-294. 
Lenat, D. B. and Guha, R. V. (1990). Building Large 
Knowledge-Based Systems: Representation and Infer- 
ence in the CYC Project. Addison-Wesley, Reading, 
Massachusetts. 
Leonard, H. S. and Goodman, N. (1940). The cal- 
culus of individuals and its uses. Journal of Symbolic 
Logic, 5(2), 45-55. 
Leonard, J. J. and Durrant-Whyte, H. (1992). Di- 
rected sonar sensing for mobile robot navigation. 
Kluwer, Dordrecht, Netherlands. 
Leiniewski, S. (1916). Podstawy og6lnej teorii 
mnogoici. Moscow. 
Lettvin, 
5. Y., Maturana, H. R., McCulloch, W. S.,. and 
Pitts, W. H. (1959). What the frog's eye tells the frog's 
brain. Proceedings of the IRE, 47(1 
I), 1940-195 1. 
Letz, R., Schumann, J., Bayerl, S., and Bibel, W. 
(1992). SETHEO: A 
 high-performance theorem 
prover. Journal of Automated Reasoning, 8(2), 183- 
212. 
Levesque, H. J. and Brachman, R. J. (1987). Expres- 
siveness and tractability in knowledge representation 
and reasoning. Computational Intelligence, 3(2), 78- 
93. 
Levesque, H. J., Reiter, R., LespCrance, Y., Lin, F., 
and Scherl, R. (1997a). GOLOG: A logic program- 
ming language for dynamic domains. Journal of Logic 
Programming, 31,59-84. 
Levesque, H. J., Reiter, R., Lespkrance, Y., Lin, F., 
and Scherl, R. (1997b). GOLOG: A logic program- 
ming language for dynamic domains. Journal of Logic 
Programming, 31,5944. 
Levitt, G. M. (2000). The Turk, Chess Automaton. 
McFarland and Company. 
Levy, D. N. L. (Ed.). (1988a). Computer Chess Com- 
pendium. Springer-Verlag, Berlin. 
Levy, D. N. L. (Ed.). (1988b). Computer Games. 
Springer-Verlag, Berlin. 
Lewis, D. D. (1998). Naive Bayes at forty: The in- 
dependence assumption in information retrieval. In 
Machine Learning: ECML-98. 10th European Con- 
ference on Machine Learning. Proceedings, pp. 4-15, 
Chemnitz, Germany. Springer-Verlag. 
Lewis, D. K. (1966). An argument for the identity the- 
ory. The Journal of Philosophy, 63(1), 17-25. 
Lewis, D. K. (1972). General semantics. In David- 
son, D. and Harman, G. (Eds.), Semantics of Natural 
Language, pp. 169-218. D. Reidel, Dordrecht, Nether- 
lands. 
Lewis, D. K. (1980). Mad pain and Martian pain. In 
Block, N. (Ed.), Readings in Philosophy of Psychol- 
ogy, Vol. 1, pp. 216-222. Harvard University Press, 
Cambridge, Massachusetts. 
Li, C. M. and Anbulagan (1997). Heuristics based on 
unit propagation for satisfiability problems. In Pro- 
ceedings of the Fifteenth I~ztenzatioizal Joint Confer- 
ence on ArtiJLicial Intelligence (IJCAI-97), pp. 366- 
37 1, Nagoya, Japan. Morgan Kaufmann. 
Li, M. and Vitanyi, P. M. B. (1993). An Introduc- 
tion to Kolmogorov Complexity and Its Applications. 
Springer-Verlag, Berlin. 
Lifschitz, V. (1986). On the semantics of STRIPS. 
In Georgeff, M. P. and Lansky, A. L. (Eds.), Rea- 
soning about Actions and Plans: Proceedings of the 
1986 Workshop, pp. 1-9, Timberline, Oregon. Morgan 
Kaufmann. 
Lifschitz, V. (2001). Answer set programming and 
plan generation. ArtiJicial Intelligence, 138(1-2), 39- 
54. 
Lighthill, J. (1973). Artificial intelligence: A general 
survey. In Lighthill, J., Sutherland, N. S., Needham, 
R. M., Longuet-Higgins, H. C., and Michie, D. (Eds.), 
Artificial Intelligence: A Paper Symposium. Science 
Research Council of Great Britain, London. 
Lin, F. and Reiter, R. (1997). How to progress a 
database. Artificial Intelligence, 92(1-2), 131-167.

## [trang 1048]

Bibliography 
Lin, S. (1965). Computer solutions of the travelling 
salesman problem. Bell Systems Technical Journal, 
44(10), 2245-2269. 
Lin, S. and Kernighan, B. W. (1973). An effective 
heuristic algorithm for the travelling-salesman prob- 
lem. Operations Research, 21(2), 498-516. 
Linden, T. A. (1991). Representing software designs 
as partially developed plans. In Lowry, M. R. and Mc- 
Cartney, R. D. (Eds.), Automating Software Design, 
pp. 603-625. MIT Press, Cambridge, Massachusetts. 
Lindsay, R. K. (1963). Inferential memory as the ba- 
sis of machines which understand natural language. In 
Feigenbaum, E. A. and Feldman, 3. (Eds.), Computers 
and Thought, pp. 217-236. McGraw-Hill, New York. 
Lindsay, R. K., Buchanan, B. G., Feigenbaum, E. 
A,, 
and Lederberg, J. (1980). Applications of Artijicial 
Intelligence for Organic Chemistry: The DENDRAL 
Project. McGraw-Hill, New York. 
Littman, M. L. (1994). Markov games as a framework 
for multi-agent reinforcement learning. In Proceed- 
ings of the 11th International Conference on Machine 
Learning (ML-94), pp. 157-163, New Bmnswick, NJ. 
Morgan Kaufmann. 
Littman, M. L., Keim, G. A., and Shazeer, N. M. 
(1999). Solving crosswords with PROVERB. In Pro- 
ceedings of the Sixteenth National Conference on Ar- 
tificial Intelligence (AAA1-99), pp. 9 14-9 15, Orlando, 
Florida. AAAI Press. 
Liu, J. S. and Chen, R. (1998). Sequential Monte Carlo 
methods for dynamic systems. Journal of the Ameri- 
can Statistical Association, 93, 1022-103 1. 
Lloyd, J. W. (1987). Foundations ofLogic Program- 
ming. Springer-Verlag, Berlin. 
Locke, J. (1690). An Essay Concerning Human Un- 
derstanding. William Tegg. 
Locke, W. N. and Booth, A. D. (1955). Ma- 
chine Translation of Languages: Fourteen Essays. 
MIT Press, Cambridge, Massachusetts. 
Lodge, D. (1984). Small World. Penguin Books, New 
York. 
Lohn, J. D., Kraus, W. F., and Colomhano, S. P. 
(2001). Evolutionary optinlization of yagi-uda anten- 
nas. In Proceedings of the Fourth International Con- 
ference on Evolvable Systems, pp. 236-243. 
Longuet-Higgins, H. C. (1981). A computer algo- 
rithm for reconstructing a scene from two projections. 
Nature, 293, 133-135. 
Lovejoy, W. S. (1991). A survey of algorithmic meth- 
ods for partially observed Markov decision processes. 
Annals of Operations Research, 28(14), 47-66. 
Loveland, D. (1968). Mechanical theorem proving 
by model elimination. Journal of the Association for 
Computing Machinery, 15(2), 236-25 1. 
Loveland, D. (1970). A linear format for resolution. 
In Proceedings of the IRIA Symposium on Automatic 
Demorrstration, pp. 147-162, Berlin. Springer-Verlag. 
Loveland, D. (1984). Automated theorem-proving: 
A quarter-century review. Contemporary Mathemat- 
ics, 29, 1-45. 
Lowe, D. G. (1987). Three-dimensional object recog- 
nition from single two-dimensional images. Artificial 
Intelligence, 31, 355-395. 
Lowenheim, L. (1915). 
 her moglichkeiten im Rela- 
tivkalkul. Mathematische Annalen, 76,447470. 
Lowerre, B. T. (1976). The HARPY Speech Recogni- 
tion System. Ph.D. thesis, Computer Science Depart- 
ment, Carnegie-Mellon University, Pittsburgh, Penn- 
sylvania. 
Lowerre, B. 'T. and Reddy, R. (1980). The HARPY 
speech recognition system. In Lea, W. A. (Ed.), Trends 
in Speech Recognition, chap. 15. Prentice-Hall, Upper 
Saddle River, New Jersey. 
Lowry, M. R. and McCartney, R. D. (1991). Automat- 
ing Sofhvare Design. MIT Press, Cambridge, Mas- 
sachusetts. 
Loyd, S. (1950). Mathematical Puples of Sam hyd: 
Selected and Edited by Martin Gardner. Dover, New 
York. 
Lozano-Perez, T. (1983). Spatial planning: A config- 
uration space approach. IEEE Transactions on Com- 
puters, C-32(2), 108-120. 
Lozanol-Perez, T., Mason, M., and Taylor, R. (1984). 
Automatic syilthesis of fine-motion strategies for 
robots. International Journal of Robotics Research, 
3(1), 3-24. 
Luby, M., Sinclair, 
 A,, and Zuckerman, D. (1993). 
Optimal speedup of Las Vegas algorithms. Informa- 
tion Processing Letters, 47, 173-1 80. 
Luby, M. and 'Vigoda, E. (1999). Fast convergence of 
the glauber dynamics for sampling independent sets. 
Random Structures and Algorithms, 15(3-4), 229-241. 
Lucas, J. R. (1961). Minds, machines, and Godel. Phi- 
losophy, 36. 
Lucas, J. R. (1976). This Godel is killing me: A re- 
joinde
r
. Philosophia, 6(1), 145-148. 
Lucas, P. (1996). Knowledge acquisition for decision- 
theoretic experl systems. AISB Quarterly, 94, 23-33. 
Luce, D. R. and Raiffa, H. (1957). Games and Deci- 
sions. 'Mliley, New York.

## [trang 1049]

Bibliography 
Luger, G. E (Ed.). (1995). Computation and intelli- 
gence: Collected readings. AAAI Press, Menlo Park, 
California. 
MacKay, D. J. C. (1992). A practical Bayesian frame- 
work for back-propagation networks. Neural Compu- 
tation, 4(3), 448472. 
Mackworth, A. K. (1973). Interpreting pictures of 
polyhedral scenes. Artijicial Intelligence, 4, 121-137. 
Mackworth, A. K. (1977). Consistency in networks 
of relations. Artijicial Intelligence, 8(1), 99-1 18. 
Mackworth, A. K. (1992). Constraint satisfaction. 
In Shapiro, S. (Ed.), Encyclopedia of Art$cial Intel- 
ligence (second edition)., Vol. 1, pp. 285-293. Wiley, 
New York. 
Mahanti, A. and Daniels, C. J. (1993). A SIMD ap- 
proach to parallel heuristic search. Artijicial Intelli- 
gence, 60(2), 243-282. 
Majercik, S. M. and Littman, M. L. (1999). Plan- 
ning under uncertainty via stochastic satisfiability. In 
Proceedings of the Sixteenth National Conference on 
Artificial Intelligence, pp. 549-556. 
Malik, J. (1987). Interpreting line drawings of curved 
objects. International Journal of Computer Vision., 
1(1), 73-103. 
Malik, J. and Rosenholtz, R. (1994). Recovering sur- 
face curvature and orientation from texture distortion: 
A least squares algorithm and sensitivity analysis. In 
Eklundh, J.-0. (Ed.), Proceedings of the Third Euro- 
pean Con$ on Computer Vision, pp. 353-364, Stock- 
holm. Springer-Verlag. 
Malik, J. and Rosenholtz, R. (1997). Computing local 
surface orientation and shape from texture for curved 
surfaces. International Journal of Computer Vision, 
23(2), 149-168. 
Mann, W. C. and Thompson, S. A. (1983). Relational 
propositions in discourse. Tech. rep. RR-83-115, In- 
formation Sciences Institute. 
Mann, W. C. and Thompson, S. A. (1988). Rhetori- 
cal structure theory: Toward a functional theory of text 
organization. Text, 8(3), 243-28 1. 
Manna, Z. and Waldinger, R. (1971). Toward auto- 
matic program synthesis. Communications of the As- 
sociation for Computing Machinery, 14(3), 151-165. 
Manna, Z. and Waldinger, R. (1985). The Logical Ba- 
sis for Computer Programming: Volume I: Deductive 
Reasoning. Addison-Wesley, Reading, Massachusetts. 
Manna, Z. and Waldinger, R. (1986). Special relations 
in automated deduction. Journal of the Association for 
Computing Machinery, 33(1), 1-59. 
Manna, Z. and Waldinger, R. (1992). Fundamentals 
of deductive program synthesis. IEEE Transactions on 
SofhYare Engineering, 18(8), 674-704. 
Manning, C. D. and Schiitze, H. (1999). Founda- 
tions of Statistical Natural Lnngunge Processing. MIT 
Press. 
Marbach, P. and Tsitsiklis, J. N. (1998). Simulation- 
based optimization of Markov reward processes. Tech- 
nical report LIDS-P-2411, Laboratory for Informa- 
tion and Decision Systems, Massachusetts Institute of 
Technology. 
Marcus, M. P., Santorini, B., and Marcinkiewicz, 
M. A. (1993). Building a large annotated corpus of 
english: The penn treebank. Computational Linguis- 
tics, 19(2), 313-330. 
Markov, A. A. (1913). An example of statistical in- 
vestigation in the text of "Eugene Onegin" illustrat- 
ing coupling of "tests" in chains. Proceedings of the 
Academy of Sciences of St. Petersburg, 7. 
Maron, M. E. (1961). Automatic indexing: An exper- 
imental inquiry. Journal of the Association for Com- 
puting Machinery, 8(3), 404-417. 
Maron, M. E. and Kuhns, J.-L. (1960). On relevance, 
probabilistic indexing and information retrieval. Com- 
munications of the ACM, 7,219-244. 
Marr, D. (1982). Vision: A Computational Investiga- 
tion into the Human Representation and Processing of 
Visual Information. W. H. Freeman, New York. 
Marriott, K. and Stuckey, P. J. (1998). Programming 
with Constraints: An Introduction. MIT Press, Cam- 
bridge, Massachusetts. 
Marsland, A. T. and Schaeffer, J. (Eds.). (1990). Com- 
puters, Chess, and Cognition. Springer-Verlag, Berlin. 
Martelli, A. and Montanari, U. (1976). Unification 
in linear time and space: A structured presentation. 
Internal report B 76-16, Istituto di Elaborazione della 
Informazione, Pisa, Italy. 
Martelli, A. and Montanan, U. (1978). Optimiz- 
ing decision trees through heuristically guided search. 
Communications of the Association for Computing 
Machinery, 21, 1025-1039. 
Marthi, B., Pasula, H., Russell, S. J., and Peres, Y. 
(2002). Decayed MCMC filtering. In Uncertainty in 
Artijicial Intelligence: Proceedings of the Eighteenth 
Conference, pp. 3 19-326, Edmonton, Alberta. Morgan 
Kaufmann. 
Martin, J. H. (1990). A Computational Model of 
Metaphor Interpretation. Academic Press, New York. 
Martin, P. and Shmoys, D. B. (1996). A new ap- 
proach to computing optimal schedules for the job- 
shop scheduling problem. In Proceedings of the 5th In- 
ternational IPCO Conference, pp. 389-403. Springer- 
Verlag.

## [trang 1050]

Bibliography 
Maslov, S. Y. (1964). An inverse method for establish- 
ing deducibility in classical predicate calculus. Dok- 
lady Akademii nauk SSSR, 159,17-20. 
Maslov, S. Y. (1967). An inverse method for establish- 
ing deducibility of nonprenex formulas of the predi- 
cate calculus. Doklady Akademii nauk SSSR, 172,22- 
25. 
Mason, M. (1993). Kicking the sensing habit. AI Mag- 
azine, 14(1), 58-59. 
Mason, M. (2001). Mechanics of Robotic Manipula- 
tion. MIT Press. 
Mason, M. and Salisbury, J. (1985). Robot hands and 
the mechanics of manipulation. MIT Press. 
Mataric, M. J. (1997). Reinforcement learning in the 
multi-robot domain. Autonomous Robots, 4(1), 73-83. 
Mates, B. (1953). Stoic Logic. University of Califor- 
nia Press, Berkeley and Los Angeles. 
Maxwell, J. and Kaplan, R. (1993). The interface be- 
tween phrasal and functional constraints. Computa- 
tional Linguistics, 19(4), 571-590. 
Maxwell, J. and Kaplan, R. (1995). A method for 
disjunctive constraint satisfaction. In Dalrymple, M., 
Kaplan, R., Maxwell, J., and Zaenen, A. (Eds.), For- 
mal Issues in Lexical-Functional Grammar, No. 47 
in CSLI Lecture Note Series, chap. 14, pp. 381-481. 
CSLI Publications. 
McAllester, D. A. (1980). An outlook on truth mainte- 
nance. Ai memo 55 1, MIT A1 Laboratory, Cambridge, 
Massachusetts. 
McAllester, D. A. (1988). Conspiracy numbers for 
min-max search. Artificial Intelligence, 35(3), 287- 
310. 
McAllester, D. A. (1989). Ontic: A Knowledge Rep- 
resentation System for Mathematics. MIT Press, Cam- 
bridge, Massachusetts. 
McAllester, D. A. (1998). What is the most pressing 
issue facing ai and the aaai today?. Candidate state- 
ment, election for Councilor of the American Associ- 
ation for Artificial Intelligence. 
McAllester, D. A. and Givan, R. (1992). Natural lan- 
guage syntax and first-order inference. Artificial Intel- 
ligence, 56(1), 1-20. 
McAllester, D. A. and Rosenblitt, D. (1991). System- 
atic nonlinear planning. In Proceedings of the Ninth 
National Conference on Artificial intelligence (AAAI- 
91), Vol. 2, pp. 634-639, Anaheim, California. AAAI 
Press. 
McCarthy, J. (1958). Programs with common sense. 
In Proceedings of the Symposium on Mechanisation 
of Thought Processes, Vol. 1, pp. 77-84, London. Her 
Majesty's Stationery Office. 
McCarthy, J. (1963). Situations, actions, and causal 
laws. Memo 2, Stanford University Artificial Intelli- 
gence Project, Stanford, California. 
McCarthy, J. (1968). Programs with common sense. 
In Min~sky, M. L. (Ed.), Semantic Information Pro- 
cessing, pp. 403418. MIT Press, Cambridge, Mas- 
sachusetts. 
McCarthy, J. (1980). Circumscription: A form 
of non-monotonic reasoning. Artificial Intelligence, 
13(1-2), 27-39. 
McCarthy, J. and Hayes, P. J. (1969). Some philo- 
sophical problems from the standpoint of artificial in- 
telligence. In Meltzer, B., Michie, D., and Swann, 
M. (Eds.), Mochine Intelligence 4, pp. 463-502. Ed- 
inburgh University Press, Edinburgh, Scotland. 
McCarthy, J., Minsky, M. L., Rochester, N., and 
Shannoln~, C. E. (1955). Proposal for the Dart- 
mouth summer research project on artificial intelli- 
gence. Tech. rep., Dartmouth College. 
McCawley, J. D. (1988). The Syntactic Phenomena of 
English, Vol. 2, volumes. University of Chicago Press. 
McCawley, 3. D. (1993). Everything That Linguists 
Have Atways 'Wanted to Know about Logic but Were 
Ashamed to Ask (Second edition). University of 
Chicago Press, Chicago. 
McCulloch, 
Mi. S. and Pitts, W. (1943). A logical cal- 
culus of the ideas immanent in nervous activity. Bul- 
letin of Mathematical Biophysics, 5, 115-137. 
McCurne, W. (1992). Automated discovery of new ax- 
iomatizations of the left group and right group calculi. 
Journal of Automated Reasoning, 9(1), 1-24. 
McCune, W. (1997). Solution of the robbins problem. 
Journal of Automated Reasoning, 19(3), 263-276. 
McDermott, D. (1976). Artificial intelligence meets 
natural stupidity. SIGART Newsletter, 57,4-9. 
McDermott, D. (1978a). Planning and acting. Cogni- 
tive Science, 2(2), 71-109. 
McDermott, D. (1978b). Tarskian semantics, or, no 
notation without denotation!. Cognitive Science, 2(3). 
McDerinott, D. (1987). A critique of pure reason. 
Computational Intelligence, 3(3), 15 1-237. 
McDesmott, I). (1996). A heuristic estimator for 
means-ends analysis in planning. In Proceedings of the 
Third Internati,onal Conference on 
A1 Planning Sys- 
tems, pp. 142-149, Edinburgh, Scotland. AAAI Press. 
McDermott, D. and Doyle, J. (1980). Non-monotonic 
logic: i. Artificial Intelligence, 13(1-2), 41-72. 
McDermott, J. (1982). R1: A rule-based configurer of 
computer systems. Artificial Intelligence, 19(1), 39- 
88.

## [trang 1051]

Bibliography 
McEliece, R. J., MacKay, D. J. C., and Cheng, J.-F. 
(1998). Turbo decoding as an instance of Pearl's "be- 
lief propagation" algorithm. IEEE Journal on Selected 
Areas in Commzmications, 16(2), 140-1 52. 
McGregor, J. J. (1979). Relational consistency algo- 
rithms and their application in finding subgraph and 
graph isomorphisms. Information Sciences, 19(3), 
229-250. 
McKeown, K. (1985). Text Generation: Using Dis- 
course Strategies and Focus Constraints to Generate 
Natural Language Text. Cambridge University Press, 
Cambridge, UK. 
McLachlan, G. J. and Krishnan, T. (1997). The EM 
Algorithm and Extensions. Wiley, New York. 
McMillan, K. L. (1993). Syrnbolic Model Checking. 
Kluwer, Dordrecht, Netherlands. 
Meehl, P. (1955). Clinical vs. Statistical Prediction. 
University of Minnesota Press, Minneapolis. 
MelCuk, I. A. and Polguere, A. (1988). A formal 
lexicon in the meaning-text theory (or how to do lex- 
ica with words). Computational Linguistics, 13(3-4), 
261-275. 
Mendel, G. (1866). Versuche iiber pflanzen-hybriden. 
Verhandlungen des 
 Naturforschenden Vereins, Ab- 
handlungen, Briinn, 4, 3-47. Translated into English 
by C. T. Druery, published by Bateson (1902). 
Mercer, J. (1909). Functions of positive and negative 
type and their connection with the theory of integral 
equations. Philos. Trans. Roy. Soc. London, A, 209, 
415-446. 
Metropolis, N., Rosenbluth, A., Rosenbluth, M., 
Teller, A,, and Teller, E. (1953). Equations of state 
calculations by fast computing machines. Journal of 
Chemical Physics, 21, 1087-1091. 
Mkzard, M. and Nadal, J.-P. (1989). Learning in feed- 
forward layered networks: The tiling algorithm. Jour- 
nal of Physics, 22,2191-2204. 
Michalski, R. S. (1969). On the quasi-minimal solu- 
tion of the general covering problem. In Proceedings 
of the First International Symposium on Information 
Processing, pp. 125-128. 
Michalski, R. S., Carbonell, J. G., and Mitchell, T. M. 
(Eds.). (1983). Machine Learning: An ArtiJicial In- 
telligence Approach, Vol. 1. Morgan Kaufmann, San 
Mateo, California. 
Michalski, R. S., Carbonell, J. G., and Mitchell, T. M. 
(Eds.). (1986a). Machine Learning: An Artijicial In- 
telligence Approach, Vol. 2. Morgan Kaufmann, San 
Mateo. California. 
Michalski, R. S., Mozetic, I., Hong, J., and Lavrae, N. 
(1986b). The multi-purpose incremental learning sys- 
tem aq15 and its testing application to three medical 
domains. In Proceedings of the Fifth National Confer- 
ence on Artijicial Intelligence (AAAI-86), pp. 1041- 
1045, Philadelphia. Morgan Kaufmann. 
Michel, S. and Plamondon, P. (1996). Bilingual sen- 
tence alignment: Balancing robustness and accuracy. 
In Proceedings of the Conference of the Association 
for Machine Translation in the Americas (AMTA). 
Michie, D. (1966). Game-playing and game-learning 
automata. In Fox, L. (Ed.), Advances in Programming 
and Non-Numerical Computation, pp. 183-200. Perg- 
amon, Oxford, UK. 
Michie, D. (1972). Machine intelligence at Edinburgh. 
Managemerzt Informatics, 2(1), 7-12. 
Michie, D. (1974). Machine intelligence at Edinburgh. 
In On Intelligence, pp. 143-155. Edinburgh University 
Press. 
Michie, D. and Chambers, R. A. (1968). BOXES: 
An experiment in adaptive control. In Dale, E. 
and Michie, D. (Eds.), Machine Intelligence 2, pp. 
125-1 33. 
 ElsevierINorth-Holland, Amsterdam, Lon- 
don, New York. 
Michie, D., Spiegelhalter, D. J., and Taylor, C. (Eds.). 
(1994). Machine Learning, Neural and Statistical 
ClassiJication. Ellis Horwood, Chichester, England. 
Milgrom, P. (1997). Putting auction theory to work: 
The simultaneous ascending auction. Tech. rep. Tech- 
nicaI Report 98-0002, Stanford University Department 
of Economics. 
Mill, J. S. (1843). A System of Logic, Ratiocinative 
and Inductive: Being a Connected View of the Princi- 
ples of Evidence, and Methods of ScientiJic Investiga- 
tion. J. W. Parker, London. 
Mill, J. S. (1863). Utilitarianism. Parker, Son and 
Bourn, London. 
Miller, A. C., Merkhofer, M. M., Howard, R. A., 
Matheson, J. E., and Rice, T. R. (1976). Development 
of automated aids for decision analysis. Technical re- 
port, SRI International, Menlo Park, California. 
Minsky, M. L. (Ed.). (1968). Semantic Information 
Processing. MIT Press, Cambridge, Massachusetts. 
Minsky, M. L. (1975). A framework for representing 
knowledge. In Winston, P. H. (Ed.), The Psychology 
of Computer Visio~, pp. 21 1-277. McGraw-Hill, New 
York. Originally an MIT A1 Laboratory memo; the 
1975 version is abridged, but is the most widely cited. 
Minsky, M. L. and Papert, S. (1969). Perceptrons: 
An Introduction to Computational Geometry (first edi- 
tion). MIT Press, Cambridge, Massachusetts.

## [trang 1052]

Bibliography 
Minsky, M. L. and Papert, S. (1988). Perceptrons: An 
Introduction to Computational Geometry (Expanded 
edition). MIT Press, Cambridge, Massachusetts. 
Minton, S. (1984). Constraint-based generalization: 
Learning game-playing plans from single examples. In 
Proceedings of tlze National Conference on Artificial 
Intelligence (AAAI-84), pp. 251-254, Austin, Texas. 
Morgan Kaufmann. 
Minton, S. (1988). Quantitative results concerning the 
utility of explanation- based learning. In Proceedings 
of the Seventh National Conference on ArtiJicial Intel- 
ligence (MI-881, pp. 564-569, St. Paul, Minnesota. 
Morgan Kaufmann. 
Minton, S., Johnston, M. D., Philips, A. B., and 
Laird, P. (1992). Minimizing conflicts: A heuristic re- 
pair method for constraint satisfaction and scheduling 
problems. Arti$cial Intelligence, 58(1-3), 161-205. 
Mitchell, M. (1996). An Introduction to Genetic Algo- 
rithms. MIT Press, Cambridge, Massachusetts. 
Mitchell, M., Holland, J. H., and Forrest, S. (1996). 
When will a genetic algorithm outperform hill climb- 
ing?. In Cowan, J., Tesauro, G., and Alspector, 
J. (Eds.), Advances in Neural Information Process- 
ing Systenzs, Vol. 6. MIT Press, Cambridge, Mas- 
sachusetts. 
Mitchell, T. M. (1977). Version spaces: A candidate 
elimination approach to rule learning. In Proceedings 
of the Fifth Interrzational Joint Conference on Art@- 
cia1 Intelligence (IJCAI-771, pp. 305-3 10, Cambridge, 
Massachusetts. IJCAII. 
Mitchell, T. M. (1982). Generalization as search. Ar- 
tificial Intelligence, 18(2), 203-226. 
Mitchell, T. M. (1990). Becoming increasingly reac- 
tive (mobile robots). In Proceedings of the Eighth Na- 
tional Conference on Artz3cial Intelligence (AAAI-901, 
Vol. 2, pp. 1051-1058, Boston. MIT Press. 
Mitchell, T. M. (1997). Machine Learning. McGraw- 
Hill, New York. 
Mitchell, T. M., Keller, R., and Kedar-Cabelli, S. 
(1986). Explanation-based generalization: A unifying 
view. Machine Learning, I, 47-80. 
Mitchell, T. M., Utgoff, P. E., and Banerji, R. (1983). 
Learning by experimentation: Acquiring and refining 
problem-solving heuristics. In Michalski, R. S., Car- 
bonell, J. G., and Mitchell, T. M. (Eds.), Machine 
Learning: An Artificial Intelligence Approach, pp. 
163-190. Morgan Kaufmann, San Mateo, California. 
Mitkov, R. (2002). Anaphora Resolution. Longman, 
New York. 
Mohr, R. and Henderson, T. C. (1986). Arc and path 
consistency revisited. Art<ficial Intelligence, 28(2), 
225-233. 
Mohri, M., Pereira, F., and Riley, M. (2002). 
Weighted finite-state transducers in speech recogni- 
tion. Computer Speech and Language, 16(1), 69-88. 
Montague, P. R., Dayan, P., Person, C., and Se- 
jnowski, T. (1995). Bee foraging in uncertain envi- 
ronments using predictive Hebbian learning. Nature, 
377,725-728. 
Montague, R. (1970). English as a formal language. 
In Linguaggi nella Societd e nella Tecnica, pp. 189- 
224. Edizioni di Comunitk, Milan. 
Montague, R. (1973). The proper treatment of quan- 
tification in ordinary English. In Hintikka, K. J. J., 
Moravcsik, J. M. E., and Suppes, P. (Eds.), Approaches 
to Natural Language. D. Reidel, Dordrecht, Nether- 
lands. 
Montanari, U. (1974). Networks of constraints: Fun- 
damental properties and applications to picture pro- 
cessing. Infornzation Sciences, 7(2), 95-132. 
Montennerlo, M., Thmn, S., Koller, D., and Weg- 
breit, B. (2002). FastSLAM: A factored solution to the 
simultaneous localization and mapping problem. In 
Proceedings of the Eighteenth National Conference on 
Artificial Intelligence (MI-02), Edmonton, Alberta. 
AAAI Press. 
Moonejr, R. (1999). Learning for semantic interpreta- 
tion: Scaling up without dumbing down. In Cussens, 
J. (Ed.), Proceedings of the 1st Workshop on Learning 
Language in Logic, pp. 7-15. Springer-Verlag. 
Mooney, R. J. and Califf, M. E. (1995). Induction of 
first-order decision lists: Results on learning the past 
tense of English verbs. Journal of AI Research, 3, 1- 
24. 
Moore, A. W. and Atkeson, C. G. (1993). Prioritized 
sweeping-reinforcement learning with less data and 
less time. Machine Learning, 13, 103-130. 
Moore, E. F. (1959). The shortest path through amaze. 
In Proceedings of an International Symposium on the 
Theoly oj Swifching, Part II, pp. 285-292. Harvard 
University Press, Cambridge, Massachusetts. 
Moore, J S. and Newell, A. (1973). How can Mer- 
lin understand?. In Gregg, L. (Ed.), Knowledge and 
Cognition. Lawrence Erlbaum Associates, Potomac, 
Maryland. 
Moore, R. C. (1980). Reasoning about knowledge 
and action. Artificial intelligence center technical note 
191, SRI International, Menlo Park, California. 
Moore, R. C. (1985). A formal theory of knowledge 
and action. In Hobbs, J. R. and Moore, R. C. (Eds.), 
Formal Theories of the Commonsense World, pp. 3 19- 
358. Ablex, Norwood, New Jersey.

## [trang 1053]

Bibliography 
Moravec, H. P. (1983). The stanford cart and the cmu 
rover. Proceedings of the IEEE, 71(7), 872-884. 
Moravec, H. P. and Elfes, A. (1985). High resolu- 
tion maps from wide angle sonar. In 1985 IEEE Inter- 
national Conference on Robotics and Automation, pp. 
116-121, St. Louis, Missouri. IEEE Computer Society 
Press. 
Moravec, H. P. (1988). Mind Children: The Future 
of Robot and Human Intelligence. Harvard University 
Press, Cambridge, Massachusetts. 
Moravec, H. P. (2000). Robot: Mere Machine to Tran- 
scendent Mind. Oxford University Press. 
Morgenstern, L. (1987). Knowledge preconditions 
for actions and plans. In Proceedings of the Tenth In- 
ternational Joint Conference on Artijicial Intelligence 
(IJCAI-87), pp. 867-874, Milan. Morgan Kaufmann. 
Morgenstern, L. (1998). Inheritance comes of age: 
Applying nonmonotonic techniques to problems in in- 
dustry. ArtiJicial Intelligence, 103, 237-27 1. 
Morjaria, M. 
A,, Rink, F. J., Smith, W. D., Klemp- 
ner, G., Burns, C., and Stein, J. (1995). Elicitation 
of probabilities for belief networks: Combining qual- 
itative and quantitative information. In Proceedings 
of the Conference on Uncertainty in Artificial Intelli- 
gence, pp. 141-148. Morgan Kaufmann. 
Morrison, P. and Morrison, E. (Eds.). (1961). Charles 
Babbage and His Calculating Engines: Selected Writ- 
ings by Charles Babbage and Others. Dover, New 
York. 
Moskewicz, M. W., Madigan, C. F., Zhao, Y., Zhang, 
L., and Malik, S. (2001). Chaff: Engineering an ef- 
ficient SAT solver. In Proceedings of the 38th De- 
sign Automation Conference (DAC ZOO]), pp. 530- 
535. ACM Press. 
Mosteller, F. and Wallace, D. L. (1964). Inference 
and Disputed Authorship: The Federalist. Addison- 
Wesley. 
Mostow, J. and Prieditis, A. E. (1989). Discovering 
admissible heuristics by abstracting and optimizing: 
A transformational approach. In Proceedings of the 
Eleventh International Joint Conference on Art$cial 
Intelligence (IJCAI-89), Vol. 1, pp. 701-707, Detroit. 
Morgan Kaufmann. 
Motzkin, T. S. and Schoenberg, I. J. (1954). The relax- 
ation method for linear inequalities. Canadian Journal 
of Mathematics, 6(3), 393-404. 
Moussouris, J., Holloway, J., and Greenblatt, R. D. 
(1979). CHEOPS: A chess-oriented processing sys- 
tem. In Hayes, J. E., Michie, D., and Mikulich, 
L. I. (Eds.), Machine Intelligence 9, pp. 351-360. Ellis 
Honvood, Chichester, England. 
Moutarlier, P. and Chatila, R. (1989). Stochastic mul- 
tisensory data fusion for mobile robot location and 
environment modeling. In 5th Int. Syii~posium on 
Robotics Research, Tokyo. 
Muggleton, S. H. (1991). Inductive logic program- 
ming. New Generation Computing, 8,295-3 18. 
Muggleton, S. H. (1992). Inductive Logic Program- 
ming. Academic Press, New York. 
Muggleton, S. H. (1995). Inverse entailment and Pro- 
gol. New Generation Computing, Special issue on In- 
ductive Logic Programming, 13(3-4), 245-286. 
Muggleton, S. H. (2000). Learning stochastic logic 
programs. Proceedings of the AAAI 2000 Workshop 
on Learning Statistical Models from Relational Data. 
Muggleton, S. H. and Buntine, W. (1988). Machine 
invention of first-order predicates by inverting resolu- 
tion. In Proceedings of the Fifth International Con- 
ference on Machine Learning, pp. 339-352. Morgan 
Kaufmann. 
Muggleton, S. H. and De Raedt, L. (1994). Inductive 
logic programming: Theory and methods. Journal of 
Logic Programming, 19/20,629-679. 
Muggleton, S. H. and Feng, C. (1990). Efficient in- 
duction of logicprograrns. In Proceedings of the Work- 
shop on Algorithmic Learning Theory, pp. 368-381, 
Tokyo. Ohmsha. 
Miiller, M. (2002). Computer Go. Artijicial Intelli- 
gence, 134(1-2), 145-179. 
Mundy, J. and Zisserman, A. (Eds.). (1992). Geomet- 
ric Invariance in Computer Vision. MIT Press, Cam- 
bridge, Massachusetts. 
Murphy, K., Weiss, Y., and Jordan, M. I. (1999). 
Loopy belief propagation for approximate inference: 
An empirical study. In Uncertainty in Artificial Intel- 
ligence: Proceedings of the Fifeenth Conference, pp. 
4677475, Stockholm. Morgan Kaufmann. 
Murphy, K. and Russell, S. J. (2001). Rao- 
blackwellised particle filtering for dynamic bayesian 
networks. In Doucet, 
A,, de Freitas, N., and Gordon, 
N. J. (Eds.), Sequential Monte Carlo Methods in Prac- 
tice. Springer-Verlag, Berlin. 
Murphy, R. (2000). Introduction to AI Robotics. MIT 
Press, Cambridge, Massachusetts. 
Muscettola, N., Nayak, P., Pell, B., and Williams, B. 
(1998). Remote agent: To boldly go where no ai sys- 
tem has gone before. ArtiJicial Intelligence, 103,548. 
Myerson, R. B. (1991). Game Theory: Analysis of 
Conflict. Harvard University Press, Cambridge. 
Nagel, T. (1974). What is it like to be a bat?. Philo- 
sophical Review, 83,435-450.

## [trang 1054]

Bibliography 
Nalwa, V. S. (1993). A Guided Tour of Computer Vi- 
sion. Addison-Wesley, Reading, Massachusetts. 
Nash, J. (1950). Equilibrium points in N-person 
games. Proceedings of the National Academy of Sci- 
ences of the United States of America, 36,48-49. 
Nau, D. S. (1980). Pathology on game trees: A sum- 
mary of results. In Proceedings of the First Annual 
National Conference on Artificial Intelligence (AAAI- 
80), pp. 102-104, Stanford, California. AAAI. 
Nau, D. S. (1983). Pathology on game trees revis- 
ited, and an alternative to minimaxing. ArtiJicial Intel- 
ligence, 21(1-2), 221-244. 
Nau, D. S., Kumar, V., and Kanal, L. N. (1984). Gen- 
eral branch and bound, and its relation to A* and AO*. 
Artijicial Intelligence, 23,29-58. 
Naur, P. (1963). Revised report on the algorithmic 
language Algol 60. Communications of the Associa- 
tion for Computing Machinery, 6(1), 1-17. 
Nayak, P. and Williams, B. (1997). Fast context 
switching in real-time propositional reasoning. In Pro- 
ceedings of the Fourteenth National Conference on Ar- 
tijicial Intelligence (AAAI-97), pp. 50-56, Providence, 
Rhode Island. AAAI Press. 
Neal, R. (1996). Bayesian Learning for Neural Net- 
works. Springer-Verlag, Berlin. 
Nebel, B. (2000). On the cornpilability and expressive 
power of propositional planning formalisms. Journal 
of AI Research, 12,271-315. 
Nelson, G. and Oppen, D. C. (1979). Simplification 
by cooperating decision procedures. ACM Transac- 
tions on Programming Languages and Systems, 1 (2), 
245-257. 
Netto, E. (1901). Lehrbuch der Combinatorik. B. 
G. Teubner, Leipzig. 
Nevill-Manning, C. G. and Witten, I. H. (1997). Iden- 
tifying hierarchical structures in sequences: A linear- 
time algorithm. Journal of AI Research, 7,67-82. 
Nevins, A. J. (1975). Plane geometry theorem proving 
using forward chaining. Artijicial Intelligence, 6(1), 
1-23. 
Newell, A. (1982). The knowledge level. Artificial 
Intelligence, 18(1), 82-127. 
Newell, A. (1990). Unijied Theories of Cognition. 
Harvard University Press, Cambridge, Massachusetts. 
Newell, A. and Ernst, G. (1965). The search for gener- 
ality. In Kalenich, W. A. (Ed.), Information Processing 
1965: Proceedings of IFIP Congress 1965, Vol. 1, pp. 
17-24, Chicago. Spartan. 
Newell, A,, Shaw, J. C., and Simon, H. A. (1957). 
Empirical explorations with the logic theory machine. 
Proceedings of the Western Joint Computer Confer- 
ence, 15, 218-239. Reprinted in Feigenbaum and 
Feldman (1963). 
Newell, 
 A,, Shaw, J. C., and Simon, H. A. (1958). 
Chess playing programs and the problem of complex- 
ity. IBM Journal of Research and Development, 4(2), 
320-335. 
Newell, A. an'd Simon, H. A. (1961). GPS, a pro- 
gram that simillates human thought. In Billing, H. 
(Ed.), Lernende Automaten, pp. 109-124. R. Olden- 
bourg, ldunich. 
Newell, A. and Simon, H. A. (1972). Human Prob- 
lem Solving. Prentice-Hall, Upper Saddle River, New 
Jersey. 
Newell, A. ancl Simon, H. A. (1976). Computer sci- 
ence as empirical inquiry: Symbols and search. Com- 
munications oj' the Association for Computing Ma- 
chinery, 19, 1 13-126. 
Newton, I. (1664-1671). Methodus fluxionum et se- 
riemm infinitarum. Unpublished notes. 
Ng, A. %, Harada, D., and Russell, S. J. (1999). Pol- 
icy invariance under reward transformations: Theory 
and application to reward shaping. In Proceedings 
of the Sixteenth International Conference on Machine 
Learning, Bled, Slovenia. Morgan Kaufmann. 
Ng, A. Y. and Jordan, M. I. (2000). PEGASUS: A pol- 
icy search method for large MDPs and POMDPs. In 
Uncertainty in Artijicial Intelligence: Proceedings of 
the Sixteenth Conference, pp. 406415, Stanford, Cal- 
ifornia. Morgan Kaufmann. 
Nguyen, X. and Kambhampati, S. (2001). Reviving 
partial order planning. In Proceedings of the Seven- 
teenth International Joint Conference on Artificial In- 
telligence (IJCAI-Ol), pp. 459-466, Seattle. Morgan 
Kaufmann. 
Nguyen, X., Kambhampati, S., and Nigenda, R. S. 
(2001). Planning graph as the basis for deriving heuris- 
tics for plan synthesis by state space and CSP search. 
Tech. rep., Computer Science and Engineering Depart- 
ment, Arizona State University. 
Nicholson, A. and Brady, J. M. (1992). The data asso- 
ciation problem when monitoring robot vehicles using 
dynamic belief networks. In ECAI 92: 10th European 
Conference on ArtiJicial Intelligence Proceedings, pp. 
689-693, Vienna, Austria. Wiley. 
Niemela, I., Simons, P., and Syrjanen, T. (2000). 
Smodels: A system for answer set programming. In 
Proceedings of the 8th International Workshop on 
Non-Monotonic Reasoning.

## [trang 1055]

Bibliography 
Nilsson, D. and Lauritzen, S. (2000). Evaluating in- 
fluence diagrams using LIMIDs. In Uncertainty in 
Artificial Intelligence: Proceedings of the Sixteenth 
Conference, pp. 436-445, Stanford, California. Mor- 
gan Kaufmann. 
Nilsson, N. J. (1965). Learning Machines: Foun- 
dations of Trainable Pattern-Classifying Systems. 
McGraw-Hill, New York. republished in 1990. 
Nilsson, N. J. (1971). Problem-Solving Methods in 
Artificial Intelligence. McGraw-Hill, New York. 
Nilsson, N. J. (1980). Principles of Artificial Intelli- 
gence. Morgan Kaufmann, San Mateo, California. 
Nilsson, N. J. (1984). Shakey the robot. Technical 
note 323, SRI International, Menlo Park, California. 
Nilsson, N. J. (1986). Probabilistic logic. Artificial 
Intelligence, 28(1), 71-87. 
Nilsson, N. J. (1991). Logic and artificial intelligence. 
Artificial Intelligence, 47(1-3), 3 1-56. 
Nilsson, N. J. (1998). Artificial Intelligence: A New 
Synthesis. Morgan Kaufmann, San Mateo, California. 
Norvig, P. (1988). Multiple simultaneous interpreta- 
tions of ambiguous sentences. In Proceedings of the 
10th Annual Conference of the Cognitive Science So- 
ciety. 
Norvig, P. (1992). Paradigms of Artificial Intelligence 
Programming: Case Studies in Common Lisp. Morgan 
Kaufmann, San Mateo, California. 
Nowick, S. M., Dean, M. E., Dill, D. L., and Horowitz, 
M. (1993). The design of a high-performance cache 
controller: A case study in asynchronous synthesis. In- 
tegration: The VLSI Journal, 15(3), 241-262. 
Nunberg, G. (1979). The non-uniqueness of semantic 
solutions: Polysemy. Language and Philosophy, 3(2), 
143-184. 
Nussbaum, M. C. (1978). Aristotle's De Motu Ani- 
malium. Princeton University Press, Princeton, New 
Jersey. 
Ogawa, S., Lee, T.-M., Kay, A. R., and Tank, D. W. 
(1990). Brain magnetic resonance imaging with con- 
trast dependent on blood oxygenation. Proceedings of 
the National Academy of Sciences of the United States 
of America, 87,9868-9872. 
Olawsky, D. and Gini, M. (1990). Deferred plan- 
ning and sensor use. In Sycara, K. P. (Ed.), Proceed- 
ings, DARPA Workshop on Innovative Approaches to 
Planning, Scheduling, and Control, San Diego, Cali- 
fornia. Defense Advanced Research Projects Agency 
(DARPA), Morgan Kaufmann. 
Olesen, K. G. (1993). Causal probabilistic networks 
with both discrete and continuous variables. IEEE 
Transactions on Pattern Analysis and Machine Intel- 
ligence (PAMI), I5(3), 275-279. 
Oliver, R. M. and Smith, J. Q. (Eds.). (1990). In- 
Jluence Diagrams, Belief Nets and Decision Analysis. 
Wiley, New York. 
Olson, C. F. (1994). Time and space efficient pose 
clustering. In Proceedings of the IEEE Conference on 
Computer Vision and Pattern Recognition, pp. 251- 
258, Washington, DC. IEEE Computer Society Press. 
Oncina, J. and Garcia, P. (1992). Inferring regular 
languages in polynomial update time. In Perez, Sanfe- 
liu, and Vidal (Eds.), Pattern Recognition and Image 
Analysis, pp. 49-61. World Scientific. 
O'Reilly, U.-M. and Oppacher, F. (1994). Program 
search with a hierarchical variable length representa- 
tion: Genetic programming, simulated annealing and 
hill climbing. In Davidor, Y., Schwefel, H.-P., and 
Manner, R. (Eds.), Proceedings of the Third Confer- 
ence on Parallel Problem Solving from Nature, pp. 
397-406, Jerusalem, Israel. Springer-Verlag. 
Ormoneit, D. and Sen, S. (2002). Kernel-based rein- 
forcement learning. Machine Learning, 49(2-3), 161- 
178. 
Ortony, A. (Ed.). (1979). Metaphor and Thought. 
Cambridge University Press, Cambridge, UK. 
Osborne, M. J. and Rubinstein, A. (1994). A Course in 
Game Theory. MIT Press, Cambridge, Massachusetts. 
Osherson, D. N., Stob, M., and Weinstein, S. (1986). 
Systems That Learn: An Introduction to Learning The- 
ory for Cognitive and Computer Scientists. MIT Press, 
Cambridge, Massachusetts. 
Page, C. D. and Srinivasan, A. (2002). KP: A short 
look back and a longer look forward. Submitted to 
Journal of Machine Learning Research. 
Pak, I. (2001). On mixing of certain random walks, 
cutoff phenomenon and sharp threshold of random ma- 
troid processes. DAMATH: Discrete Applied Mathe- 
matics and Cornbinatorial Operations Research and 
Computer Science, I10,25 1-272. 
Palay, A. J. (1985). Searching with Probabilities. Pit- 
man, London. 
Palmer, D. A. and Hearst, M. A. (1994). Adaptive 
sentence boundary disambiguation. In Proceedings of 
the Conference on Applied Natural Language Process- 
ing, pp. 78-83. Morgan Kaufmann. 
Palmer, S. (1999). Vision Science: Photons to Phe- 
nomenology. MIT Press, Cambridge, Massachusetts. 
Papadimitriou, C. H. (1994). Computational Com- 
plexity. Addison Wesley.

## [trang 1056]

Bibliography 
Papadimitriou, C. H., Tamaki, H., Raghavan, P., 
and Vempala, S. (1998). Latent semantic index- 
ing: A probabilistic analysis. In Proceedings of the 
ACM Conference on Principles of Database Systems 
(PODS), pp. 159-168, New York. ACM Press. 
Papadimitriou, C. H. and Tsitsiklis, J. N. (1987). The 
complexity of markov decision processes. Mathemat- 
ics of Operations Research, 12(3), 441450. 
Papadimitriou, C. H. and Yannakakis, M. (1991). 
Shortest paths without a map. Theoretical Computer 
Science, 84(1), 127-150. 
Papavassiliou, V. and Russell, S. J. (1999). Conver- 
gence of reinforcement learning with general function 
approximators. In Proceedings of the Sixteenth In- 
ternational Joint Conference on ArtiJLicial Intelligence 
(IJCAI-99), pp. 748-757, Stockholm. Morgan Kauf- 
mann. 
Parekh, R. and Honavar, V. (2001). Dfa learning from 
simple examples. Machine Learning, 44,9-35. 
Parisi, G. (1988). StatisticalJLield theory. Addison- 
Wesley, Reading, Massachusetts. 
Parker, D. B. (1985). Learning logic. Technical report 
TR-47, Center for Computational Research in Eco- 
nomics and Management Science, Massachusetts In- 
stitute of Technology, Cambridge, Massachusetts. 
Parker, L. E. (1996). On the design of behavior-based 
multi-robot teams. Journal of Advanced Robotics, 
1 O(6). 
Parr, R. and Russell, S. J. (1998). Reinforcement 
learning with hierarchies of machines. In Jordan, M. I., 
Kearns, M., and Solla, S. A. (Eds.), Advances in Neu- 
ral Information Processing Systems 10. MIT Press, 
Cambridge, Massachusetts. 
Parzen, E. (1962). On estimation of a probability 
density function and mode. Annals of Mathematical 
Statistics, 33, 1065-1 076. 
Pasula, H. and Russell, S. J. (2001). Approximate in- 
ference for first-order probabilistic languages. In Pro- 
ceedings of the Seventeenth International Joint Con- 
ference on Artl:ficial Intelligence (IJCAI-OI), Seattle. 
Morgan Kaufmann. 
Pasula, H., Russell, S. J., Ostland, M., and Ritov, Y. 
(1999). Tracking many objects with many sensors. In 
Proceedings ofthe Sixteenth International Joint Con- 
ference on Artificial Intelligence (IJCAI-99), Stock- 
holm. Morgan Kaufmann. 
Patersou, M. S. and Wegman, M. N. (1978). Linear 
unification. Journal of Computer and System Sciences, 
16,158-167. 
Patrick, B. G., Almulla, M., and Newborn, M. M. 
(1992). An upper bound on the time complexity of 
iterative-deepening-A*. Annals of Mathematics and 
Artificial Intellzgence, 5(2-4), 265-278. 
Patten, T. (1988). Systemic Text Generation as Prob- 
lem Solving. Studies in Natural Language Processing. 
Cambridge University Press, Cambridge, UK. 
Paul, R. P. (1981). Robot Manipulators: Mathematics, 
Programming, and Control. MIT Press, Cambridge, 
Massachusetts. 
Peano, G. (1889). Arithmetices principia, nova 
method0 exposita. Fratres Bocca, Turin. 
Pearl, J. (1982a). Reverend Bayes on inference en- 
gines: k distributed hierarchical approach. In Pro- 
ceedings of the National Conference on Artificial In- 
telligence (AAAI-82), pp. 133-136, Pittsburgh, Penn- 
sylvania. Morgan Kaufmann. 
Pearl, J. (1982bl). The solution for the branching factor 
of the alpha-beta pruning algorithm and its optimal- 
ity. Communications ofthe Association for Computing 
Machinery, 25(8), 559-564. 
Pearl, J. (1984). Heuristics: Intelligent Search Strate- 
gies for Compuicer Problem Solving. Addison-Wesley, 
Reading, l\/lassachusetts. 
Pearl, J. (1986). Fusion, propagation, and structuring 
in belief networks. Artificial Intelligence, 29, 241- 
288. 
Pearl, J. (1987). Evidential reasoning using stochas- 
tic simulation of causal models. Artificial Intelligence, 
32,247-257. 
Pearl, J. (1988). Probabilistic Reasoning in Intelli- 
gent Systems: Networks of Plausible Inference. Mor- 
gan Kaufmann, San Mateo, California. 
Pearl, Jr. (2000). Causality: Models, Reasoning, and 
Inference. Cambridge University Press, Cambridge, 
UK. 
Pearl, J. and Verma, T. (1991). A theory of inferred 
causation. In Allen, J. A., Fikes, R., and Sandewall, E. 
(Eds.), Proceedings of the 2nd Inrernational Confer- 
ence on P~rinciples of Knowledge Representation and 
Reasoning, pp. 441452, San Mateo, California. Mor- 
gan Kaufmann. 
Pearson, J. and Jeavons, P. (1997). A survey of 
tractable constraint satisfaction problems. Technical 
report CSD-TR-97-15, Royal Holloway College, U. of 
London. 
PednauYt, E. P. D. (1986). Formulating multia- 
gent, dynamic-world problems in the classical plan- 
ning framework. In Georgeff, M. P. and Lansky, A. L. 
(Eds.), Reasoning about Actions and Plans: Proceed- 
ings of the 1986 Workshop, pp. 47-82, Timberline, 
Oregon. Morgan Kaufmann.

## [trang 1057]

1028 Bibliography 
Peirce, C. S. (1870). Description of a notation for the 
logic of relatives, resulting from an amplification of 
the conceptions of Boole's calculus of logic. Mem- 
oirs of the American Academy of Arts and Sciences, 9, 
317-378. 
Peirce, C. S. (1883). A theory of probable inference. 
Note B. The logic of relatives. In Studies in Logic by 
Members of the Johns Hopkins University, pp. 187- 
203, Boston. 
Peirce, C. S. (1902). Logic as semiotic: The theory of 
signs. Unpublished manuscript; reprinted in (Buchler 
1955). 
Peirce, C. S. (1909). Existential graphs. Unpublished 
manuscript; reprinted in (Buchler 1955). 
Pelikan, M., Goldberg, D. E., and Cantu-Paz, E. 
(1999). BOA: The Bayesian optimization algorithm. 
In GECCO-99: Proceedings of the Genetic and Evo- 
lutionary Computation Conference, pp. 525-532, Or- 
lando, Florida. Morgan Kaufmann. 
Pemberton, J. C. and Korf, R. E. (1992). Incremental 
planning on graphs with cycles. In Hendler, J. (Ed.), 
Art$cial Intelligence Planning Systems: Proceedings 
of the First International Conference, pp. 525-532, 
College Park, Maryland. Morgan Kaufmann. 
Penberthy, J. S. and Weld, D. S. (1992). UCPOP: 
A sound, complete, partial order planner for ADL. In 
Proceedings of KR-92, pp. 103-114. Morgan Kauf- 
mann. 
Peng, J. and Williams, R. J. (1993). Efficient learning 
and planning within the Dyna framework. Adaptive 
Behavior, 2,437-454. 
Penrose, R. (1989). The Emperor's New Mind. Oxford 
University Press, Oxford, UK. 
Penrose, R. (1994). Shadows of the Mind. Oxford 
University Press, Oxford, UK. 
Peot, M. and Smith, D. E. (1992). Conditional non- 
linear planning. In Hendler, J. (Ed.), Proceedings of 
the First International Conference on AI Planning Sys- 
tems, pp. 189-197, College Park, Maryland. Morgan 
Kaufmann. 
Pereira, E and Shieber, S. M. (1987). Prolog and 
Natural-Language Analysis. Center for the Study of 
Language and Information (CSLI), Stanford, Califor- 
nia. 
Pereira, F. and Warren, D. H. D. (1980). Definite 
clause grammars for language analysis: A survey of 
the formalism and a comparison with augmented tran- 
sition networks. Artificial Intelligence, 13, 231-278. 
Peterson, C. and Anderson, J. R. (1987). A mean field 
theory learning algorithm for neural networks. Corn- 
plex System, 1(5), 995-1019. 
Pfeffer, A. (2000). Probabilistic Reasoiziizgfor Com- 
plex Systems. Ph.D. thesis, Stanford University, Stan- 
ford, California. 
Pinker, S. (1989). Learnability and Cognition. MIT 
Press, Cambridge, MA. 
Pinker, S. (1995). Language acquisition. In Gleit- 
man, L. R., Liberman, M., and Osherson, D. N. (Eds.), 
An Invitation to Cognitive Science (second edition)., 
Vol. 1. MIT Press, Cambridge, Massachusetts. 
Pinker, S. (2000). The Language Instinct: How the 
Mind Creates Language. MIT Press, Cambridge, Mas- 
sachusetts. 
Plaat, 
A,, Schaeffer, J., Pijls, W., and de Bruin, A. 
(1996). Best-first fixed-depth minimax algorithms. Ar- 
t$cial Intelligence Journal, 87(1-2), 255-293. 
Place, U. T. (1956). Is consciousness a brain process?. 
British Journal of Psychology, 47,44-50. 
Plotkin, G. (1971). Automatic Methods of Inductive 
Inference. Ph.D. thesis, Edinburgh University. 
Plotkin, G. (1972). Building-in equational theories. 
In Meltzer, B. and Michie, D. (Eds.), Machine Intelli- 
gence 7, pp. 73-90. Edinburgh University Press, Edin- 
burgh, Scotland. 
Pnueli, A. (1977). The temporal logic of programs. 
In Proceedings of the 18th IEEE Symposium on the 
Foundations of Computer Science (FOCS-77), pp. 46- 
57, Providence, Rhode Island. IEEE, IEEE Computer 
Society Press. 
Pohl, I. (1969). Bi-directional and heuristic search in 
path problems. Tech. rep. 104, SLAC (Stanford Linear 
Accelerator Center, Stanford, California. 
Pohl, I. (1970). First results on the effect of error in 
heuristic search. In Meltzer, B. and Michie, D. (Eds.), 
Machine Intelligence 5, pp. 219-236. ElsevierINorth- 
Holland, Amsterdam, London, New York. 
Pohl, I. (1971). Bi-directional search. In Meltzer, 
B. and Michie, D. (Eds.), Machine Intelligence 6, 
pp. 127-140. Edinburgh University Press, Edinburgh, 
Scotland. 
Pohl, I. (1973). The avoidance of (relative) catastro- 
phe, heuristic competence, genuine dynamic weight- 
ing and computational issues in heuristic problem 
solving. In Proceedings of the Third International 
Joint Conference on Artijicial Intelligence (IJCAI-73), 
pp. 20-23, Stanford, California. IJCAII. 
Pohl, I. (1977). Practical and theoretical considera- 
tions in heuristic search algorithms. In Elcock, E. W. 
and Michie, D. (Eds.), Machine Intelligence 8, pp. 55- 
72. Ellis Horwood, Chichester, England.

## [trang 1058]

Bibliography 
Pomerleau, D. A. (1993). Neural Network Percep- 
tion for Mobile Robot Guidance. Kluwer, Dordrecht, 
Netherlands. 
Ponte, J. M. and Croft, W. B. (1998). A language mod- 
eling approach to information retrieval. In Research 
and Development in lnfornzation Retrieval, pp. 275- 
281. 
Poole, D. (1993). Probabilistic Horn abduction and 
Bayesian networks. Artificial Intelligence, 64,81-129. 
Poole, D., Mackworth, A. K., and Goebel, R. (1998). 
Computational intelligence: A logical approach. Ox- 
ford University Press, Oxford, UK. 
Popper, K. R. (1959). The Logic of Scientific Discov- 
ery. Basic Books, New York. 
Popper, K. R. (1962). Corzjectures and Refutations: 
The Growth of Scient$c Knowledge. Basic Books, 
New York. 
Porter, M. E (1980). An algorithm for suffix strip- 
ping. Program, 13(3), 130-137. 
Post, E. L. (1921). Introduction to a general theory of 
elementary propositions. American Journal of Mathe- 
matics, 43, 163-185. 
Pradhan, M., Provan, G. M., Middleton, B., and Hen- 
rion, M. (1994). Knowledge engineering for large be- 
lief networks. In Uncertainty in Artijicial Intelligence: 
Proceedings of the Tenth Conference, pp. 484-490, 
Seattle, Washington. Morgan Kaufmann. 
Pratt, V. R. (1976). Semantical considerations on 
Floyd-Hoare logic. In Proceedings of the 17th IEEE 
Symposium on the Foundations of Computer Science, 
pp. 109-121. EEE Computer Society Press. 
Prawitz, D. (1960). An improved proof procedure. 
Theoria, 26, 102-139. 
Prawitz, D. (1965). Natural Deduction: A Proof The- 
oretical Study. Almquist and Wiksell, Stockholm. 
Press, W. H., Teukolsky, S. A., Vetterling, W. T., 
and Flannery, B. P. (2002). Numerical Recipes in 
C++: The Art of Scientific Computing (Second edi- 
tion). Cambridge University Press, Cambridge, UK. 
Prieditis, A. E. (1993). Machine discovery of effec- 
tive admissible heuristics. Machine Learning, 12(1-3), 
117-141. 
Prim, D. G. (1952). Robot chess. Research, 5, 261- 
266. 
Prior, A. N. (1967). Past, Present, and Future. Oxford 
University Press, Oxford, UK. 
Prosser, P. (1993). Hybrid algorithms for constraint 
satisfaction problems. Computational Intelligence, 9, 
268-299. 
Pryor, L. and Collins, G. (1996). Planning for contin- 
gencies: A decision-based approach. Journal of Arti- 
Jicial Intelligence Research, 4,287-339. 
Pullum, 6. K. (1991). The Great Eskimo Vocabu- 
lary Hoax (and Other Irreverent Essays on the Study 
of language). TJniversity of Chicago Press, Chicago. 
Pullum, G. K. (1996). Learnability, hyperlearning, 
and the poverty of the stimulus. In 22ndAnnual Meet- 
ing of the Berkzley Linguistics Society. 
Puterman, M. L. (1994). Markov Decision Processes: 
Discrete Stochastic Dynamic Programming. Wiley, 
New York. 
Puterman, M. L. and Shin, M. C. (1978). Modified 
policy iteration algorithms for discounted Markov de- 
cision problems. Management Science, 24(1 
I), 1127- 
1137. 
Putnam, H. (1960). Minds and machines. In Hook, S. 
(Ed.), Dimensions of Mind, pp. 138-164. Macmillan, 
London. 
Putnam, H. (1963). 'Degree of confirmation' and in- 
ductive logic. 
 111 Schilpp, P. A. (Ed.), The Philosophy 
of Rudohf Carnap, pp. 270-292. Open Court, La Salle, 
Illinois. 
Putnarn, H. (1967). The nature of mental states. 
In Capitan, W. H. and Merrill, D. D. (Eds.), Art, 
Mind, and Religion, pp. 37-48. University of Pitts- 
burgh Press, Pittsburgh. 
Pylyshyn, Z. W. (1974). Minds, machines and phe- 
nomenology: Some reflections on Dreyfus' "What 
Computers Can't Do". International Journal of Cog- 
nitive Psychology, 3(1), 57-77. 
Pylyshyn, Z. W. (1984). Computation and Cogni- 
tion: Toward a Foundation for Cognitive Science. 
MIT Press, Cambridge, Massachusetts. 
Quillian, M. R. (1961). A design for an understanding 
machine. Paper presented at a colloquium: Semantic 
Problems in Natural Language, King's College, Cam- 
bridge, England. 
Quine, W. V. (1 953). Two dogmas of empiricism. In 
From a Logical Point of Wew, pp. 20-46. Harper and 
Row, 
New York. 
Quine, Vt. V. (1960). Word and Object. MIT Press, 
Cambridge, Massachusetts. 
Quine, V<. V. (1982). Methods of Logic (Fourth edi- 
tion). Harvard University Press, Cambridge, Mas- 
sachusetts. 
Quinlan, E. and O'Brien, S. (1992). Sublanguage: 
Characteristics and selection guidelines for MT. In 
A1 and Cognitive Science '92: Proceedings of Annual 
Irish Co~ference on Art$cial Intelligence and Cog- 
nitive Science '92, pp. 342-345, Limerick, Ireland. 
Springer-'V'erlag.

## [trang 1059]

Bibliography 
Quinlan, J. R. (1979). Discovering rules from large 
collections of examples: A case study. In Michie, D. 
(Ed.), Expert Systems in the Microelectronic Age. Ed- 
inburgh University Press, Edinburgh, Scotland. 
Quinlan, J. R. (1986). Induction of decision trees. 
Machine Learning, 1, 81-106. 
Quinlan, J. R. (1990). Learning logical definitions 
from relations. Machine Learning, 5(3), 239-266. 
Quinlan, J. R. (1993). C4.5: Programs for machine 
learning. Morgan Kaufmann, San Mateo, California. 
Quinlan, J. R. and Cameron-Jones, R. M. (1993). 
FOIL: a midterm report. In Brazdil, P. B. (Ed.), Eu- 
ropean Conference on Machine Learning Proceedings 
(ECML-93), pp. 3-20, Vienna. Springer-Verlag. 
Quirk, R., Greenbaum, S., Leech, G., and Svartvik, 
J. (1985). A Comprehensive Grammar of the English 
Language. Longman, New York. 
Rabani, Y., Rabinovich, Y., and Sinclair, A. (1998). A 
computational view of population genetics. Random 
Structures and Algorithms, 12(4), 3 13-334. 
Rabiner, L. R. and Juang, B.-H. (1993). Fundamen- 
tals of Speech Recognition. Prentice-Hall, Upper Sad- 
dle River, New Jersey. 
Ramakrishnan, R. and Ullman, J. D. (1995). A sur- 
vey of research in deductive database systems. Journal 
of Logic Programming, 23(2), 125-149. 
Ramsey, F. P. (1931). Truth and probability. In Braith- 
waite, R. B. (Ed.), The Foundations of Mathematics 
and Other Logical Essays. Harcourt Brace Jovanovich, 
New York. 
Raphson, J. (1690). Analysis aequationum univer- 
salis. Apud Abelem Swalle, London. 
Rassenti, S., Smith, V., and Bulfin, R. (1982). A com- 
binatorial auction mechanism for airport time slot al- 
location.. Bell Journal of Economics, 13,402-417. 
Ratner, D. and Warmuth, M. (1986). Finding a short- 
est solution for the n x n extension of the 15-puzzle is 
intractable. In Proceedings of the Fzph National Con- 
ference on Artijicial Intelligence (AAAI-86), Vol. 1, pp. 
168-172, Philadelphia. Morgan Kaufmann. 
Rauch, H. E., Tung, F., and Striebel, C. T. (1965). 
Maximum likelihood estimates of linear dynamic sys- 
tems. AIAA Journal, 3(8), 1445-1450. 
Rechenberg, I. (1965). Cybernetic solution path of an 
experimental problem. Library translation 1 122, Royal 
Aircraft Establishment. 
Rechenberg, I. (1973). Evolutionsstrategie: Opti- 
mierung technischer Systeme nach Prinzipien der biol- 
ogischen Evolution. Frommann-Holzboog, Stuttgart, 
Germany. 
Regin, J. (1994). A filtering algorithm for constraints 
of difference in CSPs. In Proceedings of the Twelfth 
National Conference on Artificial Intelligence (AAAI- 
94), pp. 362-367, Seattle. AAAI Press. 
Reichenbach, H. (1949). The Theory of Probability: 
An Inquiry into the Logical and Mathematical Founda- 
tions of the Calculus of Probability (Second edition). 
University of California Press, Berkeley and Los An- 
geles. 
Reif, J. (1979). Complexity of the mover's problem 
and generalizations. In Proceedings of the 20th IEEE 
Symposium on Foundations of Computer Science, pp. 
421-427, San Juan, Puerto Rico. IEEE, IEEE Com- 
puter Society Press. 
Reiter, E. and Dale, R. (2000). Building Natural Lan- 
guage Generation Systems. Studies in Natural Lan- 
guage Processing. Cambridge University Press, Cam- 
bridge, UK. 
Reiter, R. (1980). A logic for default reasoning. Arti- 
ficial Intelligence, 13(1-2), 81-132. 
Reiter, R. (1991). The frame problem in the situation 
calculus: A simple solution (sometimes) and a com- 
pleteness result for goal regression. In Lifschitz, V. 
(Ed.), Artijicial Intelligence and Mathematical Theory 
of Computation: Papers in Honor of John McCarthy, 
pp. 359-380. Academic Press, New York. 
Reiter, R. (2001a). On knowledge-based program- 
ming with sensing in the situation calculus. ACM 
Transactions on Computational Logic, 2(4), 433-457. 
Reiter, R. (2001b). Knowledge in Action: Logical 
Foundations for Specifying and Implementing Dynam- 
ical Systems. MIT Press, Cambridge, Massachusetts. 
Reitman, W. and Wilcox, B. (1979). The structure 
and performance of the INTERIM.2 Go program. In 
Proceedings of the Sixth International Joint Confer- 
ence on Artijicial Intelligence (IJCAI-79), pp. 71 1- 
719, Tokyo. IJCAII. 
Remus, H. (1962). Simulation of a learning 
machine for playing Go. In Proceedings IFIP 
Congress, pp. 428-432, Amsterdam, London, New 
York. 
ElsevierINorth-Holland. 
RCnyi, A. (1970). Probability Theory. ElsevierPJorth- 
Holland, Amsterdam, London, New York. 
Rescher, N. and Urquhart, A. (1971). Temporal Logic. 
Springer-Verlag, Berlin. 
Reynolds, C. W. (1987). Flocks, herds, and schools: 
A distributed behavioral model. Computer Graphics, 
21,25-34. SIGGRAPH '87 Conference Proceedings. 
Rich, E. and Knight, K. (1991). Art8cial Intelligence 
(second edition). McGraw-Hill, New York.

## [trang 1060]

Bibliography 
Richardson, M., Bilmes, 
I., and Diorio, C. (2000). 
Hidden-articulator Markov models: Performance im- 
provements and robustness to noise. In ICASSP-2000: 
2000 International Conference on Acoustics, Speech, 
andsignal Processing, Los Alarnitos, CA. IEEE Com- 
puter Society Press. 
Rieger, C. (1976). An organization of knowledge for 
problem solving and language comprehension. Art$- 
cia1 Intelligence, 7, 89-127. 
Ringle, M. (1 979). Philosophical Perspectives in Ar- 
tijicial Intelligence. Humanities Press, Atlantic High- 
lands, New Jersey. 
Rintanen, J. (1999). Improvements to the evaluation 
of quantified boolean formulae. In Proceedings ofthe 
Sixteenth International Joint Conference on ArtiJicial 
Intelligence (IJCAI-99), pp. 1 192-1 197, Stockholm. 
Morgan Kaufmann. 
Ripley, B. D. (1996). Pattern Recognition and Neural 
Networks. Cambridge University Press, Cambridge, 
UK. 
Rissanen, 3. (1984). Universal coding, information, 
prediction, and estimation. IEEE Transactions on In- 
formation Theory, IT-30(4), 629-636. 
Ritchie, G. D. and Hanna, F. K. (1984). AM: A case 
study in A1 methodology. ArtiJicial Intelligence, 23(3), 
249-268. 
Rivest, R. (1987). Learning decision lists. Machine 
Learning, 2(3), 229-246. 
Roberts, L. G. (1963). Machine perception of three- 
dimensional solids. Technical report 3 15, MIT Lincoln 
Laboratory. 
Robertson, N. and Seymour, P. D. (1986). Graph mi- 
nors. ii. Algorithmic aspects of tree-width. Journal of 
Algorithms, 7(3), 309-322. 
Robertson, S. E. (1977). The probability rankingprin- 
ciple in ir. Journal of Documentation, 33,294-304. 
Robertson, S. E. and Sparck Jones, K. (1976). Rele- 
vance weighting of search terms. Journal of the Amer- 
ican Society for Information Science, 27, 129-146. 
Robinson, J. A. (1965). A machine-oriented logic 
based on the resolution principle. Journal of the As- 
sociation for Computing Machinery, 12,2341, 
Roche, E. and Schabes, Y. (1997). Finite-State Lan- 
guage Processing (Language, Speech and Communi- 
cation). Bradford Books, Cambridge. 
Rock, I. (1984). Perception. W. H. Freeman, New 
York. 
Rorty, R. (1965). Mind-body identity, privacy, and 
categories. Review of Metaphysics, 19(1), 24-54. 
Rosenblatt, F. (1957). The perceptron: A perceiving 
and recognizing automaton. Report 35-460- 1, Project 
PARA, Cornell Aeronautical Laboratory, Ithaca, New 
York. 
Rosenblatt, F, (1960). On the convergence of re- 
inforcement procedures in simple perceptrons. Re- 
port VG-1196-G-4, Cornell Aeronautical Laboratory, 
Ithaca, New York. 
Rosenblatt, F, (1962). Principles of Neurodynam- 
ics: Penceptrons and the Theory of Brain Mechanisms. 
Spartan, Chicago. 
Rosenblatt, M. (1956). Remarks on some nonpara- 
metric estimates of a density function. Annals of Math- 
ematical Statistics, 27,832-837. 
Rosenblueth, ,4., Wiener, N., and Bigelow, J. (1943). 
Behavior, purpose, and teleology. Philosophy of Sci- 
ence, 10, 18-24. 
Rosenschein, 
.I. S. and Zlotkin, G. (1994). Rules of 
Encounter. MI'T Press, Cambridge, Massachusetts. 
Rosenschein, S. J. (1985). Formal theories of knowl- 
edge in A1 and robotics. New Generation Computing, 
3(4), 345-357. 
Rosenthal, D. M. (Ed.). (1971). Materialism and 
the Mind-Body Problem. Prentice-Hall, Upper Saddle 
River, New Jersey. 
Ross, S. M. (1988). A First Course in Probability 
(third edition). Macmillan, London. 
Roussel, P. (1975). Prolog: Manual de reference et 
d'utilization. Tech. rep., Groupe d'Intelligence Artifi- 
cielle, UniversitC d'Aix-Marseille. 
Rouveiral, C. and Puget, J.-F. (1989). A simple and 
general solution for inverting resolution. In Proceed- 
ings of the European Working Session on Learning, pp. 
201-2110, Porto, Portugal. Pitman. 
Rowat, P. F. (1979). Representing the Spatial Expe- 
rience and Solving Spatial problems in a Simulated 
Robot Environment. Ph.D. thesis, University of British 
Columbia, Vancouver, BC, Canada. 
Roweis, S. T. and Ghahrarnani, Z. (1999). A unifying 
review of Linear Gaussian Models. Neural Computa- 
tion, 11(2), 305--345. 
Rubin, D. (1983). Using the SIR algorithm to simulate 
posterior distributions. In Bernardo, J. M., de Groot, 
M. H., L~ndley, D. V., and Smith, A. F. M. (Eds.), 
Bayesian Statistics 3, pp. 395-402. Oxford University 
Press, Oxford, IJK. 
Rumelhart, D. E., Hinton, G. E., and Williams, R. J. 
(1936a). Learning internal representations by error 
propagation. In Rumelhart, D. E. and McClelland, 
J. L. (Edls.), Parallel Distributed Processing, Vol. 1, 
chap. 8, pp. 318-362. MIT Press, Cambridge, Mas- 
sachusetts.

## [trang 1061]

1032 Bibliography 
Rumelhart, D. E., Hinton, G. E., and Williams, 
R. J. (1986b). Learning representations by back- 
propagating errors. Nature, 323,533-536. 
Rumelhart, D. E. and McClelland, J. L. (Eds.). 
(1986). Parallel Distributed Processing. MIT Press, 
Cambridge, Massachusetts. 
Ruspini, E. H., Lowrance, J. D., and Strat, T. M. 
(1992). Understanding evidential reasoning. Interna- 
tional Journal of Approximate Reasoning, 6(3), 401- 
424. 
Russell, J. G. B. (1990). Is screening for abdominal 
aortic aneurysm worthwhile?. Clinical Radiology, 41, 
182-184. 
Russell, S. J. (1985). The compleat guide to MRS. Re- 
port STAN-CS-85-1080, Computer Science Depart- 
ment, Stanford University. 
Russell, S. J. (1986). A quantitative analysis of anal- 
ogy by similarity. In Proceedings of 
the Fifth National 
Conference on Artificial Intelligence (AAAI-861, pp. 
284-288, Philadelphia. Morgan Kaufmann. 
Russell, S. J. (1988). Tree-structured bias. In Proceed- 
ings of the Seventh National Conference on Art$cial 
Intelligence (AAAI-88), Vol. 2, pp. 641-645, St. Paul, 
Minnesota. Morgan Kaufmann. 
Russell, S. J. (1992). Efficient memory-bounded 
search methods. In ECAI 92: 10th European Confer- 
ence on Artificial Intelligence Proceedings, pp. 1-5, 
Vienna. Wiley. 
Russell, S. J. (1998). Learning agents for uncertain en- 
vironments (extended abstract). In Proceedings of the 
Eleventh Annual ACM Workshop on Computational 
Learnilzg Theory (COLT-98), pp. 101-103, Madison, 
Wisconsin. ACM Press. 
Russell, S. J., Binder, J., Koller, D., and Kanazawa, 
K. (1995). Local learning in probabilistic networks 
with hidden variables. In Proceedings of the Four- 
teenth International Joint Conference on Artificial In- 
telligence (IJCAI-95), pp. 1146-52, Montreal. Morgan 
Kaufmann. 
Russell, S. J. and Grosof, B. (1987). A declarative 
approach to bias in concept learning. In Proceedings 
of the Sixth National Conference on ArtiJicial Intelli- 
gence (AAAI-87), Seattle. Morgan Kaufmann. 
Russell, S. J. and Norvig, P. (1995). Artificial Intel- 
ligence: A Modem Approach. Prentice-Hall, Upper 
Saddle River, New Jersey. 
Russell, S. J. and Subramanian, D. (1995). Provably 
bounded-optimal agents. Journal of Artijicial Intelli- 
gence Research, 3,575-609. 
Russell, S. J., Subramanian, D., and Pan; R. (1993). 
Provably bounded optimal agents. In Proceedings of 
the Thirteenth International Joint Conference on Ar- 
tificial Intelligence (IJCAI-93), pp. 338-345, Cham- 
bery, France. Morgan Kaufmann. 
Russell, S. J. and Wefald, E. H. (1989). On optimal 
game-tree search using rational 
 meta-reasoning. In 
Proceedings of the Eleventh International Joint Con- 
ference on Artz3cial Intelligence (IJCAI-89), pp. 334- 
340, Detroit. Morgan Kaufmann. 
Russell, S. J. and Wefald, E. H. (1991). Do the Right 
Thing: Studies in Limited Rationality. MIT Press, 
Cambridge, Massachusetts. 
Rustagi, J. S. (1976). Variational Methods in Statis- 
tics. Academic Press, New York. 
Ryder, J. L. (197 1). Heuristic analysis of large trees as 
generated in the game of Go. Memo AIM-155, Stan- 
ford Artificial Intelligence Project, Computer Science 
Department, Stanford University, Stanford, California. 
Sabin, D. and Freuder, E. C. (1994). Contradict- 
ing conventional wisdom in constraint satisfaction. In 
ECAI 94: Ilth European Conference on ArtiJicial 
Intelligence. Proceedings, pp. 125-129, Amsterdam. 
Wiley. 
Sacerdoti, E. D. (1974). Planning in a hierarchy of 
abstraction spaces. Artificial Intelligence, 5(2), 1 15- 
135. 
Sacerdoti, E. D. (1 975). The nonlinear nature of plans. 
In Proceedings of the Fourth International Joint Con- 
ference on Artificial Intelligence (IJCAI-75), pp. 206- 
214, Tbilisi, Georgia. IJCAII. 
Sacerdoti, E. D. (1977). A Structure for Plans and Be- 
havior. 
ElsevierINorth-Holland, Amsterdam, London, 
New York. 
Sacerdoti, E. D., Fikes, R. E., Reboh, R., Sagalowicz, 
D., Waldinger, R., and Wilber, B. M. (1976). QLISP- 
a language for the interactive development of complex 
systems. In Proceedings of the AFIPS National Com- 
puter Conference, pp. 349-356. 
Sacks, E. and Joskowicz, L. (1993). Automated mod- 
eling and kinematic simulation of mechanisms. Com- 
puter Aided Design, 25(2), 106-1 18. 
Sadri, F. and Kowalski, R. (1995). Variants of the 
event calculus. In International Conference on Logic 
Programming, pp. 67-8 1. 
Sag, I. and Wasow, T. (1999). Syntactic Theory: An 
Introduction. CSLI Publications, Stanford, California. 
Sager, N. (1981). Natural Language Information Pro- 
cessing: A Computer Grammar of English and Its Ap- 
plications. Addison-Wesley, Reading, Massachusetts.

## [trang 1062]

Bibliography 
Sahami, M., Dumais, S. T., Heckerman, D., and 
Horvitz, E. J. (1998). A Bayesian approach to filter- 
ing junk E-mail. In Learning for Text Categorization: 
Papers from the 1998 Workshop, Madison, Wisconsin. 
AAAI Technical Report WS-98-05. 
Sahami, M., Hearst, M. 
A,, and Saund, E. (1996). Ap- 
plying the multiple cause mixture model to text cate- 
gorization. In Saitta, L. (Ed.), Proceedings of ICML- 
96, 13th International Conference on Machine Learn- 
ing, pp. 435443, Bari, Italy. Morgan Kaufmann Pub- 
lishers. 
Salomaa, A. (1969). Probabilistic and weighted gram- 
mars. Information and Control, 15,529-544. 
Salton, G. and McGill, M. J. (1983). Introduction 
to Modem Information Retrieval. McGraw-Hill, New 
York, NY. 
Salton, G., Wong, A., and Yang, C. S. (1975). A vector 
space model for automatic indexing. Communications 
of the ACM, 18(1 I), 613-620. 
Samuel, A. L. (1959). Some studies in machine learn- 
ing using the game of checkers. IBM Journal of Re- 
search and Development, 3(3), 210-229. 
Samuel, A. L. (1967). Some studies in machine learn- 
ing using the game of checkers 11-Recent progress. 
IBM Journal of Research and Development, 11(6), 
601-617. 
Samuelsson, C. and Rayner, M. (1991). Quantitative 
evaluation of explanation-based learning as an opti- 
mization tool for a large-scale natural language sys- 
tem. In Proceedings of the Twelfth International Joint 
Conference on Artificial Intelligence (IJCAI-91 j, pp. 
609-6 15, Sydney. Morgan Kaufmann. 
Sato, T. and Kameya, Y. (1997). PRISM: A symbolic- 
statistical modeling language. In Proceedings of 
the ~Cifteenth International Joint Conference on Artifi- 
cial Intelligence (IJCAI-971, pp. 1330-1335, Nagoya, 
Japan. Morgan Kaufmann. 
Saul, L. K., Jaakkola, T., and Jordan, M. I. (1996). 
Mean field theory for sigmoid belief networks. Jour- 
nal of Artzjicial Intelligence Research, 4, 61-76. 
Savage, L. J. (1954). The Foundations of Statistics. 
Wiley, New York. 
Sayre, K. (1993). Three more flaws in the compu- 
tational model. Paper presented at the APA (Central 
Division) Annual Conference, Chicago, Illinois. 
Schabes, Y., Abeille, A., and Joshi, A. K. (1988). 
Parsing strategies with lexicalized grammars: Appli- 
cation to tree adjoining grammars. In Vargha, D. 
(Ed.), Proceedings of the 12th International Confer- 
ence on Computational Linguistics (COLING), Vol. 2, 
pp. 578-583, Budapest. John von Neumann Society 
for Computer Science. 
Schaeffer, J. ( 1997). One Jump Ahead: Challeng- 
ing Hurnan Supremacy in Checkers. Springer-Verlag, 
Berlin. 
Schank, R. C, and Abelson, R. P. (1977). Scripts, 
Plans, Goals, and Understanding. Lawrence Erlbaum 
Associates, Potomac, Maryland. 
Schank, R. C. and Riesbeck, C. (1981). Inside Com- 
puter Understanding: Five Programs Plus Miniatures. 
Lawrence Erlbaum Associates, Potomac, Maryland. 
Schapire, R. E. (1999). Theoretical views of boost- 
ing and applications. In Algorithmic Learning The- 
ory: Proceedings of the IOth Intenzational Conference 
(ALT'99j, pp. 13-25. Springer-Verlag, Berlin. 
Schapire, R. E,. (1990). The strength of weak learn- 
ability. Machine Learning, 5(2), 197-227. 
Schmolze, J. G. and Lipkis, T. A. (1983). Classi- 
fication in the KL-ONE representation system. In 
Proceedings ofthe Eighth International Joint Confer- 
ence on Artificial. Intelligence (IJCAI-83), pp. 33& 
332, Karlsruhe. Germany. Morgan Kaufmann. 
Schofield, P. D. A. (1967). Complete solution of 
the eight puzzle. In Dale, E. and Michie, D. (Eds.), 
Machine Intelligence 2, pp. 125-133. Elsevier/North- 
Holland, Amsterdam, London, New York. 
Scholkalpf, B. and Smola, A. J. (2002). Learning with 
Kernels. MIT F'ress, Cambridge, Massachusetts. 
Schoning, T. (1999). A probabilistic algorithm for 
k-SAT and constraint satisfaction problems. In 40th 
Annual Symposium on Foundations of Computer Sci- 
ence, pp. 410-414, New York. IEEE Computer Soci- 
ety Press. 
Schoppers, M. J. (1987). Universal plans for reactive 
robots in unpredictable environments. In Proceedings 
of the Tenth international Joint Conference on Arti- 
$cia1 Intelligence (IJCAI-87), pp. 1039-1046, Milan. 
Morgan Kaufmann. 
Schoppers, M. J. (1989). In defense of reaction plans 
as caches. A1 Magazine, 10(4), 5 1-60. 
Schroder, E. (1877). Der Operationskreis des 
Logikkalkiils. B. G. Teubner, Leipzig. 
Schultz, W., Dayan, P., and Montague, P. R. (1997). 
A neural substrate of prediction and reward. Science, 
275, 1593. 
Schiitze, 11. (1995). Ambiguity in Language Learning: 
Computational and Cognitive Models. Ph.D. thesis, 
Stanford TJniversity. Also published by CSLI Press, 
1997. 
Schwartz, J. T., Scharir, M., and Hopcroft, J. (1987). 
Planning, Geometry and Complexity of Robot Motion. 
Ablex Publishing Corporation, Norwood, NJ.

## [trang 1063]

Bibliography 
Schwartz, S. P. (Ed.). (1977). Naming, Necessity, and 
Natural Kinds. Cornell University Press, Ithaca, New 
York. 
Scott, D. and Krauss, P. (1966). Assigning probabil- 
ities to logical formulas. In Hintikka, J. and Suppes, 
P. (Eds.), Aspects of Inductive Logic. North-Holland, 
Amsterdam. 
Scriven, M. (1953). The mechanical concept of mind. 
Mind, 62,230-240. 
Searle, J. R. (1969). Speech Acts: An Essay in the 
Philosophy of Language. Cambridge University Press, 
Cambridge, UK. 
Searle, J. R. (1980). Minds, brains, and programs. Be- 
havioral and Brain Sciences, 3,417-457. 
Searle, J. R. (1984). Minds, Brains and Science. Har- 
vard University Press, Cambridge, Massachusetts. 
Searle, J. R. (1990). Is the brain's mind a computer 
program?. Scientijc American, 262,26-3 I. 
Searle, J. R. (1992). The Rediscovery of the Mind. 
MIT Press, Cambridge, Massachusetts. 
Selman, B., Kautz, H., and Cohen, B. (1996). Lo- 
cal search strategies for satisfiability testing. In DI- 
MACS Series in Discrete Mathematics and Theoretical 
Computer Science, Volume 26, pp. 521-532. American 
Mathematical Society, Providence, Rhode Island. 
Selman, B. and Levesque, H. J. (1993). The com- 
plexity of path-based defeasible inheritance. ArtiJicial 
Intelligence, 62(2), 303-339. 
Selman, B., Levesque, H. J., and Mitchell, D. (1992). 
A new method for solving hard satisfiability problems. 
In Proceedings of the Tenth National Conference on 
Art$cial Intelligence 
 (MI-92), pp. 440-446, San 
Jose. AAAI Press. 
Shachter, R. D. (1986). Evaluating influence dia- 
grams. Operations Research, 34, 871-882. 
Shachter, R. D. (1998). Bayes-ball: The rational 
pastime (for determining irrelevance and requisite in- 
formation in belief networks and influence diagrams). 
In Uncertainty in Artificial Intelligence: Proceedings 
of the Fourteenth Conference, pp. 480-487, Madison, 
Wisconsin. Morgan Kaufmann. 
Shachter, R. D., D'Ambrosio, B., and Del Favero, 
B. A. (1990). Symbolic probabilistic inference in be- 
lief networks. In Proceedings of the Eighth National 
Conference on ArtiJicial Intelligence (AAAI-90), pp. 
126-131, Boston. MIT Press. 
Shachter, R. D. and Kenley, C. R. (1989). Gaussian 
influence diagrams. Management Science, 35(5), 527- 
550. 
Shachter, R. D. and Peot, M. (1989). Simulation ap- 
proaches to general probabilistic inference on belief 
networks. In Proceedings of the Fifth Conference on 
Uncertainty in ArtiJicial Intelligence (UAI-89), Wind- 
sor, Ontario. Morgan Kaufmann. 
Shafer, G. (1976). A Mathematical Theory of Evi- 
dence. Princeton University Press, Princeton, New Jer- 
sey. 
Shafer, G. and Pearl, J. (Eds.). (1990). Readings in 
Uncertain Reasoning. Morgan Kaufmann, San Mateo, 
California. 
Shahookar, K. and Mazumder, P. (1991). VLSI cell 
placement techniques. Computing Surveys, 23(2), 
143-220. 
Shanahan, M. (1997). Solving the Frame Problem. 
MIT Press, Cambridge, Massachusetts. 
Shanahan, M. (1999). The event calculus explained. 
In Wooldridge, M. J. and Veloso, M. (Eds.), Art$- 
cia1 Intelligence Today, pp. 409-430. Springer-Verlag, 
Berlin. 
Shankar, N. (1986). Proof-Checking Metamathemat- 
ics. Ph.D. thesis, Computer Science Department, Uni- 
versity of Texas at Austin. 
Shannon, C. E. and Weaver, W. (1949). The Mathe- 
matical Theory of Communication. University of Illi- 
nois Press, Urbana, Illinois. 
Shannon, C. E. (1950). Programming a computer for 
playing chess. Philosophical Magazine, 41(4), 256- 
275. 
Shapiro, E. (1981). An algorithm that infers theories 
from facts. In Proceedings of the Seventh International 
Joint Conference on ArtiJicial Intelligeizce (IJCAI-81), 
p. 1064, Vancouver, British Columbia. Morgan Kauf- 
mann. 
Shapiro, S. C. (Ed.). (1992). Encyclopedia of Art$- 
cial Intelligence (second edition). Wiley, New York. 
Shapley, S. (1953). Stochastic games. In Proceed- 
ings of the National Academy of Sciences, Vol. 39, pp. 
1095-1 100. 
Shavlik, J. and Dietterich, T. (Eds.). (1990). Readings 
in Machine Learning. Morgan Kaufmann, San Mateo, 
California. 
Shelley, M. (1818). Frankenstein: ol; the Modem 
Prometheus. Pickering and Chatto. 
Shenoy, P. P. (1989). A valuation-based language for 
expert systems. International Journal of Approximate 
Reasoning, 3(5), 383-41 1. 
Shi, J. and Malik, J. (2000). Normalized cuts and im- 
age segmentation. IEEE Transactions on Pattern Anal- 
ysis and Machine Intelligence (PAMI), 22(8), 888- 
905.

## [trang 1064]

Bibliography 
Shoham, Y. (1987). Temporal logics in AI: Semantical 
and ontological considerations. Artgcial Intelligence, 
33(1), 89-104. 
Shoham, Y. (1993). Agent-oriented programming. Ar- 
tijicial Intelligence, 60(1), 51-92. 
Shoham, Y. (1994). ArtiJicial Intelligence Techniques 
in Prolog. Morgan Kaufmann, San Mateo, California. 
Shortliffe, E. H. (1976). Computer-Based Medical 
Consultations: MYCIN. 
ElsevierDTorth-Holland, Am- 
sterdam, London, New York. 
Shwe, M. and Cooper, G. (1991). An empirical analy- 
sis of likelihood-weighting simulation on a large, mul- 
tiply connected medical belief network. Computers 
and Biomedical Research, 1991(5), 453-475. 
Siekmann, J. and Wrightson, G. (Eds.). (1983). Au- 
tomation of Reasoning. Springer-Verlag, Berlin. 
Sietsma, J. and Dow, R. J. F. (1988). Neural net 
pruning-why and how. In IEEE International Con- 
ference on Neural Networks, pp. 325-333, San Diego. 
IEEE. 
Siklossy, L. and Dreussi, J. (1973). An efficient 
robot planner which generates its own procedures. In 
Proceedings of the Third International Joint Confer- 
ence on ArtGcial Intelligence (IJCAI-73), pp. 423- 
430, Stanford, California. IJCAII. 
Silverstein, C., Henzinger, M., Marais, H., and 
Moricz, M. (1998). Analysis of a very large altavista 
query log. Tech. rep. 1998-014, Digital Systems Re- 
search Center. 
Simmons, R. and Koenig, S. (1995). Probabilistic 
robot navigation in partially observable environments. 
In Proceedings of ZJCAl-95, pp. 1080-1087, Montreal, 
Canada. IJCAI, Inc. 
Simmons, R. and Slocum, J. (1972). Generating en- 
glish discourse from semantic networks. ~ommunica- 
tions of the ACM, 15(10), 891-905. 
Simon, H. A. (1947). Administrative behavior. 
Macmillan, New York. 
Simon, H. A. (1957). Models of Man: Social and Ra- 
tional. John Wiley, New York. 
Simon, H. A. (1963). Experiments with a heuristic 
compiler. Journal of the Association for Computing 
Machinery, 10,493-506. 
Simon, H. A. (1981). The Sciences of the Artifi- 
cial (second edition). MIT Press, Cambridge, Mas- 
sachusetts. 
Simon, H. A. (1982). Models of Bounded Rationality, 
Volume 1. The MIT Press, Cambridge, Massachusetts. 
Simon, H. A. and Newell, A. (1958). Heuristic prob- 
lem solving: The next advance in operations research. 
Operations Research, 6, 1-10. 
Simon, H. A. a.nd Newell, A. (1961). Computer simu- 
lation of human thinking and problem solving. Data- 
mation, 
June/July, 35-37. 
Simon, J. C. and Dubois, 0. (1989). Number of 
solutions to satisfiability instances-applications to 
knowledge bases. Int. J. Pattern Recognition and Arti- 
ficial Intelligence, 3,53-65. 
Sirovitch, L. and Kirby, M. (1987). Low-dimensional 
procedure for the characterization of human faces. 
Journal of the Optical Society of America A, 2, 586- 
591. 
Skinner, B. F. (1953). Science and Human Behavior. 
Macmillan, London. 
Skolem, T. (1920). Logisch-kombinatorische Unter- 
suchungen iiber die Erftillbarkeit oder Beweisbarkeit 
mathematischer Satze nebst einem Theoreme uber 
die dichlte Mengen. Videnskapsselskapets skrife~ I. 
Matematisk-natuwidenskubelig klasse, 4. 
Skolem, T. (1928). ~ber die mathematische Logik. 
Norsk matematisk tidsskrift, 10, 125-1 42. 
Slagle, J. R. (1'963a). A heuristic program that solves 
symbolic integration problems in freshman calculus. 
Journal of the Association for Computing Machinery, 
1 O(4). 
Slagle, J. R. (1963b). Game trees, m & n minimax- 
ing, and the m & n alpha-beta procedure. Artificial 
intelligence group report 3, University of California, 
Lawrence Radiation Laboratory, Livermore, Califor- 
nia. 
Slagle, J. R. and Dixon, J. K. (1969). Experiments 
with sorne programs that search game trees. Journal 
of the Association for Computing Machinery, 16(2), 
189-207. 
Slate, Dl. J. and Atkin, L. R. (1977). CHESS 4.5- 
Northwestern University chess program. In Frey, P. W. 
(Ed.), Chess Skill in Man and Machine, pp. 82-1 18. 
Springer-Verlag, Berlin. 
Slater, E. (1950). Statistics for the chess computer and 
the factor of mobility. In Symposium on Information 
Theory, lpp. 150-152, London. Ministry of Supply. 
Sleator, D. and Temperley, D. (1993). Parsing En- 
glish with a link grammar. In Third Annual Workshop 
on Parsing technologies. 
Sloman, A. (1978). The Computer Revolution in Phi- 
losophy. Harvester Press, Hassocks, Sussex, UK. 
Smallwood, R. D. and Sondik, E. J. (1973). The opti- 
mal control of partially observable Markov processes 
over a finite horizon. Operations Research, 21, 1071- 
1088.

## [trang 1065]

Bibliography 
Smith, D. E., Genesereth, M. R., and Ginsberg, M. L. 
(1986). Controlling recursive inference. Artificial In- 
telligence, 30(3), 343-389. 
Smith, D. R. (1990). KIDS: a semiautomatic program 
development system. IEEE Transactions on software 
Engineering, 16(9), 1024-1043. 
Smith, D. R. (1996). Machine support for software 
development. In Proceedings of the 18th International 
Conference on Software Engineering, pp. 167-168, 
Berlin. IEEE Computer Society Press. 
Smith, D. E. and Weld, D. S. (1998). Conformant 
Graphplan. In Proceedings of the Fijieenth National 
Conference on Artificial Intelligence (AAAI-98), pp. 
889-896, Madison, Wisconsin. AAAI Press. 
Smith, J. Q. (1988). Decision Analysis. Chapman and 
Hall, London. 
Smith, J. M. and Szathmw, E. (1999). The Origins of 
Life: From the Birth of Life to the Origin of Language. 
Oxford University Press, Oxford, UK. 
Smith, R. C. and Cheeseman, P. (1986). On the repre- 
sentation and estimation of spatial uncertainty. Inter- 
national Journal of Robotics Research, 5(4), 56-68. 
Smith, S. J. J., Nau, D. S., and Throop, T. A. 
(1998). Success in spades: Using ai planning tech- 
niques to win the world championship of computer 
bridge. In Proceedings of the Fifteenth National Con- 
ference on Artificial Intelligence (AAAI-98), pp. 1079- 
1086, Madison, Wisconsin. AAAI Press. 
Smolensky, P. (1988). On the proper treatment of con- 
nectionism. Behavioral and Brain Sciences, 2, 1-74. 
Smyth, P., Heckerman, D., and Jordan, M. I. 
(1997). Probabilistic independence networks for hid- 
den Markov probability models. Neural Computation, 
9(2), 227-269. 
Soderland, S. and Weld, D. S. (1991). Evaluating non- 
linear planning. Technical report TR-91-02-03, Uni- 
versity of Washington Department of Computer Sci- 
ence and Engineering, Seattle, Washington. 
Solomonoff, R. J. (1964). A formal theory of inductive 
inference. Information and Control, 7, 1-22,224-254. 
Sondik, E. J. (1971). The Optimal Control of Partially 
Observable Markov Decision Processes. Ph.D. thesis, 
Stanford University, Stanford, California. 
Sosic, R. and Gu, J. (1994). Efficient local search with 
conflict minimization: A case study of the n-queens 
problem. IEEE Transactions on Knowledge and Data 
Engineering, 6(5), 66 1-668. 
Sowa, J. (1999). Knowledge Representation: Logi- 
cal, Philosophical, and Computational Foundations. 
Blackwell, Oxford, UK. 
Spiegelhalter, D. J. (1986). Probabilistic reasoning in 
predictive expert systems. In Kanal, L. N. and Lem- 
mer, J. F. (Eds.), Uncertainty in Artificial Intelligence, 
pp. 47-67. 
ElsevierINorth-Holland, Amsterdam, Lon- 
don, New York. 
Spiegelhalter, D. J., Dawid, P., Lauritzen, S., and 
Cowell, R. (1993). Bayesian analysis in expert sys- 
tems. Statistical Science, 8, 219-282. 
Spielberg, S. (2001). AI. movie. 
Spirtes, P., Glymour, C., and Scheines, R. (1993). 
Causation, prediction, and search. Springer-Verlag, 
Berlin. 
Springsteen, B. (1992). 57 channels (and nothin' on). 
In Human Touch. Sony. 
Srinivasan, 
A,, Muggleton, S. H., King, R. D., and 
Sternberg, M. J. E. (1994). Mutagenesis: ILP ex- 
periments in a non-determinate biological domain. In 
Wrobel, S. (Ed.), Proceedings of the 4th International 
Workshop on Inductive Logic Programming, Vol. 237, 
pp. 217-232. Gesellschaft fiir Mathematik und Daten- 
verarbeitung MBH. 
Srivas, M. and Bickford, M. (1990). Formal verifi- 
cation of a pipelined microprocessor. IEEE Sojhvare, 
7(5), 52-64. 
Stallman, R. M. and Sussman, G. J. (1977). Forward 
reasoning and dependency-directed backtracking in a 
system for computer-aided circuit analysis. Artijicial 
Intelligence, 9(2), 135-196. 
Stanfdl, C. and Waltz, D. (1986). Toward memory- 
based reasoning. Communications of the Association 
for Computing Machinery, 29(12), 121 3-1228. 
Stefik, M. (1995). Introduction to Knowledge Systems. 
Morgan Kaufmann, San Mateo, California. 
Stein, L. A. (2002). Interactive Programming in Java 
(pre-publication draft). Morgan Kaufmann, San Ma- 
teo, California. 
Steinbach, M., Karypis, G., and Kumar, V. (2000). 
A comparison of document clustering techniques. In 
KDD Workshop on Text Mining, pp. 109-110. ACM 
Press. 
Stevens, K. A. (1981). The information content of tex- 
ture gradients. Biological Cybernetics, 42,95-105. 
Stickel, M. E. (1985). Automated deduction by the- 
ory resolution. Journal of Automated Reasoning, 1(4), 
333-355. 
Stickel, M. E. (1988). A Prolog Technology Theorem 
Prover: implementation by an extended Prolog com- 
piler. Journal of Automated Reasoning, 4, 353-380. 
Stiller, L. B. (1992). KQNKRR. ICCA Journal, 15(1), 
16-18.

## [trang 1066]

Bibliography 
Stillings, N. 
A,, Weisler, S., Feinstein, M. H., Garfield, 
J. L., and Rissland, E. L. (1995). Cognitive Science: 
An Introduction (second edition). MIT Press, Cam- 
bridge, Massachusetts. 
Stockman, G. (1979). A minimax algorithm better 
than alpha-beta?. ArtiJicial Intelligence, 12(2), 179- 
196. 
Stolcke, A. and Omohundro, S. (1994). Inducing 
probabilistic grammars by Bayesian model merging.. 
In Proceedings of the Second International Collo- 
quium on Grammatical Inference and Applications 
(ICGI-94), pp. 106-118, Alicante, Spain. Springer- 
Verlag. 
Stone, P. (2000). Layered Learning in Multi-Agent 
Systems: A Winning Approach to Robotic Soccer. MIT 
Press, Cambridge, Massachusetts. 
Strachey, C. (1952). Logical or non-mathematical 
programmes. In Proceedings of the Association for 
Computing Machinery (ACM), pp. 46-49, Toronto, 
Canada. 
Subramanian, D. (1993). Artificial intelligence and 
conceptual design. In Proceedings of the Thirteenth 
International Joint Conference on Artijicial Intelli- 
gence (IJCAI-93), pp. 800-809, Chambery, France. 
Morgan Kaufmann. 
Subramanian, D. and Feldman, R. (1990). The util- 
ity of EBL in recursive dornain theories. In Proceed- 
ings of the Eighth National Conference on Art$cial 
Intelligence (AAAI-90), Vol. 2, pp. 942-949, Boston. 
MIT Press. 
Subramanian, D. and Wang, E. (1994). Constraint- 
based kinematic synthesis. In Proceedings of the In- 
ternational Conference on Qualitative Reasoning, pp. 
228-239. AAAI Press. 
Sugihara, K. (1984). A necessary and sufficient con- 
dition for a picture to represent a polyhedral scene. 
IEEE Transactions on Pattern Analysis and Machine 
Intelligence (PAMI), 6(5), 578-586. 
Sussman, 6. J. (1975). A Computer Model of Skill Ac- 
quisition. 
 ElsevierINorth-Holland, Amsterdam, Lon- 
don, New York. 
Sussman, 6. J. and Winograd, T. (1970). MICRO- 
PLANNER Reference Manual. Ai memo 203, MIT 
A1 L,ab, Cambridge, Massachusetts. 
Sutherland, 1. (1963). Sketchpad: A man-machine 
graphical communication system. In Proceedings of 
the Spring Joint Computer Conference, pp. 329-346. 
IFIPS. 
Sutton, R. S. (1988). Learning to predict by the meth- 
ods of temporal differences. Machine Learning, 3, 9- 
44. 
Sutton, R. S., McAllester, D. 
 A,, Singh, S. P., and 
Mansour, Y. (2000). Policy gradient methods for re- 
inforcement learning with function approximation. In 
Solla, S. A., L,een, T. K., and Miiller, K.-R. (Eds.), 
Advances in Neural Information Processing Systems 
12, pp. 1057-1063. MIT Press, Cambridge, Mas- 
sachuset~s. 
Sutton, R. S. (1990). Integrated architectures for 
learning, planning, and reacting based on approximat- 
ing dynamic programming. In Machine Learning: 
Proceedings of the Seventh International Conference, 
pp. 216--224, Austin, Texas. Morgan Kaufmann. 
Sutton, R. S. and Barto, A. G. (1998). Reinforcement 
Learning: An .Introduction. MIT Press, Cambridge, 
Massachusetts. 
Swade, D. D. (1993). Redeeming Charles Babbage's 
mechanical computer. ScientiJic American, 268(2), 
86-91. 
Swerling, P. (1959). First order error propagation in 
a stagewise smoothing procedure for satellite observa- 
tions. Journal of Astronautical Sciences, 6,4652. 
Swift, lr. and Warren, D. S. (1994). Analysis of 
SLG-WAM evaluation of definite programs. In Logic 
Programming. Proceedings of the 1994 International 
Symposium, pp 219-235, Ithaca, NY. MIT Press. 
Syrjanen, T. (2000). Lparse 1.0 user's manual. 
http://sa1turn.tcs.hut.fi/Software/smode1s. 
Tadepalli, P. (1993). Learning from queries and ex- 
amples with tree-structured bias. In Proceedings of the 
Tenth International Conference on Machine Learning, 
pp. 322-329, Arnherst, Massachusetts. Morgan Kauf- 
mann. 
Tait, P. (3. (1880). Note on the theory of the "15 puz- 
zle". Proceedings of the Royal Society of Edinburgh, 
10,664465. 
Tamaki, H. ancl Sato, T. (1986). OLD resolution with 
tabulatiosn. In Tliird International Conference on Logic 
Program!rning, pp. 84-98, London. Springer-Verlag. 
Tambe, M., Newell, A., and Rosenbloom, P. S. (1990). 
The problem of expensive chunks and its solution by 
restrictinlg expressiveness. Machine Learning, 5,299- 
348. 
Tarjan, R. E. (1983). Data Structures and Network 
Algorithms. CBMS-NSF Regional Conference Series 
in Applied Mathematics. SIAM (Society for Industrial 
and Applied Mathematics, Philadelphia. 
Tarski, A. (1935). Die Wahrheitsbegriff in den formal- 
isierten Sprachen. Studia Philosophica, I, 261-405. 
Tarski, A. (1956). Jhgic, Semantics, Metamathemat- 
ics: Papers from 1923 to 1938. Oxford University 
Press, Oxford, UK.

## [trang 1067]

Bibliography 
Tash, J. K. and Russell, S. J. (1994). Control strategies 
for a stochastic planner. In Proceedings of the Twelfth 
National Conference on Artificial Intelligence (AAAI- 
94), pp. 1079-1085, Seattle. AAAI Press. 
Tate, A. (1975a). Interacting goals and their use. In 
Proceedings of the Fourth International Joint Confer- 
ence on Artificial Intelligence (IJCAI-75), pp. 215- 
21 8, Tbilisi, Georgia. IJCAII. 
Tate, A. (1975b). Using Goal Structure to Direct 
Search in a Problem Solver. Ph.D. thesis, University 
of Edinburgh, Edinburgh, Scotland. 
Tate, A. (1977). Generating project networks. In Pro- 
ceedings of the Fifth International Joint Conference on 
Artz3cial Intelligence (IJCAI-77), pp. 888-893, Cam- 
bridge, Massachusetts. IJCAII. 
Tate, A. and Whiter, A. M. (1984). Planning with 
multiple resource constraints and an application to a 
naval planning problem. In Proceedings of the First 
Conference on AI Applications, pp. 410-416, Denver, 
Colorado. 
Tatman, J. A. and Shachter, R. D. (1990). Dynamic 
programming and influence diagrams. IEEE Transac- 
tions on Systems, Man and Cybernetics, 20(2), 365- 
379. 
Tesauro, G. (1989). Neurogammon wins computer 
olympiad. Neural Computation, 1(3), 321-323. 
Tesauro, G. (1992). Practical issues in temporal dif- 
ference learning. Machine Learning, 8(3-4), 257-277. 
Tesauro, G. (1995). Temporal difference learning and 
TD-Gammon. Communications of the Association for 
Computing Machinery, 38(3), 58-68. 
Tesauro, G. and Sejnowski, T. (1989). A parallel net- 
work that learns to play backgammon. Artificial Intel- 
ligence, 39(3), 357-390. 
Thagard, P. (1996). Mind: Introduction to Cognitive 
Science. MIT Press, Cambridge, Massachusetts. 
Thaler, R. (1992). The Winner's Curse: Paradoxes 
and Anomalies of Economic Life. Princeton Univer- 
sity Press, Princeton, New Jersey. 
Thielscher, M. (1999). From situation calculus to 
fluent calculus: State update axioms as a solution to 
the inferential frame problem. Artz3cial Intelligence, 
1 Il(1-2), 277-299. 
Thomason, R. H. (Ed.). (1974). Formal Philosophy: 
Selected Papers of Richard Montague. Yale University 
Press, New Haven, Connecticut. 
Thompson, D. W. (1917). On Growth and Form. 
Cambridge University Press, Cambridge, UK. 
Thrun, S. (2000). Towards programming tools for 
robots that integrate probabilistic computation and 
learning. In Proceedings of the IEEE International 
Conference on Robotics and Automation (ICUA), San 
Francisco, CA. IEEE. 
Thrun, S. (2002). Robotic mapping: A survey. In 
Lakemeyer, G. and Nebel, B. (Eds.), Exploring Artifi- 
cial Intelligence in the New Millenium. Morgan Kauf- 
mann. to appear. 
Titterington, D. M., Smith, A. F. M., and Makov, 
U. E. (1985). Statistical analysis ofjnite mixture dis- 
tributions. Wiley, New York. 
Toffler, A. (1970). Future Shock. Bantam. 
Tomasi, C. and Kanade, T. (1992). Shape and motion 
from image streams under orthography: A factoriza- 
tion method. International Journal of Computer Vi- 
sion, 9, 137-154. 
Touretzky, D. S. (1986). The Mathematics of Inher- 
itance Systems. Pitman and Morgan Kaufmann, Lon- 
don and San Mateo, California. 
Trucco, E. and Verri, A. (1998). Introductory Tech- 
niques for 3-0 Computer Vision. Prentice Hall, Upper 
Saddle River, New Jersey. 
Tsang, E. (1993). Foundations of Constraint Satisfac- 
tion. Academic Press, New York. 
Tsitsiklis, J. N. and Van Roy, B. (1997). An analy- 
sis of temporal-difference learning with function ap- 
proximation. IEEE Transactions on Automatic Con- 
trol, 42(5), 674-690. 
Turner, K. and Wolpert, D. (2000). Collective intel- 
ligence and braess' paradox. In Proceedings of the 
AAAI/IAAI, pp. 104-109. 
Turcotte, M., Muggleton, S. H., and Sternberg, M. 
J. E. (2001). Automated discovery of structural signa- 
tures of protein fold and function. Journal of Molecu- 
lar Biology, 306,591405. 
Turing, A. (1936). On computable numbers, with an 
application to the Entscheidungsproblem. Proceedings 
of the London Mathematical Society, 2nd series, 42, 
230-265. 
Turing, A. (1948). Intelligent machinery. Tech. 
rep., National Physical Laboratory. reprinted in (Ince, 
1992). 
Turing, A. (1950). Computing machinery and intelli- 
gence. Mind, 59,433-460. 
Turing, A., Strachey, C., Bates, M. A., and Bowden, 
B. V. (1953). Digital computers applied to games. In 
Bowden, B. V. (Ed.), Faster than Thought, pp. 286- 
3 10. Pitman, London. 
Turtle, H. R. and Croft, W. B. (1992). A comparison 
of text retrieval models. The Computer Journal, 35(1), 
279-289.

## [trang 1068]

Bibliography 
Tversky, A. and Kahneman, D. (1982). Causal 
schemata in judgements under uncertainty. In Kahne- 
man, D., Slovic, P., and Tversky, A. (Eds.), Judgement 
Under Uncertainty: Heuristics and Biases. Cambridge 
University Press, Cambridge, UK. 
Ullman, J. D. (1985). Implementation of logical 
query languages for databases. ACM Transactions on 
Database Systems, 10(3), 289-321. 
Ullman, J. D. (1989). Principles of Database and 
Knowledge-Base Bystems. Computer Science Press, 
Rockville, Maryland. 
Ullman, S. (1979). The Interpretation of Msual Mo- 
tion. MIT Press, Cambridge, Massachusetts. 
Vaessens, R. J. M., Aarts, E. H. I., and Lenstra, J. K. 
(1996). Job shop scheduling by local search. IN- 
FORMS J. on Computing, 8, 302-1 17. 
Valiant, L. (1984). A theory of the learnable. Commu- 
nications of the Association for Computing Machin- 
ery, 27,1134-1142. 
van Benthem, J. (1983). The Logic of Time. D. Reidel, 
Dordrecht, Netherlands. 
Van Emden, M. H. and Kowalski, R. (1976). The se- 
mantics of predicate logic as a programming language. 
Journal of the Association for Computing Machinery, 
23(4), 733-742. 
van Harmelen, F. and Bundy, A. (1988). Explanation- 
based generalisation = partial evaluation. ArtiJicial In- 
telligence, 36(3), 401-412. 
van Heijenoort, J. (Ed.). (1967). From Frege to Godel: 
A Source Book in Mathematical Logic, 1879-1931. 
Harvard University Press, Cambridge, Massachusetts. 
Van Hentenryck, P., Saraswat, V., and Deville, Y. 
(1998). Design, implementation, and evaluation of the 
constraint language cc(fd). Journal of Logic Program- 
ming, 37(1-3), 139-164. 
van Nunen, J. A. E. E. (1976). A set of successive 
approximation methods for discounted Markovian de- 
cision problems. Zeitschrift fur Operations Research, 
Serie A, 20(5), 203-208. 
van Roy, B. (1998). Learning and valuefunction ap- 
proximation in complex decision processes. Ph.D. the- 
sis, Laboratory for Information and Decision Systems, 
MIT, Cambridge, Massachusetts. 
Van Roy, P. L. (1990). Can logic programming ex- 
ecute as fast as imperative programming?. Report 
UCBICSD 901600, Computer Science Division, Uni- 
versity of California, Berkeley, California. 
Vapnik, V. N. (1998). Statistical Learning Theory. 
Wiley, New York. 
Vapnik, V. N. and Chervonenkis, A. Y. (197 1). On the 
uniform convergence of relative frequencies of events 
to their probabilities. Theory of Probability and Its 
Applications, 16,264-280. 
Varian, H. R. (1995). Economic mechanism design 
for corriputeriz,ed agents. In USENIX Workshop on 
Electronic Commerce, pp. 13-2 1. 
Veloso, M. ancl Carbonell, J. G. (1993). Derivational 
analogy in PRODIGY: Automating case acquisition, 
storage, and utilization. Machine Learning, 10, 249- 
278. 
Vere, S. A. (1983). Planning in time: Windows and 
durations for activities and goals. IEEE Transactions 
on Pattern Analysis and Machine Intelligence (PAMI), 
5,246-267. 
Vinge, 'V. (1993). The coming technological singular- 
ity: Hovv to survive in the post-human era. In VISION- 
21 Symposium. NASA Lewis Research Center and the 
Ohio Aerospace Institute. 
Viola, P. and Jones, M. (2002). Robust real-time object 
detection. International Journal of Computer Vision, 
in press. 
von Mises, R. (1928). Wahrscheinlichkeit, Statistik 
und Wahrheit. I. Springer, Berlin. 
von Neumann, J. (1928). Zur Theorie der 
Gesellschaftss~~iele. Mathematische Annalen, 
1 OO(295-320). 
won Neninann, J. and Morgenstern, 0. (1944). The- 
ory of Games and Economic Behavior (first edition). 
Princetomn University Press, Princeton, New Jersey. 
von Winterfeldt, D. and Edwards, W. (1986). Deci- 
sion Analysis 
 and Behavioral Research. Cambridge 
University Press, Cambridge, UK. 
Voorhees, E. hd. (1993). Using WordNet to disam- 
biguate word senses for text retrieval. In Sixteenth 
Annual International ACM SIGIR Conference on Re- 
search and Development in Information Retrieval, pp. 
171-80, Pittsburgh. Association for Computing Ma- 
chinery. 
Vossen, T., Ball, M., Lotem, A., and Nau, D. S. (2001). 
Applying integer programming to ai planning. Knowl- 
edge Engineering Review, 16, 85-100. 
WaibeH, A. and Lee, K.-F. (1990). Readings in Speech 
Recognilion. Morgan Kaufmann, San Mateo, Califor- 
nia. 
Waldinger, R. (1975). Achieving several goals simul- 
taneously. In Elcock, E. W. and Michie, D. (Eds.), 
Machine Intelligence 8, pp. 94-138. Ellis Horwood, 
Chichester, England. 
Waltz, D. (1975). Understanding line drawings of 
scenes with shadows. In Winston, P. H. (Ed.), The 
Psychology of Computer Vision. McGraw-Hill, New 
York.

## [trang 1069]

Bibliography 
Wanner, E. (1974). On remembering, forgetting and 
understanding sentences. Mouton, The Hague and 
Paris. 
Warren, D. H. D. (1974). WARPLAN: A System 
for Generating Plans. Department of Computational 
Logic Memo 76, University of Edinburgh, Edinburgh, 
Scotland. 
Warren, D. H. D. (1976). Generating conditional 
plans and programs. In Proceedings of the AISB Sum- 
mer Conference, pp. 344-354. 
Warren, D. H. D. (1983). An abstract Prolog instruc- 
tion set. Technical note 309, SRI International, Menlo 
Park, California. 
Warren, D. H. D., Pereira, L. M., and Pereira, F. 
(1977). PROLOG: The language and its implemen- 
tation compared with LISP. SIGPLAN Notices, 12(8), 
109-115. 
Watkins, C. J. (1989). Models of Delayed Reinforce- 
ment Learning. Ph.D. thesis, Psychology Department, 
Cambridge University, Cambridge, UK. 
Watson, J. D. and Crick, F. H. C. (1953). A structure 
for deoxyribose nucleic acid. Nature, 171,737. 
Webber, B. L. (1983). So what can we talk about 
now?. In Brady, M. and Benvick, R. (Eds.), Compu- 
tational Models of Discourse. MIT Press, Cambridge, 
Massachusetts. 
Webber, B. L. (1988). Tense as discourse amphora. 
Computational Linguistics, I4(2), 61-73. 
Webber, B. L. andNilsson, N. J. (Eds.). (1981). Read- 
ings in Artzjicial intelligence. Morgan Kaufmann, San 
Mateo, California. 
Weidenbach, C. (2001). SPASS: Combining super- 
position, sorts and splitting. In Robinson, A. and 
Voronkov, A. (Eds.), Handbook of Automated Reasoiz- 
ing. mit, mit-ad. 
Weiss, G. (1999). Multiagent systems. MIT Press, 
Cambridge, Massachusetts. 
Weiss, S. and Kulikowski, C. A. (1991). Computer 
Systems That Learn: ClassiJication and Prediction 
Methods from Statistics, Neural Nets, Machine Leam- 
ing, and Expert Systems. Morgan Kaufmann, San Ma- 
teo, California. 
Weizenbaum, J. (1976). Computer Power and Hunlan 
Reason. W. H. Freeman, New York. 
Weld, D. S. (1994). An introduction to least commit- 
ment planning. AI Magazine, 15(4), 27-61. 
Weld, D. S. (1999). Recent advances in ai planning. 
A1 Magazine, 20(2), 93-122. 
Weld, D. S., Anderson, C. R., and Smith, D. E. (1998). 
Extending graphplan to handle uncertainty and sens- 
ing actions. In Proceedings of the Fifteenth National 
Conference on Artijicial Intelligence (AAAI-98), pp. 
897-904, Madison, Wisconsin. AAAI Press. 
Weld, D. S. and de Kleer, J. (1990). Readings in Qual- 
itative Reasoning about Physical Systems. Morgan 
Kaufmann, San Mateo, California. 
Weld, D. S. and Etzioni, 0. (1994). The first law of 
robotics: A call to arms. In Proceedings of the TwelJcth 
National Conference on ArtiJicial Intelligence (AAAI- 
94), Seattle. AAAI Press. 
Wellman, M. P. (1985). Reasoning about preference 
models. Technical report 
 MITLCSITR-340, Labo- 
ratory for Computer Science, MIT, Cambridge, Mas- 
sachusetts. 
Wellman, M. P. (1988). Formulation of Tradeoffs 
in Planning under Uncertainty. Ph.D. thesis, Mas- 
sachusetts Institute of Technology, Cambridge, Mas- 
sachusetts. 
Wellman, M. P. (1990a). Fundamental concepts of 
qualitative probabilistic networks. Artijicial Intelli- 
gence, 44(3), 257-303. 
Wellman, M. P. (1990b). The STRIPS assumption 
for planning under uncertainty. In Proceedings of the 
Eighth National Conference on Art$cial Intelligence 
(AAAI-90), pp. 198-203, Boston. MIT Press. 
Wellman, M. P. (1995). The economic approach to ar- 
tificial intelligence. ACM Computing Surveys, 27(3), 
360-362. 
Wellman, M. P., Breese, J. S., and Goldman, R. 
(1992). From knowledge bases to decision models. 
Knowledge Engineering Review, 7(1), 35-53. 
Wellman, M. P. and Doyle, J. (1992). Modular utility 
representation for decision-theoretic planning. In Pro- 
ceedings, First International Conference on AI Plan- 
ning Systems, pp. 236-242, College Park, Maryland. 
Morgan Kaufmann. 
Werbos, P. (1974). Beyond Regression: New Tools for 
Prediction and Analysis in the Behavioral Sciences. 
Ph.D. thesis, Harvard University, Cambridge, Mas- 
sachusetts. 
Werbos, P. (1977). Advanced forecasting methods for 
global crisis warning and models of intelligence. Gen- 
eral Systems Yearbook, 22,25-38. 
Wesley, M. A. and Lozano-Perez, T. (1979). An al- 
gorithm for planning collision-free paths among poly- 
hedral objects. Communications of the ACM, 22(10), 
560-570. 
Wheatstone, C. (1838). On some remarkable, and 
hitherto unresolved, phenomena of binocular vision. 
Philosophical Transactions of the Royal Society of 
London, 2,371-394.

## [trang 1070]

Bibliography 1041 
Whitehead, A. N. (1911). An Introduction to Mathe- 
matics. Williams and Northgate, London. 
Whitehead, A. N. and Russell, B. (1910). Principia 
Mathematica. Cambridge University Press, Cam- 
bridge, UK. 
Whorf, B. (1956). Language, Thought, and Reality. 
MIT Press, Cambridge, Massachusetts. 
Widrow, B. (1962). Generalization and information 
storage in networks of adaline "neurons". In Yovits, 
M. C., Jacobi, G. T., and Goldstein, G. D. (Eds.), Self- 
Organizing Systems 1962, pp. 435-461, Chicago, Illi- 
nois. Spartan. 
Widrow, B. and Hoff, M. E. (1960). Adaptive 
switching circuits. In 1960 IRE WESCON Convention 
Record, pp. 96-104, New York. 
Wiener, N. (1942). The extrapolation, interpolation, 
and smoothing of stationary time series. Osrd 370, Re- 
port to the Services 19, Research Project DIC-6037, 
MIT, Cambridge, Massachusetts. 
Wiener, N. (1948). Cybernetics. Wiley, New York. 
Wilensky, R. (1978). Understanding goal-based sto- 
ries. Ph.D. thesis, Yale University, New Haven, Con- 
necticut. 
WiPensky, R. (1983). Planning and Understanding. 
Addison-Wesley, Reading, Massachusetts. 
Wilkins, D. E. (1980). Using patterns and plans in 
chess. Arti$cial Intelligence, 14(2), 165-203. 
Wilkins, D. E. (1988). Practical Planning: Extending 
the A1 Planning Paradigm. Morgan Kaufmann, San 
Mateo, California. 
Wilkins, D. E. (1990). Can A1 planners solve practi- 
cal problems?. Computational Intelligence, 6(4), 232- 
246. 
Wilkins, D. E., Myers, K. L., Lowrance, J. D., and 
Wesley, L. P. (1995). Planning and reacting in uncer- 
tain and dynamic environments. Journal of Experi- 
mental and Theoretical AI, 7(1), 197-227. 
Wilks, Y. (1975). An intelligent analyzer and un- 
derstander of English. Communications of the ACM, 
18(5), 264-274. 
Williams, R. J. (1992). Simple statistical gradient- 
following algorithms for connectionist reinforcement 
learning. Machine Learning. 8,229-256. 
Williams, R. J. and Baird, L. C. I. (1993). Tight per- 
formance bounds on greedy policies based on imper- 
fect value functions. Tech. rep. NU-CCS-93-14, Col- 
lege of Computer Science, Northeastern University, 
Boston. 
Wilson, R. A. and Keil, F. C. (Eds.). (1999). The MIT 
' 
Encyclopedia of the Cogrzitive Sciences. MIT Press, 
Cambridge, Massachusetts. 
Winograd, S. andcowan, J. D. (1963). Reliable Com- 
putatioi~ in the Presence of Noise. MIT Press, Cam- 
bridge, Massachusetts. 
Winograd, T. (1972). Understanding natural lan- 
guage. Cognitive Psychology, 3(1), 1-191. 
Winston, P. HI. (1970). Learning structural descrip- 
tions from examples. Technical report MAC-TR-76, 
Department of' Electrical Engineering and Computer 
Science, Massachusetts Institute of Technology, Cam- 
bridge, Massachusetts. 
Winston, P. H. (1992). Artijicial Intelligence (Third 
 edition)^. Addison-Wesley, Reading, Massachusetts. 
Wirth, R. and O'Rorke, P. (1991). Constraints on 
predicate invention. In Machine Learning: Proceed- 
ings of the Eighth International Workshop (ML-91), 
pp. 457461, Evanston, Illinois. Morgan Kaufmann. 
Witten, I. H. and Bell, T. C. (1991). The zero- 
frequency prolblem: Estimating the probabilities of 
novel events in adaptive text compression. IEEE 
Transactions on Information Theory, 37(4), 1085- 
1094. 
Witten, I. H., Moffat, A., and Bell, T. C. (1999). Man- 
aging Gigabytes: Compressing 
and Indexing Docu- 
ments 
 and Imizges (second edition). Morgan Kauf- 
mann, San Mai:eo, California. 
Wittgenstein, L. (1922). Tractatus Logico- 
Philoso,phicus (second edition). Routledge and Kegan 
Paul, London. Reprinted 1971, edited by D. F. Pears 
and B. F. McGuinness. This edition of the English 
translation also contains Wittgenstein's original Ger- 
man text on facing pages, as well as Bertrand Russell's 
introduction to the 1922 edition. 
Wittgenstein, IL. (1953). Philosophical Investigations. 
Macmillan, London. 
Wojciechowski, W. S. and Wojcik, A. S. (1983). Au- 
tomated design of multiple-valued logic circuits by au- 
tomated theorem proving techniques. IEEE Transac- 
tions on (Zomputers, C-32(9), 785-798. 
Wojcik, A. S. (1983). Formal design verification 
of digital systems. In ACM IEEE 20th Design Au- 
tomation Conference Proceedings, pp. 228-234, Mi- 
ami Beach, Florida. IEEE. 
Wood, IM. K. and Dantzig, G. B. (1949). Program- 
ming of interdependent activities. i. general discus- 
sion. Economei'rica, 17, 193-1 99. 
Woods, 
IN. A. (1973). Progress in natural language 
understanding: An application to lunar geology. In 
AFIPS Conference Proceedings, Vol. 42, pp. 441450.

## [trang 1071]

Bibliography 
Woods, W. A. (1975). What's in a link? Foun- 
dations for semantic networks. In Bobrow, D. G. 
and Collins, A. M. (Eds.), Representation and Un- 
derstanding: Studies in Cognitive Science, pp. 35-82. 
Academic Press, New York. 
Woods, W. A. (1978). Semantics and quantification in 
natural language question answering. In Advances in 
Computers. Academic Press. 
Wooldridge, M. and Rao, A. (Eds.). (1999). Founda- 
tions of rational agency. Kluwer, Dordrecht, Nether- 
lands. 
Wos, L., Carson, D., and Robinson, G. (1964). The 
unit preference strategy in theorem proving. In Pro- 
ceedings of the Fall Joint Computer Conference, pp. 
615-621. 
Wos, L., Carson, D., and Robinson, G. (1965). Ef- 
ficiency and completeness of the set-of-support strat- 
egy in theorem proving. Journal of the Association for 
Computing Machiizery, 12,536541. 
Wos, L., Overbeek, R., Lusk, E., and Boyle, J. (1992). 
Automated Reasoning: Introduction and Applications 
(second edition). McGraw-Hill, New York. 
Wos, L. and Robinson, G. (1968). Paramodulation and 
set of support. In Proceedings of the IRIA Symposium 
on Automatic Demonstration, pp. 276-310. Springer- 
Verlag. 
Wos, L., Robinson, G., Carson, D., and Shalla, L. 
(1967). The concept of demodulation in theorem prov- 
ing. Journal of the Association for Computing Machin- 
ery, 14,698-704. 
Wos, L. and Winker, S. (1983). Open questions solved 
with the assistance of AURA. In Bledsoe, W. W. and 
Loveland, D. (Eds.), Automated Theorem Proving: Af- 
ter 25 Years: Proceedings of the Special Session of 
the 89th Annual Meeting of the American Mathemat- 
ical Society, pp. 71-88, Denver, Colorado. American 
Mathematical Society. 
Wright, S. (1921). Correlation and causation. Journal 
of Agricultural Research, 20, 557-585. 
Wright, S. (1931). Evolution in Mendelian popula- 
tions. Genetics, 16, 97-159. 
Wright, S. (1934). The method of path coefficients. 
Annals of Mathematical Statistics, 5, 161-215. 
Wu, D. (1993). Estimating probability distributions 
over hypotheses with variable unification. In Pro- 
ceedings of the Thirteenth International Joint Confer- 
ence on ArtiJcial Intelligence (IJCAI-93), pp. 790- 
795, Chambery, France. Morgan Kaufmann. 
Wygant, R. M. (1989). CLIPS- a powerful develop- 
ment and delivery expert system tool. Computers and 
Industrial Engineering, 17,546-549. 
Yamada, K. and Knight, K. (2001). A syntax-based 
statistical translation model. In Proceedings of the 
Thirty Ninth Annual Conference of the Association for 
Computational Linguistics, pp. 228-235. 
Yang, Q. (1 990). Formalizing planning knowledge for 
hierarchical planning. Computational Intelligence, 6, 
12-24. 
Yang, Q. (1997). Intelligent planning: A decomposi- 
tion and abstraction based approach. Springer-Verlag, 
Berlin. 
Yedidia, J., Freeman, W., and Weiss, Y. (2001). Gen- 
eralized belief propagation. In Leen, T. K., Dietterich, 
T., and Tresp, V. (Eds.), Advances in Neural Informa- 
tion Processing Systems 13. MIT Press, Cambridge, 
Massachusetts. 
Yip, K. M.-K.. (1991). KAM: A System for Intelli- 
gently Guiding Numerical Experimentation by Com- 
puter. MIT Press, Cambridge, Massachusetts. 
Yngve, V. (1955). A model and an hypothesis for lan- 
guage structure. In Locke, W. N. and Booth, A. D. 
(Eds.), Machine Translation of Languages, pp. 208- 
226. MIT Press, Cambridge, Massachusetts. 
Yob, G. (1975). Hunt the wumpus!. Creative Comput- 
ing, Sep/Oct. 
Yoshikawa, T. (1990). Foundations of Robotics: 
Analysis and Control. MIT Press, Cambridge, Mas- 
sachusetts. 
Young, R. M., Pollack, M. E., and Moore, J. D. (1994). 
Decomposition and causality in partial order planning. 
In Proceedings of the 2nd International Conference on 
Art$cial Intelligence Planning Systems (AIPS-94), pp. 
188-193, Chicago. 
Younger, D. H. (1967). Recognition and parsing of 
context-free languages in time n3. Information and 
Control, 10(2), 189-208. 
Zadeh, L. A. (1965). Fuzzy sets. Information and 
Control, 8, 338-353. 
Zadeh, L. A. (1978). Fuzzy sets as a basis for a theory 
of possibility. Fuzzy Sets and Systems, 1, 3-28. 
Zaritskii, V. S., Svetnik, V. B., and Shimelevich, L. I. 
(1975). Monte-Carlo technique in problems of opti- 
mal information processing. Autoination and Remote 
Control, 36,2015-22. 
Zelle, J. and Mooney, R. J. (1996). Learning to parse 
database queries using inductive logic programming. 
In Proceedings of the Thirteenth National Conference 
on ArtiJcial Intelligence, pp. 1050-1 055. 
Zermelo, E. (1913). Uber Eine Anwendung der Men- 
genlehre auf die Theorie des Schachspiels. In Proceed- 
ings of the Fifth International ~on~ress'of i at he ma ti- 
cians, Vol. 2, pp. 501-504.

## [trang 1072]

Bibliography 1043 
Zermelo, E. (1976). An application of set theory to 
the theory of chess-playing. Firbush News, 6, 37-42. 
English translation of (Zermelo 1913). 
Zhang, N. L. and Poole, D. (1994). A simple approach 
to bayesian network computations. In Proceedings 
of the 10th Canadian Conference on Artijicial Intel- 
ligence, pp. 171-178, Banff, Alberta. Morgan Kauf- 
mann. 
Zhang, N. L. and Poole, D. (1996). Exploiting causal 
independence in Bayesian network inference. Journal 
of Artijicial Intelligence Research, 5, 301-328. 
Zhou, R. and Hansen, E. (2002). Memory-bounded 
A* graph search. In Proceedings of the 15th Interna- 
tional Flairs Conference. 
Zhu, D. J. and Latombe, J.-C. (1991). New heuris- 
tic algorithms for efficient hierarchical path planning. 
IEEE Transactions on Robotics and Automation, 7(1), 
9-20. 
Zilherstein, S. andRussel1, S. J. (1996). Optimal com- 
position of real-time systems. Artijicial Intelligence, 
83, 181-213. 
Zimmermann, H.-J. (Ed.). (1999). Practical appli- 
cations of fuzzy technologies. Kluwer, Dordrecht, 
Netherlar~ds. 
Zimmermann, H.-J. (2001). Fuzzy Set Theory-And 
Its Applications (Fourth edition). Kluwer, Dordrecht, 
Netherlands. 
Zobrist, A. L. (1970). Feature Extraction and Repre- 
sentatiol~ for Pattern Recognition and the Game of Go. 
Ph.D. thesis, University of Wisconsin. 
Zuse, El. (194.5). The Plankalkiil. Report 175, 
Gesellschaft fiir Mathematik und Datenverarbeitung, 
Bonn, Germany. 
Zweig, (3. and Russell, S. J. (1998). Speech recogni- 
tion with dynamic Bayesian networks. In Proceedings 
of the Ftfteenth National Conference on Art$cial In- 
telligence (AAAI-98), pp. 173-180, Madison, Wiscon- 
sin. AAAI Press.

## [trang 1073]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 1074]

Index 
Page numbers in bold refer to definitions of terms and algorithms; page numbers in italics 
refer to items in the bibliography. 
4 (before), 389 
(in parsing), 800 
A P. B (achieves), 389 
A-expression, 248 
+ (implies), 205 
A (and), 205 
H (if and only if), 205 
1 (not), 204 
V (or), 205 
H (uncertain rule), 524 
> (determination), 694 
Up (always), 364 
Op (eventually), 364 
(entailment), 201 
I- (derives), 203 
3 (there exists), 250 
t/ (for all), 249 
N (indifferent), 586 
+ (preferred), 586 
UT (best prize), 593 
ul (worst catastrophe), 593 
X2 (chi squared), 663 
€-ball, 669 
A* decoder, 576 
A* search, see search, A* 
AAAI (American Association for 
AI), 30 
Aarts, E. H. I., 456, 1039 
Amp, M., 455,987 
Abbott, L. F., 759,998 
ABC computer, 14 
Abeille, A., 828, 1033 
Abelson, R. P., 24, 829,1033 
ABO (Asymptotic Bounded 
Optimality), 973 
Abramson, B., 88,987 
ABSOLVER, 108 
abstraction, 63 
abstraction hierarchy, 456 
ABSTRIPS, 456 
AC-3,146, 156 
AC-4, 156 
academy award, 458 
accessible, 41 
accusative case, 806 
Acero, A., 580,1010 
Acharya, A., 13 1,994 
achieves, 389 
Ackley, D. H., 133,987 
acoustic model, 568 
in disambiguation, 821 
ACT, 286 
ACT*, 708 
ACTION, 69,72 
action, 32, 87 
decomposition (recursive), 427 
applicable, 378 
conditional, 457 
decomposition, 422,423425 
joint, 451 
monitoring, 441,441,442,443 
primitive, 422 
rational, 7,28 
schema, 377 
sensing, 431,439,456,600 
action-utility table, 599 
action-value function, 764 
ACTIONS, 123,126 
activation, 737 
activation function, 737 
active learning, 764 
active sensing, 439,440, 863 
active vision, 952 
actuator, 32,39 
hydraulic, 906 
pneumatic, 906 
acyclicity, 230 
Ada programming language, 14 
ADABOOST, 666,667,667,674 
adaline, 21 
Adams, J., 340 
adaptive control theory, 766 
adaptive dynamic programming, 
767,788 
add list (in STRIPS), 378 
ADD-EDGE, 801,801,802 
add-one smoothing, 835 
Adelson-Velsky, G. M., 187,987 
adjunct, 809 
ADL (Action Description 
Language), 379,409 
admissible heuristic, see heuristic, 
admissible, 386 
Adorf, H.-M., 456,1012 
ADP (Adaptive Dynamic 
Programming), 767 
adversary argument, 124 
Advice Taker, 19,23 
agent, 4, 32,54 
active, 771 
architecture, 27, 970-972 
autonomous, 197 
circuit-based, 227-232 
components, 968-970 
c:ontinuous planning, 445 
decision-theoretic, 466,584, 
629-63 1 
function, 33,33, 615 
goal-based, 49-50,54,55 
greedy, 771 
intelligent, 28,962,968 
howledge-based, 13, 194-197, 
240,968 
learning, 51-54,56 
limited rational, 343 
logical, 195,225-232,268 
rnodel-based, 48,4849 
naive, 795 
passive, 765 
passive ADP, 788 
passive learning, 788 
~lroblem-solving, 59,59-64 
program, 33,44,44,54 
rational, 
4,4-5,32,34,34-36, 
55,607,968 
reflex, 
46,4648,54,615 
nqlanning, 455 
software, 40 
t~xi-driving, 53,971 
utility-based, 51,54,629 
vacuum, 35,57-58 
wumpus, 198,258,462,863 
aggregation, 420 
Agrnon, S., 757,987 
Agre, P. E., 458,987 
agreement (in a sentence), 806 
Aho, A. V., 828,983,987 
AI, see artificial intelligence 
A1 Winter, 24 
aircraft carrier scheduling, 458 
airport siting, 593,597

## [trang 1075]

airport, driving to, 462 
AISB (Society for Artificial 
Intelligence and 
Simulation of Behaviour), 
30 
Ait-Kaci, H., 313,987 
Aizerman, M., 759,987 
al-Khowarazmi, 8 
albedo, 868 
Alberti, L. B., 895 
Albus, J. S., 786,987 
Aldiss, B., 964 
Aldous, D., 132,987 
Alexandria, 15 
algorithm, 8 
algorithmic complexity, see 
Kolmogorov complexity 
Alhazen, 895 
ALICE, 948 
ALIGN, 891,892 
alignment method, 891,890-892 
ALisp, 935 
Allais, M., 592,987 
Allen, B., 455,1003 
Allen, J. F., 365,412, 830,987 
Allen, W., 574 
alliance (in multiplayer games), 
166 
Almanac Game, 609 
Almuallim, H., 709,987 
Almulla, M., 131,1027 
ALPAC., 860,987 
Alperin Resnick, L., 353,367,992 
alpha-beta, see search, alpha-beta 
alpha-beta pruning, 167, 191 
ALPHA-BETA-SEARCH, 170,173 
Alshawi, H., 828,987 
Alterman, R., 456,987 
altruism, 465 
Alvey report, 24 
ALVINN, 27 
AM, 710 
Amarel, S., 88,90,363,987 
ambiguity, 242,347,794, 
818-821 
lexical, 818 
semantic, 818 
syntactic, 818 
Ambros-Ingerson, J., 456,458, 
987 
Amit, D., 757, 987 
analogical reasoning, 708,709 
ANALOGY, 19,20,30 
analysis of algorithms, 977 
Analytical Engine, 14 
Anantharaman, T. S., 187,1010 
Anbulagan, 235,1018 
anchor text, 345 
AND-OR graph, 218 
And-Elimination, 211 
AND-OR-GRAPH-SEARCH, 435, 
436,437,460 
AND-SEARCH, 435,435 
Andersen, S. K., 529,988 
Anderson, A. R., 965,966,988 
Anderson, C. R., 41 1,457,1040 
Anderson, C. W., 786,989 
Anderson, J. A., 30,757, 988, 
1009 
Anderson, J. R., 14, 286, 530, 
708,988,1028 
Andre, D., 133,787,935,988, 
1016 
Anshelevich, V. A., 189, 988 
answer literal, 300 
answer set programming, 357 
answer sets, 357 
antecedent, 205 
Anthony, M., 675,758,988 
anytime algorithm, 971 
aortic coarctation, 605 
apparent motion, 875 
Appel, K., 156, 988 
Appelt, D., 829, 860,1009 
APPEND, 119,291,291,292 
applicable action, 378 
Apt, K. R., 157,988 
AptC, C., 860,988 
Arbuckle, T., 186,990 
arc consistency, 145 
architecture, 44 
agent, 27,970-972 
blackboard, 580 
cognitive, 286 
for speech recognition, 26 
hybrid, 971 
parallel, 134 
real-time, 3 14 
reflective, 972 
rule-based, 286 
subsumption, 458 
three-layer, 933 
Arentoft, M. M., 455,987 
Ares, M., 993 
ARGS, 278 
argument 
from disability, 948-949 
from informality, 950-952 
Aristotle, 4, 6,7, 10, 55, 233, 267, 
310, 363, 366,895,964, 
965 
arity, 246, 283 
Arkin, R., 942,988 
Arlazarov, V. L., 187,987 
Armstrong, D. M., 965,988 
Arnauld, A., 7,584, 607,988 
Arora, S., 88,988 
ARPAbet, 569 
artificial 
flight, 3 
insemination, 953 
sweeteners, 953 
urea, 953 
artificial intelligence, 1, 1-975 
applications, 27-28 
conferences, 30 
definition, 1 
foundations, 5-16,776 
future of, 974-975 
goals of, 972-974 
history, 16-27 
journals, 30 
philosophy of, 947-967 
possibility of, 947-952 
programming language, 18 
as rational agent design, 5 
real-time, 971 
societies, 30 
strong, 947 
subfields, 1 
as universal field, 1 
weak, 947 
artificial life, 133 
Asada, M., 940,1014 
asbestos removal, 593 
Ashby, W. R., 757,988 
Asimov, I., 939,964,988 
ASK, 195,196,269,278,690,796 
assertion (logical), 253 
assignment (in a CSP), 137 
associative memory, 758 
assumption, 362 
Astrom, K. J., 645,988 
astronomer, 534 
asymptotic analysis, 978,977-978 
Atanasoff, J., 14 
Atkeson, C. G., 786,1023 
Atkin, L. R., 89,1035 
ATMS, see tmth maintenance 
system, assumption-based 
atomic event, 468,468 
atomic sentence, see sentence, 
atomic 
atoms (in logic), 248 
attribute, 653

## [trang 1076]

auction, 641 
E,nglish, 641 
sealed bid, 642 
second-price, 642 
Vickrey, 642 
Audi, R., 966,988 
augmentation, 806, 827 
augmented finite state machine, 
932 
AURA, 309,3 14 
Austin, G. A., 674,993 
Austin, J. L., 827, 988 
Australia, 138, 144, 151,376 
AUTOCLASS, 756 
automata, 961,965 
automated debugging, 709 
automated reasoners, see theorem 
provers 
automatic pilot, 3 14 
automatic sensing, 439 
automobile insurance, 592 
Auton, L. D., 235,997 
autonomous underwater vehicle 
(AUV), 901 
autonomous vehicle, 27 
autonomy, 37,376 
auxiliary variable (in a CSP), 140 
average reward, 618 
averaging over clairvoyancy, 179 
Axelrod, R., 645,988 
axiom, 255 
S'TRIPS, 411 
action exclusion, 404 
decomposability, 587 
domain-specific, 322 
effect, 330 
frame, 331, 333 
Kolmogorov's, 47 1 
of Chinese room, 959 
of number theory, 256 
of probability, 471474,981 
of set theory, 257 
of utility, 587, 588 
Peano, 256,267,283 
possibility, 330 
precondition, 404 
situation calculus, 330 
successor-state, 236,332,365, 
403 
unique action, 333 
unique names, 333 
unique string, 342 
usable (in OTTER), 306 
wumpus world, 258 
axon, 11 
b* (branching factor), 106 
B* search, 188 
Babbage, C., 14,186 
Bacchus, F., 143, 156, 158,488, 
531,608,988 
bachelor, 324 
Bachmann, P. G. H., 983,988 
BACK-PROP-LEARNING, 7'46 
back-propagation, 22,25,745, 
744-748,755,757 
backgammon, 175-177, 182, 189, 
778 
background, 95 1,952 
background assumptions, 874 
background knowledge, 299,687 
backing up (in a search tree), 165 
hackjumping, 148, 157 
backmarking, 157 
backtracking, 898 
chronological, 148 
dependency-directed, 157 
dynamic, 157 
intelligent, 148-150 
backtracking search, 76 
BACKTRACKING- SEARCH^^^, 
142,148,149,208,221 
Backus, J. W., 827,989 
Backus-Naur form (BNF), '792, 
984 
backward chaining, 218,220, 
287-295,310 
backward search for planning, 
384-385 
Bacon, F., 6 
Baeza-Yates, R., 859,989,1003 
bag of words, 842 
bagging, 674 
Baird, L. C. I., 644,1041 
Bajcsy, R., 896,989 
Baker, C. L., 29,989 
Baker, J., 580, 859,989 
Balashek, S., 580,998 
Baldwin, J. M., 120,989 
Ball, M., 411,1039 
Ballard, B. W., 189,191,989 
Baluja, S., 133,989 
Bancilhon, F., 3 13, 989 
bandit problem, 772 
Banerji, R., 674,686,1023 
bang-bang control, 780 
Bar-Hillel, Y., 828, 860, 989 
Bar-Shalom, Y., 579,989 
Barrett, A., 456, 989 
Barry, M., 532,1010 
Bartak, R., 158,989 
Bartlett, F., 13 
Bartlett, P., 675,758, 787, 988, 
990 
Barto, A. G., 134,644,786,788, 
989,992,1037 
Barton, G. E., 833,989 
Barwise, J., 238,989 
BASEBALL, 828 
baseline, 878 
basis function, 777 
Basye, K., 940,999 
Bateman, J. A., 829,989 
Bates, E., 830,1001 
Bates, M. A., 14, 186,1038 
Batman, 458 
bats, 458 
Baum, E., 117, 188,758,989 
Baum, L. E., 579,756,989 
Baxter, J., 787,990 
Bayardo, R. J., 235,990 
Bayerl, S., 314, I018 
Bayes' rule, 
9,479,479481,486, 
490,568 
Bayes, T., 479,487,990 
Bayes-Nash equilibrium, 640 
Bayesian classifier, 482 
Bayesian model merging, 840 
Bayesian network, 26,492, 
492499,536 
dynamic, 559,559-568 
hybrid, 501 
inference, 504-5 10 
learning, 722-724 
learning hidden variables, 
732-733 
BDD, 439 
Bed, D. F., 188,990 
Bear, J., 860,1009 
Beckert, B., 315,990 
beer factory scheduling, 458 
Beeri, C., 157,990 
beetle, dung, 37,56 
beetles, 243 
behavior language, 934 
behaviorism, 13, 16,55 
belief, 341-343 
and desires, 584-586 
degree of, 474 
function, 525 
network, see Bayesian network 
propagation, 53 1 
revision, 360 
state, 437,466,541,626 
update, 360 
Bell Labs. 580

## [trang 1077]

Bell, C., 430,455, 990 
Bell, D. 
A,, 756,995 
Bell, J. L., 267, 990 
Bell, T. C., 858,859,1041 
Bellman equation, 620 
Bellman update, 620 
Bellman, R. E., 2, 10, 88, 89, 130, 
620,644,990 
Belongie, S., 758,897,990 
Belsky, M. S., 186,990 
benchmarking, 977 
Bender, E. A., 990 
Bendix, P. B., 314,1014 
BENINQ, 367 
Bennett, B., 368, 996 
Bennett, F. H., 133,1016 
Bennett, J., 309, 314,1007 
Bentham, J., 608,990 
Berger, H., 11 
Berger, J. O., 759,990 
Berlekamp, E. R., 89,990 
Berleur, J., 960,990 
Berliner, H. J., 187-189,990 
Bernardo, J. M., 721,990 
Bemers-Lee, T., 364,990 
Bernoulli, D., 590,607,990 
Bernoulli, J., 9,487, 610 
Bernstein, A., 186, 990 
Bernstein, P. L., 488, 648,990 
Berrou, C., 531,990 
Berry, C., 14 
Berry, D. A., 786,990 
Bertele, U., 529,990 
Bertoli, P., 457, 991 
Bertsekas, D., 644,788,983,991 
Berwick, R. C., 833,989 
BESM, 186 
best possible prize, 593 
best-first search, 94, 129 
BEST-FIRST-SEARCH, 95 
beta distribution, 561, 721 
betting game, 474 
Bezzel, M., 88 
bias weight, 737 
bias, declarative, 697 
Bibel, W., 312, 314, 315,991, 
I018 
Bickford, M., 309, I036 
biconditional, 205 
Biddulph, R., 580,998 
bidirectional search, 87 
Bidlack, C., 940,996 
Bigelow, J., 15,1031 
Biggs, N. L., 156,991 
bigram model, 568,574 
Bilmes, J., 580,1031 
binary decision diagram, 411,439 
binary resolution, 297 
Binder, J., 579,756,991,1032 
binding list, 254 
Binford, T. O., 897,991 
Binmore, K., 645,991 
binocular stereopsis, 876, 
876-895 
binomial nomenclature, 363 
bioinformatics, 858 
biological naturalism, 954 
biometrics, 885 
bipartite matching, 889 
Birnbaum, L., 860,991 
Biro, J. I., 966, 991 
Birtwistle, G., 366, 991 
Bishop, C. M., 132,530,758, 
759,991 
Bishop, R. H., 55,1000 
Bistarelli, S., 156,991 
bit (of information), 659 
 ~ 
Bitman, A. R., 187,987 
Bitner, J. R., 156, 991 
BKG (backgammon program), 
189 
black box, 137 
blackboard architecture, 580 
BLACKBOX, 408,411 
Blake, A., 568,579,1011 
Blei, D. M., 858,991 
blind search, see search, 
uninformed 
Blinder, A. S., 648,991 
Block, N., 965,966,991 
blocks world, 19,24,368,381, 
381-382,445 
Blum, A. L., 410,991 
Blumer, A., 675,991 
BNF (Backus-Naur form), 792, 
984 
BO, see bounded optimality 
Bobick, A., 579,1011 
Bobrow, D. G., 19,709, 860,991 
Boddy, M., 457,971,999,1006 
Boden, M. A., 233,966,991 
body, 287 
body (of a clause), 218 
boid, 453, 458 
Boltzmann machine, 759 
Bonaparte, N., 186 
Bonasso, R. P., 942,1016 
Boneh, D., 1 17,989 
Bonet, B., 41 1,457,992 
Boole, G., 7, 8,234,267,992 
Boolean 
CSP, 139 
function, 738 
keyword model, 841 
logic, see logic, propositional, 
234 
random variable, 467 
Boolos, G. S., 315,992 
boosting, 665,673 
Booth, A. D., 860,1019 
Booth, T. L., 858,992 
Borel, E., 645,992 
Borenstein, J., 940,941,992 
Borgida, A., 353,367,992 
Boser, B., 758,1017 
Boser, B. E., 675,759,992 
bottom-up parsing, 798 
Bottou, L., 758,897,1018 
boundary set, 683 
bounded optimality, 973 
asymptotic (ABO), 973 
bounded rationality, 973 
bounds propagation, 148 
Boutilier, C., 365,458,644,992 
Bowden, B. V., 14, 186,1038 
Bower, G. H., 785,1009 
Box, G. E. P., 132,992 
BOXES, 780,781 
Boyan, J. A., 132,786,992 
Boyen, X., 580,992 
Boyer, R. S., 309, 314,992 
Boyer-Moore theorem prover, 
309,314 
Boyle, J., 315,1042 
Brachman, R. J., 353,367,369, 
992,1018 
Bradshaw, G. L., 710,1017 
Bradtke, S. J., 134,644,786,989, 
992 
Brady, J. M., 579, I025 
Brafman, R. I., 458,786,992 
Brahmagupta, 156 
brain, 16 
computational power, 12 
damage, optimal, 748 
prosthesis, 956-958, 967 
states, 954 
super, 9 
in a vat, 955 
vs. computer, 12 
brains cause minds, 12,955 
Braitenberg, V., 942, 992 
branching factor, 72,693 
effective, 106, 130, 169 
Brandeis, L., 962

## [trang 1078]

Index 
Bransford, J., 833,992 
Bratko, I., 131, 314,703,993 
Bratman, M. E., 56,966,993 
Braverman, E., 759,987 
breadth-first search, 73, 87 
Breese, J. S., 56,529,531,532, 
609,972,993,1010,1040 
Breiman, L., 674,993 
Brelaz, D., 156,993 
Brent, R. P., 132,993 
Bresnan, J., 828,993 
Brewka, G., 367,993 
bridge (card game), 3 1, 183 
Bridge Baron, 185 
Bridle, J. S., 758,993 
Briggs, R., 363,993 
brightness, 867 
Brin, S., 859,993 
Brioschi, F., 529, 990 
Britain, 22,24 
Broadbent, D. E., 13,993 
Broca, P., 10 
Brooks, M. J., 896,1010 
Brooks, R. A., 55, 233,236,458, 
932,934,941,942,993 
Brouwer, P. S., 786,989 
Brown, J. S., 368,710,998,1018 
Brown, M., 757,993 
Brown, P. F., 854,860,993 
Brownston, L., 312,993 
Brudno, A. L., 187,993 
Brunelleschi, F., 895 
Bruner, J. S., 674,993 
Brunnstein, K., 960,990 
Brunot, A., 758,897,1018 
Bryant, R. E., 439,457,993 
Bryson, A. E., 22,757,993 
Buchanan, B. G., 22,23,56,363, 
531,674,686,993, 994, 
1002,1019 
buffalo, 833 
BUGS, 530,755 
BUILD, 368 
Bulfin, R., 646,1030 
bunch, 325 
Bundy, A., 315,708,994,1039 
Bunt, H. C., 366,994 
Buntine, W., 709,1024 
Burgard, W., 940,994,1003 
burglar alarm, 493-495 
Bums, C., 532,1024 
Buro, M., 182,994 
Burstall, R. M., 315,364,994 
Burstein, J., 949, 994 
Bylander, T., 387,409,994 
C-BURIDAN, 457 
Cajal, S., 11 
calculus, 119 
Calera, J., 830, 994 
Califf, M. E., 830, 1023 
CALL, 291,292 
Calvanese, D., 367,994 
Cambefort, Y., 56, I007 
Cambridge, 13 
Cameron-Jones, R. M., 703,1030 
Campbell, M. S., 181, 187, 188, 
994,101 0 
can machines think, 948 
candidate definition, 679 
candidate elimination, 683 
Canny edge detection, 753,872, 
897 
Canny, J., 897,941,994 
canonical distribution, 500 
Cantu-Paz, E., 133,1028 
Capek, K., 939,962 
Carbonell, J. G., 456,675,708, 
994,1022,1039 
Carbonell, J. R., 709,994 
Cardano, G., 9,487 
Carlin, J. B., 759,1005 
CARMEL, 940 
Carnap, R., 
6,7,472,475,487, 
488,531,994 
Carnegie Mellon University, 17 
Carpenter, M., 456,999 
Carrasco, R. C., 830,994 
Carson, D., 314,1042 
cart-pole problem, 780 
cascaded finite state transducers, 
849 
case (linguistics), 806 
case folding, 844 
case statement (in condition 
plans), 435 
case-based reasoning, 708 
CASSANDRA, 457 
Cassandra, A. R., 645,994,1013 
category, 322,322-328 
Caterpillar English, 85 1 
causal influence, 497 
causal link, 389 
causal network, see Bayesian 
network, 756 
causal rules, 260 
causation, 207,260,481 
caveman, 687 
CCD (charge-coupled device), 
865,899 
cell decomposition, 916,919 
exact, 921 
cell layout, 68 
central limit theorem, 982 
cerebral cortex, 11 
Ceri, S., 312,994 
certainty equivalent, 591 
certainty factor, 23,525,531 
CES, 935 
CFG, see grammar, context-free 
CGP, 457 
CHAFF, 222,224,235 
chain rule, 496 
Chakrabarti, P. P., 131. 134, 994, 
998 
Chambers, R. A., 780,785,1022 
Chan, W. P., 896,995 
chance node (decision network), 
598 
chance node (game tree), 177 
chance of winning, 17 1 
Chandra, A. K., 312,3 13, 995 
Chang, C.-L., 315,995 
Chang, K. C., 530,1004 
channel routing, 68 
Chapman, D., 410,458,987,995 
charge-coupled device, 865, 899 
Charniak, E., 2,24, 312,829, 859, 
861,995,1005 
chart, 800 
CHART-PARSE, 801,804,805 
chatbot, 948 
Chateau Latour, 953 
Chatfield, C., 579,995 
Chatila, R., 940, 1024 
checkers, 
18,56,181-182,189, 
192 
checkmate. 81 
Cheeseman, P., 9, 26, 157, 235, 
532,756,940,995,1036 
Chekaluk, R., 940,999 
chemistry, 23 
Chen, R., 579,1019 
Cheng, J., 530,756,995 
Cheng, J.-F., 531, 1022 
Chervonenkis, A. Y., 675, 1039 
chess, 14, 21,42, 89, 162, 
172-173,180-181,186 
automaton, 186 
CHESS 4.5, 89 
CHESS 4.6, 187 
X2 pruning, 663 
Chickering, D. M., 188,756, 
1008,1016 
Chien, S., 455,1004 
Chierchia, G., 29, 828,995

## [trang 1079]

CHILL, 826,830 
chimpanzees, 790 
Chinese, 836 
Chinese room, 958-960,967 
Chinook, 182, 192 
choice point, 290 
Chomsky normal form, 840 
Chomsky, C., 828,1007 
Chomsky, N., 13,16,793,827, 
830,858,995 
CHOOSE-ATTRIBUTE, 658-660 
CHOOSE-LITERAL, 702,703 
Choset, H., 941,995 
Christmas, 953 
chronological backtracking, 148 
CHUGIN, 530 
Chung, K. L., 488,983,995 
Church, A., 8,275,311,995 
Church, K., 804,828,858,995 
Churchland, P. M., 965,995, 996 
Churchland, P. S., 958,965, 996 
CIGOL, 709 
Cimatti, A., 411,457,991,996 
circuit verification, 265 
circuit-based agent, 227 
circumscription, 358, 363, 367 
prioritized, 359 
city block distance, 106 
Clamp, S. E., 488,998 
Clark completion, 367 
Clark Normal Form, 355 
Clark, K. L., 367,996 
Clark, P., 709,996 
Clark, S., 940,1000 
Clarke, A. C., 529,961,996 
Clarke, E., 315,411,996 
Clarke, M. R. B., 189,996 
class probability, 676 
CLASSIC, 353,354 
classical planning, 375,430,432 
classification (in description 
logic), 353 
classification (in learning), 653 
clause, 214 
Clearwater, S. H., 646,996 
CLINT, 709 
Clinton, W. J., 885 
CLIPS, 312 
Clocksin, W. F., 314,996 
closed class, 796 
closed world, 354-356 
closed-world assumption, 355, 
362,377,439 
Clowes, M. B., 882,897,996 
CLP, see logic programming, 
constraint 
CLP(R), 313 
clustering, 529,725,726, 845 
agglomerative, 845 
document, 845 
clustering (in Bayesian networks), 
510,510 
CMAC, 786 
CMU, 27,181,187,580 
CN2,709 
CNLP, 457 
co-NP-complete, 210,235,979 
coarticulation, 57 1,572,572 
coastal navigation, 924 
Cobham, A., 8,996 
Cobley, P., 827,996 
Cocke, J., 860,993 
coercion, 431,432,456 
cognitive 
architecture, 286 
modeling, 3-4 
psychology, 13 
science, 3, 29 
Cohen, B., 235,1034 
Cohen, C., 940,996 
Cohen, J., 313,996 
Cohen, P. R., 26,29,458, 827, 
996 
Cohen, W. W., 709,996 
coherence relations, 823 
Cohn, A. G., 368,996 
coin flip, 524,525, 610,659 
COLBERT, 942 
Collins, A. M., 709,994 
Collins, G., 457,1029 
Collins, M., 757,996 
Collins, M. J., 859, 996 
Colmerauer, A., 267,313, 827, 
996 
Colombano, S. P., 133,1019 
color, 868-869 
combinatorial explosion, 22 
commitment 
epistemological, 244,266 
ontological, 242,464,524 
common sense, 523 
communication, 790-827 
commutativity (in search 
problems), 141 
competition, 454, 454 
competitive ratio, 123 
compilation, 292,429 
complement (of a verb), 808 
complementary literals, 214 
complete data, 716 
completeness 
of a proof procedure, 295 
of a proof procedure, 203,233 
of resolution, 300-303 
of a search algorithm, 71,87 
theorem, 295 
COMPLETER, 802 
completion (of a data base), 355 
complex sentence, 204, 249,266 
complex term, 266 
complexity, 977-979 
data, 313 
sample, 670 
space, 71, 87 
time, 71, 87 
complexity analysis, 74,978 
compliant motion, 916 
component (of mixture 
distribution), 725 
COMPOSE, 288 
composite decision process, 13 1 
composite object, see object, 
composite 
composition (of substitutions), 
288,288 
compositionality, 241, 810 
COMPOUND?, 278 
compression, 777 
computability, 8 
computational learning, 137,668 
computational learning theory, 
668,672,675,758 
computational neuroscience, 737 
computer, 14-15 
vs. brain, 12 
computer graphics, 864 
computer vision, see vision 
conclusion (of an implication), 
205 
concurrent action list, 451 
conditional distributions, 500-504 
conditional effects, 433 
conditional Gaussian, 503 
conditional independence, 481, 
485,486,490,499-504, 
528,545 
conditional planning, 43 1440, 
454,604 
conditional probability, see 
probability, conditional 
conditional probability table, 494 
conditional steps, 433 
conditioning, 476 
conditioning case, 494

## [trang 1080]

Condon, J. H., 187,996 
configuration space, 917 
confirmation theory, 6,488 
conflict (in planning), 389 
conflict set, 148 
conflict-directed backjumping, 
149 
conformant planning, 43 1,455, 
457 
Congdon, C. B., 940,996 
conjugate prior, 721 
conjunct, 205 
conjunct ordering, 284 
conjunction (logic), 205 
conjunctive normal form, 215, 
215,295-297 
connected component, 152 
connection method, 3 12 
connectionism, 25, see neural 
network 
connective 
logical, 16, 204,249 
Connell, J., 942, 996 
consciousness, 10,952,955,956, 
957,960 
consequent, 205 
consistency, 353, 679 
condition, 130 
node, 147 
of a CSP assignment, 137 
of a heuristic, 99 
of actions, 385 
path, 147 
consistent estimation, 512 
consistent plan, see plan, 
consistent 
CONSISTENT-DET?, 696,696 
Console, L., 55,1007 
consonant 
stop, 571 
conspiracy number, 188 
constant symbol, 246,248,266 
constraint, 137 
binary, 140 
entailment, 700 
graph, 138, 153 
hypergraph, 140 
language, 139 
learning, 150 
nonlinear, 139 
ordering, 392 
preference, 140 
propagation, 145, 144-147 
recording, 157 
resource, 148 
special, 147 
unary, 140 
constraint logic programming, see 
logic programming 
constraint satisfaction, 19 
problem, 137,137-141 
constructive induction, 700 
CONTENTS, 796 
context-free grammar, see 
grammar, context-free 
context-sensitive grammar, see 
grammar, context-sensitive 
contingency problem, see 
problem, contingency 
continuation, 292 
continuity (of preferences), 587 
continuous change, 337 
continuous planning, 43 1,432, 
445449,455,458 
continuous speech, 574 
CONTINUOUS-POP-AGENT, 
445,449,449,458 
contour, 874,88 1-884 
contour (of a state space), 100 
contraction mapping, 621 
contrapositive, 308 
control 
lateral, 893 
longitudinal, 894 
control theory, 15,15,55, 132, 
409,757,780,928 
adaptive, 766,785 
control uncertainty, 925 
controller, 55,927 
convention, 452 
conversion to normal form, 
296-297 
CONVINCE, 529 
convolution, 869, 899 
Conway, J. H., 89,990 
Cook, P. J., 961, 1003 
Cook, S. A., 9,235,983,9915, 997 
Cooper, G., 530,756,997,1035 
cooperation, 450-45 1 
coordinate frame, 874 
coordination, 451,452-454 
coordination game, 635 
Copeland, J., 365,966,997 
Copernicus., 961,997 
Core Language Engine, 828 
Cormen, T. H., 983,997 
corpus-based, 834 
Cortes, C., 757,758, 897,997, 
1018 
count noun, 328 
Cournot, A., 645,997 
covariance matrix, 982 
Covington, M. A., 830,997 
Cowan, J. D., 20,757,997,1041 
Cowell, R., 755,1036 
Cox, I., 579,940,997 
Cox, R. T., 475,487,997 
CPCS, 501 
CPT, see conditional probability 
table 
crack, 883 
Craig, J., 941, 997 
Craik, K. J., 13,997 
Crawford, J. M., 235,997 
creativity, 16 
Cremers, A. B., 940, 994 
Crick, F. H. C., 120,1040 
Crist.ianini, N., 757,759,993,997 
critic (in learning), 52 
critical path, 418, 418 
critical point, 224 
Crocker, S. D., 187,1007 
Crockett, L., 365,997 
Croft, W. B., 859,1029,1038 
Cross, S. E., 28,997 
cross-correlation, 875 
cross-validation, 663,748,762 
crossover, 118 
crossword puzzle, 28,42, 158 
Cruse, D. A., 844,997 
cryptarithmetic, 140 
Csorba, M., 940,1000 
CSP, see constraint satisfaction 
problem 
Culberson, J., 131,997 
Cullingford, R. E., 24, 829,997 
cult of computationalism, 947 
cumulative learning, 700, 707 
cumulative probability density 
function, 982 
curiosity, 774 
current-best-hypothesis, 674,680 
CURRENT-BEST-LEARNING, 
681,681,682 
Currie, K. W., 455,1004 
Cussens, J., 830,997 
cutoff test, 171 
CUTOFF-TEST, 173 
cutset 
conditioning, 154 
cycle, 153 
Cybenko, G., 758,997 
cybernetics, 15, 15 
CYC, 363-365 
cyclic solution, 436

## [trang 1081]

D'Ambrosio, B., 529,1034 
d-separation, 499 
DAG, see directed acyclic graph 
Daganzo, C., 530,997 
Dagum, P., 530,997 
Dahl, 0.-J., 366,991,997 
Dale, R., 829, 830, 998, 1030 
DALTON, 710 
Darnerau, F., 860,988 
Daniels, C. J., 134, 1020 
Dantzig, G. B., 132,998,1041 
DARKTHOUGHT, 188 
Darlington, J., 315, 994 
DARPA, 28,580 
DART, 28 
Dartmouth workshop, 17 
Darwiche, A., 530,532,998 
Darwin, C., 120,961,998 
Dasgupta, P., 134,998 
data association, 579 
data complexity, see complexity 
data mining, 26 
data-driven, 219 
dataflow, 228 
Datalog, 281,310,312 
dative case, 806 
Daun, B., 456,999 
Davidson, D., 365,998 
Davies, T. R., 694,708,709,998 
Davis, E., 364,366,368,369,998 
Davis, G., 456,999 
Davis, K. H., 580, 998 
Davis, M., 221,234,235,300, 
311,998 
Davis, R., 710,998 
Davis-Putnam algorithm, 221 
Dawid, A., 529,1017 
Dawid, P., 755,1036 
Dayan, P., 759,786,998,1023, 
1033 
da Vinci, L., 6, 895 
DBN, see dynamic Bayesian 
network 
DCG, see grammar, definite 
clause 
DDN, see decision network, 
dynamic 
De Morgan's rules, 252 
De Morgan, A., 156 
Deacon, T. W., 25,999 
Deale, M., 456, 999 
Dean, M. E., 309,1026 
Dean, T., 455, 579,644,645,940, 
941,971,999 
Dearden, R., 644,992 
Debevec, P., 896,999 
Debreu, G., 596,999 
debugging, 262 
Dechter, R., 130, 156-158,529, 
999 
decision 
one-shot, 586 
problem, 8 
rational, 463,584,604 
sequential, 586,600,613 
under uncertainty, 465 
decision analysis, 604 
decision analyst, 604 
decision list, 670 
decision maker, 604 
decision network, 492, 584, 597, 
597-600,607,608,629 
dynamic, 629,644 
evaluation, 599 
decision node, 598 
decision stump, 666 
decision theory, 9,26,465,607 
decision tree, 608,653,653 
expressiveness, 655 
pruning, 662 
DECISION-LIST-LEARNING, 671, 
672,672 
DECISION-TREE-LEARNING, 
656-658,658,661-663, 
672,676,677,679,696, 
697,700 
declarative bias, 697 
declarativism, 197 
decomposability (of lotteries), 588 
decomposition (of plans), 459 
DeCoste, D., 757,758,999 
Dedekind, R., 267,999 
deduction, see logical inference 
deduction theorem, 210 
deductive databases, 3 10 
Deep Blue, 27, 180, 181, 188 
Deep Space One, 55,407,456 
Deep Thought, 18 1,187 
Deerwester, S. C., 858,999 
default logic, 359,363,367 
default reasoning, 354-360 
default value, 352 
definite clause grammar, see 
grammar, definite clause 
definite clauses, 218,280-281 
definition (logical), 255 
deformable matching, 888 
degree heuristic, 144 
degree of belief, 464 
interval-valued, 523 
degree of freedom, 904 
controllable, 905 
effective, 905 
degree of truth, 244 
DeGroot, M. H., 488,759,999 
DeJong, G., 708,860,1000 
delay line, 228 
delete list (in STRIPS), 378 
deleted interpolation smoothing, 
858 
deliberate layer, 934 
Dellaert, F., 940, 1003 
Della Pietra, S. A., 854, 860,993 
Della Pietra, V. J., 854, 860,993 
delta rule, 778 
Del Favero, B. A., 529,1034 
demodulation, 304,304,314 
demodulator, 306, 3 18 
Dempster's rule, 526 
Dempster, A. P., 526,531,579, 
756,1000 
Dempster-Shafer theory, 523, 
525-526,53 1 
Den (denotation), 342 
DENDRAL, 22,23,363 
dendrite, 11 
Denes, P., 580,1000 
Deng, X., 133,1000 
Denis, F., 830,1000 
Denker, J., 758,897, 1017, 1018 
Dennett, D. C., 951,953,966, 
1000 
Deo, N., 89,1000 
DEPTH, 69,72,77 
depth limit, 173 
depth of field, 866 
depth-first search, 75,87 
DEPTH-LIMITED-SEARCH, 77, 
78 
derivational analogy, 708 
derived sentences, 203 
DeSarkar, S. C., 134,998 
Descartes, R., 6, 895, 965,1000 
descendant (in Bayesian 
networks), 499 
Descotte, Y., 455, 1000 
description logic, 349,353, 
353-354,362,367 
descriptive theory, 592 
detachment, 524,524 
detailed balance, 518 
determination, 694,709,710

## [trang 1082]

Index 1053 
nlinimal, 696 
deterministic environment, 41 
deterministic node, 500 
Deville, Y., 157,1039 
DEVISER, 455 
Devroye, L., 755,756,1000 
Dewey Decimal system, 323 
de Bruin, A., 188,1028 
de Dombal, F. T., 488,998 
de Finetti, B., 474,487,998 
de Freitas, J. F. G., 568,998 
De Giacomo, G., 365,998 
de Kleer, J., 55, 157,312, 368, 
998,1003,1007,1040 
de Marcken, C., 830,833,998 
De Morgan, A., 267,999 
De Raedt, L., 709, 830,999,1024 
de Sarkar, S. C., 131,994 
de Saussure, F., 827,999 
diachronic, 258 
diagnosis, 463 
dental, 463 
medical, 260,498,525,600, 
962 
diagnostic rule, 259 
diameter (of a graph), 77 
Dickinson, M. H., 896,995 
Diclmanns, E. D., 897,1000 
dictionary, 2 1 
Dietterich, T., 675,708,709,787, 
987,1000,1034 
difference engine, 14 
differential drive, 905 
differential equation, 927 
differentiation, 690 
diffuse reflection, 867 
DiGioia, A. M., 28,1000 
digit recognition, 752-754 
Digital Equipment Corporation 
(DEC), 24,286 
Dijkstra, E. W., 89, 130,965,1000 
Dill, D. L., 309, 1026 
Dimopoulos, Y., 41 1,1015 
Diophantine equations, 156 
Diophantus, 156 
Diorio, C., 580,1031 
Diplomacy, 166 
directed acyclic graph (DAG), 
493,529 
disabilities, 967 
DISAMBIGUATE, 796 
disambiguation, 795, 8 15, 
818-821,827 
discontinuities, 870 
discount factor, 617,644 
discourse, 821 
coherent, 823-824 
understanding, 821-824 
discovery system, 710 
discrete event, see event, discrete 
discretization, 12 1,501 
discrimination net, 674 
disjoint sets, 324 
disjunct, 205 
disjunction, 205 
disjunctive effects, 433 
disparity, 877,878 
Dissanayake, G., 940,1000 
distribution 
beta, 721 
cumulative, 535,982 
mixture, 725 
divide-and-conquer, 407,58 X 
Dix, J., 367,993 
Dixon, J. K., 187,1035 
Dizdarevic, S., 133, 136,1017 
DLV, 367 
Do, M. B., 455,1000 
document classification, 845 
DOF, see degree of freedom 
dolphin, 10,790 
DOMAIN, 146 
domain 
continuous, 139 
element, 245 
finite, 139 
in a CSP, 137 
in first-order logic, 245 
in knowledge representation, 
253 
independence, 376 
infinite, 139 
of a random variable, 467 
dominance 
stochastic, 594 
strict, 594 
dominant strategy, 633 
dominant strategy equilibrium, 
633 
domination (of heuristics), 106 
Domingos, P., 488,755,1000 
Donskoy, M. V., 187,987 
Doran, C., 828,1000 
Doran, J., 130, 131,1000 
Dorf, R. C., 55,1000 
Doucet, A., 580,1000 
Dow, R. J. F., 758,1035 
Dowling, W. E, 235,1000 
Dowty, D., 828,1001 
Doyle, J., 55, 157, 367,368,608, 
1001,1021,1040 
DPLL, 221,222,222,224-226, 
231,235,238,239,406 
DPLL-SATISFIABLE?, 222 
Drabble, B., 455,1001 
DRAGON, 580 
Draper, D., 457,1001, 1002 
Drebbel, C., 15 
Dreussi, J., 456, 1035 
Dreyfus, H. L., 365,951,972, 
1001 
Dreyfus, S. E., 88, 89,644,951, 
990, I001 
drilling rights, 600 
drone, 937 
dropping conditions, 682 
Drucker, H., 1018 
Dmzdzel, M. J., 530,995 
DT-AGENT, 466 
du Pont, 24 
Du, D., 236,1001 
dualism, 6,954,964 
Dubois, D., 532,1001 
Dubois, O., 235,1035 
duck, mechanical, 939 
Duda, R. O., 488,531,755,759, 
1001 
Dudek, G., 942,1001 
Duffy, K., 757,996 
Dumais, S. T., 532, 858, 999, 
1033 
dung beetle, 37 
Dunham, B., 22,1004 
DURATION, 459 
Diirer, A., 895 
Durfee, E. H., 458,1001 
Durrant-Whyte, H., 940,1000, 
1018 
Dyer, M., 24, 829,1001 
DYNA, 786 
dynamic backtracking, see 
backtracking, dynamic 
dynamic Bayesian network, 537, 
559,559-568,578,579, 
614,629 
dynamic decision network, see 
decision network, dynamic 
dynamic environment, 42 
dynamic programming, 13 1,293, 
546,644 
adaptive, 767,767,788 
nonserial, 529 
dynamic stability, 906 
dynamic state, 904

## [trang 1083]

dynamic weighting, 130 
dynarnical systems, 578 
dystopia, 975 
Dzeroski, S., 709, 830,997,1001, 
1014 
Dieroski, S., 705,709,1017 
E(cat, i) (event), 337 
Eo (English fragment), 795 
Earley, J., 828,1001 
earthquake, 493 
Eastlake, D. E., 187,1007 
Ebeling, C., 187,990,1001 
EBL, see explanation-based 
learning 
Eckert, J., 14 
Fxo, U., 827,1001 
economics, 9-10,55,589 
edge (in a chart), 800 
edge (in a scene), 870,882 
edge detection, 870-872 
Edinburgh, 709,941 
Edmonds, D., 17 
Edmonds, J., 8,1001 
Edwards, D. J., 187,1008 
Edwards, P., 966,1001 
Edwards, W., 608,1039 
EEG, 11 
EFFECT, 433 
effect, 377 
axioms, 330 
external, 423 
internal, 425 
negative, 41 3 
positive, 385 
primary, 423 
secondary, 423 
effector, 901 
EFFECTS, 449 
Egedi, D., 828,1000 
egomotion, 876 
Ehrenfeucht, A., 675,991 
8-puzzle, 64, 88, 89,91, 105, 107, 
130 
8-queens problem, 66,88 
Einstein, A., 1 
Eiter, T., 367, 1001 
EKF, see extended Kalman filter 
electric motor, 906 
electronic circuits domain, 
262-266 
Elfes, A., 940,1024 
Elhadad, M., 829,1001 
ELIMINATION-ASK, 509 
ELIZA, 948,961 
Elkan, C., 527,755,1001 
Elliot, G. L., 156, 1008 
Elman, J., 830,1001 
EM algorithm, 542,725,724-733 
structural, 732 
emergent behavior, 453,931 
EMNLP, 861 
empiricism, 6 
Empson, W., 829,1001 
EMPTY?, 71 
EMV, see expected monetary 
value 
END, 801 
Enderton, H. B., 267,311,lOOl 
English, 21, 31 
fragment, 795 
ENIAC, 14 
ensemble learning, 664-668 
entailment, 201 
inverse, 705 
entailment constraint, 687,700, 
707 
Entscheidungsproblem, 8 
ENUMERATE-ALL, 506,506 
ENUMERATE-JOINT, 477,477 
ENUMERATION-ASK, 505,506 
environment, 32,38-44 
artificial, 39 
class, 44 
competitive, 42 
continuous, 42 
cooperative, 42 
deterministic, 41 
discrete, 42 
dynamic, 42 
game-playing, 192,789 
generator, 44 
history, 614 
multiagent, 42,341,449 
observable, 41 
one-shot, 41 
properties, 41 
semidynamic, 42 
sequential, 41,41 
single agent, 42 
static, 42 
stochastic. 41 
strategic, 41 
taxi, 38, 39 
EPAM (Elementary Perceiver And 
Memorizer), 674 
Ephrati, E., 458,1016 
epiphenomenalism, 957 
episodic environment, 41 
epistemological commitment, 
244,244,266 
epoch, 742 
EQP, 309 
equality (in logic), 253 
equality symbol, 253 
equilibrium, 633,769 
equivalence (logical), 210 
Erdmann, M. A., 89,1002 
ergodic, 5 17 
Erman, L. D., 580,1002 
Ernst, G., 130, 1025 
Emst, H. A., 941,1002 
Ernst, M., 41 1,1002 
Erol, K., 456,1002 
error, 720 
sum of squared, 720 
error (of a hypothesis), 669 
error function, 982 
Eskimos, 243 
Essig, A., 488,1006 
Etchemendy, J., 238,989 
ethics, 960-964 
Etzioni, O., 56,457,962,973, 
1002,1040 
EU, see utility, expected 
Euclid, 8, 895 
EURISKO, 710 
Europe, 24 
European Space Agency, 455 
EVAL, 171,173 
evaluation function, 94, 162, 
171-173 
accuracy, 17 1 
linear, 1 10 
Evans, T. G., 19,30,1002 
event, 320,335-340 
calculus, 334,334-335,365, 
812 
category, 370 
discrete, 337 
generalized, 335 
in probability, 504 
liquid, 337 
Everett, B., 940, 992 
evidence, 464 
evidence variable, 504 
evolution, 3 1, 120,243 
machine, 22 
evolution strategies, 132 
example, 651 
exceptions, 321 
exclusive or, 207,761 
execution, 60

## [trang 1084]

execution monitoring, 43 1,431, 
441445,455,457 
executive layer, 933 
exhaustive decomposition, 324 
existential graph, 350 
Existential Instantiation, 273 
Existential Introduction, 315 
EXPAND, 
72,72,77,83,102 
EXPAND-GRAPH, 399,400 
expansion (of states), 69 
expectation-maximization, see 
EM 
expected monetary value, 589 
expected utility, see utility, 
expected 
expected value (in a game tree), 
172, 177 
EXPECTIMINJMAX, 63 1 
expectiminimax, 177,177, 189 
complexity of, 177 
expert system, 363,604,607,710, 
962 
commercial, 286 
decision-theoretic, 604607 
first, 23 
first commercial, 24 
HPP (Heuristic Programming 
Project), 23 
logical, 523 
medical, 28,53 1 
Prolog-based, 289 
with uncertainty, 26 
explaining away, 525 
explanation, 361, 691 
explanation-based learning, 688, 
690-694,707,708 
exploitation, 772 
exploration, 37, 122-129,764, 
772,786 
safe, 125 
exploration function, 774,776 
exploration problem, 123 
EXTEND, 209,222 
extended Kalman filter (EKF), 
557,912 
EXTENDER, 801,801,802,803, 
805 
extension (of a causal link), 447 
extension (of a concept), 679 
extension (of default theory), 359 
externalities, 641 
EXTRACT-SOLUTION, 399,400, 
402,403 
extrinsic property, 328 
eyes, 863,866, 867,895 
face detection, 887 
fact, 218 
factor (in variable elimination), 
507 
factoring, 214,297 
Fagin, R., 157, 366,990,1002 
Fahlman, S. E., 20,367,368,1002 
failure model, 562 
transient, 562 
false negative, 679 
false positive, 680 
family tree, 699 
Farrell, R., 3 12, 993 
FASTFORWARD, 41 1 
FASTUS, 849,860 
Faugeras, O., 896,897, 1002 
Fearing, R. S., 941,1002 
Featherstone, R., 941, 1002 
feature (of a state), 110, 1'72 
feature (speech), 570 
feed-forward network, 738 
feedback loop, 525 
Feigenbaum, E. 
A,, 22,23, '29, 
363,674,994,1002,1019 
Feinstein, M. H., 29, 1037 
Feldman, J., 29,609,1002 
Feldman, R., 708,1037 
Fellbaum, C., 828,1002 
Feller, W., 983,1002 
Felner, A., 131,1016 
Feng, C., 709,1024 
Feng, L., 940,992 
Fermat, P., 9,487 
Ferraris, P., 457,1002 
fertility, 855, 856 
FETCH, 278,316 
FF (FastForward planner), 41 1 
FIFO-QUEUE, 73 
Fifth Generation project, 24 
figure of speech, 8 19 
Fikes, R. E., 55,267,314,367, 
409,456,457,708,940, 
992,1002,1032 
FILTER, 307 
filtering, 360,541,542-544, 578, 
627 
FIND-PURE-SYMBOL, 222 
FIND-TRANSFORM, 891,8912, 
899 
FIND-UNIT-CLAUSE, 222 
Findlay, J. N., 364, 1003 
finite domain, 294 
finite horizon, 616 
finite-state machine, 793 
Finney, D. J., 530,1003 
Firby, J., 934,1003 
Firby, R. J., 455, 458, 999, 1003 
FIRST, 71,278,288 
first-order logic, see logic, 
first-order 
first-order probabilistic logic, 
5 19-522 
Fischer, M. J., 364,1003 
Fisher, R. A., 487, 1003 
fitness (in genetic algorithms), 
117 
FITNESS-FN, 119 
Fix, E., 756,1003 
fixation, 878 
fixed point, 218,282 
fixed-lag smoothing, 547 
FIXED-LAG-SMOOTHING, 552 
Flannery, B. P., 132,1029 
flaw (in a plan), 448 
floor-planning, 159 
fluent, 329,339-340,817 
fluent calculus, 333,338,365 
fly eyes, 876,893 
FMP, see planning, fine-motion 
fMRI, 11 
Focus, 709 
focus, 867 
focus of expansion, 876 
focus spaces, 824 
Fogel, D. B., 133,1003 
Fogel, L. J., 133,1003 
FOIL, 701,702,703,709,711 
FOL, see logic, first-order 
FOL-BC-ASK, 287,288,288, 
290 
FOL-FC-ASK, 281,282,283, 
287 
folk psychology, 13, 369,966 
FOPC, see predicate calculus 
Forbes, J., 786,1003 
FORBIN, 455 
Forbus, K. D., 312,368, I003 
force sensor, 904 
Ford, K. M., 29,965,1003 
foreshortening, 879 
Forestier, J.-P., 787, 1003 
Forgy, C., 312,1003 
formal language, 791 
formulate, search, execute, 60 
FORMULATE-GOAL, 61 
FORMULATE-PROBLEM, 61 
Forrest, S., 133,1023 
Forsyth, D., 897,1003 
Fortescue, M. D., 243,1003 
Fortmann, T. E., 579,989

## [trang 1085]

Index 
FORWARD, 553,554 
forward chaining, 218,218-220, 
235,280-287 
forward checking, 144, 144-145 
forward pruning, 174 
forward search for planning, 
382-384 
forward-backward algorithm, 546 
FORWARD-BACKWARD, 546 
Foster, D. W., 861,1003 
four-color map problem, 156,950 
Fourier, J., 156, 1003 
Fox, D., 940,994,1003 
Fox, M. S., 411,455,1003 
Frakes, W., 859,1003 
frame 
axiom, 331,333 
in representation, 24,366 
in speech, 570 
problem, 331, 364, 365, 378 
inferential, 331,333-335 
representational, 331, 
332-333 
Francis, S., 859,1003 
Franco, J., 235,1003 
Frank, M., 158,1006 
Frank, R. H., 961,1003 
Frankenstein, 962 
FREDDY, 68,456,941 
Fredkin Prize, 188 
free space, 918 
free will, 6, 955 
Freeman, W., 531,1042 
Frege, G., 8,234,267, 31 1,1003 
frequentism, 472 
Freuder, E. C., 157, 158,1004, 
I032 
Freund, Y., 674,1004 
Friedberg, R. M., 22, 133,1004 
Friedman, G. J., 132,1004 
Friedman, J., 674, 759, 993, 1004, 
1008 
Friedman, N., 580,756,992,1004 
fringe, 70 
Fristedt, B., 786,990 
FRITZ, 181 
Frost, D., 158, 999 
FRUMP, 860 
Fry, D. B., 580,1004 
Fuchs, J. J., 455,1004 
Fudenberg, D., 646,1004 
FUF (generation program), 829 
Fukunaga, A. S., 455,1004 
function, 242 
total, 246 
function approximation, 777 
function approximator, 778 
function symbol, 246,248,266 
functional dependency, 694,709 
functional programming, 3 14 
functional specification theory, 
965 
functionalism, 55,954, 958, 965 
Fung, R., 530,1004 
Furey, T., 757,993 
Furnas, G. W., 858,999 
Furst, M., 410,991 
futility pruning, 181 
fuzzy control, 527 
fuzzy logic, 527 
fuzzy set, 526,532 
G-set, 684 
Gabor, Z. Z., 610 
Gaifman, H., 531, 1004 
gain parameter, 928 
gain ratio, 663,677 
Gale, W. A., 858,995 
Galileo, G., 1, 53, 706 
Gallaire, H., 3 12, I004 
Gallier, J. H., 235, 267, 31 1,1000, 
1004 
Gallo, G., 89,1004 
Gamba, A., 757,1004 
Gamberini, L., 757,1004 
gambling, 9,588 
game, 10,161 
against nature, 434 
bridge, 179 
card, 179 
constant-sum, 635 
dice, 179 
inspection, 632 
minesweeper, 235 
multiplayer, 165-167 
of chance, 175-180 
of imperfect information, 162 
of perfect information, 161 
Othello, 162, 182 
partial information, 640 
playing, 161-162, 186 
poker, 489 
programs, 180-1 83 
Qubic, 182 
repeated, 638 
robot (with humans), 945 
theory, 10,613,631, 631-640 
tree, 163 
zero-sum, 161, 192,635 
game show, 589 
Gamma function, 760 
Garcia, P., 830,1026 
Carding, J., 896,1004 
Gardner, M., 234,1004 
Garey, M. R., 983,1004 
Garfield, J. L., 29,1037 
GARI, 455 
Garrett, C., 117, 989 
Gaschnig, J., 130, 135, 156, 157, 
531,1001,1004 
Gasquet, 
A,, 455,1004 
Gasser, R., 131, 182,1004 
Gat, E., 942,1004 
gate (logic), 227, 263 
Gauss, C. F., 88 
Gauss, K. F., 156,578,1004, 1005 
Gauss-Jordan elimination, 980 
Gaussian distribution, 982 
multivariate, 552, 982 
Gaussian error model, 561 
Gaussian filter, 869 
Gawande, A., 962,1005 
Gawron, J. M., 580,1013 
Ge, N., 829,1005 
Gee, A. H., 568,998 
Geffner, H., 41 1,455,457,992, 
1008 
Geiger, D., 529,756,1005,1008 
Gelatt, C. D., 132, 157,1014 
Gelb, A., 579,1005 
Gelernter, H., 18, 3 14,1005 
Gelfond, M., 367,1005 
Gelman, A., 759,1005 
Geman, D., 530, 1005 
Geman, S., 530,1005 
general ontology, 344 
General Problem Solver, 3,409 
generality, 693 
generalization, 680,68 1 
generalization hierarchy, 686 
generalized cylinder, 897 
generalized event, 335 
GENERATE-DESCRIPTION, 796 
generation (of states), 69 
generative capacity, 793, 809 
generic robot language, 934 
Genesereth, M. R., 55, 89, 197, 
267, 268,295, 300, 313, 
314,317,945,1005,1036 
genetic algorithm, 22,116, 
116-119,132-133,773 
genetic programming, 133 
GENETIC-ALGORITHM, 119 
Gentner, D., 708,1005 
Gentzen, G., 3 11,1005

## [trang 1086]

Geometry Theorem Prover, 18 
Georgeff, M. P., 458,1005 
Gerbault, F., 756,1006 
Gerevini, A., 410,411, I005 
Germann, U., 856,1005 
Gershwin, G., 572,1005 
Gestalt school, 896 
Ghahramani, Z., 531,579,580, 
1005,1012,1031 
Ghallab, M., 409,411,455,1005 
Ghose, S., 131,994 
GIB, 183 
Gibbs sampler, 518, 530 
Gibson, J. J., 896,1005 
Gift of the Magi, 428 
Gilks, W. R., 530,755,1005 
Gilmore, P. C., 31 1,1006 
Gini, M., 457,1026 
Ginsberg, M. L., 157, 158, 183, 
313,317,458,532,998, 
1006,1036 
Gittins, J. C., 773, 786,1006 
Giunchiglia, E., 457,1002 
Givan, R., 828,1021 
Glanc, A., 939,1006 
GLAUBER, 710 
Glavieux, A., 53 1,990 
GLIE, 772 
global localization, 908 
Global Positioning System (GPS), 
904 
differential, 904 
GLOBAL-TRAIL-POINTER, 291 
Glover, F., 132,1006 
Glymour, C., 755,1036 
Go (game), 182 
GO-Mo~u, 182 
Go4++, 183 
GOAL, 799 
goal, 49,59,60,87 
based agent, 49-50,54 
directed reasoning, 185,220 
formulation, 60,43 1 
inferential, 254 
predicate, 654 
serializable, 407 
test, 62, 87, 139,384,799 
GOAL-TEST, '72, 77, 83, 102, 
126,128,435 
GOALS, 399 
God, existence of, 487 
Giilel, K., 8,295,311 
Godel, K., 234,311,949,1006 
Goebel, J., 756,1006 
Goebel, R., 2,27,55, I029 
Goemate, 183 
GOFAI, see good old-fashioned 
A1 
gold, 197 
gold standard, 605 
Gold, B., 580,1006 
Gold, E. M., 674, 830,1006 
Goldbach's conjecture, 710 
Goldberg, D. E., 133,1028 
Golden, K., 458,1006 
Goldman, N., 829,1006 
Goldman, R., 457,531, 829,995, 
1006,1040 
Goldszrnidt, M., 644,756,992, 
1004 
GOLEM, 709 
Golgi, C., 10 
GOLOG, 365,934,935 
Gomard, C. K., 708, I012 
Gomes, C., 132,1006 
good and evil, 584 
good old-fashioned AI, 95 1,966 
Good, I. J., 186, 528, 963,11006 
Good-Turing smoothing, 858 
Gooday, J. M., 368,996 
Goodman, D., 27,1006 
Goodman, N., 365,708,1006, 
1018 
Goodnow, J. J., 674,993 
Gordon, M. J., 267,1006 
Gordon, N. J., 579,1006 
Gorry, G. A., 488, 1006 
Gottlob, G., 158,312, 313,994, 
1006 
Gotts, N., 368, 996 
GPS, see Global Positioning 
System 
GPS, 3,7, 18,409 
graceful degradation, 63 1 
gradient, 121 
empirical, 121 
gradient descent, 115 
Graham, S. L., 828,1007 
grammar, 792,984 
attribute, 827 
augmented, 806-809 
categorial, 828 
context-free, 793, 826, 827 
probabilistic (PCFG), 836, 
836-840,858 
context-sensitive, 793 
definite clause (DCG), 806, 827 
dependency, 828 
English, 795-798 
formal, 795 
induction, 824,830 
learning, 824-834 
lexical-functional (LPG), 828 
phrase structure, 826 
probabilistic, 834-840 
recursively enumerable, 793 
regular, 793,848 
tree-adjoining (TAG), 828 
grammatical formalism, 793 
Grand Prix, 180 
graph 
coloring, 156 
Eulerian, 133 
GRAPH-SEARCH, 82,83,83,87, 
91,94, 99, 101, 129, 134, 
171,460 
graphical model, 492 
GRAPHPLAN, 395,398,399,399, 
401,402,407412,414, 
457 
grasping, 941 
Grassmann, H., 267,1007 
Grayson, C. J., 590,1007 
Greece, 233,310,363,365 
greedy search, 113 
Green, B., 828,1007 
Green, C., 19,267, 309,312, 315, 
364,409,1007 
Greenbaum, S., 828,1030 
Greenblatt, R. D., 187, 1007,1024 
Greenstreet, M. R., 3 15, 1014 
Greiner, R., 708,756,995,1007 
Grice, H. P., 827,1007 
grid, rectangular, 81 
GRL, 942 
Grosof, B., 709,1032 
Grosz, B. J., 641,646, 824, 830, 
1007,1011 
Grosz, b. J., 830,1007 
ground resolution theorem, 217, 
300 
ground term, 249,273 
grounding, 204 
Grove, A., 488,608,988 
Grove, W., 949,1007 
grue, 708 
Grumberg, O., 315,411, 996 
Grundy, W., 757,993 
GSAT, 235 
Gu, J., 157,235,236,1001, 1007, 
1036 
Guard, J., 309,314,1007 
Guha, R. V., 363,1018 
Guibas, L. J., 941, 1007 
Gus, 860

## [trang 1087]

Gutfreund, H., 757, 987 
Guthrie, F., 156 
Guy, R. K., 89,990 
Guyon, I., 758,897,1018 
Guyon, I. M., 675,759,992 
Gyorfi, L., 755,1000 
 MAP (MAP hypothesis), 714 
~ML (ML hypothesis), 715 
Haas, A., 366, I007 
HACKER, 410 
Hacking, I., 488,1007 
Hanel, D., 940,994 
Haken, W., 156,988 
HAL 9000 computer, 529 
Hald, A., 488,1007 
Hale, J., 829, I005 
Halpern, J. Y., 366,488,531,988, 
1002,1007 
Halpin, M. P., 158,1006 
halting problem, 275 
ham sandwich, 8 19 
Hamming distance, 735 
Hamming, R. W., 488,1007 
Hammond, K., 456,1007 
Hamscher, W., 55,1007 
hand-eye machine, 941 
Handschin, J. E., 579,1007 
handwriting recognition, 885 
handwritten digit recognition, 
752-754,885,886 
Hanks, S., 457,1001,1002 
Hanna, E K., 710,1031 
Hansard, 853,862 
Hansen, E., 131,457,645,1007, 
1043 
Hansen, P., 235,1007 
Hanski, I., 56,1007 
Hansson, O., 131, 135,1008 
happy graph, 661 
haptics, 941 
Harada, D., 787,1025 
Haralick, R. M., 156,1008 
Hardin, G., 646,1008 
Harel, D., 312,364,995,1008 
Harman, G. H., 966,1008 
HARPY, 132,580 
Harrison, M. A., 828, I007 
Harsanyi, J., 645,1008 
Harshman, R. A., 858,999 
Hart, P. E., 130,456,457,488, 
531,708,755,759,1001, 
1002,1008 
Hart, T. P., 187, 1008 
Hartley, R., 896, 1008 
Harvard, 592 
hash table, 279 
Haslum, P., 455,1008 
Hastie, T., 674,756,759,1004, 
1008 
Haugeland, J., 2,29,951,966, 
1008 
Haussler, D., 675,709,757,758, 
989,991,993,1008 
Havelund, K., 309,1008 
Hayes, P. J., 29, 364,365,367, 
368,965,1003,1008, 
1021 
Hayes-Roth, F., 580,1002 
head (of a clause), 218,287 
hearer, 790 
HEARSAY-11, 580 
Hearst, M. A., 858, 861, 1026, 
1033 
Heath Robinson, 14 
heavy-tailed distribution, 132 
Heawood, P., 950 
Hebb, D. O., 16,20,785,1008 
Heckerman, D., 26,28,525,529, 
531,532,579,609,755, 
756,993,1008,1010, 
1033,1036 
hedonic calculus, 608 
Heim, I., 828,1008 
Heinz, E. A., 188, I008 
Held, M., 131,1008 
Helmert, M., 41 1,1009 
Helmholtz, H., 12, 895 
Hempel, C., 6 
Henderson, T. C., 146, 156,1023 
Hendler, J., 364,412,456,987, 
990,1002 
Hendrix, G. G., 352,1009 
Henrion, M., 56,501,530,609, 
1009,101 0, I029 
Henry, O., 428 
Henzinger, M., 847,859,1035 
Henzinger, T. A., 55,1009 
Hephaistos, 939 
Herbrand base, 301 
Herbrand universe, 301,3 11 
Herbrand's theorem, 301,311 
Herbrand, J., 234, 274, 301, 31 1, 
1009 
Herskovits, E., 756,997 
Hessian, 122 
heuristic, 129 
admissible, 97 
composite, 108 
degree, 144, 156 
domain-independent, 376 
empty-delete-list, 387 
for planning, 386-387 
function, 95, 105-1 10, 376 
least-constraining-value, 144 
level sum, 398 
Manhattan, 106 
max-level, 398 
rnin-conflicts, 150 
minimum remaining values, 
143,156 
null move, 181 
search, see search, heuristic 
set-level, 398 
straight-line, 95 
Heuristic Programming Project 
(HPP), 23 
Hewitt, C., 312,313,1009 
Hex, 189 
hexapod, 930 
hidden Markov model, 26,537, 
549,549-551,559,578, 
579,730-731 
hidden unit, 739 
hidden variable, 504 
hierarchical decomposition, 422 
hierarchical task network (HTN), 
422 
Hierholzer, C., 133,1009 
HIGH, 698 
higher-order logic, 244 
Hilbert, D., 8 
Hilgard, E. R., 785,1009 
hill climbing, 111, 136 
first-choice, 113 
random-restart, 114 
stochastic, 113 
HILL-CLIMBING, 112,222 
hindsight, 542 
Hingorani, S. L., 579,997 
Hintikka, J., 366,1009 
Hinton, G. E., 25, 133,757,759, 
1009,1031,1032 
HipNav, 28 
Hirsh, H., 708,1009 
Hirst, G., 829, 1009 
hit list, 846 
Hitachi, 430 
HITECH, 187 
HMM, 549,559,580 
Ho, Y.-C., 22,757,993 
Hoane, A. J., 181, 188,994 
Hobbs, J. R., 369, 822, 823, 829, 
860,1009 
Hobbs, T., 6

## [trang 1088]

Index 
Hockey, B. A., 828,1000 
Hodges, J. L., 756,1003 
Hoff, M. E., 20,766,785,1041 
Hoffman, J., 411,1015 
Hoffinann, J., 41 1,1009 
Hogan, N., 941,1009 
holistic context, 951 
Holland, J. H., 132, 133,1009, 
1023 
Holldobler, S., 365,1009 
Hollerbach, J. M., 941,1002 
Holloway, J., 187,1024 
Holzmann, G. J., 309,1009 
homeostatic, 757 
Homo sapiens, 1 
homophone, 568 
Hon, H., 580,1010 
Honavar, V., 830,1027 
Hong, J., 674, I022 
Hood, 
A,, 10,1009 
Hopcroft, J., 941,983,987,1033 
Hopfield network, 758 
Hopfield? J. J., 25, 758, 1009 
Hopkins Beast, 940 
horizon, 865 
horizon effect, 174 
Horn clause, 217,306, 701 
Horn form, 218,234 
Horn, 
A,, 234,1010 
Horn, B. K. P., 
896? 897,1010 
Homing, J. J., 1010 
Horowitz, E., 89,1010 
Horowitz, M., 309,1026 
Horrocks, J. C., 488,998 
horse, 954 
Horswill, I., 934,942, 1010 
Horvitz, E. J., 26, 56, 529,532, 
609,971,972,1010, I033 
Hovel, D., 529,532,1010 
Hovy, E., 829,1010 
Howard, R. A., 597,608,609, 
644,1010,1022 
Howe, 
A,, 409,1005 
HSCP, 457 
HSU, F.-H., 181, 187, 188,994, 
1010 
HTML, 849 
HTN, see hierarchical task 
network 
Huang, T., 579,1010 
Huang, X. D., 580,1010 
Hubble Space Telescope, 140, 
150,417,456 
Hubel, D. H., 897,1010 
Huber, M., 940,996 
Huddleston, R. D., 828, 1010 
Huffman, D. A., 19,882,897, 
1011 
Huffman, S., 940,996 
Hughes, B. D., 126,1011 
HUGIN, 529,579 
Huhns, M. N., 56,1011 
human judgment, 523,531,592 
human performance, 1 
human preference, 6 17 
humanoid robot, 902 
Hume, D., 6,1011 
Hungarian algorithm, 889 
Hunsberger, L., 641,646,1011 
Hunt, E. B., 674,1011 
Hunter, L., 756,1011 
Hurwicz, L., 646,1011 
Hutchins, W. J., 860,1011 
Huttenlocher, D. P., 897,1011 
Huygens, C., 487,645,1011 
Hwa, R., 859,1011 
Hwang, C. H., 364,828,1011 
hybrid architecture, 932 
hyperparameter, 721 
hypertree width, 5 10 
hypothesis, 651 
approximately correct, 669 
consistent, 651 
null, 662 
prior, 713 
space, 651,679 
Hyun, S., 940,999 
i.i.d. (independently and 
identically distributed), 
713 
IBM, 
 17,18,27,181,580,855 
IBM 704 computer, 182 
ice cream, 465 
1D3,709 
IDA*, see search, iterative 
deepening AX 
identification in the limit, 672 
identity theory, 965 
IEEE, 364 
ignorance, 523,525 
practical, 464 
theoretical, 464 
IJCAI (International Joint 
Conference on AI), 30 
ILP, see logic programming, 
inductive 
image, 865 
formation, 865-869, 894 
processing, 894 
retrieval, 885 
segmentation, 872-873,885 
imaging sensor, 904 
implementation level, 196 
implication, 205 
implicative normal form, 238 
implicit effect, 332 
importance sampling, 530 
incompleteness 
theorem, 8,302,949 
inconsistent support, 397 
incorporation, 795 
incremental learning, 683 
independence, 
478,477-479,48 1, 
486 
absolute, 478 
conditional, 499 
marginal, 478 
independent subproblems, 152 
indeterminacy 
bounded, 430 
unbounded, 431 
indexical, 817 
indexing, 279,278-279 
inverted, 846 
India, 16, 156,363 
indicator variable, 743 
indifference, principle of, 472, 
487 
individual (in genetic algorithms), 
116 
individuation, 327 
induction, 6,65 1 
constructive, 700 
mathematical, 8 
problem of, 651 
inductive inference 
pure, 651 
inductive learning, see learning 
inductive logic programming 
(ILP), 709 
Indyk, P., 756,1011 
inequality constraints, 394 
INFER, 307,307 
inference, 195,272 
probabilistic, 475,475-477, 
492 
procedure, 262 
rule, 211,233 
inferential equivalence, 274 
infinite horizon, 616 
infinite horizon problems, 644 
influence diagram, see decision 
network 
information

## [trang 1089]

Index 
extraction, 848-850,858 
gain, 660,662 
gathering, 37,924 
retrieval, 346, 846848,859 
theory, 659,659-660,674 
value, 600, 609 
information extraction, 848 
information retrieval, 840 
information value, see value of 
information 
INFORMATION-GATHERING- 
AGENT, 
603 
informed search, see search, 
informed 
Ingerman, P. Z., 827,1011 
inheritance, 323,323,350,373 
multiple, 350 
INIT, 799 
initial state, 62, 87, 162 
INITIAL-PLANNING-GRAPH, 399 
INITIAL-STATE, 72,77,83, 102, 
112,116,435 
INITIALIZER, 803 
Inoue, K., 705,101 1 
input resolution, 305 
INSERT, 71,72,83 
INSERT-ALL, 71,72,83 
inside-outside algorithm, 839 
insurance premium, 591 
integrability, 881 
integrity constraints, 218 
intelligence, 1,32 
intention (discourse), 792 
intentional stance, 966 
intentional state, 955 
intentionality, 953,965,966 
intercausal reasoning, see 
reasoning 
interleaving (actions), 410 
interleaving (search and action), 
87 
interlingua, 852 
intermediate form, 814 
internal state, 48 
Internet, 26 
Internet search, 346 
Internet shopping, 344-349 
INTERPLAN, 410 
INTERPRET-INPUT, 47 
interpretation, 246 
intended, 246 
pragmatic, 794,815-8 17 
semantic, 794 
interreflections, 881 
interval, 335,338-339 
Intille, S., 579,1011 
intractability, 8,21,30 
intrinsic property, 328 
introspection, 3, 13 
inverse entailment, see entailment, 
inverse 
inverse game theory, 640 
inverse kinematics, 917 
inverse link, 351 
inverse method, 3 12 
inverse resolution, see resolution, 
inverse 
inverted pendulum, 780 
Inza, I., 133, 136,1017 
IPEM, 458 
IPL, 17 
IPP, 41 1 
IQ test, 19, 30 
irrationality, 2, 587, 608 
IS-A links, 366 
Isard, M., 568,579,1011 
ISIS, 455 
Israel, D., 860,1009 
Italian, 851 
Italy, 487 
ITEP chess program, 187 
iterative deepening, see search, 
iterative deepening 
iterative expansion, 131 
ITERATIVE-DEEPENING- 
SEARCH, 78, 
107 
ITOU, 709 
IxTET, 41 1 
Jaakkola, T., 530,531,580,787, 
1011,1012,1033 
Jackel, L., 758,897,1017, 1018 
Jacquard loom, 14 
Jacquard, J., 14 
Jaffar, J., 313,1011 
Jaguar, 455 
Jahr, M., 856,1005 
James, H., 13 
James, W., 13 
janitorial science, 35 
Japan, 24 
Jhkowski, S., 31 1,1011 
Jaumard, B., 235,1007 
Jeavons, P., 158,1027 
Jefferson, G., 952,1011 
Jeffrey, R. C., 315,487,608,992, 
1011 
Jeffreys, H., 858,1011 
Jelinek, E, 580,858,860,993, 
1011,1012 
Jenkin, M., 942,1001 
Jennings, H. S., 13,1012 
Jensen, F., 529,988 
Jensen, E V., 529,532,988,1012 
Jespersen, O., 828,1012 
Jevons, W. S., 234,709,1012 
Jimenez, P., 457,1012 
Joachims, T., 757,860,1012 
job shop scheduling, 417,417 
Johnson, C. R., 56,994 
Johnson, D. S., 983,1004 
Johnson, M., 829,830,833,992, 
1001,1017 
Johnson, W. W., 88, I012 
Johnson-Laird, P. N., 29,1012 
Johnston, M. D., 132, 157,456, 
1012,1023 
join tree, 510 
joint action, 451 
joint intention, 454 
joint plan, 450 
joint probability distribution, 469 
full, 
469,486,492,495-498 
Jones, M., 897,1039 
Jones, N. D., 708,1012 
Jones, R., 312,1012 
Jonsson, A., 
27,55,455,1012 
Jordan, M. I., 530-532,579,580, 
645,758,783,787, 858, 
991,1005,1011,1012, 
1024,1025,1033,1036 
Joshi, A. K., 828, 830,1007, 
1012,1033 
Joskowicz, L., 368,1032 
Joslin, D., 410,1012 
Jouannaud, J.-P., 3 14,1012 
Joule, J., 706 
JTMS, see truth maintenance 
system, justification-based 
Juang, B.-H., 580,1030 
Judd, J. S., 758,1012 
Juels, A., 133,1012 
Julesz, B., 896,1012 
junction type, 883 
Jurafsky, D., 29,580, 829,830, 
861,1012 
justification (in a JTMS), 361 
justification (in a stable model), 
357 
k-DL (decision list), 671 
k-DT (decision tree), 67 1 
K-means algorithm, 846

## [trang 1090]

Index 
Kadane, J. B., 645,1013 
Kaelbling, L. P., 236,644,645, 
788,942,994,999,1013 
Kager, R., 829,1013 
Kahneman, D., 2,498,592,1013, 
1039 
Kaindl, H., 131, 1013 
Kalah, 187 
Kalman filter, 537,551,551-559, 
578,579 
switching, 558 
Kalman gain matrix, 556 
Kalman, R., 551,578,1013 
Kambhampati, S., 410,411,455, 
456,1000,1013,1025 
Kameya, Y., 53 1,1033 
Kameyama, M., 860,1009 
Kan, 
A,, 88,421,1017 
Kanade, T., 28,876,896,1000, 
1038 
Kanal, L. N., 131,532, 1013, 
1016,1025 
Kanazawa, K., 579,645,756,940, 
991,999,1013,1032 
Kanefsky, B., 9, 157,235, 995 
Kanoui, H., 267,313,996 
Kant, E., 3 12,993 
Kaplan, D., 366,1013 
Kaplan, R., 805, 828, 860,991, 
1021 
Karmarkar, N., 132,1013 
Karmiloff-Smith, A., 830,1001 
Karp, R. M., 9,88,131,983, 
1008,1013 
Karypis, G., 846,1036 
Kasami, T., 828,1013 
Kasparov, G., 27, 180, 181,1013 
Kasper, R. T., 829,989,1013 
Kassirei-, J. P., 488, 1006 
Kaufmann, M., 3 15,1013 
Kautz, D., 456,999 
Kautz, H., 132,235,411, 1006, 
1013, I034 
Kavraki, L., 941, I013 
Kay, A. R., 11,1026 
Kay, M., 580,851,860,991,1013 
Kaye, R., 235,1013 
KB, see knowledge base 
KB-AGENT, 196 
KBIL, see inductive learning, 
knowledge-based 
Keane, M. A., 133,1016 
Kearns, M., 645,675,786,1013, 
1014 
Kedar-Cabelli, S., 708, 1023 
Keene, R., 27,1006 
Keeney, R. L., 592,597,608, 
1014 
Kehler, A., 829, 1014 
Keil, F. C., 3,29,966,1041 
Keim, G. 
A,, 28,158,1019 
Keller, R., 708,1023 
Kelly, J., 756, 995 
Kernp, M., 895,1014 
Kernpe, A. B., 950 
Kenley, C. R., 529,1034 
Kent, C., 341 
Kepler, J., 895 
Kern, C., 315,1014 
kernel function, 735,75 1 
polynomial, 751 
kernel machine, 749,749-752 
kernel model, 735,735-736 
kernelization, 752 
Kernighan, B. W., 88,1019 
Keynes, J. M., 487,1014 
Khatib, O., 941, I014 
Khorsand, A., 13 1,1013 
kidnapping problem, 908 
KIDS, 315 
Kietz, J.-U., 709, 1014 
Kilimanjaro, 790 
Kim, J. H., 529,1014 
kinematic state, 904 
kinematics, 917 
King, R. D., 706,707,1014, ,1036 
kinship domain, 254-256 
Kirby, M., 897,1035 
Kirchner, C., 314,1012 
Kirkpatrick, S., 132, 157,235, 
1014 
Kirman, J., 644,999 
Kirousis, L. M., 897,1014 
Kitano, H., 940, 1014 
Kjaerulff, U., 579,1014 
KL-ONE, 367 
Klein, D., 859, 1014 
Kleinberg, J. M., 859,1014 
Klempner, G., 532,1024 
Knight, K., 2, 856, 860-862, 
1005,101 4,1030,1042 
Knoblock, C. A., 88,409,456, 
994,1005,1014 
knowing that, 343 
knowing what, 343 
knowing whether, 343 
knowledge 
acquisition, 23,261 
and action, 7, 344 
background, 196 
base, 195, 232,268 
based system, 22-24,776 
commonsense, 19 
diagnostic, 480 
effect, 344 
engineering, 260, 260-266, 
320,496 
for decision-theoretic 
systems, 605 
level, 196,233 
map, see Bayesian network 
model-based, 48 1 
precondition, 344 
prior, 37 
proposition, 230 
representation, 3, 16, 19,24, 
240-244,320-374 
analogical, 268 
in CSPs, 137 
language, 195,232,240 
uncertain, 492495 
source, 580 
Knuth, D. E., 187, 314, 827, 941, 
983,1007,1014 
Koditschek, D., 941,1014 
Koehler, J., 41 1, 1015 
Koenderink, J. J., 896, 897, 1015 
Koenig, S., 89, 134,644,940, 
101 5,1035 
Kohn, W., 314,1015 
Koller, D., 488,531, 579, 580, 
646,756, 860, 940,988, 
991,992,1010,1013, 
1015,1023,1032 
Kolmogorov complexity, 675 
Kolmnogorov's axioms, 471 
Kolmogorov, A. N., 487,578, 
675, 1015 
Kolodner, J., 24,708, 829,1015 
Kondrak, G., 157, 158, 1015 
Konolige, K., 366, 367,458,942, 
993,1015 
Koopmans, T. C., 644, 1015 
Koren., Y., 941, 992 
Korf,R.E.,89, 131, 134, 188, 
410,1015, 1016,1028 
Kortenkamp, D., 940, 942, 996, 
1016 
Koss, F., 940, 996 
Kotok, A., 187,1016 
Koutsoupias, E.; 132,235,1016 
Kowalski form, 295 
Kowalski, R., 267, 289,295, 3 13, 
314,364,365,367,1016, 
1032,1039

## [trang 1091]

Koza, J. R., 133,1016 
KPML (generation program), 829 
Kramnik, V., 18 1 
Kratzer, A., 828, 1008 
Kraus, S., 458,1016 
Kraus, W. F., 133,1019 
Krauss, P., 531,1034 
Kripke, S. 
A,, 366,1016 
Krishnan, T., 756,1022 
Krovetz, R., 859,1016 
Kruppa, E., 895,1016 
KRYPTON, 367 
Ktesibios, 15 
Kucera, H., 859, 1003 
Kuehner, D., 313,1016 
Kuhn, H. W., 646,1016 
Kuhns, J.-L., 859, 1020 
Kuijpers, C., 133, 136,1017 
Kuipers, B. J., 940,1016 
Kukich, K., 859,1016 
Kulikowski, C. A., 675,1040 
Kumar, P. R., 55, 1016 
Kumar, V., 131, 158,846,1013, 
1016,1025,1036 
Kuniyoshi, Y., 940,1014 
Kuper, G. M., 313, I016 
Kurzweil, R., 2,963,1016 
Kyburg, H. E., 488,1017 
label (in plans), 436,460 
Ladkin, P., 365,1017 
Ladner, R. E., 364,1003 
Lafferty, J., 859, 1017 
Laguna, M., 132,1006 
Laird, J. E., 27, 286,312,456, 
708,971,1012,10I7 
Laird, N., 579,756,1000 
Laird, P., 132, 157,1023 
Lakemeyer, G., 940,994 
Lakoff, G., 363,829,1017 
Lamarck, J. B., 120,1017 
Lambertian surface, 868, 880, 898 
Landauer, T. K., 858,999 
landmark, 909 
landscape (in state space), 111 
Langley, P., 7 10,101 7 
Langlotz, C. P., 26,1010 
Langton, C., 133,1017 
language, 790,791-792 
abhors synonymy, 844 
as action, 827 
analysis, 794 
formal, 791 
generation, 792 
model, 568,841,854,856 
in disambiguation, 821 
natural, 5,241,791 
perception, 794 
processing, 16,790-862 
situated, 826 
and thought, 243 
translation, 21, 694, 850-857 
understanding, 19,23 
Lansky, A. L., 458,1005 
Laplace, P., 9,472,487,523,1017 
Lappin, S., 829,1017 
Lari, K., 859,1017 
Larkey, P. D., 645,1013 
Larrafiaga, P., 133, 136, 1017 
Larsen, B., 529,1017 
Larson, G., 687 
Laruelle, H., 41 1, 455, 1005 
Lassez, J.-L., 3 13, I01 1 
Lassila, O., 364, 990 
latent Dirichlet allocation, 858 
latent semantic indexing, 858 
latent variable, 724 
Latombe, J.-C., 455,941,1000, 
1013,1017,1043 
lattice theory, 309 
Laugherty, K., 828,1007 
Lauritzen, S., 529,532,608,755, 
756,101 7,1026,1036 
LavraC, N., 674,705,709,101 7, 
1022 
LAWALY, 456 
Lawler, E. L., 88, 131,421,101 7 
laws of thought, 4 
layers, 739 
Lazanas, A., 941,101 7 
laziness, 463 
La Mettrie, J. O., 961,965, 1017 
La Mura, P., 608,101 7 
LCF, 267 
Leacock, C., 949,994 
leaf node, 70 
leak node, 500 
LEANTAP, 315 
Leaper, D. J., 488,998 
leaping to conclusions, 687 
learning, 37,54, 197,649,949, 
952 
action-value, 764 
active, 764 
assessing performance, 
660-66 1 
Bayesian, 713,713-714,754 
Bayesian network, 722-724 
blocks-world, 19 
cart-pole problem, 780 
checkers, 18 
computational theory, 137,668 
curve, 660 
decision lists, 670-67 1 
decision trees, 653-659 
determinations, 695 
element, 52 
ensemble, 664,664-668 
explanation-based, 690-694 
game-playing, 780 
grammar, 824-834 
heuristics, 109-1 10 
hidden Markov model, 730-73 1 
hidden variables, 730 
with hidden variables, 727 
incremental, 683,687 
inductive, 651453,673 
knowledge-based, 689, 698, 
707 
instance-based, 733,733 
knowledge in, 686-690 
linearly separable functions, 
741-743 
logical, 678-686 
MAP, 7 14-7 15 
maximum likelihood, 7 16-720 
metalevel, 105 
naive Bayes, 718 
neural network, 748 
new predicates, 700,706 
noise, 661-663 
nonparametric, 733 
online, 778 
PAC, 668,675,694 
parameter, 716,720-722,733 
passive, 764 
Q, 764 
Q, 776,782 
rate, 769,776 
reinforcement, 763-789 
relevance-based, 694-697 
restaurant problem, 654 
statistical, 712-7 15 
supervised, 885 
temporal difference, 767-771 
to search, 104-105 
top-down, 70 1-703 
unsupervised, 650,725-727 
utility functions, 764 
weak, 666 
Leass, H. J., 829,1017 
least commitment, 387,683 
least-constraining-value heuristic, 
144 
LeCun, Y., 758,897,1018

## [trang 1092]

Lederberg, J., 23,363,1002,1019 
Lee, K.-F., 580,1039 
Lee, R. C.-T., 315,995 
Lee, T.-M., 1 1, 1026 
Leech, G., 828,859,1018, I030 
Lefkovitz, D., 189,1018 
left-comer parser, 802 
left-recursive rules, 799 
legal reasoning, 31 
LEGAL-ACTIONS, 89 
Lehmann, D., 458,1016 
Leibniz, G. W., 6, 119,234,487, 
645 
Leimer, H., 529,1017 
Leipzig, 12 
Leiserson, C. E., 983,997 
Lernmer, J. F., 532,1013 
Lenat, D. B., 363,372,710,998, 
1018 
LENGTH, 119,399,643,801,977 
lens, 866 
lens system, 866-867 
Lenstra, J. K., 88, 421,456, 1017, 
1039 
Lenzerini, M., 367,994 
Leonard, H. S., 365,1018 
Leonard, J. J., 940,1018 
Leone, N., 158,313,367,1001, 
1006 
Lesh, N., 457,1002 
LeSniewski, S., 365,1018 
Lespkrance, Y., 365,934,998, 
I018 
Lesser, V. R., 458, 580,1001, 
1002 
Lettvin, J. Y., 893,1018 
Letr,R.,314,1018 
level (in planning graphs), 395 
level cost, 397 
leveled off (planning graph), 397 
Levesque, H. J., 132,235,365, 
367,369,458,934,992, 
996,998,101 8,1034 
Levitt, G. M., 186,1018 
Levitt, T. S., 940, 1016 
Levy, D. N. L., 189,1018 
Lewis, D. D., 860,1018 
Lewis, D. K., 55,828,965,1018 
Lewis, R. 
A,, 707,1014 
LEX, 674,686 
lexicalized PCFG, 837, 859 
lexicon, 795, 828 
Le Cun, Y., 758,1017 
LFG, see grammar, 
lexical-functional 
Li, C. M., 235,1018 
Li, M., 675,1018 
liability, 962 
Lieberman, L., 896,989 
LIFE, 314 
life insurance, 592 
LIFO queue, 75 
Lifschitz, V., 367, 368,409, 1005, 
1018 
lifting, 276,275-279 
lifting lemma, 300, 303 
light, 867-868 
Lighthill report, 22,24 
Lighthill, J., 22, 1018 
likelihood, 541, 713 
likelihood weighting, 514,528, 
530,565 
LIKELIHOOD-WEIGHTING, 514, 
515 
limb (in a scene), 882 
limited rationality, 5 
Lin, D., 757,993 
Lin, F., 365,934,1018 
Lin, S., 88, 130,1019 
Linden, T. A., 457,1019 
Lindsay, R. K., 363,860,1019 
line label, 882 
line labeling, 882 
line search, 121 
linear 
algebra, 979-981 
constraint, 139 
Gaussian, 502,529,552 
input resolution, 308 
interpolation smoothing, 835 
programming, 132,638 
regression, 720 
resolution, 305,705 
separability, 741,755 
separator, 740,749 
optimal, 749 
linear programming, 122, 140 
linearization, 388,912 
Linguistic String Project, 828 
linguistics, 16,29 
computational, 16 
linkage constraints, 917 
LINKS, 424 
Linnaeus, 363 
LINUS, 705 
Lipkis, T. A., 367,1033 
liquid event, see event, liqui~d 
liquids, 368 
Lisp, 18, 248,343, 670, 934 
LIST?, 278 
lists, 257 
literal (sentence), 204 
Littman, M. L., 28, 133, 158,457, 
645,646,788,987,994, 
1013,1019, 1020 
Liu, J. S., 579,1019 
Liu, W., 756,995 
lizard toasting, 688 
Lloyd, E. K., 156,991 
Lloyd, J. W., 3 13,1019 
local beam search, 115 
local search, 110,223 
locality, 230, 524 
localization, 908 
Markov, 940 
locally structured system, 496 
Locke, J., 6,827,1019 
Locke, W. N., 860,1019 
locking, 308 
Lodge, D., 974,1019 
Loebner prize, 30 
log likelihood, 716 
Logemann, G., 221,235,998 
logic, 4,7,200-204 
atoms, 248 
default, 359 
dynamic, 364 
equality, 253 
first-order, 240, 240-271 
inference, 272-275 
semantics, 245 
syntax, 245 
fuzzy, 464,524,526-527,532 
higher-order, 244 
inductive, 472,488,488 
interpretations, 246-247 
modal, 342,366 
model preference, 358 
models, 245-246 
nonrnonotonic, 358 
notation, 4 
propositional, 195,204-21 1, 
24 1 
inference, 208-223 
semantics, 206-207 
syntax, 204-206 
quantifier, 249-252 
resolution, 213-217 
sampling, 530 
temporal, 244, 364 
terms, 248 
variable, 290 
logic programming, 267, 
289-295,313 
constraint, 294, 294-295, 313

## [trang 1093]

inductive (ILP), 689,697-703, 
707 
tabled, 294,294,3 13 
Logic Theorist, 17,234 
logic Theorist, 17 
logical 
agent, 195 
connective, 16,204,249 
inference, 202,272-3 19 
minimization, 325 
omniscience, 343 
piano, 234 
positivism, 6 
reasoning, 21 1-224 
logicism, 4 
Logistello, 182 
logistic function, 738 
logit distribution, 503,530 
Lohn, J. D., 133,1019 
London, 14 
long compound names, 264 
Long, D., 41 1,1003 
long-distance dependencies, 81 7 
long-term memory, 286 
Longuet-Higgins, H. C., 1019 
Look ma, no hands, 18 
LOOKUP, 45 
lookup table, 748 
loopy propagation, 531 
Lotem, A., 41 1, I039 
lottery, 586, 610 
standard, 593 
love, 949 
Lovejoy, W. S., 645,1019 
Lovelace, A., 14 
Loveland, D., 221,235,313-315, 
998,1019 
Lowe, D. G., 897,1019 
Lowenheim, L., 267 
Lowenheim, L., 267,1019 
Lowerre, B. T., 132,580,1019 
Lowrance, J. D., 458,532,1032, 
1041 
Lowry, M., 309,1008 
Lowry, M. R., 315,1019 
Loyd, S., 88,1019 
Lozano-Perez, T., 94 1,993,1019, 
1040 
LPG, 41 1 
LRTA*, 127,134 
LRTA*-AGENT, 128,128 
LRTA*-COST, 128,128 
LSTD, 786 
LT, 17 
Luby, M., 114, 530, 580, 997, 
1019 
Lucas, J. R., 949,950,1019 
Lucas, P., 532,605,1019 
Luce, D. R., 10,646,1019 
Luger, G. E, 30,1020 
Lugosi, G., 755,1000 
Lull, R., 6 
LUNAR, 828 
Luong, Q.-T., 896,1002 
Lusk, E., 315,1042 
MA*, see search, 
memory-bounded A* 
MAC, 146,149,157 
MacHack 6, 187 
machine evolution, 22 
machine learning, 3,5 
machine translation, see Ianguage, 
translation, 3 1, 850-857 
statistical, 853-857 
Machover, M., 267,990 
MacKay, D. J. C., 531,758,1020, 
1022 
Mackworth, A. K., 2,27,55, 146, 
156, 158,897,1004,1020, 
1029 
macrop (macro operator), 456 
Madigan, C. E, 235,1024 
magic set, 287 
Mahalanobis distance, 735 
Mahanti, A., 134,1020 
Mahaviracarya, 487 
Maier, D., 157, 313,989, 990 
Majercik, S. M., 457,1020 
majority function, 655,740 
MAJORITY-VALUE, 658 
MAKE-ACTION-QUERY, 196 
MAKE-ACTION-SENTENCE, 196 
MAKE-NODE, 72,77,83, 102, 
112,116 
MAKE-PERCEPT-SENTENCE, 
196 
MAKE-QUEUE, 71 
Makov, U. E., 756,1038 
Mali, A. D., 456,1013 
Malik, J., 579,758,873, 875,880, 
896,897,990,999,1010, 
1020,1034 
Malik, S., 235,1024 
Mandela, N., 885 
Manhattan, see heuristic, 
Manhattan 
manipulator, 901 
Mann, W. C., 829,1020 
Manna, Z., 267,314,315,1020 
Manning, C. D., 859,861,1014, 
1020 
Manolios, P., 315,1013 
Mansour, Y., 645,787,1013,1037 
MAP (maximum a posteriori), 
714 
Marais, H., 847, 859, 1035 
Marbach, P., 787,1020 
Marcinkiewicz, M. A., 859,1020 
Marcu, D., 856,1005 
Marcus, M. P., 859,1020 
margin, 749 
marginalization, 475 
Marin, J., 674,1011 
Markov 
assumption, 539,578 
blanket, 499, 536 
chain, 517,539 
chain Monte Carlo, 516, 
5 16-519,528,530,565 
decision process 
partially observable 
(POMDP), 626,625-628, 
645 
decision process (MDP), 10, 
615,643,645,763 
process, 539 
first-order, 539 
property, 547, 578, 614 
Markov, A. A., 578,858,1020 
Maron, M. E., 488,859,1020 
Marr, D., 897,1020 
Marriott, K., 157, 158,314,1020 
Marsland, A. T., 189,1020 
Martelli, A., 131, 314, 1020 
Marthi, B., 580,1020 
Martin, J. H., 29, 580, 829, 830, 
861,1012,1020 
Martin, N., 312,993 
Martin, P., 456,829, 1009,1020 
Maslov, S. Y., 3 12,1021 
Mason, M., 89,456,941,942, 
1002,1019,1021 
mass noun, 328 
mass spectrometer, 22 
Mataric, M. J., 942, 1021 
Mateis, C., 367, 1001 
material advantage, 173 
material value, 172 
materialism, 6,954,965 
eliminative, 965 
Mates, B., 234,1021 
mathematical induction schema, 
302

## [trang 1094]

mathematics, 7-9, 18,29 
Matheson, J. E., 597,608,1010, 
1022 
matrix, 980 
Maturana, H. R., 893,1018 
Mauchly, J., 14 
MAX, 166,170 
max norm, 622 
MAX-VALUE, 166,166,170,170 
maximin, 635 
maximin equilibrium, 636 
maximum 
global, 111 
local, 113 
maximum a posteriori, 714 
maximum expected utility, 585, 
588,607 
maximum likelihood, 715, 
7 16-720 
Maxwell, J., 523, 805, 828, 895, 
1021 
Mayer, A., 131, 135,1008 
Mayne, D. Q., 579,1007 
Mazumder, P., 88,1034 
McAllester, D. A., 25, 188,308, 
368,410,411,787, 828, 
1013,1021,1037 
MCC, 24 
McCarthy, J., 17, 18,55,233,267, 
31 1,341, 364,367,959, 
1021 
McCartney, R. D., 315,1019 
McCawley, J. D., 828,1021 
McClelland, J. L., 25,1032 
McConnell-Ginet, S., 29, 828,995 
McCulloch, W. S., 15, 16,20, 
236,737,738,757, 893, 
1018,1021 
McCune, W., 306,309,314,1021 
McDermott, D., 2, 312,350, 367, 
409,411,456,457,995, 
1005,1021 
McDennott, J., 24,286,312,1021 
McDonald, R., 242 
McEliece, R. J., 531,1022 
McGill, M. J., 755, 859, 1033 
McGregor, J. J., 156, I022 
McGuinness, D. L., 353, 367,992 
McKeown, K., 829,1022 
McLachlan, G. J., 756,1022 
MCMC, see Markov chain Monte 
Carlo 
MCMC-ASK, 517,518 
McMillan, K. L., 41 1,1022 
McNealy, S., 962 
MDL, see minimum description 
length 
MDP, see Markov decision 
process 
mean field approximation, 530 
measure, 325 
measurement, 325-327 
mechanism, 641 
strategy-proof, 642 
mechanism design, 640,6410-643 
medical diagnosis, 23, 28, '188, 
530 
Meehan, J., 312,995 
Meehl, P., 949,1007,1022 
Meet (interval relation), 339 
Megarian school, 234,364 
megavariable, 549 
Meggido, N., 646,1015 
MelCuk, I. A., 828,1022 
Mellish, C. S., 314,996 
memoization, 293,310,690 
memory, 243 
memory requirements, 74, 78 
memory-based translation, 1552 
MEMS, 969 
Mendel, G., 120,1022 
meningitis, 480490 
mental model, in disambiguation, 
821 
mental objects, 341-344 
mental states, 954 
Mercer's theorem, 751 
Mercer, J., 75 1,1022 
Mercer, R. L., 854, 858,860,993, 
1012 
mereology, 365 
Merkhofer, M. M., 608,1022 
MERLIN, 366 
Merlin, P. M., 313, 995 
M~~~-DENDRAL, 674,686 
metadata, 844 
metalevel state space, 104 
metaphor, 819, 829 
metaphysics, 6 
metareasoning, 184 
decision-theoretic, 971 
metarule, 295 
metonymy, 819, 829 
Metropolis algorithm, 132, 530 
Metropolis, N., 132, 530, PO22 
MEU, see maximum expected 
utility 
MCzard, M., 758,1022 
MGONZ, 948 
MGSS*, 188 
MGU (most general unifier), 277, 
279,303,316 
Michalski, R. S., 674, 675,1022 
Michaylov, S., 313,1011 
Michel, S., 861, 1022 
Michie, D., 29,68, 130, 13 1, 189, 
456,675,780,785,941, 
1000,1022 
MICRO-PLANNER, 312 
micromort, 593,608,611 
Microsoft, 529,532,848 
microworld, 19, 19,21 
Middleton, B., 501,1029 
Milgrom, P., 646,1022 
Mill, J. S., 7, 674,680,1022 
Miller, A. C., 608, 1022 
Miller, D., 455,999 
million queens problem, 150 
Millstein, T., 4 1 1, 1002 
Milner, A. J., 267,1006 
MIN, 166,170 
MIN-CONFLICTS, 151,151,223 
min-conflicts, see heuristic, 
min-conflicts, 157 
MIN-VALUE, 166,166,170,170 
mind, 2,964 
dualistic view, 965 
and mysticism, 12 
philosophy of, 964,966 
as physical system, 6 
theory of, 3 
mind-body problem, 954, 
954-956 
minesweeper, 235,238 
minimal model, 355,359 
MINIMAL-CONSISTENT-DET, 
696,696 
MINIMAX, 170 
minimax, see search, minimax 
minimax algorithm, 165,434,635 
minimax decision, 165 
minimax value, 163 
MINIMAX-DECISION, 166, 171 
minimum 
global, 111 
local, 113 
minimum description length, 675, 
715 
minimum remaining values, 143 
minimum slack, 421 
minimum spanning tree, 13 1, 135 
Minker, J., 312, 1004 
Minsky, M. L., 17, 19,22,24, 29, 
366,529,757,1021-1023

## [trang 1095]

Minton, S., 132, 157,456,708, 
994,1023 
missing attribute values, 663 
missionaries and cannibals, 88, 
90,363 
MIT, 17-19,941 
Mitchell, D., 132, 235, 997, 1034 
Mitchell, M., 133, 1023 
Mitchell, T. M., 56,674, 675,686, 
708,971,993,994,1022, 
1023 
Mitkov, R., 829,1023 
mixed strategy, 632 
mixing time, 544 
mixture 
distribution, 725 
of Gaussians, 571,726,728, 
729 
ML, see maximum likelihood 
modal logic, 366 
modal operator, 342, 364 
model, 48,201,266,519 
causal, 498 
kernel, 735 
language, 856 
(in representation), 13 
sensor, 549,554,578 
theory, 267 
transition, 614 
model checking, 202 
model-based reasoning, 260 
Modus Ponens, 211,234,305, 
310,316,342 
Generalized, 276,276 
Moffat, A., 859,1041 
Mohr, R., 146, 156,1023 
Mohri, M., 793,1023 
Moisl, H., 830, 998 
monism, 954 
monitoring, 541 
monkey and bananas, 90,412 
monotone condition, 130 
monotonicity, 212, 358 
monotonicity (of a heuristic), 99 
monotonicity (of preferences), 
588 
Montague, P. R., 786,1023,1033 
Montague, R., 365,366, 828, 
1013,1023 
Montanari, U., 131, 156,314, 
991,1020,1023 
Monte Carlo algorithm, 511 
Monte Carlo localization, 910 
Montemerlo, M., 940,1023 
Mooney, R., 708,830,1000,1023 
Mooney, R. J., 826,830,1023, 
1042 
Moore's Law, 963 
Moore, A. W., 132,786,788,992, 
1013,1023 
Moore, E. E, 89,1023 
Moore, J. D., 456, 829,989,1042 
Moore, J. S., 309, 314, 315,366, 
992,1013,1023 
Moore, R. C., 366, 369,1009, 
1023 
Moravec, H. P., 940,956,963, 
1024 
More, T., 17 
Morgan, J., 458, 827,996 
Morgan, N., 580,1006 
Morgenstem, L., 366,368,1024 
Morgenstem, O., 9, 186,608, 
1039 
Moricz, M., 847, 859,1035 
Morjaria, M. A., 532,1024 
morphing, 889 
Morris, P., 27, 55,455, 1012 
Morrison, E., 186, I024 
Morrison, P., 186, 1024 
Moses, Y., 366,1002 
Moskewicz, M. W., 235,1024 
most constrained variable, 284 
most general unifier (MGU), 277, 
279,303,316 
most likely explanation, 578 
most likely state, 923 
Mosteller, F., 861, 1024 
Mostow, J., 131, 135,1024 
motion, 874-876 
compliant, 924 
guarded, 924 
motion model, 908 
motion parallax, 877,895 
Motzkin, T. S., 757, I024 
Moussouris, J., 187,1024 
Moutarlier, P., 940,1024 
movies 
2001: A Space Odyssey, 529 
A.I., 964 
Attack of the Cat People, 819 
Take the Money and Run, 574 
The Matrix, 962 
The Terminator, 962 
Mozetic, I., 674, 1022 
MPI, see mutual preferential 
independence 
MRS (metalevel reasoning 
system), 295 
MST (minimum spanning tree), 
135 
Muggleton, S. H., 698,705-707, 
709,830,1001,1014, 
1024,1036,1038 
Miiller, M., 189, 1024 
Muller, U., 758, 897,1018 
multiagent planning, 450, 
449-454 
multiagent systems, 632 
multiattribute utility theory, 593, 
608,617 
multibody planning, 45 1-452 
multiply connected network, 509 
Mundy, J., 896,1024 
MUNIN, 529 
Murakami, T., 182 
Murga, R., 133, 136,1017 
Murphy's Law, 86,93 
Murphy, K., 531,579,940,991, 
1024 
Murphy, R., 942,1016,1024 
Muscettola, N., 
27,55,455,456, 
1012,1024 
music, 14 
mutagenicity, 706 
MUTATE, 119 
mutation, 22,118 
mutex, 396 
mutual exclusion, 396 
mutual preferential independence 
(MPI), 596 
mutual utility independence 
(MUI), 597 
MYCIN, 23,525,531 
Myers, K. L., 458,1041 
Myerson, R. B., 646, 1024 
myopic policy, 603 
Myrhaug, B., 366,991,997 
mysticism, 12 
n-armed bandit, 773 
Nadal, J.-P., 758, 1022 
Nagel, T., 965,1024 
naive Bayes, 482,486,488,718, 
728,729,842 
Nalwa, V. S., 12, 897,1025 
Nardi, D., 367,994 
narrow content, 956 
NASA, 27,312,368,407,456, 
532,902 
Nash equilibrium, 634 
Nash, J., 1025 
NASL, 457 
natural deduction, 3 1 1

## [trang 1096]

Index 1067 
natural kind, 326 
natural language, see language, 
natural 
natural numbers, 256 
natural stupidity, 350 
Nau, D. S., 131, 183, 188,411, 
456,1002,1016,1025, 
1036,1039 
Naur, P., 827,1025 
navigation function, 924 
NAVLAB, 27,901 
Nayak, P., 55. 368, 456, 1024, 
1025 
Neal, R., 758, 1025 
Nealy, R., 182 
nearest-neighbor, 733, 888, 890 
nearest-neighbor model, 733-735 
neat vs. scruffy, 25 
Nebel, B., 409,411,1015,1025 
needle in a haystack, 203 
negated literal, 307 
negation, 204 
negation as failure, 290, 357, 
356-358 
negative example, 653 
negligence, 962 
NEIGHBORS, 146 
Nelson, G., 3 14,1025 
NETL, 367 
Netto, E., 88, 1025 
neural computation, see neural 
network 
neural network, 16,20, 25, 182, 
736,736-748 
expressiveness, 16 
feed-forward, 738 
hardware, 17 
learning, 16, 748 
multilayer, 22,744-748,755 
perceptron, 740-743 
probabilistic interpretation of, 
743 
radial basis function, 758 
single layer, see perceptron 
NEURAL-NET-HYPOTHESIS, 
742,746 
neurobiology, 898 
NEUROGAMMON, 189,780 
neuron, 10, 16,957 
Neuroscience, 10 
neuroscience, 10-12,737 
Nevill-Manning, C. G., 824, 830, 
1025 
Nevins, A. J., 312,1025 
NEW-CLAUSE, 702 
NEW-LITERALS, 702,703 
NEW-VARIABLE, 291 
Newborn, M. M., 131,1027 
Newell, A., 3, 17, 18,27,56, 88, 
130, 186, 187,233, 234, 
286, 312, 366,409,456, 
708,971,1017,1023, 
1025,1035,1037 
Newman, P., 940,1000 
Newton, I., 1,45, 1 19, 122, 132, 
541,1025 
Newton-Raphson method, 122 
Ng, A. Y., 645,783,787, 858, 
991,1013,1025 
Nguyen, X., 410,411,1025 
Niblett, T., 709, 996 
Nicholson, 
A,, 579,644, 999, 
1025 
Nielsen, P. E., 312,1012 
Niemela, I., 367, I025 
Nigenda, R. S., 41 1,1025 
Nilsson, D., 608,1026 
Nilsson, N. J., 2,27,29,55, 89, 
130, 135, 187,233,267, 
268, 300, 3 14,409,456, 
457,53 1,708,757,940, 
945,1002,1005,1008, 
1026,1040 
Nine-Men's Morris. 182 
Niranjan, M., 568,998 
NIST, 752 
nitroaromatic compounds, -706 
Nixon diamond, 359 
Nixon, R., 359, 820 
NLP (natural language 
processing), 2, 790-862 
NO-SOLUTION-POSSIBLE, 399 
NOAH, 410,456 
Nobel prize, 10, 1 1, 22 
Noda, I., 940, 1014 
NODE, 72 
node, search, 69 
noise, 657, 661-663,686, 697, 
712 
nominative case, 806 
noncomputability, 8 
nondeterministic, see 
environment, stochastic 
nonepisodic, 41 
nonholonomic, 905 
NONLIN, 410 
nonlinear plan, 4 10 
nonmonotonic logic, 358-360, 
367 
nonmonotonicity, 358 
Nono, 280 
nonterminal symbol, 792,793, 
984 
normal distribution, 982 
standard, 982 
normalization, 476 
NORMALIZE, 477.506,509, 515, 
517 
Norman, D. A., 860,991 
normative theory, 592 
North, O., 280 
North, T., 22,1004 
Norvig, P., 27, 312, 327,499,580, 
829,1013,1026,1032 
notation 
arithmetic, 4 
infix, 256 
logical, 4 
prefix, 256 
noughts and crosses, see 
tic-tac-toe 
noun phrase, 792 
Nourbakhsh, I., 89,1005 
Nowatzyk, A., 187, 1010 
Nowick, S. M., 309, 1026 
Nowlan, S. J., 133,1009 
NP (hard problems), 978-979 
NP (Noun Phrase), 792 
NP-complete, 9. 66, 88, 139,211, 
212, 235, 367, 509,696. 
758, 807, 884, 897, 979, 
979,983 
NSS chess program, 186 
nuclear power, 533 
number theory, 7 10 
Nunberg, G., 829, 1026 
Nussbaum, M. C., 7,965,1026 
Nygaard. K., 366,991, 997 
0() notation, 978 
O'Brien, S., 860, 1029 
O'Reilly, U.-M., 133, 1026 
O'Rorke, P., 709, 1041 
@PLAN, 430,455,456 
object, 248 
composite, 324 
object recognition, 873, 885-892 
object-level state space, 104 
object-oriented programming, 15, 
35 1 
objective case, 806 
objective function, 110, 137

## [trang 1097]

objectivism, 472 
objects, 242 
observable, 4 1 
observation model, 539,626 
observation sentences, 6 
occupancy grid, 940 
occupied space, 918 
occur check, 277,290 
OCCUR-CHECK?, 278 
Ockham's razor, 652,673-675, 
687,703,715 
Ockham, W., 652,674 
octant, 883 
odometry, 904 
Office Assistant, 529 
offline search, 122 
Ogasawara, G., 579,1010 
Ogawa, S., 1 1,1026 
Oglesby, F., 309,314,1007 
Olalainty, B., 455,1004 
Olawsky, D., 457,1026 
Olesen, K. G., 529,530,988, 
1026 
Oliver, R. M., 609, 1026 
Olshen, R. A., 674,993 
Olson, C. F., 897,1026 
Olum, P., 896,1005 
omniscience, 36 
logical, 343 
Omohundro, S., 859,1037 
Oncina, J., 830,994,1026 
one-shot decision, see decision, 
one-shot 
online search, 122, 124 
ONLINE-DFS-AGENT, 125,126, 
127,129 
ONTIC, 308 
ontological commitment, 242, 
266,464,524 
ontological engineering, 320, 
320-322 
ontology, 261, 264 
upper, 321,362 
OP, 278 
opacity, 342 
open class, 796 
Open Mind Initiative, 364 
open preconditions, 389,448 
open world assumption, 403 
open-coding, 291 
open-loop, 61 
open-world assumption, 439 
operationality, 693,693 
operations research, 10, 10,55, 
89, 131,456 
Oppacher, F., 133,1026 
Oppen, D. C., 314,1025 
OPS-5, 286,312 
optical character recognition, 794 
optical flow, 875, 894, 896 
optimal brain damage, 748 
optimal control theory, 132 
optimal controllers, 927 
optimal solution, see solution, 
optimal 
optimality (of a search algorithm), 
71,87 
optimality theory (Linguistics), 
829 
optimally efficient algorithm, 101 
optimism under uncertainty, 127 
optimistic prior, 774 
optimization, see problem, 
optimization 
optimizer, peephole, 429 
OPTIMUM-AIV, 455 
OR-SEARCH, 435,435,461 
orderability, 587 
ordering constraint, 389 
ORDERINGS, 424 
ordinal utility, see utility, ordinal 
Organon, 233,363 
Ormoneit, D., 786,1026 
Ortony, A., 829,1026 
Osawa, E., 940,1014 
Osborne, M. J., 646,1026 
Oscar, 458 
Osherson, I). N., 675,1026 
Ostland, M., 579,1027 
Othello, 162, 182 
OTTER, 306,307,307,309,314, 
318 
outcome, 465,632 
Overbeek, R., 315,1042 
overfitting, 662,661-663,712, 
748 
overgeneration, 798 
Overmars, M., 941, 1013 
overriding, 352 
Owens, A. J., 133,1003 
P (probability vector), 469 
P controller, 928 
PAC, see probably approximately 
correct 
packed forest, 805 
packed tree, 833 
Page, C. D., 709,996,1026 
Page, L., 859,993 
PAGERANK, 859 
Pak, I., 580,1026 
Palay, A. J., 188,1026 
Pallottino, S., 89, 1004 
Palmer, D. A., 861,1026 
Palmer, S., 897,1026 
Palmieri, G., 757,1004 
Pang, C.-Y., 89,1000 
Panini, 16, 827 
Papadimitriou, C. H., 132, 133, 
235,644, 858, 897,983, 
1000,10I4,1016,1026, 
1027 
Papadopoulo, T., 896,1002 
Papavassiliou, V., 786,1027 
Papert, S., 22,757,1022,1023 
PARADISE, 185 
paradox, 366,607,610 
parallel distributed processing, see 
neural network 
parallel lines, 865 
parallel search, 134 
parallelism 
AND-, 292 
OR-, 292 
parameter, 501,716 
parameter independence, 722 
paramodulation, 304,314 
Pardalos, P. M., 236,1001 
Parekh, R., 830,1027 
parent node, 69 
PARENT-NODE, 69,70,72 
Pareto dominated, 633 
Pareto optimal, 633 
Parisi, D., 830, 1001 
Parisi, G., 530,1027 
parity function, 655 
Park, S., 309,1008 
Parker, D. B., 757,1027 
Parker, L. E., 942,1027 
Pan; R., 787,973,1027, 1032 
Parrod, Y., 455,987 
PARSE, 796,798 
parse tree, 794 
parsing, 794,798-805 
bottom-up, 798 
chart, 800 
top-down, 798 
part of, 324 
partial program, 787 
partial-order planning, 388, 
387-395 
particle filtering, 566,566,578, 
579 
Rao-Blackwellized, 940 
PARTICLE-FILTERING, 566

## [trang 1098]

partition, 324 
Parzen window, 756 
Parzen, E., 756,1027 
Pascal's wager, 487,607 
Pascal, B., 6,9,487 
Pasero, R., 267, 313,996 
PASSIVE-ADP-AGENT, 768,771 
PASSIVE-TD-AGENT, 769 
Pasula, H., 531,579,580,1020, 
1027 
Paterson, M. S., 3 14, I027 
path, 62, 87 
path consistency, 156 
path cost, 62, 87, 139 
path planning, 916 
PATH-COST, 69,72 
PATHFINDER, 529 
Patil, R., 367,804,828,995,1001 
Patrick, B. G., 131, 1027 
Patten, T., 829, 1027 
pattern database, 108, 13 1 
disjoint, 109 
pattern matching, 283 
Paul, R. P., 941,1027 
Paull, M.. 235, 1003 
payoff function, 163,465 
payoff matrix, 632 
Pazzani, M., 488,755,1000 
PCFG, see grammar, context-free, 
probabilistic 
PD controller, 928 
PDDL, 379,409 
PDP, see parallel distributed 
processing 
Peano axioms, 256,267,283 
Peano, G., 267,1027 
Pearl, J., 26,56,95, 130-132, 
158, 187, 188,491,493, 
499,529-532,611,755, 
756,999,1005,1014, 
102 7,1034 
Pearson, J., 158,1027 
PEAS description, 38,40 
Pecheur, C., 309,1008 
Pednault, E. P. D., 409,458,1027 
peeking, 661 
PEGASUS, 783,784,787,789 
Peirce, C. S., 156,267,350,366, 
827,828, 1028 
Peled, D., 3 15,996 
Pelikan, M., 133,1028 
Pell, B., 55,456, 1024 
Pemberton, J. C., 134,1028 
Penberthy, J. S., 410,1028 
Peng, J., 786, 1028 
Pengi, 458 
penguin, 458 
Penix, J., 309,1008 
PENMAN, 829 
Pennsylvania, U. of, 14 
Penrose, R., 950,1028 
Peot, M., 457,530,1028,1034 
percept, 32 
percept sequence, 32,35 
perception, 31,32,258, 863-894 
perceptron, 21,740,755,757 
convergence theorem, 21 
representational power, 22,761 
threshold, 740 
PERCEPTRON-LEARNING, 742 
Pereira, E, 289,291,793, 827, 
830,1023,1028,1040 
Pereira, L. M., 291,1040 
Peres, Y., 580,1020 
performance element, 52, 53 
performance measure, 35,35, 38, 
463,585 
Perl, 343 
perpetual punishment, 639 
perplexity, 836 
Perrault, C. R., 827,996 
persistence action, 396 
persistence arc, 562 
persistent failure model, 562 
Person, C., 786,1023 
perspective, 895 
perspective projection, 865,874 
Peters, S., 828,1001 
Peterson, C., 530,1028 
Petrie, T., 579,756, 989 
Pfeffer, A., 531,646,1015,1028 
Pfeifer, G., 367, 1001 
phase transition, 235 
phenomenology, 953 
Philips, A. B., 132, 157, 1023 
Philo of Megara, 234 
philosophy, 5-7,55, 947-967 
phone (speech), 568 
phone model, 572 
three-state, 571 
phone number, 343 
phoneme, 568 
phonetic alphabet, 569 
phonology, 568 
photogrammetry, 895, 896 
photometry, 867,867-868 
photosensitive spot, 893 
phrase, 792 
phrase structure, 792,827 
physical symbol system, 18 
Picasso, P., 953 
Pickwick, Mr., 953 
PID controller, 929 
pigeons, 13 
Pijls, W., 188, 1028 
ping-pong, 3 1, 763 
pinhole camera, 865, 865-866 
Pinker, S., 242, 830,1028 
Pisa, tower of, 53 
pit, bottomless, 197 
Pitts, W., 15, 16,20,236,737, 
738,757,1021 
Pitts, W. H., 893, 1018 
pixel, 865 
PL-FC-ENTAILS?, 218,219 
PL-RESOLUTION, 216,216,217 
PL-RESOLVE, 216 
PL-TRUE?, 206,209,236,237 
PL-WUMPUS-AGENT, 226,226, 
231,239 
Plaat, A., 188,1028 
Place, U. T., 965,1028 
Plamondon, P., 86 1,1022 
plan 
conditional, 454 
consistent, 390 
continuous, 446 
flaw, 448 
joint, 450 
library, 423 
monitoring, 44 1,443 
nonlinear, 4 10 
recognition, 453 
PLAN-ERS 1,455 
planetary rover, 901 
PLANEX, 457 
Plankalkiil, 14 
PLANNER, 24,3 12,3 13,442, 
443,796 
planning, 50, 185,330,375, 
375461 
and acting, 430-432 
as satisfiability, 402406 
blocks world, 20 
case-based, 456 
classical, 375 
conditional, 431, 462 
conformant, 43 1 
contingency, 43 1 
continuous, 43 1,445 
and execution, 445-449 
fine-motion, 924 
graph, 395, 395402,409 
serial, 397 
heuristics, 394-395

## [trang 1099]

1070 Index 
hierarchical, 422-430,454 
hierarchical task network, 422 
history of, 409 
linear, 410 
multiagent, 449,450 
multibody, 451,451452 
non-interleaved, 414 
partial-order, 388 
progression, 382 
reactive, 458 
regression, 385,410 
route, 19 
search space, 382-387 
sensorless, 431 
Plato, 233, 365,964 
player (in a game), 632 
Plotkin, G., 314,709,1028 
Plunkett, K., 830, 1001 
ply, 163 
Pnueli, A., 364,1028 
Podelski, 
A,, 3 13, 987 
poetry, 1 
Pohl, I., 89, 130,1028 
point-to-point motion, 916 
pointwise product, 507 
POINTWISE-PRODUCT, 509 
poker hands, 489 
Poland, 365 
Polguere, A., 828,1022 
policy, 458, 615, 643 
evaluation, 624 
gradient, 782 
improvement, 624 
iteration, 624,624-625,644 
asynchronous, 625 
modified, 625 
loss, 623 
optimal, 615 
proper, 618 
search, 781,781-783 
stochastic, 782 
value, 782 
POLICY-EVALUATION, 624 
POLICY-ITERATION, 624 
polite convention, 953 
Pollack, M. E., 410,456,458, 
827,996,1012,1042 
polytree, 509, 528, 546 
Pomerleau, D. 
A,, 897, 1029 
Ponte, J. M., 859,1029 
Poole, D., 
2,27,55,529,531, 
1029,1043 
POP, 388,390,391,393,394, 
408, 410,425,427,428, 
448,45 1,452 
Popper, K. R., 487,675,1029 
population (in genetic 
algorithms), 116 
Porphyry, 366 
Port-Royal Logic, 584, 607 
Porter, M. F., 859, I029 
Portuguese, 688 
pose, 873, 890,904 
pose estimation, 890-892 
Posegga, J., 3 15,990 
positive example, 653 
positivism, logical, 6 
possibility axiom, 330 
possibility theory, 532,532 
possible world, 201,266, 366,s 19 
Post, E. L., 234, 1029 
posterior probability, see 
probability, conditional 
potential field, 921 
Prade, H., 532,1001 
Pradhan, M., 501,1029 
pragmatic interpretation, 794, 
815-817 
PRAGMATICS, 796 
pragmatics, 792 
Pratt, V. R., 364, 1029 
Prawitz, D., 31 1,1029 
precision, 843 
precondition, 377 
external, 423 
precondition axiom, 404 
predecessor, 80, 384 
predicate, 8 12 
predicate calculus, see logic, 
first-order 
predicate indexing, 279 
predicate symbol, 246,266 
PREDICT, 833 
predicting the future, 668 
prediction, 544, 578 
PREDICTOR, 801,801,802, 803 
preference, 465, 586,588 
monotonic, 589 
preference independence, 596, 
611 
premise, 205 
president, 340 
Presley, E., 339 
Press, W. H., 132,1029 
Prete, F., 896, 995 
Price Waterhouse, 455 
Price, B., 644, 992 
Prieditis, A. E., 108, 131, 135, 
1024,1029 
Princeton, 17 
Principia Mathernatica, 17 
Prinz, D. G., 186, 1029 
prior knowledge, 651,678,688, 
697 
prior probability, see probability, 
prior 
Prior, A. N., 364,1029 
PRIOR-SAMPLE, 51 1,512,513 
prioritized sweeping, 770,786 
priority queue, 94,788, 847 
prismatic joint, 905 
prisoner's dilemma, 633 
prisoners, three, 491 
probabilistic context-free 
grammar, see grammar, 
context-free, probabilistic 
probabilistic language model, 834 
probabilistic network, see 
Bayesian network 
probabilistic roadmap, 923 
probability, 9,26,462-471, 
492-536,981-982 
alternatives to, 523 
assessment, 472 
axioms of, 47 1473 
conditional, 465,470,470471, 
486,496 
conjunctive, 496 
density function, 469, 982 
distribution, 184,469,504 
history, 488 
judgments, 498 
marginal, 475 
prior, 
465,468,468470,486 
ranhng principle, 841 
theory, 244,464,607 
probably approximately correct, 
668,671,675 
probit distribution, 503, 527, 530 
problem, 62, 87 
n queens, 224 
airport-siting, 61 I 
assembly sequencing, 68 
bandit, 786 
contingency, 86 
decomposition, 376 
8-queens, 66,88 
8-puzzle, 105, 107, 130 
formulation, 60,62-64 
frame, 365 
generator, 52 
halting, 275 
inherently hard, 978-979 
million queens, 150, 157 
missionaries and cannibals, 90

## [trang 1100]

Index 1071 
monkey and bananas, 90,412 
nearly decomposable, 376 
optimization, 110 
constrained, 122 
piano movers, 941 
real-world, 64 
relaxed, 107,107, 108, 386, 
394 
robot navigation, 68 
solving, 22 
touring, 67 
toy, 64 
traveling salesperson, 68 
underconstrained, 224 
VLSI layout, 68, 115 
procedural approach, 197 
procedural attachment, 348, 352 
PROCESS, 307,307 
process, 337 
processes, 337-338 
PRODIGY, 456 
product rule, 470 
production, 46 
production system, 272,286,310 
PROGOL, 698,705,706,709 
program synthesis, 457 
programming language, 240 
projection, 330 
Prolog, 24,289,310,410,703, 
827,830 
parallel, 292 
Prolog Technology Theorem 
Prover (PTTP), 307,314 
pronunciation, 569 
pronunciation model, 572 
proof, 212 
checker, 308 
procedure, 8 
property (unary relation), 242 
proposition, 467 
probabilistic, 467-468 
symbol, 204 
propositional attitude, 341 
propositional logic, see logic, 
propositional 
propositionalization, 274 
proprioceptive sensor, 904 
PROSPECTOR, 531 
Prosser, P., 157,1029 
Protagoras, 827 
protection interval, see causal link 
Proust, M., 854 
Provan, G. M., 501,1029 
PROVERB, 28 
PRS (Procedural Reasoning 
System), 458 
pruning, 100, 162, 662 
forward, 174 
futility, 181 
in contingency problems, 178 
in EBL, 693 
Pryor, L., 457,1029 
pseudo-experience, 770 
pseudocode, 985 
PSPACE, 979 
PSPACE-complete, 401,409 
psychological reasoning, 369 
psychology, 12-14 
experimental, 3, 12 
psychophysics, 898 
public key encryption, 309 
PUCCINI, 458 
Puget, J.-F., 709, 1031 
Pullum, G. K., 243,793,828, 830, 
1010,1029 
PUMA, 940 
pure strategy, 632 
pure symbol, 221 
Puterman, M. L., 55,644,1029 
Putnam, H., 55,221,235, 300, 
311,488,965,998,1029 
Puzicha, J., 758, 897, 990 
puzzle, zebra, 159 
Pylyshyn, Z. W., 966,1029 
Q(a, s) (value of action in state), 
775 
Q learning, see learning, Q 
Q-LEARNING-AGENT, 776 
QA3,267,364,409 
QALY, 593,608 
QLISP, 314 
quadratic programming, 749 
qualia, 956,957,966 
qualification problem, 331,43 1, 
462,95 1,952 
qualitative physics, 327,368 
qualitative probabilistic network, 
532,596 
quantified term, 814,814 
quantifier, 249,267 
existential, 250-251 
in logic, 249-252 
nested, 25 1-252 
scope, 828 
universal, 249-250 
quantization factor, 570 
quasi-logical form, 814, 828 
Qubic, 182 
query, 840 
conjunctive, 313 
query (logical), 254 
query language, 840 
query variable, 504 
queue, 71 
FIFO, 73 
LIFO, 75 
priority, 94,788,847 
Quevedo, T., 186 
quiescence, 174, 186 
Quillian, M. R., 366,1029 
Quine, W. V., 267, 326,363,366, 
1029 
Quinlan, E., 860,1029 
Quinlan, J. R., 674,677,701,703, 
709,1030 
Quirk, R., 828,1030 
R1,24,286,312 
Rabani, Y., 133,1030 
Rabideau, G., 455,1004 
Rabiner, L. R., 580,1030 
Rabinovich, Y., 133,1030 
racing cars, 974 
radar, 10 
radial basis function, 758 
Radio Rex, 580 
Raghavan, P., 858,1027 
Raiffa, H., 10, 592, 597, 608, 646, 
1014,1019 
Rajan, K., 
27,55,455,1012 
Ramakrishnan, R., 312,1030 
ramification, 380 
ramification problem, 332 
Ramsey, F. P., 9,487,608,1030 
random restart, 136 
random set, 527 
random variable, 467,497 
continuous, 501,529 
random walk, 126,540,554 
RANDOM-SELECTION, 119 
randomization, 33,48 
range finder, 903 
laser, 904 
Rao, A., 56,1042 
Rao, B., 579,1010 
RAP, 458 
Raphael, B., 130, 312,709,991, 
1007,1008 
Raphson, J., 122, 132,1030 
rapid prototyping, 289 
Raschke, U., 940,996 
Rassenti, S., 646,1030 
Ratio Club. 757

## [trang 1101]

rational agent, see agent, rational 
rational thought, 4 
rationality, 1, 34-36 
calculative, 972 
limited, 5 
perfect, 5,972,972 
Ratner, D., 88,1030 
rats, 13 
Rauch, H. E., 578,579,1030 
ray tracing, 868 
Rayner, M., 694,1033 
Rayson, P., 859,1018 
RBDTL, 697,709 
RBFS, 101-103 
RBL, see relevance-based learning 
reactive control, 930 
reactive layer, 933 
reactive planning, 458 
real-time AI, see artificial 
intelligence, real-time 
real-world problem, see problem, 
real-world 
realizability (of a learning 
problem), 652 
reasoning, 19 
default, 354-360,523 
goal-directed, 185 
intercausal, 525 
logical, 21 1-239 
uncertain, 26,795 
Reboh, R., 3 14,1032 
recall, 843 
Rechenberg, I., 132,1030 
reciprocal rank (in IR), 844 
recognition 
brightness-based, 887 
feature-based, 888-890 
recurrent network, 738,758 
recursive definition, 703 
recursive estimation, 542 
RECURSIVE-BACKTRACKING, 
142,142 
RECURSIVE-BEST-FIRST- 
SEARCH, 
102 
RECURSIVE-DLS, 77,77 
Reddy, R., 580,1002,1019 
reduct, 357 
reduction, 983 
redundant step, 447 
reference class, 472,488 
reference controller, 927 
reference path, 927 
reference resolution, 821 
referential opacity, 366 
referential transparency, 342 
reflectance, 867,880 
reflectance map, 881 
REFLEX-AGENT-WITH-STATE, 
49 
REFLEX-VACUUM-AGENT, 46 
refutation, 211,307, 31 1 
refutation completeness, 214,300 
Regin, J., 157,1030 
register, 227 
regression, 653 
tree, 664 
regression planner, see planning 
regression, linear, 720 
regret, 592 
regular expression, 848 
Reichenbach, H., 488,1030 
Reif, J., 941, 994, 1030 
reification, 323,341 
REINFORCE, 783,787,789 
reinforcement, 650,650,763 
reinforcement learning, 650, 
763-789,952 
active, 77 1-777 
generalization in, 777-781 
hierarchical, 787 
Reingold, E. M., 156,991 
Reiss, M., 183 
Reiter, E., 829,1030 
Reiter, R., 236,365, 367,644, 
934,992,1018,1030 
Reitman, W., 189,1030 
rejection sampling, 512 
REJECTION-SAMPLING, 512,513 
relation, 242 
relational probability model, 519 
relaxed problem, see problem, 
relaxed 
relevance, 207,384,689,709 
relevance (in information 
retrieval), 840 
relevance feedback, 845 
relevance-based learning, 689, 
694-697,707 
Remote Agent, 27,55,309,407, 
456 
REMOVE-FIRST, 71,72,83,146 
REMOVE-FLAW, 449 
Remus, H., 189,1030 
renaming, 281 
RCnyi, A., 487,1030 
repeated game, see game, repeated 
repeated state, 8 1 
replanning, 
431,432,441-445, 
457 
REPLANNING-AGENT, 442 
REPOP, 410 
representation, see knowledge 
representation 
representation theorem, 596 
REPRODUCE, 119,119 
REQUEST, 603 
Rescher, N., 364,1030 
RESET-TRAIL, 291,292 
resolution, 
19,21,214,213-217, 
267,295-311,711 
closure, 217, 301 
completeness proof for, 300 
input, 305 
inverse, 703,703-707,709 
linear, 305 
SL, 313 
SLD, 313 
strategies, 304-306 
resolution closure, 217 
resolvent, 703 
resource 
constraints, 420-422 
consumable, 420,459 
reusable, 420 
resource (in planning), 420,454 
resources, 41 7-422 
response, 13 
REST, 278,288 
restaurant hygiene inspector, 180 
RESULT, 89 
result (of a STRIPS action), 378 
result set, 840 
rete, 286 
retina, 863 
RETRACT, 360,361 
Reversi, 182 
revolute joint, 905 
reward, 54,614,643,650,763 
additive, 617 
discounted, 617 
shaping, 787 
rewrite rule, 306, 318,792,984 
REWRITES-FOR, 801 
Reynolds, C. W., 458,1030 
rhetorical structure theory, 829 
Ribeiro-Neto, B., 859,989 
Rice, T. R., 1022 
Rich, E., 2,1030 
Richardson, M., 580,1031 
Richardson, S., 530,1005 
Rieger, C., 24, 829,1031 
Riesbeck, C., 24, 312,829,995, 
1033 
right association, 820

## [trang 1102]

right thing, doing the, 1,5,972 
Riley, M., 793,1023 
Ringle, M., 966,1031 
Rink, F. J., 532,1024 
Rintanen, J., 457,1031 
Ripley, B. D., 759,1031 
risk aversion, 591 
risk neutrality, 591 
risk seeking, 591 
Rissanen, J., 675, 1031 
Rissland, E. L., 29,1037 
Ristad, E. S., 833,989 
Ritchie, G. D., 710,1031 
Ritov, Y., 579,1027 
Rivest, R., 675,983,997,1031 
Robbins algebra, 309 
Roberts, L. G., 897,1031 
Roberts, M., 186,990 
Robertson, N., 158,1031 
Robertson, S. E., 488,859,1031 
Robinson, A., 3 11 
Robinson, G., 314,1042 
Robinson, J. A., 19,235,267, 
295,300,312,1031 
Robocup, 940 
robot, 901,939 
game (with humans), 945 
mobile, 901 
navigation, 68 
soccer, 57, 162,458,938 
robotics, 3, 561,901-946 
cognitive, 365 
robust control, 924 
ROC curve, 843 
Roche, E., 860,1031 
Rochester, N., 17, 18,1021 
Rock, I., 897,1031 
Rockefeller Foundation, 860 
Romania, 59, 138 
Roossin, P., 860, 993 
Rorty, R., 965,1031 
Rosenblatt, F., 21,742,757, 896, 
1005,1031 
Rosenblatt, M., 756,1031 
Rosenblitt, D., 410,1021 
Rosenbloom, P. S., 27,286,312, 
456,708,971,1017,1037 
Rosenblueth, A., 15,1031 
Rosenbluth, A., 132,530,1022 
Rosenbluth, M., 132,530,1022 
Rosenfeld, E., 30,988 
Rosenholtz, R., 880, 896,1020 
Rosenschein, J. S., 646,1031 
Rosenschein, S. J., 55,236,942, 
1013,1031 
Rosenthal, D. M., 966,1031 
Ross, S. M., 488,983,10311 
Rossi, F., 156,991 
rotation, 874 
Roussel, P., 267,313,996,1031 
route finding, 67 
Rouveirol, C., 709, 1031 
Roveri, M., 411,457,991,996 
Rowat, P. F., 941, 1031 
Roweis, S. T., 579,1031 
Rozonoer, L., 759,987 
RPM, see relational probabmility 
model 
RSA (Rivest, Shamir, and 
Adelman), 309 
Rubik's cube, 88,108,875 
Rubin, D., 579,756,759,1000, 
1005,1031 
Rubinstein, A., 646,1026 
rule 
condition-action, 46, 189 
default, 359 
dotted, 800 
if-then, 46,205 
implication, 205 
schema, 809 
situation-action, 46 
uncertain, 524 
RULE-ACTION, 47,49 
rule-based system, 523,951 
with uncertainty, 524-525 
RULE-MATCH, 47,49 
Rumelhart, D. E., 25,757,1031, 
1032 
Ruspini, E. H., 532,1032 
Russell, B., 6, 16, 17,311,1041 
Russell, J. G. B., 608,1032 
Russell, S. J., 27, 131, 188,295, 
327,499,531,579,580, 
644,645,708,709,756, 
786,787,935,940, 
971-973,988,991,998, 
1001,1010,1013,1020, 
1024,1025,1027,1032, 
1038,1043 
Russia, 21, 187,471,578 
Rustagi, J. S., 530,1032 
Ruzzo, W. L., 828,1007 
Ryder, J. L., 189,1032 
S-set, 684 
Sabin, D., 157,1032 
Sacerdoti, E. D., 314,410,456, 
1032 
Sackinger, E., 758, 897,1018 
Sacks, E., 368,1032 
Sadri, F., 365,1032 
Sag, I., 828,830,1012,1032 
Sagalowicz, D., 314,1032 
Sager, N., 828,1032 
Sagiv, Y., 313,989 
Sahami, M., 532,858,860,1015, 
1033 
Sahni, S., 89,1010 
SAINT, 19 
St. Petersburg paradox, 607,610 
Salisbury, J., 941, 1021 
Salmond, D. J., 579,1006 
Salomaa, A., 858,1033 
Salton, G., 755, 859,1033 
SAM, 309,314 
sample complexity, see 
complexity, sample 
sample points, 468 
sampling, 5 1 1-5 16 
sampling rate, 570 
Samuel, A. L., 17, 18,56, 181, 
187,780,785,786,1033 
Samuelsson, C., 694,1033 
Sanna, R., 757,1004 
Sanskrit, 363, 827 
Santorini, B., 859, 1020 
SAPA, 455 
Sapir-Whorf hypothesis, 243 
Saraswat, V., 157,1039 
Sastry, S., 55,1009 
SAT-SOLVER, 403 
satisfiability, 211, 235,402 
satisficing, 10 
Sato, T., 313,531,1033,1037 
SATPLAN, 
403,403,40749, 
411,412,416,457,705 
saturation, 301 
Saul, L. K., 530,531, 580,1012, 
1033 
Saund, E., 858,1033 
Savage, L. J., 474,487,608,1033 
SAY, 796 
Sayre, K., 947,1033 
scaled orthographic projection, 
866 
SCANNER, 801,801,802,803 
Scarcello, F., 158, 313,367,1001, 
1006 
scene, 865 
Schabes, Y., 828, 860,1031, 1033 
Schaeffer, J., 131, 182, 188, 189, 
997,1020,1028,1033 
Schank, R. C., 24,829,1033 
Schapire, R. E., 674,1004,1033

## [trang 1103]

Index 
Scharir, M., 941,1033 
schedule, 418 
scheduling, 41 7-422 
class, 159 
Scheines, R., 755,1036 
schema (in a genetic algorithm), 
118 
Scherl, R., 365,934,1018 
Schickard, W., 6 
Schmolze, J. G., 367,1033 
Schneeberger, J., 365,1009 
Schnitzius, D., 456,999 
Schoenberg, I. J., 757,1024 
Schofield, P. D. A., 88,1033 
Scholkopf, B., 757-759,997,999, 
1033 
Schoning, T., 235,1033 
Schoppers, M. J., 458,1033 
Schrag, R. C., 235,990 
Schroder, E., 234,1033 
Schubert, L. 
IS., 364,410,828, 
1005,101 I 
Schultz, W., 786, 1033 
Schulz, D., 994 
Schumann, J., 314,1018 
Schiitze, H., 830, 859, 861,1020, 
1033 
Schwartz, J. T., 941, 1033 
Schwartz, S. P., 363,1034 
Schwartz, W. B., 488,1006 
scientific discovery, 675 
Scott, D., 531,1034 
Scriven, M., 965,1034 
scruffy vs. neat, 25 
search, 22,50,60, 87 
A*, 97-101 
alpha-beta, 167-171, 185, 186 
B*, 188 
backtracking, 141, 148-150, 
156,898 
beam, 115 
bidirectional, 79-13 1 
breadth-first, 73 
continuous space, 119-122, 132 
current-best-hypothesis, 680 
cutting off, 173-174 
depth-first, 75-77 
depth-limited, 77,77 
for translations, 856 
general, 87 
greedy, 113 
greedy best-first, 95,95 
heuristic, 73, 130 
hill-climbing, 11 1-1 14, 126 
in a CSP. 141-150 
informed, 73,94,94-105 
Internet, 346 
iterative deepening, 78, 78-79, 
87,89,173,307 
iterative deepening A*, 101, 
131 
learning to, 104 
local, 110-119, 131-132, 157, 
222-223,235 
local beam, 1 15, 1 16 
local, for CSPs, 150-151 
memory-bounded, 101-104, 
131 
memory-bounded A*, 103, 
103-104,131 
minimax, 165-168,183,185 
node, 69 
online, 123-129,133-134 
parallel, 134 
partial information, 83, 87 
policy, 781,781-783 
quiescence, 174 
real-time, 134, 171-175 
recursive best-first (RBFS), 
101-103,131 
repeated states, 81-83 
simulated annealing, 115 
stochastic beam, 116 
strategy, 69 
tabu, 132 
tree, 69 
uniform-cost, 75 
uninformed, 73,73-74, 87, 89 
Viterbi, 576 
search, backtracking, 76 
Searle, J. R., 12, 827, 954, 
956-960,965,1034 
segmentation (of a sentence), 836 
segmentation (of an image), 873 
segmentation (of speech), 574 
Sejnowski, T., 759,780,786, 
1009,1023,1038 
SELECT-UNASSIGNED- 
VARIABLE, 
144 
Self, M., 756, 995 
Selfridge, M., 860,991 
Selfridge, 0. G., 17 
Selman, B., 132,235, 367,411, 
1006,1013, 1014,1034 
semantic interpretation, 8 10-8 15, 
828,831 
semantic networks, 349-352,362, 
366 
Semantic Web, 364 
SEMANTICS, 796 
semantics, 29,201 
compositional, 810 
logical, 232 
preference, 829 
semidecidable, 3 10 
semidecidable problem, 275 
semidynamic environment, 42 
semiotics, 827 
Sen, S., 786,1026 
sensing 
action, 43 1,439 
active, 439,440 
automatic, 439 
sensitivity analysis, 606 
sensor, 32,39,863 
active, 903 
failure, 561 
model, 539,549,554,578,626, 
908 
passive, 903 
tactile, 863 
sensorless planner, 43 1 
sentence 
atomic, 204,248, 253,266 
complex, 204,249,266 
in a KB, 195,232 
in a language, 792 
as physical configuration, 203 
quantified, 266 
separator (in Bayes net), 482 
sequential 
circuit, 227 
decision problem, 6 13-61 8, 
644 
environment, 41,41 
importance-sampling 
resampling, 579 
SEQUITUR, 824,825,830, 840 
serendipity, 444 
Sergot, M., 365,1016 
serializable subgoals, 407 
Serina, I., 41 1, 1005 
Sestoft, P., 708, 1012 
set (in first-order logic), 256 
set of support, 305,306 
SETHEO, 314 
Settle, L., 309,314,1007 
Seymour, P. D., 158,1031 
SGP, 41 1,457 
Shachter, R. D., 499,529,530, 
593,608,645,1034,1038 
shading, 874,880-88 1 
Shafer, G., 531,532,1034 
shaft decoder, 904

## [trang 1104]

Shahan, R. W., 966,991 
Shahookar, K., 88,1034 
Shakey, 
19,55,409,414,457,940 
Shalla, L., 314,1042 
Shanahan, M., 365,1034 
Shankar, N., 309,1034 
Shannon, C. E., 17, 162, 186,659, 
674,858,1021,1034 
shape, 874 
context, 889 
from shading, 896 
from texture, 896 
Shapiro, E., 709,1034 
Shapiro, S. C., 30,1034 
Shapley, S., 646,1034 
Sharir, M., 941,1007 
Sharp, D. H., 757,997 
Shavlik, J., 675,1034 
Shaw, J. C., 88,186,234,1025 
Shawe-Taylor, J., 757,759,997 
Shazeer, N. M., 28, 158,1019 
Shelley, M., 962,1034 
Shenoy, P. P., 532, 1034 
Shewchuk, J., 940,999 
Shi, J., 873, 1034 
Shieber, S. M., 830,1028 
Shiinelevich, L. I., 579, 1042 
Shin, M. C., 644,1029 
Shmoys, D. B., 88,421,456, 
1017,1020 
Shoham, Y., 55,314,365,608, 
101 7,1035 
short-term memory, 286 
shortest path, 91 
Shortliffe, E. H., 23, 531, 994, 
1035 
shoulder (in state space), 113 
SHRDLU, 20,23,312,381 
Shwe, M., 530,1035 
sideways move (in state space), 
113 
Sidner, C. L., 824, 830,1007 
Siekmann, J., 315,1035 
Sietsma, J., 758, 1035 
SIGART, 30 
SIGIR, 861 
sigmoid function, 503,738 
signal processing, 569,570 
significance test, 662 
signs, 790 
Siklossy, L., 456,1035 
silhouette algorithm, 941 
Silverstein, C., 847, 859, 1035 
Simard, P., 758,897,1018 
Simmons, R., 89,829,940,1015, 
1035 
Simon's predictions, 21 
Simon, H. 
A,, 3, 10, 17, 18,29, 
56, 88, 130, 180, 186, 187, 
234,309, 315,4091,710, 
973,1017,1025,1035 
Simon, J. C., 235,1035 
Simons, P., 367,1025 
SIMPLE-REFLEX-AGENT, 47 
simplex algorithm, 132 
SIMPLIFY, 307 
simulated annealing, 1 15, 132, 
136, 157,519 
SIMULATED-ANNEALING, 116, 
222 
simulation of world, 955 
simultaneous localization and 
mapping, 913 
Sinclair, A., 114, 133, 1019,1030 
Singh, M. P., 56,1011 
Singh, S. P., 134,644,786,787, 
989,1011,1013,1037 
singly connected network, 
!TO9 
singular extension, 174 
singularity 
technological, 963 
sins, seven deadly, 1 13 
SIPE, 455-458 
Sirovitch, L., 897,1035 
situated agent, 952 
situatedness, 27 
situation, 329, 585 
situation calculus, 329, 328-335, 
364 
SIZE, 119 
skeletonization, 9 16, 922 
SKETCHPAD, 156 
Skinner, B. F., 16,55,1035 
Skolem constant, 273,3 11 
Skolem function, 296, 3 1 1 
Skolem, T., 267,311, 1035 
skolemization, 273,296 
slack, 418 
Slagle, J. R., 19, 187,1035 
slant, 874 
Slate, D. J., 89,1035 
Slater, E., 186,1035 
Sleator, D., 828,1035 
sliding-block puzzle, 66 
Slocum, J., 829,1035 
Sloman, A., 966,1035 
Slovic, P., 2,1013 
Smallwood, R. D., 645,1035 
Smith, 
A,, 9 
Smith, A. F. M., 579,721,756, 
990,1006,1038 
Smith, B., 27,55,455,1012 
Smith, D. E., 295,313, 317,411, 
457,1005,1028,1036, 
1040 
Smith, D. R., 315, 1036 
Smith, J. M., 133,1036 
Smith, J. Q., 608,609,1026; 1036 
Smith, R. C., 940, 1036 
Smith, R. G., 56, 994 
Smith, S. J. J., 183, 1036 
Smith, V., 646,1030 
Smith, W. D., 188,532,989,1024 
SMODELS, 367 
Smola, A. J., 759, 1033 
Smolensky, P., 25,1036 
smoothing, 544-547,575,578, 
835,871 
online, 550 
Smyth, P., 579,1036 
SNARC, 17 
SNLP, 410 
snow, words for, 243 
SOAR, 27,286,312,456,708,971 
social law, 452 
Socrates, 4 
Socratic reasoning, 308 
Soderland, S., 410, 1036 
softbot, 40 
softmax function, 782 
software agent, 40 
software architecture, 932 
Solomonoff, R. J., 17,675,1036 
SOLUTION, 72,77,83 
solution, 60, 62, 87, 390, 633 
in planning, 378 
optimal, 62 
solving games, 162-167 
soma, 11 
Somers, H., 830, 860,998,1011 
Sompolinsky, H., 757,987 
sonar sensor, 903 
Sondik, E. J., 645, 1035, 1036 
sonnet, 952 
Sosic, R., 157,1036 
soul, 964 
sound (inference), 233 
soundness (of inference), 203 
sour grapes, 35 
Soutchanski, M., 365,992 
Sowa, J., 369,1036 
space complexity, see complexity 
spacecraft assembly, 455 
spam email, 861

## [trang 1105]

Index 
Sparck Jones, K., 488,830,859, 
1007,1031 
sparse system, 496 
SPASS, 314 
spatial reasoning, 368 
spatial substance, see substance 
speaker, 790 
speaker identification, 571 
specialization, 680, 681 
spectrophotometry, 868-869 
specular reflection, 867 
speech act, 790,790-791,826, 
827 
declarative, 791 
indirect, 791 
speech recognition, 26,549,568, 
568-577,580,794 
isolated word, 574 
speech understanding, 568 
SPEECH-PART, 796 
spelling correction, 844, 859 
sphex wasp, 37,444 
SPI (Symbolic Probabilistic 
Inference), 529 
Spiegelhalter, D. J., 529, 530, 675, 
755,1005,101 7,1022, 
1036 
Spielberg, S., 964,1036 
SPIKE, 456 
SPIN, 309 
spin glass, 757 
Spirtes. P., 755,1036 
split point, 664 
Springsteen, B., 961, 1036 
Sproull, R. F., 609,1002 
Sputnik, 2 1 
SQL, 354 
square roots, 45 
SRI, 19,267,409,608 
Srinivas, B., 828, 1000 
Srinivasan, A., 706,709,1026, 
1036 
Srivas, M., 309,1036 
Srivastava, B., 456,1013 
SSD, see sum of squared 
differences 
SSS* algorithm, 188 
stability 
of a controller, 928 
static, 906 
strict, 928 
stable model, 357, 356-358 
stack, 75 
stack decoding, 858 
Stader, J., 455,987 
STAGE, 132 
STAHL, 710 
Stallman, R. M., 157,1036 
STAN, 411 
standardizing apart, 277, 316 
Stanfill, C., 756, 1036 
Stanford University, 17, 19,22, 
23,267 
Stanhope Demonstrator, 234 
Staniland, J. R., 488,998 
start symbol, 984 
STATE, 
69,72,77,83,112 
state 
belief, 437 
constraint, 380,405 
current, in local search, 110 
initial, 139 
process, 337 
set, 437 
space, 62, 87 
space, metalevel, 104 
world, 60 
state constraints, 405 
States, D. J., 756, 1011 
static (variable), 985 
static environment, 42 
stationarity, 541 
stationarity (for preferences), 617 
stationarity (in PAC learning), 668 
stationary distribution, 517, 544 
stationary process, 539,538-542 
stationary processes, 538 
statistical mechanics, 25, 757 
STATLOG, 675 
Steel, S., 456,458, 987 
Stefik, M., 369,531,1036 
Stein, J., 532, 1024 
Stein, L. A., 974,1036 
Steinbach, M., 846,1036 
Steiner, W., 940,994 
stemming, 844 
step cost, 62 
STEP-COST, 72 
STEPS, 424 
stereogram, random dot, 896 
stereopsis, binocular, 874 
Stern, H. S., 759,1005 
Sternberg, M. J. E., 706,707, 
1014,1036,1038 
Stevens, K. A., 896,1036 
Stickel, M. E., 307,314, 829, 860, 
1009,1036 
stiff neck, 480 
Stiller, L. B., 182, 1036 
Stillings, N. A., 29, 1037 
stimulus, 13 
Stob, M., 675,1026 
stochastic beam search, 116 
stochastic dominance, see 
dominance, stochastic, 607 
stochastic environment, see 
environment, stochastic 
stochastic gradient, 742 
Stockman, G., 188,1037 
Stoic school, 234,364 
Stokes, I., 455,987 
Stolcke, A., 859,1037 
Stone, P., 458,1037 
Stone, P. J., 674,993 
Stone, P. T., 674,1011 
stop word, 846 
STORE, 278,316 
Stork, D. G., 759,1001 
Story, W. E., 88,1012 
Strachey, C., 14, 186, 189,1037, 
1038 
straight-line distance, 95 
Strat, T. M., 532, 1032 
strategic environment, 41 
strategy (in a game), 163, 632 
strategy profile, 632 
strawberries, enjoy, 949 
Striebel, C. T., 578,579,1030 
string (in a language), 791 
string (in logic), 342 
string theory, 335 
STRIPS, 377-379,405,409, 
412-415,417,423,425, 
45 1.456-458,644,708 
STRIPS assumption, 378 
Strohm, G., 455,1003 
strong AI, 947,952-960 
strong domination, 633 
Stuckey, P. J., 157, 158,313,314, 
1011,1020 
STUDENT, 19 
stuff, 327 
stupid pet tricks, 37 
Stutz, J., 756,995 
stylometry, 861 
subcat, see subcategorization list 
subcategorization, 808, 808-809 
list, 808 
subevent, 335 
subgoal independence, 386 
subjective case, 806 
subjectivism, 472 
subproblem, 108 
Subramanian, D., 368,708,973, 
1032,1037

## [trang 1106]

Index 
SUSST, 273,288,425 
substance, 327-328 
spatial, 337 
temporal, 337 
substitutability (of lotteries), 588 
substitution, 254, 273 
SUBSTRING, 119 
subsumption, 306 
in description logic, 353 
in resolution, 306 
lattice, 279 
subsumption architecture, 458, 
932 
subtask sharing, 426 
successor function, 62, 139, 162 
SUCCESSOR-FN, 62,72,89 
successor-state axiom, 332 
successor-state axioms, 236,365 
SUCCESSORS, 166,170,435 
Sugihara, K., 897,1037 
Sugnet, C., 757,993 
Sulawesi, 152 
sum of squared differences, 875 
sum of squared errors, 720 
SUMMATION, 977,977,978 
summer's day, 953 
summing out, 508 
Sun Microsystems, 962 
Superman, 241,341 
supervised learning, 650,952 
support vector, 750,751 
machine, 675,749,749-753, 
759 
virtual, 753 
sure thing, 591 
surface patches, 882 
Sussman anomaly, 410,414 
Sussman, G. J., 157,312,410, 
1036,1037 
Sutherland, G. L., 22,994 
Sutherland, I., 156,1037 
Sutton, R. S., 644,786-788,989, 
1037 
Svartvik, J., 828,1030 
Svestka, P., 941,1013 
Svetnik, V. B., 579,1042 
SVM, see support vector machine 
Swade, D. D., 14, I037 
Swartz, R., 949,994 
Swedish, 31 
Swei-ling, P., 578,1037 
Swift, T., 313, 1037 
syllogism, 4,233,310 
symbol splitting, 406 
symbolic differentiation, 3 18 
symbolic integration, 686 
synapse, 11 
synchro drive, 905 
synchronic knowledge, 258; 
synchronization, 451 
synonymy, 347,844 
syntactic ambiguity, 828 
syntactic sugar, 256 
syntactic theory (of knowledge), 
342 
syntax, 24,200 
logical, 232 
synthesis, 309 
deductive, 309 
synthesis of algorithms, 309 
Syrjanen, T., 367,1025,10.37 
systemic grammar, 818 
systems reply, 959 
SYSTRAN, 851,860 
Szathmiry, E., 133,1036 
Szeliski, R., 875 
T(s, a, s') (transition model), 
614,765 
T(cat, i) (liquid event), 337 
T-SCHED, 455 
T4,455 
table tennis, see ping-pong 
TABLE-DRIVEN-AGENT, 45,45 
tabu search, 132 
TACAIR-SOAR, 312, 
tactile sensors, 904 
Tadepalli, P., 709,1037 
TAG (Tree-Adjoining Grammar), 
828 
Tait, P. G., 88,1037 
Take the Money and Run, 5'74 
Talos, 939 
Tamaki, H., 313, 858,1027, I037 
Tambe, M., 708,1037 
Tanca, L., 312,994 
Tank, D. W., 11,1026 
Tarjan, R. E., 983,1037 
Tarski, A., 
8,267,828,1037' 
Tash, J. K., 644,1038 
task environment, 38,38 
task network, 4 10 
Tasmania, 152 
Tate, A., 410,412,430,455. 456, 
987,990,1038 
Tatman, J. A., 645, 1038 
TAUM-METEO, 851,860 
taxi, 38,39 
in Athens, 491 
automated, 53 
taxonomic hierarchy, 24,323 
taxonomy, 323,347,363 
Taylor expansion, 912 
Taylor, C., 675, 896,999,1022 
Taylor, R., 941,1019 
Taylor, W., 9, 157,235,995 
TD, see temporal difference 
learning 
TD-GAMMON, 182, 189 
teacher, 650 
telephone number, 343 
telescope, 534 
television, 790 
TELL, 195-197,219,269,278, 
361,823 
Teller, A., 132,530, 1022 
Teller, E., 132,530,1022 
Temperley, D., 828,1035 
temporal difference learning, 
767-771,785 
temporal inference, 541-549 
temporal logic, 244, 364 
temporal probability models, 521 
temporal reasoning, 537-583 
temporal substance, see substance 
temporal-difference equation, 769 
Tennenholtz, M., 786,992 
tennis, 450, 453 
term (in logic), 248,248 
term rewriting, 3 14 
terminal state, 163 
terminal symbol, 791,984 
terminal test, 163 
TERMINAL-TEST, 166,170, 173 
TERMINAL?, 768,769,776 
termination condition, 925 
Tesauro, G., 182, 189, 778,780, 
786,1038 
test set, 660, 660 
TETRAD, 756 
Teukolsky, S. 
A,, 132,1029 
texel, 879 
texture, 874,879, 879 
texture gradient, 879,896 
Thagard, P., 29,1038 
Thaler, R., 608, 1038 
thee and thou, 796 
THEO, 971 
theorem, 255 
incompleteness, 8 
theorem prover, 3,306-3 10 
as assistants, 308 
theorem proving, 409,457 
mathematical, 21, 3 1 
theory resolution, 3 14

## [trang 1107]

1078 Index 
Theseus, 674 
Thielscher, M., 365,1038 
thingification, 341 
thinking rationally, 4 
Thitimajshima, P., 531, 990 
Thomas, A., 530,755,1005 
Thomason, R. H., 828,1038 
Thompson, D. W., 888,1038 
Thompson, H., 860,991 
Thompson, K., 187,996 
Thompson, S. 
A,, 829,1020 
thought, see reasoning 
laws of, 4 
thrashing, 104 
3SAT, 139 
threshold, 738 
Throop, T. 
 A,, 183,1036 
Thrun, S., 365,935,940,992, 
994,1003,1023, 1038 
Tibshirani, R., 674,756,759, 
1004, I008 
tic-tac-toe, 163, 186, 189 
tiling, 748 
tilt, 874 
time, 364 
time complexity, see complexity 
time expressions, 862 
time interval, 365,370 
time slice (in DBNs), 538 
time to answer (in IR), 844 
Tinsley, M., 182 
Tirole, J., 646, 1004 
tit for tat, 639 
Titterington, D. M., 756,1038 
TMS, see truth maintenance 
system 
Toffler, A., 961,1038 
tokenization, 849 
Tomasi, C., 876, 896,1038 
tomato, 572 
top-down parsing, 798 
torque sensor, 904 
Torrance, M. C., 158, 1006 
Torras, C., 457,1012 
total cost, 72 
Touretzky, D. S., 367,1038 
touring problem, 67 
toy problem, see problem, toy 
tracking, 908 
tractability of inference, 353 
trading, 371 
tragedy of the commons, 641 
trail, 291 
training 
curve, 748 
set, 656,660,673 
replicated, 665 
weighted, 665 
on test set, 661 
transfer model (in MT), 852 
transhumanism, 963 
transient failure, 561 
transition matrix, 536 
transition model, 539, 566, 578, 
614,643 
transition probability, 517 
transitivity (of preferences), 586, 
587 
TRANSLATE-TO-SAT, 403 
translation model, 854 
transposition 
table, 171 
transposition (in a game), 170 
traveling salesperson problem, 68, 
68,88, 131,135 
Traverso, P., 411,457,991,996 
TREC, 847 
tree decomposition, 154 
tree width, 155, 158 
TREE-SEARCH, 70,72,73,75, 
82, 87,94,97,99, 129 
treebank, 859 
trial, 765 
triangle inequality, 99 
triangle tables, 457 
trichromatic perception, 869 
trigram, 575 
trihedral solid, 882 
triphone, 572 
TRIPLETS, 892 
Troyanskii, P., 860 
Trucco, E., 897,1038 
truth, 201,248 
functionality, 524, 528 
preserving inference, 203 
table, 206,234 
truth maintenance system, 157, 
360,360-362,368,966 
assumption-based, 361,368 
justification-based, 361 
Tsang, E., 158,1038 
Tsitsiklis, J. N., 644, 779, 
786788,983,991,1020, 
1027,1038 
TSP, see traveling salesperson 
problem 
TT-CHECK-ALL, 209,209 
Tumer, K., 646,1038 
Tung, F., 578, 579, 1030 
tuple, 245 
turbo decoding, 531 
Turcotte, M., 706,1038 
Turing award, 983 
Turing machine, 8,675 
Turing Test, 2,2-3,5,29, 30,790, 
948 
total, 3 
Turing, 
A,, 2, 8, 14, 16-18, 30, 
51, 162, 186,275,311, 
529,757,785, 853, 
948-950,953,958,965, 
967,975,1038 
Turk, 186 
Turtle, H. R., 859,1038 
Tversky, 
A,, 2,498,592,1013, 
1039 
TWEAK, 410 
2001: A Space Odyssey, 529 
two-finger Morra, 632 
TYPE, 796 
typical instance, 326 
Tyson, M., 860,1009 
U (utility), 585 
UCPOP, 410 
Ullman, J. D., 312,313, 828,983, 
987,989,1030,1039 
Ullman, S., 896, 897,1011,1039 
ultraintelligent machine, 963 
uncertainty, 23,26, 321,462, 
462-491,525,952 
identity, 521,969 
reasoning with, see reasoning 
relational, 521 
rule-based approach to, 523 
summarizing, 464 
and time, 537-541 
unconditional probability, see 
probability, prior 
undecidability, 8, 30 
undergeneration, 798 
understanding, 791 
unicorn, 238 
unification, 276,276277,279, 
310 
and equality, 303 
equational, 304 
unifier, most general (MGU), 277, 
277,279,303,316 
uniform convergence theory, 675 
uniform prior, 7 15 
uniform resource locator (URL), 
345

## [trang 1108]

uniform-cost search, 75, 87 
UNIFY, 277,278,278,282,288. 
291,292,304 
UNIFY-VAR, 278,278,291 
Unimate, 939 
uninformed search, see search, 
uninformed 
unique action axioms, 333 
unique names assumption, 333, 
333.355,520 
unique string axiom, 342 
unit (in a neural network), 737 
unit clause, 214,305 
unit preference, 305 
unit propagation, 222 
unit resolution, 214, 305 
United States, 13,27, 143,580, 
600, 609,752, 753,960, 
962 
units function, 325 
univ~ersal grammar, 830 
Universal Instantiation, 273 
universal plan, 458 
unmanned air vehicle (UAV), 901 
unmanned land vehicle (ULV), 
901 
UNPOP, 411 
unquotation, 342 
unrealizability (of a learning 
problem), 652 
unrolling, 563 
unsupervised learning, see 
learning, unsupervised 
UOSAT-11, 455 
UPDATE-STATE, 49,61,796 
upper ontology, see ontology, 
upper 
URP, 608 
Urquhart, 
A,, 364,1030 
Uskov, A. V., 187,987 
Utgoff, P. E., 674, 686,1023 
utilitarianism, 7 
UTILITY, 165,166, 170 
utility, 51, 162,465 
estimation, 766 
expected, 56,466,584,585, 
590 
function, 51, 163, 584, 
588-593,778 
independence, 597 
maximum expected, 466 
of money, 589-591 
multi-attribute, 593-597 
multiplicative, 597 
node, 598 
normalized, 593 
ordinal, 591 
principle, 588 
scale, 591-593 
theory, 465, 586-589,60'7 
multiattribute, 607 
utility function, 51 
utopia, 975 
utterance, 790 
UWL. 457 
vacuum tube, 17 
vacuum world, 33-35,57, 93, 
433,437,788 
double Murphy, 434,439 
triple Murphy, 436 
Vaessens, R. J. M., 456, 1039 
vagueness, 524 
Valiant, L., 675, 1039 
validity, 210 
VALUE, 112,116 
value (in a CSP), 137 
value determination, 788 
value function, 591 
additive, 597 
value iteration, 618,6 18-623, 
643,644 
value node, see utility node 
value of computation, 972 
value of information, 600-604, 
607,612,627,772,95'2, 
972 
value of perfect information, 601 
VALUE-DETERMINATION, 768 
VALUE-ITERATION, 620,62,1, 
623,920 
van Beek, P., 156-158,988,1015 
van Benthem, J., 364,1039 
van Doom, A. J., 896,1015 
van Harmelen, F., 708, 1039 
van Heijenoort, J., 315,1039 
van Nunen, J. A. E. E., 644,1039 
van Run, P., 143, 158,988 
vanishing point, 865 
Van Emden, M. H., 313,367, 
1039 
Van Hentenryck, P., 157, 1039 
Van Roy, B., 779,786,787,1038, 
1039 
Van Roy, P. L., 289,292, 3 13, 
1039 
Vapnik. V. N., 675, 757-759, 897, 
992,99 7,1018,1039 
Varaiya, P., 55,787,1003,1016 
Vardi, M. Y., 313,366,1002, 1016 
variabilization (in EBL), 69 1 
variable 
elimination, 507,507-509,528, 
529,564 
in a CSP, 137 
indicator, 727 
in logic, 249 
ordering, 143 
runtime, 344 
VARIABLE?, 278 
Varian, H. R., 646,1039 
variational approximation, 530 
variational parameter, 530 
Vaucanson, J., 939 
Vazirani, U., 132,675, 987,1014 
VC dimension, 675 
Vecchi, M. P., 132, 157,1014 
vector, 979 
vector quantization, 571 
vector space model, 847, 859 
Veloso, M., 708, 1039 
Vempala, S., 858, 1027 
verb phrase, 792 
Vere, S. 
A,, 455, 1039 
verification, 309 
hardware, 265 
Verma, T., 529,755,1005,1027 
Verri. 
A,, 897, 1038 
version space, 683, 684 
version space collapse, 685 
VERSION-SPACE-LEARNING, 
683,686 
VERSION-SPACE-UPDATE, 683, 
683,685 
vertex (of a chart), 800 
vertex (polyhedron), 882 
vervet monkeys, 790 
Vetterling, W. T., 132, 1029 
Vickrey, W., 642 
Vienna, 954 
Vigoda, E., 580,1019 
Vinge, V., 963,1039 
Viola, P., 897, 1039 
virtual counts, 722 
visibility graph, 941 
vision, 3,5, 12, 19, 156, 865-894 
Visser, W., 309, 1008 
Vitanyi, P. M. B., 675,1018 
Viterbi algorithm, 549 
Viterbi equation, 836 
VITERBI-SEGMENTATION, 837 
VLSI layout, 68, 88, 115 
vocal tract, 571 
Volk, K., 756, 1006 
von Mises, R., 487, 1039

## [trang 1109]

von Neumann, J., 9, 186, 608, 
645,1039 
von Stengel, B., 646,1015 
von Winterfeldt, D., 608, 1039 
von Kempelen, W., 186 
von Linne, C., 363 
von Neumann, J., 9, 15, 17 
Voorhees, E. M., 860,1039 
Voronoi graph, 922 
Vossen, T., 41 1,1039 
voted perceptron, 757 
VP (verb phrase), 792 
VPI, see value of perfect 
information 
Wadsworth, C. P., 267,1006 
Waibel, A., 580, 1039 
Waldinger, R., 267, 314,315,410, 
1020,1032,1039 
Walker, E., 28, 997 
Walker, H., 756,1006 
WALKSAT, 150,223,223, 
224-226,235,357,363, 
406,408,411,416 
Wall, R., 828, 1001 
Wallace, D. L., 861,1024 
Walras, L., 9 
Walsh, M. J., 133, 1003 
Walter, G., 940 
Waltz, D., 19, 156, 756, 884, 
1036,1039 
WAM, see Warren Abstract 
Machine, 3 13 
Wang, E., 368,1037 
Wanner, E., 243,1040 
Warmuth, M., 88,675,991,1030 
WARPLAN, 410,457 
WARPLAN-C, 457 
Warren Abstract Machine, 291, 
313 
Warren, D. H. D., 289,291,313, 
410,457,793,827,1028, 
1040 
Warren, D. S., 313,1037 
washing clothes, 833 
Washington, G., 340 
Wasow, T., 828,1032 
wasp, sphex, 37 
Watkins, C. J., 644,786,1040 
Watson, J., 13 
Watson, J. D., 120,1040 
Watt, J., 15 
Wattenberg, M., 133,1012 
wavelength, 868 
weak AI, 947 
weak domination, 633 
weak method, 22 
weather reports, 85 1 
Weaver, W., 659,674, 858, 860, 
1034 
Webber, B. L., 29, 830,1007, 
1012,1040 
Weber, J., 579,875,1010 
Wefald, E. H., 13 1, 188,972,1032 
Wegbreit, B., 940,1023 
Wegman, M. N., 314,1027 
Weidenbach, C., 3 14,1040 
weight (in a neural network), 737 
weight space, 741 
weighted linear function, 172 
WEIGHTED-MAJORITY, 667 
WEIGHTED-SAMPLE, 514,515, 
515 
Weiner, N., 860 
Weinstein, S., 675,830,1007, 
1026 
Weisler, S., 29, 1037 
Weiss, G., 56, 458, 1040 
Weiss, S., 675, 860, 988, 1040 
Weiss, Y., 531, 1024,1042 
Weizenbaum, J., 961,966,1040 
Weld, D. S., 
56,368,410-412, 
456,457,962,989,1001, 
1002,1028,1036,1040 
Wellman, M. P., 10,531,532,608, 
644,645,941,999,1040 
Wells, P., 28, 1000 
Werbos, P., 644,757,786, I040 
Wermuth, N., 529,1017 
Wertheimer, M., 896 
Wesley, L. P., 458, 1041 
Wesley, M. A., 941,1040 
West, Col., 280 
Westinghouse, 455 
Weymouth, T., 940,996 
Wheatstone, C., 895,1040 
White, J. L., 309, 1008 
Whitehead, A. N., 16, 31 1,690, 
1041 
Whiter, A. M., 455,1038 
Whitney, R. A., 829,989 
Whorf, B., 243,1041 
wide content, 956 
Widrow, B., 20,757,766, 785, 
1041 
Widrow-Hoff rule, 778 
Wiener,N., 15, 162, 186,578, 
757,1031,1041 
Wilber, B. M., 314,1032 
Wilcox, B., 189,1030 
Wilczek, E, 758,989 
Wilensky, R., 24, 827, 829,959, 
1041 
Wilfong, G. T., 940, 997 
Wilkins, D. E., 185,455,457, 
458,1041 
Wilks, Y., 829,1041 
Williams, B., 55, 368,456, 1024, 
1025 
Williams, R., 610 
Williams, R. J., 644, 757,783, 
786,787,1028,1031, 
1032,1041 
Williamson, M., 457,1002 
Wilson, A,, 859,1018 
Wilson, R. A., 3,29,966,1041 
Wilson, R. J., 156,991 
Windows, 529 
Winker, S., 309,314,1042 
Winograd, S., 20,1041 
Winograd, T., 20,23,312, 860, 
991,1037,1041 
Winston, P. H., 2, 19,674,682, 
1041 
Wirth, R., 709,1041 
Witten, I. H., 824, 830, 858, 859, 
1025,1041 
Wittgenstein, L., 6, 203, 234, 326, 
363,827,1041 
Wizard, 529 
Wohler, F., 953 
Wojciechowski, W. S., 309, I041 
Wojcik, A. S., 309,1041 
Wolf, A., 828,1007 
Wolpert, D., 646,1038 
Wong, A., 859,1033 
Wood, D. E., 131,1017 
Wood, M. K., 132,1041 
Woods, T., 821 
Woods, W. A., 366,828,1041, 
1042 
Wooldridge, M., 56,1042 
Woolsey, K., 780 
word, 791 
word alignment vector, 857 
Wordnet, 860 
working memory, 708 
workspace, 917 
world model, in disambiguation, 
821 
world state, see state, world 
World War 11, 10,529,578 
World Wide Web, 27,344, 834, 
840,843,845,862 
worst possible catastrophe, 593

## [trang 1110]

Index 
Wos, L., 309,314,315,1042 
wrapper (for Internet site), 348 
Wright, 0. and W., 3 
Wright, S., 132,528,1042 
Wrightson, G., 315,1035 
Wu, D., 829,1042 
wumpus world, 197, 197-200, 
208,236,258-260,322, 
483486,491,791 
Wundt, W., 12,895 
Wygant, R. M., 312,1042 
XCON, 286 
Xerox, 851 
XML, 364,849 
xor, see exclusive or 
XTAG, 828 
Yakimovsky, Y., 609,1002 
Yale, 24 
Yarnada, K., 856,861,1005,1042 
Yan, D., 455,1004 
Yang, C. S., 859,1033 
Yang, Q., 412,456,1042 
Yannakakis, M., 133,157,990, 
1027 
Yap, R. H. C., 313,1011 
Yedidia, J., 53 1,1042 
Yip, K. M.-K., 368,1042 
Yngve, V., 828,1042 
Yob, G., 236,1042 
Yoshikawa, T., 941,1042 
Young, R. M., 456,1042 
Young, S. J., 859,1017 
Young, T., 868 
Younger, D. H., 828,1042 
Yung, M., 88,135,987,1008 
Yvanovich, M., 456,999 
2-3, 14 
Zadeh, L. A., 532,1042 
Zaidel, M., 828,1000 
Zapp, A., 897,1000 
Zaritskii, V. S., 579, 1042 
zebra puzzle, 159 
Zelle, J., 826, 830,1042 
Zermelo, E., 645,1042, 1043 
zero-sum game, 635 
Zhai, C., 859,1017 
Zhang, L., 235,1024 
Zhang, N. L., 529,1043 
Zhang, W., 131,1016 
Zhao, Y., 235,1024 
Zhivotovsky, A. A., 187,987 
Zhixing, C., 183 
Zhou, R., 131,1043 
Zhu, D. J., 941,1043 
Zilberstein, S., 457, 971, 1007, 
1043 
Zirnmermann, H.-J., 532,1043 
Zisserman, A., 896, 897,1003, 
1008,1024 
Zlotkin, G., 646,1031 
Zobrist, A. L., 189,1043 
Zog, 687 
Zuckerman, D., 114,1019 
Zuse, K., 14, 186,1043 
Zweben, M., 456,999 
Zweig, G., 580,1043 
Zytkow, J. M., 710,1017

## [trang 1111]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 1112]

A Modern 
 roach 
Stuart Russell Peter Norvig 
SECOND EDITION 
The Brst edition of Arripcinl InteUigence: A Modent Appmach has become a classic in the A1 literature. It has 
been adopted by over 600 universities in 60 countries, and h& been praised as the definitive synthesis 
of the 
field. Here's what people had to say: 
"The publication of this textbook was a mjor step forward, not only for the teaching ofAl, butfor 
the:un$ied 
view of thefield that this book introduces. Even for experts in thefield, there are important insights in almost 
every chapter" -Prof. Thomas Dietterich (Oregon State) 
"Just terrific. The book I've alwaysbeen waiting for. ..the 
A1 bible for the next decade." 
-Prof. Gerd Brewka (Vienna) 
"A marvelous achievement, a truly,beautiful book!" -Prof. Selnier Bringsjord (RPI) 
"It's a great.book, with incredible breadth 
anddepth,,.rand very well-written. Everyone I know who has used it 
in their class has lovedit." -Prof. Haym ffirsk(Rutgers) 
, . 
"I am deeply impressed by its unprecedented qitaliiy in presenting a coherent, balanced, bmad and deep, 
enjoyable picture of the field of AI. It will become the standard text for the years to come." 
-Prof. Wolfgang Bibel (Darmstadt) 
"Terrific! Well-written and well-organized, with comprehensive coverage of the material that every 
A1 student 
should know." -Prof. Martha Pollack (Michigan) 
 '. 
"Outstanding ... Its descriptions are extremely clear and readable; its organization is excellent: its examples are 
motivating: and its coverage is scholarly and thorough! ... will deservedly dominate thefield for some time." 
-Prof. Nils Nilsson (Stanford) 
"The best book available now ... It's almost as good as the book Charniak and I wmte, but more up to date. 
(Okay, I'll admit it, it may even be better than our book.)" 
-Prof. Drew McDennott (Yak) 
"A magisterial wide scope rjccount of the entirefield of Artificial Intelligence that will enliglnen pmfessors 
as well as students." -Dr. Alan Kay 
"This is the book that made me love AL" -Student (Indonesia) 
In the second edition, every chapter has been extensively rewritten. Significant new mateHal bas been 
introduced to cover areas such as constraint satisfaction, fast propositional inference, planning graphs, 
:. inteinet agents, exact prebabilistic inference, Markov Chain Monte Cdvlo techniques, Kahan Mters, ensemble learning methods, statistical learning, probabilistic natural language .models, probabilistic 
robotics, and ethicai aspee& of AI. 
The book is supported by a suite of online resonrees inchuting source code, figures, IeEhve slides, a 
directory of over 800 links to'"k1on the Weh," and an online discussion groul 
sima.cs.berkeley.edu 
. . 1 
r RENTICE HALL 
Upper Saddle Rlver, NJ 07458 
-I www.prenhall.com
