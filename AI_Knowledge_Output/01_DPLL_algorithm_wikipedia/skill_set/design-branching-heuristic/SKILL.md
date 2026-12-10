---
name: design-branching-heuristic
description: Thiết kế, so sánh và chọn hàm choose-literal (branching heuristic) cho DPLL, dựa trên hiểu biết rằng hiệu năng DPLL có thể là hằng số hoặc hàm mũ tuỳ cách chọn biến phân nhánh. Kích hoạt khi cần cải thiện tốc độ một DPLL solver, hoặc khi cần giải thích vì sao DPLL là "một họ thuật toán".
---

# Mục tiêu (Objective)

Tạo ra một hàm `choose-literal(Φ)` có thể giải thích được, đo được, so sánh được — và chứng minh bằng thực nghiệm rằng nó tốt hơn mặc định trên một bộ công thức chuẩn.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Một DPLL solver đã đúng nhưng chậm, và bạn đã xác định chi phí nằm ở số nhánh quyết định (không phải ở biểu diễn dữ liệu).
- Cần so sánh hai hay nhiều heuristic trên cùng bộ dữ liệu.
- Cần giải thích cho người khác hiểu vì sao "DPLL không phải một thuật toán".

**KHÔNG dùng khi:**
- Solver còn **sai** — sửa tính đúng trước (xem `implement-dpll-solver`).
- Vấn đề là hiệu năng của `unit propagation` (cấu trúc dữ liệu, watched literals) — heuristic không giúp.
- Bạn đã chuyển sang CDCL: ở đó cơ chế chọn biến là **activity-based**, không phải heuristic tĩnh của DPLL.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | DPLL solver đã **đúng** (qua test vét cạn) | ✔ | không thể đo heuristic trên solver sai |
| 2 | Bộ công thức benchmark có nhãn SAT/UNSAT | ✔ | tối thiểu 20 công thức, nhiều kích thước |
| 3 | Định nghĩa độ đo | ✔ | số quyết định, số lan truyền, thời gian, độ sâu đệ quy |
| 4 | Ngưỡng thời gian chờ | ✖ | để tránh treo trên công thức hàm mũ |
| 5 | Thứ tự biến cố định (để tái lập) | ✔ | nếu không, kết quả không so sánh được |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Xác lập baseline

1. Cài `choose-literal` mặc định: **literal chưa gán có chỉ số biến nhỏ nhất**.
2. Chạy trên toàn bộ benchmark; ghi lại: số quyết định, số lan truyền đơn vị, số lần quay lui, thời gian, và **kết quả đúng/sai**.
3. Lưu baseline — mọi heuristic mới phải **không làm sai** bất kỳ kết quả nào so với baseline (đối chiếu với bảng chân trị).

## Bước 2 — Chọn các ứng viên heuristic tĩnh

Chỉ dùng thông tin có sẵn trong Φ (không dùng lịch sử tìm kiếm, vì DPLL cổ điển không có):

| Ứng viên | Quy tắc | Trực giác |
|---|---|---|
| H1 — first-unassigned | literal chưa gán đầu tiên | baseline |
| H2 — most-frequent | biến xuất hiện nhiều nhất trong Φ | gán biến "nặng ký" trước để lan truyền nhiều |
| H3 — fewest-occurrence | biến xuất hiện ít nhất | thu hẹp ít ràng buộc trước |
| H4 — shortest-clause | literal trong mệnh đề ngắn nhất chưa thoả | nhắm vào mệnh đề gần vi phạm |
| H5 — polarity-majority | chọn cực xuất hiện nhiều hơn của biến tần suất cao | tăng khả năng thoả mãn ngay |
| H6 — random | literal chưa gán ngẫu nhiên (seed cố định) | đối chứng âm: phải tệ hơn hoặc bằng baseline |

> Nguồn **không** đặt tên cho các heuristic này. Đây là **các ứng viên do người biên soạn đề xuất** để thực thi quy trình, không phải nội dung của nguồn. Khi viết báo cáo phải ghi rõ điều đó.

## Bước 3 — Cài đặt có thể hoán đổi

1. Tách `choose-literal` sau một interface duy nhất: `choose(Φ, assignment) -> literal`.
2. Truyền heuristic qua tham số dòng lệnh; **không** sửa code solver cho từng heuristic.
3. Bảo đảm hàm **thuần** (không có side effect) và **tất định** (trừ H6 có seed cố định).

## Bước 4 — Chạy và ghi dữ liệu

Với mỗi (heuristic × công thức), ghi một dòng:

| heuristic | formula_id | n_vars | n_clauses | var | decisions | propagations | backtracks | time_ms | result |
|---|---|---|---|---|---|---|---|---|---|

- `var` = 1 nếu kết quả khác baseline (phải bằng 0 với mọi dòng).
- Chạy lặp ≥ 3 lần, lấy trung vị thời gian.

## Bước 5 — Phân tích

1. Loại mọi dòng có `var = 1` — đó là lỗi, không phải hiệu năng.
2. So sánh **số quyết định** (độ đo ổn định nhất, ít nhiễu) trước, thời gian sau.
3. Tìm công thức mà kết quả **đảo ngược** giữa hai heuristic — đây là bằng chứng thực nghiệm cho khẳng định "cùng một thể hiện có thể chạy hằng số hoặc hàm mũ tuỳ cách chọn".
4. Ghi lại các ca như vậy: đây là **bằng chứng cần đưa vào báo cáo**.

## Bước 6 — Kết luận & khuyến nghị

1. Nêu heuristic thắng theo trung vị số quyết định, **kèm** phương sai và các ca thua.
2. Nêu rõ: **không có heuristic thắng tuyệt đối** trên mọi công thức (nếu dữ liệu cho thấy vậy).
3. Khuyến nghị mặc định + điều kiện để đổi.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | `choose-literal` chỉ được gọi **sau** unit propagation và pure literal elimination | mã giả DPLL |
| 2 | Chỉ chọn literal **chưa gán** | quy tắc Decide yêu cầu `l, ¬l ∉ A` |
| 3 | Không đổi kết quả đúng/sai — heuristic chỉ đổi **đường đi**, không đổi **kết luận** | DPLL đầy đủ |
| 4 | Mọi heuristic phải tất định (hoặc có seed cố định) để tái lập | yêu cầu đo lường |
| 5 | Báo cáo phải nêu rõ heuristic nào là **đề xuất của người biên soạn**, không có trong nguồn | yêu cầu "không bịa" |
| 6 | Không dùng thông tin từ lần chạy trước (activity, VSIDS) nếu muốn ở trong khuôn khổ DPLL cổ điển | nguồn: DPLL không dùng learning |

# Ví dụ (input → output)

**Input:** Φ = `[[1,2],[-1,3],[2,-3],[-2,4],[3,4]]`, baseline H1.

**H1 (first-unassigned):** chọn `1=true` → xoá `[1,2]`, xoá `-1` khỏi `[-1,3]` → `[3]` → unit → `3=true` → xoá `[-1,3]`(đã xoá), `[2,-3]`, `[3,4]` → còn `[-2,4]` → chọn `2=true` → xoá `[-2,4]` → Φ rỗng → SAT. **Số quyết định: 2.**

**H2 (most-frequent):** đếm: biến 2 xuất hiện 3 lần, biến 3 xuất hiện 3 lần, biến 1: 2, biến 4: 2. Chọn `2=true` (hoặc `3`) theo tie-break chỉ số nhỏ → `2=true` → xoá `[1,2]`, `[2,-3]`; xoá `-2` khỏi `[-2,4]` → `[4]` → unit → `4=true` → xoá `[4]`, `[3,4]`; còn `[-1,3]` → chọn `1=false` → `[-1,3]` đúng → Φ rỗng → SAT. **Số quyết định: 2.**

**Output (dòng dữ liệu):**
```text
H1 | f_001 | 4 | 5 | 0 | 2 | 2 | 0 | 0.31ms | sat
H2 | f_001 | 4 | 5 | 0 | 2 | 1 | 0 | 0.29ms | sat
```

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | So sánh heuristic trên solver còn sai | Chạy test vét cạn trước; loại mọi dòng `var=1` |
| 2 | Đo thời gian một lần chạy | Chạy ≥ 3 lần, lấy trung vị; tắt logging trong vùng đo |
| 3 | Đổi thứ tự biến giữa các lần chạy | Cố định ánh xạ biến ↔ chỉ số |
| 4 | Kết luận "H2 tốt hơn" chỉ dựa trên 1 công thức | Cần ≥ 20 công thức, báo cáo cả phân bố |
| 5 | Quên rằng pure literal có thể đã "giải quyết" công thức trước khi heuristic được gọi | Ghi lại số lần `choose-literal` **không được gọi** |
| 6 | Gán đè literal đã gán | Thêm assert `literal not in assignment` |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mọi heuristic cho **cùng** kết quả SAT/UNSAT trên toàn bộ benchmark.
- [ ] Có bảng dữ liệu thô (không chỉ kết luận) cho từng cặp (heuristic, công thức).
- [ ] Có **ít nhất một** ca đảo ngược thứ hạng giữa hai heuristic, kèm giải thích.
- [ ] Heuristic mặc định được nêu rõ + điều kiện đổi.
- [ ] Báo cáo phân biệt rõ: khẳng định **có trong nguồn** vs **đề xuất của người biên soạn**.
- [ ] Seed cố định; chạy lại cho cùng kết quả.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/04_branching-heuristics.md`](../../knowledge_base/topics/04_branching-heuristics.md) — khẳng định gốc: "constant or exponential depending on the choice of the branching literals"
- [`../knowledge_base/topics/03_dpll-pseudocode.md`](../../knowledge_base/topics/03_dpll-pseudocode.md) — vị trí `choose-literal` trong mã giả
- [`../knowledge_base/topics/08_complexity-performance.md`](../../knowledge_base/topics/08_complexity-performance.md) — bối cảnh độ phức tạp
- [`../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — mục 2 (mốc thời gian cải tiến heuristic) và mục 6

# Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html`, mục *The algorithm* đoạn "The Davis–Logemann–Loveland algorithm depends on the choice of *branching literal*…" (dòng 77 của bản chuyển đổi); mục *Related algorithms* đoạn 2010–2019 (dòng 159); tham khảo [5] Marques-Silva (1999).
- Bản trích xuất thô: [`../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md`](../../knowledge_base/raw/wikipedia/dpll_algorithm_wikipedia.md).
