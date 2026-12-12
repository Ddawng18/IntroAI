# -*- coding: utf-8 -*-
"""Kiểm thử hai baseline: luật cục bộ và backtracking đầy đủ."""

import os
import json

from Source.baseline import enumerate_models, local_rule_labels
from Source.board import parse_board
from Source.entailment import STATUS_SAT, STATUS_UNSAT, solve_board
from Source.knowledge import MINE, SAFE, UNKNOWN_LABEL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_DIR = os.path.join(ROOT, "tests", "boards")


def test_luat_cuc_bo_ra_min_khi_chi_con_mot_o():
    board = parse_board({"board": ["1?"]})
    labels, contradiction = local_rule_labels(board)
    assert not contradiction
    assert labels[(0, 1)] == MINE


def test_luat_cuc_bo_ra_an_toan_khi_can_khong_min():
    board = parse_board({"board": ["0?"]})
    labels, _ = local_rule_labels(board)
    assert labels[(0, 1)] == SAFE


def test_luat_cuc_bo_khong_ghep_duoc_mau_1_2_1():
    board = parse_board({"board": ["???", "121"]})
    labels, contradiction = local_rule_labels(board)
    assert not contradiction
    assert all(label == UNKNOWN_LABEL for label in labels.values())


def test_luat_cuc_bo_phat_hien_mau_thuan():
    board = parse_board({"board": ["F1F?", "????", "????", "????"]})
    _, contradiction = local_rule_labels(board)
    assert contradiction


def test_luat_cuc_bo_dung_tong_min_khi_duoc_bat():
    board = parse_board({"board": ["1111", "????"], "total_mines": 0})
    labels, contradiction = local_rule_labels(board, use_total=True)
    assert contradiction


def test_luat_cuc_bo_khong_bao_min_tren_kb_vo_nghiem():
    # Clue 1 đòi mìn, nhưng T=0 cấm mọi mìn: toàn bộ KB vô nghiệm.
    # Luật cục bộ không được báo MINE trên đầu vào UNSAT.
    board = parse_board({"board": ["1?"], "total_mines": 0})
    labels, contradiction = local_rule_labels(board)
    assert contradiction
    assert labels[(0, 1)] == UNKNOWN_LABEL


def test_duyet_du_tim_ra_mot_mo_hinh():
    board = parse_board({"board": ["???", "121"]})
    result = enumerate_models(board)
    assert result.status == STATUS_SAT
    assert result.model_count == 1


def test_duyet_du_bao_vo_nghiem():
    board = parse_board({"board": ["F1F?", "????", "????", "????"]})
    result = enumerate_models(board)
    assert result.status == STATUS_UNSAT
    assert result.model_count == 0


def test_duyet_du_va_dpll_dong_y_tren_bang_nho():
    for name in sorted(os.listdir(BOARD_DIR)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(BOARD_DIR, name), "r", encoding="utf-8") as fh:
            payload = json.load(fh)
        board = parse_board(payload)
        if len(board.unknown_cells()) > 12:
            continue
        report = solve_board(board, time_budget_s=20.0)
        enum = enumerate_models(board)
        if enum.status not in (STATUS_SAT, STATUS_UNSAT):
            continue
        assert report.status == enum.status, name
        if enum.status == STATUS_UNSAT:
            continue
        for cell in board.unknown_cells():
            assert report.labels.get(cell, UNKNOWN_LABEL) == enum.labels.get(
                cell, UNKNOWN_LABEL), (name, cell)


def test_duyet_du_ton_trong_gioi_han_mo_hinh():
    board = parse_board({"board": ["?????", "?????", "?????"]})
    result = enumerate_models(board, max_models=5)
    assert result.status in ("TOO_MANY_MODELS", "SAT")
