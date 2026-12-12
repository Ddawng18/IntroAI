# -*- coding: utf-8 -*-
"""DPLL tự hiện thực cho CNF.

Thuật toán bám theo mô tả chuẩn của Davis, Logemann và Loveland:
    1. lan truyền đơn vị tới khi hết mệnh đề đơn vị,
    2. gán literal thuần,
    3. nếu còn mệnh đề thì chọn một biến và thử đúng rồi thử sai,
    4. quay lui khi một nhánh đóng.

Lan truyền đơn vị được cài bằng danh sách xuất hiện và hai bộ đếm cho mỗi
mệnh đề là số literal chưa gán và số literal đã đúng. Nhờ vậy mỗi lần gán chỉ
phải xét những mệnh đề có chứa literal vừa gán, không quét lại toàn bộ CNF.
Đây vẫn là DPLL cơ bản, không có học mệnh đề và không có nhảy lui không tuần tự.

Kết quả trả về gồm trạng thái, mô hình, số đo và vết chạy để phát lại.
"""

from collections import deque
from dataclasses import dataclass, field
import time
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

Clause = Tuple[int, ...]

SAT = "SAT"
UNSAT = "UNSAT"


class DPLLTimeout(Exception):
    """Bộ giải vượt ngưỡng thời gian hoặc số nút cho phép.

    Ném ngoại lệ thay vì trả UNSAT để không bao giờ báo sai là vô nghiệm.
    """


@dataclass
class SolverStats:
    """Các bộ đếm dùng cho báo cáo thực nghiệm."""

    decisions: int = 0
    propagations: int = 0
    pure_literals: int = 0
    backtracks: int = 0
    conflicts: int = 0
    nodes: int = 0
    max_depth: int = 0
    clause_checks: int = 0

    def merge(self, other: "SolverStats") -> None:
        self.decisions += other.decisions
        self.propagations += other.propagations
        self.pure_literals += other.pure_literals
        self.backtracks += other.backtracks
        self.conflicts += other.conflicts
        self.nodes += other.nodes
        self.max_depth = max(self.max_depth, other.max_depth)
        self.clause_checks += other.clause_checks

    def as_dict(self) -> Dict[str, int]:
        return {
            "decisions": self.decisions,
            "propagations": self.propagations,
            "pure_literals": self.pure_literals,
            "backtracks": self.backtracks,
            "conflicts": self.conflicts,
            "nodes": self.nodes,
            "max_depth": self.max_depth,
            "clause_checks": self.clause_checks,
        }


@dataclass
class SolveResult:
    status: str
    assignment: Dict[int, bool] = field(default_factory=dict)
    stats: SolverStats = field(default_factory=SolverStats)
    trace: List[Dict[str, object]] = field(default_factory=list)
    reason: str = ""

    @property
    def is_sat(self) -> bool:
        return self.status == SAT


def clause_satisfied(clause: Sequence[int], assignment: Dict[int, bool]) -> bool:
    for lit in clause:
        val = assignment.get(abs(lit))
        if val is not None and val == (lit > 0):
            return True
    return False


def formula_satisfied(clauses: Iterable[Clause], assignment: Dict[int, bool]) -> bool:
    return all(clause_satisfied(c, assignment) for c in clauses)


def _normalise(clauses: Sequence[Sequence[int]]) -> List[Clause]:
    """Gộp literal trùng, bỏ mệnh đề hằng đúng, giữ mệnh đề rỗng."""
    out: List[Clause] = []
    for clause in clauses:
        seen = set()
        literals: List[int] = []
        tautology = False
        for lit in clause:
            if lit == 0:
                raise ValueError("Literal 0 không hợp lệ.")
            if -lit in seen:
                tautology = True
                break
            if lit in seen:
                continue
            seen.add(lit)
            literals.append(lit)
        if tautology:
            continue
        out.append(tuple(literals))
    return out


class DPLLSolver:
    """Bộ giải DPLL đơn giản, không dùng thư viện SAT bên ngoài."""

    def __init__(self, clauses: Sequence[Sequence[int]], nvars: int,
                 trace_limit: int = 400) -> None:
        self.clauses: List[Clause] = _normalise(clauses)
        self.nvars = nvars
        self.trace_limit = trace_limit
        self.n_clauses = len(self.clauses)
        self.has_empty_clause = any(len(c) == 0 for c in self.clauses)

        self.occ: Dict[int, List[int]] = {}
        for index, clause in enumerate(self.clauses):
            for lit in clause:
                self.occ.setdefault(lit, []).append(index)

        self.unassigned: List[int] = []
        self.true_count: List[int] = []
        self.assignment: Dict[int, bool] = {}
        self.queue: deque = deque()
        self.satisfied = 0
        self.stats = SolverStats()
        self.trace: Optional[List[Dict[str, object]]] = None

    # ------------------------------------------------------------------
    def solve(self, assumptions: Sequence[int] = (),
              record_trace: bool = False,
              max_nodes: Optional[int] = None,
              max_seconds: Optional[float] = None) -> SolveResult:
        self.unassigned = [len(c) for c in self.clauses]
        self.true_count = [0] * self.n_clauses
        self.assignment = {}
        self.queue = deque()
        self.satisfied = 0
        self.stats = SolverStats()
        self.trace = [] if record_trace else None
        self.max_nodes = max_nodes
        self.deadline = (time.perf_counter() + max_seconds
                         if max_seconds is not None else None)
        self.checks = 0

        if self.has_empty_clause:
            self.stats.conflicts += 1
            return SolveResult(UNSAT, {}, self.stats, self.trace or [],
                               "CNF chứa mệnh đề rỗng")

        # Nạp các mệnh đề đơn vị ban đầu và giả thiết của truy vấn.
        for clause in self.clauses:
            if len(clause) == 1:
                self.queue.append(clause[0])
        for lit in assumptions:
            self._log("assumption", abs(lit), lit > 0, 0, "giả thiết truy vấn")
            self.queue.append(lit)

        self.stats.nodes += 1
        if self._search(0):
            model = self._complete()
            return SolveResult(SAT, model, self.stats, self.trace or [], "")
        return SolveResult(UNSAT, {}, self.stats, self.trace or [],
                           "mọi nhánh tìm kiếm đều đóng")

    # ------------------------------------------------------------------
    def _search(self, depth: int) -> bool:
        self.stats.max_depth = max(self.stats.max_depth, depth)
        self._check_budget()
        while True:
            if not self._propagate(depth):
                return False
            if self.satisfied == self.n_clauses:
                self._log("sat", None, None, depth, "mọi mệnh đề đã đúng")
                return True
            pure = self._pick_pure()
            if not pure:
                break
            for lit in pure:
                self.stats.pure_literals += 1
                self._log("pure", abs(lit), lit > 0, depth, "literal thuần")
                self.queue.append(lit)

        lit = self._pick_branch()
        if lit is None:
            # Không còn literal chưa gán mà vẫn còn mệnh đề chưa đúng là vô lý,
            # nhưng trả về thất bại cho an toàn.
            return False

        self.stats.decisions += 1
        self.stats.nodes += 1
        self._log("branch", abs(lit), True, depth, "chọn biến để rẽ nhánh")

        for value in (True, False):
            snapshot = self._snapshot()
            self._log("try", abs(lit), value, depth, "thử một giá trị")
            self.queue.append(abs(lit) if value else -abs(lit))
            if self._search(depth + 1):
                return True
            self.stats.backtracks += 1
            self._log("backtrack", abs(lit), value, depth, "nhánh đóng, quay lui")
            self._restore(snapshot)
        return False

    # ------------------------------------------------------------------
    def _propagate(self, depth: int) -> bool:
        while self.queue:
            lit = self.queue.popleft()
            var, value = abs(lit), lit > 0
            current = self.assignment.get(var)
            if current is not None:
                if current != value:
                    self.stats.conflicts += 1
                    self._log("conflict", var, value, depth,
                              "một biến nhận hai giá trị")
                    return False
                continue
            self.assignment[var] = value
            self.stats.propagations += 1
            self._log("unit", var, value, depth, "lan truyền đơn vị")

            for index in self.occ.get(lit, ()):
                self.true_count[index] += 1
                if self.true_count[index] == 1:
                    self.satisfied += 1

            for index in self.occ.get(-lit, ()):
                self.unassigned[index] -= 1
                if self.true_count[index]:
                    continue
                if self.unassigned[index] == 0:
                    self.stats.conflicts += 1
                    self._log("conflict", var, value, depth, "mệnh đề thành rỗng")
                    return False
                if self.unassigned[index] == 1:
                    for other in self.clauses[index]:
                        if abs(other) not in self.assignment:
                            self.queue.append(other)
                            break
        return True

    # ------------------------------------------------------------------
    def _pick_pure(self) -> List[int]:
        """Gom mọi literal thuần trong công thức hiện tại.

        Gán tất cả cùng lúc rồi mới lan truyền, nhờ vậy mỗi nút tìm kiếm chỉ
        phải quét CNF vài lần thay vì quét lại sau từng literal.
        """
        pos = set()
        neg = set()
        for index, clause in enumerate(self.clauses):
            if self.true_count[index]:
                continue
            for lit in clause:
                if abs(lit) in self.assignment:
                    continue
                if lit > 0:
                    pos.add(lit)
                else:
                    neg.add(-lit)
        pure: List[int] = []
        for lit in pos - neg:
            pure.append(lit)
        for var in neg - pos:
            pure.append(-var)
        return pure

    def _pick_branch(self) -> Optional[int]:
        """Chọn literal xuất hiện nhiều nhất trong các mệnh đề chưa đúng.

        Đây là bản đơn giản của ý tưởng đếm số lần xuất hiện, đủ tốt cho bảng
        tới 10x10 và giữ thuật toán ở mức cơ bản.
        """
        counts: Dict[int, int] = {}
        for index, clause in enumerate(self.clauses):
            if self.true_count[index]:
                continue
            for lit in clause:
                if abs(lit) in self.assignment:
                    continue
                counts[lit] = counts.get(lit, 0) + 1
        best_lit = None
        best_score = -1
        for lit, cnt in counts.items():
            score = cnt * 2 + (1 if lit > 0 else 0)
            if score > best_score:
                best_score = score
                best_lit = lit
        return best_lit

    # ------------------------------------------------------------------
    def _check_budget(self) -> None:
        self.checks += 1
        if self.max_nodes is not None and self.stats.nodes > self.max_nodes:
            raise DPLLTimeout("vượt %d nút" % self.max_nodes)
        if self.deadline is not None and (self.checks % 64) == 0:
            if time.perf_counter() > self.deadline:
                raise DPLLTimeout("vượt thời gian cho phép")

    def _snapshot(self):
        return (self.unassigned[:], self.true_count[:], self.satisfied,
                dict(self.assignment))

    def _restore(self, snapshot) -> None:
        unassigned, true_count, satisfied, assignment = snapshot
        self.unassigned = unassigned
        self.true_count = true_count
        self.satisfied = satisfied
        self.assignment = assignment
        self.queue.clear()

    def _complete(self) -> Dict[int, bool]:
        model = dict(self.assignment)
        for var in range(1, self.nvars + 1):
            model.setdefault(var, False)
        return model

    def _log(self, kind: str, var: Optional[int], value: Optional[bool],
             depth: int, detail: str) -> None:
        if self.trace is None or len(self.trace) >= self.trace_limit:
            return
        self.trace.append({"type": kind, "var": var, "value": value,
                           "depth": depth, "detail": detail})

    # ------------------------------------------------------------------
    def check_model(self, model: Dict[int, bool]) -> bool:
        """Kiểm chứng mô hình trên chính CNF đã nạp."""
        return formula_satisfied(self.clauses, model)


def dpll_satisfiable(clauses: Sequence[Sequence[int]], nvars: int,
                     assumptions: Sequence[int] = ()) -> SolveResult:
    """Hàm tiện dụng: giải một CNF, không ghi vết."""
    return DPLLSolver(clauses, nvars).solve(assumptions, record_trace=False)
