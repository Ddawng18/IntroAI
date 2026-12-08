"""Bộ kiểm chứng độc lập cho mô hình mìn và cho nhãn suy diễn.

Bộ kiểm chứng chỉ dùng luật đếm thô của trò chơi, không dùng CNF và không
dùng DPLL, nên nó bắt được lỗi ở khâu mã hoá hoặc ở khâu giải.
"""

from typing import Iterable, List, Set

from .board import Board, Cell, DIGITS, FLAG


def check_mine_layout(board: Board, mines: Iterable[Cell]) -> List[str]:
    """Kiểm tra một cách đặt mìn có tái hiện đúng mọi con số không.

    Trả về danh sách lỗi. Danh sách rỗng nghĩa là cách đặt mìn hợp lệ.
    """
    mine_set: Set[Cell] = set(mines)
    errors: List[str] = []

    for r in range(board.rows):
        for c in range(board.cols):
            ch = board.cells[r][c]
            if ch in DIGITS:
                if (r, c) in mine_set:
                    errors.append("Ô đã mở (%d,%d) lại bị đặt mìn." % (r, c))
                    continue
                expected = int(ch)
                actual = sum(1 for p in board.neighbors(r, c) if p in mine_set)
                if actual != expected:
                    errors.append(
                        "Ô (%d,%d) ghi %d nhưng đếm được %d mìn kề."
                        % (r, c, expected, actual))
            elif ch == FLAG:
                if (r, c) not in mine_set:
                    errors.append("Ô cắm cờ (%d,%d) không có mìn." % (r, c))

    if board.total_mines is not None and len(mine_set) != board.total_mines:
        errors.append("Tổng số mìn là %d, khác với total_mines bằng %d."
                      % (len(mine_set), board.total_mines))

    for p in mine_set:
        r, c = p
        if not (0 <= r < board.rows and 0 <= c < board.cols):
            errors.append("Ô (%d,%d) nằm ngoài bảng." % (r, c))

    return errors

