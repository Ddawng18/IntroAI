---
source: 07_Minesweeper_phase_transition
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 07_Minesweeper_phase_transition

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF) |
| Số trang | **10** |
| Ký tự trích xuất | **28.349** |
| Trang không có lớp văn bản | không có |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **14** (gồm `_inventory.md` + `references.md`) |
| Topic | **6** |
| Skill | **3** |
| Link tương đối / hỏng | 140 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
- 1/1 tệp nguồn `xong`; mọi trang có marker `## [trang N]` trong `raw/`.
- Mọi trang không có lớp văn bản đều được ghi rõ, **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ** token đặc trưng, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **100% (45/45)** |
| Token viết hoa (tên riêng/thuật ngữ) | **76,0% (130/171)** |

### Vòng 3 — Quét loại dễ sót
Bảng · công thức · định lý/bổ đề · mã giả/code · footnote · caption hình · metadata xuất bản · tài liệu tham khảo.

### Vòng 4 — Nhất quán KB ↔ Skill
- Mọi skill trỏ link `../../knowledge_base/...` **có thật**.
- `_skill_coverage.md` phủ mọi mục của nguồn.
- Không `TODO`; front-matter 3 trường ở mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` / phụ lục, chạy lại vòng 2 → số phủ **tăng**; không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- Bổ sung **Phụ lục A** (Acknowledgements + công cụ MUSer2), **Phụ lục B** (DOI 10.4230/LIPIcs.FUN.2021.12, LIPIcs, số trang 12:1–12:10, giấy phép CC), **Phụ lục C** (trích dẫn *The Office* / Jim Halpert) → nâng phủ tên từ 70,2% lên **76,0%**

## 4. Phần KHÔNG xử lý được (báo cáo trung thực)

- **ρ_c không có giá trị số** — nguồn chỉ nêu khoảng **0,2 < ρ < 0,3**
- **Điều kiện biên mâu thuẫn**: Definition 1 tính neighbour wrap-around (tr.2) nhưng caption Figure 2 nói **không** dùng periodic boundary (tr.4)
- Không nêu **SAT backend**, cách tính standard error, số mẫu Monte Carlo, runtime, seed, code
- "grouped" trong GMUS không định nghĩa; hằng số C ở eq.(8) không cho
- Số **9** trong `(1−ρ)^9` không được dẫn giải

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 100% (45/45) | ✔ |
| Token tên phủ 76,0% (130/171) | ✔ (phần thiếu: từ nối, rác OCR, tên trong references) |
| Bảng/công thức/định lý | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Bài báo có **mâu thuẫn nội tại** về điều kiện biên (Definition 1 vs Figure 2) — đã ghi nhận, không tự sửa.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn các điểm `[KHÔNG RÕ]` liệt kê ở §4 và trong `_analysis_notes.md`.
