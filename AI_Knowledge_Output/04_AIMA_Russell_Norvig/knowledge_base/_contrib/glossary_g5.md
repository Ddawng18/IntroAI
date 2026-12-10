---
source: "AIMA 2nd edition — Chapter 10 Knowledge Representation (PDF 349–403) + Chapter 11 Planning (PDF 404–445)"
topics: [glossary, terminology, knowledge representation, planning]
last_processed: 2026-12-09
---

# Glossary g5 — Thuật ngữ Chương 10 & Chương 11

Format: `| Thuật ngữ | Định nghĩa | Nguồn |`. Nguồn ghi file raw + trang PDF (trang sách = PDF − 29). Mọi định nghĩa dưới đây lấy từ chính hai chương, không thêm nguồn ngoài.

## A. Chapter 10 — Ontology, categories, objects, substances

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Ontological engineering | Việc biểu diễn các khái niệm trừu tượng tổng quát (Actions, Time, Physical Objects, Beliefs) xuất hiện ở nhiều miền; liên quan tới knowledge engineering (§8.4) nhưng ở quy mô lớn hơn | 10_knowledge_representation.md, PDF 349 |
| Upper ontology | Khung khái niệm tổng quát, vẽ graph với khái niệm tổng quát ở trên, cụ thể ở dưới (Figure 10.1) | PDF 350 |
| General-purpose ontology (2 tiêu chí) | (1) áp dụng được trong hầu như mọi miền chuyên biệt, không vấn đề biểu diễn nào bị lảng tránh; (2) hợp nhất được các vùng tri thức khác nhau trong cùng một miền đòi hỏi cao | PDF 351 |
| Category | Tập hợp các object chia sẻ đặc điểm; dùng để dự đoán sau khi phân loại và để tổ chức KB qua inheritance | PDF 351–352 |
| Reification (category) | Biến category thành object để dùng `Member(b, Basketballs)` / `Subset(Basketballs, Balls)` thay cho predicate `Basketball(b)` | PDF 352 |
| Inheritance | Cơ chế suy ra thuộc tính của individual từ membership trong category; cho phép mọi quả táo là edible nếu Fruit ⊂ Food | PDF 352 |
| Taxonomy | Hierarchy của các subclass quan hệ; ví dụ phân loại sinh học, Dewey Decimal, taxonomy nghề nghiệp/sản phẩm | PDF 352 |
| Disjoint(s) | Không category nào trong $s$ có member chung — `Disjoint({Animals, Vegetables})` | PDF 352–353 |
| ExhaustiveDecomposition(s,c) | Mọi member của $c$ nằm trong ít nhất một category của $s$; ví dụ `{Americans, Canadians, Mexicans}` cho `NorthAmericans` (**không** disjoint vì dual citizenship) | PDF 353 |
| Partition(s,c) | Disjoint **và** ExhaustiveDecomposition — ví dụ `{Males, Females}` cho `Animals` | PDF 353 |
| Natural kind category | Category thực tế không có ranh giới rõ ràng; nhận diện bằng tập feature của typical instance chứ không bằng điều kiện cần và đủ | PDF 355 |
| Typical(c) | Hàm map category sang subclass chỉ chứa typical instances, $Typical(c) \subset c$; mọi tri thức điển hình đặt ở đó | PDF 355 |
| Family resemblances | Cách Wittgenstein (1953) mô tả quan hệ giữa member của category (ví dụ "games") — thay cho điều kiện cần và đủ | PDF 355 |
| PartOf | Quan hệ một thứ là phần của thứ khác; **transitive và reflexive** | PDF 353 |
| Composite object | Object được đặc trưng bởi quan hệ cấu trúc giữa các phần; ví dụ `Biped` với ràng buộc "exactly two legs" | PDF 353–354 |
| Bunch (BunchOf) | Composite object **không có cấu trúc**, khác set: `BunchOf({x}) = x`; dùng khi cần gán thuộc tính (weight) cho một nhóm vật thể | PDF 354 |
| Logical minimization | Định nghĩa một object là object **nhỏ nhất** thoả điều kiện; dùng trong axioms của `BunchOf` | PDF 354 |
| Units function | Hàm ghép đơn vị với số để biểu diễn measure: `Inches(1.5)`, `Centimeters(3.81)`, `$(19)` | PDF 354–355 |
| Measure | Giá trị gán cho thuộc tính (height, mass, cost); có thể định lượng hoặc chỉ **sắp thứ tự** (difficulty, beauty) | PDF 355–356 |
| Qualitative physics | Miền con của AI nghiên cứu suy luận về hệ vật lý mà không cần phương trình chi tiết và mô phỏng số; dựa trên quan hệ monotonic giữa measures | PDF 356 |
| Stuff | Phần thực tại không individuate được thành object rời rạc ("butter", "water"); đối lập với "things" | PDF 356 |
| Count noun / Mass noun | Count noun (aardvarks, holes, theorems) vs mass noun (butter, water, energy) | PDF 357 |
| Intrinsic property | Thuộc tính thuộc bản thể chất liệu, **được giữ** khi chia nhỏ: density, boiling point, flavor, color, ownership | PDF 357 |
| Extrinsic property | Thuộc tính **mất** khi chia nhỏ: weight, length, shape, function | PDF 357 |
| Substance | Class chỉ gồm intrinsic properties trong định nghĩa (mass noun); `Stuff` là category substance tổng quát nhất | PDF 357 |
| Thing | Category discrete object tổng quát nhất (không nêu extrinsic property); coextensive với `Stuff` | PDF 357 |

## B. Chapter 10 — Actions, situations, events, time

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Situation calculus | Ontology biểu diễn kết quả hành động qua **situations**: $S_0$ và $Result(a,s)$ | PDF 358 |
| Situation | Logical term: `S0` hoặc situation sinh ra bằng cách áp action lên situation | PDF 358 |
| Result(a,s) (Do) | Hàm đặt tên situation kết quả khi action $a$ được thực hiện trong $s$ | PDF 358 |
| Fluent | Function/predicate thay đổi theo situation; **situation luôn là argument cuối** | PDF 358 |
| Atemporal / eternal predicate | Predicate/function không phụ thuộc situation: `Gold(G1)`, `LeftLegOf(Wumpus)` | PDF 358 |
| Projection | Task suy ra kết quả của một chuỗi hành động cho trước | PDF 359 |
| Planning (logical) | Task tìm chuỗi action đạt hiệu quả mong muốn, bằng inference | PDF 359 |
| Possibility axiom | `Preconditions ⇒ Poss(a,s)` — nói khi nào action thực hiện được | PDF 359 |
| Effect axiom | `Poss(a,s) ⇒ Changes...` — nói điều gì thay đổi khi action khả thi được thực hiện | PDF 359 |
| Frame problem | Vấn đề biểu diễn mọi thứ **không** thay đổi khi hành động | PDF 361 |
| Frame axiom | Axiom viết tường minh điều gì giữ nguyên; cần $O(AF)$ axiom | PDF 361 |
| Representational frame problem | Cần KB cỡ $O(AF)$ thay vì $O(AE)$ để mô tả hiệu ứng | PDF 361 |
| Inferential frame problem | Project $t$ bước hành động trong $O(Ft)$/$O(AEt)$ thay vì $O(Et)$ | PDF 361 |
| Qualification problem | Bảo đảm mọi điều kiện cần cho thành công của action đã được nêu; **không có lời giải đầy đủ** | PDF 361 |
| Successor-state axiom | Axiom dạng `Action possible ⇒ (Fluent true in result ⇔ effect made it true ∨ it was true and left alone)`; dùng ⇔ nên không cần frame axioms; tổng cỡ $O(AE)$ | PDF 361–362 |
| Ramification problem | Vấn đề **implicit effects** (vàng/kiến đi theo agent); giải một phần bằng successor-state axiom tổng quát hơn | PDF 362 |
| Unique names axiom / assumption | Disequality cho mọi cặp hằng; khi theorem prover giả định thay vì viết ra thì gọi là assumption | PDF 362 |
| Unique action axioms | Mỗi loại action là distinct; hai action term cùng tên chỉ cùng action nếu mọi object trùng | PDF 363 |
| PosEffect / NegEffect | Predicate nói action làm fluent thành đúng/sai; dùng để viết lại frame axiom schema và đạt $O(Et)$ | PDF 363–364 |
| Event calculus | Formalism dựa trên **điểm thời gian** thay vì situation, cho action có thời lượng và chồng lấp | PDF 364 |
| Initiates / Terminates / Happens / Clipped | Quan hệ của event calculus: khởi tạo fluent, kết thúc fluent, event xảy ra tại thời điểm, fluent bị ngắt trong khoảng | PDF 364 |
| Generalized event | "Space-time chunk" — tổng quát hoá actions, locations, times, fluents, physical objects | PDF 364 |
| SubEvent | Quan hệ event con; là special case của `PartOf`, transitive và reflexive | PDF 364 |
| Period(e) / Location(e) | Interval nhỏ nhất bao event / place nhỏ nhất bao event | PDF 364–365 |
| Interval (Moments vs ExtendedIntervals) | `Partition({Moments, ExtendedIntervals}, Intervals)`; chỉ moments có duration 0 | PDF 367 |
| Meet / Before / After / During / Overlap | Predicate trên interval; `Meet` được định nghĩa bằng `Time(End(i)) = Time(Start(j))` | PDF 368 |
| E(c,i) | Viết tắt $\exists e\ e \in c \wedge SubEvent(e,i)$ — "một event thuộc category $c$ là subevent của $i$" | PDF 366 |
| Discrete event | Event có cấu trúc xác định (đầu, giữa, cuối); bị ngắt giữa chừng thì là event khác | PDF 366 |
| Process / liquid event category | Category mà **mọi subinterval** vẫn thuộc category đó (ví dụ `Flying(Shankar)`) | PDF 366 |
| T(c,i) | "Some event of type $c$ occurred over **exactly** the interval $i$" — bắt đầu và kết thúc cùng interval | PDF 366–367 |
| Temporal substance / Spatial substance | Liquid event types / stuff như butter | PDF 367 |
| State | Liquid event mô tả quá trình **không đổi** liên tục, ví dụ `T(In(Shankar,NewYork), Today)` | PDF 367 |
| Fluent calculus | Formalism reify **tổ hợp** fluents; `Both(e1,e2)` viết là $e_1 \circ e_2$, commutative và associative | PDF 367 |
| OneOf / Either | Hai cách hiểu disjunction của event: một trong hai suốt interval (OneOf) vs luân phiên (Either) | PDF 367 |

## C. Chapter 10 — Mental objects, categories reasoning, defaults, TMS

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Propositional attitude | Quan hệ giữa agent và proposition: `Believes`, `Knows`, `Wants` | PDF 370 |
| Reification (proposition) | Biến proposition thành object (mental object) để làm argument của predicate | PDF 370 |
| Referential transparency | Có thể thay term bằng term bằng nó mà không đổi nghĩa; mọi quan hệ trong FOL đều transparent | PDF 371 |
| Referential opacity | Tính chất của `Believes`: thay term bằng term bằng nhau **có thể** đổi nghĩa (Clark/Superman) | PDF 371 |
| Modal logic | Logic có modal operators (B = believes, K = knows) nhận **sentence** làm argument, đạt opacity | PDF 371, 395 |
| Syntactic theory of mental objects | Biểu diễn mental objects bằng **strings** để đạt opacity trong ngôn ngữ transparent | PDF 371 |
| Unique string axiom | Strings identical iff gồm các ký tự identical ⇒ `"Clark" ≠ "Superman"` dù Clark = Superman | PDF 371 |
| Den / Name | `Den`: string → object nó denote; `Name`: object → string là tên của một hằng denote object đó | PDF 372 |
| Concat / unquoted variable | Hàm nối string; `":"` trong string là **unquoted** — thay giá trị biến vào (như comma/backquote của Lisp, `$`-interpolation của Perl) | PDF 372 |
| Logical omniscience | Hệ quả của axioms belief: agent suy ra **mọi** hệ quả của beliefs một cách không thể sai | PDF 372 |
| Justified true belief | Định nghĩa knowledge: tin vì lý do không thể bác bỏ **và** điều đó đúng | PDF 372 |
| Knowing whether | Agent biết *liệu* $p$ nếu biết $p$ hoặc biết $\neg p$ | PDF 372 |
| KnowsWhat (3 ngôi) | Agent, string biểu diễn term, và category mà câu trả lời phải thuộc — ví dụ `ProperNames`, `DigitStrings` | PDF 373 |
| Knowledge precondition | Precondition của action là **biết** một điều (quay số cần biết số) | PDF 373 |
| Knowledge effect | Hiệu quả của action là **biết** một điều (tra số ⇒ biết số) | PDF 373 |
| Runtime variable | Biến trong plan được ràng buộc bởi action này và dùng bởi action sau: `[Lookup(...,n), Dial(n)]` | PDF 373 |
| Offer | Page có khả năng mua: chứa "buy" hoặc "price" trong một HTML link/form | PDF 375 |
| RelevantOffer / RelevantChain / RelevantCategoryName | Định nghĩa đệ quy page là offer liên quan tới query, dựa trên chuỗi link có anchor text là category name liên quan | PDF 375–376 |
| Synonymy / Ambiguity | Hai tên cho cùng category ("laptop computers"/"laptops") / một tên cho hai category ("CDs" = MusicCDs hoặc CertificatesOfDeposit) | PDF 377 |
| Procedural attachment | Kỹ thuật để predicate/function đặc biệt được xử lý bằng thủ tục chuyên dụng (ví dụ `GetPage` gọi HTTP) | PDF 377 |
| Wrapper | Chương trình trích thông tin từ page và thêm assertion vào KB; thường áp theo hierarchy tổng quát → cụ thể → site-specific | PDF 377 |
| Dominance | $X$ dominates $Y$ nếu $X$ tốt hơn ở **ít nhất một** attribute và **không tệ hơn** ở bất kỳ attribute nào | PDF 378 |
| Semantic network | Ký pháp đồ hoạ: object/category trong oval/box, cung có nhãn; biểu diễn được object, category, relations | PDF 379 |
| Existential graphs | Ký pháp graph của Charles Peirce (1909) — "the logic of the future", khởi đầu semantic networks | PDF 379 |
| Boxed / double-boxed link | Single-boxed = thuộc tính của **mọi member** của category; double-boxed = quan hệ giữa category với category (ví dụ HasMother) | PDF 379 |
| Multiple inheritance | Object/category thuộc nhiều category cha ⇒ có thể tìm hai giá trị xung đột | PDF 380 |
| Inverse link | Link reified có quan hệ inverse: `HasSister(p,s) ⇔ SisterOf(s,p)` | PDF 380 |
| Default value / Overriding | Giá trị mặc định của category bị **override** bởi giá trị cụ thể hơn; inheritance algorithm đi từ object lên và **dừng ở giá trị đầu tiên** | PDF 381 |
| Description logic | Ngôn ngữ hình thức để mô tả định nghĩa và thuộc tính của categories; nhấn mạnh tractability | PDF 382 |
| Subsumption | Kiểm tra category này có là subset của category kia bằng cách so sánh định nghĩa | PDF 382 |
| Classification | Kiểm tra object có thuộc category hay không | PDF 382 |
| CLASSIC | Description logic tiêu biểu (Borgida et al., 1989); cú pháp `And`, `All`, `AtLeast`, `AtMost`, `Fills`, `SameAs`, `OneOf`; subsumption polynomial (worst case exponential) | PDF 382–383 |
| Closed-world assumption (CWA) | Ground atom không được khẳng định là **false**; database trả lời "4 course" thay vì "1 đến vô cùng" | PDF 383–384 |
| Unique names assumption (UNA) | Các tên khác nhau chỉ các object khác nhau | PDF 384 |
| Completion (Clark completion) | Tập định nghĩa if-and-only-if cho mỗi predicate, mỗi cái có một disjunct cho mỗi definite clause | PDF 384 |
| Clark Normal Form | Bước 2 của completion: thay $P(t_1..t_n) \leftarrow Body$ bằng $P(v_1..v_n) \leftarrow \exists w\ [v]=[t] \wedge Body$ | PDF 384 |
| Minimal model | Model của relation với ít phần tử nhất; Horn KB luôn có **unique** minimal model | PDF 384–385 |
| Negation as failure | `not P` được "chứng minh" đúng khi chứng minh $P$ **thất bại**; khác `¬P` | PDF 386 |
| Reduct | Chương trình sau khi (1) xoá rule có `not A` với $A$ trong model và (2) xoá mọi negative literal còn lại; là Horn clauses nên có unique minimal model | PDF 386 |
| Stable model | $M$ là stable model nếu $M$ là unique minimal model của reduct của chương trình đối với $M$ | PDF 386 |
| Answer set / Answer set programming | Stable model còn gọi answer set; ASP dịch chương trình về ground form rồi tìm stable models bằng propositional model checking | PDF 386–387 |
| Nonmonotonicity | Tập belief **không** tăng đơn điệu khi thêm bằng chứng; kết luận cũ có thể bị rút | PDF 387 |
| Circumscription | Phiên bản mạnh/chính xác hơn của CWA: chỉ định predicate "as false as possible" | PDF 387 |
| Model preference logic | Câu được entail (default status) nếu đúng trong **mọi preferred model**; với circumscription, model ít abnormal object hơn được ưu tiên | PDF 387–388 |
| Nixon diamond | Ví dụ multiple inheritance: Nixon vừa Quaker (default pacifist) vừa Republican (default not pacifist) ⇒ hai preferred model/extension | PDF 388–389 |
| Prioritized circumscription | Circumscription có ưu tiên giữa các predicate để giải nhập nhằng (ví dụ religious > political) | PDF 388 |
| Default rule / Prerequisite / Justification / Conclusion | $P : J_1,\ldots,J_n / C$ — nếu $P$ đúng và mọi $J_i$ nhất quán với KB thì kết luận $C$ | PDF 389 |
| Extension (default theory) | Tập hệ quả **cực đại** của default theory: không rút thêm được gì, và justification của mọi default conclusion nhất quán với $S$ | PDF 389 |
| Belief revision | Rút lại các câu đã suy ra khi có thông tin mới; đối lập với **belief update** (sửa KB để phản ánh thay đổi của thế giới) | PDF 390 |
| Truth maintenance system (TMS) | Hệ quản lý việc thêm/rút câu và các justification của chúng | PDF 390 |
| JTMS | Justification-based TMS: mỗi câu có **justification** = tập câu đã dùng để suy ra nó; `RETRACT(P)` xoá đúng các câu có $P$ trong **mọi** justification | PDF 391 |
| ATMS | Assumption-based TMS: mỗi câu có **label** = tập các assumption set; biểu diễn **tất cả** trạng thái từng xét đồng thời | PDF 391 |
| Explanation / minimal explanation | Tập câu $E$ entails $P$; có thể chứa assumption; thường thích $E$ **minimal** (không proper subset nào cũng là explanation) | PDF 391–392 |

## D. Chapter 11 — Planning

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Planning | Tạo ra một chuỗi action để đạt goal | 11_planning.md, PDF 404 |
| Classical planning environment | Fully observable, deterministic, finite, static, discrete (thời gian, action, object, effect) | PDF 404 |
| Nonclassical planning | Planning cho môi trường partially observable hoặc stochastic; algorithm/agent design khác (Chapters 12, 17) | PDF 404 |
| Problem decomposition | Chia bài toán thành các subproblem độc lập; worst case $O(n!)$ vs $O((n/k)! \times k)$ | PDF 405 |
| Nearly decomposable | Bài toán mà planner làm từng subgoal độc lập nhưng phải tốn thêm công ghép subplan | PDF 405 |
| STRIPS | Ngôn ngữ planning cơ bản (STanford Research Institute Problem Solver); state = conjunction of positive literals; action = precondition + effect | PDF 406 |
| STRIPS assumption | Mọi literal không nêu trong effect **giữ nguyên**; cách STRIPS tránh representational frame problem | PDF 407 |
| Action schema | Action có biến: tên + parameter list, precondition, effect; khởi tạo biến cho ra action cụ thể | PDF 406–407 |
| Precondition | Conjunction of function-free positive literals phải đúng trước khi action thực hiện | PDF 406 |
| Effect | Conjunction of function-free literals mô tả state thay đổi; literal dương thêm, literal âm xoá | PDF 406–407 |
| Add list / Delete list | Cách chia effect thành literal dương (add) và literal âm (delete) cho dễ đọc | PDF 407 |
| Applicable | Action applicable trong state thoả precondition (first-order: cần substitution $\theta$); ngược lại action **không có hiệu quả** | PDF 407 |
| Result | State mới = state cũ + add list − delete list; literal đã có không thêm lần hai, literal âm không có thì bỏ qua | PDF 407 |
| Solution | Action sequence mà khi thực hiện từ Init sẽ tới state thoả Goal; dạng mở rộng: partially ordered set of actions | PDF 407 |
| ADL (Action Description Language) | Ngôn ngữ nới lỏng STRIPS: literal âm trong state, open world, disjunction/quantifier trong goal, conditional effects, equality, types | PDF 408 |
| PDDL | Planning Domain Definition Language — cú pháp chuẩn để trao đổi benchmark, gồm sublanguages STRIPS, ADL, HTN | PDF 408, 438 |
| State constraint | Ràng buộc trên state (ví dụ "không object nào ở hai nơi cùng lúc"); compact hơn action exclusion axioms nhưng khó dẫn ra từ STRIPS | PDF 409, 434 |
| Blocks world | Miền planning nổi tiếng: khối lập phương trên bàn, xếp chồng, arm nhấc một khối | PDF 410–411 |
| Progression (forward search) | Search từ initial state, dùng action để tiến tới goal state | PDF 411–412 |
| Regression (backward search) | Search từ goal state, dùng **inverse** của action để lùi về initial state | PDF 412–414 |
| Relevance | Action relevant với conjunctive goal nếu nó **đạt một trong các conjunct** | PDF 413 |
| Consistency (regression) | Action **không phủ định** bất kỳ literal mong muốn nào của goal | PDF 414 |
| Subgoal independence assumption | Cost giải conjunction ≈ **tổng** cost giải từng subgoal độc lập; có thể optimistic hoặc inadmissible | PDF 415 |
| Set-cover heuristic | Bỏ negative effects rồi đếm **số action tối thiểu** mà hợp positive effects phủ goal; set cover là NP-hard, greedy trong $\log n$ nhưng mất admissibility | PDF 416 |
| Empty-delete-list heuristic | Relaxed problem bằng cách **bỏ negative effects** (giữ preconditions); cost solution của bài nới lỏng là heuristic — khá chính xác nhưng phải chạy một planner đơn giản | PDF 416 |
| Least commitment | Chiến lược trì hoãn quyết định trong search | PDF 416 |
| Partial-order planner (POP) | Algorithm đặt hai action vào plan mà **không** nói cái nào trước | PDF 417 |
| Linearization | Một total-order plan tương ứng với một partial-order plan (mọi linearization đều là solution) | PDF 418 |
| Ordering constraint | $A \prec B$: $A$ phải thực hiện sometime before $B$, không nhất thiết ngay trước; phải tạo proper partial order, không cycle | PDF 418 |
| Causal link | $A \xrightarrow{\ p\ } B$: "A achieves p for B"; $p$ phải giữ đúng từ $A$ tới $B$ | PDF 419 |
| Protection interval | Cách gọi khác của causal link: link bảo vệ $p$ khỏi bị phủ định trong khoảng $A$–$B$ | PDF 419 |
| Conflict / Threat | Action $C$ conflicts với $A \xrightarrow{\ p\ } B$ nếu $C$ có effect $\neg p$ và **có thể** xảy ra sau $A$, trước $B$ | PDF 419 |
| Open precondition | Precondition chưa được action nào trong plan đạt | PDF 419 |
| Consistent plan | Không cycle trong ordering constraints và không conflict với causal links; consistent + không open precondition = solution | PDF 419 |
| POP | Thuật toán partial-order planning, cài như search trong không gian plan; mỗi bước chọn **một** open precondition rồi thêm causal link + ordering và giải conflict | PDF 419–420 |
| Planning graph | Cấu trúc level $S_i$ (literal) và $A_i$ (action) xen kẽ, ghi mutex; xây polynomial | PDF 424–426 |
| Persistence action | Action "không làm gì" cho mỗi literal $C$ (precondition $C$, effect $C$) — tương đương frame axiom trong graph | PDF 425 |
| Mutex (mutual exclusion) | Quan hệ giữa hai action hoặc hai literal không thể cùng xảy ra ở một level | PDF 425–426 |
| Inconsistent effects | Mutex: một action phủ định một effect của action kia | PDF 426 |
| Interference | Mutex: một effect của action này là phủ định **precondition** của action kia | PDF 426 |
| Competing needs | Mutex: một precondition của action này mutex với một precondition của action kia | PDF 426 |
| Inconsistent support | Mutex giữa hai **literal**: mọi cặp action đạt chúng đều mutex | PDF 426 |
| Leveled off | Trạng thái khi hai level liên tiếp giống nhau; mọi level sau identical | PDF 426 |
| Level cost | Level đầu tiên một literal xuất hiện trong planning graph; admissible cho từng goal riêng | PDF 426 |
| Serial planning graph | Graph chỉ cho **một** action mỗi time step (mutex giữa mọi cặp action trừ persistence) | PDF 426–427 |
| Max-level heuristic | max level cost của các goal — **admissible**, không chính xác cao | PDF 427 |
| Level-sum heuristic | **tổng** level cost — inadmissible, tốt cho bài largely decomposable | PDF 427 |
| Set-level heuristic | Level mà **mọi** goal literal xuất hiện và **không cặp nào mutex**; dominates max-level | PDF 427 |
| GRAPHPLAN | Algorithm xen kẽ kiểm tra goal non-mutex và mở rộng graph, trích solution bằng backward search | PDF 427 |
| EXTRACT-SOLUTION | Backward search (hoặc Boolean CSP) trên planning graph để trích plan | PDF 429–430 |
| SATPLAN | Dịch planning problem thành CNF rồi áp SAT solver; lặp $T = 0..T_{max}$ | PDF 431–432 |
| Precondition axiom | $Action^t \Rightarrow Precond^t$ — bắt action phải có precondition thoả (chống model có action bất khả) | PDF 433 |
| Action exclusion axiom | Axiom ngăn hai action đồng thời; **complete** exclusion buộc total order, **partial** exclusion chỉ loại action interfere | PDF 433–434 |
| Symbol splitting | Tách action symbol arity cao thành các symbol binary (plane flew / origin / destination) để giảm số symbol xuống $T \times \lvert Act \rvert \times P \times \lvert O \rvert$ | PDF 434–435 |
| Serializable subgoals | Tồn tại thứ tự subgoal để đạt được mà không phải undo subgoal trước | PDF 436 |
| Sussman anomaly | Bài blocks world mà noninterleaved planners thời kỳ đầu không giải được (Exercise 11.11) | PDF 439, 443 |
| Linear planning | Ghép subplan theo thứ tự cố định cho từng subgoal — **incomplete** | PDF 439 |
| Interleaving | Cho phép xen kẽ action của các subplan trong một sequence — điều kiện để complete | PDF 439 |
