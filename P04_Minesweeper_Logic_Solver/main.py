#!/usr/bin/env python3
"""P04 — Minesweeper Logic Solver.

Điểm vào duy nhất của chương trình:

    python main.py solve    --input tests/boards/b02_3x2_mau_1_2_1.json
    python main.py batch    --dir tests/boards --out outputs
    python main.py compare  --dir tests/boards
    python main.py demo
    python main.py selftest

Xem README.md để biết định dạng input và cách đọc kết quả.
"""

from __future__ import annotations

import sys

from Source.console import setup_console

setup_console()                     # in được tiếng Việt trên console Windows

from Source.cli import main        # noqa: E402  (phải sau setup_console)

if __name__ == "__main__":
    sys.exit(main())
