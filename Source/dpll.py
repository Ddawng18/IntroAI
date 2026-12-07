"""Self-implemented DPLL SAT Solver with Unit Propagation, Pure Literal, and Trace."""

from __future__ import annotations

import time
import tracemalloc
from dataclasses import dataclass, field
from typing import Any, Sequence

from Source.cnf import Clause, VariableManager
from Source.metrics import SolverMemoryError, SolverTimeoutError
from Source.models import Status


@dataclass
class DPLLResult:
    """Result of a single DPLL SAT invocation."""

    status: Status
    assignment: dict[int, bool] | None = None
    propagations: int = 0
    pure_literals: int = 0
    branches: int = 0
    trace: list[dict[str, Any]] = field(default_factory=list)


class _DPLLContext:
    def __init__(
        self,
        vm: VariableManager | None,
        use_pure_literal: bool,
        deadline: float | None,
        memory_limit_bytes: int | None,
        record_trace: bool,
        max_trace_events: int,
    ) -> None:
        self.vm = vm
        self.use_pure_literal = use_pure_literal
        self.deadline = deadline
        self.memory_limit_bytes = memory_limit_bytes
        self.record_trace = record_trace
        self.max_trace_events = max_trace_events

        self.propagations = 0
        self.pure_literals = 0
        self.branches = 0
        self.checks = 0
        self.trace: list[dict[str, Any]] = []
        self._trace_truncated = False

    def fmt_lit(self, lit: int) -> str:
        if self.vm is not None:
            return self.vm.format_literal(lit)
        return f"v{lit}" if lit > 0 else f"¬v{-lit}"

    def log(self, action: str, detail: str, depth: int = 0, **extra: Any) -> None:
        if not self.record_trace:
            return
        if len(self.trace) >= self.max_trace_events:
            if not self._trace_truncated:
                self._trace_truncated = True
                self.trace.append(
                    {
                        "step": len(self.trace) + 1,
                        "action": "trace_truncated",
                        "detail": f"Trace truncated after {self.max_trace_events} events.",
                        "depth": depth,
                    }
                )
            return
        event: dict[str, Any] = {
            "step": len(self.trace) + 1,
            "action": action,
            "detail": detail,
            "depth": depth,
        }
        if extra:
            event["data"] = extra
        self.trace.append(event)

    def check_limits(self) -> None:
        self.checks += 1
        if self.deadline is not None and time.perf_counter() > self.deadline:
            raise SolverTimeoutError("DPLL exceeded configured timeout.")
        if (
            self.memory_limit_bytes is not None
            and (self.checks == 1 or (self.checks & 63) == 0)
            and tracemalloc.is_tracing()
        ):
            current_bytes, _ = tracemalloc.get_traced_memory()
            if current_bytes > self.memory_limit_bytes:
                raise SolverMemoryError("DPLL exceeded configured memory limit.")


def _simplify_with_literal(clauses: list[Clause], lit: int) -> list[Clause] | None:
    """Apply literal assignment to CNF clauses. Returns None if an empty clause arises."""
    neg_lit = -lit
    new_clauses: list[Clause] = []
    for clause in clauses:
        if lit in clause:
            continue  # Clause satisfied
        if neg_lit in clause:
            reduced = tuple(x for x in clause if x != neg_lit)
            if not reduced:
                return None  # Conflict (empty clause)
            new_clauses.append(reduced)
        else:
            new_clauses.append(clause)
    return new_clauses


def _unit_propagate(
    clauses: list[Clause],
    assignment: dict[int, bool],
    ctx: _DPLLContext,
    depth: int,
) -> tuple[list[Clause] | None, dict[int, bool]]:
    """Repeatedly propagate all unit clauses in batches until fixpoint or conflict."""
    current_clauses = clauses
    current_assign = dict(assignment)

    while True:
        ctx.check_limits()
        unit_lits: list[int] = []
        seen_batch: dict[int, bool] = {}

        for clause in current_clauses:
            clen = len(clause)
            if clen == 0:
                ctx.log("conflict", "Empty clause encountered during unit propagation.", depth)
                return None, current_assign
            if clen == 1:
                lit = clause[0]
                var = abs(lit)
                val = lit > 0
                prev = current_assign.get(var, seen_batch.get(var))
                if prev is not None:
                    if prev != val:
                        ctx.log(
                            "conflict",
                            f"Contradiction on {ctx.fmt_lit(lit)} during unit propagation.",
                            depth,
                            literal=ctx.fmt_lit(lit),
                        )
                        return None, current_assign
                else:
                    seen_batch[var] = val
                    unit_lits.append(lit)

        if not unit_lits:
            return current_clauses, current_assign

        true_lits: set[int] = set()
        false_lits: set[int] = set()
        for lit in unit_lits:
            current_assign[abs(lit)] = lit > 0
            true_lits.add(lit)
            false_lits.add(-lit)
            ctx.propagations += 1
            ctx.log(
                "unit_propagate",
                f"Forced {ctx.fmt_lit(lit)}",
                depth,
                literal=ctx.fmt_lit(lit),
            )

        new_clauses: list[Clause] = []
        for clause in current_clauses:
            satisfied = False
            reduced: list[int] = []
            for lit in clause:
                if lit in true_lits:
                    satisfied = True
                    break
                if lit not in false_lits:
                    reduced.append(lit)
            if satisfied:
                continue
            if not reduced:
                ctx.log(
                    "conflict",
                    "Empty clause derived during batch unit propagation.",
                    depth,
                )
                return None, current_assign
            new_clauses.append(tuple(reduced))

        current_clauses = new_clauses


def _eliminate_pure_literals(
    clauses: list[Clause],
    assignment: dict[int, bool],
    ctx: _DPLLContext,
    depth: int,
) -> tuple[list[Clause], dict[int, bool]]:
    """Assign all pure literals (variables appearing with only one polarity)."""
    if not clauses:
        return clauses, assignment

    pos_vars: set[int] = set()
    neg_vars: set[int] = set()
    for clause in clauses:
        for lit in clause:
            if lit > 0:
                pos_vars.add(lit)
            else:
                neg_vars.add(-lit)

    pure_pos = pos_vars - neg_vars
    pure_neg = neg_vars - pos_vars
    if not pure_pos and not pure_neg:
        return clauses, assignment

    current_assign = dict(assignment)
    pure_lits: set[int] = set()
    for v in sorted(pure_pos):
        current_assign[v] = True
        pure_lits.add(v)
        ctx.pure_literals += 1
        ctx.log("pure_literal", f"Pure literal {ctx.fmt_lit(v)}", depth, literal=ctx.fmt_lit(v))
    for v in sorted(pure_neg):
        current_assign[v] = False
        pure_lits.add(-v)
        ctx.pure_literals += 1
        ctx.log("pure_literal", f"Pure literal {ctx.fmt_lit(-v)}", depth, literal=ctx.fmt_lit(-v))

    remaining = [c for c in clauses if not any(lit in pure_lits for lit in c)]
    return remaining, current_assign


def _choose_branch_literal(clauses: list[Clause]) -> int:
    """MOMs-style heuristic: pick most frequent literal in shortest clauses."""
    min_len = min(len(c) for c in clauses)
    counts: dict[int, int] = {}
    for clause in clauses:
        if len(clause) == min_len:
            for lit in clause:
                counts[lit] = counts.get(lit, 0) + 1
    # Tie-break deterministically by variable ID for reproducible runs
    return max(counts.keys(), key=lambda lit: (counts[lit], -abs(lit), lit > 0))


def _dpll_recursive(
    clauses: list[Clause],
    assignment: dict[int, bool],
    ctx: _DPLLContext,
    depth: int,
) -> dict[int, bool] | None:
    ctx.check_limits()

    # 1. Unit Propagation
    simplified, current_assign = _unit_propagate(clauses, assignment, ctx, depth)
    if simplified is None:
        return None
    if not simplified:
        ctx.log("sat", "All clauses satisfied.", depth)
        return current_assign

    # 2. Pure Literal Elimination (optional)
    if ctx.use_pure_literal:
        simplified, current_assign = _eliminate_pure_literals(
            simplified, current_assign, ctx, depth
        )
        if not simplified:
            ctx.log("sat", "All clauses satisfied after pure literal elimination.", depth)
            return current_assign

    # 3. Branching & Backtracking
    branch_lit = _choose_branch_literal(simplified)
    ctx.branches += 1

    for candidate in (branch_lit, -branch_lit):
        ctx.log(
            "branch",
            f"Assume {ctx.fmt_lit(candidate)}",
            depth + 1,
            literal=ctx.fmt_lit(candidate),
        )
        next_assign = dict(current_assign)
        next_assign[abs(candidate)] = candidate > 0
        next_clauses = _simplify_with_literal(simplified, candidate)
        if next_clauses is None:
            ctx.log(
                "conflict",
                f"Immediate conflict assuming {ctx.fmt_lit(candidate)}.",
                depth + 1,
                literal=ctx.fmt_lit(candidate),
            )
            continue

        result = _dpll_recursive(next_clauses, next_assign, ctx, depth + 1)
        if result is not None:
            return result
        ctx.log(
            "backtrack",
            f"Backtracking from {ctx.fmt_lit(candidate)}",
            depth + 1,
            literal=ctx.fmt_lit(candidate),
        )

    return None


def dpll_solve(
    clauses: Sequence[Clause],
    vm: VariableManager | None = None,
    use_pure_literal: bool = True,
    timeout_sec: float | None = 30.0,
    memory_limit_mb: float | None = None,
    record_trace: bool = False,
    max_trace_events: int = 200,
) -> DPLLResult:
    """Solve a CNF formula using self-implemented DPLL.

    Returns DPLLResult with status in {SAT, UNSAT, TIMEOUT, OUT_OF_MEMORY}.
    """
    deadline = (time.perf_counter() + timeout_sec) if timeout_sec is not None else None
    mem_bytes = int(memory_limit_mb * 1024 * 1024) if memory_limit_mb is not None else None

    # A memory limit must work even if the caller does not already have
    # tracemalloc enabled.  If tracing was already active, leave it active for
    # the caller (measure_resources owns it in that case).
    started_tracing = False
    if mem_bytes is not None and not tracemalloc.is_tracing():
        tracemalloc.start()
        started_tracing = True

    try:
        return _dpll_solve_with_context(
            clauses=clauses,
            vm=vm,
            use_pure_literal=use_pure_literal,
            deadline=deadline,
            mem_bytes=mem_bytes,
            record_trace=record_trace,
            max_trace_events=max_trace_events,
        )
    finally:
        if started_tracing:
            tracemalloc.stop()


def _dpll_solve_with_context(
    clauses: Sequence[Clause],
    vm: VariableManager | None,
    use_pure_literal: bool,
    deadline: float | None,
    mem_bytes: int | None,
    record_trace: bool,
    max_trace_events: int,
) -> DPLLResult:
    ctx = _DPLLContext(
        vm=vm,
        use_pure_literal=use_pure_literal,
        deadline=deadline,
        memory_limit_bytes=mem_bytes,
        record_trace=record_trace,
        max_trace_events=max_trace_events,
    )

    clause_list = list(clauses)
    if any(len(c) == 0 for c in clause_list):
        ctx.log("conflict", "Input CNF already contains an empty clause (⊥).", 0)
        ctx.log("unsat", "KB is unsatisfiable.", 0)
        return DPLLResult(status=Status.UNSAT, trace=ctx.trace)

    try:
        model = _dpll_recursive(clause_list, {}, ctx, depth=0)
    except SolverTimeoutError:
        ctx.log("timeout", "Solver timed out.", 0)
        return DPLLResult(
            status=Status.TIMEOUT,
            propagations=ctx.propagations,
            pure_literals=ctx.pure_literals,
            branches=ctx.branches,
            trace=ctx.trace,
        )
    except SolverMemoryError:
        ctx.log("out_of_memory", "Solver exceeded memory limit.", 0)
        return DPLLResult(
            status=Status.OUT_OF_MEMORY,
            propagations=ctx.propagations,
            pure_literals=ctx.pure_literals,
            branches=ctx.branches,
            trace=ctx.trace,
        )

    if model is None:
        ctx.log("unsat", "No satisfying assignment exists (proof by contradiction complete).", 0)
        return DPLLResult(
            status=Status.UNSAT,
            propagations=ctx.propagations,
            pure_literals=ctx.pure_literals,
            branches=ctx.branches,
            trace=ctx.trace,
        )

    return DPLLResult(
        status=Status.SAT,
        assignment=model,
        propagations=ctx.propagations,
        pure_literals=ctx.pure_literals,
        branches=ctx.branches,
        trace=ctx.trace,
    )
