---
source: AIMA 2nd edition (1112 trang PDF) — hợp nhất 6 file đóng góp
topics: [skill coverage, ánh xạ]
last_processed: 2026-12-09
---

# Skill Coverage — ánh xạ AIMA → skill

> Hợp nhất từ `_contrib/coverage_g*.md` (nhóm 1–6) cộng phần coverage sinh từ **Section map** của các topic chương 14–29.
> Mục đích: chứng minh mọi mục của sách đều có topic và/hoặc skill tương ứng.

**Số file đóng góp đã hợp nhất:** 6 (coverage_g1.md, coverage_g2.md, coverage_g3.md, coverage_g4.md, coverage_g5.md, coverage_g6.md) + phần bổ sung

---

## Coverage g1 — Bảng phủ nội dung (Front matter, Ch.1, Ch.2)

Every numbered section, every named figure, every named algorithm/pseudocode routine and every exercise block of the assigned source files, with the KB location that handles it. Paths are relative to this file. "Trang" is the PDF page (book page in parentheses; book page = PDF page − 29).

Legend for "Được xử lý ở": **FM** = [00_front_matter.md](topics/00_front_matter.md); **C1** = [01_introduction.md](topics/01_introduction.md); **C2** = [02_intelligent_agents.md](topics/02_intelligent_agents.md); **SK** = [SKILL.md specify-ai-agent-task-environment](../skill_set/specify-ai-agent-task-environment/SKILL.md); **GL** = [glossary_g1.md](_contrib/glossary_g1.md); **FA** = [facts_g1.md](_contrib/facts_g1.md).

## A. Front matter

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Cover, title, series page, copyright page | 1–5 | FM §1 "Publication data" | incl. ISBN, contributing writers, staff credits |
| Dedication | 6 | FM §1 | OCR "Kvis" = "Kris" |
| Pages without text layer | 7, 13, 15 | FM §"Bản đồ tiết mục" + warnings | `[KHÔNG RÕ]` flagged |
| Preface — opening + AI definition + unifying theme | 8 | FM §2 | the Preface's own AI definition quoted |
| Overview of the book (8 parts) | 8–9 | FM §3 table | Part I–VIII, verbatim scope |
| Changes from the first edition | 9 | FM §4 | eight per-Part bullets + planning-scale comparison |
| Using this book (27 chapters, 385 exercises, icons) | 9–10 | FM §5 | keyboard/book/pointing icons, NEW TERM, 10,000-item index |
| Using the Web site | 10 | FM §6 | 8 bullets |
| Acknowledgments | 10–11 | FM §7 | chapter authorship (24, 25) + reviewer list |
| About the Cover | 11 | FM §8 table + warnings | 9 items; 1789/1848 date conflicts flagged |
| About the Authors | 12 | FM §9 | both biographies with all dates/awards |
| Summary of Contents (chapter → page map) | 14 | FM §10 table | canonical map used for all citations |
| Contents (detailed) | 16–29 | FM §11 | per-chapter section lists; only Ch.1–2 fully extracted here |
| Cover item dates cross-check vs. Ch.1 chronology | 11 vs 35–37 | FM warnings + C1 §1.2.1/§1.2.2 | Frege 1789 vs 1879; Babbage 1848 vs mid-19th c. |

## B. Chapter 1 — Introduction

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we try to explain…") | 30 | C1 opening | scene-setting only |
| 1.1 What is AI? | 30–34 | C1 §"1.1 What is AI?" | two axes: thought/behaviour, human/ideal |
| Figure 1.1 — eight textbook definitions in four categories | 30–31 | C1 §1.1 table (2×2) | reconstructed 2×2 grid; layout scrambled by OCR |
| New term: RATIONALITY | 30 | GL row "rationality" | definition quoted |
| 1.1a Acting humanly: The Turing Test approach | 31–32 | C1 §"Acting humanly" | 6 required capabilities |
| New terms: TURING TEST, NATURAL LANGUAGE PROCESSING, KNOWLEDGE REPRESENTATION, AUTOMATED REASONING, MACHINE LEARNING | 31–32 | GL (6 rows) | verbatim |
| TOTAL TURING TEST, COMPUTER VISION, ROBOTICS | 32 | C1 §"Acting humanly"; GL (3 rows) | "through the hatch" |
| 1.1b Thinking humanly: The cognitive modeling approach | 32–33 | C1 §"Thinking humanly" | introspection + experiment; GPS (1961) |
| New term: COGNITIVE SCIENCE | 32 | GL | — |
| 1.1c Thinking rationally: The "laws of thought" approach | 33 | C1 §"Thinking rationally" | syllogisms; two obstacles |
| New terms: SYLLOGISMS, LOGIC, LOGICIST | 33 | GL (3 rows) | — |
| 1.1d Acting rationally: The rational agent approach | 33–34 | C1 §"Acting rationally"; **SK** Step 1 & rule 7 | agent/agente; two advantages |
| New terms: AGENT, RATIONAL AGENT | 33 | GL (2 rows) | Ch.1 sense vs Ch.2 sense both recorded |
| New term: LIMITED RATIONALITY | 34 | C1 §"Acting rationally"; GL | Chapters 6 and 17 |
| 1.2 The Foundations of Artificial Intelligence | 34–45 | C1 §"1.2" | 8 disciplines, each with its questions |
| 1.2 Philosophy (428 B.C.–present) | 34–36 | C1 §1.2 Philosophy | Aristotle→Mill chain |
| New terms: DUALISM, MATERIALISM, EMPIRICISM, INDUCTION, LOGICAL POSITIVISM, OBSERVATION SENTENCES, CONFIRMATION THEORY | 35–36 | GL (7 rows) | — |
| Aristotle's planning algorithm / regression planning | 36 | C1 §1.2 Philosophy | "implemented 2300 years later" (GPS) |
| 1.2 Mathematics (c. 800–present) | 36–38 | C1 §1.2 Mathematics | logic, computation, probability |
| New terms: ALGORITHM, INCOMPLETENESS THEOREM, INTRACTABILITY, NP-COMPLETENESS, PROBABILITY | 37–38 | GL (5 rows) | — |
| Church–Turing thesis / halting problem | 37 | C1 §1.2 Mathematics | no formal new-term mark |
| 1.2 Economics (1776–present) | 38–39 | C1 §1.2 Economics | utility, game theory, OR, MDPs |
| New terms: DECISION THEORY, GAME THEORY, OPERATIONS RESEARCH, SATISFICING | 38–39 | GL (4 rows) | — |
| 1.2 Neuroscience (1861–present) | 39–41 | C1 §1.2 Neuroscience | Broca, Golgi, Cajal, EEG, fMRI |
| New terms: NEUROSCIENCE, NEURONS | 39–40 | GL (2 rows) | soma/dendrite/axon/synapse anatomy in GL row "neurons" |
| Figure 1.2 — parts of a nerve cell | 40 | C1 §1.2 Neuroscience; GL "neurons" | all dimensions preserved (1 cm/1 m; 10–100,000 synapses; 0.5 mm column; 4 mm cortex; 20,000 neurons) |
| Figure 1.3 — computer vs brain raw resources | 41 | C1 §1.2 Neuroscience; FA "Brain vs CPU" | exponents partly lost to OCR — flagged |
| Moore's Law footnotes | 41 | C1 §1.2 Neuroscience | 1–1.5 years; brain 2–4 million years |
| 1.2 Psychology (1879–present) | 41–43 | C1 §1.2 Psychology | Helmholtz→Craik→cognitive science |
| New terms: BEHAVIORISM, COGNITIVE PSYCHOLOGY | 42 | GL (2 rows) | — |
| Craik's three steps of a knowledge-based agent | 42 | C1 §1.2 Psychology | design rationale for knowledge-based agents |
| 1.2 Computer engineering (1940–present) | 43–44 | C1 §1.2 Computer engineering | Heath Robinson→ENIAC→Babbage→Lovelace |
| 1.2 Control theory and Cybernetics (1948–present) | 44 | C1 §1.2 Control theory | Ktesibios→Wiener |
| New terms: CONTROL THEORY, CYBERNETICS, OBJECTIVE FUNCTION | 44 | GL (3 rows) | also SK Step 10 rationale |
| 1.2 Linguistics (1957–present) | 45 | C1 §1.2 Linguistics | Skinner/Chomsky/Panini |
| 1.3 The History of Artificial Intelligence | 45–56 | C1 §"1.3" | 9 phases |
| 1.3.1 The gestation of artificial intelligence (1943–1955) | 45–46 | C1 §Gestation | McCulloch–Pitts, Hebb, SNARC, Turing 1950 |
| 1.3.2 The birth of artificial intelligence (1956) | 46–47 | C1 §Birth | Dartmouth, Logic Theorist, naming |
| 1.3.3 Early enthusiasm, great expectations (1952–1969) | 47–50 | C1 §Early enthusiasm | GPS, Lisp, Advice Taker, microworlds, perceptrons |
| New term: PHYSICAL SYMBOL SYSTEM | 47 | C1 §Early enthusiasm; GL | verbatim hypothesis |
| New term: MICROWORLDS | 48 | C1 §Early enthusiasm; GL | SAINT/ANALOGY/STUDENT/blocks world |
| Figure 1.4 — ANALOGY geometric-analogy problem | 49 | C1 §Early enthusiasm | figure itself is an image, not text-extractable |
| Figure 1.5 — SHRDLU blocks-world scene | 49 | C1 §Early enthusiasm | command quoted verbatim |
| 1.3.4 A dose of reality (1966–1973) | 50–51 | C1 §A dose of reality | three difficulties; Lighthill; Perceptrons |
| 1.3.5 Knowledge-based systems: The key to power? (1969–1979) | 51–53 | C1 §Knowledge-based systems | DENDRAL, MYCIN, frames |
| New term: WEAK METHODS | 51 | C1 §Knowledge-based systems; GL | — |
| DENDRAL ketone rule (4-part condition) | 52 | C1 §Knowledge-based systems | reproduced as pseudocode-like list with x1, x2, M, 28 |
| New term: EXPERT SYSTEMS | 52 | C1 §Knowledge-based systems; GL | R1 as first commercial |
| New term: FRAMES | 53 | C1 §Knowledge-based systems; GL | Minsky 1975 |
| 1.3.6 AI becomes an industry (1980–present) | 53–54 | C1 §AI becomes an industry | R1/DEC/Du Pont/Fifth Generation/AI Winter |
| New term: AI WINTER | 53 | C1; GL | — |
| IKBS footnote | 53 | C1 §AI becomes an industry | renaming after cancellation |
| 1.3.7 The return of neural networks (1986–present) | 54 | C1 §Return of neural networks | Hopfield, back-propagation, PDP |
| New term: CONNECTIONIST | 54 | C1; GL | — |
| 1.3.8 AI becomes a science (1987–present) | 54–55 | C1 §AI becomes a science | McAllester, neats/scruffies, HMMs, Bayes nets |
| New term: DATA MINING | 55 | C1; GL | no formal definition in book — noted |
| New term: NORMATIVE EXPERT SYSTEMS | 55 | C1; GL | Windows diagnostic systems |
| 1.3.9 The emergence of intelligent agents (1995–present) | 56 | C1 §Emergence of intelligent agents; GL "situated movement" | SOAR, softbots, Internet |
| 1.4 The State of the Art | 56–57 | C1 §1.4 | 6 application samples (7 systems) |
| 1.5 Summary | 57–58 | C1 §1.5 (10 numbered points) | verbatim bullets |
| Bibliographical and Historical Notes | 58–59 | C1 §Bibliographical | all venues/journals/societies named |
| Exercises 1.1–1.13 | 59–60 | C1 §Exercises; FA (1.2, 1.5 rows) | 30% / five-minute prediction; IQ 200 |

## C. Chapter 2 — Intelligent Agents

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we discuss the nature of agents…") | 61 | C2 opening | — |
| 2.1 Agents and Environments | 61–63 | C2 §2.1; **SK** Step 2 | agent/sensors/actuators; percept; percept sequence |
| New terms: ENVIRONMENT, SENSOR, ACTUATOR, PERCEPT, PERCEPT SEQUENCE | 61 | GL (5 rows) | — |
| New terms: AGENT FUNCTION, AGENT PROGRAM | 62 | C2 §2.1; GL (2 rows); SK Step 2 notes | function = abstract, program = concrete |
| Figure 2.1 — agents interact through sensors/actuators | 62 | C2 §2.1 | image only |
| Figure 2.2 — two-location vacuum-cleaner world | 63 | C2 §2.1 | — |
| Figure 2.3 — partial tabulation of the agent function | 63 | C2 §2.1 table (8 rows) | reproduced as markdown table |
| 2.2 Good Behavior: The Concept of Rationality | 63–67 | C2 §2.2; **SK** Step 2 & rule 7 | — |
| 2.2a Performance measures | 64 | C2 §Performance measures; **SK** Step 2 | gameability test; clean-floor example |
| New term: PERFORMANCE MEASURE | 64 | GL | — |
| 2.2b Rationality (four inputs + formal definition) | 64–65 | C2 §Rationality; **SK** rule 7 | vacuum rationality assumptions (1000 steps, 4 actions) |
| 2.2c Omniscience, learning, and autonomy | 65–67 | C2 §Omniscience…; **SK** rules 7–8, 10–11 | Champs-Élysées anecdote; dung beetle; sphex wasp |
| New terms: OMNISCIENCE, INFORMATION GATHERING, EXPLORATION, LEARNING, AUTONOMY | 65–66 | GL (5 rows) | — |
| 2.3 The Nature of Environments | 67–73 | C2 §2.3; **SK** Steps 3–9 | "problems" to which agents are "solutions" |
| New term: TASK ENVIRONMENT | 67 | GL | — |
| 2.3a Specifying the task environment — PEAS | 67–68 | C2 §Specifying the task environment; **SK** Step 2 | taxi worked example |
| New term: PEAS | 67 | GL; **SK** Step 2 | order fixed by rule 2 |
| Figure 2.4 — PEAS for the automated taxi | 68 | C2 §PEAS table | 4 rows |
| Figure 2.5 — five agent types and their PEAS | 69–70 | C2 §PEAS Fig. 2.5 table | column-scrambled OCR; reconstructed row-wise |
| New term: SOFTWARE AGENTS / SOFTBOTS | 68 | GL | flight-simulator and news-scanner examples |
| 2.3b Properties of task environments | 69–72 | C2 §Properties table; **SK** Steps 3–9 table | 6 dimensions + 4 refinements |
| New terms: FULLY OBSERVABLE, PARTIALLY OBSERVABLE, DETERMINISTIC, STOCHASTIC, STRATEGIC, EPISODIC, SEQUENTIAL, STATIC, DYNAMIC, SEMIDYNAMIC, DISCRETE, CONTINUOUS, SINGLE AGENT, MULTIAGENT, COMPETITIVE, COOPERATIVE | 70–72 | GL (16 rows); **SK** rule 1 | each quoted |
| Figure 2.6 — ten task environments and their characteristics | 72 | C2 §Properties Fig. 2.6 table | 10 rows × 6 columns reproduced; book's own exceptions recorded |
| Environment class / environment generator | 73 | C2 end of §2.3; **SK** Step 12 | average performance over the class |
| New terms: CLASS, GENERATOR | 73 | GL (2 rows) | — |
| 2.4 The Structure of Agents | 73–83 | C2 §2.4; **SK** Step 10 | agent = architecture + program |
| New term: ARCHITECTURE | 73 | GL | — |
| 2.4a Agent programs (skeleton) | 73–74 | C2 §Agent programs | current percept vs. whole history; coroutine alternative footnote |
| Algorithm: TABLE-DRIVEN-AGENT | 74 (Fig. 2.7) | C2 §Agent programs (code block); GL "algorithmic detail"; **SK** Step 10 last row + rule 9 | table-size argument |
| Table-size formula $\sum_{t=1}^{T}\lvert P\rvert^{t}$ | 74 | C2 §Agent programs; **SK** Step 10; FA | OCR-garbled; flagged |
| Lookup-table numbers (27 MB/s; $10^{250{,}000{,}000{,}000}$; $10^{80}$) | 74 | C2; FA; **SK** Step 10 | chess exponent lost — `[KHÔNG RÕ]` |
| Newton's-method analogy | 74 | C2 §Agent programs | — |
| 2.4b Simple reflex agents | 75–77 | C2 §Simple reflex agents; **SK** Step 10 row 1 | condition-action rules |
| Algorithm: REFLEX-VACUUM-AGENT | 75 (Fig. 2.8) | C2 §Simple reflex; GL | two-state vacuum program |
| New term: REFLEX AGENT / CONDITION-ACTION RULE | 75 | GL (2 rows) | four names for the rule |
| Figure 2.9 — schematic of a simple reflex agent | 76 | C2 §Simple reflex (rectangle/oval convention) | image only |
| Algorithm: SIMPLE-REFLEX-AGENT | 76 (Fig. 2.10) | C2 §Simple reflex (code block); GL | INTERPRET-INPUT / RULE-MATCH / RULE-ACTION |
| Infinite loops under partial observability | 77 | C2 §Simple reflex; **SK** "Common errors" | braking example; dirt-only sensor |
| New term: RANDOMIZATION | 77 | C2 §Simple reflex; GL; **SK** rule 10 | average 2 steps |
| 2.4c Model-based reflex agents | 77–78 | C2 §Model-based; **SK** Step 10 row 2 + Step 11 | internal state; model of the world |
| New terms: INTERNAL STATE, MODEL-BASED AGENT | 77 | GL (2 rows) | two knowledge components |
| Figure 2.11 — schematic of a model-based reflex agent | 78 | C2 §Model-based | image only |
| Algorithm: REFLEX-AGENT-WITH-STATE (UPDATE-STATE) | 78 (Fig. 2.12) | C2 §Model-based (code block); GL | — |
| 2.4d Goal-based agents | 78–80 | C2 §Goal-based; **SK** Step 10 row 3 + rule 6 | search (Ch.3–6) and planning (Ch.11–12) |
| New term: GOAL | 78 | GL | — |
| Figure 2.13 — model-based, goal-based agent | 79 | C2 §Goal-based | image only |
| 2.4e Utility-based agents | 80 | C2 §Utility-based; **SK** Step 10 row 4 + rule 7 | two cases where goals are inadequate |
| New terms: UTILITY, UTILITY FUNCTION | 80 | GL (2 rows) | "not the electric company or water works" |
| Figure 2.14 — model-based, utility-based agent | 81 | C2 §Utility-based | expected utility over outcomes weighted by probability |
| 2.4f Learning agents | 80–83 | C2 §Learning agents; **SK** Step 10 row 5 + rules 8, 11 | — |
| New terms: LEARNING ELEMENT, PERFORMANCE ELEMENT, CRITIC, PROBLEM GENERATOR | 81–82 | GL (4 rows) | critic's standard must be fixed and external |
| Figure 2.15 — general model of learning agents | 82 | C2 §Learning agents; **SK** Step 10 | four components |
| Taxi learning example (left turn across three lanes) | 82 | C2 §Learning agents | — |
| Galileo analogy | 82 | C2 §Learning agents | — |
| Unifying theme of learning | 83 | C2 §Learning agents (bold) | "modification of each component … closer agreement with the available feedback" |
| 2.5 Summary | 83–84 | C2 §2.5 (7 numbered points) | verbatim |
| Bibliographical and Historical Notes | 84–85 | C2 §Bibliographical | controller≡agent; behaviourism→functionalism; Shakey; Pearl 1988 |
| New terms in notes: CONTROLLER, FUNCTIONALISM, AGENT-ORIENTED PROGRAMMING, PRACTICAL REASONING | 84–85 | GL (4 rows) | — |
| Exercises 2.1–2.6 (conceptual) | 85–86 | C2 §Exercises | PEAS for 4 agent types |
| Exercises 2.7–2.12 (keyboard-marked projects) | 86–87 | C2 §Exercises; FA (2.12 rows) | Murphy's law 25%/10%; small children 10% |

## D. Cross-source coverage (what this group feeds downstream)

| Hạng mục | Trạng thái | Nơi nhận |
|---|---|---|
| Every NEW TERM of FM/Ch.1/Ch.2 | covered, verbatim | [glossary_g1.md](_contrib/glossary_g1.md) — 100 rows |
| Every number/date/proper name | covered | [facts_g1.md](_contrib/facts_g1.md) — 3 tables |
| PEAS + environment taxonomy + agent-type selection | operationalised as a 13-step procedure | [SKILL.md](../skill_set/specify-ai-agent-task-environment/SKILL.md) |
| Figures whose content is an image (1.4, 1.5, 2.1, 2.2, 2.9, 2.11, 2.13, 2.14, 2.15) | caption + surrounding prose captured; pixel content not extractable | topics C1/C2 |
| Table-shaped content (1.1, 1.3, 2.3, 2.4, 2.5, 2.6) | reproduced as markdown tables | C1/C2; figures with lost exponents flagged |
| Pseudocode (2.7, 2.8, 2.10, 2.12) | reproduced in code blocks | C2 |
| Pages with no text layer (PDF 7, 13, 15) | not recoverable | FM warnings |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **Not every figure can be reconstructed.** Figures 1.4, 1.5, 2.1, 2.2, 2.9, 2.11, 2.13, 2.14, 2.15 are drawings; only their captions and the surrounding prose survive extraction. Nothing visual is invented.
- **Two figures have partially lost numbers:** Figure 1.3 (exponents flattened) and the chess lookup-table entry in §2.4a (exponent missing entirely). Both are marked `[KHÔNG RÕ]` in the topics; no values were supplied from memory.
- **Figure 2.5's columns were scrambled** by the OCR order; the row-wise reconstruction is documented in the topic's warnings.
- **Figure 2.6 is the book's own classification** and the book itself records exceptions (chess not strictly fully observable; medical diagnosis's status depends on task conception). Do not cite Figure 2.6 as a definition.
- **Appendix A and Appendix B are outside this group** (PDF 28–29 of the raw set belong to other chapters' files). Front-matter rows for A/B are titles only.
- **Chapters 3–27 appear here only as titles/pages** from the Contents; their content is outside this assignment and is marked as such in [00_front_matter.md](topics/00_front_matter.md) §11.

## Nguồn gốc (Provenance)

- Front matter: `knowledge_base/raw/book/chapters/00_front_matter.md`, PDF 1–29.
- Chapter 1: `knowledge_base/raw/book/chapters/01_introduction.md`, PDF 30–60 (book p.1–31).
- Chapter 2: `knowledge_base/raw/book/chapters/02_intelligent_agents.md`, PDF 61–87 (book p.32–58).
- Section start pages verified against the printed Contents (front matter PDF 16–17) and against running heads inside each chapter extract.

## Chủ đề liên quan (Related)

- [00_front_matter.md](topics/00_front_matter.md)
- [01_introduction.md](topics/01_introduction.md)
- [02_intelligent_agents.md](topics/02_intelligent_agents.md)
- [Skill: specify-ai-agent-task-environment](../skill_set/specify-ai-agent-task-environment/SKILL.md)
- [glossary_g1.md](_contrib/glossary_g1.md)
- [facts_g1.md](_contrib/facts_g1.md)

---

## Bảng phủ — Coverage g2 (Chương 3–5)

Every section, figure, table, algorithm and exercise block of Chapters 3–5, and where it is handled. Pages are **PDF pages** (book page = PDF page − 29). Paths are relative to `knowledge_base/` or `skill_set/` as noted.

Abbreviations: **T3** = [topics/03_solving_problems_by_searching.md](topics/03_solving_problems_by_searching.md); **T4** = [topics/04_informed_search.md](topics/04_informed_search.md); **T5** = [topics/05_constraint_satisfaction.md](topics/05_constraint_satisfaction.md); **S1** = [skill_set/choose-search-strategy/SKILL.md](../skill_set/choose-search-strategy/SKILL.md); **S2** = [skill_set/implement-csp-solver/SKILL.md](../skill_set/implement-csp-solver/SKILL.md).

## Chương 3 — Solving Problems by Searching

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 3 mở chương: formulate, search, execute | 88 | T3 §3.1 | — |
| 3.1 Problem-Solving Agents; goal vs problem formulation | 88–89 | T3 §3.1 | Kèm ví dụ Arad/Bucharest |
| Figure 3.1 `SIMPLE-PROBLEM-SOLVING-AGENT` | 90 | T3 §3.1 (pseudocode block) | Mã giả rút gọn, đúng sách |
| Giả định môi trường: static, observable, discrete, deterministic | 90 | T3 §3.1; T3 "Ngoại lệ & cảnh báo" | Gồm khái niệm open-loop |
| 3.1.1 Well-defined problems: 4 thành phần | 91 | T3 §3.1.1 | `c(x, a, y)`, `g(n)` |
| Successor function ví dụ `In(Arad)` | 91 | T3 §3.1.1 | Tập 3 cặp (action, successor) |
| 3.1.2 Formulating problems; abstraction valid/useful | 91–93 | T3 §3.1.2 | — |
| 3.2 Example Problems; toy vs real-world | 93 | T3 §3.2 | — |
| Vacuum world (8 trạng thái, `n · 2^n`) | 93–94 | T3 §3.2.1; facts_g2 | Figure 3.3 mô tả |
| 8-puzzle (định nghĩa, `9!/2`, 15/24-puzzle) | 94–95 | T3 §3.2.1; facts_g2 | Figure 3.4 |
| 8-queens: incremental vs complete-state, 2,057, `10^400` | 95–96 | T3 §3.2.1; facts_g2 | Figure 3.5 |
| Real-world: route-finding (airline), touring, TSP | 96–97 | T3 §3.2.2 | — |
| Real-world: VLSI layout, robot navigation, assembly, protein design, Internet | 97 | T3 §3.2.2 | Figure 3.22 (obstacles) chỉ mô tả |
| 3.3 Searching for Solutions: search tree, node 5 thành phần | 98–99 | T3 §3.3 | Figure 3.6, 3.8 mô tả |
| Fringe, leaf node, queue operations | 99–100 | T3 §3.3 | — |
| Figure 3.7 TREE-SEARCH phiên bản không hình thức | 99 | T3 §3.3 | Được nhắc cùng Figure 3.9 |
| Figure 3.9 `TREE-SEARCH` + `EXPAND` | 101 | T3 §3.3 (pseudocode block) | — |
| 3.3.1 Bốn tiêu chí; `b`, `d`, `m`; search cost vs total cost | 100–102 | T3 §3.3.1 | — |
| 3.4 Uninformed search; informed/heuristic search định nghĩa | 102 | T3 §3.4 | — |
| 3.4.1 `BREADTH-FIRST-SEARCH` | 102–103 | T3 §3.4.1 | Hiện thực `TREE-SEARCH(problem, FIFO-QUEUE())` |
| Figure 3.11 bảng thời gian/bộ nhớ BFS | 103 | T3 §3.4.1 (bảng) + facts_g2 | 7 dòng d = 2..14 |
| 3.4.2 `UNIFORM-COST-SEARCH` | 104 | T3 §3.4.2 | Sách mô tả bằng lời, không có figure mã giả |
| 3.4.3 `DEPTH-FIRST-SEARCH`; backtracking variant; `O(m)` | 104–106 | T3 §3.4.3 | Figure 3.12 mô tả |
| 3.4.4 `DEPTH-LIMITED-SEARCH`; diameter = 9 | 106–107 | T3 §3.4.4 | Figure 3.13 `RECURSIVE-DLS` |
| 3.4.5 `ITERATIVE-DEEPENING-SEARCH`; `N(IDS)`, `N(BFS)` | 107–108 | T3 §3.4.5 | Figure 3.14, 3.15; con số `b=10, d=5` mất trong trích xuất |
| `ITERATIVE-LENGTHENING SEARCH` | 108 | T3 §3.4.5; T3 "Ngoại lệ" | Exercise 3.11 |
| 3.4.6 `BIDIRECTIONAL SEARCH`; `Pred(x)`; 22,200 | 108–110 | T3 §3.4.6 | Figure 3.16 mô tả |
| 3.4.7 Figure 3.17 bảng so sánh 6 chiến lược | 110 | T3 §3.4.7 (bảng đầy đủ) | Tái tạo cả 4 caveat a–d |
| 3.5 Avoiding repeated states; grid `4^d` vs `2d^2` | 110–111 | T3 §3.5 | Figure 3.18 mô tả |
| Figure 3.19 `GRAPH-SEARCH`; closed list / open list | 112 | T3 §3.5 (pseudocode block) | Kèm cảnh báo optimality |
| 3.6 Searching with Partial Information: 3 loại bài toán | 112–113 | T3 §3.6 | Figure 3.20 mô tả |
| 3.6.1 Sensorless problems; coercion; 12 và 256 belief state | 113–115 | T3 §3.6.1; facts_g2 | Figure 3.21 mô tả; Murphy's Law |
| 3.6.2 Contingency problems; `if[R,Dirty]`; interleaving | 115–116 | T3 §3.6.2 | Figure 3.19 (dead ends) thuộc Ch.4 |
| 3.7 Summary | 116 | T3 §3.7 | 12 điểm |
| Bibliographical and Historical Notes | 117–118 | T3 §Nguồn gốc | 8-puzzle/Loyd, 15-puzzle, 8-queens/Gauss, TSP/Karp, BFS/Moore, Dijkstra, IDS/Korf, bidirectional/Pohl |
| Exercises 3.1–3.19 | 118–122 | T3 §Ngoại lệ (nhắc 3.5, 3.13, 3.17) | Không giải bài tập, chỉ ghi nhận nội dung |

## Chương 4 — Informed Search and Exploration

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 4 mở chương; informed vs uninformed | 123 | T4 §Tóm tắt; S1 | — |
| 4.1 `BEST-FIRST-SEARCH`; evaluation function; priority queue | 123–124 | T4 §4.1 | Kèm cảnh báo về tên gọi |
| `HEURISTIC FUNCTION h(n)`; `h(n) = 0` tại goal | 124 | T4 §4.1; glossary_g2 | — |
| 4.1.1 `GREEDY-BEST-FIRST-SEARCH`; Figure 4.1 `h_SLD` | 124 | T4 §4.1.1 (bảng 20 giá trị) | — |
| Figure 4.2 greedy trên Romania | 125 | T4 §4.1.1 | Chênh 32 km |
| Greedy false start Iasi→Fagaras, dao động Neamt/Iasi | 125–126 | T4 §4.1.1; T4 "Ngoại lệ" | — |
| 4.1.2 `A*-SEARCH`; `f = g + h` | 126 | T4 §4.1.2 | Sách không có figure mã giả riêng — ghi rõ |
| Figure 4.3 sáu giai đoạn A\* (`f`, `g`, `h`) | 127–128 | T4 §4.1.2 (bảng) | Toàn bộ giá trị được liệt kê |
| `ADMISSIBLE HEURISTIC` + chứng minh optimality | 126–128 | T4 §4.1.2 | Chứng minh `f(n) ≤ C* < f(G2)` |
| `CONSISTENCY` / `MONOTONICITY`, triangle inequality | 129 | T4 §4.1.2 | `h(n) ≤ c(n,a,n') + h(n')` |
| Chứng minh `f` không giảm; optimality của GRAPH-SEARCH | 129 | T4 §4.1.2 | — |
| `CONTOURS`; Figure 4.4 (380/400/420) | 129–130 | T4 §4.1.2 | — |
| `PRUNING`; optimally efficient | 129–130 | T4 §4.1.2 | — |
| Giới hạn hàm mũ; `\|h − h*\| ≤ O(log h*)` | 130 | T4 §4.1.2; facts_g2 | — |
| 4.1.3 `IDA*` | 130 | T4 §4.1.3; S1 | — |
| Figure 4.5 `RECURSIVE-BEST-FIRST-SEARCH` | 131 | T4 §4.1.3 (pseudocode block) | — |
| Figure 4.6 RBFS trên Romania (417/450/447) | 132 | T4 §4.1.3 | — |
| `MA*`, `SMA*`, `THRASHING` | 132–133 | T4 §4.1.3; S1 | Sách không in mã giả đầy đủ — ghi rõ |
| 4.1.4 `METALEVEL STATE SPACE`; learning to search better | 133–134 | T4 §4.1.4 | — |
| 4.2 Heuristic Functions; 8-puzzle (22 bước, `3^22`, 170,000) | 134 | T4 §4.2.1 | Figure 4.7 |
| `h1` misplaced tiles = 8; `h2` Manhattan = 18; chi phí thật 26 | 135 | T4 §4.2.1; facts_g2 | — |
| 4.2.1 `EFFECTIVE BRANCHING FACTOR b*`; ví dụ 1.92 | 135 | T4 §4.2.2 | `N + 1 = 1 + b* + … + (b*)^d` |
| Figure 4.8 so sánh IDS / A\*(h1) / A\*(h2) | 136 | T4 §4.2.2 (bảng phục hồi) + facts_g2 | Cột/hàng bị OCR xô lệch — đã ghi chú |
| `DOMINATION` `h2` dominates `h1` | 136 | T4 §4.2.2 | — |
| 4.2.2 `RELAXED PROBLEM`; ba bài toán nới lỏng (a)(b)(c) | 136–137 | T4 §4.2.3 | (b) → Exercise 4.9 Gaschnig |
| `ABSOLVER` (Prieditis 1993) | 138 | T4 §4.2.3 | — |
| Tổ hợp heuristic `h = max{h1, …, hm}` | 138 | T4 §4.2.3; S1 | — |
| `SUBPROBLEM`; Figure 4.9 (1-2-3-4) | 138–139 | T4 §4.2.3 | — |
| `PATTERN DATABASES`; combined (1000×), disjoint (10,000×), 24-puzzle (million) | 138–139 | T4 §4.2.3; facts_g2 | Rubik's cube không chia disjoint được |
| 4.2.3 Learning heuristics from experience; `FEATURES`; `c1x1 + c2x2` | 138–139 | T4 §4.2.4 | — |
| 4.3 Local search; path irrelevant; advantages | 139 | T4 §4.3 | — |
| `STATE SPACE LANDSCAPE`; global min/max (Figure 4.10) | 140 | T4 §4.3 | — |
| 4.3.1 Figure 4.11 `HILL-CLIMBING` (steepest ascent) | 141 | T4 §4.3.1 (pseudocode block) | — |
| 8-queens hill climbing: 56 successor, h=17/12, 5 bước | 141–142 | T4 §4.3.1; facts_g2 | Figure 4.12 |
| `GREEDY LOCAL SEARCH`; local maxima, ridges (Fig 4.13), plateaux, shoulder | 142–143 | T4 §4.3.1 | — |
| Thống kê 86%/14%, 4/3 bước, `8^8 ≈ 17 triệu` | 142 | T4 §4.3.1 | — |
| `SIDEWAYS MOVE`; 100 moves ⇒ 94%; 21/64 bước | 142 | T4 §4.3.1 | — |
| `STOCHASTIC HILL CLIMBING`; `FIRST-CHOICE HILL CLIMBING` | 142 | T4 §4.3.1 | — |
| `RANDOM-RESTART HILL CLIMBING`; `1/p`; 22/25 bước; ba triệu hậu | 142–143 | T4 §4.3.1 | — |
| 4.3.2 `SIMULATED-ANNEALING`; Figure 4.14 | 144–145 | T4 §4.3.2 (pseudocode block) | `e^{ΔE/T}` |
| 4.3.3 `LOCAL BEAM SEARCH`; `STOCHASTIC BEAM SEARCH` | 144–146 | T4 §4.3.3 | — |
| 4.3.4 `GENETIC ALGORITHM`; `POPULATION`, `FITNESS FUNCTION` | 145–147 | T4 §4.3.4 | Figure 4.15, 4.16 mô tả |
| Figure 4.17 `GENETIC-ALGORITHM` + `REPRODUCE` | 148 | T4 §4.3.4 (pseudocode block) | Một con mỗi lần lai |
| `CROSSOVER`, `MUTATION`, `SCHEMA`; 24 bit; 2/3 | 147–148 | T4 §4.3.4; facts_g2 | — |
| 4.4 Local search in continuous spaces; 6 chiều; 12 successor | 148–150 | T4 §4.4 | — |
| `GRADIENT`; `x ← x + α∇f(x)`; `EMPIRICAL GRADIENT`; `LINE SEARCH` | 150–151 | T4 §4.4 | Công thức gradient ba sân bay mất trong trích xuất |
| `NEWTON-RAPHSON`; `HESSIAN` `n^2` | 151 | T4 §4.4 | Công thức Newton hiển thị bị mất — đã ghi chú |
| `CONSTRAINED OPTIMIZATION`; `LINEAR PROGRAMMING` (đa thức) | 151 | T4 §4.4 | — |
| 4.5 `OFFLINE` vs `ONLINE SEARCH` | 151–152 | T4 §4.5 | — |
| 4.5.1 Online search problem; `ACTIONS`, `c(s,a,s')`, `GOAL-TEST`, `h(s)` | 152 | T4 §4.5.1 | Figure 4.18 maze |
| `COMPETITIVE RATIO`; `ADVERSARY ARGUMENT` (Fig 4.19) | 152–154 | T4 §4.5.1 | — |
| `SAFELY EXPLORABLE`; no bounded ratio | 154 | T4 §4.5.1 | — |
| 4.5.2 Figure 4.20 `ONLINE-DFS-AGENT` | 155 | T4 §4.5.2 (pseudocode block) | Chỉ dùng cho hành động reversible |
| Mỗi cạnh đi 2 lần; online iterative deepening | 155 | T4 §4.5.2 | — |
| 4.5.3 `RANDOM WALK`; lưới 3-D 0.3405 (Fig 4.21) | 156 | T4 §4.5.3 | — |
| Figure 4.22 LRTA\* năm vòng trên không gian 1-D | 158 | T4 §4.5.3 | — |
| Figure 4.23 `LRTA*-AGENT` + `LRTA*-COST`; `O(n^2)` | 157 | T4 §4.5.3 (pseudocode block) | Optimism under uncertainty |
| 4.5.4 Learning in online search; hội tụ giá trị | 156–158 | T4 §4.5.4 | — |
| 4.6 Summary | 158–159 | T4 §4.6 | 9 điểm |
| Bibliographical and Historical Notes | 159–163 | T4 §Nguồn gốc | A*/Hart-Nilsson-Raphael, consistency/Pohl, IDA*/Korf, RBFS, SMA*, pattern DB, SA/Kirkpatrick, GA/Holland, tabu, STAGE, LRTA*/Korf, parallel search |
| Exercises 4.1–4.18 | 163–165 | T4 §Ngoại lệ (nhắc 4.4, 4.7, 4.9) | Không giải bài tập |

## Chương 5 — Constraint Satisfaction Problems

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| 5 mở chương: black box vs structured representation | 166 | T5 §5.1 | — |
| 5.1 Định nghĩa CSP: variables/domains/constraints/assignment/solution | 166 | T5 §5.1; glossary_g2 | — |
| Ví dụ tô màu Australia; constraint graph (Fig 5.1) | 167 | T5 §5.1 | 7 biến, 6 cặp `WA/NT` |
| Lợi ích của CSP (3 điểm) | 167 | T5 §5.1 | — |
| CSP như bài toán tìm kiếm incremental (4 thành phần) | 168 | T5 §5.1.1 | — |
| `FINITE DOMAINS`; `O(d^n)`; `BOOLEAN CSPS`; 3SAT | 168 | T5 §5.1.1 | — |
| `INFINITE DOMAINS`; `CONSTRAINT LANGUAGE`; `StartJob1 + 5 ≤ StartJob3` | 168 | T5 §5.1.1 | Không có thuật toán cho nonlinear integer |
| `CONTINUOUS DOMAINS`; Hubble; `LINEAR PROGRAMMING` | 168–169 | T5 §5.1.1 | — |
| `UNARY CONSTRAINT`; `BINARY CONSTRAINT`; binary CSP | 169 | T5 §5.1.2 | — |
| `CRYPTARITHMETIC` `TWO + TWO = FOUR`; `AllDiff`; `AUXILIARY VARIABLES`; `CONSTRAINT HYPERGRAPH` | 169–170 | T5 §5.1.2 | Figure 5.2 mô tả |
| `PREFERENCE CONSTRAINT` (timetabling, cost 2 vs 1) | 169–170 | T5 §5.1.2; S2 "Lỗi thường gặp" | — |
| 5.2 `COMMUTATIVITY`; `n! · d^n` vs `d^n` | 170 | T5 §5.2 | — |
| Figure 5.3 `BACKTRACKING-SEARCH` + `RECURSIVE-BACKTRACKING` | 171 | T5 §5.2 (pseudocode block) | — |
| Figure 5.4 một phần cây tìm kiếm Australia | 172 | T5 §5.2 | — |
| 5.2.1 `MRV` / most constrained / fail-first; 3–3,000× | 172–173 | T5 §5.2.1; facts_g2 | — |
| `DEGREE HEURISTIC`; `SA` bậc 5; `T` bậc 0 | 173 | T5 §5.2.1 | — |
| `LEAST-CONSTRAINING-VALUE` | 173 | T5 §5.2.1 | — |
| Figure 5.6 tiến trình forward checking | 174 | T5 §5.2.2.1 | Domain rỗng của `SA` sau `V = blue` |
| `CONSTRAINT PROPAGATION`; `ARC CONSISTENCY` (directed arc) | 174 | T5 §5.2.2.2 | Ví dụ SA→NSW, NSW→SA, SA→NT |
| Figure 5.7 `AC-3` + `REMOVE-INCONSISTENT-VALUES` | 175 | T5 §5.2.2.2 (pseudocode block) | `O(n^2d^3)` |
| `MAC`; AC-4 `O(n^2d^2)` | 175 | T5 §5.2.2.2; S2 | — |
| `K-CONSISTENCY`; node/path consistency; `STRONGLY K-CONSISTENT`; `O(nd)` | 176 | T5 §5.2.2.2 | `n`-consistency exponential |
| 5.2.3 `AllDiff` consistency procedure; ví dụ `{WA=red, NSW=red}` | 176–177 | T5 §5.2.3 | — |
| `RESOURCE CONSTRAINT`/`atmost`; `{3,4,5,6}` và `{2,3,4,5,6}` | 177 | T5 §5.2.3; facts_g2 | — |
| `BOUNDS PROPAGATION`; Flight271/Flight272; `BOUNDS-CONSISTENT` | 177 | T5 §5.2.3; S2 | `[135,165]`, `[255,385]` |
| 5.2.4 `CHRONOLOGICAL BACKTRACKING`; `CONFLICT SET`; `BACKJUMPING` | 177–178 | T5 §5.2.4 | Ví dụ Tasmania |
| Backjumping bị forward checking bao trùm | 178 | T5 §5.2.4; S2 | "redundant" |
| `CONFLICT-DIRECTED BACKJUMPING`; công thức `conf` | 178–179 | T5 §5.2.4 | `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` |
| `CONSTRAINT LEARNING` | 179 | T5 §5.2.4 | — |
| 5.3 Local search cho CSP; `MIN-CONFLICTS` (Fig 5.8) | 179–180 | T5 §5.3 (pseudocode block); S2 | `max-steps` |
| Figure 5.9 hai bước min-conflicts trên 8-queens | 180 | T5 §5.3 | — |
| Million-queens 50 bước; Hubble ba tuần → 10 phút | 180 | T5 §5.3; facts_g2 | — |
| Local search khi bài toán thay đổi (sửa lịch) | 180 | T5 §5.3; S2 | Online setting |
| 5.4 Structure; `CONNECTED COMPONENTS`; `O(d^c · n/c)` | 180–181 | T5 §5.4 | `n = 80`, `c = 20` |
| Tree-structured CSP: 3 bước, `O(nd^2)`, directionally arc-consistent | 181–182 | T5 §5.4; S2 | Figure 5.10 |
| `CYCLE CUTSET`; `CUTSET CONDITIONING`; `O(d^c·(n−c)d^2)`; `n−2` | 182–183 | T5 §5.4; S2 | Figure 5.11; NP-hard |
| `TREE DECOMPOSITION`; 3 điều kiện; mega-variable; 6 lời giải | 183–184 | T5 §5.4; S2 | Figure 5.12; `SA` trong 4 bài toán con |
| `TREE WIDTH`; `O(n d^{w+1})`; NP-hard | 184 | T5 §5.4; S2 | — |
| 5.5 Summary | 184 | T5 §5.5 | 7 điểm |
| Bibliographical and Historical Notes | 185–187 | T5 §Nguồn gốc | Diophantine, four-colour 1852/1977, Montanari, AC-3/Mackworth, AC-4, MAC/Sabin-Freuder, backjumping/Gaschnig, CBJ/Prosser, dependency-directed, backmarking, dynamic backtracking, min-conflicts/Gu-Minton, tree width/Robertson-Seymour, hypertree width |
| Exercises 5.1–5.13 | 187–189 | T5 §Ngoại lệ (nhắc 5.10, 5.11) | Zebra puzzle 5.13 |
| Figure 5.5 bảng so sánh 5 thuật toán CSP | 172 | T5 §Số liệu (token table) + facts_g2 | Cột bị OCR xô lệch — ghi rõ `[KHÔNG RÕ]` |

## Kỹ thuật có tên — đối chiếu nhanh (Named-technique checklist)

| Kỹ thuật | Có mã giả trong sách? | Nơi trình bày |
|---|---|---|
| `SIMPLE-PROBLEM-SOLVING-AGENT` | Có (Fig 3.1) | T3 §3.1 |
| `TREE-SEARCH` / `EXPAND` | Có (Fig 3.9) | T3 §3.3 |
| `BREADTH-FIRST-SEARCH` | Không (là `TREE-SEARCH` + FIFO) | T3 §3.4.1 |
| `UNIFORM-COST-SEARCH` | Không (là `TREE-SEARCH` + queue theo `g`) | T3 §3.4.2 |
| `DEPTH-FIRST-SEARCH` | Không (là `TREE-SEARCH` + LIFO) | T3 §3.4.3 |
| `DEPTH-LIMITED-SEARCH` / `RECURSIVE-DLS` | Có (Fig 3.13) | T3 §3.4.4 |
| `ITERATIVE-DEEPENING-SEARCH` | Có (Fig 3.14) | T3 §3.4.5 |
| `ITERATIVE-LENGTHENING SEARCH` | Không (mô tả + Exercise 3.11) | T3 §3.4.5 |
| `BIDIRECTIONAL SEARCH` | Không (mô tả) | T3 §3.4.6 |
| `GRAPH-SEARCH` | Có (Fig 3.19) | T3 §3.5 |
| `BEST-FIRST-SEARCH` | Không (định nghĩa chung) | T4 §4.1 |
| `GREEDY-BEST-FIRST-SEARCH` | Không (là best-first với `f = h`) | T4 §4.1.1 |
| `A*-SEARCH` | Không (là best-first với `f = g + h`) | T4 §4.1.2 |
| `IDA*` | Không (mô tả) | T4 §4.1.3 |
| `RECURSIVE-BEST-FIRST-SEARCH` | Có (Fig 4.5) | T4 §4.1.3 |
| `MA*` / `SMA*` | Không ("too complicated to reproduce here") | T4 §4.1.3 |
| `HILL-CLIMBING` | Có (Fig 4.11) | T4 §4.3.1 |
| `SIMULATED-ANNEALING` | Có (Fig 4.14) | T4 §4.3.2 |
| `LOCAL-BEAM-SEARCH` | Không (mô tả) | T4 §4.3.3 |
| `GENETIC-ALGORITHM` / `REPRODUCE` | Có (Fig 4.17) | T4 §4.3.4 |
| `ONLINE-DFS-AGENT` | Có (Fig 4.20) | T4 §4.5.2 |
| `LRTA*-AGENT` / `LRTA*-COST` | Có (Fig 4.23) | T4 §4.5.3 |
| `BACKTRACKING-SEARCH` / `RECURSIVE-BACKTRACKING` | Có (Fig 5.3) | T5 §5.2 |
| `AC-3` / `REMOVE-INCONSISTENT-VALUES` | Có (Fig 5.7) | T5 §5.2.2.2 |
| `MAC` | Không (mô tả) | T5 §5.2.2.2 |
| `MIN-CONFLICTS` | Có (Fig 5.8) | T5 §5.3 |
| Tree-structured CSP algorithm | Có (3 bước, dạng văn xuôi) | T5 §5.4 |
| `CUTSET CONDITIONING` | Không (2 bước, dạng văn xuôi) | T5 §5.4 |
| `TREE DECOMPOSITION` | Không (3 điều kiện + thủ tục) | T5 §5.4 |
| `WALKSAT` | Không (chỉ được nhắc) | T5 §5.3 |

## Skills phủ gì (Skill coverage)

| Kỹ năng | Phủ nội dung nào | Không phủ |
|---|---|---|
| [choose-search-strategy](../skill_set/choose-search-strategy/SKILL.md) | Chọn giữa TREE/GRAPH-SEARCH, BFS, UCS, DFS, DLS, IDS, bidirectional, greedy, A\*, IDA\*, RBFS, SMA\*, hill climbing, SA, beam, GA, ONLINE-DFS-AGENT, LRTA\*; heuristic selection (admissible/consistent/domination/relaxed/pattern DB); bảng quyết định + 12 lỗi thường gặp | Không thiết kế heuristic mới từ đầu; không giải bài tập; không đi sâu CSP |
| [implement-csp-solver](../skill_set/implement-csp-solver/SKILL.md) | Mô hình hoá CSP (biến/miền/ràng buộc, auxiliary variables, preference→cost), MRV/degree/LCV, forward checking, AC-3/MAC, AllDiff/bounds, conflict-directed backjumping, min-conflicts, tree/cutset/tree-decomposition, instrumentation bằng consistency checks | Không xử lý CSP xác suất; không tối ưu đa mục tiêu; không giải SAT cụ thể |

## Ghi chú (Notes)

- Mọi mục của ba chương đều có ít nhất một đích đến trong `topics/` hoặc `skill_set/`; các mục không có mã giả trong sách được ghi rõ là "sách mô tả bằng lời" thay vì tự tạo mã giả.
- Bài tập (Exercises 3.1–3.19, 4.1–4.18, 5.1–5.13) **không được giải**; chỉ những bài được thân chương dẫn chiếu (3.11, 3.12, 3.17, 4.4, 4.7, 4.9, 5.10, 5.11) được ghi nhận nội dung.
- Các figure chỉ được mô tả (không tái tạo được dạng ảnh) đã được liệt kê trong mục "Nguồn gốc" của từng topic kèm số hình.
- Hai bảng bị OCR xô lệch (Figure 4.8, Figure 5.5) được ghi rõ mức độ không chắc chắn thay vì gán cột/hàng bằng phỏng đoán.

---

## Bảng phủ — Nhóm 3 (Coverage map, group 3)

Page numbers are **PDF pages** (book page = PDF page − 29). Paths are relative to this file (`knowledge_base/_contrib/`).

Legend for **Được xử lý ở**: `T6` = [topics/06_adversarial_search.md](topics/06_adversarial_search.md); `T7` = [topics/07_logical_agents.md](topics/07_logical_agents.md); `S1` = [skill_set/implement-adversarial-search](../skill_set/implement-adversarial-search/SKILL.md); `S2` = [skill_set/build-propositional-logic-agent](../skill_set/build-propositional-logic-agent/SKILL.md); `G` = [glossary_g3.md](_contrib/glossary_g3.md); `F` = [facts_g3.md](_contrib/facts_g3.md).

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.6 opening: games vs game theory, restrictions to deterministic two-player zero-sum perfect-information | 190 | T6 §6.1; G "Games" | Full treatment incl. the footnote about economies. |
| History: 1950 chess by Zuse, Shannon, Wiener, Turing; machines beat humans at checkers/Othello; Go exception | 191 | T6 §6.1 | Names and claims reproduced. |
| Why games matter: branching factor 35, 35¹⁰⁰ ≈ 10¹⁵⁴, graph 10⁴⁰, inefficiency penalty | 191 | T6 §6.1; F | All four numbers in F. |
| Formal game definition: initial state, successor function, terminal test, utility function | 191–192 | T6 §6.2; G; S1 (step 1) | — |
| Figure 6.1 partial tic-tac-toe tree | 193 | T6 §6.2 | Described (nine MAX moves, terminal utilities −1/0/+1); figure not redrawn. |
| Optimal strategies / contingent strategy | 192 | T6 §6.2; G "Strategy" | — |
| Ply; Figure 6.2 two-ply tree with utilities 2–14 | 192–194 | T6 §6.2; S1 Example 1; S1 assets (test) | Values B=3,12,8; C=2,4,6; D=14,5,2 all captured and unit-tested. |
| MINIMAX-VALUE recursive equations | 192 | T6 §6.2 (displayed formula) | — |
| **MINIMAX-DECISION / MAX-VALUE / MIN-VALUE** (Figure 6.3) | 195 | T6 §6.2 (code block); S1 (step 2); assets/aima_games.py | Pseudo-code reproduced; implementation tested (15 tests). |
| Minimax complexity O(bᵐ) / O(bm) / O(m) | 194 | T6 §6.2; S1 rules; F | — |
| Multiplayer games: utility vectors, node X example (1,2,6) vs (4,2,3), alliances | 194–196 | T6 §6.2; G "Alliances" | — |
| **Alpha-beta pruning**: Figure 6.5 stages (a)–(f) | 196–197 | T6 §6.3 | Narrative of all six stages reproduced. |
| Figure 6.6 general case of pruning ("if m is better than n") | 198 | T6 §6.3 | — |
| α and β definitions | 198 | T6 §6.3; G "α", "β"; S1 rules | — |
| **ALPHA-BETA-SEARCH / MAX-VALUE(α,β) / MIN-VALUE(α,β)** (Figure 6.7) | 199 | T6 §6.3 (code block); S1 (step 4); assets | Prune conditions `v ≥ β` / `v ≤ α` stated explicitly; "tightest bound" pitfall documented. |
| Move ordering: O(b^(m/2)), √b, 6 vs 35, twice as deep, random order O(b^(3m/4)) | 198–199 | T6 §6.3; S1 (step 7); F | — |
| Transpositions and transposition table (closed list analogue, doubling depth) | 199–200 | T6 §6.3; G; S1 (step 8) | — |
| Section 6.4 opening: Shannon 1950, EVAL, cutoff test | 200 | T6 §6.4 | — |
| Evaluation functions: design requirements, features, expected value 0.52 | 200–201 | T6 §6.4; S1 (step 9) | — |
| Weighted linear EVAL formula; material values 1/3/5/9; nonlinear combinations | 201–202 | T6 §6.4; F | — |
| Figure 6.8 two chess positions (knight+2 pawns; queen falls) | 202 | T6 §6.4 | Used as the quiescence-search counterexample. |
| Cutting off search: `if CUTOFF-TEST(state, depth) then return EVAL(state)`, fixed depth, iterative deepening | 202 | T6 §6.4; S1 (step 9) | Line quoted verbatim. |
| Quiescence and quiescence search | 203 | T6 §6.4; G | — |
| Horizon effect; Figure 6.9 (14 ply of checks); singular extensions | 203–204 | T6 §6.4; G; S1 (step 11) | — |
| Forward pruning (dangerous; symmetric moves; deep nodes) | 203 | T6 §6.4; G | — |
| Practical budget: 1M nodes/s, 200M nodes/move, 3 min/move, 5/10/14 ply | 204 | T6 §6.4; S1 rules; F | — |
| Section 6.5: backgammon, Figure 6.10 (6-5 roll, four legal moves) | 204–205 | T6 §6.5 | Move list reproduced as printed. |
| Chance nodes; Figure 6.11 schematic tree; 36 rolls / 21 distinct / 1/36 / 1/18 | 206 | T6 §6.5; G | — |
| **EXPECTIMINIMAX** equations (terminal / MAX / MIN / chance) | 206 | T6 §6.5 (displayed); S1 (step 12); assets | The book leaves the algorithm as an exercise; the implementation is the direct transcription of the equations. |
| Figure 6.12 order-preserving transformation changes the best move | 207 | T6 §6.5; S1 Example 4; assets test | Numbers [1,2,3,4] vs [1,210,30,400] reproduced as a test. |
| Complexity O(bᵐnᵐ); n=21, b≈20 (up to 4000), 3 plies; why deep search is pointless with dice | 206–207 | T6 §6.5; F | — |
| Pruning chance nodes with bounded utilities (+3 to −3) | 207 | T6 §6.5; S1 (common errors) | \*-alpha-beta attributed to Ballard (Exercise 6.6). |
| Card games: four-card bridge example, both deals, hidden card | 208 | T6 §6.5 | Full hand and play sequence reproduced. |
| "Averaging over clairvoyancy"; Day 1/2/3 Road A/Road B story; 50% loss conclusion | 208–209 | T6 §6.5; G; S1 (when not to use) | — |
| Belief states; Chapter 17 pointer; unpredictable play / hygiene inspectors | 209 | T6 §6.5 | — |
| Chess: Simon's 1957 prediction, Deep Blue–Kasparov 1997, Kasparov quote | 209–210 | T6 §6.6; F | — |
| Deep Blue architecture, speed, features, books, endgame database | 210 | T6 §6.6; F | All figures captured. |
| PC programs since 1992; null move heuristic; futility pruning; FRITZ–Kramnik 2002 | 210 | T6 §6.6; G | — |
| Checkers: Samuel 1952/1962, IBM 704 specs, Chinook, Tinsley, 444 billion positions | 210–211 | T6 §6.6; F | — |
| Solved games: 3×3 tic-tac-toe, Qubic, Go-Moku, Nine-Men's Morris; Stiller 262-move mate | 211 | T6 §6.6; F | — |
| Othello: Logistello 6–0 (1997) | 211 | T6 §6.6; F | — |
| Backgammon: TD-GAMMON, million games, top three | 211 | T6 §6.6; F | — |
| Go: 19×19, branching 361, pattern + limited search, ~10 kyu, subgames | 211–212 | T6 §6.6; F | — |
| Bridge: Bridge Baron (1997), GIB (2000), 100-sample modification, 12th of 35 | 212 | T6 §6.6; F | — |
| Section 6.7: minimax with approximate leaves (Figure 6.13) | 212–213 | T6 §6.7 | — |
| Alpha-beta computes unnecessary bounds; utility of a node expansion; clear favourite | 213 | T6 §6.7; G | — |
| Metareasoning; Chapter 16 pointer | 213–214 | T6 §6.7; G; S1 (common errors) | — |
| Search vs human planning; PARADISE (18-move combination) | 214 | T6 §6.7; F | — |
| Section 6.8 Summary (7 points) | 214–215 | T6 §6.8 | Reproduced point by point. |
| Bibliographical & historical notes (The Turk, Zermelo, von Neumann, Shannon, McCarthy, Knuth–Moore, SSS*, B*, MGSS*) | 215–218 | T6 §6.1–6.7 (spot references); F (dates) | Summarised where it supports the algorithms; not exhaustively transcribed. |
| Exercises 6.1–6.16 | 218–222 | T6 Section map row; S1 (referenced: 6.6 \*-alpha-beta, 6.7 linear transformation, 6.15 non-zero-sum) | Exercises indexed, not solved; 6.3 (loops) and 6.5 (correctness) flagged as warnings. |
| Ch.7 opening: why knowledge and reasoning; physician; natural language; flexibility | 223–224 | T7 Tóm tắt; §7.1 | — |
| **KB-AGENT** (Figure 7.1) with MAKE-PERCEPT-SENTENCE etc. | 225 | T7 §7.1 (code block); S2 (step 10); assets/pl_agent.py | Pseudo-code reproduced. |
| Knowledge level vs implementation level; taxi example | 225 | T7 §7.1; G | — |
| Declarative vs procedural; learning | 226 | T7 §7.1; G | — |
| Wumpus world description; PEAS table; five sensors; percept list format | 226–227 | T7 §7.2 (PEAS table) | Table reproduced in full. |
| 21% unfair environments; difficulty of the task | 227 | T7 §7.2; F | — |
| Figures 7.2–7.4: exploration, OK/B/P?/W!/S/G markings, the [3,1] inference | 227–229 | T7 §7.2 | Step-by-step narrative; the "beyond most animals" quote included. |
| Section 7.3: syntax, semantics, truth, possible world, model | 229–230 | T7 §7.3; G | — |
| Entailment definition; arithmetic example | 230 | T7 §7.3; G | — |
| Figure 7.5: 8 models, 3 KB-true, α₁ entailed, α₂ not | 231 | T7 §7.3 | Also cross-checked numerically in S2 tests (3 of 128 for the full KB). |
| Model checking; soundness; completeness; needle-in-haystack | 231–232 | T7 §7.3; G | — |
| Figure 7.6 sentences/world correspondence | 232 | T7 §7.3 | Described. |
| Grounding; sensors; learning; February 29 wumpus bath | 233 | T7 §7.3; G | — |
| Section 7.4: atomic sentences, True/False, five connectives and terminology | 233–234 | T7 §7.4 (connective table); G | — |
| Figure 7.7 BNF grammar | 234 | T7 §7.4 (code block) | Reproduced. |
| Parentheses rules and precedence ¬,∧,∨,⇒,⇔; allowed/forbidden chained connectives | 234–235 | T7 §7.4; G "Order of precedence" | — |
| Propositional semantics; model m₁; 2³=8 models | 235 | T7 §7.4 | — |
| **Figure 7.8 truth tables for the five connectives** | 236 | T7 §7.4 (table); G; S2 test (all 4 rows × 5 connectives) | Reassembled from a column-dump OCR artefact and verified by unit test. |
| Inclusive ∨ vs xor ($\veebar$/⊕); implication puzzles ("5 is odd implies Tokyo…") | 236 | T7 §7.4 | Examples quoted. |
| Biconditional for wumpus rules; one-way implication incomplete | 236 | T7 §7.4; S2 (step 2, common errors) | — |
| KB vocabulary Pᵢ,ⱼ / Bᵢ,ⱼ and sentences R1–R5 | 237 | T7 §7.4 (table) | Reproduced with labels. |
| **Figure 7.9 truth table over 128 rows** | 238 | T7 §7.4 (compressed 3-row table) | 128 rows not printed; the three KB-true rows are given, with a note on the OCR loss and the 7-symbol count. |
| **TT-ENTAILS? / TT-CHECK-ALL** (Figure 7.10) | 238 | T7 §7.4 (code block); S2 (step 4); assets | Reproduced; 2ⁿ models visited verified by test. |
| Equivalence (Figure 7.11, 12 identities), validity, tautology, deduction theorem, satisfiability, NP-completeness, refutation | 239–240 | T7 §7.4 (table); G | All 12 equivalences tabulated. |
| Section 7.5: Modus Ponens, And-Elimination, biconditional-elimination rules | 240–241 | T7 §7.5 (rules in display form); G | — |
| The five-step proof of ¬P₁,₂ (R6–R10) | 241 | T7 §7.5 (numbered list) | Labels R6–R10 as printed. |
| Proofs as search; ignoring irrelevant propositions; monotonicity; nonmonotonic pointer | 241–242 | T7 §7.5; G | — |
| Resolution in the wumpus world (new fact, ¬P₂,₂ and ¬P₁,₃, pit disjunction, two resolution steps) | 242–243 | T7 §7.5.1 | Content reproduced; the raw file's inconsistent R-labels flagged inline. |
| Unit resolution, complementary literals, clause, unit clause, full resolution rule, factoring | 243 | T7 §7.5.1; G | Rules displayed. |
| Refutation completeness caveat (cannot generate A ∨ B from A) | 243 | T7 §7.5.1; G; S2 rules | — |
| CNF and k-CNF definitions; 4-step conversion of R2 | 244 | T7 §7.5.2; S2 (step 6, test) | Conversion reproduced step by step; unit-tested to yield 3 clauses. |
| **PL-RESOLUTION** (Figure 7.12) and the empty-clause reasoning | 245 | T7 §7.5.3 (code block); S2 (step 7); assets | Reproduced; 2 rounds on the wumpus query measured. |
| Figure 7.13 partial resolution example (incl. pointless resolvents) | 245–246 | T7 §7.5.3 | Clause set and the two useful steps reproduced. |
| Figure 7.14 **PL-FC-ENTAILS?** with count/inferred/agenda | 248 | T7 §7.5.6 (code block); S2 (step 8); assets | Reproduced; loop-prevention note included. |
| Resolution closure, finiteness, ground resolution theorem and its constructive proof | 246 | T7 §7.5.4; G | — |
| Horn clause, three reasons, definite clause, head/body, fact, integrity constraints, Horn form | 246–247 | T7 §7.5.5; G | — |
| Figure 7.15 Horn KB and AND-OR graph | 248–249 | T7 §7.5.6 (table + graph description); S2 Example 2 | Clause list and propagation order reproduced and tested. |
| Forward chaining soundness/completeness proof (fixed point); data-driven reasoning | 248–249 | T7 §7.5.6 | — |
| Backward chaining description; goal-directed reasoning; sharing work | 249 | T7 §7.5.7; G; S2 (step 8) | The book gives no pseudo-code (exercise); S2 implements the described algorithm and marks it as such. |
| Section 7.6: satisfiability focus; resemblance to CSP algorithms | 249–250 | T7 §7.6 | — |
| DPLL: naming history, three improvements (early termination, pure symbol, unit clause/unit propagation) | 250–251 | T7 §7.6.1; G; S2 (step 9) | All three heuristics explained with the book's examples. |
| **Figure 7.16 DPLL-SATISFIABLE? / DPLL** | 251 | T7 §7.6.1 (code block); assets | Reproduced as the skeleton plus FIND-PURE-SYMBOL / FIND-UNIT-CLAUSE. |
| Clause learning, variable selection, restarts; CHAFF million variables | 251 | T7 §7.6.1; F | — |
| Local search for SAT; MIN-CONFLICTS analogy; Figure 7.17 **WALKSAT** | 251–252 | T7 §7.6.2 (code block); S2 (step 5) | Reproduced with p and max-flips semantics. |
| WALKSAT incompleteness; p>0 and infinite flips; "think twice before staking its life on it" | 252 | T7 §7.6.2; G; S2 rules | — |
| Underconstrained problems; 5-symbol 3-CNF example (16 of 32 models) | 253 | T7 §7.6.3; F | — |
| Figure 7.18 (a) satisfiability probability vs m/n (critical 4.3); (b) DPLL vs WALKSAT runtime | 253–254 | T7 §7.6.3; F | Three observations reproduced; theoretical bounds [3.003,4.598] and 4.24 recorded in F. |
| Section 7.7: two kinds of agents; Equations (7.1)–(7.2) breeze/stench; exactly-one wumpus | 254–255 | T7 §7.7.1 (equations) | 155 sentences / 64 symbols / n(n−1)/2 derived and recorded. |
| **Figure 7.19 PL-WUMPUS-AGENT** | 255 | T7 §7.7.1 (code block); S2 Example 3 | Reproduced; provably-safe vs possibly-safe protocol documented. |
| TT-ENTAILS? impractical (2⁶⁴ rows), DPLL milliseconds, WALKSAT 10,000 flips | 255 | T7 §7.7.1; F | — |
| KB size objection; two generic sentences beyond propositional logic | 255–256 | T7 §7.7.1 | — |
| Keeping track of location: time indices, correct sentence, clause proliferation, 100×100 limit | 256 | T7 §7.7.2; Equations (7.3) | Equation (7.3) reconstructed from prose and flagged. |
| Circuit-based agents: sequential circuit, gates, registers, delay lines, Figure 7.20, Eq. (7.4) Alive | 256–257 | T7 §7.7.3 | — |
| Location circuit, Figure 7.21, Eq. (7.5) | 258 | T7 §7.7.3 | — |
| Knowledge propositions; K(B₄,₄)/K(¬B₄,₄); Eqs. (7.6)–(7.8); locality; minesweeper nonlocal | 258–259 | T7 §7.7.3 | (7.7)–(7.8) reconstructed from prose and flagged; (7.6) restored from OCR. |
| Acyclicity; Eq. (7.9) augmentation; incompleteness example (breeze in [1,1] → breeze in [2,2]) | 259–260 | T7 §7.7.3; G | — |
| Comparison: conciseness, computational efficiency, completeness, ease of construction; hybrid/compilation | 260–261 | T7 §7.7.4 (table) | Four-dimension comparison tabulated. |
| Section 7.8 Summary (10 points) | 261–262 | T7 §7.8 | Reproduced point by point. |
| Bibliographical & historical notes (McCarthy, Newell, Aristotle, Stoics, Boole, Frege, Horn, Robinson, Cook, GSAT/WALKSAT, phase transition, McCulloch–Pitts, Yob) | 262–265 | T7 §7.8 + F (dates) | Summarised where it supports the algorithms; not exhaustively transcribed. |
| Exercises 7.1–7.17 | 265–268 | T7 Section map row; S2 (7.3 `PL-TRUE?`, 7.13 circuits, 7.16/7.17 DPLL cited) | Indexed, not solved. |

---

## Coverage g4 — Bản đồ phủ nội dung Chương 8 và Chương 9

Every heading, figure, algorithm, strategy and worked example of the two assigned chapters, with the page where it occurs and where this group processed it. "Topic §" refers to a heading inside the topic file; "Skill" refers to a phase/step of a skill file. Book page = PDF page − 29.

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.8 opening: why propositional logic is too puny; roadmap | PDF 269 (240) | [08 §Tóm tắt](topics/08_first_order_logic.md), §8.1 | Full |
| 8.1 Representation Revisited — programming languages vs. declarative logic | PDF 269–271 (240–242) | 08 §8.1 | Includes the procedural/declarative contrast and partial-information argument |
| 8.1 — compositionality; natural language as communication; ambiguity | PDF 270–271 (241–242) | 08 §8.1 | Pinker (1995) quote retained |
| 8.1 — objects / relations / functions with the three worked paraphrases | PDF 271 (242) | 08 §8.1 | Full list of examples |
| 8.1 — ontological vs. epistemological commitment; Figure 8.1 (five logics) | PDF 272–273 (243–244) | 08 §8.1, table reproduced | Figure 8.1 rebuilt as a markdown table |
| 8.1 — temporal logic, higher-order logic, probability, fuzzy logic; degrees of belief vs. degrees of truth | PDF 273 (244) | 08 §8.1 | Footnote 3 content included |
| 8.2 — models for FOL: domain, domain elements, tuples, relations, total functions, invisible object | PDF 274–275 (245–246) | 08 §8.2 | Equations (8.1) and (8.2) reproduced |
| 8.2 — constant/predicate/function symbols, arity, interpretation, intended interpretation, 25 interpretations, unnamed objects, multiple names | PDF 275–276 (246–247) | 08 §8.2 | Unbounded-model argument included |
| 8.2 — Figure 8.3 grammar (BNF) | PDF 276 (247) | 08 §8.2, code block | Connectives line reconstructed from p.205 cross-reference `[reconstructed]` |
| 8.2 — terms, complex terms are names not subroutine calls, ground terms, term semantics, lambda expressions | PDF 277 (248) | 08 §8.2 | Footnote 4 (λ, Lisp lambda) included |
| 8.2 — atomic sentences, complex terms as arguments, argument-order convention | PDF 277 (248) | 08 §8.2 | Footnote 5 included |
| 8.2 — complex sentences; four true sentences in the Figure 8.2 model | PDF 278 (249) | 08 §8.2 | All four sentences given |
| 8.2 — universal quantification; extended interpretations; the ⇒ vs. ∧ warning | PDF 278–279 (249–250) | 08 §8.2 (Universal quantification) | Warning retained verbatim in substance |
| 8.2 — existential quantification; ∧ vs. ⇒ warning; ∃! variant | PDF 279–280 (250–251) | 08 §8.2 (Existential quantification) | Footnote 6 included |
| 8.2 — nested quantifiers; order of quantification; innermost-quantifier rule | PDF 280–281 (251–252) | 08 §8.2 (Nested quantifiers) | Footnote 7 (extended interpretations vs. substitution) included |
| 8.2 — De Morgan rules for quantifiers | PDF 281 (252) | 08 §8.2, equivalence table | Table of six equivalences |
| 8.2 — equality; at least two brothers; x ≠ y abbreviation | PDF 282 (253) | 08 §8.2 (Equality) | Full |
| 8.3 — assertions and queries; TELL/ASK; goals; substitution/binding list | PDF 282–283 (253–254) | 08 §8.3 | Both TELL examples and the {x/John} answer |
| 8.3 — database-style query semantics; unique-names remark | PDF 283, 295 (254, 266) | 08 §8.3 (Database-style semantics), §8.4.2g | Cross-reference to Ch.10 assumptions; footnote 12 |
| 8.3 — kinship domain: vocabulary, six axioms, primitives, axiom/definition/theorem distinction, partial definitions, plain facts, missing-axiom example (Female(Laura)) | PDF 283–285 (254–256) | 08 §8.3 (kinship), Skill 1 Example 1 | Full |
| 8.3 — numbers: Peano axioms, successor constraints, addition, infix/prefix, syntactic sugar | PDF 285–286 (256–257) | 08 §8.3 (Numbers) | Footnote 8 (induction is second-order) included |
| 8.3 — sets: vocabulary and eight axioms | PDF 286 (257) | 08 §8.3 (Sets) | Axioms 3 and 7 reconstructed `[reconstructed]` |
| 8.3 — lists: Lisp vocabulary, list sugar, Cons nesting | PDF 286 (257) | 08 §8.3 (Lists) | Full; axioms deferred to Exercise 8.14 as in the book |
| 8.3 — wumpus percepts with time, action terms, ∃a BestAction(a,5), perception rules, reflex rule | PDF 287 (258) | 08 §8.3 (Wumpus) | Full |
| 8.3 — synchronic vs. diachronic sentences | PDF 287 (258) | 08 §8.3 (Wumpus) | Deferred to Ch.10 as in the book |
| 8.3 — squares as list terms, Adjacent definition, pits as predicate, Wumpus constant/Home, At(Agent,s,t), Breezy(s) | PDF 288 (258–259) | 08 §8.3 (Wumpus) | Adjacent formula reconstructed `[reconstructed]`; footnotes 9–10 included |
| 8.3 — diagnostic rules and biconditional (8.3) | PDF 288–289 (259) | 08 §8.3 (Wumpus) | Full |
| 8.3 — causal rules, model-based reasoning, medical-diagnosis parallel | PDF 289 (260) | 08 §8.3 (Wumpus) | First causal formula reconstructed `[reconstructed]` |
| 8.4 — knowledge engineering definition; seven-step process | PDF 289–291 (260–262) | 08 §8.4, Skill 1 Phases A–D | All seven steps with their sub-arguments |
| 8.4 — circuit task: functionality vs. structure questions | PDF 291 (262) | 08 §8.4 (circuits) | Full |
| 8.4 — assemble knowledge: gates, wires, terminals; irrelevant factors; alternate ontologies (faults, timing, cost) | PDF 292 (263) | 08 §8.4 | Full |
| 8.4 — vocabulary: Type function vs. predicates, In/Out functions vs. compound names, Connected, Signal, constants 1 and 0 | PDF 292–293 (263–264) | 08 §8.4, Skill 1 Phase B | Footnote 11 included |
| 8.4 — seven circuit axioms | PDF 293–294 (264–265) | 08 §8.4, axioms 1–7 | Full |
| 8.4 — C1 instance: gate types + 11 Connected facts | PDF 294 (265) | 08 §8.4, facts table | Full |
| 8.4 — queries: three input substitutions; full input-output table query | PDF 294 (265) | 08 §8.4 (queries) | Substitutions marked `[KHÔNG RÕ]` |
| 8.4 — debugging: omit 1 ≠ 0, only 000/110, localise at X1 | PDF 295 (266) | 08 §8.4, Skill 1 Example 4 | Full, including the reduction to 1 ≠ 0 |
| 8.5 — summary (seven points) | PDF 295–296 (266–267) | 08 §Tóm tắt, §8.4–8.5 | Full |
| Ch.8 bibliographical and historical notes | PDF 296–297 (267–268) | 08 §Nguồn gốc, facts g4 | Key names/dates only |
| Exercises 8.1–8.19 | PDF 297–300 (268–271) | 08 §Bản đồ tiết mục (row) | Scope listed, not solved |
| Ch.9 opening: three families of inference; efficiency ordering | PDF 301 (272) | [09 §Tóm tắt](topics/09_inference_fol.md) | Full |
| 9.1 — UI, with the three instantiation examples | PDF 302 (273) | 09 §9.1, Skill 2 Phase A | Rule form reproduced |
| 9.1 — EI, Skolem constants, e/π example, inferential equivalence, discard-after-use | PDF 302–303 (273–274) | 09 §9.1 | Footnote 1 (substitution vs. interpretation) included |
| 9.1 — propositionalization, infinite ground terms, Herbrand 1930, depth-by-depth generation, semidecidability, Turing/Church 1936 | PDF 303–304 (274–275) | 09 §9.1, Skill 2 Phase D | Full |
| 9.2 — Generalized Modus Ponens, worked instantiation, soundness proof | PDF 304–305 (275–276) | 09 §9.2, Skill 2 Phase C | n+1 premises stated |
| 9.2 — lifting; GMP less general than MP in one sense | PDF 305–306 (276) | 09 §9.2 | Full |
| 9.2 — unification, five UNIFY examples, standardizing apart, more-general unifier, MGU, occur check, quadratic complexity | PDF 306 (277) | 09 §9.2, Skill 2 Phase C, glossary | Examples tabulated |
| 9.2 — Figure 9.1 UNIFY and UNIFY-VAR pseudocode | PDF 307 (278) | 09 §9.2, code block | Reproduced with OCR repairs |
| 9.2 — STORE/FETCH; predicate indexing; hash tables; multi-key indexing; subsumption lattice (Figure 9.2); O(2^n) nodes; indexing policy | PDF 307–309 (278–280) | 09 §9.2 (Storage and retrieval) | "0(2n)" read as O(2^n) with note |
| 9.3 — first-order definite clauses; single-positive-literal form; implicit universal quantification | PDF 309 (280) | 09 §9.3 | Full |
| 9.3 — crime example, clauses (9.3)–(9.10), Existential Elimination with M1, Datalog | PDF 309–310 (280–281) | 09 §9.3, Skill 2 Examples 1 and 3 | Full |
| 9.3 — Figure 9.3 FOL-FC-ASK pseudocode | PDF 311 (282) | 09 §9.3, code block | Reproduced |
| 9.3 — two-iteration trace, proof tree (Figure 9.4), fixed point, universally quantified fixed point | PDF 310–312 (281–283) | 09 §9.3, Skill 2 Example 1 | Full |
| 9.3 — soundness, completeness for definite clauses, p·n^k bound, Peano nontermination, semidecidability | PDF 312 (283) | 09 §9.3, Skill 2 Phase A/D | Full |
| 9.3 — efficient forward chaining: pattern matching, conjunct ordering (NP-hard), CSP equivalence, Figure 9.5 map colouring, three reassurances, data complexity, tree-structured CSPs | PDF 312–314 (283–285) | 09 §9.3, Skill 2 Phase C | Full |
| 9.3 — incremental forward chaining, rete, production systems, XCON/R1, OPS-5, ACT/SOAR, million-rule systems | PDF 314–315 (285–286) | 09 §9.3, glossary | Full; rete pronunciation footnote kept |
| 9.3 — irrelevant facts; magic sets; Magic(West) rewrite; hybrid nature | PDF 315–316 (286–287) | 09 §9.3 | Full |
| 9.4 — Figure 9.6 FOL-BC-ASK pseudocode | PDF 317 (288) | 09 §9.4, code block | Reproduced |
| 9.4 — proof tree (Figure 9.7), depth-first character, linear space, repeated states, incompleteness | PDF 317–318 (288–289) | 09 §9.4, Skill 2 Example 3 | Full |
| 9.4 — COMPOSE and its SUBST law | PDF 317 (288) | 09 §9.2/§9.4, Skill 2 step 10 | Set-level form reconstructed and marked |
| 9.4 — logic programming; Kowalski's equation; Prolog popularity/uses; Prolog syntax; append program and its four solutions | PDF 318–319 (289–290) | 09 §9.4 | Full |
| 9.4 — five departures from logic: arithmetic, side effects, negation as failure, = as unifiability, occur check omitted | PDF 319 (290) | 09 §9.4, Skill 2 error table | Full; footnote 5 (Peano in Prolog) included |
| 9.4 — choice points, logic variables, trail, interpreter cost, compilation, Figure 9.8 compiled APPEND, continuations, WAM, open coding, benchmarks | PDF 320–321 (291–292) | 09 §9.4, glossary | Full |
| 9.4 — OR-parallelism and AND-parallelism | PDF 321 (292) | 09 §9.4 | Full |
| 9.4 — path program, infinite loop (Figures 9.9, 9.10), 877 vs. 62 inferences, n² bound, dynamic programming, memoization, tabled logic programming | PDF 321–323 (292–294) | 09 §9.4, Skill 2 Example 5 | Full |
| 9.4 — CLP: backtracking limits, triangle inequality, 7 ≥ Z ≥ 1, CLP solvers, search optimizations, MRS metarules | PDF 323–324 (294–295) | 09 §9.4, glossary | Full |
| 9.5 — completeness theorem (Gödel 1930), incompleteness theorem (Gödel 1931), needle-in-haystack remark | PDF 324 (295) | 09 §9.5 | Full |
| 9.5 — CNF definition; the six conversion steps on the animals sentence; skolemization and skolem functions; CNF example in clause form | PDF 324–326 (295–297) | 09 §9.5, Skill 2 step 7 | Six steps enumerated; OCR-corrupted disjunct corrected with note |
| 9.5 — resolution rule; complementary literals; worked resolvent; binary resolution; factoring; completeness of the combination | PDF 326 (297) | 09 §9.5, Skill 2 steps 13 | Rule schema given |
| 9.5 — crime resolution proof (Figure 9.11); spine structure; relation to backward chaining | PDF 326–327 (297–298) | 09 §9.5 (Example proofs) | Figure is an image: structure described from text |
| 9.5 — Curiosity/Tuna example: English, six sentences, CNF clauses, proof (Figure 9.12), factoring step, paraphrase | PDF 328–329 (298–300) | 09 §9.5, Skill 2 Example 4 | Full |
| 9.5 — answer extraction; nonconstructive proofs; single-binding restriction; answer literals | PDF 329 (300) | 09 §9.5, Skill 2 Example 6 | Full |
| 9.5 — refutation completeness; completeness proof; Herbrand universe/saturation/base; Herbrand's theorem; lifting lemma and worked C1/C2 instalment; lifting consequences | PDF 329–332 (300–303) | 09 §9.5, Skill 2 Phase D | Figure 9.13 structure described |
| 9.5 — Gödel-numbering sidebar (incompleteness hint) | PDF 331 (302) | 09 §9.5 | Paraphrased with the self-unprovability argument |
| 9.5 — equality: three approaches; three basic axioms + substitutivity; demodulation; paramodulation; equational unification | PDF 332–333 (303–304) | 09 §9.5, comparison table | Full |
| 9.5 — unit preference; unit resolution; set of support; input resolution; linear resolution; subsumption | PDF 333–335 (304–306) | 09 §9.5, strategies table | Six-row comparison with completeness status |
| 9.5 — theorem provers vs. logic programming; OTTER's four-part division; best-first weight; Figure 9.14 OTTER pseudocode | PDF 335–336 (306–307) | 09 §9.5, code block | Pseudocode reproduced |
| 9.5 — PTTP's five changes; locking; drawbacks (contrapositives) | PDF 336–337 (307–308) | 09 §9.5 | Full |
| 9.5 — provers as assistants; proof-checker; Socratic reasoner; ONTIC | PDF 336–337 (308) | 09 §9.5, glossary | Full |
| 9.5 — practical uses: SAM, AURA, Boyer-Moore, Shankar's Gödel proof, OTTER/EQP and Robbins algebra, verification, deductive synthesis, SPIN/Remote Agent | PDF 338 (309) | 09 §9.5, facts g4 | Full, dates retained |
| 9.6 — summary (eleven points) | PDF 339–340 (310–311) | 09 §9.6, §Tóm tắt | Full |
| Ch.9 bibliographical and historical notes | PDF 339–344 (310–315) | 09 §Nguồn gốc, facts g4 | Names, dates, systems, journals |
| Exercises 9.1–9.21 | PDF 344–348 (315–319) | 09 §Bản đồ tiết mục (row) | Scope listed, not solved |
| Skill: writing a verified FOL KB from prose (7-step KE process, vocabulary choice, model check) | Ch.8 passim (PDF 261–266 chiefly) | [write-first-order-knowledge-base](../skill_set/write-first-order-knowledge-base/SKILL.md) | Skill file lives outside `knowledge_base`; link is two levels up |
| Skill: choosing and executing FOL inference (unification, FC/BC/resolution, completeness/termination) | Ch.9 passim (PDF 275–309 chiefly) | [run-fol-inference](../skill_set/run-fol-inference/SKILL.md) | Same |
| Glossary of the two chapters | PDF 269–348 | [glossary_g4.md](_contrib/glossary_g4.md) | ~100 terms, quoted or ¶-paraphrased |
| Numeric facts of the two chapters | PDF 269–348 | [facts_g4.md](_contrib/facts_g4.md) | ~55 data points |
| Coverage map (this file) | PDF 269–348 | coverage_g4.md | Every heading, figure, algorithm and strategy mapped |

---

## Coverage g5 — Bản đồ phủ nội dung Chương 10 và Chương 11

Mỗi mục, hình, thuật toán, ví dụ và nhóm bài tập của hai chương, kèm trang PDF (trang sách = PDF − 29) và nơi đã xử lý. "Topic §" là heading bên trong file topic; "Skill" là bước trong file skill. File topic: [`../topics/10_knowledge_representation.md`](topics/10_knowledge_representation.md) và [`../topics/11_planning.md`](topics/11_planning.md).

## A. Chapter 10 — Knowledge Representation (PDF 349–403)

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.10 mở đầu: câu hỏi "nội dung nào vào KB"; roadmap 10.1–10.7; ontological engineering vs knowledge engineering | PDF 349 (320) | 10 §Tóm tắt, §10.1 | Đầy đủ, kèm ghi chú "toy domains" |
| 10.1 Upper ontology; Figure 10.1; "Possibly." cho câu hỏi hội tụ ontology | PDF 349–351 (320–322) | 10 §10.1, §Section map | Figure 10.1 tái tạo dạng bảng cây |
| 10.1 Caveat: generalization có ngoại lệ; hoãn ngoại lệ tới §10.6, bất định tới Ch.13 | PDF 350 (321) | 10 §10.1, Ngoại lệ #1 | Nguyên văn ý "tomatoes are red" |
| 10.1 Circuit ontology mở rộng dần (timing, TTL/MOS/CMOS, reliability, stray capacitance) | PDF 350 (321) | 10 §10.1 | Đủ 5 bước tổng quát hoá |
| 10.1 Wumpus world mở rộng (thay đổi đồng thời, nhiều loại pit, biological taxonomy) | PDF 351 (322) | 10 §10.1 | Full |
| 10.1 Hai đặc trưng của general-purpose ontology; ví dụ robot circuit-repair (nanosecond/minute, angstrom/meter) | PDF 351 (322) | 10 §10.1 | Full |
| 10.2 Vì sao categories (basketball BB9; watermelon → fruit salad) | PDF 351–352 (322–323) | 10 §10.2 | Full |
| 10.2 Hai lựa chọn: predicate vs reification `Member`/`Subset` | PDF 352 (323) | 10 §10.2 | Ký hiệu ∈, ⊂ |
| 10.2 Inheritance; taxonomy (sinh học, Dewey Decimal, thuế) | PDF 352 (323) | 10 §10.2 | Full |
| 10.2 Năm dạng câu FOL về categories | PDF 352 (323) | 10 §10.2, bảng 5 dòng | Tái tạo dạng bảng |
| 10.2 Category of categories (`Dogs ∈ DomesticatedSpecies`) | PDF 352 (323) | 10 §10.2 | Full |
| 10.2 Disjoint / ExhaustiveDecomposition / Partition + 3 định nghĩa hình thức + dual citizenship | PDF 352–353 (323–324) | 10 §10.2 | Công thức đầy đủ |
| 10.2 Natural kinds sidebar (Typical, Wittgenstein, Quine, Pope, filtering) | PDF 355 (326) | 10 §10.2 (Natural kinds) | Toàn bộ sidebar |
| 10.2 Physical composition: PartOf transitive/reflexive; Bucharest→Earth | PDF 353 (324) | 10 §10.2 | Công thức |
| 10.2 Composite objects: `Biped` "exactly two legs"; partPartition; mass = sum of parts | PDF 353–354 (324–325) | 10 §10.2 | Axiom đầy đủ, ghi chú "awkward notation" |
| 10.2 Bunch: `BunchOf`, `BunchOf({x})=x`, `BunchOf(Apples)` vs `Apples`, logical minimization | PDF 354 (325) | 10 §10.2 | Hai axiom |
| 10.2 Measures: units function, conversion, `$(1)` warning, Inches(0)=Centimeters(0)≠Seconds(0) | PDF 354–356 (325–327) | 10 §10.2 | Cảnh báo giữ nguyên |
| 10.2 Measures phi số (difficulty, deliciousness, beauty) + ordering + qualitative physics | PDF 356 (327) | 10 §10.2 | Hai axiom Norvig/Russell |
| 10.2 Stuff vs things (butter vs aardvark); count/mass nouns | PDF 356–357 (327–328) | 10 §10.2 | Full |
| 10.2 Substance axioms (`Butter` part-closure, melting point 30 °C), `PoundOfButter` không phải substance | PDF 357 (328) | 10 §10.2, Ngoại lệ #6 | Full |
| 10.2 Intrinsic vs extrinsic; `Stuff` vs `Thing` coextensive | PDF 357 (328) | 10 §10.2 | Full |
| 10.3 Động cơ: propositional phải copy axiom cho mỗi thời điểm | PDF 357 (328) | 10 §10.3 | Full |
| 10.3 Situation calculus ontology (actions, situations, `Result`/`Do`, fluents, atemporal predicates) | PDF 358 (329) | 10 §10.3 | Full |
| 10.3 Action sequences (2 phương trình); projection vs planning | PDF 359 (330) | 10 §10.3 | Công thức |
| 10.3 Ví dụ wumpus cải tiến: `At(Agent,[1,1],S0)`, query $\exists seq$ | PDF 359 (330) | 10 §10.3 | Full, kể cả danh sách "điều gì không đúng trong S0" |
| 10.3 Possibility axiom / effect axiom schema | PDF 359 (330) | 10 §10.3 | Code block |
| 10.3 Ba possibility axioms + ba effect axioms (Go/Grab/Release) | PDF 360 (331) | 10 §10.3 | Đủ 6 câu |
| 10.3 Thất bại chứng minh `Grab` → frame problem | PDF 360–361 (331–332) | 10 §10.3 | Full |
| 10.3 Frame axiom tường minh; $O(AF)$ vs $O(AE)$; representational vs inferential frame problem; qualification problem | PDF 361 (332) | 10 §10.3, Ngoại lệ #8, #10 | Công thức + 3 độ phức tạp |
| 10.3 Successor-state axiom schema; axioms cho `At` và `Holding`; kích thước $O(AE)$, trung bình $AE/F$ | PDF 361–362 (332–333) | 10 §10.3 | Code block + công thức |
| 10.3 Ramification problem; axiom `At` tổng quát cho implicit effects | PDF 362 (333) | 10 §10.3, Ngoại lệ #9 | Công thức đầy đủ |
| 10.3 Unique names axiom/assumption; unique action axioms (2 phần) | PDF 362–363 (333–334) | 10 §10.3, Ngoại lệ #11 | Full |
| 10.3 Lời giải inferential frame problem: `PosEffect`/`NegEffect`, 3 bước indexing, $O(Et)$ | PDF 363–364 (334–335) | 10 §10.3 | 3 bước dạng danh sách |
| 10.3 Event calculus: `Initiates`, `Terminates`, `Happens`, `Clipped`; ví dụ lightswitch 1:00; danh sách mở rộng | PDF 364 (335) | 10 §10.3, OCR note | Công thức axiom bị mất trong OCR → ghi `[KHÔNG RÕ]` + diễn giải |
| 10.3 Generalized events; Figure 10.3; `SubEvent`, `Period`, `Duration(Period(WWII))>Years(5)`, `In`, `Location` | PDF 364–365 (335–336) | 10 §10.3 | Full |
| 10.3 `Go([1,1],[1,2])` là **category** chứ không phải event (kế hoạch 3 bước) | PDF 365–366 (336–337) | 10 §10.3, Ngoại lệ #12 | Full |
| 10.3 Argument structure: $Go(x,y) \subset GoFrom(x)$; $E(c,i)$ abbreviation; Fly(Shankar,...) | PDF 366 (337) | 10 §10.3 | Công thức |
| 10.3 Processes / liquid events; $T(c,i)$; temporal vs spatial substances; states | PDF 366–367 (337–338) | 10 §10.3 | Full |
| 10.3 Fluent calculus; $e_1 \circ e_2$; OneOf vs Either; Figure 10.4 | PDF 367 (338) | 10 §10.3 | Full, mô tả 3 hình (a)(b)(c) |
| 10.3 Intervals: Partition(Moments, ExtendedIntervals); time scale 1900; 5 con số tuyệt đối; `Date`; Meet/Before/After/During/Overlap; Figure 10.5; Elizabeth II/Elvis | PDF 367–368 (338–339) | 10 §10.3 | Đủ 5 công thức + ví dụ |
| 10.3 Fluents and objects: USA là event; `E(Population(USA,271000000),AD1999)`; `President(USA)`; Figure 10.6; "=" là function symbol; George Washington vs atoms | PDF 369–370 (340–341) | 10 §10.3, Ngoại lệ #13 | Full |
| 10.4 Động cơ: beliefs về beliefs; single-agent (control inference, mua bản đồ) và multi-agent (cảnh sát Romania) | PDF 370 (341) | 10 §10.4 | Full |
| 10.4 Propositional attitudes; reification; Lois/Superman; referential transparency vs opacity; modal logic vs syntactic theory | PDF 370–371 (341–342) | 10 §10.4 | Full |
| 10.4 Strings; `"Flies(Clark)"`; unique string axiom | PDF 371 (342) | 10 §10.4 | Full |
| 10.4 `Den` / `Name`; `ManOfSteel`; Modus Ponens viết sai rồi sửa bằng `Concat`; "p ⇒ q" unquoted; Lisp/Perl analogy | PDF 372 (343) | 10 §10.4 | Code/công thức |
| 10.4 Rule introspection belief; logical omniscience; limited rational agents | PDF 372 (343) | 10 §10.4 | Full |
| 10.4 Knowledge = justified true belief; knowing whether; knowing what; `KnowsWhat` 3 ngôi + `ProperNames`/`DigitStrings` | PDF 372–373 (343–344) | 10 §10.4 | Công thức |
| 10.4 Knowledge, time, action: `T(Believes(...))`; nested T; knowledge preconditions/effects; `Initiates(Lookup...)`; runtime variables `[Lookup(...,n), Dial(n)]` | PDF 373 (344) | 10 §10.4 | Full |
| 10.5 Shopping agent: precise vs partially specified query; Web là môi trường thật; percept = HTML string; Figure 10.7 | PDF 373–374 (344–345) | 10 §10.5 | Full, kể cả `<i>`, `<a href>` |
| 10.5 Axioms: `RelevantOffer`, `Offer`, `InTag`, `In` | PDF 375 (346) | 10 §10.5 | 4 công thức |
| 10.5 Stores/homepage; `Relevant` + `RelevantChain` đệ quy; `LinkText`; `RelevantCategoryName` (same/super/sub) | PDF 375–377 (346–348) | 10 §10.5 | Công thức đầy đủ |
| 10.5 Figure 10.8 taxonomy + `Name` facts; "khoảng 1.000 categories" | PDF 376–377 (347–348) | 10 §10.5, bảng | Tái tạo 2 cột (a)/(b) |
| 10.5 Synonymy & ambiguity ("CDs" = MusicCDs hoặc CertificatesOfDeposit); giới hạn của Name; cần full NLU | PDF 377 (348) | 10 §10.5 | Full |
| 10.5 `GetPage` và procedural attachment | PDF 377 (348) | 10 §10.5 | Full |
| 10.5 Wrappers; hierarchy of wrappers; ví dụ ThinkBook 970 + axiom trích ra; price là thuộc tính của **offer** | PDF 377–378 (348–349) | 10 §10.5, OCR note ($(449) vs $1449.00) | Công thức wrapper |
| 10.5 So sánh offer A/B/C; định nghĩa dominance; undominated list; screen size phụ thuộc preference | PDF 378 (349) | 10 §10.5, bảng | Bảng 3 offer |
| 10.6 Hai họ hệ thống cho categories | PDF 378 (349) | 10 §10.6 | Full |
| 10.6 Semantic networks: Peirce 1909, existential graphs, MemberOf/SubsetOf, Figure 10.9 | PDF 379–380 (350–351) | 10 §10.6 | Full |
| 10.6 Boxed vs double-boxed link (HasMother, Legs); lỗi McDermott 1976; IsA mơ hồ | PDF 379 (350, footnote) | 10 §10.6, Ngoại lệ #2, #3 | Full |
| 10.6 Inheritance algorithm (đi lên tới boxed link đầu tiên) | PDF 379 (350) | 10 §10.6 | Mô tả thủ tục |
| 10.6 Multiple inheritance; bị cấm trong Java | PDF 380 (351) | 10 §10.6, Ngoại lệ #15 | Full |
| 10.6 Inverse links (`HasSister`/`SisterOf`); indexing chỉ theo argument đầu | PDF 380 (351) | 10 §10.6 | Full |
| 10.6 Hạn chế binary relations; `Fly(Shankar,...)` reified; Figure 10.10; thiếu negation/disjunction/nested function/∃; Peirce graphs & Hendrix | PDF 380–382 (351–353) | 10 §10.6, Ngoại lệ #14 | Full |
| 10.6 Default values & overriding (John một chân; OneLeggedPersons; exception tường minh) | PDF 381 (352) | 10 §10.6 | Full |
| 10.6 Description logics: mục đích; subsumption / classification / consistency | PDF 382 (353) | 10 §10.6 | Full |
| 10.6 CLASSIC: `Bachelor ≡ And(...)`; ví dụ "men with 3 sons / 2 daughters"; Figure 10.11 grammar | PDF 382–383 (353–354) | 10 §10.6, OCR note | Grammar tái lập dạng code block |
| 10.6 Tractability: polynomial; "hoặc không nói được bài khó, hoặc description cỡ mũ"; footnote CLASSIC exponential | PDF 382 (353, footnote) | 10 §10.6, Ngoại lệ #16 | Full |
| 10.6 Không có negation/disjunction; lý do (case analysis cỡ mũ); lý do Prolog loại bỏ | PDF 382–383 (354) | 10 §10.6 | Full |
| 10.7 Open vs closed worlds: bảng tin 4 course; database trả 4, FOL trả "1..∞" | PDF 383–384 (354–355) | 10 §10.7 | Full |
| 10.7 CWA, UNA; công thức (10.3) completion | PDF 384 (355) | 10 §10.7 | Công thức đánh số |
| 10.7 Thuật toán Clark completion 4 bước | PDF 384 (355) | 10 §10.7, code block | Mã giả đúng sách |
| 10.7 Figure 10.12 (Horn clauses ↔ Clark completion); kết luận 36 course | PDF 384–385 (355–356) | 10 §10.7, bảng 2 cột | Tái tạo bảng |
| 10.7 Minimal model; unique minimal model cho Horn; nghịch lý "minimal = maximal objects"; Prolog built-in | PDF 384–385 (355–356) | 10 §10.7 | Full |
| 10.7 Cảnh báo CWA (census, em bé tương lai) | PDF 385 (356) | 10 §10.7, Ngoại lệ #17 | Full |
| 10.7 Negation as failure; chương trình Prolog (10.4); hai minimal models $M_1$/$M_2$; chương trình (10.5) | PDF 385–386 (356–357) | 10 §10.7, code block, Ngoại lệ #18 | Nguyên văn |
| 10.7 Stable model: justification, reduct, ví dụ reduct của (10.4) và (10.5) | PDF 386 (357) | 10 §10.7 | Full |
| 10.7 Answer set programming (DLV, SMODELS, planning, ưu/nhược) | PDF 386–387 (357–358) | 10 §10.7 | Full |
| 10.7 Nonmonotonicity; ví dụ bốn bánh xe; hai ví dụ vi phạm monotonicity | PDF 387 (358) | 10 §10.7 | Full |
| 10.7 Circumscription: `Abnormal_1`, Birds fly; model preference logic | PDF 387–388 (358–359) | 10 §10.7 | Công thức + footnote CWA |
| 10.7 Nixon diamond dưới circumscription; prioritized circumscription | PDF 388–389 (359–360) | 10 §10.7, Ngoại lệ #20 | Full |
| 10.7 Default logic: cú pháp $P:J_1..J_n/C$; prerequisite/conclusion/justification; Nixon; extension; prioritized schemes | PDF 389 (360) | 10 §10.7 | Full |
| 10.7 Câu hỏi mở: default sai nghĩa gì; bộ rule tốt; nonmodularity; dùng belief default để quyết định; "threshold probability" (phanh xe, xe tải xuống dốc) | PDF 389–390 (360–361) | 10 §10.7, Ngoại lệ #21 | Full |
| 10.8 Belief revision vs belief update; `TELL`/`RETRACT`; vấn đề justification khác | PDF 390 (361) | 10 §10.8 | Full |
| 10.8 Cách numbering $P_1..P_n$; chi phí $n-i$; không thực tế | PDF 390–391 (361–362) | 10 §10.8 | Full |
| 10.8 JTMS: justification, ví dụ $\{P,P\Rightarrow Q\}$ vs $\{R,P\vee R\Rightarrow Q\}$; in/out marking | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 TMS cho nhiều giả thuyết (Romanian Olympic Committee 2048) | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 ATMS: label = tập assumption sets; khác JTMS | PDF 391 (362) | 10 §10.8 | Full |
| 10.8 Explanations; minimal explanation; ví dụ "car won't start" | PDF 391–392 (362–363) | 10 §10.8 | Full |
| 10.8 Độ phức tạp NP-hard; "not a panacea" | PDF 392 (363) | 10 §10.8, Ngoại lệ #22 | Full |
| 10.9 Summary (10 gạch đầu dòng) | PDF 391–392 (362–363) | 10 §10.9 | Đủ 10 điểm |
| Bibliographical & Historical Notes: Indian grammar, DENDRAL, Aristotle/Linnaeus, natural kinds, CYC/OpenMind/RDF, temporal & dynamic logic, situation calculus, frame problem, cognitive robotics/GOLOG, event calculus, Allen intervals, substances/mereology, modal logic, syntactic theory, semantic networks (Porphyry→Quillian→Minsky frames), Woods/Brachman/Hayes/McDermott, DL (KL-ONE, KRYPTON, CLASSIC), nonmonotonic (3 bài cùng issue), ASP, TMS, 3 chủ đề bị bỏ (qualitative physics, spatial reasoning, psychological reasoning) | PDF 392–398 (363–369) | 10 §Nguồn gốc (danh sách tên/năm) + Ngoại lệ | Các mốc lịch sử chính vào glossary/facts; 3 chủ đề bị bỏ được nêu |
| Exercises 10.1–10.25 | PDF 398–403 (369–374) | 10 §Section map (dòng "Exercises") | Nội dung từng bài được liệt kê trong raw; các bài được dùng làm ví dụ: 10.6 (PartPartition → §10.2), 10.8 (units scheme → §10.2), 10.12 (Meet → §10.3), 10.13 (Link/LinkText → §10.5), 10.22–10.23 (Safeway KB), 10.25 (boxed links) |

## B. Chapter 11 — Planning (PDF 404–445)

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Ch.11 mở đầu: định nghĩa planning; hai tiền lệ (Ch.3 search, Ch.10 logical agent); classical planning environments; nonclassical → Ch.12/17 | PDF 404 (375) | 11 §Tóm tắt, §11.1 | Full |
| 11.1 Ba khó khăn: irrelevant action (ISBN $10^{10}$), heuristic (goal conjunction, $10^{40}$), problem decomposition ($O(n!)$ vs $O((n/k)!k)$) | PDF 405 (376) | 11 §11.1 | Đủ 3 khó khăn + footnote gói hàng |
| 11.1 Nearly decomposable; "perfectly decomposable problems are delicious but rare" | PDF 405–406 (376–377) | 11 §11.1 | Full |
| 11.1 STRIPS: representation of states (ground, function-free, CWA) | PDF 406 (377) | 11 §11.1 | Full |
| 11.1 Representation of goals; goal satisfaction example (Rich∧Famous∧Miserable) | PDF 406 (377) | 11 §11.1 | Full |
| 11.1 Representation of actions: `Fly` schema + 3 thành phần | PDF 406–407 (377–378) | 11 §11.1, code block | Nguyên văn |
| 11.1 Add list / delete list | PDF 407 (378) | 11 §11.1, bảng, Ngoại lệ #2 | Full |
| 11.1 Semantics: applicable + substitution θ; state ví dụ JFK/SFO; `Result`; STRIPS assumption | PDF 407 (378) | 11 §11.1 | Full, kể cả literal đã có/không có |
| 11.1 Solution; mở rộng sang partially ordered set | PDF 407 (378) | 11 §11.1 | Full |
| 11.1 Expressiveness: function-free → propositionalization; 250 action cho 10 planes/5 airports; function symbol ⇒ vô hạn | PDF 407–408 (378–379) | 11 §11.1, facts | Full |
| 11.1 Figure 11.1 STRIPS vs ADL (8 dòng so sánh) | PDF 408 (379) | 11 §11.1, bảng 8 dòng | Tái tạo dạng bảng |
| 11.1 ADL `Fly` với types và `(from ≠ to)`; footnote về `p : Plane` | PDF 408 (379) | 11 §11.1, code block | Full |
| 11.1 PDDL (sublanguages STRIPS/ADL/HTN); hai cách viết tên PDDL | PDF 408 (379) + PDF 438 | 11 §11.1, Ngoại lệ #25 | Mâu thuẫn tên được ghi nhận |
| 11.1 Giới hạn: ramifications, state constraints, qualification problem; Figure 11.1 caption ("goals behave as preconditions of an action with no parameters") | PDF 409 (380) | 11 §11.1, Ngoại lệ #1, #4 | Full |
| 11.1 Ví dụ air cargo (Figure 11.2): Init/Goal/3 action/2 predicate/solution 6 bước; "At" nghĩa "available" | PDF 409 (380) | 11 §11.1, bảng | Tái tạo bảng |
| 11.1 Ví dụ spare tire (Figure 11.3): 4 action, ADL với precondition âm | PDF 410 (381) | 11 §11.1, bảng | Tái tạo bảng |
| 11.1 Ví dụ blocks world: `Move`, `Clear`, vấn đề Table, `MoveToTable`, spurious `Move(B,C,C)`, Figure 11.4 | PDF 410–412 (381–383) | 11 §11.1, bảng, Ngoại lệ #5, #6 | Đủ 3 vấn đề + inequality |
| 11.2 Forward search (progression): 5 điểm công thức hoá; state space hữu hạn ⇒ A* complete | PDF 411–413 (382–384) | 11 §11.2 | Full |
| 11.2 Vì sao forward bị coi là không thực tế; air cargo 10 airports/50 planes/200 cargo/~1000 action/$1000^t$ | PDF 413 (384) | 11 §11.2, facts | Full |
| 11.2 Backward search (regression): relevance, chỉ 20 action, irrelevant vẫn complete | PDF 413–414 (384–385) | 11 §11.2 | Full |
| 11.2 Consistency; quy trình predecessor 2 gạch đầu dòng; substitution $\{p/P_{12}\}$; termination | PDF 414 (385) | 11 §11.2, Ngoại lệ #7 | Full |
| 11.2 Heuristics: NP-hard; relaxed problem vs subgoal independence (optimistic/pessimistic) | PDF 415 (386) | 11 §11.2, Ngoại lệ #8 | Full |
| 11.2 Bỏ mọi precondition ⇒ số goal chưa thoả (2 lý do "almost but not quite") | PDF 415 (386) | 11 §11.2 | Full |
| 11.2 Set-cover heuristic ($X,Y,Z$; NP-hard; greedy $\log n$; mất admissibility) | PDF 415–416 (386–387) | 11 §11.2, code block ví dụ | Full |
| 11.2 Empty-delete-list heuristic (bỏ negative effects, giữ preconditions) | PDF 416 (387) | 11 §11.2, Ngoại lệ #27 | Full |
| 11.2 Progression + empty-delete-list "đang dẫn đầu"; footnote PSPACE-complete (Bylander 1994) | PDF 416 (387) | 11 §11.2, facts | Full |
| 11.3 Động cơ: totally ordered search không decompose; least commitment; ví dụ Berkeley→Monte Carlo | PDF 416–417 (387–388) | 11 §11.3 | Full |
| 11.3 Ví dụ shoes & socks; 6 linearization; Start/Finish | PDF 417–418 (388–389) | 11 §11.3 | Code block + "6" |
| 11.3 Bốn thành phần của plan: actions, ordering constraints (proper partial order, cycle), causal links (**protection intervals**), open preconditions | PDF 418–419 (389–390) | 11 §11.3 | Full |
| 11.3 Plan cuối của Figure 11.6 (liệt kê 4 thành phần); consistent plan; linearization là total-order solution; thực thi partial-order plan | PDF 419 (390) | 11 §11.3 | Full |
| 11.3 Thuật toán POP như search problem (initial plan / successor 2 bước / goal test / path cost) | PDF 419–420 (390–391) | 11 §11.3, code block | Mã giả đúng sách |
| 11.3 Vì sao chỉ chọn một open precondition (commutative, như CSP) | PDF 420–421 (391) | 11 §11.3, Ngoại lệ #9 | Full |
| 11.3 Trace POP trên spare tire (7 bước, conflict với `LeaveOvernight`, backtrack) + Figure 11.7–11.10 | PDF 420–422 (391–393) | 11 §11.3, skill ví dụ | Đủ 7 bước |
| 11.3 Bài học (prune sớm; linh hoạt thực thi); duplication of effort; dependency-directed backtracking | PDF 422 (393) | 11 §11.3, Ngoại lệ #10, #11 | Full |
| 11.3 POP với biến: `Move(A,x,B)` unbound $x$; least commitment; inequality constraints $z \neq X$; substitution check | PDF 422–423 (393–394) | 11 §11.3, Ngoại lệ #12 | Full |
| 11.3 Heuristics cho POP: đếm open precondition (trừ khớp Start); không có state representation; most-constrained-variable + 2 trường hợp đặc biệt | PDF 423–424 (394–395) | 11 §11.3, Ngoại lệ #13 | Full |
| 11.4 Planning graph: levels $S_i$/$A_i$; "roughly speaking"; optimistic; chỉ propositional | PDF 424–425 (395–396) | 11 §11.4 | Full |
| 11.4 Cách xây (S0 → A0 → S1); persistence actions; mutex links; Figure 11.11 + 11.12 (have cake and eat cake too) | PDF 425 (396) | 11 §11.4 | Full |
| 11.4 Leveled off; polynomial vs exponential; không cần chọn action | PDF 426 (397) | 11 §11.4 | Full |
| 11.4 Định nghĩa mutex: inconsistent effects, interference, competing needs; literal mutex = inconsistent support | PDF 426 (397) | 11 §11.4, bảng 3 dòng | Tái tạo bảng |
| 11.4 Heuristic: literal bất khả ⇒ $h=\infty$; level cost; serial planning graph; max-level / level-sum / set-level | PDF 426–427 (397–398) | 11 §11.4, bảng 3 dòng | Full |
| 11.4 Planning graph như relaxed problem; "obvious flaw"; so sánh với 2-consistency của CSP | PDF 427 (398) | 11 §11.4, Ngoại lệ #14, #15 | Full |
| 11.4 GRAPHPLAN: hai bước xen kẽ; Figure 11.13 | PDF 427–428 (398–399) | 11 §11.4, code block | Mã giả đúng sách |
| 11.4 Trace GRAPHPLAN trên spare tire: S0 (5 literal), A0 (3 action), 4 loại mutex tiêu biểu, Figure 11.14 | PDF 429 (400) | 11 §11.4, facts | Đủ 4 ví dụ mutex |
| 11.4 EXTRACT-SOLUTION như Boolean CSP / search problem (initial state, actions, goal, cost); trace tới solution | PDF 429–430 (400–401) | 11 §11.4 | Full |
| 11.4 Heuristic greedy cho extraction (level cost cao nhất trước; action dễ nhất trước) | PDF 430–431 (401) | 11 §11.4 | 2 bước |
| 11.4 Termination: literals/actions tăng đơn điệu, mutexes giảm đơn điệu; level off ⇒ failure nếu thiếu goal/mutex; phần còn lại phức tạp | PDF 431 (402) | 11 §11.4, Ngoại lệ #16, #17 | Full, chứng minh dạng case |
| 11.5 Planning as satisfiability; câu initial ∧ actions ∧ goal; model ↔ plan | PDF 431 (402) | 11 §11.5 | Full |
| 11.5 Air transport ví dụ; superscript time; không có CWA ⇒ phải nêu proposition sai; open world cho unknown | PDF 431–432 (402–403) | 11 §11.5, Ngoại lệ #18 | Full |
| 11.5 $T$ tăng dần + $T_{max}$; công thức (11.1) successor-state; số disjunct tăng theo airport | PDF 432–433 (403–404) | 11 §11.5 | Công thức đánh số |
| 11.5 Model thừa #1 (plane bay từ nơi nó không ở) ⇒ **precondition axioms** | PDF 433 (404) | 11 §11.5, Ngoại lệ #19 | Công thức |
| 11.5 Model thừa #2 (bay tới 2 đích) ⇒ action exclusion axioms: complete vs partial | PDF 433–434 (404–405) | 11 §11.5, Ngoại lệ #20 | Full |
| 11.5 State constraints ($\forall p,x,y,t\ x\neq y \Rightarrow \neg(At(p,x)^t \wedge At(p,y)^t)$); compact nhưng khó dẫn ra | PDF 434 (405) | 11 §11.5, Ngoại lệ #21 | Công thức |
| 11.5 Tóm tắt tập axiom đủ; "mọi linearization là chuỗi hợp lệ" | PDF 434 (405) | 11 §11.5 | Full |
| 11.5 SATPLAN (Figure 11.15) | PDF 432 (403) | 11 §11.5, code block | Mã giả đúng sách |
| 11.5 Độ phức tạp: $T \times \lvert Act\rvert \times \lvert O\rvert^P$; 583 triệu clause; memory là bottleneck; 30-step blocks world | PDF 434–435 (405–406) | 11 §11.5, facts | Full |
| 11.5 Symbol splitting: 3 split symbol; $T\times\lvert Act\rvert\times P\times\lvert O\rvert$; 9.360 clause; axiom mất SFO/LAX; **cấm parallel actions** | PDF 434–435 (405–406) | 11 §11.5, Ngoại lệ #22 | Full |
| 11.5 DPLL > WALKSAT vì phần lớn axiom là Horn; hybrid algorithms | PDF 435 (406) | 11 §11.5 | Full |
| 11.6 Search vs logic; chưa biết kỹ thuật nào tốt nhất | PDF 435–436 (406–407) | 11 §11.6 | Full |
| 11.6 Bùng nổ tổ hợp: $2^p$; $2^{d^3}$ với ternary relations | PDF 436 (407) | 11 §11.6, facts | Công thức |
| 11.6 Divide-and-conquer; POP tốn lựa chọn; GRAPHPLAN/SATPLAN tránh lựa chọn | PDF 436 (407) | 11 §11.6 | Full |
| 11.6 Serializable subgoals; blocks world bottom-to-top; Remote Agent / Deep Space One | PDF 436 (407) | 11 §11.6 | Full |
| 11.6 CSP techniques cho planning; EXTRACT-SOLUTION như Boolean CSP; BLACKBOX (graph→CNF→SAT) hoạt động tốt hơn | PDF 437 (408) | 11 §11.6 | Full |
| 11.6 Giới hạn của propositional (gigabytes cho logistics); cần first-order | PDF 437 (408) | 11 §11.6, Ngoại lệ #23 | Full |
| 11.7 Summary (7 gạch đầu dòng) | PDF 437–438 (408–409) | 11 §11.7 | Đủ 7 điểm |
| Bibliographical & Historical Notes: STRIPS/Shakey/GPS/QA3; Bylander PSPACE; ADL; PDDL/AIPS; linear planning & Sussman anomaly; goal regression; WARPLAN 100 dòng; INTERPLAN; NOAH/NONLIN; TWEAK; SNLP; UCPOP; REPOP; GRAPHPLAN + IPP/STAN/SGP + LPG; SATPLAN + BLACKBOX; UNPOP/HSP/FF; BDD; Helmert analysis; surveys | PDF 438–441 (409–412) | 11 §Nguồn gốc (danh sách tên/năm) + facts + Ngoại lệ #24 | Các mốc vào facts_g5 |
| Exercises 11.1–11.17 | PDF 441–445 (412–416) | 11 §Section map (dòng "Exercises") | Các bài được dùng trong topic: 11.2 (substitution), 11.6 (bỏ negative effects), 11.9 (level cost admissible), 11.11 (Sussman anomaly), 11.12 (180 linearization), 11.16 (symbol splitting), 11.17 (SAT goal disjunction) |

## C. Hình (Figures) — kiểm kê

| Hình | Nội dung | Trang PDF | Nơi tái tạo |
|---|---|---|---|
| 10.1 | Upper ontology của thế giới | 350 | 10 §10.1 (bảng cây) |
| 10.2 | Situation calculus: mỗi situation là kết quả một action | 358 | 10 §10.3 (mô tả) |
| 10.3 | Generalized events (space-time chunk), Interval, Place | 365 | 10 §10.3 (mô tả) |
| 10.4 | Complex events: (a) Both, (b) OneOf, (c) Either | 367 | 10 §10.3 (mô tả 3 hình) |
| 10.5 | Predicates trên time intervals | 368 | 10 §10.3 (5 công thức) |
| 10.6 | `President(USA)` 15 năm đầu | 369 | 10 §10.3 (mô tả) |
| 10.7 | Web page vs HTML string | 374 | 10 §10.5 (mô tả + ví dụ tag) |
| 10.8 | (a) Taxonomy sản phẩm, (b) `Name` facts | 376 | 10 §10.5 (bảng 2 cột) |
| 10.9 | Semantic network: John, Mary, 1, 2 + 4 category | 380 | 10 §10.6 (mô tả) |
| 10.10 | Reified event `Fly(Shankar,...)` trong semantic network | 381 | 10 §10.6 (mô tả) |
| 10.11 | Cú pháp CLASSIC | 383 | 10 §10.6 (code block) |
| 10.12 | Horn clauses ↔ Clark completion | 384 | 10 §10.7 (bảng 2 cột) |
| 11.1 | STRIPS vs ADL | 408 | 11 §11.1 (bảng 8 dòng) |
| 11.2 | Air cargo problem | 409 | 11 §11.1 (bảng) |
| 11.3 | Spare tire problem | 410 | 11 §11.1 (bảng) |
| 11.4 | Blocks world 3 khối | 412 | 11 §11.1 (bảng) |
| 11.5 | (a) forward search, (b) backward search | 412 | 11 §11.2 (mô tả) |
| 11.6 | Partial-order plan shoes & socks + 6 linearization | 418 | 11 §11.3 (mô tả + 6) |
| 11.7 | Spare tire problem (bản lặp) | 420 | 11 §11.3 (bảng) |
| 11.8 | Plan dở dang sau khi chọn 2 action | 421 | 11 §11.3 (trace bước 1–2) |
| 11.9 | Plan sau khi chọn `LeaveOvernight` (dashed arrow) | 421 | 11 §11.3 (trace bước 3) |
| 11.10 | Solution cuối của tire problem | 422 | 11 §11.3 (trace bước 7) |
| 11.11 | "Have cake and eat cake too" problem | 425 | 11 §11.4 (code block) |
| 11.12 | Planning graph của bài cake tới $S_2$ | 425 | 11 §11.4 (mô tả) |
| 11.13 | GRAPHPLAN algorithm | 428 | 11 §11.4 (code block) |
| 11.14 | Planning graph của spare tire tới $S_2$ | 429 | 11 §11.4 (mô tả + 4 mutex) |
| 11.15 | SATPLAN algorithm | 432 | 11 §11.5 (code block) |
| 11.16 | Sussman anomaly | 443 | 11 §Section map + Ngoại lệ (Exercise 11.11) |
| 11.17 | Shakey's world (4 phòng, cửa, switch) | 444 | 11 §facts (6 action) |

## D. Thuật toán / thủ tục có tên — kiểm kê

| Thuật toán | Chương | Dạng trong sách | Độ phức tạp / điều kiện | Nơi xử lý |
|---|---|---|---|---|
| Clark completion (4 bước) | 10 | Mã giả 4 bước + Figure 10.12 | Kích thước tuyến tính theo số clause; cho kết quả đúng chỉ khi thêm UNA | 10 §10.7 |
| Inheritance algorithm (semantic network) | 10 | Mô tả thủ tục (đi lên, dừng ở boxed link đầu tiên) | Đơn giản hơn theorem proving; default semantics "tự nhiên" | 10 §10.6 |
| JTMS retraction | 10 | Mô tả thủ tục | Thời gian phụ thuộc số câu suy ra **từ** $P$ | 10 §10.8 |
| ATMS labeling | 10 | Mô tả thủ tục | Biểu diễn **mọi** trạng thái; dùng cho explanation | 10 §10.8 |
| Ghi chú: truth maintenance | 10 | — | ≥ NP-hard | 10 §10.8 |
| POP (partial-order planning) | 11 | Search problem (initial/successor/goal/cost) | Complete nếu chọn đúng; mỗi bước 1 open precondition | 11 §11.3, skill 1 bước 11 |
| Regression predecessor computation | 11 | 2 gạch đầu dòng | Relevant + consistent; termination khi Init thoả | 11 §11.2 |
| Set-cover heuristic | 11 | Ví dụ $X,Y,Z$ | Set cover NP-hard; greedy trong $\log n$, không admissible | 11 §11.2 |
| Empty-delete-list heuristic | 11 | Mô tả | Đòi chạy planner trên bài nới lỏng; khá chính xác | 11 §11.2 |
| GRAPHPLAN | 11 | Figure 11.13 | Graph xây polynomial; extraction intractable (planning PSPACE-complete) | 11 §11.4, skill 1 bước 8 |
| EXTRACT-SOLUTION | 11 | Boolean CSP / search problem | Mỗi state: chọn conflict-free subset ở $A_{i-1}$ | 11 §11.4 |
| SATPLAN | 11 | Figure 11.15 | Lặp $T=0..T_{max}$; KB cỡ $T \times \lvert Act\rvert \times \lvert O\rvert^P$ | 11 §11.5, skill 1 bước 8 |
| Symbol splitting | 11 | Mô tả 3 split symbol | Giảm symbol xuống $T\times\lvert Act\rvert\times P\times\lvert O\rvert$; cấm parallel actions | 11 §11.5 |

## E. Ghi chú phủ nội dung

- **Không bỏ sót mục nào**: cả 9 mục của Ch.10 (10.1–10.9) và 7 mục của Ch.11 (11.1–11.7) đều có trong bảng A/B, kể cả Bibliographical notes và Exercises.
- **Hai mục trong brief không tồn tại trong nguồn**: (1) "bảng STRIPS cho bài toán mua sữa và chuối" — không có trong 2nd edition (ví dụ mua hàng duy nhất là Internet shopping §10.5); (2) "planning in the real world intro" — Ch.11 chỉ có phần giới thiệu nonclassical planning (trang 404) và các giới hạn (trang 409); toàn bộ "Planning in the Real World" là **Chapter 12**. Cả hai được nêu rõ trong mục "Ngoại lệ & cảnh báo" của topic 10 và topic 11, không được bịa nội dung.
- **Thuật ngữ "threat"**: sách dùng "conflict"; skill `build-classical-planner` dùng cả hai với ghi chú nguồn (topic 11 Ngoại lệ #26).
- **Thuật ngữ "ignore-delete-lists"**: sách dùng "empty-delete-list heuristic" (§11.2) và "delete lists ignored" (ghi chú lịch sử về UNPOP, trang 440); cả hai đều được nêu.
- **Hai cách viết tên PDDL** trong sách (trang 408 vs 438) đã được ghi nhận, không sửa.
- **Công thức event calculus bị OCR mất** (trang 364) được đánh dấu `[KHÔNG RÕ]` kèm diễn giải, không đoán công thức chính xác.
- **Giá laptop trong ví dụ wrapper** ($1449.00 trong text vs `$(449)` trong axiom) được đánh dấu là OCR mất chữ số.

---

## Coverage g6 — Bảng phủ nội dung (Chương 12 và Chương 13)

Every numbered section, every named figure, every named algorithm/pseudocode routine, every footnote of substance and every exercise block of the two assigned chapters, with the KB location that handles it. Paths are relative to this file. "Trang" is the PDF page (book page in parentheses; book page = PDF page − 29).

Legend for "Được xử lý ở": **C12** = [12_planning_real_world.md](topics/12_planning_real_world.md); **C13** = [13_uncertainty.md](topics/13_uncertainty.md); **SK-P** = [SKILL.md plan-under-uncertainty](../skill_set/plan-under-uncertainty/SKILL.md); **SK-B** = [SKILL.md apply-probability-and-bayes](../skill_set/apply-probability-and-bayes/SKILL.md); **GL** = [glossary_g6.md](_contrib/glossary_g6.md); **FA** = [facts_g6.md](_contrib/facts_g6.md).

## A. Chapter 12 — Planning and Acting in the Real World

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we see how more expressive representations…") + motivation | 446 | C12 opening | names the four real-world applications: Hubble scheduling, factories, military logistics |
| **12.1 Time, schedules, and resources** | 446–451 | C12 §12.1; **SK-P** Step 2 | why STRIPS/situation calculus cannot express duration or "when" |
| New term: JOB SHOP SCHEDULING | 446 | GL; C12 §12.1 | definition quoted verbatim |
| Figure 12.1 — two-car assembly problem (`Init`/`Goal`/3 actions) | 447 | C12 §12.1 (code block); FA | reproduced; E1→C1 duration conflict flagged |
| New term: `Duration(d)` as an effect | 447 | GL; C12 | Exercise 12.1a asks why it is an effect |
| Critical path method (CPM) + path + critical path | 447 | C12 §12.1; GL (4 rows); **SK-P** Step 2.4 | "two paths in Figure 12.2" |
| ES / LS / slack / schedule | 447–448 | C12 §12.1; GL (4 rows); FA | 85 min, 15-min slack, 0 slack on critical path |
| Figure 12.2 — partial-order solution + timeline with `[ES, LS]` | 448 | C12 §12.1 | grey rectangles = executable windows; unoccupied part = slack |
| ES/LS dynamic-programming definition | 448 | C12 §12.1 | **display formulas lost to text layer** — reconstructed as prose, flagged |
| Complexity `O(Nb)` of the critical path algorithm | 448–449 | C12 §12.1; FA | "the problem … is quite easy to solve" |
| **Scheduling with resource constraints** (subsection) | 449–451 | C12 §12.1; **SK-P** Step 2.5 | hoist example makes the 85-min schedule infeasible |
| Footnote 1 — consumable resources handled in the standard framework | 449 | C12 warnings; GL "consumable resource"; FA | points to Exercise 12.2 |
| New terms: RESOURCES, REUSABLE RESOURCE, `RESOURCE: R(k)` | 449 | GL (3 rows); C12; **SK-P** rule 3 | why an ordinary effect cannot model a reusable resource |
| New term: AGGREGATION (`Inspectors(2)` vs `Inspector(I1)`) | 449 | GL; C12; **SK-P** Step 2.3, rule 4 | 10 concurrent inspects vs 9 inspectors ⇒ 10! backtracking |
| Figure 12.3 — problem extended with 3 resources | 450 | C12 §12.1 | resource fields in all three actions |
| Figure 12.4 — optimal resource-constrained schedule | 450 | C12 §12.1; FA | **115** minutes; two schedules exist, the optimal one shown |
| NP-hardness of resource-constrained makespan | 449–450 | C12; FA; **SK-P** rule 2 | "often seen in practice as well as in theory" |
| 1963 challenge problem (10 machines, 10 jobs, 100 actions; unsolved 23 years) | 450 | C12; FA | Lawler et al., 1993 |
| Approaches: branch-and-bound, simulated annealing, tabu search, CSP | 450 | C12; FA; **SK-P** Step 2.5 | source points to Part II |
| New term: MINIMUM SLACK (heuristic) | 450–451 | GL; C12; **SK-P** Step 2.5 | mirrors most-constrained-variable; yields **130** not 115 |
| "Plan first, schedule later" vs integrated planning+scheduling | 451 | C12 §12.1; **SK-P** Step 2.6 | integrated = active research area (stated as such) |
| **12.2 Hierarchical task network planning** | 451–459 | C12 §12.2; **SK-P** Step 4 | printed heading absent from text layer; position derived from running head |
| New terms: HIERARCHICAL TASK NETWORK, ACTION DECOMPOSITION, PRIMITIVE ACTION | 451–452 | GL (3 rows); C12 | contractor-vs-landscaper example of "primitive" |
| Pure HTN vs hybrid POP+HTN; STRIPS action ⇒ decomposition (Ex. 12.6) | 452 | C12; GL "pure HTN planning"; **SK-P** Step 4.5 | every STRIPS description can become a decomposition |
| New term: PLAN LIBRARY + `Decompose(a, d)` | 452 | GL; C12 | methods extracted and instantiated |
| Figure 12.5 — `BuildHouse` decomposition | 453 | C12 §12.2 | figure text partly garbled; decomposition reproduced in C12 |
| Figure 12.6 — action descriptions + detailed decomposition | 453 | C12 (code block) | `STEPS`/`ORDERINGS`/`LINKS` structure preserved |
| New terms: EXTERNAL PRECONDITIONS, EXTERNAL EFFECTS (`Land`, `Money`; `House`, `¬Money`) | 452–453 | GL (2 rows); C12 | supplied by `Start` / read off `Finish` |
| New terms: PRIMARY EFFECT, SECONDARY EFFECT | 452 | GL (2 rows); C12 | only primary effects may achieve goals |
| Footnote 2 — bankruptcy example of an unexpected plan | 453 | C12 §12.2 | plan hidden by restricting goal achievement to primary effects |
| Correctness of a decomposition ("implements an action correctly") | 453 | GL; C12 | complete + consistent partial-order plan |
| Multiple decompositions; intersection rule for preconditions/effects | 454 | C12; **SK-P** rule 6 | high-level description is a **subset** of every implementation |
| New term: INTERNAL EFFECT (`Permit`, `¬Contract`) + hidden intervals | 454 | GL; C12 | price of information hiding |
| Footnote 3 — `Construction` negates `Permit` | 454 | C12; FA | "otherwise the same permit could be used to build many houses" |
| Modifying POP for decompositions — step 1 (replace action, subtask sharing) | 455 | C12 §12.2; **SK-P** Step 4.4 | "transplant surgery" with `Start`/`Finish` |
| New term: SUBTASK SHARING | 455 | GL; C12 | reuse an existing step that unifies |
| Figure 12.7 — decomposition inside an existing plan | 455 | C12 | `Money` becomes an open condition ⇒ add `GetLoan` |
| Modifying POP — step 2 (orderings must record their reason) | 455–456 | C12; **SK-P** Step 4.4, error 4 | `BuyLand` before `BuildHouse` ≠ before `HireBuilder` |
| Modifying POP — step 3 (re-attach causal links) | 456 | C12 | `BuyLand --Land--> GetPermit`; `PayBuilder --House--> Finish` |
| Footnote 4 — minor extra modifications for high-level conflict resolution | 456 | C12 | "interested reader can consult the papers" |
| Irresolvable conflicts resolvable after decomposition (Figure 12.8, Gift of the Magi) | 456–457 | C12 §12.2; **SK-P** Step 4.5, error 6 | complete HTN planner must forgo many pruning opportunities |
| **Discussion**: pure HTN is undecidable (recursive decompositions) | 456 | C12; GL; **SK-P** error 5; FA | "even though the underlying state space is finite" |
| Three ways out: ban recursion / bound length by `|states|` / hybrid | 456–457 | C12 §12.2; **SK-P** Step 4.5 | hybrid is decidable because POP alone decides existence |
| Cost function discounting decomposition-introduced actions | 457–458 | C12 | larger discount ⇒ more hierarchical solution |
| Subtask sharing: benefits, honeymoon example, `tan(x) − sin(x)` compiler example | 458 | C12 | Taylor coefficients **not recoverable**; flagged, not reconstructed |
| Complexity analysis `d^{(n−1)/(k−1)}` vs `O(bⁿ)` | 458 | C12 (table display); FA; **SK-P** Step 4.5 | "long macros usable across problems are extremely precious" |
| O-PLAN at Hitachi (350 products / 35 machines / 2000+ operations / 30 days / millions of steps) | 459 | C12; FA | the practical argument for HTN |
| Building the plan library by learning + generalization (Ch. 19) | 459 | C12 | "inconceivable that humans could be so competent without such a mechanism" |
| **12.3 Planning and acting in nondeterministic domains** | 459–461 | C12 §12.3; **SK-P** Step 3 | breaks the four classical assumptions |
| Incomplete vs incorrect information; dung-beetle analogy (p. 37) | 459–460 | C12; GL "uncertainty" (cross-ref C13) | "my model of the world is weak, but correct" |
| New terms: BOUNDED / UNBOUNDED INDETERMINACY | 459–460 | GL (2 rows); C12 | coin flip is the bounded example |
| Qualification problem link (Ch. 10) | 460 | C12; **SK-B** "when to use" | unbounded indeterminacy is closely related |
| Four planning methods (sensorless / conditional / replanning / continuous) | 460 | C12 (table); GL (4 rows); **SK-P** Step 3 table | the chapter's central taxonomy |
| New terms: SENSORLESS PLANNING, COERCION, CONDITIONAL PLANNING, SENSING ACTIONS, EXECUTION MONITORING AND REPLANNING, CONTINUOUS PLANNING | 460 | GL (6 rows) | each quoted |
| Paint example: chair and table of unknown colour, worked for all four agent types | 461 | C12 §12.3; **SK-P** Example B | includes the broad-spectrum-antibiotic analogy |
| Replanning agent vs conditional planner on **incorrect** action descriptions | 461 | C12; **SK-P** Example B | repaint the missed spot |
| Car spare tyres / airbags as physical conditional branches; when to branch | 461 | C12; **SK-P** Step 3 | Sahara vs supermarket |
| Explicit limit: no probability/cost trade-off here; Ch. 16 supplies it | 461 | C12; **SK-P** rule 11 | the escalation trigger |
| **12.4 Conditional planning** | 462–469 | C12 §12.4; **SK-P** Step 5 | — |
| **PDF 462 has no text layer** (opening of §12.4 + Equation (12.1)) | 462 | C12 warnings #1; FA | `[KHÔNG RÕ]`; not reconstructed |
| New term: conditional step (`<test>` is a Boolean function of state variables) | 463 | GL; C12 | example `if AtL ∧ CleanL then Right else Suck` |
| New term: GAMES AGAINST NATURE (analogy to two-player games) | 463 | GL; C12; **SK-P** Step 5.1 | minimax ancestry |
| Double Murphy vacuum world; Figure 12.9 game tree | 463 | C12 §12.4 | OR nodes = agent, AND/chance nodes = nature, bold solution |
| Solution definition (goal at every leaf / one action per state node / every outcome branch) | 463 | C12; **SK-P** Step 5.2, acceptance list | three-part criterion |
| **Algorithm: AND-OR-GRAPH-SEARCH** (Figure 12.10, `OR-SEARCH` + `AND-SEARCH`) | 464 | C12 (code block, OCR-cleaned); **SK-P** Step 5.3 | returns a conditional plan, not a move |
| New terms: AND node / OR node | 463 (Fig. 12.9 caption) | GL; C12 | "every outcome must be handled" |
| Cycle handling: state-on-path check; termination in any finite state space | 464 | C12 §12.4; **SK-P** Step 5.4 | does **not** check repeats on other paths (Exercise 12.15) |
| Test minimisation: single-variable if-then-else tests suffice when fully observable | 465 | C12; **SK-P** Step 5.6 | `[Left, if CleanL then [] else Suck]` |
| Triple Murphy world; no acyclic plan; Figure 12.11 | 465 | C12 §12.4 | Equation (12.1) reference unresolvable — see 462 |
| New terms: CYCLIC SOLUTION, LABEL | 465 | GL (2 rows); C12; **SK-P** Step 5.5 | `[L1: Left, if AtR then L1 else …]`; `while AtR do Left` |
| Warning: cyclic plans are potentially infinite loops | 465–466 | C12; **SK-P** Step 5.5, rule 5 | acceptance condition: goal at every leaf, leaf reachable from everywhere |
| **Conditional planning in partially observable environments** (subsection) | 466–469 | C12 §12.4 (sub); **SK-P** Step 5.7 | belief state = state set |
| Figure 12.12 — AND-OR graph over belief states A–D | 466 | C12 §12.4 | alternate double Murphy; local dirt sensing |
| Footnote 8 — belief-state concepts are in §3.6 | 466 | C12 | reading pointer |
| Footnote 9 — "parents with young children" aside | 466 | C12 | recorded, no knowledge content |
| Footnote 10 — branching is caused by **knowledge** outcomes, not physical outcomes | 466 | C12 §12.4 (block quote); **SK-P** Step 5.7 | important conceptual point |
| Three belief-state representations (state sets / logical sentences / knowledge propositions) | 466–468 | C12 §12.4; **SK-P** Step 5.7 | with the cost of each |
| Canonical form (ordered conjunction of literals; open-world assumption) + footnote 11 (BDD) | 468 | C12 | `AtL ∨ ¬CleanR` not representable |
| Footnote 12 — `K` notation also used for circuit-based agents (§7.7) | 468 | C12 | "knows whether" vs "knows that" |
| Counting: `3ⁿ` representable vs `2^(2ⁿ)` belief states; `O(2ⁿ)`-bit worst case | 468 | C12 §12.4; FA | compactness traded for expressiveness |
| New terms: AUTOMATIC SENSING, ACTIVE SENSING, SENSORY ACTIONS | 468 | GL (3 rows); C12 | `CheckDirt`, `CheckLocation` |
| Equation (12.2) — `Left` with knowledge effects (automatic sensing) | 468–469 | C12 (code block) | `when` conditions are **plain** propositions |
| Equation (12.3) — `CheckDirt` sensory action | 469 | C12 (code block) | four knowledge outcomes |
| Invariant: with active sensing, physical actions are deterministic on belief states | 469 | C12; **SK-P** Step 5.8 | only sensory actions branch |
| Complexity: conditional planning is **harder than NP** (all/some check) | 469 | C12; **SK-P** Step 5.9; FA | "the only way out" = ignore some contingencies |
| **12.5 Execution monitoring and replanning** | 470–474 | C12 §12.5; **SK-P** Step 6 | "Murphy's law" framing |
| New terms: ACTION MONITORING, PLAN MONITORING | 470 | GL (2 rows); C12 | simple/weak vs complex/effective |
| New term: REPLANNING AGENT | 470 | GL; C12 | call the planner again; usually repair rather than rebuild |
| Double Murphy replanning example (`[Left]` then `[Suck]`) | 470 | C12 §12.5 | monitoring turns a wrong plan into a recovery |
| Figure 12.13 — **Algorithm: REPLANNING-AGENT** | 471 | C12 (code block, OCR-cleaned); **SK-P** Step 6.2 | keeps both `plan` and `whole-plan` |
| New terms: REPAIR / CONTINUATION; Figure 12.14 schematic | 470–471 | GL (2 rows); C12 | choose `s` as close as possible to the current state |
| Painting example with full `Init`/`Goal`/`Paint`/`Open` | 472 | C12 (code block); **SK-P** Example B | missed green spot ⇒ empty repair, retry `Paint` |
| Plan–execute–replan loops instead of explicit loops | 472 | C12; **SK-P** Step 6.2 | behavioural consequence |
| Plan monitoring: preconditions of the whole remaining plan; too-small paint can | 472 | C12 §12.5; **SK-P** Step 6.1, error 10 | cuts off a doomed plan early |
| New term: SERENDIPITY (accidental success) + footnote 13 (dung beetle) | 473 | GL; C12 | check future points, not just the current one |
| Partial observability: undetectable failures, sensing actions needing plans, recursion | 473 | C12; **SK-P** Step 6.4 | "might never get around to doing anything" |
| Guarantee analysis: dead ends, "eventually", partial conditional plans | 473–474 | C12 §12.5; **SK-P** Step 6.3 | no guarantee under unbounded indeterminacy |
| Futile repairs (wrong hotel card key) + footnote 14 (sphex wasp) | 474 | C12; **SK-P** error 11 | randomise repairs |
| Learning as the other fix (Ch. 21) | 474 | C12 | corrected action descriptions |
| Three remaining shortcomings (no real time, unbounded deliberation, no new goals) | 474 | C12; **SK-P** Step 6.3 | motivates §12.6 |
| **12.6 Continuous planning** | 474–478 | C12 §12.6; **SK-P** Step 7 | "the grand plan of living its life" |
| New term: CONTINUOUS PLANNING AGENT | 474 | GL; C12 | persist indefinitely |
| Blocks-world `Move(x, y)` schema | 474 | C12 §12.6; FA (OCR row) | schema garbled in text layer — flagged |
| Figure 12.15 — state sequence (a)–(d) under interference and clumsiness | 475 | C12 §12.6 | external agent puts D on B; agent drops C on A |
| Figure 12.16 — initial plan (`Move(D,B)` before `Move(C,D)`) | 475 | C12 | `Clear(D)` must persist |
| Figure 12.17 — plan after unsupported links are dropped | 476 | C12 | two open preconditions, `On(D, y)` uninstantiated |
| New term: EXTENSION (extending a causal link) | 477 | GL; C12; **SK-P** Step 7.4 | supply a condition from an earlier step |
| New term: REDUNDANT STEP | 477 | GL; C12 | remove the step and its links |
| Figure 12.18 — redundant `Move(D,B)` dropped | 477 | C12 | — |
| Figure 12.19 — after a failed `Move(C,D)`: no actions, one open goal condition | 477 | C12 | — |
| Figure 12.20 — `Move(C,D)` re-added with new bindings | 478 | C12 | — |
| Figure 12.21 — goal satisfied from the updated `Start`; plan complete | 478 | C12 | then goals are dropped for new ones |
| New term: PLAN FLAW + the seven flaws | 477–478 | GL; C12 (table); **SK-P** Step 7.3 | the completeness of the flaw list is the substance here |
| **Algorithm: CONTINUOUS-POP-AGENT** (Figure 12.22) | 478 | C12 (code block); **SK-P** Step 7.2 | `EFFECTS[Start] ← UPDATE(...)`; `REMOVE-FLAW`; default `NoOp` |
| Problems this agent solves that replanning could not | 478 | C12; **SK-P** Step 7 | real time, serendipity, own goals, future-affecting events |
| **12.7 Multiagent planning** | 478–483 | C12 §12.7; **SK-P** Step 8 | nature is indifferent, agents are not |
| Footnote 15 — UK picnic aside | 478 | C12 | recorded, no knowledge content |
| **Cooperation: joint goals and plans** (subsection) + Figure 12.23 doubles tennis | 479–480 | C12 §12.7 (sub); **SK-P** Example D | `Agents(A,B)`; agent as an action parameter |
| New terms: MULTIAGENT PLANNING, JOINT PLAN | 478–479 | GL (2 rows) | — |
| Plan 1 / Plan 2 and why both are correct but jointly fatal | 480 | C12 §12.7 | collision or unreturned ball |
| New term: COORDINATION + common knowledge requirement | 480 | GL; C12; **SK-P** Step 8.2 | "existence of correct joint plans does not mean the goal will be achieved" |
| **Multibody planning** (subsection) | 480–481 | C12; **SK-P** Step 8.3 | central planner dictating to bodies |
| New terms: MULTIBODY PLANNING, SYNCHRONIZATION | 480 | GL (2 rows) | equal-duration, simultaneous actions assumption |
| New term: JOINT ACTION (with `NoOp`) | 481 | GL; C12 | `⟨NoOp(A), Hit(B, Ball)⟩` |
| Size argument: 10 actions × 5 agents = `10⁵` joint actions | 481 | C12; FA | why enumeration is rejected |
| New term: CONCURRENT ACTION LIST; prohibited vs required concurrency | 481–482 | GL; C12 (code blocks) | `¬Hit(B,Ball)` vs `Carry(B,cooler,…)` |
| Three differences from POP (`=`, `≼`, instantiate required, prohibited as constraints) | 482 | C12 §12.7; **SK-P** Step 8.3 | extension to HTN/partial observability declared out of scope |
| **Coordination mechanisms** (subsection) | 481–483 | C12; **SK-P** Step 8.4 | — |
| New terms: CONVENTION, SOCIAL LAWS | 481–482 | GL (2 rows) | "stick to your side" vs "one player always stays at the net" |
| Domain-specific vs domain-independent conventions (same algorithm / alphabetic first) | 482–483 | C12 §12.7 | cost vs robustness |
| Evolutionary conventions: social insects, language, boids (3 rules) | 483 | C12; GL "boids", "emergent behavior" | separation / cohesion / alignment |
| New term: PLAN RECOGNITION ("Mine!" / "Yours!") | 483 | GL; C12; **SK-P** Step 8.4 | one action can disambiguate the joint plan |
| New term: JOINT INTENTION + the `Feasible`/`CommonKnowledge` axiom schema | 483–484 | GL; C12 (formula) | designers vs deliberative agents |
| **Competition** (subsection) | 483→484 | C12; GL; **SK-P** Step 8.5 | four required capabilities; no joint-plan commitment |
| Conditional planning vs minimax for competition; open problem of minimax+POP/HTN | 483 | C12; FA | pointer to §17.6 game theory |
| **12.8 Summary** (9 bullets) | 483–484 | C12 §12.8 | printed order scrambled by the two-column layout; presented in logical order |
| Bibliographical and historical notes (planners, schedulers, systems, complexity results) | 484–487 | C12 (provenance list); FA §C (~70 rows) | every named system + year captured in FA |
| Exercises 12.1–12.21 | 488–490 | C12 (drawn on where relevant); FA | cited: 12.1, 12.2, 12.6, 12.15, 12.16; the rest not summarised |

## B. Chapter 13 — Uncertainty

| Mục/kỹ thuật trong nguồn | Trang | Được xử lý ở | Ghi chú |
|---|---|---|---|
| Chapter epigraph ("In which we see what an agent should do when not all is crystal clear") | 491 | C13 opening | — |
| **13.1 Acting under uncertainty** | 491–496 | C13 §13.1; **SK-B** "when to use" | epistemological commitment of logical agents |
| Wumpus-world motivation (two possible pit squares, must take a chance) | 491 | C13 §13.1 | — |
| Plan `A₉₀` airport example; the qualification problem resurfaces | 491 | C13 §13.1; **SK-B** rule 1 context | "as long as my car doesn't break down…" |
| Three attempted escapes (conditional planning / incorrect theory / probability) | 491–492 | C13 §13.1 | why none is adequate except probability |
| What "the right thing to do" means: expected performance measure | 492 | C13 §13.1 | depends on goal importance **and** likelihood |
| **Handling uncertain knowledge** (subsection) — toothache/cavity FOL rules | 492–493 | C13 §13.1 (sub) | six-step breakdown of the logical approach |
| New terms: LAZINESS, THEORETICAL IGNORANCE, PRACTICAL IGNORANCE | 492–493 | GL (3 rows); C13 (table) | the three reasons FOL fails |
| New term: DEGREE OF BELIEF / PROBABILITY THEORY; the 0.8 example | 493 | GL (2 rows); C13 | "80% of all situations indistinguishable from the current one" |
| Degree of belief vs degree of truth; fuzzy logic pointer (§14.7) | 493 | C13 (emphasis); **SK-B** rule 1; GL | "0.8 does not mean 80% true" |
| New term: EVIDENCE; ace-of-spades example (1/52 → 0 or 1) | 493 | GL; C13; FA | entailment analogy |
| Footnote 1 — probability changes ≠ world changes (mechanisms in Ch. 15) | 494 | C13 | — |
| Prior/unconditional vs posterior/conditional probability | 494 | C13; GL (2 rows) | "all probability statements must indicate the evidence" |
| **Uncertainty and rational decisions** (subsection) — `A₉₀`/`A₁₂₀`/`A₁₄₄₀` | 494–495 | C13 §13.1 (sub) | 95% is not automatically rational |
| New terms: PREFERENCES / OUTCOMES / UTILITY THEORY | 494 | GL (3 rows); C13 | utility of a state is agent-relative; jalapeño ice cream |
| New term: DECISION THEORY = probability + utility | 494 | GL; C13; **SK-B** | — |
| New term: principle of Maximum Expected Utility (MEU) | 495 | GL; C13 | "completely general principle" |
| **Design for a decision-theoretic agent** (subsection) + Figure 13.1 `DT-AGENT` | 495 | C13 (code block) | belief-state update → outcome probabilities → argmax expected utility |
| New term: BELIEF STATE (probabilistic sense) | 495 | GL; C13 | distinguish from the §12.4 sense (GL warning) |
| Chapter plan: Ch. 14 representation, 15 belief state, 16 utility, 17 complex decisions | 495 | C13 §13.1 | — |
| **Propositions** (subsection) — new term RANDOM VARIABLE | 496–497 | GL; C13 §13.1 (sub) | capitalisation convention; `P(a) = 1 − P(¬a)` lowercase usage |
| New term: DOMAIN; footnote 2 (tuple, not set, to allow ordering) | 496 | GL; C13 | ⟨true, false⟩ |
| New terms: BOOLEAN / DISCRETE / CONTINUOUS RANDOM VARIABLES | 496 | GL (3 rows); C13 | `cavity`, `¬cavity`; Weather domain; inequalities |
| **13.2 Basic probability notation** | 496–500 | C13 §13.2; **SK-B** Step 1 | — |
| New term: ATOMIC EVENT; footnote 3 (sample point as primitive) | 497 | GL; C13 | four atomic events for two Booleans |
| Four properties of atomic events (mutually exclusive, exhaustive, decide every proposition, proposition = disjunction) | 497–498 | C13 §13.2; **SK-B** Step 2 | Exercise 13.4 asks for proofs |
| New term: PRIOR / UNCONDITIONAL PROBABILITY (`P(cavity) = 0.1`) | 497 | GL; C13 | "can be used only when there is no other information" |
| New terms: PROBABILITY DISTRIBUTION (`P(Weather) = ⟨0.7,0.2,0.08,0.02⟩`) | 498 | GL; C13; FA | vector notation |
| New terms: JOINT / FULL JOINT PROBABILITY DISTRIBUTION (4×2 table; 2×2×4 = 16 entries) | 498 | GL (2 rows); C13; **SK-B** Step 3.1 | "any probabilistic query can be answered" |
| Footnote 4 — notation rule: distribution covers all values of capitalised variables | 498 | C13 | `P(Weather, cavity)` is a 4-vector |
| New term: PROBABILITY DENSITY FUNCTION; Berkeley temperature example | 499 | GL; C13; FA | `0.125/°C`; lim definition; units |
| New terms: CONDITIONAL / POSTERIOR PROBABILITY; `P(cavity | toothache) = 0.8` | 499 | GL; C13 | prior as the special case `P(cavity | {})` |
| Equation (13.1) — definition of conditional probability | 499 | C13; **SK-B** Step 4.1 | **display formula lost** — reconstructed from the product rule and later re-citations |
| New term: PRODUCT RULE (`P(a ∧ b) = P(a|b)P(b)`, both directions, distribution form) | 499 | GL; C13; **SK-B** Step 4.2 | "not a matrix multiplication of the tables" |
| Footnote 5 — `|` has the lowest precedence | 500 | C13; **SK-B** rule 5 | `P(a ∧ b | c ∨ d)` |
| Warning: conditional probability is **not** uncertain implication | 500 | C13; **SK-B** rule 3, error 3 | two reasons; `P(cavity | toothache ∧ cavity) = 1.0` |
| **13.3 The axioms of probability** | 500–504 | C13 §13.3; **SK-B** Step 3.2 | — |
| Axioms 1–3 (bounds; true = 1, false = 0; disjunction) | 500 | C13; **SK-B** Step 3.2, rule 4 | **display formulas lost** — reconstructed and justified |
| New term: KOLMOGOROV'S AXIOMS | 500 | GL; C13 | — |
| Box: frequentist / objectivist / subjectivist interpretations | 501–502 | C13 (own subsection); GL (4 rows) | reference class problem |
| Reference class problem (weight to the gram, mother's maiden name) | 501–502 | C13; GL | "vexing problem in the philosophy of science" |
| New term: PRINCIPLE OF INDIFFERENCE (Laplace 1816; Keynes 1921) | 502 | GL; C13; FA | — |
| Inductive logic: Carnap's programme and its limits | 502 | C13; GL; FA | "no unique inductive logic exists" |
| **Using the axioms of probability** (subsection) — derivation of `P(¬a) = 1 − P(a)` | 502 | C13 §13.3 (sub); **SK-B** Step 3.2 | four-line derivation reproduced |
| Sum-to-1 for a single variable and for any joint (megavariable argument) | 502–503 | C13; **SK-B** Step 3.2 | footnote 6: integral for continuous variables |
| Equation (13.2) — `P(a) = Σ_{e ∈ e(a)} P(e)` | 503 | C13; **SK-B** Step 2.3 | the computational basis of §13.4 |
| **Why the axioms of probability are reasonable** (subsection) — de Finetti's betting argument | 502–504 | C13 §13.3; **SK-B** rule 4 | 1931; incoherent beliefs ⇒ guaranteed loss |
| Equation (13.3) — the inconsistent belief set `0.4 / 0.3 / 0.8` | 503 | C13; FA | **display formula lost**; recovered from Figure 13.2 |
| Figure 13.2 — the three bets that lose in every outcome | 503 | C13 (table); FA ⚠ | column sums −11/−1/−1/−1; explained |
| Footnote 7 — small stakes / Savage 1954 | 503 | C13 | objection and answer |
| "Refusing to bet is like refusing to allow time to pass" | 503 | C13; **SK-B** rule 4 | the argument's crux |
| Cox (1946) and Carnap (1950) arguments; practical success as the real converter | 504 | C13; FA | — |
| **13.4 Inference using full joint distributions** | 504–506 | C13 §13.4; **SK-B** Step 4 | "the full joint distribution as the knowledge base" |
| Figure 13.3 — full joint table for Toothache/Cavity/Catch | 504 | C13 (table); FA (8 cells); **SK-B** Example B | one cell OCR-damaged; corrected and proved |
| `P(cavity ∨ toothache) = 0.28` by summing six cells | 504 | C13; FA | — |
| New terms: MARGINAL PROBABILITY, MARGINALIZATION (summing out) | 504 | GL (2 rows); C13; **SK-B** Step 4.4 | footnote 8: actuaries' margins |
| Equation (13.4) — marginalisation rule | 504 | C13; **SK-B** Step 4.4 | — |
| New term: CONDITIONING + Equation (13.5) | 505 | GL; C13; **SK-B** Step 4.4 | — |
| `P(cavity | toothache) = 0.6` and `P(¬cavity | toothache) = 0.4` | 505 | C13; FA | both shown with their sums |
| New term: NORMALIZATION constant `α` (= 1/P(e)) | 505 | GL; C13; **SK-B** Step 4.3, rule 6 | `α(0.12, 0.08) = ⟨0.6, 0.4⟩` |
| Equation (13.6) — the general query `P(X|e) = α Σ_y P(X,e,y)` | 505–506 | C13; **SK-B** Step 4.3 | `X`/`E`/`Y` naming |
| **Algorithm: ENUMERATE-JOINT-ASK** (Figure 13.4) + `ENUMERATE-JOINT` | 506 | C13 (code block, OCR-cleaned); **SK-B** Step 4.6 | complete but `O(2ⁿ)` |
| Why the tabular full joint is not a practical tool (thousands of variables; no data for each cell) | 506 | C13; **SK-B** rule 10 | "theoretical foundation on which more effective approaches may be built" |
| **13.5 Independence** — the Weather extension (32 entries = 4 editions of 8) | 506–507 | C13 §13.5; FA | product rule derivation |
| Equation (13.7) — `P(Weather | toothache, catch, cavity) = P(Weather)` | 507 | C13 | "unless one is in the deity business" |
| New term: INDEPENDENCE (marginal / absolute) + Equation (13.8), three equivalent forms | 507 | GL; C13; **SK-B** Step 3.3 | Exercise 13.7 asks for equivalence proof |
| Figure 13.5 — two factorisations (weather; independent coin flips) | 507 | C13 | — |
| Boundary of independence assertions (any indirect connection breaks it; subsets can still be large) | 508 | C13; **SK-B** Step 3.4 | motivates §13.6 |
| **13.6 Bayes' rule and its use** | 508–511 | C13 §13.6; **SK-B** Step 5 | — |
| Equation (13.9) — Bayes' rule + multi-valued form | 508 | C13; **SK-B** Step 5.1 | "underlies all modern AI systems for probabilistic inference" |
| Equation (13.10) — conditionalised on background evidence `e` | 508 | C13; **SK-B** Step 5.1 | Exercise 13.9 asks for the proof |
| Footnote 9 — Strunk & White on "Bayes's" vs "Bayes'" | 508 | C13 | recorded |
| **Applying Bayes' rule: the simple case** (subsection) — meningitis | 509–510 | C13 §13.6 (sub); **SK-B** Example A | `P(m|s) = 1/5000`; OCR digits corrected with proof |
| Equation (13.11) — `P(Y|X) = αP(X|Y)P(Y)` | 509 | C13; **SK-B** Step 5.1 | avoids estimating `P(e)` |
| Why causal knowledge is robust and diagnostic knowledge is fragile | 509–510 | C13; **SK-B** Step 5.5, rule 9 | the epidemic argument |
| **Using Bayes' rule: combining evidence** (subsection) | 510–511 | C13 §13.6 (sub); **SK-B** Step 6 | — |
| `α⟨0.108, 0.016⟩ ≈ ⟨0.871, 0.129⟩` read straight off the table | 510 | C13; FA | — |
| Equation (13.12) — the conjunction reformulation and its `2ⁿ` cost | 510 | C13; **SK-B** Step 6.2, error 8 | "what first led researchers away from probability theory" |
| New term: CONDITIONAL INDEPENDENCE + Equations (13.13)/(13.14) | 510–511 | GL; C13; **SK-B** Step 6.3 | stronger than per-value independence |
| Footnote 10 — patient and dentist are distinct individuals | 511 | C13 | — |
| Decomposition of the joint; 7 → 5 independent numbers; `O(n)` vs `O(2ⁿ)` | 511 | C13; FA; **SK-B** Step 6.4, rule 10 | "one of the most important developments in the recent history of AI" |
| New term: SEPARATION (`Cavity` separates `Toothache` and `Catch`) | 511 | GL; C13 | common-cause pattern |
| New terms: NAIVE BAYES MODEL / IDIOT BAYES; the product formula | 511 | GL (2 rows); C13; **SK-B** Step 6.5, rule 7 | "works surprisingly well even when the assumption is false" |
| Learning naive Bayes distributions (Ch. 20) | 511 | C13 | — |
| **13.7 The Wumpus World Revisited** | 512–515 | C13 §13.7; **SK-B** Example C; **SK-P** context | — |
| Figure 13.6 — stuck after breezes in `[1,2]` and `[2,1]`; Known/Fringe/Other partition | 512–513 | C13 §13.7 | logical agent can conclude nothing |
| Variables `P_{ij}`, `B_{ij}` (breeze variables only for observed squares) | 512 | C13 §13.7 | — |
| Full joint factorisation + Equation (13.15) `∏ P(P_{ij})`; `0.2ⁿ × 0.8^{16−n}` | 513 | C13; FA | — |
| Evidence encoding `b = ¬b₁,₁ ∧ b₁,₂ ∧ b₂,₁`, `known = ¬p₁,₁ ∧ ¬p₁,₂ ∧ ¬p₂,₁` | 513 | C13 | — |
| Naive summation: 12 unknown squares ⇒ `2¹² = 4096` terms | 513 | C13; FA; **SK-B** Step 8.1 | — |
| Fringe/Other partition and the conditional-independence manipulation | 513–514 | C13 §13.7 (four-line derivation); **SK-B** Step 8.2 | "a small matter of algebra" |
| Figure 13.7 — consistent fringe models and their priors | 514 | C13; FA | 3 models with `P₁,₃ = true`, 2 with false |
| `P(P₁,₃|known,b) = ⟨0.31, 0.69⟩`; `P(P₂,₂|known,b) ≈ 0.86` | 514 | C13; FA; **SK-B** Example C | "The wumpus agent should definitely avoid [2,2]!" |
| Conclusion: formulation + simple algorithms; efficiency from independence | 515 | C13; **SK-P** rule 11 | pointer to Ch. 14 |
| **13.8 Summary** (11 bullets) | 515–516 | C13 §13.8 | — |
| Bibliographical and historical notes (probability history, Bayesian AI) | 516–517 | C13 (provenance); FA §E (~40 rows) | Cardano → Pascal/Fermat → Huygens → Bayes → Kolmogorov → de Finetti/Cox/Savage |
| Exercises 13.1–13.19 | 518–520 | C13 (cited where relevant); FA | cited: 13.2, 13.4, 13.7, 13.18; the rest not summarised |

## C. Cross-source coverage (what this group feeds downstream)

| Hạng mục | Trạng thái | Nơi nhận |
|---|---|---|
| Every NEW TERM of Ch. 12 and Ch. 13 | covered, quoted | [glossary_g6.md](_contrib/glossary_g6.md) — **116 rows** (72 for Ch. 12, 44 for Ch. 13) |
| Every number, duration, makespan, complexity result, year and proper name | covered | [facts_g6.md](_contrib/facts_g6.md) — **6 tables, ~190 data rows** (A scheduling, B HTN/complexity, C systems/planners, D probability numbers, E history, F corrections) |
| Time/resource scheduling + regime selection + monitoring + multiagent choice | operationalised as a 9-step procedure with a decision table | [SKILL.md plan-under-uncertainty](../skill_set/plan-under-uncertainty/SKILL.md) |
| Probability modelling, normalisation, Bayes' rule, conditional independence | operationalised as a 9-step procedure with 4 worked examples | [SKILL.md apply-probability-and-bayes](../skill_set/apply-probability-and-bayes/SKILL.md) |
| Pseudocode (5 routines: `AND-OR-GRAPH-SEARCH`, `REPLANNING-AGENT`, `CONTINUOUS-POP-AGENT`, `ENUMERATE-JOINT-ASK`, `DT-AGENT`) | reproduced in code blocks, OCR-cleaned | C12, C13; skills Step 5.3 / 6.2 / 7.2 / 4.6 |
| Named algorithms without pseudocode (CPM, MINIMUM SLACK, HTN refinement, multibody POP) | procedures described step by step | C12 §12.1–12.2, §12.7; **SK-P** Steps 2, 4, 8 |
| Figures that are diagrams (12.2, 12.5, 12.7–12.9, 12.11–12.12, 12.14–12.21, 13.2, 13.5–13.7) | caption + surrounding prose captured; pixel content not extractable | C12/C13 warnings |
| Tables/figure-text reproduced as markdown tables (13.3 joint table, 13.2 betting table, 12.22 seven flaws, 12.1/12.3 action schemas) | reproduced | C12, C13 |
| Footnotes (Ch. 12: 15 footnotes; Ch. 13: 10 footnotes) | substantive ones placed at their point of use; the two jokes recorded as such | C12 §"Nguồn gốc"; C13 §"Nguồn gốc" |
| PDF 462 (book 433) — no text layer | not recoverable | C12 warnings #1; FA §F |
| Every display equation in Chapter 13 | lost from the text layer; reconstructed with per-formula justification | C13 warnings #1–#3, #7; **SK-B** Provenance |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **One page of Chapter 12 has no text layer at all** (PDF 462 = book 433). It contains the opening of §12.4 and **Equation (12.1)**. Nothing on that page was invented; both topic and facts files mark the gap.
- **All display equations of Chapter 13 were images**, so the text layer lost them. Each formula in C13 is the book's formula, but recovered from the surrounding sentence, the equation numbers the book re-cites, or the arithmetic the book performs — the reasoning is written out at each of the four affected places. A reader checking against a paper copy should verify Eq. (13.1) and axioms 1–3 first.
- **Five OCR defects were resolved with arithmetic proof** rather than guesswork: E1→C1 = 30 min (85 = 60+15+10 and 85−70 = 15); `¬toothache ∧ ¬catch ∧ cavity` = 0.008 (row sums to 0.2); `P(m) = 1/50 000` and `P(s) = 1/20` (must give 1/5000); de Finetti column sums (−11, −1, −1, −1). Each is tabulated in [facts_g6.md](_contrib/facts_g6.md) §F with its justification.
- **Three items were deliberately NOT reconstructed**: Austin Tate's PhD thesis year ("197%"), the Taylor-series coefficients for `sin`/`tan`, and the blocks-world `Move(x, y)` schema. Only the prose meaning is asserted.
- **The Chapter 12 summary bullets appear out of order** in the extract because of the two-column layout; C12 presents them in logical order and says so.
- **Exercises are indexed, not solved.** Values that appear only inside exercises (poker hands, 1-in-10,000 disease, fake coin, Athens taxi, three prisoners) are excluded from the facts file as they are posed as problems, not stated as results.
- **Chapters 11 and 14 are outside this assignment**; they appear only as cross-references. Their topic files are produced by other groups, so links to them may be unresolved until those files exist.
- **"Bản đồ tiết mục" page ranges** were verified against running heads, not guessed: e.g. "Section 12.4. Conditional Planning 435" on PDF 464, "Section 12.7. MultiAgent Planning 454" on PDF 483, "Section 13.4. Inference Using Full Joint Distributions 475" on PDF 504.

## Nguồn gốc (Provenance)

- Chapter 12: `knowledge_base/raw/book/chapters/12_planning_real_world.md`, PDF 446–490 (book p.417–461).
- Chapter 13: `knowledge_base/raw/book/chapters/13_uncertainty.md`, PDF 491–520 (book p.462–491).
- Book page = PDF page − 29, as stated in both raw files' front matter and in the task brief.
- Section boundaries cross-checked against the running heads printed at the top of each PDF page and against the figure numbering.

## Chủ đề liên quan (Related)

- [12_planning_real_world.md](topics/12_planning_real_world.md)
- [13_uncertainty.md](topics/13_uncertainty.md)
- [glossary_g6.md](_contrib/glossary_g6.md)
- [facts_g6.md](_contrib/facts_g6.md)
- [Skill: plan-under-uncertainty](../skill_set/plan-under-uncertainty/SKILL.md)
- [Skill: apply-probability-and-bayes](../skill_set/apply-probability-and-bayes/SKILL.md)

---

# Coverage — bổ sung cho chương 14–29

> Phần này **sinh tự động** từ bảng `## Bản đồ tiết mục (Section map)` của từng topic chương 14–29. Mỗi dòng trong Section map = một mục của sách; cột "Trang PDF" cho biết vị trí. Cột "Được xử lý ở" mặc định là chính topic đó (mỗi mục con đều có khối `###`/`####` tương ứng).

| Chương | Mục | Tiêu đề | Trang PDF | Được xử lý ở |
|---|---|---|---|---|
| `14_probabilistic_reasoning` | 14.1 | Representing Knowledge in an Uncertain Domain | 522 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.2 | The Semantics of Bayesian Networks | 524 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.2.1 | Representing the full joint distribution | 524 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.2.2 | A method for constructing Bayesian networks | 525 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.2.3 | Compactness and node ordering | 525 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.2.4 | Conditional independence relations in Bayesian networks | 528 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.3 | Efficient Representation of Conditional Distributions | 529 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.3.1 | Bayesian nets with continuous variables | 530 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.4 | Exact Inference in Bayesian Networks | 533 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.4.1 | Inference by enumeration | 533 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.4.2 | The variable elimination algorithm | 536 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.4.3 | The complexity of exact inference | 538 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.4.4 | Clustering algorithms | 539 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5 | Approximate Inference in Bayesian Networks | 540 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.1 | Direct sampling methods | 540 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.2 | Rejection sampling in Bayesian networks | 541 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.3 | Likelihood weighting | 543 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.4 | Inference by Markov chain simulation | 545 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.5 | The MCMC algorithm | 545 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.5.6 | Why MCMC works | 546 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.6 | Extending Probability to First-Order Representations | 548 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.7 | Other Approaches to Uncertain Reasoning | 552 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.7.1 | Rule-based methods for uncertain reasoning | 553 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.7.2 | Representing ignorance: Dempster-Shafer theory | 554 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.7.3 | Representing vagueness: Fuzzy sets and fuzzy logic | 555 | `topics/14_probabilistic_reasoning.md` |
| `14_probabilistic_reasoning` | 14.8 | Summary | 557 | `topics/14_probabilistic_reasoning.md` |
| `15_probabilistic_reasoning_over_time` | **15.1** | Time and Uncertainty | 566–570 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.1 sub | States and observations | 567–568 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.1 sub | Stationary processes and the Markov assumption | 568–570 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.2** | Inference in Temporal Models | 570–578 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.2 sub | The four inference tasks | 570–571 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.2 sub | Filtering and prediction | 571–573 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.2 sub | Smoothing | 573–576 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.2 sub | Finding the most likely sequence | 576–578 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.3** | Hidden Markov Models | 578–581 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.3 sub | Simplified matrix algorithms | 578–581 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.4** | Kalman Filters | 580–588 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.4 sub | Updating Gaussian distributions | 582–583 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.4 sub | A simple one-dimensional example | 583–585 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.4 sub | The general case | 585–586 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.4 sub | Applicability of Kalman filtering | 586–588 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.5** | Dynamic Bayesian Networks | 588–597 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.5 sub | Constructing DBNs | 589–592 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.5 sub | Exact inference in DBNs | 592–594 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.5 sub | Approximate inference in DBNs | 594–597 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.6** | Speech Recognition | 597–607 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.6 sub | Speech sounds | 599–601 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.6 sub | Words | 601–603 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.6 sub | Sentences | 603–605 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | 15.6 sub | Building a speech recognizer | 605–607 | `topics/15_probabilistic_reasoning_over_time.md` |
| `15_probabilistic_reasoning_over_time` | **15.7** | Summary | 607–609 | `topics/15_probabilistic_reasoning_over_time.md` |
| `16_making_simple_decisions` | **16.1** | Combining Beliefs and Desires under Uncertainty | 613–616 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.2** | The Basis of Utility Theory | 616–618 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.2 (sub) | Constraints on rational preferences | 616–617 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.2 (sub) | And then there was Utility | 617–618 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.3** | Utility Functions | 618–622 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.3 (sub) | The utility of money | 618–620 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.3 (sub) | Utility scales and utility assessment | 620–622 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.3 (box) | Human judgment and fallibility | 621 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.4** | Multiattribute Utility Functions | 622–626 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.4 (sub) | Dominance | 623–625 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.4 (sub) | Preference structure and multiattribute utility | 625 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.4 (sub) | Preferences without uncertainty | 625–626 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.4 (sub) | Preferences with uncertainty | 626 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.5** | Decision Networks | 626–629 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.5 (sub) | Representing a decision problem with a decision network | 627–628 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.5 (sub) | Evaluating decision networks | 628–629 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.6** | The Value of Information | 629–633 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.6 (sub) | A simple example | 629–630 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.6 (sub) | A general formula | 630–631 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.6 (sub) | Properties of the value of information | 631–632 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.6 (sub) | Implementing an information-gathering agent | 632–633 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | 16.6 (sub) | Decision analysis | 633 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.7** | Decision-Theoretic Expert Systems | 633–635 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | **16.8** | Summary | 635–636 | `topics/16_making_simple_decisions.md` |
| `16_making_simple_decisions` | — | Bibliographical notes; Exercises | 636–641 | `topics/16_making_simple_decisions.md` |
| `17_making_complex_decisions` | **17.1** | Sequential Decision Problems | 642–647 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | 17.1 (sub) | An example | 642–644 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | 17.1 (sub) | Optimality in sequential decision problems | 645–647 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.2** | Value Iteration | 647–653 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | 17.2 (sub) | Utilities of states | 648–649 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | 17.2 (sub) | The value iteration algorithm | 649–650 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | 17.2 (sub) | Convergence of value iteration | 650–653 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.3** | Policy Iteration | 653–654 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.4** | Partially Observable MDPs | 654–658 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.5** | Decision-Theoretic Agents | 658–660 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.6** | Decisions with Multiple Agents: Game Theory | 660–669 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.7** | Mechanism Design | 669–672 | `topics/17_making_complex_decisions.md` |
| `17_making_complex_decisions` | **17.8** | Summary | 672–677 | `topics/17_making_complex_decisions.md` |
| `18_learning_from_observations` | 18.1 | Introduction | 678 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.2 | Inductive Learning | 679 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3 | Learning Decision Trees | 682 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.1 | Decision trees as performance elements | 682 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.2 | Expressiveness of decision trees | 684 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.3 | Inducing decision trees from examples | 684 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.4 | Choosing attribute tests | 688 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.5 | Assessing the performance of the learning algorithm | 689 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.6 | Noise and overfitting | 690 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.3.7 | Broadening the applicability of decision trees | 692 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.4 | Ensemble Learning | 693 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.5 | Why Learning Works: Computational Learning Theory | 697 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.5.1 | How many examples are needed? | 698 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.5.2 | Learning decision lists | 699 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.5.3 | Discussion | 701 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | 18.6 | Summary | 702 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | — | Bibliographical and Historical Notes | 703 | `topics/18_learning_from_observations.md` |
| `18_learning_from_observations` | — | Exercises | 705 | `topics/18_learning_from_observations.md` |
| `19_knowledge_in_learning` | 19 | Knowledge in Learning (intro) | 707 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.1 | A Logical Formulation of Learning | 708 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.1.1 | Examples and hypotheses | 707 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.1.2 | Current-best-hypothesis search | 709 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.1.3 | Least-commitment search | 712 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.2 | Knowledge in Learning | 716 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.2.1 | Some simple examples | 716 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.2.2 | Some general schemes | 717 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.3 | Explanation-Based Learning | 719 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.3.1 | Extracting general rules from examples | 720 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.3.2 | Improving efficiency | 722 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.4 | Learning Using Relevance Information | 723 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.4.1 | Determining the hypothesis space | 724 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.4.2 | Learning and using relevance information | 724 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.5 | Inductive Logic Programming | 726 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.5.1 | An example | 728 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.5.2 | Top-down inductive learning methods | 730 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.5.3 | Inductive learning with inverse deduction | 732 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.5.4 | Making discoveries with inductive logic programming | 734 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | 19.6 | Summary | 736 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | — | Bibliographical and historical notes | 737 | `topics/19_knowledge_in_learning.md` |
| `19_knowledge_in_learning` | — | Exercises | 739 | `topics/19_knowledge_in_learning.md` |
| `20_statistical_learning` | 20.1 | Statistical Learning | 741–744 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2 | Learning with Complete Data | 745 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2.1 | Maximum-likelihood parameter learning: Discrete models | 745–747 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2.2 | Naive Bayes models | 747–748 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2.3 | Maximum-likelihood parameter learning: Continuous models | 748–749 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2.4 | Bayesian parameter learning | 749–751 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.2.5 | Learning Bayes net structures | 751–753 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3 | Learning with Hidden Variables: The EM Algorithm | 753–754 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3.1 | Unsupervised clustering: Learning mixtures of Gaussians | 754–756 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3.2 | Learning Bayesian networks with hidden variables | 756–759 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3.3 | Learning hidden Markov models | 759–760 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3.4 | The general form of the EM algorithm | 760–761 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.3.5 | Learning Bayes net structures with hidden variables | 761–762 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.4 | Instance-Based Learning | 762–763 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.4.1 | Nearest-neighbor models | 762–764 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.4.2 | Kernel models | 764–765 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5 | Neural Networks | 765–766 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5.1 | Units in neural networks | 766–767 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5.2 | Network structures | 767–768 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5.3 | Single layer feed-forward neural networks (perceptrons) | 769–772 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5.4 | Multilayer feed-forward neural networks | 773–776 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.5.5 | Learning neural network structures | 777 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.6 | Kernel Machines | 778–780 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.7 | Case Study: Handwritten Digit Recognition | 780–783 | `topics/20_statistical_learning.md` |
| `20_statistical_learning` | 20.8 | Summary | 783–791 | `topics/20_statistical_learning.md` |
| `21_reinforcement_learning` | 21 | Reinforcement Learning | 792 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.1** | Introduction | 792–793 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.2** | Passive Reinforcement Learning | 794 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.2.1 | Direct utility estimation | 795 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.2.2 | Adaptive dynamic programming | 796 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.2.3 | Temporal difference learning | 796–800 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.3** | Active Reinforcement Learning | 800 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.3.1 | Exploration | 800–803 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.3 (box) | Exploration and bandits | 802 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.3.2 | Learning an Action-Value Function | 804–806 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.4** | Generalization in Reinforcement Learning | 806–809 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.4.1 | Applications to game-playing | 809 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | 21.4.2 | Application to robot control | 809–810 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.5** | Policy Search | 810–813 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | **21.6** | Summary | 813–814 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | — | Bibliographical and historical notes | 814–817 | `topics/21_reinforcement_learning.md` |
| `21_reinforcement_learning` | — | Exercises | 817–818 | `topics/21_reinforcement_learning.md` |
| `22_communication` | **22.1** | Communication as Action | 819 | `topics/22_communication.md` |
| `22_communication` | 22.1.1 | Fundamentals of language | 820 | `topics/22_communication.md` |
| `22_communication` | 22.1.2 | The component steps of communication | 821 | `topics/22_communication.md` |
| `22_communication` | **22.2** | A Formal Grammar for a Fragment of English | 824 | `topics/22_communication.md` |
| `22_communication` | 22.2.1 | The Lexicon of $\mathcal{E}_0$ | 824 | `topics/22_communication.md` |
| `22_communication` | 22.2.2 | The Grammar of $\mathcal{E}_0$ | 825 | `topics/22_communication.md` |
| `22_communication` | **22.3** | Syntactic Analysis (Parsing) | 827 | `topics/22_communication.md` |
| `22_communication` | 22.3.1 | Efficient parsing | 829 | `topics/22_communication.md` |
| `22_communication` | **22.4** | Augmented Grammars | 835 | `topics/22_communication.md` |
| `22_communication` | 22.4.1 | Verb subcategorization | 837 | `topics/22_communication.md` |
| `22_communication` | 22.4.2 | Generative capacity of augmented grammars | 838 | `topics/22_communication.md` |
| `22_communication` | **22.5** | Semantic Interpretation | 839 | `topics/22_communication.md` |
| `22_communication` | 22.5.1 | The semantics of an English fragment | 840 | `topics/22_communication.md` |
| `22_communication` | 22.5.2 | Time and tense | 841 | `topics/22_communication.md` |
| `22_communication` | 22.5.3 | Quantification | 842 | `topics/22_communication.md` |
| `22_communication` | 22.5.4 | Pragmatic Interpretation | 844 | `topics/22_communication.md` |
| `22_communication` | 22.5.5 | Language generation with DCGs | 846 | `topics/22_communication.md` |
| `22_communication` | **22.6** | Ambiguity and Disambiguation | 847 | `topics/22_communication.md` |
| `22_communication` | 22.6.1 | Disambiguation | 849 | `topics/22_communication.md` |
| `22_communication` | **22.7** | Discourse Understanding | 850 | `topics/22_communication.md` |
| `22_communication` | 22.7.1 | Reference resolution | 850 | `topics/22_communication.md` |
| `22_communication` | 22.7.2 | The structure of coherent discourse | 851 | `topics/22_communication.md` |
| `22_communication` | **22.8** | Grammar Induction | 853 | `topics/22_communication.md` |
| `22_communication` | **22.9** | Summary | 855 | `topics/22_communication.md` |
| `22_communication` | — | Bibliographical and historical notes | 856 | `topics/22_communication.md` |
| `22_communication` | — | Exercises | 860 | `topics/22_communication.md` |
| `23_probabilistic_language_processing` | 23 | Probabilistic Language Processing | 863 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | **23.1** | Language models | 863–865 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1a | Unigram/bigram/trigram | 863–864 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1b | Smoothing | 864 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1c | Perplexity | 864–865 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1d | Segmentation | 865–866 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1e | Probabilistic CFGs | 865–867 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | — | Probabilistic parsing (CYK) | 866–868 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1f | Learning PCFG probabilities | 868 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.1g | Learning rule structure | 869 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | **23.2** | Information Retrieval | 869–871 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2a | Boolean keyword model | 870 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2b | Language modeling | 870–871 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2c | Bag of words | 871–872 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2d | Evaluating IR | 872–873 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2e | Refinements | 873 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2f | Presentation | 874–875 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.2g | Implementation | 875–877 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | **23.3** | Information Extraction | 877 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.3a | Attribute-based, regexes | 877–878 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.3b | Relational, FASTUS | 878–879 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | **23.4** | Machine Translation | 879–882 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.4a | Architectures | 881–882 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.4b | Statistical MT | 882–884 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.4c | IBM Model 3 | 884–885 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | 23.4d | Learning MT | 885–886 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | **23.5** | Summary | 886–887 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | — | Bibliographical notes | 887–890 | `topics/23_probabilistic_language_processing.md` |
| `23_probabilistic_language_processing` | — | Exercises | 889–891 | `topics/23_probabilistic_language_processing.md` |
| `24_perception` | Mở đầu | Perception and sensors | 892–893 | `topics/24_perception.md` |
| `24_perception` | 24.2 | Image Formation | 894–898 | `topics/24_perception.md` |
| `24_perception` | 24.2 ▸ | Images without lenses: the pinhole camera | 894–895 | `topics/24_perception.md` |
| `24_perception` | 24.2 ▸ | Lens systems | 895–896 | `topics/24_perception.md` |
| `24_perception` | 24.2 ▸ | Light: photometry | 896–897 | `topics/24_perception.md` |
| `24_perception` | 24.2 ▸ | Color: spectrophotometry | 897–898 | `topics/24_perception.md` |
| `24_perception` | 24.3 | Early Image Processing Operations | 898–902 | `topics/24_perception.md` |
| `24_perception` | 24.3 ▸ | Smoothing and convolution | 898–899 | `topics/24_perception.md` |
| `24_perception` | 24.3 ▸ | Edge detection | 899–901 | `topics/24_perception.md` |
| `24_perception` | 24.3 ▸ | Image segmentation | 901–902 | `topics/24_perception.md` |
| `24_perception` | 24.4 | Extracting Three-Dimensional Information | 902–913 | `topics/24_perception.md` |
| `24_perception` | 24.4 ¶ | Pose, surface orientation, shape | 902–903 | `topics/24_perception.md` |
| `24_perception` | 24.4 ▸ | Motion | 904–905 | `topics/24_perception.md` |
| `24_perception` | 24.4 ▸ | Binocular stereopsis | 905–908 | `topics/24_perception.md` |
| `24_perception` | 24.4 ▸ | Texture gradients | 908–909 | `topics/24_perception.md` |
| `24_perception` | 24.4 ▸ | Shading | 909–910 | `topics/24_perception.md` |
| `24_perception` | 24.4 ▸ | Contour | 910–913 | `topics/24_perception.md` |
| `24_perception` | 24.5 | Object Recognition | 914–921 | `topics/24_perception.md` |
| `24_perception` | 24.5 ▸ | Brightness-based recognition | 916–917 | `topics/24_perception.md` |
| `24_perception` | 24.5 ▸ | Feature-based recognition | 917–919 | `topics/24_perception.md` |
| `24_perception` | 24.5 ▸ | Pose Estimation | 919–921 | `topics/24_perception.md` |
| `24_perception` | 24.6 | Using Vision for Manipulation and Navigation | 921–923 | `topics/24_perception.md` |
| `24_perception` | 24.7 | Summary | 923–924 | `topics/24_perception.md` |
| `24_perception` | — | Bibliographical notes | 924–928 | `topics/24_perception.md` |
| `24_perception` | — | Exercises 24.1–24.10 | 927–929 | `topics/24_perception.md` |
| `25_robotics` | 25.1 | Introduction | 930–931 | `topics/25_robotics.md` |
| `25_robotics` | 25.2 | Robot Hardware | 932–935 | `topics/25_robotics.md` |
| `25_robotics` | 25.2 ▸ | Sensors | 932–933 | `topics/25_robotics.md` |
| `25_robotics` | 25.2 ▸ | Effectors | 933–935 | `topics/25_robotics.md` |
| `25_robotics` | 25.3 | Robotic Perception | 936–944 | `topics/25_robotics.md` |
| `25_robotics` | 25.3 ▸ | Localization | 937–941 | `topics/25_robotics.md` |
| `25_robotics` | 25.3 ▸ | Mapping | 942–944 | `topics/25_robotics.md` |
| `25_robotics` | 25.3 ▸ | Other types of perception | 944 | `topics/25_robotics.md` |
| `25_robotics` | 25.4 | Planning to Move | 945–950 | `topics/25_robotics.md` |
| `25_robotics` | 25.4 ▸ | Configuration space | 945–948 | `topics/25_robotics.md` |
| `25_robotics` | 25.4 ▸ | Cell decomposition methods | 948–950 | `topics/25_robotics.md` |
| `25_robotics` | 25.4 ▸ | Skeletonization methods | 951 | `topics/25_robotics.md` |
| `25_robotics` | 25.5 | Planning uncertain movements | 952–955 | `topics/25_robotics.md` |
| `25_robotics` | 25.5 ▸ | Robust methods | 953–955 | `topics/25_robotics.md` |
| `25_robotics` | 25.6 | Moving | 955–960 | `topics/25_robotics.md` |
| `25_robotics` | 25.6 ▸ | Dynamics and control | 956–958 | `topics/25_robotics.md` |
| `25_robotics` | 25.6 ▸ | Potential field control | 958–959 | `topics/25_robotics.md` |
| `25_robotics` | 25.6 ▸ | Reactive control | 959–960 | `topics/25_robotics.md` |
| `25_robotics` | 25.7 | Robotic Software Architectures | 961–963 | `topics/25_robotics.md` |
| `25_robotics` | 25.7 ▸ | Subsumption architecture | 961–962 | `topics/25_robotics.md` |
| `25_robotics` | 25.7 ▸ | Three-layer architecture | 962–963 | `topics/25_robotics.md` |
| `25_robotics` | 25.7 ▸ | Robotic programming languages | 963 | `topics/25_robotics.md` |
| `25_robotics` | 25.8 | Application Domains | 964–966 | `topics/25_robotics.md` |
| `25_robotics` | 25.9 | Summary | 967–968 | `topics/25_robotics.md` |
| `25_robotics` | — | Bibliographical notes | 968–971 | `topics/25_robotics.md` |
| `25_robotics` | — | Exercises 25.1–25.8 | 971–975 | `topics/25_robotics.md` |
| `26_philosophical_foundations` | Mở đầu | Philosophical foundations | 976 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.1 | Weak AI: Can Machines Act Intelligently? | 976–977 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.1 ▸ | Can machines think? The Turing Test | 977 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.1 ▸ | The argument from disability | 977–978 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.1 ▸ | The mathematical objection | 978–979 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.1 ▸ | The argument from informality | 979–981 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 | Strong AI: Can Machines Really Think? | 981–983 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 ▸ | The argument from consciousness | 981–982 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 ▸ | The mind-body problem | 983–985 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 ▸ | The "brain in a vat" experiment | 984–985 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 ▸ | The brain prosthesis experiment | 985–987 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.2 ▸ | The Chinese room | 987–989 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.3 | The Ethics and Risks of Developing AI | 989–993 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | 26.4 | Summary | 993 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | — | Bibliographical and historical notes | 993–995 | `topics/26_philosophical_foundations.md` |
| `26_philosophical_foundations` | — | Exercises 26.1–26.8 | 996 | `topics/26_philosophical_foundations.md` |
| `27_ai_present_and_future` | Mở đầu | AI: Present and Future | 997 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 | Agent Components | 997–999 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 ▸ | Sensors and actuators | 997–998 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 ▸ | Keeping track of the world | 998 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 ▸ | Projecting and selecting actions | 999 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 ▸ | Utility as preferences | 999 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.1 ▸ | Learning | 999 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 | Agent Architectures | 999–1001 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 ▸ | Hybrid architecture | 1000 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 ▸ | Real-time AI | 1000 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 ▸ | Anytime algorithms | 1000 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 ▸ | Decision-theoretic metareasoning | 1000–1001 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.2 ▸ | Reflective architecture | 1001 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.3 | Are We Going in the Right Direction? | 1001–1003 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.3 ▸ | Perfect and calculative rationality | 1001–1002 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.3 ▸ | Bounded rationality and optimality | 1002 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.3 ▸ | Asymptotic bounded optimality | 1002–1003 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.4 | What if AI Does Succeed? | 1003–1004 | `topics/27_ai_present_and_future.md` |
| `27_ai_present_and_future` | 27.4 ▸ | Human-level AI and beyond | 1004 | `topics/27_ai_present_and_future.md` |
| `28_appendix_a_math` | A.1 | Complexity Analysis and O() Notation | 1006–1008 | `topics/28_appendix_a_math.md` |
| `28_appendix_a_math` | A.1.1 | (nội dung: NP and inherently hard problems) | 1007–1008 | `topics/28_appendix_a_math.md` |
| `28_appendix_a_math` | A.2 | Vectors, Matrices, and Linear Algebra | 1008–1010 | `topics/28_appendix_a_math.md` |
| `28_appendix_a_math` | A.3 | Probability Distributions | 1010–1011 | `topics/28_appendix_a_math.md` |
| `28_appendix_a_math` | — | Bibliographical and Historical Notes | 1012 | `topics/28_appendix_a_math.md` |
| `29_appendix_b_notation` | B.1 | Defining Languages with Backus–Naur Form (BNF) | 1013 | `topics/29_appendix_b_notation.md` |
| `29_appendix_b_notation` | B.2 | Describing Algorithms with Pseudocode | 1014 | `topics/29_appendix_b_notation.md` |
| `29_appendix_b_notation` | — | (trang trống/scan) | 1015 | `topics/29_appendix_b_notation.md` |
| `29_appendix_b_notation` | — | **Bibliography** | 1016–1082 | `topics/29_appendix_b_notation.md` |
| `29_appendix_b_notation` | — | **Index** | 1083–1112 | `topics/29_appendix_b_notation.md` |

**Tổng số mục được ánh xạ ở chương 14–29:** 322
