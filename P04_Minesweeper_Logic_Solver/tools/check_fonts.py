"""Kiểm tra mọi ký tự trong Report.docx có nằm trong bảng mã Times New Roman.

Dùng để bảo đảm báo cáo chỉ dùng một font duy nhất (yêu cầu trình bày).
    python tools/check_fonts.py [Report.docx]
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from docx import Document                        # noqa: E402
from Source.console import setup_console          # noqa: E402

setup_console()

FONT_PATH = Path(r"C:\Windows\Fonts\times.ttf")


def tnr_codepoints() -> set[int]:
    from fontTools.ttLib import TTFont

    font = TTFont(str(FONT_PATH))
    points: set[int] = set()
    for table in font["cmap"].tables:
        points |= set(table.cmap.keys())
    return points


def all_text(doc) -> str:
    chunks = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    chunks.append(paragraph.text)
    return "\n".join(chunks)


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "Report.docx")
    doc = Document(str(path))
    text = all_text(doc)
    coverage = tnr_codepoints()
    missing = Counter(ch for ch in text
                      if ord(ch) > 127 and ord(ch) not in coverage)
    if not missing:
        print(f"OK — mọi ký tự trong {path.name} đều có trong Times New Roman.")
        return 0
    print(f"{path.name}: {sum(missing.values())} ký tự không có trong TNR:")
    for ch, count in missing.most_common():
        print(f"  U+{ord(ch):04X} {ch!r} × {count}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
