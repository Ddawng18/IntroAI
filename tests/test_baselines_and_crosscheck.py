"""Unit tests for Validator, Local Rules, Exhaustive Backtracking, and DPLL Cross-Check."""

from __future__ import annotations

import unittest

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.entailment import solve_with_dpll
from Source.models import CellConclusion, Status, parse_board_dict
from Source.validator import validate_assignment, validate_witness_models


class TestValidator(unittest.TestCase):
    def test_valid_and_invalid_assignments(self) -> None:
        board = parse_board_dict({"board": ["1?", "F?"], "total_mines": 2})

        # Valid: (0,0)=False, (0,1)=False, (1,0)=True, (1,1)=True -> clue (0,0)=1? Wait:
        # Neighbors of (0,0) are (0,1), (1,0), (1,1). If (1,0)=True and (1,1)=True -> 2 mines!
        # Valid assignment for total_mines=2 is actually impossible here; let's test with total_mines=1.
        board1 = parse_board_dict({"board": ["1?", "F?"], "total_mines": 1})
        good = {"M_0_0": False, "M_0_1": False, "M_1_0": True, "M_1_1": False}
        ok, err = validate_assignment(board1, good)
        self.assertTrue(ok, err)

        # Wrong clue sum
        bad_clue = {"M_0_0": False, "M_0_1": True, "M_1_0": True, "M_1_1": False}
        ok, _ = validate_assignment(board1, bad_clue)
        self.assertFalse(ok)

        # Flagged cell marked safe
        bad_flag = {"M_0_0": False, "M_0_1": True, "M_1_0": False, "M_1_1": False}
        ok, _ = validate_assignment(board1, bad_flag)
        self.assertFalse(ok)

        # Opened cell marked mine
        bad_open = {"M_0_0": True, "M_0_1": False, "M_1_0": True, "M_1_1": False}
        ok, _ = validate_assignment(board1, bad_open)
        self.assertFalse(ok)


class TestLocalRules(unittest.TestCase):
    def test_local_rules_solves_simple_and_fails_on_121(self) -> None:
        # Simple cascade: (0,0)=0 -> (0,1),(1,0),(1,1) safe; (0,2)=1 -> (1,2) mine
        simple = parse_board_dict({"board": ["0?1", "???"]})
        out_simple = solve_with_local_rules(simple, record_trace=True)
        self.assertEqual(out_simple.status, Status.SAT)
        self.assertEqual(out_simple.inferences["(0,1)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out_simple.inferences["(1,0)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out_simple.inferences["(1,1)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out_simple.inferences["(1,2)"].conclusion, CellConclusion.MINE)

        # 1-2-1 pattern: Local rules cannot deduce anything, whereas DPLL deduces all 3 cells!
        pat121 = parse_board_dict({"board": ["121", "???"]})
        out_local = solve_with_local_rules(pat121)
        out_dpll, _ = solve_with_dpll(pat121)
        self.assertEqual(out_local.status, Status.SAT)
        for key in ("(1,0)", "(1,1)", "(1,2)"):
            self.assertEqual(out_local.inferences[key].conclusion, CellConclusion.UNKNOWN)
        self.assertEqual(out_dpll.inferences["(1,0)"].conclusion, CellConclusion.MINE)
        self.assertEqual(out_dpll.inferences["(1,1)"].conclusion, CellConclusion.SAFE)
        self.assertEqual(out_dpll.inferences["(1,2)"].conclusion, CellConclusion.MINE)


class TestCrossCheckDPLLvsBacktracking(unittest.TestCase):
    def test_exact_agreement_across_small_boards(self) -> None:
        cases = [
            {"board": ["1?"], "total_mines": 1},
            {"board": ["0?"]},
            {"board": ["121", "???"]},
            {"board": ["1221", "????"]},
            {"board": ["1?", "?1"]},
            {"board": ["120", "???"]},  # Indirect UNSAT
            {"board": ["1??", "???"], "total_mines": 1},  # Global T deduction
            {"board": ["0??", "???", "???"]},  # Isolated unknowns without T
            {"board": ["F2?", "1??", "???"]},  # With flags
            {"board": ["111", "1?1", "111"]},  # Center must be MINE
            {"board": ["111", "1?1", "112"]},  # Indirect UNSAT
            {"board": ["01?", "02?", "01?"], "total_mines": 2},
        ]

        for idx, raw in enumerate(cases):
            board = parse_board_dict(raw)
            dpll_out, dpll_witnesses = solve_with_dpll(board)
            bt_out, bt_witnesses = solve_with_backtracking(board)

            self.assertEqual(
                dpll_out.status,
                bt_out.status,
                f"Status mismatch on case #{idx}: {raw}",
            )

            dpll_val = validate_witness_models(board, dpll_witnesses)
            bt_val = validate_witness_models(board, bt_witnesses)
            if dpll_out.status == Status.SAT:
                self.assertTrue(
                    dpll_val.valid,
                    f"DPLL witness invalid on case #{idx}: {dpll_val.details}",
                )
            else:
                self.assertIsNone(dpll_val.valid, f"Unexpected DPLL validation on case #{idx}")
            if bt_out.status == Status.SAT:
                self.assertTrue(
                    bt_val.valid,
                    f"BT witness invalid on case #{idx}: {bt_val.details}",
                )
            else:
                self.assertIsNone(bt_val.valid, f"Unexpected BT validation on case #{idx}")

            if dpll_out.status == Status.SAT:
                self.assertEqual(set(dpll_out.inferences.keys()), set(bt_out.inferences.keys()))
                for cell_key in dpll_out.inferences:
                    self.assertEqual(
                        dpll_out.inferences[cell_key].conclusion,
                        bt_out.inferences[cell_key].conclusion,
                        f"Conclusion mismatch at {cell_key} on case #{idx}: {raw}",
                    )


if __name__ == "__main__":
    unittest.main()
