"""Kiểm thử suy diễn entailment: SAFE / MINE / UNKNOWN."""

from __future__ import annotations

import unittest
from pathlib import Path

from Source.board import load_observation, parse_observation
from Source.dpll import SolverOptions
from Source.entailment import (MINE, SAFE, UNDETERMINED, classify,
                               classify_observation)
from Source.knowledge import build_kb


def verdicts(board: list[str], total=None, use_total=True):
    obs = parse_observation({"board": board, "total_mines": total})
    res = classify_observation(obs, use_total_mines=use_total,
                               total_budget_s=30.0)
    return res, {pos: v.status for pos, v in res.verdicts.items()}


class TestSpecExamples(unittest.TestCase):
    def test_board_1_question_marks_mine(self):
        """Ví dụ trong đề: {"board": ["1?"], "total_mines": 1} → (0,1) là MINE."""
        res, v = verdicts(["1?"], 1)
        self.assertEqual(res.status, "SAT")
        self.assertEqual(v[(0, 1)], MINE)

    def test_board_0_question_marks_safe(self):
        """Đề nêu: với board ["0?"], ô đó là SAFE (không khai báo T)."""
        _, v = verdicts(["0?"], None)
        self.assertEqual(v[(0, 1)], SAFE)


class TestReasoning(unittest.TestCase):
    def test_pattern_1_2_1_needs_combinatorial_reasoning(self):
        res, v = verdicts(["???", "121"], 2)
        self.assertEqual(v, {(0, 0): MINE, (0, 1): SAFE, (0, 2): MINE})

    def test_undetermined_cells_are_not_guessed(self):
        res, v = verdicts(["?1?"], None)
        self.assertEqual(set(v.values()), {UNDETERMINED})
        self.assertEqual(len(v), 2)

    def test_undetermined_has_two_models(self):
        obs = parse_observation({"board": ["?1?"]})
        res = classify(build_kb(obs, use_total_mines=False), want_witness=True,
                       total_budget_s=10.0)
        self.assertEqual(len(res.witnesses), 2)
        for pair in res.witnesses.values():
            self.assertNotEqual(pair["with_mine"], pair["without_mine"])

    def test_total_mines_contradicts_flags_is_unsat(self):
        """T nhỏ hơn số cờ (hoặc lớn hơn số ô) là mâu thuẫn logic → UNSAT."""
        for board, total in ((["FF", "??"], 1), (["??"], 5)):
            res, labels = verdicts(board, total)
            self.assertEqual(res.status, "UNSAT", board)
            self.assertEqual(set(labels.values()), {UNDETERMINED})

    def test_contradiction_reports_unsat(self):
        for board, total in ((["0000", "0000", "00??", "0000"], 1),
                             (["F1", "F?"], 2),
                             (["12", "??"], 1)):
            res, v = verdicts(board, total)
            self.assertEqual(res.status, "UNSAT", board)
            self.assertEqual(set(v.values()), {UNDETERMINED})
            for verdict in res.verdicts.values():
                self.assertIn("mâu thuẫn", verdict.evidence["reason"])

    def test_total_mines_makes_difference(self):
        """Cùng quan sát: không có T thì SAFE, có T = 1 thì UNSAT."""
        _, without = verdicts(["0000", "0000", "00??", "0000"], None)
        self.assertEqual(without, {(2, 2): SAFE, (2, 3): SAFE})
        res, _ = verdicts(["0000", "0000", "00??", "0000"], 1)
        self.assertEqual(res.status, "UNSAT")

    def test_flag_cells_are_not_queried(self):
        res, v = verdicts(["F1", "??"], 1)
        self.assertNotIn((0, 0), v)       # ô 'F' không phải ô chưa mở


class TestEvidence(unittest.TestCase):
    def test_each_verdict_has_evidence(self):
        res, _ = verdicts(["000", "0?0", "000"])
        for verdict in res.verdicts.values():
            self.assertEqual(verdict.status, SAFE)
            self.assertEqual(verdict.evidence["method"], "refutation")
            self.assertEqual(verdict.evidence["result"], "UNSAT")
            self.assertIn("explanation", verdict.evidence)

    def test_local_rule_explanation_present(self):
        res, _ = verdicts(["000", "0?0", "000"])
        v = res.verdicts[(1, 1)]
        self.assertTrue(any("an toàn" in r for r in v.evidence["local_rules"]))

    def test_sat_calls_counted(self):
        res, _ = verdicts(["1?", "??"], 1)
        self.assertGreaterEqual(res.stats["sat_calls"], 1 + len(res.verdicts))
        self.assertIn("elapsed_ms", res.stats)
        self.assertIn("branches", res.stats)

    def test_unsat_has_no_sat_calls_per_cell(self):
        res, _ = verdicts(["12", "??"], 1)
        self.assertEqual(res.status, "UNSAT")
        self.assertEqual(res.stats["sat_calls"], 1)


class TestQueryModes(unittest.TestCase):
    """Chế độ mặc định (1 tru vấn/ô) và chế độ hai tru vấn (đặc tả) phải khớp."""

    def test_two_pass_matches_one_query(self):
        boards = ["b03_4x4_vung_0_khong_T", "b02_3x2_mau_1_2_1",
                  "b08_5x5_ngau_nhien", "b04_4x4_vung_0_co_T_mau_thuan",
                  "b09_6x6_ngau_nhien"]
        base = Path(__file__).resolve().parent / "boards"
        for name in boards:
            obs = load_observation(base / f"{name}.json")
            one = classify_observation(obs, SolverOptions(max_seconds=10),
                                       total_budget_s=30.0)
            two = classify_observation(obs, SolverOptions(max_seconds=10),
                                       total_budget_s=30.0, two_pass=True)
            self.assertEqual(one.status, two.status, name)
            for pos, verdict in one.verdicts.items():
                self.assertEqual(two.verdicts[pos].status, verdict.status,
                                 f"{name} {pos}")
            self.assertEqual(two.stats["models_invalid"], 0)

    def test_two_pass_uses_two_queries_per_cell(self):
        obs = load_observation(Path(__file__).resolve().parent / "boards"
                               / "b02_3x2_mau_1_2_1.json")
        res = classify_observation(obs, SolverOptions(max_seconds=10),
                                   total_budget_s=30.0, two_pass=True)
        unknown = len(obs.unknown_cells())
        self.assertEqual(res.verdicts[(0, 0)].evidence["mode"], "two_pass")
        # 1 lần kiểm KB + 1..2 tru vấn cho mỗi ô (UNSAT ở tru vấn đầu thì dừng)
        self.assertGreaterEqual(res.stats["sat_calls"], 1 + unknown)
        self.assertLessEqual(res.stats["sat_calls"], 1 + 2 * unknown)
        self.assertEqual(res.stats["sat_calls"], 1 + res.stats["queries"])

    def test_default_mode_uses_one_query_per_cell(self):
        obs = load_observation(Path(__file__).resolve().parent / "boards"
                               / "b02_3x2_mau_1_2_1.json")
        res = classify_observation(obs, SolverOptions(max_seconds=10),
                                   total_budget_s=30.0)
        self.assertEqual(res.verdicts[(0, 0)].evidence["mode"], "one_query")
        self.assertEqual(res.stats["sat_calls"], 1 + len(obs.unknown_cells()))

    def test_every_model_is_validated(self):
        obs = load_observation(Path(__file__).resolve().parent / "boards"
                               / "b11_8x8_ngau_nhien.json")
        res = classify_observation(obs, SolverOptions(max_seconds=10),
                                   total_budget_s=30.0)
        self.assertGreater(res.stats["models_checked"], 0)
        self.assertEqual(res.stats["models_invalid"], 0)


if __name__ == "__main__":
    unittest.main()
