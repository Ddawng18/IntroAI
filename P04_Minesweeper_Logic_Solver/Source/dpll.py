"""DPLL SAT solver tự hiện thực: unit propagation, pure literal, branch & backtrack.

Bám theo mã giả DPLL cổ điển (Davis–Logemann–Loveland):

    function DPLL(Φ)
        while có mệnh đề đơn vị {l} trong Φ: Φ ← unit-propagate(l, Φ)
        while có literal l thuần trong Φ:    Φ ← pure-literal-assign(l, Φ)
        if Φ rỗng: return true
        if Φ chứa mệnh đề rỗng: return false
        l ← choose-literal(Φ)
        return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l})

Ghi chú hiện thực: thay vì tạo CNF mới sau mỗi bước, ta gán biến trên một mảng
giá trị (tương đương ngữ nghĩa, rẻ hơn nhiều về bộ nhớ) và dùng **bộ đếm**
thay cho việc quét lại toàn bộ mệnh đề:

    n_true[ci]        số literal đúng trong mệnh đề ci
    n_unassigned[ci]  số literal chưa gán trong mệnh đề ci
    occ[lit]          các mệnh đề chứa literal lit        (lan truyền đơn vị)
    occ_unsat[lit]    số mệnh đề *chưa thoả* chứa lit     (phát hiện literal thuần)
    unsat            tập chỉ số mệnh đề chưa thoả

Mỗi phép gán chỉ tốn O(số lần xuất hiện của literal) thay vì O(số mệnh đề).
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Iterable, Sequence

from .cnf import is_model

SAT = "SAT"
UNSAT = "UNSAT"
TIMEOUT = "TIMEOUT"


class _Timeout(Exception):
    """Ném ra khi vượt ngân sách thời gian hoặc số nút."""


@dataclass
class SolverOptions:
    """Tuỳ chọn của solver."""

    use_pure_literal: bool = True
    heuristic: str = "static"         # "static" | "first" | "jw" | "dlis"
    max_nodes: int = 5_000_000        # ngân sách nút (chống treo)
    max_seconds: float = 20.0         # ngân sách thời gian
    trace_limit: int = 400            # số bước trace tối đa (cho demo)
    branch_limit: int | None = None   # số biến "chính" (ô bàn); biến phụ xếp sau


@dataclass
class SolveResult:
    """Kết quả một lần gọi solve()."""

    status: str
    model: dict[int, bool] | None = None
    stats: dict[str, int] = field(default_factory=dict)
    trace: list[dict] = field(default_factory=list)
    elapsed_ms: float = 0.0

    @property
    def satisfiable(self) -> bool:
        return self.status == SAT


class DPLLSolver:
    """Một bộ giải DPLL trên CNF cho trước."""

    def __init__(self, clauses: Iterable[Sequence[int]], num_vars: int,
                 options: SolverOptions | None = None) -> None:
        self.clauses: list[tuple[int, ...]] = [tuple(c) for c in clauses]
        self.num_vars = num_vars
        self.options = options or SolverOptions()

        self._occ: dict[int, list[int]] = {}
        for ci, clause in enumerate(self.clauses):
            for lit in clause:
                self._occ.setdefault(lit, []).append(ci)

        self._clause_len = [len(c) for c in self.clauses]
        self._n_true = [0] * len(self.clauses)
        self._n_unassigned = [len(c) for c in self.clauses]
        self._occ_unsat: dict[int, int] = {}
        for ci, clause in enumerate(self.clauses):
            for lit in clause:
                self._occ_unsat[lit] = self._occ_unsat.get(lit, 0) + 1
        self._unsat: set[int] = set(range(len(self.clauses)))
        self._has_empty = any(len(c) == 0 for c in self.clauses)

        self._val: list[int] = [0] * (num_vars + 1)   # 0 chưa gán, 1 đúng, -1 sai
        self._trail: list[int] = []                   # literal theo thứ tự gán
        self._reason: dict[int, str] = {}
        self._queue: list[int] = []
        self._conflict = False

        self.stats: dict[str, int] = {}
        self._deadline: float | None = None
        self._trace: list[dict] = []
        self._trace_on = False
        self._order: list[int] = list(range(1, num_vars + 1))

    # ------------------------------------------------------------ tiện ích
    def _reset(self) -> None:
        self._val = [0] * (self.num_vars + 1)
        self._trail = []
        self._reason = {}
        self._queue = []
        self._conflict = False
        self._n_true = [0] * len(self.clauses)
        self._n_unassigned = list(self._clause_len)
        self._occ_unsat = {}
        for clause in self.clauses:
            for lit in clause:
                self._occ_unsat[lit] = self._occ_unsat.get(lit, 0) + 1
        self._unsat = set(range(len(self.clauses)))
        self.stats = {
            "nodes": 0, "decisions": 0, "propagations": 0,
            "pure_assignments": 0, "conflicts": 0, "max_depth": 0,
            "clauses_scanned": 0,
        }

    def _lit_true(self, lit: int) -> bool:
        v = self._val[abs(lit)]
        return v != 0 and (v > 0) == (lit > 0)

    def _note(self, kind: str, **data) -> None:
        if self._trace_on and len(self._trace) < self.options.trace_limit:
            data["kind"] = kind
            data["depth"] = self.stats["max_depth"]
            self._trace.append(data)

    # ------------------------------------------------------------- gán/hoàn
    def _assign(self, lit: int, reason: str) -> None:
        var = abs(lit)
        self._val[var] = 1 if lit > 0 else -1
        self._trail.append(lit)
        self._reason[var] = reason

        for ci in self._occ.get(lit, ()):          # mệnh đề chứa lit nay đúng
            self._n_true[ci] += 1
            if self._n_true[ci] == 1:
                self._unsat.discard(ci)
                for l in self.clauses[ci]:
                    self._occ_unsat[l] -= 1

        neg = -lit
        for ci in self._occ.get(neg, ()):          # mệnh đề chứa ¬lit mất một literal
            self._n_unassigned[ci] -= 1
            if self._n_true[ci] == 0:
                if self._n_unassigned[ci] == 0:
                    self._conflict = True
                    self.stats["conflicts"] += 1
                    self._note("conflict", clause=list(self.clauses[ci]))
                    return
                if self._n_unassigned[ci] == 1:
                    for l in self.clauses[ci]:
                        if self._val[abs(l)] == 0:
                            self._queue.append(l)
                            break

    def _undo(self, lit: int) -> None:
        var = abs(lit)
        self._val[var] = 0
        self._reason.pop(var, None)
        for ci in self._occ.get(lit, ()):
            self._n_true[ci] -= 1
            if self._n_true[ci] == 0:
                self._unsat.add(ci)
                for l in self.clauses[ci]:
                    self._occ_unsat[l] += 1
        for ci in self._occ.get(-lit, ()):
            self._n_unassigned[ci] += 1

    def _undo_to(self, mark: int) -> None:
        while len(self._trail) > mark:
            self._undo(self._trail.pop())

    def _mark(self) -> int:
        return len(self._trail)

    # ----------------------------------------------------------- lan truyền
    def _propagate(self) -> bool:
        """Lan truyền đơn vị tới điểm bất động. False nếu gặp mệnh đề rỗng."""
        if self._conflict:            # xung đột đã xảy ra ngay ở phép gán trước
            self._queue.clear()
            return False
        i = 0
        queue = self._queue
        while i < len(queue):
            lit = queue[i]
            i += 1
            if self._val[abs(lit)] != 0:
                continue
            self._assign(lit, "unit")
            self.stats["propagations"] += 1
            if self._conflict:
                queue.clear()
                return False
        queue.clear()
        return True

    def _pure_literal_pass(self) -> int:
        """Gán **tất cả** literal thuần trong một lượt quét.

        Trả về số literal đã gán (0 nếu không còn literal thuần). Quét gộp như
        vậy rẻ hơn nhiều so với quét lại toàn bộ biến sau mỗi lần gán một biến —
        đặc biệt khi có hàng nghìn biến phụ của bộ đếm.
        """
        occ_unsat = self._occ_unsat
        assigned = 0
        for var in range(1, self.num_vars + 1):
            if self._val[var] != 0:
                continue
            pos = occ_unsat.get(var, 0)
            neg = occ_unsat.get(-var, 0)
            if pos and not neg:
                self._assign(var, "pure")
                self.stats["pure_assignments"] += 1
                self._note("pure", lit=var)
                assigned += 1
                if self._conflict:
                    return assigned
            elif neg and not pos:
                self._assign(-var, "pure")
                self.stats["pure_assignments"] += 1
                self._note("pure", lit=-var)
                assigned += 1
                if self._conflict:
                    return assigned
        return assigned

    # ------------------------------------------------------------ rẽ nhánh
    def _build_static_order(self) -> list[int]:
        """Thứ tự biến tĩnh theo điểm Jeroslow–Wang (tính một lần mỗi lần solve).

        Biến "chính" (ô của bàn) đứng trước biến phụ của bộ đếm, nên solver chỉ
        rẽ nhánh trên ô bàn khi còn có thể; biến phụ do lan truyền quyết định.
        """
        score: dict[int, float] = {}
        for clause in self.clauses:
            weight = 2.0 ** (-len(clause))
            for lit in clause:
                var = abs(lit)
                score[var] = score.get(var, 0.0) + weight
        limit = self.options.branch_limit
        primary: list[int] = []
        secondary: list[int] = []
        for var in range(1, self.num_vars + 1):
            (primary if (limit is None or var <= limit) else secondary).append(var)
        key = lambda v: (-score.get(v, 0.0), v)      # noqa: E731
        primary.sort(key=key)
        secondary.sort(key=key)
        return primary + secondary

    def score_literals(self) -> dict[int, float]:
        """Điểm của từng **literal** (không phải biến) trên trạng thái hiện tại.

        ``heuristic='jw'``  → ``w(S_l) = Σ 2^(−|c|)`` trên các mệnh đề chưa thoả
        chứa ``l`` (Jeroslow & Wang 1990, tr.172); ``'dlis'`` → đếm số lần xuất
        hiện. Mệnh đề đã thoả bị bỏ (đúng như tài liệu: dùng độ dài *hiện tại*
        của tập mệnh đề).
        """
        weight_mode = self.options.heuristic != "dlis"
        scores: dict[int, float] = {}
        for ci in self._unsat:
            clause = self.clauses[ci]
            weight = 2.0 ** (-len(clause)) if weight_mode else 1.0
            for lit in clause:
                if self._val[abs(lit)] == 0:
                    scores[lit] = scores.get(lit, 0.0) + weight
        return scores

    @staticmethod
    def _best_literal(scores: dict[int, float]) -> int:
        """argmax theo literal; hoà điểm → chọn biến có chỉ số nhỏ nhất.

        Jeroslow & Wang (tr.172): chọn ``(j, i)`` cực đại trên **mọi cặp
        (biến, cực)**; tài liệu chỉ nói hoà thì lấy chỉ số nhỏ hơn, không nói
        cách phá hoà giữa hai cực — ở đây chọn cực dương (quy ước kỹ thuật).
        """
        best_lit = 0
        best_score = -1.0
        for lit, score in scores.items():
            if score > best_score + 1e-12:
                best_lit, best_score = lit, score
            elif abs(score - best_score) <= 1e-12 and abs(lit) < abs(best_lit):
                best_lit, best_score = lit, score
        return best_lit

    def choose_literal_now(self) -> int:
        """Chọn literal trên công thức gốc (chưa lan truyền) — dùng cho kiểm thử."""
        self._reset()
        return self._choose_literal()

    def _choose_literal(self) -> int:
        """Chọn literal rẽ nhánh theo heuristic đang bật."""
        if not self._unsat:
            return 0
        heuristic = self.options.heuristic
        occ_unsat = self._occ_unsat

        if heuristic == "static":
            for var in self._order:
                if self._val[var] != 0:
                    continue
                pos = occ_unsat.get(var, 0)
                neg = occ_unsat.get(-var, 0)
                if pos or neg:
                    return var if pos >= neg else -var
            return 0

        if heuristic == "first":
            for ci in self._unsat:
                for lit in self.clauses[ci]:
                    if self._val[abs(lit)] == 0:
                        return abs(lit)          # thử cực dương trước
            return 0

        # jw / dlis: chọn theo literal, ưu tiên biến ô bàn nếu còn
        scores = self.score_literals()
        limit = self.options.branch_limit
        if limit is not None:
            primary = {lit: sc for lit, sc in scores.items() if abs(lit) <= limit}
            if primary:
                return self._best_literal(primary)
        return self._best_literal(scores)

    # ---------------------------------------------------------------- giải
    def _dpll(self, depth: int) -> bool:
        self.stats["nodes"] += 1
        if depth > self.stats["max_depth"]:
            self.stats["max_depth"] = depth
        if self._deadline is not None and time.perf_counter() > self._deadline:
            raise _Timeout("hết thời gian")
        if self.stats["nodes"] > self.options.max_nodes:
            raise _Timeout("hết ngân sách nút")

        if not self._propagate():
            return False
        if self.options.use_pure_literal:
            while True:
                assigned = self._pure_literal_pass()
                if not assigned:
                    break
                if self._conflict or not self._propagate():
                    return False

        if not self._unsat:
            return True

        lit = self._choose_literal()
        if lit == 0:                # còn mệnh đề nhưng không còn biến chưa gán
            return False

        for branch in (lit, -lit):
            mark = self._mark()
            self.stats["decisions"] += 1
            self._assign(branch, "decision")
            self._note("decision", lit=branch)
            if not self._conflict and self._propagate() and self._dpll(depth + 1):
                return True
            self._note("backtrack", lit=branch)
            self._conflict = False        # xoá cờ xung đột của nhánh vừa thất bại
            self._undo_to(mark)
        return False

    def solve(self, assumptions: Sequence[int] = (), trace: bool = False) -> SolveResult:
        """Giải CNF (kèm literal giả định). Trả SAT/UNSAT/TIMEOUT."""
        start = time.perf_counter()
        self._reset()
        self._order = self._build_static_order()
        self._trace_on = trace
        self._deadline = (start + self.options.max_seconds
                          if self.options.max_seconds else None)
        try:
            if self._has_empty:
                status = UNSAT
            else:
                for lit in assumptions:
                    if abs(lit) > self.num_vars:
                        raise ValueError(
                            f"Giả định {lit} vượt quá số biến {self.num_vars}.")
                    self._assign(lit, "assumption")
                    if self._conflict:
                        break
                for ci in self._unsat:             # mệnh đề đơn vị ban đầu
                    if self._n_unassigned[ci] == 1 and self._n_true[ci] == 0:
                        for l in self.clauses[ci]:
                            if self._val[abs(l)] == 0:
                                self._queue.append(l)
                                break
                if self._conflict:
                    status = UNSAT
                else:
                    status = SAT if self._dpll(0) else UNSAT
        except _Timeout:
            status = TIMEOUT

        model = None
        if status == SAT:
            model = {v: self._val[v] > 0 for v in range(1, self.num_vars + 1)}
        elapsed = (time.perf_counter() - start) * 1000.0
        result = SolveResult(status=status, model=model, stats=dict(self.stats),
                             trace=list(self._trace) if trace else [],
                             elapsed_ms=elapsed)
        self._trace_on = False
        return result

    # ----------------------------------------------------------- kiểm tra
    def validate_model(self, model: dict[int, bool]) -> bool:
        """Validator độc lập: kiểm tra model thoả mãn mọi mệnh đề."""
        return is_model(self.clauses, model, self.num_vars)
