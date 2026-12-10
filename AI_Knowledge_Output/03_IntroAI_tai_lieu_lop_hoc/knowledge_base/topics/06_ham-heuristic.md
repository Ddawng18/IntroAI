---
source: 04_HeuristicFunction.pdf (17 trang PDF), tài liệu tự học — HÀM HEURISTIC (CSC14003 · Cơ sở Trí tuệ nhân tạo)
topics: [heuristic, admissible, consistent, domination, dominance, 8-puzzle, Manhattan, effective branching factor, relaxed problem, composite heuristic, pattern database, learning heuristics]
last_processed: 2026-12-09
---

# 06 — Hàm Heuristic

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa | HÀM HEURISTIC — Phần tự học |
| 2 | Mục tiêu | 4 mục tiêu học tập |
| 3 | Heuristic là gì? | $h(n)$ = ước lượng chi phí còn lại |
| 4 | Admissible và Consistent | $h(n)\le h^*(n)$; $h(n)\le c(n,a,n')+h(n')$ |
| 5 | 8-puzzle: bài toán gốc | Trạng thái ban đầu và đích |
| 6 | Heuristic $h_1$: số ô sai vị trí | $h_1 = 8$ |
| 7 | Heuristic $h_2$: Manhattan distance | Công thức và ví dụ $d_1=3$, $d_2=1$, $d_3=2$ |
| 8 | Vì sao $h_2$ thường tốt hơn $h_1$? | $h_2 \ge h_1$; cùng admissible |
| 9 | Dominance | $h_1$ dominate $h_2$ nếu $h_1 \le h_2 \le h^*$ |
| 10 | Effective Branching Factor | $N = 1 + b^* + b^{*2} + \dots + b^{*d}$ |
| 11 | Bài toán nới lỏng (Relaxed Problem) | $C^*_{relaxed} \le C^*_{original}$ |
| 12 | Nới lỏng cho 8-puzzle | Bỏ điều kiện ô trống → Manhattan; bỏ liền kề → Hamming |
| 13 | Composite heuristic | $h = F(h_1,\dots,h_k)$; cảnh báo max vs sum |
| 14 | Pattern Database (PDB) | Bảng tra cứu chi phí tối ưu của bài toán rút gọn |
| 15 | Đánh đổi tiền xử lý và truy vấn | PDB lớn → tốn thời gian/bộ nhớ |
| 16 | Learning Heuristics | Học $h(n)\approx h^*(n)$; không đảm bảo admissible |
| 17 | Heuristic phụ thuộc bài toán | 3 ví dụ: tìm đường, 8-puzzle, lập lịch |

## Tóm tắt (Summary)

Tài liệu tự học này đi sâu vào **hàm heuristic** $h(n)$ — ước lượng chi phí còn lại từ trạng thái $n$ tới đích. Nội dung gồm: định nghĩa; hai tính chất quyết định **admissible** ($h(n)\le h^*(n)$) và **consistent** ($h(n)\le c(n,a,n')+h'(n')$); hai heuristic cổ điển cho 8-puzzle ($h_1$ = số ô sai vị trí, $h_2$ = Manhattan distance) kèm tính toán cụ thể; khái niệm **dominance**; chỉ số **effective branching factor** $b^*$; cách sinh heuristic từ **bài toán nới lỏng**, **composite heuristic**, **pattern database**; và **learning heuristics** (học từ dữ liệu, không đảm bảo admissible).

## Nội dung chi tiết (Detailed content)

### 6.1 Mục tiêu (trang 2)

1. "Tính **chính xác $h_1$, $h_2$** cho 8-puzzle."
2. "Phân biệt **admissibility, consistency** và **dominance**."
3. "Giải thích heuristic từ **bài toán nới lỏng**, **bài toán con**, **pattern database**."
4. "Biết **phân tích lợi ích tìm kiếm** so với **chi phí tính heuristic**."

### 6.2 Heuristic là gì? (trang 3)

- "Là một hàm **ước lượng mức độ 'gần đích'** của một trạng thái trong bài toán tìm kiếm."
- "Thường ký hiệu là $h(n)$: **ước lượng chi phí còn lại từ $n$ tới đích**."
- "Trong A\*: $g(n)$ là **chi phí đã trả**, $f(n)$ **kết hợp $g$ và $h$**."

**Ba ký hiệu:**

| Ký hiệu | Ý nghĩa |
|---|---|
| $g(n)$ | "**đã đi bao nhiêu**" |
| $h(n)$ | "**ước lượng còn bao nhiêu**" |
| $f(n)$ | "**ước lượng tổng hành trình**" |

**Lợi ích:** "**Ước lượng tốt giúp giảm số trạng thái phải mở rộng**."

### 6.3 Admissible và Consistent (trang 4)

| Tính chất | Định nghĩa hình thức | Diễn giải của slide |
|---|---|---|
| **Admissible** | "$h(n) \le h^*(n)$", với $h^*(n)$ là **chi phí tối ưu thật sự** từ $n$ đến Goal | "Heuristic **không được đoán cao hơn** chi phí tối ưu thật sự." |
| **Consistent** (còn gọi **monotonicity**) | "$h(n) \le c(n,a,n') + h(n')$" với **mọi cạnh** trong đồ thị | "Ước lượng từ $n$ đến đích **không được lớn hơn** chi phí đi **một bước** tới $n'$ **cộng với** ước lượng từ $n'$ đến đích." |

> **Quan hệ:** consistent **mạnh hơn** admissible — nếu $h$ consistent và $h(goal)=0$ thì $h$ admissible. (Điều này được nêu ở chương 3; tài liệu này chỉ định nghĩa, không phát biểu quan hệ.)

### 6.4 8-puzzle: bài toán gốc (trang 5)

**Trạng thái ban đầu:**

| 7 | 2 | 4 |
|---|---|---|
| 5 | *(trống)* | 6 |
| 8 | 3 | 1 |

**Trạng thái đích:**

| 1 | 2 | *(trống)* |
|---|---|---|
| 3 | 4 | 5 |
| 6 | 7 | 8 |

> **Lưu ý về bản trích xuất:** trạng thái đích in ra thành 2 hàng không đủ 9 ô (`1 2` / `3 4 5` / `6 7 8`). Suy ra ô trống ở vị trí **(1,3)** — hàng 1, cột 3. `[KHÔNG RÕ: bản trích xuất làm mất một ô của trạng thái đích; vị trí ô trống được suy ra từ việc đếm 8 số 1..8]`

### 6.5 Heuristic $h_1$: số ô sai vị trí (trang 6)

- "Đếm các **quân số từ 1 đến 8 chưa đứng tại vị trí đích**."
- "**Mỗi hành động di chuyển tối đa một ô số về đúng vị trí**."
- "Do đó **$h_1$ không vượt số nước đi còn lại tối ưu**." → $h_1$ **admissible**.

**Giá trị trên ví dụ:** $\mathbf{h_1 = 8}$.

> Kiểm tra: trạng thái ban đầu có 7,2,4,5,6,8,3,1 — **không ô nào** ở đúng vị trí đích (1 ở (3,3), 2 ở (1,2), 3 ở (3,2), 4 ở (1,3), 5 ở (2,1), 6 ở (2,3), 7 ở (1,1), 8 ở (3,1)). Vậy 8 ô sai → $h_1 = 8$ ✔.

### 6.6 Heuristic $h_2$: Manhattan distance (trang 7)

**Định nghĩa:** "Manhattan Distance đo khoảng cách giữa hai điểm bằng **tổng số bước cần đi theo các trục ngang và dọc**."

**Công thức:** với $A(x_1,x_2)$ và $B(y_1,y_2)$: $d_{Manhattan}(A,B) = |x_1 - x_2| + |y_1 - y_2|$.

**Tính cho 8-puzzle:** gọi $d_i$ là khoảng cách Manhattan của ô thứ $i$.

| Ô | Vị trí hiện tại | Vị trí đích | $d_i$ |
|---|---|---|---|
| 1 | $(3,3)$ | $(1,2)$ | $|3-1| + |3-2| = \mathbf{3}$ |
| 2 | $(1,2)$ | $(1,2)$ | $|1-1| + |2-3| = \mathbf{1}$ `[KHÔNG RÕ: slide ghi $d_2 = |1-1|+|2-3| = 1$ nhưng nếu vị trí đích của ô 2 là (1,2) thì $d_2$ phải bằng 0; có thể vị trí hiện tại của ô 2 không phải (1,2)]` |
| 3 | $(3,2)$ | $(2,1)$ | $|3-2| + |2-1| = \mathbf{2}$ |

**Công thức tổng:** $h(n) = \sum_{i=1}^{8} (|r_i - r^*_i| + |c_i - c^*_i|) = \sum_{i=1}^{8} d_i$

Trong đó: $r_i, c_i$ = **hàng và cột hiện tại** của ô $i$; $r^*_i, c^*_i$ = **hàng và cột đích** của ô $i$.

`[KHÔNG RÕ: bản trích xuất của trang 5 và 7 làm mất cấu trúc lưới 3×3 nên không xác định chắc chắn được toạ độ hiện tại của từng ô; các giá trị $d_1=3$, $d_2=1$, $d_3=2$ là nguyên văn từ slide]`

### 6.7 Vì sao $h_2$ thường được dùng hơn $h_1$? (trang 8)

1. "**Mỗi ô số sai vị trí đóng góp ít nhất 1 vào Manhattan**."
2. "Do đó $\mathbf{h_2(n) \ge h_1(n)}$ với **mọi trạng thái $n$**."
3. "**Cả hai admissible** nhưng **$h_2$ thường giúp A\* ít mở rộng hơn**."

### 6.8 Dominance (trang 9)

- "Trong heuristic search, **dominance** dùng để **so sánh hai hàm heuristic** xem hàm nào cung cấp **nhiều thông tin hơn** cho thuật toán tìm kiếm."
- "Giả sử có hai heuristic $h_1(n)$, $h_2(n)$: ta nói **$h_1$ dominate $h_2$** nếu với **mọi trạng thái $n$**: $\mathbf{h_1(n) \le h_2(n) \le h^*(n)}$."

**Lưu ý:**
- "Heuristic **dominating** thường giúp A\* **mở rộng ít trạng thái hơn**."
- "**Heuristic càng lớn càng tốt** nếu **không vượt quá chi phí tối ưu thật**."

> **Cẩn thận về chiều bất đẳng thức:** slide viết $h_1 \le h_2 \le h^*$ và gọi "$h_1$ dominate $h_2$". Theo nghĩa thông thường của "dominate" trong tài liệu heuristic (AIMA), $h_2$ dominate $h_1$ khi $h_2 \ge h_1$. Slide này dùng **chiều ngược lại**. KB giữ **nguyên văn** và cảnh báo — xem `_analysis_notes.md`.

### 6.9 Effective Branching Factor ($b^*$) (trang 10)

**Định nghĩa:** "EBF (**hệ số phân nhánh hiệu dụng**) là một chỉ số dùng để **đánh giá hiệu quả thực tế** của một thuật toán tìm kiếm hoặc một heuristic."

**Ý tưởng:** "thay vì tính **mỗi trạng thái thực tế có bao nhiêu trạng thái con**, ta tính **trung bình mỗi nút phải sinh ra bao nhiêu nút con** để tạo ra **số nút mà thuật toán thực tế đã phải duyệt**."

**Công thức:** "Nếu lời giải nằm ở **độ sâu $d$** và thuật toán đã xét **tổng cộng $N$ nút** thì $b^*$ xấp xỉ bởi:"

$$N = 1 + b^* + b^{*2} + \dots + b^{*d}$$

→ "thuật toán hoạt động **tương đương** với việc tìm kiếm trên một **cây đều** mà **mỗi node có trung bình khoảng $N$ node con**."

> **Lỗi trong nguồn:** câu cuối nói "mỗi node có trung bình khoảng $N$ node con" — đúng ra phải là "$b^*$ node con". $N$ là **tổng số nút**, không phải số con mỗi node. `[KHÔNG RÕ: nguồn viết "N node con" nhưng theo công thức phải là b* node con]`

### 6.10 Bài toán nới lỏng (Relaxed Problem) (trang 11)

- "**Bài toán nới lỏng** là bài toán được tạo ra từ bài toán gốc bằng cách **loại bỏ một hoặc nhiều ràng buộc** đối với **trạng thái hoặc hành động**."
- "**Chi phí của lời giải tối ưu trong bài toán nới lỏng** có thể được sử dụng **làm giá trị heuristic** cho bài toán gốc."

**Lập luận:** "Nếu bài toán gốc là $P$ → tạo bài toán nới lỏng $P'$ bằng cách **bỏ bớt ràng buộc**. Khi đó, **chi phí tối ưu của bài toán nới lỏng thường nhỏ hơn hoặc bằng** chi phí tối ưu của bài toán gốc:"

$$\mathbf{C^*_{relaxed}(n) \le C^*_{original}(n)}$$

"Ta có thể đặt $\mathbf{h(n) = C^*_{relaxed}(n)}$ → $h(n)$ là **admissible**."

### 6.11 Nới lỏng cho 8-puzzle (trang 12)

| Bỏ ràng buộc | Heuristic thu được |
|---|---|
| "**Luật gốc**: một quân chỉ di chuyển **sang ô kề ngang/dọc** và **ô đó phải trống**." | (luật đầy đủ) |
| "**Bỏ điều kiện ô trống**" | **khoảng cách Manhattan ($h_2$)** |
| "**Bỏ điều kiện liền kề**" | **số ô sai vị trí ($h_1$)** |

> Đây là **lời giải thích gốc rễ** cho hai heuristic: cả hai đều là chi phí tối ưu của một **bài toán nới lỏng** → tự động **admissible**.

### 6.12 Composite heuristic (trang 13)

- "Là heuristic được tạo ra bằng cách **kết hợp nhiều heuristic** khác nhau để **tận dụng thông tin** của từng heuristic và tạo ra một **ước lượng tốt hơn**."
- "Giả sử có $h_1(n), h_2(n), \dots, h_k(n)$ thì composite heuristic có dạng tổng quát: $\mathbf{h(n) = F(h_1(n), h_2(n), \dots, h_k(n))}$", trong đó $F$ là một **phép kết hợp** nào đó (**sum / max / average** …).
- "Nếu **cả hai heuristic ban đầu admissible** thì composite heuristic này **thường tốt hơn hoặc ít nhất không tệ hơn** từng heuristic riêng lẻ trong A\*."

**Lưu ý:**
- "Nếu **tất cả thành phần consistent** thì **hàm max vẫn consistent**."
- "**Không cộng tuỳ tiện** các heuristic vì **có thể không admissible**."

### 6.13 Pattern Database (PDB) (trang 14)

- "Là một kỹ thuật tạo heuristic bằng cách **giải trước một phiên bản rút gọn** của bài toán và **lưu sẵn chi phí tối ưu** trong một **bảng tra cứu**."
- "Khi A\* gặp một trạng thái mới, thay vì tính heuristic phức tạp từ đầu, nó chỉ cần **biến trạng thái đó về dạng trừu tượng rồi tra bảng**."
- "PDB **thường admissible** vì **bài toán trừu tượng đã bỏ bớt thông tin hoặc ràng buộc**, nên **việc giải nó không khó hơn bài toán thật**."
- "**Điểm mạnh**: heuristic **thường mạnh hơn** các heuristic đơn giản."
- "**Điểm yếu**: **tốn bộ nhớ**."

**Kết luận:** "Pattern Database là một trong những **kỹ thuật heuristic mạnh nhất** cho các bài toán có **không gian trạng thái lớn** nhưng **cấu trúc đủ rõ để tiền xử lý**."

### 6.14 Đánh đổi tiền xử lý và truy vấn (trang 15)

1. "**PDB càng lớn** thì **thời gian dựng bảng** và **bộ nhớ** càng lớn."
2. "**Giá trị sử dụng cao** nếu cần **giải rất nhiều thể hiện cùng loại**."
3. "Cân nhắc **nén PDB** hoặc **chọn tập pattern nhỏ** nếu **tài nguyên hạn chế**."

### 6.15 Learning Heuristics (trang 16)

- "Là cách **học một hàm heuristic từ dữ liệu hoặc kinh nghiệm** giải bài toán thay vì **tự thiết kế heuristic bằng công thức** như Manhattan Distance hay Pattern Database."
- "Nghĩa là sử dụng **mô hình học máy** để **học cách dự đoán $h(n)$** sao cho $\mathbf{h(n) \approx h^*(n)}$, với $h^*(n)$ là **chi phí tối ưu thật sự** từ trạng thái $n$ đến Goal."
- "Đối với những bài toán phức tạp như: **lập kế hoạch cho robot, scheduling, game**, … thì việc **tự thiết kế một heuristic mạnh có thể rất khó** → cần Learning Heuristics."
- "**Tuy nhiên, heuristic mà mô hình dự đoán KHÔNG THỂ đảm bảo admissible**."

> Đây là **cảnh báo quan trọng nhất** của mục: dùng learned heuristic thì **mất bảo đảm tối ưu của A\***.

### 6.16 Heuristic phụ thuộc bài toán (trang 17)

| Bài toán | Heuristic |
|---|---|
| **Tìm đường** | "**Euclidean/Manhattan** là **cận dưới** khi **giả định hình học đúng**" |
| **8-puzzle** | "**Manhattan** và **PDB**" |
| **Lập lịch** | "**số xung đột** có thể dùng làm heuristic nhưng **không chắc admissible**" |

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số mục tiêu học tập | 4 | 2 |
| $h_1$ trên ví dụ 8-puzzle | **8** | 6 |
| $d_1$ (ô 1) | 3 | 7 |
| $d_2$ (ô 2) | 1 | 7 |
| $d_3$ (ô 3) | 2 | 7 |
| Số ô dùng trong tổng Manhattan | 8 (không tính ô trống) | 7 |
| Công thức EBF | $N = 1 + b^* + \dots + b^{*d}$ | 10 |
| Quan hệ chi phí nới lỏng | $C^*_{relaxed} \le C^*_{original}$ | 11 |
| Số heuristic cho 8-puzzle | 2 ($h_1$, $h_2$) | 12 |
| Số loại phép kết hợp composite | 3 (sum/max/average) | 13 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Admissible ≠ consistent.** Consistent mạnh hơn; tài liệu này định nghĩa riêng hai tính chất.
2. **Không cộng tuỳ tiện heuristic** khi làm composite heuristic — tổng của hai admissible **có thể không admissible** (ví dụ $h_1 + h_2$ có thể vượt $h^*$).
3. **Hàm max giữ được consistency** nếu mọi thành phần consistent.
4. **Learned heuristic không đảm bảo admissible** → A\* mất bảo đảm tối ưu.
5. **Số xung đột trong lập lịch có thể không admissible** — dùng làm heuristic vẫn được nhưng phải biết mất bảo đảm.
6. **PDB tốn bộ nhớ** — cần cân nhắc nén hoặc chọn pattern nhỏ.
7. **Chiều "dominate" của slide ngược với quy ước phổ biến** — xem §6.8 và `_analysis_notes.md`.
8. **Câu "mỗi node có trung bình khoảng $N$ node con" trong định nghĩa EBF là lỗi** — phải là $b^*$ node con.
9. **Bản trích xuất làm mất cấu trúc lưới 3×3** ở trang 5–7 → toạ độ từng ô cần đối chiếu bản gốc.

## Nguồn gốc (Provenance)

- `04_HeuristicFunction.pdf` — 17 trang PDF; nội dung trang 1–17. Trích xuất tại [`raw/pdf/04_heuristicfunction.md`](../raw/pdf/04_heuristicfunction.md).
- Dòng nhận dạng: `HÀM HEURISTIC` — `Phần tự học`.
- Đây là tài liệu **tự học**, không phải slide bài giảng trực tiếp (không có số trang in kiểu slide).

## Chủ đề liên quan (Related)

- [03 — Chiến lược tìm kiếm toàn cục (A\*, admissible, consistent)](03_chien-luoc-tim-kiem-toan-cuc.md)
- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
- [07 — Minimax và Alpha-Beta](07_minimax-alpha-beta.md)
