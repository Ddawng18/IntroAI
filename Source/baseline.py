# -*- coding: utf-8 -*-
"""Hai phương pháp so sánh với DPLL.

1. Backtracking đầy đủ: duyệt hết cách đặt mìn trên các ô chưa biết, có cắt
   tỉa theo từng con số. Phương pháp này đúng tuyệt đối nhưng chỉ chạy được
   trên bảng nhỏ, nên nó đóng vai trò bộ đối chứng.
2. Luật cục bộ: nếu một con số còn cần 0 mìn thì mọi ô chưa biết quanh nó đều
   an toàn, nếu còn cần đúng bằng số ô chưa biết thì tất cả đều có mìn. Lặp
   tới khi không suy ra thêm được gì.
"""

from dataclasses import dataclass, field
import time
from typing import Dict, List, Optional, Set, Tuple

from .board import Board, Cell
from .dpll import DPLLSolver, DPLLTimeout
from .entailment import STATUS_SAT, STATUS_TIMEOUT, STATUS_UNSAT
from .knowledge import (MINE, SAFE, UNKNOWN_LABEL,
                        build_knowledge_base)

TOO_MANY_MODELS = "TOO_MANY_MODELS"


@dataclass
class EnumerationResult:
    status: str
    labels: Dict[Cell, str] = field(default_factory=dict)
    model_count: int = 0
    nodes: int = 0
    time_s: float = 0.0
    reason: str = ""


def enumerate_models(board: Board, max_models: int = 20000,
                     time_budget_s: float = 20.0) -> EnumerationResult:
    """Duyệt toàn bộ mô hình bằng backtracking có cắt tỉa."""
    started = time.perf_counter()
    unknown = board.unknown_cells()
    index: Dict[Cell, int] = {cell: i for i, cell in enumerate(unknown)}
    n = len(unknown)

    # Ràng buộc của từng ô đã mở, quy về danh sách chỉ số ô chưa biết.
    constraints: List[Tuple[List[int], int]] = []
    for r in range(board.rows):
        for c in range(board.cols):
            if not board.is_opened(r, c):
                continue
            need = board.clue_value(r, c) - len(board.flag_neighbors(r, c))
            idxs = [index[p] for p in board.unknown_neighbors(r, c)]
            constraints.append((idxs, need))

    total_cap: Optional[int] = None
    if board.total_mines is not None:
        total_cap = board.total_mines - len(board.flagged_cells())
        if total_cap < 0 or total_cap > n:
            return EnumerationResult(status=STATUS_UNSAT, model_count=0,
                                     reason="Tổng mìn không khớp số ô chưa biết.")

    for idxs, need in constraints:
        if need < 0 or need > len(idxs):
            return EnumerationResult(status=STATUS_UNSAT, model_count=0,
                                     reason="Một con số đòi nhiều mìn hơn số ô kề.")

    clauses_of_var: List[List[int]] = [[] for _ in range(n)]
    for ci, (idxs, _need) in enumerate(constraints):
        for v in idxs:
            clauses_of_var[v].append(ci)

    count = [0] * len(constraints)          # số mìn đã gán trong từng ràng buộc
    remaining = [len(idxs) for idxs, _ in constraints]
    models: List[Tuple[int, ...]] = []
    nodes = 0
    timed_out = False
    too_many = False

    def backtrack(pos: int, mines_so_far: int, picked: List[int]) -> None:
        nonlocal nodes, timed_out, too_many
        nodes += 1
        if nodes % 2048 == 0 and time.perf_counter() - started > time_budget_s:
            timed_out = True
            return
        if timed_out or too_many:
            return
        if pos == n:
            if total_cap is None or mines_so_far == total_cap:
                models.append(tuple(picked))
                if len(models) > max_models:
                    too_many = True
            return
        if total_cap is not None:
            if mines_so_far > total_cap:
                return
            if mines_so_far + (n - pos) < total_cap:
                return

        for value in (1, 0):
            if value == 1 and total_cap is not None and mines_so_far >= total_cap:
                continue
            ok = True
            for ci in clauses_of_var[pos]:
                if value == 1:
                    if count[ci] + 1 > constraints[ci][1]:
                        ok = False
                        break
                else:
                    if count[ci] + remaining[ci] - 1 < constraints[ci][1]:
                        ok = False
                        break
            if not ok:
                continue

            for ci in clauses_of_var[pos]:
                if value == 1:
                    count[ci] += 1
                remaining[ci] -= 1
            if value == 1:
                picked.append(pos)

            backtrack(pos + 1, mines_so_far + value, picked)

            if value == 1:
                picked.pop()
            for ci in clauses_of_var[pos]:
                if value == 1:
                    count[ci] -= 1
                remaining[ci] += 1
            if timed_out or too_many:
                return

    if n == 0:
        if total_cap is None or total_cap == 0:
            models.append(())
    else:
        backtrack(0, 0, [])

    elapsed = time.perf_counter() - started
    if too_many:
        return EnumerationResult(status=TOO_MANY_MODELS, nodes=nodes,
                                 time_s=elapsed,
                                 reason="Số mô hình vượt ngưỡng %d." % max_models)
    if timed_out:
        return EnumerationResult(status=STATUS_TIMEOUT, nodes=nodes,
                                 time_s=elapsed,
                                 reason="Vượt ngân sách thời gian.")

    labels: Dict[Cell, str] = {}
    if models:
        mine_all = set(unknown)
        for model in models:
            mine_all &= {unknown[i] for i in model}
        safe_all = set(unknown) - set().union(*[{unknown[i] for i in m} for m in models])
        for cell in unknown:
            if cell in mine_all:
                labels[cell] = MINE
            elif cell in safe_all:
                labels[cell] = SAFE
            else:
                labels[cell] = UNKNOWN_LABEL
        status = STATUS_SAT
    else:
        labels = {cell: UNKNOWN_LABEL for cell in unknown}
        status = STATUS_UNSAT

    return EnumerationResult(status=status, labels=labels,
                             model_count=len(models), nodes=nodes,
                             time_s=elapsed)


def _gate_status(board: Board, gate_seconds: float = 10.0) -> str:
    """Trạng thái SAT/UNSAT/TIMEOUT của toàn bộ KB trước khi chạy luật cục bộ.

    Luật cục bộ chỉ là hệ quả đúng khi KB gốc thoả được. Nếu KB vô nghiệm,
    mọi literal đều bị kéo theo, nên tuyệt đối không được dùng luật cục bộ
    để báo SAFE/MINE trên một đầu vào UNSAT.
    """
    kb = build_knowledge_base(board)
    if kb.contradiction:
        return STATUS_UNSAT
    solver = DPLLSolver(kb.cnf.solve_clauses(), kb.n_vars)
    try:
        result = solver.solve(max_seconds=gate_seconds, max_nodes=400000)
    except DPLLTimeout:
        return STATUS_TIMEOUT
    return result.status


def local_rule_labels(board: Board,
                      use_total: bool = False,
                      gate_status: Optional[str] = None,
                      gate_seconds: float = 10.0) -> Tuple[Dict[Cell, str], bool]:
    """Áp luật cục bộ tới điểm bất động, sau khi kiểm tra toàn bộ KB.

    Trả về bảng nhãn và cờ báo mâu thuẫn. Nếu KB gốc UNSAT/TIMEOUT, mọi ô
    chưa biết giữ UNKNOWN và không có kết luận SAFE/MINE nào được đưa ra.
    """
    unknown = set(board.unknown_cells())
    labels: Dict[Cell, str] = {cell: UNKNOWN_LABEL for cell in unknown}
    contradiction = False

    if gate_status is None:
        gate_status = _gate_status(board, gate_seconds)
    if gate_status != STATUS_SAT:
        return labels, gate_status == STATUS_UNSAT

    def known_mines() -> Set[Cell]:
        return set(board.flagged_cells()) | {p for p, v in labels.items() if v == MINE}

    while True:
        changed = False
        for r in range(board.rows):
            for c in range(board.cols):
                if not board.is_opened(r, c):
                    continue
                k = board.clue_value(r, c)
                neigh = board.neighbors(r, c)
                mines_here = sum(1 for p in neigh if p in known_mines())
                undecided = [p for p in neigh
                             if p in unknown and labels.get(p) == UNKNOWN_LABEL]
                need = k - mines_here
                if need < 0:
                    contradiction = True
                elif need > len(undecided):
                    contradiction = True
                elif need == 0:
                    for p in undecided:
                        labels[p] = SAFE
                        changed = True
                elif need == len(undecided):
                    for p in undecided:
                        labels[p] = MINE
                        changed = True
                if contradiction:
                    return labels, True

        if use_total and board.total_mines is not None:
            left = board.total_mines - len(known_mines())
            undecided = [p for p in unknown if labels[p] == UNKNOWN_LABEL]
            if left < 0 or left > len(undecided):
                return labels, True
            if left == 0 and undecided:
                for p in undecided:
                    labels[p] = SAFE
                changed = True
            elif left == len(undecided) and undecided:
                for p in undecided:
                    labels[p] = MINE
                changed = True

        if not changed:
            return labels, False


def local_rule_summary(board: Board, use_total: bool = False,
                       gate_status: Optional[str] = None) -> Dict[str, object]:
    labels, contradiction = local_rule_labels(
        board, use_total=use_total, gate_status=gate_status)
    safe = sum(1 for v in labels.values() if v == SAFE)
    mine = sum(1 for v in labels.values() if v == MINE)
    unknown = sum(1 for v in labels.values() if v == UNKNOWN_LABEL)
    return {
        "labels": labels,
        "contradiction": contradiction,
        "safe": safe,
        "mine": mine,
        "unknown": unknown,
    }
