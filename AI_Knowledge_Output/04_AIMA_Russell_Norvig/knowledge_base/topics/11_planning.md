---
source: "AIMA 2nd edition — Chapter 11. Planning (raw: 11_planning.md, PDF pages 404–445 = book pages 375–416)"
topics: [classical planning, STRIPS, ADL, PDDL, add list and delete list, forward state-space search, regression planning, planning heuristics, partial-order planning, POP, causal links, open conditions, planning graphs, GRAPHPLAN, mutex, SATPLAN, planning complexity]
last_processed: 2026-12-09
---

# 11. Planning / Lập kế hoạch

## Tóm tắt (Summary)

Planning là việc tạo ra một **chuỗi hành động** để đạt goal. Chương 11 chỉ xét **classical planning environments**: fully observable, deterministic, finite, static (chỉ thay đổi khi agent hành động), và discrete (về thời gian, action, objects, effects); planning cho môi trường partially observable hoặc stochastic là **nonclassical planning**, thuộc Chapters 12 và 17 (nguồn: 11_planning.md, trang 404).

Chương bắt đầu từ ba thất bại của problem-solving agent thuần search (irrelevant actions, thiếu heuristic, không tận dụng problem decomposition), rồi xây ngôn ngữ **STRIPS** (states = conjunction of positive ground function-free literals; actions = action schemas với preconditions + effects, hay add list/delete list; goals = conjunction of positive ground literals; **STRIPS assumption**), mở rộng lên **ADL** (negation, disjunction, quantifiers, equality, types, conditional effects) và chuẩn hoá bằng **PDDL**. Tiếp đó: **forward (progression)** và **backward (regression)** state-space search với các heuristic dẫn xuất tự động (số subgoal chưa thoả, subgoal independence, **set-cover**, **empty-delete-list**/ignore-delete-lists, **level cost** từ planning graph); **partial-order planning** với **causal links**, **open preconditions**, **threats/conflicts** và thuật toán **POP**; **planning graphs** và **GRAPHPLAN**; **SATPLAN** (planning as satisfiability, successor-state axioms, precondition axioms, action exclusion axioms, state constraints, symbol splitting); cuối cùng là phân tích so sánh các tiếp cận (nguồn: 11_planning.md, trang 404–438).

Ba con số định vị toàn chương: STRIPS planning là **PSPACE-complete**; xây planning graph là **polynomial** trong khi state space là **exponential**; và biểu diễn propositional có thể phình tới **583 triệu clause** cho một bài toán nhỏ (10 time step, 12 planes, 30 airports).

## Bản đồ tiết mục (Section map)

| Mục | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|
| 11.1 The Planning Problem | Vì sao search thuần thất bại; STRIPS (states/goals/actions, add & delete list, STRIPS assumption), ADL, PDDL; ví dụ air cargo, spare tire, blocks world | 404–411 | 375–382 |
| 11.2 Planning with State-space Search | Forward (progression) và backward (regression) search; relevance/consistency; heuristics: subgoal independence, set cover, empty-delete-list | 411–416 | 382–387 |
| 11.3 Partial-Order Planning | Least commitment; ordering constraints, causal links, open preconditions, conflicts; POP algorithm; unbound variables; POP heuristics | 416–424 | 387–395 |
| 11.4 Planning Graphs | Levels, persistence actions, mutex (2 loại), leveled off; level cost, serial graph, max-level/level-sum/set-level; GRAPHPLAN + EXTRACT-SOLUTION + termination | 424–431 | 395–402 |
| 11.5 Planning with Propositional Logic | Planning as satisfiability; successor-state/precondition/exclusion axioms, state constraints; SATPLAN; độ phức tạp; symbol splitting | 431–435 | 402–406 |
| 11.6 Analysis of Planning Approaches | Search vs logic; bùng nổ tổ hợp ($2^p$, $2^{d^3}$); serializable subgoals; Remote Agent; BLACKBOX | 435–437 | 406–408 |
| 11.7 Summary | Bảy điểm tóm tắt của chương | 437–438 | 408–409 |
| Bibliographical and Historical Notes | STRIPS/Shakey, ADL, PDDL, linear planning & Sussman anomaly, NOAH/TWEAK/SNLP, GRAPHPLAN, SATPLAN, HSP/FF | 438–441 | 409–412 |
| Exercises 11.1–11.17 | Problem solving vs planning, chuyển STRIPS→successor-state, monkey & bananas, Sussman anomaly, Shakey, symbol splitting, GRAPHPLAN shoes/socks | 441–445 | 412–416 |

## Nội dung chi tiết (Detailed content)

### 11.1 The planning problem

#### Vì sao problem-solving agent thuần search thất bại (nguồn: trang 404–406)

Ba khó khăn, mỗi cái ứng với một đặc trưng của representation:

1. **Irrelevant actions.** Mua một bản *AI: A Modern Approach* từ bookseller online: nếu có một action mua cho mỗi ISBN 10 chữ số thì có **10 tỷ action** ($10^{10}$); search phải xét outcome state của cả 10 tỷ action. Một planning agent hợp lý làm việc **ngược từ goal description tường minh** `Have(ISBN0137903952)` và sinh trực tiếp `Buy(ISBN0137903952)` nhờ tri thức chung $Buy(x) \Rightarrow Have(x)$: chỉ **một bước unification** là quyết định xong.
2. **Thiếu heuristic tốt.** Mua bốn cuốn sách khác nhau ⇒ có $10^{40}$ kế hoạch chỉ 4 bước. Với con người, heuristic hiển nhiên là *số sách còn phải mua*, nhưng problem-solving agent không thấy được điều đó vì nó coi goal test như **black box** trả về true/false cho mỗi state ⇒ agent **thiếu autonomy**, cần người cung cấp heuristic cho từng bài toán. Nếu agent có biểu diễn goal tường minh như conjunction of subgoals thì dùng được heuristic **độc lập miền**: *số conjunct chưa thoả*. Với goal $Have(A) \wedge Have(B) \wedge Have(C) \wedge Have(D)$, state có $Have(A) \wedge Have(C)$ có cost 2.
3. **Không tận dụng problem decomposition.** Giao $n$ gói hàng khắp Australia: tìm sân bay gần nhất cho mỗi đích rồi chia thành các subproblem theo sân bay. Worst case tìm kế hoạch tốt nhất giao $n$ gói là $O(n!)$, nhưng chỉ $O((n/k)! \times k)$ nếu chia được thành $k$ phần bằng nhau. Vấn đề: **perfectly decomposable problems là hiếm**; thiết kế của nhiều planner (nhất là partial-order planners ở §11.3) dựa trên giả định phần lớn bài toán thực là **nearly decomposable** — planner làm từng subgoal độc lập rồi phải tốn thêm công để ghép các subplan.

Với bài toán gói hàng, ngay cả việc giao một gói cũng **không** decomposable hoàn hảo: có trường hợp tốt hơn nếu gán gói cho sân bay xa hơn khi việc đó làm một chuyến bay tới sân bay gần trở nên không cần thiết; nhưng phần lớn công ty giao hàng vẫn thích giải pháp đã decompose vì đơn giản về tính toán và tổ chức (footnote 1, trang 405).

#### Ngôn ngữ của planning problems — STRIPS (nguồn: trang 406–408)

Sách gọi ngôn ngữ cơ bản của classical planners là **STRIPS language** (STRIPS = **STanford Research Institute Problem Solver**, footnote trang 406).

**Representation of states.** Planner phân rã thế giới thành các logical condition và biểu diễn state là **conjunction of positive literals**. Có thể là propositional (`Poor ∧ Unknown`) hoặc first-order (`At(Plane1, Melbourne) ∧ At(Plane2, Sydney)`). Literal trong first-order state description phải **ground và function-free**: không cho phép `At(x,y)` hay `At(Father(Fred), Sydney)`. Dùng **closed-world assumption**: điều kiện không được nêu trong state được giả định là false.

**Representation of goals.** Goal là **partially specified state**, biểu diễn bằng conjunction of positive ground literals, ví dụ $Rich \wedge Famous$ hoặc $At(P2, Tahiti)$. **Goal satisfaction**: state $s$ thoả goal $g$ nếu $s$ chứa **mọi** atom trong $g$ (và có thể có thêm) — ví dụ state $Rich \wedge Famous \wedge Miserable$ thoả goal $Rich \wedge Famous$.

**Representation of actions.** Một action được xác định bởi **preconditions** phải đúng trước khi thực hiện và **effects** xảy ra sau đó. Ví dụ action bay:

```
Action(Fly(p, from, to),
       PRECOND: At(p, from) ∧ Plane(p) ∧ Airport(from) ∧ Airport(to)
       EFFECT:  ¬At(p, from) ∧ At(p, to))
```

Đây là **action schema**: nó biểu diễn nhiều action khác nhau tuỳ cách khởi tạo biến $p, from, to$. Schema gồm ba phần:
- **Action name + parameter list** (ví dụ $Fly(p,from,to)$) để nhận diện action.
- **Precondition**: conjunction of function-free positive literals nói cái gì phải đúng trong state trước khi thực hiện. Mọi biến trong precondition phải xuất hiện trong parameter list.
- **Effect**: conjunction of function-free literals mô tả state thay đổi thế nào; literal dương $P$ được khẳng định đúng trong state kết quả, literal âm $\neg P$ được khẳng định sai. Biến trong effect cũng phải xuất hiện trong parameter list.

Để dễ đọc, một số hệ chia effect thành **add list** (literal dương) và **delete list** (literal âm) — nguồn: trang 407.

**Ngữ nghĩa (nguồn: trang 407).** Action **applicable** trong mọi state thoả precondition; nếu không, action **không có hiệu quả**. Với first-order action schema, xác lập applicability gồm một **substitution** $\theta$ cho các biến trong precondition. Ví dụ state

$$At(P_1,JFK) \wedge At(P_2,SFO) \wedge Plane(P_1) \wedge Plane(P_2) \wedge Airport(JFK) \wedge Airport(SFO)$$

thoả precondition $At(p,from) \wedge Plane(p) \wedge Airport(from) \wedge Airport(to)$ với $\{p/P_1, from/JFK, to/SFO\}$ (và các substitution khác — Exercise 11.2), nên action cụ thể $Fly(P_1,JFK,SFO)$ applicable.

**Result**: bắt đầu từ state $s$, kết quả của applicable action $a$ là state $s'$ giống $s$ trừ việc mọi literal dương $P$ trong effect được **thêm** vào $s'$ và mọi literal âm $\neg P$ được **bỏ** khỏi $s'$. Sau $Fly(P_1,JFK,SFO)$ state thành:

$$At(P_1,SFO) \wedge At(P_2,SFO) \wedge Plane(P_1) \wedge Plane(P_2) \wedge Airport(JFK) \wedge Airport(SFO)$$

Nếu effect dương đã có trong $s$ thì không thêm lần hai; nếu effect âm không có trong $s$ thì phần đó bị bỏ qua. Định nghĩa này thể hiện **STRIPS assumption**: *mọi literal không được nêu trong effect đều giữ nguyên* — đây là cách STRIPS **tránh representational frame problem** của Chapter 10.

**Solution**: dạng đơn giản nhất là một action sequence mà khi thực hiện từ initial state sẽ tới state thoả goal. Về sau chương cho phép solution là **partially ordered set of actions**, miễn mọi action sequence tôn trọng partial order đó đều là solution (nguồn: trang 407).

#### Expressiveness và các mở rộng (nguồn: trang 407–408)

Restriction quan trọng nhất là literal **function-free**: nhờ đó mọi action schema có thể **propositionalized** — biến thành tập hữu hạn các action propositional thuần không biến. Ví dụ miền air cargo với **10 planes và 5 airports**, schema $Fly(p,from,to)$ thành $10 \times 5 \times 5 = 250$ action propositional. Nếu cho phép function symbol thì có thể xây **vô hạn** state và action.

STRIPS **không đủ diễn đạt** cho một số miền thực ⇒ nhiều biến thể ngôn ngữ; quan trọng nhất là **ADL (Action Description Language)**. Figure 11.1 (trang 408) — tái tạo thành bảng:

| STRIPS Language | ADL Language |
|---|---|
| Only positive literals in states: $Poor \wedge Unknown$ | Positive **and negative** literals in states: $\neg Rich \wedge \neg Famous$ |
| Closed World Assumption: unmentioned literals are false | Open World Assumption: unmentioned literals are **unknown** |
| Effect $P \wedge \neg Q$ means add $P$ and delete $Q$ | Effect $P \wedge \neg Q$ means add $P$ and $\neg Q$ **and delete $\neg P$ and $Q$** |
| Only ground literals in goals: $Rich \wedge Famous$ | Quantified variables in goals: $\exists x\ At(P_1,x) \wedge At(P_2,x)$ — goal of having $P_1$ and $P_2$ in the same place |
| Goals are conjunctions: $Rich \wedge Famous$ | Goals allow conjunction **and disjunction**: $\neg Poor \wedge (Famous \vee Smart)$ |
| Effects are conjunctions | **Conditional effects** allowed: `when P: E` means $E$ is an effect only if $P$ is satisfied |
| No support for equality | Equality predicate ($x=y$) is built in |
| No support for types | Variables can have **types**, as in `(p : Plane)` |

Trong ADL, action Fly viết được là:

```
Action(Fly(p : Plane, from : Airport, to : Airport),
       PRECOND: At(p, from) ∧ (from ≠ to)
       EFFECT:  ¬At(p, from) ∧ At(p, to))
```

Footnote (trang 408): ký pháp `p : Plane` trong parameter list là viết tắt của `Plane(p)` trong precondition — không thêm expressive power nhưng dễ đọc hơn, **và làm giảm số action propositional có thể xây**. Precondition $(from \neq to)$ nói rằng không thể bay từ một sân bay tới chính nó — điều **không thể** diễn đạt gọn trong STRIPS.

**PDDL.** Các formalism planning trong AI đã được hệ thống hoá trong cú pháp chuẩn gọi là **Planning Domain Definition Language (PDDL)**; ngôn ngữ này cho phép trao đổi benchmark problem và so sánh kết quả, và bao gồm **sublanguages cho STRIPS, ADL, và hierarchical task networks** (sẽ gặp ở Chapter 12) — nguồn: trang 408. (Trong phần Bibliographical notes, trang 438, sách gọi tên đầy đủ là **Problem Domain Description Language**, cũng viết tắt PDDL, do Ghallab et al. 1998 đề xuất; PDDL là ngôn ngữ chuẩn cho các planning competition tại hội nghị AIPS từ 1998. Hai cách viết tên cùng tồn tại trong sách — xem ghi chú Ngoại lệ.)

**Giới hạn còn lại (nguồn: trang 409).** STRIPS và ADL **không biểu diễn tự nhiên được ramifications của actions**: nếu có người, gói hàng, hạt bụi trong máy bay thì chúng cũng đổi vị trí khi máy bay bay; có thể biểu diễn như direct effect của việc bay, nhưng tự nhiên hơn là xem vị trí của nội dung máy bay là **hệ quả logic** của vị trí máy bay — đó là **state constraints** (§11.5). Classical planning **không hề cố gắng** giải **qualification problem** (điều kiện không được biểu diễn có thể làm action thất bại); Chapter 12 giải quyết.

#### Ví dụ 1 — Air cargo transport (Figure 11.2, trang 409)

Tái tạo nguyên văn dạng bảng:

| Thành phần | Nội dung |
|---|---|
| Init | $At(C_1,SFO) \wedge At(C_2,JFK) \wedge At(P_1,SFO) \wedge At(P_2,JFK) \wedge Cargo(C_1) \wedge Cargo(C_2) \wedge Plane(P_1) \wedge Plane(P_2) \wedge Airport(JFK) \wedge Airport(SFO)$ |
| Goal | $At(C_1,JFK) \wedge At(C_2,SFO)$ |
| Action Load | `Load(c,p,a)` — PRECOND: $At(c,a) \wedge At(p,a) \wedge Cargo(c) \wedge Plane(p) \wedge Airport(a)$; EFFECT: $\neg At(c,a) \wedge In(c,p)$ |
| Action Unload | `Unload(c,p,a)` — PRECOND: $In(c,p) \wedge At(p,a) \wedge Cargo(c) \wedge Plane(p) \wedge Airport(a)$; EFFECT: $At(c,a) \wedge \neg In(c,p)$ |
| Action Fly | `Fly(p,from,to)` — PRECOND: $At(p,from) \wedge Plane(p) \wedge Airport(from) \wedge Airport(to)$; EFFECT: $\neg At(p,from) \wedge At(p,to)$ |

Hai predicate: $In(c,p)$ = cargo $c$ ở trong plane $p$; $At(x,a)$ = object $x$ (plane hoặc cargo) ở airport $a$. Lưu ý: **cargo không `At` ở đâu khi nó `In` plane**, nên `At` thực ra nghĩa là "available for use at a given location" — cần kinh nghiệm với action definition để xử lý nhất quán các chi tiết như vậy. Solution:

```
[Load(C1, P1, SFO), Fly(P1, SFO, JFK), Unload(C1, P1, JFK),
 Load(C2, P2, JFK), Fly(P2, JFK, SFO), Unload(C2, P2, SFO)]
```

Representation là **pure STRIPS**: nó cho phép máy bay bay tới rồi bay về **cùng** sân bay; literal bất đẳng thức của ADL có thể ngăn điều đó.

#### Ví dụ 2 — The spare tire problem (Figure 11.3, trang 410)

Goal: có spare tire tốt được gắn đúng lên axle; initial: lốp phẳng trên axle, lốp tốt trong trunk. Phiên bản rất trừu tượng, không có lug nut dính. Bốn action: tháo spare khỏi trunk, tháo flat khỏi axle, gắn spare lên axle, và để xe qua đêm không ai trông — vì ở khu phố xấu, hiệu quả là **lốp biến mất**.

| Thành phần | Nội dung |
|---|---|
| Init | $At(Flat,Axle) \wedge At(Spare,Trunk)$ |
| Goal | $At(Spare,Axle)$ |
| `Remove(Spare,Trunk)` | PRECOND: $At(Spare,Trunk)$; EFFECT: $\neg At(Spare,Trunk) \wedge At(Spare,Ground)$ |
| `Remove(Flat,Axle)` | PRECOND: $At(Flat,Axle)$; EFFECT: $\neg At(Flat,Axle) \wedge At(Flat,Ground)$ |
| `PutOn(Spare,Axle)` | PRECOND: $At(Spare,Ground) \wedge \neg At(Flat,Axle)$; EFFECT: $\neg At(Spare,Ground) \wedge At(Spare,Axle)$ |
| `LeaveOvernight` | PRECOND: (rỗng); EFFECT: $\neg At(Spare,Ground) \wedge \neg At(Spare,Axle) \wedge \neg At(Spare,Trunk) \wedge \neg At(Flat,Ground) \wedge \neg At(Flat,Axle)$ |

Đây là **ADL** description, thuần propositional. Nó vượt STRIPS ở chỗ dùng **precondition bị phủ định** $\neg At(Flat,Axle)$ cho `PutOn(Spare,Axle)`; có thể tránh bằng predicate `Clear(Axle)` như ví dụ sau.

#### Ví dụ 3 — The blocks world (Figure 11.4, trang 411–412)

**Blocks world**: các khối lập phương trên bàn, xếp chồng được nhưng chỉ **một** khối trực tiếp trên một khối khác; robot arm nhấc một khối và đặt vào vị trí khác (trên bàn hoặc trên khối khác); arm chỉ nhấc được **một** khối nên không nhấc được khối có khối khác trên nó. Goal luôn là xây một hoặc nhiều chồng, mô tả bằng "khối nào trên khối nào". (Blocks world dùng trong nghiên cứu planning đơn giản hơn nhiều phiên bản của SHRDLU, trang 20.)

$On(b,x)$: block $b$ trên $x$ ($x$ là block khác hoặc table). Action $Move(b,x,y)$: precondition là **không khối nào trên $b$** — trong FOL là $\neg \exists x\ On(x,b)$ hay $\forall x\ \neg On(x,b)$, viết được trong ADL; muốn ở trong STRIPS thì đưa thêm predicate $Clear(x)$ đúng khi không có gì trên $x$:

```
Action(Move(b, x, y),
       PRECOND: On(b,x) ∧ Clear(b) ∧ Clear(y),
       EFFECT:  On(b,y) ∧ Clear(x) ∧ ¬On(b,x) ∧ ¬Clear(y))
```

**Vấn đề với Table.** Action này **không** duy trì $Clear$ đúng khi $x$ hoặc $y$ là table: khi $x=Table$ nó có effect $Clear(Table)$ (nhưng table không nên trở nên "clear"), và khi $y=Table$ nó có precondition $Clear(Table)$ (nhưng table không cần clear để đặt khối lên). Sửa bằng hai việc: (1) thêm action riêng

```
Action(MoveToTable(b, x),
       PRECOND: On(b,x) ∧ Clear(b),
       EFFECT:  On(b,Table) ∧ Clear(x) ∧ ¬On(b,x))
```

(2) hiểu $Clear(b)$ là "*có chỗ trống trên $b$ để đặt một khối*" — theo nghĩa đó $Clear(Table)$ **luôn đúng**. Chỉ còn vấn đề: không gì ngăn planner dùng $Move(b,x,Table)$ thay cho $MoveToTable(b,x)$ — có thể sống chung (chỉ làm search space lớn hơn cần thiết, không sinh đáp án sai), hoặc thêm predicate $Block$ và $Block(b) \wedge Block(y)$ vào precondition của $Move$.

**Spurious actions.** $Move(B,C,C)$ nên là no-op nhưng lại có effect mâu thuẫn. Thường người ta bỏ qua vì hiếm khi sinh kế hoạch sai; cách đúng là thêm precondition bất đẳng thức như Figure 11.4:

| Thành phần | Nội dung |
|---|---|
| Init | $On(A,Table) \wedge On(B,Table) \wedge On(C,Table) \wedge Block(A) \wedge Block(B) \wedge Block(C) \wedge Clear(A) \wedge Clear(B) \wedge Clear(C)$ |
| Goal | $On(A,B) \wedge On(B,C)$ |
| `Move(b,x,y)` | PRECOND: $On(b,x) \wedge Clear(b) \wedge Clear(y) \wedge Block(b) \wedge (b \neq x) \wedge (b \neq y) \wedge (x \neq y)$; EFFECT: $On(b,y) \wedge Clear(x) \wedge \neg On(b,x) \wedge \neg Clear(y)$ |
| `MoveToTable(b,x)` | PRECOND: $On(b,x) \wedge Clear(b) \wedge Block(b) \wedge (b \neq x)$; EFFECT: $On(b,Table) \wedge Clear(x) \wedge \neg On(b,x)$ |

Một solution: `[Move(B, Table, C), Move(A, Table, B)]`.

### 11.2 Planning with state-space search

Vì action trong planning problem nêu **cả precondition lẫn effect**, có thể search theo **hai chiều**: forward từ initial state hoặc backward từ goal (Figure 11.5, trang 412) — và có thể **dẫn xuất heuristic hiệu quả tự động** từ action/goal representation tường minh (nguồn: trang 411).

#### Forward state-space search (progression) (nguồn: trang 411–413)

Giống problem-solving ở Chapter 3; còn gọi **progression planning**. Công thức hoá:

- **Initial state** của search = initial state của planning problem; mỗi state là **tập positive ground literals**; literal không xuất hiện là false.
- **Actions** applicable trong state là mọi action có precondition thoả.
- **Successor state** = thêm các literal effect dương, xoá các literal effect âm (trong trường hợp first-order, phải **áp dụng unifier từ precondition lên effect literals**). Lưu ý: **một successor function duy nhất dùng cho mọi planning problem** — hệ quả của việc dùng action representation tường minh.
- **Goal test**: state có thoả goal không.
- **Step cost** thường là 1 (dễ cho phép cost khác nhau nhưng STRIPS planners hiếm khi làm).

Vì không có function symbol nên state space **hữu hạn** ⇒ mọi graph search algorithm **complete** (ví dụ A*) là planning algorithm complete.

**Vì sao forward search bị coi là không thực tế** (từ ~1961 tới ~1998): (1) không giải quyết irrelevant action — mọi action applicable đều được xét; (2) nhanh chóng sa lầy nếu không có heuristic tốt. Ví dụ air cargo với **10 airports, mỗi airport 5 planes (50 planes) và 20 cargo (200 packages)**, goal là chuyển hết cargo từ A sang B. Có solution đơn giản (chất 20 kiện lên một plane ở A, bay sang B, dỡ), nhưng tìm được thì khó vì branching factor khổng lồ: mỗi trong 50 planes bay được tới 9 airports khác, mỗi trong 200 packages có thể được unload (nếu đang loaded) hoặc load vào bất kỳ plane nào ở airport của nó (nếu chưa). Trung bình khoảng **1000 action khả dĩ** ⇒ cây search tới độ sâu của solution hiển nhiên có khoảng $1000^t$ node.

#### Backward state-space search (regression) (nguồn: trang 413–414)

Backward search khó cài khi goal states mô tả bằng **tập constraints** thay vì liệt kê; nhưng STRIPS làm điều này dễ vì tập state mô tả được bằng các literal phải đúng trong chúng. Lợi thế chính: chỉ xét **relevant actions**. **Action relevant với conjunctive goal** nếu nó **đạt một trong các conjunct** của goal.

Ví dụ goal $At(C_1,B) \wedge At(C_2,B) \wedge \ldots \wedge At(C_{20},B)$: với conjunct $At(C_1,B)$ chỉ có **một** action có effect đó là $Unload(C_1,p,B)$ ($p$ chưa xác định). Ngược lại, có nhiều action **irrelevant** cũng dẫn tới goal state (bay một plane rỗng từ JFK sang SFO sẽ đạt goal state từ predecessor state trong đó plane ở JFK và mọi goal conjunct đã đúng); backward search cho phép action irrelevant vẫn **complete** nhưng kém hiệu quả hơn nhiều. Nhờ restriction này, branching factor thường thấp hơn hẳn: bài air cargo có ~**1000 action forward** từ initial state nhưng chỉ ~**20 action backward** từ goal.

**Regression** = tính mô tả các state mà từ đó áp dụng action cho trước sẽ dẫn tới goal. Với goal $At(C_1,B)\wedge At(C_2,B)\ldots$ và action $Unload(C_1,p,B)$: action chỉ thành công nếu precondition thoả, nên predecessor state **phải** chứa $In(C_1,p) \wedge At(p,B)$; và subgoal $At(C_1,B)$ **không nên** đúng trong predecessor state (nếu đã đúng thì action vẫn dẫn tới goal state, nhưng action như vậy là irrelevant vì nó không *làm cho* goal thành đúng — footnote 4, trang 414). Vậy mô tả predecessor:

$$In(C_1,p) \wedge At(p,B) \wedge At(C_2,B) \wedge \ldots \wedge At(C_{20},B)$$

Ngoài việc đòi action đạt một literal mong muốn, phải đòi action **không phá** các literal mong muốn: action thoả ràng buộc này gọi là **consistent**. Ví dụ $Load(C_2,p)$ **không** consistent với goal hiện tại vì nó phủ định $At(C_2,B)$.

**Quy trình sinh predecessor** (nguồn: trang 414) — với goal description $G$ và action $A$ relevant + consistent, predecessor là:
- Mọi **positive effect** của $A$ xuất hiện trong $G$ đều bị **xoá**.
- Mỗi **precondition literal** của $A$ được **thêm**, trừ khi đã xuất hiện.

Dùng bất kỳ search algorithm chuẩn nào; **termination** khi predecessor description sinh ra được initial state thoả. Trong first-order, satisfaction có thể cần substitution cho biến trong predecessor description (ví dụ $\{p/P_{12}\}$), rồi substitution phải được áp dụng lên các action dẫn từ state tới goal, cho solution `[Unload(C1, P12, B)]`.

#### Heuristics cho state-space search (nguồn: trang 415–416)

Không forward cũng không backward search hiệu quả nếu thiếu heuristic tốt. Trong STRIPS planning cost mỗi action là 1 nên khoảng cách = số action. Tìm **số chính xác** là **NP-hard**, nhưng thường ước lượng hợp lý được. Cần heuristic **admissible** (không overestimate) để dùng với A* tìm solution tối ưu. Hai hướng: (a) **relaxed problem** (như Chapter 4) — cost tối ưu của bài toán nới lỏng là admissible cho bài gốc; (b) giả định **divide-and-conquer** thuần: **subgoal independence assumption** — cost giải conjunction of subgoals xấp xỉ **tổng** cost giải từng subgoal độc lập. Giả định này có thể **optimistic** (khi có negative interaction: action trong subplan này xoá goal đã đạt bởi subplan khác ⇒ *dưới* ước) hoặc **pessimistic, do đó inadmissible** (khi subplans chứa action dư thừa — hai action có thể thay bằng một trong plan gộp).

**(a) Bỏ mọi precondition.** Mọi action luôn applicable, và mọi literal đạt được trong **một** bước (nếu có action applicable; nếu không thì goal bất khả). Gần như ⇒ số bước cần giải conjunction = **số goal chưa thoả** — "gần như" vì (1) có thể có hai action mà mỗi cái xoá goal literal do cái kia đạt; (2) một action có thể đạt nhiều goal. Kết hợp với subgoal independence thì cả hai vấn đề bị "giả định cho qua" và heuristic đúng bằng **số goal chưa thoả**.

**(b) Set-cover heuristic** (bỏ negative effects). Nới lỏng thêm bằng cách **bỏ negative effects**, rồi đếm **số action tối thiểu** sao cho hợp các positive effect của chúng phủ goal:

```
Goal(A ∧ B ∧ C)
Action(X, EFFECT: A ∧ P)
Action(Y, EFFECT: B ∧ C ∧ Q)
Action(Z, EFFECT: B ∧ P ∧ Q)
```

Minimal set cover của $\{A,B,C\}$ là $\{X,Y\}$ ⇒ heuristic trả **2**, tốt hơn **3** của subgoal independence. Phiền toái: **set cover là NP-hard**; greedy set-covering bảo đảm trong hệ số $\log n$ so với minimum thật ($n$ = số literal trong goal) và thường tốt hơn nhiều trong thực tế — nhưng **mất tính admissible**.

**(c) Empty-delete-list heuristic (ignore delete lists).** Sinh relaxed problem bằng cách **bỏ negative effects mà vẫn giữ preconditions**: action có effect $A \wedge \neg B$ trong bài gốc thành effect $A$ trong bài nới lỏng. Khi đó **không cần lo negative interaction** giữa các subplan vì không action nào xoá được literal do action khác đạt. Cost solution của bài nới lỏng là **empty-delete-list heuristic** — khá chính xác nhưng tính nó đòi **chạy một planning algorithm (đơn giản)** trên bài nới lỏng; thực tế search đó thường đủ nhanh để đáng chi phí.

Các heuristic này dùng được cho **cả progression lẫn regression**. Tại thời điểm viết sách, **progression planners dùng empty-delete-list heuristic đang dẫn đầu**. Planning là bài toán khó cỡ mũ (footnote: **STRIPS planning là PSPACE-complete** trừ khi actions chỉ có positive preconditions và chỉ một effect literal — Bylander, 1994) nên không algorithm nào hiệu quả cho mọi bài, nhưng nhiều bài thực giải được.

### 11.3 Partial-order planning

#### Động cơ: least commitment (nguồn: trang 416–417)

Forward và backward state-space search là các dạng của **totally ordered plan search**: chúng chỉ khám phá chuỗi action tuyến tính nối trực tiếp với start hoặc goal ⇒ **không tận dụng được problem decomposition**; luôn phải quyết định thứ tự action từ **mọi** subproblem. Ta muốn cách làm việc trên nhiều subgoal độc lập, giải bằng nhiều subplan rồi **kết hợp**. Cách đó còn cho phép **tự do về thứ tự xây dựng plan**: planner làm quyết định "hiển nhiên"/"quan trọng" trước thay vì bị buộc theo thứ tự thời gian (ví dụ agent ở Berkeley muốn tới Monte Carlo: tìm chuyến bay SF→Paris trước, rồi dựa vào giờ khởi hành/đến mà giải quyết việc tới/đi từ sân bay).

Chiến lược chung là **least commitment** — trì hoãn quyết định trong search. Không có định nghĩa hình thức của least commitment, và rõ ràng vẫn cần một mức commitment nào đó kẻo search không tiến được; nhưng đây là khái niệm hữu ích để phân tích *khi nào* nên quyết định.

#### Ví dụ shoes and socks (nguồn: trang 417–419)

```
Goal  (RightShoeOn ∧ LeftShoeOn)
Init  ()
Action(RightShoe, PRECOND: RightSockOn,  EFFECT: RightShoeOn)
Action(RightSock,                          EFFECT: RightSockOn)
Action(LeftShoe,  PRECOND: LeftSockOn,    EFFECT: LeftShoeOn)
Action(LeftSock,                           EFFECT: LeftSockOn)
```

Planner nên tạo hai chuỗi `[RightSock, RightShoe]` và `[LeftSock, LeftShoe]` cho hai conjunct rồi **kết hợp**, thao tác trên hai subsequence **độc lập**, **không commit** action của chuỗi này trước hay sau action của chuỗi kia. Algorithm đặt được hai action vào plan mà không nói cái nào trước gọi là **partial-order planner**. Solution được biểu diễn như **graph of actions**, không phải sequence (Figure 11.6, trang 418), với hai "dummy" action **Start** và **Finish** đánh dấu đầu/cuối plan (gọi chúng là action giúp mọi bước của plan đều là action). Solution partial-order này ứng với **sáu** total-order plan — mỗi cái là một **linearization** của nó.

#### Bốn thành phần của một plan (nguồn: trang 418–419)

POP được cài như search trong **không gian các partial-order plan** (gọi tắt "plans"). Bắt đầu từ plan rỗng rồi tinh chỉnh (refine) tới plan đầy đủ. Các "action" trong search này **không phải** action của thế giới mà là action **trên plan**: thêm một bước, áp một ordering, v.v. Mỗi plan có 4 thành phần — hai cái đầu xác định các bước, hai cái sau là bookkeeping để biết plan mở rộng được thế nào:

1. **Tập actions** (steps) lấy từ planning problem. Plan "rỗng" chỉ có **Start** và **Finish**: Start không có precondition và có effect là **mọi literal của initial state**; Finish không có effect và có precondition là **các goal literal**.
2. **Tập ordering constraints**, mỗi cái dạng $A \prec B$, đọc là "A before B": $A$ phải được thực hiện **sometime before** $B$, **không nhất thiết ngay trước**. Các ordering phải mô tả một **proper partial order**; mọi cycle (như $A \prec B$ và $B \prec A$) là **contradiction**, nên không được thêm ordering tạo cycle.
3. **Tập causal links**: link giữa hai action $A$ và $B$ viết $A \xrightarrow{\ p\ } B$, đọc là "**A achieves p for B**". Ví dụ $RightSock \xrightarrow{RightSockOn} RightShoe$ khẳng định $RightSockOn$ là effect của $RightSock$ và là precondition của $RightShoe$, **và** $RightSockOn$ phải giữ đúng từ thời điểm $RightSock$ tới $RightShoe$. Nói cách khác, plan **không được** mở rộng bằng action $C$ **conflicts** với causal link. **Action $C$ conflicts với $A \xrightarrow{\ p\ } B$** nếu $C$ có effect $\neg p$ và nếu $C$ **có thể** (theo ordering constraints) xảy ra **sau $A$ và trước $B$**. Một số tác giả gọi causal links là **protection intervals** vì link bảo vệ $p$ khỏi bị phủ định trong khoảng $A$–$B$.
4. **Tập open preconditions**: precondition là **open** nếu nó chưa được action nào trong plan đạt. Planner làm việc để giảm tập này về rỗng mà không tạo contradiction.

Plan cuối trong Figure 11.6 có: Actions $\{RightSock, RightShoe, LeftSock, LeftShoe, Start, Finish\}$; Orderings $\{RightSock \prec RightShoe, LeftSock \prec LeftShoe\}$ (cộng các ordering ngầm đặt mọi action sau Start và trước Finish); Links $\{RightSock \xrightarrow{RightSockOn} RightShoe,\ LeftSock \xrightarrow{LeftSockOn} LeftShoe,\ RightShoe \xrightarrow{RightShoeOn} Finish,\ LeftShoe \xrightarrow{LeftShoeOn} Finish\}$; Open preconditions $\{\}$.

**Consistent plan**: không có cycle trong ordering constraints và không có conflict với causal links. **Consistent plan với không open precondition là solution.** Mọi linearization của partial-order solution là total-order solution mà khi thực hiện từ initial state sẽ tới goal state ⇒ mở rộng được khái niệm "executing a plan" từ total-order sang partial-order: thực hiện bằng cách **lặp lại việc chọn bất kỳ action kế tiếp nào** trong các khả năng. Chapter 12 cho thấy sự linh hoạt này rất hữu ích khi thế giới không hợp tác; nó cũng giúp **kết hợp các plan nhỏ** vì mỗi plan nhỏ có thể sắp lại action để tránh xung đột với plan khác.

#### Thuật toán POP (nguồn: trang 419–420)

Formulation đầu tiên cho **propositional** planning problems:

```
POP as a search problem (plan-space search)
  Initial plan:
      actions = {Start, Finish}
      orderings = {Start ≺ Finish}
      causal links = { }
      open preconditions = all preconditions of Finish
  Successor function:
      arbitrarily pick ONE open precondition p on an action B;
      for every possible consistent way of choosing an action A that achieves p,
      generate a successor plan:
        1. add causal link  A --p--> B  and ordering constraint  A ≺ B.
           A may be an existing action in the plan or a new one; if A is new,
           add it and also add  Start ≺ A  and  A ≺ Finish.
        2. resolve conflicts between the new causal link and all existing actions,
           AND between A (if new) and all existing causal links.
           A conflict between  A --p--> B  and C  is resolved by making C occur
           outside the protection interval, i.e. by adding  B ≺ C  or  C ≺ A.
           Add successor states for either or both, if they result in consistent plans.
  Goal test:
      no open preconditions (all generated plans are consistent by construction)
  Path cost:
      1 for each REAL action added to the plan, 0 for all other refinement steps
      ⇒ g(n) = number of real actions in plan n; h(n) may also be used.
```

Ba ghi chú quan trọng:
- **Actions của search là plan-refinement steps**, không phải action của domain; path cost "strictly speaking" không liên quan vì chỉ cost của real actions trong plan mới quan trọng, nhưng vẫn có thể định nghĩa cost như trên.
- Successor function chỉ lấy **một** open precondition $p$, không lấy mọi $p$: lấy mọi $p$ là **redundant và inefficient** vì — giống CSP — **thứ tự xét open preconditions là commutative** (như thứ tự chọn biến trong CSP, xem trang 141). Do đó chọn thứ tự tuỳ ý vẫn **complete**; chọn đúng thứ tự thì search nhanh hơn nhưng **mọi thứ tự đều cho cùng tập candidate solutions**.
- **Conflict** ở đây chính là cái mà phần lớn tài liệu planning gọi là **threat**; sách dùng từ "conflicts" (xem ghi chú Ngoại lệ).

#### Ví dụ POP chạy trên spare tire problem (nguồn: trang 420–422)

Bắt đầu: initial plan chứa Start (effect $At(Spare,Trunk) \wedge At(Flat,Axle)$) và Finish (precondition duy nhất $At(Spare,Axle)$). Sinh successor bằng cách chọn một open precondition (không hối cải — *irrevocably*) và chọn action đạt nó; phần này không dùng heuristic, chọn "seemingly arbitrary":

1. Chọn open precondition duy nhất $At(Spare,Axle)$ của Finish ⇒ chọn action duy nhất $PutOn(Spare,Axle)$.
2. Chọn precondition $At(Spare,Ground)$ của $PutOn(Spare,Axle)$ ⇒ chọn $Remove(Spare,Trunk)$.
3. Chọn precondition $\neg At(Flat,Axle)$ của $PutOn(Spare,Axle)$. "Just to be contrary", chọn $LeaveOvernight$ thay vì $Remove(Flat,Axle)$. Nhưng $LeaveOvernight$ cũng có effect $\neg At(Spare,Ground)$, **conflict** với causal link $Remove(Spare,Trunk) \xrightarrow{At(Spare,Ground)} PutOn(Spare,Axle)$. Giải conflict bằng ordering $LeaveOvernight \prec Remove(Spare,Trunk)$ (đặt $C$ ra ngoài protection interval; ở đây chỉ có một cách vì $C$ không thể sau $B$... trên thực tế chỉ có một hướng khả thi).
4. Open precondition còn lại: $At(Spare,Trunk)$ của $Remove(Spare,Trunk)$; chỉ Start đạt được, nhưng causal link $Start \to Remove(Spare,Trunk)$ **conflict** với effect $\neg At(Spare,Trunk)$ của $LeaveOvernight$. Lần này **không có cách giải**: không thể đặt $LeaveOvernight$ trước $Start$ (không gì trước Start) và không thể đặt sau $Remove(Spare,Trunk)$ (đã có $LeaveOvernight \prec Remove(Spare,Trunk)$) ⇒ **buộc backtrack**, bỏ $LeaveOvernight$ và hai causal link cuối, quay lại trạng thái Figure 11.8. "Về bản chất, planner đã **chứng minh** rằng $LeaveOvernight$ không dùng được để thay lốp."
5. Xét lại $\neg At(Flat,Axle)$ của $PutOn(Spare,Axle)$; lần này chọn $Remove(Flat,Axle)$.
6. Chọn lại $At(Spare,Trunk)$ của $Remove(Spare,Trunk)$, chọn Start ⇒ không conflict.
7. Chọn $At(Flat,Axle)$ của $Remove(Flat,Axle)$, chọn Start ⇒ plan **complete, consistent** = solution (Figure 11.10). $Remove(Spare,Trunk)$ và $Remove(Flat,Axle)$ làm theo **thứ tự nào cũng được**, miễn xong trước $PutOn(Spare,Axle)$.

Bài học: (a) causal links **prune sớm** những vùng search space không có solution vì conflict không giải được; (b) solution là partial-order plan — ở đây lợi ích nhỏ (chỉ 2 linearization) nhưng agent có thể cần linh hoạt (thay lốp giữa lúc giao thông đông). Cũng lộ ra điểm cải thiện: **duplication of effort** — Start được link tới $Remove(Spare,Trunk)$ trước khi conflict gây backtrack, rồi bị unlink dù không liên quan conflict, rồi relink; đây là đặc trưng của **chronological backtracking** và có thể giảm bằng **dependency-directed backtracking**.

#### POP với biến chưa ràng buộc (nguồn: trang 422–423)

Với first-order action representation: open precondition $On(A,B)$ và action

```
Action(Move(b, x, y),
       PRECOND: On(b,x) ∧ Clear(b) ∧ Clear(y),
       EFFECT:  On(b,y) ∧ Clear(x) ∧ ¬On(b,x) ∧ ¬Clear(y))
```

Effect $On(b,y)$ unify với $On(A,B)$ qua substitution $\{b/A, y/B\}$; áp substitution lên action được $Move(A,x,B)$ với $x$ còn **unbound** — "di chuyển A từ *đâu đó*", chưa nói từ đâu: **least commitment** lần nữa, trì hoãn tới khi bước khác quyết định hộ (ví dụ nếu initial state có $On(A,D)$ thì Start đạt $On(A,x)$, ràng buộc $x=D$; chờ thông tin thường hiệu quả hơn thử mọi giá trị rồi backtrack).

Có biến thì việc **phát hiện và giải conflict** phức tạp hơn: khi thêm $Move(A,x,B)$ phải có causal link $Move(A,x,B) \xrightarrow{On(A,B)} Finish$; nếu có action $M_2$ với effect $\neg On(A,z)$ thì $M_2$ chỉ conflict nếu $z=B$. Vì thế mở rộng plan với tập **inequality constraints** dạng $z \neq X$ ($X$ là biến hoặc hằng): giải conflict bằng cách thêm $z \neq B$, nghĩa là mọi mở rộng sau chỉ được khởi tạo $z$ với giá trị khác $B$. Mỗi khi áp substitution lên plan phải kiểm tra inequality **không mâu thuẫn** substitution (ví dụ substitution chứa $x/y$ mâu thuẫn $x \neq y$ ⇒ conflict không giải được, planner phải backtrack).

#### Heuristics cho partial-order planning (nguồn: trang 423–424)

POP có lợi thế rõ rệt về decompose, nhưng **bất lợi**: không biểu diễn state trực tiếp nên khó ước lượng plan cách goal bao xa; hiện hiểu biết về heuristic chính xác cho POP **ít hơn** cho total-order. Heuristic hiển nhiên nhất: **đếm số open preconditions phân biệt**, cải tiến bằng cách **trừ** số open precondition khớp literal trong Start state. Như trong total-order, nó **overestimate** khi có action đạt nhiều goal và **underestimate** khi có negative interaction giữa các bước. §11.4 cho cách lấy heuristic chính xác hơn từ **relaxed problem**.

Heuristic dùng để **chọn plan nào refine**; sau đó successor sinh từ việc chọn **một** open precondition. Việc chọn này ảnh hưởng lớn tới hiệu quả (như chọn biến trong CSP): có thể **adapt most-constrained-variable heuristic** của CSP — chọn open condition **có ít cách thoả nhất**. Hai trường hợp đặc biệt: (a) nếu một open condition **không action nào** đạt được thì chọn nó (phát hiện sớm bất khả thi tiết kiệm rất nhiều công); (b) nếu chỉ đạt được **một cách** thì nên chọn vì quyết định đó là **không thể tránh** và có thể thêm ràng buộc cho các lựa chọn khác. Tính đầy đủ số cách thoả cho mọi open condition thì tốn kém và không phải lúc nào cũng đáng; thực nghiệm cho thấy chỉ xử lý hai trường hợp đặc biệt đã tăng tốc **rất đáng kể**.

### 11.4 Planning graphs

Planning **graph** là cấu trúc dữ liệu đặc biệt cho heuristic estimate tốt hơn; heuristic này dùng được cho mọi kỹ thuật search đã gặp, hoặc có thể **trích solution trực tiếp** từ graph bằng algorithm chuyên dụng như **GRAPHPLAN** (nguồn: trang 424).

#### Cấu trúc (nguồn: trang 424–426)

Planning graph gồm **levels** ứng với time steps, level 0 là initial state. Mỗi level có một tập **literals** và một tập **actions**. Đại khái: literal là mọi thứ **có thể** đúng ở time step đó (tuỳ action đã thực hiện ở bước trước); action là mọi action **có thể** có precondition thoả ở bước đó (tuỳ literal nào thực sự đúng). Nói "đại khái" vì planning graph chỉ ghi **một tập con hạn chế** các negative interaction giữa actions ⇒ nó có thể **optimistic** về số time step tối thiểu để một literal trở thành đúng; nhưng số bước đó vẫn là ước lượng tốt, và quan trọng hơn: graph được định nghĩa sao cho **xây rất hiệu quả**.

Planning graph **chỉ làm việc với propositional planning problems** (không biến). STRIPS và ADL đều propositionalize được, nhưng với bài nhiều object, số action schema có thể bùng nổ rất lớn; dù vậy planning graphs vẫn tỏ ra hiệu quả cho bài khó.

Xây graph: bắt đầu **state level $S_0$** = initial state. Tiếp theo **action level $A_0$** chứa mọi action có precondition thoả ở level trước; mỗi action nối tới precondition của nó trong $S_0$ và effect của nó trong $S_1$ (đưa vào $S_1$ những literal mới không có trong $S_0$).

**Persistence actions** (nguồn: trang 425). Graph cần biểu diễn **inaction** cũng như action — tương đương frame axioms trong situation calculus cho literal giữ nguyên nếu không action nào thay đổi nó. Với **mỗi** literal dương và âm $C$, thêm một **persistence action** với precondition $C$ và effect $C$.

**Mutex (mutual exclusion) links** (nguồn: trang 425–426). Level $A_0$ chứa mọi action có thể xảy ra ở $S_0$ và — quan trọng không kém — ghi lại **conflicts** giữa các action ngăn chúng cùng xảy ra; các đường xám trong hình là **mutex links** (ví dụ $Eat(Cake)$ mutex với persistence của $Have(Cake)$ hoặc của $\neg Eaten(Cake)$). Level $S_1$ chứa mọi literal có thể là kết quả của việc chọn **bất kỳ subset** actions của $A_0$, cùng mutex links chỉ các literal **không thể** xuất hiện cùng nhau bất kể chọn action nào (ví dụ $Have(Cake)$ và $Eaten(Cake)$ mutex vì tuỳ chọn action ở $A_0$ thì một trong hai, không thể cả hai). Nói cách khác **$S_1$ biểu diễn nhiều state** (như regression state-space search) và mutex links là constraints xác định tập state khả dĩ.

Tiếp tục xen kẽ $S_i$ và $A_i$ cho tới khi **hai level liên tiếp giống nhau** — lúc đó graph đã **leveled off**; mọi level sau đều identical nên không cần mở rộng. Kết quả: mỗi $A_i$ chứa mọi action applicable ở $S_i$ cùng constraints nói cặp action nào không cùng thực hiện được; mỗi $S_i$ chứa mọi literal có thể là kết quả của mọi cách chọn action ở $A_{i-1}$ cùng constraints nói cặp literal nào không thể đồng thời. **Xây graph không đòi chọn giữa các action** (điều sẽ kéo theo combinatorial search): nó chỉ **ghi nhận sự bất khả** của một số lựa chọn bằng mutex links ⇒ độ phức tạp xây graph là **polynomial bậc thấp** theo số action và literal, trong khi state space là **exponential** theo số literal.

#### Định nghĩa mutex (nguồn: trang 426)

Mutex giữa **hai action** ở một level nếu một trong ba điều kiện:

| Loại mutex | Điều kiện | Ví dụ (trang 426) |
|---|---|---|
| **Inconsistent effects** | một action phủ định một effect của action kia | $Eat(Cake)$ và persistence của $Have(Cake)$ — bất đồng về effect $Have(Cake)$ |
| **Interference** | một effect của action này là phủ định của **precondition** của action kia | $Eat(Cake)$ interferes với persistence của $Have(Cake)$ bằng cách phủ định precondition của nó |
| **Competing needs** | một precondition của action này mutex với một precondition của action kia | $Bake(Cake)$ và $Eat(Cake)$ — tranh nhau giá trị precondition $Have(Cake)$ |

Mutex giữa **hai literal** ở cùng level nếu một cái là phủ định của cái kia, hoặc nếu **mọi cặp action** có thể đạt hai literal đều mutually exclusive — điều kiện gọi là **inconsistent support**. Ví dụ $Have(Cake)$ và $Eaten(Cake)$ mutex ở $S_1$ vì cách duy nhất đạt $Have(Cake)$ (persistence action) mutex với cách duy nhất đạt $Eaten(Cake)$ ($Eat(Cake)$); ở $S_2$ hai literal **không** còn mutex vì có cách mới đạt chúng (như $Bake(Cake)$ và persistence của $Eaten(Cake)$) mà không mutex.

#### Heuristic từ planning graph (nguồn: trang 426–427)

- **Literal không xuất hiện ở level cuối thì không thể đạt** ⇒ trong backward search, state chứa literal bất khả đạt có $h(n)=\infty$; trong POP, plan có open condition bất khả đạt có $h(n)=\infty$.
- **Level cost**: level đầu tiên literal xuất hiện. Ví dụ $Have(Cake)$ có level cost 0, $Eaten(Cake)$ có level cost 1. Các estimate này **admissible cho từng goal riêng** (Exercise 11.9). Có thể không tốt vì graph cho phép nhiều action mỗi level trong khi heuristic chỉ đếm level, không đếm số action ⇒ thường dùng **serial planning graph**: chỉ **một** action thực sự xảy ra ở mỗi time step, bằng cách thêm mutex giữa **mọi cặp** action trừ persistence actions. Level cost từ serial graph thường là ước lượng khá tốt cost thực.
- Ba cách ước lượng **conjunction of goals**:

| Heuristic | Định nghĩa | Tính chất | Giá trị cho ví dụ "have cake and eat cake too" |
|---|---|---|---|
| **Max-level** | max level cost của các goal | **admissible** nhưng có thể không chính xác | max(0,1)=1 |
| **Level sum** | **tổng** level cost (theo subgoal independence assumption) | **inadmissible** nhưng rất tốt trong thực tế với bài largely decomposable; chính xác hơn nhiều heuristic "number of unsatisfied goals" | 0+1=1 (đáp án đúng là 2) |
| **Set-level** | level mà **mọi** literal của goal xuất hiện **và không cặp nào mutex** | **dominates** max-level; rất tốt khi có nhiều interaction giữa subplans | **2** cho bài gốc; **vô cùng** cho bài đã bỏ $Bake(Cake)$ |

Điểm sâu sắc: planning graph là một **relaxed problem giải hiệu quả**. Với literal $g$ xuất hiện ở $S_i$: lý tưởng là bảo đảm "có plan $i$ action level đạt $g$" **và** "nếu $g$ không xuất hiện thì không có plan như vậy". Bảo đảm đầy đủ khó ngang giải bài gốc ⇒ graph chỉ bảo đảm **nửa sau** (không xuất hiện ⇒ không có plan); nếu $g$ xuất hiện thì graph chỉ hứa có plan **có thể** đạt $g$ và **không có "obvious flaw"**, trong đó obvious flaw = flaw phát hiện được bằng cách xét **hai** action hoặc **hai** literal một lúc (tức mutex relations). Có thể có flaw tinh vi hơn liên quan 3, 4 hay nhiều action, nhưng kinh nghiệm cho thấy **không đáng** tốn công theo dõi — giống bài học CSP rằng thường đáng tính 2-consistency trước khi search, ít khi đáng tính 3-consistency trở lên (§5.2).

#### Thuật toán GRAPHPLAN (nguồn: trang 427–430)

```
function GRAPHPLAN(problem) returns solution or failure
  graph ← INITIAL-PLANNING-GRAPH(problem)
  goals ← GOALS[problem]
  loop do
     if goals all non-mutex in last level of graph then do
        solution ← EXTRACT-SOLUTION(graph, goals, LENGTH(graph))
        if solution ≠ failure then return solution
        else if NO-SOLUTION-POSSIBLE(graph) then return failure
     graph ← EXPAND-GRAPH(graph, problem)
```

GRAPHPLAN xen kẽ **hai bước**: (1) kiểm tra mọi goal literal có mặt ở level hiện tại **và không cặp nào mutex**; nếu có thì *có thể* có solution trong graph hiện tại nên thử **trích** nó; (2) nếu không, **mở rộng** graph bằng action của level hiện tại và literal của level kế. Lặp tới khi tìm solution hoặc biết chắc không có. `EXTRACT-SOLUTION` tìm plan **từ cuối lùi về**; `EXPAND-GRAPH` thêm action và literal.

**Trace trên spare tire problem (Figure 11.14, trang 429).** Graph khởi tạo là graph một level ($S_0$) gồm **năm** literal của initial state; goal literal $At(Spare,Axle)$ **không** có trong $S_0$ nên chưa cần gọi `EXTRACT-SOLUTION` (chắc chắn chưa có solution). `EXPAND-GRAPH` thêm **ba** action có precondition tồn tại ở $S_0$ (tức mọi action trừ $PutOn(Spare,Axle)$) cùng persistence actions cho mọi literal của $S_0$; effect của chúng vào $S_1$; rồi tìm và thêm mutex. $At(Spare,Axle)$ vẫn **không** có ở $S_1$ nên lại không gọi extract; expand lần nữa được Figure 11.14. Các mutex tiêu biểu:

- **Inconsistent effects**: $Remove(Spare,Trunk)$ mutex với $LeaveOvernight$ (một cái có effect $At(Spare,Ground)$, cái kia có phủ định của nó).
- **Interference**: $Remove(Flat,Axle)$ mutex với $LeaveOvernight$ (một cái có precondition $At(Flat,Axle)$, cái kia có phủ định của nó làm effect).
- **Competing needs**: $PutOn(Spare,Axle)$ mutex với $Remove(Flat,Axle)$ (một cái có $At(Flat,Axle)$ làm precondition, cái kia có phủ định của nó).
- **Inconsistent support**: $At(Spare,Axle)$ mutex với $At(Flat,Axle)$ ở $S_2$ vì cách duy nhất đạt $At(Spare,Axle)$ là $PutOn(Spare,Axle)$, mà nó mutex với persistence action — cách duy nhất đạt $At(Flat,Axle)$ ⇒ mutex phát hiện đúng xung đột "đặt hai vật vào cùng một chỗ cùng lúc".

Lần quay lại đầu loop: mọi goal literal có trong $S_2$ và không cặp nào mutex ⇒ gọi `EXTRACT-SOLUTION`.

**EXTRACT-SOLUTION như bài toán search** (nguồn: trang 429–430). Về bản chất nó giải một **Boolean CSP** với biến là các action ở mỗi level, giá trị là in/out của plan; có thể dùng CSP algorithm chuẩn, hoặc định nghĩa như search problem với state = (pointer tới level, tập goal chưa thoả):

- **Initial state**: last level $S_n$ của graph cùng tập goal của planning problem.
- **Actions** ở state tại level $S_i$: chọn **conflict-free subset** actions ở $A_{i-1}$ mà **effect phủ** các goal của state. State kết quả có level $S_{i-1}$ và goal là **preconditions** của tập action đã chọn. "Conflict-free" nghĩa: không hai action nào mutex và **không hai precondition nào của chúng mutex**.
- **Goal**: tới state ở level $S_0$ mà mọi goal đều thoả.
- **Cost** mỗi action = 1.

Trace: bắt đầu $S_2$ với goal $At(Spare,Axle)$; chỉ chọn được $PutOn(Spare,Axle)$ ⇒ state ở $S_1$ với goal $At(Spare,Ground)$ và $\neg At(Flat,Axle)$; cái đầu chỉ đạt bởi $Remove(Spare,Trunk)$, cái sau đạt bởi $Remove(Flat,Axle)$ **hoặc** $LeaveOvernight$ — nhưng $LeaveOvernight$ mutex với $Remove(Spare,Trunk)$ nên chỉ còn $Remove(Spare,Trunk)$ + $Remove(Flat,Axle)$ ⇒ state ở $S_0$ với goal $At(Spare,Trunk)$ và $At(Flat,Axle)$; cả hai có trong state ⇒ **solution**: $Remove(Spare,Trunk)$ và $Remove(Flat,Axle)$ ở $A_0$, rồi $PutOn(Spare,Axle)$ ở $A_1$.

**Heuristic cho extraction** (nguồn: trang 430–431). Planning là PSPACE-complete còn xây graph là polynomial ⇒ **solution extraction phải intractable** trong worst case; cần heuristic. Một cách hiệu quả trong thực tế là greedy theo level cost:
1. Chọn trước literal có **level cost cao nhất**.
2. Để đạt literal đó, chọn action có **precondition dễ nhất** trước — tức action mà **tổng (hoặc max) level cost của các precondition** là nhỏ nhất.

**Termination (nguồn: trang 431).** Các tính chất **đơn điệu**:
- **Literals tăng đơn điệu**: literal đã xuất hiện ở level nào thì xuất hiện ở mọi level sau (nhờ persistence actions).
- **Actions tăng đơn điệu**: action đã xuất hiện thì xuất hiện ở mọi level sau (hệ quả của literals tăng).
- **Mutexes giảm đơn điệu**: nếu hai action mutex ở $A_i$ thì chúng cũng mutex ở mọi level **trước** mà cả hai cùng xuất hiện; tương tự cho literal. (Hình vẽ có đơn giản hoá: chúng không hiển thị literal không thể đúng ở $S_i$ cũng như action không thể thực hiện ở $A_i$; nếu coi các literal/action "vô hình" đó mutex với mọi thứ thì tính đơn điệu đúng.)

Vì actions/literals tăng và mutexes giảm, và số action/literal hữu hạn, **mọi planning graph sẽ có lúc level off** — mọi level sau identical. Khi đã level off: nếu **thiếu một goal** hoặc **hai goal mutex** thì bài toán **không bao giờ giải được** ⇒ dừng GRAPHPLAN, trả failure. Nếu level off mà mọi goal có mặt và nonmutex nhưng `EXTRACT-SOLUTION` thất bại thì có thể phải mở rộng graph thêm một số **hữu hạn** lần nữa, nhưng cuối cùng dừng được; khía cạnh termination này phức tạp hơn và không được trình bày.

### 11.5 Planning with propositional logic

Chapter 10 đã cho thấy planning có thể làm bằng **chứng minh định lý** trong situation calculus (ý tưởng này bị coi là quá kém hiệu quả từ 1969, nhưng sự phát triển của reasoning algorithm hiệu quả cho propositional logic — Chapter 7 — làm sống lại hứng thú "planning as logical reasoning"). §11.5 tiếp cận bằng **kiểm tra satisfiability** thay vì chứng minh định lý: tìm model của câu

$$initial\ state \wedge all\ possible\ action\ descriptions \wedge goal$$

Câu chứa proposition symbol cho **mọi** action occurrence có thể; model thoả câu sẽ gán **true** cho các action thuộc một plan đúng và **false** cho các action khác; assignment ứng với plan sai sẽ **không** là model vì mâu thuẫn với assertion goal; nếu bài toán không giải được thì câu **unsatisfiable** (nguồn: trang 431).

#### Mô tả bài toán trong propositional logic (nguồn: trang 431–434)

Ví dụ: initial (time 0) $At(P_1,SFO)^0 \wedge At(P_2,JFK)^0$; goal là $P_1$ ở JFK và $P_2$ ở SFO (đổi chỗ). Dùng superscript cho time step như Chapter 7. Vì propositional logic **không có** closed-world assumption, phải nêu cả các proposition **không** đúng ở initial state; proposition **không biết** thì có thể để không nêu (**open world assumption**).

Goal gắn với một time step $T$: thử $T=0$ (assert $At(P_1,JFK)^0 \wedge At(P_2,SFO)^0$), nếu fail thì $T=1$, … tới khi tới độ dài plan tối thiểu; với mỗi $T$, KB chỉ chứa câu cho time step 0..$T$; áp **upper limit $T_{max}$** để bảo đảm termination (Exercise 11.17 cho cách tránh nhiều lần thử).

**Successor-state axioms** propositional (như Chapter 7, dạng từ situation calculus Chapter 10):

$$At(P_1,JFK)^1 \Leftrightarrow (At(P_1,JFK)^0 \wedge \neg(Fly(P_1,JFK,SFO)^0 \wedge At(P_1,JFK)^0)) \vee (Fly(P_1,SFO,JFK)^0 \wedge At(P_1,SFO)^0) \tag{11.1}$$

Nghĩa: $P_1$ ở JFK lúc 1 nếu nó ở JFK lúc 0 và không bay đi, **hoặc** nó ở SFO lúc 0 và bay tới JFK. Cần một axiom như vậy cho **mỗi** plane, airport, time step; và **mỗi airport thêm vào** tạo thêm một cách đi/đến nên **thêm disjunct** vào vế phải của mỗi axiom.

**Model thừa thứ nhất.** Với KB = initial state ∧ successor-state axioms ∧ goal ở $T=1$ (11.2), assignment trong đó $Fly(P_1,SFO,JFK)^0$ và $Fly(P_2,JFK,SFO)^0$ true, mọi action symbol khác false, **là** model. Nhưng còn model khác: $Fly(P_1,SFO,JFK)^0$, $Fly(P_1,JFK,SFO)^0$ và $Fly(P_2,JFK,SFO)^0$ — "silly" vì $P_1$ khởi đầu ở SFO nên $Fly(P_1,JFK,SFO)^0$ **infeasible**, nhưng nó vẫn **là model** của (11.2). Lý do: successor-state axioms dự đoán đúng rằng **không gì xảy ra** khi thực hiện action có precondition không thoả (Exercise 11.15), nhưng chúng **không nói action không được thực hiện**.

**Precondition axioms.** Thêm câu khẳng định action occurrence **đòi** precondition thoả, ví dụ

$$Fly(P_1,JFK,SFO)^0 \Rightarrow At(P_1,JFK)^0$$

Vì $At(P_1,JFK)^0$ được nêu là false ở initial state, axiom này bắt mọi model đặt $Fly(P_1,JFK,SFO)^0$ = false. Với precondition axioms, **đúng một** model thoả mọi axiom khi goal ở $T=1$: model trong đó $P_1$ bay tới JFK và $P_2$ bay tới SFO — solution có **hai action song song**, giống GRAPHPLAN hoặc POP. (Footnote: có precondition axioms rồi thì **không cần** nêu preconditions trong successor-state axioms.)

**Model thừa thứ hai — bay tới hai nơi.** Thêm airport thứ ba LAX: mỗi plane có hai action hợp lệ ở mỗi state. Một model có $Fly(P_1,SFO,JFK)^0$ **và** $Fly(P_2,JFK,SFO)^0$ **và** $Fly(P_2,JFK,LAX)^0$ thoả mọi axiom — tức successor-state + precondition axioms cho phép **một plane bay tới hai đích cùng lúc**: precondition của hai chuyến của $P_2$ đều thoả ở initial state; successor-state nói $P_2$ ở SFO **và** ở LAX lúc 1; goal được thoả.

**Action exclusion axioms.** Cách một: **complete exclusion** — thêm mọi axiom dạng $\neg(Fly(P_2,JFK,SFO)^0 \wedge Fly(P_2,JFK,LAX)^0)$ để **không hai action nào xảy ra cùng lúc**. Diệt mọi plan thừa nhưng **buộc mọi plan totally ordered** ⇒ mất linh hoạt partial order và tăng số time step (có thể tăng thời gian tính). Cách hai: **partial exclusion** — chỉ loại action đồng thời nếu chúng **interfere**; điều kiện giống **mutex actions**: hai action không thể đồng thời nếu một cái phủ định precondition hoặc effect của cái kia. Ví dụ $Fly(P_2,JFK,SFO)^0$ và $Fly(P_2,JFK,LAX)^0$ không thể cùng xảy ra vì mỗi cái phủ định precondition của cái kia; còn $Fly(P_1,SFO,JFK)^0$ và $Fly(P_2,JFK,SFO)^0$ **có thể** cùng xảy ra vì hai plane không interfere. Partial exclusion diệt plan thừa mà **không** buộc total ordering.

**State constraints.** Exclusion axioms đôi khi là "blunt instrument": thay vì nói plane không bay tới hai airport cùng lúc, có thể nói đơn giản **không object nào ở hai nơi cùng lúc**:

$$\forall p,x,y,t\ x \neq y \Rightarrow \neg(At(p,x)^t \wedge At(p,y)^t)$$

Kết hợp với successor-state axioms, nó **kéo theo** việc plane không bay tới hai airport cùng lúc. Trong propositional logic phải viết **mọi ground instance**. Với bài airport, state constraint đủ để diệt mọi plan thừa; state constraints thường **compact hơn nhiều** action exclusion axioms, nhưng **không phải lúc nào cũng dễ dẫn ra** từ STRIPS description gốc.

**Tóm lại**: planning as satisfiability = tìm model của câu gồm initial state, goal, successor-state axioms, precondition axioms, và **hoặc** action exclusion axioms **hoặc** state constraints. Tập axiom này **đủ** theo nghĩa không còn "solution" thừa: mọi model thoả câu propositional là plan hợp lệ cho bài gốc — tức **mọi linearization của plan là chuỗi action hợp lệ đạt goal** (nguồn: trang 434).

**SATPLAN** (Figure 11.15, trang 432) — tái lập:

```
function SATPLAN(problem, T_max) returns solution or failure
  inputs: problem, a planning problem
          T_max, an upper limit for plan length
  for T = 0 to T_max do
      cnf, mapping ← TRANSLATE-TO-SAT(problem, T)
      assignment ← SAT-SOLVER(cnf)
      if assignment is not null then
          return EXTRACT-SOLUTION(assignment, mapping)
  return failure
```

#### Độ phức tạp của biểu diễn propositional (nguồn: trang 434–435)

Nhược điểm chính: **kích thước** KB propositional sinh ra. Action schema $Fly(p,a_1,a_2)$ thành $T \times \lvert Planes \rvert \times \lvert Airports \rvert^{2}$ proposition symbol khác nhau. Tổng quát số action symbol bị chặn bởi

$$T \times \lvert Act \rvert \times \lvert O \rvert^{P}$$

với $\lvert Act \rvert$ = số action schema, $\lvert O \rvert$ = số object trong domain, $P$ = arity cực đại. Số clause còn lớn hơn: với **10 time steps, 12 planes, 30 airports**, complete action exclusion axiom có **583 triệu clause**.

**Symbol splitting** (nguồn: trang 434–435). Vì số action symbol **exponential theo arity**, có thể giảm arity bằng ý tưởng từ semantic networks (Chapter 10: chỉ dùng binary predicate). Với $Fly(P_1,SFO,JFK)^0$ tách thành ba symbol:

```
Fly1(P1)^0 : plane P1 flew at time 0
Fly2(SFO)^0 : the origin of the flight was SFO
Fly3(JFK)^0 : the destination of the flight was JFK
```

Chỉ cần $T \times \lvert Act \rvert \times P \times \lvert O \rvert$ symbol. Symbol splitting tự nó **giảm số symbol** nhưng **không tự động giảm số axiom**: nếu thay mỗi action symbol trong mỗi clause bằng conjunction của ba symbol thì tổng KB gần như không đổi. Nó **thực sự** giảm vì một số split symbol **không liên quan** tới một số axiom và có thể bỏ: ví dụ successor-state axiom (11.1) sửa để có LAX và bỏ action preconditions:

$$At(P_1,JFK)^1 \Leftrightarrow (At(P_1,JFK)^0 \wedge \neg Fly(P_1,JFK,SFO)^0 \wedge \neg Fly(P_1,JFK,LAX)^0) \vee Fly(P_1,SFO,JFK)^0 \vee Fly(P_1,LAX,JFK)^0$$

Điều kiện đầu nói $P_1$ ở JFK nếu nó ở đó lúc 0 và **không bay từ JFK tới bất kỳ đâu**, bất kể đâu; điều kiện hai nói nó ở đó nếu nó bay tới JFK **từ bất kỳ đâu**. Dùng split symbols, **bỏ được argument không quan trọng**: axiom trở thành $At(P_1,JFK)^1 \Leftrightarrow (At(P_1,JFK)^0 \wedge \neg Fly1(P_1)^0 \ldots)$. SFO và LAX **không còn xuất hiện**; tổng quát, split symbols làm kích thước mỗi successor-state axiom **độc lập với số airport**. Giảm tương tự xảy ra với precondition axioms và action exclusion axioms (Exercise 11.16). Với trường hợp 10 time steps, 12 planes, 30 airports, complete action exclusion axiom giảm từ **583 triệu clause xuống 9,360 clause**.

**Nhược điểm của symbol splitting**: **không cho phép parallel actions**. Với hai action song song $Fly(P_1,SFO,JFK)^0$ và $Fly(P_2,JFK,SFO)^0$, chuyển sang split representation thì **không còn xác định được chuyện gì xảy ra**: biết $P_1$ và $P_2$ đã bay, nhưng không xác định được origin/destination của từng chuyến ⇒ **buộc phải dùng complete action exclusion axiom** với các nhược điểm đã nêu.

**Kinh nghiệm thực tế** (nguồn: trang 435): planner dựa trên satisfiability giải được bài lớn (ví dụ **30-step solutions tối ưu** cho blocks-world với hàng chục blocks). Kích thước encoding và cost giải **phụ thuộc bài toán** mạnh; phần lớn trường hợp **memory** để chứa propositional axioms là bottleneck. Một phát hiện thú vị: **backtracking algorithms như DPLL thường tốt hơn local search như WALKSAT** cho planning, vì **phần lớn propositional axioms là Horn clauses** — được xử lý hiệu quả bằng **unit propagation**. Quan sát này dẫn tới các **hybrid algorithm** kết hợp random search với backtracking và unit propagation.

### 11.6 Analysis of planning approaches

Planning kết hợp hai miền lớn đã học: **search** và **logic** — planner có thể xem là chương trình **search solution** hoặc chương trình **chứng minh (mang tính kiến thiết)** sự tồn tại của solution; cross-fertilization giữa hai miền đem lại cải thiện hiệu năng **vài bậc độ lớn** trong thập kỷ qua và tăng việc dùng planner trong công nghiệp. Nhưng chưa có hiểu biết rõ **kỹ thuật nào tốt nhất cho loại bài nào**. (nguồn: trang 435–436)

**Bùng nổ tổ hợp** (nguồn: trang 436). Nếu có $p$ primitive proposition thì có $2^p$ state; $p$ có thể rất lớn vì object có properties (Location, Color…) và relations (At, On, Between…): với $d$ object và quan hệ **ternary** thì có $2^{d^3}$ state ⇒ worst case "planning is hopeless."

**Đối trọng: divide-and-conquer.** Best case (full decomposability) cho **exponential speedup**; nhưng decomposability **bị phá** bởi negative interaction giữa action. Partial-order planners xử lý bằng **causal links** (representation mạnh) nhưng **mỗi conflict phải được giải bằng một lựa chọn** (đặt action xung đột trước hay sau link) và các lựa chọn có thể nhân lên cỡ mũ. **GRAPHPLAN tránh các lựa chọn đó** trong pha xây graph, dùng mutex links ghi conflict **mà không chọn cách giải**. **SATPLAN** biểu diễn phạm vi mutex tương tự nhưng bằng CNF tổng quát thay vì cấu trúc dữ liệu riêng; hiệu quả phụ thuộc SAT solver.

**Serializable subgoals** (nguồn: trang 436). Bài toán có **serializable subgoals** nếu tồn tại một thứ tự subgoal sao cho planner đạt được chúng theo thứ tự đó mà **không phải undo** subgoal đã đạt. Trong blocks world, goal xây tháp ($A$ trên $B$, $B$ trên $C$, $C$ trên Table) thì subgoals **serializable từ dưới lên**: đạt $C$ on Table trước thì không bao giờ phải undo nó khi đạt các subgoal khác ⇒ planner dùng "bottom-to-top trick" giải **mọi** bài blocks world **không cần backtracking** (có thể không tìm được plan ngắn nhất). Ví dụ phức tạp hơn: với **Remote Agent planner** điều khiển tàu **NASA Deep Space One**, người ta xác định các proposition liên quan điều khiển tàu là **serializable** — không quá ngạc nhiên vì tàu được kỹ sư thiết kế để **dễ điều khiển nhất có thể** (trong ràng buộc khác); nhờ tận dụng thứ tự đó, planner **loại bỏ phần lớn search**, đủ nhanh để điều khiển tàu **thời gian thực** — điều trước đó bị coi là bất khả.

**Các cách khác kiểm soát bùng nổ** (nguồn: trang 437). Mọi kỹ thuật kiểm soát backtracking của CSP (Chapter 5), như **dependency-directed backtracking**, đều áp dụng được cho planning. Trích solution từ planning graph có thể phát biểu như **Boolean CSP** (biến = action có xảy ra ở thời điểm nào không) và giải bằng bất kỳ CSP algorithm nào như **min-conflicts**. Phương pháp gần gũi dùng trong hệ **BLACKBOX**: chuyển planning graph thành **CNF** rồi trích plan bằng **SAT solver** — có vẻ tốt hơn SATPLAN (graph đã loại nhiều state/action bất khả) và tốt hơn GRAPHPLAN (WALKSAT linh hoạt hơn backtracking cứng của GRAPHPLAN).

Các phương pháp này **inherently propositional** nên hạn chế miền diễn đạt được: bài logistics với vài chục object và location có thể cần **gigabytes** để chứa CNF. Có vẻ cần **first-order representation và algorithm** để tiến xa hơn, dù các cấu trúc như planning graph vẫn hữu ích làm nguồn heuristic.

#### Planning trong thế giới thực — cầu nối sang Chapter 12 (nguồn: trang 404, 409, 431, 441)

Chương 11 **chỉ** xét classical planning environments (fully observable, deterministic, finite, static, discrete). Ngay trong chương đã nêu các giới hạn sẽ phải vượt:
- **Ramifications của action** không biểu diễn tự nhiên được trong STRIPS/ADL; **state constraints** là cách xử lý một phần (§11.5).
- **Qualification problem** (điều kiện chưa được biểu diễn có thể làm action thất bại) bị classical planning bỏ qua hoàn toàn; Chapter 12 giải quyết.
- **Planning dưới partial observability hoặc stochastic** = **nonclassical planning**, cần bộ algorithm và thiết kế agent khác, trình bày ở **Chapters 12 và 17**.
- Kế hoạch có **runtime variables** và **knowledge preconditions/effects** (từ §10.4) xuất hiện thường xuyên trong miền partially observable; ví dụ và phân tích đầy đủ ở **§12.6** (POP với biến trong blocks world).
- PDDL bao gồm sublanguage cho **hierarchical task networks (HTN)** — sẽ gặp ở Chapter 12.
- Trong lịch sử, **GOLOG** (Chapter 10 notes) dùng toàn bộ sức mạnh của logic programming để mô tả action và plan, mở rộng cho concurrent actions, stochastic environments, sensing — nhánh "cognitive robotics" của planning thực tế.

### 11.7 Summary (nguồn: trang 437–438)

Bảy điểm (nguyên văn rút gọn):
- Planning systems là problem-solving algorithm làm việc trên **explicit propositional (hoặc first-order) representation** của state và action; các representation này cho phép **dẫn xuất heuristic hiệu quả** và phát triển algorithm mạnh, linh hoạt.
- **STRIPS** mô tả action bằng preconditions và effects, mô tả initial và goal state bằng conjunction of positive literals; **ADL** nới lỏng một số ràng buộc, cho phép disjunction, negation, quantifiers.
- State-space search chạy được **forward (progression)** hoặc **backward (regression)**; heuristic hiệu quả dẫn xuất được bằng **subgoal independence assumption** và các **relaxation** của bài toán.
- **Partial-order planning (POP)** khám phá không gian plan **không commit** vào chuỗi totally ordered; nó làm **ngược từ goal**, thêm action để đạt từng subgoal; đặc biệt hiệu quả với bài **divide-and-conquer** được.
- **Planning graph** xây **tăng dần** từ initial state; mỗi lớp chứa **superset** mọi literal/action có thể xảy ra ở time step đó và mã hoá **mutex** giữa literal/action không thể cùng xảy ra. Graph cho heuristic hữu ích cho state-space và partial-order planner, và dùng trực tiếp được trong GRAPHPLAN.
- **GRAPHPLAN** xử lý planning graph, dùng **backward search** để trích plan; nó cho phép **partial ordering** giữa các action.
- **SATPLAN** dịch planning problem thành propositional axioms rồi áp satisfiability algorithm để tìm model tương ứng plan hợp lệ; nhiều biểu diễn propositional khác nhau đã được phát triển với mức compact/efficiency khác nhau.
- Mỗi tiếp cận planning có người theo; **chưa có đồng thuận** về cái nào tốt nhất; cạnh tranh và cross-fertilization giữa các tiếp cận đem lại tiến bộ lớn về hiệu quả.

## Số liệu & dữ kiện (Numbers & facts)

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Số action nếu mỗi ISBN 10 chữ số có một action mua | $10^{10}$ = 10 tỷ | 405 |
| ISBN trong ví dụ | 0137903952 (10 chữ số) | 405 |
| Số kế hoạch 4 bước (4 sách, mỗi bước $10^{10}$ action) | $10^{40}$ | 405 |
| Cost tìm kế hoạch giao $n$ gói (worst case) | $O(n!)$; decompose $k$ phần: $O((n/k)! \times k)$ | 405 |
| Số action propositional khi propositionalize $Fly$ với 10 planes, 5 airports | $10 \times 5 \times 5 = 250$ | 407 |
| Branching factor trung bình bài air cargo lớn | ~1000 action | 413 |
| Số plane / cargo trong bài air cargo lớn | 10 airports, **5 planes** mỗi airport (50 planes), **20 cargo** mỗi airport (200 packages) | 413 |
| Số action backward từ goal trong bài air cargo lớn | ~20 | 414 |
| Set-cover heuristic trong ví dụ $X,Y,Z$ | 2 (so với 3 của subgoal independence) | 416 |
| Hệ số bảo đảm của greedy set cover | trong $\log n$ ($n$ = số literal goal) | 416 |
| Độ phức tạp STRIPS planning | **PSPACE-complete** (trừ khi chỉ positive preconditions + một effect literal — Bylander 1994) | 416 |
| Số linearization của plan shoes & socks | **6** | 418 |
| Số linearization khi thêm coat và hat | **180** (Exercise 11.12) | 443 |
| Level cost trong ví dụ "have cake and eat cake too" | $Have(Cake)$ = 0; $Eaten(Cake)$ = 1; max-level = 1; level-sum = 1; set-level = **2**; đáp án đúng = 2 | 426–427 |
| Số clause của complete action exclusion axiom (10 steps, 12 planes, 30 airports) | **583 triệu** | 434 |
| Số clause sau symbol splitting (cùng bài) | **9,360** | 435 |
| Số action symbol (chặn trên) | $T \times \lvert Act \rvert \times \lvert O \rvert^{P}$ | 434 |
| Số action symbol sau symbol splitting | $T \times \lvert Act \rvert \times P \times \lvert O \rvert$ | 435 |
| Số state nếu $p$ primitive proposition | $2^p$ | 436 |
| Số state với $d$ object và quan hệ ternary | $2^{d^3}$ | 436 |
| Số block trong bài blocks world Figure 11.4 | 3 (A, B, C) | 412 |
| Solution blocks world Figure 11.4 | `[Move(B,Table,C), Move(A,Table,B)]` | 412 |
| Solution air cargo Figure 11.2 | 6 action: Load, Fly, Unload, Load, Fly, Unload | 409 |
| Số action trong spare tire problem | 4 (Remove×2, PutOn, LeaveOvernight) | 410 |
| Số action trong shoes & socks | 4 | 417 |
| Số literal ở $S_0$ của spare tire problem | 5 | 429 |
| Số action ở $A_0$ của spare tire problem | 3 (mọi action trừ $PutOn$) | 429 |
| Tối ưu 30-step blocks-world mà SAT planner giải được | 30 bước, "hàng chục blocks" | 435 |
| Năm ADL | Pednault, 1986 | 438 |
| Năm PDDL | Ghallab et al., 1998; chuẩn cho AIPS competitions từ 1998 | 438 |
| STRIPS ra đời | Fikes & Nilsson, 1971 (Shakey robot, SRI) | 438 |
| TWEAK | Chapman, 1987 | 439 |
| SNLP | Soderland & Weld, 1991 | 439 |
| UCPOP | Penberthy & Weld, 1992 | 439 |
| GRAPHPLAN | Blum & Furst, 1995, 1997 | 439–440 |
| SATPLAN | Kautz & Selman, 1992 | 440 |
| BLACKBOX | Kautz & Selman, 1998 | 440 |
| HSP | Bonet & Geffner, 1999 | 440 |
| FF (FASTFORWARD), AIPS 2000 winner | Hoffmann, 2000 | 440 |
| LPG, AIPS 2002 winner | Gerevini & Serina, 2002 | 440 |
| UNPOP (delete lists ignored) | McDermott, 1996 | 440 |
| REPOP | Nguyen & Kambhampati, 2001 | 439 |
| WARPLAN | Warren, 1974 — ~100 dòng Prolog | 439 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

1. **Classical planning chỉ đúng cho môi trường fully observable, deterministic, finite, static, discrete.** Ngoài ra phải dùng nonclassical planning (Chapters 12, 17) (trang 404).
2. **STRIPS assumption**: literal không nêu trong effect **giữ nguyên** — đây là cách tránh representational frame problem, **không** phải "không có gì thay đổi"; nếu effect không nêu đúng thì plan sai (trang 407).
3. **Function-free là điều kiện bắt buộc** để propositionalize; cho phép function symbol ⇒ vô hạn state/action (trang 407–408).
4. **`At` không có nghĩa "đang ở" mà "available for use at a given location"**: cargo **không** `At` khi đang `In` plane (trang 409).
5. **`Clear(Table)` luôn đúng** theo cách hiểu "có chỗ trống để đặt khối"; nếu không sửa, $Move$ sinh effect/precondition vô nghĩa với Table (trang 411–412).
6. **Spurious actions** như $Move(B,C,C)$ có effect mâu thuẫn; thường bỏ qua nhưng cách đúng là thêm inequality preconditions (trang 411–412).
7. **Relevance + consistency là hai điều kiện khác nhau** trong regression: action phải đạt một conjunct **và** không phá conjunct khác (trang 414).
8. **Subgoal independence assumption không admissible** khi subplan chứa action dư thừa (pessimistic) và **optimistic** khi có negative interaction (trang 415). **Greedy set cover mất admissibility** (trang 416).
9. **POP chỉ chọn MỘT open precondition mỗi bước** — chọn mọi cái là redundant vì thứ tự là commutative, nhưng **chọn sai thứ tự làm search chậm** (trang 420–421).
10. **POP có thể "prove" một action không dùng được** bằng cách backtrack sau khi thấy conflict không giải được (ví dụ $LeaveOvernight$) (trang 422).
11. **Chronological backtracking gây duplication of effort** trong POP; dependency-directed backtracking giảm (trang 422).
12. **Inequality constraints phải kiểm tra khi áp substitution**: substitution chứa $x/y$ mâu thuẫn $x \neq y$ ⇒ phải backtrack (trang 423).
13. **POP không biểu diễn state** nên heuristic kém chính xác hơn total-order; hiểu biết về heuristic cho POP còn ít (trang 423).
14. **Planning graph có thể optimistic**: nó chỉ ghi một tập con negative interactions; literal xuất hiện ở $S_i$ **không** bảo đảm có plan $i$ bước (trang 424, 426–427). Graph chỉ bảo đảm chiều "không xuất hiện ⇒ không có plan".
15. **Level cost admissible cho từng goal riêng**, nhưng **level sum là inadmissible**; max-level admissible nhưng kém; set-level dominates max-level (trang 426–427).
16. **"Mutexes giảm đơn điệu" chỉ đúng nếu coi literal/action vô hình là mutex với mọi thứ** (trang 431).
17. **Level off + thiếu goal hoặc hai goal mutex ⇒ bất khả**, nhưng level off + goal nonmutex vẫn có thể phải mở rộng thêm hữu hạn lần (trang 431).
18. **Propositional logic không có CWA** ⇒ phải nêu tường minh các proposition sai ở initial state; proposition không biết có thể để trống (open world) (trang 431–432).
19. **Successor-state axioms một mình cho phép action bất khả thi** trong model ⇒ cần **precondition axioms** (trang 433).
20. **Thiếu exclusion/state constraints ⇒ plane bay tới hai nơi cùng lúc** (trang 433–434). **Complete exclusion mất partial ordering**; **partial exclusion** giữ được (trang 434).
21. **State constraints compact hơn exclusion axioms nhưng không dễ dẫn ra từ STRIPS description** (trang 434).
22. **Symbol splitting cấm parallel actions**: không xác định được origin/destination khi hai action song song ⇒ buộc complete exclusion (trang 435).
23. **Propositional approach bị giới hạn bởi memory**: logistics vài chục object/location có thể cần gigabytes CNF (trang 437).
24. **Chưa có đồng thuận kỹ thuật nào tốt nhất**; Helmert (2001) chỉ ra constraint-based (GRAPHPLAN, SATPLAN) tốt cho miền NP-hard, search-based tốt khi tìm được solution mà không cần backtracking; GRAPHPLAN/SATPLAN khó với miền nhiều object (trang 440–441).
25. **Hai cách viết tên PDDL trong sách**: "Planning Domain Definition Language" (trang 408) và "Problem Domain Description Language" (trang 438) — cùng một chuẩn, cùng acronym; ghi nhận để tránh nhầm là hai ngôn ngữ.
26. **Thuật ngữ "threat" vs "conflict"**: sách 2nd edition dùng **conflict** ("An action C conflicts with A --p--> B…", trang 419) cho hiện tượng mà phần lớn tài liệu planning gọi là **threat**. Nội dung này được trình bày ở mục causal links + mục POP (bước 2 của successor function) và trong trace spare tire (bước 3–4). `> Ghi chú của người biên soạn (ngoài nguồn): "threat" là thuật ngữ đồng nghĩa phổ biến, không xuất hiện trong raw của chương này.`
27. **Thuật ngữ "ignore-delete-lists" vs "empty-delete-list"**: sách đặt tên heuristic là **empty-delete-list heuristic** (trang 416) cho relaxation "bỏ negative effects"; phần lịch sử (trang 440) ghi McDermott's **UNPOP** là hệ đầu tiên đề xuất "distance heuristic based on a relaxed problem with **delete lists ignored**" — nên "ignore delete lists" là cách gọi tương đương, có cơ sở trong sách.
28. **Ví dụ "mua sữa và chuối" trong brief không có trong nguồn** — xem mục Ngoại lệ của `topics/10_knowledge_representation.md`; các ví dụ STRIPS thật của chương là air cargo, spare tire, blocks world.
29. **OCR/lỗi trích xuất đã sửa** — bảng dưới.

### OCR đã sửa (theo ngữ cảnh)

| Trang PDF | Chuỗi OCR | Đọc đúng |
|---|---|---|
| 404 | "probleim-solving", "car)" | problem-solving, can |
| 405 | "lo4'" (số kế hoạch 4 bước) | $10^{40}$ |
| 405 | "oECoMPoslTloN", "NEARLY" | DECOMPOSITION, NEARLY (DECOMPOSABLE) |
| 406 | "PRECOND:A~(~, from)" | `PRECOND: At(p, from)` |
| 406 | "STRIPS stands for STanford Research Institute Problem Solver" | giữ nguyên (nguồn ghi vậy) |
| 407 | "RESULT ... s f", "st" | $s'$ |
| 408 | "Figure 11 I briefly" | Figure 11.1 |
| 409 | "Azrport(J8'K)", "Azrport(SF0)" | `Airport(JFK)`, `Airport(SFO)` |
| 409 | "Actzon(...)", "PRECOND: At@, from)" | `Action(...)`, `At(p, from)` |
| 410 | "Inzt(...)", "LeaveOvernight, PRECOND:" | `Init(...)`, precondition rỗng |
| 410 | "At(Spam, Axle)" | `At(Spare, Axle)` |
| 411 | "BLOCKSHIORLD" | BLOCKS WORLD |
| 412 | "AY P27 ... (4 AYP2I 9)" (hình) | mô tả Figure 11.5 bằng lời |
| 413 | "1000~~" | $1000^t$ |
| 413 | "RELEVANCE" | (nhãn lề) RELEVANCE |
| 414 | "REGRE:;SION", "mulst", "shoilld" | REGRESSION, must, should |
| 416 | "&2-puzzle" (dòng 99) | 8-puzzle |
| 417 | "Vechnically, STRIPS-S~~~~" | "Technically, STRIPS-style planning…" (footnote) |
| 418 | "RightSocF/Leftsockon" | `RightSock`, `LeftSockOn` |
| 419 | "xlust", "~" trong $A \prec B$ | must; ký hiệu ordering |
| 420 | "precc~nditions" | preconditions |
| 424 | "speedlq~s" | speedups |
| 425 | "ACTIONS" (nhãn lề) | PERSISTENCE ACTIONS |
| 426 | "LEVELED OFF" | LEVELED OFF |
| 427 | "SERIAAPLANNING GRAPH", "MAX-LEVEL LEVEL SUM", "SE~LEVEL" | SERIAL PLANNING GRAPH, MAX-LEVEL, LEVEL SUM, SET-LEVEL |
| 428 | "GRAPHPLAN(~~O~~~~)", "INITIAL-PLANNING-GRAPH", "EXTRACT-SOLUT~ON", "LEPJGTH(~~UP~)" | GRAPHPLAN(problem), INITIAL-PLANNING-GRAPH, EXTRACT-SOLUTION, LENGTH(graph) |
| 429 | "Inteference" | Interference |
| 431 | "solutjon", "th~e" | solution, the |
| 432 | "SAT~~~~(problem, T ,,,)", "TRANSLATE-TO-SAT", "SAT-SOLVER(~~~)" | SATPLAN(problem, T_max), TRANSLATE-TO-SAT, SAT-SOLVER(cnf) |
| 433 | "(ll.l)", "At(~1, JFK)'", "l(~ly(...))" | (11.1), $At(P_1,JFK)^1$, $\neg(Fly(...))$ |
| 434 | "PRECoNDITloN AXIOMS", "simultat~eously", "suinmarize" | PRECONDITION AXIOMS, simultaneously, summarize |
| 435 | "SYMBOLSPLITTING", "~ly~(~F0)'", "Fly3" | SYMBOL SPLITTING, $Fly_2(SFO)^0$, $Fly_3(JFK)^0$ |
| 436 | "2d3" | $2^{d^3}$ |
| 437 | "arb one" | or |
| 440 | "BINARY DECISION DIAGRAMS" (nhãn lề) | BINARY DECISION DIAGRAMS |

## Nguồn gốc (Provenance)

- Nguồn chính: `raw/book/chapters/11_planning.md` — trích xuất thô từ AIMA 2nd edition, **trang PDF 404–445 = trang sách 375–416** (mỗi khối `## [trang N]` là một trang PDF; trang sách = N − 29).
- Cấu trúc chương: 11.1–11.7 + Bibliographical and Historical Notes + Exercises 11.1–11.17.
- Hình/bảng được tái tạo từ mô tả văn bản trong raw: Figure 11.1 (STRIPS vs ADL), Figure 11.2 (air cargo), Figure 11.3 (spare tire), Figure 11.4 (blocks world 3 khối), Figure 11.5 (forward/backward search), Figure 11.6 (partial-order plan + 6 linearizations), Figure 11.7 (spare tire lần 2), Figure 11.8–11.10 (trace POP), Figure 11.11 (have cake and eat cake too), Figure 11.12 (planning graph), Figure 11.13 (GRAPHPLAN), Figure 11.14 (tire planning graph), Figure 11.15 (SATPLAN), Figure 11.16 (Sussman anomaly), Figure 11.17 (Shakey's world).
- Pseudocode được tái lập đúng dạng trong sách: GRAPHPLAN (Figure 11.13), SATPLAN (Figure 11.15), và formulation POP như search problem (mục "Now we are ready to formulate the search problem that POP solves", trang 419–420).
- Các tên riêng/lịch sử đến từ mục Bibliographical and Historical Notes, trang 438–441 (Fikes & Nilsson 1971, Pednault 1986, Ghallab et al. 1998, Sacerdoti 1975/1977, Sussman 1975, Chapman 1987, McAllester & Rosenblitt 1991, Soderland & Weld 1991, Penberthy & Weld 1992, Blum & Furst 1995/1997, Kautz & Selman 1992/1998, McDermott 1996, Bonet & Geffner 1999, Hoffmann 2000, Gerevini & Serina 2002, Helmert 2001, Bylander 1992/1994).

## Chủ đề liên quan (Related)

- `topics/10_knowledge_representation.md` — situation calculus, successor-state axioms, frame/ramification/qualification problem: nền lý thuyết của planning.
- `topics/03_solving_problems_by_searching.md` — state-space search, A*, bidirectional search: nền của §11.2.
- `topics/04_informed_search.md` — heuristic, admissibility, relaxed problem: nền của heuristic planning.
- `topics/05_constraint_satisfaction.md` — CSP, most-constrained-variable, min-conflicts, 2-consistency: nền của EXTRACT-SOLUTION và POP heuristics.
- `topics/07_logical_agents.md` — SAT, WALKSAT, DPLL, Horn clauses, unit propagation: nền của SATPLAN.
- `topics/12_planning_real_world.md` — Chapter 12: nonclassical planning, HTN, planning dưới partial observability, POP với biến (§12.6).
- `topics/17_making_complex_decisions.md` — MDP/POMDP planning (được Chapter 11 dẫn tới cho môi trường stochastic).
- `skill_set/build-classical-planner/SKILL.md` — skill vận dụng STRIPS/ADL, chọn forward/backward/POP, kiểm tra causal link & threat.
