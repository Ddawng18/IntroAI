---
source: DPLL algorithm - Wikipedia.html (nguồn 01)
topics: [README, phạm vi, cách dùng, cấu trúc]
last_processed: 2026-12-09
---

# Knowledge Base — DPLL algorithm (Wikipedia, bản lưu offline)

## Mục tiêu (Goal)

Chuyển toàn bộ nội dung của một trang Wikipedia về **thuật toán DPLL** (kèm 12 hình minh hoạ và toàn bộ thư mục tham khảo) thành một knowledge base **tự đủ**: người đọc hoặc AI agent **không cần mở lại tệp HTML gốc** vẫn trả lời được mọi câu hỏi về nội dung nguồn.

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Toàn văn bài viết DPLL: lead, 7 mục, infobox, 5 quy tắc hình thức, mã giả, 10 chú thích chân trang, toàn bộ thư mục tham khảo | Kiến thức về DPLL **không có trong trang này** (ví dụ công thức các heuristic cụ thể, mã nguồn solver) |
| Mô tả bằng chữ cho 12 hình PNG + 5 logo SVG | Nội dung mã nguồn minified của MathJax/MediaWiki (1,5 MB) — chỉ phân loại, không chép lại |
| Toàn bộ metadata kỹ thuật của 26 tệp | Bất kỳ diễn giải nào ngoài nguồn (được đánh dấu rõ nếu có) |

## Cách dùng (How to use)

| Bạn cần | Đọc file |
|---|---|
| Hiểu DPLL là gì, ai làm, khi nào | [`topics/01_overview-history-naming.md`](topics/01_overview-history-naming.md) |
| Hiểu cơ chế unit propagation / pure literal | [`topics/02_cnf-sat-splitting-unit-propagation.md`](topics/02_cnf-sat-splitting-unit-propagation.md) |
| Cài đặt thuật toán | [`topics/03_dpll-pseudocode.md`](topics/03_dpll-pseudocode.md) → rồi `../skill_set/implement-dpll-solver/SKILL.md` |
| Xem hình thức hoá 5 quy tắc (để chứng minh tính đúng) | [`topics/05_formalization-sequent-rules.md`](topics/05_formalization-sequent-rules.md) |
| Hiểu diễn biến từng bước của một lần chạy | [`topics/06_visualization-chronological-backtracking.md`](topics/06_visualization-chronological-backtracking.md) |
| So sánh với CDCL / SMT | [`topics/07_related-algorithms-cdcl.md`](topics/07_related-algorithms-cdcl.md) |
| Tra một con số / một năm | [`facts_and_data.md`](facts_and_data.md) |
| Tra một thuật ngữ | [`glossary.md`](glossary.md) |
| Tìm câu trả lời nhanh | [`faq.md`](faq.md) |
| Kiểm tra nguồn gốc một khẳng định | [`raw/wikipedia/dpll_algorithm_wikipedia.md`](raw/wikipedia/dpll_algorithm_wikipedia.md) + cột "Nguồn" trong từng topic |
| Biết tệp nào đã xử lý | [`_inventory.md`](_inventory.md) |
| Biết mâu thuẫn / điểm mờ | [`_analysis_notes.md`](_analysis_notes.md) |

## Cấu trúc (Structure)

```
knowledge_base/
├── README.md                  ← file này
├── _inventory.md              ← kiểm kê 26 tệp + trạng thái
├── _analysis_notes.md         ← phân tích, mâu thuẫn, trùng lặp, điểm mờ
├── _verification_report.md    ← báo cáo kiểm tra độ đầy đủ
├── index.md                   ← mục lục toàn bộ
├── glossary.md                ← thuật ngữ + viết tắt
├── facts_and_data.md          ← số liệu, ngày, tên, tham số
├── faq.md                     ← câu hỏi đáp suy ra từ nguồn
├── topics/
│   ├── 01_overview-history-naming.md
│   ├── 02_cnf-sat-splitting-unit-propagation.md
│   ├── 03_dpll-pseudocode.md
│   ├── 04_branching-heuristics.md
│   ├── 05_formalization-sequent-rules.md
│   ├── 06_visualization-chronological-backtracking.md
│   ├── 07_related-algorithms-cdcl.md
│   ├── 08_complexity-performance.md
│   └── 09_implementations-and-applications.md
└── raw/
    ├── wikipedia/dpll_algorithm_wikipedia.md   ← toàn văn bài viết (chuyển từ HTML)
    ├── images/_image_descriptions.md           ← mô tả 17 tệp hình
    └── assets/_assets_digest.md                ← SHA-256, kích thước, mẫu nội dung 26 tệp
```

## Quy ước (Conventions)

1. **Ngôn ngữ:** nội dung giữ **tiếng Anh** (ngôn ngữ gốc); phần khung/ghi chú biên soạn bằng tiếng Việt. Thuật ngữ chuyên ngành **không dịch**.
2. **Truy vết:** mỗi khẳng định có "(nguồn: …, dòng N)" trỏ tới `raw/wikipedia/dpll_algorithm_wikipedia.md`; số dòng là số dòng của **bản chuyển đổi**, không phải số dòng HTML.
3. **Không bịa:** thông tin ngoài nguồn luôn được đánh dấu `> Ghi chú của người biên soạn (ngoài nguồn):`.
4. **Điểm mờ:** `[KHÔNG RÕ: lý do]`.
5. **Front-matter:** mọi file có `source`, `topics`, `last_processed`.

## Thống kê nguồn

| Đại lượng | Giá trị |
|---|---|
| Số tệp nguồn | 26 |
| Tổng dung lượng nguồn | 2.610.531 byte |
| Số mục lớn trong bài viết | 7 (+ infobox) |
| Số quy tắc hình thức | 5 |
| Số hình minh hoạ | 12 PNG + 5 SVG |
| Số tài liệu tham khảo | 16 (4 General + 10 Specific + 2 Further reading) |
| Số chú thích chân trang trong thân bài | 10 |
| Điểm `[KHÔNG RÕ]` | 8 (liệt kê trong `_analysis_notes.md` mục 5) |

## Giới hạn đã biết (Known limits)

1. Nguồn là **một trang bách khoa**, không phải sách chuyên khảo: nó **thiếu** công thức cụ thể của các branching heuristic và **thiếu** mã nguồn.
2. 8 tệp JS/CSS tải kèm là **hạ tầng website**, không mang tri thức về DPLL; chúng được kiểm kê và phân loại nhưng không chép nội dung.
3. Mô tả hình ảnh phụ thuộc vào khả năng đọc ảnh: chỗ không đọc được đánh dấu `[KHÔNG RÕ]` trong `raw/images/_image_descriptions.md`.
