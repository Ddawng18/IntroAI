---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [faq, câu hỏi đáp, giải thích, giới hạn của nguồn]
last_processed: 2026-12-10
---

# FAQ — Propositional and Predicate Logic IV

22 câu hỏi suy ra **trực tiếp** từ 22 slide. Câu trả lời ngắn, kèm trang; chỗ nguồn không nói thì ghi rõ.

### 1. Horn clause là gì?

Mệnh đề chứa **nhiều nhất một** literal dương (p. 2). Dạng tương ứng với implication được slide in là `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` (p. 2); dấu `∼` không được định nghĩa.

### 2. Vì sao bước (3) của Horn-SAT kết luận "satisfied" khi gán 0 cho mọi biến còn lại?

Vì φ là **Horn formula**: mọi mệnh đề còn lại đều chứa ít nhất một literal âm, nên gán 0 cho tất cả biến còn lại làm mọi literal âm đúng (p. 3, chứng minh Corollary).

### 3. Khi nào thuật toán Horn-SAT kết luận "not satisfiable"?

Ở bước (1), khi φ chứa một cặp unit clause mâu thuẫn (p. 2). Bản in hiển thị "a pair of unit clauses l and l" — dấu phủ định của literal thứ hai bị mất khi trích xuất, xem [`_analysis_notes.md`](_analysis_notes.md) §5.1.

### 4. Unit propagation là gì?

Bước (2) của Horn-SAT (p. 2) và bước (1) của DPLL (p. 4): gán 1 cho literal đơn vị `l`, xoá mọi mệnh đề chứa `l`, xoá `l` khỏi mọi mệnh đề còn lại, rồi lặp lại.

### 5. Observation ở trang 3 nói gì và vì sao quan trọng?

"Nếu φl là công thức nhận được từ φ bằng unit propagation thì φl satisfiable khi và chỉ khi φ satisfiable" (p. 3). Đây là **toàn bộ** nền tảng ngữ nghĩa cho tính đúng của bước (2) trong Horn-SAT (p. 3, Corollary).

### 6. Horn-SAT chạy nhanh không?

Cài đặt trực tiếp: **quadratic** (p. 3). Với biểu diễn bộ nhớ thích hợp: **linear** theo độ dài φ (p. 3). Nguồn không nêu cấu trúc dữ liệu cụ thể.

### 7. Pure literal là gì?

Literal `l` là pure trong CNF φ nếu `l` xuất hiện trong φ và literal **đối lập** không xuất hiện (p. 4). Bản in ghi "`l` occurs in φ and `l` does not occur in φ", tức mất dấu phủ định ở literal thứ hai — đọc đúng phải là `l` và `¬l` (p. 4).

### 8. DPLL gồm những bước nào?

Năm bước: (1) unit propagation, (2) pure literal elimination, (3) empty clause ⇒ not satisfiable, (4) không còn mệnh đề ⇒ satisfiable, (5) chọn letter `p` chưa gán và chạy đệ quy `DPLL(φ ∧ p)`, `DPLL(φ ∧ ¬p)` (p. 4).

### 9. DPLL có luôn dừng không?

Nguồn **không** đưa lập luận dừng; chỉ nêu "correctness is easy to verify" và "exponential time in the worst case" (p. 4). Trên thực tế mỗi lời gọi đệ quy cố định thêm một letter, nhưng đó là suy luận của người đọc, không phải câu của nguồn. `[KHÔNG RÕ: nguồn không nêu lập luận dừng]`

### 10. `T ⊢ φ` nghĩa là gì?

φ là **provable** từ theory T (p. 5). Với tableau: tồn tại một contradictory tableau từ T với root `Fφ` (p. 13).

### 11. Sound và complete khác nhau thế nào?

Sound: mọi công thức provable từ T đều valid in T (p. 5), tức `T ⊢ φ ⇒ T |= φ` (p. 20). Complete: mọi công thức valid in T đều provable từ T (p. 5), tức `T |= φ ⇒ T ⊢ φ` (p. 22).

### 12. Entry là gì, T và F nghĩa là gì?

Entry là một công thức kèm dấu T/F, biểu thị giả định công thức đó **đúng** (T) hoặc **sai** (F) trong một model; nếu giả định đúng thì nó cũng đúng cho các entry bên dưới phát sinh từ nó (p. 8).

### 13. Có bao nhiêu atomic tableau?

**12** schema: `Tp`, `Fp` (lá), và một cặp T/F cho mỗi connective `¬`, `∧`, `∨`, `→`, `↔` (p. 9). Mỗi schema nói cách mở rộng một entry thành các entry con — một nhánh hoặc hai nhánh.

### 14. Tableau từ theory T được dựng thế nào?

Ba quy tắc: (i) bắt đầu bằng một node mang entry bất kỳ; (ii) với entry E trên nhánh B, nối atomic tableau của E vào cuối B; (iii) với axiom φ của T, nối entry `T φ` vào cuối nhánh bất kỳ (p. 10).

### 15. Khi nào một nhánh là "finished"?

Khi nó contradictory, **hoặc** mọi entry trên nó đã reduced và nó chứa `T φ` cho mọi axiom φ của T (p. 13).

### 16. Tableau proof và tableau refutation khác nhau ở đâu?

Proof của φ: contradictory tableau với root `Fφ`, ký hiệu `T ⊢ φ`. Refutation của φ: contradictory tableau với root `T φ`, tức `T ⊢ ¬φ` (p. 13).

### 17. Vì sao một finished tableau có thể vô hạn?

Vì điều kiện finished là **cục bộ** theo từng nhánh, không đòi hỏi cây hữu hạn; ví dụ trang 15(b) có nhánh trái nhất vô hạn, không mâu thuẫn, cho model duy nhất của `T = {pn+1 → pn | n ∈ N}` làm `p0` sai (p. 15).

### 18. Systematic construction chọn entry nào để mở rộng?

Entry **trái nhất** ở **mức nhỏ nhất** chưa reduced trên một nhánh không mâu thuẫn; mở rộng nó trên **mọi** nhánh không mâu thuẫn đi qua nó; sau đó thêm `T φn` (axiom thứ n) vào mọi nhánh không mâu thuẫn chưa chứa nó (p. 16).

### 19. Vì sao chứng minh bằng systematic tableau là hữu hạn?

Vì mọi systematic tableau đều finished (p. 17), và mọi contradictory tableau đều có một tiền tố hữu hạn đã contradictory (p. 18, dùng König's lemma); trong khi dựng chỉ mở rộng các nhánh **không** mâu thuẫn, nên khi tableau đã contradictory thì việc dựng dừng (p. 18, Corollary).

### 20. Làm sao lấy phản ví dụ (countermodel) từ một tableau?

Nếu B là nhánh **không** mâu thuẫn của một **finished** tableau, đặt `v(p) = 1` nếu `Tp` có trên B và `0` nếu không; khi đó B agrees với v, nên v làm sai công thức ở root nếu root là `Fφ`, và làm đúng mọi axiom của T (p. 21, p. 22).

## Câu hỏi về phạm vi nguồn

### 21. Bài này có dạy resolution, compactness, Herbrand không?

**Không.** "resolution" chỉ xuất hiện một lần trong danh sách 5 hệ tính toán ở p. 5; không có luật resolution, không có resolvent. Compactness, Herbrand, mô hình Herbrand, chuyển CNF đều **không** có trong 22 slide (xem [`facts_and_data.md`](facts_and_data.md) §6).

### 22. Vì sao KB không định nghĩa `T |= φ`?

Vì nguồn không định nghĩa: `|=` chỉ xuất hiện trong hai định lý ở p. 20 và p. 22; định nghĩa hình thức thuộc bài trước của chuỗi (xem `_analysis_notes.md` §5.7).

> Ghi chú: 20 câu đầu là phần chính (nội dung bài giảng); hai câu 21–22 ghi rõ **giới hạn phạm vi** để tránh gán nội dung ngoài nguồn.
