---
source: 04_CSP.pdf (25 trang PDF), bài giảng CSC14003 · Cơ sở Trí tuệ nhân tạo — Bài toán thoả mãn ràng buộc
topics: [CSP, biến, miền, ràng buộc, AllDifferent, backtracking, AC-3, node consistency, arc consistency, MRV, degree heuristic, LCV, forward checking, MAC, min-conflicts, cấu trúc đồ thị]
last_processed: 2026-12-09
---

# 05 — Bài toán thoả mãn ràng buộc (CSP)

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa | BÀI TOÁN THỎA MÃN RÀNG BUỘC (CSP) |
| 2 | Từ tìm kiếm trạng thái sang CSP | CSP tách trạng thái thành biến có miền giá trị |
| 3 | Định nghĩa hình thức CSP | Bộ ba $CSP = \langle X, D, C \rangle$ |
| 4 | Ví dụ: 3 biến 1..3, $A \ne B$, $B \ne C$, $A < C$ | Nghiệm $(1,2,3)$ |
| 5 | Bài toán tô màu đồ thị | WA, NT, SA, Q; 3 màu |
| 6 | Constraint Graph — Đồ thị ràng buộc | Node = biến, Edge = ràng buộc |
| 7 | Bài toán xếp lịch thi | AI, DB, Programming; 3 ca |
| 8 | Các loại ràng buộc trong CSP | Unary / Binary / Higher-order |
| 9 | Gán biến, tính nhất quán và nghiệm | Partial, Consistent, Complete, AllDifferent |
| 10 | Bài toán Sudoku | 81 biến, 3 nhóm AllDifferent |
| 11 | Giải CSP bằng Backtracking Search | 6 bước |
| 12 | Các bài toán AI mô hình hoá thành CSP | 13 ví dụ |
| 13 | Toán chữ (Cryptarithmetic) — khái niệm | 4 quy tắc |
| 14 | Cryptarithmetic — SEND + MORE = MONEY | 8 biến, 4 biến nhớ, nghiệm 9567+1085=10652 |
| 15 | Nhất quán nút (Node Consistency) | Loại giá trị vi phạm unary constraint |
| 16 | Nhất quán cung (Arc Consistency) | $\forall x \exists y$ |
| 17 | Thuật toán AC-3 | 7 bước |
| 18 | Ví dụ Backtracking: 4-Queens | $Q_i$ = hàng của hậu cột $i$ |
| 19 | MRV | Most constrained variable |
| 20 | Degree heuristic | Giải quyết hoà MRV |
| 21 | LCV | Ít hạn chế nhất |
| 22 | Forward Checking (FC) | Loại giá trị không tương thích ở hàng xóm |
| 23 | Maintaining Arc Consistency (MAC) | Lan truyền mạnh hơn FC |
| 24 | Min-Conflicts (tự học) | Bắt đầu từ phép gán đầy đủ |
| 25 | Cấu trúc đồ thị CSP (tự học) | Thành phần độc lập, cây, cycle cutset |

## Tóm tắt (Summary)

Chương giới thiệu **bài toán thoả mãn ràng buộc (CSP)**: thay vì coi trạng thái là "đối tượng nguyên khối", CSP **tách trạng thái thành các biến có miền giá trị** và **suy luận dựa trên cấu trúc ràng buộc**, không phụ thuộc ứng dụng. Định nghĩa hình thức: $CSP = \langle X, D, C \rangle$; nghiệm là **phép gán nhất quán và đầy đủ**. Chương trình bày các ví dụ (tô màu đồ thị, xếp lịch thi, Sudoku, cryptarithmetic), phân loại ràng buộc, các khái niệm **node consistency** và **arc consistency** (AC-3), thuật toán **backtracking**, các heuristic **MRV / degree / LCV**, kỹ thuật **forward checking** và **MAC**, cùng hai chủ đề tự học: **min-conflicts** và **cấu trúc đồ thị CSP**.

## Nội dung chi tiết (Detailed content)

### 5.1 Từ tìm kiếm trạng thái sang CSP (trang 2)

1. "Tìm kiếm thông thường xem **mỗi trạng thái là một đối tượng nguyên khối**."
2. "CSP **tách trạng thái thành các biến có miền giá trị**."
3. "Có thể **suy luận dựa trên cấu trúc ràng buộc**, **không phụ thuộc ứng dụng**."
4. "**Nghiệm là phép gán nhất quán và đầy đủ**."

### 5.2 Định nghĩa hình thức CSP (trang 3)

"Một CSP thường được biểu diễn bởi bộ ba: $CSP = \langle X, D, C \rangle$."

| Thành phần | Định nghĩa nguyên văn |
|---|---|
| $X$ | "**tập biến**, mỗi biến $X_i$ nhận một giá trị" |
| $D$ | "**tập miền giá trị** $D_i$ tương ứng" |
| $C$ | "**tập ràng buộc** quy định các **tổ hợp hợp lệ**" |

**Mục tiêu:** "tìm một phép gán để: $X_1 = v_1, X_2 = v_2, \dots, X_n = v_n$ với $v_i \in D_i$ sao cho **tất cả các ràng buộc trong $C$ đều được thoả mãn**."

Slide nhấn mạnh: "Là một mô hình **rất quan trọng** để biểu diễn những bài toán mà ta cần **gán giá trị cho một tập biến** sao cho **tất cả các ràng buộc đều được thoả mãn**."

> Ghi chú: bản trích xuất làm mất cặp ngoặc nhọn `⟨ ⟩` (glyph không có trong lớp văn bản). Ký hiệu đúng là $\langle X, D, C \rangle$ — `[KHÔNG RÕ: nguồn in dạng ⟨X, D, C⟩ nhưng trích xuất chỉ còn "X, D, C"]`.

### 5.3 Ví dụ CSP cơ bản (trang 4)

**Đề bài:** "$X = \{A, B, C\}$, mỗi biến nhận giá trị từ 1 đến 3: $D_A = D_B = D_C = \{1,2,3\}$."
**Ràng buộc:** $A \ne B$, $B \ne C$, $A < C$.

**Kiểm tra bộ ba $A=1, B=2, C=3$:**

| Ràng buộc | Kiểm tra | Kết quả |
|---|---|---|
| $A \ne B$ | $1 \ne 2$ | ✔ |
| $B \ne C$ | $2 \ne 3$ | ✔ |
| $A < C$ | $1 < 3$ | ✔ |

**Kết luận:** "bộ ba $A=1, B=2, C=3$ là **một nghiệm của CSP**".

### 5.4 Bài toán tô màu đồ thị (trang 5)

**Đề bài:** "bản đồ có **4 vùng**: $WA, NT, SA, Q$. Dùng **ba màu**: Đỏ, Xanh lá, Xanh biển, sao cho **hai vùng có chung biên giới không được cùng màu**."

| Thành phần | Nội dung |
|---|---|
| **Biến** | $X = \{WA, NT, SA, Q\}$ |
| **Miền** | $D_{WA} = D_{NT} = D_{SA} = D_Q = \{Red, Green, Blue\}$ |

**Quan hệ láng giềng:** WA giáp NT; WA giáp SA; NT giáp SA; NT giáp Q; SA giáp Q.

**Ràng buộc:** $WA \ne NT$, $WA \ne SA$, $NT \ne SA$, $NT \ne Q$, $SA \ne Q$.

**Một nghiệm:** $WA = đỏ$; $NT = Xanh\ lá$; $SA = Xanh\ dương$; $Q = Đỏ$.

> Slide cũng vẽ thêm các vùng **V** và **T** trong hình nhưng **không** đưa vào mô hình 4 biến `[KHÔNG RÕ: hình có V và T nhưng văn bản chỉ mô hình hoá 4 vùng WA, NT, SA, Q]`.

### 5.5 Đồ thị ràng buộc (trang 6)

"CSP thường được biểu diễn bằng **đồ thị ràng buộc** — Constraint Graph. Trong đó:"

| Thành phần đồ thị | Ý nghĩa |
|---|---|
| **Node** | **Biến** |
| **Edge** | **Ràng buộc giữa hai biến** |

### 5.6 Bài toán xếp lịch thi (trang 7)

**Đề bài:** "ba môn: $AI$, $DB$, $Programming$; **ba ca thi**: {Sáng, Trưa, Tối}."

| Thành phần | Nội dung |
|---|---|
| **Biến** | $X = \{AI, DB, Programming\}$ |
| **Miền** | $D_{AI} = D_{DB} = D_{Programming} = \{$Sáng, Trưa, Tối$\}$ |

**Ràng buộc:**

| # | Ràng buộc | Lý do |
|---|---|---|
| 1 | $AI \ne DB$ | "AI và Database có **sinh viên học chung** nên không được thi cùng ca" |
| 2 | $DB \ne Programming$ | "Database và Programming có sinh viên học chung" |
| 3 | $AI \in \{$Sáng, Chiều$\}$ | "AI **chỉ được thi buổi sáng hoặc chiều**" |
| 4 | $Programming \ne$ Sáng | "Programming **không được thi buổi sáng**" |

**Một nghiệm:** $AI = Sáng$, $DB = Chiều$, $Programming = Tối$.

> **Bất nhất nội tại của nguồn:** miền được khai báo là {Sáng, **Trưa**, Tối} nhưng ràng buộc 3 lại dùng **"Chiều"**, và nghiệm dùng **"Chiều"** cho DB. Vậy "Chiều" không nằm trong miền đã khai báo. `[KHÔNG RÕ: mâu thuẫn giữa miền {Sáng, Trưa, Tối} và giá trị "Chiều" dùng ở ràng buộc/nghiệm]`

### 5.7 Các loại ràng buộc (trang 8)

"Phân loại **theo số lượng biến tham gia**:"

| Loại | Định nghĩa |
|---|---|
| **Unary Constraint** (ràng buộc một biến) | "Liên quan tới **một biến**" |
| **Binary Constraint** (ràng buộc hai biến) | "Liên quan tới **hai biến**" |
| **Higher-order / Global Constraint** | "Liên quan đến **nhiều biến cùng lúc**" |

### 5.8 Gán biến, tính nhất quán và nghiệm (trang 9)

| Khái niệm | Định nghĩa |
|---|---|
| **Phép gán riêng phần (Partial Assignment)** | "có thể **để trống một số biến**" |
| **Consistent Assignment** | "**không vi phạm ràng buộc** đã kiểm tra được" |
| **Complete Assignment** | "**mọi biến đã được gán**" |
| **Nghiệm** | "phải **đồng thời complete và consistent**" |
| **AllDifferent** | "một **ràng buộc toàn cục** yêu cầu **tất cả các biến trong một tập** phải nhận các **giá trị khác nhau từng đôi một**" |

### 5.9 Bài toán Sudoku (trang 10)

"Một bàn cờ Sudoku **$9\times9$** có thể được mô hình hoá bằng CSP:"

| Thành phần | Nội dung |
|---|---|
| **Biến** | "**81 biến**, mỗi biến tương ứng với một ô: $X_{1,1}, X_{1,2}, \dots, X_{9,9}$" |
| **Miền** | "$D_{X_{i,j}} = \{1,2,3,\dots,9\}$" |

**Ba nhóm ràng buộc:**

1. "**Mỗi hàng** không được trùng số: $AllDifferent(X_{i,1}, \dots, X_{i,9})$."
2. "**Mỗi cột** không được trùng số: $AllDifferent(X_{1,j}, \dots, X_{9,j})$."
3. "**Mỗi block $3\times3$** không được trùng số: VD block đầu $AllDifferent(X_{1,1}, X_{1,2}, X_{1,3}, X_{2,1}, \dots, X_{3,3})$."

**Kết luận:** "các **ô đã cho sẵn** sẽ trở thành **unary constraint**. Như vậy việc giải Sudoku là **tìm cách gán giá trị 1 đến 9 cho 81 biến** sao cho **tất cả constraint được thoả mãn**."

### 5.10 Giải CSP bằng Backtracking Search (trang 11)

**Sáu bước (nguyên văn):**

1. "**Chọn một biến chưa được gán**."
2. "**Thử một giá trị**."
3. "**Kiểm tra constraint**."
4. "Nếu **hợp lệ** thì **tiếp tục**."
5. "Nếu **vi phạm** thì **thử giá trị khác**."
6. "Nếu **không còn giá trị nào** thì **quay lui**."

### 5.11 Các bài toán có thể mô hình hoá thành CSP (trang 12)

| # | Bài toán |
|---|---|
| 1 | Sudoku |
| 2 | N-Queens |
| 3 | tô màu bản đồ |
| 4 | xếp thời khoá biểu |
| 5 | xếp lịch thi |
| 6 | lập lịch nhân viên |
| 7 | phân công công việc |
| 8 | lập lịch máy móc |
| 9 | cấu hình hệ thống |
| 10 | bài toán logic |
| 11 | phân bổ tài nguyên |
| 12 | lập kế hoạch sản xuất |
| 13 | circuit design |

### 5.12 Toán chữ (Cryptarithmetic) — khái niệm (trang 13)

- "Là dạng bài toán trong đó **các chữ cái đại diện cho các chữ số**, và ta phải **tìm cách gán chữ số cho từng chữ cái** sao cho **phép tính số học là đúng**."
- "**Mỗi chữ cái là một chữ số** và **các chữ khác nhau nhận số khác nhau**."
- "**Các chữ đầu của số không thể bằng 0**."
- "**Phép cộng cột** tạo các **ràng buộc số học và nhớ**."
- "Có thể **thêm biến carry** cho từng cột."

### 5.13 Cryptarithmetic — SEND + MORE = MONEY (trang 14)

**Đề bài:** "Mỗi chữ cái $S, E, N, D, M, O, R, Y$ đại diện cho **một chữ số từ 0 đến 9**."

**Ba ràng buộc thường gặp:**
1. "**Hai chữ cái khác nhau** phải nhận **hai chữ số khác nhau**."
2. "**Chữ cái đứng đầu** một số **không được bằng 0**."
3. "**Phép cộng phải đúng theo từng cột**."

**Mô hình hoá CSP:**

| Thành phần | Nội dung |
|---|---|
| **Biến** | $X = \{S, E, N, D, M, O, R, Y\}$ |
| **Miền** | $D_{X_i} = \{0,1,\dots,9\}$ |
| **Ràng buộc** | $AllDifferent(S, E, N, D, M, O, R, Y)$ với $S \ne 0$, $M \ne 0$ |

**Thêm biến nhớ $C_1, C_2, C_3, C_4$ cho từng cột cộng:**

| Cột | Phương trình |
|---|---|
| 1 | $D + E = Y + 10C_1$ |
| 2 | $N + R + C_1 = E + 10C_2$ |
| 3 | $E + O + C_2 = N + 10C_3$ |
| 4 | $S + M + C_3 = O + 10C_4$ |
| 5 | $C_4 = M$ |

**Nghiệm nổi tiếng:** "$S=9, E=5, N=6, D=7, M=1, O=0, R=8, Y=2$ → $\mathbf{9567 + 1085 = 10652}$".

> **Kiểm tra:** $9567 + 1085 = 10652$ ✔. Và $S=9 \ne 0$, $M=1 \ne 0$ ✔.

### 5.14 Nhất quán nút (Node Consistency) (trang 15)

- "Một biến **nhất quán nút** nếu **mọi giá trị còn lại thoả unary constraints**."
- **Ví dụ:** "$D_X = \{1,2,3,4,5\}$ với ràng buộc $X > 2$."
  - "Các giá trị **1, 2 vi phạm** ràng buộc, nên **loại chúng khỏi miền**: $D_X = \{3,4,5\}$."
  - "Sau khi loại bỏ, biến $X$ **đạt Node Consistency**."

### 5.15 Nhất quán cung (Arc Consistency) (trang 16)

"Xét hai biến $X$ và $Y$, với ràng buộc $C(X,Y)$. **Cung $X$-Y được gọi là arc-consistent** nếu **với mọi giá trị $x \in D_X$ tồn tại ít nhất một giá trị $y \in D_Y$ sao cho cặp $(x,y)$ thoả mãn ràng buộc $C(X,Y)$**."

**Công thức:** $\forall x \in D_X, \exists y \in D_Y : C(x,y) = true$.

### 5.16 Thuật toán AC-3 (trang 17)

**Bảy bước:**

1. "**Đưa tất cả các cung vào queue**."
2. "**Lấy một cung $X_i \to X_j$**."
3. "Với mỗi $x \in D_{X_i}$, **tìm một $y \in D_{X_j}$ hỗ trợ nó**."
4. "**Nếu không có support thì xoá $x$**."
5. "**Nếu domain $X_i$ thay đổi** thì **thêm các cung liên quan quay lại queue**."
6. "**Nếu domain rỗng thì failure**."
7. "**Nếu queue rỗng** thì **CSP đã đạt Arc Consistency**."

### 5.17 Ví dụ Backtracking: 4-Queens (trang 18)

| Thành phần | Nội dung |
|---|---|
| **Biến** | "$Q_i$ chỉ **hàng** đặt hậu ở **cột $i$**" |
| **Miền** | "$Q_i = \{1,2,3,4\}$" |
| **Ràng buộc** | "**Không chung hàng, không chung đường chéo**" |
| **Cơ chế** | "**Quay lui** khi lựa chọn mới **xung đột** với các quân đã đặt" |

### 5.18 MRV — chọn biến có ít giá trị còn lại (trang 19)

- "**Chọn biến chưa gán** có **miền hợp lệ nhỏ nhất**."
- "MRV còn được gọi là **most constrained variable heuristic**."

### 5.19 Degree heuristic — giải quyết hoà MRV (trang 20)

- "**Chọn biến tham gia nhiều ràng buộc với biến chưa gán nhất**."
- "**Ưu tiên biến có thể ảnh hưởng lớn đến phần còn lại**."
- "Thường dùng khi **nhiều biến có cùng kích thước miền**."
- "**Không đồng nghĩa** chọn biến có **nhiều giá trị nhất**."

### 5.20 LCV — chọn giá trị ít hạn chế nhất (trang 21)

- "Sau khi chọn biến, **thử giá trị ít loại phương án của hàng xóm nhất**."
- "**MRV chọn biến; LCV chọn giá trị** — hai tiêu chí **khác vai trò**."
- "Giúp **tìm một nghiệm nhanh hơn**, **không bảo đảm tổng thời gian tối ưu**."
- "Cần **ước lượng tác động của từng giá trị**."

### 5.21 Forward Checking (FC) (trang 22)

- "Sau khi gán $X_i = v_i$, **loại khỏi các hàng xóm chưa gán** giá trị **không tương thích**."
- "**Nếu miền hàng xóm rỗng ⇒ quay lui ngay**."
- "FC **chỉ kiểm tra các cạnh kề biến vừa gán**."
- "**Có thể bỏ sót mâu thuẫn giữa hai biến chưa gán**."

### 5.22 Maintaining Arc Consistency (MAC) (trang 23)

- "Sau **mỗi phép gán**, **duy trì tính nhất quán cung** cho các biến còn lại."
- "**Mạnh hơn FC** vì **lan truyền qua các cung không trực tiếp kề** biến mới gán."
- "Có thể **giảm số nút tìm kiếm** nhưng **cần xử lý nhiều cung hơn**."
- "**So sánh FC và MAC cần cùng thứ tự biến** để công bằng."

### 5.23 Min-Conflicts (tự học) (trang 24)

- "**Bắt đầu từ một phép gán đầy đủ**, **có thể còn xung đột**."
- "**Chọn biến tham gia xung đột** và **đổi sang giá trị giảm số xung đột**."
- "Phù hợp một số bài **rất lớn** như **N-Queens**."
- "**Không đảm bảo luôn tìm được nghiệm**; nên có **giới hạn bước/restart**."

### 5.24 Cấu trúc đồ thị CSP (tự học) (trang 25)

- "Nếu **đồ thị ràng buộc tách thành các thành phần độc lập**, **giải riêng rồi ghép**."
- "**Đồ thị cây** có thể giải hiệu quả bằng **lan truyền và thứ tự phù hợp**."
- "**Cycle cutset**: **gán vài biến** để **phần còn lại trở thành cây**."
- "**Cấu trúc** giúp **giảm độ phức tạp** so với **tìm kiếm mù**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số thành phần của CSP | 3 ($X$, $D$, $C$) | 3 |
| Số biến ví dụ cơ bản | 3 (A, B, C), miền 1..3 | 4 |
| Số vùng tô màu | 4 (WA, NT, SA, Q) | 5 |
| Số màu | 3 (Red, Green, Blue) | 5 |
| Số ràng buộc tô màu | 5 | 5 |
| Số môn xếp lịch thi | 3 (AI, DB, Programming) | 7 |
| Số ca thi | 3 (Sáng, Trưa, Tối) | 7 |
| Số loại ràng buộc (theo số biến) | 3 (unary, binary, global) | 8 |
| Số biến Sudoku | 81 | 10 |
| Số nhóm ràng buộc Sudoku | 3 (hàng, cột, block) | 10 |
| Số bài toán CSP được liệt kê | 13 | 12 |
| Số chữ cái SEND+MORE=MONEY | 8 | 14 |
| Số biến nhớ | 4 ($C_1..C_4$) | 14 |
| Nghiệm SEND+MORE | 9567 + 1085 = 10652 | 14 |
| Ví dụ node consistency | $D_X=\{1..5\}$, $X>2$ → $\{3,4,5\}$ | 15 |
| Số bước AC-3 | 7 | 17 |
| $Q_i$ 4-Queens | $\{1,2,3,4\}$ | 18 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Nghiệm CSP phải đồng thời complete VÀ consistent** — thiếu một điều kiện là không phải nghiệm.
2. **FC có thể bỏ sót mâu thuẫn** giữa hai biến **chưa gán** — nó chỉ kiểm tra cạnh kề biến vừa gán.
3. **MRV và LCV khác vai trò**: MRV chọn **biến**, LCV chọn **giá trị**. Không được hoán đổi.
4. **Degree heuristic không phải "nhiều giá trị nhất"** — slide cảnh báo rõ.
5. **LCV không đảm bảo tổng thời gian tối ưu** — chỉ giúp tìm nghiệm nhanh hơn.
6. **Min-conflicts không đảm bảo tìm được nghiệm** — cần giới hạn bước và restart.
7. **AC-3 phải đưa cung trở lại queue khi domain thay đổi** — bỏ bước này thì không đạt arc consistency thật.
8. **So sánh FC vs MAC phải cùng thứ tự biến** thì mới công bằng.
9. **Mâu thuẫn nội tại của nguồn:** bài xếp lịch thi khai miền {Sáng, Trưa, Tối} nhưng dùng giá trị "Chiều" — xem §5.6.
10. **Ký hiệu $\langle \rangle$ bị mất** trong trích xuất — xem §5.2.
11. **AllDifferent là ràng buộc toàn cục, không phải binary** — dù có thể phân rã thành các cặp.

## Nguồn gốc (Provenance)

- `04_CSP.pdf` — 25 trang PDF; nội dung trang 1–25. Trích xuất tại [`raw/pdf/04_csp.md`](../raw/pdf/04_csp.md).
- Dòng nhận dạng: `CƠ SỞ TRÍ TUỆ NHÂN TẠO` — `BÀI TOÁN THỎA MÃN RÀNG BUỘC (Constraint Satisfaction Problem – CSP)`.
- Hai mục có nhãn "**(tự học)**" (trang 24–25) — nội dung ngắn, không được giảng chi tiết trên lớp.

## Chủ đề liên quan (Related)

- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
- [03 — Chiến lược tìm kiếm toàn cục](03_chien-luoc-tim-kiem-toan-cuc.md)
- [04 — Tìm kiếm cục bộ](04_tim-kiem-cuc-bo.md)
