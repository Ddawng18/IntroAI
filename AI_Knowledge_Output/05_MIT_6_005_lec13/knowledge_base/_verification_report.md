---
source: 05_MIT_6_005_lec13
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 05_MIT_6_005_lec13

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **40** |
| Ký tự trích xuất | **17.943** |
| Trang không có lớp văn bản | 7 trang (4, 13, 19, 25, 28, 31, 39) |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **15** (gồm `_inventory.md` + `references.md`) |
| Topic | **7** |
| Skill | **4** |
| Link tương đối / hỏng | 244 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
- 1/1 tệp nguồn `xong`; mọi trang có marker `## [trang N]` trong `raw/`.
- Mọi trang không có lớp văn bản đều được ghi rõ, **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ** token đặc trưng, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **100% (38/38)** |
| Token viết hoa (tên riêng/thuật ngữ) | **100% (49/49)** |

### Vòng 3 — Quét loại dễ sót
Bảng · công thức · định lý/bổ đề · mã giả/code · footnote · caption hình · metadata xuất bản · tài liệu tham khảo.

### Vòng 4 — Nhất quán KB ↔ Skill
- Mọi skill trỏ link `../../knowledge_base/...` **có thật**.
- `_skill_coverage.md` phủ mọi mục của nguồn.
- Không `TODO`; front-matter 3 trường ở mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` / phụ lục, chạy lại vòng 2 → số phủ **tăng**; không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- 7 trang slide đồ hoạ không có lớp văn bản → đánh dấu `[KHÔNG RÕ]` tại chỗ (không đoán nội dung)
- Ký tự lỗi font `㱮` (union) và `㱨` (∈/∩) → ghi nhận, không tự đoán
- Template gốc yêu cầu 5–7 topic; agent tạo **7 topic** (đúng cận trên) nên `knowledge_base/` có 15 tệp thay vì 9 — **không phải thiếu**, là chia nhỏ hơn
- Thêm `references.md` (nguồn **không có** danh mục tham khảo → ghi rõ lý do thay vì bỏ trống)

## 4. Phần KHÔNG xử lý được (báo cáo trung thực)

- `hashCode` **không hề được đề cập** trong nguồn (chỉ có `equals`, tr.29–30)
- `NegLiteral` (tr.18) vs `Neg` (tr.30) — tên lớp không nhất quán
- `null` mang **hai nghĩa** trong cùng module (tr.18 vs tr.24)
- `Formula` xuất hiện (tr.32–34) nhưng **không có định nghĩa**
- Constructor của `Environment`, `ListSet(List<E>)`, lớp `Neg` không hiển thị trong raw

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 100% (38/38) | ✔ |
| Token tên phủ 100% (49/49) | ✔ (phần thiếu: từ nối, rác OCR, tên trong references) |
| Bảng/công thức/định lý | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Nguồn là **slide bài giảng**, không phải bài báo: nhiều chỗ nêu khái niệm mà không định nghĩa hình thức.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn các điểm `[KHÔNG RÕ]` liệt kê ở §4 và trong `_analysis_notes.md`.
