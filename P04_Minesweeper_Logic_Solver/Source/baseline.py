"""Hai baseline đối chứng.

1. ``local_rules``  — luật cục bộ: "clue còn cần 0 mìn ⇒ hàng xóm an toàn",
   "clue còn cần đúng bằng số ô chưa mở ⇒ tất cả là mìn", cộng luật tổng mìn.
2. ``enumerate_solutions`` — backtracking đầy đủ trên bàn nhỏ: liệt kê *mọi*
   cách đặt mìn nhất quán với quan sát, từ đó suy ra SAFE/MINE/UNKNOWN một cách
   đầy đủ (dùng làm oracle kiểm chứng cho DPLL).
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .board import Observation
from .entailment import MINE, SAFE, UNDETERMINED


# --------------------------------------------------------------- luật cục bộ
def local_rules(obs: Observation, use_total_mines: bool = True,
                max_rounds: int = 500) -> dict[tuple[int, int], str]:
    """Suy luận bằng luật cục bộ (không dùng SAT)."""
    status: dict[tuple[int, int], str] = {p: UNDETERMINED for p in obs.unknown_cells()}
    given_flags = set(obs.flags())

    for _ in range(max_rounds):
        changed = False
        mines = {p for p, s in status.items() if s == MINE} | given_flags
        unknown = {p for p, s in status.items() if s == UNDETERMINED}

        for r, c, n in obs.opened():
            nb = obs.neighbors(r, c)
            f = sum(1 for p in nb if p in mines)
            u = [p for p in nb if p in unknown]
            if not u:
                continue
            if f == n:
                for p in u:
                    status[p] = SAFE
                    changed = True
            elif f + len(u) == n:
                for p in u:
                    status[p] = MINE
                    changed = True

        if changed:
            continue  # chạy lại vòng mới với thông tin vừa suy ra

        if use_total_mines and obs.total_mines is not None:
            mines = {p for p, s in status.items() if s == MINE} | given_flags
            unknown = {p for p, s in status.items() if s == UNDETERMINED}
            remaining = obs.total_mines - len(mines)
            if unknown and remaining == 0:
                for p in unknown:
                    status[p] = SAFE
                changed = True
            elif unknown and remaining == len(unknown):
                for p in unknown:
                    status[p] = MINE
                changed = True
        if not changed:
            break
    return status


# --------------------------------------------------- backtracking đầy đủ
@dataclass
class EnumerationResult:
    complete: bool
    solutions: int
    status: dict[tuple[int, int], str] = field(default_factory=dict)
    reason: str = ""
    nodes: int = 0
    aborted: bool = False       # True nếu dừng vì vượt giới hạn (không phải vì hết nghiệm)

    def counts(self) -> dict[str, int]:
        out = {SAFE: 0, MINE: 0, UNDETERMINED: 0}
        for s in self.status.values():
            out[s] += 1
        return out


def enumerate_solutions(obs: Observation, use_total_mines: bool = True,
                        max_unknown: int = 18, max_solutions: int = 200_000,
                        max_nodes: int = 3_000_000) -> EnumerationResult:
    """Liệt kê mọi cách đặt mìn nhất quán với quan sát (vét cạn có cắt tỉa)."""
    cells = obs.unknown_cells()
    if len(cells) > max_unknown:
        return EnumerationResult(
            complete=False, solutions=0,
            reason=f"quá {max_unknown} ô chưa mở ({len(cells)}), bỏ qua vét cạn")

    index = {p: i for i, p in enumerate(cells)}
    constraints: list[tuple[list[int], int]] = []
    flags = set(obs.flags())
    for r, c, n in obs.opened():
        nb = obs.neighbors(r, c)
        f = sum(1 for p in nb if p in flags)
        idxs = [index[p] for p in nb if p in index]
        constraints.append((idxs, n - f))
    if use_total_mines and obs.total_mines is not None:
        constraints.append((list(range(len(cells))), obs.total_mines - len(flags)))

    # với mỗi biến: chỉ số các ràng buộc có chứa nó
    var_constraints: list[list[int]] = [[] for _ in cells]
    for ci, (idxs, _) in enumerate(constraints):
        for v in idxs:
            var_constraints[v].append(ci)

    assigned = [0] * len(cells)          # 0: chưa gán, 1: mìn, -1: không mìn
    lo = [0] * len(constraints)          # số mìn đã gán trong ràng buộc
    hi = [0] * len(constraints)          # số biến chưa gán trong ràng buộc
    for ci, (idxs, _) in enumerate(constraints):
        hi[ci] = len(idxs)

    seen_mine = [False] * len(cells)
    seen_safe = [False] * len(cells)
    solutions = 0
    nodes = 0
    aborted = False

    def feasible(ci: int) -> bool:
        k = constraints[ci][1]
        return lo[ci] <= k <= lo[ci] + hi[ci]

    def rec(i: int) -> None:
        nonlocal solutions, nodes, aborted
        if aborted:
            return
        nodes += 1
        if nodes > max_nodes:
            aborted = True
            return
        if i == len(cells):
            solutions += 1
            for v, value in enumerate(assigned):
                if value == 1:
                    seen_mine[v] = True
                else:
                    seen_safe[v] = True
            if solutions > max_solutions:
                aborted = True
            return

        for value in (1, -1):
            assigned[i] = value
            touched = var_constraints[i]
            ok = True
            processed = 0
            for ci in touched:
                hi[ci] -= 1
                if value == 1:
                    lo[ci] += 1
                processed += 1
                if not feasible(ci):
                    ok = False
                    break
            if ok:
                rec(i + 1)
            for ci in touched[:processed]:      # chỉ hoàn tác phần đã cập nhật
                hi[ci] += 1
                if value == 1:
                    lo[ci] -= 1
            assigned[i] = 0
            if aborted:
                return

    rec(0)

    if aborted or solutions == 0:
        reason = ("vượt giới hạn số nghiệm/nút" if aborted else
                  "không có cách đặt mìn nào nhất quán (quan sát mâu thuẫn)")
        return EnumerationResult(complete=False, solutions=solutions,
                                 reason=reason, nodes=nodes, aborted=aborted)

    status: dict[tuple[int, int], str] = {}
    for v, p in enumerate(cells):
        if seen_mine[v] and not seen_safe[v]:
            status[p] = MINE
        elif seen_safe[v] and not seen_mine[v]:
            status[p] = SAFE
        else:
            status[p] = UNDETERMINED
    return EnumerationResult(complete=True, solutions=solutions,
                             status=status, nodes=nodes,
                             reason="vét cạn đầy đủ")


def enumerate_limited(obs: Observation, use_total_mines: bool = True,
                      limit: int = 3) -> list[dict[tuple[int, int], bool]]:
    """Trả về tối đa ``limit`` lời giải khác nhau (dùng cho demo/báo cáo)."""
    cells = obs.unknown_cells()
    index = {p: i for i, p in enumerate(cells)}
    constraints = []
    flags = set(obs.flags())
    for r, c, n in obs.opened():
        nb = obs.neighbors(r, c)
        f = sum(1 for p in nb if p in flags)
        constraints.append(([index[p] for p in nb if p in index], n - f))
    if use_total_mines and obs.total_mines is not None:
        constraints.append((list(range(len(cells))), obs.total_mines - len(flags)))

    out: list[dict[tuple[int, int], bool]] = []

    def rec(i: int, assign: dict[int, bool]) -> None:
        if len(out) >= limit:
            return
        if i == len(cells):
            for idxs, k in constraints:
                if sum(1 for v in idxs if assign.get(v)) != k:
                    return
            out.append({cells[v]: (v in assign and assign[v])
                        for v in range(len(cells))})
            return
        for value in (True, False):
            assign[i] = value
            ok = True
            for idxs, k in constraints:
                if i in idxs:
                    got = sum(1 for v in idxs if v in assign and assign[v])
                    free = sum(1 for v in idxs if v not in assign)
                    if got > k or got + free < k:
                        ok = False
                        break
            if ok:
                rec(i + 1, assign)
            del assign[i]
            if len(out) >= limit:
                return

    rec(0, {})
    return out[:limit]
