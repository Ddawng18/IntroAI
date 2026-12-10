---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [facts, số liệu, bảng trang, chuỗi nguyên văn, ví dụ]
last_processed: 2026-12-10
---

# Facts and Data — Propositional and Predicate Logic IV

Chỉ chứa **dữ kiện rút trực tiếp từ nguồn**: con số, tên, chuỗi ký hiệu, ví dụ. Mọi dòng có trang.

## 1. Thống kê nguồn (Source statistics)

| Đại lượng | Giá trị | Trang / ghi chú |
|---|---|---|
| Số trang | 22 | 22/22 có lớp văn bản |
| Ký tự trích xuất / dung lượng PDF | 15.768 ký tự / 363.777 byte | `_inventory.md` |
| Tác giả / đơn vị / học kỳ | Petr Gregor / KTIML MFF UK / WS 2026/2027 | trang 1 và footer mọi trang |
| Tên bài | "Propositional and Predicate Logic - IV" | trang 1 |
| Số mục lớn | 4 | p. 2–4 Satisfiability; p. 5 Proof systems; p. 6–18 Tableau method; p. 19–22 Soundness and completeness |

## 2. Con số cấu trúc (Structural numbers)

| Đại lượng | Giá trị | Trang |
|---|---|---|
| Số định nghĩa trong mục Horn-SAT | 4 (unit clause, Horn clause, Horn formula, Horn-SAT) | 2 |
| Số bước của thuật toán Horn-SAT | 3 | 2 |
| Số bước của Algorithm DPLL(φ) | 5 | 4 |
| Số dòng của trace unit propagation | 3 | 3 |
| Số đặc điểm của formal proof system | 4 | 5 |
| Số yêu cầu đặt ra cho proof system | 2 (sound, complete) | 5 |
| Số hệ tính toán được nêu tên | 5 (tableaux, resolution, Hilbert, Gentzen, natural deduction) | 5 |
| Số atomic tableau | 12 schema (Tp, Fp, và 5 cặp connective) | 9 |
| Số quy tắc dựng finite tableau từ T | 3, đánh số (i)–(iii) | 10 |
| Số bước của systematic construction | 4 | 16 |
| Số Proposition về systematic tableau / Số Lemma | 2 (p. 17, p. 18) / 2 (p. 19, p. 21) | 17–21 |
| Số Theorem / Số Corollary / Số Observation | 2 (p. 20, p. 22) / 2 (p. 3, p. 18) / 1 (p. 3) | 3, 18, 20, 22 |

## 3. Chuỗi hình thức quan trọng (Key formal strings, verbatim)

| Chuỗi | Ngữ cảnh | Trang |
|---|---|---|
| `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` | dạng implication của Horn clause; dấu `∼` không được định nghĩa | 2 |
| `φ` chứa "a pair of unit clauses l and l" | điều kiện bất khả thoả ở bước (1) (bản in thiếu dấu phủ định) | 2 |
| `φl` | công thức sau unit propagation, trong Observation | 3 |
| `(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ (¬r ∨ ¬s) ∧ (¬t ∨ s) ∧ s` | dòng 1 của trace | 3 |
| `(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ ¬r` | dòng 2 của trace | 3 |
| `(¬p ∨ q) ∧ (¬p ∨ ¬q)` | dòng 3 của trace | 3 |
| `v(s) = 1`, `v(¬r) = 1`, `v(p) = v(q) = v(t) = 0` | phép gán ở ba dòng trace | 3 |
| "A literal `l` is pure in a CNF formula φ if `l` occurs in φ and `l` does not occur in φ." | định nghĩa pure literal (bản in thiếu phủ định) | 4 |
| `φ ∧ p`, `φ ∧ ¬p` | hai lời gọi đệ quy của DPLL | 4 |
| `T ⊢ φ` | φ provable từ T | 5, 13 |
| `T ⊢ φ ⇒ T |= φ` | Theorem on soundness | 20 |
| `T |= φ ⇒ T ⊢ φ` | Theorem on completeness | 22 |
| `F ((¬q ∨ p) → p)`, `F (((p → q) → p) → p)` | hai root của ví dụ mở đầu | 7, 11 |
| `⊢ ((p → q) → p) → p` | kết quả của ví dụ bên trái | 8 |
| `v(p) = v(q) = 0` | phản ví dụ của `(¬q ∨ p) → p` | 8 |
| `T ((p → q) ↔ (p ∧ ¬q))` | root của ví dụ trang 14 (a) | 14 |
| `φ = (p → q) ↔ (p ∧ ¬q)` | công thức được refute ở trang 14 (b) | 14 |
| `T = {φ, φ → ψ}`, `T ⊢ ψ` | ví dụ trang 15 (a) | 15 |
| `T = {pn+1 → pn | n ∈ N}`, root `Fp0` | theory vô hạn ở ví dụ trang 15 (b) | 15 |
| `v(p) = 1` nếu `Tp` occurs on B, `0` otherwise | assignment của completeness lemma | 21 |
| `τ0, τ1, . . . , τ = ∪τn` | định nghĩa tableau | 10 |

## 4. Ví dụ trong nguồn (Worked examples)

| # | Ví dụ | Kết luận của nguồn | Trang |
|---|---|---|---|
| 1 | Horn formula `(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ (¬r ∨ ¬s) ∧ (¬t ∨ s) ∧ s` | satisfiable; `v(s) = 1, v(r) = 0, v(p) = v(q) = v(t) = 0` | 2–3 |
| 2 | `T ((p → q) ↔ (p ∧ ¬q))` | minh hoạ: `F (¬p ∧ ¬q)` không reduced trên B1, B1 contradictory, B2 finished, B3 unfinished | 14 |
| 3 | `F (((¬p ∧ ¬q) ∨ p) → (¬p ∧ ¬q))` | tableau refutation của `(p → q) ↔ (p ∧ ¬q)`, tức `⊢ ¬φ` | 14 |
| 4 | `T = {φ, φ → ψ}`, root `Fψ` | `T ⊢ ψ` | 15 |
| 5 | `T = {pn+1 → pn | n ∈ N}`, root `Fp0` | finished tableau, nhánh trái nhất vô hạn, model duy nhất của T làm `p0` sai | 15 |
| 6 | `((p → q) → p) → p` (Peirce) | `⊢ ((p → q) → p) → p` (mọi nhánh đóng, `⊗`) | 8 |
| 7 | `(¬q ∨ p) → p` | finished tableau, nhánh trái không đóng → phản ví dụ `v(p) = v(q) = 0` | 8 |

## 5. Độ phức tạp & hiệu năng (Complexity statements)

| Phát biểu | Nguồn | Trang |
|---|---|---|
| Horn-SAT: cài đặt trực tiếp cần thời gian **quadratic** | "A direct implementation requires quadratic time" | 3 |
| Horn-SAT: với biểu diễn trong bộ nhớ thích hợp có thể đạt thời gian **linear** theo độ dài φ | "one can achieve linear time (w.r.t. the length of φ)" | 3 |
| DPLL: thời gian **exponential** trong trường hợp xấu nhất | "runs in exponentional time in the worst case" | 4 |
| Nguồn **không** nêu hằng số, benchmark, hay số biến/số mệnh đề của bất kỳ thí nghiệm nào | — | toàn bài |

## 6. Điều nguồn KHÔNG có (Absent facts)

| Không có | Ghi chú |
|---|---|
| Bất kỳ bảng đo thời gian chạy, số instance, hay so sánh thực nghiệm | Slide lý thuyết, không có thực nghiệm |
| Công thức chuyển một công thức bất kỳ về CNF | Không xuất hiện trong 22 slide |
| Luật resolution (resolvent, refutation completeness) | "resolution" chỉ được **nêu tên** trong danh sách 5 hệ ở trang 5 |
| Compactness theorem, Herbrand theorem, mô hình Herbrand | Không xuất hiện |
| Tableau cho logic vị từ | Chỉ được nhắc như nội dung tương lai ở trang 12 |
| Định nghĩa hình thức của `theory`, của `T |= φ` | Thuộc bài trước của chuỗi; xem `_analysis_notes.md` §5 |
