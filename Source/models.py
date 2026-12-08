"""Data models, JSON schema definitions, and input validation for P04."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


VALID_CELL_CHARS = frozenset({"?", "F", "0", "1", "2", "3", "4", "5", "6", "7", "8"})


class Status(str, Enum):
    SAT = "SAT"
    UNSAT = "UNSAT"
    TIMEOUT = "TIMEOUT"
    OUT_OF_MEMORY = "OUT_OF_MEMORY"
    INVALID = "INVALID"


class CellConclusion(str, Enum):
    SAFE = "SAFE"
    MINE = "MINE"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class BoardInput:
    """Validated Minesweeper observation board."""

    grid: tuple[tuple[str, ...], ...]
    total_mines: int | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def height(self) -> int:
        return len(self.grid)

    @property
    def width(self) -> int:
        return len(self.grid[0]) if self.grid else 0

    def neighbors(self, r: int, c: int) -> list[tuple[int, int]]:
        result: list[tuple[int, int]] = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.height and 0 <= nc < self.width:
                    result.append((nr, nc))
        return result

    def unknown_cells(self) -> list[tuple[int, int]]:
        return [
            (r, c)
            for r in range(self.height)
            for c in range(self.width)
            if self.grid[r][c] == "?"
        ]


@dataclass
class TraceEvent:
    """Structured trace step usable for both CLI output and future GUI replay."""

    step: int
    action: str
    detail: str
    data: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "step": self.step,
            "action": self.action,
            "detail": self.detail,
        }
        if self.data:
            payload["data"] = self.data
        return payload


@dataclass
class CellEvidence:
    query_mine: str  # SAT | UNSAT | TIMEOUT | OUT_OF_MEMORY | N/A
    query_safe: str
    reason: str = ""
    trace: list[dict[str, Any]] = field(default_factory=list)
    kind: str = "SAT_QUERY"  # SAT_QUERY | ENUMERATION | LOCAL_RULE | N/A

    def to_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "query_mine": self.query_mine,
            "query_safe": self.query_safe,
            "kind": self.kind,
        }
        if self.reason:
            payload["reason"] = self.reason
        if self.trace:
            payload["trace"] = self.trace
        return payload


@dataclass
class CellInference:
    row: int
    col: int
    conclusion: CellConclusion
    evidence: CellEvidence

    def to_dict(self) -> dict[str, Any]:
        return {
            "row": self.row,
            "col": self.col,
            "conclusion": self.conclusion.value,
            "evidence": self.evidence.to_dict(),
        }


@dataclass
class SolverMetrics:
    num_variables: int = 0
    num_clauses: int = 0
    sat_calls: int = 0
    propagations: int = 0
    branches: int = 0
    time_ms: float = 0.0
    peak_ram_kb: float = 0.0
    # Some metrics are not defined for every algorithm (e.g. the exhaustive
    # backtracking baseline does not call SAT and does not count propagations).
    # They are serialized as null (N/A) instead of a misleading 0.
    sat_calls_applicable: bool = True
    propagations_applicable: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "num_variables": self.num_variables,
            "num_clauses": self.num_clauses,
            "sat_calls": self.sat_calls if self.sat_calls_applicable else None,
            "propagations": (
                self.propagations if self.propagations_applicable else None
            ),
            "branches": self.branches,
            "time_ms": round(self.time_ms, 3),
            "peak_ram_kb": round(self.peak_ram_kb, 3),
        }


@dataclass
class ValidationReport:
    checked: bool = False
    valid: bool | None = None
    details: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "checked": self.checked,
            "valid": self.valid,
            "details": self.details,
        }


@dataclass
class SolverOutput:
    algorithm: str
    status: Status
    board_size: tuple[int, int] | None = None
    total_mines: int | None = None
    inferences: dict[str, CellInference] = field(default_factory=dict)
    metrics: SolverMetrics = field(default_factory=SolverMetrics)
    validation: ValidationReport = field(default_factory=ValidationReport)
    trace: list[TraceEvent] = field(default_factory=list)
    error: str | None = None
    scope: str | None = None  # "full_kb" | "clue_only"
    complete: bool | None = None  # whether this run is a complete SAT/UNSAT decision
    board_unknown_count: int | None = None  # number of '?' cells in the input

    def to_dict(self, include_trace: bool = False) -> dict[str, Any]:
        safe_count = sum(
            1 for inf in self.inferences.values() if inf.conclusion == CellConclusion.SAFE
        )
        mine_count = sum(
            1 for inf in self.inferences.values() if inf.conclusion == CellConclusion.MINE
        )
        unknown_count = sum(
            1 for inf in self.inferences.values() if inf.conclusion == CellConclusion.UNKNOWN
        )
        payload: dict[str, Any] = {
            "algorithm": self.algorithm,
            "status": self.status.value,
            "error": self.error,
            "board_size": list(self.board_size) if self.board_size else None,
            "total_mines": self.total_mines,
            "inferences": {k: v.to_dict() for k, v in self.inferences.items()},
            "summary": {
                "safe_count": safe_count,
                "mine_count": mine_count,
                "unknown_count": unknown_count,
                "classified": self.status == Status.SAT,
                "board_unknown_count": self.board_unknown_count,
            },
            "metrics": self.metrics.to_dict(),
            "validation": self.validation.to_dict(),
        }
        if self.scope is not None:
            payload["scope"] = self.scope
        if self.complete is not None:
            payload["complete"] = self.complete
        if include_trace:
            payload["trace"] = [event.to_dict() for event in self.trace]
        return payload


class InputValidationError(ValueError):
    """Raised when the JSON input does not conform to the board schema."""


def parse_board_dict(data: Any) -> BoardInput:
    """Validate raw JSON object and return a BoardInput."""
    if not isinstance(data, dict):
        raise InputValidationError("Input JSON root must be an object.")

    if "board" not in data:
        raise InputValidationError("Missing required field: 'board'.")

    raw_board = data["board"]
    if not isinstance(raw_board, list) or len(raw_board) == 0:
        raise InputValidationError("'board' must be a non-empty list of row strings.")

    rows: list[tuple[str, ...]] = []
    expected_width: int | None = None
    for r_idx, row in enumerate(raw_board):
        if not isinstance(row, str) or len(row) == 0:
            raise InputValidationError(f"Row {r_idx} must be a non-empty string.")
        if expected_width is None:
            expected_width = len(row)
        elif len(row) != expected_width:
            raise InputValidationError(
                f"Row {r_idx} has length {len(row)}, expected {expected_width}."
            )
        for c_idx, ch in enumerate(row):
            if ch not in VALID_CELL_CHARS:
                raise InputValidationError(
                    f"Invalid character {ch!r} at ({r_idx}, {c_idx}). "
                    f"Allowed: '?', 'F', '0'..'8'."
                )
        rows.append(tuple(row))

    height = len(rows)
    width = expected_width or 0

    total_mines = data.get("total_mines", None)
    if total_mines is not None:
        if isinstance(total_mines, bool) or not isinstance(total_mines, int):
            raise InputValidationError("'total_mines' must be an integer or null.")
        if total_mines < 0 or total_mines > height * width:
            raise InputValidationError(
                f"'total_mines' ({total_mines}) must be between 0 and {height * width}."
            )

    metadata = {k: v for k, v in data.items() if k not in {"board", "total_mines"}}
    return BoardInput(grid=tuple(rows), total_mines=total_mines, metadata=metadata)


def load_board_file(path: str | Path) -> BoardInput:
    """Load and validate a board JSON file."""
    file_path = Path(path)
    if not file_path.exists():
        raise InputValidationError(f"Input file not found: {file_path}")
    try:
        with file_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise InputValidationError(f"Invalid JSON syntax: {exc}") from exc
    except UnicodeDecodeError as exc:
        raise InputValidationError(f"Input file is not valid UTF-8: {exc}") from exc
    except OSError as exc:
        raise InputValidationError(f"Cannot read input file: {exc}") from exc
    return parse_board_dict(data)
