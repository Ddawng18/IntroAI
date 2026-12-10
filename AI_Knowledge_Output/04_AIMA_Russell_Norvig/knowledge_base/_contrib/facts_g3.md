---
source: AIMA 2nd edition (Russell & Norvig), numeric and factual data extracted from Chapter 6 "Adversarial Search" (book p.161-193, PDF p.190-222) and Chapter 7 "Logical Agents" (book p.194-239, PDF p.223-268)
topics: [facts, numbers, game-playing statistics, complexity bounds, wumpus world parameters, satisfiability thresholds]
last_processed: 2026-12-09
---

# Bảng dữ kiện — Nhóm 3 (Facts & figures, group 3)

All values are as printed in the source. Page numbers are **PDF pages**; book page = PDF page − 29. `06_...` = `raw/book/chapters/06_adversarial_search.md`; `07_...` = `raw/book/chapters/07_logical_agents.md`.

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Chess average branching factor | about 35 | 06_adversarial_search.md, tr. 191 |
| Chess game length used in the estimate | 50 moves by each player | 06_adversarial_search.md, tr. 191 |
| Chess search-tree size | about 35¹⁰⁰ or 10¹⁵⁴ nodes | 06_adversarial_search.md, tr. 191 |
| Chess search-graph size | "only" about 10⁴⁰ distinct nodes | 06_adversarial_search.md, tr. 191 |
| Chess utilities | win +1, loss −1, draw 0 | 06_adversarial_search.md, tr. 192 |
| Backgammon payoff range | +192 to −192 | 06_adversarial_search.md, tr. 192 |
| Terminal utilities in the Figure 6.2 tree | 2 to 14 | 06_adversarial_search.md, tr. 192 |
| Figure 6.2 tree: leaves | B = 3, 12, 8; C = 2, 4, 6; D = 14, 5, 2 | 06_adversarial_search.md, tr. 193 |
| Figure 6.2 minimax values | B = 3, C = 2, D = 2, root = 3; best move a₁ | 06_adversarial_search.md, tr. 193–194 |
| Minimax time complexity | O(bᵐ) | 06_adversarial_search.md, tr. 194 |
| Minimax space complexity | O(bm) with all successors generated; O(m) one at a time | 06_adversarial_search.md, tr. 194 |
| Alpha-beta best-case nodes | O(b^(m/2)); effective branching factor √b | 06_adversarial_search.md, tr. 198 |
| Alpha-beta effective branching factor in chess | 6 instead of 35 | 06_adversarial_search.md, tr. 198 |
| Alpha-beta lookahead advantage | roughly twice as deep as minimax in the same time | 06_adversarial_search.md, tr. 198 |
| Alpha-beta with random ordering | about O(b^(3m/4)) for moderate b | 06_adversarial_search.md, tr. 198 |
| Knuth–Moore asymptotic complexity | O((b/log b)^d), accurate only for b > 1000 | 06_adversarial_search.md, tr. 216 |
| Evaluation-function example probabilities | 72% win, 20% loss, 8% draw | 06_adversarial_search.md, tr. 201 |
| Resulting expected value | 0.52 | 06_adversarial_search.md, tr. 201 |
| Chess material values | pawn 1, knight or bishop 3, rook 5, queen 9 | 06_adversarial_search.md, tr. 201 |
| Value of "good pawn structure" / "king safety" | about half a pawn each | 06_adversarial_search.md, tr. 201 |
| Material advantage needed for near-certain victory | three pawns (three points) | 06_adversarial_search.md, tr. 202 |
| Assumed node generation rate (PC) | about 1 million nodes per second | 06_adversarial_search.md, tr. 204 |
| Nodes per move under standard time control | roughly 200 million | 06_adversarial_search.md, tr. 204 |
| Standard time control | three minutes per move | 06_adversarial_search.md, tr. 204 |
| 35⁵ | about 50 million | 06_adversarial_search.md, tr. 204 |
| Depth reached by minimax | about 5 ply | 06_adversarial_search.md, tr. 204 |
| Depth reached by alpha-beta | about 10 ply | 06_adversarial_search.md, tr. 204 |
| Depth with additional pruning techniques | roughly 14 ply | 06_adversarial_search.md, tr. 204 |
| Horizon-effect example | 14 ply of rook checks | 06_adversarial_search.md, tr. 203 |
| Backgammon dice | 36 ways to roll; only 21 distinct rolls | 06_adversarial_search.md, tr. 206 |
| Probability of a double / other distinct roll | 1/36 / 1/18 | 06_adversarial_search.md, tr. 206 |
| Backgammon expectiminimax parameters | n = 21; b usually around 20, up to 4000 for some doubles | 06_adversarial_search.md, tr. 207 |
| Practical backgammon search depth | three plies | 06_adversarial_search.md, tr. 207 |
| Expectiminimax complexity | O(bᵐnᵐ) | 06_adversarial_search.md, tr. 206 |
| Utility bound used for pruning chance nodes | example: all values between +3 and −3 | 06_adversarial_search.md, tr. 207 |
| Backgammon position of Figure 6.10 | White rolled 6-5; four legal moves | 06_adversarial_search.md, tr. 205 |
| Hidden-card count in the GIB application | up to 10 million arrangements; GIB samples 100 | 06_adversarial_search.md, tr. 212 |
| GIB result at the 1998 par contest | 12th in a field of 35 | 06_adversarial_search.md, tr. 212 |
| Deep Blue hardware | 30 IBM RS/6000 processors + 480 custom VLSI chess processors | 06_adversarial_search.md, tr. 210 |
| Deep Blue speed | 126 million nodes/s average; 330 million peak | 06_adversarial_search.md, tr. 210 |
| Deep Blue positions per move | up to 30 billion | 06_adversarial_search.md, tr. 210 |
| Deep Blue routine / maximum depth | depth 14 routinely; up to 40 plies in some lines | 06_adversarial_search.md, tr. 210 |
| Deep Blue evaluation features | over 8000 | 06_adversarial_search.md, tr. 210 |
| Deep Blue opening book | about 4000 positions | 06_adversarial_search.md, tr. 210 |
| Deep Blue games database | 700,000 grandmaster games | 06_adversarial_search.md, tr. 210 |
| Deep Blue endgame database | all five-piece and many six-piece positions | 06_adversarial_search.md, tr. 210 |
| Deep Blue–Kasparov match | six-game exhibition match, 1997 | 06_adversarial_search.md, tr. 209 |
| World Computer-Chess Championship | PC programs won every championship since 1992 | 06_adversarial_search.md, tr. 210 |
| Effective branching factor of modern programs | less than 3 (actual ≈ 35) | 06_adversarial_search.md, tr. 210 |
| FRITZ–Kramnik match | eight games, drawn, 2002 | 06_adversarial_search.md, tr. 210 |
| Samuel's IBM 704 | 10,000 words of main memory; .000001-GHz processor | 06_adversarial_search.md, tr. 211 |
| Chinook endgame database | all 444 billion positions with eight or fewer pieces | 06_adversarial_search.md, tr. 211 |
| Tinsley's record | world champion over 40 years; only three losses in that time | 06_adversarial_search.md, tr. 211 |
| Chinook–Tinsley first match | Tinsley won 20.5–18.5 (his fourth and fifth losses) | 06_adversarial_search.md, tr. 211 |
| Chinook world-championship match | August 1994; ended when Tinsley withdrew for health reasons | 06_adversarial_search.md, tr. 211 |
| Chinook claim | announced a win as early as move 5 | 06_adversarial_search.md, tr. 211 |
| Stiller's forced mate | 262 moves (50-move rule concern) | 06_adversarial_search.md, tr. 211 |
| Solved games listed | 3×3 tic-tac-toe (by hand), Qubic (4×4×4), Go-Moku, Nine-Men's Morris | 06_adversarial_search.md, tr. 211 |
| Othello branching | usually 5 to 15 legal moves | 06_adversarial_search.md, tr. 211 |
| Logistello–Murakami | 6–0, 1997 | 06_adversarial_search.md, tr. 211 |
| TD-GAMMON | more than a million self-play games; search depth 2 or 3; top three in the world | 06_adversarial_search.md, tr. 211 |
| Go board / initial branching factor | 19×19 / 361 | 06_adversarial_search.md, tr. 211 |
| Strongest Go programs at the time | Goemate (Chen Zhixing), Go4++ (Michael Reiss); about 10 kyu | 06_adversarial_search.md, tr. 212 |
| Bridge Baron | won the 1997 computer bridge championship | 06_adversarial_search.md, tr. 212 |
| GIB | won the 2000 computer bridge championship | 06_adversarial_search.md, tr. 212 |
| PARADISE (Wilkins 1980) | solved chess problems requiring an 18-move combination | 06_adversarial_search.md, tr. 214 |
| Fredkin Prize | $5000 master rating, $10,000 USCF 2500, $100,000 beat world champion | 06_adversarial_search.md, tr. 217 |
| Prize claim years | $5000 Belle 1983; $10,000 Deep Thought 1989; $100,000 Deep Blue 1997 | 06_adversarial_search.md, tr. 217 |
| Belle rating / HITECH | 2250, first master-level program; HITECH ≈ 10 million positions per move | 06_adversarial_search.md, tr. 217 |
| Deep Thought rating | 2551 | 06_adversarial_search.md, tr. 217 |
| CHESS 4.6 | up to 400,000 positions per move; rating 1900 | 06_adversarial_search.md, tr. 216 |
| MacHack 6 rating | approximately 1400 (novice ≈ 1000; needed ≈ 2800) | 06_adversarial_search.md, tr. 216 |
| "The Turk" | played 1769–1854 | 06_adversarial_search.md, tr. 215 |
| Wumpus performance measure | +1000 gold; −1000 death; −1 per action; −10 per arrow | 07_logical_agents.md, tr. 226 |
| Wumpus environment | 4×4 grid; start [1,1] facing right | 07_logical_agents.md, tr. 226 |
| Pit probability per non-start square | 0.2 | 07_logical_agents.md, tr. 226 |
| Utterly unfair wumpus environments | about 21% | 07_logical_agents.md, tr. 227 |
| Wumpus sensors | five, one bit each (stench, breeze, glitter, bump, scream) | 07_logical_agents.md, tr. 227 |
| Arrows available | exactly one (only the first Shoot has effect) | 07_logical_agents.md, tr. 226 |
| Models in the Figure 7.5 example | 2³ = 8 possible; KB true in 3 | 07_logical_agents.md, tr. 231 |
| Symbols in the wumpus KB example | 7 → 2⁷ = 128 models, KB true in 3 | 07_logical_agents.md, tr. 238 |
| TT-ENTAILS? complexity | O(2ⁿ) time, O(n) space | 07_logical_agents.md, tr. 238 |
| Propositional entailment complexity | co-NP-complete (satisfiability: NP-complete) | 07_logical_agents.md, tr. 239, 264 |
| Logical connectives / equivalences | 5 connectives; 12 equivalences in Figure 7.11 | 07_logical_agents.md, tr. 233, 239 |
| Wumpus agent KB (4×4) | 155 sentences, 64 distinct symbols | 07_logical_agents.md, tr. 255 |
| Truth-table rows for 64 symbols | 2⁶⁴ | 07_logical_agents.md, tr. 255 |
| At-most-one wumpus sentences | n(n−1)/2 (120 for 4×4) | 07_logical_agents.md, tr. 254–255 |
| WALKSAT flips before failure (wumpus use) | 10,000 | 07_logical_agents.md, tr. 255 |
| WALKSAT random-walk probability p | typically around 0.5 | 07_logical_agents.md, tr. 252 |
| Time steps in the location example | upper limit of 100 → tens of thousands of sentences | 07_logical_agents.md, tr. 256 |
| Propositional solvers' limit on wumpus worlds | around 100×100 | 07_logical_agents.md, tr. 256 |
| Random 3-CNF example in the text | 5 symbols, 5 clauses; 16 of 32 assignments are models | 07_logical_agents.md, tr. 253 |
| Critical clause/symbol ratio | about 4.3 (3-CNF, n = 50) | 07_logical_agents.md, tr. 253 |
| DPLL vs truth table on hard random problems | a few thousand steps vs 250 ≈ 10¹⁵ | 07_logical_agents.md, tr. 253 |
| Experimental phase transition | about 4.24 (large random 3-SAT) | 07_logical_agents.md, tr. 264 |
| Proven threshold bounds | [3.003, 4.598] | 07_logical_agents.md, tr. 264 |
| Schöning's randomised GSAT bound | worst-case expected runtime 1.333ⁿ | 07_logical_agents.md, tr. 264 |
| CHAFF scale | hardware verification with a million variables | 07_logical_agents.md, tr. 251 |
| Harness figure for satisfiability experiments | n = 50 symbols; 100 satisfiable random 3-CNF sentences | 07_logical_agents.md, tr. 254 |
| Date of Davis–Putnam / DPLL | 1960 / 1962 | 07_logical_agents.md, tr. 250, 264 |
| Date of the full resolution rule and completeness proof | J. A. Robinson, 1965 | 07_logical_agents.md, tr. 264 |
| NP-completeness of propositional satisfiability | Stephen Cook, 1971 | 07_logical_agents.md, tr. 264 |
| Linear-time forward chaining | Dowling and Gallier, 1984 | 07_logical_agents.md, tr. 264 |
| WALKSAT attribution | Selman et al., 1996 | 07_logical_agents.md, tr. 264 |
| Circuit-based agents origin | McCulloch and Pitts, 1943 | 07_logical_agents.md, tr. 265 |
| Wumpus world inventor | Gregory Yob, 1975 (original topology a dodecahedron) | 07_logical_agents.md, tr. 265 |
| Wumpus world as testbed | suggested by Michael Genesereth | 07_logical_agents.md, tr. 226, 265 |
| Agent design dates named in the text | McCarthy 1958/1968; Newell 1982; Boole 1847; Frege 1879; Horn 1951; Schröder 1877 | 07_logical_agents.md, tr. 262–264 |
| Early logic machines | Stanhope Demonstrator (1753–1816); Jevons' logical piano, 1869 | 07_logical_agents.md, tr. 263 |
| First published inference program | Logic Theorist (Newell, Shaw, Simon, 1957); Davis's 1954 program | 07_logical_agents.md, tr. 263 |
