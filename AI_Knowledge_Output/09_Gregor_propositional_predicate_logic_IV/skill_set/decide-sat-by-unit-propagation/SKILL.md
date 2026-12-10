---
name: decide-sat-by-unit-propagation
description: Decide propositional satisfiability with the two procedures of Gregor's lecture IV — the three-step Horn-SAT algorithm (pages 2–3) and the five-step DPLL algorithm for CNF (page 4) — and return a verdict plus a total assignment. Use when you must decide SAT/UNSAT of a clause set by hand or in code, when you must explain why a formula is satisfiable, or when you must check that a solver's answer matches the source's algorithms. Trigger on "is this Horn formula satisfiable", "run unit propagation", "DPLL on this CNF", "why does assigning 0 to all remaining variables work".
source: VPL04.pdf, Petr Gregor (KTIML MFF UK), "Propositional and Predicate Logic — IV", WS 2026/2027, pages 2–4
topics: [Horn-SAT, unit propagation, pure literal, DPLL, satisfiability, assignment]
last_processed: 2026-12-10
---

# Mục tiêu (Objective)

Given a propositional formula in clause form, decide **satisfiable / not satisfiable** using only the two procedures of the source: the three-step Horn-SAT algorithm when the formula is Horn (p. 2), and `DPLL(φ)` when it is general CNF (p. 4). Output the verdict, the sequence of rule applications that produced it, and — when satisfiable — a total assignment `v` that the caller can check against the original clauses.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / when not to use)

**Dùng khi:** cần quyết định SAT cho một tập mệnh đề nhỏ, bằng tay hoặc bằng hiện thực đơn giản; cần giải thích **vì sao** một công thức thoả được theo đúng các bước của nguồn; cần đối chiếu kết quả solver với hành vi bài giảng mô tả; cần kiểm tra một công thức có phải Horn trước khi chọn thuật toán.

**KHÔNG dùng khi:** cần chứng minh **validity** hoặc chứng minh hình thức (dùng [`build-tableau-proof`](../build-tableau-proof/SKILL.md)); cần suy luận meta về `⊢`/`|=` (dùng [`use-soundness-and-completeness`](../use-soundness-and-completeness/SKILL.md)); cần hiệu năng công nghiệp (nguồn chỉ có "exponential time in the worst case" cho DPLL p. 4, linear/quadratic cho Horn-SAT p. 3; không có CDCL, học mệnh đề, heuristic chọn biến); công thức **không** ở clause form (nguồn không mô tả chuyển CNF).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Tập mệnh đề (clause set) của φ | ✔ | mỗi mệnh đề là tập literal; nếu đầu vào là công thức tuỳ ý, phải có dạng clause form từ trước |
| 2 | Biết φ có phải Horn hay không (hoặc cho phép kiểm tra) | ✔ | Horn = mỗi mệnh đề có **nhiều nhất một** literal dương (p. 2) |
| 3 | Quy ước in kết quả (bảng bước / log) | ✖ | mặc định bảng markdown |
| 4 | Thứ tự chọn biến cho DPLL | ✖ | nếu không nêu, phải ghi rõ thứ tự đã dùng, vì kết quả trace phụ thuộc nó |

# Định nghĩa & ký hiệu (Definitions & notation)

- **unit clause**: "a clause containing a single literal" (p. 2).
- **Horn clause**: "a clause containing at most one positive literal", viết `¬p1 ∨ ··· ∨ ¬pn ∨ q ∼ (p1 ∧ ··· ∧ pn) → q` (p. 2).
- **Horn formula**: "a conjunction of Horn clauses" (p. 2). **Horn-SAT**: "the problem of satisfiability of a given Horn formula" (p. 2).
- **unit propagation**: bước (2) của Horn-SAT, cũng là bước (1) của DPLL (p. 2, p. 4).
- **pure literal**: literal `l` mà `l` xuất hiện và `¬l` **không** xuất hiện trong φ hiện tại (p. 4 — bản in mất dấu phủ định, xem `_analysis_notes.md` §5.2).
- `φ ∧ p`, `φ ∧ ¬p`: công thức sau khi thêm literal đơn vị `p` / `¬p` (p. 4).
- `v(l) = 1`: literal `l` đúng dưới `v`; với `l = ¬r` nghĩa là `v(r) = 0`.

# Quy trình từng bước (Step-by-step procedure)

## Bước 0 — Chuẩn hoá và phân loại

1. Viết φ thành danh sách mệnh đề; mỗi mệnh đề là tập literal. Nếu đầu vào chưa ở clause form, **dừng** và yêu cầu clause form (nguồn không có bước chuyển đổi).
2. Đếm số literal dương trong từng mệnh đề. Nếu **mọi** mệnh đề có ≤ 1 literal dương → φ là Horn formula → đi **nhánh A**. Ngược lại → **nhánh B**.
3. Ghi lại φ gốc để kiểm chứng kết quả ở bước cuối.

## Nhánh A — Horn-SAT (p. 2–3)

1. **(1) Kiểm tra cặp unit clause đối lập.** Nếu φ chứa hai unit clause `l` và `¬l` → **not satisfiable**, dừng. (Bản in ghi "l and l"; đọc đúng là `l` và `¬l` — p. 2, `_analysis_notes.md` §5.1.)
2. **(2) Unit propagation.** Nếu φ chứa unit clause `l`: gán 1 cho `l`; xoá mọi mệnh đề chứa `l`; xoá `¬l` khỏi mọi mệnh đề còn lại; **quay lại đầu bước 2** (repeat from the start). Lặp tới khi không còn unit clause.
3. **(3) Kết luận satisfiable.** Không còn unit clause → gán **0** cho mọi propositional variable còn lại → φ thoả mãn, dừng. Cơ sở: mọi mệnh đề còn lại của một Horn formula đều chứa ít nhất một literal âm (p. 3).
4. Ghi lại model: các literal đã gán 1 ở bước 2 + các biến còn lại gán 0 ở bước 3.

## Nhánh B — DPLL (p. 4)

1. **(1) Unit propagation** tới khi hết unit clause (như A.2).
2. **(2) Pure literal elimination**: trong khi φ còn literal `l` với `¬l` không xuất hiện: gán 1 cho `l`, xoá mọi mệnh đề chứa `l`, lặp.
3. **(3)** Nếu φ chứa **empty clause** → **not satisfiable**, dừng.
4. **(4)** Nếu φ **không còn mệnh đề nào** → **satisfiable**, dừng.
5. **(5) Branching**: chọn một propositional letter `p` chưa gán; chạy đệ quy `DPLL(φ ∧ p)` và `DPLL(φ ∧ ¬p)`. Nếu một nhánh SAT thì φ SAT; nếu cả hai UNSAT thì φ UNSAT.
6. Ghi thứ tự biến đã chọn — không có nó thì trace không tái lập được.

## Bước cuối — Kiểm chứng

1. Nếu SAT: thay `v` vào **φ gốc**, kiểm tra từng mệnh đề đúng.
2. Nếu UNSAT (nhánh A): xác nhận đã gặp cặp unit clause đối lập.
3. Nếu UNSAT (nhánh B): xác nhận mọi nhánh branching đã đóng bằng empty clause.
4. Ghi rõ **bước nào** kết luận, để người đọc tái lập.

# Quy tắc & ràng buộc (Rules & constraints)

| # | Ràng buộc | Căn cứ |
|---|---|---|
| 1 | Chỉ kết luận "not satisfiable" ở bước (1) khi có **cặp** unit clause đối lập | p. 2 |
| 2 | Unit propagation phải xoá **ba** thứ: literal khỏi mệnh đề khác, mệnh đề chứa literal, và lặp lại từ đầu | p. 2 |
| 3 | Chỉ được gán 0 cho "all remaining propositional variables" ở bước (3) **khi φ là Horn formula** | p. 3 |
| 4 | DPLL chỉ kết luận SAT khi φ **không còn mệnh đề**, không phải khi "hết unit clause" | p. 4 |
| 5 | Pure literal chỉ được xoá khi literal đối lập **không** xuất hiện | p. 4 |
| 6 | Không đưa bước "chuyển CNF" vào quy trình — nguồn không có | p. 2–4 |
| 7 | Mọi kết luận phải kèm số bước và tên bước đã áp dụng | yêu cầu kiểm chứng |

# Ví dụ (input → output) (Example)

**Input (Horn, từ nguồn, p. 3):** `(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ (¬r ∨ ¬s) ∧ (¬t ∨ s) ∧ s`.

| Bước | Quy tắc | Trạng thái φ | Ghi chú |
|---|---|---|---|
| 1 | unit propagation (`s`) | `(¬p ∨ q) ∧ (¬p ∨ ¬q ∨ r) ∧ ¬r` | `v(s) = 1` |
| 2 | unit propagation (`¬r`) | `(¬p ∨ q) ∧ (¬p ∨ ¬q)` | `v(¬r) = 1`, tức `v(r) = 0` |
| 3 | kết luận SAT | ∅ | `v(p) = v(q) = v(t) = 0` |

Kết quả: **satisfiable**, `v(s) = 1, v(r) = 0, v(p) = v(q) = v(t) = 0` (p. 3). Kiểm chứng lại: mệnh đề `¬t ∨ s` đúng vì `v(s) = 1`; `¬r ∨ ¬s` đúng vì `v(r) = 0`.

**Input (Horn, UNSAT):** `(p) ∧ (¬p)` → bước A.1 thấy cặp unit clause `p`, `¬p` → **not satisfiable**.

**Input (DPLL, UNSAT):** `(p ∨ q) ∧ (¬p) ∧ (¬q)` → unit propagation `¬p` cho `(q)`, `(¬q)`; tiếp tục thấy cặp đối lập trong nhánh CNF → empty clause → **not satisfiable** (p. 4).

# Lỗi thường gặp & cách xử lý (Common errors)

| # | Lỗi | Cách xử lý |
|---|---|---|
| 1 | Đọc nguyên văn bước (1) "l and l" và kết luận mọi cặp unit clause đều mâu thuẫn | Chỉ cặp `l`, `¬l` mới mâu thuẫn (p. 2) |
| 2 | Gán 0 cho mọi biến còn lại trên công thức **không Horn** | Kiểm tra Horn trước; nếu không Horn, dùng DPLL |
| 3 | Dừng unit propagation khi "không thấy unit clause ở đầu danh sách" | Phải lặp lại từ đầu sau mỗi phép gán (p. 2) |
| 4 | Kết luận SAT ở DPLL khi chỉ hết unit clause | DPLL cần φ rỗng; nếu không, kiểm tra empty clause rồi branching (p. 4) |
| 5 | Bỏ qua pure literal rồi branch, trace dài hơn cần thiết | Pure literal elimination chạy trước các test (p. 4) |
| 6 | Báo SAT mà không thay lại vào φ gốc | Luôn kiểm chứng ở bước cuối |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Luận điểm "Horn hay không Horn" được nêu, kèm số literal dương lớn nhất trong một mệnh đề.
- [ ] Mỗi bước ghi rõ quy tắc đã áp dụng và literal làm điều kiện.
- [ ] Nếu SAT: assignment cuối làm **mọi** mệnh đề của φ gốc đúng (đã kiểm tra từng mệnh đề).
- [ ] Nếu UNSAT (Horn): chỉ ra cặp unit clause đối lập cụ thể.
- [ ] Nếu UNSAT (DPLL): chỉ ra empty clause đã xuất hiện trên mọi nhánh.
- [ ] Trace tái lập được: chạy lại với cùng φ và cùng thứ tự biến cho cùng dãy bước.
- [ ] Không có khẳng định nào vượt quá p. 2–4 (ví dụ không viện dẫn CDCL hay học mệnh đề).

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/01_satisfiability-horn-sat.md`](../../knowledge_base/topics/01_satisfiability-horn-sat.md) — bốn định nghĩa, thuật toán 3 bước, trace, Observation/Corollary.
- [`../../knowledge_base/topics/02_satisfiability-dpll-algorithm.md`](../../knowledge_base/topics/02_satisfiability-dpll-algorithm.md) — pure literal, 5 bước DPLL, Note độ phức tạp.
- [`../../knowledge_base/glossary.md`](../../knowledge_base/glossary.md) — unit clause, Horn clause, pure literal, empty clause.
- [`../../knowledge_base/facts_and_data.md`](../../knowledge_base/facts_and_data.md) — bảng số bước và các chuỗi nguyên văn.
- [`../../knowledge_base/_analysis_notes.md`](../../knowledge_base/_analysis_notes.md) §5.1–5.2 — vì sao hai định nghĩa phải đọc là `l`/`¬l`.

# Nguồn gốc (Provenance)

- `VPL04.pdf`, Petr Gregor (KTIML MFF UK), WS 2026/2027, **trang 2–4**; bản trích xuất: [`raw/pdf/gregor_logic_IV.md`](../../knowledge_base/raw/pdf/gregor_logic_IV.md).
- Thuật toán 3 bước, Observation, Corollary, Note (p. 2–3) và `Algorithm DPLL(φ)` (p. 4) dùng **nguyên văn**; "Bước 0" và "Bước cuối" là phần kiểm chứng do người biên soạn thêm, không có nội dung toán học mới.
