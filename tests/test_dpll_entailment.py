"""Unit tests for DPLL SAT solver and Safe Entailment engine."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from Source.dpll import dpll_solve
from Source.entailment import solve_with_dpll
from Source.models import CellConclusion, Status, parse_board_dict


class TestDPLL(unittest.TestCase):
    def test_sat_and_unsat_basic(self) -> None:
        # (x1 ∨ x2) ∧ (¬x1 ∨ x2) ∧ (¬x2) -> UNSAT
        res_unsat = dpll_solve([(1, 2), (-1, 2), (-2,)], record_trace=True)
        self.assertEqual(res_unsat.status, Status.UNSAT)
        self.assertIsNone(res_unsat.assignment)
        self.assertTrue(any(e["action"] == "conflict" for e in res_unsat.trace))

        # (x1 ∨ x2) ∧ (¬x1 ∨ x3) ∧ (¬x2) -> SAT with x1=True, x2=False, x3=True
        res_sat = dpll_solve([(1, 2), (-1, 3), (-2,)], record_trace=True)
        self.assertEqual(res_sat.status, Status.SAT)
        assert res_sat.assignment is not None
        self.assertTrue(res_sat.assignment[1])
        self.assertFalse(res_sat.assignment[2])
        self.assertTrue(res_sat.assignment[3])


class TestEntailment(unittest.TestCase):
    def test_pdf_examples(self) -> None:
        b_mine = parse_board_dict({"board": ["1?"], "total_mines": 1})
        out_mine, _ = solve_with_dpll(b_mine, record_trace=True)
        self.assertEqual(out_mine.status, Status.SAT)
        self.assertEqual(out_mine.inferences["(0,1)"].conclusion, CellConclusion.MINE)
        self.assertEqual(out_mine.inferences["(0,1)"].evidence.query_mine, "SAT")
        self.assertEqual(out_mine.inferences["(0,1)"].evidence.query_safe, "UNSAT")

        b_safe = parse_board_dict({"board": ["0?"]})
        out_safe, _ = solve_with_dpll(b_safe, record_trace=True)
        self.assertEqual(out_safe.status, Status.SAT)
        self.assertEqual(out_safe.inferences["(0,1)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out_safe.inferences["(0,1)"].evidence.query_mine, "UNSAT")
        self.assertEqual(out_safe.inferences["(0,1)"].evidence.query_safe, "SAT")

    def test_121_pattern_only_sat_solves(self) -> None:
        board = parse_board_dict({"board": ["121", "???"]})
        out_pl, _ = solve_with_dpll(board, use_pure_literal=True, record_trace=True)
        out_no_pl, _ = solve_with_dpll(board, use_pure_literal=False)

        for out in (out_pl, out_no_pl):
            self.assertEqual(out.status, Status.SAT)
            self.assertEqual(out.inferences["(1,0)"].conclusion, CellConclusion.MINE)
            self.assertEqual(out.inferences["(1,1)"].conclusion, CellConclusion.SAFE)
            self.assertEqual(out.inferences["(1,2)"].conclusion, CellConclusion.MINE)

    def test_ambiguous_board_returns_unknown(self) -> None:
        board = parse_board_dict({"board": ["1?", "?1"]})
        out, _ = solve_with_dpll(board)
        self.assertEqual(out.status, Status.SAT)
        self.assertEqual(out.inferences["(0,1)"].conclusion, CellConclusion.UNKNOWN)
        self.assertEqual(out.inferences["(1,0)"].conclusion, CellConclusion.UNKNOWN)

    def test_indirect_unsat_returns_no_inferences(self) -> None:
        # (0,2)=0 forces (1,1) and (1,2) safe, leaving only (1,0) for clue (0,1)=2 -> UNSAT
        board = parse_board_dict({"board": ["120", "???"]})
        out, _ = solve_with_dpll(board, record_trace=True)
        self.assertEqual(out.status, Status.UNSAT)
        self.assertEqual(out.inferences, {})

    def test_total_mines_global_inference(self) -> None:
        # Clue (0,0)=1 accounts for the only mine on the board -> (0,2) and (1,2) must be SAFE
        board = parse_board_dict({"board": ["1??", "???"], "total_mines": 1})
        out, _ = solve_with_dpll(board)
        self.assertEqual(out.status, Status.SAT)
        self.assertEqual(out.inferences["(0,2)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out.inferences["(1,2)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out.inferences["(0,1)"].conclusion, CellConclusion.UNKNOWN)
        self.assertEqual(out.inferences["(1,0)"].conclusion, CellConclusion.UNKNOWN)
        self.assertEqual(out.inferences["(1,1)"].conclusion, CellConclusion.UNKNOWN)

    def test_save_sat_option(self) -> None:
        board = parse_board_dict({"board": ["121", "???"]})
        with tempfile.TemporaryDirectory() as tmpdir:
            sat_path = Path(tmpdir) / "sat_results.json"
            out, _ = solve_with_dpll(board, save_sat_path=sat_path)
            self.assertEqual(out.status, Status.SAT)
            self.assertTrue(sat_path.exists())
            saved = json.loads(sat_path.read_text(encoding="utf-8"))
            self.assertEqual(saved["base_kb"]["status"], "SAT")
            self.assertIn("(1,1)", saved["queries"])

    def test_timeout_status(self) -> None:
        board = parse_board_dict({"board": ["121", "???"]})
        out, _ = solve_with_dpll(board, timeout_sec=0.0)
        self.assertEqual(out.status, Status.TIMEOUT)
        self.assertEqual(out.inferences, {})


if __name__ == "__main__":
    unittest.main()
