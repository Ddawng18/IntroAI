"""CLI integration tests: statuses, JSON, --algo all, save-sat, limits, errors."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _run(*args: str, timeout: float = 60.0) -> subprocess.CompletedProcess:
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
        timeout=timeout,
    )


class TestCLI(unittest.TestCase):
    def test_sample_mine(self) -> None:
        result = _run("--input", "tests/sample_mine.json", "--algo", "dpll", "--trace")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["status"], "SAT")
        self.assertEqual(payload["inferences"]["(0,1)"]["conclusion"], "MINE")
        self.assertTrue(payload["inferences"]["(0,1)"]["evidence"]["trace"])

    def test_invalid_board_exit_code_and_status(self) -> None:
        result = _run("--input", "tests/invalid_board.json", "--algo", "dpll")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["status"], "INVALID")

    def test_all_algorithms_shape(self) -> None:
        result = _run("--input", "tests/bench_02_4x4_sat_only_121.json", "--algo", "all")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(set(payload), {"results"})
        self.assertEqual(len(payload["results"]), 3)

    def test_save_sat_and_output(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sat_path = Path(td) / "sat.json"
            out_path = Path(td) / "out.json"
            result = _run(
                "--input",
                "tests/bench_02_4x4_sat_only_121.json",
                "--algo",
                "dpll",
                "--save-sat",
                str(sat_path),
                "--output",
                str(out_path),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(sat_path.exists())
            self.assertTrue(out_path.exists())
            sat = json.loads(sat_path.read_text(encoding="utf-8"))
            self.assertEqual(sat["base_kb"]["status"], "SAT")
            self.assertTrue(sat["queries"])

    def test_timeout_is_not_unsat(self) -> None:
        result = _run(
            "--input",
            "tests/bench_02_4x4_sat_only_121.json",
            "--algo",
            "dpll",
            "--timeout",
            "0",
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["status"], "TIMEOUT")
        self.assertEqual(payload["inferences"], {})

    def test_tiny_memory_is_out_of_memory(self) -> None:
        result = _run(
            "--input",
            "tests/bench_02_4x4_sat_only_121.json",
            "--algo",
            "dpll",
            "--memory-limit",
            "0.0001",
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["status"], "OUT_OF_MEMORY")
        self.assertEqual(payload["inferences"], {})

    def test_local_t0_is_unsat(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "t0.json"
            path.write_text('{"board":["1?"],"total_mines":0}', encoding="utf-8")
            result = _run("--input", str(path), "--algo", "local")
            payload = json.loads(result.stdout)
            self.assertEqual(payload["status"], "UNSAT")
            self.assertEqual(payload["inferences"], {})
            self.assertIsNone(payload["validation"]["valid"])

    def test_invalid_utf8_is_invalid_json(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "bad.json"
            path.write_bytes(b"\xff\xfe{}")
            result = _run("--input", str(path), "--algo", "dpll")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["status"], "INVALID")


if __name__ == "__main__":
    unittest.main()
