"""Kiểm thử tích hợp trên bộ bàn tests/boards/*.json."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from Source.board import parse_observation, solution_consistency
from Source.dpll import SolverOptions
from Source.entailment import MINE, SAFE, UNDETERMINED, classify_observation
from Source.knowledge import build_kb

BOARD_DIR = Path(__file__).resolve().parents[1] / "tests" / "boards"
SLOW_UNKNOWN = 50          # bàn nhiều ô chưa mở: ngân sách nhỏ để test nhanh


def load_boards():
    return sorted(BOARD_DIR.glob("*.json"))


class TestBoardSet(unittest.TestCase):
    def test_at_least_12_boards_and_size_range(self):
        boards = load_boards()
        self.assertGreaterEqual(len(boards), 12)
        sizes = set()
        for path in boards:
            data = json.loads(path.read_text(encoding="utf-8"))
            rows, cols = len(data["board"]), len(data["board"][0])
            sizes.add((rows, cols))
            self.assertGreaterEqual(max(rows, cols), 2)
        self.assertTrue(any(max(s) == 4 for s in sizes))
        self.assertTrue(any(max(s) == 10 for s in sizes))

    def test_every_board_parses_and_is_consistent(self):
        """Bàn có đáp án phải nhất quán; bàn cố ý mâu thuẫn thì không có đáp án."""
        for path in load_boards():
            data = json.loads(path.read_text(encoding="utf-8"))
            obs = parse_observation(data)
            info = solution_consistency(obs)
            if data.get("true_mines") is None:
                self.assertFalse(info["available"], path.name)
                continue
            self.assertTrue(info["available"], path.name)
            self.assertTrue(info["consistent"], f"{path.name}: {info['issues']}")


class TestInferenceOnBoards(unittest.TestCase):
    def test_soundness_and_expected_status(self):
        for path in load_boards():
            data = json.loads(path.read_text(encoding="utf-8"))
            obs = parse_observation(data)
            truth = {(r, c) for r, c in (tuple(x) for x in (obs.true_mines or ()))}
            budget = 8.0 if len(obs.unknown_cells()) > SLOW_UNKNOWN else 60.0
            res = classify_observation(obs, SolverOptions(max_seconds=budget),
                                       total_budget_s=budget)
            self.assertIn(res.status, ("SAT", "UNSAT", "TIMEOUT"), path.name)
            self.assertEqual(len(res.verdicts), len(obs.unknown_cells()))
            self.assertEqual(res.stats.get("models_invalid", 0), 0,
                             f"{path.name}: có model không thoả mệnh đề")
            if res.status == "UNSAT":
                self.assertTrue(all(v.status == UNDETERMINED
                                    for v in res.verdicts.values()))
            for pos, verdict in res.verdicts.items():
                actual = pos in truth
                if verdict.status == SAFE:
                    self.assertFalse(actual, f"{path.name}: SAFE sai tại {pos}")
                elif verdict.status == MINE:
                    self.assertTrue(actual, f"{path.name}: MINE sai tại {pos}")

    def test_unsat_boards(self):
        expected = {"b04_4x4_vung_0_co_T_mau_thuan",
                    "b05_2x2_co_F_mau_thuan",
                    "b06_2x2_so_mau_thuan"}
        got = set()
        for path in load_boards():
            data = json.loads(path.read_text(encoding="utf-8"))
            obs = parse_observation(data)
            res = classify_observation(obs, SolverOptions(max_seconds=10),
                                       total_budget_s=20.0)
            if res.status == "UNSAT":
                got.add(path.stem)
        self.assertEqual(got, expected)

    def test_model_validation(self):
        """Mọi model mà solver trả về khi SAT phải thoả mọi mệnh đề của KB."""
        from Source.dpll import DPLLSolver
        for path in load_boards()[:8]:
            data = json.loads(path.read_text(encoding="utf-8"))
            obs = parse_observation(data)
            kb = build_kb(obs)
            solver = DPLLSolver(kb.cnf.clauses, kb.num_vars)
            res = solver.solve()
            if res.status == "SAT":
                self.assertTrue(solver.validate_model(res.model), path.name)


if __name__ == "__main__":
    unittest.main()
