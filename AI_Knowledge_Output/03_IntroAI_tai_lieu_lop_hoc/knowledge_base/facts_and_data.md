---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [số liệu, dữ kiện, tham số, bảng tra cứu]
last_processed: 2026-12-09
---

# Facts & Data — Cơ sở Trí tuệ nhân tạo (CSC14003)

## 1. Số liệu nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp PDF | 8 |
| Tổng số trang PDF | 274 |
| Tổng ký tự trích xuất | 102.661 |
| Tổng dung lượng | 5.762.725 byte |
| Số trang gần như trống | 4 |
| Số chương/bài | 5 (Ch.1, 2, 3 toàn cục, 3 cục bộ, 4 CSP/Heuristic/Minimax, 5 Logic) |

## 2. Mốc thời gian & nhân vật (tệp 01)

| Năm | Sự kiện | Trang |
|---|---|---|
| 1943–1956 | Mô hình neuron; hội thảo Dartmouth | 24 |
| **1950** | **Alan Turing** — Turing Test | 25 |
| **1952** | **Arthur Samuel** — chương trình chơi cờ caro | 25 |
| **1955** | **John McCarthy** — thuật ngữ AI | 25 |
| **1956** | **Ngành AI khai sinh tại Dartmouth** — Newell, Simon | 25 |
| **1958** | **LIPS** (gần như chắc chắn là LISP) | 25 |
| **1959** | **Arthur Samuel** — Machine Learning | 25 |
| **1961** | **Robot Unimate** | 25 |
| **1965** | **Edward Feigenbaum** — Expert system | 25 |
| **1966** | **Joseph Weizenbaum** — ELIZA | 25 |
| **1968** | **Alexey Ivakhnenko** — Deep Learning | 25 |
| **1973** | **James Lighthill** — AI winter I | 25 |
| **1979** | **Hiệp hội Trí tuệ Nhân tạo Hoa Kỳ** (AAAI) | 25 |
| **1980** | **XCON** | 26 |
| **1980–1981** | **Dự án máy tính thế hệ 5** | 26 |
| **1985** | **AARON** | 26 |
| **1986** | **Ernst Dickmanns** — self-driving car | 26 |
| **1987** | **Alacrity** / LISP phá sản → **AI winter II** | 26 |
| **1997** | **Deep Blue** — IBM | 26 |
| **2010** | **Xbox 360 Kinect** — Microsoft | 26 |
| **2011** | **Watson** (IBM) · **Siri** (Apple) | 26 |
| **2016** | **Robot Sophia** — Hanson Robotics | 26 |
| **2020** | **GPT-3 (•)** — OpenAI | 26 |
| **2022** | **ChatGPT** — OpenAI | 26 |

## 3. Số liệu tìm kiếm (tệp 02)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số giai đoạn giải quyết bài toán | 4 | 3 |
| Số thành phần bài toán tìm kiếm | 6 | 5 |
| $g(A\to S\to F\to B)$ | 450 | 8 |
| $g(A\to S\to R\to P\to B)$ | 418 | 8 |
| Chênh lệch | 32 | 8 |
| Số trạng thái vacuum world 2 ô | $2\times2^2 = 8$ | 13 |
| Path cost vacuum ví dụ | 3 | 14 |
| Path cost 8-puzzle ví dụ | 2 | 16 |
| Nghiệm 4-queens | $[2,4,1,3]$ | 18 |
| Tháp Hà Nội: số bước | $2^n-1$ | 19 |
| $n=2$ | 3 bước | 19 |
| $n=3$ | 7 bước | 19 |
| Cây tìm kiếm 2 node G | $g=4$ và $g=6$ | 22 |
| Cost hai đường tới C | 12 vs 5 | 27 |
| Tổng node $b=3$, $d=4$ | **121** | 30 |
| Tổng node $b=10$, $d=4$ | **11.111** | 30 |

## 4. Số liệu tìm kiếm toàn cục (tệp 03)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| BFS: độ phức tạp | $O(b^d)$ | 5 |
| UCS: độ phức tạp | $O(b^{(1+\lfloor C^*/\varepsilon\rfloor)})$ | 13 |
| UCS ví dụ 1 | $S\to A\to G = 11$; $S\to B\to C\to G = 3$ | 10 |
| UCS ví dụ 2 | G: 12 → 5 | 12 |
| DFS: nhánh A 4 bước vs nhánh B 2 bước | — | 16 |
| DLS $l=2$, Goal depth 3 | cutoff | 19 |
| IDS: số lần lặp | 4 | 21 |
| Bidirectional $b=10$, $d=6$ | $10^6$ vs $2\times10^3$ | 22 |
| Greedy: cost qua A | 14 | 28–29 |
| Greedy: cost qua B | 4 | 28–29 |
| A\*: $f(A),f(B),f(C)$ | 11, 9, 10 → chọn B | 32 |
| A\* trace | G: 14 → 4 | 33 |
| $h^*(A),h^*(B),h^*(C)$ | 7, 4, 1 | 35 |
| Consistency $A\to B$ | $8 \le 3+4$ sai | 37 |
| 8-puzzle $h_1$, $h_2$ | 2, 2 | 38 |
| Manhattan ví dụ 2 | 2 | 39 |
| Weighted A\* $w=2$ | $f_w(A)=11$, $f_w(B)=8$ | 43 |

## 5. Số liệu tìm kiếm cục bộ (tệp 03_Local_Search_TV)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| 4-queens: không gian | $4^4 = 256$ | 11 |
| 4-queens: số lân cận | $4\times3 = 12$ | 11, 18 |
| $h$ ban đầu $(1,1,1,1)$ | 6 | 12 |
| Đường đi $h$ thành công | 6 → 3 → 1 → 0 | 16 |
| 3 điểm khởi tạo | 4→2→1; 4→1; 6→3→1→0 | 22 |
| HC: thời gian / bộ nhớ | $O(I\times b\times C)$ / $O(S)$ | 18 |
| RR: thời gian / xác suất | $O(r\times I\times b\times C)$ / $1/p$ | 23 |
| SA: thời gian / bộ nhớ | $O(I\times C)$ / $O(S)$ | 29 |
| SA: $\alpha$ ví dụ | 0,95 | 27, 30 |
| SA: $T_0$ ví dụ TSP | 1000 | 30 |
| SA: $\Delta E$ ví dụ | 20 | 30 |
| SA: $P$ tại $T=1000$ | $e^{-0{,}02}\approx0{,}98$ | 31 |
| SA: $P$ tại $T=5$ | $e^{-4}\approx0{,}018$ | 31 |
| GA: thời gian / bộ nhớ | $O(G\times P\times(C+m))$ / $O(P\times m)$ | 40 |
| Knapsack: sức chứa | 15 kg | 36 |
| Knapsack: A/B/C/D | 2/3/4/10 kg; \$20/\$30/\$40/\$60 | 36 |
| Knapsack: fitness | 80, 70, 0, 40 | 38 |
| Knapsack: sau đột biến | `1110`, 9 kg, \$90 | 39 |
| Local Beam: thời gian / bộ nhớ | $O(I\times[k b C + k b\log(kb)])$ / $O(k\times b\times S)$ | 49 |
| Job Scheduling: thời gian job | 5, 3, 2 giờ | 45 |
| Job Scheduling: $K$ | 2 | 45 |
| Job Scheduling: điểm phạt $S_1,S_2$ | 6, 10 | 46 |
| Job Scheduling: số lân cận | 5 | 47 |
| Job Scheduling: nghiệm tối ưu | phạt 0 | 48 |

## 6. Số liệu CSP (tệp 04_CSP)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số thành phần CSP | 3 | 3 |
| Ví dụ cơ bản | 3 biến, miền 1..3 | 4 |
| Tô màu | 4 vùng, 3 màu, 5 ràng buộc | 5 |
| Xếp lịch thi | 3 môn, 3 ca, 4 ràng buộc | 7 |
| Sudoku | 81 biến, 3 nhóm ràng buộc | 10 |
| Số bài toán CSP liệt kê | 13 | 12 |
| SEND+MORE | 8 chữ, 4 biến nhớ, $9567+1085=10652$ | 14 |
| Node consistency ví dụ | $D_X=\{1..5\}, X>2 \to \{3,4,5\}$ | 15 |
| AC-3 | 7 bước | 17 |

## 7. Số liệu heuristic (tệp 04_HeuristicFunction)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| $h_1$ ví dụ | 8 | 6 |
| $d_1, d_2, d_3$ | 3, 1, 2 | 7 |
| EBF | $N = 1 + b^* + \dots + b^{*d}$ | 10 |
| Relaxed | $C^*_{relaxed} \le C^*_{original}$ | 11 |

## 8. Số liệu Minimax / Alpha-Beta (tệp 04_MiniMax)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Minimax đơn giản | $\min(3,5)=3$; $\min(2,9)=2$; $\max(3,2)=3$ | 9 |
| Cây Minimax | lá 3,12,8 / 2,4,6 / 14,5,2 → MIN 3,2,2 → MAX **3** | 11 |
| Số điều kiện bảo đảm | 5 | 12 |
| Độ phức tạp Minimax | $O(b^d)$ | 13 |
| Số giả định cổ điển | 6 | 14 |
| $\alpha,\beta$ ví dụ | $\alpha=3$, $\beta=2$ → prune | 16 |
| $\alpha$–$\beta$ xấu / lý tưởng | $O(b^d)$ / $O(b^{d/2})$ | 19 |
| Expectimax $V(A)$ / $V(B)$ | 6 / 7,5 → chọn B | 25 |
| Expectimax ví dụ 2 | $E=[6,4,5]$ → **6** | 26 |

## 9. Số liệu logic (tệp 05)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số mục đích của logic | 4 | 2 |
| Số phép toán | 6 | 7 |
| Số dòng bảng chân trị | 4 | 8 |
| Số luật tương đương | 6 | 9 |
| Số phương pháp kiểm tra hợp lệ | 3 | 16–17 |
| Số ví dụ Sound/Unsound | 3 | 13–15 |
| Số quy tắc suy diễn | 5 | 21 |
| Số loại Horn Clause | 3 | 22 |
| Số vòng Forward Chaining VD1 | 3 | 26 |
| Số bước chuyển CNF | 4 | 33 |
| CNF ví dụ cuối | $P \vee \neg R$ | 34 |
| Số phép gán $n$ biến | $2^n$ | 38 |
| DPLL ví dụ | $P=F, Q=T, R=T$ | 40 |
| Số thành phần FOL | 6 | 43 |
| Số bước FOL → Clause Form | 7 gạch đầu dòng | 45 |

## 10. Bảng viết tắt tệp nguồn dùng trong KB

| Ký hiệu | Tệp |
|---|---|
| **01** | `01_Tong_quan_AI.pdf` |
| **02** | `02_Bieu_dien_bai_toan_tim_kiem.pdf` |
| **03** | `03_Chien_luoc_tim_kiem_toan_cuc.pdf` |
| **LS** | `03_Local_Search_TV.pdf` |
| **CSP** | `04_CSP.pdf` |
| **04HS** | `04_HeuristicFunction.pdf` |
| **MM** | `04_MiniMax-Alpha-Beta.pdf` |
| **SL** | `05_Suy_luan_chac_chan.pdf` |
