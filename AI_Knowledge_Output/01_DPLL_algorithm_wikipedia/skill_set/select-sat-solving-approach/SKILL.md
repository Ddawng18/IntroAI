---
name: select-sat-solving-approach
description: Chọn đúng hướng tiếp cận để giải một bài toán SAT — DPLL cổ điển, CDCL, BDD, Stålmarck, hay DPLL(T)/SMT — dựa trên cấu trúc bài toán, yêu cầu về chứng chỉ, và ngân sách. Kích hoạt khi cần quyết định "dùng solver nào" hoặc khi cần giải thích vì sao một lựa chọn là phù hợp/không phù hợp.
---

# Mục tiêu (Objective)

Đưa ra quyết định **có căn cứ, có thể bảo vệ được** về họ thuật toán giải SAT cần dùng, kèm lý do, điều kiện biên, và rủi ro — chỉ dựa trên các lựa chọn mà nguồn mô tả.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Bắt đầu một dự án cần giải SAT/SMT và chưa chọn công cụ.
- Đang dùng một solver nhưng hiệu năng/kết quả không đạt và cần xem lại lựa chọn.
- Cần giải thích cho người khác về quan hệ giữa DPLL, CDCL, DPLL(T), BDD.

**KHÔNG dùng khi:**
- Bài toán chưa được mã hoá thành CNF/SMT — mã hoá trước.
- Cần tối ưu hoá solver hiện có (không đổi họ thuật toán) — dùng `design-branching-heuristic`.
- Cần chứng minh tính đúng của một lần chạy cụ thể — dùng `trace-dpll-execution`.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô tả bài toán quyết định (có phải CNF mệnh đề thuần?) | ✔ | nếu có số học/bit-vector/mảng → không thuần mệnh đề |
| 2 | Kích thước: số biến, số mệnh đề | ✔ | quyết định DPLL cơ bản có khả thi |
| 3 | Yêu cầu về **chứng chỉ** (cần proof UNSAT kiểm chứng được?) | ✔ | DPLL thuần không sinh proof |
| 4 | Yêu cầu về **mô hình** (cần phép gán cụ thể?) | ✔ | cần track branching literal |
| 5 | Ràng buộc thời gian thực thi | ✔ | DPLL worst case $O(2^n)$ |
| 6 | Có cần giải thích/kiểm toán từng bước không (audit) | ✖ | ảnh hưởng lựa chọn |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định bản chất công thức

1. Công thức có **thuần mệnh đề** (chỉ `∧, ∨, ¬` trên biến boolean) không?
   - **Không** (có số học, mảng, bit-vector, lý thuyết nền) → sang **Bước 4 (DPLL(T)/SMT)**.
   - **Có** → sang Bước 2.
2. Đếm số biến `n` và số mệnh đề `m`. Nếu `n ≤ ~20` và không cần hiệu năng → cân nhắc bảng chân trị / DPLL đơn giản.

## Bước 2 — Kiểm tra yêu cầu về chứng chỉ

1. Có cần **proof UNSAT kiểm chứng được độc lập** không?
   - **Có** → cần họ thuật toán sinh **resolution refutation**; nguồn nêu: chạy DPLL trên thể hiện UNSAT **tương ứng** với chứng minh phân giải dạng cây, nhưng **không** nói DPLL xuất ra proof. → phải dùng solver có `--proof` / DRAT, không tự viết.
   - **Không** → sang Bước 3.

## Bước 3 — Chọn giữa DPLL và CDCL

| Tiêu chí | Chọn **DPLL cổ điển** | Chọn **CDCL** |
|---|---|---|
| Mục đích | học, giảng dạy, baseline, cần trace dễ đọc | giải bài toán thực tế |
| Kích thước | nhỏ (≤ vài nghìn biến) | lớn |
| Cần quay lui phi thời gian / học mệnh đề | **không** (muốn trung thành 1961) | **có** |
| Vị thế trong thực tiễn (2019) | nền tảng lịch sử | "Most state-of-the-art SAT solvers are based on the CDCL framework as of 2019." |
| Ví dụ hiện thực | tự cài theo `implement-dpll-solver` | zChaff, MiniSat (đứng đầu SAT competition 2004–2005) |

**Quy tắc quyết định:** nếu không có lý do **học thuật/kiểm toán** rõ ràng để chọn DPLL, chọn **CDCL** — vì nguồn khẳng định CDCL là nền tảng của hầu hết solver hiện đại và là "main improvement" so với DPLL.

## Bước 4 — Trường hợp SMT (lý thuyết nền)

1. Nếu công thức có lý thuyết nền → dùng **DPLL(T)**: DPLL làm bộ máy mệnh đề, một **T-solver** xử lý lý thuyết.
2. Nguồn định nghĩa SMT là "a SAT problem in which propositional variables are replaced with formulas of another mathematical theory".
3. Lưu ý phạm vi: DPLL(T) trong nguồn được nêu cho **"fragments of first-order logic"** — không phải logic bậc nhất đầy đủ.

## Bước 5 — Trường hợp cần cấu trúc hàm (BDD) hoặc kiểm chứng công thức (Stålmarck)

1. Nếu bài toán là **kiểm chứng công thức** (formula verification) và có cấu trúc lặp/module hoá → cân nhắc **Stålmarck's method** (công bố & cấp bằng sáng chế 1989–1990; "has found some use in industrial applications").
2. Nếu cần biểu diễn **hàm boolean** dưới dạng cấu trúc để chia sẻ/tối ưu giữa nhiều truy vấn → cân nhắc **BDD** (dùng cho SAT solving từ 1986).
3. Cả hai **không phải** biến thể của DPLL.

## Bước 6 — Ghi lại quyết định

Xuất một bản ghi ngắn:

| Trường | Nội dung |
|---|---|
| Bài toán | … (mệnh đề thuần? số biến? số mệnh đề?) |
| Yêu cầu chứng chỉ | có/không |
| Họ thuật toán chọn | DPLL / CDCL / DPLL(T) / BDD / Stålmarck |
| Lý do | trích tiêu chí ở Bước 1–5 |
| Rủi ro đã biết | ví dụ: DPLL worst case $O(2^n)$; DPLL không sinh proof; DPLL(T) chỉ cho fragment |
| Phương án dự phòng | ví dụ: nếu CDCL không đủ, chuyển sang SMT |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc |
|---|---|
| 1 | Không gọi DPLL là "CDCL" hay ngược lại — CDCL **tương tự** DPLL nhưng có học mệnh đề + backjumping |
| 2 | Không khẳng định DPLL sinh ra chứng chỉ UNSAT — nguồn chỉ nói **tương ứng** với chứng minh phân giải |
| 3 | Không khẳng định DPLL(T) giải logic bậc nhất đầy đủ — nguồn ghi "fragments" |
| 4 | Không khuyến nghị BDD/Stålmarck như "biến thể DPLL" |
| 5 | Mọi khuyến nghị phải nêu **điều kiện** và **rủi ro**, không chỉ tên thuật toán |
| 6 | Nếu bài toán vượt phạm vi nguồn (ví dụ SAT với hàng triệu biến) → ghi rõ khuyến nghị dựa trên **suy luận**, không phải phát biểu của nguồn |

# Ví dụ (input → output)

**Input:** Cần kiểm tra 50.000 mệnh đề trên 8.000 biến, chỉ cần đúng/sai, không cần proof, thời hạn 60 giây.

**Output (bản ghi quyết định):**

| Trường | Nội dung |
|---|---|
| Bài toán | CNF thuần mệnh đề, 8.000 biến, 50.000 mệnh đề |
| Yêu cầu chứng chỉ | không |
| Họ thuật toán chọn | **CDCL** |
| Lý do | Kích thước lớn → DPLL cổ điển worst case $O(2^n)$ không khả thi; nguồn: "Most state-of-the-art SAT solvers are based on the CDCL framework as of 2019"; nguồn cũng nêu CDCL là "main improvement" |
| Rủi ro đã biết | CDCL vẫn NP-đầy đủ; 60 giây không bảo đảm |
| Dự phòng | Nếu có lý thuyết nền → chuyển DPLL(T)/SMT |

**Ví dụ 2 (ngược lại):** Cần giải thích từng bước cho sinh viên trên công thức 6 biến.
→ Chọn **DPLL cổ điển** + `trace-dpll-execution`; lý do: cần trace đọc được theo 5 quy tắc, không cần hiệu năng.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Chọn DPLL cho bài toán lớn vì "đơn giản hơn" | Đối chiếu worst case $O(2^n)$; chuyển CDCL |
| 2 | Cho rằng dùng CDCL là "có proof" | Kiểm tra solver có DRAT/proof output |
| 3 | Nói "DPLL giải được lý thuyết số học" | Nhầm với DPLL(T); nêu rõ fragment |
| 4 | Bỏ qua bước xác định "mệnh đề thuần?" | Dẫn tới chọn sai họ ngay từ đầu |
| 5 | Khuyến nghị chỉ một solver mà không nêu rủi ro | Luôn thêm cột rủi ro + dự phòng |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Bản ghi quyết định có đủ 6 trường của Bước 6.
- [ ] Mọi khẳng định về ưu/nhược điểm **truy được** về một dòng trong raw hoặc được đánh dấu là suy luận.
- [ ] Không có khẳng định nào gán CDCL/BDD/Stålmarck là "biến thể DPLL".
- [ ] Có phương án dự phòng.
- [ ] Điều kiện "cần proof" và "cần model" được trả lời rõ ràng.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/07_related-algorithms-cdcl.md`](../../knowledge_base/topics/07_related-algorithms-cdcl.md) — BDD, Stålmarck, DPLL(T), CDCL
- [`../knowledge_base/topics/09_implementations-and-applications.md`](../../knowledge_base/topics/09_implementations-and-applications.md) — GRASP, zChaff, MiniSat, SAT competition
- [`../knowledge_base/topics/08_complexity-performance.md`](../../knowledge_base/topics/08_complexity-performance.md) — $O(2^n)$ / $O(n)$
- [`../knowledge_base/topics/01_overview-history-naming.md`](../../knowledge_base/topics/01_overview-history-naming.md) — định nghĩa & ứng dụng
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — SMT, DPLL(T), CDCL, BDD, Stålmarck

# Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html`, mục *Implementations and applications* (dòng 19–25), *Related algorithms* (dòng 151–159), *Relation to other notions* (dòng 162–164), infobox (dòng 5–12).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md`](../../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md).
