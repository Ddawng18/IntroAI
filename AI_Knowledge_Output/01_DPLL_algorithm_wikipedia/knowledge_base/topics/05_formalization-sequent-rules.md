---
source: DPLL algorithm - Wikipedia.html (mục "The algorithm" → "Formalization"), tham khảo [6][7]
topics: [formalization, sequent calculus, inference rules, DPLL, Propagate, Pure, Decide, Backtrack, Fail]
last_processed: 2026-12-09
---

# 05 — Hình thức hoá DPLL bằng 5 quy tắc (kiểu sequent calculus)

## Tóm tắt (Summary)

Ký pháp **kiểu sequent calculus** có thể dùng để hình thức hoá nhiều thuật toán viết lại (rewriting algorithms), trong đó có DPLL. Nguồn liệt kê **5 quy tắc** mà một DPLL solver có thể áp dụng để **hoặc tìm được, hoặc thất bại trong việc tìm** một phép gán thoả mãn.

Trạng thái được biểu diễn bằng một dãy `A = (l₁, ¬l₂, l₃, ...)` — danh sách literal đã gán, trong đó literal có **dấu chấm tròn `∙`** ở trước là **quyết định** (decision) do người giải tự chọn, không phải do bắt buộc.

## Nội dung chi tiết (Detailed content)

### 5.0 Ký hiệu

| Ký hiệu | Ý nghĩa |
|---|---|
| `Φ` | công thức CNF (tập mệnh đề) |
| `A` | dãy literal đã gán, ví dụ `A = (l₁, ¬l₂, l₃, ...)` |
| `l`, `lᵢ` | literal |
| `∙ l` | **decision literal** — literal được chọn bởi quy tắc *Decide*, đánh dấu để có thể quay lui |
| `∙` | "conflict marker" / dấu đánh dấu quyết định trong `A` |
| `A'` | tiền tố của `A` trước decision literal gần nhất |
| `N` | phần đuôi sau decision literal `∙ l` trong `A` |
| `A := A l` | nối thêm literal `l` vào cuối `A` |

### 5.1 Quy tắc 1 — Propagate (lan truyền)

**Điều kiện:** một mệnh đề trong `Φ` có **đúng một literal chưa gán** `l` trong `A`, và **mọi literal khác của mệnh đề đều xuất hiện dưới dạng phủ định** trong `A`.
**Hành động:** mở rộng `A` bằng `l`.

$$\frac{\begin{array}{c} \{l_1, \dots, l_n, l\} \in \Phi \;\;\; \neg l_1, \dots, \neg l_n \in A \;\;\;\;\; l, \neg l \notin A \end{array}}{ A := A \; l } \text{ (Propagate)}$$

```latex
\frac{
\begin{array}{c}
\{l_1, \dots, l_n, l\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \; l
} \text{ (Propagate)}
```

**Diễn giải của nguồn (nguyên văn, dịch):** quy tắc này thể hiện ý tưởng rằng **một mệnh đề hiện đang sai mà chỉ còn một biến chưa đặt buộc biến đó phải được đặt sao cho toàn bộ mệnh đề trở thành đúng**, nếu không công thức sẽ không được thoả mãn.

> Đây chính là **unit propagation** ở dạng hình thức — so sánh với [02](02_cnf-sat-splitting-unit-propagation.md).

### 5.2 Quy tắc 2 — Pure (literal thuần)

**Điều kiện:** literal `l` xuất hiện trong `Φ` nhưng **phủ định `¬l` của nó không xuất hiện**, và cả `l` lẫn `¬l` đều **không** có trong `A`.
**Hành động:** mở rộng `A` bằng `l`.

$$\frac{\begin{array}{c} l \text{ literal of } \Phi \;\;\; \neg l \text{ not literal of } \Phi \;\;\;\;\; l, \neg l \notin A \end{array}}{ A := A \; l } \text{ (Pure)}$$

```latex
\frac{
\begin{array}{c}
l \text{ literal of } \Phi \;\;\;
\neg l \text{ not literal of } \Phi \;\;\;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \; l
} \text{ (Pure)}
```

**Diễn giải của nguồn:** nếu một biến chỉ xuất hiện **thuần dương** hoặc **thuần âm** trong công thức, **mọi xuất hiện** của nó có thể được đặt thành true hoặc false để làm các mệnh đề tương ứng trở thành đúng.

### 5.3 Quy tắc 3 — Decide (quyết định)

**Điều kiện:** literal `l` nằm trong tập literal của `Φ`, và **cả `l` lẫn `¬l` đều không** có trong `A`.
**Hành động:** quyết định trị chân lý của `l` và mở rộng `A` bằng **decision literal** `∙ l`.

$$\frac{\begin{array}{c} l \in \text{Lits}(\Phi) \;\;\; l, \neg l \notin A \end{array}}{ A := A \;\bullet\; l } \text{ (Decide)}$$

```latex
\frac{
\begin{array}{c}
l \in \text{Lits}(\Phi) \;\;\;
l, \neg l \notin A
\end{array}
}{
A := A \;\bullet\; l
} \text{ (Decide)}
```

**Diễn giải của nguồn:** nếu **không bị buộc** phải gán, ta **phải chọn** một biến để gán và **ghi lại** rằng phép gán đó là một lựa chọn, để có thể **quay lại** nếu lựa chọn không dẫn tới phép gán thoả mãn.

### 5.4 Quy tắc 4 — Backtrack (quay lui)

**Điều kiện:** mệnh đề `{l₁,…,lₙ}` thuộc `Φ`, các phủ định `¬l₁,…,¬lₙ` thuộc `A`, và `A` có thể biểu diễn dưới dạng `A = A' ∙ l N` trong đó `∙ ∉ N`.
**Hành động:** quay lui bằng cách đặt `A` thành `A' ¬l`.

$$\frac{\begin{array}{c} \{l_1, \dots, l_n\} \in \Phi \;\;\; \neg l_1, \dots, \neg l_n \in A \;\;\;\;\; A = A' \;\bullet\; l \; N \;\;\;\;\; \bullet \notin N \end{array}}{ A := A' \; \neg l } \text{ (Backtrack)}$$

```latex
\frac{
\begin{array}{c}
\{l_1, \dots, l_n\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
A = A' \;\bullet\; l \; N \;\;\;\;\;
\bullet \notin N
\end{array}
}{
A := A' \; \neg l
} \text{ (Backtrack)}
```

**Diễn giải của nguồn:** nếu gặp **mâu thuẫn** khi tìm phép gán hợp lệ, ta phải **quay lại chỗ trước đó đã ra một quyết định giữa hai phép gán** và **chọn phép gán còn lại**.

> Điều kiện `∙ ∉ N` bảo đảm ta quay về **quyết định gần nhất**, tức quay lui **theo thời gian** (chronological backtracking), không nhảy cóc.

### 5.5 Quy tắc 5 — Fail (thất bại)

**Điều kiện:** mệnh đề `{l₁,…,lₙ}` thuộc `Φ`, các phủ định `¬l₁,…,¬lₙ` thuộc `A`, và **không có conflict marker `∙` nào trong `A`**.
**Hành động:** thuật toán DPLL **thất bại**.

$$\frac{\begin{array}{c} \{l_1, \dots, l_n\} \in \Phi \;\;\; \neg l_1, \dots, \neg l_n \in A \;\;\;\;\; \bullet \notin A \end{array}}{ \text{Fail} } \text{ (Fail)}$$

```latex
\frac{
\begin{array}{c}
\{l_1, \dots, l_n\} \in \Phi \;\;\;
\neg l_1, \dots, \neg l_n \in A \;\;\;\;\;
\bullet \notin A
\end{array}
}{
\text{Fail}
} \text{ (Fail)}
```

**Diễn giải của nguồn:** nếu gặp mâu thuẫn **nhưng không có gì ta đã có thể làm khác đi trên đường tới đó**, thì công thức là **không thoả mãn**.

### 5.6 Bảng tổng hợp 5 quy tắc

| # | Tên | Điều kiện cốt lõi | Kết quả | Vai trò |
|---|---|---|---|---|
| 1 | **Propagate** | có mệnh đề với đúng 1 literal chưa gán, các literal khác đã bị phủ định trong `A` | `A := A l` | bắt buộc (không chọn) |
| 2 | **Pure** | `l ∈ Φ`, `¬l ∉ Φ`, cả hai chưa có trong `A` | `A := A l` | bắt buộc (an toàn) |
| 3 | **Decide** | `l ∈ Lits(Φ)`, cả `l` và `¬l` chưa có trong `A` | `A := A ∙ l` | **lựa chọn** (có thể quay lui) |
| 4 | **Backtrack** | mâu thuẫn + tồn tại decision marker trong `A` gần nhất | `A := A' ¬l` | sửa sai |
| 5 | **Fail** | mâu thuẫn + **không** có decision marker nào trong `A` | Fail | kết luận UNSAT |

### 5.7 Tương quan với mã giả

| Mã giả ([03](03_dpll-pseudocode.md)) | Quy tắc hình thức |
|---|---|
| `while there is a unit clause {l} in Φ do Φ ← unit-propagate(l, Φ)` | 1 — Propagate |
| `while there is a literal l that occurs pure in Φ do Φ ← pure-literal-assign(l, Φ)` | 2 — Pure |
| `l ← choose-literal(Φ)` | 3 — Decide |
| `return DPLL(Φ ∧ {¬l})` sau khi nhánh trái thất bại | 4 — Backtrack |
| `if Φ contains an empty clause then return false` khi không còn decision | 5 — Fail |

## Ví dụ / số liệu (Examples & data)

- Ví dụ về dạng trạng thái: `A = (l₁, ¬l₂, l₃, ...)`.
- Số quy tắc: **5**.
- Số quy tắc **bắt buộc** (không lựa chọn): 2 (Propagate, Pure).
- Số quy tắc liên quan tới **quyết định/quay lui**: 2 (Decide, Backtrack).
- Số quy tắc kết luận thất bại: 1 (Fail).
- Tài liệu tham chiếu: **[6]** Nieuwenhuis, Oliveras, Tinelli (2006-11-01), *J. ACM* **53**(6): 937–977, doi:10.1145/1217856.1217859, ISSN 0004-5411; **[7]** Krstić & Goel (2007), *Frontiers of Combining Systems*, Springer, tr. 1–27, doi:10.1007/978-3-540-74621-8_1, ISBN 978-3-540-74621-8.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Điều kiện `∙ ∉ N` trong Backtrack là bắt buộc** — thiếu nó, phép quay lui có thể nhảy qua nhiều mức quyết định, tức chuyển thành **non-chronological backtracking**, không còn là DPLL cổ điển.
2. **Điều kiện `∙ ∉ A` trong Fail phân biệt "nhánh này sai" với "công thức sai"**. Nếu còn decision marker, phải Backtrack chứ không được Fail.
3. Quy tắc **Pure** không có trong một số biến thể hiện thực; nguồn trình bày DPLL cổ điển **có** quy tắc này.
4. Ký hiệu `\bullet` trong LaTeX của nguồn chính là dấu `∙` đánh dấu decision literal — không phải phép nhân.
5. Nguồn **không** phát biểu quy tắc nào được ưu tiên khi nhiều quy tắc cùng áp dụng được `[KHÔNG RÕ: nguồn không nêu thứ tự ưu tiên áp dụng giữa 5 quy tắc]`.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *The algorithm* → tiểu mục *Formalization*, toàn bộ đoạn văn và 5 công thức MathML (dòng 80–124 của bản chuyển đổi, LaTeX lấy từ thuộc tính `data-mw.body.extsrc` của từng phần tử `<math>`).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [02 — Unit propagation / pure literal ở dạng thủ tục](02_cnf-sat-splitting-unit-propagation.md)
- [03 — Mã giả DPLL](03_dpll-pseudocode.md)
- [06 — Minh hoạ trực quan quá trình chạy](06_visualization-chronological-backtracking.md)
