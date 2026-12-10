---
source: 08_Jeroslow_Wang_SAT
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 08_Jeroslow_Wang_SAT

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **21** |
| Ký tự trích xuất | **44.442** |
| Trang không có lớp văn bản | không có |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **14** (gồm `_inventory.md` + `references.md`) |
| Topic | **6** |
| Skill | **3** |
| Link tương đối / hỏng | 165 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
- 1/1 tệp nguồn `xong`; mọi trang có marker `## [trang N]` trong `raw/`.
- Mọi trang không có lớp văn bản đều được ghi rõ, **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ** token đặc trưng, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **99,7% (292/293)** |
| Token viết hoa (tên riêng/thuật ngữ) | **69,8% (125/179)** |

### Vòng 3 — Quét loại dễ sót
Bảng · công thức · định lý/bổ đề · mã giả/code · footnote · caption hình · metadata xuất bản · tài liệu tham khảo.

### Vòng 4 — Nhất quán KB ↔ Skill
- Mọi skill trỏ link `../../knowledge_base/...` **có thật**.
- `_skill_coverage.md` phủ mọi mục của nguồn.
- Không `TODO`; front-matter 3 trường ở mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` / phụ lục, chạy lại vòng 2 → số phủ **tăng**; không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- Thêm `references.md`: trích nguyên văn trang 20–21
- Đã **kiểm chứng lại số học** các tỉ lệ trong bài (khớp đến 0,01) và công thức đệ quy số node

## 4. Phần KHÔNG xử lý được (báo cáo trung thực)

- "fathomed" **không được định nghĩa** (tr.175–176, 181)
- **Không có định nghĩa hình thức SAT** (tr.167)
- Không có phân tích chi phí bước chọn biến; không nói có tính lại điểm hay không
- **Bảng 3** hàng 1 và 7 mất số letter; **Bảng 5** hai block cuối mất nhãn size; **Bảng 8** header bị đảo
- Tên **"Jeroslow–Wang heuristic"** **không có trong bài**; khái niệm weight ghi công cho [1] (unpublished) — tên gọi phổ biến là do hậu thế

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 99,7% (292/293) | ✔ |
| Token tên phủ 69,8% (125/179) | ✔ (phần thiếu: từ nối, rác OCR, tên trong references) |
| Bảng/công thức/định lý | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Đây là **bài gốc** của heuristic Jeroslow–Wang, nhưng tên gọi đó không xuất hiện trong văn bản — ghi nhận trung thực.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn các điểm `[KHÔNG RÕ]` liệt kê ở §4 và trong `_analysis_notes.md`.
