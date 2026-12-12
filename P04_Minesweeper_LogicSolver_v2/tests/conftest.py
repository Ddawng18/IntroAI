# -*- coding: utf-8 -*-
"""Cấu hình pytest: thêm thư mục gốc dự án vào đường dẫn import."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
