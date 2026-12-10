"""Suy diễn an toàn bằng SAT: phân loại mỗi ô chưa mở thành SAFE / MINE / UNKNOWN.

Nguyên tắc (đặc tả P04, mục 3):
    KB ⊨ M_x      ⇔  KB ∧ ¬M_x  là UNSAT   →  chắc chắn có mìn  (MINE)
    KB ⊨ ¬M_x     ⇔  KB ∧  M_x  là UNSAT   →  chắc chắn an toàn (SAFE)
    cả hai SAT                              →  chưa kết luận được (UNKNOWN)

Hai chế độ truy vấn, cho cùng kết quả (có kiểm thử đối chứng):

* ``two_pass=True`` — đúng nguyên văn đặc tả: **hai** tru vấn cho mỗi ô
  (``KB ∧ M_x`` và ``KB ∧ ¬M_x``). Tốn 1 + 2|U| lần gọi SAT.
* mặc định — giải KB một lần để lấy model A, rồi mỗi ô chỉ cần **một** tru vấn
  ngược lại giá trị của A tại ô đó (1 + |U| lần gọi). Vẫn là chứng minh đầy đủ:
  nếu tru vấn trả UNSAT thì kết luận, nếu SAT thì ô đó chưa xác định và ta có
  sẵn hai model đối chứng (A và model vừa tìm được).

Chỉ kết luận khi đã chứng minh; không đoán.  Mọi model do solver trả về đều được
kiểm lại bằng một hàm đánh giá độc lập (``validate_model``); số model sai được
đếm trong ``stats['models_invalid']``.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

from .board import Observation
from .dpll import DPLLSolver, TIMEOUT, UNSAT, SolverOptions
from .knowledge import KnowledgeBase, build_kb

SAFE = "SAFE"
MINE = "MINE"
UNDETERMINED = "UNKNOWN"

STATUS_OK = "SAT"


@dataclass
class CellVerdict:
    r: int
    c: int
    status: str
    evidence: dict = field(default_factory=dict)


@dataclass
class InferenceResult:
    status: str                     # SAT | UNSAT | TIMEOUT | INVALID
    verdicts: dict[tuple[int, int], CellVerdict] = field(default_factory=dict)
    stats: dict = field(default_factory=dict)
    kb_meta: dict = field(default_factory=dict)
    witnesses: dict = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    # ------------------------------------------------------------- tổng hợp
    def count(self, status: str) -> int:
        return sum(1 for v in self.verdicts.values() if v.status == status)

    def counts(self) -> dict[str, int]:
        return {SAFE: self.count(SAFE), MINE: self.count(MINE),
                UNDETERMINED: self.count(UNDETERMINED)}

    def marks(self) -> dict[tuple[int, int], str]:
        symbol = {SAFE: "s", MINE: "m", UNDETERMINED: "?"}
        return {pos: symbol[v.status] for pos, v in self.verdicts.items()}

    def to_dict(self) -> dict:
        return {
            "status": self.status,
            "cells": [
                {"r": v.r, "c": v.c, "verdict": v.status, "evidence": v.evidence}
                for v in sorted(self.verdicts.values(), key=lambda x: (x.r, x.c))
            ],
            "counts": self.counts(),
            "stats": self.stats,
            "kb": self.kb_meta,
            "warnings": self.warnings,
        }


def local_reason(kb: KnowledgeBase, r: int, c: int, as_mine: bool) -> list[str]:
    """Tìm lời giải thích cục bộ (nếu có) cho kết luận tại ô (r, c)."""
    reasons = []
    for clue in kb.clues:
        if (r, c) not in clue.unknown:
            continue
        f = len(clue.flagged)
        u = len(clue.unknown)
        if as_mine and f + u == clue.number:
            reasons.append(
                f"ô ({clue.r},{clue.c}) = {clue.number}, cần đúng {u} mìn cho {u} ô "
                f"chưa mở kề → mọi ô đó là mìn")
        if (not as_mine) and f == clue.number:
            reasons.append(
                f"ô ({clue.r},{clue.c}) = {clue.number} đã đủ {f} cờ kề → mọi ô chưa "
                f"mở kề đều an toàn")
    return reasons


def _refutation(kb, r, c, status, res, query, explanation,
                mode: str = "one_query") -> CellVerdict:
    return CellVerdict(r, c, status, {
        "method": "refutation",
        "mode": mode,
        "query": query,
        "result": UNSAT,
        "conflicts": res.stats.get("conflicts", 0),
        "decisions": res.stats.get("decisions", 0),
        "nodes": res.stats.get("nodes", 0),
        "explanation": explanation,
        "local_rules": local_reason(kb, r, c, as_mine=(status == MINE)),
    })


def _witness_pair(kb, model_true, model_false, r, c) -> dict:
    return {
        "with_mine": {f"{p}_{q}": bool(m) for (p, q), m in
                      _values(model_true, kb, force=(r, c, True))},
        "without_mine": {f"{p}_{q}": bool(m) for (p, q), m in
                         _values(model_false, kb, force=(r, c, False))},
    }


def classify(kb: KnowledgeBase, options: SolverOptions | None = None,
             total_budget_s: float | None = 120.0,
             want_witness: bool = True,
             use_proven: bool = True,
             two_pass: bool = False) -> InferenceResult:
    """Phân loại mọi ô chưa mở của KB bằng tru vấn entailment.

    ``two_pass``: True → hai tru vấn mỗi ô đúng như đặc tả; False (mặc định) →
    một tru vấn mỗi ô nhờ model mẫu (nhanh gấp đôi, cùng kết quả).
    """
    options = options or SolverOptions()
    solver = DPLLSolver(kb.cnf.clauses, kb.num_vars, options)

    start = time.perf_counter()
    deadline = start + total_budget_s if total_budget_s else None

    agg = {"sat_calls": 0, "queries": 0, "decisions": 0, "branches": 0,
           "propagations": 0, "pure_assignments": 0, "conflicts": 0,
           "nodes": 0, "max_depth": 0, "models_checked": 0,
           "models_invalid": 0}

    def run(assumptions: list[int]):
        if deadline is not None:
            remaining = deadline - time.perf_counter()
            if remaining <= 0:
                return None
            options.max_seconds = min(options.max_seconds, max(0.001, remaining))
        res = solver.solve(assumptions)
        agg["sat_calls"] += 1
        agg["decisions"] += res.stats.get("decisions", 0)
        agg["branches"] += res.stats.get("decisions", 0)
        agg["propagations"] += res.stats.get("propagations", 0)
        agg["pure_assignments"] += res.stats.get("pure_assignments", 0)
        agg["conflicts"] += res.stats.get("conflicts", 0)
        agg["nodes"] += res.stats.get("nodes", 0)
        agg["max_depth"] = max(agg["max_depth"], res.stats.get("max_depth", 0))
        if res.status == STATUS_OK and res.model is not None:
            # validator độc lập: model phải thoả mọi mệnh đề của KB
            agg["models_checked"] += 1
            if not solver.validate_model(res.model):
                agg["models_invalid"] += 1
        return res

    result = InferenceResult(status=STATUS_OK, kb_meta=kb.describe())
    result.warnings = list(kb.obs.warnings)
    cells = kb.free_vars()

    base = run([])
    if base is None or base.status == TIMEOUT:
        result.status = TIMEOUT
        for r, c in cells:
            result.verdicts[(r, c)] = CellVerdict(
                r, c, UNDETERMINED, {"reason": "hết ngân sách thời gian"})
        result.stats = _finish_stats(agg, start)
        return result

    if base.status == UNSAT:
        result.status = UNSAT
        for r, c in cells:
            result.verdicts[(r, c)] = CellVerdict(
                r, c, UNDETERMINED,
                {"reason": "KB mâu thuẫn — không suy diễn literal nào từ KB vô nghiệm"})
        result.stats = _finish_stats(agg, start)
        return result

    mode = "two_pass" if two_pass else "one_query"
    model_a = base.model or {}
    proven: list[int] = []       # literal đã chứng minh là hệ quả của KB

    def stop_for_timeout(r: int, c: int, reason: str) -> None:
        result.status = TIMEOUT
        result.verdicts[(r, c)] = CellVerdict(
            r, c, UNDETERMINED, {"reason": reason, "mode": mode})

    for r, c in cells:
        var = kb.var(r, c)

        # ------------------------------------------------ hai tru vấn (đặc tả)
        if two_pass:
            mine_res = run([var])                    # KB ∧ M(x)
            agg["queries"] += 1
            if mine_res is None or mine_res.status == TIMEOUT:
                stop_for_timeout(r, c, "TIMEOUT khi truy vấn KB ∧ M")
                continue
            other_res = None
            if mine_res.status == STATUS_OK:         # còn phải loại khả năng kia
                other_res = run([-var])              # KB ∧ ¬M(x)
                agg["queries"] += 1
                if other_res is None or other_res.status == TIMEOUT:
                    stop_for_timeout(r, c, "TIMEOUT khi truy vấn KB ∧ ¬M")
                    continue

            if mine_res.status == UNSAT:             # KB ⊨ ¬M  → SAFE
                verdict = _refutation(
                    kb, r, c, SAFE, mine_res, f"KB ∧ M_{r}_{c}",
                    f"Giả sử ({r},{c}) có mìn thì KB mâu thuẫn → KB ⊨ ¬M_{r}_{c}.",
                    mode=mode)
            elif other_res is not None and other_res.status == UNSAT:   # MINE
                verdict = _refutation(
                    kb, r, c, MINE, other_res, f"KB ∧ ¬M_{r}_{c}",
                    f"Giả sử ({r},{c}) không có mìn thì KB mâu thuẫn → KB ⊨ M_{r}_{c}.",
                    mode=mode)
            else:                                    # cả hai SAT → UNKNOWN
                verdict = CellVerdict(r, c, UNDETERMINED, {
                    "method": "two_models",
                    "mode": mode,
                    "query": f"KB ∧ M_{r}_{c} SAT và KB ∧ ¬M_{r}_{c} SAT",
                    "result": "SAT_SAT",
                    "explanation": ("Tồn tại model với cả hai giá trị của ô → chưa "
                                    "kết luận được (không đoán)."),
                    "local_rules": [],
                })
                if want_witness:
                    result.witnesses[f"{r},{c}"] = _witness_pair(
                        kb, mine_res.model, other_res.model, r, c)
            result.verdicts[(r, c)] = verdict
            continue

        # ------------------------------- một tru vấn (dùng model mẫu, mặc định)
        agg["queries"] += 1
        a_true = bool(model_a.get(var, False))
        counter_lit = var if not a_true else -var
        res = run((proven if use_proven else []) + [counter_lit])
        if res is None:
            stop_for_timeout(r, c, "hết ngân sách thời gian")
            continue
        if res.status == TIMEOUT:
            stop_for_timeout(r, c, "TIMEOUT khi truy vấn entailment")
            continue

        if res.status == UNSAT:
            # counter_lit bị bác bỏ ⇒ literal ngược lại mới là hệ quả của KB.
            proven.append(-counter_lit)
            if a_true:
                verdict = _refutation(
                    kb, r, c, MINE, res, f"KB ∧ ¬M_{r}_{c}",
                    f"Giả sử ({r},{c}) không có mìn (ngược model A) thì KB mâu thuẫn "
                    f"→ KB ⊨ M_{r}_{c}.", mode=mode)
            else:
                verdict = _refutation(
                    kb, r, c, SAFE, res, f"KB ∧ M_{r}_{c}",
                    f"Giả sử ({r},{c}) có mìn (ngược model A) thì KB mâu thuẫn "
                    f"→ KB ⊨ ¬M_{r}_{c}.", mode=mode)
            result.verdicts[(r, c)] = verdict
        else:
            verdict = CellVerdict(r, c, UNDETERMINED, {
                "method": "two_models",
                "mode": mode,
                "query": f"{'KB ∧ ¬M' if a_true else 'KB ∧ M'}_{r}_{c}",
                "result": "SAT_SAT",
                "explanation": ("Tồn tại model với cả hai giá trị của ô → chưa kết "
                                "luận được (không đoán)."),
                "local_rules": [],
            })
            if want_witness:
                result.witnesses[f"{r},{c}"] = _witness_pair(
                    kb, model_a, res.model, r, c)
            result.verdicts[(r, c)] = verdict

    result.stats = _finish_stats(agg, start)
    return result


def _values(model: dict[int, bool], kb: KnowledgeBase, force=None):
    """Rút gọn model về các ô chưa mở; ``force`` ép giá trị một ô (làm witness)."""
    out = []
    for r, c in kb.free_vars():
        value = bool((model or {}).get(kb.var(r, c), False))
        if force is not None and (r, c) == (force[0], force[1]):
            value = force[2]
        out.append(((r, c), value))
    return out


def _finish_stats(agg: dict, start: float) -> dict:
    stats = dict(agg)
    stats["elapsed_ms"] = round((time.perf_counter() - start) * 1000.0, 2)
    return stats


def classify_observation(obs: Observation, options: SolverOptions | None = None,
                         use_total_mines: bool = True, mode: str = "auto",
                         total_budget_s: float | None = 120.0,
                         want_witness: bool = False,
                         two_pass: bool = False) -> InferenceResult:
    """Tiện ích: dựng KB rồi phân loại."""
    kb = build_kb(obs, use_total_mines=use_total_mines, mode=mode)
    return classify(kb, options=options, total_budget_s=total_budget_s,
                    want_witness=want_witness, two_pass=two_pass)
