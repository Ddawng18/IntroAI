"""Thiết lập console UTF-8 (cần cho Windows khi in tiếng Việt).

Console Windows mặc định dùng code page 437/1252 nên in chữ có dấu sẽ ném
``UnicodeEncodeError``. Hàm ``setup_console()`` chuyển code page sang UTF-8 và
cấu hình lại stdout/stderr; gọi một lần ở đầu mỗi điểm vào (main.py, tools/*).
"""

from __future__ import annotations

import os
import sys


def setup_console() -> None:
    """Chuyển console sang UTF-8 nếu có thể; không làm gì nếu không cần."""
    if os.name == "nt":
        try:
            os.system("chcp 65001 > nul 2>&1")
        except Exception:
            pass
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name, None)
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
