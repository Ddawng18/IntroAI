---
source: AIMA 2nd edition, Chapter 12 "Planning and Acting in the Real World" (PDF pages 446–490; book pages 417–461)
topics: [job shop scheduling, critical path method, resource constraints, aggregation, hierarchical task network, HTN, action decomposition, plan library, subtask sharing, conditional planning, AND-OR graph search, belief state, knowledge propositions, sensorless planning, execution monitoring, replanning, continuous planning, multiagent planning, multibody planning, joint plan, coordination]
last_processed: 2026-12-09
---

# 12 — Planning and Acting in the Real World (Lập kế hoạch và hành động trong thế giới thực)

Nguồn: `knowledge_base/raw/book/chapters/12_planning_real_world.md` (bản trích xuất thô từ PDF, các khối `## [trang N]`). Quy ước trang: **trang PDF N ứng với trang sách N − 29**.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|---|
| 12 | Planning and Acting in the Real World | Mở đầu: planner thực tế cần biểu diễn giàu hơn và kiến trúc tác nhân tương tác hơn | 446 | 417 |
| **12.1** | Time, schedules, and resources | STRIPS không nói được thời lượng/thời điểm; đưa vào `Duration(d)`, CPM, rồi ràng buộc tài nguyên | 446–451 | 417–422 |
| 12.1 (sub) | Scheduling with resource constraints | Tài nguyên tái dùng `RESOURCE: R(k)`, aggregation, NP-hard, heuristic MINIMUM SLACK | 449–451 | 420–422 |
| **12.2** | Hierarchical task network planning | Hợp nhất POP với `Decompose(a, d)` trong plan library; tính đúng, tính đầy đủ, độ phức tạp | 451–459 | 422–430 |
| 12.2 (sub) | Representing action decompositions | `Decompose(a, d)`, external preconditions/effects, primary/secondary effects, information hiding | 452–454 | 423–425 |
| 12.2 (sub) | Modifying the planner for decompositions | Ba bước thay thế action bằng decomposition; subtask sharing; xung đột "không giải được" có thể giải bằng decomposition | 454–456 | 425–427 |
| 12.2 (sub) | Discussion | Pure HTN là undecidable; ba cách khắc phục; lợi ích subtask sharing; phân tích chi phí; O-PLAN | 456–459 | 427–430 |
| **12.3** | Planning and acting in nondeterministic domains | Incomplete vs incorrect information; bounded vs unbounded indeterminacy; bốn phương pháp lập kế hoạch | 459–461 | 430–432 |
| **12.4** | Conditional planning | Conditional step, games against nature, AND-OR graph search, cyclic plans, partially observable (belief state) | 462–469 | 433–440 |
| 12.4 (sub) | Conditional planning in partially observable environments | Belief state là state set / câu logic / knowledge proposition; automatic vs active sensing; Eq. (12.2)–(12.3) | 466–469 | 437–440 |
| **12.5** | Execution monitoring and replanning | Action monitoring vs plan monitoring; `REPLANNING-AGENT`; repair + continuation; giới hạn bảo đảm | 470–474 | 441–445 |
| **12.6** | Continuous planning | `CONTINUOUS-POP-AGENT`, bảy loại plan flaw, extend causal link, redundant step | 474–478 | 445–449 |
| **12.7** | Multiagent planning | Joint plan, coordination, multibody planning, `CONCURRENT`, convention/social law, boids, competition | 478–483 | 449–454 |
| 12.7 (sub) | Cooperation: joint goals and plans | `Agents(A, B)`; joint plan; hai plan đều đúng nhưng xung đột khi chọn khác nhau | 479–480 | 450–451 |
| 12.7 (sub) | Multibody planning | Joint action, concurrent action list, ba khác biệt so với POP | 480–481 | 451–452 |
| 12.7 (sub) | Coordination mechanisms | Convention, social law, emergent behavior (boids), plan recognition, joint intention | 481–483 | 452–454 |
| 12.7 (sub) | Competition | Zero-sum game; bốn việc agent cạnh tranh phải làm; minimax | 483 | 454 |
| **12.8** | Summary | Mười một điểm tóm tắt của chương | 483–484 | 454–455 |
| — | Bibliographical and historical notes | Lịch sử planner/scheduler, HTN, conditional planning, monitoring, multiagent | 484–487 | 455–458 |
| — | Exercises | Bài tập 12.1–12.21 | 488–490 | 459–461 |

> Cảnh báo về bản trích xuất: **trang PDF 462 (sách 433) không có lớp văn bản** — xem mục "Ngoại lệ & cảnh báo" #1. Tiêu đề in của mục 12.2 không xuất hiện trong text layer; vị trí được suy ra từ header trang ("Section 12.2. Hierarchical Task Network Planning 423" ở trang PDF 452) và từ dòng chạy đầu mục ở trang PDF 451.

## Tóm tắt (Summary)

Chương 11 dạy lập kế hoạch trong môi trường **fully observable, static, deterministic, đúng và đầy đủ**. Chương 12 gỡ bỏ từng giả định đó. Hai mục đầu làm biểu diễn *giàu hơn*: **12.1** thêm thời gian và tài nguyên (job shop scheduling, critical path method, `RESOURCE: R(k)`, aggregation, NP-hardness, heuristic minimum slack); **12.2** thêm tri thức của chuyên gia dưới dạng **hierarchical task network** (`Decompose(a, d)` trong *plan library*), hợp nhất vào POP, kèm phân tích về tính đúng, tính undecidable của pure HTN và lợi ích subtask sharing. Bốn mục sau thay đổi *cách planner tương tác với môi trường*: **12.3** phân biệt incomplete/incorrect information và bounded/unbounded indeterminacy, liệt kê bốn kiến trúc (sensorless, conditional, replanning, continuous); **12.4** xây conditional plan bằng `AND-OR-GRAPH-SEARCH`, mở rộng sang belief state khi quan sát một phần; **12.5** thêm execution monitoring (action monitoring vs plan monitoring) và replanning; **12.6** hợp nhất planning với execution thành `CONTINUOUS-POP-AGENT` xử lý bảy loại plan flaw. **12.7** đưa tác nhân khác vào: joint plan, multibody planning với `CONCURRENT`, convention/social law, plan recognition, joint intention, và cạnh tranh. **12.8** tóm tắt. Điểm xuyên suốt: mọi mở rộng đều đánh đổi tính bảo đảm lấy tính dùng được — và chương này *không* có công cụ cân đo giữa xác suất thành công và chi phí xây plan (chương 16 mới có).

## Nội dung chi tiết (Detailed content)

### 12.1 Time, schedules, and resources (trang PDF 446–451)

**Vì sao STRIPS không đủ.** Biểu diễn STRIPS dựa trên situation calculus nên chỉ nói được action *làm gì*, không nói được action *kéo dài bao lâu* hay *xảy ra khi nào*, ngoài quan hệ before/after. Trong miền giao hàng, ta muốn biết máy bay chở hàng *khi nào* tới, không chỉ rằng nó tới khi bay xong. (nguồn: `12_planning_real_world.md`, trang PDF 446)

**Job shop scheduling.** Họ bài toán mà thời gian là cốt lõi: cần hoàn thành một tập **jobs**, mỗi job là một chuỗi actions, mỗi action có **duration** cho trước và có thể cần **resources**; phải tìm schedule **cực tiểu tổng thời gian** trong khi tôn trọng ràng buộc tài nguyên. (trang PDF 446)

**Bài toán mẫu (Figure 12.1).** Lắp hai xe C1, C2; mỗi xe ba bước: gắn động cơ, gắn bánh, kiểm tra. Ràng buộc thứ tự: động cơ phải lắp trước (bánh trước sẽ chắn lối vào khoang động cơ), kiểm tra phải sau cùng. Biểu diễn:

```text
Init( Chassis(C1) ∧ Chassis(C2)
      ∧ Engine(E1, C1, 30) ∧ Engine(E2, C2, 60)
      ∧ Wheels(W1, C1, 30) ∧ Wheels(W2, C2, 15) )
Goal( Done(C1) ∧ Done(C2) )

Action(AddEngine(e, c),
       PRECOND: Engine(e, c, d) ∧ Chassis(c) ∧ ¬EngineIn(c),
       EFFECT:  EngineIn(c) ∧ Duration(d) )
Action(AddWheels(w, c),
       PRECOND: Wheels(w, c, d) ∧ Chassis(c) ∧ EngineIn(c),
       EFFECT:  WheelsOn(c) ∧ Duration(d) )
Action(Inspect(c),
       PRECOND: EngineIn(c) ∧ WheelsOn(c) ∧ Chassis(c),
       EFFECT:  Done(c) ∧ Duration(10) )
```

`Duration(d)` nằm trong **effect** (và `d` phải được gán cho một số) nghĩa là action mất `d` phút. (trang PDF 447; bài tập 12.1a hỏi vì sao nên để `Duration` là effect thay vì trường riêng — gợi ý của sách: xét conditional effects và disjunctive effects)

**Critical path method (CPM).** Cho một **partial ordering** các action kèm duration (kết quả của POP, Figure 12.2 nếu bỏ các con số):
- **Path**: một chuỗi action được sắp tuyến tính, bắt đầu ở `Start`, kết thúc ở `Finish` (Figure 12.2 có **hai** path).
- **Critical path**: path có tổng duration **lớn nhất**. Nó "critical" vì quyết định duration của toàn plan: rút ngắn path khác không rút ngắn plan, nhưng trễ bất kỳ action nào trên critical path là trễ toàn bộ.
- Để xong plan trong thời gian tối thiểu, các action trên critical path phải thực thi **không có khoảng trễ** giữa chúng.
- Action ngoài critical path có **cửa sổ** thời gian: **earliest possible start time ES** và **latest possible start time LS**; **slack = LS − ES**.

Các công thức ES/LS trong sách vừa là định nghĩa vừa là khung thuật toán quy hoạch động: gán `ES(Start) = 0`; khi mọi action đứng ngay trước `B` đã có ES, đặt `ES(B)` bằng **maximum của earliest finish time** của các action đứng ngay trước nó, với earliest finish time = earliest start time + duration; lặp tới khi mọi action có ES. LS tính tương tự nhưng **đi ngược từ `Finish`**. Sách để chi tiết phần LS làm bài tập ("The details are left as an exercise"). *[Lưu ý biên soạn: các công thức hiển thị của ES/LS bị mất trong text layer; nội dung trên là diễn giải của đoạn văn ngay sau đó, không phải công thức chép nguyên văn.]*

**Độ phức tạp:** `O(Nb)`, với `N` = số action và `b` = branching factor lớn nhất vào/ra một action — vì phép tính LS và ES làm một lần cho mỗi action, mỗi lần duyệt tối đa `b` action khác. Vì vậy: **tìm schedule duration tối thiểu khi đã có partial ordering là bài toán khá dễ**. (trang PDF 448–449)

**Số liệu của Figure 12.2:** plan mất **85 phút**; mọi action trên critical path có **slack 0** (luôn như vậy); mỗi action trong cụm lắp C1 có **cửa sổ 15 phút**. Kiểm chứng số học: C2 = 60 + 15 + 10 = 85; C1 = 30 + 30 + 10 = 70; 85 − 70 = 15. (trang PDF 448)

**Scheduling with resource constraints.** Ví dụ: lắp động cơ cần **engine hoist**; nếu chỉ có một hoist thì không thể vừa gắn E1 cho C1 vừa gắn E2 cho C2 ⇒ schedule 85 phút ở Figure 12.2 **không khả thi**.
- **Reusable resource**: tài nguyên bị "chiếm" trong lúc action chạy nhưng **trở lại** khi action xong. Tài nguyên tái dùng **không biểu diễn được** bằng precondition/effect chuẩn, vì lượng tài nguyên sẵn có *không đổi* sau khi action hoàn tất (footnote 1). Vì thế biểu diễn được bổ sung trường `RESOURCE: R(k)` = action cần `k` đơn vị tài nguyên `R`; ràng buộc này vừa là **prerequisite** (không đủ tài nguyên thì không chạy được) vừa là **temporary effect** (lượng `R` sẵn có giảm `k` trong suốt duration).
- **Consumable resource** (ví dụ ốc vít) thì xử lý được trong khuôn khổ chuẩn — xem bài tập 12.2 (footnote 1).

**Figure 12.3** mở rộng bài toán với ba tài nguyên: `EngineHoists(1)`, `WheelStations(1)`, `Inspectors(2)`; ba action có thêm dòng `RESOURCE:`. **Figure 12.4**: schedule nhanh nhất với tài nguyên là **115 phút** — dài hơn 85 phút của schedule không ràng buộc. Quan sát của sách: **không có thời điểm nào cần cả hai inspector**, nên có thể chuyển ngay một inspector sang vị trí hiệu quả hơn. (trang PDF 449–450)

**Aggregation.** Biểu diễn tài nguyên bằng **số lượng** (`Inspectors(2)`) thay vì thực thể có tên (`Inspector(I1)`, `Inspector(I2)`). Ý tưởng: gộp các đối tượng **không phân biệt được** về mục đích đang xét thành một con số. Vì sao quan trọng: nếu đề xuất một schedule có **10** action `Inspect` đồng thời mà chỉ có **9** inspector, biểu diễn số lượng phát hiện thất bại **ngay** và quay lui sang schedule khác; biểu diễn cá thể sẽ phải quay lui thử **10!** cách gán inspector cho các action `Inspect`, **vô ích**. Cùng ý tưởng dùng cho bài toán missionaries-and-cannibals (Exercise 3.9). (trang PDF 449)

**Độ phức tạp & thực tế.** Ràng buộc tài nguyên thêm tương tác giữa các action: không ràng buộc thì CPM dễ, **tìm schedule tài nguyên có thời điểm hoàn thành sớm nhất là NP-hard**. Bài toán thách thức nêu năm **1963** — 10 máy, 10 job, **100 action** mỗi job — **23 năm** không giải được (Lawler et al., 1993). Các hướng đã thử: branch-and-bound, simulated annealing, tabu search, constraint satisfaction và các kỹ thuật khác của Part II. (trang PDF 449–450)

**MINIMUM SLACK heuristic.** Xếp lịch tham lam: mỗi vòng, xét các action chưa xếp mà **mọi predecessor đã xếp**, chọn action **slack nhỏ nhất** và cho start sớm nhất có thể; cập nhật ES/LS của các action bị ảnh hưởng rồi lặp. Cùng nguyên lý với heuristic **most-constrained-variable** trong CSP. Thường tốt trong thực tế, nhưng với bài toán lắp xe ở trên cho **130 phút**, không phải 115. (trang PDF 450–451)

**"Plan first, schedule later".** Cách tiếp cận của mục này: chia bài toán thành **pha planning** (chọn và sắp thứ tự bộ phận action để đạt goal) và **pha scheduling** (thêm thông tin thời gian để thoả ràng buộc tài nguyên và deadline). Phổ biến trong sản xuất/hậu cần thực tế, nơi pha planning thường do chuyên gia người làm. Khi ràng buộc tài nguyên **gay gắt**, các plan hợp lệ khác nhau có thể cho schedule rất khác nhau ⇒ nên **tích hợp** planning và scheduling, tính tới duration và chồng lấn ngay khi xây partial-order plan; nhiều thuật toán ở chương 11 có thể bổ sung khả năng này (POP phát hiện vi phạm tài nguyên giống cách phát hiện xung đột với causal link; heuristic ước lượng tổng thời gian hoàn thành thay vì tổng cost). Đây là hướng nghiên cứu còn đang hoạt động. (trang PDF 451)

### 12.2 Hierarchical task network planning (trang PDF 451–459)

**Ý tưởng.** Hierarchical decomposition là một trong những ý tưởng phổ quát nhất để đối phó độ phức tạp: phần mềm là hệ thứ bậc subroutine/class, quân đội là hệ thứ bậc đơn vị, chính phủ/công ty là hệ thứ bậc phòng ban. Lợi ích then chốt: ở **mỗi mức**, một nhiệm vụ tính toán / nhiệm vụ quân sự / chức năng hành chính được quy về **một số nhỏ** hoạt động ở mức dưới, nên chi phí tìm cách sắp xếp các hoạt động ấy cho bài toán hiện tại là **nhỏ**. Phương pháp không phân cấp quy nhiệm vụ về **rất nhiều** action riêng lẻ — bất khả thi với bài toán lớn. Trong trường hợp tốt nhất (khi giải pháp mức cao luôn có hiện thực mức thấp thoả đáng), phương pháp phân cấp cho thuật toán **thời gian tuyến tính** thay vì **hàm mũ**. (trang PDF 451)

**HTN và action decomposition.** Cách của sách **kết hợp** partial-order planning (mục 11.3) với "HTN planning". Trong HTN, plan ban đầu (mô tả bài toán) được xem là mô tả **mức rất cao** về việc cần làm (ví dụ: xây nhà). Plan được **tinh luyện** bằng cách áp `action decomposition`; mỗi decomposition quy một **high-level action** về một **tập action mức thấp hơn có thứ tự bộ phận**. Decomposition **mã hoá tri thức về cách hiện thực action** (xây nhà → xin phép, thuê nhà thầu, thi công, trả tiền). Quá trình dừng khi plan chỉ còn **primitive actions** — thường là action agent thực thi tự động được. Ví dụ tương đối: với tổng thầu, "install landscaping" là primitive (chỉ là gọi nhà thầu cảnh quan); với nhà thầu cảnh quan, "plant rhododendrons here" mới là primitive. (trang PDF 451–452)

**Pure HTN vs hybrid.** Trong HTN "thuần", plan chỉ sinh ra bằng **chuỗi decomposition**: planning là làm cho mô tả hoạt động **cụ thể dần**, chứ không phải (như state-space/POP) *xây* mô tả hoạt động từ mô tả rỗng. Mọi action description STRIPS đều chuyển được thành một action decomposition (Exercise 12.6), và POP là **trường hợp riêng** của pure HTN. Nhưng với một số nhiệm vụ — đặc biệt **"novel" conjunctive goals** — quan điểm pure HTN khá khiên cưỡng, nên sách chọn **hybrid**: decomposition là một dạng **plan refinement** trong POP, bên cạnh các thao tác chuẩn (establish open condition, resolve conflict bằng ordering constraint). Lợi thêm: dùng lại quy ước ký hiệu cũ. (trang PDF 452)

**Biểu diễn decomposition.** `Decompose(a, d)`: action `a` phân rã được thành plan `d`, với `d` là **partial-order plan**. Các method nằm trong **plan library**, được lấy ra và **instantiate** cho phù hợp plan đang xây. (trang PDF 452)

**Ví dụ BuildHouse (Figure 12.5, 12.6).**

```text
Action(BuyLand,      PRECOND: Money,                    EFFECT: Land ∧ ¬Money)
Action(GetLoan,      PRECOND: GoodCredit,               EFFECT: Money ∧ Mortgage)
Action(BuildHouse,   PRECOND: Land,                     EFFECT: House)
Action(GetPermit,    PRECOND: Land,                     EFFECT: Permit)
Action(HireBuilder,                                     EFFECT: Contract)
Action(Construction, PRECOND: Permit ∧ Contract,        EFFECT: HouseBuilt ∧ ¬Permit)
Action(PayBuilder,   PRECOND: Money ∧ HouseBuilt,       EFFECT: ¬Money ∧ House ∧ ¬Contract)

Decompose(BuildHouse,
  STEPS:     {S1: GetPermit, S2: HireBuilder, S3: Construction, S4: PayBuilder}
  ORDERINGS: {Start ≺ S1 ≺ S3 ≺ S4 ≺ Finish, Start ≺ S2 ≺ S3}
  LINKS:     {Start --Land--> S1, Start --Money--> S4,
              S1 --Permit--> S3, S2 --Contract--> S3,
              S3 --HouseBuilt--> S4, S4 --¬Money--> Finish,
              S4 --House--> Finish})
```

- **External preconditions**: precondition của các action trong plan **không** do action khác trong plan cung cấp — do `Start` của decomposition cung cấp. Ví dụ này: `Land` và `Money`.
- **External effects**: effect của các action trong plan **không** bị action khác phủ định — chính là precondition của `Finish`. Ví dụ: `House` và `¬Money`.
- **Primary effect** (ví dụ `House`) khác **secondary effect** (ví dụ `¬Money`): chỉ **primary effect** được dùng để **đạt goal**; cả hai loại đều có thể gây **xung đột** với action khác. Điều này giảm mạnh không gian tìm kiếm (footnote 2), nhưng **cũng có thể chặn** việc phát hiện plan bất ngờ: người đang bị thủ tục phá sản có thể loại bỏ toàn bộ tài sản lỏng (tức đạt `¬Money`) bằng cách mua/xây nhà — hữu ích vì luật hiện hành không cho chủ nợ tịch thu nhà ở chính. (footnote 2, trang PDF 453)

**Tính đúng của decomposition.** Plan `d` **hiện thực đúng** action `a` nếu `d` là **complete and consistent partial-order plan** cho bài toán đạt **effects của `a`** với **preconditions của `a`** cho trước. Đương nhiên decomposition đúng nếu nó là kết quả của một POP planner **sound**. (trang PDF 453)

**Nhiều decomposition cho một action.** Ví dụ `BuildHouse` có thể có cách khác: tự xây bằng đá và đất bằng tay không. Mỗi decomposition phải là plan đúng, nhưng có thể có **thêm precondition và effect** ngoài mô tả mức cao: bản ở Figure 12.5 cần thêm `Money` và có effect `¬Money`; bản tự xây không cần money nhưng cần `Rocks` và `Turf` sẵn có, và có thể gây `BadBack`. Hệ quả: mô tả STRIPS của high-level action **che bớt** một phần precondition/effect. **Quy tắc**: precondition của high-level action nên là **giao** các external precondition của các decomposition; effect nên là **giao** các external effect. Nói cách khác, precondition/effect mức cao **được bảo đảm là tập con** của precondition/effect thật của **mọi** hiện thực primitive. (trang PDF 454)

**Hai dạng information hiding nữa.** (1) Mô tả mức cao **bỏ qua hoàn toàn internal effects** của decomposition — ví dụ `Permit` và `¬Contract` là effect tạm thời bên trong (footnote 3: `Construction` phủ định `Permit`, nếu không một giấy phép có thể dùng xây nhiều nhà; nhưng `Construction` không kết thúc `Contract` vì phải `PayBuilder` trước). (2) Mô tả mức cao **không nêu các interval "bên trong"** hoạt động mà ở đó precondition/effect mức cao phải đúng: `Land` chỉ cần đúng cho tới khi `GetPermit` chạy, `House` chỉ đúng sau khi `PayBuilder` chạy. Information hiding là **thiết yếu** để HTN giảm độ phức tạp, nhưng có giá: có thể tồn tại xung đột giữa internal condition của high-level action này với internal action của high-level action khác mà **không phát hiện được** từ mô tả mức cao. Hệ quả: primitive action được planner coi như **point event**, còn high-level action có **temporal extent** trong đó "mọi thứ có thể xảy ra". (trang PDF 454)

**Sửa POP cho decomposition.** Sửa **successor function** của POP: chọn một action **không primitive** `a'` trong plan `P`; với mọi method `Decompose(a, d)` trong plan library sao cho `a` và `a'` **unify** với thế `θ`, thay `a'` bằng `d' = SUBST(θ, d)`. Ba bước cụ thể cho mỗi `d'`:
1. **Xoá `a'` khỏi `P`**, rồi với mỗi step `s` trong `d'` chọn action đảm nhận vai trò `s` và thêm vào plan: có thể là **instantiation mới** của `s`, hoặc một step `s_f` **đã có** trong `P` unify với `s` — gọi là **subtask sharing** (decomposition của "Make Wine" có thể gợi ý `BuyLand`, và ta có thể dùng chính action `BuyLand` đã có). Sau đó copy toàn bộ **internal constraints** của `d'` (ví dụ `GetPermit` trước `Construction`, và causal link cung cấp `Permit`). (trang PDF 455)
2. **Nối ordering constraints** của `a'` trong plan gốc vào các step của `d'`. Với ràng buộc `B ≺ a'`: cách hiển nhiên là `B` trước **mọi** step của `d'`, thực hiện bằng cách thay mỗi `Start ≺ s` trong `d'` bằng `B ≺ s` — nhưng cách này **có thể quá chặt**: `BuyLand` phải trước `BuildHouse`, nhưng **không cần** trước `HireBuilder`; thứ tự quá chặt có thể **chặn** nghiệm. Vì vậy tốt nhất là **ghi lại lý do** của mỗi ordering constraint, để khi mở rộng high-level action, ràng buộc mới **lỏng nhất có thể** mà vẫn hợp với lý do ban đầu. Áp dụng y hệt cho `a' ≺ C`. (trang PDF 455–456)
3. **Nối causal links.** Nếu `B --p--> a'` là causal link trong plan gốc, thay bằng tập causal link từ `B` tới **mọi step trong `d'` có `p` là external precondition**. Trong ví dụ: `BuyLand --Land--> BuildHouse` được thay bằng `BuyLand --Land--> GetPermit`. (Precondition `Money` của `PayBuilder` trở thành **open condition**, vì không action nào trong plan gốc cung cấp `Money` cho `BuildHouse`.) Tương tự, mỗi causal link `a' --p--> C` được thay bằng tập link tới `C` từ step trong `d'` **cung cấp `p` cho `Finish`** (tức step có `p` là external effect): `BuildHouse --House--> Finish` thay bằng `PayBuilder --House--> Finish`. (trang PDF 456)

**Sửa thêm: xung đột "không giải được".** POP gốc **quay lui/thất bại** khi plan hiện tại có xung đột không giải được (action xung đột với causal link mà không thể xếp trước hay sau — Figure 11.9). Với high-level action, xung đột **trông như** không giải được đôi khi **giải được bằng cách decomposition** các action xung đột rồi **đan xen** các step của chúng. Ví dụ trong sách: **The Gift of the Magi** (truyện O. Henry) — một cặp vợ chồng nghèo chỉ có hai vật quý: anh có **gold watch**, chị có **mái tóc dài đẹp**. Mỗi người định mua quà cho người kia: anh bán đồng hồ mua **silver comb** cho tóc chị; chị bán tóc mua **gold chain** cho đồng hồ anh. Plan partial (b) **không nhất quán**: không cách nào xếp `Give Comb` và `Give Chain` mà không xung đột (giả định `Give Comb` có precondition `Hair`, vì nếu vợ không còn tóc dài thì action không có effect mong muốn là làm chị vui; tương tự `Give Chain`). Ở (c), `Give Comb` được decomposition bằng method **"installment plan"**: bước 1, anh nhận comb và trao cho vợ, đồng ý giao đồng hồ sau; bước 2, giao đồng hồ và hoàn tất nghĩa vụ. Method tương tự decomposition `Give Chain`. Chỉ cần cả hai bước "giving" được xếp **trước** các bước "delivery" là plan giải được (lưu ý: nó dựa vào việc bài toán được định nghĩa sao cho hạnh phúc khi dùng chain với watch hoặc comb với hair **vẫn tồn tại** sau khi đã trao đi vật quý). Hệ quả: **một HTN planner đầy đủ phải từ bỏ nhiều cơ hội pruning** mà POP chuẩn có; hoặc cứ prune và **hy vọng** không bỏ sót nghiệm. (trang PDF 456–457; footnote 4: còn vài sửa đổi nhỏ để xử lý conflict resolution với high-level action)

**Discussion — tin xấu.** **Pure HTN planning** (chỉ cho phép refinement bằng decomposition) là **undecidable, dù state space hữu hạn**. Nguyên nhân: action decomposition có thể **đệ quy** — "đi dạo" hiện thực bằng "bước một bước rồi đi dạo" — nên HTN plan có thể dài **tuỳ ý**; đặc biệt **nghiệm HTN ngắn nhất có thể dài tuỳ ý**, nên không có cách dừng tìm kiếm sau thời gian cố định. (trang PDF 456)

**Ba cách nhìn tích cực:**
1. **Loại bỏ đệ quy** — rất ít miền cần; khi đó mọi HTN plan có độ dài hữu hạn và liệt kê được.
2. **Chặn độ dài nghiệm quan tâm** — vì state space hữu hạn, plan có nhiều bước hơn số state **phải** chứa loop thăm lại một state; loại bỏ loại nghiệm này mất rất ít và kiểm soát được tìm kiếm.
3. **Dùng hybrid POP + HTN** — POP một mình **đủ** để quyết định plan có tồn tại hay không, nên bài toán hybrid **decidable**. Cần cẩn thận: POP có thể nối các primitive action **tuỳ ý**, cho ra nghiệm rất khó hiểu và **không** có tổ chức phân cấp đẹp của HTN. Thoả hiệp: **điều khiển** tìm kiếm hybrid để **ưu tiên** decomposition hơn là thêm action mới, nhưng không tới mức sinh ra HTN plan dài tuỳ ý trước khi thêm được primitive action nào — một cách là dùng **cost function cho discount** cho action do decomposition đưa vào; discount càng lớn thì tìm kiếm càng giống pure HTN và nghiệm càng phân cấp. Plan phân cấp thường **dễ thực thi hơn** trong thực tế và **dễ sửa hơn** khi có sự cố. (trang PDF 457–458)

**Subtask sharing — lợi và hại.** Cho phép **một action hiện thực hai step khác nhau** trong các decomposition. Nếu **cấm** subtask sharing, mỗi instantiation của `d'` chỉ làm được **một** cách thay vì nhiều cách ⇒ **prune mạnh** không gian tìm kiếm; thường tiết kiệm thời gian và tệ nhất là nghiệm **hơi dài hơn** tối ưu. Nhưng có trường hợp tệ: goal "enjoy a honeymoon and raise a family" — plan library có thể cho "get married and go to Hawaii" cho subgoal 1 và "get married and have two children" cho subgoal 2; không có subtask sharing, plan sẽ có **hai** action kết hôn riêng biệt, thường bị coi là rất không mong muốn. Ví dụ chi phí/lợi ích khác: **compiler tối ưu**, bài toán biên dịch `tan(x) − sin(x)`. Hầu hết compiler ghép hai lời gọi subroutine một cách tầm thường: **mọi** bước của `tan` trước **mọi** bước của `sin`. Nhưng với chuỗi Taylor của `sin` và `tan` (sách in kèm; xem cảnh báo #4 — hệ số/số mũ bị hỏng trong text layer), một HTN planner có subtask sharing có thể cho nghiệm hiệu quả hơn vì dùng lại nhiều bước tính `sin` từ các bước đã có của `tan`. Hầu hết compiler **không** làm interprocedural sharing kiểu này vì tốn quá nhiều thời gian xét mọi plan chia sẻ; thay vào đó sinh từng subplan độc lập rồi có thể sửa bằng **peephole optimizer**. (trang PDF 458)

**Vì sao HTN hiệu quả — phân tích lý tưởng.** Muốn plan `n` action. Planner forward state-space **không phân cấp** với `b` action cho phép ở mỗi state: chi phí `O(b^n)`. Với HTN, giả sử cấu trúc decomposition **rất đều**: mỗi action không primitive có `d` decomposition, mỗi decomposition thành `k` action mức dưới. Số **internal decomposition node**: `1 + k + k² + … + k^{log_k n} = (n − 1)/(k − 1)`; mỗi internal node có `d` decomposition ⇒ có `d^{(n−1)/(k−1)}` cây decomposition đều có thể xây. Đọc công thức: giữ `d` **nhỏ** và `k` **lớn** cho tiết kiệm rất lớn — về bản chất là lấy **căn bậc `k`** của chi phí không phân cấp, nếu `b` và `d` xấp xỉ nhau. Ngược lại, **không phải lúc nào cũng** xây được plan library có ít decomposition dài mà vẫn giải được mọi bài toán; nói cách khác: **macro dài dùng được cho nhiều bài toán là cực kỳ quý**. (trang PDF 458)

**Lý do tốt hơn: nó chạy được trong thực tế.** Gần như **mọi** planner cho ứng dụng quy mô lớn là HTN planner, vì HTN cho phép chuyên gia người cung cấp tri thức then chốt về cách làm nhiệm vụ phức tạp để xây plan lớn với **ít công tính toán**. Ví dụ **O-PLAN** (Bell and Tate, 1985), kết hợp HTN với scheduling, đã dùng để phát triển production plan cho **Hitachi**: bài toán điển hình có **350 sản phẩm** khác nhau, **35 máy lắp ráp**, hơn **2000 phép toán** khác nhau; planner sinh schedule **30 ngày** với **ba ca 8 giờ/ngày**, gồm **hàng triệu bước**. (trang PDF 459)

**Chìa khoá: xây plan library.** Một cách là **học method từ kinh nghiệm giải bài toán**: sau khi vất vả xây plan từ đầu, agent lưu plan vào library như method hiện thực high-level action do nhiệm vụ định nghĩa; agent trở nên **ngày càng giỏi** khi method mới dựng trên method cũ. Một khía cạnh quan trọng: **khái quát hoá** method, bỏ chi tiết riêng của bài toán (tên nhà thầu, địa chỉ lô đất) và **giữ các yếu tố then chốt** của plan; phương pháp khái quát hoá ở chương 19. Sách cho rằng **không thể tưởng tượng** con người giỏi như hiện nay mà không có cơ chế như vậy. (trang PDF 459)

### 12.3 Planning and acting in nondeterministic domains (trang PDF 459–461)

Chương 11 chỉ xét miền **fully observable, static, deterministic**, action description **đúng và đầy đủ** — agent có thể "plan trước rồi thực thi nhắm mắt". Trong môi trường bất định, agent phải dùng **percept** để biết chuyện gì đang xảy ra khi thực thi và **sửa/thay** plan nếu có bất ngờ. (trang PDF 459)

**Incomplete vs incorrect.** Agent phải đối phó **cả hai**:
- **Incompleteness** (thông tin **thiếu**): do thế giới quan sát một phần, không tất định, hoặc cả hai. Ví dụ: cửa tủ có thể khoá hoặc không; một chìa có thể mở hoặc không; và tôi có thể **không biết** về sự thiếu đầy đủ đó. Khi ấy mô hình của tôi **yếu nhưng đúng**.
- **Incorrectness** (thông tin **sai**): thế giới không khớp mô hình của tôi — tôi tin chìa mở được tủ, nhưng có thể sai nếu ổ khoá đã thay. Không có khả năng xử lý thông tin sai, agent có thể **ngốc như bọ hung** (trang 37), con vật vẫn cố bịt tổ bằng búi phân **sau khi búi phân đã bị lấy khỏi chân nó**. (trang PDF 459–460)

**Bounded vs unbounded indeterminacy.**
- **Bounded indeterminacy**: action có effect không đoán trước được, nhưng **các effect có thể liệt kê** trong axiom mô tả action (tung đồng xu → Heads hoặc Tails). Agent đối phó bằng **plan đúng trong mọi hoàn cảnh có thể**.
- **Unbounded indeterminacy**: tập precondition/effect **hoặc không biết, hoặc quá lớn** để liệt kê đủ. Đúng với miền rất phức tạp/năng động: lái xe, hoạch định kinh tế, chiến lược quân sự. Agent chỉ đối phó được nếu **sẵn sàng sửa plan và/hoặc knowledge base**. Liên hệ chặt với **qualification problem** ở chương 10 — không thể liệt kê đủ mọi precondition để action thực tế có effect mong muốn. (trang PDF 460)

**Bốn phương pháp lập kế hoạch** (hai đầu cho bounded, hai sau cho unbounded):

| # | Phương pháp | Định nghĩa (nguồn) | Giả định thích hợp |
|---|---|---|---|
| 1 | **Sensorless planning** (conformant planning) | Xây plan tuần tự **chuẩn**, thực thi **không cần perception**; thuật toán phải bảo đảm plan đạt goal trong **mọi** hoàn cảnh, bất kể trạng thái đầu thật và kết cục thật của action. Dựa trên **coercion** — ý tưởng thế giới có thể bị **ép** vào một trạng thái cho trước dù agent chỉ có thông tin một phần. Coercion **không phải lúc nào cũng được**, nên sensorless planning thường không áp dụng được. (Giải bài toán sensorless bằng tìm kiếm trong belief state space đã trình bày ở chương 3.) | bounded |
| 2 | **Conditional planning** (contingency planning) | Xây **conditional plan** với các **nhánh** cho các contingency khác nhau. Như planning cổ điển: plan trước, rồi thực thi plan đã sinh. Agent biết **phần nào** của plan cần thực thi nhờ đưa **sensing actions** vào plan để kiểm tra điều kiện phù hợp. Ví dụ hàng không: "kiểm tra sân bay SFO có hoạt động không; nếu có bay tới đó, nếu không bay tới Oakland." | bounded |
| 3 | **Execution monitoring and replanning** | Dùng bất kỳ kỹ thuật nào ở trên để xây plan, **nhưng** còn dùng **execution monitoring** để xét plan có tính tới tình huống hiện tại hay cần sửa. **Replanning** xảy ra khi có gì sai. Nhờ đó xử lý được **unbounded** indeterminacy: dù agent replanning không lường trước việc SFO đóng cửa, nó **nhận ra** khi việc đó xảy ra và gọi planner tìm đường mới. | unbounded |
| 4 | **Continuous planning** | Mọi planner ở trên đạt goal rồi **dừng**; continuous planner tồn tại **suốt đời**. Xử lý hoàn cảnh bất ngờ, **kể cả** khi chúng xảy ra giữa lúc agent đang xây plan. Cũng xử lý việc **từ bỏ goal** và **tạo goal mới** bằng goal formulation. | unbounded |

(nguồn: `12_planning_real_world.md`, trang PDF 460–461)

**Ví dụ phân biệt bốn loại agent.** Bài toán: trạng thái đầu có ghế, bàn và vài lon sơn, **mọi thứ màu không biết**; cần ghế và bàn **cùng màu**.
- **Classical** agent không xử lý được vì trạng thái đầu **không được chỉ định đầy đủ**.
- **Sensorless** agent phải tìm plan không cần sensor khi thực thi: **mở bất kỳ lon sơn nào và sơn cả ghế lẫn bàn** — **coerce** chúng về cùng màu (dù agent không biết màu đó). Coercion phù hợp nhất khi proposition **đắt hoặc không thể** nhận biết. Ví dụ y khoa: bác sĩ thường kê **kháng sinh phổ rộng** thay vì plan conditional "làm xét nghiệm máu, chờ kết quả, kê kháng sinh đặc hiệu" — vì **trễ và chi phí** xét nghiệm thường quá lớn.
- **Conditional** agent: trước hết **cảm nhận màu** bàn và ghế; nếu đã cùng màu thì xong; nếu không, **cảm nhận nhãn** các lon sơn; nếu có lon cùng màu với một món thì sơn món kia; nếu không thì sơn cả hai bằng **một màu bất kỳ**.
- **Replanning** agent: có thể sinh plan như conditional, hoặc sinh **ít nhánh hơn** lúc đầu và điền nhánh khác **khi thực thi**. Nó còn xử lý được **tính sai** của action description: giả sử `Paint(obj, color)` được tin là có effect tất định `Color(obj, color)`; conditional planner sẽ **giả định** effect đã xảy ra sau khi thực thi, còn replanning agent **kiểm tra** effect, và nếu sai (agent **sơ ý sót một chỗ**) thì **replan để sơn lại chỗ đó**. (Sách hẹn quay lại ví dụ này ở trang 441.)
- **Continuous** agent: ngoài việc xử lý sự kiện bất ngờ, còn **sửa plan** hợp lý nếu thêm goal "có bữa tối trên bàn" khiến plan sơn phải **hoãn lại**.

**Kết hợp trong thực tế.** Nhà sản xuất ô tô bán **lốp dự phòng** và **túi khí** — hiện thân vật lý của các nhánh conditional plan cho thủng lốp/tai nạn; trong khi **hầu hết tài xế** không bao giờ nghĩ tới các khả năng đó, nên họ phản ứng như **replanning agent**. Nói chung agent chỉ tạo conditional plan cho **contingency có hậu quả quan trọng** và **có xác suất đáng kể** xảy ra sai: tài xế dự định **băng qua Sahara** nên xét tường minh khả năng hỏng xe; đi **siêu thị** thì cần ít chuẩn bị hơn. Các agent trong chương này xử lý indeterminacy nhưng **không** có khả năng **đánh đổi giữa xác suất thành công và chi phí xây plan**; chương 16 cho công cụ bổ sung cho việc đó. (trang PDF 461)

### 12.4 Conditional planning (trang PDF 462–469)

> **[KHÔNG RÕ: trang PDF 462 (sách 433) không có lớp văn bản — có thể là trang scan/ảnh].** Phần định nghĩa mở đầu của 12.4 và **Equation (12.1)** (disjunctive effect của `Left`, `AtL ∨ AtR`) nằm trên trang này và **không** lấy được từ raw.

**Conditional step.** Một conditional step có dạng "nếu `<test>` thì … nếu không …", trong đó `<test>` là **hàm Boolean của các biến trạng thái**. Ví dụ trong vacuum world: `if AtL ∧ CleanL then Right else Suck`. Thực thi bước như vậy diễn ra theo cách hiển nhiên; **lồng** các conditional step khiến plan trở thành **cây**. (trang PDF 463)

**Games against nature.** Ta muốn conditional plan **đúng bất kể** kết cục action nào thực sự xảy ra. Bài toán này đã gặp ở dạng khác: trong **game hai người** (chương 6) ta muốn nước đi **thắng bất kể** đối thủ đi gì. Vì vậy bài toán lập kế hoạch không tất định thường được gọi là **games against nature**. (trang PDF 463)

**Ví dụ "double Murphy" vacuum world.** Trạng thái đầu: robot ở **ô phải** của thế giới sạch; môi trường fully observable nên agent biết đầy đủ `AtR ∧ CleanL ∧ CleanR`. Goal: robot ở **ô trái** của thế giới sạch. Bài toán tầm thường nếu không có **double Murphy** vacuum cleaner: đôi khi nó **thả bụi** khi di chuyển tới ô đích sạch, và đôi khi **thả bụi** nếu `Suck` áp lên ô sạch. "Game tree" ở Figure 12.9: agent hành động ở **state node** (OR node), **nature** quyết định kết cục ở **chance node** (AND node, vẽ bằng vòng tròn, có cung nối các nhánh ra). **Nghiệm** là một **subtree** thoả: (1) **mọi leaf là goal node**, (2) **chỉ định một action** ở mỗi state node, (3) **bao gồm mọi nhánh kết cục** ở mỗi chance node. Nghiệm (đường đậm trong hình) ứng với plan `[Left, if AtL ∧ CleanL ∧ CleanR then [] else Suck]`. (Vì đang dùng state-space planner, test trong conditional step là **mô tả trạng thái đầy đủ**.) (trang PDF 463)

**AND-OR-GRAPH-SEARCH.** So với minimax (Figure 6.3) có hai sửa đổi: (1) node MAX/MIN thành node **OR/AND** — trực giác: plan phải **chọn một** action ở mọi state nó tới, nhưng phải **xử lý mọi** kết cục của action đó; (2) thuật toán trả **conditional plan** chứ không chỉ một nước: ở OR node plan là action được chọn **nối tiếp** phần sau; ở AND node plan là **chuỗi if-then-else lồng nhau** chỉ định subplan cho từng kết cục, test trong các bước này là **mô tả trạng thái đầy đủ** (có thể viết bằng `case`). Về hình thức, không gian tìm kiếm là **AND-OR graph** — như trong suy luận Horn clause chương 7, nhưng nhánh ở đây là **action** chứ không phải bước suy luận logic. (trang PDF 464)

Mã giả (Figure 12.10; đã sửa lỗi OCR, giữ nguyên cấu trúc):

```text
function AND-OR-GRAPH-SEARCH(problem) returns a conditional plan, or failure
    return OR-SEARCH(INITIAL-STATE[problem], problem, [])

function OR-SEARCH(state, problem, path) returns a conditional plan, or failure
    if GOAL-TEST[problem](state) then return the empty plan
    if state is on path then return failure
    for each action, state-set in SUCCESSORS[problem](state) do
        plan ← AND-SEARCH(state-set, problem, [state | path])
        if plan ≠ failure then return [action | plan]
    return failure

function AND-SEARCH(state-set, problem, path) returns a conditional plan, or failure
    for each s_i in state-set do
        plan_i ← OR-SEARCH(s_i, problem, path)
        if plan_i = failure then return failure
    return [if s_1 then plan_1, else if s_2 then plan_2, else … if s_{n-1} then plan_{n-1} else plan_n]
```

Giả định: `SUCCESSORS` trả về danh sách **(action, tập kết cục có thể)**; mục tiêu là tìm conditional plan **đạt goal trong mọi hoàn cảnh**. (trang PDF 464)

**Chu trình (cycles).** Một điểm then chốt là cách xử lý chu trình — thường gặp trong bài toán không tất định (action đôi khi **không có effect**, hoặc effect không mong muốn **sửa được**). Nếu state hiện tại **trùng** một state trên path từ root thì trả **failure**. Điều này **không** có nghĩa không có nghiệm từ state hiện tại; nó chỉ có nghĩa: nếu có nghiệm **không chu trình** thì nghiệm đó **phải** đạt được từ **lần xuất hiện trước** của state này, nên lần xuất hiện mới **bỏ được**. Với kiểm tra này, thuật toán **dừng trong mọi state space hữu hạn**, vì mọi path phải tới goal, dead end, hoặc state lặp. Lưu ý: thuật toán **không** kiểm tra state hiện tại có lặp lại state trên **path khác** từ root hay không (Exercise 12.15 điều tra vấn đề này). (trang PDF 464)

**Giảm test.** Plan do `AND-OR-GRAPH-SEARCH` trả về có conditional step **kiểm tra toàn bộ** mô tả trạng thái. Nhiều khi chỉ cần test **ít hơn**: nghiệm ở Figure 12.9 viết gọn `[Left, if CleanL then [] else Suck]`, vì test `CleanL` **đủ** chia các state ở AND node thành hai tập **đơn** nên sau test agent biết **chính xác** mình ở state nào. Thực ra **một chuỗi test if-then-else trên từng biến đơn luôn đủ** để chia một tập state thành các tập đơn, **với điều kiện state fully observable**; do đó có thể **giới hạn test chỉ trên biến đơn mà không mất tính tổng quát**. (trang PDF 465)

**Cyclic solutions.** Có một phức tạp cuối: **không phải lúc nào cũng thành công ngay lần đầu**, phải **thử lại**. "Triple Murphy" vacuum cleaner (thêm thói quen: đôi khi **không di chuyển** khi được lệnh — `Left` có **disjunctive effect** `AtL ∨ AtR`, theo Equation (12.1) *[phương trình này bị mất — xem cảnh báo #1]*). Khi đó `[Left, if CleanL then [] else Suck]` **không** còn bảo đảm; Figure 12.11 cho thấy **không còn nghiệm không chu trình** và `AND-OR-GRAPH-SEARCH` trả **failure**. Nhưng có **cyclic solution**: **liên tục thử `Left` cho tới khi được**. Diễn đạt bằng cách thêm **label** cho một phần plan và dùng lại label đó thay vì lặp lại plan:

```text
[L1: Left, if AtR then L1 else if CleanL then [] else Suck]
```

(Syntax tốt hơn cho phần lặp: `while AtR do Left`.) Sửa đổi cần cho `AND-OR-GRAPH-SEARCH` nằm ở Exercise 12.16. Nhận thức then chốt: **một loop trong state space quay về state `L` tương ứng với một loop trong plan quay về điểm mà subplan cho state `L` được thực thi**. (trang PDF 465)

**Cảnh báo về loop vô hạn.** Các loop này **có thể vô hạn**: không có gì trong biểu diễn action của triple Murphy nói rằng `Left` **cuối cùng sẽ** thành công. Vì vậy **cyclic plan ít được mong muốn hơn acyclic plan**, nhưng vẫn có thể coi là nghiệm **với điều kiện mọi leaf là goal state và một leaf đạt được từ mọi điểm trong plan**. (trang PDF 465–466)

#### Conditional planning in partially observable environments (trang PDF 466–469)

Fully observable có lợi thế: test conditional có thể hỏi **bất kỳ** câu gì và chắc chắn có trả lời. Trong thực tế **partial observability phổ biến hơn**. Cách đơn giản nhất để mô hình hoá: **trạng thái đầu thuộc một state set** — state set là cách mô tả **belief state** ban đầu của agent (liên hệ mục 3.6). Ví dụ: vacuum agent biết mình ở ô phải và ô đó sạch, nhưng **không cảm nhận được** bụi ở ô khác ⇒ theo hiểu biết của nó có **hai** state: ô trái có thể sạch hoặc bẩn. Belief state này đánh dấu **A** ở Figure 12.12 (một phần AND-OR graph cho "alternate double Murphy" world, trong đó bụi **có thể bị để lại** khi agent rời một ô sạch). Nếu fully observable, agent xây được nghiệm cyclic kiểu "đi trái phải liên tục, hút bụi mỗi khi xuất hiện, tới khi cả hai ô sạch và mình ở ô trái" (Exercise 12.16). Nhưng với **local dirt sensing**, plan này **không thực thi được** vì **không xác định được** giá trị chân lý của test "both squares are clean". (trang PDF 466)

**Xây AND-OR graph.** Từ belief state **A**, xét kết cục của `Left` (các action khác vô nghĩa). Vì agent có thể **để lại bụi**, hai thế giới khả dĩ ban đầu thành **bốn** thế giới khả dĩ, hiển thị ở **B** và **C** — thành **hai belief state** phân biệt **theo thông tin sensor sẵn có**: ở **B** agent biết `CleanL`; ở **C** nó biết `¬CleanL`. Từ **C**, dọn bụi đưa agent tới **B**. Từ **B**, đi `Right` có thể để lại bụi, nên lại có **bốn** thế giới khả dĩ, chia theo hiểu biết của agent về `CleanR`: quay lại **A** (nếu biết `CleanR`) hoặc belief state **D** (nếu biết `¬CleanR`). Tổng kết: **môi trường không tất định + quan sát một phần cho ta một AND-OR graph của các belief state**; conditional plan tìm được bằng **đúng thuật toán** như trường hợp fully observable, tức `AND-OR-GRAPH-SEARCH`. Cách hiểu khác: **belief state của agent luôn fully observable** — nó luôn biết mình biết gì; bài toán fully observable chuẩn chỉ là **trường hợp riêng** khi mọi belief state là tập **đơn** chứa đúng một state vật lý. (trang PDF 466)

> **Chú thích của sách (footnote 10, quan trọng):** các thế giới **không** được phân loại theo việc có bụi bị để lại hay không. **Branching trong belief-state space gây ra bởi các kết cục *hiểu biết* khác nhau, không phải bởi các kết cục *vật lý* khác nhau.** (trang PDF 466)

**Ba lựa chọn biểu diễn belief state:**
1. **Tập mô tả trạng thái đầy đủ.** Ví dụ belief state đầu ở Figure 12.12 là `{(AtR ∧ CleanR ∧ CleanL), (AtR ∧ CleanR ∧ ¬CleanL)}`. Đơn giản nhưng **rất đắt**: với `n` proposition Boolean định nghĩa state, belief state có thể chứa **O(2ⁿ)** mô tả state vật lý, mỗi mô tả **O(n)**. Belief state lớn hàm mũ xảy ra **bất cứ khi nào** agent chỉ biết **một phần** proposition — càng biết ít, càng nhiều state khả dĩ.
2. **Câu logic** nắm đúng tập possible world của belief state. Belief state đầu viết `AtR ∧ CleanR`. Rõ ràng **mọi** belief state nắm được **chính xác** bằng một câu logic (nếu cần thì **tuyển** của mọi conjunctive state description), và ví dụ cho thấy có thể có câu **gọn hơn**. Nhược điểm: có **nhiều câu tương đương logic** mô tả **cùng** belief state, nên **kiểm tra state lặp** trong graph search có thể cần **chứng minh định lý tổng quát**. Vì vậy cần **biểu diễn canonical** — mỗi belief state ứng đúng **một** câu. Một biểu diễn như vậy: **hội các literal sắp theo tên proposition** (`AtR ∧ CleanR`); đây chính là biểu diễn state chuẩn dưới **open-world assumption** của chương 11. Không phải mọi câu logic viết được dạng này — ví dụ **không** biểu diễn được `AtL ∨ ¬CleanR` — nhưng nhiều miền xử lý được. (footnote 11: biểu diễn canonical nổi tiếng nhất cho câu propositional tổng quát là **binary decision diagram (BDD)**, Bryant 1992.)
3. **Knowledge propositions** mô tả **hiểu biết** của agent (xem mục 7.7). Belief state đầu: `K(AtR) ∧ K(CleanR)`. `K` nghĩa "knows that", `K(P)` = agent biết `P` đúng (footnote 12: cùng ký hiệu dùng cho circuit-based agent ở chương 7; một số tác giả dùng nó với nghĩa "knows whether P is true"; chuyển giữa hai biểu diễn là **thẳng**). Dùng **closed-world assumption**: nếu một knowledge proposition **không** xuất hiện trong danh sách thì được coi là **false** — ví dụ `¬K(CleanL)` và `¬K(¬CleanL)` là **hiển ngôn** trong câu trên, nên nó nắm được việc agent **không biết** giá trị chân lý của `CleanL`. (trang PDF 467–468)

Sách chọn **lựa chọn 3** vì mô tả sensing **sống động hơn** và vì đã biết viết STRIPS với closed-world assumption. Ở cả hai lựa chọn 2 và 3, mỗi proposition symbol có thể xuất hiện theo **một trong ba** cách: **positive, negative, unknown** ⇒ có đúng **3ⁿ** belief state mô tả được. Nhưng tập belief state là **powerset** của tập state vật lý: có **2ⁿ** state vật lý ⇒ có **2^{2ⁿ}** belief state — **nhiều hơn hẳn 3ⁿ**, nên lựa chọn 2 và 3 **khá hạn chế** làm biểu diễn belief state. Điều này **hiện được tin là không tránh được**, vì bất kỳ sơ đồ nào biểu diễn được **mọi** belief state sẽ cần **O(log₂(2^{2ⁿ})) = O(2ⁿ) bit** cho mỗi belief state trong trường hợp xấu nhất; các sơ đồ đơn giản của sách cần **O(n) bit**, tức **đánh đổi tính diễn đạt lấy tính gọn**. Cụ thể: nếu một action có một precondition **chưa biết** xảy ra, belief state kết quả **không** biểu diễn được chính xác và kết cục action trở thành **không biết**. (trang PDF 468)

**Sensing: automatic vs active.**
- **Automatic sensing**: ở **mỗi** bước thời gian agent nhận **toàn bộ** percept sẵn có (ví dụ Figure 12.12 giả định automatic sensing vị trí và bụi cục bộ).
- **Active sensing**: percept **chỉ** có được khi thực thi **sensory action** cụ thể, ví dụ `CheckDirt` và `CheckLocation`.

**Action description với knowledge propositions** (automatic local dirt sensing, hành động `Left`; theo luật của thế giới, agent **có thể hoặc không** để lại bụi nếu ô đó sạch — về **physical effect** đây là **disjunctive**, nhưng về **knowledge effect** nó chỉ **xoá** hiểu biết của agent về `CleanR`; agent **cũng sẽ biết** `CleanL` đúng hay sai nhờ local dirt sensing, và biết mình `AtL`):

```text
Action(Left, PRECOND: AtR,
       EFFECT:  K(AtL) ∧ ¬K(AtR) ∧
                when CleanR: ¬K(CleanR) ∧
                when CleanL: K(CleanL) ∧
                when ¬CleanL: K(¬CleanL) ) .        -- Equation (12.2)
```

Lưu ý: **precondition và when condition là proposition thường, không phải knowledge proposition**. Đúng thế, vì **kết cục của action phụ thuộc thế giới thật**; nhưng kiểm tra chúng khi chỉ có belief state ra sao? Nếu agent biết `K(AtR)` trong belief state hiện tại thì `AtR` **phải** đúng trong state vật lý hiện tại và action **áp dụng được**. Nếu agent **không** biết một proposition — ví dụ when condition `CleanL` — thì belief state **phải** chứa cả thế giới `CleanL` đúng lẫn `CleanL` sai; **chính điều đó** sinh ra nhiều belief state kết quả. Cụ thể: nếu trạng thái đầu là `K(AtR) ∧ K(¬CleanR)` thì sau `Left`, hai belief state kết quả là `K(AtL) ∧ K(CleanL)` và `K(AtL) ∧ K(¬CleanL)`; trong cả hai, `CleanL` **đã biết**, nên test `CleanL` dùng được trong plan. (trang PDF 468–469)

**Active sensing.** Sau khi đi `Left`, agent **không** biết ô trái có bẩn không, nên **hai conditional effect cuối không còn** trong mô tả action ở Equation (12.2). Để biết, agent dùng `CheckDirt`:

```text
Action(CheckDirt,
       EFFECT: when AtL ∧ CleanL:   K(CleanL) ∧
               when AtL ∧ ¬CleanL:  K(¬CleanL) ∧
               when AtR ∧ CleanR:   K(CleanR) ∧
               when AtR ∧ ¬CleanR:  K(¬CleanR) ) .  -- Equation (12.3)
```

Dễ chứng minh: `Left` rồi `CheckDirt` trong chế độ active sensing cho **đúng hai belief state** như `Left` cho trong chế độ automatic. Với active sensing, **luôn đúng** rằng **physical action ánh xạ một belief state thành đúng một belief state kế tiếp**; **nhiều** belief state chỉ có thể được đưa vào bởi **sensory action**, vì sensory action cung cấp tri thức cụ thể và nhờ đó cho phép dùng conditional test trong plan. (trang PDF 469)

**Độ phức tạp.** Cách tiếp cận dựa trên state-space AND-OR search **hiệu quả** trên một số bài test, nhưng bài khác **intractable**. Về lý thuyết, **conditional planning thuộc lớp phức tạp khó hơn classical planning**. Nhắc lại: **NP** nghĩa là một nghiệm ứng viên **kiểm tra được** trong thời gian đa thức; điều này **đúng** với classical plan (ít nhất với plan kích thước đa thức) nên classical planning **thuộc NP**. Nhưng trong conditional planning, phải kiểm tra **với mọi state có tồn tại** một path trong plan thoả goal; kiểm tra tổ hợp **"all/some"** này **không** làm được trong thời gian đa thức ⇒ conditional planning **khó hơn NP**. Lối thoát duy nhất: **bỏ qua một số contingency** khi planning và chỉ xử lý khi chúng **thực sự xảy ra** — đó là cách của mục tiếp theo. (trang PDF 469)

### 12.5 Execution monitoring and replanning (trang PDF 470–474)

**Vì sao cần.** Execution monitoring agent **kiểm tra percept** để xem mọi thứ có theo plan không. Định luật Murphy: kể cả plan tốt nhất của chuột, người và **conditional planning agent** cũng thường **thất bại**. Vấn đề là **unbounded indeterminacy** — **luôn** có hoàn cảnh không lường trước mà action description của agent **sai** với nó ⇒ execution monitoring là **thiết yếu** trong môi trường thực tế. **Replanning agent** biết phải làm gì khi có bất ngờ: **gọi planner lần nữa** để ra plan mới đạt goal; để **khỏi tốn quá nhiều thời gian planning**, thường **sửa** plan cũ — tìm cách từ state bất ngờ hiện tại **quay lại** plan. (trang PDF 470)

**Hai mức monitoring:**
- **Action monitoring** (đơn giản, **yếu**): trước khi thực thi action kế tiếp, agent xem percept để phát hiện **precondition nào của plan đã trở nên không thoả** một cách bất ngờ; nếu có, cố **quay lại đúng đường** bằng cách replan một chuỗi action đưa nó về **một điểm nào đó trong `whole-plan`**.
- **Plan monitoring** (phức tạp hơn, **hiệu quả hơn**): agent kiểm tra **toàn bộ phần plan còn lại**.

**Ví dụ double Murphy quay lại.** Trong thế giới ở Figure 12.9, đi vào ô sạch **đôi khi** thả bụi; nhưng nếu agent **không biết** hoặc **không bận tâm**, nó ra nghiệm rất đơn giản `[Left]`. Nếu khi thực thi **không** có bụi rơi xuống khi tới nơi, agent phát hiện đã đạt goal. Ngược lại, vì precondition `CleanL` của bước `Finish` **ẩn** không thoả, agent sinh plan mới `[Suck]`; thực thi plan này **luôn** thành công. (trang PDF 470)

**Sơ đồ chung.** Execution monitoring + replanning là chiến lược chung áp dụng cho **cả** fully observable **và** partially observable, và cho nhiều biểu diễn (state-space, partial-order, conditional plan). Agent giữ **cả** đoạn plan **chưa thực thi** (`plan`) **và** **plan gốc đầy đủ** (`whole-plan`). Khi precondition của action đầu trong `plan` **không** còn đúng, agent gọi planner sinh subplan gọi là **`repair`** đưa từ tình huống hiện tại tới **một state `s` trên `whole-plan`**; nối `repair` với **`continuation`** (phần `whole-plan` từ `s` trở đi) thành plan mới. Nói chung chọn `s` **càng gần** state hiện tại **càng tốt**. (Figure 12.14; trang PDF 470–471)

Mã giả (Figure 12.13; đã sửa lỗi OCR):

```text
function REPLANNING-AGENT(percept) returns an action
    static: KB, a knowledge base (includes action descriptions)
            plan, a plan, initially []
            whole-plan, a plan, initially []
            goal, a goal
    TELL(KB, MAKE-PERCEPT-SENTENCE(percept, t))
    current ← STATE-DESCRIPTION(KB, t)
    if plan = [] then
        whole-plan ← plan ← PLANNER(current, goal, KB)
    if PRECONDITIONS(FIRST(plan)) not currently true in KB then
        candidates ← SORT(whole-plan, ordered by distance to current)
        find state s in candidates such that
            failure ≠ repair ← PLANNER(current, s, KB)
        continuation ← the tail of whole-plan starting at s
        whole-plan ← plan ← APPEND(repair, continuation)
    return POP(plan)
```

`PLANNER` là **thuật toán state-space planning đầy đủ** dùng như subroutine; vòng lặp thử các điểm `p` trong `whole-plan` tìm điểm mà `PLANNER` lập được đường tới. (trang PDF 471)

**Ví dụ sơn bàn/ghế bằng replanning** (fully observable). Trạng thái đầu: ghế **blue**, bàn **green**, có lon sơn blue và lon sơn red.

```text
Init( Color(Chair, Blue) ∧ Color(Table, Green)
      ∧ ContainsColor(BC, Blue) ∧ PaintCan(BC)
      ∧ ContainsColor(RC, Red)  ∧ PaintCan(RC) )
Goal( Color(Chair, x) ∧ Color(Table, x) )

Action(Paint(object, color),
       PRECOND: HavePaint(color),
       EFFECT:  Color(object, color) )
Action(Open(can),
       PRECOND: PaintCan(can) ∧ ContainsColor(can, color),
       EFFECT:  HavePaint(color) )
```

`PLANNER` ra plan `[Start; Open(BC); Paint(Table, Blue); Finish]`. Agent thực thi: mở sơn blue, sơn bàn. Các agent ở mục trước sẽ **tuyên bố thắng**; nhưng execution monitoring agent phải kiểm tra precondition của bước `Finish` — hai món **phải cùng màu**. Giả sử agent **nhận thấy** chúng **không** cùng màu vì **sót một chỗ green** trên bàn. Agent phải tìm **vị trí** trong `whole-plan` để nhắm tới và **chuỗi repair** tới đó: nó nhận ra state hiện tại **trùng** precondition **trước** action `Paint`, nên chọn **chuỗi rỗng** cho `repair` và đặt plan lại thành `[Paint, Finish]` như vừa thử; `Paint` được **thử lại**. Hành vi này **lặp** cho tới khi bàn được nhận thấy đã sơn kín. Lưu ý: **loop được tạo bởi quá trình plan–execute–replan, không phải bởi loop tường minh trong plan**. (trang PDF 472)

**Action monitoring có thể ngốc.** Ví dụ: agent xây plan sơn ghế và bàn màu **red**; mở lon red và thấy **chỉ đủ sơn cho ghế**. Action monitoring **không phát hiện thất bại** cho tới **sau khi** ghế đã sơn, lúc đó `HavePaint(Red)` thành false. Cái cần là phát hiện thất bại **bất cứ khi nào** trạng thái khiến **phần plan còn lại không còn hiệu lực**. **Plan monitoring** làm được điều này bằng cách kiểm tra **precondition cho sự thành công của toàn bộ phần plan còn lại** — tức precondition của **từng** bước trong plan, **trừ** những precondition đã được bước khác trong phần plan còn lại đạt tới. Plan monitoring **cắt việc thực thi plan vô vọng sớm nhất có thể** thay vì chạy tới khi thất bại **thực sự** xảy ra; trong một số trường hợp nó **cứu agent khỏi thảm hoạ** khi plan vô vọng sẽ dẫn tới **dead end** không đạt được goal (footnote 13: plan monitoring làm agent **thông minh hơn bọ hung** — nó nhận ra búi phân đã mất khỏi chân và replan lấy búi khác bịt tổ). (trang PDF 472–473)

**Serendipity.** Khá dễ sửa planner để **annotate** plan tại mỗi điểm bằng precondition cho sự thành công của phần plan còn lại. Nếu mở rộng plan monitoring để kiểm tra state hiện tại có thoả **precondition của plan ở bất kỳ điểm tương lai nào** (không chỉ điểm hiện tại) thì nó tận dụng được **serendipity** — **thành công tình cờ**: nếu ai đó sơn bàn màu red **cùng lúc** agent sơn ghế red thì precondition cuối của plan được thoả (goal đã đạt) và agent **được về sớm**. (trang PDF 473)

**Quan sát một phần.** Phức tạp hơn nhiều: (1) có thể có chuyện **sai mà agent không phát hiện được**; (2) "kiểm tra precondition" có thể **cần thực thi sensing action**, mà sensing action phải **được lập kế hoạch** — hoặc lúc planning (→ quay lại conditional planning), hoặc lúc thực thi. Trường hợp xấu nhất: thực thi một sensing action có thể cần **một plan phức tạp**, plan đó lại cần monitoring và do đó **cần sensing action tiếp**, cứ thế. Nếu agent **khăng khăng** kiểm tra **mọi** precondition, nó có thể **không bao giờ** làm được việc gì. Agent nên **ưu tiên** kiểm tra các biến **quan trọng**, **có khả năng sai cao**, và **không quá đắt** để nhận biết — nhờ đó phản ứng đúng với mối đe doạ quan trọng mà không phí thời gian xem **trời có sập không**. (trang PDF 473)

**"Nó có chạy không?"** Câu hỏi **khó bất ngờ**. Nếu nghĩa là "có bảo đảm agent **luôn** đạt goal, kể cả với unbounded indeterminacy?" thì câu trả lời là **không**, vì agent có thể **vô tình** tới **dead end** như đã nói ở online search mục 4.5 — ví dụ vacuum agent có thể **không biết** pin của nó hết. **Loại trừ dead end** (giả định agent lập được plan từ **mọi** state), và giả định môi trường **thực sự** không tất định theo nghĩa plan như vậy **luôn có xác suất thành công khác 0** trong mỗi lần thực thi, thì agent **cuối cùng sẽ** đạt goal. Vậy replanning agent có năng lực **tương tự** conditional planning agent; thực ra có thể sửa conditional planner để nó chỉ xây **plan giải pháp một phần** gồm các bước dạng "**if `<test>` then plan-A else replan**". Dưới các giả định trên, plan như vậy **có thể** là nghiệm đúng cho bài toán gốc và **rẻ hơn nhiều** so với xây conditional plan đầy đủ. (trang PDF 473–474)

**Rắc rối: cố gắng vô ích (futile).** Khi các lần thử đạt goal **vô ích** — bị chặn bởi precondition/effect mà agent **không biết**. Ví dụ: sai **card key** phòng khách sạn thì **nhét/rút bao nhiêu lần cũng không** mở được cửa (footnote 14: lặp lại vô ích đúng là hành vi của **sphex wasp**, trang 37). Giải pháp: chọn **ngẫu nhiên** trong tập repair plan thay vì lặp mãi một cái — repair "xuống lễ tân lấy card key khác" sẽ là **phương án hữu ích**. Vì agent **không phân biệt được** trường hợp **thực sự không tất định** với trường hợp **vô ích**, **đa dạng hoá** repair nói chung là ý hay. (trang PDF 474)

**Giải pháp khác: học.** Sau vài lần thử, **learning agent** nên sửa action description "chìa mở được cửa"; khi đó replanner **tự động** ra plan khác, ví dụ lấy chìa mới (học kiểu này ở chương 21). (trang PDF 474)

**Ba khuyết điểm còn lại của replanning agent:** (1) **không** hoạt động được trong môi trường **real-time**; (2) **không có giới hạn** thời gian replanning, nên **không có giới hạn** thời gian quyết định action; (3) **không tự hình thành goal mới**, cũng **không nhận goal mới** thêm vào goal hiện tại ⇒ **không thể** là agent sống lâu trong môi trường phức tạp. (trang PDF 474)

### 12.6 Continuous planning (trang PDF 474–478)

**Định nghĩa.** Agent **tồn tại vô hạn** trong môi trường; **không** phải "problem solver" nhận một goal rồi plan/act tới khi đạt, mà **sống qua** chuỗi pha **goal formulation → planning → acting** luôn đổi. Thay vì coi planner và execution monitor là **hai** tiến trình (một truyền kết quả cho kia), coi chúng là **một** tiến trình trong **continuous planning agent**. Agent được xem là **luôn đang ở giữa** việc thực thi một plan — **grand plan của cuộc đời nó**. Hoạt động gồm: thực thi các bước **sẵn sàng** thực thi, **tinh luyện** plan để thoả open precondition hoặc giải xung đột, và **sửa** plan theo thông tin mới trong lúc thực thi. Khi **vừa** hình thành goal mới, agent **chưa** có action nào sẵn sàng nên sẽ dành một lúc **sinh plan bộ phận**; nhưng **hoàn toàn có thể** bắt đầu thực thi **trước khi** plan xong, đặc biệt khi có các subgoal **độc lập**. Agent **monitor thế giới liên tục**, cập nhật mô hình thế giới từ percept mới **dù** đang suy nghĩ dở. (trang PDF 474)

**`CONTINUOUS-POP-AGENT`** dùng partial-order plan để biểu diễn hoạt động dự định. Đơn giản hoá: giả định fully observable (kỹ thuật mở rộng được cho partially observable).

**Ví dụ blocks world.** Action schema, **nguyên văn raw** (có lỗi OCR, xem cảnh báo #5):

```text
Action(Move(x, y),
       PRECOND: Clear(z) ∧ Clear(y) ∧ On(x, x),
       EFFECT:  On(z, y) ∧ ¬Ciear(z) ∧ ¬On(x, z) ∧ ¬Clear(y) )
```

Raw ghi: "The action we will need is `Move(x, y)`, which moves block `x` onto block `y`, provided that both are clear." Hai điều kiện đọc được từ **câu văn** (đáng tin hơn text layer của công thức): (1) action chuyển `x` lên `y`; (2) `x` và `y` đều phải **clear**. Phần công thức bị OCR làm biến dạng (`z` ↔ `x`, `¬Ciear` ↔ `¬Clear`) nên **không** được dùng làm căn cứ.

Agent cần **tự** hình thành goal (sách không bàn goal formulation ở đây) và giả định nó được **cho biết** (hoặc tự quyết) goal `On(C, D) ∧ On(D, B)`. Khác mọi agent trước (chờ planner trả nghiệm đầy đủ rồi mới làm gì đó), agent này xây plan **tăng dần**, mỗi increment tốn **thời gian bị chặn**; sau mỗi increment nó trả `NoOp` và **kiểm tra percept** lần nữa. Plan ban đầu (Figure 12.16): dù precondition của **cả hai** action đều được `Start` thoả, vẫn có **ordering constraint** đặt `Move(D, B)` **trước** `Move(C, D)` — cần để `Clear(D)` **vẫn đúng** cho tới khi `Move(D, B)` xong. Trong suốt quá trình, **`Start` luôn là label cho state hiện tại**; agent cập nhật state sau mỗi action. (trang PDF 474–475)

**Diễn biến (Figure 12.15).** Trước khi agent hành động, **nature xen vào**: một agent bên ngoài (có lẽ giáo viên sốt ruột) **chuyển D lên B**, thế giới sang trạng thái (b). Agent **nhận thấy**, biết `Clear(B)` và `On(D, G)` **không còn đúng**, cập nhật mô hình state hiện tại. Các **causal link** đã cung cấp `Clear(B)` và `On(D, G)` cho `Move(D, B)` **mất hiệu lực** và **phải bỏ**; plan mới (Figure 12.17) **không đầy đủ**: hai precondition của `Move(D, B)` **mở**, và precondition `On(D, y)` **chưa instantiate** vì **không còn lý do** giả định chuyển từ `G`. (trang PDF 475–476)

**Extend causal link.** Agent **tận dụng** sự can thiệp "có ích": nhận ra causal link `Move(D, B) --On(D,B)--> Finish` **có thể thay** bằng link **trực tiếp** từ `Start` tới `Finish`. Quá trình này gọi là **extending a causal link**, làm **bất cứ khi nào** một điều kiện có thể được cung cấp bởi một step **sớm hơn** thay vì step **muộn hơn** mà **không gây xung đột mới**. (trang PDF 477)

**Redundant step.** Sau khi bỏ link cũ từ `Move(D, B)` tới `Finish`, `Move(D, B)` **không cung cấp causal link nào** ⇒ nó là **redundant step**. **Mọi** redundant step và **mọi** link cung cấp cho chúng **bị bỏ** khỏi plan (Figure 12.18). (trang PDF 477)

**Thực thi và thất bại.** `Move(C, D)` sẵn sàng thực thi (mọi precondition được `Start` thoả, không step nào khác **buộc phải** trước nó, không xung đột với link nào) ⇒ **bỏ** step khỏi plan và **thực thi**. Nhưng agent **vụng về**, **thả C lên A** thay vì D (trạng thái (c)). Plan mới (Figure 12.19): **không còn action nào** nhưng **vẫn còn** open condition cho bước `Finish`. Agent **plan cho open condition** đó: lại `Move(C, D)` thoả goal, precondition được các causal link **mới** từ `Start` thoả (Figure 12.20). `Move(C, D)` lại sẵn sàng; **lần này thành công** (trạng thái (d)). Sau khi bỏ step, điều kiện goal `On(C, D)` **lại mở**, nhưng vì `Start` đã được cập nhật theo state mới, goal **được thoả ngay** bằng link từ `Start` — **diễn biến bình thường khi action thành công** (Figure 12.21). Khi mọi điều kiện goal được `Start` thoả và không còn action, agent **tự do bỏ goal khỏi `Finish`** và **hình thành goal mới**. (trang PDF 477–478)

**Plan flaw — bảy loại.** POP là thuật toán **flaw-removal** với **hai** flaw: open precondition và causal conflict. Continuous planning agent xử lý **phổ rộng hơn nhiều**:

| # | Flaw | Cách xử lý |
|---|---|---|
| 1 | **Missing goal** | Thêm goal (hoặc các goal) mới vào `Finish`. (Dưới continuous planning, có lẽ nên đổi tên `Finish` thành `Infinity` và `Start` thành `Current`, nhưng sách giữ truyền thống.) |
| 2 | **Open precondition** | Thêm causal link cho open precondition, chọn action **mới hoặc đã có** (như POP). |
| 3 | **Causal conflict** | Với causal link `A --p--> B` và action `C` có effect `¬p`, chọn **ordering constraint** hoặc **variable constraint** để giải (như POP). |
| 4 | **Unsupported link** | Nếu có causal link `Start --p--> A` mà `p` **không còn** đúng trong `Start`, **bỏ link**. (Ngăn thực thi action có precondition sai.) |
| 5 | **Redundant action** | Nếu action `A` **không cung cấp** causal link nào, bỏ `A` và các link của nó. (Cho phép tận dụng sự kiện **tình cờ có lợi**.) |
| 6 | **Unexecuted action** | Nếu action `A` (khác `Finish`) có precondition được `Start` thoả, **không** action nào khác (ngoài `Start`) **buộc phải** trước nó, và **không xung đột** với causal link nào, thì bỏ `A` cùng các causal link của nó và **trả `A`** làm action cần thực thi. |
| 7 | **Unnecessary historical goal** | Nếu **không** còn open precondition và **không** còn action trong plan (mọi causal link đi trực tiếp `Start → Finish`) thì **đã đạt** tập goal hiện tại; bỏ goal và link tới chúng để **đón goal mới**. |

(nguồn: `12_planning_real_world.md`, trang PDF 477–478)

```text
function CONTINUOUS-POP-AGENT(percept) returns an action
    static: plan, a plan, initially with just Start, Finish
    action ← NoOp (the default)
    EFFECTS[Start] ← UPDATE(EFFECTS[Start], percept)
    REMOVE-FLAW(plan)          // possibly updating action
    return action
```

Figure 12.22. Chu trình "**perceive, remove flaw, act**": giữ plan **thường trực** trong KB, mỗi lượt **bỏ một** flaw rồi **làm một** action (thường là `NoOp`) và lặp. Agent này xử lý được nhiều vấn đề đã nêu ở phần bàn về replanning agent (trang 445): **hành động được trong real time**, xử lý **serendipity**, **tự hình thành goal**, và xử lý **sự kiện bất ngờ ảnh hưởng plan tương lai**. (trang PDF 478)

### 12.7 Multiagent planning (trang PDF 478–483)

**Vì sao không chỉ "coi agent khác là một phần môi trường".** Có thể nhúng agent khác vào mô hình môi trường mà **không** đổi thuật toán, nhưng thường **hiệu năng kém** vì **đối xử với agent khác không giống đối xử với nature**: nature (người ta giả định) **thờ ơ** với ý định của agent (footnote 15: cư dân Vương quốc Anh — nơi **chỉ cần** lên kế hoạch picnic là **chắc chắn** mưa — có thể không đồng ý), còn agent khác thì **không** thờ ơ. (trang PDF 478)

#### Cooperation: joint goals and plans (trang PDF 479–480)

Hai agent chơi **doubles tennis** có **joint goal** thắng trận, sinh ra nhiều subgoal; ví dụ tại một điểm của trận, họ có joint goal **trả bóng** vừa bị đánh sang và **bảo đảm ít nhất một người** đang chắn **lưới**.

```text
Agents(A, B)
Init( At(A, [Left, Baseline]) ∧ At(B, [Right, Net])
      ∧ Approaching(Ball, [Right, Baseline])
      ∧ Partner(A, B) ∧ Partner(B, A) )
Goal( Returned(Ball) ∧ At(agent, [x, Net]) )

Action(Hit(agent, Ball),
       PRECOND: Approaching(Ball, [x, y]) ∧ At(agent, [x, y])
                ∧ Partner(agent, partner) ∧ ¬At(partner, [x, y]),
       EFFECT:  Returned(Ball) )
Action(Go(agent, [x, y]),
       PRECOND: At(agent, [a, b]),
       EFFECT:  At(agent, [x, y]) ∧ ¬At(agent, [a, b]) )
```

Figure 12.23. Bốn vị trí khả dĩ: `[Left, Baseline]`, `[Right, Baseline]`, `[Left, Net]`, `[Right, Net]`; bóng trả được **nếu đúng một** người chơi ở **đúng chỗ**. Hai điểm mới: `Agents(A, B)` khai báo **hai** agent tham gia (đối thủ **không** được coi là agent trong bài toán này), và **mỗi action nêu tường minh agent như tham số** vì phải theo dõi **ai làm gì**. (trang PDF 479)

**Joint plan.** Nghiệm của bài toán multiagent planning là **joint plan** gồm action cho **từng** agent; nó là nghiệm **nếu** goal đạt được khi **mỗi** agent làm đúng phần được giao.

```text
PLAN 1:  A: [Go(A, [Right, Baseline]), Hit(A, Ball)]
         B: [NoOp(B), NoOp(B)]

PLAN 2:  A: [Go(A, [Left, Net]), NoOp(A)]
         B: [Go(B, [Right, Baseline]), Hit(B, Ball)]
```

Nếu **mọi** agent có **cùng** knowledge base và đây là nghiệm **duy nhất** thì tốt: mỗi agent tự tìm ra rồi **cùng** thực thi. Nhưng có **plan thứ hai** thoả goal **tốt như** plan thứ nhất. Nếu A chọn plan 2 còn B chọn plan 1 thì **không ai** trả bóng; ngược lại nếu A chọn 1 và B chọn 2 thì họ có thể **đâm vào nhau**; không ai trả bóng và lưới có thể **bị bỏ trống**. Vì vậy: **tồn tại joint plan đúng KHÔNG có nghĩa goal sẽ đạt**. Agent cần cơ chế **coordination** để **cùng** chọn một joint plan; hơn nữa, điều đó phải là **common knowledge** (chương 10) giữa các agent rằng **một** joint plan cụ thể **sẽ** được thực thi. (trang PDF 480–481)

#### Multibody planning (trang PDF 480–481)

**Multibody planning** = bài toán dựng **joint plan đúng**, gác vấn đề coordination lại; bản chất là bài toán planning của **một** agent tập trung có thể **ra lệnh** cho nhiều thực thể vật lý. Trong trường hợp **thực sự** multiagent, nó cho mỗi agent biết **các joint plan khả dĩ** sẽ thành công nếu thực thi chung. Cách tiếp cận dựa trên **partial-order planning** (mục 11.3), giả định **full observability**. Có **một** vấn đề mới: môi trường **không còn thực sự tĩnh** vì agent khác có thể hành động trong lúc agent này đang suy nghĩ ⇒ cần quan tâm **synchronization**. Để đơn giản: giả định **mọi action mất cùng thời gian** và các action ở **mỗi điểm** của joint plan là **đồng thời**. (trang PDF 480)

**Joint action.** Tại mỗi thời điểm, **mỗi** agent thực thi **đúng một** action (có thể là `NoOp`); tập action đồng thời đó là **joint action** — ví dụ `⟨NoOp(A), Hit(B, Ball)⟩`. **Joint plan** là **đồ thị có thứ tự bộ phận của các joint action**; Plan 2 ở trên được biểu diễn:

```text
⟨Go(A, [Left, Net]), Go(B, [Right, Baseline])⟩
⟨NoOp(A), Hit(B, Ball)⟩
```

Có thể dùng **POP chuẩn** trên **tập mọi joint action khả dĩ**, nhưng **kích thước** tập này là vấn đề: với **10** action và **5** agent ta có **10⁵** joint action; vừa **mệt** khi phải chỉ định precondition/effect của từng cái cho đúng, vừa **không hiệu quả** khi planning với tập lớn như vậy. (trang PDF 481)

**Giải pháp: định nghĩa joint action *ngầm*.** Mô tả **cách mỗi action riêng lẻ tương tác với action khác**; đơn giản hơn vì **hầu hết action độc lập với hầu hết action khác**, chỉ cần liệt kê **vài** action thực sự tương tác. Cách làm: bổ sung vào action description STRIPS/ADL chuẩn một **concurrent action list** — giống precondition, nhưng thay vì mô tả **biến trạng thái**, nó mô tả **action** phải/không được thực thi **đồng thời**.

```text
Action(Hit(A, Ball),
       CONCURRENT: ¬Hit(B, Ball)
       PRECOND: Approaching(Ball, [x, y]) ∧ At(A, [x, y]),
       EFFECT:  Returned(Ball) )

Action(Carry(A, cooler, here, there),
       CONCURRENT: Carry(B, cooler, here, there)
       PRECOND: At(A, here) ∧ At(cooler, here) ∧ Cooler(cooler),
       EFFECT:  At(A, there) ∧ At(cooler, there)
                ∧ ¬At(A, here) ∧ ¬At(cooler, here) )
```

Ví dụ 1 là ràng buộc **cấm đồng thời** (không có `Hit` khác của agent khác trong lúc `Hit` này chạy). Ví dụ 2 là **yêu cầu đồng thời**: `A` không được `Carry` trừ khi có agent `B` **đồng thời** `Carry` **cùng** cái cooler. (trang PDF 481–482)

**Ba khác biệt so với POP:**
1. Ngoài quan hệ thứ tự `A ≺ B`, cho phép `A = B` (**concurrent**) và `A ≼ B` (**before or concurrent**).
2. Khi action mới có **required concurrent action**, phải **instantiate** các action đó, dùng action **mới hoặc đã có** trong plan.
3. **Prohibited concurrent action** là **nguồn ràng buộc thêm**; mỗi ràng buộc phải giải bằng cách **buộc** các action xung đột **trước hoặc sau** nhau.

Biểu diễn này cho tương đương POP cho miền **multibody**; có thể mở rộng với các refinement của hai chương trước (HTN, partial observability, conditional, execution monitoring, replanning) nhưng **ngoài phạm vi** sách. (trang PDF 482)

#### Coordination mechanisms (trang PDF 481–483)

**Convention.** Cách đơn giản nhất để một nhóm agent **bảo đảm đồng thuận** về joint plan là **chấp nhận một convention trước khi** tham gia hoạt động chung. Convention là **bất kỳ ràng buộc nào** lên việc chọn joint plan, **ngoài** ràng buộc cơ bản là joint plan phải **chạy được** nếu mọi agent chấp nhận nó. Ví dụ: "**bám phần sân của mình**" khiến cặp đôi chọn **plan 2**; "**một người luôn ở lưới**" dẫn tới **plan 1**. Có convention — như **lái xe đúng phía** — được chấp nhận **rộng** đến mức thành **social law**; **ngôn ngữ** của con người cũng xem được như convention. (trang PDF 481–482)

**Domain-specific vs domain-independent.** Convention ở đoạn trên là **domain-specific** và hiện thực được bằng cách **ràng buộc action description** để loại vi phạm. Cách **tổng quát** hơn: **convention độc lập miền** — nếu **mỗi** agent chạy **cùng** thuật toán multibody planning với **cùng** đầu vào, nó có thể theo convention "**thực thi joint plan khả thi đầu tiên tìm được**", tin rằng agent khác sẽ **đi tới cùng lựa chọn**. Chiến lược **vững hơn nhưng đắt hơn**: sinh **mọi** joint plan rồi chọn cái, ví dụ, có **biểu diễn in ra đứng đầu theo alphabet**. (trang PDF 482–483)

**Convention tiến hoá.** Convention có thể hình thành qua **tiến hoá**: quần thể **côn trùng xã hội** thực thi joint plan rất công phu, được **tạo thuận** bởi **cấu tạo gen chung** của các cá thể; **tuân thủ** còn được **cưỡng chế** vì **lệch convention** làm **giảm fitness** tiến hoá, nên **bất kỳ** joint plan khả thi nào cũng có thể thành **cân bằng ổn định**. Tương tự với **phát triển ngôn ngữ** ở người: điều quan trọng **không phải** mỗi cá nhân nói **ngôn ngữ nào**, mà là **mọi** cá nhân nói **cùng một** ngôn ngữ. Ví dụ cuối: **hành vi đàn** của chim — mô phỏng hợp lý nếu **mỗi** agent chim ("birdoid" hay "boid") thực thi **ba luật** sau, với **một** phương pháp **kết hợp** nào đó:
1. **Separation**: **lái ra xa** hàng xóm khi bắt đầu **quá gần**.
2. **Cohesion**: **lái về** vị trí **trung bình** của hàng xóm.
3. **Alignment**: **lái về** **hướng** (heading) **trung bình** của hàng xóm.

Nếu **mọi** con chim thực thi **cùng** policy, đàn thể hiện **emergent behavior**: bay như một **vật thể tựa cứng** với **mật độ gần như không đổi**, **không tản ra** theo thời gian. Như với côn trùng, **không cần** mỗi agent **có** joint plan mô hình hoá action của agent khác. (trang PDF 483)

**Hạn chế của convention.** Thường convention được chấp nhận để **phủ một universe** các bài toán multiagent, thay vì **phát triển mới** cho từng bài ⇒ có thể dẫn tới **cứng nhắc và sụp đổ**, như thấy ở doubles tennis khi bóng **gần đúng giữa** hai người. **Không có** convention áp dụng được thì agent dùng **communication** để đạt **common knowledge** về một joint plan khả thi: người chơi có thể **hét "Mine!"** hoặc **"Yours!"** để chỉ joint plan ưa thích. Cơ chế communication được bàn sâu ở chương 22 — nơi sách lưu ý **communication không nhất thiết** là trao đổi **lời nói**: một người chơi có thể **truyền đạt** joint plan ưa thích **chỉ bằng cách thực thi phần đầu** của nó. Trong bài toán tennis, nếu `A` **tiến ra lưới** thì `B` **buộc phải** lùi về baseline để đánh bóng, vì **plan 2** là joint plan **duy nhất** bắt đầu bằng việc `A` ra lưới. Cách coordination này — đôi khi gọi là **plan recognition** — **chạy được** khi **một** action (hoặc chuỗi ngắn) **đủ** xác định joint plan **không nhập nhằng**. (trang PDF 483)

**Ai chịu trách nhiệm?** Có thể đặt **lên người thiết kế agent** hoặc **lên chính agent**:
- **Người thiết kế**: trước khi agent bắt đầu plan, **chứng minh** policy/strategy của chúng sẽ **thành công**; agent có thể **reactive** nếu điều đó hiệu quả với môi trường, và **không cần** mô hình tường minh về agent khác.
- **Agent (deliberative)**: phải **chứng minh** (hoặc thể hiện) plan của mình **hiệu quả**, **tính tới** lập luận của agent khác. Ví dụ hai logical agent `A`, `B` cùng có định nghĩa:

```text
∀p, s  Feasible(p, s) ⇔ CommonKnowledge({A, B}, Achieves(p, s, Goal))
```

Nghĩa: trong **mọi** tình huống `s`, plan `p` là **joint plan khả thi** tại `s` **nếu** đó là **common knowledge** giữa các agent rằng `p` **sẽ đạt** goal. Cần thêm **axiom** để thiết lập **common knowledge** về **joint intention** thực thi một joint plan cụ thể; **chỉ khi đó** agent mới **bắt đầu** hành động. (trang PDF 483–484)

#### Competition (trang PDF 483→454)

Không phải mọi môi trường multiagent là **hợp tác**: agent có **utility function xung đột** thì **cạnh tranh**; ví dụ **two-player zero-sum game** như cờ. Agent chơi cờ phải xét nước đi khả dĩ của **đối thủ** vài bước tới. Tức agent trong môi trường cạnh tranh phải: **(a)** nhận ra **có** agent khác; **(b)** tính **một số** plan khả dĩ của agent khác; **(c)** tính **cách** plan của agent khác **tương tác** với plan của mình; **(d)** quyết định action tốt nhất **xét các tương tác đó**. Vậy **cạnh tranh, như hợp tác, cần mô hình plan của agent khác** — nhưng **không có** cam kết về joint plan. Mục 12.4 đã nêu tương tự giữa game và bài toán conditional planning: `AND-OR-GRAPH-SEARCH` (Figure 12.10) xây plan đúng dưới **giả định xấu nhất** về môi trường nên dùng được trong tình huống **cạnh tranh** khi agent chỉ quan tâm **thành công/thất bại**; khi agent và đối thủ đều quan tâm **cost** của plan thì **minimax** là thích hợp. **Tới nay có rất ít công trình** kết hợp minimax với các phương pháp **vượt** mô hình state-space search của chương 6 (POP, HTN); sách hẹn quay lại câu hỏi cạnh tranh ở mục 17.6 (game theory). (trang PDF 483; ghi chú: header của trang PDF 483 ghi "Section 12.7. MultiAgent Planning 454", còn nội dung Competition kéo sang trang PDF 484 — xem cảnh báo #6)

### 12.8 Summary (trang PDF 483–484)

Mười một điểm của chương:
1. Nhiều action **tiêu thụ** tài nguyên (tiền, xăng, nguyên liệu thô). Tiện khi coi chúng là **đại lượng số trong một pool** thay vì lý luận về **từng** đồng xu/tờ bạc. Action có thể **sinh ra và tiêu thụ** tài nguyên; thường **rẻ và hiệu quả** khi kiểm tra partial plan có thoả ràng buộc tài nguyên **trước khi** tinh luyện tiếp.
2. **Thời gian** là một trong những tài nguyên quan trọng nhất; xử lý bằng **thuật toán scheduling chuyên dụng**, hoặc **tích hợp** scheduling vào planning.
3. **HTN planning** cho phép agent **nhận lời khuyên** từ người thiết kế miền dưới dạng **decomposition rules**; nhờ đó **khả thi** tạo những plan **rất lớn** mà nhiều ứng dụng thực tế đòi hỏi.
4. Thuật toán planning chuẩn giả định thông tin **đầy đủ và đúng**, môi trường **tất định, fully observable**; **nhiều miền vi phạm** giả định này.
5. **Thông tin không đầy đủ** xử lý được bằng cách **lập kế hoạch dùng sensing action** để lấy thông tin cần. **Conditional plan** cho agent **cảm nhận thế giới trong lúc thực thi** để quyết định **nhánh** nào của plan để đi. Trong một số trường hợp, **sensorless/conformant planning** dựng được plan **không cần** perception. **Cả** sensorless **và** conditional plan đều dựng được bằng **tìm kiếm trong không gian belief state**.
6. **Thông tin sai** dẫn tới **precondition không được thoả** cho action và plan. **Execution monitoring** phát hiện vi phạm precondition cho việc **hoàn thành thành công** của plan.
7. **Replanning agent** dùng execution monitoring và **ghép (splice)** các repair khi cần.
8. **Continuous planning agent** **tạo goal mới** trong khi chạy và **phản ứng trong real time**.
9. **Multiagent planning** là cần thiết khi môi trường có agent khác để **hợp tác, cạnh tranh hoặc coordinate**. **Multibody planning** dựng joint plan bằng cách **phân rã hiệu quả** các joint action description, nhưng **phải** được bổ sung **một dạng coordination** để hai agent hợp tác **đồng thuận** joint plan sẽ thực thi.

Danh sách trên là **9 gạch đầu dòng đọc được trọn vẹn từ raw** (mục 12.8 mở ở giữa trang PDF 483 và tiếp sang trang PDF 484; cột trái/phải của trang 484 làm thứ tự dòng bị đảo). Không có gạch đầu dòng nào khác xuất hiện trong text layer.

## Thuật toán & độ phức tạp (Algorithms)

| Thuật toán | Nguồn | Mã giả | Độ phức tạp / điều kiện |
|---|---|---|---|
| **Critical path method (CPM)** | 12.1, Figure 12.2 | ES/LS quy hoạch động hai lượt (xuôi từ `Start`, ngược từ `Finish`) | `O(Nb)`; `N` action, `b` branching factor. **Điều kiện**: đã có partial ordering + duration; **không** ràng buộc tài nguyên ⇒ bài toán "khá dễ" |
| **MINIMUM SLACK** (heuristic) | 12.1 | Tham lam: chọn action chưa xếp có **mọi predecessor đã xếp** và **slack nhỏ nhất**, xếp start sớm nhất; cập nhật ES/LS; lặp | Không bảo đảm tối ưu (cho 130 phút thay vì 115 trên bài toán mẫu); cùng nguyên lý most-constrained-variable |
| **POP + decomposition** (HTN hybrid) | 12.2 | Sửa successor function của POP: unify `a` với `a'`, thay bằng `SUBST(θ, d)`, rồi 3 bước nối ordering/causal link, cho phép subtask sharing | **Decidable** (vì POP đủ quyết định); pure HTN **undecidable**; POP đầy đủ phải bỏ nhiều pruning |
| **HTN decomposition tree** | 12.2 Discussion | `1 + k + … + k^{log_k n} = (n−1)/(k−1)` internal node; `d^{(n−1)/(k−1)}` cây | So với `O(b^n)` của forward state-space; giữ `d` nhỏ, `k` lớn ⇒ tiết kiệm lớn |
| **AND-OR-GRAPH-SEARCH** | 12.4, Figure 12.10 | `OR-SEARCH` / `AND-SEARCH` đệ quy, depth-first, kiểm tra state-on-path | **Dừng** trong mọi state space **hữu hạn**; trả `failure` nếu chỉ có nghiệm cyclic; conditional planning **khó hơn NP** |
| **REPLANNING-AGENT** | 12.5, Figure 12.13 | `TELL` percept → cập nhật `current` → nếu plan rỗng thì gọi `PLANNER` → nếu precondition `FIRST(plan)` sai thì sort `whole-plan` theo khoảng cách, tìm `s` để `PLANNER` lập `repair`, nối `repair + continuation` | Không giới hạn thời gian replanning; **không** chạy real-time; giả định **không** có dead end thì "eventually" đạt goal |
| **CONTINUOUS-POP-AGENT** | 12.6, Figure 12.22 | `EFFECTS[Start] ← UPDATE(...)`; `REMOVE-FLAW(plan)`; `return action` (mặc định `NoOp`) | Mỗi lượt bỏ **một** flaw ⇒ thời gian mỗi increment **bị chặn**; xử lý được sự kiện bất ngờ, serendipity, goal mới |
| **Multibody POP** | 12.7 | POP + `A = B` (concurrent), `A ≼ B`; instantiate required concurrent action; giải prohibited-concurrency bằng ordering | Tránh nổ tổ hợp `10⁵` joint action với 10 action × 5 agent |

## Số liệu & dữ kiện (Examples & data)

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Duration lắp động cơ E1→C1 / E2→C2 | 30 / 60 phút | 447 |
| Duration lắp bánh W1→C1 / W2→C2 | 30 / 15 phút | 447 |
| Duration `Inspect` | 10 phút | 447 |
| Thời gian plan tối ưu **không** ràng buộc tài nguyên | **85 phút** | 448 |
| Slack của mỗi action lắp C1 | **15 phút** | 448 |
| Slack của action trên critical path | **0** (luôn vậy) | 448 |
| Tài nguyên bài toán mở rộng | 1 engine hoist, 1 wheel station, **2** inspector | 450 |
| Thời gian plan tối ưu **có** ràng buộc tài nguyên | **115 phút** | 450 |
| Kết quả MINIMUM SLACK trên bài toán đó | **130 phút** | 451 |
| Số inspector cần đồng thời tối đa (nhận xét của sách) | **1** (nên chuyển 1 người đi) | 450 |
| Bài toán thách thức 1963 | 10 máy, 10 job, 100 action/job; **23 năm** không giải | 450 |
| Số giả thuyết sai nếu biểu diễn inspector là cá thể | **10!** cách gán | 449 |
| Số internal node của cây decomposition đều | `(n − 1)/(k − 1)` | 458 |
| Số cây decomposition đều khả dĩ | `d^{(n−1)/(k−1)}` | 458 |
| O-PLAN @ Hitachi | 350 sản phẩm, 35 máy, >2000 phép toán; schedule 30 ngày, 3 ca 8 giờ; hàng triệu bước | 459 |
| Joint action với 10 action × 5 agent | **10⁵** joint action | 481 |
| Số belief state biểu diễn được bằng knowledge proposition | **3ⁿ** (so với **2^{2ⁿ}** belief state thật) | 468 |
| Bit cần cho mỗi belief state (worst case) | `O(2ⁿ)` bit ⇒ sơ đồ đơn giản dùng `O(n)` bit | 468 |
| Số hạng trong tổng duyệt wumpus-like ở ch.12 | không nêu; nhưng `2^{12} = 4096` là ví dụ tương ứng ở ch.13 | — |
| Ngưỡng cần cảnh báo: `Duration` là effect | bài tập 12.1 | 488 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **[KHÔNG RÕ: trang PDF 462 = sách 433 không có lớp văn bản.]** Trang này chứa phần mở đầu mục 12.4 (định nghĩa conditional plan/conditional step) và **Equation (12.1)** (disjunctive effect `AtL ∨ AtR` của `Left`). Raw ghi rõ: *"trang không có lớp văn bản — có thể là trang scan/ảnh, cần OCR thủ công"*. Hệ quả: nội dung 12.4 trong topic này bắt đầu từ giữa trang 463 (`"<test> is a Boolean function…"`), và Equation (12.1) **không** trích được.
2. **Hai chỗ mất công thức hiển thị** trong ch.12: (a) công thức ES/LS ở trang PDF 448 ("The following formulas serve as a definition for ES and LS…" rồi cắt); (b) phần LS "The details are left as an exercise". Topic này diễn giải bằng lời từ đoạn văn kế tiếp, **không** chép công thức nguyên văn.
3. **Mâu thuẫn số liệu trong Figure 12.1**: phần `Init` ghi `Engine(E1, C1, 30)`, nhưng caption ghi *"Engine(E1, C1, 60) means that E1 … takes 60 minutes to install"*. Số **30** là nhất quán với phần thân hình, với `Wheels(W1,C1,30)` và với phép tính 85 phút / slack 15 phút (C1 = 30+30+10 = 70; 85−70 = 15). ⇒ Coi "60" ở caption là **lỗi OCR/bản in**, dùng **30**; đã ghi nhận tại đây thay vì sửa âm thầm.
4. **Chuỗi Taylor của `sin`/`tan`** (trang PDF 458) bị hỏng nặng trong text layer: chỉ còn `tan ≈ x + … ; sin x = x − …/6 + …/120 − …/5040` cùng các mảnh `23`, `2…`, `17…`, `7`. **Không** đủ căn cứ để phục hồi hệ số/số mũ ⇒ topic chỉ nêu **vai trò** của ví dụ (compiler `tan(x) − sin(x)`, subtask sharing) và **không** in lại chuỗi.
5. **Action schema `Move(x, y)`** ở 12.6 bị OCR sai: `PRECOND: Clear(z) ∧ Clear(y) ∧ On(x, x)` (phải là `Clear(x)`), `EFFECT: On(z, y) ∧ ¬Ciear(z) ∧ ¬On(x, z) ∧ ¬Clear(y)`. Topic giữ nguyên văn raw trong mục 12.6 và **không** tự "sửa" thành dạng chuẩn vì không có bản đối chiếu.
6. **Lệch header trong raw**: header trang PDF 483 ghi "Section 12.7. MultiAgent Planning 454" nhưng nội dung **Competition** (thuộc 12.7) tiếp tục ở trang PDF 484 với header "Section 12.8. Summary 455". Nghĩa là **12.8 bắt đầu giữa** trang 484, và phần `Competition` bị **cắt ngang** bởi header. Không mất nội dung, nhưng **ranh giới mục** không trùng ranh giới trang.
7. **Danh sách Summary bị đảo thứ tự dòng** ở chỗ ngắt trang PDF 483→484 (bố cục hai cột của sách). Đã đọc được **9** gạch đầu dòng; thứ tự trình bày trong topic này là thứ tự **logic** (resources → time → HTN → giả định → incomplete → incorrect → replanning → continuous → multiagent), khớp với mạch văn, không phải thứ tự dòng thô.
8. **Số hiệu hình/bài tập không đầy đủ**: raw không có nội dung **Figure 12.9** đầy đủ (chỉ có nhãn `GOAL`/`LOOP` rời rạc), **Figure 12.11** (chỉ có caption), **Figure 12.12** (chỉ có nhãn belief state A–D trong phần văn bản), **Figure 12.15–12.21** (chỉ có caption). Mô tả hình trong topic dựa trên **caption + văn bản**, không suy diễn chi tiết thị giác.
9. **Bài tập 12.1–12.21** tồn tại nhưng **không** phải nội dung lý thuyết; topic này **không** tóm tắt từng bài (xem "Bản đồ tiết mục" cho dải trang). Các bài được **dẫn** trong nội dung: 12.1 (Duration là effect), 12.2 (consumable resource), 12.6 (STRIPS → decomposition), 12.15 (kiểm tra state lặp), 12.16 (cyclic plan), 3.9 (missionaries-and-cannibals, dẫn chéo).
10. **Figure 12.4 có hai schedule khả dĩ** (tuỳ bên nào dùng engine station trước); sách chỉ in **schedule tối ưu 115 phút**. Topic không mô tả schedule còn lại vì raw không có nội dung thị giác của hình.

## Nguồn gốc (Provenance)

- `knowledge_base/raw/book/chapters/12_planning_real_world.md` — Chương 12, khối `## [trang 446]` … `## [trang 490]` (trang sách 417–461). Front-matter của raw: `pdf_pages: 446-490`, `book_pages: 417-461`.
- Đối chiếu số học: bảng joint distribution không thuộc chương này; các phép kiểm 85/115/130 phút, 15 phút slack, `10!`, `(n−1)/(k−1)`, `10⁵` đều tính lại từ số liệu trong raw.
- Sửa lỗi OCR: mã giả Figure 12.10, 12.13, 12.22 đã được **chuẩn hoá tên hàm** (`OR-SEARCH`, `AND-SEARCH`, `REPLANNING-AGENT`, `CONTINUOUS-POP-AGENT`, `REMOVE-FLAW`); các chỗ **không** phục hồi được ghi rõ ở mục cảnh báo.
- Footnotes của sách được đưa vào đúng vị trí: #1 consumable resource; #2 primary/secondary effect + ví dụ phá sản; #3 `Construction` phủ định `Permit`; #4 sửa đổi nhỏ cho conflict resolution; #8 belief state (mục 3.6); #9 (đùa về phụ huynh); #10 branching do **kết cục hiểu biết**; #11 BDD; #12 ký hiệu `K`; #13 bọ hung; #14 sphex wasp; #15 picnic ở Anh.

## Chủ đề liên quan (Related)

- [11 — Planning](11_planning.md) — nền tảng: STRIPS/ADL, POP, `Start`/`Finish`, causal link, open condition, conflict; chương 12 sửa trực tiếp các thuật toán này.
- [13 — Uncertainty](13_uncertainty.md) — vì sao "bảo đảm" là bất khả trong thực tế; chương 12 xử lý indeterminacy **không** dùng xác suất, chương 13 bắt đầu đưa xác suất vào.
- [05 — Constraint satisfaction](05_constraint_satisfaction.md) — heuristic most-constrained-variable mà MINIMUM SLACK dựa vào.
- [06 — Adversarial search](06_adversarial_search.md) — minimax/AND-OR và quan hệ "games against nature".
- [07 — Logical agents](07_logical_agents.md) — knowledge proposition `K`, common knowledge, wumpus world.
- [Skill: plan-under-uncertainty](../../skill_set/plan-under-uncertainty/SKILL.md) — quy trình chọn & áp dụng kỹ thuật trong chương này.
