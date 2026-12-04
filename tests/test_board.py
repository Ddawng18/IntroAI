"""Kiểm thử bộ đọc bảng và các truy vấn hình học."""

import pytest

from Source.board import BoardError, parse_board, render_labels


def test_doc_bang_don_gian():
    board = parse_board({"board": ["1?"], "total_mines": 1})
    assert board.rows == 1
    assert board.cols == 2
    assert board.total_mines == 1
    assert board.cell(0, 1) == "?"
    assert board.is_unknown(0, 1)
    assert board.is_opened(0, 0)
    assert board.clue_value(0, 0) == 1


def test_chu_thuong_f_duoc_chuan_hoa():
    board = parse_board({"board": ["f?"]})
    assert board.cell(0, 0) == "F"
    assert board.is_flag(0, 0)


def test_thieu_truong_board():
    with pytest.raises(BoardError):
        parse_board({"total_mines": 1})


def test_board_khong_phai_danh_sach():
    with pytest.raises(BoardError):
        parse_board({"board": "1?"})


def test_board_rong():
    with pytest.raises(BoardError):
        parse_board({"board": []})


def test_hang_khong_deu():
    with pytest.raises(BoardError):
        parse_board({"board": ["1?", "???"]})


def test_ky_tu_khong_hop_le():
    with pytest.raises(BoardError):
        parse_board({"board": ["1x"]})


def test_so_qua_lon_trong_o():
    with pytest.raises(BoardError):
        parse_board({"board": ["9?"]})
    with pytest.raises(BoardError):
        parse_board({"board": ["?" * 31]})
    with pytest.raises(BoardError):
        parse_board({"board": ["?"] * 31})


def test_total_mines_sai_kieu():
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "total_mines": "1"})
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "total_mines": True})
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "name": 123})
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "note": 123})


def test_total_mines_am():
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "total_mines": -1})


def test_total_mines_lon_hon_so_o():
    with pytest.raises(BoardError):
        parse_board({"board": ["1?"], "total_mines": 3})


def test_hang_xom_bon_goc_co_ba_o():
    board = parse_board({"board": ["???", "???", "???"]})
    assert len(board.neighbors(0, 0)) == 3
    assert len(board.neighbors(0, 1)) == 5
    assert len(board.neighbors(1, 1)) == 8


def test_hang_xom_khong_ra_ngoai_bien():
    board = parse_board({"board": ["??", "??"]})
    for cell in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for nr, nc in board.neighbors(*cell):
            assert 0 <= nr < 2 and 0 <= nc < 2


def test_unknown_va_flag_dem_dung():
    board = parse_board({"board": ["1F?", "2??"]})
    assert board.unknown_cells() == [(0, 2), (1, 1), (1, 2)]
    assert board.flagged_cells() == [(0, 1)]
    assert board.opened_cells() == [(0, 0), (1, 0)]


def test_block_reason_phat_hien_co_nhieu_hon_so():
    board = parse_board({"board": ["F1F?", "????"]})
    reason = board.block_reason()
    assert reason is not None
    assert "1" in reason


def test_block_reason_bang_sach_hop_le():
    board = parse_board({"board": ["1?", "??"]})
    assert board.block_reason() is None


def test_render_labels_giu_nguyen_o_da_mo():
    board = parse_board({"board": ["1?", "??"]})
    lines = render_labels(board, {(0, 1): "SAFE", (1, 0): "MINE",
                                  (1, 1): "UNKNOWN"})
    assert lines == ["1S", "M."]
