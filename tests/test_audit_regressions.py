"""Regression tests added by the Phase-1 audit: validator conclusions, N/A metrics,
reduced-scope KB equivalence, DPLL edge cases, CLI validation, and GUI HTTP."""

from __future__ import annotations

import itertools
import json
import os
import subprocess
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.cnf import Clause
from Source.dpll import dpll_solve
from Source.entailment import solve_with_dpll
from Source.gui import _GUIRequestHandler
from Source.kb import build_kb
from Source.models import (
    CellConclusion,
    CellEvidence,
    CellInference,
    SolverOutput,
    Status,
    parse_board_dict,
)
from Source.validator import validate_run

ROOT = Path(__file__).resolve().parent.parent


def _eval_cnf(clauses: list[Clause], assignment: dict[int, bool]) -> bool:
    for clause in clauses:
        if not clause:
            return False
        if not any(assignment.get(abs(lit), False) == (lit > 0) for lit in clause):
            return False
    return True


def _satisfying_primary(kb) -> set[tuple[bool, ...]]:
    cells = [(r, c) for r in range(kb.board.height) for c in range(kb.board.width)]
    result: set[tuple[bool, ...]] = set()
    for bits in itertools.product([False, True], repeat=len(cells)):
        assignment = {kb.vm.cell_var(r, c): b for (r, c), b in zip(cells, bits)}
        if _eval_cnf(kb.clauses, assignment):
            result.add(tuple(bits))
    return result


class TestValidatorConclusions(unittest.TestCase):
    def test_wrong_safe_conclusion_is_rejected(self) -> None:
        board = parse_board_dict({"board": ["1?", "F?"], "total_mines": 1})
        witness = {"M_0_0": False, "M_0_1": False, "M_1_0": True, "M_1_1": False}
        output = SolverOutput(algorithm="dpll", status=Status.SAT)
        output.inferences["(1,0)"] = CellInference(
            row=1,
            col=0,
            conclusion=CellConclusion.SAFE,
            evidence=CellEvidence(query_mine="UNSAT", query_safe="SAT"),
        )
        report = validate_run(board, output, [witness])
        self.assertTrue(report.checked)
        self.assertFalse(report.valid, report.details)
        self.assertIn("SAFE", report.details or "")

    def test_wrong_mine_conclusion_is_rejected(self) -> None:
        board = parse_board_dict({"board": ["0?"]})
        witness = {"M_0_0": False, "M_0_1": False}
        output = SolverOutput(algorithm="dpll", status=Status.SAT)
        output.inferences["(0,1)"] = CellInference(
            row=0,
            col=1,
            conclusion=CellConclusion.MINE,
            evidence=CellEvidence(query_mine="SAT", query_safe="UNSAT"),
        )
        report = validate_run(board, output, [witness])
        self.assertTrue(report.checked)
        self.assertFalse(report.valid, report.details)
        self.assertIn("MINE", report.details or "")

    def test_consistent_conclusions_pass(self) -> None:
        board = parse_board_dict({"board": ["0?"]})
        witness = {"M_0_0": False, "M_0_1": False}
        output = SolverOutput(algorithm="dpll", status=Status.SAT)
        output.inferences["(0,1)"] = CellInference(
            row=0,
            col=1,
            conclusion=CellConclusion.SAFE,
            evidence=CellEvidence(query_mine="UNSAT", query_safe="SAT"),
        )
        report = validate_run(board, output, [witness])
        self.assertTrue(report.valid, report.details)


class TestMetricApplicability(unittest.TestCase):
    def test_backtracking_marks_inapplicable_metrics_na(self) -> None:
        board = parse_board_dict({"board": ["121", "???"]})
        out, _ = solve_with_backtracking(board)
        metrics = out.to_dict()["metrics"]
        self.assertIsNone(metrics["sat_calls"])
        self.assertIsNone(metrics["propagations"])
        self.assertIsInstance(metrics["branches"], int)

    def test_dpll_and_local_keep_numeric_sat_calls(self) -> None:
        board = parse_board_dict({"board": ["121", "???"]})
        dpll_out, _ = solve_with_dpll(board)
        local_out = solve_with_local_rules(board)
        self.assertIsInstance(dpll_out.to_dict()["metrics"]["sat_calls"], int)
        self.assertIsInstance(local_out.to_dict()["metrics"]["sat_calls"], int)

    def test_board_unknown_count_is_reported_for_all_statuses(self) -> None:
        for raw in ({"board": ["121", "???"]}, {"board": ["120", "???"]}):
            board = parse_board_dict(raw)
            dpll_out, _ = solve_with_dpll(board)
            self.assertEqual(
                dpll_out.to_dict()["summary"]["board_unknown_count"],
                len(board.unknown_cells()),
            )


class TestReducedKBEquivalence(unittest.TestCase):
    def test_reduced_and_full_scope_kb_are_equivalent(self) -> None:
        cases = [
            {"board": ["1?", "??"]},
            {"board": ["2F?", "???"]},
            {"board": ["0??", "???"]},
            {"board": ["121", "???"]},
            {"board": ["1??", "???"], "total_mines": 1},
            {"board": ["F1?", "???"]},
        ]
        for raw in cases:
            board = parse_board_dict(raw)
            reduced = build_kb(board, reduce_known_neighbors=True)
            full = build_kb(board, reduce_known_neighbors=False)
            self.assertEqual(
                _satisfying_primary(reduced),
                _satisfying_primary(full),
                f"reduced/full KB mismatch for {raw}",
            )


class TestDPLLEdgeCases(unittest.TestCase):
    def test_fixed_edge_cases(self) -> None:
        cases = [
            ([], Status.SAT),
            ([()], Status.UNSAT),
            ([(1,)], Status.SAT),
            ([(1,), (-1,)], Status.UNSAT),
            ([(1, -1)], Status.SAT),  # tautology
            ([(1, 1, -2), (2,)], Status.SAT),  # repeated literal
            ([(1,), (-1, 2)], Status.SAT),  # unit chain
            ([(1, 2), (1, -2), (-1, 2), (-1, -2)], Status.UNSAT),
        ]
        for clauses, expected in cases:
            for pure in (True, False):
                result = dpll_solve(clauses, use_pure_literal=pure, timeout_sec=None)
                self.assertEqual(result.status, expected, f"{clauses=} pure={pure}")
                if result.status == Status.SAT:
                    self.assertIsNotNone(result.assignment)
                    assignment = dict(result.assignment or {})
                    for v in {abs(lit) for c in clauses for lit in c}:
                        assignment.setdefault(v, False)
                    self.assertTrue(_eval_cnf(clauses, assignment), clauses)


class TestCLIValidation(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        return subprocess.run(
            [sys.executable, "main.py", *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            timeout=60,
        )

    def test_invalid_numeric_options_are_rejected(self) -> None:
        for extra in (
            ("--timeout", "nan"),
            ("--timeout", "inf"),
            ("--timeout", "-1"),
            ("--memory-limit", "nan"),
            ("--memory-limit", "-1"),
        ):
            result = self._run("--input", "tests/sample_mine.json", *extra)
            self.assertEqual(result.returncode, 2, (extra, result.stderr))
            self.assertNotIn("Traceback", result.stderr)

    def test_directory_output_targets_are_rejected(self) -> None:
        for flag in ("--output", "--save-sat"):
            result = self._run("--input", "tests/sample_mine.json", flag, "tests")
            self.assertEqual(result.returncode, 2, (flag, result.stderr))
            self.assertNotIn("Traceback", result.stderr)


class TestGUIHTTP(unittest.TestCase):
    def test_http_endpoints_and_solve(self) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), _GUIRequestHandler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{port}"
        try:
            with urllib.request.urlopen(base + "/api/health", timeout=10) as response:
                self.assertEqual(json.loads(response.read())["status"], "ok")
            with urllib.request.urlopen(base + "/api/tests", timeout=10) as response:
                boards = json.loads(response.read())["boards"]
                self.assertGreaterEqual(len(boards), 16)
            request = urllib.request.Request(
                base + "/api/solve",
                data=json.dumps({"board": ["1?"], "total_mines": 1, "algo": "dpll"}).encode(),
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.loads(response.read())
                self.assertEqual(payload["status"], "SAT")
                self.assertEqual(payload["inferences"]["(0,1)"]["conclusion"], "MINE")
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
