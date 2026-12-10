---
source: DPLL algorithm - Wikipedia.html (mục lead + "Implementations and applications")
topics: [DPLL, lịch sử thuật toán, tên gọi, tổng quan]
last_processed: 2026-12-09
---

# 01 — Tổng quan, tên gọi và lịch sử DPLL

## Tóm tắt (Summary)

DPLL (Davis–Putnam–Logemann–Loveland) là một **thuật toán tìm kiếm có quay lui đầy đủ** (complete, backtracking-based search algorithm) để **quyết định tính thoả mãn** (deciding the satisfiability) của các công thức logic mệnh đề ở **dạng chuẩn hội – CNF** (conjunctive normal form). Nói cách khác, DPLL là thuật toán giải **CNF-SAT**.

Nó được **Martin Davis, George Logemann và Donald W. Loveland giới thiệu năm 1961**, là **bản tinh chế** (refinement) của thuật toán **Davis–Putnam** trước đó — một thủ tục dựa trên **phân giải** (resolution-based procedure) do **Davis và Hilary Putnam phát triển năm 1960**.

## Tên gọi (Naming)

| Tên | Bối cảnh sử dụng | Ghi chú từ nguồn |
|---|---|---|
| **Davis–Putnam–Logemann–Loveland** | tên đầy đủ | ba tác giả bài báo 1961 |
| **DPLL** | viết tắt phổ biến | |
| **DLL** | viết tắt giữ phân biệt với thuật toán Davis–Putnam | "Other common names that maintain the distinction are DLL and DPLL" |
| **"Davis–Putnam method"** | cách gọi trong các ấn phẩm **cũ hơn** | dễ nhầm với thuật toán Davis–Putnam 1960 |
| **"DP algorithm"** | cách gọi trong các ấn phẩm **cũ hơn** | như trên |

> Cảnh báo thuật ngữ: trong tài liệu cũ, "Davis–Putnam method" / "DP algorithm" thường **không** chỉ thuật toán phân giải 1960 mà chỉ DPLL. Khi trích dẫn tài liệu cũ phải kiểm tra ngữ cảnh.

## Lịch sử (Timeline)

| Năm | Sự kiện | Nguồn |
|---|---|---|
| 1960 | Davis & Hilary Putnam công bố thủ tục phân giải (thuật toán Davis–Putnam), tiền thân của DPLL | mục lead |
| 1961 | Martin Davis, George Logemann, Donald W. Loveland giới thiệu DPLL | mục lead; mục "Visualization" ghi "Davis, Logemann, Loveland (1961) had developed this algorithm." |
| 1986 | BDD (reduced ordered binary decision diagrams) bắt đầu được dùng để giải SAT | mục "Related algorithms" |
| 1989–1990 | Phương pháp Stålmarck được trình bày và cấp bằng sáng chế | mục "Related algorithms" |
| 1996 | Học mệnh đề (clause learning) và quay lui phi thời gian (non-chronological backtracking) ra đời | mục "Visualization" (ghi chú "introduced in 1996") |
| 1996–1999 | GRASP — một trong những hiện thực DPLL sớm | mục "Implementations and applications" |
| 2004, 2005 | zChaff và MiniSat (dựa trên DPLL) đứng đầu các kỳ thi SAT quốc tế | mục "Implementations and applications" |
| 2010–2019 | Cải tiến chính sách chọn biến phân nhánh, cấu trúc dữ liệu cho unit propagation; CDCL trở thành nền tảng của hầu hết SAT solver hiện đại | mục "Related algorithms" |

## Vị trí trong lý thuyết độ phức tạp

- SAT là bài toán quan trọng cả về lý thuyết lẫn thực tiễn.
- Trong lý thuyết độ phức tạp, **SAT là bài toán đầu tiên được chứng minh là NP-đầy đủ** (NP-complete).
- SAT xuất hiện trong nhiều ứng dụng: **kiểm mô hình** (model checking), **lập kế hoạch và lập lịch tự động** (automated planning and scheduling), **chẩn đoán trong trí tuệ nhân tạo** (diagnosis in artificial intelligence).

## Nội dung chi tiết (Detailed content)

### Định nghĩa bài toán mà DPLL giải

Cho công thức Φ ở dạng CNF (hội của các mệnh đề, mỗi mệnh đề là tuyển của các literal). DPLL trả lời **Φ có thoả mãn được hay không**.

Đặc trưng kỹ thuật (infobox bài viết):

| Thuộc tính | Giá trị |
|---|---|
| Lớp bài toán (Class) | Bài toán thoả mãn logic mệnh đề (Boolean satisfiability problem) |
| Cấu trúc dữ liệu (Data structure) | Cây nhị phân (Binary tree) |
| Hiệu năng trường hợp xấu nhất (Worst-case performance) | $O(2^n)$ |
| Hiệu năng trường hợp tốt nhất (Best-case performance) | $O(1)$ (hằng số) |
| Độ phức tạp bộ nhớ trường hợp xấu nhất (Worst-case space complexity) | $O(n)$ (thuật toán cơ bản) |

> Ghi chú: infobox ghi worst-case là $O(2^n)$ và best-case là $O(1)$. Nguồn **không** nêu định nghĩa của $n$ trong hai ký hiệu này `[KHÔNG RÕ: n được hiểu là số biến mệnh đề — nguồn không định nghĩa tường minh]`.

### Ý tưởng cốt lõi

DPLL nâng cấp thuật toán quay lui ngây thơ bằng hai quy tắc áp dụng "háo hức" (eager) ở mỗi bước: **unit propagation** và **pure literal elimination**. Chi tiết ở [02_cnf-sat-splitting-unit-propagation.md](02_cnf-sat-splitting-unit-propagation.md).

DPLL **không** phải một thuật toán duy nhất mà là **một họ thuật toán** (a family of algorithms), vì kết quả phụ thuộc vào hàm chọn **biến phân nhánh** (branching literal). Chi tiết ở [04_branching-heuristics.md](04_branching-heuristics.md).

### Ứng dụng

| Ứng dụng | Mô tả trong nguồn |
|---|---|
| Kiểm mô hình (model checking) | nêu trong danh sách ứng dụng của SAT |
| Lập kế hoạch & lập lịch tự động | nêu trong danh sách ứng dụng của SAT |
| Chẩn đoán trong AI | nêu trong danh sách ứng dụng của SAT |
| Chứng minh định lý tự động (automated theorem proving) | "often involves DPLL" |
| SMT (satisfiability modulo theories) | "a SAT problem in which propositional variables are replaced with formulas of another mathematical theory" |
| Chứng minh tính không thoả mãn | "Runs of DPLL-based algorithms on unsatisfiable instances correspond to tree resolution refutation proofs." |

## Ví dụ / số liệu (Examples & data)

- 3 mốc thời gian của thuật toán: **1960** (Davis–Putnam), **1961** (DPLL), **1996** (học mệnh đề + quay lui phi thời gian).
- 3 tên tác giả bài báo 1961: **Martin Davis, George Logemann, Donald W. Loveland**.
- 2 tác giả tiền thân 1960: **Davis và Hilary Putnam**.
- Hiện thực tiêu biểu: **GRASP (1996–1999)**, **zChaff**, **MiniSat**.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. DPLL **đầy đủ** (complete): nếu công thức không thoả mãn, nó **chắc chắn** kết luận sau khi tìm kiếm vét cạn. Nhưng "đầy đủ" không có nghĩa "nhanh": trường hợp xấu nhất là hàm mũ.
2. DPLL **không** dùng học mệnh đề (learning) và **không** dùng quay lui phi thời gian (non-chronological backtracking) — hai kỹ thuật này chỉ xuất hiện từ 1996 và thuộc về CDCL.
3. Tên gọi "Davis–Putnam method" trong tài liệu cũ là nguồn nhầm lẫn phổ biến.
4. Mã giả trong bài chỉ trả về **giá trị đúng/sai**; muốn lấy **phép gán thoả mãn** phải tự theo dõi biến phân nhánh và các phép gán do unit propagation / pure literal tạo ra.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — đoạn lead (dòng 14–16 của bản chuyển đổi), mục *Implementations and applications* (dòng 19–25), mục *Visualization* (dòng 129–134), mục *Related algorithms* (dòng 151–159), infobox (dòng 5–12).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [02 — CNF-SAT, splitting rule, unit propagation, pure literal](02_cnf-sat-splitting-unit-propagation.md)
- [03 — Mã giả DPLL và ngữ nghĩa vận hành](03_dpll-pseudocode.md)
- [04 — Biến phân nhánh và heuristic](04_branching-heuristics.md)
- [08 — Độ phức tạp và hiệu năng](08_complexity-performance.md)
