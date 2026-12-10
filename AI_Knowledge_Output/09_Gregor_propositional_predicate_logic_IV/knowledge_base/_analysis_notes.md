---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [analysis, phân tích nguồn, điểm mờ, lỗi trích xuất, quyết định biên soạn]
last_processed: 2026-12-10
---

# Analysis Notes — Propositional and Predicate Logic IV

Cấu trúc nguồn, chất lượng trích xuất, **sổ đăng ký điểm mờ**, quyết định biên soạn. Đọc §5 trước khi trích dẫn bất kỳ công thức nào.

## 1. Giải phẫu nguồn (Source anatomy)

| Trang | Mục (header của slide) | Nội dung |
|---|---|---|
| 1 | — | Trang tiêu đề: tên bài, tác giả, đơn vị, học kỳ |
| 2–3 | Satisfiability — Horn-SAT | 4 định nghĩa + thuật toán 3 bước + trace + Observation/Corollary |
| 4 | Satisfiability — DPLL algorithm | pure literal + mã giả 5 bước + Note |
| 5 | Proof systems — Formal proof systems | định nghĩa chứng minh hình thức + sound/complete + 5 hệ |
| 6–8 | Tableau method — Introduction | countable, 3 đặc điểm, 2 ví dụ mở đầu + giải thích |
| 9–12 | Tableau method — Tableaux | 12 atomic tableau; định nghĩa tableau; dựng; convention |
| 13–15 | Tableau method — Proof | proof/refutation; 3 ví dụ |
| 16–18 | Tableau method — Systematic tableaux | 4 bước; 2 Proposition; Corollary |
| 19–20 | Soundness and completeness — Soundness | agreement; Lemma; Theorem |
| 21–22 | Soundness and completeness — Completeness | Lemma; Theorem |

Footer giống nhau trên 22 trang: `Petr Gregor (KTIML MFF UK) Propositional and Predicate Logic - IV WS 2026/2027 N / 22`. Đây là **bài IV** của chuỗi; các bài trước (không có trong nguồn) đã định nghĩa `theory`, `|=`, `valid`, có thể cả `⊢`.

## 2. Chất lượng trích xuất

pypdf, 22/22 trang có lớp văn bản, 15.768 ký tự (`_inventory.md`). Công thức là **text** (tốt để chép nguyên văn) nhưng **mất cấu trúc hình học**: mất dấu phủ định trên literal, mất chỉ số dưới, mất bố cục nhiều cột, mất hình dạng cây. Ký hiệu đọc được: `¬`, `∧`, `∨`, `→`, `↔`, `⊢`, `⊗`, `∈`, `∼`.

## 3. Hư hỏng do trích xuất (Extraction damage)

| # | Trang | Hiện tượng | Hệ quả |
|---|---|---|---|
| D1 | 2, 4 | **Mất dấu phủ định trên literal** ("unit clauses l and l"; "l occurs … and l does not occur") | Đọc nguyên văn thì định nghĩa/thuật toán **vô nghĩa**; phải đọc `l` và `¬l` (§5.1–5.2) |
| D2 | 7, 11, 14, 15 | **Cây tableau bị làm phẳng**: node của nhiều cây/cành trên cùng dòng, ví dụ `F ((¬q ∨ p) → p)F (((p → q) → p) → p)` | Không đọc được nhánh nào là B1/B2/B3; chỉ dùng kết luận văn xuôi (§5.4) |
| D3 | 3, 9, 15 | **Chỉ số dưới bị làm phẳng**: `p1`, `pn`, `φl`, `τn`, `Fp0`, `pn+1` | Đọc `p₁`, `pₙ`, `φl`, `τₙ`, `F p₀`, `p_{n+1}` |
| D4 | 3, 21 | **Bố cục nhiều dòng bị dồn**: trace 3 dòng; `v(p)` hai nhánh | Chỉ đọc nội dung, không đọc bố cục (§5.6) |
| D5 | 9 | **Vị trí tách nhánh của schema `↔`** bị mất | Bảng 12 schema ghi "grouping as in the extracted text" + `[KHÔNG RÕ]` (§5.5) |
| D6 | 14 | Nhãn `B1`, `B2`, `B3` rời cuối khối văn bản | Không ánh xạ được nhãn → nhánh (§5.4) |

## 4. Lỗi in của bản gốc (typos, không phải lỗi trích xuất)

| # | Trang | In là | Đọc là |
|---|---|---|---|
| T1 | 4 | "algoritm", "exponentional" | "algorithm", "exponential" |
| T2 | 6 | "a model of theory is which φ is false" | "in which" |
| T3 | 13 | "It it exists" | "If it exists" |
| T4 | 20 | "a model v of the theory T if which φ is false" | "in which" |
| T5 | 5 | "If T is "given algorithmically"." (ngoặc kép lồng, thiếu đóng) | giữ nguyên |

## 5. Sổ đăng ký `[KHÔNG RÕ]` (Uncertainty register)

Tám **chủ đề mờ**; mười hai thẻ `[KHÔNG RÕ]` trong 6 topic.

### 5.1 Bước (1) Horn-SAT — p. 2
Nguyên văn: "if φ contains a pair of unit clauses l and l, then it is not satisfiable". Hai unit clause **cùng** literal không mâu thuẫn; chỉ `l`, `¬l` mới làm φ bất khả thoả ⇒ dấu gạch trên `l` thứ hai bị mất (D1). **Không** đọc nguyên văn.

### 5.2 Pure literal — p. 4
Nguyên văn: "A literal l is pure in a CNF formula φ if l occurs in φ and l does not occur in φ." Tự mâu thuẫn: đọc nguyên văn thì **không literal nào pure** và bước (2) DPLL không bao giờ chạy ⇒ literal thứ hai là `¬l` (D1).

### 5.3 Ký hiệu `φl` — p. 3
"Let φl be the proposition obtained from φ by unit propagation." Không phân biệt được `φ′`, `φ_l`, `φ^l`. Giữ nguyên khi trích dẫn; ý nghĩa rõ từ ngữ cảnh.

### 5.4 Bố cục cây tableau — p. 7, 11, 14, 15
D2 + D6: p. 14 có ba nhãn B1/B2/B3 nhưng không rõ nhánh nào. Chỉ dùng **kết luận văn xuôi**: p. 8 (cây trái là proof của `((p → q) → p) → p`, cây phải là finished tableau cho `(¬q ∨ p) → p`); p. 14 (B1 contradictory, B2 finished, B3 unfinished); p. 15 (`T ⊢ ψ`). Riêng p. 14 (a) và (b) có hai root khác nhau — không chắc chúng thuộc cùng một hình hay hai hình ghép.

### 5.5 Điểm tách nhánh của `↔` — p. 9
D5: bảng 12 schema giữ đúng thứ tự dòng của lớp văn bản và đánh dấu `[KHÔNG RÕ]`; **không** tự ý gán lại nhánh.

### 5.6 Định nghĩa `v(p)` — p. 21
`v(p) = { 1 if Tp occurs on B, 0 otherwise` — bố cục ngoặc nhọn hai nhánh bị dồn một dòng (D4). Nội dung không mơ hồ, chỉ bố cục mờ.

### 5.7 `theory` và `valid in T` — p. 5, 20, 22
Nguồn dùng `theory`, "valid in T", `|=` mà không định nghĩa (bài IV của chuỗi). **Không** bổ sung định nghĩa ngoài nguồn.

### 5.8 Lập luận dừng của DPLL — p. 4
Chỉ có "correctness is easy to verify" và "exponential time in the worst case"; không chứng minh dừng. Không gán cho nguồn một chứng minh dừng.

## 6. Khoảng trống tri thức (Content gaps)

| Thiếu | Hệ quả |
|---|---|
| Định nghĩa `theory`, `|=`, `valid` | Hai định lý không thể phát biểu **tự đủ** nếu chỉ dùng nguồn |
| Chuyển CNF / clause form | Horn-SAT và DPLL **giả định** clause form; KB chỉ ghi nhận giả định |
| Chứng minh König's lemma | Viện dẫn ở p. 18, không phát biểu trong bài |
| Định nghĩa "level" của node | Dùng ở p. 16, định nghĩa ngầm |
| Tableau logic vị từ | Chỉ được nhắc ở p. 12 như nội dung tương lai |

## 7. Bẫy nội dung ngoài nguồn (Attractor traps)

| Chủ đề | Thực tế trong 22 slide | Bằng chứng |
|---|---|---|
| **Resolution** | Chỉ là **một tên** trong danh sách 5 hệ | p. 5: "tableaux methods, resolution, Hilbert systems, Gentzen systems, natural deduction systems" |
| **CNF conversion / Tseitin** | Không có; "CNF formula" chỉ là **đầu vào** của DPLL | p. 4 |
| **Compactness** | Không có | không trang nào |
| **Herbrand / mô hình Herbrand** | Không có | không trang nào |

⇒ Không có skill resolution; xem `skill_set/_skill_coverage.md` §4.

## 8. Quyết định biên soạn (Editorial decisions)

1. **Chia 6 topic** theo mục của nguồn: 01 (p. 2–3), 02 (p. 4), 03 (p. 5), 04 (p. 6–12), 05 (p. 13–18), 06 (p. 19–22); mỗi topic 600–1.100 từ.
2. **Giữ nguyên ký hiệu**, kể cả `∼`, `φl`, `Fp0`; chỗ bất thường được ghi chú tại chỗ thay vì "sửa".
3. **Định nghĩa & định lý** nằm trong mục riêng của từng topic, chép nguyên văn + `(p. N)`, không rút gọn điều kiện (giữ đủ hai vế của finished, đủ 5 bước DPLL).
4. **Không thêm** ví dụ, số liệu, thuật toán ngoài nguồn; nhận xét biên soạn đều được đánh dấu.
5. **3 skill**, chỉ dựa trên quy trình **có thật**: unit propagation (p. 2–4), dựng tableau (p. 6–18), soundness/completeness (p. 19–22).

## 9. Kiểm tra phủ (Coverage check)

p. 1 metadata (bảng trang ở `index.md`); p. 2–3 → topic 01; p. 4 → 02; p. 5 → 03; p. 6–12 → 04; p. 13–18 → 05; p. 19–22 → 06. Không trang nào bị bỏ, không topic nào thiếu trang nguồn.
