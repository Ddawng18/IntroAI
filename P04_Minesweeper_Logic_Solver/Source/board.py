"""Đọc, kiểm tra và biểu diễn một quan sát bàn Minesweeper.

Định dạng input (JSON) — xem README.md mục "Định dạng input":

    {"board": ["1?"], "total_mines": 1}

Ký tự trong mỗi hàng:
    '?'      ô chưa mở
    '0'..'8' ô đã mở kèm con số (số mìn trong 8 ô kề)
    'F'      ô đã xác thực là mìn (cờ)

Phần mở rộng tuỳ chọn (dùng cho kiểm chứng, solver KHÔNG đọc):
    "name": "...", "true_mines": [[r, c], ...], "notes": "..."
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

UNKNOWN = "?"
FLAG = "F"
NEIGHBOR_OFFSETS = [(-1, -1), (-1, 0), (-1, 1),
                    (0, -1), (0, 1),
                    (1, -1), (1, 0), (1, 1)]


class InvalidInput(ValueError):
    """Input sai định dạng → trạng thái INVALID (không phải UNSAT)."""


@dataclass
class Observation:
    """Trạng thái bàn quan sát được."""

    rows: int
    cols: int
    grid: list[list[str]]
    total_mines: int | None = None
    name: str = "board"
    true_mines: frozenset[tuple[int, int]] | None = None
    notes: str = ""
    warnings: list[str] = field(default_factory=list)

    # ------------------------------------------------------------ truy vấn
    def var(self, r: int, c: int) -> int:
        """Ánh xạ ô (r, c) → biến M_r_c (1-based, hàng trước cột sau)."""
        return r * self.cols + c + 1

    def cell_of(self, var: int) -> tuple[int, int]:
        idx = var - 1
        return divmod(idx, self.cols)

    @property
    def num_cells(self) -> int:
        return self.rows * self.cols

    def neighbors(self, r: int, c: int) -> list[tuple[int, int]]:
        out = []
        for dr, dc in NEIGHBOR_OFFSETS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                out.append((nr, nc))
        return out

    # ------------------------------------------------------------- tập ô
    def opened(self) -> list[tuple[int, int, int]]:
        """Danh sách (r, c, số) của các ô đã mở có số."""
        out = []
        for r in range(self.rows):
            for c in range(self.cols):
                ch = self.grid[r][c]
                if ch not in (UNKNOWN, FLAG):
                    out.append((r, c, int(ch)))
        return out

    def flags(self) -> list[tuple[int, int]]:
        return [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.grid[r][c] == FLAG]

    def unknown_cells(self) -> list[tuple[int, int]]:
        return [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.grid[r][c] == UNKNOWN]

    def all_mines_known(self) -> bool:
        return not self.unknown_cells()

    # ------------------------------------------------------------ trạng thái
    def summary(self) -> dict:
        return {
            "name": self.name,
            "rows": self.rows,
            "cols": self.cols,
            "total_mines": self.total_mines,
            "opened": len(self.opened()),
            "flagged": len(self.flags()),
            "unknown": len(self.unknown_cells()),
            "has_solution_key": self.true_mines is not None,
        }


def parse_observation(data: dict, name: str = "board") -> Observation:
    """Dựng Observation từ dict JSON, kiểm tra mọi ràng buộc định dạng."""
    if not isinstance(data, dict):
        raise InvalidInput("Input phải là một object JSON.")
    if "board" not in data:
        raise InvalidInput("Thiếu trường bắt buộc 'board'.")
    board = data["board"]
    if not isinstance(board, list) or not board:
        raise InvalidInput("'board' phải là danh sách không rỗng các chuỗi hàng.")
    for i, row in enumerate(board):
        if not isinstance(row, str):
            raise InvalidInput(f"Hàng {i} không phải chuỗi.")
        if not row:
            raise InvalidInput(f"Hàng {i} rỗng.")
    cols = len(board[0])
    for i, row in enumerate(board):
        if len(row) != cols:
            raise InvalidInput(
                f"Bàn không chữ nhật: hàng {i} dài {len(row)}, kỳ vọng {cols}.")
    for i, row in enumerate(board):
        for j, ch in enumerate(row):
            if ch not in "?F012345678":
                raise InvalidInput(
                    f"Ký tự không hợp lệ {ch!r} tại ({i},{j}); chỉ nhận ?, F, 0..8.")

    total = data.get("total_mines")
    if total is not None:
        if not isinstance(total, int) or isinstance(total, bool):
            raise InvalidInput("'total_mines' phải là số nguyên (hoặc null).")
        if total < 0:
            raise InvalidInput("'total_mines' không được âm.")
        # Lưu ý: T lớn hơn số ô, hoặc T nhỏ hơn số cờ, KHÔNG phải lỗi định dạng —
        # đó là quan sát tự mâu thuẫn, để KB phát hiện và báo UNSAT (xem soft_check).

    true_mines = data.get("true_mines")
    if true_mines is not None:
        if not isinstance(true_mines, list):
            raise InvalidInput("'true_mines' phải là danh sách [r, c].")
        cleaned = set()
        for item in true_mines:
            if (not isinstance(item, (list, tuple)) or len(item) != 2
                    or not all(isinstance(x, int) for x in item)):
                raise InvalidInput("Phần tử 'true_mines' phải là cặp số nguyên [r, c].")
            r, c = item
            if not (0 <= r < len(board) and 0 <= c < cols):
                raise InvalidInput(f"Ô mìn {item} nằm ngoài bàn.")
            cleaned.add((r, c))
        true_mines = frozenset(cleaned)

    obs = Observation(
        rows=len(board),
        cols=cols,
        grid=[list(row) for row in board],
        total_mines=total,
        name=data.get("name", name),
        true_mines=true_mines,
        notes=data.get("notes", ""),
    )
    obs.warnings = soft_check(obs)
    return obs


def rows_total(board: list[str]) -> int:
    return len(board)


def soft_check(obs: Observation) -> list[str]:
    """Kiểm tra mềm: phát hiện quan sát tự mâu thuẫn (không chặn input).

    Mâu thuẫn ở đây được đẩy vào KB dưới dạng CNF và solver sẽ trả UNSAT —
    đúng yêu cầu "solver phải phát hiện mà không xuất lời giải giả".
    """
    warns = []
    flags = set(obs.flags())
    unknown = set(obs.unknown_cells())
    for r, c, n in obs.opened():
        nb = obs.neighbors(r, c)
        f = sum(1 for p in nb if p in flags)
        u = sum(1 for p in nb if p in unknown)
        if n > f + u:
            warns.append(
                f"Ô ({r},{c}) = {n} nhưng chỉ có {f} cờ + {u} ô chưa mở ở lân cận.")
        if n < f:
            warns.append(f"Ô ({r},{c}) = {n} nhưng đã có {f} cờ ở lân cận.")
    if obs.total_mines is not None:
        remaining = obs.total_mines - len(flags)
        if remaining > len(unknown):
            warns.append(
                f"Tổng mìn {obs.total_mines} trừ {len(flags)} cờ còn {remaining} "
                f"nhưng chỉ có {len(unknown)} ô chưa mở.")
        if remaining < 0:
            warns.append("Số cờ nhiều hơn tổng mìn.")
    return warns


def load_observation(path: str | Path) -> Observation:
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise InvalidInput(f"{path.name}: JSON không hợp lệ ({exc.msg}).") from exc
    return parse_observation(data, name=path.stem)


def solution_consistency(obs: Observation) -> dict:
    """Đối chiếu quan sát với đáp án (nếu có) — dùng cho validator."""
    if obs.true_mines is None:
        return {"available": False}
    issues = []
    for r, c, n in obs.opened():
        actual = sum(1 for p in obs.neighbors(r, c) if p in obs.true_mines)
        if actual != n:
            issues.append(f"Ô ({r},{c}) ghi {n} nhưng đáp án có {actual} mìn kề.")
    for r, c, _ in obs.opened():
        if (r, c) in obs.true_mines:
            issues.append(f"Ô ({r},{c}) đã mở nhưng đáp án nói là mìn.")
    for r, c in obs.flags():
        if (r, c) not in obs.true_mines:
            issues.append(f"Ô ({r},{c}) cắm cờ nhưng đáp án nói không có mìn.")
    if obs.total_mines is not None and len(obs.true_mines) != obs.total_mines:
        issues.append(
            f"total_mines = {obs.total_mines} nhưng đáp án có {len(obs.true_mines)} mìn.")
    return {"available": True, "consistent": not issues, "issues": issues}


def render_board(obs: Observation, marks: dict[tuple[int, int], str] | None = None) -> str:
    """In bàn dạng text; ``marks`` ghi đè ký tự tại các ô (ví dụ S/M/?)."""
    marks = marks or {}
    lines = []
    width = max(2, len(str(obs.cols - 1)))
    header = " " * width + " " + " ".join(f"{c:>{width}}" for c in range(obs.cols))
    lines.append(header)
    for r in range(obs.rows):
        row = [f"{r:>{width}}"]
        for c in range(obs.cols):
            row.append(f"{marks.get((r, c), obs.grid[r][c]):>{width}}")
        lines.append(" ".join(row))
    return "\n".join(lines)
