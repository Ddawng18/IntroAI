"""Safe Minesweeper entailment via two-query DPLL SAT checks."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

from Source.dpll import DPLLResult, dpll_solve
from Source.kb import KnowledgeBase, build_kb
from Source.metrics import measure_resources
from Source.models import (
    BoardInput,
    CellConclusion,
    CellEvidence,
    CellInference,
    SolverMetrics,
    SolverOutput,
    Status,
    TraceEvent,
)


def _extract_primary_assignment(
    kb: KnowledgeBase,
    raw_assignment: dict[int, bool] | None,
) -> dict[str, bool] | None:
    if raw_assignment is None:
        return None
    result: dict[str, bool] = {}
    for r in range(kb.board.height):
        for c in range(kb.board.width):
            vid = kb.vm.cell_var(r, c)
            if vid in raw_assignment:
                result[f"M_{r}_{c}"] = raw_assignment[vid]
            else:
                # Unconstrained variable (e.g., isolated '?' without total_mines)
                result[f"M_{r}_{c}"] = False
    return result


def solve_with_dpll(
    board: BoardInput,
    timeout_sec: float | None = 30.0,
    memory_limit_mb: float | None = None,
    use_pure_literal: bool = True,
    record_trace: bool = False,
    save_sat_path: str | Path | None = None,
) -> tuple[SolverOutput, list[dict[str, bool]]]:
    """Run DPLL-based entailment on a Minesweeper board.

    Returns:
        (SolverOutput, witness_models):
        witness_models is a list of primary-variable assignments returned by SAT calls,
        which can be checked by the validator in Step 6.
    """
    trace_events: list[TraceEvent] = []
    witness_models: list[dict[str, bool]] = []
    sat_log: dict[str, Any] = {
        "board_size": [board.height, board.width],
        "total_mines": board.total_mines,
        "base_kb": {},
        "queries": {},
    }

    def add_trace(action: str, detail: str, **data: Any) -> None:
        if record_trace:
            trace_events.append(
                TraceEvent(step=len(trace_events) + 1, action=action, detail=detail, data=data)
            )

    def remaining_time(deadline: float | None) -> float | None:
        if deadline is None:
            return None
        return max(0.0, deadline - time.perf_counter())

    with measure_resources() as res:
        deadline = (time.perf_counter() + timeout_sec) if timeout_sec is not None else None
        kb = build_kb(board)
        metrics = SolverMetrics(
            num_variables=kb.num_variables,
            num_clauses=kb.num_clauses,
        )

        add_trace(
            "build_kb",
            f"Built KB with {kb.num_variables} variables and {kb.num_clauses} clauses "
            f"(local={kb.local_encoding}, total_mines={kb.total_mines_encoding}).",
            num_variables=kb.num_variables,
            num_clauses=kb.num_clauses,
        )

        # 1. Check direct contradiction during KB construction
        if kb.has_direct_contradiction:
            reason = "; ".join(kb.contradiction_reasons) or "Direct contradiction in KB."
            add_trace("kb_unsat", f"Direct contradiction detected: {reason}")
            sat_log["base_kb"] = {"status": Status.UNSAT.value, "reason": reason}
            _maybe_save_sat(save_sat_path, sat_log)
            final_status = Status.UNSAT
            error_msg = reason
            inferences: dict[str, CellInference] = {}
        else:
            # 2. Check satisfiability of base KB
            base_res = dpll_solve(
                kb.clauses,
                vm=kb.vm,
                use_pure_literal=use_pure_literal,
                timeout_sec=remaining_time(deadline),
                memory_limit_mb=memory_limit_mb,
                record_trace=record_trace,
            )
            metrics.sat_calls += 1
            metrics.propagations += base_res.propagations
            metrics.branches += base_res.branches

            if base_res.status != Status.SAT:
                sat_log["base_kb"] = {"status": base_res.status.value}
                _maybe_save_sat(save_sat_path, sat_log)
                add_trace(
                    "kb_check",
                    f"Base KB returned {base_res.status.value}. No literals inferred.",
                    solver_trace=base_res.trace,
                )
                error_msg = (
                    "Knowledge base is unsatisfiable (contradictory clues/flags)."
                    if base_res.status == Status.UNSAT
                    else f"Base KB check ended with {base_res.status.value}."
                )
                final_status = base_res.status
                inferences = {}
            else:
                base_primary = _extract_primary_assignment(kb, base_res.assignment)
                if base_primary is not None:
                    witness_models.append(base_primary)
                sat_log["base_kb"] = {"status": Status.SAT.value, "assignment": base_primary}
                add_trace("kb_sat", "Base KB is SAT. Beginning entailment queries for unknown cells.")

                # 3. Two-query entailment for every unknown '?' cell
                inferences = {}
                final_status = Status.SAT
                error_msg = None

                for r, c in kb.unknown_cells:
                    cell_key = f"({r},{c})"
                    vid = kb.vm.cell_var(r, c)

                    # Query 1: KB ∧ M_r_c
                    res_mine: DPLLResult = dpll_solve(
                        kb.clauses + [(vid,)],
                        vm=kb.vm,
                        use_pure_literal=use_pure_literal,
                        timeout_sec=remaining_time(deadline),
                        memory_limit_mb=memory_limit_mb,
                        record_trace=record_trace,
                    )
                    metrics.sat_calls += 1
                    metrics.propagations += res_mine.propagations
                    metrics.branches += res_mine.branches

                    if res_mine.status in (Status.TIMEOUT, Status.OUT_OF_MEMORY):
                        final_status = res_mine.status
                        error_msg = f"Query KB ∧ M_{r}_{c} ended with {res_mine.status.value}."
                        add_trace("abort", error_msg)
                        break

                    # Query 2: KB ∧ ¬M_r_c
                    res_safe: DPLLResult = dpll_solve(
                        kb.clauses + [(-vid,)],
                        vm=kb.vm,
                        use_pure_literal=use_pure_literal,
                        timeout_sec=remaining_time(deadline),
                        memory_limit_mb=memory_limit_mb,
                        record_trace=record_trace,
                    )
                    metrics.sat_calls += 1
                    metrics.propagations += res_safe.propagations
                    metrics.branches += res_safe.branches

                    if res_safe.status in (Status.TIMEOUT, Status.OUT_OF_MEMORY):
                        final_status = res_safe.status
                        error_msg = f"Query KB ∧ ¬M_{r}_{c} ended with {res_safe.status.value}."
                        add_trace("abort", error_msg)
                        break

                    mine_model = _extract_primary_assignment(kb, res_mine.assignment)
                    safe_model = _extract_primary_assignment(kb, res_safe.assignment)
                    if mine_model is not None:
                        witness_models.append(mine_model)
                    if safe_model is not None:
                        witness_models.append(safe_model)

                    sat_log["queries"][cell_key] = {
                        "query_mine": res_mine.status.value,
                        "query_safe": res_safe.status.value,
                        "mine_witness": mine_model,
                        "safe_witness": safe_model,
                    }

                    if res_mine.status == Status.UNSAT and res_safe.status == Status.SAT:
                        conclusion = CellConclusion.SAFE
                        reason = f"KB ∧ M_{r}_{c} is UNSAT (proved safe by contradiction)."
                        proof_trace = res_mine.trace if record_trace else []
                    elif res_mine.status == Status.SAT and res_safe.status == Status.UNSAT:
                        conclusion = CellConclusion.MINE
                        reason = f"KB ∧ ¬M_{r}_{c} is UNSAT (proved mine by contradiction)."
                        proof_trace = res_safe.trace if record_trace else []
                    elif res_mine.status == Status.SAT and res_safe.status == Status.SAT:
                        conclusion = CellConclusion.UNKNOWN
                        reason = f"Both KB ∧ M_{r}_{c} and KB ∧ ¬M_{r}_{c} are SAT."
                        proof_trace = []
                    else:
                        final_status = Status.UNSAT
                        error_msg = f"Unexpected double UNSAT on cell {cell_key}."
                        break

                    inferences[cell_key] = CellInference(
                        row=r,
                        col=c,
                        conclusion=conclusion,
                        evidence=CellEvidence(
                            query_mine=res_mine.status.value,
                            query_safe=res_safe.status.value,
                            reason=reason,
                            trace=proof_trace,
                            kind="SAT_QUERY",
                        ),
                    )
                    add_trace("infer", f"Cell {cell_key} -> {conclusion.value}: {reason}")

                _maybe_save_sat(save_sat_path, sat_log)

    metrics.time_ms = res.time_ms
    metrics.peak_ram_kb = res.peak_ram_kb

    output = SolverOutput(
        algorithm="dpll",
        status=final_status,
        board_size=(board.height, board.width),
        total_mines=board.total_mines,
        inferences=inferences if final_status == Status.SAT else {},
        metrics=metrics,
        trace=trace_events,
        error=error_msg,
        scope="full_kb",
        complete=final_status in (Status.SAT, Status.UNSAT),
        board_unknown_count=len(board.unknown_cells()),
    )
    return output, witness_models


def _maybe_save_sat(path: str | Path | None, sat_log: dict[str, Any]) -> None:
    if path is None:
        return
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(sat_log, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
