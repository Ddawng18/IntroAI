---
name: apply-aima-notation-guidelines
description: Viết và đọc mã giả/thuật toán theo đúng quy ước của sách AIMA (pseudocode, static variables, mảng bắt đầu từ 1, thụt lề có nghĩa, BNF) để tránh sai sót khi cài đặt từ sách. Kích hoạt khi cần chuyển mã giả AIMA sang code thật, khi cần viết pseudocode cho tài liệu, hoặc khi đọc một thuật toán trong sách và không chắc ký pháp.
---

# Mục tiêu (Objective)

Chuyển chính xác **mã giả AIMA** sang mã thực thi được, bằng cách áp đúng **5 quy ước** của Phụ lục B, và viết lại pseudocode mới theo cùng chuẩn.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Cài đặt một thuật toán từ sách AIMA.
- Viết pseudocode cho báo cáo/đồ án theo chuẩn sách.
- Đọc một thuật toán và cần biết `static`, chỉ số mảng, thụt lề nghĩa là gì.

**KHÔNG dùng khi:**
- Cần tối ưu hiệu năng cụ thể của một ngôn ngữ → dùng hướng dẫn ngôn ngữ đó.
- Cần đặc tả hình thức (sequent rules) → dùng skill `formalize-rewriting-procedure` của nguồn 01.
- Viết văn phạm cho ngôn ngữ khác (không phải BNF) → ngoài phạm vi.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Đoạn mã giả AIMA | ✔ | từ raw/topic |
| 2 | Ngôn ngữ đích | ✔ | Python/Java/C++… |
| 3 | Có cần giữ `static` không | ✔ | thường **có** với agent program |
| 4 | Quy ước chỉ số mảng của ngôn ngữ đích | ✔ | Python/Java/C bắt đầu 0 |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Nhận diện 5 quy ước trong đoạn mã

| Quy ước | Dấu hiệu trong pseudocode | Cách xử lý khi chuyển |
|---|---|---|
| **1. Static variables** | có chữ **`static`** trước khai báo | Biến **giữ giá trị giữa các lần gọi** nhưng **chỉ truy cập được trong hàm** → trong Python dùng thuộc tính hàm/closure; trong Java dùng field; **không** dùng biến global |
| **2. Functions as values** | tên hàm **viết hoa** (`FN(x)`), biến **viết thường in nghiêng** | Biến có thể chứa **hàm**; `f(9)` có thể là gọi hàm. Kiểm tra kiểu trước khi dịch |
| **3. Arrays start at 1** | chỉ số 1..n | Ngôn ngữ đích bắt đầu 0 → **trừ 1** ở mọi truy cập **hoặc** giữ 1-based bằng cách thêm phần tử đệm |
| **4. Indentation significant** | khối lệnh thụt lề | Ngôn ngữ dùng `{}` hoặc `end` → chuyển đúng; **không làm phẳng** thụt lề khi copy |
| **5. Mã nguồn tham chiếu** | ghi chú `aima.cs.berkeley.edu` | Đối chiếu cài đặt tham khảo nếu hành vi không rõ |

## Bước 2 — Xử lý riêng từng quy ước

1. **Static:** liệt kê mọi biến `static` trong đoạn mã; với mỗi biến trả lời: nó lưu gì giữa các lần gọi (agent "memory")?
2. **Functions as values:** đánh dấu biến nào có thể chứa hàm; thêm kiểm tra kiểu.
3. **Arrays:** chọn một chiến lược **thống nhất**:
   - (a) **đổi về 0-based** toàn bộ (khuyến nghị), hoặc
   - (b) **giữ 1-based** bằng mảng có phần tử đệm ở index 0.
   → **Không trộn hai chiến lược** — đây là nguồn lỗi phổ biến nhất.
4. **Indentation:** chuyển khối lệnh đúng; giữ nguyên cấu trúc lồng.
5. **Tham chiếu:** nếu một bước không rõ, tra kho mã thay vì đoán.

## Bước 3 — Kiểm tra các ký hiệu toán

1. Nhận diện ký hiệu: `←` (gán), `∧` (and), `∨` (or), `¬` (not), `∈`.
2. Chuyển sang toán tử ngôn ngữ đích — **không** giữ ký hiệu toán trong code.
3. Với `return ... or ...`: nếu pseudocode dùng **short-circuit**, phải giữ short-circuit.

## Bước 4 — Viết lại pseudocode theo chuẩn (nếu tạo mới)

1. Tên hàm **VIẾT HOA**; biến **viết thường in nghiêng**.
2. Khai báo `static` khi cần lưu trạng thái giữa các lần gọi.
3. Mảng **bắt đầu từ 1**.
4. Dùng **thụt lề** cho phạm vi.
5. Thêm comment `//` cho các bước chính.

## Bước 5 — Kiểm thử tương đương

1. Chạy cả hai (bản dịch và một cài đặt tham khảo) trên cùng input nhỏ.
2. So sánh **toàn bộ** output trung gian nếu có thể.
3. Kiểm tra các trường hợp biên: mảng rỗng, chỉ số 1, trạng thái lưu giữa các lần gọi.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | `static` **không phải** biến global | App. B.2 |
| 2 | Mảng bắt đầu **từ 1** trong pseudocode sách | App. B.2 |
| 3 | Thụt lề **mang ngữ nghĩa** | App. B.2 |
| 4 | Tên hàm VIẾT HOA, tên biến viết thường | App. B.2 |
| 5 | Biến có thể chứa **hàm** | App. B.2 |
| 6 | Khi đọc sách khác, kiểm tra ký pháp BNF khác (`⟨⟩`, `'word'`, `::=`) | App. B.1 |
| 7 | Không trộn chiến lược 0-based và 1-based trong cùng một bản dịch | thực hành |

# Ví dụ (input → output)

**Input (pseudocode AIMA):**
```text
function TREE-SEARCH(problem, strategy) returns a solution, or failure
    initialize the frontier using the initial state of problem
    loop do
        if the frontier is empty then return failure
        choose a leaf node and remove it from the frontier
        if the node contains a goal state then return the corresponding solution
        expand the chosen node, adding the resulting nodes to the frontier
```

**Output (Python, 0-based, giữ cấu trúc):**

```python
def tree_search(problem, strategy):
    """TREE-SEARCH theo AIMA App. B.2 (thụt lề mang ngữ nghĩa)."""
    frontier = strategy.initial(problem.initial_state)   # 0-based list
    while True:
        if strategy.is_empty(frontier):
            return None                                   # failure, không phải exception
        node = strategy.remove_leaf(frontier)
        if problem.is_goal(node.state):
            return problem.solution(node)
        strategy.add_all(frontier, problem.expand(node))
```

**Ví dụ `static`:** `static` trong `REFLEX-AGENT-WITH-STATE` lưu `state` giữa các lần gọi → trong Python dùng thuộc tính `self.state` của đối tượng agent (không dùng biến module-level).

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Dịch `static` thành biến global | Dùng thuộc tính đối tượng/closure |
| 2 | Quên trừ 1 khi chuyển mảng 1-based sang Python | Chọn một chiến lược thống nhất |
| 3 | Trộn 0-based và 1-based | Kiểm tra toàn bộ file |
| 4 | Làm phẳng thụt lề khi copy | Giữ khối lệnh |
| 5 | Bỏ short-circuit ở `return ... or ...` | Giữ nguyên |
| 6 | Đoán khi mã giả không rõ | Tra `aima.cs.berkeley.edu` |
| 7 | Giữ ký hiệu `←`, `∧` trong code | Chuyển sang toán tử ngôn ngữ |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mọi biến `static` được xử lý đúng ngữ nghĩa (sống ngoài lần gọi, chỉ truy cập trong hàm).
- [ ] Một chiến lược chỉ số mảng được chọn và **áp nhất quán**.
- [ ] Khối lệnh giữ đúng cấu trúc.
- [ ] Short-circuit được giữ nếu pseudocode dùng.
- [ ] Kết quả khớp cài đặt tham khảo trên ≥ 3 input nhỏ.
- [ ] Không có ký hiệu toán còn sót trong code.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/29_appendix_b_notation.md`](../../knowledge_base/topics/29_appendix_b_notation.md) — 5 quy ước + BNF
- [`../../knowledge_base/topics/02_intelligent_agents.md`](../../knowledge_base/topics/02_intelligent_agents.md) — agent program dùng `static` cho memory
- [`../../knowledge_base/topics/28_appendix_a_math.md`](../../knowledge_base/topics/28_appendix_a_math.md) — $O()$ notation

# Nguồn gốc (Provenance)

- AIMA 2nd ed., Appendix B.1–B.2 (PDF 1013–1014).
