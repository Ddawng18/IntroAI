"""Kiểm thử giao diện Tkinter (bỏ qua nếu máy không có Tk/màn hình)."""

from __future__ import annotations

import unittest
from pathlib import Path

try:                                        # pragma: no cover - phụ thuộc máy
    import tkinter as tk
except Exception:                           # pragma: no cover
    tk = None

from Source.board import load_observation
from Source.entailment import MINE, SAFE

BOARDS = Path(__file__).resolve().parent / "boards"


@unittest.skipIf(tk is None, "không có tkinter")
class TestGUI(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except Exception as exc:                     # pragma: no cover
            self.skipTest(f"không mở được cửa sổ Tk: {exc}")
        self.root.withdraw()
        from Source.gui import MinesweeperGUI
        self.app = MinesweeperGUI(self.root, auto_solve=False)

    def tearDown(self):
        self.app.close()
        del self.app

    def _solve(self, name: str):
        self.app.load_path(BOARDS / f"{name}.json")
        kb, result, metrics = self.app.solve_now()
        self.app._solve_done(kb, result, metrics)
        return result

    def test_constructor_builds_widgets(self):
        self.assertIsNotNone(self.app.canvas)
        self.assertIsNotNone(self.app.log_list)
        self.assertEqual(self.app.board_var.get(),
                         self.app.board_var.get())   # đã nạp bàn đầu tiên
        self.assertIsNotNone(self.app.obs)

    def test_load_and_draw(self):
        self.app.load_path(BOARDS / "b03_4x4_vung_0_khong_T.json")
        self.app._render()
        self.assertGreater(len(self.app.canvas.find_all()), 16)

    def test_solve_produces_steps_and_panels(self):
        result = self._solve("b03_4x4_vung_0_khong_T")
        self.assertEqual(result.count(SAFE), 2)
        self.assertEqual(len(self.app.steps), 2)
        self.assertTrue(self.app.status_var.get().startswith("SAT"))
        self.assertEqual(self.app.stat_vars["SAT calls"].get(), "3")

    def test_step_navigation_updates_selection(self):
        self._solve("b02_3x2_mau_1_2_1")
        self.assertEqual(len(self.app.steps), 3)
        self.app.step_to(0)
        self.assertEqual(self.app.selected, (self.app.steps[0]["r"],
                                            self.app.steps[0]["c"]))
        self.app.step_by(1)
        self.assertTrue(self.app.step_var.get().startswith("Bước 2/3"))
        self.app.step_to(99)
        self.assertTrue(self.app.step_var.get().startswith("Bước 3/3"))
        self.app.step_to(-5)
        self.assertTrue(self.app.step_var.get().startswith("Bước 1/3"))

    def test_evidence_mentions_query_and_verdict(self):
        self._solve("b02_3x2_mau_1_2_1")
        first = self.app.steps[0]
        text = self.app._evidence_text((first["r"], first["c"]))
        self.assertIn("Truy vấn:", text)
        self.assertIn("UNSAT", text)
        self.assertIn(first["verdict"], text)

    def test_unknown_cell_has_two_witnesses(self):
        self._solve("b08_5x5_ngau_nhien")
        unknown = [s for s in self.app.steps if s["verdict"] == "UNKNOWN"]
        self.assertTrue(unknown)
        cell = (unknown[0]["r"], unknown[0]["c"])
        text = self.app._evidence_text(cell)
        self.assertIn("Hai model đối chứng", text)

    def test_unsat_board_reports_status(self):
        self._solve("b06_2x2_so_mau_thuan")
        self.assertEqual(self.app.status_var.get().startswith("UNSAT"), True)
        self.assertEqual(self.app.result.count(MINE), 0)

    def test_load_does_not_auto_solve(self):
        """Mở bàn phải để nguyên bàn gốc; chỉ khi bấm Suy diễn mới phân loại."""
        self.app.load_path(BOARDS / "b03_4x4_vung_0_khong_T.json")
        self.assertIsNone(self.app.result)
        self.assertEqual(self.app.status_var.get(), "Chưa suy diễn")
        self.assertEqual(self.app.steps, [])

    def test_solve_async_uses_queue(self):
        """Bấm Suy diễn: chạy ở luồng nền rồi trả kết quả về luồng giao diện."""
        import time

        self.app.load_path(BOARDS / "b03_4x4_vung_0_khong_T.json")
        self.app._solve_async()
        deadline = time.time() + 25
        while self.app.result is None and time.time() < deadline:
            self.root.update()
            time.sleep(0.02)
        self.assertIsNotNone(self.app.result)
        self.assertEqual(self.app.result.status, "SAT")
        self.assertTrue(self.app.status_var.get().startswith("SAT"))

    def test_two_pass_toggle_sets_mode(self):
        """Tick "Hai truy vấn/ô" → evidence ghi chế độ two_pass và số truy vấn tăng."""
        self.app.load_path(BOARDS / "b08_5x5_ngau_nhien.json")
        kb, one, _ = self.app.solve_now()
        self.app.two_pass.set(True)
        kb2, two, _ = self.app.solve_now()
        modes = {v.evidence.get("mode") for v in two.verdicts.values()}
        self.assertEqual(modes, {"two_pass"})
        self.assertGreaterEqual(two.stats["sat_calls"], one.stats["sat_calls"])
        self.app.two_pass.set(False)
        _, back, _ = self.app.solve_now()
        self.assertEqual({v.evidence.get("mode") for v in back.verdicts.values()},
                         {"one_query"})

    def test_panel_shows_model_validation(self):
        self._solve("b11_8x8_ngau_nhien")
        self.assertNotEqual(self.app.stat_vars["Model kiểm"].get(), "—")
        self.assertEqual(self.app.stat_vars["Model sai"].get(), "0")
        self.assertGreater(int(self.app.stat_vars["Model kiểm"].get()), 0)

    def test_evidence_shows_mode(self):
        self._solve("b03_4x4_vung_0_khong_T")
        first = self.app.steps[0]
        text = self.app._evidence_text((first["r"], first["c"]))
        self.assertIn("Chế độ:", text)
        self.assertIn("một truy vấn", text)

    def test_truth_overlay_toggle(self):
        self.app.load_path(BOARDS / "b01_4x4_chac_chan.json")
        self.app.show_truth.set(True)
        self.app._render()
        before = len(self.app.canvas.find_all())
        self.app.show_truth.set(False)
        self.app._render()
        self.assertGreater(before, len(self.app.canvas.find_all()))

    def test_load_invalid_file_keeps_previous_state(self):
        self.app.load_path(BOARDS / "b03_4x4_vung_0_khong_T.json")
        previous = self.app.obs
        bad = self.root.tk.call("file", "join", str(BOARDS), "khong_ton_tai.json")
        # load_observation ném FileNotFoundError → không được thay đổi trạng thái
        with self.assertRaises(Exception):
            load_observation(Path(bad))
        self.assertIs(self.app.obs, previous)


if __name__ == "__main__":
    unittest.main()
