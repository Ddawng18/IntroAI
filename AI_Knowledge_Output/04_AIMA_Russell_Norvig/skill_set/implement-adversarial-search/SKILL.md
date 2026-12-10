---
name: implement-adversarial-search
description: Implement and verify minimax / alpha-beta (and expectiminimax) game search for a two-player zero-sum game with perfect information, following AIMA 2e Chapter 6. Use when you must add or debug an optimal-move engine, a game AI, an evaluation function with cutoff search, or when alpha-beta pruning is missing, wrong, or slower than minimax.
---

# Mục tiêu (Objective)

Produce a **correct, tested, optimal-move engine** for a two-player zero-sum game with perfect information, mirroring the algorithms of AIMA 2e Chapter 6 exactly:

1. `MINIMAX-DECISION` / `MAX-VALUE` / `MIN-VALUE` (Figure 6.3) — the reference semantics;
2. `ALPHA-BETA-SEARCH` / `MAX-VALUE(α,β)` / `MIN-VALUE(α,β)` (Figure 6.7) — same move, exponentially less work;
3. optional `EXPECTIMINIMAX` (Section 6.5) when the game has chance nodes;
4. optional depth-limited search with `EVAL` + `CUTOFF-TEST` + quiescence (Section 6.4).

The deliverable is accepted only when alpha-beta returns **exactly the same move and value as minimax** on every test tree, and the test suite proves it.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Use when**

- The task is a two-player, alternating-move, zero-sum game with perfect information (chess, checkers, tic-tac-toe, Othello, Go-Moku, Kalah…), and you need an optimal or near-optimal move engine.
- You must add pruning, move ordering, a transposition table, a cutoff test with `EVAL`, or quiescence search to an existing engine.
- You must explain or check *why* an engine prunes, or prove that a pruning rule is safe.
- You must handle dice/chance (expectiminimax) or decide whether the standard approach applies at all.

**Do NOT use when**

- The game is **not** zero-sum: minimax's single value per node is invalid; use utility **vectors** (Section 6.2, "Optimal decisions in multiplayer games") and expect that alpha-beta may be unable to prune at all.
- The opponent's moves are hidden (bridge, poker, Stratego): the correct object of search is a **belief state**, not a world state; "averaging over clairvoyancy" is demonstrably wrong (Section 6.5 "Card games"; Chapter 17).
- The game is single-agent search (A\*, IDA\*) or a CSP — different algorithms.
- You only need *any* legal move, or exhaustive solving (endgame tablebases / retrograde analysis) — different techniques.
- The state space is continuous or real-time with continuous actions (tennis, pool) — the standard approach does not transfer (Exercise 6.14).

# Đầu vào cần có (Required inputs)

| Input | Required? | Notes |
|---|---|---|
| Game rules as code: `initial_state()`, `successors(state) -> [(action, state)]`, `terminal_test(state)`, `utility(state)` | **required** | `utility` is always **from MAX's point of view**; high = good for MAX (p.192). |
| `player(state) -> 'MAX' | 'MIN' | 'CHANCE'` | **required** for a generic engine | MAX moves first (p.191). |
| Confirmation the game is zero-sum, deterministic, turn-taking, perfect-information | **required** | If not, stop and re-scope (see "When not to use"). |
| Maximum depth `m` and legal-move count `b` | required for the complexity budget | $O(b^m)$ time for minimax; $O(bm)$ or $O(m)$ space. |
| Time budget per move and node rate (nodes/s) | required for the practical depth | e.g. 3 minutes/move × 1M nodes/s ≈ 200M nodes → ≈5 ply minimax, ≈10 ply alpha-beta. |
| `EVAL(state)` heuristic and `CUTOFF-TEST(state, depth)` | required only for real games | Must order terminal states like the true utility and be cheap (p.200). |
| Move-ordering key | strongly recommended | Determines whether you get $O(b^{m/2})$ or nothing. |
| Chance model: rolls + probabilities | required only for expectiminimax | Successors of a chance node augment the state with each roll. |

# Quy trình từng bước (Step-by-step procedure)

1. **Write the game interface first, before any search.** Implement `initial_state`, `successors`, `terminal_test`, `utility`, `player`. Assert `utility` is measured from MAX's viewpoint and that the game is zero-sum. Sanity-test the interface on a tiny hand-drawn tree whose minimax values you can compute by hand.
2. **Implement plain minimax exactly as printed** (Figure 6.3). Keep the three functions separate (`MINIMAX-DECISION`, `MAX-VALUE`, `MIN-VALUE`) so they can be diffed against alpha-beta later:
   - `MINIMAX-DECISION(state)`: `v ← MAX-VALUE(state)`; return the action in `SUCCESSORS(state)` with value `v`.
   - `MAX-VALUE(state)`: if `TERMINAL-TEST(state)` return `UTILITY(state)`; `v ← −∞`; for each `(a,s)` do `v ← MAX(v, MIN-VALUE(s))`; return `v`.
   - `MIN-VALUE(state)`: same with `+∞` and `MIN(v, MAX-VALUE(s))`.
3. **Record a baseline**: on your test trees, store (best action, value, number of leaves evaluated). Minimax evaluates **all** leaves — that is the denominator of the pruning ratio you will report.
4. **Implement alpha-beta** (Figure 6.7). The only differences from step 2 are two lines per function plus parameter passing:
   - `ALPHA-BETA-SEARCH(state)`: `v ← MAX-VALUE(state, −∞, +∞)`, return the action with value `v`.
   - In `MAX-VALUE(state, α, β)`, after `v ← MAX(v, MIN-VALUE(s, α, β))`: **if `v ≥ β` then return `v`**, then `α ← MAX(α, v)`.
   - In `MIN-VALUE(state, α, β)`, after `v ← MIN(v, MAX-VALUE(s, α, β))`: **if `v ≤ α` then return `v`**, then `β ← MIN(β, v)`.
   - Meaning of the bounds: `α` = best (highest) value found so far at any choice point **along the path** for MAX; `β` = best (lowest) value found so far **along the path** for MIN. Prune exactly when the current node is provably worse than the bound.
   - Pass the **tightest** bound down: at the root, raise `α` after each child, otherwise you lose most of the pruning (a naive "search each child with (−∞,+∞)" implementation evaluates almost every leaf).
5. **Make the root generic if MIN can also be the side to move.** The book's `ALPHA-BETA-SEARCH` assumes MAX moves at the root; when the engine must play as MIN, use a MIN-root wrapper (identical logic with `α`/`β` roles swapped). Do not silently maximise at a MIN root.
6. **Prove equivalence with minimax before optimising further.** Run randomized trees (mixed branching factors 1–4, depths 1–3, leaf values −20..20) and assert `minimax_decision == alpha_beta_search` on the value. This is the single most valuable test: it catches bound-update and inequality-direction bugs.
7. **Add move ordering.** Try likely-best moves first (captures, then threats, then forward moves, then backward moves for chess; the move that was best last time at that node). Report the **effective branching factor** $b_{\text{eff}} = (\text{nodes})^{1/d}$ and compare it with $\sqrt{b}$. Only best-first ordering gives $O(b^{m/2})$; random order gives about $O(b^{3m/4})$.
8. **Add a transposition table** (hash of position → stored value/bounds). Different move permutations reach the same position; the table is "essentially identical to the closed list in GRAPH-SEARCH" and can double the reachable depth in chess. Store bounds, not just values, when a node was searched with a narrow window. Manage memory (you cannot store millions of nodes/s).
9. **Replace `TERMINAL-TEST` with a cutoff test and `UTILITY` with `EVAL`** for real games: `if CUTOFF-TEST(state, depth) then return EVAL(state)`, incrementing depth on each recursive call. Use a fixed depth chosen to fit the time limit, or **iterative deepening** returning the move from the deepest completed search.
10. **Add quiescence search** so `EVAL` is applied only to quiescent positions (e.g. extend capture sequences until no favourable capture remains). Test the Figure 6.8(b) failure mode: a material-only evaluation reports a won position that is actually lost because the queen falls one ply later.
11. **Guard against the horizon effect.** If your engine "avoids" an unavoidable loss by stalling checks, add **singular extensions** (extend a move that is clearly better than all alternatives; branching factor 1, so nearly free). Never rely on **forward pruning** near the root — there is no guarantee the best move survives.
12. **Add chance nodes if the game has dice** (`EXPECTIMINIMAX`): terminal/MAX/MIN as before; a chance node's value is $\sum_s P(s)\cdot\text{EXPECTIMINIMAX}(s)$; complexity becomes $O(b^m n^m)$ with $n$ distinct rolls (backgammon: $n=21$, $b\approx20$, about 3 plies). Remember the evaluation must be a **positive linear transformation of the probability of winning**, otherwise a mere rescaling of leaf values changes the chosen move; chance-node pruning needs bounded utilities.
13. **Package the deliverable**: engine, `EVAL`, cutoff, ordering, transposition table, and the test suite. Record measured numbers (leaves evaluated, pruning ratio, effective branching factor, depth reached, time per move) next to the theoretical predictions.

A runnable reference implementation of steps 1–6 and 10–12, plus 15 acceptance tests, is bundled in `assets/aima_games.py` and `assets/test_aima_games.py`.

# Quy tắc & ràng buộc (Rules & constraints)

- **Alpha-beta must return exactly the minimax move and value.** Any deviation is a bug, not a heuristic. Pruning is allowed only when the node is provably unable to influence the root decision (the justification is the theorem proved in Exercise 6.5, not intuition).
- **Pruning conditions are fixed**: return at a MAX node when `v ≥ β`; return at a MIN node when `v ≤ α`. `α` only ever increases, `β` only ever decreases, and `α < β` on any explored path.
- **Complexities to quote and check**: minimax $O(b^m)$ time, $O(bm)$ space (all successors at once) or $O(m)$ (one at a time); alpha-beta $O(b^{m/2})$ with perfect ordering — effective branching factor $\sqrt{b}$ (chess: 6 instead of 35), roughly twice the lookahead of minimax in the same time; random ordering about $O(b^{3m/4})$; expectiminimax $O(b^m n^m)$.
- **Zero-sum only.** For non-zero-sum or multiplayer games use utility vectors and pick the component of the player to move; do not pretend alpha-beta applies.
- **`EVAL` must order terminal states consistently with the true utility**, must be cheap, and for chance games must be a positive linear transformation of win probability/expected utility.
- **Do not confuse the search with the rules.** Features and weights of `EVAL` are not part of the game's rules; they are heuristic knowledge.
- **Determinism for tests.** Seed all randomness (move ordering tie-breaks, random opponents). Tests must be repeatable.
- **No unbounded recursion on cyclic game graphs.** Standard minimax fails on games with loops (Exercise 6.3); detect repeated states on the current path or restrict to acyclic trees.
- **Budget the depth explicitly, not implicitly.** Choose depth from the measured node rate and the time control; prefer iterative deepening so any interruption still yields a complete-depth move.

# Ví dụ (input → output)

**Example 1 — the two-ply tree of Figure 6.2 (p.193–194).** Input: MAX{a1→B, a2→C, a3→D}; B = MIN over leaves (3, 12, 8); C = MIN over (2, 4, 6); D = MIN over (14, 5, 2).

- Minimax: `min` at B = 3, at C = 2, at D = 2; `max` at root = **3**, best action **a1**; all **9** leaves evaluated.
- Alpha-beta (children in the printed order): B evaluates 3 leaves → α = 3; C evaluates its first leaf **2 ≤ α = 3 → prune**, so only 1 leaf of C; D evaluates 14 (no cutoff, but root is now bounded above by 14), 5, 2 → 3 leaves. Total **7** leaves, **2 pruned**, same answer **a1 = 3**. Maximum `β` update at D after 2 gives value 2.
- With D's children adversarially ordered as (2, 5, 14): D's first leaf 2 ≤ α → immediate prune after 1 leaf, total 5 leaves — the ordering effect in action.

**Example 2 — tic-tac-toe (Figure 6.1).** Input: empty board, MAX = X to move. Output: alpha-beta value **0** (the game is a draw with optimal play) and a legal opening move; an engine playing alpha-beta as MAX never loses against random MIN (40 seeded games), and as MIN never lets random MAX win. Full search is cheap enough for tests but should be replaced by depth-limited search + `EVAL` in production.

**Example 3 — chance (Section 6.5).** Input: MAX{ a1 → chance(0.5 → MIN(10, 2), 0.5 → MIN(6, 0)), a2 → terminal 4 }. Output: chance node value $0.5\cdot2 + 0.5\cdot0 = 1.0$; `EXPECTIMINIMAX-DECISION` = **a2 with value 4**.

**Example 4 — scale sensitivity (Figure 6.12).** Input: MAX over two chance nodes A1 = 0.5·min(1,2) + 0.5·min(3,4), A2 = 0.5·min(1,3) + 0.5·min(2,4). Output: with leaves [1,2,3,4] → A1 = 2 beats A2 = 1.5 → **A1**; with the order-preserving rescaling [1,210,30,400] → A1 = 15.5 loses to A2 = 105.5 → **A2**. Lesson: in chance games `EVAL` must be a positive linear transformation of win probability, not merely order-preserving.

**Example 5 — meta-output to report.** "depth reached: 10 ply; leaves evaluated: 412,308; effective branching factor 2.9 vs $\sqrt{35}\approx5.9$ theoretical best case; max/minimax pruning ratio 0.06; time/move 2.7 s against a 3 min budget."

# Lỗi thường gặp & cách xử lý (Common errors)

| Symptom | Root cause | Fix |
|---|---|---|
| Alpha-beta returns a different move than minimax | bounds passed wrongly (fresh `(−∞,+∞)` per child), wrong inequality direction, or `α`/`β` updated after the early return instead of before | Update `α ← MAX(α, v)` **after** the `v ≥ β` test at MAX nodes (and symmetrically at MIN); never reset bounds at internal nodes; keep the same value semantics as `MIN-VALUE` |
| Pruning "works" but result is wrong on some trees | pruning a node that *can* still influence the root (e.g. comparing against a bound from an unrelated branch) | Only path bounds are legal: `α`/`β` describe choices **along the path**, not the whole tree |
| Almost no pruning | siblings searched in worst-first order, or each child searched with full window | Order moves (captures/threats/killer moves/previous best); raise `α` at the root as soon as a better child is found |
| Engine strong at depth 5, blunders at depth 6 | horizon effect / non-quiescent evaluation | Add quiescence search and singular extensions; do not trust a material count in positions with pending captures |
| Engine reports a winning score but loses | `EVAL` does not order terminal states like `UTILITY`, or `UTILITY` sign is inverted | Re-check the sign convention (`UTILITY` is from MAX's viewpoint); test `EVAL` on terminal states |
| Expectiminimax changes its mind when you rescale `EVAL` | `EVAL` is only order-preserving, not a positive linear transformation of win probability | Rescale `EVAL` to estimate probability of winning (or expected utility) and retest |
| Cannot prune anything in a chance tree | no bounds on utility values | Bound the utility range (e.g. all values in [+3, −3]) and prune chance nodes with upper/lower bounds (Ballard's \*-alpha-beta) |
| Engine plays illegally or crashes at a MIN root | root code assumes MAX to move | Use a root-generic wrapper that dispatches on `player(state)` |
| Infinite recursion / stack overflow | game graph has cycles (loops) | Detect repeated states on the path, assign them "?" values or forbid revisiting; standard minimax is undefined on loops |
| Search explodes on a "clear favourite" position | searching everything regardless of usefulness | Apply the utility-of-a-node-expansion idea: stop when no expansion can beat its cost; one legal move should not cost a full tree |
| Transposition table gives wrong values | storing one number for a node searched with a narrow window | Store value **and** the bound type (exact / lower / upper) plus the depth searched |
| Tests pass but the engine loses to a human | engine optimises for an infallible opponent | Against suboptimal opponents minimax is safe but not optimal; use opponent modelling or a risk-adjusted `EVAL` (and never sacrifice correctness of the minimax baseline) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] `utility` is documented as **from MAX's viewpoint**; `player`, `successors`, `terminal_test` are tested on a hand-computed tree.
- [ ] Minimax on the Figure 6.2 tree returns action `a1` with value `3`, and `min` values 3/2/2 at B/C/D.
- [ ] Alpha-beta returns **identical action and value** to minimax on that tree, on tic-tac-toe, and on ≥200 randomized trees (varying `b`, `m`, leaf values).
- [ ] Alpha-beta evaluates strictly fewer leaves than minimax; on Figure 6.2 it evaluates **7 of 9**; the pruning count is reported.
- [ ] An alpha-beta agent that never loses at tic-tac-toe (as MAX, and as MIN) over ≥40 seeded games each.
- [ ] Effective branching factor is measured and compared with $b$ and $\sqrt{b}$; the reported depths are consistent with the time/node-rate budget.
- [ ] Depth-limited search calls `EVAL` exactly at the cutoff (verified by a test where `EVAL` returns a constant), and quiescence behaviour is demonstrated on a capture-rich position.
- [ ] Expectiminimax (if used) matches hand-computed expected values and is invariant under $x\mapsto ax+b$, $a>0$; a rescaling test demonstrates the Figure 6.12 failure when `EVAL` is not linear in win probability.
- [ ] Randomised tests are **seeded** and repeatable; the suite runs green from a clean checkout with one command.
- [ ] Reported metrics (leaves, nodes, cutoffs, depth, time/move) are recorded next to the run that produced them.

# Kiểm thử đi kèm (Bundled tests)

```
cd skill_set/implement-adversarial-search/assets
python -m unittest test_aima_games -v
```

Expected tail of the output: `Ran 15 tests in ~7s` followed by `OK`.

The suite covers: Figure 6.2 values and decision; alpha-beta equivalence with minimax on 200 random trees; the 7-of-9 leaf count; tic-tac-toe optimality as MAX and as MIN; tic-tac-toe draw value; pruning on tic-tac-toe; expectiminimax expected value; the Figure 6.12 scale-sensitivity demonstration; positive-linear-transformation invariance (Exercise 6.7); and cutoff/`EVAL` behaviour at depths 1 and 2.

# Tham chiếu knowledge base (KB references)

- [06_adversarial_search.md](../../knowledge_base/topics/06_adversarial_search.md) — full chapter notes: Section map, minimax and alpha-beta pseudo-code (Figures 6.3, 6.7), complexity, evaluation functions, quiescence/horizon, expectiminimax, card games, state of the art.
- [06_adversarial_search.md §6.2](../../knowledge_base/topics/06_adversarial_search.md) — game definition, minimax value, multiplayer vectors.
- [06_adversarial_search.md §6.3](../../knowledge_base/topics/06_adversarial_search.md) — pruning conditions, $\alpha/\beta$ definitions, move ordering, transposition tables.
- [06_adversarial_search.md §6.4](../../knowledge_base/topics/06_adversarial_search.md) — `EVAL`, weighted linear evaluation, cutoff test, quiescence, horizon effect, singular extensions, forward pruning.
- [06_adversarial_search.md §6.5](../../knowledge_base/topics/06_adversarial_search.md) — chance nodes, expectiminimax, scale sensitivity, card games/imperfect information.
- [06_adversarial_search.md §Số liệu & dữ kiện](../../knowledge_base/topics/06_adversarial_search.md) — every number used in the budgets above.
- [03_solving_problems_by_searching.md](../../knowledge_base/topics/03_solving_problems_by_searching.md) and [04_informed_search.md](../../knowledge_base/topics/04_informed_search.md) — search, iterative deepening, transposition/closed lists, branch-and-bound.
- `17_making_complex_decisions.md` — game theory, mixed strategies, belief-state search for imperfect-information games (Chapter 17; topic file not yet produced at the time of writing).
- `16_making_simple_decisions.md` — expected utility and metareasoning (value of computation) (Chapter 16; topic file not yet produced at the time of writing).

# Nguồn gốc (Provenance)

- AIMA 2nd edition, Stuart Russell & Peter Norvig, **Chapter 6 "Adversarial Search"**, book p.161–193 / PDF p.190–222.
- Algorithm shapes taken from **Figure 6.3** (`MINIMAX-DECISION`, PDF p.195) and **Figure 6.7** (`ALPHA-BETA-SEARCH`, PDF p.199); expectiminimax from Section 6.5 (PDF p.206); cutoff/`EVAL`/quiescence from Section 6.4 (PDF p.200–204); ordering and complexity figures from Section 6.3 (PDF p.198–199); transposition tables PDF p.200; \*-alpha-beta reference from Exercise 6.6 (PDF p.220).
- Raw extract: `../../knowledge_base/raw/book/chapters/06_adversarial_search.md` (OCR artefacts restored as documented in the KB topic's "Ngoại lệ & cảnh báo" §18).
- Reference implementation and tests in `assets/` were written for this skill and validated with Python 3.14 (`python -m unittest`, 15 tests, exit code 0); they reproduce the book's printed values (Figure 6.2: `a1`, 3, 7 leaves) and the book's Figure 6.12 numbers.
