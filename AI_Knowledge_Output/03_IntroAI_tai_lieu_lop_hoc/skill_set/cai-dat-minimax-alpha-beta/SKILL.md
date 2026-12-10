---
name: cai-dat-minimax-alpha-beta
description: Mô hình hoá một trò chơi hai người tổng bằng không và cài đặt Minimax + cắt tỉa Alpha-Beta (có depth limit, EVAL, move ordering, quiescence), hoặc chuyển sang Expectimax nếu có yếu tố ngẫu nhiên. Kích hoạt khi cần xây AI cho trò chơi đối kháng, khi cần giải thích vì sao AI chọn nước đi đó, hoặc khi Alpha-Beta không cắt được nhánh.
---

# Mục tiêu (Objective)

Từ luật chơi, tạo ra một AI chơi game **đúng nguyên lý Minimax**, có **Alpha–Beta cắt tỉa an toàn**, xử lý được **giới hạn độ sâu** và **yếu tố ngẫu nhiên**, kèm kiểm thử.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Trò chơi **hai người**, **đối kháng**, **luân phiên lượt**.
- Cần AI chơi ở mức hợp lý trong ngân sách thời gian.
- Cần **giải thích** nước đi (giá trị minimax, nhánh bị tỉa).

**KHÔNG dùng khi:**
- Trò chơi có **thông tin không đầy đủ** (poker) → cần mô hình niềm tin, ngoài phạm vi nguồn.
- Trò chơi **nhiều người** (general-sum) → Minimax hai người không áp dụng trực tiếp.
- Có yếu tố ngẫu nhiên → dùng **Expectimax** (vẫn trong skill này, bước 8).
- Bài toán không phải trò chơi → dùng skill tìm kiếm.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Trạng thái ban đầu $S_0$ | ✔ | |
| 2 | $TO\text{-}MOVE(s)$ — ai đi | ✔ | |
| 3 | $ACTIONS(s)$ — nước hợp lệ | ✔ | |
| 4 | $RESULT(s,a)$ | ✔ | |
| 5 | $IS\text{-}TERMINAL(s)$ | ✔ | |
| 6 | $UTILITY(s,p)$ — điểm cuối | ✔ | phải **zero-sum** (hoặc quy về được) |
| 7 | Hàm đánh giá $EVAL(s)$ | ✔ nếu cắt độ sâu | **khác** UTILITY |
| 8 | Ngân sách thời gian / độ sâu $d_{limit}$ | ✔ | |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác nhận giả định

Kiểm tra **5 điều kiện** để Minimax có bảo đảm (nguồn MM, tr.12):

- [ ] Hai người chơi **đối kháng**
- [ ] **Luân phiên lượt**
- [ ] **Deterministic** (một hành động → đúng một trạng thái)
- [ ] **Perfect information** (thấy toàn bộ trạng thái)
- [ ] Giả định **cả hai chơi tối ưu**

Nếu thiếu điều kiện nào → ghi rõ **mất bảo đảm** và chọn biến thể phù hợp (Expectimax cho ngẫu nhiên).

## Bước 2 — Xác nhận zero-sum

Kiểm tra: $UTILITY(s, MIN) = -UTILITY(s, MAX)$. Nếu không → Minimax chuẩn không áp dụng trực tiếp.

## Bước 3 — Cài Minimax

```text
function MINIMAX(s):
    if IS-TERMINAL(s): return UTILITY(s)
    if TO-MOVE(s) == MAX:
        return max over a in ACTIONS(s) of MINIMAX(RESULT(s,a))
    else:
        return min over a in ACTIONS(s) of MINIMAX(RESULT(s,a))
```

- "Giá trị được **truyền ngược từ lá lên gốc**."
- "MAX giả định MIN luôn chọn phương án **tệ nhất** cho MAX."

## Bước 4 — Thêm Alpha–Beta

```text
function ALPHA-BETA(s, alpha, beta):
    if IS-TERMINAL(s): return UTILITY(s)
    if TO-MOVE(s) == MAX:
        v = -infinity
        for a in ACTIONS(s):
            v = max(v, ALPHA-BETA(RESULT(s,a), alpha, beta))
            if v >= beta: return v          // BETA CUTOFF tại MAX
            alpha = max(alpha, v)
        return v
    else:
        v = +infinity
        for a in ACTIONS(s):
            v = min(v, ALPHA-BETA(RESULT(s,a), alpha, beta))
            if v <= alpha: return v         // ALPHA CUTOFF tại MIN
            beta = min(beta, v)
        return v
```

**Cập nhật $\alpha/\beta$:**
- $\alpha$ = "giá trị tốt nhất MAX đã bảo đảm được đến hiện tại (**cận dưới**)".
- $\beta$ = "giá trị tốt nhất MIN đã bảo đảm được (**cận trên**)".
- **Điều kiện tỉa: $\alpha \ge \beta$.**

> **Cảnh báo mâu thuẫn nguồn:** trang 16 nói $\alpha \ge \beta$; trang 17 lại kết luận "nếu $\alpha \le \beta$ → có thể tỉa". Điều kiện **đúng** là $\alpha \ge \beta$ — dùng theo trang 16.

**Hai loại cutoff:**
| Loại | Vị trí | Điều kiện |
|---|---|---|
| **Beta cutoff** | MAX node | $v \ge \beta$ |
| **Alpha cutoff** | MIN node | $v \le \alpha$ |

## Bước 5 — Thêm độ sâu giới hạn + EVAL

1. Khi hết ngân sách nhưng **chưa terminal**: `return EVAL(s)`.
2. **EVAL ≠ UTILITY**: EVAL là "điểm **xấp xỉ** của trạng thái **chưa kết thúc**".
3. **EVAL phải cùng "hướng"** với UTILITY (MAX muốn cao).

## Bước 6 — Move ordering

Xét nước đi **có vẻ tốt trước** để Alpha–Beta cắt sớm hơn. Sáu loại ưu tiên (MM, tr.18):

1. nước **bắt quân**
2. nước **chiếu**
3. nước **thắng từ lần search trước**
4. **heuristic move ordering**
5. **killer moves**
6. **history heuristic**

**Mục tiêu:** MAX xét nước có vẻ tốt trước; MIN xét nước có vẻ xấu cho MAX trước.

**Tác động:** thứ tự xấu → $O(b^d)$; thứ tự **lý tưởng** → khoảng $O(b^{d/2})$.

## Bước 7 — Giảm horizon effect

1. **Nhận diện:** nước xấu "**không biến mất**, chỉ **bị đẩy ra ngoài độ sâu đang tìm**".
2. **Quiescence Search:** mở rộng thêm vài nước ở trạng thái "**chưa ổn định**" hoặc "đang có biến động chiến thuật mạnh".
3. Ghi rõ: quiescence **giảm** nhưng **không loại bỏ** horizon effect.
4. Tuỳ chọn nâng cao: **singular extension** (tăng độ sâu cho nước nổi bật), **forward pruning** (loại nước không triển vọng — **có thể loại mất nước tốt**, cần kiểm định).

## Bước 8 — Nếu có yếu tố ngẫu nhiên: Expectimax

1. Thêm **nút CHANCE** cho biến cố ngẫu nhiên.
2. "Không thể dùng MIN cho biến cố ngẫu nhiên **không có ý chí đối kháng**."
3. Tại CHANCE node: lấy **giá trị kỳ vọng** $\sum p_i \cdot V_i$.
4. Tại MAX node: lấy **max**.
5. **Không áp $\alpha$–$\beta$ y hệt** cho CHANCE node — "một kết quả chưa xem có thể rất tốt/xấu và ảnh hưởng kỳ vọng".

## Bước 9 — Kiểm thử

| # | Test | Kỳ vọng |
|---|---|---|
| 1 | Cây nhỏ biết trước | giá trị minimax khớp tính tay |
| 2 | Alpha–Beta bật/tắt | **cùng** nước đi, **ít node hơn** |
| 3 | Thứ tự nước đi lý tưởng | số node ≈ $O(b^{d/2})$ |
| 4 | Trạng thái terminal | trả UTILITY, không gọi EVAL |
| 5 | Depth limit | trả EVAL, không treo |
| 6 | Chance node | kỳ vọng khớp tính tay |
| 7 | Trò chơi có nước thắng ngay | AI phải chọn nước thắng |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Minimax chỉ bảo đảm dưới **5 giả định** | MM, tr.12 |
| 2 | **Zero-sum** cần $U_{MIN} = -U_{MAX}$ | MM, tr.8 |
| 3 | Điều kiện tỉa **$\alpha \ge \beta$** | MM, tr.16 |
| 4 | Alpha–Beta **không đổi kết quả** | MM, tr.15 |
| 5 | **EVAL ≠ UTILITY** | MM, tr.20 |
| 6 | Không dùng MIN cho nút CHANCE | MM, tr.24 |
| 7 | Forward pruning **có thể loại mất nước tốt** | MM, tr.22 |
| 8 | Quiescence **không loại bỏ** horizon effect | MM, tr.21 |

# Ví dụ (input → output)

**Input:** Cây: MAX có 2 nhánh A, B. Nhánh A dẫn tới MIN với lá {3, 5}. Nhánh B dẫn tới MIN với lá {2, 9}.

**Output:**
- $\min(3,5) = 3$ → nhánh A = 3
- $\min(2,9) = 2$ → nhánh B = 2
- $\max(3,2) = 3$ → **MAX chọn A**

**Ví dụ Alpha–Beta:** sau khi xét xong nhánh A, $\alpha = 3$. Sang B, lá đầu tiên = 2 → $\beta = 2$. Vì $\alpha = 3 \ge \beta = 2$ → **tỉa phần còn lại của B** (không cần xét lá 9).

**Ví dụ Expectimax:** $V(A) = 0{,}5\cdot4 + 0{,}5\cdot8 = 6$; $V(B) = 0{,}5\cdot5 + 0{,}5\cdot10 = 7{,}5$ → **chọn B**.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Dùng Minimax cho trò chơi ngẫu nhiên | Chuyển Expectimax |
| 2 | Tỉa khi $\alpha < \beta$ | Điều kiện là $\alpha \ge \beta$ |
| 3 | Cập nhật $\alpha$ ở MIN node (và ngược lại) | $\alpha$ cập nhật ở MAX, $\beta$ ở MIN |
| 4 | Dùng UTILITY thay EVAL ở nút chưa kết thúc | Phải có EVAL |
| 5 | Đánh giá bằng EVAL nhưng EVAL ngược dấu | Kiểm tra hướng |
| 6 | Không có move ordering | Thêm để tận dụng $\alpha$–$\beta$ |
| 7 | Kết luận "AI yếu" khi thực ra là horizon effect | Thêm quiescence |
| 8 | So sánh hai AI với depth khác nhau | Cùng ngân sách node/thời gian |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Đã xác nhận 5 giả định và zero-sum.
- [ ] Minimax cho **cùng** nước đi với Alpha–Beta.
- [ ] Alpha–Beta **giảm số node** đo được.
- [ ] Có EVAL riêng, khác UTILITY.
- [ ] Có move ordering.
- [ ] Có xử lý horizon effect (quiescence) hoặc ghi rõ chưa.
- [ ] Nếu có ngẫu nhiên: dùng kỳ vọng ở CHANCE node.
- [ ] 7 test của bước 9 pass.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/07_minimax-alpha-beta.md`](../../knowledge_base/topics/07_minimax-alpha-beta.md)
- [`../knowledge_base/topics/06_ham-heuristic.md`](../../knowledge_base/topics/06_ham-heuristic.md) — EVAL như một heuristic
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — Minimax, alpha, beta, cutoff, expectimax

# Nguồn gốc (Provenance)

- `04_MiniMax-Alpha-Beta.pdf` tr.3–29.
