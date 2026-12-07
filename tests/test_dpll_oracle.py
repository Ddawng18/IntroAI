"""Independent brute-force cross-check for DPLL on small random CNFs."""

from __future__ import annotations

import itertools
import random
import unittest

from Source.dpll import dpll_solve
from Source.models import Status


def _eval(clauses, assignment) -> bool:
    for clause in clauses:
        if not clause:
            return False
        if not any(
            assignment.get(abs(lit), False) if lit > 0 else not assignment.get(abs(lit), False)
            for lit in clause
        ):
            return False
    return True


def _brute(clauses) -> bool:
    variables = sorted({abs(lit) for clause in clauses for lit in clause})
    for bits in itertools.product([False, True], repeat=len(variables)):
        if _eval(clauses, dict(zip(variables, bits))):
            return True
    return False


class TestDPLLRandomOracle(unittest.TestCase):
    def test_random_cnfs_match_bruteforce(self) -> None:
        rng = random.Random(14003)
        for case in range(80):
            n = rng.randint(0, 6)
            clauses = []
            for _ in range(rng.randint(0, 9)):
                length = rng.choice([0, 1, 2, 2, 3, 4])
                if n == 0:
                    clauses.append(())
                    continue
                clauses.append(
                    tuple(
                        (1 if rng.random() < 0.5 else -1) * rng.randint(1, n)
                        for _ in range(length)
                    )
                )
            expected = _brute(clauses)
            for use_pure in (True, False):
                result = dpll_solve(clauses, use_pure_literal=use_pure, timeout_sec=None)
                self.assertEqual(
                    result.status,
                    Status.SAT if expected else Status.UNSAT,
                    f"case={case} pure={use_pure} clauses={clauses}",
                )
                if result.status == Status.SAT:
                    self.assertIsNotNone(result.assignment)
                    self.assertTrue(_eval(clauses, result.assignment))


if __name__ == "__main__":
    unittest.main()
