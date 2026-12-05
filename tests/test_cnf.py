"""Kiểm thử lớp CNF và hai bộ mã hoá ràng buộc đếm."""

import itertools

import pytest

from Source.cnf import (CNF, at_most_k_sequential, exactly_k_sequential,
                        exactly_k_subsets, subset_encoding_size)
from Source.dpll import DPLLSolver, SAT, formula_satisfied


def test_them_menh_de_gop_literal_trung():
    cnf = CNF()
    v1 = cnf.new_var("a")
    cnf.add_clause([v1, v1, -v1 + 0])
    assert cnf.n_clauses() == 0
    assert cnf.tautologies_skipped == 1


def test_menh_de_hang_dung_bi_bo():
    cnf = CNF()
    a = cnf.new_var("a")
    assert cnf.add_clause([a, -a]) is False
    assert cnf.n_clauses() == 0


def test_menh_de_rong_duoc_giu():
    cnf = CNF()
    cnf.add_contradiction()
    assert cnf.n_clauses() == 1
    assert cnf.has_empty_clause()


def test_dem_menh_de_exactlyk_bang_liet_ke():
    assert subset_encoding_size(3, 1) == 4
    assert subset_encoding_size(8, 4) == 56 + 56
    assert subset_encoding_size(5, 0) == 5
    assert subset_encoding_size(5, 5) == 5
    assert subset_encoding_size(5, 6) == -1


def test_exactlyk_ba_bien_mot_min_ra_bon_menh_de():
    cnf = CNF()
    a, b, c = [cnf.new_var(n) for n in ("a", "b", "c")]
    added = exactly_k_subsets(cnf, [a, b, c], 1)
    assert added == 4
    texts = sorted(cnf.clause_text(clause) for clause in cnf.clauses)
    assert texts == sorted(["(a ∨ b ∨ c)", "(¬a ∨ ¬b)", "(¬a ∨ ¬c)",
                            "(¬b ∨ ¬c)"])


def test_exactlyk_voi_k_ngoai_mien_la_mau_thuan():
    cnf = CNF()
    a = cnf.new_var("a")
    exactly_k_subsets(cnf, [a], 2)
    assert cnf.has_empty_clause()


def _check_encoding_equivalence(n):
    variables = [i + 1 for i in range(n)]
    for k in range(-1, n + 2):
        expected = [sum(bits) == k for bits in
                    itertools.product([False, True], repeat=n)]
        for builder in (exactly_k_subsets, exactly_k_sequential):
            cnf = CNF()
            cnf.nvars = n
            builder(cnf, variables, k)
            solver = DPLLSolver(cnf.solve_clauses(), cnf.nvars)
            for bits, want in zip(itertools.product([False, True], repeat=n),
                                  expected):
                assumptions = [(i + 1) if bits[i] else -(i + 1)
                               for i in range(n)]
                got = solver.solve(assumptions).status == SAT
                assert got == want, (builder.__name__, n, k, bits)


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5])
def test_hai_bo_ma_hoa_tuong_duong_tung_dong(n):
    """Với mọi phép gán, hai bộ mã hoá phải cho cùng kết quả thoả được."""
    _check_encoding_equivalence(n)
    if n == 5:
        _check_encoding_equivalence(6)


def test_so_menh_de_bo_dem_tuan_tu_dung_cong_thuc():
    for n, k in ((5, 1), (5, 2), (6, 3), (8, 4)):
        cnf = CNF()
        cnf.nvars = n
        added = at_most_k_sequential(cnf, list(range(1, n + 1)), k)
        assert added == 2 * n * k + n - 3 * k - 1
        aux = cnf.nvars - n
        assert aux == (n - 1) * k


def test_bo_dem_tuan_tu_khong_them_gi_khi_k_lon_hon_n():
    cnf = CNF()
    cnf.nvars = 3
    assert at_most_k_sequential(cnf, [1, 2, 3], 3) == 0
    assert cnf.n_clauses() == 0


def test_bo_dem_tuan_tu_k_bang_khong_ra_menh_de_don_vi():
    cnf = CNF()
    cnf.nvars = 3
    added = at_most_k_sequential(cnf, [1, 2, 3], 0)
    assert added == 3
    assert all(len(c) == 1 for c in cnf.clauses)


def test_menh_de_kiem_chung_dung_tren_cnf_goc():
    cnf = DPLLSolver([(1, 2), (-1, 2)], 2)
    result = cnf.solve()
    assert result.status == SAT
    assert formula_satisfied([(1, 2), (-1, 2)], result.assignment)
