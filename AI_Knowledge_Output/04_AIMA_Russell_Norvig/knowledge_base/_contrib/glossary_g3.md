---
source: AIMA 2nd edition (Russell & Norvig), glossary extracted from Chapter 6 "Adversarial Search" (book p.161-193, PDF p.190-222) and Chapter 7 "Logical Agents" (book p.194-239, PDF p.223-268)
topics: [glossary, adversarial search, minimax, alpha-beta, expectiminimax, propositional logic, resolution, chaining, DPLL, WALKSAT]
last_processed: 2026-12-09
---

# Bảng thuật ngữ — Nhóm 3 (Glossary, group 3)

Definitions are quoted or closely paraphrased from the source (AIMA 2e). Chapters 6–7, book pages 161–239 / PDF pages 190–268. Page numbers are **PDF pages**; book page = PDF page − 29.

| Thuật ngữ | Định nghĩa (nguyên nghĩa theo sách) | Nguồn (file, trang) |
|---|---|---|
| **Games** | Competitive multiagent environments, in which the agents' goals are in conflict, give rise to adversarial search problems. | 06_adversarial_search.md, tr. 190 |
| **Zero-sum games** | Games "of perfect information … in which the utility values at the end of the game are always equal and opposite" (chess: +1/−1). | 06_adversarial_search.md, tr. 190 |
| **Perfect information** | Deterministic, fully observable environments: the current state is fully known to both players. | 06_adversarial_search.md, tr. 190 |
| **Imperfect information** | Games in which "not all cards are visible to each player"; the agent must reason about beliefs, not world states. | 06_adversarial_search.md, tr. 191, 208 |
| **Initial state** | Component of a game definition: "the board position and identifies the player to move". | 06_adversarial_search.md, tr. 191 |
| **Successor function** | Returns "a list of (move, state) pairs, each indicating a legal move and the resulting state". | 06_adversarial_search.md, tr. 191 |
| **Terminal test** | "Determines when the game is over"; states where the game has ended are **terminal states**. | 06_adversarial_search.md, tr. 192 |
| **Utility function** | Also called objective function or payoff function; "gives a numeric value for the terminal states" (chess win/loss/draw = +1/−1/0). | 06_adversarial_search.md, tr. 192 |
| **Game tree** | "The initial state and the legal moves for each side define the game tree for the game". | 06_adversarial_search.md, tr. 192 |
| **Strategy** | A contingent plan: "MAX's move in the initial state, then MAX's moves in the states resulting from every possible response by MIN", and so on. | 06_adversarial_search.md, tr. 192 |
| **Ply** | A half-move; a tree that ends after one move by each player "is one move deep, consisting of two half-moves, each of which is called a ply". | 06_adversarial_search.md, tr. 192 |
| **Minimax value** | "The utility (for MAX) of being in the corresponding state, assuming that both players play optimally from there to the end of the game". | 06_adversarial_search.md, tr. 192 |
| **Minimax decision** | The action at the root that leads to the successor with the highest minimax value. | 06_adversarial_search.md, tr. 194 |
| **Minimax algorithm** | Computes the minimax decision by "a simple recursive computation of the minimax values of each successor state"; complete depth-first exploration. | 06_adversarial_search.md, tr. 194 |
| **Backed up** | Minimax values are computed at the leaves and then "backed up through the tree as the recursion unwinds". | 06_adversarial_search.md, tr. 194 |
| **Alliances** | Formal or informal coalitions in multiplayer games; can be "a natural consequence of optimal strategies", since collaboration emerges from purely selfish behaviour. | 06_adversarial_search.md, tr. 195–196 |
| **Alpha-beta pruning** | Pruning technique which, "when applied to a standard minimax tree, … returns the same move as minimax would, but prunes away branches that cannot possibly influence the final decision". | 06_adversarial_search.md, tr. 196 |
| **α (alpha)** | "The value of the best (i.e., highest-value) choice we have found so far at any choice point along the path for MAX". | 06_adversarial_search.md, tr. 198 |
| **β (beta)** | "The value of the best (i.e., lowest-value) choice we have found so far at any choice point along the path for MIN". | 06_adversarial_search.md, tr. 198 |
| **Transpositions** | "Different permutations of the move sequence that end up in the same position". | 06_adversarial_search.md, tr. 199 |
| **Transposition table** | "The hash table of previously seen positions"; "essentially identical to the closed list in GRAPH-SEARCH". | 06_adversarial_search.md, tr. 200 |
| **Evaluation function** | "Returns an estimate of the expected utility of the game from a given position"; replaces UTILITY when search is cut off. | 06_adversarial_search.md, tr. 200 |
| **Features** | Components of a state whose values the evaluation function computes (e.g. "the number of pawns possessed by each side"); they define equivalence classes of states. | 06_adversarial_search.md, tr. 201 |
| **Expected value** | Weighted average over outcome proportions, e.g. (0.72 × +1) + (0.20 × −1) + (0.08 × 0) = 0.52. | 06_adversarial_search.md, tr. 201 |
| **Weighted linear function** | An evaluation function expressible as EVAL(s) = w₁f₁(s) + … + wₙfₙ(s) = Σ wᵢfᵢ(s); assumes feature independence. | 06_adversarial_search.md, tr. 201 |
| **Cutoff test** | Replaces TERMINAL-TEST when search is cut off early: "if CUTOFF-TEST(state, depth) then return EVAL(state)". | 06_adversarial_search.md, tr. 200, 202 |
| **Quiescence** | A position is quiescent if it is "unlikely to exhibit wild swings in value in the near future"; EVAL should be applied only to such positions. | 06_adversarial_search.md, tr. 203 |
| **Quiescence search** | Extra search that expands nonquiescent positions further until quiescent positions are reached; sometimes restricted to capture moves. | 06_adversarial_search.md, tr. 203 |
| **Horizon effect** | "Arises when the program is facing a move by the opponent that causes serious damage and is ultimately unavoidable"; stalling moves push the inevitable event "over the search horizon". | 06_adversarial_search.md, tr. 203 |
| **Singular extensions** | "A move that is 'clearly better' than all other moves in a given position"; searched beyond the normal depth limit at branching factor 1. | 06_adversarial_search.md, tr. 203 |
| **Forward pruning** | Pruning "some moves at a given node … immediately without further consideration"; dangerous because the best move may be lost. | 06_adversarial_search.md, tr. 203 |
| **Chance nodes** | Nodes in games with randomness (shown as circles); "the branches leading from each chance node denote the possible dice rolls, and each is labeled with the roll and the chance that it will occur". | 06_adversarial_search.md, tr. 206 |
| **Expectiminimax value** | Generalisation of minimax to chance nodes: chance nodes take the weighted average Σ P(s)·EXPECTIMINIMAX(s). | 06_adversarial_search.md, tr. 206 |
| **Averaging over clairvoyancy** | Evaluating an action "by first computing the minimax value of that action for each possible deal of the cards, and then computing the expected value over all deals"; shown to be wrong for imperfect information. | 06_adversarial_search.md, tr. 208–209 |
| **Metareasoning** | "Reasoning about what computations to do" — reasoning about reasoning; applies to any kind of reasoning, not just game playing. | 06_adversarial_search.md, tr. 213 |
| **Utility of a node expansion** | The expected improvement in decision quality from expanding a node; a good algorithm selects expansions of high utility and stops when cost exceeds utility. | 06_adversarial_search.md, tr. 213 |
| **Null move heuristic** | Chess pruning heuristic that "generates a good lower bound on the value of a position, using a shallow search in which the opponent gets to move twice at the beginning". | 06_adversarial_search.md, tr. 210 |
| **Futility pruning** | Heuristic that "helps decide in advance which moves will cause a beta cutoff in the successor nodes". | 06_adversarial_search.md, tr. 210 |
| **Knowledge base (KB)** | "The central component of a knowledge-based agent"; informally "a set of sentences". | 07_logical_agents.md, tr. 224 |
| **Sentence** | A technical term for a member of a KB, "expressed in a language called a knowledge representation language" and representing an assertion about the world. | 07_logical_agents.md, tr. 224 |
| **Knowledge representation language** | The language in which KB sentences are expressed. | 07_logical_agents.md, tr. 224 |
| **TELL / ASK** | "There must be a way to add new sentences to the knowledge base and a way to query what is known. The standard names for these tasks are TELL and ASK". | 07_logical_agents.md, tr. 224 |
| **Inference** | "Deriving new sentences from old"; in logical agents the answer to an ASK must follow from what has been TELLed. | 07_logical_agents.md, tr. 224 |
| **Logical agents** | Agents whose inference "must obey the fundamental requirement that when one ASKS a question of the knowledge base, the answer should follow from what has been told". | 07_logical_agents.md, tr. 224 |
| **Knowledge level** | Description level "where we need specify only what the agent knows and what its goals are, in order to fix its behavior". | 07_logical_agents.md, tr. 225 |
| **Implementation level** | The level at which it "doesn't matter whether its geographical knowledge is implemented as linked lists or pixel maps". | 07_logical_agents.md, tr. 225 |
| **Declarative approach** | System building by TELLing the agent what it needs to know, using a representation language that makes the knowledge easy to express. | 07_logical_agents.md, tr. 226 |
| **Procedural approach** | "Encodes desired behaviors directly as program code"; minimizing explicit representation and reasoning can be much more efficient. | 07_logical_agents.md, tr. 226 |
| **Wumpus world** | "A cave consisting of rooms connected by passageways", with a wumpus, bottomless pits and gold; 4×4 grid, five one-bit sensors. | 07_logical_agents.md, tr. 226–227 |
| **Syntax** | Specifies "all the sentences that are well formed" in the representation language. | 07_logical_agents.md, tr. 229 |
| **Semantics** | "Defines the truth of each sentence with respect to each possible world". | 07_logical_agents.md, tr. 230 |
| **Truth** | In standard logics "every sentence must be either true or false in each possible world — there is no 'in between'". | 07_logical_agents.md, tr. 230 |
| **Possible world** | A world with respect to which the truth of a sentence is defined; see **model**. | 07_logical_agents.md, tr. 230 |
| **Model** | "Mathematical abstractions, each of which simply fixes the truth or falsehood of every relevant sentence"; "m is a model of α" means α is true in m. | 07_logical_agents.md, tr. 230 |
| **Entailment** | α ⊨ β "if and only if, in every model in which α is true, β is also true"; informally the truth of β is "contained" in the truth of α. | 07_logical_agents.md, tr. 230 |
| **Logical inference** | Deriving conclusions from a KB by applying the definition of entailment (e.g. by model checking). | 07_logical_agents.md, tr. 231 |
| **Model checking** | An inference algorithm that "enumerates all possible models to check that α is true in all models in which KB is true". | 07_logical_agents.md, tr. 231 |
| **Sound (truth-preserving)** | "An inference algorithm that derives only entailed sentences"; unsound procedures "make things up as it goes along". | 07_logical_agents.md, tr. 232 |
| **Complete** | "An inference algorithm is complete if it can derive any sentence that is entailed". | 07_logical_agents.md, tr. 232 |
| **Grounding** | "The connection, if any, between logical reasoning processes and the real environment in which the agent exists"; sensors create the connection. | 07_logical_agents.md, tr. 233 |
| **Propositional logic** | A very simple logic (also called Boolean logic) whose atomic sentences are proposition symbols combined with five connectives. | 07_logical_agents.md, tr. 233 |
| **Atomic sentences** | "The indivisible syntactic elements" — a single proposition symbol (plus True and False). | 07_logical_agents.md, tr. 233 |
| **Proposition symbol** | A symbol such as P, Q, R, or W₁,₃ that "stands for a proposition that can be true or false"; names are atomic. | 07_logical_agents.md, tr. 233 |
| **Complex sentences** | Sentences "constructed from simpler sentences using logical connectives". | 07_logical_agents.md, tr. 233 |
| **Logical connectives** | The five connectives ¬ (not), ∧ (and), ∨ (or), ⇒ (implies), ⇔ (iff). | 07_logical_agents.md, tr. 233 |
| **Negation** | ¬: a sentence such as ¬W₁,₃. | 07_logical_agents.md, tr. 233 |
| **Literal** | "Either an atomic sentence (a positive literal) or a negated atomic sentence (a negative literal)". | 07_logical_agents.md, tr. 233 |
| **Conjunction / conjuncts** | A sentence whose main connective is ∧; its parts are the conjuncts. | 07_logical_agents.md, tr. 234 |
| **Disjunction / disjuncts** | A sentence using ∨; a disjunction of the disjuncts. | 07_logical_agents.md, tr. 234 |
| **Implication / conditional** | A sentence α ⇒ β; its **premise** or **antecedent** is α and its **conclusion** or **consequent** is β; also called a rule or if–then statement. | 07_logical_agents.md, tr. 234 |
| **Biconditional** | A sentence α ⇔ β ("if and only if"). | 07_logical_agents.md, tr. 234 |
| **Order of precedence** | "From highest to lowest: ¬, ∧, ∨, ⇒, and ⇔". | 07_logical_agents.md, tr. 234 |
| **Truth table** | "Specifies the truth value of a complex sentence for each possible assignment of truth values to its components". | 07_logical_agents.md, tr. 235 |
| **Logical equivalence** | α ≡ β if they "are true in the same set of models"; equivalently α ⊨ β and β ⊨ α. | 07_logical_agents.md, tr. 239 |
| **Validity** | "A sentence is valid if it is true in all models" (e.g. P ∨ ¬P). | 07_logical_agents.md, tr. 239 |
| **Tautology** | A valid sentence — "necessarily true and hence vacuous"; every valid sentence is equivalent to True. | 07_logical_agents.md, tr. 239 |
| **Deduction theorem** | "For any sentences α and β, α ⊨ β if and only if the sentence (α ⇒ β) is valid"; known to the ancient Greeks. | 07_logical_agents.md, tr. 239 |
| **Satisfiability** | "A sentence is satisfiable if it is true in some model". | 07_logical_agents.md, tr. 240 |
| **Satisfies** | If α is true in m, "we say that m satisfies α, or that m is a model of α". | 07_logical_agents.md, tr. 240 |
| **Reductio ad absurdum** | Proof by refutation/contradiction: assume β false and derive a contradiction with α, i.e. show (α ∧ ¬β) unsatisfiable. | 07_logical_agents.md, tr. 240 |
| **Inference rules** | "Standard patterns of inference that can be applied to derive chains of conclusions that lead to the desired goal". | 07_logical_agents.md, tr. 240 |
| **Modus Ponens** | From α ⇒ β and α, infer β. | 07_logical_agents.md, tr. 240 |
| **And-Elimination** | From α ∧ β, infer any conjunct (e.g. α). | 07_logical_agents.md, tr. 240 |
| **Proof** | "A sequence of applications of inference rules". | 07_logical_agents.md, tr. 241 |
| **Monotonicity** | "The set of entailed sentences can only increase as information is added to the knowledge base": if KB ⊨ α then KB ∧ β ⊨ α. | 07_logical_agents.md, tr. 241–242 |
| **Unit resolution** | Resolution rule taking a clause and a literal (a unit clause) and producing a new clause. | 07_logical_agents.md, tr. 243 |
| **Complementary literals** | "One is the negation of the other". | 07_logical_agents.md, tr. 243 |
| **Clause** | "A disjunction of literals". | 07_logical_agents.md, tr. 243 |
| **Unit clause** | "A single literal … viewed as a disjunction of one literal". | 07_logical_agents.md, tr. 243 |
| **Resolution** | The rule that takes two clauses with complementary literals and produces a new clause containing all literals except the complementary pair; with a complete search it yields a complete refutation procedure. | 07_logical_agents.md, tr. 243 |
| **Factoring** | "The removal of multiple copies of literals" from a resolvent (e.g. A ∨ A reduced to A); needed for termination of the closure. | 07_logical_agents.md, tr. 243, 246 |
| **Refutation completeness** | Resolution "can always be used to either confirm or refute a sentence, but it cannot be used to enumerate true sentences". | 07_logical_agents.md, tr. 243 |
| **Conjunctive normal form (CNF)** | "A conjunction of disjunctions of literals". | 07_logical_agents.md, tr. 244 |
| **k-CNF** | A sentence with "exactly k literals per clause"; every sentence can be transformed into 3-CNF with an equivalent set of models. | 07_logical_agents.md, tr. 244 |
| **Resolution closure RC(S)** | "The set of all clauses derivable by repeated application of the resolution rule to clauses in S or their derivatives"; finite, hence PL-RESOLUTION terminates. | 07_logical_agents.md, tr. 246 |
| **Ground resolution theorem** | "If a set of clauses is unsatisfiable, then the resolution closure of those clauses contains the empty clause." | 07_logical_agents.md, tr. 246 |
| **Horn clause** | "A disjunction of literals of which at most one is positive". | 07_logical_agents.md, tr. 246 |
| **Definite clause** | A Horn clause "with exactly one positive literal"; basis for logic programming. | 07_logical_agents.md, tr. 247 |
| **Head / body** | In a definite clause, "the positive literal is called the head and the negative literals form the body". | 07_logical_agents.md, tr. 247 |
| **Fact** | "A definite clause with no negative literals" — it simply asserts a proposition. | 07_logical_agents.md, tr. 247 |
| **Integrity constraints** | Horn clauses with no positive literal, equivalent to an implication concluding False; used to signal errors in databases. | 07_logical_agents.md, tr. 247 |
| **Horn form** | A KB "that contains only definite clauses and no integrity constraints". | 07_logical_agents.md, tr. 247 |
| **Forward chaining** | Inference from known facts: "if all the premises of an implication are known, then its conclusion is added to the set of known facts". | 07_logical_agents.md, tr. 247 |
| **Backward chaining** | Inference that "works backwards from the query": find implications concluding q and prove their premises recursively. | 07_logical_agents.md, tr. 249 |
| **Data-driven reasoning** | "Reasoning in which the focus of attention starts with the known data". | 07_logical_agents.md, tr. 248 |
| **Goal-directed reasoning** | Backward chaining from a query; "useful for answering specific questions such as 'What shall I do now?'". | 07_logical_agents.md, tr. 249 |
| **AND-OR graph** | A graph where "multiple links joined by an arc indicate a conjunction … while multiple links without an arc indicate a disjunction". | 07_logical_agents.md, tr. 247 |
| **Fixed point** | The state of the inferred table "where no new inferences are possible"; the inferred set at the fixed point defines a model of the KB. | 07_logical_agents.md, tr. 248 |
| **Davis-Putnam algorithm / DPLL** | The backtracking satisfiability algorithm "in fact the version described by Davis, Logemann, and Loveland (1962)", hence DPLL. | 07_logical_agents.md, tr. 250 |
| **Pure symbol** | "A symbol that always appears with the same 'sign' in all clauses". | 07_logical_agents.md, tr. 250 |
| **Unit clause heuristic / unit propagation** | Assigning unit clauses before branching; the resulting "cascade of forced assignments is called unit propagation". | 07_logical_agents.md, tr. 250–251 |
| **WALKSAT** | Local-search satisfiability algorithm that, each iteration, picks an unsatisfied clause and flips a symbol, choosing randomly between a min-conflicts step and a random walk. | 07_logical_agents.md, tr. 252 |
| **Underconstrained** | A problem "with relatively few clauses constraining the variables"; solutions are densely distributed, hence easy. | 07_logical_agents.md, tr. 253 |
| **Critical point** | The clause/symbol ratio where the probability of satisfiability drops sharply (about m/n = 4.3 for 3-CNF); hardest problems lie near it. | 07_logical_agents.md, tr. 253 |
| **Fringe squares** | "The squares adjacent to those already visited"; the agent's candidates for the next move. | 07_logical_agents.md, tr. 255 |
| **Provably safe / possibly safe** | A fringe square is provably safe if (¬P ∧ ¬W) is entailed; possibly safe if (P ∨ W) is **not** entailed. | 07_logical_agents.md, tr. 255 |
| **Sequential circuit** | "A network of gates, each of which implements a logical connective, and registers, each of which stores the truth value of a single proposition". | 07_logical_agents.md, tr. 256 |
| **Register** | A circuit element storing the truth value of one proposition at the current time t. | 07_logical_agents.md, tr. 256 |
| **Delay line** | Connects a register's output back into the circuit, "delivers the value of the register at the previous time step". | 07_logical_agents.md, tr. 257 |
| **Dataflow** | Circuit evaluation: "at each time step, the inputs are set and the signals propagate through the circuit". | 07_logical_agents.md, tr. 257 |
| **Knowledge proposition** | One of two registers K(B) and K(¬B) used to represent known-true / known-false / unknown with two bits. | 07_logical_agents.md, tr. 258–259 |
| **Locality** | "An environment exhibits locality if the truth of each proposition of interest can be determined looking only at a constant number of other propositions"; minesweeper is nonlocal. | 07_logical_agents.md, tr. 259 |
| **Acyclicity** | "A circuit is acyclic if every path that connects the output of a register back to its input has an intervening delay element"; cyclic circuits oscillate. | 07_logical_agents.md, tr. 259 |
| **Compilation** | Turning declarative representations into circuits "when certain inferences become routine", giving a hybrid agent the best of both worlds. | 07_logical_agents.md, tr. 261 |
