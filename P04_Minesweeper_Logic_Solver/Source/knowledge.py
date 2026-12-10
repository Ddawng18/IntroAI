"""Xây cơ sở tri thức mệnh đề (KB) từ một quan sát bàn Minesweeper.

Mã hoá (theo đặc tả P04, mục 3):
  * mọi ô đã mở          →  ¬M_r_c
  * mọi ô 'F'            →   M_r_c
  * ô mở có số k, f cờ kề →  ExactlyK(tập ô chưa mở kề, k − f)
  * tổng mìn T (tuỳ chọn) →  ExactlyK(tập mọi ô chưa mở, T − số cờ)
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .board import Observation
from .cnf import CNF, add_exactly_k


@dataclass
class Clue:
    """Một ràng buộc số đếm sinh ra từ một ô đã mở."""

    r: int
    c: int
    number: int
    unknown: list[tuple[int, int]]      # ô chưa mở kề ô này
    flagged: list[tuple[int, int]]      # ô cờ kề ô này
    k: int                              # số mìn còn phải đặt = number − |flagged|
    clauses_added: int = 0
    encoding: str = ""


@dataclass
class KnowledgeBase:
    """KB mệnh đề + metadata phục vụ giải thích và báo cáo."""

    obs: Observation
    cnf: CNF
    clues: list[Clue] = field(default_factory=list)
    use_total_mines: bool = True
    encoding_mode: str = "auto"
    total_clauses: int = 0
    open_units: int = 0
    flag_units: int = 0
    aux_vars: int = 0

    # --------------------------------------------------------------- truy vấn
    @property
    def num_vars(self) -> int:
        return self.cnf.num_vars

    @property
    def num_clauses(self) -> int:
        return len(self.cnf.clauses)

    @property
    def num_literals(self) -> int:
        return self.cnf.literal_count()

    def var(self, r: int, c: int) -> int:
        return self.obs.var(r, c)

    def cell_of(self, var: int) -> tuple[int, int]:
        return self.obs.cell_of(var)

    def free_vars(self) -> list[tuple[int, int]]:
        return self.obs.unknown_cells()

    def describe(self) -> dict:
        return {
            "name": self.obs.name,
            "rows": self.obs.rows,
            "cols": self.obs.cols,
            "num_vars": self.num_vars,
            "num_clauses": self.num_clauses,
            "num_literals": self.num_literals,
            "clues": len(self.clues),
            "open_units": self.open_units,
            "flag_units": self.flag_units,
            "total_mines_constraint": self.total_clauses,
            "aux_vars": self.aux_vars,
            "use_total_mines": self.use_total_mines,
            "encoding_mode": self.encoding_mode,
            "exactlyk_subsets": self.cnf.stats["exactlyk_subsets"],
            "exactlyk_sequential": self.cnf.stats["exactlyk_sequential"],
        }


def build_kb(obs: Observation, use_total_mines: bool = True,
             mode: str = "auto", small_limit: int = 8) -> KnowledgeBase:
    """Dựng KB CNF cho một quan sát.

    ``mode``: ``"auto"`` (tập con khi ≤ 8 biến, tuần tự khi lớn hơn),
    ``"subsets"`` hoặc ``"sequential"`` để ép một cách mã hoá (dùng cho ablation).
    """
    cnf = CNF()
    cnf.reserve_vars(obs.num_cells)
    kb = KnowledgeBase(obs=obs, cnf=cnf, use_total_mines=use_total_mines,
                       encoding_mode=mode)

    # 1) Ô đã mở không phải mìn.
    for r, c, _ in obs.opened():
        cnf.add_unit(-obs.var(r, c))
        kb.open_units += 1

    # 2) Ô 'F' là mìn.
    for r, c in obs.flags():
        cnf.add_unit(obs.var(r, c))
        kb.flag_units += 1

    # 3) Ràng buộc ExactlyK cho từng ô đã mở.
    flags = set(obs.flags())
    unknown_all = set(obs.unknown_cells())
    for r, c, n in obs.opened():
        nb = obs.neighbors(r, c)
        flagged = [p for p in nb if p in flags]
        unknown = [p for p in nb if p in unknown_all]
        k = n - len(flagged)
        vars_ = [obs.var(*p) for p in unknown]
        clue = Clue(r=r, c=c, number=n, unknown=unknown, flagged=flagged, k=k)
        if k < 0 or k > len(vars_):
            # Quan sát tự mâu thuẫn: ràng buộc bất khả thi.
            cnf.add_clause(tuple())
            clue.clauses_added = 1
            clue.encoding = "empty-clause"
        else:
            before = len(cnf.clauses)
            sub_mode = mode
            if mode == "auto":
                sub_mode = "subsets" if len(vars_) <= small_limit else "sequential"
            add_exactly_k(cnf, vars_, k, mode=sub_mode, small_limit=small_limit)
            clue.clauses_added = len(cnf.clauses) - before
            clue.encoding = sub_mode if vars_ else "trivial"
        kb.clues.append(clue)

    # 4) Ràng buộc tổng số mìn T (tuỳ chọn).
    if use_total_mines and obs.total_mines is not None:
        remaining = obs.total_mines - len(flags)
        vars_ = [obs.var(*p) for p in sorted(unknown_all)]
        before = len(cnf.clauses)
        total_mode = mode
        if mode == "auto":
            total_mode = "subsets" if len(vars_) <= small_limit else "sequential"
        add_exactly_k(cnf, vars_, remaining, mode=total_mode, small_limit=small_limit)
        kb.total_clauses = len(cnf.clauses) - before

    kb.aux_vars = cnf.num_vars - obs.num_cells
    return kb
