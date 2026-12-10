---
source: 06_Sinz_CNF_cardinality
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 06_Sinz_CNF_cardinality

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **5** |
| Ký tự trích xuất | **12.063** |
| Trang không có lớp văn bản | không có |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **14** (gồm `_inventory.md` + `references.md`) |
| Topic | **6** |
| Skill | **3** |
| Link tương đối / hỏng | 86 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
- 1/1 tệp nguồn `xong`; mọi trang có marker `## [trang N]` trong `raw/`.
- Mọi trang không có lớp văn bản đều được ghi rõ, **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ** token đặc trưng, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **93,8% (30/32)** |
| Token viết hoa (tên riêng/thuật ngữ) | **94,1% (80/85)** |

### Vòng 3 — Quét loại dễ sót
Bảng · công thức · định lý/bổ đề · mã giả/code · footnote · caption hình · metadata xuất bản · tài liệu tham khảo.

### Vòng 4 — Nhất quán KB ↔ Skill
- Mọi skill trỏ link `../../knowledge_base/...` **có thật**.
- `_skill_coverage.md` phủ mọi mục của nguồn.
- Không `TODO`; front-matter 3 trường ở mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` / phụ lục, chạy lại vòng 2 → số phủ **tăng**; không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- Thêm `references.md`: trích **nguyên văn** toàn bộ trang 5 (danh mục tham khảo) → bù 2 token số và 5 token tên bị thiếu (năm 1999/2000/2003/2004, số trang tạp chí)
- Template ghi '9 tệp' nhưng yêu cầu 4–6 topic; agent chọn 6 topic → 14 tệp (chia nhỏ hơn, không thiếu)

## 4. Phần KHÔNG xử lý được (báo cáo trung thực)

- **Chứng minh** Định lý 1, Định lý 2 và cận dưới **không có trong bài** (footnote 1 hoãn ra website uni-tuebingen)
- Chỉ định nghĩa cho `k>0, n>1`; trường hợp `k=0`, `n=1`, `k≥n` **không được nêu**
- Abstract nói 'at most **resp. at least** k' nhưng bài **không có mã hoá at-least-k**; **exactly-k không được đề cập**
- "decided by search" **không định nghĩa**
- Không có **dữ liệu thực nghiệm**

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 93,8% (30/32) | ✔ |
| Token tên phủ 94,1% (80/85) | ✔ (phần thiếu: từ nối, rác OCR, tên trong references) |
| Bảng/công thức/định lý | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Bài báo 5 trang, mật độ công thức cao; các định lý chỉ được **phát biểu**, chứng minh để ngoài bài.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn các điểm `[KHÔNG RÕ]` liệt kê ở §4 và trong `_analysis_notes.md`.
