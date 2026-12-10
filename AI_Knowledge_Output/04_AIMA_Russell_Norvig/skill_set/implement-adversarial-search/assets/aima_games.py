"""Reference implementation of the game-search algorithms of AIMA 2e, Chapter 6.

Algorithms reproduced (with the book's names and semantics):
  MINIMAX-DECISION / MAX-VALUE / MIN-VALUE            (Figure 6.3, p.195 PDF)
  ALPHA-BETA-SEARCH / MAX-VALUE(a,b) / MIN-VALUE(a,b)  (Figure 6.7, p.199 PDF)
  EXPECTIMINIMAX                                       (Section 6.5, p.206 PDF)

A game is any object exposing:
  initial_state()            -> state
  player(state)              -> 'MAX' | 'MIN' | 'CHANCE'
  successors(state)          -> list[(action, state)]
  terminal_test(state)       -> bool
  utility(state)             -> number            (from MAX's point of view)
  probability(state, child)  -> float             (chance nodes only, sums to 1)
  chance_outcomes(state)     -> list[(dice_roll, state)]

`TreeGame` below is a minimal implementation used by the tests; `TicTacToe` is a
full game used to check that the agent never loses.
"""

from __future__ import annotations


# --------------------------------------------------------------------------- #
# 1. MINIMAX  (Figure 6.3)
# --------------------------------------------------------------------------- #
def minimax_decision(game, state):
    """Return (action, value) for the optimal move at `state`."""
    best_action, best_value = None, float("-inf")
    for action, child in game.successors(state):
        value = min_value(game, child)
        if value > best_value:
            best_action, best_value = action, value
    return best_action, best_value


def max_value(game, state):
    if game.terminal_test(state):
        return game.utility(state)
    v = float("-inf")
    for _action, child in game.successors(state):
        v = max(v, min_value(game, child))
    return v


def min_value(game, state):
    if game.terminal_test(state):
        return game.utility(state)
    v = float("inf")
    for _action, child in game.successors(state):
        v = min(v, max_value(game, child))
    return v


# --------------------------------------------------------------------------- #
# 2. ALPHA-BETA  (Figure 6.7)
# --------------------------------------------------------------------------- #
class Stats:
    """Counters: how many leaves were evaluated (the pruning yardstick)."""

    def __init__(self):
        self.leaves = 0
        self.nodes = 0
        self.cutoffs = 0


def alpha_beta_search(game, state, stats=None):
    """Return (action, value). `stats` records leaves evaluated / cutoffs.

    This is ALPHA-BETA-SEARCH(state) inlined for a MAX root: it keeps the best
    action and raises alpha as it goes, so later siblings are searched with the
    bound already discovered (that is what makes the pruning happen).
    """
    stats = stats if stats is not None else Stats()
    v, best_action, alpha = float("-inf"), None, float("-inf")
    for action, child in game.successors(state):
        value = _min_value_ab(game, child, alpha, float("inf"), stats)
        if value > v:
            v, best_action = value, action
            alpha = max(alpha, v)
    return best_action, v


def _max_value_ab(game, state, alpha, beta, stats):
    stats.nodes += 1
    if game.terminal_test(state):
        stats.leaves += 1
        return game.utility(state)
    v = float("-inf")
    for _action, child in game.successors(state):
        v = max(v, _min_value_ab(game, child, alpha, beta, stats))
        if v >= beta:
            stats.cutoffs += 1
            return v
        alpha = max(alpha, v)
    return v


def _min_value_ab(game, state, alpha, beta, stats):
    stats.nodes += 1
    if game.terminal_test(state):
        stats.leaves += 1
        return game.utility(state)
    v = float("inf")
    for _action, child in game.successors(state):
        v = min(v, _max_value_ab(game, child, alpha, beta, stats))
        if v <= alpha:
            stats.cutoffs += 1
            return v
        beta = min(beta, v)
    return v


def search(game, state, stats=None):
    """Root-generic wrapper: ALPHA-BETA-SEARCH assumes MAX to move at the root;
    real agents must also be able to move when it is MIN's turn."""
    if game.player(state) == "MAX":
        return alpha_beta_search(game, state, stats)
    stats = stats if stats is not None else Stats()
    v, best_action, beta = float("inf"), None, float("inf")
    for action, child in game.successors(state):
        value = _max_value_ab(game, child, float("-inf"), beta, stats)
        if value < v:
            v, best_action = value, action
            beta = min(beta, v)
    return best_action, v


# --------------------------------------------------------------------------- #
# 3. EXPECTIMINIMAX  (Section 6.5)  -- handles MAX / MIN / CHANCE nodes
# --------------------------------------------------------------------------- #
def expectiminimax(game, state):
    kind = game.player(state)
    if game.terminal_test(state):
        return game.utility(state)
    if kind == "MAX":
        return max(expectiminimax(game, child) for _a, child in game.successors(state))
    if kind == "MIN":
        return min(expectiminimax(game, child) for _a, child in game.successors(state))
    return sum(
        game.probability(state, child) * expectiminimax(game, child)
        for _roll, child in game.chance_outcomes(state)
    )


def expectiminimax_decision(game, state):
    best_action, best_value = None, float("-inf")
    for action, child in game.successors(state):
        value = expectiminimax(game, child)
        if value > best_value:
            best_action, best_value = action, value
    return best_action, best_value


# --------------------------------------------------------------------------- #
# 4. Depth-limited search with EVAL + CUTOFF-TEST  (Section 6.4)
# --------------------------------------------------------------------------- #
def alpha_beta_depth_limited(game, state, depth, eval_fn, stats=None):
    """ALPHA-BETA-SEARCH with CUTOFF-TEST(state, depth) -> EVAL(state)."""
    stats = stats if stats is not None else Stats()
    v, best_action, alpha = float("-inf"), None, float("-inf")
    for action, child in game.successors(state):
        value = _min_ab_dl(game, child, alpha, float("inf"),
                           depth - 1, eval_fn, stats)
        if value > v:
            v, best_action = value, action
            alpha = max(alpha, v)
    return best_action, v


def _cutoff(game, state, depth):
    return depth <= 0 or game.terminal_test(state)


def _max_ab_dl(game, state, alpha, beta, depth, eval_fn, stats):
    if _cutoff(game, state, depth):
        stats.leaves += 1
        return game.utility(state) if game.terminal_test(state) else eval_fn(state)
    v = float("-inf")
    for _a, child in game.successors(state):
        v = max(v, _min_ab_dl(game, child, alpha, beta, depth - 1, eval_fn, stats))
        if v >= beta:
            stats.cutoffs += 1
            return v
        alpha = max(alpha, v)
    return v


def _min_ab_dl(game, state, alpha, beta, depth, eval_fn, stats):
    if _cutoff(game, state, depth):
        stats.leaves += 1
        return game.utility(state) if game.terminal_test(state) else eval_fn(state)
    v = float("inf")
    for _a, child in game.successors(state):
        v = min(v, _max_ab_dl(game, child, alpha, beta, depth - 1, eval_fn, stats))
        if v <= alpha:
            stats.cutoffs += 1
            return v
        beta = min(beta, v)
    return v


# --------------------------------------------------------------------------- #
# 5. A minimal explicit tree game (Figure 6.2) and tic-tac-toe
# --------------------------------------------------------------------------- #
class TreeGame:
    """Explicit game tree: node -> (kind, payload).

    kind 'MAX'/'MIN': payload = [(action, child_node), ...]
    kind 'TERM'     : payload = utility
    kind 'CHANCE'   : payload = [(roll, prob, child_node), ...]
    """

    def __init__(self, nodes, root):
        self.nodes = nodes
        self.root = root

    def initial_state(self):
        return self.root

    def player(self, node):
        return self.nodes[node][0]

    def successors(self, node):
        kind, payload = self.nodes[node]
        if kind == "CHANCE":
            return [(roll, child) for roll, _p, child in payload]
        return list(payload)

    def chance_outcomes(self, node):
        kind, payload = self.nodes[node]
        return [(roll, child) for roll, _p, child in payload]

    def probability(self, parent, child):
        _kind, payload = self.nodes[parent]
        for _roll, p, c in payload:
            if c == child:
                return p
        raise KeyError(child)

    def terminal_test(self, node):
        return self.nodes[node][0] == "TERM"

    def utility(self, node):
        kind, payload = self.nodes[node]
        if kind != "TERM":
            raise ValueError(f"utility() on non-terminal node {node!r}")
        return payload


def figure_6_2_tree():
    """The two-ply tree of Figure 6.2: MAX{a1:B, a2:C, a3:D}.

    B = MIN(3, 12, 8) -> 3 ; C = MIN(2, 4, 6) -> 2 ; D = MIN(14, 5, 2) -> 2
    Root = MAX(3, 2, 2) = 3, best move a1.
    """
    nodes = {
        "root": ("MAX", [("a1", "B"), ("a2", "C"), ("a3", "D")]),
        "B": ("MIN", [("b1", "B1"), ("b2", "B2"), ("b3", "B3")]),
        "C": ("MIN", [("c1", "C1"), ("c2", "C2"), ("c3", "C3")]),
        "D": ("MIN", [("d1", "D1"), ("d2", "D2"), ("d3", "D3")]),
        "B1": ("TERM", 3), "B2": ("TERM", 12), "B3": ("TERM", 8),
        "C1": ("TERM", 2), "C2": ("TERM", 4), "C3": ("TERM", 6),
        "D1": ("TERM", 14), "D2": ("TERM", 5), "D3": ("TERM", 2),
    }
    return TreeGame(nodes, "root")


EMPTY, X, O = " ", "X", "O"
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


class TicTacToe:
    """Tic-tac-toe; MAX plays X and moves first. Utility +1/-1/0 (Figure 6.1)."""

    def initial_state(self):
        return (EMPTY * 9, X)

    def player(self, state):
        return "MAX" if state[1] == X else "MIN"

    def successors(self, state):
        board, who = state
        other = O if who == X else X
        return [(i, (board[:i] + who + board[i + 1:], other))
                for i in range(9) if board[i] == EMPTY]

    def terminal_test(self, state):
        return self.winner(state[0]) is not None or EMPTY not in state[0]

    def utility(self, state):
        w = self.winner(state[0])
        if w == X:
            return 1
        if w == O:
            return -1
        return 0

    @staticmethod
    def winner(board):
        for a, b, c in WIN_LINES:
            if board[a] != EMPTY and board[a] == board[b] == board[c]:
                return board[a]
        return None


def random_opponent_move(game, state, rng):
    moves = game.successors(state)
    return rng.choice(moves)[1]
