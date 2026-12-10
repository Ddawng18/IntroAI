---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [skill coverage, ma trận ánh xạ, chứng minh không bỏ sót]
last_processed: 2026-12-09
---

# Skill Coverage — ánh xạ nguồn 03 → skill

## 1. Ma trận phủ theo chương

| Chương / tệp | Nội dung | Skill phủ | Topic |
|---|---|---|---|
| 01 — Tổng quan AI | Định nghĩa, 4 cách tiếp cận, Turing test | (kiến thức nền — không cần skill) | 01 |
| 01 — Tác tử, PEAS, môi trường | P/E/A/S, 4 chiều môi trường | **1. phan-tich-tac-tu-va-peas** | 01 |
| 01 — Lịch sử, nền tảng, lợi ích/thách thức | Timeline, 6 ngành, 5+5 | (kiến thức nền) | 01 |
| 02 — Biểu diễn bài toán | 6 thành phần, state graph vs tree, frontier | tiền đề của **2. chon-chien-luoc-tim-kiem** | 02 |
| 03 — Tìm kiếm không thông tin | BFS, UCS, DFS, DLS, IDS, Bidirectional | **2. chon-chien-luoc-tim-kiem** | 03 |
| 03 — Tìm kiếm có thông tin | Greedy, A\*, Weighted A\*, admissible, consistent | **2** + **5. thiet-ke-ham-heuristic** | 03, 06 |
| 03LS — Local search | HC, RR, SA, GA, Local Beam | **3. chon-thuat-toan-tim-kiem-cuc-bo** | 04 |
| 04 — CSP | Mô hình, AC-3, MRV/degree/LCV, FC/MAC, min-conflicts | **4. giai-bai-toan-csp** | 05 |
| 04HS — Heuristic | $h_1$/$h_2$, dominance, EBF, relaxed, PDB, learned | **5. thiet-ke-ham-heuristic** | 06 |
| 04MM — Trò chơi | Minimax, Alpha–Beta, horizon, Expectimax | **6. cai-dat-minimax-alpha-beta** | 07 |
| 05 — Logic | KB, entailment, soundness, CNF, resolution, chaining, DPLL, FOL | **7. bieu-dien-va-chung-minh-logic** | 08 |

## 2. Ma trận phủ theo quy trình / quy tắc

| # | Quy trình/quy tắc trong nguồn | Tệp, trang | Skill | Bước trong skill |
|---|---|---|---|---|
| 1 | 4 giai đoạn giải quyết bài toán | 02, tr.3 | 2 | Bước 1 |
| 2 | 6 thành phần bài toán tìm kiếm | 02, tr.5 | 2 | Bước 1 |
| 3 | Bảng chọn thuật toán theo tình huống | 03, tr.44 | 2 | Bước 3 |
| 4 | Goal test lúc pop cho UCS/A\* | 03, tr.9, 12 | 2 | Bước 4 |
| 5 | Kiểm admissible | 03, tr.34; 04HS, tr.4 | 5 | Bước 3 |
| 6 | Kiểm consistent | 03, tr.36–37 | 5 | Bước 4 |
| 7 | Thiết kế heuristic từ nới lỏng | 04HS, tr.11–12 | 5 | Bước 2 |
| 8 | So sánh bằng dominance | 04HS, tr.9 | 5 | Bước 5 |
| 9 | Đo bằng EBF | 04HS, tr.10 | 5 | Bước 6 |
| 10 | 5 bước phương pháp chung local search | 03LS, tr.7 | 3 | Bước 1–2 |
| 11 | 4 bước Hill Climbing | 03LS, tr.10 | 3 | Bước 2, 4 |
| 12 | Tiêu chuẩn Metropolis | 03LS, tr.28 | 3 | Bước 2, 3 |
| 13 | Lịch nhiệt $T\leftarrow\alpha T$ | 03LS, tr.27 | 3 | Bước 3 |
| 14 | 5 bước GA | 03LS, tr.34–35 | 3 | Bước 2, 3 |
| 15 | 4 bước Local Beam | 03LS, tr.43 | 3 | Bước 2, 3 |
| 16 | Chẩn đoán 3 kiểu mắc kẹt | 03LS, tr.17 | 3 | Bước 4 |
| 17 | 6 bước backtracking CSP | 04CSP, tr.11 | 4 | Bước 5 |
| 18 | 7 bước AC-3 | 04CSP, tr.17 | 4 | Bước 4 |
| 19 | Node consistency | 04CSP, tr.15 | 4 | Bước 2 |
| 20 | MRV / degree / LCV | 04CSP, tr.19–21 | 4 | Bước 5 |
| 21 | Forward Checking | 04CSP, tr.22 | 4 | Bước 3 |
| 22 | MAC | 04CSP, tr.23 | 4 | Bước 3 |
| 23 | Min-conflicts | 04CSP, tr.24 | 4 | Bước 6 |
| 24 | Cấu trúc đồ thị CSP (cycle cutset) | 04CSP, tr.25 | 4 | Bước 7 |
| 25 | 5 giả định Minimax | 04MM, tr.12 | 6 | Bước 1 |
| 26 | Công thức Minimax đệ quy | 04MM, tr.10 | 6 | Bước 3 |
| 27 | Alpha–Beta + 2 loại cutoff | 04MM, tr.15–17 | 6 | Bước 4 |
| 28 | Move ordering (6 loại) | 04MM, tr.18 | 6 | Bước 6 |
| 29 | Quiescence / singular extension / forward pruning | 04MM, tr.21–22 | 6 | Bước 7 |
| 30 | Expectimax | 04MM, tr.25 | 6 | Bước 8 |
| 31 | 3 phương pháp kiểm tra hợp lệ | 05, tr.16–17 | 7 | Bước 3 |
| 32 | 3 bước Forward Chaining | 05, tr.25 | 7 | Bước 4b |
| 33 | 3 bước Backward Chaining | 05, tr.29 | 7 | Bước 4c |
| 34 | 4 bước chuyển CNF | 05, tr.33 | 7 | Bước 4d |
| 35 | 3 bước chứng minh Resolution | 05, tr.36 | 7 | Bước 4d |
| 36 | 7 bước FOL → Clause Form | 05, tr.45 | 7 | Bước 6 |
| 37 | Soundness (2 điều kiện) | 05, tr.12 | 7 | Bước 5 |
| 38 | 3 loại Horn Clause | 05, tr.22 | 7 | Bước 1 |
| 39 | PEAS | 01, tr.18 | 1 | Bước 1–4 |
| 40 | 4 chiều môi trường | 01, tr.20 | 1 | Bước 5 |
| 41 | Suy ra yêu cầu tác tử từ môi trường | 01, tr.21 | 1 | Bước 7 |
| 42 | 5 luật suy diễn (MP, MT, AND-Intro, AND-Elim, Resolution) | 05, tr.21 | 7 | Bước 3–4 |

**Tổng: 42/42 quy trình/quy tắc đều được ánh xạ.**

## 3. Nội dung kiến thức KHÔNG cần skill (hợp lý)

| Nội dung | Lý do |
|---|---|
| Định nghĩa trí tuệ/AI, Turing test | kiến thức nền, không phải hành động |
| 4 cách tiếp cận AI | kiến thức nền |
| Lịch sử AI 1943–2022 | dữ kiện |
| 6 nền tảng liên ngành | dữ kiện |
| Lợi ích/thách thức AI | dữ kiện |
| Các khái niệm logic (tautology, satisfiable…) | kiến thức nền; skill 7 dùng đến |
| CDCL | nguồn chỉ mô tả khái niệm, không đủ để cài đặt |
| DPLL | nguồn mô tả 3 thành phần nhưng không có mã giả đầy đủ `[KHÔNG RÕ]` |

## 4. Kiểm tra ngược: phần nào của skill không có trong nguồn?

| Skill | Phần "đề xuất của người biên soạn" | Đánh dấu? |
|---|---|---|
| 1. phan-tich-tac-tu-va-peas | bảng ánh xạ môi trường → yêu cầu tác tử (Bước 7) | ✔ ghi rõ "suy luận của người biên soạn" |
| 2. chon-chien-luoc-tim-kiem | bảng 4 câu quyết định (Bước 2), khuôn 5 trường | ✔ ghi rõ nguồn gốc bảng Bước 3 |
| 3. chon-thuat-toan-tim-kiem-cuc-bo | giá trị khởi đầu tham số, kế hoạch đánh giá | ✔ |
| 4. giai-bai-toan-csp | ví dụ xếp 4 môn (minh hoạ) | ✔ ghi `[KHÔNG RÕ: nguồn không cho ví dụ này]` |
| 5. thiet-ke-ham-heuristic | khuôn 8 trường báo cáo | ✔ |
| 6. cai-dat-minimax-alpha-beta | mã giả Alpha–Beta (dạng cài đặt), quy tắc chọn giả định | ✔ ghi "dạng cài đặt" |
| 7. bieu-dien-va-chung-minh-logic | khuôn 7 trường kết quả | ✔ |

## 5. Kết luận

- **42/42** quy trình/quy tắc trong nguồn được ánh xạ tới skill (có bước cụ thể).
- **7/7** skill có căn cứ trực tiếp trong nguồn; phần mở rộng đều được đánh dấu.
- Không có kỹ năng nào của nguồn bị bỏ sót.
- **Hai điểm nguồn mâu thuẫn** (dominate ở 04HS tr.9; alpha–beta ở 04MM tr.16–17) **đã được skill xử lý** bằng cách nêu rõ cách dùng đúng.
