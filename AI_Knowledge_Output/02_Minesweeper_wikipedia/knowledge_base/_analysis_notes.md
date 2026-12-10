---
source: Minesweeper (video game) - Wikipedia.html (nguồn 02)
topics: [analysis, phân tích, mâu thuẫn, trùng lặp, điểm mờ, năng lực]
last_processed: 2026-12-09
---

# Analysis Notes — Minesweeper (video game)

## 1. Chủ đề & cấu trúc tri thức

Bài viết có cấu trúc **6 mục** rõ ràng, mỗi mục gần như độc lập về chủ đề:

| Mục | Chủ đề | Loại tri thức |
|---|---|---|
| Lead | định nghĩa thể loại, mục tiêu, tranh chấp nguồn gốc | định nghĩa + lịch sử |
| Gameplay | luật, trạng thái ô, chording, minecount | quy tắc (executable) |
| Objective and strategy | điều kiện thắng, độ khó, chiến thuật suy luận | quy trình |
| History | tranh chấp nguồn gốc, Microsoft, tranh cãi bom mìn, Unix | dữ kiện lịch sử |
| Variants | 13 biến thể | phân loại |
| Competitive play | kỹ thuật, giải đấu, kỷ lục | dữ kiện + kỹ thuật |
| Computational complexity | NP-đầy đủ, co-NP, chuyển pha, Turing-complete | lý thuyết |

**Thực thể chính:** Minesweeper (trò chơi), Microsoft Minesweeper, Mined-Out, các biến thể, Kaye (tác giả chứng minh độ phức tạp), các kỷ lục gia.

**Phụ thuộc:** "Computational complexity" giải thích **vì sao** "Objective and strategy" không thể luôn giải được bằng suy luận (ngưỡng 25%). "Competitive play" phụ thuộc "Gameplay" (chording) và bị ảnh hưởng bởi "Computational complexity" (yếu tố may mắn).

## 2. Quy trình / quy tắc được nêu

| Loại | Nội dung | Topic |
|---|---|---|
| Quy tắc (luật) | 3 trạng thái ô; số trên ô = số mìn 8 ô lân cận; ô "0" mở lan | 01 |
| Quy tắc (thao tác) | chuột trái mở, chuột phải cắm cờ, hai nút cùng lúc chord | 01 |
| Quy tắc (điều kiện thắng) | mở hết ô không mìn, không mở phải mìn | 01 |
| Công thức | minecount = tổng mìn − số ô cắm cờ | 01 |
| Quy trình (chiến thuật) | suy ra ô an toàn từ ô đã mở, lặp tới khi xong | 01 |
| Quy trình (kỹ thuật nhanh) | "1.5 click" — 4 bước | 04 |
| Ngoại lệ | first-click safety chỉ ở "some variants" | 01 |
| Ngoại lệ | chording chỉ ở "some versions" | 01 |
| Cảnh báo | minecount có thể âm | 01 |
| Ngưỡng lý thuyết | > 25% ô là mìn → phải đoán | 05 |

## 3. Mâu thuẫn phát hiện trong nguồn

### M1. Niên đại Microsoft Minesweeper vs Windows 3.11

| Vị trí | Nội dung |
|---|---|
| History (raw dòng 42) | "The Microsoft version made its **first appearance in 1990**, in **Windows Entertainment Pack**, which was given as part of **Windows 3.11**." |

**Vấn đề:** Windows 3.11 phát hành **1993**, không thể "given as part of" một gói năm 1990.

**Xử lý:** KB ghi nguyên văn cả hai con số và đánh dấu mâu thuẫn; **không sửa** thành một niên đại duy nhất. Người dùng cần đối chiếu nguồn [6] (Eurogamer) nếu cần chính xác.

### M2. Tên tác giả chứng minh NP-đầy đủ: "Sadie Kaye" vs "Richard Kaye"

| Vị trí | Nội dung |
|---|---|
| Computational complexity (raw dòng 74) | "In 2000, **Sadie Kaye** published a proof that *Minesweeper* is NP-complete" |
| References [20] (raw dòng 107) | "**Kaye, Richard** (March 2000). 'Minesweeper is NP-complete!'" |
| References [23] (raw dòng 110) | "**Kaye, Richard** (31 May 2007). 'Infinite versions of minesweeper are Turing complete'" |

**Đánh giá:** gần như chắc chắn là **lỗi đánh máy của nguồn** ("Sadie" vs "Richard"), vì cả hai tài liệu tham khảo đều ghi Richard Kaye.

**Xử lý:** KB ghi **cả hai**; `glossary.md` liệt kê cả hai dòng với ghi chú. Không tự "sửa" nguồn.

### M3. Ai phát minh Minesweeper

Ba phát biểu xung đột (TechRadar: Microsoft 1990; Eurogamer: Mined-Out 1983; Johnson: vay mượn nhưng không phải Mined-Out). Nguồn **không kết luận**.

**Xử lý:** trình bày cả ba như **tranh chấp chưa giải quyết**.

### M4. Nguồn gốc kỷ lục: Guinness (2015) vs "official rankings" (2026)

Hai hệ thống ghi nhận khác nhau, hai con số khác nhau (38,65 s vs 32,88 s). Nguồn không nói quan hệ giữa hai hệ thống.

**Xử lý:** trình bày song song, **không** tuyên bố cái nào "chính thức hơn".

## 4. Thông tin trùng lặp (đã condense)

| Nội dung lặp | Vị trí | Xử lý |
|---|---|---|
| Danh sách biến thể | lead (dòng 12) và mục Variants (dòng 51) | lead chỉ nêu 4 tên + 2 minigame; mục Variants mô tả đầy đủ → **giữ mục Variants**, lead ghi nhận là "nhắc trước" |
| "Minesweeper is a puzzle video game" | lead (dòng 8) và Gameplay (dòng 17) | giữ cả hai (một là định nghĩa thể loại, một là phân loại trong ngữ cảnh luật chơi) |
| Tranh chấp nguồn gốc | lead (dòng 10) và History (dòng 42) | **lead tóm tắt, History chi tiết**; KB giữ bản chi tiết ở topic 02 và ghi rõ lead chỉ nhắc |
| Beginner/Intermediate/Expert | chỉ ở Objective and strategy (dòng 26) | không lặp |
| "3 độ khó" trong mục Competitive play | dòng 69 | tham chiếu, không lặp định nghĩa |

## 5. Điểm `[KHÔNG RÕ]` (cần người dùng xử lý thủ công)

| # | Điểm mờ | Lý do |
|---|---|---|
| 1 | Chiều của "30×16" (cột × hàng hay hàng × cột) | Nguồn không nói |
| 2 | Định nghĩa hình thức "consistent board" | Nguồn dùng mà không định nghĩa |
| 3 | Ai vô địch giải 2025 | Nguồn chỉ nêu sự kiện |
| 4 | Tổ chức vận hành "official rankings" | Nguồn không nêu |
| 5 | Luật chi tiết Crossmines ("linked mines", "irregular blocks") | Nguồn chỉ nêu tên |
| 6 | Luật của Vinesweeper / biến thể Pokémon / Minescreeper | Nguồn chỉ nêu tên |
| 7 | Ngày lưu trang HTML | Tệp không chứa dấu thời gian |
| 8 | Quy chuẩn thiết bị/phiên bản khi xác lập kỷ lục | Nguồn không mô tả |
| 9 | Người chơi "không cắm cờ" có dùng chording không | Nguồn không nói |
| 10 | Trạng thái hiện tại của Google Minesweeper | Nguồn không nêu |
| 11 | Năm chính xác của tileset hoa trong Windows Vista | Nguồn chỉ nói "a later version" |
| 12 | Chi tiết kỹ thuật của các biến thể trong 7 ảnh gallery (tên sản phẩm, nhà phát triển) | Nguồn chỉ có nhãn ngắn |

## 6. Năng lực mà AI agent có thể rút ra

| # | Năng lực | Căn cứ | Skill |
|---|---|---|---|
| 1 | Cài đặt một game Minesweeper đúng luật | Gameplay + Objective and strategy | `implement-minesweeper-game` |
| 2 | Suy luận để tìm ô an toàn trên bàn đang chơi | "uses information given from the opened cells to deduce further cells that are safe" | `deduce-safe-cells-in-minesweeper` |
| 3 | Chọn biến thể/phiên bản phù hợp mục đích (chơi nhanh vs mobile vs puzzle giấy) | mục Variants + Competitive play | `select-minesweeper-variant` |
| 4 | Đánh giá độ khó tính toán của một bàn / giải thích vì sao phải đoán | mục Computational complexity | `assess-minesweeper-complexity` |

## 7. Quan sát về chất lượng nguồn

| Tiêu chí | Đánh giá |
|---|---|
| Tính đầy đủ về luật | **Cao** — đủ để cài đặt game (trừ chi tiết hiển thị) |
| Tính chính xác lịch sử | **Trung bình** — có mâu thuẫn M1, M2, M3 |
| Trích dẫn | Tốt: 23 chú thích + 3 tham khảo chung; nhiều báo/website, ít tài liệu hàn lâm (chỉ 4) |
| Tính cập nhật | Tới **2026** (bảng xếp hạng) |
| Định dạng | HTML không có công thức toán; không mất dữ liệu khi chuyển đổi |

## 8. Ghi chú kỹ thuật trích xuất

| Vấn đề | Cách xử lý |
|---|---|
| HTML 386 KB nhưng nội dung bài chỉ 15 KB → phần lớn là CSS/JS inline | Loại bỏ `style`, `script` trước khi duyệt; kết quả 15.234 ký tự |
| Bài trích dẫn chân trang dạng `[^:1-6]`, `[^kaye00-20]` (id không phải số) | Giữ nguyên nhãn gốc trong markdown, không đổi thành số |
| Danh sách hình không có `<figure>`/`<figcaption>` mà là `<ul><li>` chứa `img` + text | Giữ dạng danh sách, ảnh + nhãn trên cùng dòng |
| Mục "References" có hai tiểu mục (Inline citations, General references) + "External links" | Giữ nguyên cấu trúc phân cấp |
| Không có MathML/công thức | Không gặp vấn đề trùng công thức như nguồn 01 |
