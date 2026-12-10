---
name: chon-chien-luoc-tim-kiem
description: Chọn đúng chiến lược tìm kiếm (BFS, UCS, DFS, DLS, IDS, Bidirectional, Greedy, A*, Weighted A*) cho một bài toán đã mô hình hoá thành không gian trạng thái, kèm phân tích đầy đủ/tối ưu/thời gian/bộ nhớ. Kích hoạt khi cần quyết định "dùng thuật toán tìm kiếm nào" hoặc khi cần giải thích vì sao một lựa chọn là sai/đúng.
---

# Mục tiêu (Objective)

Từ mô tả bài toán (không gian trạng thái, chi phí bước, yêu cầu tối ưu, ngân sách bộ nhớ, heuristic có sẵn), chọn **một** chiến lược tìm kiếm và **bảo vệ được lựa chọn** bằng 4 tiêu chí của nguồn.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi:**
- Đã có mô hình bài toán tìm kiếm (đủ 6 thành phần) và cần chọn thuật toán.
- Cần đánh giá một thuật toán đang dùng có phù hợp không.
- Cần so sánh hai thuật toán trên cùng bài toán.

**KHÔNG dùng khi:**
- Chưa mô hình hoá bài toán → làm bước 1 trước (xem `../knowledge_base/topics/02_...`).
- Bài toán là **tối ưu hoá trạng thái cuối** (không cần đường đi) → dùng `chon-thuat-toan-tim-kiem-cuc-bo`.
- Bài toán có cấu trúc biến/miền/ràng buộc → dùng `giai-bai-toan-csp`.
- Bài toán là trò chơi đối kháng → dùng `cai-dat-minimax-alpha-beta`.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Không gian trạng thái + $s_0$ + goal test + actions | ✔ | 4/6 thành phần của nguồn |
| 2 | Action cost $c(s,a,s')$ — bằng nhau hay khác nhau | ✔ | quyết định BFS vs UCS |
| 3 | Có heuristic $h(n)$ đáng tin không | ✔ | quyết định A\* vs UCS |
| 4 | Có cần **đường đi** hay chỉ cần **kết luận** | ✔ | |
| 5 | Ngân sách bộ nhớ | ✔ | quyết định DFS/IDS vs BFS/A\* |
| 6 | Có cần tối ưu tuyệt đối không | ✔ | quyết định Weighted A\*/Greedy |
| 7 | Biết được độ sâu nghiệm không | ✖ | quyết định DLS vs IDS |

# Quy trình từng bước (Step-by-step procedure)

## Bước 1 — Kiểm tra mô hình đã đủ 6 thành phần

Theo nguồn: $S$ (state space), $s_0$, $A(s)$, $Result(s,a)$, goal test, $c(s,a,s')$. Thiếu thành phần nào → **không chọn thuật toán được**.

## Bước 2 — Trả lời 4 câu quyết định

| # | Câu hỏi | Nếu CÓ | Nếu KHÔNG |
|---|---|---|---|
| 1 | Mọi bước có **cùng chi phí**? | BFS có thể tối ưu | phải UCS/A\* |
| 2 | Có **heuristic admissible** đáng tin? | A\* | UCS/Greedy |
| 3 | Cần **đường đi**, không chỉ kết luận? | BFS/DFS/UCS/A\* | local search |
| 4 | **Bộ nhớ** là ràng buộc chính? | DFS/DLS/IDS/IDA\* | BFS/A\* |

## Bước 3 — Áp bảng chọn của nguồn

| Tình huống | Lựa chọn gợi ý | Lý do (nguyên văn) |
|---|---|---|
| "Mọi bước có cùng cost, nghiệm nông" | **BFS** | "Ít bước nhất" |
| "Trọng số khác nhau, không có $h$" | **UCS** | "Tối ưu theo tổng cost" |
| "Bộ nhớ ít, chỉ cần nghiệm khả thi" | **DFS/DLS** | "Lưu ít node hơn" |
| "Nghiệm chưa biết depth, cost bằng" | **IDS** | "Ít RAM, vẫn tìm độ sâu thấp" |
| "Có heuristic tin cậy, cần tối ưu" | **A\*** | "Kết hợp $g$ và $h$" |
| "Ưu tiên tốc độ hơn tối ưu" | **Greedy / Weighted A\*** | "Ít đảm bảo, có thể nhanh hơn" |

(Nguồn: `03_Chien_luoc_tim_kiem_toan_cuc.pdf` tr.44)

## Bước 4 — Kiểm tra các ràng buộc cài đặt đặc biệt

| Thuật toán | Ràng buộc cài đặt **bắt buộc** |
|---|---|
| **BFS** | frontier là **FIFO queue**; goal test có thể lúc sinh |
| **UCS** | frontier là **priority queue theo $g$**; **goal test lúc POP**, không lúc sinh |
| **DFS** | frontier là **Stack**; cần **cycle checking** nếu đồ thị có chu trình |
| **DLS** | phải phân biệt **cutoff** vs **failure** |
| **IDS** | lặp DLS $l=0,1,2,\dots$ |
| **Greedy** | ưu tiên $h$; **không** đảm bảo tối ưu |
| **A\*** | kiểm tra $h$ **admissible**; nếu graph search cần **consistent**; lưu `best_g` trong `reached` |
| **Weighted A\*** | $f_w = g + w\cdot h$, $w>1$ |

> **Điểm chết người:** UCS/A\* mà kiểm tra goal lúc **sinh node** có thể trả nghiệm **không tối ưu** (nguồn: 12 thay vì 5, tr.12).

## Bước 5 — Phân tích 4 tiêu chí

Xuất bảng:

| Tiêu chí | Giá trị | Ghi chú |
|---|---|---|
| Completeness | có/không + điều kiện | BFS: cần $b$ hữu hạn; DFS: cần cycle check |
| Optimality | có/không + điều kiện | BFS: khi cost bằng; UCS: khi $\varepsilon>0$ |
| Time | $O(\cdot)$ | BFS/UCS/DFS/A\*: $O(b^d)$; UCS: $O(b^{1+\lfloor C^*/\varepsilon\rfloor})$ |
| Space | $O(\cdot)$ | BFS/A\*: giữ frontier lớn; DFS: $O(bm)$ |

## Bước 6 — Kiểm tra heuristic (nếu chọn A\*)

1. Kiểm tra **admissible**: $h(n) \le h^*(n)$ — cần biết $h^*$ hoặc lập luận cận dưới.
2. Kiểm tra **consistent**: $h(n) \le c(n,n')+h(n')$ trên **mọi** cạnh.
3. Nếu không chứng minh được admissible → **mất bảo đảm tối ưu**; ghi rõ.

## Bước 7 — Xuất khuyến nghị

| Trường | Nội dung |
|---|---|
| Thuật toán chọn | … |
| Lý do (trích bảng Bước 3) | … |
| Điều kiện đi kèm | … |
| Rủi ro | … |
| Phương án dự phòng | … |

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | **Không dùng BFS** nếu chi phí các bước khác nhau | 03, tr.5 |
| 2 | **UCS/A\* phải goal-test lúc POP** | 03, tr.9, 12 |
| 3 | **DFS phải có cycle checking** trên đồ thị có chu trình | 03, tr.17 |
| 4 | **Cutoff ≠ failure** | 03, tr.18–19 |
| 5 | Greedy **không** đảm bảo tối ưu | 03, tr.27–29 |
| 6 | A\* chỉ tối ưu khi $h$ admissible/consistent **và** cost dương | 03, tr.30 |
| 7 | So sánh thuật toán phải nêu **giả định + cơ chế trùng lặp + goal test** | 03, tr.45 |
| 8 | Không so sánh hai thuật toán chạy trên **thứ tự biến/nút khác nhau** | yêu cầu công bằng |

# Ví dụ (input → output)

**Input:** Bản đồ giao thông 500 nút, chi phí là **thời gian** (khác nhau theo giờ), có heuristic **khoảng cách chim bay**, cần đường đi tối ưu, RAM 2 GB.

**Output:**

| Trường | Nội dung |
|---|---|
| Thuật toán chọn | **A\*** |
| Lý do | "Có heuristic tin cậy, cần tối ưu" → "Kết hợp $g$ và $h$" (03, tr.44) |
| Điều kiện | $h$ = khoảng cách chim bay **phải cùng đơn vị với chi phí** — nhưng chi phí là **thời gian**, nên **không dùng trực tiếp**; phải đổi sang **cận dưới thời gian** (03, tr.26) `[đây là điểm nguồn nhấn mạnh]` |
| Rủi ro | A\* giữ frontier lớn; RAM 2 GB có thể không đủ nếu $b$ lớn (03, tr.41) |
| Dự phòng | IDA\* hoặc Weighted A\* ($w=1{,}2$) nếu hết RAM |

**Ví dụ 2 (ngược):** Mê cung mọi bước cost 1, cần đường ít bước → **BFS**. Lý do: "Mọi bước có cùng cost, nghiệm nông / Ít bước nhất".

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Dùng BFS với trọng số khác nhau | Chuyển UCS |
| 2 | UCS dừng khi vừa sinh Goal | Đổi sang goal-test lúc pop |
| 3 | Dùng DFS trên đồ thị có chu trình mà không cycle check | Thêm cycle checking hoặc graph search |
| 4 | Báo "không có lời giải" khi DLS trả cutoff | Đó là **cutoff**, tăng $l$ |
| 5 | Dùng heuristic không admissible mà tuyên bố tối ưu | Chứng minh admissible hoặc bỏ tuyên bố |
| 6 | Dùng heuristic sai đơn vị (km cho bài tối ưu thời gian) | Đổi sang cận dưới cùng đơn vị |
| 7 | Lưu `reached` theo state mà không lưu `best_g` | Lưu `best_g` và cập nhật khi tốt hơn |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Bảng khuyến nghị có đủ 5 trường.
- [ ] Mọi lý do **truy được** về bảng Bước 3 (tr.44).
- [ ] Phân tích 4 tiêu chí có đủ completeness/optimality/time/space với điều kiện.
- [ ] Nếu chọn A\*/Greedy: đã kiểm tra admissible/consistent (hoặc ghi rõ mất bảo đảm).
- [ ] Các ràng buộc cài đặt đặc biệt ở Bước 4 được nêu.
- [ ] Có phương án dự phòng.

# Tham chiếu knowledge base (KB references)

- [`../knowledge_base/topics/03_chien-luoc-tim-kiem-toan-cuc.md`](../../knowledge_base/topics/03_chien-luoc-tim-kiem-toan-cuc.md) — toàn bộ 42 tiết mục
- [`../knowledge_base/topics/02_bieu-dien-bai-toan-tim-kiem.md`](../../knowledge_base/topics/02_bieu-dien-bai-toan-tim-kiem.md) — 6 thành phần, frontier/reached
- [`../knowledge_base/topics/06_ham-heuristic.md`](../../knowledge_base/topics/06_ham-heuristic.md) — admissible, consistent, dominance
- [`../knowledge_base/faq.md`](../../knowledge_base/faq.md) — mục B

# Nguồn gốc (Provenance)

- `03_Chien_luoc_tim_kiem_toan_cuc.pdf` tr.5, 9, 12, 14, 17–19, 26–30, 41, 44–45; `02_Bieu_dien_bai_toan_tim_kiem.pdf` tr.5, 23, 29.
