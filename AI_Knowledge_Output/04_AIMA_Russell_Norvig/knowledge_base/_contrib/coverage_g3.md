---
source: AIMA 2nd edition (Russell & Norvig), coverage map for Chapter 6 "Adversarial Search" (book p.161-193, PDF p.190-222) and Chapter 7 "Logical Agents" (book p.194-239, PDF p.223-268)
topics: [coverage, adversarial search, logical agents, traceability]
last_processed: 2026-12-09
---

# Bảng phủ — Nhóm 3 (Coverage map, group 3)

Page numbers are **PDF pages** (book page = PDF page − 29). Paths are relative to this file (`knowledge_base/_contrib/`).

Legend for **Được xử lý ở**: `T6` = [topics/06_adversarial_search.md](../topics/06_adversarial_search.md); `T7` = [topics/07_logical_agents.md](../topics/07_logical_agents.md); `S1` = [skill_set/implement-adversarial-search](../../skill_set/implement-adversarial-search/SKILL.md); `S2` = [skill_set/build-propositional-logic-agent](../../skill_set/build-propositional-logic-agent/SKILL.md); `G` = [glossary_g3.md](glossary_g3.md); `F` = [facts_g3.md](facts_g3.md).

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
