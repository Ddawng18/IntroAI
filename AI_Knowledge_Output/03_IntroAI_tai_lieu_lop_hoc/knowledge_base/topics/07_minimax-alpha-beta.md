---
source: 04_MiniMax-Alpha-Beta.pdf (29 trang PDF), tài liệu tự học — MINIMAX VÀ CẮT TỈA ALPHA–BETA
topics: [minimax, alpha-beta pruning, game tree, zero-sum, horizon effect, quiescence, expectimax, chance node, move ordering, forward pruning]
last_processed: 2026-12-09
---

# 07 — Minimax và cắt tỉa Alpha–Beta

## Bản đồ tiết mục (Section map)

| Trang PDF | Tiết mục | Tóm tắt 1 dòng |
|---|---|---|
| 1 | Bìa | MINIMAX VÀ CẮT TỈA ALPHA–BETA — Phần tự học |
| 2 | Mục tiêu học tập | 4 mục tiêu |
| 3 | Bài toán đa tác tử và trò chơi | Định nghĩa multi-agent, game |
| 4 | Ba loại bài toán đa tác tử | Cooperative / Competitive / Mixed |
| 5 | Trò chơi | 6 thành phần mô hình hoá; ví dụ cờ carô |
| 6 | Đặc tả game theo AIMA | $S_0$, TO-MOVE, ACTIONS, RESULT, IS-TERMINAL, UTILITY |
| 7 | Cây trò chơi & độ phức tạp | Game tree, $b$, $m$; cần Evaluation Function |
| 8 | Phân loại game | Deterministic/Stochastic; Perfect/Imperfect; Zero-sum |
| 9 | Nguyên lý Minimax | MAX maximize, MIN minimize; ví dụ 3–5 / 2–9 |
| 10 | Công thức Minimax | Đệ quy; truyền ngược từ lá lên gốc |
| 11 | Ví dụ cây Minimax | MAX → 3 nhánh MIN |
| 12 | Bảo đảm và giới hạn Minimax (1) | 5 điều kiện bảo đảm |
| 13 | Bảo đảm và giới hạn Minimax (2) | $O(b^d)$, depth-limit, Horizon Effect |
| 14 | Nguyên lý Minimax (giả định) | 6 giả định cổ điển |
| 15 | Alpha–Beta Pruning | Ý tưởng cắt nhánh |
| 16 | Ý nghĩa $\alpha$ và $\beta$ | Cận dưới/cận trên; điều kiện tỉa |
| 17 | Alpha cutoff và Beta cutoff | Hai tình huống tỉa |
| 18 | Thứ tự xét nước đi | 6 loại ưu tiên move ordering |
| 19 | Độ phức tạp $\alpha$–$\beta$ | $O(b^d)$ xấu; $O(b^{d/2})$ lý tưởng |
| 20 | Trò chơi rất lớn: cắt theo độ sâu | EVAL vs UTILITY |
| 21 | Horizon Effect và Quiescence | Quiescence search |
| 22 | Singular extension và forward pruning | Selective search |
| 23 | Một số kỹ thuật forward pruning | (slide không có nội dung chữ) |
| 24 | Khi kết quả hành động có ngẫu nhiên | Nút CHANCE |
| 25 | Expectimax: max và chance | $V(A)=6$, $V(B)=7{,}5$ → chọn B |
| 26 | Ví dụ Expectimax | $E=[6,4,5]$ → chọn 6 |
| 27 | Minimax vs Expectimax | Worst-case vs kỳ vọng |
| 28 | Tại sao pruning expectimax khó hơn? | 3 lý do |
| 29 | Tổng kết Adversarial Search | 4 điểm |

## Tóm tắt (Summary)

Tài liệu mô hình hoá **trò chơi hai người tổng bằng không** và trình bày **nguyên lý Minimax** (MAX maximize, MIN minimize, cả hai chơi tối ưu), công thức đệ quy, ví dụ lan truyền giá trị, **giới hạn** ($O(b^d)$ và **horizon effect**), kỹ thuật **cắt tỉa Alpha–Beta** với ý nghĩa $\alpha/\beta$, hai loại cutoff, **move ordering**, độ phức tạp $O(b^{d/2})$ khi thứ tự lý tưởng, các kỹ thuật cho trò chơi lớn (**depth limit + EVAL**, **quiescence search**, **singular extension**, **forward pruning**), và mở rộng **Expectimax** cho trò chơi có **nút CHANCE**.

## Nội dung chi tiết (Detailed content)

### 7.1 Bài toán đa tác tử và trò chơi (trang 3)

- "**Bài toán đa tác tử** (multi-agent problem) là bài toán có **nhiều tác tử cùng tồn tại** trong một môi trường và **hành động của một tác tử có thể ảnh hưởng đến trạng thái, kết quả hoặc lựa chọn của các tác tử khác**."
- "**Trò chơi** (game) là một **trường hợp đặc biệt rất quan trọng** của bài toán đa tác tử, trong đó các tác tử thường có **mục tiêu đối kháng hoặc cạnh tranh**."

### 7.2 Ba loại bài toán đa tác tử (trang 4)

| Loại | Định nghĩa | Ví dụ |
|---|---|---|
| **Hợp tác — Cooperative** | "Các agent có **chung mục tiêu**." | "robot trong kho cùng vận chuyển hàng, **đội drone tìm người mất tích**" |
| **Cạnh tranh — Competitive** | "Các agent có **mục tiêu đối nghịch** (còn gọi là **Adversarial Search**)." | "**Cờ vua**, game đối kháng" |
| **Mixed / General-sum** | "Các agent **vừa có thể hợp tác vừa cạnh tranh**." | "game chiến thuật nhiều người" |

### 7.3 Mô hình hoá trò chơi (trang 5)

"Trong AI, game thường được mô hình hoá bằng: **States + Players + Actions + Transition Model + Terminal Test + Utility**."

**Ví dụ: cờ carô**

| Thành phần | Nội dung |
|---|---|
| **State** | "Trạng thái bàn cờ" |
| **Players** | "**MAX = X**, **MIN = O**" |
| **Actions** | "Đánh dấu X hoặc O vào **một ô trống**" |
| **Terminal Test** | "Kiểm tra **X thắng hay O thắng hay hoà**?" |
| **Utility** | (slide để trống giá trị) `[KHÔNG RÕ: slide không ghi công thức/giá trị Utility cho cờ carô]` |

### 7.4 Đặc tả game theo AIMA (trang 6)

| Thành phần | Ý nghĩa |
|---|---|
| $S_0$ | "**trạng thái ban đầu**" |
| $TO\text{-}MOVE(s)$ | "**ai đi ở lượt này**" |
| $ACTIONS(s)$ | "**nước đi hợp lệ**" |
| $RESULT(s,a)$ | "**trạng thái sau hành động**" |
| $IS\text{-}TERMINAL(s)$ | "**kết thúc?**" |
| $UTILITY(s,p)$ | "**điểm cuối cùng**" |

### 7.5 Cây trò chơi & độ phức tạp (trang 7)

1. "Không gian trạng thái của game thường được biểu diễn bằng **game tree**. **Mỗi tầng tương ứng với lượt của một người chơi**."
2. "Game tree **mở ra tất cả các chuỗi nước đi** từ vị trí hiện tại."
3. "Game tree thường **rất lớn** → **Hệ số phân nhánh $b$ và độ sâu $m$ có thể rất lớn**."
4. "Tìm kiếm thường **bất khả thi** với **cờ vua hoặc cờ vây** do việc duyệt toàn bộ game tree bằng search thuần tuý là không khả thi do **số trạng thái và số nhánh quá lớn**."
5. "Nếu **không thể search tới trạng thái thắng/thua cuối cùng**, ta **dừng ở một độ sâu nào đó** và **đánh giá trạng thái bằng Evaluation Function** để **ước lượng trạng thái đang lợi cho ai**."

### 7.6 Phân loại game (trang 8)

| Tiêu chí | Loại | Định nghĩa | Ví dụ |
|---|---|---|---|
| **Tất định** | **Deterministic game** | "một hành động **luôn dẫn đến đúng một trạng thái**" | "cờ vua, ca rô" |
| **Ngẫu nhiên** | **Stochastic game** | "kết quả **còn phụ thuộc vào ngẫu nhiên**" | "**xúc xắc**, cardgame" |
| **Thông tin** | **Perfect information** | "**mọi người chơi đều thấy toàn bộ trạng thái**" | "cờ vua" |
| **Thông tin** | **Imperfect information** | "**có thông tin bị ẩn**" | "**poker**, bài tiến lên…" |
| **Tổng** | **Zero-sum game** | "Nếu utility của MAX là $U$ thì utility của MIN là $\mathbf{-U}$" | — |

### 7.7 Nguyên lý Minimax (trang 9)

"Là nguyên lý **ra quyết định** trong **trò chơi đối kháng hai người** với giả định rằng:"

1. "Người chơi **MAX** cố gắng làm **giá trị kết quả lớn nhất**."
2. "Người chơi **MIN** cố gắng làm **giá trị kết quả nhỏ nhất**."
3. "**Cả hai đều chơi tối ưu**."

→ "**MAX cố maximize kết quả trong trường hợp MIN sẽ minimize kết quả đó**."

**Ví dụ tính:**

| Bước | Nội dung |
|---|---|
| "Nếu MAX chọn A" | "đến lượt MIN thì MIN sẽ chọn: $\min(3,5) = \mathbf{3}$" |
| "Nếu MAX chọn B" | "MIN sẽ chọn: $\min(2,9) = \mathbf{2}$" |
| "Vậy tại nút MAX" | "$\max(3,2) = \mathbf{3}$ → Do đó **MAX chọn A**" |

### 7.8 Công thức Minimax (trang 10)

"**Giá trị Minimax** của một trạng thái $s$:"

- "Nếu $s$ là **trạng thái kết thúc** thì $Minimax(s) = Utility(s)$."
- "Nếu **đến lượt MAX**: $Minimax(s) = \max_{a \in Actions(s)} Minimax(Result(s,a))$."
- "Nếu **đến lượt MIN**: $Minimax(s) = \min_{a \in Actions(s)} Minimax(Result(s,a))$."

> Công thức dạng giải tích **không in rõ** trong bản trích xuất (chỉ còn câu "Nếu đến lượt MAX:" / "Nếu đến lượt MIN:"). Dạng trên là **tái tạo theo chuẩn** — `[KHÔNG RÕ: bản trích xuất mất hai công thức; dạng max/min là dạng chuẩn của Minimax]`.

**Hai nhận xét:**
- "Giá trị được **truyền ngược từ lá lên gốc**."
- "**MAX giả định MIN luôn chọn phương án tệ nhất cho MAX**, rồi MAX chọn hành động có **kết quả tệ nhất đó là tốt nhất có thể**."

### 7.9 Ví dụ cây Minimax (trang 11)

Cây trên slide: gốc **MAX**, ba nhánh MIN. Các lá đọc được: **3, 12, 8 | 2, 4, 6 | 14, 5, 2**. Giá trị MIN: **3, 2, 2**. Giá trị MAX (gốc): **3**.

> Kiểm tra: $\min(3,12,8)=3$; $\min(2,4,6)=2$; $\min(14,5,2)=2$; $\max(3,2,2)=\mathbf{3}$ ✔.

### 7.10 Bảo đảm của Minimax (trang 12)

"Minimax **đảm bảo** rằng nếu:"

| # | Điều kiện |
|---|---|
| 1 | "trò chơi là **hai người chơi đối kháng**" |
| 2 | "hai bên **luân phiên lượt**" |
| 3 | "trò chơi **deterministic**" |
| 4 | "có **perfect information**" |
| 5 | "và **cả hai người chơi đều chơi tối ưu**" |

"thì Minimax sẽ **chọn nước đi có kết quả tốt nhất có thể bảo đảm được cho MAX**."

→ "**Max tối đa hoá kết quả tệ nhất mà Min có thể gây ra**."

### 7.11 Giới hạn của Minimax (trang 13)

| Khía cạnh | Nội dung |
|---|---|
| **Tính tối ưu** | "Nếu **duyệt toàn bộ game tree tới terminal states** và **utility chính xác** thì Minimax **là tối ưu**. **Minimax không bảo đảm rằng mình luôn thắng**." |
| **Giới hạn lớn nhất** | "**Cây trò chơi rất lớn**: $\mathbf{O(b^d)}$ với $b$ là **branching factor** và $d$ là **độ sâu của cây**." |
| **Hệ quả thực tế** | "Minimax đầy đủ cần **rất nhiều thời gian** → trong game thật, người ta thường chỉ **search đến một độ sâu giới hạn $d_{limit}$** rồi dùng $Evaluation(s)$ để **ước lượng trạng thái**." |
| **Horizon Effect** | "Giả sử một **trạng thái xấu** sẽ xảy ra ở độ sâu $d = n$ nhưng Minimax **chỉ search đến $d = n - 1$** → **không nhìn thấy hậu quả** → nước tiếp theo lại **xảy ra thảm hoạ**." |

**Định nghĩa Horizon Effect:** "sự kiện quan trọng **nằm ngay bên ngoài 'chân trời tìm kiếm'**."

### 7.12 Sáu giả định cổ điển của Minimax (trang 14)

1. "**Hai người chơi**."
2. "**Luân phiên lượt**."
3. "Trò chơi **deterministic**."
4. "**Perfect information**."
5. "**Hai người chơi đối kháng**."
6. "**Cả hai đều chơi tối ưu**."

### 7.13 Alpha–Beta Pruning — ý tưởng (trang 15)

- "Là kỹ thuật **tối ưu hoá Minimax** bằng cách **cắt bỏ những nhánh chắc chắn không thể ảnh hưởng đến quyết định cuối cùng**."
- "Alpha–Beta Pruning cho **cùng kết quả với Minimax** nhưng thường **phải xét ít node hơn rất nhiều**."

**Ý tưởng:**
- "Trong Minimax, **MAX muốn giá trị lớn nhất**, **MIN muốn giá trị nhỏ nhất**."
- "Trong quá trình duyệt cây, nếu ta đã biết **một nhánh hiện tại không thể tốt hơn một lựa chọn đã có** thì **không cần duyệt tiếp nhánh đó**."

### 7.14 Ý nghĩa $\alpha$ và $\beta$ (trang 16)

| Ký hiệu | Ý nghĩa |
|---|---|
| $\alpha$ | "**giá trị tốt nhất MAX đã bảo đảm được đến hiện tại** (**cận dưới**)" |
| $\beta$ | "**giá trị tốt nhất MIN đã bảo đảm được** (**cận trên**)" |
| **Điều kiện tỉa** | "Nếu $\mathbf{\alpha \ge \beta}$", "nhánh con còn lại **không làm thay đổi quyết định của tổ tiên** nữa" |

**Ví dụ minh hoạ (nguyên văn):**

| Bước | Nội dung |
|---|---|
| "Nhánh A" | "MIN xét $[3,5]$ → $A = \min(3,5) = 3$ → **MAX cập nhật $\alpha = 3$**" |
| "Sang nhánh B" | "MIN xét **con đầu tiên 2** → tại B: $\beta = 2$" |
| "Kết luận" | "Ta đã có $\alpha = 3$ và $\beta = 2$ ($\alpha \ge \beta$) → **có thể prune node 9**" |

**Lý do (nguyên văn):** "Vì **MIN đã có lựa chọn 2** thì dù node còn lại có là bao nhiêu → **MIN vẫn chọn 2**. Mặt khác, **MAX đã có nhánh A giá trị 3** nên **MAX sẽ không bao giờ chọn 2** → nên **không cần xét tiếp**."

### 7.15 Alpha cutoff và Beta cutoff (trang 17)

| Loại cutoff | Vị trí | Điều kiện | Lý do |
|---|---|---|---|
| **Beta cutoff** | "tại **MAX node**" | "nếu MAX tìm được giá trị $\mathbf{v \ge \beta}$" | "**MIN ở phía trên sẽ không chọn nhánh này** → có thể tỉa" |
| **Alpha cutoff** | "tại **MIN node**" | "nếu MIN tìm được $\mathbf{v \le \alpha}$" | "**MAX ở phía trên sẽ không chọn nhánh này** → có thể tỉa" |

**Kết luận:** "nếu $\mathbf{\alpha \le \beta}$ → **có thể tỉa**".

> **Mâu thuẫn nội tại:** trang 16 nói điều kiện tỉa là $\alpha \ge \beta$; trang 17 kết luận "nếu $\alpha \le \beta$ → có thể tỉa". Hai phát biểu **ngược nhau**. Điều kiện chuẩn là $\alpha \ge \beta$. `[KHÔNG RÕ: nguồn tự mâu thuẫn giữa trang 16 và trang 17; xem _analysis_notes.md]`

### 7.16 Thứ tự xét nước đi (Move Ordering) (trang 18)

**Sáu loại ưu tiên trong game thực tế:**

| # | Loại |
|---|---|
| 1 | "nước **bắt quân**" |
| 2 | "nước **chiếu**" |
| 3 | "nước **thắng từ lần search trước**" |
| 4 | "**heuristic move ordering**" |
| 5 | "**killer moves**" |
| 6 | "**history heuristic**" |

**Mục tiêu:**
- "**MAX**: xét nước **có vẻ tốt trước**."
- "**MIN**: xét nước **có vẻ xấu cho MAX trước**."

### 7.17 Độ phức tạp Alpha–Beta (trang 19)

| Trường hợp | Độ phức tạp |
|---|---|
| "**Xấu** (thứ tự kém)" | $\mathbf{O(b^d)}$ |
| "**Sắp thứ tự nước đi lý tưởng**" | "khoảng $\mathbf{O(b^{d/2})}$" |

**Nhận xét:** "Cùng tài nguyên có thể **tìm sâu hơn đáng kể** nhưng **không phải lúc nào cũng được**."

> Kiểm tra: $b^{d/2}$ so với $b^d$ → với cùng ngân sách node, độ sâu tăng gấp đôi.

### 7.18 Trò chơi rất lớn: phải cắt theo độ sâu (trang 20)

- "Khi **chưa tới terminal nhưng hết ngân sách** thì sử dụng $EVAL(s)$ để **ước lượng**."
- "**Lựa chọn giải pháp**: **depth-limited minimax + alpha-beta**."
- "**EVAL khác UTILITY**: điểm **xấp xỉ** của trạng thái **chưa kết thúc**."

### 7.19 Horizon Effect và Quiescence (trang 21)

| Khái niệm | Nội dung |
|---|---|
| **Horizon effect** | "nước xấu **không biến mất**, chỉ **bị đẩy ra ngoài độ sâu đang tìm**" |
| **Quiescence Search** | "kỹ thuật **mở rộng tìm kiếm thêm một số nước đi** sau độ sâu giới hạn nhưng **chỉ ở những trạng thái 'chưa ổn định'** hoặc **đang có biến động chiến thuật mạnh**" |
| **Mục tiêu** | "**giảm Horizon Effect** nhưng **không loại bỏ hoàn toàn**. Nếu trạng thái nguy hiểm **không thuộc loại nước đi mà quiescence search xét** thì AI **vẫn có thể bỏ sót**" |

**Tóm gọn:** "Quiescence Search **mở rộng thêm các nước đi chiến thuật** sau depth limit để **tránh đánh giá một vị trí đang ở giữa một chuỗi biến động**."

### 7.20 Singular extension và forward pruning (trang 22)

| Kỹ thuật | Định nghĩa |
|---|---|
| **Singular extension** | "**tăng độ sâu tìm kiếm** cho một nước đi nếu nước đi đó **có vẻ nổi bật vượt trội** so với tất cả các lựa chọn còn lại" |
| **Forward pruning** | "**loại bỏ một số nước đi ngay từ trước**, **không search đầy đủ** chúng vì chúng **có vẻ không đủ triển vọng**" |
| **Cảnh báo** | "Forward pruning **có thể loại mất nước thực sự tốt** nên **cần kiểm định**" |

**Định vị:** "Là kỹ thuật của **selective search** trong game AI: thay vì search **mọi nhánh đến cùng một độ sâu**, ta **đi sâu hơn ở nhánh quan trọng** và **bỏ bớt nhánh có vẻ không đáng xét**."

### 7.21 Slide trống (trang 23)

Tiêu đề "Một số kỹ thuật forward pruning" nhưng **không có nội dung chữ** trong bản trích xuất. `[KHÔNG RÕ: slide có thể chứa bảng/hình ảnh không trích xuất được]`

### 7.22 Trò chơi có nút CHANCE (trang 24)

- "**Trò chơi có nút CHANCE**: **gieo xúc xắc**, **rút quân bài**, **sinh sự kiện**."
- "**Không thể dùng MIN** cho biến cố ngẫu nhiên **không có ý chí đối kháng**."
- "Sử dụng **kỳ vọng theo xác suất** các kết quả."

### 7.23 Expectimax (trang 25)

- "Là thuật toán tìm kiếm cho các bài toán mà **kết quả của hành động có yếu tố ngẫu nhiên**, hoặc khi ta **mô hình hoá hành vi của đối thủ bằng xác suất** thay vì giả định đối thủ **luôn chơi tối ưu** như Minimax."
- "**MAX** chọn hành động có **giá trị kỳ vọng lớn nhất** → **Max node lấy Max**."
- "**Chance** lấy **trung bình có trọng số** của hậu quả → **Chance node lấy giá trị kỳ vọng**."

**Ví dụ (giả sử mỗi kết quả tại Chance node có xác suất 0,5):**

| Nhánh | Tính | Kết quả |
|---|---|---|
| A | $V(A) = 0{,}5 \times 4 + 0{,}5 \times 8$ | $\mathbf{6}$ |
| B | $V(B) = 0{,}5 \times 5 + 0{,}5 \times 10$ | $\mathbf{7{,}5}$ |
| Chọn | "$7{,}5 > 6$" | **MAX chọn B** |

### 7.24 Ví dụ Expectimax (trang 26)

Cây: gốc MAX, ba nút CHANCE với giá trị **6, 4, 5**. Lá: **0, 12 | 3, 5 | 1, 9**. "Mỗi nút CHANCE có **2 kết quả xác suất 1/2**: $E = [6,4,5]$ → **MAX chọn nhánh đầu (6)**."

> Kiểm tra: $(0+12)/2 = 6$; $(3+5)/2 = 4$; $(1+9)/2 = 5$ ✔. $\max(6,4,5) = 6$ ✔.

### 7.25 Minimax vs Expectimax (trang 27)

| | **Minimax** | **Expectimax** |
|---|---|---|
| **Giả định về đối thủ** | "đối thủ **cố ý chọn trường hợp bất lợi nhất** cho ta" | "**ngẫu nhiên xảy ra theo phân phối xác suất**" |
| **Phụ thuộc** | — | "phụ thuộc **mạnh vào mô hình xác suất**. Nếu **xác suất sai**, quyết định **có thể kém**" |
| **Mục tiêu tối ưu** | "**bảo thủ** hơn vì **không cần biết xác suất hành vi của đối thủ**, chỉ giả định **worst case** → **Tối ưu cho trường hợp xấu nhất**" | "**Tối ưu giá trị kỳ vọng**" |

### 7.26 Tại sao pruning expectimax khó hơn? (trang 28)

1. "Một **kết quả chưa xem** có thể **rất tốt/xấu** và **ảnh hưởng kỳ vọng**."
2. "Muốn **cắt có cơ sở** cần biết **cận trên/cận dưới của utility và xác suất**."
3. "**Không thể áp dụng $\alpha$–$\beta$ y hệt** ở các **node CHANCE**."

### 7.27 Tổng kết Adversarial Search (trang 29)

1. "**Minimax** lan truyền giá trị **từ cuối cây**, tối ưu theo **giả định đối thủ lý trí**."
2. "**Alpha–Beta** bỏ nhánh **an toàn**, **kết quả không đổi** nhưng **có thể nhanh hơn**."
3. "**Depth limit + evaluation** giúp áp dụng **trò chơi lớn**; chú ý **horizon effect**."
4. "**Expectimax** mô hình hoá **may rủi bằng kỳ vọng** thay vì **MIN**."

## Ví dụ / số liệu (Examples & data)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số loại bài toán đa tác tử | 3 | 4 |
| Số thành phần mô hình hoá game | 6 | 5 |
| Số thành phần đặc tả AIMA | 6 | 6 |
| Ví dụ Minimax đơn giản | $\min(3,5)=3$; $\min(2,9)=2$; $\max(3,2)=3$ → chọn A | 9 |
| Cây Minimax ví dụ | lá 3,12,8 / 2,4,6 / 14,5,2; MIN 3,2,2; MAX **3** | 11 |
| Số điều kiện bảo đảm Minimax | 5 | 12 |
| Độ phức tạp Minimax | $O(b^d)$ | 13 |
| Số giả định cổ điển | 6 | 14 |
| Ví dụ $\alpha$/$\beta$ | $\alpha=3$, $\beta=2$ → prune node 9 | 16 |
| Số loại cutoff | 2 | 17 |
| Số loại ưu tiên move ordering | 6 | 18 |
| Độ phức tạp $\alpha$–$\beta$ xấu | $O(b^d)$ | 19 |
| Độ phức tạp $\alpha$–$\beta$ lý tưởng | $O(b^{d/2})$ | 19 |
| Expectimax: $V(A)$ | $0{,}5\cdot4 + 0{,}5\cdot8 = 6$ | 25 |
| Expectimax: $V(B)$ | $0{,}5\cdot5 + 0{,}5\cdot10 = 7{,}5$ | 25 |
| Expectimax ví dụ 2 | lá 0,12 / 3,5 / 1,9 → $E=[6,4,5]$ → **6** | 26 |
| Xác suất mỗi kết quả Chance | 0,5 (hoặc 1/2) | 25, 26 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Minimax không bảo đảm thắng** — chỉ bảo đảm kết quả tốt nhất **có thể bảo đảm** dưới giả định đối thủ tối ưu.
2. **Minimax cần đủ 5 điều kiện** (hai người, luân phiên, deterministic, perfect information, cả hai tối ưu). Thiếu một điều kiện thì mất bảo đảm.
3. **Horizon effect không biến mất** khi tăng depth — chỉ bị đẩy ra xa. Quiescence search chỉ **giảm**, không loại bỏ.
4. **Forward pruning có thể loại mất nước tốt** — cần kiểm định.
5. **Expectimax phụ thuộc mạnh vào mô hình xác suất** — xác suất sai → quyết định kém.
6. **Không thể áp $\alpha$–$\beta$ y hệt cho node CHANCE**.
7. **Mâu thuẫn nội tại về điều kiện tỉa**: trang 16 nói $\alpha \ge \beta$, trang 17 nói $\alpha \le \beta$. Điều kiện chuẩn là $\alpha \ge \beta$ — xem `_analysis_notes.md`.
8. **EVAL ≠ UTILITY**: EVAL là **xấp xỉ** cho trạng thái **chưa kết thúc**; UTILITY chỉ có ở trạng thái kết thúc.
9. **Slide trang 23 trống nội dung** (tiêu đề "Một số kỹ thuật forward pruning").
10. **Utility của cờ carô không được ghi** ở trang 5.
11. **Công thức Minimax dạng giải tích bị mất** trong trích xuất (trang 10) — dạng max/min là tái tạo theo chuẩn.

## Nguồn gốc (Provenance)

- `04_MiniMax-Alpha-Beta.pdf` — 29 trang PDF; nội dung trang 1–29. Trích xuất tại [`raw/pdf/04_minimax_alpha_beta.md`](../raw/pdf/04_minimax_alpha_beta.md).
- Dòng nhận dạng: `MINIMAX VÀ CẮT TỈA ALPHA–BETA` — `Phần tự học`.
- Đây là tài liệu **tự học**, không phải slide bài giảng trực tiếp.

## Chủ đề liên quan (Related)

- [03 — Chiến lược tìm kiếm toàn cục](03_chien-luoc-tim-kiem-toan-cuc.md)
- [06 — Hàm heuristic (EVAL, admissible)](06_ham-heuristic.md)
- [08 — Suy luận chắc chắn](08_suy-luan-chac-chan.md)
