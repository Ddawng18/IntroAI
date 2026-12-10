---
source: AIMA 2nd edition, Chapters 3-5 (PDF pages 88-189 / book pages 59-160)
topics: [facts, complexities, constants, numeric data, complexity bounds, examples]
last_processed: 2026-12-09
---

# Dữ kiện & số liệu — Facts g2 (Chương 3–5)

Every complexity bound, constant, count and quantitative example stated in Chapters 3–5, with the page it comes from. Pages are **PDF pages** (book page = PDF page − 29). "Sách" abbreviates the raw chapter file; `03_` = `03_solving_problems_by_searching.md`, `04_` = `04_informed_search.md`, `05_` = `05_constraint_satisfaction.md`.

## Chương 3 — Solving Problems by Searching

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Trạng thái vacuum world hai ô | `2 × 2^2 = 8` | 03_, trang 93 |
| Trạng thái vacuum world `n` vị trí | `n · 2^n` | 03_, trang 93 |
| Trạng thái đến được của 8-puzzle | `9!/2 = 181,440` | 03_, trang 95 |
| Trạng thái của 15-puzzle | khoảng 1.3 nghìn tỉ | 03_, trang 95 |
| Trạng thái của 24-puzzle | khoảng `10^25` | 03_, trang 95 |
| Số dãy của 8-queens (phát biểu ngây thơ) | `64 · 63 · … · 57 ≈ 1.8 × 10^14` | 03_, trang 96 |
| Không gian trạng thái 8-queens (phát biểu cải tiến) | 2,057 | 03_, trang 96 |
| Trạng thái 8-queens phát biểu ngây thơ với 100 hậu | khoảng `10^400` | 03_, trang 96 |
| Số thành phố bản đồ Romania | 20 | 03_, trang 96 |
| Diameter của state space Romania | 9 bước | 03_, trang 106 |
| `ℓ` khả dĩ suy ra từ số thành phố | 19 | 03_, trang 106 |
| Độ phức tạp thời gian BFS | `O(b^{d+1})` | 03_, trang 103, 110 |
| Độ phức tạp bộ nhớ BFS | `O(b^{d+1})` (bằng thời gian, cộng một node gốc) | 03_, trang 103 |
| Tổng số node BFS sinh ra (worst case) | `b + b^2 + … + b^d + (b^{d+1} − b)` | 03_, trang 103 |
| BFS: độ sâu 2 (`b=10`, 10^4 node/s, 1000 byte/node) | 1,100 node; 0.11 giây; 1 megabyte | 03_, trang 103 |
| BFS: độ sâu 4 | 111,100 node; 11 giây; 106 megabytes | 03_, trang 103 |
| BFS: độ sâu 6 | `10^7` node; 19 phút; 10 gigabytes | 03_, trang 103 |
| BFS: độ sâu 8 | `10^9` node; 31 giờ; 1 terabyte | 03_, trang 103 |
| BFS: độ sâu 10 | `10^11` node; 129 ngày; 10 terabytes | 03_, trang 103 |
| BFS: độ sâu 12 | `10^13` node; 35 năm; 10 petabytes | 03_, trang 103 |
| BFS: độ sâu 14 | `10^15` node; 3,523 năm; 1 exabyte | 03_, trang 103 |
| Giả định của bảng Figure 3.11 | `b = 10`; 10,000 node/giây; 1000 byte/node | 03_, trang 103 |
| Độ phức tạp UCS | `O(b^{1+⌊C*/ε⌋})` thời gian và bộ nhớ | 03_, trang 104, 110 |
| Điều kiện complete/optimal của UCS | mọi step cost `≥ ε > 0` | 03_, trang 104 |
| Độ phức tạp thời gian DFS | `O(b^m)` | 03_, trang 106, 110 |
| Bộ nhớ DFS | `bm + 1` node | 03_, trang 105, 110 |
| Bộ nhớ của backtracking variant | `O(m)` (một mô tả trạng thái và `O(m)` hành động) | 03_, trang 105 |
| DFS ở `d = 12` so với BFS | 118 kilobytes thay vì 10 petabytes (ít hơn 10 tỉ lần) | 03_, trang 105 |
| Độ phức tạp DLS | thời gian `O(b^ℓ)`, bộ nhớ `O(bℓ)` | 03_, trang 106, 110 |
| Công thức `N(IDS)` | `(d)b + (d − 1)b^2 + … + (1)b^d` | 03_, trang 107 |
| Độ phức tạp IDS | `O(b^d)` thời gian và bộ nhớ | 03_, trang 107, 110 |
| Công thức `N(BFS)` | `b + b^2 + … + b^d + (b^{d+1} − b)` | 03_, trang 107 |
| Bidirectional: `d = 6`, `b = 10` | 22,200 node sinh (BFS chuẩn: 11,111,100) | 03_, trang 109 |
| Độ phức tạp bidirectional | `O(b^{d/2})` thời gian và bộ nhớ | 03_, trang 109, 110 |
| Grid: leaf của cây so với trạng thái phân biệt | `4^d` leaf vs khoảng `2d^2` trạng thái | 03_, trang 111 |
| Grid với `d = 20` | khoảng một nghìn tỉ node nhưng khoảng 800 trạng thái phân biệt | 03_, trang 111 |
| State space `d + 1` trạng thái (Figure 3.18a) | cây tương ứng có `2^d` leaf | 03_, trang 111 |
| Belief state đến được (vacuum world tất định, sensorless) | 12 | 03_, trang 114 |
| Tổng số belief state của vacuum world | `2^8 = 256` | 03_, trang 114 |
| Belief state space tổng quát | `2^S` với `S` trạng thái vật lý | 03_, trang 114 |
| Số hành động của vacuum world | 3 (Left, Right, Suck) | 03_, trang 94, 113 |
| Số bước của lời giải 8-puzzle trong Figure 3.4 | 26 bước (theo Chapter 4) | 03_, trang 95 |
| Hệ số khác biệt giữa đo bằng node sinh và node mở rộng | tối đa `b` lần | 03_, trang 101 |
| Số bài tập chương 3 | 19 (Exercise 3.1–3.19) | 03_, trang 118–122 |

## Chương 4 — Informed Search and Exploration

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| `h_SLD(In(Arad))` | 366 | 04_, trang 124 |
| `h_SLD` của các thành phố (Figure 4.1) | Arad 366, Bucharest 0, Craiova 160, Drobeta 242, Eforie 161, Fagaras 176, Giurgiu 77, Hirsova 151, Iasi 226, Lugoj 244, Mehadia 241, Neamt 234, Oradea 380, Pitesti 100, Rimnicu Vilcea 193, Sibiu 253, Timisoara 329, Urziceni 80, Vaslui 199, Zerind 374 | 04_, trang 124 |
| Chênh lệch đường greedy so với đường tối ưu | 32 km (Sibiu–Fagaras dài hơn Rimnicu Vilcea–Pitesti) | 04_, trang 125 |
| Độ phức tạp greedy best-first | `O(b^m)` thời gian và bộ nhớ | 04_, trang 126 |
| `f` của Bucharest khi xuất hiện trên fringe | `450 = 450 + 0` | 04_, trang 127–128 |
| `f` của Pitesti | `417 = 317 + 100` | 04_, trang 127–128 |
| `f` của Bucharest qua Pitesti | `418 = 418 + 0` | 04_, trang 128 |
| `f` của Sibiu từ Arad | `393 = 140 + 253` | 04_, trang 127 |
| `f` của Fagaras từ Sibiu | `415 = 239 + 176` | 04_, trang 127 |
| `f` của Rimnicu Vilcea từ Sibiu | `413 = 220 + 193` | 04_, trang 127 |
| `f` của Oradea từ Sibiu | `646 = 280 + 366` | 04_, trang 127 |
| `f` của Craiova từ Rimnicu Vilcea | `526 = 366 + 160` | 04_, trang 127 |
| `f` của Sibiu từ Rimnicu Vilcea | `553 = 300 + 253` | 04_, trang 127 |
| `f` của Sibiu từ Fagaras | `591 = 338 + 253` | 04_, trang 127 |
| `f` của Craiova / Sibiu từ Pitesti | `615 = 455 + 160`, `607 = 414 + 193` | 04_, trang 128 |
| Các contour minh hoạ (Figure 4.4) | `f = 380`, `f = 400`, `f = 420` | 04_, trang 130 |
| Điều kiện tăng trưởng dưới hàm mũ của A\* | `\|h(n) − h*(n)\| ≤ O(log h*(n))` | 04_, trang 130 |
| Chi phí lời giải trung bình 8-puzzle | khoảng 22 bước | 04_, trang 134 |
| Branching factor 8-puzzle | khoảng 3 | 04_, trang 134 |
| Số trạng thái phải xem khi vét cạn độ sâu 22 | `3^22 ≈ 3.1 × 10^19` | 04_, trang 134 |
| Hệ số giảm nhờ theo dõi trạng thái lặp | khoảng 170,000 | 04_, trang 134 |
| Trạng thái phân biệt của 8-puzzle | `9!/2 = 181,440` | 04_, trang 134 |
| Trạng thái của 15-puzzle (theo Ch.4) | khoảng `10^13` | 04_, trang 134 |
| `h1` của start state Figure 4.7 | 8 (cả 8 ô sai vị trí) | 04_, trang 135 |
| `h2` của start state Figure 4.7 | `3 + 1 + 2 + 2 + 2 + 3 + 3 + 2 = 18` | 04_, trang 135 |
| Chi phí lời giải thật của instance Figure 4.7 | 26 bước | 04_, trang 134–135 |
| Effective branching factor: 52 node ở độ sâu 5 | `b* = 1.92` | 04_, trang 135 |
| Số bài toán trong thực nghiệm Figure 4.8 | 1200 (100 cho mỗi độ dài chẵn 2..24) | 04_, trang 135 |
| Search cost IDS theo `d` = 2,4,6,8,10,12 | 10; 112; 680; 6,384; 47,127; 3,644,035 | 04_, trang 136 |
| Search cost A\*(`h1`) theo `d` = 2..14 | 6; 13; 20; 39; 93; 227; 539 | 04_, trang 136 |
| Search cost A\*(`h2`) theo `d` = 2..14 | 6; 12; 18; 25; 39; 73; 113 | 04_, trang 136 |
| `b*` của IDS theo `d` = 2..12 | 2.45; 2.87; 2.73; 2.80; 2.79; 2.78 | 04_, trang 136 |
| `b*` của A\*(`h1`) theo `d` = 2..14 | 1.79; 1.48; 1.34; 1.33; 1.38; 1.42; 1.44 | 04_, trang 136 |
| `b*` của A\*(`h2`) theo `d` = 2..14 | 1.79; 1.45; 1.30; 1.24; 1.22; 1.24; 1.23 | 04_, trang 136 |
| Mức hiệu quả A\*(`h2`) so với IDS ở độ dài 14 | 30,000 lần | 04_, trang 136 |
| Giảm node với combined pattern database (15-puzzle) | 1000 lần | 04_, trang 139 |
| Giảm node với disjoint pattern databases (15-puzzle) | 10,000 lần | 04_, trang 139 |
| Speedup của disjoint database với 24-puzzle | khoảng một triệu lần | 04_, trang 139 |
| Số bài toán con độc lập khi nới lỏng 8-puzzle | 8 | 04_, trang 138 |
| Số successor mỗi trạng thái 8-queens (complete-state) | `8 × 7 = 56` | 04_, trang 141 |
| `h` của trạng thái Figure 4.12(a) / của successor tốt nhất | 17 / 12 | 04_, trang 141 |
| Số bước từ Figure 4.12(a) tới trạng thái `h = 1` | 5 bước | 04_, trang 142 |
| Hill climbing: kẹt / giải được (8-queens, khởi đầu ngẫu nhiên) | 86% / 14% | 04_, trang 142 |
| Hill climbing: số bước trung bình khi thành công / khi kẹt | 4 / 3 | 04_, trang 142 |
| Kích thước state space 8-queens | `8^8 ≈ 17 triệu` | 04_, trang 142 |
| Giới hạn 100 sideways move: tỉ lệ giải | 14% → 94% | 04_, trang 142 |
| Số bước trung bình khi có sideways (thành công / thất bại) | 21 / 64 | 04_, trang 142 |
| Random-restart: `p ≈ 0.14` ⇒ số vòng kỳ vọng | khoảng 7 (6 thất bại + 1 thành công) | 04_, trang 142 |
| Random-restart: số bước kỳ vọng (không sideways) | khoảng 22 | 04_, trang 142 |
| Random-restart có sideways: số vòng / số bước | `1/0.94 ≈ 1.06` vòng; khoảng 25 bước | 04_, trang 143 |
| Ba triệu hậu bằng random-restart | dưới một phút | 04_, trang 143 |
| Xác suất nhận bước xấu của simulated annealing | `e^{ΔE/T}` | 04_, trang 145 |
| Bài toán ba sân bay: số chiều | 6 (`x1,y1,x2,y2,x3,y3`) | 04_, trang 150 |
| Bài toán ba sân bay: số successor khi discretize `±δ` | 12 | 04_, trang 150 |
| Kích thước Hessian | `n^2` phần tử | 04_, trang 151 |
| GA: số bit cho một trạng thái 8-queens | `8 × log2 8 = 24` bit | 04_, trang 146 |
| GA: fitness của lời giải 8-queens | 28 cặp không tấn công | 04_, trang 147 |
| GA: fitness của bốn cá thể trong Figure 4.15 | 24, 23, 20, 11 | 04_, trang 147 |
| GA: xác suất crossover point rơi giữa một chữ số (mã 24 bit) | 2/3 | 04_, trang 147 |
| Online DFS: số lần đi qua mỗi cạnh (worst case) | đúng 2 lần | 04_, trang 155 |
| Random walk: xác suất quay lại điểm xuất phát trên lưới 3-D | khoảng 0.3405 | 04_, trang 156 |
| LRTA\*: số bước worst case để khám phá `n` trạng thái | `O(n^2)` | 04_, trang 157 |
| Số bài tập chương 4 | 18 (Exercise 4.1–4.18) | 04_, trang 163–165 |

## Chương 5 — Constraint Satisfaction Problems

| Dữ kiện | Giá trị | Nguồn |
|---|---|---|
| Số biến của CSP tô màu Australia | 7 (`WA, NT, Q, NSW, V, SA, T`) | 05_, trang 167 |
| Domain của mỗi biến Australia | `{red, green, blue}` | 05_, trang 167 |
| Cặp giá trị hợp lệ cho `WA` và `NT` | 6 cặp có thứ tự | 05_, trang 167 |
| Một lời giải của bài toán tô màu | `{WA=red, NT=green, Q=red, NSW=green, V=red, SA=blue, T=red}` | 05_, trang 167 |
| Số complete assignment khi domain lớn nhất là `d` | `O(d^n)` | 05_, trang 168 |
| Domain của `Q1..Q8` trong CSP 8-queens | `{1,2,3,4,5,6,7,8}` | 05_, trang 168 |
| Ràng buộc lịch trình mẫu | `StartJob1 + 5 ≤ StartJob3` | 05_, trang 168 |
| Cryptarithmetic mẫu | `TWO + TWO = FOUR`; `AllDiff(F,T,U,W,R,O)`; biến phụ `X1, X2, X3` | 05_, trang 169 |
| Số lá của cây tìm kiếm CSP ngây thơ | `n! · d^n` (so với `d^n` complete assignment) | 05_, trang 170 |
| Bậc (degree) của `SA` / các biến khác / `T` | 5 / 2 hoặc 3 / 0 | 05_, trang 173 |
| Mức cải thiện của MRV so với backtracking đơn giản | 3 đến 3,000 lần | 05_, trang 173 |
| Độ phức tạp AC-3 (worst case) | `O(n^2d^3)` | 05_, trang 175 |
| Độ phức tạp AC-4 | `O(n^2d^2)` | 05_, trang 175 |
| Số cung tối đa của một binary CSP | `O(n^2)` | 05_, trang 175 |
| Số lần một cung `(Xk, Xi)` được đưa lại vào queue | tối đa `d` lần | 05_, trang 175 |
| Thời gian kiểm tra một cung | `O(d^2)` | 05_, trang 175 |
| Giải CSP strongly `n`-consistent không cần backtracking | `O(nd)` | 05_, trang 176 |
| `atmost(10, PA1..PA4)` với domain `{3,4,5,6}` | không thể thoả (tổng min = 12 > 10) | 05_, trang 177 |
| `atmost(10, PA1..PA4)` với domain `{2,3,4,5,6}` | xoá 5 và 6 khỏi mỗi domain | 05_, trang 177 |
| Sức chứa Flight 271 / Flight 272 | `[0, 165]` / `[0, 385]` | 05_, trang 177 |
| Ràng buộc `Flight271 + Flight272 ∈ [420, 420]` | domain thành `[135, 165]` và `[255, 385]` | 05_, trang 177 |
| Conflict set của `SA` trong ví dụ | `{Q, NSW, V}` | 05_, trang 177 |
| Thứ tự biến của ví dụ chronological backtracking | `Q, NSW, V, T, SA, WA, NT` | 05_, trang 177 |
| Công thức cập nhật conflict set | `conf(Xi) ← conf(Xi) ∪ conf(Xj) − {Xi}` | 05_, trang 179 |
| Min-conflicts trên million-queens | trung bình 50 bước (không tính gán ban đầu) | 05_, trang 180 |
| Min-conflicts cho Hubble Space Telescope | ba tuần → khoảng 10 phút | 05_, trang 180 |
| Min-conflicts: 3,000,000 queens | dưới một phút (Sosic & Gu, ghi ở Notes) | 05_, trang 186 |
| Work khi chia thành component kích thước `c` | `O(d^c · n/c)` thay vì `O(d^n)` | 05_, trang 181 |
| Boolean CSP `n = 80` chia bốn bài toán `c = 20` | từ "lifetime of the universe" xuống dưới một giây | 05_, trang 181 |
| Thời gian giải CSP dạng cây | `O(nd^2)` | 05_, trang 182 |
| Thời gian cutset conditioning với cutset `c` | `O(d^c · (n − c)d^2)` | 05_, trang 183 |
| Kích thước cutset worst case | `n − 2` | 05_, trang 183 |
| Số lời giải của bài toán con 3 biến (tree decomposition) | 6 | 05_, trang 184 |
| Tree width của một decomposition | một nhỏ hơn kích thước bài toán con lớn nhất | 05_, trang 184 |
| Thời gian giải khi tree width `w` | `O(n d^{w+1})` | 05_, trang 184 |
| Hypertree width `w` (Notes) | `O(n^{w+1} log n)` | 05_, trang 187 |
| Median consistency checks (Figure 5.5), token trích xuất | 4-coloring: `>1,000K`, `>1,000K`, `<60`, `16`; n-Queens: `>40,000K`, `13,500K`, `>40,000K`, `817K`; Zebra: `3,859K`, `351K`, `0.5K`; Random 1: `415K`, `3K`, `26K`, `2K`; Random 2: `942K`, `27K`, `771K`, `15K` | 05_, trang 172 |
| Số lần chạy lấy median của Figure 5.5 | 5 runs | 05_, trang 172 |
| Số bài tập chương 5 | 13 (Exercise 5.1–5.13) | 05_, trang 187–189 |
| Năm công bố của four-colour conjecture / chứng minh | 1852 (Guthrie) / 1977 (Appel & Haken) | 05_, trang 185 |

## Ghi chú về độ tin cậy (Reliability notes)

- **Figure 4.8 (Ch. 4)**: the extraction scatters the values across lines; the assignment to rows `d = 2..14` and to the IDS / A\*(h1) / A\*(h2) groups above follows the reading order. The IDS `b*` at `d = 6` is OCR'd "2.73" and is marked uncertain; the IDS entry for `d = 14` is blank in the source ("—").
- **Figure 5.5 (Ch. 5)**: the column alignment is destroyed by the extraction, so the numbers are recorded per problem in reading order and **not** attributed to individual algorithm columns. Caption facts (5 runs, median, "K" units, min-conflicts not run on the two random problems) are reliable and are stated in the topic file.
- **Missing numbers**: the worked comparison of `N(IDS)` vs `N(BFS)` for `b = 10`, `d = 5` (Ch. 3, trang 108) is not present in the extraction; the displayed Newton formula and the three-airport gradient expression (Ch. 4, trang 150–151) are likewise lost.
- OCR corrections applied throughout: `loz5`/`lo 2 5` → `10^25`; `10400` → `10^400`; `3 1 hours` → 31 hours; `10 1 terabytes` → 10 terabytes; `O(bdsl)` → `O(b^{d+1})`; `O(be)` → `O(b^ℓ)`; `O(bl)` → `O(bℓ)`; `0(b1+LC*/'l)` → `O(b^{1+⌊C*/ε⌋})`; `~(b~/~)` → `O(b^{d/2})`; `0(n2)` → `O(n^2)`; `O(dC . (n - c)d` → `O(d^c · (n − c)d^2)`; `O(ndW+')` → `O(n d^{w+1})`; `1i0.94` → `1/0.94`; `eAEIT` → `e^{ΔE/T}`; `%queens`/`&queens` → 8-queens; `&puzzle`/`%-puzzle` → 8-puzzle.
