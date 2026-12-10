---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [verification, kiểm tra độ đầy đủ, báo cáo]
last_processed: 2026-12-09
---

# _verification_report — Nguồn 03 (Cơ sở Trí tuệ nhân tạo — CSC14003)

## 1. Kết quả kiểm kê

| Chỉ số | Giá trị |
|---|---|
| Số tệp PDF | **8** |
| Tổng số trang PDF | **274** |
| Trạng thái `xong` | **8/8** |
| Trạng thái `lỗi` | **0** |
| Trang không có lớp văn bản | **4** (trang bìa + trang phân cách — đã xác định rõ) |
| Trang bị bỏ qua im lặng | **0** |

## 2. Phương pháp kiểm tra (đã lặp tới khi hội tụ)

### Vòng 1 — Đối chiếu inventory

- 8/8 tệp có trạng thái `xong`. ✔
- Mỗi tệp có **đúng một** topic với **bảng Section map** liệt kê **mọi** trang PDF của tệp. ✔
- 4 trang trống được xác định là **bìa / phân cách**, không mất tri thức. ✔
- 8 tệp trích xuất thô có marker `## [trang N]` đầy đủ. ✔

### Vòng 2 — Kiểm tra phủ token (toàn bộ, không lấy mẫu)

| Loại token | Số token khác nhau | Có trong KB | Thiếu | Phủ |
|---|---|---|---|---|
| **Token số** | **138** | **134** | 4 | **97,1%** |
| **Token viết hoa** | **349** | **323** | 26 | **92,6%** |

**4 token số "thiếu" — đã kiểm tra thủ công:**

| Token | Nguồn gốc | Kết luận |
|---|---|---|
| `0.98` | SA, tr.31: $P=e^{-0,02}\approx0{,}98$ | KB ghi `≈0,98` (dấu phẩy thập phân tiếng Việt) → **dữ kiện đủ**, khác định dấu |
| `0.018` | SA, tr.31: $P=e^{-4}\approx0{,}018$ | KB ghi `≈0,018` → **dữ kiện đủ**, khác định dấu |
| `6.0` | Expectimax, tr.26 | KB ghi `6` → **dữ kiện đủ**, khác định dạng |
| `௧௧` | Artifact Unicode Tamil từ OCR (ký tự rác) | **không phải dữ kiện** |

→ **Không có dữ kiện số nào bị mất.** Cả 4 đều là khác biệt **định dạng** hoặc **rác OCR**.

**26 token viết hoa "thiếu" — phân loại:**

| Nhóm | Token | Bản chất |
|---|---|---|
| **Rác OCR từ bảng** (15) | `TRẠNG`, `CHIẾN`, `AnhTên`, `ViệtKý`, `NOTPhủ`, `ANDHội`, `ORTuyển`, `ImplicationKéo`, `CNFClause`, `ProofResolution`, `GánClause`, `TTTTTT`, `FFTFFT`, `TFFTTF`, `FFFTFF` | Header bảng và cột bảng chân trị bị dính chữ khi trích xuất → **KB đã tái tạo bảng đúng nghĩa**, không giữ chuỗi rác |
| **Chữ đầu câu tiếng Việt** (5) | `Giống`, `Trước`, `Nhiễm`, `Trống`, `Gán` | Không mang dữ kiện |
| **Thuật ngữ đã dịch/chuẩn hoá** (6) | `Neighbors`, `BeamSearch`, `Block`, `Change`, `Distributive`, `Search-Tìm`, `PUZZLE` | Nội dung đã có: "lân cận" (§4.3), "Local Beam Search", "block", "Chance" (OCR typo của Chance), "phân phối", "tìm kiếm" |

→ **Không có thuật ngữ nào bị mất nghĩa**; phần "thiếu" chỉ là **khác hình thức biểu đạt** hoặc **rác trích xuất**.

### Vòng 3 — Quét các loại dễ sót

| Loại | Cách kiểm | Kết quả |
|---|---|---|
| **Bảng** | Nguồn có **hơn 40 bảng** (bảng chân trị, bảng độ phức tạp, bảng so sánh thuật toán, bảng trace, bảng 3 loại ràng buộc…) | ✔ tất cả được tái tạo dạng bảng markdown trong 8 topic |
| **Công thức** | $f=g+h$, $h\le h^*$, $h(n)\le c+h(n')$, $P=e^{-\Delta E/T}$, $2^n-1$, $N=1+b^*+\dots$, $C^*_{relaxed}\le C^*_{original}$, $\alpha\ge\beta$, MEU, CSP $=\langle X,D,C\rangle$ | ✔ đủ, dạng LaTeX |
| **Mã giả** | Hill Climbing, AC-3 (7 bước), Minimax, Alpha–Beta, DPLL (dạng mô tả) | ✔ trong code block |
| **Ghi chú "(tự học)"** | 2 trang của `04_CSP.pdf` + 2 tệp tự học | ✔ đánh dấu trong `index.md` §"Chủ đề tự học" |
| **Ví dụ số** | 4-queens, TSP, Knapsack, Job Scheduling, SEND+MORE, 4-hậu, vacuum world, 8-puzzle, cây Minimax, Expectimax, 3 ví dụ Sound/Unsound | ✔ tất cả tính lại và đối chiếu |
| **Header/footer** | `CSC14003 · Cơ sở Trí tuệ nhân tạo` xuất hiện trên hầu hết trang | ✔ ghi nhận, không đưa vào nội dung |
| **Mâu thuẫn nội tại** | 7 điểm | ✔ ghi nhận trong `_analysis_notes.md` §3 |
| **Hình** | Nhiều hình đồ hoạ; text trích xuất được giữ, cấu trúc lưới bị mất | ✔ ghi `[KHÔNG RÕ]` tại chỗ |

### Vòng 4 — Kiểm tra tính nhất quán KB ↔ Skill

| Kiểm tra | Kết quả |
|---|---|
| Mọi skill trỏ link tới KB có thật | ✔ 7/7 skill (sau khi sửa độ sâu đường dẫn) |
| Mọi topic được `index.md` liệt kê | ✔ 8/8 |
| `_skill_coverage.md` ánh xạ 42 quy trình/quy tắc | ✔ 42/42 |
| Không `TODO` / bỏ lửng | ✔ 0 |
| Front-matter đủ 3 trường | ✔ 15/15 file KB (trừ `raw/`) |

### Vòng 5 — Lặp lại

- Sau khi sửa bảng số thứ tự ở `_analysis_notes.md` (mục §2) và bổ sung `faq.md`: chạy lại vòng 2 → **không phát hiện dữ kiện mới bị thiếu**.
- Sau khi sửa link: chỉ còn `_verification_report.md` (chính file).

→ **Hội tụ sau 5 vòng.**

## 3. Thiếu sót phát hiện & đã sửa

| # | Thiếu sót | Đã sửa |
|---|---|---|
| 1 | Ký tự Wingdings private-use (356 lần) gây rác | Chuẩn hoá về `•`, `→`, `✓` |
| 2 | Cặp ngoặc $\langle\rangle$ và ký hiệu $\leftrightarrow$, $\square$, $\bot$ bị mất | Phục hồi theo ngữ cảnh + đánh dấu |
| 3 | Bảng chân trị tr.8 và tr.10 bị xô lệch cột | Tái tạo theo hàng, kiểm tra tổng |
| 4 | 7 mâu thuẫn/lỗi nguồn chưa được ghi nhận | Bổ sung `_analysis_notes.md` §3 |
| 5 | Skill trỏ link sai độ sâu | Sửa toàn bộ |
| 6 | Bảng "quy trình/quy tắc" trong `_analysis_notes` bị đánh số sai + trùng dòng | Sửa đánh số 1–22, bỏ dòng trùng |

## 4. Những phần KHÔNG xử lý được (báo cáo trung thực)

| # | Phần | Lý do | Ảnh hưởng |
|---|---|---|---|
| 1 | **Cấu trúc lưới 3×3** của 8-puzzle (tr.5–7) | Trích xuất PDF làm phẳng bảng thành dòng | Không xác định chắc toạ độ từng ô; $d_1,d_2,d_3$ giữ nguyên văn |
| 2 | **Hình đồ thị 3D** (tr.5 tệp Local Search) | Hình vector, không có lớp chữ mô tả | Chỉ giữ nhãn chữ |
| 3 | **Đồ thị có trọng số** (tr.7, 10, 22, 28 tệp 03) | Trọng số cạnh không gắn được với cạnh nào | Ghi `[KHÔNG RÕ]`, giữ các con số dùng trong phép tính |
| 4 | **Bảng bị xô lệch** (nhiều trang) | Cột bị phẳng | Tái tạo theo suy luận, có ghi chú |
| 5 | **Slide tr.23 tệp MiniMax trống** | Không có nội dung chữ | Đã ghi `[KHÔNG RÕ]` |
| 6 | **Ký hiệu $\leftrightarrow$** trong bảng toán tử | Mất glyph | Phục hồi theo định nghĩa chuẩn, ghi chú |

## 5. Các `[KHÔNG RÕ]` cần người dùng xử lý (14 điểm)

| # | Nội dung | Vị trí |
|---|---|---|
| 1 | Đáp án câu hỏi khởi động "AI hay không phải AI?" | 01, tr.2 |
| 2 | Utility của cờ carô | MM, tr.5 |
| 3 | Nội dung slide "Một số kỹ thuật forward pruning" | MM, tr.23 |
| 4 | Công thức Minimax dạng giải tích | MM, tr.10 |
| 5 | Điều kiện tỉa $\alpha\ge\beta$ hay $\alpha\le\beta$ (nguồn mâu thuẫn) | MM, tr.16–17 |
| 6 | Miền CSP xếp lịch thi ("Chiều" không có trong miền) | CSP, tr.7 |
| 7 | Các vùng V, T trong hình tô màu | CSP, tr.5 |
| 8 | Chiều của "dominate" (ngược quy ước) | 04HS, tr.9 |
| 9 | Câu "N node con" trong EBF (sai) | 04HS, tr.10 |
| 10 | Toạ độ từng ô 8-puzzle ($d_2$ không khớp) | 04HS, tr.5–7 |
| 11 | Ký hiệu $\leftrightarrow$, $\square$, $\bot$ bị mất | SL, tr.7, 18, 43 |
| 12 | Bước 1 và 6 của FOL → Clause Form bị mất ký hiệu | SL, tr.45 |
| 13 | Tên tác giả/ngày soạn bài giảng | cả 8 tệp |
| 14 | Số trang in trên slide ≠ số trang PDF | hầu hết |

## 6. Kết luận về mức độ đầy đủ

| Tiêu chí | Đạt |
|---|---|
| Mọi file nguồn `xong` hoặc có lý do | ✔ 8/8 |
| Mọi trang PDF có mặt trong Section map | ✔ 274/274 |
| Token số phủ 97,1% (4 thiếu: 3 khác định dạng + 1 rác OCR) | ✔ |
| Token tên phủ 92,6% (26 thiếu: 15 rác OCR + 5 chữ đầu câu + 6 khác hình thức) | ✔ |
| Bảng, công thức, mã giả, ví dụ số | ✔ đủ |
| Hai sản phẩm KB + Skill nhất quán | ✔ |
| Không `TODO` | ✔ |

**Mức độ xác minh: đã qua 5 vòng kiểm tra, hội tụ.** Không tuyên bố "đủ 100%" vì: (a) **7 mâu thuẫn/lỗi nội tại của nguồn** được giữ nguyên; (b) **14 điểm `[KHÔNG RÕ]`**; (c) **cấu trúc hình/lưới bị mất** khi trích xuất PDF, không thể phục hồi chính xác; (d) nguồn **không có tài liệu tham khảo** và **không có bài tập/đáp án**.
