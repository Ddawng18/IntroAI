# -*- coding: utf-8 -*-
"""Giao diện dòng lệnh cho đồ án.

Các lệnh:
    solve     giải một bảng và in kết luận kèm chứng cứ
    run       chạy toàn bộ bộ test, ghi outputs/
    compare   so sánh DPLL với luật cục bộ và duyệt đủ
    trace     in vết chạy DPLL cho một truy vấn
    demo      chạy ba bảng tăng dần độ khó
    selftest  kiểm tra nhanh các ví dụ trong đề
    gui       mở giao diện Minesweeper
"""

import argparse
import json
import os
from typing import Dict, List, Optional

from .board import Board, BoardError, load_board_json, parse_board
from .cnf import CNF, exactly_k_subsets
from .dpll import DPLLSolver, DPLLTimeout, SAT, UNSAT
from .entailment import STATUS_SAT, solve_board
from .knowledge import MINE, SAFE, UNKNOWN_LABEL, build_knowledge_base
from .metrics import format_mb, format_seconds
from .runner import (DEFAULT_CASE_DIR, DEFAULT_OUT_DIR, load_cases, render_summary,
                     run_all, run_case, totals, write_outputs)


def _rule(char: str = "-", width: int = 72) -> str:
    return char * width


def _print_board(board: Board, labels: Optional[Dict] = None,
                 local: Optional[Dict] = None) -> None:
    header = "    " + " ".join("%2d" % c for c in range(board.cols))
    print(header)
    for r in range(board.rows):
        cells = []
        for c in range(board.cols):
            ch = board.cells[r][c]
            if ch == "F":
                cells.append(" F")
            elif ch != "?":
                cells.append(" " + ch)
            else:
                if labels is None:
                    cells.append(" ?")
                else:
                    lab = labels.get((r, c), UNKNOWN_LABEL)
                    cells.append({"SAFE": " S", "MINE": " M",
                                  "UNKNOWN": " ."}[lab])
        print("%3d " % r + " ".join(cells))
    if labels is not None:
        print("    S an toàn, M có mìn, . chưa kết luận, F cờ có sẵn")
        if local is not None:
            diff = [p for p in labels
                    if labels[p] != local.get(p, UNKNOWN_LABEL)]
            if diff:
                print("    Khác luật cục bộ ở %d ô: %s"
                      % (len(diff), ", ".join("(%d,%d)" % p
                                              for p in sorted(diff))))
            else:
                print("    Luật cục bộ cho cùng kết quả.")


def _metrics_lines(report) -> List[str]:
    lines = [
        "Trạng thái: %s" % report.status,
        "Số biến: %d | Số mệnh đề: %d (câu đố %d, sự kiện %d, tổng mìn %d)"
        % (report.n_vars, report.n_clauses, report.n_clauses_from_clues,
           report.n_clauses_from_units, report.n_clauses_from_total),
        "Lượt gọi SAT: %d | Quyết định: %d | Lan truyền: %d | Quay lui: %d"
        % (report.sat_calls, report.stats.decisions,
           report.stats.propagations, report.stats.backtracks),
        "Thời gian: %s | Bộ nhớ đỉnh: %s"
        % (format_seconds(report.time_s), format_mb(report.peak_ram_mb)),
        "Ô an toàn: %d | Ô có mìn: %d | Ô chưa rõ: %d"
        % (report.count_safe(), report.count_mine(), report.count_unknown()),
    ]
    return lines


def _load_from_args(args) -> Board:
    if getattr(args, "inline", None):
        payload = json.loads(args.inline)
        return parse_board(payload)
    if not getattr(args, "board", None):
        raise BoardError("Cần --board hoặc --inline.")
    return load_board_json(args.board)


def cmd_solve(args) -> int:
    try:
        board = _load_from_args(args)
    except (BoardError, json.JSONDecodeError) as exc:
        print("Đầu vào không hợp lệ: %s" % exc)
        return 2

    report = solve_board(board, time_budget_s=args.budget)
    print(_rule("="))
    print("BẢNG ĐẦU VÀO")
    _print_board(board)
    print(_rule("="))
    print("KẾT QUẢ")
    _print_board(board, report.labels)
    print(_rule("-"))
    for line in _metrics_lines(report):
        print(line)
    if report.reason:
        print("Ghi chú: %s" % report.reason)

    if report.status == STATUS_SAT and report.verdicts:
        print(_rule("-"))
        print("CHỨNG CỨ TỪNG Ô")
        print("%-10s %-9s %-14s %-14s %s" %
              ("ô", "kết luận", "KB ∧ M", "KB ∧ ¬M", "giảng giải"))
        for v in report.verdicts:
            print("%-10s %-9s %-14s %-14s %s" % (
                "(%d,%d)" % v.cell, v.label, v.mine_query, v.safe_query,
                v.evidence))
    return 0


def cmd_run(args) -> int:
    case_dir = args.dir or DEFAULT_CASE_DIR
    truth_dir = args.truth or os.path.join(case_dir, "truth")
    out_dir = args.out or DEFAULT_OUT_DIR
    results = run_all(case_dir, truth_dir, time_budget_s=args.budget)
    written = write_outputs(results, out_dir)
    print(render_summary(results))
    total = totals(results)
    print("Đã ghi:")
    for kind, path in written.items():
        print("  %-8s %s" % (kind, path))
    print("Tổng thời gian %.2f giây, %d lượt gọi SAT, %d mệnh đề."
          % (total["time_s"], total["sat_calls"], total["clauses"]))
    return 0


def cmd_compare(args) -> int:
    case_dir = args.dir or DEFAULT_CASE_DIR
    truth_dir = args.truth or os.path.join(case_dir, "truth")
    cases = load_cases(case_dir, truth_dir)
    print("%-30s %8s %6s %6s %6s %6s %6s %6s %8s" %
          ("bảng", "trạng thái", "DPLL", "DPLL", "luật", "luật", "duyệt", "duyệt", "khớp"))
    print("%-30s %8s %6s %6s %6s %6s %6s %6s %8s" %
          ("", "", "SAFE", "MINE", "SAFE", "MINE", "SAFE", "MINE", "duyệt đủ"))
    print(_rule("-", 104))
    for case in cases:
        result = run_case(case, time_budget_s=args.budget)
        if result.get("status") == "INVALID":
            print("%-30s %8s" % (case["key"], "INVALID"))
            continue
        agree = result.get("enum_agree")
        agree_text = "-" if agree is None else ("có" if agree else "KHÔNG")
        print("%-30s %8s %6d %6d %6d %6d %6s %6s %8s" % (
            case["key"], result["status"], result["safe"], result["mine"],
            result["local_safe"], result["local_mine"],
            result.get("enum_safe", "-"), result.get("enum_mine", "-"),
            agree_text))
    return 0


def cmd_trace(args) -> int:
    try:
        board = _load_from_args(args)
    except (BoardError, json.JSONDecodeError) as exc:
        print("Đầu vào không hợp lệ: %s" % exc)
        return 2

    kb = build_knowledge_base(board)
    print("KB: %d biến, %d mệnh đề." % (kb.n_vars, kb.n_clauses))
    solver = DPLLSolver(kb.cnf.solve_clauses(), kb.n_vars)

    print(_rule("-"))
    print("Vết chạy trên KB gốc")
    result = solver.solve(record_trace=True)
    _print_trace(kb, result)
    print("Kết luận: %s" % result.status)
    if result.status != SAT:
        return 0

    cell = tuple(args.cell) if args.cell else None
    if cell is None:
        unknown = board.unknown_cells()
        cell = unknown[0] if unknown else None
    if cell is None:
        print("Bảng không còn ô chưa biết.")
        return 0

    r, c = cell
    for mine in (True, False):
        lit = kb.literal(r, c, mine)
        print(_rule("-"))
        print("Truy vấn KB ∧ %s với ô (%d,%d)" %
              ("M" if mine else "¬M", r, c))
        try:
            q = solver.solve([lit], record_trace=True)
        except DPLLTimeout:
            print("Vượt ngân sách thời gian.")
            return 0
        _print_trace(kb, q)
        print("Kết quả: %s" % q.status)
    return 0


def _print_trace(kb, result) -> None:
    names = kb.cnf.names
    for event in result.trace:
        var = event.get("var")
        name = names.get(var, "x%s" % var) if var else ""
        value = event.get("value")
        if var is None:
            text = event["detail"]
        elif value is None:
            text = "%s %s" % (name, event["detail"])
        else:
            text = "%s = %s  (%s)" % (name, "đúng" if value else "sai",
                                      event["detail"])
        print("  " + "  " * int(event["depth"]) + "%-12s %s"
              % (event["type"], text))
    s = result.stats
    print("  số đo: %d quyết định, %d lan truyền, %d quay lui, %d xung đột"
          % (s.decisions, s.propagations, s.backtracks, s.conflicts))


def cmd_demo(args) -> int:
    """Ba bảng tăng dần độ khó, dùng cho phần demo."""
    inline_cases = [
        ("Mức 1: bảng một hàng, chắc chắn có mìn",
         {"board": ["1?"], "total_mines": 1}),
        ("Mức 2: mẫu 1-2-1, phải ghép hai con số mới ra",
         {"board": ["???", "121"]}),
        ("Mức 3: bảng 4x4 có ô còn chưa kết luận được",
         {"board": ["012?", "01?2", "1221", "1?10"]}),
    ]
    for title, payload in inline_cases:
        print(_rule("="))
        print(title)
        board = parse_board(payload)
        report = solve_board(board, time_budget_s=args.budget)
        _print_board(board)
        print(_rule("-"))
        for line in _metrics_lines(report):
            print(line)
        if report.verdicts:
            print("Chứng cứ:")
            for v in report.verdicts:
                print("  (%d,%d) %-8s KB∧M=%-6s KB∧¬M=%-6s %s"
                      % (v.cell[0], v.cell[1], v.label, v.mine_query,
                         v.safe_query, v.evidence))
        print()
    return 0


def cmd_selftest(args) -> int:
    failures = []

    def check(name, condition, detail=""):
        if condition:
            print("  đạt  %s" % name)
        else:
            print("  HỎNG %s %s" % (name, detail))
            failures.append(name)

    print("Kiểm tra các ví dụ trong đề")
    report = solve_board(parse_board({"board": ["1?"], "total_mines": 1}))
    check("bảng ['1?'] với tổng mìn 1 cho ô (0,1) là MINE",
          report.labels.get((0, 1)) == MINE, str(report.labels))
    report = solve_board(parse_board({"board": ["0?"]}))
    check("bảng ['0?'] cho ô (0,1) là SAFE",
          report.labels.get((0, 1)) == SAFE, str(report.labels))
    report = solve_board(parse_board({"board": ["???", "121"]}))
    check("mẫu 1-2-1 cho kết quả mong đợi",
          report.labels == {(0, 0): MINE, (0, 1): SAFE, (0, 2): MINE},
          str(report.labels))

    print("Kiểm tra mã hoá ExactlyK với k = 1 và ba biến")
    cnf = CNF()
    vars_ = [cnf.new_var("x%d" % i) for i in range(1, 4)]
    exactly_k_subsets(cnf, vars_, 1)
    texts = sorted(cnf.clause_text(c) for c in cnf.clauses)
    expected = sorted(["(x1 ∨ x2 ∨ x3)", "(¬x1 ∨ ¬x2)", "(¬x1 ∨ ¬x3)",
                       "(¬x2 ∨ ¬x3)"])
    check("ExactlyK(3 biến, 1) ra đúng bốn mệnh đề", texts == expected,
          str(texts))

    print("Kiểm tra DPLL trên CNF nhỏ")
    solver = DPLLSolver([(1, 2), (-1,), (-2,)], 2)
    check("CNF (p∨q)∧¬p∧¬q là vô nghiệm", solver.solve().status == UNSAT)
    solver = DPLLSolver([(1,), (-1, 2)], 2)
    result = solver.solve()
    check("CNF p∧(¬p∨q) thoả được", result.status == SAT)
    check("Mô hình p đúng, q đúng",
          result.assignment.get(1) and result.assignment.get(2),
          str(result.assignment))

    print("")
    if failures:
        print("Có %d mục hỏng." % len(failures))
        return 1
    print("Tất cả mục kiểm tra đều đạt.")
    return 0


def cmd_gui(args) -> int:
    from .gui import launch
    launch(case_dir=args.dir or DEFAULT_CASE_DIR)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="P04 - Minesweeper Logic Solver: CNF, DPLL và suy diễn an toàn.")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("solve", help="giải một bảng")
    p.add_argument("--board", help="đường dẫn tệp JSON")
    p.add_argument("--inline", help="chuỗi JSON trực tiếp")
    p.add_argument("--budget", type=float, default=15.0,
                   help="ngân sách thời gian mỗi bảng, tính bằng giây")
    p.set_defaults(func=cmd_solve)

    p = sub.add_parser("run", help="chạy toàn bộ bộ test và ghi outputs/")
    p.add_argument("--dir", help="thư mục chứa các tệp bảng")
    p.add_argument("--truth", help="thư mục chứa vị trí mìn thật")
    p.add_argument("--out", help="thư mục ghi kết quả")
    p.add_argument("--budget", type=float, default=15.0)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("compare", help="so sánh DPLL với hai baseline")
    p.add_argument("--dir")
    p.add_argument("--truth")
    p.add_argument("--budget", type=float, default=15.0)
    p.set_defaults(func=cmd_compare)

    p = sub.add_parser("trace", help="in vết chạy DPLL")
    p.add_argument("--board")
    p.add_argument("--inline")
    p.add_argument("--cell", type=int, nargs=2, metavar=("HANG", "COT"))
    p.set_defaults(func=cmd_trace)

    p = sub.add_parser("demo", help="chạy ba bảng mẫu tăng dần độ khó")
    p.add_argument("--budget", type=float, default=15.0)
    p.set_defaults(func=cmd_demo)

    p = sub.add_parser("selftest", help="kiểm tra nhanh các ví dụ trong đề")
    p.set_defaults(func=cmd_selftest)

    p = sub.add_parser("gui", help="mở giao diện Minesweeper")
    p.add_argument("--dir")
    p.set_defaults(func=cmd_gui)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    return args.func(args)
