# -*- coding: utf-8 -*-
"""Mô hình bảng Minesweeper và bộ đọc đầu vào JSON.

Quy ước ký tự trong bảng:
    '?'      ô chưa mở, chưa biết có mìn hay không
    '0'..'8' ô đã mở, con số là số mìn trong tám ô kề
    'F'      ô đã cắm cờ, được xem là mìn đã xác thực

Toạ độ đánh từ 0 theo thứ tự (hàng, cột).
"""

from dataclasses import dataclass
import json
from typing import Dict, List, Optional, Tuple

UNKNOWN = "?"
FLAG = "F"
DIGITS = "012345678"
ALLOWED_CHARS = set(UNKNOWN + FLAG + DIGITS)

MAX_ROWS = 30
MAX_COLS = 30

Cell = Tuple[int, int]


class BoardError(ValueError):
    """Đầu vào sai cấu trúc, không thể dựng bảng."""


@dataclass(frozen=True)
class Board:
    """Bảng Minesweeper bất biến sau khi đã kiểm tra."""

    rows: int
    cols: int
    cells: Tuple[Tuple[str, ...], ...]
    total_mines: Optional[int]

    # ------------------------------------------------------------------
    # Truy vấn ô
    # ------------------------------------------------------------------
    def cell(self, r: int, c: int) -> str:
        return self.cells[r][c]

    def is_unknown(self, r: int, c: int) -> bool:
        return self.cells[r][c] == UNKNOWN

    def is_flag(self, r: int, c: int) -> bool:
        return self.cells[r][c] == FLAG

    def is_opened(self, r: int, c: int) -> bool:
        return self.cells[r][c] in DIGITS

    def clue_value(self, r: int, c: int) -> int:
        ch = self.cells[r][c]
        if ch not in DIGITS:
            raise ValueError("Ô (%d,%d) không phải ô đã mở có số." % (r, c))
        return int(ch)

    def unknown_cells(self) -> List[Cell]:
        return [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.cells[r][c] == UNKNOWN]

    def flagged_cells(self) -> List[Cell]:
        return [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.cells[r][c] == FLAG]

    def opened_cells(self) -> List[Cell]:
        return [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.cells[r][c] in DIGITS]

    def clue_cells(self) -> List[Cell]:
        return self.opened_cells()

    # ------------------------------------------------------------------
    # Hàng xóm
    # ------------------------------------------------------------------
    def neighbors(self, r: int, c: int) -> List[Cell]:
        """Tám ô kề trong biên, gồm cả đường chéo."""
        out = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    out.append((nr, nc))
        return out

    def unknown_neighbors(self, r: int, c: int) -> List[Cell]:
        return [p for p in self.neighbors(r, c) if self.is_unknown(*p)]

    def flag_neighbors(self, r: int, c: int) -> List[Cell]:
        return [p for p in self.neighbors(r, c) if self.is_flag(*p)]

    # ------------------------------------------------------------------
    # Hiển thị
    # ------------------------------------------------------------------
    def to_strings(self) -> List[str]:
        return ["".join(row) for row in self.cells]

    def size(self) -> int:
        return self.rows * self.cols

    def block_reason(self) -> Optional[str]:
        """Lý do bảng mâu thuẫn ngay khi nhìn bằng luật đếm thô, nếu có."""
        for r, c in self.clue_cells():
            k = self.clue_value(r, c)
            f = len(self.flag_neighbors(r, c))
            if f > k:
                return ("Ô (%d,%d) ghi %d nhưng đã có %d cờ kề, nhiều hơn số mìn "
                        "được phép." % (r, c, k, f))
            n = len(self.neighbors(r, c))
            if k > n:
                return ("Ô (%d,%d) ghi %d nhưng chỉ có %d ô kề." % (r, c, k, n))
        if self.total_mines is not None:
            if self.total_mines < len(self.flagged_cells()):
                return ("Tổng mìn bằng %d nhưng đã có %d cờ."
                        % (self.total_mines, len(self.flagged_cells())))
            if self.total_mines > self.size():
                return ("Tổng mìn bằng %d, lớn hơn số ô của bảng là %d."
                        % (self.total_mines, self.size()))
        return None


def parse_board(payload: object) -> Board:
    """Dựng Board từ dữ liệu JSON đã nạp. Ném BoardError nếu sai cấu trúc."""
    if not isinstance(payload, dict):
        raise BoardError("Dữ liệu đầu vào phải là một đối tượng JSON.")
    if "board" not in payload:
        raise BoardError("Thiếu trường 'board'.")

    raw_rows = payload["board"]
    if not isinstance(raw_rows, list) or not raw_rows:
        raise BoardError("Trường 'board' phải là danh sách không rỗng các chuỗi.")
    if len(raw_rows) > MAX_ROWS:
        raise BoardError("Số hàng %d vượt giới hạn %d." % (len(raw_rows), MAX_ROWS))

    width = None
    rows: List[Tuple[str, ...]] = []
    for i, line in enumerate(raw_rows):
        if not isinstance(line, str):
            raise BoardError("Hàng thứ %d không phải chuỗi." % i)
        if not line:
            raise BoardError("Hàng thứ %d rỗng." % i)
        if width is None:
            width = len(line)
        elif len(line) != width:
            raise BoardError("Hàng thứ %d có %d ô, các hàng trước có %d ô."
                             % (i, len(line), width))
        if width > MAX_COLS:
            raise BoardError("Số cột %d vượt giới hạn %d." % (width, MAX_COLS))
        chars = []
        for j, ch in enumerate(line):
            if ch == "f":
                ch = FLAG
            if ch not in ALLOWED_CHARS:
                raise BoardError("Ký tự '%s' tại hàng %d cột %d không hợp lệ. "
                                 "Chỉ nhận ?, F và các chữ số 0-8." % (ch, i, j))
            chars.append(ch)
        rows.append(tuple(chars))

    total = payload.get("total_mines", None)
    if total is not None:
        if isinstance(total, bool) or not isinstance(total, int):
            raise BoardError("Trường 'total_mines' phải là số nguyên.")
        if total < 0:
            raise BoardError("Trường 'total_mines' không được âm.")
        if total > len(rows) * width:
            raise BoardError("Trường 'total_mines' bằng %d, lớn hơn số ô %d."
                             % (total, len(rows) * width))

    return Board(rows=len(rows), cols=width, cells=tuple(rows), total_mines=total)


def load_board_json(path: str) -> Board:
    """Đọc tệp JSON và dựng Board."""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            payload = json.load(fh)
    except json.JSONDecodeError as exc:
        raise BoardError("Tệp %s không phải JSON hợp lệ: %s" % (path, exc))
    return parse_board(payload)


def render_labels(board: Board, labels: Dict[Cell, str]) -> List[str]:
    """Chuỗi hiển thị bảng kèm nhãn suy diễn: S là an toàn, M là mìn, . là chưa biết."""
    mark = {"SAFE": "S", "MINE": "M", "UNKNOWN": "."}
    out = []
    for r in range(board.rows):
        line = []
        for c in range(board.cols):
            ch = board.cells[r][c]
            if ch == UNKNOWN:
                line.append(mark.get(labels.get((r, c), "UNKNOWN"), "."))
            elif ch == FLAG:
                line.append("F")
            else:
                line.append(ch)
        out.append("".join(line))
    return out
