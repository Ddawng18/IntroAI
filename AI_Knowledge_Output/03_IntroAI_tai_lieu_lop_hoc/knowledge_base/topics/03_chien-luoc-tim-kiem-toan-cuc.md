---
source: 03_Chien_luoc_tim_kiem_toan_cuc.pdf (45 trang PDF), bài giảng CSC14003 · Lecture 02-P2 · Global Search
topics: [BFS, UCS, DFS, DLS, IDS, Bidirectional, Greedy, A*, heuristic, admissible, consistent, Weighted A*]
last_processed: 2026-12-09
---

# 03 — Các chiến lược tìm kiếm toàn cục (Global Search)

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa chương 3 | BFS · DFS · UCS · IDS · Greedy · A* · Heuristic · Weighted A* |
| 2 | Mục tiêu học tập | 5 mục tiêu |
| 3 | Hai họ chiến lược tìm kiếm | Uninformed vs Informed; ký hiệu g, h, f |
| 4 | PHẦN 3 — Tìm kiếm không có thông tin | BFS·UCS·DFS·DLS·IDS·Bidirectional |
| 5 | BFS | FIFO, O(bᵈ), đầy đủ nếu b hữu hạn |
| 6 | BFS: đồ thị ví dụ 6 đỉnh | S, A/B, C/D, G; G ở depth 3 |
| 7 | Trace BFS — thao tác Queue | Bảng 7 bước frontier/reached |
| 8 | BFS trong mê cung: ít bước nhất | Tối ưu theo số bước khi cost bằng |
| 9 | UCS | Priority queue theo g(n); goal test lúc pop |
| 10 | UCS: đường ít cạnh chưa chắc rẻ nhất | 11 vs 3 |
| 11 | Trace UCS | Bảng 6 bước, G cập nhật 11→3 |
| 12 | Vì sao không dừng khi vừa sinh Goal? | 12 vs 5 |
| 13 | Đánh giá UCS | Đầy đủ/tối ưu nếu ε > 0; O(b^(1+⌊C*/ε⌋)) |
| 14 | DFS | LIFO, tiết kiệm RAM, không tối ưu |
| 15 | Ví dụ trace DFS | Stack [S]→[S,A]→[S,A,C]→[S,A,C,G] |
| 16 | DFS không đảm bảo tìm đường ngắn | 4 bước vs 2 bước |
| 17 | DFS: cycle checking và backtracking | 4 điểm |
| 18 | DLS | 3 kết quả: solution/failure/cutoff |
| 19 | DLS trên cây nhị phân | l=2, G ở depth 3 |
| 20 | IDS | Lặp DLS l=0,1,2,… |
| 21 | IDS: cùng cây, tăng dần giới hạn | Bảng 4 lần lặp |
| 22 | Bidirectional Search | O(b^(d/2)) mỗi hướng |
| 23 | Tổng hợp tìm kiếm không thông tin | Bảng 6 thuật toán |
| 24 | PHẦN 3 — Tìm kiếm có thông tin | heuristic h(n) |
| 25 | Heuristic là gì? | Định nghĩa h(n) |
| 26 | Heuristic khi tìm đường trên bản đồ | Đường chim bay |
| 27 | Greedy Best-First Search | Ưu tiên h nhỏ nhất |
| 28 | Greedy: gần đích không đồng nghĩa rẻ nhất | 14 vs 4 |
| 29 | Trace Greedy Best-First | Bảng 4 bước |
| 30 | A* — ý tưởng then chốt | f = g + h |
| 31 | UCS vs Greedy vs A* | Bảng 3 dòng |
| 32 | A*: tính f(n) và chọn node | f(A)=11, f(B)=9, f(C)=10 → chọn B |
| 33 | A* trace đầy đủ | Bảng 5 bước, G 14→4 |
| 34 | Admissible heuristic | h(n) ≤ h*(n) |
| 35 | Kiểm tra admissible bằng bảng | h₁ admissible, h₂ không |
| 36 | Consistent (monotone) heuristic | h(n) ≤ c(n,n′)+h(n′) |
| 37 | Kiểm tra consistency | 8 ≤ 3+4 sai |
| 38 | 8-puzzle: hamming và Manhattan | h₁=2, h₂=2 |
| 39 | Manhattan: trường hợp khác | h = 2 |
| 40 | Thiết kế heuristic tốt | 4 tiêu chí |
| 41 | Khi nào A* tốn bộ nhớ? | Memory-bounded, IDA* |
| 42 | Weighted A* | f_w = g + w·h, w > 1 |
| 43 | Weighted A*: cùng dữ liệu, khác ưu tiên | w=2 → đổi thứ tự |
| 44 | Nên dùng thuật toán nào? | Bảng 6 tình huống |
| 45 | Tổng kết chương 3 | 5 điểm |

## Tóm tắt (Summary)

Chương phân biệt **hai họ chiến lược**: **Uninformed Search** (không có ước lượng khoảng cách tới đích; chọn node theo depth hoặc chi phí đã đi) và **Informed/Heuristic Search** (dùng $h(n)$ ước lượng chi phí còn lại). Ba ký hiệu: $g(n)$ = chi phí đã đi, $h(n)$ = ước lượng tới đích, $f(n)$ = độ ưu tiên. Chương đi qua **BFS, UCS, DFS, DLS, IDS, Bidirectional** (không thông tin) rồi **Greedy, A\*, Weighted A\*** (có thông tin), kèm **trace frontier/reached** cho từng thuật toán, phân tích **đầy đủ / tối ưu / thời gian / bộ nhớ**, và hai tính chất quyết định của heuristic: **admissible** và **consistent**.

## Nội dung chi tiết (Detailed content)

### 3.1 Mục tiêu học tập (trang 2)

1. "Mô tả **cách hoạt động** và **cấu trúc dữ liệu** cho **BFS, UCS, DFS, DLS, IDS**."
2. "Thực hiện **trace frontier/reached** trên một đồ thị đơn giản."
3. "Phân biệt **Greedy** với **A\*** và vai trò của **heuristic $h(n)$**."
4. "Phân tích **tính đầy đủ, tối ưu, thời gian, bộ nhớ** theo giả thiết."
5. "Tính **Manhattan distance** trong **8-puzzle** và so sánh kết quả tìm kiếm."

### 3.2 Hai họ chiến lược tìm kiếm (trang 3)

| | **Uninformed Search** | **Informed / Heuristic Search** |
|---|---|---|
| **Đặc điểm** | "**Không có ước lượng khoảng cách tới đích**. Chọn node dựa trên **depth** hoặc **chi phí đã đi**." | "Sử dụng $h(n)$ **ước lượng chi phí còn lại** để **hướng dẫn** tìm kiếm." |

**Ba ký hiệu cơ bản:**

| Ký hiệu | Ý nghĩa |
|---|---|
| $g(n)$ | **chi phí đã đi** |
| $h(n)$ | **ước lượng tới đích** |
| $f(n)$ | **độ ưu tiên** |

**Điều cần phân biệt:** "**Số bước ≠ chi phí**, nhất là khi **trọng số các cạnh không bằng nhau**."

### 3.3 BFS — Breadth-First Search (trang 5)

- "Mở rộng các node **theo từng lớp độ sâu**, **từ nông đến sâu**."
- "Frontier dùng **hàng đợi FIFO**: **vào trước → ra trước**."
- "**Đầy đủ** nếu **branching factor hữu hạn** và **tối ưu theo số bước khi cost các hành động bằng nhau**."
- "Thời gian và bộ nhớ có thể tăng theo $\mathbf{O(b^d)}$ với branching factor $b$, độ sâu nghiệm $d$."

### 3.4 BFS: đồ thị ví dụ 6 đỉnh (trang 6)

Đồ thị: **S, A, B, C, D, G**.

**Phân tích (nguyên văn):**
- "Láng giềng xét theo **thứ tự chữ cái**."
- "BFS đi theo độ sâu: **S, A/B, C/D, G**."
- "**Đích G có độ sâu 3**."
- "**Cây thực tế phụ thuộc quy tắc goal test**."

### 3.5 Trace BFS — thao tác Queue (trang 7)

| Bước | Node lấy ra | Queue sau mở rộng | Reached |
|---|---|---|---|
| 0 | — | `[S]` | `{S}` |
| 1 | S | `[A,B]` | `{S,A,B}` |
| 2 | A | `[B,C]` | `{S,A,B,C}` |
| 3 | B | `[C,D]` | `{S,A,B,C,D}` |
| 4 | C | `[D,G]` | `{S,A,B,C,D,G}` |
| 5 | D | `[G]` | "không thêm G lần 2" |
| 6 | G | `[]` | "Đạt mục tiêu" |

### 3.6 BFS trong mê cung: ít bước nhất (trang 8)

**Đề bài:** "Mọi lần đi sang ô kề đều tốn **1 đơn vị**, cần tìm đường từ S đến G."

1. "BFS mở rộng lần lượt các ô **khoảng cách 0, 1, 2, …**"
2. "**Ô đầu tiên chứa G ở độ sâu $d$** là lời giải **ít bước nhất**."
3. "**Ghi parent** để truy ngược đường đi."
4. "Nếu đường có **chi phí khác nhau** (đường trơn vs đường dốc), **BFS không đảm bảo tổng chi phí nhỏ nhất**."

**Kết quả:** "BFS **tối ưu theo số bước** khi các bước có **cùng chi phí**."

### 3.7 UCS — Uniform-Cost Search (trang 9)

- "Chọn node có **tổng path cost $g(n)$ nhỏ nhất** để mở rộng."
- "Frontier dùng **hàng đợi ưu tiên (min-priority queue)**."
- "**Tương đương tư tưởng Dijkstra** cho bài toán đường đi **chi phí không âm**."
- "**Chỉ kiểm tra đích khi lấy node khỏi priority queue** để bảo đảm tối ưu."
- "Khi mọi bước có **cùng cost dương**, thứ tự UCS **gần với BFS**."

### 3.8 UCS: đường ít cạnh chưa chắc chi phí thấp nhất (trang 10)

**Đồ thị:** S, A, B, C, G với các cạnh có trọng số đọc được: **2, 1, 9, 1, 1**.

**Phân tích:**
- $S\to A\to G = 2 + 9 = \mathbf{11}$
- $S\to B\to C\to G = 1 + 1 + 1 = \mathbf{3}$
- "UCS luôn ưu tiên **g nhỏ nhất**."
- "**Đường qua B, C là đường tối ưu**."

### 3.9 Trace UCS — ưu tiên g(n) thấp (trang 11)

| Bước | Pop | Frontier (state: g) | Nhận xét |
|---|---|---|---|
| 0 | — | `S:0` | Bắt đầu |
| 1 | S | `B:1`, `A:2` | Sinh hai láng giềng |
| 2 | B | `A:2`, `C:2` | C có cost 2 |
| 3 | A | `C:2`, `G:11` | G cost cao **chưa được trả về** |
| 4 | C | `G:3` | **Cập nhật G từ 11 thành 3** |
| 5 | G | — | Dừng: **cost tối ưu = 3** |

### 3.10 Vì sao không dừng khi vừa sinh Goal? (trang 12)

**Đề bài:** "Đồ thị $S\to G$ cost **12**; $S\to A$ cost **2**; $A\to G$ cost **3**."

| # | Nội dung |
|---|---|
| 1 | "Mở rộng S: thấy **G cost 12** và **A cost 2**." |
| 2 | "Nếu **dừng ngay lúc sinh G** sẽ trả lời giải **cost 12**." |
| 3 | "UCS pop **A (g=2)**, cập nhật G có **g=5**." |
| 4 | "Cuối cùng pop **G với g=5** → tối ưu." |

**Kết quả:** "**Goal test của UCS cần thực hiện lúc pop node** (với điều kiện chi phí phù hợp)."

> Đây là **quy tắc cài đặt quan trọng nhất** của UCS: nếu kiểm tra đích khi **sinh** node, kết quả có thể **không tối ưu**.

### 3.11 Đánh giá UCS (trang 13)

1. "**Đầy đủ và tối ưu** nếu có **cận dưới chi phí bước $\varepsilon > 0$** (trong không gian có **branching hữu hạn**)."
2. "Ưu tiên theo $g(n)$, **không biết đích ở hướng nào** → có thể **mở rộng nhiều node không liên quan**."
3. "Độ phức tạp thường được mô tả theo **số đường có $g \le C^*$**, ví dụ $\mathbf{O(b^{(1+\lfloor C^*/\varepsilon \rfloor)})}$ trong mô hình cây."
4. "**Cần bộ nhớ lớn** để giữ frontier và $g$ tốt nhất."

### 3.12 DFS — Depth-First Search (trang 14)

- "Luôn mở rộng **node sâu nhất** trong frontier."
- "Frontier dùng **Stack (LIFO)**, phù hợp **cài đặt đệ quy**."
- "**Tiết kiệm bộ nhớ hơn BFS** trong mô hình tìm kiếm theo nhánh."
- "**Không đảm bảo tối ưu**: trên **không gian vô hạn** hoặc **chu trình** nếu không kiểm soát **có thể không hoàn thành**."

### 3.13 Ví dụ trace DFS (duyệt A trước B) (trang 15)

| Bước | Stack hoặc call stack | Thao tác |
|---|---|---|
| 0 | `[S]` | Bắt đầu |
| 1 | `[S,A]` | Đi sâu $S\to A$ |
| 2 | `[S,A,C]` | Đi sâu $A\to C$ |
| 3 | `[S,A,C,G]` | **Tìm thấy G** |
| — | Không đi qua B, D | "DFS ưu tiên nhánh hiện tại" |

### 3.14 DFS không đảm bảo tìm đường ngắn (trang 16)

**Đề bài:** "$S$ có hai nhánh: $S\to A\to X\to Y\to G$ (**4 bước**), $S\to B\to G$ (**2 bước**)."

1. "Nếu **chọn A trước**, DFS **đi sâu hết nhánh A**."
2. "DFS gặp G **sau 4 bước** và **có thể dừng**."
3. "**Nhánh B chứa lời giải chỉ 2 bước vẫn chưa được xét**."
4. "**BFS sẽ tìm nghiệm độ sâu 2 trước** khi sang độ sâu 4."

**Kết quả:** "DFS **phù hợp khi bộ nhớ hạn chế** và **không thích hợp khi bắt buộc ít bước**."

### 3.15 DFS: cycle checking và backtracking (trang 17)

| Khái niệm | Nội dung |
|---|---|
| **Vấn đề vòng lặp** | "Nếu $A\to B\to A$, DFS trên **cây tìm kiếm** có thể **lặp vô tận**." |
| **Kiểm tra trên đường hiện tại** | "**Không thăm lại state đã nằm trên current path**." |
| **Backtracking** | "Khi gặp **bế tắc**, quay về **node trước** rồi **thử lựa chọn khác**." |
| **Đừng đồng nhất** | "**Graph-search DFS** với **explored toàn cục** có **đặc tính khác** tree-search DFS." |

### 3.16 DLS — Depth-Limited Search (trang 18)

- "**DFS nhưng không đi sâu hơn giới hạn $l$**."
- "Có thể trả về **một trong ba kết quả**: **solution**, **failure** hoặc **cutoff**."
- "**Tránh lạc vào nhánh sâu vô hạn**; đổi lại **có thể bỏ sót nghiệm sâu hơn $l$**."
- "Ví dụ: giới hạn $l=2$ **sẽ không tìm được Goal ở depth 3**."

### 3.17 DLS trên cây nhị phân (trang 19)

**Đề bài:** "Đích G nằm ở **depth 3**; đặt **depth limit $l=2$**."

| # | Nội dung |
|---|---|
| 1 | "Lần tìm kiếm $DLS(2)$ chỉ xét các node **từ depth 0 đến 2**." |
| 2 | "Nếu **còn node ở depth 2 có con**, trả về **cutoff** (**chưa kết luận vô nghiệm**)." |
| 3 | "**Tăng $l$ lên 3** → có thể **tới G**." |
| 4 | "Phân biệt **cutoff do ngưỡng độ sâu** với **failure thực sự**." |

**Kết quả:** "**Cutoff không đồng nghĩa 'không có lời giải'**."

### 3.18 IDS — Iterative Deepening Search (trang 20)

- "**Lặp DLS với $l = 0, 1, 2, \dots$** cho đến khi tìm ra lời giải."
- "Kết hợp **hiệu quả bộ nhớ của DFS** và **tính đầy đủ của BFS** (khi $b$ hữu hạn)."
- "Nếu **chi phí mỗi bước bằng nhau** thì **tìm nghiệm nông nhất → tối ưu**."
- "**Lặp lại các node nông nhiều lần**, nhưng **phần lớn node nằm ở lớp sâu nhất**."

### 3.19 IDS: cùng cây, tăng dần giới hạn (trang 21)

| Lần | Giới hạn $l$ | Các tầng có thể duyệt | Kết quả |
|---|---|---|---|
| 1 | 0 | 0 | **cutoff** |
| 2 | 1 | 0 → 1 | **cutoff** |
| 3 | 2 | 0 → 1 → 2 | **cutoff** |
| 4 | 3 | 0 → 1 → 2 → 3 | **Thấy Goal depth 3** |

### 3.20 Bidirectional Search: tìm từ hai đầu (trang 22)

| Khía cạnh | Nội dung |
|---|---|
| **Ý tưởng** | "Một phía tìm từ **Start**, một phía tìm **ngược từ Goal** cho đến khi **frontier giao nhau**." |
| **Ưu điểm tiềm năng** | "Thay $O(b^d)$ bằng **khoảng $O(b^{d/2})$ cho mỗi hướng** trong trường hợp lý tưởng." |
| **Ví dụ** | "$b=10$, $d=6$: khoảng $\mathbf{10^6}$ so với $\mathbf{2\times10^3}$ **node ở lớp sâu nhất**." |
| **Giới hạn** | "Cần có thể **sinh predecessor**, **biết Goal rõ** và **kiểm tra được điểm gặp**." |

> Kiểm tra: $b^{d/2} = 10^3 = 1000$ mỗi hướng → tổng $2\times10^3$ node ở lớp sâu nhất; so với $b^d = 10^6$. ✔

### 3.21 Tổng hợp tìm kiếm không thông tin (trang 23)

| Thuật toán | Ưu tiên | Tối ưu? | Điểm yếu |
|---|---|---|---|
| **BFS** | Depth thấp | **Nếu cost bằng nhau** | Tốn bộ nhớ |
| **UCS** | $g$ nhỏ | **Có, với điều kiện cost** | Mở rộng rộng |
| **DFS** | Depth cao | **Không** | Lạc sâu, có thể không đầy đủ |
| **DLS** | Depth $\le l$ | **Không** | Chọn khó |
| **IDS** | DLS $l$ tăng dần | **Nếu cost bằng nhau** | Tính lại node tầng nông |
| **Bidirectional** | Hai đầu gặp nhau | Tuỳ thuật toán hai phía | Khó tìm ngược |

### 3.22 Heuristic là gì? (trang 25)

- "$h(n)$ là **ước lượng chi phí tốt nhất** từ node $n$ đến **goal**."
- "**Không bắt buộc phải chính xác** và **cần đủ nhanh để tính**."
- "**Heuristic tốt** giúp **giảm vùng trạng thái mở rộng**."
- "Đối với A\*, các thuộc tính **admissible/consistent** quyết định **đảm bảo tối ưu**."

### 3.23 Heuristic khi tìm đường trên bản đồ (trang 26)

**Đề bài:** "Đi từ thành phố A tới B, đường bộ ngoằn ngoèo."

| # | Nội dung |
|---|---|
| 1 | "$g(n)$: **số km đã thực sự đi** từ A tới $n$." |
| 2 | "$h(n)$: **khoảng cách đường chim bay** từ $n$ đến B." |
| 3 | "**Đường chim bay không vượt quá đường thực ngắn nhất** nếu cost là khoảng cách." |
| 4 | "Nếu mục tiêu là **thời gian**, cần **đổi heuristic sang cận dưới thời gian** phù hợp." |

**Kết quả:** "**Heuristic phải cùng đơn vị với chi phí mà A\* tối ưu**."

### 3.24 Greedy Best-First Search — GBFS (trang 27)

- "Luôn ưu tiên node có **$h(n)$ nhỏ nhất**."
- "**Không quan tâm chi phí đã đi $g(n)$**, có thể **chọn đường vòng tốn kém**."
- "Thường **hướng về đích rất nhanh** nếu heuristic đủ tốt."
- "**Không đảm bảo tối ưu**; **tính đầy đủ phụ thuộc** loại không gian và cơ chế tránh trùng lặp."

### 3.25 Greedy: gần đích không đồng nghĩa rẻ nhất (trang 28)

**Đồ thị:** S, A, B, G với trọng số đọc được: **2, 1, 12, 3**.

**Phân tích:**
- $h(A)=1$, $h(B)=3$, $h(G)=0$.
- **Greedy chọn A trước B.**
- **Nhánh qua A có cost 14.**
- **Nhánh qua B có cost 4.**

### 3.26 Trace Greedy Best-First (trang 29)

**Đề bài:** "$S$ có $A(h=1)$ và $B(h=3)$. Chi phí $S\to A=2$, $A\to G=12$; $S\to B=1$, $B\to G=3$."

| # | Nội dung |
|---|---|
| 1 | "Pop S: frontier $A(h=1)$, $B(h=3)$." |
| 2 | "Pop **A** do $h$ nhỏ hơn." |
| 3 | "Sinh $G(h=0)$ và **pop G** tiếp." |
| 4 | "Trả $S\to A\to G$ **cost 14**, dù **đường tốt hơn cost 4 tồn tại**." |

**Kết quả:** "Greedy dùng $h$ mà **bỏ qua $g$**: **nhanh nhưng không đảm bảo cost tối ưu**."

> Kiểm tra số: $S\to A=2$, $A\to G=12$ → 14 ✔; $S\to B=1$, $B\to G=3$ → 4 ✔.

### 3.27 A* — ý tưởng then chốt (trang 30)

- "Dùng $\mathbf{f(n) = g(n) + h(n)}$ để đánh giá **tổng chi phí dự kiến**."
- "$g(n)$: chi phí đã đi, $h(n)$: ước lượng tốt nhất còn lại."
- "Chọn node có **$f(n)$ nhỏ nhất** → ưu tiên **vừa 'rẻ từ đầu' vừa 'gần đích'**."
- "Dưới điều kiện thích hợp (**$h$ admissible/consistent, cost dương**), A\* **đảm bảo tối ưu**."

### 3.28 UCS vs Greedy vs A* (trang 31)

| Chiến lược | Hàm ưu tiên | Hành vi |
|---|---|---|
| **UCS** | $f(n) = g(n)$ | Duyệt các đường đi theo **cost đã chi** |
| **Greedy** | $f(n) = h(n)$ | Tập trung trạng thái **trông gần goal** |
| **A\*** | $f(n) = g(n) + h(n)$ | **Cân bằng** cost đã đi và cost ước lượng |

### 3.29 A*: tính f(n) và chọn node (trang 32)

**Đề bài:** "Frontier hiện có $A: g=4, h=7$; $B: g=6, h=3$; $C: g=2, h=8$."

| # | Tính | Kết quả |
|---|---|---|
| 1 | $f(A) = 4 + 7$ | $= \mathbf{11}$ |
| 2 | $f(B) = 6 + 3$ | $= \mathbf{9}$ |
| 3 | $f(C) = 2 + 8$ | $= \mathbf{10}$ |
| 4 | Chọn **B ($f=9$)** để mở rộng tiếp | — |

**Kết quả:** "A\* **không nhất thiết chọn $g$ thấp nhất** hoặc **$h$ thấp nhất**."

### 3.30 A* trace đầy đủ trên đồ thị nhỏ (trang 33)

| Bước | Pop | Frontier $(g, h, f)$ | Thao tác |
|---|---|---|---|
| 0 | — | $S(0,3,3)$ | Khởi tạo |
| 1 | S | $A(2,1,3)$; $B(1,2,3)$ | Sinh A, B |
| 2 | A | $B(1,2,3)$; $G(14,0,14)$ | "Xét A trước khi hoà điểm" |
| 3 | B | $G(4,0,4)$ | "**Giảm $g(G)$ từ 14 xuống 4**" |
| 4 | G | — | Kết thúc **cost = 4** |

### 3.31 Admissible heuristic (trang 34)

- "**$h$ là admissible** nếu **không bao giờ lớn hơn chi phí tối ưu thực tới đích**: $\mathbf{h(n) \le h^*(n)}$."
- "Ví dụ trên bản đồ: **khoảng cách đường chim bay là cận dưới của quãng đường thực**."
- "$\mathbf{h(n) = 0}$ cho mọi $n$ **luôn admissible** và **biến A\* thành UCS**."
- "Admissible giúp **A\* tree-search bảo đảm tối ưu** dưới các giả thiết chuẩn."

### 3.32 Kiểm tra admissible bằng một bảng (trang 35)

**Đề bài:** "Biết chi phí tối ưu thật đến Goal: $h^*(A)=7$, $h^*(B)=4$, $h^*(C)=1$."

| # | Nội dung |
|---|---|
| 1 | "$h_1$: $A=5$, $B=4$, $C=0$ → **không vượt $h^*$ ở đâu**." |
| 2 | "$h_2$: $A=9$, $B=3$, $C=1$ → **tại A, $9 > 7$**." |
| 3 | "Vậy **$h_1$ admissible**; **$h_2$ không admissible**." |
| 4 | "Một heuristic **không admissible vẫn có thể may mắn tìm nghiệm tốt**, nhưng **mất bảo đảm**." |

**Kết quả:** "Phải **kiểm tra trên mọi trạng thái**, không chỉ vài mẫu."

### 3.33 Consistent (monotone) heuristic (trang 36)

- "Với **mọi cạnh $n\to n'$**: $\mathbf{h(n) \le c(n,n') + h(n')}$."
- "Kết hợp với $h(goal)=0$, **consistency suy ra admissibility** trong điều kiện phù hợp."
- "**Consistency bảo đảm $f$ không giảm** trên một đường đi."
- "Với **A\* graph search chuẩn**, khi **pop state lần đầu**, $g$ của state là **tối ưu** (khi $h$ consistent)."

### 3.34 Kiểm tra consistency (trang 37)

**Đề bài:** "Có cạnh $A\to B$ chi phí 3; $h(A)=8$; $h(B)=4$."

| # | Nội dung |
|---|---|
| 1 | "Kiểm tra: $8 \le 3+4 = 7$? **Sai**." |
| 2 | "Heuristic này **không consistent** trên cạnh $A\to B$." |
| 3 | "**Sửa $h(A)=7$** → $7 \le 3+4$ **đúng** với cạnh này." |
| 4 | "**Vẫn phải kiểm tra mọi cạnh còn lại** và $h(goal)=0$." |

**Kết quả:** "**Một vi phạm là đủ** kết luận heuristic **không consistent**."

### 3.35 8-puzzle: hamming và Manhattan distance (trang 38)

**Trạng thái hiện tại:**

| 1 | 2 | 3 |
|---|---|---|
| 4 | *(trống)* | 6 |
| 7 | 5 | 8 |

**Trạng thái đích:**

| 1 | 2 | 3 |
|---|---|---|
| 4 | 5 | 6 |
| 7 | 8 | *(trống)* |

| Heuristic | Cách tính | Giá trị |
|---|---|---|
| $h_1$: **ô sai vị trí** | "Hai ô số **5** và **8** sai vị trí" | $\mathbf{h_1 = 2}$ |
| $h_2$: **Manhattan** | "Tile **5**: 1 bước; tile **8**: 1 bước" | $\mathbf{h_2 = 2}$ |

### 3.36 Manhattan distance: một trường hợp khác (trang 39)

**Đề bài:** "State `[1,2,3 / 4,5,6 / 0,7,8]` đến Goal `[1,2,3 / 4,5,6 / 7,8,0]`."

| # | Nội dung |
|---|---|
| 1 | "Số **7** hiện tại $(3,2)$, đích $(3,1)$ → **1 bước**." |
| 2 | "Số **8** hiện tại $(3,3)$, đích $(3,2)$ → **1 bước**." |
| 3 | "Các số còn lại ở đúng chỗ, **tổng Manhattan = 2**." |
| 4 | "**Ô trống (0) không tính vào heuristic**." |

**Kết quả:** "$h(n)=2$ là **cận dưới số lần di chuyển**; **lời giải 2 bước đạt cận đó**."

### 3.37 Thiết kế heuristic tốt (trang 40)

| Tiêu chí | Nội dung |
|---|---|
| **Cận dưới chặt** | "$h$ **càng gần $h^*$ nhưng không vượt $h^*$** càng giúp A\* **mở rộng ít node hơn**." |
| **Chi phí tính toán** | "**Heuristic phức tạp quá** có thể **làm mất lợi ích về thời gian**." |
| **Dominance** | "Nếu $h_2 \ge h_1$ ở **mọi state** và **cả hai admissible** thì **$h_2$ có thông tin mạnh hơn**." |
| **Relaxed problem** | "**Bỏ một số ràng buộc** để giải bài **dễ hơn**; **chi phí tối ưu bài đơn giản là cận dưới**." |

### 3.38 Khi nào A* tốn bộ nhớ? (trang 41)

1. "**Mỗi node chưa mở rộng phải được giữ trong frontier**; **reached cũng chiếm RAM**."
2. "**Vùng $f(n) \le C^*$** có thể chứa **rất nhiều state**."
3. "Nếu bài toán có **branching lớn và đích sâu**, A\* **vẫn có tăng trưởng bộ nhớ cấp số nhân**."
4. "Các biến thể **memory-bounded** và **IDA\*** được dùng khi **RAM hạn chế**."

### 3.39 Weighted A*: đánh đổi tối ưu và tốc độ (trang 42)

- "Hàm ưu tiên: $\mathbf{f_w(n) = g(n) + w \cdot h(n)}$, với $\mathbf{w > 1}$."
- "**Tăng ảnh hưởng heuristic**, thường **tập trung nhanh hơn vào hướng mục tiêu**."
- "**Có thể trả lời giải không tối ưu**; với giả thiết phù hợp **có thể có chặn tỷ lệ chi phí**."
- "**Phù hợp khi giải nhanh quan trọng hơn tối ưu tuyệt đối**."

### 3.40 Weighted A*: cùng dữ liệu, khác ưu tiên (trang 43)

**Đề bài:** "Frontier có $A: g=3, h=4$ và $B: g=6, h=1$."

| # | Tính | Kết quả |
|---|---|---|
| 1 | A\*: $f(A) = 3+4 = 7$, $f(B) = 6+1 = 7$ | **hoà điểm** |
| 2 | Weighted A\* với $w=2$: $f_w(A) = 3 + 2\cdot4$ | $= \mathbf{11}$ |
| 3 | $f_w(B) = 6 + 2\cdot1$ | $= \mathbf{8}$ → **ưu tiên B** |
| 4 | "Do nhấn mạnh $h$, thuật toán **có thể đổi thứ tự duyệt và chi phí trả về**." | — |

**Kết quả:** "**Tăng $w$ không mặc định tốt hơn**; cần **đo trade-off thực nghiệm**."

### 3.41 Nên dùng thuật toán nào? (trang 44)

| Tình huống | Lựa chọn gợi ý | Lý do |
|---|---|---|
| Mọi bước có cùng cost, nghiệm nông | **BFS** | Ít bước nhất |
| Trọng số khác nhau, không có $h$ | **UCS** | Tối ưu theo tổng cost |
| Bộ nhớ ít, chỉ cần nghiệm khả thi | **DFS/DLS** | Lưu ít node hơn |
| Nghiệm chưa biết depth, cost bằng | **IDS** | Ít RAM, vẫn tìm độ sâu thấp |
| Có heuristic tin cậy, cần tối ưu | **A\*** | Kết hợp $g$ và $h$ |
| Ưu tiên tốc độ hơn tối ưu | **Greedy / Weighted A\*** | Ít đảm bảo, có thể nhanh hơn |

### 3.42 Tổng kết chương 3 (trang 45)

1. "**BFS**: FIFO, **ít bước khi cost bằng**. **UCS**: priority theo $g$, **tối ưu cost**."
2. "**DFS**: LIFO, **tiết kiệm RAM nhưng không đảm bảo tối ưu**. **IDS** kết hợp ưu điểm của BFS/DFS."
3. "**Greedy** chọn $h$ nhỏ; **A\*** chọn $g+h$ và **có bảo đảm khi heuristic đáp ứng điều kiện**."
4. "**Admissibility** và **consistency** là **hai tính chất quan trọng** của heuristic."
5. "Khi **so sánh thuật toán** phải **ghi rõ giả định**, **cơ chế xử lý trùng lặp** và **goal test**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Độ phức tạp BFS | $O(b^d)$ | 5 |
| Độ phức tạp UCS | $O(b^{(1+\lfloor C^*/\varepsilon\rfloor)})$ | 13 |
| UCS ví dụ: $S\to A\to G$ | 11 | 10 |
| UCS ví dụ: $S\to B\to C\to G$ | 3 | 10 |
| UCS cập nhật G | 11 → 3 | 11 |
| Ví dụ "vừa sinh Goal" | 12 → 5 | 12 |
| DFS đi sâu | 4 bước vs 2 bước (nhánh B) | 16 |
| DLS $l=2$ với G ở depth 3 | cutoff | 19 |
| IDS số lần lặp | 4 (l=0,1,2,3) | 21 |
| Bidirectional $b=10$, $d=6$ | $10^6$ vs $2\times10^3$ | 22 |
| Greedy: cost qua A | **14** | 28–29 |
| Greedy: cost qua B | **4** | 28–29 |
| $f(A), f(B), f(C)$ | 11, 9, 10 → chọn B | 32 |
| A\* trace | G: 14 → 4 | 33 |
| $h^*(A), h^*(B), h^*(C)$ | 7, 4, 1 | 35 |
| $h_1$ vs $h_2$ | $h_1$ admissible, $h_2$ không | 35 |
| Consistency $A\to B$ | $8 \le 3+4$ sai | 37 |
| 8-puzzle $h_1$ | 2 | 38 |
| 8-puzzle $h_2$ | 2 | 38 |
| Manhattan ví dụ 2 | 2 | 39 |
| Weighted A\* $w=2$ | $f_w(A)=11$, $f_w(B)=8$ | 43 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **BFS chỉ tối ưu theo SỐ BƯỚC khi mọi bước cùng chi phí.** Với trọng số khác nhau, BFS **không** tối ưu.
2. **UCS phải kiểm tra goal test lúc POP**, không phải lúc sinh node — nếu không, kết quả có thể 12 thay vì 5.
3. **DFS không đầy đủ** trên không gian vô hạn hoặc có chu trình nếu không cycle-check.
4. **Cutoff ≠ failure.** DLS trả cutoff nghĩa là "chưa biết", không phải "vô nghiệm".
5. **Greedy có thể tệ hơn nhiều**: 14 so với 4 — gần đích **không** đồng nghĩa rẻ nhất.
6. **Admissible ≠ consistent.** Consistent mạnh hơn (suy ra admissible khi $h(goal)=0$).
7. **Một vi phạm consistency là đủ** để kết luận không consistent.
8. **Không admissible thì mất bảo đảm tối ưu** — có thể vẫn may mắn đúng.
9. **Weighted A\* tăng $w$ không mặc định tốt hơn** — phải đo trade-off.
10. **A\* vẫn tốn bộ nhớ cấp số nhân**; cần memory-bounded hoặc IDA* khi RAM hạn chế.
11. **Heuristic phải cùng đơn vị** với chi phí mà A\* tối ưu (km vs phút).
12. **Ô trống (0) không tính vào Manhattan** — nếu tính, heuristic sai.
13. **So sánh thuật toán phải nêu giả định + cơ chế trùng lặp + goal test** — nếu không, so sánh vô nghĩa.

## Nguồn gốc (Provenance)

- `03_Chien_luoc_tim_kiem_toan_cuc.pdf` — 45 trang PDF; nội dung trang 2–45. Trích xuất tại [`raw/pdf/03_chien_luoc_tim_kiem_toan_cuc.md`](../raw/pdf/03_chien_luoc_tim_kiem_toan_cuc.md).
- Dòng nhận dạng: `CSC14003 · Cơ sở Trí tuệ nhân tạo | Lecture 02-P2 · Global Search`.

## Chủ đề liên quan (Related)

- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
- [04 — Tìm kiếm cục bộ (Local Search)](04_tim-kiem-cuc-bo.md)
- [06 — Hàm heuristic](06_ham-heuristic.md)
- [07 — Minimax và Alpha-Beta](07_minimax-alpha-beta.md)
