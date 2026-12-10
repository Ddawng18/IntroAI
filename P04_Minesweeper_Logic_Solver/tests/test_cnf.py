"""Kiểm thử bộ mã hoá CNF và ExactlyK."""

from __future__ import annotations

import itertools
import math
import unittest

from Source.cnf import (CNF, add_exactly_k, add_exactly_k_sequential,
                        add_exactly_k_subsets, count_models_bruteforce,
                        is_model)
from Source.dpll import DPLLSolver, SAT


def models_of_exactly_k(n: int, k: int, mode: str) -> list[tuple[bool, ...]]:
    """Liệt kê các phép gán n biến *mở rộng được* cho công thức ExactlyK."""
    cnf = CNF()
    cnf.reserve_vars(n)
    add_exactly_k(cnf, list(range(1, n + 1)), k, mode=mode)
    solver = DPLLSolver(cnf.clauses, cnf.num_vars)
    out = []
    for bits in itertools.product([False, True], repeat=n):
        assumptions = [i + 1 if bits[i] else -(i + 1) for i in range(n)]
        if solver.solve(assumptions).status == SAT:
            out.append(bits)
    return out


class TestExactlyK(unittest.TestCase):
    def test_subset_encoding_matches_bruteforce(self):
        for n in range(1, 7):
            for k in range(0, n + 1):
                got = models_of_exactly_k(n, k, "subsets")
                self.assertEqual(len(got), math.comb(n, k), f"n={n} k={k}")
                self.assertTrue(all(sum(b) == k for b in got))

    def test_sequential_encoding_matches_bruteforce(self):
        for n in range(1, 7):
            for k in range(0, n + 1):
                got = models_of_exactly_k(n, k, "sequential")
                self.assertEqual(len(got), math.comb(n, k), f"n={n} k={k}")
                self.assertTrue(all(sum(b) == k for b in got))

    def test_two_encodings_have_same_models(self):
        for n in range(1, 6):
            for k in range(0, n + 1):
                a = models_of_exactly_k(n, k, "subsets")
                b = models_of_exactly_k(n, k, "sequential")
                self.assertEqual(a, b)

    def test_exactly_one_of_three_clauses(self):
        """ExactlyK = 1 trên 3 biến: (a∨b∨c) và 3 mệnh đề "nhiều nhất 1"."""
        cnf = CNF()
        cnf.reserve_vars(3)
        add_exactly_k_subsets(cnf, [1, 2, 3], 1)
        self.assertEqual(len(cnf.clauses), 4)
        self.assertEqual(set(cnf.clauses), {(1, 2, 3),
                                            (-1, -2), (-1, -3), (-2, -3)})

    def test_zero_and_full(self):
        cnf = CNF()
        cnf.reserve_vars(2)
        add_exactly_k(cnf, [1, 2], 0, mode="subsets")
        self.assertEqual(sorted(cnf.clauses), [(-2,), (-1,)])

        cnf = CNF()
        cnf.reserve_vars(2)
        add_exactly_k(cnf, [1, 2], 2, mode="sequential")
        self.assertEqual(count_models_bruteforce(cnf.clauses, 2), 1)

    def test_impossible_k_gives_empty_clause(self):
        cnf = CNF()
        cnf.reserve_vars(2)
        add_exactly_k(cnf, [1, 2], 5)
        self.assertIn((), cnf.clauses)
        self.assertEqual(count_models_bruteforce(cnf.clauses, 2), 0)

    def test_aux_vars_are_counted(self):
        cnf = CNF()
        cnf.reserve_vars(10)
        before = cnf.num_vars
        add_exactly_k_sequential(cnf, list(range(1, 11)), 3)
        self.assertGreater(cnf.num_vars, before)
        self.assertEqual(cnf.stats["exactlyk_sequential"], 1)

    def test_at_most_k_matches_sinz_clause_counts(self):
        """Sinz (CP 2005, tr.2): at-most-k cần 2nk+n−3k−1 mệnh đề, (n−1)k biến phụ."""
        from Source.cnf import _at_most_k_sequential
        for n in range(2, 8):
            for k in range(1, n):
                cnf = CNF()
                cnf.reserve_vars(n)
                _at_most_k_sequential(cnf, list(range(1, n + 1)), k)
                self.assertEqual(len(cnf.clauses), 2 * n * k + n - 3 * k - 1,
                                 f"n={n} k={k}")
                self.assertEqual(cnf.num_vars - n, (n - 1) * k, f"n={n} k={k}")

    def test_exactly_k_aux_is_n_times_n_minus_one(self):
        """Hai bộ đếm (k và n−k) ⇒ đúng (n−1)·n biến phụ cho exactly-k."""
        for n in range(9, 15):
            cnf = CNF()
            cnf.reserve_vars(n)
            add_exactly_k_sequential(cnf, list(range(1, n + 1)), 3)
            self.assertEqual(cnf.num_vars - n, n * (n - 1), f"n={n}")


class TestCNFHelpers(unittest.TestCase):
    def test_tautology_dropped(self):
        cnf = CNF()
        cnf.reserve_vars(2)
        cnf.add_clause((1, -1, 2))
        self.assertEqual(cnf.clauses, [])
        self.assertEqual(cnf.stats["tautologies_dropped"], 1)

    def test_duplicates_removed(self):
        cnf = CNF()
        cnf.reserve_vars(2)
        cnf.add_clause((1, 1, 2))
        self.assertEqual(cnf.clauses, [(1, 2)])

    def test_is_model(self):
        clauses = [(1, 2), (-1,)]
        self.assertTrue(is_model(clauses, {1: False, 2: True}, 2))
        self.assertFalse(is_model(clauses, {1: True, 2: True}, 2))

    def test_dimacs_roundtrip_shape(self):
        cnf = CNF()
        cnf.reserve_vars(3)
        cnf.add_clause((1, -2))
        cnf.add_clause((3,))
        text = cnf.to_dimacs()
        self.assertTrue(text.startswith("p cnf 3 2"))
        self.assertEqual(len(text.strip().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
