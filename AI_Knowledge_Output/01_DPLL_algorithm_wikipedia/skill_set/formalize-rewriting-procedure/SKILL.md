---
name: formalize-rewriting-procedure
description: Hình thức hoá một thủ tục viết lại (rewriting procedure) bằng ký pháp kiểu sequent calculus, theo đúng khuôn 5 quy tắc mà nguồn dùng để hình thức hoá DPLL. Kích hoạt khi cần chứng minh tính đúng/đầy đủ của một thủ tục, khi cần đặc tả hình thức để kiểm chứng, hoặc khi cần viết tài liệu lý thuyết cho một thuật toán.
---

# Mục tiêu (Objective)

Biến một thủ tục đang mô tả bằng lời thành một **hệ quy tắc suy diễn** có dạng `tiền đề / kết luận (TênQuyTắc)`, mỗi quy tắc có điều kiện áp dụng kiểm tra được, đủ để người khác cài đặt hoặc kiểm chứng.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần hình thức hoá một thuật toán có trạng thái (state) tiến hoá theo bước.
- Cần chứng minh một thủ tục là **đầy đủ** hoặc **bảo toàn bất biến**.
- Cần một đặc tả độc lập với ngôn ngữ cài đặt để kiểm thử.
- Cần tách bạch "quy tắc bắt buộc" và "quy tắc lựa chọn" (như Propagate/Pure vs Decide).

**KHÔNG dùng khi:**
- Cần mô tả giao diện/API — dùng đặc tả kiểu khác.
- Thủ tục không có trạng thái rõ ràng (hàm thuần).
- Cần mô tả ngữ nghĩa song song/đồng thời — sequent-style tuần tự không phù hợp.
- Chỉ cần mã giả để cài đặt, không cần chứng minh.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô tả thủ tục bằng lời / mã giả | ✔ | càng chính xác càng tốt |
| 2 | Định nghĩa **trạng thái** (state) | ✔ | ví dụ với DPLL là dãy `A` |
| 3 | Định nghĩa **cấu trúc dữ liệu bài toán** | ✔ | ví dụ Φ = tập mệnh đề |
| 4 | Danh sách điều kiện **thành công** và **thất bại** | ✔ | ví dụ Φ rỗng / mệnh đề rỗng |
| 5 | Quy ước ký hiệu | ✖ | mặc định dùng `:=`, `∈`, `∉` |
| 6 | Muốn đánh dấu "lựa chọn" khác "bắt buộc" hay không | ✖ | khuyến nghị: **có** |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Chốt trạng thái và ký hiệu

1. Viết rõ: trạng thái gồm những thành phần nào.
   - Ví dụ từ nguồn: `A` = dãy literal đã gán; `Φ` = tập mệnh đề.
2. Đặt ký hiệu cho:
   - phép **mở rộng** trạng thái (nguồn: `A := A l`),
   - phép **đánh dấu lựa chọn** (nguồn: `∙ l`),
   - phép **khôi phục** trạng thái trước đó (nguồn: `A := A' ¬l`).
3. Viết một bảng ký hiệu — bắt buộc, vì người đọc không tự suy ra được.

## Bước 2 — Liệt kê các bước nguyên thuỷ

1. Với mỗi thao tác trong mã giả, viết một quy tắc.
2. Phân loại mỗi quy tắc:

| Loại | Đặc điểm | Ví dụ trong nguồn |
|---|---|---|
| **Bắt buộc** (obligatory) | áp được thì **phải** áp; không làm mất tính đầy đủ | Propagate, Pure |
| **Lựa chọn** (decision) | áp dụng khi không bị buộc; tạo điểm quay lui | Decide |
| **Sửa sai** (recovery) | áp dụng khi gặp mâu thuẫn | Backtrack |
| **Kết thúc** (terminal) | kết luận thất bại; dừng | Fail |

3. **Đánh dấu rõ** quy tắc nào là lựa chọn — đây là điểm khác biệt then chốt giữa "thuật toán" và "họ thuật toán".

## Bước 3 — Viết điều kiện cho từng quy tắc

Với mỗi quy tắc, viết đủ **điều kiện cần** để nó áp dụng được, dưới dạng kiểm tra được:

1. Điều kiện về **sự tồn tại** (có mệnh đề đơn vị không? có literal thuần không?).
2. Điều kiện về **trạng thái** (literal đã gán chưa? `l, ¬l ∉ A`?).
3. Điều kiện **phân biệt** với quy tắc khác — ví dụ `∙ ∉ A` trong Fail phân biệt Fail với Backtrack.
4. Điều kiện **duy nhất/quay lui đúng một mức** — ví dụ `∙ ∉ N`.

> Nguyên tắc: nếu hai quy tắc có thể cùng áp dụng mà kết quả khác nhau, phải nêu **thứ tự ưu tiên**. Nếu nguồn không nêu (như trường hợp DPLL), ghi rõ `[KHÔNG RÕ: nguồn không nêu thứ tự ưu tiên]` — không tự bịa.

## Bước 4 — Viết dạng phân số suy diễn

Mỗi quy tắc:

```latex
\frac{
\begin{array}{c}
<tiền đề 1> \;\;\;
<tiền đề 2>
\end{array}
}{
<kết luận>
} \text{ (TênQuyTắc)}
```

Quy ước:
- Tiền đề là **điều kiện áp dụng** + **dữ kiện về trạng thái**.
- Kết luận là **trạng thái mới**, viết bằng `:=`.
- Tên quy tắc ở cuối, trong `\text{(...)}`.

## Bước 5 — Kiểm tra tính đầy đủ của hệ quy tắc

1. **Bảo toàn:** mọi trạng thái trung gian đều thoả một bất biến (ví dụ: `A` không chứa cả `l` lẫn `¬l`).
2. **Tiến triển:** không có chu trình quy tắc vô hạn — chỉ ra một độ đo giảm dần (số biến chưa gán, hoặc số mệnh đề).
3. **Đầy đủ:** nếu tồn tại phép gán thoả mãn, hệ quy tắc **có** một dãy áp dụng dẫn tới thành công; nếu không tồn tại, hệ quy tắc **có** dãy dẫn tới Fail.
4. **Tất định một phần:** chỉ ra chính xác chỗ nào không tất định (đó là nơi tham số hoá thuật toán).

## Bước 6 — Đối chiếu ngược với mã giả

Lập bảng ánh xạ **dòng mã giả ↔ quy tắc hình thức**. Nếu một dòng mã giả không có quy tắc tương ứng → thiếu quy tắc. Nếu một quy tắc không có dòng mã giả → hoặc là luật suy ra, hoặc là thừa.

## Bước 7 — Viết ví dụ một lần áp dụng

Chọn một trạng thái nhỏ, ghi dãy quy tắc được áp dụng và trạng thái sau mỗi bước. Bắt buộc phải có ít nhất một ví dụ dùng quy tắc **backtrack** và một ví dụ dùng quy tắc **fail**.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc |
|---|---|
| 1 | Mọi ký hiệu phải được định nghĩa trong bảng ký hiệu — không dùng ký hiệu ngầm hiểu |
| 2 | Quy tắc **bắt buộc** và quy tắc **lựa chọn** phải được đánh dấu khác nhau (ví dụ `∙` chỉ có trong quy tắc lựa chọn) |
| 3 | Điều kiện phân biệt giữa các quy tắc phải kiểm tra **cục bộ** trên trạng thái, không phụ thuộc lịch sử |
| 4 | Không thêm quy tắc không có trong thủ tục gốc |
| 5 | Nếu thủ tục gốc không nêu thứ tự ưu tiên → ghi `[KHÔNG RÕ]`, không tự quyết |
| 6 | Dùng `\bullet` (LaTeX) cho dấu `∙` để không bị nhầm với phép nhân |
| 7 | Kết luận phải là **trạng thái mới** hoặc **hằng kết luận** (Fail/true/false), không phải câu văn |

# Ví dụ (input → output)

**Input (thủ tục bằng lời):** "Nếu còn biến chưa gán thì chọn một biến, gán true; nếu mâu thuẫn thì thử false; nếu không còn biến thì thành công."

**Output (hình thức hoá):**

*Bảng ký hiệu:* `A` = dãy literal đã gán; `∙ l` = decision literal; `Φ` = tập mệnh đề.

*Quy tắc 1 — Decide (lựa chọn):*
```latex
\frac{
\begin{array}{c}
x \in \text{Vars}(\Phi) \;\;\;
x, \neg x \notin A
\end{array}
}{
A := A \;\bullet\; x
} \text{ (Decide)}
```

*Quy tắc 2 — Conflict (sửa sai):*
```latex
\frac{
\begin{array}{c}
\emptyset \in \Phi \;\;\;
A = A' \;\bullet\; x \; N \;\;\;
\bullet \notin N
\end{array}
}{
A := A' \; \neg x
} \text{ (Backtrack)}
```

*Quy tắc 3 — Success (kết thúc):*
```latex
\frac{
\begin{array}{c}
\text{Vars}(\Phi) \subseteq \text{Vars}(A) \;\;\;
\emptyset \notin \Phi
\end{array}
}{
\text{Success}
} \text{ (Success)}
```

**Bảng đối chiếu mã giả ↔ quy tắc:**

| Mã giả | Quy tắc |
|---|---|
| `l ← choose-literal(Φ)` | Decide |
| xử lý mâu thuẫn | Backtrack |
| `if Φ is empty then return true` | Success |

**Ví dụ áp dụng:** Φ = `{∅}` với `A = (∙x)` → Conflict áp được (`∅ ∈ Φ`, `A = () ∙ x N`, `N` rỗng) → `A := () ¬x` → trạng thái mới.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Trộn quy tắc lựa chọn với quy tắc bắt buộc | Đánh dấu `∙` chỉ cho quy tắc lựa chọn |
| 2 | Điều kiện quá yếu → hai quy tắc cùng áp, kết quả mâu thuẫn | Thêm điều kiện phân biệt (như `∙ ∉ A`) |
| 3 | Không nêu thứ tự ưu tiên khi cần | Ghi `[KHÔNG RÕ]` hoặc nêu rõ giả định và đánh dấu là **bổ sung của người biên soạn** |
| 4 | Thiếu bảng ký hiệu | Luôn viết bảng ký hiệu trước |
| 5 | Kết luận là câu văn thay vì trạng thái | Viết `A := …` hoặc hằng `Fail`/`Success` |
| 6 | Không chứng minh tiến triển | Nêu độ đo giảm dần |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Có bảng ký hiệu đầy đủ; không ký hiệu nào chưa định nghĩa.
- [ ] Mỗi quy tắc có dạng `tiền đề / kết luận (Tên)` và **tên** đặt đúng chức năng.
- [ ] Có phân loại bắt buộc / lựa chọn / sửa sai / kết thúc.
- [ ] Có bảng đối chiếu mã giả ↔ quy tắc, không dòng nào bị bỏ.
- [ ] Có ít nhất một ví dụ dùng quy tắc backtrack và một ví dụ dùng quy tắc fail.
- [ ] Có lập luận tiến triển (độ đo giảm dần).
- [ ] Mọi điểm nguồn không nêu được đánh dấu `[KHÔNG RÕ]`.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/05_formalization-sequent-rules.md`](../../knowledge_base/topics/05_formalization-sequent-rules.md) — ví dụ mẫu đầy đủ với 5 quy tắc DPLL + LaTeX
- [`../knowledge_base/topics/03_dpll-pseudocode.md`](../../knowledge_base/topics/03_dpll-pseudocode.md) — mã giả gốc để đối chiếu
- [`../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md`](../../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md) — định nghĩa điều kiện dừng
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — decision literal, conflict marker, sequent calculus

# Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html`, mục *The algorithm* → *Formalization* (dòng 80–124 của bản chuyển đổi): câu mở đầu "The sequent calculus-similar notation can be used to formalize many rewriting algorithms, including DPLL." + 5 quy tắc; tham khảo [6][7].
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md`](../../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md).
