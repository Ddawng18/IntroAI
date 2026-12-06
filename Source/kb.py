"""Propositional Knowledge Base builder for Minesweeper (P04)."""

from __future__ import annotations

from dataclasses import dataclass, field

from Source.cnf import (
    Clause,
    VariableManager,
    deduplicate_clauses,
    encode_exactly_k_sequential,
    encode_exactly_k_subset,
)
from Source.models import BoardInput

# Threshold above which ExactlyK uses Sinz Sequential Counter instead of subset enumeration.
SUBSET_ENCODING_MAX_VARS = 8


@dataclass
class KnowledgeBase:
    """CNF Knowledge Base constructed from a Minesweeper observation board."""

    board: BoardInput
    vm: VariableManager
    clauses: list[Clause]
    unknown_cells: list[tuple[int, int]]
    constrained_unknowns: set[tuple[int, int]]
    isolated_unknowns: set[tuple[int, int]]
    has_direct_contradiction: bool = False
    contradiction_reasons: list[str] = field(default_factory=list)
    local_encoding: str = "subset"
    total_mines_encoding: str = "none"

    @property
    def num_variables(self) -> int:
        return self.vm.num_variables

    @property
    def num_clauses(self) -> int:
        return len(self.clauses)


def build_kb(
    board: BoardInput,
    reduce_known_neighbors: bool = True,
) -> KnowledgeBase:
    """Build the propositional CNF Knowledge Base for a Minesweeper board.

    Rules encoded:
    1. Every opened cell (0..8) adds unit clause ¬M_r_c.
    2. Every flagged cell ('F') adds unit clause M_r_c.
    3. Every numbered cell k adds ExactlyK(neighbors, k). When reduce_known_neighbors=True,
       known safe/flagged neighbors are substituted first (logically equivalent under the
       unit clauses above, yielding a much smaller CNF).
    4. If total_mines T is provided, adds ExactlyK(unknown_cells, T - flagged_count) using
       Sequential Counter when there are > 8 unknown cells (or subset encoding for <= 8).
    """
    vm = VariableManager()
    raw_clauses: list[Clause] = []
    contradiction_reasons: list[str] = []

    unknown_cells: list[tuple[int, int]] = []
    flagged_cells: list[tuple[int, int]] = []
    numbered_cells: list[tuple[int, int, int]] = []

    # 1. Register primary variables M_r_c and add observation unit clauses.
    for r in range(board.height):
        for c in range(board.width):
            vid = vm.cell_var(r, c)
            ch = board.grid[r][c]
            if ch == "?":
                unknown_cells.append((r, c))
            elif ch == "F":
                flagged_cells.append((r, c))
                raw_clauses.append((vid,))
            else:
                # Opened numbered cell '0'..'8'
                clue = int(ch)
                numbered_cells.append((r, c, clue))
                raw_clauses.append((-vid,))

    constrained_unknowns: set[tuple[int, int]] = set()

    # 2. Encode ExactlyK for every numbered cell.
    for r, c, clue in numbered_cells:
        nbrs = board.neighbors(r, c)
        if reduce_known_neighbors:
            unknown_nbrs = [(nr, nc) for nr, nc in nbrs if board.grid[nr][nc] == "?"]
            flagged_nbrs = sum(1 for nr, nc in nbrs if board.grid[nr][nc] == "F")
            k_rem = clue - flagged_nbrs
            scope_vars = [vm.cell_var(nr, nc) for nr, nc in unknown_nbrs]
            constrained_unknowns.update(unknown_nbrs)

            if k_rem < 0 or k_rem > len(scope_vars):
                contradiction_reasons.append(
                    f"Cell ({r},{c}) has clue {clue}, {flagged_nbrs} flagged neighbors, "
                    f"and {len(scope_vars)} unknown neighbors (impossible)."
                )
                raw_clauses.append(())
            else:
                raw_clauses.extend(encode_exactly_k_subset(scope_vars, k_rem))
        else:
            scope_vars = [vm.cell_var(nr, nc) for nr, nc in nbrs]
            for nr, nc in nbrs:
                if board.grid[nr][nc] == "?":
                    constrained_unknowns.add((nr, nc))
            if clue > len(scope_vars):
                contradiction_reasons.append(
                    f"Cell ({r},{c}) has clue {clue} > {len(scope_vars)} valid neighbors."
                )
                raw_clauses.append(())
            else:
                raw_clauses.extend(encode_exactly_k_subset(scope_vars, clue))

    # 3. Optional total_mines constraint T.
    total_mines_encoding = "none"
    if board.total_mines is not None:
        rem_mines = board.total_mines - len(flagged_cells)
        unknown_vars = [vm.cell_var(r, c) for r, c in unknown_cells]
        constrained_unknowns.update(unknown_cells)

        if rem_mines < 0 or rem_mines > len(unknown_vars):
            contradiction_reasons.append(
                f"total_mines={board.total_mines} conflicts with {len(flagged_cells)} "
                f"flagged cells and {len(unknown_vars)} unknown cells."
            )
            raw_clauses.append(())
            total_mines_encoding = "direct_contradiction"
        elif len(unknown_vars) <= SUBSET_ENCODING_MAX_VARS:
            raw_clauses.extend(encode_exactly_k_subset(unknown_vars, rem_mines))
            total_mines_encoding = "subset"
        else:
            raw_clauses.extend(
                encode_exactly_k_sequential(unknown_vars, rem_mines, vm, tag="T")
            )
            total_mines_encoding = "sequential_counter"

    isolated_unknowns = set(unknown_cells) - constrained_unknowns
    clauses = deduplicate_clauses(raw_clauses)
    has_direct_contradiction = () in clauses or len(contradiction_reasons) > 0

    return KnowledgeBase(
        board=board,
        vm=vm,
        clauses=clauses,
        unknown_cells=unknown_cells,
        constrained_unknowns=constrained_unknowns,
        isolated_unknowns=isolated_unknowns,
        has_direct_contradiction=has_direct_contradiction,
        contradiction_reasons=contradiction_reasons,
        local_encoding="subset",
        total_mines_encoding=total_mines_encoding,
    )
