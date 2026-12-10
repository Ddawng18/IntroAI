---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [analysis, phân tích, mâu thuẫn, trùng lặp, điểm mờ, năng lực]
last_processed: 2026-12-09
---

# Analysis Notes — Cơ sở Trí tuệ nhân tạo (CSC14003)

## 1. Cấu trúc tri thức của nguồn

Nguồn gồm **8 tệp PDF / 274 trang**, tổ chức thành **5 chương** nhưng **đánh số tệp không tuần tự**:

```text
Chương 1 — Tổng quan AI                    → 01_Tong_quan_AI.pdf (29 tr)
Chương 2 — Biểu diễn bài toán tìm kiếm     → 02_Bieu_dien_bai_toan_tim_kiem.pdf (31 tr)
Chương 3 — Tìm kiếm toàn cục + cục bộ      → 03_Chien_luoc_tim_kiem_toan_cuc.pdf (45 tr)
                                            03_Local_Search_TV.pdf (51 tr)
Chương 4 — CSP + Heuristic + Minimax       → 04_CSP.pdf (25 tr)
                                            04_HeuristicFunction.pdf (17 tr)
                                            04_MiniMax-Alpha-Beta.pdf (29 tr)
Chương 5 — Logic và suy luận               → 05_Suy_luan_chac_chan.pdf (47 tr)
```

**Phụ thuộc giữa các phần:**

```text
01 (tác tử, PEAS, môi trường)
  └─▶ 02 (mô hình hoá bài toán tìm kiếm: 6 thành phần)
        ├─▶ 03 (BFS/DFS/UCS/IDS → Greedy/A*/Weighted A*)
        ├─▶ 04HS (heuristic: admissible, consistent, PDB)  ← làm sâu 03
        ├─▶ LS (local search: HC/RR/SA/GA/Local Beam)      ← nhánh song song
        ├─▶ CSP (biến/miền/ràng buộc, AC-3, MRV/LCV, MAC)
        └─▶ MM (Minimax/Alpha-Beta/Expectimax)             ← dùng EVAL ~ heuristic
05 (logic: KB, entailment, resolution, DPLL, FOL)          ← độc lập, nhưng DPLL liên hệ SAT
```

## 2. Quy trình / quy tắc được nêu (liệt kê đầy đủ)

| # | Loại | Nội dung | Tệp, trang | Topic |
|---|---|---|---|---|
| 1 | Quy trình | 4 giai đoạn giải quyết bài toán | 02, tr.3 | 02 |
| 2 | Quy trình | 5 bước phương pháp chung local search | LS, tr.7 | 04 |
| 3 | Quy trình | 4 bước Hill Climbing | LS, tr.10 | 04 |
| 4 | Quy trình | 5 bước Random Restart | LS, tr.21 | 04 |
| 5 | Quy trình | 5 bước Simulated Annealing | LS, tr.27 | 04 |
| 6 | Quy trình | 5 bước GA | LS, tr.34–35 | 04 |
| 7 | Quy trình | 4 bước Local Beam | LS, tr.43 | 04 |
| 8 | Quy trình | 6 bước Backtracking CSP | CSP, tr.11 | 05 |
| 9 | Quy trình | 7 bước AC-3 | CSP, tr.17 | 05 |
| 10 | Quy trình | 3 bước Forward Chaining | SL, tr.25 | 08 |
| 11 | Quy trình | 3 bước Backward Chaining | SL, tr.29 | 08 |
| 12 | Quy trình | 4 bước chuyển CNF | SL, tr.33 | 08 |
| 13 | Quy trình | 3 bước chứng minh bằng Resolution | SL, tr.36 | 08 |
| 14 | Quy trình | 7 bước FOL → Clause Form | SL, tr.45 | 08 |
| 15 | Quy tắc | 5 quy tắc suy diễn (MP, MT, AND-Intro, AND-Elim, Resolution) | SL, tr.21 | 08 |
| 16 | Quy tắc | 6 luật tương đương logic | SL, tr.9 | 08 |
| 17 | Quy tắc | 3 loại Horn Clause | SL, tr.22 | 08 |
| 18 | Công thức | $f=g+h$; $h\le h^*$; $h(n)\le c+h(n')$ | 03, 04HS | 03, 06 |
| 19 | Công thức | $P=e^{-\Delta E/T}$ (Metropolis) | LS, tr.28 | 04 |
| 20 | Công thức | $2^n-1$ (Hà Nội) | 02, tr.19 | 02 |
| 21 | Công thức | $N=1+b^*+\dots+b^{*d}$ (EBF) | 04HS, tr.10 | 06 |
| 22 | Ngưỡng | $\alpha \ge \beta$ → tỉa | MM, tr.16 | 07 |

## 3. Mâu thuẫn phát hiện trong nguồn

### M1. Alpha–Beta: điều kiện tỉa mâu thuẫn giữa hai trang

| Vị trí | Nội dung |
|---|---|
| `04_MiniMax-Alpha-Beta.pdf` tr.16 | "Nếu **$\alpha \ge \beta$**, nhánh con còn lại không làm thay đổi quyết định của tổ tiên nữa → điều kiện tỉa (pruning)" |
| `04_MiniMax-Alpha-Beta.pdf` tr.17 | "→ nếu **$\alpha \le \beta$** → có thể tỉa" |

**Đánh giá:** hai phát biểu **ngược nhau**. Điều kiện chuẩn trong tài liệu AI là $\alpha \ge \beta$.

**Xử lý:** KB ghi cả hai, nêu rõ trang 16 dùng $\ge$ và trang 17 dùng $\le$, và khuyến nghị dùng $\alpha \ge \beta$.

### M2. "Dominate" dùng chiều ngược quy ước

| Vị trí | Nội dung |
|---|---|
| `04_HeuristicFunction.pdf` tr.9 | "ta nói **$h_1$ dominate $h_2$** nếu với mọi trạng thái $n$ thì $\mathbf{h_1(n) \le h_2(n) \le h^*(n)}$" |

**Đánh giá:** theo quy ước phổ biến (AIMA), "$h_2$ dominates $h_1$" khi $h_2 \ge h_1$ (heuristic **lớn hơn** dominate heuristic nhỏ hơn vì cho nhiều thông tin hơn). Slide dùng **chiều ngược**. Chính slide cũng nói "Heuristic **càng lớn càng tốt**" ở dòng dưới — **nội bộ trang 9 không nhất quán**.

**Xử lý:** KB giữ **nguyên văn** định nghĩa và cảnh báo rõ.

### M3. Bài xếp lịch thi: miền không chứa giá trị dùng trong nghiệm

| Vị trí | Nội dung |
|---|---|
| `04_CSP.pdf` tr.7 | Miền: $D_{AI} = D_{DB} = D_{Programming} = \{$**Sáng, Trưa, Tối**$\}$ |
| cùng trang | Ràng buộc 3: "$AI \in \{$**Sáng, Chiều**$\}$" |
| cùng trang | Nghiệm: "$AI = Sáng, DB = $**Chiều**$, Programming = Tối$" |

**Đánh giá:** "**Chiều**" **không nằm trong miền** đã khai báo. Có thể là lỗi soạn slide (miền nên là {Sáng, Chiều, Tối}).

**Xử lý:** KB ghi nguyên văn và đánh dấu `[KHÔNG RÕ]`.

### M4. EBF: "N node con" thay vì "b* node con"

| Vị trí | Nội dung |
|---|---|
| `04_HeuristicFunction.pdf` tr.10 | "thuật toán hoạt động tương đương với việc tìm kiếm trên một cây đều mà **mỗi node có trung bình khoảng $N$ node con**" |

**Đánh giá:** theo công thức $N = 1+b^*+\dots+b^{*d}$ thì $b^*$ mới là số con trung bình, $N$ là **tổng số node**. Câu này **sai**.

**Xử lý:** KB nêu rõ lỗi và giá trị đúng.

### M5. Số bước "chuyển CNF" ghi 4 nhưng Bước 1 gộp 2 phép; số bước FOL ghi 6 nhưng liệt kê 7

| Vị trí | Nội dung |
|---|---|
| `05_Suy_luan_chac_chan.pdf` tr.33 | "Bước 1: Khử các phép kéo theo $\to$ **và tương đương**" (gộp 2 phép) |
| `05_Suy_luan_chac_chan.pdf` tr.45 | "gồm các bước" nhưng có **7 gạch đầu dòng** |

**Xử lý:** KB ghi đúng số gạch đầu dòng thực tế.

### M6. OCR lỗi tên/ngôn ngữ ngữ trong tệp 01

| Vị trí | Nguyên văn | Ghi chú |
|---|---|---|
| tr.6 | "**Tuy duy** như con người" | đúng là "**Tư duy**" |
| tr.25 | "**LIPS**" (1958) | gần như chắc chắn là "**LISP**" |
| tr.26 | "**Alacrious Inc**" | có thể là "Alacrity Inc." |
| tr.25 | "chương trình chơi **cờ caro**" (1952, Arthur Samuel) | tài liệu quốc tế gọi là **checkers** |

**Xử lý:** KB giữ nguyên văn + ghi chú tại chỗ.

### M7. Bài toán tô màu: hình có V, T nhưng mô hình chỉ 4 biến

| Vị trí | Nội dung |
|---|---|
| `04_CSP.pdf` tr.5 | Hình vẽ có nhãn **WA, NT, SA, Q, V, T**; văn bản chỉ mô hình hoá **4 vùng WA, NT, SA, Q** |

**Xử lý:** KB ghi nhận, đánh dấu `[KHÔNG RÕ]`.

## 4. Thông tin trùng lặp (đã condense)

| Nội dung | Xuất hiện ở | Xử lý |
|---|---|---|
| Admissible/consistent | 03 tr.34–38 **và** 04HS tr.4 | 03 trình bày trong ngữ cảnh A\*; 04HS định nghĩa hình thức + dominance. KB giữ **cả hai**, topic 06 trỏ về topic 03 |
| Manhattan distance | 03 tr.38–39 **và** 04HS tr.7 | 03 nêu ví dụ ngắn; 04HS trình bày công thức tổng quát. KB giữ cả hai |
| Thuật toán A\* | 03 tr.30–43 | chỉ một nơi |
| Bảng chân trị | 01 không có; 05 tr.8 **và** tr.10 | tr.8 là bảng toán tử; tr.10 là ví dụ áp dụng. Không trùng |
| Tác tử, PEAS | 01 tr.11–19 | chỉ một nơi |
| DPLL, CDCL | 05 tr.39–41 | chỉ một nơi |
| Cây Minimax | 04MM tr.9 và tr.11 | tr.9 là ví dụ số; tr.11 là cây đầy đủ. Bổ sung, không trùng |

## 5. Điểm `[KHÔNG RÕ]` (cần người dùng xử lý thủ công)

| # | Điểm mờ | Tệp, trang | Lý do |
|---|---|---|---|
| 1 | Đáp án câu hỏi khởi động "AI hay không phải AI?" | 01, tr.2 | slide không nêu |
| 2 | Giá trị/công thức Utility của cờ carô | MM, tr.5 | slide để trống |
| 3 | Nội dung slide "Một số kỹ thuật forward pruning" | MM, tr.23 | slide chỉ có tiêu đề, không có chữ |
| 4 | Công thức Minimax dạng giải tích | MM, tr.10 | bản trích xuất mất công thức |
| 5 | Điều kiện tỉa $\alpha\ge\beta$ hay $\alpha\le\beta$ | MM, tr.16–17 | nguồn tự mâu thuẫn |
| 6 | Miền CSP xếp lịch thi ("Chiều" không có trong miền) | CSP, tr.7 | nguồn mâu thuẫn |
| 7 | Các vùng V, T trong hình tô màu | CSP, tr.5 | hình có nhưng văn bản không mô hình hoá |
| 8 | Chiều "dominate" | 04HS, tr.9 | ngược quy ước |
| 9 | Câu "N node con" trong EBF | 04HS, tr.10 | sai, phải là $b^*$ |
| 10 | Toạ độ từng ô 8-puzzle ($d_2=1$ không khớp) | 04HS, tr.5–7 | mất cấu trúc lưới khi trích xuất |
| 11 | Ký hiệu $\leftrightarrow$, $\square$, $\bot$ bị mất | SL, tr.7, 18, 43 | lớp văn bản không có glyph |
| 12 | Bước 1 và 6 của FOL → Clause Form bị mất ký hiệu | SL, tr.45 | trích xuất |
| 13 | Tên tác giả/ngày soạn bài giảng | cả 8 tệp | không có metadata |
| 14 | Số trang in trên slide ≠ số trang PDF | hầu hết | nguồn in số nội bộ khác |

## 6. Năng lực mà AI agent có thể rút ra

| # | Năng lực | Căn cứ | Skill |
|---|---|---|---|
| 1 | Phân tích một hệ thống AI theo PEAS + phân loại môi trường | 01 tr.13–21 | `phan-tich-tac-tu-va-peas` |
| 2 | Mô hình hoá bài toán thành không gian trạng thái + chọn chiến lược tìm kiếm | 02, 03 | `chon-chien-luoc-tim-kiem` |
| 3 | Chọn và tinh chỉnh thuật toán tìm kiếm cục bộ | LS | `chon-thuat-toan-tim-kiem-cuc-bo` |
| 4 | Mô hình hoá và giải CSP, chọn kỹ thuật lan truyền | CSP | `giai-bai-toan-csp` |
| 5 | Thiết kế và đánh giá hàm heuristic | 04HS, 03 | `thiet-ke-ham-heuristic` |
| 6 | Cài đặt Minimax + Alpha–Beta cho trò chơi | MM | `cai-dat-minimax-alpha-beta` |
| 7 | Chuyển tri thức sang logic, chứng minh bằng resolution / chaining | SL | `bieu-dien-va-chung-minh-logic` |

## 7. Quan sát về chất lượng nguồn

| Tiêu chí | Đánh giá |
|---|---|
| Tính đầy đủ kỹ thuật | **Cao** cho mức nhập môn: đủ để cài đặt, đủ để làm bài tập |
| Tính chính xác | **Trung bình–cao**: 7 điểm mâu thuẫn/lỗi nhỏ (xem §3) nhưng không có lỗi nghiêm trọng về thuật toán |
| Trích dẫn | **Thấp**: không có danh mục tài liệu tham khảo; chỉ dựa vào sách giáo khoa ngầm (AIMA) |
| Tính cập nhật | Tới **2022** (ChatGPT) ở phần lịch sử |
| Định dạng | PDF slide, nhiều hình; trích xuất mất cấu trúc hình và một số ký hiệu toán |

## 8. Ghi chú kỹ thuật trích xuất

| Vấn đề | Cách xử lý |
|---|---|
| Ký tự Wingdings private-use (6 mã) | Chuẩn hoá thành `•`, `→`, `✓`; ghi nhận số lần |
| Mất cặp ngoặc $\langle\rangle$ | Phục hồi theo ngữ cảnh, đánh dấu |
| Mất cấu trúc bảng (nhiều bảng bị phẳng thành dòng) | Tái tạo bảng theo hàng, kiểm tra tổng số dòng |
| Mất cấu trúc lưới (8-puzzle, cờ) | Ghi `[KHÔNG RÕ]`, giữ con số |
| Nhiều trang có header/footer lặp | Giữ, không ảnh hưởng nội dung |
| Chỉ số dưới Unicode phẳng ($X_1$ thay $X_i$) | Giữ nguyên; không tự sửa số |
