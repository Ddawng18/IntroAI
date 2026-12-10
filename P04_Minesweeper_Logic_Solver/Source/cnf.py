"""Biểu diễn CNF và các bộ mã hoá ExactlyK.

Quy ước literal: số nguyên có dấu.  ``+v`` = biến ``v`` đúng, ``-v`` = biến
``v`` sai.  Biến đánh số từ 1 (giống DIMACS) để dễ đối chiếu với tài liệu.
"""

from __future__ import annotations

from itertools import combinations
from typing import Iterable, Sequence

Literal = int


class CNF:
    """Tập mệnh đề (clause) trên các biến 1..num_vars."""

    def __init__(self) -> None:
        self.clauses: list[tuple[int, ...]] = []
        self.num_vars: int = 0
        # Thống kê phục vụ báo cáo
        self.stats: dict[str, int] = {
            "exactlyk_subsets": 0,      # số ràng buộc ExactlyK mã hoá bằng liệt kê tập con
            "exactlyk_sequential": 0,   # số ràng buộc ExactlyK mã hoá bằng cardinality tuần tự
            "aux_vars": 0,              # số biến phụ do cardinality tuần tự sinh ra
            "tautologies_dropped": 0,   # số mệnh đề hằng đúng bị bỏ
        }

    # ------------------------------------------------------------------ biến
    def new_var(self) -> int:
        """Cấp một biến mới và trả về chỉ số của nó."""
        self.num_vars += 1
        return self.num_vars

    def reserve_vars(self, count: int) -> None:
        self.num_vars += count

    # --------------------------------------------------------------- mệnh đề
    def add_clause(self, literals: Iterable[int]) -> None:
        """Thêm một mệnh đề; tự loại literal trùng và bỏ mệnh đề hằng đúng."""
        seen: list[int] = []
        seen_set: set[int] = set()
        for lit in literals:
            if lit == 0:
                raise ValueError("Literal 0 không hợp lệ (biến bắt đầu từ 1).")
            if -lit in seen_set:
                self.stats["tautologies_dropped"] += 1
                return  # (l ∨ ¬l ∨ ...) luôn đúng → bỏ
            if lit not in seen_set:
                seen_set.add(lit)
                seen.append(lit)
        self.clauses.append(tuple(seen))

    def add_clauses(self, clauses: Iterable[Iterable[int]]) -> int:
        before = len(self.clauses)
        for clause in clauses:
            self.add_clause(clause)
        return len(self.clauses) - before

    def add_unit(self, literal: int) -> None:
        self.add_clause((literal,))

    # ------------------------------------------------------------------ khác
    def __len__(self) -> int:
        return len(self.clauses)

    def copy(self) -> "CNF":
        other = CNF()
        other.clauses = list(self.clauses)
        other.num_vars = self.num_vars
        other.stats = dict(self.stats)
        return other

    def with_assumptions(self, assumptions: Sequence[int]) -> "CNF":
        """Trả về CNF mới = CNF hiện tại ∧ (các literal giả định)."""
        other = self.copy()
        for lit in assumptions:
            other.add_unit(lit)
        return other

    def literal_count(self) -> int:
        return sum(len(c) for c in self.clauses)

    def to_dimacs(self) -> str:
        lines = [f"p cnf {self.num_vars} {len(self.clauses)}"]
        for clause in self.clauses:
            lines.append(" ".join(str(l) for l in clause) + " 0")
        return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- đánh giá
def clause_satisfied(clause: Sequence[int], assignment: dict[int, bool]) -> bool:
    """Mệnh đề đúng dưới phép gán (biến thiếu coi như chưa gán → không tính)."""
    for lit in clause:
        var = abs(lit)
        if var in assignment:
            if assignment[var] == (lit > 0):
                return True
    return False


def is_model(clauses: Sequence[Sequence[int]], assignment: dict[int, bool],
             num_vars: int | None = None) -> bool:
    """Kiểm tra độc lập: phép gán có thoả mãn *tất cả* mệnh đề không.

    Biến không có trong ``assignment`` được phép (mệnh đề chỉ cần một literal
    đúng); dùng cho validator của solver.
    """
    for clause in clauses:
        ok = False
        for lit in clause:
            var = abs(lit)
            if num_vars is not None and var > num_vars:
                raise ValueError(f"Literal {lit} vượt quá số biến {num_vars}.")
            if var in assignment and assignment[var] == (lit > 0):
                ok = True
                break
        if not ok:
            return False
    return True


def count_models_bruteforce(clauses: Sequence[Sequence[int]], num_vars: int,
                            limit: int | None = None) -> int:
    """Đếm số phép gán thoả mãn bằng vét cạn (dùng cho test, ≤ 20 biến)."""
    total = 0
    for mask in range(1 << num_vars):
        assignment = {v: bool(mask >> (v - 1) & 1) for v in range(1, num_vars + 1)}
        if is_model(clauses, assignment, num_vars):
            total += 1
            if limit is not None and total > limit:
                return total
    return total


# ------------------------------------------------------- ExactlyK: tập con
def _at_least_k_subsets(vars_: Sequence[int], k: int) -> Iterable[tuple[int, ...]]:
    """Ít nhất ``k`` biến đúng = không thể có quá n-1 biến sai."""
    n = len(vars_)
    if k <= 0:
        return
    if k > n:
        yield tuple()
        return
    for subset in combinations(vars_, n - k + 1):
        yield subset


def _at_most_k_subsets(vars_: Sequence[int], k: int) -> Iterable[tuple[int, ...]]:
    """Nhiều nhất ``k`` biến đúng = không thể có quá k biến đúng."""
    n = len(vars_)
    if k >= n:
        return
    if k < 0:
        yield tuple()
        return
    for subset in combinations(vars_, k + 1):
        yield tuple(-v for v in subset)


def add_exactly_k_subsets(cnf: CNF, vars_: Sequence[int], k: int) -> int:
    """ExactlyK bằng liệt kê tập con: C(n, k+1) + C(n, n-k+1) mệnh đề."""
    vars_ = list(vars_)
    n = len(vars_)
    before = len(cnf.clauses)
    cnf.add_clauses(_at_least_k_subsets(vars_, k))
    cnf.add_clauses(_at_most_k_subsets(vars_, k))
    cnf.stats["exactlyk_subsets"] += 1
    assert n >= 0
    return len(cnf.clauses) - before


# ------------------------------------------------- ExactlyK: tuần tự (Sinz)
def _at_most_k_sequential(cnf: CNF, lits: Sequence[int], k: int) -> None:
    """Mã hoá "nhiều nhất k literal đúng" bằng bộ đếm tuần tự.

    Bám đúng clause set ``LT^SEQ_{n,k}`` của Sinz (CP 2005, tr.2): với k>0, n>1
    gồm 2nk + n − 3k − 1 mệnh đề trên (n−1)·k biến phụ ``s[i][j]``
    (``s[i][j]`` = "trong i+1 literal đầu có ít nhất j+1 literal đúng").

    Lưu ý: Sinz chỉ dùng **một chiều** kéo theo (bỏ chiều ngược vì lý do cực
    tính), nên đây là mã hoá mở rộng (extension), không phải định nghĩa.
    """
    n = len(lits)
    if k < 0:
        cnf.add_clause(tuple())
        return
    if k >= n:
        return
    if k == 0:
        for lit in lits:
            cnf.add_clause((-lit,))
        return

    # s[i][j]: đã gặp ít nhất j+1 literal đúng trong lits[0..i]
    s: list[list[int]] = []
    for _ in range(n - 1):
        row = []
        for _ in range(k):
            row.append(cnf.new_var())
            cnf.stats["aux_vars"] += 1
        s.append(row)

    # (1) đầu vào x_1: chỉ có thể nâng tổng lên 1 → s[0][1..k-1] phải sai
    cnf.add_clause((-lits[0], s[0][0]))
    for j in range(1, k):
        cnf.add_clause((-s[0][j],))

    for i in range(1, n - 1):
        # (2) x_i đúng ⇒ digit 1; digit j giữ nguyên nếu s_{i-1} đã có j
        cnf.add_clause((-lits[i], s[i][0]))
        cnf.add_clause((-s[i - 1][0], s[i][0]))
        # (3) x_i đúng và s_{i-1} đã có j-1 ⇒ digit j
        for j in range(1, k):
            cnf.add_clause((-lits[i], -s[i - 1][j - 1], s[i][j]))
        # (4) digit j giữ nguyên
        for j in range(1, k):
            cnf.add_clause((-s[i - 1][j], s[i][j]))
        # (5) x_i không được đẩy digit k vượt ngưỡng
        cnf.add_clause((-lits[i], -s[i - 1][k - 1]))

    # mệnh đề cuối cho x_n
    cnf.add_clause((-lits[n - 1], -s[n - 2][k - 1]))


def add_exactly_k_sequential(cnf: CNF, vars_: Sequence[int], k: int) -> int:
    """ExactlyK = at_most_k(x) ∧ at_most_(n-k)(¬x), dùng bộ đếm tuần tự."""
    vars_ = list(vars_)
    n = len(vars_)
    before = len(cnf.clauses)
    _at_most_k_sequential(cnf, vars_, k)
    _at_most_k_sequential(cnf, [-v for v in vars_], n - k)
    cnf.stats["exactlyk_sequential"] += 1
    return len(cnf.clauses) - before


def add_exactly_k(cnf: CNF, vars_: Sequence[int], k: int,
                  mode: str = "auto", small_limit: int = 8) -> int:
    """Thêm ràng buộc ExactlyK, chọn cách mã hoá theo kích thước.

    ``mode``: ``"subsets"`` | ``"sequential"`` | ``"auto"``.
    Theo đặc tả: liệt kê tập con cho tập nhỏ (tối đa 8 lân cận), cardinality
    tuần tự cho tập lớn (ví dụ ràng buộc tổng số mìn T).
    """
    vars_ = list(vars_)
    n = len(vars_)
    if k < 0 or k > n:
        cnf.add_clause(tuple())  # ràng buộc bất khả thi → CNF mâu thuẫn
        return 1
    if mode == "auto":
        mode = "subsets" if n <= small_limit else "sequential"
    if mode == "subsets":
        return add_exactly_k_subsets(cnf, vars_, k)
    if mode == "sequential":
        return add_exactly_k_sequential(cnf, vars_, k)
    raise ValueError(f"mode không hợp lệ: {mode}")
