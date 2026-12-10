---
source: DPLL algorithm - Wikipedia.html (mục "The algorithm", khối pseudocode)
topics: [pseudocode, ngữ nghĩa vận hành, DPLL, đệ quy, short-circuit]
last_processed: 2026-12-09
---

# 03 — Mã giả DPLL và ngữ nghĩa vận hành

## Tóm tắt (Summary)

Nguồn trình bày DPLL bằng hai khối mã giả: một **đặc tả thuật toán** (Algorithm DPLL: input/output) và một **hàm đệ quy** `DPLL(Φ)`. Hàm thực hiện, theo thứ tự: **unit propagation** → **pure literal elimination** → **kiểm tra điều kiện dừng** → **chọn literal và đệ quy hai nhánh**.

Kèm theo mã giả là 4 ghi chú ngữ nghĩa (ký hiệu `←`, `return`, hàm `unit-propagate`/`pure-literal-assign`, toán tử `or` ngắt mạch) và các lập luận về **tính dừng**, **cách lấy phép gán thoả mãn**, và **tính không-đơn-nhất của thuật toán**.

## Nội dung chi tiết (Detailed content)

### 3.1 Đặc tả thuật toán (nguyên văn)

```text
Algorithm DPLL
    Input: A set of clauses Φ.
    Output: A truth value indicating whether Φ is satisfiable.
```

### 3.2 Hàm đệ quy DPLL (nguyên văn)

```text
function DPLL(Φ)
    // unit propagation:
    while there is a unit clause {l} in Φ do
        Φ ← unit-propagate(l, Φ);
    // pure literal elimination:
    while there is a literal l that occurs pure in Φ do
        Φ ← pure-literal-assign(l, Φ);
    // stopping conditions:
    if Φ is empty then
        return true;
    if Φ contains an empty clause then
        return false;
    // DPLL procedure:
    l ← choose-literal(Φ);
    return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l});
```

**Chú thích trong mã giả (nguyên văn):**

- `// unit propagation:` — vòng lặp lan truyền đơn vị
- `// pure literal elimination:` — vòng lặp loại literal thuần
- `// stopping conditions:` — điều kiện dừng
- `// DPLL procedure:` — bước phân nhánh đệ quy

### 3.3 Bốn ghi chú ngữ nghĩa (nguyên văn, dịch giữ nghĩa)

1. **`←` biểu thị phép gán.** Ví dụ "*largest* ← *item*" nghĩa là giá trị của *largest* đổi thành giá trị của *item*.
2. **`return` kết thúc thuật toán** và xuất ra giá trị theo sau.
3. **`unit-propagate(l, Φ)` và `pure-literal-assign(l, Φ)`** là các hàm trả về kết quả của việc áp dụng tương ứng **unit propagation** và **pure literal rule** lên literal `l` và công thức `Φ`. Nói cách khác, chúng **thay mọi xuất hiện của `l` bằng "true"** và **mọi xuất hiện của `not l` bằng "false"** trong `Φ`, rồi **đơn giản hoá** công thức kết quả.
4. **`or` trong câu `return` là toán tử ngắt mạch (short-circuiting)**: nếu nhánh trái trả `true` thì nhánh phải **không được đánh giá**.
5. **`Φ ∧ {l}`** biểu thị **kết quả đã đơn giản hoá của việc thay "true" cho `l` trong `Φ`**.

> Ghi chú: điểm 4 và 5 nằm trong cùng một đoạn văn của nguồn; tách ra cho dễ đọc, nội dung không đổi.

### 3.4 Phân tích tính dừng

Thuật toán **kết thúc ở một trong hai trường hợp** (nguyên văn lập luận):

| Trường hợp | Điều kiện | Vì sao đúng/sai |
|---|---|---|
| **Thoả mãn** | công thức CNF `Φ` **rỗng**, tức không chứa mệnh đề nào | được thoả mãn bởi **bất kỳ** phép gán nào, vì mọi mệnh đề của nó **đúng một cách rỗng** (vacuously true) |
| **Không thoả mãn** | công thức chứa **một mệnh đề rỗng** | mệnh đề rỗng **sai một cách rỗng**, vì một tuyển cần ít nhất một thành viên đúng; do đó công thức (đánh giá như **hội** của mọi mệnh đề) không thể đúng và **phải** không thoả mãn |

### 3.5 Lấy phép gán thoả mãn (partial satisfying assignment)

- Mã giả **chỉ trả về** việc phép gán cuối cùng có thoả mãn công thức hay không.
- Trong hiện thực thực tế, **phép gán thoả mãn bộ phận thường cũng được trả về khi thành công**.
- Cách lấy: **theo dõi các biến phân nhánh** (branching literals) **và** các phép gán literal được tạo ra trong **unit propagation** và **pure literal elimination**.

### 3.6 DPLL là một họ thuật toán, không phải một thuật toán

- Davis–Logemann–Loveland **phụ thuộc vào việc chọn biến phân nhánh** (branching literal) — literal được xét ở bước quay lui.
- Do đó **đây không đúng hẳn là một thuật toán, mà là một họ thuật toán**, mỗi cách chọn biến phân nhánh cho một thuật toán.
- **Hiệu năng bị ảnh hưởng mạnh** bởi cách chọn: **có những bộ dữ liệu mà thời gian chạy là hằng số hoặc hàm mũ tuỳ theo cách chọn biến phân nhánh**.
- Các hàm chọn như vậy còn được gọi là **hàm heuristic** (heuristic functions) hay **heuristic phân nhánh** (branching heuristics).

### 3.7 Bảng đối chiếu khối mã giả ↔ khối tri thức

| Dòng mã giả | Ý nghĩa | Chủ đề chi tiết |
|---|---|---|
| `while there is a unit clause {l} in Φ do` | lặp tới khi hết mệnh đề đơn vị | [02](02_cnf-sat-splitting-unit-propagation.md) |
| `Φ ← unit-propagate(l, Φ);` | gán `l` = true, xoá mệnh đề chứa `l`, xoá `¬l` khỏi các mệnh đề khác | [02](02_cnf-sat-splitting-unit-propagation.md) |
| `while there is a literal l that occurs pure in Φ do` | lặp tới khi không còn literal thuần | [02](02_cnf-sat-splitting-unit-propagation.md) |
| `if Φ is empty then return true;` | điều kiện dừng – thoả mãn | mục 3.4 |
| `if Φ contains an empty clause then return false;` | điều kiện dừng – thất bại nhánh | mục 3.4 |
| `l ← choose-literal(Φ);` | **điểm duy nhất phụ thuộc heuristic** | [04](04_branching-heuristics.md) |
| `return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l});` | phân nhánh + ngắt mạch | mục 3.3 |

> **Quan sát có thể dùng để đánh giá hiện thực:** chỉ **một** dòng trong mã giả là không tất định (`choose-literal`); mọi phần còn lại là tất định. Vì vậy mọi khác biệt hiệu năng giữa các hiện thực DPLL cổ điển đều quy về dòng này. (Đây là suy luận của người biên soạn từ mã giả, không phải câu nguyên văn của nguồn.)

## Ví dụ / số liệu (Examples & data)

- Số vòng lặp tối đa của phần unit propagation: **không giới hạn tường minh**, chạy tới khi không còn mệnh đề đơn vị.
- Số nhánh đệ quy mỗi bước: **2** (`Φ ∧ {l}` và `Φ ∧ {¬l}`).
- Ngắt mạch: nếu nhánh `Φ ∧ {l}` trả `true` thì nhánh `Φ ∧ {¬l}` **không được đánh giá**.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Mã giả không trả về phép gán** — cần bổ sung nếu muốn dùng kết quả (mục 3.5).
2. **`or` phải là ngắt mạch.** Nếu đánh giá cả hai nhánh, hiệu năng suy giảm nghiêm trọng và có thể mất tính chất "dừng ngay khi tìm được nghiệm".
3. **Hai vòng `while` phải chạy trước khi kiểm tra điều kiện dừng.** Nếu kiểm tra dừng trước khi lan truyền, có thể bỏ sót mệnh đề rỗng mới sinh ra.
4. **`choose-literal` là điểm không tất định duy nhất** — mọi tuyên bố về "DPLL chạy nhanh/chậm" phải gắn với một heuristic cụ thể.
5. **Mã giả không nêu cách xử lý literal đã được gán**: `unit-propagate` giả định literal `l` chưa gán. Nguồn không mô tả trường hợp vi phạm `[KHÔNG RÕ: nguồn không nêu tiền điều kiện tường minh cho unit-propagate]`.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *The algorithm*: hai khối `<pre>` mã giả, danh sách ghi chú về `←` và `return`, và các đoạn văn từ "In this pseudocode, `unit-propagate(l, Φ)`..." tới "...heuristic functions or branching heuristics." (dòng 42–77 của bản chuyển đổi).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [02 — Unit propagation và pure literal elimination](02_cnf-sat-splitting-unit-propagation.md)
- [04 — Biến phân nhánh và heuristic](04_branching-heuristics.md)
- [05 — Hình thức hoá bằng 5 quy tắc](05_formalization-sequent-rules.md)
