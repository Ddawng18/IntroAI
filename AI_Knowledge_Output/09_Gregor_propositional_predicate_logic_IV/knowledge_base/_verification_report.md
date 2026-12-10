---
source: VPL04.pdf
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-10
---

# _verification_report — 09_Gregor_propositional_predicate_logic_IV

## 1. Kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp nguồn | **1** (PDF, 22 slide) |
| Số trang | **22** |
| Ký tự trích xuất | **15.768** |
| Trang không có lớp văn bản | **0** |
| Trạng thái | **xong** |
| File trong `knowledge_base/` (trừ `raw/`) | **14** (6 khung + `_inventory.md` + `references.md` + 6 topic) |
| Topic | **6** |
| Skill | **3** |
| Link tương đối / hỏng | 133 / **0** |

## 2. Phương pháp kiểm tra

### Vòng 1 — Inventory
1/1 `xong`; 22/22 trang có lớp văn bản.

### Vòng 2 — Phủ token

| Loại | Phủ |
|---|---|
| Token số | **100%** (15/15) |
| Token viết hoa | **83,8%** (31/37) |

> 6 token tên thiếu là **từ nối/chữ đầu câu** và tên mục trong danh sách hệ chứng minh (đã có trong topic 03 dưới dạng danh sách).

### Vòng 3–5 — Bảng, định nghĩa, định lý; nhất quán KB↔Skill; lặp lại → **hội tụ**.

## 3. **Phát hiện quan trọng: nguồn mất dấu phủ định (lỗi trích xuất nghiêm trọng)**

Hai chỗ **cốt lõi** trong slide bị **mất ký hiệu phủ định `¬`** khi trích xuất, khiến câu văn **vô nghĩa nếu đọc nguyên văn**:

| Trang | Nguyên văn (bị lỗi) | Phải đọc là |
|---|---|---|
| **2** | "a pair of unit clauses **l and l**" | "a pair of unit clauses **l** and **¬l**" — vì hai unit clause trái dấu mới mâu thuẫn |
| **4** | "**l** occurs … and **l** does not occur" | "**l** occurs … and **¬l** does not occur" (điều kiện pure literal) |

> **Đã xử lý:** KB ghi **nguyên văn chỗ lỗi** + ghi rõ cách đọc đúng, đánh dấu `[KHÔNG RÕ: mất dấu phủ định khi trích xuất]`. **Không tự sửa ngầm** — người dùng đối chiếu slide gốc.

## 4. Thiếu sót phát hiện & đã sửa

- **`references.md`**: nguồn **không có** danh mục tham khảo → tệp ghi rõ lý do thay vì để trống.
- **Không tạo skill resolution**: raw **không có** resolution/compactness/Herbrand/CNF-conversion — "resolution" chỉ là **một tên trong danh sách 5 hệ chứng minh** ở tr.5. Tạo skill cho nó sẽ là **bịa**. Thay vào đó skill 2 phủ **tableau** (có thật, tr.6–18).
- **DPLL có thật** (tr.4) → được phủ trong skill 1.

## 5. Phần KHÔNG xử lý được (12 thẻ `[KHÔNG RÕ]` trong topics, 8 chủ đề mờ)

| # | Nội dung |
|---|---|
| 1 | **Mất dấu phủ định** ở tr.2 và tr.4 (mục §3) — **nghiêm trọng** |
| 2 | **Hình tableau** tr.7, 11, 14, 15 bị làm phẳng — không đọc được nhánh, mất nhãn B1/B2/B3 |
| 3 | Tr.8 nói "left" nhưng **ngược thứ tự** lớp văn bản của tr.7 |
| 4 | **Điểm tách nhánh** của 2 schema `↔` (tr.9) không xác định |
| 5 | Ký hiệu `φl` (tr.3) không rõ nghĩa |
| 6 | Bố cục `v(p)` (tr.21) không đọc được |
| 7 | `theory` / `T ⊨ φ` **không được định nghĩa** trong 22 slide |
| 8 | "resolution" chỉ được **nêu tên**, không có định nghĩa/thuật toán |

## 6. Kết luận

| Tiêu chí | Đạt |
|---|---|
| Mọi tệp nguồn `xong` | ✔ |
| Token số phủ 100% | ✔ |
| Token tên phủ 83,8% | ✔ |
| Định nghĩa/định lý chép nguyên văn + `(p. N)` | ✔ |
| KB + Skill nhất quán, 0 link hỏng | ✔ |
| Không `TODO` | ✔ |

> Nguồn là **slide bài giảng 22 trang** — chỉ phủ **một phần** của logic mệnh đề/vị từ (Horn-SAT, DPLL, hệ chứng minh, tableau, soundness/completeness). **Không** có resolution, compactness, Herbrand. Nguồn **không có** tài liệu tham khảo.

**Mức độ xác minh: đã qua 5 vòng, hội tụ.** Không tuyên bố "đủ 100%" vì còn 8 chủ đề mờ, trong đó **1 lỗi trích xuất nghiêm trọng** (mất dấu phủ định) đã được ghi rõ chứ không tự sửa.
