#!/usr/bin/env python3
"""Mở giao diện đồ hoạ của P04 (tiện cho việc bấm đúp / chạy trực tiếp).

    python gui.py
    python gui.py --board tests/boards/b11_8x8_ngau_nhien.json

Tương đương ``python main.py gui``.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from Source.console import setup_console          # noqa: E402

setup_console()

from Source.gui import run                        # noqa: E402


def main() -> int:
    board = None
    if "--board" in sys.argv:
        index = sys.argv.index("--board")
        if index + 1 < len(sys.argv):
            board = sys.argv[index + 1]
    run(board=board)
    return 0


if __name__ == "__main__":
    sys.exit(main())
