---
source: "AIMA 2nd edition — Chapter 10. Knowledge Representation (raw: 10_knowledge_representation.md, PDF pages 349–403 = book pages 320–374)"
topics: [ontological engineering, upper ontology, categories and objects, substances and measures, situation calculus, frame problem, successor-state axioms, event calculus, generalized events, mental objects, semantic networks, description logic, closed-world assumption, circumscription, default logic, truth maintenance systems]
last_processed: 2026-12-09
---

# 10. Knowledge Representation / Biểu diễn tri thức

## Tóm tắt (Summary)

Chương 10 trả lời câu hỏi *nội dung nào cần đặt vào knowledge base* của một logical agent, sau khi Chapters 7–9 đã cung cấp cú pháp, ngữ nghĩa và proof theory của propositional/first-order logic. Trọng tâm là **ontological engineering** — xây dựng một *upper ontology* tổng quát (categories → objects → substances → measures → actions/events → time → beliefs) đủ để dùng lại cho mọi miền chuyên biệt, với các "placeholder" cho tri thức miền được điền sau (nguồn: 10_knowledge_representation.md, trang 349).

Các trục nội dung: (1) categories và objects, inheritance, taxonomy, PartOf, bunch, measures, substances (10.2); (2) actions/situations/events với situation calculus, possibility & effect axioms, frame problem và ba lời giải (successor-state axioms, event calculus, fluent calculus), cùng các vấn đề ramification và qualification (10.3); (3) mental events — propositional attitudes, reification, referential opacity, syntactic theory of mental objects, logical omniscience (10.4); (4) một case study lớn: Internet shopping world (10.5); (5) hai họ hệ thống suy luận chuyên cho categories: semantic networks và description logics (10.6); (6) suy luận mặc định: closed-world assumption, negation as failure, stable models, circumscription, default logic (10.7); (7) truth maintenance systems — JTMS/ATMS, belief revision (10.8).

Ba tuyên bố phương pháp luận đáng nhớ: hầu hết generalizations của thế giới thực **có ngoại lệ** nên FOL thuần không đủ (đẩy sang §10.6 và Chapter 13); mọi lý thuyết về default đều **vi phạm monotonicity**; và tính tractability của description logic chỉ đạt được bằng cách **hoặc** không nói được bài toán khó **hoặc** phải dùng mô tả cỡ mũ.

## Bản đồ tiết mục (Section map)

| Mục | Tóm tắt 1 dòng | Trang PDF | Trang sách |
|---|---|---|---|
| 10.1 Ontological Engineering | Upper ontology là gì, vì sao cần, hai tiêu chí của ontology tổng quát | 349–351 | 320–322 |
| 10.2 Categories and Objects | Reify category, inheritance/taxonomy, Disjoint/Partition, PartOf, BunchOf, measures, stuff vs thing | 351–357 | 322–328 |
| 10.3 Actions, Situations, and Events | Situation calculus, possibility/effect axioms, frame problem + successor-state axioms, event calculus, generalized events, intervals | 357–369 | 328–340 |
| 10.4 Mental Events and Mental Objects | Propositional attitudes, reification vs opacity, syntactic theory (strings), knowing whether/what, knowledge preconditions | 370–373 | 341–344 |
| 10.5 The Internet Shopping World | Case study: offer/relevant-chain axioms, product taxonomy, wrappers, dominance so sánh offer | 373–378 | 344–349 |
| 10.6 Reasoning Systems for Categories | Semantic networks (link boxed/unboxed, inheritance, default values) và description logics (CLASSIC, subsumption) | 378–382 | 349–353 |
| 10.7 Reasoning with Default Information | CWA/UNA, Clark completion, negation as failure, stable models, circumscription, default logic, belief revision | 383–389 | 354–360 |
| 10.8 Truth Maintenance Systems | RETRACT, justification-based TMS, assumption-based TMS, explanations, NP-hardness | 389–391 | 360–362 |
| 10.9 Summary | Chín điểm tóm tắt của chương | 391–392 | 362–363 |
| Bibliographical and Historical Notes | Lịch sử ontology, situation/event calculus, semantic networks, DL, nonmonotonic logic, TMS | 392–398 | 363–369 |
| Exercises 10.1–10.25 | Bài tập (Shoot action, RBFS-free route planning, event calculus đồng thời, Internet shopping, KB đại học...) | 398–403 | 369–374 |

## Nội dung chi tiết (Detailed content)

### 10.1 Ontological engineering

**Vấn đề.** Chapters 7–9 cho *công nghệ* cho knowledge-based agents (syntax, semantics, proof theory); chương này hỏi *nội dung* nào cần đưa vào. Trong miền "toy", việc chọn representation không quan trọng; trong miền phức tạp (shopping trên Internet, robot trong môi trường vật lý thay đổi) cần representation tổng quát và linh hoạt hơn. Việc biểu diễn các khái niệm trừu tượng — Actions, Time, Physical Objects, Beliefs — được gọi là **ontological engineering**; nó liên quan tới knowledge engineering (§8.4) nhưng ở quy mô lớn hơn (nguồn: 10_knowledge_representation.md, trang 349).

**Upper ontology.** Khung khái niệm chung gọi là **upper ontology**, theo quy ước vẽ graph với khái niệm tổng quát ở trên và khái niệm cụ thể ở dưới. Hình 10.1 (trang 350) — tái tạo dạng cây:

| Cấp | Các khái niệm |
|---|---|
| Gốc (mọi thứ) | Everything |
| Phân đôi đầu tiên | AbstractObjects / RepresentationalObjects (Sets, Numbers) — PhysicalObjects |
| PhysicalObjects → | Processes, Things |
| Things → | Categories, Sentences, Measurements, Moments, Animals, Agents, … |
| Moments/Times/Weights | Times, Weights (measures) |
| Animals → | Agents (Humans) |
| Vật chất | Solid, Liquid, Gas |

Mỗi cung trong Figure 10.1 nghĩa là khái niệm dưới là *specialization* của khái niệm trên (nguồn: 10_knowledge_representation.md, trang 350).

**Caveat quan trọng (nguồn: trang 350).** Tác giả chọn FOL để thảo luận nội dung và tổ chức tri thức, nhưng một số khía cạnh của thế giới thực khó nắm bắt trong FOL: *hầu như mọi generalization đều có ngoại lệ, hoặc chỉ đúng ở một mức độ nào đó*. Ví dụ "tomatoes are red" là rule hữu ích nhưng có cà chua xanh, vàng, cam. Xử lý ngoại lệ và bất định là cực kỳ quan trọng nhưng **orthogonal** với việc hiểu general ontology; vì thế ngoại lệ được hoãn tới §10.6, còn thông tin bất định tới Chapter 13.

**Upper ontology dùng để làm gì.** Xét ontology cho mạch điện ở §8.4: nó bỏ hoàn toàn thời gian, tín hiệu cố định và không lan truyền, cấu trúc mạch không đổi. Tổng quát hoá dần: thêm tín hiệu tại từng thời điểm, wire length và propagation delay (cho phép mô phỏng timing); thêm lớp cổng theo công nghệ (TTL, MOS, CMOS); thêm khả năng cấu trúc/thuộc tính cổng thay đổi tự phát (reliability, diagnosis); thêm thuộc tính hình học thực (stray capacitance) thay cho biểu diễn thuần topological. Với wumpus world: thời gian hiện có cấu trúc rất đơn giản (không gì xảy ra trừ khi agent hành động, mọi thay đổi tức thời); ontology tổng quát hơn cần cho phép thay đổi đồng thời kéo dài theo thời gian; thay `Pit` bằng nhiều individual thuộc class of pits với thuộc tính khác nhau; thêm động vật khác ngoài wumpus, và có thể cần một **biological taxonomy** của wumpus world để dự đoán hành vi từ manh mối ít ỏi (nguồn: trang 351).

**Hai đặc trưng phân biệt general-purpose ontology (nguồn: trang 351).**
1. Phải áp dụng được trong hầu như mọi miền chuyên biệt (khi thêm domain-specific axioms) — nghĩa là, càng nhiều càng tốt, **không vấn đề biểu diễn nào được phép lảng tránh**.
2. Trong mọi miền đủ khó, các vùng tri thức khác nhau **phải được hợp nhất**, vì reasoning và problem solving có thể liên quan nhiều vùng đồng thời. Ví dụ robot sửa mạch cần suy luận về mạch theo electrical connectivity *và* physical layout, và về thời gian cho cả timing analysis lẫn ước lượng chi phí lao động; do đó các câu mô tả thời gian phải kết hợp được với câu mô tả không gian và phải dùng được cho cả nanosecond lẫn minute, cả angstrom lẫn meter.

Trả lời cho câu "liệu mọi ontology có hội tụ về một general-purpose ontology?" là **"Possibly."** sau nhiều thế kỷ khảo sát triết học và tính toán (nguồn: trang 351).

### 10.2 Categories and objects

**Vì sao cần categories (nguồn: trang 351–352).** Tương tác với thế giới diễn ra ở mức individual object, nhưng phần lớn reasoning diễn ra ở mức category: người mua muốn *một quả bóng rổ*, không phải quả bóng rổ BB9 cụ thể. Category cũng cho phép dự đoán sau khi phân loại: từ vỏ xanh lốm đốm, kích thước lớn, hình trứng → suy ra là dưa hấu → suy ra nó hữu ích cho fruit salad.

**Hai lựa chọn biểu diễn.** Hoặc dùng predicate `Basketball(b)`, hoặc **reify** category thành object `Basketballs`, rồi nói `Member(b, Basketballs)` (viết tắt $b \in Basketballs$) và `Subset(Basketballs, Balls)` (viết tắt $Basketballs \subset Balls$) (nguồn: trang 352).

**Năm dạng câu FOL về categories (nguồn: trang 352)** — tái tạo:

| Dạng | Ví dụ |
|---|---|
| Object là member của category | $BB9 \in Basketballs$ |
| Category là subclass của category khác | $Basketballs \subset Balls$ |
| Mọi member có một thuộc tính | $x \in Basketballs \Rightarrow Round(x)$ |
| Member được nhận diện bởi thuộc tính | $Orange(x) \wedge Round(x) \wedge Diameter(x)=9.5'' \wedge x \in Balls \Rightarrow x \in Basketballs$ |
| Category như một whole có thuộc tính | $Dogs \in DomesticatedSpecies$ |

Vì `Dogs` là category và là member của `DomesticatedSpecies`, cái sau phải là category of categories; có thể có category of categories of categories nhưng "không mấy hữu ích" (nguồn: trang 352).

**Disjoint / ExhaustiveDecomposition / Partition (nguồn: trang 352–353).**

- `Disjoint(s)`: không category nào trong $s$ có member chung. Ví dụ `Disjoint({Animals, Vegetables})`.
- `ExhaustiveDecomposition(s, c)`: mọi member của $c$ nằm trong ít nhất một category của $s$. Ví dụ `ExhaustiveDecomposition({Americans, Canadians, Mexicans}, NorthAmericans)` — *không* là partition vì có người có dual citizenship.
- `Partition(s, c)`: disjoint + exhaustive. Ví dụ `Partition({Males, Females}, Animals)`.

Định nghĩa hình thức trong sách:

$$Disjoint(s) \Leftrightarrow (\forall c_1, c_2\ c_1 \in s \wedge c_2 \in s \wedge c_1 \neq c_2 \Rightarrow Intersection(c_1,c_2)=\{\})$$
$$ExhaustiveDecomposition(s,c) \Leftrightarrow (\forall i\ i \in c \Rightarrow \exists c_2\ c_2 \in s \wedge i \in c_2)$$
$$Partition(s,c) \Leftrightarrow Disjoint(s) \wedge ExhaustiveDecomposition(s,c)$$

Category cũng có thể được định nghĩa bằng điều kiện **cần và đủ**: $x \in Bachelors \Leftrightarrow Unmarried(x) \wedge x \in Adults \wedge x \in Males$ — nhưng như sidebar natural kinds nói, định nghĩa logic chặt không phải lúc nào cũng khả thi hay cần thiết (nguồn: trang 353).

**Sidebar "Natural kinds" (nguồn: trang 355).** Có category có định nghĩa chặt (tam giác ⇔ đa giác ba cạnh); phần lớn category thực tế không có ranh giới rõ — gọi là **natural kind categories**. Ví dụ cà chua: đỏ sẫm, gần cầu, có lõm ở cuống, đường kính 2–4 inch, vỏ mỏng dai, có thịt/hạt/nước; nhưng có cà chua cam, xanh khi chưa chín, to/nhỏ khác thường, cherry tomato luôn nhỏ. Ta có tập *features* nhận diện typical tomato chứ không có định nghĩa đầy đủ (có thể có cà chua "furry" như quả đào không?). Đây là hệ quả tất yếu của môi trường **partially observable**. Giải pháp: tách cái đúng cho *mọi* instance khỏi cái đúng cho *typical* instance, bằng hàm `Typical`:

$$Typical(c) \subset c$$
$$x \in Typical(Tomatoes) \Rightarrow Red(x) \wedge Round(x)$$

Wittgenstein (1953, *Philosophical Investigations*) dùng ví dụ "games" để chỉ **family resemblances** thay cho điều kiện cần và đủ; Quine (1953) chỉ ra định nghĩa "bachelor = unmarried adult male" cũng đáng ngờ (câu "the Pope is a bachelor" không sai chặt nhưng *infelicitous* vì gây suy luận ngoài ý). Có thể giải toả bằng cách phân biệt *logical definitions cho internal representation* và *criteria tinh tế hơn cho linguistic usage*, đạt được bằng cách "filter" các assertion suy ra; hoặc dùng chính thất bại ngôn ngữ làm feedback sửa định nghĩa nội bộ.

**Physical composition (nguồn: trang 353–354).** `PartOf` với chuỗi: PartOf(Bucharest, Romania), PartOf(Romania, EasternEurope), PartOf(EasternEurope, Europe), PartOf(Europe, Earth). `PartOf` là **transitive và reflexive**:

$$PartOf(x,y) \wedge PartOf(y,z) \Rightarrow PartOf(x,z)$$
$$PartOf(x,x)$$

nên suy ra `PartOf(Bucharest, Earth)`. Category of composite objects được đặc trưng bởi quan hệ cấu trúc giữa các phần; ví dụ biped:

$$Biped(a) \Rightarrow \exists l_1,l_2,b\ Leg(l_1) \wedge Leg(l_2) \wedge Body(b) \wedge PartOf(l_1,a) \wedge PartOf(l_2,a) \wedge PartOf(b,a) \wedge Attached(l_1,b) \wedge Attached(l_2,b) \wedge l_1 \neq l_2 \wedge [\forall l_3\ Leg(l_3) \wedge PartOf(l_3,a) \Rightarrow (l_3=l_1 \vee l_3=l_2)]$$

Ký hiệu "exactly two" này vụng về (phải nói có hai chân, chúng khác nhau, và nếu ai đề xuất chân thứ ba thì nó phải trùng một trong hai); §10.6 cho thấy **description logic** biểu diễn ràng buộc "exactly two" dễ hơn.

**Bunch (nguồn: trang 354).** Muốn nói "the apples in this bag weigh two pounds" thì không được gán weight cho *set* (set là khái niệm toán học trừu tượng, không có weight). Cần khái niệm mới **bunch**:

$$BunchOf(\{Apple_1, Apple_2, Apple_3\})$$

biểu thị composite object với ba quả táo là *parts* (không phải elements). Ta có $BunchOf(\{x\}) = x$; $BunchOf(Apples)$ là composite object gồm mọi quả táo — khác với $Apples$, category/set của mọi quả táo. Định nghĩa:

$$\forall x\ x \in s \Rightarrow PartOf(x, BunchOf(s))$$
$$\forall y\ [\forall x\ x \in s \Rightarrow PartOf(x,y)] \Rightarrow PartOf(BunchOf(s), y)$$

Hai axiom này là ví dụ của **logical minimization**: định nghĩa object là object *nhỏ nhất* thoả điều kiện (nguồn: trang 354).

**Measures (nguồn: trang 354–356).** Đại lượng định lượng thường dễ: vũ trụ chứa các "measure objects" trừu tượng, ví dụ độ dài của đoạn thẳng L1 có thể gọi 1.5 inch hay 3.81 cm — cùng một độ dài, hai tên. Dùng **units function** cộng với number:

$$Length(L1) = Inches(1.5) = Centimeters(3.81)$$
$$Centimeters(2.54 \times d) = Inches(d)$$

Các ví dụ khác: `Diameter(Basketball1) = Inches(9.5)`, `ListPrice(Basketball1) = $(19)`, `d ∈ Days ⇒ Duration(d) = Hours(24)`. Cảnh báo: `$(1)` **không phải** tờ đô-la (có thể có hai tờ nhưng chỉ có một object tên `$(1)`); và `Inches(0)` với `Centimeters(0)` là cùng zero length nhưng **không** identical với zero measure khác như `Seconds(0)`.

Measures phi số (difficulty, deliciousness, beauty) không có scale đồng thuận, nhưng **điều quan trọng nhất của measure không phải giá trị số mà là khả năng sắp thứ tự**. Có thể dùng ký hiệu `>`:

$$e_1 \in Exercises \wedge e_2 \in Exercises \wedge Wrote(Norvig,e_1) \wedge Wrote(Russell,e_2) \Rightarrow Difficulty(e_1) > Difficulty(e_2)$$
$$e_1 \in Exercises \wedge e_2 \in Exercises \wedge Difficulty(e_1) > Difficulty(e_2) \Rightarrow ExpectedScore(e_1) < ExpectedScore(e_2)$$

Đủ để quyết định làm bài nào dù không dùng giá trị số nào. Các quan hệ monotonic như vậy là nền của **qualitative physics** — miền con của AI nghiên cứu suy luận về hệ vật lý mà không cần phương trình chi tiết và mô phỏng số (nguồn: trang 356).

**Substances and objects (nguồn: trang 356–357).** Thế giới gồm primitive objects (particles) và composite objects; nhưng một phần lớn thực tại "không chịu" **individuation** — chia thành object rời rạc — gọi là **stuff**. Với bơ và aardvark: có thể nói *một* aardvark, nhưng không có con số rõ ràng của "butter-objects" vì bất kỳ phần nào của một butter-object cũng là butter-object (tới khi rất nhỏ); cắt aardvark làm đôi không được hai aardvark. Ngôn ngữ phân biệt **count nouns** (aardvarks, holes, theorems) và **mass nouns** (butter, water, energy).

Biểu diễn: nhận một *lump* bơ là `Butters` (object như aardvark), định nghĩa category `Butter` gồm mọi thứ mà ta có thể nói "It's butter":

$$x \in Butter \wedge PartOf(y,x) \Rightarrow y \in Butter$$
$$x \in Butter \Rightarrow MeltingPoint(x, Centigrade(30))$$

Bơ có thể vàng, nhẹ hơn nước, mềm ở nhiệt độ phòng, nhiều chất béo — nhưng **không có size, shape hay weight cụ thể**. `UnsaltedButter` cũng là stuff; còn `PoundOfButter` (mọi butter-object nặng 1 pound) **không** phải substance: cắt đôi một pound bơ không được hai pound bơ.

Cơ chế: một số thuộc tính là **intrinsic** — thuộc về bản thể chất liệu, không thuộc về object như một whole; khi cắt đôi, hai mảnh giữ cùng tập intrinsic properties (density, boiling point, flavor, color, ownership). **Extrinsic** thì ngược lại: weight, length, shape, function… không được giữ khi chia nhỏ. Do đó: class chỉ gồm intrinsic properties trong định nghĩa là **substance / mass noun**; class có bất kỳ extrinsic property nào là **count noun**. `Stuff` là substance category tổng quát nhất (không nêu intrinsic property nào); `Thing` là discrete object category tổng quát nhất (không nêu extrinsic property nào); mọi physical object thuộc cả hai nên hai category **coextensive** (nguồn: trang 357).

### 10.3 Actions, situations, and events

**Động cơ (nguồn: trang 357).** Suy luận về kết quả hành động là trung tâm của knowledge-based agent. Nhược điểm của propositional logic: phải có một bản sao mô tả hành động cho mỗi thời điểm hành động có thể được thực hiện; FOL tránh được điều đó bằng cách lượng hoá trên thời gian/situation.

**Ontology của situation calculus (nguồn: trang 358).**
- Actions: logical terms như `Forward`, `Turn(Right)`; giả định môi trường chỉ có **một** agent (nếu nhiều, thêm argument để nói agent nào).
- Situations: logical terms gồm situation ban đầu `S0` và mọi situation sinh ra bằng cách áp dụng action lên situation. Hàm `Result(a,s)` (đôi khi gọi `Do`) đặt tên situation kết quả khi thực hiện $a$ trong $s$.
- **Fluents**: functions và predicates thay đổi theo situation (vị trí agent, sự sống của wumpus). Theo quy ước, situation **luôn là argument cuối**. Ví dụ `¬Holding(G1,S0)`, `Age(Wumpus,S0)`.
- Atemporal/eternal predicates & functions vẫn được phép: `Gold(G1)`, `LeftLegOf(Wumpus)`.

**Action sequences (nguồn: trang 359).**

$$Result([\ ], s) = s$$
$$Result([a\,|\,seq], s) = Result(seq, Result(a,s))$$

Hai task: **projection** (suy ra kết quả của một chuỗi hành động cho trước) và **planning** (tìm chuỗi đạt hiệu quả mong muốn) — nguồn: trang 359.

**Ví dụ wumpus cải tiến (nguồn: trang 359).** Bỏ orientation, agent `Go` từ location sang location kề. Agent ở [1,1], vàng ở [1,2], đích là có vàng tại [1,1]. Fluent predicates `At(o,x,s)` và `Holding(o,s)`. KB ban đầu: `At(Agent,[1,1],S0) ∧ At(G1,[1,2],S0)`; cần thêm `Gold(G1) ∧ Adjacent([1,1],[1,2]) ∧ Adjacent([1,2],[1,1])`, và phải nói cả những gì **không** đúng trong $S_0$ (sách trì hoãn chi tiết này, xem trang 355). Truy vấn lập kế hoạch:

$$\exists seq\ At(G1,[1,1],Result(seq,S0))$$

**Hai loại axiom (nguồn: trang 359).**

```
POSSIBILITY AXIOM:  Preconditions ⇒ Poss(a, s)
EFFECT AXIOM:       Poss(a,s) ⇒ Changes that result from taking action
```

Possibility axioms cho thế giới ví dụ:

$$At(Agent,x,s) \wedge Adjacent(x,y) \Rightarrow Poss(Go(x,y),s)$$
$$Gold(g) \wedge At(Agent,x,s) \wedge At(g,x,s) \Rightarrow Poss(Grab(g),s)$$
$$Holding(g,s) \Rightarrow Poss(Release(g),s)$$

Effect axioms:

$$Poss(Go(x,y),s) \Rightarrow At(Agent,y,Result(Go(x,y),s))$$
$$Poss(Grab(g),s) \Rightarrow Holding(g,Result(Grab(g),s))$$
$$Poss(Release(g),s) \Rightarrow \neg Holding(g,Result(Release(g),s))$$

**Thất bại và frame problem (nguồn: trang 360–361).** Sau `Go([1,1],[1,2])` ta suy ra agent ở [1,2]. Nhưng để `Grab(G1)` khả thi cần `At(G1,[1,2],Result(Go(...),S0))` — KB **không** suy ra được, vì effect axioms nói cái gì *thay đổi* mà không nói cái gì *giữ nguyên*. Biểu diễn mọi thứ giữ nguyên là **frame problem**. Phải giải hiệu quả vì trong thế giới thực gần như mọi thứ giữ nguyên gần như mọi lúc; mỗi action chỉ ảnh hưởng một phần rất nhỏ của toàn bộ fluents.

**Frame axioms tường minh** (ví dụ chuyển động không làm dịch các vật khác trừ khi đang cầm):

$$At(o,x,s) \wedge (o \neq Agent) \wedge \neg Holding(o,s) \Rightarrow At(o,x,Result(Go(y,z),s))$$

Với $F$ fluent predicates và $A$ actions cần $O(AF)$ frame axioms; nếu mỗi action có nhiều nhất $E$ effects ($E \ll F$) thì nên biểu diễn bằng KB cỡ $O(AE)$ — đây là **representational frame problem**. **Inferential frame problem** (liên quan chặt) là project kết quả của chuỗi $t$ hành động trong thời gian $O(Et)$ thay vì $O(Ft)$ hay $O(AEt)$. Còn **qualification problem** — bảo đảm mọi điều kiện cần cho thành công của action đã được nêu (ví dụ `Go` thất bại nếu agent chết dọc đường) — **không có lời giải đầy đủ** (nguồn: trang 361).

**Successor-state axioms (nguồn: trang 361–362).**

```
SUCCESSOR-STATE AXIOM:
  Action is possible ⇒
    (Fluent is true in result state ⇔ Action's effect made it true
                                      ∨ It was true before and action left it alone)
```

Dùng $\Leftrightarrow$ (không phải $\Rightarrow$): fluent đúng **khi và chỉ khi** vế phải đúng, nên trạng thái kế được xác định hoàn toàn từ trạng thái hiện tại và action ⇒ **không cần thêm frame axioms**. Với `At` của agent:

$$Poss(a,s) \Rightarrow (At(Agent,y,Result(a,s)) \Leftrightarrow a = Go(x,y) \vee (At(Agent,y,s) \wedge a \neq Go(y,z)))$$

Với `Holding`: agent đang giữ $g$ sau action nếu action là grab $g$ và grab khả thi, hoặc đã giữ $g$ và action không phải release. Tổng kích thước axioms là $O(AE)$ literals (mỗi effect của mỗi action được nêu đúng một lần), trải trên $F$ axioms nên axiom trung bình cỡ $AE/F$.

**Ramification problem (nguồn: trang 362).** Successor-state axioms trên xử lý `At` cho agent nhưng **không** cho vàng, nên vẫn không chứng minh được kế hoạch ba bước. Cần nói rằng **implicit effect** của việc agent đi từ $x$ sang $y$ là vàng đang cầm cũng đi theo (và cả kiến trên vàng, vi khuẩn trên kiến…). Xử lý implicit effects là **ramification problem**; trong miền này giải bằng successor-state axiom tổng quát hơn cho `At`:

$$Poss(a,s) \Rightarrow At(o,y,Result(a,s)) \Leftrightarrow (a=Go(x,y) \wedge (o=Agent \vee Holding(o,s))) \vee (At(o,y,s) \wedge \neg(\exists z\ y \neq z \wedge a=Go(y,z) \wedge (o=Agent \vee Holding(o,s))))$$

**Unique names (nguồn: trang 362–363).** Inference dùng các axiom này phải chứng minh được **nonidentity**; FOL cho phép các hằng khác nhau chỉ cùng object nên KB phải có axiom ngăn điều đó: **unique names axiom** phát biểu disequality cho mọi cặp hằng; khi theorem prover *giả định* thay vì viết ra, gọi là **unique names assumption**. Cũng cần disequalities giữa action terms: `Go([1,1],[1,2])` khác `Go([1,2],[1,1])` và khác `Grab(G1)`. **Unique action axioms**: (a) mỗi loại action là distinct (không `Go` nào là `Grab`); (b) hai action term cùng tên action chỉ cùng action nếu mọi object tương ứng trùng nhau. Tổ hợp *initial state description + successor-state axioms + unique name axiom + unique action axioms* đủ để chứng minh kế hoạch đạt goal.

**Inferential frame problem — lời giải (nguồn: trang 363–364).** Với kế hoạch $t$ bước, cần xét $F$ frame axioms tại mỗi bước ⇒ $O(AEt)$ công suy luận (phần lớn là copy fluent không đổi). Hai hướng: bỏ situation calculus và phát minh formalism mới (**fluent calculus**), hoặc sửa cơ chế inference. Ý tưởng: thêm `PosEffect(a,F_i)` / `NegEffect(a,F_i)` rồi viết lại schema:

$$Poss(a,s) \Rightarrow F_i(Result(a,s)) \Leftrightarrow PosEffect(a,F_i) \vee [F_i(s) \wedge \neg NegEffect(a,F_i)]$$

Ba việc cần làm để inference hiệu quả:
1. Index `PosEffect`/`NegEffect` theo argument đầu để tìm effects của một action trong $O(1)$.
2. Index axioms để khi biết $F_i$ là effect của action, tìm axiom cho $F_i$ trong $O(1)$.
3. Biểu diễn mỗi situation như *situation trước + delta*, nên nếu không đổi gì thì không tốn công.

Kết quả: mỗi bước xem action hiện tại, lấy effects, cập nhật tập fluent đúng; trung bình $E$ cập nhật/bước ⇒ tổng $O(Et)$ — lời giải cho inferential frame problem.

**Event calculus (nguồn: trang 364).** Situation calculus tốt khi một agent thực hiện hành động tức thời, rời rạc; khi action có thời lượng và có thể chồng lấp thì awkward. **Event calculus** dựa trên *điểm thời gian* thay vì situation. Fluent đúng tại thời điểm nếu nó được *khởi tạo* bởi một event trong quá khứ và không bị *kết thúc* bởi event xen giữa:

$$Initiates(e,f,t)$$ — event $e$ tại $t$ làm $f$ thành đúng;
$$Terminates(e,f,t)$$ — $f$ thôi đúng;
$$Happens(e,t)$$ — $e$ xảy ra tại $t$;
$$Clipped(f,t_1,t_2)$$ — $f$ bị kết thúc bởi event nào đó giữa $t_1$ và $t_2$; axiom: $f$ đúng tại $t_2$ nếu $f$ được initiate tại $t_1 < t_2$ và không bị clipped trong $(t_1,t_2)$ (công thức bị OCR mất, xem ghi chú Ngoại lệ).

Cho phép nói `Happens(TurnOff(LightSwitch1), 1:00)`. Nhiều mở rộng đã được làm cho indirect effects, events with duration, concurrent events, continuously changing events, nondeterministic effects, causal constraints — "hiện tại chưa có lời giải hoàn toàn thoả đáng cho hầu hết, nhưng không gặp trở ngại không vượt qua được" (nguồn: trang 364).

**Generalized events (nguồn: trang 364–366).** Vũ trụ có chiều không gian và thời gian (wumpus world: 2 chiều + thời gian rời rạc; thế giới thực: 3 + 1, liên tục). **Generalized event** là "space-time chunk", tổng quát hoá actions, locations, times, fluents, physical objects. Ví dụ quan hệ **subevent**: `SubEvent(BattleOfBritain, WorldWarII)`, `SubEvent(WorldWarII, TwentiethCentury)`; `SubEvent` là trường hợp đặc biệt của `PartOf`, transitive và reflexive. `Period(e)` là interval nhỏ nhất bao event; `Duration(Period(WorldWarII)) > Years(5)`. `In(Sydney, Australia)`; `Location(e)` là place nhỏ nhất bao $e$. Event thuộc category: $\exists w\ w \in CivilWars \wedge SubEvent(w,1640s) \wedge In(Location(w), England)$.

Trả lời cho câu "`Go([1,1],[1,2])` là event gì?": **không phải event** — trong kế hoạch `[Go([1,1],[1,2]), Go([1,2],[1,1]), Go([1,1],[1,2])]` có hai event khác nhau ở hai thời điểm; `Go([1,1],[1,2])` là tên của **category of events** (mọi event agent đi từ [1,1] sang [1,2]) — nguồn: trang 366. Đây là lần đầu category được đặt tên bởi complex term; bỏ argument tạo category tổng quát hơn: $Go(x,y) \subset Go(x,y)$, $Go(x,y) \subset GoFrom(x)$; thêm argument tạo category cụ thể hơn (ví dụ thêm agent). Viết tắt $E(c,i) \Leftrightarrow \exists e\ e \in c \wedge SubEvent(e,i)$, ví dụ $E(Fly(Shankar,NewYork,NewDelhi), Yesterday)$.

**Processes (nguồn: trang 366–367).** **Discrete events** có cấu trúc xác định (chuyến đi của Shankar có đầu, giữa, cuối; bị ngắt giữa chừng thì thành event khác). Ngược lại, category `Flying(Shankar)`: mọi subinterval của một chuyến bay vẫn thuộc `Flying(Shankar)` — đó là **process category** hay **liquid event category**. Dùng $T(c,i)$ để nói event loại $c$ xảy ra **đúng** trên interval $i$ (bắt đầu và kết thúc cùng lúc với interval), ví dụ $T(Working(Stuart), TodayLunchHour)$. Phân biệt liquid/nonliquid events tương tự substance/object: liquid event types còn gọi là **temporal substances**, còn butter là **spatial substances**. Liquid events mô tả cả quá trình *không đổi* liên tục — gọi là **states**, ví dụ $T(In(Shankar,NewYork), Today)$.

**Fluent calculus (nguồn: trang 367).** Reify *tổ hợp* fluents, không chỉ từng fluent. Hàm `Both(e1,e2)` viết là $e_1 \circ e_2$ ("∘" commutative và associative như conjunction). Ví dụ $\exists p,i\ (p \in People) \wedge T(Walk(p) \circ ChewGum(p), i)$. Có thể định nghĩa disjunction/negation nhưng phải cẩn thận: "agent was either walking or chewing gum for the last two minutes" có thể nghĩa *một trong hai suốt interval* (**OneOf**) hay *luân phiên* (**Either**). Hình 10.4 vẽ (a) $T(Both(p,q),i)$, (b) $T(OneOf(p,q),i)$, (c) $T(Either(p,q),i)$.

**Intervals (nguồn: trang 367–368).** `Partition({Moments, ExtendedIntervals}, Intervals)`; chỉ moments có duration 0: $i \in Moments \Leftrightarrow Duration(i) = Seconds(0)$. Time scale tuỳ ý, đo bằng giây, **moment tại nửa đêm GMT 1/1/1900 có time 0**; `Start`/`End` chọn moment sớm nhất/muộn nhất; `Time` cho điểm trên scale; `Duration` là hiệu:

$$Interval(i) \Rightarrow Duration(i) = (Time(End(i)) - Time(Start(i)))$$
$$Time(Start(AD1900)) = Seconds(0)$$
$$Time(Start(AD2001)) = Seconds(3187324800)$$
$$Time(End(AD2001)) = Seconds(3218860800)$$
$$Duration(AD2001) = Seconds(31536000)$$

Hàm `Date` nhận 6 argument (giờ, phút, giây, ngày, tháng, năm): $Time(Start(AD2001)) = Date(0,0,0,1,Jan,2001)$; $Date(0,20,21,24,1,1995) = Seconds(3000000000)$. Hai interval **Meet** nếu end của cái đầu bằng start của cái sau; có thể định nghĩa `Before`, `After`, `During`, `Overlap` chỉ bằng `Meet` nhưng trực quan hơn khi dùng điểm trên time scale:

$$Meet(i,j) \Leftrightarrow Time(End(i)) = Time(Start(j))$$
$$Before(i,j) \Leftrightarrow Time(End(i)) < Time(Start(j))$$
$$After(j,i) \Leftrightarrow Before(i,j)$$
$$During(i,j) \Leftrightarrow Time(Start(j)) < Time(Start(i)) \wedge Time(End(i)) < Time(End(j))$$
$$Overlap(i,j) \Leftrightarrow \exists k\ During(k,i) \wedge During(k,j)$$

Ví dụ: `After(ReignOf(ElizabethII), ReignOf(GeorgeVI))`, `Overlap(Fifties, ReignOf(Elvis))`, `Start(Fifties)=Start(AD1950)`, `End(Fifties)=End(AD1959)`.

**Fluents and objects (nguồn: trang 369–370).** Physical object có thể xem là generalized event (một chunk space-time). USA là event bắt đầu 1776 với 13 bang, nay 50 bang; dùng **state fluents**: $E(Population(USA, 271000000), AD1999)$. `President(USA)` không thể là term đổi giá trị theo thời gian (một term chỉ denote đúng một object trong một model structure); `President(USA,t)` thì khác object theo $t$ nhưng ontology ở đây tách time index khỏi fluent. Vậy `President(USA)` denote **một** object gồm những người khác nhau tại các thời điểm: George Washington 1789–1796, John Adams 1796–1800, … Để nói Washington là tổng thống suốt 1790:

$$T(President(USA) = George\ Washington, AD1790)$$

Lưu ý: "=" ở đây phải là **function symbol**, không phải logical operator — không phải Washington và President(USA) *logically identical* năm 1790 (logical identity không đổi theo thời gian); identity là giữa các *subevent* của mỗi object xác định bởi period 1790. Cũng đừng nhầm George Washington với một collection of atoms: tập nguyên tử cấu thành ông thay đổi đáng kể theo thời gian; mỗi nguyên tử có "lifetime" rất dài, chúng giao nhau một thời gian rồi tách ra (nguồn: trang 370).

### 10.4 Mental events and mental objects

**Động cơ (nguồn: trang 370).** Các agent đã xây dựng có beliefs và suy ra beliefs mới, nhưng không agent nào *biết về* beliefs hay về deduction. Trong miền đơn agent, tri thức về tri thức và quá trình suy luận của chính mình hữu ích để **điều khiển inference** (nếu biết mình không biết gì về địa lý Romania thì khỏi tốn công tính đường Arad→Bucharest; có thể lập kế hoạch *thay đổi* tri thức, ví dụ mua bản đồ). Trong miền đa agent, cần suy luận về mental states của agent khác (cảnh sát Romania có thể biết đường, nên hỏi).

Cần một **model của mental objects** trong đầu ai đó (hay trong KB) và các mental process thao tác trên chúng; model phải trung thực nhưng không cần chi tiết (không cần dự đoán mất bao nhiêu millisecond để suy luận, neuron nào bắn) — chỉ cần kết luận cảnh sát sẽ chỉ đường nếu biết và tin ta bị lạc.

**Propositional attitudes (nguồn: trang 370–371).** `Believes`, `Knows`, `Wants` là **propositional attitudes**: thái độ của agent với một proposition. `Believes(Lois, x)` — $x$ là gì? Không thể là logical sentence (chỉ term mới làm argument của predicate). Nếu `Flies` là **function** thì `Flies(Superman)` là ứng viên mental object: biến proposition thành object gọi là **reification**.

**Vấn đề opacity.** Nếu `Clark = Superman` thì `Flies(Clark) = Flies(Superman)`, nên phải kết luận Lois tin Clark bay được, dù cô không tin Clark là Superman:

$$(Superman = Clark) \Rightarrow (Believes(Lois, Flies(Superman)) \Leftrightarrow Believes(Lois, Flies(Clark)))$$

Có một nghĩa *đúng* (Lois tin *về một người* nào đó, tình cờ tên Clark, rằng người đó bay được) nhưng nghĩa kia *sai* (hỏi "Clark bay được không?" cô sẽ nói không). Reified objects/events phục vụ nghĩa thứ nhất; nghĩa thứ hai cần **reify descriptions** để Clark và Superman là hai description khác nhau (dù cùng referent).

Tính chất thay thế tự do term bằng term bằng nhau là **referential transparency** (mọi quan hệ trong FOL đều có). Ta muốn `Believes` có second argument **referentially opaque**. Hai cách: **modal logic** (Believes/Knows thành modal operators opaque) hoặc **syntactic theory of mental objects** — mental objects biểu diễn bằng **strings**, KB của agent là tập string biểu diễn các câu nó tin. String là complex term denote list of symbols; `Flies(Clark)` biểu diễn bằng `[F,l,i,e,s,(,C,l,a,r,k,)]`, viết tắt là quoted string `"Flies(Clark)"`. **Unique string axiom**: strings identical iff chúng gồm các ký tự identical ⇒ dù `Clark = Superman` vẫn có `"Clark" ≠ "Superman"` (nguồn: trang 371).

**Cú pháp/ngữ nghĩa/Proof theory cho string language (nguồn: trang 372).** `Den` map string → object nó denote; `Name` map object → string là tên của một hằng denote object đó:

$$Den("Clark") = ManOfSteel \wedge Den("Superman") = ManOfSteel$$
$$Name(ManOfSteel) = "X11"$$

Inference rule — Modus Ponens viết sai lần đầu: `Believes(a,p) ∧ Believes(a,"p ⇒ q") ⇒ Believes(a,q)` — sai vì string `"p ⇒ q"` chứa chữ 'p','q' chứ không liên quan gì tới string là giá trị của biến $p,q$. Dạng đúng dùng `Concat`:

$$LogicalAgent(a) \wedge Believes(a,p) \wedge Believes(a, Concat(p, "\Rightarrow", q)) \Rightarrow Believes(a,q)$$

viết tắt $Concat(p,"\Rightarrow",q)$ là `"p ⇒ q"`: dấu `:` trong string là **unquoted** (thay giá trị biến vào). Lisp programmer nhận ra đây là comma/backquote; Perl programmer nhận ra `$-variable interpolation`.

Rule riêng cho belief: nếu agent tin điều gì thì nó tin rằng nó tin điều đó:

$$LogicalAgent(a) \wedge Believes(a,p) \Rightarrow Believes(a, "Believes(Name(a), p)")$$

**Logical omniscience (nguồn: trang 372).** Với các axiom này agent suy ra **mọi** hệ quả của beliefs một cách không thể sai — **logical omniscience**. Đã có nhiều cố gắng định nghĩa *limited rational agents* (số deduction có hạn trong thời gian có hạn); chưa cái nào hoàn toàn thoả đáng, nhưng cho phép dự đoán trong phạm vi rất hẹp về limited agents.

**Knowledge và belief (nguồn: trang 372–373).** Knowledge thường được nói là **justified true belief**: tin vì lý do không thể bác bỏ *và* điều đó đúng ⇒ biết. "Lý do không thể bác bỏ" cần để tránh "tôi biết lần tung này sẽ ra mặt ngửa" và đúng một nửa số lần. `Knows(a,p)`. Định nghĩa "knowing whether": Lois biết *liệu* Clark bay được nếu cô biết Clark bay được **hoặc** biết Clark không bay được. "Knowing what" khó hơn: không đủ nói $\exists x\ Knows(PhoneNumber(Bob)=x)$ vì agent có thể biết Alice và Bob cùng số mà không biết số; định nghĩa tốt hơn đòi agent ý thức được một $x$ là string of digits và là số của Bob:

$$KnowsWhat(a, "PhoneNumber(b)") \Leftrightarrow \exists x\ Knows(a, "x = PhoneNumber(b)") \wedge x \in DigitStrings$$

Với câu hỏi khác, tiêu chí "câu trả lời chấp nhận được" khác (thủ phủ New York phải là proper name "Albany", không phải "the city where the state house is"), nên `KnowsWhat` là quan hệ **ba ngôi**: agent, string biểu diễn term, và category mà câu trả lời phải thuộc: `KnowsWhat(Agent,"Capital(NewYork)",ProperNames)`, `KnowsWhat(Agent,"PhoneNumber(Bob)",DigitStrings)`.

**Knowledge, time, and action (nguồn: trang 373).** Reify `Believes` để nói belief theo thời gian: $T(Believes(Lois,"Flies(Superman)"), Today)$; belief về proposition đổi theo thời gian: $T(Believes(Lois,"T(Flies(Superman),Yesterday)"), Today)$. Dùng event calculus để lập kế hoạch có **knowledge preconditions** (quay số cần biết số) và **knowledge effects** (tra số có hiệu quả là biết số):

$$Initiates(Lookup(a,"PhoneNumber(b)"), KnowsWhat(a,"PhoneNumber(b)",DigitStrings), t)$$

Kế hoạch thu thập & dùng thông tin thường viết bằng **runtime variables**: `[Lookup(Agent,"PhoneNumber(Bob)",n), Dial(n)]` — $n$ được ràng buộc bởi `Lookup` rồi dùng bởi `Dial`. Loại plan này hay gặp trong miền partially observable và ở Chapter 12.

### 10.5 The Internet shopping world

**Bài toán (nguồn: trang 373–374).** Shopping research agent nhận product description từ buyer và tạo danh sách Web page bán sản phẩm đó. Có trường hợp mô tả chính xác ("Coolpix 995 digital camera" — tìm cửa hàng offer tốt nhất) và trường hợp mô tả một phần ("digital camera for under $300" — phải so sánh nhiều sản phẩm). Môi trường là **toàn bộ World Wide Web**, không phải môi trường toy. Percept là Web page nhưng agent nhìn page như **character string** gồm chữ thường và HTML markup (Figure 10.7, trang 374): `<i>Select</i>` nghĩa là bật italic, in "Select", tắt italic; `<a href="url">anchor</a>` tạo hypertext link. Phức tạp của Internet perception: cookies, Java, Javascript, Flash, robot exclusion protocols, malformed HTML, sound/movie files, chữ chỉ có trong ảnh JPEG — "một agent xử lý được cả Internet gần phức tạp như robot di chuyển trong thế giới thực".

**Axioms cho offer (nguồn: trang 375).**

$$RelevantOffer(page,url,query) \Leftrightarrow Relevant(page,url,query) \wedge Offer(page)$$
$$Offer(page) \Leftrightarrow (InTag("a",str,page) \vee InTag("form",str,page)) \wedge (In("buy",str) \vee In("price",str))$$
$$InTag(tag,str,page) \Leftrightarrow In("<"+tag+str+"</"+tag, page)$$
$$In(sub,str) \Leftrightarrow \exists i\ str[i:i+Length(sub)] = sub$$

(Page có review laptop là *relevant* nhưng không phải *offer* nếu không có cách mua.)

**Duyệt link (nguồn: trang 375–376).** Stores: `Amazon`, `Ebay`, `GenStore` với `Homepage`. Page relevant nếu đến được bằng chuỗi relevant category link từ homepage rồi thêm một link tới offer:

$$Relevant(page,url,query) \Leftrightarrow \exists store,home\ store \in OnlineStores \wedge Homepage(store,home) \wedge \exists url_2\ RelevantChain(home,url_2,query) \wedge Link(url_2,url) \wedge page=GetPage(url)$$

$$RelevantChain(start,end,query) \Leftrightarrow (start=end) \vee (\exists u,text\ LinkText(start,u,text) \wedge RelevantCategoryName(query,text) \wedge RelevantChain(u,end,query))$$

`RelevantCategoryName(query,text)` đúng khi: text và query đặt tên **cùng** category ("laptop computers"/"laptops"), hoặc text đặt tên **supercategory** ("computers"), hoặc **subcategory** ("ultralight notebooks"). Ngược lại thì irrelevant ("mainframe computers", "lawn & garden").

**Taxonomy sản phẩm (Figure 10.8, trang 376–377)** — tái tạo:

| (a) Subclass facts | (b) `Name(string, category)` |
|---|---|
| Books ⊂ Products | Name("books", Books) |
| MusicRecordings ⊂ Products | Name("music", MusicRecordings) |
| MusicCDs ⊂ MusicRecordings | Name("CDs", MusicCDs) |
| MusicTapes ⊂ MusicRecordings | Name("tapes", MusicTapes) |
| Electronics ⊂ Products | Name("electronics", Electronics) |
| DigitalCameras ⊂ Electronics | Name("digital cameras", DigitalCameras) |
| StereoEquipment ⊂ Electronics | Name("stereos", StereoEquipment) |
| Computers ⊂ Electronics | Name("computers", Computers) |
| LaptopComputers ⊂ Computers | Name("laptops", LaptopComputers) |
| DesktopComputers ⊂ Computers | Name("desktops", DesktopComputers) |

Không thể liệt kê hết category mua sắm (buyer luôn có mong muốn mới, nhà sản xuất luôn ra sản phẩm mới — "electric kneecap warmers?"), nhưng ontology khoảng **một nghìn categories** là công cụ rất hữu ích cho hầu hết buyer.

**Synonymy & ambiguity (nguồn: trang 377).** *Synonymy*: hai tên cho cùng category ("laptop computers"/"laptops"). *Ambiguity*: một tên cho hai category trở lên — thêm `Name("CDs", CertificatesOfDeposit)` thì "CDs" đặt tên hai category. Cả hai làm tăng số path phải theo và có thể làm khó xác định page có relevant. Vấn đề nghiêm trọng hơn: rất nhiều cách mô tả người dùng có thể gõ ("laptop" khi KB chỉ có "laptops"; hoặc "a computer I can fit on the tray table of an economy-class seat in a Boeing 737") — không thể liệt kê trước; worst case cần full natural language understanding (Chapter 22). Thực tế vài rule đơn giản (cho "laptop" khớp "laptops") đi được rất xa.

**Procedural attachment (nguồn: trang 377).** Thiếu `GetPage(url)`: agent không có nội dung mọi URL trong KB, cũng không có rule suy ra. Có thể sắp xếp để thủ tục HTTP thích hợp được thực thi mỗi khi subgoal liên quan `GetPage`, khiến inference engine *tưởng* toàn bộ Web nằm trong KB — **procedural attachment**.

**Wrappers & so sánh offer (nguồn: trang 377–378).** **Wrapper** trích thông tin từ page và thêm assertion vào KB; thường áp một *hierarchy of wrappers*: rất tổng quát (ngày, giá), cụ thể hơn (thuộc tính sản phẩm máy tính), và nếu cần thì site-specific. Ví dụ page gen-store.com có text "YVM ThinkBook 970. Our price: $1449.00" → wrapper rút ra: laptop 14" ColorLCD, 512 MB, 2.4 GHz, offer thuộc GenStore, URL, price, date hôm nay (xem ghi chú OCR về `$(449)` vs `$1449.00`). Điểm khái niệm: **giá là thuộc tính của offer, không phải của product** — cùng một laptop có thể đổi giá theo ngày, và với nhà/painting cùng một object có thể được nhiều intermediary chào bán đồng thời với giá khác nhau; còn các phức tạp chưa xử lý: giá phụ thuộc phương thức thanh toán và điều kiện được discount của buyer.

So sánh offer — tái tạo nguyên văn:

| Offer | CPU | RAM | Disk | Ổ | Giá |
|---|---|---|---|---|---|
| A | 2.4 GHz | 512 MB | 80 GB | DVD, CDRW | $1695 |
| B | 2.0 GHz | 1 GB | 120 GB | DVD, CDRW | $1800 |
| C | 2.2 GHz | 512 MB | 80 GB | DVD, CDRW | $1800 |

$C$ bị $A$ **dominate** (A rẻ hơn, nhanh hơn, các mặt khác như nhau). Định nghĩa: $X$ dominates $Y$ nếu $X$ tốt hơn ở **ít nhất một** attribute và **không tệ hơn** ở bất kỳ attribute nào. A và B không dominate nhau; để chọn cần biết buyer đánh đổi CPU speed/price với memory/disk thế nào (preferences nhiều attribute: §16.4). Agent trả về danh sách **undominated offers** khớp mô tả; kết quả dựa trên giả định mọi người thích rẻ hơn, CPU nhanh hơn, nhiều storage hơn — một số attribute (screen size trên notebook) phụ thuộc sở thích (portability vs visibility) nên agent phải hỏi user.

### 10.6 Reasoning systems for categories

Hai họ hệ thống gần nhau: **semantic networks** (đồ hoạ trực quan + thuật toán hiệu quả suy ra thuộc tính của object từ category membership) và **description logics** (ngôn ngữ hình thức để xây/dựng và kết hợp định nghĩa category + thuật toán quyết định quan hệ subset/superset) (nguồn: trang 378).

**Semantic networks (nguồn: trang 379).** Năm 1909 Charles Peirce đề xuất **existential graphs** — "the logic of the future" — mở đầu tranh luận "logic" vs "semantic networks"; nhưng networks có ngữ nghĩa xác định *là* một dạng logic, chỉ khác ở "human interface". Đặc điểm: có thể biểu diễn individual objects, categories, relations; ký pháp điển hình: tên object/category trong oval/box, nối bằng cung có nhãn. Figure 10.9 (trang 380) có link `MemberOf` giữa Mary và FemalePersons (ứng với $Mary \in FemalePersons$), link `SisterOf` Mary→John (ứng với $SisterOf(Mary,John)$), link `SubsetOf` giữa categories.

**Cạm bẫy: thuộc tính của member vs của category (nguồn: trang 379).** Không thể vẽ `HasMother` từ `Persons` sang `FemalePersons` vì `HasMother` là quan hệ giữa một person và mẹ của người đó, còn categories **không có mẹ**. Vì thế dùng ký pháp đặc biệt — **double-boxed link** — để khẳng định:

$$\forall x\ x \in Persons \Rightarrow [\forall y\ HasMother(x,y) \Rightarrow y \in FemalePersons]$$

Tương tự, muốn nói persons có hai chân ($\forall x\ x \in Persons \Rightarrow Legs(x,2)$) thì không được khẳng định *category* có chân: dùng **single-boxed link** để nói thuộc tính của *mọi member*. (Đây chính là lỗi của một số hệ thống đầu tiên, bị McDermott 1976 chỉ trích trong "Artificial Intelligence Meets Natural Stupidity"; lỗi phổ biến khác là dùng `IsA` cho cả subset lẫn membership.)

**Inheritance algorithm (nguồn: trang 379).** Để biết Mary có mấy chân: đi theo link `MemberOf` từ Mary tới category của cô, rồi đi theo `SubsetOf` **lên** hierarchy cho tới khi tìm category có boxed `Legs` link (ở đây là `Persons`). Chính sự đơn giản và hiệu quả so với logical theorem proving là một trong những lý do hấp dẫn chính của semantic networks.

**Multiple inheritance (nguồn: trang 380).** Khi object thuộc nhiều category, hoặc category là subset của nhiều category khác, thuật toán có thể tìm hai hay nhiều giá trị xung đột. Vì thế multiple inheritance bị **cấm** trong một số OOP language (Java); thường được cho phép trong semantic networks nhưng thảo luận để §10.7.

**Inverse links (nguồn: trang 380).** `HasSister` là inverse của `SisterOf`: $\forall p,s\ HasSister(p,s) \Leftrightarrow SisterOf(s,p)$. Có thể khẳng định nếu links được reify (thành object): có object `SisterOf` nối bằng link `Inverse` tới `HasSister`; khi truy vấn "ai là SisterOf John", inference phát hiện `HasSister` là inverse và trả lời bằng link `HasSister` từ John tới Mary. Không có inverse info thì phải kiểm tra mọi female person. Nguyên nhân: semantic networks chỉ **index trực tiếp** theo objects, categories và các link xuất phát từ chúng — trong từ vựng FOL, như thể KB chỉ được index trên argument đầu của mỗi predicate.

**Hạn chế: chỉ binary relations (nguồn: trang 380–381).** `Fly(Shankar,NewYork,NewDelhi,Yesterday)` không khẳng định trực tiếp được; phải reify proposition thành event thuộc event category (Figure 10.10). Việc buộc phải dùng binary relations tạo ra một ontology reified concepts phong phú — "phần lớn ontology trong chương này khởi nguồn từ semantic network systems". Reification cho phép biểu diễn **mọi ground, function-free atomic sentence** của FOL; một số câu universally quantified biểu diễn được bằng inverse links + mũi tên boxed đơn/đôi, nhưng còn xa FOL đầy đủ: **thiếu negation, disjunction, nested function symbols, existential quantification**. Có thể mở rộng để tương đương FOL (existential graphs của Peirce, partitioned semantic networks của Hendrix 1975) nhưng như vậy mất lợi thế chính: tính đơn giản và trong suốt của inference. Designer vẫn đoán được query nào hiệu quả vì (a) dễ hình dung các bước inference và (b) ngôn ngữ query đôi khi quá đơn giản đến mức không đặt được câu khó. Khi expressive power quá hạn chế, nhiều hệ thống cung cấp **procedural attachment** (query/assertion về một relation gọi thủ tục chuyên dụng thay vì inference chung).

**Default values (nguồn: trang 381).** John có một chân dù là person và mọi person có hai chân: trong KB logic thuần đây là mâu thuẫn, nhưng trong semantic network, "mọi person có hai chân" chỉ có **default status** — một person được giả định có hai chân trừ khi bị phản bác bởi thông tin cụ thể hơn. Default semantics được **thực thi tự nhiên** bởi inheritance algorithm: nó đi từ object **lên** và **dừng ngay khi tìm được giá trị** ⇒ default bị **override** bởi giá trị cụ thể hơn. Cũng có thể override bằng cách tạo category `OneLeggedPersons` ⊂ `Persons` mà John thuộc về. Nếu muốn giữ ngữ nghĩa logic thuần, phải thêm exception: $\forall x\ x \in Persons \wedge x \neq John \Rightarrow Legs(x,2)$ — *đủ ngữ nghĩa* cho một network cố định nhưng **kém ngắn gọn** khi có nhiều exception, và **thất bại** với network sẽ được cập nhật thêm: ta thực sự muốn nói rằng bất kỳ person nào chưa biết mà có một chân cũng là exception.

**Description logics (nguồn: trang 382–384).** Cú pháp FOL được thiết kế để nói về *objects*; **description logics** được thiết kế để mô tả *định nghĩa và thuộc tính của categories*. DL phát triển từ semantic networks do áp lực hình thức hoá ngữ nghĩa của networks trong khi vẫn giữ taxonomic structure làm nguyên lý tổ chức. Hai task suy luận chính: **subsumption** (kiểm tra category này có là subset của category kia bằng cách so sánh định nghĩa) và **classification** (kiểm tra object có thuộc category không); một số hệ thống còn kiểm tra **consistency** của định nghĩa category (tiêu chí membership có thoả mãn logic không).

**CLASSIC** (Borgida et al., 1989) là DL tiêu biểu. Cú pháp (Figure 10.11, trang 383) — tái tạo:

```
Concept → Thing | ConceptName
         | And(Concept, ...)
         | All(RoleName, Concept)
         | AtLeast(Integer, RoleName)
         | AtMost(Integer, RoleName)
         | Fills(RoleName, IndividualName, ...)
         | SameAs(Path, Path)
         | OneOf(IndividualName, ...)
Path    → [RoleName, ...]
```

Ví dụ: `Bachelor ≡ And(Unmarried, Adult, Male)`, tương đương FOL $\forall x\ Bachelor(x) \Leftrightarrow Unmarried(x) \wedge Adult(x) \wedge Male(x)$. DL cho phép **thao tác logic trực tiếp trên predicates** thay vì phải tạo câu rồi nối bằng connectives. Ví dụ mô tả "men with at least three sons who are all unemployed and married to doctors and at most two daughters who are all professors in physics or math departments":

```
And(Man, AtLeast(3, Son), AtMost(2, Daughter),
    All(Son, And(Unemployed, Married, All(Spouse, Doctor))),
    All(Daughter, And(Professor, Fills(Department, Physics, Math))))
```

Lưu ý (footnote, trang 382): ngôn ngữ **không cho phép** phát biểu trực tiếp rằng concept này là subset của concept kia — đây là chủ trương có chủ ý: subsumption phải **suy ra được** từ các khía cạnh của mô tả; nếu không thì mô tả đang thiếu gì đó.

**Tractability (nguồn: trang 382–383).** Điểm quan trọng nhất của DL là nhấn mạnh **tính tractability của inference**: một problem instance được giải bằng cách mô tả nó rồi hỏi nó có bị subsumed bởi một trong vài "solution categories" không. Trong hệ FOL chuẩn, dự đoán thời gian giải thường bất khả; người dùng thường phải "engineer" representation để né các tập câu làm hệ chạy hàng tuần. DL thì bảo đảm subsumption-testing giải được trong thời gian **polynomial theo kích thước descriptions** (footnote: CLASSIC hiệu quả trên thực tế nhưng worst-case là **exponential**). Điều này chỉ có thể dẫn tới một trong hai hệ quả: **hoặc** bài toán khó không thể phát biểu, **hoặc** chúng cần description cỡ **mũ**; nhưng các kết quả tractability vẫn làm sáng tỏ loại construct nào gây khó và giúp hiểu hành vi của các representation khác nhau.

DL thường **không có negation và disjunction**: mỗi thứ buộc hệ FOL phải case analysis cỡ mũ để bảo đảm completeness; vì lý do đó chúng cũng bị loại khỏi Prolog. CLASSIC chỉ cho disjunction hạn chế trong `Fills` và `OneOf` (disjunction trên cá thể được liệt kê, **không** trên descriptions); với disjunctive descriptions, định nghĩa lồng nhau dễ dẫn tới số đường thay thế cỡ mũ để một category subsume category khác.

### 10.7 Reasoning with default information

**Open và closed worlds (nguồn: trang 383–384).** Bảng tin trong khoa CS: "The following courses will be offered: CS 101, CS 102, CS 106, EE 101." Có bao nhiêu course? Database trả lời **4**; FOL trả lời **"một số nào đó giữa 1 và vô cùng"** vì các assertion không phủ nhận course khác chưa được nêu, cũng không nói các course được nêu là khác nhau. Hai khác biệt: (1) database/người giả định thông tin là **đầy đủ** nên ground atom không được khẳng định là false — **closed-world assumption (CWA)**; (2) giả định các tên khác nhau chỉ các object khác nhau — **unique names assumption (UNA)** (đã gặp ở §10.3 với action names). Để nói chỉ bốn course khác nhau:

$$Course(d,n) \Leftrightarrow [d,n]=[CS,101] \vee [d,n]=[CS,102] \vee [d,n]=[CS,106] \vee [d,n]=[EE,101] \tag{10.3}$$

(10.3) là **completion** của (10.2). Completion nói chung chứa một định nghĩa — câu **if-and-only-if** — cho mỗi predicate, mỗi định nghĩa chứa một disjunct cho mỗi definite clause có predicate đó ở head.

**Thuật toán Clark completion (nguồn: trang 384)** — mã giả nguyên văn dạng 4 bước:

```
1. Gather up all the clauses with the same predicate name (P) and the same arity (n).
2. Translate each clause to Clark Normal Form:
     replace  P(t1,...,tn) ← Body            (ti are terms)
     with     P(v1,...,vn) ← ∃w1...wm [v1,...,vn] = [t1,...,tn] ∧ Body
   where vi are newly invented variables and wi are the variables that appear in the
   original clause. Use the same set of vi for every clause. This gives:
     P(v1,...,vn) ← B1
     ...
     P(v1,...,vn) ← Bk
3. Combine these together into one big disjunctive clause:
     P(v1,...,vn) ← B1 ∨ ... ∨ Bk
4. Form the completion by replacing the ← with an equivalence:
     P(v1,...,vn) ⇔ B1 ∨ ... ∨ Bk
```

**Ví dụ Clark completion (Figure 10.12, trang 384)** — tái tạo thành hai cột:

| Horn clauses gốc | Clark completion |
|---|---|
| `Course(CS,101)` | `Course(d,n) ⇔ [d,n]=[CS,101]` |
| `Course(CS,102)` | `∨ [d,n]=[CS,102]` |
| `Course(CS,106)` | `∨ [d,n]=[CS,106]` |
| `Course(EE,101)` | `∨ [d,n]=[EE,101]` |
| `Course(EE,i) ← Integer(i) ∧ 101 ≤ i ∧ i ≤ 130` | `∨ ∃i [d,n]=[EE,i] ∧ Integer(i) ∧ 101 ≤ i ∧ i ≤ 130` |
| `Course(CS,m+100) ← Course(CS,m) ∧ 100 ≤ m ∧ m < 200` | `∨ ∃m [d,n]=[CS,m+100] ∧ Course(CS,m) ∧ 100 ≤ m ∧ m < 200` |

Chương trình gốc nêu 4 course tường minh, và nói có một EE class cho mỗi integer 101–130, và với mỗi CS class series 100 (undergraduate) có class tương ứng series 200 (graduate). Completion nói **không có class nào khác**. Với UNA (và định nghĩa hiển nhiên của `Integer`) ta kết luận có **đúng 36 courses: 30 EE + 6 CS**.

CWA cho phép tìm **minimal model** của một relation (model của `Course` với ít phần tử nhất): (10.2) có minimal model 4 phần tử. Với Horn KB luôn có **unique minimal model**. Với UNA, điều này áp dụng cả cho quan hệ equality: mỗi term chỉ bằng chính nó — nghịch lý là minimal model lại **maximal** theo nghĩa có nhiều object nhất. Có thể sinh Clark completion rồi đưa cho theorem prover, nhưng thường hiệu quả hơn khi dùng cơ chế chuyên dụng như **Prolog**, vốn đã built-in CWA và UNA.

**Cảnh báo CWA (nguồn: trang 385).** Phải cẩn thận với loại suy luận: trong database điều tra dân số, CWA hợp lý cho dân số hiện tại của thành phố, nhưng **sai** nếu kết luận "sẽ không có em bé nào sinh ra trong tương lai" chỉ vì database không có entry với ngày sinh tương lai. CWA làm database *complete* (mọi atomic query trả lời được yes/no); khi thực sự **ignorant** về facts (như sinh trong tương lai) thì không được dùng CWA. Hệ KB tinh vi hơn có thể cho user chỉ định rule khi nào áp CWA.

**Negation as failure (nguồn: trang 385–386).** Horn clause đòi mọi literal trong body đều positive, nhưng muốn nói "You can go outside if it's not raining" mà không phải tạo predicate `NotRaining`. Thêm dạng phủ định tường minh dựa trên **negation as failure**: literal âm `not P` được "chứng minh" đúng khi chứng minh $P$ **thất bại**; đây là default reasoning gần CWA (giả định sai nếu không chứng minh được đúng). Dùng `not` để phân biệt với toán tử logic `¬`.

Chương trình Prolog ví dụ (10.4, trang 386):

```prolog
IDEdrive    ← Drive ∧ not SCSIdrive.
SCSIdrive   ← Drive ∧ not IDEdrive.
SCSIcontroller ← SCSIdrive.
Drive.
```

Rule 1: có hard drive và không phải SCSI ⇒ IDE. Rule 2: nếu không IDE ⇒ SCSI. Rule 3: SCSI drive ⇒ SCSI controller. Rule 4: quả thực có drive. Chương trình có **hai minimal models**: $M_1=\{Drive, IDEdrive\}$, $M_2=\{Drive,SCSIdrive,SCSIcontroller\}$ — nên minimal model **không** nắm được ngữ nghĩa dự định.

Chương trình $P \leftarrow not\ Q$ (10.5) có hai minimal models $\{P\}$ và $\{Q\}$ — theo FOL điều này hợp lý ($P \Leftarrow \neg Q$ tương đương $P \vee Q$) nhưng theo Prolog thì đáng lo: $Q$ không bao giờ xuất hiện bên trái mũi tên, sao nó lại là consequence?

**Stable model (nguồn: trang 386–387).** **Stable model** là minimal model trong đó **mọi atom đều có justification**: một rule có head là atom và mọi literal trong body đều thoả. Hình thức: $M$ là stable model của chương trình $H$ nếu $M$ là **unique minimal model** của **reduct** của $H$ đối với $M$. Reduct: (1) xoá khỏi $H$ mọi rule có literal `not A` trong body với $A \in M$; (2) xoá mọi negative literal trong các rule còn lại. Reduct là Horn clauses nên có unique minimal model. Reduct của $P \leftarrow not\ Q$ theo $\{P\}$ là $P$, minimal model $\{P\}$ ⇒ $\{P\}$ là stable model; reduct theo $\{Q\}$ là chương trình rỗng, minimal model $\{\}$ ⇒ $\{Q\}$ **không** là stable model vì $Q$ không có justification. Reduct của (10.4) theo $M_1$ gồm `IDEdrive ← Drive`, `SCSIcontroller ← SCSIdrive`, `Drive`, có minimal model $M_1$ ⇒ $M_1$ là stable model.

**Answer set programming (ASP)** là một loại logic programming với negation as failure, hoạt động bằng cách dịch chương trình về ground form rồi tìm stable models (còn gọi **answer sets**) bằng kỹ thuật **propositional model checking**. ASP là hậu duệ của cả Prolog lẫn các SAT prover nhanh như WALKSAT; đã áp dụng thành công cho planning, với ưu điểm linh hoạt (operators và constraints viết được như logic program, không bị buộc vào format hạn chế của formalism planning cụ thể) và nhược điểm giống mọi kỹ thuật propositional: nếu vũ trụ có rất nhiều object thì có thể chậm đi cỡ mũ (nguồn: trang 387).

**Circumscription (nguồn: trang 387–388).** Hai ví dụ trước cho thấy các quá trình suy luận tự nhiên vi phạm **monotonicity** (nếu $KB \models \alpha$ thì $KB \wedge \beta \models \alpha$). Ví dụ thường ngày: thấy xe đỗ bên đường, ta sẵn sàng tin nó có bốn bánh dù chỉ thấy ba (và không đặt câu hỏi ba bánh thấy được có thật hay chỉ là bìa carton); nếu có bằng chứng mới (chủ xe mang một bánh, xe bị kích) thì kết luận bị **rút lại**. Suy luận kiểu này gọi là **nonmonotonicity**; **nonmonotonic logics** được tạo với khái niệm truth và entailment sửa đổi.

**Circumscription** là phiên bản mạnh hơn, chính xác hơn của CWA: chỉ định các predicate được giả định "**as false as possible**" — sai với mọi object trừ những object đã biết là đúng. Ví dụ default "birds fly": đưa vào predicate `Abnormal_1(x)`:

$$Bird(x) \wedge \neg Abnormal(x) \Rightarrow Flies(x)$$

Nếu nói `Abnormal_1` được circumscribe, reasoner được phép giả định $\neg Abnormal_1(x)$ trừ khi biết `Abnormal_1(x)`; cho phép kết luận `Flies(Tweety)` từ `Bird(Tweety)`, nhưng kết luận mất khi `Abnormal_1(Tweety)` được khẳng định.

**Model preference logic.** Circumscription là ví dụ của **model preference logic**: câu được entail (với default status) nếu nó đúng trong **mọi preferred model** của KB (thay vì "mọi model" như logic cổ điển). Với circumscription, model $A$ preferred hơn $B$ nếu $A$ có **ít abnormal objects hơn**. (Footnote: với CWA, model preferred là model có ít true atom hơn — tức minimal model; có liên hệ tự nhiên giữa CWA và definite clause KB vì fixed point của forward chaining là unique minimal model, xem trang 219.)

**Nixon diamond (nguồn: trang 388–389).** Ví dụ chuẩn của multiple inheritance có vấn đề: Nixon vừa là **Quaker** (nên theo default là pacifist) vừa là **Republican** (nên theo default không pacifist):

$$Republican(Nixon) \wedge Quaker(Nixon)$$
$$Republican(x) \wedge \neg Abnormal_2(x) \Rightarrow \neg Pacifist(x)$$
$$Quaker(x) \wedge \neg Abnormal_3(x) \Rightarrow Pacifist(x)$$

Nếu circumscribe `Abnormal_2` và `Abnormal_3`, có **hai preferred models**: một trong đó $Abnormal_2(Nixon)$ và $Pacifist(Nixon)$, một trong đó $Abnormal_3(Nixon)$ và $\neg Pacifist(Nixon)$ ⇒ reasoner **agnostic** đúng mực về việc Nixon có pacifist không. Nếu muốn nói religious beliefs **ưu tiên hơn** political beliefs, dùng **prioritized circumscription** để ưu tiên model minimize `Abnormal_3`.

**Default logic (nguồn: trang 389).** **Default rule**: $Bird(x) : Flies(x) / Flies(x)$ — nghĩa: nếu `Bird(x)` đúng, và nếu `Flies(x)` **nhất quán** với KB, thì `Flies(x)` có thể được kết luận theo default. Dạng tổng quát $P : J_1,\ldots,J_n / C$, trong đó $P$ là **prerequisite**, $C$ là **conclusion**, $J_i$ là **justifications** — nếu bất kỳ justification nào chứng minh được là sai thì không được rút ra $C$; mọi biến xuất hiện trong $J_i$ hoặc $C$ phải xuất hiện trong $P$. Nixon diamond trong default logic: một fact và hai default rule:

$$Republican(Nixon) \wedge Quaker(Nixon)$$
$$Republican(x) : \neg Pacifist(x) / \neg Pacifist(x)$$
$$Quaker(x) : Pacifist(x) / Pacifist(x)$$

**Extension** của một default theory là **tập hệ quả cực đại** của lý thuyết: $S$ gồm các fact gốc và các kết luận từ default rule, sao cho không rút thêm được kết luận nào từ $S$ và justification của mọi default conclusion trong $S$ đều nhất quán với $S$. Nixon diamond có **hai extension**: một với ông là pacifist, một với ông không. Có các scheme **prioritized** cho phép một số default rule được ưu tiên hơn rule khác, giải quyết một số nhập nhằng.

**Câu hỏi còn mở (nguồn: trang 389–390).** Từ 1980 khi nonmonotonic logics được đề xuất, đã có nhiều tiến bộ toán học; từ cuối 1990s các hệ dựa trên logic programming cho thấy triển vọng làm công cụ biểu diễn tri thức. Nhưng vẫn còn: nếu "Cars have four wheels" là **sai**, thì đưa nó vào KB nghĩa là gì? Bộ default rule tốt là gì? Nếu không quyết định được từng rule có thuộc KB không thì có vấn đề **nonmodularity** nghiêm trọng. Cuối cùng: **làm sao dùng belief có default status để ra quyết định?** — có lẽ là vấn đề khó nhất, vì quyết định thường gồm tradeoff nên phải so sánh *độ mạnh* của belief về kết quả các action. Khi cùng loại quyết định được lặp lại, có thể diễn giải default rule như phát biểu **"threshold probability"**: "My brakes are always OK" thực ra nghĩa "xác suất phanh tốt, với thông tin không có gì khác, đủ cao để quyết định tối ưu là lái xe mà không kiểm tra"; khi **bối cảnh quyết định đổi** (lái xe tải nặng xuống dốc) thì default đột nhiên không thích hợp dù không có bằng chứng mới nào. Điều này dẫn một số nhà nghiên cứu tới việc nhúng default reasoning vào probability theory.

### 10.8 Truth maintenance systems

**Belief revision (nguồn: trang 390).** Nhiều inference của hệ KB chỉ có default status; một số sẽ sai và phải **rút lại** khi có thông tin mới — **belief revision**. (Footnote: belief revision thường được đối lập với belief **update**, xảy ra khi KB được sửa để phản ánh *thay đổi của thế giới* thay vì thông tin mới về một thế giới cố định; belief update kết hợp belief revision với suy luận về thời gian và thay đổi, và liên quan tới quá trình filtering ở Chapter 15.)

Giả sử KB chứa $P$ (có thể là default conclusion do forward chaining, có thể là assertion sai) và ta muốn `TELL(KB, ¬P)`. Để tránh mâu thuẫn phải `RETRACT(KB, P)` trước. Vấn đề nảy sinh nếu đã có câu khác được suy ra từ $P$ và được assert vào KB: $P \Rightarrow Q$ có thể đã được dùng để thêm $Q$. Cách "hiển nhiên" — rút mọi câu suy ra từ $P$ — **thất bại** vì các câu đó có thể có justification khác: nếu $R$ và $R \Rightarrow Q$ cũng có trong KB thì $Q$ không cần bị xoá. **Truth maintenance systems (TMS)** được thiết kế đúng cho các phức tạp này.

**Cách đơn giản: numbering (nguồn: trang 390–391).** Đánh số các câu theo thứ tự được tell vào KB từ $P_1$ tới $P_n$; khi `RETRACT(KB, P_i)`, hệ revert về trạng thái ngay trước khi $P_i$ được thêm, do đó xoá cả $P_i$ và mọi inference từ $P_i$; sau đó thêm lại $P_{i+1}\ldots P_n$. Đơn giản và bảo đảm KB nhất quán, nhưng rút $P_i$ đòi rút và reassert $n-i$ câu cùng undo/redo mọi inference từ chúng ⇒ **không thực tế** với hệ có nhiều fact được thêm (như database thương mại lớn).

**JTMS (nguồn: trang 391).** **Justification-based TMS**: mỗi câu trong KB được annotate với **justification** — tập câu mà từ đó nó được suy ra. Ví dụ nếu KB đã có $P \Rightarrow Q$ thì `TELL(P)` làm $Q$ được thêm với justification $\{P, P \Rightarrow Q\}$; một câu có thể có **bất kỳ số** justification. Khi `RETRACT(P)`, JTMS xoá đúng những câu mà $P$ là member của **mọi** justification: $Q$ với justification duy nhất $\{P, P \Rightarrow Q\}$ bị xoá; nếu có thêm $\{P, P \vee R \Rightarrow Q\}$ thì **vẫn** bị xoá; nhưng nếu cũng có $\{R, P \vee R \Rightarrow Q\}$ thì $Q$ **được giữ**. Nhờ vậy thời gian rút $P$ chỉ phụ thuộc số câu suy ra **từ** $P$, không phụ thuộc số câu khác được thêm từ khi $P$ vào KB.

JTMS giả định câu đã từng được xét sẽ được xét lại, nên thay vì xoá hẳn khi mất mọi justification, nó chỉ **đánh dấu** câu là *out of KB*; nếu assertion sau đó phục hồi một justification thì đánh dấu *in* trở lại. Nhờ vậy JTMS giữ mọi inference chain và không phải rederive khi justification hợp lệ lại.

**Dùng TMS cho nhiều giả thuyết (nguồn: trang 391).** Romanian Olympic Committee chọn địa điểm cho swimming, athletics, equestrian tại 2048 Games ở Romania: giả thuyết 1 gồm `Site(Swimming,Pitesti)`, `Site(Athletics,Bucharest)`, `Site(Equestrian,Arad)`; phải suy luận nhiều về hệ quả logistics. Muốn xét `Site(Athletics,Sibiu)` thay thế, TMS tránh làm lại từ đầu: chỉ `RETRACT(Site(Athletics,Bucharest))` và assert `Site(Athletics,Sibiu)`, TMS lo các revision cần thiết; inference chain sinh từ lựa chọn Bucharest được **tái dùng** cho Sibiu khi kết luận giống nhau.

**ATMS (nguồn: trang 391).** **Assumption-based TMS** làm việc chuyển ngữ cảnh giữa các thế giới giả thuyết đặc biệt hiệu quả. JTMS (nhờ justification) chuyển trạng thái nhanh bằng vài retract/assert nhưng **tại mỗi thời điểm chỉ biểu diễn một trạng thái**. ATMS biểu diễn **tất cả** trạng thái từng được xét **đồng thời**: thay vì nhãn in/out, với mỗi câu ATMS theo dõi **những assumption nào sẽ làm câu đó đúng**; mỗi câu có **label** là một *tập các assumption sets*, và câu đúng trong đúng những trường hợp mọi assumption của một trong các tập đó đúng.

**Explanations (nguồn: trang 391–392).** TMS cũng cung cấp cơ chế tạo **explanation**: explanation của câu $P$ là tập câu $E$ sao cho $E$ entails $P$; nếu các câu trong $E$ đã biết đúng thì $E$ là cơ sở đủ để chứng minh $P$ phải đúng. Explanation có thể chứa **assumptions** — câu không biết đúng nhưng nếu đúng thì đủ chứng minh $P$ (ví dụ không đủ thông tin để chứng minh xe không nổ máy, nhưng explanation hợp lý gồm giả định ắc-quy hết). Thường ta thích explanation **minimal** (không có proper subset nào cũng là explanation). ATMS sinh explanation cho bài "car won't start" bằng cách đưa assumption (như "gas in car", "battery dead") theo thứ tự bất kỳ, kể cả assumption mâu thuẫn nhau, rồi đọc label của câu "car won't start" để lấy các tập assumption justify nó.

**Độ phức tạp (nguồn: trang 392).** Thuật toán TMS khá phức tạp và không được trình bày trong sách. Độ phức tạp của bài toán truth maintenance **ít nhất bằng propositional inference — tức NP-hard**; nên đừng mong TMS là panacea. Dùng cẩn thận thì TMS tăng đáng kể khả năng xử lý môi trường và giả thuyết phức tạp của hệ logic.

### 10.9 Summary (nguồn: trang 391–392)

Chương chi tiết nhất từ đầu sách; các điểm chính (nguyên văn rút gọn):
- Large-scale knowledge representation đòi hỏi một **general-purpose ontology** để tổ chức và nối các miền tri thức chuyên biệt.
- Ontology tổng quát cần phủ nhiều loại tri thức và **về nguyên tắc** xử lý được mọi miền.
- Sách trình bày một **upper ontology** dựa trên categories và event calculus, bao gồm structured objects, time and space, change, processes, substances, beliefs.
- Actions, events, time biểu diễn được trong situation calculus hoặc trong representation diễn đạt mạnh hơn như event calculus và fluent calculus; các representation này cho phép agent **xây kế hoạch bằng logical inference**.
- Mental states của agent biểu diễn được bằng **strings** denote beliefs.
- Phân tích chi tiết miền Internet shopping, dùng general ontology và cho thấy domain knowledge được shopping agent dùng thế nào.
- Special-purpose representation systems như semantic networks và description logics giúp tổ chức hierarchy of categories; **inheritance** là dạng inference quan trọng, cho phép suy ra thuộc tính của object từ category membership.
- **Closed-world assumption**, như được cài trong logic programs, là cách đơn giản tránh phải nêu nhiều thông tin âm; tốt nhất nên hiểu nó là một **default** có thể bị override.
- **Nonmonotonic logics** (circumscription, default logic) nhằm nắm bắt default reasoning nói chung; **answer set programming** tăng tốc nonmonotonic inference giống như WALKSAT tăng tốc propositional inference.
- **Truth maintenance systems** xử lý cập nhật và revision tri thức hiệu quả.

## Số liệu & dữ kiện (Numbers & facts)

| Dữ kiện | Giá trị | Trang PDF |
|---|---|---|
| Số action mua hàng nếu mỗi ISBN 10 chữ số có một action | 10 tỷ ($10^{10}$) | 405 |
| Độ dài ISBN trong ví dụ mua sách | 10 chữ số (ví dụ 0137903952) | 405 |
| Số kế hoạch 4 bước khi mỗi bước có $10^{10}$ action | $10^{40}$ (OCR "lo4'" — đọc là $10^{40}$) | 405 |
| Thời gian tìm kế hoạch tốt nhất giao $n$ gói (worst case) | $O(n!)$; chia $k$ phần bằng nhau: $O((n/k)! \times k)$ | 405 |
| Nhiệt độ nóng chảy của bơ (ví dụ trong sách) | Centigrade(30) | 357 |
| Đường kính bóng rổ trong ví dụ | Inches(9.5) | 356 |
| Giá niêm yết bóng rổ trong ví dụ | $(19) | 356 |
| Zero point của time scale | nửa đêm GMT 1/1/1900 | 367 |
| `Time(Start(AD2001))` | Seconds(3187324800) | 367 |
| `Time(End(AD2001))` | Seconds(3218860800) | 367 |
| `Duration(AD2001)` | Seconds(31536000) | 367 |
| `Date(0,20,21,24,1,1995)` | Seconds(3000000000) | 368 |
| Dân số USA năm 1999 (ví dụ state fluent) | 271,000,000 | 369 |
| Giá trị `Duration(Period(WorldWarII))` | > Years(5) | 364 |
| Khoảng thế kỷ chứa WWII | TwentiethCentury | 364 |
| Số course trong ví dụ Clark completion | 36 (= 30 EE + 6 CS) | 385 |
| Range EE courses trong ví dụ | 101–130 (30 course) | 384 |
| Range CS courses undergraduate/graduate | 100-series và 200-series, $100 \le m < 200$ | 384 |
| Số course được liệt kê tường minh | 4 (CS101, CS102, CS106, EE101) | 383 |
| Số category trong ontology mua sắm "đủ dùng" | khoảng 1,000 categories | 377 |
| CYC upper ontology | 6,000 concept, 60,000 fact | 393 |
| Open Mind Initiative | >7,000 người dùng Internet, >400,000 fact | 393 |
| IEEE subcommittee cho chuẩn upper ontology | P1600.1 (Standard Upper Ontology Working Group) | 393 |
| Offer A (so sánh) | 2.4 GHz, 512 MB, 80 GB, DVD, CDRW, $1695 | 378 |
| Offer B (so sánh) | 2.0 GHz, 1 GB, 120 GB, DVD, CDRW, $1800 | 378 |
| Offer C (so sánh) | 2.2 GHz, 512 MB, 80 GB, DVD, CDRW, $1800 | 378 |
| Laptop trong ví dụ wrapper | 14", ColorLCD, 512 MB, 2.4 GHz, giá trong text $1449.00 | 377 |
| Số nguyên tắc "every arc" trong Figure 10.1 | mỗi cung = specialization (không có con số) | 350 |
| Độ phức tạp truth maintenance | ít nhất NP-hard (≥ propositional inference) | 392 |
| Độ phức tạp subsumption trong CLASSIC | polynomial theo kích thước description; worst case exponential | 382 |
| Năm Peirce đề xuất existential graphs | 1909 | 379 |
| Năm CLASSIC | Borgida et al., 1989 | 382 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

**Ghi chú về ví dụ "mua sữa và chuối" trong brief.** Brief nhắc tới "bảng STRIPS cho bài toán mua sữa và chuối". **Ví dụ đó không có trong 2nd edition**: raw `10_knowledge_representation.md` và `11_planning.md` không chứa bài toán mua sữa/chuối; ví dụ mua hàng duy nhất là **Internet shopping world** (§10.5) và các ví dụ STRIPS là air cargo, spare tire, blocks world (§11.1). Do đó không có bảng nào bị bỏ sót — nhưng cũng **không được bịa** bảng đó (theo quy ước "không bịa").

1. **FOL không đủ cho thế giới thực.** Hầu hết generalization có ngoại lệ; "tomatoes are red" chỉ đúng ở một mức. Ngoại lệ hoãn tới §10.6, bất định tới Chapter 13 (trang 350).
2. **Category ≠ member.** Phải phân biệt thuộc tính của *member* (single-boxed link) và của *category as a whole* (double-boxed link); nhầm lẫn này gây mâu thuẫn (trang 379, footnote về McDermott 1976).
3. **`IsA` mơ hồ.** Dùng `IsA` cho cả subset và membership theo thói quen tiếng Anh ("a cat is a mammal" / "Fifi is a cat") là nguồn lỗi phổ biến (trang 379 footnote; Exercise 10.25).
4. **`$(1)` không phải tờ đô-la.** Có thể có hai tờ nhưng chỉ một object `$(1)`; `Inches(0)` = `Centimeters(0)` nhưng khác `Seconds(0)` (trang 356).
5. **`BunchOf({x}) = x`; `BunchOf(Apples)` ≠ `Apples`.** Phân biệt composite object với category/set (trang 354).
6. **`PoundOfButter` không phải substance**: cắt đôi một pound bơ không được hai pound bơ (trang 357). Ngược lại `UnsaltedButter` là substance.
7. **Effect axioms không đủ** — cần frame axioms/successor-state axioms; nếu không, `Grab` không chứng minh được (trang 360).
8. **Representational ≠ inferential frame problem.** Successor-state axioms giải cái trước ($O(AE)$ kích thước) **nhưng không** giải cái sau ($O(AEt)$ công suy luận); giải phải dùng indexing + delta representation ⇒ $O(Et)$ (trang 361–364).
9. **Ramification problem** vẫn còn sau successor-state axioms (vàng đi theo agent); giải bằng axiom tổng quát hơn cho `At` (trang 362).
10. **Qualification problem không có lời giải đầy đủ** (trang 361).
11. **Unique names/action axioms là điều kiện cần** để chứng minh kế hoạch; FOL mặc định cho phép hằng khác nhau chỉ cùng object (trang 362–363).
12. **`Go([1,1],[1,2])` không phải event** mà là *category of events*; kế hoạch ba bước có hai event khác nhau cùng category (trang 366).
13. **Đừng nhầm `President(USA) = George Washington` với logical identity**: "=" trong $T(...)$ phải là function symbol; logical identity không đổi theo thời gian (trang 370).
14. **Semantic networks không có negation, disjunction, nested function symbols, existential quantification**; mở rộng để đủ FOL thì mất lợi thế đơn giản (trang 381–382).
15. **Multiple inheritance** có thể cho hai giá trị xung đột; bị cấm trong một số OOP language (Java) (trang 380).
16. **Description logic tractability là con dao hai lưỡi**: hoặc không phát biểu được bài toán khó, hoặc description cỡ mũ (trang 382); CLASSIC worst case exponential (trang 382 footnote).
17. **CWA không dùng được khi thực sự ignorant** (ví dụ em bé sinh trong tương lai) (trang 385).
18. **Minimal model không phải lúc nào cũng là ngữ nghĩa dự định**: chương trình (10.4) có hai minimal models; (10.5) có $\{P\}$ và $\{Q\}$ nhưng chỉ $\{P\}$ là stable model (trang 386).
19. **`not` (negation as failure) khác `¬` (logical negation)** (trang 386).
20. **Default reasoning phi monotonic**: thêm thông tin có thể làm mất kết luận cũ (trang 387–388). Circumscription để lại **agnostic** ở Nixon diamond trừ khi dùng prioritized circumscription (trang 388–389).
21. **Câu hỏi mở của default reasoning**: nghĩa của default sai; bộ default rule tốt; nonmodularity; dùng default belief để ra quyết định (trang 389–390).
22. **TMS không phải panacea**: NP-hard (trang 392).
23. **OCR/lỗi trích xuất đã sửa (theo ngữ cảnh)** — bảng dưới.

### OCR đã sửa (theo ngữ cảnh, ghi rõ để truy vết)

| Vị trí (trang PDF) | Chuỗi OCR | Đọc đúng |
|---|---|---|
| 349 | "REPIESENTATION", "useJirst-order" | REPRESENTATION, use first-order |
| 350 | "ulpper ontology", "e:rceptions" | upper ontology, exceptions |
| 352 | "There are two chalices for representing categories" | "two **choices**" |
| 352 | "BasketbalE(b)" | `Basketball(b)` |
| 352 | "A category as a whale has some properties" | "A category **as a whole** has some properties" |
| 353 | "EXHAUSTIVE oECoMPoslTloN", "Partpartation/Partatzon" | EXHAUSTIVE DECOMPOSITION, PartPartition/Partition |
| 353 | "BzinchOf", "BunchOf is" | `BunchOf`, `BunchOf(s)` |
| 358 | "callculus" | calculus |
| 360 | "Unl'ortunately" | Unfortunately |
| 361 | "~~~~~SF~J~~~$AL" | REPRESENTATIONAL |
| 363 | "PosEflect/NegEflect/PosEJg'ect" | `PosEffect` / `NegEffect` |
| 364 | công thức event calculus bị mất sau "Formally, the axiom is:" | `[KHÔNG RÕ: công thức bị mất trong OCR; nội dung diễn giải: f đúng tại t2 nếu ∃t1<t2 Happens(e,t1) ∧ Initiates(e,f,t1) ∧ ¬Clipped(f,t1,t2)]` |
| 365 | "SubEuent/SubEvent" | `SubEvent` |
| 368 | "Tzme", "Date(O,20,21,24,1,1995)" | `Time`, `Date(0,20,21,24,1,1995)` |
| 372 | "Belzeves", "knocvs" | `Believes`, knows |
| 374 | "bro~~wser", "resourc~e" | browser, resource |
| 376 | "Narne/AdusicRecordings/DesktopCompute;~.~" | `Name`, `MusicRecordings`, `DesktopComputers` |
| 377 | "ScreenSixe/ofler/o#er" | `ScreenSize`/`offer` |
| 377 | text page "$1449.00" nhưng axiom `Price(offer,$(449))` | `[KHÔNG RÕ: OCR mất chữ số "1"; theo text trang, giá là $1449.00]` |
| 378 | "Sect:ion", "domaun-specific" | Section, domain-specific |
| 380 | "SzsterOf/HasSister" | `SisterOf`/`HasSister` |
| 384 | "COMPLETION ... {the completion11" | "the completion" |
| 386 | "IDEdrive t Drive A not SCSIdrive" | `IDEdrive ← Drive ∧ not SCSIdrive` |
| 386 | "hfi = {Drive, IDEdrive)", "h&" | $M_1$, $M_2$ |
| 388 | "Pacifist/Pacifist" biến thể | `Pacifist` |
| 390 | "ATMS/JTMS" ổn | — |

## Nguồn gốc (Provenance)

- Nguồn chính: `raw/book/chapters/10_knowledge_representation.md` — trích xuất thô từ AIMA 2nd edition, **trang PDF 349–403 = trang sách 320–374** (mỗi khối `## [trang N]` là một trang PDF; trang sách = N − 29).
- Cấu trúc chương: 10.1–10.9 + Bibliographical and Historical Notes + Exercises 10.1–10.25.
- Hình/bảng được tái tạo từ mô tả văn bản trong raw: Figure 10.1 (upper ontology), Figure 10.2 (situation calculus), Figure 10.3 (generalized events), Figure 10.4 (complex events), Figure 10.5 (interval predicates), Figure 10.6 (President(USA)), Figure 10.7 (Web page vs HTML), Figure 10.8 (product taxonomy + names), Figure 10.9 (semantic network), Figure 10.10 (reified event), Figure 10.11 (CLASSIC syntax), Figure 10.12 (Clark completion).
- Mọi trích dẫn số liệu trong mục "Số liệu & dữ kiện" đều kèm trang PDF tương ứng.
- Các tên riêng/lịch sử trong chương (Peirce 1909, Wittgenstein 1953, Quine 1953, Borgida et al. 1989, McDermott 1976, Hendrix 1975, Lenat/CYC, Berners-Lee et al. 2001, McCarthy 1963, Kowalski & Sergot 1986, Reiter 1991, Allen 1983/1984, Doyle 1979, de Kleer 1986, Gelfond & Lifschitz 1988, Clark 1978) đến từ mục Bibliographical and Historical Notes, trang 392–398.

## Chủ đề liên quan (Related)

- `topics/11_planning.md` — planning dùng trực tiếp STRIPS/thế giới kín và là ứng dụng của situation calculus.
- `topics/07_logical_agents.md` — propositional logic, entailment, forward/backward chaining, WALKSAT (nền của CWA/ASP).
- `topics/08_first_order_logic.md` — cú pháp/ngữ nghĩa FOL, quantification, equality dùng suốt chương này.
- `topics/09_inference_fol.md` — unification, resolution, Horn clauses, Prolog (nền của Clark completion/negation as failure).
- `topics/13_uncertainty.md` — Chapter 13, nơi thông tin bất định được xử lý thay vì default.
- `topics/12_planning_real_world.md` — Chapter 12: planning dưới partial observability/stochastic, dùng runtime variables và syntactic theory of knowledge từ §10.4.
- `topics/23_probabilistic_language_processing.md` — tham chiếu cho thất bại của việc đặt tên category (§10.5 cần full NLU; information extraction §23.3).
- `topics/16_making_simple_decisions.md` — §16.4 preferences nhiều attribute (so sánh offer).
- `skill_set/build-ontology-knowledge-base/SKILL.md` — skill vận dụng ontology/category/DL/default logic của chương này.
