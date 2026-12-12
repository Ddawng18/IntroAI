# -*- coding: utf-8 -*-
"""Kiểm thử suy diễn an toàn bằng hai lần gọi SAT."""

import os
import json

import pytest

from Source.board import BoardError, parse_board
from Source.entailment import STATUS_SAT, STATUS_UNSAT, solve_board
from Source.knowledge import MINE, SAFE, UNKNOWN_LABEL


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_DIR = os.path.join(ROOT, "tests", "boards")
TRUTH_DIR = os.path.join(BOARD_DIR, "truth")


def test_vi_du_trong_de_bang_mot_hang():
    report = solve_board(parse_board({"board": ["1?"], "total_mines": 1}))
    assert report.status == STATUS_SAT
    assert report.labels == {(0, 1): MINE}
    assert report.verdicts[0].mine_query == "SAT"
    assert report.verdicts[0].safe_query == "UNSAT"


def test_vi_du_trong_de_bang_khong():
    report = solve_board(parse_board({"board": ["0?"]}))
    assert report.labels == {(0, 1): SAFE}


def test_mot_hang_khong_can_tong_min_van_ra_min():
    report = solve_board(parse_board({"board": ["1?"]}))
    assert report.labels.get((0, 1)) == MINE


def test_mau_1_2_1_phai_ghep_hai_con_so():
    report = solve_board(parse_board({"board": ["???", "121"]}))
    assert report.labels == {(0, 0): MINE, (0, 1): SAFE, (0, 2): MINE}
    assert report.count_unknown() == 0


def test_o_chua_ket_luan_duoc_giu_unknown():
    report = solve_board(parse_board({"board": ["???", "1??"]}))
    assert report.status == STATUS_SAT
    assert all(label == UNKNOWN_LABEL for label in report.labels.values())
    assert report.count_unknown() == 5


def test_o_khong_ke_o_da_mo_van_goi_du_hai_truy_van():
    report = solve_board(parse_board({"board": ["1??", "???", "???"]}))
    verdict = report.verdict_of((2, 2))
    assert verdict is not None
    assert verdict.mine_query in ("SAT", "UNSAT")
    assert verdict.safe_query in ("SAT", "UNSAT")
    assert verdict.mine_query == verdict.safe_query == "SAT"
    assert report.sat_calls == 1 + 2 * len(report.verdicts)


def test_bang_mau_thuan_co_bao_unsat():
    report = solve_board(parse_board({"board": ["F1F?", "????", "????", "????"]}))
    assert report.status == STATUS_UNSAT
    assert all(label == UNKNOWN_LABEL for label in report.labels.values())
    assert report.verdicts == []


def test_bang_mau_thuan_tong_min_bao_unsat():
    report = solve_board(parse_board({"board": ["1111", "????"],
                                      "total_mines": 0}))
    assert report.status == STATUS_UNSAT


def test_chi_ket_luan_khi_co_chung_cu():
    report = solve_board(parse_board({"board": ["???", "121"]}))
    for verdict in report.verdicts:
        if verdict.label == MINE:
            assert verdict.safe_query == "UNSAT"
        elif verdict.label == SAFE:
            assert verdict.mine_query == "UNSAT"
        else:
            assert verdict.mine_query == "SAT"
            assert verdict.safe_query == "SAT"


def test_so_lan_goi_sat_bang_hai_lan_moi_o_cong_mot():
    board = parse_board({"board": ["???", "121"]})
    report = solve_board(board)
    queried = sum(1 for v in report.verdicts if v.mine_query != "không gọi")
    assert report.sat_calls == 1 + 2 * queried


def test_bang_sai_cau_truc_nem_loi():
    with pytest.raises(BoardError):
        parse_board({"board": ["1?", "???"]})


def test_moi_ket_luan_khop_vi_tri_min_that():
    for name in sorted(os.listdir(BOARD_DIR)):
        if not name.endswith(".json"):
            continue
        key = os.path.splitext(name)[0]
        truth_path = os.path.join(TRUTH_DIR, key + ".json")
        if not os.path.exists(truth_path):
            continue
        with open(truth_path, "r", encoding="utf-8") as fh:
            truth = {tuple(p) for p in json.load(fh)["mines"]}
        board = parse_board(json.load(open(os.path.join(BOARD_DIR, name),
                                           encoding="utf-8")))
        report = solve_board(board, time_budget_s=20.0)
        for cell, label in report.labels.items():
            if label == MINE:
                assert cell in truth, "%s: ô %s không phải mìn thật" % (key, cell)
            elif label == SAFE:
                assert cell not in truth, "%s: ô %s là mìn thật" % (key, cell)
