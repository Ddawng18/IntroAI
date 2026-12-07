"""Benchmark integration tests on a small temporary board set."""

from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from Source.benchmark import run_benchmark_suite

ROOT = Path(__file__).resolve().parent.parent


class TestBenchmark(unittest.TestCase):
    def test_small_suite_and_na_validation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            tests = root / "tests"
            outputs = root / "outputs"
            tests.mkdir()
            for name in (
                "bench_02_4x4_sat_only_121.json",
                "bench_15_4x4_contradictory_flag.json",
                "bench_16_4x4_zero_total_mines.json",
                "invalid_board.json",
            ):
                shutil.copy(ROOT / "tests" / name, tests / name)

            summary = run_benchmark_suite(
                tests_dir=tests,
                outputs_dir=outputs,
                timeout_sec=5.0,
                memory_limit_mb=256.0,
            )
            self.assertEqual(summary["environment"]["num_benchmarks"], 3)
            self.assertEqual(summary["edge_checks"]["invalid_input"]["status"], "INVALID")
            by_name = {b["name"]: b for b in summary["benchmarks"]}
            self.assertEqual(by_name["bench_02_4x4_sat_only_121"]["results"]["dpll"]["status"], "SAT")
            self.assertEqual(
                by_name["bench_15_4x4_contradictory_flag"]["results"]["dpll"]["status"],
                "UNSAT",
            )
            # No witnesses for UNSAT/local must be N/A, not a fake pass.
            self.assertIsNone(
                by_name["bench_15_4x4_contradictory_flag"]["results"]["local"]["valid"]
            )
            self.assertTrue((outputs / "experiment_summary.json").exists())
            self.assertTrue((outputs / "charts" / "runtime_comparison.svg").exists())


if __name__ == "__main__":
    unittest.main()
