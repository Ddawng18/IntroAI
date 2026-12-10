"""Sinh bộ dữ liệu kiểm thử (tests/boards/*.json) một cách tất định.

Cách dùng (chạy từ thư mục gốc dự án):

    python tools/make_boards.py

Script sinh bàn bằng cách: đặt mìn ngẫu nhiên (seed cố định) → chọn ô bắt đầu
an toàn → mở lan theo luật Minesweeper → mở thêm vài ô ở biên (mô phỏng người
chơi đang chơi) → tính con số từ đáp án → ghi JSON kèm ``true_mines`` (khoá mở
rộng chỉ dùng để kiểm chứng, solver không đọc).

Bàn "chắc chắn" và bàn "mâu thuẫn" được đặc tả thủ công để bảo đảm đúng ý đồ
sư phạm.
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Source.console import setup_console                       # noqa: E402

setup_console()                                                # in được tiếng Việt

from Source.baseline import local_rules                        # noqa: E402
from Source.board import parse_observation                     # noqa: E402
from Source.dpll import SolverOptions                          # noqa: E402
from Source.entailment import MINE, SAFE, classify_observation  # noqa: E402

BOARD_DIR = ROOT / "tests" / "boards"
OPTIONS = SolverOptions(max_seconds=10.0)


# ------------------------------------------------------------------ tiện ích
def neighbours(r: int, c: int, rows: int, cols: int):
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                yield nr, nc


def build_board(rows: int, cols: int, mines: set[tuple[int, int]],
                revealed: set[tuple[int, int]],
                flagged=frozenset(),
                total_mines="auto") -> dict:
    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            if (r, c) in flagged:
                row.append("F")
            elif (r, c) in revealed:
                row.append(str(sum(1 for p in neighbours(r, c, rows, cols)
                                   if p in mines)))
            else:
                row.append("?")
        grid.append("".join(row))
    return {
        "board": grid,
        "total_mines": len(mines) if total_mines == "auto" else total_mines,
        "true_mines": sorted([list(p) for p in mines]),
    }


def flood(rows: int, cols: int, mines: set[tuple[int, int]],
          starts) -> set[tuple[int, int]]:
    revealed: set[tuple[int, int]] = set()
    stack = [p for p in starts if p not in mines]
    while stack:
        p = stack.pop()
        if p in revealed or p in mines:
            continue
        revealed.add(p)
        r, c = p
        if sum(1 for q in neighbours(r, c, rows, cols) if q in mines) == 0:
            stack.extend(q for q in neighbours(r, c, rows, cols)
                         if q not in revealed and q not in mines)
    return revealed


def play(rows: int, cols: int, n_mines: int, rng: random.Random,
         reveal_steps: int = 0, flags: int = 0, total_mines="auto") -> dict:
    """Mô phỏng một ván đang chơi: mở đầu an toàn + mở thêm ở biên."""
    all_cells = [(r, c) for r in range(rows) for c in range(cols)]
    start = rng.choice(all_cells)
    forbidden = {start} | set(neighbours(*start, rows, cols))
    pool = [p for p in all_cells if p not in forbidden]
    if n_mines > len(pool):
        pool = [p for p in all_cells if p != start]
    mines = set(rng.sample(pool, n_mines))
    revealed = flood(rows, cols, mines, [start])

    for _ in range(reveal_steps):
        frontier = [p for p in all_cells
                    if p not in mines and p not in revealed
                    and any(q in revealed for q in neighbours(*p, rows, cols))]
        if not frontier:
            break
        revealed |= flood(rows, cols, mines, [rng.choice(frontier)])

    flagged = set(rng.sample(sorted(mines), flags)) if flags else set()
    return build_board(rows, cols, mines, revealed, flagged, total_mines)


def make_certain_board(rows: int, cols: int, n_mines: int,
                       rng: random.Random) -> dict:
    """Mở hết ô an toàn, chỉ để lại các ô mìn → mọi ô đều suy ra được."""
    all_cells = [(r, c) for r in range(rows) for c in range(cols)]
    mines = set(rng.sample(all_cells, n_mines))
    revealed = {p for p in all_cells if p not in mines}
    return build_board(rows, cols, mines, revealed)


def evaluate(board: dict) -> dict:
    obs = parse_observation(board)
    res = classify_observation(obs, OPTIONS, use_total_mines=True,
                               total_budget_s=20.0)
    local = local_rules(obs, use_total_mines=True)
    local_counts = {"SAFE": 0, "MINE": 0, "UNKNOWN": 0}
    for s in local.values():
        local_counts[s] += 1
    res_not = classify_observation(obs, OPTIONS, use_total_mines=False,
                                   total_budget_s=20.0)
    return {
        "status": res.status,
        "unknown": len(obs.unknown_cells()),
        "safe": res.count(SAFE),
        "mine": res.count(MINE),
        "undetermined": len(obs.unknown_cells()) - res.count(SAFE) - res.count(MINE),
        "local": local_counts,
        "safe_noT": res_not.count(SAFE),
        "mine_noT": res_not.count(MINE),
    }


def count_unknown(grid: list[str]) -> int:
    return sum(row.count("?") for row in grid)


def search_board(rows: int, cols: int, n_mines: int, seed: int, accept,
                 tries: int = 300, unknown_range=(8, 42), **kwargs) -> dict:
    """Tìm bàn ngẫu nhiên thoả ``accept`` (lọc rẻ trước, đánh giá sau)."""
    rng = random.Random(seed)
    lo, hi = unknown_range
    for _ in range(tries):
        board = play(rows, cols, n_mines, rng, **kwargs)
        n_unknown = count_unknown(board["board"])
        if not (lo <= n_unknown <= hi):
            continue
        info = evaluate(board)
        if accept(info):
            board["_info"] = info
            return board
    raise RuntimeError(f"Không tìm được bàn {rows}x{cols} thoả điều kiện.")


def main() -> None:
    BOARD_DIR.mkdir(parents=True, exist_ok=True)
    written: list[tuple[str, dict]] = []

    def save(name: str, board: dict, notes: str) -> None:
        info = board.pop("_info", None)
        payload = {"name": name, "notes": notes, "board": board["board"],
                   "total_mines": board["total_mines"],
                   "true_mines": board["true_mines"]}
        if info is None:
            info = evaluate(payload)
        path = BOARD_DIR / f"{name}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
        written.append((name, info))
        print(f"[ok] {name}: unk={info['unknown']:3d} S={info['safe']:2d} "
              f"M={info['mine']:2d} U={info['undetermined']:2d} {info['status']}")

    # ----- b01: bàn chắc chắn — mọi ô chưa mở đều suy ra được (4×4, 3 mìn)
    b = make_certain_board(4, 4, 3, random.Random(11))
    save("b01_4x4_chac_chan", b,
         "Mở hết ô an toàn, chỉ để lại ô mìn: mọi ô chưa mở đều suy ra được.")

    # ----- b02: mẫu 1-2-1 kinh điển — luật cục bộ bế tắc, chỉ tổ hợp giải được
    save("b02_3x2_mau_1_2_1",
         {"board": ["???", "121"], "total_mines": 2,
          "true_mines": [[0, 0], [0, 2]]},
         "Mẫu 1-2-1: luật cục bộ bế tắc, chỉ suy luận tổ hợp (SAT) giải được.")

    # ----- b03/b04: cùng quan sát, khác nhau ở ràng buộc tổng mìn T
    save("b03_4x4_vung_0_khong_T",
         {"board": ["0000", "0000", "00??", "0000"], "total_mines": None,
          "true_mines": []},
         "Vùng 0 bao quanh: hai ô chưa mở chắc chắn an toàn. Không khai báo T.")
    save("b04_4x4_vung_0_co_T_mau_thuan",
         {"board": ["0000", "0000", "00??", "0000"], "total_mines": 1,
          "true_mines": None},
         "Cùng quan sát b03 nhưng khai báo T = 1 → KB mâu thuẫn (UNSAT).")

    # ----- b05: cờ F mâu thuẫn với con số
    save("b05_2x2_co_F_mau_thuan",
         {"board": ["F1", "F?"], "total_mines": 2, "true_mines": None},
         "Ô (0,1) = 1 nhưng có 2 cờ kề → quan sát mâu thuẫn, phải báo UNSAT.")

    # ----- b06: hai con số mâu thuẫn nhau
    save("b06_2x2_so_mau_thuan",
         {"board": ["12", "??"], "total_mines": 1, "true_mines": None},
         "Ô (0,0)=1 và (0,1)=2 cùng nhìn hai ô chưa mở → không thể đồng thời đúng.")

    # ----- b07..b13: bàn ngẫu nhiên 4×4 → 10×10 (mô phỏng ván đang chơi)
    specs = [
        ("b07_4x4_ngau_nhien", 4, 4, 2, 101, dict(reveal_steps=2),
         lambda i: i["unknown"] >= 4),
        ("b08_5x5_ngau_nhien", 5, 5, 4, 202, dict(reveal_steps=3),
         lambda i: i["unknown"] >= 6 and i["undetermined"] >= 1),
        ("b09_6x6_ngau_nhien", 6, 6, 5, 303, dict(reveal_steps=6),
         lambda i: i["unknown"] >= 8 and i["safe"] + i["mine"] >= 1),
        ("b10_7x7_ngau_nhien", 7, 7, 7, 404, dict(reveal_steps=8),
         lambda i: i["unknown"] >= 10 and i["undetermined"] >= 2),
        ("b11_8x8_ngau_nhien", 8, 8, 10, 505, dict(reveal_steps=10),
         lambda i: i["unknown"] >= 12 and i["safe"] + i["mine"] >= 2),
        ("b12_9x9_ngau_nhien", 9, 9, 12, 606, dict(reveal_steps=13),
         lambda i: i["unknown"] >= 14 and i["undetermined"] >= 3),
        ("b13_10x10_ngau_nhien", 10, 10, 15, 707, dict(reveal_steps=16),
         lambda i: i["unknown"] >= 16 and i["safe"] + i["mine"] >= 3),
    ]
    for name, rows, cols, mines, seed, kw, accept in specs:
        board = search_board(rows, cols, mines, seed, accept, **kw)
        save(name, board,
             f"Bàn {rows}×{cols} sinh ngẫu nhiên (seed {seed}), mô phỏng ván đang chơi.")

    # ----- b14: bàn 10×10 có 2 ô 'F' (cờ đã xác thực là mìn)
    board = search_board(10, 10, 18, 808,
                         lambda i: i["unknown"] >= 16 and i["safe"] + i["mine"] >= 4,
                         reveal_steps=18, flags=2, unknown_range=(12, 40))
    save("b14_10x10_co_co_F", board,
         "Bàn 10×10 có 2 ô 'F' (cờ đã xác thực là mìn).")

    # ----- b15: ràng buộc T giúp suy ra thêm nhiều ô
    def better_with_t(i):
        return (i["safe"] + i["mine"]) >= (i["safe_noT"] + i["mine_noT"]) + 2

    board = search_board(9, 9, 12, 909, better_with_t,
                         reveal_steps=12, unknown_range=(12, 32))
    save("b15_9x9_T_giup_suy_luan", board,
         "Bàn 9×9 mà ràng buộc tổng mìn T giúp suy ra thêm ô (so với không có T).")

    # ----- b16: bàn khó, nhiều ô chưa mở (đo hiệu năng / minh hoạ TIMEOUT)
    board = search_board(10, 10, 15, 1010, lambda i: True,
                         reveal_steps=6, unknown_range=(55, 75))
    save("b16_10x10_nhieu_o_chua_mo", board,
         "Bàn 10×10 còn nhiều ô chưa mở: dùng để đo hiệu năng và minh hoạ TIMEOUT.")

    print(f"\nĐã ghi {len(written)} bàn vào {BOARD_DIR}")
    for name, info in written:
        print(f"  {name:34s} unknown={info['unknown']:3d} "
              f"safe={info['safe']:2d} mine={info['mine']:2d} "
              f"unk={info['undetermined']:2d} status={info['status']}")


if __name__ == "__main__":
    main()
