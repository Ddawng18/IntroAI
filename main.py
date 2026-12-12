# -*- coding: utf-8 -*-
"""P04 - Minesweeper Logic Solver.

Cách dùng nhanh:
    python main.py gui                 mở giao diện Minesweeper
    python main.py selftest            kiểm tra các ví dụ trong đề
    python main.py solve --board tests/boards/b01_4x4_chac_chan.json
    python main.py run                 chạy toàn bộ bộ test, ghi outputs/
    python main.py demo                ba bảng mẫu tăng dần độ khó
    python main.py --help              xem đầy đủ các lệnh
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def _force_utf8() -> None:
    """Console Windows mặc định không in được tiếng Việt."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def main() -> int:
    _force_utf8()
    from Source.cli import main as cli_main
    if len(sys.argv) == 1:
        print(__doc__)
        return 0
    return cli_main(sys.argv[1:])


if __name__ == "__main__":
    sys.exit(main())
