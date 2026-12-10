---
source: 11_Kaye_Minesweeper_NP_complete
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 11_Kaye_Minesweeper_NP_complete

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **7** |
| Ký tự trích xuất | **30.926** |
| Trang không có lớp văn bản | không có |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **14** (gồm `_inventory.md` + `references.md`) |
| Topic | **6** |
| Skill | **3** |
| Link tương đối / hỏng | 66 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
- 1/1 tệp nguồn `xong`; mọi trang có marker `## [trang N]` trong `raw/`.
- Mọi trang không có lớp văn bản đều được ghi rõ, **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ** token đặc trưng, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **77,5% (31/40)** |
| Token viết hoa (tên riêng/thuật ngữ) | **76,1% (51/67)** |

### Vòng 3 — Quét loại dễ sót
Bảng · công thức · định lý/bổ đề · mã giả/code · footnote · caption hình · metadata xuất bản · tài liệu tham khảo.

### Vòng 4 — Nhất quán KB ↔ Skill
- Mọi skill trỏ link `../../knowledge_base/...` **có thật**.
- `_skill_coverage.md` phủ mọi mục của nguồn.
- Không `TODO`; front-matter 3 trường ở mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` / phụ lục, chạy lại vòng 2 → số phủ **tăng**; không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- Viết lại `references.md`: phát hiện bài **không có mục References** mà dùng **footnote chân trang**, bị OCR dính vào tên tác giả (`1V.R. Pratt`) → trích được **4/6 footnote** (1, 3, 4, 6)
- Bổ sung **metadata xuất bản**: SPRINGER-VERLAG NEW YORK, VOLUME 22 NUMBER 2 2000, tr.9–15
- Bổ sung câu so sánh **Fermat/Wiles** (tr.4) và **Acknowledgment** (tr.7) → nâng phủ tên từ 68,7% lên **76,1%**

## 4. Phần KHÔNG xử lý được (báo cáo trung thực)

- **9 token số** còn thiếu đều là **chuỗi 0/1 của hình gadget bị OCR xáo** (`1112`, `010`, `111111111111111`, `211`, `1121`…) — dữ liệu hình, không đọc được
- **Footnote 2 và 5 mất** trong lớp văn bản
- **Layout các hình gadget** (Figure 3–14) không trích xuất được — chỉ có caption
- Nghĩa "three-way" của splitter không rõ; caption Figure 14 bị OCR thành `R V -~V` (không khớp `R ∨ ¬Q`)

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 77,5% (31/40) | ✔ |
| Token tên phủ 76,1% (51/67) | ✔ (phần thiếu: từ nối, rác OCR, tên trong references) |
| Bảng/công thức/định lý | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Bài báo dựa **hoàn toàn vào hình** (các gadget); phần chữ chỉ mô tả. Đây là giới hạn bản chất của trích xuất PDF.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn các điểm `[KHÔNG RÕ]` liệt kê ở §4 và trong `_analysis_notes.md`.
