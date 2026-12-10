"""Kiểm thử giao diện dòng lệnh: input sai, JSON output, cờ --two-pass."""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from Source.cli import main

BOARDS = Path(__file__).resolve().parent / "boards"


def run_cli(*argv: str) -> tuple[int, str]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = main(list(argv))
    return code, buffer.getvalue()


class TestSolveCLI(unittest.TestCase):
    def test_valid_board_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ketqua.json"
            code, text = run_cli("solve", "--input",
                                 str(BOARDS / "b02_3x2_mau_1_2_1.json"),
                                 "--output", str(out))
            self.assertEqual(code, 0)
            self.assertIn("SAT", text)
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(payload["status"], "SAT")
            self.assertEqual(payload["counts"]["MINE"], 2)
            for cell in payload["cells"]:
                self.assertIn(cell["verdict"], ("SAFE", "MINE", "UNKNOWN"))
                self.assertIn("query", cell["evidence"])

    def test_invalid_json_reports_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text('{"board": ["??", "?"]}', encoding="utf-8")
            out = Path(tmp) / "ketqua.json"
            code, text = run_cli("solve", "--input", str(bad), "--output", str(out))
            self.assertEqual(code, 1)
            self.assertIn("INVALID", text)
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(payload["status"], "INVALID")
            self.assertIn("error", payload)

    def test_missing_file_reports_invalid(self):
        code, text = run_cli("solve", "--input", "khong_ton_tai.json")
        self.assertEqual(code, 1)
        self.assertIn("INVALID", text)

    def test_unsat_board_has_no_conclusions(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ketqua.json"
            code, _ = run_cli("solve", "--input",
                              str(BOARDS / "b04_4x4_vung_0_co_T_mau_thuan.json"),
                              "--output", str(out))
            self.assertEqual(code, 0)
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(payload["status"], "UNSAT")
            self.assertEqual(payload["counts"]["SAFE"], 0)
            self.assertEqual(payload["counts"]["MINE"], 0)

    def test_two_pass_sets_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ketqua.json"
            run_cli("solve", "--input", str(BOARDS / "b03_4x4_vung_0_khong_T.json"),
                    "--two-pass", "--output", str(out))
            payload = json.loads(out.read_text(encoding="utf-8"))
            modes = {cell["evidence"].get("mode") for cell in payload["cells"]}
            self.assertEqual(modes, {"two_pass"})
            # 1 lần kiểm KB + 1..2 tru vấn mỗi ô
            calls = payload["stats"]["sat_calls"]
            unknown = len(payload["cells"])
            self.assertGreaterEqual(calls, 1 + unknown)
            self.assertLessEqual(calls, 1 + 2 * unknown)


if __name__ == "__main__":
    unittest.main()
