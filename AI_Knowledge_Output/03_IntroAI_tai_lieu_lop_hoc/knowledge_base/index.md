---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [index, mục lục, bản đồ tri thức]
last_processed: 2026-12-09
---

# Index — Cơ sở Trí tuệ nhân tạo (CSC14003)

## Mục lục theo bài giảng

| # | Topic | Tệp nguồn | Trang | Nội dung cốt lõi |
|---|---|---|---|---|
| 01 | [`topics/01_tong-quan-ai.md`](topics/01_tong-quan-ai.md) | `01_Tong_quan_AI.pdf` | 29 | Định nghĩa trí tuệ & AI; Turing test 1950; 4 cách tiếp cận; tác tử duy lý; PEAS; 4 chiều môi trường; 6 nền tảng liên ngành; lịch sử 1943→2022; lợi ích & thách thức |
| 02 | [`topics/02_bieu-dien-bai-toan-tim-kiem.md`](topics/02_bieu-dien-bai-toan-tim-kiem.md) | `02_Bieu_dien_bai_toan_tim_kiem.pdf` | 31 | 4 giai đoạn giải bài toán; 6 thành phần; 5 ví dụ mô hình hoá (vacuum, 8-puzzle, 8-queens, Hà Nội, Romania); state graph ≠ search tree; frontier/reached; 4 tiêu chí đánh giá |
| 03 | [`topics/03_chien-luoc-tim-kiem-toan-cuc.md`](topics/03_chien-luoc-tim-kiem-toan-cuc.md) | `03_Chien_luoc_tim_kiem_toan_cuc.pdf` | 45 | BFS, UCS, DFS, DLS, IDS, Bidirectional; Greedy, A\*, Weighted A\*; admissible, consistent; move ordering của frontier; bảng chọn thuật toán |
| 04 | [`topics/04_tim-kiem-cuc-bo.md`](topics/04_tim-kiem-cuc-bo.md) | `03_Local_Search_TV.pdf` | 51 | Local search; Hill Climbing + 3 biến thể; Random Restart; Simulated Annealing (Metropolis); Genetic Algorithm; Local Beam Search; 4 ví dụ đầy đủ |
| 05 | [`topics/05_csp.md`](topics/05_csp.md) | `04_CSP.pdf` | 25 | $CSP=\langle X,D,C\rangle$; tô màu, lịch thi, Sudoku, cryptarithmetic; node/arc consistency; AC-3; MRV, degree, LCV; FC, MAC; min-conflicts; cấu trúc đồ thị |
| 06 | [`topics/06_ham-heuristic.md`](topics/06_ham-heuristic.md) | `04_HeuristicFunction.pdf` | 17 | $h_1$/$h_2$ cho 8-puzzle; admissible, consistent, dominance; EBF $b^*$; relaxed problem; composite heuristic; PDB; learning heuristics |
| 07 | [`topics/07_minimax-alpha-beta.md`](topics/07_minimax-alpha-beta.md) | `04_MiniMax-Alpha-Beta.pdf` | 29 | Game tree; Minimax; giới hạn $O(b^d)$; horizon effect; Alpha–Beta; move ordering; quiescence; forward pruning; Expectimax |
| 08 | [`topics/08_suy-luan-chac-chan.md`](topics/08_suy-luan-chac-chan.md) | `05_Suy_luan_chac_chan.pdf` | 47 | KB; entailment vs inference; soundness; CNF/DNF; Horn; forward/backward chaining; resolution; SAT/DPLL/CDCL; FOL, skolemization, unification |

## Tra cứu nhanh

| Cần gì | Đi đâu |
|---|---|
| Thuật ngữ + viết tắt (7 nhóm) | [`glossary.md`](glossary.md) |
| Số liệu, hằng số, mốc thời gian | [`facts_and_data.md`](facts_and_data.md) |
| Q&A | [`faq.md`](faq.md) |
| Kiểm kê 8 tệp | [`_inventory.md`](_inventory.md) |
| 7 mâu thuẫn + 14 điểm mờ | [`_analysis_notes.md`](_analysis_notes.md) |
| Kiểm tra độ đầy đủ | [`_verification_report.md`](_verification_report.md) |
| Trích xuất thô | [`raw/pdf/`](raw/pdf/) |
| Chất lượng text layer | [`raw/_pdf_text_report.md`](raw/_pdf_text_report.md) |
| Skill set | [`../skill_set/README.md`](../skill_set/README.md) |

## Bản đồ khái niệm toàn môn

```text
CƠ SỞ TRÍ TUỆ NHÂN TẠO
│
├── 01. NỀN TẢNG
│   ├── Trí tuệ / AI / Turing test (1950)
│   ├── 4 cách tiếp cận: tư duy như người, hành động như người, tư duy hợp lý, HÀNH ĐỘNG HỢP LÝ ◀ môn học chọn
│   ├── Tác tử duy lý + PEAS + 4 chiều môi trường
│   ├── Nền tảng liên ngành (6) + lịch sử (1943→2022)
│   └── Lợi ích (5) ↔ Thách thức (5)
│
├── 02–03. TÌM KIẾM
│   ├── Mô hình hoá: S, s₀, A(s), Result, Goal, cost  (6 thành phần)
│   ├── Không thông tin: BFS · UCS · DFS · DLS · IDS · Bidirectional
│   ├── Có thông tin: Greedy · A* · Weighted A*
│   └── Heuristic: admissible · consistent · dominance · PDB · relaxed problem
│
├── 04. TÌM KIẾM CỤC BỘ
│   ├── Hill Climbing (+ Stochastic, First-Choice, Random Restart)
│   ├── Simulated Annealing (Metropolis, lịch nhiệt)
│   ├── Genetic Algorithm (cá thể, quần thể, crossover, mutation)
│   └── Local Beam Search (beam width K)
│
├── 05. CSP
│   ├── Mô hình: ⟨X, D, C⟩ + constraint graph
│   ├── Lan truyền: node consistency · arc consistency · AC-3
│   ├── Tìm kiếm: backtracking
│   ├── Heuristic: MRV · degree · LCV
│   ├── Lan truyền nâng cao: forward checking · MAC
│   └── Tự học: min-conflicts · cấu trúc đồ thị (cycle cutset)
│
├── 07. TRÒ CHƠI ĐỐI KHÁNG
│   ├── Minimax (MAX/MIN, truyền ngược)
│   ├── Alpha–Beta (α, β, 2 loại cutoff, move ordering)
│   ├── Giới hạn: depth limit, horizon effect, quiescence
│   └── Expectimax (nút CHANCE, kỳ vọng)
│
└── 08. LOGIC & SUY LUẬN
    ├── KB (facts + rules) · entailment ⊨ · inference ⊢
    ├── Ngữ nghĩa: model, tautology, satisfiable, validity, soundness
    ├── Dạng chuẩn: literal, clause, Horn, CNF, DNF, NNF
    ├── Suy diễn: forward chaining · backward chaining · resolution
    ├── SAT: DPLL (unit propagation, pure literal, branching) · CDCL
    └── FOL: constant, variable, predicate, function, quantifier
              → skolemization · unification · Clause Form
```

## Ma trận phủ tệp ↔ topic

| Tệp | Trang | Topic | Số mục trong section map |
|---|---|---|---|
| `01_Tong_quan_AI.pdf` | 29 | 01 | 25 |
| `02_Bieu_dien_bai_toan_tim_kiem.pdf` | 31 | 02 | 27 |
| `03_Chien_luoc_tim_kiem_toan_cuc.pdf` | 45 | 03 | 42 |
| `03_Local_Search_TV.pdf` | 51 | 04 | 42 |
| `04_CSP.pdf` | 25 | 05 | 24 |
| `04_HeuristicFunction.pdf` | 17 | 06 | 16 |
| `04_MiniMax-Alpha-Beta.pdf` | 29 | 07 | 27 |
| `05_Suy_luan_chac_chan.pdf` | 47 | 08 | 29 |
| **Tổng** | **274** | **8** | **232** |

## Chủ đề tự học

Ba tài liệu/mục được đánh dấu là **tự học** (không giảng trên lớp):

| Tài liệu / mục | Nội dung | Topic |
|---|---|---|
| `04_HeuristicFunction.pdf` (toàn bộ 17 trang) | Hàm heuristic — "Phần tự học" | 06 |
| `04_MiniMax-Alpha-Beta.pdf` (toàn bộ 29 trang) | Minimax và Alpha–Beta — "Phần tự học" | 07 |
| `04_CSP.pdf` trang 24–25 | Min-Conflicts; Cấu trúc đồ thị CSP — ghi "(tự học)" | 05 |
