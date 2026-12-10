---
name: giai-bai-toan-csp
description: Mô hình hoá một bài toán thành CSP (biến, miền, ràng buộc) rồi chọn và áp dụng kỹ thuật giải phù hợp (backtracking, AC-3, MRV/degree/LCV, forward checking, MAC, min-conflicts). Kích hoạt khi bài toán là "gán giá trị cho một tập biến sao cho mọi ràng buộc thoả mãn" — lập lịch, phân công, Sudoku, cấu hình, tô màu.
---

# Mục tiêu (Objective)

Tạo ra một mô hình CSP **đúng và đủ**, rồi chọn chuỗi kỹ thuật **lan truyền + tìm kiếm + heuristic** để giải, kèm đánh giá.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Bài toán có dạng: **gán giá trị cho biến** với **ràng buộc** giữa chúng.
- Có thể **kiểm tra cục bộ** một ràng buộc (chỉ liên quan vài biến).
- Cần **nghiệm** chứ không cần đường đi.

**KHÔNG dùng khi:**
- Bài toán yêu cầu **chuỗi hành động** → tìm kiếm trạng thái.
- Ràng buộc **toàn cục phức tạp** không phân rã được (ví dụ ràng buộc phụ thuộc toàn bộ nghiệm) → có thể vẫn dùng nhưng cần biến đổi.
- Bài toán là **tối ưu hoá** không có ràng buộc cứng → local search.
- Có yếu tố đối kháng/ngẫu nhiên → Minimax/Expectimax.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Danh sách biến $X$ | ✔ | mỗi biến là một quyết định cần chốt |
| 2 | Miền $D_i$ cho từng biến | ✔ | miền càng nhỏ càng tốt |
| 3 | Danh sách ràng buộc $C$ | ✔ | ghi rõ arity |
| 4 | Có biết trước một số giá trị không | ✖ | sẽ thành **unary constraint** |
| 5 | Cần **một** nghiệm hay **tối ưu** | ✔ | CSP cổ điển chỉ tìm nghiệm |
| 6 | Ràng buộc có dạng **nhị phân** được không | ✖ | quyết định dùng AC-3 |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Mô hình hoá

1. Liệt kê **biến** $X$ = các quyết định.
2. Với mỗi biến, xác định **miền** $D_i$ **nhỏ nhất còn đúng**.
3. Liệt kê **ràng buộc** và phân loại:

| Loại | Định nghĩa (nguồn) | Ví dụ |
|---|---|---|
| **Unary** | "Liên quan tới **một biến**" | $X > 2$; ô Sudoku cho sẵn |
| **Binary** | "Liên quan tới **hai biến**" | $WA \ne NT$ |
| **Higher-order / Global** | "Liên quan đến **nhiều biến cùng lúc**" | $AllDifferent(X_1,\dots,X_9)$ |

4. **Kiểm tra mô hình trên một nghiệm đã biết** (nếu có) — nếu nghiệm đó vi phạm mô hình thì mô hình sai.

> Bài học từ nguồn: bài xếp lịch thi khai miền {Sáng, Trưa, Tối} nhưng nghiệm dùng "Chiều" → **mô hình không nhất quán** (CSP, tr.7). Luôn kiểm tra miền chứa mọi giá trị sẽ dùng.

## Bước 2 — Chọn cấu trúc dữ liệu & khởi tạo

1. Nếu nhiều ràng buộc **nhị phân** → dựng **constraint graph**: node = biến, edge = ràng buộc.
2. **Áp unary constraint trước** (node consistency): xoá mọi giá trị vi phạm unary constraint khỏi miền.
   - Ví dụ nguồn: $D_X = \{1,2,3,4,5\}$ với $X>2$ → $\{3,4,5\}$.
3. Nếu sau bước này có miền rỗng → **bài toán vô nghiệm**, dừng.

## Bước 3 — Chọn mức lan truyền

| Mức | Khi nào dùng | Chi phí |
|---|---|---|
| **Không lan truyền** (backtracking thuần) | bài nhỏ | thấp |
| **Forward Checking (FC)** | mặc định; cần nhanh | thấp–trung bình |
| **AC-3 / MAC** | bài khó, cần cắt nhánh mạnh | cao hơn |

**Quy tắc của nguồn:**
- "**FC chỉ kiểm tra các cạnh kề biến vừa gán**" → "**có thể bỏ sót mâu thuẫn giữa hai biến chưa gán**".
- "**MAC mạnh hơn FC** vì **lan truyền qua các cung không trực tiếp kề**."
- "**So sánh FC và MAC cần cùng thứ tự biến** để công bằng."

## Bước 4 — Chạy AC-3 (nếu chọn)

Theo đúng 7 bước của nguồn (CSP, tr.17):

1. Đưa **tất cả các cung** vào queue.
2. Lấy một cung $X_i \to X_j$.
3. Với mỗi $x \in D_{X_i}$, tìm một $y \in D_{X_j}$ **hỗ trợ** nó.
4. Nếu **không có support** → **xoá $x$**.
5. Nếu **domain $X_i$ thay đổi** → **thêm các cung liên quan quay lại queue**.
6. Nếu **domain rỗng** → **failure**.
7. Nếu **queue rỗng** → **đạt arc consistency**.

> Bỏ bước 5 là lỗi phổ biến nhất — AC-3 sẽ không đạt arc consistency thật.

## Bước 5 — Chạy backtracking với heuristic

**Vòng lặp backtracking** (CSP, tr.11): chọn biến chưa gán → thử giá trị → kiểm tra constraint → hợp lệ thì tiếp tục → vi phạm thì thử giá trị khác → hết giá trị thì quay lui.

**Chọn biến:**
1. **MRV** (most constrained variable): "Chọn biến chưa gán có **miền hợp lệ nhỏ nhất**."
2. Nếu hoà MRV → **degree heuristic**: "Chọn biến **tham gia nhiều ràng buộc với biến chưa gán nhất**."

**Chọn giá trị:**
3. **LCV**: "Thử giá trị **ít loại phương án của hàng xóm nhất**."

> "**MRV chọn biến; LCV chọn giá trị** — hai tiêu chí **khác vai trò**." Không hoán đổi.

## Bước 6 — Nếu bài quá lớn: min-conflicts

1. Bắt đầu từ một **phép gán đầy đủ** (có thể còn xung đột).
2. Lặp: **chọn biến tham gia xung đột**, đổi sang **giá trị giảm số xung đột**.
3. Có **giới hạn bước** và **restart** — vì "**không đảm bảo luôn tìm được nghiệm**".
4. Phù hợp bài **rất lớn** như N-Queens.

## Bước 7 — Nếu có cấu trúc: khai thác đồ thị

| Cấu trúc | Cách làm (nguồn) |
|---|---|
| Đồ thị **tách thành thành phần độc lập** | "**Giải riêng rồi ghép**" |
| **Đồ thị cây** | "Giải hiệu quả bằng **lan truyền và thứ tự phù hợp**" |
| Có chu trình | "**Cycle cutset**: gán vài biến để **phần còn lại trở thành cây**" |

## Bước 8 — Xuất kết quả

Xuất: mô hình CSP (bảng biến/miền/ràng buộc), kỹ thuật đã dùng, nghiệm hoặc kết luận vô nghiệm, số node đã mở rộng.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Nghiệm phải **đồng thời complete và consistent** | CSP, tr.9 |
| 2 | Miền phải chứa **mọi giá trị sẽ dùng** | bài học từ CSP, tr.7 |
| 3 | `AllDifferent` là **ràng buộc toàn cục**, không phải binary | CSP, tr.9 |
| 4 | MRV chọn **biến**, LCV chọn **giá trị** | CSP, tr.21 |
| 5 | Degree heuristic **không** phải "nhiều giá trị nhất" | CSP, tr.20 |
| 6 | AC-3 phải **thêm cung lại queue** khi domain đổi | CSP, tr.17 |
| 7 | FC có thể bỏ sót mâu thuẫn giữa hai biến chưa gán | CSP, tr.22 |
| 8 | Min-conflicts **không** đảm bảo tìm được nghiệm | CSP, tr.24 |
| 9 | So sánh FC vs MAC phải cùng **thứ tự biến** | CSP, tr.23 |

# Ví dụ (input → output)

**Input:** Xếp 4 môn thi vào 3 ca sao cho môn có sinh viên chung không trùng ca; môn A chỉ được ca 1 hoặc 2; môn D không được ca 1.

**Output — mô hình:**

| Thành phần | Nội dung |
|---|---|
| Biến | $X = \{A, B, C, D\}$ |
| Miền | $D_A = \{1,2\}$; $D_B = D_C = \{1,2,3\}$; $D_D = \{2,3\}$ |
| Ràng buộc | $A \ne B$, $B \ne C$, $C \ne D$ (binary); $A \in \{1,2\}$, $D \ne 1$ (unary) |

**Chạy:**
- Bước 2: áp unary → $D_A = \{1,2\}$, $D_D = \{2,3\}$.
- Bước 3: chọn **FC**.
- Bước 5: MRV chọn biến có miền nhỏ nhất → $A$ (2 giá trị). LCV thử $A=1$ trước (ít hạn chế $B$ hơn $A=2$? — phải **đếm** số giá trị bị loại của hàng xóm).
- Kết quả ví dụ: $A=1$, $B=2$, $C=3$, $D=2$ `[KHÔNG RÕ: nguồn không cho ví dụ này; đây là minh hoạ của người biên soạn]`.

**Ví dụ 2 (Sudoku):** 81 biến, miền $\{1..9\}$; ràng buộc $AllDifferent$ cho 9 hàng + 9 cột + 9 block; các ô cho sẵn là **unary constraint**.

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Miền thiếu giá trị cần dùng | Mở rộng miền; kiểm tra bằng nghiệm đã biết |
| 2 | Áp unary constraint sau khi tìm kiếm | Áp **trước** (node consistency) |
| 3 | AC-3 không thêm cung lại queue | Thêm bước 5 |
| 4 | Dùng MRV để chọn giá trị | MRV chọn **biến**; LCV chọn **giá trị** |
| 5 | Nghĩ degree heuristic = nhiều giá trị nhất | Sai |
| 6 | Dùng min-conflicts cho bài nhỏ cần nghiệm chắc chắn | Dùng backtracking + lan truyền |
| 7 | So sánh FC/MAC với thứ tự biến khác nhau | Cố định thứ tự |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Mô hình có đủ $X$, $D$, $C$, phân loại ràng buộc.
- [ ] Nghiệm kiểm tra được: **complete** và **consistent**.
- [ ] Nếu vô nghiệm, có lý do (miền rỗng sau lan truyền, hoặc vét cạn).
- [ ] Kỹ thuật lan truyền được nêu rõ (none/FC/AC-3/MAC).
- [ ] Heuristic chọn biến và chọn giá trị được nêu rõ vai trò.
- [ ] Nếu dùng min-conflicts: có giới hạn bước và restart.
- [ ] Có số liệu (số node mở rộng) để so sánh.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/05_csp.md`](../../knowledge_base/topics/05_csp.md)
- [`../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — CSP, AllDifferent, AC-3, MRV, LCV, FC, MAC
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục D

# Nguồn gốc (Provenance)

- `04_CSP.pdf` tr.3–25.
