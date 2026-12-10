"""Kiểm thử việc dựng KB từ bàn."""

from __future__ import annotations

import unittest

from Source.board import parse_observation
from Source.knowledge import build_kb


class TestKnowledgeBase(unittest.TestCase):
    def test_spec_example_units(self):
        """Bàn ["1?"]: KB phải có ¬M_0_0 và M_0_1."""
        kb = build_kb(parse_observation({"board": ["1?"], "total_mines": 1}))
        self.assertIn((-1,), kb.cnf.clauses)     # ô (0,0) đã mở → không phải mìn
        self.assertIn((2,), kb.cnf.clauses)      # ô (0,1) là mìn
        self.assertEqual(kb.num_vars, 2)
        self.assertEqual(kb.open_units, 1)
        self.assertEqual(kb.flag_units, 0)

    def test_flag_becomes_unit(self):
        kb = build_kb(parse_observation({"board": ["F?"], "total_mines": 2}))
        self.assertIn((1,), kb.cnf.clauses)
        self.assertEqual(kb.flag_units, 1)

    def test_clue_uses_only_unknown_neighbours(self):
        obs = parse_observation({"board": ["000", "0?0", "000"]})
        kb = build_kb(obs, use_total_mines=False)
        self.assertEqual(len(kb.clues), 8)       # 8 ô mở có số
        centre = [c for c in kb.clues if (c.r, c.c) == (1, 1)]
        self.assertEqual(centre, [])             # ô giữa chưa mở
        clue = [c for c in kb.clues if (c.r, c.c) == (0, 0)][0]
        self.assertEqual(clue.number, 0)
        self.assertEqual(clue.unknown, [(1, 1)])
        self.assertEqual(clue.k, 0)

    def test_total_mines_constraint_added(self):
        obs = parse_observation({"board": ["????"], "total_mines": 2})
        kb_with = build_kb(obs, use_total_mines=True)
        kb_without = build_kb(obs, use_total_mines=False)
        self.assertGreater(len(kb_with.cnf.clauses), len(kb_without.cnf.clauses))
        self.assertGreater(kb_with.total_clauses, 0)
        self.assertEqual(kb_without.total_clauses, 0)

    def test_impossible_clue_encodes_empty_clause(self):
        kb = build_kb(parse_observation({"board": ["F1", "F?"], "total_mines": 2}))
        self.assertIn((), kb.cnf.clauses)

    def test_encodings_used(self):
        small = build_kb(parse_observation({"board": ["111", "???"]}))
        self.assertEqual(small.cnf.stats["exactlyk_sequential"], 0)
        big = build_kb(parse_observation({"board": ["?" * 12], "total_mines": 4}),
                       use_total_mines=True)
        self.assertGreater(big.cnf.stats["exactlyk_sequential"], 0)
        self.assertGreater(big.aux_vars, 0)

    def test_describe_reports_metadata(self):
        kb = build_kb(parse_observation({"board": ["1?"], "total_mines": 1}))
        meta = kb.describe()
        for key in ("num_vars", "num_clauses", "clues", "use_total_mines"):
            self.assertIn(key, meta)
        self.assertTrue(meta["use_total_mines"])


if __name__ == "__main__":
    unittest.main()
