# -*- coding: utf-8 -*-
"""Kiểm thử tích hợp: bộ bảng, chạy hàng loạt và ghi kết quả."""

import json
import os

from Source.board import parse_board
from Source.entailment import (STATUS_INVALID, STATUS_SAT, STATUS_TIMEOUT,
                               STATUS_UNSAT)
from Source.runner import load_cases, run_all, run_case, totals, write_outputs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_DIR = os.path.join(ROOT, "tests", "boards")

ALLOWED = {STATUS_SAT, STATUS_UNSAT, STATUS_TIMEOUT, STATUS_INVALID}


def test_bo_test_du_so_luong_va_kich_thuoc():
    cases = load_cases(BOARD_DIR)
    assert len(cases) >= 12
    for case in cases:
        with open(case["path"], "r", encoding="utf-8") as fh:
            board = parse_board(json.load(fh))
        assert 4 <= board.rows <= 10
        assert 4 <= board.cols <= 10


def test_bo_test_co_du_cac_loai_tinh_huong():
    cases = load_cases(BOARD_DIR)
    results = [run_case(case, time_budget_s=20.0) for case in cases]
    statuses = {r["status"] for r in results}
    assert STATUS_UNSAT in statuses
    assert STATUS_SAT in statuses
    assert STATUS_TIMEOUT not in statuses

    with_total = [r for r in results if r.get("total_mines") is not None]
    without_total = [r for r in results if r.get("total_mines") is None]
    assert len(with_total) >= 3
    assert len(without_total) >= 3

    certain = [r for r in results if r["status"] == STATUS_SAT
               and r["unknown"] == 0]
    unknown = [r for r in results if r["status"] == STATUS_SAT
               and r["unknown"] > 0]
    assert certain
    assert unknown


def test_moi_ket_luan_min_khop_vi_tri_min_that():
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    for result in results:
        assert result["truth_sound"], (result["case"], result["truth_problems"])


def test_vi_tri_min_that_tu_no_thoa_man_luat_choi():
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    for result in results:
        if result["truth_valid"] is None:
            continue
        assert result["truth_valid"], (result["case"], result["truth_errors"])


def test_dpll_khop_bo_duyet_du_tren_bang_nho():
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    checked = 0
    for result in results:
        if result.get("enum_agree") is None:
            continue
        checked += 1
        assert result["enum_agree"], (result["case"], result["enum_problems"])
    assert checked >= 6


def test_so_do_bat_buoc_deu_co_va_khong_am():
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    for result in results:
        assert result["status"] in ALLOWED
        assert result["n_clauses"] >= 0
        if result["status"] == STATUS_SAT:
            assert result["sat_calls"] >= 1
        else:
            assert result["sat_calls"] >= 0
        assert result["propagations"] >= 0
        assert result["decisions"] >= 0
        assert result["time_s"] >= 0.0
        assert result["peak_ram_mb"] > 0.0
        assert result["n_clauses"] == (result["clauses_from_clues"]
                                       + result["clauses_from_units"]
                                       + result["clauses_from_total"])


def test_ghi_ket_qua_ra_thu_muc_tam(tmp_path):
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    written = write_outputs(results, str(tmp_path))
    for path in written.values():
        assert os.path.exists(path)
        assert os.path.getsize(path) > 0


def test_tong_hop_khop_voi_tung_dong():
    results = run_all(BOARD_DIR, time_budget_s=20.0)
    total = totals(results)
    assert total["cases"] == len(results)
    assert total["safe"] == sum(r["safe"] for r in results)
    assert total["mine"] == sum(r["mine"] for r in results)


def test_bang_qua_lon_van_chay_duoc():
    cases = load_cases(BOARD_DIR)
    biggest = max(cases, key=lambda c: os.path.getsize(c["path"]))
    result = run_case(biggest, time_budget_s=20.0)
    assert result["status"] in ALLOWED
