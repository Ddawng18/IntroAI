---
name: trace-dpll-execution
description: Dựng lại và giải thích vết chạy (trace) của DPLL theo đúng 5 quy tắc hình thức Propagate/Pure/Decide/Backtrack/Fail, kèm trạng thái A sau từng bước, để chứng minh một công thức SAT/UNSAT hoặc để debug solver. Kích hoạt khi cần giải thích "tại sao kết quả này", khi cần kiểm chứng một lần chạy của solver, hoặc khi cần dạy/viết tài liệu về DPLL.
---

# Mục tiêu (Objective)

Từ một công thức CNF và một chiến lược chọn literal, tạo ra một **trace từng bước** dùng đúng ký pháp hình thức của nguồn (`A`, `∙`, `A := A l`, `A := A ∙ l`, `A := A' ¬l`, `Fail`), trong đó mỗi bước ghi rõ **quy tắc nào được áp dụng và vì sao điều kiện của nó thoả**.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần chứng minh thủ công một công thức nhỏ là SAT/UNSAT.
- Cần debug: solver trả kết quả khác mong đợi, cần biết nó rẽ nhánh ở đâu.
- Cần tài liệu hoá/giảng giải cơ chế quay lui theo thời gian.
- Cần so sánh hành vi DPLL với hành vi CDCL trên cùng công thức.

**KHÔNG dùng khi:**
- Công thức có hàng nghìn biến — trace sẽ không đọc được; dùng log thống kê thay thế.
- Chỉ cần biết SAT/UNSAT — dùng solver trực tiếp.
- Cần trace của CDCL (học mệnh đề, backjumping) — ký pháp 5 quy tắc của nguồn **không** mô tả được việc học mệnh đề.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Công thức CNF | ✔ | nên ≤ 8 biến để trace còn đọc được |
| 2 | Chiến lược chọn literal (thứ tự và cực) | ✔ | nếu không nêu, trace không tái lập được |
| 3 | Quy ước ký hiệu | ✔ | dùng `A` cho dãy literal, `∙` cho decision marker |
| 4 | Định dạng đầu ra (bảng markdown / log tuyến tính) | ✖ | mặc định bảng markdown |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Chuẩn hoá công thức

1. Viết Φ dưới dạng danh sách mệnh đề, mỗi mệnh đề là tập literal.
2. Đánh số biến theo thứ tự xuất hiện.
3. Viết lại dưới dạng công thức quen thuộc (ví dụ $(a \lor b) \land (\neg a \lor c)$) để đối chiếu.
4. Khởi tạo `A = ()` — dãy rỗng.

## Bước 2 — Vòng lặp quy tắc 1 & 2 (bắt buộc trước khi quyết định)

1. **Propagate:** tìm mệnh đề có **đúng một** literal chưa gán `l`, đồng thời mọi literal khác của mệnh đề đã có **phủ định** trong `A`.
   - Nếu có → ghi `A := A l`, đánh dấu lý do **Propagate**, gạch bỏ các mệnh đề chứa `l`, xoá `¬l` khỏi các mệnh đề còn lại.
   - Lặp tới khi không còn.
2. **Pure:** tìm literal `l` với `l ∈ Φ`, `¬l ∉ Φ`, và `l, ¬l ∉ A`.
   - Nếu có → ghi `A := A l`, đánh dấu **Pure**, xoá mọi mệnh đề chứa `l`.
   - Lặp tới khi không còn.
3. Ghi lại Φ sau hai bước này — đây là trạng thái mà mọi bước sau dựa vào.

## Bước 3 — Kiểm tra điều kiện dừng (quy tắc 5 một phần)

1. Nếu Φ **rỗng** → kết luận **SAT**, `A` là phép gán thoả mãn. Dừng.
2. Nếu Φ chứa **mệnh đề rỗng**:
   - Nếu `A` **có** decision marker `∙` → chuyển sang **Bước 5 (Backtrack)**.
   - Nếu `A` **không** có `∙` → áp quy tắc **Fail**: công thức **UNSAT**. Dừng.

## Bước 4 — Quyết định (quy tắc 3)

1. Chọn literal `l` chưa gán theo chiến lược đã nêu.
2. Ghi `A := A ∙ l`.
3. Xoá mệnh đề chứa `l`, xoá `¬l` khỏi các mệnh đề còn lại.
4. Quay lại Bước 2 (lan truyền lại từ đầu — **không** bỏ qua, vì phép gán mới có thể kích hoạt thác đơn vị).

## Bước 5 — Quay lui (quy tắc 4)

1. Xác định decision literal gần nhất `∙ l` trong `A`, với `A = A' ∙ l N` và `∙ ∉ N`.
2. Ghi `A := A' ¬l`.
3. **Khôi phục** Φ về trạng thái ngay trước khi áp `∙ l` (cần lưu bản sao Φ tại mỗi mức quyết định).
4. Áp `¬l` lên Φ đó (xoá mệnh đề chứa `¬l`, xoá `l` khỏi phần còn lại).
5. Quay lại Bước 2.

> Điều kiện `∙ ∉ N` là điều kiện **quay lui theo thời gian** (chronological). Nếu vi phạm, bạn đang làm backjumping — không còn là DPLL cổ điển.

## Bước 6 — Ghi trace thành bảng

Mỗi dòng một bước:

| Bước | Quy tắc | Điều kiện thoả (vì sao) | Trạng thái `A` | Φ còn lại | Ghi chú |
|---|---|---|---|---|---|

Yêu cầu: mỗi dòng phải trả lời được **"vì sao quy tắc này áp dụng được"** — nêu đúng mệnh đề/literal làm điều kiện đúng.

## Bước 7 — Kết luận & kiểm chứng chéo

1. Nếu SAT: **kiểm tra lại** phép gán bằng cách thay vào Φ gốc và đánh giá từng mệnh đề.
2. Nếu UNSAT: kiểm tra rằng mọi nhánh đã bị đóng (mỗi decision literal đã được thử cả hai cực) và **không còn** decision marker.
3. Đối chiếu với solver thật (nếu có) — kết quả phải khớp.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Propagate và Pure phải được áp **hết mức** trước khi Decide | mã giả: các vòng `while` chạy trước bước phân nhánh |
| 2 | Decide phải yêu cầu `l ∈ Lits(Φ)` và `l, ¬l ∉ A` | quy tắc 3 |
| 3 | Backtrack phải quay về decision gần nhất (`∙ ∉ N`) | quy tắc 4 |
| 4 | Fail chỉ được áp khi `∙ ∉ A` | quy tắc 5 |
| 5 | `A := A l` (không có `∙`) cho Propagate/Pure; `A := A ∙ l` (có `∙`) cho Decide | quy tắc 1,2,3 |
| 6 | Không được "nhảy" bước lan truyền sau khi áp một quy tắc | lan truyền có thể tạo thác đơn vị mới |
| 7 | Trace phải tái lập được từ (Φ, chiến lược chọn) | yêu cầu kiểm chứng |

# Ví dụ (input → output)

**Input:** Φ = $\{\{a, b\}, \{\neg a, b\}, \{a, \neg b\}\}$, chiến lược: chọn `a` trước, cực dương trước.

**Trace:**

| Bước | Quy tắc | Điều kiện thoả | `A` | Φ còn lại | Ghi chú |
|---|---|---|---|---|---|
| 0 | — | — | `()` | `{a,b}, {¬a,b}, {a,¬b}` | khởi tạo |
| 1 | Propagate? | không có mệnh đề đơn vị | `()` | như trên | — |
| 2 | Pure? | `a` xuất hiện cả dương lẫn âm; `b` cũng vậy | `()` | như trên | không có literal thuần |
| 3 | Decide | `a ∈ Lits(Φ)`, `a, ¬a ∉ A` | `(∙a)` | `{¬b}` | xoá `{a,b}`, `{a,¬b}`; xoá `a` khỏi `{¬a,b}` → `{b}`… xem bước 4 |
| 4 | Propagate | `{b}` là mệnh đề đơn vị, `b ∉ A` | `(∙a, b)` | `∅` | xoá `{b}` |
| 5 | dừng | Φ rỗng | `(∙a, b)` | `∅` | **SAT**: `a = true, b = true` |

> Kiểm chứng: `a=1,b=1` → `{a,b}`✔, `{¬a,b}`✔ (b đúng), `{a,¬b}`✔ (a đúng). Đúng.

**Ví dụ UNSAT (rút gọn):** Φ = $\{\{a\}, \{\neg a\}\}$ → bước 1: Propagate `a` → Φ = `{∅}` → `A = (a)`, không có `∙` → **Fail** → **UNSAT**.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Áp Decide khi còn mệnh đề đơn vị | Luôn chạy hết hai vòng lan truyền trước |
| 2 | Áp Fail khi `A` còn `∙` | Kiểm tra `∙ ∉ A` trước khi Fail; nếu còn thì Backtrack |
| 3 | Quay lui về mức không phải gần nhất | Kiểm tra điều kiện `∙ ∉ N` |
| 4 | Không khôi phục Φ trước khi áp `¬l` | Lưu snapshot Φ tại mỗi mức quyết định |
| 5 | Ghi `A := A ∙ l` cho Propagate (thừa dấu `∙`) | `∙` chỉ dành cho Decide |
| 6 | Kết luận SAT mà không kiểm chứng lại phép gán | Luôn thay lại vào Φ gốc |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mỗi dòng trace nêu **đúng** điều kiện làm quy tắc áp dụng được.
- [ ] Dãy quy tắc **khớp** với một lần chạy solver thật trên cùng (Φ, chiến lược).
- [ ] Nếu SAT: phép gán cuối cùng làm **mọi** mệnh đề của Φ gốc đúng.
- [ ] Nếu UNSAT: mọi nhánh đã thử cả hai cực; kết thúc bằng quy tắc Fail với `∙ ∉ A`.
- [ ] Trace tái lập được: chạy lại từ đầu cho cùng dãy bước.
- [ ] Không có bước nào vi phạm thứ tự Propagate/Pure → dừng → Decide.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/05_formalization-sequent-rules.md`](../../knowledge_base/topics/05_formalization-sequent-rules.md) — định nghĩa chính xác 5 quy tắc + LaTeX
- [`../knowledge_base/topics/06_visualization-chronological-backtracking.md`](../../knowledge_base/topics/06_visualization-chronological-backtracking.md) — 11 bước minh hoạ gốc
- [`../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md`](../../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md) — điều kiện dừng
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — `A`, `∙`, decision literal, conflict marker

# Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html`, mục *The algorithm* → *Formalization* (5 quy tắc, dòng 80–124 của bản chuyển đổi) và *Visualization* (11 hình, dòng 127–148).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md`](../../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md); mô tả hình: [`../knowledge_base/raw/images/_image_descriptions.md`](../../knowledge_base/raw/images/_image_descriptions.md).
