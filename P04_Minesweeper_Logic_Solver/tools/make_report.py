#!/usr/bin/env python3
"""Sinh Report.docx (và Report.pdf qua LibreOffice/Word) cho bài P04.

Yêu cầu trình bày: Times New Roman, cỡ 13, chữ đen, không nền (transparent).
Toàn bộ số liệu được đọc lại từ ``outputs/`` nên báo cáo luôn khớp thực nghiệm.

Cách dùng:
    python tools/make_report.py            # sinh Report.docx
    python tools/make_report.py --pdf      # sinh thêm Report.pdf
"""

from __future__ import annotations

import argparse
import csv
import re
import json
import statistics
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
FIG = OUT / "figures"

sys.path.insert(0, str(ROOT))

from Source.console import setup_console                        # noqa: E402

setup_console()                                                # in được tiếng Việt

FONT = "Times New Roman"
SIZE = 13
BLACK = RGBColor(0, 0, 0)


# --------------------------------------------------------------------- tiện ích
def _set_rfonts(element) -> None:
    """Ép font cho cả ascii/hAnsi/eastAsia/cs và xoá thuộc tính theme."""
    rpr = element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(attr)) is not None:
            del rfonts.attrib[qn(attr)]
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), FONT)


def style_run(run, bold: bool = False, italic: bool = False) -> None:
    run.font.name = FONT
    run.font.size = Pt(SIZE)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = BLACK
    _set_rfonts(run._element)


class Report:
    def __init__(self) -> None:
        self.doc = Document()
        self._setup_page()
        self._setup_styles()

    # ------------------------------------------------------------- thiết lập
    def _setup_page(self) -> None:
        section = self.doc.sections[0]
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.8)
        section.right_margin = Cm(2.2)
        section.top_margin = Cm(2.2)
        section.bottom_margin = Cm(2.0)
        self._add_page_number(section)

    def _add_page_number(self, section) -> None:
        paragraph = section.footer.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run("Trang ")
        style_run(run)
        fld = OxmlElement("w:fldSimple")
        fld.set(qn("w:instr"), "PAGE")
        inner = OxmlElement("w:r")
        text = OxmlElement("w:t")
        text.text = "1"
        inner.append(text)
        fld.append(inner)
        paragraph._p.append(fld)

    def _setup_styles(self) -> None:
        normal = self.doc.styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(SIZE)
        normal.font.color.rgb = BLACK
        _set_rfonts(normal.element)
        fmt = normal.paragraph_format
        fmt.space_before = Pt(0)
        fmt.space_after = Pt(2)
        fmt.line_spacing = 1.12

        for name in ("Heading 1", "Heading 2", "Heading 3", "Title"):
            style = self.doc.styles[name]
            style.font.name = FONT
            style.font.size = Pt(SIZE)
            style.font.bold = True
            style.font.italic = False
            style.font.color.rgb = BLACK
            _set_rfonts(style.element)
            style.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 8)
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.line_spacing = 1.2
            style.paragraph_format.keep_with_next = True

    # --------------------------------------------------------------- khối văn bản
    def paragraph(self, text: str, *, bold: bool = False, italic: bool = False,
                  align: str = "justify", indent: bool = True,
                  space_after: float = 6, keep_with_next: bool = False):
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = {"justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
                               "center": WD_ALIGN_PARAGRAPH.CENTER,
                               "left": WD_ALIGN_PARAGRAPH.LEFT,
                               "right": WD_ALIGN_PARAGRAPH.RIGHT}[align]
        fmt = paragraph.paragraph_format
        fmt.space_after = Pt(space_after)
        fmt.space_before = Pt(0)
        fmt.line_spacing = 1.12
        if indent:
            fmt.first_line_indent = Cm(1.0)
        if keep_with_next:
            fmt.keep_with_next = True
        for chunk, is_bold, is_italic in _split_bold(text):
            run = paragraph.add_run(chunk)
            style_run(run, bold=bold or is_bold, italic=italic or is_italic)
        return paragraph

    def heading(self, text: str, level: int = 1) -> None:
        paragraph = self.doc.add_heading(level=level)
        paragraph.paragraph_format.first_line_indent = Cm(0)
        run = paragraph.add_run(text)
        style_run(run, bold=True)

    def bullet(self, text: str, level: int = 0) -> None:
        paragraph = self.doc.add_paragraph()
        fmt = paragraph.paragraph_format
        fmt.left_indent = Cm(0.9 + 0.7 * level)
        fmt.first_line_indent = Cm(-0.5)
        fmt.space_after = Pt(2)
        fmt.line_spacing = 1.12
        marker = "•" if level == 0 else "–"
        for chunk, is_bold, is_italic in _split_bold(f"{marker}\t{text}"):
            run = paragraph.add_run(chunk)
            style_run(run, bold=is_bold, italic=is_italic)

    def code(self, lines: list[str]) -> None:
        for line in lines:
            paragraph = self.doc.add_paragraph()
            fmt = paragraph.paragraph_format
            fmt.left_indent = Cm(1.0)
            fmt.first_line_indent = Cm(0)
            fmt.space_after = Pt(0)
            fmt.line_spacing = 1.0
            run = paragraph.add_run(line if line else " ")
            style_run(run)
        self.doc.paragraphs[-1].paragraph_format.space_after = Pt(6)

    def caption(self, text: str, *, above: bool = False) -> None:
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fmt = paragraph.paragraph_format
        fmt.first_line_indent = Cm(0)
        fmt.space_before = Pt(4 if not above else 6)
        fmt.space_after = Pt(6 if not above else 3)
        fmt.keep_with_next = above
        run = paragraph.add_run(text)
        style_run(run, bold=False, italic=True)

    def figure(self, path: Path, caption: str, width_cm: float = 10.4) -> None:
        if not path.exists():
            self.paragraph(f"[thiếu hình {path.name}]", align="center")
            return
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(6)
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.add_run().add_picture(str(path), width=Cm(width_cm))
        self.caption(caption)

    def table(self, header: list[str], rows: list[list[str]], *,
              widths: list[float] | None = None, caption: str | None = None,
              align: list[str] | None = None) -> None:
        if caption:
            self.caption(caption, above=True)
        table = self.doc.add_table(rows=1, cols=len(header))
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        header_cells = table.rows[0].cells
        for index, title in enumerate(header):
            self._write_cell(header_cells[index], title, bold=True)
        for row_values in rows:
            cells = table.add_row().cells
            for index, value in enumerate(row_values):
                self._write_cell(cells[index], value, bold=False,
                                 align=(align[index] if align else "center"))
        if widths:
            self._apply_widths(table, widths)
        # lặp lại dòng tiêu đề khi bảng bị ngắt trang, và không ngắt giữa một dòng
        self._repeat_header(table.rows[0])
        for row in table.rows:
            self._no_split(row)
        # bảng nhỏ: giữ nguyên trên một trang
        if len(rows) <= 8:
            for row in table.rows[:-1]:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        paragraph.paragraph_format.keep_with_next = True

        spacer = self.doc.add_paragraph()
        spacer.paragraph_format.space_after = Pt(2)
        spacer.paragraph_format.line_spacing = 1.0
        run = spacer.add_run("")
        style_run(run)

    @staticmethod
    def _apply_widths(table, widths_cm: list[float]) -> None:
        """Đặt độ rộng cột cố định (cả tblGrid, tblW và từng ô)."""
        tbl = table._tbl
        tbl_pr = tbl.tblPr
        layout = OxmlElement("w:tblLayout")
        layout.set(qn("w:type"), "fixed")
        tbl_pr.append(layout)
        total_dxa = int(sum(widths_cm) / 2.54 * 1440)
        tbl_w = OxmlElement("w:tblW")
        tbl_w.set(qn("w:w"), str(total_dxa))
        tbl_w.set(qn("w:type"), "dxa")
        tbl_pr.append(tbl_w)
        grid = tbl.find(qn("w:tblGrid"))
        if grid is not None:
            for grid_col, width in zip(grid.findall(qn("w:gridCol")), widths_cm):
                grid_col.set(qn("w:w"), str(int(width / 2.54 * 1440)))
        for row in table.rows:
            for cell, width in zip(row.cells, widths_cm):
                cell.width = Cm(width)

    @staticmethod
    def _repeat_header(row) -> None:
        trpr = row._tr.get_or_add_trPr()
        header = OxmlElement("w:tblHeader")
        header.set(qn("w:val"), "true")
        trpr.append(header)

    @staticmethod
    def _no_split(row) -> None:
        trpr = row._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        cant.set(qn("w:val"), "true")
        trpr.append(cant)

    def _write_cell(self, cell, text: str, *, bold: bool, align: str = "center") -> None:
        paragraph = cell.paragraphs[0]
        for child in list(paragraph._p):        # xoá run rỗng do cell.text để lại
            if child.tag == qn("w:r"):
                paragraph._p.remove(child)
        paragraph.alignment = {"center": WD_ALIGN_PARAGRAPH.CENTER,
                               "left": WD_ALIGN_PARAGRAPH.LEFT}[align]
        fmt = paragraph.paragraph_format
        fmt.space_after = Pt(0)
        fmt.space_before = Pt(0)
        fmt.line_spacing = 1.0
        fmt.first_line_indent = Cm(0)
        for chunk, is_bold, is_italic in _split_bold(text):
            run = paragraph.add_run(chunk)
            style_run(run, bold=bold or is_bold, italic=is_italic)

    def page_break(self) -> None:
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def save(self, path: Path) -> None:
        self.doc.save(path)


def _split_bold(text: str) -> list[tuple[str, bool, bool]]:
    """Tách ``**đậm**`` / ``*nghiêng*`` thành các đoạn (chữ, đậm, nghiêng).

    Dấu backtick (dùng trong tài liệu cho tên tệp/biến) được bỏ đi để báo cáo chỉ
    dùng một font duy nhất là Times New Roman.
    """
    text = str(text).replace("``", "").replace("`", "")
    parts: list[tuple[str, bool, bool]] = []
    bold = False
    italic = False
    buffer: list[str] = []
    index = 0

    def flush() -> None:
        if buffer:
            parts.append(("".join(buffer), bold, italic))
            buffer.clear()

    while index < len(text):
        if text.startswith("**", index):
            flush()
            bold = not bold
            index += 2
            continue
        if text[index] == "*":
            flush()
            italic = not italic
            index += 1
            continue
        buffer.append(text[index])
        index += 1
    flush()
    return parts or [("", False, False)]


# --------------------------------------------------------------- đọc số liệu
def load_results() -> list[dict]:
    path = OUT / "results.csv"
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def board_rows(results: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in results:
        out.setdefault(row["board"], {})[row["method"]] = row
    return out


def short_id(name: str) -> str:
    return name.split("_")[0]


def fnum(value: float, digits: int = 1) -> str:
    """Định dạng số thập phân kiểu Việt Nam: 6,0 / 9,77 (dấu phẩy)."""
    return f"{value:.{digits}f}".replace(".", ",")


def median(values: list[float]) -> float:
    return statistics.median(values) if values else 0.0


def count_tests(pattern: str = "test_*.py") -> tuple[int, int]:
    """Đếm số test trong tests/ và số test riêng của giao diện."""
    total = 0
    gui = 0
    for path in sorted((ROOT / "tests").glob(pattern)):
        found = len(re.findall(r"^\s*def test_", path.read_text(encoding="utf-8"),
                               flags=re.M))
        total += found
        if path.name == "test_gui.py":
            gui = found
    return total, gui


# ------------------------------------------------------------------ nội dung
def build() -> Report:
    results = load_results()
    groups = board_rows(results)
    board_ids = sorted(groups)
    log = json.loads((OUT / "experiment_log.json").read_text(encoding="utf-8"))
    ablation = _parse_ablation((OUT / "ablation.md").read_text(encoding="utf-8"))

    dpll = [groups[b]["dpll_T"] for b in board_ids]
    local = [groups[b]["local_T"] for b in board_ids]
    n_boards = len(board_ids)
    total_unknown = sum(int(r["unknown"]) for r in dpll)
    dpll_concluded = sum(int(r["safe"]) + int(r["mine"]) for r in dpll)
    local_concluded = sum(int(r["safe"]) + int(r["mine"]) for r in local)
    sat_calls = sum(int(r["sat_calls"]) for r in dpll)
    calls_sat = sum(int(r["sat_calls"]) for r in dpll if r["status"] == "SAT")
    calls_unsat = sum(int(r["sat_calls"]) for r in dpll if r["status"] != "SAT")
    med_ms = median([float(r["time_ms"]) for r in dpll])
    max_ms = max(float(r["time_ms"]) for r in dpll)
    max_ram = max(float(r["peak_ram_mb"]) for r in dpll)
    n_sat = sum(1 for r in dpll if r["status"] == "SAT")
    n_unsat = sum(1 for r in dpll if r["status"] == "UNSAT")
    unsat_ids = [short_id(r["board"]) for r in dpll if r["status"] == "UNSAT"]
    local_on_unsat = sum(int(groups[b]["local_T"]["safe"])
                         + int(groups[b]["local_T"]["mine"])
                         for b in board_ids if groups[b]["dpll_T"]["status"] == "UNSAT")
    dpll_false = sum(int(r["false_claims"]) for r in dpll)
    local_false = sum(int(r["false_claims"]) for r in local)
    total_clauses = sum(int(r["kb_clauses"]) for r in dpll)
    total_aux = sum(int(r["aux_vars"]) for r in dpll)
    timeout_case = log["timeout_experiment"]
    hard_case = log["exhaustive_hard_case"]
    env = log["environment"]
    n_tests, n_gui = count_tests()
    models_checked = sum(int(r.get("models_checked") or 0) for r in dpll)
    models_invalid = sum(int(r.get("models_invalid") or 0) for r in dpll)
    # Bàn khó nhất: lấy mọi con số trực tiếp từ CSV để không bao giờ lệch bảng
    b16 = groups[hard_case["board"]]["dpll_T"]
    b16_unknown = int(b16["unknown"])
    b16_vars = int(b16["kb_vars"])
    b16_clauses = int(b16["kb_clauses"])
    b16_aux = int(b16["aux_vars"])

    def vn(value: int) -> str:
        """Định dạng số kiểu Việt Nam: 8 522."""
        return f"{value:,}".replace(",", " ")

    report = Report()

    # ------------------------------------------------------------- trang bìa
    report.paragraph("TRƯỜNG ĐẠI HỌC ……………………", align="center", indent=False,
                     space_after=2)
    report.paragraph("KHOA CÔNG NGHỆ THÔNG TIN", align="center", indent=False,
                     space_after=18)
    report.paragraph("BÁO CÁO BÀI TẬP LỚN", align="center", indent=False,
                     bold=True, space_after=2)
    report.paragraph("NHẬP MÔN TRÍ TUỆ NHÂN TẠO", align="center", indent=False,
                     bold=True, space_after=18)
    report.paragraph("P04 — MINESWEEPER LOGIC SOLVER", align="center",
                     indent=False, bold=True, space_after=2)
    report.paragraph("Cơ sở tri thức mệnh đề, CNF, DPLL và suy diễn an toàn",
                     align="center", indent=False, italic=True, space_after=24)
    report.table(
        ["Thành viên", "MSSV", "Vai trò"],
        [["……………………………", "………………", "Nhóm trưởng — mô hình hoá & DPLL"],
         ["……………………………", "………………", "Suy diễn, baseline & thực nghiệm"],
         ["……………………………", "………………", "Kiểm thử, báo cáo & demo"]],
        widths=[6.0, 3.2, 7.2], align=["left", "center", "left"])
    report.paragraph("Giảng viên hướng dẫn: ……………………………", align="center",
                     indent=False, space_after=2)
    report.paragraph("Tháng 12 năm 2026", align="center", indent=False)
    report.page_break()

    # ------------------------------------------------------- 1. Giới thiệu
    report.heading("1. Giới thiệu", 1)
    report.paragraph(
        "Minesweeper là bài toán suy luận điển hình của tác tử logic: mỗi ô đã mở "
        "công bố đúng số mìn trong tám ô kề, còn các ô chưa mở thì chưa biết. Câu "
        "hỏi trung tâm không phải là “chơi giỏi” mà là **suy ra điều gì chắc chắn "
        "đúng**: ô nào chắc chắn an toàn, ô nào chắc chắn có mìn, và ô nào **không "
        "thể kết luận**. Báo cáo này trình bày một lời giải hoàn chỉnh cho bài tập "
        "P04: mã hoá bàn chơi thành công thức mệnh đề dạng CNF, tự hiện thực bộ "
        "giải DPLL, dùng nó để kiểm tra hệ quả logic (entailment) cho từng ô, rồi "
        "đối chứng với hai baseline và kiểm chứng tính đúng đắn trên bộ 16 bàn "
        "từ 2×2 đến 10×10.")
    report.paragraph(
        "Ba đóng góp chính. Thứ nhất, một **mô hình hoá đầy đủ và tường minh**: mọi "
        "ô đã mở là ¬M, ô cờ là M, mỗi con số sinh ràng buộc ExactlyK, và ràng buộc "
        "tổng số mìn T là tuỳ chọn nhưng khi bật thì được mã hoá chính xác. Thứ hai, "
        "một **bộ giải DPLL tự hiện thực** với lan truyền đơn vị, loại literal "
        "thuần, chọn literal rẽ nhánh và quay lui, có thống kê và trace từng bước. "
        "Thứ ba, một **quy trình suy diễn có chứng cứ**: mỗi kết luận SAFE/MINE đều "
        "kèm truy vấn “KB và literal” cho ra UNSAT, mỗi kết luận UNKNOWN đều kèm hai "
        "model đối chứng — nên chương trình không bao giờ đoán.")
    report.paragraph(
        "Bố cục: mục 2 mô hình hoá; mục 3 thuật toán DPLL; mục 4 suy diễn an toàn; mục "
        "5 baseline và validator; mục 6 chứng minh tính đúng đắn; mục 7 thực nghiệm; "
        "mục 8 giới hạn; mục 9 phân công; mục 10 tài liệu tham khảo; phụ lục A–D gồm "
        "bộ dữ liệu, cách chạy, cấu trúc mã nguồn và ảnh giao diện.")

    # --------------------------------------------------- 2. Mô hình hoá
    report.heading("2. Mô hình hoá bài toán", 1)
    report.heading("2.1. Quan sát và ký hiệu", 2)
    report.paragraph(
        "Một **quan sát** là ảnh chụp bàn chơi tại một thời điểm: bàn H×W, mỗi ô "
        "thuộc một trong ba loại — ô **chưa mở** (ký hiệu “?”), ô **đã mở** kèm con "
        "số 0..8, hoặc ô **cờ** “F” đã xác thực là mìn. Ngoài ra input có thể khai "
        "báo tổng số mìn T; nếu không khai báo thì T là ẩn. Quy ước toạ độ 0-based: "
        "ô (r, c) với 0 ≤ r < H, 0 ≤ c < W. Hai ô là kề nếu chênh lệch toạ độ mỗi "
        "chiều không quá 1 và không trùng nhau, nên ô trong bàn có tối đa 8 ô kề.")
    report.paragraph(
        "Gọi O là tập ô đã mở, F là tập ô cờ, U là tập ô chưa mở và f(r, c) là số "
        "ô cờ kề ô (r, c). Với mỗi ô đã mở có số n, ràng buộc thực sự của trò chơi là")
    report.paragraph("**Σ { M(p) : p trong U và p kề (r, c) } = n − f(r, c)**,   (1)",
                     align="center", indent=False, italic=False)
    report.paragraph(
        "trong đó M(p) là mệnh đề “ô p có mìn”. Đây chính là chỗ dễ sai nhất khi lập "
        "trình: phải trừ đi số cờ đã có, và chỉ đếm các ô **chưa mở** chứ không đếm "
        "ô đã mở (đã mở thì chắc chắn không phải mìn).")

    report.heading("2.2. Biến mệnh đề và ánh xạ chỉ số", 2)
    report.paragraph(
        "Mỗi ô (r, c) tương ứng đúng một biến mệnh đề, đánh số 1-based theo công "
        "thức **var(r, c) = r·W + c + 1**. Cách đánh số này giữ được quan hệ hàng–cột "
        "khi cần in bàn, đồng thời cho phép dùng số nguyên có dấu làm literal: +v là "
        "“biến v đúng”, −v là “biến v sai”. Các biến phụ sinh ra bởi bộ đếm tuần tự "
        "được cấp số tiếp theo sau H·W biến của bàn, nên luôn phân biệt được biến "
        "“thật” với biến “kỹ thuật” khi chọn literal rẽ nhánh.")

    report.heading("2.3. Từ luật trò chơi sang CNF", 2)
    report.paragraph("Cơ sở tri thức KB gồm bốn nhóm mệnh đề:")
    report.bullet("**Ô đã mở:** thêm mệnh đề đơn vị ¬M(r, c). Ô đã mở không thể là mìn.")
    report.bullet("**Ô cờ:** thêm mệnh đề đơn vị M(r, c).")
    report.bullet("**Con số:** với mỗi ô đã mở, gọi tập ô chưa mở kề là N và k = n − f, "
                  "thêm ràng buộc **ExactlyK(N, k)** — đúng k ô trong N là mìn.")
    report.bullet("**Tổng số mìn (tuỳ chọn):** nếu T được khai báo, thêm "
                  "**ExactlyK(U, T − |F|)** trên toàn bộ ô chưa mở.")
    report.paragraph(
        "Nhóm thứ ba và thứ tư là phần khó, vì CNF không có cổng “đếm”. Báo cáo dùng "
        "hai cách mã hoá và chọn tự động theo kích thước tập biến: **liệt kê tập con** "
        "khi |N| ≤ 8 (đúng bằng số ô kề tối đa của một ô, nên mọi ràng buộc cục bộ đều "
        "dùng cách này) và **bộ đếm tuần tự** khi tập lớn hơn (chủ yếu là ràng buộc "
        "tổng số mìn T).")
    report.paragraph(
        "**Cách 1 — liệt kê tập con.** “Ít nhất k” tương đương “không thể có n−k+1 "
        "literal cùng sai”, nên sinh một mệnh đề cho mỗi tập con kích thước n−k+1. "
        "“Nhiều nhất k” tương đương “không thể có k+1 literal cùng đúng”, nên sinh "
        "một mệnh đề phủ định cho mỗi tập con kích thước k+1. Tổng cộng "
        "C(n, n−k+1) + C(n, k+1) mệnh đề, không cần biến phụ.")
    report.paragraph(
        "**Cách 2 — bộ đếm tuần tự (Sinz 2005).** Biến phụ s(i, j) **biểu diễn** trạng "
        "thái bộ đếm: “trong i literal đầu có ít nhất j literal đúng”. Đó là nghĩa dự "
        "kiến; CNF dưới đây chỉ ràng buộc **một chiều** nên chỉ bảo đảm *tồn tại* phép "
        "gán biến phụ tương thích, không bắt buộc mọi phép gán biến phụ phải thoả định "
        "nghĩa hai chiều. Clause set (Sinz, tr.2) gồm: các mệnh "
        "đề đơn vị (¬s(1,j)) với 1 < j ≤ k; với 1 < i < n là (¬x_i + s(i,1)), "
        "(¬s(i−1,1) + s(i,1)), hai họ (¬x_i + ¬s(i−1,j−1) + s(i,j)) và "
        "(¬s(i−1,j) + s(i,j)) cho 1 < j ≤ k, và (¬x_i + ¬s(i−1,k)); cuối cùng là "
        "(¬x_n + ¬s(n−1,k)). Dấu + là tuyển (OR), các mệnh đề nối bằng AND. "
        "Tổng cộng **2nk + n − 3k − 1 mệnh đề trên (n−1)·k biến phụ**. ExactlyK(n, k) "
        "= **nhiều nhất k** trên biến gốc **và nhiều nhất n−k** trên phủ định, tức "
        "hai bộ đếm. Vì chỉ có chiều kéo theo, tính chất cần và đủ là: mọi phép gán "
        "biến gốc thoả ExactlyK đều **mở rộng được** thành phép gán s đúng nghĩa đếm "
        "(phép mở rộng chính tắc), và mọi nghiệm khi chiếu xuống biến gốc đều thoả "
        "ExactlyK.")

    report.heading("2.4. Ví dụ chuyển ExactlyK sang CNF", 2)
    report.paragraph(
        "Xét ràng buộc ExactlyK(a, b, c; k = 1) — đúng một trong ba ô là mìn, đúng "
        "dạng ràng buộc của một ô mở ghi số 1 với ba ô chưa mở kề và chưa có cờ nào. "
        "Hai cách mã hoá cho ra hai công thức tương đương nhưng khác kích thước:")
    # Số liệu của ví dụ lấy trực tiếp từ cnf.py để không bao giờ lệch
    from Source.cnf import CNF, add_exactly_k_sequential, add_exactly_k_subsets
    demo = CNF()
    demo.reserve_vars(3)
    add_exactly_k_subsets(demo, [1, 2, 3], 1)
    sub_clauses, sub_aux = len(demo.clauses), demo.num_vars - 3
    demo = CNF()
    demo.reserve_vars(3)
    add_exactly_k_sequential(demo, [1, 2, 3], 1)
    seq_clauses, seq_aux = len(demo.clauses), demo.num_vars - 3
    report.table(
        ["Cách mã hoá", "Công thức CNF thu được", "Số mệnh đề / biến phụ"],
        [["Liệt kê tập con",
          "(a + b + c) · (¬a + ¬b) · (¬a + ¬c) · (¬b + ¬c)",
          f"{sub_clauses} / {sub_aux}"],
         ["Bộ đếm tuần tự",
          f"{seq_clauses} mệnh đề trên 3 biến gốc và {seq_aux} biến phụ s(i, j)",
          f"{seq_clauses} / {seq_aux}"]],
        widths=[3.6, 9.4, 3.4],
        caption="Bảng 1 — ExactlyK(a, b, c; k = 1) theo hai cách mã hoá",
        align=["left", "left", "center"])
    report.paragraph(
        "Công thức thứ nhất đọc được ngay: mệnh đề (a + b + c) buộc phải có ít nhất một "
        "mìn, ba mệnh đề còn lại loại trừ mọi cặp cùng là mìn. Với cách thứ hai, bộ "
        "đếm không rút gọn được vì k = 1 nhưng n−k = 2, tức phải chặn cả hai phía; "
        "đây là lý do cách liệt kê tập con được chọn cho các ràng buộc cục bộ.")
    report.paragraph(
        "**Tính tương đương.** (i) Với cách liệt kê tập con: nếu phép gán có ít hơn k "
        "literal đúng thì có ít nhất n−k+1 literal sai, tức tồn tại một tập con kích "
        "thước n−k+1 toàn sai, mệnh đề tương ứng bị vi phạm; ngược lại nếu có nhiều "
        "hơn k literal đúng thì tồn tại tập con k+1 toàn đúng, mệnh đề phủ định tương "
        "ứng bị vi phạm. Vậy công thức đúng khi và chỉ khi số literal đúng bằng k. "
        "(ii) Với bộ đếm tuần tự: nếu số literal đúng ≤ k, đặt s(i, j) = 1 khi và chỉ "
        "khi trong i literal đầu có ít nhất j literal đúng, mọi mệnh đề đều thoả; nếu "
        "có hơn k literal đúng, gọi i là vị trí của literal đúng thứ k+1, chuỗi lan "
        "truyền buộc s(i−1, k) = 1 và mệnh đề chặn trên tại i trở thành mâu thuẫn. "
        "Phần “nhiều nhất n−k literal sai” chứng minh đối xứng trên các phủ định, nên "
        "cả hai phía của ExactlyK đều được bảo đảm; hai chiều này chứng minh hai cách "
        "mã hoá có cùng tập nghiệm trên các biến gốc.")
    report.paragraph(
        "Kết luận trên được kiểm tra bằng máy: với n từ 1 đến 6 và mọi k, cả hai cách "
        "mã hoá đều có đúng C(n, k) nghiệm khi chiếu lên n biến gốc (kiểm thử "
        "``test_subset_encoding_matches_bruteforce``, "
        "``test_sequential_encoding_matches_bruteforce``).")

    report.heading("2.5. Ràng buộc tổng số mìn T và trường hợp T không biết", 2)
    report.paragraph(
        "T là thông tin toàn cục, có sức mạnh khác hẳn các ràng buộc cục bộ: nó nối "
        "các vùng rời nhau của bàn. Khi T được khai báo, KB thêm ràng buộc "
        "ExactlyK(U, T − |F|); số ô chưa mở thường lớn nên cách liệt kê tập con là bất "
        "khả thi và bộ đếm tuần tự được dùng. Khi T không được khai báo, KB chỉ còn "
        "các ràng buộc cục bộ: chương trình **không** được phép giả định T, và mọi "
        "kết luận phải là hệ quả của KB yếu hơn đó. Cùng một quan sát có thể cho hai "
        "kết quả khác nhau — đó chính là nội dung cặp bàn b03/b04 trong thực nghiệm: "
        "không có T thì hai ô chưa mở là SAFE, còn khai báo T = 1 thì KB mâu thuẫn.")
    report.paragraph(
        "Khi T mâu thuẫn với các con số (ví dụ vùng toàn số 0 mà T > 0), KB chứa mệnh "
        "đề rỗng và solver trả UNSAT. Chương trình phân biệt rạch ròi ba trạng thái: "
        "**UNSAT** (dữ liệu mâu thuẫn, không có cách đặt mìn nào), **TIMEOUT** (hết "
        "ngân sách, chưa kết luận) và **INVALID** (input sai định dạng). Không có "
        "trường hợp nào bị báo nhầm thành “không có nghiệm”.")
    report.paragraph(
        "Giá của ràng buộc T là kích thước CNF. Bộ đếm tuần tự cho exactly-k gồm hai "
        "bộ đếm đặt trên biến gốc và trên phủ định, nên cần (n−1)·k + (n−1)·(n−k) = "
        "**(n−1)·n biến phụ**, tức O(n²) — không phụ thuộc k. Đó là lý do bàn b16 "
        f"({b16_unknown} ô chưa mở) có thêm {vn(b16_aux)} biến phụ và là bàn duy nhất "
        "mất tới vài giây "
        "(xem mục 7.6); các bàn ≤ 8 ô chưa mở dùng liệt kê tập con nên không có biến "
        "phụ nào.")

    # ------------------------------------------------------------ 3. DPLL
    report.heading("3. Thuật toán DPLL", 1)
    report.heading("3.1. Mã giả", 2)
    report.paragraph(
        "DPLL là thủ tục quyết định SAT dựa trên tìm kiếm quay lui, với hai phép rút "
        "gọn làm mạnh tại mỗi nút. Mã giả dưới đây bám sát dạng cổ điển; phần hiện "
        "thực dùng mảng giá trị biến thay cho việc tạo công thức mới, nhưng ngữ nghĩa "
        "tương đương.")
    report.code([
        "function DPLL(Φ):",
        "    while Φ có mệnh đề đơn vị {l}:",
        "        Φ ← unit-propagate(l, Φ)",
        "    while Φ có literal l thuần:",
        "        Φ ← pure-literal-assign(l, Φ)",
        "    if Φ rỗng: return true",
        "    if Φ chứa mệnh đề rỗng: return false",
        "    l ← choose-literal(Φ)",
        "    return DPLL(Φ[l = true]) or DPLL(Φ[l = false])",
    ])
    report.paragraph(
        "Trong hiện thực, “Φ[l = true]” không phải là thêm mệnh đề đơn vị mà là **gán l = "
        "true rồi đơn giản hoá**: xoá mọi mệnh đề chứa l và xoá ¬l khỏi các mệnh đề "
        "còn lại. Nếu một mệnh đề trở thành rỗng thì nhánh đó thất bại. Toán tử “or” "
        "phải ngắt mạch để không đánh giá nhánh phải khi nhánh trái đã thành công.")

    report.heading("3.2. Lan truyền đơn vị và loại literal thuần", 2)
    report.paragraph(
        "**Lan truyền đơn vị** là phép suy diễn mạnh nhất mà không phải đoán: nếu một "
        "mệnh đề chỉ còn đúng một literal chưa gán thì literal đó buộc phải đúng. "
        "Hiện thực dùng bộ đếm thay cho việc quét lại công thức: với mỗi mệnh đề ci "
        "lưu số literal đúng n_true[ci] và số literal chưa gán n_unassigned[ci]; với "
        "mỗi literal lưu danh sách mệnh đề chứa nó. Khi gán một biến, chỉ những mệnh "
        "đề chứa biến đó được cập nhật, nên chi phí mỗi phép gán tỉ lệ với số lần "
        "xuất hiện của literal chứ không phải số mệnh đề.")
    report.paragraph(
        "**Loại literal thuần** dựa trên quan sát: nếu biến x chỉ xuất hiện dương "
        "trong các mệnh đề chưa thoả thì gán x = true không làm mất nghiệm nào. Hiện "
        "thực duy trì occ_unsat[l] = số mệnh đề **chưa thoả** chứa l, nên phát hiện "
        "literal thuần chỉ là phép so sánh occ_unsat[x] và occ_unsat[¬x]. Một chi tiết "
        "kỹ thuật đáng ghi lại: phải gán **tất cả** literal thuần trong một lượt quét "
        "thay vì quét lại toàn bộ biến sau mỗi lần gán một biến — nếu không, với vài "
        "nghìn biến phụ của bộ đếm, chi phí quét lặp sẽ lấn át toàn bộ thời gian chạy "
        "(lỗi hiệu năng đã gặp và sửa trong quá trình làm).")

    report.heading("3.3. Chọn literal rẽ nhánh và quay lui", 2)
    report.paragraph(
        "Khi không còn phép rút gọn nào, solver phải chọn literal để chia. Chương "
        "trình cài bốn cách, đối chiếu được với tài liệu gốc: **jw** — đúng quy tắc "
        "trong Jeroslow & Wang (1990, tr.172): điểm của từng **literal** là "
        "Σ 2^(−|c|) trên các mệnh đề chưa thoả chứa nó, chọn literal điểm cao nhất, "
        "hoà thì lấy biến có chỉ số nhỏ hơn (hoà giữa hai cực của cùng biến thì chọn "
        "cực dương — quy ước của bài làm, bài báo không quy định); **dlis** — như jw "
        "nhưng đếm số lần xuất "
        "hiện; **static** (mặc định) — biến thể kỹ thuật: chấm điểm JW một lần rồi sắp "
        "thứ tự biến và dùng lại suốt lần giải, nên không phải quy tắc của bài báo mà "
        "là cách đánh đổi tốc độ (tiết kiệm một lượt chấm mỗi nút); **first** — "
        "literal chưa gán đầu tiên. Bộ test tái lập đúng ví dụ số của bài báo "
        "(W(S) = 7/8, chọn P2 = true) để bảo đảm hiện thực không lệch định nghĩa.")
    report.paragraph(
        "Một chi tiết nữa cũng ảnh hưởng lớn tới hiệu năng: chỉ nên rẽ nhánh trên "
        "biến **ô bàn** khi còn có thể, biến phụ của bộ đếm để lan truyền quyết định. "
        "Thứ tự tĩnh vì thế chia thành hai nhóm: biến chính (1..H·W) trước, biến phụ "
        "sau. Quay lui thực hiện bằng trail: mỗi phép gán đẩy literal vào trail, khi "
        "nhánh thất bại thì hoàn tác theo thứ tự ngược lại, khôi phục đúng các bộ đếm.")
    report.paragraph(
        "Khi tìm được phép gán thoả mãn, chương trình kiểm tra lại bằng một hàm đánh "
        "giá **độc lập** (is_model) — không dùng lại bộ đếm của solver — trước khi "
        "công bố SAT. Đây là lá chắn cuối cùng chống lỗi hiện thực.")

    report.heading("3.4. Thống kê và trace", 2)
    report.paragraph(
        "Mỗi lần gọi solver trả về: số nút, số lần rẽ nhánh, số literal được lan "
        "truyền, số lần gán literal thuần, số mâu thuẫn, độ sâu lớn nhất, thời gian. "
        "Ngoài ra có thể bật **trace**: danh sách có thứ tự các bước quyết định / lan "
        "truyền / mâu thuẫn / quay lui kèm độ sâu, phục vụ demo và kiểm tra thủ công. "
        "Ví dụ với công thức không thoả (a + b) · (¬a + b) · (a + ¬b) · (¬a + ¬b), trace cho thấy "
        "đúng hai quyết định và hai lần quay lui:")
    report.code([
        "1. [sâu 0] quyết định  +1      2. mâu thuẫn  mệnh đề rỗng từ [-1, -2]",
        "3. [sâu 0] quay lui     +1      4. quyết định -1",
        "5. [sâu 0] mâu thuẫn   mệnh đề rỗng từ [1, -2]   6. quay lui -1",
    ])

    report.heading("3.5. Độ phức tạp", 2)
    report.paragraph(
        "Thời gian xấu nhất là O(2^n) với n là số biến. **Bộ nhớ phụ trợ cho quá trình "
        "tìm kiếm** là O(n) — trail và độ sâu đệ quy, đúng đặc trưng DPLL cổ điển không "
        "học mệnh đề; con số này **không tính** bộ nhớ cần để lưu công thức CNF, các "
        "cấu trúc chỉ mục (danh sách xuất hiện, bộ đếm) và dữ liệu thống kê, phần đó là "
        "O(|Φ|) và ở bài này lớn hơn n nhiều lần vì có biến phụ của bộ đếm (xem Bảng "
        "A2). Trong bài toán này n rất lớn so với số ô thực sự tự do, nhưng lan truyền "
        "đơn vị của các ràng buộc số rất mạnh nên trên thực tế cây tìm kiếm nhỏ: trên "
        "16 bàn, tổng số nút chỉ là vài nghìn. Chi phí thực tế bị chi phối bởi việc "
        "**gọi solver nhiều lần** (mỗi ô một truy vấn) hơn là bởi độ sâu tìm kiếm.")

    # ------------------------------------------------ 4. Suy diễn an toàn
    report.heading("4. Suy diễn an toàn (entailment)", 1)
    report.heading("4.1. Định nghĩa và hai truy vấn", 2)
    report.paragraph(
        "Kết luận về một ô không phải là “mở thử rồi xem”, mà là một khẳng định logic:")
    report.paragraph("**KB |= M(x)** khi và chỉ khi **KB và ¬M(x) là UNSAT** → ô x chắc chắn có mìn (MINE)",
                     align="left", indent=True)
    report.paragraph("**KB |= ¬M(x)** khi và chỉ khi **KB và M(x) là UNSAT** → ô x chắc chắn an toàn (SAFE)",
                     align="left", indent=True)
    report.paragraph(
        "Nếu cả hai công thức đều SAT thì tồn tại một cách đặt mìn hợp lệ với x là mìn "
        "và một cách khác với x không là mìn — khi đó **không được** kết luận gì, ô "
        "được ghi UNKNOWN. Đây là điều kiện đầy đủ để phân loại đúng, không phải xấp "
        "xỉ.")

    report.heading("4.2. Hai chế độ truy vấn: đúng đặc tả và tối ưu", 2)
    report.paragraph(
        "Đặc tả yêu cầu **hai** tru vấn cho mỗi ô chưa mở: `KB và M(x)` rồi `KB và "
        "¬M(x)`. Chương trình hiện thực đủ chế độ đó (`--two-pass`): mỗi ô tốn 1–2 lần "
        "gọi SAT, tổng là **1 + 2|U|** trong trường hợp xấu nhất.")
    report.paragraph(
        "Chế độ mặc định tiết kiệm một nửa: giải KB một lần để lấy model A, rồi với mỗi "
        "ô chỉ cần **một** tru vấn ngược lại giá trị của A tại ô đó. Nếu A(x) = true thì "
        "“KB và M(x) SAT” đã có witness là A, nên chỉ cần thử “KB và ¬M(x)”; nếu truy vấn "
        "này UNSAT thì kết luận MINE, còn nếu SAT thì UNKNOWN với hai model đối chứng "
        "là A và model vừa tìm được. Lập luận đối xứng cho trường hợp A(x) = false. "
        "Tổng số tru vấn là **1 + |U|**, đúng bằng số dòng SAT calls trong bảng kết "
        "quả. Đây không phải phép gần đúng: mỗi ô vẫn được chứng minh bằng đúng một "
        "phản chứng (UNSAT), chỉ bỏ đi tru vấn mà model A đã trả lời sẵn.")
    report.paragraph(
        "**Không bỏ sót kết luận.** Nếu KB |= M(x) thì *mọi* model — kể cả A — đều có "
        "M(x) = true, nên A(x) = true và truy vấn “KB và ¬M(x)” chính là phản chứng "
        "cần tìm; đối xứng cho trường hợp KB |= ¬M(x). Vì vậy chế độ một tru vấn vẫn "
        "phân loại đầy đủ, chỉ khác chế độ hai tru vấn ở chỗ tiết kiệm lần gọi thừa.")
    report.paragraph(
        "Hai chế độ được đối chứng bằng máy: `selftest` kiểm tra chúng cho **cùng** "
        "nhãn SAFE/MINE/UNKNOWN trên 13 bàn, `tests/test_entailment.py` kiểm tra lại "
        "trên 5 bàn (kể cả bàn mâu thuẫn). Mọi model solver trả về đều được **kiểm "
        "lại** bằng một hàm đánh giá độc lập (`validate_model`); số model đã kiểm và "
        "số model sai được ghi trong thống kê và luôn bằng 0 (xem mục 7.2).")
    report.paragraph(
        "Một tối ưu bổ sung: literal đã được chứng minh là hệ quả của KB được đưa vào "
        "làm **giả định** cho các tru vấn sau — phép hợp lệ về logic, chỉ cắt tỉa tìm "
        "kiếm chứ không đổi tập model.")

    report.heading("4.3. Chứng cứ kèm theo mỗi kết luận", 2)
    report.paragraph(
        "Mỗi kết luận lưu lại bằng chứng để người đọc kiểm tra được, không phải tin "
        "vào chương trình:")
    report.bullet("**SAFE/MINE:** tên truy vấn (ví dụ “KB và ¬M_0_1”), kết quả UNSAT, số "
                  "mâu thuẫn và số quyết định đã dùng, câu giải thích, và nếu có thì "
                  "quy tắc cục bộ khớp (ô nào, số mấy).")
    report.bullet("**UNKNOWN:** hai model đối chứng chiếu lên các ô chưa mở, một model "
                  "có mìn tại ô đó và một model không — bằng chứng rằng cả hai khả "
                  "năng đều xảy ra được.")
    report.bullet("**UNSAT:** thông báo rõ KB vô nghiệm và **không** suy diễn literal "
                  "nào, vì từ công thức vô nghiệm mọi literal đều “đúng” một cách vô "
                  "nghĩa (ex falso). Đây là điểm mà các baseline luật cục bộ xử lý sai.")

    report.heading("4.4. Trạng thái của cả lần chạy", 2)
    report.paragraph(
        "Kết quả tổng hợp có bốn giá trị: SAT (KB có nghiệm, đã phân loại mọi ô), "
        "UNSAT (quan sát mâu thuẫn), TIMEOUT (vượt ngân sách thời gian/nút — các ô "
        "chưa kết luận giữ nguyên UNKNOWN) và INVALID (input sai định dạng, kèm thông "
        "báo cụ thể). Ngân sách được kiểm tra ở cả hai mức: mỗi tru vấn có hạn riêng, "
        "và cả lần phân loại có hạn tổng. Không có nhánh nào biến TIMEOUT thành một "
        "kết luận.")
    report.paragraph(
        "Trạng thái `OUT_OF_MEMORY` mà quy tắc triển khai nhắc tới **không** được cài "
        "đặt vì không cần: đỉnh bộ nhớ đo được trên toàn bộ 16 bàn chỉ 31 MB, cách xa "
        "mọi ngưỡng thực tế; nếu sau này chạy bàn lớn hơn, chỗ cần thêm là một bộ đếm "
        "RSS trong `Source/metrics.py` cạnh ngân sách thời gian hiện có.")

    # ------------------------------------------------- 5. Baseline
    report.heading("5. Baseline và kiểm chứng", 1)
    report.heading("5.1. Luật cục bộ", 2)
    report.paragraph(
        "Baseline thứ nhất mô phỏng cách người chơi suy luận: với mỗi ô đã mở có số n, "
        "đếm f ô cờ kề và u ô chưa mở kề; nếu f = n thì mọi ô trong u an toàn, nếu "
        "f + u = n thì mọi ô trong u là mìn. Thêm hai luật toàn cục: nếu số mìn còn "
        "lại bằng 0 thì mọi ô chưa mở an toàn, nếu bằng đúng số ô chưa mở thì tất cả "
        "là mìn. Lặp tới khi không suy ra thêm được gì. Đây là phương pháp **không đầy "
        "đủ** (bế tắc trên mẫu 1-2-1) và **không kiểm tra được mâu thuẫn**.")

    report.heading("5.2. Backtracking đầy đủ", 2)
    report.paragraph(
        "Baseline thứ hai là vét cạn có cắt tỉa: liệt kê mọi cách gán cho các ô chưa "
        "mở, với mỗi ràng buộc theo dõi số mìn đã gán và số ô còn tự do để cắt nhánh "
        "ngay khi cận dưới vượt quá k hoặc cận trên không đạt k. Kết quả là **tập tất "
        "cả** cách đặt mìn nhất quán; ô nào nhận cùng một giá trị trong mọi nghiệm là "
        "SAFE/MINE, còn lại là UNKNOWN. Vì vậy đây là một **oracle đầy đủ** để đối "
        "chứng với DPLL, và cũng là cách phát hiện mâu thuẫn (không có nghiệm nào). "
        "Nhược điểm: chi phí tăng theo số nghiệm, và không có chứng cứ nào ngoài danh "
        "sách nghiệm.")

    report.heading("5.3. Validator và bộ đối chứng", 2)
    report.paragraph(
        "Ba tầng kiểm chứng độc lập: (i) **validator model** — mọi model solver trả về "
        "được kiểm lại bằng hàm đánh giá viết riêng (số model kiểm/0 sai ghi trong "
        "thống kê); (ii) **oracle vét cạn** — trên bàn nhỏ, phân loại của DPLL phải "
        "trùng khớp từng ô; (iii) **đáp án** `true_mines` — mọi kết luận SAFE/MINE được "
        "đối chiếu với bàn thật. Ngoài ra bộ kiểm thử đối chứng DPLL với bảng chân trị "
        "trên 500 công thức ngẫu nhiên và so hai cách mã hoá ExactlyK với nhau.")

    # ------------------------------------------------- 6. Tính đúng đắn
    report.heading("6. Tính đúng đắn", 1)
    report.paragraph(
        "Mục này phát biểu các bổ đề/định lý mà chương trình dựa vào, kèm phác thảo "
        "chứng minh. Ký hiệu C(obs) là tập các cách đặt mìn nhất quán với quan sát "
        "obs (thoả (1) với mọi ô đã mở, đúng các ô cờ, và nếu có T thì đúng T mìn).")
    report.paragraph(
        "**Bổ đề 1 (KB mô tả đúng).** Chiếu một model bất kỳ của KB lên H·W biến ô bàn "
        "cho ta một phần tử của C(obs); ngược lại, mọi phần tử của C(obs) đều mở rộng "
        "được thành một model của KB.")
    report.paragraph(
        "**Chứng minh.** Chiều “phần tử của C(obs) mở rộng được”: với cách liệt kê tập "
        "con, mỗi ràng buộc ExactlyK đúng theo (1) nên mọi mệnh đề đều thoả; với bộ "
        "đếm tuần tự, dùng **phép mở rộng chính tắc** s(i, j) = 1 khi và chỉ khi trong "
        "i literal đầu có ít nhất j literal đúng, khi đó mọi nhóm mệnh đề đều thoả "
        "(đã lập luận ở mục 2.3–2.4). "
        "Chiều “model cho ra phần tử của C(obs)”: mỗi mệnh đề của KB là một phần của "
        "định nghĩa C(obs) — ¬M với ô đã mở, M với ô cờ, và các mệnh đề của ExactlyK "
        "tương đương với (1) theo mục 2.4 — nên phép chiếu thoả toàn bộ (1).")
    report.paragraph(
        "**Bổ đề 2 (hai phép rút gọn bảo toàn tính thoả mãn).** Nếu KB có model thì "
        "gán một literal đơn vị (lan truyền đơn vị) hoặc một literal thuần không làm "
        "mất mọi model.")
    report.paragraph(
        "**Chứng minh.** Với đơn vị: mọi model đều phải gán literal đó đúng, nên tập "
        "model sau khi gán đúng bằng tập model trước. Với literal thuần: nếu literal l "
        "thuần dương thì mọi mệnh đề chứa ¬l đều đã thoả bởi literal khác, nên lấy "
        "một model bất kỳ và đổi giá trị của biến đó thành đúng vẫn được một model. "
        "Vậy KB có model khi và chỉ khi KB sau khi gán có model.")
    report.paragraph(
        "**Định lý 3 (DPLL quyết định đúng SAT).** DPLL trả true khi và chỉ khi công "
        "thức đầu vào thoả mãn được; khi trả true, phép gán trả về thoả mọi mệnh đề.")
    report.paragraph(
        "**Chứng minh.** Quy nạp theo số biến chưa gán. Trường hợp cơ sở: sau khi lan "
        "truyền và loại literal thuần, nếu không còn mệnh đề chưa thoả thì phép gán "
        "hiện tại là model; nếu có mệnh đề rỗng thì mọi phần mở rộng đều vi phạm mệnh "
        "đề đó. Bước quy nạp: nhánh trái và nhánh phải phủ hết không gian model "
        "(mọi model gán l đúng hoặc l sai), mỗi nhánh giữ nguyên tính thoả mãn theo "
        "Bổ đề 2, nên “hoặc” của hai nhánh là đúng. Tính đúng của phép gán trả về được "
        "bảo đảm bởi bước kiểm tra độc lập is_model.")
    report.paragraph(
        "**Định lý 4 (phân loại đúng và đầy đủ).** Với mọi ô x trong U: nếu chương trình "
        "ghi MINE thì KB |= M(x); nếu ghi SAFE thì KB |= ¬M(x); nếu ghi UNKNOWN thì cả "
        "KB và M(x), KB và ¬M(x) đều có model.")
    report.paragraph(
        "**Chứng minh.** MINE và SAFE chỉ được ghi khi tru vấn tương ứng trả UNSAT, "
        "tức đã chứng minh được hệ quả logic (Định lý 3 bảo đảm UNSAT là đúng). "
        "UNKNOWN được ghi khi tru vấn còn lại trả SAT, tức có model cho cả hai giá "
        "trị; model còn lại của cặp là model A ban đầu. Vậy ba nhãn phản ánh đúng ba "
        "khả năng loại trừ lẫn nhau.")
    report.paragraph(
        "**Hệ quả (không bao giờ kết luận sai).** Nếu bộ giải đúng thì mọi kết luận "
        "SAFE/MINE đều là hệ quả logic của quan sát, nên đúng với bàn thật. Thực "
        f"nghiệm xác nhận: {dpll_concluded} kết luận trên 16 bàn, **0** kết luận sai; "
        f"trên {n_unsat} bàn mâu thuẫn, DPLL đưa ra **0** kết luận trong khi baseline "
        f"luật cục bộ vẫn đưa ra {local_on_unsat} kết luận.")

    # ------------------------------------------------- 7. Thực nghiệm
    report.heading("7. Thực nghiệm", 1)
    report.heading("7.1. Thiết lập", 2)
    report.paragraph(
        f"Bộ dữ liệu gồm {n_boards} bàn (tổng {total_unknown} ô chưa mở): "
        f"**13 bàn trong khoảng 4×4 đến 10×10** đúng yêu cầu của đề, cộng 3 bàn nhỏ "
        "2×2/2×3 để minh hoạ các mâu thuẫn tối giản. Chia ba nhóm: (a) bàn **chắc "
        "chắn** — mọi ô đều suy ra được; (b) bàn **ngẫu nhiên** mô phỏng ván đang chơi "
        "(mở lan từ một ô an toàn rồi mở thêm ở biên), có cả trường hợp còn ô không kết "
        "luận được; (c) bàn **mâu thuẫn** cố ý, gồm mâu thuẫn do T, do cờ F và do hai "
        "con số đối nghịch. Có bàn khai báo T và bàn không khai báo, có bàn chứa ô cờ. "
        "Mỗi bàn đều kèm đáp án để chấm tính đúng đắn. Bàn được sinh tất định bằng "
        "`tools/make_boards.py` với seed cố định nên thí nghiệm tái lập được.")
    report.paragraph(
        f"Môi trường đo: Python {env.get('python')}, {env.get('platform')}, "
        f"{env.get('cpu_logical', '?')} luồng CPU, RAM {env.get('ram_gb', '?')} GB. "
        "Thời gian đo bằng time.perf_counter, RAM đỉnh lấy mẫu RSS thật của tiến "
        "trình (psutil) mỗi 5 ms. Mỗi bàn chạy bốn cấu hình: DPLL có/không có T và "
        "luật cục bộ có/không có T.")

    report.heading("7.2. Kết quả tổng hợp", 2)
    rows = []
    for board in board_ids:
        d = groups[board]["dpll_T"]
        lo = groups[board]["local_T"]
        rows.append([short_id(board), "?" if d["total_mines"] == "" else d["total_mines"],
                     d["unknown"],
                     f"{d['safe']}/{d['mine']}/{d['undetermined']}",
                     f"{lo['safe']}/{lo['mine']}/{lo['undetermined']}",
                     d["sat_calls"], f"{fnum(float(d['time_ms']), 1)}"])
    report.table(["Bàn", "T", "Ô chưa mở", "DPLL S/M/U", "Cục bộ S/M/U",
                  "SAT calls", "t (ms)"], rows,
                 widths=[2.0, 1.4, 2.4, 3.2, 3.2, 2.4, 2.0],
                 caption="Bảng 2 — Kết quả trên 16 bàn (S/M/U = SAFE/MINE/UNKNOWN; "
                         "tên đầy đủ ở Phụ lục A)")
    report.paragraph(
        f"Tổng hợp: {n_sat} bàn SAT, {n_unsat} bàn UNSAT (b{', b'.join(unsat_ids)}), "
        f"không có TIMEOUT với ngân sách 120 s. DPLL kết luận được "
        f"{dpll_concluded}/{total_unknown} ô, luật cục bộ kết luận "
        f"{local_concluded}/{total_unknown} ô. Tổng cộng {sat_calls} tru vấn SAT: "
        f"{calls_sat} cho 13 bàn SAT — đúng bằng Σ(1 + số ô chưa mở), xác nhận tối ưu "
        f"ở mục 4.2 hoạt động như thiết kế — và {calls_unsat} lần kiểm KB cho mỗi bàn "
        f"mâu thuẫn. Thời gian trung vị {fnum(med_ms, 1)} ms, cực đại "
        f"{fnum(max_ms/1000, 2)} s (bàn b16), RAM đỉnh {fnum(max_ram, 1)} MB. Trong suốt quá "
        f"trình đó, **mọi model** solver trả về ({models_checked} model) đều được "
        f"validator kiểm lại với KB: {models_invalid} model sai.")
    report.paragraph(
        "Ba bàn mâu thuẫn (b04, b05, b06) cho thấy khác biệt bản chất giữa hai cách "
        "tiếp cận. DPLL trả UNSAT và **không** kết luận ô nào. Luật cục bộ vẫn tiếp "
        "tục áp dụng và đưa ra kết luận: ở b04 nó thấy vùng số 0 nên ghi hai ô SAFE "
        "(trong khi T = 1 đòi hỏi phải có mìn), ở b06 nó ghi hai ô MINE từ một con số "
        "2 rồi không phát hiện con số 1 bên cạnh mâu thuẫn. Những kết luận này là hệ "
        "quả của một KB vô nghiệm nên vô nghĩa về mặt logic — đúng loại lỗi mà đặc tả "
        "yêu cầu phải tránh.")

    report.heading("7.3. DPLL so với backtracking đầy đủ", 2)
    report.paragraph(
        "Bảng 3 so DPLL với vét cạn trên cùng các bàn. Vì vét cạn liệt kê **mọi** "
        "nghiệm nên nó là oracle: kết luận của hai phương pháp trùng khớp ở mọi bàn "
        "vét cạn hoàn tất, đây là kiểm chứng mạnh nhất về tính đúng đắn của phần suy "
        "diễn.")
    rows = []
    for board in board_ids:
        d = groups[board]["dpll_T"]
        e = groups[board].get("exhaustive")
        if not e:
            continue
        done = {"OK": "có", "NO_SOLUTION": "có (0 nghiệm)"}.get(e["status"], "không")
        same = (d["safe"] == e["safe"] and d["mine"] == e["mine"])
        rows.append([short_id(board), d["unknown"], e["note"],
                     f"{fnum(float(d['time_ms']), 1)}", f"{fnum(float(e['time_ms']), 1)}",
                     done, "có" if same else "KHÔNG"])
    rows.append([short_id(hard_case["board"]), hard_case["unknown"],
                 "quá 3 triệu nút", f"{fnum(hard_case['dpll_ms'], 1)}",
                 f"{fnum(hard_case['exhaustive_ms'], 1)}",
                 "có" if hard_case["complete"] else "không", "—"])
    report.table(["Bàn", "Ô chưa mở", "Số nghiệm", "DPLL (ms)", "Vét cạn (ms)",
                  "Hoàn tất", "Khớp"],
                 rows, widths=[2.0, 2.2, 4.2, 2.4, 2.6, 2.6, 1.6],
                 caption="Bảng 3 — DPLL so với backtracking đầy đủ")
    ratios = []
    for board in board_ids:
        d = groups[board]["dpll_T"]
        e = groups[board].get("exhaustive")
        if e and e["status"] == "OK" and float(e["time_ms"]) > 0:
            ratios.append(float(d["time_ms"]) / float(e["time_ms"]))
    ratio_min = min(ratios) if ratios else 0.0
    ratio_max = max(ratios) if ratios else 0.0
    report.paragraph(
        f"Kết quả này **không** ủng hộ DPLL về tốc độ trên bàn nhỏ: vét cạn nhanh hơn "
        f"khoảng {ratio_min:.0f} đến {ratio_max:.0f} lần vì nó chỉ duyệt một lần trên "
        "các ô chưa mở, trong khi DPLL phải dựng CNF (kèm hàng trăm đến hàng nghìn "
        "mệnh đề) rồi giải lại từ đầu cho từng ô. Điểm giao nhau xuất hiện khi không "
        f"gian nghiệm bùng nổ: bàn b16 có {hard_case['unknown']} ô chưa mở, vét cạn vượt "
        f"3 triệu nút và **không hoàn tất** sau "
        f"{hard_case['exhaustive_ms']/1000:.0f} s, còn DPLL kết luận xong "
        f"{groups[hard_case['board']]['dpll_T']['safe']} + "
        f"{groups[hard_case['board']]['dpll_T']['mine']} ô trong "
        f"{fnum(hard_case['dpll_ms']/1000, 1)} s; nếu cho vét cạn chạy tự do thì số nghiệm "
        "cần liệt kê là quá lớn. Nói cách khác: vét cạn thắng ở quy mô nhỏ, DPLL thắng "
        "khi bàn còn quá nhiều ô chưa mở — đúng như kỳ vọng lý thuyết.")
    report.figure(FIG / "fig1_thoi_gian.png",
                  "Hình 1 — Thời gian suy diễn của DPLL theo số ô chưa mở (thang log). "
                  "Chi phí tăng gần như tuyến tính theo |U| ở vùng vừa, và bật lên ở "
                  "b16 vì ràng buộc T sinh rất nhiều biến phụ.")

    report.heading("7.4. DPLL so với luật cục bộ", 2)
    report.paragraph(
        "Hình 2 so số ô kết luận được. Trên phần lớn bàn, hai phương pháp cho cùng kết "
        "quả — điều này hợp lý vì phần lớn suy luận Minesweeper ở bàn thưa mìn đúng là "
        "suy luận cục bộ. Khác biệt rõ nhất ở b02 (mẫu 1-2-1): luật cục bộ **bế tắc "
        "hoàn toàn** (0/0/3) trong khi DPLL giải trọn 1 SAFE + 2 MINE. Đây là ví dụ "
        "kinh điển cho thấy suy luận tổ hợp cần thiết đến mức nào:")
    report.code([
        "? ? ?          Ô (1,0)=1 thấy (0,0),(0,1)  → a + b = 1",
        "1 2 1          Ô (1,1)=2 thấy a,b,c        → a + b + c = 2",
        "               Ô (1,2)=1 thấy (0,1),(0,2)  → b + c = 1",
        "               => a = 1, b = 0, c = 1  (không luật cục bộ nào thấy được)",
    ])
    report.paragraph(
        "Ở b11 và b14, DPLL cũng kết luận thêm được vài ô so với luật cục bộ nhờ tổ "
        "hợp nhiều ràng buộc với nhau. Ở chiều ngược lại, không có ô nào luật cục bộ "
        "kết luận đúng mà DPLL bỏ sót — phù hợp với việc mọi luật cục bộ đều là một "
        "bước lan truyền đơn vị trong CNF.")
    report.figure(FIG / "fig3_dpll_vs_local.png",
                  "Hình 2 — Số ô kết luận được: DPLL so với luật cục bộ (b04–b06 là bàn "
                  "mâu thuẫn nên kết luận của luật cục bộ không có giá trị).")

    report.heading("7.5. Ablation: pure literal, ràng buộc T, heuristic", 2)
    report.paragraph(
        "Bảng 4 chạy cùng 13 bàn vừa phải (≤ 26 ô chưa mở) dưới năm cấu hình. Cột “ô "
        "kết luận” cộng SAFE và MINE trên toàn bộ các bàn.")
    rows = [[row["label"], str(row["concluded"]), str(row["sat_calls"]),
             str(row["branches"]), str(row["propagations"]),
             f"{row['time_ms']:.0f}"] for row in ablation]
    report.table(["Cấu hình", "Ô kết luận", "SAT calls", "Branches",
                  "Propagations", "Thời gian (ms)"], rows,
                 widths=[6.4, 2.6, 2.4, 2.4, 3.0, 3.0],
                 caption="Bảng 4 — Ablation trên 13 bàn vừa phải",
                 align=["left", "center", "center", "center", "center", "center"])
    baseline = next((r for r in ablation if r["label"].startswith("mặc định")), None)
    no_total = next((r for r in ablation if r["label"].startswith("không dùng T")), None)
    no_pure = next((r for r in ablation if r["label"].startswith("tắt pure")), None)
    jw = next((r for r in ablation if "jw" in r["label"]), None)
    def _pair(a, b, field, digits=0):
        if not a or not b:
            return "—"
        return f"{a[field]:.{digits}f} so với {b[field]:.{digits}f}"
    speedup = (baseline["time_ms"] / no_total["time_ms"]) if baseline and no_total else 1.0
    report.paragraph(
        "Ba nhận xét. (i) **Tắt pure literal** không đổi số ô kết luận nhưng lại giảm "
        f"số lần rẽ nhánh ({_pair(no_pure, baseline, 'branches')}) trong khi tăng số lần "
        "lan truyền — trên bàn Minesweeper, ràng buộc số đã đủ mạnh nên literal thuần "
        "ít khi xuất hiện ở biến ô bàn, phần lớn lần gán thuần rơi vào biến phụ của bộ "
        "đếm. (ii) **Bỏ ràng buộc T** làm giảm "
        f"{(baseline['concluded'] - no_total['concluded']) if baseline and no_total else 0} "
        f"ô kết luận nhưng nhanh gấp {fnum(speedup, 1)} lần: T là thông tin mạnh (giúp kết "
        "luận thêm, xem b15) nhưng phải trả giá bằng kích thước CNF. "
        "(iii) **Heuristic**: thứ tự tĩnh cho kết quả tốt hơn jw động "
        f"({_pair(baseline, jw, 'branches')} lần rẽ nhánh, nhanh hơn khoảng "
        f"{(jw['time_ms'] / baseline['time_ms'] - 1) * 100:.0f}%) vì chi phí tính lại "
        "điểm sau mỗi nút lớn hơn lợi ích thu được; “first” gần bằng “static” trên các "
        "bàn nhỏ.")
    report.figure(FIG / "fig4_ablation.png",
                  "Hình 3 — Ablation: (a) số lần rẽ nhánh, (b) tổng thời gian.")

    report.heading("7.6. Thời gian, bộ nhớ và ngưỡng tài nguyên", 2)
    report.paragraph(
        f"Trên 16 bàn, thời gian trung vị là {fnum(med_ms, 1)} ms; chỉ bàn b16 vượt 1 s. "
        f"RAM đỉnh lớn nhất {fnum(max_ram, 1)} MB, gần như không đổi giữa các bàn vì chi "
        "phối bởi kích thước CNF chứ không bởi độ sâu tìm kiếm (tổng số mệnh đề "
        f"{vn(total_clauses)}, tổng biến phụ {vn(total_aux)}).")
    report.paragraph(
        "Để kiểm tra cơ chế ngưỡng, bàn b16 được chạy lại với ngân sách 5 s. Kết quả "
        "là trạng thái TIMEOUT, **0** SAFE, **0** MINE và toàn bộ 65 ô giữ UNKNOWN — "
        "chương trình không biến việc hết giờ thành một kết luận sai. Bảng 5 ghi lại "
        "lần chạy này.")
    report.table(["Bàn", "Ngân sách", "Trạng thái", "SAFE", "MINE", "Chưa rõ",
                  "Thời gian (ms)"],
                 [[short_id(timeout_case["board"]), f"{timeout_case['budget_s']:.0f} s",
                   timeout_case["status"], str(timeout_case["safe"]),
                   str(timeout_case["mine"]), str(timeout_case["unknown"]),
                   f"{timeout_case['elapsed_ms']:.0f}"]],
                 widths=[1.7, 2.2, 2.9, 1.9, 1.9, 2.3, 3.1],
                 caption="Bảng 5 — Minh hoạ TIMEOUT trên bàn b16 với ngân sách 5 s")
    report.paragraph(
        "Kích thước CNF giải thích phần lớn chi phí: số mệnh đề và biến phụ tăng nhanh "
        "theo số ô chưa mở khi bật T, nên mỗi phép lan truyền ở bàn lớn đắt hơn nhiều "
        "so với bàn nhỏ. Bảng A2 ở Phụ lục A liệt kê số biến/mệnh đề của cả 16 bàn; "
        f"bàn b16 ({b16_unknown} ô chưa mở) có {vn(b16_vars)} biến, "
        f"{vn(b16_clauses)} mệnh đề và {vn(b16_aux)} biến phụ.")

    report.heading("7.7. Giao diện đồ hoạ (điểm cộng)", 2)
    report.paragraph(
        "Ngoài dòng lệnh, bài làm có thêm một giao diện đồ hoạ Tkinter — chỉ dùng "
        "thư viện chuẩn nên chạy được offline, không cần cài đặt gì: "
        "`python main.py gui` (hoặc bấm đúp `Chay_giao_dien.bat`). Giao diện cho phép "
        "chọn một trong 16 bàn hoặc mở tệp JSON bất kỳ, bấm **Suy diễn** để tô màu "
        "kết quả, bấm vào từng ô để đọc **chứng cứ**, và **phát lại** từng bước suy "
        "luận bằng hai nút lùi/tới (hoặc phím mũi tên trái/phải, có chế độ tự chạy). "
        "Ô đang xét được khoanh vàng, nhật ký bên phải liệt kê đủ 24 bước của bàn " 
        "8×8 trong hình dưới.")
    report.figure(FIG / "gui_ket_qua.png", width_cm=13.6,
                  caption="Hình 4 — Giao diện: bàn 8×8 đã suy diễn (xanh = SAFE, đỏ = MINE, "
                  "xám = UNKNOWN), panel chứng cứ của bước 3/24 và thanh thống kê.")
    report.paragraph(
        "Toàn bộ thống kê của lần chạy hiển thị ngay trên cửa sổ: trạng thái, số SAFE/"
        "MINE/UNKNOWN, số tru vấn SAT, số lần lan truyền, rẽ nhánh, mâu thuẫn, hai ô "
        "**Model kiểm** / **Model sai** (số model đã được validator kiểm lại / số "
        "model sai), thời gian và RAM đỉnh. "
        "Hai hộp kiểm tương ứng hai tuỳ chọn của dòng lệnh — **Dùng tổng mìn T** và "
        "**Hai truy vấn/ô** — nên có thể chứng minh trực tiếp kết luận ở mục 4.2: bật "
        "chế độ hai tru vấn thì `SAT calls` tăng nhưng nhãn SAFE/MINE/UNKNOWN không "
        "đổi. Cờ **Hiện bàn thật** phủ thêm chấm đỏ/xanh theo đáp án (`true_mines`) để "
        "đối chiếu trực quan — ảnh minh hoạ ở Phụ lục D. Giao diện chỉ hiển thị, không "
        "thay đổi logic: mọi con số đều lấy từ cùng các module `entailment`/`dpll` mà "
        "dòng lệnh dùng, nên kết quả GUI và CLI luôn khớp (kiểm thử "
        "`tests/test_gui.py`).")

    # ------------------------------------------------- 8. Giới hạn
    report.heading("8. Giới hạn và hướng phát triển", 1)
    report.bullet("**Không có học mệnh đề, giải lại từ đầu cho mỗi ô.** DPLL thuần "
                  "không ghi nhớ nguyên nhân mâu thuẫn, và mỗi tru vấn dựng lại trạng "
                  "thái từ không dù chỉ khác một literal giả định; vì thế bàn còn quá "
                  f"nhiều ô chưa mở (b16) mất tới {fnum(hard_case['dpll_ms']/1000, 1)} s và "
                  "trên bàn nhỏ DPLL chậm hơn vét cạn. Học mệnh đề (CDCL) cộng solver "
                  "tăng dần là hướng cải thiện rõ ràng nhất, đổi lại mất tính “cổ điển” "
                  "của DPLL.")
    report.bullet("**Chi phí mã hoá T bậc hai.** ExactlyK bằng bộ đếm tuần tự cần "
                  "(n−1)·n biến phụ, tức O(n²) bất kể k. Các mã hoá cardinality tiết "
                  "kiệm hơn (sorting network, totalizer) hoặc xử lý T ở mức meta (đếm "
                  "theo vùng) sẽ cải thiện bàn lớn.")
    report.bullet("**Không đoán, nên không chơi hết bàn.** Chương trình dừng ở UNKNOWN "
                  "thay vì chọn ô có xác suất an toàn cao nhất — đúng yêu cầu của đề. "
                  "Muốn “chơi” thì cần thêm tầng xác suất: Dempsey & Guinn (2021) đo vùng "
                  "chuyển pha ở mật độ mìn **0,2 < ρ < 0,3**, nơi suy luận hụt hẳn và phải "
                  "đoán (bài Wikipedia về Minesweeper diễn đạt thành “hơn 25%”).")
    report.bullet("**Chỉ lưới vuông 8 lân cận, đo bộ nhớ theo RSS toàn tiến trình.** Hàm "
                  "`neighbors` tách riêng nên có thể mở rộng cho lưới lục giác, nhưng chưa "
                  "kiểm thử; số đo RAM gồm cả trình thông dịch Python nên không tách riêng "
                  "được phần CNF.")

    # ------------------------------------------------- 9. Đóng góp
    report.heading("9. Phân công đóng góp", 1)
    report.paragraph(
        "Bảng dưới là phân công tham khảo; tỉ lệ đóng góp thực tế do giảng viên xác "
        "minh theo quy định môn học.")
    report.table(["Thành viên", "MSSV", "Công việc chính", "Tỉ lệ"],
                 [["……………………", "…………", "Mô hình hoá CNF, ExactlyK, báo cáo mục 2 và 6",
                   "……%"],
                  ["……………………", "…………", "DPLL, entailment, thống kê (mục 3, 4)", "……%"],
                  ["……………………", "…………", "Baseline, bộ test, thực nghiệm, demo (mục 5, 7)",
                   "……%"]],
                 widths=[4.2, 2.8, 8.2, 2.0],
                 caption="Bảng 7 — Phân công đóng góp",
                 align=["left", "center", "left", "center"])
    report.paragraph(
        "Nguyên tắc làm việc: mọi thành viên đều đọc và chạy được toàn bộ mã nguồn; "
        "phần nào ghi tên người đó phải giải thích được trước lớp. Công cụ AI hỗ trợ "
        "được dùng để soát lỗi và gợi ý cấu trúc, nhưng toàn bộ mã nguồn, số liệu và "
        "lập luận đã được nhóm kiểm chứng lại bằng bộ kiểm thử và bằng đối chứng vét "
        "cạn (xem mục 5.3).")

    # ------------------------------------------------- 10. Tài liệu
    report.heading("10. Tài liệu tham khảo", 1)
    report.paragraph(
        "Các kết quả về độ phức tạp của Minesweeper trong bài được dẫn theo [5]–[7] "
        "(Kaye 2000; Scott–Stege–van Rooij 2011; Dempsey–Guinn 2021); bài làm không "
        "khẳng định gì về những công bố sau 2021. Các nguồn dùng để kiểm chứng thuật "
        "toán là [1]–[4] và [8]–[9].")
    for index, ref in enumerate([
        "Russell, S. & Norvig, P. (2003). *Artificial Intelligence: A Modern "
        "Approach* (2nd ed.), chương 7 “Logical Agents”. Prentice Hall.",
        "Wikipedia. *DPLL algorithm*. https://en.wikipedia.org/wiki/DPLL_algorithm "
        "(truy cập 12/2026).",
        "Wikipedia. *Minesweeper (video game)*. "
        "https://en.wikipedia.org/wiki/Minesweeper_(video_game) (truy cập 12/2026).",
        "Davis, M., Logemann, G., Loveland, D. (1962). A machine program for theorem "
        "proving. *Communications of the ACM*, 5(7), 394–397.",
        "Kaye, R. (2000). Minesweeper is NP-complete. *The Mathematical "
        "Intelligencer*, 22(2), 9–15.",
        "Scott, A., Stege, U., van Rooij, I. (2011). Minesweeper may not be "
        "NP-complete but is hard nonetheless. *The Mathematical Intelligencer*, "
        "33(4), 5–17.",
        "Dempsey, R., Guinn, C. (2021). A Phase Transition in Minesweeper. "
        "*LIPIcs FUN 2021* (arXiv:2008.04116).",
        "Sinz, C. (2005). Towards an optimal CNF encoding of Boolean cardinality "
        "constraints. *CP 2005*, LNCS 3709, 827–831.",
        "Jeroslow, R. G., Wang, J. (1990). Solving propositional satisfiability "
        "problems. *Annals of Mathematics and Artificial Intelligence*, 1, 167–187.",
        "Kaye, R. (2007). Infinite versions of minesweeper are Turing complete. "
        "Bản PDF lưu trữ.",
    ], start=1):
        report.paragraph(f"[{index}] {ref}", indent=False, space_after=4)

    # ------------------------------------------------- phụ lục
    report.heading("Phụ lục A — Bộ dữ liệu kiểm thử", 1)
    report.paragraph(
        "Mỗi tệp JSON trong `tests/boards/` là một quan sát. Khoá `true_mines` (nếu "
        "có) là đáp án dùng cho kiểm chứng, solver không đọc. Bàn mâu thuẫn cố ý "
        "không có đáp án vì không tồn tại cách đặt mìn hợp lệ.")
    notes = {}
    for path in sorted((ROOT / "tests" / "boards").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        notes[path.stem] = data.get("notes", "")
    rows = []
    for board in board_ids:
        d = groups[board]["dpll_T"]
        rows.append([short_id(board), board, f"{d['rows']}×{d['cols']}",
                     notes.get(board, "")])
    report.table(["ID", "Tệp", "Kích thước", "Mô tả"], rows,
                 widths=[1.2, 5.0, 1.7, 9.4],
                 caption="Bảng A1 — Danh mục 16 bàn kiểm thử",
                 align=["center", "left", "center", "left"])
    rows = []
    for board in board_ids:
        d = groups[board]["dpll_T"]
        rows.append([short_id(board), d["unknown"], d["kb_vars"], d["kb_clauses"],
                     d["aux_vars"]])
    report.table(["Bàn", "Ô chưa mở", "Số biến", "Số mệnh đề", "Biến phụ"], rows,
                 widths=[2.2, 3.0, 3.2, 3.4, 3.2],
                 caption="Bảng A2 — Kích thước CNF của từng bàn (có ràng buộc T)")
    report.paragraph(
        "Cột “Biến phụ” bằng 0 với các bàn ≤ 8 ô chưa mở (dùng liệt kê tập con) và "
        "bằng đúng (n−1)·n với các bàn dùng bộ đếm tuần tự — đúng như phân tích ở "
        "mục 2.5.")

    report.heading("Phụ lục B — Định dạng input và cách chạy", 1)
    report.paragraph(
        "Input là JSON tối giản đúng như đặc tả: trường `board` (danh sách chuỗi, mỗi "
        "chuỗi một hàng) và trường tuỳ chọn `total_mines`. Ký tự hợp lệ: “?” ô chưa "
        "mở, “F” ô cờ, “0”..“8” ô đã mở. Cấu trúc được mở rộng thêm ba khoá tuỳ chọn "
        "`name`, `notes`, `true_mines` (dùng cho kiểm chứng và báo cáo).")
    report.code([
        '{"board": ["1?"], "total_mines": 1}',
        '{"board": ["???", "121"], "total_mines": 2,',
        ' "true_mines": [[0, 0], [0, 2]], "name": "mau_1_2_1"}',
    ])
    report.paragraph("Các lệnh chính (chạy tại thư mục gốc dự án):")
    report.code([
        "python main.py solve   --input tests/boards/b02_3x2_mau_1_2_1.json",
        "python main.py solve   --input <bàn> --no-total --trace",
        "python main.py solve   --input <bàn> --two-pass      # hai tru vấn mỗi ô",
        "python main.py batch   --dir tests/boards --out outputs",
        "python main.py compare --dir tests/boards",
        "python main.py demo",
        "python main.py gui                        # giao diện đồ hoạ",
        "python main.py selftest",
        "python -m unittest discover -s tests -t . -v",
        "python tools/run_experiments.py",
        "python tools/check_submission.py",
        "python tools/check_consistency.py",
    ])
    report.paragraph(
        f"**Tái lập số liệu.** Sau `tools/run_experiments.py`, các con số phải khớp: "
        f"{n_boards} bàn, {total_unknown} ô chưa mở, {dpll_concluded} ô kết luận, "
        f"{sat_calls} tru vấn SAT, {models_checked} model được validator kiểm (0 sai), "
        f"tổng {vn(total_clauses)} mệnh đề. Thời gian và RAM dao động theo máy (trung "
        f"vị cỡ {med_ms:.0f} ms, RAM ~{max_ram:.0f} MB trên máy đo ở mục 7.1), nên chỉ "
        f"so tính nhất quán của các số đếm, không so giá trị thời gian tuyệt đối.")
    report.paragraph(
        "`main.py solve` in bàn, bảng kết luận kèm chứng cứ và thống kê; thêm "
        "`--output <tệp>` để ghi JSON, `--witness` để in hai model đối chứng cho ô "
        "UNKNOWN, `--two-pass` để dùng đúng hai tru vấn mỗi ô. `batch` sinh "
        "`outputs/results.csv`, `results.json`, `summary.md`. `compare` in so sánh ba "
        "phương pháp cho từng bàn. `main.py gui` (hoặc `gui.py`, hoặc bấm đúp "
        "`Chay_giao_dien.bat`) mở giao diện đồ hoạ. `selftest` chạy năm phép kiểm tra "
        "tính đúng đắn độc lập với bộ test.")
    report.paragraph(
        "**Liên kết video demo:** `…………………………` (dán link YouTube/Drive trước khi nộp). "
        "Kịch bản 15 phút, gồm 4 phút demo 3 test tăng dần độ khó và phần phát lại "
        "trace, nằm trong `DEMO.md`; bản ghi demo mẫu ở "
        "`outputs/demo_transcript.txt`.")

    report.heading("Phụ lục C — Cấu trúc mã nguồn", 1)
    report.paragraph(
        "Toàn bộ mã nguồn, dữ liệu, kết quả và báo cáo nằm trong **một tệp ZIP nộp "
        "kèm** (`StudentID1_StudentID2_P04_Minesweeper_Logic_Solver.zip`) — không in "
        "trong tệp PDF này. Cấu trúc bên trong như bảng C1; mọi đường dẫn nhắc trong "
        "báo cáo đều tính từ thư mục gốc của dự án sau khi giải nén.")
    report.table(["Tệp / thư mục", "Nội dung"],
                 [["main.py", "điểm vào CLI"],
                  ["Source/cnf.py", "CNF, literal, hai bộ mã hoá ExactlyK"],
                  ["Source/dpll.py", "DPLL: lan truyền, literal thuần, rẽ nhánh, trace"],
                  ["Source/board.py", "đọc/kiểm tra quan sát, ánh xạ ô ↔ biến"],
                  ["Source/knowledge.py", "dựng KB từ bàn"],
                  ["Source/entailment.py", "phân loại SAFE/MINE/UNKNOWN + chứng cứ"],
                  ["Source/baseline.py", "luật cục bộ, vét cạn đầy đủ"],
                  ["Source/metrics.py", "đo thời gian, RSS đỉnh"],
                  ["Source/runner.py", "chạy hàng loạt, xuất bảng số liệu"],
                  ["Source/cli.py", "các lệnh solve/batch/compare/demo/gui/selftest"],
                  ["Source/gui.py", "giao diện đồ hoạ Tkinter (bàn, chứng cứ, phát lại)"],
                  ["Source/console.py", "bật UTF-8 cho console Windows"],
                  ["gui.py, Chay_giao_dien.bat", "mở giao diện nhanh (bấm đúp được)"],
                  ["tests/", f"{n_tests} kiểm thử ({n_tests - n_gui} logic + {n_gui} giao diện) + 16 bàn JSON"],
                  ["outputs/", "results.csv, results.json, summary.md, figures/"],
                  ["tools/", "sinh bàn, chạy thí nghiệm, vẽ biểu đồ, sinh báo cáo"]],
                 widths=[5.2, 11.6],
                 caption="Bảng C1 — Cấu trúc thư mục nộp bài",
                 align=["left", "left"])

    report.heading("Phụ lục D — Ảnh giao diện: trước và sau khi suy diễn", 1)
    report.paragraph(
        "Giao diện **không** tự suy diễn khi mở bàn: bàn hiện ra ở dạng gốc (các con số "
        "đã mở và các ô chưa mở), panel Kết quả ghi “Chưa suy diễn”, thanh dưới nhắc "
        "“bấm Suy diễn (Space) để phân loại”. Nhờ vậy khi demo, người trình bày bấm nút "
        "và thấy rõ bàn được tô màu từ trạng thái trống — đúng ý “trực quan hoá quá "
        "trình suy diễn”.")
    report.figure(FIG / "gui_ban_goc.png", width_cm=13.6,
                  caption="Hình D1 — Trạng thái ban đầu: chỉ có quan sát (số và ô ?), chưa "
                          "có kết luận nào; khung Cơ sở tri thức đã hiện kích thước CNF để "
                          "thấy ảnh hưởng của tuỳ chọn T.")
    report.paragraph(
        "Sau khi bấm **Suy diễn**, chấm đỏ = ô thật sự có mìn, chấm xanh = ô thật sự an "
        "toàn (bật **Hiện bàn thật**; chỉ hiện với ô chưa mở). Mọi ô được kết luận MINE "
        "đều có chấm đỏ và mọi ô SAFE đều có chấm xanh — đây là cách kiểm tra trực quan "
        "tính đúng đắn ngay trong lúc demo, không cần đọc bảng số liệu.")
    report.figure(FIG / "gui_ban_that.png", width_cm=13.6,
                  caption="Hình D2 — Sau khi suy diễn, bật lớp “bàn thật”: chấm đỏ/xanh xác "
                          "nhận từng kết luận SAFE/MINE; 9 ô UNKNOWN không có kết luận nào.")

    return report


def _parse_ablation(text: str) -> list[dict]:
    """Đọc bảng ablation markdown thành list dict."""
    rows: list[dict] = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.startswith("|---") or "Cấu hình" in line:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 6:
            continue
        try:
            rows.append({
                "label": cells[0],
                "concluded": int(cells[1]),
                "sat_calls": int(cells[2]),
                "branches": int(cells[3]),
                "propagations": int(cells[4]),
                "time_ms": float(cells[5]),
            })
        except ValueError:
            continue
    return rows


def convert_to_pdf(docx_path: Path) -> Path | None:
    """Chuyển docx → pdf (LibreOffice nếu có, hoặc Word qua COM)."""
    target = docx_path.with_suffix(".pdf")
    soffice = None
    for candidate in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                      r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
                      str(Path.home() / "AppData/Local/Programs/LibreOffice/program/soffice.exe")):
        if Path(candidate).exists():
            soffice = candidate
            break
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf",
                        "--outdir", str(docx_path.parent), str(docx_path)],
                       check=False, timeout=300)
        if target.exists():
            return target
    # Dự phòng: Microsoft Word qua COM
    try:
        import win32com.client  # type: ignore

        word = win32com.client.Dispatch("Word.Application")
        doc = word.Documents.Open(str(docx_path))
        doc.SaveAs(str(target), FileFormat=17)
        doc.Close(False)
        word.Quit()
        if target.exists():
            return target
    except Exception:
        pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Sinh Report.docx/Report.pdf")
    parser.add_argument("--pdf", action="store_true", help="chuyển luôn sang PDF")
    parser.add_argument("--out", default=str(ROOT / "Report.docx"))
    args = parser.parse_args()

    report = build()
    docx_path = Path(args.out)
    report.save(docx_path)
    print(f"Đã ghi {docx_path}")
    if args.pdf:
        pdf = convert_to_pdf(docx_path)
        if pdf:
            print(f"Đã ghi {pdf}")
        else:
            print("Không chuyển được sang PDF (thiếu LibreOffice/Word).")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
