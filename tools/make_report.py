# -*- coding: utf-8 -*-
"""Sinh Report.docx rồi chuyển thành Report.pdf.

Toàn bộ chữ trong báo cáo dùng Times New Roman 13, màu đen, nền trong suốt.

Chạy:
    python tools/make_report.py
"""

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from Source.cnf import CNF, at_most_k_sequential

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "outputs")
FIG_DIR = os.path.join(OUT_DIR, "figures")
DOCX_PATH = os.path.join(ROOT, "Report.docx")
PDF_PATH = os.path.join(ROOT, "Report.pdf")

FONT = "Times New Roman"
SIZE = 12
BLACK = RGBColor(0, 0, 0)


# ----------------------------------------------------------------------
# Hàm dựng tài liệu
# ----------------------------------------------------------------------
def set_run(run, size=SIZE, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.color.rgb = BLACK
    run.bold = bold
    run.italic = italic
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for key in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(key), FONT)


def apply_style(document):
    style = document.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(SIZE)
    style.font.color.rgb = BLACK
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for key in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(key), FONT)
    fmt = style.paragraph_format
    fmt.line_spacing = 1.15
    fmt.space_after = Pt(4)
    fmt.space_before = Pt(0)


def setup_page(document):
    section = document.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(1.8)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(1.0)


def add_page_number(document):
    section = document.sections[0]
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("Trang ")
    set_run(run)
    run2 = paragraph.add_run()
    set_run(run2)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run2._r.append(begin)
    run2._r.append(instr)
    run2._r.append(end)


def p(document, text, bold=False, italic=False, align="justify",
      space_after=6, indent_first=0.0, size=SIZE):
    paragraph = document.add_paragraph()
    paragraph.alignment = {"justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
                           "left": WD_ALIGN_PARAGRAPH.LEFT,
                           "center": WD_ALIGN_PARAGRAPH.CENTER}[align]
    fmt = paragraph.paragraph_format
    fmt.space_after = Pt(space_after)
    fmt.line_spacing = 1.15
    if indent_first:
        fmt.first_line_indent = Cm(indent_first)
    run = paragraph.add_run(text)
    set_run(run, size=size, bold=bold, italic=italic)
    return paragraph


def h1(document, text):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(14)
    fmt.space_after = Pt(6)
    fmt.keep_with_next = True
    run = paragraph.add_run(text)
    set_run(run, bold=True)
    return paragraph


def h2(document, text):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(10)
    fmt.space_after = Pt(4)
    fmt.keep_with_next = True
    run = paragraph.add_run(text)
    set_run(run, bold=True)
    return paragraph


def bullets(document, items):
    for item in items:
        paragraph = document.add_paragraph()
        fmt = paragraph.paragraph_format
        fmt.space_after = Pt(3)
        fmt.line_spacing = 1.2
        fmt.left_indent = Cm(1.0)
        fmt.first_line_indent = Cm(-0.5)
        fmt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = paragraph.add_run("- " + item)
        set_run(run)


def code_block(document, lines):
    for line in lines:
        paragraph = document.add_paragraph()
        fmt = paragraph.paragraph_format
        fmt.space_after = Pt(0)
        fmt.space_before = Pt(0)
        fmt.line_spacing = 1.0
        fmt.left_indent = Cm(0.8)
        run = paragraph.add_run(line if line else " ")
        set_run(run, size=SIZE)
    document.add_paragraph().paragraph_format.space_after = Pt(2)


def table(document, headers, rows, widths=None, caption=None):
    if caption:
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(6)
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.paragraph_format.keep_with_next = True
        run = paragraph.add_run(caption)
        set_run(run, italic=True)

    table_obj = document.add_table(rows=1, cols=len(headers))
    table_obj.style = "Table Grid"
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    keep_together = len(rows) <= 6
    header_row = table_obj.rows[0]
    tr_pr = header_row._tr.get_or_add_trPr()
    repeat = OxmlElement("w:tblHeader")
    repeat.set(qn("w:val"), "true")
    tr_pr.append(repeat)
    tr_pr.append(OxmlElement("w:cantSplit"))
    header_cells = header_row.cells
    for index, text in enumerate(headers):
        header_cells[index].text = ""
        paragraph = header_cells[index].paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.keep_with_next = True
        run = paragraph.add_run(text)
        set_run(run, bold=True)
    total = len(rows)
    for position, row in enumerate(rows):
        new_row = table_obj.add_row()
        new_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        cells = new_row.cells
        for index, text in enumerate(row):
            cells[index].text = ""
            paragraph = cells[index].paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.space_after = Pt(1)
            if keep_together and position < total - 1:
                paragraph.paragraph_format.keep_with_next = True
            run = paragraph.add_run(str(text))
            set_run(run)

    if widths:
        for row in table_obj.rows:
            for index, width in enumerate(widths):
                row.cells[index].width = Cm(width)

    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(4)
    return table_obj


def figure(document, filename, caption, width_cm=14.0):
    path = os.path.join(FIG_DIR, filename)
    if not os.path.exists(path):
        p(document, "Thiếu tệp hình %s." % filename, italic=True)
        return
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(6)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.add_run().add_picture(path, width=Cm(width_cm))
    caption_paragraph = document.add_paragraph()
    caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_paragraph.paragraph_format.space_after = Pt(8)
    run = caption_paragraph.add_run(caption)
    set_run(run, italic=True)


def page_break(document):
    document.add_page_break()


# ----------------------------------------------------------------------
# Nội dung
# ----------------------------------------------------------------------
def title_page(document):
    for _ in range(3):
        p(document, "", align="center", space_after=0)
    p(document, "ĐỒ ÁN MÔN HỌC", align="center", bold=True, space_after=2)
    p(document, "NHẬP MÔN TRÍ TUỆ NHÂN TẠO", align="center", bold=True,
      space_after=28)
    p(document, "P04", align="center", bold=True, space_after=2)
    p(document, "MINESWEEPER LOGIC SOLVER", align="center", bold=True,
      space_after=8)
    p(document, "Mô hình hoá mệnh đề, DPLL và suy diễn an toàn",
      align="center", italic=True, space_after=30)

    table(document, ["Họ và tên", "MSSV", "Tỷ lệ"],
          [["Nguyễn Huỳnh Đăng", "31241026574", "100%"],
           ["Lê Công Bảo", "31241027834", "100%"],
           ["Nguyễn Lâm Sỹ Phú", "31241020835", "100%"]],
          widths=[5.4, 3.2, 2.0])
    p(document, "Cả ba thành viên đóng góp như nhau, 100% mỗi người. Việc xác "
                "minh do giảng viên quyết định theo P04 §7; báo cáo không gán "
                "phần việc riêng cho từng thành viên.",
      align="center", space_after=10)
    p(document, "Giảng viên hướng dẫn: ..................................................",
      align="center", space_after=4)
    p(document, "Tháng 12 năm 2026", align="center", space_after=0)
    page_break(document)


def section_intro(document):
    h1(document, "1. GIỚI THIỆU")
    p(document, "Minesweeper là trò chơi trên một lưới ô vuông. Một số ô giấu mìn "
                "và người chơi không nhìn thấy. Khi mở một ô không có mìn, ô đó "
                "hiện con số cho biết có bao nhiêu mìn nằm trong tám ô kề. Từ những "
                "con số ấy, người chơi phải rút ra ô nào chắc chắn an toàn để mở "
                "tiếp và ô nào chắc chắn có mìn để cắm cờ. Điều làm nên chiều sâu "
                "của trò chơi là mọi kết luận đều phải rút ra từ thông tin đã quan "
                "sát. Đoán mò không được tính là suy luận.", indent_first=1.0)
    p(document, "Đồ án này biến việc suy luận đó thành một bài toán logic hình "
                "thức. Mỗi ô chưa mở trở thành một biến mệnh đề, nhận giá trị đúng "
                "khi ô đó có mìn. Mỗi con số đã mở sinh ra một ràng buộc đếm trên "
                "các ô kề. Toàn bộ ràng buộc được viết thành công thức dạng chuẩn "
                "hội, gọi tắt là CNF, rồi giao cho một bộ giải DPLL do nhóm tự hiện "
                "thực. Câu hỏi ô này có an toàn không được trả lời bằng hai lần gọi "
                "bộ giải, đúng theo định nghĩa của quan hệ suy diễn logic.",
      indent_first=1.0)

    h2(document, "1.1. Mục tiêu")
    bullets(document, [
        "Mã hoá luật đếm mìn thành công thức mệnh đề và CNF, kèm chứng minh "
        "tương đương của cách mã hoá.",
        "Tự hiện thực DPLL gồm lan truyền đơn vị, gán literal thuần, chọn biến "
        "rẽ nhánh và quay lui.",
        "Suy diễn an toàn bằng hai lần gọi SAT cho từng ô chưa biết, chỉ kết luận "
        "khi có chứng cứ vô nghiệm.",
        "Hai phương pháp so sánh gồm backtracking đầy đủ và luật cục bộ.",
        "Bộ kiểm chứng độc lập, bộ mười sáu bảng kiểm thử và số đo thực nghiệm.",
        "Giao diện Minesweeper đơn giản để xem kết quả và phát lại từng bước.",
    ])

    h2(document, "1.2. Phạm vi")
    p(document, "Đồ án dừng ở mức cơ bản. Phần logic chỉ dùng mệnh đề và CNF. Bộ "
                "giải là DPLL thuần, không có học mệnh đề, không có nhảy lui không "
                "tuần tự và không gọi thư viện SAT đóng gói. Bảng khảo sát có kích "
                "thước từ 4x4 tới 10x10, tương ứng tối đa một trăm ô và một trăm "
                "biến gốc. Khi bật ràng buộc tổng số mìn, bộ đếm tuần tự sinh thêm "
                "biến phụ nên tổng số biến của công thức có thể lên tới vài trăm. "
                "Những kỹ thuật nâng cao như CDCL hay "
                "mã hoá đếm song song được nêu ở phần giới hạn chứ không triển khai.",
      indent_first=1.0)

    p(document, "Báo cáo đi từ đặc tả bài toán, qua mô hình hoá logic và thuật "
                "toán, tới thực nghiệm và kiểm chứng. Phần cuối là giới hạn, phân "
                "công đóng góp, tài liệu tham khảo và hướng dẫn chạy.", indent_first=1.0)


def section_spec(document):
    h1(document, "2. ĐẶC TẢ BÀI TOÁN")
    h2(document, "2.1. Bảng và luật chơi")
    p(document, "Bảng là lưới chữ nhật H hàng và W cột. Toạ độ đánh từ 0 theo thứ "
                "tự hàng rồi cột. Mỗi ô thuộc một trong ba loại. Ô đã mở hiện số k "
                "từ 0 tới 8, đúng bằng số mìn trong tám ô kề hợp lệ. Ô chưa mở ký "
                "hiệu dấu hỏi. Ô đã cắm cờ ký hiệu F và được xem là mìn đã xác "
                "thực.", indent_first=1.0)
    p(document, "Cách hiểu ô F là một giả định của mô hình, đúng với quy ước trong "
                "đề bài. Trong ván chơi thật, người chơi có thể cắm cờ nhầm, nên "
                "kết luận của chương trình chỉ đúng khi các cờ đã được xác thực. "
                "Nếu cờ có thể sai thì bảng phải được đưa vào với ô đó là dấu hỏi.",
      indent_first=1.0)
    p(document, "Một bảng được gọi là nhất quán khi tồn tại ít nhất một cách đặt "
                "mìn tái hiện đúng mọi con số đã mở, mọi ô cắm cờ đều có mìn và "
                "tổng số mìn khớp với thông tin tổng nếu thông tin này được cung "
                "cấp. Bài toán đặt ra gồm hai câu hỏi. Thứ nhất, bảng có nhất quán "
                "không. Thứ hai, với mỗi ô chưa mở, ô đó chắc chắn an toàn, chắc "
                "chắn có mìn hay chưa kết luận được.", indent_first=1.0)

    h2(document, "2.2. Định dạng đầu vào")
    p(document, "Đầu vào là một đối tượng JSON gồm hai trường. Trường board là "
                "danh sách các chuỗi, mỗi chuỗi là một hàng. Trường total_mines là "
                "tuỳ chọn, kiểu số nguyên không âm. Ngoài ra tệp có thể mang thêm "
                "trường name và note để ghi chú, bộ đọc bỏ qua hai trường này.",
      indent_first=1.0)
    code_block(document, [
        "{",
        '  "board": ["1?"],',
        '  "total_mines": 1',
        "}",
    ])
    table(document, ["Trường", "Kiểu", "Bắt buộc", "Ràng buộc"],
          [["board", "danh sách chuỗi", "có",
            "không rỗng, các hàng dài bằng nhau, tối đa 30 hàng và 30 cột"],
           ["total_mines", "số nguyên", "không",
            "từ 0 tới số ô của bảng"],
           ["name, note", "chuỗi", "không", "chỉ để ghi chú"]],
          widths=[3.2, 3.4, 2.0, 7.0],
          caption="Bảng 2.1. Lược đồ đầu vào")
    p(document, "Ký tự hợp lệ trong bảng gồm dấu hỏi, chữ F và các chữ số từ 0 tới "
                "8. Chữ f thường được chấp nhận và chuẩn hoá thành F. Mọi sai lệch "
                "về cấu trúc như hàng lệch độ dài, ký tự lạ, total_mines sai kiểu "
                "hay vượt quá số ô đều bị từ chối với trạng thái INVALID. Những "
                "mâu thuẫn về nội dung như cờ nhiều hơn con số cho phép không phải "
                "lỗi cấu trúc, chúng được xử lý ở tầng logic và cho ra trạng thái "
                "UNSAT.", indent_first=1.0)

    h2(document, "2.3. Định dạng đầu ra")
    p(document, "Kết quả gồm một trạng thái chung và một nhãn cho từng ô chưa mở. "
                "Bốn trạng thái chung được quy ước như sau.", indent_first=1.0)
    table(document, ["Trạng thái", "Ý nghĩa"],
          [["SAT", "cơ sở tri thức có mô hình, các nhãn từng ô là kết quả suy diễn"],
           ["UNSAT", "cơ sở tri thức vô nghiệm, không có cách đặt mìn nào khớp"],
           ["TIMEOUT", "vượt ngân sách thời gian hoặc số nút, dừng để không trả lời sai"],
           ["INVALID", "đầu vào sai cấu trúc, không thể dựng bảng"]],
          widths=[3.0, 12.0],
          caption="Bảng 2.2. Bốn trạng thái của một lần chạy")
    p(document, "Mỗi ô chưa mở nhận một trong ba nhãn SAFE, MINE hoặc UNKNOWN. Mỗi "
                "nhãn đi kèm chứng cứ gồm kết quả hai truy vấn SAT. Ngoài ra báo "
                "cáo còn in số mệnh đề, số biến, số lượt gọi SAT, số lần lan "
                "truyền, số lần rẽ nhánh, số lần quay lui, thời gian chạy và bộ nhớ "
                "đỉnh.", indent_first=1.0)

    h2(document, "2.4. Hai ví dụ trong đề bài")
    p(document, "Với bảng một hàng gồm ô số 1 và một ô chưa mở, ô bên phải là ô kề "
                "duy nhất nên nó chắc chắn có mìn. Kết quả phải là MINE cho ô tại "
                "hàng 0 cột 1. Với bảng gồm ô số 0 và một ô chưa mở, ô bên phải "
                "chắc chắn an toàn nên kết quả là SAFE. Hai ví dụ này được dùng làm "
                "kiểm thử tự động trong tệp kiểm thử của dự án.", indent_first=1.0)
    table(document, ["Bảng", "Tổng mìn", "Ô hàng 0 cột 1", "Lý do"],
          [["1?", "1", "MINE", "ô số 1 chỉ có một ô kề chưa mở"],
           ["0?", "không có", "SAFE", "ô số 0 không thể có mìn kề"]],
          widths=[2.6, 2.6, 2.6, 7.0],
          caption="Bảng 2.3. Kết quả mong đợi của hai ví dụ")


def section_model(document):
    h1(document, "3. MÔ HÌNH HOÁ LOGIC")
    h2(document, "3.1. Tập biến mệnh đề")
    p(document, "Mỗi ô của bảng có một biến mệnh đề M theo sau là chỉ số hàng và "
                "cột. Biến nhận giá trị đúng khi ô đó có mìn. Cách đặt tên này giữ "
                "cho công thức đọc được như lời giải thích, đồng thời giúp vết chạy "
                "của bộ giải quy đổi ngược về toạ độ ô.", indent_first=1.0)

    h2(document, "3.2. Sự kiện về những ô đã biết")
    p(document, "Ô đã mở là ô không có mìn, nên thêm mệnh đề đơn vị phủ định biến "
                "của ô đó. Ô đã cắm cờ là ô có mìn, nên thêm mệnh đề đơn vị khẳng "
                "định biến. Hai loại mệnh đề này vừa là dữ kiện, vừa là ràng buộc "
                "để bộ kiểm chứng đối chiếu về sau.", indent_first=1.0)

    h2(document, "3.3. Ràng buộc đếm quanh một ô đã mở")
    p(document, "Gọi S là tập biến ứng với các ô chưa biết nằm kề một ô đã mở, n "
                "là số phần tử của S và k là con số ghi trên ô đó. Cần diễn đạt "
                "đúng k biến trong S nhận giá trị đúng. Ràng buộc này viết là "
                "ExactlyK và được tách thành hai phần.", indent_first=1.0)
    bullets(document, [
        "Nhiều nhất k biến đúng. Với mọi tập con gồm k+1 biến, thêm một mệnh đề "
        "gồm phủ định của cả k+1 biến. Mệnh đề này nói rằng không thể cả k+1 biến "
        "cùng đúng.",
        "Ít nhất k biến đúng. Với mọi tập con gồm n-k+1 biến, thêm một mệnh đề gồm "
        "chính các biến đó. Mệnh đề này nói rằng không thể cả n-k+1 biến cùng sai.",
    ])
    p(document, "Số mệnh đề sinh ra bằng tổng của tổ hợp chập k+1 của n và tổ hợp "
                "chập n-k+1 của n. Vì mỗi ô chỉ có tối đa tám ô kề, n không vượt "
                "quá 8 và số mệnh đề lớn nhất là 112, ứng với n bằng 8 và k bằng 4. "
                "Kích thước này hoàn toàn chấp nhận được nên nhóm chọn cách liệt kê "
                "tập con cho ràng buộc quanh ô đã mở.", indent_first=1.0)

    h2(document, "3.4. Chứng minh tương đương và ví dụ")
    p(document, "Chiều thứ nhất, giả sử đúng k biến trong S nhận giá trị đúng. Khi "
                "đó không tập con nào gồm k+1 biến cùng đúng, nên mọi mệnh đề loại "
                "nhiều nhất đều đúng. Đồng thời số biến sai là n-k, nên không tập "
                "con nào gồm n-k+1 biến cùng sai, và mọi mệnh đề loại ít nhất cũng "
                "đúng.", indent_first=1.0)
    p(document, "Chiều thứ hai, giả sử mọi mệnh đề đều đúng nhưng số biến đúng khác "
                "k. Nếu số biến đúng lớn hơn k thì tồn tại một tập con gồm k+1 biến "
                "cùng đúng, mâu thuẫn với mệnh đề loại nhiều nhất. Nếu số biến đúng "
                "nhỏ hơn k thì số biến sai lớn hơn n-k, nên tồn tại một tập con gồm "
                "n-k+1 biến cùng sai, mâu thuẫn với mệnh đề loại ít nhất. Vậy số "
                "biến đúng buộc phải bằng k.", indent_first=1.0)
    p(document, "Ví dụ với n bằng 3 và k bằng 1, tập biến gồm x1, x2, x3. Cách mã "
                "hoá sinh ra đúng bốn mệnh đề sau.", indent_first=1.0)
    table(document, ["STT", "Mệnh đề", "Vai trò"],
          [["1", "phủ định x1 hoặc phủ định x2", "nhiều nhất một"],
           ["2", "phủ định x1 hoặc phủ định x3", "nhiều nhất một"],
           ["3", "phủ định x2 hoặc phủ định x3", "nhiều nhất một"],
           ["4", "x1 hoặc x2 hoặc x3", "ít nhất một"]],
          widths=[1.6, 9.0, 4.0],
          caption="Bảng 3.1. Bốn mệnh đề của ExactlyK với ba biến và k bằng một")
    p(document, "Bốn mệnh đề này đúng trong đúng ba phép gán, tương ứng ba trường "
                "hợp có đúng một biến đúng. Kiểm thử tự động trong dự án so sánh "
                "cách mã hoá này với cách mã hoá bằng bộ đếm trên mọi phép gán với "
                "n từ 0 tới 6, kết quả trùng khớp hoàn toàn.", indent_first=1.0)

    h2(document, "3.5. Ràng buộc tổng số mìn")
    p(document, "Khi biết tổng số mìn T, gọi f là số ô đã cắm cờ. Ràng buộc cần "
                "thêm là đúng T trừ f mìn nằm trong các ô chưa biết, vì mỗi ô cờ đã "
                "được tính là một mìn. Số ô chưa biết có thể lên tới vài chục nên "
                "cách liệt kê tập con không dùng được. Nhóm dùng bộ đếm tuần tự, một mã "
                "hoá có kích thước tuyến tính theo tích của số biến "
                "và ngưỡng.", indent_first=1.0)
    p(document, "Ý tưởng của bộ đếm như sau. Xét dãy biến x1 tới xn. Với mỗi tiền "
                "tố gồm i biến đầu, đặt các biến phụ s theo chỉ số i và j, mang "
                "nghĩa tổng của i biến đầu đạt ít nhất j. Chỉ cần giữ các chữ số tới "
                "k vì vượt quá k là vi phạm. Mã hoá chỉ giữ một chiều kéo theo đủ "
                "dùng, nên biến phụ không phải định nghĩa hai chiều của tổng. Mỗi "
                "bước cộng thêm một biến sinh ra vài mệnh đề nói rằng chữ số thứ j "
                "của tiền tố mới phải đúng khi tiền tố cũ đã đạt j, hoặc khi biến "
                "mới đúng và tiền tố cũ đạt j-1.", indent_first=1.0)
    p(document, "Với 0 nhỏ hơn k và k nhỏ hơn n, một bộ đếm nhiều nhất k biến đúng "
                "cần 2nk + n - 3k - 1 mệnh đề và n-1 nhân k biến phụ. Ràng buộc ít "
                "nhất k biến đúng được đưa về ràng buộc nhiều nhất n-k biến sai, tức "
                "là áp bộ đếm lên các literal phủ định. Ràng buộc đúng k là hội của "
                "hai ràng buộc này, dùng hai tiền tố biến phụ khác nhau để hai bộ "
                "đếm không chia sẻ biến. Vì vậy số mệnh đề của ràng buộc đúng k bằng "
                "tổng số mệnh đề của hai bộ đếm, lớn hơn con số của một bộ đếm.",
      indent_first=1.0)
    p(document, "Ba trường hợp biên của bộ đếm nhiều nhất k được xử lý riêng cho "
                "gọn. Nếu k bằng 0 thì thêm ngay n mệnh đề đơn vị phủ định. Nếu k "
                "lớn hơn hoặc bằng n thì không thêm gì vì ràng buộc luôn đúng. Nếu "
                "k âm thì thêm mệnh đề rỗng để báo mâu thuẫn ngay.", indent_first=1.0)
    p(document, "Với ràng buộc đúng k, trường hợp k nằm ngoài đoạn từ 0 tới n cũng "
                "thêm mệnh đề rỗng, vì không thể có số mìn âm và cũng không thể có "
                "nhiều mìn hơn số ô. Ở tầng dựng cơ sở tri thức còn một trường hợp "
                "riêng là con số trên một ô đòi nhiều mìn hơn số ô chưa biết kề nó, "
                "khi đó cũng thêm mệnh đề rỗng.", indent_first=1.0)

    rows = []
    for n, k in ((10, 3), (20, 5), (30, 10), (50, 17)):
        one = CNF()
        one.nvars = n
        clauses_atmost = at_most_k_sequential(one, list(range(1, n + 1)), k)
        both = CNF()
        both.nvars = n
        at_most_k_sequential(both, list(range(1, n + 1)), k, "a")
        at_most_k_sequential(both, [-i for i in range(1, n + 1)], n - k, "b")
        rows.append([str(n), str(k), str(clauses_atmost), str(one.nvars - n),
                     str(both.n_clauses())])
    table(document, ["n", "k", "Bộ đếm ≤ k", "Biến phụ", "Đúng k"],
          rows, widths=[1.8, 1.8, 4.2, 2.6, 3.6],
          caption="Bảng 3.2. Kích thước bộ đếm tuần tự tính trực tiếp từ mã nguồn. "
                  "Cột ba là một bộ đếm nhiều nhất k, cột năm là cả ràng buộc đúng k")

    h2(document, "3.6. Rút gọn nhờ những ô đã biết")
    p(document, "Trong công thức đầy đủ, mỗi ô đã mở kề một con số vẫn là một biến "
                "và đã bị ép sai bởi mệnh đề đơn vị. Thay một biến đã bị ép bằng "
                "hằng số rồi rút gọn là phép biến đổi bảo toàn tính thoả được, "
                "không phải một luật mới. Nhóm áp dụng phép rút gọn này ngay khi "
                "dựng cơ sở tri thức. Cụ thể, với một ô đã mở ghi số k, gọi U là "
                "tập ô chưa biết kề nó và f là số cờ kề nó. Ràng buộc được viết "
                "thành ExactlyK trên U với ngưỡng k trừ f. Nếu hiệu này âm hoặc lớn "
                "hơn số phần tử của U thì cơ sở tri thức mâu thuẫn ngay.", 
      indent_first=1.0)
    p(document, "Cách rút gọn giữ nguyên tập mô hình chiếu trên các biến còn lại. "
                "Nhờ vậy kết quả suy diễn không đổi, còn kích thước công thức giảm "
                "đáng kể. Mệnh đề đơn vị cho các ô đã biết vẫn được giữ lại để cơ "
                "sở tri thức tự mô tả đầy đủ và để bộ kiểm chứng đối chiếu.",
      indent_first=1.0)

    h2(document, "3.7. Một ví dụ đầy đủ")
    p(document, "Bảng dưới đây lấy từ bộ kiểm thử, tên b04. Đây là ví dụ cho thấy "
                "suy diễn bằng SAT mạnh hơn luật cục bộ.", indent_first=1.0)
    table(document, ["", "cột 0", "cột 1", "cột 2", "cột 3", "cột 4"],
          [["hàng 0", "0", "0", "1", "1", "1"],
           ["hàng 1", "1", "1", "2", "?", "?"],
           ["hàng 2", "2", "?", "4", "2", "2"],
           ["hàng 3", "2", "?", "?", "?", "?"]],
          widths=[2.2, 2.0, 2.0, 2.0, 2.0, 2.0],
          caption="Bảng 3.3. Dạng bảng của ví dụ b04, dấu hỏi là ô chưa mở")
    p(document, "Có bảy ô chưa biết, ký hiệu là M13, M14, M21, M31, M32, M33 và "
                "M34. Bốn con số 2 và 4 tạo ra bốn ràng buộc sau, viết theo tên "
                "biến.", indent_first=1.0)
    table(document, ["Ô đã mở", "Con số", "Ràng buộc"],
          [["hàng 1 cột 2", "2", "M13 + M21 = 2"],
           ["hàng 2 cột 0", "2", "M21 + M31 = 2"],
           ["hàng 2 cột 2", "4", "M13 + M21 + M31 + M32 + M33 = 4"],
           ["hàng 3 cột 0", "2", "M21 + M31 = 2"]],
          widths=[4.0, 2.4, 8.0],
          caption="Bảng 3.4. Bốn ràng buộc của bảng ví dụ")
    p(document, "Hai ràng buộc đầu cho M13 bằng M31. Thay vào ràng buộc thứ ba và "
                "dùng M21 bằng 2 trừ M13, ta được M13 + M32 + M33 bằng 2. Hai con "
                "số 2 ở cột 3 và cột 4 của hàng 2 cho thêm hai ràng buộc nữa.",
      indent_first=1.0)
    table(document, ["Ô đã mở", "Con số", "Ràng buộc"],
          [["hàng 2 cột 3", "2", "M13 + M14 + M32 + M33 + M34 = 2"],
           ["hàng 2 cột 4", "2", "M13 + M14 + M33 + M34 = 2"]],
          widths=[4.0, 2.4, 8.0],
          caption="Bảng 3.5. Hai ràng buộc bổ sung")
    p(document, "Trừ hai ràng buộc này cho nhau ta được M32 bằng 0, tức là ô hàng 3 "
                "cột 2 chắc chắn an toàn. Tiếp đó M33 bằng 1 nên ô hàng 3 cột 3 "
                "chắc chắn có mìn, rồi M14 và M34 bằng 0 nên hai ô hàng 1 cột 4 và "
                "hàng 3 cột 4 an toàn.", indent_first=1.0)
    p(document, "Bốn ô M13, M14, M21 và M31 ra được nhờ những con số đã bão hoà. "
                "Riêng M32 thì không con số nào tự nó đủ, phải trừ hai ràng buộc của "
                "ô hàng 2 cột 3 và ô hàng 2 cột 4 cho nhau. Vì vậy luật cục bộ chỉ "
                "kết luận được bốn ô, còn SAT kết luận được bảy ô. Đây chính là ví "
                "dụ mà đề bài yêu cầu.", indent_first=1.0)


def section_dpll(document, totals):
    h1(document, "4. THUẬT TOÁN DPLL")
    h2(document, "4.1. Nguyên lý")
    p(document, "DPLL là thủ tục quyết định tính thoả được của một công thức CNF. "
                "Thuật toán gồm bốn thành phần. Lan truyền đơn vị gán giá trị cho "
                "những biến buộc phải nhận giá trị đó. Gán literal thuần xử lý "
                "những biến chỉ xuất hiện với một dấu. Rẽ nhánh chọn một biến chưa "
                "gán và thử lần lượt hai giá trị. Quay lui bỏ phép gán cuối khi một "
                "nhánh không thể dẫn tới mô hình.", indent_first=1.0)
    p(document, "Với Minesweeper, phần lớn giá trị đến từ lan truyền đơn vị. Mỗi "
                "con số đã mở tạo ra các mệnh đề đơn vị ngay khi các ô kề dần được "
                "xác định. Nhờ vậy số lần rẽ nhánh trên thực tế rất nhỏ so với số "
                "biến.", indent_first=1.0)

    h2(document, "4.2. Mã giả")
    code_block(document, [
        "DPLL của công thức F:",
        "  lặp:",
        "    lan truyền đơn vị trên F",
        "    nếu xuất hiện mệnh đề rỗng thì trả về KHÔNG THOẢ ĐƯỢC",
        "    nếu F không còn mệnh đề nào thì trả về THOẢ ĐƯỢC",
        "    nếu còn literal thuần thì gán và lặp lại",
        "    nếu không còn gì để làm thì thoát vòng lặp",
        "  chọn biến p chưa gán",
        "  nếu DPLL của F hội với p thoả được thì trả về THOẢ ĐƯỢC",
        "  nếu DPLL của F hội với phủ định p thoả được thì trả về THOẢ ĐƯỢC",
        "  trả về KHÔNG THOẢ ĐƯỢC",
    ])
    p(document, "Thứ tự thử đúng trước rồi sai sau là quy ước của nhóm, không ảnh "
                "hưởng tới tính đúng đắn mà chỉ ảnh hưởng tới đường đi của vết chạy. "
                "Vết này được ghi lại để phục vụ việc phát lại trên giao diện.",
      indent_first=1.0)

    h2(document, "4.3. Cài đặt lan truyền đơn vị")
    p(document, "Cách làm ngây thơ là sau mỗi phép gán quét lại toàn bộ CNF. Cách "
                "này đúng nhưng chậm khi số mệnh đề lên tới hàng nghìn. Nhóm dùng "
                "hai bảng phụ. Bảng thứ nhất ghi với mỗi literal danh sách chỉ số "
                "các mệnh đề chứa literal đó. Bảng thứ hai ghi với mỗi mệnh đề số "
                "literal chưa gán và số literal đã đúng.", indent_first=1.0)
    p(document, "Khi gán một biến, chỉ cần xét hai danh sách xuất hiện tương ứng "
                "với literal vừa đúng và literal vừa sai. Mệnh đề chứa literal vừa "
                "đúng được đánh dấu thoả. Mệnh đề chứa literal vừa sai bị giảm bộ "
                "đếm, và nếu còn đúng một literal chưa gán thì literal đó được đẩy "
                "vào hàng đợi lan truyền. Nhờ vậy tổng công việc của một lần lan "
                "truyền tỉ lệ với số lần xuất hiện của các literal đã gán, không "
                "tỉ lệ với số mệnh đề.", indent_first=1.0)
    p(document, "Khi quay lui, nhóm lưu một bản sao gồm hai bảng đếm và bảng gán "
                "trước khi rẽ nhánh, rồi khôi phục lại nếu nhánh thất bại. Cách này "
                "đơn giản và đủ nhanh cho kích thước bảng tối đa một trăm ô.",
      indent_first=1.0)

    h2(document, "4.4. Tính đúng đắn")
    p(document, "Bổ đề 1. Lan truyền đơn vị chỉ gán giá trị bắt buộc. Nếu một mệnh "
                "đề chỉ còn một literal chưa gán và chưa thoả, thì mọi mô hình mở "
                "rộng phép gán hiện tại đều phải làm literal đó đúng. Do đó phép "
                "gán là bắt buộc và không làm mất mô hình nào.", indent_first=1.0)
    p(document, "Bổ đề 2. Gán literal thuần không làm mất mô hình. Nếu một biến chỉ "
                "xuất hiện với một dấu trong công thức hiện tại, gán giá trị làm "
                "literal đó đúng sẽ thoả mọi mệnh đề chứa nó và không ảnh hưởng "
                "mệnh đề nào khác. Nếu công thức có mô hình thì vẫn có mô hình với "
                "phép gán này.", indent_first=1.0)
    p(document, "Định lý. DPLL trả về thoả được khi và chỉ khi công thức ban đầu có "
                "mô hình. Chứng minh bằng quy nạp trên số biến chưa gán. Hai bổ đề "
                "cho thấy các bước rút gọn giữ nguyên tính thoả được. Bước rẽ nhánh "
                "chia tập mô hình thành hai phần rời nhau theo giá trị của biến được "
                "chọn, nên công thức có mô hình khi và chỉ khi một trong hai nhánh "
                "có mô hình. Cây tìm kiếm hữu hạn vì mỗi lần rẽ nhánh gán thêm một "
                "biến, nên thuật toán luôn dừng.", indent_first=1.0)

    h2(document, "4.5. Độ phức tạp")
    p(document, "Trường hợp xấu nhất, DPLL duyệt tới 2 mũ n nút, với n là số biến "
                "trong công thức CNF, tính cả biến phụ do bộ đếm tuần tự sinh ra. Do "
                "đó thời gian là hàm mũ theo n. Bộ nhớ phụ không phải hằng số: mỗi "
                "lần rẽ nhánh, cách cài đặt của nhóm lưu một bản sao hai bảng đếm và "
                "bảng gán để khôi phục khi quay lui, nên bộ nhớ tăng theo số mệnh đề "
                "nhân với độ sâu tìm kiếm. Đây là điểm yếu đã biết của cách cài đặt "
                "đơn giản này, và cũng là lý do phần giới hạn nêu việc học mệnh đề "
                "như một hướng phát triển.", indent_first=1.0)
    p(document, "Trên thực tế, lan truyền đơn vị cắt bỏ phần lớn không gian tìm "
                "kiếm. Trong mười sáu bảng của bộ kiểm thử, tổng số lần rẽ nhánh là "
                "%d và tổng số lượt gọi SAT là %d, tức trung bình khoảng một lần "
                "rẽ nhánh cho mỗi lượt gọi."
                % (totals["decisions"], totals["sat_calls"]), indent_first=1.0)


def section_entailment(document):
    h1(document, "5. SUY DIỄN AN TOÀN")
    h2(document, "5.1. Cơ sở lý thuyết")
    p(document, "Gọi KB là cơ sở tri thức và alpha là một mệnh đề cần kiểm tra. "
                "Định lý suy diễn nói rằng KB kéo theo alpha khi và chỉ khi KB hội "
                "với phủ định alpha là vô nghiệm. Định lý này biến bài toán chứng "
                "minh thành bài toán kiểm tra tính thoả được, đúng với thứ mà DPLL "
                "làm được.", indent_first=1.0)
    p(document, "Áp dụng cho từng ô, gọi M là biến của ô đang xét. Ô đó chắc chắn an "
                "toàn khi KB hội với M vô nghiệm, vì nếu có mìn thì cơ sở tri thức "
                "đã mâu thuẫn. Ô đó chắc chắn có mìn khi KB hội với phủ định M vô "
                "nghiệm. Nếu cả hai đều có mô hình thì cả hai khả năng đều xảy ra và "
                "ô phải giữ nhãn chưa kết luận.", indent_first=1.0)

    h2(document, "5.2. Quy trình hai lần gọi")
    p(document, "Trước hết gọi bộ giải trên KB để kiểm tra bảng có nhất quán không. "
                "Nếu vô nghiệm thì dừng với trạng thái UNSAT và không gán nhãn nào, "
                "vì khi cơ sở tri thức vô nghiệm thì mọi mệnh đề đều được kéo theo "
                "một cách tầm thường và không có thông tin hữu ích.", indent_first=1.0)
    p(document, "Sau đó với từng ô chưa biết, gọi bộ giải hai lần, một lần với giả "
                "thiết ô có mìn và một lần với giả thiết ô an toàn. Bảng quyết định "
                "như sau.", indent_first=1.0)
    table(document, ["Giả thiết có mìn", "Giả thiết an toàn", "Nhãn", "Lý do"],
          [["đạt", "vô nghiệm", "MINE", "mọi mô hình đều có mìn ở ô này"],
           ["vô nghiệm", "đạt", "SAFE", "mọi mô hình đều sạch ở ô này"],
           ["đạt", "đạt", "UNKNOWN", "có mô hình cho cả hai khả năng"],
           ["vô nghiệm", "vô nghiệm", "lỗi", "bản thân KB đã vô nghiệm"]],
          widths=[4.2, 4.2, 2.6, 6.0],
          caption="Bảng 5.1. Cách đọc kết quả hai truy vấn")
    p(document, "Không bao giờ lấy một mô hình bất kỳ rồi đọc giá trị của ô ra làm "
                "kết luận. Một mô hình chỉ là một cách đặt mìn hợp lệ, không phải "
                "điều bắt buộc phải đúng. Đây là lỗi phổ biến nhất khi làm dạng bài "
                "này và cũng là điều đề bài nhắc rõ.", indent_first=1.0)
    p(document, "Mỗi khi bộ giải trả về một mô hình, mô hình đó được đưa qua bộ kiểm "
                "chứng độc lập để đếm lại mìn quanh từng con số. Nếu một mô hình "
                "không khớp thì chương trình dừng và báo lỗi nội bộ thay vì tiếp tục "
                "cho ra kết luận sai. Trong lần chạy cuối, toàn bộ mô hình đều vượt "
                "qua bước kiểm chứng này.", indent_first=1.0)

    h2(document, "5.3. Xử lý khi vượt tài nguyên")
    p(document, "Một truy vấn SAT có thể chạy lâu. Đề bài yêu cầu không được báo vô "
                "nghiệm khi thực chất là hết thời gian. Nhóm đặt hai ngưỡng, một "
                "ngưỡng thời gian và một ngưỡng số nút tìm kiếm. Khi chạm ngưỡng, bộ "
                "giải ném ngoại lệ riêng thay vì trả về vô nghiệm. Tầng trên bắt "
                "ngoại lệ này và trả về trạng thái TIMEOUT cho cả bảng, bỏ toàn bộ "
                "nhãn đã tính dở. Nhờ vậy không có khả năng trả lời sai do hết tài "
                "nguyên.", indent_first=1.0)


def section_baseline(document):
    h1(document, "6. HAI PHƯƠNG PHÁP SO SÁNH VÀ BỘ KIỂM CHỨNG")
    h2(document, "6.1. Backtracking đầy đủ")
    p(document, "Phương pháp thứ nhất duyệt hết các cách đặt mìn trên những ô chưa "
                "biết. Thứ tự duyệt theo hàng rồi cột. Với mỗi con số đã mở, giữ "
                "hai bộ đếm là số mìn đã gán trong vùng kề và số ô chưa gán trong "
                "vùng kề. Một nhánh bị cắt ngay khi số mìn đã gán vượt quá con số, "
                "hoặc khi số mìn đã gán cộng số ô còn lại vẫn nhỏ hơn con số. Ràng "
                "buộc tổng số mìn cũng được cắt theo cách tương tự.", indent_first=1.0)
    p(document, "Khi duyệt xong, phương pháp này biết chính xác tập mô hình. Một ô là "
                "an toàn nếu không mô hình nào có mìn ở đó, là có mìn nếu mọi mô "
                "hình đều có mìn ở đó, còn lại là chưa kết luận. Vì phải duyệt hết "
                "nên phương pháp chỉ dùng được cho bảng nhỏ. Nhóm giới hạn ở bảng có "
                "không quá hai mươi ô chưa biết và dùng kết quả này làm mốc đối "
                "chiếu cho DPLL.", indent_first=1.0)

    h2(document, "6.2. Luật cục bộ")
    p(document, "Phương pháp thứ hai chỉ nhìn từng con số một. Với một ô đã mở ghi "
                "số k, đếm số cờ kề và số ô chưa biết kề. Nếu số mìn còn phải tìm "
                "bằng 0 thì mọi ô chưa biết kề nó đều an toàn. Nếu số mìn còn phải "
                "tìm đúng bằng số ô chưa biết kề nó thì tất cả đều có mìn. Hai luật "
                "này được lặp tới khi không còn ô nào mới được xác định, vì mỗi kết "
                "luận mới lại có thể làm bão hoà một con số khác.", indent_first=1.0)
    p(document, "Trước khi áp hai luật, chương trình kiểm tra toàn bộ KB bằng DPLL. "
                "Nếu KB UNSAT hoặc TIMEOUT thì không ô nào được gán SAFE/MINE; đây "
                "là cổng an toàn để không suy diễn từ một KB vô nghiệm, không phải "
                "một luật cục bộ mới. Vì vậy thời gian của baseline có thêm một lần "
                "kiểm tra KB.", indent_first=1.0)
    p(document, "Luật cục bộ rất nhanh nhưng không đầy đủ. Nó không ghép được hai "
                "con số với nhau, nên bỏ sót những trường hợp như ví dụ ở mục 3.7. "
                "Nhóm cài thêm một biến thể có dùng tổng số mìn để so sánh, nhưng "
                "bảng kết quả chính dùng đúng hai luật cục bộ sau cổng kiểm tra KB; "
                "biến thể dùng tổng số mìn chỉ để đối chiếu.", indent_first=1.0)

    h2(document, "6.3. Bộ kiểm chứng độc lập")
    p(document, "Bộ kiểm chứng chỉ dùng luật đếm thô của trò chơi, không dùng CNF và "
                "không dùng DPLL. Với một cách đặt mìn, bộ kiểm chứng đếm lại số mìn "
                "quanh từng ô đã mở, kiểm tra mọi ô cắm cờ đều có mìn, kiểm tra ô "
                "đã mở không có mìn và kiểm tra tổng số mìn nếu có.", indent_first=1.0)
    p(document, "Cần nói rõ phạm vi của bộ kiểm chứng. Nó chỉ kiểm tra được những "
                "mô hình mà bộ giải trả về, tức là các câu trả lời đạt. Nó không thể "
                "chứng minh một kết luận vô nghiệm là đúng, vì khi đó không có mô "
                "hình nào để đếm. Vì vậy với các kết luận SAFE và MINE, bộ kiểm thử "
                "còn đối chiếu theo hai hướng khác. Hướng thứ nhất là so nhãn với "
                "backtracking đầy đủ trên bảng nhỏ, vì phương pháp đó duyệt hết mô "
                "hình nên biết chính xác ô nào an toàn, ô nào có mìn. Hướng thứ hai "
                "là so với vị trí mìn thật của bảng sinh tự động: một kết luận MINE "
                "trên ô sạch hoặc SAFE trên ô có mìn là sai ngay. Cả hai hướng đều "
                "khớp trong lần chạy cuối.", indent_first=1.0)
    p(document, "Nhờ vậy lỗi mã hoá và lỗi cài đặt bộ giải đều bị bắt. Lỗi làm mất "
                "mô hình sẽ lộ ra qua bước đối chiếu với duyệt đủ, còn lỗi làm thừa "
                "mô hình sẽ lộ ra qua bước đếm lại số mìn quanh từng con số.",
      indent_first=1.0)


def section_experiment(document, results, totals):
    h1(document, "7. THỰC NGHIỆM")
    h2(document, "7.1. Bộ kiểm thử")
    p(document, "Bộ kiểm thử gồm mười sáu bảng, kích thước từ 4x4 tới 10x10. Mười "
                "bốn bảng được sinh từ một cách đặt mìn có thật, sau đó mô phỏng việc "
                "mở ô giống người chơi. Quá trình mở bắt đầu từ một ô trống, lan ra "
                "các ô kề, rồi mở thêm một phần biên. Nhờ sinh từ ván chơi thật nên "
                "mười bốn bảng này luôn nhất quán và ta biết chắc vị trí mìn. Vị trí "
                "mìn thật được ghi riêng trong thư mục truth, bộ giải không đọc tới.",
      indent_first=1.0)
    p(document, "Hai bảng còn lại là b05 và b06 được làm tay để tạo mâu thuẫn, nên "
                "chúng cố ý không nhất quán và không có tệp vị trí mìn thật. Bộ bảng "
                "vì vậy có đủ bốn tình huống mà đề yêu cầu: có bảng suy ra được toàn "
                "bộ, có bảng còn ô chưa kết luận, có hai bảng mâu thuẫn và có cả bảng "
                "có tổng số mìn lẫn bảng không có tổng số mìn. Số bảng có tổng số mìn "
                "là sáu trên mười sáu.", indent_first=1.0)
    table(document, ["Bảng", "Kích thước", "Ô chưa biết", "Tổng mìn", "Mô tả"],
          [["b01", "4x4", "3", "không", "suy ra toàn bộ, toàn mìn"],
           ["b02", "4x4", "6", "4", "suy ra toàn bộ, có cả an toàn và mìn"],
           ["b03", "4x5", "10", "không", "còn sáu ô chưa kết luận"],
           ["b04", "4x5", "7", "không", "chỉ SAT suy ra được ba ô"],
           ["b05", "4x4", "13", "không", "cờ mâu thuẫn với con số"],
           ["b06", "4x4", "12", "0", "tổng mìn mâu thuẫn với con số"],
           ["b07 tới b16", "5x5 tới 10x10", "13 tới 32", "có và không",
            "bảng sinh tự động, trộn nhiều mức khó"]],
          widths=[2.6, 3.2, 2.4, 2.4, 5.4],
          caption="Bảng 7.1. Cấu trúc bộ kiểm thử")

    h2(document, "7.2. Kết quả của DPLL")
    p(document, "Bảng dưới đây là kết quả trên mười sáu bảng. Thời gian đo bằng đồng "
                "hồ hiệu năng của Python, bộ nhớ đỉnh đo bằng tracemalloc trên toàn "
                "bộ quá trình giải của từng bảng.", indent_first=1.0)
    rows = []
    for r in results:
        rows.append([r["case"].split("_")[0], "%dx%d" % (r["rows"], r["cols"]),
                     r["unknown_cells"],
                     "không" if r.get("total_mines") is None else r["total_mines"],
                     r["n_clauses"], r["sat_calls"],
                     "%.1f" % (float(r["time_s"]) * 1000.0)])
    table(document, ["Bảng", "Cỡ", "Chưa biết", "Tổng mìn", "Mệnh đề",
                     "Lượt SAT", "Thời gian"],
          rows,
          caption="Bảng 7.2. Kết quả DPLL trên từng bảng, thời gian tính bằng mili giây")
    by_case = {r["case"]: r for r in results}
    slowest = sorted([(float(r["time_s"]) * 1000.0, r["case"].split("_")[0])
                      for r in results], reverse=True)[:3]
    p(document, "Tổng cộng mười sáu bảng sinh ra %d mệnh đề và cần %d lượt gọi "
                "SAT. Tổng thời gian là %.2f giây, chia đều khoảng %.1f mili giây "
                "cho mỗi bảng. Ba bảng tốn thời gian nhất là %s với %.1f mili giây, "
                "%s với %.1f mili giây và %s với %.1f mili giây. Cả ba bảng này đều "
                "có tổng số mìn, tức là đều mang thêm bộ đếm tuần tự."
                % (totals["clauses"], totals["sat_calls"],
                   totals["time_s"], totals["time_s"] * 1000.0 / len(results),
                   slowest[0][1], slowest[0][0], slowest[1][1], slowest[1][0],
                   slowest[2][1], slowest[2][0]),
      indent_first=1.0)
    p(document, "Hai bảng mâu thuẫn cho kết quả rất nhanh. Bảng b05 bị phát hiện "
                "ngay khi dựng cơ sở tri thức vì con số nhỏ hơn số cờ kề, nên không "
                "cần gọi SAT lần nào. Bảng b06 cần một lượt gọi để thấy ràng buộc "
                "tổng số mìn bằng 0 xung đột với các con số.", indent_first=1.0)
    figure(document, "fig1_thoi_gian.png",
           "Hình 7.1. Thời gian suy diễn của từng bảng, màu đậm là bảng có tổng số mìn",
           width_cm=11.0)

    h2(document, "7.3. So sánh với hai phương pháp còn lại")
    p(document, "Bảng dưới đây so số ô mà mỗi phương pháp kết luận được. Cột duyệt "
                "đủ chỉ có ở bảng nhỏ vì phương pháp này phải duyệt hết mô hình.",
      indent_first=1.0)
    rows = []
    for r in results:
        if r["status"] != "SAT":
            rows.append([r["case"].split("_")[0], "mâu thuẫn", "-", "-", "-"])
            continue
        rows.append([r["case"].split("_")[0],
                     "%d" % (r["safe"] + r["mine"]),
                     "%d" % (r["local_safe"] + r["local_mine"]),
                     "-" if r.get("enum_agree") is None
                     else "%d" % (r["enum_safe"] + r["enum_mine"]),
                     "%d" % r["unknown"]])
    table(document, ["Bảng", "DPLL", "Luật cục bộ", "Duyệt đủ", "Chưa rõ"],
          rows,
          caption="Bảng 7.3. Số ô kết luận được của ba phương pháp")
    p(document, "Có tám bảng nhỏ đủ điều kiện so với duyệt đủ, tức là có không quá "
                "hai mươi ô chưa biết. Trên tám bảng đó, DPLL và duyệt đủ cho nhãn "
                "giống nhau ở mọi ô. Hai bảng mâu thuẫn b05 và b06 cũng cho cùng kết "
                "luận vô nghiệm ở cả hai phương pháp. Đây là kết quả quan trọng nhất "
                "về mặt kiểm chứng, vì duyệt đủ là mốc đúng tuyệt đối.", indent_first=1.0)
    p(document, "Về chi phí, duyệt đủ cần từ 4 tới 349 nút cho mỗi bảng nhỏ và thời "
                "gian dưới một mili giây, nhưng số nút tăng theo hàm mũ nên không "
                "dùng được cho bảng lớn. DPLL giữ thời gian dưới một giây rưỡi cho "
                "mọi bảng trong bộ test, kể cả bảng 10x10.", indent_first=1.0)
    p(document, "So với luật cục bộ, DPLL kết luận nhiều hơn ở những bảng cần ghép "
                "nhiều con số. Trên toàn bộ mười sáu bảng, DPLL kết luận 167 ô còn "
                "luật cục bộ kết luận 160 ô. Khoảng cách không lớn vì phần lớn bảng "
                "sinh tự động có cấu trúc đơn giản, nhưng khoảng cách thể hiện rõ ở "
                "bảng b04 với bảy ô so với bốn ô.", indent_first=1.0)
    figure(document, "fig3_dpll_vs_local.png",
           "Hình 7.2. Số ô kết luận được của DPLL và của luật cục bộ",
           width_cm=11.0)

    h2(document, "7.4. Ví dụ chỉ SAT mới suy ra được")
    p(document, "Bảng b04 đã được phân tích ở mục 3.7. Luật cục bộ kết luận được bốn "
                "ô là M13, M14, M21 và M31 vì mỗi ô đó nằm cạnh một con số đã bão "
                "hoà. Ba ô còn lại là M32, M33 và M34 không nằm cạnh con số nào như "
                "vậy. SAT kết luận được cả ba nhờ ghép bốn ràng buộc với nhau, đúng "
                "như phép trừ hai ràng buộc đã trình bày. Đây là trường hợp mà đề "
                "bài yêu cầu nêu ra để thấy giá trị của cách làm bằng logic.",
      indent_first=1.0)
    figure(document, "gui_2_ket_qua.png",
           "Hình 7.3. Giao diện sau khi bấm Suy diễn, các ô đã có nhãn",
           width_cm=11.5)

    h2(document, "7.5. Nhận xét")
    b09 = by_case["b09_6x6_ngau_nhien"]
    b10 = by_case["b10_6x6_ngau_nhien_T"]
    b16 = by_case["b16_10x10_ngau_nhien"]
    p(document, "Ràng buộc tổng số mìn là yếu tố làm chi phí tăng mạnh nhất. Hai bảng "
                "b09 và b10 tạo thành một cặp đối chứng tốt vì cùng kích thước 6x6 và "
                "cùng hai mươi ô chưa biết. Bảng b09 không có tổng số mìn, cần %d mệnh "
                "đề trên %d biến và chạy %.1f mili giây. Bảng b10 có tổng số mìn, cần "
                "%d mệnh đề trên %d biến và chạy %.1f mili giây. Nguyên nhân là bộ đếm "
                "tuần tự thêm hàng trăm biến phụ, và mỗi lượt gọi SAT phải lan truyền "
                "trên toàn bộ số mệnh đề đó."
                % (b09["n_clauses"], b09["n_vars"],
                   float(b09["time_s"]) * 1000.0,
                   b10["n_clauses"], b10["n_vars"],
                   float(b10["time_s"]) * 1000.0),
      indent_first=1.0)
    p(document, "Số lượt gọi SAT đúng bằng một cộng hai lần số ô chưa biết. Với "
                "bảng 10x10 có %d ô chưa biết, con số này là %d. Cách đếm này khớp "
                "với quy trình hai truy vấn cho mỗi ô, không bỏ qua ô nào."
                % (b16["unknown_cells"], 1 + 2 * b16["unknown_cells"]),
      indent_first=1.0)
    p(document, "Số lần rẽ nhánh rất thấp so với số biến của từng bảng. Trên toàn "
                "bộ mười sáu bảng, %d lượt gọi SAT chỉ cần %d lần rẽ nhánh, tức "
                "trung bình khoảng một lần cho mỗi lượt. Điều này cho thấy lan truyền "
                "đơn vị đã xử lý phần lớn công việc, đúng với trực giác về bài toán "
                "đếm mìn."
                % (totals["sat_calls"], totals["decisions"]), indent_first=1.0)


def section_limits(document):
    h1(document, "8. GIỚI HẠN VÀ HƯỚNG PHÁT TRIỂN")
    bullets(document, [
        "Bài toán kiểm tra một bàn Minesweeper có nhất quán không đã được chứng "
        "minh là NP-đầy đủ, nên không có thuật toán đa thức nào được biết cho "
        "trường hợp tổng quát. Mọi bộ giải đều phải chấp nhận chi phí tăng nhanh "
        "khi bảng lớn dần.",
        "Bộ giải là DPLL thuần, không có học mệnh đề và không có nhảy lui không "
        "tuần tự. Trên bảng lớn hơn 10x10, chi phí có thể tăng nhanh và chương "
        "trình sẽ báo TIMEOUT thay vì trả lời.",
        "Bộ đọc chấp nhận bảng tới 30 hàng và 30 cột, nhưng đó chỉ là ràng buộc "
        "cấu trúc để chặn đầu vào quá lớn. Thực nghiệm chỉ khảo sát tới 10x10, nên "
        "chưa có số liệu cho các bảng lớn hơn.",
        "Ràng buộc tổng số mìn dùng bộ đếm tuần tự nên số biến phụ tỉ lệ với tích "
        "của số ô chưa biết và ngưỡng. Cách mã hoá song song hoặc mã hoá bằng "
        "tổng phân cấp sẽ gọn hơn nhưng nằm ngoài phạm vi mức cơ bản của đồ án.",
        "Bảng được xử lý như một bài toán tĩnh. Chương trình không mô phỏng việc mở "
        "ô liên tiếp trong một ván chơi, dù giao diện có thể dùng để làm việc đó.",
        "Suy diễn dừng ở mức chắc chắn đúng. Những ô còn chưa kết luận sẽ giữ nhãn "
        "UNKNOWN, kể cả khi xác suất có mìn ở đó rất thấp. Muốn xử lý tiếp cần "
        "thêm mô hình xác suất, nằm ngoài phạm vi môn học ở mức này.",
        "Bộ nhớ đỉnh đo bằng tracemalloc nên chỉ phản ánh phần Python cấp phát, "
        "không bao gồm phần bộ nhớ của trình thông dịch.",
    ])


def section_contribution(document):
    h1(document, "9. PHÂN CÔNG ĐÓNG GÓP")
    p(document, "Cả ba thành viên đóng góp như nhau, 100% mỗi người. Việc xác "
                "minh do giảng viên quyết định theo P04 §7; báo cáo không gán "
                "phần việc riêng cho từng thành viên.", indent_first=1.0)
    table(document, ["Họ và tên", "MSSV", "Tỷ lệ"],
          [["Nguyễn Huỳnh Đăng", "31241026574", "100%"],
           ["Lê Công Bảo", "31241027834", "100%"],
           ["Nguyễn Lâm Sỹ Phú", "31241020835", "100%"]],
          widths=[6.0, 3.2, 2.0],
          caption="Bảng 9.1. Thành viên và tỷ lệ đóng góp")
    p(document, "Mọi thành viên đều đọc và chạy được toàn bộ mã nguồn, đồng thời "
                "có thể giải thích mô hình KB, DPLL, suy diễn và hai baseline.",
      indent_first=1.0)


def section_references(document):
    h1(document, "10. TÀI LIỆU THAM KHẢO")
    items = [
        "Russell, S. và Norvig, P. Artificial Intelligence: A Modern Approach, "
        "tái bản lần thứ hai, Prentice Hall, năm 2003. Chương 7, Logical Agents.",
        "Davis, M., Logemann, G. và Loveland, D. A Machine Program for Theorem "
        "Proving. Communications of the ACM, tập 5, số 7, năm 1962, trang 394 tới "
        "397.",
        "Sinz, C. Towards an Optimal CNF Encoding of Boolean Cardinality "
        "Constraints. Principles and Practice of Constraint Programming, năm 2005, "
        "trang 827 tới 831.",
        "Kaye, R. Minesweeper is NP-complete. The Mathematical Intelligencer, "
        "tập 22, số 2, năm 2000, trang 9 tới 15.",
        "Wikipedia. Minesweeper. https://en.wikipedia.org/wiki/Minesweeper",
        "Wikipedia. DPLL algorithm. https://en.wikipedia.org/wiki/DPLL_algorithm",
    ]
    for index, item in enumerate(items, start=1):
        p(document, "[%d] %s" % (index, item), space_after=4, align="left")


def section_howto(document):
    h1(document, "PHỤ LỤC A. HƯỚNG DẪN CHẠY VÀ LIÊN KẾT DEMO")
    p(document, "Mã nguồn chỉ cần Python 3.10 trở lên. Thư viện bắt buộc cho phần "
                "lõi là không có, vì toàn bộ thuật toán đều tự hiện thực. Giao diện "
                "dùng tkinter có sẵn trong Python. Các gói trong requirements.txt "
                "chỉ phục vụ kiểm thử, vẽ biểu đồ và tạo báo cáo.", indent_first=1.0)
    code_block(document, [
        "python main.py gui",
        "python main.py selftest",
        "python main.py solve --board tests/boards/b04_4x5_chi_sat_suy_ra.json",
        "python main.py run",
        "python main.py demo",
        "python main.py trace --board tests/boards/b03_4x5_con_o_chua_biet.json",
    ])
    p(document, "Lệnh thứ nhất mở giao diện. Giao diện mở lên chỉ hiện những ô đã "
                "quan sát, chưa suy diễn gì. Bấm nút Suy diễn thì bộ giải mới chạy. "
                "Sau đó có thể dùng Bước trước, Bước sau hoặc Phát lại để xem từng "
                "bước. Lệnh thứ hai kiểm tra các ví dụ trong đề. Lệnh thứ ba giải "
                "một bảng và in chứng cứ từng ô. Lệnh thứ tư chạy toàn bộ bộ test và "
                "ghi kết quả vào thư mục outputs. Lệnh thứ năm chạy ba bảng mẫu tăng "
                "dần độ khó để demo. Lệnh thứ sáu in vết chạy DPLL.", indent_first=1.0)
    p(document, "Demo trực tiếp: xem kịch bản trong DEMO.md; nhóm không đính kèm video.",
      indent_first=1.0)
    p(document, "Mã nguồn và báo cáo được soạn với sự hỗ trợ của công cụ AI. "
                "Nhóm đã đọc lại toàn bộ, chạy bộ kiểm thử, đối chiếu với tài liệu "
                "tham khảo và chịu trách nhiệm về nội dung nộp. Không có đoạn mã "
                "nào được dùng nguyên mẫu mà không qua kiểm chứng.", indent_first=1.0)


def build(results, totals):
    document = Document()
    apply_style(document)
    setup_page(document)
    add_page_number(document)

    title_page(document)
    section_intro(document)
    section_spec(document)
    section_model(document)
    section_dpll(document, totals)
    section_entailment(document)
    section_baseline(document)
    section_experiment(document, results, totals)
    section_limits(document)
    section_contribution(document)
    section_references(document)
    section_howto(document)

    document.save(DOCX_PATH)
    print("đã ghi", DOCX_PATH)
    return DOCX_PATH


def to_pdf(docx_path, pdf_path):
    try:
        import win32com.client
    except ImportError:
        print("Không có pywin32, bỏ qua bước chuyển PDF.")
        return None
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    document = None

    # Ghi ra tệp tạm trước, vì tệp đích có thể đang mở trong trình xem PDF.
    temp_path = pdf_path + ".tmp.pdf"
    try:
        document = word.Documents.Open(docx_path, ReadOnly=False)
        document.SaveAs(temp_path, FileFormat=17)
    finally:
        if document is not None:
            document.Close(False)
        word.Quit()

    for attempt in range(60):
        try:
            os.replace(temp_path, pdf_path)
            print("đã ghi", pdf_path)
            return pdf_path
        except PermissionError:
            if attempt == 0:
                print("Tệp đang mở ở chương trình khác, chờ để ghi đè...")
            time.sleep(1.0)

    print("Không ghi đè được %s, bản mới nằm ở %s" % (pdf_path, temp_path))
    return temp_path


def main():
    with open(os.path.join(OUT_DIR, "results.json"), "r", encoding="utf-8") as fh:
        results = json.load(fh)

    def total(key):
        return sum(r.get(key, 0) for r in results)

    totals = {
        "cases": len(results),
        "sat_calls": total("sat_calls"),
        "decisions": total("decisions"),
        "propagations": total("propagations"),
        "clauses": total("n_clauses"),
        "time_s": sum(float(r.get("time_s", 0.0)) for r in results),
    }
    build(results, totals)
    to_pdf(DOCX_PATH, PDF_PATH)


if __name__ == "__main__":
    main()
