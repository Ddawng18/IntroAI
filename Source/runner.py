"""Chạy bộ bảng kiểm thử và ghi kết quả thực nghiệm.

Mỗi bảng được chạy qua ba phương pháp:
    * DPLL với suy diễn hai lần SAT,
    * luật cục bộ tới điểm bất động,
    * backtracking đầy đủ, chỉ dùng cho bảng nhỏ vì phải duyệt hết mô hình.

Kết quả được ghi ra outputs/ dưới dạng JSON, CSV và bảng Markdown.
"""

import csv
import json
import os
from typing import Dict, List, Optional

from .baseline import enumerate_models, local_rule_labels
from .board import Board, BoardError, load_board_json
from .entailment import solve_board
from .knowledge import MINE, SAFE, UNKNOWN_LABEL
from .validator import check_mine_layout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CASE_DIR = os.path.join(ROOT, "tests", "boards")
DEFAULT_TRUTH_DIR = os.path.join(DEFAULT_CASE_DIR, "truth")
DEFAULT_OUT_DIR = os.path.join(ROOT, "outputs")

ENUM_UNKNOWN_LIMIT = 20


def load_cases(case_dir: str = DEFAULT_CASE_DIR,
               truth_dir: str = DEFAULT_TRUTH_DIR) -> List[Dict[str, object]]:
    """Nạp mọi tệp bảng trong thư mục, sắp theo tên."""
    cases = []
    for name in sorted(os.listdir(case_dir)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(case_dir, name)
        key = os.path.splitext(name)[0]
        truth_path = os.path.join(truth_dir, key + ".json")
        truth = None
        if os.path.exists(truth_path):
            with open(truth_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            truth = [tuple(p) for p in data.get("mines", [])]
        cases.append({"key": key, "path": path, "truth": truth})
    return cases


def _label_rows(board: Board, labels: Dict) -> List[str]:
    lines = []
    for r in range(board.rows):
        line = []
        for c in range(board.cols):
            ch = board.cells[r][c]
            if ch not in "?F":
                line.append(ch)
            elif ch == "F":
                line.append("F")
            else:
                line.append({"SAFE": "S", "MINE": "M",
                             "UNKNOWN": "."}[labels.get((r, c), UNKNOWN_LABEL)])
        lines.append("".join(line))
    return lines


def _truth_check(board: Board, labels: Dict, truth: Optional[List]) -> List[str]:
    """Mọi kết luận MINE và SAFE phải khớp vị trí mìn thật."""
    if truth is None:
        return []
    true_mines = set(truth)
    problems = []
    for cell, label in labels.items():
        if label == MINE and cell not in true_mines:
            problems.append("Ô %s bị kết luận MINE nhưng thật ra sạch." % (cell,))
        if label == SAFE and cell in true_mines:
            problems.append("Ô %s bị kết luận SAFE nhưng thật ra có mìn." % (cell,))
    return problems


def run_case(case: Dict[str, object],
             time_budget_s: float = 15.0) -> Dict[str, object]:
    """Chạy một bảng qua cả ba phương pháp và gom số liệu."""
    key = case["key"]
    truth = case["truth"]
    result: Dict[str, object] = {"case": key, "path": case["path"]}

    try:
        board = load_board_json(case["path"])
    except BoardError as exc:
        result.update({
            "status": "INVALID", "reason": str(exc),
            "rows": 0, "cols": 0, "unknown_cells": 0, "flags": 0,
            "total_mines": None, "n_vars": 0, "n_clauses": 0,
            "clauses_from_clues": 0, "clauses_from_units": 0,
            "clauses_from_total": 0, "has_total_constraint": False,
            "sat_calls": 0, "decisions": 0, "propagations": 0,
            "pure_literals": 0, "backtracks": 0, "conflicts": 0, "nodes": 0,
            "max_depth": 0, "time_s": 0.0, "peak_ram_mb": 0.0,
            "models_validated": 0, "safe": 0, "mine": 0, "unknown": 0,
            "labels": [], "verdicts": [], "labels_map": {},
            "board": [], "board_labels": [], "case_note": _read_note(case["path"]),
            "local_safe": 0, "local_mine": 0, "local_unknown": 0,
            "local_contradiction": False, "local_labels_map": {},
            "local_total_safe": 0, "local_total_mine": 0,
            "local_total_unknown": 0, "local_total_contradiction": False,
            "enum_status": "BỎ_QUA", "enum_agree": None, "enum_problems": [],
            "truth_available": truth is not None, "truth_problems": [],
            "truth_sound": None, "truth_valid": None, "truth_errors": [],
        })
        return result

    report = solve_board(board, time_budget_s=time_budget_s, strict=True)
    result.update(report.as_dict())
    result["labels_map"] = {("%d,%d" % cell): label
                            for cell, label in report.labels.items()}
    result["board"] = board.to_strings()
    result["board_labels"] = _label_rows(board, report.labels)
    result["case_note"] = _read_note(case["path"])

    local_labels, local_contra = local_rule_labels(
        board, use_total=False, gate_status=report.status)
    result["local_safe"] = sum(1 for v in local_labels.values() if v == SAFE)
    result["local_mine"] = sum(1 for v in local_labels.values() if v == MINE)
    result["local_unknown"] = sum(1 for v in local_labels.values()
                                  if v == UNKNOWN_LABEL)
    result["local_contradiction"] = local_contra
    result["local_labels_map"] = {("%d,%d" % cell): label
                                  for cell, label in local_labels.items()}

    total_labels, total_contra = local_rule_labels(
        board, use_total=True, gate_status=report.status)
    result["local_total_safe"] = sum(1 for v in total_labels.values() if v == SAFE)
    result["local_total_mine"] = sum(1 for v in total_labels.values() if v == MINE)
    result["local_total_unknown"] = sum(1 for v in total_labels.values()
                                        if v == UNKNOWN_LABEL)
    result["local_total_contradiction"] = total_contra

    unknown_count = len(board.unknown_cells())
    if unknown_count <= ENUM_UNKNOWN_LIMIT:
        enum = enumerate_models(board, max_models=20000, time_budget_s=20.0)
        result["enum_status"] = enum.status
        result["enum_models"] = enum.model_count
        result["enum_nodes"] = enum.nodes
        result["enum_time_ms"] = round(enum.time_s * 1000.0, 3)
        result["enum_safe"] = sum(1 for v in enum.labels.values() if v == SAFE)
        result["enum_mine"] = sum(1 for v in enum.labels.values() if v == MINE)
        result["enum_unknown"] = sum(1 for v in enum.labels.values()
                                     if v == UNKNOWN_LABEL)
        problems = []
        if report.status not in ("SAT", "UNSAT") or enum.status not in ("SAT", "UNSAT"):
            result["enum_agree"] = None
        else:
            if report.status != enum.status:
                problems.append("DPLL trả %s, duyệt đủ trả %s"
                                % (report.status, enum.status))
            if enum.status == "SAT":
                for cell in board.unknown_cells():
                    got = report.labels.get(cell, UNKNOWN_LABEL)
                    want = enum.labels.get(cell, UNKNOWN_LABEL)
                    if got != want:
                        problems.append("%s: DPLL nói %s, duyệt đủ nói %s"
                                        % (cell, got, want))
            result["enum_agree"] = not problems
        result["enum_problems"] = problems
    else:
        result["enum_status"] = "BỎ_QUA"
        result["enum_agree"] = None
        result["enum_problems"] = []

    truth_problems = _truth_check(board, report.labels, truth)
    result["truth_available"] = truth is not None
    result["truth_problems"] = truth_problems
    result["truth_sound"] = (
        not truth_problems if report.status in ("SAT", "UNSAT") else None
    )

    if truth is not None:
        errors = check_mine_layout(board, truth)
        result["truth_valid"] = not errors
        result["truth_errors"] = errors
    else:
        result["truth_valid"] = None
        result["truth_errors"] = []

    return result


def _read_note(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh).get("note", "")
    except (OSError, json.JSONDecodeError):
        return ""


def run_all(case_dir: str = DEFAULT_CASE_DIR,
            truth_dir: str = DEFAULT_TRUTH_DIR,
            time_budget_s: float = 15.0) -> List[Dict[str, object]]:
    cases = load_cases(case_dir, truth_dir)
    results = []
    for case in cases:
        results.append(run_case(case, time_budget_s=time_budget_s))
    return results


CSV_FIELDS = [
    "case", "rows", "cols", "unknown_cells", "flags", "total_mines", "status",
    "n_vars", "n_clauses", "clauses_from_clues", "clauses_from_units",
    "clauses_from_total", "sat_calls", "decisions", "propagations",
    "backtracks", "conflicts", "nodes", "max_depth", "time_ms", "peak_ram_mb",
    "safe", "mine", "unknown", "local_safe", "local_mine", "local_unknown",
    "local_total_safe", "local_total_mine", "enum_status", "enum_models",
    "enum_safe", "enum_mine", "enum_unknown", "enum_agree", "truth_sound",
]


def _csv_row(result: Dict[str, object]) -> Dict[str, object]:
    row = {}
    for field in CSV_FIELDS:
        value = result.get(field, "")
        if field == "time_ms" and "time_s" in result:
            value = round(float(result["time_s"]) * 1000.0, 3)
        if isinstance(value, bool):
            value = "có" if value else "không"
        if value is None:
            value = ""
        row[field] = value
    return row


def write_outputs(results: List[Dict[str, object]],
                  out_dir: str = DEFAULT_OUT_DIR) -> Dict[str, str]:
    os.makedirs(out_dir, exist_ok=True)
    written = {}

    json_path = os.path.join(out_dir, "results.json")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    written["json"] = json_path

    csv_path = os.path.join(out_dir, "results.csv")
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for result in results:
            writer.writerow(_csv_row(result))
    written["csv"] = csv_path

    summary_path = os.path.join(out_dir, "summary.md")
    with open(summary_path, "w", encoding="utf-8") as fh:
        fh.write(render_summary(results))
    written["summary"] = summary_path

    return written


def render_summary(results: List[Dict[str, object]]) -> str:
    lines = []
    lines.append("# Tổng hợp kết quả thực nghiệm")
    lines.append("")
    lines.append("Sinh bởi `tools/run_experiments.py`. Mọi thời gian tính bằng "
                 "mili giây, bộ nhớ đỉnh đo bằng tracemalloc.")
    lines.append("")
    lines.append("## Bảng 1. Kết quả DPLL trên từng bảng")
    lines.append("")
    lines.append("| Bảng | Kích thước | Ô chưa biết | Tổng mìn | Mệnh đề | "
                 "SAT calls | Quyết định | Lan truyền | Quay lui | SAFE | MINE | "
                 "Chưa rõ | Thời gian | Bộ nhớ đỉnh |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in results:
        total = r.get("total_mines")
        total_text = "không" if total is None else str(total)
        lines.append("| %s | %dx%d | %d | %s | %d | %d | %d | %d | %d | %d | %d | "
                     "%d | %.2f ms | %.3f MB |" % (
                         r["case"], r["rows"], r["cols"], r["unknown_cells"],
                         total_text, r["n_clauses"], r["sat_calls"],
                         r["decisions"], r["propagations"], r["backtracks"],
                         r["safe"], r["mine"], r["unknown"],
                         float(r["time_s"]) * 1000.0,
                         float(r["peak_ram_mb"])))
    lines.append("")
    lines.append("## Bảng 2. So sánh DPLL với hai baseline")
    lines.append("")
    lines.append("| Bảng | Trạng thái | DPLL SAFE | DPLL MINE | DPLL chưa rõ | "
                 "Luật cục bộ SAFE | Luật cục bộ MINE | Luật cục bộ chưa rõ | "
                 "Duyệt đủ SAFE | Duyệt đủ MINE | Duyệt đủ chưa rõ | Số mô hình |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in results:
        lines.append("| %s | %s | %d | %d | %d | %d | %d | %d | %s | %s | %s | %s |"
                     % (r["case"], r["status"], r["safe"], r["mine"],
                        r["unknown"], r["local_safe"], r["local_mine"],
                        r["local_unknown"],
                        r.get("enum_safe", "-"), r.get("enum_mine", "-"),
                        r.get("enum_unknown", "-"), r.get("enum_models", "-")))
    lines.append("")
    lines.append("## Bảng 3. Kiểm chứng")
    lines.append("")
    lines.append("| Bảng | Khớp với duyệt đủ | Khớp vị trí mìn thật | Ghi chú |")
    lines.append("|---|---|---|---|")
    for r in results:
        agree = r.get("enum_agree")
        agree_text = "bỏ qua" if agree is None else ("có" if agree else "KHÔNG")
        sound = r.get("truth_sound")
        sound_text = "không có tệp" if not r.get("truth_available") else (
            "có" if sound else "KHÔNG")
        note = r.get("reason", "") or r.get("case_note", "")
        lines.append("| %s | %s | %s | %s |" % (r["case"], agree_text,
                                                sound_text, note))
    lines.append("")
    return "\n".join(lines)


def totals(results: List[Dict[str, object]]) -> Dict[str, float]:
    return {
        "cases": len(results),
        "sat_calls": sum(r.get("sat_calls", 0) for r in results),
        "decisions": sum(r.get("decisions", 0) for r in results),
        "propagations": sum(r.get("propagations", 0) for r in results),
        "clauses": sum(r.get("n_clauses", 0) for r in results),
        "time_s": sum(float(r.get("time_s", 0.0)) for r in results),
        "safe": sum(r.get("safe", 0) for r in results),
        "mine": sum(r.get("mine", 0) for r in results),
        "unknown": sum(r.get("unknown", 0) for r in results),
        "local_safe": sum(r.get("local_safe", 0) for r in results),
        "local_mine": sum(r.get("local_mine", 0) for r in results),
    }
