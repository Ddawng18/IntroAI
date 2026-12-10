"""Chạy thí nghiệm hàng loạt và xuất báo cáo số liệu.

Các hàm ở đây là phần "backend" cho CLI (``main.py batch|compare``) và cho
``tools/run_experiments.py`` (sinh bảng markdown + biểu đồ cho Report.pdf).
"""

from __future__ import annotations

import csv
import json
import statistics
from dataclasses import dataclass
from pathlib import Path

from .baseline import enumerate_solutions, local_rules
from .board import Observation, load_observation, solution_consistency
from .dpll import SolverOptions
from .entailment import MINE, SAFE, UNDETERMINED, classify, classify_observation
from .knowledge import build_kb
from .metrics import measure

MEASURE_ORDER = (SAFE, MINE, UNDETERMINED)


@dataclass
class BoardRun:
    """Kết quả chạy một phương pháp trên một bàn."""

    board: str
    rows: int
    cols: int
    total_mines: int | None
    unknown: int
    method: str
    status: str
    safe: int
    mine: int
    undetermined: int
    sat_calls: int
    propagations: int
    branches: int
    conflicts: int
    nodes: int
    kb_vars: int
    kb_clauses: int
    aux_vars: int
    time_ms: float
    peak_ram_mb: float
    false_claims: int
    models_checked: int = 0
    models_invalid: int = 0
    note: str = ""

    def as_row(self) -> dict:
        return {
            "board": self.board, "rows": self.rows, "cols": self.cols,
            "total_mines": "" if self.total_mines is None else self.total_mines,
            "unknown": self.unknown, "method": self.method, "status": self.status,
            "safe": self.safe, "mine": self.mine, "undetermined": self.undetermined,
            "sat_calls": self.sat_calls, "propagations": self.propagations,
            "branches": self.branches, "conflicts": self.conflicts,
            "nodes": self.nodes, "kb_vars": self.kb_vars,
            "kb_clauses": self.kb_clauses, "aux_vars": self.aux_vars,
            "models_checked": self.models_checked, "models_invalid": self.models_invalid,
            "time_ms": round(self.time_ms, 2),
            "peak_ram_mb": round(self.peak_ram_mb, 3),
            "false_claims": self.false_claims, "note": self.note,
        }


def _false_claims(obs: Observation, verdicts: dict[tuple[int, int], str]) -> int:
    """Số kết luận sai so với đáp án (bàn mâu thuẫn thì bỏ qua)."""
    if obs.true_mines is None:
        return 0
    truth = obs.true_mines
    bad = 0
    for pos, status in verdicts.items():
        if status == SAFE and pos in truth:
            bad += 1
        elif status == MINE and pos not in truth:
            bad += 1
    return bad


def run_dpll(obs: Observation, use_total_mines: bool = True,
             options: SolverOptions | None = None,
             budget_s: float = 60.0, method: str | None = None) -> BoardRun:
    options = options or SolverOptions()
    result, metrics = measure(
        lambda: classify(build_kb(obs, use_total_mines=use_total_mines),
                         options, total_budget_s=budget_s, want_witness=False))
    verdicts = {pos: v.status for pos, v in result.verdicts.items()}
    meta = result.kb_meta
    return BoardRun(
        board=obs.name, rows=obs.rows, cols=obs.cols, total_mines=obs.total_mines,
        unknown=len(obs.unknown_cells()),
        method=method or ("dpll_T" if use_total_mines else "dpll_noT"),
        status=result.status,
        safe=result.count(SAFE), mine=result.count(MINE),
        undetermined=result.count(UNDETERMINED),
        sat_calls=result.stats.get("sat_calls", 0),
        propagations=result.stats.get("propagations", 0),
        branches=result.stats.get("branches", 0),
        conflicts=result.stats.get("conflicts", 0),
        nodes=result.stats.get("nodes", 0),
        kb_vars=meta["num_vars"], kb_clauses=meta["num_clauses"],
        aux_vars=meta["aux_vars"],
        models_checked=result.stats.get("models_checked", 0),
        models_invalid=result.stats.get("models_invalid", 0),
        time_ms=metrics.elapsed_ms, peak_ram_mb=metrics.peak_ram_mb,
        false_claims=_false_claims(obs, verdicts),
    )


def run_local(obs: Observation, use_total_mines: bool = True) -> BoardRun:
    result, metrics = measure(
        lambda: local_rules(obs, use_total_mines=use_total_mines))
    counts = {SAFE: 0, MINE: 0, UNDETERMINED: 0}
    for status in result.values():
        counts[status] += 1
    unknown = len(obs.unknown_cells())
    kb = build_kb(obs, use_total_mines=use_total_mines)
    return BoardRun(
        board=obs.name, rows=obs.rows, cols=obs.cols, total_mines=obs.total_mines,
        unknown=unknown,
        method="local_T" if use_total_mines else "local_noT",
        status="OK",
        safe=counts[SAFE], mine=counts[MINE], undetermined=counts[UNDETERMINED],
        sat_calls=0, propagations=0, branches=0, conflicts=0, nodes=0,
        kb_vars=kb.num_vars, kb_clauses=kb.num_clauses, aux_vars=kb.aux_vars,
        time_ms=metrics.elapsed_ms, peak_ram_mb=metrics.peak_ram_mb,
        false_claims=_false_claims(obs, result),
    )


def run_exhaustive(obs: Observation, use_total_mines: bool = True,
                   max_unknown: int = 45,
                   max_nodes: int = 3_000_000) -> BoardRun:
    result, metrics = measure(
        lambda: enumerate_solutions(obs, use_total_mines=use_total_mines,
                                    max_unknown=max_unknown,
                                    max_nodes=max_nodes,
                                    max_solutions=1_000_000))
    counts = result.counts()
    if result.complete:
        status = "OK"
    elif result.aborted:
        status = "SKIPPED"
    else:
        status = "NO_SOLUTION"
    kb = build_kb(obs, use_total_mines=use_total_mines)
    if result.complete:
        note = f"{result.solutions} nghiệm"
    elif result.aborted:
        note = result.reason
    else:
        note = "0 nghiệm (mâu thuẫn)"
    return BoardRun(
        board=obs.name, rows=obs.rows, cols=obs.cols, total_mines=obs.total_mines,
        unknown=len(obs.unknown_cells()),
        method="exhaustive" if use_total_mines else "exhaustive_noT",
        status=status,
        safe=counts[SAFE], mine=counts[MINE], undetermined=counts[UNDETERMINED],
        sat_calls=0, propagations=result.nodes, branches=0, conflicts=0,
        nodes=result.nodes,
        kb_vars=kb.num_vars, kb_clauses=kb.num_clauses, aux_vars=kb.aux_vars,
        time_ms=metrics.elapsed_ms, peak_ram_mb=metrics.peak_ram_mb,
        false_claims=_false_claims(obs, result.status),
        note=note,
    )


def run_board(obs: Observation, options: SolverOptions, budget_s: float,
              include_exhaustive: bool = True) -> list[BoardRun]:
    runs = [run_dpll(obs, True, options, budget_s),
            run_dpll(obs, False, options, budget_s),
            run_local(obs, True),
            run_local(obs, False)]
    if include_exhaustive and len(obs.unknown_cells()) <= 45:
        runs.append(run_exhaustive(obs, True))
    return runs


def run_all(boards_dir: str | Path, out_dir: str | Path,
            options: SolverOptions | None = None, budget_s: float = 60.0,
            write: bool = True) -> list[BoardRun]:
    options = options or SolverOptions()
    boards_dir, out_dir = Path(boards_dir), Path(out_dir)
    runs: list[BoardRun] = []
    for path in sorted(boards_dir.glob("*.json")):
        obs = load_observation(path)
        runs.extend(run_board(obs, options, budget_s))
    if write:
        out_dir.mkdir(parents=True, exist_ok=True)
        write_csv(runs, out_dir / "results.csv")
        write_json(runs, out_dir / "results.json")
    return runs


def write_csv(runs: list[BoardRun], path: Path) -> None:
    rows = [r.as_row() for r in runs]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(runs: list[BoardRun], path: Path) -> None:
    payload = [r.as_row() for r in runs]
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")


# ------------------------------------------------------------------ bảng markdown
def _fmt(value: float, digits: int = 2) -> str:
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def table_main(runs: list[BoardRun]) -> str:
    """Bảng chính: mỗi bàn một dòng, so DPLL (có T) với luật cục bộ."""
    by_board: dict[str, dict[str, BoardRun]] = {}
    for run in runs:
        by_board.setdefault(run.board, {})[run.method] = run
    lines = [
        "| Bàn | Kích thước | T | Ô chưa mở | DPLL SAT/MINE/UNK | Luật cục bộ SAFE/MINE/UNK "
        "| SAT calls | Branches | Thời gian (ms) | RAM đỉnh (MB) |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for board in sorted(by_board):
        group = by_board[board]
        dpll = group.get("dpll_T")
        local = group.get("local_T")
        if dpll is None:
            continue
        total = "?" if dpll.total_mines is None else str(dpll.total_mines)
        local_txt = ("—" if local is None else
                     f"{local.safe}/{local.mine}/{local.undetermined}")
        lines.append(
            f"| {board} | {dpll.rows}×{dpll.cols} | {total} | {dpll.unknown} "
            f"| {dpll.safe}/{dpll.mine}/{dpll.undetermined} | {local_txt} "
            f"| {dpll.sat_calls} | {dpll.branches} | {_fmt(dpll.time_ms)} "
            f"| {_fmt(dpll.peak_ram_mb, 1)} |")
    return "\n".join(lines)


def table_kb(runs: list[BoardRun]) -> str:
    by_board: dict[str, BoardRun] = {}
    for run in runs:
        if run.method == "dpll_T":
            by_board[run.board] = run
    lines = [
        "| Bàn | Biến | Mệnh đề | Biến phụ | Ô chưa mở |",
        "|---|---|---|---|---|",
    ]
    for board in sorted(by_board):
        run = by_board[board]
        lines.append(f"| {board} | {run.kb_vars} | {run.kb_clauses} | "
                     f"{run.aux_vars} | {run.unknown} |")
    return "\n".join(lines)


def table_soundness(runs: list[BoardRun]) -> str:
    unsat = {r.board for r in runs if r.method == "dpll_T" and r.status == "UNSAT"}
    lines = ["| Phương pháp | Số ô kết luận | Kết luận sai | Kết luận trên bàn mâu thuẫn |",
             "|---|---|---|---|"]
    for method in ("dpll_T", "dpll_noT", "local_T", "local_noT", "exhaustive"):
        group = [r for r in runs if r.method == method]
        if not group:
            continue
        concluded = sum(r.safe + r.mine for r in group)
        wrong = sum(r.false_claims for r in group)
        on_unsat = sum(r.safe + r.mine for r in group if r.board in unsat)
        lines.append(f"| {method} | {concluded} | {wrong} | {on_unsat} |")
    return "\n".join(lines)


def table_compare_small(runs: list[BoardRun]) -> str:
    """So DPLL với backtracking đầy đủ trên các bàn vét cạn được."""
    by_board: dict[str, dict[str, BoardRun]] = {}
    for run in runs:
        by_board.setdefault(run.board, {})[run.method] = run
    lines = [
        "| Bàn | Ô chưa mở | Số nghiệm | DPLL (ms) | Vét cạn (ms) | Tỉ lệ | Kết luận khớp |",
        "|---|---|---|---|---|---|---|",
    ]
    for board in sorted(by_board):
        group = by_board[board]
        dpll, exh = group.get("dpll_T"), group.get("exhaustive")
        if dpll is None or exh is None:
            continue
        same = (dpll.safe == exh.safe and dpll.mine == exh.mine
                and dpll.undetermined == exh.undetermined)
        if exh.status != "OK":
            lines.append(f"| {board} | {dpll.unknown} | {exh.note} | "
                         f"{_fmt(dpll.time_ms)} | {_fmt(exh.time_ms)} | — | "
                         f"{'—' if not same else 'có'} |")
            continue
        ratio = dpll.time_ms / exh.time_ms if exh.time_ms > 0 else 0.0
        lines.append(f"| {board} | {dpll.unknown} | {exh.note} | "
                     f"{_fmt(dpll.time_ms)} | {_fmt(exh.time_ms)} | "
                     f"{_fmt(ratio)}× | {'có' if same else 'KHÔNG'} |")
    return "\n".join(lines)


def table_ablation(boards: list[Observation], budget_s: float = 60.0) -> str:
    """Ablation: pure literal, ràng buộc T, heuristic chọn literal."""
    configs = [
        ("mặc định (T, pure, static)", dict(use_total=True, pure=True, h="static")),
        ("tắt pure literal", dict(use_total=True, pure=False, h="static")),
        ("không dùng T", dict(use_total=False, pure=True, h="static")),
        ("heuristic jw (động)", dict(use_total=True, pure=True, h="jw")),
        ("heuristic first", dict(use_total=True, pure=True, h="first")),
    ]
    header = ("| Cấu hình | Ô kết luận | SAT calls | Branches | Propagations "
              "| Thời gian (ms) |")
    lines = [header, "|---|---|---|---|---|---|"]
    for label, cfg in configs:
        total_concluded = calls = branches = props = 0
        time_ms = 0.0
        for obs in boards:
            options = SolverOptions(use_pure_literal=cfg["pure"],
                                    heuristic=cfg["h"], max_seconds=30)
            kb = build_kb(obs, use_total_mines=cfg["use_total"])
            result, metrics = measure(
                lambda kb=kb, options=options: classify(kb, options,
                                                        total_budget_s=budget_s))
            total_concluded += result.count(SAFE) + result.count(MINE)
            calls += result.stats.get("sat_calls", 0)
            branches += result.stats.get("branches", 0)
            props += result.stats.get("propagations", 0)
            time_ms += metrics.elapsed_ms
        lines.append(f"| {label} | {total_concluded} | {calls} | {branches} "
                     f"| {props} | {_fmt(time_ms)} |")
    return "\n".join(lines)


def summary_stats(runs: list[BoardRun]) -> dict:
    group = [r for r in runs if r.method == "dpll_T"]
    local = [r for r in runs if r.method == "local_T"]
    unsat_boards = {r.board for r in group if r.status == "UNSAT"}
    claims_on_unsat_dpll = sum(r.safe + r.mine for r in group
                               if r.board in unsat_boards)
    claims_on_unsat_local = sum(r.safe + r.mine for r in local
                                if r.board in unsat_boards)
    return {
        "boards": len(group),
        "unknown_total": sum(r.unknown for r in group),
        "dpll_concluded": sum(r.safe + r.mine for r in group),
        "local_concluded": sum(r.safe + r.mine for r in local),
        "dpll_false": sum(r.false_claims for r in group),
        "local_false": sum(r.false_claims for r in local),
        "sat_calls_total": sum(r.sat_calls for r in group),
        "time_ms_median": statistics.median(r.time_ms for r in group) if group else 0.0,
        "time_ms_max": max((r.time_ms for r in group), default=0.0),
        "ram_max": max((r.peak_ram_mb for r in group), default=0.0),
        "sat_boards": sum(1 for r in group if r.status == "SAT"),
        "unsat_boards": sum(1 for r in group if r.status == "UNSAT"),
        "timeout_boards": sum(1 for r in group if r.status == "TIMEOUT"),
        "claims_on_unsat_dpll": claims_on_unsat_dpll,
        "claims_on_unsat_local": claims_on_unsat_local,
    }


def write_summary(runs: list[BoardRun], path: Path) -> None:
    stats = summary_stats(runs)
    parts = [
        "# Bảng số liệu thí nghiệm (sinh tự động)",
        "",
        f"- Số bàn: **{stats['boards']}** (SAT: {stats['sat_boards']}, "
        f"UNSAT: {stats['unsat_boards']}, TIMEOUT: {stats['timeout_boards']})",
        f"- Tổng số ô chưa mở: **{stats['unknown_total']}**",
        f"- DPLL kết luận đúng: **{stats['dpll_concluded']}** ô, kết luận sai: "
        f"**{stats['dpll_false']}**",
        f"- Luật cục bộ kết luận: **{stats['local_concluded']}** ô, kết luận sai: "
        f"**{stats['local_false']}**",
        f"- Trên {stats['unsat_boards']} bàn mâu thuẫn: DPLL đưa ra "
        f"**{stats['claims_on_unsat_dpll']}** kết luận, luật cục bộ đưa ra "
        f"**{stats['claims_on_unsat_local']}** kết luận",
        f"- Tổng SAT calls: **{stats['sat_calls_total']}**, thời gian trung vị "
        f"**{stats['time_ms_median']:.1f} ms**, cực đại **{stats['time_ms_max']:.1f} ms**",
        f"- RAM đỉnh lớn nhất: **{stats['ram_max']:.1f} MB**",
        "",
        "## 1. Kết quả từng bàn",
        "",
        table_main(runs),
        "",
        "## 2. Kích thước cơ sở tri thức",
        "",
        table_kb(runs),
        "",
        "## 3. Kiểm chứng tính đúng đắn (soundness)",
        "",
        table_soundness(runs),
        "",
        "## 4. DPLL so với backtracking đầy đủ",
        "",
        table_compare_small(runs),
        "",
        "## 5. Khôi phục thí nghiệm",
        "",
        "```bash",
        "python tools/run_experiments.py",
        "```",
        "",
    ]
    path.write_text("\n".join(parts), encoding="utf-8")
