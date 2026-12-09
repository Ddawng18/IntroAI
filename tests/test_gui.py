"""Kiểm thử giao diện: không tự chạy và phát lại được từng bước.

Cả năm bài dùng chung một cửa sổ gốc, vì môi trường chạy kiểm thử có thể không
cho phép mở nhiều cửa sổ Tk liên tiếp trong cùng một tiến trình. Mỗi bài tự nạp
lại bảng ở đầu để không phụ thuộc thứ tự chạy.
"""

import os

import pytest

tk = pytest.importorskip("tkinter")

from Source.gui import MinesweeperApp

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_DIR = os.path.join(ROOT_DIR, "tests", "boards")


@pytest.fixture(scope="module")
def app():
    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("Không có màn hình để mở giao diện.")
    root.withdraw()
    application = MinesweeperApp(root, BOARD_DIR)
    yield application
    root.destroy()


def fresh(app, case_index=0):
    """Nạp lại một bảng để mọi bài bắt đầu từ trạng thái sạch."""
    app.case_box.current(case_index)
    app._load_selected()
    return app


def test_mo_len_chua_suy_dien_gi(app):
    fresh(app)
    assert app.board is not None
    assert app.report is None
    assert app.steps == []
    assert app.step_index == -1
    assert app.status_label.cget("text") == "Chưa chạy"


def test_nut_suy_dien_moi_kich_hoat_bo_giai(app):
    fresh(app)
    assert app.report is None
    app.btn_solve.invoke()
    assert app.report is not None
    assert app.status_label.cget("text").startswith("Kết quả:")
    assert len(app.steps) == len(app.report.labels)


def test_phat_lai_tung_buoc(app):
    index = app.case_keys.index("b04_4x5_chi_sat_suy_ra")
    fresh(app, index)
    app.btn_solve.invoke()
    total = len(app.steps)
    assert total > 0

    app._on_first()
    assert app.step_index == 0
    app._on_next()
    assert app.step_index == 1
    app._on_show_all()
    assert app.step_index == total
    app._on_prev()
    assert app.step_index == total - 1


def test_doi_bang_thi_xoa_ket_qua_cu(app):
    fresh(app)
    app.btn_solve.invoke()
    assert app.steps
    app._load_selected()
    assert app.steps == []
    assert app.step_index == -1

    index = app.case_keys.index("b05_4x4_mau_thuan_co")
    fresh(app, index)
    app.btn_solve.invoke()
    assert app.report.status == "UNSAT"
    assert app.steps == []
    assert app.chip["safe"].cget("text") == "0"
    assert app.chip["mine"].cget("text") == "0"
    assert app.chip["unknown"].cget("text") == "13"


def test_nhan_tren_bang_khop_voi_ket_qua(app):
    index = app.case_keys.index("b02_4x4_chac_chan_T")
    fresh(app, index)
    app.btn_solve.invoke()
    app._on_show_all()
    visible = app._labels_visible()
    for cell, label in app.report.labels.items():
        assert visible.get(cell) == label
