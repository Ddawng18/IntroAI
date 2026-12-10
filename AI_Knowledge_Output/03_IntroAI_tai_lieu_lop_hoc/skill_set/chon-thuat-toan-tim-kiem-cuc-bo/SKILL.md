---
name: chon-thuat-toan-tim-kiem-cuc-bo
description: Chọn và tinh chỉnh thuật toán tìm kiếm cục bộ (Hill Climbing, Random Restart, Simulated Annealing, Genetic Algorithm, Local Beam Search) cho bài toán tối ưu hoá khi không cần đường đi. Kích hoạt khi bài toán chỉ cần một cấu hình tốt, khi tìm kiếm toàn cục quá tốn kém, hoặc khi cần thiết kế hàm mục tiêu và phép sinh lân cận.
---

# Mục tiêu (Objective)

Chọn đúng một thuật toán trong 5 thuật toán cục bộ của nguồn, **định nghĩa $x$, $N(x)$, $f(x)$**, và **tinh chỉnh tham số** để tránh mắc kẹt ở cực trị cục bộ.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Kết quả cần là **một cấu hình chất lượng cao**, không cần chuỗi hành động.
- Không gian trạng thái **cực lớn** (không duyệt nổi toàn bộ).
- Có thể **định nghĩa lân cận** của một phương án.

**KHÔNG dùng khi:**
- Cần **đường đi** hoặc **giải thích từng bước** → dùng tìm kiếm toàn cục.
- Bài toán có **ràng buộc cứng** (biến/miền) → dùng CSP.
- Cần **nghiệm tối ưu được chứng minh** → local search **không** bảo đảm.
- Trò chơi đối kháng → dùng Minimax.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Cách biểu diễn một phương án hoàn chỉnh | ✔ | phải là phương án **đầy đủ**, không phải trạng thái bộ phận |
| 2 | Phép sinh lân cận $N(x)$ | ✔ | "phép biến đổi nhỏ" |
| 3 | Hàm mục tiêu $f(x)$ | ✔ | điểm hoặc chi phí (ghi rõ minimize hay maximize) |
| 4 | Điều kiện dừng | ✔ | đạt mục tiêu / hết vòng / không còn thay đổi |
| 5 | Ngân sách thời gian | ✖ | cho SA/GA |
| 6 | Có chấp nhận nhiều lần chạy không | ✖ | cho Random Restart |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Kiểm tra tính hợp lệ của mô hình

1. $x$ có phải **phương án hoàn chỉnh** không? (Local search không sửa được phương án dở dang.)
2. $N(x)$ có **sinh được** trong thời gian chấp nhận được không?
3. $f(x)$ có **tính được** nhanh không? ("Heuristic phức tạp quá có thể làm mất lợi ích" — LS, tr.40 nói về heuristic search, cùng nguyên lý.)
4. Điều kiện dừng có **đo được** không?

## Bước 2 — Chọn thuật toán theo triệu chứng

| Triệu chứng / Yêu cầu | Thuật toán | Lý do (nguồn) |
|---|---|---|
| Cần đơn giản, mỗi bước chọn lân cận tốt nhất | **Hill Climbing** | "biến thể cơ bản nhất" |
| Mỗi lần HC chạy nhanh nhưng **nhạy điểm đầu** | **Random Restart** | "Phù hợp khi mỗi lần Hill Climbing chạy nhanh nhưng nhạy với điểm đầu" |
| HC **kẹt ở cực trị cục bộ**, cần **chấp nhận bước tệ** | **Simulated Annealing** | "Có thể thoát cực tiểu cục bộ" |
| Cần **khám phá nhiều vùng cùng lúc** và có phép lai ghép tự nhiên | **Genetic Algorithm** | "Khám phá nhiều vùng cùng lúc" |
| Muốn **nhiều trạng thái song song** nhưng **không cần lai ghép/đột biến** | **Local Beam** | "Không bắt buộc có lai ghép hoặc đột biến" |
| Có **quá nhiều lân cận** không duyệt hết được | **First-Choice HC** | "Sinh ngẫu nhiên từng lân cận một, thấy cái nào tốt hơn là chọn luôn" |

## Bước 3 — Tinh chỉnh tham số

| Thuật toán | Tham số quan trọng (nguồn) | Gợi ý khởi đầu |
|---|---|---|
| **Hill Climbing** | "Lân cận và dừng" | quy tắc xử lý hoà; ngưỡng cải thiện tối thiểu |
| **Random Restart** | "Số lần thử" | $r$; nếu xác suất thành công mỗi lần là $p$ → kỳ vọng $1/p$ lần |
| **SA** | "$T_0$, lịch nhiệt" | $T_0$ lớn (ví dụ 1000), $\alpha = 0{,}95$ |
| **GA** | "$P$, tỉ lệ toán tử" | $P$ = kích thước quần thể; có elitism |
| **Local Beam** | "$k$, cách giữ đa dạng" | $k$ = beam width |

(Nguồn: bảng tổng kết LS tr.50)

## Bước 4 — Ghi lại chẩn đoán mắc kẹt

Nếu Hill Climbing dừng mà chưa đạt mục tiêu, phân loại nguyên nhân (LS, tr.17):

| Nguyên nhân | Dấu hiệu | Cách xử lý |
|---|---|---|
| **Cực trị cục bộ** | không lân cận nào tốt hơn, nhưng $f$ còn xa mục tiêu | Random Restart hoặc SA |
| **Vùng bằng phẳng** | nhiều lân cận **cùng** giá trị | cho phép bước ngang (sideways) có giới hạn, hoặc SA |
| **Sống núi hẹp** | cần nhiều bước đổi hướng | đổi **phép sinh lân cận** |

## Bước 5 — Đánh giá công bằng

1. Chạy **nhiều seed**, không đánh giá bằng một lần chạy (LS, tr.51).
2. So sánh **cùng ngân sách** (cùng số lần đánh giá $f$).
3. Ghi lại **phân bố** kết quả (trung vị, tốt nhất, tỷ lệ đạt mục tiêu), không chỉ trung bình.

## Bước 6 — Xuất khuyến nghị

| Trường | Nội dung |
|---|---|
| Thuật toán | … |
| Định nghĩa $x, N(x), f(x)$ | … |
| Tham số khởi đầu | … |
| Chiến lược tránh mắc kẹt | … (theo bảng tr.50) |
| Kế hoạch đánh giá | số seed, ngân sách, độ đo |
| Rủi ro | ví dụ SA nhạy lịch nhiệt; GA hội tụ sớm |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | $x$ phải là phương án **hoàn chỉnh** | LS, tr.4 |
| 2 | Chỉ chuyển sang lân cận khi $f(x^*) < f(x)$ — **đối với Hill Climbing thuần** | LS, tr.9–10 |
| 3 | SA **được phép** nhận bước tệ với xác suất $P=e^{-\Delta E/T}$ | LS, tr.28 |
| 4 | GA cần **duy trì đa dạng** và có thể dùng **elitism** | LS, tr.34 |
| 5 | Local Beam **không** phải $K$ lần HC độc lập | LS, tr.44 |
| 6 | Không đánh giá bằng một lần chạy | LS, tr.51 |
| 7 | Local search **không bảo đảm** tối ưu toàn cục | LS, tr.6 |

# Ví dụ (input → output)

**Input:** Xếp 20 nhân viên vào 5 ca, mỗi ca cần số người nhất định; cần giảm số vi phạm ràng buộc mềm. Không cần đường đi.

**Output:**

| Trường | Nội dung |
|---|---|
| Thuật toán | **Simulated Annealing** |
| $x$ | vector 20 phần tử, $x_i \in \{1..5\}$ = ca của nhân viên $i$ |
| $N(x)$ | đổi ca của **một** nhân viên |
| $f(x)$ | tổng số vi phạm (minimize) |
| Tham số | $T_0 = 1000$, $\alpha = 0{,}95$, số vòng $I$ = 50.000 |
| Tránh mắc kẹt | nhận bước tệ theo Metropolis |
| Đánh giá | 20 seed, cùng 50.000 đánh giá $f$ mỗi seed |
| Rủi ro | "Nhạy với lịch nhiệt. Có thể chạy lâu và kết quả có tính ngẫu nhiên" |

**Ví dụ 2:** Nếu mỗi lần HC rất nhanh và chỉ nhạy điểm đầu → **Random Restart** với $r$ lần, giữ best-so-far.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Dùng HC cho bài có nhiều cực trị | Đổi SA hoặc Random Restart |
| 2 | Đặt $T_0$ quá nhỏ | SA hành xử như HC, không thoát được |
| 3 | Giảm $T$ quá nhanh | Mất khám phá |
| 4 | GA không có elitism | Mất lời giải tốt nhất |
| 5 | Local Beam coi như K lần HC | Sai — có chia sẻ thông tin |
| 6 | Kết luận từ 1 seed | Chạy nhiều seed |
| 7 | So sánh hai thuật toán với ngân sách khác nhau | Cùng số lần đánh giá $f$ |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Có định nghĩa rõ $x$, $N(x)$, $f(x)$, điều kiện dừng.
- [ ] Thuật toán chọn khớp với bảng triệu chứng Bước 2.
- [ ] Tham số có giá trị cụ thể (không để "tuỳ chỉnh").
- [ ] Có chiến lược chống mắc kẹt tương ứng nguyên nhân.
- [ ] Kế hoạch đánh giá dùng **nhiều seed** và **cùng ngân sách**.
- [ ] Có nêu rủi ro.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/04_tim-kiem-cuc-bo.md`](../../knowledge_base/topics/04_tim-kiem-cuc-bo.md)
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — HC, RR, SA, GA, Local Beam, Metropolis
- [`../knowledge_base/topics/05_csp.md`](../../knowledge_base/topics/05_csp.md) — nếu bài toán có ràng buộc cứng (min-conflicts)

# Nguồn gốc (Provenance)

- `03_Local_Search_TV.pdf` tr.3–4, 6–7, 9–10, 17, 19, 21, 25–28, 33–35, 42–44, 50–51.
