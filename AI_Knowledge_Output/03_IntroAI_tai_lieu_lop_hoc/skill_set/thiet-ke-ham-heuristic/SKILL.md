---
name: thiet-ke-ham-heuristic
description: Thiết kế, kiểm chứng và so sánh hàm heuristic h(n) cho tìm kiếm A* — bao gồm kiểm tra admissible/consistent/dominance, sinh heuristic từ bài toán nới lỏng, pattern database, và đánh giá bằng effective branching factor. Kích hoạt khi A* chạy quá chậm, khi cần chứng minh tính tối ưu, hoặc khi phải chọn giữa nhiều heuristic.
---

# Mục tiêu (Objective)

Tạo ra một hàm $h(n)$ **có thể chứng minh admissible** (hoặc ghi rõ là không), **mạnh hơn** heuristic hiện có, và **đo được cải thiện** bằng effective branching factor.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- A\* đã đúng nhưng mở rộng quá nhiều node.
- Cần chứng minh A\* tối ưu (phải có $h$ admissible).
- Cần chọn giữa hai heuristic (dùng dominance).

**KHÔNG dùng khi:**
- Chưa có A\* chạy đúng → cài A\* trước.
- Vấn đề là bộ nhớ → dùng IDA\*/memory-bounded, không phải heuristic.
- Không có heuristic nào khả dụng → dùng UCS.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Không gian trạng thái + chi phí bước | ✔ | |
| 2 | Định nghĩa "khoảng cách tới đích" | ✔ | để xây $h$ |
| 3 | Một hoặc nhiều ứng viên $h$ | ✔ | từ trực giác, nới lỏng, PDB |
| 4 | Bộ dữ liệu test có $h^*$ hoặc nghiệm tối ưu | ✖ | để kiểm admissible |
| 5 | Đơn vị của chi phí | ✔ | $h$ phải cùng đơn vị |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác định đơn vị và mục tiêu tối ưu

1. Chi phí A\* tối ưu là gì? (km, phút, số bước…)
2. $h$ **phải cùng đơn vị** với chi phí.
   - Nguồn: "**Heuristic phải cùng đơn vị với chi phí mà A\* tối ưu**" (03, tr.26). Ví dụ: nếu mục tiêu là **thời gian** thì đường chim bay **không** dùng trực tiếp được — phải là **cận dưới thời gian**.

## Bước 2 — Sinh ứng viên heuristic

Chọn một hoặc nhiều cách sau:

| Cách | Mô tả (nguồn) |
|---|---|
| **Cận dưới hình học** | "Euclidean/Manhattan là **cận dưới** khi giả định hình học đúng" |
| **Bài toán nới lỏng** | "Bỏ một số ràng buộc để giải bài **dễ hơn**; **chi phí tối ưu bài đơn giản là cận dưới**" |
| **Đếm vi phạm** | Ví dụ 8-puzzle: $h_1$ = số ô sai vị trí |
| **Tổng khoảng cách** | Ví dụ 8-puzzle: $h_2$ = Manhattan |
| **Pattern Database** | "Giải trước một **phiên bản rút gọn**, lưu **chi phí tối ưu** vào bảng tra cứu" |
| **Composite** | $h = F(h_1,\dots,h_k)$ với $F \in \{\text{sum, max, average}\}$ |
| **Learning** | Học $h(n)\approx h^*(n)$ — **không đảm bảo admissible** |

**Hai ví dụ nới lỏng cho 8-puzzle (nguồn):**

| Bỏ ràng buộc | Heuristic |
|---|---|
| "Bỏ điều kiện **ô trống**" | Manhattan ($h_2$) |
| "Bỏ điều kiện **liền kề**" | số ô sai vị trí ($h_1$) |

## Bước 3 — Kiểm tra admissible

1. Với mọi trạng thái: $h(n) \le h^*(n)$.
2. **Nếu biết $h^*$** → lập bảng kiểm (xem ví dụ nguồn 04HS, tr.35: $h^*(A)=7,h^*(B)=4,h^*(C)=1$; $h_1$ admissible, $h_2$ không vì $h_2(A)=9>7$).
3. **Nếu không biết $h^*$** → chứng minh bằng lập luận:
   - "$h$ không bao giờ **lớn hơn** chi phí tối ưu" (định nghĩa).
   - Nếu sinh từ **bài toán nới lỏng** → tự động admissible vì $C^*_{relaxed} \le C^*_{original}$.
   - Nếu $h=0$ mọi nơi → admissible nhưng A\* thành UCS.
4. Ghi rõ: nếu **không chứng minh được** → **mất bảo đảm tối ưu**.

## Bước 4 — Kiểm tra consistent (nếu dùng graph search)

1. Với **mọi cạnh** $n \to n'$: $h(n) \le c(n,n') + h(n')$.
2. Cộng với $h(goal)=0$ → consistency **suy ra** admissibility.
3. "**Một vi phạm là đủ** kết luận heuristic **không consistent**."
4. Nếu consistent: "khi **pop state lần đầu**, $g$ của state là **tối ưu**" → không cần mở rộng lại.

**Ví dụ nguồn (03, tr.37):** cạnh $A\to B$ chi phí 3, $h(A)=8$, $h(B)=4$ → $8 \le 3+4=7$ **sai** → không consistent. Sửa $h(A)=7$ → đúng với cạnh này, **vẫn phải kiểm tra mọi cạnh còn lại**.

## Bước 5 — So sánh bằng dominance

1. Nếu $h_1$ và $h_2$ cùng admissible, so sánh: heuristic **lớn hơn** (không vượt $h^*$) cho **nhiều thông tin hơn** → A\* mở rộng ít hơn.
2. **Cảnh báo:** slide 04HS tr.9 định nghĩa "$h_1$ dominate $h_2$ nếu $h_1 \le h_2 \le h^*$" — **ngược quy ước phổ biến** và mâu thuẫn với câu "heuristic càng lớn càng tốt" cùng trang. Khi báo cáo, dùng ngôn ngữ **"$h$ lớn hơn nhưng vẫn $\le h^*$"** để tránh nhập nhằng.
3. Ví dụ nguồn: $h_2(n) \ge h_1(n)$ với mọi $n$ (vì mỗi ô sai đóng góp ít nhất 1 vào Manhattan) → $h_2$ mạnh hơn.

## Bước 6 — Đo cải thiện bằng effective branching factor

1. Chạy A\* trên bộ test, ghi **số node đã xét $N$** và **độ sâu nghiệm $d$**.
2. Giải $N = 1 + b^* + b^{*2} + \dots + b^{*d}$ để tìm $b^*$.
3. So sánh $b^*$ giữa các heuristic. **$b^*$ nhỏ hơn = tốt hơn.**

> Lưu ý: nguồn có **lỗi** ở câu "mỗi node có trung bình khoảng $N$ node con" (04HS, tr.10) — đúng phải là $b^*$ node con.

## Bước 7 — Cân nhắc chi phí tính $h$

1. Đo **thời gian tính $h$** trên mỗi node.
2. So sánh: (số node giảm) × (chi phí mỗi node tăng) — nếu tổng thời gian **tăng** thì heuristic mạnh hơn **không có lợi**.
3. Nguồn: "**Heuristic phức tạp quá có thể làm mất lợi ích về thời gian**."

## Bước 8 — Xuất báo cáo

| Trường | Nội dung |
|---|---|
| $h$ đề xuất | công thức + cách tính |
| Nguồn gốc $h$ | nới lỏng / hình học / PDB / composite / learned |
| Admissible? | có/không/chưa chứng minh + lý do |
| Consistent? | có/không + bằng chứng |
| So với baseline | $b^*$ và số node |
| Chi phí tính | ms/node |
| Rủi ro | mất tối ưu nếu learned/không admissible |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | $h$ phải **cùng đơn vị** với chi phí | 03, tr.26 |
| 2 | Admissible: $h(n) \le h^*(n)$ | 03, tr.34 |
| 3 | Consistent: $h(n) \le c(n,n')+h(n')$ với **mọi** cạnh | 03, tr.36 |
| 4 | Một vi phạm đủ để kết luận không consistent | 03, tr.37 |
| 5 | **Không cộng tuỳ tiện** heuristic — có thể mất admissible | 04HS, tr.13 |
| 6 | Hàm **max** giữ consistency nếu mọi thành phần consistent | 04HS, tr.13 |
| 7 | Learned heuristic **không** đảm bảo admissible | 04HS, tr.16 |
| 8 | Số xung đột trong lập lịch **có thể không admissible** | 04HS, tr.17 |
| 9 | PDB tốn bộ nhớ — cân nhắc nén | 04HS, tr.14–15 |

# Ví dụ (input → output)

**Input:** 8-puzzle, chi phí = số lần di chuyển. Đang dùng $h_1$ (số ô sai), muốn nhanh hơn.

**Output:**

| Trường | Nội dung |
|---|---|
| $h$ đề xuất | $h_2(n) = \sum_{i=1}^{8} (|r_i - r_i^*| + |c_i - c_i^*|)$ — Manhattan |
| Nguồn gốc | **nới lỏng**: bỏ điều kiện ô trống |
| Admissible? | **có** — vì "mỗi ô số sai vị trí đóng góp ít nhất 1 vào Manhattan" ⇒ $h_1 \le h_2$, và $h_2$ là chi phí tối ưu của bài nới lỏng |
| Consistent? | **có** — mỗi bước di chuyển thay đổi Manhattan tối đa 1, chi phí bước = 1 |
| So với baseline | $h_2 \ge h_1$ ⇒ A\* mở rộng ít hơn (đo $b^*$ để định lượng) |
| Chi phí tính | $O(8)$ mỗi node — không đáng kể |
| Rủi ro | không |

**Ví dụ 2 (kiểm admissible bằng bảng):** biết $h^*(A)=7, h^*(B)=4, h^*(C)=1$.
- $h_1$: $A=5, B=4, C=0$ → không vượt $h^*$ ở đâu → **admissible**.
- $h_2$: $A=9, B=3, C=1$ → $9 > 7$ tại $A$ → **không admissible** (dù có thể may mắn tìm nghiệm tốt).

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Kiểm admissible trên vài mẫu | Phải kiểm **mọi** trạng thái hoặc chứng minh |
| 2 | Dùng đường chim bay (km) cho bài tối ưu thời gian | Đổi sang cận dưới thời gian |
| 3 | Cộng hai admissible heuristic | Có thể vượt $h^*$ → mất admissible |
| 4 | Nhầm admissible với consistent | Consistent mạnh hơn |
| 5 | Chỉ kiểm một cạnh khi kiểm consistency | Phải kiểm **mọi** cạnh + $h(goal)=0$ |
| 6 | Dùng learned heuristic mà tuyên bố tối ưu | Bỏ tuyên bố hoặc dùng $h$ admissible |
| 7 | Đánh giá bằng thời gian mà không tách chi phí tính $h$ | Đo riêng |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Công thức $h$ rõ ràng, cùng đơn vị với chi phí.
- [ ] Có kết luận **admissible** kèm **lý do** (bảng kiểm hoặc chứng minh nới lỏng).
- [ ] Có kết luận **consistent** kèm kiểm tra **mọi** cạnh (hoặc ghi rõ chưa kiểm).
- [ ] Có số liệu so sánh ($b^*$ hoặc số node) với baseline.
- [ ] Có đo chi phí tính $h$.
- [ ] Nếu $h$ không admissible → **không** tuyên bố tối ưu.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/06_ham-heuristic.md`](../../knowledge_base/topics/06_ham-heuristic.md)
- [`../knowledge_base/topics/03_chien-luoc-tim-kiem-toan-cuc.md`](../../knowledge_base/topics/03_chien-luoc-tim-kiem-toan-cuc.md) — §3.31–3.40
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — admissible, consistent, dominance, EBF, PDB

# Nguồn gốc (Provenance)

- `04_HeuristicFunction.pdf` tr.3–17; `03_Chien_luoc_tim_kiem_toan_cuc.pdf` tr.26, 34–41.
