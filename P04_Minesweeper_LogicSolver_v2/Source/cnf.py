# -*- coding: utf-8 -*-
"""Công thức dạng chuẩn hội (CNF) và các bộ mã hoá ràng buộc đếm.

Mỗi mệnh đề là một bộ literal, literal là số nguyên: biến k dương là M_k,
biến k âm là ¬M_k. Một mệnh đề rỗng là mâu thuẫn.

Hai bộ mã hoá được dùng:
    * liệt kê tập con, chỉ dùng cho ràng buộc ExactlyK quanh một ô đã mở,
      vì số ô kề tối đa là 8;
    * bộ đếm tuần tự của Sinz, dùng cho ràng buộc tổng số mìn vì số biến
      có thể lên tới 900, liệt kê tập con là bất khả thi.
"""

from itertools import combinations
from math import comb
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

Clause = Tuple[int, ...]
Literal = int


class CNF:
    """Tập mệnh đề kèm bảng tên biến để in ra cho dễ đọc."""

    def __init__(self) -> None:
        self.nvars = 0
        self.clauses: List[Clause] = []
        self.names: Dict[int, str] = {}
        self.tautologies_skipped = 0
        self.duplicate_literals_removed = 0

    # ------------------------------------------------------------------
    def new_var(self, name: Optional[str] = None) -> int:
        self.nvars += 1
        vid = self.nvars
        self.names[vid] = name if name is not None else ("x%d" % vid)
        return vid

    def add_clause(self, literals: Iterable[int]) -> bool:
        """Thêm một mệnh đề. Trả về True nếu mệnh đề thực sự được thêm.

        Mệnh đề có cả l và ¬l là hằng đúng nên bỏ qua. Literal trùng được
        gộp lại. Mệnh đề rỗng được giữ nguyên để báo mâu thuẫn.
        """
        seen = set()
        ordered: List[int] = []
        for lit in literals:
            if lit == 0:
                raise ValueError("Literal 0 không hợp lệ.")
            if lit in seen:
                self.duplicate_literals_removed += 1
                continue
            if -lit in seen:
                self.tautologies_skipped += 1
                return False
            seen.add(lit)
            ordered.append(lit)
        self.clauses.append(tuple(ordered))
        return True

    def add_unit(self, literal: int) -> None:
        self.add_clause([literal])

    def add_contradiction(self) -> None:
        """Thêm mệnh đề rỗng, tức là khẳng định công thức vô nghiệm."""
        self.clauses.append(tuple())

    # ------------------------------------------------------------------
    def has_empty_clause(self) -> bool:
        return any(len(c) == 0 for c in self.clauses)

    def n_clauses(self) -> int:
        return len(self.clauses)

    def n_literals(self) -> int:
        return sum(len(c) for c in self.clauses)

    def solve_clauses(self) -> List[Clause]:
        """Danh sách mệnh đề đưa cho DPLL, không kèm tên biến."""
        return list(self.clauses)

    def clause_text(self, clause: Clause) -> str:
        if not clause:
            return "[]"
        parts = []
        for lit in clause:
            name = self.names.get(abs(lit), "x%d" % abs(lit))
            parts.append(name if lit > 0 else "¬" + name)
        return "(" + " ∨ ".join(parts) + ")"

    def summary(self) -> str:
        return "%d biến, %d mệnh đề" % (self.nvars, len(self.clauses))


# ----------------------------------------------------------------------
# Ràng buộc đếm bằng liệt kê tập con
# ----------------------------------------------------------------------
def subset_encoding_size(n: int, k: int) -> int:
    """Số mệnh đề của ExactlyK khi liệt kê tập con, n biến và k mìn."""
    if n < 0:
        raise ValueError("Số biến không âm.")
    if k < 0 or k > n:
        return -1
    at_most = comb(n, k + 1) if k + 1 <= n else 0
    at_least = comb(n, n - k + 1) if n - k + 1 <= n else 0
    return at_most + at_least


def exactly_k_subsets(cnf: CNF, literals: Sequence[int], k: int) -> int:
    """Mã hoá "đúng k literal đúng" bằng liệt kê tập con.

    Ý tưởng: ít nhất k tương đương "không có tập n-k+1 literal nào cùng sai",
    nhiều nhất k tương đương "không có tập k+1 literal nào cùng đúng".

    Trả về số mệnh đề đã thêm.
    """
    lits = list(literals)
    n = len(lits)
    if len(set(abs(l) for l in lits)) != n:
        raise ValueError("Danh sách literal phải ứng với các biến phân biệt.")
    if k < 0 or k > n:
        cnf.add_contradiction()
        return 1

    before = cnf.n_clauses()

    # Nhiều nhất k: mọi tập k+1 literal không được cùng đúng.
    if k + 1 <= n:
        for group in combinations(lits, k + 1):
            cnf.add_clause([-l for l in group])

    # Ít nhất k: mọi tập n-k+1 literal không được cùng sai.
    need = n - k + 1
    if need <= n:
        for group in combinations(lits, need):
            cnf.add_clause(list(group))

    return cnf.n_clauses() - before


# ----------------------------------------------------------------------
# Ràng buộc đếm bằng bộ đếm tuần tự (Sinz 2005)
# ----------------------------------------------------------------------
def at_most_k_sequential(cnf: CNF, literals: Sequence[int], k: int,
                         prefix: str = "s") -> int:
    """Mã hoá "nhiều nhất k literal đúng" theo bộ đếm tuần tự.

    Công thức đúng cho k >= 0. Các trường hợp biên k = 0 và k >= n được xử
    lý riêng bằng mệnh đề đơn vị hoặc không thêm gì. Với 1 <= k < n, số
    mệnh đề là 2nk + n - 3k - 1 và số biến phụ là (n-1)k, đúng như bài báo.
    """
    lits = list(literals)
    n = len(lits)
    if k < 0:
        cnf.add_contradiction()
        return 1
    if k >= n:
        return 0
    if k == 0:
        for lit in lits:
            cnf.add_clause([-lit])
        return n

    before = cnf.n_clauses()
    aux: Dict[Tuple[int, int], int] = {}

    def s(i: int, j: int) -> int:
        key = (i, j)
        if key not in aux:
            aux[key] = cnf.new_var("%s_%d_%d" % (prefix, i, j))
        return aux[key]

    # Nhóm 1: đầu dãy.
    cnf.add_clause([-lits[0], s(1, 1)])
    for j in range(2, k + 1):
        cnf.add_clause([-s(1, j)])

    # Nhóm 2: các vị trí ở giữa.
    for i in range(2, n):
        x = lits[i - 1]
        cnf.add_clause([-x, s(i, 1)])
        cnf.add_clause([-s(i - 1, 1), s(i, 1)])
        for j in range(2, k + 1):
            cnf.add_clause([-x, -s(i - 1, j - 1), s(i, j)])
            cnf.add_clause([-s(i - 1, j), s(i, j)])
        cnf.add_clause([-x, -s(i - 1, k)])

    # Nhóm 3: cuối dãy, không được đẩy chữ số thứ k vượt ngưỡng.
    cnf.add_clause([-lits[n - 1], -s(n - 1, k)])

    return cnf.n_clauses() - before


def exactly_k_sequential(cnf: CNF, literals: Sequence[int], k: int,
                         prefix: str = "c") -> int:
    """Mã hoá "đúng k literal đúng" bằng hai bộ đếm tuần tự.

    Ít nhất k literal đúng tương đương nhiều nhất n-k literal sai, tức là
    nhiều nhất n-k literal phủ định đúng. Hai bộ đếm dùng tiền tố khác nhau
    nên không chia sẻ biến phụ.
    """
    lits = list(literals)
    n = len(lits)
    if k < 0 or k > n:
        cnf.add_contradiction()
        return 1
    before = cnf.n_clauses()
    at_most_k_sequential(cnf, lits, k, prefix + "_atmost")
    at_most_k_sequential(cnf, [-l for l in lits], n - k, prefix + "_atleast")
    return cnf.n_clauses() - before
