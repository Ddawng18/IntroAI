---
source: DPLL algorithm - Wikipedia.html (nguồn 01)
topics: [skill set, README, danh sách kỹ năng]
last_processed: 2026-12-09
---

# Skill Set — DPLL algorithm

Bộ **5 kỹ năng** mà một AI agent có thể thực thi dựa **hoàn toàn** trên tri thức của nguồn 01.

## Danh sách kỹ năng

| # | Skill | Làm được gì | Khi nào dùng |
|---|---|---|---|
| 1 | [`implement-dpll-solver`](implement-dpll-solver/SKILL.md) | Viết DPLL solver chạy được từ mã giả: unit propagation, pure literal, splitting, trích phép gán, kèm test | Cần một SAT solver cơ bản; cần baseline trước khi tối ưu; cần dạy/giải thích ở mức mã nguồn |
| 2 | [`design-branching-heuristic`](design-branching-heuristic/SKILL.md) | Thiết kế, cài hoán đổi, đo và so sánh các hàm `choose-literal` | Solver đã đúng nhưng chậm; cần chứng minh thực nghiệm "DPLL là một họ thuật toán" |
| 3 | [`trace-dpll-execution`](trace-dpll-execution/SKILL.md) | Dựng trace từng bước theo 5 quy tắc (`A`, `∙`, `Fail`) | Cần chứng minh SAT/UNSAT thủ công; debug solver; viết tài liệu giảng giải |
| 4 | [`select-sat-solving-approach`](select-sat-solving-approach/SKILL.md) | Chọn DPLL / CDCL / DPLL(T) / BDD / Stålmarck có căn cứ, kèm rủi ro | Bắt đầu dự án cần giải SAT/SMT; xem lại lựa chọn công cụ hiện tại |
| 5 | [`formalize-rewriting-procedure`](formalize-rewriting-procedure/SKILL.md) | Hình thức hoá một thủ tục viết lại thành hệ quy tắc sequent-style | Cần chứng minh tính đúng/đầy đủ; cần đặc tả hình thức để kiểm chứng |

## Chọn skill nào?

```text
Cần LÀM GÌ?
├── Viết solver                              → 1. implement-dpll-solver
├── Solver chạy được nhưng chậm              → 2. design-branching-heuristic
├── Cần biết "vì sao kết quả này"            → 3. trace-dpll-execution
├── Cần quyết định dùng công cụ/họ thuật toán nào → 4. select-sat-solving-approach
└── Cần đặc tả/chứng minh một thủ tục         → 5. formalize-rewriting-procedure
```

## Quan hệ phụ thuộc giữa các skill

```text
4. select-sat-solving-approach   (quyết định có tự cài hay không)
        │
        ▼
1. implement-dpll-solver          (bắt buộc đúng trước)
        │
        ├──▶ 2. design-branching-heuristic   (tối ưu sau khi đã đúng)
        └──▶ 3. trace-dpll-execution          (giải thích / kiểm chứng)

5. formalize-rewriting-procedure  (độc lập; dùng khi cần chứng minh)
```

## Điều kiện tiên quyết chung

| Điều kiện | Vì sao |
|---|---|
| Hiểu CNF và literal | mọi skill đều thao tác trên Φ và literal |
| Biết phân biệt "bắt buộc" (Propagate/Pure) và "lựa chọn" (Decide) | đây là điểm cốt lõi của DPLL |
| Biết DPLL là **họ** thuật toán, không phải một thuật toán | nếu không, không thể đánh giá hiệu năng đúng |

## Cảnh báo chung

1. **Không skill nào** trong bộ này đủ để xây một SAT solver hiệu năng cao. Nguồn chỉ mô tả DPLL cổ điển; CDCL chỉ được nêu khái niệm (xem `select-sat-solving-approach`).
2. **Không skill nào** cung cấp công thức branching heuristic cụ thể — nguồn không có. Danh sách ứng viên trong `design-branching-heuristic` là **đề xuất của người biên soạn**, đánh dấu rõ.
3. Nguồn **không** cung cấp mã nguồn; mọi hiện thực đều suy ra từ mã giả (5 dòng lệnh + 2 vòng `while`).

## Ma trận phủ

Xem [`_skill_coverage.md`](_skill_coverage.md) — ánh xạ mọi kỹ năng/quy trình/quy tắc trong nguồn → skill tương ứng.
