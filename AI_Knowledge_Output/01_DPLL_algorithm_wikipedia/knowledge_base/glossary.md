---
source: DPLL algorithm - Wikipedia.html (toàn văn)
topics: [glossary, thuật ngữ, định nghĩa, viết tắt]
last_processed: 2026-12-09
---

# Glossary — Thuật ngữ DPLL

> Mọi định nghĩa dưới đây **lấy từ nguồn**, không thêm. Cột "Nguồn" ghi vị trí trong `raw/wikipedia/dpll_algorithm_wikipedia.md`.
> Chỗ nguồn không định nghĩa mà chỉ nêu tên → ghi rõ `[nguồn chỉ nêu tên]`.

| Thuật ngữ / viết tắt | Dạng đầy đủ | Định nghĩa theo nguồn | Nguồn (raw, dòng) |
|---|---|---|---|
| **DPLL** | Davis–Putnam–Logemann–Loveland | "a complete, backtracking-based search algorithm for deciding the satisfiability of propositional logic formulae in conjunctive normal form, i.e. for solving the CNF-SAT problem" | 25 |
| **DLL** | Davis–Logemann–Loveland | tên gọi khác của DPLL, giữ phân biệt với thuật toán Davis–Putnam | 27 |
| **Davis–Putnam method** / **DP algorithm** | — | cách gọi DPLL trong các ấn phẩm **cũ hơn** | 27 |
| **Davis–Putnam algorithm** | — | "a resolution-based procedure developed by Davis and Hilary Putnam in 1960" | 27 |
| **CNF** | Conjunctive Normal Form (dạng chuẩn hội) | dạng công thức mà DPLL tác động lên; "a conjunction of all clauses" | 25, 84 |
| **CNF-SAT** | — | bài toán quyết định thoả mãn công thức CNF | 25 |
| **SAT** | Boolean satisfiability problem | "the first problem proved to be NP-complete" | 32 |
| **SMT** | Satisfiability Modulo Theories | "a SAT problem in which propositional variables are replaced with formulas of another mathematical theory" | 36 |
| **NP-complete** (NP-đầy đủ) | — | lớp độ phức tạp; nguồn chỉ nêu SAT thuộc lớp này, không định nghĩa | 32 |
| **complete** (đầy đủ) | — | tính chất của DPLL: nếu không thoả mãn thì **chắc chắn** kết luận sau tìm kiếm vét cạn (suy ra từ câu "Unsatisfiability of the complete formula can only be detected after exhaustive search") | 51 |
| **backtracking-based search** | — | tìm kiếm dựa trên quay lui | 25 |
| **splitting rule** | — | quy tắc "chia bài toán thành hai bài toán con đơn giản hơn"; tên gọi của bước chọn literal + gán + đệ quy hai nhánh | 41 |
| **literal** | — | literal mệnh đề (biến hoặc phủ định của biến). Nguồn dùng mà không định nghĩa tường minh | 41, 45 |
| **unit clause** | mệnh đề đơn vị | "it contains only a single unassigned literal" | 46 |
| **unit propagation** | lan truyền đơn vị | "removing every clause containing a unit clause's literal and in discarding the complement of a unit clause's literal from every clause containing that complement" | 46 |
| **pure literal** | literal thuần | "If a propositional variable occurs with only one polarity in the formula, it is called *pure*" | 49 |
| **pure literal elimination** | loại literal thuần | gán literal thuần sao cho mọi mệnh đề chứa nó đúng, rồi xoá các mệnh đề đó | 48–49 |
| **empty clause** | mệnh đề rỗng | mệnh đề không còn literal; "vacuously false because a disjunction requires at least one member that is true" | 51, 84 |
| **polarity** | cực | dương/âm của một biến trong công thức | 49 |
| **branching literal** | biến phân nhánh | "the literal considered in the backtracking step" | 88 |
| **branching heuristic** | heuristic phân nhánh | hàm chọn branching literal; "Such choice functions are also called heuristic functions or branching heuristics" | 88 |
| **heuristic function** | hàm heuristic | đồng nghĩa branching heuristic **trong ngữ cảnh bài này** (khác nghĩa "hàm đánh giá" trong tìm kiếm heuristic nói chung) | 88 |
| **partial satisfying assignment** | phép gán thoả mãn bộ phận | phép gán một phần biến, đủ để làm mọi mệnh đề đúng; có thể lấy bằng cách theo dõi branching literals + các gán do unit propagation / pure literal | 86 |
| **decision literal** | literal quyết định | literal được chọn bởi quy tắc *Decide*, ký hiệu `∙ l` | 95, 116 |
| **conflict marker** | dấu mâu thuẫn | ký hiệu `∙` trong `A` đánh dấu các mức quyết định | 95, 116 |
| **Propagate** (quy tắc) | — | quy tắc hình thức tương ứng unit propagation | 95 |
| **Pure** (quy tắc) | — | quy tắc hình thức tương ứng pure literal elimination | 95 |
| **Decide** (quy tắc) | — | quy tắc chọn giá trị cho literal chưa gán, thêm `∙ l` vào `A` | 95 |
| **Backtrack** (quy tắc) | — | quy tắc quay lui về mức quyết định gần nhất và đảo giá trị | 95 |
| **Fail** (quy tắc) | — | quy tắc kết luận không thoả mãn khi không còn decision marker | 95 |
| **tree resolution refutation proof** | chứng minh bác bỏ bằng phân giải dạng cây | "Runs of DPLL-based algorithms on unsatisfiable instances correspond to tree resolution refutation proofs" | 135 |
| **CDCL** | Conflict-Driven Clause Learning | thuật toán tương tự DPLL nhưng "learns" nguyên nhân gốc của mâu thuẫn và dùng **non-chronological backtracking** | 130 |
| **non-chronological backtracking** / **backjumping** | quay lui phi thời gian | kỹ thuật nhảy về nguyên nhân mâu thuẫn thay vì mức gần nhất; ra đời **1996** | 130, 105 |
| **DPLL(T)** | DPLL Modulo Theories | mở rộng DPLL cho chứng minh định lý tự động trên các mảnh logic bậc nhất | 128 |
| **BDD** | (Reduced ordered) Binary Decision Diagram | được dùng cho SAT solving từ **1986** | 124 |
| **Stålmarck's method** | phương pháp Stålmarck | phương pháp kiểm chứng công thức, công bố và cấp bằng sáng chế **1989–1990** | 126 |
| **GRASP** | — | "an early implementation using DPLL", 1996–1999 | 34 |
| **zChaff** | — | hiện thực dựa trên DPLL, đứng đầu kỳ thi SAT 2004–2005 | 34 |
| **MiniSat** | — | hiện thực dựa trên DPLL, đứng đầu kỳ thi SAT 2004–2005 | 34 |
| **model checking** | kiểm mô hình | ứng dụng của SAT | 32 |
| **proof complexity** | độ phức tạp chứng minh | `[nguồn chỉ nêu tên trong "See also", không định nghĩa]` | 140 |
| **Herbrandization** | Herbrand hoá | `[nguồn chỉ nêu tên trong "See also", không định nghĩa]` | 141 |
| **short-circuiting operator** | toán tử ngắt mạch | "The `or` in the `return` statement is a short-circuiting operator" | 82 |
| **sequent calculus** | phép tính sequent | ký pháp dùng để hình thức hoá các thuật toán viết lại, trong đó có DPLL | 93 |

## Viết tắt xuất hiện trong tài liệu tham khảo

| Viết tắt | Nghĩa | Nguồn |
|---|---|---|
| **doi** | Digital Object Identifier | 148–193 |
| **ISBN** | International Standard Book Number | 151, 161, 164, 169–170 |
| **S2CID** | Semantic Scholar Corpus ID | 148–150, 163, 192 |
| **hdl** | Handle (HDL) | 149 |
| **ISSN** | International Standard Serial Number | 160, 191 |
| **LNCS** | Lecture Notes in Computer Science | 159, 183 |
| **J. ACM** | Journal of the ACM | 160, 189 |
| **LPAR** | Logic for Programming, Artificial Intelligence, and Reasoning | 155 |
| **EPIA** | Portuguese Conference on Artificial Intelligence | 159 |
| **IFAC** | International Federation of Automatic Control | 162 |
| **SAT** (trong tên hội nghị) | Theory and Applications of Satisfiability Testing | 192 |
| **CS1 maint** | lỗi bảo trì Citation Style 1 của Wikipedia | 161 |
