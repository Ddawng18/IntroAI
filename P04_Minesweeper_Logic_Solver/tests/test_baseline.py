"""Kiểm thử hai baseline: luật cục bộ và backtracking đầy đủ."""

from __future__ import annotations

import random
import unittest

from Source.baseline import enumerate_limited, enumerate_solutions, local_rules
from Source.board import parse_observation
from Source.dpll import SolverOptions
from Source.entailment import MINE, SAFE, UNDETERMINED, classify_observation
from Source.knowledge import build_kb
from Source.entailment import classify


class TestLocalRules(unittest.TestCase):
    def test_all_zero_region_is_safe(self):
        obs = parse_observation({"board": ["000", "0?0", "000"]})
        status = local_rules(obs)
        self.assertEqual(status, {(1, 1): SAFE})

    def test_exhausted_clue_marks_mines(self):
        # Ô (0,0) = 3, đã có 2 cờ kề và còn đúng 1 ô chưa mở → ô đó là mìn.
        obs = parse_observation({"board": ["3F", "F?"], "total_mines": 3})
        status = local_rules(obs)
        self.assertEqual(status[(1, 1)], MINE)

    def test_enough_flags_marks_safe(self):
        obs = parse_observation({"board": ["1?", "F?"]})
        status = local_rules(obs)
        self.assertEqual(status[(0, 1)], SAFE)
        self.assertEqual(status[(1, 1)], SAFE)

    def test_gets_stuck_on_1_2_1(self):
        obs = parse_observation({"board": ["???", "121"], "total_mines": 2})
        status = local_rules(obs)
        self.assertEqual(set(status.values()), {UNDETERMINED})

    def test_total_mines_rule(self):
        obs = parse_observation({"board": ["?1?"]})
        self.assertEqual(set(local_rules(obs, use_total_mines=False).values()),
                         {UNDETERMINED})
        obs2 = parse_observation({"board": ["1??"], "total_mines": 2})
        status = local_rules(obs2, use_total_mines=True)
        self.assertEqual(status[(0, 1)], MINE)


class TestEnumeration(unittest.TestCase):
    def test_1_2_1_fully_determined(self):
        obs = parse_observation({"board": ["???", "121"], "total_mines": 2})
        res = enumerate_solutions(obs)
        self.assertTrue(res.complete)
        self.assertEqual(res.solutions, 1)
        self.assertEqual(res.status[(0, 1)], SAFE)
        self.assertEqual(res.status[(0, 0)], MINE)

    def test_counts_models_without_total(self):
        obs = parse_observation({"board": ["?1?"]})
        res = enumerate_solutions(obs, use_total_mines=False)
        self.assertTrue(res.complete)
        self.assertEqual(res.solutions, 2)

    def test_too_many_unknown_is_skipped(self):
        obs = parse_observation({"board": ["?" * 30]})
        res = enumerate_solutions(obs, max_unknown=12)
        self.assertFalse(res.complete)
        self.assertIn("bỏ qua", res.reason)

    def test_contradiction_has_no_solution(self):
        obs = parse_observation({"board": ["12", "??"], "total_mines": 1})
        res = enumerate_solutions(obs)
        self.assertFalse(res.complete)
        self.assertEqual(res.solutions, 0)

    def test_enumerate_limited(self):
        obs = parse_observation({"board": ["?1?"]})
        models = enumerate_limited(obs, use_total_mines=False, limit=2)
        self.assertEqual(len(models), 2)


class TestAgreement(unittest.TestCase):
    """DPLL phải khớp oracle vét cạn trên các bàn nhỏ."""

    def test_dpll_matches_enumeration(self):
        rng = random.Random(2024)
        checked = 0
        for _ in range(300):
            if checked >= 10:
                break
            n = rng.choice([4, 5])
            cells = [(r, c) for r in range(n) for c in range(n)]
            mines = set(rng.sample(cells, max(2, n)))
            safe_cells = [p for p in cells if p not in mines]
            # giữ lại tối đa 6 ô an toàn chưa mở để vét cạn được
            hidden = set(rng.sample(safe_cells, min(6, len(safe_cells))))
            grid = []
            for r in range(n):
                row = []
                for c in range(n):
                    if (r, c) in mines or (r, c) in hidden:
                        row.append("?")
                    else:
                        row.append(str(sum(1 for dr in (-1, 0, 1)
                                           for dc in (-1, 0, 1)
                                           if (dr or dc)
                                           and (r + dr, c + dc) in mines)))
                grid.append("".join(row))
            obs = parse_observation({"board": grid, "total_mines": len(mines)})
            if len(obs.unknown_cells()) > 14:
                continue
            kb = build_kb(obs, use_total_mines=True)
            dpll = classify(kb, SolverOptions(max_seconds=10),
                            total_budget_s=20.0)
            oracle = enumerate_solutions(obs, use_total_mines=True, max_unknown=16)
            if not oracle.complete:
                continue
            checked += 1
            for pos, expected in oracle.status.items():
                self.assertEqual(dpll.verdicts[pos].status, expected,
                                 f"{grid} {pos}")
        self.assertGreaterEqual(checked, 5)


if __name__ == "__main__":
    unittest.main()
