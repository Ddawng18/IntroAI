---
name: build-classical-planner
description: Model a deterministic planning problem in STRIPS/ADL/PDDL, pick the right planner (forward/progression, backward/regression, POP, GRAPHPLAN, SATPLAN), and validate the resulting plan (applicability, causal links, threats, open preconditions). Use when a task asks for an ordered or partially ordered sequence of actions that reaches a goal in a fully observable, deterministic, finite, static, discrete domain.
---

# build-classical-planner

# Mục tiêu (Objective)

Biến một yêu cầu "làm sao để đạt X" thành một **bài toán lập kế hoạch cổ điển** có thể giải và **kiểm chứng** được, theo đúng ngôn ngữ và ngữ nghĩa của AIMA Chapter 11:

1. Chốt rằng bài toán thuộc **classical planning environments** (fully observable, deterministic, finite, static, discrete) — nếu không, dừng và chuyển hướng (xem mục "Khi nào dùng").
2. Viết **domain** (predicates, objects, action schemas với precondition/effect, add list/delete list) và **problem** (Init, Goal) theo STRIPS hoặc ADL.
3. **Chọn planner** có cơ sở: forward (progression), backward (regression), partial-order (POP), GRAPHPLAN, hay SATPLAN.
4. **Kiểm tra plan hợp lệ**: mô phỏng ngữ nghĩa STRIPS từng bước; với POP kiểm tra ordering không cycle, không open precondition, mọi **causal link** không bị **threat/conflict**.
5. Trả về plan (total-order hoặc partial-order + số linearization) kèm heuristic/complexity đã dùng và các giả định đã commit.

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi** tất cả các điều kiện sau đúng (nguồn: `../../knowledge_base/topics/11_planning.md`, mục 11.1 — classical planning environments, trang PDF 404):
- Môi trường **fully observable** và **deterministic** (kết quả action xác định).
- **Finite** (hữu hạn object/state), **static** (chỉ thay đổi khi agent hành động), **discrete** (thời gian, action, object, effect rời rạc).
- Goal mô tả được bằng **conjunction of positive ground literals** (hoặc conjunction/disjunction có kiểm soát nếu dùng ADL).
- Cần **một chuỗi (hoặc partial order) action** chứ không cần policy cho mọi state.

**KHÔNG dùng khi**:
- **Partially observable** hoặc **stochastic** — đó là nonclassical planning (AIMA Chapters 12, 17). Skill này không mô hình hoá sensing, contingency, xác suất.
- **Qualification problem** là trọng tâm (nhiều điều kiện ngầm có thể làm action thất bại): classical planning *không hề cố gắng* giải nó (trang PDF 409).
- **Ramifications/implicit effects** không thể viết thành explicit effect: STRIPS/ADL không biểu diễn tự nhiên; chỉ xử lý được một phần bằng **state constraints** (trang PDF 409, 434).
- Bài toán cần **đại lượng liên tục, tài nguyên số** (nhiên liệu, thời gian thực) — ngoài STRIPS thuần; phải mô hình hoá rời rạc hoặc dùng formalism khác.
- Miền có quá nhiều object tới mức propositional encoding phình không chấp nhận được (xem mục 11.5: 583 triệu clause cho 10 step/12 plane/30 airport).

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Mô tả miền bằng lời (objects, quan hệ, hành động khả dĩ) | có | Sẽ chuyển thành predicates + action schemas |
| 2 | **Initial state** dạng conjunction of positive ground literals | có | Closed-world: literal không nêu là false |
| 3 | **Goal** dạng conjunction of positive ground literals (hoặc ADL goal) | có | Partially specified state |
| 4 | Danh sách **action schemas** với precondition và effect | có | Nếu người dùng chỉ nêu tên action, phải hỏi/ghi rõ `[KHÔNG RÕ]` |
| 5 | Kiểu/loại object (types) | tuỳ chọn | Dùng `(p : Plane)` nếu chọn ADL |
| 6 | Cost của action | tuỳ chọn | Mặc định 1 (STRIPS planners hiếm khi khác) |
| 7 | Giới hạn độ dài plan $T_{max}$ | cần cho SATPLAN | Bắt buộc để bảo đảm termination |
| 8 | Câu hỏi cần trả lời (ví dụ: plan ngắn nhất? mọi linearization? có solution không?) | có | Quyết định planner và tiêu chí dừng |

# Quy trình từng bước (Step-by-step procedure)

1. **Kiểm tra lớp môi trường.** Đối chiếu 5 giả định classical (observable/deterministic/finite/static/discrete). Nếu vi phạm, ghi rõ và **dừng** — đề xuất nonclassical planning thay vì cố ép mô hình.
2. **Lập từ vựng (vocabulary).** Liệt kê objects (hằng), predicates (kèm arity và nghĩa), và — nếu dùng ADL — types. Mọi predicate phải **function-free** trong state description; không dùng `At(x,y)` với biến trong Init/Goal, không dùng `At(Father(Fred),Sydney)`.
3. **Viết `Init`.** Chỉ **positive ground literals**. Nhớ closed-world assumption: mọi thứ không nêu là false; nếu người dùng ngầm hiểu một literal là *unknown* thì phải nêu rõ vì STRIPS không biểu diễn unknown (ADL thì có).
4. **Viết `Goal`.** Conjunction of positive ground literals. Kiểm tra goal là **partially specified** (state chứa thêm literal vẫn thoả).
5. **Viết action schemas.** Mỗi schema gồm: tên + parameter list; `PRECOND` = conjunction of function-free positive literals (STRIPS) hoặc cho phép phủ định/quantifier/equality (ADL); `EFFECT` = conjunction of function-free literals. Mọi biến trong precondition và effect **phải** xuất hiện trong parameter list.
6. **Tách add list / delete list.** Effect dương → add list; effect âm → delete list. Ghi rõ ngữ nghĩa: áp dụng action thì **thêm** add list và **xoá** delete list khỏi state; literal không nêu **giữ nguyên** (**STRIPS assumption**) — đây là lý do phải kiểm tra kỹ delete list.
7. **Rà các bẫy mô hình hoá đã biết** (xem mục "Lỗi thường gặp"): `Clear(Table)`, `Move(b,x,x)` tự di chuyển, thiếu inequality precondition, `At` bị dùng với nghĩa "đang ở trong", cargo không `At` khi `In` plane.
8. **Chọn planner** theo bảng quyết định:

   | Tình huống | Planner | Lý do (trang PDF) |
   |---|---|---|
   | Cần chứng minh nhanh "không có solution" / state space nhỏ | Forward (progression) + A* | Complete trên state space hữu hạn; đơn giản nhất (411–413) |
   | Goal là conjunction nhiều subgoal, muốn **chỉ xét relevant actions** | Backward (regression) | Branching factor thấp hơn nhiều: ~20 vs ~1000 action trong ví dụ air cargo (413–414) |
   | Bài toán **gần decomposable**, cần plan **partial order**, cần linh hoạt khi thực thi | POP | Least commitment, causal links prune sớm; không commit thứ tự (416–422) |
   | Cần heuristic mạnh / muốn trích solution trực tiếp từ cấu trúc | GRAPHPLAN | Graph xây polynomial, mutex ghi conflict **không** chọn cách giải (424–431) |
   | Miền propositional hoá được, có SAT solver tốt, cần plan tối ưu theo độ dài | SATPLAN (+$T_{max}$) | Planning as satisfiability; DPLL tốt vì phần lớn axiom là Horn (431–435) |
   | Cần plan tối ưu + admissible heuristic | Forward/backward + **empty-delete-list** hoặc **set-level** | Các heuristic admissible (415–416, 426–427) |

9. **Chạy planner** (hoặc mô phỏng bằng tay nếu không có công cụ). Nếu planner thất bại: phân biệt **unsolvable** (ví dụ planning graph level off mà thiếu goal, hoặc hai goal mutex) với **chưa đủ giới hạn** (tăng $T_{max}$, tăng depth).
10. **Kiểm tra plan hợp lệ — bắt buộc, làm từng bước.** Với total-order plan $[a_1,\ldots,a_k]$: đặt $s_0 = Init$; với mỗi $i$: tìm substitution $\theta$ sao cho $s_{i-1}$ thoả $PRECOND(a_i)\theta$; nếu không có thì plan **không hợp lệ** (action không applicable); nếu có, $s_i = (s_{i-1} \setminus DEL(a_i\theta)) \cup ADD(a_i\theta)$ (bỏ qua literal đã có / không có). Cuối cùng kiểm tra $s_k$ chứa **mọi** goal literal.
11. **Kiểm tra plan partial-order (POP) — bốn điều kiện.** (a) Không **open precondition** nào còn lại; (b) ordering constraints **không có cycle**; (c) mọi precondition $p$ của mỗi bước $B$ có một **causal link** $A \xrightarrow{\ p\ } B$; (d) **không threat**: không action $C$ nào có effect $\neg p$ mà theo ordering **có thể** xảy ra sau $A$ và trước $B$. Nếu có threat, kiểm tra đã thêm $B \prec C$ hoặc $C \prec A$ (một trong hai, hoặc cả hai nếu đều consistent).
12. **Đếm và ghi lại kết quả phụ.** Số **linearization** của partial-order plan (ví dụ shoes & socks: 6; thêm coat+hat: 180). Heuristic đã dùng và giá trị của nó. Nếu báo "plan ngắn nhất", nêu rõ dựa trên heuristic admissible nào.
13. **Ghi tài liệu domain/problem.** Xuất theo dạng chuẩn hoá (PDDL-style `Init`/`Goal`/`Action(...)` như trong sách) để người khác tái lập; nêu rõ đang ở STRIPS hay ADL sublanguages của PDDL.
14. **Báo cáo.** Trả về: (i) domain + problem; (ii) planner đã chọn + lý do; (iii) plan; (iv) biên bản kiểm tra hợp lệ từng bước; (v) giả định, giới hạn, và những gì **không** mô hình hoá được (qualification, ramification).

# Quy tắc & ràng buộc (Rules & constraints)

- **Ground & function-free**: literal trong state/goal phải ground và function-free; action schema được phép có biến nhưng biến chỉ xuất hiện trong parameter list, precondition, effect. Cho phép function symbol ⇒ vô hạn state/action (trang PDF 407–408).
- **Closed-world** trong STRIPS: literal không nêu là false. Trong ADL: unmentioned literals là **unknown** — không được lẫn hai ngữ nghĩa này.
- **STRIPS assumption**: mọi literal không nêu trong effect **giữ nguyên**. Nếu hiệu ứng thật của action không được liệt kê đầy đủ, plan sẽ sai — kiểm tra delete list đặc biệt kỹ.
- **Precondition của STRIPS chỉ dương** (function-free positive). Nếu cần điều kiện âm, hoặc chuyển sang ADL, hoặc thêm predicate dương tương đương (`Clear(Axle)` thay cho `¬At(Flat,Axle)`) — cách sau giữ được STRIPS.
- **Mỗi bước POP chỉ chọn MỘT open precondition**; chọn mọi open precondition là redundant vì thứ tự xét là commutative (trang PDF 420–421).
- **Không thêm ordering tạo cycle**: $A \prec B$ và $B \prec A$ là contradiction ⇒ plan không consistent.
- **Protection interval**: causal link $A \xrightarrow{\ p\ } B$ bảo vệ $p$ trong khoảng $A$–$B$; threat chỉ tính khi $C$ **có thể** nằm trong khoảng đó theo ordering hiện có (trang PDF 419).
- **Relevance + consistency** trong regression: action phải (a) đạt một conjunct của goal **và** (b) không phủ định conjunct khác (trang PDF 414).
- **$T_{max}$ bắt buộc** với SATPLAN để bảo đảm termination; nếu cần đúng độ dài tối thiểu thì lặp $T = 0,1,2,\ldots$ (trang PDF 431–432).
- **Không bịa** action, predicate, hay sự kiện không có trong nguồn/không được người dùng cung cấp. Chỗ thiếu ghi `[KHÔNG RÕ: lý do]`.
- **Không tuyên bố plan là tối ưu** trừ khi dùng heuristic admissible (empty-delete-list, max-level, level cost đơn literal) hoặc đã chứng minh bằng exhaustive/level-off argument.

# Ví dụ (input → output)

**Input** (AIMA Figure 11.3/11.7, spare tire problem; nguồn: `../../knowledge_base/topics/11_planning.md`, trang PDF 410, 420–422):

```
Init( At(Flat, Axle) ∧ At(Spare, Trunk) )
Goal( At(Spare, Axle) )

Action(Remove(Spare, Trunk), PRECOND: At(Spare,Trunk)
       EFFECT: ¬At(Spare,Trunk) ∧ At(Spare,Ground))
Action(Remove(Flat, Axle),  PRECOND: At(Flat,Axle)
       EFFECT: ¬At(Flat,Axle) ∧ At(Flat,Ground))
Action(PutOn(Spare, Axle),  PRECOND: At(Spare,Ground) ∧ ¬At(Flat,Axle)
       EFFECT: ¬At(Spare,Ground) ∧ At(Spare,Axle))
Action(LeaveOvernight,      PRECOND:
       EFFECT: ¬At(Spare,Ground) ∧ ¬At(Spare,Axle) ∧ ¬At(Spare,Trunk)
             ∧ ¬At(Flat,Ground) ∧ ¬At(Flat,Axle))
```

**Output** (POP, 3 bước, 2 linearization):

```
Plan (partial order):
   Remove(Spare,Trunk) ──At(Spare,Ground)──▶ PutOn(Spare,Axle) ──At(Spare,Axle)──▶ Finish
   Remove(Flat,Axle)   ──¬At(Flat,Axle)───▶ PutOn(Spare,Axle)
   Start ──At(Spare,Trunk)──▶ Remove(Spare,Trunk)
   Start ──At(Flat,Axle)───▶ Remove(Flat,Axle)
   Orderings: Start ≺ {Remove(Spare,Trunk), Remove(Flat,Axle)} ≺ PutOn(Spare,Axle) ≺ Finish
   Open preconditions: {}
   Threats: none
Linearizations (2): [Remove(Spare,Trunk), Remove(Flat,Axle), PutOn(Spare,Axle)]
                    [Remove(Flat,Axle), Remove(Spare,Trunk), PutOn(Spare,Axle)]
```

**Biên bản kiểm tra** (bước 10): $s_0=\{At(Flat,Axle),At(Spare,Trunk)\}$; $Remove(Spare,Trunk)$ applicable ⇒ $s_1=\{At(Flat,Axle),At(Spare,Ground)\}$; $Remove(Flat,Axle)$ applicable ⇒ $s_2=\{At(Spare,Ground),At(Flat,Ground)\}$; $PutOn(Spare,Axle)$ có precondition $At(Spare,Ground)\wedge\neg At(Flat,Axle)$ thoả ⇒ $s_3=\{At(Flat,Ground),At(Spare,Axle)\}$ ⊇ Goal. Hợp lệ.

**Vì sao không dùng `LeaveOvernight`** (đây là phần giá trị nhất của ví dụ — POP *chứng minh* nó vô dụng): nó conflict với causal link bảo vệ $At(Spare,Ground)$ (vì có effect $\neg At(Spare,Ground)$) ⇒ phải thêm $LeaveOvernight \prec Remove(Spare,Trunk)$; rồi lại conflict với link $Start \xrightarrow{At(Spare,Trunk)} Remove(Spare,Trunk)$ mà **không cách nào giải** (không thể trước $Start$, không thể sau $Remove(Spare,Trunk)$) ⇒ backtrack.

# Lỗi thường gặp & cách xử lý (Common errors)

| Lỗi | Triệu chứng | Cách xử lý |
|---|---|---|
| Quên `Clear(Table)` luôn đúng | $Move(b,x,Table)$ có precondition vô nghĩa; $Move(b,Table,y)$ sinh effect $Clear(Table)$ | Thêm action `MoveToTable(b,x)` và định nghĩa $Clear(b)$ = "có chỗ trống trên $b$"; khi đó $Clear(Table)$ luôn đúng (trang PDF 411–412) |
| Spurious self-move $Move(B,C,C)$ | Effect mâu thuẫn ($On(B,C)$ và $\neg On(B,C)$) | Thêm inequality preconditions $(b \neq x), (b \neq y), (x \neq y)$ (Figure 11.4) |
| Dùng `At` cho cargo đang ở trong plane | Goal thoả "ảo" hoặc precondition không bao giờ đúng | `At` nghĩa là "available for use at a given location"; cargo **không** `At` khi `In` plane (trang PDF 409) |
| Nghĩ STRIPS có negation-as-unknown | Plan dùng điều kiện âm mà STRIPS không cho | Hoặc chuyển ADL, hoặc thêm predicate dương (`Clear`) |
| Nhầm relevance với consistency (regression) | Predecessor sinh ra làm mất goal conjunct khác | Kiểm tra action **không phủ định** bất kỳ conjunct nào của $G$ (trang PDF 414) |
| Thêm ordering tạo cycle | POP sinh plan "consistent" nhưng không linearize được | Kiểm tra cycle trước khi thêm $A \prec B$ |
| Bỏ qua threat | Plan có causal link nhưng bị action khác phá $p$ | Với mỗi threat, thêm $B \prec C$ hoặc $C \prec A$; nếu cả hai bất khả ⇒ nhánh này chết |
| Áp substitution mà quên kiểm tra inequality | Plan "hợp lệ" nhưng $x/y$ vi phạm $x \neq y$ | Kiểm tra inequality mỗi lần áp substitution; mâu thuẫn ⇒ backtrack (trang PDF 423) |
| Coi **level sum** / **greedy set cover** là admissible | Báo "plan ngắn nhất" sai | Level sum và greedy set cover **inadmissible**; chỉ max-level/level cost đơn literal/empty-delete-list là admissible (trang PDF 416, 426–427) |
| Quên precondition axioms trong SATPLAN | Model chứa action có precondition sai (ví dụ plane bay từ nơi nó không ở) | Thêm $Action^t \Rightarrow Precond^t$ (trang PDF 433) |
| Quên exclusion/state constraints trong SATPLAN | Model cho một plane bay tới hai sân bay cùng lúc | Thêm complete/partial exclusion axioms hoặc state constraint "không object nào ở hai nơi cùng lúc" (trang PDF 433–434) |
| Dùng symbol splitting rồi vẫn cho parallel actions | Không xác định được origin/destination của từng chuyến | Symbol splitting buộc complete exclusion (trang PDF 435) |
| Ép bài stochastic vào STRIPS | Plan không có contingency, thất bại khi thực thi | Chuyển sang nonclassical planning (Chapters 12, 17) |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Đã **phát biểu rõ** bài toán thuộc classical planning (5 giả định) hoặc đã từ chối kèm lý do.
- [ ] `Init`, `Goal`, và mọi action schema viết đúng cú pháp STRIPS/ADL; literal ground & function-free trong state/goal; biến chỉ nằm trong parameter list.
- [ ] Mỗi action có **add list và delete list** tách bạch (hoặc effect âm/dương tương đương), và STRIPS assumption được nêu tường minh.
- [ ] Có **bảng quyết định planner** với lý do gắn với đặc điểm bài toán (branching factor, decomposability, kích thước propositional, nhu cầu partial order).
- [ ] Plan được **mô phỏng từng bước** theo ngữ nghĩa STRIPS, có bảng $s_0 \to s_k$ và kiểm tra $s_k \models Goal$.
- [ ] Nếu plan là partial order: **không open precondition**, **không cycle**, **mọi causal link có mặt**, **không còn threat chưa giải**, và số **linearization** được đếm.
- [ ] Mọi heuristic dùng để báo "tối ưu/ngắn nhất" được ghi rõ là **admissible hay không**.
- [ ] Nêu rõ những gì **không** mô hình hoá được (qualification problem, ramifications, đại lượng liên tục) và hệ quả.
- [ ] Không có `TODO`, không có bịa action/predicate; chỗ thiếu ghi `[KHÔNG RÕ: ...]`.
- [ ] Có đường dẫn truy vết tới KB cho mọi khẳng định kỹ thuật.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/11_planning.md`](../../knowledge_base/topics/11_planning.md) — toàn bộ chương 11: STRIPS/ADL/PDDL, add/delete list, forward/backward, POP + causal links + threats, planning graphs + GRAPHPLAN, SATPLAN, complexity.
  - §11.1 cho vocabulary, ngữ nghĩa applicable/result, STRIPS assumption, ba ví dụ (air cargo, spare tire, blocks world).
  - §11.2 cho regression rules (relevance, consistency) và heuristic (set cover, empty-delete-list).
  - §11.3 cho 4 thành phần của plan, POP algorithm, unbound variables + inequality constraints.
  - §11.4 cho mutex definitions và termination/level-off.
  - §11.5 cho SATPLAN + precondition/exclusion axioms + symbol splitting.
- [`../../knowledge_base/topics/10_knowledge_representation.md`](../../knowledge_base/topics/10_knowledge_representation.md) — situation calculus, successor-state axioms, frame/ramification/qualification problem: nền lý thuyết và lời giải thích vì sao STRIPS assumption tồn tại.
- [`../../knowledge_base/topics/03_solving_problems_by_searching.md`](../../knowledge_base/topics/03_solving_problems_by_searching.md) — state-space search, A*, completeness trên state space hữu hạn.
- [`../../knowledge_base/topics/04_informed_search.md`](../../knowledge_base/topics/04_informed_search.md) — heuristic, admissibility, relaxed problem.
- [`../../knowledge_base/topics/05_constraint_satisfaction.md`](../../knowledge_base/topics/05_constraint_satisfaction.md) — most-constrained-variable (POP heuristic), min-conflicts (EXTRACT-SOLUTION như Boolean CSP).
- [`../../knowledge_base/topics/12_planning_real_world.md`](../../knowledge_base/topics/12_planning_real_world.md) — nơi bài toán vượt khỏi classical planning (partial observability, HTN, POP với biến).
- [`../../knowledge_base/topics/10_knowledge_representation.md`](../../knowledge_base/topics/10_knowledge_representation.md) mục 10.4 — knowledge preconditions/effects và runtime variables (cần khi plan phải thu thập thông tin).
- [`../build-ontology-knowledge-base/SKILL.md`](../build-ontology-knowledge-base/SKILL.md) — khi phải thiết kế vocabulary/ontology trước khi viết domain.

# Nguồn gốc (Provenance)

- Nguồn: AIMA 2nd edition, **Chapter 11. Planning**, trang PDF 404–445 (trang sách 375–416); raw: `../../knowledge_base/raw/book/chapters/11_planning.md`.
- Mọi định nghĩa (action schema, add/delete list, STRIPS assumption, relevance/consistency, causal link, open precondition, conflict/threat, mutex, level cost) và mọi con số (250 action propositional, ~1000 vs ~20 branching, 6 linearization, 583 triệu → 9,360 clause) đều lấy từ KB topic tương ứng, có ghi trang.
- Ví dụ input → output ở trên là spare tire problem nguyên văn từ Figure 11.3/11.7 và trace POP trang 420–422; kết luận "LeaveOvernight không dùng được" là kết luận của chính sách (trang 422).
- Quy ước trình bày: `../../_CONVENTIONS.md` (mục 7 — cấu trúc SKILL.md).
- Ghi chú ngoài nguồn: thuật ngữ **threat** dùng trong skill này tương ứng với từ **conflict** của sách (xem "Ngoại lệ & cảnh báo" số 26 trong topic 11).
