"""Propositional variable management and CNF encodings for ExactlyK constraints.

Supports:
1. Subset (binomial) enumeration for small scopes (e.g., <= 8 Minesweeper neighbors).
2. Sinz (2005) Sequential Counter cardinality encoding for large scopes (e.g., total_mines T).
"""

from __future__ import annotations

from itertools import combinations
from typing import Iterable, Sequence

Clause = tuple[int, ...]


class VariableManager:
    """Bidirectional mapping between variable names and positive DIMACS-style integer IDs."""

    def __init__(self) -> None:
        self._name_to_id: dict[str, int] = {}
        self._id_to_name: dict[int, str] = {}
        self._primary_ids: set[int] = set()

    def get_or_create(self, name: str, primary: bool = True) -> int:
        vid = self._name_to_id.get(name)
        if vid is None:
            vid = len(self._name_to_id) + 1
            self._name_to_id[name] = vid
            self._id_to_name[vid] = name
            if primary:
                self._primary_ids.add(vid)
        return vid

    def cell_var(self, row: int, col: int) -> int:
        return self.get_or_create(f"M_{row}_{col}", primary=True)

    def new_aux(self, name: str) -> int:
        return self.get_or_create(name, primary=False)

    def var_name(self, vid: int) -> str:
        return self._id_to_name[abs(vid)]

    def is_primary(self, vid: int) -> bool:
        return abs(vid) in self._primary_ids

    @property
    def num_variables(self) -> int:
        return len(self._name_to_id)

    @property
    def primary_variable_ids(self) -> set[int]:
        return set(self._primary_ids)

    def format_literal(self, lit: int) -> str:
        name = self._id_to_name.get(abs(lit), f"v{abs(lit)}")
        return name if lit > 0 else f"¬{name}"

    def format_clause(self, clause: Clause) -> str:
        if not clause:
            return "⊥"
        return "(" + " ∨ ".join(self.format_literal(lit) for lit in clause) + ")"


def encode_at_most_k_subset(literals: Sequence[int], k: int) -> list[Clause]:
    """Encode AtMostK(literals, k) using subset enumeration.

    In every subset of size (k + 1), at least one literal must be False.
    """
    n = len(literals)
    if k < 0:
        return [()]  # Unsatisfiable
    if k >= n:
        return []  # Trivially satisfied
    if k == 0:
        return [(-lit,) for lit in literals]

    return [
        tuple(-lit for lit in combo)
        for combo in combinations(literals, k + 1)
    ]


def encode_at_least_k_subset(literals: Sequence[int], k: int) -> list[Clause]:
    """Encode AtLeastK(literals, k) using subset enumeration.

    In every subset of size (n - k + 1), at least one literal must be True.
    """
    n = len(literals)
    if k <= 0:
        return []  # Trivially satisfied
    if k > n:
        return [()]  # Unsatisfiable
    if k == n:
        return [(lit,) for lit in literals]

    return [
        tuple(combo)
        for combo in combinations(literals, n - k + 1)
    ]


def encode_exactly_k_subset(literals: Sequence[int], k: int) -> list[Clause]:
    """Encode ExactlyK(literals, k) = AtLeastK(literals, k) ∧ AtMostK(literals, k)."""
    n = len(literals)
    if k < 0 or k > n:
        return [()]
    if k == 0:
        return [(-lit,) for lit in literals]
    if k == n:
        return [(lit,) for lit in literals]

    clauses = encode_at_least_k_subset(literals, k)
    clauses.extend(encode_at_most_k_subset(literals, k))
    return clauses


def encode_at_most_k_sequential(
    literals: Sequence[int],
    k: int,
    vm: VariableManager,
    tag: str,
) -> list[Clause]:
    """Encode AtMostK(literals, k) via Sinz (2005) Sequential Counter in O(n*k) clauses."""
    n = len(literals)
    if k < 0:
        return [()]
    if k >= n:
        return []
    if k == 0:
        return [(-lit,) for lit in literals]

    # Auxiliary variables s[i][j] for i in 1..n-1, j in 1..k
    # Meaning: if at least j of literals[0..i-1] are True, then s[i][j] must be True.
    def s(i: int, j: int) -> int:
        return vm.new_aux(f"S_{tag}_{i}_{j}")

    clauses: list[Clause] = []

    # Base step (i = 1, corresponding to literals[0])
    clauses.append((-literals[0], s(1, 1)))
    for j in range(2, k + 1):
        clauses.append((-s(1, j),))

    # Inductive steps (i = 2..n-1, corresponding to literals[i - 1])
    for i in range(2, n):
        xi = literals[i - 1]
        clauses.append((-xi, s(i, 1)))
        clauses.append((-s(i - 1, 1), s(i, 1)))
        for j in range(2, k + 1):
            clauses.append((-xi, -s(i - 1, j - 1), s(i, j)))
            clauses.append((-s(i - 1, j), s(i, j)))
        clauses.append((-xi, -s(i - 1, k)))

    # Final element (i = n, corresponding to literals[n - 1])
    clauses.append((-literals[n - 1], -s(n - 1, k)))
    return clauses


def encode_exactly_k_sequential(
    literals: Sequence[int],
    k: int,
    vm: VariableManager,
    tag: str,
) -> list[Clause]:
    """Encode ExactlyK(literals, k) using Sequential Counter for both bounds.

    Uses duality: AtLeastK(X, k) <=> AtMostK(¬X, n - k).
    """
    n = len(literals)
    if k < 0 or k > n:
        return [()]
    if k == 0:
        return [(-lit,) for lit in literals]
    if k == n:
        return [(lit,) for lit in literals]

    clauses = encode_at_most_k_sequential(literals, k, vm, tag=f"{tag}_am")
    negated = [-lit for lit in literals]
    clauses.extend(encode_at_most_k_sequential(negated, n - k, vm, tag=f"{tag}_al"))
    return clauses


def deduplicate_clauses(clauses: Iterable[Clause]) -> list[Clause]:
    """Remove duplicate clauses while preserving order."""
    seen: set[Clause] = set()
    unique: list[Clause] = []
    for clause in clauses:
        # Sort literals inside each clause for canonical deduplication
        canonical = tuple(sorted(set(clause)))
        # Skip tautological clauses containing both v and -v
        if any(-lit in canonical for lit in canonical):
            continue
        if canonical not in seen:
            seen.add(canonical)
            unique.append(canonical)
    return unique
