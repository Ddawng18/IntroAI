"""Kiá»ƒm thá»­ Ä‘á»c/kiá»ƒm tra/Ã¡nh xáº¡ Ã´ cá»§a bÃ n."""

from __future__ import annotations

import unittest

from Source.board import (InvalidInput, Observation, parse_observation,
                          render_board, solution_consistency)


class TestParse(unittest.TestCase):
    def test_example_from_spec(self):
        obs = parse_observation({"board": ["1?"], "total_mines": 1})
        self.assertEqual((obs.rows, obs.cols), (1, 2))
        self.assertEqual(obs.total_mines, 1)
        self.assertEqual(obs.unknown_cells(), [(0, 1)])
        self.assertEqual(obs.opened(), [(0, 0, 1)])

    def test_var_mapping_roundtrip(self):
        obs = parse_observation({"board": ["???", "???", "???"]})
        for r in range(3):
            for c in range(3):
                var = obs.var(r, c)
                self.assertEqual(obs.cell_of(var), (r, c))
        self.assertEqual(obs.var(0, 0), 1)
        self.assertEqual(obs.var(2, 2), 9)

    def test_neighbours_corner_and_center(self):
        obs = parse_observation({"board": ["???", "???", "???"]})
        self.assertEqual(len(obs.neighbors(0, 0)), 3)
        self.assertEqual(len(obs.neighbors(1, 1)), 8)
        self.assertEqual(len(obs.neighbors(0, 1)), 5)

    def test_flags_and_unknown(self):
        obs = parse_observation({"board": ["F?", "?1"], "total_mines": 2})
        self.assertEqual(obs.flags(), [(0, 0)])
        self.assertEqual(len(obs.unknown_cells()), 2)


class TestInvalid(unittest.TestCase):
    def test_missing_board(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"total_mines": 1})

    def test_empty_board(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"board": []})

    def test_ragged_rows(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"board": ["??", "???"]})

    def test_bad_char(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"board": ["?x"]})

    def test_bad_total_type(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"board": ["?"], "total_mines": "1"})

    def test_negative_total_is_invalid(self):
        with self.assertRaises(InvalidInput):
            parse_observation({"board": ["??"], "total_mines": -1})

    def test_total_greater_than_cells_is_contradiction_not_invalid(self):
        """T > số ô là mâu thuẫn logic → KB báo UNSAT, không phải lỗi định dạng."""
        obs = parse_observation({"board": ["??"], "total_mines": 5})
        self.assertTrue(obs.warnings)

    def test_total_smaller_than_flags_is_contradiction_not_invalid(self):
        obs = parse_observation({"board": ["FF"], "total_mines": 1})
        self.assertTrue(obs.warnings)


class TestSoftCheck(unittest.TestCase):
    def test_impossible_clue_is_warning_not_error(self):
        obs = parse_observation({"board": ["8?"], "total_mines": 1})
        self.assertTrue(obs.warnings)          # cáº£nh bÃ¡o má»m
        self.assertEqual(obs.rows, 1)          # váº«n dá»±ng Ä‘Æ°á»£c KB Ä‘á»ƒ solver bÃ¡o UNSAT

    def test_consistency_with_solution(self):
        obs = parse_observation({"board": ["1?", "??"], "total_mines": 1,
                                 "true_mines": [[0, 1]]})
        info = solution_consistency(obs)
        self.assertTrue(info["available"])
        self.assertTrue(info["consistent"])

    def test_inconsistent_with_solution(self):
        # Hai mìn kề nhưng ô (0,0) ghi 1 → đáp án không khớp quan sát.
        obs = parse_observation({"board": ["1?", "??"], "total_mines": 2,
                                 "true_mines": [[0, 1], [1, 1]]})
        info = solution_consistency(obs)
        self.assertFalse(info["consistent"])


class TestRender(unittest.TestCase):
    def test_render_marks(self):
        obs = parse_observation({"board": ["1?"]})
        text = render_board(obs, {(0, 1): "m"})
        self.assertIn("m", text)
        self.assertIn("1", text)

    def test_summary(self):
        obs = parse_observation({"board": ["F?", "?1"], "total_mines": 2})
        s = obs.summary()
        self.assertEqual(s["unknown"], 2)
        self.assertEqual(s["flagged"], 1)


if __name__ == "__main__":
    unittest.main()

