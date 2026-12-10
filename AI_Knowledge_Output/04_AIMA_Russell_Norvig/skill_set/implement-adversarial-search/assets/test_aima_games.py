"""Acceptance tests for the AIMA Chapter 6 game-search reference implementation.

Run:  python -m unittest discover -s assets -p "test_*.py" -v
  or: python assets/test_aima_games.py
"""

from __future__ import annotations

import random
import unittest

from aima_games import (
    EMPTY, O, X, Stats, TicTacToe, TreeGame, alpha_beta_depth_limited,
    alpha_beta_search, expectiminimax, expectiminimax_decision,
    figure_6_2_tree, max_value, min_value, minimax_decision, search,
)


class TestMinimax(unittest.TestCase):
    def test_figure_6_2_values(self):
        g = figure_6_2_tree()
        self.assertEqual(min_value(g, "B"), 3)
        self.assertEqual(min_value(g, "C"), 2)
        self.assertEqual(min_value(g, "D"), 2)
        self.assertEqual(max_value(g, "root"), 3)

    def test_figure_6_2_decision(self):
        action, value = minimax_decision(figure_6_2_tree(), "root")
        self.assertEqual((action, value), ("a1", 3))

    def test_alpha_beta_agrees_with_minimax(self):
        g = figure_6_2_tree()
        self.assertEqual(alpha_beta_search(g, "root"), ("a1", 3))

    def test_alpha_beta_prunes_two_leaves(self):
        """Figure 6.5: 7 leaves are enough; C's last two leaves are pruned."""
        stats = Stats()
        alpha_beta_search(figure_6_2_tree(), "root", stats)
        self.assertEqual(stats.leaves, 7)          # 9 leaves exist
        self.assertGreaterEqual(stats.cutoffs, 1)

    def test_alpha_beta_same_value_on_random_trees(self):
        """Exhaustive equivalence on random trees: same value, never worse."""
        rng = random.Random(20261209)
        for trial in range(200):
            nodes, counter = {}, [0]

            def build(kind, depth):
                name = f"n{counter[0]}"
                counter[0] += 1
                if depth == 0:
                    nodes[name] = ("TERM", rng.randint(-20, 20))
                    return name
                kids = [(f"m{i}", build("MIN" if kind == "MAX" else "MAX",
                                        depth - 1))
                        for i in range(rng.randint(1, 4))]
                nodes[name] = (kind, kids)
                return name

            root = build("MAX", rng.randint(1, 3))
            g = TreeGame(nodes, root)
            mm = minimax_decision(g, root)
            ab = alpha_beta_search(g, root)
            self.assertEqual(mm[1], ab[1], f"value mismatch on trial {trial}")


class TestTicTacToe(unittest.TestCase):
    def test_optimal_agent_never_loses(self):
        """MAX plays alpha-beta, MIN plays randomly: MAX must never lose."""
        g = TicTacToe()
        rng = random.Random(7)
        for _ in range(40):
            state = g.initial_state()
            while not g.terminal_test(state):
                if g.player(state) == "MAX":
                    action, _value = search(g, state)
                    state = dict(g.successors(state))[action]
                else:
                    state = rng.choice(g.successors(state))[1]
            self.assertGreaterEqual(g.utility(state), 0)

    def test_optimal_agent_never_loses_as_min(self):
        """MIN plays alpha-beta, MAX plays randomly: MAX must never win."""
        g = TicTacToe()
        rng = random.Random(11)
        for _ in range(40):
            state = g.initial_state()
            while not g.terminal_test(state):
                if g.player(state) == "MIN":
                    action, _value = search(g, state)
                    state = dict(g.successors(state))[action]
                else:
                    state = rng.choice(g.successors(state))[1]
            self.assertLessEqual(g.utility(state), 0)

    def test_empty_board_is_a_draw_with_optimal_play(self):
        g = TicTacToe()
        action, value = alpha_beta_search(g, g.initial_state())
        self.assertEqual(value, 0)                 # tic-tac-toe is a draw
        self.assertIsNotNone(action)

    def test_alpha_beta_prunes_on_tictactoe(self):
        g = TicTacToe()
        board = "X O  X   "
        state = (board, O)
        s_full, s_ab = Stats(), Stats()
        # full minimax leaf count, for comparison
        def count_leaves(st):
            if g.terminal_test(st):
                return 1
            return sum(count_leaves(c) for _a, c in g.successors(st))
        alpha_beta_search(g, state, s_ab)
        self.assertLess(s_ab.leaves, count_leaves(state))


class TestExpectiminimax(unittest.TestCase):
    def test_expected_value_with_chance(self):
        nodes = {
            "root": ("MAX", [("a1", "C"), ("a2", "T")]),
            "C": ("CHANCE", [("6-5", 0.5, "C1"), ("1-1", 0.5, "C2")]),
            "C1": ("MIN", [("x", "L1"), ("y", "L2")]),
            "C2": ("MIN", [("x", "L3"), ("y", "L4")]),
            "L1": ("TERM", 10), "L2": ("TERM", 2),
            "L3": ("TERM", 6), "L4": ("TERM", 0),
            "T": ("TERM", 4),
        }
        g = TreeGame(nodes, "root")
        self.assertEqual(expectiminimax(g, "C"), 0.5 * 2 + 0.5 * 0)   # = 1.0
        self.assertEqual(expectiminimax_decision(g, "root"), ("a2", 4))

    def test_figure_6_12_scale_sensitivity(self):
        """A monotone rescaling of leaf values changes the best move (Fig. 6.12).

        Structure: root MAX -> two CHANCE nodes (0.5/0.5) -> MIN over leaf pairs.
        Leaves [1,2,3,4]      : A1 = (min(1,2)+min(3,4))/2 = 2 > A2 = 1.5 -> A1
        Leaves [1,210,30,400] : A1 = 0.5(1+30) = 15.5 < A2 = 0.5(1+210) -> A2
        """
        def build(v):
            nodes = {
                "root": ("MAX", [("A1", "c1"), ("A2", "c2")]),
                "c1": ("CHANCE", [("r1", 0.5, "c1m1"), ("r2", 0.5, "c1m2")]),
                "c2": ("CHANCE", [("r1", 0.5, "c2m1"), ("r2", 0.5, "c2m2")]),
                "c1m1": ("MIN", [("x", "l0"), ("y", "l1")]),
                "c1m2": ("MIN", [("x", "l2"), ("y", "l3")]),
                "c2m1": ("MIN", [("x", "l0"), ("y", "l2")]),
                "c2m2": ("MIN", [("x", "l1"), ("y", "l3")]),
                "l0": ("TERM", v[0]), "l1": ("TERM", v[1]),
                "l2": ("TERM", v[2]), "l3": ("TERM", v[3]),
            }
            return TreeGame(nodes, "root")

        small = build([1, 2, 3, 4])
        large = build([1, 210, 30, 400])
        self.assertEqual(expectiminimax_decision(small, "root")[0], "A1")
        self.assertEqual(expectiminimax_decision(large, "root")[0], "A2")

    def test_positive_linear_transformation_is_safe(self):
        """Exercise 6.7: x -> ax + b (a > 0) does not change the choice."""
        base = figure_6_2_tree()
        for a, b in ((3, 7), (0.5, -100), (1, 0)):
            nodes = {
                k: (v[0], v[1] if v[0] == "TERM" else
                    [(act, ch) for act, ch in v[1]])
                for k, v in base.nodes.items()
            }
            nodes = {k: ("TERM", a * v[1] + b) if v[0] == "TERM" else v
                     for k, v in nodes.items()}
            g = TreeGame(nodes, "root")
            self.assertEqual(minimax_decision(g, "root")[0], "a1")
            self.assertEqual(alpha_beta_search(g, "root")[0], "a1")


class TestDepthLimited(unittest.TestCase):
    def test_cutoff_uses_eval_function(self):
        """With depth 2 the leaves are terminal so exact values are backed up."""
        g = figure_6_2_tree()
        stats = Stats()
        action, value = alpha_beta_depth_limited(
            g, "root", depth=2, eval_fn=lambda s: 0, stats=stats)
        self.assertEqual(action, "a1")
        self.assertEqual(value, 3)         # MIN over the (terminal) leaves

    def test_cutoff_at_depth_one_calls_eval(self):
        """At depth 1 every child of the root is a cutoff: EVAL is used."""
        g = figure_6_2_tree()
        action, value = alpha_beta_depth_limited(
            g, "root", depth=1, eval_fn=lambda s: 42)
        self.assertEqual((action, value), ("a1", 42))

    def test_tictactoe_eval_at_shallow_depth(self):
        g = TicTacToe()

        def eval_fn(state):
            board = state[0]
            return 0.1 * (board.count(X) - board.count(O))

        state = ("X O      ", X)           # X to move
        action, _value = alpha_beta_depth_limited(
            g, state, depth=2, eval_fn=eval_fn)
        self.assertIn(action, range(9))
        self.assertIn(action, [i for i, c in enumerate(state[0]) if c == EMPTY])


if __name__ == "__main__":
    unittest.main(verbosity=2)
