# -*- coding: utf-8 -*-
"""Suy diễn an toàn cho từng ô bằng hai lần gọi SAT.

Với ô chưa biết x, đặt Q1 = KB ∧ M_x và Q2 = KB ∧ ¬M_x.
    * Q1 vô nghiệm  => mọi mô hình của KB đều có ¬M_x, nên x an toàn.
    * Q2 vô nghiệm  => mọi mô hình của KB đều có M_x, nên x chắc chắn có mìn.
    * cả hai đều đạt => chưa kết luận được, giữ UNKNOWN.
    * cả hai đều vô nghiệm => bản thân KB đã vô nghiệm.

Không bao giờ lấy một mô hình bất kỳ rồi đọc giá trị của ô đó ra làm kết luận.
"""

from dataclasses import dataclass, field
import time
from typing import Dict, List, Optional

from .board import Board, Cell
from .dpll import (DPLLSolver, DPLLTimeout, SAT, SolverStats, UNSAT,
                   formula_satisfied)
from .knowledge import (KnowledgeBase, MINE, SAFE, UNKNOWN_LABEL,
                        build_knowledge_base)
from .metrics import measure
from .validator import check_mine_layout

STATUS_SAT = "SAT"
STATUS_UNSAT = "UNSAT"
STATUS_TIMEOUT = "TIMEOUT"
STATUS_INVALID = "INVALID"

MAX_NODES = 400000


def _left(deadline: float) -> float:
    return max(0.001, deadline - time.perf_counter())


def _timeout_report(report: "SolveReport", unknown: List[Cell],
                    budget: float) -> "SolveReport":
    report.status = STATUS_TIMEOUT
    report.reason = ("Vượt ngân sách thời gian %.2f giây, dừng trước khi kết "
                     "luận để không trả lời sai." % budget)
    report.labels = {cell: UNKNOWN_LABEL for cell in unknown}
    report.verdicts = []
    return report


@dataclass
class CellVerdict:
    """Kết luận cho một ô chưa biết, kèm chứng cứ."""

    cell: Cell
    label: str
    mine_query: str
    safe_query: str
    evidence: str

    def as_dict(self) -> Dict[str, object]:
        return {
            "cell": [self.cell[0], self.cell[1]],
            "label": self.label,
            "mine_query": self.mine_query,
            "safe_query": self.safe_query,
            "evidence": self.evidence,
        }


@dataclass
class SolveReport:
    """Toàn bộ kết quả của một bảng."""

    board: Board
    status: str
    labels: Dict[Cell, str] = field(default_factory=dict)
    verdicts: List[CellVerdict] = field(default_factory=list)
    reason: str = ""
    n_vars: int = 0
    n_clauses: int = 0
    n_clauses_from_clues: int = 0
    n_clauses_from_units: int = 0
    n_clauses_from_total: int = 0
    has_total_constraint: bool = False
    sat_calls: int = 0
    stats: SolverStats = field(default_factory=SolverStats)
    time_s: float = 0.0
    peak_ram_mb: float = 0.0
    models_validated: int = 0

    # ------------------------------------------------------------------
    def counts(self) -> Dict[str, int]:
        result = {SAFE: 0, MINE: 0, UNKNOWN_LABEL: 0}
        for label in self.labels.values():
            result[label] = result.get(label, 0) + 1
        return result

    def count_safe(self) -> int:
        return sum(1 for v in self.labels.values() if v == SAFE)

    def count_mine(self) -> int:
        return sum(1 for v in self.labels.values() if v == MINE)

    def count_unknown(self) -> int:
        return sum(1 for v in self.labels.values() if v == UNKNOWN_LABEL)

    def safe_cells(self) -> List[Cell]:
        return [p for p, v in sorted(self.labels.items()) if v == SAFE]

    def mine_cells(self) -> List[Cell]:
        return [p for p, v in sorted(self.labels.items()) if v == MINE]

    def unknown_cells_left(self) -> List[Cell]:
        return [p for p, v in sorted(self.labels.items()) if v == UNKNOWN_LABEL]

    def verdict_of(self, cell: Cell) -> Optional[CellVerdict]:
        for v in self.verdicts:
            if v.cell == cell:
                return v
        return None

    def as_dict(self) -> Dict[str, object]:
        counts = self.counts()
        return {
            "status": self.status,
            "rows": self.board.rows,
            "cols": self.board.cols,
            "unknown_cells": len(self.board.unknown_cells()),
            "flags": len(self.board.flagged_cells()),
            "total_mines": self.board.total_mines,
            "n_vars": self.n_vars,
            "n_clauses": self.n_clauses,
            "clauses_from_clues": self.n_clauses_from_clues,
            "clauses_from_units": self.n_clauses_from_units,
            "clauses_from_total": self.n_clauses_from_total,
            "has_total_constraint": self.has_total_constraint,
            "sat_calls": self.sat_calls,
            "decisions": self.stats.decisions,
            "propagations": self.stats.propagations,
            "pure_literals": self.stats.pure_literals,
            "backtracks": self.stats.backtracks,
            "conflicts": self.stats.conflicts,
            "nodes": self.stats.nodes,
            "max_depth": self.stats.max_depth,
            "time_s": round(self.time_s, 6),
            "peak_ram_mb": round(self.peak_ram_mb, 6),
            "models_validated": self.models_validated,
            "safe": counts[SAFE],
            "mine": counts[MINE],
            "unknown": counts[UNKNOWN_LABEL],
            "reason": self.reason,
            "labels": [[p[0], p[1], v] for p, v in sorted(self.labels.items())],
            "verdicts": [v.as_dict() for v in self.verdicts],
        }


def _model_mines(kb: KnowledgeBase, model: Dict[int, bool]) -> List[Cell]:
    mines = []
    for cell, var in kb.var_of.items():
        if model.get(var, False):
            mines.append(cell)
    return mines


def solve_board(board: Board, time_budget_s: float = 30.0,
                strict: bool = True) -> SolveReport:
    """Giải một bảng và trả về nhãn cho từng ô chưa biết."""
    with measure() as m:
        report = _solve_inner(board, time_budget_s, strict)

    report.time_s = m.seconds
    report.peak_ram_mb = m.peak_ram_mb
    return report


def _solve_inner(board: Board, time_budget_s: float, strict: bool) -> SolveReport:
    kb = build_knowledge_base(board)
    unknown = board.unknown_cells()

    report = SolveReport(board=board, status=STATUS_SAT)
    report.n_vars = kb.n_vars
    report.n_clauses = kb.n_clauses
    report.n_clauses_from_clues = kb.clauses_from_clues
    report.n_clauses_from_units = kb.clauses_from_units
    report.n_clauses_from_total = kb.clauses_from_total
    report.has_total_constraint = kb.has_total_constraint

    if kb.contradiction:
        report.status = STATUS_UNSAT
        report.reason = kb.contradiction_reason or "KB mâu thuẫn."
        report.labels = {cell: UNKNOWN_LABEL for cell in unknown}
        return report

    clauses = kb.cnf.solve_clauses()
    solver = DPLLSolver(clauses, kb.n_vars)
    deadline = time.perf_counter() + time_budget_s
    constrained = kb.constrained_vars()

    try:
        base = solver.solve(max_seconds=_left(deadline), max_nodes=MAX_NODES)
    except DPLLTimeout:
        return _timeout_report(report, unknown, time_budget_s)
    report.sat_calls += 1
    report.stats.merge(base.stats)

    if base.status == UNSAT:
        report.status = STATUS_UNSAT
        report.reason = "KB vô nghiệm, không có cách đặt mìn nào khớp các con số."
        report.labels = {cell: UNKNOWN_LABEL for cell in unknown}
        return report

    _validate_model(board, kb, base.assignment, "KB", strict)
    report.models_validated += 1

    labels: Dict[Cell, str] = {}
    verdicts: List[CellVerdict] = []

    for cell in unknown:
        if time.perf_counter() > deadline:
            return _timeout_report(report, unknown, time_budget_s)

        # Ô có biến không xuất hiện trong mệnh đề nào thì không bị ràng buộc
        # gì: cả hai truy vấn đều đạt, nên kết luận luôn là UNKNOWN và không
        # cần gọi SAT.
        if abs(kb.literal(cell[0], cell[1], True)) not in constrained:
            labels[cell] = UNKNOWN_LABEL
            verdicts.append(CellVerdict(
                cell=cell,
                label=UNKNOWN_LABEL,
                mine_query="không gọi",
                safe_query="không gọi",
                evidence=("Ô (%d,%d) không xuất hiện trong ràng buộc nào nên cả "
                          "hai khả năng đều đạt." % (cell[0], cell[1])),
            ))
            continue

        r, c = cell
        lit_mine = kb.literal(r, c, True)
        lit_safe = kb.literal(r, c, False)

        try:
            q_mine = solver.solve([lit_mine], max_seconds=_left(deadline),
                                  max_nodes=MAX_NODES)
            q_safe = solver.solve([lit_safe], max_seconds=_left(deadline),
                                  max_nodes=MAX_NODES)
        except DPLLTimeout:
            return _timeout_report(report, unknown, time_budget_s)
        report.sat_calls += 2
        report.stats.merge(q_mine.stats)
        report.stats.merge(q_safe.stats)

        mine_possible = q_mine.status == SAT
        safe_possible = q_safe.status == SAT

        if mine_possible and safe_possible:
            label = UNKNOWN_LABEL
        elif mine_possible and not safe_possible:
            label = MINE
        elif safe_possible and not mine_possible:
            label = SAFE
        else:
            report.status = STATUS_UNSAT
            report.reason = ("Mâu thuẫn nội bộ: KB vừa không thể có mìn vừa không "
                             "thể an toàn tại ô (%d,%d)." % (r, c))
            report.labels = {p: UNKNOWN_LABEL for p in unknown}
            return report

        if mine_possible:
            _validate_model(board, kb, q_mine.assignment, "KB∧M", strict)
            report.models_validated += 1
        if safe_possible:
            _validate_model(board, kb, q_safe.assignment, "KB∧¬M", strict)
            report.models_validated += 1

        labels[cell] = label
        verdicts.append(CellVerdict(
            cell=cell,
            label=label,
            mine_query=q_mine.status,
            safe_query=q_safe.status,
            evidence=_evidence_text(label, cell),
        ))

    report.labels = labels
    report.verdicts = verdicts
    return report


def _evidence_text(label: str, cell: Cell) -> str:
    name = "ô (%d,%d)" % cell
    if label == MINE:
        return ("Giả thiết %s sạch làm KB vô nghiệm, nên ô này chắc chắn có mìn."
                % name)
    if label == SAFE:
        return ("Giả thiết %s có mìn làm KB vô nghiệm, nên ô này chắc chắn an toàn."
                % name)
    return ("KB ∧ M đạt và KB ∧ ¬M cũng đạt, nên %s chưa kết luận được."
            % name)


def _validate_model(board: Board, kb: KnowledgeBase,
                    model: Dict[int, bool], tag: str, strict: bool) -> None:
    mines = _model_mines(kb, model)
    errors = check_mine_layout(board, mines)
    if not formula_satisfied(kb.cnf.solve_clauses(), model):
        errors.append("Mô hình không làm đúng toàn bộ mệnh đề của KB.")
    if errors and strict:
        raise RuntimeError("Mô hình %s không hợp lệ: %s" % (tag, "; ".join(errors)))
