"""Independent assignment validator for Minesweeper boards (P04)."""

from __future__ import annotations

from typing import Sequence

from Source.models import (
    BoardInput,
    CellConclusion,
    SolverOutput,
    Status,
    ValidationReport,
)


def validate_assignment(
    board: BoardInput,
    assignment: dict[str, bool],
) -> tuple[bool, str | None]:
    """Validate a complete cell assignment against all board observations and clues.

    Checks:
    1. Every opened cell ('0'..'8') must have M_r_c == False.
    2. Every flagged cell ('F') must have M_r_c == True.
    3. Every numbered cell k must have exactly k mines among its valid neighbors.
    4. If board.total_mines is specified, total mines across the board must equal it.
    """
    total_mines_found = 0

    for r in range(board.height):
        for c in range(board.width):
            key = f"M_{r}_{c}"
            if key not in assignment:
                return False, f"Missing variable {key} in assignment."
            is_mine = bool(assignment[key])
            if is_mine:
                total_mines_found += 1

            ch = board.grid[r][c]
            if ch == "F" and not is_mine:
                return False, f"Flagged cell ({r},{c}) assigned False (not mine)."
            if ch not in ("?", "F") and is_mine:
                return False, f"Opened cell ({r},{c})='{ch}' assigned True (mine)."

    for r in range(board.height):
        for c in range(board.width):
            ch = board.grid[r][c]
            if ch in ("?", "F"):
                continue
            clue = int(ch)
            mine_neighbors = sum(
                1 for nr, nc in board.neighbors(r, c) if assignment[f"M_{nr}_{nc}"]
            )
            if mine_neighbors != clue:
                return (
                    False,
                    f"Clue mismatch at ({r},{c}): expected {clue}, got {mine_neighbors}.",
                )

    if board.total_mines is not None and total_mines_found != board.total_mines:
        return (
            False,
            f"Total mines mismatch: expected {board.total_mines}, got {total_mines_found}.",
        )

    return True, None


def validate_witness_models(
    board: BoardInput,
    models: Sequence[dict[str, bool]],
) -> ValidationReport:
    """Validate every witness assignment returned during a solver run."""
    if not models:
        return ValidationReport(
            checked=False,
            valid=None,
            details="No SAT witness models to validate (UNSAT/TIMEOUT or a non-SAT baseline).",
        )

    for idx, model in enumerate(models):
        ok, err = validate_assignment(board, model)
        if not ok:
            return ValidationReport(
                checked=True,
                valid=False,
                details=f"Witness model #{idx + 1} failed validation: {err}",
            )

    return ValidationReport(
        checked=True,
        valid=True,
        details=f"Validated {len(models)} witness assignment(s) against all clues.",
    )


def validate_run(
    board: BoardInput,
    output: SolverOutput,
    models: Sequence[dict[str, bool]],
) -> ValidationReport:
    """Validate witnesses and the reported cell conclusions for a SAT run.

    UNSAT/TIMEOUT/OUT_OF_MEMORY and incomplete local runs produce no
    conclusion that a witness validator can confirm, so their validation
    status is explicitly N/A rather than a misleading PASS.

    For a SAT run, every returned witness must satisfy the original board
    (opened cells false, flags true, every clue count, and T), and every
    SAFE/MINE conclusion must agree with every returned witness.  UNKNOWN
    conclusions are not required to show both values in the witness sample:
    backtracking deliberately caps the number of stored models.
    """
    if output.status != Status.SAT:
        return ValidationReport(
            checked=False,
            valid=None,
            details=f"No validation: solver status is {output.status.value}.",
        )
    if not models:
        return ValidationReport(
            checked=False,
            valid=None,
            details="No witness models were returned for this SAT result.",
        )

    witness_report = validate_witness_models(board, models)
    if witness_report.valid is not True:
        return witness_report

    for key, inference in output.inferences.items():
        var_key = f"M_{inference.row}_{inference.col}"
        values = {bool(model[var_key]) for model in models if var_key in model}
        if not values:
            return ValidationReport(
                checked=True,
                valid=False,
                details=f"Conclusion {key} has no witnessed value in the returned models.",
            )
        if inference.conclusion == CellConclusion.SAFE and True in values:
            return ValidationReport(
                checked=True,
                valid=False,
                details=(
                    f"Conclusion {key}=SAFE contradicts a returned witness "
                    f"with {var_key}=True."
                ),
            )
        if inference.conclusion == CellConclusion.MINE and False in values:
            return ValidationReport(
                checked=True,
                valid=False,
                details=(
                    f"Conclusion {key}=MINE contradicts a returned witness "
                    f"with {var_key}=False."
                ),
            )

    return ValidationReport(
        checked=True,
        valid=True,
        details=(
            f"Validated {len(models)} witness assignment(s) against all clues, "
            f"flags and T; {len(output.inferences)} cell conclusion(s) agree "
            "with the witness sample."
        ),
    )
