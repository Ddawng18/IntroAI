---
source: 03_Local_Search_TV.pdf (51 trang PDF), bài giảng CSC14003 · Chương 3 — Các chiến lược tìm kiếm cục bộ
topics: [local search, hill climbing, random restart, simulated annealing, genetic algorithm, local beam search, 4-queens, TSP, knapsack, job scheduling]
last_processed: 2026-12-09
---

# 04 — Các chiến lược tìm kiếm cục bộ (Local Search)

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa chương 3 | Các chiến lược tìm kiếm cục bộ |
| 2 | Khi lời giải quan trọng hơn đường đi | Mê cung (cần đường đi) vs lập lịch giao hàng (cần lời giải) |
| 3 | Tìm kiếm cục bộ — định nghĩa, ý tưởng, đặc điểm | Di chuyển liên tục sang lân cận tốt hơn; 3 đặc điểm |
| 4 | Bốn thành phần của tìm kiếm cục bộ | $x$, $N(x)$, $f(x)$, điều kiện dừng |
| 5 | Trực giác: không gian có nhiều điểm tối ưu | Cải thiện cục bộ ≠ tối ưu toàn cục |
| 6 | Tìm kiếm toàn cục và tìm kiếm cục bộ | Bảng so sánh 6 dòng |
| 7 | Phương pháp chung | 5 bước + exploitation vs exploration |
| 8 | (Trang phân cách) | Thuật toán leo đồi (Hill Climbing) |
| 9 | Ý tưởng Hill Climbing | Quy tắc quyết định; tham lam + thiển cận |
| 10 | Các bước thực hiện | Mã giả + 4 bước |
| 11 | Bài toán 4 quân hậu | $4^4=256$ trạng thái, 12 lân cận, $h$ = số cặp tấn công |
| 12 | Bước 1–2: khởi tạo và khám phá lân cận | $x_0=(1,1,1,1)$, $h=6$; bảng 4 ứng viên |
| 13 | Bước 3: lựa chọn bước đi | $h$: 6 → 3 |
| 14 | Bước 4: lặp | $x_2=(1,1,4,2)$, $h$: 3 → 1 |
| 15 | Bước 4 (tiếp) | $x_3=(3,1,4,2)$, $h$: 1 → 0 |
| 16 | Giá trị $h$ giảm nghiêm ngặt | Đường đi 6 → 3 → 1 → 0 |
| 17 | Vì sao Hill Climbing mắc kẹt? | 3 nguyên nhân: cực trị cục bộ, vùng bằng phẳng, sống núi hẹp |
| 18 | Độ phức tạp, ưu điểm, hạn chế | $O(I\times b\times C)$, $O(S)$ |
| 19 | Ba biến thể Hill Climbing | Stochastic, First-Choice, Random-Restart |
| 20 | (Trang phân cách) | Random Restart / Multi-start Hill Climbing |
| 21 | Ý tưởng và quy trình Random Restart | 5 bước; best-so-far |
| 22 | 4 hậu với ba điểm khởi tạo | 2 lần kẹt $h=1$, 1 lần đạt $h=0$ |
| 23 | Độ phức tạp Random Restart | $O(r\times I\times b\times C)$; $1/p$ |
| 24 | (Trang phân cách) | Simulated Annealing |
| 25 | Ý tưởng SA | Nhiệt độ cao/thấp; chấp nhận đi lùi |
| 26 | Quy tắc chấp nhận phương án mới | Năng lượng $E$, nhiệt độ $T$ |
| 27 | Các bước thực hiện và lịch giảm nhiệt | 5 bước; $T\leftarrow\alpha T$ |
| 28 | Tiêu chuẩn Metropolis | $P=e^{-\Delta E/T}$; nhận xét |
| 29 | Độ phức tạp SA | $O(I\times C)$, $O(S)$ |
| 30 | Ví dụ TSP (bước 1–2) | $T=1000$, $\alpha=0.95$, $\Delta E=20$ |
| 31 | Ví dụ TSP (bước 3–4) | $P\approx0{,}98$ ở $T=1000$; $P\approx0{,}018$ ở $T=5$ |
| 32 | (Trang phân cách) | Thuật toán di truyền (GA) |
| 33 | Ý tưởng GA | Cá thể, quần thể, toán tử tiến hóa |
| 34 | Quy trình GA | 5 bước + elitism + đa dạng |
| 35 | Quy trình GA (chi tiết) | Chromosome, fitness, selection, crossover, mutation |
| 36 | Ví dụ Knapsack — đề bài | Balô 15 kg, 4 món A/B/C/D |
| 37 | Knapsack — mã hoá & khởi tạo | Chuỗi 4 bit; 4 cá thể |
| 38 | Knapsack — fitness & selection | 80 / 70 / 0 / 40 |
| 39 | Knapsack — crossover & mutation | $1010 \to 1110$; \$90 |
| 40 | Độ phức tạp GA | $O(G\times P\times(C+m))$, $O(P\times m)$ |
| 41 | (Trang phân cách) | Local Beam Search |
| 42 | Ý tưởng: giữ $k$ trạng thái tốt nhất | 5 bước; khác Random Restart và GA |
| 43 | Quy trình Local Beam | 4 bước; beam width $K$ |
| 44 | Quy trình (nhấn mạnh) | Không phải $K$ lần leo đồi độc lập |
| 45 | Job Scheduling — đề bài | 3 job trên 2 máy, $K=2$ |
| 46 | Job Scheduling — khởi tạo | $S_1$ phạt 6, $S_2$ phạt 10 |
| 47 | Job Scheduling — sinh lân cận | 5 lân cận, 2 đạt phạt 0 |
| 48 | Job Scheduling — sàng lọc | Kết quả tối ưu |
| 49 | Độ phức tạp Local Beam | $O(I\times[k\times b\times C + k\times b\times\log(k\times b)])$ |
| 50 | Tổng kết — bảng 5 thuật toán | Đối tượng lưu / cách thoát kẹt / tuning |
| 51 | Tổng kết — 5 điểm | Nguyên tắc đánh giá |

## Tóm tắt (Summary)

**Tìm kiếm cục bộ (Local Search)** là phương pháp giải bài toán tối ưu hoá bằng cách **liên tục di chuyển từ một giải pháp hiện tại sang một giải pháp lân cận tốt hơn**. Khác tìm kiếm toàn cục (quan tâm **đường đi**), local search quan tâm **chất lượng của cấu hình cuối** và **không cần lưu đường đi**. Bốn thành phần: trạng thái $x$, tập lân cận $N(x)$, hàm mục tiêu $f(x)$, điều kiện dừng. Chương trình bày 5 thuật toán: **Hill Climbing** (+ 3 biến thể), **Random Restart**, **Simulated Annealing**, **Genetic Algorithm**, **Local Beam Search**, kèm 4 ví dụ tính toán đầy đủ: **4-queens**, **TSP**, **Knapsack**, **Job Scheduling**.

## Nội dung chi tiết (Detailed content)

### 4.1 Khi lời giải quan trọng hơn đường đi (trang 2)

| Bài toán | Kết quả cần | Điều ta quan tâm |
|---|---|---|
| **Tìm đường trong mê cung** | "một **chuỗi hành động** nối trạng thái đầu với đích" | "**đường đi**, **chi phí của đường đi** và **tính khả thi của từng bước**" |
| **Lập lịch giao hàng** | "**lịch** hoặc **tập tuyến đường** đáp ứng ràng buộc với **tổng chi phí càng thấp càng tốt**" | "Các **bước thử và điều chỉnh** thường **không cần xuất ra** cho người dùng" |

### 4.2 Định nghĩa, ý tưởng, đặc điểm (trang 3)

**Định nghĩa (nguyên văn):** "Là một phương pháp giải bài toán **tối ưu hóa** bằng cách **liên tục di chuyển** từ một **giải pháp hiện tại** sang một **giải pháp lân cận tốt hơn**."

**Ý tưởng:** "bắt đầu từ một **giải pháp ứng cử viên ban đầu**, sau đó **liên tục cải tiến** giải pháp này bằng cách thực hiện **các thay đổi nhỏ** (khám phá các trạng thái lân cận) **thay vì xem xét toàn bộ không gian tìm kiếm**."

**Ba đặc điểm:**

1. "**Không cần lưu lại toàn bộ đường đi** hoặc **lịch sử trạng thái đã qua**."
2. "Phù hợp với các bài toán có **không gian trạng thái cực kỳ lớn, phức tạp**."
3. "**Có thể bị kẹt ở cực trị địa phương** (local optima) thay vì tìm ra **điểm tối ưu toàn cục** (global optima)."

### 4.3 Bốn thành phần của tìm kiếm cục bộ (trang 4)

| Thành phần | Ký hiệu | Định nghĩa |
|---|---|---|
| **Trạng thái hiện tại** | $x$ | "Một **phương án hoàn chỉnh** hoặc một **ứng viên**" |
| **Tập lân cận** | $N(x)$ | "Các phương án tạo ra từ **phép biến đổi nhỏ**" |
| **Hàm mục tiêu** | $f(x)$ | "**Điểm** hoặc **chi phí**" |
| **Điều kiện dừng** | — | "**Đạt mục tiêu**, **hết vòng lặp** hoặc **không còn thay đổi**" |

### 4.4 Trực giác: không gian có nhiều điểm tối ưu (trang 5)

Thông điệp: "**Cải thiện ở vùng lân cận không đồng nghĩa đã tìm được phương án tốt nhất toàn cục.**"

Nhãn trên hình: "**Tốt nhất trong vùng lân cận**", "**Tốt nhất trên toàn miền minh họa**", "**Hướng cải thiện →**".

`[KHÔNG RÕ: hình là đồ thị 3D; bản trích xuất không giữ được hình dạng bề mặt]`

### 4.5 Tìm kiếm toàn cục và tìm kiếm cục bộ (trang 6)

**Lưu ý của slide:** "'**Toàn cục**' ở đây dùng để chỉ **hướng tìm kiếm** khảo sát không gian trạng thái, **vì thế không phải mọi thuật toán đều đảm bảo tối ưu**."

| Tiêu chí | Tìm kiếm toàn cục | Tìm kiếm cục bộ |
|---|---|---|
| **Mục tiêu** | Tìm **chuỗi bước** tới đích | Tìm một **cấu hình có chất lượng cao** |
| **Đại diện** | **Nút, đường đi, biên tìm kiếm** | **Một hoặc nhiều lời giải ứng viên** |
| **Bộ nhớ** | **Có thể lưu nhiều nút** | **Thường gọn hơn**, tuỳ thuật toán |
| **Ví dụ** | **BFS, UCS, A\*** | **HC, RR, SA, GA, Local Beam** |
| **Tối ưu** | **Tuỳ thuật toán và giả thiết** | **Không mặc nhiên đảm bảo tối ưu** |

### 4.6 Phương pháp chung (trang 7)

**Năm bước:**

| # | Bước |
|---|---|
| 01 | **Khởi tạo lời giải** |
| 02 | **Sinh lân cận** hoặc **quần thể** |
| 03 | **Đánh giá** bằng hàm mục tiêu $f(x)$ |
| 04 | **Chọn và cập nhật** |
| 05 | **Kiểm tra điều kiện dừng** |

**Hai chiến lược đối lập:**

| Chiến lược | Nội dung |
|---|---|
| **Khai thác (exploitation)** | "**Ưu tiên vùng có chất lượng tốt đã biết**." |
| **Khám phá (exploration)** | "**Thử các vùng chưa được khảo sát**." |

**Nhận định của slide:** "Các thuật toán khác nhau chủ yếu ở **cách chọn ứng viên** và **có cho phép bước đi kém đi hay không**."

### 4.7 Hill Climbing — ý tưởng (trang 9)

**Quy tắc ra quyết định:**

1. "Từ $x$, **xét tất cả trạng thái** thuộc $N(x)$."
2. "Chọn $x^*$ có $f(x^*)$ **nhỏ nhất**."
3. "**Chỉ chuyển sang $x^*$ khi $f(x^*) < f(x)$**."

**Ẩn dụ (nguyên văn):** "giống như việc bạn cố gắng **leo lên đỉnh một ngọn núi trong sương mù** bằng cách **luôn chọn bước đi hướng lên trên** cho đến khi **không thể lên cao được nữa** (không có bước lân cận nào là hướng lên nữa)."

**Hai đặc điểm:**

| Đặc điểm | Nội dung |
|---|---|
| **Tham lam (greedy)** | "Luôn chọn **trạng thái lân cận tốt nhất ở thời điểm hiện tại** để chuyển sang." |
| **Thiển cận (myopic)** | "Chỉ nhìn vào các trạng thái **ngay sát (lân cận)** mà **không hề có kế hoạch dài hạn** hay nhìn xa hơn về tương lai." |

### 4.8 Các bước thực hiện Hill Climbing (trang 10)

**Mã giả (nguyên văn):**

```text
while true:
    x* ← argmin f(y), y ∈ N(x)
    if f(x*) ≥ f(x): return x
    else: x ← x*
```

**Bốn bước:**

| # | Bước | Nội dung |
|---|---|---|
| 1 | **Khởi tạo** | "Chọn **ngẫu nhiên** một trạng thái ban đầu." |
| 2 | **Đánh giá** | "Tính giá trị của trạng thái hiện tại bằng một **hàm đánh giá** (**Fitness function** hoặc **Heuristic cost**)." |
| 3 | **Tìm kiếm lân cận** | "Xét các trạng thái **'hàng xóm'** (những trạng thái có thể đạt được bằng **một thay đổi nhỏ** từ trạng thái hiện tại)." |
| 4 | **Lựa chọn** | "Tìm trạng thái lân cận **có kết quả tốt nhất**. Nếu **tốt hơn** trạng thái hiện tại → **cập nhật** và **quay lại Bước 3**. Nếu **không có** trạng thái lân cận nào tốt hơn → **Dừng** và **trả về trạng thái hiện tại**." |

### 4.9 Bài toán 4 quân hậu — mô hình hoá (trang 11)

**Đề bài:** "Xếp **4 quân hậu** trên bàn cờ **$4\times4$** sao cho **không có hai quân hậu nào tấn công nhau** (không cùng hàng, cùng cột, cùng đường chéo)."

| Khái niệm | Định nghĩa |
|---|---|
| **Trạng thái (State)** | "Mỗi **cột** xếp **đúng 1 quân hậu**. Vị trí biểu diễn bằng mảng `[hàng_cột_1, hàng_cột_2, hàng_cột_3, hàng_cột_4]`" → $x = (r_1, r_2, r_3, r_4)$ với $r_i \in \{1,2,3,4\}$ |
| **Không gian** | "$4^4 = \mathbf{256}$ **trạng thái**. Mỗi trạng thái có $4 \times 3 = \mathbf{12}$ **lân cận**." |
| **Hàm chi phí** | "$h(x)$ là **số cặp quân hậu đang tấn công nhau** trực tiếp hoặc gián tiếp. Mục tiêu: **$h(x) = 0$** (tối thiểu hoá chi phí)." |
| **Trạng thái lân cận** | "Chọn **1 quân hậu ở một cột** và **di chuyển nó sang một hàng khác** trên **cùng cột đó**." |

> Kiểm tra: mỗi trong 4 cột có 3 hàng khác → $4\times3 = 12$ lân cận ✔.

### 4.10 Bước 1–2: khởi tạo và khám phá lân cận (trang 12)

**Khởi tạo:** $x_0 = (1,1,1,1)$, $h = 6$.

**Bảng ứng viên tiêu biểu:**

| Di chuyển | Trạng thái mới | $h$ |
|---|---|---|
| Cột 2: hàng 1 → 4 | $(1,4,1,1)$ | **3** |
| Cột 3: hàng 1 → 4 | $(1,1,4,1)$ | **3** |
| Cột 4: hàng 1 → 2 | $(1,1,1,2)$ | 4 |
| Cột 1: hàng 1 → 2 | $(2,1,1,1)$ | 4 |

**Quy tắc hoà:** "Có **2 ứng viên cùng đạt $h=3$**. Chọn **$(1,1,4,1)$** khi hoà."

### 4.11 Bước 3: lựa chọn bước đi (trang 13)

"Di chuyển quân hậu tại **cột 3** từ **hàng 1** xuống **hàng 4**."

Kết quả: **$h$ giảm từ 6 → 3**.

### 4.12 Bước 4: lặp (trang 14)

"Ứng viên tốt nhất tiếp theo là **di chuyển quân hậu tại cột 4 xuống hàng 2**."

- $x_1 = (1,1,4,1)$, $h = 3$
- $x_2 = (1,1,4,2)$, $h = 1$
- Nhận xét: "**Chỉ còn cặp hậu tại cột 1 và 2 cùng hàng 1**."

### 4.13 Bước 4 (tiếp) — tìm được lời giải (trang 15)

"Di chuyển quân hậu tại **cột 1** từ **hàng 1** xuống **hàng 3**."

- $x_2 = (1,1,4,2)$, $h = 1$ → $x_3 = (3,1,4,2)$, $h = 0$.
- "**$h = 0$**. **Không có cặp hậu nào tấn công nhau**."

### 4.14 Giá trị h giảm nghiêm ngặt (trang 16)

**Đường đi:** $x_0 \xrightarrow{6} x_1 \xrightarrow{3} x_2 \xrightarrow{1} x_3 \xrightarrow{0}$

Tức: **6 → 3 → 1 → 0**. Nhãn: "**Lời giải**" ở trạng thái cuối.

> **Chú ý:** cả 3 bước đều **giảm nghiêm ngặt** — đây là trường hợp Hill Climbing thành công, không gặp cực trị cục bộ.

### 4.15 Vì sao Hill Climbing có thể mắc kẹt? (trang 17)

**Thông điệp:** "Thuật toán **có thể dừng** dù **tồn tại lời giải tốt hơn ở vùng xa hơn**."

| Nguyên nhân | Mô tả nguyên văn |
|---|---|
| **Cực trị cục bộ** (local maximum) | "**Không có láng giềng nào tốt hơn** nhưng **phương án hiện tại chưa đạt tối ưu toàn cục**." |
| **Vùng bằng phẳng** (plateau) | "**Nhiều trạng thái lân cận có cùng giá trị đánh giá**. **Không thấy hướng đi rõ ràng**." |
| **Sống núi hẹp** (ridge) | "Đường đi đến khu vực tốt hơn **cần nhiều bước đổi hướng**. **Phép di chuyển hiện tại có thể không phù hợp**." |

### 4.16 Độ phức tạp, ưu điểm, hạn chế của Hill Climbing (trang 18)

**Định nghĩa:** $b = |N(x)|$, $I$ = số vòng lặp, $C$ = chi phí đánh giá một ứng viên.

| Khía cạnh | Nội dung |
|---|---|
| **Thời gian** | $\mathbf{O(I \times b \times C)}$ |
| **Bộ nhớ** | $\mathbf{O(S)}$ "khi duyệt **tuần tự** và **chỉ giữ ứng viên tốt nhất**". $S$ = kích thước lưu một trạng thái |
| **Kiểm tra** | "Với **4 hậu** thì có **12 trạng thái**: $b = 12$." |
| **Ưu điểm** | "**Đơn giản, ít bộ nhớ, thường cải thiện nhanh**." |
| **Hạn chế** | "**Phụ thuộc điểm đầu**. **Dễ mắc kẹt**. **Không bảo đảm tối ưu toàn cục**." |

### 4.17 Ba biến thể của Hill Climbing (trang 19)

| Biến thể | Cơ chế |
|---|---|
| **Stochastic Hill-Climbing** (Leo đồi xác suất) | "Thay vì chọn lân cận **tốt nhất**, nó **chọn ngẫu nhiên trong số các lân cận có cải tiến**." |
| **First-Choice Hill-Climbing** (Leo đồi lựa chọn đầu tiên) | "Thích hợp khi có **quá nhiều lân cận**. Thuật toán **sinh ngẫu nhiên từng lân cận một**, thấy cái nào **tốt hơn** trạng thái hiện tại **cái là chọn luôn** chứ **không đợi duyệt hết**." |
| **Random-Restart Hill-Climbing** (Leo đồi khởi động lại ngẫu nhiên) | "Chạy leo đồi **nhiều lần**, mỗi lần bắt đầu ở một **trạng thái ngẫu nhiên hoàn toàn khác nhau**. Sau đó **chọn kết quả tốt nhất** trong tất cả các lần chạy. Đây là một chiến lược **rất hiệu quả và thực tế** ('**Nếu không thành công, hãy làm lại ở một nơi khác**')." |

### 4.18 Random Restart / Multi-start Hill Climbing — quy trình (trang 21)

**Năm bước:**

| # | Bước |
|---|---|
| 01 | **Khởi tạo ngẫu nhiên** |
| 02 | **Chạy Hill Climbing** |
| 03 | **Ghi nhận phương án tốt nhất** |
| 04 | **Thử điểm khởi tạo mới** |
| 05 | **Dừng theo mục tiêu hoặc ngân sách** |

**Nguyên tắc "best-so-far":** "**Luôn lưu lời giải tốt nhất** trong **tất cả** lần chạy."

**Kịch bản sử dụng:** "Phù hợp khi **mỗi lần Hill Climbing chạy nhanh** nhưng **nhạy với điểm đầu**."

### 4.19 4 hậu với ba điểm khởi tạo (trang 22)

| Lần | Điểm khởi tạo | Đường đi $h$ | Kết quả |
|---|---|---|---|
| 1 | $(1,1,1,4)$ | **4 → 2 → 1** | Dừng ở $h = 1$ |
| 2 | $(1,1,2,3)$ | **4 → 1** | Dừng ở $h = 1$ |
| 3 | $(1,1,1,1)$ | **6 → 3 → 1 → 0** | **Tìm được $h = 0$** |

**Kết luận:** "**Các đường đi phụ thuộc vào quy tắc xử lý khi gặp trường hợp có nhiều lân cận tốt bằng nhau**."

### 4.20 Độ phức tạp Random Restart (trang 23)

**Định nghĩa:** $r$ lần khởi động, mỗi lần tối đa $I$ vòng lặp Hill Climbing.

| Khía cạnh | Nội dung |
|---|---|
| **Thời gian** | $\mathbf{O(r \times I \times b \times C)}$ |
| **Bộ nhớ** | $\mathbf{O(S)}$ "nếu chạy **tuần tự** và **chỉ lưu kết quả tốt nhất**" |
| **Xác suất** | "Nếu mỗi lần thành công với **xác suất $p$ độc lập**, **số lần thử kỳ vọng là $1/p$**." |
| **Ưu điểm** | "**Dễ triển khai song song**. **Giảm phụ thuộc một điểm khởi tạo**." |
| **Hạn chế** | "**Tốn thời gian khi $p$ nhỏ**. **Nhiều lần thử có thể lặp lại vùng tương tự**." |

### 4.21 Simulated Annealing — ý tưởng (trang 25)

"Mô phỏng quá trình **làm nguội kim loại** để **thoát khỏi cực tiểu cục bộ**."

| Giai đoạn | Đặc điểm |
|---|---|
| **Khi nhiệt độ cao** | "Thuật toán **có thể chấp nhận một phương án có chi phí cao hơn**. Việc di chuyển linh hoạt giúp **khám phá những vùng mới**." |
| **Khi nhiệt độ thấp** | "**Khả năng chấp nhận phương án kém đi giảm dần**. Thuật toán **tập trung khai thác các vùng có chi phí thấp**." |

**Nguyên lý:** "Đôi khi ta phải **chấp nhận đi lùi** (chọn một giải pháp tệ hơn) để trong tương lai **có cơ hội tìm thấy đỉnh cao hơn**."

### 4.22 Quy tắc chấp nhận phương án mới (trang 26)

**Bài toán tối thiểu hoá $f(x)$**, với $\Delta = f(x_{mới}) - f(x_{hiện\ tại})$.

- "**Hàm chi phí** cần tối ưu hoá đóng vai trò như **Năng lượng $E$** của hệ thống" → "cần tìm trạng thái có **năng lượng thấp nhất** (hoặc ngược lại)".
- SA đưa vào biến **Nhiệt độ $T$**:
  - "Khi $T$ **còn cao** (giai đoạn đầu): thuật toán rất **'linh hoạt' và dễ tính** → **sẵn sàng nhảy sang các trạng thái tệ hơn với xác suất rất cao** để khám phá không gian bài toán, giúp **dễ dàng thoát khỏi các bẫy đỉnh cục bộ**."
  - "Khi $T$ **giảm dần** (giai đoạn sau): thuật toán trở nên **'khắt khe' hơn** → **xác suất chấp nhận bước đi tệ sẽ giảm xuống gần bằng 0**. Lúc này thuật toán hoạt động **y hệt một thuật toán Leo đồi thuần túy** để **hội tụ thật nhanh vào vị trí tối ưu**."

### 4.23 Các bước thực hiện và lịch giảm nhiệt (trang 27)

**Năm bước:**

| # | Bước |
|---|---|
| 01 | **Chọn $x$, nhiệt độ $T_0$** |
| 02 | **Lấy ngẫu nhiên $y \in N(x)$** |
| 03 | **Tính $\Delta$ và quy tắc chấp nhận** |
| 04 | **Cập nhật $x$ và best-so-far** |
| 05 | **Giảm $T$, kiểm tra dừng** |

| Khía cạnh | Nội dung |
|---|---|
| **Lịch nhiệt thường dùng** | "$\mathbf{T \leftarrow \alpha T}$, với $\mathbf{0 < \alpha < 1}$, ví dụ $\mathbf{\alpha = 0{,}95}$." |
| **Điều kiện dừng** | "$T$ thấp, **hết số lần lặp** hoặc **lâu không cải thiện**." |

### 4.24 Tiêu chuẩn Metropolis (trang 28)

Đang ở $S$, thử $S'$. Độ chênh lệch năng lượng (bài toán **tìm cực tiểu**): $\Delta E = Cost(S') - Cost(S)$.

| Trường hợp | Hành vi |
|---|---|
| $S'$ **tốt hơn** $S$ ($\Delta E < 0$) | "**Chấp nhận $S'$ ngay lập tức**." |
| $S'$ **tệ hơn** $S$ ($\Delta E > 0$) | "**Không từ chối ngay** mà tính **xác suất chấp nhận $P$**: $\mathbf{P = e^{-\Delta E / T}}$." |

**Thủ tục:** "Sau đó, thuật toán **sinh một số ngẫu nhiên từ 0 đến 1**. Nếu số ngẫu nhiên này **nhỏ hơn $P$** thì **chấp nhận bước đi tệ này**."

**Nhận xét (nguyên văn):**
- "$T$ **càng lớn** → $P$ **càng tiến gần về 1** (càng dễ chấp nhận bước đi tệ)."
- "**Mức độ tệ $\Delta E$ càng lớn** → $P$ **càng nhỏ** (tệ vừa thì xem xét, tệ quá thì loại)."

### 4.25 Độ phức tạp SA (trang 29)

**Định nghĩa:** $I$ = số lần lấy mẫu ứng viên; mỗi lần lấy **một lân cận** và **đánh giá chi phí $C$**.

| Khía cạnh | Nội dung |
|---|---|
| **Thời gian** | $\mathbf{O(I \times C)}$ |
| **Bộ nhớ** | $\mathbf{O(S)}$ "khi giữ **trạng thái hiện tại** và **lời giải tốt nhất**" |
| **Lưu ý** | "**Chi phí có thể thay đổi** nếu việc **tạo** hoặc **đánh giá** ứng viên tốn kém." |
| **Ưu điểm** | "**Có thể thoát cực tiểu cục bộ**. **Linh hoạt với nhiều dạng lân cận**." |
| **Hạn chế** | "**Nhạy với lịch nhiệt**. **Có thể chạy lâu** và **kết quả có tính ngẫu nhiên**." |

### 4.26 Ví dụ SA: bài toán TSP (trang 30–31)

**Đề bài:** "Tìm lộ trình đi qua **5 thành phố A, B, C, D, E** sao cho **tổng quãng đường là ngắn nhất**."

**Bước 1 — Khởi tạo:**
- "Đặt **nhiệt độ ban đầu rất cao**: $\mathbf{T = 1000}$."
- "Thiết lập **hệ số hạ nhiệt**: $\mathbf{\alpha = 0{,}95}$ (mỗi bước $T_{mới} = T_{cũ} \times 0{,}95$)."

**Bước 2 — Thử nghiệm trạng thái lân cận tệ hơn:**
- "Xáo trộn ngẫu nhiên lộ trình hiện tại bằng cách **đổi chỗ C và D**, tạo ra lộ trình mới $S'$: **A → B → D → C → E → A**."
- "Giả sử **tổng quãng đường của $S'$ là 170 km**."
- "Vì **170 > 150** nên lộ trình này **tệ hơn** ($\mathbf{\Delta E = 170 - 150 = 20}$)."

**Bước 3 — Ra quyết định dựa trên xác suất:**

$$P = e^{-20/1000} = e^{-0{,}02} \approx \mathbf{0{,}98}$$

"Vì xác suất **98% là rất cao** nên thuật toán **chấp nhận đổi sang lộ trình mới $S'$ (170 km)** để **tìm kiếm cơ hội bứt phá** ra khỏi khu vực hiện tại."

**Bước 4 — Khi nhiệt độ giảm xuống:**
- "Sau nhiều vòng lặp, nhiệt độ giảm chỉ còn $\mathbf{T = 5}$."
- "Thuật toán lại đứng ở một lộ trình nào đó và ngẫu nhiên tạo ra một lộ trình lân cận **tệ hơn** khoảng $\Delta E = 20$."
- "Xác suất chấp nhận: $P = e^{-20/5} = e^{-4} \approx \mathbf{0{,}018}$ → **quá thấp** nên thuật toán **từ chối** bước đi tệ này và **chỉ tập trung đi vào những đường ngắn hơn**, giúp **cố định lộ trình tốt nhất**."

> **Kiểm tra số:** $e^{-0{,}02} = 0{,}9802$ ✔; $e^{-4} = 0{,}0183$ ✔.

### 4.27 Genetic Algorithm — ý tưởng (trang 33)

"**GA** (hay **Thuật toán tiến hóa**) là thuật toán tìm kiếm cục bộ **dựa trên quần thể** (**Population-based Local Search**)."

| Khái niệm | Định nghĩa |
|---|---|
| **Cá thể** | "Một **lời giải ứng viên** được biểu diễn bằng **chuỗi bit, vector số hoặc hoán vị**." |
| **Quần thể** | "**Tập nhiều cá thể tồn tại đồng thời** và **cùng tham gia tiến hóa** qua các thế hệ." |
| **Toán tử tiến hóa** | "**Chọn lọc** cá thể bố mẹ, **lai ghép**, **đột biến** và **chọn thế hệ tiếp theo**." |

Slide nhấn mạnh: "GA quản lý **đồng thời một tập hợp nhiều giải pháp** (quần thể). Các giải pháp này sẽ **'giao phối', 'đột biến' và 'cạnh tranh'** với nhau để **tiến hóa thành các giải pháp tốt hơn** qua từng thế hệ."

### 4.28 Quy trình GA (trang 34–35)

**Năm bước:**

| # | Bước |
|---|---|
| 01 | **Khởi tạo quần thể** |
| 02 | **Đánh giá độ thích nghi** |
| 03 | **Chọn lọc tự nhiên (bố, mẹ)** |
| 04 | **Lai ghép và đột biến** |
| 05 | **Chọn thế hệ mới** |

**Hai lưu ý thiết kế:**

| Lưu ý | Nội dung |
|---|---|
| **Elitism** | "Có thể **giữ lại một số cá thể tốt nhất** để **tránh mất lời giải tốt**." |
| **Duy trì đa dạng** | "**Hạn chế cả quần thể trở nên quá giống nhau** và **hội tụ sớm**." |

**Chi tiết 5 bước (trang 35):**

1. **Khởi tạo quần thể (Initialization):** "Tạo ra **ngẫu nhiên** một tập hợp các cá thể. Mỗi cá thể đại diện cho một giải pháp và được **mã hóa thành một chuỗi** (thường là **chuỗi nhị phân 0101**) gọi là **nhiễm sắc thể (Chromosome)**."
2. **Hàm thích nghi (Fitness Function):** "Là hàm **đánh giá 'chất lượng'** của giải pháp. Cá thể nào có **điểm thích nghi càng cao** thì giải pháp đó **càng tối ưu**."
3. **Chọn lọc (Selection):** "Lựa chọn những cá thể **xuất sắc nhất** dựa trên điểm thích nghi để làm **'bố mẹ'** sinh sản cho thế hệ sau. Các cá thể **yếu hơn sẽ bị loại bỏ**."
4. **Lai ghép (Crossover):** "**Kết hợp các phần nhiễm sắc thể** của bố và mẹ để tạo ra **cá thể con** mang những **đặc điểm tốt của cả hai**."
5. **Đột biến (Mutation):** "**Thay đổi ngẫu nhiên một tỷ lệ rất nhỏ** trên nhiễm sắc thể của con nhằm tạo ra **các đặc điểm hoàn toàn mới**, giúp thuật toán **thoát khỏi bẫy cực trị cục bộ**."

### 4.29 Ví dụ GA: bài toán xếp balô (trang 36)

**Đề bài:** "Balô chỉ chịu được **trọng lượng tối đa 15 kg**. Có **4 món đồ**:"

| Đồ | Trọng lượng | Giá trị |
|---|---|---|
| A | 2 kg | \$20 |
| B | 3 kg | \$30 |
| C | 4 kg | \$40 |
| D | 10 kg | \$60 |

**Mục tiêu:** "Chọn các món đồ sao cho **tổng giá trị là lớn nhất** nhưng **tổng trọng lượng không vượt quá 15 kg**."

### 4.30 Knapsack — mã hoá và khởi tạo (trang 37)

**Bước 1 — Mã hoá:** "Mỗi giải pháp biểu diễn bằng **chuỗi 4 bit nhị phân** tương ứng với **4 món đồ [A, B, C, D]**. `0`: **Không chọn**; `1`: **Chọn**."
- Ví dụ: "Cá thể **1100** nghĩa là chọn **A và B** (Nặng: $2+3=5$ kg, Giá trị: $20+30=\$50$)."

**Bước 2 — Khởi tạo quần thể (4 cá thể ngẫu nhiên):**

| Cá thể | Mã | Chọn | Trọng lượng | Hợp lệ? |
|---|---|---|---|---|
| 1 | `1001` | A, D | **12 kg** | ✔ hợp lệ |
| 2 | `0110` | B, C | **7 kg** | ✔ hợp lệ |
| 3 | `1111` | tất cả | **19 kg** | ✘ **quá tải** |
| 4 | `0010` | C | **4 kg** | ✔ hợp lệ |

### 4.31 Knapsack — fitness và selection (trang 38)

**Bước 3 — Tính điểm thích nghi:** "Điểm thích nghi = **tổng giá trị tiền** của các món đồ. **Nếu quá tải (nặng > 15 kg), điểm thích nghi = 0 (bị phạt nặng)**."

| Cá thể | Mã | Điểm thích nghi |
|---|---|---|
| 1 | `1001` | $20+60 = \mathbf{80}$ |
| 2 | `0110` | $30+40 = \mathbf{70}$ |
| 3 | `1111` | **0** (quá tải) |
| 4 | `0010` | $\mathbf{40}$ |

**Bước 4 — Chọn lọc:** "Chọn các cá thể có **điểm cao** để **nhân bản** và làm **bố mẹ**. **Cá thể 1 (80 điểm)** và **Cá thể 2 (70 điểm)** có cơ hội trúng tuyển cao nhất. **Cá thể 3 (0 điểm) bị loại bỏ**."

### 4.32 Knapsack — crossover và mutation (trang 39)

**Bước 5 — Lai ghép:** "Lai ghép **Cá thể 1 (`1001`)** và **Cá thể 2 (`0110`)** tại **điểm cắt ở chính giữa**:"

```text
Bố:  10 | 01
Mẹ:  01 | 10
Con: 10 + 10 = 1010   (chọn A và C → nặng 6 kg, giá trị $60)
```

**Bước 6 — Đột biến:** "Giả sử cá thể con `1010` bị **đột biến ngẫu nhiên ở bit thứ 2** (đổi từ **0 thành 1**)."
- "Cá thể mới sau đột biến: **`1110`** (chọn A, B, C)."
- "Kiểm tra: Trọng lượng $= 2+3+4 = \mathbf{9}$ kg (**dưới 15 kg**). Giá trị $= 20+30+40 = \mathbf{\$90}$."

**Kết quả:** "Nhờ có **đột biến**, ta đã tìm ra một giải pháp **mới xuất sắc hơn cả bố và mẹ** (\$90 > \$80)."

### 4.33 Độ phức tạp GA (trang 40)

**Định nghĩa:** $P$ = kích thước quần thể, $G$ = số thế hệ, $m$ = độ dài mã hoá, $C$ = chi phí tính fitness.

| Khía cạnh | Nội dung |
|---|---|
| **Thời gian điển hình** | $\mathbf{O(G \times P \times (C + m))}$ "khi **chọn lọc và tái tạo tuyến tính**" |
| **Bộ nhớ** | $\mathbf{O(P \times m)}$ "để lưu **quần thể**" |
| **Lưu ý** | "Tuỳ cách chọn lọc có thể **phát sinh chi phí sắp xếp**." |
| **Ưu điểm** | "**Khám phá nhiều vùng cùng lúc**. **Dễ kết hợp ràng buộc và toán tử đặc thù**." |
| **Hạn chế** | "**Nhiều tham số**. **Tốn đánh giá fitness**. **Dễ hội tụ sớm nếu thiếu đa dạng**." |

### 4.34 Local Beam Search — ý tưởng (trang 42)

"Là một **biến thể nâng cấp trực tiếp từ thuật toán Leo đồi**. Thay vì chỉ duy trì và cải tiến **duy nhất một trạng thái**, Local Beam Search **theo dõi và tối ưu đồng thời $K$ trạng thái** tại mỗi bước lặp."

**Năm bước:**

| # | Bước |
|---|---|
| 01 | **Chọn $k$ trạng thái ban đầu** |
| 02 | **Sinh lân cận của cả $k$ trạng thái** |
| 03 | **Gom toàn bộ ứng viên** |
| 04 | **Chọn $k$ ứng viên tốt nhất** |
| 05 | **Lặp lại đến khi dừng** |

**Hai so sánh quan trọng:**

| So với | Khác biệt |
|---|---|
| **Random Restart** | "Các đường tìm kiếm **chia sẻ chung thông tin** qua **bước chọn toàn cục**." |
| **GA** | "Local Beam **không bắt buộc có lai ghép hoặc đột biến**." |

### 4.35 Quy trình Local Beam (trang 43–44)

**Bốn bước (với beam width $K$):**

1. **Khởi tạo:** "Chọn **ngẫu nhiên (hoặc theo quy tắc)** $K$ **trạng thái ban đầu**."
2. **Sinh trạng thái lân cận:** "Tại mỗi bước lặp, tìm **tất cả các trạng thái lân cận** của **cả $K$ trạng thái hiện tại**."
3. **Đánh giá và sàng lọc ("Beam" Filter):**
   1. "Nếu có **bất kỳ trạng thái lân cận nào đạt mục tiêu** → **Dừng** và trả về kết quả."
   2. "Nếu chưa đạt mục tiêu, tính **điểm hàm mục tiêu (Fitness)** cho **tất cả $K\times N$ trạng thái mới**. Sau đó **xếp hạng** và **chỉ giữ lại $K$ trạng thái tốt nhất**. Tất cả các trạng thái còn lại **bị xóa bỏ hoàn toàn khỏi bộ nhớ**."
4. **Lặp lại:** "Gán $K$ trạng thái tốt nhất làm **tập hợp trạng thái hiện tại** và **quay lại Bước 2**."

**Ba nhấn mạnh (trang 44):**
1. "Local Beam Search **không phải là chạy $K$ lần Leo đồi độc lập**."
2. "Giữa $K$ trạng thái **có sự chia sẻ thông tin**."
3. "Nếu một trạng thái sinh ra những **'đứa con' cực kỳ xuất sắc**, các con của nó có thể **chiếm trọn cả $K$ vị trí** trong danh sách giữ lại, **đẩy các trạng thái kém hiệu quả khác ra ngoài**."

> **Hệ quả:** Local Beam có thể **mất đa dạng** rất nhanh — đây chính là hạn chế được nêu ở trang 49.

### 4.36 Job Scheduling — đề bài (trang 45)

"Sắp xếp **3 công việc** (Job 1, Job 2, Job 3) vào **2 máy tính** (Máy A, Máy B)."

| Khía cạnh | Nội dung |
|---|---|
| **Mục tiêu** | "Phân chia sao cho **tổng thời gian xử lý của 2 máy gần bằng nhau nhất** (chênh lệch nhỏ nhất)." |
| **Thời gian** | Job 1 = **5 giờ**, Job 2 = **3 giờ**, Job 3 = **2 giờ** |
| **Hàm mục tiêu** | "**Điểm phạt**: càng chênh lệch nhiều càng tệ. Tìm trạng thái có **điểm phạt nhỏ nhất**." |
| **Beam width** | $\mathbf{K = 2}$ → "luôn duy trì **2 trạng thái tốt nhất**" |

### 4.37 Job Scheduling — khởi tạo (trang 46)

**Bước 1 — Khởi tạo ngẫu nhiên 2 trạng thái ($K=2$):**

| Trạng thái | Máy A | Máy B | Thời gian A | Thời gian B | Điểm phạt |
|---|---|---|---|---|---|
| $S_1$ | Job 1, Job 2 | Job 3 | 8 giờ | 2 giờ | $\mathbf{6}$ |
| $S_2$ | Job 1, 2, 3 | (trống) | 10 giờ | 0 giờ | $\mathbf{10}$ |

> Slide **cũng nêu** trạng thái lý tưởng: "Máy A làm [Job 1], Máy B làm [Job 2, Job 3]: A = 5 giờ, B = 3+2 = 5 giờ → điểm phạt $|5-5| = 0$" nhưng nói rõ "**để minh họa thuật toán hoạt động, giả sử ta khởi tạo ra 2 trạng thái chưa tối ưu hơn**".

### 4.38 Job Scheduling — sinh lân cận (trang 47)

"**Lân cận**: chuyển **1 việc** từ máy này sang máy kia."

**Từ $S_1$:**

| Lân cận | Máy A | Máy B | Thời gian (A, B) | Điểm phạt |
|---|---|---|---|---|
| $S_{1.1}$ (chuyển Job 1) | Job 2 | Job 1, Job 3 | (3, 7) | **4** |
| $S_{1.2}$ (chuyển Job 2) | Job 1 | Job 2, Job 3 | (5, 5) | **0** |

**Từ $S_2$:**

| Lân cận | Máy A | Máy B | Thời gian (A, B) | Điểm phạt |
|---|---|---|---|---|
| $S_{2.1}$ (chuyển Job 1) | Job 2, Job 3 | Job 1 | (5, 5) | **0** |
| $S_{2.2}$ (chuyển Job 2) | Job 1, Job 3 | Job 2 | (7, 3) | **4** |
| $S_{2.3}$ (chuyển Job 3) | Job 1, Job 2 | Job 3 | (8, 2) | **6** |

### 4.39 Job Scheduling — sàng lọc (trang 48)

"Tổng cộng ở Bước 2 sinh ra **5 trạng thái lân cận**:"

| Lân cận | Điểm phạt | Ghi chú |
|---|---|---|
| $S_{1.1}$ | 4 | |
| $S_{1.2}$ | **0** | "**Đạt mục tiêu tối ưu tuyệt đối!**" |
| $S_{2.1}$ | **0** | "**Đạt mục tiêu tối ưu tuyệt đối!**" |
| $S_{2.2}$ | 4 | |
| $S_{2.3}$ | 6 | |

**Kết quả:** "**Phương án tối ưu là Máy A làm Job 1, Máy B làm Job 2 và Job 3** (hoặc ngược lại)."

### 4.40 Độ phức tạp Local Beam (trang 49)

**Định nghĩa:** $k$ = beam width, $b$ = số lân cận mỗi trạng thái, $I$ = số vòng lặp.

| Khía cạnh | Nội dung |
|---|---|
| **Sinh ứng viên** | "Mỗi vòng sinh **tối đa $k \times b$ ứng viên**." |
| **Thời gian** | $\mathbf{O(I \times [k \times b \times C + k \times b \times \log(k \times b)])}$ "khi **sắp xếp toàn bộ**" |
| **Bộ nhớ** | $\mathbf{O(k \times b \times S)}$ "nếu **lưu mọi ứng viên**" |
| **Ưu điểm** | "**Xem xét nhiều vùng** và **chia sẻ kết quả** trong mỗi vòng." |
| **Hạn chế** | "Các trạng thái **dễ tụ về cùng một vùng**, khiến **quần thể mất đa dạng**." |

### 4.41 Tổng kết — bảng 5 thuật toán (trang 50)

| Thuật toán | Đối tượng lưu | Cách thoát mắc kẹt | Tuning quan trọng |
|---|---|---|---|
| **Hill Climbing** | 1 lời giải | **Không tự thoát** | Lân cận và dừng |
| **Random Restart** | 1 lời giải/lần | **Đổi điểm khởi tạo** | **Số lần thử** |
| **SA** | 1 lời giải | **Nhận bước xấu có xác suất** | **$T_0$, lịch nhiệt** |
| **GA** | $P$ cá thể | **Quần thể, biến dị, tái tổ hợp** | **$P$, tỉ lệ toán tử** |
| **Local Beam** | $k$ trạng thái | **Nhiều trạng thái song song** | **$k$, cách giữ đa dạng** |

### 4.42 Tổng kết — 5 điểm (trang 51)

1. "Tìm kiếm cục bộ **tối ưu trực tiếp trạng thái**, **thường không cần xuất đường đi**."
2. "Chất lượng của trạng thái phụ thuộc vào **cách mã hóa**, **hàm mục tiêu** và **phép tạo lân cận**."
3. "**Hill Climbing** đơn giản nhưng **dễ dừng ở cực trị cục bộ**."
4. "**Random Restart, SA, GA và Local Beam** mở rộng khả năng khám phá theo **các cơ chế khác nhau**."
5. "**Không đánh giá thuật toán chỉ bằng một lần chạy**. Nên **so sánh nhiều seed** và **cùng ngân sách**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Không gian 4-queens | $4^4 = 256$ | 11 |
| Số lân cận mỗi trạng thái 4-queens | $4\times3 = 12$ | 11, 18 |
| $h$ ban đầu $(1,1,1,1)$ | 6 | 12 |
| Ứng viên tốt nhất bước 1 | $h=3$ (hai ứng viên hoà) | 12 |
| Chọn khi hoà | $(1,1,4,1)$ | 12 |
| Đường đi $h$ thành công | 6 → 3 → 1 → 0 | 16 |
| 3 điểm khởi tạo | 4→2→1; 4→1; 6→3→1→0 | 22 |
| HC: thời gian | $O(I\times b\times C)$ | 18 |
| HC: bộ nhớ | $O(S)$ | 18 |
| RR: thời gian | $O(r\times I\times b\times C)$ | 23 |
| RR: số lần thử kỳ vọng | $1/p$ | 23 |
| SA: thời gian | $O(I\times C)$ | 29 |
| SA: $\alpha$ ví dụ | 0,95 | 27, 30 |
| SA: $T_0$ ví dụ TSP | 1000 | 30 |
| SA: $\Delta E$ ví dụ | 20 | 30 |
| SA: $P$ tại $T=1000$ | $e^{-0,02}\approx0{,}98$ | 31 |
| SA: $P$ tại $T=5$ | $e^{-4}\approx0{,}018$ | 31 |
| GA: thời gian | $O(G\times P\times(C+m))$ | 40 |
| GA: bộ nhớ | $O(P\times m)$ | 40 |
| Knapsack: sức chứa | 15 kg | 36 |
| Knapsack: A/B/C/D | 2/3/4/10 kg; \$20/\$30/\$40/\$60 | 36 |
| Knapsack: fitness | 80, 70, 0, 40 | 38 |
| Knapsack: kết quả sau đột biến | `1110`, 9 kg, \$90 | 39 |
| Local Beam: thời gian | $O(I\times[k b C + k b\log(kb)])$ | 49 |
| Local Beam: bộ nhớ | $O(k\times b\times S)$ | 49 |
| Job Scheduling: thời gian job | 5, 3, 2 giờ | 45 |
| Job Scheduling: $K$ | 2 | 45 |
| Job Scheduling: điểm phạt $S_1,S_2$ | 6, 10 | 46 |
| Job Scheduling: số lân cận sinh ra | 5 | 47 |
| Job Scheduling: nghiệm tối ưu | phạt 0 | 48 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Hill Climbing không bao giờ nhận bước tệ hơn** — vì vậy **không tự thoát** được cực trị cục bộ. Ba nguyên nhân: cực trị cục bộ, vùng bằng phẳng, sống núi hẹp.
2. **Kết quả phụ thuộc điểm khởi tạo.** Cùng bài 4 hậu, 2/3 lần khởi tạo kẹt ở $h=1$.
3. **Kết quả phụ thuộc quy tắc xử lý hoà** (nhiều lân cận tốt bằng nhau). Slide nêu rõ điều này ở trang 22.
4. **SA nhạy với lịch nhiệt** — $\alpha$ quá lớn thì chậm, quá nhỏ thì mất khám phá.
5. **SA có tính ngẫu nhiên** — cùng dữ liệu có thể cho kết quả khác nhau; cần nhiều seed.
6. **GA dễ hội tụ sớm nếu thiếu đa dạng** — cần elitism + cơ chế duy trì đa dạng.
7. **Local Beam dễ mất đa dạng**: con của một trạng thái có thể chiếm cả $K$ vị trí.
8. **"Điểm phạt = 0" trong Job Scheduling là tối ưu tuyệt đối** — nhưng thuật toán dừng khi **tìm được mục tiêu**, không cần duyệt hết.
9. **Không đánh giá thuật toán bằng một lần chạy** — cần nhiều seed và cùng ngân sách (trang 51).
10. **`[KHÔNG RÕ]`:** slide trang 19 và 23 đều in số trang nội bộ "19"; trang 25–31 in "24"–"27"; có sự lệch giữa số trang in và số trang PDF — KB dùng **số trang PDF**.

## Nguồn gốc (Provenance)

- `03_Local_Search_TV.pdf` — 51 trang PDF; nội dung trang 1–51. Trích xuất tại [`raw/pdf/03_local_search_tv.md`](../raw/pdf/03_local_search_tv.md).
- Dòng nhận dạng trên slide: "TRÍ TUỆ NHÂN TẠO · TÌM KIẾM CỤC BỘ" và `CSC14003 · Cơ sở Trí tuệ nhân tạo`.
- Lưu ý: tên tệp có hậu tố `_TV` (tiếng Việt) — bản này là bản tiếng Việt của chương Local Search.

## Chủ đề liên quan (Related)

- [03 — Chiến lược tìm kiếm toàn cục](03_chien-luoc-tim-kiem-toan-cuc.md)
- [05 — Bài toán thoả mãn ràng buộc (CSP)](05_csp.md)
- [02 — Biểu diễn bài toán tìm kiếm](02_bieu-dien-bai-toan-tim-kiem.md)
