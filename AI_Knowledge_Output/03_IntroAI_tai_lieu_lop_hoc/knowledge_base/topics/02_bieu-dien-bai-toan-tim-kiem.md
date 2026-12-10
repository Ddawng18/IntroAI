---
source: 02_Bieu_dien_bai_toan_tim_kiem.pdf (31 trang PDF), bài giảng CSC14003 · Lecture 02-P1 · Search Formulation
topics: [biểu diễn bài toán, không gian trạng thái, sáu thành phần, cây tìm kiếm, frontier, reached, độ phức tạp, trừu tượng hóa]
last_processed: 2026-12-09
---

# 02 — Biểu diễn bài toán tìm kiếm (Search Formulation)

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa chương 2 | Problem formulation · Không gian trạng thái · Cây tìm kiếm · Frontier |
| 2 | PHẦN 2 — Tác tử giải quyết vấn đề | Từ tình huống thực tế sang mô hình máy tìm được lời giải |
| 3 | Bốn giai đoạn giải quyết bài toán | Xác định mục tiêu → biểu diễn → tìm kiếm → thực thi |
| 4 | Ví dụ: Arad → Bucharest | Mục tiêu, trạng thái, hành động, chi phí |
| 5 | Sáu thành phần của bài toán tìm kiếm | S, s₀, A(s), Result, Goal test, c(s,a,s′) |
| 6 | Mô hình đi đường ở Romania | Bảng ánh xạ 7 dòng |
| 7 | Đồ thị ví dụ: các tuyến đường rút gọn | A–Z–S–F–R–P–B với trọng số |
| 8 | Tính chi phí hai đường đi | 450 vs 418 (chênh 32) |
| 9 | Trạng thái và tính trừu tượng hóa | Chỉ giữ thông tin thiết yếu; chi tiết → không gian lớn |
| 10 | Ví dụ: robot và pin | state = (x,y,battery) |
| 11 | Bài toán chuẩn và bài toán thực tế | Toy/benchmark vs thực tế |
| 12 | PHẦN 2 — Các ví dụ mô hình hoá | 5 ví dụ |
| 13 | Vacuum world (2 ô) | 8 trạng thái; Left/Right/Suck |
| 14 | Vacuum world giải từng bước | (A,1,1) → (A,0,1) → (B,0,1) → (B,0,0), cost 3 |
| 15 | 8-puzzle: biểu diễn trạng thái | Trạng thái đầu và đích |
| 16 | 8-puzzle giải 2 bước | [1,2,3/4,0,6/7,5,8] → đích, path cost 2 |
| 17 | 8 quân hậu: hai kiểu biểu diễn | Incremental vs complete-state |
| 18 | Ví dụ 4-queens | Nghiệm [2,4,1,3] |
| 19 | Tháp Hà Nội | 2ⁿ − 1 lần di chuyển |
| 20 | PHẦN 2 — Từ đồ thị trạng thái đến thuật toán | Trang phân cách |
| 21 | State space graph ≠ Search tree | 4 khác biệt |
| 22 | Ví dụ: cùng trạng thái, nhiều đường đi | 2 node G: g=4 và g=6 |
| 23 | Thuật ngữ thuật toán tìm kiếm | Frontier/OPEN, Expanded, Reached, Parent/g(n)/depth |
| 24 | Ví dụ cập nhật frontier theo BFS | S→{A,B}, A→{C}, B→{D} |
| 25 | Best-first search: ý tưởng chung | Chọn node có f(n) nhỏ nhất |
| 26 | Frontier dùng cấu trúc dữ liệu nào? | Bảng 5 chiến lược |
| 27 | Ví dụ: vì sao phải cập nhật đường tốt hơn? | C qua A cost 12 vs qua B cost 5 |
| 28 | Loại bỏ đường dư thừa | Tree search / cycle checking / graph search |
| 29 | Bốn tiêu chí đánh giá tìm kiếm | Completeness, Optimality, Time, Space |
| 30 | Ví dụ: phân tích không gian tìm kiếm | b=3, d=4 → 121 node; b=10 → 11.111 |
| 31 | Tổng kết chương 2 | 6 điểm + chuyển tiếp |

## Tóm tắt (Summary)

Chương này trả lời câu hỏi: **làm sao chuyển một tình huống thực tế thành một mô hình mà máy có thể tìm lời giải**. Nội dung gồm: **bốn giai đoạn** giải quyết bài toán; **sáu thành phần** hình thức của bài toán tìm kiếm (state space $S$, initial state $s_0$, actions $A(s)$, $Result(s,a)$, goal test, action cost $c(s,a,s')$); **năm ví dụ mô hình hoá** (vacuum world, 8-puzzle, 8-queens, Tháp Hà Nội, lộ trình); sự khác biệt giữa **state space graph** và **search tree**; các khái niệm **frontier/OPEN, expanded, reached, parent, $g(n)$, depth**; bảng **cấu trúc dữ liệu frontier** cho BFS/DFS/UCS/Greedy/A*; và **bốn tiêu chí đánh giá** thuật toán tìm kiếm.

## Nội dung chi tiết (Detailed content)

### 2.1 Bốn giai đoạn giải quyết bài toán (trang 3)

| # | Giai đoạn | Câu hỏi / nội dung |
|---|---|---|
| 1 | **Xác định mục tiêu** | "Điều gì được xem là **thành công**?" |
| 2 | **Biểu diễn bài toán** | "Những **trạng thái, hành động và quy tắc** nào cần giữ?" |
| 3 | **Tìm kiếm** | "**Duyệt các chuỗi hành động** trên mô hình để tìm lời giải." |
| 4 | **Thực thi** | "**Thực hiện** hành động trong môi trường thực, **quan sát** và **điều chỉnh**." |

### 2.2 Ví dụ: tìm đường từ Arad đến Bucharest (trang 4)

| Thành phần | Nội dung |
|---|---|
| **Mục tiêu** | đến Bucharest |
| **Trạng thái** | thành phố hiện tại |
| **Hành động** | đi sang một thành phố **có đường nối trực tiếp** |
| **Chi phí** | **tổng quãng đường đi** (km trong ví dụ minh hoạ) |

**Kết quả:** "Tìm một đường đi **hợp lệ**, **'tốt nhất' tuỳ theo hàm chi phí**."

### 2.3 Sáu thành phần của bài toán tìm kiếm (trang 5)

| Thành phần | Ký hiệu | Định nghĩa nguyên văn |
|---|---|---|
| **State space** | $S$ | "Tập các **trạng thái có thể đạt tới**." |
| **Initial state** | $s_0$ | "**Trạng thái lúc bắt đầu**." |
| **Actions** | $A(s)$ | "Các **hành động hợp lệ** từ trạng thái $s$." |
| **Result** | $Result(s,a)$ | "**Trạng thái mới** sau khi thực hiện hành động $a$." |
| **Goal test** | — | "**Tiêu chí kiểm tra** đã đạt đích chưa." |
| **Action cost** | $c(s,a,s')$ | "**Giá trị số** phản ánh chi phí mỗi bước." |

### 2.4 Mô hình đi đường ở Romania (trang 6)

| Thành phần | Ánh xạ vào bài toán |
|---|---|
| **State** | Một **tên thành phố**, ví dụ Arad hoặc Sibiu |
| **Initial** | **Arad** |
| **Actions** | Đường đi từ thành phố đang đứng đến **láng giềng** |
| **Result** | $Result(Arad, đi\ Sibiu) = Sibiu$ |
| **Goal** | $CurrentCity = Bucharest$ |
| **Step cost** | **Độ dài đoạn đường** cụ thể |
| **Path cost** $g(n)$ | **Tổng chi phí các đoạn đã đi** |

> Lưu ý: slide dùng **7 dòng** (6 thành phần + `Path cost` $g(n)$ phái sinh). `g(n)` **không** phải thành phần thứ 7 của định nghĩa bài toán; nó là đại lượng dẫn xuất.

### 2.5 Đồ thị ví dụ (trang 7)

Sơ đồ trên slide gồm các nút **A, Z, S, F, R, P, B** với các trọng số đọc được: **75, 140, 140, 99, 80, 97, 101, 211**. Nhãn trên slide: "Các nút đại diện cho thành phố; **cạnh có trọng số là chi phí**." và "**Đường tô cam: A → S → R → P → B**".

`[KHÔNG RÕ: bản trích xuất làm phẳng sơ đồ nên không xác định được trọng số nào thuộc cạnh nào, ngoài các giá trị dùng trong phép tính ở trang 8]`

### 2.6 Tính chi phí của hai đường đi (trang 8)

**Dữ kiện cho trước:** $A\to S=140$, $S\to F=99$, $F\to B=211$; $S\to R=80$, $R\to P=97$, $P\to B=101$.

| # | Bước | Kết quả |
|---|---|---|
| 1 | Đường 1: $A \to S \to F \to B$ | — |
| 2 | $g(\text{đường 1}) = 140 + 99 + 211$ | $= \mathbf{450}$ |
| 3 | Đường 2: $A \to S \to R \to P \to B$ | — |
| 4 | $g(\text{đường 2}) = 140 + 80 + 97 + 101$ | $= \mathbf{418}$ |

**Kết quả:** "Trong hai ứng viên, **đường 2 ngắn hơn 32 đơn vị** nhưng **chưa chứng minh tối ưu toàn đồ thị**."

> **Cảnh báo quan trọng:** 418 < 450 **không** có nghĩa 418 là đường ngắn nhất trên đồ thị — slide nói rõ "chưa chứng minh tối ưu toàn đồ thị". Cần chạy UCS/A* để kết luận.

### 2.7 Trạng thái và tính trừu tượng hoá (trang 9)

1. "Trạng thái **không cần mô tả toàn bộ thế giới thực**; chỉ giữ **thông tin thiết yếu**."
2. "Với bài toán đi đường cơ bản, **thành phố hiện tại** đủ xác định các hành động tiếp theo."
3. "Nếu cần **tránh kẹt xe** hoặc **giới hạn nhiên liệu**, trạng thái **phải thêm** các thông tin tương ứng."
4. "Mô hình **càng chi tiết**, không gian trạng thái **càng lớn và khó tìm kiếm**."
5. "**Lưu ý:** Một biểu diễn tốt **bỏ bớt chi tiết nhưng không loại bỏ thông tin cần thiết**."

### 2.8 Ví dụ: robot và pin (trang 10)

Bối cảnh: "Robot cần tới đích nhưng **không được hết pin giữa đường**."

| # | Bước | Nội dung |
|---|---|---|
| 1 | Biểu diễn đơn giản | $state = (x,y)$ → **chưa mô tả năng lượng còn lại** |
| 2 | Sửa | $state = (x,y,battery)$ |
| 3 | Động học | **Di chuyển làm giảm battery**; **sạc làm tăng battery** |
| 4 | Goal | **ở đích và battery ≥ 0**; **một số đường ngắn nhất không còn khả thi** |

**Kết quả:** "**Hai trạng thái có cùng vị trí nhưng pin khác nhau KHÔNG tương đương**."

> Đây là minh hoạ cho quy tắc: **trạng thái phải chứa đủ thông tin để quyết định đúng**, nếu thiếu thì mô hình sai (không chỉ là "kém chính xác").

### 2.9 Bài toán chuẩn và bài toán thực tế (trang 11)

| | **Bài toán chuẩn (toy/benchmark)** | **Bài toán thực tế** |
|---|---|---|
| **Đặc điểm** | "Mô tả **chính xác**, **dễ so sánh** thuật toán: vacuum, 8-puzzle, 8-queens." | "**Dữ liệu nhiễu**, **chi phí đa tiêu chí**, **ràng buộc thay đổi**: giao hàng, robot, lịch trình." |
| **Mục đích** | "**Học thuật:** hiểu hoạt động và tính chất thuật toán **trước khi triển khai phức tạp**." | "**Ứng dụng:** biết **chọn những giả định không làm mất yêu cầu quan trọng**." |

### 2.10 Vacuum world — chỉ hai ô A và B (trang 13)

- **Trạng thái:** `(vị trí robot, bẩn A?, bẩn B?)`
- **Số trạng thái:** $2 \text{ vị trí} \times 2^2 \text{ cấu hình sạch/bẩn} = \mathbf{8}$ **trạng thái**.
- **Hành động:** `Left`, `Right`, `Suck`.
- **Đích:** **cả A và B đều sạch**.

### 2.11 Vacuum world — giải từng bước (trang 14)

**Trạng thái ban đầu:** $(A,1,1)$ — robot ở A, **cả hai ô đều bẩn**.

| Bước | Hành động | Trạng thái sau |
|---|---|---|
| 1 | `Suck` | $(A,0,1)$ |
| 2 | `Right` | $(B,0,1)$ |
| 3 | `Suck` | $(B,0,0)$ |
| 4 | Kiểm tra đích | cả A, B đều sạch ✔ |

**Kết quả:** "Chuỗi **3 hành động**. Nếu **mỗi hành động cost = 1** thì **path cost = 3**."

### 2.12 8-puzzle — biểu diễn trạng thái (trang 15)

**Trạng thái đầu:**

| 1 | 2 | 3 |
|---|---|---|
| 4 | *(trống)* | 6 |
| 7 | 5 | 8 |

**Trạng thái đích:**

| 1 | 2 | 3 |
|---|---|---|
| 4 | 5 | 6 |
| 7 | 8 | *(trống)* |

**Thao tác:** "di chuyển ô trống **lên/xuống/trái/phải**; **cost mỗi bước = 1**."

### 2.13 8-puzzle — giải 2 bước (trang 16)

**Trạng thái đầu:** `[1,2,3 / 4,0,6 / 7,5,8]` (0 = ô trống).

| Bước | Hành động | Trạng thái |
|---|---|---|
| 1 | Ô trống đang ở giữa; số 5 ở dưới → **di chuyển ô trống xuống** | `[1,2,3 / 4,5,6 / 7,0,8]` |
| 2 | **Di chuyển ô trống sang phải** | `[1,2,3 / 4,5,6 / 7,8,0]` |
| 3 | So sánh với đích | **khớp hoàn toàn → dừng** |

**Kết quả:** "**Path cost = 2** → bài toán này có **lời giải tối ưu dài 2 bước**."

### 2.14 8 quân hậu — hai kiểu biểu diễn (trang 17)

| Kiểu | Mô tả |
|---|---|
| **Incremental formulation** | "**Bắt đầu bàn trống**; **lần lượt thêm hậu** vào các cột, **tránh những ô bị tấn công**." |
| **Complete-state formulation** | "**Đặt đủ 8 quân hậu**, sau đó **thay đổi vị trí** để **giảm số cặp xung đột**." |
| **Nhận xét** | "**Biểu diễn tốt** giúp **cắt giảm đáng kể nhánh không hợp lệ**." |
| **Liên hệ** | "**Incremental** phù hợp với **backtracking**; **complete-state** phù hợp với **local search**." |

### 2.15 Ví dụ 4-queens (trang 18)

Bài toán: "Trên bàn cờ **4×4**, đặt **một hậu trên mỗi cột** sao cho **không tấn công nhau**."

| # | Nội dung |
|---|---|
| 1 | Mỗi trạng thái biểu diễn bằng **vị trí hàng của từng cột** |
| 2 | Một nghiệm: $[2,4,1,3]$ (hàng đánh số **1–4**) |
| 3 | Các hàng **khác nhau**; $|r_i - r_j| \neq |i - j|$ nên **không trùng đường chéo** |
| 4 | **Kiểm tra từng cặp cột** là cách **xác minh** nghiệm |

**Phân biệt:** "**kiểm tra một nghiệm**" ≠ "**tìm ra nghiệm**".

### 2.16 Tháp Hà Nội — mô hình hoá (trang 19)

Bối cảnh: "**Ba cọc A, B, C**. Có **2 đĩa** → cần chuyển từ **A sang C**."

| # | Nội dung |
|---|---|
| 1 | **Trạng thái** mã hoá bằng **cọc đang chứa mỗi đĩa**: $(p_1, p_2)$ |
| 2 | **Hành động:** lấy **đĩa trên cùng** và đặt lên **đĩa lớn hơn** hoặc **cọc trống** |
| 3 | **Lời giải:** đĩa nhỏ $A\to B$; đĩa lớn $A\to C$; đĩa nhỏ $B\to C$ |
| 4 | **Tối ưu với $n$ đĩa cần $2^n - 1$ lần di chuyển** |

**Kiểm tra công thức:** $n=2$ → $2^2-1 = \mathbf{3}$ bước; $n=3$ → $2^3-1 = \mathbf{7}$ bước.

### 2.17 State space graph ≠ Search tree (trang 21)

| | **Đồ thị trạng thái** | **Cây tìm kiếm** |
|---|---|---|
| **Định nghĩa** | "Mỗi trạng thái vật lý được biểu diễn **một lần**; có thể chứa **chu trình**." | "Mỗi node **gắn với một đường đi từ gốc**; **một trạng thái có thể xuất hiện nhiều lần**." |
| **Node ≠ state** | — | "Node còn lưu **parent, action, depth, path cost $g$**." |
| **Rủi ro** | — | "Cùng một trạng thái xuất hiện qua **nhiều đường** → **tăng chi phí** nếu không lọc/tỉa." |

> Đây là điểm hay bị hiểu sai nhất: **cây tìm kiếm là cây các đường đi**, không phải đồ thị không gian trạng thái.

### 2.18 Ví dụ: cùng trạng thái, nhiều đường đi (trang 22)

Sơ đồ: $S \to A \to G$ và $S \to B \to G$, các trọng số đọc được: **2, 1, 2, 5**.

**Cây tìm kiếm chứa 2 node G:**

| Đường | $g$ |
|---|---|
| $S \to A \to G$ | $g = 4$ |
| $S \to B \to G$ | $g = 6$ |

**Kết luận:** "State **'G' là một**, nhưng **đường dẫn không giống nhau**."

### 2.19 Thuật ngữ của thuật toán tìm kiếm (trang 23)

| Thuật ngữ | Định nghĩa nguyên văn |
|---|---|
| **Frontier / OPEN** | "Tập node **đã được sinh ra nhưng chưa mở rộng**." |
| **Expanded** | "Node **đã được lấy ra** để sinh các **successor**." |
| **Reached / Explored** | "Lưu các **state đã gặp**, **đôi khi kèm chi phí tốt nhất**." |
| **Parent / $g(n)$ / depth** | "Dùng để **tái dựng lời giải**, **tính chi phí** và **độ sâu**." |

### 2.20 Ví dụ cập nhật frontier theo BFS (trang 24)

**Đề bài:** Đồ thị $S\to\{A,B\}$, $A\to\{C\}$, $B\to\{D\}$; **đích là D**.

| Bước | Hành động | frontier | reached |
|---|---|---|---|
| 1 | Khởi tạo | `[S]` | `{S}` |
| 2 | Mở rộng S | `[A,B]` | `{S,A,B}` |
| 3 | Mở rộng A | `[B,C]` | (không đổi ghi chú) |
| 4 | Mở rộng B | tìm được D | `{S,A,B,D}`; truy vết **D ← B ← S** |

**Kết luận:** "**Cách tổ chức frontier quyết định thứ tự duyệt**."

> Slide chỉ ghi reached ở bước 2; bước 3–4 reached được suy ra theo quy tắc "lưu state đã gặp" `[KHÔNG RÕ: slide không ghi rõ reached ở bước 3 và 4]`.

### 2.21 Best-first search — ý tưởng chung (trang 25)

1. "**Duy trì frontier** chứa các node **có thể mở rộng tiếp**."
2. "Chọn node $n$ có **giá trị hàm đánh giá $f(n)$ nhỏ nhất**."
3. "**Mở rộng** $n$; nếu đã đạt mục tiêu thì **trả lời giải**."
4. "**Cập nhật frontier** khi xuất hiện **đường đi tốt hơn** đến một trạng thái."
5. "**BFS, UCS, Greedy và A\* khác nhau chủ yếu ở cách ưu tiên node**."

### 2.22 Frontier dùng cấu trúc dữ liệu nào? (trang 26)

| Chiến lược | Cấu trúc frontier | Quy tắc lựa chọn |
|---|---|---|
| **BFS** | **FIFO Queue** | "Node **vào trước ra trước** / độ sâu thấp" |
| **DFS** | **Stack (LIFO)** | "Node **được thêm sau cùng ra trước**" |
| **UCS** | **Priority Queue** | "$g(n)$ nhỏ nhất" |
| **Greedy** | **Priority Queue** | "$h(n)$ nhỏ nhất" |
| **A\*** | **Priority Queue** | "$f(n) = g(n) + h(n)$ nhỏ nhất" |

### 2.23 Vì sao phải cập nhật đường tốt hơn? (trang 27)

**Đề bài:** "Đến C có thể qua $S\to A\to C$ (**cost 12**) hoặc $S\to B\to C$ (**cost 5**)."

| # | Nội dung |
|---|---|
| 1 | "Nếu **chỉ lưu 'C đã gặp'** khi đi từ A, **có thể bỏ qua đường tốt hơn**." |
| 2 | "Với **UCS/A\***, reached nên lưu **`best_g[C]`**." |
| 3 | "Khi phát hiện **cost 5 < 12**, **thay phiên bản C cũ** bằng đường mới." |
| 4 | "**Kết quả tối ưu chỉ đảm bảo với các điều kiện thích hợp**." |

**Kết luận:** "Một state **có thể cần cập nhật** nếu tìm thấy **đường có cost nhỏ hơn**."

### 2.24 Loại bỏ đường dư thừa (trang 28)

| Cách | Đặc điểm |
|---|---|
| **Tree search** | "**Không chống trùng lặp** → **dễ lặp vô hạn** trên đồ thị có chu trình." |
| **Cycle checking** | "**Không cho state lặp trên đường hiện tại** → **ngăn chu trình A→B→A**." |
| **Graph search** | "**Theo dõi state đã gặp** hoặc **cost tốt nhất** để **tránh mở rộng vô ích**." |
| **Lưu ý** | "Cách quản lý reached **thay đổi theo BFS/DFS/UCS/A\***." |

### 2.25 Bốn tiêu chí đánh giá tìm kiếm (trang 29)

| Tiêu chí | Ý nghĩa | Câu hỏi kiểm tra |
|---|---|---|
| **Completeness** | Tính đầy đủ | "Có chắc **tìm được lời giải** nếu tồn tại?" |
| **Optimality** | Tính tối ưu | "Có đảm bảo **cost nhỏ nhất**?" |
| **Time complexity** | Độ phức tạp thời gian | "Cần **sinh hoặc mở rộng bao nhiêu node**?" |
| **Space complexity** | Độ phức tạp bộ nhớ | "Cần **giữ bao nhiêu node cùng lúc**?" |

### 2.26 Ví dụ: phân tích không gian tìm kiếm (trang 30)

**Đề bài:** "Cây có **branching factor $b=3$** và **lời giải ở depth $d=4$**."

| Depth | Số node |
|---|---|
| 0 | 1 |
| 1 | 3 |
| 2 | 9 |
| 3 | 27 |
| 4 | 81 |
| **Tổng đến depth 4** | $1+3+9+27+81 = \mathbf{121}$ |

**So sánh:** "Nếu $b$ tăng lên **10**, depth 4 đã có **11.111 node**."

> Kiểm tra: $1+10+100+1000+10000 = 11111$ ✔. Đây là **tổng** node đến depth 4 (không phải riêng lớp 4 = 10.000).

### 2.27 Tổng kết chương 2 (trang 31)

1. "**Biểu diễn bài toán** là bước **quyết định** tính đúng và hiệu quả tìm kiếm."
2. "Định nghĩa rõ $s_0$, $Actions$, $Result$, $Goal$, $cost$ và **state space**."
3. "**State graph** và **search tree** là **hai đối tượng khác nhau**."
4. "**Frontier** và **quy tắc chọn node** tạo ra các **chiến lược tìm kiếm**."
5. "Luôn đánh giá **độ đầy đủ, tối ưu, thời gian và bộ nhớ**."
6. "**Buổi tới: BFS, DFS, UCS, Greedy và A\***."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số giai đoạn giải quyết bài toán | 4 | 3 |
| Số thành phần của bài toán tìm kiếm | 6 | 5 |
| $g$ đường $A\to S\to F\to B$ | 450 | 8 |
| $g$ đường $A\to S\to R\to P\to B$ | 418 | 8 |
| Chênh lệch | **32** | 8 |
| Số trạng thái vacuum world 2 ô | $2 \times 2^2 = 8$ | 13 |
| Số hành động giải vacuum | 3 (Suck, Right, Suck) | 14 |
| Path cost vacuum | 3 | 14 |
| Path cost 8-puzzle (ví dụ) | 2 | 16 |
| Nghiệm 4-queens | $[2,4,1,3]$ | 18 |
| Công thức Tháp Hà Nội | $2^n - 1$ | 19 |
| Kiểm tra $n=2$ | 3 bước | 19 |
| Kiểm tra $n=3$ | 7 bước | 19 |
| 2 node G cùng state | $g=4$ và $g=6$ | 22 |
| Cost hai đường tới C | 12 (qua A) và 5 (qua B) | 27 |
| Tổng node $b=3$, $d=4$ | **121** | 30 |
| Tổng node $b=10$, $d=4$ | **11.111** | 30 |
| Số tiêu chí đánh giá | 4 | 29 |
| Số chiến lược trong bảng frontier | 5 | 26 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **418 < 450 chưa chứng minh tối ưu** — slide nói rõ. Muốn kết luận phải dùng UCS/A*.
2. **Thiếu biến trạng thái → mô hình sai**, không chỉ kém chính xác: robot thiếu `battery` khiến hai trạng thái khác nhau bị coi là một.
3. **"Node ≠ state"**: một state có thể có nhiều node trong cây tìm kiếm. Nếu bạn lưu `reached` theo state mà không lưu `best_g`, **có thể bỏ mất đường tốt hơn** (ví dụ C: 12 vs 5).
4. **Tree search trên đồ thị có chu trình → lặp vô hạn**, cần cycle checking hoặc graph search.
5. **Optimality "chỉ đảm bảo với các điều kiện thích hợp"** — câu này của slide rất quan trọng: UCS/A* tối ưu **có điều kiện**, không phải vô điều kiện.
6. **Bốn chiều môi trường** đã nêu ở chương 1 **không** được dùng lại ở đây; chương này chỉ nói "chọn giả định không làm mất yêu cầu".
7. **Tháp Hà Nội với $n$ đĩa cần $2^n-1$**: với $n$ lớn, không gian trạng thái bùng nổ theo hàm mũ — cần thuật toán tốt hơn vét cạn.

## Nguồn gốc (Provenance)

- `02_Bieu_dien_bai_toan_tim_kiem.pdf` — 31 trang PDF; nội dung trang 2–31. Trích xuất tại [`raw/pdf/02_bieu_dien_bai_toan_tim_kiem.md`](../raw/pdf/02_bieu_dien_bai_toan_tim_kiem.md).
- Dòng nhận dạng: `CSC14003 · Cơ sở Trí tuệ nhân tạo | Lecture 02-P1 · Search Formulation`.

## Chủ đề liên quan (Related)

- [01 — Tổng quan AI](01_tong-quan-ai.md)
- [03 — Chiến lược tìm kiếm toàn cục (BFS, DFS, UCS)](03_chien-luoc-tim-kiem-toan-cuc.md)
- [06 — Hàm heuristic](06_ham-heuristic.md)
