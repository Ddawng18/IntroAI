"""Đo thời gian và bộ nhớ đỉnh cho mỗi lần chạy.

Dùng ``psutil`` (nếu có) để lấy RSS thật của tiến trình; nếu không có thì
dùng ``tracemalloc`` (chỉ đếm cấp phát của Python) và ghi rõ phương pháp.
"""

from __future__ import annotations

import threading
import time
import tracemalloc
from dataclasses import dataclass, field

try:                                  # pragma: no cover - phụ thuộc môi trường
    import psutil
    _HAS_PSUTIL = True
except Exception:                     # pragma: no cover
    psutil = None
    _HAS_PSUTIL = False


@dataclass
class RunMetrics:
    elapsed_ms: float = 0.0
    peak_ram_mb: float = 0.0
    ram_method: str = "psutil-rss" if _HAS_PSUTIL else "tracemalloc"
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {"elapsed_ms": round(self.elapsed_ms, 2),
                "peak_ram_mb": round(self.peak_ram_mb, 3),
                "ram_method": self.ram_method,
                **self.extra}


class MemorySampler:
    """Lấy mẫu RSS đỉnh trong lúc chạy (thread nền, chu kỳ 5 ms)."""

    def __init__(self, interval_s: float = 0.005) -> None:
        self.interval_s = interval_s
        self.peak_bytes = 0
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._proc = psutil.Process() if _HAS_PSUTIL else None
        self._tracer_started = False

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                rss = self._proc.memory_info().rss
                if rss > self.peak_bytes:
                    self.peak_bytes = rss
            except Exception:
                pass
            self._stop.wait(self.interval_s)

    def __enter__(self) -> "MemorySampler":
        if self._proc is not None:
            self.peak_bytes = self._proc.memory_info().rss
            self._thread = threading.Thread(target=self._loop, daemon=True)
            self._thread.start()
        else:                                   # pragma: no cover
            tracemalloc.start()
            self._tracer_started = True
        return self

    def __exit__(self, *exc) -> None:
        if self._thread is not None:
            self._stop.set()
            self._thread.join(timeout=1.0)
            try:
                rss = self._proc.memory_info().rss
                self.peak_bytes = max(self.peak_bytes, rss)
            except Exception:
                pass
        elif self._tracer_started:              # pragma: no cover
            current, peak = tracemalloc.get_traced_memory()
            self.peak_bytes = peak
            tracemalloc.stop()

    @property
    def peak_mb(self) -> float:
        return self.peak_bytes / (1024 * 1024)


def measure(fn, *args, **kwargs) -> tuple[object, RunMetrics]:
    """Chạy ``fn`` và trả về (kết quả, metrics)."""
    sampler = MemorySampler()
    t0 = time.perf_counter()
    with sampler:
        result = fn(*args, **kwargs)
    elapsed = (time.perf_counter() - t0) * 1000.0
    return result, RunMetrics(elapsed_ms=elapsed, peak_ram_mb=sampler.peak_mb)


def rss_mb() -> float:
    """RSS hiện tại (MB) — dùng cho dòng log."""
    if _HAS_PSUTIL:
        return psutil.Process().memory_info().rss / (1024 * 1024)
    return 0.0
