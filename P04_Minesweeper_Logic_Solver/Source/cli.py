"""Giao diện dòng lệnh cho P04 — Minesweeper Logic Solver.

    python main.py solve    --input tests/boards/b02_3x2_mau_1_2_1.json
    python main.py batch    --dir tests/boards --out outputs
    python main.py compare  --dir tests/boards
    python main.py demo
    python main.py selftest
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .baseline import enumerate_limited, local_rules
from .board import InvalidInput, Observation, load_observation, render_board
from .cnf import CNF, add_exactly_k
from .dpll import SAT, TIMEOUT, UNSAT, DPLLSolver, SolverOptions
from .entailment import (MINE, SAFE, UNDETERMINED, classify, classify_observation,
                         local_reason)
from .knowledge import build_kb
from .metrics import measure
from .runner import run_all, summary_stats, table_main, write_summary

SYMBOL = {SAFE: "SAFE", MINE: "MINE", UNDETERMINED: "UNKNOWN"}


def _query_mode(res) -> str:
    """Cho biết đang dùng chế độ truy vấn nào (1 tru vấn/ô hay 2 tru vấn/ô)."""
    for verdict in res.verdicts.values():
        mode = verdict.evidence.get("mode")
        if mode == "two_pass":
            return "hai tru vấn mỗi ô (KB ∧ M, KB ∧ ¬M) — đúng nguyên văn đặc tả"
        if mode == "one_query":
            return "một tru vấn mỗi ô (dùng model mẫu) — mặc định"
    return "không có tru vấn nào"


# --------------------------------------------------------------------- tiện ích
def build_options(args) -> SolverOptions:
    return SolverOptions(use_pure_literal=not args.no_pure,
                         heuristic=args.heuristic,
                         max_seconds=args.timeout)


def print_board_with_marks(obs: Observation, marks: dict, title: str) -> None:
    print(f"\n{title}")
    print(render_board(obs, marks))


def print_verdicts(obs: Observation, res) -> None:
    print("\nKết luận từng ô chưa mở:")
    print("| Ô | Kết luận | Truy vấn | Kết quả | Căn cứ |")
    print("|---|---|---|---|---|")
    for pos in sorted(res.verdicts):
        v = res.verdicts[pos]
        ev = v.evidence
        basis = ev.get("local_rules") or [ev.get("explanation", "")]
        print(f"| ({pos[0]},{pos[1]}) | {SYMBOL[v.status]} | {ev.get('query', '-')} "
              f"| {ev.get('result', '-')} | {basis[0] if basis else '-'} |")


def print_stats(res, extra: dict | None = None) -> None:
    stats = res.stats
    print("\nThống kê:")
    print(f"  status            : {res.status}")
    print(f"  SAFE/MINE/UNKNOWN : {res.count(SAFE)}/{res.count(MINE)}/"
          f"{res.count(UNDETERMINED)}")
    print(f"  SAT calls         : {stats.get('sat_calls', 0)}")
    print(f"  unit propagation  : {stats.get('propagations', 0)}")
    print(f"  pure assignment   : {stats.get('pure_assignments', 0)}")
    print(f"  branches          : {stats.get('branches', 0)}")
    print(f"  conflicts         : {stats.get('conflicts', 0)}")
    print(f"  nodes             : {stats.get('nodes', 0)}")
    print(f"  model đã kiểm lại : {stats.get('models_checked', 0)} "
          f"(sai: {stats.get('models_invalid', 0)})")
    print(f"  chế độ truy vấn   : {_query_mode(res)}")
    print(f"  thời gian (ms)    : {stats.get('elapsed_ms', 0):.2f}")
    if extra:
        for key, value in extra.items():
            print(f"  {key:<17} : {value}")


# ---------------------------------------------------------------------- solve
def _emit_invalid(args, exc: Exception) -> int:
    """Báo INVALID rõ ràng (và vẫn ghi JSON nếu có --output)."""
    print(f"[INVALID] {exc}")
    print("  status            : INVALID")
    if getattr(args, "output", None):
        Path(args.output).write_text(
            json.dumps({"status": "INVALID", "error": str(exc)},
                       ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Đã ghi JSON: {args.output}")
    return 1


def cmd_solve(args) -> int:
    try:
        obs = load_observation(args.input)
    except InvalidInput as exc:
        return _emit_invalid(args, exc)
    except OSError as exc:
        return _emit_invalid(args, InvalidInput(f"không đọc được tệp: {exc}"))

    if obs.warnings:
        print("Cảnh báo (quan sát có dấu hiệu mâu thuẫn):")
        for warning in obs.warnings:
            print(f"  - {warning}")

    kb = build_kb(obs, use_total_mines=not args.no_total, mode=args.encoding)
    meta = kb.describe()
    print(f"\nBàn {obs.rows}×{obs.cols}: {meta['num_vars']} biến, "
          f"{meta['num_clauses']} mệnh đề ({meta['num_literals']} literal), "
          f"{meta['clues']} ràng buộc số, T = {obs.total_mines}")
    print_board_with_marks(obs, {}, "Quan sát (s: an toàn, m: mìn, ?: chưa kết luận)")

    options = build_options(args)
    if args.trace:
        options.trace_limit = args.trace_limit
    res, metrics = measure(
        lambda: classify(kb, options, total_budget_s=args.budget,
                         want_witness=args.witness, two_pass=args.two_pass))
    print_board_with_marks(obs, res.marks(), "Kết quả suy diễn")
    print_verdicts(obs, res)
    print_stats(res, {"RAM đỉnh (MB)": round(metrics.peak_ram_mb, 2),
                      "phương pháp đo": metrics.ram_method})

    # thống kê phương pháp đối chứng
    local = local_rules(obs, use_total_mines=not args.no_total)
    print(f"\nĐối chứng luật cục bộ: {sum(1 for s in local.values() if s == SAFE)} SAFE, "
          f"{sum(1 for s in local.values() if s == MINE)} MINE, "
          f"{sum(1 for s in local.values() if s == UNDETERMINED)} UNKNOWN")

    if args.witness and res.witnesses:
        print("\nHai model đối chứng cho ô chưa kết luận được (đầu tiên):")
        key = sorted(res.witnesses)[0]
        pair = res.witnesses[key]
        print(f"  ô ({key}) có mìn : {pair['with_mine']}")
        print(f"  ô ({key}) không  : {pair['without_mine']}")

    if args.output:
        payload = res.to_dict()
        payload["board_summary"] = obs.summary()
        payload["metrics"] = {"elapsed_ms": metrics.elapsed_ms,
                              "peak_ram_mb": metrics.peak_ram_mb,
                              "ram_method": metrics.ram_method}
        Path(args.output).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
        print(f"\nĐã ghi JSON: {args.output}")
    return 0 if res.status != "INVALID" else 1


# --------------------------------------------------------------------- batch
def cmd_batch(args) -> int:
    options = build_options(args)
    runs = run_all(args.dir, args.out, options, budget_s=args.budget)
    stats = summary_stats(runs)
    print(table_main(runs))
    print("\nTổng hợp:")
    for key, value in stats.items():
        print(f"  {key:18s}: {value:.2f}" if isinstance(value, float)
              else f"  {key:18s}: {value}")
    write_summary(runs, Path(args.out) / "summary.md")
    print(f"\nĐã ghi {args.out}/results.csv, results.json, summary.md")
    return 0


# ------------------------------------------------------------------- compare
def cmd_compare(args) -> int:
    from .baseline import enumerate_solutions
    from .runner import run_exhaustive, run_local, run_dpll

    options = build_options(args)
    printed = 0
    for path in sorted(Path(args.dir).glob("*.json")):
        obs = load_observation(path)
        if len(obs.unknown_cells()) > args.max_unknown:
            continue
        dpll = run_dpll(obs, True, options, args.budget)
        local = run_local(obs, True)
        exh = run_exhaustive(obs, True, max_unknown=args.max_unknown)
        if exh.status != "OK":
            continue
        printed += 1
        print(f"\n{obs.name}  ({obs.rows}×{obs.cols}, {dpll.unknown} ô chưa mở, "
              f"{exh.note})")
        print(f"  DPLL      : {dpll.safe:2d} SAFE {dpll.mine:2d} MINE "
              f"{dpll.undetermined:2d} UNKNOWN  {dpll.sat_calls} SAT calls  "
              f"{dpll.time_ms:7.2f} ms")
        print(f"  Luật cục bộ: {local.safe:2d} SAFE {local.mine:2d} MINE "
              f"{local.undetermined:2d} UNKNOWN  {local.time_ms:7.2f} ms")
        print(f"  Vét cạn    : {exh.safe:2d} SAFE {exh.mine:2d} MINE "
              f"{exh.undetermined:2d} UNKNOWN  {exh.nodes} nút  "
              f"{exh.time_ms:7.2f} ms")
        same = (dpll.safe, dpll.mine) == (exh.safe, exh.mine)
        print(f"  → DPLL khớp oracle: {'CÓ' if same else 'KHÔNG'}")
    if not printed:
        print(f"Không có bàn nào ≤ {args.max_unknown} ô chưa mở trong {args.dir}.")
    return 0


# ----------------------------------------------------------------------- gui
def cmd_gui(args) -> int:
    try:
        from .gui import run as run_gui
    except Exception as exc:                      # thiếu Tkinter
        print(f"Không mở được giao diện: {exc}")
        print("Trên Windows, cài lại Python và bật tuỳ chọn 'tcl/tk and IDLE'.")
        return 1
    run_gui(args.dir, args.board)
    return 0


# ---------------------------------------------------------------------- demo
DEMO_BOARDS = [
    ("Mức 1 — suy luận đơn giản (luật cục bộ là đủ)", None,
     {"board": ["000", "0?0", "000"], "total_mines": 0}),
    ("Mức 2 — mẫu 1-2-1 (chỉ suy luận tổ hợp mới giải được)", None,
     {"board": ["???", "121"], "total_mines": 2}),
    ("Mức 3 — bàn 8×8 ngẫu nhiên (có ô phải bỏ trống, có rẽ nhánh)",
     "b11_8x8_ngau_nhien", None),
]


def print_trace(steps: list[dict], limit: int = 14,
                max_var: int | None = None) -> None:
    """In trace của một lần chạy DPLL (quyết định / lan truyền / quay lui).

    ``max_var`` giới hạn chỉ in các bước liên quan biến ô bàn (bỏ biến phụ của
    bộ đếm) để trace dễ đọc.
    """
    visible = [s for s in steps
               if "lit" not in s or max_var is None or abs(s["lit"]) <= max_var]
    if not visible:
        print("  (không có bước nào — công thức được quyết định bằng lan truyền)")
        return
    kind_vi = {"decision": "quyết định", "unit": "lan truyền đơn vị",
               "pure": "literal thuần", "conflict": "mâu thuẫn",
               "backtrack": "quay lui"}
    for index, step in enumerate(visible[:limit], start=1):
        label = kind_vi.get(step["kind"], step["kind"])
        detail = ""
        if "lit" in step:
            detail = f"literal {step['lit']:+d}"
        if "clause" in step:
            detail = f"mệnh đề rỗng từ {step['clause']}"
        print(f"  {index:2d}. [sâu {step['depth']}] {label:<20} {detail}")
    if len(visible) > limit:
        print(f"  ... ({len(visible) - limit} bước nữa, xem --trace-limit)")


def demo_trace(obs: Observation, kb, options: SolverOptions) -> None:
    """Chọn tru vấn "đáng xem" nhất và in trace để minh hoạ phản chứng."""
    cells = kb.free_vars()
    if not cells:
        return
    best = None
    for r, c in cells:
        var = kb.var(r, c)
        for lit, label in ((var, "M"), (-var, "¬M")):
            solver = DPLLSolver(kb.cnf.clauses, kb.num_vars, options)
            probe = solver.solve([lit], trace=True)
            score = (probe.status == UNSAT, probe.stats["decisions"],
                     probe.stats["nodes"])
            if best is None or score > best[0]:
                best = (score, r, c, label, probe)
    if best is None:
        return
    _, r, c, label, probe = best
    print(f"\nTrace của tru vấn KB ∧ {label}_{r}_{c} → {probe.status}")
    print_trace(probe.trace, max_var=obs.num_cells)
    print(f"  (số nút: {probe.stats['nodes']}, quyết định: "
          f"{probe.stats['decisions']}, mâu thuẫn: {probe.stats['conflicts']})")


def cmd_demo(args) -> int:
    from .runner import run_exhaustive, run_local, run_dpll

    boards_dir = Path(args.dir)
    for index, (title, filename, inline) in enumerate(DEMO_BOARDS, start=1):
        print("=" * 78)
        print(f"DEMO {index}/{len(DEMO_BOARDS)} — {title}")
        print("=" * 78)
        if filename:
            path = boards_dir / f"{filename}.json"
            if not path.exists():
                print(f"  (bỏ qua: không thấy {path})")
                continue
            obs = load_observation(path)
        else:
            from .board import parse_observation
            obs = parse_observation(inline, name=f"demo{index}")
        kb = build_kb(obs, use_total_mines=True)
        print_board_with_marks(obs, {}, "Quan sát")
        print(f"KB: {kb.cnf.num_vars} biến, {len(kb.cnf.clauses)} mệnh đề, "
              f"{len(kb.clues)} ràng buộc số, T = {obs.total_mines}")
        print("\nVí dụ mệnh đề đầu tiên của KB (5 mệnh đề):")
        for clause in kb.cnf.clauses[:5]:
            print(f"  {list(clause)}")
        options = build_options(args) if hasattr(args, "heuristic") else SolverOptions()
        res = classify(kb, options, total_budget_s=30.0)
        print_board_with_marks(obs, res.marks(), "Kết quả suy diễn")
        print_verdicts(obs, res)
        print_stats(res)
        local = run_local(obs, True)
        exh = run_exhaustive(obs, True, max_unknown=18)
        print(f"  luật cục bộ      : {local.safe} SAFE, {local.mine} MINE, "
              f"{local.undetermined} UNKNOWN")
        if exh.status == "OK":
            print(f"  vét cạn (oracle) : {exh.safe} SAFE, {exh.mine} MINE, "
                  f"{exh.undetermined} UNKNOWN ({exh.note})")
        demo_trace(obs, kb, SolverOptions(max_seconds=10.0, trace_limit=12))

    print("\nVí dụ chuyển ExactlyK sang CNF: ExactlyK(a, b, c; k=1)")
    cnf = CNF()
    cnf.reserve_vars(3)
    add_exactly_k(cnf, [1, 2, 3], 1, mode="subsets")
    print("  Liệt kê tập con :", [list(c) for c in cnf.clauses])
    cnf2 = CNF()
    cnf2.reserve_vars(3)
    add_exactly_k(cnf2, [1, 2, 3], 1, mode="sequential")
    print(f"  Bộ đếm tuần tự  : {len(cnf2.clauses)} mệnh đề, "
          f"{cnf2.num_vars - 3} biến phụ")

    print("\nVí dụ DPLL thuần có quay lui: Φ = (a∨b) ∧ (¬a∨b) ∧ (a∨¬b) ∧ (¬a∨¬b)")
    hard = [(1, 2), (-1, 2), (1, -2), (-1, -2)]
    solver = DPLLSolver(hard, 2, SolverOptions(use_pure_literal=False,
                                              trace_limit=40))
    probe = solver.solve(trace=True)
    print_trace(probe.trace, limit=40)
    print(f"  → {probe.status}: cả hai nhánh đều dẫn tới mệnh đề rỗng "
          f"({probe.stats['decisions']} quyết định, "
          f"{probe.stats['conflicts']} mâu thuẫn)")
    return 0


# ------------------------------------------------------------------ selftest
def cmd_selftest(args) -> int:
    import itertools
    import random

    from .baseline import enumerate_solutions
    from .board import parse_observation
    from .cnf import count_models_bruteforce, is_model

    ok = True

    def report(name: str, passed: bool, detail: str = "") -> None:
        nonlocal ok
        ok = ok and passed
        print(f"  [{'PASS' if passed else 'FAIL'}] {name} {detail}")

    print("1) ExactlyK: hai cách mã hoá tương đương (n ≤ 6, mọi k)")
    good = True
    for n in range(1, 7):
        for k in range(0, n + 1):
            for mode in ("subsets", "sequential"):
                cnf = CNF()
                cnf.reserve_vars(n)
                add_exactly_k(cnf, list(range(1, n + 1)), k, mode=mode)
                solver = DPLLSolver(cnf.clauses, cnf.num_vars)
                for bits in itertools.product([False, True], repeat=n):
                    assumptions = [i + 1 if bits[i] else -(i + 1) for i in range(n)]
                    sat = solver.solve(assumptions).status == SAT
                    if sat != (sum(bits) == k):
                        good = False
    report("ExactlyK tương đương", good)

    print("2) DPLL: đối chứng vét cạn (120 công thức ngẫu nhiên)")
    rng = random.Random(1)
    good = True
    for _ in range(120):
        n = rng.randint(1, 8)
        clauses = []
        for _ in range(rng.randint(1, 14)):
            vs = rng.sample(range(1, n + 1), rng.randint(1, min(3, n)))
            clauses.append(tuple(v if rng.random() < 0.5 else -v for v in vs))
        expected = SAT if count_models_bruteforce(clauses, n, limit=1) else UNSAT
        res = DPLLSolver(clauses, n).solve()
        if res.status != expected or (res.status == SAT
                                      and not is_model(clauses, res.model, n)):
            good = False
    report("DPLL khớp bảng chân trị", good)

    print("3) Entailment: khớp oracle vét cạn trên 40 bàn nhỏ ngẫu nhiên")
    from tools.make_boards import play
    good = True
    checked = 0
    for seed in range(200):
        if checked >= 40:
            break
        rows = rng.choice([4, 5])
        board = play(rows, rows, max(2, rows), random.Random(seed), reveal_steps=3)
        obs = parse_observation(board)
        if len(obs.unknown_cells()) > 12:
            continue
        res = classify_observation(obs, SolverOptions(max_seconds=5),
                                   total_budget_s=10.0)
        oracle = enumerate_solutions(obs, use_total_mines=True, max_unknown=14)
        if not oracle.complete:
            continue
        checked += 1
        for pos, expected in oracle.status.items():
            if res.verdicts[pos].status != expected:
                good = False
    report(f"Entailment khớp oracle ({checked} bàn)", good and checked >= 10)

    print("4) Soundness trên bàn có đáp án")
    good = True
    for seed in range(60):
        board = play(5, 5, 4, random.Random(seed), reveal_steps=4)
        obs = parse_observation(board)
        res = classify_observation(obs, SolverOptions(max_seconds=5),
                                   total_budget_s=10.0)
        truth = obs.true_mines or frozenset()
        for pos, verdict in res.verdicts.items():
            if verdict.status == SAFE and pos in truth:
                good = False
            if verdict.status == MINE and pos not in truth:
                good = False
    report("Không có kết luận sai", good)

    print("5) Hai chế độ truy vấn cho cùng kết quả (1 tru vấn/ô vs 2 tru vấn/ô)")
    good = True
    compared = 0
    for path in sorted(Path("tests/boards").glob("*.json")):
        obs = load_observation(path)
        if len(obs.unknown_cells()) > 25:
            continue
        one = classify_observation(obs, SolverOptions(max_seconds=10),
                                   total_budget_s=20.0)
        two = classify_observation(obs, SolverOptions(max_seconds=10),
                                   total_budget_s=20.0, two_pass=True)
        compared += 1
        if one.status != two.status:
            good = False
        for pos, verdict in one.verdicts.items():
            if two.verdicts[pos].status != verdict.status:
                good = False
        if two.stats.get("models_invalid", 0):
            good = False
    report(f"Hai chế độ khớp nhau ({compared} bàn)", good and compared >= 8)

    print(f"\nKẾT LUẬN: {'TẤT CẢ ĐỀU ĐẠT' if ok else 'CÓ LỖI'}")
    return 0 if ok else 1


# ---------------------------------------------------------------------- argv
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="P04 — Minesweeper Logic Solver (CNF + DPLL + entailment)")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument("--heuristic", default="static",
                       choices=["static", "first", "jw", "dlis"],
                       help="heuristic chọn literal rẽ nhánh (mặc định static)")
        p.add_argument("--no-pure", action="store_true",
                       help="tắt pure literal elimination")
        p.add_argument("--timeout", type=float, default=20.0,
                       help="ngân sách thời gian mỗi tru vấn SAT (giây)")

    p_solve = sub.add_parser("solve", help="giải một bàn từ tệp JSON")
    p_solve.add_argument("--input", required=True)
    p_solve.add_argument("--no-total", action="store_true",
                         help="bỏ ràng buộc tổng số mìn T")
    p_solve.add_argument("--encoding", default="auto",
                         choices=["auto", "subsets", "sequential"])
    p_solve.add_argument("--budget", type=float, default=120.0)
    p_solve.add_argument("--output", default=None, help="ghi kết quả JSON")
    p_solve.add_argument("--trace", action="store_true")
    p_solve.add_argument("--trace-limit", type=int, default=60)
    p_solve.add_argument("--witness", action="store_true",
                         help="in hai model đối chứng cho ô UNKNOWN")
    p_solve.add_argument("--two-pass", action="store_true",
                         help="dùng đúng hai tru vấn mỗi ô (KB ∧ M và KB ∧ ¬M)")
    common(p_solve)
    p_solve.set_defaults(func=cmd_solve)

    p_batch = sub.add_parser("batch", help="chạy toàn bộ bộ test và xuất bảng")
    p_batch.add_argument("--dir", default="tests/boards")
    p_batch.add_argument("--out", default="outputs")
    p_batch.add_argument("--budget", type=float, default=60.0)
    common(p_batch)
    p_batch.set_defaults(func=cmd_batch)

    p_cmp = sub.add_parser("compare", help="so DPLL với luật cục bộ và vét cạn")
    p_cmp.add_argument("--dir", default="tests/boards")
    p_cmp.add_argument("--max-unknown", type=int, default=14)
    p_cmp.add_argument("--budget", type=float, default=60.0)
    common(p_cmp)
    p_cmp.set_defaults(func=cmd_compare)

    p_demo = sub.add_parser("demo", help="demo 3 mức độ khó tăng dần")
    p_demo.add_argument("--dir", default="tests/boards")
    common(p_demo)
    p_demo.set_defaults(func=cmd_demo)

    p_gui = sub.add_parser("gui", help="mở giao diện đồ hoạ (Tkinter)")
    p_gui.add_argument("--dir", default="tests/boards")
    p_gui.add_argument("--board", default=None, help="tệp JSON nạp sẵn")
    p_gui.set_defaults(func=cmd_gui)

    p_self = sub.add_parser("selftest", help="tự kiểm tra tính đúng đắn")
    p_self.set_defaults(func=cmd_selftest)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)
