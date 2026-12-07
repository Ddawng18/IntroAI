"""Phase-1 safety regressions: local gate, validator N/A, resource limits, input errors."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.dpll import dpll_solve
from Source.entailment import solve_with_dpll
from Source.gui import run_gui_solve
from Source.models import (
    InputValidationError,
    Status,
    load_board_file,
    parse_board_dict,
)
from Source.validator import validate_witness_models

TESTS_DIR = Path(__file__).resolve().parent


class TestLocalSafetyGate(unittest.TestCase):
    def test_zero_total_mines_does_not_produce_mine(self) -> None:
        board = parse_board_dict({"board": ["1?"], "total_mines": 0})
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertEqual(dpll_out.status, Status.UNSAT)
        self.assertEqual(local_out.status, Status.UNSAT)
        self.assertEqual(local_out.inferences, {})
        self.assertTrue(local_out.complete)
        self.assertEqual(local_out.scope, "clue_only")

    def test_contradictory_flag_does_not_produce_safe_or_mine(self) -> None:
        board = parse_board_dict({"board": ["0F??", "????", "????", "????"]})
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertEqual(dpll_out.status, Status.UNSAT)
        self.assertEqual(local_out.status, Status.UNSAT)
        self.assertEqual(local_out.inferences, {})

    def test_local_evidence_is_rule_evidence_not_sat_query(self) -> None:
        board = parse_board_dict({"board": ["0?"]})
        out = solve_with_local_rules(board)
        self.assertEqual(out.status, Status.SAT)
        ev = out.inferences["(0,1)"].evidence
        self.assertEqual(ev.kind, "LOCAL_RULE")
        self.assertEqual(ev.query_mine, "N/A")
        self.assertEqual(ev.query_safe, "N/A")
        self.assertFalse(out.complete)
        self.assertEqual(out.scope, "clue_only")

    def test_local_gate_timeout_propagates(self) -> None:
        board = parse_board_dict({"board": ["1?"], "total_mines": 1})
        out = solve_with_local_rules(board, timeout_sec=0.0)
        self.assertEqual(out.status, Status.TIMEOUT)
        self.assertEqual(out.inferences, {})


class TestValidatorNA(unittest.TestCase):
    def test_no_witnesses_is_not_pass(self) -> None:
        board = parse_board_dict({"board": ["1?"], "total_mines": 0})
        report = validate_witness_models(board, [])
        self.assertFalse(report.checked)
        self.assertIsNone(report.valid)
        self.assertIn("No SAT witness", report.details or "")


class TestResourceLimits(unittest.TestCase):
    def test_dpll_memory_zero(self) -> None:
        result = dpll_solve([(1, 2), (-1, 2), (1, -2)], timeout_sec=None, memory_limit_mb=0.0)
        self.assertEqual(result.status, Status.OUT_OF_MEMORY)
        self.assertIsNone(result.assignment)

    def test_dpll_timeout_zero(self) -> None:
        result = dpll_solve([(1, 2), (-1, 2)], timeout_sec=0.0)
        self.assertEqual(result.status, Status.TIMEOUT)
        self.assertIsNone(result.assignment)

    def test_backtracking_timeout_zero(self) -> None:
        board = parse_board_dict({"board": ["1?"], "total_mines": 1})
        out, _ = solve_with_backtracking(board, timeout_sec=0.0)
        self.assertEqual(out.status, Status.TIMEOUT)
        self.assertEqual(out.inferences, {})


class TestInputErrors(unittest.TestCase):
    def test_invalid_utf8_file(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "bad.json"
            path.write_bytes(b"\xff\xfe{}")
            with self.assertRaises(InputValidationError):
                load_board_file(path)

    def test_directory_input(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(InputValidationError):
                load_board_file(td)


class TestNewBenchmarkBoards(unittest.TestCase):
    def test_sat_only_1221_is_actually_sat_only(self) -> None:
        board = load_board_file(TESTS_DIR / "bench_06_5x5_sat_only_1221.json")
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertEqual(dpll_out.status, Status.SAT)
        self.assertEqual(local_out.status, Status.SAT)
        self.assertLess(
            local_out.to_dict()["summary"]["safe_count"] + local_out.to_dict()["summary"]["mine_count"],
            dpll_out.to_dict()["summary"]["safe_count"] + dpll_out.to_dict()["summary"]["mine_count"],
        )

    def test_contradictory_flag_board(self) -> None:
        board = load_board_file(TESTS_DIR / "bench_15_4x4_contradictory_flag.json")
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertEqual(dpll_out.status, Status.UNSAT)
        self.assertEqual(local_out.status, Status.UNSAT)
        self.assertEqual(local_out.inferences, {})

    def test_zero_total_board(self) -> None:
        board = load_board_file(TESTS_DIR / "bench_16_4x4_zero_total_mines.json")
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertEqual(dpll_out.status, Status.UNSAT)
        self.assertEqual(local_out.status, Status.UNSAT)
        self.assertEqual(local_out.inferences, {})


class TestGUIErrors(unittest.TestCase):
    def test_gui_rejects_malformed_payloads(self) -> None:
        self.assertEqual(run_gui_solve([])["status"], "INVALID")
        self.assertEqual(run_gui_solve({"board": ["1?"], "timeout": "x"})["status"], "INVALID")
        self.assertEqual(
            run_gui_solve({"board": ["1?"], "use_pure_literal": "false"})["status"],
            "INVALID",
        )

    def test_gui_local_t0_is_unsat(self) -> None:
        out = run_gui_solve({"board": ["1?"], "total_mines": 0, "algo": "local"})
        self.assertEqual(out["status"], "UNSAT")
        self.assertEqual(out["inferences"], {})
        self.assertIsNone(out["validation"]["valid"])


if __name__ == "__main__":
    unittest.main()
