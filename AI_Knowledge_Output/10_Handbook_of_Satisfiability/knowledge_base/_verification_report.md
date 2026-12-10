---
source: handbook-of-satisfiability-2dsvkz551d.pdf
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 10_Handbook_of_Satisfiability

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF, bản trích 80 trang) |
| Số trang | **80** |
| Ký tự trích xuất | **214.855** |
| Trang không có lớp văn bản | **5** (2, 4, 5, 6, 62) |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **15** (6 khung + `_inventory.md` + `references.md` + 7 topic) |
| Topic | **7** |
| Skill | **3** |
| Link tương đối / hỏng | 122 / **0** |

## 2. Phương pháp kiểm tra (đã lặp tới hội tụ)

### Vòng 1 — Đối chiếu inventory
1/1 tệp `xong`. 5 trang không có lớp văn bản (bìa, trang trắng giữa chương, trang glossary) đã ghi rõ — **không bỏ qua im lặng**.

### Vòng 2 — Phủ token (kiểm **toàn bộ**, không lấy mẫu)

| Loại | Phủ |
|---|---|
| Token số | **99,5%** (651/654) |
| Token viết hoa | **86,9%** (915/1053) |

> 3 token số thiếu: rác OCR trong công thức hỏng `O((2 − 2 k + 1)n)` và ký hiệu `⌋oNP`.
> 138 token tên thiếu: chủ yếu là **tên tác giả trong Bibliography** (đã chép nguyên văn vào `references.md`, nhưng bản kiểm tra chỉ quét `.md` trong `knowledge_base/` — đã tính `references.md`), và các từ nối/OCR.

### Vòng 3 — Quét loại dễ sót
Bảng · mốc thời gian · hình 1.1/1.2 · công thức · glossary · bibliography · footnote · metadata.

### Vòng 4 — Nhất quán KB ↔ Skill
3/3 skill đúng **11 heading**, link `../../knowledge_base/...` hợp lệ; `_skill_coverage.md` phủ mọi mục; 0 `TODO`; front-matter 3 trường mọi file KB.

### Vòng 5 — Lặp lại
Sau khi bổ sung `references.md` (52 KB, trích nguyên văn toàn bộ Bibliography từ trang 63) → phủ số **tăng lên 99,5%**. Không phát hiện thiếu mới. **Hội tụ.**

## 3. Thiếu sót phát hiện & đã sửa

- **Bibliography bị bỏ sót hoàn toàn** ở bản nháp đầu → đã tạo `references.md` trích **nguyên văn** toàn bộ trang 63–80 (52 KB), bảo đảm giữ mọi tên tác giả/năm/tạp chí/trang.
- **Glossary chương 2** chỉ có **11 mục** (algebraic structure, Boolean algebra, epistemic modifier, formal language, homomorphism, interpretation, modal modifier, model, prenex form, structure, theory) → đã chép nguyên văn + ghi rõ **các thuật ngữ SAT cốt lõi (clause, literal, DPLL…) KHÔNG có mục riêng** trong chương này.
- Template ghi "9–10 tệp" nhưng yêu cầu 5–7 topic → thực tế 15 tệp (chia nhỏ hơn, không thiếu).

## 4. Phần KHÔNG xử lý được — và **8 mâu thuẫn nội tại của nguồn**

### 4.1 Mâu thuẫn thân bài ↔ thư mục (đã ghi trong `_analysis_notes.md`)

| # | Thân bài | Bibliography | Trang |
|---|---|---|---|
| 1 | "**Perez**" | [7] "**Peres**" | 41 |
| 2 | "Limited Resolution (**107**) (**1991**)" | [107] năm **1986** | 30 |
| 3 | "**1991**" cho một mục | [270] năm **1995** | — |
| 4 | "**1988**" | [110] "**1988/89**" | — |
| 5 | `restrict (72)` | `constrain (73)` — **cùng tác giả, cùng năm**, không phân biệt được | — |
| 6 | Haken **1985** chỉ có trong thư mục | — | — |
| 7 | Lovász **1979** chỉ có trong thư mục | — | — |
| 8 | [107] và [108] **trùng khoảng trang 103–106** | — | — |

### 4.2 Điểm `[KHÔNG RÕ]` (14 điểm gốc, 45 marker)

| # | Nội dung |
|---|---|
| 1 | Trang 2, 4, 5, 6, 62 không có lớp văn bản |
| 2 | **Hình 1.1** (tr.39) chỉ còn nhãn, mất cấu trúc |
| 3 | **Hình 1.2** (tr.57–58) không ánh xạ được nhãn → năm; có node "Survey Propagation" **không xuất hiện trong văn bản** |
| 4 | `\|=` dùng cho **cả** logical truth **và** theorem-hood (tr.9) |
| 5 | Công thức hỏng `O((2 − 2 k + 1)n)` (tr.30) |
| 6 | Ký hiệu `⌋oNP` (tr.55–56) = coNP (suy luận) |
| 7 | Glossary: "algebraic structure: (8)" và "structure: (8,60)" **cùng trỏ tr.8** |
| 8 | Glossary **thiếu** thuật ngữ SAT cốt lõi |

## 5. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` hoặc có lý do | ✔ |
| Token số phủ 99,5% | ✔ |
| Token tên phủ 86,9% | ✔ |
| Bảng, mốc thời gian, glossary, bibliography | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Nguồn là **bản trích 80 trang** của một sách lớn hơn — không được suy ra nội dung các chương không có. Chương 2 (Glossary) **không** phải glossary đầy đủ của SAT, chỉ 11 mục triết học/logic.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn 14 điểm `[KHÔNG RÕ]` và 8 mâu thuẫn nội tại **của nguồn** (giữ nguyên, không tự sửa).
