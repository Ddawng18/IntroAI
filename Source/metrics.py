"""Resource measurement helpers (wall-clock time and peak RAM)."""

from __future__ import annotations

import time
import tracemalloc
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Iterator


class SolverTimeoutError(Exception):
    """Raised when a solver exceeds the configured time limit."""


class SolverMemoryError(Exception):
    """Raised when a solver exceeds the configured memory limit."""


@dataclass
class ResourceSnapshot:
    time_ms: float = 0.0
    peak_ram_kb: float = 0.0


@contextmanager
def measure_resources() -> Iterator[ResourceSnapshot]:
    """Measure elapsed wall-clock time (ms) and peak Python memory (KB)."""
    snapshot = ResourceSnapshot()
    was_tracing = tracemalloc.is_tracing()
    if not was_tracing:
        tracemalloc.start()
    else:
        tracemalloc.reset_peak()

    start_time = time.perf_counter()
    try:
        yield snapshot
    finally:
        elapsed = time.perf_counter() - start_time
        _, peak_bytes = tracemalloc.get_traced_memory()
        if not was_tracing:
            tracemalloc.stop()
        snapshot.time_ms = elapsed * 1000.0
        snapshot.peak_ram_kb = peak_bytes / 1024.0
