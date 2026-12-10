---
source: AIMA 2nd edition, front matter (PDF 1-29) + Chapter 1 (PDF 30-60) + Chapter 2 (PDF 61-87)
topics: [coverage, section map, algorithm inventory, traceability]
last_processed: 2026-12-09
---

# Coverage g1 — Bảng phủ nội dung (Front matter, Ch.1, Ch.2)

Every numbered section, every named figure, every named algorithm/pseudocode routine and every exercise block of the assigned source files, with the KB location that handles it. Paths are relative to this file. "Trang" is the PDF page (book page in parentheses; book page = PDF page − 29).

Legend for "Được xử lý ở": **FM** = [00_front_matter.md](../topics/00_front_matter.md); **C1** = [01_introduction.md](../topics/01_introduction.md); **C2** = [02_intelligent_agents.md](../topics/02_intelligent_agents.md); **SK** = [SKILL.md specify-ai-agent-task-environment](../../skill_set/specify-ai-agent-task-environment/SKILL.md); **GL** = [glossary_g1.md](./glossary_g1.md); **FA** = [facts_g1.md](./facts_g1.md).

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
| Every NEW TERM of FM/Ch.1/Ch.2 | covered, verbatim | [glossary_g1.md](./glossary_g1.md) — 100 rows |
| Every number/date/proper name | covered | [facts_g1.md](./facts_g1.md) — 3 tables |
| PEAS + environment taxonomy + agent-type selection | operationalised as a 13-step procedure | [SKILL.md](../../skill_set/specify-ai-agent-task-environment/SKILL.md) |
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
- **Chapters 3–27 appear here only as titles/pages** from the Contents; their content is outside this assignment and is marked as such in [00_front_matter.md](../topics/00_front_matter.md) §11.

## Nguồn gốc (Provenance)

- Front matter: `knowledge_base/raw/book/chapters/00_front_matter.md`, PDF 1–29.
- Chapter 1: `knowledge_base/raw/book/chapters/01_introduction.md`, PDF 30–60 (book p.1–31).
- Chapter 2: `knowledge_base/raw/book/chapters/02_intelligent_agents.md`, PDF 61–87 (book p.32–58).
- Section start pages verified against the printed Contents (front matter PDF 16–17) and against running heads inside each chapter extract.

## Chủ đề liên quan (Related)

- [00_front_matter.md](../topics/00_front_matter.md)
- [01_introduction.md](../topics/01_introduction.md)
- [02_intelligent_agents.md](../topics/02_intelligent_agents.md)
- [Skill: specify-ai-agent-task-environment](../../skill_set/specify-ai-agent-task-environment/SKILL.md)
- [glossary_g1.md](./glossary_g1.md)
- [facts_g1.md](./facts_g1.md)
