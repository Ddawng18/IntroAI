---
source: DPLL algorithm - Wikipedia.html ("Implementations and applications", "References", "Further reading")
topics: [GRASP, zChaff, MiniSat, SAT competition, SMT, bibliography, doi, ISBN]
last_processed: 2026-12-09
---

# 09 — Hiện thực, ứng dụng và toàn bộ thư mục tham khảo

## Tóm tắt (Summary)

Nguồn nêu các hiện thực DPLL tiêu biểu (**GRASP**, **zChaff**, **MiniSat**), kết quả các kỳ thi SAT quốc tế (**2004**, **2005**), các ứng dụng (kiểm mô hình, lập kế hoạch & lập lịch, chẩn đoán, chứng minh định lý tự động, SMT), và một **thư mục tham khảo đầy đủ** chia thành *General*, *Specific*, *Further reading*.

## Nội dung chi tiết (Detailed content)

### 9.1 Các hiện thực được nêu

| Hiện thực | Thời gian / vị thế | Nguồn |
|---|---|---|
| **GRASP** | 1996–1999, "an early implementation using DPLL" | mục *Implementations and applications* |
| **zChaff** | dựa trên DPLL, **đứng đầu** các kỳ thi SAT quốc tế **2004** và **2005** | mục *Implementations and applications* |
| **MiniSat** | dựa trên DPLL, **đứng đầu** các kỳ thi SAT quốc tế **2004** và **2005** | mục *Implementations and applications* |

> Nguyên văn: "In the international SAT competitions, implementations based around DPLL such as zChaff and MiniSat were in the first places of the competitions in 2004 and 2005."

### 9.2 Ứng dụng

| Ứng dụng | Mô tả |
|---|---|
| Kiểm mô hình (model checking) | nêu trong danh sách ứng dụng của SAT |
| Lập kế hoạch và lập lịch tự động (automated planning and scheduling) | nêu trong danh sách ứng dụng của SAT |
| Chẩn đoán trong trí tuệ nhân tạo (diagnosis in AI) | nêu trong danh sách ứng dụng của SAT |
| Chứng minh định lý tự động (automated theorem proving) | "often involves DPLL" |
| SMT (satisfiability modulo theories) | bài toán SAT với biến mệnh đề được thay bằng công thức của lý thuyết khác |

### 9.3 Thư mục tham khảo — General (nguyên văn)

1. *Davis, Martin; Putnam, Hilary (1960). "A Computing Procedure for Quantification Theory". *Journal of the ACM*. **7** (3): 201–215. doi:10.1145/321033.321034. S2CID 31888376.*
2. *Davis, Martin; Logemann, George; Loveland, Donald (1962). "A Machine Program for Theorem Proving". *Communications of the ACM*. **5** (7): 394–397. doi:10.1145/368273.368557. hdl:2027/mdp.39015095248095. S2CID 15866917.*
3. *Ouyang, Ming (1998). "How Good Are Branching Rules in DPLL?". *Discrete Applied Mathematics*. **89** (1–3): 281–286. doi:10.1016/S0166-218X(98)00045-6.*
4. *John Harrison (2009). *Handbook of practical logic and automated reasoning*. Cambridge University Press. pp. 79–90. ISBN 978-0-521-89957-4.*

> Lưu ý niên đại: bài báo của Davis–Logemann–Loveland được ghi là **1962** trong thư mục tham khảo, trong khi phần lead nói thuật toán **được giới thiệu năm 1961**. Xem ghi chú mâu thuẫn trong [`_analysis_notes.md`](../_analysis_notes.md).

### 9.4 Thư mục tham khảo — Specific (nguyên văn)

| # | Trích dẫn |
|---|---|
| 1 | *Nieuwenhuis, Robert; Oliveras, Albert; Tinelli, Cesar (2004), "Abstract DPLL and Abstract DPLL Modulo Theories" (PDF), *Proceedings Int. Conf. on Logic for Programming, Artificial Intelligence, and Reasoning, LPAR 2004*, pp. 36–50* |
| 2 | **zChaff website** |
| 3 | *"Minisat website".* |
| 4 | **The international SAT Competitions web page*, sat! live* |
| 5 | *Marques-Silva, João P. (1999). "The Impact of Branching Heuristics in Propositional Satisfiability Algorithms". In Barahona, Pedro; Alferes, José J. (eds.). *Progress in Artificial Intelligence: 9th Portuguese Conference on Artificial Intelligence, EPIA '99 Évora, Portugal, September 21–24, 1999 Proceedings*. LNCS. Vol. 1695. pp. 62–63. doi:10.1007/3-540-48159-1_5. ISBN 978-3-540-66548-9.* |
| 6 | *Nieuwenhuis, Robert; Oliveras, Albert; Tinelli, Cesare (2006-11-01). "Solving SAT and SAT Modulo Theories: From an abstract Davis--Putnam--Logemann--Loveland procedure to DPLL(T)". *J. ACM*. **53** (6): 937–977. doi:10.1145/1217856.1217859. ISSN 0004-5411.* |
| 7 | *Krstić, Sava; Goel, Amit (2007). Konev, Boris; Wolter, Frank (eds.). "Architecting Solvers for SAT Modulo Theories: Nelson-Oppen with DPLL". *Frontiers of Combining Systems*. Berlin, Heidelberg: Springer: 1–27. doi:10.1007/978-3-540-74621-8_1. ISBN 978-3-540-74621-8.* `` `{{cite journal}}`: CS1 maint: periodical has ISBN (link) `` |
| 8 | *Stålmarck, G.; Säflund, M. (October 1990). "Modeling and Verifying Systems and Software in Propositional Logic". *IFAC Proceedings Volumes*. **23** (6): 31–36. doi:10.1016/S1474-6670(17)52173-4.* |
| 9 | *Möhle, Sibylle; Biere, Armin (2019). "Backing Backtracking". *Theory and Applications of Satisfiability Testing – SAT 2019* (PDF). Lecture Notes in Computer Science. Vol. 11628. pp. 250–266. doi:10.1007/978-3-030-24258-9_18. ISBN 978-3-030-24257-2. S2CID 195755607.* |
| 10 | *Van Beek, Peter (2006). "Backtracking search algorithms". In Rossi, Francesca; Van Beek, Peter; Walsh, Toby (eds.). *Handbook of constraint programming*. Elsevier. p. 122. ISBN 978-0-444-52726-4.* |

> Chú thích `[^DPLLT-1]` = tài liệu số 1; `[^RossiBeek2006-10]` = tài liệu số 10 (Van Beek 2006).

### 9.5 Further reading (nguyên văn)

1. *Malay Ganai; Aarti Gupta; Dr. Aarti Gupta (2007). *SAT-based scalable formal verification solutions*. Springer. pp. 23–32. ISBN 978-0-387-69166-4.*
2. *Gomes, Carla P.; Kautz, Henry; Sabharwal, Ashish; Selman, Bart (2008). "Satisfiability Solvers". In Van Harmelen, Frank; Lifschitz, Vladimir; Porter, Bruce (eds.). *Handbook of knowledge representation*. Foundations of Artificial Intelligence. Vol. 3. Elsevier. pp. 89–134. doi:10.1016/S1574-6526(07)03002-7. ISBN 978-0-444-52211-5.*

### 9.6 Bản đồ chú thích chân trang → tài liệu

| Nhãn trong bài | Vị trí xuất hiện | Tài liệu tương ứng |
|---|---|---|
| `[^DPLLT-1]` | "GRASP (1996-1999) was an early implementation using DPLL"; "DPLL has been extended ... by way of the DPLL(T) algorithm" | Specific #1 (Nieuwenhuis et al. 2004) |
| `[^2]` | zChaff | Specific #2 (zChaff website) |
| `[^3]` | MiniSat | Specific #3 (Minisat website) |
| `[^comp-4]` | kỳ thi SAT 2004/2005 | Specific #4 (SAT Competitions web page) |
| `[^5]` | ảnh hưởng của branching heuristic | Specific #5 (Marques-Silva 1999) |
| `[^6]` `[^7]` | mục *Formalization*, 5 quy tắc | Specific #6, #7 |
| `[^8]` | Stålmarck 1989–1990 | Specific #8 |
| `[^9]` | "Most state-of-the-art SAT solvers are based on the CDCL framework as of 2019" | Specific #9 (Möhle & Biere 2019) |
| `[^RossiBeek2006-10]` | "Runs of DPLL-based algorithms ... tree resolution refutation proofs" | Specific #10 (Van Beek 2006) |

## Ví dụ / số liệu (Examples & data)

| Dữ kiện | Giá trị |
|---|---|
| Số hiện thực được nêu tên | 3 (GRASP, zChaff, MiniSat) |
| Năm GRASP | 1996–1999 |
| Năm zChaff & MiniSat đứng đầu kỳ thi SAT | 2004 và 2005 |
| Số ứng dụng được liệt kê | 5 |
| Số tài liệu "General" | 4 |
| Số tài liệu "Specific" | 10 |
| Số tài liệu "Further reading" | 2 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **GRASP là hiện thực *sớm* (early), không phải hiện thực đầu tiên** — nguồn không nói nó là đầu tiên.
2. **zChaff/MiniSat đứng đầu *các kỳ thi* 2004–2005, không phải "nhanh nhất mọi bài toán"** — nguồn giới hạn phạm vi trong cuộc thi.
3. **Tài liệu #7 có cảnh báo CS1** `{{cite journal}}: CS1 maint: periodical has ISBN` — đây là lỗi trích dẫn của Wikipedia, giữ nguyên văn để trung thực.
4. **Tài liệu #2, #3, #4 là website, không có DOI/ISBN** — không thể kiểm chứng qua DOI.
5. **Mâu thuẫn niên đại 1961 (lead) vs 1962 (references)** — xem `_analysis_notes.md`.
6. "See also" chỉ nêu tên *Proof complexity* và *Herbrandization*, không có nội dung.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *Implementations and applications* (dòng 19–25 của bản chuyển đổi), mục *References → General* (dòng 173–180), mục *References → Specific* (dòng 182–193), mục *Further reading* (dòng 196–199).
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [01 — Tổng quan và lịch sử](01_overview-history-naming.md)
- [07 — Thuật toán liên quan và CDCL](07_related-algorithms-cdcl.md)
- [04 — Biến phân nhánh và heuristic](04_branching-heuristics.md)
