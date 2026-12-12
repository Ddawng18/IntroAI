# -*- coding: utf-8 -*-
"""Kiểm thử bộ giải DPLL."""

import itertools
import random

import pytest

from Source.dpll import (DPLLSolver, DPLLTimeout, SAT, UNSAT,
                         formula_satisfied)


def brute_force(clauses, nvars):
    for bits in itertools.product([False, True], repeat=nvars):
        model = {i + 1: bits[i] for i in range(nvars)}
        if formula_satisfied(clauses, model):
            return True
    return False


def test_cnf_don_gian_thoa_duoc():
    solver = DPLLSolver([(1, 2), (-1, 2)], 2)
    result = solver.solve()
    assert result.status == SAT
    assert formula_satisfied([(1, 2), (-1, 2)], result.assignment)


def test_cnf_don_gian_vo_nghiem():
    solver = DPLLSolver([(1,), (-1,)], 1)
    assert solver.solve().status == UNSAT


def test_menh_de_rong_la_vo_nghiem():
    solver = DPLLSolver([(1, 2), ()], 2)
    assert solver.solve().status == UNSAT


def test_lan_truyen_don_vi_giai_xong_khong_can_quyet_dinh():
    clauses = [(1,), (-1, 2), (-2, 3)]
    result = DPLLSolver(clauses, 3).solve()
    assert result.status == SAT
    assert result.stats.decisions == 0
    assert result.assignment[1] and result.assignment[2] and result.assignment[3]


def test_literal_thuan_duoc_gan_truoc():
    # Biến 3 chỉ xuất hiện dạng dương nên là literal thuần.
    clauses = [(1, 2), (-1, 2), (3,)]
    result = DPLLSolver(clauses, 3).solve()
    assert result.status == SAT
    assert result.assignment[3] is True


def test_gia_thiet_anh_huong_ket_qua():
    solver = DPLLSolver([(1, 2)], 2)
    assert solver.solve([1]).status == SAT
    assert solver.solve([-1]).status == SAT
    assert solver.solve([-1, -2]).status == UNSAT


def test_gia_thiet_mau_thuan_truc_tiep():
    solver = DPLLSolver([(1, 2)], 2)
    assert solver.solve([1, -1]).status == UNSAT


def test_menh_de_hang_dung_bi_loai_bo():
    solver = DPLLSolver([(1, -1), (2,)], 2)
    assert solver.n_clauses == 1
    assert solver.solve().status == SAT


def test_mo_hinh_luon_thoa_man_cnf_goc():
    clauses = [(1, 2, 3), (-1, -2), (-2, -3), (1, -3)]
    solver = DPLLSolver(clauses, 3)
    result = solver.solve()
    assert result.status == SAT
    assert solver.check_model(result.assignment)


def test_dpll_khop_voi_duyet_het_tren_cnf_ngau_nhien():
    rng = random.Random(2026)
    for _ in range(300):
        nvars = rng.randint(1, 5)
        clauses = []
        for _ in range(rng.randint(1, 10)):
            clause = []
            for _ in range(rng.randint(1, 3)):
                var = rng.randint(1, nvars)
                clause.append(var if rng.random() < 0.5 else -var)
            clauses.append(tuple(clause))
        got = DPLLSolver(clauses, nvars).solve().status == SAT
        assert got == brute_force(clauses, nvars), clauses


def test_vet_chay_co_ghi_lai_buoc():
    solver = DPLLSolver([(1, 2), (-1, 2)], 2)
    result = solver.solve(record_trace=True)
    assert result.trace
    kinds = {event["type"] for event in result.trace}
    assert "unit" in kinds or "branch" in kinds


def test_vuot_ngan_sach_nem_ngoai_le():
    # CNF khó nhỏ nhưng giới hạn một nút thì phải dừng ngay.
    clauses = [(i, i + 1) for i in range(1, 8)]
    solver = DPLLSolver(clauses, 8)
    with pytest.raises(DPLLTimeout):
        solver.solve(max_nodes=0)


def test_so_lan_lan_truyen_duoc_dem():
    result = DPLLSolver([(1,), (-2,)], 2).solve()
    assert result.status == SAT
    assert result.stats.propagations == 2
