---
source: DPLL algorithm - Wikipedia.html (nguồn 01)
topics: [index, mục lục, bản đồ tri thức]
last_processed: 2026-12-09
---

# Index — DPLL algorithm

## Mục lục theo chủ đề

| # | Chủ đề | File | Nội dung cốt lõi |
|---|---|---|---|
| 01 | Tổng quan, tên gọi, lịch sử | [`topics/01_overview-history-naming.md`](topics/01_overview-history-naming.md) | DPLL là gì; 5 tên gọi; timeline 1960→2019; vị trí NP-đầy đủ; infobox độ phức tạp; ứng dụng |
| 02 | CNF-SAT, splitting rule, unit propagation, pure literal | [`topics/02_cnf-sat-splitting-unit-propagation.md`](topics/02_cnf-sat-splitting-unit-propagation.md) | Splitting rule; unit propagation (xoá mệnh đề + xoá complement); pure literal elimination; phát hiện SAT/UNSAT; mệnh đề rỗng |
| 03 | Mã giả DPLL và ngữ nghĩa vận hành | [`topics/03_dpll-pseudocode.md`](topics/03_dpll-pseudocode.md) | Hai khối mã giả nguyên văn; 4 ghi chú ký hiệu; tính dừng; lấy phép gán; DPLL là họ thuật toán |
| 04 | Biến phân nhánh và heuristic | [`topics/04_branching-heuristics.md`](topics/04_branching-heuristics.md) | `choose-literal`; ảnh hưởng lên hiệu năng; giới hạn của nguồn |
| 05 | Hình thức hoá bằng 5 quy tắc | [`topics/05_formalization-sequent-rules.md`](topics/05_formalization-sequent-rules.md) | Propagate, Pure, Decide, Backtrack, Fail — mỗi quy tắc có LaTeX + diễn giải + bảng đối chiếu mã giả |
| 06 | Minh hoạ trực quan 11 bước | [`topics/06_visualization-chronological-backtracking.md`](topics/06_visualization-chronological-backtracking.md) | 3 tính chất DPLL nguyên bản; 11 hình Dpll1→Dpll11(1); mô tả từng bước |
| 07 | Thuật toán liên quan và CDCL | [`topics/07_related-algorithms-cdcl.md`](topics/07_related-algorithms-cdcl.md) | BDD 1986; Stålmarck 1989–90; DPLL(T); CDCL & backjumping; tree resolution |
| 08 | Độ phức tạp và hiệu năng | [`topics/08_complexity-performance.md`](topics/08_complexity-performance.md) | O(2^n), O(1), O(n); vì sao hiệu năng biến thiên; hai hướng cải tiến |
| 09 | Hiện thực, ứng dụng, thư mục tham khảo | [`topics/09_implementations-and-applications.md`](topics/09_implementations-and-applications.md) | GRASP/zChaff/MiniSat; 16 tài liệu; bản đồ chú thích → tài liệu |
| 10 | **Bổ sung từ bản Wikipedia hiện tại** | [`topics/10_live-revision-supplement.md`](topics/10_live-revision-supplement.md) | Revision `1341870655` (2026-03-05); **9 thể loại**; **11 ảnh gốc** độ phân giải 2–2,5× (đọc rõ nhãn implication graph + hình dạng vạch đỏ); đối chiếu xác nhận bản offline = bản hiện tại |

## Tra cứu nhanh

| Cần gì | Đi đâu |
|---|---|
| Danh sách thuật ngữ + viết tắt | [`glossary.md`](glossary.md) |
| Số liệu, năm, tên riêng, tham số | [`facts_and_data.md`](facts_and_data.md) |
| Q&A | [`faq.md`](faq.md) |
| Kiểm kê tệp nguồn | [`_inventory.md`](_inventory.md) |
| Phân tích & mâu thuẫn | [`_analysis_notes.md`](_analysis_notes.md) |
| Báo cáo kiểm tra | [`_verification_report.md`](_verification_report.md) |
| Toàn văn gốc | [`raw/wikipedia/dpll_algorithm_wikipedia.md`](raw/wikipedia/dpll_algorithm_wikipedia.md) |
| Mô tả hình | [`raw/images/_image_descriptions.md`](raw/images/_image_descriptions.md) |
| Metadata 26 tệp | [`raw/assets/_assets_digest.md`](raw/assets/_assets_digest.md) |
| Skill set đi kèm | [`../skill_set/README.md`](../skill_set/README.md) |

## Mục lục theo cấu trúc bài viết gốc (bản lưu offline)

| Mục trong Wikipedia | Dòng trong `raw/wikipedia/dpll_algorithm_wikipedia.md` | Topic tương ứng |
|---|---|---|
| Infobox "DPLL" | 5–12 | 01, 08 |
| Lead (đoạn mở đầu) | 14–16 | 01 |
| Implementations and applications | 19–25 | 01, 09 |
| The algorithm | 28–77 | 02, 03 |
| ↳ Formalization | 80–124 | 05 |
| ↳ Visualization | 127–148 | 06 |
| Related algorithms | 151–159 | 07 |
| Relation to other notions | 162–164 | 07 |
| See also | 167–170 | 07 |
| References → General | 173–180 | 09 |
| References → Specific | 182–193 | 09, 05, 04, 07 |
| Further reading | 196–199 | 09 |
| Thể loại (Categories) | — | không có trong bản lưu `[KHÔNG RÕ: div#catlinks không hiện diện trong HTML đã lưu]` |

## Mục lục theo khái niệm (concept map)

```text
DPLL algorithm
├── Định danh
│   ├── tên: DPLL / DLL / Davis–Putnam method / DP algorithm
│   ├── tác giả: Davis, Logemann, Loveland (1961)
│   └── tiền thân: Davis–Putnam (1960, resolution-based)
├── Cơ chế
│   ├── splitting rule
│   ├── unit propagation        ──┐
│   ├── pure literal elimination ─┘ hai cải tiến "eager"
│   └── choose-literal (branching heuristic)
├── Hình thức hoá
│   └── 5 quy tắc: Propagate, Pure, Decide, Backtrack, Fail
├── Đánh giá
│   ├── O(2^n) worst time
│   ├── O(1) best time
│   └── O(n) worst space (basic)
├── Liên quan
│   ├── BDD (1986)
│   ├── Stålmarck (1989–1990)
│   ├── DPLL(T) → SMT
│   └── CDCL / backjumping (1996+, dominant 2019)
└── Hiện thực
    ├── GRASP (1996–1999)
    └── zChaff, MiniSat (top SAT competition 2004–2005)
```

## Tệp nguồn chưa có topic riêng

| Tệp | Lý do |
|---|---|
| 8 tệp JS/CSS (`core.js`, `lazy.js`, `mml.js`, `svg.js`, `svg(1).js`, `load.php`, `load(1).php`, `load(2).php`) | Hạ tầng MathJax/MediaWiki, không chứa tri thức DPLL; đã kiểm kê + phân loại tại [`_inventory.md`](_inventory.md) và [`raw/assets/_assets_digest.md`](raw/assets/_assets_digest.md) |
| 5 SVG logo/wordmark | Không chứa tri thức DPLL; đã mô tả tại [`raw/images/_image_descriptions.md`](raw/images/_image_descriptions.md) |
