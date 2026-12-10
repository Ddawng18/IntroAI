---
source: 8 tệp PDF trong IntroAI(tài liệu lớp học)
topics: [skill set, README, danh sách kỹ năng]
last_processed: 2026-12-09
---

# Skill Set — Cơ sở Trí tuệ nhân tạo (CSC14003)

Bộ **7 kỹ năng** mà một AI agent có thể thực thi dựa trên tri thức của nguồn 03.

## Danh sách kỹ năng

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 1 | [`phan-tich-tac-tu-va-peas`](phan-tich-tac-tu-va-peas/SKILL.md) | Đặc tả PEAS + phân loại môi trường theo 4 chiều → suy ra yêu cầu tác tử | Bắt đầu thiết kế hệ AI; đánh giá hệ AI đã có |
| 2 | [`chon-chien-luoc-tim-kiem`](chon-chien-luoc-tim-kiem/SKILL.md) | Chọn BFS/DFS/UCS/IDS/Bidirectional/Greedy/A\*/Weighted A\* có căn cứ | Đã có mô hình bài toán, cần chọn thuật toán |
| 3 | [`chon-thuat-toan-tim-kiem-cuc-bo`](chon-thuat-toan-tim-kiem-cuc-bo/SKILL.md) | Chọn HC/Random Restart/SA/GA/Local Beam + định nghĩa $x,N(x),f(x)$ + tinh chỉnh tham số | Bài toán tối ưu hoá, chỉ cần cấu hình cuối |
| 4 | [`giai-bai-toan-csp`](giai-bai-toan-csp/SKILL.md) | Mô hình hoá CSP + chọn lan truyền (FC/AC-3/MAC) + heuristic (MRV/degree/LCV) | Lập lịch, phân công, Sudoku, cấu hình |
| 5 | [`thiet-ke-ham-heuristic`](thiet-ke-ham-heuristic/SKILL.md) | Thiết kế $h$, kiểm admissible/consistent/dominance, đo bằng EBF | A\* chậm; cần chứng minh tối ưu; so sánh heuristic |
| 6 | [`cai-dat-minimax-alpha-beta`](cai-dat-minimax-alpha-beta/SKILL.md) | Cài Minimax + Alpha–Beta + depth limit + EVAL + quiescence + Expectimax | Xây AI cho game đối kháng |
| 7 | [`bieu-dien-va-chung-minh-logic`](bieu-dien-va-chung-minh-logic/SKILL.md) | Chuyển tri thức sang logic + chứng minh (bảng chân trị / chaining / resolution) + đánh giá soundness | Kiểm chứng lập luận; xây KB; phát hiện nguỵ biện |

## Chọn skill nào?

```text
Cần LÀM GÌ?
├── Đặc tả yêu cầu một hệ AI               → 1. phan-tich-tac-tu-va-peas
├── Giải bài toán có đường đi               → 2. chon-chien-luoc-tim-kiem
├── Giải bài toán tối ưu hoá cấu hình       → 3. chon-thuat-toan-tim-kiem-cuc-bo
├── Gán giá trị có ràng buộc                → 4. giai-bai-toan-csp
├── Làm A* nhanh hơn                        → 5. thiet-ke-ham-heuristic
├── Làm AI chơi game                        → 6. cai-dat-minimax-alpha-beta
└── Kiểm chứng / chứng minh lập luận        → 7. bieu-dien-va-chung-minh-logic
```

## Cây quyết định tổng quát (theo nguồn)

```text
Bài toán thuộc loại nào?
│
├── Cần chuỗi hành động để đạt mục tiêu
│   ├── Môi trường xác định, một tác tử       → 2. chon-chien-luoc-tim-kiem
│   └── Môi trường đối kháng, hai tác tử      → 6. cai-dat-minimax-alpha-beta
│
├── Cần một cấu hình/giải pháp cuối
│   ├── Có ràng buộc cứng   → 4. giai-bai-toan-csp
│   └── Chỉ có hàm mục tiêu → 3. chon-thuat-toan-tim-kiem-cuc-bo
│
├── Cần tri thức và suy luận
│   └── → 7. bieu-dien-va-chung-minh-logic
│
└── Chưa rõ yêu cầu → 1. phan-tich-tac-tu-va-peas (PEAS trước)
```

## Quan hệ phụ thuộc

```text
1. phan-tich-tac-tu-va-peas
        │ (xác định loại môi trường)
        ▼
2. chon-chien-luoc-tim-kiem ──────▶ 5. thiet-ke-ham-heuristic
        │                                   (làm sâu A*)
        ├──▶ 3. chon-thuat-toan-tim-kiem-cuc-bo
        ├──▶ 4. giai-bai-toan-csp
        └──▶ 6. cai-dat-minimax-alpha-beta  (dùng EVAL ~ heuristic)

7. bieu-dien-va-chung-minh-logic  — độc lập với 2–6
```

## Điều kiện tiên quyết chung

| Điều kiện | Vì sao |
|---|---|
| Hiểu 4 chiều môi trường | quyết định loại thuật toán phù hợp |
| Hiểu 6 thành phần bài toán tìm kiếm | thiếu thành phần nào thì không chọn được thuật toán |
| Biết phân biệt **đường đi** vs **cấu hình cuối** | quyết định tìm kiếm toàn cục vs cục bộ |
| Biết "hợp lệ" ≠ "đúng đắn" (valid vs sound) | cần cho skill 7 |

## Cảnh báo chung

1. **Không skill nào bảo đảm tối ưu** trừ khi điều kiện của nó được kiểm tra (BFS cần cost bằng; A\* cần admissible; Minimax cần 5 giả định).
2. **Không skill nào dạy "mẹo thi"** — nguồn không có đề thi/đáp án.
3. **7 điểm mâu thuẫn/lỗi của nguồn** (xem `../knowledge_base/_analysis_notes.md` §3) ảnh hưởng tới skill 5 (dominate) và skill 6 (alpha–beta) — các skill này **đã ghi rõ** cách xử lý đúng.
4. **Nguồn không có tài liệu tham khảo** — khi cần trích dẫn hàn lâm, phải dùng nguồn khác.

## Ma trận phủ

Xem [`_skill_coverage.md`](_skill_coverage.md).
