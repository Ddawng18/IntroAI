# -*- coding: utf-8 -*-
"""Dựng cơ sở tri thức mệnh đề cho một bảng Minesweeper.

Cách mã hoá, bám theo đề bài:
    1. Mỗi ô (r,c) có biến M_r_c, đúng khi ô đó có mìn.
    2. Ô đã mở thêm mệnh đề đơn vị ¬M_r_c. Ô cắm cờ thêm mệnh đề đơn vị M_r_c.
    3. Ô đã mở có số k thêm ràng buộc ExactlyK trên các ô kề chưa biết, với
       số mìn còn phải tìm là k trừ số cờ kề. Các ô đã mở kề đã bị ép sai bởi
       mệnh đề đơn vị nên rút chúng ra khỏi ràng buộc là phép thay thế bảo
       toàn tính thoả được, không phải một luật mới.
    4. Nếu biết tổng số mìn T, thêm ràng buộc đúng T - số cờ mìn trên các ô
       chưa biết, mã hoá bằng bộ đếm tuần tự.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .board import Board, Cell, DIGITS, FLAG
from .cnf import CNF, exactly_k_sequential, exactly_k_subsets

SAFE = "SAFE"
MINE = "MINE"
UNKNOWN_LABEL = "UNKNOWN"


@dataclass
class KnowledgeBase:
    """KB của một bảng cùng các số đo kích thước."""

    board: Board
    cnf: CNF
    var_of: Dict[Cell, int]
    clauses_from_clues: int = 0
    clauses_from_units: int = 0
    clauses_from_total: int = 0
    has_total_constraint: bool = False
    total_remaining: Optional[int] = None
    contradiction: bool = False
    contradiction_reason: Optional[str] = None
    clue_clause_counts: Dict[Cell, int] = field(default_factory=dict)

    # ------------------------------------------------------------------
    def var(self, r: int, c: int) -> int:
        return self.var_of[(r, c)]

    def literal(self, r: int, c: int, is_mine: bool) -> int:
        v = self.var(r, c)
        return v if is_mine else -v

    def assumption(self, r: int, c: int, is_mine: bool) -> List[int]:
        return [self.literal(r, c, is_mine)]

    @property
    def n_vars(self) -> int:
        return self.cnf.nvars

    @property
    def n_clauses(self) -> int:
        return self.cnf.n_clauses()

    # ------------------------------------------------------------------
    def constrained_vars(self) -> set:
        """Các biến có xuất hiện trong ít nhất một mệnh đề của KB."""
        seen = set()
        for clause in self.cnf.clauses:
            for lit in clause:
                seen.add(abs(lit))
        return seen

    def summary(self) -> str:
        parts = ["%d biến" % self.n_vars, "%d mệnh đề" % self.n_clauses]
        if self.has_total_constraint:
            parts.append("có ràng buộc tổng mìn")
        if self.contradiction:
            parts.append("mâu thuẫn ngay khi dựng KB")
        return ", ".join(parts)


def build_knowledge_base(board: Board) -> KnowledgeBase:
    """Dựng KB đầy đủ từ bảng quan sát."""
    cnf = CNF()
    var_of: Dict[Cell, int] = {}
    for r in range(board.rows):
        for c in range(board.cols):
            var_of[(r, c)] = cnf.new_var("M_%d_%d" % (r, c))

    kb = KnowledgeBase(board=board, cnf=cnf, var_of=var_of)

    # 1. Sự kiện về các ô đã biết.
    for r in range(board.rows):
        for c in range(board.cols):
            ch = board.cells[r][c]
            if ch in DIGITS:
                cnf.add_unit(-var_of[(r, c)])
                kb.clauses_from_units += 1
            elif ch == FLAG:
                cnf.add_unit(var_of[(r, c)])
                kb.clauses_from_units += 1

    # 2. Ràng buộc đếm quanh từng ô đã mở.
    for r in range(board.rows):
        for c in range(board.cols):
            if board.cells[r][c] not in DIGITS:
                continue
            k = int(board.cells[r][c])
            unknown = board.unknown_neighbors(r, c)
            flags = board.flag_neighbors(r, c)
            need = k - len(flags)
            if need < 0:
                kb.contradiction = True
                kb.contradiction_reason = (
                    "Ô (%d,%d) ghi %d nhưng có %d cờ kề." % (r, c, k, len(flags)))
                cnf.add_contradiction()
                kb.clue_clause_counts[(r, c)] = 1
                kb.clauses_from_clues += 1
                continue
            if need > len(unknown):
                kb.contradiction = True
                kb.contradiction_reason = (
                    "Ô (%d,%d) cần %d mìn nhưng chỉ còn %d ô chưa biết kề."
                    % (r, c, need, len(unknown)))
                cnf.add_contradiction()
                kb.clue_clause_counts[(r, c)] = 1
                kb.clauses_from_clues += 1
                continue
            lits = [var_of[p] for p in unknown]
            added = exactly_k_subsets(cnf, lits, need)
            kb.clue_clause_counts[(r, c)] = added
            kb.clauses_from_clues += added

    # 3. Ràng buộc tổng số mìn, tuỳ chọn.
    if board.total_mines is not None:
        flags = len(board.flagged_cells())
        unknown = board.unknown_cells()
        remaining = board.total_mines - flags
        kb.total_remaining = remaining
        if remaining < 0:
            kb.contradiction = True
            kb.contradiction_reason = (
                "Tổng mìn bằng %d nhưng đã có %d cờ." % (board.total_mines, flags))
            cnf.add_contradiction()
            kb.clauses_from_total += 1
        elif remaining > len(unknown):
            kb.contradiction = True
            kb.contradiction_reason = (
                "Còn %d mìn nhưng chỉ có %d ô chưa biết." % (remaining, len(unknown)))
            cnf.add_contradiction()
            kb.clauses_from_total += 1
        elif remaining == 0:
            for p in unknown:
                cnf.add_unit(-var_of[p])
            kb.clauses_from_total = len(unknown)
            kb.has_total_constraint = True
        elif remaining == len(unknown):
            for p in unknown:
                cnf.add_unit(var_of[p])
            kb.clauses_from_total = len(unknown)
            kb.has_total_constraint = True
        else:
            lits = [var_of[p] for p in unknown]
            added = exactly_k_sequential(cnf, lits, remaining, prefix="T")
            kb.clauses_from_total = added
            kb.has_total_constraint = True

    return kb
