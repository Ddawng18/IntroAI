---
source: DPLL algorithm - Wikipedia.html (mục "Related algorithms", "Relation to other notions", "See also")
topics: [BDD, Stålmarck, DPLL(T), CDCL, backjumping, resolution, proof complexity]
last_processed: 2026-12-09
---

# 07 — Thuật toán liên quan, DPLL(T) và CDCL

## Tóm tắt (Summary)

Mục *Related algorithms* của nguồn liệt kê các hướng liên quan theo thời gian: **BDD** (từ 1986), **phương pháp Stålmarck** (1989–1990), **DPLL(T)** cho chứng minh định lý tự động trên các mảnh logic bậc nhất, và bước tiến quan trọng nhất: **CDCL** (Conflict-Driven Clause Learning) với **học mệnh đề** và **quay lui phi thời gian (backjumping)**. Mục *Relation to other notions* nối DPLL với **chứng minh phân giải dạng cây** (tree resolution refutation proofs).

## Nội dung chi tiết (Detailed content)

### 7.1 Dòng thời gian các thuật toán liên quan

| Thời điểm | Thuật toán / kỹ thuật | Nội dung nguyên văn (dịch giữ nghĩa) |
|---|---|---|
| **1986** | **BDD** — (Reduced ordered) binary decision diagrams | "Since 1986, (Reduced ordered) binary decision diagrams have also been used for SAT solving." |
| **1989–1990** | **Phương pháp Stålmarck** (Stålmarck's method) | "In 1989-1990, Stålmarck's method for formula verification was presented and patented. It has found some use in industrial applications." |
| — | **DPLL(T)** | "DPLL has been extended for automated theorem proving for fragments of first-order logic by way of the DPLL(T) algorithm." |
| **2010–2019** | cải tiến heuristic + cấu trúc dữ liệu; **CDCL** | xem 7.2 |

### 7.2 CDCL — Conflict-Driven Clause Learning

**Nguyên văn (dịch giữ nghĩa):** trong thập kỷ 2010–2019, công việc cải tiến thuật toán đã tìm ra **các chính sách tốt hơn để chọn branching literal** và **các cấu trúc dữ liệu mới để làm thuật toán nhanh hơn, đặc biệt ở phần unit propagation**. Tuy nhiên, **cải tiến chính** là một thuật toán **mạnh hơn**: **Conflict-Driven Clause Learning (CDCL)**.

**CDCL so với DPLL:**

| Khía cạnh | DPLL | CDCL |
|---|---|---|
| Khi gặp mâu thuẫn | quay lui theo mức gần nhất (chronological) | **"học" nguyên nhân gốc** của mâu thuẫn (các phép gán biến) |
| Quay lui | chronological backtracking | **non-chronological backtracking** (còn gọi **backjumping**) |
| Mục đích của backjumping | — | **tránh gặp lại đúng mâu thuẫn đó** |
| Học mệnh đề | **không** (xem mục *Visualization*) | **có** |
| Vị thế năm 2019 | nền tảng lịch sử | "**Most state-of-the-art SAT solvers are based on the CDCL framework as of 2019.**" |

### 7.3 DPLL(T) — DPLL modulo theories

- DPLL được **mở rộng** cho **chứng minh định lý tự động (automated theorem proving)** trên **các mảnh của logic bậc nhất (fragments of first-order logic)** bằng thuật toán **DPLL(T)**.
- Định nghĩa SMT trong nguồn: "a SAT problem in which propositional variables are replaced with formulas of another mathematical theory" — bài toán SAT trong đó **biến mệnh đề được thay bằng công thức của một lý thuyết toán học khác**.
- Tài liệu: **[DPLLT-1]** = Nieuwenhuis, Robert; Oliveras, Albert; Tinelli, Cesar (2004), *"Abstract DPLL and Abstract DPLL Modulo Theories"*, LPAR 2004, tr. 36–50 — được trích cho **cả** câu GRASP **và** câu DPLL(T).

### 7.4 Quan hệ với chứng minh phân giải (resolution)

**Nguyên văn:** "Runs of DPLL-based algorithms on unsatisfiable instances correspond to tree resolution refutation proofs."

Nghĩa: **mỗi lần chạy** một thuật toán dựa trên DPLL trên một **thể hiện không thoả mãn** tương ứng với một **chứng minh bác bỏ bằng phân giải dạng cây** (tree resolution refutation proof).

Hệ quả (suy ra từ nguồn, không phải câu nguyên văn): độ dài của cây tìm kiếm DPLL chính là độ dài của chứng minh phân giải tương ứng — đây là cầu nối sang lĩnh vực **proof complexity**.

### 7.5 "See also"

Nguồn dẫn tới hai khái niệm:

1. **Proof complexity** (độ phức tạp chứng minh)
2. **Herbrandization** (Herbrand hoá)

> Nguồn chỉ nêu tên, **không** định nghĩa hai khái niệm này `[KHÔNG RÕ: nguồn không có nội dung định nghĩa cho "Proof complexity" và "Herbrandization"]`.

### 7.6 Đặc điểm của DPLL nguyên bản (1961)

Theo mục *Visualization*, thuật toán gốc của Davis, Logemann, Loveland (1961) có các tính chất:

1. **Dựa trên tìm kiếm** (It is based on search).
2. **Là nền tảng cho hầu hết SAT solver hiện đại** (It is the basis for almost all modern SAT solvers).
3. **KHÔNG** dùng học (learning) và **KHÔNG** dùng quay lui phi thời gian (non-chronological backtracking) — hai kỹ thuật này **được giới thiệu năm 1996**.

## Ví dụ / số liệu (Examples & data)

| Dữ kiện | Giá trị |
|---|---|
| Năm BDD bắt đầu dùng cho SAT | 1986 |
| Năm phương pháp Stålmarck | 1989–1990 |
| Năm học mệnh đề + non-chronological backtracking ra đời | 1996 |
| Thập kỷ cải tiến heuristic & cấu trúc dữ liệu | 2010–2019 |
| Mốc "hầu hết SAT solver hiện đại dùng CDCL" | 2019 |
| Số khái niệm trong "See also" | 2 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **DPLL ≠ CDCL.** CDCL *tương tự* DPLL nhưng có thêm học mệnh đề; gọi CDCL là "DPLL" là thiếu chính xác.
2. **Học mệnh đề không có trong DPLL nguyên bản 1961** — đừng gán đặc điểm CDCL cho DPLL.
3. **BDD và Stålmarck không phải biến thể của DPLL** — chúng là các phương pháp giải SAT độc lập, được nêu trong mục "Related algorithms".
4. **DPLL(T) không phải DPLL cho logic bậc nhất đầy đủ**: nguồn nói rõ "for **fragments** of first-order logic".
5. "Proof complexity" và "Herbrandization" chỉ được nêu tên — cần nguồn khác để có nội dung.

## Nguồn gốc (Provenance)

- `DPLL algorithm - Wikipedia.html` — mục *Related algorithms* (dòng 151–159 của bản chuyển đổi), mục *Relation to other notions* (dòng 162–164), mục *See also* (dòng 167–170), mục *Visualization* phần tính chất (dòng 129–134).
- Chú thích `[^DPLLT-1]` xuất hiện ở cả mục *Implementations and applications* và *Related algorithms*.
- Bản trích xuất thô: [`raw/wikipedia/dpll_algorithm_wikipedia.md`](../raw/wikipedia/dpll_algorithm_wikipedia.md).

## Chủ đề liên quan (Related)

- [01 — Tổng quan và lịch sử](01_overview-history-naming.md)
- [04 — Biến phân nhánh và heuristic](04_branching-heuristics.md)
- [08 — Độ phức tạp và hiệu năng](08_complexity-performance.md)
- [09 — Hiện thực, ứng dụng và thư mục tham khảo](09_implementations-and-applications.md)
