---
source: AIMA 2nd edition PDF, PDF pages 1-29 (front matter, preface, summary of contents, contents)
topics: [preface, book structure, eight parts, changes from first edition, exercise conventions, web site, about the cover, about the authors, table of contents, chapter-to-page map]
last_processed: 2026-12-09
---

# Bìa, Lời nói đầu & Mục lục (Front matter, Preface & Contents)

## Bản đồ tiết mục (Section map)

Book page = PDF page − 29; front matter is unnumbered (book page 0), so the PDF page is the only citable locator.

| # | Tiêu đề mục (English) | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| — | Cover / title page / series page / copyright page | Title, series (Prentice Hall Series in AI), edition, contributing writers, ISBN, copyright | 1–5 |
| — | Dedication | Two-line dedication by each author | 6 |
| — | *[no text layer]* | Blank/scan page, no OCR text | 7 |
| — | Preface — opening | AI as a big field; "A Modern Approach" = one common framework; unifying theme = intelligent agent | 8 |
| P.1 | Overview of the book | The book is divided into eight parts; Part I–VIII described | 8–9 |
| P.2 | Changes from the first edition (1995) | Every chapter rewritten; eight per-Part bullet changes | 9 |
| P.3 | Using this book | 27 chapters ≈ 1 week each ≈ two semesters; 385 exercises; icons; 10,000-item index | 9–10 |
| P.4 | Using the Web site | What is available at aima.cs.berkeley.edu (8 bullets) | 10 |
| P.5 | Acknowledgments | Chapter authorship credits, production help, long list of reviewers | 10–11 |
| — | About the Cover | Nine historical items depicted on the cover, with dates | 11 |
| — | About the Authors | Biographies of Stuart Russell and Peter Norvig | 12 |
| — | *[no text layer]* | Blank/scan page, no OCR text | 13 |
| — | Summary of Contents | Part/chapter titles with book page numbers | 14 |
| — | *[no text layer]* | Blank/scan page, no OCR text | 15 |
| — | Contents (detailed) | Every section/subsection of all 27 chapters + appendices, with page numbers | 16–29 |

## Tóm tắt (Summary)

The front matter states the book's contract with the reader. AI is presented as one field unified by a single idea — **the intelligent agent** — rather than as a collection of subfields each told in its own historical context; that synthesis is what the subtitle *A Modern Approach* means. AI is defined in the Preface as "the study of agents that receive percepts from the environment and perform actions", and each such agent implements a function from percept sequences to actions. The book has **27 chapters** organised into **eight parts**, requires only sophomore-level computer science (with freshman calculus useful for neural networks and statistical learning), and contains **385 exercises**, of which the programming-heavy ones are marked with a **keyboard icon** and the literature-investigation ones with a **book icon**. The Preface announces the changes since the 1995 first edition (most notably: practical planning scaling from dozens to tens of thousands of steps), lists what is available at the Web site `aima.cs.berkeley.edu`, and closes with acknowledgments, a nine-item "About the Cover" list and two author biographies. The "Summary of Contents" then gives the canonical chapter→book-page map that the rest of this knowledge base uses for citation.

## Nội dung chi tiết (Detailed content)

### 1. Publication data (PDF 1–6)

- Title: *Artificial Intelligence: A Modern Approach*, **SECOND EDITION**; authors **Stuart Russell, Peter Norvig**.
- Series: **Prentice Hall Series in Artificial Intelligence**, edited by Stuart Russell and Peter Norvig. Other series titles listed: Forsyth & Ponce *Computer Vision: A Modern Approach*; Graham *ANSI Common Lisp*; Jurafsky & Martin *Speech and Language Processing*; Neapolitan *Learning Bayesian Networks*; Russell & Norvig *Artificial Intelligence: A Modern Approach*.
- **Contributing writers:** John F. Canny, Douglas D. Edwards, Jitendra M. Malik, Sebastian Thrun.
- Publisher: Pearson Education, Inc., Upper Saddle River, New Jersey 07458. Copyright **© 2003, 1995 by Pearson Education, Inc.** Printed in the United States of America. **ISBN 0-13-790395-2**.
- Editorial/production staff named: Marcia J. Horton (VP & Editorial Director, ECS), Alan R. Apt (Publisher), Toni Dianne Holm (Associate Editor), Patrick Lindner (Editorial Assistant), David W. Riccardi, Vince O'Brien, Camille Trentacoste, Irwin Zucker (Production Editor), Trudy Pisciotti, Lisa McDowell, Paul Belfanti, Carole Anson, Greg Dulles (Art Editor), Heather Scott (Art Director), Geoffrey Cassar, **Cover Designers: Stuart Russell and Peter Norvig**, Cover Image Creation: Stuart Russell and Peter Norvig with Tamara Newnam and Patrice Van Acker, **Interior Designer: Stuart Russell and Peter Norvig**, Pamela Shaffer, Banie Reinhold.
- Dedication: "For Loy, Gordon, and Lucy — S.J.R." and "For Kris, Isabella, and Juliet — P.N." *(OCR reads "Kvis")*.

### 2. Preface — what the book is trying to do (PDF 8)

"Artificial Intelligence (AI) is a big field, and this is a big book." The authors claim to explore the full breadth of the field, "which encompasses logic, probability, and continuous mathematics; perception, reasoning, learning, and action; and everything from microelectronic devices to robotic planetary explorers." *(OCR: "rr~icroelectror~ic")* Depth is given to results, while only the most central ideas appear in the main part of each chapter; **pointers to further results are in the bibliographical notes at the end of each chapter**.

The meaning of the subtitle: "we have tried to synthesize what is now known into a common framework, rather than trying to explain each subfield of AI in its own historical context." The authors apologise to those whose subfields thereby become "less recognizable".

**The main unifying theme is the idea of an intelligent agent.** The Preface's definition: *"We define AI as the study of agents that receive percepts from the environment and perform actions."* Each such agent implements a function mapping percept sequences to actions, and the book covers different ways to represent these functions — **production systems, reactive agents, real-time conditional planners, neural networks, and decision-theoretic systems**. Learning is explained as "extending the reach of the designer into unknown environments", and that role constrains agent design, "favoring explicit knowledge representation and reasoning". **Robotics and vision are treated not as independently defined problems, but as occurring in the service of achieving goals.** The importance of the **task environment** in determining the appropriate agent design is stressed.

Aim: "to convey the ideas that have emerged over the past fifty years of AI research and the past two millenia of related work", avoiding excessive formality while retaining precision. Pseudocode algorithms are included and described in **Appendix B**; implementations in several programming languages are on the Web site **aima.cs.berkeley.edu**.

Audience and prerequisites: primarily an undergraduate course or course sequence; also usable at graduate level "perhaps with the addition of some of the primary sources suggested in the bibliographical notes"; also a primary reference volume for AI graduate students and professionals branching out beyond their own subfield. **The only prerequisite is familiarity with basic concepts of computer science (algorithms, data structures, complexity) at a sophomore level. Freshman calculus is useful for understanding neural networks and statistical learning in detail.** Some required mathematical background is supplied in **Appendix A**.

### 3. Overview of the book — the eight parts (PDF 8–9)

| Part | Title | Scope as stated in the Preface |
|---|---|---|
| I | Artificial Intelligence | "a view of the AI enterprise based around the idea of intelligent agents—systems that can decide what to do and then do it" |
| II | Problem Solving | "methods for deciding what to do when one needs to think ahead several steps—for example in navigating across a country or playing chess" |
| III | Knowledge and Reasoning | "ways to represent knowledge about the world—how it works, what it is currently like, and what one's actions might do—and how to reason logically with that knowledge" |
| IV | Planning | "how to use these reasoning methods to decide what to do, particularly by constructing plans" |
| V | Uncertain Knowledge and Reasoning | analogous to Parts III and IV, "but it concentrates on reasoning and decision making in the presence of uncertainty about the world, as might be faced, for example, by a system for medical diagnosis and treatment" |
| VI | Learning | "methods for generating the knowledge required by these decision-making components" |
| VII | Communicating, Perceiving, and Acting | "ways in which an intelligent agent can perceive its environment so as to know what is going on, whether by vision, touch, hearing, or understanding language, and ways in which it can turn its plans into real actions, either as robot motion or as natural language utterances" |
| VIII | Conclusions | "analyzes the past and future of AI and the philosophical and ethical implications of artificial intelligence" |

The Preface adds that "Together, Parts II–V describe that part of the intelligent agent responsible for reaching decisions."

### 4. Changes from the first edition (PDF 9)

"Much has changed in AI since the publication of the first edition in 1995, and much has changed in this book. Every chapter has been significantly rewritten to reflect the latest work in the field, to reinterpret old work in a way that is more cohesive with new findings, and to improve the pedagogical flow of ideas."

Concrete measure of progress given: "the planning algorithms in the first edition could generate plans of only **dozens of steps**, while the algorithms in this edition scale up to **tens of thousands of steps**. Similar orders-of-magnitude improvements are seen in probabilistic inference, language processing, and other subfields."

The eight most notable changes, one bullet per Part, reproduced as stated:

1. **Part I** — "we acknowledge the historical contributions of control theory, game theory, economics, and neuroscience. This helps set the tone for a more integrated coverage of these ideas in subsequent chapters."
2. **Part II** — "online search algorithms are covered and a new chapter on constraint satisfaction has been added. The latter provides a natural connection to the material on logic."
3. **Part III** — "propositional logic, which was presented as a stepping-stone to first-order logic in the first edition, is now presented as a useful representation language in its own right, with fast inference algorithms and circuit-based agent designs. The chapters on first-order logic have been reorganized to present the material more clearly and we have added the Internet shopping domain as an example."
4. **Part IV** — "we include newer planning methods such as GRAPHPLAN and satisfiability-based planning, and we increase coverage of scheduling, conditional planning, hierarchical planning, and multiagent planning."
5. **Part V** — "we have augmented the material on Bayesian networks with new algorithms, such as variable elimination and Markov Chain Monte Carlo, and we have created a new chapter on uncertain temporal reasoning, covering hidden Markov models, Kalman filters, and dynamic Bayesian networks. The coverage of Markov decision processes is deepened, and we add sections on game theory and mechanism design."
6. **Part VI** — "we tie together work in statistical, symbolic, and neural learning and add sections on boosting algorithms, the EM algorithm, instance-based learning, and kernel methods (support vector machines)."
7. **Part VII** — "coverage of language processing adds sections on discourse processing and grammar induction, as well as a chapter on probabilistic language models, with applications to information retrieval and machine translation. The coverage of robotics stresses the integration of uncertain sensor data, and the chapter on vision has updated material on object recognition."
8. **Part VIII** — "we introduce a section on the ethical implications of AI."

### 5. Using this book — chapters, exercises, icons (PDF 9–10)

- "The book has **27 chapters**, each requiring about **a week's worth of lectures**, so working through the whole book requires a **two-semester sequence**." Alternatively a course can be tailored to instructor and student interests; short introductory undergraduate courses or specialised graduate courses are both supported.
- **Sample syllabi** from "the more than **600** universities and colleges that have adopted the first edition" are shown at aima.cs.berkeley.edu, with suggestions for finding a suitable sequence.
- "The book includes **385 exercises**."
- **Icon conventions (verbatim intent):**
  - "Exercises requiring significant programming are marked with a **keyboard icon**. These exercises can best be solved by taking advantage of the code repository at aima.cs.berkeley.edu. Some of them are large enough to be considered term projects."
  - "A number of exercises require some investigation of the literature; these are marked with a **book icon**."
  - "Throughout the book, important points are marked with a **pointing icon**."
  - "Wherever a new **NEW TERM** term is first defined, it is also marked in the margin."
- "We have included an extensive index of around **10,000 items** to make it easy to find things in the book."

### 6. Using the Web site (PDF 10)

At **aima.cs.berkeley.edu** you will find (verbatim list, de-OCR'd):

1. implementations of the algorithms in the book in several programming languages,
2. a list of over **600 schools** that have used the book, many with links to online course materials,
3. an annotated list of over **800 links** to sites around the Web with useful AI content,
4. a chapter-by-chapter list of supplementary material and links,
5. instructions on how to join a discussion group for the book,
6. instructions on how to contact the authors with questions or comments,
7. instructions on how to report errors in the book, "in the likely event that some exist", and
8. copies of the figures in the book, along with slides and other material for instructors.

### 7. Acknowledgments — who wrote what (PDF 10–11)

- **Jitendra Malik wrote most of Chapter 24 (on vision).**
- **Most of Chapter 25 (on robotics) was written by Sebastian Thrun in this edition and by John Canny in the first edition.**
- **Doug Edwards researched the historical notes for the first edition.**
- Tim Huang, Mark Baskin, and Cynthia Bruyns helped with formatting of the diagrams and algorithms.
- Prentice Hall staff who "tried their best to keep us on schedule": Alan Apt, Sondra Chavez, Toni Holm, Jake Warde, Irwin Zucker, Camille Trentacoste.
- Personal thanks: Stuart thanks his parents, his wife **Loy Sheflott**, and hopes Gordon and Lucy "will soon be reading this"; **RUGS (Russell's Unusual Group of Students)** were "unusually helpful". Peter thanks his parents **Torsten and Gerda**, his wife **Kris**, children and friends.
- The authors are indebted to the librarians at **Berkeley, Stanford, MIT, and NASA**, and to the developers of **CiteSeer and Google**.
- A long alphabetical list of acknowledgees follows (about 180 names), including Eyal Amir, Krzysztof Apt, Murray Campbell, Rina Dechter, Tom Dietterich, Oren Etzioni, Barbara Grosz, Leslie Kaelbling, Daphne Koller, Rich Korf, Daphne Koller, John Lafferty, Sridhar Mahadevan, Leora Morgenstern, Bernhard Nebel, Illah Nourbakhsh, David Parkes, Martha Pollack, David Poole, Francesca Rossi, Jonathan Schaeffer, Jude Shavlik, Satinder Singh, Rich Sutton, Austin Tate, Sebastian Thrun, Hal Varian, Michael Wellman, Shlomo Zilberstein, and "the anonymous reviewers provided by Prentice Hall".

### 8. About the Cover (PDF 11)

"The cover image was designed by the authors and executed by Lisa Marie Sardegna and Maryann Simmons using **SGI Inventor™** and **Adobe Photoshop™**. The cover depicts the following items from the history of AI:" *(OCR: "Adobe ~hotosho~~~")*

| # | Item on the cover | Date given |
|---|---|---|
| 1 | Aristotle's planning algorithm from *De Motu Animalium* | c. 400 B.C. |
| 2 | Ramon Lull's concept generator from *Ars Magna* | c. 1300 A.D. |
| 3 | Charles Babbage's Difference Engine, "a prototype for the first universal computer" | 1848 |
| 4 | Gottlob Frege's notation for first-order logic | 1789 *(as printed; see warnings)* |
| 5 | Lewis Carroll's diagrams for logical reasoning | 1886 |
| 6 | Sewall Wright's probabilistic network notation | 1921 |
| 7 | Alan Turing | 1912–1954 |
| 8 | Shakey the Robot | 1969–1973 |
| 9 | A modern diagnostic expert system | 1993 |

### 9. About the Authors (PDF 12)

**Stuart Russell** — born **1962 in Portsmouth, England**. B.A. with first-class honours in physics, **Oxford University, 1982**; Ph.D. in computer science, **Stanford, 1986**. Joined the faculty of the **University of California at Berkeley**, where he is professor of computer science, **director of the Center for Intelligent Systems**, and holder of the **Smith-Zadeh Chair in Engineering**. **1990**: Presidential Young Investigator Award of the National Science Foundation. **1995**: cowinner of the **Computers and Thought Award**. **1996**: Miller Professor of the University of California. **2000**: appointed to a Chancellor's Professorship. **1998**: gave the **Forsythe Memorial Lectures** at Stanford. Fellow and former Executive Council member of the **American Association for Artificial Intelligence (AAAI)**. "over **100 papers**" on AI. Other books: *The Use of Knowledge in Analogy and Induction*; (with Eric Wefald) *Do the Right Thing: Studies in Limited Rationality*.

**Peter Norvig** — **director of Search Quality at Google, Inc.**; Fellow and Executive Council member of the AAAI. Previously **head of the Computational Sciences Division at NASA Ames Research Center**, overseeing NASA's R&D in AI and robotics; before that **chief scientist at Junglee** (helped develop "one of the first Internet information extraction services"), and **senior scientist at Sun Microsystems Laboratories** working on intelligent information retrieval. B.S. in applied mathematics, **Brown University**; Ph.D. in computer science, **University of California at Berkeley**. Has been a professor at the **University of Southern California** and a research faculty member at Berkeley. "over **50 publications**", including *Paradigms of AI Programming: Case Studies in Common Lisp*, *Verbmobil: A Translation System for Face-to-Face Dialog*, and *Intelligent Help Systems for UNIX*.

### 10. Summary of Contents — canonical chapter → book page map (PDF 14)

| Part | Chapter | Book page |
|---|---|---|
| I Artificial Intelligence | 1 Introduction | 1 |
| | 2 Intelligent Agents | 32 |
| II Problem-solving | 3 Solving Problems by Searching | 59 |
| | 4 Informed Search and Exploration | 94 |
| | 5 Constraint Satisfaction Problems | 137 |
| | 6 Adversarial Search | 161 |
| III Knowledge and reasoning | 7 Logical Agents | 194 |
| | 8 First-Order Logic | 240 |
| | 9 Inference in First-Order Logic | 272 |
| | 10 Knowledge Representation | 320 |
| IV Planning | 11 Planning | 375 |
| | 12 Planning and Acting in the Real World | 417 |
| V Uncertain knowledge and reasoning | 13 Uncertainty | 462 |
| | 14 Probabilistic Reasoning | 492 |
| | 15 Probabilistic Reasoning over Time | 537 |
| | 16 Making Simple Decisions | 584 |
| | 17 Making Complex Decisions | 613 |
| VI Learning | 18 Learning from Observations | 649 |
| | 19 Knowledge in Learning | 678 |
| | 20 Statistical Learning Methods | 712 |
| | 21 Reinforcement Learning | 763 |
| VII Communicating, perceiving, and acting | 22 Communication | 790 |
| | 23 Probabilistic Language Processing | 834 |
| | 24 Perception | 863 |
| | 25 Robotics | 901 |
| VIII Conclusions | 26 Philosophical Foundations | 947 |
| | 27 AI: Present and Future | 968 |
| Appendix A | Mathematical background | 977 |
| Appendix B | Notes on Languages and Algorithms | 984 |
| — | Bibliography | 987 |
| — | Index | 1045 |

### 11. Detailed Contents — structure per chapter (PDF 16–29)

The detailed table of contents lists every numbered section of every chapter, plus the recurring tail sections **"Bibliographical and Historical Notes"** and **"Exercises"** at the end of each chapter. Chapter 1 has sections 1.1–1.5; Chapter 2 has 2.1–2.5; later chapters run to 27.4 (Chapter 27: 27.1 Agent Components, 27.2 Agent Architectures, 27.3 Are We Going in the Right Direction?, 27.4 What if AI Does Succeed?). Appendix A: A.1 Complexity Analysis and O() Notation (sub-labels "Asymptotic analysis" and "NP and inherently hard problems" — both printed as "A.1" in the source `[KHÔNG RÕ: nhãn mục con thứ hai]`), A.2 Vectors, Matrices, and Linear Algebra, A.3 Probability Distributions. Appendix B: B.1 Defining Languages with Backus-Naur Form (BNF), B.2 Describing Algorithms with Pseudocode, B.3 Online Help.

Only Chapter 1 and Chapter 2 are extracted in full in this source group; the remaining chapter titles and their starting pages are in the map above, and their detailed subsection lists are visible in the raw contents pages (PDF 16–29) when needed.

## Số liệu & dữ kiện (Numbers, dates, names, parameters)

| Dữ kiện | Giá trị | Nguồn (trang PDF / trang sách) |
|---|---|---|
| Edition | Second Edition | 1–2 / — |
| Copyright years | 2003, 1995 | 5 / — |
| ISBN | 0-13-790395-2 | 5 / — |
| Number of chapters | 27 | 9 / viii |
| Number of parts | 8 | 8 / viii |
| Number of exercises | 385 | 10 / ix |
| Index size | around 10,000 items | 10 / ix |
| Lectures per chapter | about 1 week | 9 / viii |
| Total course length | two-semester sequence | 9 / viii |
| Schools that adopted 1st edition | more than 600 | 10 / ix |
| Schools listed on Web site | over 600 | 10 / ix |
| Annotated Web links | over 800 | 10 / ix |
| First-edition publication year | 1995 | 9 / viii |
| Planning scale, 1st ed. → 2nd ed. | dozens → tens of thousands of steps | 9 / viii |
| AI name coined | 1956 | 30 / 1 (cross-ref ch.1) |
| Web site | aima.cs.berkeley.edu | 8, 10 / vii, ix |
| Cover item 1 date | c. 400 B.C. | 11 / x |
| Cover item 2 date | c. 1300 A.D. | 11 / x |
| Cover item 3 date | 1848 | 11 / x |
| Cover item 4 date | 1789 (as printed) | 11 / x |
| Cover item 5 date | 1886 | 11 / x |
| Cover item 6 date | 1921 | 11 / x |
| Turing lifespan | 1912–1954 | 11 / x |
| Shakey the Robot | 1969–1973 | 11 / x |
| Modern diagnostic expert system on cover | 1993 | 11 / x |
| Russell born | 1962, Portsmouth, England | 12 / x |
| Russell B.A. | Oxford, 1982, first-class honours in physics | 12 / x |
| Russell Ph.D. | Stanford, 1986 | 12 / x |
| Russell awards | NSF Presidential Young Investigator 1990; Computers and Thought 1995 (cowinner); Miller Professor 1996; Chancellor's Professorship 2000; Forsythe Memorial Lectures 1998 | 12 / x |
| Russell publications | over 100 papers | 12 / x |
| Norvig position | director of Search Quality, Google, Inc. | 12 / x |
| Norvig prior posts | NASA Ames (Computational Sciences Division), Junglee (chief scientist), Sun Microsystems Laboratories (senior scientist) | 12 / x |
| Norvig degrees | B.S. applied mathematics, Brown; Ph.D. CS, Berkeley | 12 / x |
| Norvig publications | over 50 | 12 / x |
| Contributing writers | John F. Canny, Douglas D. Edwards, Jitendra M. Malik, Sebastian Thrun | 4 / — |
| Chapter 24 authorship | most written by Jitendra Malik | 10 / ix |
| Chapter 25 authorship | mostly Sebastian Thrun (2nd ed.), John Canny (1st ed.) | 10 / ix |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **OCR damage in the Preface.** Frequent substitutions: "A1" for "AI", "arid" for "and", "Nowig" for "Norvig", "Thn" for "Thrun", "Kvis" for "Kris", "rr~icroelectror~ic" for "microelectronic", "ffind" for "find", "pq exercises" for part of "A number of exercises", "aima.cs.berke1ey.edu" for "aima.cs.berkeley.edu", "~~eb" for "Web", "!writing" for "writing", "MI?" for "MIT", "Amnr" for "Amir", "Barbaxa" for "Barbara", "hierarchcal" for "hierarchical", "Dui les" for "Dulles". These are transcription errors only; the meaning is unaffected.
- **Pages without text layer:** PDF pages 7, 13 and 15 are marked `*[KHÔNG RÕ: trang không có lớp văn bản]*` in the raw extract — presumably blank or image-only pages (e.g. half-title / part pages). Their content cannot be verified.
- **Cover item 4 date looks wrong but is transcribed as printed:** the Preface lists "Gottlob Frege's notation for first-order logic (1789)", while Chapter 1 gives Frege's *Begriffsschrift* as **1879** and his lifespan as 1848–1925 (raw 01, PDF 37). The cover entry is therefore kept verbatim with this flag; do not silently "fix" it to 1879. `[KHÔNG RÕ: 1789 vs 1879 — nguyên văn trang bìa ghi 1789, nội dung chương 1 ghi 1879]`
- **Cover item 3 date** (Babbage's Difference Engine, 1848) does not match Chapter 1's statement that Babbage (1792–1871) designed the Difference Engine in the mid-19th century and that it was finally built in 1991 (raw 01, PDF 43). Both statements are kept as printed.
- **"About the Cover" credits** name Lisa Marie Sardegna and Maryann Simmons as executors, while the copyright page names "Tamara Newnam and Patrice Van Acker" for "Cover Image Creation". Both are reproduced; the source does not reconcile them.
- **"millenia" is the authors' spelling** (PDF 8). Kept verbatim in quotation.
- The publication data OCR reads "0 2003, 1995 by Pearson Education, Inc." — the "0" is the © symbol misread.
- The Preface claims the index has "around 10,000 items"; this is an approximation by the authors, not a measured value.

## Nguồn gốc (Provenance)

- `knowledge_base/raw/book/chapters/00_front_matter.md`, PDF pages 1–29 (book pages unnumbered; book page 0). Sections used: 1–6 (publication data), 7 (missing layer), 8–9 (Preface opening + Overview of the book), 9 (Changes from the first edition), 9–10 (Using this book), 10 (Using the Web site), 10–11 (Acknowledgments), 11 (About the Cover), 12 (About the Authors), 14 (Summary of Contents), 16–29 (Contents).
- Quotes are verbatim from the OCR extract with OCR artefacts corrected only where the intended word is unambiguous; every correction of a date or number is flagged in "Ngoại lệ & cảnh báo".

## Chủ đề liên quan (Related)

- [Chương 1 — Introduction](./01_introduction.md) — the four definitions of AI, the Turing Test, and the history that the cover items refer to.
- [Chương 2 — Intelligent Agents](./02_intelligent_agents.md) — the "intelligent agent" theme that the Preface names as the book's unifying idea.
- [Glossary g1](../_contrib/glossary_g1.md) — terms first defined in these three chapters.
- [Facts g1](../_contrib/facts_g1.md) — consolidated numbers and dates.
- [Coverage g1](../_contrib/coverage_g1.md) — which section is handled where.
- [Skill: specify-ai-agent-task-environment](../../skill_set/specify-ai-agent-task-environment/SKILL.md) — operationalises the PEAS/environment/agent-type framework from Chapter 2.
