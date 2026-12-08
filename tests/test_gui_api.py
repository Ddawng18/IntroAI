"""Unit tests for the GUI backend API (P04 +10 bonus)."""

from __future__ import annotations

import unittest

from Source.gui import STATIC_DIR, list_test_boards, run_gui_solve


class TestGUIBackend(unittest.TestCase):
    def test_static_html_and_presets(self) -> None:
        html = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
        self.assertIn("Bảng mẫu", html)
        self.assertIn("Giải &amp; phát lại", html)
        self.assertIn("Vết phát lại", html)
        self.assertIn("Mở tệp JSON", html)
        self.assertIn("Tải JSON kết quả", html)
        self.assertNotIn("🔍", html)
        boards = list_test_boards()
        self.assertGreaterEqual(len(boards), 14)
        self.assertTrue(all(board.get("description_vi") for board in boards))

    def test_gui_solve_dpll_with_trace(self) -> None:
        res = run_gui_solve(
            {
                "board": ["0000", "0000", "121?", "????"],
                "total_mines": None,
                "algo": "dpll",
                "timeout": 5.0,
                "use_pure_literal": True,
            }
        )
        self.assertEqual(res["status"], "SAT")
        self.assertEqual(res["inferences"]["(3,0)"]["conclusion"], "MINE")
        self.assertEqual(res["inferences"]["(3,1)"]["conclusion"], "SAFE")
        self.assertEqual(res["inferences"]["(3,2)"]["conclusion"], "MINE")
        self.assertTrue(len(res["trace"]) > 0)
        self.assertTrue(len(res["inferences"]["(3,1)"]["evidence"]["trace"]) > 0)

    def test_gui_compare_all_and_invalid(self) -> None:
        comp = run_gui_solve({"board": ["121", "???"], "algo": "all"})
        self.assertEqual(comp["mode"], "all")
        self.assertEqual(comp["results"]["dpll"]["status"], "SAT")
        self.assertEqual(comp["results"]["backtracking"]["status"], "SAT")
        self.assertEqual(comp["results"]["local"]["status"], "SAT")

        inv = run_gui_solve({"board": ["1X"], "algo": "dpll"})
        self.assertEqual(inv["status"], "INVALID")


if __name__ == "__main__":
    unittest.main()
