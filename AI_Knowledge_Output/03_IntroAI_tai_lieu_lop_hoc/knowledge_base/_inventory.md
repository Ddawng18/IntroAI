---
source: C:\Users\LENOVO\Desktop\Để extract\IntroAI(tài liệu lớp học) (8 tệp PDF)
topics: [inventory, kiểm kê nguồn, trạng thái xử lý]
last_processed: 2026-12-09
---

# _inventory — Kiểm kê nguồn 03

**Đường dẫn gốc (nguyên văn):**
`C:\Users\LENOVO\Desktop\Để extract\IntroAI(tài liệu lớp học)`

**Tổng số:** 8 tệp PDF / 0 thư mục con / **274 trang PDF** / **102.661 ký tự** văn bản trích xuất được.
**Tổng dung lượng:** 5.762.725 byte (5,50 MB).
**Ngôn ngữ nguồn:** **tiếng Việt** (thuật ngữ chuyên ngành giữ tiếng Anh).
**Định danh môn học:** `CSC14003 · Cơ sở Trí tuệ nhân tạo` (xuất hiện trên hầu hết trang bìa).
**Tác giả / ngày:** không nêu trong tệp `[KHÔNG RÕ: tệp không có metadata tác giả/ngày]`.

## 1. Bảng kiểm kê đầy đủ

| # | Tệp | Byte | Số trang | Ký tự trích xuất | Trạng thái | Ghi chú xử lý |
|---|---|---|---|---|---|---|
| 1 | `01_Tong_quan_AI.pdf` | 758.912 | **29** | 10.595 | xong | → `raw/pdf/01_tong_quan_ai.md`; topic `01_tong-quan-ai.md` |
| 2 | `02_Bieu_dien_bai_toan_tim_kiem.pdf` | 485.206 | **31** | 9.467 | xong | → `raw/pdf/02_bieu_dien_bai_toan_tim_kiem.md`; topic `02_bieu-dien-bai-toan-tim-kiem.md` |
| 3 | `03_Chien_luoc_tim_kiem_toan_cuc.pdf` | 649.501 | **45** | 13.590 | xong | → `raw/pdf/03_chien_luoc_tim_kiem_toan_cuc.md`; topic `03_chien-luoc-tim-kiem-toan-cuc.md` |
| 4 | `03_Local_Search_TV.pdf` | 906.960 | **51** | 22.756 | xong | → `raw/pdf/03_local_search_tv.md`; topic `04_tim-kiem-cuc-bo.md` |
| 5 | `04_CSP.pdf` | 573.158 | **25** | 8.402 | xong | → `raw/pdf/04_csp.md`; topic `05_csp.md` |
| 6 | `04_HeuristicFunction.pdf` | 695.972 | **17** | 6.419 | xong | → `raw/pdf/04_heuristicfunction.md`; topic `06_ham-heuristic.md` |
| 7 | `04_MiniMax-Alpha-Beta.pdf` | 834.611 | **29** | 9.891 | xong | → `raw/pdf/04_minimax_alpha_beta.md`; topic `07_minimax-alpha-beta.md` |
| 8 | `05_Suy_luan_chac_chan.pdf` | 858.405 | **47** | 21.541 | xong | → `raw/pdf/05_suy_luan_chac_chan.md`; topic `08_suy-luan-chac-chan.md` |
| | **Tổng** | **5.762.725** | **274** | **102.661** | **8/8 xong** | |

## 2. Chất lượng lớp văn bản (text layer)

| Tệp | Số trang gần như trống | Trang |
|---|---|---|
| `01_Tong_quan_AI.pdf` | 0 | — |
| `02_Bieu_dien_bai_toan_tim_kiem.pdf` | 0 | — |
| `03_Chien_luoc_tim_kiem_toan_cuc.pdf` | 0 | — |
| `03_Local_Search_TV.pdf` | **1** | trang 41 |
| `04_CSP.pdf` | 0 | — |
| `04_HeuristicFunction.pdf` | **1** | trang 1 (trang bìa) |
| `04_MiniMax-Alpha-Beta.pdf` | 0 | — |
| `05_Suy_luan_chac_chan.pdf` | **2** | trang 1, 3 (bìa + trang phân cách) |
| **Tổng** | **4 trang trống** | |

> **4 trang này không mất nội dung tri thức:** trang 1 của các tệp là **trang bìa**, trang 3 của tệp 05 và trang 41 của tệp 04 là **trang phân cách chương**. Tất cả đã được kiểm tra và ghi rõ.

## 3. Vấn đề trích xuất đã gặp & cách xử lý

| Vấn đề | Số lần | Cách xử lý |
|---|---|---|
| Ký tự **Wingdings private-use** `U+F0A7` (bullet) | 237 | Chuẩn hoá → `•` |
| `U+F0E0` (mũi tên phải ➔) | 99 | Chuẩn hoá → `→` |
| `U+F0D8` (mũi tên dài) | 12 | Chuẩn hoá → `→` |
| `U+F0FC` (dấu check ✓) | 3 | Chuẩn hoá → `✓` |
| `U+F07F` | 2 | Chuẩn hoá → `•` |
| `U+F062` | 1 | Chuẩn hoá → `•` |
| Ký tự NUL `U+0000` | 1 | Loại bỏ |
| **Mất cặp ngoặc nhọn $\langle \rangle$** | nhiều | Ghi `[KHÔNG RÕ]` tại chỗ; phục hồi ký hiệu theo ngữ cảnh (ví dụ CSP = $\langle X,D,C\rangle$) |
| **Mất ký hiệu $\leftrightarrow$, $\square$, $\bot$** | nhiều | Phục hồi theo định nghĩa chuẩn; ghi chú tại chỗ |
| **Mất cấu trúc lưới 3×3** (8-puzzle) | 3 trang | Ghi `[KHÔNG RÕ]`, giữ nguyên các con số |
| **Chỉ số dưới bị phẳng** (ví dụ $X_i$ → $X_1$) | nhiều | Giữ nguyên văn dạng gần đúng; không tự sửa số |
| **Bảng bị xô lệch cột** | nhiều | Tái tạo lại theo hàng, ghi chú ở topic |
| Số trang in trên slide ≠ số trang PDF | hầu hết tệp | KB **luôn dùng số trang PDF** |

## 4. Kết quả phân loại nội dung

- **Tất cả 8 tệp đều có lớp văn bản** — không tệp nào là ảnh scan thuần.
- **Không có tệp nhị phân, mã hoá, hoặc không đọc được.**
- **Không có tệp trùng lặp** (8 tệp có nội dung khác nhau; `03_Local_Search_TV.pdf` là bản tiếng Việt của chương Local Search, không trùng `03_Chien_luoc_tim_kiem_toan_cuc.pdf`).
- **2 tệp là tài liệu "tự học"**: `04_HeuristicFunction.pdf` (ghi rõ "Phần tự học") và `04_MiniMax-Alpha-Beta.pdf` (ghi rõ "Phần tự học"); trong `04_CSP.pdf` có 2 mục ghi "(tự học)".
- **Đánh số tệp không tuần tự:** có 2 tệp bắt đầu bằng `03_` và 3 tệp bắt đầu bằng `04_`. Đây là cách đặt tên của giảng viên, **không phải lỗi**.

## 5. Ánh xạ tệp ↔ topic (không bỏ sót)

| Tệp | Topic | Số mục trong topic |
|---|---|---|
| `01_Tong_quan_AI.pdf` | `01_tong-quan-ai.md` | 25 tiết mục (trang 1–29) |
| `02_Bieu_dien_bai_toan_tim_kiem.pdf` | `02_bieu-dien-bai-toan-tim-kiem.md` | 27 tiết mục (trang 1–31) |
| `03_Chien_luoc_tim_kiem_toan_cuc.pdf` | `03_chien-luoc-tim-kiem-toan-cuc.md` | 42 tiết mục (trang 1–45) |
| `03_Local_Search_TV.pdf` | `04_tim-kiem-cuc-bo.md` | 42 tiết mục (trang 1–51) |
| `04_CSP.pdf` | `05_csp.md` | 24 tiết mục (trang 1–25) |
| `04_HeuristicFunction.pdf` | `06_ham-heuristic.md` | 16 tiết mục (trang 1–17) |
| `04_MiniMax-Alpha-Beta.pdf` | `07_minimax-alpha-beta.md` | 27 tiết mục (trang 1–29) |
| `05_Suy_luan_chac_chan.pdf` | `08_suy-luan-chac-chan.md` | 29 tiết mục (trang 1–47) |

> Mỗi topic có mục **"Bản đồ tiết mục (Section map)"** liệt kê **mọi** trang PDF của tệp tương ứng → chứng minh không trang nào bị bỏ sót.

## 6. Trạng thái tổng

| Trạng thái | Số tệp |
|---|---|
| chưa | 0 |
| đang | 0 |
| xong | 8 |
| lỗi | 0 |
