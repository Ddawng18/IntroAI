"""Unit and truth-table equivalence tests for CNF encodings and Knowledge Base."""

from __future__ import annotations

import itertools
import unittest

from Source.cnf import (
    Clause,
    VariableManager,
    encode_exactly_k_sequential,
    encode_exactly_k_subset,
)
from Source.kb import build_kb
from Source.models import parse_board_dict


def _eval_cnf(clauses: list[Clause], assignment: dict[int, bool]) -> bool:
    for clause in clauses:
        if not clause:
            return False
        if not any((assignment[abs(lit)] if lit > 0 else not assignment[abs(lit)]) for lit in clause):
            return False
    return True


def _is_satisfiable_with_prefix(
    clauses: list[Clause],
    fixed: dict[int, bool],
    aux_vars: list[int],
) -> bool:
    """Check if there exists an assignment to aux_vars satisfying clauses given fixed primary vars."""
    # Simple unit-propagation + backtracking helper purely for small test verification
    def solve(remaining_clauses: list[Clause], env: dict[int, bool]) -> bool:
        while True:
            unit_lit: int | None = None
            simplified: list[Clause] = []
            for cl in remaining_clauses:
                sat = False
                new_cl: list[int] = []
                for lit in cl:
                    v = abs(lit)
                    if v in env:
                        if (lit > 0 and env[v]) or (lit < 0 and not env[v]):
                            sat = True
                            break
                    else:
                        new_cl.append(lit)
                if sat:
                    continue
                if not new_cl:
                    return False
                if len(new_cl) == 1:
                    unit_lit = new_cl[0]
                simplified.append(tuple(new_cl))

            if not simplified:
                return True
            if unit_lit is not None:
                env = dict(env)
                env[abs(unit_lit)] = unit_lit > 0
                remaining_clauses = simplified
                continue

            # Branch on first unassigned aux var
            next_var = next((v for v in aux_vars if v not in env), None)
            if next_var is None:
                return False
            for val in (True, False):
                next_env = dict(env)
                next_env[next_var] = val
                if solve(simplified, next_env):
                    return True
            return False

    return solve(clauses, dict(fixed))


class TestCNFEncoding(unittest.TestCase):
    def test_exactly_1_of_3_worked_example(self) -> None:
        vm = VariableManager()
        x1 = vm.get_or_create("M_0_0")
        x2 = vm.get_or_create("M_0_1")
        x3 = vm.get_or_create("M_0_2")
        clauses = encode_exactly_k_subset([x1, x2, x3], 1)

        expected = {
            (x1, x2, x3),
            (-x1, -x2),
            (-x1, -x3),
            (-x2, -x3),
        }
        self.assertEqual(set(clauses), expected)
        self.assertEqual(len(clauses), 4)

    def test_subset_encoding_truth_table_equivalence(self) -> None:
        for n in range(0, 8):
            vars_list = list(range(1, n + 1))
            for k in range(-1, n + 2):
                clauses = encode_exactly_k_subset(vars_list, k)
                for bits in itertools.product([False, True], repeat=n):
                    assignment = {v: b for v, b in zip(vars_list, bits)}
                    expected = sum(bits) == k
                    actual = _eval_cnf(clauses, assignment)
                    self.assertEqual(
                        actual,
                        expected,
                        f"Subset mismatch for n={n}, k={k}, bits={bits}",
                    )

    def test_sequential_counter_equivalence(self) -> None:
        for n in range(0, 7):
            for k in range(-1, n + 2):
                vm = VariableManager()
                vars_list = [vm.get_or_create(f"x{i}", primary=True) for i in range(1, n + 1)]
                clauses = encode_exactly_k_sequential(vars_list, k, vm, tag=f"t{n}_{k}")
                aux_vars = [vid for vid in range(1, vm.num_variables + 1) if not vm.is_primary(vid)]

                for bits in itertools.product([False, True], repeat=n):
                    fixed = {v: b for v, b in zip(vars_list, bits)}
                    expected = sum(bits) == k
                    actual = _is_satisfiable_with_prefix(clauses, fixed, aux_vars)
                    self.assertEqual(
                        actual,
                        expected,
                        f"Sequential counter mismatch for n={n}, k={k}, bits={bits}",
                    )


class TestKnowledgeBase(unittest.TestCase):
    def test_sample_mine_and_safe(self) -> None:
        b_mine = parse_board_dict({"board": ["1?"], "total_mines": 1})
        kb_mine = build_kb(b_mine)
        self.assertFalse(kb_mine.has_direct_contradiction)
        self.assertIn((kb_mine.vm.cell_var(0, 1),), kb_mine.clauses)
        self.assertIn((-kb_mine.vm.cell_var(0, 0),), kb_mine.clauses)

        b_safe = parse_board_dict({"board": ["0?"]})
        kb_safe = build_kb(b_safe)
        self.assertFalse(kb_safe.has_direct_contradiction)
        self.assertIn((-kb_safe.vm.cell_var(0, 1),), kb_safe.clauses)

    def test_direct_contradictions(self) -> None:
        # Corner cell has only 3 neighbors, clue 4 is impossible
        b1 = parse_board_dict({"board": ["4?", "??"]})
        kb1 = build_kb(b1)
        self.assertTrue(kb1.has_direct_contradiction)
        self.assertIn((), kb1.clauses)

        # total_mines smaller than already flagged cells
        b2 = parse_board_dict({"board": ["FF", "??"], "total_mines": 1})
        kb2 = build_kb(b2)
        self.assertTrue(kb2.has_direct_contradiction)
        self.assertIn((), kb2.clauses)

    def test_isolated_unknowns_when_total_mines_unknown(self) -> None:
        board = parse_board_dict({"board": ["0??", "???", "???"]})
        kb = build_kb(board)
        self.assertEqual(kb.total_mines_encoding, "none")
        # Cell (2, 2) is not adjacent to (0, 0)
        self.assertIn((2, 2), kb.isolated_unknowns)
        self.assertNotIn((0, 1), kb.isolated_unknowns)

    def test_large_board_total_mines_uses_sequential_counter(self) -> None:
        # 10x10 board with 1 opened '0' and 99 unknown cells, total_mines=15
        rows = ["0" + "?" * 9] + ["?" * 10 for _ in range(9)]
        board = parse_board_dict({"board": rows, "total_mines": 15})
        kb = build_kb(board)
        self.assertFalse(kb.has_direct_contradiction)
        self.assertEqual(kb.total_mines_encoding, "sequential_counter")
        # Compact O(n*k) clause count (should be well under 30,000, not combinatorial)
        self.assertLess(kb.num_clauses, 30000)


if __name__ == "__main__":
    unittest.main()
