# -*- coding: utf-8 -*-
"""Sinh bộ bảng kiểm thử từ ván chơi mô phỏng.

Mỗi bảng được sinh từ một cách đặt mìn có thật, sau đó mô phỏng việc mở ô
giống một người chơi: mở từ một ô trống, lan ra các ô kề, rồi mở thêm một
phần biên. Nhờ vậy bảng luôn nhất quán và ta biết chắc vị trí mìn thật.

Mỗi bảng còn kèm một tệp truth/ ghi vị trí mìn thật. Bộ giải không đọc tệp
này, chỉ bộ kiểm chứng dùng để xác nhận mọi kết luận MINE và SAFE.

Chạy:
    python tools/make_boards.py
"""

import json
import os
import time
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Source.baseline import local_rule_labels
from Source.board import FLAG, UNKNOWN, parse_board
from Source.entailment import solve_board

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_DIR = os.path.join(ROOT, "tests", "boards")
TRUTH_DIR = os.path.join(BOARD_DIR, "truth")


def neighbors(rows, cols, r, c):
    out = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                out.append((nr, nc))
    return out


def count_mines(mines, rows, cols, r, c):
    return sum(1 for p in neighbors(rows, cols, r, c) if p in mines)


def simulate(rows, cols, mine_count, seed, reveal_fraction, flag_count):
    """Trả về (các hàng ký tự, danh sách ô mìn) của một ván chơi."""
    rng = random.Random(seed)
    cells = [(r, c) for r in range(rows) for c in range(cols)]
    start = (0, 0)
    safe_start = set(neighbors(rows, cols, 0, 0)) | {start}
    free = [p for p in cells if p not in safe_start]
    if mine_count > len(free):
        return None
    mines = set(rng.sample(free, mine_count))

    opened = set()

    def flood(start_cell):
        stack = [start_cell]
        while stack:
            p = stack.pop()
            if p in opened or p in mines:
                continue
            opened.add(p)
            r, c = p
            if count_mines(mines, rows, cols, r, c) == 0:
                for q in neighbors(rows, cols, r, c):
                    if q not in opened and q not in mines:
                        stack.append(q)

    flood(start)

    for _ in range(6):
        frontier = [p for p in cells
                    if p not in opened and p not in mines
                    and any(q in opened for q in neighbors(rows, cols, *p))]
        if not frontier:
            break
        take = max(1, int(round(len(frontier) * reveal_fraction)))
        take = min(take, len(frontier))
        for p in rng.sample(frontier, take):
            flood(p)

    flagged = set()
    if flag_count > 0:
        near = [p for p in mines
                if any(q in opened for q in neighbors(rows, cols, *p))]
        rng.shuffle(near)
        flagged = set(near[:flag_count])

    rows_out = []
    for r in range(rows):
        line = []
        for c in range(cols):
            p = (r, c)
            if p in flagged:
                line.append(FLAG)
            elif p in opened:
                line.append(str(count_mines(mines, rows, cols, r, c)))
            else:
                line.append(UNKNOWN)
        rows_out.append("".join(line))
    return rows_out, sorted(mines)


def build_board(rows_out, total):
    payload = {"board": rows_out}
    if total is not None:
        payload["total_mines"] = total
    return parse_board(payload)


def score(want, board, report, local_safe, local_mine):
    """Điểm phù hợp của một bảng với yêu cầu của mục đích sinh."""
    sat_gain = report.count_safe() + report.count_mine()
    local_gain = local_safe + local_mine
    if want == "certain":
        if report.status != "SAT" or report.count_unknown() != 0:
            return -1
        if len(board.unknown_cells()) < 3:
            return -1
        if sat_gain < 3:
            return -1
        bonus = 20 if (report.count_safe() > 0 and report.count_mine() > 0) else 0
        return 100 + bonus + sat_gain
    if want == "unknown":
        if report.status != "SAT":
            return -1
        if report.count_unknown() < 2:
            return -1
        if sat_gain < 1:
            return -1
        return report.count_unknown() * 10 + sat_gain
    if want == "gap":
        if report.status != "SAT":
            return -1
        if sat_gain < 3:
            return -1
        gap = sat_gain - local_gain
        if gap < 2:
            return -1
        return gap * 100 + sat_gain
    # any: ưu tiên bảng có lượng ô chưa biết vừa phải và suy ra được nhiều
    if report.status != "SAT" or sat_gain < 3:
        return -1
    unknown = report.count_unknown()
    if not (6 <= unknown <= 30):
        return -1
    return sat_gain * 3 + min(unknown, 20) + 10


SPECS = [
    # name, rows, cols, mines, reveal, flags, total_mode, want
    ("b01_4x4_chac_chan", 4, 4, 3, 0.5, 0, "absent", "certain"),
    ("b02_4x4_chac_chan_T", 4, 4, 4, 0.45, 0, "auto", "certain"),
    ("b03_4x5_con_o_chua_biet", 4, 5, 5, 0.35, 1, "absent", "unknown"),
    ("b04_4x5_chi_sat_suy_ra", 4, 5, 4, 0.3, 0, "absent", "gap"),
    ("b07_5x5_ngau_nhien", 5, 5, 6, 0.45, 0, "absent", "any"),
    ("b08_5x5_ngau_nhien_T", 5, 5, 7, 0.4, 1, "auto", "any"),
    ("b09_6x6_ngau_nhien", 6, 6, 9, 0.4, 0, "absent", "any"),
    ("b10_6x6_ngau_nhien_T", 6, 6, 10, 0.35, 2, "auto", "any"),
    ("b11_7x7_ngau_nhien", 7, 7, 11, 0.4, 0, "absent", "any"),
    ("b12_7x7_ngau_nhien_T", 7, 7, 12, 0.35, 1, "auto", "any"),
    ("b13_8x8_ngau_nhien", 8, 8, 14, 0.35, 0, "absent", "any"),
    ("b14_8x8_ngau_nhien_T", 8, 8, 14, 0.5, 2, "auto", "any"),
    ("b15_9x9_ngau_nhien", 9, 9, 17, 0.4, 0, "absent", "any"),
    ("b16_10x10_ngau_nhien", 10, 10, 20, 0.35, 0, "absent", "any"),
]

HANDMADE = [
    ("b05_4x4_mau_thuan_co", ["F1F?", "????", "????", "????"], None,
     "Cờ mâu thuẫn: ô (0,1) ghi 1 nhưng có hai cờ kề."),
    ("b06_4x4_mau_thuan_T", ["1111", "????", "????", "????"], 0,
     "Tổng mìn bằng 0 nhưng các con số đòi có mìn."),
]


def write_case(name, board, truth, seed, note):
    payload = {"name": name, "note": note, "board": board.to_strings()}
    if board.total_mines is not None:
        payload["total_mines"] = board.total_mines
    path = os.path.join(BOARD_DIR, name + ".json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    truth_path = os.path.join(TRUTH_DIR, name + ".json")
    if truth is None:
        if os.path.exists(truth_path):
            os.remove(truth_path)
        return
    with open(truth_path, "w", encoding="utf-8") as fh:
        json.dump({"mines": [list(p) for p in truth], "seed": seed,
                   "note": "Vị trí mìn thật, chỉ bộ kiểm chứng dùng."},
                  fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def main():
    os.makedirs(BOARD_DIR, exist_ok=True)
    os.makedirs(TRUTH_DIR, exist_ok=True)
    summary = []

    for name, rows_out, total, note in HANDMADE:
        board = build_board(rows_out, total)
        report = solve_board(board)
        write_case(name, board, None, 0, note)
        summary.append((name, board, report, None))

    for spec in SPECS:
        name, rows, cols, mines, reveal, flags, total_mode, want = spec
        best = None
        started = time.perf_counter()
        for seed in range(1, 151):
            if time.perf_counter() - started > 60.0:
                break
            result = simulate(rows, cols, mines, seed, reveal, flags)
            if result is None:
                continue
            rows_out, mine_cells = result
            truth = [tuple(p) for p in mine_cells]
            total = len(truth) if total_mode == "auto" else None
            board = build_board(rows_out, total)
            report = solve_board(board, time_budget_s=2)
            if report.status != "SAT" or report.time_s > 1.2:
                continue
            if len(board.unknown_cells()) > 34:
                continue
            local_labels, local_contra = local_rule_labels(board)
            if local_contra:
                continue
            local_safe = sum(1 for v in local_labels.values() if v == "SAFE")
            local_mine = sum(1 for v in local_labels.values() if v == "MINE")
            s = score(want, board, report, local_safe, local_mine)
            if s < 0:
                continue
            if best is None or s > best[0]:
                best = (s, seed, board, report, truth)
            if s >= 200 and want == "gap":
                break
            if s >= 140 and want == "certain":
                break
            if s >= 55 and want == "any":
                break
        if best is None:
            print("KHÔNG TÌM ĐƯỢC", name)
            continue
        s, seed, board, report, truth = best
        note = ("Bảng %dx%d, %d mìn, sinh từ ván chơi với seed %d."
                % (rows, cols, mines, seed))
        write_case(name, board, truth, seed, note)
        summary.append((name, board, report, truth))

    print("%-28s %4s %5s %4s %7s %8s %6s %5s %6s" %
          ("bảng", "ô", "chưa", "cờ", "mệnh đề", "trạng thái", "SAFE", "MINE", "chưa rõ"))
    for name, board, report, truth in summary:
        print("%-28s %4d %5d %4d %7d %8s %6d %5d %6d" %
              (name, board.size(), len(board.unknown_cells()),
               len(board.flagged_cells()), report.n_clauses, report.status,
               report.count_safe(), report.count_mine(), report.count_unknown()))


if __name__ == "__main__":
    main()
