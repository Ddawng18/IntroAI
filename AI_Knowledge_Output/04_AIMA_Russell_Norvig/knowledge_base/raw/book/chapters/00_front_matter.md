---
source: AIMA 2nd edition PDF
pdf_pages: 1-29
book_pages: 0-0
section: Bìa, lời nói đầu, mục lục tổng quan
---

# Bìa, lời nói đầu, mục lục tổng quan

> Trích xuất thô từ PDF gốc, trang PDF 1–29 (trang sách 0–0). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 1]

Artificial Intelligence 
A Modern Approach 
SECOND EDITION 
Stuart Russell Peter 
Norvig 
Prentice Hall Series in Artificial Intelligence

## [trang 2]

Artificial Intelligence 
A Modern Approach 
Second Edition

## [trang 3]

PRENTICE HALL SERIES 
IN ARTIFICIAL INTELLIGENCE 
Stuart Russell and Peter Nowig, Editors 
FORSYTH & PONCE Computer Vision: A Modern Approach 
GRAHAM ANSI Common Lisp 
JURAFSKY & MARTIN speech and Languag;! Processing 
NEAPOLITAN Learning Bayesian Networks 
RUSSELL & NORVIG ArtiJicial Intelligence: A Modern Approach

## [trang 4]

Artificial Intelligence 
A Modern Approach 
Second Edition 
Stuart J. Russell and Peter Norvig 
Contributing writers: 
John F. Canny 
Douglas D. Edwards 
Jitendra M. Malik 
Sebastian Thn 
Pearson Education, Inc., Upper Saddle River; New Jersey 07458

## [trang 5]

Library of Congress 
Cataloging-in-Publicatiolz Data 
CIP Data on file. 
Vice President and Editorial Director, ECS: Marcia J. Horton 
Publisher: Alan R. Apt 
Associate Editor: Toni Dianne Holm 
Editorial Assistant: Patrick Lindner 
Vice President and Director of Production and Manufacturing, ESM: David W. Riccardi 
Executive Managing Editor: Vince O'Brien 
Assistant Managing Editor: Camille Trentacoste 
Production Editor: Irwin Zucker 
Manufacturing Manager: Trudy Pisciotti 
Manufacturing Buyer: Lisa McDowell 
Director, Creative Services: Paul Belfanti 
Creative Director: Carole Anson 
Art Editor: Greg DuIles 
Art Director: Heather Scott 
Assistant to Art Director: Geoffrey Cassar 
Cover Designers: Stuart Russell and Peter Norvig 
Cover Image Creation: Stuart Russell and Peter Norvig; Tamara Newnam and Patrice Van Acker 
Interior Designer: Stuart Russell and Peter Norvig 
Marketing Manager: Pamela Shaffer 
Marketing Assistant: Banie Reinhold 
0 2003, 1995 by Pearson Education, Inc. 
Pearson Education, Inc., 
Upper Saddle 
River, New Jersey 07458 
All rights reserved. No part of this book may he reproduced, in any form or by any means, 
without permission in writing from the publisher. 
The author and publisher of this hook have used their best efforts in preparing this hook. These efforts 
include the development, research, and testing of the theories and programs to determine their effectiveness. 
The author and publisher make no warranty of any kind, express or implied, with regard to these programs 
or the documentation contained in this hook. The author and publisher shall not be liable in any event for 
incidental or consequential damages in connection with, or arising out of, the furnishing, performance, 
or use of these programs. 
Printed in the United States of America 
ISBN 
0-13-790395-2 
Pearson Education Ltd., London 
Pearson Education Australia Pty. Ltd., Sydney 
Pearson Education Singapore, Pte. Ltd. 
Pearson Education North Asia Ltd., Hong Kong 
Pearson Education Canada, Inc., Toronto 
Pearson Educacion de Mexico. S.A. de C.V. 
Pearson Education-Japan, Tokyo 
Pearson Education Malaysia, Pte. Ltd. 
Pearson Education, Inc., Upper Saddle Rivev, New Jersey

## [trang 6]

For Loy, Gordon, and Lucy - S.J.R. 
For Kvis, Isabella, and Juliet - P.N.

## [trang 7]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 8]

Preface 
Artificial Intelligence (AI) is a big field, and this is a big book. We have tried to explore the full 
breadth of the field, which encompasses logic, probability, and continuous mathematics; perception, 
reasoning, learning, and action; and everything from rr~icroelectror~ic devices to robotic planetary 
explorers. The book is also big because we go into some depth in presenting results, although we 
strive to cover only the most central ideas in the main part of each chapter. Pointers are given to 
further results in the bibliographical notes at the end of each chapter. 
The subtitle of this book is "A Modern Approach." The intended meaning of this rather empty 
phrase is that we have tried to synthesize what is now known into a common framework, rather than 
trying to explain each subfield of A1 in its own historical context. We apologize to those whose 
subfields are, as a result, less recognizable than they might otherwiise have been. 
The main unifying theme is the idea of an intelligent agent. We define A1 as the study of 
agents that receive percepts from the environment and perform actions. Each such agent implements a 
function that maps percept sequences to actions, and we cover different ways to represent these func- 
tions, such as production systems, reactive agents, real-time cortditional planners, neural networks, 
and decision-theoretic systems. We explain the role of learning as extending the reach of the designer 
into unknown environments, and we show how that role constrains agent design, favoring explicit 
knowledge representation and reasoning. We treat robotics and vision not as independently defined 
problems, but as occurring in the service of achieving goals. We stress the importance of the task 
environment in determining the appropriate agent design. 
Our primary aim is to convey the ideas that have emerged over the past fifty years of A1 research 
and the past two millenia of related work. We have tried to avoid excessive formality in the presen- 
tation of these ideas while retaining precision. Wherever appropriate, we have included pseudocode 
algorithms to make the ideas concrete; our pseudocode is described briefly in Appendix B. Implemen- 
tations in several 
programming languages are available on the book's Web site, aima.cs.berkeley.edu. 
This book is primarily intended for use in an undergraduate course or course sequence. It can 
also be used in a graduate-level course (perhaps with the addition of some of the primary sources 
suggested in the bibliographical notes). Because of its comprehensive coverage and large number of 
detailed algorithms, it is useful as a primary reference volume for A1 graduate students and profes- 
sionals wishing to branch out beyond their own subfield. The only prerequisite is familiarity with 
basic concepts of computer science (algorithms, data structures, complexity) at a sophomore level. 
Freshman calculus is useful for understanding neural networks and statistical learning in detail. Some 
of the required mathematical background is supplied in Appendix A. 
Overview of the book 
The book is divided into eight parts. Part I, Artificial Intelligence, offers a view of the A1 enterprise 
based around the idea of intelligent agents-systems that can decide what to do and then do it. Part 
11, Problem Solving, concentrates on methods for deciding what to do when one needs to think ahead 
several steps-for example in navigating across a country or playing chess. Part 111, Knowledge and 
Reasoning, discusses ways to represent knowledge about the world-how it works, what it is currently 
like, and what one's actions inight do-and how to reason logically with that knowledge. Part IV, 
Planning, then discusses how to use these reasoning methods to decide what to do, particularly by 
constructing plans. Part V, Uncertain Knowledge and Reasoning, is analogous to Parts I11 and IV, 
but it concentrates on reasoning and decision making in the presence of uncertainty about the world, 
as might be faced, for example, by a system for medical diagnosis and treatment. 
Together, Parts 11-V describe that part of the intelligent agent responsible for reaching decisions. 
Part VI, Learning, describes methods for generating the knowledge required by these decision-making

## [trang 9]

... vlll Preface 
components. Part VII, Communicating, Perceiving, and Acting, describes ways in which an intel- 
ligent agent can perceive its environment so as to know what is going on, whether by vision, touch, 
hearing, or understanding language, and ways in which it can turn its plans into real actions, either as 
robot motion or as natural language utterances. Finally, Part VIII, Conclusions, analyzes the past and 
future of A1 and the philosophical and ethical implications of artificial intelligence. 
Changes from the first edition 
Much has changed in A1 since the publication of the first edition in 1995, and much has changed in this 
book. Every chapter has been significantly rewritten to reflect the latest work in the field, to reinterpret 
old work in a way that is more cohesive with new findings, and to improve the pedagogical flow of 
ideas. Followers of A1 should be encouraged that current techniques are much more practical than 
those of 1995; for example the planning algorithms in the first edition could generate plans of only 
dozens of steps, while the algorithms in this edition scale up to tens of thousands of steps. Similar 
orders-of-magnitude improvements are seen in probabilistic inference, language processing, and other 
subfields. The following are the most notable changes in the book: 
In Part I, we acknowledge the historical contributions of control theory, game theory, economics, 
and neuroscience. This helps set the tone for a more integrated coverage of these ideas in 
subsequent chapters. 
In Part 11, online search algorithms are covered and a new chapter on constraint satisfaction has 
been added. The latter provides a natural connection to the material on logic. 
In Part 111, propositional logic, which was presented as a stepping-stone to first-order logic in 
the first edition, is now presented as a useful representation language in its own right, with fast 
inference algorithms and circuit-based agent designs. The chapters on first-order logic have 
been reorganized to present the material more clearly and we have added the Internet shopping 
domain as an example. 
In Part IV, we include newer planning methods such as GRAPHPLAN and satisfiability-based 
planning, and we increase coverage of scheduling, conditional planning, hierarchcal planning, 
and multiagent planning. 
In Part V, we have augmented the material on Bayesian networks with new algorithms, such 
as variable elimination and Markov Chain Monte Carlo, and we have created a new chapter on 
uncertain temporal reasoning, covering hidden Markov models, Kalman filters, and dynamic 
Bayesian networks. The coverage of Markov decision processes is deepened, and we add sec- 
tions on game theory and mechanism design. 
In Part VI, we tie together work in statistical, symbolic, and neural learning and add sections on 
boosting algorithms, the EM algorithm, instance-based learning, and kernel methods (support 
vector machines). 
In Part VII, coverage of language processing adds sections on discourse processing and gram- 
mar induction, as well as a chapter on probabilistic language models, with applications to in- 
formation retrieval and machine translation. The coverage of robotics stresses the integration of 
uncertain sensor data, and the chapter on vision has updated material on object recognition. 
In Part VIII, we introduce a section on the ethical implications of AI. 
Using this book 
The book has 27 chapters, each requiring about a week's worth of lectures, so working through the 
whole book requires a two-semester sequence. Alternatively, a course can be tailored to suit the inter- 
ests of the instructor and student. Through its broad coverage, the book can be used to support such

## [trang 10]

Preface 1x 
courses, whether they are short, introductory undergraduate courses or specialized graduate courses on 
advanced topics. Sample syllabi from the more than 600 universities and colleges that have adopted 
the first edition are shown on the Web at aima.cs.berkeley.edu, along with suggestions to help you find 
a sequence appropriate to your needs. 
The book includes 385 exercises. Exercises requiring significant programming are marked with 
a keyboard icon. These exercises can best be solved by taking advantage of the code repository at 
- 
- 
 aima.cs.berke1ey.edu. Some of them are large enough to be considered term projects. A. number of 
pq exercises require some investigation of the literature; these are marked with a book icon. 
Throughout the book, important points are marked with a pointing icon. We have included an 
extensive index of around 10,000 items to make it easy to ffind things in the book. Wherever a new 
NEW TERM term is first defined, it is also marked in the margin. 
Using the Web site 
At the aima.cs.berkeley.edu Web site you will find: 
implementations of the algorithms in the book in several programming languages, 
a list of over 600 schools that have used the book, many with links to online course materials, 
an annotated list of over 800 links to sites around the ~~eb with useful A1 content, 
a chapter by chapter list of supplementary material and links, 
instructions on how to join a discussion group for the book, 
instructions on how to contact the authors with questions or comments, 
0 instructions on how to report errors in the book, in the likely event that some exist, and 
copies of the figures in the book, along with slides and other material for instructors. 
Acknowledgments 
Jitendra Malik wrote most of Chapter 24 (on vision). Most of Chapter 25 (on robotics) was written 
by Sebastian Thrun in this edition and by John Canny in the first edition. Doug Edwards researched 
the historical notes for the first edition. Tim Huang, Mark Baskin, and Cynthia Bruyns helped with 
formatting of the diagrams and algorithms. Alan Apt, Sondra Chavez, Toni Holm, Jake Warde, Irwin 
Zucker, and Camille Trentacoste at Prentice Hall tried their best to keep us on schedule and made 
many helpful suggestions on the book's design and content. 
Stuart would like to thank his parents for their continued support and encouragement and his 
wife, Loy Sheflott, for her endless patience and boundless wisdom. He hopes that Gordon and Lucy 
will soon be reading this. RUGS (Russell's Unusual Group of Students) have been unusually helpful. 
Peter would like to thank his parents (Torsten and Gerda) for getting him started, and his wife 
(Kris), children, and friends for encouraging and tolerating him through the long hours of !writing and 
longer hours of rewriting. 
We are indebted to the librarians at Berkeley, Stanford, MI?; and NASA, and to the developers 
of CiteSeer and Google, who have revolutionized the way we do research. 
We can't thank all the people who have used the book and made suggestions, but we would 
like to acknowledge the especially helpful comments of Eyal Amnr, Krzysztof Apt, Ellery Aziel, Jeff 
Van Baalen, Brian Baker, Don Barker, Tony Barrett, James Newton Bass, Don Beal, Howard Beck, 
Wolfgang Bibel, John Binder, Larry Bookman, David R. Boxall, Gerhard Brewka, Selmer Bringsjord, 
Carla Brodley, Chris Brown, Wilhelm Burger, Lauren Burka, Joao Cachopo, Murray Campbell, Nor- 
man Carver, Emmanuel Castro, Anil Chakravarthy, Dan Chisarick, Roberto Cipolla, David Cohen, 
James Coleman, Julie Ann Comparini, Gary Cottrell, Ernest Davis, Rina Dechter, Tom Dietterich, 
Chuck Dyer, Barbara Engelhardt, Doug Edwards, Kutluhan Erol, Oren Etzioni, Hana Filip, Douglas

## [trang 11]

X Preface 
Fisher, Jeffrey Forbes, Ken Ford, John Fosler, Alex Franz, Bob Futrelle, Marek Galecki, Stefan Ger- 
berding, Stuart Gill, Sabine Glesner, Seth Golub, Gosta Grahne, Russ Greiner, Eric Grimson, Barbaxa 
Grosz, Larry Hall, Steve Hanks, Othar Hansson, Ernst Heinz, Jim Hendler, Christoph Herrmann, Vas- 
ant Honavar, Tim Huang, Seth Hutchinson, Joost Jacob, Magnus Johansson, Dan Jurafsky, Leslie 
Kaelbling, Keiji Kanazawa, Surekha Kasibhatla, Simon Kasif, Henry Kautz, Gernot Kerschbaumer, 
Richard Kirby, Kevin Knight, Sven Koenig, Daphne Koller, Rich Korf, James Kurien, John Lafferty, 
Gus Larsson, John Lazzaro, Jon LeBlanc. Jason Leatherman, Frank Lee, Edward Lim, Pierre Lou- 
veaux, Don Loveland, Sridhar Mahadevan, Jim Martin, Andy Mayer, David McGrane, Jay Mendel- 
sohn, Brian Milch, Steve Minton, Vibhu Mittal, Leora Morgenstern, Stephen Muggleton, Kevin Mur- 
phy, Ron Musick, Sung Myaeng, Lee Naish, Pandu Nayak, Bernhard Nebel, Stuart Nelson, XuanLong 
Nguyen, Illah Nourbakhsh, Steve Omohundro, David Page, David Palmer, David Parkes, Ron Parr, 
Mark Paskin, Tony Passera, Michael Pazzani, Wim Pijls, Ira Pohl, Martha Pollack, David Poole, Bruce 
Porter, Malcolm Pradhan, Bill Pringle, Lorraine Prior, Greg Provan, William Rapaport, Philip Resnik, 
Francesca Rossi, Jonathan Schaeffer, Richard Scherl, Lars Schuster, Soheil Shams, Stuart Shapiro, 
Jude Shavlik, Satinder Singh, Daniel Sleator, David Smith, Bryan So, Robert Sproull, Lynn Stein, 
Larry Stephens, Andreas Stolcke, Paul Stradling, Devika Subramanian, Rich Sutton, Jonathan Tash, 
Austin Tate, Michael Thielscher, William Thompson, Sebastian Thrun, Eric Tiedemann, Mark Tor- 
rance, Randall Upham, Paul Utgoff, Peter van Beek, Hal Varian, Sunil Vemuri, Jim Waldo, Bonnie 
Webber, Dan Weld, Michael Wellman, Michael Dean White, Karnin Whitehouse, Brian Williams, 
David Wolfe, Bill Woods, Alden Wright, Richard Yen, Weixiong Zhang, Shlomo Zilberstein, and the 
anonymous reviewers provided by Prentice Hall. 
About the Cover 
The cover image was designed by the authors and executed by Lisa Marie Sardegna and Maryann 
Simmons using SGI InventorTM and Adobe 
~hotosho~~~. The cover depicts the following items 
from the history of AI: 
1. Aristotle's planning algorithm from De Motu Animalium (c. 400 B.C.). 
2. Ramon Lull's concept generator from Ars Magna (c. 1300 A.D.). 
3. Charles Babbage's Difference Engine, a prototype for the first universal computer (1848). 
4. Gottlob Frege's notation for first-order logic (1789). 
5. Lewis Carroll's diagrams for logical reasoning (1886). 
6. Sewall Wright's probabilistic network notation (1921). 
7. Alan Turing (1912-1954). 
8. Shakey the Robot (1969-1973). 
9. A modern diagnostic expert system (1993).

## [trang 12]

About the Authors 
Stuart Russell was born in 1962 in Portsmouth, England. He received his B.A. with first-class hon- 
ours in physics from Oxford University in 1982, and his Ph.D. in computer science from Stanford in 
1986. He then joined the faculty of the University of California at Berkeley, where he is a professor 
of computer science, director of the Center for Intelligent Systems, and holder of the Smith-Zadeh 
Chair in Engineering. In 1990, he received the Presidential Young Investigator Award of the National 
Science Foundation, and in 1995 he was cowinner of the Computers and Thought Award. He was a 
1996 Miller Professor of the University of California and was appointed to a Chancellor's Professor- 
ship in 2000. In 1998, he gave the Forsythe Memorial Lectures at Stanford University. He is a Fellow 
and former Executive Council member of the American Association for Artificial Intelligence. He has 
published over 100 papers on a wide range of topics in artificial intelligence. His other books include 
The Use of Knowledge in Analogy and Induction and (with Eric Wefald) Do the Right Thing: Studies 
in Limited Rationality. 
Peter Norvig is director of Search Quality at Google, Inc. He is a Fellow and Executive Council 
member of the American Association for Artificial Intelligence. Previously, he was head of the Com- 
putational Sciences Division at NASA Ames Research Center, where he oversaw NASA's research 
and development in artificial intelligence and robotics. Before that. he served as chief scientist at Jun- 
glee, where he helped develop one of the first Internet information extraction services, and as a senior 
scientist at Sun Microsystems Laboratories working on intelligent information retrieval. He received 
a B.S. in applied mathematics from Brown University and a Ph.D. in computer science from the Uni- 
versity of California at Berkeley. He has been a professor at the University of Southern California and 
a research faculty member at Berkeley. He has over 50 publications in computer science including 
the books Paradigms of AI Programming: Case Studies in Common Lisp, Verbmobil: A Translation 
System for Face-to-Face Dialog, and Intelligent Help Systems for rJNIX.

## [trang 13]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 14]

Summary of Contents 
I Artificial Intelligence 
1 Introduction 
.................................................................. 1 
2 Intelligent Agents 
............................................................... 32 
I1 Problem-solving 
.................................................. 3 Solving Problems by Searching 59 
................................................ 4 Informed Search and Exploration 94 
................................................ 5 Constraint Satisfaction Problems 137 
......................... ................................... 6 Adversarial Search , 161 
I11 Knowledge and reasoning 
7 Logical Agents 
................................................................. 194 
8 First-Order Logic 
............................................................... 240 
9 Inference in First-Order Logic ................................................. 272 
10 Knowledge Representation 
...................................................... 320 
IV Planning 
11 Planning 
...................................................................... 375 
......................................... 12 Planning and Acting in the Real World 417 
V Uncertain knowledge and reasoning 
13 Uncertainty 
................................................................... 462 
14 Probabilistic Reasoning 
........................................................ 492 
................................................ 15 Probabilistic Reasoning over Time 537 
16 Making Simple Decisions 
....................................................... 584 
17 Making Complex Decisions 
....................................................... 613 
VI Learning 
18 Learning from Observations 
................................................... 649 
19 Knowledge in Learning 
........................................................ 678 
20 Statistical Learning Methods 
................................................... 712 
21 Reinforcement Learning 
....................................................... 763 
VII Communicating, perceiving, and acting 
22 Communication 
............................................................... 790 
23 Probabilistic Language Processing 
.............................................. 834 
24 Perception 
..................................................................... -863 
25 Robotics 
....................................................................... -901 
VIII Conclusions 
26 Philosophical Foundations 
..................................................... 947 
27 AI: Present and Future 
......................................................... 968 
A Mathematical background 
...................................................... 977 
B Notes on Languages and Algorithms 
............................................ 984 
Bibliography 987 
Index 1045

## [trang 15]

*[KHÔNG RÕ: trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công]*

## [trang 16]

Contents 
I Artificial Intelligence 
1 Introduction 
1.1 WhatisAI? ...................................... 
...................... Acting humanly: The Turing Test approach 
................ Thinking humanly: The cognitive modeling approach 
................. Thinking rationally: The "laws of thought" approach 
.................... Acting rationally: The rational agent approach 
...................... 1.2 The Foundations of Artificial Intelligence 
............................ . Philosophy (428 B c .- present) 
............................. . Mathematics (c 800-present) 
.............................. Economics (1776-present) 
............................. Neuroscience (1861-present) 
.............................. Psychology (1 879-present) 
........................ Computer engineering (1940-present) 
.................... Control theory and Cybernetics (1948-present) 
.............................. Linguistics (1957-present) 
1.3 The History of Artificial Intelligence ......................... 
.................. The gestation of artificial intelligence (1943-1955) 
The birth of artificial intelligence (1956) ....................... 
.................. Early enthusiasm, great expectations (1952-1969) 
A dose of reality (1966-1973) ............................. 
............ Knowledge-based systems: The key to power? (1969-1979) 
A1 becomes an industry (1980-present) ....................... 
................... The return of neural networks (1986-present) 
A1 becomes a science (1987-present) ........................ 
................. The emergence of intelligent agents (1995-present) 
1.4 The State of the Art 
 .................................. 
1.5 Summary 
........................................ 
Bibliographical and Historical Notes ............................. 
Exercises 
 ........................................... 
Intelligent Agents 
2.1 Agents and Environments 
 ............................... 
..................... 2.2 Good Behavior: The Concept of Rationality 
Performance measures 
................................. 
Ratioilality 
 ....................................... 
Omniscience. learning. and autonomy ......................... 
2.3 The Nature of Environments .............................. 
Specifying the task environment 
............................ 
Properties of task environments 
 ............................ 
2.4 The Structure of Agents 
 ................................ 
.................................... Agent programs 
Simple reflex agents 
 .................................. 
Model-based reflex agents 
 ..............................

## [trang 17]

xvi Contents 
Goal-based agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49 
Utility-based agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5 1 
Learning agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . , . . . . . . . 51 
2.5 Summa .......................................... 54 
Bibliographical and Historical Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 55 
Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56 
3 Solving Problems by Searching 59 
3.1 Problem-Solving Agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59 
Well-defined problems and solutions . . . . . . . . . . . . . . . . . . . . . . . . . 62 
Formulating problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62 
3.2 Example Problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64 
Toy problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64 
Real-world problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 67 
3.3 Searching for Solutions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69 
Measuring problem-solving performance . . . . . . . . . . . . . . . . . . . . . . . 7 1 
3.4 Uninformed Search Strategies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73 
Breadth-first search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73 
Depth-first search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75 
Depth-limited search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 77 
Iterative deepening depth-first search . . . . . . . . . . . . . . . . . . . . . . . . . 78 
Bidirectional search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 79 
Comparing uninformed search strategies . . . . . . . . . . . . . . . . . . . . . . . 8 1 
3.5 Avoiding Repeated States . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 1 
3.6 Searching with Partial Information . . . . . . . . . . . . . . . . . . . . . . . . . . 83 
Sensorless problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 84 
Contingency problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86 
3.7 Summary ........................................ 87 
Bibliographical and Historical Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88 
Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89 
4 Informed Search and Exploration 
4.1 Informed (Heuristic) Search Strategies . . . . . . . , . . . . . . . . . . . . . . . . 
Greedy best-first search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
A* search: Minimizing the total estimated solution cost . . . . . . . . . . . . . . . 
Memory-bounded heuristic search . . . . . . . . . . . . . . . . . . . . . . . . . . 
Learning to search better . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
4.2 Heuristic Functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
The effect of heuristic accuracy on performance . . . . . . . . . . . . . . . . . . . 
Inventing admissible heuristic functions . . . . . . . . . . . . . . . . . . . . . . . 
Learning heuristics from experience . . . . . . . . . . . . . . . . . . . . . . . . . 
4.3 Local Search Algorithms and Optimization Problems . . . . . . . . . . . . . . . . 
Hill-climbing search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Simulated annealing search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Local beam search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Genetic algorithms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
4.4 Local Search in Continuous Spaces . . . . . . . . . . . . . . . . . . . . . . . . . .

## [trang 18]

Contents xvii 
4.5 Online Search Agents and Unknown Environ~r~er~ts ................. 122 
Online search problems 
 ................................ 123 
Online search agents 
.................................. 125 
Online local search 
 .................................. 126 
Learning in online search 
 ............................... 127 
4.6 Summary 
........................................ 129 
Bibliographical and Historical Notes ............................. 130 
Exercises 
 ........................................... 134 
5 Constraint Satisfaction Problems 137 
5.1 Constraint Satisfaction Problems ........................... 137 
5.2 Backtracking Search for CSPs ............................. 141 
Variable and value ordering .............................. 143 
Propagating information through constraints ..................... 144 
Intelligent backtracking: looking backward ...................... 148 
5.3 Local Search for Constraint Satisfaction Problems .................. 150 
5.4 The Structure of Problems 
 ............................... 151 
5.5 Summary 
........................................ 155 
Bibliographical and Historical Notes 
 ............................. 156 
Exercises 
 ........................................... 158 
6 Adversarial Search 161 
6.1 Games 161 ......................................... 
6.2 Optimal Decisions in Games 
 ............................. 162 
Optimal strategies 
 ................................... 163 
The minimax algorithm 
 ................................ 165 
Optimal decisions in multiplayer games ........................ 165 
6.3 Alpha-Beta Pruning 
 .................................. 167 
6.4 Imperfect. Real-Time Decisions 
 ............................ 171 
Evaluation functions 
 .................................. 171 
Cutting off search 
 ................................... 173 
6.5 Games That Include an Element of Chance ...................... 175 
Position evaluation in games with chance nodes ................... 177 
Complexity of expectiminimax 
 ........................ 177 
Card games 
 ...................................... 179 
6.6 State-of-the-Art Game Programs 
 ........................... 180 
6.7 Discussion 183 ....................................... 
6.8 Summary 185 ........................................ 
Bibliographical and Historical Notes 
 ............................. 186 
Exercises 
 ........................................... 189 
111 Knowledge and reasoning 
7 Logical Agents 194 
7.1 Knowledge-Based Agents 
 ............................... 195 
7.2 The Wumpus World 
 .................................. 197 
7.3 Logic 200 .......................................... 
7.4 Propositional Logic: A Very Simple Logic ................. 204 
......................................... Syntax 204

## [trang 19]

xviii Contents 
Semantics ....................................... 
A simple knowledge base . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Equivalence, validity, and satisfiability . . . . . . . . . . . . . . . . . . . . . . . . 
7.5 Reasoning Patterns in Propositional Logic . . . . . . . . . . . . . . . . . . . . . . 
Resolution . . . . . . . . . . . . . . . . . . . . , , . . , . . . . . . . . . . . . . . 
Forward and backward chaining . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
7.6 Effective propositional inference . . . . . . . . . . . . . . . . . . . . . . . . . . . 
A complete backtraclung algorithm . . . . . . . . . . . . . . . . . . . . . . . . . . 
Local-search algorithms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Hard satisfiability problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
7.7 Agents Based on Propositional Logic . . . . . . . . . . . . . . . . . . . . . . . . . 
Finding pits and wumpuses using logical inference . . . . . . . . . . . . . . . . . . 
Keeping track of location and orientation . . . . . . . . . . . . . . . . . . . . . . . 
Circuit-based agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
A comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
7.8 Summary ........................................ 
Bibliographical and Historical Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
8 First-Order Logic 
8.1 Representation Revisited . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
8.2 Syntax and Semantics of First-Order Logic . . . . . . . . . . . . . . . . . . . . . . 
Models for first-order logic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Symbols and interpretations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Terms ......................................... 
Atomic sentences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Complex sentences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Quantifiers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Equality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
8.3 Using First-Order Logic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Assertions and queries in first-order logic . . . . . . . . . . . . . . . . . . . . . . . 
The kinship domain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Numbers, sets, and lists . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
The wumpus world . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
8.4 Knowledge Engineering in First-Order Logic . . . . . . . . . . . . . . . . . . . . . 
The knowledge engineering process . . . . . . . . . . . . . . . . . . . . . . . . . . 
The electronic circuits domain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
8.5 Summary ........................................ 
Bibliographical and Historical Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
9 Inference in First-Order Logic 
9.1 Propositional vs. First-Order Inference . . . . . . . . . . . . . . . . . . . . . . . . 
Inference rules for quantifiers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Reduction to propositional inference . . . . . . . . . . . . . . . . . . . . . . . . . 
9.2 Unification and Lifting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
A first-order inference rule . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Unification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

## [trang 20]

Contents xix 
.................................. Storage and retrieval 
................................... 9.3 Forward Chaining 
First-order definite clauses 
............................... 
......................... A simple forward-chaining algorithm 
............................... Efficient forward chaining 
9.4 Backward Chaining 
 .................................. 
............................ A backward chaining algorithm 
.................................. Logic programming 
Efficient implementation of logic programs ...................... 
........................ Redundant inference and infinite loops 
Constraint logic programming ............................. 
9.5 Resolution 
 ....................................... 
..................... Conjunctive normal form for first-order logic 
The resolution inference rule ............................. 
.................................... Example proofs 
Completeness of resolution 
 .............................. 
................................. Dealing with equality 
.................................. Resolution strategies 
.................................... Theorem provers 
9.6 Summary 
........................................ 
Bibliographical and Historical Notes 
 ............................. 
Exercises 
 ........................................... 
10 Knowledge Representation 
10.1 Ontological Engineering 
................................ 
10.2 Categories and Objects 
 ................................ 
Physical composition 
 ................................. 
Measurements 
 ..................................... 
Substances and objects 
 ................................ 
10.3 Actions, Situations. and Events 
 ........................... 
The ontology of situation calculus 
.......................... 
Describing actions in situation calculus ........................ 
Solving the representational frame problem ...................... 
Solving the inferential frame problem 
......................... 
Time and event calculus 
 ................................ 
Generalized events 
 ................................... 
Processes 
........................................ 
Intervals ........................................ 
Fluents and objects 
 .................................. 
10.4 Mental Events and Mental Objects 
 .......................... 
A formal theoly of beliefs 
 ............................... 
Knowledgeandbelief 
 ................................. 
Knowledge. time. and action 
 ............................. 
10.5 The Internet Shopping World 
 ............................. 
Comparing offers 
 ................................... 
10.6 Reasoning Systems for Categories 
 .......................... 
Semantic networks 
................................... 
Description logics 
 .................................. 
1 0.7 Reasoning with Default Information 
 .........................

## [trang 21]

xx Contents 
Open and closed worlds 
 ................................ 354 
.................... Negation as failure and stable model semantics 356 
........................... Circumscription and default logic 358 
.............................. 10.8 Truth Maintenance Systems 360 
........................................ 10.9 Summary 362 
............................. Bibliographical and Historical Notes 363 
........................................... Exercises 369 
IV Planning 
11 Planning 375 
................................. 11.1 The Planning Problem 375 
.......................... The language of planning problems 377 
............................ Expressiveness and extensions 378 
............................. Example: Air cargo transport 380 
........................... Example: The spare tire problem 381 
.............................. Example: The blocks world 381 
........................... 1 1.2 Planning with State-Space Search 382 
.............................. Forward state-space search 382 
............................. Backward state-space search 384 
............................ Heuristics for state-space search 386 
................................. 1 1.3 Partial-Order Planning 387 
........................... A partial-order planning example 391 
.................... Partial-order planning with unbound variables 393 
......................... Heuristics for partial-order planning 394 
.................................... 1 1.4 Planning Graphs 395 
....................... Planning graphs for heuristic estimation 397 
.............................. The GRAPHPLAN algorithm 398 
............................. Termination of GRAPHPLAN 401 
.......................... 11.5 Planning with Propositional Logic 402 
................. Describing planning problems in propositional logic 402 
........................ Complexity of propositional encodings 405 
........................... 1 1.6 Analysis of Planning Approaches 407 
....................................... 11.7 Summary. 408 
............................. Bibliographical and Historical Notes 409 
........................................... Exercises 412 
12 Planning and Acting in the Real World 417 
............................ 12.1 Time. Schedules. and Resources 417 
......................... Scheduling with resource constraints 420 
......................... 12.2 Hierarchical Task Network Planning 422 
......................... Representing action decompositions 423 
...................... Modifying the planner for 
decompositiorls 425 
....................................... Discussion 427 
.................. 12.3 Planning and Acting in Nondeterministic Domains 430 
................................. 12.4 Conditional Planning 433 
................ Conditional planning in fully observable environments 433 
.............. Conditional planning in partially observable environments 437 
........................ 12.5 Execution Monitoring and Replanning 441

## [trang 22]

Contents xxi 
.................................. 12.6 Continuous Planning 445 
12.7 MultiAgent Planning ................................. 449 
Cooperation: Joint goals and plans ........................... 450 
Multibody planning .................................. 451 
Coordination mechanisms ............................... 452 
...................................... Competition 454 
12.8 Summary 
........................................ 454 
Bibliographical and Historical Notes ............................. 455 
Exercises 
 .......................................... 459 
V Uncertain knowledge and reasoning 
13 Uncertainty 462 
13.1 Acting under Uncertainty ............................... 462 
Handling uncertain knowledge ............................ 463 
Uncertainty and rational decisions ........................... 465 
Design for a decision-theoretic agent ......................... 466 
13.2 Basic Probability Notation ............................... 466 
Propositions 
 ...................................... 467 
Atomic events 
 ..................................... 468 
Prior probability 
 .................................... 468 
Conditional probability 
 ................................ 470 
13.3 The Axioms of Probability 
 .............................. 471 
Using the axioms of probability ............................ 473 
Why the axioms of probability are reasonable ..................... 473 
13.4 Inference Using Full Joint Distributions ........................ 475 
13.5 Independence 
 ..................................... 477 
13.6 Bayes' Rule and Its Use 
 ................................ 479 
Applying Bayes' rule: The simple case ........................ 480 
Using Bayes' rule: Combining evidence ....................... 481 
13.7 The Wumpus World Revisited 
 ............................. 483 
13.8 Summary 
........................................ 486 
Bibliographical and Historical Notes 
 ............................. 487 
Exercises 
 ........................................... 489 
14 Probabilistic Reasoning 492 
14.1 Representing Knowledge in an Uncertain Domain .................. 492 
14.2 The Semantics of Bayesian Networks 
 ......................... 495 
Representing the full joint distribution ........................ 495 
Conditional independence relations in Bayesian networks .............. 499 
14.3 Efficient Representation of Conditional Distributiions ................. 500 
14.4 Exact Inference in Bayesian Networks ........................ 504 
Inference by enumeration 
 ............................... 504 
The variable elimination algorithm 
 .......................... 507 
The complexity of exact inference 
........................... 509 
Clustering algorithms 
 ................................. 510 
14.5 Approximate Inference in Bayesian Networks .................... 511 
Direct sampling methods 
 ............................... 511 
Inference by Markov chain simulation ........................ 5 16

## [trang 23]

xxii Contents 
................ 14.6 Extending Probability to First-Order Representations 519 
...................... 14.7 Other Approaches to Uncertain Reasoning 523 
..................... Rule-based methods for uncertain reasoning 524 
.................. Representing ignorance: Dempster-Shafer theory 525 
................. Representing vagueness: Fuzzy sets and fuzzy logic 526 
........................................ 14.8 Summary 528 
............................. Bibliographical and Historical Notes 528 
........................................... Exercises 533 
15 Probabilistic Reasoning over Time 
................................. 15.1 Time and Uncertainty 
................................ States and observations 
................... Stationary processes and the Markov assumption 
............................. 15.2 Inference in Temporal Models 
................................ Filtering and prediction 
Smoothing 
 ....................................... 
........................... Finding the most likely sequence 
................................ 15.3 Hidden Markov Models 
............................. Simplified matrix algorithms 
..................................... 15.4 Kalman Filters 
............................ Updating Gaussian distributions 
.......................... A simple one-dimensional example 
.................................... The general case 
........................... Applicability of Kalman filtering 
............................. 15.5 Dynamic Bayesian Networks 
.................................. Constructing DBNs 
............................... Exact inference in DBNs 
........................... Approximate inference in DBNs 
.................................. 15.6 Speech Recognition 
..................................... Speech sounds 
Words 
 ......................................... ....................................... Sentences 
............................. Building a speech recognizer 
........................................ 15.7 Summary 
............................. Bibliographical and Historical Notes 
........................................... Exercises 
16 Making Simple Decisions 584 
.................. 16.1 Combining Beliefs and Desires under Uncertainty 584 
.............................. 16.2 The Basis of Utility Theory 586 
.......................... Constraints on rational preferences 586 
............................... And then there was Utility 588 .................................... 16.3 Utility Functions 589 .................................. The utility of money 589 
.......................... Utility scales and utility assessment 591 
............................ 16.4 Multiattribute Utility Functions 593 ....................................... Dominance 594 
..................... Preference structure and multiattribute utility 596 ................................... 16.5 Decision Networks 597

## [trang 24]

Contents xxiii 
Representing a decision problem with a decision network .............. 598 
............................. Evaluating decision networks 599 
16.6 The Value of Information ............................... 600 
A simple example ................................... 600 
A general formula ................................... 601 
Properties of the value of information ......................... 602 
Implementing an information-gathering agent .................... 603 
16.7 Decision-Theoretic Expert Systems .......................... 604 
16.8 Summary ........................................ 607 
Bibliographical and Historical Notes ............................. 607 
Exercises ........................................... 609 
17 Making Complex Decisions 
............................. 17.1 Sequential Decision Problems 
...................................... An example 
Optimality in sequential decision problems ...................... 
..................................... 17.2 Value Iteration 
.................................... Utilities of states 
The value iteration algorithm ............................. 
Convergence of value iteration ............................ 
..................................... 17.3 Policy Iteration 
17.4 Partially observable MDPs .............................. 
17.5 Decision-Theoretic Agents .............................. 
17.6 Decisions with Multiple Agents: Game Theory .................... 
17.7 Mechanism Design 
 .................................. 
........................................ 17.8 Summary 
13ibliographical and Historical Notes ............................. 
........................................... Exercises 
VI Learning 
18 Learning from Observations 
18.1 Forms of Learning 
 ................................... 
18.2 Inductive Learning 
 ................................... 
18.3 Learning Decision Trees 
 ................................ 
........................ Decision trees as performance elements 
............................ Expressiveness of decision trees 
........................ Inducing decision trees from examples 
Choosing attribute tests 
 ................................ 
Assessing the performance of the learning algorithm ................. 
Noise and overfitting 
.................................. 
Broadening the applicability of decision trees ..................... 
18.4 Ensemble Learning 
 .................................. 
18.5 Why Learning Works: Computational Learning Theory ............... 
How many examples are needed? ........................... 
Learning decision lists 
 ................................. 
Discussion 
 ....................................... 
18.6 Summary 
 ........................................ 
Bibliographical and Historical Notes 
 .............................

## [trang 25]

xxiv Contents 
........................................... Exercises 676 
19 Knowledge in Learning 678 
.......................... 19.1 A Logical Formulation of Learning 678 
............................... Examples and hypotheses 678 
............................ Current-best-hypothesis search 680 
............................... Least-commitment search 683 
................................ 19.2 Knowledge in Learning 686 
................................ Some simple examples 687 
................................. Some general schemes 688 
............................. 19.3 Explanation-Based Learning 690 
........................ Extracting general rules from examples 691 
.................................. Improving efficiency 693 
........................ 19.4 Learning Using Relevance Information 694 
........................... Determining the hypothesis space 695 
...................... Learning and using relevance information 695 
............................. 19.5 Inductive Logic Programming 697 
...................................... An example 699 
......................... Top-down inductive learning methods 701 
....................... Inductive learning with inverse deduction 703 
................ Malung discoveries with inductive logic programming 705 
........................................ 19.6 Summary 707 
............................. Bibliographical and Historical Notes 708 
........................................... Exercises 710 
20 Statistical Learning Methods 712 
.................................. 20.1 Statistical Learning 712 
............................. 20.2 Learning with Complete Data 716 
.............. Maximum-likelihood parameter learning: Discrete models 716 
.................................. Naive Bayes models 718 
............ Maximum-likelihood parameter learning: Continuous models 719 
.............................. Bayesian parameter learning 720 
............................. Learning Bayes net structures 722 
................. 20.3 Learning with Hidden Variables: The EM Algorithm 724 
.............. Unsupervised clustering: Learning mixtures of Gaussians 725 
.................. Learning Bayesian networks with hidden variables 727 
........................... Learning hidden Markov models 731 
........................ The general form of the EM algorithm 731 
................. Learning Bayes net structures with hidden variables 732 
............................... 20.4 Instance-Based Learning 733 
............................... Nearest-neighbor models 733 
..................................... Kernel models 735 
20.5 Neural Networks .................................... 736 
................................ Units in neural networks 737 
................................... Networkstructures 738 
............... Single layer feed-forward neural networks (perceptrons) 740 
....................... Multilayer feed-forward neural networks 744 
.......................... Learning neural network structures 748 
.................................... 20.6 Kernel Machines 749

## [trang 26]

Contents xxv 
20.7 Case Study: Handwritten Digit Recognition ..................... 
20.8 Summary 
........................................ 
Bibliographical and Historical Notes 
 ............................. 
Exercises 
 ........................................... 
21 Reinforcement Learning 
21.1 Introduction 
 ...................................... 
21.2 Passive Reinforcement Learning ........................... 
Direct utility estimation 
 ................................ 
Adaptive dynamic programming ........................... 
Temporal difference learning 
 ............................. 
21.3 Active Reinforcement Learning 
 ............................ 
Exploration 
 ...................................... 
Learning an Action-Value Function .......................... 
2 1.4 Generalization in Reinforcement Learning ...................... 
Applications to game-playing 
 ............................. 
Application to robot control 
 .............................. 
21.5 Policy Search 
 ..................................... 
21.6 Summary 
........................................ 
Bibliographical and Historical Notes 
 ............................. 
Exercises 
 ........................................... 
VIL Communicating. perceiving. and acting 
22 Communication 
22.1 Communication as Action 
 ............................... 
Fundamentals of language 
 ............................... 
The component steps of communication ....................... 
22.2 A Formal Grammar for a Fragment of English .................... 
The Lexicon of 
lo 
................................... 
The Grammar of 
£0 
 .................................. 
22.3 Syntactic Analysis (Parsing) 
.............................. 
Efficient parsing 
 .................................... 
22.4 Augmented Grammars 
................................. 
Verb subcategorization 
................................. 
Generative capacity of augmented grammars ..................... 
22.5 Semantic Interpretation 
 ................................ 
The semantics of an English fragment 
......................... 
Time and tense 
..................................... 
Quantification 
 ..................................... 
Pragmatic Interpretation 
 ................................ 
Language generation with DCGs 
 ........................... 
22.6 Ambiguity and Disambiguation 
 ............................ 
Disambiguation 
 .................................... 
22.7 Discourse Understanding 
 ............................... 
Reference resolution 
 .................................. 
The structure of coherent discourse 
 .......................... 
22.8 Grammar Induction 
 .................................. 
........................................ 22.9 Summary

## [trang 27]

xxvi Contents 
............................. Bibliographical and Historical Notes 
........................................... Exercises 
23 Probabilistic Language Processing 
............................ 23.1 Probabilistic Language Models 
.......................... Probabilistic context-free grammars 
........................... Learning probabilities for PCFGs 
.......................... Learning rule structure for PCFGs 
................................. 23.2 Information Retrieval 
................................. Evaluating IR systems 
IR refinements 
 ..................................... 
............................... Presentation of result sets 
............................... Implementing IR systems 
................................. 23.3 Information Extraction 
.................................. 23.4 Machine Translation 
.............................. Machine translation systems 
............................. Statistical machine translation 
.................... Learning probabilities for machine translation 
23.5 Summary 
........................................ 
............................. Bibliographical and Historical Notes 
........................................... Exercises 
24 Perception 
...................................... 24.1 Introduction 
.................................... 24.2 Image Formation 
...................... Images without lenses: the pinhole camera 
...................................... Lens systems 
...................... Light: the photometry of image formation 
.................. Color: the spectrophotometry of image formation 
.......................... 24.3 Early Image Processing Operations 
..................................... Edge detection 
.................................. Image segmentation 
...................... 24.4 Extracting Three-Dimensional Information 
Motion 
 ......................................... 
.................................. Binocular stereopsis 
.................................... Texture gradients 
Shading 
 ........................................ 
Contour 
 ........................................ 
.................................. 24.5 Object Recognition 
............................. Brightness-based recognition 
............................... Feature-based recognition 
.................................... Pose Estimation 
.................... 24.6 Using Vision for Manipulation and Navigation 
........................................ 24.7 Summary 
............................. Bibliographical and Historical Notes ........................................... Exercises 
25 Robotics 
................................. 25.1 Introduction

## [trang 28]

Contents xxvii 
25.2 Robot Hardware 
 .................................... 
Sensors 
......................................... 
Effectors 
 ........................................ 
25.3 Robotic Perception 
................................... 
...................................... Localization 
Mapping 
 ........................................ 
............................... Other types of perception 
25.4 Planning to Move 
 ................................... 
Configuration space 
 .................................. 
Cell decomposition methods 
.............................. 
Skeletonization methods 
................................ 
25.5 Planning uncertain movements 
 ............................ 
.................................... Robust methods 
......................................... 25.6 Moving 
Dynamics and control 
 ................................. 
Potential field control 
 ................................. 
Reactive control 
 .................................... 
25.7 Robotic Software Architectures 
 ............................ 
Subsumption architecture 
 ............................... 
Three-layer architecture 
 ................................ 
Robotic programming languages ........................... 
25.8 Application Domains 
 ................................. 
25.9 Summary 
........................................ 
Bibliographical and Historical Notes 
 ............................. 
Exercises 
 ........................................... 
VIII Conclusions 
26 Philosophical Foundations 
26.1 Weak AI: Can Machines Act Intelligently? ...................... 
The argument from disability 
 ............................. 
The mathematical objection 
 .............................. 
The argument from informality 
 ............................ 
26.2 Strong AI: Can Machines Really Think? 
 ....................... 
The mind-body problem 
................................ 
The "brain in a vat" experiment 
 ............................ 
The brain prosthesis experiment 
............................ 
The Chinese room 
 ................................... 
26.3 The Ethics and Risks of Developing Artificial Intelligence .............. 
........................................ 26.4 Surnm ary 
Bibliographical and Historical Notes 
 ............................. 
Exercises ........................................... 
27 AI: Present and Future 
27.1 Agent Components .................................. 
27.2 Agent Architectures 
 .................................. 
27.3 Are We Going in the Right Direction? 
 ........................

## [trang 29]

xxviii Contents 
............................... 27.4 What if A1 Does Succeed? 974 
A Mathematical background 977 
........................ A . 1 Complexity Analysis and O() Notation 977 
.................................. Asymptotic analysis 977 
........................... NP and inherently hard problems 978 
........................ A.2 Vectors. Matrices. and Linear Algebra 979 
................................ A.3 Probability Distributions 981 
............................. Bibliographical and Historical Notes 983 
B Notes on Languages and Algorithms 984 
................. B.l Defining Languages with Backus-Naur Form (BNF) 984 
....................... B.2 Describing Algorithms with Pseudocode 985 
...................................... B.3 OnlineHelp 985 
Bibliography 
Index
