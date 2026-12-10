"""Kiểm thử DPLL solver: các trường hợp chuẩn, đối chứng vét cạn, giả định, timeout."""

from __future__ import annotations

import random
import unittest

from Source.cnf import count_models_bruteforce, is_model
from Source.dpll import SAT, TIMEOUT, UNSAT, DPLLSolver, SolverOptions

HEURISTICS = ("static", "first", "jw", "dlis")


def random_cnf(rng: random.Random, n: int, m: int) -> list[tuple[int, ...]]:
    clauses = []
    for _ in range(m):
        k = rng.randint(1, min(3, n))
        vs = rng.sample(range(1, n + 1), k)
        clauses.append(tuple(v if rng.random() < 0.5 else -v for v in vs))
    return clauses


class TestCanonicalCases(unittest.TestCase):
    def test_empty_formula_is_sat(self):
        res = DPLLSolver([], 0).solve()
        self.assertEqual(res.status, SAT)

    def test_empty_clause_is_unsat(self):
        res = DPLLSolver([()], 1).solve()
        self.assertEqual(res.status, UNSAT)

    def test_unit_clause(self):
        res = DPLLSolver([(1,)], 1).solve()
        self.assertEqual(res.status, SAT)
        self.assertTrue(res.model[1])

    def test_requires_backtracking_then_fails(self):
        clauses = [(1, 2), (-1, 2), (1, -2), (-1, -2)]
        for h in HEURISTICS:
            res = DPLLSolver(clauses, 2, SolverOptions(heuristic=h)).solve()
            self.assertEqual(res.status, UNSAT)

    def test_backtracking_then_succeeds(self):
        clauses = [(1, 2), (-1, 2), (-1, -2, 3), (1, -2)]
        res = DPLLSolver(clauses, 3).solve()
        self.assertEqual(res.status, SAT)
        self.assertTrue(all(is_model(clauses, res.model, 3) for _ in [0]))

    def test_pure_literal_solves_without_decisions(self):
        clauses = [(1, 2), (-2, 3)]
        res = DPLLSolver(clauses, 3,
                         SolverOptions(use_pure_literal=True)).solve()
        self.assertEqual(res.status, SAT)
        self.assertEqual(res.stats["decisions"], 0)
        self.assertGreater(res.stats["pure_assignments"], 0)

    def test_pure_literal_can_be_disabled(self):
        clauses = [(1, 2), (-2, 3)]
        res = DPLLSolver(clauses, 3,
                         SolverOptions(use_pure_literal=False)).solve()
        self.assertEqual(res.status, SAT)
        self.assertEqual(res.stats["pure_assignments"], 0)


class TestCrossCheckBruteforce(unittest.TestCase):
    def test_random_formulas_all_configs(self):
        rng = random.Random(1234)
        for _ in range(120):
            n = rng.randint(1, 8)
            clauses = random_cnf(rng, n, rng.randint(1, 14))
            expected = SAT if count_models_bruteforce(clauses, n, limit=1) else UNSAT
            for h in HEURISTICS:
                for pure in (True, False):
                    solver = DPLLSolver(clauses, n,
                                        SolverOptions(heuristic=h,
                                                      use_pure_literal=pure))
                    res = solver.solve()
                    self.assertEqual(res.status, expected, f"{clauses} {h} {pure}")
                    if res.status == SAT:
                        self.assertTrue(solver.validate_model(res.model))

    def test_assumptions(self):
        rng = random.Random(99)
        for _ in range(150):
            n = rng.randint(2, 7)
            clauses = random_cnf(rng, n, rng.randint(1, 12))
            k = rng.randint(0, n)
            assumptions = [v if rng.random() < 0.5 else -v
                           for v in rng.sample(range(1, n + 1), k)]
            expected = UNSAT
            for mask in range(1 << n):
                model = {v: bool((mask >> (v - 1)) & 1) for v in range(1, n + 1)}
                if any(model[abs(l)] != (l > 0) for l in assumptions):
                    continue
                if is_model(clauses, model, n):
                    expected = SAT
                    break
            res = DPLLSolver(clauses, n).solve(assumptions)
            self.assertEqual(res.status, expected, f"{clauses} {assumptions}")


class TestLimits(unittest.TestCase):
    def test_timeout_on_node_budget(self):
        # Ngân sách 1 nút: gốc đã dùng hết, phải rẽ nhánh → vượt ngân sách.
        res = DPLLSolver([(1, 2)], 2,
                         SolverOptions(max_nodes=1,
                                       use_pure_literal=False)).solve()
        self.assertEqual(res.status, TIMEOUT)

    def test_timeout_on_time_budget(self):
        res = DPLLSolver([(1, 2)], 2, SolverOptions(max_seconds=1e-9)).solve()
        self.assertEqual(res.status, TIMEOUT)

    def test_trace_records_decisions_and_backtracks(self):
        clauses = [(1, 2), (-1, 2), (1, -2), (-1, -2)]
        res = DPLLSolver(clauses, 2).solve(trace=True)
        kinds = {step["kind"] for step in res.trace}
        self.assertIn("decision", kinds)
        self.assertIn("backtrack", kinds)

    def test_branch_limit_prefers_board_variables(self):
        # Biến 1..2 là "ô bàn", biến 3.. là "biến phụ": phải rẽ nhánh trên 1..2.
        clauses = [(1, 3), (2, 3)]
        res = DPLLSolver(clauses, 3, SolverOptions(branch_limit=2)).solve(trace=True)
        decisions = [s["lit"] for s in res.trace if s["kind"] == "decision"]
        self.assertTrue(all(abs(lit) <= 2 for lit in decisions))


class TestBranchingHeuristic(unittest.TestCase):
    """Đối chiếu heuristic với ví dụ in trong Jeroslow & Wang (1990), tr.172."""

    def test_jw_scores_match_paper_table(self):
        # c1 = ¬P1∨P2, c2 = P1∨¬P2∨P3, c3 = P2∨P4, c4 = P1∨¬P3
        clauses = [(-1, 2), (1, -2, 3), (2, 4), (1, -3)]
        solver = DPLLSolver(clauses, 4, SolverOptions(heuristic="jw"))
        scores = solver.score_literals()
        expected = {1: 3 / 8, -1: 1 / 4, 2: 1 / 2, -2: 1 / 8,
                    3: 1 / 8, -3: 1 / 4, 4: 1 / 4}
        for lit, value in expected.items():
            self.assertAlmostEqual(scores[lit], value, places=12, msg=f"lit {lit}")
        self.assertEqual(solver.choose_literal_now(), 2)      # chọn P2 = true

    def test_jw_total_weight_matches_paper(self):
        clauses = [(-1, 2), (1, -2, 3), (2, 4), (1, -3)]
        total = sum(2.0 ** (-len(c)) for c in clauses)
        self.assertAlmostEqual(total, 7 / 8, places=12)

    def test_jw_tie_breaks_on_smallest_index(self):
        # hai mệnh đề đơn vị cùng điểm 1/2 → phải chọn P1 (chỉ số nhỏ hơn)
        solver = DPLLSolver([(1,), (2,)], 2,
                            SolverOptions(heuristic="jw", use_pure_literal=False))
        self.assertEqual(solver.choose_literal_now(), 1)


if __name__ == "__main__":
    unittest.main()
