---
name: implement-dpll-solver
description: Triển khai một DPLL SAT solver từ mã giả trong nguồn (unit propagation + pure literal elimination + splitting) và kiểm chứng nó trên các công thức CNF. Kích hoạt khi cần viết/cài đặt một SAT solver cơ bản, hoặc khi cần giải thích cách hoạt động của DPLL ở mức mã nguồn.
---

# Mục tiêu (Objective)

Từ mã giả DPLL trong nguồn, tạo ra một hiện thực **chạy được**, **đúng** và **có kiểm thử**, gồm các thành phần: biểu diễn CNF, `unit-propagate`, `pure-literal-assign`, `choose-literal`, hàm đệ quy `DPLL`, và phần trích xuất phép gán thoả mãn.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cần một SAT solver cơ bản để học, để dạy, hoặc để nhúng vào một bài toán nhỏ.
- Cần tái hiện đúng hành vi DPLL cổ điển (có pure literal elimination, quay lui theo thời gian) để so sánh với CDCL.
- Cần một baseline trước khi thêm heuristic hoặc thêm học mệnh đề.

**KHÔNG dùng khi:**
- Cần giải công thức CNF công nghiệp (hàng triệu biến) → dùng solver CDCL có sẵn (xem `select-sat-solving-approach`).
- Cần giải SMT (lý thuyết nền: số học, mảng, bit-vector) → dùng DPLL(T)/SMT solver.
- Cần chứng minh UNSAT có chứng chỉ kiểm chứng được → cần sinh resolution proof, DPLL thuần không làm việc đó.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Công thức CNF: danh sách mệnh đề, mỗi mệnh đề là danh sách literal | ✔ | literal = (biến, dấu) hoặc số nguyên có dấu |
| 2 | Hàm so sánh/thứ tự literal (để biểu diễn tập hợp) | ✔ | cần cho việc xoá trùng và kiểm tra "literal đã gán" |
| 3 | Chiến lược chọn literal | ✔ | mặc định: literal chưa gán đầu tiên theo thứ tự biến; nếu cần tối ưu xem `design-branching-heuristic` |
| 4 | Có bật pure literal elimination hay không | ✖ | mặc định **bật** (nguồn mô tả DPLL cổ điển có dùng) |
| 5 | Có cần trả về phép gán thoả mãn hay chỉ true/false | ✖ | mặc định **có** trả phép gán (nguồn nói hiện thực thực tế thường trả) |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Chọn biểu diễn dữ liệu

1. Biểu diễn mỗi literal bằng một số nguyên: `+i` = biến `i` dương, `-i` = biến `i` âm (biến đánh số từ 1).
2. Biểu diễn công thức Φ là **danh sách các mệnh đề**, mỗi mệnh đề là **tập literal** (không trùng).
3. Thêm cấu trúc `assignment: dict[int, bool]` để ghi phép gán hiện tại — cần cho bước 8.

> Lý do: nguồn định nghĩa Φ là "a set of clauses" và literal là đơn vị thao tác của mọi quy tắc.

## Bước 2 — Hiện thực `unit-propagate(l, Φ)`

Đúng theo định nghĩa trong nguồn (mục *The algorithm*):

1. Gán `l = true` trong `assignment`.
2. **Xoá mọi mệnh đề chứa `l`** khỏi Φ (chúng đã đúng).
3. Với **mọi mệnh đề còn lại chứa `¬l`**: xoá `¬l` khỏi mệnh đề đó.
4. Nếu sau bước 3 một mệnh đề trở thành **rỗng** → đánh dấu Φ chứa mệnh đề rỗng (báo thất bại nhánh).
5. Trả về Φ mới.

**Kiểm tra bắt buộc:** bước 3 **không được bỏ qua**. Bỏ qua bước 3 là lỗi phổ biến nhất (xem mục lỗi thường gặp).

## Bước 3 — Hiện thực `pure-literal-assign(l, Φ)`

1. Tính tập biến có mặt trong Φ và **cực** của chúng (dương/âm).
2. Biến `x` là **thuần** nếu nó chỉ xuất hiện dương, hoặc chỉ xuất hiện âm, và **cả `x` lẫn `¬x` chưa có trong `assignment`**.
3. Gán literal thuần theo cực của nó.
4. **Xoá mọi mệnh đề chứa literal thuần** (đã đúng).
5. Trả về Φ mới (và literal đã gán).

## Bước 4 — Hiện thực vòng lặp chính

Theo đúng thứ tự trong mã giả:

```text
function DPLL(Φ)
    // 1. unit propagation
    while there is a unit clause {l} in Φ do
        Φ ← unit-propagate(l, Φ);
    // 2. pure literal elimination
    while there is a literal l that occurs pure in Φ do
        Φ ← pure-literal-assign(l, Φ);
    // 3. stopping conditions
    if Φ is empty then return true;
    if Φ contains an empty clause then return false;
    // 4. split
    l ← choose-literal(Φ);
    return DPLL(Φ ∧ {l}) or DPLL(Φ ∧ {¬l});
```

**Ba điểm bắt buộc:**
1. Hai vòng `while` phải chạy **trước** kiểm tra điều kiện dừng.
2. `or` phải **ngắt mạch** (short-circuit) — dùng `||` trong C/Java/JS, `or` trong Python, v.v.. Nếu ngôn ngữ không ngắt mạch, viết `if DPLL(left) then return true; return DPLL(right);`.
3. Điều kiện dừng **Φ rỗng → true** phải kiểm tra **trước** điều kiện **chứa mệnh đề rỗng → false** (một công thức rỗng không chứa mệnh đề rỗng, nhưng thứ tự này phản ánh đúng mã giả).

## Bước 5 — Hiện thực `choose-literal(Φ)`

1. Chọn literal **chưa được gán** đầu tiên trong Φ theo thứ tự biến tăng dần (mặc định).
2. **Không** chọn literal đã gán (nguồn giả định `choose-literal` trả literal chưa gán; nếu không còn literal chưa gán thì công thức đã được quyết định ở bước 4).
3. Ghi lại literal này vào **danh sách branching literal** — cần cho bước 6 và cho việc dựng trace.

## Bước 6 — Thu hồi phép gán thoả mãn

Theo nguồn: "this can be derived by keeping track of branching literals and of the literal assignments made during unit propagation and pure literal elimination."

1. Duy trì một **stack** các phép gán kèm nhãn nguồn gốc: `(literal, reason)` với `reason ∈ {decision, unit, pure}`.
2. Khi quay lui, **pop** các phép gán tương ứng với nhánh vừa thất bại.
3. Khi trả `true`, **toàn bộ** stack chính là phép gán thoả mãn (các biến không có trong stack có thể gán tuỳ ý).

## Bước 7 — Viết kiểm thử

Tối thiểu 5 loại kiểm thử:

| # | Kiểm thử | Kỳ vọng |
|---|---|---|
| 1 | Φ = ∅ | trả `true` |
| 2 | Φ = {∅} (một mệnh đề rỗng) | trả `false` |
| 3 | Mệnh đề đơn vị: `{{1}}` | trả `true`, phép gán chứa `1 = true` |
| 4 | Công thức cần quay lui: `{{1,2},{-1,2},{1,-2},{-1,-2}}` | trả `false` |
| 5 | Công thức có literal thuần: `{{1,2},{-2,3}}` | trả `true` **không cần** nhánh quyết định nào (pure literal xử lý hết) |

**Kiểm thử đối chứng:** với công thức ≤ 15 biến, so sánh kết quả với bảng chân trị vét cạn. Đây là kiểm thử mạnh nhất và phải chạy trước khi kết luận solver đúng.

## Bước 8 — Đo hiệu năng (tuỳ chọn)

1. Đếm số lần gọi đệ quy, số lần lan truyền đơn vị, số mệnh đề bị xoá.
2. So sánh **có** và **không** bật pure literal elimination trên cùng bộ công thức.
3. Ghi lại thời gian; đừng kỳ vọng hiệu năng cao — nguồn ghi worst case là $O(2^n)$ và bộ nhớ $O(n)$ cho thuật toán cơ bản.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Unit propagation **phải** xoá cả mệnh đề chứa `l` **và** complement `¬l` khỏi các mệnh đề còn lại | nguồn mục *The algorithm* |
| 2 | Pure literal chỉ áp dụng khi `l, ¬l ∉ assignment` | quy tắc Pure trong nguồn |
| 3 | Kiểm tra điều kiện dừng **sau** hai vòng lan truyền | mã giả |
| 4 | `or` phải ngắt mạch | nguồn ghi rõ "short-circuiting operator" |
| 5 | `Φ ∧ {l}` nghĩa là **thay `true` cho `l` trong Φ rồi đơn giản hoá**, không phải "thêm mệnh đề `{l}` vào Φ" | nguồn ghi rõ |
| 6 | Không dùng học mệnh đề, không dùng backjumping nếu muốn trung thành với DPLL cổ điển | nguồn mục *Visualization* |
| 7 | Độ phức tạp bộ nhớ mục tiêu: $O(n)$ — không lưu bảng chân trị | infobox |
| 8 | Luôn trả về **cả** kết luận **và** phép gán khi `true` | nguồn: hiện thực thực tế thường trả phép gán |

# Ví dụ (input → output)

**Input:**
```json
Φ = [[1, 2], [-1, 2], [1, -2], [-1, -2]]
```
(4 mệnh đề, 2 biến; tương ứng $(a \lor b) \land (\neg a \lor b) \land (a \lor \neg b) \land (\neg a \lor \neg b)$ — không thoả mãn được)

**Chạy:**
1. Unit propagation: không có mệnh đề đơn vị.
2. Pure literal: biến 1 xuất hiện cả dương lẫn âm; biến 2 cũng vậy → không có literal thuần.
3. Φ không rỗng, không có mệnh đề rỗng.
4. `choose-literal` → `1`. Nhánh A: gán `1 = true` → xoá mệnh đề `[1,2]`, `[1,-2]`; xoá `-1` khỏi `[-1,2]`, `[-1,-2]` → còn `[2]`, `[-2]`.
   - Unit propagation: `[2]` là đơn vị → gán `2 = true` → xoá `[2]`; xoá `-2` khỏi `[-2]` → `[-2]` thành `[]` → mệnh đề rỗng → nhánh A thất bại.
5. Nhánh B: gán `1 = false` (tức `-1 = true`) → đối xứng → cũng sinh mệnh đề rỗng → thất bại.
6. Cả hai nhánh thất bại, không còn decision marker → **Fail**.

**Output:**
```json
{ "satisfiable": false, "assignment": null, "stats": { "decisions": 2, "propagations": 2, "conflicts": 2 } }
```

**Ví dụ 2 (có nghiệm):**
```json
Φ = [[1, 2], [-1, 3]]
```
→ không có đơn vị; biến 1 có cả hai cực, biến 3 chỉ dương → **literal thuần `3`** → gán `3 = true`, xoá `[-1,3]` → còn `[[1,2]]` → chọn `1 = true` → xoá `[1,2]` → Φ rỗng → `true`.
Kết quả: `{ "satisfiable": true, "assignment": {3: true, 1: true} }`.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Triệu chứng | Cách xử lý |
|---|---|---|---|
| 1 | Quên xoá complement `¬l` khi unit propagation | Solver trả `false` cho công thức có nghiệm | Thêm bước 3 của quy trình 2; viết test với `{{1,2},{-1,3}}` |
| 2 | Đánh giá cả hai nhánh của `or` | Chậm bất thường; không dừng ngay khi tìm được nghiệm | Dùng toán tử ngắt mạch, hoặc tách thành `if … return true` |
| 3 | Kiểm tra điều kiện dừng trước khi lan truyền | Bỏ sót mệnh đề rỗng mới sinh | Đảo thứ tự: 2 vòng `while` trước, rồi `if` |
| 4 | Hiểu `Φ ∧ {l}` là "thêm mệnh đề đơn vị `{l}`" | Kết quả sai ở nhiều công thức | Đọc lại: đó là **thay `true` cho `l` rồi đơn giản hoá** |
| 5 | Xoá literal đã gán khỏi mệnh đề nhưng không kiểm tra mệnh đề rỗng | Bỏ sót UNSAT, treo | Sau mỗi phép xoá, kiểm tra độ dài mệnh đề == 0 |
| 6 | Dùng pure literal khi biến đã gán | Gán đè, sai kết quả | Thêm điều kiện `l, ¬l ∉ assignment` |
| 7 | Không lưu branching literal | Không lấy được phép gán dù trả `true` | Duy trì stack `(literal, reason)` như bước 6 |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Với **mọi** công thức ≤ 15 biến trong bộ test, kết quả `satisfiable` **khớp** bảng chân trị vét cạn.
- [ ] Khi `satisfiable = true`, phép gán trả về **thoả mãn thật** (kiểm tra lại bằng hàm evaluate độc lập).
- [ ] Φ rỗng → `true`; Φ chứa mệnh đề rỗng → `false`.
- [ ] Có **ít nhất** một test mà pure literal elimination làm giảm số quyết định.
- [ ] Có test thể hiện quay lui (ít nhất một nhánh thất bại rồi mới thành công).
- [ ] `or` ngắt mạch: đo được số lần gọi đệ quy giảm khi nhánh trái thành công.
- [ ] Không có đệ quy vô hạn trên 100 công thức ngẫu nhiên.
- [ ] Bộ nhớ tăng tuyến tính theo số biến trên chuỗi đệ quy (kiểm tra bằng độ sâu tối đa).

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/03_dpll-pseudocode.md`](../../knowledge_base/topics/03_dpll-pseudocode.md) — mã giả nguyên văn + 4 ghi chú ký hiệu
- [`../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md`](../../knowledge_base/topics/02_cnf-sat-splitting-unit-propagation.md) — định nghĩa chính xác của unit propagation / pure literal
- [`../knowledge_base/topics/05_formalization-sequent-rules.md`](../../knowledge_base/topics/05_formalization-sequent-rules.md) — dùng để chứng minh tính đúng của hiện thực
- [`../knowledge_base/topics/08_complexity-performance.md`](../../knowledge_base/topics/08_complexity-performance.md) — ngưỡng hiệu năng kỳ vọng
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục B (cơ chế) và D (hiệu năng)

# Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html`, mục *The algorithm* (mã giả, dòng 42–77 của bản chuyển đổi), mục *Formalization* (5 quy tắc, dòng 80–124), infobox (độ phức tạp, dòng 5–12), mục *Visualization* (tính chất DPLL 1961, dòng 129–134).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md`](../../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md).
