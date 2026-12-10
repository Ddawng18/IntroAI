---
name: build-ontology-knowledge-base
description: Design an ontology (categories, objects, substances, events, measures, beliefs) and encode it as a semantic network, a description-logic definition set, or a default-logic/circumscription theory, then check the result for consistency. Use when a task needs a reusable conceptual vocabulary plus inheritance/default reasoning over a domain, rather than a sequence of actions.
---

# build-ontology-knowledge-base

# Mục tiêu (Objective)

Xây một **knowledge base có ontology** đúng theo AIMA Chapter 10, gồm bốn việc:

1. **Thiết kế ontology**: categories + taxonomy, objects/individuals, substances vs count nouns, measures, events/processes với thời gian, và (nếu cần) mental objects/beliefs.
2. **Chọn representation** và biện minh: first-order logic có reification, **semantic network** (inheritance + default override), **description logic** (subsumption/classification, tractable), hoặc **nonmonotonic logic** (circumscription, default logic).
3. **Mã hoá**: viết ra taxonomy, định nghĩa category, axioms, default rules — dạng bảng/cây cho taxonomy và dạng câu FOL/DL cho định nghĩa.
4. **Kiểm tra tính nhất quán**: disjointness vs membership, exhaustiveness của partition, chu trình `PartOf`, định nghĩa DL không thoả mãn được, xung đột default/override, phạm vi CWA, unique names — và nêu rõ chỗ nào ontology **không** quyết định được (agnostic).

# Khi nào dùng / khi nào KHÔNG dùng (When to use / not use)

**Dùng khi**:
- Cần **từ vựng khái niệm dùng lại được** cho một miền (sản phẩm, sinh vật, quy trình nghiệp vụ, thiết bị), không chỉ một lần suy luận.
- Câu trả lời cần **inheritance**: "mọi X là Y", "X có thuộc tính Z", "loại X này là loại con của Y".
- Cần **default reasoning** có ngoại lệ ("chim bay", "người có hai chân", "xe có bốn bánh") và cần biết khi nào default bị **override**.
- Cần **phân loại / subsumption**: kiểm tra category này có nằm trong category kia, object này thuộc category nào.
- Cần mô hình hoá **sự kiện, thời gian, quá trình** (event/process/sub-event), hoặc **trạng thái tinh thần** (biết, tin) của agent.

**KHÔNG dùng khi**:
- Bài toán chỉ là **chuỗi hành động để đạt goal** trong môi trường xác định ⇒ dùng `build-classical-planner` (Chapter 11).
- Trọng tâm là **bất định định lượng** ⇒ probability/Bayesian (Chapter 13 trở đi); default logic **không** thay thế được xác suất khi cần so sánh độ mạnh của belief (xem "Ngoại lệ" 21 trong topic 10).
- Cần **negation và disjunction phức tạp** trên descriptions: description logic thường **không có** negation/disjunction; ép vào DL sẽ mất khả năng diễn đạt hoặc phải dùng description cỡ mũ.
- Miền **quá lớn/chưa xác định** tới mức không thể chốt scope: ontology sẽ phình vô hạn (bài học "không thể liệt kê hết category mua sắm", trang PDF 377).
- Chỉ cần một **bảng dữ liệu phẳng** với query SQL — CWA của database đã đủ, không cần ontology.

# Đầu vào cần có (Required inputs)

| # | Đầu vào | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | **Scope** miền + danh sách **câu hỏi năng lực** (competency questions) mà KB phải trả lời | có | Đây là tiêu chí nghiệm thu thực chất |
| 2 | Danh sách **category** dự kiến và quan hệ cha–con | có | Sẽ thành taxonomy |
| 3 | Danh sách **individual** (object cụ thể) đã biết | có | Nếu chưa có, ghi rõ |
| 4 | **Thuộc tính** của từng category: cái nào **intrinsic**, cái nào **extrinsic** | có | Quyết định substance vs count noun |
| 5 | **Sự kiện/hành động/quá trình** cùng mốc thời gian | nếu miền có thay đổi | Quyết định dùng situation calculus hay event calculus |
| 6 | **Default + ngoại lệ** đã biết | nếu cần default reasoning | Bắt buộc nếu có "thường/đa số/trừ khi" |
| 7 | **Đơn vị đo** và quy đổi (nếu có measures) | nếu có số liệu | units function |
| 8 | **Beliefs/knowledge** của agent (nếu cần) | tuỳ chọn | Strings + `Den`/`Name`/`Concat` |
| 9 | Ràng buộc **tractability** (thời gian trả lời chấp nhận được, kích thước KB) | có | Quyết định FOL vs DL vs network |

# Quy trình từng bước (Step-by-step procedure)

1. **Chốt scope và competency questions.** Viết 5–20 câu hỏi KB phải trả lời (ví dụ: "pin này dùng được cho laptop này không?", "Nixon có phải pacifist không?", "chuỗi link này có đưa tới offer không?"). Không có danh sách này thì không thể kiểm tra tính đúng của ontology.
2. **Chọn khung upper ontology.** Đi theo các nhánh của Figure 10.1: `AbstractObjects`/`RepresentationalObjects` (Sets, Numbers) tách khỏi `PhysicalObjects`; `PhysicalObjects` chia `Processes` và `Things`; `Things` gồm `Categories`, `Sentences`, `Measurements`, `Moments`, `Animals`, `Agents`, `Solid/Liquid/Gas`… Mọi category của miền phải **treo** được vào một nhánh nào đó — nếu không treo được thì scope chưa chốt.
3. **Dựng taxonomy.** Viết chuỗi $Subset$ và kiểm tra **mỗi cung là "is a specialization of"** (không trộn với membership). Ví dụ đúng: $Basketballs \subset Balls$, $LaptopComputers \subset Computers \subset Electronics \subset Products$. Số category "đủ dùng" có thể rất nhỏ — với miền mua sắm, khoảng **1.000** category đã là công cụ hữu ích (trang PDF 377).
4. **Quyết định reify hay dùng predicate.** Hoặc $Basketball(b)$ (predicate), hoặc reify category thành object và nói $Member(b, Basketballs)$, $Subset(Basketballs, Balls)$. Reify khi cần nói **về** category (ví dụ $Dogs \in DomesticatedSpecies$, hoặc cần `Name(string, category)`).
5. **Phân loại thuộc tính: intrinsic vs extrinsic.** Nếu định nghĩa category chỉ gồm thuộc tính **được giữ khi chia nhỏ** (density, boiling point, flavor, color, ownership) ⇒ đó là **substance / mass noun** (`Butter`, `Water`). Nếu chứa bất kỳ thuộc tính **mất khi chia nhỏ** (weight, length, shape, function) ⇒ **count noun** (`PoundOfButter`, `Biped`). Kiểm tra cạm bẫy: `PoundOfButter` **không** phải substance vì cắt đôi một pound bơ không được hai pound bơ.
6. **Xử lý natural kinds.** Với category không có định nghĩa chặt (tomato, game, chair), **không** cố viết điều kiện cần và đủ. Thay vào đó tách hai tầng: $Typical(c) \subset c$ và đặt mọi tri thức điển hình lên $Typical(c)$:
   $x \in Typical(Tomatoes) \Rightarrow Red(x) \wedge Round(x)$.
   Nêu rõ đây là hệ quả của **partially observable** environment (trang PDF 355).
7. **Mô hình hoá measures.** Dùng **units function** + number: $Length(L1) = Inches(1.5) = Centimeters(3.81)$; quy đổi bằng $Centimeters(2.54 \times d) = Inches(d)$. Với measure **không có scale số** (difficulty, beauty), chỉ mô hình hoá **thứ tự** bằng $>$ và các quan hệ monotonic — không bịa giá trị số. Kiểm tra hai cạm bẫy: `$(1)` **không** phải tờ đô-la; `Inches(0)` = `Centimeters(0)` nhưng khác `Seconds(0)`.
8. **Mô hình hoá thành phần (part–whole).** Dùng `PartOf` (transitive + reflexive) cho object; dùng **`BunchOf`** cho composite object **không có cấu trúc** (không gán weight cho *set*!). Nếu cần "exactly two legs" thì nhớ FOL rất vụng — cân nhắc DL với `AtLeast`/`AtMost`. Với part-of hierarchies cần thiết, định nghĩa thêm `PartPartition` tương tự `Partition`.
9. **Mô hình hoá sự kiện và thời gian.** Quyết định:
   - **Situation calculus** nếu một agent, action tức thời, rời rạc: `S0`, $Result(a,s)$, fluents (situation là argument cuối), possibility axioms + effect axioms + **successor-state axioms** (giải representational frame problem), unique names/unique action axioms.
   - **Event calculus** nếu action có thời lượng/chồng lấp: $Initiates(e,f,t)$, $Terminates(e,f,t)$, $Happens(e,t)$, $Clipped(f,t_1,t_2)$; nói được `Happens(TurnOff(LightSwitch1), 1:00)`.
   - **Generalized events** nếu cần thống nhất: mọi thứ là space-time chunk; `SubEvent` (transitive, reflexive, là special case của `PartOf`), `Period(e)`, `In`, `Location(e)`.
   - Nhớ: `Go([1,1],[1,2])` **không phải** một event mà là **category of events** — dùng $E(c,i) \Leftrightarrow \exists e\ e \in c \wedge SubEvent(e,i)$.
10. **Phân biệt discrete event vs process (liquid event).** Nếu mọi subinterval vẫn thuộc category (ví dụ `Flying(Shankar)`), đó là **process/liquid event**; dùng $T(c,i)$ khi event xảy ra **đúng** trên interval $i$. Trạng thái không đổi liên tục là **state**: $T(In(Shankar,NewYork), Today)$. Có thể ghép bằng $e_1 \circ e_2$ (Both), và phân biệt **OneOf** (một trong hai suốt interval) với **Either** (luân phiên).
11. **Mô hình hoá beliefs (nếu cần).** Reify proposition thành **string**: `"Flies(Clark)"`. Vì vậy $Clark = Superman$ nhưng `"Clark" ≠ "Superman"` (**unique string axiom**) — đó là cách đạt **referential opacity** trong ngôn ngữ transparent. Dùng `Den`/`Name` để nối string với object; dùng `Concat` cho Modus Ponens: $Believes(a,p) \wedge Believes(a,Concat(p,"\Rightarrow",q)) \Rightarrow Believes(a,q)$. Ghi rõ giới hạn **logical omniscience** và cân nhắc có cần knowledge preconditions/effects + runtime variables hay không.
12. **Chọn representation cuối cùng** theo bảng:

    | Cần gì | Chọn | Cái mất (trang PDF) |
    |---|---|---|
    | Inheritance nhanh, default override "tự nhiên", dễ hình dung | **Semantic network** | Chỉ binary relations; thiếu negation, disjunction, nested function, ∃; phải reify event/proposition (379–382) |
    | Subsumption/classification **tractable**, định nghĩa category hình thức | **Description logic** (CLASSIC: `And`, `All`, `AtLeast`, `AtMost`, `Fills`, `SameAs`, `OneOf`) | Thường không có negation/disjunction; tractability đổi lấy "không nói được bài khó **hoặc** description cỡ mũ" (382–383) |
    | Cần diễn đạt đầy đủ + default | **FOL + circumscription / default logic** | Không monotonic; nhiều vấn đề mở (389–390) |
    | Cần "sai nếu không chứng minh được" trong logic program | **CWA / negation as failure / stable models** | Chỉ dùng khi miền thực sự đóng (385) |
    | Cần cập nhật/rút lại tri thức | **TMS** (JTMS/ATMS) | NP-hard; không phải panacea (390–392) |

13. **Kiểm tra tính nhất quán (bắt buộc — xem checklist ở mục Tiêu chí).** Cụ thể:
    - **Disjointness vs membership**: nếu tuyên bố `Disjoint({Males,Females})` thì không được có individual vừa $Male$ vừa $Female$; nếu cần "không Male ⇒ Female" thì thêm `ExhaustiveDecomposition` hoặc `Partition`.
    - **Partition đúng nghĩa**: `Partition(s,c)` = disjoint **và** exhaustive. Ví dụ `{Americans, Canadians, Mexicans}` **không** là partition của `NorthAmericans` vì dual citizenship.
    - **Chu trình `PartOf`**: `PartOf` transitive + reflexive, nên $PartOf(x,x)$ đúng; kiểm tra không có $x$ vừa proper part của $y$ vừa ngược lại.
    - **Định nghĩa DL rỗng/không thoả**: kiểm tra `And(...)` có thể thoả (consistency của category definition), và subsumption **suy ra được** từ mô tả chứ không phải tuyên bố trực tiếp (CLASSIC không cho phát biểu subset trực tiếp).
    - **Xung đột default/override**: liệt kê mọi cặp default mâu thuẫn (Nixon diamond) và quyết định: để **agnostic**, hay dùng **prioritized circumscription**/prioritized default rules.
    - **Phạm vi CWA**: CWA chỉ áp cho quan hệ **đóng** (course đang mở, dân số hiện tại); **không** áp cho thông tin thực sự chưa biết (em bé sinh trong tương lai).
    - **Unique names**: nếu các tên khác nhau phải chỉ object khác nhau thì nêu UNA; nếu không, đừng giả định.
14. **Chạy competency questions.** Với mỗi câu hỏi ở bước 1: trả lời bằng cách **truy vết chuỗi suy luận** (link nào, axiom nào, default nào). Câu hỏi không trả lời được ⇒ thiếu category/axiom; ghi vào danh sách mở.
15. **Ghi tài liệu.** Xuất: (i) cây taxonomy; (ii) bảng thuộc tính + intrinsic/extrinsic; (iii) axioms/định nghĩa theo từng category; (iv) default rules + override policy; (v) kết quả kiểm tra nhất quán; (vi) những gì ontology **không** quyết định; (vii) truy vết nguồn.

# Quy tắc & ràng buộc (Rules & constraints)

- **Phân biệt thuộc tính của member và của category.** Không được nói category có mẹ, có chân, có khối lượng. Trong semantic network: **single-boxed link** = thuộc tính của mọi member; **double-boxed link** = quan hệ giữa các category/member kiểu $\forall x\ x \in Persons \Rightarrow [\forall y\ HasMother(x,y) \Rightarrow y \in FemalePersons]$. Nhầm lẫn này trực tiếp gây mâu thuẫn.
- **Không dùng `IsA` cho cả subset và membership.** Đó là nguồn lỗi lịch sử; luôn tách `SubsetOf`/`MemberOf`.
- **Category ≠ set ≠ bunch.** `BunchOf({x}) = x`; `BunchOf(Apples)` là composite object gồm mọi quả táo, **khác** `Apples` (category/set). Chỉ **object** mới có weight/size; set thì không.
- **Default phải có chính sách override tường minh.** Trong semantic network, override "tự nhiên" vì inheritance đi từ object **lên** và dừng ở giá trị đầu tiên. Trong logic thuần, phải viết exception tường minh ($\forall x\ x \in Persons \wedge x \neq John \Rightarrow Legs(x,2)$) và nhớ rằng cách này **thất bại** khi KB sẽ được cập nhật thêm.
- **CWA / negation as failure chỉ dùng cho miền đóng.** `not P` (negation as failure) **khác** `¬P` (logical negation). Stable model/semantics phải nêu rõ: $M$ là stable model nếu là unique minimal model của reduct.
- **Circumscription không quyết định hộ.** Circumscribe `Abnormal_2` và `Abnormal_3` trong Nixon diamond cho **hai preferred models** ⇒ reasoner phải **agnostic**; nếu muốn quyết định phải dùng prioritized circumscription kèm lý do ưu tiên.
- **Description logic không được "vá" bằng cách tuyên bố subsumption trực tiếp** — subsumption phải suy ra từ mô tả. Nếu không suy ra được thì mô tả đang thiếu.
- **Không bịa** category, thuộc tính, hay giá trị số ngoài nguồn/ngoài dữ liệu người dùng cung cấp. Chỗ thiếu ghi `[KHÔNG RÕ: lý do]`. Suy luận ngoài nguồn phải đánh dấu `> Ghi chú của người biên soạn (ngoài nguồn): ...`.
- **Mọi khẳng định phải truy vết** tới category/axiom đã viết hoặc tới trang nguồn.

# Ví dụ (input → output)

**Input** (miền mua sắm + default về người, AIMA §10.5–10.7, §10.2):

```
Categories: Products, Books, MusicRecordings, MusicCDs, MusicTapes, Electronics,
            DigitalCameras, StereoEquipment, Computers, LaptopComputers, DesktopComputers
Names:      "books"/Books, "music"/MusicRecordings, "CDs"/MusicCDs, "tapes"/MusicTapes,
            "electronics"/Electronics, "digital cameras"/DigitalCameras,
            "stereos"/StereoEquipment, "computers"/Computers, "laptops"/LaptopComputers,
            "desktops"/DesktopComputers
Individuals: Person John; Person Mary
Defaults:   ∀x x ∈ Persons ⇒ Legs(x,2)        (default)
            ∀x x ∈ Persons ∧ x ≠ John ⇒ Legs(x,2)   (nếu muốn logic thuần)
```

**Output — bốn artefact:**

1. **Taxonomy** (cây, mỗi cung là $Subset$):

```
Products
├── Books
├── MusicRecordings ── MusicCDs
│                    └─ MusicTapes
└── Electronics ────── DigitalCameras
                     ├─ StereoEquipment
                     └─ Computers ── LaptopComputers
                                   └─ DesktopComputers
```

2. **Định nghĩa & quan hệ then chốt** (chọn representation: FOL + `Name` predicate, có `RelevantCategoryName`):

```
RelevantCategoryName(query, text)  ⇔  (∃c Name(query,c) ∧ Name(text,c))          -- cùng category
                                   ∨ (∃c1,c2 Name(query,c1) ∧ Name(text,c2) ∧ c1 ⊂ c2)   -- supercategory
                                   ∨ (∃c1,c2 Name(query,c1) ∧ Name(text,c2) ∧ c2 ⊂ c1)   -- subcategory
```

   Nếu thêm `Name("CDs", CertificatesOfDeposit)` thì ontology có **ambiguity** (một tên, hai category); nếu có cả `"laptop computers"` và `"laptops"` thì có **synonymy**. Ghi cả hai vào mục "vấn đề mở" — không tự ý xoá.

3. **Default + override** (semantic network):

```
Persons ──(boxed) Legs=2──▶  là default
John ──MemberOf──▶ Persons ;  John ──Legs=1──▶  override default
(tương đương tường minh: ∀x x ∈ Persons ∧ x ≠ John ⇒ Legs(x,2) )
```

4. **Kết quả kiểm tra nhất quán:**

| Kiểm tra | Kết quả |
|---|---|
| Disjointness | `Electronics` và `Books` disjoint (không individual nào thuộc cả hai) — OK |
| Exhaustiveness | `{LaptopComputers, DesktopComputers}` **không** exhaustive cho `Computers` (còn máy chủ) ⇒ **không** được gọi là `Partition` |
| Chu trình `PartOf` | không có |
| Nixon diamond | nếu thêm `Quaker(Nixon)`, `Republican(Nixon)` + hai default ⇒ **hai extension**; ghi rõ "agnostic" hoặc dùng prioritized |
| CWA scope | `Offer(page)` dùng CWA được (miền đóng: page đã tải); **không** dùng CWA cho "sẽ có offer mới vào ngày mai" |
| Competency question | "`RelevantCategoryName('laptops','computers')`?" ⇒ **true** (supercategory); "John có mấy chân?" ⇒ **1** (override) |

**Ví dụ thứ hai (DL)** — "bachelor" và ràng buộc số lượng, thay cho FOL vụng về:

```
Bachelor ≡ And(Unmarried, Adult, Male)
ManWithSons ≡ And(Man, AtLeast(3, Son), AtMost(2, Daughter),
                  All(Son, And(Unemployed, Married, All(Spouse, Doctor))),
                  All(Daughter, And(Professor, Fills(Department, Physics, Math))))
```
Kiểm tra: subsumption `Bachelor ⊑ Adult` phải **suy ra** từ `And(...)`, không được tuyên bố trực tiếp.

# Lỗi thường gặp & cách xử lý (Common errors)

| Lỗi | Triệu chứng | Cách xử lý |
|---|---|---|
| Gán thuộc tính của member cho category | "Persons có mẹ", "Dogs có 4 chân" như thể category có thân thể | Dùng boxed/double-boxed link đúng nghĩa; viết lại thành $\forall x\ x \in C \Rightarrow \ldots$ |
| Trộn `Subset` với `Member` qua `IsA` | Suy ra "Fifi là loài mèo" thay vì "Fifi là một con mèo" | Tách `MemberOf`/`SubsetOf`; kiểm tra từng cung |
| Gán weight cho set/bunch | "tập táo này nặng 2 pound" như thể set có khối lượng | Dùng `BunchOf({...})` — composite object, không phải set |
| Coi `PoundOfButter` là substance | Cắt đôi ⇒ "hai pound bơ" | Chỉ intrinsic properties mới định nghĩa substance; `PoundOfButter` là count noun |
| Viết định nghĩa chặt cho natural kind | Định nghĩa tomato loại trừ cherry tomato / cà chua xanh | Dùng `Typical(c) ⊂ c`, đặt tri thức điển hình ở đó |
| Nói `Partition` khi chỉ có `ExhaustiveDecomposition` | Kết luận sai "không ai vừa American vừa Canadian" | `Partition` = disjoint **và** exhaustive; dual citizenship phá disjoint |
| Bỏ qua `Typical` rồi thấy KB mâu thuẫn | Cà chua xanh mâu thuẫn "tomatoes are red" | Chuyển sang `Typical`; hoặc ghi rõ rule chỉ là default |
| Dùng CWA cho thông tin tương lai/chưa biết | Kết luận "sẽ không có em bé sinh ra" | Giới hạn CWA theo quan hệ đóng; nêu rule khi nào áp CWA |
| Cho rằng circumscription quyết định Nixon | Reasoner trả lời chắc chắn "pacifist" hoặc "not pacifist" | Circumscribe cả hai `Abnormal` ⇒ hai preferred model ⇒ **agnostic**; muốn quyết định thì prioritized + nêu lý do |
| Dùng `not` như `¬` | Program Prolog "chứng minh" được điều không đúng | `not` = negation as failure; kiểm tra stable model/reduct |
| Ép negation/disjunction vào DL rồi than phiền | Không diễn đạt được, hoặc chuyển sang description cỡ mũ | Dùng FOL cho phần cần negation; giữ DL cho phần taxonomy |
| Tuyên bố subsumption trực tiếp trong DL | Không phải DL thuần; mất bảo đảm tractability | Để subsumption suy ra từ mô tả; nếu không suy ra được thì mô tả thiếu |
| Quên unique names | Hai hằng khác nhau bị suy ra là cùng object (hoặc ngược lại) | Nêu UNA nếu miền đúng là vậy; nếu không, đừng giả định |
| Không có competency questions | Ontology "đẹp" nhưng không trả lời được câu hỏi thực | Quay lại bước 1, viết câu hỏi, kiểm tra từng câu |
| Dùng TMS như panacea | Chậm, hoặc không cài được | Nhớ truth maintenance ≥ NP-hard; chỉ dùng khi cần retract/revision nhiều |

# Tiêu chí kiểm tra kết quả (Acceptance criteria)

- [ ] Có **danh sách competency questions** và **mỗi câu đã được trả lời** kèm chuỗi suy luận.
- [ ] Có **cây taxonomy** đầy đủ, mỗi cung là $Subset$ (không lẫn membership), và mọi category treo được vào nhánh của upper ontology.
- [ ] Mỗi category có **định nghĩa hoặc đặc trưng** rõ; natural kinds dùng `Typical(c)` chứ không dùng định nghĩa chặt.
- [ ] Đã phân loại **intrinsic/extrinsic** cho thuộc tính và kết luận đúng **substance vs count noun**; `BunchOf` dùng cho composite không cấu trúc.
- [ ] Measures dùng **units function**; measure phi số chỉ dùng **thứ tự**; không có giá trị số bịa.
- [ ] Sự kiện/thời gian: đã chọn **situation calculus / event calculus / generalized events** kèm lý do; fluents có situation là argument cuối; successor-state axioms có dạng $\Leftrightarrow$ (nếu dùng situation calculus).
- [ ] Đã phân biệt **discrete event vs process/state** và dùng $T(c,i)$ / $E(c,i)$ đúng chỗ; biết `Go(x,y)` là **category** chứ không phải event.
- [ ] Default rules có **chính sách override tường minh**; các cặp default mâu thuẫn được liệt kê và kết luận **agnostic** hoặc **prioritized** có lý do.
- [ ] Có **bảng kết quả kiểm tra nhất quán**: disjointness, exhaustiveness/partition, chu trình `PartOf`, consistency định nghĩa DL, phạm vi CWA, UNA.
- [ ] Nêu rõ **những gì ontology không quyết định** (open issues) thay vì đoán.
- [ ] Không `TODO`, không bịa; chỗ thiếu ghi `[KHÔNG RÕ: ...]`; mọi khẳng định có truy vết nguồn.
- [ ] Đường dẫn tới KB trong mục "Tham chiếu" **tồn tại thật**.

# Tham chiếu knowledge base (KB references)

- [`../../knowledge_base/topics/10_knowledge_representation.md`](../../knowledge_base/topics/10_knowledge_representation.md) — nguồn chính của skill này:
  - §10.1 upper ontology + hai tiêu chí của general-purpose ontology (trang PDF 349–351).
  - §10.2 categories, inheritance, taxonomy, `Disjoint`/`ExhaustiveDecomposition`/`Partition`, `PartOf`, `BunchOf`, logical minimization, measures, natural kinds/`Typical`, intrinsic/extrinsic, substance vs count noun.
  - §10.3 situation calculus, possibility/effect axioms, frame problem, successor-state axioms, ramification/qualification, unique names/action axioms, event calculus, generalized events, processes, fluent calculus, intervals.
  - §10.4 propositional attitudes, reification, referential opacity, strings, `Den`/`Name`/`Concat`, logical omniscience, knowing whether/what, knowledge preconditions.
  - §10.5 ví dụ Internet shopping (taxonomy + `Name` + synonymy/ambiguity + procedural attachment).
  - §10.6 semantic networks (boxed links, inheritance, default override) và description logics (CLASSIC, subsumption, tractability).
  - §10.7 CWA, Clark completion, negation as failure, stable models, circumscription, Nixon diamond, default logic/extensions.
  - §10.8 JTMS/ATMS, explanations, NP-hardness.
- [`../../knowledge_base/topics/11_planning.md`](../../knowledge_base/topics/11_planning.md) — khi ontology phải nuôi một planner: STRIPS assumption, state constraints, ramification/qualification problem.
- [`../../knowledge_base/topics/08_first_order_logic.md`](../../knowledge_base/topics/08_first_order_logic.md) — cú pháp/ngữ nghĩa FOL dùng để viết axioms.
- [`../../knowledge_base/topics/09_inference_fol.md`](../../knowledge_base/topics/09_inference_fol.md) — Horn clauses, Prolog, Clark completion, CWA/UNA trong inference.
- [`../../knowledge_base/topics/07_logical_agents.md`](../../knowledge_base/topics/07_logical_agents.md) — entailment, monotonicity, model, WALKSAT (nền của ASP).
- [`../../knowledge_base/topics/13_uncertainty.md`](../../knowledge_base/topics/13_uncertainty.md) — khi default reasoning không đủ và cần xác suất.
- [`../../knowledge_base/topics/12_planning_real_world.md`](../../knowledge_base/topics/12_planning_real_world.md) — nơi tri thức về tri thức (knowledge preconditions) được dùng thực sự trong planning.
- [`../build-classical-planner/SKILL.md`](../build-classical-planner/SKILL.md) — bước tiếp theo khi ontology phục vụ mô hình hoá hành động.

# Nguồn gốc (Provenance)

- Nguồn: AIMA 2nd edition, **Chapter 10. Knowledge Representation**, trang PDF 349–403 (trang sách 320–374); raw: `../../knowledge_base/raw/book/chapters/10_knowledge_representation.md`.
- Các khái niệm then chốt và ví dụ (Figure 10.1 upper ontology, Figure 10.8 product taxonomy, Figure 10.9 semantic network, Figure 10.11 CLASSIC syntax, Figure 10.12 Clark completion) được tái tạo trong topic `10_knowledge_representation.md` kèm trang.
- Ví dụ input → output ở trên ghép từ §10.5 (taxonomy + `Name` + `RelevantCategoryName`) và §10.6/§10.7 (default `Legs=2` + override của John + Nixon diamond); mọi thành phần đều có trong nguồn.
- Quy ước trình bày: `../../_CONVENTIONS.md` (mục 3 "không bịa", mục 7 — cấu trúc SKILL.md).
