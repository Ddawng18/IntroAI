---
source: AIMA 2nd edition (Russell & Norvig), Chapter 6 "Adversarial Search", book p.161-193, PDF p.190-222 (raw file 06_adversarial_search.md)
topics: [adversarial search, game tree, minimax, alpha-beta pruning, evaluation function, quiescence search, horizon effect, expectiminimax, imperfect information, game-playing programs]
last_processed: 2026-12-09
---

# Chapter 6. Adversarial Search (Tìm kiếm đối kháng)

## Bản đồ tiết mục (Section map)

Page numbers are **PDF pages** (book page = PDF page − 29).

| # | Section / subsection (as printed in the book) | PDF p. | One-line summary |
|---|---|---|---|
| 6.1 | Games | 190 | Competitive multiagent environments define games; AI restricts itself to deterministic, turn-taking, two-player, zero-sum games of perfect information. |
| 6.2 | Optimal Decisions in Games | 192 | Formal definition of a game (initial state, successor function, terminal test, utility) and of the minimax value. |
| 6.2.1 | Optimal strategies | 192 | A contingent strategy must prescribe a move for every reply of the opponent; minimax value defines optimality against an infallible opponent. |
| 6.2.2 | The minimax algorithm | 194 | Recursive depth-first computation of minimax decisions, with $O(b^m)$ time and $O(bm)$ / $O(m)$ space. |
| 6.2.3 | Optimal decisions in multiplayer games | 194 | Utilities become vectors; each player maximises its own component; alliances can emerge from selfish play. |
| 6.3 | Alpha-Beta Pruning | 196 | Prunes branches that cannot influence the decision; same move as minimax, $O(b^{m/2})$ with perfect ordering. |
| 6.4 | Imperfect, Real-Time Decisions | 200 | Cut off search early, replace UTILITY by a heuristic EVAL and TERMINAL-TEST by a CUTOFF-TEST. |
| 6.4.1 | Evaluation functions | 200 | Weighted linear evaluation functions over features; expected-value interpretation; independence assumption. |
| 6.4.2 | Cutting off search | 202 | Fixed depth limit or iterative deepening, quiescence search, horizon effect, singular extensions, forward pruning. |
| 6.5 | Games That Include an Element of Chance | 204 | Chance nodes, expectiminimax, position evaluation must be a positive linear transformation of win probability, complexity $O(b^m n^m)$. |
| 6.5.1 | Position evaluation in games with chance nodes | 206 | An order-preserving rescaling of leaf values can change the best move (Figure 6.12). |
| 6.5.2 | Complexity of expectiminimax | 206 | $O(b^m n^m)$; 21 distinct backgammon rolls, $b\approx 20$, only about three plies are manageable; pruning chance nodes needs bounded utilities. |
| 6.5.3 | Card games | 208 | Imperfect information: "averaging over clairvoyancy" is wrong (Road A / Road B / Day 3); correct play searches belief states. |
| 6.6 | State-of-the-Art Game Programs | 209 | Chess (Deep Blue), checkers (Chinook), Othello (Logistello), backgammon (TD-GAMMON), Go, bridge (Bridge Baron, GIB). |
| 6.7 | Discussion | 212 | Minimax on approximate leaves can mislead; metareasoning about the utility of computation; goal-directed reasoning. |
| 6.8 | Summary | 214 | Seven-point recap of the chapter. |
| — | Bibliographical and Historical Notes | 215 | The Turk, Zermelo, von Neumann & Morgenstern, Shannon, McCarthy, Knuth & Moore, SSS*, B*, MGSS*, history of chess machines. |
| — | Exercises 6.1–6.16 | 218 | Tic-tac-toe evaluation, loops in game trees, correctness of alpha-beta, \*-alpha-beta, \*-minimax, card-game move order, transposition-table sizing. |

## Tóm tắt (Summary)

Adversarial search arises in **competitive multiagent environments**, where the agents' goals are in conflict; such problems are usually called **games**. AI studies a specialised class: **deterministic, turn-taking, two-player, zero-sum games of perfect information**, i.e. deterministic, fully observable environments with two agents whose actions alternate and whose terminal utilities are equal and opposite (chess: +1/−1). A game is formally a search problem with an **initial state**, a **successor function**, a **terminal test** and a **utility function**; these define the **game tree**.

For such games the optimal move is defined by the **minimax value** of a node: the utility for MAX of being in that state, assuming both players play optimally to the end. MINIMAX-DECISION computes it by a complete depth-first enumeration, in $O(b^m)$ time. Because real games are far too large (chess: $b\approx 35$, 50 moves per side, about $10^{154}$ tree nodes but only about $10^{40}$ distinct graph nodes), the chapter then develops the two ideas that make play practical: **pruning** (alpha-beta, which returns the same move but examines only $O(b^{m/2})$ nodes with perfect move ordering) and **heuristic evaluation functions** combined with a **cutoff test** (which introduce quiescence search, the horizon effect, singular extensions and forward pruning). Games with chance add **chance nodes** and the **expectiminimax** value; games of imperfect information (bridge) require reasoning about **belief states**, and the naive "averaging over clairvoyancy" is shown to be wrong. The chapter closes with the state of the art (Deep Blue, Chinook, Logistello, TD-GAMMON, Go, Bridge Baron, GIB) and with a critique of the standard approach (metareasoning, goal-directed reasoning).

## Nội dung chi tiết (Detailed content)

### 6.1 Games (p.190)

Game theory (a branch of economics) views *any* multiagent environment as a game provided each agent's impact on the others is "significant", cooperative or not; environments with very many agents are better viewed as economies. AI instead restricts attention to **deterministic, turn-taking, two-player, zero-sum games of perfect information** — in the book's terminology, deterministic, fully observable environments, two agents, alternating actions, utilities always equal and opposite. It is this opposition that makes the situation *adversarial*. Multiplayer games, non-zero-sum games and stochastic games are treated briefly here; game theory proper is deferred to Chapter 17.

Games attracted AI from the start because the state is easy to represent and the rules are precise, unlike physical games (croquet, ice hockey) whose descriptions are complicated and whose legality rules are imprecise — robot soccer being the exception. By 1950 chess had been tackled by Konrad Zuse, Claude Shannon, Norbert Wiener and Alan Turing. Machines have since surpassed humans at checkers and Othello, have defeated human champions (though not every time) at chess and backgammon, and are competitive in many games; **Go is the main exception**, where computers play at amateur level.

Games matter because they are **too hard to solve**, and they **penalise inefficiency severely**: an A\* implementation that is half as efficient merely costs twice as much, whereas a chess program half as efficient in using its time "probably will be beaten into the ground".

### 6.2 Optimal decisions in games (p.192)

A game is defined by:

- **initial state** — board position plus the player to move;
- **successor function** — list of `(move, state)` pairs;
- **terminal test** — decides when the game is over (states where it has ended are **terminal states**);
- **utility function** (also *objective function* or *payoff function*) — numeric value for terminal states. In chess: win/loss/draw = +1/−1/0; backgammon payoffs range from **+192 to −192**.

MAX moves first, then players alternate. The initial state and legal moves define the **game tree** (Figure 6.1 shows part of the tic-tac-toe tree: MAX has nine possible moves from the empty board).

**Optimal strategies.** In ordinary search the optimal solution is a sequence of moves to a goal; in a game MIN has a say, so MAX must find a **contingent strategy**: MAX's move in the initial state, then MAX's moves after every possible MIN reply, and so on. Roughly, an optimal strategy leads to outcomes at least as good as any other strategy **when playing an infallible opponent**.

**Minimax value.** For the two-ply example tree of Figure 6.2 (MAX moves $a_1,a_2,a_3$; MIN replies $b_1,\dots$; terminal utilities range from 2 to 14):

$$
\text{MINIMAX-VALUE}(n)=
\begin{cases}
\text{UTILITY}(n) & n \text{ terminal}\\
\max_{s\in\text{SUCCESSORS}(n)} \text{MINIMAX-VALUE}(s) & n \text{ MAX node}\\
\min_{s\in\text{SUCCESSORS}(n)} \text{MINIMAX-VALUE}(s) & n \text{ MIN node}
\end{cases}
$$

In Figure 6.2 the first MIN node $B$ has successors 3, 12, 8 → value 3; $C$ and $D$ have value 2; the root is a MAX node with successors 3, 2, 2 → **minimax value 3**, and the **minimax decision** at the root is $a_1$. This assumes MIN also plays optimally, i.e. MAX maximises the worst-case outcome. If MIN does *not* play optimally, MAX does even better (Exercise 6.2); strategies that beat suboptimal opponents necessarily do worse against optimal ones.

**The minimax algorithm** (Figure 6.3) computes the minimax decision by a simple recursion that directly implements the equations. It processes all the way to the leaves and the values are **backed up** as the recursion unwinds. On Figure 6.2 it first reaches the three bottom-left leaves (3, 12, 8), takes the minimum 3 as the backed-up value of $B$, similarly 2 for $C$ and 2 for $D$, and finally $\max(3,2,2)=3$ for the root.

```
function MINIMAX-DECISION(state) returns an action
  inputs: state, current state in game
  v ← MAX-VALUE(state)
  return the action in SUCCESSORS(state) with value v

function MAX-VALUE(state) returns a utility value
  if TERMINAL-TEST(state) then return UTILITY(state)
  v ← −∞
  for a, s in SUCCESSORS(state) do
    v ← MAX(v, MIN-VALUE(s))
  return v

function MIN-VALUE(state) returns a utility value
  if TERMINAL-TEST(state) then return UTILITY(state)
  v ← +∞
  for a, s in SUCCESSORS(state) do
    v ← MIN(v, MAX-VALUE(s))
  return v
```
(nguồn: 06_adversarial_search.md, trang 195 = Figure 6.3)

Complexity: complete depth-first exploration. With maximum depth $m$ and $b$ legal moves at each point, **time is $O(b^m)$**; **space is $O(bm)$** if all successors are generated at once, or **$O(m)$** if they are generated one at a time (p.76). For real games the time cost is totally impractical, but the algorithm is the basis for the mathematical analysis and for the practical algorithms that follow.

**Multiplayer games.** Replace the single value by a **vector** of values, one per player (three players A, B, C → $(v_A,v_B,v_C)$); `UTILITY` returns the vector. In nonterminal states the backed-up value of node $n$ is the utility vector of whichever successor has the **highest value for the player choosing at $n$**. In Figure 6.4, at node $X$ player C chooses between $(v_A{=}1,v_B{=}2,v_C{=}6)$ and $(v_A{=}4,v_B{=}2,v_C{=}3)$; since $6>3$, C picks the first, so the backed-up value of $X$ is $(1,2,6)$. Alliances can be a natural consequence of optimal play: if A and B are weak and C strong, it is often optimal for both to attack C "lest C destroy each of them individually" — collaboration emerges from purely selfish behaviour, and collapses as soon as C weakens. Some players must trade the immediate advantage of breaking an alliance against the long-term cost of being seen as untrustworthy (see Section 17.6). If the game is not zero-sum, cooperation can occur with only two players: if a terminal state has utilities $(1000,1000)$ and 1000 is the maximum for each, both players do everything possible to reach it.

### 6.3 Alpha-beta pruning (p.196)

Minimax must examine a number of states exponential in the number of moves. The exponent cannot be eliminated, but it can **effectively be cut in half**: the correct minimax decision can be computed without looking at every node.

Back to Figure 6.2: after examining part of the tree we can identify the minimax decision **without ever evaluating two of the leaf nodes**. Formally, let the two unevaluated successors of $C$ be $x,y$ and $z=\min(x,y)$:

$$\text{MINIMAX-VALUE}(root)=\max(\min(3,12,8),\ \min(2,x,y),\ \min(14,5,2))=\max(3,z,2)=3$$

so the root value, hence the decision, is **independent of the pruned leaves**.

Figure 6.5 narrates the stages: (a) first leaf under $B$ is 3 → $B\le 3$; (b) second leaf 12, MIN avoids it, $B\le 3$; (c) third leaf 8, all successors seen → $B=3$, so root $\ge 3$ because MAX has a choice worth 3; (d) first leaf under $C$ is 2 → $C\le 2$; since $B$ is worth 3, MAX would never choose $C$, so "there is no point in looking at the other successors of $C$" — this is alpha-beta pruning; (e) first leaf under $D$ is 14 → $D\le 14$, still above MAX's best alternative, so keep exploring, and now the root is bounded above by 14; (f) second successor 5, keep exploring; third successor 2 → $D=2$; the decision is to move to $B$ for value 3.

**General principle** (Figure 6.6): consider node $n$ where Player has a choice of moving to it. If Player has a better choice $m$ at the parent of $n$ **or at any choice point further up**, then $n$ will never be reached in actual play; once enough of $n$'s descendants have been examined to conclude this, $n$ can be pruned.

Because minimax is depth-first, only nodes along a single path need be considered. The two parameters are:

- $\alpha$ = the value of the **best (highest-value) choice found so far at any choice point along the path for MAX**;
- $\beta$ = the value of the **best (lowest-value) choice found so far at any choice point along the path for MIN**.

$\alpha$/$\beta$ are updated as the search proceeds, and the remaining branches at a node are pruned (the recursive call terminates) **as soon as the value of the current node is known to be worse than the current $\alpha$ or $\beta$ value for MAX or MIN respectively** — i.e. prune when $v\ge\beta$ at a MAX node, and when $v\le\alpha$ at a MIN node.

```
function ALPHA-BETA-SEARCH(state) returns an action
  inputs: state, current state in game
  v ← MAX-VALUE(state, −∞, +∞)
  return the action in SUCCESSORS(state) with value v

function MAX-VALUE(state, α, β) returns a utility value
  inputs: state, current state in game
          α, the value of the best alternative for MAX along the path to state
          β, the value of the best alternative for MIN along the path to state
  if TERMINAL-TEST(state) then return UTILITY(state)
  v ← −∞
  for a, s in SUCCESSORS(state) do
    v ← MAX(v, MIN-VALUE(s, α, β))
    if v ≥ β then return v
    α ← MAX(α, v)
  return v

function MIN-VALUE(state, α, β) returns a utility value
  inputs: state, current state in game
          α, the value of the best alternative for MAX along the path to state
          β, the value of the best alternative for MIN along the path to state
  if TERMINAL-TEST(state) then return UTILITY(state)
  v ← +∞
  for a, s in SUCCESSORS(state) do
    v ← MIN(v, MAX-VALUE(s, α, β))
    if v ≤ α then return v
    β ← MIN(β, v)
  return v
```
(nguồn: 06_adversarial_search.md, trang 199 = Figure 6.7)

The routines are identical to those of Figure 6.3 except for the two lines in each that maintain $\alpha$ and $\beta$ (plus the bookkeeping to pass them along).

**Move ordering matters.** In Figure 6.5(e),(f) no successor of $D$ could be pruned because the worst successors (from MIN's point of view) were generated first; if the third had come first, the other two could have been pruned. If successors can be examined best-first, alpha-beta examines only $O(b^{m/2})$ nodes instead of $O(b^m)$: the **effective branching factor becomes $\sqrt{b}$ instead of $b$ — for chess, 6 instead of 35**, i.e. alpha-beta looks ahead roughly **twice as far** in the same time. With random ordering the count is roughly $O(b^{3m/4})$ for moderate $b$. For chess a simple ordering function (captures first, then threats, then forward moves, then backward moves) comes within about a factor of 2 of the best case; adding dynamic schemes (try first the moves that were best last time) gets quite close to the theoretical limit (Knuth & Moore's $O((b/\log b)^d)$ applies only for $b>1000$ or so).

**Transpositions.** Repeated states arise from different permutations of the move sequence reaching the same position — e.g. $[a_1,b_1,a_2,b_2]$ and $[a_1,b_2,a_2,b_1]$. Store the evaluation in a **transposition table** (essentially the closed list of GRAPH-SEARCH, p.83) the first time it is met. Effect can be dramatic — "sometimes as much as doubling the reachable search depth in chess" — though at a million nodes per second not all can be kept, so strategies are needed to choose the most valuable entries.

### 6.4 Imperfect, real-time decisions (p.200)

Alpha-beta still searches all the way to terminal states for part of the space, which is impractical because moves must be made in minutes. Shannon's 1950 paper proposed cutting the search off earlier and applying a **heuristic evaluation function** to states, effectively turning nonterminal nodes into terminal leaves: replace the utility function by `EVAL` (an estimate of the position's utility) and the terminal test by a **cutoff test**.

**Evaluation functions.** An evaluation function returns an estimate of the **expected utility** of the game from a position, just as heuristics estimate distance to the goal. Three design requirements: (1) it should **order terminal states the same way as the true utility function**, else the agent may pick suboptimal moves even with full lookahead; (2) computation must not take too long (it could call MINIMAX-DECISION as a subroutine, but that defeats the purpose); (3) for nonterminal states it should be **strongly correlated with the actual chances of winning**. "Chances of winning" is apt because cutoff at nonterminal states induces uncertainty from **computational, not informational, limitations**.

Most evaluation functions compute **features** of the state (e.g. number of pawns per side). Features define equivalence classes of states; a category usually contains wins, draws and losses, and the function can return a value reflecting the proportion of each outcome. If experience says 72% of states in a category lead to a win (+1), 20% to a loss (−1) and 8% to a draw (0), a reasonable evaluation is the weighted average (**expected value**):

$$(0.72\times +1)+(0.20\times -1)+(0.08\times 0)=0.52$$

Only the ordering need match, not the actual expected values. In practice this analysis needs too many categories, so most functions compute a numerical contribution per feature and combine them — a **weighted linear function**:

$$\text{EVAL}(s)=w_1 f_1(s)+w_2 f_2(s)+\dots+w_n f_n(s)=\sum_{i=1}^{n} w_i f_i(s)$$

For chess: pawn = 1, knight or bishop = 3, rook = 5, queen = 9; "good pawn structure" and "king safety" might be worth half a pawn each. A secure advantage equivalent to a pawn gives a substantial likelihood of winning; three pawns "should give almost certain victory" (Figure 6.8). The linear form assumes **independence of features** — assigning 3 to a bishop ignores that bishops are stronger in the endgame — so current programs also use **nonlinear combinations** (a bishop pair worth more than twice a single bishop; a bishop worth more in the endgame). Features and weights are not part of the rules of chess: they come from centuries of human experience, and where such experience is unavailable they can be estimated by the machine-learning techniques of Chapter 18 (which, applied to chess, confirmed that a bishop is worth about three pawns).

**Cutting off search.** Replace the two lines of Figure 6.7 mentioning `TERMINAL-TEST` with

```
if CUTOFF-TEST(state, depth) then return EVAL(state)
```

and add bookkeeping so depth increases on each recursive call. The simplest cutoff is a **fixed depth limit** $d$ (also returning true for all terminal states), with $d$ chosen so the time used does not exceed the rules; a more robust approach is **iterative deepening** (Chapter 3), returning the move from the deepest completed search when time runs out. Fixed-depth cutoffs can be badly wrong: with a material-counting evaluation, the position of Figure 6.8(b) (Black ahead a knight and two pawns) is reported as won for Black, but White's next move captures Black's queen — visible only one ply deeper. Hence the evaluation function should be applied only to **quiescent** positions, i.e. those unlikely to exhibit wild swings in value soon; **nonquiescent** positions (where favourable captures are available) are expanded further. This extra search is **quiescence search**, sometimes restricted to certain move types (e.g. captures) that quickly resolve the uncertainty.

The **horizon effect** is harder to eliminate: it arises when the program faces a damaging move by the opponent that is ultimately unavoidable. In Figure 6.9 Black is ahead in material, but if White advances a pawn from the seventh to the eighth row it queens and wins easily. Black can postpone this for **14 ply** by checking with the rook, but the pawn queens inevitably; fixed-depth search believes the stalling moves have avoided queening — the queening move is pushed **"over the search horizon"**. Deeper searches make the effect rarer (very long delaying sequences are rare). **Singular extensions** — a move that is "clearly better" than all other moves in a position — can search beyond the normal depth limit cheaply because the branching factor is 1 (quiescence search can be seen as a variant of singular extensions); in Figure 6.9 a singular-extension search finds the eventual queening move provided Black's checks and White's king moves are identified as clearly better.

**Forward pruning** means some moves at a node are pruned immediately without further consideration (humans consciously consider only a few moves). It is **dangerous**: there is no guarantee the best move is not pruned away, which is disastrous near the root because the program will occasionally miss "obvious" moves. It is safe in special situations — two symmetric or otherwise equivalent moves need only one representative — or for nodes deep in the tree.

**Putting it together.** Assume an evaluation function, a cutoff test with quiescence search, a large transposition table, and about a million nodes per second generated and evaluated on a PC, allowing roughly **200 million nodes per move** under standard time controls (**three minutes per move**). With $b\approx 35$, $35^5\approx 50$ million, so minimax looks ahead only about **five plies** — beatable by an average human who occasionally plans six to eight plies. Alpha-beta reaches about **10 ply**, an expert level; Section 6.7's additional pruning techniques extend the effective depth to roughly **14 plies**; grandmaster status needs an extensively tuned evaluation function and a large database of optimal opening and endgame moves (and it would not hurt to have a supercomputer).

### 6.5 Games that include an element of chance (p.204)

Backgammon combines luck and skill: dice are rolled at the start of a player's turn to determine legal moves. In Figure 6.10 White has rolled 6-5 and has four legal moves: **(5-10, 5-11), (5-11, 19-24), (5-10, 10-16), (5-11, 11-16)** (as printed; the goal is to move all pieces off the board, White clockwise toward 25, Black counterclockwise toward 0; a single opposing piece is captured and must start over). White does not know what Black will roll, so a standard game tree cannot be built: the tree must include **chance nodes** (circles in Figure 6.11), whose branches are labelled with the roll and its probability.

There are **36 ways to roll two dice**, all equally likely, but only **21 distinct rolls** because 6-5 is the same as 5-6. The six doubles (1-1 … 6-6) each have probability **1/36**; the other 15 distinct rolls **1/18** each.

Resulting positions have no definite minimax values; we can only compute the **expected value** over dice rolls. This generalises the minimax value to the **expectiminimax value**:

$$
\text{EXPECTIMINIMAX}(n)=
\begin{cases}
\text{UTILITY}(n) & n \text{ terminal}\\
\max_{s\in\text{SUCCESSORS}(n)} \text{EXPECTIMINIMAX}(s) & n \text{ MAX node}\\
\min_{s\in\text{SUCCESSORS}(n)} \text{EXPECTIMINIMAX}(s) & n \text{ MIN node}\\
\sum_{s\in\text{SUCCESSORS}(n)} P(s)\cdot\text{EXPECTIMINIMAX}(s) & n \text{ chance node}
\end{cases}
$$

where the successor function for a chance node augments the state with each possible dice roll and $P(s)$ is the probability of that roll. The equations are backed up recursively to the root exactly as in minimax; the algorithm itself is left as an exercise (Exercise 6.6).

**Position evaluation with chance nodes.** One might think backgammon evaluation functions are just like chess ones (higher score for better positions). But Figure 6.12 shows the opposite: with leaf values $[1,2,3,4]$ move $A_1$ is best; with $[1,210,30,400]$ move $A_2$ is best — *the program behaves totally differently if the scale of some evaluation values changes*. To avoid this sensitivity, **the evaluation function must be a positive linear transformation of the probability of winning from a position** (or, more generally, of the expected utility of the position). This is an important general property whenever uncertainty is involved (Chapter 16). Exercise 6.7 asks for the proof that with $x\mapsto ax+b$, $a>0$, the choice of move is unchanged even with chance nodes.

**Complexity.** If all future dice rolls were known, the game would be an ordinary game solved by minimax in $O(b^m)$. Because expectiminimax also considers all dice-roll sequences it takes

$$O(b^m n^m)$$

where $n$ is the number of distinct rolls. Even with depth limited to small $d$, the extra cost makes looking far ahead unrealistic: in backgammon $n=21$ and $b$ is usually around 20 (but can be as high as 4000 for dice rolls that are doubles), so **three plies is probably all we could manage**. Intuition: alpha-beta's advantage is ignoring future developments that will not happen under best play, so it concentrates on likely occurrences; with dice there are no likely sequences of moves, because for those moves to occur the dice would have to come out right first. This is general whenever uncertainty enters: possibilities multiply enormously and detailed plans become pointless because the world probably will not play along.

**Pruning chance nodes.** It *is* possible. The analysis for MIN and MAX nodes is unchanged; chance nodes can be pruned by putting **bounds on the possible values of the utility function**. The value of a chance node is the average of its children, which could be anything until all rolls are seen — but if all utility values lie between, say, **+3 and −3**, leaf values are bounded and an upper bound on the chance node can be derived without looking at all its children. (Ballard's \*-alpha-beta, Exercise 6.6, is the corresponding algorithm.)

**Card games.** Focus on games where cards are dealt randomly at the start, each player receiving a hand invisible to the others: bridge, whist, hearts, some forms of poker. At first sight these look like dice games with all dice rolled at the beginning — a useful but "quite wrong" observation. The four-card two-handed bridge example (all cards visible), MAX to play first:

- MAX: ♠6 ♠6 ♦4 ♣8; MIN: ♥4 ♠2 ♣4 ♠10 ♣5
- MAX leads ♠9; MIN must follow suit, plays ♠10 and wins; MIN leads ♠2; MAX has no spades, throws ♦6 (the other two cards are winners); MAX wins the last two tricks → tied 2-2. MAX's lead of ♠9 is optimal (a variant of minimax, Exercise 6.12).
- Replace MIN's ♥4 by ♦4: play is entirely symmetric, MAX throws ♥6 on the second trick, again 2-2, again ♠9 is optimal.

Now hide one of MIN's cards: MAX knows MIN has either hand but not which, and reasons "♠9 is optimal against hand 1 and against hand 2, so it must be optimal now". This is **"averaging over clairvoyancy"**: evaluate an action for each possible deal, then average with the deal probabilities. The book's counter-story:

- **Day 1**: Road A → heap of gold; Road B → fork: left = jewels, right = run over by a bus.
- **Day 2**: Road A → heap of gold; Road B → fork: right = jewels, left = run over by a bus.
- **Day 3**: Road A → heap of gold; Road B → fork: guess correctly = jewels, guess incorrectly = run over by a bus.

Taking Road B on Days 1 and 2 is reasonable; nobody sane takes it on Day 3, yet that is exactly what averaging over clairvoyancy recommends ("Road B is optimal in Day 1 and Day 2, therefore optimal on Day 3"). Back in the card game: after MAX leads ♠9 and MIN wins with ♠10 and leads ♠2, MAX is "at the fork in the road without any instructions": throwing ♥6 loses if MIN still holds ♥4; throwing ♦6 loses if MIN still holds ♦4. So leading ♠9 first gives MAX a **50% chance of losing**, whereas playing ♥6 and ♦6 first would guarantee a tie.

The lesson: when information is missing, one must consider **what information one will have at each point in the game**. MAX's algorithm wrongly assumes play proceeds as if all cards were visible in each deal, i.e. that all future uncertainty will be resolved when the time comes; it will also never decide to gather information (or signal to a partner), although in bridge it is often good to play a card that reveals something about the opponents' cards or tells one's partner about one's own. Optimal algorithms for imperfect-information games search **belief states** (beliefs about who holds which cards, with probabilities) rather than world states; this is explained properly in Chapter 17, which also stresses that in such games it is best to give away as little information as possible and often best to act **unpredictably** — "this is why restaurant hygiene inspectors do random inspection visits."

### 6.6 State-of-the-art game programs (p.209)

Framing: "game playing is to AI as Grand Prix motor racing is to the car industry" — blindingly fast, well-tuned machines incorporating advanced engineering, but not much use for doing the shopping. Some researchers consider game playing irrelevant to mainstream AI; it continues to generate excitement and innovations adopted by the wider community.

- **Chess.** Herbert Simon predicted in 1957 that within 10 years computers would beat the human world champion. Forty years later **Deep Blue** defeated **Garry Kasparov** in a six-game exhibition match — "Simon was wrong, but only by a factor of 4." Kasparov on Game 2: "we saw something that went well beyond our wildest expectations … The machine refused to move to a position that had a decisive short-term advantage — showing a very human sense of danger." Deep Blue was developed by **Murray Campbell, Feng-Hsiung Hsu and Joseph Hoane** at IBM, building on the **Deep Thought** design from Carnegie Mellon: a parallel computer with **30 IBM RS/6000 processors** running the "software search" and **480 custom VLSI chess processors** doing move generation (including ordering), the "hardware search" for the last few levels, and leaf evaluation. It searched **126 million nodes per second on average, peak 330 million**, generated **up to 30 billion positions per move**, reaching **depth 14 routinely**; the heart is iterative-deepening alpha-beta with a transposition table, and the key to success was extending beyond the depth limit for **forcing/forced** lines (in some cases **depth 40**). The evaluation function had **over 8000 features**, many describing highly specific piece patterns; an **opening book of about 4000 positions** and a database of **700,000 grandmaster games** were used, plus a large endgame database of solved positions containing **all positions with five pieces and many with six**. The IBM view that hardware was decisive is countered by Deep Blue's creators (search extensions and evaluation were also critical), and by the fact that programs on standard PCs have won **every World Computer-Chess Championship since 1992**, often beating massively parallel opponents searching 1000 times more nodes, using pruning heuristics that reduce the effective branching factor to **less than 3**. The most important is the **null move heuristic** (a shallow search in which the opponent moves twice at the beginning gives a good lower bound, allowing alpha-beta pruning without a full-depth search); **futility pruning** helps decide in advance which moves will cause a beta cutoff. Deep Blue's team declined a rematch; in **2002 FRITZ** drew an eight-game match with world champion **Vladimir Kramnik** on an ordinary PC under conditions much more favourable to the human, and Kramnik commented "It is now clear that the top program and the world champion are approximately equal."
- **Checkers.** From **1952 Arthur Samuel** (IBM, in his spare time) built a checkers program that **learned its own evaluation function by playing itself thousands of times** (Chapter 21). After a few days' self-play it improved beyond Samuel's own level; in **1962** it defeated **Robert Nealy**, a "blind checkers" champion, through an error on his part — not evidence that computers were superior to people, but remarkable given an **IBM 704 with 10,000 words of main memory**, magnetic tape, and a **.000001-GHz processor**. **Jonathan Schaeffer** and colleagues later built **Chinook** (regular PCs, alpha-beta search) using a precomputed database of **all 444 billion positions with eight or fewer pieces**, making endgame play flawless. Chinook was second in the **1990 U.S. Open** and earned the right to challenge **Marion Tinsley**, world champion for over 40 years who had lost only **three games** in that time. In the first match Tinsley suffered his **fourth and fifth** losses but won **20.5–18.5**. The **August 1994** championship match ended prematurely when Tinsley withdrew for health reasons; Chinook became official world champion. Schaeffer believes the endgame database could be enlarged until forward search always reaches solved positions, i.e. checkers completely solved (**Chinook has announced a win as early as move 5**). Such exhaustive analysis can be done by hand for **3×3 tic-tac-toe** and by computer for **Qubic (4×4×4 tic-tac-toe)**, **Go-Moku (five in a row)** and **Nine-Men's Morris** (Gasser, 1998). **Ken Thompson and Lewis Stiller (1992)** solved all **five-piece** and some **six-piece** chess endgames, publishing them on the Internet; Stiller found a forced mate requiring **262 moves**, causing consternation because the rules require "progress" within **50 moves**.
- **Othello** (Reversi). Smaller search space (usually **5 to 15** legal moves) but evaluation expertise had to be built from scratch. In **1997 Logistello** (Buro, 2002) beat human world champion **Takeshi Murakami 6–0**; humans are generally acknowledged to be no match for computers at Othello.
- **Backgammon.** Because of dice uncertainty, most work went into the evaluation function. **Gerry Tesauro (1992)** combined Samuel's reinforcement learning with neural networks (Chapter 20) to produce a remarkably accurate evaluator used with search to **depth 2 or 3**; after more than **a million training games** against itself, **TD-GAMMON** is reliably ranked among the **top three players in the world**, and its opinions on opening moves have in some cases radically altered received wisdom.
- **Go.** The most popular board game in Asia; the board is **19×19** so the **branching factor starts at 361**, too daunting for regular search. Up to 1997 there were no competent programs; now programs often play respectable moves, mostly combining **pattern recognition** with **limited search** (local capture checks). The strongest at the time of writing are probably **Chen Zhixing's Goemate** and **Michael Reiss' Go4++**, each rated around **10 kyu** (weak amateur). Success may come from integrating local reasoning about the many loosely connected **"subgames"** into which Go decomposes — techniques of enormous value for intelligent systems generally.
- **Bridge.** A game of **imperfect information** and multiplayer (four players in two teams); optimal play can include information-gathering, communication, bluffing and careful weighing of probabilities. **Bridge Baron** (Smith et al., 1998) won the **1997** computer bridge championship; it does not play optimally but is one of the few successful systems to use complex, hierarchical **plans** (Chapter 12) with ideas such as finessing and squeezing. **GIB** (Ginsberg, 1999) won the **2000** championship decisively, using averaging over clairvoyancy with two crucial modifications: it examines a **random sample of 100** arrangements instead of all (of which there can be **up to 10 million**), and uses **explanation-based generalization** to compute and cache general rules for optimal play in standard situations, enabling it to solve each deal exactly. Its tactical accuracy compensates for inability to reason about information; it finished **12th of 35** in the par contest at the **1998** human world championship.

### 6.7 Discussion (p.212)

Because optimal decisions are intractable in most games, all algorithms make assumptions and approximations. The standard approach (minimax + evaluation functions + alpha-beta) dominates tournament play, partly because it was proposed so early and developed intensively; some believe this has divorced game playing from mainstream AI.

- **Minimax with imperfect evaluations.** Minimax selects an optimal move **provided the leaf evaluations are exactly correct**. In reality evaluations are crude estimates with large errors. In Figure 6.13 minimax picks the right-hand branch, yet the left branch's true value is quite likely higher: the choice relies on 100, 101, 102 and 100 all being better than 99, while the sibling labelled 1000 suggests 99 might really be higher. One remedy is an evaluation returning a **probability distribution** over values, combining distributions statistically — but sibling values are usually highly correlated, making this expensive and requiring hard-to-obtain information.
- **The search algorithm itself.** Alpha-beta is designed not just to select a good move but to compute **bounds on the values of all legal moves**, which is often unnecessary: with only one legal move it still generates and evaluates a large, totally useless tree. Inserting a test merely hides the problem — many of alpha-beta's calculations are largely irrelevant. In a "clear favourite" situation (one fine move, the rest obviously disastrous) it is better to decide quickly and save time for harder positions. This leads to the **utility of a node expansion**: a good algorithm selects expansions of high utility (likely to reveal a significantly better move) and stops when no expansion's utility exceeds its cost. This also covers symmetric moves, where no amount of search distinguishes them.
- **Metareasoning** — reasoning about what computations to do — applies to any kind of reasoning: all computations serve better decisions, all have costs, and all have some likelihood of improving decision quality. Alpha-beta embodies the simplest kind (a theorem that certain branches can be ignored without loss); Chapter 16 makes these ideas precise and implementable.
- **Nature of search.** Heuristic and game search generate sequences of concrete states and apply an evaluation function — clearly not how humans play. In chess one often has a goal in mind (e.g. trapping the opponent's queen) and selectively generates plausible plans; goal-directed reasoning or planning sometimes eliminates combinatorial search altogether (Part IV). **David Wilkins' (1980) PARADISE** is the only program to have used goal-directed reasoning successfully in chess, solving some problems requiring an **18-move combination**. There is as yet no good understanding of how to combine the two kinds of algorithm robustly; a fully integrated system would be a significant achievement for AI generally, being a good basis for a general intelligent agent.

### 6.8 Summary (p.214)

The book's own seven points: a game is defined by initial state, legal actions, terminal test and utility function; in two-player zero-sum perfect-information games minimax selects optimal moves by depth-first enumeration; alpha-beta computes the same move far more efficiently by eliminating provably irrelevant subtrees; usually the whole tree is infeasible even with alpha-beta, so search must be cut off and an evaluation function applied; games of chance are handled by averaging a chance node's children weighted by probability; optimal play in imperfect-information games requires reasoning about current and future **belief states**, approximated by averaging an action's value over configurations of missing information; and programs can match or beat the best humans at checkers, Othello and backgammon and are close behind at bridge, one program has beaten the world chess champion in an exhibition match, while programs remain at amateur level in Go.

## Số liệu & dữ kiện (Numbers & facts)

| Item | Value | Source (PDF p.) |
|---|---|---|
| Chess average branching factor | about 35 | 191 |
| Chess game length used for the estimate | 50 moves by each player | 191 |
| Size of the chess search **tree** | about $35^{100}$ or $10^{154}$ nodes | 191 |
| Size of the chess search **graph** | "only" about $10^{40}$ distinct nodes | 191 |
| Chess outcome utilities | win +1, loss −1, draw 0 | 192 |
| Backgammon payoff range | +192 to −192 | 192 |
| Terminal utilities in the Figure 6.2 example | range from 2 to 14 | 192 |
| Minimax root value / best move (Figure 6.2) | 3 / $a_1$ | 193–194 |
| Minimax time complexity | $O(b^m)$ | 194 |
| Minimax space complexity | $O(bm)$ all successors at once; $O(m)$ one at a time | 194 |
| Alpha-beta best-case nodes | $O(b^{m/2})$; effective branching factor $\sqrt{b}$ | 198 |
| Alpha-beta effective branching factor in chess | 6 instead of 35 | 198 |
| Alpha-beta with random ordering | about $O(b^{3m/4})$ for moderate $b$ | 198 |
| Knuth & Moore asymptotic (random ordering) | $O((b/\log b)^d)$, accurate only for $b>1000$ | 216 |
| Alpha-beta lookahead advantage | roughly twice as deep as minimax in the same time | 198 |
| Evaluation example (win/loss/draw proportions) | 72% / 20% / 8% → expected value 0.52 | 201 |
| Chess material values | pawn 1, knight or bishop 3, rook 5, queen 9 | 201 |
| Node generation rate assumed for a PC | about 1 million nodes per second | 204 |
| Nodes per move under standard time control | roughly 200 million | 204 |
| Standard time control | three minutes per move | 204 |
| $35^5$ | about 50 million | 204 |
| Depth reached by minimax / alpha-beta / extra pruning | about 5 ply / about 10 ply / roughly 14 ply | 204 |
| Distinct backgammon rolls | 36 ways, 21 distinct; doubles 1/36, others 1/18 | 206 |
| Backgammon $n$ and typical $b$ | $n=21$; $b$ usually around 20, up to 4000 in some doubles situations | 207 |
| Practical backgammon search depth | three plies | 207 |
| Expectiminimax complexity | $O(b^m n^m)$ | 206 |
| Bounded utilities used for chance-node pruning | example bound +3 to −3 | 207 |
| Deep Blue hardware | 30 IBM RS/6000 + 480 custom VLSI chess processors | 210 |
| Deep Blue speed | 126 million nodes/s average, 330 million peak | 210 |
| Deep Blue positions per move / routine depth | up to 30 billion / depth 14 (up to depth 40 in some lines) | 210 |
| Deep Blue evaluation features | over 8000 | 210 |
| Deep Blue opening book / games database | about 4000 positions / 700,000 grandmaster games | 210 |
| Deep Blue endgame database | all five-piece and many six-piece positions | 210 |
| Deep Blue - Kasparov | six-game exhibition match, 1997 | 209 |
| World Computer-Chess Championship | PC programs won every championship since 1992 | 210 |
| Effective branching factor of modern PC programs | less than 3 | 210 |
| FRITZ - Kramnik (2002) | eight games, draw | 210 |
| Samuel's checkers hardware (IBM 704) | 10,000 words main memory, .000001-GHz processor | 211 |
| Chinook endgame database | all 444 billion positions with eight or fewer pieces | 211 |
| Chinook - Tinsley first match | Tinsley won 20.5–18.5 (his 4th and 5th career losses) | 211 |
| Tinsley record | world champion over 40 years, only three losses in that time | 211 |
| Chinook world championship match | August 1994, ended when Tinsley withdrew | 211 |
| Stiller's forced mate | 262 moves (50-move rule concerns) | 211 |
| Othello branching | usually 5 to 15 legal moves | 211 |
| Logistello - Murakami (1997) | 6–0 | 211 |
| TD-GAMMON training | more than a million self-play games; search depth 2 or 3; top three in the world | 211 |
| Go board / initial branching factor | 19×19 / 361 | 211 |
| Strongest Go programs at the time | Goemate (Chen Zhixing), Go4++ (Michael Reiss), about 10 kyu | 212 |
| GIB sample size / full deal count | 100 random arrangements / up to 10 million | 212 |
| GIB par contest 1998 | 12th in a field of 35 | 212 |
| Bridge Baron | won the 1997 computer bridge championship | 212 |
| PARADISE (Wilkins, 1980) | solved chess problems requiring an 18-move combination | 214 |
| Horizon-effect delay | 14 ply of rook checks | 203 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Minimax optimality is conditional.** The definition of optimal play assumes MIN also plays optimally and maximises MAX's worst case; against suboptimal opponents MAX does better, but strategies tuned to suboptimal opponents necessarily do worse against optimal ones (p.194, Exercise 6.2).
2. **Minimax assumes exact leaf values.** With approximate evaluations minimax may be *less* reliable than the evaluation function itself (Beal 1980; Nau 1980, 1983); Figure 6.13 is the counterexample (p.184, p.217).
3. **Alpha-beta gives no gain without ordering.** Its speed-up is "highly dependent on the order in which the successors are examined"; with adversarial ordering nothing is pruned (p.198–199).
4. **Alpha-beta computes bounds nobody asked for.** In "clear favourite" or symmetric positions it wastes effort; hence metareasoning (p.184).
5. **Evaluation functions must order terminal states correctly** or the agent may choose suboptimal moves even with full lookahead; and they must be cheap (p.200).
6. **Linear evaluation assumes feature independence** — explicitly a "very strong assumption" (a bishop is worth more in the endgame) (p.201).
7. **Fixed-depth cutoffs are unsound** without quiescence search (Figure 6.8(b) example); the **horizon effect** is "more difficult to eliminate" and cannot be removed by quiescence search alone (p.203).
8. **Forward pruning is dangerous** — no guarantee the best move survives; "can be disastrous if applied near the root" (p.203).
9. **With chance nodes the scale of the evaluation matters.** A mere order-preserving transformation can change the best move (Figure 6.12); the evaluation must be a positive linear transformation of win probability/expected utility (p.206).
10. **Chance makes deep search pointless**, not merely expensive: there are no likely move sequences because the dice must cooperate; three plies is realistic for backgammon (p.207).
11. **Chance-node pruning requires bounded utilities**; without bounds the average of unexamined children is unbounded (p.207).
12. **"Averaging over clairvoyancy" is wrong** — the Day 3 Road B story, and the bridge example where the "obviously optimal" ♠9 lead gives a 50% chance of losing. Correct treatment needs belief states, and such play may include information gathering, signalling and deliberate unpredictability (p.208–209).
13. **Transposition tables cannot hold everything** at a million nodes per second; strategies must choose which entries to keep (p.200).
14. **Multiplayer values are vectors, not scalars**; alliances and reputation effects mean the two-player analysis does not carry over (p.195–196).
15. **Non-zero-sum games can reward cooperation** even between two players (p.196), in which case alpha-beta pruning may be impossible if terminal utilities are unconstrained (Exercise 6.15).
16. **Loops break minimax.** Exercise 6.3 constructs a game with loop states that the standard minimax algorithm cannot handle; Exercise 6.5 asks for a formal proof of alpha-beta correctness, so pruning is only justified by the theorem, not by intuition.
17. **OCR damage in the raw source.** In the raw extraction the minimax/alpha-beta pseudo-code and the equations of Figure 6.7 are mangled (`v +- -00`, `IF u 2 /3`, `t`/`+-` for assignment, `a`/`/3` for $\alpha$/$\beta$, `MAx`/`MIN` case errors). The code above restores the printed text; variable names follow the book ($v$, not $u$). Extracted numerals "35 loo or 10 154" and "10 40" were read as $35^{100}\approx10^{154}$ and $10^{40}$. `I92`/`+I92`/`-192` were read as +192/−192. `05`/`1  I` style artefacts in the backgammon move list were read as printed in Figure 6.10.

## Nguồn gốc (Provenance)

- Primary: `raw/book/chapters/06_adversarial_search.md` — Chapter 6, PDF pages 190–222 (book pages 161–193), extracted from the AIMA 2nd-edition PDF (1112 pp.).
- Section headings, figures and page numbers were taken from the running heads and section headers in the raw text: `Section 6.2. Optimal Decisions in Games 163` (PDF 192), `Section 6.3. Alpha-Beta Pruning 167` (PDF 196), `Section 6.4. Imperfect, Real-Time Decisions 171` (PDF 200), `Section 6.5. Games That Include an Element of Chance 175` (PDF 204), `Section 6.6. State-of-the-Art Game Programs 181` (PDF 210), `Section 6.7. Discussion 183` (PDF 212), `Section 6.8. Summary 185` (PDF 214), `BIBLIOGRAPHICAL AND HISTORICAL NOTES` (PDF 215), exercises 6.1–6.16 (PDF 218–222).
- Figures referenced: 6.1 tic-tac-toe tree (PDF 193), 6.2 two-ply tree (PDF 193), 6.3 minimax algorithm (PDF 195), 6.4 three-player tree (PDF 195), 6.5 alpha-beta stages (PDF 197), 6.6 general case (PDF 198), 6.7 alpha-beta algorithm (PDF 199), 6.8 two chess positions (PDF 202), 6.9 horizon effect (PDF 204), 6.10 backgammon position (PDF 205), 6.11 backgammon game tree (PDF 206), 6.12 order-preserving transformation (PDF 207), 6.13 minimax-inappropriate tree (PDF 213), 6.14 four-square game (PDF 219), 6.15 alpha-beta correctness figure (PDF 220).
- All page references in this file are PDF page numbers; book page = PDF page − 29.

## Chủ đề liên quan (Related)

- [02_intelligent_agents.md](02_intelligent_agents.md) — multiagent environments, cooperative vs competitive, agent types (reflex agent with state).
- [03_solving_problems_by_searching.md](03_solving_problems_by_searching.md) — search trees, `BACKTRACKING-SEARCH`, repeated states, iterative deepening, `GRAPH-SEARCH` closed list.
- [04_informed_search.md](04_informed_search.md) — pruning, A\*, heuristics, depth-first branch-and-bound (alpha-beta is its two-player analog).
- [12_planning_real_world.md](12_planning_real_world.md) — hierarchical plans used by Bridge Baron; goal-directed reasoning.
- `16_making_simple_decisions.md` — expected utility, why evaluation functions must be linear in probability of winning, metareasoning and the value of computation (Chapter 16).
- `17_making_complex_decisions.md` — game theory proper, mixed/randomised strategies, belief-state (POMDP) algorithms for imperfect-information games (Chapter 17).
- `18_learning_from_observations.md` / `21_reinforcement_learning.md` — learning evaluation-function weights (Samuel, TD-GAMMON) (Chapters 18 and 21).
- `20_statistical_learning.md` — neural networks used by TD-GAMMON (Chapter 20).

> Ghi chú của người biên soạn (ngoài nguồn): tại thời điểm biên soạn, các chương 14–27 chưa có file topic trong thư mục `topics/`; chúng được tham chiếu bằng tên chương/file dự kiến thay vì liên kết để tránh link hỏng.
