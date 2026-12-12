# -*- coding: utf-8 -*-
"""Đo thời gian và bộ nhớ đỉnh cho từng lần chạy."""

import time
import tracemalloc
from contextlib import contextmanager
from dataclasses import dataclass


@dataclass
class Measurement:
    """Kết quả đo của một khối lệnh."""

    seconds: float = 0.0
    peak_ram_mb: float = 0.0


@contextmanager
def measure():
    """Đo thời gian chạy và đỉnh bộ nhớ Python cấp phát trong khối."""
    result = Measurement()
    tracemalloc.start()
    tracemalloc.clear_traces()
    started = time.perf_counter()
    try:
        yield result
    finally:
        result.seconds = time.perf_counter() - started
        current, peak = tracemalloc.get_traced_memory()
        result.peak_ram_mb = peak / (1024.0 * 1024.0)
        tracemalloc.stop()


def format_seconds(value: float) -> str:
    if value < 1.0:
        return "%.1f ms" % (value * 1000.0)
    return "%.2f s" % value


def format_mb(value: float) -> str:
    if value < 1.0:
        return "%.3f MB" % value
    return "%.2f MB" % value
