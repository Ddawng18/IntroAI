---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [README, phạm vi, cách dùng, cấu trúc]
last_processed: 2026-12-09
---

# Knowledge Base — Cơ sở Trí tuệ nhân tạo (CSC14003)

## Mục tiêu (Goal)

Chuyển toàn bộ **8 tệp bài giảng PDF / 274 trang** của môn *Cơ sở Trí tuệ nhân tạo* thành một knowledge base **tự đủ** bằng tiếng Việt: người đọc hoặc AI agent **không cần mở lại PDF gốc** vẫn nắm được mọi khái niệm, công thức, thuật toán, ví dụ số và quy trình trong tài liệu.

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Toàn bộ 274 trang của 8 tệp PDF | Kiến thức AI **không có** trong bài giảng (ví dụ: transformer, deep RL hiện đại) |
| Mọi công thức, mã giả, bảng, ví dụ số | Bài tập về nhà / đáp án (nguồn không có) |
| Mọi hình có text trích xuất được (mô tả bằng chữ) | Hình đồ hoạ thuần tuý không giữ được khi trích xuất (đánh dấu `[KHÔNG RÕ]`) |
| 7 điểm mâu thuẫn/lỗi của nguồn (ghi nhận, không tự sửa) | Sửa lỗi nguồn (không được phép — chỉ ghi nhận) |

## Cách dùng (How to use)

| Bạn cần | Đọc file |
|---|---|
| Hiểu AI là gì, tác tử, PEAS, môi trường | [`topics/01_tong-quan-ai.md`](topics/01_tong-quan-ai.md) |
| Mô hình hoá bài toán tìm kiếm | [`topics/02_bieu-dien-bai-toan-tim-kiem.md`](topics/02_bieu-dien-bai-toan-tim-kiem.md) |
| Chọn BFS/DFS/UCS/IDS/Greedy/A\* | [`topics/03_chien-luoc-tim-kiem-toan-cuc.md`](topics/03_chien-luoc-tim-kiem-toan-cuc.md) |
| Chọn Hill Climbing / SA / GA / Local Beam | [`topics/04_tim-kiem-cuc-bo.md`](topics/04_tim-kiem-cuc-bo.md) |
| Mô hình hoá và giải CSP | [`topics/05_csp.md`](topics/05_csp.md) |
| Thiết kế hàm heuristic | [`topics/06_ham-heuristic.md`](topics/06_ham-heuristic.md) |
| Cài Minimax / Alpha–Beta / Expectimax | [`topics/07_minimax-alpha-beta.md`](topics/07_minimax-alpha-beta.md) |
| Logic, resolution, forward/backward chaining, DPLL, FOL | [`topics/08_suy-luan-chac-chan.md`](topics/08_suy-luan-chac-chan.md) |
| Tra số liệu / hằng số | [`facts_and_data.md`](facts_and_data.md) |
| Tra thuật ngữ | [`glossary.md`](glossary.md) |
| Hỏi đáp nhanh | [`faq.md`](faq.md) |
| Mâu thuẫn & điểm mờ | [`_analysis_notes.md`](_analysis_notes.md) |
| Kiểm kê tệp | [`_inventory.md`](_inventory.md) |
| Skill set | [`../skill_set/README.md`](../skill_set/README.md) |

## Cấu trúc (Structure)

```
knowledge_base/
├── README.md
├── _inventory.md
├── _analysis_notes.md
├── _verification_report.md
├── index.md
├── glossary.md
├── facts_and_data.md
├── faq.md
├── topics/
│   ├── 01_tong-quan-ai.md                 ← 01_Tong_quan_AI.pdf (29 tr)
│   ├── 02_bieu-dien-bai-toan-tim-kiem.md  ← 02_Bieu_dien_bai_toan_tim_kiem.pdf (31 tr)
│   ├── 03_chien-luoc-tim-kiem-toan-cuc.md ← 03_Chien_luoc_tim_kiem_toan_cuc.pdf (45 tr)
│   ├── 04_tim-kiem-cuc-bo.md              ← 03_Local_Search_TV.pdf (51 tr)
│   ├── 05_csp.md                          ← 04_CSP.pdf (25 tr)
│   ├── 06_ham-heuristic.md                ← 04_HeuristicFunction.pdf (17 tr)
│   ├── 07_minimax-alpha-beta.md           ← 04_MiniMax-Alpha-Beta.pdf (29 tr)
│   └── 08_suy-luan-chac-chan.md           ← 05_Suy_luan_chac_chan.pdf (47 tr)
└── raw/
    ├── pdf/*.md                  ← trích xuất thô 8 tệp, giữ marker `## [trang N]`
    └── _pdf_text_report.md       ← báo cáo chất lượng lớp văn bản từng tệp
```

## Quy ước (Conventions)

1. **Ngôn ngữ:** nội dung **tiếng Việt** (ngôn ngữ gốc); thuật ngữ chuyên ngành giữ **tiếng Anh** kèm gloss tiếng Việt khi cần.
2. **Truy vết:** mỗi khẳng định có "(tệp, tr.N)" trỏ tới **số trang PDF**. Bảng viết tắt tệp ở [`facts_and_data.md`](facts_and_data.md) §10.
3. **Section map:** mỗi topic mở đầu bằng bảng liệt kê **mọi trang PDF** của tệp tương ứng.
4. **Không bịa:** thông tin ngoài nguồn luôn đánh dấu `> Ghi chú của người biên soạn (ngoài nguồn):`.
5. **Điểm mờ:** `[KHÔNG RÕ: lý do]` — có **14 điểm** liệt kê trong `_analysis_notes.md` §5.

## Thống kê nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp PDF | 8 |
| Tổng số trang | 274 |
| Tổng ký tự trích xuất | 102.661 |
| Tổng dung lượng | 5.762.725 byte |
| Số trang gần như trống | 4 (bìa/phân cách) |
| Số topic | 8 (1:1 với tệp) |
| Số mục `[KHÔNG RÕ]` | 14 |
| Số mâu thuẫn/lỗi nguồn đã ghi nhận | 7 |

## Giới hạn đã biết (Known limits)

1. **Nguồn là slide bài giảng**, không phải sách: nhiều chỗ nêu khái niệm mà **không định nghĩa hình thức**; không có danh mục tài liệu tham khảo.
2. **Trích xuất PDF làm mất cấu trúc hình và một số ký hiệu toán** — đã ghi nhận và phục hồi ở mức có thể (xem `_analysis_notes.md` §8).
3. **7 lỗi/mâu thuẫn nội tại của nguồn** được **giữ nguyên** và ghi nhận, không tự sửa — người dùng cần đối chiếu giảng viên/bản gốc khi dùng các chỗ này.
4. **Không có đáp án bài tập** — nguồn không cung cấp.
