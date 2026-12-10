---
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, 22 pages
topics: [glossary, thuật ngữ, ký hiệu, định nghĩa ngắn]
last_processed: 2026-12-10
---

# Glossary — Propositional and Predicate Logic IV

Định nghĩa ngắn, **bám sát nguyên văn** trang nguồn. Ký hiệu giữ nguyên như slide. Mỗi mục ghi trang xuất hiện đầu tiên và trang có phát biểu đầy đủ.

## Ký hiệu (Symbols)

| Ký hiệu | Nghĩa | Trang |
|---|---|---|
| `⊢` | `T ⊢ φ`: φ là **provable** từ theory T trong hệ chứng minh đang xét; với tableau, nghĩa là tồn tại contradictory tableau từ T với root `Fφ` | 5, 13 |
| `⊢` (không có T) | `⊢ φ` = provable từ theory rỗng (no axioms), như `⊢ ((p → q) → p) → p` | 8 |
| `|=` | `T |= φ`: φ **valid in T**; chỉ xuất hiện trong hai định lý ở trang 20 và 22, không được định nghĩa trong bài | 20, 22 |
| `⊗` | dấu đóng nhánh: nhánh chứa một cặp `T φ`, `Fφ` | 8 |
| `τ = ∪τn` | tableau là hợp của dãy finite tableau `τ0, τ1, …` | 10 |
| `φl` | công thức nhận được từ φ bằng unit propagation (ký hiệu bị làm phẳng khi trích xuất) | 3 |

## Thuật ngữ (Terms)

| Thuật ngữ | Định nghĩa (bám nguyên văn) | Trang |
|---|---|---|
| **agreement** | Entry E *agrees* với assignment v nếu `E = T φ` và `v(φ) = 1`, hoặc `E = Fφ` và `v(φ) = 0`; branch agrees nếu mọi entry trên đó agrees | 19 |
| **assignment** | Phép gán giá trị 0/1 cho propositional letters; trong completeness lemma: `v(p) = 1` nếu `Tp` có trên B, ngược lại `0` | 21 |
| **atomic tableau** | Một trong 12 cây mở rộng cơ sở, mỗi connective một cặp schema T/F (và `Tp`, `Fp` là lá) | 9 |
| **axiom (của T)** | Phần tử φ của theory T; được thêm vào nhánh bằng entry `T φ` (rule iii) | 10 |
| **binary tree** | Cấu trúc của tableau: cây nhị phân có nhãn là các entry | 6, 10 |
| **branch (nhánh)** | Đường đi từ root xuống một node trong tableau; tính chất contradictory/finished được định nghĩa theo nhánh | 13 |
| **branching** | Bước (5) của DPLL: chọn letter `p` chưa gán và chạy `DPLL(φ ∧ p)`, `DPLL(φ ∧ ¬p)` | 4 |
| **CNF formula** | Công thức dạng chuẩn hội (conjunction of clauses) — đối tượng của DPLL và của định nghĩa pure literal | 4 |
| **clause** | Tuyển của các literal; đơn vị thao tác của Horn-SAT và DPLL | 2 |
| **completeness** | Tính đầy đủ: mọi công thức **valid in T** đều provable từ T, `T |= φ ⇒ T ⊢ φ` | 5, 22 |
| **contradictory (branch)** | Nhánh chứa các entry `T φ` và `Fφ` với một φ nào đó | 13 |
| **contradictory (tableau)** | Tableau mà **mọi** nhánh đều contradictory | 13 |
| **countable language** | Giả thiết của mục tableau: tập P các propositional letters là countable, do đó mọi theory trên P là countable | 6 |
| **counterexample** | Model của theory mà tại đó φ sai; tableau là tìm kiếm có hệ thống phản ví dụ như vậy | 6, 8 |
| **DPLL** | Thủ tục quyết định SAT cho CNF: unit propagation → pure literal elimination → empty clause → empty formula → branching | 4 |
| **empty clause** | Mệnh đề không còn literal; sự xuất hiện của nó là điều kiện **not satisfiable** ở bước (3) của DPLL | 4 |
| **entry** | Công thức kèm dấu T/F, biểu thị giả định công thức đúng/sai trong một model | 8 |
| **finished (branch)** | Nhánh contradictory, hoặc mọi entry trên đó đã reduced và với mọi axiom φ của T nhánh chứa `T φ` | 13 |
| **finished (tableau)** | Tableau mà mọi nhánh đều finished | 13 |
| **Horn clause** | Mệnh đề chứa **nhiều nhất một** literal dương; dạng `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` | 2 |
| **Horn formula** | Hội của các Horn clause | 2 |
| **Horn-SAT** | Bài toán satisfiability của một Horn formula cho trước | 2 |
| **König's lemma** | Bổ đề về cây vô hạn phân nhánh hữu hạn: nếu cây vô hạn thì có nhánh vô hạn; được dùng để chứng minh tiền tố hữu hạn mâu thuẫn (không phát biểu trong bài) | 18 |
| **level** | Mức của node trong tableau; systematic tableau chọn entry "leftmost in the smallest level as possible" | 16 |
| **literal** | Propositional letter hoặc phủ định của nó; `l` trong thuật toán có thể là literal âm | 2, 4 |
| **model** | Phép gán làm mọi công thức của theory T đúng; "model of a theory T" dùng ở lemma trang 19 | 19 |
| **proof (formal)** | Đối tượng hữu hạn, xây từ axiom của theory, tìm được bằng thuật toán nếu T cho được bằng thuật toán | 5 |
| **pure literal** | Literal `l` **pure** trong CNF φ nếu `l` xuất hiện trong φ và literal đối lập không xuất hiện (bản in thiếu dấu phủ định — xem `_analysis_notes.md`) | 4 |
| **reduced (entry)** | Entry E reduced trên nhánh B nếu E xuất hiện trên B như root của một atomic tableau, tức đã được mở rộng | 13 |
| **refutation (tableau)** | Contradictory tableau từ T với root `T φ`; nếu tồn tại thì `T ⊢ ¬φ` | 13 |
| **root entry** | Entry tại gốc tableau; `Fφ` cho proof, `T φ` cho refutation | 10, 13 |
| **soundness** | Tính đúng: mọi công thức provable từ T đều valid in T, `T ⊢ φ ⇒ T |= φ` | 5, 20 |
| **systematic tableau** | Tableau dựng theo thủ tục 4 bước: chọn entry trái nhất ở mức nhỏ nhất chưa reduced, mở rộng mọi nhánh không mâu thuẫn, thêm `T φn` | 16 |
| **tableau** | Dãy finite tableau `τ0, τ1, …` (hữu hạn hoặc vô hạn) trong đó `τn+1` nhận được từ `τn` bằng (ii) hoặc (iii), `τ = ∪τn` | 10 |
| **tableau proof** | Contradictory tableau từ T với root `Fφ`; nếu tồn tại thì `T ⊢ φ` | 13 |
| **theory (T)** | Tập công thức (axiom) được dùng làm tiền đề; bài giảng dùng mà không định nghĩa hình thức | 5 |
| **unit clause** | Mệnh đề chứa **đúng một** literal; là "đơn vị" để lan truyền | 2 |
| **unit propagation** | Bước (2) của Horn-SAT và bước (1) của DPLL: gán 1 cho literal đơn vị, xoá mọi clause chứa nó, xoá literal đó khỏi các clause còn lại | 2, 4 |
| **valid in T** | `T |= φ`; định nghĩa hình thức không có trong 22 slide (thuộc bài trước của chuỗi) | 20, 22 |

## Ghi chú đọc

`p1, pn, φn, τn` đọc là `p₁`, `pₙ`, `φₙ`, `τₙ` (chỉ số dưới bị làm phẳng khi trích xuất). Các lỗi in "It it exists" (p. 13), "algoritm", "exponentional" (p. 4) xem `_analysis_notes.md` §4. Bảng trên **không** thay thế định nghĩa nguyên văn — phát biểu đầy đủ nằm trong mục "Định nghĩa & định lý" của topic tương ứng hoặc [`facts_and_data.md`](facts_and_data.md) §3.
