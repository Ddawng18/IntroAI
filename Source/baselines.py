"""Baseline solvers for P04 comparison: Exhaustive Backtracking and Local Rules."""

from __future__ import annotations

import time
import tracemalloc
from typing import Any

from Source.dpll import dpll_solve
from Source.kb import build_kb
from Source.metrics import SolverMemoryError, SolverTimeoutError, measure_resources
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


def solve_with_backtracking(
    board: BoardInput,
    timeout_sec: float | None = 30.0,
    memory_limit_mb: float | None = None,
    record_trace: bool = False,
    max_witness_models: int = 50,
) -> tuple[SolverOutput, list[dict[str, bool]]]:
    """Exhaustive backtracking baseline over board constraints (for small boards).

    Enumerates all valid assignments to constrained unknown cells and marks a cell
    SAFE/MINE only if it takes the same value in EVERY valid assignment.
    """
    trace_events: list[TraceEvent] = []
    witness_models: list[dict[str, bool]] = []

    def add_trace(action: str, detail: str, **data: Any) -> None:
        if record_trace and len(trace_events) < 200:
            trace_events.append(
                TraceEvent(step=len(trace_events) + 1, action=action, detail=detail, data=data)
            )

    with measure_resources() as res:
        deadline = (time.perf_counter() + timeout_sec) if timeout_sec is not None else None
        mem_bytes = int(memory_limit_mb * 1024 * 1024) if memory_limit_mb is not None else None

        unknown_cells = board.unknown_cells()
        flagged_count = sum(
            1
            for r in range(board.height)
            for c in range(board.width)
            if board.grid[r][c] == "F"
        )

        # Collect clue constraints: (row, col, remaining_mines_needed, unknown_neighbors)
        clues: list[tuple[int, int, int, list[tuple[int, int]]]] = []
        constrained_set: set[tuple[int, int]] = set()
        direct_contradiction: str | None = None

        for r in range(board.height):
            for c in range(board.width):
                ch = board.grid[r][c]
                if ch in ("?", "F"):
                    continue
                k = int(ch)
                nbrs = board.neighbors(r, c)
                f_nbrs = sum(1 for nr, nc in nbrs if board.grid[nr][nc] == "F")
                u_nbrs = [(nr, nc) for nr, nc in nbrs if board.grid[nr][nc] == "?"]
                rem = k - f_nbrs
                if rem < 0 or rem > len(u_nbrs):
                    direct_contradiction = (
                        f"Clue ({r},{c})={k} impossible with {f_nbrs} flags and {len(u_nbrs)} unknowns."
                    )
                    break
                clues.append((r, c, rem, u_nbrs))
                constrained_set.update(u_nbrs)
            if direct_contradiction is not None:
                break

        rem_total_mines: int | None = None
        if direct_contradiction is None and board.total_mines is not None:
            rem_total_mines = board.total_mines - flagged_count
            if rem_total_mines < 0 or rem_total_mines > len(unknown_cells):
                direct_contradiction = (
                    f"total_mines={board.total_mines} impossible with {flagged_count} flags "
                    f"and {len(unknown_cells)} unknowns."
                )
            constrained_set.update(unknown_cells)

        search_cells = [cell for cell in unknown_cells if cell in constrained_set]
        isolated_cells = [cell for cell in unknown_cells if cell not in constrained_set]

        metrics = SolverMetrics(num_variables=len(search_cells), num_clauses=len(clues))
        metrics.sat_calls_applicable = False
        metrics.propagations_applicable = False

        if direct_contradiction is not None:
            add_trace("unsat", direct_contradiction)
            output = SolverOutput(
                algorithm="backtracking",
                status=Status.UNSAT,
                board_size=(board.height, board.width),
                total_mines=board.total_mines,
                metrics=metrics,
                trace=trace_events,
                error=direct_contradiction,
                scope="full_kb",
                complete=True,
                board_unknown_count=len(unknown_cells),
            )
            output.metrics.time_ms = res.time_ms
            output.metrics.peak_ram_kb = res.peak_ram_kb
            return output, witness_models

        # Map each search cell to the indices of clues that involve it
        cell_to_clues: dict[tuple[int, int], list[int]] = {cell: [] for cell in search_cells}
        for idx, (_, _, _, u_nbrs) in enumerate(clues):
            for cell in u_nbrs:
                cell_to_clues[cell].append(idx)

        clue_assigned_mines = [0] * len(clues)
        clue_unassigned = [len(u_nbrs) for _, _, _, u_nbrs in clues]
        clue_targets = [rem for _, _, rem, _ in clues]

        current_val: dict[tuple[int, int], bool] = {}
        seen_mine: set[tuple[int, int]] = set()
        seen_safe: set[tuple[int, int]] = set()
        solution_count = 0
        checks = 0
        n_search = len(search_cells)

        # Base assignment for non-search cells (used when building witness models)
        base_assignment: dict[str, bool] = {}
        for r in range(board.height):
            for c in range(board.width):
                ch = board.grid[r][c]
                base_assignment[f"M_{r}_{c}"] = (ch == "F")

        def check_limits() -> None:
            nonlocal checks
            checks += 1
            if deadline is not None and time.perf_counter() > deadline:
                raise SolverTimeoutError("Exhaustive backtracking exceeded timeout.")
            if (
                mem_bytes is not None
                and (checks == 1 or (checks & 63) == 0)
                and tracemalloc.is_tracing()
                and tracemalloc.get_traced_memory()[0] > mem_bytes
            ):
                raise SolverMemoryError("Exhaustive backtracking exceeded memory limit.")

        def backtrack(idx: int, mines_so_far: int) -> None:
            nonlocal solution_count
            check_limits()

            if rem_total_mines is not None:
                remaining_cells = n_search - idx
                if mines_so_far > rem_total_mines or mines_so_far + remaining_cells < rem_total_mines:
                    return

            if idx == n_search:
                solution_count += 1
                for cell, val in current_val.items():
                    if val:
                        seen_mine.add(cell)
                    else:
                        seen_safe.add(cell)
                if len(witness_models) < max_witness_models:
                    model = dict(base_assignment)
                    for (r, c), val in current_val.items():
                        model[f"M_{r}_{c}"] = val
                    witness_models.append(model)
                return

            cell = search_cells[idx]
            affected_clues = cell_to_clues[cell]
            metrics.branches += 1

            for val in (False, True):
                add_mine = 1 if val else 0
                feasible = True
                for c_idx in affected_clues:
                    new_mines = clue_assigned_mines[c_idx] + add_mine
                    new_unassigned = clue_unassigned[c_idx] - 1
                    target = clue_targets[c_idx]
                    if new_mines > target or new_mines + new_unassigned < target:
                        feasible = False
                        break

                if not feasible:
                    continue

                current_val[cell] = val
                for c_idx in affected_clues:
                    clue_assigned_mines[c_idx] += add_mine
                    clue_unassigned[c_idx] -= 1

                backtrack(idx + 1, mines_so_far + add_mine)

                for c_idx in affected_clues:
                    clue_assigned_mines[c_idx] -= add_mine
                    clue_unassigned[c_idx] += 1
                del current_val[cell]

        final_status = Status.SAT
        error_msg: str | None = None
        try:
            backtrack(0, 0)
        except SolverTimeoutError as exc:
            final_status = Status.TIMEOUT
            error_msg = str(exc)
            add_trace("timeout", error_msg)
        except SolverMemoryError as exc:
            final_status = Status.OUT_OF_MEMORY
            error_msg = str(exc)
            add_trace("out_of_memory", error_msg)

        inferences: dict[str, CellInference] = {}
        if final_status == Status.SAT:
            if solution_count == 0:
                final_status = Status.UNSAT
                error_msg = "No valid mine assignment satisfies all clues."
                add_trace("unsat", error_msg)
            else:
                add_trace(
                    "complete",
                    f"Enumerated {solution_count} valid assignment(s) over {n_search} constrained cell(s).",
                    solution_count=solution_count,
                )
                for r, c in search_cells:
                    cell = (r, c)
                    in_mine = cell in seen_mine
                    in_safe = cell in seen_safe
                    if in_mine and not in_safe:
                        conc = CellConclusion.MINE
                        q_mine, q_safe = "SAT", "UNSAT"
                        reason = f"Cell ({r},{c}) is MINE in all {solution_count} valid model(s)."
                    elif in_safe and not in_mine:
                        conc = CellConclusion.SAFE
                        q_mine, q_safe = "UNSAT", "SAT"
                        reason = f"Cell ({r},{c}) is SAFE in all {solution_count} valid model(s)."
                    else:
                        conc = CellConclusion.UNKNOWN
                        q_mine, q_safe = "SAT", "SAT"
                        reason = f"Cell ({r},{c}) takes both True and False across valid models."

                    inferences[f"({r},{c})"] = CellInference(
                        row=r,
                        col=c,
                        conclusion=conc,
                        evidence=CellEvidence(
                            query_mine=q_mine,
                            query_safe=q_safe,
                            reason=reason,
                            kind="ENUMERATION",
                        ),
                    )
                for r, c in isolated_cells:
                    inferences[f"({r},{c})"] = CellInference(
                        row=r,
                        col=c,
                        conclusion=CellConclusion.UNKNOWN,
                        evidence=CellEvidence(
                            query_mine="SAT",
                            query_safe="SAT",
                            reason="Isolated cell (no adjacent clue and no total_mines constraint).",
                            kind="ENUMERATION",
                        ),
                    )

    metrics.time_ms = res.time_ms
    metrics.peak_ram_kb = res.peak_ram_kb

    output = SolverOutput(
        algorithm="backtracking",
        status=final_status,
        board_size=(board.height, board.width),
        total_mines=board.total_mines,
        inferences=inferences if final_status == Status.SAT else {},
        metrics=metrics,
        trace=trace_events,
        error=error_msg,
        scope="full_kb",
        complete=final_status in (Status.SAT, Status.UNSAT),
        board_unknown_count=len(unknown_cells),
    )
    return output, witness_models


def solve_with_local_rules(
    board: BoardInput,
    timeout_sec: float | None = 30.0,
    memory_limit_mb: float | None = None,
    record_trace: bool = False,
) -> SolverOutput:
    """Clue-only local-rule baseline, gated by one full-KB consistency check.

    The inference rules are exactly the two P04 rules:
    1. If a clue needs 0 more mines -> all remaining unknown neighbours are SAFE.
    2. If a clue needs mines equal to remaining unknown neighbours -> all are MINE.
    3. A local count outside [0, |unknown neighbours|] is a local contradiction.

    This baseline does not use total_mines to infer cells.  It is deliberately
    incomplete.  A single DPLL call on the full KB is used only as a safety gate:
    if the full input is UNSAT (or the gate times out), the baseline must not
    present any cell as proved.
    """
    trace_events: list[TraceEvent] = []

    def add_trace(action: str, detail: str, **data: Any) -> None:
        if record_trace:
            trace_events.append(
                TraceEvent(step=len(trace_events) + 1, action=action, detail=detail, data=data)
            )

    with measure_resources() as res:
        unknown_cells = board.unknown_cells()
        state: dict[tuple[int, int], CellConclusion] = {
            cell: CellConclusion.UNKNOWN for cell in unknown_cells
        }
        reasons: dict[tuple[int, int], str] = {}
        metrics = SolverMetrics()

        # Full-KB safety gate (the local inference below still uses only the two rules).
        kb = build_kb(board)
        metrics.num_variables = kb.num_variables
        metrics.num_clauses = kb.num_clauses
        deadline = (time.perf_counter() + timeout_sec) if timeout_sec is not None else None

        final_status = Status.SAT
        error_msg: str | None = None
        complete = False
        gate_blocked = False

        if kb.has_direct_contradiction:
            reason = "; ".join(kb.contradiction_reasons) or "Direct contradiction in KB."
            add_trace("local_gate_unsat", f"Full KB is directly UNSAT: {reason}")
            final_status = Status.UNSAT
            error_msg = reason
            complete = True
            gate_blocked = True
        else:
            base_res = dpll_solve(
                kb.clauses,
                vm=kb.vm,
                timeout_sec=timeout_sec,
                memory_limit_mb=memory_limit_mb,
                record_trace=False,
            )
            metrics.sat_calls += 1
            metrics.propagations += base_res.propagations
            metrics.branches += base_res.branches

            if base_res.status != Status.SAT:
                if base_res.status == Status.UNSAT:
                    error_msg = "Base KB is unsatisfiable (contradictory clues/flags or total_mines)."
                else:
                    error_msg = (
                        f"Base KB check ended with {base_res.status.value}; local rules not run."
                    )
                add_trace("local_gate", error_msg)
                final_status = base_res.status
                complete = base_res.status == Status.UNSAT
                gate_blocked = True
            else:
                add_trace(
                    "local_gate_sat",
                    f"Full KB is SAT ({kb.num_variables} variables, {kb.num_clauses} clauses). "
                    "Running the clue-only local rules.",
                )

        if not gate_blocked:
            numbered_cells: list[tuple[int, int, int]] = [
                (r, c, int(board.grid[r][c]))
                for r in range(board.height)
                for c in range(board.width)
                if board.grid[r][c] not in ("?", "F")
            ]

            changed = True
            while changed:
                if deadline is not None and time.perf_counter() > deadline:
                    final_status = Status.TIMEOUT
                    error_msg = "Local-rule baseline exceeded configured timeout."
                    add_trace("local_timeout", error_msg)
                    break
                changed = False
                for r, c, clue in numbered_cells:
                    nbrs = board.neighbors(r, c)
                    known_mines = 0
                    rem_unknowns: list[tuple[int, int]] = []
                    for nr, nc in nbrs:
                        ch = board.grid[nr][nc]
                        if ch == "F" or state.get((nr, nc)) == CellConclusion.MINE:
                            known_mines += 1
                        elif ch == "?" and state.get((nr, nc)) == CellConclusion.UNKNOWN:
                            rem_unknowns.append((nr, nc))

                    rem = clue - known_mines
                    if rem < 0 or rem > len(rem_unknowns):
                        final_status = Status.UNSAT
                        error_msg = (
                            f"Local contradiction at ({r},{c})={clue}: "
                            f"needs {rem} mines in {len(rem_unknowns)} remaining unknown neighbor(s)."
                        )
                        add_trace("local_unsat", error_msg)
                        changed = False
                        break

                    if rem == 0 and rem_unknowns:
                        for cell in rem_unknowns:
                            state[cell] = CellConclusion.SAFE
                            reason = f"Local rule from ({r},{c})={clue}: 0 mines remaining."
                            reasons[cell] = reason
                            metrics.propagations += 1
                            add_trace(
                                "local_safe",
                                f"Cell ({cell[0]},{cell[1]}) -> SAFE ({reason})",
                            )
                        changed = True
                    elif rem == len(rem_unknowns) and rem_unknowns:
                        for cell in rem_unknowns:
                            state[cell] = CellConclusion.MINE
                            reason = (
                                f"Local rule from ({r},{c})={clue}: "
                                f"{rem} mines needed in {len(rem_unknowns)} unknown neighbor(s)."
                            )
                            reasons[cell] = reason
                            metrics.propagations += 1
                            add_trace(
                                "local_mine",
                                f"Cell ({cell[0]},{cell[1]}) -> MINE ({reason})",
                            )
                        changed = True

            complete = final_status == Status.UNSAT

    metrics.time_ms = res.time_ms
    metrics.peak_ram_kb = res.peak_ram_kb

    inferences: dict[str, CellInference] = {}
    if final_status == Status.SAT:
        for r, c in unknown_cells:
            conc = state[(r, c)]
            if conc == CellConclusion.SAFE:
                reason = reasons[(r, c)]
            elif conc == CellConclusion.MINE:
                reason = reasons[(r, c)]
            else:
                reason = "Not deducible by local rules alone."
            inferences[f"({r},{c})"] = CellInference(
                row=r,
                col=c,
                conclusion=conc,
                evidence=CellEvidence(
                    query_mine="N/A",
                    query_safe="N/A",
                    reason=reason,
                    kind="LOCAL_RULE",
                ),
            )

    return SolverOutput(
        algorithm="local",
        status=final_status,
        board_size=(board.height, board.width),
        total_mines=board.total_mines,
        inferences=inferences if final_status == Status.SAT else {},
        metrics=metrics,
        trace=trace_events,
        error=error_msg,
        scope="clue_only",
        complete=complete,
        board_unknown_count=len(unknown_cells),
    )
